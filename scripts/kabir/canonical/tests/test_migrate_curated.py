# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.1 deterministic legacy-content migration map."""

import contextlib
import copy
import hashlib
import io
import json
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import migrate_curated  # noqa: E402

ARTIFACT_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"


class MigrationMapHelperTests(unittest.TestCase):
    def test_normalization_strips_zero_width_and_collapses_whitespace(self):
        self.assertEqual(
            migrate_curated.normalize_for_match(
                "  क\u200cबीर\n\tराम\u200d  "
            ),
            "कबीर राम",
        )

    def test_strip_forms_handles_tipani_prefix_and_nested_brackets(self):
        forms = migrate_curated.strip_forms("(टिप्पणी: [कबीर राम])")
        self.assertIn("(टिप्पणी: [कबीर राम])", forms)
        self.assertIn("टिप्पणी: [कबीर राम]", forms)
        self.assertIn("कबीर राम", forms)

    def test_compare_text_methods_and_fuzzy_threshold(self):
        self.assertEqual(
            migrate_curated.compare_text("कबीर", "कबीर"), ("exact", None)
        )
        self.assertEqual(
            migrate_curated.compare_text(" कबीर  ", "कबीर"),
            ("normalized", None),
        )
        self.assertEqual(
            migrate_curated.compare_text("कबीर", "कबीर।"),
            ("skeleton", None),
        )
        method, similarity = migrate_curated.compare_text(
            "कबीर राम", "कबीर रामन", allow_fuzzy=True
        )
        self.assertEqual(method, "fuzzy")
        self.assertGreaterEqual(similarity, migrate_curated.FUZZY_THRESHOLD)
        self.assertEqual(
            migrate_curated.compare_text(
                "कबीर राम", "कबीर रामन", allow_fuzzy=False
            ),
            (None, None),
        )
        self.assertEqual(
            migrate_curated.compare_text("राम", "कबीर", allow_fuzzy=True),
            (None, None),
        )

    def test_load_and_verify_inputs_rejects_baseline_hash_mismatch(self):
        with mock.patch.object(
            migrate_curated, "_sha256_file", return_value="0" * 64
        ):
            with self.assertRaises(migrate_curated.MigrationError):
                migrate_curated.load_and_verify_inputs()


class MigrationMapArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = migrate_curated.build_migration_map()
        cls.works = {record["legacy_uid"]: record for record in cls.doc["works"]}
        cls.targets = {target["target_id"]: target for target in cls.doc["targets"]}

    def test_source_snapshot_pins_baseline_and_published_legacy_unchanged(self):
        snapshot = self.doc["source_snapshot"]
        self.assertEqual(
            snapshot["legacy"],
            {
                "path": "data/kabir/kabir_data.json",
                "sha256": migrate_curated.LEGACY_BASELINE_SHA256,
                "bytes": 10703589,
                "works": 562,
                "lines": 10824,
            },
        )
        self.assertEqual(
            snapshot["reconciliation"],
            {
                "path": "data/kabir/canonical/reconciliation.json",
                "sha256": migrate_curated.RECONCILIATION_BASELINE_SHA256,
                "bytes": 429094,
                "manifest_work_total": 563,
                "manifest_composition_total": 1746,
            },
        )
        self.assertEqual(len(snapshot["raw_files"]), 8)
        self.assertEqual(
            [entry["collection"] for entry in snapshot["raw_files"]],
            [
                "sggs_shabad",
                "sggs_salok",
                "gv_pad",
                "gv_sakhi",
                "gv_ramaini",
                "pad_parishisht",
                "sakhi_parishisht",
                "popular_doha",
            ],
        )
        for entry in snapshot["raw_files"]:
            raw_path = (
                ROOT / "data" / "kabir" / "canonical" / "raw" / entry["file"]
            )
            self.assertEqual(
                hashlib.sha256(raw_path.read_bytes()).hexdigest(),
                entry["sha256"],
            )
        self.assertEqual(
            migrate_curated.LEGACY_PATH.relative_to(ROOT).as_posix(),
            "data/kabir/canonical/legacy_baseline.json",
        )
        legacy_bytes = migrate_curated.LEGACY_PATH.read_bytes()
        self.assertEqual(
            hashlib.sha256(legacy_bytes).hexdigest(),
            migrate_curated.LEGACY_BASELINE_SHA256,
        )

    def test_target_universe_frozen_counts_and_coverage_partition(self):
        universe = self.doc["target_universe"]
        self.assertEqual(universe["target_count"], 8333)
        self.assertEqual(
            universe["by_kind"],
            {
                "main": 7752,
                "note": 217,
                "variant": 300,
                "variant_note": 4,
                "source_heading": 7,
                "editorial_frontmatter": 17,
                "excluded_appendix": 36,
            },
        )
        self.assertEqual(
            universe["by_coverage"],
            {
                "mapped_retained": 7182,
                "mapped_excluded_appendix": 36,
                "superseded_reference_only": 541,
                "raw_only": 574,
            },
        )
        self.assertEqual(
            universe["by_coverage_class"],
            {
                "mapped_content": 7218,
                "superseded_reference_only": 541,
                "raw_only": 574,
            },
        )
        self.assertEqual(universe["owned_work_count"], 563)
        self.assertEqual(universe["unowned_target_count"], 11)
        self.assertEqual(len(self.doc["targets"]), 8333)
        self.assertEqual(len(self.targets), 8333)
        self.assertEqual(
            universe["by_kind_coverage"]["editorial_frontmatter"],
            {
                "mapped_retained": 1,
                "mapped_excluded_appendix": 0,
                "superseded_reference_only": 0,
                "raw_only": 16,
            },
        )
        self.assertEqual(
            universe["by_kind_coverage"]["excluded_appendix"],
            {
                "mapped_retained": 0,
                "mapped_excluded_appendix": 36,
                "superseded_reference_only": 0,
                "raw_only": 0,
            },
        )
        for target_id in (
            "main:gv_pad_gaudi_1:0",
            "note:gv_pad_suho_1:0:0",
            "variant:gv_sakhi_chaanak_10:0:0",
            "variant_note:gv_pad_asavari_250:0:0",
            "source_heading:sggs_salok_209:0",
            "editorial_frontmatter:gv_pad:0:2",
            "excluded_appendix:gv_pad_suho_1:0:0",
        ):
            self.assertIn(target_id, self.targets)

    def test_legacy_accounting_accounts_for_all_562_works_and_content(self):
        accounting = self.doc["legacy_accounting"]
        self.assertEqual(accounting["work_total"], 562)
        self.assertEqual(accounting["line_total"], 10824)
        self.assertEqual(accounting["nonempty_line_total"], 9810)
        self.assertEqual(accounting["blank_line_total"], 1014)
        for genre, (work_count, line_count, nonempty, blank) in (
            ("shabad", (149, 1678, 1678, 0)),
            ("salok", (245, 496, 496, 0)),
            ("doha", (84, 168, 168, 0)),
            ("ramaini", (8, 2604, 2603, 1)),
            ("sakhi", (59, 2806, 1868, 938)),
            ("pad", (17, 3072, 2997, 75)),
        ):
            data = accounting["by_genre"][genre]
            self.assertEqual(
                (
                    data["work_count"],
                    data["line_count"],
                    data["nonempty_line_count"],
                    data["blank_line_count"],
                ),
                (work_count, line_count, nonempty, blank),
                genre,
            )
        self.assertEqual(len(self.doc["works"]), 562)
        self.assertEqual(len(self.works), 562)
        self.assertEqual(
            self.doc["reports"]["mapped"]["legacy_work_total"], 562
        )
        self.assertEqual(
            self.doc["reports"]["changed"]["work_changes"][
                "preserved_legacy_work_count"
            ],
            561,
        )
        self.assertEqual(
            self.doc["reports"]["changed"]["work_changes"][
                "raw_only_target_count"
            ],
            574,
        )
        unmapped = self.doc["reports"]["unmapped"]["legacy_unmapped"]
        self.assertEqual(
            unmapped,
            {
                "work_count": 0,
                "works": [],
                "line_count": 0,
                "lines": [],
                "nonempty_content_row_count": 0,
            },
        )

        metadata = accounting["work_metadata"]
        self.assertEqual(metadata["work_count"], 562)
        self.assertEqual(metadata["expected_fields"], list(
            migrate_curated.EXPECTED_LEGACY_WORK_FIELDS
        ))
        self.assertEqual(metadata["field_value_count"], 562 * 16)
        self.assertEqual(metadata["nonempty_field_value_count"], 562 * 16)
        self.assertEqual(metadata["migrated_field_value_count"], 554 * 16)
        self.assertEqual(metadata["not_migrated_field_value_count"], 8 * 16)
        self.assertTrue(metadata["all_fields_present"])
        self.assertTrue(metadata["all_fields_nonempty"])
        self.assertEqual(len(metadata["not_migrated_work_uids"]), 8)
        self.assertEqual(
            metadata["work_mapping_statuses"],
            {
                "mapped_retained": 554,
                "superseded_reference_only": 7,
                "alias_duplicate": 1,
            },
        )
        self.assertEqual(
            metadata["work_metadata_statuses"],
            {
                "retained_to_canonical_work": 554,
                "superseded_pending_fresh_authoring": 7,
                "alias_duplicate_not_migrated": 1,
            },
        )
        for field in migrate_curated.EXPECTED_LEGACY_WORK_FIELDS:
            self.assertEqual(
                metadata["by_field"][field],
                {
                    "present": 562,
                    "nonempty": 562,
                    "migrated_nonempty": 554,
                    "not_migrated_nonempty": 8,
                },
                field,
            )

        line_accounting = accounting["line_content_accounting"]
        self.assertEqual(line_accounting["line_total"], 10824)
        self.assertEqual(line_accounting["nonempty_row_total"], 9810)
        self.assertEqual(line_accounting["blank_row_total"], 1014)
        self.assertEqual(line_accounting["nonempty_field_value_total"], 34556)
        self.assertEqual(
            line_accounting["nonempty_row_content_uses"],
            {
                "retained_active": 7171,
                "excluded_appendix": 36,
                "superseded_reference": 2046,
                "duplicate_of_retained": 23,
                "duplicate_of_superseded": 534,
            },
        )
        self.assertEqual(
            line_accounting["blank_row_content_uses"],
            {
                "structural_blank": 1002,
                "blank_mapped_target": 11,
                "duplicate_boundary": 1,
            },
        )
        self.assertEqual(
            line_accounting["line_dispositions"],
            {
                "mapped_retained": 7182,
                "mapped_excluded_appendix": 36,
                "superseded_reference": 2046,
                "duplicate_covered": 557,
                "duplicate_boundary": 1,
                "structural_marker": 1002,
            },
        )
        self.assertEqual(
            line_accounting["by_field"]["hindi_line_translations"],
            {
                "genres": ["ramaini", "sakhi", "pad"],
                "row_count": 8482,
                "nonempty_row_count": 7468,
                "blank_row_count": 1014,
            },
        )
        self.assertEqual(
            line_accounting["by_field"]["hindi_gloss"],
            {
                "genres": [
                    "shabad",
                    "salok",
                    "doha",
                    "ramaini",
                    "sakhi",
                    "pad",
                ],
                "row_count": 10824,
                "nonempty_row_count": 9810,
                "blank_row_count": 1014,
            },
        )

        for record in self.doc["works"]:
            uid = record["legacy_uid"]
            self.assertEqual(
                len(record["lines"]), record["legacy_line_count"], uid
            )
            for line in record["lines"]:
                self.assertIn(line["disposition"], migrate_curated.VALID_LINE_DISPOSITIONS)
                for target_id in line.get("targets", []):
                    self.assertIn(target_id, self.targets)
                    self.assertNotEqual(
                        self.targets[target_id]["coverage"], "raw_only", uid
                    )
                if line["content"] == "present":
                    self.assertNotIn(
                        line["content_use"],
                        (
                            "structural_blank",
                            "blank_mapped_target",
                            "duplicate_boundary",
                        ),
                    )
                else:
                    self.assertIn(
                        line["content_use"],
                        (
                            "structural_blank",
                            "blank_mapped_target",
                            "duplicate_boundary",
                        ),
                    )
        self.assertFalse(
            any(
                line["disposition"] == "structural_marker"
                and (line["targets"] or line["content"] == "present")
                for record in self.doc["works"]
                for line in record["lines"]
            )
        )

    def test_match_methods_and_changed_report(self):
        expected_methods = {
            "shabad": {
                "exact": 1257,
                "normalized": 0,
                "skeleton": 299,
                "fuzzy": 122,
            },
            "salok": {
                "exact": 251,
                "normalized": 0,
                "skeleton": 245,
                "fuzzy": 0,
            },
            "doha": {
                "exact": 168,
                "normalized": 0,
                "skeleton": 0,
                "fuzzy": 0,
            },
            "ramaini": {
                "exact": 2589,
                "normalized": 15,
                "skeleton": 0,
                "fuzzy": 0,
            },
            "sakhi": {
                "exact": 1771,
                "normalized": 43,
                "skeleton": 56,
                "fuzzy": 0,
            },
            "pad": {
                "exact": 2961,
                "normalized": 44,
                "skeleton": 1,
                "fuzzy": 0,
            },
        }
        for genre, expected in expected_methods.items():
            self.assertEqual(
                self.doc["legacy_accounting"]["by_genre"][genre][
                    "line_match_methods"
                ],
                expected,
                genre,
            )
        changed = self.doc["reports"]["changed"]
        self.assertEqual(
            changed["match_method_totals"],
            {
                "exact": 8997,
                "normalized": 102,
                "skeleton": 601,
                "fuzzy": 122,
            },
        )
        self.assertEqual(
            changed["match_methods_by_genre"], expected_methods
        )
        self.assertEqual(changed["non_exact_line_count"], 825)
        self.assertEqual(len(changed["non_exact_lines"]), 825)
        first = changed["non_exact_lines"][0]
        self.assertEqual(first["legacy_uid"], "kabir_shabad_1")
        self.assertEqual(first["line_index"], 6)
        self.assertEqual(first["method"], "skeleton")
        self.assertEqual(first["targets"], ["main:sggs_shabad_1:6"])
        self.assertEqual(
            first["legacy_text"], "जाँ तिसु भावै ता लागै भाउ ॥"
        )
        self.assertEqual(
            first["target_texts"], ["जां तिसु भावै ता लागै भाउ ॥"]
        )
        fuzzy = [
            entry
            for entry in changed["non_exact_lines"]
            if entry["method"] == "fuzzy"
        ]
        self.assertEqual(len(fuzzy), 122)
        for entry in fuzzy:
            self.assertGreaterEqual(
                entry["similarity"], migrate_curated.FUZZY_THRESHOLD
            )
        self.assertEqual(
            min(entry["similarity"] for entry in fuzzy), 0.88
        )
        self.assertEqual(
            max(entry["similarity"] for entry in fuzzy), 0.980392
        )

    def test_ambiguities_record_known_multi_hit_resolutions(self):
        ambiguities = {
            (item["legacy_uid"], item["line_index"]): (
                item["candidate_count"],
                item["targets"],
            )
            for item in self.doc["ambiguities"]
        }
        self.assertEqual(
            ambiguities,
            {
                ("kabir_sakhi_11", 30): (
                    2,
                    ["note:gv_sakhi_chaanak_10:1:0"],
                ),
                ("kabir_sakhi_29", 6): (
                    2,
                    ["main:gv_sakhi_laambi_3:0"],
                ),
                ("kabir_sakhi_29", 9): (
                    2,
                    ["main:gv_sakhi_laambi_4:0"],
                ),
                ("kabir_sakhi_41", 18): (
                    2,
                    ["main:gv_sakhi_sabad_6:0"],
                ),
                ("kabir_sakhi_41", 21): (
                    2,
                    ["main:gv_sakhi_sabad_7:0"],
                ),
                ("kabir_pad_6", 59): (
                    3,
                    ["variant_note:gv_pad_gaudi_5:0:0"],
                ),
                ("kabir_pad_6", 330): (
                    3,
                    ["variant_note:gv_pad_gaudi_41:0:0"],
                ),
                ("kabir_pad_6", 881): (
                    3,
                    ["variant_note:gv_pad_gaudi_127:0:0"],
                ),
            },
        )
        self.assertEqual(len(self.doc["ambiguities"]), 8)

    def test_ramaini_superseded_and_alias_cases(self):
        expected_counts = {
            "kabir_ramaini_2": 535,
            "kabir_ramaini_3": 501,
            "kabir_ramaini_4": 408,
            "kabir_ramaini_5": 282,
            "kabir_ramaini_6": 176,
            "kabir_ramaini_7": 110,
            "kabir_ramaini_8": 34,
        }
        boundary_count = 0
        for uid, count in expected_counts.items():
            record = self.works[uid]
            self.assertEqual(record["legacy_line_count"], count)
            self.assertEqual(record["canonical_work_uid"], uid)
            self.assertEqual(
                record["work_mapping_status"], "superseded_reference_only"
            )
            self.assertEqual(
                record["work_metadata_status"],
                "superseded_pending_fresh_authoring",
            )
            self.assertEqual(record["line_dispositions"], {
                "superseded_reference": count
            })
            for line in record["lines"]:
                self.assertEqual(line["content"], "present")
                self.assertEqual(line["disposition"], "superseded_reference")
                self.assertEqual(line["content_use"], "superseded_reference")
                self.assertIn(line["match_method"], ("exact", "normalized"))
                if len(line["targets"]) > 1:
                    boundary_count += 1
                    self.assertIn("embedded_title", line)
        self.assertEqual(boundary_count, 21)
        # kabir_ramaini_2 starts at the clean Granth Bavani line 0; its six
        # cumulative boundaries join the final line of one clean section to
        # the next section's first line.
        r2 = self.works["kabir_ramaini_2"]
        self.assertEqual(
            r2["lines"][0]["targets"], ["main:gv_ramaini_granth_bavani:0"]
        )
        boundaries = [
            line for line in r2["lines"] if len(line["targets"]) > 1
        ]
        self.assertEqual(
            boundaries[0]["targets"],
            [
                "main:gv_ramaini_granth_bavani:34",
                "main:gv_ramaini_satpadi:0",
            ],
        )
        self.assertEqual(boundaries[0]["embedded_title"], "सतपदी रमैणी")
        r8 = self.works["kabir_ramaini_8"]
        self.assertEqual(
            r8["lines"][-1]["targets"], ["main:gv_ramaini_chaupadi:33"]
        )
        # All 541 raw Ramaini main targets are referenced by the superseded
        # cumulative works and have superseded_reference_only coverage.
        ramaini_targets = [
            target
            for target in self.doc["targets"]
            if target["source_collection"] == "gv_ramaini"
            and target["kind"] == "main"
        ]
        self.assertEqual(len(ramaini_targets), 541)
        for target in ramaini_targets:
            self.assertEqual(
                target["coverage"], "superseded_reference_only"
            )

        alias = self.works["kabir_ramaini_1"]
        self.assertEqual(alias["canonical_work_uid"], "kabir_pad_16")
        self.assertEqual(alias["work_mapping_status"], "alias_duplicate")
        self.assertEqual(
            alias["work_metadata_status"], "alias_duplicate_not_migrated"
        )
        self.assertEqual(alias["legacy_line_count"], 558)
        self.assertEqual(alias["nonempty_line_count"], 557)
        self.assertEqual(alias["blank_line_count"], 1)
        self.assertEqual(
            alias["line_dispositions"],
            {"duplicate_covered": 557, "duplicate_boundary": 1},
        )
        self.assertEqual(
            alias["line_content_uses"],
            {
                "duplicate_of_retained": 23,
                "duplicate_of_superseded": 534,
                "duplicate_boundary": 1,
            },
        )
        for index in range(23):
            line = alias["lines"][index]
            self.assertEqual(
                line["targets"], [f"main:gv_pad_suho_1:{index}"]
            )
            self.assertEqual(line["content_use"], "duplicate_of_retained")
            self.assertEqual(
                line["duplicate_of"],
                {"work_uid": "kabir_pad_16", "line_index": index + 2},
            )
        boundary = alias["lines"][23]
        self.assertEqual(boundary["content"], "blank")
        self.assertEqual(boundary["disposition"], "duplicate_boundary")
        self.assertEqual(boundary["content_use"], "duplicate_boundary")
        self.assertEqual(
            boundary["targets"],
            ["note:gv_pad_suho_1:0:0", "main:gv_ramaini_granth_bavani:0"],
        )
        self.assertEqual(boundary["embedded_title"], "ग्रंथ बावनी")
        for index in range(24, 558):
            source_index = index - 24 + 1
            line = alias["lines"][index]
            source = r2["lines"][source_index]
            self.assertEqual(line["targets"], source["targets"])
            self.assertEqual(line["match_method"], source["match_method"])
            self.assertEqual(line["content_use"], "duplicate_of_superseded")
            self.assertEqual(
                line["duplicate_of"],
                {"work_uid": "kabir_ramaini_2", "line_index": source_index},
            )
        self.assertEqual(
            self.targets["main:gv_ramaini_granth_bavani:0"]["coverage"],
            "superseded_reference_only",
        )
        self.assertEqual(
            self.targets["note:gv_pad_suho_1:0:0"]["coverage"],
            "mapped_retained",
        )

    def test_raw_only_gaps_and_new_canonical_work_accounting(self):
        raw_only = self.doc["reports"]["unmapped"]["raw_only_targets"]
        self.assertEqual(raw_only["count"], 574)
        self.assertEqual(
            raw_only["by_kind"],
            {
                "main": 357,
                "note": 184,
                "variant": 16,
                "variant_note": 0,
                "source_heading": 1,
                "editorial_frontmatter": 16,
                "excluded_appendix": 0,
            },
        )
        self.assertEqual(
            raw_only["by_reason"],
            {
                "new_canonical_work_content_gap": 354,
                "legacy_main_variant_note_gap": 202,
                "supplemental_metadata_gap": 2,
                "editorial_frontmatter_gap": 16,
            },
        )
        self.assertEqual(
            raw_only["by_work"]["kabir_shabad_26"], 11
        )
        self.assertEqual(raw_only["by_work"]["kabir_pad_18"], 343)
        self.assertEqual(raw_only["by_work"]["kabir_shabad_150"], 1)
        self.assertEqual(raw_only["by_work"]["kabir_salok_244"], 1)
        self.assertEqual(raw_only["by_work"]["kabir_salok_245"], 1)
        self.assertEqual(raw_only["by_work"]["kabir_pad_6"], 2)
        self.assertEqual(raw_only["by_work"]["kabir_sakhi_16"], 19)
        self.assertEqual(raw_only["by_work"]["<unowned>"], 11)
        self.assertEqual(
            sum(
                count
                for uid, count in raw_only["by_work"].items()
                if uid.startswith("kabir_sakhi_")
            ),
            204,
        )
        # The 49 approved unique PP pads are grouped under kabir_pad_18:
        # 339 main lines + 4 note lines = 343; 4 PP frontmatter lines are
        # unowned editorial targets.
        pad_18_main = [
            target
            for target in self.doc["targets"]
            if target["work_uid"] == "kabir_pad_18"
            and target["kind"] == "main"
        ]
        pad_18_note = [
            target
            for target in self.doc["targets"]
            if target["work_uid"] == "kabir_pad_18"
            and target["kind"] == "note"
        ]
        self.assertEqual(len(pad_18_main), 339)
        self.assertEqual(len(pad_18_note), 4)
        self.assertTrue(
            all(
                target["coverage"] == "raw_only"
                for target in pad_18_main + pad_18_note
            )
        )
        unowned = [
            target
            for target in self.doc["targets"]
            if target["work_uid"] is None
        ]
        self.assertEqual(len(unowned), 11)
        self.assertEqual(
            Counter(target["source_collection"] for target in unowned),
            {
                "gv_ramaini": 3,
                "pad_parishisht": 4,
                "sakhi_parishisht": 4,
            },
        )
        self.assertTrue(all(t["kind"] == "editorial_frontmatter" for t in unowned))
        self.assertEqual(
            self.targets["editorial_frontmatter:gv_pad:0:2"]["coverage"],
            "mapped_retained",
        )
        self.assertEqual(
            len(
                [
                    target
                    for target in self.doc["targets"]
                    if target["source_collection"] == "gv_sakhi"
                    and target["kind"] == "editorial_frontmatter"
                    and target["coverage"] == "raw_only"
                ]
            ),
            3,
        )
        self.assertEqual(
            raw_only["items"][0]["coverage"], "raw_only"
        )
        self.assertTrue(
            all(item["reason"] in migrate_curated.RAW_ONLY_REASONS for item in raw_only["items"])
        )

    def test_duplicate_coverage_blank_markers_and_excluded_appendix(self):
        duplicate = self.doc["duplicate_coverage"]
        self.assertEqual(
            duplicate["linked_pad_parishisht"]["matched_to_sggs_shabads"], 145
        )
        self.assertEqual(
            duplicate["linked_pad_parishisht"][
                "pp_only_linked_to_gv_or_ramaini"
            ],
            27,
        )
        self.assertEqual(
            duplicate["linked_pad_parishisht"]["count"], 172
        )
        self.assertEqual(
            duplicate["linked_sakhi_parishisht"]["count"], 192
        )
        suho = duplicate["excluded_suho_ramaini_source"]
        self.assertEqual(suho["verse_line_count"], 23)
        self.assertEqual(suho["note_count"], 1)
        self.assertEqual(len(suho["covered_by_targets"]), 24)
        self.assertEqual(len(self.doc["targets"]), 8333)
        excluded_targets = [
            target
            for target in self.doc["targets"]
            if target["kind"] == "excluded_appendix"
        ]
        self.assertEqual(len(excluded_targets), 36)
        self.assertTrue(
            all(
                target["coverage"] == "mapped_excluded_appendix"
                for target in excluded_targets
            )
        )
        pad_16 = self.works["kabir_pad_16"]
        for line in pad_16["lines"][27:]:
            self.assertEqual(line["disposition"], "mapped_excluded_appendix")
            self.assertEqual(line["content_use"], "excluded_appendix")
            self.assertEqual(line["match_method"], "exact")
        self.assertEqual(
            [line["targets"][0] for line in pad_16["lines"][27:]],
            [target["target_id"] for target in excluded_targets],
        )
        self.assertEqual(
            self.works["kabir_pad_16"]["line_dispositions"].get(
                "mapped_excluded_appendix"
            ),
            36,
        )

        # Structural blanks: 935 sakhi doha markers + 33 standalone tipani
        # markers + 34 pad raag headers = 1,002; plus 11 blank mapped targets
        # and 1 duplicate boundary = 1,014 legacy blank rows.
        marker_counts = Counter()
        for record in self.doc["works"]:
            for line in record["lines"]:
                if line["disposition"] == "structural_marker":
                    marker_counts[line["marker_kind"]] += 1
        self.assertEqual(
            marker_counts,
            {
                "sakhi_doha_marker": 935,
                "pad_raag_header": 34,
                "standalone_tipani_marker": 33,
            },
        )
        blank_mapped = [
            (uid, line["index"], line["targets"][0])
            for uid, record in self.works.items()
            for line in record["lines"]
            if line["content_use"] == "blank_mapped_target"
        ]
        self.assertEqual(
            sorted(blank_mapped),
            [
                ("kabir_pad_1", 353, "variant_note:gv_pad_asavari_250:0:0"),
                ("kabir_pad_1", 411, "note:gv_pad_asavari_257:0:0"),
                ("kabir_pad_15", 205, "note:gv_pad_sorath_287:0:0"),
                ("kabir_pad_15", 308, "note:gv_pad_sorath_299:0:0"),
                ("kabir_pad_16", 26, "note:gv_pad_suho_1:0:0"),
                ("kabir_pad_6", 59, "variant_note:gv_pad_gaudi_5:0:0"),
                ("kabir_pad_6", 330, "variant_note:gv_pad_gaudi_41:0:0"),
                ("kabir_pad_6", 461, "note:gv_pad_gaudi_61:0:0"),
                ("kabir_pad_6", 881, "variant_note:gv_pad_gaudi_127:0:0"),
                ("kabir_sakhi_11", 30, "note:gv_sakhi_chaanak_10:1:0"),
                ("kabir_sakhi_36", 24, "variant:gv_sakhi_nindya_7:0:0"),
            ],
        )
        # Sakhi doha markers label the preceding couplet line; pad headers
        # associate with the following (next) target; there are no dangling
        # structural markers.
        sakhi_11 = self.works["kabir_sakhi_11"]
        marker_after_first = next(
            line
            for line in sakhi_11["lines"]
            if line["disposition"] == "structural_marker"
            and line["marker_kind"] == "sakhi_doha_marker"
        )
        self.assertEqual(
            marker_after_first["associated_target_id"],
            "main:gv_sakhi_chaanak_1:1",
        )
        pad_6 = self.works["kabir_pad_6"]
        self.assertEqual(
            pad_6["lines"][0]["associated_target_id"],
            "editorial_frontmatter:gv_pad:0:2",
        )
        for record in self.doc["works"]:
            for line in record["lines"]:
                if line["disposition"] == "structural_marker":
                    self.assertIn("associated_target_id", line)
                    self.assertIn(line["associated_target_id"], self.targets)

    def test_serialized_artifact_is_current_and_check_is_deterministic(self):
        self.assertTrue(ARTIFACT_PATH.is_file())
        self.assertEqual(
            ARTIFACT_PATH.read_text(encoding="utf-8"),
            migrate_curated.serialize_migration_map(self.doc),
        )
        self.assertEqual(migrate_curated.main(["--check"]), 0)
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(migrate_curated.main(["--check"]), 0)
        self.assertIn("Migration map: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(migrate_curated.main(["--bogus"]), 2)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(migrate_curated.MigrationError):
                migrate_curated.validate_migration_map(document)

        def set_item(sequence, index, key, value):
            sequence[index][key] = value

        cases = {
            "snapshot_legacy_hash": lambda d: d["source_snapshot"]["legacy"].__setitem__(
                "sha256", "0" * 64
            ),
            "snapshot_raw_order": lambda d: d["source_snapshot"]["raw_files"].reverse(),
            "method_threshold": lambda d: d["method"].__setitem__(
                "fuzzy_threshold", 0.5
            ),
            "target_coverage": lambda d: set_item(
                d["targets"], 0, "coverage", "mapped_retained"
            ),
            "target_missing": lambda d: d["targets"].pop(),
            "target_universe": lambda d: d["target_universe"]["by_kind"].__setitem__(
                "main", 7751
            ),
            "line_disposition": lambda d: set_item(
                d["works"][0]["lines"], 0, "disposition", "structural_marker"
            ),
            "work_metadata_status": lambda d: set_item(
                d["works"],
                0,
                "work_metadata_status",
                "alias_duplicate_not_migrated",
            ),
            "work_fields_migrated": lambda d: d["works"][-1]["work_fields"].__setitem__(
                "migrated_nonempty",
                [migrate_curated.EXPECTED_LEGACY_WORK_FIELDS[0]],
            ),
            "work_line_count": lambda d: set_item(
                d["works"], 0, "nonempty_line_count", 9999
            ),
            "metadata_field_count": lambda d: d["legacy_accounting"][
                "work_metadata"
            ]["by_field"]["title"].__setitem__("migrated_nonempty", 553),
            "metadata_total": lambda d: d["legacy_accounting"][
                "work_metadata"
            ].__setitem__("migrated_field_value_count", 554 * 16 - 1),
            "line_accounting": lambda d: d["legacy_accounting"][
                "line_content_accounting"
            ].__setitem__("nonempty_field_value_total", 1),
            "mapped_report": lambda d: d["reports"]["mapped"].__setitem__(
                "legacy_works_mapped_retained", 553
            ),
            "changed_totals": lambda d: d["reports"]["changed"][
                "match_method_totals"
            ].__setitem__("fuzzy", 121),
            "changed_text": lambda d: d["reports"]["changed"][
                "non_exact_lines"
            ][0].__setitem__("legacy_text", 123),
            "changed_order": lambda d: d["reports"]["changed"][
                "non_exact_lines"
            ].reverse(),
            "raw_only_reason": lambda d: d["reports"]["unmapped"][
                "raw_only_targets"
            ]["items"][0].__setitem__("reason", "bogus"),
            "raw_only_by_work": lambda d: d["reports"]["unmapped"][
                "raw_only_targets"
            ]["by_work"].__setitem__("kabir_pad_18", 342),
            "raw_only_count": lambda d: d["reports"]["unmapped"][
                "raw_only_targets"
            ].__setitem__("count", 573),
            "legacy_unmapped": lambda d: d["reports"]["unmapped"][
                "legacy_unmapped"
            ].__setitem__("work_count", 1),
            "duplicate_coverage": lambda d: d["duplicate_coverage"][
                "linked_pad_parishisht"
            ].__setitem__("count", 171),
            "ambiguities": lambda d: d["ambiguities"].pop(),
            "invariants": lambda d: d["invariants"].__setitem__(
                "target_total", 8332
            ),
            "unexpected_invariant": lambda d: d["invariants"].__setitem__(
                "extra", 1
            ),
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)


class MigrationMapCliTests(unittest.TestCase):
    def test_direct_path_and_module_check_invocations_pass(self):
        import subprocess

        for command in (
            [sys.executable, "scripts/kabir/canonical/migrate_curated.py", "--check"],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.migrate_curated",
                "--check",
            ],
        ):
            result = subprocess.run(
                command,
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=120,
            )
            self.assertEqual(
                result.returncode,
                0,
                (command, result.stdout, result.stderr),
            )
            self.assertIn("Migration map: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
