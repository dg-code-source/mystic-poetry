# -*- coding: utf-8 -*-
"""Focused tests for Phase 3.10 staged content-gap audit."""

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
from scripts.kabir.canonical import audit_content_gaps, schema  # noqa: E402

ARTIFACT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "content_gap_audit.json"
)
ARTIFACT_SHA256 = (
    "0d9c5782cdc18c05c9dfa05d2fcc4182e262f2dab0d59017d8cc3f0bd4b1070f"
)

CURATED_SHA256 = {
    "shabad": "97bb9026fa895ae2702f79fffe745dd6c148f882c665e15823b4f07b100e033d",
    "salok": "6a45dc6c9eeab5898e616270a9389082ad91aab13efe5df2b94983992c400171",
    "doha": "41e57fdf9857f5e798ea8487c6adb89e044489f82e588ac8c63c6729e60f1a55",
    "ramaini": "038e3206b70307d08b7f078e85c93c9abae4bad36482357690595883d948a5c3",
    "sakhi": "9b82b8896b2c554bb3d345064031cfa784aef64c35da221b559f1602771e9c0a",
    "pad": "87faa90d99b3849f0d3121df76ac63dde8c793be222eb2f5847aba205024509a",
}

GENRE_EXPECTED = {
    "shabad": {
        "works": 150,
        "compositions": 150,
        "main_lines": 1689,
        "notes": 1,
        "variants": 0,
    },
    "salok": {
        "works": 245,
        "compositions": 245,
        "main_lines": 490,
        "notes": 1,
        "variants": 0,
    },
    "doha": {
        "works": 84,
        "compositions": 84,
        "main_lines": 168,
        "notes": 0,
        "variants": 0,
    },
    "ramaini": {
        "works": 7,
        "compositions": 7,
        "main_lines": 541,
        "notes": 0,
        "variants": 0,
    },
    "sakhi": {
        "works": 59,
        "compositions": 807,
        "main_lines": 1618,
        "notes": 177,
        "variants": 137,
    },
    "pad": {
        "works": 18,
        "compositions": 453,
        "main_lines": 3246,
        "notes": 30,
        "variants": 4,
    },
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ContentGapAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (
            cls.curated,
            cls.raw,
            cls.reconciliation,
            cls.snapshot,
        ) = audit_content_gaps.load_inputs()
        cls.report = audit_content_gaps.audit_inputs(
            cls.curated, cls.raw, cls.reconciliation, cls.snapshot
        )
        cls.curated_composition_ids = {
            composition["composition_id"]
            for document in cls.curated.values()
            for work in document["works"]
            for composition in work["compositions"]
        }

    def _audit(self, *, curated=None, raw=None, reconciliation=None):
        return audit_content_gaps.audit_inputs(
            self.curated if curated is None else curated,
            self.raw if raw is None else raw,
            self.reconciliation if reconciliation is None else reconciliation,
            self.snapshot,
        )

    def _issues_of_kind(self, report, kind):
        return [
            issue for issue in report["issues"] if issue["kind"] == kind
        ]

    def assertHasIssue(self, report, kind, **attributes):
        matches = []
        for issue in report["issues"]:
            if issue["kind"] != kind:
                continue
            if all(issue.get(key) == value for key, value in attributes.items()):
                matches.append(issue)
        self.assertTrue(
            matches,
            f"missing issue {kind!r} {attributes!r}; "
            f"kinds={sorted({issue['kind'] for issue in report['issues']})}",
        )
        return matches[0]

    def test_report_passes_with_frozen_inventory_checks_and_snapshot(self):
        report = self.report
        self.assertTrue(report["ok"], report["issues"])
        self.assertEqual(report["report"], "content_gap_audit")
        self.assertEqual(report["schema_version"], schema.SCHEMA_VERSION)
        self.assertEqual(report["generator"], audit_content_gaps.GENERATOR)
        self.assertEqual(report["issues"], [])
        self.assertEqual(
            list(report["checks"]), list(audit_content_gaps.CHECK_KEYS)
        )
        self.assertTrue(all(report["checks"].values()))

        self.assertEqual(
            [entry["genre"] for entry in report["genres"]],
            ["shabad", "salok", "doha", "ramaini", "sakhi", "pad"],
        )
        for entry in report["genres"]:
            expected = GENRE_EXPECTED[entry["genre"]]
            for field, value in expected.items():
                self.assertEqual(
                    entry[field], value, (entry["genre"], field)
                )
            self.assertEqual(
                entry["content_complete_compositions"], entry["compositions"]
            )
            self.assertEqual(entry["pending_content_compositions"], 0)
            for field in audit_content_gaps.LINE_CONTENT_FIELDS:
                self.assertEqual(
                    entry["line_field_counts"][field],
                    entry["main_lines"],
                    (entry["genre"], field),
                )

        totals = report["totals"]
        self.assertEqual(totals["works"], 563)
        self.assertEqual(totals["compositions"], 1746)
        self.assertEqual(totals["main_lines"], 7752)
        self.assertEqual(totals["notes"], 209)
        self.assertEqual(totals["variants"], 141)
        self.assertEqual(totals["editorial_frontmatter_entries"], 4)
        self.assertEqual(totals["content_complete_compositions"], 1746)
        self.assertEqual(totals["pending_content_compositions"], 0)
        self.assertEqual(
            totals["line_field_counts"],
            {field: 7752 for field in audit_content_gaps.LINE_CONTENT_FIELDS},
        )
        self.assertEqual(
            totals["work_scopes"], schema.TARGET_READER_WORK_SCOPE_COUNTS
        )
        self.assertEqual(
            totals["work_scopes"],
            {
                "canonical_core": 476,
                "parishisht_unique": 1,
                "supplemental_sggs_appendix": 2,
                "supplemental_popular": 84,
            },
        )
        self.assertEqual(
            totals["composition_scopes"],
            schema.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
        )
        self.assertEqual(
            totals["main_line_scopes"],
            schema.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
        )
        self.assertEqual(totals["works"], schema.TARGET_READER_WORK_TOTAL)
        self.assertEqual(
            totals["compositions"], schema.TARGET_READER_COMPOSITION_TOTAL
        )
        self.assertEqual(
            totals["main_lines"], schema.TARGET_READER_MAIN_LINE_TOTAL
        )
        self.assertEqual(totals["notes"], schema.TARGET_READER_NOTE_TOTAL)
        self.assertEqual(
            totals["variants"], schema.TARGET_READER_VARIANT_TOTAL
        )
        self.assertEqual(totals["raw_records"], 2110)
        self.assertEqual(totals["raw_main_lines"], 9536)
        self.assertEqual(totals["raw_notes"], 209)
        self.assertEqual(totals["raw_variants"], 141)
        self.assertEqual(totals["linked_raw_only_records"], 364)
        self.assertEqual(totals["linked_raw_only_main_lines"], 1784)
        self.assertEqual(
            totals["linked_raw_only_by_collection"],
            {"pad_parishisht": 172, "sakhi_parishisht": 192},
        )

        self.assertEqual(report["source_snapshot"], self.snapshot)
        snapshot = report["source_snapshot"]
        self.assertEqual(
            {entry["genre"]: entry["sha256"] for entry in snapshot["curated"]},
            CURATED_SHA256,
        )
        self.assertEqual(len(snapshot["raw"]), 8)
        self.assertEqual(
            snapshot["reconciliation"],
            {
                "path": "data/kabir/canonical/reconciliation.json",
                "sha256": (
                    "3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd"
                ),
            },
        )
        for entry in snapshot["curated"]:
            path = ROOT / entry["path"]
            self.assertEqual(entry["sha256"], sha256_file(path))
        for entry in snapshot["raw"]:
            path = ROOT / entry["path"]
            self.assertEqual(entry["sha256"], sha256_file(path))
        self.assertEqual(
            snapshot["reconciliation"]["sha256"],
            sha256_file(ROOT / snapshot["reconciliation"]["path"]),
        )

    def test_curated_main_lines_and_content_quality_independently(self):
        for genre, _filename in audit_content_gaps.CURATED_FILES:
            document = self.curated[genre]
            for work in document["works"]:
                expected_work_lines = []
                for composition in work["compositions"]:
                    lines = composition["lines"]
                    self.assertTrue(lines)
                    expected_work_lines.extend(lines)
                    for line in lines:
                        self.assertTrue(isinstance(line, str) and line.strip())
                        self.assertFalse(
                            AUDIT.is_kabir_structural(line),
                            (composition["composition_id"], line),
                        )
                    for field in audit_content_gaps.LINE_CONTENT_FIELDS:
                        values = composition[field]
                        self.assertEqual(len(values), len(lines))
                        english = field in audit_content_gaps.ENGLISH_LINE_FIELDS
                        placeholder = (
                            AUDIT.GLOSS_PLACEHOLDER_EN
                            if english
                            else AUDIT.GLOSS_PLACEHOLDER_HI
                        )
                        template = (
                            AUDIT.GENERATED_TEMPLATE_EN
                            if english
                            else AUDIT.GENERATED_TEMPLATE_HI
                        )
                        for value in values:
                            self.assertTrue(
                                isinstance(value, str) and value.strip()
                            )
                            self.assertIsNone(placeholder.search(value))
                            self.assertIsNone(template.search(value))
                            if (
                                field in audit_content_gaps.GLOSS_FIELDS
                                and "(" in value
                            ):
                                self.assertFalse(
                                    AUDIT.has_circular_definition(
                                        value,
                                        "en" if english else "hi",
                                        placeholder,
                                    ),
                                    value,
                                )
                            if english:
                                self.assertIsNone(
                                    AUDIT.DEVANAGARI_RE.search(value)
                                )
                                self.assertIsNotNone(
                                    AUDIT.LATIN_RE.search(value)
                                )
                self.assertEqual(work["lines"], expected_work_lines)

    def test_raw_parity_and_notes_variants_are_isolated(self):
        curated_by_id = {}
        for document in self.curated.values():
            for work in document["works"]:
                for composition in work["compositions"]:
                    curated_by_id[composition["composition_id"]] = composition

        raw_by_id = {}
        for filename in audit_content_gaps.RAW_FILES:
            document = self.raw[filename]
            for record in document["records"]:
                self.assertNotIn(record["composition_id"], raw_by_id)
                raw_by_id[record["composition_id"]] = (
                    filename,
                    document["collection"],
                    record,
                )

        self.assertEqual(len(curated_by_id), 1746)
        self.assertEqual(len(raw_by_id), 2110)
        self.assertTrue(set(curated_by_id) <= set(raw_by_id))
        raw_only = {
            composition_id: entry
            for composition_id, entry in raw_by_id.items()
            if composition_id not in curated_by_id
        }
        self.assertEqual(len(raw_only), 364)
        self.assertEqual(
            {
                collection: sum(
                    1
                    for _filename, entry_collection, _record in raw_only.values()
                    if entry_collection == collection
                )
                for collection in ("pad_parishisht", "sakhi_parishisht")
            },
            {"pad_parishisht": 172, "sakhi_parishisht": 192},
        )

        notes_total = 0
        variants_total = 0
        for composition_id, composition in curated_by_id.items():
            _filename, collection, raw_record = raw_by_id[composition_id]
            self.assertIn(
                collection,
                {
                    "sggs_shabad",
                    "sggs_salok",
                    "popular_doha",
                    "gv_ramaini",
                    "gv_sakhi",
                    "gv_pad",
                    "pad_parishisht",
                },
            )
            self.assertEqual(composition["lines"], raw_record["lines"])
            self.assertEqual(
                composition.get("notes", []), raw_record.get("notes", [])
            )
            self.assertEqual(
                composition.get("variants", []), raw_record.get("variants", [])
            )
            notes_total += len(composition.get("notes", []))
            variants_total += len(composition.get("variants", []))
        self.assertEqual(notes_total, 209)
        self.assertEqual(variants_total, 141)

    def test_report_and_artifact_are_deterministic_and_pinned(self):
        self.assertEqual(sha256_file(ARTIFACT_PATH), ARTIFACT_SHA256)
        artifact_text = ARTIFACT_PATH.read_text(encoding="utf-8")
        serialized = audit_content_gaps.serialize_content_gap_audit(
            self.report
        )
        self.assertEqual(artifact_text, serialized)
        self.assertEqual(json.loads(artifact_text), self.report)

        fresh = audit_content_gaps.build_content_gap_audit()
        self.assertEqual(fresh, self.report)
        self.assertEqual(
            audit_content_gaps.serialize_content_gap_audit(fresh),
            serialized,
        )

    def test_cli_direct_and_module_check_and_usage(self):
        commands = (
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.audit_content_gaps",
                "--check",
            ],
            [
                sys.executable,
                str(
                    ROOT
                    / "scripts"
                    / "kabir"
                    / "canonical"
                    / "audit_content_gaps.py"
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
                self.assertIn("Content gap audit: PASS --check", proc.stdout)
                self.assertIn(
                    "563 works; 1746 compositions; 7752 main lines; "
                    "1746 complete; 0 pending; 0 issues",
                    proc.stdout,
                )

        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.audit_content_gaps",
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
            output_path = Path(tmp) / "content_gap_audit.json"
            with mock.patch.object(
                audit_content_gaps, "OUTPUT_PATH", output_path
            ), mock.patch.object(
                audit_content_gaps,
                "build_content_gap_audit",
                return_value=self.report,
            ):
                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(audit_content_gaps.main(["--check"]), 1)
                self.assertIn("missing", stderr.getvalue())
                self.assertEqual(stdout.getvalue(), "")

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(audit_content_gaps.main([]), 0)
                self.assertIn("Content gap audit: PASS", stdout.getvalue())
                self.assertEqual(
                    output_path.read_text(encoding="utf-8"),
                    audit_content_gaps.serialize_content_gap_audit(
                        self.report
                    ),
                )

                with contextlib.redirect_stdout(
                    io.StringIO()
                ) as stdout, contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(
                        audit_content_gaps.main(["--check"]), 0
                    )
                self.assertIn("PASS --check", stdout.getvalue())

                output_path.write_text(
                    output_path.read_text(encoding="utf-8").replace(
                        '"ok": true', '"ok": false'
                    ),
                    encoding="utf-8",
                )
                with contextlib.redirect_stdout(
                    io.StringIO()
                ), contextlib.redirect_stderr(
                    io.StringIO()
                ) as stderr:
                    self.assertEqual(
                        audit_content_gaps.main(["--check"]), 1
                    )
                self.assertIn("stale or differs", stderr.getvalue())

                bad_report = copy.deepcopy(self.report)
                bad_report["ok"] = False
                bad_report["issues"] = [
                    {"kind": "forced", "detail": "forced failure"}
                ]
                with mock.patch.object(
                    audit_content_gaps,
                    "build_content_gap_audit",
                    return_value=bad_report,
                ):
                    with contextlib.redirect_stdout(
                        io.StringIO()
                    ), contextlib.redirect_stderr(
                        io.StringIO()
                    ) as stderr:
                        self.assertEqual(audit_content_gaps.main([]), 1)
                    self.assertIn("FAIL", stderr.getvalue())
                    with contextlib.redirect_stderr(
                        io.StringIO()
                    ) as stderr:
                        self.assertEqual(
                            audit_content_gaps.main(["--check"]), 1
                        )
                    self.assertIn("FAIL", stderr.getvalue())

    def test_line_count_and_empty_content_gaps_rejected(self):
        curated = copy.deepcopy(self.curated)
        works = curated["shabad"]["works"]
        comps = [work["compositions"][0] for work in works[:11]]
        ids = [comp["composition_id"] for comp in comps]
        comps[0]["english_gloss"][0] = "   "
        comps[1]["hindi_gloss"][0] = " "
        comps[2]["hindi_line_translations"][0] = ""
        comps[3]["english_line_translations"][0] = "\t"
        comps[4]["english_gloss"][0] = None
        comps[5]["english_gloss"].pop()
        comps[6]["hindi_line_translations"].append("extra")
        comps[7]["hindi_gloss"] = "not-a-list"
        comps[8]["lines"][0] = "  "
        comps[9]["lines"] = []
        works[20]["compositions"] = []
        works[21]["lines"] = []
        empty_comps_uid = works[20]["uid"]
        empty_lines_uid = works[21]["uid"]

        report = self._audit(curated=curated)
        self.assertFalse(report["ok"])
        for index, field in (
            (0, "english_gloss"),
            (1, "hindi_gloss"),
            (2, "hindi_line_translations"),
            (3, "english_line_translations"),
            (4, "english_gloss"),
        ):
            self.assertHasIssue(
                report,
                "empty_line_content",
                composition_id=ids[index],
                field=field,
                line_index=0,
            )
        self.assertHasIssue(
            report,
            "line_count_mismatch",
            composition_id=ids[5],
            field="english_gloss",
        )
        self.assertHasIssue(
            report,
            "line_count_mismatch",
            composition_id=ids[6],
            field="hindi_line_translations",
        )
        self.assertHasIssue(
            report,
            "line_count_mismatch",
            composition_id=ids[7],
            field="hindi_gloss",
        )
        self.assertHasIssue(
            report,
            "empty_main_line",
            composition_id=ids[8],
            field="lines",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "missing_composition_content",
            composition_id=ids[9],
            field="lines",
        )
        self.assertHasIssue(
            report,
            "missing_compositions",
            uid=empty_comps_uid,
            field="compositions",
        )
        self.assertHasIssue(
            report,
            "work_lines_mismatch",
            uid=empty_lines_uid,
            field="lines",
        )
        for check in (
            "line_content_nonempty",
            "line_counts_aligned",
            "compositions_present",
            "no_pending_content",
        ):
            self.assertFalse(report["checks"][check], check)

    def test_quality_gate_tamper_rejected(self):
        curated = copy.deepcopy(self.curated)
        shabad_comps = [
            work["compositions"][0]
            for work in curated["shabad"]["works"][:9]
        ]
        shabad_ids = [comp["composition_id"] for comp in shabad_comps]
        pad_comp = curated["pad"]["works"][0]["compositions"][0]
        sakhi_comps = curated["sakhi"]["works"][0]["compositions"][:2]

        shabad_comps[0]["english_gloss"][0] = "term: something"
        shabad_comps[1]["hindi_gloss"][0] = "संदर्भ-अर्थ"
        shabad_comps[2]["english_line_translations"][0] = (
            "the sacred word the sacred word"
        )
        shabad_comps[3]["hindi_line_translations"][0] = (
            "प्रभु के बिना इस संसार में कोई भी सहारा नहीं है"
        )
        shabad_comps[4]["hindi_gloss"][0] = "राम (राम)"
        shabad_comps[5]["english_gloss"][0] = "Dharma (dharma)"
        shabad_comps[6]["english_gloss"][0] = "राम"
        shabad_comps[7]["english_line_translations"][0] = "शब्द"
        shabad_comps[8]["english_gloss"][0] = "1234 — !"
        sakhi_comps[0]["lines"][0] = "टिप्पणी: टिप्पणी"
        pad_comp["lines"][0] = "पद - राग गौड़ी"
        sakhi_comps[1]["lines"][0] = "— [टिप्पणी]"

        report = self._audit(curated=curated)
        self.assertFalse(report["ok"])
        for index, field in (
            (0, "english_gloss"),
            (1, "hindi_gloss"),
            (2, "english_line_translations"),
            (3, "hindi_line_translations"),
        ):
            self.assertHasIssue(
                report,
                "placeholder",
                composition_id=shabad_ids[index],
                field=field,
                line_index=0,
            )
        self.assertHasIssue(
            report,
            "circular_gloss",
            composition_id=shabad_ids[4],
            field="hindi_gloss",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "circular_gloss",
            composition_id=shabad_ids[5],
            field="english_gloss",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "english_devanagari",
            composition_id=shabad_ids[6],
            field="english_gloss",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "english_devanagari",
            composition_id=shabad_ids[7],
            field="english_line_translations",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "missing_latin_in_english",
            composition_id=shabad_ids[8],
            field="english_gloss",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "structural_marker_in_main_lines",
            composition_id=sakhi_comps[0]["composition_id"],
            field="lines",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "structural_marker_in_main_lines",
            composition_id=pad_comp["composition_id"],
            field="lines",
            line_index=0,
        )
        self.assertHasIssue(
            report,
            "structural_marker_in_main_lines",
            composition_id=sakhi_comps[1]["composition_id"],
            field="lines",
            line_index=0,
        )
        for check in (
            "no_placeholders",
            "no_circular_glosses",
            "no_english_devanagari",
            "english_has_latin",
            "structural_markers_excluded",
        ):
            self.assertFalse(report["checks"][check], check)

    def test_notes_variants_and_raw_parity_tamper_rejected(self):
        curated = copy.deepcopy(self.curated)
        note_comp = next(
            composition
            for work in curated["sakhi"]["works"]
            for composition in work["compositions"]
            if composition.get("notes")
        )
        variant_comp = next(
            composition
            for work in curated["sakhi"]["works"]
            for composition in work["compositions"]
            if composition.get("variants")
        )
        note_comp["notes"].pop()
        variant_comp["variants"].pop()
        shabad_comp = curated["shabad"]["works"][0]["compositions"][0]
        shabad_comp["composition_id"] = "sggs_shabad_9999"

        curated_report = self._audit(curated=curated)
        self.assertHasIssue(
            curated_report,
            "notes_variants_mismatch_raw",
            composition_id=note_comp["composition_id"],
            field="notes",
        )
        self.assertHasIssue(
            curated_report,
            "notes_variants_mismatch_raw",
            composition_id=variant_comp["composition_id"],
            field="variants",
        )
        self.assertHasIssue(
            curated_report,
            "missing_raw_composition",
            composition_id="sggs_shabad_9999",
        )
        self.assertFalse(
            curated_report["checks"]["notes_variants_isolated"]
        )
        self.assertFalse(curated_report["checks"]["raw_record_partition"])

        raw = copy.deepcopy(self.raw)
        shabad_records = raw["sggs_shabads.json"]["records"]
        tampered_line_comp_id = shabad_records[0]["composition_id"]
        shabad_records[0]["lines"][0] = "ताम्रित"
        raw["sggs_saloks.json"]["collection"] = "gv_pad"
        pad_records = raw["pad_parishisht.json"]["records"]
        for index, record in enumerate(pad_records):
            if record["composition_id"] not in self.curated_composition_ids:
                pad_records.pop(index)
                break
        else:
            raise AssertionError("no linked PP record found")
        ramaini_records = raw["granthavali_ramainis.json"]["records"]
        ramaini_records.append(copy.deepcopy(ramaini_records[0]))
        last_shabad = shabad_records[-1]
        tampered_note_comp_id = last_shabad["composition_id"]
        last_shabad.setdefault("notes", []).append(
            {
                "kind": "tipani",
                "text": "extra",
                "source_ref": "test#1",
            }
        )
        raw["sakhi_parishisht.json"] = []

        raw_report = self._audit(raw=raw)
        self.assertHasIssue(
            raw_report,
            "line_text_mismatch_raw",
            composition_id=tampered_line_comp_id,
            field="lines",
        )
        self.assertHasIssue(
            raw_report,
            "notes_variants_mismatch_raw",
            composition_id=tampered_note_comp_id,
            field="notes",
        )
        self.assertTrue(
            self._issues_of_kind(raw_report, "raw_collection_mismatch")
        )
        self.assertTrue(
            self._issues_of_kind(raw_report, "raw_partition_mismatch")
        )
        self.assertTrue(
            self._issues_of_kind(raw_report, "duplicate_raw_composition")
        )
        self.assertHasIssue(
            raw_report,
            "schema_invalid",
            path="data/kabir/canonical/raw/sakhi_parishisht.json",
        )
        for check in (
            "raw_line_parity",
            "notes_variants_isolated",
            "raw_record_partition",
            "schema_valid",
        ):
            self.assertFalse(raw_report["checks"][check], check)

    def test_inventory_metadata_summary_and_scope_tamper_rejected(self):
        curated = copy.deepcopy(self.curated)
        works = curated["shabad"]["works"]
        title_uid = works[0]["uid"]
        works[0]["title"] = ""
        works[2]["tags"] = []
        sources_uid = works[3]["uid"]
        works[3]["sources"] = []
        invalid_scope_uid = works[4]["uid"]
        works[4]["scope"] = "bad_scope"
        pending_uid = works[5]["uid"]
        works[5]["content_origin"] = "pending"
        works[1]["uid"] = title_uid
        pad_comps = curated["pad"]["works"][0]["compositions"]
        duplicate_comp_id = pad_comps[0]["composition_id"]
        pad_comps[1]["composition_id"] = duplicate_comp_id
        curated["doha"]["genre"] = "shabad"
        bad_genre_uid = curated["salok"]["works"][0]["uid"]
        curated["salok"]["works"][0]["genre"] = "pad"
        curated["shabad"]["summary"]["works"] = 151
        curated["doha"]["summary"]["main_lines"] = 167
        curated["sakhi"]["summary"].pop("notes")
        curated["doha"]["works"][0]["scope"] = "canonical_core"
        curated["doha"]["summary"]["canonical_works"] = 1

        report = self._audit(curated=curated)
        self.assertFalse(report["ok"])
        self.assertHasIssue(
            report, "missing_work_metadata", uid=title_uid, field="title"
        )
        self.assertHasIssue(
            report, "missing_work_metadata", field="tags"
        )
        self.assertHasIssue(
            report, "missing_provenance", uid=sources_uid, field="sources"
        )
        self.assertHasIssue(
            report,
            "invalid_scope",
            uid=invalid_scope_uid,
            field="scope",
        )
        self.assertHasIssue(
            report,
            "pending_or_invalid_content_origin",
            uid=pending_uid,
            field="content_origin",
        )
        self.assertHasIssue(report, "duplicate_work_uid", uid=title_uid)
        self.assertHasIssue(
            report,
            "duplicate_composition_id",
            composition_id=duplicate_comp_id,
        )
        self.assertHasIssue(
            report, "genre_mismatch", uid=bad_genre_uid, field="genre"
        )
        self.assertGreaterEqual(len(self._issues_of_kind(report, "genre_mismatch")), 2)
        self.assertGreaterEqual(
            len(self._issues_of_kind(report, "summary_mismatch")), 3
        )
        self.assertHasIssue(report, "popular_doha_scope_mismatch")
        for check in (
            "schema_valid",
            "unique_ids",
            "summaries_consistent",
            "popular_dohas_outside_canonical",
            "no_pending_content",
        ):
            self.assertFalse(report["checks"][check], check)

        second = copy.deepcopy(self.curated)
        second["doha"]["works"].pop()
        second["ramaini"] = []
        second["pad"]["summary"] = []
        second_report = self._audit(curated=second)
        self.assertFalse(second_report["ok"])
        self.assertHasIssue(
            second_report,
            "schema_invalid",
            path="data/kabir/canonical/curated/ramainis.json",
        )
        self.assertHasIssue(
            second_report,
            "summary_mismatch",
            path="data/kabir/canonical/curated/pads.json",
        )
        self.assertHasIssue(
            second_report,
            "summary_mismatch",
            path="data/kabir/canonical/curated/popular_dohas.json",
        )
        self.assertHasIssue(second_report, "census_mismatch_total_works")
        for check in (
            "schema_valid",
            "summaries_consistent",
            "census_matches_frozen",
        ):
            self.assertFalse(second_report["checks"][check], check)

    def test_reconciliation_tamper_rejected(self):
        reconciliation = copy.deepcopy(self.reconciliation)
        reconciliation["census"]["manifest"]["work_total"] = 999
        reconciliation["census"]["manifest"]["work_counts_by_genre"][
            "shabad"
        ] = 1
        report = self._audit(reconciliation=reconciliation)
        self.assertFalse(report["ok"])
        self.assertGreaterEqual(
            len(self._issues_of_kind(report, "census_mismatch_reconciliation")),
            2,
        )
        self.assertFalse(
            report["checks"]["census_matches_reconciliation"]
        )

        missing_manifest = copy.deepcopy(self.reconciliation)
        missing_manifest["census"].pop("manifest")
        missing_report = self._audit(reconciliation=missing_manifest)
        self.assertHasIssue(
            missing_report, "census_mismatch_reconciliation"
        )
        self.assertFalse(
            missing_report["checks"]["census_matches_reconciliation"]
        )


if __name__ == "__main__":
    unittest.main()
