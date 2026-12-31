# -*- coding: utf-8 -*-
"""Focused tests for Phase 4.4 legacy UID and staged anchor verification."""

import contextlib
import copy
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import (  # noqa: E402
    publish_content_stage,
    publish_web_stage,
    schema,
    verify_canonical as V,
)

CANONICAL_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
)
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
LEGACY_BASELINE_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
)
LEGACY_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "legacy_uid_map.json"
)
STAGED_DIR = (
    ROOT / "data" / "kabir" / "canonical" / "staged" / "content" / "kabir"
)

CANONICAL_SHA256 = (
    "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
)
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
LEGACY_BASELINE_SHA256 = (
    "77c103f2376c41716cd3823a2bf84f64312e9ef4e1f184fb5a9823effba79789"
)
LEGACY_MAP_SHA256 = (
    "d88dbab68026f77190d2c1e657e4a893074462aa4b0e73163e0b0be44ccfcbd1"
)
LEGACY_MAP_BYTES = 21738
ALIAS = {"kabir_ramaini_1": "kabir_pad_16"}
NEW_UIDS = ("kabir_shabad_26", "kabir_pad_18")

LIVE_BASELINES = {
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

EXPECTED_VOLUME_STATS = {
    "shabad": {
        "anchors": 150,
        "toc_links": 150,
        "links_resolved": 150,
        "footnote_references": 1,
        "footnote_definitions": 1,
    },
    "salok": {
        "anchors": 245,
        "toc_links": 245,
        "links_resolved": 245,
        "footnote_references": 5,
        "footnote_definitions": 5,
    },
    "doha": {
        "anchors": 84,
        "toc_links": 84,
        "links_resolved": 84,
        "footnote_references": 0,
        "footnote_definitions": 0,
    },
    "ramaini": {
        "anchors": 7,
        "toc_links": 7,
        "links_resolved": 7,
        "footnote_references": 0,
        "footnote_definitions": 0,
    },
    "sakhi": {
        "anchors": 59,
        "toc_links": 59,
        "links_resolved": 59,
        "footnote_references": 314,
        "footnote_definitions": 314,
    },
    "pad": {
        "anchors": 18,
        "toc_links": 18,
        "links_resolved": 18,
        "footnote_references": 34,
        "footnote_definitions": 34,
    },
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class VerifyCanonicalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = V.load_canonical()
        cls.migration_map = V.load_migration_map()
        cls.baseline = V.load_legacy_baseline()
        cls.mapping = V.build_legacy_uid_map(
            cls.document, cls.migration_map, cls.baseline
        )
        cls.canonical_uids = {
            work["uid"] for work in cls.document["works"]
        }

    def _assert_verification_error(self, callable_, *args, **kwargs):
        with self.assertRaises(V.CanonicalVerificationError):
            callable_(*args, **kwargs)

    def _stage_copy(self, tmpdir: Path) -> Path:
        target = tmpdir / "kabir"
        shutil.copytree(STAGED_DIR, target)
        return target

    def _mutate_volume(
        self, content_dir: Path, filename: str, mutate
    ) -> None:
        path = content_dir / filename
        text = path.read_text(encoding="utf-8")
        mutated = mutate(text)
        self.assertNotEqual(mutated, text)
        path.write_text(mutated, encoding="utf-8")

    def test_artifact_pin_format_and_determinism(self):
        self.assertEqual(sha256_file(CANONICAL_PATH), CANONICAL_SHA256)
        self.assertEqual(
            sha256_file(MIGRATION_MAP_PATH), MIGRATION_MAP_SHA256
        )
        self.assertEqual(
            sha256_file(LEGACY_BASELINE_PATH), LEGACY_BASELINE_SHA256
        )
        self.assertEqual(LEGACY_MAP_PATH.stat().st_size, LEGACY_MAP_BYTES)
        self.assertEqual(sha256_file(LEGACY_MAP_PATH), LEGACY_MAP_SHA256)

        text = LEGACY_MAP_PATH.read_text(encoding="utf-8")
        parsed = json.loads(text)
        self.assertIsInstance(parsed, dict)
        self.assertEqual(parsed, self.mapping)
        self.assertEqual(list(parsed), sorted(parsed))
        self.assertEqual(text, V.serialize_legacy_uid_map(parsed))
        self.assertEqual(len(parsed), 562)
        self.assertEqual(
            {key: value for key, value in parsed.items() if key != value},
            ALIAS,
        )
        self.assertEqual(
            sum(key == value for key, value in parsed.items()), 561
        )
        self.assertEqual(
            V.check_legacy_uid_map(),
            {
                "legacy_work_total": 562,
                "resolved_identity": 561,
                "resolved_alias": 1,
                "canonical_work_total": 563,
                "new_canonical_work_uids": 2,
                "unresolved": 0,
            },
        )
        self.assertEqual(
            V.check_legacy_uid_map(
                document=self.document,
                migration_map=self.migration_map,
                legacy_baseline=self.baseline,
            ),
            V.check_legacy_uid_map(),
        )
        rebuilt = V.build_legacy_uid_map(
            self.document, self.migration_map, self.baseline
        )
        self.assertEqual(rebuilt, parsed)
        self.assertEqual(
            V.serialize_legacy_uid_map(rebuilt),
            V.serialize_legacy_uid_map(parsed),
        )

    def test_legacy_baseline_uid_resolution(self):
        baseline_uids = set(self.baseline)
        self.assertEqual(len(baseline_uids), 562)
        self.assertEqual(set(self.mapping), baseline_uids)
        self.assertEqual(len(self.mapping), len(baseline_uids))
        self.assertEqual(
            set(self.baseline) & self.canonical_uids,
            baseline_uids - set(ALIAS),
        )
        self.assertEqual(
            {uid for uid in self.mapping if uid != self.mapping[uid]},
            set(ALIAS),
        )
        self.assertEqual(self.mapping["kabir_ramaini_1"], "kabir_pad_16")
        self.assertTrue(
            all(
                target in self.canonical_uids
                for target in self.mapping.values()
            )
        )
        for legacy_uid, record in self.baseline.items():
            self.assertEqual(record["uid"], legacy_uid)
            self.assertEqual(
                self.mapping[legacy_uid],
                ALIAS.get(legacy_uid, legacy_uid),
            )
        for uid in NEW_UIDS:
            self.assertIn(uid, self.canonical_uids)
            self.assertNotIn(uid, self.baseline)
            self.assertNotIn(uid, self.mapping)
        self.assertEqual(
            schema.validate_legacy_uid_map(
                ALIAS, known_uids=self.canonical_uids
            ),
            ALIAS,
        )

    def test_loaders_pin_and_reject_tampered_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            for loader, filename, expected_path in (
                (V.load_canonical, "canonical.json", CANONICAL_PATH),
                (V.load_migration_map, "migration.json", MIGRATION_MAP_PATH),
                (V.load_legacy_baseline, "legacy.json", LEGACY_BASELINE_PATH),
            ):
                path = tmpdir / filename
                path.write_bytes(expected_path.read_bytes()[:-1] + b" ")
                self._assert_verification_error(loader, path)
                self._assert_verification_error(loader, tmpdir / "missing")

        malformed = copy.deepcopy(self.baseline)
        malformed.pop("kabir_shabad_1")
        self._assert_verification_error(
            V._validate_legacy_baseline, malformed
        )

        malformed = copy.deepcopy(self.baseline)
        malformed["kabir_shabad_1"]["uid"] = "kabir_shabad_999"
        self._assert_verification_error(
            V._validate_legacy_baseline, malformed
        )

        malformed = copy.deepcopy(self.baseline)
        malformed["kabir_shabad_1"]["genre"] = "not_a_genre"
        self._assert_verification_error(
            V._validate_legacy_baseline, malformed
        )

    def test_validate_map_rejects_missing_extra_wrong_and_alias_mutations(self):
        cases = []
        missing = dict(self.mapping)
        missing.pop("kabir_shabad_1")
        cases.append(missing)

        extra = dict(self.mapping)
        extra["kabir_shabad_999"] = "kabir_shabad_999"
        cases.append(extra)

        wrong = dict(self.mapping)
        wrong["kabir_shabad_1"] = "kabir_shabad_2"
        cases.append(wrong)

        wrong_alias = dict(self.mapping)
        wrong_alias["kabir_ramaini_1"] = "kabir_pad_1"
        cases.append(wrong_alias)

        identity_alias = dict(self.mapping)
        identity_alias["kabir_ramaini_1"] = "kabir_ramaini_1"
        cases.append(identity_alias)

        bad_type = dict(self.mapping)
        bad_type["kabir_shabad_1"] = 1
        cases.append(bad_type)

        for index, mutated in enumerate(cases):
            with self.subTest(case=index):
                self._assert_verification_error(
                    V.validate_legacy_uid_map,
                    mutated,
                    self.document,
                    self.migration_map,
                    self.baseline,
                )
        self._assert_verification_error(
            V.validate_legacy_uid_map,
            list(self.mapping.items()),
            self.document,
            self.migration_map,
            self.baseline,
        )

    def test_canonical_compatibility_tamper_rejected(self):
        mutated = copy.deepcopy(self.document)
        compatibility = mutated["metadata"]["legacy_uid_compatibility"]
        original = copy.deepcopy(compatibility)
        mutations = (
            ("legacy_work_total", 561),
            ("legacy_counts_by_genre", {"shabad": 150}),
            ("legacy_uids_preserved_in_manifest", 560),
            ("legacy_preserved_counts_by_genre", {"shabad": 149}),
            ("aliases", {}),
            ("aliases", {"kabir_ramaini_1": "kabir_pad_1"}),
            ("aliases", {"kabir_shabad_1": "kabir_pad_16"}),
            ("new_canonical_work_uids", ["kabir_pad_18", "kabir_shabad_26"]),
            ("new_canonical_work_uids", ["kabir_shabad_26"]),
            ("manifest_work_total", 562),
            ("equation", " "),
        )
        for field, value in mutations:
            with self.subTest(field=field, value=value):
                compatibility.clear()
                compatibility.update(copy.deepcopy(original))
                compatibility[field] = value
                self._assert_verification_error(
                    V._validate_canonical_compatibility, mutated
                )
                with self.assertRaises(V.CanonicalVerificationError):
                    V.verify_canonical(
                        mutated,
                        self.migration_map,
                        legacy_baseline=self.baseline,
                        check_stages=False,
                    )
        compatibility.clear()
        compatibility.update(original)

        duplicate = copy.deepcopy(self.document)
        duplicate["works"][1]["uid"] = duplicate["works"][0]["uid"]
        self._assert_verification_error(
            V._validate_canonical_compatibility, duplicate
        )

    def test_migration_map_tamper_rejected(self):
        copied = copy.deepcopy(self.migration_map)
        records = copied["works"]
        by_uid = {record["legacy_uid"]: record for record in records}

        other_target = by_uid["kabir_shabad_1"]["canonical_work_uid"]
        by_uid["kabir_shabad_1"]["canonical_work_uid"] = "kabir_shabad_2"
        self._assert_verification_error(
            V._validate_migration_source,
            self.document,
            copied,
            self.baseline,
        )
        by_uid["kabir_shabad_1"]["canonical_work_uid"] = other_target

        by_uid["kabir_shabad_1"]["work_mapping_status"] = "alias_duplicate"
        self._assert_verification_error(
            V._validate_migration_source,
            self.document,
            copied,
            self.baseline,
        )
        by_uid["kabir_shabad_1"]["work_mapping_status"] = "mapped_retained"

        by_uid["kabir_ramaini_1"]["work_mapping_status"] = "mapped_retained"
        self._assert_verification_error(
            V._validate_migration_source,
            self.document,
            copied,
            self.baseline,
        )
        by_uid["kabir_ramaini_1"]["work_mapping_status"] = "alias_duplicate"

        by_uid["kabir_salok_1"]["genre"] = "shabad"
        self._assert_verification_error(
            V._validate_migration_source,
            self.document,
            copied,
            self.baseline,
        )
        by_uid["kabir_salok_1"]["genre"] = "salok"

        duplicate_uid = copy.deepcopy(by_uid["kabir_shabad_1"])
        records.append(duplicate_uid)
        self._assert_verification_error(
            V._validate_migration_source,
            self.document,
            copied,
            self.baseline,
        )

    def test_baseline_uid_coverage_tamper_rejected(self):
        mutated = copy.deepcopy(self.baseline)
        record = mutated.pop("kabir_shabad_1")
        record["uid"] = "kabir_shabad_999"
        mutated["kabir_shabad_999"] = record
        with self.assertRaises(V.CanonicalVerificationError):
            V.build_legacy_uid_map(
                self.document, self.migration_map, mutated
            )

        swapped = copy.deepcopy(self.baseline)
        swapped["kabir_shabad_1"]["genre"] = "salok"
        swapped["kabir_salok_1"]["genre"] = "shabad"
        with self.assertRaises(V.CanonicalVerificationError):
            V.build_legacy_uid_map(
                self.document, self.migration_map, swapped
            )

    def test_verify_canonical_report_contract(self):
        report = V.verify_canonical(
            self.document,
            self.migration_map,
            legacy_baseline=self.baseline,
        )
        self.assertEqual(
            list(report),
            [
                "schema_version",
                "generator",
                "source",
                "migration_map",
                "legacy_baseline",
                "legacy_uid_map",
                "staged_markdown",
                "checks",
            ],
        )
        self.assertEqual(report["schema_version"], schema.SCHEMA_VERSION)
        self.assertEqual(report["generator"], V.GENERATOR)
        self.assertEqual(
            report["source"],
            {
                "path": "data/kabir/canonical/kabir_canonical.json",
                "sha256": CANONICAL_SHA256,
            },
        )
        self.assertEqual(
            report["migration_map"],
            {
                "path": "data/kabir/canonical/migration_map.json",
                "sha256": MIGRATION_MAP_SHA256,
            },
        )
        self.assertEqual(
            report["legacy_baseline"],
            {
                "path": "data/kabir/canonical/legacy_baseline.json",
                "sha256": LEGACY_BASELINE_SHA256,
                "works": 562,
            },
        )
        self.assertEqual(
            report["legacy_uid_map"],
            {
                "path": "data/kabir/canonical/legacy_uid_map.json",
                "sha256": LEGACY_MAP_SHA256,
                "legacy_work_total": 562,
                "resolved_identity": 561,
                "resolved_alias": 1,
                "canonical_work_total": 563,
                "new_canonical_work_uids": 2,
                "unresolved": 0,
            },
        )
        markdown = report["staged_markdown"]
        self.assertEqual(
            markdown["stage_dir"],
            "data/kabir/canonical/staged/content/kabir",
        )
        self.assertEqual(
            list(markdown["volumes"]),
            ["shabad", "salok", "doha", "ramaini", "sakhi", "pad"],
        )
        for genre, expected in EXPECTED_VOLUME_STATS.items():
            volume = self.document["metadata"]["published_volumes"]
            volume = next(
                item for item in volume if item["genre"] == genre
            )
            self.assertEqual(
                markdown["volumes"][genre],
                {
                    "path": (
                        "data/kabir/canonical/staged/content/kabir/"
                        + Path(volume["file"]).name
                    ),
                    **expected,
                },
            )
        self.assertEqual(
            markdown["totals"],
            {
                "volumes": 6,
                "anchors": 563,
                "toc_links": 563,
                "links_resolved": 563,
                "footnote_references": 354,
                "footnote_definitions": 354,
            },
        )
        self.assertEqual(
            report["checks"], {key: True for key in V.CHECK_KEYS}
        )
        self.assertEqual(report["checks"], V.verify_canonical()["checks"])
        self.assertEqual(
            markdown,
            V.verify_staged_markdown_links(self.document),
        )

    def test_stage_freshness_checks_invoked(self):
        with mock.patch.object(
            publish_content_stage,
            "check_content_stage",
            side_effect=publish_content_stage.ContentStageError("stale"),
        ):
            with self.assertRaises(V.CanonicalVerificationError):
                V.verify_canonical(
                    self.document,
                    self.migration_map,
                    legacy_baseline=self.baseline,
                )
            report = V.verify_canonical(
                self.document,
                self.migration_map,
                legacy_baseline=self.baseline,
                check_stages=False,
            )
            self.assertTrue(all(report["checks"].values()))

        with mock.patch.object(
            publish_web_stage,
            "check_web_stage",
            side_effect=publish_web_stage.WebStageError("stale"),
        ):
            with self.assertRaises(V.CanonicalVerificationError):
                V.verify_canonical(
                    self.document,
                    self.migration_map,
                    legacy_baseline=self.baseline,
                )

    def test_staged_markdown_tamper_rejections(self):
        filename = "Sant_Kabir_Shabad_Trilingual.md"
        scenarios = (
            (
                "missing anchor",
                lambda text: text.replace(
                    '<a name="shabad-1"></a>', "", 1
                ),
                "work anchors disagree",
            ),
            (
                "duplicate anchor",
                lambda text: text.replace(
                    '<a name="shabad-2"></a>',
                    '<a name="shabad-1"></a>',
                    1,
                ),
                "duplicate work anchors",
            ),
            (
                "broken toc target",
                lambda text: text.replace(
                    "](#shabad-1)", "](#missing-anchor)", 1
                ),
                "table-of-contents links do not match anchors",
            ),
            (
                "broken relative link",
                lambda text: text + "\n[broken](Missing.md#foo)\n",
                "broken relative link",
            ),
            (
                "broken cross-file anchor",
                lambda text: text
                + "\n[cross]("
                "Sant_Kabir_Granthavali_Pad_Trilingual.md#pad-999)\n",
                "broken cross-file anchor",
            ),
            (
                "missing footnote definition",
                lambda text: text + "\n[^missing]\n",
                "footnote references/definitions disagree",
            ),
            (
                "orphan footnote definition",
                lambda text: text + "\n[^orphan]: orphan body\n",
                "footnote references/definitions disagree",
            ),
            (
                "duplicate footnote definition",
                lambda text: text
                + "\n[^dup]: first\n[^dup]: second\n",
                "duplicate footnote definitions",
            ),
        )
        for label, mutate, message in scenarios:
            with self.subTest(label=label):
                with tempfile.TemporaryDirectory() as tmp:
                    content_dir = self._stage_copy(Path(tmp))
                    self._mutate_volume(content_dir, filename, mutate)
                    with self.assertRaisesRegex(
                        V.CanonicalVerificationError, message
                    ):
                        V.verify_staged_markdown_links(
                            self.document, content_dir
                        )

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            content_dir = self._stage_copy(root)
            outside = root / "outside.md"
            outside.write_text("# outside\n", encoding="utf-8")
            self._mutate_volume(
                content_dir,
                filename,
                lambda text: text + "\n[outside](../outside.md)\n",
            )
            with self.assertRaisesRegex(
                V.CanonicalVerificationError, "escapes staged content root"
            ):
                V.verify_staged_markdown_links(self.document, content_dir)

    def test_valid_cross_file_link_and_external_link_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            content_dir = self._stage_copy(Path(tmp))
            self._mutate_volume(
                content_dir,
                "Sant_Kabir_Shabad_Trilingual.md",
                lambda text: text
                + "\n[cross]("
                + "Sant_Kabir_Granthavali_Pad_Trilingual.md#pad-16)\n"
                + "[web](https://example.com/kabir)\n",
            )
            report = V.verify_staged_markdown_links(
                self.document, content_dir
            )
            self.assertEqual(report["totals"]["anchors"], 563)
            self.assertEqual(report["totals"]["toc_links"], 563)
            self.assertEqual(report["totals"]["links_resolved"], 565)
            self.assertEqual(
                report["volumes"]["shabad"]["links_resolved"], 152
            )

    def test_write_temp_output_byte_identical_and_does_not_touch_live(self):
        before = sha256_file(LEGACY_MAP_PATH)
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "legacy_uid_map.json"
            written = V.write_legacy_uid_map(
                output_path=target,
                document=self.document,
                migration_map=self.migration_map,
                legacy_baseline=self.baseline,
            )
            self.assertEqual(written, target)
            self.assertEqual(
                target.read_bytes(), LEGACY_MAP_PATH.read_bytes()
            )
            self.assertEqual(sha256_file(target), LEGACY_MAP_SHA256)
            self.assertEqual(
                V.check_legacy_uid_map(
                    target,
                    document=self.document,
                    migration_map=self.migration_map,
                    legacy_baseline=self.baseline,
                )["unresolved"],
                0,
            )
            target.write_text(
                json.dumps(
                    json.loads(target.read_text(encoding="utf-8")),
                    ensure_ascii=False,
                    indent=2,
                ),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                V.CanonicalVerificationError,
                "formatting is not deterministic",
            ):
                V.check_legacy_uid_map(
                    target,
                    document=self.document,
                    migration_map=self.migration_map,
                    legacy_baseline=self.baseline,
                )
        self.assertEqual(sha256_file(LEGACY_MAP_PATH), before)
        self.assertEqual(before, LEGACY_MAP_SHA256)
        self._assert_verification_error(
            V.check_legacy_uid_map, Path("/nonexistent/legacy_uid_map.json")
        )

    def test_cli_check_direct_path_and_usage(self):
        module = subprocess.run(
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.verify_canonical",
                "--check",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(module.returncode, 0, module.stderr)
        self.assertIn("Canonical verification: PASS --check", module.stdout)
        self.assertIn(
            "legacy UID map 562 = 561 preserved + 1 alias", module.stdout
        )
        self.assertIn("6 staged Markdown volumes", module.stdout)
        self.assertIn("563 anchors", module.stdout)
        self.assertIn("354 footnotes", module.stdout)

        direct = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "kabir" / "canonical"
                    / "verify_canonical.py"),
                "--check",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(direct.returncode, 0, direct.stderr)
        self.assertEqual(direct.stdout, module.stdout)

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            self.assertEqual(V.main(["--bad-option"]), 2)
        self.assertIn("usage:", stderr.getvalue())

    def test_live_baselines_unchanged(self):
        for relative, digest in LIVE_BASELINES.items():
            with self.subTest(path=relative):
                self.assertEqual(sha256_file(ROOT / relative), digest)


if __name__ == "__main__":
    unittest.main()
