#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests for cross-source reconciliation and frozen canonical census."""

from __future__ import annotations

import hashlib
import json
import sys
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import build_census as bc  # noqa: E402
import reconcile as rc  # noqa: E402
import schema as sc  # noqa: E402
import verify_namdev as vn  # noqa: E402

ROOT = NAMDEV_DIR.parents[1]
RECON_PATH = ROOT / "data" / "namdev" / "canonical" / "reconciliation.json"
CENSUS_PATH = ROOT / "data" / "namdev" / "canonical" / "census.json"


class ReconciliationAndCensusTests(unittest.TestCase):
    def test_reconciliation_invariants_and_sggs_crosswalk(self) -> None:
        doc = json.loads(RECON_PATH.read_text(encoding="utf-8"))
        self.assertEqual(doc["inputs"]["total_source_records"], 391)
        counts = doc["counts"]
        self.assertEqual(counts["total_entries"], 391)
        self.assertEqual(counts["unique"], 331)
        self.assertEqual(counts["duplicate_of"], 39)
        self.assertEqual(counts["variant_of"], 21)
        self.assertEqual(counts["excluded"], 0)
        self.assertEqual(counts["distinct_sggs_with_padavali_duplicate"], 39)
        self.assertEqual(counts["distinct_sggs_with_any_padavali_parallel"], 57)
        self.assertEqual(counts["padavali_unique_canonical"], 170)
        self.assertLess(counts["max_abhang_sggs_jaccard"], 0.10)
        self.assertLess(counts["max_abhang_padavali_jaccard"], 0.10)

        entries = doc["entries"]
        unique_cuids = {e["canonical_uid"] for e in entries if e["disposition"] == "unique"}
        self.assertEqual(len(unique_cuids), 331)

        seen_src: set[str] = set()
        gs_only_dups = 0
        for idx, entry in enumerate(entries):
            self.assertEqual(vn.validate_reconciliation_entry(entry, label=f"entries[{idx}]"), [])
            self.assertNotIn(entry["source_record_id"], seen_src)
            seen_src.add(entry["source_record_id"])
            if entry["linked_uid"] is not None:
                self.assertIn(entry["linked_uid"], unique_cuids)
            if (
                entry["source_family"] == "hindi_padavali"
                and (entry.get("metrics") or {}).get("section") == "granth_sahib_only"
            ):
                self.assertEqual(entry["disposition"], "duplicate_of")
                self.assertTrue(entry["linked_uid"].startswith("namdev_shabad_"))
                gs_only_dups += 1
        self.assertEqual(gs_only_dups, 25)

        # Spot-check internal Padavali variant remap (padavali_181 -> padavali_118 -> canonical 101).
        by_src = {e["source_record_id"]: e for e in entries}
        self.assertEqual(by_src["namdev_padavali_181"]["disposition"], "variant_of")
        self.assertEqual(by_src["namdev_padavali_181"]["linked_source_record_id"], "namdev_padavali_118")
        self.assertEqual(by_src["namdev_padavali_181"]["linked_uid"], by_src["namdev_padavali_118"]["canonical_uid"])
        self.assertEqual(by_src["namdev_padavali_60"]["linked_uid"], "namdev_shabad_3")
        self.assertEqual(by_src["namdev_padavali_130"]["linked_uid"], "namdev_shabad_57")
        self.assertEqual(by_src["namdev_padavali_69"]["linked_uid"], "namdev_shabad_50")

    def test_census_arithmetic_ordering_shards_and_future_site_totals(self) -> None:
        doc = json.loads(CENSUS_PATH.read_text(encoding="utf-8"))
        arith = doc["arithmetic"]
        self.assertTrue(arith["invariant_holds"])
        self.assertEqual(arith["total_source_records"], 391)
        self.assertEqual(arith["published_unique_works"], 331)
        self.assertEqual(arith["published_compositions"], 331)
        self.assertEqual(arith["published_lines"], 2465)
        self.assertEqual(arith["linked_duplicates"], 39)
        self.assertEqual(arith["linked_variants"], 21)
        self.assertEqual(arith["documented_exclusions"], 0)

        self.assertEqual(doc["by_source_family"]["sggs"]["works"], 61)
        self.assertEqual(doc["by_source_family"]["wikisource_abhangagatha"]["works"], 100)
        self.assertEqual(doc["by_source_family"]["hindi_padavali"]["works"], 170)
        self.assertEqual(doc["by_source_family"]["padavali_v4_appendix"]["works"], 0)
        self.assertEqual(doc["taxonomy"]["sggs_raags_count"], 18)

        works = doc["works"]
        self.assertEqual(len(works), 331)
        self.assertEqual(sc.validate_canonical_collection_order(works), [])
        self.assertEqual(sum(w["lines"] for w in works), 2465)
        self.assertEqual(sum(len(w["linked_duplicate_ids"]) for w in works), 39)
        self.assertEqual(sum(len(w["linked_variant_ids"]) for w in works), 21)

        shards = doc["shard_plan"]["shards"]
        self.assertEqual([s["id"] for s in shards], ["shabad", "abhang", "padavali-1", "padavali-2"])
        self.assertEqual(sum(s["works"] for s in shards), 331)
        self.assertEqual(sum(s["lines"] for s in shards), 2465)

        base = doc["baseline_site_totals"]
        fut = doc["future_site_totals"]
        self.assertEqual(fut["poets"], base["poets"] + 1)
        self.assertEqual(fut["stotras"], base["stotras"])
        self.assertEqual(fut["works"], base["works"] + 331)
        self.assertEqual(fut["compositions"], base["compositions"] + 331)
        self.assertEqual(fut["lines"], base["lines"] + 2465)
        self.assertEqual(fut, {"poets": 7, "stotras": 3, "works": 2023, "compositions": 5426, "lines": 29703})

    def test_deterministic_regeneration_hashes(self) -> None:
        recon_bytes = (
            json.dumps(rc.build_reconciliation_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(recon_bytes).hexdigest(),
            hashlib.sha256(RECON_PATH.read_bytes()).hexdigest(),
        )
        census_bytes = (
            json.dumps(bc.build_census_document(), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(census_bytes).hexdigest(),
            hashlib.sha256(CENSUS_PATH.read_bytes()).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
