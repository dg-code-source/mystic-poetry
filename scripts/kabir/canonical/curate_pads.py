# -*- coding: utf-8 -*-
"""Deterministic curated Pad content builder for the Kabir canonical core.

Phase 3.4 produces ``data/kabir/canonical/curated/pads.json`` from four
pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (17 grouped
  GV raag works / 3,072 legacy rows);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* immutable raw ``data/kabir/canonical/raw/granthavali_pads.json`` (404 main
  pads across 17 TOC-ordered raags, 29 notes, 4 variants, 1 editorial
  frontmatter entry, and the excluded 36-line Suho Granth Bavani appendix);
* immutable raw ``data/kabir/canonical/raw/pad_parishisht.json`` (221
  recensions; the 49 reviewed unique pads are grouped into ``kabir_pad_18``).

All 404 GV main pad compositions keep their legacy glosses and line-aligned
Hindi/English translations. Verse lines come verbatim from canonical raw
extraction. Legacy header rows, note/variant lines, editorial frontmatter, and
the appended Suho Granth Bavani excerpt stay out of main verse coverage; notes,
variants, and frontmatter remain structured metadata. GV works follow raag TOC
order 1..17 and keep their legacy UIDs and curated work metadata, including
the legacy raag-level summary translations. The grouped Pad-Parishisht work
``kabir_pad_18`` carries all 49 unique pads in ascending pad-number order with
their canonical raw lines, sources, note metadata, and frontmatter. Its fresh
glosses, translations, commentary, and work metadata are authored in Step 3.8
in five reviewed batches of at most 10 compositions each; every line has
aligned Hindi/English content and no placeholders.

No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_pads
    python3 -m scripts.kabir.canonical.curate_pads --check
    python3 scripts/kabir/canonical/curate_pads.py --check
"""

from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import audit_all_translations as AUDIT  # noqa: E402
from scripts.kabir.canonical import (
    pad_parishisht_content_batch_1 as _PP_BATCH_1,
)
from scripts.kabir.canonical import (
    pad_parishisht_content_batch_2 as _PP_BATCH_2,
)
from scripts.kabir.canonical import (
    pad_parishisht_content_batch_3 as _PP_BATCH_3,
)
from scripts.kabir.canonical import (
    pad_parishisht_content_batch_4 as _PP_BATCH_4,
)
from scripts.kabir.canonical import (
    pad_parishisht_content_batch_5 as _PP_BATCH_5,
)
from scripts.kabir.canonical import migrate_curated as M  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402

LEGACY_PATH = M.LEGACY_PATH
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_GV_PADS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_pads.json"
)
RAW_PP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "pad_parishisht.json"
)
OUTPUT_PATH = ROOT / "data" / "kabir" / "canonical" / "curated" / "pads.json"

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_pads"
CURATED_GENRE = "pad"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_GV_PADS_SHA256 = (
    "1d98d9f5d8791f8ec9b3551147ff83c1232208b6827782a7c9ddd09cec0bd0b7"
)
RAW_PP_SHA256 = (
    "fa093b8c92d0f84c1ae42621e29121fffcb5616cf3c51bc834a763fa447cbda2"
)

EXPECTED_GV_WORK_COUNT = S.TARGET_GV_PAD_RAAG_COUNT  # 17
EXPECTED_PP_WORK_COUNT = 1
EXPECTED_WORK_COUNT = EXPECTED_GV_WORK_COUNT + EXPECTED_PP_WORK_COUNT  # 18
EXPECTED_GV_COMPOSITION_COUNT = S.TARGET_GV_MAIN_PAD_COUNT  # 404
EXPECTED_PP_COMPOSITION_COUNT = S.TARGET_PP_UNIQUE_COUNT  # 49
EXPECTED_COMPOSITION_COUNT = (
    EXPECTED_GV_COMPOSITION_COUNT + EXPECTED_PP_COMPOSITION_COUNT
)  # 453
EXPECTED_GV_MAIN_LINE_COUNT = S.TARGET_GV_MAIN_PAD_LINE_COUNT  # 2907
EXPECTED_PP_MAIN_LINE_COUNT = S.TARGET_PP_UNIQUE_LINE_COUNT  # 339
EXPECTED_MAIN_LINE_COUNT = (
    EXPECTED_GV_MAIN_LINE_COUNT + EXPECTED_PP_MAIN_LINE_COUNT
)  # 3246
EXPECTED_MIGRATED_WORK_COUNT = EXPECTED_GV_WORK_COUNT
EXPECTED_MIGRATED_LEGACY_LINE_COUNT = 3072
EXPECTED_GV_NOTE_COUNT = S.TARGET_GV_MAIN_PAD_NOTE_COUNT  # 29
EXPECTED_PP_NOTE_COUNT = S.TARGET_PP_UNIQUE_NOTE_COUNT  # 1
EXPECTED_NOTE_COUNT = EXPECTED_GV_NOTE_COUNT + EXPECTED_PP_NOTE_COUNT  # 30
EXPECTED_VARIANT_COUNT = S.TARGET_GV_MAIN_PAD_VARIANT_COUNT  # 4
EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES = 2
EXPECTED_GV_FRONTMATTER_LINE_GLOSS_COUNT = 1
EXPECTED_SUHO_LINE_COUNT = 23
EXPECTED_SUHO_APPENDIX_LINE_COUNT = 36

# Step 3.8 fills these in reviewed batches of at most 10 PP compositions.
# Batch 1: pads 3, 6, 7, 10, 13, 14, 18, 20, 25, 30 (66 lines).
# Batch 2: pads 31, 33, 36, 42, 58, 71, 77, 86, 88, 91 (60 lines).
# Batch 3: pads 93, 98, 101, 102, 103, 126, 132, 133, 135, 137 (94 lines).
# Batch 4: pads 138, 139, 140, 143, 145, 148, 149, 157, 160, 161 (74 lines).
# Batch 5: pads 166, 172, 173, 176, 187, 189, 198, 210, 220 (45 lines).
EXPECTED_AUTHORED_PP_COMPOSITION_COUNT = 49
EXPECTED_AUTHORED_PP_LINE_COUNT = 339
EXPECTED_PENDING_PP_COMPOSITION_COUNT = (
    EXPECTED_PP_COMPOSITION_COUNT - EXPECTED_AUTHORED_PP_COMPOSITION_COUNT
)
EXPECTED_AUTHORED_PP_WORK_COUNT = 1
EXPECTED_PENDING_PP_WORK_COUNT = (
    EXPECTED_PP_WORK_COUNT - EXPECTED_AUTHORED_PP_WORK_COUNT
)

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
TOP_LEVEL_KEYS = (
    "schema_version",
    "generator",
    "genre",
    "source_snapshot",
    "summary",
    "works",
)
SUMMARY_KEYS = (
    "works",
    "compositions",
    "main_lines",
    "gv_raag_works",
    "parishisht_unique_works",
    "gv_compositions",
    "parishisht_unique_compositions",
    "gv_main_lines",
    "parishisht_unique_main_lines",
    "migrated_legacy_works",
    "authored_new_works",
    "pending_authored_works",
    "authored_pp_compositions",
    "pending_pp_compositions",
    "content_complete_compositions",
    "pending_content_compositions",
    "editorial_frontmatter_entries",
    "notes",
    "variants",
    "hindi_gloss_lines",
    "english_gloss_lines",
    "hindi_line_translation_lines",
    "english_line_translation_lines",
)
PRESERVED_LEGACY_METADATA_FIELDS = (
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "commentary",
    "tags",
)
GV_WORK_REQUIRED_KEYS = frozenset(
    set(PRESERVED_LEGACY_METADATA_FIELDS)
    | {
        "uid",
        "genre",
        "scope",
        "canonical_order",
        "content_origin",
        "sources",
        "lines",
        "compositions",
    }
)
GV_WORK_OPTIONAL_KEYS = frozenset({"editorial_frontmatter"})
PP_WORK_REQUIRED_KEYS = frozenset(
    {
        "uid",
        "genre",
        "scope",
        "canonical_order",
        "title",
        "first_line",
        "content_origin",
        "sources",
        "lines",
        "compositions",
    }
)
PP_WORK_AUTHORED_METADATA_KEYS = frozenset(
    {"theme", "theme_en", "commentary", "tags"}
)
PP_WORK_OPTIONAL_KEYS = frozenset({"editorial_frontmatter"})
GV_COMPOSITION_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "title",
        "raag_key",
        "pad_number",
        "source_ref",
        "sources",
        "lines",
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    }
)
GV_COMPOSITION_OPTIONAL_KEYS = frozenset({"notes", "variants"})
PP_COMPOSITION_BASE_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "title",
        "pad_number",
        "source_ref",
        "sources",
        "lines",
    }
)
PP_COMPOSITION_CONTENT_KEYS = frozenset(
    set(LINE_CONTENT_FIELDS) | {"commentary", "theme", "theme_en"}
)
PP_COMPOSITION_OPTIONAL_KEYS = frozenset({"notes", "variants"})
GV_FRONTMATTER_ENTRY_KEYS = frozenset(
    {
        "frontmatter_index",
        "raag_key",
        "kind",
        "text",
        "source_ref",
        "line_glosses",
    }
)
PP_FRONTMATTER_ENTRY_KEYS = frozenset(
    {"frontmatter_index", "kind", "text", "source_ref"}
)
FRONTMATTER_LINE_GLOSS_KEYS = frozenset(
    {
        "line_index",
        "text",
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translation",
        "english_line_translation",
    }
)

# Fresh authored content for the 49 unique Pad-Parishisht pads is populated
# in Step 3.8 in reviewed batches. Each entry is keyed by composition_id and
# supplies line-aligned content arrays plus composition commentary/theme.
AUTHORED_PP_UNIQUE: dict[str, dict[str, Any]] = {
    **_PP_BATCH_1.AUTHORED_PP_UNIQUE,
    **_PP_BATCH_2.AUTHORED_PP_UNIQUE,
    **_PP_BATCH_3.AUTHORED_PP_UNIQUE,
    **_PP_BATCH_4.AUTHORED_PP_UNIQUE,
    **_PP_BATCH_5.AUTHORED_PP_UNIQUE,
}
PP_UNIQUE_WORK_METADATA: dict[str, Any] = dict(
    _PP_BATCH_5.PP_UNIQUE_WORK_METADATA
)

EXPECTED_SUMMARY = {
    "works": EXPECTED_WORK_COUNT,
    "compositions": EXPECTED_COMPOSITION_COUNT,
    "main_lines": EXPECTED_MAIN_LINE_COUNT,
    "gv_raag_works": EXPECTED_GV_WORK_COUNT,
    "parishisht_unique_works": EXPECTED_PP_WORK_COUNT,
    "gv_compositions": EXPECTED_GV_COMPOSITION_COUNT,
    "parishisht_unique_compositions": EXPECTED_PP_COMPOSITION_COUNT,
    "gv_main_lines": EXPECTED_GV_MAIN_LINE_COUNT,
    "parishisht_unique_main_lines": EXPECTED_PP_MAIN_LINE_COUNT,
    "migrated_legacy_works": EXPECTED_MIGRATED_WORK_COUNT,
    "authored_new_works": EXPECTED_AUTHORED_PP_WORK_COUNT,
    "pending_authored_works": EXPECTED_PENDING_PP_WORK_COUNT,
    "authored_pp_compositions": EXPECTED_AUTHORED_PP_COMPOSITION_COUNT,
    "pending_pp_compositions": EXPECTED_PENDING_PP_COMPOSITION_COUNT,
    "content_complete_compositions": (
        EXPECTED_GV_COMPOSITION_COUNT + EXPECTED_AUTHORED_PP_COMPOSITION_COUNT
    ),
    "pending_content_compositions": EXPECTED_PENDING_PP_COMPOSITION_COUNT,
    "editorial_frontmatter_entries": EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES,
    "notes": EXPECTED_NOTE_COUNT,
    "variants": EXPECTED_VARIANT_COUNT,
    "hindi_gloss_lines": (
        EXPECTED_GV_MAIN_LINE_COUNT + EXPECTED_AUTHORED_PP_LINE_COUNT
    ),
    "english_gloss_lines": (
        EXPECTED_GV_MAIN_LINE_COUNT + EXPECTED_AUTHORED_PP_LINE_COUNT
    ),
    "hindi_line_translation_lines": (
        EXPECTED_GV_MAIN_LINE_COUNT + EXPECTED_AUTHORED_PP_LINE_COUNT
    ),
    "english_line_translation_lines": (
        EXPECTED_GV_MAIN_LINE_COUNT + EXPECTED_AUTHORED_PP_LINE_COUNT
    ),
}


class CuratedPadError(RuntimeError):
    """Raised when curated pad inputs or artifacts violate the contract."""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise CuratedPadError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedPadError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedPadError(message)


def _mapping(value: Any, *, where: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise CuratedPadError(f"{where}: expected an object")
    return value


def _string(value: Any, *, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CuratedPadError(f"{where}: expected a non-empty string")
    return value


def _positive_int(value: Any, *, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise CuratedPadError(f"{where}: expected a positive integer")
    return value


def _ordered_raag_targets() -> tuple[dict[str, Any], ...]:
    return tuple(
        {**target, "order": order}
        for order, target in enumerate(S.GV_PAD_RAAG_TARGETS, start=1)
    )


def _nonnegative_int(value: Any, *, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise CuratedPadError(f"{where}: expected a non-negative integer")
    return value


def _serial_pad_numbers(target: Mapping[str, Any]) -> list[int]:
    value = target.get("serial_range")
    if not isinstance(value, str):
        raise CuratedPadError(f"raag target {target.get('key')}: bad range")
    parts = value.split("–")
    try:
        if len(parts) == 1:
            numbers = [int(parts[0])]
        elif len(parts) == 2:
            numbers = list(range(int(parts[0]), int(parts[1]) + 1))
        else:
            raise ValueError
    except ValueError as exc:
        raise CuratedPadError(
            f"raag target {target.get('key')}: bad serial range {value!r}"
        ) from exc
    if len(numbers) != target.get("main_count"):
        raise CuratedPadError(
            f"raag target {target.get('key')}: serial range/count mismatch"
        )
    return numbers


def _load_and_verify_sources() -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
]:
    legacy, _reconciliation, raws, migration_snapshot = (
        M.load_and_verify_inputs()
    )
    migration_map = _load_json(MIGRATION_MAP_PATH)
    if not isinstance(migration_map, dict):
        raise CuratedPadError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedPadError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_gv_pads = raws["gv_pad"]
    raw_pp = raws["pad_parishisht"]
    gv_sha = _sha256_file(RAW_GV_PADS_PATH)
    if gv_sha != RAW_GV_PADS_SHA256:
        raise CuratedPadError(
            "Raw GV pads hash mismatch: "
            f"expected {RAW_GV_PADS_SHA256}, got {gv_sha}"
        )
    pp_sha = _sha256_file(RAW_PP_PATH)
    if pp_sha != RAW_PP_SHA256:
        raise CuratedPadError(
            f"Raw PP hash mismatch: expected {RAW_PP_SHA256}, got {pp_sha}"
        )
    if raw_gv_pads.get("count") != EXPECTED_GV_COMPOSITION_COUNT:
        raise CuratedPadError("Raw GV pad count field mismatch")
    if raw_pp.get("count") != S.TARGET_PAD_PARISHISHT_COUNT:
        raise CuratedPadError("Raw PP count field mismatch")
    snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": migration_snapshot["legacy"]["sha256"],
            "works": EXPECTED_MIGRATED_WORK_COUNT,
            "lines": EXPECTED_MIGRATED_LEGACY_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": actual_migration_sha,
        },
        "raw": [
            {
                "collection": "gv_pad",
                "path": "data/kabir/canonical/raw/granthavali_pads.json",
                "sha256": gv_sha,
            },
            {
                "collection": "pad_parishisht",
                "path": "data/kabir/canonical/raw/pad_parishisht.json",
                "sha256": pp_sha,
            },
        ],
    }
    return legacy, migration_map, raw_gv_pads, raw_pp, snapshot


def _raw_gv_records(raw_gv_pads: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    records = raw_gv_pads.get("records")
    if not isinstance(records, list):
        raise CuratedPadError("Raw GV pads records must be a list")
    if len(records) != EXPECTED_GV_COMPOSITION_COUNT:
        raise CuratedPadError("Raw GV pads record count mismatch")
    if raw_gv_pads.get("raag_count") != EXPECTED_GV_WORK_COUNT:
        raise CuratedPadError("Raw GV pads raag_count mismatch")
    if raw_gv_pads.get("main_count") != EXPECTED_GV_COMPOSITION_COUNT:
        raise CuratedPadError("Raw GV pads main_count mismatch")
    if raw_gv_pads.get("main_line_count") != EXPECTED_GV_MAIN_LINE_COUNT:
        raise CuratedPadError("Raw GV pads main_line_count mismatch")
    raag_order = raw_gv_pads.get("raag_order")
    if not isinstance(raag_order, list) or len(raag_order) != EXPECTED_GV_WORK_COUNT:
        raise CuratedPadError("Raw GV pads raag_order mismatch")
    raag_targets = _ordered_raag_targets()
    for expected_order, (raw_raag, target) in enumerate(
        zip(raag_order, raag_targets), start=1
    ):
        if not isinstance(raw_raag, Mapping):
            raise CuratedPadError("Raw GV raag_order entry must be an object")
        expected_fields = {
            "order": expected_order,
            "key": target["key"],
            "title_hi": target["title_hi"],
            "main_count": target["main_count"],
            "serial_range": target["serial_range"],
        }
        for field, expected in expected_fields.items():
            if raw_raag.get(field) != expected:
                raise CuratedPadError(
                    f"Raw GV raag_order {field} mismatch for {target['key']}"
                )
        _serial_pad_numbers(target)

    seen_ids: set[str] = set()
    by_raag: dict[str, list[Mapping[str, Any]]] = {
        target["key"]: [] for target in raag_targets
    }
    for expected_order, record in enumerate(records, start=1):
        record = _mapping(record, where=f"GV raw record {expected_order}")
        cid = _string(
            record.get("composition_id"), where=f"GV raw record {expected_order}"
        )
        if cid in seen_ids:
            raise CuratedPadError(f"Duplicate raw GV composition id {cid}")
        seen_ids.add(cid)
        order = _positive_int(record.get("order"), where=f"{cid}.order")
        if order != expected_order:
            raise CuratedPadError(f"{cid}: raw order must be {expected_order}")
        raag_key = record.get("raag_key")
        if raag_key not in by_raag:
            raise CuratedPadError(f"{cid}: invalid raag_key {raag_key!r}")
        target = next(
            item for item in raag_targets if item["key"] == raag_key
        )
        raag_index = _positive_int(record.get("raag_index"), where=f"{cid}.raag_index")
        if raag_index != target["order"]:
            raise CuratedPadError(f"{cid}: raag_index mismatch")
        if record.get("raag_title") != target["title_hi"]:
            raise CuratedPadError(f"{cid}: raag_title mismatch")
        pad_number = _positive_int(record.get("pad_number"), where=f"{cid}.pad_number")
        if pad_number not in _serial_pad_numbers(target):
            raise CuratedPadError(f"{cid}: pad_number out of raag range")
        if cid != f"gv_pad_{raag_key}_{pad_number}":
            raise CuratedPadError(f"{cid}: composition id/raag/pad mismatch")
        _string(record.get("title"), where=f"{cid}.title")
        _string(record.get("source_ref"), where=f"{cid}.source_ref")
        lines = record.get("lines")
        if (
            not isinstance(lines, list)
            or not lines
            or any(not isinstance(line, str) or not line.strip() for line in lines)
        ):
            raise CuratedPadError(f"{cid}: invalid raw lines")
        end_marker = _mapping(record.get("end_marker"), where=f"{cid}.end_marker")
        if not isinstance(end_marker.get("raw"), str) or not isinstance(
            end_marker.get("numbers"), list
        ):
            raise CuratedPadError(f"{cid}: invalid end_marker")
        try:
            S.validate_sources(record.get("sources"), where=f"{cid}.sources")
            S.validate_notes(record.get("notes"), where=f"{cid}.notes")
            S.validate_variants(record.get("variants"), where=f"{cid}.variants")
        except S.SchemaError as exc:
            raise CuratedPadError(str(exc)) from exc
        by_raag[raag_key].append(record)

    for target in raag_targets:
        group = by_raag[target["key"]]
        expected_numbers = _serial_pad_numbers(target)
        if len(group) != target["main_count"]:
            raise CuratedPadError(f"Raw GV raag {target['key']} count mismatch")
        if [item["pad_number"] for item in group] != expected_numbers:
            raise CuratedPadError(f"Raw GV raag {target['key']} pad order mismatch")

    frontmatter = raw_gv_pads.get("frontmatter")
    if not isinstance(frontmatter, list) or len(frontmatter) != 1:
        raise CuratedPadError("Raw GV frontmatter must contain one entry")
    entry = _mapping(frontmatter[0], where="GV frontmatter")
    if set(entry) != {"raag_key", "kind", "text", "source_ref"}:
        raise CuratedPadError("GV frontmatter keys mismatch")
    if entry.get("raag_key") != "gaudi" or entry.get("kind") != "editorial":
        raise CuratedPadError("GV frontmatter identity mismatch")
    _string(entry.get("text"), where="GV frontmatter text")
    _string(entry.get("source_ref"), where="GV frontmatter source_ref")
    if len(entry["text"].split("\n")) != 3:
        raise CuratedPadError("GV frontmatter text must contain 3 lines")

    appendices = raw_gv_pads.get("excluded_appendices")
    if not isinstance(appendices, list) or len(appendices) != 1:
        raise CuratedPadError("Raw GV excluded appendices must contain one entry")
    appendix = _mapping(appendices[0], where="GV excluded appendix")
    if appendix.get("raag_key") != "suho":
        raise CuratedPadError("GV excluded appendix raag mismatch")
    if appendix.get("after_composition_id") != "gv_pad_suho_1":
        raise CuratedPadError("GV excluded appendix composition mismatch")
    appendix_lines = appendix.get("lines")
    if (
        not isinstance(appendix_lines, list)
        or len(appendix_lines) != EXPECTED_SUHO_APPENDIX_LINE_COUNT
        or any(not isinstance(line, str) or not line.strip() for line in appendix_lines)
    ):
        raise CuratedPadError("GV excluded appendix lines mismatch")
    if appendix.get("line_count") != EXPECTED_SUHO_APPENDIX_LINE_COUNT:
        raise CuratedPadError("GV excluded appendix line_count mismatch")
    cross_check = _mapping(
        raw_gv_pads.get("suho_cross_check"), where="GV suho_cross_check"
    )
    suho = by_raag["suho"][0]
    if len(suho["lines"]) != EXPECTED_SUHO_LINE_COUNT:
        raise CuratedPadError("Raw Suho pad must contain 23 main lines")
    if (
        cross_check.get("composition_id") != "gv_pad_suho_1"
        or cross_check.get("line_count") != EXPECTED_SUHO_LINE_COUNT
        or cross_check.get("matches_page_prefix") is not True
    ):
        raise CuratedPadError("GV Suho cross-check metadata mismatch")
    if sum(1 for r in records for _ in r.get("notes", [])) != EXPECTED_GV_NOTE_COUNT:
        raise CuratedPadError("Raw GV note count mismatch")
    if sum(1 for r in records for _ in r.get("variants", [])) != EXPECTED_VARIANT_COUNT:
        raise CuratedPadError("Raw GV variant count mismatch")
    return records


def _raw_pp_records(raw_pp: Mapping[str, Any]) -> dict[int, Mapping[str, Any]]:
    records = raw_pp.get("records")
    if not isinstance(records, list):
        raise CuratedPadError("Raw PP records must be a list")
    if len(records) != S.TARGET_PAD_PARISHISHT_COUNT:
        raise CuratedPadError("Raw PP record count mismatch")
    if raw_pp.get("main_count") != S.TARGET_PAD_PARISHISHT_COUNT:
        raise CuratedPadError("Raw PP main_count mismatch")
    if raw_pp.get("main_line_count") != S.TARGET_PAD_PARISHISHT_LINE_COUNT:
        raise CuratedPadError("Raw PP main_line_count mismatch")
    if raw_pp.get("note_count") != S.TARGET_PAD_PARISHISHT_NOTE_COUNT:
        raise CuratedPadError("Raw PP note_count mismatch")
    by_number: dict[int, Mapping[str, Any]] = {}
    for record in records:
        record = _mapping(record, where="PP raw record")
        pad_number = _positive_int(
            record.get("pad_number"), where="PP raw record pad_number"
        )
        if pad_number in by_number:
            raise CuratedPadError(f"Duplicate raw PP pad {pad_number}")
        cid = f"pad_parishisht_{pad_number}"
        if record.get("composition_id") != cid:
            raise CuratedPadError(f"PP pad {pad_number}: composition id mismatch")
        if record.get("order") != pad_number:
            raise CuratedPadError(f"PP pad {pad_number}: raw order mismatch")
        if record.get("title") != f"पद परिशिष्ट {pad_number}":
            raise CuratedPadError(f"PP pad {pad_number}: title mismatch")
        if record.get("source_ref") != f"Pad-Parishisht-Bhakt-Kabir-Ji.html#{pad_number}":
            raise CuratedPadError(f"PP pad {pad_number}: source_ref mismatch")
        lines = record.get("lines")
        if (
            not isinstance(lines, list)
            or not lines
            or any(not isinstance(line, str) or not line.strip() for line in lines)
        ):
            raise CuratedPadError(f"{cid}: invalid raw lines")
        end_marker = _mapping(record.get("end_marker"), where=f"{cid}.end_marker")
        if not isinstance(end_marker.get("raw"), str) or not isinstance(
            end_marker.get("numbers"), list
        ):
            raise CuratedPadError(f"{cid}: invalid end_marker")
        try:
            S.validate_sources(record.get("sources"), where=f"{cid}.sources")
            S.validate_notes(record.get("notes"), where=f"{cid}.notes")
            S.validate_variants(record.get("variants"), where=f"{cid}.variants")
        except S.SchemaError as exc:
            raise CuratedPadError(str(exc)) from exc
        by_number[pad_number] = record
    if sorted(by_number) != list(range(1, S.TARGET_PAD_PARISHISHT_COUNT + 1)):
        raise CuratedPadError("Raw PP records must cover pads 1..221")
    if sum(len(r.get("notes", [])) for r in records) != 1:
        raise CuratedPadError("Raw PP must contain exactly one note")
    if sum(len(r.get("variants", [])) for r in records) != 0:
        raise CuratedPadError("Raw PP must contain zero variants")
    frontmatter = raw_pp.get("frontmatter")
    if not isinstance(frontmatter, list) or len(frontmatter) != 1:
        raise CuratedPadError("Raw PP frontmatter must contain one entry")
    entry = _mapping(frontmatter[0], where="PP frontmatter")
    if set(entry) != {"kind", "text", "source_ref"}:
        raise CuratedPadError("PP frontmatter keys mismatch")
    if entry.get("kind") != "editorial":
        raise CuratedPadError("PP frontmatter kind mismatch")
    _string(entry.get("text"), where="PP frontmatter text")
    _string(entry.get("source_ref"), where="PP frontmatter source_ref")
    if len(entry["text"].split("\n")) != 4:
        raise CuratedPadError("PP frontmatter text must contain 4 lines")
    return by_number


def _validate_quality_line(
    *, where: str, field: str, text: str, lang: str
) -> None:
    if not isinstance(text, str) or not text.strip():
        raise CuratedPadError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN if lang == "en" else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedPadError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedPadError(f"{where}: English {field} contains Devanagari")
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedPadError(f"{where}: English {field} contains no Latin")
    if field in ("hindi_gloss", "english_gloss") and AUDIT.has_circular_definition(
        text, lang, placeholder
    ):
        raise CuratedPadError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _aggregate_sources(
    compositions: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    sources: list[dict[str, Any]] = []
    seen: set[str] = set()
    for composition in compositions:
        for source in composition.get("sources", []):
            key = json.dumps(
                source, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            )
            if key in seen:
                continue
            seen.add(key)
            sources.append(copy.deepcopy(source))
    return sources


def _parse_target(target: str, *, kind: str, where: str) -> list[str]:
    parts = target.split(":")
    if not parts or parts[0] != kind:
        raise CuratedPadError(f"{where}: target prefix mismatch {target!r}")
    return parts


def _validate_gv_target(
    target: str,
    kind: str,
    *,
    records_by_cid: Mapping[str, Mapping[str, Any]],
    raw_gv_pads: Mapping[str, Any],
    where: str,
) -> None:
    parts = _parse_target(target, kind=kind, where=where)
    if kind == "main":
        if len(parts) != 3 or not parts[2].isdigit():
            raise CuratedPadError(f"{where}: malformed main target {target!r}")
        record = records_by_cid.get(parts[1])
        if record is None or int(parts[2]) >= len(record["lines"]):
            raise CuratedPadError(f"{where}: main target out of range {target!r}")
        return
    if kind in ("note", "variant", "variant_note"):
        if len(parts) != 4 or not parts[2].isdigit() or not parts[3].isdigit():
            raise CuratedPadError(f"{where}: malformed {kind} target {target!r}")
        record = records_by_cid.get(parts[1])
        if record is None:
            raise CuratedPadError(f"{where}: unknown composition in {target!r}")
        index, line_index = int(parts[2]), int(parts[3])
        if kind == "note":
            items = record.get("notes", [])
            if index >= len(items):
                raise CuratedPadError(f"{where}: note index out of range")
            lines = str(items[index].get("text", "")).split("\n")
        elif kind == "variant":
            items = record.get("variants", [])
            if index >= len(items):
                raise CuratedPadError(f"{where}: variant index out of range")
            lines = str(items[index].get("text", "")).split("\n")
        else:
            items = record.get("variants", [])
            if index >= len(items) or "note" not in items[index]:
                raise CuratedPadError(f"{where}: variant_note index out of range")
            lines = str(items[index].get("note", "")).split("\n")
        if line_index >= len(lines):
            raise CuratedPadError(f"{where}: {kind} line out of range")
        return
    if kind == "editorial_frontmatter":
        if len(parts) != 4 or parts[1] != "gv_pad":
            raise CuratedPadError(f"{where}: malformed frontmatter target {target!r}")
        if not parts[2].isdigit() or not parts[3].isdigit():
            raise CuratedPadError(f"{where}: malformed frontmatter target {target!r}")
        fm_index, line_index = int(parts[2]), int(parts[3])
        frontmatter = raw_gv_pads.get("frontmatter", [])
        if fm_index >= len(frontmatter):
            raise CuratedPadError(f"{where}: frontmatter index out of range")
        lines = str(frontmatter[fm_index].get("text", "")).split("\n")
        if line_index >= len(lines):
            raise CuratedPadError(f"{where}: frontmatter line out of range")
        return
    if kind == "excluded_appendix":
        if len(parts) != 4 or not parts[2].isdigit() or not parts[3].isdigit():
            raise CuratedPadError(f"{where}: malformed appendix target {target!r}")
        cid, appendix_index, line_index = parts[1], int(parts[2]), int(parts[3])
        appendices = [
            appendix
            for appendix in raw_gv_pads.get("excluded_appendices", [])
            if appendix.get("after_composition_id") == cid
        ]
        if appendix_index >= len(appendices):
            raise CuratedPadError(f"{where}: appendix index out of range")
        lines = appendices[appendix_index].get("lines", [])
        if line_index >= len(lines):
            raise CuratedPadError(f"{where}: appendix line out of range")
        return
    raise CuratedPadError(f"{where}: unsupported target kind {kind!r}")


def _migration_target_rows(
    migration_work: Mapping[str, Any],
    *,
    uid: str,
    legacy_work: Mapping[str, Any],
    records: Sequence[Mapping[str, Any]],
    raw_gv_pads: Mapping[str, Any],
) -> dict[str, Mapping[str, Any]]:
    if migration_work.get("legacy_uid") != uid:
        raise CuratedPadError(f"{uid}: migration map legacy uid mismatch")
    if migration_work.get("canonical_work_uid") != uid:
        raise CuratedPadError(f"{uid}: migration map canonical uid mismatch")
    if migration_work.get("genre") != CURATED_GENRE:
        raise CuratedPadError(f"{uid}: migration map genre mismatch")
    if migration_work.get("work_mapping_status") != "mapped_retained":
        raise CuratedPadError(f"{uid}: migration work is not mapped_retained")
    if migration_work.get("work_metadata_status") != "retained_to_canonical_work":
        raise CuratedPadError(f"{uid}: migration metadata is not retained")
    mapped_lines = migration_work.get("lines")
    legacy_lines = legacy_work.get("lines")
    if not isinstance(mapped_lines, list) or not isinstance(legacy_lines, list):
        raise CuratedPadError(f"{uid}: migration/legacy lines must be lists")
    if len(mapped_lines) != len(legacy_lines):
        raise CuratedPadError(f"{uid}: migration legacy line count mismatch")
    records_by_cid = {record["composition_id"]: record for record in records}
    target_rows: dict[str, Mapping[str, Any]] = {}
    for expected_index, entry in enumerate(mapped_lines):
        where = f"{uid} line {expected_index}"
        entry = _mapping(entry, where=where)
        if entry.get("index") != expected_index:
            raise CuratedPadError(f"{where}: migration line index mismatch")
        disposition = entry.get("disposition")
        content = entry.get("content")
        use = entry.get("content_use")
        targets = entry.get("targets")
        kinds = entry.get("target_kinds")
        if (
            not isinstance(targets, list)
            or not isinstance(kinds, list)
            or len(targets) != len(kinds)
        ):
            raise CuratedPadError(f"{where}: malformed target lists")
        if disposition == "structural_marker":
            if content != "blank" or use != "structural_blank" or targets:
                raise CuratedPadError(f"{where}: malformed structural marker")
            continue
        if disposition == "mapped_excluded_appendix":
            if content != "present" or use != "excluded_appendix":
                raise CuratedPadError(f"{where}: malformed appendix mapping")
            if len(targets) != 1 or kinds[0] != "excluded_appendix":
                raise CuratedPadError(f"{where}: malformed appendix target")
        elif disposition == "mapped_retained":
            if len(targets) != 1 or len(kinds) != 1:
                raise CuratedPadError(f"{where}: expected one retained target")
            kind = kinds[0]
            if kind not in (
                "main",
                "note",
                "variant",
                "variant_note",
                "editorial_frontmatter",
            ):
                raise CuratedPadError(f"{where}: unexpected target kind {kind!r}")
            if content == "present":
                if use != "retained_active":
                    raise CuratedPadError(f"{where}: malformed retained use")
            elif content == "blank":
                if use != "blank_mapped_target" or kind == "main":
                    raise CuratedPadError(f"{where}: malformed blank mapping")
            else:
                raise CuratedPadError(f"{where}: invalid migration content state")
        else:
            raise CuratedPadError(
                f"{where}: unexpected disposition {disposition!r}"
            )
        target = targets[0]
        if not isinstance(target, str):
            raise CuratedPadError(f"{where}: migration target must be a string")
        _validate_gv_target(
            target,
            kinds[0],
            records_by_cid=records_by_cid,
            raw_gv_pads=raw_gv_pads,
            where=where,
        )
        if target in target_rows:
            raise CuratedPadError(f"{where}: duplicate target {target}")
        target_rows[target] = entry

    expected_notes: set[str] = set()
    expected_variants: set[str] = set()
    expected_variant_notes: set[str] = set()
    expected_main: set[str] = set()
    for record in records:
        cid = record["composition_id"]
        for line_index in range(len(record["lines"])):
            expected_main.add(f"main:{cid}:{line_index}")
        for note_index, note in enumerate(record.get("notes", [])):
            for line_index in range(len(str(note["text"]).split("\n"))):
                expected_notes.add(f"note:{cid}:{note_index}:{line_index}")
        for variant_index, variant in enumerate(record.get("variants", [])):
            for line_index in range(len(str(variant["text"]).split("\n"))):
                expected_variants.add(
                    f"variant:{cid}:{variant_index}:{line_index}"
                )
            if "note" in variant:
                for line_index in range(len(str(variant["note"]).split("\n"))):
                    expected_variant_notes.add(
                        f"variant_note:{cid}:{variant_index}:{line_index}"
                    )
    for target in expected_main:
        row = target_rows.get(target)
        if (
            row is None
            or row.get("disposition") != "mapped_retained"
            or row.get("content") != "present"
            or row.get("content_use") != "retained_active"
            or row.get("target_kinds") != ["main"]
        ):
            raise CuratedPadError(f"{uid}: missing active main mapping {target}")
    for expected_set, label in (
        (expected_notes, "note"),
        (expected_variants, "variant"),
        (expected_variant_notes, "variant_note"),
    ):
        missing = expected_set - set(target_rows)
        if missing:
            raise CuratedPadError(
                f"{uid}: missing {label} mappings {sorted(missing)[:3]}"
            )
        for target in expected_set:
            row = target_rows[target]
            if row.get("disposition") != "mapped_retained":
                raise CuratedPadError(f"{uid}: invalid {label} mapping {target}")
            if label == "variant_note" and row.get("content") != "blank":
                raise CuratedPadError(f"{uid}: variant_note must be blank")
    expected_appendices: set[str] = set()
    for appendix_index, appendix in enumerate(raw_gv_pads.get("excluded_appendices", [])):
        cid = appendix.get("after_composition_id")
        if cid not in records_by_cid:
            continue
        for line_index in range(len(appendix.get("lines", []))):
            expected_appendices.add(
                f"excluded_appendix:{cid}:{appendix_index}:{line_index}"
            )
    for target in expected_appendices:
        row = target_rows.get(target)
        if (
            row is None
            or row.get("disposition") != "mapped_excluded_appendix"
            or row.get("content") != "present"
            or row.get("content_use") != "excluded_appendix"
        ):
            raise CuratedPadError(f"{uid}: missing appendix mapping {target}")
    expected_frontmatter: set[str] = set()
    for fm_index, entry in enumerate(raw_gv_pads.get("frontmatter", [])):
        if entry.get("raag_key") not in {
            record["raag_key"] for record in records
        }:
            continue
        for line_index in range(len(str(entry.get("text", "")).split("\n"))):
            expected_frontmatter.add(
                f"editorial_frontmatter:gv_pad:{fm_index}:{line_index}"
            )
    unknown_frontmatter = {
        target
        for target in target_rows
        if target.startswith("editorial_frontmatter:")
        and target not in expected_frontmatter
    }
    if unknown_frontmatter:
        raise CuratedPadError(
            f"{uid}: unexpected frontmatter mappings {sorted(unknown_frontmatter)}"
        )
    allowed_targets = (
        expected_main
        | expected_notes
        | expected_variants
        | expected_variant_notes
        | expected_appendices
        | expected_frontmatter
    )
    unexpected_targets = set(target_rows) - allowed_targets
    if unexpected_targets:
        raise CuratedPadError(
            f"{uid}: unexpected migration targets {sorted(unexpected_targets)}"
        )
    return target_rows


def _legacy_line_arrays(
    legacy_work: Mapping[str, Any], *, uid: str
) -> dict[str, list[str]]:
    lines = legacy_work.get("lines")
    if not isinstance(lines, list) or not lines:
        raise CuratedPadError(f"{uid}: legacy lines must be a non-empty list")
    arrays: dict[str, list[str]] = {}
    for field in LINE_CONTENT_FIELDS:
        values = legacy_work.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedPadError(f"{uid}: invalid legacy {field} length")
        arrays[field] = values
    return arrays


def _legacy_main_content(
    legacy_work: Mapping[str, Any],
    target_rows: Mapping[str, Mapping[str, Any]],
    raw_record: Mapping[str, Any],
    *,
    uid: str,
) -> dict[str, list[str]]:
    cid = raw_record["composition_id"]
    legacy_lines = legacy_work.get("lines")
    legacy_arrays = _legacy_line_arrays(legacy_work, uid=uid)
    result: dict[str, list[str]] = {field: [] for field in LINE_CONTENT_FIELDS}
    for line_index in range(len(raw_record["lines"])):
        target = f"main:{cid}:{line_index}"
        entry = target_rows.get(target)
        if (
            entry is None
            or entry.get("disposition") != "mapped_retained"
            or entry.get("content") != "present"
            or entry.get("content_use") != "retained_active"
            or entry.get("target_kinds") != ["main"]
        ):
            raise CuratedPadError(f"{cid}: invalid main mapping line {line_index}")
        legacy_index = entry.get("index")
        if (
            not isinstance(legacy_index, int)
            or isinstance(legacy_index, bool)
            or not 0 <= legacy_index < len(legacy_lines)
        ):
            raise CuratedPadError(f"{cid}: legacy index out of range")
        if not isinstance(legacy_lines[legacy_index], str) or not legacy_lines[
            legacy_index
        ].strip():
            raise CuratedPadError(f"{cid}: mapped legacy line is blank")
        for field in LINE_CONTENT_FIELDS:
            value = legacy_arrays[field][legacy_index]
            _validate_quality_line(
                where=f"{cid} line {line_index}",
                field=field,
                text=value,
                lang="hi" if field.startswith("hindi") else "en",
            )
            result[field].append(value)
    return result


def _build_gv_frontmatter_entries(
    raw_gv_pads: Mapping[str, Any],
    *,
    raag_key: str,
    target_rows: Mapping[str, Mapping[str, Any]],
    legacy_work: Mapping[str, Any],
    uid: str,
) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    legacy_lines = legacy_work.get("lines")
    legacy_arrays = _legacy_line_arrays(legacy_work, uid=uid)
    used_targets: set[str] = set()
    for fm_index, raw_entry in enumerate(raw_gv_pads.get("frontmatter", [])):
        if raw_entry.get("raag_key") != raag_key:
            continue
        raw_lines = raw_entry["text"].split("\n")
        prefix = f"editorial_frontmatter:gv_pad:{fm_index}:"
        line_glosses: list[dict[str, Any]] = []
        for line_index, line_text in enumerate(raw_lines):
            target = f"{prefix}{line_index}"
            row = target_rows.get(target)
            if row is None:
                continue
            used_targets.add(target)
            if (
                row.get("disposition") != "mapped_retained"
                or row.get("content") != "present"
                or row.get("content_use") != "retained_active"
                or row.get("target_kinds") != ["editorial_frontmatter"]
            ):
                raise CuratedPadError(
                    f"{uid}: malformed frontmatter mapping {target}"
                )
            legacy_index = row.get("index")
            if (
                not isinstance(legacy_index, int)
                or isinstance(legacy_index, bool)
                or not 0 <= legacy_index < len(legacy_lines)
            ):
                raise CuratedPadError(
                    f"{uid}: invalid frontmatter legacy index for {target}"
                )
            if legacy_lines[legacy_index] != line_text:
                raise CuratedPadError(
                    f"{uid}: frontmatter line differs from legacy mapped line"
                )
            line_gloss = {
                "line_index": line_index,
                "text": line_text,
                "hindi_gloss": legacy_arrays["hindi_gloss"][legacy_index],
                "english_gloss": legacy_arrays["english_gloss"][legacy_index],
                "hindi_line_translation": legacy_arrays[
                    "hindi_line_translations"
                ][legacy_index],
                "english_line_translation": legacy_arrays[
                    "english_line_translations"
                ][legacy_index],
            }
            for field in (
                "hindi_gloss",
                "english_gloss",
                "hindi_line_translation",
                "english_line_translation",
            ):
                _validate_quality_line(
                    where=f"{uid} frontmatter line {line_index}",
                    field=field,
                    text=line_gloss[field],
                    lang="hi" if field.startswith("hindi") else "en",
                )
            line_glosses.append(line_gloss)
        entry: dict[str, Any] = {
            "frontmatter_index": fm_index,
            "raag_key": raag_key,
            "kind": raw_entry["kind"],
            "text": raw_entry["text"],
            "source_ref": raw_entry["source_ref"],
        }
        if line_glosses:
            entry["line_glosses"] = line_glosses
        entries.append(entry)
    mapped_frontmatter = {
        target
        for target in target_rows
        if target.startswith("editorial_frontmatter:")
    }
    if used_targets != mapped_frontmatter:
        raise CuratedPadError(
            f"{uid}: unmapped editorial frontmatter targets "
            f"{sorted(mapped_frontmatter - used_targets)}"
        )
    return entries


def _gv_work_metadata(
    legacy_work: Mapping[str, Any], *, uid: str, expected_id: int
) -> dict[str, Any]:
    if legacy_work.get("uid") != uid:
        raise CuratedPadError(f"{uid}: legacy uid mismatch")
    if legacy_work.get("genre") != CURATED_GENRE:
        raise CuratedPadError(f"{uid}: legacy genre mismatch")
    if legacy_work.get("id") != expected_id:
        raise CuratedPadError(f"{uid}: legacy id mismatch")
    for field, mirror in (
        ("hindi_translation", "translation_hindi"),
        ("english_translation", "translation_english"),
    ):
        value = legacy_work.get(field)
        if not isinstance(value, str) or not value.strip():
            raise CuratedPadError(f"{uid}: missing legacy {field}")
        if legacy_work.get(mirror) != value:
            raise CuratedPadError(f"{uid}: legacy {field} mirror mismatch")
    metadata: dict[str, Any] = {}
    for field in PRESERVED_LEGACY_METADATA_FIELDS:
        value = legacy_work.get(field)
        if field == "tags":
            if (
                not isinstance(value, list)
                or not value
                or any(not isinstance(tag, str) or not tag.strip() for tag in value)
            ):
                raise CuratedPadError(f"{uid}: invalid legacy tags")
            metadata[field] = list(value)
        elif not isinstance(value, str) or not value.strip():
            raise CuratedPadError(f"{uid}: invalid legacy {field}")
        else:
            metadata[field] = value
    return metadata


def _build_gv_composition(
    raw_record: Mapping[str, Any],
    line_content: Mapping[str, Sequence[str]],
) -> dict[str, Any]:
    composition: dict[str, Any] = {
        "composition_id": raw_record["composition_id"],
        "order": raw_record["order"],
        "title": raw_record["title"],
        "raag_key": raw_record["raag_key"],
        "pad_number": raw_record["pad_number"],
        "source_ref": raw_record["source_ref"],
        "sources": copy.deepcopy(raw_record["sources"]),
        "lines": list(raw_record["lines"]),
    }
    for field in LINE_CONTENT_FIELDS:
        composition[field] = list(line_content[field])
    if raw_record.get("notes"):
        composition["notes"] = copy.deepcopy(raw_record["notes"])
    if raw_record.get("variants"):
        composition["variants"] = copy.deepcopy(raw_record["variants"])
    return composition


def _build_gv_work(
    raag_target: Mapping[str, Any],
    *,
    group: Sequence[Mapping[str, Any]],
    legacy_work: Mapping[str, Any],
    migration_work: Mapping[str, Any],
    raw_gv_pads: Mapping[str, Any],
    expected_uid: str,
) -> dict[str, Any]:
    raag_key = raag_target["key"]
    uid = expected_uid
    if len(group) != raag_target["main_count"]:
        raise CuratedPadError(f"{uid}: raag {raag_key} composition count mismatch")
    if list(group) != sorted(group, key=lambda item: item["order"]):
        raise CuratedPadError(f"{uid}: raw group is not in source order")
    if [r["pad_number"] for r in group] != _serial_pad_numbers(raag_target):
        raise CuratedPadError(f"{uid}: raw group pad order mismatch")
    expected_id = int(uid.rsplit("_", 1)[1])
    metadata = _gv_work_metadata(
        legacy_work, uid=uid, expected_id=expected_id
    )
    # Only records belonging to this raag are valid targets for this work.
    target_rows = _migration_target_rows(
        migration_work,
        uid=uid,
        legacy_work=legacy_work,
        records=group,
        raw_gv_pads=raw_gv_pads,
    )
    compositions: list[dict[str, Any]] = []
    for raw_record in group:
        line_content = _legacy_main_content(
            legacy_work, target_rows, raw_record, uid=uid
        )
        compositions.append(_build_gv_composition(raw_record, line_content))
    work: dict[str, Any] = {
        "uid": uid,
        "genre": CURATED_GENRE,
        "scope": "canonical_core",
        "canonical_order": raag_target["order"],
    }
    work.update(metadata)
    work["content_origin"] = "legacy_migrated"
    work["sources"] = _aggregate_sources(compositions)
    work["lines"] = [line for comp in compositions for line in comp["lines"]]
    work["compositions"] = compositions
    frontmatter = _build_gv_frontmatter_entries(
        raw_gv_pads,
        raag_key=raag_key,
        target_rows=target_rows,
        legacy_work=legacy_work,
        uid=uid,
    )
    if frontmatter:
        work["editorial_frontmatter"] = frontmatter
    return work


def _validate_authored_pp_entry(
    cid: str, entry: Mapping[str, Any], *, line_count: int
) -> Mapping[str, Any]:
    allowed = set(LINE_CONTENT_FIELDS) | {"commentary", "theme", "theme_en"}
    if set(entry) != allowed:
        raise CuratedPadError(
            f"{cid}: authored PP entry keys mismatch "
            f"{sorted(set(entry) ^ allowed)}"
        )
    for field in LINE_CONTENT_FIELDS:
        values = entry.get(field)
        if not isinstance(values, list) or len(values) != line_count:
            raise CuratedPadError(
                f"{cid}: authored {field} must have {line_count} entries"
            )
        for index, value in enumerate(values):
            _validate_quality_line(
                where=f"{cid} line {index}",
                field=field,
                text=value,
                lang="hi" if field.startswith("hindi") else "en",
            )
    for field in ("commentary", "theme", "theme_en"):
        value = entry.get(field)
        if not isinstance(value, str) or not value.strip():
            raise CuratedPadError(f"{cid}: authored {field} must be non-empty")
        if field in ("commentary", "theme") and AUDIT.GLOSS_PLACEHOLDER_HI.search(
            value
        ):
            raise CuratedPadError(f"{cid}: authored {field} contains placeholder")
    if AUDIT.DEVANAGARI_RE.search(entry["theme_en"]):
        raise CuratedPadError(f"{cid}: authored theme_en contains Devanagari")
    return entry


def _pp_frontmatter_entries(raw_pp: Mapping[str, Any]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for index, raw_entry in enumerate(raw_pp.get("frontmatter", [])):
        raw_entry = _mapping(raw_entry, where=f"PP frontmatter {index}")
        if set(raw_entry) != {"kind", "text", "source_ref"}:
            raise CuratedPadError("PP frontmatter keys mismatch")
        entries.append(
            {
                "frontmatter_index": index,
                "kind": raw_entry["kind"],
                "text": raw_entry["text"],
                "source_ref": raw_entry["source_ref"],
            }
        )
    return entries


def _build_pp_work(
    raw_pp_by_number: Mapping[int, Mapping[str, Any]],
    raw_pp: Mapping[str, Any],
) -> dict[str, Any]:
    compositions: list[dict[str, Any]] = []
    authored_ids: list[str] = []
    for pad_number in S.READER_UNIQUE_PP_PAD_NUMBERS:
        record = raw_pp_by_number.get(pad_number)
        if record is None:
            raise CuratedPadError(f"Missing raw PP pad {pad_number}")
        cid = record["composition_id"]
        lines = list(record["lines"])
        composition: dict[str, Any] = {
            "composition_id": cid,
            "order": record["order"],
            "title": record["title"],
            "pad_number": pad_number,
            "source_ref": record["source_ref"],
            "sources": copy.deepcopy(record["sources"]),
            "lines": lines,
        }
        authored = AUTHORED_PP_UNIQUE.get(cid)
        if authored is not None:
            authored = _validate_authored_pp_entry(
                cid, authored, line_count=len(lines)
            )
            for field in LINE_CONTENT_FIELDS:
                composition[field] = list(authored[field])
            for field in ("commentary", "theme", "theme_en"):
                composition[field] = authored[field]
            authored_ids.append(cid)
        if record.get("notes"):
            composition["notes"] = copy.deepcopy(record["notes"])
        if record.get("variants"):
            composition["variants"] = copy.deepcopy(record["variants"])
        compositions.append(composition)

    selected_ids = {comp["composition_id"] for comp in compositions}
    extras = sorted(set(AUTHORED_PP_UNIQUE) - selected_ids)
    if extras:
        raise CuratedPadError(f"Authored PP entries outside unique set: {extras}")
    if len(authored_ids) > EXPECTED_AUTHORED_PP_COMPOSITION_COUNT:
        raise CuratedPadError("Too many authored PP compositions for this step")
    fully_authored = len(authored_ids) == EXPECTED_PP_COMPOSITION_COUNT
    if not fully_authored and PP_UNIQUE_WORK_METADATA is not None:
        raise CuratedPadError(
            "PP unique work metadata provided before all pads are authored"
        )
    if fully_authored:
        metadata = PP_UNIQUE_WORK_METADATA
        if not isinstance(metadata, Mapping) or set(metadata) != {
            "theme",
            "theme_en",
            "commentary",
            "tags",
        }:
            raise CuratedPadError(
                "PP unique work metadata must be authored when all pads complete"
            )
        for field in ("theme", "theme_en", "commentary"):
            if not isinstance(metadata.get(field), str) or not metadata[field].strip():
                raise CuratedPadError(
                    f"PP unique work metadata {field} must be non-empty"
                )
        for field, lang in (
            ("theme", "hi"),
            ("theme_en", "en"),
            ("commentary", "hi"),
        ):
            _validate_quality_line(
                where="PP unique work metadata",
                field=field,
                text=metadata[field],
                lang=lang,
            )
        tags = metadata.get("tags")
        if (
            not isinstance(tags, list)
            or not tags
            or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
        ):
            raise CuratedPadError("PP unique work tags must be non-empty")

    work: dict[str, Any] = {
        "uid": S.READER_UNIQUE_PP_WORK_UID,
        "genre": CURATED_GENRE,
        "scope": "parishisht_unique",
        "canonical_order": S.READER_UNIQUE_PP_WORK_CANONICAL_ORDER,
        "title": S.READER_UNIQUE_PP_WORK_TITLE_HI,
        "first_line": compositions[0]["lines"][0],
    }
    if fully_authored and isinstance(PP_UNIQUE_WORK_METADATA, Mapping):
        for field in ("theme", "theme_en", "commentary"):
            work[field] = PP_UNIQUE_WORK_METADATA[field]
        work["tags"] = list(PP_UNIQUE_WORK_METADATA["tags"])
    work["content_origin"] = (
        "new_authored" if fully_authored else "pending_authoring"
    )
    work["sources"] = _aggregate_sources(compositions)
    work["lines"] = [line for comp in compositions for line in comp["lines"]]
    work["compositions"] = compositions
    frontmatter = _pp_frontmatter_entries(raw_pp)
    if frontmatter:
        work["editorial_frontmatter"] = frontmatter
    return work


def _build_works(
    legacy: Mapping[str, Any],
    migration_map: Mapping[str, Any],
    raw_gv_pads: Mapping[str, Any],
    raw_pp: Mapping[str, Any],
) -> list[dict[str, Any]]:
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if isinstance(record, Mapping)
        and record.get("genre") == CURATED_GENRE
    }
    expected_uids = set(S.LEGACY_GV_PAD_WORK_UIDS.values())
    if set(migration_works) != expected_uids:
        raise CuratedPadError("Migration map must contain exactly 17 pad works")
    raw_records = _raw_gv_records(raw_gv_pads)
    raw_pp_by_number = _raw_pp_records(raw_pp)
    works: list[dict[str, Any]] = []
    for raag_target in _ordered_raag_targets():
        key = raag_target["key"]
        uid = S.LEGACY_GV_PAD_WORK_UIDS[key]
        group = [
            record for record in raw_records if record.get("raag_key") == key
        ]
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedPadError(f"Missing legacy pad work {uid}")
        migration_work = migration_works.get(uid)
        if not isinstance(migration_work, Mapping):
            raise CuratedPadError(f"Missing migration pad work {uid}")
        works.append(
            _build_gv_work(
                raag_target,
                group=group,
                legacy_work=legacy_work,
                migration_work=migration_work,
                raw_gv_pads=raw_gv_pads,
                expected_uid=uid,
            )
        )
    works.append(_build_pp_work(raw_pp_by_number, raw_pp))
    works.sort(key=lambda item: item["canonical_order"])
    return works


def _build_summary(works: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    compositions = [
        composition
        for work in works
        for composition in work.get("compositions", [])
    ]
    gv_works = [work for work in works if work.get("scope") == "canonical_core"]
    pp_works = [
        work for work in works if work.get("scope") == "parishisht_unique"
    ]
    gv_compositions = [
        comp for work in gv_works for comp in work.get("compositions", [])
    ]
    pp_compositions = [
        comp for work in pp_works for comp in work.get("compositions", [])
    ]
    content_complete = [
        comp
        for comp in compositions
        if all(field in comp for field in LINE_CONTENT_FIELDS)
    ]
    authored_pp = [
        comp
        for comp in pp_compositions
        if all(field in comp for field in LINE_CONTENT_FIELDS)
    ]
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": sum(len(work["lines"]) for work in works),
        "gv_raag_works": len(gv_works),
        "parishisht_unique_works": len(pp_works),
        "gv_compositions": len(gv_compositions),
        "parishisht_unique_compositions": len(pp_compositions),
        "gv_main_lines": sum(len(work["lines"]) for work in gv_works),
        "parishisht_unique_main_lines": sum(
            len(work["lines"]) for work in pp_works
        ),
        "migrated_legacy_works": sum(
            1 for work in works if work.get("content_origin") == "legacy_migrated"
        ),
        "authored_new_works": sum(
            1 for work in works if work.get("content_origin") == "new_authored"
        ),
        "pending_authored_works": sum(
            1
            for work in works
            if work.get("content_origin") == "pending_authoring"
        ),
        "authored_pp_compositions": len(authored_pp),
        "pending_pp_compositions": len(pp_compositions) - len(authored_pp),
        "content_complete_compositions": len(content_complete),
        "pending_content_compositions": len(compositions)
        - len(content_complete),
        "editorial_frontmatter_entries": sum(
            len(work.get("editorial_frontmatter", [])) for work in works
        ),
        "notes": sum(
            len(composition.get("notes", [])) for composition in compositions
        )
        + sum(len(work.get("notes", [])) for work in works),
        "variants": sum(
            len(composition.get("variants", [])) for composition in compositions
        )
        + sum(len(work.get("variants", [])) for work in works),
        "hindi_gloss_lines": sum(
            len(composition.get("hindi_gloss", [])) for composition in compositions
        ),
        "english_gloss_lines": sum(
            len(composition.get("english_gloss", [])) for composition in compositions
        ),
        "hindi_line_translation_lines": sum(
            len(composition.get("hindi_line_translations", []))
            for composition in compositions
        ),
        "english_line_translation_lines": sum(
            len(composition.get("english_line_translations", []))
            for composition in compositions
        ),
    }


def _validate_frontmatter_entry(entry: Any, *, uid: str, scope: str) -> None:
    entry = _mapping(entry, where=f"{uid} frontmatter")
    keys = set(entry)
    if scope == "canonical_core":
        base = GV_FRONTMATTER_ENTRY_KEYS - {"line_glosses"}
        missing = base - keys
        if missing:
            raise CuratedPadError(
                f"{uid}: frontmatter missing keys {sorted(missing)}"
            )
        if keys - (base | {"line_glosses"}):
            raise CuratedPadError(f"{uid}: unexpected frontmatter keys")
        glosses = entry.get("line_glosses")
        if glosses is not None:
            if not isinstance(glosses, list) or not glosses:
                raise CuratedPadError(f"{uid}: invalid frontmatter line_glosses")
            for gloss in glosses:
                gloss = _mapping(gloss, where=f"{uid} frontmatter gloss")
                if set(gloss) != FRONTMATTER_LINE_GLOSS_KEYS:
                    raise CuratedPadError(
                        f"{uid}: frontmatter line gloss keys mismatch"
                    )
                _nonnegative_int(
                    gloss.get("line_index"), where=f"{uid} frontmatter line_index"
                )
                _string(gloss.get("text"), where=f"{uid} frontmatter text")
                for field in (
                    "hindi_gloss",
                    "english_gloss",
                    "hindi_line_translation",
                    "english_line_translation",
                ):
                    _validate_quality_line(
                        where=f"{uid} frontmatter line {gloss['line_index']}",
                        field=field,
                        text=gloss.get(field),
                        lang="hi" if field.startswith("hindi") else "en",
                    )
    else:
        if keys != PP_FRONTMATTER_ENTRY_KEYS:
            raise CuratedPadError(f"{uid}: PP frontmatter keys mismatch")
    _nonnegative_int(
        entry.get("frontmatter_index"),
        where=f"{uid} frontmatter_index",
    )
    _string(entry.get("kind"), where=f"{uid} frontmatter kind")
    _string(entry.get("text"), where=f"{uid} frontmatter text")
    _string(entry.get("source_ref"), where=f"{uid} frontmatter source_ref")
    if scope == "canonical_core":
        _string(entry.get("raag_key"), where=f"{uid} frontmatter raag_key")


def _validate_work_content(work: Mapping[str, Any]) -> None:
    uid = work["uid"]
    scope = work.get("scope")
    if scope == "canonical_core":
        required_work_keys = GV_WORK_REQUIRED_KEYS
        optional_work_keys = GV_WORK_OPTIONAL_KEYS
        required_comp_keys = GV_COMPOSITION_REQUIRED_KEYS
        optional_comp_keys = GV_COMPOSITION_OPTIONAL_KEYS
        if work.get("content_origin") != "legacy_migrated":
            raise CuratedPadError(
                f"{uid}: canonical_core work must be legacy_migrated"
            )
        expected_origin = "legacy_migrated"
    elif scope == "parishisht_unique":
        expected_origin = work.get("content_origin")
        if expected_origin not in ("pending_authoring", "new_authored"):
            raise CuratedPadError(f"{uid}: invalid PP content_origin")
        required_work_keys = PP_WORK_REQUIRED_KEYS
        if expected_origin == "new_authored":
            required_work_keys = required_work_keys | PP_WORK_AUTHORED_METADATA_KEYS
        optional_work_keys = PP_WORK_OPTIONAL_KEYS
        required_comp_keys = PP_COMPOSITION_BASE_KEYS
        optional_comp_keys = PP_COMPOSITION_OPTIONAL_KEYS
        if expected_origin == "new_authored":
            required_comp_keys = required_comp_keys | PP_COMPOSITION_CONTENT_KEYS
        else:
            optional_comp_keys = optional_comp_keys | PP_COMPOSITION_CONTENT_KEYS
    else:
        raise CuratedPadError(f"{uid}: invalid work scope {scope!r}")

    work_keys = set(work)
    missing_work_keys = required_work_keys - work_keys
    unknown_work_keys = work_keys - (required_work_keys | optional_work_keys)
    if missing_work_keys:
        raise CuratedPadError(
            f"{uid}: missing work keys {sorted(missing_work_keys)}"
        )
    if unknown_work_keys:
        raise CuratedPadError(
            f"{uid}: unexpected work keys {sorted(unknown_work_keys)}"
        )
    if work.get("genre") != CURATED_GENRE:
        raise CuratedPadError(f"{uid}: genre must be pad")

    metadata_fields = [
        "title",
        "first_line",
        "theme",
        "theme_en",
        "commentary",
    ]
    for field in metadata_fields:
        if field not in work:
            continue
        if not isinstance(work[field], str) or not work[field].strip():
            raise CuratedPadError(f"{uid}: {field} must be a non-empty string")
    if "hindi_translation" in work:
        for field in ("hindi_translation", "english_translation"):
            if not isinstance(work.get(field), str) or not work[field].strip():
                raise CuratedPadError(f"{uid}: invalid {field}")
    if "tags" in work:
        tags = work["tags"]
        if (
            not isinstance(tags, list)
            or not tags
            or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
        ):
            raise CuratedPadError(f"{uid}: tags must be a non-empty string list")

    compositions = work.get("compositions")
    if not isinstance(compositions, list) or not compositions:
        raise CuratedPadError(f"{uid}: compositions must be a non-empty list")
    flattened: list[str] = []
    for index, composition in enumerate(compositions):
        if not isinstance(composition, Mapping):
            raise CuratedPadError(f"{uid}: composition {index} must be an object")
        comp_keys = set(composition)
        missing_comp = required_comp_keys - comp_keys
        unknown_comp = comp_keys - (required_comp_keys | optional_comp_keys)
        if missing_comp:
            raise CuratedPadError(
                f"{uid}: composition {index} missing keys "
                f"{sorted(missing_comp)}"
            )
        if unknown_comp:
            raise CuratedPadError(
                f"{uid}: composition {index} unexpected keys "
                f"{sorted(unknown_comp)}"
            )
        lines = composition.get("lines")
        if (
            not isinstance(lines, list)
            or not lines
            or any(not isinstance(line, str) or not line.strip() for line in lines)
        ):
            raise CuratedPadError(f"{uid}: composition {index} invalid lines")
        cid = composition.get("composition_id")
        if not isinstance(cid, str) or not cid:
            raise CuratedPadError(f"{uid}: composition {index} invalid id")
        if (
            scope == "parishisht_unique"
            and expected_origin == "pending_authoring"
        ):
            present_content = PP_COMPOSITION_CONTENT_KEYS & comp_keys
            if present_content and present_content != PP_COMPOSITION_CONTENT_KEYS:
                raise CuratedPadError(
                    f"{uid}/{cid}: incomplete authored content keys"
                )
        for field in LINE_CONTENT_FIELDS:
            if field not in composition:
                continue
            values = composition[field]
            if not isinstance(values, list) or len(values) != len(lines):
                raise CuratedPadError(
                    f"{uid}/{cid}: {field} length must equal line count"
                )
            for line_index, value in enumerate(values):
                _validate_quality_line(
                    where=f"{uid}/{cid} line {line_index}",
                    field=field,
                    text=value,
                    lang="hi" if field.startswith("hindi") else "en",
                )
        if scope == "parishisht_unique" and PP_COMPOSITION_CONTENT_KEYS <= comp_keys:
            entry = {
                field: composition[field]
                for field in (
                    *LINE_CONTENT_FIELDS,
                    "commentary",
                    "theme",
                    "theme_en",
                )
            }
            _validate_authored_pp_entry(cid, entry, line_count=len(lines))
        flattened.extend(lines)
    if work.get("lines") != flattened:
        raise CuratedPadError(f"{uid}: work lines differ from composition lines")

    frontmatter = work.get("editorial_frontmatter")
    if frontmatter is not None:
        if not isinstance(frontmatter, list) or not frontmatter:
            raise CuratedPadError(f"{uid}: editorial_frontmatter must be a list")
        for entry in frontmatter:
            _validate_frontmatter_entry(entry, uid=uid, scope=scope)


def _load_validation_inputs(
    *,
    raw_gv_pads: Mapping[str, Any] | None,
    raw_pp: Mapping[str, Any] | None,
    legacy: Mapping[str, Any] | None,
    migration_map: Mapping[str, Any] | None,
) -> tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]:
    if raw_gv_pads is None:
        _require(
            _sha256_file(RAW_GV_PADS_PATH) == RAW_GV_PADS_SHA256,
            "Raw GV pads artifact hash mismatch",
        )
        raw_gv_pads = _load_json(RAW_GV_PADS_PATH)
    if raw_pp is None:
        _require(
            _sha256_file(RAW_PP_PATH) == RAW_PP_SHA256,
            "Raw PP artifact hash mismatch",
        )
        raw_pp = _load_json(RAW_PP_PATH)
    if legacy is None:
        _require(
            _sha256_file(LEGACY_PATH) == LEGACY_BASELINE_SHA256,
            "Legacy baseline hash mismatch",
        )
        legacy = _load_json(LEGACY_PATH)
    if migration_map is None:
        _require(
            _sha256_file(MIGRATION_MAP_PATH) == MIGRATION_MAP_SHA256,
            "Migration map hash mismatch",
        )
        migration_map = _load_json(MIGRATION_MAP_PATH)
    for label, value in (
        ("raw GV pads", raw_gv_pads),
        ("raw PP", raw_pp),
        ("legacy baseline", legacy),
        ("migration map", migration_map),
    ):
        if not isinstance(value, Mapping):
            raise CuratedPadError(f"{label} must be a JSON object")
    return raw_gv_pads, raw_pp, legacy, migration_map


def validate_curated_pads(
    document: Any,
    *,
    raw_gv_pads: Mapping[str, Any] | None = None,
    raw_pp: Mapping[str, Any] | None = None,
    legacy: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedPadError("Curated pads document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "Curated pads top-level keys mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "Unexpected curated pads schema_version",
    )
    _require(
        document.get("generator") == GENERATOR,
        "Unexpected curated pads generator",
    )
    _require(
        document.get("genre") == CURATED_GENRE,
        "Unexpected curated pads genre",
    )
    expected_snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": LEGACY_BASELINE_SHA256,
            "works": EXPECTED_MIGRATED_WORK_COUNT,
            "lines": EXPECTED_MIGRATED_LEGACY_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": MIGRATION_MAP_SHA256,
        },
        "raw": [
            {
                "collection": "gv_pad",
                "path": "data/kabir/canonical/raw/granthavali_pads.json",
                "sha256": RAW_GV_PADS_SHA256,
            },
            {
                "collection": "pad_parishisht",
                "path": "data/kabir/canonical/raw/pad_parishisht.json",
                "sha256": RAW_PP_SHA256,
            },
        ],
    }
    _require(
        document.get("source_snapshot") == expected_snapshot,
        "source_snapshot mismatch",
    )

    raw_gv_pads, raw_pp, legacy, migration_map = _load_validation_inputs(
        raw_gv_pads=raw_gv_pads,
        raw_pp=raw_pp,
        legacy=legacy,
        migration_map=migration_map,
    )
    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedPadError(str(exc)) from exc
    _require(
        len(works) == EXPECTED_WORK_COUNT,
        f"Curated pads works count {len(works)} != {EXPECTED_WORK_COUNT}",
    )
    _require(
        [work.get("canonical_order") for work in works]
        == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "Curated pad canonical_order sequence mismatch",
    )
    for work in works:
        _validate_work_content(work)

    expected_works = _build_works(
        legacy, migration_map, raw_gv_pads, raw_pp
    )
    _require(
        works == expected_works,
        "Curated pad works differ from deterministic source-derived build",
    )
    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedPadError("summary must be an object")
    _require(tuple(summary.keys()) == SUMMARY_KEYS, "summary keys mismatch")
    expected_summary = _build_summary(expected_works)
    _require(summary == expected_summary, "summary counts mismatch")
    _require(summary == EXPECTED_SUMMARY, "summary differs from step expectation")
    return document


def build_curated_pads() -> dict[str, Any]:
    legacy, migration_map, raw_gv_pads, raw_pp, snapshot = (
        _load_and_verify_sources()
    )
    works = _build_works(legacy, migration_map, raw_gv_pads, raw_pp)
    document = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_pads(
        document,
        raw_gv_pads=raw_gv_pads,
        raw_pp=raw_pp,
        legacy=legacy,
        migration_map=migration_map,
    )
    return document


def serialize_curated_pads(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_pads(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_pads()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_pads(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_pads(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_pads [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_pads()
    serialized = serialize_curated_pads(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated pads: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated pads: FAIL (committed pads.json is stale or "
                "differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated pads: PASS --check "
            f"({summary['works']} works; {summary['compositions']} compositions; "
            f"{summary['main_lines']} lines; {summary['notes']} notes; "
            f"{summary['variants']} variants; "
            f"{summary['pending_content_compositions']} PP pads pending) "
            f"-> {OUTPUT_PATH}"
        )
        return 0
    write_curated_pads(document)
    summary = document["summary"]
    print(
        "Curated pads: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; {summary['gv_compositions']} GV pads; "
        f"{summary['parishisht_unique_compositions']} unique PP pads; "
        f"{summary['notes']} notes; {summary['variants']} variants; "
        f"{summary['pending_content_compositions']} PP pads pending) "
        f"-> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
