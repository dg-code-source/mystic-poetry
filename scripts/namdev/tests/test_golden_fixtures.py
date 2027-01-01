#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Golden-fixture and verifier-skeleton tests for the Namdev pipeline."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import audit_guard as ag  # noqa: E402
import schema as sc  # noqa: E402
import shard_contract as sh  # noqa: E402
import verify_namdev as vn  # noqa: E402


def _load_fixture(name: str) -> dict[str, object]:
    return json.loads((FIXTURES_DIR / name).read_text(encoding="utf-8"))


class GoldenFixtureTests(unittest.TestCase):
    def test_sggs_rahaao_fixture(self) -> None:
        fx = _load_fixture("sggs_rahaao_fixture.json")
        self.assertEqual(sc.validate_raw_record(fx["valid_raw"]), [])
        self.assertEqual(sc.validate_canonical_work(fx["valid_canonical"]), [])

        for case in fx["invalid_raw_cases"]:
            with self.subTest(case=case["name"]):
                bad = copy.deepcopy(fx["valid_raw"])
                bad.update(case["patch"])
                errs = sc.validate_raw_record(bad)
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

    def test_marathi_abhang_fixture(self) -> None:
        fx = _load_fixture("marathi_abhang_fixture.json")
        self.assertEqual(sc.validate_canonical_work(fx["valid_collection_work"]), [])

        for case in fx["invalid_composition_cases"]:
            with self.subTest(case=case["name"]):
                bad = copy.deepcopy(fx["valid_collection_work"])
                bad["compositions"][0].update(case["patch"])
                errs = sc.validate_canonical_work(bad)
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

    def test_ocr_repair_fixture(self) -> None:
        fx = _load_fixture("ocr_repair_fixture.json")
        for entry in fx["valid_entries"]:
            self.assertEqual(vn.validate_repair_entry(entry), [])

        for case in fx["invalid_entries"]:
            with self.subTest(case=case["name"]):
                errs = vn.validate_repair_entry(case["entry"])
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

    def test_duplicates_variants_fixture(self) -> None:
        fx = _load_fixture("duplicates_variants_fixture.json")
        for entry in fx["valid_reconciliation"]:
            self.assertEqual(vn.validate_reconciliation_entry(entry), [])
        for case in fx["invalid_reconciliation"]:
            with self.subTest(case=case["name"]):
                errs = vn.validate_reconciliation_entry(case["entry"])
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

        self.assertEqual(sc.validate_note_or_variant(fx["valid_extras"]["note"], label="note"), [])
        self.assertEqual(sc.validate_note_or_variant(fx["valid_extras"]["variant"], label="variant"), [])
        for case in fx["invalid_extras"]:
            with self.subTest(case=case["name"]):
                errs = sc.validate_note_or_variant(case["item"], label="extra")
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

    def test_appendix_scope_fixture(self) -> None:
        fx = _load_fixture("appendix_scope_fixture.json")
        self.assertEqual(sc.validate_raw_record(fx["valid_appendix_raw"]), [])
        self.assertEqual(sc.validate_canonical_work(fx["valid_appendix_work"]), [])
        self.assertEqual(sc.validate_canonical_work(fx["valid_canonical_padavali_work"]), [])
        self.assertEqual(
            sc.validate_canonical_collection_order(
                [fx["valid_canonical_padavali_work"], fx["valid_appendix_work"]]
            ),
            [],
        )

        # Route collision check when canonical Padavali shares numeric ID 101 with appendix.
        colliding = copy.deepcopy(fx["valid_canonical_padavali_work"])
        colliding["uid"] = "namdev_padavali_101"
        colliding["id"] = 101
        colliding["canonical_order"] = 102
        errs = sc.validate_canonical_collection_order([fx["valid_appendix_work"], colliding])
        self.assertTrue(any("route collision" in e for e in errs), errs)

        for case in fx["invalid_appendix_cases"]:
            with self.subTest(case=case["name"]):
                bad = copy.deepcopy(fx["valid_appendix_work"])
                bad.update(case["patch"])
                errs = sc.validate_canonical_work(bad)
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

    def test_shard_boundary_and_budget_fixture(self) -> None:
        fx = _load_fixture("shard_boundary_fixture.json")
        budgets = fx["budgets"]
        self.assertEqual(budgets["catalog_bytes"], sh.BUDGET_CATALOG_BYTES)
        self.assertEqual(budgets["manifest_index_bytes"], sh.BUDGET_MANIFEST_INDEX_BYTES)
        self.assertEqual(budgets["search_index_bytes"], sh.BUDGET_SEARCH_INDEX_BYTES)
        self.assertEqual(budgets["manifest_shard_bytes"], sh.BUDGET_MANIFEST_SHARD_BYTES)
        self.assertEqual(budgets["work_chunk_bytes"], sh.BUDGET_WORK_CHUNK_BYTES)
        self.assertEqual(budgets["search_shard_bytes"], sh.BUDGET_SEARCH_SHARD_BYTES)

        def _make_index(ranges: list[dict[str, object]]) -> dict[str, object]:
            fake_sha = "d" * 64
            ver = sh.version_from_sha256(fake_sha)
            shards = [
                {
                    "id": r["id"],
                    "genre": r["genre"],
                    "id_min": r["id_min"],
                    "id_max": r["id_max"],
                    "works": 50,
                    "compositions": 50,
                    "lines": 100,
                    "url": f"data/site/poets/sant-namdev/manifests/{r['id']}.json?v={ver}",
                    "version": ver,
                    "sha256": fake_sha,
                    "bytes": 1000,
                }
                for r in ranges
            ]
            return {
                "schema_version": 1,
                "kind": sh.MANIFEST_INDEX_KIND,
                "poet": sc.POET_ID,
                "counts": {"works": 100, "compositions": 100, "lines": 200},
                "shards": shards,
            }

        self.assertEqual(sh.validate_manifest_index(_make_index(fx["ranges"])), [])
        errs = sh.validate_manifest_index(_make_index(fx["overlapping_pair"]))
        self.assertTrue(any("overlapping" in e for e in errs), errs)

        oversized_index = _make_index(fx["ranges"])
        errs = sh.validate_manifest_index(
            oversized_index,
            raw_bytes=b"x" * (sh.BUDGET_MANIFEST_INDEX_BYTES + 1),
        )
        self.assertTrue(any("exceeds budget" in e for e in errs), errs)

    def test_provenance_mismatch_fixture(self) -> None:
        fx = _load_fixture("provenance_mismatch_fixture.json")
        locked = fx["valid_locked_entry"]
        self.assertEqual(sc.validate_provenance_entry(locked, require_locked=True), [])

        for case in fx["invalid_entry_cases"]:
            with self.subTest(case=case["name"]):
                bad = copy.deepcopy(locked)
                bad.update(case["patch"])
                errs = sc.validate_provenance_entry(bad, require_locked=True)
                self.assertTrue(
                    any(case["expected_error_substring"] in e for e in errs),
                    f"{case['name']}: {errs}",
                )

        # Record referencing unknown hash or wrong family fails.
        fake_manifest = {"sources": [locked]}
        unknown_rec = {"uid": "namdev_shabad_1", "source_family": "sggs", "source_sha256": "0" * 64}
        self.assertTrue(ag.verify_record_source_hashes([unknown_rec], fake_manifest))
        wrong_fam = {"uid": "namdev_abhang_1", "source_family": "wikisource_abhangagatha", "source_sha256": locked["sha256"]}
        self.assertTrue(ag.verify_record_source_hashes([wrong_fam], fake_manifest))

    def test_forbidden_artifacts_fixture(self) -> None:
        fx = _load_fixture("forbidden_artifacts_fixture.json")
        forbidden = fx["forbidden_paths"]
        allowed = fx["allowed_paths"]
        violations = ag.scan_paths_for_forbidden(forbidden + allowed)
        self.assertEqual({p for p, _ in violations}, set(forbidden))

    def test_verifier_skeleton_fails_appropriately_before_data_exists(self) -> None:
        import tempfile

        # Hygiene must pass cleanly now.
        self.assertEqual(vn.main(["--hygiene", "--strict"]), 0)
        # Strict provenance must fail while ephemeral probe entries remain.
        self.assertEqual(vn.main(["--provenance", "--strict"]), 1)
        # Readiness check must report all required artifacts missing on an empty root.
        with tempfile.TemporaryDirectory() as empty_root:
            empty_readiness = vn.check_corpus_readiness(Path(empty_root))
            self.assertFalse(empty_readiness["ready"])
            self.assertEqual(len(empty_readiness["missing"]), len(vn.REQUIRED_CORPUS_ARTIFACTS))
        # Live repo is also not fully ready until Phases 3-7 complete.
        self.assertEqual(vn.main(["--strict", "--summary"]), 1)


if __name__ == "__main__":
    unittest.main()
