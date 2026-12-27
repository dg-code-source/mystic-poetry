# -*- coding: utf-8 -*-
"""Deterministic extraction of the cached HTML sources into canonical raw JSON.

Only the Python standard library is used. Each extractor returns a document
with frozen source hashes, a collection name, a count, and records shaped as
schema-valid compositions. Re-running the module must produce byte-identical
JSON files.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
from pathlib import Path
from typing import Any

from scripts.kabir.canonical import schema

ROOT = Path(__file__).resolve().parents[3]
HTML_DIR = ROOT / "data" / "kabir" / "raw" / "html"
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"

SGGS_SHABAD_SOURCE = "HindiShabadBhagatKabir.html"
SGGS_SALOK_SOURCE = "HindiSalokBhagatKabir.html"

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
HEADING_NUMBER_RE = re.compile(r"^([0-9०-९]+)\s*\.\s*(.+)$")
END_MARKER_RE = re.compile(r"((?:[।॥]\s*[0-9०-९]+\s*)+[।॥]?)\s*$")
SOURCE_NOTE_RE = re.compile(r"^[\(（]?\s*(?:नोट|टिप्पणी)\s*[:=]")
SALOK_HEADING_RE = re.compile(
    r"^(?:(?:महला|मः)\s+[0-9०-९]+\s*॥|सलोक कबीर\s*॥)$"
)


class ExtractionError(RuntimeError):
    """Raised when a cached source deviates from its frozen invariants."""


def normalize_text(value: str) -> str:
    value = value.replace("\u200c", "").replace("\u200d", "").replace("\xa0", " ")
    return " ".join(value.split())


def to_ascii_digits(value: str) -> str:
    return value.translate(DEV_DIGITS)


def read_left_fragment(filename: str) -> str:
    """Return source inside <div class="left"> up to navigation, if present."""
    source = (HTML_DIR / filename).read_text(encoding="utf-8")
    start = source.find('<div class="left">')
    if start == -1:
        raise ExtractionError(f"{filename}: missing left content container")
    end = source.find('<div class="links-container">', start)
    return source[start:end] if end != -1 else source[start:]


def fragment_lines(fragment: str) -> list[str]:
    """Convert an HTML fragment into normalized non-empty text lines."""
    text = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    text = re.sub(r"</?(?:p|div|h1|h2|h3|pre|font)[^>]*>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    lines: list[str] = []
    for raw_line in text.splitlines():
        line = normalize_text(raw_line)
        if line:
            lines.append(line)
    return lines


def source_file_descriptor(relative_path: str) -> dict[str, Any]:
    absolute = ROOT / relative_path
    data = absolute.read_bytes()
    return {
        "path": relative_path,
        "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data),
    }


def build_document(
    collection: str,
    source_files: list[dict[str, Any]],
    records: list[dict[str, Any]],
) -> dict[str, Any]:
    if collection not in schema.SOURCE_COLLECTIONS:
        raise ExtractionError(f"unknown source collection {collection!r}")
    return {
        "schema_version": schema.SCHEMA_VERSION,
        "collection": collection,
        "source_files": source_files,
        "count": len(records),
        "records": records,
    }


def serialize_document(document: dict[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_document(filename: str, document: dict[str, Any]) -> Path:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    output = RAW_DIR / filename
    output.write_text(serialize_document(document), encoding="utf-8")
    return output


def parse_sggs_shabad_heading(raw_inner: str, position: int) -> tuple[int | None, str]:
    """Recover (source_number, title) from a shabad heading, including #26."""
    working = raw_inner.strip()
    if "<a" in working:
        if ">" in working:
            working = working.split(">", 1)[1]
            working = re.sub(r"</a\s*>", "", working, flags=re.I)
        else:
            match = re.search(r'name="([^"]*)$', working)
            if not match:
                raise ExtractionError(f"shabad {position}: malformed heading anchor {raw_inner!r}")
            working = match.group(1)
    working = normalize_text(html.unescape(re.sub(r"<[^>]+>", " ", working)))
    match = HEADING_NUMBER_RE.match(working)
    if match:
        number = int(to_ascii_digits(match.group(1)))
        title = match.group(2).strip()
    else:
        number = None
        title = working
    if not title:
        raise ExtractionError(f"shabad {position}: empty recovered title")
    return number, title


def parse_end_marker(line: str) -> dict[str, Any] | None:
    """Parse the contiguous numeric danda marker at the end of a verse line."""
    match = END_MARKER_RE.search(line)
    if not match:
        return None
    raw = match.group(1).strip()
    numbers = [int(to_ascii_digits(token)) for token in re.findall(r"[0-9०-९]+", raw)]
    return {"raw": raw, "numbers": numbers}


def extract_sggs_shabads() -> dict[str, Any]:
    filename = SGGS_SHABAD_SOURCE
    fragment = read_left_fragment(filename)
    headings = list(re.finditer(r"<h3[^>]*>(.*?)</h3>", fragment, re.S | re.I))
    if len(headings) != schema.TARGET_SGGS_SHABAD_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SGGS_SHABAD_COUNT} headings, found {len(headings)}"
        )

    records: list[dict[str, Any]] = []
    for index, heading in enumerate(headings):
        position = index + 1
        source_number, title = parse_sggs_shabad_heading(heading.group(1), position)
        if source_number is None:
            if position not in schema.TARGET_SGGS_SHABAD_UNNUMBERED_NUMBERS:
                raise ExtractionError(f"shabad {position}: unexpected unnumbered heading")
        elif source_number != position:
            raise ExtractionError(
                f"shabad {position}: heading number {source_number} does not match source order"
            )

        body_end = headings[index + 1].start() if index + 1 < len(headings) else len(fragment)
        body_lines = fragment_lines(fragment[heading.end():body_end])
        source_ref = f"{filename}#{position}"
        notes: list[dict[str, Any]] = []
        lines: list[str] = []
        for line in body_lines:
            if SOURCE_NOTE_RE.match(line):
                notes.append({"kind": "source_note", "text": line, "source_ref": source_ref})
            else:
                lines.append(line)
        if not lines:
            raise ExtractionError(f"shabad {position}: no verse lines extracted")

        record: dict[str, Any] = {
            "composition_id": f"sggs_shabad_{position}",
            "order": position,
            "shabad_number": position,
            "source_number": source_number,
            "title": title,
            "source_ref": source_ref,
            "lines": lines,
            "end_marker": parse_end_marker(lines[-1]),
            "sources": [{"collection": "sggs_shabad", "ref": source_ref}],
            "notes": notes,
        }
        schema.validate_composition(record, where=f"sggs_shabad[{position}]")
        records.append(record)

    return build_document(
        "sggs_shabad",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )


def extract_sggs_saloks() -> dict[str, Any]:
    filename = SGGS_SALOK_SOURCE
    fragment = read_left_fragment(filename)
    heading_match = re.search(r"<h3[^>]*>.*?</h3>", fragment, re.S | re.I)
    if not heading_match:
        raise ExtractionError(f"{filename}: missing source heading")
    body_lines = fragment_lines(fragment[heading_match.end():])

    canonical_records: list[dict[str, Any]] = []
    supplement_records: list[dict[str, Any]] = []
    pending_headings: list[str] = []
    pending_notes: list[dict[str, Any]] = []
    final_notes: list[dict[str, Any]] = []

    def next_record_slot() -> tuple[str, int]:
        if len(canonical_records) < schema.TARGET_SGGS_SALOK_CANONICAL_COUNT:
            return "canonical", len(canonical_records) + 1
        return "supplement", len(supplement_records) + 1

    index = 0
    while index < len(body_lines):
        line = body_lines[index]
        if SALOK_HEADING_RE.match(line):
            pending_headings.append(line)
            index += 1
            continue
        if SOURCE_NOTE_RE.match(line):
            note = {
                "kind": "source_note",
                "text": line,
                "source_ref": f"{filename}#note-{index + 1}",
            }
            if index == len(body_lines) - 1:
                final_notes.append(note)
            else:
                pending_notes.append(note)
            index += 1
            continue
        if index + 1 >= len(body_lines):
            raise ExtractionError(f"{filename}: trailing unpaired verse line {line!r}")
        first_line = line
        second_line = body_lines[index + 1]
        if SALOK_HEADING_RE.match(second_line) or SOURCE_NOTE_RE.match(second_line):
            raise ExtractionError(f"{filename}: salok does not end with a marked couplet: {line!r}")
        if index + 2 < len(body_lines):
            upcoming = body_lines[index + 2]
            if (
                not SALOK_HEADING_RE.match(upcoming)
                and not SOURCE_NOTE_RE.match(upcoming)
                and not END_MARKER_RE.search(second_line)
            ):
                raise ExtractionError(f"{filename}: expected marker at line {index + 2}")
        lines = [first_line, second_line]
        marker = parse_end_marker(second_line)
        if marker is None or not marker["numbers"]:
            raise ExtractionError(f"{filename}: missing end marker on salok line {second_line!r}")

        kind, ordinal = next_record_slot()
        if kind == "canonical":
            number = ordinal
            if marker["numbers"] != [number]:
                raise ExtractionError(
                    f"{filename}: canonical salok {number} marker mismatch {marker['numbers']}"
                )
            source_ref = f"{filename}#{number}"
            attribution = (
                dict(schema.OTHER_AUTHOR_SALOKS[number])
                if number in schema.OTHER_AUTHOR_SALOKS
                else None
            )
            record: dict[str, Any] = {
                "composition_id": f"sggs_salok_{number}",
                "order": number,
                "salok_number": number,
                "canonical": True,
                "section": "canonical",
                "author": attribution["author"] if attribution else "Kabir",
                "source_ref": source_ref,
                "source_headings": pending_headings,
                "lines": lines,
                "end_marker": marker,
                "sources": [{"collection": "sggs_salok", "ref": source_ref}],
                "notes": pending_notes,
            }
            if attribution is not None:
                record["attribution"] = attribution
            canonical_records.append(record)
        else:
            supplement_number = ordinal
            if marker["numbers"][0] != supplement_number:
                raise ExtractionError(
                    f"{filename}: supplemental salok {supplement_number} marker mismatch "
                    f"{marker['numbers']}"
                )
            source_ref = f"{filename}#supplement-{supplement_number}"
            record = {
                "composition_id": f"sggs_salok_supplement_{supplement_number}",
                "order": schema.TARGET_SGGS_SALOK_CANONICAL_COUNT + supplement_number,
                "salok_number": None,
                "supplement_number": supplement_number,
                "canonical": False,
                "section": "outside_canonical",
                "author": "Kabir",
                "source_ref": source_ref,
                "source_headings": pending_headings,
                "lines": lines,
                "end_marker": marker,
                "sources": [{"collection": "sggs_salok_supplement", "ref": source_ref}],
                "notes": pending_notes,
            }
            supplement_records.append(record)
        pending_headings = []
        pending_notes = []
        index += 2

    if len(canonical_records) != schema.TARGET_SGGS_SALOK_CANONICAL_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SGGS_SALOK_CANONICAL_COUNT} canonical saloks, "
            f"found {len(canonical_records)}"
        )
    if len(supplement_records) != schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT} supplemental "
            f"saloks, found {len(supplement_records)}"
        )
    if pending_headings or pending_notes:
        raise ExtractionError(f"{filename}: trailing metadata was not attached")
    if final_notes:
        supplement_records[-1]["notes"].extend(final_notes)

    records = canonical_records + supplement_records
    for record in records:
        schema.validate_composition(record, where=record["composition_id"])

    document = build_document(
        "sggs_salok",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )
    document["canonical_count"] = len(canonical_records)
    document["supplemental_count"] = len(supplement_records)
    return document


def main() -> None:
    sggs_shabads = extract_sggs_shabads()
    write_document("sggs_shabads.json", sggs_shabads)
    print(f"sggs_shabad: {sggs_shabads['count']} records")

    sggs_saloks = extract_sggs_saloks()
    write_document("sggs_saloks.json", sggs_saloks)
    print(
        f"sggs_salok: {sggs_saloks['count']} records "
        f"({sggs_saloks['canonical_count']} canonical, "
        f"{sggs_saloks['supplemental_count']} supplemental)"
    )


if __name__ == "__main__":
    main()
