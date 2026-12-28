# -*- coding: utf-8 -*-
"""Focused tests for Phase 1.8 extraction audit and hygiene scans."""

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import extract_sources, schema  # noqa: E402


class ExtractionAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = extract_sources.extract_all_documents()
        cls.report = extract_sources.audit_raw_collections(cls.documents)

    def test_expected_eight_collections_counts_and_clean_checks(self):
        report = self.report
        self.assertTrue(report["ok"], report["issues"])
        self.assertEqual(report["report"], "extraction_audit")
        expected_files = [
            "sggs_shabads.json",
            "sggs_saloks.json",
            "granthavali_pads.json",
            "granthavali_sakhis.json",
            "granthavali_ramainis.json",
            "pad_parishisht.json",
            "sakhi_parishisht.json",
            "popular_dohas.json",
        ]
        self.assertEqual(
            [entry["file"] for entry in report["collections"]], expected_files
        )

        expected_counts = {
            "sggs_shabads.json": {
                "records": 150,
                "main_lines": 1689,
                "notes": 1,
                "variants": 0,
                "source_files": 1,
            },
            "sggs_saloks.json": {
                "records": 245,
                "main_lines": 490,
                "notes": 1,
                "variants": 0,
                "source_files": 1,
            },
            "granthavali_pads.json": {
                "records": 404,
                "main_lines": 2907,
                "notes": 29,
                "variants": 4,
                "source_files": 19,
            },
            "granthavali_sakhis.json": {
                "records": 807,
                "main_lines": 1618,
                "notes": 177,
                "variants": 137,
                "source_files": 60,
            },
            "granthavali_ramainis.json": {
                "records": 7,
                "main_lines": 541,
                "notes": 0,
                "variants": 0,
                "source_files": 1,
            },
            "pad_parishisht.json": {
                "records": 221,
                "main_lines": 1739,
                "notes": 1,
                "variants": 0,
                "source_files": 1,
            },
            "sakhi_parishisht.json": {
                "records": 192,
                "main_lines": 384,
                "notes": 0,
                "variants": 0,
                "source_files": 1,
            },
            "popular_dohas.json": {
                "records": 84,
                "main_lines": 168,
                "notes": 0,
                "variants": 0,
                "source_files": 1,
            },
        }
        for entry in report["collections"]:
            counts = entry["counts"]
            expected = expected_counts[entry["file"]]
            for field, value in expected.items():
                self.assertEqual(counts[field], value, (entry["file"], field))
            self.assertEqual(entry["issue_count"], 0, entry["file"])
            self.assertEqual(entry["checks"]["html_leakage_count"], 0)
            self.assertEqual(entry["checks"]["nav_leakage_count"], 0)
            self.assertEqual(entry["checks"]["unbalanced_marker_count"], 0)
            for check in (
                "metadata_valid",
                "counts_valid",
                "reported_counts_valid",
                "source_hashes_valid",
                "schema_valid",
                "deterministic",
                "artifact_matches_fresh",
            ):
                self.assertTrue(entry["checks"][check], (entry["file"], check))

        self.assertEqual(
            report["totals"],
            {
                "collections": 8,
                "records": 2110,
                "main_lines": 9536,
                "notes": 209,
                "variants": 141,
                "frontmatter": 5,
                "source_file_references": 85,
                "unique_source_files": 83,
                "bytes": 2564172,
            },
        )
        self.assertEqual(report["issues"], [])
        checks = report["checks"]
        for check in (
            "expected_collections",
            "metadata_valid",
            "counts_valid",
            "reported_counts_valid",
            "source_hashes_valid",
            "schema_valid",
            "deterministic",
            "artifacts_match_fresh",
        ):
            self.assertTrue(checks[check], check)
        self.assertEqual(checks["html_leakage_count"], 0)
        self.assertEqual(checks["nav_leakage_count"], 0)
        self.assertEqual(checks["unbalanced_marker_count"], 0)

        typed_text = extract_sources.format_audit_report(report)
        self.assertIn("Extraction audit: PASS", typed_text)
        self.assertIn("html_leakage=0 nav_leakage=0 unbalanced_markers=0", typed_text)

    def test_checksums_match_all_raw_artifacts_and_aggregate(self):
        checksum_entries = []
        for entry in self.report["collections"]:
            artifact = entry["artifact"]
            path = ROOT / artifact["path"]
            self.assertTrue(path.is_file(), artifact["path"])
            data = path.read_bytes()
            self.assertEqual(artifact["bytes"], len(data))
            self.assertEqual(
                artifact["sha256"], hashlib.sha256(data).hexdigest()
            )
            checksum_entries.append(
                f"{entry['file']}:{artifact['sha256']}\n"
            )
        self.assertEqual(
            self.report["aggregate_sha256"],
            hashlib.sha256("".join(checksum_entries).encode("utf-8")).hexdigest(),
        )

    def test_targets_match_frozen_schema_constants(self):
        by_file = {
            entry["file"]: entry["targets"]
            for entry in self.report["collections"]
        }
        self.assertEqual(
            by_file["sggs_shabads.json"]["count"],
            schema.TARGET_SGGS_SHABAD_COUNT,
        )
        self.assertEqual(
            by_file["sggs_saloks.json"],
            {
                "count": schema.TARGET_SGGS_SALOK_TOTAL_RECORDS,
                "canonical_count": schema.TARGET_SGGS_SALOK_CANONICAL_COUNT,
                "supplemental_count": schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT,
            },
        )
        self.assertEqual(
            by_file["granthavali_pads.json"]["count"],
            schema.TARGET_GV_MAIN_PAD_COUNT,
        )
        self.assertEqual(
            by_file["granthavali_sakhis.json"]["count"],
            schema.TARGET_GV_MAIN_SAKHI_COUNT,
        )
        self.assertEqual(
            by_file["granthavali_ramainis.json"]["main_line_count"],
            schema.TARGET_GV_RAMAINI_LINE_COUNT,
        )
        self.assertEqual(
            by_file["pad_parishisht.json"]["count"],
            schema.TARGET_PAD_PARISHISHT_COUNT,
        )
        self.assertEqual(
            by_file["sakhi_parishisht.json"]["count"],
            schema.TARGET_SAKHI_PARISHISHT_COUNT,
        )
        self.assertEqual(
            by_file["popular_dohas.json"]["count"],
            schema.TARGET_POPULAR_DOHA_COUNT,
        )

    def test_audit_report_is_deterministic_across_repeated_runs(self):
        second = extract_sources.audit_raw_collections(self.documents)
        first_json = json.dumps(
            self.report, ensure_ascii=False, sort_keys=True
        )
        second_json = json.dumps(second, ensure_ascii=False, sort_keys=True)
        self.assertEqual(first_json, second_json)
        self.assertTrue(second["ok"])

    def test_leakage_scan_detects_html_entities_and_navigation(self):
        document = copy.deepcopy(
            next(
                doc
                for filename, doc in self.documents
                if filename == "popular_dohas.json"
            )
        )
        document["records"][0]["lines"][0] = "<b>कबीर</b> &nbsp;"
        document["records"][1]["lines"][1] = "Dohe Bhagat Kabir Ji in Hindi"
        document["records"][2]["notes"].append(
            {
                "kind": "note",
                "text": "मुख्य पृष्ठ पर जाएँ",
                "source_ref": "test#note",
            }
        )
        issues = extract_sources.scan_document_leakage(
            "popular_dohas.json", document
        )
        kinds = [issue["kind"] for issue in issues]
        self.assertIn("html_leakage", kinds)
        self.assertIn("nav_leakage", kinds)
        self.assertGreaterEqual(kinds.count("html_leakage"), 1)
        self.assertGreaterEqual(kinds.count("nav_leakage"), 2)

    def test_marker_scan_detects_malformed_missing_and_orphan_markers(self):
        base = next(
            doc
            for filename, doc in self.documents
            if filename == "pad_parishisht.json"
        )

        malformed = copy.deepcopy(base)
        malformed["records"][0]["end_marker"]["raw"] = "।1"
        issues = extract_sources.scan_document_markers(
            "pad_parishisht.json", malformed
        )
        self.assertTrue(
            any("invalid marker shape" in issue["detail"] for issue in issues)
        )

        missing = copy.deepcopy(base)
        missing["records"][0]["end_marker"] = None
        issues = extract_sources.scan_document_markers(
            "pad_parishisht.json", missing
        )
        self.assertTrue(
            any("has no end_marker metadata" in issue["detail"] for issue in issues)
        )

        mismatched = copy.deepcopy(base)
        mismatched["records"][0]["end_marker"]["numbers"] = [999]
        issues = extract_sources.scan_document_markers(
            "pad_parishisht.json", mismatched
        )
        self.assertTrue(
            any("raw/numbers mismatch" in issue["detail"] for issue in issues)
        )

    def test_leakage_scanner_ignores_provenance_paths(self):
        document = {
            "source_files": [
                {"path": "data/kabir/raw/html/Pad-Parishisht-Bhakt-Kabir-Ji.html"}
            ],
            "records": [
                {
                    "composition_id": "x_1",
                    "source_ref": "Pad-Parishisht-Bhakt-Kabir-Ji.html#1",
                    "sources": [
                        {
                            "collection": "pad_parishisht",
                            "ref": "Pad-Parishisht-Bhakt-Kabir-Ji.html#1",
                        }
                    ],
                    "lines": ["कबीर वचन ॥1॥"],
                }
            ],
        }
        self.assertEqual(
            extract_sources.scan_document_leakage("x.json", document), []
        )


if __name__ == "__main__":
    unittest.main()
