# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.3 Granthavali pad extraction."""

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


def expected_pad_numbers(target):
    parts = [int(part) for part in target["serial_range"].replace("–", "-").split("-")]
    if len(parts) == 1:
        return [parts[0]]
    return list(range(parts[0], parts[1] + 1))


class GranthavaliPadExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_granthavali_pads()
        cls.records = cls.document["records"]
        cls.by_id = {record["composition_id"]: record for record in cls.records}
        cls.variants = [
            (record, variant)
            for record in cls.records
            for variant in record["variants"]
        ]

    def test_collection_counts_and_toc_raag_order(self):
        self.assertEqual(self.document["collection"], "gv_pad")
        self.assertEqual(self.document["count"], schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual(self.document["main_count"], schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual(self.document["raag_count"], schema.TARGET_GV_PAD_RAAG_COUNT)
        self.assertEqual(
            self.document["kha_prati_variant_count"],
            schema.TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT,
        )
        self.assertEqual(len(self.records), schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual([record["order"] for record in self.records], list(range(1, 405)))
        self.assertEqual(len(self.by_id), 404)

        self.assertEqual(
            [entry["key"] for entry in self.document["raag_order"]],
            list(schema.GV_PAD_RAAG_KEYS),
        )
        self.assertEqual(
            [record["raag_key"] for record in self.records],
            [
                target["key"]
                for target in schema.GV_PAD_RAAG_TARGETS
                for _ in expected_pad_numbers(target)
            ],
        )

        offset = 0
        for raag_index, target in enumerate(schema.GV_PAD_RAAG_TARGETS, 1):
            numbers = expected_pad_numbers(target)
            summary = self.document["raag_order"][raag_index - 1]
            self.assertEqual(summary["order"], raag_index)
            self.assertEqual(summary["main_count"], target["main_count"])
            self.assertEqual(summary["main_count"], len(numbers))
            self.assertEqual(summary["first_pad_number"], numbers[0])
            self.assertEqual(summary["last_pad_number"], numbers[-1])
            self.assertEqual(summary["serial_range"], target["serial_range"])

            chunk = self.records[offset : offset + len(numbers)]
            offset += len(numbers)
            self.assertEqual([record["pad_number"] for record in chunk], numbers)
            for record in chunk:
                self.assertEqual(record["raag_index"], raag_index)
                self.assertEqual(record["raag_key"], target["key"])
                self.assertEqual(record["raag_title"], target["title_hi"])
                self.assertEqual(
                    record["composition_id"],
                    f"gv_pad_{target['key']}_{record['pad_number']}",
                )
        self.assertEqual(offset, schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual(self.records[0]["composition_id"], "gv_pad_gaudi_1")
        self.assertEqual(self.records[-1]["composition_id"], "gv_pad_suho_1")
        self.assertEqual(self.records[-1]["order"], 404)

    def test_record_shape_follows_fixture_and_is_clean(self):
        first = self.records[0]
        self.assertEqual(first["title"], "गौड़ी 1")
        self.assertEqual(first["source_ref"], "गौड़ी 1")
        self.assertEqual(first["pad_number"], 1)
        self.assertEqual(first["order"], 1)
        self.assertEqual(first["raag_key"], "gaudi")
        self.assertEqual(first["sources"][0]["collection"], "gv_pad")
        self.assertEqual(
            first["sources"][0]["ref"],
            "Pad-Raag-Gaudi-Bhakt-Kabir-Ji.html#1",
        )

        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            self.assertEqual(record["end_marker"]["numbers"], [record["pad_number"]])
            self.assertTrue(record["lines"])
            self.assertTrue(record["title"].endswith(f" {record['pad_number']}"))
            self.assertEqual(record["source_ref"], record["title"])
            self.assertEqual(record["sources"][0]["collection"], "gv_pad")
            for line in record["lines"]:
                self.assertNotIn("\n", line)
                self.assertNotIn("<", line)
                self.assertNotIn(">", line)
                self.assertNotIn("&nbsp;", line)
                self.assertNotIn("⟪", line)
                self.assertNotIn("⟫", line)
                self.assertNotIn("भक्त कबीर जी", line)
                self.assertNotIn("in Hindi", line)
                self.assertFalse(line.startswith(("पद - ", "Pad Raag ")))

    def test_gauri_144_single_danda_and_dhanasri_403_marker(self):
        gaudi_144 = self.by_id["gv_pad_gaudi_144"]
        self.assertEqual(gaudi_144["end_marker"]["raw"], "।144॥")
        self.assertEqual(gaudi_144["end_marker"]["numbers"], [144])
        self.assertTrue(gaudi_144["lines"][-1].endswith("।144॥"))

        dhanasri_403 = self.by_id["gv_pad_dhanasri_403"]
        self.assertEqual(dhanasri_403["end_marker"]["raw"], "॥403॥")
        self.assertEqual(dhanasri_403["end_marker"]["numbers"], [403])
        self.assertTrue(dhanasri_403["lines"][-1].endswith("॥॥403॥"))
        self.assertEqual(
            extract_sources.parse_end_marker("।144॥"),
            {"raw": "।144॥", "numbers": [144]},
        )

    def test_four_kha_prati_extra_pad_variants_are_isolated(self):
        self.assertEqual(len(self.variants), schema.TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT)
        refs = [variant["note_ref"] for _, variant in self.variants]
        self.assertEqual(tuple(refs), schema.TARGET_GV_KHA_PRATI_PAD_NOTE_REFS)

        expected = {
            "gaudi:6": ("gv_pad_gaudi_5", 5, "अब मैं राम सकल सिधि पाई", "॥6॥"),
            "gaudi:42": ("gv_pad_gaudi_41", 8, "काहे कौ कीजै पाँडे छोति बिचारा", "॥42॥"),
            "gaudi:130": ("gv_pad_gaudi_127", 6, "राम न जपहु कवन भ्रम लाँगे", "॥130॥"),
            "asavari:250": ("gv_pad_asavari_250", 7, "कहु पाँडे कैसी सुचि कीजै", "॥250॥"),
        }
        all_main_lines = "\n".join(
            line for record in self.records for line in record["lines"]
        )
        for record, variant in self.variants:
            ref = variant["note_ref"]
            owner_id, line_count, first_line, last_suffix = expected[ref]
            self.assertEqual(variant["kind"], "kha_prati_extra_pad")
            self.assertEqual(variant["related_to"], owner_id)
            self.assertEqual(record["composition_id"], owner_id)
            self.assertEqual(variant["pad_number"], variant["end_marker"]["numbers"][0])
            self.assertIn("इसके आगे यह पद है", variant["note"])
            self.assertTrue(variant["source_ref"].startswith("Pad-Raag-"))
            lines = variant["text"].splitlines()
            self.assertEqual(len(lines), line_count)
            self.assertTrue(lines[0].startswith(first_line))
            self.assertTrue(lines[-1].endswith(last_suffix))
            schema.validate_variant(variant)
            for line in lines:
                self.assertNotIn(line, all_main_lines)

        self.assertEqual(
            self.by_id["gv_pad_gaudi_6"]["lines"][0],
            "अब मैं पाइबो रे पाइबो ब्रह्म गियान,",
        )
        self.assertTrue(self.by_id["gv_pad_gaudi_6"]["lines"][-1].endswith("॥6॥"))

    def test_ordinary_notes_are_attached_and_excluded_from_verse(self):
        notes = [
            (record, note)
            for record in self.records
            for note in record["notes"]
        ]
        self.assertEqual(len(notes), 29)
        self.assertEqual(
            Counter(note["kind"] for _, note in notes),
            Counter({"kha_prati": 28, "tipani": 1}),
        )
        for record, note in notes:
            schema.validate_note(note)
            self.assertTrue(note["source_ref"].startswith("Pad-Raag-"))
            self.assertIn("#note-", note["source_ref"])
            self.assertNotIn("<", note["text"])
            self.assertNotIn("⟪", note["text"])
            for line in note["text"].splitlines():
                self.assertFalse(
                    any(line == verse_line for verse_line in record["lines"])
                )

        gaudi_4 = self.by_id["gv_pad_gaudi_4"]
        self.assertEqual(len(gaudi_4["notes"]), 1)
        self.assertIn("ख-जन्म अमोलिक", gaudi_4["notes"][0]["text"])
        self.assertFalse(any("अमोलिक" in line for line in gaudi_4["lines"]))

        gaudi_50 = self.by_id["gv_pad_gaudi_50"]
        self.assertIn("ना हम बार बूढ़", gaudi_50["notes"][0]["text"])

        gaudi_61 = self.by_id["gv_pad_gaudi_61"]
        self.assertIn("मन करि मका कबिला", gaudi_61["notes"][0]["text"])
        self.assertIn("राजी समझि राह गति येही", gaudi_61["notes"][0]["text"])
        gaudi_62 = self.by_id["gv_pad_gaudi_62"]
        self.assertTrue(gaudi_62["lines"][0].startswith("मुलाँ कर ल्यौ न्याव खुदाई"))
        self.assertNotIn("राजी समझि", gaudi_62["lines"][0])

        gaudi_152 = self.by_id["gv_pad_gaudi_152"]
        self.assertEqual(len(gaudi_152["notes"]), 1)
        self.assertIn("साई घर की नारी", gaudi_152["notes"][0]["text"])
        self.assertTrue(gaudi_152["lines"][-1].endswith("॥152॥"))

        asavari_257 = self.by_id["gv_pad_asavari_257"]
        self.assertEqual(len(asavari_257["notes"]), 1)
        self.assertIn("आठवीं पंक्ति का पाठ", asavari_257["notes"][0]["text"])
        self.assertIn("साचु खलक खालक", asavari_257["notes"][0]["text"])
        asavari_258 = self.by_id["gv_pad_asavari_258"]
        self.assertEqual(asavari_258["notes"], [])
        self.assertTrue(asavari_258["lines"][0].startswith("खालिक हरि कहीं दर हाल"))
        self.assertFalse(any("साचु खलक" in line for line in asavari_258["lines"]))

        sorath_287 = self.by_id["gv_pad_sorath_287"]
        self.assertEqual(len(sorath_287["notes"]), 1)
        self.assertIn("देखो 287 की टेक", sorath_287["notes"][0]["text"])
        sorath_288 = self.by_id["gv_pad_sorath_288"]
        self.assertEqual(sorath_288["notes"], [])
        self.assertTrue(sorath_288["lines"][0].startswith("तेरा हरि नाँमैं जुलाहा"))
        self.assertFalse(any("देखो 287" in line for line in sorath_288["lines"]))

        kedaro_308 = self.by_id["gv_pad_kedaro_308"]
        self.assertIn("लहरी अंत न पारा", kedaro_308["notes"][0]["text"])
        kedaro_309 = self.by_id["gv_pad_kedaro_309"]
        self.assertTrue(kedaro_309["lines"][0].startswith("मैं बन भूला"))
        self.assertFalse(any("लहरी अंत" in line for line in kedaro_309["lines"]))

    def test_suho_is_complete_and_appended_ramaini_is_excluded(self):
        suho = self.by_id["gv_pad_suho_1"]
        self.assertEqual(suho["raag_key"], "suho")
        self.assertEqual(suho["pad_number"], 1)
        self.assertEqual(suho["order"], 404)
        self.assertEqual(suho["title"], "सूहौ 1")
        self.assertEqual(len(suho["lines"]), 23)
        self.assertEqual(
            suho["lines"],
            extract_sources.extract_ramaini_suho_lines(),
        )
        self.assertTrue(suho["lines"][0].startswith("तू सकल गहगरा"))
        self.assertTrue(suho["lines"][-1].endswith("॥1॥"))
        self.assertEqual(
            [source["ref"] for source in suho["sources"]],
            [
                "Pad-Raag-Suho-Bhakt-Kabir-Ji.html#1",
                "Ramaini-Bhakt-Kabir-Ji.html#suho-1",
            ],
        )
        self.assertTrue(all("बावन आखिर" not in line for line in suho["lines"]))
        self.assertEqual(len(suho["notes"]), 1)
        self.assertEqual(suho["notes"][0]["kind"], "kha_prati")
        self.assertIn("रमैणी", suho["notes"][0]["text"])
        self.assertEqual(
            self.document["suho_cross_check"],
            {
                "composition_id": "gv_pad_suho_1",
                "line_count": 23,
                "matches_page_prefix": True,
            },
        )

        appendices = self.document["excluded_appendices"]
        self.assertEqual(len(appendices), 1)
        appendix = appendices[0]
        self.assertEqual(appendix["raag_key"], "suho")
        self.assertEqual(appendix["after_composition_id"], "gv_pad_suho_1")
        self.assertEqual(appendix["line_count"], 36)
        self.assertEqual(len(appendix["lines"]), 36)
        self.assertEqual(appendix["lines"][0], "(ग्रंथ बावनी)")
        self.assertIn("बावन आखिर लोकत्री", appendix["lines"][1])
        all_main_lines = "\n".join(
            line for record in self.records for line in record["lines"]
        )
        self.assertNotIn("बावन आखिर लोकत्री", all_main_lines)
        self.assertNotIn("(ग्रंथ बावनी)", all_main_lines)

    def test_gauri_frontmatter_is_preserved_and_excluded(self):
        frontmatter = self.document["frontmatter"]
        self.assertEqual(len(frontmatter), 1)
        entry = frontmatter[0]
        self.assertEqual(entry["raag_key"], "gaudi")
        self.assertEqual(entry["kind"], "editorial")
        self.assertIn("टिप्पणियों", entry["text"])
        self.assertIn("संवत् 1561", entry["text"])
        self.assertIn("संवत् 1881", entry["text"])
        first_lines = "\n".join(self.by_id["gv_pad_gaudi_1"]["lines"])
        self.assertNotIn("टिप्पणियों", first_lines)
        self.assertNotIn("संवत्", first_lines)
        self.assertTrue(self.by_id["gv_pad_gaudi_1"]["lines"][0].startswith("दुलहनी"))

    def test_every_pad_source_line_is_accounted_for_once(self):
        for target in schema.GV_PAD_RAAG_TARGETS:
            key = target["key"]
            filename = extract_sources.GV_PAD_SOURCE_BY_KEY[key]
            expected = Counter(
                line
                for line in (
                    extract_sources.clean_pad_line(raw)
                    for raw in extract_sources.pad_source_lines(filename)
                )
                if line
            )
            accounted = Counter()
            for record in self.records:
                if record["raag_key"] != key:
                    continue
                accounted.update(record["lines"])
                for note in record["notes"]:
                    accounted.update(line for line in note["text"].splitlines() if line)
                for variant in record["variants"]:
                    accounted.update(
                        extract_sources.clean_pad_line(line)
                        for line in variant["note"].splitlines()
                        if line
                    )
                    accounted.update(
                        line for line in variant["text"].splitlines() if line
                    )
            for entry in self.document["frontmatter"]:
                if entry["raag_key"] == key:
                    accounted.update(line for line in entry["text"].splitlines() if line)
            for appendix in self.document["excluded_appendices"]:
                if appendix["raag_key"] == key:
                    accounted.update(appendix["lines"])
            self.assertEqual(accounted, expected, key)

    def test_artifact_matches_fresh_extraction_and_source_hashes(self):
        second = extract_sources.extract_granthavali_pads()
        serialized = extract_sources.serialize_document(self.document)
        self.assertEqual(serialized, extract_sources.serialize_document(second))
        artifact = (
            ROOT
            / "data"
            / "kabir"
            / "canonical"
            / "raw"
            / "granthavali_pads.json"
        )
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_GV_MAIN_PAD_COUNT)

        expected_paths = [
            f"data/kabir/raw/html/{extract_sources.GV_TOC_SOURCE}",
            *[
                f"data/kabir/raw/html/{extract_sources.GV_PAD_SOURCE_BY_KEY[item['key']]}"
                for item in schema.GV_PAD_RAAG_TARGETS
            ],
            f"data/kabir/raw/html/{extract_sources.GV_RAMAINI_SOURCE}",
        ]
        self.assertEqual(
            [entry["path"] for entry in self.document["source_files"]],
            expected_paths,
        )
        for entry in self.document["source_files"]:
            absolute = ROOT / entry["path"]
            data = absolute.read_bytes()
            self.assertEqual(entry["bytes"], len(data))
            self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
