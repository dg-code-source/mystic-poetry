#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract the deterministic 61-hymn SGGS Namdev candidate index from locked cache.

Reads ONLY the SHA-256-locked snapshot at
``data/namdev/.cache/sggs_banidb_writer13_locked.json`` (never polls live APIs),
verifies its hash against ``data/namdev/provenance_manifest.json``, splits the
single merged BaniDB entry ``shabadId=2754`` (Raag Todee, Ang 718) at
``verseId=30799`` (``॥੨॥੧॥`` / ``॥੨॥੨॥``), and writes
``data/namdev/canonical/sggs_candidates.json`` atomically.

Usage:
    python3 scripts/namdev/extract_sggs_candidates.py
    python3 scripts/namdev/extract_sggs_candidates.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402
import state  # noqa: E402

ROOT = HERE.parents[1]
LOCKED_PROVENANCE_ID = "sggs_banidb_writer13_locked"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "canonical" / "sggs_candidates.json"

# Verified split rule for merged BaniDB shabadId=2754 (ANOM-2.1-001).
MERGED_SHABAD_SPLITS: dict[int, tuple[tuple[int, str], ...]] = {
    2754: (
        (30799, "a"),  # lines up to and including ॥੨॥੧॥
        (30805, "b"),  # lines up to and including ॥੨॥੨॥
    ),
}

END_MARKER_RE = re.compile(r"॥[੦-੯]+॥[੦-੯]+(?:॥[੦-੯]+)*॥")


def _sort_key(row: dict[str, Any]) -> tuple[int, int, int]:
    return (int(row["ang"]), int(row["lineNo"]), int(row["verseId"]))


def build_candidates_document(
    *,
    manifest_path: Path = audit_guard.DEFAULT_PROVENANCE_PATH,
) -> dict[str, Any]:
    manifest = audit_guard.load_provenance_manifest(manifest_path)
    entry = next(
        (s for s in manifest["sources"] if s["id"] == LOCKED_PROVENANCE_ID),
        None,
    )
    if entry is None:
        raise RuntimeError(f"missing provenance entry: {LOCKED_PROVENANCE_ID}")
    if entry["lock_status"] != "locked":
        raise RuntimeError(f"provenance entry {LOCKED_PROVENANCE_ID} is not locked")

    snap_path = ROOT / entry["local_snapshot_path"]
    if not snap_path.is_file():
        raise RuntimeError(f"missing locked SGGS cache snapshot: {snap_path}")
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

    # Order shabads by canonical SGGS ang/line/verse position.
    ordered_sids = sorted(
        by_sid.items(),
        key=lambda kv: min(_sort_key(x) for x in kv[1]),
    )

    hymn_groups: list[tuple[int, str | None, list[dict[str, Any]]]] = []
    for sid, rows in ordered_sids:
        rows_s = sorted(rows, key=_sort_key)
        if sid in MERGED_SHABAD_SPLITS:
            split_specs = MERGED_SHABAD_SPLITS[sid]
            cursor = 0
            for end_vid, part_label in split_specs:
                chunk: list[dict[str, Any]] = []
                while cursor < len(rows_s):
                    chunk.append(rows_s[cursor])
                    cur_vid = int(rows_s[cursor]["verseId"])
                    cursor += 1
                    if cur_vid == end_vid:
                        break
                if not chunk or int(chunk[-1]["verseId"]) != end_vid:
                    raise RuntimeError(
                        f"failed to split shabadId={sid} at verseId={end_vid}"
                    )
                hymn_groups.append((sid, part_label, chunk))
            if cursor != len(rows_s):
                raise RuntimeError(f"unconsumed lines after splitting shabadId={sid}")
        else:
            hymn_groups.append((sid, None, rows_s))

    candidates: list[dict[str, Any]] = []
    raag_counts: Counter[str] = Counter()
    total_lines = 0

    for idx, (sid, split_part, rows_s) in enumerate(hymn_groups, 1):
        angs = sorted({int(r["ang"]) for r in rows_s})
        raag = rows_s[0]["raag"]
        raag_en = str(raag.get("english") if isinstance(raag, dict) else raag)
        raag_id = raag.get("raagId") if isinstance(raag, dict) else None
        raag_gurmukhi = raag.get("unicode") if isinstance(raag, dict) else None
        end_line = rows_s[-1]["unicode"]
        marker_match = END_MARKER_RE.search(end_line)
        if marker_match is None:
            raise RuntimeError(f"missing SGGS end marker for shabadId={sid} part={split_part}")
        all_markers = [
            m.group(0)
            for r in rows_s
            for m in END_MARKER_RE.finditer(r["unicode"])
        ]
        if len(all_markers) != 1:
            raise RuntimeError(
                f"expected exactly 1 end marker in shabadId={sid} part={split_part}, got {all_markers}"
            )
        raag_counts[raag_en] += 1
        total_lines += len(rows_s)
        ang_label = f"{angs[0]}" if len(angs) == 1 else f"{angs[0]}-{angs[-1]}"
        part_suffix = f" ({split_part})" if split_part else ""
        candidates.append(
            {
                "candidate_order": idx,
                "candidate_uid": schema.make_uid("shabad", idx),
                "banidb_shabad_id": sid,
                "split_part": split_part,
                "angs": angs,
                "raag_id": raag_id,
                "raag_en": raag_en,
                "raag_gurmukhi": raag_gurmukhi,
                "line_count": len(rows_s),
                "verse_id_min": int(rows_s[0]["verseId"]),
                "verse_id_max": int(rows_s[-1]["verseId"]),
                "end_marker": marker_match.group(0),
                "first_line_gurmukhi": rows_s[0]["unicode"],
                "source_ref": f"SGGS Ang {ang_label}, BaniDB shabadId={sid}{part_suffix}",
                "source_sha256": entry["sha256"],
                "provenance_id": LOCKED_PROVENANCE_ID,
            }
        )

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "source_family": "sggs",
        "provenance_id": LOCKED_PROVENANCE_ID,
        "source_sha256": entry["sha256"],
        "counts": {
            "banidb_shabad_ids": len(ordered_sids),
            "canonical_hymns": len(candidates),
            "lines": total_lines,
            "angs": len(locked["angs"]),
            "raags": len(raag_counts),
        },
        "raag_counts": dict(raag_counts),
        "merged_splits": {
            str(sid): [{"end_verse_id": v, "part": p} for v, p in specs]
            for sid, specs in MERGED_SHABAD_SPLITS.items()
        },
        "extra_attributions_excluded": [
            {
                "ref": "SGGS Ang 1375-1376, Salok Bhagat Kabir Ji #212-213 (shabadId=5180, verseIds 58469-58472)",
                "banidb_writer_id": 12,
                "existing_repo_uids": ["kabir_salok_212", "kabir_salok_213"],
                "disposition": "excluded_from_sggs_shabad_count_kept_in_kabir",
                "linked_anomaly": "ANOM-2.1-002",
            }
        ],
        "candidates": candidates,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build or check data/namdev/canonical/sggs_candidates.json from locked SGGS cache."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/canonical/sggs_candidates.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_candidates_document()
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
            f"SGGS candidates check: PASS ({c['canonical_hymns']} hymns from "
            f"{c['banidb_shabad_ids']} BaniDB IDs, {c['lines']} lines, {c['angs']} angs, {c['raags']} raags)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"SGGS candidates written: {args.output} ({c['canonical_hymns']} hymns from "
        f"{c['banidb_shabad_ids']} BaniDB IDs, {c['lines']} lines, {c['angs']} angs, {c['raags']} raags)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
