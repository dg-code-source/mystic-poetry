# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.5 curated Sakhi content."""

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
from scripts.kabir.canonical import curate_sakhis, schema  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
RAW_SAKHIS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_sakhis.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "sakhis.json"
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
    "content/kabir/Sant_Kabir_Shabad_Trilingual.md": (
        "246225adab0b5725230cd53ef7180da9139b6c29952130e1f23b8c2eab7348e4"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        "db9901296c6ed637f252a3baa44814107cd2c439a9c795aeace88fd5e3301756"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        "b40d6039c928c370776096ad6aefabe961879f324a985072db958270a7c9d7d5"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        "39735e36609f779c6cd96910c5481e72df8b61e0354f3b2e6c22cc743040c348"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        "97b5d1506e399275cc5545ef170f03725d2ca39fcf67e4ac245dcc34017b1d2b"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        "03a68dddd3f64b95fd5028ddabba9a73317c59a75b72eecd6ce2d06e0081a265"
    ),
}

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
PRESERVED_METADATA_FIELDS = (
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "commentary",
    "tags",
)
AUTHORED_TARGETS = {
    "main:gv_sakhi_chitavani_30:0",
    "main:gv_sakhi_chitavani_30:1",
    "main:gv_sakhi_besaas_1:0",
    "main:gv_sakhi_besaas_1:1",
    "main:gv_sakhi_besaas_1:2",
    "main:gv_sakhi_besaas_1:3",
    "main:gv_sakhi_gurshish_hera_12:0",
}
FRONTMATTER_WORK_UID = "kabir_sakhi_16"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CuratedSakhiSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw = json.loads(RAW_SAKHIS_PATH.read_text(encoding="utf-8"))
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
        }
        cls.raw_by_ang = {}
        for record in cls.raw["records"]:
            cls.raw_by_ang.setdefault(record["ang_key"], []).append(record)

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw, snapshot = (
            curate_sakhis._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(migration, self.migration)
        self.assertEqual(raw, self.raw)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_sakhis.LEGACY_BASELINE_SHA256,
                    "works": 59,
                    "lines": 2806,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_sakhis.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "gv_sakhi",
                        "path": (
                            "data/kabir/canonical/raw/"
                            "granthavali_sakhis.json"
                        ),
                        "sha256": curate_sakhis.RAW_SAKHIS_SHA256,
                    }
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH), curate_sakhis.LEGACY_BASELINE_SHA256
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_sakhis.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_SAKHIS_PATH),
            curate_sakhis.RAW_SAKHIS_SHA256,
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_migration_and_raw_pin_mismatch(self):
        for attribute in ("MIGRATION_MAP_SHA256", "RAW_SAKHIS_SHA256"):
            with self.subTest(attribute=attribute):
                with mock.patch.object(curate_sakhis, attribute, "0" * 64):
                    with self.assertRaises(curate_sakhis.CuratedSakhiError):
                        curate_sakhis._load_and_verify_sources()

    def test_raw_sakhi_records_enforce_toc_order_counts_and_shapes(self):
        records = curate_sakhis._raw_sakhi_records(self.raw)
        self.assertEqual(len(records), 807)
        self.assertEqual(records[0]["composition_id"], "gv_sakhi_gurudev_1")
        self.assertEqual(records[-1]["ang_key"], "abihad")
        self.assertEqual(
            sum(len(record["lines"]) for record in records), 1618
        )
        self.assertEqual(
            sum(len(record["notes"]) for record in records), 177
        )
        self.assertEqual(
            sum(len(record["variants"]) for record in records), 137
        )
        besaas_1 = next(
            record
            for record in records
            if record["composition_id"] == "gv_sakhi_besaas_1"
        )
        self.assertEqual(len(besaas_1["lines"]), 6)
        self.assertEqual(
            sum(1 for record in records if len(record["lines"]) != 2), 1
        )

        def assert_rejected(raw_value):
            with self.assertRaises(curate_sakhis.CuratedSakhiError):
                curate_sakhis._raw_sakhi_records(raw_value)

        bad = copy.deepcopy(self.raw)
        bad["records"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["collection"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["main_line_count"] = 1617
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["ang_order"][0]["key"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["order"] = 9
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["ang_index"] = 2
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["sakhi_number"] = 2
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["composition_id"] = "gv_sakhi_gurudev_99"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["title"] = "wrong"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["source_ref"] = "other.html#1"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        next(
            record
            for record in bad["records"]
            if record["composition_id"] == "gv_sakhi_besaas_1"
        )["lines"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["sources"] = []
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        note_record = next(
            record for record in bad["records"] if record["notes"]
        )
        note_record["notes"][0]["text"] = " "
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        variant_record = next(
            record for record in bad["records"] if record["variants"]
        )
        variant_record["variants"][0]["related_to"] = "gv_sakhi_besaas_1"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"][0]["kind"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"][0]["text"] += "\nextra"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"][0]["source_ref"] = "other#frontmatter"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"].append(copy.deepcopy(bad["frontmatter"][0]))
        assert_rejected(bad)

    def test_work_metadata_preserves_legacy_fields_and_mirrors(self):
        legacy_work = self.legacy["kabir_sakhi_16"]
        metadata = curate_sakhis._work_metadata(
            legacy_work, uid="kabir_sakhi_16", expected_id=16
        )
        for field in PRESERVED_METADATA_FIELDS:
            self.assertEqual(metadata[field], legacy_work[field], field)
        self.assertNotIn("translation_hindi", metadata)
        self.assertNotIn("translation_english", metadata)
        bad = copy.deepcopy(legacy_work)
        bad["translation_hindi"] = "different"
        with self.assertRaises(curate_sakhis.CuratedSakhiError):
            curate_sakhis._work_metadata(
                bad, uid="kabir_sakhi_16", expected_id=16
            )

    def test_migration_target_rows_accept_gurudev_and_reject_tampering(self):
        records = self.raw_by_ang["gurudev"]
        target_rows = curate_sakhis._migration_target_rows(
            self.migration_by_uid["kabir_sakhi_16"],
            uid="kabir_sakhi_16",
            legacy_work=self.legacy["kabir_sakhi_16"],
            records=records,
            raw_sakhis=self.raw,
        )
        self.assertIn("main:gv_sakhi_gurudev_1:0", target_rows)
        self.assertIn("variant:gv_sakhi_gurudev_25:0:0", target_rows)
        self.assertNotIn("main:gv_sakhi_gurudev_1:2", target_rows)

        def assert_rejected(mutator):
            value = copy.deepcopy(self.migration_by_uid["kabir_sakhi_16"])
            mutator(value)
            with self.assertRaises(curate_sakhis.CuratedSakhiError):
                curate_sakhis._migration_target_rows(
                    value,
                    uid="kabir_sakhi_16",
                    legacy_work=self.legacy["kabir_sakhi_16"],
                    records=records,
                    raw_sakhis=self.raw,
                )

        assert_rejected(
            lambda w: w.__setitem__("legacy_uid", "kabir_sakhi_1")
        )
        assert_rejected(
            lambda w: w.__setitem__("canonical_work_uid", "kabir_sakhi_1")
        )
        assert_rejected(
            lambda w: w.__setitem__("work_mapping_status", "superseded")
        )
        assert_rejected(
            lambda w: w.__setitem__(
                "work_metadata_status", "superseded_pending_fresh_authoring"
            )
        )
        assert_rejected(lambda w: w["lines"].pop())
        assert_rejected(
            lambda w: w["lines"][0].__setitem__("index", 1)
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "marker_kind", "pad_raag_header"
            )
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "associated_target_id", "main:gv_sakhi_gurudev_99:0"
            )
        )
        assert_rejected(
            lambda w: w["lines"][2].__setitem__(
                "targets", ["main:gv_sakhi_gurudev_1:1"]
            )
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__(
                "targets", ["main:gv_sakhi_gurudev_1:99"]
            )
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__(
                "targets", ["main:gv_sakhi_sumiran_1:0"]
            )
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__(
                "target_kinds", ["note"]
            )
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__("content", "blank")
        )

    def test_note_blank_target_row_is_accepted_for_chaanak(self):
        uid = schema.LEGACY_GV_SAKHI_WORK_UIDS["chaanak"]
        records = self.raw_by_ang["chaanak"]
        target_rows = curate_sakhis._migration_target_rows(
            self.migration_by_uid[uid],
            uid=uid,
            legacy_work=self.legacy[uid],
            records=records,
            raw_sakhis=self.raw,
        )
        note_target = "note:gv_sakhi_chaanak_10:1:0"
        self.assertIn(note_target, target_rows)
        self.assertEqual(target_rows[note_target]["content"], "blank")
        self.assertEqual(
            target_rows[note_target]["content_use"], "blank_mapped_target"
        )

    def test_standalone_tipani_marker_is_accepted_for_maya(self):
        uid = schema.LEGACY_GV_SAKHI_WORK_UIDS["maya"]
        records = self.raw_by_ang["maya"]
        target_rows = curate_sakhis._migration_target_rows(
            self.migration_by_uid[uid],
            uid=uid,
            legacy_work=self.legacy[uid],
            records=records,
            raw_sakhis=self.raw,
        )
        self.assertIn("variant:gv_sakhi_maya_29:0:0", target_rows)
        self.assertIn("main:gv_sakhi_maya_29:0", target_rows)

    def test_authored_line_content_has_exact_seven_targets_and_quality(self):
        self.assertEqual(set(curate_sakhis.AUTHORED_LINE_CONTENT), AUTHORED_TARGETS)
        raw_lines = {
            f"main:{record['composition_id']}:{index}": line
            for record in self.raw["records"]
            for index, line in enumerate(record["lines"])
        }
        for target, entry in curate_sakhis.AUTHORED_LINE_CONTENT.items():
            self.assertEqual(entry["text"], raw_lines[target], target)
            self.assertEqual(
                set(entry),
                {
                    "text",
                    "hindi_gloss",
                    "english_gloss",
                    "hindi_line_translation",
                    "english_line_translation",
                },
            )
            for field in (
                "hindi_gloss",
                "english_gloss",
                "hindi_line_translation",
                "english_line_translation",
            ):
                lang = "hi" if field.startswith("hindi") else "en"
                curate_sakhis._validate_quality_line(
                    where=f"test {target}",
                    field=field.replace("translation", "translations"),
                    text=entry[field],
                    lang=lang,
                )

    def test_quality_line_validator_rejects_bad_content(self):
        def assert_rejected(field, text, lang):
            with self.assertRaises(curate_sakhis.CuratedSakhiError):
                curate_sakhis._validate_quality_line(
                    where="test", field=field, text=text, lang=lang
                )

        assert_rejected("hindi_gloss", " ", "hi")
        assert_rejected("english_gloss", "कबीर (Kabir)", "en")
        assert_rejected("english_line_translations", "12345 !!!", "en")
        assert_rejected("hindi_gloss", "संदर्भ-अर्थ", "hi")
        assert_rejected("english_gloss", "term: placeholder", "en")
        assert_rejected("hindi_gloss", "संत (संत)", "hi")
        assert_rejected("english_gloss", "saint (saint)", "en")


class CuratedSakhiArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = curate_sakhis.build_curated_sakhis()
        cls.disk_doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw = json.loads(RAW_SAKHIS_PATH.read_text(encoding="utf-8"))
        cls.works = {work["uid"]: work for work in cls.doc["works"]}
        cls.raw_by_id = {
            record["composition_id"]: record
            for record in cls.raw["records"]
        }
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
        }
        cls.comp_by_id = {
            composition["composition_id"]: composition
            for work in cls.doc["works"]
            for composition in work["compositions"]
        }
        cls.work_by_comp_id = {
            composition["composition_id"]: work
            for work in cls.doc["works"]
            for composition in work["compositions"]
        }

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 59,
                "compositions": 807,
                "main_lines": 1618,
                "migrated_legacy_works": 59,
                "legacy_mapped_main_lines": 1611,
                "authored_gap_lines": 7,
                "notes": 177,
                "variants": 137,
                "editorial_frontmatter_entries": 1,
                "hindi_gloss_lines": 1618,
                "english_gloss_lines": 1618,
                "hindi_line_translation_lines": 1618,
                "english_line_translation_lines": 1618,
            },
        )
        self.assertEqual(self.disk_doc, self.doc)

    def test_work_inventory_order_provenance_and_toc_order(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 59)
        expected_uids = [
            schema.LEGACY_GV_SAKHI_WORK_UIDS[target["key"]]
            for target in schema.GV_SAKHI_ANG_TARGETS
        ]
        self.assertEqual([work["uid"] for work in works], expected_uids)
        self.assertEqual(
            [work["canonical_order"] for work in works],
            list(range(1, 60)),
        )
        total_compositions = 0
        total_lines = 0
        global_orders = []
        for index, (work, target) in enumerate(
            zip(works, schema.GV_SAKHI_ANG_TARGETS), start=1
        ):
            self.assertEqual(work["genre"], "sakhi")
            self.assertEqual(work["scope"], "canonical_core")
            self.assertEqual(work["content_origin"], "legacy_migrated")
            self.assertEqual(len(work["compositions"]), target["main_count"])
            self.assertEqual(
                [composition["order"] for composition in work["compositions"]],
                sorted(
                    composition["order"]
                    for composition in work["compositions"]
                ),
            )
            self.assertEqual(
                [
                    composition["ang_key"]
                    for composition in work["compositions"]
                ],
                [target["key"]] * target["main_count"],
            )
            self.assertEqual(
                [
                    composition["ang_title"]
                    for composition in work["compositions"]
                ],
                [target["title_hi"]] * target["main_count"],
            )
            self.assertEqual(
                [
                    composition["sakhi_number"]
                    for composition in work["compositions"]
                ],
                list(range(1, target["main_count"] + 1)),
            )
            self.assertEqual(
                work["sources"],
                curate_sakhis._aggregate_sources(work["compositions"]),
            )
            flattened = [
                line
                for composition in work["compositions"]
                for line in composition["lines"]
            ]
            self.assertEqual(work["lines"], flattened)
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            if work["uid"] == FRONTMATTER_WORK_UID:
                self.assertIn("editorial_frontmatter", work)
            else:
                self.assertNotIn("editorial_frontmatter", work)
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                raw_record = self.raw_by_id[cid]
                for field in (
                    "order",
                    "title",
                    "ang_key",
                    "ang_index",
                    "ang_title",
                    "sakhi_number",
                    "source_ref",
                    "sources",
                    "lines",
                ):
                    self.assertEqual(
                        composition[field], raw_record[field], (cid, field)
                    )
                self.assertEqual(
                    composition.get("notes", []),
                    raw_record.get("notes", []),
                    (cid, "notes"),
                )
                self.assertEqual(
                    composition.get("variants", []),
                    raw_record.get("variants", []),
                    (cid, "variants"),
                )
                global_orders.append(composition["order"])
            total_compositions += len(work["compositions"])
            total_lines += len(work["lines"])
        self.assertEqual(total_compositions, 807)
        self.assertEqual(total_lines, 1618)
        self.assertEqual(global_orders, list(range(1, 808)))
        self.assertEqual(
            [composition["composition_id"] for work in works for composition in work["compositions"]],
            [
                record["composition_id"]
                for record in sorted(
                    self.raw["records"], key=lambda item: item["order"]
                )
            ],
        )

    def test_legacy_metadata_and_content_migrated_linewise(self):
        migrated_lines = 0
        authored_lines = 0
        for work in self.doc["works"]:
            uid = work["uid"]
            legacy_work = self.legacy[uid]
            for field in PRESERVED_METADATA_FIELDS:
                self.assertEqual(work[field], legacy_work[field], (uid, field))
            for field, mirror in (
                ("hindi_translation", "translation_hindi"),
                ("english_translation", "translation_english"),
            ):
                self.assertEqual(
                    legacy_work[field], legacy_work[mirror], (uid, field)
                )
            migration_targets = {}
            for entry in self.migration_by_uid[uid]["lines"]:
                if entry.get("disposition") != "mapped_retained":
                    continue
                for target, kind in zip(
                    entry.get("targets", []), entry.get("target_kinds", [])
                ):
                    if kind == "main":
                        migration_targets[target] = entry
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                for index in range(len(composition["lines"])):
                    target = f"main:{cid}:{index}"
                    authored = curate_sakhis.AUTHORED_LINE_CONTENT.get(target)
                    if authored is not None:
                        authored_lines += 1
                        self.assertEqual(
                            composition["lines"][index], authored["text"]
                        )
                        for field, key in (
                            ("hindi_gloss", "hindi_gloss"),
                            ("english_gloss", "english_gloss"),
                            (
                                "hindi_line_translations",
                                "hindi_line_translation",
                            ),
                            (
                                "english_line_translations",
                                "english_line_translation",
                            ),
                        ):
                            self.assertEqual(
                                composition[field][index],
                                authored[key],
                                (target, field),
                            )
                        continue
                    entry = migration_targets[target]
                    self.assertEqual(entry["content"], "present")
                    self.assertEqual(entry["content_use"], "retained_active")
                    self.assertEqual(entry["target_kinds"], ["main"])
                    legacy_index = entry["index"]
                    self.assertEqual(
                        composition["lines"][index],
                        self.raw_by_id[cid]["lines"][index],
                    )
                    for field in LINE_CONTENT_FIELDS:
                        self.assertEqual(
                            composition[field][index],
                            legacy_work[field][legacy_index],
                            (target, field),
                        )
                    migrated_lines += 1
        self.assertEqual(migrated_lines, 1611)
        self.assertEqual(authored_lines, 7)
        self.assertEqual(migrated_lines + authored_lines, 1618)

    def test_besaas_six_line_sakhi_combines_authored_and_legacy_content(self):
        work = self.works["kabir_sakhi_5"]
        self.assertEqual(len(work["compositions"]), 21)
        composition = next(
            candidate
            for candidate in work["compositions"]
            if candidate["composition_id"] == "gv_sakhi_besaas_1"
        )
        raw_record = self.raw_by_id["gv_sakhi_besaas_1"]
        self.assertEqual(composition["lines"], raw_record["lines"])
        self.assertEqual(len(composition["lines"]), 6)
        for field in LINE_CONTENT_FIELDS:
            self.assertEqual(len(composition[field]), 6)
        for index in range(4):
            entry = curate_sakhis.AUTHORED_LINE_CONTENT[
                f"main:gv_sakhi_besaas_1:{index}"
            ]
            self.assertEqual(
                composition["hindi_gloss"][index], entry["hindi_gloss"]
            )
            self.assertEqual(
                composition["english_gloss"][index], entry["english_gloss"]
            )
            self.assertEqual(
                composition["hindi_line_translations"][index],
                entry["hindi_line_translation"],
            )
            self.assertEqual(
                composition["english_line_translations"][index],
                entry["english_line_translation"],
            )
        legacy_work = self.legacy["kabir_sakhi_5"]
        for composition_index, legacy_index in ((4, 0), (5, 1)):
            for field in LINE_CONTENT_FIELDS:
                self.assertEqual(
                    composition[field][composition_index],
                    legacy_work[field][legacy_index],
                    (composition_index, field),
                )

    def test_notes_variants_and_frontmatter_are_preserved_verbatim(self):
        note_total = 0
        variant_total = 0
        note_kinds = {}
        variant_kinds = {}
        variants_with_end_marker = 0
        for work in self.doc["works"]:
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                raw_record = self.raw_by_id[cid]
                notes = composition.get("notes", [])
                variants = composition.get("variants", [])
                self.assertEqual(
                    notes, raw_record.get("notes", []), cid
                )
                self.assertEqual(
                    variants, raw_record.get("variants", []), cid
                )
                if raw_record.get("notes"):
                    self.assertIn("notes", composition)
                else:
                    self.assertNotIn("notes", composition)
                if raw_record.get("variants"):
                    self.assertIn("variants", composition)
                else:
                    self.assertNotIn("variants", composition)
                for note in notes:
                    note_total += 1
                    note_kinds[note["kind"]] = note_kinds.get(note["kind"], 0) + 1
                for variant in variants:
                    variant_total += 1
                    variant_kinds[variant["kind"]] = (
                        variant_kinds.get(variant["kind"], 0) + 1
                    )
                    if "end_marker" in variant:
                        variants_with_end_marker += 1
        self.assertEqual(note_total, 177)
        self.assertEqual(variant_total, 137)
        self.assertEqual(note_kinds, {"kha_prati": 173, "tipani": 4})
        self.assertEqual(
            variant_kinds, {"kha_prati_extra_sakhi": 118, "text_variant": 19}
        )
        self.assertEqual(variants_with_end_marker, 129)
        self.assertEqual(
            self.works[FRONTMATTER_WORK_UID]["editorial_frontmatter"],
            [
                {
                    "frontmatter_index": 0,
                    "ang_key": "gurudev",
                    "ang_index": 1,
                    "kind": "editorial",
                    "text": self.raw["frontmatter"][0]["text"],
                    "source_ref": self.raw["frontmatter"][0]["source_ref"],
                }
            ],
        )
        frontmatter = self.works[FRONTMATTER_WORK_UID][
            "editorial_frontmatter"
        ][0]
        self.assertEqual(len(frontmatter["text"].split("\n")), 3)
        self.assertIn(
            "टिप्पणियों के संबंध में स्पष्टीकरण",
            frontmatter["text"],
        )

    def test_notes_variants_and_markers_stay_out_of_verse_coverage(self):
        all_verse_lines = [
            line
            for work in self.doc["works"]
            for line in work["lines"]
        ]
        for line in all_verse_lines:
            self.assertFalse(line.startswith("— ["), line)
            self.assertFalse(line.startswith("टिप्पणी:"), line)
        all_note_lines = {
            line
            for work in self.doc["works"]
            for composition in work["compositions"]
            for note in composition.get("notes", [])
            for line in note["text"].split("\n")
        }
        all_variant_lines = {
            line
            for work in self.doc["works"]
            for composition in work["compositions"]
            for variant in composition.get("variants", [])
            for line in variant["text"].split("\n")
        }
        self.assertEqual(len(all_verse_lines), 1618)
        self.assertEqual(len(set(all_verse_lines)), 1615)
        self.assertTrue(all_note_lines)
        self.assertTrue(all_variant_lines)
        for work in self.doc["works"]:
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                self.assertEqual(
                    composition["lines"], self.raw_by_id[cid]["lines"], cid
                )
                for field in LINE_CONTENT_FIELDS:
                    self.assertEqual(
                        len(composition[field]),
                        len(composition["lines"]),
                        (cid, field),
                    )

    def test_all_line_content_passes_quality_gates(self):
        totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for work in self.doc["works"]:
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                for field in LINE_CONTENT_FIELDS:
                    values = composition[field]
                    self.assertEqual(
                        len(values), len(composition["lines"]), (cid, field)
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
                        self.assertTrue(text.strip(), (cid, index, field))
                        self.assertEqual(
                            placeholder.findall(text),
                            [],
                            (cid, index, field),
                        )
                        if lang == "en":
                            self.assertIsNone(
                                AUDIT.DEVANAGARI_RE.search(text),
                                (cid, index, field),
                            )
                            self.assertIsNotNone(
                                AUDIT.LATIN_RE.search(text),
                                (cid, index, field),
                            )
                        if field in ("hindi_gloss", "english_gloss"):
                            self.assertFalse(
                                AUDIT.has_circular_definition(
                                    text, lang, placeholder
                                ),
                                (cid, index, field),
                            )
        self.assertEqual(
            totals, {field: 1618 for field in LINE_CONTENT_FIELDS}
        )

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_sakhis.serialize_curated_sakhis(self.doc)
        second_doc = curate_sakhis.build_curated_sakhis()
        second = curate_sakhis.serialize_curated_sakhis(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_sakhis.CuratedSakhiError):
                curate_sakhis.validate_curated_sakhis(document)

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
            "genre": lambda d: d.__setitem__("genre", "pad"),
            "snapshot_extra": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_legacy_works": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("works", 58),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("lines", 2805),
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
                "uid", "kabir_sakhi_99"
            ),
            "canonical_order_mismatch": lambda d: work(d, 1).__setitem__(
                "canonical_order", 99
            ),
            "genre_mismatch": lambda d: work(d, 1).__setitem__(
                "genre", "pad"
            ),
            "scope_mismatch": lambda d: work(d, 1).__setitem__(
                "scope", "supplemental_popular"
            ),
            "origin_mismatch": lambda d: work(d, 1).__setitem__(
                "content_origin", "pending_authoring"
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
            "work_variants_added": lambda d: work(d, 1).__setitem__(
                "variants", []
            ),
            "work_lines_changed": lambda d: work(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "work_sources_changed": lambda d: work(d, 1).__setitem__(
                "sources", []
            ),
            "composition_missing": lambda d: work(d, 1).__setitem__(
                "compositions", []
            ),
            "composition_extra_key": lambda d: comp(d, 1).__setitem__(
                "extra", 1
            ),
            "composition_missing_key": lambda d: comp(d, 1).pop(
                "ang_key"
            ),
            "composition_id": lambda d: comp(d, 1).__setitem__(
                "composition_id", "gv_sakhi_gurudev_999"
            ),
            "composition_order": lambda d: comp(d, 1).__setitem__(
                "order", 2
            ),
            "composition_ang_key": lambda d: comp(d, 1).__setitem__(
                "ang_key", "sumiran"
            ),
            "composition_ang_index": lambda d: comp(d, 1).__setitem__(
                "ang_index", 2
            ),
            "composition_ang_title": lambda d: comp(d, 1).__setitem__(
                "ang_title", "wrong"
            ),
            "composition_sakhi_number": lambda d: comp(d, 1).__setitem__(
                "sakhi_number", 2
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
                "gv_sakhi_gurudev_1", 0, "hindi_gloss", "   "
            ),
            "english_gloss_blank": change_line(
                "gv_sakhi_gurudev_1", 0, "english_gloss", " "
            ),
            "english_gloss_devanagari": change_line(
                "gv_sakhi_gurudev_1", 0, "english_gloss", "कबीर (Kabir)"
            ),
            "english_translation_devanagari": change_line(
                "gv_sakhi_gurudev_1",
                0,
                "english_line_translations",
                "कबीर",
            ),
            "english_no_latin": change_line(
                "gv_sakhi_gurudev_1", 0, "english_gloss", "12345 !!!"
            ),
            "hindi_placeholder": change_line(
                "gv_sakhi_gurudev_1", 0, "hindi_gloss", "संदर्भ-अर्थ"
            ),
            "english_placeholder": change_line(
                "gv_sakhi_gurudev_1", 0, "english_gloss", "term: placeholder"
            ),
            "hindi_circular": change_line(
                "gv_sakhi_gurudev_1", 0, "hindi_gloss", "संत (संत)"
            ),
            "english_circular": change_line(
                "gv_sakhi_gurudev_1", 0, "english_gloss", "saint (saint)"
            ),
            "gloss_changed": change_line(
                "gv_sakhi_gurudev_1", 0, "hindi_gloss", "changed gloss"
            ),
            "translation_changed_line": change_line(
                "gv_sakhi_gurudev_1",
                0,
                "english_line_translations",
                "changed translation",
            ),
            "authored_line_changed": change_line(
                "gv_sakhi_besaas_1", 0, "hindi_gloss", "changed gloss"
            ),
            "note_removed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_2"
            ).pop("notes"),
            "note_changed": lambda d: find_comp(d, "gv_sakhi_gurudev_2")[
                "notes"
            ][0].__setitem__("text", "changed note"),
            "note_kind_changed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_2"
            )["notes"][0].__setitem__("kind", "tipani"),
            "note_added": lambda d: find_comp(d, "gv_sakhi_gurudev_1").__setitem__(
                "notes", copy.deepcopy(
                    find_comp(d, "gv_sakhi_gurudev_2")["notes"]
                )
            ),
            "variant_removed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_25"
            ).pop("variants"),
            "variant_changed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_25"
            )["variants"][0].__setitem__("text", "changed variant"),
            "variant_extra_removed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_25"
            )["variants"][0].pop("end_marker"),
            "variant_related_to_changed": lambda d: find_comp(
                d, "gv_sakhi_gurudev_25"
            )["variants"][0].__setitem__("related_to", "gv_sakhi_besaas_1"),
            "variant_added": lambda d: find_comp(
                d, "gv_sakhi_gurudev_1"
            ).__setitem__(
                "variants", copy.deepcopy(
                    find_comp(d, "gv_sakhi_gurudev_25")["variants"]
                )
            ),
            "frontmatter_removed": lambda d: work(d, 1).pop(
                "editorial_frontmatter"
            ),
            "frontmatter_text_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("text", "changed"),
            "frontmatter_kind_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("kind", "note"),
            "frontmatter_source_ref_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("source_ref", "other#x"),
            "frontmatter_extra_key": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("extra", 1),
            "frontmatter_added_wrong_work": lambda d: work(d, 2).__setitem__(
                "editorial_frontmatter", copy.deepcopy(
                    work(d, 1)["editorial_frontmatter"]
                )
            ),
            "summary_works": lambda d: d["summary"].__setitem__(
                "works", 58
            ),
            "summary_compositions": lambda d: d["summary"].__setitem__(
                "compositions", 806
            ),
            "summary_lines": lambda d: d["summary"].__setitem__(
                "main_lines", 1617
            ),
            "summary_migrated_lines": lambda d: d["summary"].__setitem__(
                "legacy_mapped_main_lines", 1610
            ),
            "summary_authored_lines": lambda d: d["summary"].__setitem__(
                "authored_gap_lines", 6
            ),
            "summary_notes": lambda d: d["summary"].__setitem__(
                "notes", 176
            ),
            "summary_variants": lambda d: d["summary"].__setitem__(
                "variants", 136
            ),
            "summary_frontmatter": lambda d: d["summary"].__setitem__(
                "editorial_frontmatter_entries", 0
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


class CuratedSakhiCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_sakhis.main(["--check"]), 0)
        self.assertIn("Curated sakhis: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_sakhis.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "sakhis.json"
            with mock.patch.object(
                curate_sakhis, "OUTPUT_PATH", output_path
            ):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_sakhis.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_sakhis.main([]), 0)
                self.assertIn("Curated sakhis: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_sakhis.serialize_curated_sakhis(
                        curate_sakhis.build_curated_sakhis()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_sakhis.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_sakhis.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/curate_sakhis.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_sakhis",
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
            self.assertIn("Curated sakhis: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
