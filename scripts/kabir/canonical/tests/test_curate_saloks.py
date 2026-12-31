# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.3 curated Salok content."""

import contextlib
import copy
import hashlib
import io
import json
import re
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
from scripts.kabir.canonical import curate_saloks, schema  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
RAW_SALOKS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_saloks.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "saloks.json"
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
HEADING_SALOKS = (209, 210, 211, 214, 220, 221)
EXPECTED_SOURCE_HEADINGS = {
    209: ["महला ५ ॥"],
    210: ["महला ५ ॥"],
    211: ["महला ५ ॥"],
    214: ["महला ५ ॥"],
    220: ["मः ३ ॥"],
    221: ["मः ५ ॥"],
    244: ["सलोक कबीर ॥"],
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized_text(text):
    return re.sub(r"\s+", " ", text).strip()


class CuratedSalokSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_SALOKS_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw_by_order = {
            record["order"]: record for record in cls.raw["records"]
        }
        cls.migration_by_uid = {
            record["legacy_uid"]: record
            for record in cls.migration["works"]
            if record.get("genre") == "salok"
        }

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw, snapshot = (
            curate_saloks._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(migration, self.migration)
        self.assertEqual(raw, self.raw)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_saloks.LEGACY_BASELINE_SHA256,
                    "works": 245,
                    "lines": 496,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_saloks.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "sggs_salok",
                        "path": (
                            "data/kabir/canonical/raw/sggs_saloks.json"
                        ),
                        "sha256": curate_saloks.RAW_SALOKS_SHA256,
                    }
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH), curate_saloks.LEGACY_BASELINE_SHA256
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_saloks.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_SALOKS_PATH), curate_saloks.RAW_SALOKS_SHA256
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_migration_and_raw_pin_mismatch(self):
        with mock.patch.object(
            curate_saloks, "MIGRATION_MAP_SHA256", "0" * 64
        ):
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks._load_and_verify_sources()
        with mock.patch.object(
            curate_saloks, "RAW_SALOKS_SHA256", "0" * 64
        ):
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks._load_and_verify_sources()

    def test_salok_identity_distinguishes_canonical_and_supplemental(self):
        canonical = self.raw_by_order[1]
        supplemental = self.raw_by_order[244]
        self.assertEqual(
            curate_saloks._salok_identity(canonical),
            (1, "sggs_salok_1", "canonical_core"),
        )
        self.assertEqual(
            curate_saloks._salok_identity(supplemental),
            (
                244,
                "sggs_salok_supplement_1",
                "supplemental_sggs_appendix",
            ),
        )

        def assert_rejected(record, mutator):
            value = copy.deepcopy(record)
            mutator(value)
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks._salok_identity(value)

        assert_rejected(canonical, lambda r: r.__setitem__("order", 0))
        assert_rejected(canonical, lambda r: r.__setitem__("order", 246))
        assert_rejected(canonical, lambda r: r.__setitem__("canonical", False))
        assert_rejected(canonical, lambda r: r.__setitem__("salok_number", 2))
        assert_rejected(
            canonical, lambda r: r.__setitem__("supplement_number", 1)
        )
        assert_rejected(
            supplemental, lambda r: r.__setitem__("canonical", True)
        )
        assert_rejected(
            supplemental, lambda r: r.__setitem__("salok_number", 244)
        )
        assert_rejected(
            supplemental, lambda r: r.__setitem__("supplement_number", 2)
        )

    def test_legacy_line_arrays_preserves_content_and_pairs_four_row_english(self):
        legacy_work = self.legacy["kabir_salok_13"]
        raw_record = self.raw_by_order[13]
        migration_work = self.migration_by_uid["kabir_salok_13"]
        self.assertEqual(
            len(legacy_work["english_translation"].split("\n")), 4
        )
        self.assertEqual(
            len(legacy_work["hindi_translation"].split("\n")), 2
        )
        arrays = curate_saloks._legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        self.assertEqual(arrays["hindi_gloss"], legacy_work["hindi_gloss"])
        self.assertEqual(arrays["english_gloss"], legacy_work["english_gloss"])
        self.assertEqual(
            arrays["hindi_line_translations"],
            legacy_work["hindi_translation"].split("\n"),
        )
        english_legacy_rows = legacy_work["english_translation"].split("\n")
        self.assertEqual(
            arrays["english_line_translations"],
            [
                " ".join(english_legacy_rows[0:2]),
                " ".join(english_legacy_rows[2:4]),
            ],
        )
        self.assertEqual(
            normalized_text(
                " ".join(arrays["english_line_translations"])
            ),
            normalized_text(legacy_work["english_translation"]),
        )
        self.assertEqual(arrays["source_heading_glosses"], [])

    def test_heading_salok_extracts_heading_gloss_and_reflows(self):
        legacy_work = self.legacy["kabir_salok_209"]
        raw_record = self.raw_by_order[209]
        migration_work = self.migration_by_uid["kabir_salok_209"]
        self.assertEqual(len(legacy_work["lines"]), 3)
        self.assertEqual(len(raw_record["lines"]), 2)
        arrays = curate_saloks._legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        self.assertEqual(
            arrays["hindi_gloss"], legacy_work["hindi_gloss"][1:]
        )
        self.assertEqual(
            arrays["english_gloss"], legacy_work["english_gloss"][1:]
        )
        self.assertEqual(
            arrays["source_heading_glosses"],
            [
                {
                    "heading_index": 0,
                    "text": "महला ५ ॥",
                    "hindi_gloss": legacy_work["hindi_gloss"][0],
                    "english_gloss": legacy_work["english_gloss"][0],
                }
            ],
        )
        for field in (
            "hindi_line_translations",
            "english_line_translations",
        ):
            self.assertEqual(len(arrays[field]), 2, field)
            legacy_field = (
                "hindi_translation"
                if field.startswith("hindi")
                else "english_translation"
            )
            self.assertEqual(
                normalized_text(" ".join(arrays[field])),
                normalized_text(legacy_work[legacy_field]),
                field,
            )

    def test_supplemental_244_heading_is_metadata_only(self):
        legacy_work = self.legacy["kabir_salok_244"]
        raw_record = self.raw_by_order[244]
        migration_work = self.migration_by_uid["kabir_salok_244"]
        self.assertEqual(raw_record["source_headings"], ["सलोक कबीर ॥"])
        self.assertEqual(len(legacy_work["lines"]), 2)
        arrays = curate_saloks._legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        self.assertEqual(arrays["source_heading_glosses"], [])
        self.assertEqual(len(arrays["hindi_gloss"]), 2)
        self.assertEqual(len(arrays["english_gloss"]), 2)
        for field in (
            "hindi_line_translations",
            "english_line_translations",
        ):
            self.assertEqual(len(arrays[field]), 2, field)

    def test_alignment_policy_covers_all_legacy_shape_variants(self):
        heading_count = 0
        four_row_english = 0
        two_row_english = 0
        three_row_english = 0
        for number in range(1, 246):
            uid = f"kabir_salok_{number}"
            legacy_work = self.legacy[uid]
            raw_record = self.raw_by_order[number]
            migration_work = self.migration_by_uid[uid]
            arrays = curate_saloks._legacy_line_arrays(
                legacy_work, raw_record, migration_work
            )
            legacy_english_rows = legacy_work["english_translation"].split(
                "\n"
            )
            if len(legacy_work["lines"]) == 3:
                heading_count += 1
                self.assertIn(number, HEADING_SALOKS)
                self.assertEqual(len(arrays["source_heading_glosses"]), 1)
            else:
                self.assertEqual(len(legacy_work["lines"]), 2)
                self.assertNotIn(number, HEADING_SALOKS)
                self.assertEqual(arrays["source_heading_glosses"], [])
            if len(legacy_english_rows) == 4:
                four_row_english += 1
            elif len(legacy_english_rows) == 2:
                two_row_english += 1
            elif len(legacy_english_rows) == 3:
                three_row_english += 1
            else:
                self.fail(
                    f"{uid}: unexpected legacy English row count "
                    f"{len(legacy_english_rows)}"
                )
            for lang, field, legacy_field in (
                ("hi", "hindi_line_translations", "hindi_translation"),
                ("en", "english_line_translations", "english_translation"),
            ):
                rows = arrays[field]
                self.assertEqual(len(rows), 2, (uid, field))
                self.assertEqual(
                    normalized_text(" ".join(rows)),
                    normalized_text(legacy_work[legacy_field]),
                    (uid, field),
                )
        self.assertEqual(heading_count, 6)
        self.assertEqual(two_row_english, 53)
        self.assertEqual(four_row_english, 186)
        self.assertEqual(three_row_english, 6)

    def test_legacy_line_arrays_rejects_invalid_content(self):
        legacy_work = self.legacy["kabir_salok_209"]
        raw_record = self.raw_by_order[209]
        migration_work = self.migration_by_uid["kabir_salok_209"]

        def assert_rejected(
            work_mutator=None,
            raw_mutator=None,
            migration_mutator=None,
        ):
            work = copy.deepcopy(legacy_work)
            raw_copy = copy.deepcopy(raw_record)
            migration_copy = copy.deepcopy(migration_work)
            if work_mutator is not None:
                work_mutator(work)
            if raw_mutator is not None:
                raw_mutator(raw_copy)
            if migration_mutator is not None:
                migration_mutator(migration_copy)
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks._legacy_line_arrays(
                    work, raw_copy, migration_copy
                )

        assert_rejected(raw_mutator=lambda r: r["lines"].append("extra"))
        assert_rejected(
            work_mutator=lambda w: w["lines"].__setitem__(1, " ")
        )
        assert_rejected(
            work_mutator=lambda w: w["hindi_gloss"].pop(),
        )
        assert_rejected(
            work_mutator=lambda w: w["english_gloss"].__setitem__(0, " "),
        )
        assert_rejected(
            work_mutator=lambda w: w.__setitem__("hindi_translation", 7),
        )
        assert_rejected(
            work_mutator=lambda w: w.__setitem__(
                "translation_hindi", w["translation_hindi"] + "x"
            ),
        )
        assert_rejected(
            work_mutator=lambda w: w.__setitem__("hindi_translation", "x"),
        )
        assert_rejected(
            raw_mutator=lambda r: r.__setitem__(
                "source_headings", ["गलत शीर्षक ॥"]
            ),
        )
        assert_rejected(
            raw_mutator=lambda r: r.__setitem__("source_headings", "not-list"),
        )
        assert_rejected(
            migration_mutator=lambda m: m["lines"].pop(),
        )

    def test_migration_line_mapping_rejects_nonretained_or_remapped(self):
        migration_work = self.migration_by_uid["kabir_salok_209"]
        raw_record = self.raw_by_order[209]
        legacy_work = self.legacy["kabir_salok_209"]
        main_sources, heading_sources = curate_saloks._migration_line_mapping(
            migration_work,
            uid="kabir_salok_209",
            raw_record=raw_record,
            legacy_work=legacy_work,
        )
        self.assertEqual(main_sources, {0: 1, 1: 2})
        self.assertEqual(heading_sources, {0: 0})

        supplement_migration = self.migration_by_uid["kabir_salok_244"]
        supplement_main, supplement_headings = (
            curate_saloks._migration_line_mapping(
                supplement_migration,
                uid="kabir_salok_244",
                raw_record=self.raw_by_order[244],
                legacy_work=self.legacy["kabir_salok_244"],
            )
        )
        self.assertEqual(supplement_main, {0: 0, 1: 1})
        self.assertEqual(supplement_headings, {})

        def assert_rejected(mutator):
            value = copy.deepcopy(migration_work)
            mutator(value)
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks._migration_line_mapping(
                    value,
                    uid="kabir_salok_209",
                    raw_record=raw_record,
                    legacy_work=legacy_work,
                )

        assert_rejected(
            lambda m: m.__setitem__("legacy_uid", "kabir_salok_210")
        )
        assert_rejected(
            lambda m: m.__setitem__("canonical_work_uid", "kabir_salok_210")
        )
        assert_rejected(
            lambda m: m.__setitem__("work_mapping_status", "superseded")
        )
        assert_rejected(
            lambda m: m.__setitem__(
                "work_metadata_status", "alias_duplicate_not_migrated"
            )
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__(
                "disposition", "structural_marker"
            )
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__("content", "blank")
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__("index", 1)
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__("targets", [])
        )
        assert_rejected(
            lambda m: m["lines"][2].__setitem__(
                "targets", ["main:sggs_salok_209:0"]
            )
        )
        assert_rejected(
            lambda m: m["lines"][1].__setitem__(
                "targets", ["main:sggs_salok_209:2"]
            )
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__(
                "targets", ["source_heading:sggs_salok_209:1"]
            )
        )
        assert_rejected(
            lambda m: m["lines"][0].__setitem__(
                "targets", ["other:sggs_salok_209:0"]
            )
        )

    def test_authored_attributions_match_raw_and_schema(self):
        attributed = {}
        for record in self.raw["records"]:
            if record.get("attribution") is not None:
                number = record["salok_number"]
                attributed[number] = record["attribution"]
        self.assertEqual(set(attributed), {212, 213, 220, 242})
        self.assertEqual(attributed, schema.OTHER_AUTHOR_SALOKS)
        self.assertEqual(
            attributed[212]["author"],
            "Nama",
        )
        self.assertEqual(
            attributed[213]["author"],
            "Nama",
        )
        self.assertEqual(
            attributed[220]["author"],
            "Guru Amar Das (Mahalla 3)",
        )
        self.assertEqual(
            attributed[242]["author"],
            "Ravidas",
        )


class CuratedSalokArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = curate_saloks.build_curated_saloks()
        cls.disk_doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_SALOKS_PATH.read_text(encoding="utf-8"))
        cls.raw_records = sorted(
            cls.raw["records"], key=lambda record: record["order"]
        )
        cls.raw_by_order = {
            record["order"]: record for record in cls.raw_records
        }
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.works = {work["uid"]: work for work in cls.doc["works"]}

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 245,
                "compositions": 245,
                "main_lines": 490,
                "canonical_works": 243,
                "supplemental_works": 2,
                "migrated_legacy_works": 245,
                "authored_new_works": 0,
                "attributed_works": 4,
                "source_headings": 7,
                "notes": 1,
                "variants": 0,
                "hindi_gloss_lines": 490,
                "english_gloss_lines": 490,
                "hindi_line_translation_lines": 490,
                "english_line_translation_lines": 490,
            },
        )
        self.assertEqual(self.disk_doc, self.doc)

    def test_work_inventory_order_provenance_and_raw_alignment(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 245)
        total_lines = 0
        canonical_lines = 0
        supplemental_lines = 0
        line_field_totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for expected_order, (work, raw_record) in enumerate(
            zip(works, self.raw_records), start=1
        ):
            uid = f"kabir_salok_{expected_order}"
            is_supplemental = expected_order > 243
            expected_scope = (
                "supplemental_sggs_appendix"
                if is_supplemental
                else "canonical_core"
            )
            expected_composition_id = (
                f"sggs_salok_supplement_{expected_order - 243}"
                if is_supplemental
                else f"sggs_salok_{expected_order}"
            )
            self.assertEqual(work["uid"], uid)
            self.assertEqual(work["genre"], "salok")
            self.assertEqual(work["scope"], expected_scope)
            self.assertEqual(work["canonical_order"], expected_order)
            self.assertEqual(work["content_origin"], "legacy_migrated")
            self.assertEqual(work["sources"], raw_record["sources"])
            self.assertEqual(work["sources"][0]["collection"], (
                "sggs_salok_supplement"
                if is_supplemental
                else "sggs_salok"
            ))
            self.assertEqual(work["lines"], raw_record["lines"])
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)
            for field in curate_saloks.PRESERVED_LEGACY_METADATA_FIELDS:
                self.assertEqual(
                    work[field], self.legacy[uid][field], (uid, field)
                )
            self.assertEqual(len(work["compositions"]), 1)
            composition = work["compositions"][0]
            self.assertEqual(
                composition["composition_id"], expected_composition_id
            )
            self.assertEqual(composition["order"], expected_order)
            self.assertEqual(composition["title"], self.legacy[uid]["title"])
            self.assertEqual(
                composition["source_ref"], raw_record["source_ref"]
            )
            self.assertEqual(composition["sources"], raw_record["sources"])
            self.assertEqual(
                composition["source_headings"],
                raw_record["source_headings"],
            )
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertEqual(len(work["lines"]), 2)
            total_lines += len(work["lines"])
            if is_supplemental:
                supplemental_lines += len(work["lines"])
            else:
                canonical_lines += len(work["lines"])
            for field in LINE_CONTENT_FIELDS:
                values = composition[field]
                self.assertEqual(len(values), len(work["lines"]), (uid, field))
                self.assertTrue(
                    all(
                        isinstance(value, str) and value.strip()
                        for value in values
                    ),
                    (uid, field),
                )
                line_field_totals[field] += len(values)
        self.assertEqual(total_lines, 490)
        self.assertEqual(canonical_lines, 486)
        self.assertEqual(supplemental_lines, 4)
        self.assertEqual(
            line_field_totals,
            {field: 490 for field in LINE_CONTENT_FIELDS},
        )
        compositions = [
            work["compositions"][0] for work in works
        ]
        self.assertEqual(
            len({composition["composition_id"] for composition in compositions}),
            245,
        )
        self.assertEqual(
            {
                composition["composition_id"]
                for composition in compositions[:243]
            },
            {f"sggs_salok_{number}" for number in range(1, 244)},
        )
        self.assertEqual(
            [
                composition["composition_id"]
                for composition in compositions[243:]
            ],
            ["sggs_salok_supplement_1", "sggs_salok_supplement_2"],
        )

    def test_all_245_migrated_legacy_saloks_preserve_metadata_and_content(self):
        legacy_saloks = {
            uid: work
            for uid, work in self.legacy.items()
            if work.get("genre") == "salok"
        }
        self.assertEqual(len(legacy_saloks), 245)
        self.assertEqual(set(self.works), set(legacy_saloks))
        migrated_lines = 0
        legacy_heading_rows = 0
        for uid, legacy_work in sorted(legacy_saloks.items()):
            work = self.works[uid]
            number = legacy_work["id"]
            raw_record = self.raw_by_order[number]
            for field in curate_saloks.PRESERVED_LEGACY_METADATA_FIELDS:
                self.assertEqual(work[field], legacy_work[field], (uid, field))
            composition = work["compositions"][0]
            self.assertEqual(composition["lines"], raw_record["lines"], uid)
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
            if len(legacy_work["lines"]) == 3:
                self.assertIn(number, HEADING_SALOKS)
                legacy_heading_rows += 1
                self.assertEqual(
                    legacy_work["lines"][0],
                    raw_record["source_headings"][0],
                )
                self.assertEqual(
                    composition["hindi_gloss"],
                    legacy_work["hindi_gloss"][1:],
                    uid,
                )
                self.assertEqual(
                    composition["english_gloss"],
                    legacy_work["english_gloss"][1:],
                    uid,
                )
                self.assertEqual(
                    composition["source_heading_glosses"],
                    [
                        {
                            "heading_index": 0,
                            "text": raw_record["source_headings"][0],
                            "hindi_gloss": legacy_work["hindi_gloss"][0],
                            "english_gloss": legacy_work["english_gloss"][0],
                        }
                    ],
                    uid,
                )
            else:
                self.assertNotIn(number, HEADING_SALOKS)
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
                self.assertNotIn("source_heading_glosses", composition)
            for field, legacy_field in (
                ("hindi_line_translations", "hindi_translation"),
                ("english_line_translations", "english_translation"),
            ):
                self.assertEqual(len(composition[field]), 2, (uid, field))
                self.assertEqual(
                    normalized_text(" ".join(composition[field])),
                    normalized_text(legacy_work[legacy_field]),
                    (uid, field),
                )
            migrated_lines += len(work["lines"])
        self.assertEqual(migrated_lines, 490)
        self.assertEqual(legacy_heading_rows, 6)

    def test_source_headings_attributions_and_supplemental_note(self):
        heading_owners = {}
        heading_gloss_owners = []
        attributed_owners = {}
        note_owners = []
        for work in self.doc["works"]:
            uid = work["uid"]
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            composition = work["compositions"][0]
            number = work["canonical_order"]
            if composition["source_headings"]:
                heading_owners[number] = composition["source_headings"]
            self.assertEqual(
                composition["source_headings"],
                self.raw_by_order[number]["source_headings"],
            )
            if composition.get("source_heading_glosses"):
                heading_gloss_owners.append(number)
            self.assertEqual(
                "source_heading_glosses" in composition,
                number in HEADING_SALOKS,
                uid,
            )
            if work.get("attribution") is not None:
                attributed_owners[number] = (
                    work["attribution"],
                    composition["attribution"],
                )
            else:
                self.assertNotIn("attribution", composition)
            notes = composition.get("notes", [])
            self.assertNotIn("variants", composition)
            if notes:
                note_owners.append((uid, notes))
        self.assertEqual(heading_owners, EXPECTED_SOURCE_HEADINGS)
        self.assertEqual(heading_gloss_owners, list(HEADING_SALOKS))
        self.assertEqual(
            set(attributed_owners), {212, 213, 220, 242}
        )
        for number, (work_attribution, composition_attribution) in (
            attributed_owners.items()
        ):
            self.assertEqual(
                work_attribution,
                schema.OTHER_AUTHOR_SALOKS[number],
                number,
            )
            self.assertEqual(
                composition_attribution,
                schema.OTHER_AUTHOR_SALOKS[number],
                number,
            )
            self.assertEqual(
                work_attribution,
                self.raw_by_order[number]["attribution"],
                number,
            )
        self.assertEqual(
            note_owners,
            [
                (
                    "kabir_salok_245",
                    [
                        {
                            "kind": "source_note",
                            "text": (
                                "(नोट=ये सभी सलोक/श्लोक गुरू ग्रंथ साहब "
                                "में शामिल हैं)"
                            ),
                            "source_ref": (
                                "HindiSalokBhagatKabir.html#note-498"
                            ),
                        }
                    ],
                )
            ],
        )
        self.assertEqual(
            self.works["kabir_salok_244"]["scope"],
            "supplemental_sggs_appendix",
        )
        self.assertEqual(
            self.works["kabir_salok_245"]["scope"],
            "supplemental_sggs_appendix",
        )
        self.assertEqual(
            self.works["kabir_salok_244"]["compositions"][0][
                "source_headings"
            ],
            ["सलोक कबीर ॥"],
        )

    def test_all_line_and_heading_content_passes_quality_gates(self):
        def check_line(uid, field, text):
            lang = "hi" if field.startswith("hindi") else "en"
            placeholder = (
                AUDIT.GLOSS_PLACEHOLDER_EN
                if lang == "en"
                else AUDIT.GLOSS_PLACEHOLDER_HI
            )
            self.assertEqual(
                placeholder.findall(text), [], (uid, field)
            )
            if lang == "en":
                self.assertIsNone(
                    AUDIT.DEVANAGARI_RE.search(text),
                    (uid, field),
                )
                self.assertIsNotNone(
                    AUDIT.LATIN_RE.search(text),
                    (uid, field),
                )
            if field in ("hindi_gloss", "english_gloss"):
                self.assertFalse(
                    AUDIT.has_circular_definition(
                        text, lang, placeholder
                    ),
                    (uid, field),
                )

        for uid, work in self.works.items():
            composition = work["compositions"][0]
            for index in range(len(composition["lines"])):
                for field in LINE_CONTENT_FIELDS:
                    check_line(
                        uid,
                        field,
                        composition[field][index],
                    )
            for heading_gloss in composition.get(
                "source_heading_glosses", []
            ):
                check_line(
                    uid,
                    "hindi_gloss",
                    heading_gloss["hindi_gloss"],
                )
                check_line(
                    uid,
                    "english_gloss",
                    heading_gloss["english_gloss"],
                )

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_saloks.serialize_curated_saloks(self.doc)
        second_doc = curate_saloks.build_curated_saloks()
        second = curate_saloks.serialize_curated_saloks(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_saloks.CuratedSalokError):
                curate_saloks.validate_curated_saloks(document)

        def work(document, number):
            return document["works"][number - 1]

        def comp(document, number):
            return work(document, number)["compositions"][0]

        def reorder_summary(document):
            document["summary"] = dict(
                reversed(list(document["summary"].items()))
            )

        def make_snapshot_extra(document):
            document["source_snapshot"]["legacy"]["extra"] = 1

        def add_line_content_to_work(document):
            w = work(document, 1)
            w["hindi_gloss"] = list(comp(document, 1)["hindi_gloss"])

        def add_work_notes(document):
            work(document, 1)["notes"] = [
                {
                    "kind": "note",
                    "text": "extra note",
                    "source_ref": "test#1",
                }
            ]

        def add_composition_variant(document):
            comp(document, 1)["variants"] = [
                {
                    "kind": "other",
                    "text": "extra variant",
                    "source_ref": "test#1",
                }
            ]

        def add_composition_note(document):
            comp(document, 1)["notes"] = [
                {
                    "kind": "note",
                    "text": "extra note",
                    "source_ref": "test#1",
                }
            ]

        def duplicate_composition(document):
            composition = comp(document, 1)
            extra = copy.deepcopy(composition)
            extra["composition_id"] = "sggs_salok_1_extra"
            extra["order"] = 2
            work(document, 1)["compositions"].append(extra)

        def change_line(number, index, field, value):
            def mutator(document):
                comp(document, number)[field][index] = value

            return mutator

        def add_heading_gloss(document):
            comp(document, 1)["source_heading_glosses"] = copy.deepcopy(
                comp(document, 209)["source_heading_glosses"]
            )

        def remove_heading_gloss(document):
            comp(document, 209).pop("source_heading_glosses")

        def change_heading_gloss(document):
            comp(document, 209)["source_heading_glosses"][0][
                "english_gloss"
            ] = "changed"

        def blank_heading_gloss(document):
            comp(document, 209)["source_heading_glosses"][0][
                "hindi_gloss"
            ] = "   "

        def devanagari_heading_gloss(document):
            comp(document, 209)["source_heading_glosses"][0][
                "english_gloss"
            ] = "महला (Mahalla)"

        def change_attribution(document, number):
            work(document, number)["attribution"]["author"] = "Someone"

        def change_comp_attribution(document, number):
            comp(document, number)["attribution"]["author"] = "Someone"

        def remove_work_attribution(document, number):
            work(document, number).pop("attribution")

        def remove_comp_attribution(document, number):
            comp(document, number).pop("attribution")

        def add_attribution(document):
            work(document, 1)["attribution"] = copy.deepcopy(
                work(document, 212)["attribution"]
            )

        cases = {
            "top_extra_key": lambda d: d.__setitem__("extra", 1),
            "schema_version": lambda d: d.__setitem__("schema_version", "9"),
            "generator": lambda d: d.__setitem__("generator", "other"),
            "genre": lambda d: d.__setitem__("genre", "shabad"),
            "snapshot_not_object": lambda d: d.__setitem__(
                "source_snapshot", []
            ),
            "snapshot_extra_key": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_extra": make_snapshot_extra,
            "snapshot_legacy_not_object": lambda d: d[
                "source_snapshot"
            ].__setitem__("legacy", []),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_legacy_works": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("works", 244),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("lines", 495),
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
            "works_not_list": lambda d: d.__setitem__("works", {}),
            "works_count": lambda d: d["works"].pop(),
            "works_order_swap": lambda d: d["works"].__setitem__(
                slice(0, 2), d["works"][1::-1]
            ),
            "uid_mismatch": lambda d: work(d, 1).__setitem__(
                "uid", "kabir_salok_99"
            ),
            "canonical_order_mismatch": lambda d: work(d, 1).__setitem__(
                "canonical_order", 99
            ),
            "genre_mismatch": lambda d: work(d, 1).__setitem__(
                "genre", "shabad"
            ),
            "scope_mismatch": lambda d: work(d, 1).__setitem__(
                "scope", "supplemental_popular"
            ),
            "supplement_scope_as_core": lambda d: work(d, 244).__setitem__(
                "scope", "canonical_core"
            ),
            "canonical_scope_as_supplement": lambda d: work(
                d, 243
            ).__setitem__("scope", "supplemental_sggs_appendix"),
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
            "tags_blank_item": lambda d: work(d, 1).__setitem__(
                "tags", [""]
            ),
            "tags_changed": lambda d: work(d, 1)["tags"].append("extra"),
            "line_content_on_work": add_line_content_to_work,
            "composition_missing": lambda d: work(d, 1).__setitem__(
                "compositions", []
            ),
            "composition_duplicate": duplicate_composition,
            "composition_extra_key": lambda d: comp(d, 1).__setitem__(
                "extra", 1
            ),
            "composition_missing_key": lambda d: comp(d, 1).pop(
                "source_headings"
            ),
            "composition_id": lambda d: comp(d, 1).__setitem__(
                "composition_id", "sggs_salok_2"
            ),
            "composition_order": lambda d: comp(d, 1).__setitem__(
                "order", 2
            ),
            "composition_title": lambda d: comp(d, 1).__setitem__(
                "title", "other title"
            ),
            "composition_source_ref": lambda d: comp(d, 1).__setitem__(
                "source_ref", "other.html#1"
            ),
            "composition_sources": lambda d: comp(d, 1).__setitem__(
                "sources", []
            ),
            "work_sources": lambda d: work(d, 1).__setitem__("sources", []),
            "work_lines_changed": lambda d: work(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "composition_lines_changed": lambda d: comp(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "source_headings_changed": lambda d: comp(d, 209).__setitem__(
                "source_headings", []
            ),
            "source_heading_gloss_missing": remove_heading_gloss,
            "source_heading_gloss_added": add_heading_gloss,
            "source_heading_gloss_changed": change_heading_gloss,
            "source_heading_gloss_blank": blank_heading_gloss,
            "source_heading_gloss_devanagari": devanagari_heading_gloss,
            "work_notes_added": add_work_notes,
            "composition_variant_added": add_composition_variant,
            "composition_note_added": add_composition_note,
            "note_245_removed": lambda d: comp(d, 245).pop("notes"),
            "note_245_changed": lambda d: comp(d, 245)["notes"][0].__setitem__(
                "text", "changed note"
            ),
            "note_245_kind_changed": lambda d: comp(d, 245)["notes"][
                0
            ].__setitem__("kind", "note"),
            "attribution_212_changed": lambda d: change_attribution(
                d, 212
            ),
            "attribution_213_changed": lambda d: change_attribution(
                d, 213
            ),
            "attribution_220_changed": lambda d: change_attribution(
                d, 220
            ),
            "attribution_242_changed": lambda d: change_attribution(
                d, 242
            ),
            "comp_attribution_212_changed": lambda d: change_comp_attribution(
                d, 212
            ),
            "attribution_212_work_removed": lambda d: remove_work_attribution(
                d, 212
            ),
            "attribution_212_comp_removed": lambda d: remove_comp_attribution(
                d, 212
            ),
            "attribution_added_to_1": add_attribution,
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
            "summary_works": lambda d: d["summary"].__setitem__(
                "works", 244
            ),
            "summary_canonical": lambda d: d["summary"].__setitem__(
                "canonical_works", 244
            ),
            "summary_supplemental": lambda d: d["summary"].__setitem__(
                "supplemental_works", 1
            ),
            "summary_source_headings": lambda d: d["summary"].__setitem__(
                "source_headings", 6
            ),
            "summary_attributed": lambda d: d["summary"].__setitem__(
                "attributed_works", 3
            ),
            "summary_notes": lambda d: d["summary"].__setitem__("notes", 0),
            "summary_variants": lambda d: d["summary"].__setitem__(
                "variants", 1
            ),
            "summary_keys_missing": lambda d: d["summary"].pop(
                "english_line_translation_lines"
            ),
            "summary_keys_reordered": reorder_summary,
            "summary_extra": lambda d: d["summary"].__setitem__("extra", 1),
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)


class CuratedSalokCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_saloks.main(["--check"]), 0)
        self.assertIn("Curated saloks: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_saloks.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "saloks.json"
            with mock.patch.object(
                curate_saloks, "OUTPUT_PATH", output_path
            ):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_saloks.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_saloks.main([]), 0)
                self.assertIn("Curated saloks: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_saloks.serialize_curated_saloks(
                        curate_saloks.build_curated_saloks()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_saloks.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_saloks.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/curate_saloks.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_saloks",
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
            self.assertIn("Curated saloks: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
