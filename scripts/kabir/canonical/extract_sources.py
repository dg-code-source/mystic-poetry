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
from collections import Counter
from pathlib import Path
from typing import Any
from unicodedata import normalize as unicode_normalize

from scripts.kabir.canonical import schema

ROOT = Path(__file__).resolve().parents[3]
HTML_DIR = ROOT / "data" / "kabir" / "raw" / "html"
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"

SGGS_SHABAD_SOURCE = "HindiShabadBhagatKabir.html"
SGGS_SALOK_SOURCE = "HindiSalokBhagatKabir.html"
GV_TOC_SOURCE = "Kabir-Granthavali-Shyam-Sundar-Das.html"
GV_RAMAINI_SOURCE = "Ramaini-Bhakt-Kabir-Ji.html"
PAD_PARISHISHT_SOURCE = "Pad-Parishisht-Bhakt-Kabir-Ji.html"
SAKHI_PARISHISHT_SOURCE = "Sakhi-Parishisht-Bhakt-Kabir-Ji.html"
POPULAR_DOHA_SOURCE = "HindiDoheBhagatKabir.html"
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
GV_SAKHI_SOURCE_BY_KEY = {
    "gurudev": "Sakhi-Gurudev-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sumiran": "Sakhi-Sumiran-Ko-Ang-Bhakt-Kabir-Ji.html",
    "birha": "Sakhi-Birha-Ko-Ang-Bhakt-Kabir-Ji.html",
    "gyan_birha": "Sakhi-Gyan-Birha-Ko-Ang-Bhakt-Kabir-Ji.html",
    "parcha": "Sakhi-Parcha-Ko-Ang-Bhakt-Kabir-Ji.html",
    "ras": "Sakhi-Ras-Ko-Ang-Bhakt-Kabir-Ji.html",
    "laambi": "Sakhi-Laambi-Ko-Ang-Bhakt-Kabir-Ji.html",
    "jarna": "Sakhi-Jarna-Ko-Ang-Bhakt-Kabir-Ji.html",
    "hairan": "Sakhi-Hairan-Ko-Ang-Bhakt-Kabir-Ji.html",
    "lai": "Sakhi-Lai-Ko-Ang-Bhakt-Kabir-Ji.html",
    "nihkarmi_patibrata": "Sakhi-Nihkarmi-Patibrata-Ko-Ang-Bhakt-Kabir-Ji.html",
    "chitavani": "Sakhi-Chitavani-Ko-Ang-Bhakt-Kabir-Ji.html",
    "man": "Sakhi-Man-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sushim_marg": "Sakhi-Sushim-Marg-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sushim_janm": "Sakhi-Sushim-Janm-Ko-Ang-Bhakt-Kabir-Ji.html",
    "maya": "Sakhi-Maya-Ko-Ang-Bhakt-Kabir-Ji.html",
    "chaanak": "Sakhi-Chaanak-Ko-Ang-Bhakt-Kabir-Ji.html",
    "karni_bina_kathni": "Sakhi-Karni-Bina-Kathni-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kathni_bina_karni": "Sakhi-Kathni-Bina-Karni-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kami_nar": "Sakhi-Kami-Nar-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sahaj": "Sakhi-Sahaj-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sanch": "Sakhi-Sanch-Ko-Ang-Bhakt-Kabir-Ji.html",
    "bhram_vidhaunsan": "Sakhi-Bhram-Vidhaunsan-Ko-Ang-Bhakt-Kabir-Ji.html",
    "bhesh": "Sakhi-Bhesh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kusangat": "Sakhi-Kusangat-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sangat": "Sakhi-Sangat-Ko-Ang-Bhakt-Kabir-Ji.html",
    "asadh": "Sakhi-Asadh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sadh": "Sakhi-Sadh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sadh_sashibhoot": "Sakhi-Sadh-Sashibhoot-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sadh_mahima": "Sakhi-Sadh-Mahima-Ko-Ang-Bhakt-Kabir-Ji.html",
    "madh": "Sakhi-Madh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sargrahi": "Sakhi-Sargrahi-Ko-Ang-Bhakt-Kabir-Ji.html",
    "vichar": "Sakhi-Vichar-Ko-Ang-Bhakt-Kabir-Ji.html",
    "updesh": "Sakhi-Updesh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "besaas": "Sakhi-Besaas-Ko-Ang-Bhakt-Kabir-Ji.html",
    "peev_pichhanan": "Sakhi-Peev-Pichhanan-Ko-Ang-Bhakt-Kabir-Ji.html",
    "birktaai": "Sakhi-Birktaai-Ko-Ang-Bhakt-Kabir-Ji.html",
    "samrathaai": "Sakhi-Samrathaai-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kusabad": "Sakhi-Kusabad-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sabad": "Sakhi-Sabad-Ko-Ang-Bhakt-Kabir-Ji.html",
    "jiwan_mritak": "Sakhi-Jiwan-Mritak-Ko-Ang-Bhakt-Kabir-Ji.html",
    "chit_kapati": "Sakhi-Chit-Kapati-Ko-Ang-Bhakt-Kabir-Ji.html",
    "gurshish_hera": "Sakhi-Gurshish-Hera-Ko-Ang-Bhakt-Kabir-Ji.html",
    "het_preeti_saneh": "Sakhi-Het-Preeti-Saneh-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sura_tan": "Sakhi-Sura-Tan-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kaal": "Sakhi-Kaal-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sajivani": "Sakhi-Sajivani-Ko-Ang-Bhakt-Kabir-Ji.html",
    "aparish": "Sakhi-Aparish-Ko-Ang-Bhakt-Kabir-Ji.html",
    "parish": "Sakhi-Parish-Ko-Ang-Bhakt-Kabir-Ji.html",
    "upjan": "Sakhi-Upjan-Ko-Ang-Bhakt-Kabir-Ji.html",
    "daya_nirbairta": "Sakhi-Daya-Nirbairta-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sundar": "Sakhi-Sundar-Ko-Ang-Bhakt-Kabir-Ji.html",
    "kasturiyan_mrig": "Sakhi-Kasturiyan-Mrig-Ko-Ang-Bhakt-Kabir-Ji.html",
    "nindya": "Sakhi-Nindya-Ko-Ang-Bhakt-Kabir-Ji.html",
    "niguna": "Sakhi-Niguna-Ko-Ang-Bhakt-Kabir-Ji.html",
    "binati": "Sakhi-Binati-Ko-Ang-Bhakt-Kabir-Ji.html",
    "sashibhoot": "Sakhi-Sashibhoot-Ko-Ang-Bhakt-Kabir-Ji.html",
    "beli": "Sakhi-Beli-Ko-Ang-Bhakt-Kabir-Ji.html",
    "abihad": "Sakhi-Abihad-Ko-Ang-Bhakt-Kabir-Ji.html",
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

SAKHI_TOC_TITLE_RE = re.compile(r"^([0-9०-९]+)\.\s*साखी\s*-\s*(.+)$")
SAKHI_NOTE_LABEL_RE = re.compile(r"^[\(（]?\s*(?:टिप्पणी|नोट)")
SAKHI_PANEL_START_RE = re.compile(r"^[\(（]\s*(?:टिप्पणी|नोट)")
SAKHI_BRACE_NOTE_RE = re.compile(r"^\{")
SAKHI_PAREN_KHA_RE = re.compile(r"^[\(（]\s*[कख]\s*[-–]")
SAKHI_PAREN_NUM_RE = re.compile(r"^\(\s*\d")
SAKHI_PLAIN_KHA_PARTI_RE = re.compile(r"^ख\s*[-]?\s*प्रति\s+में")
SAKHI_PLAIN_KHA_MEN_RE = re.compile(r"^ख\s+में\s+")
SAKHI_FRONTMATTER_RE = re.compile(r"टिप्पणियों के संबंध में")
SAKHI_OCR_MARKER_RE = re.compile(r"([0-9०-९]+)\s*[।॥]\s*$")
SAKHI_KHA_NOTE_RE = re.compile(
    r"(?:^|[\s:：（(])ख(?:[\s-]|$)|(?:^|[\s:：（(])क(?:[\s-]|$)|प्रति"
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


def sakhi_is_note_line(value: str) -> bool:
    """Return True when a sakhi source line is a note/variant marker line."""
    line = value.strip()
    if SAKHI_NOTE_LABEL_RE.match(line):
        return True
    if SAKHI_BRACE_NOTE_RE.match(line):
        return True
    if SAKHI_PAREN_KHA_RE.match(line):
        return True
    if SAKHI_PAREN_NUM_RE.match(line):
        return True
    if SAKHI_PLAIN_KHA_PARTI_RE.match(line) or SAKHI_PLAIN_KHA_MEN_RE.match(line):
        return True
    if line.startswith("(टिप्पणियों"):
        return True
    return False


def sakhi_is_panel_start(value: str) -> bool:
    line = value.strip()
    return bool(SAKHI_PANEL_START_RE.match(line)) and not line.endswith(")")


def parse_sakhi_marker(line: str) -> dict[str, Any] | None:
    """Parse a sakhi end marker, tolerating a trailing panel paren or OCR loss."""
    stripped = line.strip()
    marker = parse_end_marker(stripped)
    if marker and marker.get("numbers"):
        return marker
    candidate = stripped.rstrip(")").rstrip()
    marker = parse_end_marker(candidate)
    if marker and marker.get("numbers"):
        return marker
    match = SAKHI_OCR_MARKER_RE.search(candidate)
    if match:
        raw = candidate[match.start() :].strip()
        numbers = [
            int(to_ascii_digits(token))
            for token in re.findall(r"[0-9०-९]+", raw)
        ]
        return {"raw": raw, "numbers": numbers, "ocr_recovered": True}
    return None


def sakhi_intro_mode(text: str) -> str | None:
    """Classify a Kha-prati introducer note that governs following verses."""
    normalized = " ".join(text.split())
    if "नहीं है" in normalized or "नहीं हैं" in normalized:
        return None
    if "स्थान पर" in normalized and ("दोहा" in normalized or "दोहे" in normalized):
        return "replacement"
    if "पहला दोहा" in normalized or "पहिला दोहा" in normalized:
        return "first"
    if "इसके पहिले" in normalized or "इसके पहले" in normalized:
        return "before"
    if (
        "इसके आगे" in normalized
        or "इस दोहे के आगे" in normalized
        or "इसके अनंतर" in normalized
    ):
        return "after"
    return None


def sakhi_note_kind(text: str) -> str:
    normalized = " ".join(text.split())
    if SAKHI_KHA_NOTE_RE.search(normalized):
        return "kha_prati"
    if normalized.startswith("नोट") or " नोट:" in normalized:
        return "note"
    return "tipani"


def sakhi_variant_kind_for_note(text: str) -> str:
    return "kha_prati_extra_sakhi" if sakhi_note_kind(text) == "kha_prati" else "text_variant"


def gv_toc_sakhi_entries() -> list[dict[str, Any]]:
    """Return the 59 Granthavali sakhi ang entries in TOC order."""
    source = (HTML_DIR / GV_TOC_SOURCE).read_text(encoding="utf-8")
    entries: list[dict[str, Any]] = []
    seen: set[str] = set()
    for match in re.finditer(
        r'<a[^>]+href="([^"]*Sakhi-[^"]+?\.php)"[^>]*>(.*?)</a>',
        source,
        flags=re.I | re.S,
    ):
        href = match.group(1)
        link_text = normalize_text(
            html.unescape(re.sub(r"<[^>]+>", " ", match.group(2)))
        )
        filename = Path(href.split("?", 1)[0]).with_suffix(".html").name
        if "-Ko-Ang-" not in filename or filename in seen:
            continue
        title_match = SAKHI_TOC_TITLE_RE.match(link_text)
        if not title_match:
            raise ExtractionError(f"{GV_TOC_SOURCE}: malformed sakhi TOC link {link_text!r}")
        seen.add(filename)
        entries.append(
            {
                "number": int(to_ascii_digits(title_match.group(1))),
                "title_hi": title_match.group(2).strip(),
                "filename": filename,
            }
        )

    if len(entries) != schema.TARGET_GV_SAKHI_ANG_COUNT:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: expected {schema.TARGET_GV_SAKHI_ANG_COUNT} sakhi ang links, "
            f"found {len(entries)}"
        )
    expected_filenames = [
        GV_SAKHI_SOURCE_BY_KEY[target["key"]]
        for target in schema.GV_SAKHI_ANG_TARGETS
    ]
    actual_filenames = [entry["filename"] for entry in entries]
    if actual_filenames != expected_filenames:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: sakhi TOC order {actual_filenames!r} does not match "
            f"expected {expected_filenames!r}"
        )
    for position, (entry, target) in enumerate(
        zip(entries, schema.GV_SAKHI_ANG_TARGETS), 1
    ):
        if entry["number"] != position:
            raise ExtractionError(
                f"{GV_TOC_SOURCE}: sakhi TOC number {entry['number']} does not match "
                f"position {position}"
            )
        if unicode_normalize("NFD", entry["title_hi"]) != unicode_normalize(
            "NFD", target["title_hi"]
        ):
            raise ExtractionError(
                f"{GV_TOC_SOURCE}: sakhi TOC title {entry['title_hi']!r} does not match "
                f"{target['title_hi']!r}"
            )
    return entries


def gv_toc_sakhi_filenames() -> list[str]:
    """Return the 59 Granthavali sakhi page filenames in TOC order."""
    return [entry["filename"] for entry in gv_toc_sakhi_entries()]


def sakhi_source_blocks(filename: str) -> list[tuple[int, list[dict[str, Any]]]]:
    """Group cleaned sakhi source lines into blank-line-delimited blocks."""
    raw_lines = pad_source_lines(filename)
    blocks: list[tuple[int, list[dict[str, Any]]]] = []
    current: list[dict[str, Any]] = []
    start = 0
    for line_number, raw_line in enumerate(raw_lines, 1):
        cleaned = clean_pad_line(raw_line)
        if not cleaned:
            if current:
                blocks.append((start, current))
                current = []
        else:
            if not current:
                start = line_number
            current.append({"text": cleaned, "line": line_number})
    if current:
        blocks.append((start, current))
    return blocks


def _make_sakhi_token(
    kind: str,
    items: list[dict[str, Any]],
    *,
    panel: bool = False,
    note_prefixed: bool = False,
    marker: dict[str, Any] | None = None,
    intro_mode: str | None = None,
) -> dict[str, Any]:
    return {
        "kind": kind,
        "items": items,
        "text": "\n".join(item["text"] for item in items),
        "line": items[0]["line"],
        "panel": panel,
        "note_prefixed": note_prefixed,
        "marker": marker,
        "intro_mode": intro_mode,
    }


def tokenize_sakhi_page(filename: str) -> list[dict[str, Any]]:
    """Tokenize a sakhi page into frontmatter, note, and verse tokens."""
    blocks = sakhi_source_blocks(filename)
    tokens: list[dict[str, Any]] = []
    panel = False

    for block_index, (_, raw_items) in enumerate(blocks, 1):
        items = [
            {"text": item["text"], "line": item["line"], "block": block_index}
            for item in raw_items
        ]
        if block_index == 1 and SAKHI_FRONTMATTER_RE.search(items[0]["text"]):
            tokens.append(_make_sakhi_token("frontmatter", items))
            continue

        if panel or sakhi_is_panel_start(items[0]["text"]):
            panel = True
            run_kind: str | None = None
            run: list[dict[str, Any]] = []

            def flush_panel_run() -> None:
                nonlocal run_kind, run
                if not run:
                    return
                if run_kind == "note":
                    tokens.append(_make_sakhi_token("note", run, panel=True))
                else:
                    marker = None
                    for item in reversed(run):
                        candidate = parse_sakhi_marker(item["text"])
                        if candidate is not None:
                            marker = candidate
                            break
                    tokens.append(
                        _make_sakhi_token("verse", run, panel=True, marker=marker)
                    )
                run = []
                run_kind = None

            for item in items:
                kind = "note" if sakhi_is_note_line(item["text"]) else "verse"
                if run_kind is not None and kind != run_kind:
                    flush_panel_run()
                run_kind = kind
                run.append(item)
                if item["text"].rstrip().endswith(")"):
                    flush_panel_run()
                    panel = False
            flush_panel_run()
            continue

        if (
            len(items) >= 2
            and SAKHI_NOTE_LABEL_RE.match(items[0]["text"])
            and parse_sakhi_marker(items[-1]["text"]) is not None
        ):
            marker = parse_sakhi_marker(items[-1]["text"])
            tokens.append(
                _make_sakhi_token(
                    "verse",
                    items,
                    note_prefixed=True,
                    marker=marker,
                )
            )
            continue

        run_kind = None
        run = []

        def flush_run() -> None:
            nonlocal run_kind, run
            if not run:
                return
            if run_kind == "note":
                token = _make_sakhi_token("note", run)
                token["intro_mode"] = sakhi_intro_mode(token["text"])
                tokens.append(token)
            else:
                marker = None
                for item in reversed(run):
                    candidate = parse_sakhi_marker(item["text"])
                    if candidate is not None:
                        marker = candidate
                        break
                tokens.append(_make_sakhi_token("verse", run, marker=marker))
            run = []
            run_kind = None

        for item in items:
            kind = "note" if sakhi_is_note_line(item["text"]) else "verse"
            if run_kind is not None and kind != run_kind:
                flush_run()
            run_kind = kind
            run.append(item)
        flush_run()

    if panel:
        raise ExtractionError(f"{filename}: unclosed parenthetical sakhi note panel")
    return tokens


def classify_sakhi_page(
    filename: str,
    *,
    ang_key: str,
    ang_index: int,
    ang_title: str,
    order_start: int,
) -> dict[str, Any]:
    """Classify one sakhi ang page into main records and attached notes/variants."""
    tokens = tokenize_sakhi_page(filename)
    records: list[dict[str, Any]] = []
    frontmatter: list[dict[str, Any]] = []
    pending_notes: list[dict[str, Any]] = []
    pending_variants: list[dict[str, Any]] = []
    pending_unmarked: list[dict[str, Any]] = []
    expected = 1
    active: str | None = None
    active_note_text = ""
    active_first = False
    current: dict[str, Any] | None = None

    def make_note(token: dict[str, Any]) -> dict[str, Any]:
        return {
            "kind": sakhi_note_kind(token["text"]),
            "text": token["text"],
            "source_ref": f"{filename}#note-L{token['line']}",
        }

    def make_variant(
        token: dict[str, Any],
        kind: str,
        marker: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        variant: dict[str, Any] = {
            "kind": kind,
            "text": token["text"],
            "source_ref": f"{filename}#variant-L{token['line']}",
        }
        if marker and marker.get("numbers"):
            variant["end_marker"] = marker
        return variant

    def attach_note(note: dict[str, Any]) -> None:
        if current is not None:
            current["notes"].append(note)
        else:
            pending_notes.append(note)

    def attach_variant(variant: dict[str, Any]) -> None:
        if current is not None:
            variant["related_to"] = current["composition_id"]
            current["variants"].append(variant)
        else:
            pending_variants.append(variant)

    def flush_unmarked() -> None:
        nonlocal pending_unmarked
        for token in pending_unmarked:
            attach_variant(make_variant(token, "text_variant", token.get("marker")))
        pending_unmarked = []

    def clear_active() -> None:
        nonlocal active, active_note_text, active_first
        active = None
        active_note_text = ""
        active_first = False

    for token in tokens:
        if token["kind"] == "frontmatter":
            frontmatter.append(
                {
                    "ang_key": ang_key,
                    "ang_index": ang_index,
                    "kind": "editorial",
                    "text": token["text"],
                    "source_ref": f"{filename}#frontmatter-L{token['line']}",
                }
            )
            continue

        if token["kind"] == "note":
            if token["panel"]:
                attach_note(make_note(token))
                continue
            flush_unmarked()
            attach_note(make_note(token))
            if token["intro_mode"]:
                active = token["intro_mode"]
                active_note_text = token["text"]
                active_first = False
            continue

        # Verse token.
        if token["panel"]:
            flush_unmarked()
            attach_variant(
                make_variant(token, "text_variant", token.get("marker"))
            )
            continue
        if token["note_prefixed"]:
            flush_unmarked()
            attach_variant(
                make_variant(
                    token,
                    "kha_prati_extra_sakhi",
                    token.get("marker"),
                )
            )
            continue

        marker = token.get("marker")
        if marker is None or not marker.get("numbers"):
            if active == "after":
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                    )
                )
                active_first = True
            elif active == "before":
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                    )
                )
            elif active == "first":
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                    )
                )
                clear_active()
            elif active == "replacement":
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                    )
                )
                clear_active()
            else:
                pending_unmarked.append(token)
            continue

        if pending_unmarked:
            merged_items: list[dict[str, Any]] = []
            for pending in pending_unmarked:
                merged_items.extend(pending["items"])
            merged_items.extend(token["items"])
            token = _make_sakhi_token("verse", merged_items, marker=marker)
            pending_unmarked = []

        label = marker["numbers"][0]
        if active == "after":
            if not active_first:
                active_first = True
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                        marker,
                    )
                )
                continue
            if label == expected:
                clear_active()
            else:
                attach_variant(
                    make_variant(
                        token,
                        sakhi_variant_kind_for_note(active_note_text),
                        marker,
                    )
                )
                continue
        elif active in ("first", "replacement"):
            attach_variant(
                make_variant(
                    token,
                    sakhi_variant_kind_for_note(active_note_text),
                    marker,
                )
            )
            clear_active()
            continue
        elif active == "before":
            attach_variant(
                make_variant(
                    token,
                    sakhi_variant_kind_for_note(active_note_text),
                    marker,
                )
            )
            continue

        if label == expected:
            composition_id = f"gv_sakhi_{ang_key}_{label}"
            source_ref = f"{filename}#{label}"
            record: dict[str, Any] = {
                "composition_id": composition_id,
                "order": order_start + len(records) + 1,
                "ang_key": ang_key,
                "ang_index": ang_index,
                "ang_title": ang_title,
                "sakhi_number": label,
                "title": f"{ang_title} {label}",
                "source_ref": source_ref,
                "lines": [item["text"] for item in token["items"]],
                "end_marker": marker,
                "sources": [{"collection": "gv_sakhi", "ref": source_ref}],
                "notes": pending_notes,
                "variants": pending_variants,
            }
            for variant in pending_variants:
                variant["related_to"] = composition_id
            pending_notes = []
            pending_variants = []
            schema.validate_composition(record, where=composition_id)
            records.append(record)
            current = record
            expected += 1
        else:
            attach_variant(
                make_variant(token, "text_variant", marker)
            )

    flush_unmarked()
    if pending_notes or pending_variants:
        raise ExtractionError(
            f"{filename}: unattached notes/variants at EOF "
            f"({len(pending_notes)} notes, {len(pending_variants)} variants)"
        )
    return {
        "records": records,
        "frontmatter": frontmatter,
        "expected_next": expected,
    }


def extract_granthavali_sakhis() -> dict[str, Any]:
    """Extract 807 main Granthavali sakhis plus separated notes/variants."""
    entries = gv_toc_sakhi_entries()
    source_files: list[dict[str, Any]] = [
        source_file_descriptor(f"data/kabir/raw/html/{GV_TOC_SOURCE}")
    ]
    records: list[dict[str, Any]] = []
    ang_order: list[dict[str, Any]] = []
    frontmatter: list[dict[str, Any]] = []
    total_source_lines = 0

    for ang_index, (target, entry) in enumerate(
        zip(schema.GV_SAKHI_ANG_TARGETS, entries), 1
    ):
        key = target["key"]
        filename = GV_SAKHI_SOURCE_BY_KEY[key]
        if entry["filename"] != filename:
            raise ExtractionError(f"{filename}: TOC position mismatch for {key}")

        fragment = read_left_fragment(filename)
        heading_match = re.search(r"<h1[^>]*>(.*?)</h1>", fragment, flags=re.S | re.I)
        if not heading_match:
            raise ExtractionError(f"{filename}: missing h1 heading")
        heading = normalize_text(
            html.unescape(re.sub(r"<[^>]+>", " ", heading_match.group(1)))
        )
        if unicode_normalize("NFD", target["title_hi"]) not in unicode_normalize(
            "NFD", heading
        ):
            raise ExtractionError(
                f"{filename}: heading {heading!r} does not contain {target['title_hi']!r}"
            )

        source_files.append(source_file_descriptor(f"data/kabir/raw/html/{filename}"))
        page = classify_sakhi_page(
            filename,
            ang_key=key,
            ang_index=ang_index,
            ang_title=target["title_hi"],
            order_start=len(records),
        )
        page_records = page["records"]
        if len(page_records) != target["main_count"]:
            raise ExtractionError(
                f"{filename}: expected {target['main_count']} main sakhis, "
                f"found {len(page_records)}"
            )
        labels = [record["sakhi_number"] for record in page_records]
        if labels != list(range(1, target["main_count"] + 1)):
            raise ExtractionError(
                f"{filename}: main sakhi numbers {labels!r} are not 1..{target['main_count']}"
            )

        source_counter = Counter(
            cleaned
            for cleaned in (
                clean_pad_line(raw_line)
                for raw_line in pad_source_lines(filename)
            )
            if cleaned
        )
        accounted: Counter[str] = Counter()
        for entry_fm in page["frontmatter"]:
            accounted.update(entry_fm["text"].splitlines())
        for record in page_records:
            accounted.update(record["lines"])
            for note in record["notes"]:
                accounted.update(note["text"].splitlines())
            for variant in record["variants"]:
                accounted.update(variant["text"].splitlines())
        if accounted != source_counter:
            extra = accounted - source_counter
            missing = source_counter - accounted
            raise ExtractionError(
                f"{filename}: source line accounting mismatch; "
                f"extra={dict(extra)!r} missing={dict(missing)!r}"
            )

        page_note_count = sum(len(record["notes"]) for record in page_records)
        page_variant_count = sum(
            len(record["variants"]) for record in page_records
        )
        page_source_lines = sum(source_counter.values())
        total_source_lines += page_source_lines
        records.extend(page_records)
        frontmatter.extend(page["frontmatter"])
        ang_order.append(
            {
                "order": ang_index,
                "key": key,
                "title_hi": target["title_hi"],
                "source_file": filename,
                "main_count": len(page_records),
                "first_sakhi_number": labels[0],
                "last_sakhi_number": labels[-1],
                "note_count": page_note_count,
                "variant_count": page_variant_count,
                "source_line_count": page_source_lines,
            }
        )

    if len(records) != schema.TARGET_GV_MAIN_SAKHI_COUNT:
        raise ExtractionError(
            f"{GV_TOC_SOURCE}: expected {schema.TARGET_GV_MAIN_SAKHI_COUNT} main sakhis, "
            f"found {len(records)}"
        )
    if [record["order"] for record in records] != list(
        range(1, schema.TARGET_GV_MAIN_SAKHI_COUNT + 1)
    ):
        raise ExtractionError(f"{GV_TOC_SOURCE}: sakhi global order is not contiguous")
    for record in records:
        schema.validate_composition(record, where=record["composition_id"])

    document = build_document("gv_sakhi", source_files, records)
    document["ang_count"] = len(ang_order)
    document["main_count"] = len(records)
    document["main_line_count"] = sum(len(record["lines"]) for record in records)
    document["note_count"] = sum(len(record["notes"]) for record in records)
    document["variant_count"] = sum(len(record["variants"]) for record in records)
    document["source_line_count"] = total_source_lines
    document["ang_order"] = ang_order
    document["frontmatter"] = frontmatter
    return document


def ramaini_source_sections() -> dict[str, Any]:
    """Parse the Ramaini page into DOM-bounded Suho and 7 target sections."""
    filename = GV_RAMAINI_SOURCE
    pre = read_pad_pre_fragment(filename)
    headings = list(re.finditer(r"<h3[^>]*>(.*?)</h3>", pre, flags=re.S | re.I))
    expected_titles = ("राग सूहौ",) + tuple(
        target["title_hi"] for target in schema.GV_RAMAINI_TARGETS
    )
    if len(headings) != len(expected_titles):
        raise ExtractionError(
            f"{filename}: expected {len(expected_titles)} section headings, "
            f"found {len(headings)}"
        )
    titles = [
        clean_pad_line(html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))))
        for heading in headings
    ]
    for position, (actual, expected) in enumerate(zip(titles, expected_titles), 1):
        if unicode_normalize("NFD", actual) != unicode_normalize("NFD", expected):
            raise ExtractionError(
                f"{filename}: section heading {position} is {actual!r}, expected {expected!r}"
            )

    frontmatter_lines = [
        clean_pad_line(line)
        for line in fragment_lines(pre[: headings[0].start()])
        if clean_pad_line(line)
    ]
    if not frontmatter_lines:
        raise ExtractionError(f"{filename}: missing editorial frontmatter")

    sections: list[dict[str, Any]] = []
    for index, heading in enumerate(headings):
        body_end = (
            headings[index + 1].start() if index + 1 < len(headings) else len(pre)
        )
        lines = [
            clean_pad_line(line)
            for line in fragment_lines(pre[heading.end() : body_end])
            if clean_pad_line(line)
        ]
        if not lines:
            raise ExtractionError(f"{filename}: empty section {titles[index]!r}")
        sections.append({"title_hi": titles[index], "lines": lines})
    return {"frontmatter_lines": frontmatter_lines, "sections": sections}


def extract_granthavali_ramainis() -> dict[str, Any]:
    """Extract the 7 clean Ramaini sections, excluding the repeated Suho pad."""
    filename = GV_RAMAINI_SOURCE
    parsed = ramaini_source_sections()
    sections = parsed["sections"]
    frontmatter_lines = parsed["frontmatter_lines"]

    suho_lines = sections[0]["lines"]
    first_note_index = next(
        (
            index
            for index, line in enumerate(suho_lines)
            if parse_pad_note_trigger(line) is not None
        ),
        None,
    )
    if first_note_index is None:
        raise ExtractionError(f"{filename}: Suho section has no trailing note")
    suho_verse_lines = suho_lines[:first_note_index]
    suho_trailing = suho_lines[first_note_index:]
    for line in suho_trailing:
        if parse_pad_note_trigger(line) is None:
            raise ExtractionError(
                f"{filename}: non-note line after Suho note: {line!r}"
            )
    if suho_verse_lines != extract_ramaini_suho_lines():
        raise ExtractionError(
            f"{filename}: Suho pad prefix does not match pad-page Suho source"
        )
    suho_notes = [
        {
            "kind": "kha_prati" if "ख-प्रति" in line else "tipani",
            "text": parse_pad_note_trigger(line) or line,
            "source_ref": f"{filename}#suho-note-{index + 1}",
        }
        for index, line in enumerate(suho_trailing)
    ]

    raw_lines = pad_source_lines(filename)
    frontmatter_start_line = next(
        (
            index + 1
            for index, raw in enumerate(raw_lines)
            if clean_pad_line(raw)
        ),
        None,
    )
    if frontmatter_start_line is None:
        raise ExtractionError(f"{filename}: missing source frontmatter lines")
    source_frontmatter = [
        clean_pad_line(raw)
        for raw in raw_lines[
            frontmatter_start_line - 1 : frontmatter_start_line - 1 + len(frontmatter_lines)
        ]
    ]
    if source_frontmatter != frontmatter_lines:
        raise ExtractionError(
            f"{filename}: frontmatter lines do not match source line numbers"
        )

    records: list[dict[str, Any]] = []
    section_order: list[dict[str, Any]] = []
    seen_line_owners: dict[str, str] = {}
    total_lines = 0
    for ramaini_index, (target, section) in enumerate(
        zip(schema.GV_RAMAINI_TARGETS, sections[1:]), 1
    ):
        key = target["key"]
        lines = section["lines"]
        if len(lines) != target["line_count"]:
            raise ExtractionError(
                f"{filename}: section {key!r} has {len(lines)} lines, "
                f"expected {target['line_count']}"
            )
        for line in lines:
            if parse_pad_note_trigger(line) is not None:
                raise ExtractionError(
                    f"{filename}: note line inside ramaini {key!r}: {line!r}"
                )
            if line in seen_line_owners:
                raise ExtractionError(
                    f"{filename}: duplicated line across ramainis "
                    f"({seen_line_owners[line]!r} and {key!r}): {line!r}"
                )
            seen_line_owners[line] = key

        source_ref = f"{filename}#{key}"
        end_marker = parse_end_marker(lines[-1])
        record: dict[str, Any] = {
            "composition_id": f"gv_ramaini_{key}",
            "order": ramaini_index,
            "ramaini_key": key,
            "ramaini_index": ramaini_index,
            "ramaini_title": target["title_hi"],
            "title": target["title_hi"],
            "source_ref": source_ref,
            "lines": lines,
            "end_marker": end_marker,
            "sources": [
                {"collection": "gv_ramaini", "ref": source_ref}
            ],
            "notes": [],
            "variants": [],
        }
        schema.validate_composition(record, where=record["composition_id"])
        records.append(record)
        total_lines += len(lines)
        section_order.append(
            {
                "order": ramaini_index,
                "key": key,
                "title_hi": target["title_hi"],
                "source_file": filename,
                "line_count": len(lines),
                "end_marker": end_marker,
            }
        )

    if len(records) != schema.TARGET_GV_RAMAINI_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_GV_RAMAINI_COUNT} ramainis, "
            f"found {len(records)}"
        )
    if total_lines != schema.TARGET_GV_RAMAINI_LINE_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_GV_RAMAINI_LINE_COUNT} main lines, "
            f"found {total_lines}"
        )
    if [record["order"] for record in records] != list(
        range(1, schema.TARGET_GV_RAMAINI_COUNT + 1)
    ):
        raise ExtractionError(f"{filename}: ramaini order is not contiguous")
    if len({record["lines"][0] for record in records}) != len(records):
        raise ExtractionError(f"{filename}: ramainis do not have unique opening lines")
    if len({record["lines"][-1] for record in records}) != len(records):
        raise ExtractionError(f"{filename}: ramainis do not have unique endings")
    if any(
        target["title_hi"] in line
        for record in records
        for line in record["lines"]
        for target in schema.GV_RAMAINI_TARGETS
    ):
        raise ExtractionError(f"{filename}: section heading leaked into ramaini lines")

    expected_counter = Counter(
        line for section in sections[1:] for line in section["lines"]
    )
    accounted_counter = Counter(
        line for record in records for line in record["lines"]
    )
    if expected_counter != accounted_counter:
        raise ExtractionError(
            f"{filename}: ramaini source line accounting mismatch"
        )

    document = build_document(
        "gv_ramaini",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )
    document["ramaini_count"] = len(records)
    document["main_count"] = len(records)
    document["main_line_count"] = total_lines
    document["section_order"] = section_order
    document["frontmatter"] = [
        {
            "kind": "editorial",
            "text": "\n".join(frontmatter_lines),
            "source_ref": (
                f"{filename}#frontmatter-line-{frontmatter_start_line}"
            ),
        }
    ]
    document["excluded_suho"] = {
        "composition_id": "gv_pad_suho_1",
        "title_hi": sections[0]["title_hi"],
        "verse_line_count": len(suho_verse_lines),
        "end_marker": parse_end_marker(suho_verse_lines[-1]),
        "notes": suho_notes,
    }
    return document


def parishisht_frontmatter(
    filename: str, raw_lines: list[str]
) -> tuple[list[dict[str, Any]], int]:
    """Extract the parenthesized editorial intro that starts a Parishisht page."""
    index = 0
    while index < len(raw_lines) and not raw_lines[index].strip():
        index += 1
    if index >= len(raw_lines) or not raw_lines[index].lstrip().startswith("("):
        raise ExtractionError(f"{filename}: missing parenthesized source intro")
    start_line = index + 1
    intro_lines: list[str] = []
    while index < len(raw_lines) and raw_lines[index].strip():
        intro_lines.append(clean_pad_line(raw_lines[index]))
        index += 1
    intro_text = "\n".join(intro_lines)
    if (
        len(intro_lines) < 2
        or not intro_lines[0].startswith("(")
        or not intro_lines[-1].endswith(")")
        or intro_text.count("(") != intro_text.count(")")
    ):
        raise ExtractionError(f"{filename}: malformed parenthesized source intro")
    frontmatter = [
        {
            "kind": "editorial",
            "text": intro_text,
            "source_ref": f"{filename}#frontmatter-line-{start_line}",
        }
    ]
    return frontmatter, index


def collect_parishisht_note(
    filename: str, raw_lines: list[str], start_index: int
) -> tuple[dict[str, Any], int]:
    """Collect a note paragraph (including continuation lines) from a source line."""
    note_head = parse_pad_note_trigger(raw_lines[start_index].strip())
    if note_head is None:
        raise ExtractionError(
            f"{filename}: line {start_index + 1} is not a note trigger"
        )
    continuation: list[str] = []
    cursor = start_index + 1
    while cursor < len(raw_lines) and raw_lines[cursor].strip():
        raw_next = raw_lines[cursor].strip()
        if parse_pad_note_trigger(raw_next) is not None:
            raise ExtractionError(
                f"{filename}: nested note trigger at line {cursor + 1}"
            )
        continuation.append(clean_pad_line(raw_next))
        cursor += 1
    text = "\n".join([note_head] + continuation)
    kind = (
        "kha_prati"
        if any(token in text for token in ("ख-", "क-", "ख प्रति", "क प्रति"))
        else "tipani"
    )
    note = {
        "kind": kind,
        "text": text,
        "source_ref": f"{filename}#note-L{start_index + 1}",
    }
    return note, cursor


def verify_parishisht_line_accounting(
    filename: str,
    raw_lines: list[str],
    frontmatter: list[dict[str, Any]],
    records: list[dict[str, Any]],
) -> None:
    """Verify every non-empty source line appears once across intro, notes, lines."""
    expected: Counter[str] = Counter()
    for raw in raw_lines:
        if not raw.strip():
            continue
        note_head = parse_pad_note_trigger(raw.strip())
        expected[note_head if note_head is not None else clean_pad_line(raw)] += 1

    accounted: Counter[str] = Counter()
    for entry in frontmatter:
        accounted.update(entry["text"].splitlines())
    for record in records:
        accounted.update(record["lines"])
        for note in record["notes"]:
            accounted.update(note["text"].splitlines())
    if accounted != expected:
        missing = expected - accounted
        extra = accounted - expected
        raise ExtractionError(
            f"{filename}: source line accounting mismatch "
            f"(missing={sum(missing.values())}, extra={sum(extra.values())})"
        )


def extract_pad_parishisht() -> dict[str, Any]:
    """Extract 221 numbered Pad-Parishisht pads, separating intro and note lines."""
    filename = PAD_PARISHISHT_SOURCE
    raw_lines = pad_source_lines(filename)
    frontmatter, index = parishisht_frontmatter(filename, raw_lines)

    records: list[dict[str, Any]] = []
    pending_lines: list[str] = []
    pending_notes: list[dict[str, Any]] = []
    current_start: int | None = None
    note_count = 0

    while index < len(raw_lines):
        raw = raw_lines[index].strip()
        if not raw:
            index += 1
            continue
        if parse_pad_note_trigger(raw) is not None:
            if current_start is None:
                raise ExtractionError(
                    f"{filename}: note at line {index + 1} is outside a numbered pad"
                )
            note, cursor = collect_parishisht_note(filename, raw_lines, index)
            schema.validate_note(note)
            pending_notes.append(note)
            note_count += 1
            index = cursor
            continue

        clean_line = clean_pad_line(raw)
        if current_start is None:
            current_start = index + 1
        pending_lines.append(clean_line)
        marker = parse_end_marker(clean_line)
        if marker and marker["numbers"]:
            if len(marker["numbers"]) != 1:
                raise ExtractionError(
                    f"{filename}: multi-number pad end marker {marker['numbers']}"
                )
            pad_number = marker["numbers"][0]
            expected_number = len(records) + 1
            if pad_number != expected_number:
                raise ExtractionError(
                    f"{filename}: expected pad marker {expected_number}, "
                    f"found {pad_number} at line {index + 1}"
                )
            source_ref = f"{filename}#{pad_number}"
            record: dict[str, Any] = {
                "composition_id": f"pad_parishisht_{pad_number}",
                "order": pad_number,
                "pad_number": pad_number,
                "title": f"पद परिशिष्ट {pad_number}",
                "source_ref": source_ref,
                "lines": list(pending_lines),
                "end_marker": marker,
                "sources": [
                    {"collection": "pad_parishisht", "ref": source_ref}
                ],
                "notes": list(pending_notes),
                "variants": [],
            }
            schema.validate_composition(record, where=record["composition_id"])
            records.append(record)
            pending_lines = []
            pending_notes = []
            current_start = None
        index += 1

    if pending_lines or pending_notes:
        raise ExtractionError(f"{filename}: trailing pad lines or notes without end marker")
    if len(records) != schema.TARGET_PAD_PARISHISHT_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_PAD_PARISHISHT_COUNT} numbered pads, "
            f"found {len(records)}"
        )
    expected_numbers = list(range(1, schema.TARGET_PAD_PARISHISHT_COUNT + 1))
    if [record["pad_number"] for record in records] != expected_numbers:
        raise ExtractionError(f"{filename}: pad source numbers are not 1..221")
    total_lines = sum(len(record["lines"]) for record in records)
    if total_lines != schema.TARGET_PAD_PARISHISHT_LINE_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_PAD_PARISHISHT_LINE_COUNT} main lines, "
            f"found {total_lines}"
        )
    if note_count != schema.TARGET_PAD_PARISHISHT_NOTE_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_PAD_PARISHISHT_NOTE_COUNT} notes, "
            f"found {note_count}"
        )
    verify_parishisht_line_accounting(filename, raw_lines, frontmatter, records)

    document = build_document(
        "pad_parishisht",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )
    document["main_count"] = len(records)
    document["main_line_count"] = total_lines
    document["note_count"] = note_count
    document["frontmatter"] = frontmatter
    return document


def extract_sakhi_parishisht() -> dict[str, Any]:
    """Extract 192 numbered Sakhi-Parishisht entries, separating intro and notes."""
    filename = SAKHI_PARISHISHT_SOURCE
    raw_lines = pad_source_lines(filename)
    frontmatter, index = parishisht_frontmatter(filename, raw_lines)

    records: list[dict[str, Any]] = []
    pending_lines: list[str] = []
    pending_notes: list[dict[str, Any]] = []
    current_start: int | None = None
    note_count = 0

    while index < len(raw_lines):
        raw = raw_lines[index].strip()
        if not raw:
            index += 1
            continue
        if parse_pad_note_trigger(raw) is not None:
            if current_start is None:
                raise ExtractionError(
                    f"{filename}: note at line {index + 1} is outside a numbered entry"
                )
            note, cursor = collect_parishisht_note(filename, raw_lines, index)
            schema.validate_note(note)
            pending_notes.append(note)
            note_count += 1
            index = cursor
            continue

        clean_line = clean_pad_line(raw)
        if current_start is None:
            current_start = index + 1
        pending_lines.append(clean_line)
        marker = parse_end_marker(clean_line)
        if marker and marker["numbers"]:
            if len(marker["numbers"]) != 1:
                raise ExtractionError(
                    f"{filename}: multi-number entry end marker {marker['numbers']}"
                )
            entry_number = marker["numbers"][0]
            expected_number = len(records) + 1
            if entry_number != expected_number:
                raise ExtractionError(
                    f"{filename}: expected entry marker {expected_number}, "
                    f"found {entry_number} at line {index + 1}"
                )
            source_ref = f"{filename}#{entry_number}"
            record: dict[str, Any] = {
                "composition_id": f"sakhi_parishisht_{entry_number}",
                "order": entry_number,
                "sakhi_number": entry_number,
                "title": f"साखी परिशिष्ट {entry_number}",
                "source_ref": source_ref,
                "lines": list(pending_lines),
                "end_marker": marker,
                "sources": [
                    {"collection": "sakhi_parishisht", "ref": source_ref}
                ],
                "notes": list(pending_notes),
                "variants": [],
            }
            schema.validate_composition(record, where=record["composition_id"])
            records.append(record)
            pending_lines = []
            pending_notes = []
            current_start = None
        index += 1

    if pending_lines or pending_notes:
        raise ExtractionError(
            f"{filename}: trailing entry lines or notes without end marker"
        )
    if len(records) != schema.TARGET_SAKHI_PARISHISHT_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SAKHI_PARISHISHT_COUNT} numbered entries, "
            f"found {len(records)}"
        )
    expected_numbers = list(range(1, schema.TARGET_SAKHI_PARISHISHT_COUNT + 1))
    if [record["sakhi_number"] for record in records] != expected_numbers:
        raise ExtractionError(f"{filename}: entry source numbers are not 1..192")
    total_lines = sum(len(record["lines"]) for record in records)
    if total_lines != schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT} main lines, "
            f"found {total_lines}"
        )
    if note_count != schema.TARGET_SAKHI_PARISHISHT_NOTE_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_SAKHI_PARISHISHT_NOTE_COUNT} notes, "
            f"found {note_count}"
        )
    verify_parishisht_line_accounting(filename, raw_lines, frontmatter, records)

    document = build_document(
        "sakhi_parishisht",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )
    document["main_count"] = len(records)
    document["main_line_count"] = total_lines
    document["note_count"] = note_count
    document["frontmatter"] = frontmatter
    return document


def extract_popular_dohas() -> dict[str, Any]:
    """Extract the fixed 84 popular dohas as non-canonical supplemental verses."""
    filename = POPULAR_DOHA_SOURCE
    fragment = read_left_fragment(filename)
    # Page headings and single-letter alphabet section labels are navigation
    # chrome, not verse; drop them before splitting the verse lines.
    body = re.sub(r"<h[1-6][^>]*>.*?</h[1-6]>", "\n", fragment, flags=re.S | re.I)
    text = re.sub(r"<br\s*/?>", "\n", body, flags=re.I)
    text = re.sub(
        r"</?(?:p|div|h[1-6]|pre|font)[^>]*>", "\n", text, flags=re.I
    )
    text = re.sub(r"<[^>]+>", "", text)
    text = (
        html.unescape(text)
        .replace("\u200c", "")
        .replace("\u200d", "")
        .replace("\xa0", " ")
    )
    verse_lines = [
        line
        for line in (clean_pad_line(raw_line) for raw_line in text.splitlines())
        if line
    ]
    expected_line_count = schema.TARGET_POPULAR_DOHA_COUNT * 2
    if len(verse_lines) != expected_line_count:
        raise ExtractionError(
            f"{filename}: expected {expected_line_count} verse lines for "
            f"{schema.TARGET_POPULAR_DOHA_COUNT} popular dohas, "
            f"found {len(verse_lines)}"
        )

    records: list[dict[str, Any]] = []
    for number in range(1, schema.TARGET_POPULAR_DOHA_COUNT + 1):
        pair = verse_lines[(number - 1) * 2 : number * 2]
        if not pair[0].endswith("।") or pair[0].endswith("॥"):
            raise ExtractionError(
                f"{filename}: popular doha {number} first line lacks single danda: "
                f"{pair[0]!r}"
            )
        if not pair[1].endswith("॥"):
            raise ExtractionError(
                f"{filename}: popular doha {number} second line lacks double danda: "
                f"{pair[1]!r}"
            )
        for line in pair:
            if line.count("॥") != (0 if line == pair[0] else 1):
                raise ExtractionError(
                    f"{filename}: popular doha {number} has misplaced double danda: "
                    f"{line!r}"
                )
            if "<" in line or ">" in line or "⟪" in line or "⟫" in line:
                raise ExtractionError(
                    f"{filename}: popular doha {number} contains markup: {line!r}"
                )
            if line in {
                "दोहे : भक्त कबीर जी",
                "Dohe Bhagat Kabir Ji in Hindi",
            } or len(line) == 1:
                raise ExtractionError(
                    f"{filename}: navigation/heading leaked into popular doha "
                    f"{number}: {line!r}"
                )
        source_ref = f"{filename}#{number}"
        record: dict[str, Any] = {
            "composition_id": f"popular_doha_{number}",
            "order": number,
            "doha_number": number,
            "title": f"दोहा {number}",
            "source_ref": source_ref,
            "lines": pair,
            "end_marker": None,
            "sources": [
                {"collection": "popular_doha", "ref": source_ref}
            ],
            "scope": "supplemental_popular",
            "notes": [],
            "variants": [],
        }
        schema.validate_composition(record, where=record["composition_id"])
        records.append(record)

    if len(records) != schema.TARGET_POPULAR_DOHA_COUNT:
        raise ExtractionError(
            f"{filename}: expected {schema.TARGET_POPULAR_DOHA_COUNT} popular dohas, "
            f"found {len(records)}"
        )
    total_lines = sum(len(record["lines"]) for record in records)
    if total_lines != expected_line_count:
        raise ExtractionError(
            f"{filename}: expected {expected_line_count} main lines, "
            f"found {total_lines}"
        )

    document = build_document(
        "popular_doha",
        [source_file_descriptor(f"data/kabir/raw/html/{filename}")],
        records,
    )
    document["scope"] = "supplemental_popular"
    document["selection_note"] = (
        "Popular selection (curated, not complete/exhaustive)"
    )
    document["main_count"] = len(records)
    document["main_line_count"] = total_lines
    return document


HTML_LEAKAGE_RE = re.compile(
    r"</?[A-Za-z][^>]*>|[<>]|⟪|⟫|&(?:[A-Za-z][A-Za-z0-9]+|#[0-9]+|#x[0-9A-Fa-f]+);"
)
URL_LEAKAGE_RE = re.compile(r"https?://|www\.|\.php(?:[#?\s]|$)|\.html(?:[#?\s]|$)", re.I)
NAV_LEAKAGE_TERMS = (
    "मुख्य पृष्ठ",
    "कविता वेबसाइट",
    "हिन्दी कविता",
    "Hindi Kavita",
    "Dohe Bhagat Kabir Ji in Hindi",
    "दोहे : भक्त कबीर जी",
    "भक्त कबीर जी",
)
# Provenance fields necessarily contain source filenames and refs; leakage scans
# cover the textual payload and generated metadata instead.
LEAKAGE_SKIP_KEYS = frozenset(
    {"source_files", "source_file", "source_ref", "sources", "ref", "path"}
)
STANDARD_MARKER_RE = re.compile(r"^॥(?:[0-9०-९]+॥)+$")
MARKER_TOKEN_RE = re.compile(
    r"(?:[।॥]\s*[0-9०-९]+\s*)+[।॥]?|[0-9०-९]+\s*[।॥]"
)
TRAILING_MARKER_RE = re.compile(
    r"(?:(?:[।॥]\s*[0-9०-९]+\s*)+[।॥]?|[0-9०-९]+\s*[।॥])\s*$"
)
# These two source forms are intentionally preserved and documented by focused
# extraction tests; every other non-standard numeric marker is an audit issue.
TOLERATED_MARKER_EXCEPTIONS = {
    ("gv_pad_gaudi_144", "।144॥"): "Gauri #144 single-opening-danda source marker",
    ("gv_sakhi_chitavani_30", "30॥"): "OCR-recovered Chitavani #30 marker",
}

RAW_COLLECTION_SPECS = (
    ("sggs_shabads.json", "sggs_shabad", extract_sggs_shabads),
    ("sggs_saloks.json", "sggs_salok", extract_sggs_saloks),
    ("granthavali_pads.json", "gv_pad", extract_granthavali_pads),
    ("granthavali_sakhis.json", "gv_sakhi", extract_granthavali_sakhis),
    ("granthavali_ramainis.json", "gv_ramaini", extract_granthavali_ramainis),
    ("pad_parishisht.json", "pad_parishisht", extract_pad_parishisht),
    ("sakhi_parishisht.json", "sakhi_parishisht", extract_sakhi_parishisht),
    ("popular_dohas.json", "popular_doha", extract_popular_dohas),
)


def extract_all_documents() -> list[tuple[str, dict[str, Any]]]:
    """Extract all eight raw collections in canonical order."""
    return [
        (filename, extractor())
        for filename, _, extractor in RAW_COLLECTION_SPECS
    ]


def _audit_issue(
    filename: str, kind: str, path: str, detail: str
) -> dict[str, str]:
    return {"file": filename, "kind": kind, "path": path, "detail": detail}


def _iter_document_strings(
    value: Any, path: str = ""
) -> list[tuple[str, str]]:
    """Collect textual payload strings while skipping provenance-only fields."""
    items: list[tuple[str, str]] = []
    if isinstance(value, dict):
        for key, child in value.items():
            if key in LEAKAGE_SKIP_KEYS:
                continue
            child_path = f"{path}.{key}" if path else key
            items.extend(_iter_document_strings(child, child_path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            items.extend(_iter_document_strings(child, f"{path}[{index}]"))
    elif isinstance(value, str):
        items.append((path, value))
    return items


def scan_document_leakage(filename: str, document: dict[str, Any]) -> list[dict[str, str]]:
    """Scan text payloads for HTML/markup, URLs, and page navigation leakage."""
    issues: list[dict[str, str]] = []
    for path, value in _iter_document_strings(document):
        markup = HTML_LEAKAGE_RE.search(value)
        if markup:
            issues.append(
                _audit_issue(
                    filename,
                    "html_leakage",
                    path,
                    f"markup {markup.group(0)!r} in {value[:120]!r}",
                )
            )
        url = URL_LEAKAGE_RE.search(value)
        if url:
            issues.append(
                _audit_issue(
                    filename,
                    "html_leakage",
                    path,
                    f"URL/source suffix {url.group(0)!r} in {value[:120]!r}",
                )
            )
        for term in NAV_LEAKAGE_TERMS:
            if term in value:
                issues.append(
                    _audit_issue(
                        filename,
                        "nav_leakage",
                        path,
                        f"navigation term {term!r} in {value[:120]!r}",
                    )
                )
    return issues


def _marker_shape_is_valid(owner_id: str, raw: str) -> bool:
    return bool(STANDARD_MARKER_RE.fullmatch(raw)) or (
        (owner_id, raw) in TOLERATED_MARKER_EXCEPTIONS
    )


def _validate_marker_object(
    filename: str,
    owner_id: str,
    marker: Any,
    path: str,
) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    if not isinstance(marker, dict):
        return [
            _audit_issue(filename, "unbalanced_marker", path, "end_marker is not an object")
        ]
    raw = marker.get("raw")
    numbers = marker.get("numbers")
    if not isinstance(raw, str) or not raw or not _marker_shape_is_valid(owner_id, raw):
        issues.append(
            _audit_issue(
                filename,
                "unbalanced_marker",
                path,
                f"invalid marker shape {raw!r}",
            )
        )
    if (
        not isinstance(numbers, list)
        or not numbers
        or any(not isinstance(number, int) or isinstance(number, bool) for number in numbers)
    ):
        issues.append(
            _audit_issue(
                filename,
                "unbalanced_marker",
                path,
                f"invalid marker numbers {numbers!r}",
            )
        )
    elif isinstance(raw, str):
        raw_numbers = [
            int(to_ascii_digits(token))
            for token in re.findall(r"[0-9०-९]+", raw)
        ]
        if raw_numbers != numbers:
            issues.append(
                _audit_issue(
                    filename,
                    "unbalanced_marker",
                    path,
                    f"marker raw/numbers mismatch {raw!r} vs {numbers!r}",
                )
            )
    return issues


def _scan_verse_markers(
    filename: str,
    owner_id: str,
    text: str,
    path: str,
) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    for match in MARKER_TOKEN_RE.finditer(text):
        token = match.group(0).strip()
        if not _marker_shape_is_valid(owner_id, token):
            issues.append(
                _audit_issue(
                    filename,
                    "unbalanced_marker",
                    path,
                    f"invalid marker token {token!r}",
                )
            )
    remainder = MARKER_TOKEN_RE.sub("", text)
    if re.search(r"[0-9०-९]", remainder):
        issues.append(
            _audit_issue(
                filename,
                "unbalanced_marker",
                path,
                f"digits outside a balanced marker in {text[:120]!r}",
            )
        )
    return issues


def scan_document_markers(filename: str, document: dict[str, Any]) -> list[dict[str, str]]:
    """Scan verse payloads for malformed or inconsistent numeric end markers."""
    issues: list[dict[str, str]] = []
    for record in document.get("records", []):
        owner_id = record.get("composition_id", "?")
        record_path = f"records[{owner_id}]"
        lines = record.get("lines", [])
        for index, line in enumerate(lines):
            issues.extend(
                _scan_verse_markers(
                    filename,
                    owner_id,
                    line,
                    f"{record_path}.lines[{index}]",
                )
            )
        marker = record.get("end_marker")
        if marker is None:
            if lines:
                trailing = TRAILING_MARKER_RE.search(lines[-1])
                if trailing:
                    issues.append(
                        _audit_issue(
                            filename,
                            "unbalanced_marker",
                            f"{record_path}.lines[-1]",
                            f"trailing marker {trailing.group(0).strip()!r} "
                            "has no end_marker metadata",
                        )
                    )
        else:
            issues.extend(
                _validate_marker_object(
                    filename,
                    owner_id,
                    marker,
                    f"{record_path}.end_marker",
                )
            )
            if isinstance(marker, dict) and isinstance(marker.get("raw"), str):
                raw = marker["raw"]
                if not lines or not lines[-1].strip().endswith(raw):
                    issues.append(
                        _audit_issue(
                            filename,
                            "unbalanced_marker",
                            f"{record_path}.end_marker",
                            f"end_marker {raw!r} is not a suffix of the final line",
                        )
                    )

        for index, variant in enumerate(record.get("variants", [])):
            variant_path = f"{record_path}.variants[{index}]"
            variant_text = variant.get("text", "")
            variant_lines = variant_text.splitlines()
            for line_index, line in enumerate(variant_lines):
                issues.extend(
                    _scan_verse_markers(
                        filename,
                        owner_id,
                        line,
                        f"{variant_path}.lines[{line_index}]",
                    )
                )
            if "end_marker" in variant:
                variant_marker = variant["end_marker"]
                issues.extend(
                    _validate_marker_object(
                        filename,
                        owner_id,
                        variant_marker,
                        f"{variant_path}.end_marker",
                    )
                )
                if isinstance(variant_marker, dict) and isinstance(
                    variant_marker.get("raw"), str
                ):
                    raw = variant_marker["raw"]
                    if not any(
                        re.search(rf"{re.escape(raw)}\)?\s*$", line)
                        for line in variant_lines
                    ):
                        issues.append(
                            _audit_issue(
                                filename,
                                "unbalanced_marker",
                                f"{variant_path}.end_marker",
                                f"end_marker {raw!r} is not at a variant line ending",
                            )
                        )
            else:
                for line in variant_lines:
                    trailing = TRAILING_MARKER_RE.search(line)
                    if trailing:
                        issues.append(
                            _audit_issue(
                                filename,
                                "unbalanced_marker",
                                f"{variant_path}.text",
                                f"trailing marker {trailing.group(0).strip()!r} "
                                "has no end_marker metadata",
                            )
                        )

    for index, appendix in enumerate(document.get("excluded_appendices", [])):
        for line_index, line in enumerate(appendix.get("lines", [])):
            issues.extend(
                _scan_verse_markers(
                    filename,
                    f"{filename}#excluded-appendix-{index + 1}",
                    line,
                    f"excluded_appendices[{index}].lines[{line_index}]",
                )
            )
    excluded_suho = document.get("excluded_suho")
    if isinstance(excluded_suho, dict) and excluded_suho.get("end_marker") is not None:
        issues.extend(
            _validate_marker_object(
                filename,
                str(excluded_suho.get("composition_id", "excluded_suho")),
                excluded_suho["end_marker"],
                "excluded_suho.end_marker",
            )
        )
    return issues


def _validate_source_files(
    filename: str, document: dict[str, Any]
) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    source_files = document.get("source_files")
    if not isinstance(source_files, list) or not source_files:
        return [
            _audit_issue(
                filename, "source_files", "source_files", "missing source file descriptors"
            )
        ]
    for index, entry in enumerate(source_files):
        path = f"source_files[{index}]"
        if not isinstance(entry, dict):
            issues.append(
                _audit_issue(filename, "source_files", path, "descriptor is not an object")
            )
            continue
        relative = entry.get("path")
        if not isinstance(relative, str) or not relative.startswith("data/kabir/raw/html/"):
            issues.append(
                _audit_issue(
                    filename,
                    "source_files",
                    path,
                    f"source path is not cached HTML: {relative!r}",
                )
            )
            continue
        absolute = ROOT / relative
        if not absolute.is_file():
            issues.append(
                _audit_issue(
                    filename,
                    "source_files",
                    path,
                    f"missing cached source {relative!r}",
                )
            )
            continue
        data = absolute.read_bytes()
        actual_sha = hashlib.sha256(data).hexdigest()
        if entry.get("bytes") != len(data) or entry.get("sha256") != actual_sha:
            issues.append(
                _audit_issue(
                    filename,
                    "source_files",
                    path,
                    f"source hash/bytes mismatch for {relative!r}",
                )
            )
    return issues


def _expected_target_counts(filename: str) -> dict[str, int]:
    if filename == "sggs_shabads.json":
        return {"count": schema.TARGET_SGGS_SHABAD_COUNT}
    if filename == "sggs_saloks.json":
        return {
            "count": schema.TARGET_SGGS_SALOK_TOTAL_RECORDS,
            "canonical_count": schema.TARGET_SGGS_SALOK_CANONICAL_COUNT,
            "supplemental_count": schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT,
        }
    if filename == "granthavali_pads.json":
        return {
            "count": schema.TARGET_GV_MAIN_PAD_COUNT,
            "main_count": schema.TARGET_GV_MAIN_PAD_COUNT,
            "raag_count": schema.TARGET_GV_PAD_RAAG_COUNT,
            "kha_prati_variant_count": schema.TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT,
        }
    if filename == "granthavali_sakhis.json":
        return {
            "count": schema.TARGET_GV_MAIN_SAKHI_COUNT,
            "main_count": schema.TARGET_GV_MAIN_SAKHI_COUNT,
            "ang_count": schema.TARGET_GV_SAKHI_ANG_COUNT,
        }
    if filename == "granthavali_ramainis.json":
        return {
            "count": schema.TARGET_GV_RAMAINI_COUNT,
            "main_count": schema.TARGET_GV_RAMAINI_COUNT,
            "main_line_count": schema.TARGET_GV_RAMAINI_LINE_COUNT,
        }
    if filename == "pad_parishisht.json":
        return {
            "count": schema.TARGET_PAD_PARISHISHT_COUNT,
            "main_count": schema.TARGET_PAD_PARISHISHT_COUNT,
            "main_line_count": schema.TARGET_PAD_PARISHISHT_LINE_COUNT,
            "note_count": schema.TARGET_PAD_PARISHISHT_NOTE_COUNT,
        }
    if filename == "sakhi_parishisht.json":
        return {
            "count": schema.TARGET_SAKHI_PARISHISHT_COUNT,
            "main_count": schema.TARGET_SAKHI_PARISHISHT_COUNT,
            "main_line_count": schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT,
            "note_count": schema.TARGET_SAKHI_PARISHISHT_NOTE_COUNT,
        }
    if filename == "popular_dohas.json":
        return {
            "count": schema.TARGET_POPULAR_DOHA_COUNT,
            "main_count": schema.TARGET_POPULAR_DOHA_COUNT,
            "main_line_count": schema.TARGET_POPULAR_DOHA_COUNT * 2,
        }
    raise ExtractionError(f"unknown raw collection file {filename!r}")


def _computed_count_fields(document: dict[str, Any]) -> dict[str, int]:
    records = document.get("records", [])
    return {
        "count": len(records),
        "main_count": len(records),
        "main_line_count": sum(len(record.get("lines", [])) for record in records),
        "note_count": sum(len(record.get("notes", [])) for record in records),
        "variant_count": sum(len(record.get("variants", [])) for record in records),
        "canonical_count": sum(
            1 for record in records if record.get("canonical") is True
        ),
        "supplemental_count": sum(
            1 for record in records if record.get("canonical") is False
        ),
        "raag_count": len(document.get("raag_order", [])),
        "ang_count": len(document.get("ang_order", [])),
        "ramaini_count": len(document.get("section_order", [])),
        "kha_prati_variant_count": sum(
            1
            for record in records
            for variant in record.get("variants", [])
            if variant.get("kind") == "kha_prati_extra_pad"
        ),
    }


def audit_raw_collections(
    documents: list[tuple[str, dict[str, Any]]] | None = None,
) -> dict[str, Any]:
    """Audit all raw collections for counts, checksums, determinism, and hygiene."""
    schema.validate_target_constants()
    if documents is None:
        documents = extract_all_documents()
    first_map: dict[str, dict[str, Any]] = {}
    issues: list[dict[str, str]] = []
    for filename, document in documents:
        if filename in first_map:
            issues.append(
                _audit_issue(
                    filename, "collections", "documents", "duplicate document entry"
                )
            )
        first_map[filename] = document

    fresh_map = dict(extract_all_documents())
    expected_names = [filename for filename, _, _ in RAW_COLLECTION_SPECS]
    expected_collection_by_file = {
        filename: collection for filename, collection, _ in RAW_COLLECTION_SPECS
    }
    for filename in expected_names:
        if filename not in first_map:
            issues.append(
                _audit_issue(
                    filename, "collections", "documents", "collection document missing"
                )
            )
    for filename in sorted(set(first_map) - set(expected_names)):
        issues.append(
            _audit_issue(
                filename, "collections", "documents", "unexpected collection document"
            )
        )
    actual_files = sorted(path.name for path in RAW_DIR.glob("*.json"))
    for filename in sorted(set(actual_files) - set(expected_names)):
        issues.append(
            _audit_issue(
                filename, "collections", "raw", "unexpected raw JSON artifact present"
            )
        )
    for filename in expected_names:
        if filename not in actual_files:
            issues.append(
                _audit_issue(filename, "collections", "raw", "raw JSON artifact missing")
            )

    collection_reports: list[dict[str, Any]] = []
    total_records = 0
    total_main_lines = 0
    total_notes = 0
    total_variants = 0
    total_frontmatter = 0
    total_source_refs = 0
    total_bytes = 0
    unique_source_paths: set[str] = set()
    checksum_entries: list[str] = []

    for filename, expected_collection, _ in RAW_COLLECTION_SPECS:
        document = first_map.get(filename)
        if document is None:
            checksum_entries.append(f"{filename}:MISSING\n")
            collection_reports.append(
                {
                    "file": filename,
                    "collection": expected_collection,
                    "artifact": {
                        "path": f"data/kabir/canonical/raw/{filename}",
                        "bytes": None,
                        "sha256": None,
                    },
                    "counts": {
                        "records": 0,
                        "main_lines": 0,
                        "notes": 0,
                        "variants": 0,
                        "frontmatter": 0,
                        "source_files": 0,
                    },
                    "targets": _expected_target_counts(filename),
                    "checks": {
                        "metadata_valid": False,
                        "counts_valid": False,
                        "reported_counts_valid": False,
                        "source_hashes_valid": False,
                        "schema_valid": False,
                        "deterministic": False,
                        "artifact_matches_fresh": False,
                        "html_leakage_count": 0,
                        "nav_leakage_count": 0,
                        "unbalanced_marker_count": 0,
                    },
                    "issue_count": 1,
                }
            )
            continue

        local_issues: list[dict[str, str]] = []
        if not isinstance(document, dict):
            local_issues.append(
                _audit_issue(
                    filename, "metadata", "", "document must be an object"
                )
            )
            computed = _computed_count_fields({})
            document = {}
        else:
            computed = _computed_count_fields(document)

        if document.get("collection") != expected_collection:
            local_issues.append(
                _audit_issue(
                    filename,
                    "metadata",
                    "collection",
                    f"expected {expected_collection!r}, found {document.get('collection')!r}",
                )
            )
        if document.get("schema_version") != schema.SCHEMA_VERSION:
            local_issues.append(
                _audit_issue(
                    filename,
                    "metadata",
                    "schema_version",
                    f"expected {schema.SCHEMA_VERSION!r}, found "
                    f"{document.get('schema_version')!r}",
                )
            )
        if filename == "popular_dohas.json":
            if document.get("scope") != "supplemental_popular":
                local_issues.append(
                    _audit_issue(
                        filename,
                        "metadata",
                        "scope",
                        "popular dohas must be marked supplemental_popular",
                    )
                )
            for record in document.get("records", []):
                if record.get("scope") != "supplemental_popular":
                    local_issues.append(
                        _audit_issue(
                            filename,
                            "metadata",
                            f"records[{record.get('composition_id', '?')}].scope",
                            "record must be marked supplemental_popular",
                        )
                    )

        targets = _expected_target_counts(filename)
        for field, expected_value in targets.items():
            actual_value = document.get(field)
            if actual_value != expected_value:
                local_issues.append(
                    _audit_issue(
                        filename,
                        "count",
                        field,
                        f"expected {expected_value}, found {actual_value!r}",
                    )
                )
        for field, computed_value in computed.items():
            if field in document and document[field] != computed_value:
                local_issues.append(
                    _audit_issue(
                        filename,
                        "count",
                        field,
                        f"reported {document[field]!r}, computed {computed_value}",
                    )
                )

        local_issues.extend(_validate_source_files(filename, document))

        schema_valid = True
        records = document.get("records", [])
        if not isinstance(records, list):
            schema_valid = False
            local_issues.append(
                _audit_issue(filename, "schema", "records", "records must be a list")
            )
        else:
            seen_ids: set[str] = set()
            for record in records:
                try:
                    schema.validate_composition(
                        record,
                        where=str(record.get("composition_id", "?")),
                        seen_ids=seen_ids,
                    )
                except schema.SchemaError as exc:
                    schema_valid = False
                    local_issues.append(
                        _audit_issue(filename, "schema", "records", str(exc))
                    )
                    break

        leakage_issues = scan_document_leakage(filename, document)
        marker_issues = scan_document_markers(filename, document)
        local_issues.extend(leakage_issues)
        local_issues.extend(marker_issues)

        raw_path = RAW_DIR / filename
        if raw_path.is_file():
            raw_bytes = raw_path.read_bytes()
            artifact_bytes: int | None = len(raw_bytes)
            artifact_sha: str | None = hashlib.sha256(raw_bytes).hexdigest()
            total_bytes += len(raw_bytes)
        else:
            raw_bytes = None
            artifact_bytes = None
            artifact_sha = None

        fresh = fresh_map.get(filename)
        serialized_document = serialize_document(document) if document else None
        serialized_fresh = serialize_document(fresh) if fresh is not None else None
        deterministic = (
            serialized_document is not None
            and serialized_fresh is not None
            and serialized_document == serialized_fresh
        )
        artifact_matches_fresh = (
            raw_bytes is not None
            and serialized_fresh is not None
            and raw_bytes == serialized_fresh.encode("utf-8")
        )
        if not deterministic:
            local_issues.append(
                _audit_issue(
                    filename,
                    "determinism",
                    "serialization",
                    "fresh extraction differs from provided/document extraction",
                )
            )
        if not artifact_matches_fresh:
            local_issues.append(
                _audit_issue(
                    filename,
                    "determinism",
                    "artifact",
                    "raw JSON artifact differs from fresh extraction bytes",
                )
            )

        checksum_entries.append(f"{filename}:{artifact_sha or 'MISSING'}\n")
        issues.extend(local_issues)
        collection_reports.append(
            {
                "file": filename,
                "collection": expected_collection,
                "artifact": {
                    "path": f"data/kabir/canonical/raw/{filename}",
                    "bytes": artifact_bytes,
                    "sha256": artifact_sha,
                },
                "counts": {
                    "records": computed["count"],
                    "main_lines": computed["main_line_count"],
                    "notes": computed["note_count"],
                    "variants": computed["variant_count"],
                    "frontmatter": len(document.get("frontmatter", [])),
                    "source_files": len(document.get("source_files", [])),
                },
                "targets": targets,
                "checks": {
                    "metadata_valid": not any(
                        issue["kind"] == "metadata" for issue in local_issues
                    ),
                    "counts_valid": not any(
                        issue["kind"] in {"count", "collections"}
                        for issue in local_issues
                    ),
                    "reported_counts_valid": not any(
                        issue["kind"] == "count" for issue in local_issues
                    ),
                    "source_hashes_valid": not any(
                        issue["kind"] == "source_files" for issue in local_issues
                    ),
                    "schema_valid": schema_valid,
                    "deterministic": deterministic,
                    "artifact_matches_fresh": artifact_matches_fresh,
                    "html_leakage_count": sum(
                        1 for issue in local_issues if issue["kind"] == "html_leakage"
                    ),
                    "nav_leakage_count": sum(
                        1 for issue in local_issues if issue["kind"] == "nav_leakage"
                    ),
                    "unbalanced_marker_count": sum(
                        1
                        for issue in local_issues
                        if issue["kind"] == "unbalanced_marker"
                    ),
                },
                "issue_count": len(local_issues),
            }
        )
        total_records += computed["count"]
        total_main_lines += computed["main_line_count"]
        total_notes += computed["note_count"]
        total_variants += computed["variant_count"]
        total_frontmatter += len(document.get("frontmatter", []))
        total_source_refs += len(document.get("source_files", []))
        for entry in document.get("source_files", []):
            if isinstance(entry, dict) and isinstance(entry.get("path"), str):
                unique_source_paths.add(entry["path"])

    html_leakage = sum(
        checks["html_leakage_count"]
        for checks in (entry["checks"] for entry in collection_reports)
    )
    nav_leakage = sum(
        checks["nav_leakage_count"]
        for checks in (entry["checks"] for entry in collection_reports)
    )
    unbalanced_markers = sum(
        checks["unbalanced_marker_count"]
        for checks in (entry["checks"] for entry in collection_reports)
    )
    checks = {
        "expected_collections": len(collection_reports)
        == len(RAW_COLLECTION_SPECS)
        and len(actual_files) == len(RAW_COLLECTION_SPECS)
        and not any(issue["kind"] == "collections" for issue in issues),
        "metadata_valid": all(
            entry["checks"]["metadata_valid"] for entry in collection_reports
        ),
        "counts_valid": all(
            entry["checks"]["counts_valid"] for entry in collection_reports
        ),
        "reported_counts_valid": all(
            entry["checks"]["reported_counts_valid"] for entry in collection_reports
        ),
        "source_hashes_valid": all(
            entry["checks"]["source_hashes_valid"] for entry in collection_reports
        ),
        "schema_valid": all(
            entry["checks"]["schema_valid"] for entry in collection_reports
        ),
        "deterministic": all(
            entry["checks"]["deterministic"] for entry in collection_reports
        ),
        "artifacts_match_fresh": all(
            entry["checks"]["artifact_matches_fresh"]
            for entry in collection_reports
        ),
        "html_leakage_count": html_leakage,
        "nav_leakage_count": nav_leakage,
        "unbalanced_marker_count": unbalanced_markers,
    }
    ok = (
        not issues
        and checks["expected_collections"]
        and checks["metadata_valid"]
        and checks["counts_valid"]
        and checks["reported_counts_valid"]
        and checks["source_hashes_valid"]
        and checks["schema_valid"]
        and checks["deterministic"]
        and checks["artifacts_match_fresh"]
        and html_leakage == 0
        and nav_leakage == 0
        and unbalanced_markers == 0
    )
    checksum_manifest = "".join(checksum_entries)
    return {
        "report": "extraction_audit",
        "schema_version": schema.SCHEMA_VERSION,
        "collections": collection_reports,
        "totals": {
            "collections": len(collection_reports),
            "records": total_records,
            "main_lines": total_main_lines,
            "notes": total_notes,
            "variants": total_variants,
            "frontmatter": total_frontmatter,
            "source_file_references": total_source_refs,
            "unique_source_files": len(unique_source_paths),
            "bytes": total_bytes,
        },
        "aggregate_sha256": hashlib.sha256(
            checksum_manifest.encode("utf-8")
        ).hexdigest(),
        "checks": checks,
        "issues": issues,
        "ok": ok,
    }


def format_audit_report(report: dict[str, Any]) -> str:
    """Format the extraction audit report as deterministic plain text."""
    lines = [f"Extraction audit: {'PASS' if report['ok'] else 'FAIL'}"]
    for entry in report["collections"]:
        counts = entry["counts"]
        artifact = entry["artifact"]
        lines.append(
            f"  {entry['file']}: count={counts['records']} "
            f"main_lines={counts['main_lines']} notes={counts['notes']} "
            f"variants={counts['variants']} source_files={counts['source_files']} "
            f"sha256={artifact['sha256']}"
        )
    totals = report["totals"]
    lines.append(
        f"  totals: collections={totals['collections']} records={totals['records']} "
        f"main_lines={totals['main_lines']} notes={totals['notes']} "
        f"variants={totals['variants']} source_refs={totals['source_file_references']} "
        f"unique_sources={totals['unique_source_files']} bytes={totals['bytes']} "
        f"aggregate_sha256={report['aggregate_sha256']}"
    )
    checks = report["checks"]
    lines.append(
        "  checks: "
        f"collections={'PASS' if checks['expected_collections'] else 'FAIL'} "
        f"metadata={'PASS' if checks['metadata_valid'] else 'FAIL'} "
        f"counts={'PASS' if checks['counts_valid'] else 'FAIL'} "
        f"reported_counts={'PASS' if checks['reported_counts_valid'] else 'FAIL'} "
        f"source_hashes={'PASS' if checks['source_hashes_valid'] else 'FAIL'} "
        f"schema={'PASS' if checks['schema_valid'] else 'FAIL'} "
        f"deterministic={'PASS' if checks['deterministic'] else 'FAIL'} "
        f"artifacts_fresh={'PASS' if checks['artifacts_match_fresh'] else 'FAIL'} "
        f"html_leakage={checks['html_leakage_count']} "
        f"nav_leakage={checks['nav_leakage_count']} "
        f"unbalanced_markers={checks['unbalanced_marker_count']}"
    )
    for issue in report["issues"]:
        lines.append(
            f"  ISSUE [{issue['file']}] {issue['kind']} at {issue['path']}: "
            f"{issue['detail']}"
        )
    return "\n".join(lines)


def main() -> None:
    documents = extract_all_documents()
    doc_map = dict(documents)
    for filename, document in documents:
        write_document(filename, document)

    sggs_shabads = doc_map["sggs_shabads.json"]
    print(f"sggs_shabad: {sggs_shabads['count']} records")

    sggs_saloks = doc_map["sggs_saloks.json"]
    print(
        f"sggs_salok: {sggs_saloks['count']} records "
        f"({sggs_saloks['canonical_count']} canonical, "
        f"{sggs_saloks['supplemental_count']} supplemental)"
    )

    gv_pads = doc_map["granthavali_pads.json"]
    print(
        f"gv_pad: {gv_pads['count']} main records across {gv_pads['raag_count']} raags "
        f"({gv_pads['kha_prati_variant_count']} Kha-prati extra-pad variants)"
    )

    gv_sakhis = doc_map["granthavali_sakhis.json"]
    print(
        f"gv_sakhi: {gv_sakhis['count']} main records across {gv_sakhis['ang_count']} angs "
        f"({gv_sakhis['note_count']} notes, {gv_sakhis['variant_count']} variants)"
    )

    gv_ramainis = doc_map["granthavali_ramainis.json"]
    print(
        f"gv_ramaini: {gv_ramainis['count']} sections, "
        f"{gv_ramainis['main_line_count']} lines"
    )

    pad_parishisht = doc_map["pad_parishisht.json"]
    print(
        f"pad_parishisht: {pad_parishisht['count']} numbered pads, "
        f"{pad_parishisht['main_line_count']} lines, "
        f"{pad_parishisht['note_count']} notes"
    )

    sakhi_parishisht = doc_map["sakhi_parishisht.json"]
    print(
        f"sakhi_parishisht: {sakhi_parishisht['count']} numbered entries, "
        f"{sakhi_parishisht['main_line_count']} lines, "
        f"{sakhi_parishisht['note_count']} notes"
    )

    popular_dohas = doc_map["popular_dohas.json"]
    print(
        f"popular_doha: {popular_dohas['count']} supplemental records, "
        f"{popular_dohas['main_line_count']} lines"
    )

    report = audit_raw_collections(documents)
    print(format_audit_report(report))
    if not report["ok"]:
        raise ExtractionError("extraction audit failed")


if __name__ == "__main__":
    main()
