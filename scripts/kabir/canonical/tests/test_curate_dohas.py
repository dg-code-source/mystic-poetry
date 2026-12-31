# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.9 curated popular doha content."""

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
from scripts.kabir.canonical import curate_dohas  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_DOHAS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "popular_dohas.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "popular_dohas.json"
)

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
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


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CuratedDohaSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_DOHAS_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw_by_number = {
            record["doha_number"]: record
            for record in cls.raw["records"]
        }
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
            if record.get("genre") == "doha"
        }

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw, snapshot = (
            curate_dohas._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(migration, self.migration)
        self.assertEqual(raw, self.raw)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_dohas.LEGACY_BASELINE_SHA256,
                    "works": 84,
                    "lines": 168,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_dohas.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "popular_doha",
                        "path": (
                            "data/kabir/canonical/raw/popular_dohas.json"
                        ),
                        "sha256": curate_dohas.RAW_DOHAS_SHA256,
                    }
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH), curate_dohas.LEGACY_BASELINE_SHA256
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_dohas.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_DOHAS_PATH), curate_dohas.RAW_DOHAS_SHA256
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_migration_and_raw_pin_mismatch(self):
        with mock.patch.object(
            curate_dohas, "MIGRATION_MAP_SHA256", "0" * 64
        ):
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas._load_and_verify_sources()
        with mock.patch.object(
            curate_dohas, "RAW_DOHAS_SHA256", "0" * 64
        ):
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas._load_and_verify_sources()

    def test_raw_records_require_supplemental_scope_and_84_numbering(self):
        records = curate_dohas._raw_records_by_number(self.raw)
        self.assertEqual(sorted(records), list(range(1, 85)))
        self.assertEqual(records[1], self.raw_by_number[1])
        self.assertEqual(records[84], self.raw_by_number[84])

        def assert_rejected(mutator):
            document = copy.deepcopy(self.raw)
            mutator(document)
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas._raw_records_by_number(document)

        cases = {
            "collection": lambda d: d.__setitem__(
                "collection", "other_collection"
            ),
            "count": lambda d: d.__setitem__("count", 83),
            "main_count": lambda d: d.__setitem__("main_count", 83),
            "main_line_count": lambda d: d.__setitem__(
                "main_line_count", 167
            ),
            "document_scope": lambda d: d.__setitem__(
                "scope", "canonical_core"
            ),
            "selection_note": lambda d: d.__setitem__(
                "selection_note", "Complete selection"
            ),
            "records_not_list": lambda d: d.__setitem__("records", {}),
            "record_count": lambda d: d["records"].pop(),
            "record_not_object": lambda d: d["records"].__setitem__(0, []),
            "order_zero": lambda d: d["records"][0].__setitem__("order", 0),
            "order_bool": lambda d: d["records"][0].__setitem__(
                "order", True
            ),
            "doha_number": lambda d: d["records"][0].__setitem__(
                "doha_number", 2
            ),
            "duplicate_order": lambda d: d["records"][1].__setitem__(
                "order", 1
            ),
            "composition_id": lambda d: d["records"][0].__setitem__(
                "composition_id", "popular_doha_2"
            ),
            "title": lambda d: d["records"][0].__setitem__(
                "title", "दोहा 2"
            ),
            "source_ref": lambda d: d["records"][0].__setitem__(
                "source_ref", "other.html#1"
            ),
            "sources": lambda d: d["records"][0].__setitem__("sources", []),
            "record_scope": lambda d: d["records"][0].__setitem__(
                "scope", "canonical_core"
            ),
            "end_marker": lambda d: d["records"][0].__setitem__(
                "end_marker", "॥1॥"
            ),
            "notes": lambda d: d["records"][0].__setitem__(
                "notes",
                [{"kind": "note", "text": "extra", "source_ref": "t#1"}],
            ),
            "variants": lambda d: d["records"][0].__setitem__(
                "variants",
                [
                    {
                        "kind": "text_variant",
                        "text": ["extra"],
                        "source_ref": "t#1",
                    }
                ],
            ),
            "lines_count": lambda d: d["records"][0]["lines"].append(
                "extra"
            ),
            "lines_blank": lambda d: d["records"][0]["lines"].__setitem__(
                0, "   "
            ),
            "lines_newline": lambda d: d["records"][0]["lines"].__setitem__(
                0, "line one\nline two"
            ),
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)

    def test_legacy_line_arrays_preserves_exact_content_and_mirrors(self):
        for number in (1, 42, 84):
            uid = f"kabir_doha_{number}"
            legacy_work = self.legacy[uid]
            raw_record = self.raw_by_number[number]
            migration_work = self.migration_by_uid[uid]
            arrays = curate_dohas._legacy_line_arrays(
                legacy_work, raw_record, migration_work
            )
            self.assertEqual(arrays["hindi_gloss"], legacy_work["hindi_gloss"])
            self.assertEqual(
                arrays["english_gloss"], legacy_work["english_gloss"]
            )
            self.assertEqual(
                arrays["hindi_line_translations"],
                legacy_work["hindi_translation"].split("\n"),
            )
            self.assertEqual(
                arrays["english_line_translations"],
                legacy_work["english_translation"].split("\n"),
            )
            self.assertEqual(
                legacy_work["hindi_translation"],
                legacy_work["translation_hindi"],
            )
            self.assertEqual(
                legacy_work["english_translation"],
                legacy_work["translation_english"],
            )

    def test_legacy_line_arrays_rejects_invalid_content(self):
        legacy_work = self.legacy["kabir_doha_1"]
        raw_record = self.raw_by_number[1]
        migration_work = self.migration_by_uid["kabir_doha_1"]

        def assert_rejected(
            legacy_mutator=None,
            raw_mutator=None,
            migration_mutator=None,
        ):
            legacy = copy.deepcopy(legacy_work)
            raw = copy.deepcopy(raw_record)
            migration = copy.deepcopy(migration_work)
            if legacy_mutator is not None:
                legacy_mutator(legacy)
            if raw_mutator is not None:
                raw_mutator(raw)
            if migration_mutator is not None:
                migration_mutator(migration)
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas._legacy_line_arrays(legacy, raw, migration)

        cases = {
            "legacy_uid_missing": {"legacy_mutator": lambda w: w.pop("uid")},
            "legacy_lines_changed": {
                "legacy_mutator": lambda w: w["lines"].__setitem__(0, "x")
            },
            "legacy_lines_count": {
                "legacy_mutator": lambda w: w["lines"].append("extra")
            },
            "raw_lines_changed": {
                "raw_mutator": lambda r: r["lines"].__setitem__(0, "x")
            },
            "hindi_gloss_missing": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "hindi_gloss", ["only one"]
                )
            },
            "hindi_gloss_blank": {
                "legacy_mutator": lambda w: w["hindi_gloss"].__setitem__(
                    0, "   "
                )
            },
            "english_gloss_not_list": {
                "legacy_mutator": lambda w: w.__setitem__("english_gloss", "x")
            },
            "hindi_translation_missing": {
                "legacy_mutator": lambda w: w.pop("hindi_translation")
            },
            "hindi_translation_rows": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "hindi_translation", "one row only"
                )
            },
            "hindi_translation_blank_row": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "hindi_translation",
                    w["hindi_translation"].split("\n")[0] + "\n ",
                )
            },
            "hindi_translation_mirror": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "translation_hindi", "different"
                )
            },
            "english_translation_missing": {
                "legacy_mutator": lambda w: w.pop("english_translation")
            },
            "english_translation_rows": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "english_translation", "one row only"
                )
            },
            "english_translation_mirror": {
                "legacy_mutator": lambda w: w.__setitem__(
                    "translation_english", "different"
                )
            },
            "migration_uid": {
                "migration_mutator": lambda w: w.__setitem__(
                    "legacy_uid", "kabir_doha_2"
                )
            },
            "migration_id": {
                "migration_mutator": lambda w: w.__setitem__("legacy_id", 2)
            },
            "migration_genre": {
                "migration_mutator": lambda w: w.__setitem__("genre", "salok")
            },
            "migration_canonical_uid": {
                "migration_mutator": lambda w: w.__setitem__(
                    "canonical_work_uid", "kabir_doha_2"
                )
            },
            "migration_work_status": {
                "migration_mutator": lambda w: w.__setitem__(
                    "work_mapping_status", "unmapped"
                )
            },
            "migration_metadata_status": {
                "migration_mutator": lambda w: w.__setitem__(
                    "work_metadata_status", "not_migrated"
                )
            },
            "migration_legacy_line_count": {
                "migration_mutator": lambda w: w.__setitem__(
                    "legacy_line_count", 1
                )
            },
            "migration_nonempty_line_count": {
                "migration_mutator": lambda w: w.__setitem__(
                    "nonempty_line_count", 1
                )
            },
            "migration_blank_line_count": {
                "migration_mutator": lambda w: w.__setitem__(
                    "blank_line_count", 1
                )
            },
            "migration_dispositions": {
                "migration_mutator": lambda w: w.__setitem__(
                    "line_dispositions", {"mapped_retained": 1}
                )
            },
            "migration_content_uses": {
                "migration_mutator": lambda w: w.__setitem__(
                    "line_content_uses", {"retained_active": 1}
                )
            },
            "migration_match_methods": {
                "migration_mutator": lambda w: w.__setitem__(
                    "line_match_methods", {"exact": 1}
                )
            },
            "migration_lines_not_list": {
                "migration_mutator": lambda w: w.__setitem__("lines", {})
            },
            "migration_lines_count": {
                "migration_mutator": lambda w: w["lines"].pop()
            },
            "migration_line_not_object": {
                "migration_mutator": lambda w: w["lines"].__setitem__(0, [])
            },
            "migration_line_index": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "index", 1
                )
            },
            "migration_line_content": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "content", "absent"
                )
            },
            "migration_line_disposition": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "disposition", "supplemental_reference"
                )
            },
            "migration_line_content_use": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "content_use", "reference_only"
                )
            },
            "migration_line_match_method": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "match_method", "fuzzy"
                )
            },
            "migration_line_targets": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "targets", ["main:popular_doha_2:0"]
                )
            },
            "migration_line_targets_extra": {
                "migration_mutator": lambda w: w["lines"][0]["targets"].append(
                    "main:popular_doha_2:0"
                )
            },
            "migration_line_target_kinds": {
                "migration_mutator": lambda w: w["lines"][0].__setitem__(
                    "target_kinds", ["note"]
                )
            },
        }
        for name, kwargs in cases.items():
            with self.subTest(name=name):
                assert_rejected(**kwargs)

    def test_build_works_rejects_tampered_legacy_and_raw_inputs(self):
        def assert_rejected(legacy_mutator=None, raw_mutator=None):
            legacy = copy.deepcopy(self.legacy)
            raw = copy.deepcopy(self.raw)
            if legacy_mutator is not None:
                legacy_mutator(legacy)
            if raw_mutator is not None:
                raw_mutator(raw)
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas._build_works(
                    legacy, self.migration, raw
                )

        cases = {
            "legacy_missing_work": {
                "legacy_mutator": lambda d: d.pop("kabir_doha_84")
            },
            "legacy_uid": {
                "legacy_mutator": lambda d: d["kabir_doha_1"].__setitem__(
                    "uid", "kabir_doha_2"
                )
            },
            "legacy_genre": {
                "legacy_mutator": lambda d: d["kabir_doha_1"].__setitem__(
                    "genre", "salok"
                )
            },
            "legacy_id": {
                "legacy_mutator": lambda d: d["kabir_doha_1"].__setitem__(
                    "id", 2
                )
            },
            "legacy_first_line": {
                "legacy_mutator": lambda d: d["kabir_doha_1"].__setitem__(
                    "first_line", "changed"
                )
            },
            "raw_document_scope": {
                "raw_mutator": lambda d: d.__setitem__("scope", "canonical_core")
            },
            "raw_record_scope": {
                "raw_mutator": lambda d: d["records"][0].__setitem__(
                    "scope", "canonical_core"
                )
            },
        }
        for name, kwargs in cases.items():
            with self.subTest(name=name):
                assert_rejected(**kwargs)


class CuratedDohaArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_DOHAS_PATH.read_text(encoding="utf-8"))
        cls.raw_records = cls.raw["records"]
        cls.works = {
            work["uid"]: work for work in cls.doc["works"]
        }

    def test_document_scope_labels_and_canonical_exclusion(self):
        self.assertEqual(self.doc["scope"], "supplemental_popular")
        self.assertEqual(self.doc["scope_label_hi"], "पूरक/प्रचलित दोहे")
        self.assertEqual(
            self.doc["scope_label_en"], "Supplemental Popular Dohas"
        )
        self.assertEqual(
            self.doc["selection_note"],
            "Popular selection (curated, not complete/exhaustive)",
        )
        self.assertEqual(self.doc["summary"]["canonical_works"], 0)
        self.assertEqual(
            self.doc["summary"]["supplemental_popular_works"], 84
        )
        for work in self.doc["works"]:
            self.assertEqual(work["scope"], "supplemental_popular")
            self.assertNotEqual(work["scope"], "canonical_core")
            for composition in work["compositions"]:
                self.assertEqual(
                    composition["scope"], "supplemental_popular"
                )
                self.assertNotEqual(
                    composition["scope"], "canonical_core"
                )

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 84,
                "compositions": 84,
                "main_lines": 168,
                "canonical_works": 0,
                "supplemental_popular_works": 84,
                "migrated_legacy_works": 84,
                "authored_new_works": 0,
                "notes": 0,
                "variants": 0,
                "hindi_gloss_lines": 168,
                "english_gloss_lines": 168,
                "hindi_line_translation_lines": 168,
                "english_line_translation_lines": 168,
            },
        )

    def test_work_inventory_order_provenance_and_raw_alignment(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 84)
        total_lines = 0
        line_field_totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for expected_order, (work, raw_record) in enumerate(
            zip(works, self.raw_records), start=1
        ):
            uid = f"kabir_doha_{expected_order}"
            self.assertEqual(work["uid"], uid)
            self.assertEqual(work["genre"], "doha")
            self.assertEqual(work["scope"], "supplemental_popular")
            self.assertEqual(work["canonical_order"], expected_order)
            self.assertEqual(work["content_origin"], "legacy_migrated")
            self.assertEqual(work["sources"], raw_record["sources"])
            self.assertEqual(work["lines"], raw_record["lines"])
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            self.assertEqual(len(work["compositions"]), 1)
            composition = work["compositions"][0]
            self.assertEqual(
                composition["composition_id"],
                f"popular_doha_{expected_order}",
            )
            self.assertEqual(composition["order"], expected_order)
            self.assertEqual(
                composition["doha_number"], expected_order
            )
            self.assertEqual(
                composition["scope"], "supplemental_popular"
            )
            self.assertEqual(
                composition["title"], self.legacy[uid]["title"]
            )
            self.assertEqual(
                composition["source_ref"], raw_record["source_ref"]
            )
            self.assertEqual(
                composition["sources"], raw_record["sources"]
            )
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertNotIn("notes", composition)
            self.assertNotIn("variants", composition)
            self.assertNotIn("attribution", composition)
            self.assertEqual(len(work["lines"]), 2)
            total_lines += len(work["lines"])
            for field in LINE_CONTENT_FIELDS:
                values = composition[field]
                self.assertEqual(
                    len(values), len(work["lines"]), (uid, field)
                )
                self.assertTrue(
                    all(
                        isinstance(value, str) and value.strip()
                        for value in values
                    ),
                    (uid, field),
                )
                line_field_totals[field] += len(values)
        self.assertEqual(total_lines, 168)
        self.assertEqual(
            line_field_totals,
            {field: 168 for field in LINE_CONTENT_FIELDS},
        )

    def test_all_84_migrated_legacy_dohas_preserve_metadata_and_content(self):
        legacy_dohas = {
            uid: work
            for uid, work in self.legacy.items()
            if work.get("genre") == "doha"
        }
        self.assertEqual(len(legacy_dohas), 84)
        self.assertEqual(set(self.works), set(legacy_dohas))
        migrated_lines = 0
        for uid, legacy_work in sorted(legacy_dohas.items()):
            work = self.works[uid]
            number = legacy_work["id"]
            raw_record = self.raw["records"][number - 1]
            for field in curate_dohas.PRESERVED_LEGACY_METADATA_FIELDS:
                self.assertEqual(
                    work[field], legacy_work[field], (uid, field)
                )
            self.assertEqual(work["first_line"], legacy_work["first_line"])
            self.assertEqual(
                work["first_line"], raw_record["lines"][0], uid
            )
            composition = work["compositions"][0]
            self.assertEqual(composition["lines"], raw_record["lines"], uid)
            self.assertEqual(
                composition["hindi_gloss"],
                legacy_work["hindi_gloss"],
                uid,
            )
            self.assertEqual(
                composition["english_gloss"],
                legacy_work["english_gloss"],
                uid,
            )
            self.assertEqual(
                legacy_work["hindi_translation"],
                legacy_work["translation_hindi"],
                uid,
            )
            self.assertEqual(
                legacy_work["english_translation"],
                legacy_work["translation_english"],
                uid,
            )
            self.assertEqual(
                composition["hindi_line_translations"],
                legacy_work["hindi_translation"].split("\n"),
                uid,
            )
            self.assertEqual(
                composition["english_line_translations"],
                legacy_work["english_translation"].split("\n"),
                uid,
            )
            self.assertTrue(work["commentary"].strip(), uid)
            self.assertEqual(work["tags"], legacy_work["tags"], uid)
            migrated_lines += len(work["lines"])
        self.assertEqual(migrated_lines, 168)

    def test_all_line_content_passes_quality_gates(self):
        def check_line(uid, field, text):
            lang = "hi" if field.startswith("hindi") else "en"
            placeholder = (
                AUDIT.GLOSS_PLACEHOLDER_EN
                if lang == "en"
                else AUDIT.GLOSS_PLACEHOLDER_HI
            )
            self.assertEqual(placeholder.findall(text), [], (uid, field))
            if lang == "en":
                self.assertIsNone(
                    AUDIT.DEVANAGARI_RE.search(text), (uid, field)
                )
                self.assertIsNotNone(
                    AUDIT.LATIN_RE.search(text), (uid, field)
                )
            if field in ("hindi_gloss", "english_gloss"):
                self.assertFalse(
                    AUDIT.has_circular_definition(text, lang, placeholder),
                    (uid, field),
                )

        for uid, work in self.works.items():
            composition = work["compositions"][0]
            for index in range(len(composition["lines"])):
                for field in LINE_CONTENT_FIELDS:
                    check_line(uid, field, composition[field][index])

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_dohas.serialize_curated_dohas(self.doc)
        second_doc = curate_dohas.build_curated_dohas()
        second = curate_dohas.serialize_curated_dohas(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_dohas.CuratedDohaError):
                curate_dohas.validate_curated_dohas(document)

        def work(document, number):
            return document["works"][number - 1]

        def comp(document, number):
            return work(document, number)["compositions"][0]

        def change_line(number, index, field, value):
            def mutator(document):
                comp(document, number)[field][index] = value

            return mutator

        cases = {
            "top_extra_key": lambda d: d.__setitem__("extra", 1),
            "schema_version": lambda d: d.__setitem__("schema_version", "9"),
            "generator": lambda d: d.__setitem__("generator", "other"),
            "genre": lambda d: d.__setitem__("genre", "shabad"),
            "scope": lambda d: d.__setitem__("scope", "canonical_core"),
            "scope_label_hi": lambda d: d.__setitem__(
                "scope_label_hi", "अन्य"
            ),
            "scope_label_en": lambda d: d.__setitem__(
                "scope_label_en", "Other"
            ),
            "selection_note": lambda d: d.__setitem__(
                "selection_note", "Complete selection"
            ),
            "snapshot_not_object": lambda d: d.__setitem__(
                "source_snapshot", []
            ),
            "snapshot_extra_key": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_extra": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("extra", 1),
            "snapshot_legacy_not_object": lambda d: d[
                "source_snapshot"
            ].__setitem__("legacy", []),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_legacy_works": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("works", 83),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("lines", 167),
            "snapshot_migration_extra": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("extra", 1),
            "snapshot_migration_not_object": lambda d: d[
                "source_snapshot"
            ].__setitem__("migration_map", []),
            "snapshot_migration_hash": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_migration_path": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("path", "other.json"),
            "snapshot_raw_extra": lambda d: d["source_snapshot"]["raw"][
                0
            ].__setitem__("extra", "x"),
            "snapshot_raw_not_dict": lambda d: d["source_snapshot"][
                "raw"
            ].__setitem__(0, []),
            "snapshot_raw_empty": lambda d: d["source_snapshot"][
                "raw"
            ].pop(),
            "snapshot_raw_hash": lambda d: d["source_snapshot"]["raw"][0].__setitem__(
                "sha256", "0" * 64
            ),
            "snapshot_raw_collection": lambda d: d["source_snapshot"][
                "raw"
            ][0].__setitem__("collection", "other"),
            "works_not_list": lambda d: d.__setitem__("works", {}),
            "works_count": lambda d: d["works"].pop(),
            "works_order_swap": lambda d: d["works"].__setitem__(
                slice(0, 2), d["works"][1::-1]
            ),
            "uid_mismatch": lambda d: work(d, 1).__setitem__(
                "uid", "kabir_doha_99"
            ),
            "canonical_order_mismatch": lambda d: work(d, 1).__setitem__(
                "canonical_order", 99
            ),
            "genre_mismatch": lambda d: work(d, 1).__setitem__(
                "genre", "salok"
            ),
            "scope_mismatch": lambda d: work(d, 1).__setitem__(
                "scope", "supplemental_sggs_appendix"
            ),
            "canonical_scope": lambda d: work(d, 1).__setitem__(
                "scope", "canonical_core"
            ),
            "scope_missing": lambda d: work(d, 1).pop("scope"),
            "origin_invalid": lambda d: work(d, 1).__setitem__(
                "content_origin", "new_authored"
            ),
            "work_extra_key": lambda d: work(d, 1).__setitem__("extra", 1),
            "work_missing_key": lambda d: work(d, 1).pop("theme_en"),
            "title_changed": lambda d: work(d, 1).__setitem__(
                "title", "changed"
            ),
            "theme_empty": lambda d: work(d, 1).__setitem__("theme", ""),
            "theme_en_empty": lambda d: work(d, 1).__setitem__(
                "theme_en", " "
            ),
            "first_line_changed": lambda d: work(d, 1).__setitem__(
                "first_line", "changed"
            ),
            "commentary_empty": lambda d: work(d, 1).__setitem__(
                "commentary", " "
            ),
            "tags_empty": lambda d: work(d, 1).__setitem__("tags", []),
            "tags_blank_item": lambda d: work(d, 1).__setitem__("tags", [""]),
            "tags_changed": lambda d: work(d, 1)["tags"].append("extra"),
            "line_content_on_work": lambda d: work(d, 1).__setitem__(
                "hindi_gloss", list(comp(d, 1)["hindi_gloss"])
            ),
            "work_notes_added": lambda d: work(d, 1).__setitem__(
                "notes",
                [{"kind": "note", "text": "extra note", "source_ref": "t#1"}],
            ),
            "work_variants_added": lambda d: work(d, 1).__setitem__(
                "variants",
                [
                    {
                        "kind": "other",
                        "text": "extra variant",
                        "source_ref": "t#1",
                    }
                ],
            ),
            "composition_missing": lambda d: work(d, 1).__setitem__(
                "compositions", []
            ),
            "composition_duplicate": lambda d: work(d, 1)[
                "compositions"
            ].append(copy.deepcopy(comp(d, 1))),
            "composition_extra_key": lambda d: comp(d, 1).__setitem__(
                "extra", 1
            ),
            "composition_missing_key": lambda d: comp(d, 1).pop("doha_number"),
            "composition_id": lambda d: comp(d, 1).__setitem__(
                "composition_id", "popular_doha_2"
            ),
            "composition_order": lambda d: comp(d, 1).__setitem__("order", 2),
            "composition_doha_number": lambda d: comp(d, 1).__setitem__(
                "doha_number", 2
            ),
            "composition_scope": lambda d: comp(d, 1).__setitem__(
                "scope", "canonical_core"
            ),
            "composition_scope_missing": lambda d: comp(d, 1).pop("scope"),
            "composition_title": lambda d: comp(d, 1).__setitem__(
                "title", "other title"
            ),
            "composition_source_ref": lambda d: comp(d, 1).__setitem__(
                "source_ref", "other.html#1"
            ),
            "composition_sources": lambda d: comp(d, 1).__setitem__(
                "sources", []
            ),
            "composition_notes_added": lambda d: comp(d, 1).__setitem__(
                "notes",
                [{"kind": "note", "text": "extra note", "source_ref": "t#1"}],
            ),
            "composition_variants_added": lambda d: comp(d, 1).__setitem__(
                "variants",
                [
                    {
                        "kind": "other",
                        "text": "extra variant",
                        "source_ref": "t#1",
                    }
                ],
            ),
            "composition_attribution_added": lambda d: comp(d, 1).__setitem__(
                "attribution",
                copy.deepcopy(
                    {
                        "author": "Kabir",
                        "tradition": "Sant",
                        "source": "test",
                    }
                ),
            ),
            "work_sources": lambda d: work(d, 1).__setitem__("sources", []),
            "work_lines_changed": lambda d: work(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "composition_lines_changed": lambda d: comp(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "work_lines_mismatch_composition": lambda d: work(d, 1).__setitem__(
                "lines", list(reversed(comp(d, 1)["lines"]))
            ),
            "hindi_gloss_length": lambda d: comp(d, 1)["hindi_gloss"].pop(),
            "english_gloss_length": lambda d: comp(d, 1)[
                "english_gloss"
            ].pop(),
            "hindi_translation_length": lambda d: comp(d, 1)[
                "hindi_line_translations"
            ].pop(),
            "english_translation_length": lambda d: comp(d, 1)[
                "english_line_translations"
            ].pop(),
            "hindi_gloss_blank": change_line(1, 0, "hindi_gloss", "   "),
            "english_gloss_blank": change_line(1, 0, "english_gloss", " "),
            "hindi_translation_blank": change_line(
                1, 0, "hindi_line_translations", ""
            ),
            "english_translation_blank": change_line(
                1, 0, "english_line_translations", ""
            ),
            "english_gloss_devanagari": change_line(
                1, 0, "english_gloss", "कबीर (Kabir)"
            ),
            "english_translation_devanagari": change_line(
                1, 0, "english_line_translations", "कबीर"
            ),
            "english_no_latin": change_line(
                1, 0, "english_gloss", "12345 !!!"
            ),
            "hindi_placeholder": change_line(
                1, 0, "hindi_gloss", "संदर्भ-अर्थ"
            ),
            "english_placeholder": change_line(
                1, 0, "english_gloss", "term: placeholder"
            ),
            "hindi_translation_placeholder": change_line(
                1, 0, "hindi_line_translations", "संदर्भ-अर्थ"
            ),
            "english_translation_placeholder": change_line(
                1, 0, "english_line_translations", "spiritual sense"
            ),
            "hindi_circular": change_line(1, 0, "hindi_gloss", "संत (संत)"),
            "english_circular": change_line(
                1, 0, "english_gloss", "saint (saint)"
            ),
            "gloss_changed": change_line(
                1, 0, "hindi_gloss", "changed gloss"
            ),
            "translation_changed": change_line(
                1, 0, "english_line_translations", "changed translation"
            ),
            "summary_works": lambda d: d["summary"].__setitem__("works", 83),
            "summary_canonical": lambda d: d["summary"].__setitem__(
                "canonical_works", 1
            ),
            "summary_supplemental": lambda d: d["summary"].__setitem__(
                "supplemental_popular_works", 83
            ),
            "summary_migrated": lambda d: d["summary"].__setitem__(
                "migrated_legacy_works", 83
            ),
            "summary_authored": lambda d: d["summary"].__setitem__(
                "authored_new_works", 1
            ),
            "summary_notes": lambda d: d["summary"].__setitem__("notes", 1),
            "summary_variants": lambda d: d["summary"].__setitem__(
                "variants", 1
            ),
            "summary_keys_missing": lambda d: d["summary"].pop(
                "english_line_translation_lines"
            ),
            "summary_keys_reordered": lambda d: d.__setitem__(
                "summary", dict(reversed(list(d["summary"].items())))
            ),
            "summary_extra": lambda d: d["summary"].__setitem__("extra", 1),
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)


class CuratedDohaCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_dohas.main(["--check"]), 0)
        self.assertIn("Curated dohas: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_dohas.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "popular_dohas.json"
            with mock.patch.object(
                curate_dohas, "OUTPUT_PATH", output_path
            ):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_dohas.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_dohas.main([]), 0)
                self.assertIn("Curated dohas: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_dohas.serialize_curated_dohas(
                        curate_dohas.build_curated_dohas()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_dohas.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_dohas.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/curate_dohas.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_dohas",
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
            self.assertIn("Curated dohas: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
