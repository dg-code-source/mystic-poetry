# -*- coding: utf-8 -*-
"""Focused tests for Phase 4.2 staged web data and manifest publication."""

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

from scripts.kabir.canonical import publish_web_stage, schema  # noqa: E402

CANONICAL_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
)
STAGED_FILES = {
    "kabir_data.json": (
        ROOT / "data" / "kabir" / "canonical" / "staged" / "kabir_data.json"
    ),
    "kabir_data.js": (
        ROOT / "data" / "kabir" / "canonical" / "staged" / "kabir_data.js"
    ),
    "kabir_manifest.js": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "kabir_manifest.js"
    ),
    "web_stage_report.json": (
        ROOT / "data" / "kabir" / "canonical" / "web_stage_report.json"
    ),
}
STAGED_SHA256 = {
    "data/kabir/canonical/kabir_canonical.json": (
        "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
    ),
    "data/kabir/canonical/staged/kabir_data.json": (
        "aabd6be1b83f463af67ed849800ccd24a90b605a2142957b54af6ce81f18587c"
    ),
    "data/kabir/canonical/staged/kabir_data.js": (
        "46beba0f7aed8d084500c994ff6c1075bb90238aa24980fb68ca609043dcc9a4"
    ),
    "data/kabir/canonical/staged/kabir_manifest.js": (
        "9596715e8cd7d575c785e1f6985876218fafa8616c83a33bdfa509e9d65726f7"
    ),
    "data/kabir/canonical/web_stage_report.json": (
        "3277032c690eabcbf4717ec1bcb789fd774cfa3fa56c37c7683ca3f81e17991c"
    ),
}
LIVE_BASELINES = {
    "data/kabir/kabir_data.json": (
        "77c103f2376c41716cd3823a2bf84f64312e9ef4e1f184fb5a9823effba79789"
    ),
    "data/kabir/kabir_data.js": (
        "03d93607a7969d2cd667edbaddd5d8c2710208b76350f3c9ecff2e491f2b34d9"
    ),
    "data/kabir/kabir_manifest.js": (
        "e82bcc4f5044f48a80b24e637a55d2b480cbe5fc4edadf8d978048de1e29a8b6"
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

EXPECTED_WORK_COUNTS = {
    "shabad": 150,
    "salok": 245,
    "doha": 84,
    "ramaini": 7,
    "sakhi": 59,
    "pad": 18,
}
EXPECTED_COMPOSITION_COUNTS = {
    "shabad": 150,
    "salok": 245,
    "doha": 84,
    "ramaini": 7,
    "sakhi": 807,
    "pad": 453,
}
EXPECTED_LINE_COUNTS = {
    "shabad": 1689,
    "salok": 490,
    "doha": 168,
    "ramaini": 541,
    "sakhi": 1618,
    "pad": 3246,
}
EXPECTED_NOTE_COUNTS = {
    "shabad": 1,
    "salok": 1,
    "doha": 0,
    "ramaini": 0,
    "sakhi": 177,
    "pad": 30,
}
EXPECTED_VARIANT_COUNTS = {
    "shabad": 0,
    "salok": 0,
    "doha": 0,
    "ramaini": 0,
    "sakhi": 137,
    "pad": 4,
}
EXPECTED_WORK_SCOPES = {
    "canonical_core": 476,
    "parishisht_unique": 1,
    "supplemental_sggs_appendix": 2,
    "supplemental_popular": 84,
}
EXPECTED_COMPOSITION_SCOPES = {
    "canonical_core": 1611,
    "parishisht_unique": 49,
    "supplemental_sggs_appendix": 2,
    "supplemental_popular": 84,
}
EXPECTED_LINE_SCOPES = {
    "canonical_core": 7241,
    "parishisht_unique": 339,
    "supplemental_sggs_appendix": 4,
    "supplemental_popular": 168,
}
EXPECTED_GENRE_LABELS = {
    "shabad": "शब्द",
    "salok": "सलोक",
    "doha": "दोहा",
    "ramaini": "रमैणी",
    "sakhi": "साखी अंग",
    "pad": "पद राग",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class WebStageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = publish_web_stage.load_canonical()
        cls.bundle = publish_web_stage.build_stage_bundle(cls.document)
        cls.data = cls.bundle["data"]
        cls.manifest = cls.bundle["manifest"]
        cls.works = {
            work["uid"]: work for work in cls.document["works"]
        }

    def _assert_stage_error(self, callable_, *args, **kwargs):
        with self.assertRaises(publish_web_stage.WebStageError):
            callable_(*args, **kwargs)

    def test_artifact_pins_determinism_and_report_contract(self):
        self.assertEqual(
            sha256_file(CANONICAL_PATH),
            STAGED_SHA256["data/kabir/canonical/kabir_canonical.json"],
        )
        for key, path in STAGED_FILES.items():
            self.assertEqual(
                sha256_file(path),
                STAGED_SHA256[path.relative_to(ROOT).as_posix()],
            )
            expected_text = self.bundle["files"][key]
            self.assertEqual(
                path.read_text(encoding="utf-8"), expected_text
            )
            self.assertEqual(
                sha256_file(path),
                hashlib.sha256(expected_text.encode("utf-8")).hexdigest(),
            )

        fresh_bundle = publish_web_stage.build_stage_bundle()
        self.assertEqual(fresh_bundle, self.bundle)
        self.assertEqual(
            json.loads(
                STAGED_FILES["kabir_data.json"].read_text(encoding="utf-8")
            ),
            self.data,
        )
        self.assertEqual(
            json.loads(
                STAGED_FILES["web_stage_report.json"].read_text(
                    encoding="utf-8"
                )
            ),
            self.bundle["report"],
        )

        report = self.bundle["report"]
        self.assertEqual(
            report["schema_version"], schema.SCHEMA_VERSION
        )
        self.assertEqual(
            report["generator"], publish_web_stage.GENERATOR
        )
        self.assertEqual(report["report"], "web_stage_report")
        self.assertEqual(
            report["source"],
            {
                "path": "data/kabir/canonical/kabir_canonical.json",
                "sha256": publish_web_stage.CANONICAL_SHA256,
            },
        )
        self.assertEqual(
            report["stage_dir"], "data/kabir/canonical/staged"
        )
        self.assertEqual(
            list(report["checks"]), list(publish_web_stage.CHECK_KEYS)
        )
        self.assertTrue(all(report["checks"].values()))
        for key, path in (
            ("kabir_data_json", STAGED_FILES["kabir_data.json"]),
            ("kabir_data_js", STAGED_FILES["kabir_data.js"]),
            (
                "kabir_manifest_js",
                STAGED_FILES["kabir_manifest.js"],
            ),
        ):
            text = path.read_text(encoding="utf-8")
            self.assertEqual(
                report["outputs"][key],
                {
                    "path": path.relative_to(ROOT).as_posix(),
                    "sha256": sha256_file(path),
                    "bytes": len(text.encode("utf-8")),
                },
            )

        self.assertEqual(
            report["totals"],
            {
                "works": 563,
                "compositions": 1746,
                "main_lines": 7752,
                "notes": 209,
                "variants": 141,
                "editorial_frontmatter_entries": 4,
            },
        )
        self.assertEqual(report["works_by_genre"], EXPECTED_WORK_COUNTS)
        self.assertEqual(
            report["compositions_by_genre"],
            EXPECTED_COMPOSITION_COUNTS,
        )
        self.assertEqual(
            report["main_lines_by_genre"], EXPECTED_LINE_COUNTS
        )
        self.assertEqual(report["notes_by_genre"], EXPECTED_NOTE_COUNTS)
        self.assertEqual(
            report["variants_by_genre"], EXPECTED_VARIANT_COUNTS
        )
        self.assertEqual(report["works_by_scope"], EXPECTED_WORK_SCOPES)
        self.assertEqual(
            report["compositions_by_scope"],
            EXPECTED_COMPOSITION_SCOPES,
        )
        self.assertEqual(
            report["main_lines_by_scope"], EXPECTED_LINE_SCOPES
        )
        self.assertEqual(
            report["works_by_content_origin"],
            {"legacy_migrated": 554, "new_authored": 9},
        )
        self.assertEqual(report["genre_labels"], EXPECTED_GENRE_LABELS)

    def test_stage_data_contract_counts_and_derived_fields(self):
        self.assertIsInstance(self.data, dict)
        canonical_uids = [
            work["uid"] for work in self.document["works"]
        ]
        self.assertEqual(list(self.data.keys()), canonical_uids)
        self.assertEqual(len(self.data), 563)
        self.assertEqual(len(canonical_uids), len(set(canonical_uids)))

        for work in self.document["works"]:
            uid = work["uid"]
            record = self.data[uid]
            self.assertEqual(
                tuple(record.keys()),
                publish_web_stage._expected_work_keys(work),
            )
            for field in (
                "uid",
                "id",
                "poet",
                "poet_name",
                "genre",
                "genre_label",
                "scope",
                "canonical_order",
                "content_origin",
                "title",
                "theme",
                "theme_en",
                "first_line",
                "commentary",
                "tags",
                "sources",
                "notes",
                "variants",
                "attribution",
                "compositions",
            ):
                self.assertEqual(record[field], work[field], (uid, field))
            self.assertEqual(record["genre_label"], EXPECTED_GENRE_LABELS[record["genre"]])
            self.assertEqual(record["lines"], work["lines"])
            line_count = len(work["lines"])
            for field in publish_web_stage.LINE_CONTENT_FIELDS:
                values = record[field]
                expected = [
                    item
                    for composition in work["compositions"]
                    for item in composition[field]
                ]
                self.assertEqual(len(values), line_count, (uid, field))
                self.assertEqual(values, expected, (uid, field))
                self.assertTrue(
                    all(isinstance(value, str) and value.strip() for value in values)
                )
            if "editorial_frontmatter" in work:
                self.assertEqual(
                    record["editorial_frontmatter"],
                    work["editorial_frontmatter"],
                )
            else:
                self.assertNotIn("editorial_frontmatter", record)
            self.assertNotIn("legacy_uids", record)

            expected_hi = (
                work["hindi_translation"]
                if "hindi_translation" in work
                else "\n".join(record["hindi_line_translations"])
            )
            expected_en = (
                work["english_translation"]
                if "english_translation" in work
                else "\n".join(record["english_line_translations"])
            )
            self.assertEqual(record["hindi_translation"], expected_hi)
            self.assertEqual(record["translation_hindi"], expected_hi)
            self.assertEqual(record["english_translation"], expected_en)
            self.assertEqual(record["translation_english"], expected_en)

        # Legacy work-level translations preserved where canonical carries
        # them; otherwise derived exactly from aligned line translations.
        self.assertEqual(
            self.data["kabir_sakhi_1"]["hindi_translation"],
            self.works["kabir_sakhi_1"]["hindi_translation"],
        )
        self.assertEqual(
            self.data["kabir_pad_1"]["english_translation"],
            self.works["kabir_pad_1"]["english_translation"],
        )
        self.assertEqual(
            self.data["kabir_shabad_1"]["hindi_translation"],
            "\n".join(
                self.data["kabir_shabad_1"]["hindi_line_translations"]
            ),
        )
        self.assertEqual(
            self.data["kabir_salok_1"]["english_translation"],
            "\n".join(
                self.data["kabir_salok_1"]["english_line_translations"]
            ),
        )

        # Supplemental/grouped/new canonical cases carry canonical metadata.
        pad18 = self.data["kabir_pad_18"]
        self.assertEqual(pad18["scope"], "parishisht_unique")
        self.assertEqual(len(pad18["compositions"]), 49)
        self.assertEqual(len(pad18["lines"]), 339)
        self.assertEqual(
            sum(len(c["notes"]) for c in pad18["compositions"]), 1
        )
        self.assertIn("kabir_shabad_26", self.data)
        self.assertEqual(
            self.data["kabir_salok_244"]["scope"],
            "supplemental_sggs_appendix",
        )
        self.assertEqual(
            self.data["kabir_doha_1"]["scope"], "supplemental_popular"
        )
        attributed = [
            uid
            for uid, record in self.data.items()
            if record["attribution"] is not None
        ]
        self.assertEqual(
            attributed,
            [
                "kabir_salok_212",
                "kabir_salok_213",
                "kabir_salok_220",
                "kabir_salok_242",
            ],
        )
        self.assertEqual(
            sum(
                len(record.get("editorial_frontmatter", []))
                for record in self.data.values()
            ),
            4,
        )

        counts = {
            "works": {},
            "compositions": {},
            "lines": {},
            "notes": {},
            "variants": {},
            "scopes": {},
            "composition_scopes": {},
            "line_scopes": {},
        }
        for record in self.data.values():
            genre = record["genre"]
            scope = record["scope"]
            counts["works"][genre] = counts["works"].get(genre, 0) + 1
            counts["compositions"][genre] = (
                counts["compositions"].get(genre, 0)
                + len(record["compositions"])
            )
            counts["lines"][genre] = (
                counts["lines"].get(genre, 0) + len(record["lines"])
            )
            counts["notes"][genre] = (
                counts["notes"].get(genre, 0)
                + len(record["notes"])
                + sum(
                    len(c["notes"]) for c in record["compositions"]
                )
            )
            counts["variants"][genre] = (
                counts["variants"].get(genre, 0)
                + len(record["variants"])
                + sum(
                    len(c["variants"]) for c in record["compositions"]
                )
            )
            counts["scopes"][scope] = counts["scopes"].get(scope, 0) + 1
            counts["composition_scopes"][scope] = (
                counts["composition_scopes"].get(scope, 0)
                + len(record["compositions"])
            )
            counts["line_scopes"][scope] = (
                counts["line_scopes"].get(scope, 0)
                + len(record["lines"])
            )
        self.assertEqual(counts["works"], EXPECTED_WORK_COUNTS)
        self.assertEqual(
            counts["compositions"], EXPECTED_COMPOSITION_COUNTS
        )
        self.assertEqual(counts["lines"], EXPECTED_LINE_COUNTS)
        self.assertEqual(counts["notes"], EXPECTED_NOTE_COUNTS)
        self.assertEqual(counts["variants"], EXPECTED_VARIANT_COUNTS)
        self.assertEqual(counts["scopes"], EXPECTED_WORK_SCOPES)
        self.assertEqual(
            counts["composition_scopes"], EXPECTED_COMPOSITION_SCOPES
        )
        self.assertEqual(counts["line_scopes"], EXPECTED_LINE_SCOPES)

    def test_manifest_contract_order_labels_and_counts(self):
        manifest = self.manifest
        self.assertIsInstance(manifest, list)
        self.assertEqual(len(manifest), 563)
        self.assertEqual(
            [entry["uid"] for entry in manifest],
            list(self.data.keys()),
        )
        self.assertEqual(
            [entry["uid"] for entry in manifest],
            [work["uid"] for work in self.document["works"]],
        )
        by_genre = {}
        by_scope = {}
        total = {"compositions": 0, "lines": 0, "notes": 0, "variants": 0}
        for entry, (uid, record) in zip(
            manifest, self.data.items()
        ):
            self.assertEqual(tuple(entry.keys()), publish_web_stage.MANIFEST_KEY_ORDER)
            self.assertEqual(entry["uid"], uid)
            for field in (
                "poet",
                "poet_name",
                "genre",
                "genre_label",
                "scope",
                "canonical_order",
                "id",
                "title",
                "theme",
                "theme_en",
                "first_line",
                "content_origin",
            ):
                self.assertEqual(entry[field], record[field], (uid, field))
            self.assertEqual(entry["genre_label"], EXPECTED_GENRE_LABELS[entry["genre"]])
            self.assertEqual(
                entry["composition_count"], len(record["compositions"])
            )
            self.assertEqual(entry["line_count"], len(record["lines"]))
            self.assertEqual(
                entry["note_count"],
                len(record["notes"])
                + sum(len(c["notes"]) for c in record["compositions"]),
            )
            self.assertEqual(
                entry["variant_count"],
                len(record["variants"])
                + sum(
                    len(c["variants"]) for c in record["compositions"]
                ),
            )
            self.assertEqual(
                entry["supplemental"],
                record["scope"] != "canonical_core",
            )
            attribution = record["attribution"]
            self.assertEqual(
                entry["attribution_author"],
                attribution["author"] if attribution else None,
            )
            genre = entry["genre"]
            by_genre.setdefault(
                genre,
                {
                    "works": 0,
                    "compositions": 0,
                    "lines": 0,
                    "notes": 0,
                    "variants": 0,
                },
            )
            bucket = by_genre[genre]
            bucket["works"] += 1
            bucket["compositions"] += entry["composition_count"]
            bucket["lines"] += entry["line_count"]
            bucket["notes"] += entry["note_count"]
            bucket["variants"] += entry["variant_count"]
            by_scope[entry["scope"]] = (
                by_scope.get(entry["scope"], 0) + 1
            )
            total["compositions"] += entry["composition_count"]
            total["lines"] += entry["line_count"]
            total["notes"] += entry["note_count"]
            total["variants"] += entry["variant_count"]
        self.assertEqual(
            {g: b["works"] for g, b in by_genre.items()},
            EXPECTED_WORK_COUNTS,
        )
        self.assertEqual(
            {g: b["compositions"] for g, b in by_genre.items()},
            EXPECTED_COMPOSITION_COUNTS,
        )
        self.assertEqual(
            {g: b["lines"] for g, b in by_genre.items()},
            EXPECTED_LINE_COUNTS,
        )
        self.assertEqual(
            {g: b["notes"] for g, b in by_genre.items()},
            EXPECTED_NOTE_COUNTS,
        )
        self.assertEqual(
            {g: b["variants"] for g, b in by_genre.items()},
            EXPECTED_VARIANT_COUNTS,
        )
        self.assertEqual(by_scope, EXPECTED_WORK_SCOPES)
        self.assertEqual(
            total,
            {
                "compositions": 1746,
                "lines": 7752,
                "notes": 209,
                "variants": 141,
            },
        )
        authors = {
            entry["uid"]: entry["attribution_author"]
            for entry in manifest
            if entry["attribution_author"] is not None
        }
        self.assertEqual(
            authors,
            {
                "kabir_salok_212": "Nama",
                "kabir_salok_213": "Nama",
                "kabir_salok_220": "Guru Amar Das (Mahalla 3)",
                "kabir_salok_242": "Ravidas",
            },
        )

    def test_js_json_exact_parity_headers_and_visible_payloads(self):
        data_json_text = STAGED_FILES["kabir_data.json"].read_text(
            encoding="utf-8"
        )
        data_js_text = STAGED_FILES["kabir_data.js"].read_text(
            encoding="utf-8"
        )
        manifest_js_text = STAGED_FILES["kabir_manifest.js"].read_text(
            encoding="utf-8"
        )
        self.assertTrue(data_json_text.endswith("\n"))
        data_payload = data_json_text[:-1]
        data_prefix = publish_web_stage._data_js_header(563)
        self.assertTrue(data_js_text.startswith(data_prefix))
        self.assertTrue(data_js_text.endswith(";\n"))
        js_payload = data_js_text[len(data_prefix) : -2]
        self.assertEqual(js_payload, data_payload)
        self.assertEqual(json.loads(js_payload), self.data)
        self.assertEqual(json.loads(data_payload), self.data)

        manifest_prefix = publish_web_stage._manifest_js_header(563)
        self.assertTrue(manifest_js_text.startswith(manifest_prefix))
        self.assertTrue(manifest_js_text.endswith(";\n"))
        manifest_payload = manifest_js_text[len(manifest_prefix) : -2]
        self.assertEqual(json.loads(manifest_payload), self.manifest)
        self.assertEqual(
            manifest_payload,
            publish_web_stage._json_payload(self.manifest),
        )

        data_header = data_js_text.splitlines()[1]
        manifest_header = manifest_js_text.splitlines()[1]
        self.assertIn("563 Works", data_header)
        self.assertIn("563 Works", manifest_header)
        for header in (data_header, manifest_header):
            self.assertNotIn("562", header)
            self.assertNotIn("935", header)
            self.assertNotIn("407", header)
        self.assertIn("window.KABIR_DATA = ", data_js_text)
        self.assertIn("window.KABIR_MANIFEST = ", manifest_js_text)

        publish_web_stage.validate_serialized_artifacts(
            self.bundle["files"], self.data, self.manifest
        )

    def test_canonical_source_pin_and_canonical_tamper_rejection(self):
        self.assertEqual(
            publish_web_stage.CANONICAL_SHA256,
            STAGED_SHA256["data/kabir/canonical/kabir_canonical.json"],
        )
        self.assertEqual(
            publish_web_stage.load_canonical(), self.document
        )
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "kabir_canonical.json"
            bad.write_text(
                CANONICAL_PATH.read_text(encoding="utf-8").replace(
                    '"dataset": "kabir_canonical"',
                    '"dataset": "tampered"',
                    1,
                ),
                encoding="utf-8",
            )
            self._assert_stage_error(
                publish_web_stage.load_canonical, bad
            )
            self._assert_stage_error(
                publish_web_stage.load_canonical,
                Path(tmp) / "missing.json",
            )

        bad_doc = copy.deepcopy(self.document)
        bad_doc["summary"]["works"] = 562
        self._assert_stage_error(
            publish_web_stage.build_stage_bundle, bad_doc
        )
        bad_doc = copy.deepcopy(self.document)
        bad_doc["metadata"]["genre_labels"]["shabad"] = "Wrong"
        self._assert_stage_error(
            publish_web_stage.build_stage_bundle, bad_doc
        )
        bad_doc = copy.deepcopy(self.document)
        bad_doc["works"][0]["genre_label"] = "Wrong"
        self._assert_stage_error(
            publish_web_stage.build_stage_bundle, bad_doc
        )
        bad_doc = copy.deepcopy(self.document)
        bad_doc["works"] = []
        self._assert_stage_error(
            publish_web_stage.build_stage_bundle, bad_doc
        )

    def test_data_and_manifest_tamper_rejection(self):
        # Data record mutations.
        data = copy.deepcopy(self.data)
        data.pop("kabir_pad_18")
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_shabad_1"]["genre_label"] = "गलत"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_shabad_1"]["lines"] = data["kabir_shabad_1"]["lines"][:-1]
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_shabad_1"]["hindi_gloss"][0] = "tampered"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_shabad_1"]["english_line_translations"].pop()
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_shabad_1"]["translation_hindi"] = "tampered"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        data["kabir_pad_18"]["compositions"].pop()
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        del data["kabir_shabad_1"]["notes"]
        data["kabir_shabad_1"]["extra"] = True
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        data = copy.deepcopy(self.data)
        keys = list(data.keys())
        keys[0], keys[1] = keys[1], keys[0]
        data = {key: data[key] for key in keys}
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            data,
            self.manifest,
        )

        # Manifest mutations.
        manifest = copy.deepcopy(self.manifest)
        manifest[0]["uid"] = "kabir_missing_1"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0]["composition_count"] += 1
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0]["genre_label"] = "गलत"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0]["supplemental"] = not manifest[0]["supplemental"]
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0]["attribution_author"] = "Wrong"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest.pop()
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0]["extra"] = "x"
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

        manifest = copy.deepcopy(self.manifest)
        manifest[0], manifest[1] = manifest[1], manifest[0]
        self._assert_stage_error(
            publish_web_stage.validate_web_stage,
            self.document,
            self.data,
            manifest,
        )

    def test_serialized_artifact_tamper_rejection(self):
        files = dict(self.bundle["files"])
        bad = dict(files)
        bad["kabir_data.js"] = bad["kabir_data.js"].replace(
            "window.KABIR_DATA = {", "window.KABIR_DATA =  {", 1
        )
        self._assert_stage_error(
            publish_web_stage.validate_serialized_artifacts,
            bad,
            self.data,
            self.manifest,
        )

        bad = dict(files)
        bad["kabir_data.json"] = bad["kabir_data.json"].replace(
            '"uid": "kabir_shabad_1"', '"uid": "tampered"', 1
        )
        self._assert_stage_error(
            publish_web_stage.validate_serialized_artifacts,
            bad,
            self.data,
            self.manifest,
        )

        bad = dict(files)
        bad["kabir_manifest.js"] = bad["kabir_manifest.js"].replace(
            "window.KABIR_MANIFEST = [", "window.KABIR_MANIFEST = [ ", 1
        )
        self._assert_stage_error(
            publish_web_stage.validate_serialized_artifacts,
            bad,
            self.data,
            self.manifest,
        )

        bad = dict(files)
        bad["kabir_data.js"] = bad["kabir_data.js"].replace(
            "Canonical Staged Build", "Stale Build", 1
        )
        self._assert_stage_error(
            publish_web_stage.validate_serialized_artifacts,
            bad,
            self.data,
            self.manifest,
        )

    def test_write_check_temp_stage_and_directory_safety(self):
        with tempfile.TemporaryDirectory() as tmp:
            stage_dir = Path(tmp) / "staged"
            report_path = Path(tmp) / "web_stage_report.json"
            written = publish_web_stage.write_web_stage(
                self.bundle,
                stage_dir=stage_dir,
                report_path=report_path,
            )
            self.assertEqual(set(written), set(STAGED_FILES))
            for name, path in written.items():
                self.assertEqual(path.read_text(encoding="utf-8"), self.bundle["files"][name])
            self.assertEqual(
                publish_web_stage.check_web_stage(
                    self.document,
                    stage_dir=stage_dir,
                    report_path=report_path,
                ),
                self.bundle["report"],
            )

            data_path = stage_dir / "kabir_data.json"
            data_path.write_text(
                data_path.read_text(encoding="utf-8") + " ",
                encoding="utf-8",
            )
            self._assert_stage_error(
                publish_web_stage.check_web_stage,
                self.document,
                stage_dir=stage_dir,
                report_path=report_path,
            )
            data_path.write_text(
                self.bundle["files"]["kabir_data.json"],
                encoding="utf-8",
            )
            report_path.write_text(
                report_path.read_text(encoding="utf-8") + "\n",
                encoding="utf-8",
            )
            self._assert_stage_error(
                publish_web_stage.check_web_stage,
                self.document,
                stage_dir=stage_dir,
                report_path=report_path,
            )
            report_path.write_text(
                self.bundle["files"]["web_stage_report.json"],
                encoding="utf-8",
            )
            (stage_dir / "kabir_manifest.js").unlink()
            self._assert_stage_error(
                publish_web_stage.check_web_stage,
                self.document,
                stage_dir=stage_dir,
                report_path=report_path,
            )

        with tempfile.TemporaryDirectory() as tmp:
            self._assert_stage_error(
                publish_web_stage.write_web_stage,
                self.bundle,
                stage_dir=publish_web_stage.LIVE_DATA_DIR,
                report_path=Path(tmp) / "report.json",
            )
            self._assert_stage_error(
                publish_web_stage.write_web_stage,
                self.bundle,
                stage_dir=ROOT,
                report_path=Path(tmp) / "report.json",
            )

    def test_cli_direct_and_module_check_and_usage(self):
        commands = (
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.publish_web_stage",
                "--check",
            ],
            [
                sys.executable,
                str(
                    ROOT
                    / "scripts"
                    / "kabir"
                    / "canonical"
                    / "publish_web_stage.py"
                ),
                "--check",
            ],
        )
        for command in commands:
            with self.subTest(command=command):
                proc = subprocess.run(
                    command,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn("Web stage: PASS --check", proc.stdout)
                self.assertIn(
                    "563 works; 1746 compositions; 7752 main lines; "
                    "209 notes; 141 variants; JS/JSON parity; "
                    "manifest/data UID parity",
                    proc.stdout,
                )

        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.publish_web_stage",
                "--bogus",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("usage:", proc.stderr)

    def test_main_modes_with_temp_paths_and_failure_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            stage_dir = Path(tmp) / "staged"
            report_path = Path(tmp) / "web_stage_report.json"
            with mock.patch.object(
                publish_web_stage, "STAGE_DIR", stage_dir
            ), mock.patch.object(
                publish_web_stage, "REPORT_PATH", report_path
            ), mock.patch.object(
                publish_web_stage,
                "build_stage_bundle",
                return_value=self.bundle,
            ):
                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(
                        publish_web_stage.main(["--check"]), 1
                    )
                self.assertIn("missing", stderr.getvalue())
                self.assertEqual(stdout.getvalue(), "")

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(publish_web_stage.main([]), 0)
                self.assertIn("Web stage: PASS", stdout.getvalue())
                self.assertEqual(
                    (stage_dir / "kabir_data.json").read_text(
                        encoding="utf-8"
                    ),
                    self.bundle["files"]["kabir_data.json"],
                )

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(
                        publish_web_stage.main(["--check"]), 0
                    )
                self.assertIn("PASS --check", stdout.getvalue())

                (stage_dir / "kabir_data.js").write_text(
                    self.bundle["files"]["kabir_data.js"] + "\n",
                    encoding="utf-8",
                )
                with contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(
                        publish_web_stage.main(["--check"]), 1
                    )
                self.assertIn("stale or modified", stderr.getvalue())

                with mock.patch.object(
                    publish_web_stage,
                    "build_stage_bundle",
                    side_effect=publish_web_stage.WebStageError(
                        "forced failure"
                    ),
                ):
                    with contextlib.redirect_stderr(
                        io.StringIO()
                    ) as stderr:
                        self.assertEqual(publish_web_stage.main([]), 1)
                    self.assertIn("FAIL", stderr.getvalue())

    def test_published_baseline_files_remain_unchanged(self):
        for relative, digest in LIVE_BASELINES.items():
            path = ROOT / relative
            self.assertEqual(
                sha256_file(path), digest, relative
            )
        live_stage_paths = {
            publish_web_stage.DATA_JSON_PATH,
            publish_web_stage.DATA_JS_PATH,
            publish_web_stage.MANIFEST_JS_PATH,
        }
        live_baseline_paths = {
            (ROOT / relative).resolve()
            for relative in (
                "data/kabir/kabir_data.json",
                "data/kabir/kabir_data.js",
                "data/kabir/kabir_manifest.js",
            )
        }
        self.assertFalse(
            {path.resolve() for path in live_stage_paths}
            & live_baseline_paths
        )


if __name__ == "__main__":
    unittest.main()
