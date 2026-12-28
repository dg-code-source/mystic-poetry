# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.5 Granthavali Ramaini extraction."""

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


class GranthavaliRamainiExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_granthavali_ramainis()
        cls.records = cls.document["records"]
        cls.by_key = {record["ramaini_key"]: record for record in cls.records}

    def test_counts_order_and_frozen_section_targets(self):
        self.assertEqual(self.document["collection"], "gv_ramaini")
        self.assertEqual(self.document["count"], schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(self.document["ramaini_count"], schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(self.document["main_count"], schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(len(self.records), schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(
            [record["order"] for record in self.records],
            list(range(1, schema.TARGET_GV_RAMAINI_COUNT + 1)),
        )
        self.assertEqual(
            [record["ramaini_key"] for record in self.records],
            list(schema.GV_RAMAINI_KEYS),
        )
        self.assertEqual(
            len({record["composition_id"] for record in self.records}),
            schema.TARGET_GV_RAMAINI_COUNT,
        )
        self.assertEqual(
            self.document["main_line_count"],
            schema.TARGET_GV_RAMAINI_LINE_COUNT,
        )
        self.assertEqual(
            sum(len(record["lines"]) for record in self.records),
            schema.TARGET_GV_RAMAINI_LINE_COUNT,
        )

        for index, (target, record) in enumerate(
            zip(schema.GV_RAMAINI_TARGETS, self.records), 1
        ):
            key = target["key"]
            filename = extract_sources.GV_RAMAINI_SOURCE
            source_ref = f"{filename}#{key}"
            self.assertEqual(record["order"], index)
            self.assertEqual(record["ramaini_index"], index)
            self.assertEqual(record["ramaini_key"], key)
            self.assertEqual(record["ramaini_title"], target["title_hi"])
            self.assertEqual(record["title"], target["title_hi"])
            self.assertEqual(record["composition_id"], f"gv_ramaini_{key}")
            self.assertEqual(record["source_ref"], source_ref)
            self.assertEqual(
                record["sources"],
                [{"collection": "gv_ramaini", "ref": source_ref}],
            )
            self.assertEqual(len(record["lines"]), target["line_count"])
            summary = self.document["section_order"][index - 1]
            self.assertEqual(summary["order"], index)
            self.assertEqual(summary["key"], key)
            self.assertEqual(summary["title_hi"], target["title_hi"])
            self.assertEqual(summary["source_file"], filename)
            self.assertEqual(summary["line_count"], target["line_count"])
            self.assertEqual(summary["end_marker"], record["end_marker"])

    def test_non_cumulative_dom_bounded_sections_and_unique_endings(self):
        expected_counts = {
            "granth_bavani": 35,
            "satpadi": 94,
            "badi_ashtapadi": 127,
            "dupadi": 107,
            "ashtapadi": 67,
            "barahpadi": 77,
            "chaupadi": 34,
        }
        expected_openings = {
            "granth_bavani": "बावन आखिर",
            "satpadi": "कहन सुनन",
            "badi_ashtapadi": "एक बिनाँनी",
            "dupadi": "भरा दयाल",
            "ashtapadi": "केऊ केऊ",
            "barahpadi": "पहली मन में",
            "chaupadi": "ऊंकार आदि",
        }
        expected_endings = {
            "granth_bavani": "सोगति पावै॥",
            "satpadi": "खुद बिस्तार॥3॥",
            "badi_ashtapadi": "गोपदखुर बिस्तार॥4॥",
            "dupadi": "और न जानै कोइ॥",
            "ashtapadi": "जे चित्रवत लेहि बिचार॥5॥",
            "barahpadi": "सो है रमिता राम॥",
            "chaupadi": "मूकति नहीं रे मूल॥",
        }
        self.assertEqual(
            {record["ramaini_key"]: len(record["lines"]) for record in self.records},
            expected_counts,
        )
        self.assertEqual(sum(expected_counts.values()), 541)

        titles = [target["title_hi"] for target in schema.GV_RAMAINI_TARGETS]
        all_section_lines: list[str] = []
        for record in self.records:
            key = record["ramaini_key"]
            lines = record["lines"]
            self.assertTrue(lines[0].startswith(expected_openings[key]), key)
            self.assertTrue(lines[-1].endswith(expected_endings[key]), key)
            for line in lines:
                self.assertNotIn("\\n", line)
                for title in titles:
                    self.assertNotIn(title, line)
                self.assertNotIn("राग सूहौ", line)
            all_section_lines.extend(lines)

        # No line from a later section leaks into an earlier section.
        cursor = 0
        for target in schema.GV_RAMAINI_TARGETS:
            count = target["line_count"]
            section_lines = self.records[
                list(schema.GV_RAMAINI_KEYS).index(target["key"])
            ]["lines"]
            self.assertEqual(section_lines, all_section_lines[cursor : cursor + count])
            cursor += count
        self.assertEqual(cursor, len(all_section_lines))
        self.assertEqual(len(all_section_lines), len(set(all_section_lines)))
        self.assertEqual(
            len({record["lines"][0] for record in self.records}),
            schema.TARGET_GV_RAMAINI_COUNT,
        )
        self.assertEqual(
            len({record["lines"][-1] for record in self.records}),
            schema.TARGET_GV_RAMAINI_COUNT,
        )

        # Satpadi contains one internal marker before its final marker.
        satpadi = self.by_key["satpadi"]
        self.assertEqual(satpadi["lines"][61].endswith("॥2॥"), True)
        self.assertEqual(satpadi["end_marker"], {"raw": "॥3॥", "numbers": [3]})

    def test_schema_validation_and_clean_verse_lines(self):
        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            self.assertEqual(record["notes"], [])
            self.assertEqual(record["variants"], [])
            for line in record["lines"]:
                self.assertNotIn("<", line)
                self.assertNotIn(">", line)
                self.assertNotIn("⟪", line)
                self.assertNotIn("⟫", line)
                self.assertNotIn("&nbsp;", line)
                self.assertNotIn("in Hindi", line)
                self.assertFalse(line.startswith(("टिप्पणी", "नोट")))
                self.assertNotEqual(line, "रमैणी : भक्त कबीर जी")

        expected_markers = {
            "granth_bavani": None,
            "satpadi": {"raw": "॥3॥", "numbers": [3]},
            "badi_ashtapadi": {"raw": "॥4॥", "numbers": [4]},
            "dupadi": None,
            "ashtapadi": {"raw": "॥5॥", "numbers": [5]},
            "barahpadi": None,
            "chaupadi": None,
        }
        self.assertEqual(
            {key: self.by_key[key]["end_marker"] for key in expected_markers},
            expected_markers,
        )

    def test_suho_is_excluded_and_cross_checked(self):
        filenames = extract_sources.GV_RAMAINI_SOURCE
        for record in self.records:
            joined = "\n".join(record["lines"])
            self.assertNotIn("तू सकल गहगरा", joined)
            self.assertNotIn("काजी सो जो काया", joined)
            self.assertNotIn("टिप्पणी", joined)

        excluded = self.document["excluded_suho"]
        self.assertEqual(excluded["composition_id"], "gv_pad_suho_1")
        self.assertEqual(excluded["title_hi"], "राग सूहौ")
        self.assertEqual(excluded["verse_line_count"], 23)
        self.assertEqual(
            excluded["verse_line_count"],
            len(extract_sources.extract_ramaini_suho_lines()),
        )
        self.assertEqual(excluded["end_marker"], {"raw": "॥1॥", "numbers": [1]})
        self.assertEqual(len(excluded["notes"]), 1)
        note = excluded["notes"][0]
        schema.validate_note(note)
        self.assertEqual(note["kind"], "kha_prati")
        self.assertIn("रमैणी", note["text"])
        self.assertIn(filenames, note["source_ref"])

    def test_frontmatter_preserved_and_excluded(self):
        frontmatter = self.document["frontmatter"]
        self.assertEqual(len(frontmatter), 1)
        entry = frontmatter[0]
        self.assertEqual(entry["kind"], "editorial")
        self.assertIn("टिप्पणियों", entry["text"])
        self.assertIn("संवत् 1561", entry["text"])
        self.assertIn("संवत् 1881", entry["text"])
        self.assertIn("मुख्य सूची", entry["text"])
        self.assertEqual(
            entry["source_ref"],
            f"{extract_sources.GV_RAMAINI_SOURCE}#frontmatter-line-4",
        )
        for record in self.records:
            joined = "\n".join(record["lines"])
            self.assertNotIn("टिप्पणियों", joined)
            self.assertNotIn("संवत्", joined)

    def test_every_section_source_line_is_accounted_once(self):
        parsed = extract_sources.ramaini_source_sections()
        sections = parsed["sections"]
        self.assertEqual(len(sections), 8)
        self.assertEqual(sections[0]["title_hi"], "राग सूहौ")
        self.assertEqual(
            [section["title_hi"] for section in sections[1:]],
            [target["title_hi"] for target in schema.GV_RAMAINI_TARGETS],
        )
        self.assertEqual(
            [len(section["lines"]) for section in sections],
            [24, 35, 94, 127, 107, 67, 77, 34],
        )
        self.assertEqual(
            self.document["frontmatter"][0]["text"].splitlines(),
            parsed["frontmatter_lines"],
        )

        expected = Counter(
            line for section in sections[1:] for line in section["lines"]
        )
        accounted = Counter(
            line for record in self.records for line in record["lines"]
        )
        self.assertEqual(accounted, expected)
        self.assertEqual(sum(accounted.values()), 541)
        for index, target in enumerate(schema.GV_RAMAINI_TARGETS):
            section = sections[index + 1]
            self.assertEqual(
                Counter(self.records[index]["lines"]),
                Counter(section["lines"]),
                target["key"],
            )

    def test_artifact_matches_fresh_extraction_and_source_hash(self):
        second = extract_sources.extract_granthavali_ramainis()
        serialized = extract_sources.serialize_document(self.document)
        self.assertEqual(serialized, extract_sources.serialize_document(second))
        artifact = (
            ROOT
            / "data"
            / "kabir"
            / "canonical"
            / "raw"
            / "granthavali_ramainis.json"
        )
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(
            loaded["main_line_count"], schema.TARGET_GV_RAMAINI_LINE_COUNT
        )

        filename = extract_sources.GV_RAMAINI_SOURCE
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
