# -*- coding: utf-8 -*-
"""Focused tests for Phase 2.1-2.3 deterministic reconciliation and census."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import reconcile, schema  # noqa: E402


class NormalizationAndMatchingTests(unittest.TestCase):
    def test_normalize_text_nfc_and_line_endings(self):
        self.assertEqual(
            reconcile.normalize_text("a\r\nb\rc"),
            "a\nb\nc",
        )
        self.assertEqual(reconcile.normalize_text("e\u0301"), "é")

    def test_consonant_skeleton_keeps_only_devanagari_consonants(self):
        self.assertEqual(
            reconcile.consonant_skeleton("कबीर राम ॥ १२ ॥\nलोग"),
            "कबररमलग",
        )
        self.assertEqual(
            reconcile.consonant_skeleton("क़बीर"),
            reconcile.consonant_skeleton("क\u093cबीर"),
        )
        self.assertEqual(reconcile.consonant_skeleton("क़बीर"), "कबर")
        self.assertEqual(reconcile.consonant_skeleton("ABC 123 । ॥ -"), "")

    def test_skeleton_lines_and_joined_skeleton(self):
        self.assertEqual(
            reconcile.skeleton_lines(["कबीर ॥", "  ", "राम"]),
            ("कबर", "रम"),
        )
        self.assertEqual(
            reconcile.joined_skeleton(["कबीर", "राम"]),
            "कबररम",
        )

    def test_character_ngrams_and_dice_coefficient(self):
        self.assertEqual(reconcile.character_ngrams(""), frozenset())
        self.assertEqual(
            reconcile.character_ngrams("कबर"),
            frozenset({"कबर"}),
        )
        self.assertEqual(
            reconcile.character_ngrams("कबरर"),
            frozenset({"कबर", "बरर"}),
        )
        self.assertEqual(
            reconcile.dice_coefficient(
                frozenset({"abc", "bcd"}), frozenset({"abc", "bcd"})
            ),
            1.0,
        )
        self.assertEqual(
            reconcile.dice_coefficient(frozenset({"abc"}), frozenset({"xyz"})),
            0.0,
        )
        self.assertEqual(
            reconcile.dice_coefficient(frozenset(), frozenset()),
            0.0,
        )

    def test_sequence_similarity_bounds(self):
        self.assertEqual(reconcile.sequence_similarity("", ""), 1.0)
        self.assertEqual(reconcile.sequence_similarity("", "कबर"), 0.0)
        self.assertEqual(reconcile.sequence_similarity("कबर", ""), 0.0)
        self.assertEqual(reconcile.sequence_similarity("कबर", "कबर"), 1.0)
        self.assertLess(
            reconcile.sequence_similarity("कबर", "रम"),
            1.0,
        )

    def test_prepare_record_targets_includes_variants(self):
        record = {
            "composition_id": "rec_b",
            "lines": ["राम"],
            "variants": [
                {"kind": "text_variant", "text": "कबीर\nराम"},
            ],
        }
        targets = reconcile.prepare_record_targets(
            [record], include_variants=True
        )
        self.assertEqual(
            [target.key for target in targets],
            ["rec_b", "rec_b#variant:0"],
        )
        self.assertEqual(targets[0].record_id, "rec_b")
        self.assertIsNone(targets[0].variant_index)
        self.assertEqual(targets[0].variant_kind, "main")
        self.assertEqual(targets[0].skeleton, "रम")
        self.assertEqual(targets[1].record_id, "rec_b")
        self.assertEqual(targets[1].variant_index, 0)
        self.assertEqual(targets[1].variant_kind, "text_variant")
        self.assertEqual(targets[1].skeleton, "कबररम")

        main_only = reconcile.prepare_record_targets([record])
        self.assertEqual([target.key for target in main_only], ["rec_b"])

    def test_prefilter_is_deterministic_and_tie_breaks_by_key(self):
        targets = [
            reconcile.prepare_record(
                {"composition_id": "z", "lines": ["कबीर"]}
            ),
            reconcile.prepare_record(
                {"composition_id": "other", "lines": ["राम"]}
            ),
            reconcile.prepare_record(
                {"composition_id": "a", "lines": ["कबीर"]}
            ),
        ]
        query = "कबर"
        grams = reconcile.character_ngrams(query)
        selected = reconcile.select_prefilter_candidates(
            query, grams, targets, limit=2
        )
        self.assertEqual(
            [target.key for _, target in selected],
            ["a", "z"],
        )
        self.assertAlmostEqual(selected[0][0], 1.0)
        self.assertAlmostEqual(selected[1][0], 1.0)

    def test_score_candidates_and_best_candidate(self):
        targets = [
            reconcile.prepare_record(
                {"composition_id": "other", "lines": ["राम"]}
            ),
            reconcile.prepare_record(
                {"composition_id": "match", "lines": ["कबीर"]}
            ),
        ]
        scored = reconcile.score_candidates(
            "कबर", reconcile.character_ngrams("कबर"), targets, limit=2
        )
        self.assertEqual(scored[0].target.key, "match")
        self.assertAlmostEqual(scored[0].score, 1.0)
        self.assertEqual(scored[1].target.key, "other")
        best = reconcile.best_candidate(["कबीर"], targets, limit=2)
        self.assertEqual(best.target.key, "match")
        self.assertAlmostEqual(best.prefilter, 1.0)

    def test_find_prepared_target_selects_variant_identity(self):
        record = {
            "composition_id": "rec",
            "lines": ["राम"],
            "variants": [{"kind": "kha_prati_extra_sakhi", "text": "कबीर"}],
        }
        targets = reconcile.prepare_record_targets(
            [record], include_variants=True
        )
        main = reconcile.find_prepared_target(
            targets, record_id="rec", variant_index=None
        )
        variant = reconcile.find_prepared_target(
            targets, record_id="rec", variant_index=0
        )
        self.assertEqual(main.variant_kind, "main")
        self.assertEqual(variant.variant_kind, "kha_prati_extra_sakhi")
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.find_prepared_target(
                targets, record_id="rec", variant_index=99
            )


class ReconciliationDocumentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = reconcile.build_reconciliation()
        cls.crosswalks = cls.document["crosswalks"]
        cls.invariants = cls.document["invariants"]

    def test_document_metadata_and_method_contract(self):
        document = self.document
        self.assertEqual(document["schema_version"], reconcile.SCHEMA_VERSION)
        self.assertEqual(document["generator"], reconcile.GENERATOR)
        method = document["method"]
        self.assertEqual(
            method["thresholds"],
            reconcile.THRESHOLDS,
        )
        self.assertEqual(
            method["prefilter_limits"],
            reconcile.PREFILTER_LIMITS,
        )
        self.assertEqual(method["prefilter_limits"]["sggs_salok_gv_sakhi_variant"], 60)
        self.assertIn("NFC", method["normalization"])
        self.assertIn("SequenceMatcher", method["score"])
        self.assertIn("Dice", method["prefilter"])

    def test_source_snapshot_hashes_match_all_eight_raw_files(self):
        raw_files = self.document["source_snapshot"]["raw_files"]
        expected = {
            filename: collection
            for collection, filename in reconcile.RAW_COLLECTION_FILES
        }
        self.assertEqual(len(raw_files), 8)
        self.assertEqual(
            [entry["file"] for entry in raw_files],
            [filename for _, filename in reconcile.RAW_COLLECTION_FILES],
        )
        for entry in raw_files:
            path = reconcile.RAW_DIR / entry["file"]
            self.assertEqual(entry["sha256"], reconcile.sha256_file(path))
            self.assertEqual(entry["collection"], expected[entry["file"]])
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(entry["count"], len(data["records"]))

    def test_invariants_match_frozen_reconciliation(self):
        expected = {
            "pp_total": 221,
            "pp_matched_to_sggs_shabads": 145,
            "pp_only_count": 76,
            "sggs_shabad_total": 150,
            "sggs_shabads_without_pp_match": 5,
            "sggs_shabads_without_pp_match_ids": [
                "sggs_shabad_7",
                "sggs_shabad_16",
                "sggs_shabad_103",
                "sggs_shabad_136",
                "sggs_shabad_144",
            ],
            "sggs_salok_records_total": 245,
            "sggs_salok_canonical_total": 243,
            "sggs_salok_supplemental_total": 2,
            "sp_total": 192,
            "sp_matched_to_sggs_saloks": 192,
            "sp_matched_canonical": 190,
            "sp_matched_supplemental": 2,
            "canonical_saloks_covered_by_sp": 190,
            "canonical_kabir_saloks_covered_by_gv_variant": 49,
            "canonical_other_author_saloks": 4,
            "canonical_salok_coverage_total": 243,
            "canonical_salok_coverage_complete": True,
            "pp_gv_direct_matches": 38,
            "pp_gv_bridge_matches": 29,
            "pp_only_disposition_total": 76,
            "pp_only_linked": 27,
            "pp_only_unique_candidates": 49,
            "pp_only_duplicates": 0,
            "pp_only_excluded": 0,
            "pp_only_direct_links": 11,
            "pp_only_manual_links": 16,
            "sggs_shabads_matched_to_gv_pads": 33,
            "sggs_shabad_136_pp_match": False,
            "sggs_shabad_136_gv_match": False,
            "manifest_work_total": 563,
            "manifest_composition_total": 1746,
            "manifest_main_line_total": 7752,
            "manifest_note_total": 209,
            "manifest_variant_total": 141,
            "unique_pp_published": 49,
        }
        for key, value in expected.items():
            self.assertEqual(self.invariants[key], value, key)
        self.assertLess(
            self.invariants["sggs_shabad_136_best_gv_score"],
            reconcile.THRESHOLDS["sggs_shabad_gv_pad"],
        )
        self.assertEqual(
            self.invariants["sggs_shabad_136_best_gv_candidate"],
            "gv_pad_bilawal_367",
        )

    def test_pp_to_sggs_shabad_crosswalk(self):
        crosswalk = self.crosswalks["pp_pads_to_sggs_shabads"]
        self.assertEqual(crosswalk["source_count"], 221)
        self.assertEqual(crosswalk["target_count"], 150)
        self.assertEqual(crosswalk["matched_count"], 145)
        self.assertEqual(crosswalk["unmatched_pp_count"], 76)
        self.assertEqual(crosswalk["unmatched_shabad_count"], 5)
        links = crosswalk["links"]
        self.assertEqual(len(links), 145)
        self.assertEqual(len({link["pp_id"] for link in links}), 145)
        self.assertEqual(len({link["sggs_shabad_id"] for link in links}), 145)
        self.assertEqual(
            [link["pp_number"] for link in links],
            sorted(link["pp_number"] for link in links),
        )
        self.assertTrue(
            all(
                link["score"] >= reconcile.THRESHOLDS["pp_sggs_shabad"]
                for link in links
            )
        )
        self.assertEqual(len(crosswalk["unmatched_pp"]), 76)
        self.assertTrue(
            all(
                entry["best_score"]
                < reconcile.THRESHOLDS["pp_sggs_shabad"]
                for entry in crosswalk["unmatched_pp"]
            )
        )
        self.assertEqual(
            [entry["shabad_number"] for entry in crosswalk["unmatched_sggs_shabads"]],
            [7, 16, 103, 136, 144],
        )
        matched_shabads = {link["sggs_shabad_id"] for link in links}
        self.assertNotIn("sggs_shabad_136", matched_shabads)

    def test_sp_to_sggs_salok_crosswalk(self):
        crosswalk = self.crosswalks["sp_entries_to_sggs_saloks"]
        self.assertEqual(crosswalk["source_count"], 192)
        self.assertEqual(crosswalk["target_count"], 245)
        self.assertEqual(crosswalk["matched_count"], 192)
        self.assertEqual(crosswalk["matched_canonical_count"], 190)
        self.assertEqual(crosswalk["matched_supplemental_count"], 2)
        self.assertEqual(crosswalk["unmatched_sp_count"], 0)
        self.assertEqual(crosswalk["unmatched_sp"], [])
        links = crosswalk["links"]
        self.assertEqual(len({link["sp_id"] for link in links}), 192)
        self.assertEqual(len({link["sggs_salok_id"] for link in links}), 192)
        self.assertTrue(
            all(
                link["score"] >= reconcile.THRESHOLDS["sp_sggs_salok"]
                for link in links
            )
        )
        self.assertEqual(
            sorted(
                link["sggs_salok_id"]
                for link in links
                if not link["canonical"]
            ),
            ["sggs_salok_supplement_1", "sggs_salok_supplement_2"],
        )
        uncovered = set(crosswalk["unmatched_sggs_salok_ids"])
        self.assertEqual(len(uncovered), 53)
        self.assertTrue(
            {"sggs_salok_212", "sggs_salok_213", "sggs_salok_220", "sggs_salok_242"}
            <= uncovered
        )

    def test_sggs_shabad_to_gv_pad_crosswalk(self):
        crosswalk = self.crosswalks["sggs_shabads_to_gv_pads"]
        self.assertEqual(crosswalk["source_count"], 150)
        self.assertEqual(crosswalk["target_count"], 408)
        self.assertEqual(crosswalk["matched_count"], 33)
        self.assertEqual(crosswalk["unmatched_count"], 117)
        links = crosswalk["links"]
        self.assertEqual(len({link["sggs_shabad_id"] for link in links}), 33)
        self.assertTrue(
            all(
                link["score"] >= reconcile.THRESHOLDS["sggs_shabad_gv_pad"]
                for link in links
            )
        )
        by_shabad = {link["shabad_number"]: link for link in links}
        self.assertNotIn(136, by_shabad)
        self.assertEqual(by_shabad[6]["gv_pad_id"], "gv_pad_gaudi_125")
        unmatched_136 = next(
            entry
            for entry in crosswalk["unmatched"]
            if entry["shabad_number"] == 136
        )
        self.assertEqual(
            unmatched_136["best_candidate_id"], "gv_pad_bilawal_367"
        )
        self.assertLess(
            unmatched_136["best_score"],
            reconcile.THRESHOLDS["sggs_shabad_gv_pad"],
        )

    def test_pp_to_gv_pad_direct_and_bridge_crosswalk(self):
        crosswalk = self.crosswalks["pp_pads_to_gv_pads"]
        direct = crosswalk["direct"]
        bridge = crosswalk["bridge"]
        self.assertEqual(direct["source_count"], 221)
        self.assertEqual(direct["target_count"], 408)
        self.assertEqual(direct["matched_count"], 38)
        self.assertEqual(len(direct["links"]), 38)
        self.assertEqual(len(direct["unmatched_pp_ids"]), 183)
        self.assertTrue(
            all(
                link["score"] >= reconcile.THRESHOLDS["pp_gv_pad_direct"]
                for link in direct["links"]
            )
        )
        self.assertEqual(bridge["matched_count"], 29)
        self.assertEqual(len(bridge["links"]), 29)
        self.assertTrue(all(link["direct_best_agrees"] for link in bridge["links"]))
        self.assertEqual(
            sum(1 for link in bridge["links"] if not link["direct_meets_threshold"]),
            4,
        )
        direct_matched = {link["pp_id"] for link in direct["links"]}
        direct_unmatched = set(direct["unmatched_pp_ids"])
        self.assertEqual(direct_matched & direct_unmatched, set())
        self.assertEqual(len(direct_matched | direct_unmatched), 221)

    def test_pp_only_dispositions_cover_all_76_with_reviewed_decisions(self):
        dispositions = self.document["pp_only_dispositions"]
        self.assertEqual(dispositions["total"], 76)
        self.assertEqual(len(dispositions["items"]), 76)
        self.assertEqual(
            dispositions["counts"],
            {
                "linked": 27,
                "unique_candidate": 49,
                "duplicate_of": 0,
                "exclude": 0,
            },
        )
        self.assertEqual(len(reconcile.PP_ONLY_DISPOSITIONS), 76)
        unmatched = self.crosswalks["pp_pads_to_sggs_shabads"]["unmatched_pp"]
        self.assertEqual(
            {item["pp_number"] for item in dispositions["items"]},
            {entry["pp_number"] for entry in unmatched},
        )
        self.assertEqual(
            set(reconcile.PP_ONLY_DISPOSITIONS),
            {entry["pp_number"] for entry in unmatched},
        )

        expected_linked = {
            2: "gv_pad_gaudi_131",
            4: "gv_pad_ramkali_153",
            26: "gv_pad_gaudi_8",
            37: "gv_pad_gaudi_118",
            45: "gv_pad_gaudi_117",
            59: "gv_pad_ramkali_193",
            63: "gv_pad_ramkali_179",
            72: "gv_pad_asavari_245",
            80: "gv_pad_gaudi_32",
            82: "gv_pad_gaudi_114",
            97: "gv_pad_gaudi_24",
            99: "gv_pad_sorath_281",
            106: "gv_pad_gaudi_1",
            110: "gv_pad_bhairun_360",
            134: "gv_pad_gaudi_11",
            142: "gv_pad_gaudi_12",
            151: "gv_ramaini_granth_bavani",
            152: "gv_pad_asavari_240",
            163: "gv_pad_gaudi_120",
            169: "gv_pad_gaudi_15",
            170: "gv_pad_gaudi_133",
            171: "gv_pad_asavari_248",
            188: "gv_pad_gaudi_88",
            194: "gv_pad_gaudi_23",
            200: "gv_pad_bhairun_354",
            205: "gv_pad_asavari_230",
            207: "gv_pad_gaudi_33",
        }
        by_number = {item["pp_number"]: item for item in dispositions["items"]}
        actual_linked = {
            number: item["linked_canonical_id"]
            for number, item in by_number.items()
            if item["category"] == "linked"
        }
        self.assertEqual(actual_linked, expected_linked)
        self.assertEqual(
            by_number[97]["additional_links"],
            ["sggs_shabad_7", "gv_pad_gaudi_124"],
        )
        self.assertEqual(by_number[207]["additional_links"], ["gv_pad_gaudi_82"])

        direct_links = 0
        manual_links = 0
        for number, item in by_number.items():
            self.assertTrue(item["review_note"].strip(), number)
            self.assertEqual(item["review_method"], "manual_review")
            category, separator, target = item["disposition"].partition(":")
            self.assertEqual(item["category"], category, number)
            candidate = item["direct_pp_gv_candidate"]
            self.assertEqual(
                candidate["meets_threshold"],
                candidate["score"]
                >= reconcile.THRESHOLDS["pp_gv_pad_direct"],
                number,
            )
            if category == "linked":
                self.assertEqual(separator, ":", number)
                self.assertEqual(item["linked_canonical_id"], target, number)
                self.assertTrue(
                    target.startswith(reconcile.CANONICAL_TARGET_PREFIXES),
                    number,
                )
                if (
                    candidate["meets_threshold"]
                    and candidate["gv_pad_id"] == target
                    and candidate["gv_variant_index"] is None
                ):
                    direct_links += 1
                else:
                    manual_links += 1
            else:
                self.assertEqual(category, "unique_candidate", number)
                self.assertEqual((separator, target), ("", ""), number)
                self.assertIsNone(item["linked_canonical_id"], number)
                self.assertEqual(item["additional_links"], [], number)
        self.assertEqual(direct_links, 11)
        self.assertEqual(manual_links, 16)

        linked_direct = [
            item
            for item in dispositions["items"]
            if item["category"] == "linked"
            and item["direct_pp_gv_candidate"]["meets_threshold"]
        ]
        self.assertEqual(
            sorted(item["pp_number"] for item in linked_direct),
            [2, 4, 26, 37, 59, 63, 72, 110, 163, 169, 170],
        )
        pp151 = by_number[151]
        self.assertEqual(
            pp151["linked_canonical_id"], "gv_ramaini_granth_bavani"
        )
        self.assertFalse(pp151["direct_pp_gv_candidate"]["meets_threshold"])

    def test_salok_to_gv_sakhi_coverage_and_reviewed_overrides(self):
        crosswalk = self.crosswalks["sggs_saloks_to_gv_sakhis"]
        self.assertEqual(crosswalk["source_count"], 49)
        self.assertEqual(crosswalk["target_count"], 944)
        self.assertEqual(crosswalk["matched_count"], 49)
        self.assertEqual(crosswalk["unmatched_count"], 0)
        self.assertEqual(crosswalk["unmatched"], [])
        self.assertEqual(crosswalk["reviewed_override_count"], 2)
        links = crosswalk["links"]
        by_number = {link["salok_number"]: link for link in links}
        self.assertEqual(len(by_number), 49)
        for number, link in by_number.items():
            if link["method"] == "auto":
                self.assertGreaterEqual(
                    link["score"],
                    reconcile.THRESHOLDS["sggs_salok_gv_sakhi_variant"],
                    number,
                )
            else:
                self.assertEqual(link["method"], "reviewed_override")
                self.assertTrue(link.get("review_note"))

        override_11 = by_number[11]
        self.assertEqual(override_11["gv_sakhi_id"], "gv_sakhi_sadh_7")
        self.assertIsNone(override_11["gv_variant_index"])
        self.assertEqual(override_11["gv_variant_kind"], "main")
        self.assertEqual(
            override_11["auto_best_candidate"]["gv_sakhi_id"],
            "gv_sakhi_niguna_12",
        )
        self.assertGreater(
            override_11["auto_best_candidate"]["score"],
            override_11["score"],
        )

        override_46 = by_number[46]
        self.assertEqual(override_46["gv_sakhi_id"], "gv_sakhi_nindya_1")
        self.assertIsNone(override_46["gv_variant_index"])
        self.assertEqual(override_46["gv_variant_kind"], "main")
        self.assertEqual(
            override_46["auto_best_candidate"]["gv_sakhi_id"],
            "gv_sakhi_kami_nar_25",
        )
        self.assertGreater(
            override_46["auto_best_candidate"]["score"],
            override_46["score"],
        )
        self.assertLess(
            override_46["score"],
            reconcile.THRESHOLDS["sggs_salok_gv_sakhi_variant"],
        )
        self.assertAlmostEqual(override_46["score"], 0.447761, places=6)

        # Parallel recensions may share a many-to-one GV target.
        self.assertEqual(by_number[42]["gv_sakhi_id"], "gv_sakhi_gurshish_hera_4")
        self.assertEqual(by_number[83]["gv_sakhi_id"], "gv_sakhi_gurshish_hera_4")
        self.assertEqual(by_number[42]["gv_variant_kind"], "main")
        self.assertEqual(by_number[83]["gv_variant_index"], None)

        # A score tie prefers the main text over a variant.
        self.assertEqual(by_number[126]["gv_sakhi_id"], "gv_sakhi_birha_44")
        self.assertIsNone(by_number[126]["gv_variant_index"])

        expected_variants = {
            53: ("gv_sakhi_kaal_21", 0, "kha_prati_extra_sakhi"),
            143: ("gv_sakhi_chaanak_11", 1, "text_variant"),
            147: ("gv_sakhi_jiwan_mritak_14", 0, "kha_prati_extra_sakhi"),
            148: ("gv_sakhi_jiwan_mritak_14", 1, "kha_prati_extra_sakhi"),
            149: ("gv_sakhi_jiwan_mritak_14", 2, "kha_prati_extra_sakhi"),
            154: ("gv_sakhi_aparish_1", 4, "kha_prati_extra_sakhi"),
        }
        for number, expected in expected_variants.items():
            link = by_number[number]
            self.assertEqual(
                (
                    link["gv_sakhi_id"],
                    link["gv_variant_index"],
                    link["gv_variant_kind"],
                ),
                expected,
                number,
            )

        coverage = self.document["salok_coverage"]
        self.assertEqual(coverage["canonical_total"], 243)
        self.assertEqual(coverage["covered_by_sakhi_parishisht"], 190)
        self.assertEqual(coverage["covered_by_gv_sakhi_variant"], 49)
        self.assertEqual(coverage["other_author"], 4)
        self.assertEqual(coverage["covered_total"], 243)
        self.assertTrue(coverage["all_canonical_accounted"])
        self.assertEqual(coverage["other_author_salok_numbers"], [212, 213, 220, 242])
        self.assertEqual(
            coverage["supplemental_covered_by_sakhi_parishisht"], 2
        )
        self.assertEqual(coverage["supplemental_saloks_total"], 2)

    def test_metadata_variants_author_headings_and_unnumbered_records(self):
        metadata = self.document["metadata_variants"]
        attributions = {
            entry["salok_number"]: entry
            for entry in metadata["author_attributions"]
        }
        self.assertEqual(set(attributions), set(schema.OTHER_AUTHOR_SALOKS))
        self.assertEqual(
            {number: entry["author"] for number, entry in attributions.items()},
            {
                212: "Nama",
                213: "Nama",
                220: "Guru Amar Das (Mahalla 3)",
                242: "Ravidas",
            },
        )
        self.assertTrue(all(entry["evidence"] for entry in attributions.values()))

        headings = {
            entry["sggs_salok_id"]: entry
            for entry in metadata["source_headings"]
        }
        self.assertEqual(len(headings), 7)
        self.assertEqual(
            {entry["salok_number"] for entry in metadata["source_headings"]},
            {209, 210, 211, 214, 220, 221, None},
        )
        self.assertEqual(
            headings["sggs_salok_209"]["headings"], ["महला ५ ॥"]
        )
        self.assertEqual(headings["sggs_salok_220"]["headings"], ["मः ३ ॥"])
        self.assertEqual(headings["sggs_salok_221"]["headings"], ["मः ५ ॥"])
        self.assertEqual(
            headings["sggs_salok_supplement_1"]["headings"],
            ["सलोक कबीर ॥"],
        )
        self.assertEqual(
            headings["sggs_salok_supplement_1"]["author"], "Kabir"
        )

        unnumbered = metadata["unnumbered_shabads"]
        self.assertEqual(len(unnumbered), 1)
        self.assertEqual(unnumbered[0]["sggs_shabad_id"], "sggs_shabad_26")
        self.assertEqual(unnumbered[0]["shabad_number"], 26)
        self.assertIsNone(unnumbered[0]["source_number"])
        self.assertEqual(
            unnumbered[0]["title"],
            "गज साढे तै तै धोतीआ तिहरे पाइनि तग",
        )

        supplemental = {
            entry["sggs_salok_id"]: entry
            for entry in metadata["supplemental_saloks"]
        }
        self.assertEqual(
            set(supplemental),
            {"sggs_salok_supplement_1", "sggs_salok_supplement_2"},
        )
        self.assertEqual(
            supplemental["sggs_salok_supplement_1"]["matched_sp_id"],
            "sakhi_parishisht_191",
        )
        self.assertEqual(
            supplemental["sggs_salok_supplement_2"]["matched_sp_id"],
            "sakhi_parishisht_192",
        )
        self.assertEqual(
            metadata["matched_title_differences"]["pp_pad_vs_sggs_shabad"][
                "title_differs_count"
            ],
            145,
        )
        self.assertEqual(
            metadata["matched_title_differences"]["sggs_shabad_vs_gv_pad"][
                "title_differs_count"
            ],
            33,
        )
        self.assertEqual(
            metadata["matched_title_differences"]["sp_entry_vs_sggs_salok"][
                "title_differs_count"
            ],
            192,
        )
        self.assertEqual(
            metadata["matched_title_differences"]["sggs_salok_vs_gv_sakhi"][
                "title_differs_count"
            ],
            49,
        )

    def test_census_manifest_and_reader_accounting(self):
        census = self.document["census"]
        self.assertEqual(
            set(census),
            {
                "scope_policy",
                "scope_labels",
                "reader_accounting",
                "manifest",
                "legacy_uid_compatibility",
                "reader_work_mapping",
                "published_volumes",
                "readme_claims",
            },
        )
        manifest = census["manifest"]
        self.assertEqual(manifest["work_total"], 563)
        self.assertEqual(
            manifest["work_counts_by_genre"],
            {
                "shabad": 150,
                "salok": 245,
                "doha": 84,
                "ramaini": 7,
                "sakhi": 59,
                "pad": 18,
            },
        )
        self.assertEqual(
            manifest["work_counts_by_scope"],
            {
                "canonical_core": 476,
                "parishisht_unique": 1,
                "supplemental_sggs_appendix": 2,
                "supplemental_popular": 84,
            },
        )
        self.assertEqual(manifest["composition_total"], 1746)
        self.assertEqual(
            manifest["composition_counts_by_genre"],
            {
                "shabad": 150,
                "salok": 245,
                "doha": 84,
                "ramaini": 7,
                "sakhi": 807,
                "pad": 453,
            },
        )
        self.assertEqual(
            manifest["composition_counts_by_scope"],
            {
                "canonical_core": 1611,
                "parishisht_unique": 49,
                "supplemental_sggs_appendix": 2,
                "supplemental_popular": 84,
            },
        )
        self.assertEqual(manifest["main_line_total"], 7752)
        self.assertEqual(
            manifest["main_line_counts_by_genre"],
            {
                "shabad": 1689,
                "salok": 490,
                "doha": 168,
                "ramaini": 541,
                "sakhi": 1618,
                "pad": 3246,
            },
        )
        self.assertEqual(
            manifest["main_line_counts_by_scope"],
            {
                "canonical_core": 7241,
                "parishisht_unique": 339,
                "supplemental_sggs_appendix": 4,
                "supplemental_popular": 168,
            },
        )
        self.assertEqual(manifest["note_total"], 209)
        self.assertEqual(
            manifest["note_counts_by_genre"],
            {
                "shabad": 1,
                "salok": 1,
                "doha": 0,
                "ramaini": 0,
                "sakhi": 177,
                "pad": 30,
            },
        )
        self.assertEqual(manifest["variant_total"], 141)
        self.assertEqual(
            manifest["variant_counts_by_genre"],
            {
                "shabad": 0,
                "salok": 0,
                "doha": 0,
                "ramaini": 0,
                "sakhi": 137,
                "pad": 4,
            },
        )

        accounting = census["reader_accounting"]
        self.assertEqual(
            accounting["raw"]["by_collection"]["sggs_salok"],
            {"records": 245, "main_lines": 490, "notes": 1, "variants": 0},
        )
        self.assertEqual(accounting["raw"]["records"], 2110)
        self.assertEqual(accounting["raw"]["main_lines"], 9536)
        self.assertEqual(accounting["raw"]["notes"], 209)
        self.assertEqual(accounting["raw"]["variants"], 141)
        self.assertEqual(
            accounting["pp_partition"]["matched_to_sggs_shabad"], 145
        )
        self.assertEqual(accounting["pp_partition"]["pp_only_linked"], 27)
        self.assertEqual(accounting["pp_partition"]["linked_total"], 172)
        self.assertEqual(accounting["pp_partition"]["unique_published"], 49)
        self.assertEqual(accounting["pp_partition"]["linked_main_lines"], 1400)
        self.assertEqual(accounting["pp_partition"]["unique_main_lines"], 339)
        expected_unique_ids = [
            f"pad_parishisht_{number}"
            for number in schema.READER_UNIQUE_PP_PAD_NUMBERS
        ]
        self.assertEqual(
            accounting["pp_partition"]["unique_composition_ids"],
            expected_unique_ids,
        )
        self.assertEqual(
            accounting["sp_partition"],
            {
                "total": 192,
                "linked_total": 192,
                "linked_canonical": 190,
                "linked_supplemental": 2,
                "unique_published": 0,
                "linked_main_lines": 384,
            },
        )
        self.assertEqual(
            accounting["reconciled_away"],
            {
                "records": 364,
                "main_lines": 1784,
                "notes": 0,
                "variants": 0,
                "breakdown": {"pp_linked": 172, "sp_linked": 192},
            },
        )
        self.assertEqual(
            accounting["reader"],
            {
                "compositions": 1746,
                "main_lines": 7752,
                "notes": 209,
                "variants": 141,
            },
        )
        self.assertEqual(
            accounting["raw"]["records"],
            accounting["reader"]["compositions"]
            + accounting["reconciled_away"]["records"],
        )
        self.assertEqual(
            accounting["raw"]["main_lines"],
            accounting["reader"]["main_lines"]
            + accounting["reconciled_away"]["main_lines"],
        )
        self.assertTrue(all(accounting["cross_checks"].values()))

    def test_census_reader_work_mapping(self):
        mapping = self.document["census"]["reader_work_mapping"]
        self.assertTrue(mapping["id_policy"].strip())
        self.assertTrue(mapping["order_policy"].strip())

        shabad = mapping["shabad"]
        self.assertEqual(shabad["work_count"], 150)
        self.assertEqual(shabad["composition_count"], 150)
        self.assertEqual(shabad["main_line_count"], 1689)
        self.assertEqual(shabad["note_count"], 1)
        self.assertEqual(shabad["added_legacy_work_uid"], "kabir_shabad_26")
        self.assertEqual(shabad["scope"], "canonical_core")

        salok = mapping["salok"]
        self.assertEqual(salok["canonical"]["work_count"], 243)
        self.assertEqual(salok["canonical"]["composition_count"], 243)
        self.assertEqual(salok["canonical"]["main_line_count"], 486)
        self.assertEqual(salok["canonical"]["scope"], "canonical_core")
        supplemental = salok["supplemental"]
        self.assertEqual(supplemental["scope"], "supplemental_sggs_appendix")
        self.assertEqual(supplemental["work_count"], 2)
        self.assertEqual(supplemental["composition_count"], 2)
        self.assertEqual(supplemental["main_line_count"], 4)
        self.assertEqual(supplemental["note_count"], 1)
        self.assertEqual(
            supplemental["items"],
            [
                {
                    "supplement_number": 1,
                    "composition_id": "sggs_salok_supplement_1",
                    "salok_number": None,
                    "work_uid": "kabir_salok_244",
                    "work_id": 244,
                    "canonical_order": 244,
                    "scope": "supplemental_sggs_appendix",
                    "main_line_count": 2,
                    "note_count": 0,
                },
                {
                    "supplement_number": 2,
                    "composition_id": "sggs_salok_supplement_2",
                    "salok_number": None,
                    "work_uid": "kabir_salok_245",
                    "work_id": 245,
                    "canonical_order": 245,
                    "scope": "supplemental_sggs_appendix",
                    "main_line_count": 2,
                    "note_count": 1,
                },
            ],
        )

        doha = mapping["doha"]
        self.assertEqual(doha["scope"], "supplemental_popular")
        self.assertEqual(doha["work_count"], 84)
        self.assertEqual(doha["composition_count"], 84)
        self.assertEqual(doha["main_line_count"], 168)
        self.assertEqual(doha["work_uid_pattern"], "kabir_doha_{doha_number}")

        ramaini = mapping["ramaini"]
        self.assertEqual(ramaini["work_count"], 7)
        self.assertEqual(ramaini["composition_count"], 7)
        self.assertEqual(ramaini["main_line_count"], 541)
        self.assertEqual(
            [entry["ramaini_key"] for entry in ramaini["entries"]],
            list(schema.GV_RAMAINI_KEYS),
        )
        self.assertEqual(
            [entry["work_uid"] for entry in ramaini["entries"]],
            [f"kabir_ramaini_{number}" for number in range(2, 9)],
        )
        self.assertEqual(
            [entry["composition_id"] for entry in ramaini["entries"]],
            [f"gv_ramaini_{key}" for key in schema.GV_RAMAINI_KEYS],
        )
        self.assertTrue(
            all(
                entry["scope"] == "canonical_core"
                for entry in ramaini["entries"]
            )
        )
        self.assertEqual(
            ramaini["excluded_suho"]["published_once_as_work_uid"],
            "kabir_pad_16",
        )
        self.assertEqual(
            ramaini["excluded_suho"]["legacy_alias_uid"],
            "kabir_ramaini_1",
        )

        sakhi = mapping["sakhi"]
        self.assertEqual(sakhi["work_count"], 59)
        self.assertEqual(sakhi["composition_count"], 807)
        self.assertEqual(sakhi["main_line_count"], 1618)
        self.assertEqual(sakhi["note_count"], 177)
        self.assertEqual(sakhi["variant_count"], 137)
        self.assertEqual(
            [entry["ang_key"] for entry in sakhi["angs"]],
            list(schema.GV_SAKHI_ANG_KEYS),
        )
        self.assertEqual(
            [entry["canonical_order"] for entry in sakhi["angs"]],
            list(range(1, 60)),
        )
        self.assertEqual(
            [entry["work_uid"] for entry in sakhi["angs"]],
            [
                schema.LEGACY_GV_SAKHI_WORK_UIDS[key]
                for key in schema.GV_SAKHI_ANG_KEYS
            ],
        )
        self.assertEqual(
            sorted(entry["work_id"] for entry in sakhi["angs"]),
            list(range(1, 60)),
        )
        self.assertEqual(
            sum(entry["composition_count"] for entry in sakhi["angs"]), 807
        )
        self.assertEqual(
            sum(entry["main_line_count"] for entry in sakhi["angs"]), 1618
        )
        self.assertEqual(
            sum(entry["note_count"] for entry in sakhi["angs"]), 177
        )
        self.assertEqual(
            sum(entry["variant_count"] for entry in sakhi["angs"]), 137
        )

        pad = mapping["pad"]
        self.assertEqual(pad["work_count"], 18)
        self.assertEqual(pad["composition_count"], 453)
        self.assertEqual(
            pad["work_scope_counts"],
            {"canonical_core": 17, "parishisht_unique": 1},
        )
        self.assertEqual(
            pad["composition_scope_counts"],
            {"canonical_core": 404, "parishisht_unique": 49},
        )
        self.assertEqual(
            [entry["raag_key"] for entry in pad["gv_raags"]],
            list(schema.GV_PAD_RAAG_KEYS),
        )
        self.assertEqual(
            [entry["work_uid"] for entry in pad["gv_raags"]],
            [
                schema.LEGACY_GV_PAD_WORK_UIDS[key]
                for key in schema.GV_PAD_RAAG_KEYS
            ],
        )
        self.assertEqual(
            sorted(entry["work_id"] for entry in pad["gv_raags"]),
            list(range(1, 18)),
        )
        self.assertEqual(
            sum(entry["composition_count"] for entry in pad["gv_raags"]),
            404,
        )
        self.assertEqual(
            sum(entry["main_line_count"] for entry in pad["gv_raags"]), 2907
        )
        self.assertEqual(
            sum(entry["note_count"] for entry in pad["gv_raags"]), 29
        )
        self.assertEqual(
            sum(entry["variant_count"] for entry in pad["gv_raags"]), 4
        )
        unique_pp = pad["unique_pp"]
        self.assertEqual(unique_pp["work_uid"], "kabir_pad_18")
        self.assertEqual(unique_pp["work_id"], 18)
        self.assertEqual(unique_pp["canonical_order"], 18)
        self.assertEqual(unique_pp["scope"], "parishisht_unique")
        self.assertEqual(unique_pp["title_hi"], "पद परिशिष्ट: अप्रतिरूप पद")
        self.assertEqual(unique_pp["title_en"], "Pad-Parishisht: Unique Pads")
        self.assertEqual(unique_pp["composition_count"], 49)
        self.assertEqual(unique_pp["main_line_count"], 339)
        self.assertEqual(unique_pp["note_count"], 1)
        self.assertEqual(unique_pp["variant_count"], 0)
        self.assertEqual(
            unique_pp["source_pad_numbers"],
            list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        )
        self.assertEqual(
            unique_pp["composition_ids"],
            [
                f"pad_parishisht_{number}"
                for number in schema.READER_UNIQUE_PP_PAD_NUMBERS
            ],
        )
        self.assertEqual(
            unique_pp["note_composition_ids"], ["pad_parishisht_133"]
        )
        self.assertIn("kabir_pad_18", unique_pp["placement"])

    def test_census_legacy_volumes_and_readme_claims(self):
        census = self.document["census"]
        legacy = census["legacy_uid_compatibility"]
        self.assertEqual(legacy["legacy_work_total"], 562)
        self.assertEqual(
            legacy["legacy_counts_by_genre"],
            {
                "shabad": 149,
                "salok": 245,
                "doha": 84,
                "ramaini": 8,
                "sakhi": 59,
                "pad": 17,
            },
        )
        self.assertEqual(legacy["legacy_uids_preserved_in_manifest"], 561)
        self.assertEqual(
            legacy["legacy_preserved_counts_by_genre"],
            {
                "shabad": 149,
                "salok": 245,
                "doha": 84,
                "ramaini": 7,
                "sakhi": 59,
                "pad": 17,
            },
        )
        self.assertEqual(legacy["aliases"], {"kabir_ramaini_1": "kabir_pad_16"})
        self.assertEqual(
            legacy["new_canonical_work_uids"],
            ["kabir_shabad_26", "kabir_pad_18"],
        )
        self.assertEqual(legacy["manifest_work_total"], 563)

        volumes = census["published_volumes"]
        self.assertEqual(len(volumes), 6)
        self.assertEqual(
            [volume["file"] for volume in volumes],
            [
                "content/kabir/Sant_Kabir_Shabad_Trilingual.md",
                "content/kabir/Sant_Kabir_Salok_Trilingual.md",
                "content/kabir/Sant_Kabir_Dohe_Trilingual.md",
                "content/kabir/Sant_Kabir_Ramaini_Trilingual.md",
                "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md",
                "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md",
            ],
        )
        self.assertEqual(
            [volume["work_count"] for volume in volumes],
            [150, 245, 84, 7, 59, 18],
        )
        self.assertEqual(
            [volume["composition_count"] for volume in volumes],
            [150, 245, 84, 7, 807, 453],
        )
        self.assertEqual(
            [volume["main_line_count"] for volume in volumes],
            [1689, 490, 168, 541, 1618, 3246],
        )
        shabad_claims = " ".join(
            volumes[0][key]
            for key in ("volume_claim_hi", "volume_claim_en")
        )
        self.assertIn("150", shabad_claims)
        self.assertIn("26", shabad_claims)
        self.assertIn("1,689", shabad_claims)
        self.assertNotIn("149", shabad_claims)
        salok_claims = " ".join(
            volumes[1][key]
            for key in ("volume_claim_hi", "volume_claim_en")
        )
        self.assertIn("243", salok_claims)
        self.assertIn("239", salok_claims)
        self.assertIn("490", salok_claims)
        self.assertNotIn("245", salok_claims)
        pad_claims = " ".join(
            volumes[5][key]
            for key in ("volume_claim_hi", "volume_claim_en")
        )
        for token in (
            "17",
            "404",
            "2,907",
            "29",
            "4",
            "kabir_pad_18",
            "49",
            "339",
            "18",
            "453",
            "3,246",
        ):
            self.assertIn(token, pad_claims)
        self.assertNotIn("407", pad_claims)

        readme = census["readme_claims"]
        self.assertEqual(readme["kabir_work_total"], 563)
        self.assertEqual(readme["kabir_composition_total"], 1746)
        self.assertEqual(
            readme["kabir_heading_en"], "Sant Kabir Das — 563 Masterpieces"
        )
        self.assertIn("563", readme["kabir_heading_hi"])
        self.assertEqual(readme["archive_total_claim"], 1674)
        self.assertEqual(readme["hub_total_compositions_claim"], 1692)
        self.assertEqual(readme["volume_count"], 6)
        self.assertEqual(len(readme["legacy_claims_replaced"]), 6)
        self.assertEqual(
            readme["sync_targets"],
            [
                "README.md",
                "data/hub_manifest.js",
                "assets/js/app.js",
                "index.html",
            ],
        )
        for summary_key in ("kabir_summary_hi", "kabir_summary_en"):
            summary = readme[summary_key]
            for token in (
                "563",
                "1,746",
                "150",
                "243",
                "7",
                "59",
                "807",
                "17",
                "404",
                "49",
                "84",
            ):
                self.assertIn(token, summary)

    def test_validate_census_rejects_tampering(self):
        census = self.document["census"]
        dispositions = self.document["pp_only_dispositions"]
        reconcile.validate_census(census, dispositions)
        reconcile.validate_census(census)

        def assert_tamper(mutate, use_dispositions=False):
            tampered = copy.deepcopy(census)
            mutate(tampered)
            with self.assertRaises(reconcile.ReconciliationError):
                reconcile.validate_census(
                    tampered,
                    dispositions if use_dispositions else None,
                )

        assert_tamper(lambda c: c["manifest"].__setitem__("work_total", 562))
        assert_tamper(
            lambda c: c["manifest"]["work_counts_by_genre"].__setitem__(
                "shabad", 149
            )
        )
        assert_tamper(
            lambda c: c["manifest"]["main_line_counts_by_scope"].__setitem__(
                "canonical_core", 7240
            )
        )
        assert_tamper(
            lambda c: c["reader_accounting"]["raw"].__setitem__(
                "records", 2109
            )
        )
        assert_tamper(
            lambda c: c["reader_accounting"]["pp_partition"][
                "unique_composition_ids"
            ].pop()
        )
        assert_tamper(
            lambda c: c["reader_accounting"]["cross_checks"].__setitem__(
                "sp_all_linked", False
            )
        )
        assert_tamper(
            lambda c: c["legacy_uid_compatibility"].__setitem__(
                "legacy_uids_preserved_in_manifest", 562
            )
        )
        assert_tamper(
            lambda c: c["reader_work_mapping"]["ramaini"]["entries"][0].__setitem__(
                "work_uid", "kabir_ramaini_1"
            )
        )
        assert_tamper(
            lambda c: c["reader_work_mapping"]["sakhi"]["angs"][0].__setitem__(
                "main_line_count",
                c["reader_work_mapping"]["sakhi"]["angs"][0]["main_line_count"]
                + 1,
            )
        )
        assert_tamper(
            lambda c: c["reader_work_mapping"]["pad"]["unique_pp"][
                "source_pad_numbers"
            ].pop()
        )
        assert_tamper(
            lambda c: c["reader_work_mapping"]["pad"]["unique_pp"].__setitem__(
                "note_composition_ids", []
            )
        )
        assert_tamper(
            lambda c: c["published_volumes"][0].__setitem__(
                "volume_claim_hi",
                c["published_volumes"][0]["volume_claim_hi"] + " 149",
            )
        )
        assert_tamper(lambda c: c["published_volumes"].pop())
        assert_tamper(
            lambda c: c["readme_claims"].__setitem__(
                "archive_total_claim", 1673
            )
        )
        assert_tamper(
            lambda c: c["readme_claims"]["sync_targets"].pop()
        )
        assert_tamper(
            lambda c: c["readme_claims"].__setitem__(
                "kabir_summary_en",
                c["readme_claims"]["kabir_summary_en"].replace(
                    "49 unique pads", "50 unique pads"
                ),
            )
        )
        assert_tamper(
            lambda c: c["scope_policy"].__setitem__(
                "canonical_core", "tampered"
            )
        )

        bad_dispositions = copy.deepcopy(dispositions)
        unique_number = schema.READER_UNIQUE_PP_PAD_NUMBERS[0]
        unique_item = next(
            item
            for item in bad_dispositions["items"]
            if item["pp_number"] == unique_number
        )
        unique_item["category"] = "linked"
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_census(census, bad_dispositions)

        tampered_document = dict(self.document)
        tampered_census = copy.deepcopy(census)
        tampered_census["manifest"]["work_total"] = 562
        tampered_document["census"] = tampered_census
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(tampered_document)

        missing_census = dict(self.document)
        missing_census.pop("census")
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(missing_census)

    def test_validate_reconciliation_rejects_tampering(self):
        reconcile.validate_reconciliation(self.document)

        duplicate = copy.deepcopy(self.document)
        links = duplicate["crosswalks"]["pp_pads_to_sggs_shabads"]["links"]
        links[1]["pp_id"] = links[0]["pp_id"]
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(duplicate)

        bad_score = copy.deepcopy(self.document)
        bad_score["crosswalks"]["sggs_shabads_to_gv_pads"]["links"][0][
            "score"
        ] = 1.5
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(bad_score)

        missing_salok = copy.deepcopy(self.document)
        missing_salok["crosswalks"]["sggs_saloks_to_gv_sakhis"]["links"].pop()
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(missing_salok)

        bad_disposition = copy.deepcopy(self.document)
        bad_disposition["pp_only_dispositions"]["items"][0][
            "disposition"
        ] = "unique_candidate"
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(bad_disposition)

        missing_disposition = copy.deepcopy(self.document)
        missing_disposition["pp_only_dispositions"]["items"].pop()
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(missing_disposition)

        forged_link = copy.deepcopy(self.document)
        forged_link["pp_only_dispositions"]["items"][0][
            "linked_canonical_id"
        ] = "gv_pad_forged_999"
        with self.assertRaises(reconcile.ReconciliationError):
            reconcile.validate_reconciliation(forged_link)

    def test_reconciliation_is_deterministic_and_artifact_matches(self):
        serialized = reconcile.serialize_reconciliation(self.document)
        artifact = reconcile.OUTPUT_PATH.read_text(encoding="utf-8")
        self.assertEqual(artifact, serialized)

        second = reconcile.build_reconciliation()
        self.assertEqual(
            reconcile.serialize_reconciliation(second),
            serialized,
        )
        self.assertEqual(second, self.document)


if __name__ == "__main__":
    unittest.main()
