#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction, OCR repair map, provenance lock, and determinism tests for Hindi Padavali."""

from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import apply_ocr_repairs as aor  # noqa: E402
import audit_guard as ag  # noqa: E402
import parse_padavali as pp  # noqa: E402
import schema as sc  # noqa: E402

ROOT = NAMDEV_DIR.parents[1]
RAW_PATH = ROOT / "data" / "namdev" / "raw" / "padavali.json"
APPENDIX_PATH = ROOT / "data" / "namdev" / "raw" / "padavali_v4_appendix.json"
REPAIR_MAP_PATH = ROOT / "data" / "namdev" / "repair_map.json"
REPAIRED_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"


def _load_fixture() -> dict[str, object]:
    return json.loads((FIXTURES_DIR / "ocr_padavali_repair_fixture.json").read_text(encoding="utf-8"))


class PadavaliTests(unittest.TestCase):
    def test_raw_padavali_schema_counts_and_appendix_omission(self) -> None:
        fx = _load_fixture()
        self.assertEqual(
            hashlib.sha256(RAW_PATH.read_bytes()).hexdigest(),
            fx["expected_raw_sha256"],
        )
        raw_doc = json.loads(RAW_PATH.read_text(encoding="utf-8"))
        self.assertEqual(raw_doc["counts"], fx["expected_raw_counts"])
        self.assertEqual(raw_doc["section_counts"], fx["expected_section_counts"])
        self.assertEqual(raw_doc["source_sha256"], fx["locked_source_sha256"])

        recs = raw_doc["records"]
        self.assertEqual([r["source_number"] for r in recs], list(range(2108, 2338)))
        self.assertEqual([r["uid"] for r in recs], [f"namdev_padavali_{i}" for i in range(1, 231)])
        manifest = ag.load_provenance_manifest(ag.DEFAULT_PROVENANCE_PATH)
        self.assertEqual(ag.verify_record_source_hashes(recs, manifest, require_locked=True), [])
        for rec in recs:
            self.assertEqual(sc.validate_raw_record(rec), [], rec["uid"])

        appx = json.loads(APPENDIX_PATH.read_text(encoding="utf-8"))
        self.assertEqual(appx["status"], "omitted_pending_source_identification")
        self.assertEqual(appx["records"], [])
        self.assertEqual(appx["counts"], {"records": 0, "lines": 0})

    def test_repair_map_entries_and_provenance_lock(self) -> None:
        fx = _load_fixture()
        repair_map = json.loads(REPAIR_MAP_PATH.read_text(encoding="utf-8"))
        self.assertEqual(aor.validate_repair_map(repair_map), [])
        self.assertEqual(repair_map["source_sha256"], fx["locked_source_sha256"])
        self.assertEqual(len(repair_map["header_rules"]), 14)
        self.assertEqual(len(repair_map["line_delete_rules"]), 8)
        self.assertEqual(len(repair_map["targeted_line_rules"]), 1150)
        self.assertEqual(len(repair_map["global_literal_rules"]), 32)
        self.assertEqual(len(repair_map["page_ref_rules"]), 23)
        self.assertEqual(len(repair_map["unresolved_readings"]), 2)

    def test_repaired_padavali_counts_cleanliness_and_unresolved_notes(self) -> None:
        fx = _load_fixture()
        rep_doc = json.loads(REPAIRED_PATH.read_text(encoding="utf-8"))
        self.assertEqual(rep_doc["counts"], fx["expected_repaired_counts"])
        self.assertEqual(rep_doc["source_sha256"], fx["locked_source_sha256"])

        repair_map = json.loads(REPAIR_MAP_PATH.read_text(encoding="utf-8"))
        hits = rep_doc["rule_hit_counts"]
        for section in ("line_delete_rules", "targeted_line_rules", "page_ref_rules"):
            for rule in repair_map[section]:
                self.assertEqual(hits.get(rule["rule_id"], 0), 1, rule["rule_id"])
        for rule in repair_map["global_literal_rules"]:
            self.assertGreaterEqual(hits.get(rule["rule_id"], 0), 0, rule["rule_id"])

        recs = rep_doc["records"]
        by_uid = {r["uid"]: r for r in recs}
        manifest = ag.load_provenance_manifest(ag.DEFAULT_PROVENANCE_PATH)
        self.assertEqual(ag.verify_record_source_hashes(recs, manifest, require_locked=True), [])

        uncertain_notes = 0
        compiled_forbidden = [(p, re.compile(p)) for p in fx["forbidden_after_repair_patterns"]]
        for rec in recs:
            self.assertEqual(sc.validate_raw_record(rec), [], rec["uid"])
            self.assertTrue(rec["lines"], rec["uid"])
            self.assertEqual(rec["refrain"], rec["lines"][0], rec["uid"])
            for note in rec["notes"]:
                if note.get("kind") == "ocr_uncertain":
                    self.assertTrue(note.get("source_ref"))
                    uncertain_notes += 1
            for lidx, line in enumerate(rec["lines"]):
                self.assertEqual(line, unicodedata.normalize("NFC", line))
                self.assertEqual(line, line.strip())
                self.assertNotIn("  ", line)
                for pat_text, pat in compiled_forbidden:
                    self.assertIsNone(
                        pat.search(line),
                        f"forbidden pattern {pat_text!r} remained in {rec['uid']}[{lidx}]: {line!r}",
                    )
        self.assertEqual(uncertain_notes, fx["expected_repaired_counts"]["unresolved_count"])

        for sample in fx["deleted_noise_samples"]:
            lines = by_uid[sample["uid"]]["lines"]
            if "forbidden_substring" in sample:
                for line in lines:
                    self.assertNotIn(sample["forbidden_substring"], line)
            if "forbidden_exact_line" in sample:
                self.assertNotIn(sample["forbidden_exact_line"], lines)

        for spec in fx["expected_repaired_lines"]:
            line = by_uid[spec["uid"]]["lines"][spec["line_index"]]
            if "must_contain" in spec:
                self.assertIn(spec["must_contain"], line, f"{spec['uid']}[{spec['line_index']}]")
            if "must_end_with" in spec:
                self.assertTrue(
                    line.endswith(spec["must_end_with"]),
                    f"{spec['uid']}[{spec['line_index']}]: {line!r} does not end with {spec['must_end_with']!r}",
                )

    def test_deterministic_regeneration_hashes(self) -> None:
        raw_regen = (
            json.dumps(pp.build_raw_padavali_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(raw_regen).hexdigest(),
            hashlib.sha256(RAW_PATH.read_bytes()).hexdigest(),
        )
        rep_regen = (
            json.dumps(aor.build_repaired_padavali_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(rep_regen).hexdigest(),
            hashlib.sha256(REPAIRED_PATH.read_bytes()).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
