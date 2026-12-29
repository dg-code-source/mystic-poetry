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

    def test_phase_2_3_reader_census_targets_match_golden(self):
        schema.validate_target_constants()
        targets = json.loads(
            (FIXTURES / "golden_targets.json").read_text(encoding="utf-8")
        )
        self.assertEqual(list(schema.SCOPES), targets["scope_enum"])
        self.assertEqual(
            schema.TARGET_READER_WORK_TOTAL, targets["reader_work_total"]
        )
        self.assertEqual(
            schema.TARGET_READER_WORK_COUNTS, targets["reader_work_counts"]
        )
        self.assertEqual(
            schema.TARGET_READER_COMPOSITION_TOTAL,
            targets["reader_composition_total"],
        )
        self.assertEqual(
            schema.TARGET_READER_COMPOSITION_COUNTS,
            targets["reader_composition_counts"],
        )
        self.assertEqual(
            schema.TARGET_READER_MAIN_LINE_TOTAL,
            targets["reader_main_line_total"],
        )
        self.assertEqual(
            schema.TARGET_READER_MAIN_LINE_COUNTS,
            targets["reader_main_line_counts"],
        )
        self.assertEqual(
            schema.TARGET_READER_NOTE_TOTAL, targets["reader_note_total"]
        )
        self.assertEqual(
            schema.TARGET_READER_NOTE_COUNTS, targets["reader_note_counts"]
        )
        self.assertEqual(
            schema.TARGET_READER_VARIANT_TOTAL,
            targets["reader_variant_total"],
        )
        self.assertEqual(
            schema.TARGET_READER_VARIANT_COUNTS,
            targets["reader_variant_counts"],
        )
        self.assertEqual(
            schema.TARGET_READER_WORK_SCOPE_COUNTS,
            targets["reader_work_scope_counts"],
        )
        self.assertEqual(
            schema.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
            targets["reader_composition_scope_counts"],
        )
        self.assertEqual(
            schema.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
            targets["reader_main_line_scope_counts"],
        )
        self.assertEqual(
            schema.TARGET_LEGACY_WORK_TOTAL, targets["legacy_work_total"]
        )
        self.assertEqual(
            schema.LEGACY_WORK_COUNTS_BY_GENRE,
            targets["legacy_work_counts"],
        )
        self.assertEqual(
            list(schema.TARGET_NEW_CANONICAL_WORK_UIDS),
            targets["new_canonical_work_uids"],
        )
        self.assertEqual(
            schema.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS,
            targets["legacy_removed_suho_alias"],
        )
        self.assertEqual(
            schema.READER_SUPPLEMENTAL_SALOK_WORK_UIDS,
            targets["supplemental_salok_work_uids"],
        )
        unique_pp = targets["unique_pp_work"]
        self.assertEqual(
            unique_pp["uid"], schema.READER_UNIQUE_PP_WORK_UID
        )
        self.assertEqual(unique_pp["id"], schema.READER_UNIQUE_PP_WORK_ID)
        self.assertEqual(
            unique_pp["canonical_order"],
            schema.READER_UNIQUE_PP_WORK_CANONICAL_ORDER,
        )
        self.assertEqual(
            unique_pp["title_hi"], schema.READER_UNIQUE_PP_WORK_TITLE_HI
        )
        self.assertEqual(
            unique_pp["title_en"], schema.READER_UNIQUE_PP_WORK_TITLE_EN
        )
        self.assertEqual(
            unique_pp["pad_numbers"],
            list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        )
        self.assertEqual(
            unique_pp["note_composition_ids"],
            list(schema.READER_UNIQUE_PP_NOTE_COMPOSITION_IDS),
        )

    def test_all_scopes_are_valid_for_works_and_compositions(self):
        for scope in schema.SCOPES:
            work = copy.deepcopy(self.golden)
            work["scope"] = scope
            work["compositions"][0]["scope"] = scope
            schema.validate_work(work)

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
