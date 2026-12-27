# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.2 SGGS salok extraction."""

import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import extract_sources, schema  # noqa: E402


class SggsSalokExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_sggs_saloks()
        cls.records = cls.document["records"]
        cls.canonical = cls.records[: schema.TARGET_SGGS_SALOK_CANONICAL_COUNT]
        cls.supplemental = cls.records[schema.TARGET_SGGS_SALOK_CANONICAL_COUNT :]

    def test_counts_and_canonical_sequence(self):
        self.assertEqual(self.document["collection"], "sggs_salok")
        self.assertEqual(self.document["count"], schema.TARGET_SGGS_SALOK_TOTAL_RECORDS)
        self.assertEqual(self.document["canonical_count"], 243)
        self.assertEqual(self.document["supplemental_count"], 2)
        self.assertEqual(len(self.canonical), 243)
        self.assertEqual([r["salok_number"] for r in self.canonical], list(range(1, 244)))
        self.assertEqual([r["end_marker"]["numbers"] for r in self.canonical], [[n] for n in range(1, 244)])
        self.assertTrue(all(r["canonical"] for r in self.canonical))
        self.assertTrue(all(len(r["lines"]) == 2 for r in self.canonical))
        self.assertEqual(self.canonical[-1]["lines"][-1][-5:], "॥२४३॥")

    def test_headings_preserved_on_the_following_salok(self):
        heading_map = {
            209: ["महला ५ ॥"],
            210: ["महला ५ ॥"],
            211: ["महला ५ ॥"],
            214: ["महला ५ ॥"],
            220: ["मः ३ ॥"],
            221: ["मः ५ ॥"],
        }
        for number, expected in heading_map.items():
            self.assertEqual(self.canonical[number - 1]["source_headings"], expected)
        all_headings = [
            h for record in self.canonical for h in record["source_headings"]
        ]
        self.assertEqual(sum(len(r["source_headings"]) for r in self.canonical), 6)
        self.assertIn("मः ३ ॥", all_headings)
        self.assertTrue(all("॥" not in line or not line.startswith(("महला ", "मः ")) for r in self.canonical for line in r["lines"]))

    def test_other_author_attributions(self):
        attributed = [r for r in self.canonical if "attribution" in r]
        self.assertEqual([r["salok_number"] for r in attributed], [212, 213, 220, 242])
        for record in attributed:
            number = record["salok_number"]
            expected = schema.OTHER_AUTHOR_SALOKS[number]
            self.assertEqual(record["attribution"]["author"], expected["author"])
            self.assertEqual(record["author"], expected["author"])
        self.assertEqual(self.canonical[211]["author"], "Nama")
        self.assertEqual(self.canonical[212]["author"], "Nama")
        self.assertIn("Mahalla 3", self.canonical[219]["attribution"]["author"])
        self.assertEqual(self.canonical[241]["author"], "Ravidas")
        self.assertEqual(
            sum(1 for r in self.canonical if r["author"] == "Kabir"),
            239,
        )

    def test_appended_extras_are_outside_canonical(self):
        self.assertEqual(len(self.supplemental), 2)
        first, second = self.supplemental
        self.assertEqual(first["composition_id"], "sggs_salok_supplement_1")
        self.assertEqual(second["composition_id"], "sggs_salok_supplement_2")
        self.assertEqual(first["order"], 244)
        self.assertEqual(second["order"], 245)
        self.assertFalse(first["canonical"])
        self.assertFalse(second["canonical"])
        self.assertEqual(first["section"], "outside_canonical")
        self.assertEqual(first["source_headings"], ["सलोक कबीर ॥"])
        self.assertEqual(first["sources"][0]["collection"], "sggs_salok_supplement")
        self.assertEqual(second["sources"][0]["collection"], "sggs_salok_supplement")
        self.assertIn("गगन दमामा", first["lines"][0])
        self.assertIn("सूरा सो पहिचानीऐ", second["lines"][0])
        self.assertEqual(first["end_marker"]["numbers"], [1])
        self.assertEqual(second["end_marker"]["numbers"], [2, 2])
        self.assertEqual(second["end_marker"]["raw"], "॥२॥२॥")

    def test_final_source_note_is_stripped_and_preserved(self):
        last = self.records[-1]
        self.assertEqual(len(last["notes"]), 1)
        note = last["notes"][0]
        self.assertEqual(note["kind"], "source_note")
        self.assertIn("(नोट=", note["text"])
        self.assertIn("सलोक/श्लोक", note["text"])
        for record in self.records:
            for line in record["lines"]:
                self.assertNotIn("(नोट=", line)
                self.assertNotIn("शामिल हैं)", line)

    def test_every_record_is_schema_valid_and_clean(self):
        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            self.assertEqual(len(record["lines"]), 2)
            self.assertIsNotNone(record["end_marker"])
            for line in record["lines"]:
                self.assertNotIn("<", line)
                self.assertNotIn(">", line)
                self.assertNotIn("&nbsp;", line)
                self.assertNotIn("Salok Bhagat Kabir Ji in Hindi", line)
                self.assertNotIn("भक्त कबीर जी", line)

    def test_artifact_matches_fresh_extraction_and_source_hash(self):
        second = extract_sources.extract_sggs_saloks()
        serialized = extract_sources.serialize_document(self.document)
        self.assertEqual(serialized, extract_sources.serialize_document(second))
        source = ROOT / "data" / "kabir" / "raw" / "html" / "HindiSalokBhagatKabir.html"
        self.assertEqual(
            self.document["source_files"][0]["sha256"],
            hashlib.sha256(source.read_bytes()).hexdigest(),
        )
        artifact = ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_saloks.json"
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_SGGS_SALOK_TOTAL_RECORDS)


if __name__ == "__main__":
    unittest.main()
