#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for scripts/namdev/shard_contract.py."""

from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import schema as sc  # noqa: E402
import shard_contract as sh  # noqa: E402

SAMPLE_SHA256 = "c" * 64


def _make_single_chunk(uid: str, genre: str, wid: int, order: int, **extra: object) -> dict[str, object]:
    is_appendix = extra.pop("appendix", False)
    scope = sc.APPENDIX_SCOPE if is_appendix else "canonical_core"
    fam = "padavali_v4_appendix" if is_appendix else ("sggs" if genre == "shabad" else ("wikisource_abhangagatha" if genre == "abhang" else "hindi_padavali"))
    doc: dict[str, object] = {
        "uid": uid,
        "id": wid,
        "poet": sc.POET_ID,
        "poet_name": sc.POET_NAME_HI,
        "genre": genre,
        "genre_label": sc.GENRE_LABELS[genre],
        "scope": scope,
        "canonical_order": order,
        "title": f"शीर्षक {wid}",
        "theme": "भक्ति",
        "theme_en": "Devotion",
        "first_line": "नामदेव भक्ति पद ।",
        "lines": ["नामदेव भक्ति पद ।"],
        "hindi_gloss": ["नामदेव (संत नामदेव)"],
        "english_gloss": ["namdev (Sant Namdev)"],
        "hindi_line_translations": ["नामदेव का भक्ति पद।"],
        "english_line_translations": ["A devotional verse of Namdev."],
        "hindi_translation": "संत नामदेव का सरल भक्ति संदेश।",
        "english_translation": "Sant Namdev's simple message of devotion.",
        "translation_hindi": "संत नामदेव का सरल भक्ति संदेश।",
        "translation_english": "Sant Namdev's simple message of devotion.",
        "commentary": "यह मौलिक टिप्पणी है।",
        "tags": ["भक्ति"],
        "sources": [{"collection": fam, "ref": f"ref-{wid}"}],
        "source_ref": f"ref-{wid}",
        "source_family": fam,
        "source_sha256": SAMPLE_SHA256,
        "content_origin": "authored_fresh",
        "attribution": None,
        "notes": [],
        "variants": [],
    }
    if genre == "shabad":
        doc["raga"] = "गउड़ी"
    if is_appendix:
        doc["group_id"] = sc.APPENDIX_GROUP_ID
    doc.update(extra)
    return doc


def _build_fixture_bundle() -> dict[str, object]:
    w1 = _make_single_chunk("namdev_shabad_1", "shabad", 1, 1)
    w2 = _make_single_chunk("namdev_padavali_appendix_10", "padavali", 10, 2, appendix=True)

    c1_raw = sh.compact_json_bytes(w1)
    c2_raw = sh.compact_json_bytes(w2)

    m_shabad = [
        {
            "uid": w1["uid"],
            "poet": sc.POET_ID,
            "poet_name": sc.POET_NAME_HI,
            "genre": "shabad",
            "genre_label": sc.GENRE_LABELS["shabad"],
            "scope": "canonical_core",
            "canonical_order": 1,
            "id": 1,
            "title": w1["title"],
            "theme": w1["theme"],
            "theme_en": w1["theme_en"],
            "first_line": w1["first_line"],
            "raga": "गउड़ी",
            "composition_count": 1,
            "line_count": 1,
            "note_count": 0,
            "variant_count": 0,
            "content_origin": "authored_fresh",
            "supplemental": False,
            "attribution_author": None,
            "chunk": sh.versioned_url("data/site/poets/sant-namdev/works/namdev_shabad_1.json", sh.sha256_bytes(c1_raw)),
            "chunk_type": "json",
            "group_id": "raga-gauri",
            "group_label": "राग गउड़ी",
            "group_order": 1,
        }
    ]
    m_pad = [
        {
            "uid": w2["uid"],
            "poet": sc.POET_ID,
            "poet_name": sc.POET_NAME_HI,
            "genre": "padavali",
            "genre_label": sc.GENRE_LABELS["padavali"],
            "scope": sc.APPENDIX_SCOPE,
            "scope_label": sh.NAMDEV_SCOPE_LABELS[sc.APPENDIX_SCOPE],
            "canonical_order": 2,
            "id": 10,
            "title": w2["title"],
            "theme": w2["theme"],
            "theme_en": w2["theme_en"],
            "first_line": w2["first_line"],
            "composition_count": 1,
            "line_count": 1,
            "note_count": 0,
            "variant_count": 0,
            "content_origin": "authored_fresh",
            "supplemental": True,
            "attribution_author": None,
            "chunk": sh.versioned_url("data/site/poets/sant-namdev/works/namdev_padavali_appendix_10.json", sh.sha256_bytes(c2_raw)),
            "chunk_type": "json",
            "group_id": sc.APPENDIX_GROUP_ID,
            "group_label": sh.APPENDIX_GROUP_LABEL,
            "group_order": 2,
        }
    ]

    ms_bytes = sh.compact_json_bytes(m_shabad)
    mp_bytes = sh.compact_json_bytes(m_pad)
    ms_sha = sh.sha256_bytes(ms_bytes)
    mp_sha = sh.sha256_bytes(mp_bytes)

    manifest_index = {
        "schema_version": 1,
        "kind": sh.MANIFEST_INDEX_KIND,
        "poet": sc.POET_ID,
        "counts": {"works": 2, "compositions": 2, "lines": 2},
        "shards": [
            {
                "id": "shabad",
                "genre": "shabad",
                "id_min": 1,
                "id_max": 1,
                "works": 1,
                "compositions": 1,
                "lines": 1,
                "url": sh.versioned_url("data/site/poets/sant-namdev/manifests/shabad.json", ms_sha),
                "version": sh.version_from_sha256(ms_sha),
                "sha256": ms_sha,
                "bytes": len(ms_bytes),
            },
            {
                "id": "padavali-appendix",
                "genre": "padavali",
                "id_min": 10,
                "id_max": 10,
                "works": 1,
                "compositions": 1,
                "lines": 1,
                "url": sh.versioned_url("data/site/poets/sant-namdev/manifests/padavali-appendix.json", mp_sha),
                "version": sh.version_from_sha256(mp_sha),
                "sha256": mp_sha,
                "bytes": len(mp_bytes),
            },
        ],
    }

    s_shabad = {
        "schema_version": 1,
        "kind": sh.SEARCH_INDEX_KIND,
        "poet": sc.POET_ID,
        "counts": {"works": 1, "compositions": 1, "entries": 1},
        "entries": [
            {
                "uid": "namdev_shabad_1",
                "genre": "shabad",
                "id": 1,
                "original": "नामदेव भक्ति पद ।",
                "gloss": "नामदेव (संत नामदेव)",
                "translation": "संत नामदेव का सरल भक्ति संदेश।",
                "commentary": "यह मौलिक टिप्पणी है।",
            }
        ],
    }
    s_pad = {
        "schema_version": 1,
        "kind": sh.SEARCH_INDEX_KIND,
        "poet": sc.POET_ID,
        "counts": {"works": 1, "compositions": 1, "entries": 1},
        "entries": [
            {
                "uid": "namdev_padavali_appendix_10",
                "genre": "padavali",
                "id": 10,
                "original": "नामदेव भक्ति पद ।",
                "gloss": "नामदेव (संत नामदेव)",
                "translation": "संत नामदेव का सरल भक्ति संदेश।",
                "commentary": "यह मौलिक टिप्पणी है।",
            }
        ],
    }
    ss_bytes = sh.compact_json_bytes(s_shabad)
    sp_bytes = sh.compact_json_bytes(s_pad)
    ss_sha = sh.sha256_bytes(ss_bytes)
    sp_sha = sh.sha256_bytes(sp_bytes)

    search_index = {
        "schema_version": 1,
        "kind": sh.SEARCH_SHARD_INDEX_KIND,
        "poet": sc.POET_ID,
        "counts": {"works": 2, "compositions": 2, "entries": 2},
        "shards": [
            {
                "id": "shabad",
                "genre": "shabad",
                "url": sh.versioned_url("data/site/search/sant-namdev/shabad.json", ss_sha),
                "version": sh.version_from_sha256(ss_sha),
                "sha256": ss_sha,
                "entries": 1,
                "works": 1,
                "bytes": len(ss_bytes),
            },
            {
                "id": "padavali-appendix",
                "genre": "padavali",
                "url": sh.versioned_url("data/site/search/sant-namdev/padavali-appendix.json", sp_sha),
                "version": sh.version_from_sha256(sp_sha),
                "sha256": sp_sha,
                "entries": 1,
                "works": 1,
                "bytes": len(sp_bytes),
            },
        ],
    }

    mi_sha = sh.sha256_bytes(sh.compact_json_bytes(manifest_index))
    si_sha = sh.sha256_bytes(sh.compact_json_bytes(search_index))
    catalog_poet = {
        "id": sc.POET_ID,
        "name": sc.POET_NAME_HI,
        "name_en": sc.POET_NAME_EN,
        "era": "1270–1350 ई.",
        "tradition": "मराठी वारकरी एवं निर्गुण संत परंपरा",
        "region": "पंढरपुर / घुमान",
        "total_works": 2,
        "emblem": "ना",
        "color": "hsl(28, 86%, 54%)",
        "accent": "rgba(234, 128, 36, 0.15)",
        "quote": "नामदेव भक्ति पद ।",
        "quote_en": "A devotional verse of Namdev.",
        "quote_source": "शब्द 1",
        "description": "fixture",
        "genres": [{"id": "shabad", "label": sc.GENRE_LABELS["shabad"], "count": 1, "desc": "fixture"}],
        "composition_total": 2,
        "line_total": 2,
        "manifest_url": sh.versioned_url("data/site/poets/sant-namdev/manifest.json", mi_sha),
        "manifest_version": sh.version_from_sha256(mi_sha),
        "manifest_sharded": True,
        "directory": {
            "genres": [],
            "landing_groups": [],
            "scope_groups": [],
            "attributions": [],
            "supplemental_work_count": 1,
            "start_reading": {},
            "featured": [],
        },
        "search_index_url": sh.versioned_url("data/site/search/sant-namdev.json", si_sha),
        "search_index_version": sh.version_from_sha256(si_sha),
        "search_entry_count": 2,
    }
    catalog_search = {
        "url": sh.versioned_url("data/site/search/sant-namdev.json", si_sha),
        "version": sh.version_from_sha256(si_sha),
        "entries": 2,
        "works": 2,
        "sharded": True,
    }
    return {
        "manifest_index": manifest_index,
        "manifest_shards": {"shabad": m_shabad, "padavali-appendix": m_pad},
        "search_index": search_index,
        "search_shards": {"shabad": s_shabad, "padavali-appendix": s_pad},
        "work_chunks": {"namdev_shabad_1": w1, "namdev_padavali_appendix_10": w2},
        "catalog_poet_entry": catalog_poet,
        "catalog_search_entry": catalog_search,
    }


class ShardContractTests(unittest.TestCase):
    def test_valid_sharded_bundle_passes(self) -> None:
        bundle = _build_fixture_bundle()
        self.assertEqual(sh.validate_sharded_bundle(**bundle), [])

    def test_flat_vs_sharded_fallback_detection(self) -> None:
        bundle = _build_fixture_bundle()
        self.assertEqual(sh.detect_manifest_kind([{"uid": "kabir_shabad_1"}]), "flat")
        self.assertEqual(sh.detect_manifest_kind(bundle["manifest_index"]), "sharded")
        self.assertEqual(sh.detect_search_kind(bundle["search_shards"]["shabad"]), "flat")
        self.assertEqual(sh.detect_search_kind(bundle["search_index"]), "sharded")
        with self.assertRaises(sh.ShardContractError):
            sh.detect_manifest_kind({"kind": "unknown"})
        with self.assertRaises(sh.ShardContractError):
            sh.detect_search_kind([])

    def test_rejects_overlapping_ranges_and_hash_mismatch(self) -> None:
        bundle = _build_fixture_bundle()
        mi = copy.deepcopy(bundle["manifest_index"])
        mi["shards"][1]["genre"] = "shabad"
        mi["shards"][1]["id_min"] = 1
        mi["shards"][1]["id_max"] = 2
        errs = sh.validate_manifest_index(mi)
        self.assertTrue(any("overlapping" in e for e in errs), errs)

        bad_shard = copy.deepcopy(bundle["manifest_shards"]["shabad"])
        bad_shard[0]["title"] = "changed"
        errs = sh.validate_manifest_shard(bad_shard, expected_meta=bundle["manifest_index"]["shards"][0])
        self.assertTrue(any("sha256 mismatch" in e for e in errs), errs)

    def test_rejects_search_union_gap_and_duplicate(self) -> None:
        bundle = _build_fixture_bundle()
        all_manifest = bundle["manifest_shards"]["shabad"] + bundle["manifest_shards"]["padavali-appendix"]
        # Gap
        errs = sh.validate_search_union(all_manifest, [bundle["search_shards"]["shabad"]])
        self.assertTrue(any("missing" in e for e in errs), errs)
        # Duplicate
        errs = sh.validate_search_union(
            all_manifest,
            [
                bundle["search_shards"]["shabad"],
                bundle["search_shards"]["shabad"],
                bundle["search_shards"]["padavali-appendix"],
            ],
        )
        self.assertTrue(any("duplicated" in e for e in errs), errs)

    def test_enforces_byte_budgets(self) -> None:
        bundle = _build_fixture_bundle()
        oversized_chunk = copy.deepcopy(bundle["work_chunks"]["namdev_shabad_1"])
        oversized_chunk["commentary"] = "अ" * 120_000  # > 250 KiB in UTF-8
        errs = sh.validate_work_chunk(oversized_chunk)
        self.assertTrue(any("exceeds budget" in e for e in errs), errs)

        oversized_search = b"x" * (sh.BUDGET_SEARCH_SHARD_BYTES + 1)
        errs = sh.validate_search_shard(bundle["search_shards"]["shabad"], raw_bytes=oversized_search)
        self.assertTrue(any("exceeds budget" in e for e in errs), errs)

    def test_appendix_manifest_entry_requires_isolation_metadata(self) -> None:
        bundle = _build_fixture_bundle()
        bad_app = copy.deepcopy(bundle["manifest_shards"]["padavali-appendix"][0])
        bad_app["supplemental"] = False
        bad_app["group_id"] = "core"
        errs = sh.validate_manifest_entry(bad_app)
        self.assertTrue(any("supplemental=true" in e for e in errs), errs)
        self.assertTrue(any("appendix-v4" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
