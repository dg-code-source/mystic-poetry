# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.2 curated Shabad content."""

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
from scripts.kabir.canonical import curate_shabads  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
RAW_SHABADS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_shabads.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "shabads.json"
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


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CuratedShabadSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_SHABADS_PATH.read_text(encoding="utf-8"))
        cls.raw_by_number = {
            record["shabad_number"]: record for record in cls.raw["records"]
        }

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw, snapshot = (
            curate_shabads._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(len(migration["works"]), 562)
        self.assertEqual(raw, self.raw)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_shabads.LEGACY_BASELINE_SHA256,
                    "works": 149,
                    "lines": 1678,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_shabads.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "sggs_shabad",
                        "path": (
                            "data/kabir/canonical/raw/sggs_shabads.json"
                        ),
                        "sha256": curate_shabads.RAW_SHABADS_SHA256,
                    }
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH), curate_shabads.LEGACY_BASELINE_SHA256
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_shabads.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_SHABADS_PATH), curate_shabads.RAW_SHABADS_SHA256
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_migration_and_raw_pin_mismatch(self):
        with mock.patch.object(
            curate_shabads, "MIGRATION_MAP_SHA256", "0" * 64
        ):
            with self.assertRaises(curate_shabads.CuratedShabadError):
                curate_shabads._load_and_verify_sources()
        with mock.patch.object(curate_shabads, "RAW_SHABADS_SHA256", "0" * 64):
            with self.assertRaises(curate_shabads.CuratedShabadError):
                curate_shabads._load_and_verify_sources()

    def test_legacy_line_arrays_requires_aligned_nonempty_content(self):
        legacy_work = self.legacy["kabir_shabad_1"]
        raw_record = self.raw_by_number[1]
        arrays = curate_shabads._legacy_line_arrays(legacy_work, raw_record)
        self.assertEqual(arrays["hindi_gloss"], legacy_work["hindi_gloss"])
        self.assertEqual(arrays["english_gloss"], legacy_work["english_gloss"])
        self.assertEqual(
            arrays["hindi_line_translations"],
            legacy_work["hindi_translation"].split("\n"),
        )
        self.assertEqual(
            arrays["english_line_translations"],
            legacy_work["english_translation"].split("\n"),
        )

        def assert_rejected(work_mutator=None, raw_mutator=None):
            work = copy.deepcopy(legacy_work)
            raw_copy = copy.deepcopy(raw_record)
            if work_mutator is not None:
                work_mutator(work)
            if raw_mutator is not None:
                raw_mutator(raw_copy)
            with self.assertRaises(curate_shabads.CuratedShabadError):
                curate_shabads._legacy_line_arrays(work, raw_copy)

        assert_rejected(raw_mutator=lambda r: r["lines"].append("extra"))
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
                "english_translation", w["english_translation"] + "\nextra"
            ),
        )
        assert_rejected(
            work_mutator=lambda w: w.__setitem__("english_translation", "\n".join([""] + w["english_translation"].split("\n")[1:])),
        )

    def test_authored_line_arrays_requires_11_aligned_nonempty_values(self):
        raw_record = self.raw_by_number[26]
        arrays = curate_shabads._authored_line_arrays(raw_record)
        self.assertEqual(len(arrays["hindi_gloss"]), 11)
        self.assertIsNot(
            arrays["hindi_gloss"], curate_shabads.AUTHORED_SHABAD_26["hindi_gloss"]
        )
        for field in LINE_CONTENT_FIELDS:
            self.assertEqual(arrays[field], list(curate_shabads.AUTHORED_SHABAD_26[field]))

        def assert_rejected(field, mutator):
            source = copy.deepcopy(dict(curate_shabads.AUTHORED_SHABAD_26))
            mutator(source[field])
            with mock.patch.object(curate_shabads, "AUTHORED_SHABAD_26", source):
                with self.assertRaises(curate_shabads.CuratedShabadError):
                    curate_shabads._authored_line_arrays(raw_record)

        for field in LINE_CONTENT_FIELDS:
            assert_rejected(field, lambda values: values.pop())
            assert_rejected(field, lambda values: values.__setitem__(0, ""))
            assert_rejected(field, lambda values: values.__setitem__(0, 12))

    def test_migration_entry_validation_rejects_nonretained_or_remapped(self):
        map_doc = json.loads(MIGRATION_MAP_PATH.read_text(encoding="utf-8"))
        migration_work = next(
            item
            for item in map_doc["works"]
            if item["legacy_uid"] == "kabir_shabad_1"
        )
        raw_record = self.raw_by_number[1]
        curate_shabads._validate_migration_entry(
            migration_work, uid="kabir_shabad_1", raw_record=raw_record
        )

        def assert_rejected(mutator):
            value = copy.deepcopy(migration_work)
            mutator(value)
            with self.assertRaises(curate_shabads.CuratedShabadError):
                curate_shabads._validate_migration_entry(
                    value, uid="kabir_shabad_1", raw_record=raw_record
                )

        assert_rejected(
            lambda w: w.__setitem__("legacy_uid", "kabir_shabad_2")
        )
        assert_rejected(
            lambda w: w.__setitem__("canonical_work_uid", "kabir_shabad_2")
        )
        assert_rejected(
            lambda w: w.__setitem__("work_mapping_status", "superseded")
        )
        assert_rejected(
            lambda w: w.__setitem__(
                "work_metadata_status", "alias_duplicate_not_migrated"
            )
        )
        assert_rejected(lambda w: w["lines"].pop())
        assert_rejected(
            lambda w: w["lines"][0].__setitem__("index", 1)
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__(
                "disposition", "structural_marker"
            )
        )
        assert_rejected(
            lambda w: w["lines"][0].__setitem__(
                "targets", ["main:sggs_shabad_1:1"]
            )
        )


class CuratedShabadArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = curate_shabads.build_curated_shabads()
        cls.disk_doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_SHABADS_PATH.read_text(encoding="utf-8"))
        cls.raw_records = sorted(
            cls.raw["records"], key=lambda record: record["shabad_number"]
        )
        cls.raw_by_number = {
            record["shabad_number"]: record
            for record in cls.raw_records
        }
        cls.works = {work["uid"]: work for work in cls.doc["works"]}

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 150,
                "compositions": 150,
                "main_lines": 1689,
                "migrated_legacy_works": 149,
                "authored_new_works": 1,
                "notes": 1,
                "variants": 0,
                "hindi_gloss_lines": 1689,
                "english_gloss_lines": 1689,
                "hindi_line_translation_lines": 1689,
                "english_line_translation_lines": 1689,
            },
        )
        self.assertEqual(self.disk_doc, self.doc)

    def test_work_inventory_order_provenance_and_raw_alignment(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 150)
        total_lines = 0
        line_field_totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for expected_order, (work, raw_record) in enumerate(
            zip(works, self.raw_records), start=1
        ):
            uid = f"kabir_shabad_{expected_order}"
            self.assertEqual(work["uid"], uid)
            self.assertEqual(work["genre"], "shabad")
            self.assertEqual(work["scope"], "canonical_core")
            self.assertEqual(work["canonical_order"], expected_order)
            self.assertTrue(work["title"].startswith(f"शब्द {expected_order}: "))
            self.assertEqual(work["sources"], raw_record["sources"])
            self.assertEqual(work["lines"], raw_record["lines"])
            if expected_order == 26:
                self.assertEqual(work["content_origin"], "new_authored")
                self.assertEqual(work["first_line"], raw_record["lines"][0])
            else:
                self.assertEqual(work["content_origin"], "legacy_migrated")
                self.assertEqual(
                    work["first_line"],
                    self.legacy[uid]["first_line"],
                )
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)

            compositions = work["compositions"]
            self.assertEqual(len(compositions), 1)
            composition = compositions[0]
            self.assertEqual(
                composition["composition_id"], f"sggs_shabad_{expected_order}"
            )
            self.assertEqual(composition["order"], expected_order)
            self.assertEqual(composition["title"], raw_record["title"])
            self.assertEqual(
                composition["source_ref"], raw_record["source_ref"]
            )
            self.assertEqual(composition["sources"], raw_record["sources"])
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertEqual(len(work["lines"]), len(raw_record["lines"]))
            self.assertGreater(len(work["lines"]), 0)
            total_lines += len(work["lines"])
            for field in LINE_CONTENT_FIELDS:
                values = composition[field]
                self.assertEqual(len(values), len(work["lines"]), (uid, field))
                self.assertTrue(
                    all(isinstance(value, str) and value.strip() for value in values),
                    (uid, field),
                )
                line_field_totals[field] += len(values)
        self.assertEqual(total_lines, 1689)
        self.assertEqual(
            line_field_totals,
            {field: 1689 for field in LINE_CONTENT_FIELDS},
        )

    def test_all_149_migrated_legacy_shabads_preserve_metadata_and_content(self):
        legacy_shabads = {
            uid: work
            for uid, work in self.legacy.items()
            if work.get("genre") == "shabad"
        }
        self.assertEqual(len(legacy_shabads), 149)
        self.assertNotIn("kabir_shabad_26", legacy_shabads)
        migrated_uids = {
            uid
            for uid, work in self.works.items()
            if work["content_origin"] == "legacy_migrated"
        }
        self.assertEqual(migrated_uids, set(legacy_shabads))

        migrated_lines = 0
        for uid, legacy_work in sorted(legacy_shabads.items()):
            work = self.works[uid]
            number = legacy_work["id"]
            raw_record = self.raw_by_number[number]
            for field in (
                "title",
                "theme",
                "theme_en",
                "first_line",
                "commentary",
                "tags",
            ):
                self.assertEqual(work[field], legacy_work[field], (uid, field))
            composition = work["compositions"][0]
            self.assertEqual(
                composition["lines"], raw_record["lines"], uid
            )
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
                composition["hindi_line_translations"],
                legacy_work["hindi_translation"].split("\n"),
                uid,
            )
            self.assertEqual(
                composition["english_line_translations"],
                legacy_work["english_translation"].split("\n"),
                uid,
            )
            self.assertEqual(
                "\n".join(composition["hindi_line_translations"]),
                legacy_work["hindi_translation"],
                uid,
            )
            self.assertEqual(
                "\n".join(composition["english_line_translations"]),
                legacy_work["english_translation"],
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
                len(composition["lines"]),
                len(legacy_work["lines"]),
                uid,
            )
            migrated_lines += len(composition["lines"])
        self.assertEqual(migrated_lines, 1678)

    def test_authored_shabad_26_is_complete_and_line_aligned(self):
        legacy = self.legacy
        self.assertNotIn("kabir_shabad_26", legacy)
        work = self.works["kabir_shabad_26"]
        raw_record = self.raw_by_number[26]
        self.assertEqual(work["title"], "शब्द 26: " + raw_record["title"])
        self.assertEqual(work["content_origin"], "new_authored")
        self.assertEqual(work["lines"], raw_record["lines"])
        self.assertEqual(len(work["lines"]), 11)
        self.assertEqual(work["first_line"], raw_record["lines"][0])
        self.assertEqual(
            work["tags"],
            [
                "Sant Kabir",
                "Nirguna Bhakti",
                "Shabad",
                "Sri Guru Granth Sahib",
                "Raga",
            ],
        )
        for field in ("title", "theme", "theme_en", "commentary"):
            self.assertIsInstance(work[field], str)
            self.assertTrue(work[field].strip())
        for field in LINE_CONTENT_FIELDS:
            self.assertEqual(
                work["compositions"][0][field],
                list(curate_shabads.AUTHORED_SHABAD_26[field]),
                field,
            )
            self.assertEqual(len(work["compositions"][0][field]), 11, field)
        composition = work["compositions"][0]
        self.assertIn(
            "three and a half",
            composition["english_line_translations"][0],
        )
        self.assertNotIn(
            "one and a half",
            composition["english_line_translations"][0],
        )
        self.assertIn("साढ़े तीन", composition["hindi_line_translations"][0])
        self.assertIn("11 पंक्तियाँ", work["commentary"])
        self.assertIn("सतगुरु", work["commentary"])

    def test_notes_variants_and_shabad_150_source_note(self):
        note_owners = []
        for work in self.doc["works"]:
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            for composition in work["compositions"]:
                self.assertNotIn("variants", composition)
                notes = composition.get("notes", [])
                if notes:
                    note_owners.append((work["uid"], notes))
        self.assertEqual(note_owners, [("kabir_shabad_150", self.raw_by_number[150]["notes"])])
        self.assertEqual(
            note_owners[0][1],
            [
                {
                    "kind": "source_note",
                    "text": "(नोट=ये सभी पद/शब्द गुरू ग्रंथ साहब में शामिल हैं)",
                    "source_ref": "HindiShabadBhagatKabir.html#150",
                }
            ],
        )
        self.assertEqual(len(self.works["kabir_shabad_150"]["lines"]), 10)

    def test_all_line_content_passes_placeholder_script_and_circular_gates(self):
        for uid, work in self.works.items():
            composition = work["compositions"][0]
            for index in range(len(composition["lines"])):
                for field in LINE_CONTENT_FIELDS:
                    text = composition[field][index]
                    lang = "hi" if field.startswith("hindi") else "en"
                    placeholder = (
                        AUDIT.GLOSS_PLACEHOLDER_EN
                        if lang == "en"
                        else AUDIT.GLOSS_PLACEHOLDER_HI
                    )
                    self.assertEqual(
                        placeholder.findall(text), [], (uid, index, field)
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

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_shabads.serialize_curated_shabads(self.doc)
        second_doc = curate_shabads.build_curated_shabads()
        second = curate_shabads.serialize_curated_shabads(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_shabads.CuratedShabadError):
                curate_shabads.validate_curated_shabads(document)

        def work_26(document):
            return document["works"][25]

        def comp_26(document):
            return work_26(document)["compositions"][0]

        def reorder_summary(document):
            document["summary"] = dict(
                reversed(list(document["summary"].items()))
            )

        def make_summary_extra(document):
            document["summary"]["extra"] = 1

        def make_snapshot_legacy_extra(document):
            document["source_snapshot"]["legacy"]["extra"] = 1

        def make_snapshot_migration_extra(document):
            document["source_snapshot"]["migration_map"]["extra"] = 1

        def make_snapshot_migration_list(document):
            document["source_snapshot"]["migration_map"] = []

        def make_raw_snapshot_extra(document):
            document["source_snapshot"]["raw"][0]["extra"] = "x"

        def make_raw_snapshot_not_dict(document):
            document["source_snapshot"]["raw"][0] = []

        def add_line_content_to_work(document):
            work = document["works"][0]
            work["hindi_gloss"] = list(work["compositions"][0]["hindi_gloss"])

        def add_work_notes(document):
            document["works"][0]["notes"] = [
                {
                    "kind": "note",
                    "text": "extra note",
                    "source_ref": "test#1",
                }
            ]

        def add_composition_variant(document):
            document["works"][0]["compositions"][0]["variants"] = [
                {
                    "kind": "other",
                    "text": "extra variant",
                    "source_ref": "test#1",
                }
            ]

        def add_composition_note(document):
            document["works"][0]["compositions"][0]["notes"] = [
                {
                    "kind": "note",
                    "text": "extra note",
                    "source_ref": "test#1",
                }
            ]

        def duplicate_composition(document):
            composition = document["works"][0]["compositions"][0]
            extra = copy.deepcopy(composition)
            extra["composition_id"] = "sggs_shabad_1_extra"
            extra["order"] = 2
            document["works"][0]["compositions"].append(extra)

        def set_gloss_blank(document):
            comp_26(document)["hindi_gloss"][0] = "   "

        def set_english_gloss_devanagari(document):
            comp_26(document)["english_gloss"][0] = "कबीर (Kabir)"

        def set_english_translation_devanagari(document):
            comp_26(document)["english_line_translations"][0] = "कबीर"

        def set_english_no_latin(document):
            comp_26(document)["english_gloss"][0] = "12345 !!!"

        def set_hindi_placeholder(document):
            comp_26(document)["hindi_gloss"][0] = "संदर्भ-अर्थ"

        def set_english_placeholder(document):
            comp_26(document)["english_gloss"][0] = "term: placeholder"

        def set_hindi_translation_placeholder(document):
            comp_26(document)["hindi_line_translations"][0] = "term: placeholder"

        def set_english_translation_placeholder(document):
            comp_26(document)["english_line_translations"][0] = (
                "spiritual sense"
            )

        def set_hindi_circular(document):
            comp_26(document)["hindi_gloss"][3] = "संत (संत)"

        def set_english_circular(document):
            comp_26(document)["english_gloss"][3] = "saint (saint)"

        def change_line(work_number, index, field, value):
            def mutator(document):
                document["works"][work_number - 1]["compositions"][0][field][
                    index
                ] = value

            return mutator

        def change_authored_origin_to_migrated(document):
            work_26(document)["content_origin"] = "legacy_migrated"

        def change_migrated_origin_to_authored(document):
            document["works"][0]["content_origin"] = "new_authored"

        cases = {
            "top_extra_key": lambda d: d.__setitem__("extra", 1),
            "schema_version": lambda d: d.__setitem__("schema_version", "9"),
            "generator": lambda d: d.__setitem__("generator", "other"),
            "genre": lambda d: d.__setitem__("genre", "salok"),
            "snapshot_not_object": lambda d: d.__setitem__(
                "source_snapshot", []
            ),
            "snapshot_extra_key": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_extra": make_snapshot_legacy_extra,
            "snapshot_legacy_not_object": lambda d: d["source_snapshot"].__setitem__(
                "legacy", []
            ),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"]["legacy"].__setitem__(
                "sha256", "0" * 64
            ),
            "snapshot_legacy_works": lambda d: d["source_snapshot"]["legacy"].__setitem__(
                "works", 148
            ),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"]["legacy"].__setitem__(
                "lines", 1677
            ),
            "snapshot_migration_extra": make_snapshot_migration_extra,
            "snapshot_migration_not_object": make_snapshot_migration_list,
            "snapshot_migration_hash": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_migration_path": lambda d: d["source_snapshot"][
                "migration_map"
            ].__setitem__("path", "other.json"),
            "snapshot_raw_extra": make_raw_snapshot_extra,
            "snapshot_raw_not_object": make_raw_snapshot_not_dict,
            "snapshot_raw_empty": lambda d: d["source_snapshot"]["raw"].pop(),
            "snapshot_raw_hash": lambda d: d["source_snapshot"]["raw"][0].__setitem__(
                "sha256", "0" * 64
            ),
            "works_not_list": lambda d: d.__setitem__("works", {}),
            "works_count": lambda d: d["works"].pop(),
            "works_order_swap": lambda d: d["works"].__setitem__(
                slice(0, 2), d["works"][1::-1]
            ),
            "uid_mismatch": lambda d: d["works"][0].__setitem__(
                "uid", "kabir_shabad_99"
            ),
            "canonical_order_mismatch": lambda d: d["works"][0].__setitem__(
                "canonical_order", 99
            ),
            "genre_mismatch": lambda d: d["works"][0].__setitem__(
                "genre", "salok"
            ),
            "scope_mismatch": lambda d: d["works"][0].__setitem__(
                "scope", "supplemental_popular"
            ),
            "origin_invalid": lambda d: d["works"][0].__setitem__(
                "content_origin", "bogus"
            ),
            "title_prefix": lambda d: d["works"][0].__setitem__(
                "title", "शीर्षक"
            ),
            "theme_empty": lambda d: d["works"][0].__setitem__("theme", ""),
            "commentary_empty": lambda d: d["works"][0].__setitem__(
                "commentary", " "
            ),
            "tags_empty": lambda d: d["works"][0].__setitem__("tags", []),
            "tags_blank_item": lambda d: d["works"][0].__setitem__(
                "tags", [""]
            ),
            "line_content_on_work": add_line_content_to_work,
            "composition_missing": lambda d: d["works"][0].__setitem__(
                "compositions", []
            ),
            "composition_duplicate": duplicate_composition,
            "composition_id": lambda d: d["works"][0]["compositions"][0].__setitem__(
                "composition_id", "sggs_shabad_2"
            ),
            "composition_order": lambda d: d["works"][0]["compositions"][0].__setitem__(
                "order", 2
            ),
            "composition_title": lambda d: d["works"][0]["compositions"][0].__setitem__(
                "title", "other title"
            ),
            "composition_source_ref": lambda d: d["works"][0]["compositions"][
                0
            ].__setitem__("source_ref", "other.html#1"),
            "composition_sources": lambda d: d["works"][0]["compositions"][0].__setitem__(
                "sources", []
            ),
            "work_sources": lambda d: d["works"][0].__setitem__("sources", []),
            "work_lines_changed": lambda d: d["works"][0].__setitem__(
                "lines", ["changed"]
            ),
            "composition_lines_changed": lambda d: d["works"][0]["compositions"][
                0
            ].__setitem__("lines", ["changed"]),
            "work_notes_added": add_work_notes,
            "composition_variant_added": add_composition_variant,
            "composition_note_added": add_composition_note,
            "note_150_removed": lambda d: d["works"][149]["compositions"][
                0
            ].pop("notes"),
            "note_150_changed": lambda d: d["works"][149]["compositions"][0][
                "notes"
            ][0].__setitem__("text", "changed note"),
            "authored_first_line": lambda d: work_26(d).__setitem__(
                "first_line", "changed"
            ),
            "authored_origin_changed": change_authored_origin_to_migrated,
            "migrated_origin_changed": change_migrated_origin_to_authored,
            "hindi_gloss_length": lambda d: comp_26(d)["hindi_gloss"].pop(),
            "english_gloss_length": lambda d: comp_26(d)["english_gloss"].pop(),
            "hindi_translation_length": lambda d: comp_26(d)[
                "hindi_line_translations"
            ].pop(),
            "english_translation_length": lambda d: comp_26(d)[
                "english_line_translations"
            ].pop(),
            "hindi_gloss_blank": set_gloss_blank,
            "english_gloss_devanagari": set_english_gloss_devanagari,
            "english_translation_devanagari": set_english_translation_devanagari,
            "english_no_latin": set_english_no_latin,
            "hindi_placeholder": set_hindi_placeholder,
            "english_placeholder": set_english_placeholder,
            "hindi_translation_placeholder": set_hindi_translation_placeholder,
            "english_translation_placeholder": set_english_translation_placeholder,
            "hindi_circular": set_hindi_circular,
            "english_circular": set_english_circular,
            "hindi_translation_blank": lambda d: comp_26(d)[
                "hindi_line_translations"
            ].__setitem__(0, ""),
            "english_translation_blank": lambda d: comp_26(d)[
                "english_line_translations"
            ].__setitem__(0, ""),
            "hindi_gloss_changed": change_line(
                26, 0, "hindi_gloss", "changed gloss"
            ),
            "summary_works": lambda d: d["summary"].__setitem__("works", 149),
            "summary_keys_missing": lambda d: d["summary"].pop(
                "english_line_translation_lines"
            ),
            "summary_keys_reordered": reorder_summary,
            "summary_extra": make_summary_extra,
        }
        for name, mutator in cases.items():
            with self.subTest(name=name):
                assert_rejected(mutator)


class CuratedShabadCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_shabads.main(["--check"]), 0)
        self.assertIn("Curated shabads: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_shabads.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "shabads.json"
            with mock.patch.object(curate_shabads, "OUTPUT_PATH", output_path):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_shabads.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_shabads.main([]), 0)
                self.assertIn("Curated shabads: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_shabads.serialize_curated_shabads(
                        curate_shabads.build_curated_shabads()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_shabads.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_shabads.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [sys.executable, "scripts/kabir/canonical/curate_shabads.py", "--check"],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_shabads",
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
            self.assertIn("Curated shabads: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
