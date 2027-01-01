#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic Hindi Padavali extractor -> ``data/namdev/raw/padavali.json``.

Reads ONLY the SHA-256-locked primary 1970 *Shri Namdev Gatha* OCR snapshot
``data/namdev/.cache/SantNamdev_202406_djvu.txt`` (lines 38221–41465, printed
pp. 807–872; stops strictly before Appendix A ``परिशिष्ट 'अ'`` at line 41466).

Extracts all 230 numbered entries (``[२१०८]``–``[२३३७]``) as clean
``content_origin: "source_extracted"`` raw records with page/line/section/raga
metadata, stripping running headers, printer signatures, editorial section
labels, and pure-OCR divider noise. OCR verse-text corrections belong in
``data/namdev/repair_map.json`` (Step 4.3), never silent rewrites here.

Usage:
    python3 scripts/namdev/parse_padavali.py
    python3 scripts/namdev/parse_padavali.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402
import state  # noqa: E402

ROOT = HERE.parents[1]
LOCKED_PROVENANCE_ID = "archive_1970_gatha_202406_locked"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "raw" / "padavali.json"
APPENDIX_SENTINEL_PATH = ROOT / "data" / "namdev" / "raw" / "padavali_v4_appendix.json"

START_LINE_1BASED = 38221
END_LINE_1BASED = 41465  # line 41466 is परिशिष्ट 'अ' (excluded)
EXPECTED_PAD_COUNT = 230
FIRST_PAD_NUM = 2108
LAST_PAD_NUM = 2337

DEV2ASC = str.maketrans("०१२३४५६७८९", "0123456789")
PAD_HEADER_RE = re.compile(r"^\s*[\[({]\s*([०-९]{3,5})\s*[\])}|]?\s*(.*)$")

# Verified OCR header-number misreads inside lines 38221-41465 (1-based line -> canonical number).
OCR_HEADER_CORRECTIONS: dict[int, tuple[str, int]] = {
    38639: ("२१४५", 2147),
    38823: ("९१६२", 2162),
    39637: ("२२१५", 2217),
    39715: ("२२२१", 2223),
    39880: ("२२१६", 2236),
    39915: ("२२१८", 2238),
    40484: ("२२७५", 2277),
    40702: ("२२९५", 2297),
    40971: ("२१११", 2311),
    40980: ("२११२", 2312),
    41082: ("२१३१८", 2318),
    41394: ("२३१६", 2336),
}

# Verified running-header / raga / section labels (1-based line -> normalized value).
SECTION_HEADERS: dict[int, str] = {
    40403: "poona_only",
    40574: "pandharpur_only",
    40790: "ghuman_only",
    40880: "granth_sahib_only",
    41312: "sabangi_only",
    41355: "other_sources",
    41409: "sakhi",
}

RAGA_NORM: dict[str, str] = {
    "राग टोड़ी": "राग टोड़ी",
    "राग गोड़": "राग गोंड",
    "राग सोरठि": "राग सोरठि",
    "राग गौड़ी": "राग गौड़ी",
    "राग माली गोडी": "राग माली गौड़ी",
    "राग रामगिरो": "राग रामगिरी",
    "राग आसावरी": "राग आसावरी",
    "राग बसंत": "राग बसंत",
    "- राग भैरू": "राग भैरव",
    "राग कनड़ो": "राग कानड़ा",
    "राग मारू षंभाइचो": "राग मारू खंभाइची",
    "राग परजीयौ": "राग परजियौ",
    "राग कल्याण": "राग कल्याण",
    "राग सारंग": "राग सारंग",
    "राग घनाश्री": "राग धनासरी",
}

NOISE_EXACT: frozenset[str] = frozenset(
    {
        "अनुक्रमणिका",
        "राग",
        "हिंदी पदावली",
        "क नकाय पवडत",
        '"-------',
        "-्च्ा",
        "-८2८---->>>>.",
        "टप",
        "ट्र",
        "र",
        "७",
        "९",
        "७०",
    }
)
PRINTER_SIG_RE = re.compile(r"^\*?\s*एन\s+(?:४२४७|ईरड७)")
RUNNING_HEADER_RE = re.compile(r"(?:नामदेव\s+(?:गाथा|गांथा|गाया)|^दर्द\s+नामदेव\s+गाया)")
PAGE_NUM_IN_HEADER_RE = re.compile(r"([८][०-९]{2})")


def _clean_line(text: str) -> str:
    return unicodedata.normalize("NFC", re.sub(r"[\t ]+", " ", text).strip())


def _is_noise_line(stripped: str) -> bool:
    if not stripped:
        return True
    if stripped in NOISE_EXACT:
        return True
    if PRINTER_SIG_RE.match(stripped):
        return True
    if RUNNING_HEADER_RE.search(stripped):
        return True
    if re.match(r"^[०-९]{1,3}$", stripped):
        return True
    if re.match(r"^[\-\"'.,:;<>|=\s]+$", stripped):
        return True
    return False


def _detect_page_number(stripped: str, current_page: int) -> int:
    if RUNNING_HEADER_RE.search(stripped):
        m = PAGE_NUM_IN_HEADER_RE.search(stripped)
        if m:
            val = int(m.group(1).translate(DEV2ASC))
            if current_page <= val <= 872:
                return val
        if "८ण्ट" in stripped and current_page == 807:
            return 808
        if current_page < 872:
            return current_page + 1
    elif re.match(r"^८[०-९]{2}$", stripped):
        val = int(stripped.translate(DEV2ASC))
        if current_page <= val <= 872:
            return val
    return current_page


def build_raw_padavali_document(
    *,
    manifest_path: Path = audit_guard.DEFAULT_PROVENANCE_PATH,
) -> dict[str, Any]:
    manifest = audit_guard.load_provenance_manifest(manifest_path)
    entry = next(
        (s for s in manifest["sources"] if s["id"] == LOCKED_PROVENANCE_ID),
        None,
    )
    if entry is None or entry["lock_status"] != "locked":
        raise RuntimeError(f"locked provenance entry {LOCKED_PROVENANCE_ID!r} missing or unlocked")

    snap_path = ROOT / entry["local_snapshot_path"]
    digests = audit_guard.file_digests(snap_path)
    if (
        digests["bytes"] != entry["bytes"]
        or digests["sha256"] != entry["sha256"]
        or digests["sha1"] != entry["sha1"]
    ):
        raise RuntimeError(f"locked Padavali OCR snapshot hash mismatch at {snap_path}")

    # Verify Appendix A starts strictly after END_LINE_1BASED.
    all_lines = snap_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if "परिशिष्ट" not in all_lines[END_LINE_1BASED]:
        raise RuntimeError(
            f"expected Appendix A marker at line {END_LINE_1BASED + 1}, got {all_lines[END_LINE_1BASED]!r}"
        )

    current_page = 807
    current_section = "core_ragas"
    current_raga: str | None = None
    active: dict[str, Any] | None = None
    raw_pads: list[dict[str, Any]] = []
    stripped_noise_count = 0
    header_repairs: list[dict[str, Any]] = []

    for lineno in range(START_LINE_1BASED, END_LINE_1BASED + 1):
        raw_line = all_lines[lineno - 1]
        stripped = _clean_line(raw_line)
        if not stripped:
            continue

        # Update page tracker from running header or standalone page marker before stripping.
        new_page = _detect_page_number(stripped, current_page)
        if new_page != current_page:
            current_page = new_page
            if active is not None and current_page > active["page_end"]:
                active["page_end"] = current_page

        if lineno in SECTION_HEADERS:
            current_section = SECTION_HEADERS[lineno]
            if current_section != "core_ragas":
                current_raga = None
            stripped_noise_count += 1
            continue

        if stripped in RAGA_NORM:
            current_raga = RAGA_NORM[stripped]
            stripped_noise_count += 1
            continue

        m = PAD_HEADER_RE.match(stripped)
        if m:
            raw_num_str = m.group(1)
            tail = m.group(2).strip()
            if lineno in OCR_HEADER_CORRECTIONS:
                expected_ocr, num = OCR_HEADER_CORRECTIONS[lineno]
                if raw_num_str != expected_ocr:
                    raise RuntimeError(
                        f"line {lineno}: expected OCR header {expected_ocr!r}, got {raw_num_str!r}"
                    )
                header_repairs.append(
                    {
                        "line": lineno,
                        "page": current_page,
                        "ocr_number": raw_num_str,
                        "repaired_number": num,
                    }
                )
            else:
                num = int(raw_num_str.translate(DEV2ASC))

            if tail in RAGA_NORM:
                current_raga = RAGA_NORM[tail]
                tail = ""

            if active is not None:
                active["ocr_line_end"] = lineno - 1
                raw_pads.append(active)

            active = {
                "source_number": num,
                "ocr_header_raw": stripped,
                "ocr_line_start": lineno,
                "ocr_line_end": lineno,
                "page_start": current_page,
                "page_end": current_page,
                "section": current_section,
                "raga": current_raga,
                "lines": [],
                "header_repaired": lineno in OCR_HEADER_CORRECTIONS,
                "bracket_pipe_repaired": "|" in stripped and stripped.endswith("|"),
            }
            if tail and not _is_noise_line(tail):
                active["lines"].append(tail)
            continue

        if _is_noise_line(stripped):
            stripped_noise_count += 1
            continue

        if active is None:
            stripped_noise_count += 1
            continue

        active["lines"].append(stripped)
        active["ocr_line_end"] = lineno
        if current_page > active["page_end"]:
            active["page_end"] = current_page

    if active is not None:
        raw_pads.append(active)

    # Strict numbering check: 2108..2337 (230/230, no gaps, no duplicates).
    nums = [p["source_number"] for p in raw_pads]
    expected_nums = list(range(FIRST_PAD_NUM, LAST_PAD_NUM + 1))
    if nums != expected_nums:
        missing = sorted(set(expected_nums) - set(nums))
        extra = sorted(set(nums) - set(expected_nums))
        raise RuntimeError(
            f"unexpected Padavali sequence: count={len(nums)} missing={missing[:10]} extra={extra[:10]}"
        )

    records: list[dict[str, Any]] = []
    section_counts: Counter[str] = Counter()
    raga_counts: Counter[str] = Counter()
    total_lines = 0

    for idx, pad in enumerate(raw_pads, 1):
        src_num = pad["source_number"]
        p_start, p_end = pad["page_start"], pad["page_end"]
        page_label = f"p. {p_start}" if p_start == p_end else f"pp. {p_start}-{p_end}"
        source_ref = f"1970 Shri Namdev Gatha {page_label} [{src_num}] (SantNamdev_202406 lines {pad['ocr_line_start']}-{pad['ocr_line_end']})"
        section_counts[pad["section"]] += 1
        if pad["raga"]:
            raga_counts[pad["raga"]] += 1

        lines = pad["lines"]
        if not lines:
            raise RuntimeError(f"empty verse lines for pad [{src_num}] at line {pad['ocr_line_start']}")
        total_lines += len(lines)

        notes: list[dict[str, str]] = []
        if pad["header_repaired"]:
            notes.append(
                {
                    "kind": "ocr_header_number",
                    "text": f"OCR header '{pad['ocr_header_raw']}' normalized to [{src_num}] (sequential check).",
                    "source_ref": source_ref,
                }
            )
        if pad["bracket_pipe_repaired"]:
            notes.append(
                {
                    "kind": "ocr_header_bracket",
                    "text": f"Closing bracket OCR'd as '|' in '{pad['ocr_header_raw']}'; parsed as [{src_num}].",
                    "source_ref": source_ref,
                }
            )
        if pad["section"] == "granth_sahib_only":
            notes.append(
                {
                    "kind": "sggs_crosswalk_candidate",
                    "text": "Source section 'केवल ग्रंथ साहब में प्राप्त होनेवाले पद' (ANOM-4.1-003); reconcile against locked raw/sggs.json in Phase 5.",
                    "source_ref": source_ref,
                }
            )

        rec: dict[str, Any] = {
            "uid": schema.make_uid("padavali", idx),
            "id": idx,
            "genre": "padavali",
            "source_family": "hindi_padavali",
            "scope": "canonical_core",
            "source_ref": source_ref,
            "source_sha256": entry["sha256"],
            "content_origin": "source_extracted",
            "source_number": src_num,
            "section": pad["section"],
            "raga": pad["raga"],
            "page_ref": f"1970 Gatha {page_label}",
            "ocr_line_start": pad["ocr_line_start"],
            "ocr_line_end": pad["ocr_line_end"],
            "refrain": lines[0],
            "lines": lines,
            "sources": [{"collection": "hindi_padavali", "ref": f"1970 Shri Namdev Gatha {page_label} [{src_num}]"}],
            "attribution": None,
            "notes": notes,
            "variants": [],
        }
        errs = schema.validate_raw_record(rec)
        if errs:
            raise RuntimeError(f"schema validation failed for {rec['uid']}: {errs}")
        records.append(rec)

    lock_errs = audit_guard.verify_record_source_hashes(records, manifest, require_locked=True)
    if lock_errs:
        raise RuntimeError(f"provenance lock check failed: {lock_errs[:5]}")

    if len(records) != EXPECTED_PAD_COUNT:
        raise RuntimeError(f"expected {EXPECTED_PAD_COUNT} pads, got {len(records)}")

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "source_family": "hindi_padavali",
        "provenance_id": LOCKED_PROVENANCE_ID,
        "source_sha256": entry["sha256"],
        "ocr_line_range": [START_LINE_1BASED, END_LINE_1BASED],
        "appendix_v4_status": "omitted_pending_source_identification",
        "counts": {
            "records": len(records),
            "lines": total_lines,
            "header_repairs": len(header_repairs),
            "stripped_noise_lines": stripped_noise_count,
        },
        "section_counts": dict(section_counts),
        "raga_counts": dict(raga_counts),
        "header_number_repairs": header_repairs,
        "records": records,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Extract Hindi Padavali [2108]-[2337] into data/namdev/raw/padavali.json."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/raw/padavali.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_raw_padavali_document()
    payload = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    if args.check:
        if not args.output.is_file():
            print(f"CHECK FAIL: missing {args.output}", file=sys.stderr)
            return 1
        if args.output.read_bytes() != payload:
            print(f"CHECK FAIL: {args.output} differs from deterministic regeneration", file=sys.stderr)
            return 1
        c = doc["counts"]
        print(
            f"Padavali raw check: PASS ({c['records']} pads, {c['lines']} lines, "
            f"{c['header_repairs']} header repairs, {c['stripped_noise_lines']} noise lines stripped)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"Padavali raw written: {args.output} ({c['records']} pads, {c['lines']} lines, "
        f"{c['header_repairs']} header repairs, {c['stripped_noise_lines']} noise lines stripped)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
