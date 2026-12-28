# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.4 Granthavali sakhi extraction."""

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


class GranthavaliSakhiExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = extract_sources.extract_granthavali_sakhis()
        cls.records = cls.document["records"]
        cls.by_ang = {}
        for record in cls.records:
            cls.by_ang.setdefault(record["ang_key"], []).append(record)

    def record(self, ang_key, sakhi_number):
        for record in self.by_ang[ang_key]:
            if record["sakhi_number"] == sakhi_number:
                return record
        self.fail(f"missing {ang_key} sakhi {sakhi_number}")

    def test_counts_toc_order_and_frozen_per_ang_targets(self):
        self.assertEqual(self.document["collection"], "gv_sakhi")
        self.assertEqual(self.document["count"], schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(self.document["main_count"], schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(self.document["ang_count"], schema.TARGET_GV_SAKHI_ANG_COUNT)
        self.assertEqual(len(self.records), schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(
            [record["order"] for record in self.records],
            list(range(1, schema.TARGET_GV_MAIN_SAKHI_COUNT + 1)),
        )
        self.assertEqual(
            len({record["composition_id"] for record in self.records}),
            schema.TARGET_GV_MAIN_SAKHI_COUNT,
        )

        filenames = extract_sources.gv_toc_sakhi_filenames()
        self.assertEqual(len(filenames), schema.TARGET_GV_SAKHI_ANG_COUNT)
        self.assertTrue(all("-Ko-Ang-" in filename for filename in filenames))
        self.assertFalse(any("Parishisht" in filename for filename in filenames))
        self.assertEqual(
            [entry["key"] for entry in self.document["ang_order"]],
            list(schema.GV_SAKHI_ANG_KEYS),
        )

        offset = 0
        for ang_index, (target, filename) in enumerate(
            zip(schema.GV_SAKHI_ANG_TARGETS, filenames), 1
        ):
            key = target["key"]
            self.assertEqual(
                extract_sources.GV_SAKHI_SOURCE_BY_KEY[key],
                filename,
            )
            summary = self.document["ang_order"][ang_index - 1]
            expected_numbers = list(range(1, target["main_count"] + 1))
            self.assertEqual(summary["order"], ang_index)
            self.assertEqual(summary["key"], key)
            self.assertEqual(summary["title_hi"], target["title_hi"])
            self.assertEqual(summary["source_file"], filename)
            self.assertEqual(summary["main_count"], target["main_count"])
            self.assertEqual(summary["first_sakhi_number"], expected_numbers[0])
            self.assertEqual(summary["last_sakhi_number"], expected_numbers[-1])
            self.assertEqual(
                summary["note_count"],
                sum(len(record["notes"]) for record in self.by_ang[key]),
            )
            self.assertEqual(
                summary["variant_count"],
                sum(len(record["variants"]) for record in self.by_ang[key]),
            )

            chunk = self.records[offset : offset + target["main_count"]]
            offset += target["main_count"]
            self.assertEqual(
                [record["sakhi_number"] for record in chunk],
                expected_numbers,
            )
            for record in chunk:
                self.assertEqual(record["ang_index"], ang_index)
                self.assertEqual(record["ang_key"], key)
                self.assertEqual(record["ang_title"], target["title_hi"])
                self.assertEqual(
                    record["composition_id"],
                    f"gv_sakhi_{key}_{record['sakhi_number']}",
                )
                self.assertEqual(
                    record["title"],
                    f"{target['title_hi']} {record['sakhi_number']}",
                )
                self.assertEqual(
                    record["source_ref"],
                    f"{filename}#{record['sakhi_number']}",
                )
                self.assertEqual(
                    record["sources"],
                    [
                        {
                            "collection": "gv_sakhi",
                            "ref": f"{filename}#{record['sakhi_number']}",
                        }
                    ],
                )
        self.assertEqual(offset, schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(self.records[0]["composition_id"], "gv_sakhi_gurudev_1")
        self.assertEqual(self.records[-1]["composition_id"], "gv_sakhi_abihad_3")

    def test_main_couplets_are_clean_and_markers_preserved(self):
        line_counts = Counter()
        for record in self.records:
            schema.validate_composition(record, where=record["composition_id"])
            self.assertEqual(record["end_marker"]["numbers"][0], record["sakhi_number"])
            line_counts[len(record["lines"])] += 1
            for line in record["lines"]:
                self.assertNotIn("\n", line)
                self.assertNotIn("<", line)
                self.assertNotIn(">", line)
                self.assertNotIn("&nbsp;", line)
                self.assertNotIn("⟪", line)
                self.assertNotIn("⟫", line)
                self.assertNotIn("भक्त कबीर जी", line)
                self.assertNotIn("in Hindi", line)
                self.assertFalse(line.startswith(("पद - ", "Sakhi-")))
                self.assertFalse(extract_sources.sakhi_is_note_line(line))
                self.assertFalse(line.startswith("(टिप्पणियों"))
        self.assertEqual(dict(line_counts), {2: 806, 6: 1})
        self.assertEqual(self.document["main_line_count"], 1618)

        self.assertEqual(self.record("sumiran", 32)["end_marker"]["numbers"], [32, 67])
        samrathaai_12 = self.record("samrathaai", 12)
        self.assertEqual(samrathaai_12["end_marker"]["raw"], "॥12॥606॥")
        self.assertEqual(samrathaai_12["end_marker"]["numbers"], [12, 606])

        besaas_1 = self.record("besaas", 1)
        self.assertEqual(len(besaas_1["lines"]), 6)
        self.assertTrue(besaas_1["lines"][0].startswith("जिनि नर हरि जठराँह"))
        self.assertTrue(besaas_1["lines"][-1].endswith("॥1॥"))

    def test_gurudev_frontmatter_is_preserved_and_excluded(self):
        frontmatter = self.document["frontmatter"]
        self.assertEqual(len(frontmatter), 1)
        entry = frontmatter[0]
        self.assertEqual(entry["ang_key"], "gurudev")
        self.assertEqual(entry["ang_index"], 1)
        self.assertEqual(entry["kind"], "editorial")
        self.assertIn("टिप्पणियों", entry["text"])
        self.assertIn("संवत् 1561", entry["text"])
        self.assertIn("संवत् 1881", entry["text"])
        self.assertEqual(entry["source_ref"], "Sakhi-Gurudev-Ko-Ang-Bhakt-Kabir-Ji.html#frontmatter-L5")
        first_lines = "\n".join(self.record("gurudev", 1)["lines"])
        self.assertNotIn("टिप्पणियों", first_lines)
        self.assertNotIn("संवत्", first_lines)
        self.assertTrue(self.record("gurudev", 1)["lines"][0].startswith("सतगुर सवाँन को सगा"))

    def test_notes_and_variants_are_structured_and_attached(self):
        notes = [
            (record, note)
            for record in self.records
            for note in record["notes"]
        ]
        variants = [
            (record, variant)
            for record in self.records
            for variant in record["variants"]
        ]
        self.assertEqual(len(notes), 177)
        self.assertEqual(
            Counter(note["kind"] for _, note in notes),
            Counter({"kha_prati": 173, "tipani": 4}),
        )
        self.assertEqual(len(variants), 137)
        self.assertEqual(
            Counter(variant["kind"] for _, variant in variants),
            Counter({"kha_prati_extra_sakhi": 118, "text_variant": 19}),
        )
        self.assertEqual(self.document["note_count"], len(notes))
        self.assertEqual(self.document["variant_count"], len(variants))

        for record, note in notes:
            schema.validate_note(note)
            self.assertTrue(
                note["source_ref"].startswith(
                    f"{extract_sources.GV_SAKHI_SOURCE_BY_KEY[record['ang_key']]}#note-L"
                )
            )
            self.assertNotIn("<", note["text"])
            self.assertNotIn("⟪", note["text"])
            self.assertTrue(note["text"].strip())

        for record, variant in variants:
            schema.validate_variant(variant)
            self.assertEqual(variant["related_to"], record["composition_id"])
            self.assertTrue(
                variant["source_ref"].startswith(
                    f"{extract_sources.GV_SAKHI_SOURCE_BY_KEY[record['ang_key']]}#variant-L"
                )
            )
            self.assertNotIn("<", variant["text"])
            self.assertNotIn("⟪", variant["text"])
            self.assertTrue(variant["text"].strip())

    def test_intro_modes_and_note_prefixed_extras(self):
        # after: first marked token is consumed even before its label is checked
        maya_29 = self.record("maya", 29)
        self.assertEqual(len(maya_29["variants"]), 1)
        maya_variant = maya_29["variants"][0]
        self.assertEqual(maya_variant["kind"], "kha_prati_extra_sakhi")
        self.assertEqual(maya_variant["end_marker"]["numbers"], [26])
        self.assertTrue(maya_variant["text"].startswith("टिप्पणी: माया मन की मोहनी"))
        self.assertTrue(maya_29["lines"][0].startswith("माया हमगौ यों कह्या"))

        # another note-prefixed extra stays out of main verse
        nindya_7 = self.record("nindya", 7)
        nindya_extras = [
            variant
            for variant in nindya_7["variants"]
            if variant["text"].startswith("टिप्पणी: आपण यौ")
        ]
        self.assertEqual(len(nindya_extras), 1)
        self.assertEqual(nindya_extras[0]["end_marker"]["numbers"], [8])
        self.assertTrue(self.record("nindya", 8)["lines"][0].startswith("कबीर आप ठगाइये"))

        # first: replacement of the first doha in the Kha-prati
        kusabad_1 = self.record("kusabad", 1)
        self.assertEqual(len(kusabad_1["variants"]), 1)
        self.assertTrue(kusabad_1["variants"][0]["text"].startswith("साईं सौं सब होइगा"))
        self.assertEqual(kusabad_1["variants"][0]["end_marker"]["numbers"], [1])
        self.assertTrue(kusabad_1["lines"][0].startswith("अणी सुहेली सेल की"))

        # after-mode at P13: variant #35 follows main #30
        man_30 = self.record("man", 30)
        self.assertEqual(man_30["end_marker"]["numbers"], [30, 292])
        self.assertTrue(any(
            variant["end_marker"]["numbers"] == [35]
            for variant in man_30["variants"]
        ))

    def test_replacement_before_and_duplicate_variants(self):
        # replacement: P38 main #12 stays, #13 is kept as a variant
        samrathaai_12 = self.record("samrathaai", 12)
        self.assertEqual(len(samrathaai_12["variants"]), 1)
        replacement = samrathaai_12["variants"][0]
        self.assertEqual(replacement["kind"], "kha_prati_extra_sakhi")
        self.assertTrue(
            extract_sources.unicode_normalize("NFD", replacement["text"]).startswith(
                extract_sources.unicode_normalize(
                    "NFD", "रैणाँ दूरां बिछोड़ियां"
                )
            )
        )
        self.assertEqual(replacement["end_marker"]["numbers"], [13])
        self.assertIn("स्थान पर", samrathaai_12["notes"][-1]["text"])
        self.assertNotIn("रैणाँ", "\n".join(samrathaai_12["lines"]))

        # before: P48 has one main sakhi and eight preceding-duplicate variants
        aparish_1 = self.record("aparish", 1)
        self.assertEqual(len(aparish_1["variants"]), 8)
        self.assertEqual(
            [variant["end_marker"]["numbers"][0] for variant in aparish_1["variants"]],
            [1, 2, 3, 4, 2, 3, 4, 5],
        )
        self.assertTrue(aparish_1["variants"][0]["text"].startswith("चंदन रूख बदस गयो"))
        self.assertTrue(aparnish_1_main := aparish_1["lines"][0].startswith("पाइ पदारथ पेलि करि"))
        self.assertTrue(aparnish_1_main)
        self.assertIn(
            "इसके पहिले",
            "\n".join(note["text"] for note in aparish_1["notes"]),
        )

        # duplicate chain P12 #18-20: all stay variants of main #20
        chitavani_20 = self.record("chitavani", 20)
        duplicate_variants = [
            variant for variant in chitavani_20["variants"]
            if variant["kind"] == "text_variant"
            and variant.get("end_marker", {}).get("numbers") in ([18], [19], [20])
        ]
        self.assertEqual(len(duplicate_variants), 3)
        self.assertEqual(
            [variant["end_marker"]["numbers"] for variant in duplicate_variants],
            [[18], [19], [20]],
        )
        self.assertEqual(len(self.by_ang["chitavani"]), 62)
        self.assertTrue(chitavani_20["lines"][0].startswith("कबीर खेति किसाण का"))

    def test_panels_ocr_and_mixed_note_lines(self):
        # Parenthetical multi-line panels: notes and verses stay out of main.
        chaanak_10 = self.record("chaanak", 10)
        self.assertEqual(len(chaanak_10["variants"]), 3)
        self.assertTrue(
            all(variant["kind"] == "text_variant" for variant in chaanak_10["variants"])
        )
        self.assertTrue(chaanak_10["variants"][-1]["text"].endswith("॥12॥)"))
        self.assertIn("(टिप्पणी:", [note["text"] for note in chaanak_10["notes"]])
        self.assertTrue(chaanak_10["lines"][0].startswith("बाँम्हण गुरु जगत का"))

        kami_nar_4 = self.record("kami_nar", 4)
        self.assertEqual(len(kami_nar_4["variants"]), 2)
        self.assertEqual(
            [variant["end_marker"]["numbers"][0] for variant in kami_nar_4["variants"]],
            [5, 6],
        )
        self.assertTrue(kami_nar_4["variants"][-1]["text"].endswith("॥6॥)"))
        self.assertTrue(self.record("kami_nar", 5)["lines"][0].startswith("पर नारी कै राचणै"))

        # OCR-recovered marker P12 #30 preserves the source line unchanged.
        chitavani_30 = self.record("chitavani", 30)
        self.assertEqual(chitavani_30["end_marker"]["raw"], "30॥")
        self.assertEqual(chitavani_30["end_marker"]["numbers"], [30])
        self.assertTrue(chitavani_30["end_marker"].get("ocr_recovered"))
        self.assertTrue(chitavani_30["lines"][-1].endswith("षेह्ड्ड30॥"))

        # Non-intro note + unmarked continuation splits note/variant P35 #13.
        besaas_13 = self.record("besaas", 13)
        self.assertIn("ख-शिर परि सिरजणहार", besaas_13["notes"][0]["text"])
        self.assertEqual(
            extract_sources.unicode_normalize(
                "NFD", besaas_13["variants"][0]["text"]
            ),
            extract_sources.unicode_normalize(
                "NFD", "हस्ती चढ़ि क्या डोलिए। भुसैं हजार।"
            ),
        )
        self.assertEqual(besaas_13["variants"][0]["kind"], "text_variant")
        self.assertTrue(besaas_13["lines"][0].startswith("मीठा खाँण मधूकरी"))

    def test_every_sakhi_source_line_is_accounted_for_once(self):
        total_source_lines = 0
        for target in schema.GV_SAKHI_ANG_TARGETS:
            key = target["key"]
            filename = extract_sources.GV_SAKHI_SOURCE_BY_KEY[key]
            expected = Counter(
                line
                for line in (
                    extract_sources.clean_pad_line(raw)
                    for raw in extract_sources.pad_source_lines(filename)
                )
                if line
            )
            total_source_lines += sum(expected.values())
            accounted = Counter()
            for entry in self.document["frontmatter"]:
                if entry["ang_key"] == key:
                    accounted.update(entry["text"].splitlines())
            for record in self.by_ang[key]:
                accounted.update(record["lines"])
                for note in record["notes"]:
                    accounted.update(note["text"].splitlines())
                for variant in record["variants"]:
                    accounted.update(variant["text"].splitlines())
            self.assertEqual(accounted, expected, key)
        self.assertEqual(total_source_lines, 2074)
        self.assertEqual(self.document["source_line_count"], total_source_lines)
        self.assertEqual(
            sum(entry["source_line_count"] for entry in self.document["ang_order"]),
            total_source_lines,
        )

    def test_artifact_matches_fresh_extraction_and_source_hashes(self):
        second = extract_sources.extract_granthavali_sakhis()
        serialized = extract_sources.serialize_document(self.document)
        self.assertEqual(serialized, extract_sources.serialize_document(second))
        artifact = (
            ROOT
            / "data"
            / "kabir"
            / "canonical"
            / "raw"
            / "granthavali_sakhis.json"
        )
        self.assertTrue(artifact.exists())
        self.assertEqual(artifact.read_text(encoding="utf-8"), serialized)
        loaded = json.loads(artifact.read_text(encoding="utf-8"))
        self.assertEqual(loaded["count"], schema.TARGET_GV_MAIN_SAKHI_COUNT)

        filenames = extract_sources.gv_toc_sakhi_filenames()
        expected_paths = [
            f"data/kabir/raw/html/{extract_sources.GV_TOC_SOURCE}",
            *[f"data/kabir/raw/html/{filename}" for filename in filenames],
        ]
        self.assertEqual(
            [entry["path"] for entry in self.document["source_files"]],
            expected_paths,
        )
        self.assertEqual(len(self.document["source_files"]), 60)
        for entry in self.document["source_files"]:
            absolute = ROOT / entry["path"]
            data = absolute.read_bytes()
            self.assertEqual(entry["bytes"], len(data))
            self.assertEqual(entry["sha256"], hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
