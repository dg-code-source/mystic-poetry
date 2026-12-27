# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.1 SGGS shabad extraction."""

import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import extract_sources, schema  # noqa: E402


class SggsShabadExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_sggs_shabads()
        cls.records = cls.document["records"]

    def test_counts_and_source_order(self):
        self.assertEqual(self.document["collection"], "sggs_shabad")
        self.assertEqual(self.document["schema_version"], schema.SCHEMA_VERSION)
        self.assertEqual(self.document["count"], schema.TARGET_SGGS_SHABAD_COUNT)
        self.assertEqual(len(self.records), schema.TARGET_SGGS_SHABAD_COUNT)
        self.assertEqual([r["order"] for r in self.records], list(range(1, 151)))
        self.assertEqual([r["shabad_number"] for r in self.records], list(range(1, 151)))
        source_numbers = [r["source_number"] for r in self.records]
        self.assertEqual(
            source_numbers,
            [n if n != 26 else None for n in range(1, 151)],
        )
        self.assertEqual(len({r["composition_id"] for r in self.records}), 150)

    def test_unnumbered_26_title_and_end_marker(self):
        record = self.records[25]
        self.assertEqual(record["composition_id"], "sggs_shabad_26")
        self.assertIsNone(record["source_number"])
        self.assertEqual(record["title"], "गज साढे तै तै धोतीआ तिहरे पाइनि तग")
        self.assertTrue(record["lines"][-1].endswith("॥४॥२॥476॥"))
        self.assertTrue(
            extract_sources.to_ascii_digits(record["lines"][-1]).endswith("॥4॥2॥476॥")
        )
        self.assertEqual(
            record["end_marker"],
            {"raw": "॥४॥२॥476॥", "numbers": [4, 2, 476]},
        )
        self.assertEqual(record["source_ref"], "HindiShabadBhagatKabir.html#26")
        self.assertEqual(record["notes"], [])

    def test_150_final_note_is_stripped_and_preserved(self):
        record = self.records[149]
        self.assertEqual(len(record["lines"]), 10)
        self.assertTrue(record["lines"][-1].endswith("॥४॥१॥1196॥"))
        self.assertEqual(record["end_marker"]["numbers"], [4, 1, 1196])
        self.assertTrue(all("नोट" not in line for line in record["lines"]))
        self.assertEqual(len(record["notes"]), 1)
        note = record["notes"][0]
        self.assertEqual(note["kind"], "source_note")
        self.assertIn("(नोट=", note["text"])
        self.assertIn("शामिल हैं", note["text"])
        self.assertEqual(note["source_ref"], "HindiShabadBhagatKabir.html#150")

    def test_headings_and_end_marker_metadata(self):
        self.assertEqual(self.records[0]["title"], "जननी जानत सुतु बडा होतु है")
        self.assertEqual(self.records[0]["end_marker"], {"raw": "॥91॥", "numbers": [91]})
        self.assertEqual(self.records[135]["title"], "रामु सिमरु पछुताहिगा मन")
        self.assertEqual(self.records[148]["end_marker"]["numbers"], [3, 6, 1194])

    def test_every_record_is_schema_valid_and_clean(self):
        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            self.assertEqual(record["sources"][0]["collection"], "sggs_shabad")
            self.assertEqual(
                record["source_ref"],
                f"HindiShabadBhagatKabir.html#{record['order']}",
            )
            self.assertIsNotNone(record["end_marker"])
            self.assertTrue(record["lines"])
            for line in record["lines"]:
                self.assertNotIn("<", line)
                self.assertNotIn(">", line)
                self.assertNotIn("&nbsp;", line)
                self.assertNotIn("भक्त कबीर जी", line)
                self.assertNotIn("Bhagat Kabir Ji", line)

    def test_document_is_deterministic_and_matches_generated_artifact(self):
        second = extract_sources.extract_sggs_shabads()
        first_text = extract_sources.serialize_document(self.document)
        self.assertEqual(first_text, extract_sources.serialize_document(second))

        source = ROOT / "data" / "kabir" / "raw" / "html" / "HindiShabadBhagatKabir.html"
        expected_sha = hashlib.sha256(source.read_bytes()).hexdigest()
        self.assertEqual(self.document["source_files"][0]["sha256"], expected_sha)
        self.assertEqual(
            self.document["source_files"][0]["path"],
            "data/kabir/raw/html/HindiShabadBhagatKabir.html",
        )

        artifact = ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_shabads.json"
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), first_text)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_SGGS_SHABAD_COUNT)


if __name__ == "__main__":
    unittest.main()
