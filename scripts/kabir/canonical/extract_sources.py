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

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
HEADING_NUMBER_RE = re.compile(r"^([0-9०-९]+)\s*\.\s*(.+)$")
END_MARKER_RE = re.compile(r"((?:[।॥]\s*[0-9०-९]+\s*)+[।॥]?)\s*$")
SOURCE_NOTE_RE = re.compile(r"^[\(（]?\s*(?:नोट|टिप्पणी)\s*[:=]")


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


def main() -> None:
    document = extract_sggs_shabads()
    write_document("sggs_shabads.json", document)
    print(f"sggs_shabad: {document['count']} records")


if __name__ == "__main__":
    main()
