# -*- coding: utf-8 -*-
"""Focused tests for Phase 5.1 live web data and manifest publication."""

import contextlib
import copy
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import (  # noqa: E402
    publish_web_live as LIVE,
    publish_web_stage as STAGE,
)

LIVE_FILES = {
    "kabir_data.json": ROOT / "data" / "kabir" / "kabir_data.json",
    "kabir_data.js": ROOT / "data" / "kabir" / "kabir_data.js",
    "kabir_manifest.js": ROOT / "data" / "kabir" / "kabir_manifest.js",
}
STAGED_FILES = {
    name: STAGE.STAGE_DIR / name for name in LIVE_FILES
}
LIVE_SHA256 = {
    "kabir_data.json": (
        "aabd6be1b83f463af67ed849800ccd24a90b605a2142957b54af6ce81f18587c"
    ),
    "kabir_data.js": (
        "46beba0f7aed8d084500c994ff6c1075bb90238aa24980fb68ca609043dcc9a4"
    ),
    "kabir_manifest.js": (
        "9596715e8cd7d575c785e1f6985876218fafa8616c83a33bdfa509e9d65726f7"
    ),
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class WebLiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bundle = STAGE.build_stage_bundle()

    def test_live_files_match_reviewed_staged_bundle(self):
        for name, path in LIVE_FILES.items():
            self.assertEqual(sha256_file(path), LIVE_SHA256[name])
            self.assertEqual(
                path.read_text(encoding="utf-8"),
                self.bundle["files"][name],
            )
            self.assertEqual(
                sha256_file(path),
                sha256_file(STAGED_FILES[name]),
            )

    def test_check_live_report_contract(self):
        with mock.patch.object(
            LIVE, "build_live_bundle", return_value=self.bundle
        ):
            report = LIVE.check_live_web()
        self.assertEqual(report["live_dir"], "data/kabir")
        self.assertEqual(report["stage_dir"], "data/kabir/canonical/staged")
        self.assertEqual(report["totals"], self.bundle["report"]["totals"])
        self.assertEqual(report["totals"]["works"], 563)
        self.assertEqual(report["totals"]["compositions"], 1746)
        self.assertEqual(report["totals"]["main_lines"], 7752)
        self.assertEqual(report["totals"]["notes"], 209)
        self.assertEqual(report["totals"]["variants"], 141)
        self.assertTrue(all(report["checks"].values()))
        self.assertEqual(
            set(report["outputs"]), set(LIVE_FILES)
        )
        for name in LIVE_FILES:
            output = report["outputs"][name]
            self.assertEqual(
                output["path"], f"data/kabir/{name}"
            )
            self.assertEqual(output["sha256"], LIVE_SHA256[name])
            self.assertEqual(
                output["bytes"],
                len(self.bundle["files"][name].encode("utf-8")),
            )

    def test_temp_live_write_check_and_tamper_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            live_dir = Path(tmp) / "live"
            written = LIVE.write_live_web(
                self.bundle, live_dir=live_dir
            )
            self.assertEqual(set(written), set(LIVE_FILES))
            for name, path in written.items():
                self.assertEqual(
                    path.read_text(encoding="utf-8"),
                    self.bundle["files"][name],
                )
            with mock.patch.object(
                LIVE, "build_live_bundle", return_value=self.bundle
            ):
                report = LIVE.check_live_web(live_dir=live_dir)
                self.assertEqual(
                    report["live_dir"], live_dir.resolve().as_posix()
                )

                # Rerun is idempotent.
                LIVE.write_live_web(self.bundle, live_dir=live_dir)
                before = {
                    name: sha256_file(live_dir / name)
                    for name in LIVE_FILES
                }
                LIVE.write_live_web(self.bundle, live_dir=live_dir)
                after = {
                    name: sha256_file(live_dir / name)
                    for name in LIVE_FILES
                }
                self.assertEqual(before, after)

                tampered = live_dir / "kabir_data.json"
                tampered.write_text("tampered\n", encoding="utf-8")
                with self.assertRaises(LIVE.WebLiveError):
                    LIVE.check_live_web(live_dir=live_dir)

                LIVE.write_live_web(self.bundle, live_dir=live_dir)
                missing = live_dir / "kabir_manifest.js"
                missing.unlink()
                with self.assertRaises(LIVE.WebLiveError):
                    LIVE.check_live_web(live_dir=live_dir)

    def test_directory_and_bundle_guards(self):
        for bad_dir in (ROOT, STAGE.STAGE_DIR):
            with self.assertRaises(LIVE.WebLiveError):
                LIVE.write_live_web(self.bundle, live_dir=bad_dir)
            with mock.patch.object(
                LIVE, "build_live_bundle", return_value=self.bundle
            ):
                with self.assertRaises(LIVE.WebLiveError):
                    LIVE.check_live_web(live_dir=bad_dir)

        for malformed in (
            {},
            {"files": {}},
            {
                "files": {
                    **copy.deepcopy(self.bundle["files"]),
                    "extra.txt": "x",
                }
            },
            {
                "files": {
                    **copy.deepcopy(self.bundle["files"]),
                    "kabir_data.json": "",
                }
            },
        ):
            with self.assertRaises(LIVE.WebLiveError):
                LIVE.write_live_web(malformed)

    def test_stage_freshness_is_verified_before_live_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(
                STAGE, "REPORT_PATH", Path(tmp) / "missing_report.json"
            ):
                with self.assertRaises(LIVE.WebLiveError):
                    LIVE.build_live_bundle()

    def test_cli_paths_usage_and_failure_exit(self):
        with mock.patch.object(LIVE, "check_live_web") as check:
            report = {
                "totals": {
                    "works": 563,
                    "compositions": 1746,
                    "main_lines": 7752,
                    "notes": 209,
                    "variants": 141,
                }
            }
            check.return_value = report
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(LIVE.main(["--check"]), 0)
            self.assertIn("Web live: PASS --check", out.getvalue())
            self.assertIn("563 works", out.getvalue())

        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(LIVE.main(["--bad"]), 2)
        self.assertIn("usage:", err.getvalue())

        with mock.patch.object(
            LIVE,
            "check_live_web",
            side_effect=LIVE.WebLiveError("forced failure"),
        ), contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(LIVE.main(["--check"]), 1)
        self.assertIn("Web live: FAIL", err.getvalue())

    def test_validate_live_bundle_checks_web_report_contract(self):
        with self.assertRaises(LIVE.WebLiveError):
            LIVE.build_live_bundle(
                copy.deepcopy(self.bundle["data"]), verify_stage=False
            )

        bad_bundle = {
            "files": self.bundle["files"],
            "report": {"checks": {"one": False}},
            "data": {},
            "manifest": [],
        }
        with mock.patch.object(
            LIVE.STAGE,
            "build_stage_bundle",
            return_value=bad_bundle,
        ):
            with self.assertRaises(LIVE.WebLiveError):
                LIVE.build_live_bundle(verify_stage=False)

        with mock.patch.object(
            LIVE.STAGE,
            "build_stage_bundle",
            return_value={"files": {}},
        ):
            with self.assertRaises(LIVE.WebLiveError):
                LIVE.build_live_bundle(verify_stage=False)

    def test_manifest_data_parity_in_live_files(self):
        data = json.loads(
            LIVE_FILES["kabir_data.json"].read_text(encoding="utf-8")
        )
        manifest_text = LIVE_FILES["kabir_manifest.js"].read_text(
            encoding="utf-8"
        )
        prefix = STAGE._manifest_js_header(len(data))
        self.assertTrue(manifest_text.startswith(prefix))
        self.assertTrue(manifest_text.endswith(";\n"))
        manifest = json.loads(manifest_text[len(prefix) : -2])
        self.assertEqual(
            [entry["uid"] for entry in manifest], list(data.keys())
        )


if __name__ == "__main__":
    unittest.main()
