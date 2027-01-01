#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic Marathi Wikisource Abhangagatha parser -> ``data/namdev/raw/abhangagatha.json``.

Reads ONLY the SHA-256-locked MediaWiki snapshot
``data/namdev/.cache/wikisource_abhangagatha_rev173076.json``, strips all
MediaWiki templates, categories, empty wikilinks, and invisible directional
marks, handles verified line-wrap/concatenation defects (``#32``, ``#43–#48``),
and writes clean source-extracted raw records (``content_origin: "source_extracted"``).

Normalization rule (optional ``--normalize`` or enabled via Step 3.3 pass):
converts Marathi ASCII colon visarga (``:`` inside Devanagari words such as
``प्रात:काळी`` / ``दु:ख`` / ``मेघ:श्याम``) to Devanagari visarga ``ः`` (U+0903)
with rule-level counts logged in ``normalization_log``.

Usage:
    python3 scripts/namdev/parse_abhangagatha.py
    python3 scripts/namdev/parse_abhangagatha.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402
import state  # noqa: E402

ROOT = HERE.parents[1]
LOCKED_PROVENANCE_ID = "wikisource_mr_abhangagatha_locked"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "raw" / "abhangagatha.json"
EXPECTED_ABHANG_COUNT = 100

DEV2ASC = str.maketrans("०१२३४५६७८९", "0123456789")
POEM_BLOCK_RE = re.compile(r"<poem>(.*?)</poem>", re.S)
EMBEDDED_SPLIT_RE = re.compile(r"(?<=॥)\s+(?=[०-९]+\.\.\s+)")
ENTRY_HEAD_DOT_RE = re.compile(r"^([०-९]+)\.+\s*(.+)$")
ENTRY_HEAD_NODOT_RE = re.compile(r"^([०-९]+)\s+(.+)$")

# Split stanzas immediately after stanza-number markers (including verified
# single-danda typos on #9 ।४॥, #21 ॥७।, #24 ॥६।, #32 ॥५४। and spaced ॥ १॥).
STANZA_END_RE = re.compile(r"([॥।]\s*[०-९]+\s*[॥।])\s+")
SIGNATURE_RE = re.compile(r"नाम(?:ा|देव|्या|े|या)")
ASCII_VISARGA_RE = re.compile(r"(?<=[\u0900-\u097F]):(?=[\u0900-\u097F\s])")

TEMPLATE_LEAK_RE = re.compile(r"\{\{|\}\}|\[\[|\]\]|</?[a-z]+", re.I)

PUNCT_TYPO_NOTES: dict[int, str] = {
    9: "Source ending marker uses '।४॥' instead of '॥४॥' (preserved verbatim).",
    21: "Source ending marker uses '॥७।' instead of '॥७॥' (preserved verbatim).",
    24: "Source has 'सवे ४॥' and ending '॥६।' instead of '॥४॥' / '॥६॥' (preserved verbatim).",
    32: "Source wrapped onto a second line and stanza 5 marker reads '॥५४।' instead of '॥५॥' (preserved verbatim).",
}


def _clean_whitespace(text: str) -> str:
    return unicodedata.normalize("NFC", re.sub(r"[\t ]+", " ", text).strip())


def _normalize_text(text: str, norm_counts: dict[str, int]) -> str:
    # Strip invisible directional marks (ANOM-0.3-001)
    lrm_n = text.count("\u200e")
    if lrm_n:
        text = text.replace("\u200e", "")
        norm_counts["strip_lrm_u200e"] = norm_counts.get("strip_lrm_u200e", 0) + lrm_n

    # Replace ASCII colon used as Devanagari visarga (e.g., दु:ख -> दुःख, प्रात:काळी -> प्रातःकाळी)
    def _visarga_sub(m: re.Match[str]) -> str:
        norm_counts["ascii_colon_to_visarga_u0903"] = (
            norm_counts.get("ascii_colon_to_visarga_u0903", 0) + 1
        )
        return "ः"

    text = ASCII_VISARGA_RE.sub(_visarga_sub, text)
    return _clean_whitespace(text)


def extract_abhang_entries(wikitext: str) -> list[tuple[int, str, list[str]]]:
    """Extract ordered ``(number, raw_body, structural_flags)`` tuples from wikitext."""
    poem_match = POEM_BLOCK_RE.search(wikitext)
    if poem_match is None:
        raise RuntimeError("missing <poem>...</poem> block in Wikisource snapshot")
    body = poem_match.group(1)

    # 1. Join wrapped continuation lines onto the preceding numbered entry (#32).
    raw_lines = [line.strip() for line in body.splitlines() if line.strip()]
    joined: list[tuple[str, list[str]]] = []
    for line in raw_lines:
        if re.match(r"^[०-९]+\.?\s+", line):
            joined.append((line, []))
        else:
            if not joined:
                raise RuntimeError(f"orphan continuation line before first entry: {line[:60]!r}")
            prev_text, flags = joined[-1]
            flags.append("joined_wrapped_line")
            joined[-1] = (prev_text + " " + line, flags)

    # 2. Split concatenated double-dot entries (#44..#48 embedded on #43's line).
    expanded: list[tuple[str, list[str]]] = []
    for line, flags in joined:
        parts = EMBEDDED_SPLIT_RE.split(line)
        if len(parts) > 1:
            for p_idx, part in enumerate(parts):
                p_flags = ["split_embedded_entry"]
                if "joined_wrapped_line" in flags and p_idx == len(parts) - 1:
                    p_flags.append("joined_wrapped_line")
                expanded.append((part, p_flags))
        else:
            expanded.append((line, flags))

    entries: list[tuple[int, str, list[str]]] = []
    for chunk, flags in expanded:
        m = ENTRY_HEAD_DOT_RE.match(chunk) if re.match(r"^[०-९]+\.", chunk) else ENTRY_HEAD_NODOT_RE.match(chunk)
        if m is None:
            raise RuntimeError(f"unparsed Abhang entry: {chunk[:80]!r}")
        num = int(m.group(1).translate(DEV2ASC))
        text = m.group(2).strip()
        if num == 1 and not chunk.startswith("१."):
            flags = list(flags) + ["missing_number_period"]
        if TEMPLATE_LEAK_RE.search(text):
            raise RuntimeError(f"MediaWiki markup/HTML leaked into abhang #{num}: {text[:100]!r}")
        entries.append((num, text, flags))
    return entries


def build_raw_abhangagatha_document(
    *,
    manifest_path: Path = audit_guard.DEFAULT_PROVENANCE_PATH,
    normalize: bool = True,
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
        raise RuntimeError(f"locked Wikisource snapshot hash mismatch at {snap_path}")

    locked = json.loads(snap_path.read_text(encoding="utf-8"))
    revid = int(locked["revid"])
    pageid = int(locked["pageid"])
    raw_entries = extract_abhang_entries(locked["content"])

    nums = [n for n, _, _ in raw_entries]
    expected_seq = list(range(1, EXPECTED_ABHANG_COUNT + 1))
    if nums != expected_seq:
        raise RuntimeError(f"unexpected Abhang numbering sequence: count={len(nums)} min={min(nums)} max={max(nums)}")

    norm_counts: dict[str, int] = {
        "strip_lrm_u200e": 0,
        "ascii_colon_to_visarga_u0903": 0,
        "whitespace_collapsed": 0,
    }
    records: list[dict[str, Any]] = []
    total_lines = 0
    truncated_ids: list[int] = []
    with_signature = 0

    for num, raw_body, flags in raw_entries:
        cleaned_raw = _clean_whitespace(raw_body)
        if cleaned_raw != raw_body:
            norm_counts["whitespace_collapsed"] += 1
        body = _normalize_text(raw_body, norm_counts) if normalize else cleaned_raw
        stanzas = [
            s.strip()
            for s in STANZA_END_RE.sub(r"\1\n", body).splitlines()
            if s.strip()
        ]
        if not stanzas:
            raise RuntimeError(f"empty stanza list for abhang #{num}")

        # Verify zero template/HTML leakage and zero LRM marks
        for s_idx, stanza in enumerate(stanzas):
            if TEMPLATE_LEAK_RE.search(stanza):
                raise RuntimeError(f"markup leak in abhang #{num}[{s_idx}]")
            if normalize and "\u200e" in stanza:
                raise RuntimeError(f"LRM leakage in abhang #{num}[{s_idx}]")

        sig_present = bool(SIGNATURE_RE.search(body))
        if sig_present:
            with_signature += 1
        is_truncated = not bool(re.search(r"(?:॥[०-९]+॥|।[०-९]+॥|॥[०-९]+।)\s*$", stanzas[-1]))
        if is_truncated:
            truncated_ids.append(num)

        source_ref = f"mr.wikisource.org नामदेव अभंगगाथा revid={revid} #{num}"
        notes: list[dict[str, str]] = []
        if "joined_wrapped_line" in flags:
            notes.append(
                {
                    "kind": "source_layout",
                    "text": "Joined wrapped continuation line in Wikisource wikitext.",
                    "source_ref": source_ref,
                }
            )
        if "split_embedded_entry" in flags:
            notes.append(
                {
                    "kind": "source_layout",
                    "text": "Split from concatenated double-dot line (#43-#48) in Wikisource wikitext (ANOM-3.2-002).",
                    "source_ref": source_ref,
                }
            )
        if "missing_number_period" in flags:
            notes.append(
                {
                    "kind": "source_layout",
                    "text": "Entry #1 lacks trailing period after Devanagari numeral in Wikisource wikitext.",
                    "source_ref": source_ref,
                }
            )
        if num in PUNCT_TYPO_NOTES:
            notes.append(
                {
                    "kind": "source_punctuation_note",
                    "text": PUNCT_TYPO_NOTES[num],
                    "source_ref": source_ref,
                }
            )
        if num == 4:
            notes.append(
                {
                    "kind": "inline_parenthetical",
                    "text": "Source contains parenthetical '( म्ह.चारीवेद )'; retained verbatim pending editorial review (ANOM-3.2-003).",
                    "source_ref": source_ref,
                }
            )
        if is_truncated:
            notes.append(
                {
                    "kind": "truncated_witness",
                    "text": "Wikisource revid=173076 ends mid-line without closing stanza marker or signature (ANOM-3.2-001).",
                    "source_ref": source_ref,
                }
            )

        rec: dict[str, Any] = {
            "uid": schema.make_uid("abhang", num),
            "id": num,
            "genre": "abhang",
            "source_family": "wikisource_abhangagatha",
            "scope": "canonical_core",
            "source_ref": source_ref,
            "source_sha256": entry["sha256"],
            "content_origin": "source_extracted",
            "source_number": num,
            "pageid": pageid,
            "revid": revid,
            "refrain": stanzas[0],
            "signature_present": sig_present,
            "truncated": is_truncated,
            "lines": stanzas,
            "sources": [
                {
                    "collection": "wikisource_abhangagatha",
                    "ref": f"pageid={pageid}, revid={revid}, #{num}",
                }
            ],
            "attribution": None,
            "notes": notes,
            "variants": [],
        }
        errs = schema.validate_raw_record(rec)
        if errs:
            raise RuntimeError(f"schema validation failed for {rec['uid']}: {errs}")
        records.append(rec)
        total_lines += len(stanzas)

    lock_errs = audit_guard.verify_record_source_hashes(records, manifest, require_locked=True)
    if lock_errs:
        raise RuntimeError(f"provenance lock check failed: {lock_errs[:5]}")

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "source_family": "wikisource_abhangagatha",
        "provenance_id": LOCKED_PROVENANCE_ID,
        "source_sha256": entry["sha256"],
        "pageid": pageid,
        "revid": revid,
        "partial_witness": True,
        "counts": {
            "records": len(records),
            "lines": total_lines,
            "with_signature": with_signature,
            "truncated": len(truncated_ids),
            "duplicates_removed": 0,
        },
        "truncated_ids": truncated_ids,
        "normalization_log": {
            "nfc": True,
            "markup_and_templates_stripped": True,
            "zwnj_u200c_preserved": True,
            "rules": norm_counts,
        },
        "records": records,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Parse Marathi Wikisource Abhangagatha into data/namdev/raw/abhangagatha.json."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/raw/abhangagatha.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_raw_abhangagatha_document(normalize=True)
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
            f"Abhangagatha raw check: PASS ({c['records']} abhangs, {c['lines']} stanza lines, "
            f"{c['with_signature']} with signature, {c['truncated']} truncated)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"Abhangagatha raw written: {args.output} ({c['records']} abhangs, {c['lines']} stanza lines, "
        f"{c['with_signature']} with signature, {c['truncated']} truncated)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
