# -*- coding: utf-8 -*-
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import schema  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"


class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.golden = json.loads((FIXTURES / "golden_work.json").read_text(encoding="utf-8"))

    def test_golden_work_is_valid(self):
        work = schema.validate_work(copy.deepcopy(self.golden))
        self.assertEqual(work["uid"], "kabir_pad_example")
        self.assertEqual(work["compositions"][0]["composition_id"], "gv_pad_gaudi_1")

    def test_target_constants_match_golden_targets_and_arithmetic(self):
        schema.validate_target_constants()
        targets = json.loads((FIXTURES / "golden_targets.json").read_text(encoding="utf-8"))
        self.assertEqual(targets["sggs_shabads"], schema.TARGET_SGGS_SHABAD_COUNT)
        self.assertEqual(targets["sggs_shabad_unnumbered_numbers"], list(schema.TARGET_SGGS_SHABAD_UNNUMBERED_NUMBERS))
        self.assertEqual(targets["sggs_salok_canonical"], schema.TARGET_SGGS_SALOK_CANONICAL_COUNT)
        self.assertEqual(targets["sggs_salok_supplemental"], schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT)
        self.assertEqual(targets["sggs_salok_total_records"], schema.TARGET_SGGS_SALOK_TOTAL_RECORDS)
        self.assertEqual(targets["other_author_saloks"], sorted(schema.OTHER_AUTHOR_SALOKS))
        self.assertEqual(targets["gv_pad_raag_count"], schema.TARGET_GV_PAD_RAAG_COUNT)
        self.assertEqual(targets["gv_main_pad_count"], schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual(targets["gv_kha_prati_pad_notes"], schema.TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT)
        self.assertEqual(targets["gv_sakhi_ang_count"], schema.TARGET_GV_SAKHI_ANG_COUNT)
        self.assertEqual(targets["gv_main_sakhi_count"], schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(schema.target_gv_main_sakhi_count(), schema.TARGET_GV_MAIN_SAKHI_COUNT)
        self.assertEqual(len(schema.GV_SAKHI_ANG_TARGETS), schema.TARGET_GV_SAKHI_ANG_COUNT)
        self.assertEqual(schema.GV_SAKHI_ANG_TARGETS[0]["key"], "gurudev")
        self.assertEqual(schema.GV_SAKHI_ANG_TARGETS[-1]["key"], "abihad")
        self.assertEqual(schema.GV_SAKHI_ANG_TARGETS[-1]["main_count"], 3)
        self.assertEqual(targets["gv_ramaini_count"], schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(targets["pad_parishisht_count"], schema.TARGET_PAD_PARISHISHT_COUNT)
        self.assertEqual(
            targets["pad_parishisht_line_count"],
            schema.TARGET_PAD_PARISHISHT_LINE_COUNT,
        )
        self.assertEqual(
            targets["pad_parishisht_note_count"],
            schema.TARGET_PAD_PARISHISHT_NOTE_COUNT,
        )
        self.assertEqual(targets["sakhi_parishisht_count"], schema.TARGET_SAKHI_PARISHISHT_COUNT)
        self.assertEqual(
            targets["sakhi_parishisht_line_count"],
            schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT,
        )
        self.assertEqual(
            targets["sakhi_parishisht_note_count"],
            schema.TARGET_SAKHI_PARISHISHT_NOTE_COUNT,
        )
        self.assertEqual(targets["popular_doha_count"], schema.TARGET_POPULAR_DOHA_COUNT)
        self.assertEqual(schema.target_gv_main_pad_count(), schema.TARGET_GV_MAIN_PAD_COUNT)
        self.assertEqual(len(schema.GV_PAD_RAAG_TARGETS), schema.TARGET_GV_PAD_RAAG_COUNT)
        self.assertEqual(schema.GV_PAD_RAAG_TARGETS[0]["key"], "gaudi")
        self.assertEqual(schema.GV_PAD_RAAG_TARGETS[-1]["key"], "suho")
        self.assertEqual(schema.GV_PAD_RAAG_TARGETS[-1]["main_count"], 1)
        self.assertEqual(targets["gv_ramaini_line_count"], schema.TARGET_GV_RAMAINI_LINE_COUNT)
        self.assertEqual(len(schema.GV_RAMAINI_TARGETS), schema.TARGET_GV_RAMAINI_COUNT)
        self.assertEqual(
            schema.target_gv_ramaini_line_count(),
            schema.TARGET_GV_RAMAINI_LINE_COUNT,
        )
        self.assertEqual(
            schema.GV_RAMAINI_KEYS,
            (
                "granth_bavani",
                "satpadi",
                "badi_ashtapadi",
                "dupadi",
                "ashtapadi",
                "barahpadi",
                "chaupadi",
            ),
        )

    def test_invalid_scope_rejected(self):
        work = copy.deepcopy(self.golden)
        work["scope"] = "not-a-scope"
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

        work = copy.deepcopy(self.golden)
        work["compositions"][0]["scope"] = "not-a-scope"
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_missing_sources_rejected(self):
        work = copy.deepcopy(self.golden)
        del work["sources"]
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_invalid_provenance_collection_rejected(self):
        work = copy.deepcopy(self.golden)
        work["sources"][0]["collection"] = "unknown_source"
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_duplicate_composition_ids_rejected(self):
        work = copy.deepcopy(self.golden)
        duplicate = copy.deepcopy(work["compositions"][0])
        duplicate["order"] = 2
        work["compositions"].append(duplicate)
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_duplicate_composition_order_rejected(self):
        work = copy.deepcopy(self.golden)
        second = copy.deepcopy(work["compositions"][0])
        second["composition_id"] = "gv_pad_gaudi_2"
        work["compositions"].append(second)
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_gloss_array_length_must_match_composition_lines(self):
        work = copy.deepcopy(self.golden)
        work["compositions"][0]["hindi_gloss"] = ["only one gloss"]
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_invalid_note_and_variant_kind_rejected(self):
        work = copy.deepcopy(self.golden)
        work["notes"][0]["kind"] = "unknown_note_kind"
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

        work = copy.deepcopy(self.golden)
        work["variants"][0]["kind"] = "unknown_variant_kind"
        with self.assertRaises(schema.SchemaError):
            schema.validate_work(work)

    def test_attribution_requires_author_and_evidence(self):
        bad = {"author": "", "evidence": "x"}
        with self.assertRaises(schema.SchemaError):
            schema.validate_attribution(bad)
        good = {"author": "Ravidas", "evidence": "सति भाखै रविदास"}
        self.assertEqual(schema.validate_attribution(good)["author"], "Ravidas")

    def test_duplicate_work_uid_rejected(self):
        works = [copy.deepcopy(self.golden), copy.deepcopy(self.golden)]
        with self.assertRaises(schema.SchemaError):
            schema.validate_works(works)

    def test_legacy_uid_map_validation(self):
        mapping = schema.validate_legacy_uid_map(
            {"kabir_pad_legacy_example": "kabir_pad_example"},
            known_uids={"kabir_pad_example"},
        )
        self.assertEqual(mapping["kabir_pad_legacy_example"], "kabir_pad_example")
        with self.assertRaises(schema.SchemaError):
            schema.validate_legacy_uid_map({"kabir_pad_example": "kabir_pad_example"})
        with self.assertRaises(schema.SchemaError):
            schema.validate_legacy_uid_map(
                {"kabir_old": "missing_uid"},
                known_uids={"kabir_pad_example"},
            )


if __name__ == "__main__":
    unittest.main()
