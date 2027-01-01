#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Frozen sharded site-data contract, budgets, and validators for Namdev.

Matches the live site architecture (``scripts/site/build_site_data.py`` and
``scripts/site/verify_site_structure.py``) while adding the opt-in sharded
manifest/search contract specified in ``docs/NAMDEV_PLAN.md`` §3.4–3.5.

Existing six poets retain their flat legacy format:
* ``data/site/poets/<poet>/manifest.json`` -> JSON array of entries
* ``data/site/search/<poet>.json`` -> ``poet_search_index`` object

``sant-namdev`` uses the additive sharded format:
* ``data/site/poets/sant-namdev/manifest.json`` -> ``poet_manifest_index``
* ``data/site/poets/sant-namdev/manifests/<id>.json`` -> JSON array of entries
* ``data/site/poets/sant-namdev/works/<uid>.json`` -> work chunk object
* ``data/site/search/sant-namdev.json`` -> ``poet_search_index_shards``
* ``data/site/search/sant-namdev/<id>.json`` -> ``poet_search_index`` shard
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import schema  # noqa: E402

SCHEMA_VERSION = 1

MANIFEST_INDEX_KIND = "poet_manifest_index"
SEARCH_INDEX_KIND = "poet_search_index"
SEARCH_SHARD_INDEX_KIND = "poet_search_index_shards"

# Hard uncompressed byte budgets (docs/NAMDEV_PLAN.md §3.5).
BUDGET_CATALOG_BYTES = 256 * 1024           # 256 KiB
BUDGET_MANIFEST_INDEX_BYTES = 100 * 1024    # 100 KiB
BUDGET_SEARCH_INDEX_BYTES = 100 * 1024      # 100 KiB
BUDGET_MANIFEST_SHARD_BYTES = 300 * 1024    # 300 KiB
BUDGET_WORK_CHUNK_BYTES = 250 * 1024        # 250 KiB
BUDGET_SEARCH_SHARD_BYTES = 1024 * 1024     # 1 MiB

# Scope order/label additions for build_site_data.py (existing scopes preserved).
APPENDIX_SCOPE_ORDER = 5
APPENDIX_GROUP_LABEL = "परिशिष्ट (खंड 4)"
NAMDEV_SCOPE_LABELS: dict[str, str] = dict(schema.SCOPE_LABELS)

VERSION_HEX_RE = re.compile(r"^[0-9a-f]{12}$")
SHARD_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

MANIFEST_INDEX_KEYS: tuple[str, ...] = (
    "schema_version",
    "kind",
    "poet",
    "counts",
    "shards",
)
MANIFEST_SHARD_META_KEYS: tuple[str, ...] = (
    "id",
    "genre",
    "id_min",
    "id_max",
    "works",
    "compositions",
    "lines",
    "url",
    "version",
    "sha256",
    "bytes",
)
MANIFEST_ENTRY_REQUIRED_KEYS: tuple[str, ...] = (
    "uid",
    "poet",
    "poet_name",
    "genre",
    "genre_label",
    "scope",
    "canonical_order",
    "id",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "composition_count",
    "line_count",
    "note_count",
    "variant_count",
    "content_origin",
    "supplemental",
    "attribution_author",
    "chunk",
    "chunk_type",
    "group_id",
    "group_label",
    "group_order",
)
TOC_ENTRY_REQUIRED_KEYS: tuple[str, ...] = (
    "index",
    "order",
    "composition_id",
    "title",
    "first_line",
    "line_count",
    "note_count",
    "variant_count",
    "source_ref",
    "scope",
)

SEARCH_SHARD_INDEX_KEYS: tuple[str, ...] = (
    "schema_version",
    "kind",
    "poet",
    "counts",
    "shards",
)
SEARCH_SHARD_META_KEYS: tuple[str, ...] = (
    "id",
    "genre",
    "url",
    "version",
    "sha256",
    "entries",
    "works",
    "bytes",
)
SEARCH_DOC_KEYS: tuple[str, ...] = (
    "schema_version",
    "kind",
    "poet",
    "counts",
    "entries",
)
SEARCH_ENTRY_ALLOWED_KEYS: frozenset[str] = frozenset(
    {"uid", "genre", "id", "comp", "original", "gloss", "translation", "commentary"}
)

CATALOG_POET_REQUIRED_KEYS: tuple[str, ...] = (
    "id",
    "name",
    "name_en",
    "era",
    "tradition",
    "region",
    "total_works",
    "emblem",
    "color",
    "accent",
    "quote",
    "quote_en",
    "quote_source",
    "description",
    "genres",
    "composition_total",
    "line_total",
    "manifest_url",
    "manifest_version",
    "directory",
    "search_index_url",
    "search_index_version",
    "search_entry_count",
)
DIRECTORY_REQUIRED_KEYS: tuple[str, ...] = (
    "genres",
    "landing_groups",
    "scope_groups",
    "attributions",
    "supplemental_work_count",
    "start_reading",
    "featured",
)


class ShardContractError(ValueError):
    """Raised when a sharded manifest, search doc, chunk, or catalog violates contract."""


def _is_exact_int(value: Any) -> bool:
    return type(value) is int


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def compact_json_bytes(value: Any) -> bytes:
    """Serialize deterministically using the same compact format as ``build_site_data.py``."""
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def version_from_sha256(digest: str) -> str:
    if not (isinstance(digest, str) and schema.SHA256_RE.match(digest)):
        raise ShardContractError(f"invalid sha256 digest: {digest!r}")
    return digest[:12]


def versioned_url(rel_path: str, digest: str) -> str:
    return f"{rel_path}?v={version_from_sha256(digest)}"


def detect_manifest_kind(doc: Any) -> str:
    """Discriminate flat legacy array manifests from sharded manifest indexes."""
    if isinstance(doc, list):
        return "flat"
    if isinstance(doc, dict) and doc.get("kind") == MANIFEST_INDEX_KIND:
        return "sharded"
    raise ShardContractError("unrecognized manifest document shape (expected array or poet_manifest_index)")


def detect_search_kind(doc: Any) -> str:
    """Discriminate flat legacy search docs from sharded search indexes."""
    if isinstance(doc, dict):
        kind = doc.get("kind")
        if kind == SEARCH_INDEX_KIND:
            return "flat"
        if kind == SEARCH_SHARD_INDEX_KIND:
            return "sharded"
    raise ShardContractError(
        "unrecognized search document shape (expected poet_search_index or poet_search_index_shards)"
    )


def _check_budget(raw_bytes: bytes | None, budget: int, label: str) -> list[str]:
    if raw_bytes is None:
        return []
    size = len(raw_bytes)
    if size > budget:
        return [f"{label} size {size} bytes exceeds budget {budget} bytes"]
    return []


def validate_manifest_entry(entry: Any, *, poet_id: str = schema.POET_ID, label: str = "entry") -> list[str]:
    """Validate one manifest entry matching the live ``build_site_data.py`` shape."""
    if not isinstance(entry, dict):
        return [f"{label} must be an object"]
    errors: list[str] = []
    missing = sorted(set(MANIFEST_ENTRY_REQUIRED_KEYS) - set(entry.keys()))
    if missing:
        errors.append(f"{label} missing required keys: {missing}")

    if entry.get("poet") != poet_id:
        errors.append(f"{label}.poet must be {poet_id!r}, got {entry.get('poet')!r}")
    genre = entry.get("genre")
    if poet_id == schema.POET_ID:
        if genre not in schema.GENRES:
            errors.append(f"{label}.genre invalid: {genre!r}")
        errors.extend(
            schema.validate_uid(
                entry.get("uid"),
                genre=genre if genre in schema.GENRES else None,
                work_id=entry.get("id"),
                scope=entry.get("scope"),
            )
        )
        if entry.get("scope") not in schema.SCOPES:
            errors.append(f"{label}.scope invalid: {entry.get('scope')!r}")
        if entry.get("scope") == schema.APPENDIX_SCOPE:
            if entry.get("supplemental") is not True:
                errors.append(f"{label}: appendix entry must set supplemental=true")
            if entry.get("group_id") != schema.APPENDIX_GROUP_ID:
                errors.append(f"{label}: appendix entry must set group_id={schema.APPENDIX_GROUP_ID!r}")
            if entry.get("scope_label") != NAMDEV_SCOPE_LABELS[schema.APPENDIX_SCOPE]:
                errors.append(
                    f"{label}: appendix entry must set scope_label={NAMDEV_SCOPE_LABELS[schema.APPENDIX_SCOPE]!r}"
                )
        if genre == "shabad" and not _is_nonempty_str(entry.get("raga")):
            errors.append(f"{label}.raga is required for Namdev shabad manifest entry")

    for count_key in ("id", "canonical_order", "composition_count"):
        if not (_is_exact_int(entry.get(count_key)) and entry[count_key] >= 1):
            errors.append(f"{label}.{count_key} must be a positive integer")
    for count_key in ("line_count", "note_count", "variant_count", "group_order"):
        if not (_is_exact_int(entry.get(count_key)) and entry[count_key] >= 0):
            errors.append(f"{label}.{count_key} must be a non-negative integer")
    if type(entry.get("supplemental")) is not bool:
        errors.append(f"{label}.supplemental must be a boolean")
    if entry.get("chunk_type") != "json":
        errors.append(f"{label}.chunk_type must be 'json' for Namdev")
    if not _is_nonempty_str(entry.get("chunk")) or "?v=" not in str(entry.get("chunk")):
        errors.append(f"{label}.chunk must be a versioned chunk URL")
    for text_key in ("title", "first_line", "group_id", "group_label"):
        if not _is_nonempty_str(entry.get(text_key)):
            errors.append(f"{label}.{text_key} must be a non-empty string")

    toc = entry.get("composition_toc")
    comp_count = entry.get("composition_count")
    if toc is not None:
        if not isinstance(toc, list) or not toc:
            errors.append(f"{label}.composition_toc must be a non-empty list when present")
        else:
            if _is_exact_int(comp_count) and len(toc) != comp_count:
                errors.append(f"{label}.composition_toc length {len(toc)} != composition_count {comp_count}")
            for idx, item in enumerate(toc, 1):
                if not isinstance(item, dict):
                    errors.append(f"{label}.composition_toc[{idx - 1}] must be an object")
                    continue
                t_missing = sorted(set(TOC_ENTRY_REQUIRED_KEYS) - set(item.keys()))
                if t_missing:
                    errors.append(f"{label}.composition_toc[{idx - 1}] missing keys: {t_missing}")
                if item.get("index") != idx or item.get("order") != idx:
                    errors.append(f"{label}.composition_toc[{idx - 1}] index/order must equal {idx}")
    elif _is_exact_int(comp_count) and comp_count > 1:
        errors.append(f"{label}: multi-composition entry (count={comp_count}) requires composition_toc")

    return errors


def validate_manifest_index(
    index_doc: Any,
    *,
    poet_id: str = schema.POET_ID,
    raw_bytes: bytes | None = None,
) -> list[str]:
    """Validate ``data/site/poets/<poet>/manifest.json`` shard index."""
    if not isinstance(index_doc, dict):
        return ["manifest index must be an object"]
    errors: list[str] = []
    errors.extend(_check_budget(raw_bytes, BUDGET_MANIFEST_INDEX_BYTES, "manifest index"))

    missing = sorted(set(MANIFEST_INDEX_KEYS) - set(index_doc.keys()))
    extra = sorted(set(index_doc.keys()) - set(MANIFEST_INDEX_KEYS))
    if missing:
        errors.append(f"manifest index missing keys: {missing}")
    if extra:
        errors.append(f"manifest index unexpected keys: {extra}")

    if index_doc.get("schema_version") != SCHEMA_VERSION or not _is_exact_int(index_doc.get("schema_version")):
        errors.append(f"manifest index schema_version must be integer {SCHEMA_VERSION}")
    if index_doc.get("kind") != MANIFEST_INDEX_KIND:
        errors.append(f"manifest index kind must be {MANIFEST_INDEX_KIND!r}")
    if index_doc.get("poet") != poet_id:
        errors.append(f"manifest index poet must be {poet_id!r}")

    counts = index_doc.get("counts")
    if not isinstance(counts, dict) or set(counts.keys()) != {"works", "compositions", "lines"}:
        errors.append("manifest index counts must have exact keys {'works','compositions','lines'}")
    shards = index_doc.get("shards")
    if not isinstance(shards, list) or not shards:
        errors.append("manifest index shards must be a non-empty list")
        return errors

    seen_ids: set[str] = set()
    sum_works = sum_comps = sum_lines = 0
    genre_ranges: dict[str, list[tuple[int, int, str]]] = {}

    for idx, meta in enumerate(shards):
        lbl = f"manifest_index.shards[{idx}]"
        if not isinstance(meta, dict):
            errors.append(f"{lbl} must be an object")
            continue
        m_missing = sorted(set(MANIFEST_SHARD_META_KEYS) - set(meta.keys()))
        if m_missing:
            errors.append(f"{lbl} missing keys: {m_missing}")
        sid = meta.get("id")
        if not (isinstance(sid, str) and SHARD_ID_RE.match(sid)):
            errors.append(f"{lbl}.id invalid: {sid!r}")
        elif sid in seen_ids:
            errors.append(f"duplicate manifest shard id: {sid!r}")
        else:
            seen_ids.add(sid)

        genre = meta.get("genre")
        if poet_id == schema.POET_ID and genre not in schema.GENRES:
            errors.append(f"{lbl}.genre invalid: {genre!r}")
        id_min = meta.get("id_min")
        id_max = meta.get("id_max")
        if not (_is_exact_int(id_min) and _is_exact_int(id_max) and 1 <= id_min <= id_max):
            errors.append(f"{lbl}: require integer 1 <= id_min <= id_max")
        elif isinstance(genre, str) and isinstance(sid, str):
            genre_ranges.setdefault(genre, []).append((id_min, id_max, sid))

        for k in ("works", "compositions"):
            if not (_is_exact_int(meta.get(k)) and meta[k] >= 1):
                errors.append(f"{lbl}.{k} must be a positive integer")
        if not (_is_exact_int(meta.get("lines")) and meta["lines"] >= 0):
            errors.append(f"{lbl}.lines must be a non-negative integer")
        if not (_is_exact_int(meta.get("bytes")) and 0 < meta["bytes"] <= BUDGET_MANIFEST_SHARD_BYTES):
            errors.append(f"{lbl}.bytes must be in 1..{BUDGET_MANIFEST_SHARD_BYTES}")

        digest = meta.get("sha256")
        ver = meta.get("version")
        url = meta.get("url")
        if not (isinstance(digest, str) and schema.SHA256_RE.match(digest)):
            errors.append(f"{lbl}.sha256 invalid")
        if not (isinstance(ver, str) and VERSION_HEX_RE.match(ver)):
            errors.append(f"{lbl}.version must be 12 lowercase hex chars")
        elif isinstance(digest, str) and schema.SHA256_RE.match(digest) and ver != digest[:12]:
            errors.append(f"{lbl}.version {ver!r} != sha256[:12] {digest[:12]!r}")
        expected_url = f"data/site/poets/{poet_id}/manifests/{sid}.json?v={ver}"
        if url != expected_url:
            errors.append(f"{lbl}.url {url!r} != expected {expected_url!r}")

        if _is_exact_int(meta.get("works")):
            sum_works += meta["works"]
        if _is_exact_int(meta.get("compositions")):
            sum_comps += meta["compositions"]
        if _is_exact_int(meta.get("lines")):
            sum_lines += meta["lines"]

    # Shard ID ranges within a genre must not overlap.
    for genre, ranges in genre_ranges.items():
        ordered = sorted(ranges)
        for (lo1, hi1, s1), (lo2, hi2, s2) in zip(ordered, ordered[1:]):
            if lo2 <= hi1:
                errors.append(
                    f"overlapping manifest shard ID ranges in genre {genre!r}: "
                    f"{s1} ({lo1}-{hi1}) vs {s2} ({lo2}-{hi2})"
                )

    if isinstance(counts, dict):
        if counts.get("works") != sum_works:
            errors.append(f"manifest index counts.works {counts.get('works')} != sum {sum_works}")
        if counts.get("compositions") != sum_comps:
            errors.append(f"manifest index counts.compositions {counts.get('compositions')} != sum {sum_comps}")
        if counts.get("lines") != sum_lines:
            errors.append(f"manifest index counts.lines {counts.get('lines')} != sum {sum_lines}")
    return errors


def validate_manifest_shard(
    shard_doc: Any,
    *,
    expected_meta: Mapping[str, Any] | None = None,
    poet_id: str = schema.POET_ID,
    raw_bytes: bytes | None = None,
) -> list[str]:
    """Validate a manifest shard JSON array against contract, metadata, and budget."""
    if not isinstance(shard_doc, list) or not shard_doc:
        return ["manifest shard must be a non-empty JSON array"]
    errors: list[str] = []
    if raw_bytes is None:
        raw_bytes = compact_json_bytes(shard_doc)
    errors.extend(_check_budget(raw_bytes, BUDGET_MANIFEST_SHARD_BYTES, "manifest shard"))

    seen_uids: set[str] = set()
    works = comps = lines = 0
    ids: list[int] = []
    for idx, entry in enumerate(shard_doc):
        errors.extend(validate_manifest_entry(entry, poet_id=poet_id, label=f"shard[{idx}]"))
        if isinstance(entry, dict):
            uid = entry.get("uid")
            if isinstance(uid, str):
                if uid in seen_uids:
                    errors.append(f"duplicate uid in manifest shard: {uid!r}")
                seen_uids.add(uid)
            works += 1
            if _is_exact_int(entry.get("composition_count")):
                comps += entry["composition_count"]
            if _is_exact_int(entry.get("line_count")):
                lines += entry["line_count"]
            if _is_exact_int(entry.get("id")):
                ids.append(entry["id"])
            if expected_meta is not None and entry.get("genre") != expected_meta.get("genre"):
                errors.append(
                    f"shard[{idx}].genre {entry.get('genre')!r} != shard meta genre {expected_meta.get('genre')!r}"
                )

    if expected_meta is not None:
        sid = expected_meta.get("id")
        if works != expected_meta.get("works"):
            errors.append(f"manifest shard {sid!r} works {works} != meta {expected_meta.get('works')}")
        if comps != expected_meta.get("compositions"):
            errors.append(f"manifest shard {sid!r} compositions {comps} != meta {expected_meta.get('compositions')}")
        if lines != expected_meta.get("lines"):
            errors.append(f"manifest shard {sid!r} lines {lines} != meta {expected_meta.get('lines')}")
        if ids:
            if min(ids) != expected_meta.get("id_min") or max(ids) != expected_meta.get("id_max"):
                errors.append(
                    f"manifest shard {sid!r} ID span ({min(ids)}-{max(ids)}) != "
                    f"meta ({expected_meta.get('id_min')}-{expected_meta.get('id_max')})"
                )
        actual_sha = sha256_bytes(raw_bytes)
        if actual_sha != expected_meta.get("sha256"):
            errors.append(f"manifest shard {sid!r} sha256 mismatch")
        if len(raw_bytes) != expected_meta.get("bytes"):
            errors.append(f"manifest shard {sid!r} bytes {len(raw_bytes)} != meta {expected_meta.get('bytes')}")
    return errors


def validate_search_shard_index(
    index_doc: Any,
    *,
    poet_id: str = schema.POET_ID,
    raw_bytes: bytes | None = None,
) -> list[str]:
    """Validate ``data/site/search/<poet>.json`` shard index."""
    if not isinstance(index_doc, dict):
        return ["search shard index must be an object"]
    errors: list[str] = []
    errors.extend(_check_budget(raw_bytes, BUDGET_SEARCH_INDEX_BYTES, "search shard index"))

    missing = sorted(set(SEARCH_SHARD_INDEX_KEYS) - set(index_doc.keys()))
    extra = sorted(set(index_doc.keys()) - set(SEARCH_SHARD_INDEX_KEYS))
    if missing:
        errors.append(f"search shard index missing keys: {missing}")
    if extra:
        errors.append(f"search shard index unexpected keys: {extra}")

    if index_doc.get("schema_version") != SCHEMA_VERSION or not _is_exact_int(index_doc.get("schema_version")):
        errors.append(f"search shard index schema_version must be integer {SCHEMA_VERSION}")
    if index_doc.get("kind") != SEARCH_SHARD_INDEX_KIND:
        errors.append(f"search shard index kind must be {SEARCH_SHARD_INDEX_KIND!r}")
    if index_doc.get("poet") != poet_id:
        errors.append(f"search shard index poet must be {poet_id!r}")

    counts = index_doc.get("counts")
    if not isinstance(counts, dict) or set(counts.keys()) != {"works", "compositions", "entries"}:
        errors.append("search shard index counts must have exact keys {'works','compositions','entries'}")
    shards = index_doc.get("shards")
    if not isinstance(shards, list) or not shards:
        errors.append("search shard index shards must be a non-empty list")
        return errors

    seen_ids: set[str] = set()
    sum_works = sum_entries = 0
    for idx, meta in enumerate(shards):
        lbl = f"search_index.shards[{idx}]"
        if not isinstance(meta, dict):
            errors.append(f"{lbl} must be an object")
            continue
        m_missing = sorted(set(SEARCH_SHARD_META_KEYS) - set(meta.keys()))
        if m_missing:
            errors.append(f"{lbl} missing keys: {m_missing}")
        sid = meta.get("id")
        if not (isinstance(sid, str) and SHARD_ID_RE.match(sid)):
            errors.append(f"{lbl}.id invalid: {sid!r}")
        elif sid in seen_ids:
            errors.append(f"duplicate search shard id: {sid!r}")
        else:
            seen_ids.add(sid)
        if poet_id == schema.POET_ID and meta.get("genre") not in schema.GENRES:
            errors.append(f"{lbl}.genre invalid: {meta.get('genre')!r}")
        for k in ("entries", "works"):
            if not (_is_exact_int(meta.get(k)) and meta[k] >= 1):
                errors.append(f"{lbl}.{k} must be a positive integer")
        if not (_is_exact_int(meta.get("bytes")) and 0 < meta["bytes"] <= BUDGET_SEARCH_SHARD_BYTES):
            errors.append(f"{lbl}.bytes must be in 1..{BUDGET_SEARCH_SHARD_BYTES}")
        digest = meta.get("sha256")
        ver = meta.get("version")
        url = meta.get("url")
        if not (isinstance(digest, str) and schema.SHA256_RE.match(digest)):
            errors.append(f"{lbl}.sha256 invalid")
        if not (isinstance(ver, str) and VERSION_HEX_RE.match(ver)):
            errors.append(f"{lbl}.version must be 12 lowercase hex chars")
        elif isinstance(digest, str) and schema.SHA256_RE.match(digest) and ver != digest[:12]:
            errors.append(f"{lbl}.version {ver!r} != sha256[:12] {digest[:12]!r}")
        expected_url = f"data/site/search/{poet_id}/{sid}.json?v={ver}"
        if url != expected_url:
            errors.append(f"{lbl}.url {url!r} != expected {expected_url!r}")
        if _is_exact_int(meta.get("works")):
            sum_works += meta["works"]
        if _is_exact_int(meta.get("entries")):
            sum_entries += meta["entries"]

    if isinstance(counts, dict):
        if counts.get("works") != sum_works:
            errors.append(f"search index counts.works {counts.get('works')} != sum {sum_works}")
        if counts.get("entries") != sum_entries:
            errors.append(f"search index counts.entries {counts.get('entries')} != sum {sum_entries}")
        if counts.get("compositions") != counts.get("entries"):
            errors.append(
                f"search index counts.compositions {counts.get('compositions')} != entries {counts.get('entries')}"
            )
    return errors


def validate_search_shard(
    shard_doc: Any,
    *,
    expected_meta: Mapping[str, Any] | None = None,
    poet_id: str = schema.POET_ID,
    raw_bytes: bytes | None = None,
) -> list[str]:
    """Validate a ``poet_search_index`` shard document and its byte budget."""
    if not isinstance(shard_doc, dict):
        return ["search shard must be an object"]
    errors: list[str] = []
    if raw_bytes is None:
        raw_bytes = compact_json_bytes(shard_doc)
    errors.extend(_check_budget(raw_bytes, BUDGET_SEARCH_SHARD_BYTES, "search shard"))

    missing = sorted(set(SEARCH_DOC_KEYS) - set(shard_doc.keys()))
    extra = sorted(set(shard_doc.keys()) - set(SEARCH_DOC_KEYS))
    if missing:
        errors.append(f"search shard missing keys: {missing}")
    if extra:
        errors.append(f"search shard unexpected keys: {extra}")
    if shard_doc.get("schema_version") != SCHEMA_VERSION or not _is_exact_int(shard_doc.get("schema_version")):
        errors.append(f"search shard schema_version must be integer {SCHEMA_VERSION}")
    if shard_doc.get("kind") != SEARCH_INDEX_KIND:
        errors.append(f"search shard kind must be {SEARCH_INDEX_KIND!r}")
    if shard_doc.get("poet") != poet_id:
        errors.append(f"search shard poet must be {poet_id!r}")

    entries = shard_doc.get("entries")
    if not isinstance(entries, list) or not entries:
        errors.append("search shard entries must be a non-empty list")
        return errors

    seen_keys: set[tuple[str, int | None]] = set()
    uids: set[str] = set()
    for idx, entry in enumerate(entries):
        lbl = f"search_shard.entries[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{lbl} must be an object")
            continue
        unexpected = sorted(set(entry.keys()) - SEARCH_ENTRY_ALLOWED_KEYS)
        if unexpected:
            errors.append(f"{lbl} unexpected keys: {unexpected}")
        for req in ("uid", "genre", "id"):
            if req not in entry:
                errors.append(f"{lbl} missing key {req!r}")
        uid = entry.get("uid")
        comp = entry.get("comp")
        if comp is not None and not (_is_exact_int(comp) and comp >= 1):
            errors.append(f"{lbl}.comp must be a positive integer")
        if isinstance(uid, str):
            uids.add(uid)
            k = (uid, comp if _is_exact_int(comp) else None)
            if k in seen_keys:
                errors.append(f"duplicate search entry key inside shard: {k!r}")
            seen_keys.add(k)
        for text_field in ("original", "gloss", "translation", "commentary"):
            if text_field in entry and not _is_nonempty_str(entry[text_field]):
                errors.append(f"{lbl}.{text_field} must be non-empty when present")
        if expected_meta is not None and entry.get("genre") != expected_meta.get("genre"):
            errors.append(
                f"{lbl}.genre {entry.get('genre')!r} != meta genre {expected_meta.get('genre')!r}"
            )

    counts = shard_doc.get("counts")
    if isinstance(counts, dict):
        if counts.get("entries") != len(entries):
            errors.append(f"search shard counts.entries {counts.get('entries')} != len {len(entries)}")
        if counts.get("works") != len(uids):
            errors.append(f"search shard counts.works {counts.get('works')} != distinct uids {len(uids)}")
    else:
        errors.append("search shard counts must be an object")

    if expected_meta is not None:
        sid = expected_meta.get("id")
        if len(entries) != expected_meta.get("entries"):
            errors.append(f"search shard {sid!r} entries {len(entries)} != meta {expected_meta.get('entries')}")
        if len(uids) != expected_meta.get("works"):
            errors.append(f"search shard {sid!r} works {len(uids)} != meta {expected_meta.get('works')}")
        if sha256_bytes(raw_bytes) != expected_meta.get("sha256"):
            errors.append(f"search shard {sid!r} sha256 mismatch")
        if len(raw_bytes) != expected_meta.get("bytes"):
            errors.append(f"search shard {sid!r} bytes {len(raw_bytes)} != meta {expected_meta.get('bytes')}")
    return errors


def validate_work_chunk(
    chunk_doc: Any,
    *,
    raw_bytes: bytes | None = None,
    require_authored: bool = True,
) -> list[str]:
    """Validate a per-work JSON chunk against canonical schema and 250 KiB budget."""
    if raw_bytes is None and isinstance(chunk_doc, dict):
        raw_bytes = compact_json_bytes(chunk_doc)
    errors = _check_budget(raw_bytes, BUDGET_WORK_CHUNK_BYTES, "work chunk")
    errors.extend(schema.validate_canonical_work(chunk_doc, require_authored=require_authored))
    return errors


def validate_catalog_poet_entry(entry: Any, *, sharded: bool = True) -> list[str]:
    """Validate a poet entry inside ``data/site/catalog.js``."""
    if not isinstance(entry, dict):
        return ["catalog poet entry must be an object"]
    errors: list[str] = []
    missing = sorted(set(CATALOG_POET_REQUIRED_KEYS) - set(entry.keys()))
    if missing:
        errors.append(f"catalog poet entry missing keys: {missing}")
    if sharded and entry.get("manifest_sharded") is not True:
        errors.append("sharded catalog poet entry must set manifest_sharded=true")
    if not sharded and entry.get("manifest_sharded") is True:
        errors.append("flat catalog poet entry must not set manifest_sharded=true")

    directory = entry.get("directory")
    if not isinstance(directory, dict):
        errors.append("catalog poet entry directory must be an object")
    else:
        d_missing = sorted(set(DIRECTORY_REQUIRED_KEYS) - set(directory.keys()))
        if d_missing:
            errors.append(f"catalog poet directory missing keys: {d_missing}")
    return errors


def validate_search_union(
    manifest_entries: Sequence[Mapping[str, Any]],
    search_shards: Sequence[Mapping[str, Any]],
) -> list[str]:
    """Confirm every composition appears in exactly one search shard (no gap/dup)."""
    expected: set[tuple[str, int | None]] = set()
    for entry in manifest_entries:
        uid = str(entry["uid"])
        toc = entry.get("composition_toc")
        if isinstance(toc, list) and len(toc) > 1:
            for item in toc:
                expected.add((uid, int(item["index"])))
        else:
            expected.add((uid, None))

    seen: set[tuple[str, int | None]] = set()
    errors: list[str] = []
    for s_idx, shard in enumerate(search_shards):
        for entry in shard.get("entries") or []:
            comp = entry.get("comp")
            key = (str(entry["uid"]), int(comp) if comp is not None else None)
            if key in seen:
                errors.append(f"composition {key!r} duplicated across search shards (shard #{s_idx})")
            seen.add(key)

    missing = sorted(expected - seen, key=lambda k: (k[0], k[1] or 0))
    extra = sorted(seen - expected, key=lambda k: (k[0], k[1] or 0))
    if missing:
        errors.append(f"compositions missing from search shards: {missing[:10]}")
    if extra:
        errors.append(f"unexpected compositions in search shards: {extra[:10]}")
    return errors


def validate_sharded_bundle(
    *,
    manifest_index: Mapping[str, Any],
    manifest_shards: Mapping[str, Any],
    search_index: Mapping[str, Any],
    search_shards: Mapping[str, Any],
    work_chunks: Mapping[str, Any],
    catalog_poet_entry: Mapping[str, Any],
    catalog_search_entry: Mapping[str, Any],
    poet_id: str = schema.POET_ID,
) -> list[str]:
    """Run full cross-artifact validation on a sharded poet bundle."""
    errors: list[str] = []
    errors.extend(validate_manifest_index(manifest_index, poet_id=poet_id, raw_bytes=compact_json_bytes(manifest_index)))
    errors.extend(validate_search_shard_index(search_index, poet_id=poet_id, raw_bytes=compact_json_bytes(search_index)))
    errors.extend(validate_catalog_poet_entry(catalog_poet_entry, sharded=True))

    if catalog_search_entry.get("sharded") is not True:
        errors.append("catalog.search.poets[poet].sharded must be true")
    if catalog_search_entry.get("works") != manifest_index.get("counts", {}).get("works"):
        errors.append("catalog search works != manifest index works")
    if catalog_search_entry.get("entries") != search_index.get("counts", {}).get("entries"):
        errors.append("catalog search entries != search index entries")

    all_manifest_entries: list[dict[str, Any]] = []
    for meta in manifest_index.get("shards") or []:
        sid = meta["id"]
        if sid not in manifest_shards:
            errors.append(f"missing manifest shard payload for {sid!r}")
            continue
        s_doc = manifest_shards[sid]
        errors.extend(validate_manifest_shard(s_doc, expected_meta=meta, poet_id=poet_id))
        if isinstance(s_doc, list):
            all_manifest_entries.extend(s_doc)

    extra_m_shards = sorted(set(manifest_shards.keys()) - {m["id"] for m in manifest_index.get("shards") or []})
    if extra_m_shards:
        errors.append(f"unreferenced manifest shards: {extra_m_shards}")

    all_search_docs: list[Mapping[str, Any]] = []
    for meta in search_index.get("shards") or []:
        sid = meta["id"]
        if sid not in search_shards:
            errors.append(f"missing search shard payload for {sid!r}")
            continue
        s_doc = search_shards[sid]
        errors.extend(validate_search_shard(s_doc, expected_meta=meta, poet_id=poet_id))
        if isinstance(s_doc, Mapping):
            all_search_docs.append(s_doc)

    extra_s_shards = sorted(set(search_shards.keys()) - {m["id"] for m in search_index.get("shards") or []})
    if extra_s_shards:
        errors.append(f"unreferenced search shards: {extra_s_shards}")

    errors.extend(validate_search_union(all_manifest_entries, all_search_docs))

    for entry in all_manifest_entries:
        uid = entry["uid"]
        if uid not in work_chunks:
            errors.append(f"missing work chunk for {uid!r}")
            continue
        errors.extend(validate_work_chunk(work_chunks[uid]))

    extra_chunks = sorted(set(work_chunks.keys()) - {e["uid"] for e in all_manifest_entries})
    if extra_chunks:
        errors.append(f"unreferenced work chunks: {extra_chunks}")

    return errors
