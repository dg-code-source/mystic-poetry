# -*- coding: utf-8 -*-
"""Focused tests for Phase 6.1 legacy pipeline cleanup."""

import hashlib
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LEGACY_DIR = ROOT / "scripts" / "kabir"

REMOVED_MODULES = (
    "kabir_shabad_data",
    "kabir_salok_data",
    "kabir_granthavali_data",
    "kabir_doha_data",
    "saloks_part1",
    "saloks_part2",
    "saloks_part3",
    "saloks_part4",
    "saloks_001_060",
    "dohas_21_50",
    "dohas_51_84",
)

CONVERTED_SCRIPTS = (
    "02_parse_kabir_raw.py",
    "04_build_kabir_translations.py",
    "05_build_kabir_manifest.py",
    "06_compile_kabir_markdown.py",
    "07_format_kabir_web_data.py",
    "align_kabir_translations.py",
    "build_dohas_dataset.py",
    "build_granthavali_dataset.py",
    "build_saloks_dataset.py",
    "build_shabads_dataset.py",
    "repair_kabir_glosses.py",
)

WRAPPER_CHECKS = (
    "build_shabads_dataset.py",
    "build_saloks_dataset.py",
    "build_dohas_dataset.py",
    "build_granthavali_dataset.py",
    "05_build_kabir_manifest.py",
    "06_compile_kabir_markdown.py",
    "07_format_kabir_web_data.py",
)

STUBS = (
    "04_build_kabir_translations.py",
    "align_kabir_translations.py",
    "repair_kabir_glosses.py",
)

PROTECTED_FILES = (
    ROOT / "data" / "kabir" / "kabir_data.json",
    ROOT / "data" / "kabir" / "kabir_data.js",
    ROOT / "data" / "kabir" / "kabir_manifest.js",
    ROOT / "data" / "kabir" / "kabir_lexicon.json",
    ROOT / "data" / "kabir" / "gloss_repair_map.json",
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json",
    *sorted((ROOT / "data" / "kabir" / "canonical" / "raw").glob("*.json")),
    *sorted((ROOT / "content" / "kabir").glob("*.md")),
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def protected_hashes() -> dict[str, str]:
    return {str(path.relative_to(ROOT)): sha256(path) for path in PROTECTED_FILES}


class LegacyPipelineCleanupTests(unittest.TestCase):
    def run_script(self, filename: str, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(LEGACY_DIR / filename), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )

    def test_removed_hand_authored_modules_are_gone_and_unreferenced(self):
        for module in REMOVED_MODULES:
            path = LEGACY_DIR / f"{module}.py"
            self.assertFalse(path.exists(), f"legacy module still present: {path}")
        import_pattern = re.compile(
            r"^\s*(?:from|import)\s+("
            + "|".join(re.escape(name) for name in REMOVED_MODULES)
            + r")\b",
            re.MULTILINE,
        )
        for path in sorted(LEGACY_DIR.glob("*.py")):
            source = path.read_text(encoding="utf-8")
            self.assertIsNone(
                import_pattern.search(source),
                f"{path.name} still imports a removed legacy module",
            )

    def test_converted_scripts_are_thin_wrappers_without_file_writes(self):
        for filename in CONVERTED_SCRIPTS:
            source = (LEGACY_DIR / filename).read_text(encoding="utf-8")
            self.assertTrue(
                "scripts.kabir.canonical" in source
                or "scripts/kabir/canonical" in source,
                filename,
            )
            for forbidden in ("open(", "json.dump", "write_text(", "write_bytes("):
                self.assertNotIn(
                    forbidden,
                    source,
                    f"{filename} must not write directly ({forbidden})",
                )

    def test_wrapper_check_mode_delegates_without_live_changes(self):
        before = protected_hashes()
        for filename in WRAPPER_CHECKS:
            with self.subTest(filename=filename):
                proc = self.run_script(filename, "--check")
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn("PASS --check", proc.stdout)
        self.assertEqual(protected_hashes(), before)

    def test_extraction_wrapper_reruns_canonical_extraction(self):
        before = protected_hashes()
        proc = self.run_script("02_parse_kabir_raw.py")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("sggs_shabad: 150 records", proc.stdout)
        self.assertIn("Extraction audit: PASS", proc.stdout)
        self.assertEqual(protected_hashes(), before)

    def test_deprecated_live_mutation_stubs_refuse(self):
        before = protected_hashes()
        cases = (
            ("04_build_kabir_translations.py", ()),
            ("align_kabir_translations.py", ()),
            ("align_kabir_translations.py", ("--write",)),
            ("repair_kabir_glosses.py", ()),
            ("repair_kabir_glosses.py", ("--write",)),
        )
        for filename, args in cases:
            with self.subTest(filename=filename, args=args):
                proc = self.run_script(filename, *args)
                self.assertEqual(proc.returncode, 2)
                self.assertIn("DEPRECATED", proc.stderr)
        self.assertEqual(protected_hashes(), before)

    def test_one_off_inspection_scripts_do_not_overwrite_sources(self):
        for path in sorted(LEGACY_DIR.glob("inspect_*.py")):
            source = path.read_text(encoding="utf-8")
            self.assertNotRegex(
                source,
                r"open\([^)]*['\"](?:w|a|wb|w\+)['\"]",
                f"{path.name} must not write cached source files",
            )
        for filename in ("01_inspect_kabir.py", "inspect_sggs_and_popular.py"):
            source = (LEGACY_DIR / filename).read_text(encoding="utf-8")
            self.assertNotRegex(
                source,
                r"open\([^)]*['\"](?:w|a|wb|w\+)['\"]",
                f"{filename} must not write cached source files",
            )

    def test_readme_documents_canonical_pipeline(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for token in (
            "scripts.kabir.canonical.extract_sources",
            "scripts.kabir.canonical.reconcile",
            "scripts/kabir/canonical/curate_shabads.py",
            "scripts/kabir/canonical/audit_content_gaps.py",
            "scripts/kabir/canonical/build_canonical.py",
            "scripts/kabir/canonical/publish_web_stage.py",
            "scripts/kabir/canonical/publish_content_stage.py",
            "scripts/kabir/canonical/verify_canonical.py --check",
            "scripts/kabir/canonical/publish_web_live.py",
            "scripts/kabir/canonical/publish_content_live.py",
            "scripts/audit_all_translations.py --poet kabir --summary",
            "scripts/verify_entire_archive.py",
        ):
            self.assertIn(token, readme)


if __name__ == "__main__":
    unittest.main()
