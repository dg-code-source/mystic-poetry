# -*- coding: utf-8 -*-
"""Focused tests for Phase 4.1 joined canonical dataset build."""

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

from scripts.kabir.canonical import build_canonical, schema  # noqa: E402

ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
)
ARTIFACT_SHA256 = (
    "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
)

CURATED_SHA256 = {
    "shabad": "97bb9026fa895ae2702f79fffe745dd6c148f882c665e15823b4f07b100e033d",
    "salok": "6a45dc6c9eeab5898e616270a9389082ad91aab13efe5df2b94983992c400171",
    "doha": "41e57fdf9857f5e798ea8487c6adb89e044489f82e588ac8c63c6729e60f1a55",
    "ramaini": "038e3206b70307d08b7f078e85c93c9abae4bad36482357690595883d948a5c3",
    "sakhi": "9b82b8896b2c554bb3d345064031cfa784aef64c35da221b559f1602771e9c0a",
    "pad": "87faa90d99b3849f0d3121df76ac63dde8c793be222eb2f5847aba205024509a",
}

RAW_SHA256 = {
    "sggs_shabads.json": (
        "3465eab877b23388b0ebccd842328b64604f8781e00b7ac3e4bf61b8b22dfd4b"
    ),
    "sggs_saloks.json": (
        "4a6eac70a900d8f0448c0f311325d309118a7678b7ce5759bcee0c666c9b2d82"
    ),
    "granthavali_pads.json": (
        "1d98d9f5d8791f8ec9b3551147ff83c1232208b6827782a7c9ddd09cec0bd0b7"
    ),
    "granthavali_sakhis.json": (
        "2c68ab579fcd21a46183a4324e081647b5ba5b7926cb6b177c520d446a9935ec"
    ),
    "granthavali_ramainis.json": (
        "554e015adb47dd86d9aa9252b10f95ee26cc7cfa0fc032e6dd0a396dfcbe875f"
    ),
    "pad_parishisht.json": (
        "fa093b8c92d0f84c1ae42621e29121fffcb5616cf3c51bc834a763fa447cbda2"
    ),
    "sakhi_parishisht.json": (
        "3e3da7ac0af998c266e36ce8c8d6c44e9668d347b65484fa469a6ec4eb42d1f0"
    ),
    "popular_dohas.json": (
        "3c70c5aefe812aadd0cb099ab89af0122170810eae2c8f82c5403390cc0afd88"
    ),
}

RECONCILIATION_SHA256 = (
    "3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd"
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


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class BuildCanonicalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (
            cls.curated,
            cls.raw,
            cls.reconciliation,
            cls.snapshot,
        ) = build_canonical.load_inputs()
        cls.document = build_canonical.build_canonical_dataset(
            cls.curated,
            cls.raw,
            cls.reconciliation,
            cls.snapshot,
        )
        cls.works_by_uid = {
            work["uid"]: work for work in cls.document["works"]
        }
        cls.raw_by_id = {}
        for filename in build_canonical.RAW_FILES:
            raw_document = cls.raw[filename]
            for record in raw_document["records"]:
                cls.raw_by_id[record["composition_id"]] = (
                    filename,
                    raw_document["collection"],
                    record,
                )

    def _build_with(
        self,
        mutator,
        *,
        curated=None,
        raw=None,
        reconciliation=None,
        snapshot=None,
    ):
        curated_copy = (
            copy.deepcopy(self.curated) if curated is None else curated
        )
        raw_copy = copy.deepcopy(self.raw) if raw is None else raw
        reconciliation_copy = (
            copy.deepcopy(self.reconciliation)
            if reconciliation is None
            else reconciliation
        )
        snapshot_copy = (
            copy.deepcopy(self.snapshot) if snapshot is None else snapshot
        )
        mutator(curated_copy, raw_copy, reconciliation_copy, snapshot_copy)
        return build_canonical.build_canonical_dataset(
            curated_copy,
            raw_copy,
            reconciliation_copy,
            snapshot_copy,
        )

    @staticmethod
    def _find_work(document, genre, uid):
        return next(
            work for work in document[genre]["works"] if work["uid"] == uid
        )

    @staticmethod
    def _find_composition(document, genre, composition_id):
        for work in document[genre]["works"]:
            for composition in work["compositions"]:
                if composition["composition_id"] == composition_id:
                    return composition
        raise AssertionError(f"missing composition {composition_id!r}")

    def test_artifact_is_deterministic_pinned_and_matches_rebuild(self):
        self.assertEqual(sha256_file(ARTIFACT_PATH), ARTIFACT_SHA256)
        artifact_text = ARTIFACT_PATH.read_text(encoding="utf-8")
        self.assertEqual(
            artifact_text,
            build_canonical.serialize_canonical(self.document),
        )
        self.assertEqual(json.loads(artifact_text), self.document)
        self.assertEqual(build_canonical.build_canonical(), self.document)
        self.assertEqual(
            build_canonical.validate_canonical_document(
                copy.deepcopy(self.document)
            ),
            self.document,
        )
        self.assertIs(
            build_canonical.validate_canonical_document(self.document),
            self.document,
        )

    def test_top_level_contract_metadata_and_frozen_summary(self):
        document = self.document
        self.assertEqual(
            tuple(document.keys()), build_canonical.TOP_LEVEL_KEYS
        )
        self.assertEqual(document["schema_version"], schema.SCHEMA_VERSION)
        self.assertEqual(document["generator"], build_canonical.GENERATOR)
        self.assertEqual(document["dataset"], build_canonical.DATASET_NAME)

        summary = document["summary"]
        self.assertEqual(
            summary,
            {
                "works": 563,
                "compositions": 1746,
                "main_lines": 7752,
                "notes": 209,
                "variants": 141,
                "editorial_frontmatter_entries": 4,
                "works_by_genre": {
                    "shabad": 150,
                    "salok": 245,
                    "doha": 84,
                    "ramaini": 7,
                    "sakhi": 59,
                    "pad": 18,
                },
                "compositions_by_genre": {
                    "shabad": 150,
                    "salok": 245,
                    "doha": 84,
                    "ramaini": 7,
                    "sakhi": 807,
                    "pad": 453,
                },
                "main_lines_by_genre": {
                    "shabad": 1689,
                    "salok": 490,
                    "doha": 168,
                    "ramaini": 541,
                    "sakhi": 1618,
                    "pad": 3246,
                },
                "notes_by_genre": {
                    "shabad": 1,
                    "salok": 1,
                    "doha": 0,
                    "ramaini": 0,
                    "sakhi": 177,
                    "pad": 30,
                },
                "variants_by_genre": {
                    "shabad": 0,
                    "salok": 0,
                    "doha": 0,
                    "ramaini": 0,
                    "sakhi": 137,
                    "pad": 4,
                },
                "works_by_scope": {
                    "canonical_core": 476,
                    "parishisht_unique": 1,
                    "supplemental_sggs_appendix": 2,
                    "supplemental_popular": 84,
                },
                "compositions_by_scope": {
                    "canonical_core": 1611,
                    "parishisht_unique": 49,
                    "supplemental_sggs_appendix": 2,
                    "supplemental_popular": 84,
                },
                "main_lines_by_scope": {
                    "canonical_core": 7241,
                    "parishisht_unique": 339,
                    "supplemental_sggs_appendix": 4,
                    "supplemental_popular": 168,
                },
                "works_by_content_origin": {
                    "legacy_migrated": 554,
                    "new_authored": 9,
                },
            },
        )
        self.assertEqual(summary["works"], schema.TARGET_READER_WORK_TOTAL)
        self.assertEqual(
            summary["compositions"],
            schema.TARGET_READER_COMPOSITION_TOTAL,
        )
        self.assertEqual(
            summary["main_lines"], schema.TARGET_READER_MAIN_LINE_TOTAL
        )
        self.assertEqual(summary["notes"], schema.TARGET_READER_NOTE_TOTAL)
        self.assertEqual(
            summary["variants"], schema.TARGET_READER_VARIANT_TOTAL
        )

        metadata = document["metadata"]
        self.assertEqual(
            tuple(metadata.keys()), build_canonical.METADATA_KEYS
        )
        self.assertEqual(metadata["poet"], build_canonical.POET)
        self.assertEqual(
            metadata["poet_name"], build_canonical.POET_NAME
        )
        self.assertEqual(
            metadata["genre_labels"], build_canonical.GENRE_LABELS
        )
        self.assertEqual(
            set(metadata["scope_policy"]), set(schema.SCOPES)
        )
        self.assertEqual(
            set(metadata["scope_labels"]),
            {
                "parishisht_unique",
                "supplemental_sggs_appendix",
                "supplemental_popular",
            },
        )
        self.assertEqual(list(metadata["selection_notes"]), ["doha"])
        self.assertTrue(metadata["selection_notes"]["doha"].strip())
        compatibility = metadata["legacy_uid_compatibility"]
        self.assertEqual(
            compatibility["legacy_work_total"],
            schema.TARGET_LEGACY_WORK_TOTAL,
        )
        self.assertEqual(
            compatibility["aliases"],
            {"kabir_ramaini_1": "kabir_pad_16"},
        )
        self.assertEqual(
            compatibility["new_canonical_work_uids"],
            ["kabir_shabad_26", "kabir_pad_18"],
        )
        self.assertEqual(compatibility["manifest_work_total"], 563)
        raw_accounting = metadata["raw_accounting"]
        self.assertEqual(
            {
                field: raw_accounting[field]
                for field in ("records", "main_lines", "notes", "variants")
            },
            {
                "records": 2110,
                "main_lines": 9536,
                "notes": 209,
                "variants": 141,
            },
        )
        self.assertEqual(
            set(raw_accounting["by_collection"]),
            set(build_canonical.EXPECTED_RAW_COLLECTIONS.values()),
        )

    def test_source_snapshot_matches_curated_raw_and_reconciliation_hashes(self):
        snapshot = self.document["source_snapshot"]
        self.assertEqual(snapshot, self.snapshot)
        self.assertEqual(
            {entry["genre"]: entry["sha256"] for entry in snapshot["curated"]},
            CURATED_SHA256,
        )
        self.assertEqual(
            {entry["file"]: entry["sha256"] for entry in snapshot["raw"]},
            RAW_SHA256,
        )
        self.assertEqual(
            snapshot["reconciliation"],
            {
                "path": "data/kabir/canonical/reconciliation.json",
                "sha256": RECONCILIATION_SHA256,
            },
        )
        for entry in snapshot["curated"]:
            self.assertEqual(
                sha256_file(ROOT / entry["path"]), entry["sha256"]
            )
        for entry in snapshot["raw"]:
            self.assertEqual(
                sha256_file(ROOT / entry["path"]), entry["sha256"]
            )
        self.assertEqual(
            sha256_file(ROOT / snapshot["reconciliation"]["path"]),
            snapshot["reconciliation"]["sha256"],
        )

    def test_work_and_composition_ordering_unique_ids_and_agreement(self):
        expected_order = [
            (genre, order)
            for genre in schema.WORK_GENRES
            for order in range(1, schema.TARGET_READER_WORK_COUNTS[genre] + 1)
        ]
        actual_order = [
            (work["genre"], work["canonical_order"])
            for work in self.document["works"]
        ]
        self.assertEqual(actual_order, expected_order)
        uids = [work["uid"] for work in self.document["works"]]
        self.assertEqual(len(uids), len(set(uids)))
        composition_ids = []
        for work in self.document["works"]:
            self.assertEqual(work["id"], int(work["uid"].rsplit("_", 1)[1]))
            compositions = work["compositions"]
            orders = [composition["order"] for composition in compositions]
            self.assertEqual(orders, sorted(orders))
            self.assertEqual(len(orders), len(set(orders)))
            expected_lines = []
            expected_sources = []
            for composition in compositions:
                composition_ids.append(composition["composition_id"])
                expected_lines.extend(composition["lines"])
                for source in composition["sources"]:
                    if source not in expected_sources:
                        expected_sources.append(source)
            self.assertEqual(work["lines"], expected_lines)
            self.assertEqual(work["sources"], expected_sources)
        self.assertEqual(len(composition_ids), 1746)
        self.assertEqual(len(composition_ids), len(set(composition_ids)))
        self.assertEqual(
            [
                composition["order"]
                for composition in self.works_by_uid["kabir_pad_18"][
                    "compositions"
                ]
            ],
            list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        )

    def test_normalized_fields_provenance_and_line_alignment_present(self):
        for work in self.document["works"]:
            uid = work["uid"]
            for field in build_canonical.REQUIRED_WORK_FIELDS:
                self.assertIn(field, work, (uid, field))
            self.assertEqual(work["poet"], build_canonical.POET)
            self.assertEqual(work["poet_name"], build_canonical.POET_NAME)
            self.assertEqual(
                work["genre_label"],
                build_canonical.GENRE_LABELS[work["genre"]],
            )
            self.assertIn(work["scope"], schema.SCOPES)
            self.assertIn(
                work["content_origin"],
                build_canonical.ALLOWED_CONTENT_ORIGINS,
            )
            self.assertTrue(work["sources"])
            self.assertIsInstance(work["notes"], list)
            self.assertIsInstance(work["variants"], list)
            self.assertIn("attribution", work)
            for composition in work["compositions"]:
                cid = composition["composition_id"]
                for field in build_canonical.REQUIRED_COMPOSITION_FIELDS:
                    self.assertIn(field, composition, (cid, field))
                self.assertTrue(composition["source_ref"].strip())
                self.assertTrue(composition["sources"])
                self.assertEqual(composition["scope"], work["scope"])
                self.assertEqual(
                    composition["attribution"], work["attribution"]
                )
                self.assertIsInstance(composition["notes"], list)
                self.assertIsInstance(composition["variants"], list)
                lines = composition["lines"]
                for field in build_canonical.LINE_CONTENT_FIELDS:
                    values = composition[field]
                    self.assertEqual(len(values), len(lines), (cid, field))
                    for value in values:
                        self.assertIsInstance(value, str)
                        self.assertTrue(value.strip())

    def test_notes_variants_attribution_and_scope_distribution(self):
        document = self.document
        notes = sum(
            len(work["notes"])
            + sum(len(comp["notes"]) for comp in work["compositions"])
            for work in document["works"]
        )
        variants = sum(
            len(work["variants"])
            + sum(len(comp["variants"]) for comp in work["compositions"])
            for work in document["works"]
        )
        self.assertEqual(notes, 209)
        self.assertEqual(variants, 141)

        attributed = {
            work["uid"]: work["attribution"]
            for work in document["works"]
            if work["attribution"] is not None
        }
        self.assertEqual(
            attributed,
            {
                f"kabir_salok_{number}": attribution
                for number, attribution in schema.OTHER_AUTHOR_SALOKS.items()
            },
        )
        for work in document["works"]:
            if work["attribution"] is not None:
                self.assertEqual(
                    work["compositions"][0]["attribution"],
                    work["attribution"],
                )

        self.assertEqual(
            self.works_by_uid["kabir_pad_18"]["scope"],
            "parishisht_unique",
        )
        self.assertEqual(
            len(self.works_by_uid["kabir_pad_18"]["compositions"]), 49
        )
        self.assertEqual(
            self.works_by_uid["kabir_pad_18"]["content_origin"],
            "new_authored",
        )
        self.assertEqual(
            self.works_by_uid["kabir_shabad_26"]["content_origin"],
            "new_authored",
        )
        for uid in ("kabir_salok_244", "kabir_salok_245"):
            self.assertEqual(
                self.works_by_uid[uid]["scope"],
                "supplemental_sggs_appendix",
            )
        doha_works = [
            work for work in document["works"] if work["genre"] == "doha"
        ]
        self.assertEqual(len(doha_works), 84)
        self.assertTrue(
            all(
                work["scope"] == "supplemental_popular"
                for work in doha_works
            )
        )
        self.assertEqual(
            document["summary"]["works_by_scope"],
            schema.TARGET_READER_WORK_SCOPE_COUNTS,
        )
        self.assertEqual(
            document["summary"]["compositions_by_scope"],
            schema.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
        )
        self.assertEqual(
            document["summary"]["main_lines_by_scope"],
            schema.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
        )

    def test_raw_parity_and_metadata_preservation(self):
        output_by_id = {}
        for work in self.document["works"]:
            for composition in work["compositions"]:
                output_by_id[composition["composition_id"]] = composition
        self.assertEqual(len(output_by_id), 1746)
        self.assertTrue(set(output_by_id) <= set(self.raw_by_id))
        raw_only = set(self.raw_by_id) - set(output_by_id)
        self.assertEqual(len(raw_only), 364)

        for composition_id, composition in output_by_id.items():
            filename, _collection, raw_record = self.raw_by_id[composition_id]
            self.assertIn(filename, build_canonical.RAW_FILES)
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertEqual(composition["sources"], raw_record["sources"])
            self.assertEqual(
                composition["notes"], raw_record.get("notes", [])
            )
            self.assertEqual(
                composition["variants"], raw_record.get("variants", [])
            )
            for key in raw_record:
                self.assertIn(key, composition, (composition_id, key))
                if key == "title":
                    continue
                self.assertEqual(
                    composition[key], raw_record[key], (composition_id, key)
                )

        self.assertEqual(
            output_by_id["sggs_shabad_1"]["shabad_number"], 1
        )
        self.assertIn("end_marker", output_by_id["sggs_salok_212"])
        self.assertEqual(output_by_id["sggs_salok_212"]["author"], "Nama")
        self.assertEqual(
            output_by_id["sggs_salok_212"]["attribution"],
            schema.OTHER_AUTHOR_SALOKS[212],
        )
        self.assertEqual(
            output_by_id["popular_doha_1"]["doha_number"], 1
        )
        self.assertIn("raag_key", output_by_id["gv_pad_gaudi_1"])
        self.assertIn("pad_number", output_by_id["gv_pad_gaudi_1"])
        self.assertIn("ang_key", output_by_id["gv_sakhi_gurudev_1"])
        self.assertIn("sakhi_number", output_by_id["gv_sakhi_gurudev_1"])
        self.assertIn(
            "ramaini_key", output_by_id["gv_ramaini_granth_bavani"]
        )
        self.assertEqual(
            output_by_id["pad_parishisht_133"]["notes"][0]["kind"],
            "tipani",
        )
        pad_frontmatter = self.works_by_uid["kabir_pad_6"][
            "editorial_frontmatter"
        ][0]
        self.assertIn("'क' - संवत् 1561", pad_frontmatter["text"])
        self.assertIn("'ख' - संवत् 1881", pad_frontmatter["text"])
        self.assertEqual(
            pad_frontmatter["line_glosses"][0]["line_index"], 2
        )
        self.assertIn(
            "संवत् 1881",
            self.works_by_uid["kabir_sakhi_16"]["editorial_frontmatter"][0][
                "text"
            ],
        )
        self.assertEqual(
            self.works_by_uid["kabir_pad_18"]["editorial_frontmatter"][0][
                "source_ref"
            ],
            "Pad-Parishisht-Bhakt-Kabir-Ji.html#frontmatter-line-4",
        )

    def test_curated_content_and_metadata_parity(self):
        for genre, _filename in build_canonical.CURATED_FILES:
            for curated_work in self.curated[genre]["works"]:
                work = self.works_by_uid[curated_work["uid"]]
                for field in (
                    "uid",
                    "genre",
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
                    "lines",
                ):
                    self.assertEqual(
                        work[field], curated_work[field], (work["uid"], field)
                    )
                for optional in (
                    "hindi_translation",
                    "english_translation",
                    "editorial_frontmatter",
                    "legacy_uids",
                ):
                    if optional in curated_work:
                        self.assertEqual(
                            work[optional],
                            curated_work[optional],
                            (work["uid"], optional),
                        )
                self.assertEqual(
                    len(work["compositions"]),
                    len(curated_work["compositions"]),
                )
                for curated_comp, comp in zip(
                    curated_work["compositions"], work["compositions"]
                ):
                    for field in (
                        "composition_id",
                        "order",
                        "title",
                        "source_ref",
                        "sources",
                        "lines",
                        "hindi_gloss",
                        "english_gloss",
                        "hindi_line_translations",
                        "english_line_translations",
                    ):
                        self.assertEqual(
                            comp[field],
                            curated_comp[field],
                            (comp["composition_id"], field),
                        )
                    self.assertEqual(
                        comp["notes"], curated_comp.get("notes", [])
                    )
                    self.assertEqual(
                        comp["variants"], curated_comp.get("variants", [])
                    )
                    for optional in (
                        "attribution",
                        "source_headings",
                        "source_heading_glosses",
                        "theme",
                        "theme_en",
                        "commentary",
                    ):
                        if optional in curated_comp:
                            expected = curated_comp[optional]
                            if optional == "attribution":
                                self.assertEqual(comp[optional], expected)
                            else:
                                self.assertEqual(
                                    comp[optional], expected,
                                    (comp["composition_id"], optional),
                                )

    def test_validator_rejects_structural_and_metadata_tampering(self):
        mutations = []

        def add(label, mutator):
            mutations.append((label, mutator))

        add(
            "bad schema version",
            lambda doc: doc.__setitem__("schema_version", "9.9"),
        )
        add(
            "reordered works",
            lambda doc: doc["works"].__setitem__(
                slice(0, 2), [doc["works"][1], doc["works"][0]]
            ),
        )
        add(
            "duplicate work uid",
            lambda doc: doc["works"][1].__setitem__(
                "uid", doc["works"][0]["uid"]
            ),
        )
        add(
            "missing scope field",
            lambda doc: doc["works"][0].pop("scope"),
        )
        add(
            "missing composition attribution field",
            lambda doc: doc["works"][0]["compositions"][0].pop(
                "attribution"
            ),
        )
        add(
            "empty composition sources",
            lambda doc: doc["works"][0]["compositions"][0].__setitem__(
                "sources", []
            ),
        )
        add(
            "empty composition source_ref",
            lambda doc: doc["works"][0]["compositions"][0].__setitem__(
                "source_ref", " "
            ),
        )
        add(
            "empty line content",
            lambda doc: doc["works"][0]["compositions"][0][
                "hindi_gloss"
            ].__setitem__(0, "   "),
        )
        add(
            "unsorted composition orders",
            lambda doc: doc["works"][-1]["compositions"].reverse(),
        )
        add(
            "summary mismatch",
            lambda doc: doc["summary"].__setitem__("works", 562),
        )
        add(
            "metadata volume count mismatch",
            lambda doc: doc["metadata"]["published_volumes"][0].__setitem__(
                "work_count", 149
            ),
        )
        add(
            "metadata bad alias target",
            lambda doc: doc["metadata"]["legacy_uid_compatibility"][
                "aliases"
            ].__setitem__("kabir_ramaini_1", "kabir_missing_1"),
        )
        add(
            "metadata empty selection note",
            lambda doc: doc["metadata"]["selection_notes"].__setitem__(
                "doha", " "
            ),
        )
        add(
            "metadata raw accounting mismatch",
            lambda doc: doc["metadata"]["raw_accounting"]["by_collection"][
                "gv_pad"
            ].__setitem__(
                "records",
                doc["metadata"]["raw_accounting"]["by_collection"]["gv_pad"][
                    "records"
                ]
                + 1,
            ),
        )
        add(
            "bad snapshot hash",
            lambda doc: doc["source_snapshot"]["curated"][0].__setitem__(
                "sha256", "not-a-hash"
            ),
        )

        for label, mutate in mutations:
            with self.subTest(label=label):
                document = copy.deepcopy(self.document)
                mutate(document)
                with self.assertRaises(build_canonical.CanonicalBuildError):
                    build_canonical.validate_canonical_document(document)

    def test_build_rejects_curated_tampering(self):
        mutations = []

        def add(label, mutator):
            mutations.append((label, mutator))

        def shabad_one(curated):
            return curated["shabad"]["works"][0]["compositions"][0]

        add(
            "curated line mismatch",
            lambda c, r, rec, s: shabad_one(c).__setitem__(
                "lines", ["ताम्रित"] + shabad_one(c)["lines"][1:]
            ),
        )
        add(
            "duplicate composition id",
            lambda c, r, rec, s: c["shabad"]["works"][1]["compositions"][0].__setitem__(
                "composition_id", "sggs_shabad_1"
            ),
        )
        add(
            "duplicate work uid",
            lambda c, r, rec, s: c["shabad"]["works"][1].__setitem__(
                "uid", c["shabad"]["works"][0]["uid"]
            ),
        )
        add(
            "invalid work scope",
            lambda c, r, rec, s: c["shabad"]["works"][0].__setitem__(
                "scope", "unknown_scope"
            ),
        )
        add(
            "work source aggregate mismatch",
            lambda c, r, rec, s: c["shabad"]["works"][0]["sources"][0].__setitem__(
                "ref", "altered-ref"
            ),
        )
        add(
            "composition source mismatch",
            lambda c, r, rec, s: shabad_one(c)["sources"][0].__setitem__(
                "ref", "altered-ref"
            ),
        )
        add(
            "curated shared raw metadata mismatch",
            lambda c, r, rec, s: c["pad"]["works"][0]["compositions"][0].__setitem__(
                "pad_number",
                c["pad"]["works"][0]["compositions"][0]["pad_number"] + 1,
            ),
        )
        add(
            "curated notes mismatch",
            lambda c, r, rec, s: c["shabad"]["works"][-1]["compositions"][0][
                "notes"
            ].clear(),
        )
        add(
            "curated variants mismatch",
            lambda c, r, rec, s: next(
                comp
                for work in c["sakhi"]["works"]
                for comp in work["compositions"]
                if comp.get("variants")
            )["variants"].pop(),
        )
        add(
            "composition attribution mismatch",
            lambda c, r, rec, s: self._find_composition(
                c, "salok", "sggs_salok_212"
            )["attribution"].__setitem__("author", "Kabir"),
        )
        add(
            "summary notes mismatch",
            lambda c, r, rec, s: c["shabad"]["summary"].__setitem__(
                "notes", 999
            ),
        )

        for label, mutate in mutations:
            with self.subTest(label=label):
                with self.assertRaises(
                    build_canonical.CanonicalBuildError
                ):
                    self._build_with(mutate)

    def test_build_rejects_raw_snapshot_and_census_tampering(self):
        mutations = []

        def add(label, mutator):
            mutations.append((label, mutator))

        add(
            "raw collection mismatch",
            lambda c, r, rec, s: r["sggs_shabads.json"].__setitem__(
                "collection", "gv_pad"
            ),
        )
        add(
            "raw count mismatch",
            lambda c, r, rec, s: r["sggs_shabads.json"].__setitem__(
                "count", 149
            ),
        )
        add(
            "missing raw record",
            lambda c, r, rec, s: r["sggs_shabads.json"]["records"].pop(0),
        )
        add(
            "duplicate raw composition id",
            lambda c, r, rec, s: r["sggs_shabads.json"]["records"][1].__setitem__(
                "composition_id", "sggs_shabad_1"
            ),
        )
        add(
            "snapshot extra key",
            lambda c, r, rec, s: s.__setitem__("extra", {}),
        )
        add(
            "snapshot bad curated path",
            lambda c, r, rec, s: s["curated"][0].__setitem__(
                "path", "wrong/path.json"
            ),
        )
        add(
            "snapshot bad raw collection",
            lambda c, r, rec, s: s["raw"][0].__setitem__(
                "collection", "wrong"
            ),
        )
        add(
            "reconciliation schema mismatch",
            lambda c, r, rec, s: rec.__setitem__("schema_version", "9.9"),
        )
        add(
            "reconciliation raw accounting mismatch",
            lambda c, r, rec, s: rec["census"]["reader_accounting"]["raw"].__setitem__(
                "records", 2109
            ),
        )
        add(
            "reconciliation manifest mismatch",
            lambda c, r, rec, s: rec["census"]["manifest"].__setitem__(
                "work_total", 564
            ),
        )
        add(
            "reconciliation bad alias",
            lambda c, r, rec, s: rec["census"][
                "legacy_uid_compatibility"
            ]["aliases"].__setitem__(
                "kabir_ramaini_1", "kabir_missing_1"
            ),
        )

        for label, mutate in mutations:
            with self.subTest(label=label):
                with self.assertRaises(
                    build_canonical.CanonicalBuildError
                ):
                    self._build_with(mutate)

    def test_cli_direct_and_module_check_and_usage(self):
        commands = (
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.build_canonical",
                "--check",
            ],
            [
                sys.executable,
                str(
                    ROOT
                    / "scripts"
                    / "kabir"
                    / "canonical"
                    / "build_canonical.py"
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
                self.assertIn(
                    "Canonical dataset: PASS --check", proc.stdout
                )
                self.assertIn(
                    "563 works; 1746 compositions; 7752 main lines; "
                    "209 notes; 141 variants",
                    proc.stdout,
                )

        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.build_canonical",
                "--bogus",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("usage:", proc.stderr)

    def test_main_check_and_write_modes_with_temp_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "kabir_canonical.json"
            with mock.patch.object(
                build_canonical, "OUTPUT_PATH", output_path
            ), mock.patch.object(
                build_canonical,
                "build_canonical",
                return_value=self.document,
            ):
                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(build_canonical.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())
                self.assertEqual(stdout.getvalue(), "")

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(build_canonical.main([]), 0)
                self.assertIn(
                    "Canonical dataset: PASS", stdout.getvalue()
                )
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    build_canonical.serialize_canonical(self.document),
                )

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(
                        build_canonical.main(["--check"]), 0
                    )
                self.assertIn("PASS --check", stdout.getvalue())

                output_path.write_text(
                    output_path.read_text(encoding="utf-8") + " ",
                    encoding="utf-8",
                )
                with contextlib.redirect_stdout(
                    io.StringIO()
                ), contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(
                        build_canonical.main(["--check"]), 1
                    )
                self.assertIn("stale or differs", stderr.getvalue())

                with mock.patch.object(
                    build_canonical,
                    "build_canonical",
                    side_effect=build_canonical.CanonicalBuildError(
                        "forced failure"
                    ),
                ):
                    with contextlib.redirect_stdout(
                        io.StringIO()
                    ), contextlib.redirect_stderr(
                        io.StringIO()
                    ) as stderr:
                        self.assertEqual(build_canonical.main([]), 1)
                    self.assertIn("FAIL (forced failure)", stderr.getvalue())
                    with contextlib.redirect_stdout(
                        io.StringIO()
                    ), contextlib.redirect_stderr(
                        io.StringIO()
                    ) as stderr:
                        self.assertEqual(
                            build_canonical.main(["--check"]), 1
                        )
                    self.assertIn("FAIL (forced failure)", stderr.getvalue())

        with contextlib.redirect_stderr(
            io.StringIO()
        ) as stderr:
            self.assertEqual(build_canonical.main(["--bad"]), 2)
        self.assertIn("usage:", stderr.getvalue())

    def test_input_hashes_and_published_baselines_are_unchanged(self):
        for genre, expected_hash in CURATED_SHA256.items():
            filename = dict(build_canonical.CURATED_FILES)[genre]
            self.assertEqual(
                sha256_file(
                    ROOT
                    / "data"
                    / "kabir"
                    / "canonical"
                    / "curated"
                    / filename
                ),
                expected_hash,
                genre,
            )
        for filename, expected_hash in RAW_SHA256.items():
            self.assertEqual(
                sha256_file(
                    ROOT
                    / "data"
                    / "kabir"
                    / "canonical"
                    / "raw"
                    / filename
                ),
                expected_hash,
                filename,
            )
        self.assertEqual(
            sha256_file(build_canonical.RECONCILIATION_PATH),
            RECONCILIATION_SHA256,
        )
        for relative_path, expected_hash in PUBLISHED_BASELINES.items():
            self.assertEqual(
                sha256_file(ROOT / relative_path),
                expected_hash,
                relative_path,
            )


if __name__ == "__main__":
    unittest.main()
