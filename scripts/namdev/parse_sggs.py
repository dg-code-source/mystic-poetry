#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic SGGS parser generating ``data/namdev/raw/sggs.json``.

Reads ONLY the SHA-256-locked SGGS witness
``data/namdev/.cache/sggs_banidb_writer13_locked.json`` and the canonical
61-hymn split spec from ``scripts/namdev/extract_sggs_candidates.py``.
Preserves verified Gurmukhi witness lines (``gurmukhi_lines``) and derives
normalized Devanagari original verse lines (``lines``) per site convention.

Output contains strictly source-extracted original verse and factual metadata
(``content_origin: "source_extracted"``); zero modern translations, glosses, or
editorial prose are imported or generated.

Usage:
    python3 scripts/namdev/parse_sggs.py
    python3 scripts/namdev/parse_sggs.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import extract_sggs_candidates as esc  # noqa: E402
import schema  # noqa: E402
import state  # noqa: E402

ROOT = HERE.parents[1]
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "raw" / "sggs.json"
EXPECTED_HYMN_COUNT = 61
EXPECTED_LINE_COUNT = 699
EXPECTED_ANG_COUNT = 33
EXPECTED_RAAG_COUNT = 18

RAAG_DEVANAGARI: dict[int, str] = {
    7: "राग गउड़ी",
    8: "राग आसा",
    9: "राग गूजरी",
    13: "राग सोरठि",
    14: "राग धनासरी",
    16: "राग टोडी",
    18: "राग तिलंग",
    20: "राग बिलावल",
    21: "राग गोंड",
    22: "राग रामकली",
    24: "राग माली गउड़ा",
    25: "राग मारू",
    28: "राग भैरउ",
    29: "राग बसंत",
    30: "राग सारंग",
    31: "राग मलार",
    32: "राग कानड़ा",
    34: "राग प्रभाती",
}

GURMUKHI_TO_DEVANAGARI: dict[str, str] = {
    # Independent vowels
    "\u0a05": "अ",
    "\u0a06": "आ",
    "\u0a07": "इ",
    "\u0a08": "ई",
    "\u0a09": "उ",
    "\u0a0a": "ऊ",
    "\u0a0f": "ए",
    "\u0a10": "ऐ",
    "\u0a13": "ओ",
    "\u0a14": "औ",
    # Consonants
    "\u0a15": "क",
    "\u0a16": "ख",
    "\u0a17": "ग",
    "\u0a18": "घ",
    "\u0a19": "ङ",
    "\u0a1a": "च",
    "\u0a1b": "छ",
    "\u0a1c": "ज",
    "\u0a1d": "झ",
    "\u0a1e": "ञ",
    "\u0a1f": "ट",
    "\u0a20": "ठ",
    "\u0a21": "ड",
    "\u0a22": "ढ",
    "\u0a23": "ण",
    "\u0a24": "त",
    "\u0a25": "थ",
    "\u0a26": "द",
    "\u0a27": "ध",
    "\u0a28": "न",
    "\u0a2a": "प",
    "\u0a2b": "फ",
    "\u0a2c": "ब",
    "\u0a2d": "भ",
    "\u0a2e": "म",
    "\u0a2f": "य",
    "\u0a30": "र",
    "\u0a32": "ल",
    "\u0a33": "ळ",
    "\u0a35": "व",
    "\u0a36": "श",
    "\u0a38": "स",
    "\u0a39": "ह",
    "\u0a5c": "ड़",
    # Vowel signs (matras)
    "\u0a3e": "ा",
    "\u0a3f": "ि",
    "\u0a40": "ी",
    "\u0a41": "ु",
    "\u0a42": "ू",
    "\u0a47": "े",
    "\u0a48": "ै",
    "\u0a4b": "ो",
    "\u0a4c": "ौ",
    # Signs
    "\u0a02": "ं",   # bindi -> Devanagari anusvara
    "\u0a70": "ं",   # tippi -> Devanagari anusvara
    "\u0a4d": "्",   # virama
    "\u0a75": "्य",  # yakash (subscript य)
    # Digits
    "\u0a66": "०",
    "\u0a67": "१",
    "\u0a68": "२",
    "\u0a69": "३",
    "\u0a6a": "४",
    "\u0a6b": "५",
    "\u0a6c": "६",
    "\u0a6d": "७",
    "\u0a6e": "८",
    "\u0a6f": "९",
    # Punctuation
    "\u0964": "।",
    "\u0965": "॥",
}

MATRA_CHARS = frozenset("\u0a3e\u0a3f\u0a40\u0a41\u0a42\u0a47\u0a48\u0a4b\u0a4c")
RAHAAO_MARKER_RE = re.compile(r"(?:^|\s|॥)रहाउ(?:\s|॥|$)")


def gurmukhi_to_devanagari(text: str) -> str:
    """Deterministically transliterate SGGS Gurmukhi Unicode to Devanagari.

    Handles verified SGGS edge cases from the locked Namdev witness:
    * ``ੲ + ਂ + ੀ`` (``ਜਾੲਂੀ``) -> ``ईं`` (independent vowel + anusvara);
    * ``BINDI + matra`` (e.g. ``ਗਨਂੀ``, ``ਚੰਦਂੀ``, ``ਸਂੀਗਾਰਾ``) -> ``matra + anusvara``;
    * ``ੜ + (ਿ?) + ੑ`` (udaat on rra) -> ``ढ़`` (+ ``ਿ`` when present);
    * ``(ਿ?) + ੑ`` (udaat subscript ``ह``) -> ``्ह`` (+ ``ਿ`` when present);
    * ``ੵ`` (yakash) -> ``्य``;
    * Gurmukhi digits ``੦–੯`` -> Devanagari digits ``०–९``.
    """
    src = unicodedata.normalize("NFC", text)
    out: list[str] = []
    i = 0
    n = len(src)

    while i < n:
        ch = src[i]

        # Independent IRI carrier (ੲ) combinations
        if ch == "\u0a72":
            if i + 2 < n and src[i + 1] == "\u0a02" and src[i + 2] == "\u0a40":
                out.append("ईं")
                i += 3
                continue
            if i + 1 < n and src[i + 1] == "\u0a40":
                out.append("ई")
                i += 2
                continue
            if i + 1 < n and src[i + 1] == "\u0a3f":
                out.append("इ")
                i += 2
                continue
            if i + 1 < n and src[i + 1] == "\u0a47":
                out.append("ए")
                i += 2
                continue
            raise ValueError(f"unhandled Gurmukhi IRI sequence at index {i} in {text!r}")

        # Udaat (U+0A51, historic subscript ha) with optional preceding sihari (ਿ)
        if ch == "\u0a51":
            # Case: consonant + ਿ + ੑ -> consonant + ्ह + ि  (or ड़ + ि + ੑ -> ढ़ि)
            if out and out[-1] == "ि":
                out.pop()
                if out and out[-1] == "ड़":
                    out[-1] = "ढ़"
                else:
                    out.append("्ह")
                out.append("ि")
            elif out and out[-1] == "ड़":
                out[-1] = "ढ़"
            else:
                out.append("्ह")
            i += 1
            continue

        # Bindi encoded BEFORE a vowel matra (e.g. ਗਨਂੀ -> गनीं)
        if ch == "\u0a02" and i + 1 < n and src[i + 1] in MATRA_CHARS:
            out.append(GURMUKHI_TO_DEVANAGARI[src[i + 1]])
            out.append("ं")
            i += 2
            continue

        if ch in GURMUKHI_TO_DEVANAGARI:
            out.append(GURMUKHI_TO_DEVANAGARI[ch])
            i += 1
            continue

        if ch == " ":
            out.append(" ")
            i += 1
            continue

        raise ValueError(f"unmapped character U+{ord(ch):04X} ({ch!r}) in {text!r}")

    result = re.sub(r" +", " ", "".join(out)).strip()
    if schema.GURMUKHI_RE.search(result):
        raise ValueError(f"Gurmukhi leakage remained after conversion: {result!r}")
    return unicodedata.normalize("NFC", result)


def build_raw_sggs_document(
    *,
    manifest_path: Path = audit_guard.DEFAULT_PROVENANCE_PATH,
) -> dict[str, Any]:
    manifest = audit_guard.load_provenance_manifest(manifest_path)
    entry = next(
        (s for s in manifest["sources"] if s["id"] == esc.LOCKED_PROVENANCE_ID),
        None,
    )
    if entry is None or entry["lock_status"] != "locked":
        raise RuntimeError(f"locked provenance entry {esc.LOCKED_PROVENANCE_ID!r} missing or unlocked")

    snap_path = ROOT / entry["local_snapshot_path"]
    digests = audit_guard.file_digests(snap_path)
    if (
        digests["bytes"] != entry["bytes"]
        or digests["sha256"] != entry["sha256"]
        or digests["sha1"] != entry["sha1"]
    ):
        raise RuntimeError(f"locked SGGS snapshot hash mismatch at {snap_path}")

    locked = json.loads(snap_path.read_text(encoding="utf-8"))
    by_sid: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in locked["lines"]:
        by_sid[int(row["shabadId"])].append(row)

    ordered_sids = sorted(
        by_sid.items(),
        key=lambda kv: min(esc._sort_key(x) for x in kv[1]),
    )

    hymn_groups: list[tuple[int, str | None, list[dict[str, Any]]]] = []
    for sid, rows in ordered_sids:
        rows_s = sorted(rows, key=esc._sort_key)
        if sid in esc.MERGED_SHABAD_SPLITS:
            cursor = 0
            for end_vid, part_label in esc.MERGED_SHABAD_SPLITS[sid]:
                chunk: list[dict[str, Any]] = []
                while cursor < len(rows_s):
                    chunk.append(rows_s[cursor])
                    cur_vid = int(rows_s[cursor]["verseId"])
                    cursor += 1
                    if cur_vid == end_vid:
                        break
                if not chunk or int(chunk[-1]["verseId"]) != end_vid:
                    raise RuntimeError(f"failed split on shabadId={sid} at verseId={end_vid}")
                hymn_groups.append((sid, part_label, chunk))
            if cursor != len(rows_s):
                raise RuntimeError(f"unconsumed lines after splitting shabadId={sid}")
        else:
            hymn_groups.append((sid, None, rows_s))

    records: list[dict[str, Any]] = []
    raag_counts: Counter[str] = Counter()
    all_angs: set[int] = set()
    total_lines = 0
    total_rahaao_lines = 0

    for idx, (sid, split_part, rows_s) in enumerate(hymn_groups, 1):
        angs = sorted({int(r["ang"]) for r in rows_s})
        all_angs.update(angs)
        ang_label = f"{angs[0]}" if len(angs) == 1 else f"{angs[0]}-{angs[-1]}"
        raag_obj = rows_s[0]["raag"]
        raag_id = int(raag_obj["raagId"])
        if raag_id not in RAAG_DEVANAGARI:
            raise RuntimeError(f"unmapped raagId={raag_id}")
        raga_hi = RAAG_DEVANAGARI[raag_id]
        raga_en = str(raag_obj["english"])
        raga_gurmukhi = str(raag_obj["unicode"])
        raag_counts[raga_en] += 1

        gurmukhi_lines = [unicodedata.normalize("NFC", re.sub(r" +", " ", r["unicode"]).strip()) for r in rows_s]
        devanagari_lines = [gurmukhi_to_devanagari(g) for g in gurmukhi_lines]
        verse_ids = [int(r["verseId"]) for r in rows_s]
        total_lines += len(devanagari_lines)

        end_match = esc.END_MARKER_RE.search(gurmukhi_lines[-1])
        if end_match is None:
            raise RuntimeError(f"missing end marker for shabadId={sid} part={split_part}")
        end_marker_g = end_match.group(0)
        end_marker_hi = gurmukhi_to_devanagari(end_marker_g)

        rahaao_indices = [i for i, line in enumerate(devanagari_lines) if RAHAAO_MARKER_RE.search(line)]
        total_rahaao_lines += len(rahaao_indices)

        part_suffix = f" ({split_part})" if split_part else ""
        source_ref = f"SGGS Ang {ang_label}, {raga_en}, BaniDB shabadId={sid}{part_suffix}"

        notes: list[dict[str, str]] = []
        if sid in esc.MERGED_SHABAD_SPLITS:
            notes.append(
                {
                    "kind": "source_split",
                    "text": (
                        f"BaniDB merges Raag Todee hymns ॥२॥१॥ and ॥२॥२॥ under shabadId={sid}; "
                        f"split part '{split_part}' per SGGS end markers (ANOM-2.1-001)."
                    ),
                    "source_ref": f"SGGS Ang {ang_label}, BaniDB shabadId={sid}",
                }
            )

        rec: dict[str, Any] = {
            "uid": schema.make_uid("shabad", idx),
            "id": idx,
            "genre": "shabad",
            "source_family": "sggs",
            "scope": "canonical_core",
            "source_ref": source_ref,
            "source_sha256": entry["sha256"],
            "content_origin": "source_extracted",
            "banidb_shabad_id": sid,
            "split_part": split_part,
            "ang": angs[0],
            "angs": angs,
            "verse_ids": verse_ids,
            "raga": raga_hi,
            "raga_id": raag_id,
            "raga_en": raga_en,
            "raga_gurmukhi": raga_gurmukhi,
            "rahaao_indices": rahaao_indices,
            "end_marker": end_marker_hi,
            "end_marker_gurmukhi": end_marker_g,
            "gurmukhi_lines": gurmukhi_lines,
            "lines": devanagari_lines,
            "sources": [{"collection": "sggs", "ref": source_ref}],
            "attribution": None,
            "notes": notes,
            "variants": [],
        }

        errs = schema.validate_raw_record(rec)
        if errs:
            raise RuntimeError(f"schema validation failed for {rec['uid']}: {errs}")
        records.append(rec)

    # Verify locked provenance hash mapping across all 61 records.
    lock_errs = audit_guard.verify_record_source_hashes(records, manifest, require_locked=True)
    if lock_errs:
        raise RuntimeError(f"provenance lock check failed: {lock_errs[:5]}")

    # Strict expected-count verification (stop rather than adjust silently).
    if len(records) != EXPECTED_HYMN_COUNT:
        raise RuntimeError(
            f"expected {EXPECTED_HYMN_COUNT} SGGS hymns, got {len(records)} — stopping for review"
        )
    if total_lines != EXPECTED_LINE_COUNT:
        raise RuntimeError(f"expected {EXPECTED_LINE_COUNT} lines, got {total_lines}")
    if len(all_angs) != EXPECTED_ANG_COUNT:
        raise RuntimeError(f"expected {EXPECTED_ANG_COUNT} angs, got {len(all_angs)}")
    if len(raag_counts) != EXPECTED_RAAG_COUNT:
        raise RuntimeError(f"expected {EXPECTED_RAAG_COUNT} raags, got {len(raag_counts)}")

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "source_family": "sggs",
        "provenance_id": esc.LOCKED_PROVENANCE_ID,
        "source_sha256": entry["sha256"],
        "counts": {
            "records": len(records),
            "lines": total_lines,
            "angs": len(all_angs),
            "raags": len(raag_counts),
            "rahaao_lines": total_rahaao_lines,
        },
        "raag_counts": dict(raag_counts),
        "transliteration_policy": {
            "script": "Devanagari (NFC normalized)",
            "gurmukhi_witness_preserved": True,
            "udaat_u0a51": "subscript ha (्ह); ड़ + ੑ -> ढ़; sihari reordered after ्ह/ढ़",
            "yakash_u0a75": "subscript ya (्य)",
            "iri_u0a72_combinations": "ਜਾੲਂੀ -> जाईं",
            "bindi_before_matra": "reordered to matra + anusvara (e.g. ਗਨਂੀ -> गनीं)",
            "digits": "Gurmukhi ੦–੯ -> Devanagari ०–९",
        },
        "records": records,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Parse 61 locked SGGS Namdev hymns into data/namdev/raw/sggs.json."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/raw/sggs.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_raw_sggs_document()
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
            f"SGGS raw check: PASS ({c['records']} hymns, {c['lines']} lines, "
            f"{c['angs']} angs, {c['raags']} raags, {c['rahaao_lines']} rahaao lines)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"SGGS raw written: {args.output} ({c['records']} hymns, {c['lines']} lines, "
        f"{c['angs']} angs, {c['raags']} raags, {c['rahaao_lines']} rahaao lines)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
