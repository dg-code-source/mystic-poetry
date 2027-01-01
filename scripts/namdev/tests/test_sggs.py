#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-check, normalization, deduplication, and determinism tests for SGGS."""

from __future__ import annotations

import difflib
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import audit_guard as ag  # noqa: E402
import extract_sggs_candidates as esc  # noqa: E402
import parse_sggs as ps  # noqa: E402
import schema as sc  # noqa: E402

ROOT = NAMDEV_DIR.parents[1]
CANDIDATES_PATH = ROOT / "data" / "namdev" / "canonical" / "sggs_candidates.json"
RAW_SGGS_PATH = ROOT / "data" / "namdev" / "raw" / "sggs.json"


def _load_fixture() -> dict[str, object]:
    return json.loads((FIXTURES_DIR / "sggs_transliteration_fixture.json").read_text(encoding="utf-8"))


class SggsTests(unittest.TestCase):
    def test_transliteration_golden_edge_cases(self) -> None:
        fx = _load_fixture()
        for src, expected in fx["transliteration_pairs"]:
            with self.subTest(src=src):
                self.assertEqual(ps.gurmukhi_to_devanagari(src), expected)

        # Unmapped character must raise instead of silently dropping text.
        with self.assertRaises(ValueError):
            ps.gurmukhi_to_devanagari("ਦੇਵਾ@")

        # Verb 'रहाउगो' must not trigger rahaao marker regex.
        self.assertIsNone(ps.RAHAAO_MARKER_RE.search(fx["rahaao_non_marker_line"]))
        self.assertIsNotNone(ps.RAHAAO_MARKER_RE.search("राम कहत जन कस न तरे ॥१॥ रहाउ ॥"))

    def test_live_raw_sggs_schema_counts_and_lock(self) -> None:
        fx = _load_fixture()
        doc = json.loads(RAW_SGGS_PATH.read_text(encoding="utf-8"))
        self.assertEqual(doc["counts"], fx["expected_counts"])
        self.assertEqual(doc["raag_counts"], fx["expected_raag_counts"])
        self.assertEqual(sum(doc["raag_counts"].values()), 61)

        recs = doc["records"]
        self.assertEqual(len(recs), 61)
        manifest = ag.load_provenance_manifest(ag.DEFAULT_PROVENANCE_PATH)
        self.assertEqual(ag.verify_record_source_hashes(recs, manifest, require_locked=True), [])

        for idx, rec in enumerate(recs, 1):
            self.assertEqual(sc.validate_raw_record(rec), [], rec["uid"])
            self.assertEqual(rec["uid"], f"namdev_shabad_{idx}")
            self.assertEqual(rec["id"], idx)
            self.assertEqual(len(rec["lines"]), len(rec["gurmukhi_lines"]))
            self.assertEqual(len(rec["lines"]), len(rec["verse_ids"]))
            self.assertEqual(len(rec["rahaao_indices"]), 1, rec["uid"])
            self.assertTrue(rec["raga"].startswith("राग "))
            self.assertTrue(rec["end_marker"].startswith("॥"))
            self.assertTrue(rec["source_ref"])

            for lidx, line in enumerate(rec["lines"]):
                self.assertEqual(line, line.strip())
                self.assertNotIn("  ", line)
                for ch in line:
                    self.assertTrue(
                        ch == " " or ("\u0900" <= ch <= "\u097f"),
                        f"unexpected char U+{ord(ch):04X} in {rec['uid']}[{lidx}]",
                    )

    def test_cross_check_candidates_and_todee_split(self) -> None:
        fx = _load_fixture()
        cands = json.loads(CANDIDATES_PATH.read_text(encoding="utf-8"))["candidates"]
        recs = json.loads(RAW_SGGS_PATH.read_text(encoding="utf-8"))["records"]
        self.assertEqual(len(cands), 61)
        self.assertEqual(len(recs), 61)

        for cand, rec in zip(cands, recs):
            self.assertEqual(cand["candidate_uid"], rec["uid"])
            self.assertEqual(cand["banidb_shabad_id"], rec["banidb_shabad_id"])
            self.assertEqual(cand["split_part"], rec["split_part"])
            self.assertEqual(cand["angs"], rec["angs"])
            self.assertEqual(cand["line_count"], len(rec["lines"]))
            self.assertEqual(cand["verse_id_min"], rec["verse_ids"][0])
            self.assertEqual(cand["verse_id_max"], rec["verse_ids"][-1])
            self.assertEqual(cand["end_marker"], rec["end_marker_gurmukhi"])
            self.assertEqual(cand["source_sha256"], rec["source_sha256"])

        by_uid = {r["uid"]: r for r in recs}
        for spec in fx["todee_split"]:
            rec = by_uid[spec["uid"]]
            self.assertEqual(rec["banidb_shabad_id"], spec["banidb_shabad_id"])
            self.assertEqual(rec["split_part"], spec["split_part"])
            self.assertEqual(len(rec["lines"]), spec["line_count"])
            self.assertEqual(rec["end_marker"], spec["end_marker"])
            if spec["split_part"] is not None:
                self.assertTrue(any(n["kind"] == "source_split" for n in rec["notes"]))

    def test_no_internal_sggs_duplication(self) -> None:
        recs = json.loads(RAW_SGGS_PATH.read_text(encoding="utf-8"))["records"]
        vids = [v for r in recs for v in r["verse_ids"]]
        self.assertEqual(len(set(vids)), 699)
        self.assertEqual(len({r["uid"] for r in recs}), 61)
        self.assertEqual(len({r["lines"][0] for r in recs}), 61)
        self.assertEqual(len({r["source_ref"] for r in recs}), 61)

        norm = [
            re.sub(r"[॥।०-९\s]+", "", " ".join(r["lines"]))
            for r in recs
        ]
        self.assertEqual(len(set(norm)), 61)
        for i in range(len(norm)):
            for j in range(i + 1, len(norm)):
                ratio = difflib.SequenceMatcher(None, norm[i], norm[j]).ratio()
                self.assertLess(
                    ratio,
                    0.50,
                    f"unexpected near-duplicate inside SGGS: {recs[i]['uid']} vs {recs[j]['uid']} ({ratio:.3f})",
                )

    def test_deterministic_regeneration_hashes(self) -> None:
        cand_bytes = (
            json.dumps(esc.build_candidates_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        raw_bytes = (
            json.dumps(ps.build_raw_sggs_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")

        self.assertEqual(
            hashlib.sha256(cand_bytes).hexdigest(),
            hashlib.sha256(CANDIDATES_PATH.read_bytes()).hexdigest(),
        )
        self.assertEqual(
            hashlib.sha256(raw_bytes).hexdigest(),
            hashlib.sha256(RAW_SGGS_PATH.read_bytes()).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
