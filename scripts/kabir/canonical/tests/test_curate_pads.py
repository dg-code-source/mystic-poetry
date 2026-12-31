# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.4 curated Pad content."""

import contextlib
import copy
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import audit_all_translations as AUDIT  # noqa: E402
from scripts.kabir.canonical import curate_pads, schema  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
RAW_GV_PADS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_pads.json"
)
RAW_PP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "pad_parishisht.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "pads.json"
)

PUBLISHED_BASELINES = {
    "data/kabir/kabir_data.json": (
        "aabd6be1b83f463af67ed849800ccd24a90b605a2142957b54af6ce81f18587c"
    ),
    "data/kabir/kabir_data.js": (
        "46beba0f7aed8d084500c994ff6c1075bb90238aa24980fb68ca609043dcc9a4"
    ),
    "data/kabir/kabir_manifest.js": (
        "9596715e8cd7d575c785e1f6985876218fafa8616c83a33bdfa509e9d65726f7"
    ),
}

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
GV_WORK_METADATA_FIELDS = (
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "commentary",
    "tags",
)
PP_BATCH_1_IDS = (
    "pad_parishisht_3",
    "pad_parishisht_6",
    "pad_parishisht_7",
    "pad_parishisht_10",
    "pad_parishisht_13",
    "pad_parishisht_14",
    "pad_parishisht_18",
    "pad_parishisht_20",
    "pad_parishisht_25",
    "pad_parishisht_30",
)
PP_BATCH_2_IDS = (
    "pad_parishisht_31",
    "pad_parishisht_33",
    "pad_parishisht_36",
    "pad_parishisht_42",
    "pad_parishisht_58",
    "pad_parishisht_71",
    "pad_parishisht_77",
    "pad_parishisht_86",
    "pad_parishisht_88",
    "pad_parishisht_91",
)
PP_BATCH_3_IDS = (
    "pad_parishisht_93",
    "pad_parishisht_98",
    "pad_parishisht_101",
    "pad_parishisht_102",
    "pad_parishisht_103",
    "pad_parishisht_126",
    "pad_parishisht_132",
    "pad_parishisht_133",
    "pad_parishisht_135",
    "pad_parishisht_137",
)
PP_BATCH_4_IDS = (
    "pad_parishisht_138",
    "pad_parishisht_139",
    "pad_parishisht_140",
    "pad_parishisht_143",
    "pad_parishisht_145",
    "pad_parishisht_148",
    "pad_parishisht_149",
    "pad_parishisht_157",
    "pad_parishisht_160",
    "pad_parishisht_161",
)
PP_BATCH_5_IDS = (
    "pad_parishisht_166",
    "pad_parishisht_172",
    "pad_parishisht_173",
    "pad_parishisht_176",
    "pad_parishisht_187",
    "pad_parishisht_189",
    "pad_parishisht_198",
    "pad_parishisht_210",
    "pad_parishisht_220",
)
PP_AUTHORED_IDS = (
    PP_BATCH_1_IDS
    + PP_BATCH_2_IDS
    + PP_BATCH_3_IDS
    + PP_BATCH_4_IDS
    + PP_BATCH_5_IDS
)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CuratedPadSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw_gv = json.loads(RAW_GV_PADS_PATH.read_text(encoding="utf-8"))
        cls.raw_pp = json.loads(RAW_PP_PATH.read_text(encoding="utf-8"))
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
        }

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw_gv, raw_pp, snapshot = (
            curate_pads._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(migration, self.migration)
        self.assertEqual(raw_gv, self.raw_gv)
        self.assertEqual(raw_pp, self.raw_pp)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_pads.LEGACY_BASELINE_SHA256,
                    "works": 17,
                    "lines": 3072,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_pads.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "gv_pad",
                        "path": (
                            "data/kabir/canonical/raw/"
                            "granthavali_pads.json"
                        ),
                        "sha256": curate_pads.RAW_GV_PADS_SHA256,
                    },
                    {
                        "collection": "pad_parishisht",
                        "path": (
                            "data/kabir/canonical/raw/"
                            "pad_parishisht.json"
                        ),
                        "sha256": curate_pads.RAW_PP_SHA256,
                    },
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH),
            curate_pads.LEGACY_BASELINE_SHA256,
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_pads.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_GV_PADS_PATH),
            curate_pads.RAW_GV_PADS_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_PP_PATH),
            curate_pads.RAW_PP_SHA256,
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_pin_mismatches(self):
        for attribute in (
            "MIGRATION_MAP_SHA256",
            "RAW_GV_PADS_SHA256",
            "RAW_PP_SHA256",
        ):
            with self.subTest(attribute=attribute):
                with mock.patch.object(
                    curate_pads, attribute, "0" * 64
                ):
                    with self.assertRaises(curate_pads.CuratedPadError):
                        curate_pads._load_and_verify_sources()

    def test_raw_gv_records_enforce_toc_order_counts_and_suho(self):
        records = curate_pads._raw_gv_records(self.raw_gv)
        self.assertEqual(len(records), 404)
        self.assertEqual(
            [record["composition_id"] for record in records[:2]],
            ["gv_pad_gaudi_1", "gv_pad_gaudi_2"],
        )
        self.assertEqual(records[-1]["composition_id"], "gv_pad_suho_1")
        self.assertEqual(len(records[-1]["lines"]), 23)
        self.assertEqual(
            sum(len(record["notes"]) for record in records), 29
        )
        self.assertEqual(
            sum(len(record["variants"]) for record in records), 4
        )

        def assert_rejected(raw_value):
            with self.assertRaises(curate_pads.CuratedPadError):
                curate_pads._raw_gv_records(raw_value)

        bad = copy.deepcopy(self.raw_gv)
        bad["records"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["records"][0]["raag_index"] = 2
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["records"][0]["order"] = 7
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["raag_order"][0]["key"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["records"][-1]["lines"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["excluded_appendices"][0]["line_count"] = 35
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_gv)
        bad["suho_cross_check"]["matches_page_prefix"] = False
        assert_rejected(bad)

    def test_raw_pp_records_cover_all_221_pads_and_one_note(self):
        by_number = curate_pads._raw_pp_records(self.raw_pp)
        self.assertEqual(sorted(by_number), list(range(1, 222)))
        self.assertEqual(
            by_number[133]["notes"][0]["kind"], "tipani"
        )
        self.assertEqual(
            sum(len(record["notes"]) for record in by_number.values()),
            1,
        )
        self.assertEqual(
            sum(len(record["variants"]) for record in by_number.values()),
            0,
        )

        def assert_rejected(raw_value):
            with self.assertRaises(curate_pads.CuratedPadError):
                curate_pads._raw_pp_records(raw_value)

        bad = copy.deepcopy(self.raw_pp)
        bad["records"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_pp)
        bad["records"][0]["title"] = "wrong"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_pp)
        bad["records"][0]["order"] = 999
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_pp)
        bad["note_count"] = 0
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw_pp)
        bad["frontmatter"][0]["text"] += "\nextra"
        assert_rejected(bad)

    def test_legacy_line_arrays_requires_aligned_nonempty_content(self):
        legacy_work = self.legacy["kabir_pad_6"]
        arrays = curate_pads._legacy_line_arrays(
            legacy_work, uid="kabir_pad_6"
        )
        for field in LINE_CONTENT_FIELDS:
            self.assertEqual(arrays[field], legacy_work[field])

        bad = copy.deepcopy(legacy_work)
        bad["hindi_gloss"].pop()
        with self.assertRaises(curate_pads.CuratedPadError):
            curate_pads._legacy_line_arrays(bad, uid="kabir_pad_6")

    def test_migration_target_rows_account_for_main_notes_variants_appendix(self):
        raw_records = [
            record
            for record in self.raw_gv["records"]
            if record["raag_key"] == "gaudi"
        ]
        legacy_work = self.legacy["kabir_pad_6"]
        migration_work = self.migration_by_uid["kabir_pad_6"]
        target_rows = curate_pads._migration_target_rows(
            migration_work,
            uid="kabir_pad_6",
            legacy_work=legacy_work,
            records=raw_records,
            raw_gv_pads=self.raw_gv,
        )
        self.assertIn("main:gv_pad_gaudi_1:0", target_rows)
        self.assertIn("note:gv_pad_gaudi_4:0:0", target_rows)
        self.assertIn("variant:gv_pad_gaudi_5:0:0", target_rows)
        self.assertIn("variant_note:gv_pad_gaudi_5:0:0", target_rows)
        self.assertIn("editorial_frontmatter:gv_pad:0:2", target_rows)

        def assert_rejected(mutator):
            value = copy.deepcopy(migration_work)
            mutator(value)
            with self.assertRaises(curate_pads.CuratedPadError):
                curate_pads._migration_target_rows(
                    value,
                    uid="kabir_pad_6",
                    legacy_work=legacy_work,
                    records=raw_records,
                    raw_gv_pads=self.raw_gv,
                )

        assert_rejected(
            lambda w: w.__setitem__("legacy_uid", "kabir_pad_1")
        )
        assert_rejected(
            lambda w: w.__setitem__("canonical_work_uid", "kabir_pad_1")
        )
        assert_rejected(
            lambda w: w.__setitem__("work_mapping_status", "superseded")
        )
        assert_rejected(
            lambda w: w.__setitem__("lines", w["lines"][1:])
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__("index", 1)
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "disposition", "structural_marker"
            )
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "targets", ["main:gv_pad_gaudi_1:99"]
            )
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "target_kinds", ["note"]
            )
        )

    def test_gv_frontmatter_uses_only_mapped_legacy_line_gloss(self):
        raw_records = [
            record
            for record in self.raw_gv["records"]
            if record["raag_key"] == "gaudi"
        ]
        target_rows = curate_pads._migration_target_rows(
            self.migration_by_uid["kabir_pad_6"],
            uid="kabir_pad_6",
            legacy_work=self.legacy["kabir_pad_6"],
            records=raw_records,
            raw_gv_pads=self.raw_gv,
        )
        entries = curate_pads._build_gv_frontmatter_entries(
            self.raw_gv,
            raag_key="gaudi",
            target_rows=target_rows,
            legacy_work=self.legacy["kabir_pad_6"],
            uid="kabir_pad_6",
        )
        self.assertEqual(len(entries), 1)
        entry = entries[0]
        self.assertEqual(
            entry["text"].split("\n"),
            self.raw_gv["frontmatter"][0]["text"].split("\n"),
        )
        self.assertEqual(len(entry["line_glosses"]), 1)
        gloss = entry["line_glosses"][0]
        self.assertEqual(gloss["line_index"], 2)
        self.assertEqual(gloss["text"], entry["text"].split("\n")[2])
        self.assertEqual(
            gloss["hindi_gloss"],
            self.legacy["kabir_pad_6"]["hindi_gloss"][2],
        )
        self.assertEqual(
            gloss["english_gloss"],
            self.legacy["kabir_pad_6"]["english_gloss"][2],
        )
        self.assertEqual(
            gloss["hindi_line_translation"],
            self.legacy["kabir_pad_6"]["hindi_line_translations"][2],
        )
        self.assertEqual(
            gloss["english_line_translation"],
            self.legacy["kabir_pad_6"]["english_line_translations"][2],
        )
        self.assertEqual(
            curate_pads._build_gv_frontmatter_entries(
                self.raw_gv,
                raag_key="ramkali",
                target_rows={},
                legacy_work=self.legacy["kabir_pad_13"],
                uid="kabir_pad_13",
            ),
            [],
        )

    def test_gv_work_metadata_preserves_legacy_fields_and_mirrors(self):
        metadata = curate_pads._gv_work_metadata(
            self.legacy["kabir_pad_6"], uid="kabir_pad_6", expected_id=6
        )
        for field in GV_WORK_METADATA_FIELDS:
            self.assertEqual(
                metadata[field], self.legacy["kabir_pad_6"][field]
            )
        self.assertNotIn("translation_hindi", metadata)
        self.assertNotIn("translation_english", metadata)
        bad = copy.deepcopy(self.legacy["kabir_pad_6"])
        bad["translation_hindi"] = "different"
        with self.assertRaises(curate_pads.CuratedPadError):
            curate_pads._gv_work_metadata(
                bad, uid="kabir_pad_6", expected_id=6
            )

    def test_authored_pp_entry_validation_rejects_bad_content(self):
        valid = {
            "hindi_gloss": ["ईश्वर-नाम 1"],
            "english_gloss": ["divine name 1"],
            "hindi_line_translations": ["पद 1"],
            "english_line_translations": ["Hymn 1"],
            "commentary": "A note on the hymn.",
            "theme": "विरह",
            "theme_en": "Separation",
        }
        self.assertIs(
            curate_pads._validate_authored_pp_entry(
                "pad_parishisht_3", valid, line_count=1
            ),
            valid,
        )

        def assert_rejected(mutator):
            value = copy.deepcopy(valid)
            mutator(value)
            with self.assertRaises(curate_pads.CuratedPadError):
                curate_pads._validate_authored_pp_entry(
                    "pad_parishisht_3", value, line_count=1
                )

        assert_rejected(lambda e: e.pop("commentary"))
        assert_rejected(lambda e: e.__setitem__("extra", "x"))
        assert_rejected(lambda e: e["hindi_gloss"].append("extra"))
        assert_rejected(lambda e: e.__setitem__("hindi_gloss", ["   "]))
        assert_rejected(
            lambda e: e.__setitem__("english_gloss", ["कबीर (Kabir)"])
        )
        assert_rejected(
            lambda e: e.__setitem__("english_gloss", ["12345"])
        )
        assert_rejected(
            lambda e: e.__setitem__("english_gloss", ["term: gloss"])
        )
        assert_rejected(
            lambda e: e.__setitem__("hindi_gloss", ["पद (पद)"])
        )
        assert_rejected(lambda e: e.__setitem__("theme_en", "विरह"))
        assert_rejected(lambda e: e.__setitem__("commentary", " "))

    def test_pp_work_metadata_validation_rejects_bad_values(self):
        by_number = curate_pads._raw_pp_records(self.raw_pp)
        valid = curate_pads.PP_UNIQUE_WORK_METADATA
        with mock.patch.object(
            curate_pads, "PP_UNIQUE_WORK_METADATA", valid
        ):
            work = curate_pads._build_pp_work(by_number, self.raw_pp)
        self.assertEqual(work["content_origin"], "new_authored")
        for field, value in (
            ("theme", " "),
            ("theme", "उसका भाव"),
            ("theme_en", "विरह"),
            ("commentary", "उसका भाव"),
            ("tags", []),
        ):
            metadata = copy.deepcopy(valid)
            metadata[field] = value
            with self.subTest(field=field, value=value):
                with mock.patch.object(
                    curate_pads, "PP_UNIQUE_WORK_METADATA", metadata
                ):
                    with self.assertRaises(curate_pads.CuratedPadError):
                        curate_pads._build_pp_work(by_number, self.raw_pp)


class CuratedPadArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = curate_pads.build_curated_pads()
        cls.disk_doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw_gv = json.loads(RAW_GV_PADS_PATH.read_text(encoding="utf-8"))
        cls.raw_pp = json.loads(RAW_PP_PATH.read_text(encoding="utf-8"))
        cls.works = {work["uid"]: work for work in cls.doc["works"]}
        cls.work_by_order = {
            work["canonical_order"]: work for work in cls.doc["works"]
        }
        cls.raw_gv_by_id = {
            record["composition_id"]: record
            for record in cls.raw_gv["records"]
        }
        cls.raw_pp_by_number = {
            record["pad_number"]: record
            for record in cls.raw_pp["records"]
        }
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
        }

    def comp_by_id(self, cid, document=None):
        document = document or self.doc
        for work in document["works"]:
            for composition in work.get("compositions", []):
                if composition["composition_id"] == cid:
                    return composition
        raise AssertionError(f"unknown composition {cid}")

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 18,
                "compositions": 453,
                "main_lines": 3246,
                "gv_raag_works": 17,
                "parishisht_unique_works": 1,
                "gv_compositions": 404,
                "parishisht_unique_compositions": 49,
                "gv_main_lines": 2907,
                "parishisht_unique_main_lines": 339,
                "migrated_legacy_works": 17,
                "authored_new_works": 1,
                "pending_authored_works": 0,
                "authored_pp_compositions": 49,
                "pending_pp_compositions": 0,
                "content_complete_compositions": 453,
                "pending_content_compositions": 0,
                "editorial_frontmatter_entries": 2,
                "notes": 30,
                "variants": 4,
                "hindi_gloss_lines": 3246,
                "english_gloss_lines": 3246,
                "hindi_line_translation_lines": 3246,
                "english_line_translation_lines": 3246,
            },
        )
        self.assertEqual(self.disk_doc, self.doc)

    def test_work_inventory_order_provenance_and_toc_order(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 18)
        expected_gv_uids = [
            schema.LEGACY_GV_PAD_WORK_UIDS[target["key"]]
            for target in schema.GV_PAD_RAAG_TARGETS
        ]
        self.assertEqual(
            [work["uid"] for work in works[:17]], expected_gv_uids
        )
        self.assertEqual(works[17]["uid"], "kabir_pad_18")
        self.assertEqual(
            [work["canonical_order"] for work in works],
            list(range(1, 19)),
        )
        migrated = 0
        total_gv_compositions = 0
        total_gv_lines = 0
        for index, work in enumerate(works[:17], start=1):
            target = schema.GV_PAD_RAAG_TARGETS[index - 1]
            uid = work["uid"]
            self.assertEqual(work["genre"], "pad")
            self.assertEqual(work["scope"], "canonical_core")
            self.assertEqual(work["content_origin"], "legacy_migrated")
            self.assertEqual(len(work["compositions"]), target["main_count"])
            self.assertEqual(
                [comp["order"] for comp in work["compositions"]],
                list(
                    range(
                        work["compositions"][0]["order"],
                        work["compositions"][-1]["order"] + 1,
                    )
                ),
            )
            self.assertEqual(
                [comp["raag_key"] for comp in work["compositions"]],
                [target["key"]] * target["main_count"],
            )
            self.assertEqual(
                [comp["pad_number"] for comp in work["compositions"]],
                curate_pads._serial_pad_numbers(target),
            )
            self.assertEqual(
                work["sources"],
                curate_pads._aggregate_sources(work["compositions"]),
            )
            flattened = [
                line
                for composition in work["compositions"]
                for line in composition["lines"]
            ]
            self.assertEqual(work["lines"], flattened)
            self.assertNotIn("attribution", work)
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            if uid == "kabir_pad_6":
                self.assertIn("editorial_frontmatter", work)
            else:
                self.assertNotIn("editorial_frontmatter", work)
            total_gv_compositions += len(work["compositions"])
            total_gv_lines += len(work["lines"])
            migrated += 1
        self.assertEqual(total_gv_compositions, 404)
        self.assertEqual(total_gv_lines, 2907)
        self.assertEqual(migrated, 17)
        pp_work = works[17]
        self.assertEqual(pp_work["scope"], "parishisht_unique")
        self.assertEqual(pp_work["content_origin"], "new_authored")
        self.assertEqual(
            pp_work["title"], schema.READER_UNIQUE_PP_WORK_TITLE_HI
        )
        self.assertEqual(pp_work["first_line"], pp_work["compositions"][0]["lines"][0])
        self.assertEqual(len(pp_work["compositions"]), 49)
        self.assertEqual(len(pp_work["lines"]), 339)
        for field in ("theme", "theme_en", "commentary", "tags"):
            self.assertEqual(
                pp_work[field],
                curate_pads.PP_UNIQUE_WORK_METADATA[field],
            )
        self.assertTrue(pp_work["theme"].strip())
        self.assertTrue(pp_work["theme_en"].strip())
        self.assertTrue(pp_work["commentary"].strip())
        self.assertTrue(pp_work["tags"])

    def test_gv_compositions_preserve_raw_verse_and_migrated_content(self):
        gv_works = [
            work
            for work in self.doc["works"]
            if work["scope"] == "canonical_core"
        ]
        seen_lines = 0
        for work in gv_works:
            uid = work["uid"]
            legacy_work = self.legacy[uid]
            migration_work = self.migration_by_uid[uid]
            migration_by_target = {}
            for entry in migration_work["lines"]:
                for target, kind in zip(
                    entry.get("targets", []),
                    entry.get("target_kinds", []),
                ):
                    if kind == "main":
                        migration_by_target[target] = entry
            for field in GV_WORK_METADATA_FIELDS:
                self.assertEqual(
                    work[field], legacy_work[field], (uid, field)
                )
            for field in (
                "hindi_translation",
                "english_translation",
            ):
                self.assertEqual(work[field], legacy_work[field], (uid, field))
            for slug in ("hindi", "english"):
                self.assertEqual(
                    legacy_work[f"{slug}_translation"],
                    legacy_work[f"translation_{slug}"],
                    (uid, slug),
                )
            self.assertEqual(len(work["compositions"]), len(
                [
                    record
                    for record in self.raw_gv["records"]
                    if record["raag_key"] == next(
                        target["key"]
                        for target in schema.GV_PAD_RAAG_TARGETS
                        if schema.LEGACY_GV_PAD_WORK_UIDS[target["key"]]
                        == uid
                    )
                ]
            ))
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                raw_record = self.raw_gv_by_id[cid]
                self.assertEqual(composition["order"], raw_record["order"])
                self.assertEqual(composition["title"], raw_record["title"])
                self.assertEqual(
                    composition["raag_key"], raw_record["raag_key"]
                )
                self.assertEqual(
                    composition["pad_number"], raw_record["pad_number"]
                )
                self.assertEqual(
                    composition["source_ref"], raw_record["source_ref"]
                )
                self.assertEqual(
                    composition["sources"], raw_record["sources"]
                )
                self.assertEqual(composition["lines"], raw_record["lines"])
                self.assertEqual(
                    composition.get("notes", []),
                    raw_record.get("notes", []),
                )
                self.assertEqual(
                    composition.get("variants", []),
                    raw_record.get("variants", []),
                )
                for field in LINE_CONTENT_FIELDS:
                    self.assertEqual(
                        len(composition[field]),
                        len(raw_record["lines"]),
                        (cid, field),
                    )
                for raw_index in range(len(raw_record["lines"])):
                    entry = migration_by_target[
                        f"main:{cid}:{raw_index}"
                    ]
                    self.assertEqual(entry["content"], "present")
                    self.assertEqual(entry["content_use"], "retained_active")
                    legacy_index = entry["index"]
                    for field in LINE_CONTENT_FIELDS:
                        self.assertEqual(
                            composition[field][raw_index],
                            legacy_work[field][legacy_index],
                            (cid, raw_index, field),
                        )
                seen_lines += len(composition["lines"])
        self.assertEqual(seen_lines, 2907)

    def test_notes_variants_and_frontmatter_stay_out_of_verse_coverage(self):
        note_total = 0
        variant_total = 0
        variant_fields = set()
        frontmatter_total = 0
        frontmatter_glosses = []
        for work in self.doc["works"]:
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            frontmatter = work.get("editorial_frontmatter", [])
            frontmatter_total += len(frontmatter)
            for entry in frontmatter:
                frontmatter_glosses.extend(
                    (work["uid"], gloss)
                    for gloss in entry.get("line_glosses", [])
                )
            for composition in work["compositions"]:
                notes = composition.get("notes", [])
                variants = composition.get("variants", [])
                note_total += len(notes)
                variant_total += len(variants)
                if notes:
                    self.assertIn("notes", composition)
                else:
                    self.assertNotIn("notes", composition)
                if variants:
                    self.assertIn("variants", composition)
                else:
                    self.assertNotIn("variants", composition)
                for variant in variants:
                    variant_fields.add(tuple(sorted(variant)))
        self.assertEqual(frontmatter_total, 2)
        self.assertEqual(note_total, 30)
        self.assertEqual(variant_total, 4)
        self.assertEqual(
            frontmatter_glosses,
            [
                (
                    "kabir_pad_6",
                    {
                        "line_index": 2,
                        "text": (
                            "'ख' - संवत् 1881 में लिखी गयी प्रति)"
                        ),
                        "hindi_gloss": self.legacy["kabir_pad_6"][
                            "hindi_gloss"
                        ][2],
                        "english_gloss": self.legacy["kabir_pad_6"][
                            "english_gloss"
                        ][2],
                        "hindi_line_translation": self.legacy[
                            "kabir_pad_6"
                        ]["hindi_line_translations"][2],
                        "english_line_translation": self.legacy[
                            "kabir_pad_6"
                        ]["english_line_translations"][2],
                    },
                )
            ],
        )
        self.assertEqual(
            variant_fields,
            {
                (
                    "end_marker",
                    "kind",
                    "note",
                    "note_ref",
                    "pad_number",
                    "related_to",
                    "source_ref",
                    "text",
                )
            },
        )
        self.assertEqual(
            self.comp_by_id("pad_parishisht_133")["notes"],
            self.raw_pp_by_number[133]["notes"],
        )
        self.assertEqual(
            len(self.comp_by_id("pad_parishisht_133")["notes"][0]["text"].split("\n")),
            4,
        )
        appendix_lines = set(
            self.raw_gv["excluded_appendices"][0]["lines"]
        )
        all_verse_lines = {
            line
            for work in self.doc["works"]
            for line in work["lines"]
        }
        self.assertFalse(appendix_lines & all_verse_lines)
        all_note_lines = {
            line
            for work in self.doc["works"]
            for composition in work["compositions"]
            for note in composition.get("notes", [])
            for line in note["text"].split("\n")
        }
        self.assertFalse(all_note_lines & all_verse_lines)

    def test_pp_unique_compositions_are_raw_ready_and_fully_authored(self):
        work = self.works["kabir_pad_18"]
        self.assertEqual(work["content_origin"], "new_authored")
        for field in ("theme", "theme_en", "commentary", "tags"):
            self.assertIn(field, work)
        compositions = work["compositions"]
        self.assertEqual(
            [composition["pad_number"] for composition in compositions],
            list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        )
        self.assertEqual(
            [composition["composition_id"] for composition in compositions],
            [
                f"pad_parishisht_{number}"
                for number in schema.READER_UNIQUE_PP_PAD_NUMBERS
            ],
        )
        authored_ids = tuple(curate_pads.AUTHORED_PP_UNIQUE)
        self.assertEqual(authored_ids, PP_AUTHORED_IDS)
        self.assertEqual(
            curate_pads.EXPECTED_AUTHORED_PP_COMPOSITION_COUNT,
            len(PP_AUTHORED_IDS),
        )
        self.assertEqual(curate_pads.EXPECTED_AUTHORED_PP_LINE_COUNT, 339)
        self.assertEqual(
            curate_pads.EXPECTED_AUTHORED_PP_WORK_COUNT, 1
        )
        line_total = 0
        authored_line_total = 0
        for composition in compositions:
            pad_number = composition["pad_number"]
            raw_record = self.raw_pp_by_number[pad_number]
            cid = composition["composition_id"]
            self.assertEqual(composition["order"], raw_record["order"])
            self.assertEqual(composition["title"], raw_record["title"])
            self.assertEqual(
                composition["source_ref"], raw_record["source_ref"]
            )
            self.assertEqual(composition["sources"], raw_record["sources"])
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertEqual(
                composition.get("notes", []),
                raw_record.get("notes", []),
            )
            self.assertIn(cid, curate_pads.AUTHORED_PP_UNIQUE)
            entry = curate_pads.AUTHORED_PP_UNIQUE[cid]
            curate_pads._validate_authored_pp_entry(
                cid, entry, line_count=len(raw_record["lines"])
            )
            for field in LINE_CONTENT_FIELDS:
                self.assertEqual(
                    composition[field], entry[field], (cid, field)
                )
                self.assertEqual(
                    len(composition[field]),
                    len(raw_record["lines"]),
                    (cid, field),
                )
            for field in ("commentary", "theme", "theme_en"):
                self.assertEqual(
                    composition[field], entry[field], (cid, field)
                )
                self.assertTrue(composition[field].strip())
            authored_line_total += len(raw_record["lines"])
            line_total += len(composition["lines"])
        self.assertEqual(line_total, 339)
        self.assertEqual(authored_line_total, 339)
        self.assertEqual(
            len([c for c in compositions if c.get("notes")]), 1
        )
        self.assertEqual(
            [c["composition_id"] for c in compositions if c.get("notes")],
            list(schema.READER_UNIQUE_PP_NOTE_COMPOSITION_IDS),
        )
        self.assertEqual(
            work["editorial_frontmatter"],
            [
                {
                    "frontmatter_index": 0,
                    "kind": "editorial",
                    "text": self.raw_pp["frontmatter"][0]["text"],
                    "source_ref": self.raw_pp["frontmatter"][0]["source_ref"],
                }
            ],
        )
        self.assertEqual(
            work["sources"],
            curate_pads._aggregate_sources(compositions),
        )

    def test_suho_has_complete_23_lines_without_appendix(self):
        work = self.works["kabir_pad_16"]
        raw_record = self.raw_gv_by_id["gv_pad_suho_1"]
        appendix = self.raw_gv["excluded_appendices"][0]
        self.assertEqual(len(work["compositions"]), 1)
        composition = work["compositions"][0]
        self.assertEqual(len(composition["lines"]), 23)
        self.assertEqual(composition["lines"], raw_record["lines"])
        self.assertEqual(work["lines"], raw_record["lines"])
        self.assertEqual(len(composition["hindi_gloss"]), 23)
        self.assertEqual(
            len(composition["english_line_translations"]), 23
        )
        self.assertEqual(
            self.legacy["kabir_pad_16"]["lines"][2:25],
            raw_record["lines"],
        )
        self.assertTrue(
            all(line not in composition["lines"] for line in appendix["lines"])
        )
        self.assertEqual(len(appendix["lines"]), 36)
        self.assertEqual(len(appendix["lines"]) + 25 + 1 + 1, 63)

    def test_all_line_content_passes_quality_gates(self):
        totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for work in self.doc["works"]:
            for composition in work["compositions"]:
                uid = composition["composition_id"]
                for field in LINE_CONTENT_FIELDS:
                    if field not in composition:
                        continue
                    values = composition[field]
                    self.assertEqual(
                        len(values), len(composition["lines"]), (uid, field)
                    )
                    totals[field] += len(values)
                    for index, text in enumerate(values):
                        lang = "hi" if field.startswith("hindi") else "en"
                        placeholder = (
                            AUDIT.GLOSS_PLACEHOLDER_EN
                            if lang == "en"
                            else AUDIT.GLOSS_PLACEHOLDER_HI
                        )
                        self.assertIsInstance(text, str)
                        self.assertTrue(text.strip(), (uid, index, field))
                        self.assertEqual(
                            placeholder.findall(text),
                            [],
                            (uid, index, field),
                        )
                        if lang == "en":
                            self.assertIsNone(
                                AUDIT.DEVANAGARI_RE.search(text),
                                (uid, index, field),
                            )
                            self.assertIsNotNone(
                                AUDIT.LATIN_RE.search(text),
                                (uid, index, field),
                            )
                        if field in ("hindi_gloss", "english_gloss"):
                            self.assertFalse(
                                AUDIT.has_circular_definition(
                                    text, lang, placeholder
                                ),
                                (uid, index, field),
                            )
        self.assertEqual(
            totals, {field: 3246 for field in LINE_CONTENT_FIELDS}
        )

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_pads.serialize_curated_pads(self.doc)
        second_doc = curate_pads.build_curated_pads()
        second = curate_pads.serialize_curated_pads(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_pads.CuratedPadError):
                curate_pads.validate_curated_pads(document)

        def work(document, order):
            return document["works"][order - 1]

        def comp(document, order, index=0):
            return work(document, order)["compositions"][index]

        def find_comp(document, cid):
            for candidate_work in document["works"]:
                for composition in candidate_work["compositions"]:
                    if composition["composition_id"] == cid:
                        return composition
            raise AssertionError(cid)

        def change_line(cid, index, field, value):
            def mutator(document):
                find_comp(document, cid)[field][index] = value

            return mutator

        cases = {
            "top_extra_key": lambda d: d.__setitem__("extra", 1),
            "schema_version": lambda d: d.__setitem__("schema_version", "9"),
            "generator": lambda d: d.__setitem__("generator", "other"),
            "genre": lambda d: d.__setitem__("genre", "salok"),
            "snapshot_extra": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_legacy_works": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("works", 16),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("lines", 3071),
            "snapshot_migration_hash": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_raw_missing": lambda d: d["source_snapshot"][
                "raw"
            ].pop(),
            "snapshot_raw_hash": lambda d: d["source_snapshot"]["raw"][0].__setitem__(
                "sha256", "0" * 64
            ),
            "works_not_list": lambda d: d.__setitem__("works", {}),
            "works_count": lambda d: d["works"].pop(),
            "works_order_swap": lambda d: d["works"].__setitem__(
                slice(0, 2), d["works"][1::-1]
            ),
            "uid_mismatch": lambda d: work(d, 1).__setitem__(
                "uid", "kabir_pad_99"
            ),
            "canonical_order_mismatch": lambda d: work(d, 1).__setitem__(
                "canonical_order", 99
            ),
            "genre_mismatch": lambda d: work(d, 1).__setitem__(
                "genre", "salok"
            ),
            "scope_mismatch": lambda d: work(d, 1).__setitem__(
                "scope", "supplemental_popular"
            ),
            "origin_mismatch": lambda d: work(d, 1).__setitem__(
                "content_origin", "new_authored"
            ),
            "work_extra_key": lambda d: work(d, 1).__setitem__("extra", 1),
            "work_missing_key": lambda d: work(d, 1).pop("theme_en"),
            "title_changed": lambda d: work(d, 1).__setitem__(
                "title", "changed"
            ),
            "theme_empty": lambda d: work(d, 1).__setitem__("theme", " "),
            "tags_empty": lambda d: work(d, 1).__setitem__("tags", []),
            "translation_changed": lambda d: work(d, 1).__setitem__(
                "hindi_translation", "changed"
            ),
            "line_content_on_work": lambda d: work(d, 1).__setitem__(
                "hindi_gloss", list(comp(d, 1)["hindi_gloss"])
            ),
            "work_notes_added": lambda d: work(d, 1).__setitem__(
                "notes", []
            ),
            "composition_missing": lambda d: work(d, 1).__setitem__(
                "compositions", []
            ),
            "composition_extra_key": lambda d: comp(d, 1).__setitem__(
                "extra", 1
            ),
            "composition_missing_key": lambda d: comp(d, 1).pop(
                "raag_key"
            ),
            "composition_id": lambda d: comp(d, 1).__setitem__(
                "composition_id", "gv_pad_gaudi_999"
            ),
            "composition_order": lambda d: comp(d, 1).__setitem__(
                "order", 2
            ),
            "composition_pad_number": lambda d: comp(d, 1).__setitem__(
                "pad_number", 99
            ),
            "composition_source_ref": lambda d: comp(d, 1).__setitem__(
                "source_ref", "other.html#1"
            ),
            "composition_sources": lambda d: comp(d, 1).__setitem__(
                "sources", []
            ),
            "composition_lines_changed": lambda d: comp(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "work_lines_changed": lambda d: work(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "work_sources_changed": lambda d: work(d, 1).__setitem__(
                "sources", []
            ),
            "hindi_gloss_length": lambda d: comp(d, 1)[
                "hindi_gloss"
            ].pop(),
            "english_gloss_length": lambda d: comp(d, 1)[
                "english_gloss"
            ].pop(),
            "hindi_translation_length": lambda d: comp(d, 1)[
                "hindi_line_translations"
            ].pop(),
            "english_translation_length": lambda d: comp(d, 1)[
                "english_line_translations"
            ].pop(),
            "hindi_gloss_blank": change_line(
                "gv_pad_gaudi_1", 0, "hindi_gloss", "   "
            ),
            "english_gloss_blank": change_line(
                "gv_pad_gaudi_1", 0, "english_gloss", " "
            ),
            "english_gloss_devanagari": change_line(
                "gv_pad_gaudi_1", 0, "english_gloss", "कबीर (Kabir)"
            ),
            "english_translation_devanagari": change_line(
                "gv_pad_gaudi_1",
                0,
                "english_line_translations",
                "कबीर",
            ),
            "english_no_latin": change_line(
                "gv_pad_gaudi_1", 0, "english_gloss", "12345 !!!"
            ),
            "hindi_placeholder": change_line(
                "gv_pad_gaudi_1", 0, "hindi_gloss", "संदर्भ-अर्थ"
            ),
            "english_placeholder": change_line(
                "gv_pad_gaudi_1", 0, "english_gloss", "term: placeholder"
            ),
            "hindi_circular": change_line(
                "gv_pad_gaudi_1", 0, "hindi_gloss", "संत (संत)"
            ),
            "english_circular": change_line(
                "gv_pad_gaudi_1", 0, "english_gloss", "saint (saint)"
            ),
            "gloss_changed": change_line(
                "gv_pad_gaudi_1", 0, "hindi_gloss", "changed gloss"
            ),
            "translation_changed_line": change_line(
                "gv_pad_gaudi_1",
                0,
                "english_line_translations",
                "changed translation",
            ),
            "note_removed": lambda d: find_comp(
                d, "gv_pad_gaudi_4"
            ).pop("notes"),
            "note_changed": lambda d: find_comp(d, "gv_pad_gaudi_4")[
                "notes"
            ][0].__setitem__("text", "changed note"),
            "note_kind_changed": lambda d: find_comp(
                d, "gv_pad_gaudi_4"
            )["notes"][0].__setitem__("kind", "note"),
            "variant_removed": lambda d: find_comp(
                d, "gv_pad_gaudi_5"
            ).pop("variants"),
            "variant_changed": lambda d: find_comp(d, "gv_pad_gaudi_5")[
                "variants"
            ][0].__setitem__("text", "changed variant"),
            "variant_extra_removed": lambda d: find_comp(
                d, "gv_pad_gaudi_5"
            )["variants"][0].pop("note_ref"),
            "variant_added": lambda d: comp(d, 2).__setitem__(
                "variants", copy.deepcopy(
                    find_comp(d, "gv_pad_gaudi_5")["variants"]
                )
            ),
            "frontmatter_removed_gaudi": lambda d: work(d, 1).pop(
                "editorial_frontmatter"
            ),
            "frontmatter_removed_pp": lambda d: work(d, 18).pop(
                "editorial_frontmatter"
            ),
            "frontmatter_text_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("text", "changed"),
            "frontmatter_gloss_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0]["line_glosses"][0].__setitem__(
                "english_gloss", "changed gloss"
            ),
            "frontmatter_gloss_removed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].pop("line_glosses"),
            "frontmatter_gloss_blank": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0]["line_glosses"][0].__setitem__("hindi_gloss", " "),
            "pp_work_theme_changed": lambda d: work(d, 18).__setitem__(
                "theme", "changed theme"
            ),
            "pp_work_theme_missing": lambda d: work(d, 18).pop("theme"),
            "pp_work_theme_en_changed": lambda d: work(d, 18).__setitem__(
                "theme_en", "changed theme"
            ),
            "pp_work_commentary_changed": lambda d: work(d, 18).__setitem__(
                "commentary", "changed commentary"
            ),
            "pp_work_tags_empty": lambda d: work(d, 18).__setitem__(
                "tags", []
            ),
            "pp_work_origin_pending": lambda d: work(d, 18).__setitem__(
                "content_origin", "pending_authoring"
            ),
            "pp_line_changed": lambda d: comp(d, 18, 0).__setitem__(
                "lines", ["changed"]
            ),
            "pp_content_missing_field": lambda d: find_comp(
                d, "pad_parishisht_166"
            ).pop("hindi_gloss"),
            "pp_content_commentary_missing": lambda d: find_comp(
                d, "pad_parishisht_166"
            ).pop("commentary"),
            "pp_authored_gloss_changed": change_line(
                "pad_parishisht_3", 0, "hindi_gloss", "changed gloss"
            ),
            "pp_authored_translation_changed": change_line(
                "pad_parishisht_6",
                0,
                "english_line_translations",
                "changed translation",
            ),
            "pp_authored_commentary_changed": lambda d: find_comp(
                d, "pad_parishisht_7"
            ).__setitem__("commentary", "changed commentary"),
            "pp_authored_theme_changed": lambda d: find_comp(
                d, "pad_parishisht_10"
            ).__setitem__("theme", "changed theme"),
            "pp_authored_theme_en_changed": lambda d: find_comp(
                d, "pad_parishisht_13"
            ).__setitem__("theme_en", "changed theme"),
            "pp_authored_content_missing_field": lambda d: find_comp(
                d, "pad_parishisht_20"
            ).pop("english_gloss"),
            "pp_authored_hindi_blank": change_line(
                "pad_parishisht_25", 0, "hindi_gloss", " "
            ),
            "pp_authored_english_devanagari": change_line(
                "pad_parishisht_30", 0, "english_gloss", "कबीर"
            ),
            "pp_note_removed": lambda d: find_comp(
                d, "pad_parishisht_133"
            ).pop("notes"),
            "pp_note_changed": lambda d: find_comp(
                d, "pad_parishisht_133"
            )["notes"][0].__setitem__("text", "changed note"),
            "pp_variant_added": lambda d: comp(d, 18, 0).__setitem__(
                "variants", copy.deepcopy(
                    find_comp(d, "gv_pad_gaudi_5")["variants"]
                )
            ),
            "summary_works": lambda d: d["summary"].__setitem__(
                "works", 17
            ),
            "summary_compositions": lambda d: d["summary"].__setitem__(
                "compositions", 404
            ),
            "summary_lines": lambda d: d["summary"].__setitem__(
                "main_lines", 2907
            ),
            "summary_notes": lambda d: d["summary"].__setitem__("notes", 29),
            "summary_variants": lambda d: d["summary"].__setitem__(
                "variants", 3
            ),
            "summary_pending": lambda d: d["summary"].__setitem__(
                "pending_content_compositions", 50
            ),
            "summary_frontmatter": lambda d: d["summary"].__setitem__(
                "editorial_frontmatter_entries", 1
            ),
            "summary_extra": lambda d: d["summary"].__setitem__("extra", 1),
            "summary_missing": lambda d: d["summary"].pop(
                "english_line_translation_lines"
            ),
            "summary_reordered": lambda d: d.__setitem__(
                "summary",
                dict(reversed(list(d["summary"].items()))),
            ),
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)


class CuratedPadCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_pads.main(["--check"]), 0)
        self.assertIn("Curated pads: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_pads.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "pads.json"
            with mock.patch.object(
                curate_pads, "OUTPUT_PATH", output_path
            ):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_pads.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_pads.main([]), 0)
                self.assertIn("Curated pads: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_pads.serialize_curated_pads(
                        curate_pads.build_curated_pads()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_pads.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_pads.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/curate_pads.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_pads",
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
            self.assertIn("Curated pads: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
