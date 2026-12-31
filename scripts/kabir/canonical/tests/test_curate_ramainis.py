# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.6-3.7 curated Ramaini content (batches A+B)."""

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
from scripts.kabir.canonical import curate_ramainis, schema  # noqa: E402

LEGACY_PATH = ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
RAW_RAMAINIS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_ramainis.json"
)
ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "ramainis.json"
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
        "03ac2a1540a826a7cc1f53e2b0cee804123d7204d31b2fe11fe9e7b6afee1270"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        "782b2ae7ba3c5b9953ec86ccd54a23de88080f655420262e69ca3baa752b7d1c"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        "839df66d6f7078b1e19b61edba7a93e483aeeb9c5d3e2d71c524ca680183d1dd"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        "8ebe4c9679ddefe8708f1f30c264ba5ed6396774171f2b7b1912f7075b72562d"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        "e831f1fdb24772884ff6645d8c9207669551d1b29cab4da4e5278a4fe203efef"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        "b211382915ab0a028f696126c3dda90d72bf8601052c0aa2e6619d4192f7fb12"
    ),
}

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
ALL_KEYS = (
    "granth_bavani",
    "satpadi",
    "badi_ashtapadi",
    "dupadi",
    "ashtapadi",
    "barahpadi",
    "chaupadi",
)
BATCH_A_KEYS = ALL_KEYS[:3]
BATCH_B_KEYS = ALL_KEYS[3:]
ALL_UIDS = (
    "kabir_ramaini_2",
    "kabir_ramaini_3",
    "kabir_ramaini_4",
    "kabir_ramaini_5",
    "kabir_ramaini_6",
    "kabir_ramaini_7",
    "kabir_ramaini_8",
)
ALL_LINE_COUNTS = {
    "granth_bavani": 35,
    "satpadi": 94,
    "badi_ashtapadi": 127,
    "dupadi": 107,
    "ashtapadi": 67,
    "barahpadi": 77,
    "chaupadi": 34,
}
EXPECTED_TITLES = {
    "granth_bavani": "रमैणी 2: ग्रंथ बावनी",
    "satpadi": "रमैणी 3: सतपदी रमैणी",
    "badi_ashtapadi": "रमैणी 4: बड़ी अष्टपदी रमैणी",
    "dupadi": "रमैणी 5: दुपदी रमैणी",
    "ashtapadi": "रमैणी 6: अष्टपदी रमैणी",
    "barahpadi": "रमैणी 7: बारहपदी रमैणी",
    "chaupadi": "रमैणी 8: चौपदी रमैणी",
}
EXPECTED_END_MARKERS = {
    "granth_bavani": None,
    "satpadi": {"raw": "॥3॥", "numbers": [3]},
    "badi_ashtapadi": {"raw": "॥4॥", "numbers": [4]},
    "dupadi": None,
    "ashtapadi": {"raw": "॥5॥", "numbers": [5]},
    "barahpadi": None,
    "chaupadi": None,
}
EXPECTED_BATCH_B_EDGES = {
    "dupadi": (
        "भरा दयाल बिषहर जरि जागा, गहगहान प्रेम बहु लगा॥",
        "जिहि लाधा सो जांनिहै, राम कबीर और न जानै कोइ॥",
    ),
    "ashtapadi": (
        "केऊ केऊ तीरथ ब्रत लपटानां, केऊ केऊ केवल राम निज जाना॥",
        "कहै कबीर ते जन भले, जे चित्रवत लेहि बिचार॥5॥",
    ),
    "barahpadi": (
        "पहली मन में सुमिरौ सोई, ता सम तुलि अवर नहीं कोई॥",
        "जो या देही रहित हैं, सो है रमिता राम॥",
    ),
    "chaupadi": (
        "ऊंकार आदि है मूला, राजा परजा एकहिं सूला।",
        "कहै कबीर हरि भगति बिन, मूकति नहीं रे मूल॥",
    ),
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CuratedRamainiSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.migration = json.loads(
            MIGRATION_MAP_PATH.read_text(encoding="utf-8")
        )
        cls.raw = json.loads(RAW_RAMAINIS_PATH.read_text(encoding="utf-8"))

    def test_load_and_verify_sources_pins_hashes_and_counts(self):
        legacy, migration, raw, snapshot = (
            curate_ramainis._load_and_verify_sources()
        )
        self.assertEqual(legacy, self.legacy)
        self.assertEqual(migration, self.migration)
        self.assertEqual(raw, self.raw)
        self.assertEqual(
            snapshot,
            {
                "legacy": {
                    "path": "data/kabir/kabir_data.json",
                    "sha256": curate_ramainis.LEGACY_BASELINE_SHA256,
                    "works": 8,
                    "lines": 2604,
                },
                "migration_map": {
                    "path": "data/kabir/canonical/migration_map.json",
                    "sha256": curate_ramainis.MIGRATION_MAP_SHA256,
                },
                "raw": [
                    {
                        "collection": "gv_ramaini",
                        "path": (
                            "data/kabir/canonical/raw/"
                            "granthavali_ramainis.json"
                        ),
                        "sha256": curate_ramainis.RAW_RAMAINIS_SHA256,
                    }
                ],
            },
        )

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        self.assertEqual(
            sha256_file(LEGACY_PATH), curate_ramainis.LEGACY_BASELINE_SHA256
        )
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH),
            curate_ramainis.MIGRATION_MAP_SHA256,
        )
        self.assertEqual(
            sha256_file(RAW_RAMAINIS_PATH),
            curate_ramainis.RAW_RAMAINIS_SHA256,
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )

    def test_load_verify_rejects_migration_and_raw_pin_mismatch(self):
        for attribute in ("MIGRATION_MAP_SHA256", "RAW_RAMAINIS_SHA256"):
            with self.subTest(attribute=attribute):
                with mock.patch.object(curate_ramainis, attribute, "0" * 64):
                    with self.assertRaises(curate_ramainis.CuratedRamainiError):
                        curate_ramainis._load_and_verify_sources()

    def test_legacy_validation_checks_ramaini_only_counts_and_rejects_tamper(self):
        curate_ramainis._validate_legacy_ramainis(self.legacy)

        def assert_rejected(legacy):
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis._validate_legacy_ramainis(legacy)

        bad = copy.deepcopy(self.legacy)
        bad.pop("kabir_ramaini_2")
        assert_rejected(bad)
        bad = copy.deepcopy(self.legacy)
        bad["kabir_ramaini_2"]["uid"] = "kabir_ramaini_99"
        assert_rejected(bad)
        bad = copy.deepcopy(self.legacy)
        bad["kabir_ramaini_2"]["lines"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.legacy)
        bad["kabir_ramaini_2"]["lines"] = "not-a-list"
        assert_rejected(bad)

    def test_migration_validation_checks_alias_and_superseded_rows(self):
        curate_ramainis._validate_migration_ramainis(self.migration)
        rows = {
            row["legacy_uid"]: row
            for row in self.migration["works"]
            if row.get("genre") == "ramaini"
        }
        self.assertEqual(len(rows), 8)
        self.assertEqual(
            rows["kabir_ramaini_1"]["canonical_work_uid"], "kabir_pad_16"
        )
        for uid, key in zip(sorted(rows)[1:], ALL_KEYS):
            self.assertEqual(
                rows[uid]["canonical_work_uid"],
                schema.LEGACY_GV_RAMAINI_WORK_UIDS[key],
            )

        def assert_rejected(mutator):
            value = copy.deepcopy(self.migration)
            mutator(value)
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis._validate_migration_ramainis(value)

        def row(migration, legacy_uid):
            return next(
                candidate
                for candidate in migration["works"]
                if candidate.get("legacy_uid") == legacy_uid
            )

        assert_rejected(
            lambda m: m["works"].remove(row(m, "kabir_ramaini_2"))
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2").__setitem__(
                "canonical_work_uid", "kabir_ramaini_99"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_1").__setitem__(
                "work_mapping_status", "superseded"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_1")["lines"][0].__setitem__(
                "disposition", "mapped_retained"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2").__setitem__(
                "work_mapping_status", "alias_duplicate"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2").__setitem__(
                "work_metadata_status", "migrated"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"].pop()
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "index", 1
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "content", "blank"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "disposition", "mapped_retained"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "content_use", "retained_active"
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "targets", []
            )
        )
        assert_rejected(
            lambda m: row(m, "kabir_ramaini_2")["lines"][0].__setitem__(
                "target_kinds", ["note"]
            )
        )

    def test_raw_ramaini_records_enforce_toc_order_counts_and_shapes(self):
        records = curate_ramainis._raw_ramaini_records(self.raw)
        self.assertEqual(len(records), 7)
        self.assertEqual(
            [record["ramaini_key"] for record in records],
            list(schema.GV_RAMAINI_KEYS),
        )
        self.assertEqual(
            [record["composition_id"] for record in records],
            [f"gv_ramaini_{key}" for key in schema.GV_RAMAINI_KEYS],
        )
        self.assertEqual(
            [record["order"] for record in records], list(range(1, 8))
        )
        self.assertEqual(
            [record["ramaini_index"] for record in records], list(range(1, 8))
        )
        self.assertEqual(
            sum(len(record["lines"]) for record in records), 541
        )
        self.assertEqual(
            sum(len(record["notes"]) for record in records), 0
        )
        self.assertEqual(
            sum(len(record["variants"]) for record in records), 0
        )
        for key, count in ALL_LINE_COUNTS.items():
            record = next(
                record for record in records if record["ramaini_key"] == key
            )
            self.assertEqual(len(record["lines"]), count)
            self.assertEqual(record["end_marker"], EXPECTED_END_MARKERS[key])

        def assert_rejected(raw):
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis._raw_ramaini_records(raw)

        bad = copy.deepcopy(self.raw)
        bad["records"].pop()
        assert_rejected(bad)
        for field, value in (
            ("collection", "other"),
            ("count", 6),
            ("ramaini_count", 6),
            ("main_count", 6),
            ("main_line_count", 540),
            ("source_files", []),
        ):
            bad = copy.deepcopy(self.raw)
            bad[field] = value
            with self.subTest(top_level_field=field):
                assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["extra"] = 1
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["section_order"].pop()
        assert_rejected(bad)
        for field, value in (
            ("order", 2),
            ("key", "other"),
            ("title_hi", "wrong"),
            ("source_file", "other.html"),
            ("line_count", 34),
            ("end_marker", {"raw": "॥3॥", "numbers": [4]}),
        ):
            bad = copy.deepcopy(self.raw)
            bad["section_order"][0][field] = value
            with self.subTest(section_order_field=field):
                assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["order"] = 2
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["ramaini_index"] = 2
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["ramaini_key"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["ramaini_title"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["title"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["composition_id"] = "gv_ramaini_other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["source_ref"] = "other.html#granth_bavani"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["sources"] = []
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["sources"][0]["collection"] = "other"
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["notes"] = copy.deepcopy(
            bad["excluded_suho"]["notes"]
        )
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["variants"] = [{}]
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["end_marker"] = {"raw": "॥1॥", "numbers": [1]}
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][1]["end_marker"] = None
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][4]["end_marker"] = None
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][3]["end_marker"] = {"raw": "॥4॥", "numbers": [4]}
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][6]["lines"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["lines"].pop()
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][1]["lines"][-1] = bad["records"][1]["lines"][-1].replace(
            "॥3॥", ""
        )
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["records"][0]["lines"][0] = " "
        assert_rejected(bad)
        for field, value in (
            ("kind", "other"),
            ("text", "changed"),
            ("source_ref", "other#frontmatter"),
        ):
            bad = copy.deepcopy(self.raw)
            bad["frontmatter"][0][field] = value
            with self.subTest(frontmatter_field=field):
                assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"][0]["extra"] = 1
        assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["frontmatter"].append(copy.deepcopy(bad["frontmatter"][0]))
        assert_rejected(bad)
        for field, value in (
            ("composition_id", "gv_pad_other"),
            ("title_hi", "other"),
            ("verse_line_count", 22),
            ("end_marker", None),
            ("notes", []),
        ):
            bad = copy.deepcopy(self.raw)
            bad["excluded_suho"][field] = value
            with self.subTest(excluded_field=field):
                assert_rejected(bad)
        for field, value in (
            ("kind", "other"),
            ("text", "changed"),
            ("source_ref", "other#note"),
        ):
            bad = copy.deepcopy(self.raw)
            bad["excluded_suho"]["notes"][0][field] = value
            with self.subTest(excluded_note_field=field):
                assert_rejected(bad)
        bad = copy.deepcopy(self.raw)
        bad["excluded_suho"]["extra"] = 1
        assert_rejected(bad)

    def test_authored_content_covers_all_lines_and_passes_quality(self):
        authored = curate_ramainis.AUTHORED_WORKS
        self.assertEqual(set(authored), set(ALL_KEYS))
        raw_by_key = {
            record["ramaini_key"]: record for record in self.raw["records"]
        }
        for key in ALL_KEYS:
            work = authored[key]
            record = raw_by_key[key]
            line_count = ALL_LINE_COUNTS[key]
            self.assertEqual(len(record["lines"]), line_count)
            self.assertEqual(work["title"], EXPECTED_TITLES[key])
            curate_ramainis._validate_authored_work_metadata(
                key, record, work
            )
            self.assertIsInstance(work["commentary"], str)
            self.assertTrue(work["commentary"].strip())
            self.assertNotIn("{{", work["commentary"])
            self.assertEqual(
                set(work),
                {
                    "title",
                    "theme",
                    "theme_en",
                    "tags",
                    "commentary",
                    *LINE_CONTENT_FIELDS,
                },
            )
            for field in LINE_CONTENT_FIELDS:
                values = work[field]
                self.assertEqual(len(values), line_count, (key, field))
                lang = "hi" if field.startswith("hindi") else "en"
                for index, text in enumerate(values):
                    curate_ramainis._validate_quality_line(
                        where=f"test {key} {index}",
                        field=field,
                        text=text,
                        lang=lang,
                    )
        self.assertEqual(
            sum(ALL_LINE_COUNTS.values()),
            curate_ramainis.EXPECTED_MAIN_LINE_COUNT,
        )

    def test_build_rejects_invalid_authored_content(self):
        def assert_rejected(mutator):
            bad = copy.deepcopy(curate_ramainis.AUTHORED_WORKS)
            mutator(bad)
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis._build_works(self.raw, authored_works=bad)

        assert_rejected(lambda works: works.pop("satpadi"))
        assert_rejected(
            lambda works: works.__setitem__("other", copy.deepcopy(works["satpadi"]))
        )
        assert_rejected(
            lambda works: works["granth_bavani"].__setitem__("title", "wrong")
        )
        assert_rejected(
            lambda works: works["granth_bavani"].__setitem__("theme", " ")
        )
        assert_rejected(
            lambda works: works["granth_bavani"].__setitem__(
                "theme_en", "कबीर (Kabir)"
            )
        )
        assert_rejected(
            lambda works: works["granth_bavani"].__setitem__("tags", [])
        )
        assert_rejected(
            lambda works: works["granth_bavani"].__setitem__("commentary", " ")
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["hindi_gloss"].pop()
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["english_gloss"].__setitem__(
                0, " "
            )
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["english_gloss"].__setitem__(
                0, "कबीर (Kabir)"
            )
        )
        assert_rejected(
            lambda works: works["granth_bavani"][
                "english_line_translations"
            ].__setitem__(0, "12345 !!!")
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["hindi_gloss"].__setitem__(
                0, "संदर्भ-अर्थ"
            )
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["english_gloss"].__setitem__(
                0, "term: placeholder"
            )
        )
        assert_rejected(
            lambda works: works["granth_bavani"]["english_gloss"].__setitem__(
                0, "saint (saint)"
            )
        )
        assert_rejected(lambda works: works.pop("chaupadi"))
        assert_rejected(
            lambda works: works["dupadi"].__setitem__("title", "wrong")
        )
        assert_rejected(
            lambda works: works["ashtapadi"].__setitem__("commentary", " ")
        )
        assert_rejected(
            lambda works: works["barahpadi"]["hindi_gloss"].pop()
        )
        assert_rejected(
            lambda works: works["chaupadi"]["english_gloss"].__setitem__(
                0, " "
            )
        )
        assert_rejected(
            lambda works: works["dupadi"][
                "english_line_translations"
            ].__setitem__(0, "कबीर")
        )

    def test_quality_line_validator_rejects_bad_content(self):
        def assert_rejected(field, text, lang):
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis._validate_quality_line(
                    where="test", field=field, text=text, lang=lang
                )

        assert_rejected("hindi_gloss", " ", "hi")
        assert_rejected("english_gloss", "कबीर (Kabir)", "en")
        assert_rejected("english_line_translations", "12345 !!!", "en")
        assert_rejected("hindi_gloss", "संदर्भ-अर्थ", "hi")
        assert_rejected("english_gloss", "term: placeholder", "en")
        assert_rejected("hindi_gloss", "संत (संत)", "hi")
        assert_rejected("english_gloss", "saint (saint)", "en")
        assert_rejected("english_gloss", "", "en")


class CuratedRamainiArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = curate_ramainis.build_curated_ramainis()
        cls.disk_doc = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        cls.legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
        cls.raw = json.loads(RAW_RAMAINIS_PATH.read_text(encoding="utf-8"))
        cls.authored = curate_ramainis.AUTHORED_WORKS
        cls.works = {work["uid"]: work for work in cls.doc["works"]}
        cls.raw_by_key = {
            record["ramaini_key"]: record
            for record in cls.raw["records"]
        }
        cls.raw_by_id = {
            record["composition_id"]: record
            for record in cls.raw["records"]
        }
        cls.comp_by_id = {
            composition["composition_id"]: composition
            for work in cls.doc["works"]
            for composition in work["compositions"]
        }

    def test_summary_counts_are_exact(self):
        self.assertEqual(
            self.doc["summary"],
            {
                "works": 7,
                "compositions": 7,
                "main_lines": 541,
                "migrated_legacy_works": 0,
                "authored_new_works": 7,
                "notes": 0,
                "variants": 0,
                "editorial_frontmatter_entries": 1,
                "hindi_gloss_lines": 541,
                "english_gloss_lines": 541,
                "hindi_line_translation_lines": 541,
                "english_line_translation_lines": 541,
            },
        )
        self.assertEqual(self.disk_doc, self.doc)

    def test_work_inventory_order_provenance_and_raw_identity(self):
        works = self.doc["works"]
        self.assertEqual(len(works), 7)
        self.assertEqual(
            [work["uid"] for work in works], list(ALL_UIDS)
        )
        self.assertEqual(
            [work["canonical_order"] for work in works], list(range(1, 8))
        )
        total_compositions = 0
        total_lines = 0
        for work, key in zip(works, ALL_KEYS):
            raw_record = self.raw_by_key[key]
            self.assertEqual(work["genre"], "ramaini")
            self.assertEqual(work["scope"], "canonical_core")
            self.assertEqual(work["content_origin"], "new_authored")
            self.assertEqual(work["title"], EXPECTED_TITLES[key])
            self.assertEqual(work["first_line"], raw_record["lines"][0])
            self.assertEqual(work["sources"], raw_record["sources"])
            self.assertEqual(work["lines"], raw_record["lines"])
            self.assertEqual(
                len(work["lines"]), ALL_LINE_COUNTS[key]
            )
            self.assertEqual(len(work["compositions"]), 1)
            composition = work["compositions"][0]
            self.assertEqual(
                composition["composition_id"], raw_record["composition_id"]
            )
            for field in (
                "order",
                "title",
                "ramaini_key",
                "ramaini_index",
                "ramaini_title",
                "source_ref",
                "sources",
                "lines",
            ):
                self.assertEqual(
                    composition[field], raw_record[field], (key, field)
                )
            self.assertEqual(
                composition["sources"], work["sources"], key
            )
            self.assertEqual(
                composition["lines"], work["lines"], key
            )
            self.assertNotIn("notes", work)
            self.assertNotIn("variants", work)
            self.assertNotIn("notes", composition)
            self.assertNotIn("variants", composition)
            for field in LINE_CONTENT_FIELDS:
                self.assertNotIn(field, work)
                self.assertEqual(
                    len(composition[field]),
                    len(composition["lines"]),
                    (key, field),
                )
            total_compositions += len(work["compositions"])
            total_lines += len(work["lines"])
        self.assertEqual(total_compositions, 7)
        self.assertEqual(total_lines, 541)
        self.assertEqual(
            [composition["composition_id"] for work in works for composition in work["compositions"]],
            [
                record["composition_id"]
                for record in sorted(
                    self.raw["records"], key=lambda item: item["order"]
                )
            ],
        )

    def test_fresh_authored_metadata_and_line_content_are_used(self):
        for work, key in zip(self.doc["works"], ALL_KEYS):
            authored = self.authored[key]
            for field in (
                "title",
                "theme",
                "theme_en",
                "commentary",
                "tags",
            ):
                self.assertEqual(work[field], authored[field], (key, field))
            composition = work["compositions"][0]
            for field in LINE_CONTENT_FIELDS:
                self.assertEqual(
                    composition[field], authored[field], (key, field)
                )
            legacy_uid = schema.LEGACY_GV_RAMAINI_WORK_UIDS[key]
            legacy_work = self.legacy[legacy_uid]
            self.assertEqual(legacy_work["uid"], legacy_uid)
            self.assertEqual(legacy_work["genre"], "ramaini")
            self.assertNotEqual(work["commentary"], legacy_work["commentary"])
            for field in LINE_CONTENT_FIELDS:
                self.assertNotEqual(
                    composition[field], legacy_work[field], (key, field)
                )
            migration_row = next(
                row
                for row in json.loads(
                    MIGRATION_MAP_PATH.read_text(encoding="utf-8")
                )["works"]
                if row["legacy_uid"] == legacy_uid
            )
            self.assertEqual(
                migration_row["work_mapping_status"],
                "superseded_reference_only",
            )
            self.assertEqual(
                migration_row["work_metadata_status"],
                "superseded_pending_fresh_authoring",
            )

    def test_batch_b_titles_boundaries_and_fresh_content(self):
        for key in BATCH_B_KEYS:
            uid = schema.LEGACY_GV_RAMAINI_WORK_UIDS[key]
            work = self.works[uid]
            raw_record = self.raw_by_key[key]
            composition = work["compositions"][0]
            line_count = ALL_LINE_COUNTS[key]
            self.assertEqual(work["title"], EXPECTED_TITLES[key])
            self.assertEqual(work["content_origin"], "new_authored")
            self.assertEqual(work["first_line"], raw_record["lines"][0])
            self.assertEqual(work["lines"], raw_record["lines"])
            self.assertEqual(len(composition["lines"]), line_count)
            first_line, last_line = EXPECTED_BATCH_B_EDGES[key]
            self.assertEqual(composition["lines"][0], first_line)
            self.assertEqual(composition["lines"][-1], last_line)
            expected_marker = EXPECTED_END_MARKERS[key]
            if expected_marker is None:
                self.assertNotIn("end_marker", composition)
            else:
                self.assertEqual(
                    composition["end_marker"], expected_marker
                )
                self.assertTrue(last_line.endswith(expected_marker["raw"]))
            self.assertNotIn("notes", composition)
            self.assertNotIn("variants", composition)
            self.assertTrue(work["commentary"].strip())
            for field in LINE_CONTENT_FIELDS:
                self.assertEqual(
                    composition[field], self.authored[key][field]
                )
                self.assertEqual(len(composition[field]), line_count)
            legacy_work = self.legacy[uid]
            self.assertEqual(legacy_work["uid"], uid)
            self.assertEqual(legacy_work["genre"], "ramaini")
            if key == "chaupadi":
                self.assertEqual(work["lines"], legacy_work["lines"])
            else:
                self.assertNotEqual(work["lines"], legacy_work["lines"])
                self.assertGreater(
                    len(legacy_work["lines"]), len(work["lines"])
                )

    def test_end_markers_and_editorial_frontmatter_placement(self):
        for key, expected_marker in EXPECTED_END_MARKERS.items():
            uid = schema.LEGACY_GV_RAMAINI_WORK_UIDS[key]
            composition = self.works[uid]["compositions"][0]
            if expected_marker is None:
                self.assertNotIn("end_marker", composition)
            else:
                self.assertEqual(
                    composition["end_marker"], expected_marker
                )
                self.assertTrue(
                    composition["lines"][-1].endswith(
                        expected_marker["raw"]
                    )
                )
        frontmatter = self.works["kabir_ramaini_2"][
            "editorial_frontmatter"
        ]
        self.assertEqual(
            frontmatter,
            [
                {
                    "frontmatter_index": 0,
                    "ramaini_key": "granth_bavani",
                    "kind": "editorial",
                    "text": self.raw["frontmatter"][0]["text"],
                    "source_ref": self.raw["frontmatter"][0][
                        "source_ref"
                    ],
                }
            ],
        )
        self.assertEqual(
            set(frontmatter[0]),
            {
                "frontmatter_index",
                "ramaini_key",
                "kind",
                "text",
                "source_ref",
            },
        )
        for uid in ALL_UIDS[1:]:
            self.assertNotIn(
                "editorial_frontmatter", self.works[uid]
            )

    def test_excluded_suho_and_editorial_notes_stay_out_of_verse(self):
        serialized = curate_ramainis.serialize_curated_ramainis(self.doc)
        excluded = self.raw["excluded_suho"]
        self.assertNotIn(
            excluded["composition_id"], self.comp_by_id
        )
        self.assertNotIn(excluded["composition_id"], serialized)
        for note in excluded["notes"]:
            self.assertNotIn(note["text"], serialized)
        frontmatter_text = self.raw["frontmatter"][0]["text"]
        all_verse_lines = [
            line
            for work in self.doc["works"]
            for line in work["lines"]
        ]
        self.assertEqual(len(all_verse_lines), 541)
        for line in all_verse_lines:
            self.assertNotIn(frontmatter_text, line)
            self.assertFalse(line.startswith("— ["), line)
            self.assertFalse(line.startswith("टिप्पणी:"), line)
        for work in self.doc["works"]:
            raw_record = self.raw_by_key[
                work["compositions"][0]["ramaini_key"]
            ]
            self.assertEqual(work["lines"], raw_record["lines"])
            self.assertEqual(
                work["compositions"][0]["lines"], raw_record["lines"]
            )

    def test_all_line_content_passes_quality_gates(self):
        totals = {field: 0 for field in LINE_CONTENT_FIELDS}
        for work in self.doc["works"]:
            theme_en = work["theme_en"]
            self.assertIsNone(AUDIT.DEVANAGARI_RE.search(theme_en))
            self.assertIsNotNone(AUDIT.LATIN_RE.search(theme_en))
            self.assertEqual(
                AUDIT.GLOSS_PLACEHOLDER_EN.findall(theme_en), []
            )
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
            totals, {field: 541 for field in LINE_CONTENT_FIELDS}
        )

    def test_serialization_is_deterministic_and_artifact_is_current(self):
        first = curate_ramainis.serialize_curated_ramainis(self.doc)
        second_doc = curate_ramainis.build_curated_ramainis()
        second = curate_ramainis.serialize_curated_ramainis(second_doc)
        self.assertEqual(first, second)
        self.assertEqual(self.doc, second_doc)
        self.assertTrue(first.endswith("\n"))
        self.assertEqual(first, ARTIFACT_PATH.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(first), self.doc)

    def test_validate_rejects_tampering(self):
        def assert_rejected(mutator):
            document = copy.deepcopy(self.doc)
            mutator(document)
            with self.assertRaises(curate_ramainis.CuratedRamainiError):
                curate_ramainis.validate_curated_ramainis(document)

        def work(document, order):
            return document["works"][order - 1]

        def comp(document, order, index=0):
            return work(document, order)["compositions"][index]

        def change_line(order, index, field, value):
            def mutator(document):
                comp(document, order)[field][index] = value

            return mutator

        cases = {
            "top_extra_key": lambda d: d.__setitem__("extra", 1),
            "schema_version": lambda d: d.__setitem__("schema_version", "9"),
            "generator": lambda d: d.__setitem__("generator", "other"),
            "genre": lambda d: d.__setitem__("genre", "pad"),
            "top_key_order": lambda d: d.__setitem__(
                "summary", d.pop("summary")
            ),
            "snapshot_extra": lambda d: d["source_snapshot"].__setitem__(
                "extra", {}
            ),
            "snapshot_legacy_hash": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("sha256", "0" * 64),
            "snapshot_legacy_works": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("works", 9),
            "snapshot_legacy_lines": lambda d: d["source_snapshot"][
                "legacy"
            ].__setitem__("lines", 2603),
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
                "uid", "kabir_ramaini_99"
            ),
            "canonical_order_mismatch": lambda d: work(d, 1).__setitem__(
                "canonical_order", 99
            ),
            "canonical_order_swap": lambda d: work(d, 2).__setitem__(
                "canonical_order", 1
            ),
            "genre_mismatch": lambda d: work(d, 1).__setitem__(
                "genre", "pad"
            ),
            "scope_mismatch": lambda d: work(d, 1).__setitem__(
                "scope", "supplemental_popular"
            ),
            "origin_mismatch": lambda d: work(d, 1).__setitem__(
                "content_origin", "legacy_migrated"
            ),
            "work_extra_key": lambda d: work(d, 1).__setitem__("extra", 1),
            "work_missing_key": lambda d: work(d, 1).pop("theme_en"),
            "title_changed": lambda d: work(d, 1).__setitem__(
                "title", "changed"
            ),
            "theme_empty": lambda d: work(d, 1).__setitem__("theme", " "),
            "theme_en_devanagari": lambda d: work(d, 1).__setitem__(
                "theme_en", "कबीर"
            ),
            "theme_en_placeholder": lambda d: work(d, 1).__setitem__(
                "theme_en", "term: placeholder"
            ),
            "commentary_empty": lambda d: work(d, 1).__setitem__(
                "commentary", " "
            ),
            "commentary_changed": lambda d: work(d, 1).__setitem__(
                "commentary", "changed"
            ),
            "tags_empty": lambda d: work(d, 1).__setitem__("tags", []),
            "first_line_changed": lambda d: work(d, 1).__setitem__(
                "first_line", "changed"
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
            "composition_extra": lambda d: work(d, 1)[
                "compositions"
            ].append(copy.deepcopy(comp(d, 1))),
            "composition_extra_key": lambda d: comp(d, 1).__setitem__(
                "extra", 1
            ),
            "composition_missing_key": lambda d: comp(d, 1).pop(
                "ramaini_key"
            ),
            "composition_notes_added": lambda d: comp(d, 1).__setitem__(
                "notes", []
            ),
            "composition_variants_added": lambda d: comp(d, 1).__setitem__(
                "variants", []
            ),
            "composition_id": lambda d: comp(d, 1).__setitem__(
                "composition_id", "gv_ramaini_other"
            ),
            "composition_order": lambda d: comp(d, 1).__setitem__(
                "order", 2
            ),
            "composition_title": lambda d: comp(d, 1).__setitem__(
                "title", "changed"
            ),
            "composition_ramaini_key": lambda d: comp(d, 1).__setitem__(
                "ramaini_key", "satpadi"
            ),
            "composition_ramaini_index": lambda d: comp(d, 1).__setitem__(
                "ramaini_index", 2
            ),
            "composition_ramaini_title": lambda d: comp(d, 1).__setitem__(
                "ramaini_title", "changed"
            ),
            "composition_source_ref": lambda d: comp(d, 1).__setitem__(
                "source_ref", "other.html#x"
            ),
            "composition_sources": lambda d: comp(d, 1).__setitem__(
                "sources", []
            ),
            "composition_lines_changed": lambda d: comp(d, 1).__setitem__(
                "lines", ["changed"]
            ),
            "end_marker_added_wrong_work": lambda d: comp(d, 1).__setitem__(
                "end_marker", {"raw": "॥1॥", "numbers": [1]}
            ),
            "end_marker_missing": lambda d: comp(d, 2).pop("end_marker"),
            "end_marker_changed": lambda d: comp(d, 2)[
                "end_marker"
            ].__setitem__("raw", "॥3॥ "),
            "end_marker_numbers_changed": lambda d: comp(d, 2)[
                "end_marker"
            ].__setitem__("numbers", [4]),
            "end_marker_extra_key": lambda d: comp(d, 2)[
                "end_marker"
            ].__setitem__("extra", 1),
            "batch_b_title_changed": lambda d: work(d, 5).__setitem__(
                "title", "changed"
            ),
            "batch_b_end_marker_added_wrong_work": lambda d: comp(d, 4).__setitem__(
                "end_marker", {"raw": "॥4॥", "numbers": [4]}
            ),
            "batch_b_end_marker_missing": lambda d: comp(d, 5).pop(
                "end_marker"
            ),
            "batch_b_end_marker_changed": lambda d: comp(d, 5)[
                "end_marker"
            ].__setitem__("raw", "॥5॥ "),
            "batch_b_lines_changed": lambda d: comp(d, 7).__setitem__(
                "lines", ["changed"]
            ),
            "batch_b_hindi_gloss_blank": change_line(
                4, 0, "hindi_gloss", "   "
            ),
            "batch_b_english_translation_devanagari": change_line(
                6, 0, "english_line_translations", "कबीर"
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
                1, 0, "hindi_gloss", "   "
            ),
            "english_gloss_blank": change_line(
                1, 0, "english_gloss", " "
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
            "hindi_circular": change_line(
                1, 0, "hindi_gloss", "संत (संत)"
            ),
            "english_circular": change_line(
                1, 0, "english_gloss", "saint (saint)"
            ),
            "gloss_changed": change_line(
                1, 0, "hindi_gloss", "changed gloss"
            ),
            "translation_changed_line": change_line(
                1, 0, "english_line_translations", "changed translation"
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
            "frontmatter_index_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("frontmatter_index", 1),
            "frontmatter_ramaini_key_changed": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("ramaini_key", "satpadi"),
            "frontmatter_extra_key": lambda d: work(d, 1)[
                "editorial_frontmatter"
            ][0].__setitem__("extra", 1),
            "frontmatter_added_wrong_work": lambda d: work(d, 2).__setitem__(
                "editorial_frontmatter", copy.deepcopy(
                    work(d, 1)["editorial_frontmatter"]
                )
            ),
            "summary_works": lambda d: d["summary"].__setitem__(
                "works", 2
            ),
            "summary_compositions": lambda d: d["summary"].__setitem__(
                "compositions", 2
            ),
            "summary_lines": lambda d: d["summary"].__setitem__(
                "main_lines", 255
            ),
            "summary_migrated": lambda d: d["summary"].__setitem__(
                "migrated_legacy_works", 1
            ),
            "summary_authored": lambda d: d["summary"].__setitem__(
                "authored_new_works", 2
            ),
            "summary_notes": lambda d: d["summary"].__setitem__(
                "notes", 1
            ),
            "summary_variants": lambda d: d["summary"].__setitem__(
                "variants", 1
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


class CuratedRamainiCliTests(unittest.TestCase):
    def test_main_check_invalid_args_and_temp_write_paths(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            self.assertEqual(curate_ramainis.main(["--check"]), 0)
        self.assertIn("Curated ramainis: PASS --check", stdout.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(curate_ramainis.main(["--bogus"]), 2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "curated" / "ramainis.json"
            with mock.patch.object(
                curate_ramainis, "OUTPUT_PATH", output_path
            ):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_ramainis.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(curate_ramainis.main([]), 0)
                self.assertIn("Curated ramainis: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    curate_ramainis.serialize_curated_ramainis(
                        curate_ramainis.build_curated_ramainis()
                    ),
                )

                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(curate_ramainis.main(["--check"]), 0)
                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + "x",
                    encoding="utf-8",
                )
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(curate_ramainis.main(["--check"]), 1)
                self.assertIn("stale", stderr.getvalue())

    def test_direct_path_and_module_check_invocations_pass(self):
        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/curate_ramainis.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.curate_ramainis",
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
            self.assertIn("Curated ramainis: PASS --check", result.stdout)


if __name__ == "__main__":
    unittest.main()
