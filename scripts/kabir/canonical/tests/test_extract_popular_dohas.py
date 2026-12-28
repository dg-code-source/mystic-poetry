# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.7 popular doha freeze."""

import hashlib
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import extract_sources, schema  # noqa: E402


class PopularDohaExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_popular_dohas()
        cls.records = cls.document["records"]

    def test_counts_order_and_supplemental_scope(self):
        document = self.document
        records = self.records
        filename = extract_sources.POPULAR_DOHA_SOURCE
        self.assertEqual(document["collection"], "popular_doha")
        self.assertEqual(document["count"], schema.TARGET_POPULAR_DOHA_COUNT)
        self.assertEqual(document["main_count"], schema.TARGET_POPULAR_DOHA_COUNT)
        self.assertEqual(
            document["main_line_count"], schema.TARGET_POPULAR_DOHA_COUNT * 2
        )
        self.assertEqual(document["scope"], "supplemental_popular")
        self.assertEqual(
            document["selection_note"],
            "Popular selection (curated, not complete/exhaustive)",
        )
        self.assertEqual(len(records), schema.TARGET_POPULAR_DOHA_COUNT)
        self.assertEqual(
            [record["order"] for record in records],
            list(range(1, schema.TARGET_POPULAR_DOHA_COUNT + 1)),
        )
        self.assertEqual(
            [record["doha_number"] for record in records],
            list(range(1, schema.TARGET_POPULAR_DOHA_COUNT + 1)),
        )
        self.assertEqual(
            len({record["composition_id"] for record in records}),
            schema.TARGET_POPULAR_DOHA_COUNT,
        )
        self.assertEqual(
            {record["scope"] for record in records}, {"supplemental_popular"}
        )

        for number, record in enumerate(records, 1):
            source_ref = f"{filename}#{number}"
            self.assertEqual(record["composition_id"], f"popular_doha_{number}")
            self.assertEqual(record["title"], f"दोहा {number}")
            self.assertEqual(record["source_ref"], source_ref)
            self.assertEqual(
                record["sources"],
                [{"collection": "popular_doha", "ref": source_ref}],
            )
            self.assertIsNone(record["end_marker"])
            self.assertEqual(record["notes"], [])
            self.assertEqual(record["variants"], [])

    def test_all_84_are_two_clean_doha_lines_without_navigation(self):
        line_counts = Counter()
        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            lines = record["lines"]
            line_counts[len(lines)] += 1
            self.assertEqual(len(lines), 2)
            self.assertTrue(lines[0].endswith("।"))
            self.assertFalse(lines[0].endswith("॥"))
            self.assertEqual(lines[0].count("॥"), 0)
            self.assertTrue(lines[1].endswith("॥"))
            self.assertEqual(lines[1].count("॥"), 1)
            for line in lines:
                self.assertTrue(line.strip())
                self.assertNotIn("\n", line)
                for token in (
                    "<",
                    ">",
                    "⟪",
                    "⟫",
                    "&nbsp;",
                    "दोहे : भक्त कबीर जी",
                    "Dohe Bhagat Kabir Ji in Hindi",
                ):
                    self.assertNotIn(token, line)
                self.assertNotEqual(len(line), 1)
        self.assertEqual(
            line_counts, Counter({2: schema.TARGET_POPULAR_DOHA_COUNT})
        )
        self.assertEqual(
            sum(len(record["lines"]) for record in self.records),
            schema.TARGET_POPULAR_DOHA_COUNT * 2,
        )

        first = self.records[0]
        self.assertEqual(
            first["lines"],
            [
                "अन्तर्यामी एक तुम, आत्मा के आधार ।",
                "जो तुम छोड़ो हाथ तो, कौन उतारे पार ॥",
            ],
        )
        last = self.records[-1]
        self.assertEqual(
            last["lines"],
            [
                "हीरा वहाँ न खोलिये, जहाँ कुंजड़ों की हाट ।",
                "बांधो चुप की पोटरी, लागहु अपनी बाट ॥",
            ],
        )

    def test_extracted_lines_match_all_84_current_published_dohas(self):
        published = json.loads(
            (ROOT / "data" / "kabir" / "kabir_data.json").read_text(
                encoding="utf-8"
            )
        )
        published_dohas = sorted(
            (
                item
                for item in published.values()
                if item.get("genre") == "doha"
            ),
            key=lambda item: item["id"],
        )
        self.assertEqual(
            len(published_dohas), schema.TARGET_POPULAR_DOHA_COUNT
        )
        self.assertEqual(
            [record["doha_number"] for record in self.records],
            [item["id"] for item in published_dohas],
        )
        self.assertEqual(
            [record["lines"] for record in self.records],
            [item["lines"] for item in published_dohas],
        )

    def test_artifact_matches_fresh_extraction_and_source_hash(self):
        second = extract_sources.extract_popular_dohas()
        serialized = extract_sources.serialize_document(self.document)
        self.assertEqual(serialized, extract_sources.serialize_document(second))
        artifact = (
            ROOT
            / "data"
            / "kabir"
            / "canonical"
            / "raw"
            / "popular_dohas.json"
        )
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_POPULAR_DOHA_COUNT)
        self.assertEqual(loaded["scope"], "supplemental_popular")

        filename = extract_sources.POPULAR_DOHA_SOURCE
        self.assertEqual(
            [entry["path"] for entry in self.document["source_files"]],
            [f"data/kabir/raw/html/{filename}"],
        )
        entry = self.document["source_files"][0]
        data = (ROOT / entry["path"]).read_bytes()
        self.assertEqual(entry["bytes"], len(data))
        self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
