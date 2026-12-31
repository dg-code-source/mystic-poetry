# -*- coding: utf-8 -*-
"""Focused tests for Phase 5.2 live Markdown volume publication."""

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

from scripts.kabir.canonical import (  # noqa: E402
    publish_content_live as LIVE,
    publish_content_stage as STAGE,
)

LIVE_FILES = {
    "content/kabir/Sant_Kabir_Shabad_Trilingual.md": (
        ROOT / "content" / "kabir" / "Sant_Kabir_Shabad_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        ROOT / "content" / "kabir" / "Sant_Kabir_Salok_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        ROOT / "content" / "kabir" / "Sant_Kabir_Dohe_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        ROOT / "content" / "kabir" / "Sant_Kabir_Ramaini_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        ROOT
        / "content"
        / "kabir"
        / "Sant_Kabir_Granthavali_Sakhi_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        ROOT
        / "content"
        / "kabir"
        / "Sant_Kabir_Granthavali_Pad_Trilingual.md"
    ),
}
STAGED_FILES = {
    relative: STAGE.STAGE_ROOT / relative for relative in LIVE_FILES
}
LIVE_SHA256 = {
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


class ContentLiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bundle = STAGE.build_content_bundle()

    def test_live_files_match_reviewed_staged_bundle(self):
        for relative, path in LIVE_FILES.items():
            self.assertEqual(sha256_file(path), LIVE_SHA256[relative])
            self.assertEqual(
                path.read_text(encoding="utf-8"),
                self.bundle["files"][relative],
            )
            self.assertEqual(
                sha256_file(path),
                sha256_file(STAGED_FILES[relative]),
            )
        self.assertEqual(
            sorted(path.name for path in LIVE.LIVE_CONTENT_DIR.glob("*.md")),
            sorted(Path(relative).name for relative in LIVE_FILES),
        )

    def test_check_live_report_contract(self):
        with mock.patch.object(
            LIVE, "build_live_bundle", return_value=self.bundle
        ):
            report = LIVE.check_live_content()
        self.assertEqual(report["live_dir"], "content/kabir")
        self.assertEqual(
            report["stage_dir"],
            "data/kabir/canonical/staged/content/kabir",
        )
        self.assertEqual(report["totals"], self.bundle["report"]["totals"])
        self.assertEqual(report["totals"]["volumes"], 6)
        self.assertEqual(report["totals"]["works"], 563)
        self.assertEqual(report["totals"]["compositions"], 1746)
        self.assertEqual(report["totals"]["main_lines"], 7752)
        self.assertEqual(report["totals"]["notes"], 209)
        self.assertEqual(report["totals"]["variants"], 141)
        self.assertEqual(report["totals"]["attributions"], 4)
        self.assertTrue(all(report["checks"].values()))
        self.assertEqual(report["markdown"]["totals"]["anchors"], 563)
        self.assertEqual(report["markdown"]["totals"]["toc_links"], 563)
        self.assertEqual(
            report["markdown"]["totals"]["footnote_references"], 354
        )
        self.assertEqual(
            report["markdown"]["totals"]["footnote_definitions"], 354
        )
        genre_by_file = {
            volume["file"]: volume["genre"]
            for volume in self.bundle["report"]["volumes"]
        }
        self.assertEqual(set(report["outputs"]), set(genre_by_file.values()))
        for relative in LIVE_FILES:
            name = Path(relative).name
            output = report["outputs"][genre_by_file[relative]]
            self.assertEqual(output["path"], f"content/kabir/{name}")
            self.assertEqual(output["sha256"], LIVE_SHA256[relative])
            self.assertEqual(
                output["bytes"],
                len(self.bundle["files"][relative].encode("utf-8")),
            )

    def test_temp_live_write_check_and_tamper_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            live_dir = Path(tmp) / "live"
            written = LIVE.write_live_content(
                self.bundle, live_dir=live_dir
            )
            self.assertEqual(set(written), set(LIVE_FILES))
            for relative, path in written.items():
                self.assertEqual(
                    path.read_text(encoding="utf-8"),
                    self.bundle["files"][relative],
                )
            with mock.patch.object(
                LIVE, "build_live_bundle", return_value=self.bundle
            ):
                report = LIVE.check_live_content(live_dir=live_dir)
                self.assertEqual(
                    report["live_dir"], live_dir.resolve().as_posix()
                )

                # Rerun is idempotent.
                LIVE.write_live_content(self.bundle, live_dir=live_dir)
                before = {
                    rel: sha256_file(Path(written[rel]))
                    for rel in written
                }
                LIVE.write_live_content(self.bundle, live_dir=live_dir)
                after = {
                    rel: sha256_file(Path(written[rel]))
                    for rel in written
                }
                self.assertEqual(before, after)

                tampered = live_dir / "Sant_Kabir_Dohe_Trilingual.md"
                tampered.write_text("tampered\n", encoding="utf-8")
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.check_live_content(live_dir=live_dir)

                LIVE.write_live_content(self.bundle, live_dir=live_dir)
                missing = live_dir / "Sant_Kabir_Ramaini_Trilingual.md"
                missing.unlink()
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.check_live_content(live_dir=live_dir)

                LIVE.write_live_content(self.bundle, live_dir=live_dir)
                (live_dir / "Extraneous.md").write_text(
                    "extra\n", encoding="utf-8"
                )
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.check_live_content(live_dir=live_dir)

    def test_directory_and_bundle_guards(self):
        for bad_dir in (
            ROOT,
            LIVE.LIVE_ROOT,
            STAGE.STAGE_ROOT,
            STAGE.CONTENT_STAGE_DIR,
        ):
            with self.assertRaises(LIVE.ContentLiveError):
                LIVE.write_live_content(self.bundle, live_dir=bad_dir)
            with mock.patch.object(
                LIVE, "build_live_bundle", return_value=self.bundle
            ):
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.check_live_content(live_dir=bad_dir)

        report = copy.deepcopy(self.bundle["report"])
        for malformed in (
            {},
            {"files": {}, "report": report},
            {
                "files": {
                    **copy.deepcopy(self.bundle["files"]),
                    "content/kabir/Extra.md": "x\n",
                },
                "report": report,
            },
            {
                "files": {
                    **copy.deepcopy(self.bundle["files"]),
                    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": "",
                },
                "report": report,
            },
            {
                "files": {"outside/leak.md": "x\n"},
                "report": report,
            },
            {
                "files": {
                    "content/kabir/Sant_Kabir_Dohe_Trilingual.txt": "x"
                },
                "report": report,
            },
        ):
            with self.assertRaises(LIVE.ContentLiveError):
                LIVE.write_live_content(malformed)

    def test_stage_freshness_is_verified_before_live_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(
                STAGE, "REPORT_PATH", Path(tmp) / "missing_report.json"
            ):
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.build_live_bundle()

            tampered_report = Path(tmp) / "report.json"
            tampered_report.write_text("{}\n", encoding="utf-8")
            with mock.patch.object(STAGE, "REPORT_PATH", tampered_report):
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.build_live_bundle()

            missing_stage = (
                ROOT / "data" / "kabir" / "canonical" / "_missing_stage"
            )
            with mock.patch.object(STAGE, "STAGE_ROOT", missing_stage):
                with self.assertRaises(LIVE.ContentLiveError):
                    LIVE.build_live_bundle()

    def test_validate_staged_bundle_checks_report_contract(self):
        bad_bundle = {
            "files": self.bundle["files"],
            "report": {"checks": {"one": False}},
            "info": {},
        }
        with mock.patch.object(
            LIVE.STAGE, "build_content_bundle", return_value=bad_bundle
        ):
            with self.assertRaises(LIVE.ContentLiveError):
                LIVE.build_live_bundle(verify_stage=False)

        with mock.patch.object(
            LIVE.STAGE, "build_content_bundle", return_value={"files": {}}
        ):
            with self.assertRaises(LIVE.ContentLiveError):
                LIVE.build_live_bundle(verify_stage=False)

    def test_cli_paths_usage_and_failure_exit(self):
        with mock.patch.object(LIVE, "check_live_content") as check:
            report = {
                "totals": {
                    "volumes": 6,
                    "works": 563,
                    "compositions": 1746,
                    "main_lines": 7752,
                    "notes": 209,
                    "variants": 141,
                    "attributions": 4,
                },
                "markdown": {
                    "totals": {
                        "anchors": 563,
                        "toc_links": 563,
                        "footnote_references": 354,
                    }
                },
            }
            check.return_value = report
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(LIVE.main(["--check"]), 0)
            self.assertIn("Content live: PASS --check", out.getvalue())
            self.assertIn("563 works", out.getvalue())

        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(LIVE.main(["--bad"]), 2)
        self.assertIn("usage:", err.getvalue())

        with mock.patch.object(
            LIVE,
            "check_live_content",
            side_effect=LIVE.ContentLiveError("forced failure"),
        ), contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(LIVE.main(["--check"]), 1)
        self.assertIn("Content live: FAIL", err.getvalue())

        for command in (
            [
                sys.executable,
                "scripts/kabir/canonical/publish_content_live.py",
                "--check",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.publish_content_live",
                "--check",
            ],
        ):
            with self.subTest(command=command):
                proc = subprocess.run(
                    command,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn("Content live: PASS --check", proc.stdout)

    def test_live_markdown_matches_manifest_and_canonical_counts(self):
        data = json.loads(
            (ROOT / "data" / "kabir" / "kabir_data.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(len(data), 563)
        for relative, path in LIVE_FILES.items():
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("सम्पूर्ण 935", text)
            self.assertNotIn("407 पद", text)
            self.assertNotIn("149 आदि ग्रंथ शब्द", text)
            self.assertNotIn("8 दार्शनिक रमैणी", text)
            self.assertEqual(
                text,
                self.bundle["files"][relative],
            )


if __name__ == "__main__":
    unittest.main()
