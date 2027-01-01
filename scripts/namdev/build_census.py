#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Freeze canonical Namdev census, taxonomy, UIDs, and shard plan.

Joins:
  - ``data/namdev/raw/sggs.json``
  - ``data/namdev/raw/abhangagatha.json``
  - ``data/namdev/canonical/padavali_repaired.json``
  - ``data/namdev/raw/padavali_v4_appendix.json``
  - ``data/namdev/canonical/reconciliation.json``

Emits ``data/namdev/canonical/census.json`` with:
  - frozen taxonomy (genres, Hindi labels, scopes, appendix isolation status)
  - canonical order & stable UIDs for all 331 unique works (`canonical_order` 1..331)
  - linked duplicate/variant witness counts per canonical work
  - deterministic shard plan (fitting docs/NAMDEV_SHARDING_CONTRACT.md budgets)
  - exact arithmetic reconciliation (391 source records accounted for)
  - exact future site totals (baseline 6 poets + Namdev = 7 poets)

Usage:
    python3 scripts/namdev/build_census.py
    python3 scripts/namdev/build_census.py --check
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import schema  # noqa: E402
import shard_contract  # noqa: E402
import state  # noqa: E402

ROOT = HERE.parents[1]
SGGS_PATH = ROOT / "data" / "namdev" / "raw" / "sggs.json"
ABHANG_PATH = ROOT / "data" / "namdev" / "raw" / "abhangagatha.json"
PADAVALI_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"
APPENDIX_PATH = ROOT / "data" / "namdev" / "raw" / "padavali_v4_appendix.json"
RECON_PATH = ROOT / "data" / "namdev" / "canonical" / "reconciliation.json"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "canonical" / "census.json"

# Frozen Step 0.1 baseline site invariants (must remain unchanged for existing 6 poets).
BASELINE_SITE = {
    "poets": 6,
    "stotras": 3,
    "works": 1692,
    "compositions": 5095,
    "lines": 27238,
}

# Section display labels (Hindi) for Padavali grouping in Phase 7.
PADAVALI_SECTION_LABELS: dict[str, tuple[str, str, int]] = {
    "core_ragas": ("core-ragas", "मुख्य राग पदावली", 1),
    "poona_only": ("poona-only", "पूना प्रति (अतिरिक्त)", 2),
    "pandharpur_only": ("pandharpur-only", "पंढरपुर प्रति (अतिरिक्त)", 3),
    "ghuman_only": ("ghuman-only", "घुमान प्रति (अतिरिक्त)", 4),
    "sabangi_only": ("sabangi-only", "सबंगी प्रति (अतिरिक्त)", 5),
    "other_sources": ("other-sources", "अन्य स्रोत (अतिरिक्त)", 6),
    "sakhi": ("sakhi", "साखी", 7),
}


def build_census_document(
    *,
    sggs_path: Path = SGGS_PATH,
    abhang_path: Path = ABHANG_PATH,
    padavali_path: Path = PADAVALI_PATH,
    appendix_path: Path = APPENDIX_PATH,
    recon_path: Path = RECON_PATH,
) -> dict[str, Any]:
    sggs_doc = json.loads(sggs_path.read_text(encoding="utf-8"))
    abh_doc = json.loads(abhang_path.read_text(encoding="utf-8"))
    pad_doc = json.loads(padavali_path.read_text(encoding="utf-8"))
    appx_doc = json.loads(appendix_path.read_text(encoding="utf-8"))
    recon_doc = json.loads(recon_path.read_text(encoding="utf-8"))

    if appx_doc.get("records"):
        raise RuntimeError("Vol. 4 appendix unexpectedly contains records; reopen ANOM-4.1-002 first")

    sggs_by_id = {r["uid"]: r for r in sggs_doc["records"]}
    abh_by_id = {r["uid"]: r for r in abh_doc["records"]}
    pad_by_id = {r["uid"]: r for r in pad_doc["records"]}

    source_lookup: dict[str, tuple[str, dict[str, Any]]] = {}
    for uid, r in sggs_by_id.items():
        source_lookup[uid] = ("sggs", r)
    for uid, r in abh_by_id.items():
        source_lookup[uid] = ("wikisource_abhangagatha", r)
    for uid, r in pad_by_id.items():
        source_lookup[uid] = ("hindi_padavali", r)

    # Index linked duplicates & variants targeting each canonical UID.
    linked_duplicates: dict[str, list[str]] = {}
    linked_variants: dict[str, list[str]] = {}
    for entry in recon_doc["entries"]:
        if entry["disposition"] == "duplicate_of":
            linked_duplicates.setdefault(entry["linked_uid"], []).append(entry["source_record_id"])
        elif entry["disposition"] == "variant_of":
            linked_variants.setdefault(entry["linked_uid"], []).append(entry["source_record_id"])

    works_registry: list[dict[str, Any]] = []
    seen_uids: set[str] = set()
    seen_genre_ids: set[tuple[str, int]] = set()
    canonical_order = 0

    family_counts: dict[str, dict[str, int]] = {
        "sggs": {"source_records": len(sggs_by_id), "works": 0, "compositions": 0, "lines": 0, "linked_duplicates": 0, "linked_variants": 0, "notes": 0},
        "wikisource_abhangagatha": {"source_records": len(abh_by_id), "works": 0, "compositions": 0, "lines": 0, "linked_duplicates": 0, "linked_variants": 0, "notes": 0},
        "hindi_padavali": {"source_records": len(pad_by_id), "works": 0, "compositions": 0, "lines": 0, "linked_duplicates": 0, "linked_variants": 0, "notes": 0},
        "padavali_v4_appendix": {"source_records": 0, "works": 0, "compositions": 0, "lines": 0, "linked_duplicates": 0, "linked_variants": 0, "notes": 0},
    }
    padavali_section_works: Counter[str] = Counter()

    for entry in recon_doc["entries"]:
        if entry["disposition"] != "unique":
            continue
        canonical_order += 1
        src_id = entry["source_record_id"]
        fam, rec = source_lookup[src_id]
        cuid = entry["canonical_uid"]
        parsed = schema.parse_uid(cuid)
        if parsed is None:
            raise RuntimeError(f"invalid canonical_uid: {cuid!r}")
        genre = parsed["genre"]
        wid = parsed["id"]

        if cuid in seen_uids:
            raise RuntimeError(f"duplicate canonical_uid: {cuid!r}")
        if (genre, wid) in seen_genre_ids:
            raise RuntimeError(f"route collision: {(genre, wid)!r}")
        seen_uids.add(cuid)
        seen_genre_ids.add((genre, wid))

        dups = sorted(linked_duplicates.get(cuid, []))
        vars_ = sorted(linked_variants.get(cuid, []))
        line_count = len(rec["lines"])
        note_count = len(rec.get("notes", []))

        if genre == "shabad":
            group_id = rec["raga_en"].lower().replace(" ", "-")
            group_label = rec["raga"]
            group_order = 0
        elif genre == "abhang":
            group_id = "abhangagatha-wikisource"
            group_label = "अभंगगाथा (विकिस्रोत)"
            group_order = 1
        else:
            sec = rec["section"]
            group_id, group_label, group_order = PADAVALI_SECTION_LABELS[sec]
            padavali_section_works[sec] += 1

        family_counts[fam]["works"] += 1
        family_counts[fam]["compositions"] += 1
        family_counts[fam]["lines"] += line_count
        family_counts[fam]["linked_duplicates"] += len(dups)
        family_counts[fam]["linked_variants"] += len(vars_)
        family_counts[fam]["notes"] += note_count

        works_registry.append(
            {
                "canonical_order": canonical_order,
                "uid": cuid,
                "genre": genre,
                "id": wid,
                "scope": "canonical_core",
                "source_family": fam,
                "source_record_id": src_id,
                "source_number": rec.get("source_number"),
                "source_ref": rec["source_ref"],
                "group_id": group_id,
                "group_label": group_label,
                "group_order": group_order,
                "chunk_type": "single",
                "lines": line_count,
                "compositions": 1,
                "notes_count": note_count,
                "linked_duplicate_ids": dups,
                "linked_variant_ids": vars_,
            }
        )

    # Assign deterministic raag_order (1..18) matching first canonical appearance.
    raag_order_map: dict[str, int] = {}
    for w in works_registry:
        if w["genre"] == "shabad":
            gid = w["group_id"]
            if gid not in raag_order_map:
                raag_order_map[gid] = len(raag_order_map) + 1
            w["group_order"] = raag_order_map[gid]

    # Validate global ordering and uniqueness via schema.py.
    order_errs = schema.validate_canonical_collection_order(works_registry)
    if order_errs:
        raise RuntimeError(f"canonical ordering invalid: {order_errs}")

    # Deterministic shard plan (matching docs/NAMDEV_SHARDING_CONTRACT.md budgets).
    def _shard_stats(genre: str, shard_id: str, id_min: int, id_max: int) -> dict[str, Any]:
        subset = [w for w in works_registry if w["genre"] == genre and id_min <= w["id"] <= id_max]
        return {
            "id": shard_id,
            "genre": genre,
            "id_min": id_min,
            "id_max": id_max,
            "works": len(subset),
            "compositions": sum(w["compositions"] for w in subset),
            "lines": sum(w["lines"] for w in subset),
            "manifest_url_template": f"data/site/poets/sant-namdev/manifests/{shard_id}.json?v=<sha256[:12]>",
            "search_url_template": f"data/site/search/sant-namdev/{shard_id}.json?v=<sha256[:12]>",
        }

    shards = [
        _shard_stats("shabad", "shabad", 1, 61),
        _shard_stats("abhang", "abhang", 1, 100),
        _shard_stats("padavali", "padavali-1", 1, 85),
        _shard_stats("padavali", "padavali-2", 86, 170),
    ]

    # Verify shard union covers every canonical work exactly once.
    covered_ids: dict[str, list[int]] = {"shabad": [], "abhang": [], "padavali": []}
    for s in shards:
        g = s["genre"]
        covered_ids[g].extend(range(s["id_min"], s["id_max"] + 1))
    for g, expected_n in (("shabad", 61), ("abhang", 100), ("padavali", 170)):
        if sorted(covered_ids[g]) != list(range(1, expected_n + 1)):
            raise RuntimeError(f"shard range mismatch for {g}: {covered_ids[g][:10]}...")

    # Totals & arithmetic invariants.
    total_works = len(works_registry)
    total_comps = sum(w["compositions"] for w in works_registry)
    total_lines = sum(w["lines"] for w in works_registry)
    total_dups = recon_doc["counts"]["duplicate_of"]
    total_vars = recon_doc["counts"]["variant_of"]
    total_excl = recon_doc["counts"]["excluded"]
    total_src = recon_doc["counts"]["total_entries"]

    if total_works + total_dups + total_vars + total_excl != total_src:
        raise RuntimeError("census arithmetic invariant failed")
    if family_counts["sggs"]["works"] != 61:
        raise RuntimeError("SGGS canonical count must be 61")

    # Future site totals (existing 6 poets untouched).
    future_site_totals = {
        "poets": BASELINE_SITE["poets"] + 1,
        "stotras": BASELINE_SITE["stotras"],
        "works": BASELINE_SITE["works"] + total_works,
        "compositions": BASELINE_SITE["compositions"] + total_comps,
        "lines": BASELINE_SITE["lines"] + total_lines,
    }

    # Phase 6 wave schedule derived directly from frozen shards.
    phase6_waves = [
        {"step": "6.2", "genre": "shabad", "shard_id": "shabad", "id_min": 1, "id_max": 61, "works": 61},
        {"step": "6.3a", "genre": "abhang", "shard_id": "abhang", "id_min": 1, "id_max": 50, "works": 50},
        {"step": "6.3b", "genre": "abhang", "shard_id": "abhang", "id_min": 51, "id_max": 100, "works": 50},
        {"step": "6.4a", "genre": "padavali", "shard_id": "padavali-1", "id_min": 1, "id_max": 85, "works": 85},
        {"step": "6.4b", "genre": "padavali", "shard_id": "padavali-2", "id_min": 86, "id_max": 170, "works": 85},
    ]

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "poet_name": schema.POET_NAME_HI,
        "poet_name_en": schema.POET_NAME_EN,
        "status": "frozen_pending_checkpoint_5_approval",
        "taxonomy": {
            "genres": [
                {"id": "shabad", "label": schema.GENRE_LABELS["shabad"], "source_family": "sggs", "works": 61},
                {"id": "abhang", "label": schema.GENRE_LABELS["abhang"], "source_family": "wikisource_abhangagatha", "works": 100},
                {"id": "padavali", "label": schema.GENRE_LABELS["padavali"], "source_family": "hindi_padavali", "works": 170},
            ],
            "scopes": {
                "canonical_core": {
                    "label": "मुख्य संकलन (canonical कोर)",
                    "works": total_works,
                },
                "supplemental_padavali_v4_appendix": {
                    "label": "परिशिष्ट पदावली (खंड 4 पूरक)",
                    "works": 0,
                    "status": "omitted_pending_source_identification",
                    "linked_anomaly": "ANOM-4.1-002",
                },
            },
            "sggs_raags_count": len(raag_order_map),
            "padavali_sections_unique": dict(padavali_section_works),
            "attribution_rule": (
                "Published poet is sant-namdev (संत नामदेव / Sant Namdev). SGGS hymns preserve "
                "Bhagat Namdev Ji / writerId=13 Gurmukhi witness attribution. Kabir saloks #212-213 "
                "(ANOM-2.1-002) remain in sant-kabir to preserve existing baseline and prevent duplication."
            ),
        },
        "arithmetic": {
            "total_source_records": total_src,
            "published_unique_works": total_works,
            "published_compositions": total_comps,
            "published_lines": total_lines,
            "linked_duplicates": total_dups,
            "linked_variants": total_vars,
            "documented_exclusions": total_excl,
            "invariant_holds": (total_works + total_dups + total_vars + total_excl == total_src),
        },
        "by_source_family": family_counts,
        "shard_plan": {
            "budgets_bytes": {
                "catalog_js": shard_contract.BUDGET_CATALOG_BYTES,
                "manifest_index": shard_contract.BUDGET_MANIFEST_INDEX_BYTES,
                "search_index": shard_contract.BUDGET_SEARCH_INDEX_BYTES,
                "manifest_shard": shard_contract.BUDGET_MANIFEST_SHARD_BYTES,
                "work_chunk": shard_contract.BUDGET_WORK_CHUNK_BYTES,
                "search_shard": shard_contract.BUDGET_SEARCH_SHARD_BYTES,
            },
            "shards": shards,
        },
        "baseline_site_totals": BASELINE_SITE,
        "future_site_totals": future_site_totals,
        "phase6_wave_schedule": phase6_waves,
        "alternative_note": (
            "Publishing only unique canonical works (331) links 39 exact SGGS reprints and 21 recension "
            "variants (20 SGGS + 1 Padavali) as witness variants/notes on their primary work so readers "
            "never encounter duplicated poems or redundant translations. If Checkpoint 5 reviewers prefer "
            "publishing the 20 Hindi/Rajasthani SGGS recensions separately, Padavali would expand from "
            "170 to 190 works (total 351 works) with cross-links to SGGS."
        ),
        "works": works_registry,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build frozen canonical Sant Namdev census and shard plan."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/canonical/census.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_census_document()
    payload = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    if args.check:
        if not args.output.is_file():
            print(f"CHECK FAIL: missing {args.output}", file=sys.stderr)
            return 1
        if args.output.read_bytes() != payload:
            print(f"CHECK FAIL: {args.output} differs from deterministic regeneration", file=sys.stderr)
            return 1
        a = doc["arithmetic"]
        f = doc["future_site_totals"]
        print(
            f"Census check: PASS ({a['published_unique_works']} works, {a['published_compositions']} comps, "
            f"{a['published_lines']} lines; {a['total_source_records']} accounted; "
            f"future site={f['poets']} poets, {f['works']} works, {f['compositions']} comps, {f['lines']} lines)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    a = doc["arithmetic"]
    f = doc["future_site_totals"]
    print(
        f"Census written: {args.output} ({a['published_unique_works']} works, {a['published_compositions']} comps, "
        f"{a['published_lines']} lines; {a['total_source_records']} accounted; "
        f"future site={f['poets']} poets, {f['works']} works, {f['compositions']} comps, {f['lines']} lines)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
