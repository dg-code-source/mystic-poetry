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
GV_TOC_SOURCE = "Kabir-Granthavali-Shyam-Sundar-Das.html"
GV_RAMAINI_SOURCE = "Ramaini-Bhakt-Kabir-Ji.html"
GV_PAD_SOURCE_BY_KEY = {
    "gaudi": "Pad-Raag-Gaudi-Bhakt-Kabir-Ji.html",
    "ramkali": "Pad-Raag-Ramkali-Bhakt-Kabir-Ji.html",
    "asavari": "Pad-Raag-Asavari-Bhakt-Kabir-Ji.html",
    "sorath": "Pad-Raag-Sorath-Bhakt-Kabir-Ji.html",
    "kedaro": "Pad-Raag-Kedaro-Bhakt-Kabir-Ji.html",
    "maru": "Pad-Raag-Maru-Bhakt-Kabir-Ji.html",
    "todi": "Pad-Raag-Todi-Bhakt-Kabir-Ji.html",
    "bhairun": "Pad-Raag-Bhairun-Bhakt-Kabir-Ji.html",
    "bilawal": "Pad-Raag-Bilawal-Bhakt-Kabir-Ji.html",
    "lalit": "Pad-Raag-Lalit-Bhakt-Kabir-Ji.html",
    "basant": "Pad-Raag-Basant-Bhakt-Kabir-Ji.html",
    "mali_gaudi": "Pad-Raag-Mali-Gaudi-Bhakt-Kabir-Ji.html",
    "kalyan": "Pad-Raag-Kalyan-Bhakt-Kabir-Ji.html",
    "sarang": "Pad-Raag-Sarang-Bhakt-Kabir-Ji.html",
    "malar": "Pad-Raag-Malaar-Bhakt-Kabir-Ji.html",
    "dhanasri": "Pad-Raag-Dhanasri-Bhakt-Kabir-Ji.html",
    "suho": "Pad-Raag-Suho-Bhakt-Kabir-Ji.html",
}

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
HEADING_NUMBER_RE = re.compile(r"^([0-9०-९]+)\s*\.\s*(.+)$")
END_MARKER_RE = re.compile(r"((?:[।॥]\s*[0-9०-९]+\s*)+[।॥]?)\s*$")
SOURCE_NOTE_RE = re.compile(r"^[\(（]?\s*(?:नोट|टिप्पणी)\s*[:=]")
SALOK_HEADING_RE = re.compile(
    r"^(?:(?:महला|मः)\s+[0-9०-९]+\s*॥|सलोक कबीर\s*॥)$"
)
PAD_NOTE_RE = re.compile(r"^(?:⟪\s*)?(टिप्पणी|नोट)\s*[:=]\s*(?:⟫\s*)?(.*)$")
EXTRA_PAD_NOTE_RE = re.compile(r"इसके आगे यह पद है\s*-")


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


def clean_pad_line(value: str) -> str:
    """Normalize a pad-source line and remove HTML/strong sentinels."""
    value = (
        value.replace("⟪", "")
        .replace("⟫", "")
        .replace("\u200c", "")
        .replace("\u200d", "")
        .replace("\xa0", " ")
    )
    value = " ".join(value.split())
    return value.replace("<", "").replace(">", "")


def read_pad_pre_fragment(filename: str) -> str:
    fragment = read_left_fragment(filename)
    match = re.search(r"<pre[^>]*>(.*?)</pre>", fragment, flags=re.S | re.I)
    if not match:
        raise ExtractionError(f"{filename}: missing <pre> body")
    return match.group(1)


def pad_source_lines(filename: str) -> list[str]:
    """Return normalized pad-page lines, preserving blank separators."""
    pre = read_pad_pre_fragment(filename)
    pre = re.sub(r"<br\s*/?>", "\n", pre, flags=re.I)
    pre = re.sub(r"<strong[^>]*>", "⟪", pre, flags=re.I)
    pre = re.sub(r"</strong\s*>", "⟫", pre, flags=re.I)
    pre = re.sub(r"</?(?:p|div|h1|h2|h3|pre|font)[^>]*>", "\n", pre, flags=re.I)
    pre = re.sub(r"<[^>]+>", "", pre)
    text = html.unescape(pre).replace("\u200c", "").replace("\u200d", "").replace("\xa0", " ")
    lines: list[str] = []
    for raw_line in text.splitlines():
        line = " ".join(raw_line.split()).replace("<", "").replace(">", "")
        lines.append(line)
    return lines


def parse_pad_note_trigger(line: str) -> str | None:
    """Return a clean note line if the source line starts a टिप्पणी note."""
    match = PAD_NOTE_RE.match(line.strip())
    if not match:
        return None
    label = match.group(1)
    body = clean_pad_line(match.group(2))
    return f"{label}: {body}".rstrip() if body else f"{label}:"


def extract_ramaini_suho_lines() -> list[str]:
    """Extract the complete Suho pad at the top of the Ramaini page."""
    fragment = read_left_fragment(GV_RAMAINI_SOURCE)
    headings = list(re.finditer(r"<h3[^>]*>(.*?)</h3>", fragment, flags=re.S | re.I))
    if len(headings) < 2:
        raise ExtractionError(f"{GV_RAMAINI_SOURCE}: missing Ramaini section headings")
    first_title = clean_pad_line(html.unescape(re.sub(r"<[^>]+>", "", headings[0].group(1))))
    if first_title != "राग सूहौ":
        raise ExtractionError(
            f"{GV_RAMAINI_SOURCE}: expected first heading राग सूहौ, found {first_title!r}"
        )
    body = fragment[headings[0].end() : headings[1].start()]
    lines: list[str] = []
    for raw_line in fragment_lines(body):
        line = clean_pad_line(raw_line)
        if PAD_NOTE_RE.match(line):
            break
        lines.append(line)
        marker = parse_end_marker(line)
        if marker and marker["numbers"]:
            if marker["numbers"] != [1]:
                raise ExtractionError(
                    f"{GV_RAMAINI_SOURCE}: unexpected Suho end marker {marker['numbers']}"
                )
            return lines
    raise ExtractionError(f"{GV_RAMAINI_SOURCE}: Suho section has no end marker ॥1॥")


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


def gv_toc_pad_filenames() -> list[str]:
    """Return the 17 Granthavali pad page filenames in TOC order."""
    source = (HTML_DIR / GV_TOC_SOURCE).read_text(encoding="utf-8")
    filenames: list[str] = []
    for href in re.findall(r'href="([^"]*Pad-Raag-[^"]+?\.php)"', source, flags=re.I):
        filename = Path(href.split("?", 1)[0]).with_suffix(".html").name
        if filename not in filenames:
            filenames.append(filename)
    expected = [GV_PAD_SOURCE_BY_KEY[item["key"]] for item in schema.GV_PAD_RAAG_TARGETS]
    if filenames != expected:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: pad TOC order {filenames!r} does not match expected {expected!r}"
        )
    return filenames


def parse_serial_range(value: str) -> list[int]:
    """Expand a target serial range such as '153–201' or '393'."""
    parts = [int(part) for part in re.split(r"[–-]", value)]
    if len(parts) == 1:
        return [parts[0]]
    if len(parts) != 2 or parts[0] > parts[1]:
        raise ExtractionError(f"invalid serial range {value!r}")
    return list(range(parts[0], parts[1] + 1))


def gv_pad_raag_title(target: dict[str, Any]) -> str:
    title = target["title_hi"]
    return title[len("राग "):] if title.startswith("राग ") else title


def extract_granthavali_pads() -> dict[str, Any]:
    """Extract 404 main Granthavali pads in TOC order plus 4 Kha-prati variants."""
    toc_files = gv_toc_pad_filenames()
    ramaini_suho_lines = extract_ramaini_suho_lines()

    source_files: list[dict[str, Any]] = [
        source_file_descriptor(f"data/kabir/raw/html/{GV_TOC_SOURCE}")
    ]
    records: list[dict[str, Any]] = []
    raag_order: list[dict[str, Any]] = []
    frontmatter: list[dict[str, Any]] = []
    excluded_appendices: list[dict[str, Any]] = []
    kha_prati_refs: list[str] = []
    next_order = 0

    for raag_index, target in enumerate(schema.GV_PAD_RAAG_TARGETS, 1):
        key = target["key"]
        filename = GV_PAD_SOURCE_BY_KEY[key]
        if toc_files[raag_index - 1] != filename:
            raise ExtractionError(f"{filename}: TOC position mismatch for {key}")

        fragment = read_left_fragment(filename)
        heading_match = re.search(r"<h1[^>]*>(.*?)</h1>", fragment, flags=re.S | re.I)
        if not heading_match:
            raise ExtractionError(f"{filename}: missing h1 heading")
        heading = normalize_text(html.unescape(re.sub(r"<[^>]+>", " ", heading_match.group(1))))
        if target["title_hi"] not in heading:
            raise ExtractionError(
                f"{filename}: heading {heading!r} does not contain {target['title_hi']!r}"
            )

        lines = pad_source_lines(filename)
        source_files.append(source_file_descriptor(f"data/kabir/raw/html/{filename}"))
        index = 0
        while index < len(lines) and not lines[index].strip():
            index += 1
        if index < len(lines) and lines[index].lstrip().startswith("("):
            intro_start = index
            intro_lines: list[str] = []
            while index < len(lines) and lines[index].strip():
                intro_lines.append(clean_pad_line(lines[index]))
                index += 1
            frontmatter.append(
                {
                    "raag_key": key,
                    "kind": "editorial",
                    "text": "\n".join(intro_lines),
                    "source_ref": f"{filename}#frontmatter-line-{intro_start + 1}",
                }
            )

        pending: list[str] = []
        raag_records: list[dict[str, Any]] = []
        raag_notes = 0
        raag_variants = 0

        while index < len(lines):
            raw = lines[index].strip()
            if not raw:
                index += 1
                continue

            note_text = parse_pad_note_trigger(raw)
            if note_text is not None:
                if pending:
                    raise ExtractionError(
                        f"{filename}: note at line {index + 1} interrupts an unfinished pad"
                    )
                if not raag_records:
                    raise ExtractionError(
                        f"{filename}: note at line {index + 1} precedes the first main pad"
                    )
                last_record = raag_records[-1]
                note_source_ref = f"{filename}#note-{index + 1}"

                if EXTRA_PAD_NOTE_RE.search(note_text):
                    cursor = index + 1
                    extra_lines: list[str] = []
                    extra_marker: dict[str, Any] | None = None
                    while cursor < len(lines):
                        extra_line = clean_pad_line(lines[cursor])
                        if not extra_line:
                            cursor += 1
                            continue
                        if parse_pad_note_trigger(lines[cursor].strip()) is not None:
                            raise ExtractionError(
                                f"{filename}: unexpected note inside extra pad at line {cursor + 1}"
                            )
                        extra_lines.append(extra_line)
                        marker = parse_end_marker(extra_line)
                        if marker and marker["numbers"]:
                            extra_marker = marker
                            break
                        cursor += 1
                    if not extra_lines or extra_marker is None:
                        raise ExtractionError(
                            f"{filename}: Kha-prati extra pad at line {index + 1} has no end marker"
                        )
                    if len(extra_marker["numbers"]) != 1:
                        raise ExtractionError(
                            f"{filename}: unexpected Kha-prati extra pad marker "
                            f"{extra_marker['numbers']}"
                        )
                    extra_number = extra_marker["numbers"][0]
                    note_ref = f"{key}:{extra_number}"
                    last_record["variants"].append(
                        {
                            "kind": "kha_prati_extra_pad",
                            "text": "\n".join(extra_lines),
                            "note": note_text,
                            "source_ref": note_source_ref,
                            "related_to": last_record["composition_id"],
                            "note_ref": note_ref,
                            "pad_number": extra_number,
                            "end_marker": extra_marker,
                        }
                    )
                    kha_prati_refs.append(note_ref)
                    raag_variants += 1
                    index = cursor + 1
                    continue

                if key == "suho" and "रमैणी" in note_text:
                    last_record["notes"].append(
                        {
                            "kind": "kha_prati",
                            "text": note_text,
                            "source_ref": note_source_ref,
                        }
                    )
                    raag_notes += 1
                    appendix_lines = [
                        clean_pad_line(item)
                        for item in lines[index + 1 :]
                        if item.strip()
                    ]
                    excluded_appendices.append(
                        {
                            "raag_key": key,
                            "after_composition_id": last_record["composition_id"],
                            "source_file": filename,
                            "note_text": note_text,
                            "line_count": len(appendix_lines),
                            "lines": appendix_lines,
                        }
                    )
                    index = len(lines)
                    break

                cursor = index + 1
                continuation: list[str] = []
                while cursor < len(lines) and lines[cursor].strip():
                    continuation.append(clean_pad_line(lines[cursor]))
                    cursor += 1
                full_note_text = "\n".join([note_text] + continuation)
                note_kind = (
                    "kha_prati"
                    if any(token in full_note_text for token in ("ख-", "क-", "प्रति"))
                    else "tipani"
                )
                last_record["notes"].append(
                    {
                        "kind": note_kind,
                        "text": full_note_text,
                        "source_ref": note_source_ref,
                    }
                )
                raag_notes += 1
                index = cursor
                continue

            clean_line = clean_pad_line(raw)
            pending.append(clean_line)
            marker = parse_end_marker(clean_line)
            if marker and marker["numbers"]:
                if len(marker["numbers"]) != 1:
                    raise ExtractionError(
                        f"{filename}: multi-number pad end marker {marker['numbers']}"
                    )
                pad_number = marker["numbers"][0]
                next_order += 1
                title = f"{gv_pad_raag_title(target)} {pad_number}"
                anchor = f"{filename}#{pad_number}"
                source_entries = [{"collection": "gv_pad", "ref": anchor}]
                if key == "suho":
                    if pending != ramaini_suho_lines:
                        raise ExtractionError(
                            f"{filename}: Suho pad prefix does not match Ramaini source"
                        )
                    record_lines = list(ramaini_suho_lines)
                    source_entries.append(
                        {
                            "collection": "gv_pad",
                            "ref": f"{GV_RAMAINI_SOURCE}#suho-1",
                        }
                    )
                else:
                    record_lines = list(pending)
                if not record_lines:
                    raise ExtractionError(f"{filename}: pad {pad_number} has no lines")
                record: dict[str, Any] = {
                    "composition_id": f"gv_pad_{key}_{pad_number}",
                    "order": next_order,
                    "raag_key": key,
                    "raag_index": raag_index,
                    "raag_title": target["title_hi"],
                    "pad_number": pad_number,
                    "title": title,
                    "source_ref": title,
                    "lines": record_lines,
                    "end_marker": marker,
                    "sources": source_entries,
                    "notes": [],
                    "variants": [],
                }
                schema.validate_composition(record, where=record["composition_id"])
                records.append(record)
                raag_records.append(record)
                pending = []
            index += 1

        if pending:
            raise ExtractionError(f"{filename}: trailing pad lines without end marker")
        expected_numbers = parse_serial_range(target["serial_range"])
        actual_numbers = [record["pad_number"] for record in raag_records]
        if actual_numbers != expected_numbers:
            raise ExtractionError(
                f"{filename}: pad numbers {actual_numbers[:4]}... do not match "
                f"{target['serial_range']}"
            )
        if len(raag_records) != target["main_count"]:
            raise ExtractionError(
                f"{filename}: expected {target['main_count']} pads, found {len(raag_records)}"
            )
        raag_order.append(
            {
                "order": raag_index,
                "key": key,
                "title_hi": target["title_hi"],
                "source_file": filename,
                "main_count": len(raag_records),
                "serial_range": target["serial_range"],
                "first_pad_number": actual_numbers[0],
                "last_pad_number": actual_numbers[-1],
                "note_count": raag_notes,
                "variant_count": raag_variants,
            }
        )

    source_files.append(
        source_file_descriptor(f"data/kabir/raw/html/{GV_RAMAINI_SOURCE}")
    )

    if len(records) != schema.TARGET_GV_MAIN_PAD_COUNT:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: expected {schema.TARGET_GV_MAIN_PAD_COUNT} main pads, "
            f"found {len(records)}"
        )
    if tuple(kha_prati_refs) != schema.TARGET_GV_KHA_PRATI_PAD_NOTE_REFS:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: Kha-prati extra pad refs {kha_prati_refs!r} do not match "
            f"{schema.TARGET_GV_KHA_PRATI_PAD_NOTE_REFS!r}"
        )
    for record in records:
        schema.validate_composition(record, where=record["composition_id"])

    document = build_document("gv_pad", source_files, records)
    document["raag_count"] = len(raag_order)
    document["main_count"] = len(records)
    document["main_line_count"] = sum(len(record["lines"]) for record in records)
    document["raag_order"] = raag_order
    document["kha_prati_variant_count"] = len(kha_prati_refs)
    document["kha_prati_note_refs"] = kha_prati_refs
    document["frontmatter"] = frontmatter
    document["excluded_appendices"] = excluded_appendices
    document["suho_cross_check"] = {
        "composition_id": "gv_pad_suho_1",
        "line_count": len(ramaini_suho_lines),
        "matches_page_prefix": True,
    }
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

    gv_pads = extract_granthavali_pads()
    write_document("granthavali_pads.json", gv_pads)
    print(
        f"gv_pad: {gv_pads['count']} main records across {gv_pads['raag_count']} raags "
        f"({gv_pads['kha_prati_variant_count']} Kha-prati extra-pad variants)"
    )


if __name__ == "__main__":
    main()
