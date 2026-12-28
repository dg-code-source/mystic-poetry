# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.6 Pad/Sakhi Parishisht extraction."""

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


class ParishishtExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pad_document = extract_sources.extract_pad_parishisht()
        cls.pad_records = cls.pad_document["records"]
        cls.sakhi_document = extract_sources.extract_sakhi_parishisht()
        cls.sakhi_records = cls.sakhi_document["records"]

    def test_pad_parishisht_counts_order_and_numbering(self):
        document = self.pad_document
        records = self.pad_records
        filename = extract_sources.PAD_PARISHISHT_SOURCE
        self.assertEqual(document["collection"], "pad_parishisht")
        self.assertEqual(document["count"], schema.TARGET_PAD_PARISHISHT_COUNT)
        self.assertEqual(document["main_count"], schema.TARGET_PAD_PARISHISHT_COUNT)
        self.assertEqual(
            document["main_line_count"], schema.TARGET_PAD_PARISHISHT_LINE_COUNT
        )
        self.assertEqual(
            document["note_count"], schema.TARGET_PAD_PARISHISHT_NOTE_COUNT
        )
        self.assertEqual(len(records), schema.TARGET_PAD_PARISHISHT_COUNT)
        self.assertEqual(
            [record["order"] for record in records],
            list(range(1, schema.TARGET_PAD_PARISHISHT_COUNT + 1)),
        )
        self.assertEqual(
            [record["pad_number"] for record in records],
            list(range(1, schema.TARGET_PAD_PARISHISHT_COUNT + 1)),
        )
        self.assertEqual(
            len({record["composition_id"] for record in records}),
            schema.TARGET_PAD_PARISHISHT_COUNT,
        )
        self.assertEqual(
            sum(len(record["lines"]) for record in records),
            schema.TARGET_PAD_PARISHISHT_LINE_COUNT,
        )

        for number, record in enumerate(records, 1):
            source_ref = f"{filename}#{number}"
            self.assertEqual(record["composition_id"], f"pad_parishisht_{number}")
            self.assertEqual(record["title"], f"पद परिशिष्ट {number}")
            self.assertEqual(record["source_ref"], source_ref)
            self.assertEqual(
                record["sources"],
                [{"collection": "pad_parishisht", "ref": source_ref}],
            )
            self.assertEqual(record["end_marker"]["numbers"], [number])
            self.assertTrue(record["lines"][-1].endswith(record["end_marker"]["raw"]))

    def test_sakhi_parishisht_counts_order_and_numbering(self):
        document = self.sakhi_document
        records = self.sakhi_records
        filename = extract_sources.SAKHI_PARISHISHT_SOURCE
        self.assertEqual(document["collection"], "sakhi_parishisht")
        self.assertEqual(document["count"], schema.TARGET_SAKHI_PARISHISHT_COUNT)
        self.assertEqual(document["main_count"], schema.TARGET_SAKHI_PARISHISHT_COUNT)
        self.assertEqual(
            document["main_line_count"], schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT
        )
        self.assertEqual(
            document["note_count"], schema.TARGET_SAKHI_PARISHISHT_NOTE_COUNT
        )
        self.assertEqual(len(records), schema.TARGET_SAKHI_PARISHISHT_COUNT)
        self.assertEqual(
            [record["order"] for record in records],
            list(range(1, schema.TARGET_SAKHI_PARISHISHT_COUNT + 1)),
        )
        self.assertEqual(
            [record["sakhi_number"] for record in records],
            list(range(1, schema.TARGET_SAKHI_PARISHISHT_COUNT + 1)),
        )
        self.assertEqual(
            len({record["composition_id"] for record in records}),
            schema.TARGET_SAKHI_PARISHISHT_COUNT,
        )
        self.assertEqual(
            sum(len(record["lines"]) for record in records),
            schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT,
        )
        self.assertEqual(
            Counter(len(record["lines"]) for record in records),
            Counter({2: schema.TARGET_SAKHI_PARISHISHT_COUNT}),
        )

        for number, record in enumerate(records, 1):
            source_ref = f"{filename}#{number}"
            self.assertEqual(record["composition_id"], f"sakhi_parishisht_{number}")
            self.assertEqual(record["title"], f"साखी परिशिष्ट {number}")
            self.assertEqual(record["source_ref"], source_ref)
            self.assertEqual(
                record["sources"],
                [{"collection": "sakhi_parishisht", "ref": source_ref}],
            )
            self.assertEqual(record["end_marker"]["numbers"], [number])
            self.assertTrue(record["lines"][-1].endswith(record["end_marker"]["raw"]))
            self.assertEqual(record["notes"], [])
            self.assertEqual(record["variants"], [])

    def test_pad_parishisht_multi_paragraph_pads_and_note_separation(self):
        first = self.pad_records[0]
        self.assertEqual(len(first["lines"]), 9)
        self.assertTrue(first["lines"][0].startswith("अंतरि मैल जे तीरथ न्हावै"))
        self.assertTrue(first["lines"][-1].endswith("॥1॥"))

        last = self.pad_records[-1]
        self.assertTrue(last["lines"][0].startswith("हृदय कपट मुख ज्ञानी"))
        self.assertTrue(last["lines"][-1].endswith("॥221॥"))

        notes = [
            (record, note)
            for record in self.pad_records
            for note in record["notes"]
        ]
        self.assertEqual(len(notes), schema.TARGET_PAD_PARISHISHT_NOTE_COUNT)
        record, note = notes[0]
        schema.validate_note(note)
        self.assertEqual(record["pad_number"], 133)
        self.assertEqual(len(record["lines"]), 36)
        self.assertEqual(note["kind"], "tipani")
        self.assertEqual(
            note["source_ref"],
            f"{extract_sources.PAD_PARISHISHT_SOURCE}#note-L1178",
        )
        self.assertIn("टिप्पणी: एक दूसरे स्थान पर यह पद इस", note["text"])
        self.assertIn("‘बड़ी आकबत कुमति तुम लोग’", note["text"])
        self.assertTrue(note["text"].endswith("ऐसा ही है।"))
        self.assertTrue(record["lines"][0].startswith("पंद्रह तिथि सात बार"))
        self.assertTrue(record["lines"][-1].endswith("॥133॥"))
        self.assertNotIn("टिप्पणी", "\n".join(record["lines"]))
        self.assertNotIn("बड़ी आकबत", "\n".join(record["lines"]))
        # The note sits inside pad 133 and must not leak into its neighbours.
        self.assertEqual(self.pad_records[131]["notes"], [])
        self.assertEqual(self.pad_records[133]["notes"], [])

    def test_frontmatter_preserved_and_excluded_for_both_sources(self):
        cases = (
            (
                self.pad_document,
                extract_sources.PAD_PARISHISHT_SOURCE,
                "पदों",
            ),
            (
                self.sakhi_document,
                extract_sources.SAKHI_PARISHISHT_SOURCE,
                "साखी/दोहों",
            ),
        )
        for document, filename, label in cases:
            frontmatter = document["frontmatter"]
            self.assertEqual(len(frontmatter), 1)
            entry = frontmatter[0]
            self.assertEqual(entry["kind"], "editorial")
            self.assertEqual(
                entry["source_ref"], f"{filename}#frontmatter-line-4"
            )
            self.assertTrue(entry["text"].startswith("(श्रीग्रंथसाहब"))
            self.assertTrue(entry["text"].endswith("मुख्य सूची/भूमिका)"))
            self.assertIn(label, entry["text"])
            self.assertIn("ग्रंथावली (क/ख प्रति)", entry["text"])
            self.assertEqual(len(entry["text"].splitlines()), 4)
            joined = "\n".join(
                line for record in document["records"] for line in record["lines"]
            )
            self.assertNotIn("श्रीग्रंथसाहब", joined)
            self.assertNotIn("मुख्य सूची/भूमिका", joined)

    def test_lines_are_clean_schema_valid_and_note_free(self):
        for document in (self.pad_document, self.sakhi_document):
            seen_ids = set()
            for record in document["records"]:
                schema.validate_composition(
                    record, where=record["composition_id"], seen_ids=seen_ids
                )
                for line in record["lines"]:
                    self.assertTrue(line.strip())
                    self.assertNotIn("\n", line)
                    for token in (
                        "<",
                        ">",
                        "⟪",
                        "⟫",
                        "&nbsp;",
                        "in Hindi",
                        "भक्त कबीर जी",
                    ):
                        self.assertNotIn(token, line)
                    self.assertFalse(
                        line.startswith(("टिप्पणी", "नोट", "Pad-Parishisht", "Sakhi-Parishisht"))
                    )
                    self.assertIsNone(extract_sources.parse_pad_note_trigger(line))

    def test_every_source_line_is_accounted_for_once(self):
        for document, filename in (
            (self.pad_document, extract_sources.PAD_PARISHISHT_SOURCE),
            (self.sakhi_document, extract_sources.SAKHI_PARISHISHT_SOURCE),
        ):
            expected = Counter()
            for raw in extract_sources.pad_source_lines(filename):
                if not raw.strip():
                    continue
                note_head = extract_sources.parse_pad_note_trigger(raw.strip())
                expected[
                    note_head
                    if note_head is not None
                    else extract_sources.clean_pad_line(raw)
                ] += 1

            accounted = Counter()
            for entry in document["frontmatter"]:
                accounted.update(entry["text"].splitlines())
            for record in document["records"]:
                accounted.update(record["lines"])
                for note in record["notes"]:
                    accounted.update(note["text"].splitlines())
            self.assertEqual(accounted, expected)
            self.assertEqual(
                sum(accounted.values()),
                sum(len(record["lines"]) for record in document["records"])
                + sum(
                    len(note["text"].splitlines())
                    for record in document["records"]
                    for note in record["notes"]
                )
                + len(document["frontmatter"][0]["text"].splitlines()),
            )

    def test_artifacts_match_fresh_extraction_and_source_hashes(self):
        cases = (
            (
                self.pad_document,
                extract_sources.extract_pad_parishisht,
                "pad_parishisht.json",
                extract_sources.PAD_PARISHISHT_SOURCE,
                schema.TARGET_PAD_PARISHISHT_COUNT,
                schema.TARGET_PAD_PARISHISHT_LINE_COUNT,
            ),
            (
                self.sakhi_document,
                extract_sources.extract_sakhi_parishisht,
                "sakhi_parishisht.json",
                extract_sources.SAKHI_PARISHISHT_SOURCE,
                schema.TARGET_SAKHI_PARISHISHT_COUNT,
                schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT,
            ),
        )
        for document, extract, artifact_name, filename, count, line_count in cases:
            second = extract()
            serialized = extract_sources.serialize_document(document)
            self.assertEqual(serialized, extract_sources.serialize_document(second))
            artifact = (
                ROOT
                / "data"
                / "kabir"
                / "canonical"
                / "raw"
                / artifact_name
            )
            self.assertTrue(artifact.exists())
            self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
            loaded = json.loads(artifact.read_text(encoding="utf-8"))
            self.assertEqual(loaded["count"], count)
            self.assertEqual(loaded["main_line_count"], line_count)

            self.assertEqual(
                [entry["path"] for entry in document["source_files"]],
                [f"data/kabir/raw/html/{filename}"],
            )
            entry = document["source_files"][0]
            data = (ROOT / entry["path"]).read_bytes()
            self.assertEqual(entry["bytes"], len(data))
            self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
