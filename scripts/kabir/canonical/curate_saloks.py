# -*- coding: utf-8 -*-
"""Deterministic curated Salok content builder for the Kabir canonical core.

Phase 3.3 produces ``data/kabir/canonical/curated/saloks.json`` from three
pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (245 saloks);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* the immutable raw ``data/kabir/canonical/raw/sggs_saloks.json`` (243
  canonical saloks plus 2 supplemental SGGS appendix saloks).

All 245 existing saloks keep their legacy glosses, commentary, and metadata.
Verse lines always come verbatim from the canonical raw extraction. The six
legacy source-heading rows (saloks 209, 210, 211, 214, 220, 221) are moved
from the verse arrays into structured ``source_headings`` /
``source_heading_glosses`` metadata so every composition has two line-aligned
verse rows. The 4 non-Kabir author attributions (212, 213, 220, 242) are
copied from the raw records onto both work and composition metadata. The two
supplemental appendix saloks (244, 245) retain their scope label, heading, and
source note.

No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_saloks
    python3 -m scripts.kabir.canonical.curate_saloks --check
    python3 scripts/kabir/canonical/curate_saloks.py --check
"""

from __future__ import annotations

import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import audit_all_translations as AUDIT  # noqa: E402
from scripts.kabir.canonical import migrate_curated as M  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402
from scripts.sant_ravidas.translation_alignment import (  # noqa: E402
    align_translation,
)

LEGACY_PATH = M.LEGACY_PATH
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_SALOKS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_saloks.json"
)
OUTPUT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "saloks.json"
)

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_saloks"
CURATED_GENRE = "salok"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_SALOKS_SHA256 = (
    "4a6eac70a900d8f0448c0f311325d309118a7678b7ce5759bcee0c666c9b2d82"
)

EXPECTED_WORK_COUNT = S.TARGET_SGGS_SALOK_TOTAL_RECORDS  # 245
EXPECTED_CANONICAL_WORK_COUNT = S.TARGET_SGGS_SALOK_CANONICAL_COUNT  # 243
EXPECTED_SUPPLEMENTAL_WORK_COUNT = (
    S.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT  # 2
)
EXPECTED_COMPOSITION_COUNT = 245
EXPECTED_MAIN_LINE_COUNT = 490
EXPECTED_CANONICAL_LINE_COUNT = (
    S.TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT  # 486
)
EXPECTED_SUPPLEMENTAL_LINE_COUNT = (
    S.TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT  # 4
)
EXPECTED_MIGRATED_WORK_COUNT = 245
EXPECTED_MIGRATED_LEGACY_LINE_COUNT = 496
EXPECTED_AUTHORED_WORK_COUNT = 0
EXPECTED_ATTRIBUTED_WORK_COUNT = 4
EXPECTED_ATTRIBUTED_SALOK_NUMBERS = frozenset({212, 213, 220, 242})
EXPECTED_SOURCE_HEADING_COUNT = 7
EXPECTED_SOURCE_HEADING_GLOSS_COUNT = 6
EXPECTED_NOTE_COUNT = S.TARGET_SGGS_SALOK_SUPPLEMENTAL_NOTE_COUNT  # 1
EXPECTED_VARIANT_COUNT = 0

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
    "canonical_works",
    "supplemental_works",
    "migrated_legacy_works",
    "authored_new_works",
    "attributed_works",
    "source_headings",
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
    "commentary",
    "tags",
)
WORK_REQUIRED_KEYS = frozenset(
    {
        "uid",
        "genre",
        "scope",
        "canonical_order",
        "title",
        "theme",
        "theme_en",
        "first_line",
        "commentary",
        "tags",
        "content_origin",
        "sources",
        "lines",
        "compositions",
    }
)
WORK_OPTIONAL_KEYS = frozenset({"attribution"})
COMPOSITION_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "title",
        "source_ref",
        "sources",
        "lines",
        "source_headings",
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    }
)
COMPOSITION_OPTIONAL_KEYS = frozenset(
    {"source_heading_glosses", "notes", "attribution"}
)


class CuratedSalokError(RuntimeError):
    """Raised when curated salok inputs or artifacts violate the contract."""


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
        raise CuratedSalokError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedSalokError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedSalokError(message)


def _load_and_verify_sources() -> tuple[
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
        raise CuratedSalokError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedSalokError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_saloks = raws["sggs_salok"]
    raw_sha = _sha256_file(RAW_SALOKS_PATH)
    if raw_sha != RAW_SALOKS_SHA256:
        raise CuratedSalokError(
            "Raw saloks hash mismatch: "
            f"expected {RAW_SALOKS_SHA256}, got {raw_sha}"
        )
    if len(raw_saloks.get("records", [])) != EXPECTED_WORK_COUNT:
        raise CuratedSalokError("Raw saloks record count mismatch")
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
                "collection": "sggs_salok",
                "path": "data/kabir/canonical/raw/sggs_saloks.json",
                "sha256": raw_sha,
            }
        ],
    }
    return legacy, migration_map, raw_saloks, snapshot


def _salok_identity(raw_record: Mapping[str, Any]) -> tuple[int, str, str]:
    order = raw_record.get("order")
    if not isinstance(order, int) or not 1 <= order <= EXPECTED_WORK_COUNT:
        raise CuratedSalokError("Raw salok order must be 1..245")
    if order <= EXPECTED_CANONICAL_WORK_COUNT:
        if (
            raw_record.get("canonical") is not True
            or raw_record.get("salok_number") != order
            or "supplement_number" in raw_record
        ):
            raise CuratedSalokError(
                f"Raw canonical salok identity mismatch at order {order}"
            )
        return (
            order,
            f"sggs_salok_{order}",
            "canonical_core",
        )
    supplement_number = order - EXPECTED_CANONICAL_WORK_COUNT
    if (
        raw_record.get("canonical") is not False
        or raw_record.get("salok_number") is not None
        or raw_record.get("supplement_number") != supplement_number
    ):
        raise CuratedSalokError(
            f"Raw supplemental salok identity mismatch at order {order}"
        )
    return (
        order,
        f"sggs_salok_supplement_{supplement_number}",
        "supplemental_sggs_appendix",
    )


def _migration_line_mapping(
    migration_work: Mapping[str, Any],
    *,
    uid: str,
    raw_record: Mapping[str, Any],
    legacy_work: Mapping[str, Any],
) -> tuple[dict[int, int], dict[int, int]]:
    if migration_work.get("legacy_uid") != uid:
        raise CuratedSalokError(f"{uid}: migration map legacy uid mismatch")
    if migration_work.get("canonical_work_uid") != uid:
        raise CuratedSalokError(f"{uid}: migration map canonical uid mismatch")
    if migration_work.get("work_mapping_status") != "mapped_retained":
        raise CuratedSalokError(
            f"{uid}: migration work is not mapped_retained"
        )
    if migration_work.get("work_metadata_status") != "retained_to_canonical_work":
        raise CuratedSalokError(f"{uid}: migration metadata is not retained")
    mapped_lines = migration_work.get("lines")
    legacy_lines = legacy_work.get("lines")
    if not isinstance(mapped_lines, list) or not isinstance(legacy_lines, list):
        raise CuratedSalokError(f"{uid}: migration lines must be a list")
    if len(mapped_lines) != len(legacy_lines):
        raise CuratedSalokError(f"{uid}: migration legacy line count mismatch")
    raw_lines = raw_record.get("lines")
    raw_headings = raw_record.get("source_headings")
    if not isinstance(raw_lines, list) or not isinstance(raw_headings, list):
        raise CuratedSalokError(f"{uid}: raw lines/headings must be lists")
    composition_id = raw_record.get("composition_id")
    if not isinstance(composition_id, str) or not composition_id:
        raise CuratedSalokError(f"{uid}: raw composition_id missing")

    main_prefix = f"main:{composition_id}:"
    heading_prefix = f"source_heading:{composition_id}:"
    main_sources: dict[int, int] = {}
    heading_sources: dict[int, int] = {}
    for expected_index, entry in enumerate(mapped_lines):
        if not isinstance(entry, Mapping):
            raise CuratedSalokError(f"{uid}: migration line must be an object")
        if entry.get("index") != expected_index:
            raise CuratedSalokError(f"{uid}: migration line index mismatch")
        if entry.get("disposition") != "mapped_retained":
            raise CuratedSalokError(
                f"{uid} line {expected_index}: migration disposition is not "
                "mapped_retained"
            )
        if entry.get("content") != "present":
            raise CuratedSalokError(
                f"{uid} line {expected_index}: migration content must be present"
            )
        targets = entry.get("targets")
        if (
            not isinstance(targets, list)
            or len(targets) != 1
            or not isinstance(targets[0], str)
        ):
            raise CuratedSalokError(
                f"{uid} line {expected_index}: migration target missing"
            )
        target = targets[0]
        if target.startswith(main_prefix):
            suffix = target[len(main_prefix) :]
            if not suffix.isdigit():
                raise CuratedSalokError(
                    f"{uid} line {expected_index}: invalid main target"
                )
            raw_index = int(suffix)
            if not 0 <= raw_index < len(raw_lines):
                raise CuratedSalokError(
                    f"{uid} line {expected_index}: main target out of range"
                )
            if raw_index in main_sources:
                raise CuratedSalokError(
                    f"{uid}: duplicate main target {raw_index}"
                )
            main_sources[raw_index] = expected_index
        elif target.startswith(heading_prefix):
            suffix = target[len(heading_prefix) :]
            if not suffix.isdigit():
                raise CuratedSalokError(
                    f"{uid} line {expected_index}: invalid source heading target"
                )
            heading_index = int(suffix)
            if not 0 <= heading_index < len(raw_headings):
                raise CuratedSalokError(
                    f"{uid} line {expected_index}: source heading target "
                    "out of range"
                )
            if heading_index in heading_sources:
                raise CuratedSalokError(
                    f"{uid}: duplicate source heading target {heading_index}"
                )
            heading_sources[heading_index] = expected_index
        else:
            raise CuratedSalokError(
                f"{uid} line {expected_index}: unexpected migration target "
                f"{target!r}"
            )
    if sorted(main_sources) != list(range(len(raw_lines))):
        raise CuratedSalokError(f"{uid}: main line target coverage mismatch")
    # Supplemental appendix salok 244 carries a raw source heading
    # ("सलोक कबीर ॥") that has no legacy verse row and was recorded by Step
    # 3.1 as a raw-only metadata target. Any legacy heading rows that *do*
    # exist must map to a raw heading, and each raw heading may be used once;
    # uncovered raw headings remain metadata-only.
    if any(index not in range(len(raw_headings)) for index in heading_sources):
        raise CuratedSalokError(
            f"{uid}: source heading target coverage mismatch"
        )
    return main_sources, heading_sources


def _normalized_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _split_nonempty_rows(text: Any, *, uid: str, field: str) -> list[str]:
    if not isinstance(text, str) or not text.strip():
        raise CuratedSalokError(f"{uid}: missing legacy {field}")
    if "\n".join(text.split("\n")) != text:
        raise CuratedSalokError(f"{uid}: {field} split is not reversible")
    rows = text.split("\n")
    if any(not row.strip() for row in rows):
        raise CuratedSalokError(f"{uid}: {field} contains an empty row")
    return rows


def _aligned_translation_rows(
    text: str,
    line_count: int,
    *,
    uid: str,
    field: str,
    reflow: bool,
) -> list[str]:
    original_rows = _split_nonempty_rows(text, uid=uid, field=field)
    if reflow:
        try:
            aligned = align_translation(
                text, line_count, allow_paired=False
            )
        except ValueError as exc:
            raise CuratedSalokError(
                f"{uid}: unable to reflow {field}: {exc}"
            ) from exc
        rows = _split_nonempty_rows(aligned, uid=uid, field=field)
        if len(rows) != line_count:
            raise CuratedSalokError(
                f"{uid}: {field} reflow produced {len(rows)} rows for "
                f"{line_count} lines"
            )
    elif len(original_rows) == line_count:
        rows = original_rows
    elif len(original_rows) == line_count * 2:
        rows = [
            " ".join(original_rows[index * 2 : index * 2 + 2])
            for index in range(line_count)
        ]
    else:
        raise CuratedSalokError(
            f"{uid}: {field} has {len(original_rows)} rows for "
            f"{line_count} verse lines"
        )
    if _normalized_text(" ".join(rows)) != _normalized_text(text):
        raise CuratedSalokError(
            f"{uid}: {field} alignment altered legacy content"
        )
    return rows


def _legacy_line_arrays(
    legacy_work: Mapping[str, Any],
    raw_record: Mapping[str, Any],
    migration_work: Mapping[str, Any],
) -> dict[str, Any]:
    uid = str(legacy_work.get("uid", ""))
    if not uid:
        raise CuratedSalokError("Legacy salok work is missing uid")
    main_sources, heading_sources = _migration_line_mapping(
        migration_work,
        uid=uid,
        raw_record=raw_record,
        legacy_work=legacy_work,
    )
    raw_lines = raw_record["lines"]
    raw_headings = raw_record["source_headings"]
    line_count = len(raw_lines)
    legacy_lines = legacy_work.get("lines")
    if not isinstance(legacy_lines, list) or not all(
        isinstance(line, str) and line.strip() for line in legacy_lines
    ):
        raise CuratedSalokError(f"{uid}: invalid legacy lines")
    if len(legacy_lines) != len(main_sources) + len(heading_sources):
        raise CuratedSalokError(f"{uid}: legacy line count mismatch")

    gloss_arrays: dict[str, list[str]] = {}
    for field in ("hindi_gloss", "english_gloss"):
        value = legacy_work.get(field)
        if (
            not isinstance(value, list)
            or len(value) != len(legacy_lines)
            or any(not isinstance(item, str) or not item.strip() for item in value)
        ):
            raise CuratedSalokError(
                f"{uid}: invalid line-aligned legacy {field}"
            )
        gloss_arrays[field] = [value[main_sources[index]] for index in range(line_count)]

    heading_glosses: list[dict[str, Any]] = []
    for heading_index in sorted(heading_sources):
        legacy_index = heading_sources[heading_index]
        heading_text = raw_headings[heading_index]
        if legacy_lines[legacy_index] != heading_text:
            raise CuratedSalokError(
                f"{uid}: legacy heading row differs from raw source heading"
            )
        heading_glosses.append(
            {
                "heading_index": heading_index,
                "text": heading_text,
                "hindi_gloss": legacy_work["hindi_gloss"][legacy_index],
                "english_gloss": legacy_work["english_gloss"][legacy_index],
            }
        )

    reflow_translations = len(legacy_lines) != line_count
    translations: dict[str, list[str]] = {}
    for lang, legacy_field, target_field in (
        ("hindi", "hindi_translation", "hindi_line_translations"),
        ("english", "english_translation", "english_line_translations"),
    ):
        whole = legacy_work.get(legacy_field)
        mirror = legacy_work.get(
            "translation_hindi" if lang == "hindi" else "translation_english"
        )
        if not isinstance(whole, str) or whole != mirror:
            raise CuratedSalokError(
                f"{uid}: legacy {legacy_field} missing or mirror differs"
            )
        translations[target_field] = _aligned_translation_rows(
            whole,
            line_count,
            uid=uid,
            field=legacy_field,
            reflow=reflow_translations,
        )
    return {
        "hindi_gloss": gloss_arrays["hindi_gloss"],
        "english_gloss": gloss_arrays["english_gloss"],
        "hindi_line_translations": translations["hindi_line_translations"],
        "english_line_translations": translations["english_line_translations"],
        "source_heading_glosses": heading_glosses,
    }


def _composition(
    raw_record: Mapping[str, Any],
    legacy_work: Mapping[str, Any],
    line_content: Mapping[str, Any],
) -> dict[str, Any]:
    composition: dict[str, Any] = {
        "composition_id": raw_record["composition_id"],
        "order": raw_record["order"],
        "title": legacy_work["title"],
        "source_ref": raw_record["source_ref"],
        "sources": copy.deepcopy(raw_record["sources"]),
        "lines": list(raw_record["lines"]),
        "source_headings": list(raw_record["source_headings"]),
        "hindi_gloss": list(line_content["hindi_gloss"]),
        "english_gloss": list(line_content["english_gloss"]),
        "hindi_line_translations": list(
            line_content["hindi_line_translations"]
        ),
        "english_line_translations": list(
            line_content["english_line_translations"]
        ),
    }
    heading_glosses = line_content.get("source_heading_glosses", [])
    if heading_glosses:
        composition["source_heading_glosses"] = copy.deepcopy(heading_glosses)
    notes = raw_record.get("notes", [])
    if notes:
        composition["notes"] = copy.deepcopy(notes)
    attribution = raw_record.get("attribution")
    if attribution is not None:
        composition["attribution"] = copy.deepcopy(attribution)
    return composition


def _build_works(
    legacy: Mapping[str, Any],
    migration_map: Mapping[str, Any],
    raw_saloks: Mapping[str, Any],
) -> list[dict[str, Any]]:
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if record.get("genre") == CURATED_GENRE
    }
    _require(
        len(migration_works) == EXPECTED_WORK_COUNT,
        "migration map must contain 245 salok works",
    )
    raw_records = raw_saloks.get("records")
    if not isinstance(raw_records, list):
        raise CuratedSalokError("Raw saloks records must be a list")
    _require(
        len(raw_records) == EXPECTED_WORK_COUNT,
        "raw saloks record count mismatch",
    )
    raw_by_order: dict[int, Mapping[str, Any]] = {}
    for record in raw_records:
        if not isinstance(record, Mapping):
            raise CuratedSalokError("Raw salok record must be an object")
        order, expected_composition_id, _scope = _salok_identity(record)
        if order in raw_by_order:
            raise CuratedSalokError(f"Duplicate raw salok order {order}")
        if record.get("composition_id") != expected_composition_id:
            raise CuratedSalokError(
                f"Raw salok {order}: composition_id mismatch"
            )
        raw_by_order[order] = record
    _require(
        sorted(raw_by_order) == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "raw salok orders must be 1..245",
    )

    works: list[dict[str, Any]] = []
    for number in range(1, EXPECTED_WORK_COUNT + 1):
        uid = f"kabir_salok_{number}"
        raw_record = raw_by_order[number]
        order, expected_composition_id, scope = _salok_identity(raw_record)
        _require(order == number, f"{uid}: raw order mismatch")
        _require(
            raw_record.get("composition_id") == expected_composition_id,
            f"{uid}: raw composition id mismatch",
        )
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedSalokError(f"Missing legacy salok {uid}")
        if legacy_work.get("genre") != CURATED_GENRE:
            raise CuratedSalokError(f"{uid}: legacy genre mismatch")
        if legacy_work.get("id") != number:
            raise CuratedSalokError(f"{uid}: legacy id mismatch")
        migration_work = migration_works.get(uid)
        if not isinstance(migration_work, Mapping):
            raise CuratedSalokError(
                f"{uid}: missing migration map work entry"
            )
        line_content = _legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        work: dict[str, Any] = {
            "uid": uid,
            "genre": CURATED_GENRE,
            "scope": scope,
            "canonical_order": number,
            "title": legacy_work["title"],
            "theme": legacy_work["theme"],
            "theme_en": legacy_work["theme_en"],
            "first_line": legacy_work["first_line"],
            "commentary": legacy_work["commentary"],
            "tags": list(legacy_work["tags"]),
            "content_origin": "legacy_migrated",
            "sources": copy.deepcopy(raw_record["sources"]),
        }
        attribution = raw_record.get("attribution")
        if attribution is not None:
            work["attribution"] = copy.deepcopy(attribution)
        composition = _composition(raw_record, legacy_work, line_content)
        work["lines"] = list(raw_record["lines"])
        work["compositions"] = [composition]
        works.append(work)
    works.sort(key=lambda item: item["canonical_order"])
    return works


def build_curated_saloks() -> dict[str, Any]:
    legacy, migration_map, raw_saloks, snapshot = _load_and_verify_sources()
    works = _build_works(legacy, migration_map, raw_saloks)
    document: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_saloks(
        document,
        raw_saloks=raw_saloks,
        legacy=legacy,
        migration_map=migration_map,
    )
    return document


def _build_summary(works: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    compositions = [
        composition
        for work in works
        for composition in work.get("compositions", [])
    ]
    main_lines = sum(len(work["lines"]) for work in works)
    notes = sum(
        len(composition.get("notes", [])) for composition in compositions
    ) + sum(len(work.get("notes", [])) for work in works)
    variants = sum(
        len(composition.get("variants", [])) for composition in compositions
    ) + sum(len(work.get("variants", [])) for work in works)
    attributed = sum(
        1
        for work in works
        if work.get("attribution") is not None
        or any(
            composition.get("attribution") is not None
            for composition in work.get("compositions", [])
        )
    )
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": main_lines,
        "canonical_works": sum(
            1 for work in works if work.get("scope") == "canonical_core"
        ),
        "supplemental_works": sum(
            1
            for work in works
            if work.get("scope") == "supplemental_sggs_appendix"
        ),
        "migrated_legacy_works": sum(
            1
            for work in works
            if work.get("content_origin") == "legacy_migrated"
        ),
        "authored_new_works": sum(
            1 for work in works if work.get("content_origin") == "new_authored"
        ),
        "attributed_works": attributed,
        "source_headings": sum(
            len(composition.get("source_headings", []))
            for composition in compositions
        ),
        "notes": notes,
        "variants": variants,
        "hindi_gloss_lines": sum(
            len(composition.get("hindi_gloss", []))
            for composition in compositions
        ),
        "english_gloss_lines": sum(
            len(composition.get("english_gloss", []))
            for composition in compositions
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


def _validate_quality_line(
    *,
    where: str,
    field: str,
    text: str,
    lang: str,
) -> None:
    if not isinstance(text, str) or not text.strip():
        raise CuratedSalokError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN if lang == "en" else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedSalokError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedSalokError(
                f"{where}: English {field} contains Devanagari"
            )
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedSalokError(
                f"{where}: English {field} contains no Latin letters"
            )
    if field in ("hindi_gloss", "english_gloss") and AUDIT.has_circular_definition(
        text, lang, placeholder
    ):
        raise CuratedSalokError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _validate_work_content(work: Mapping[str, Any]) -> None:
    uid = work["uid"]
    work_keys = set(work)
    missing_work_keys = WORK_REQUIRED_KEYS - work_keys
    unknown_work_keys = work_keys - (WORK_REQUIRED_KEYS | WORK_OPTIONAL_KEYS)
    _require(
        not missing_work_keys,
        f"{uid}: missing work keys {sorted(missing_work_keys)}",
    )
    _require(
        not unknown_work_keys,
        f"{uid}: unexpected work keys {sorted(unknown_work_keys)}",
    )
    _require(
        work.get("genre") == CURATED_GENRE,
        f"{uid}: genre must be salok",
    )
    _require(
        work.get("scope") in ("canonical_core", "supplemental_sggs_appendix"),
        f"{uid}: invalid scope",
    )
    _require(
        work.get("content_origin") == "legacy_migrated",
        f"{uid}: content_origin must be legacy_migrated",
    )
    for field in ("title", "theme", "theme_en", "first_line", "commentary"):
        if not isinstance(work.get(field), str) or not work[field].strip():
            raise CuratedSalokError(f"{uid}: {field} must be a non-empty string")
    tags = work.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedSalokError(f"{uid}: tags must be a non-empty string list")
    for field in LINE_CONTENT_FIELDS:
        if field in work:
            raise CuratedSalokError(
                f"{uid}: line content must live on the composition, not the work"
            )
    if "notes" in work or "variants" in work:
        raise CuratedSalokError(
            f"{uid}: notes/variants must not be stored at work level"
        )
    compositions = work.get("compositions")
    if not isinstance(compositions, list) or len(compositions) != 1:
        raise CuratedSalokError(
            f"{uid}: exactly one composition is required for a salok"
        )
    composition = compositions[0]
    if not isinstance(composition, Mapping):
        raise CuratedSalokError(f"{uid}: composition must be an object")
    composition_keys = set(composition)
    missing_composition_keys = (
        COMPOSITION_REQUIRED_KEYS - composition_keys
    )
    unknown_composition_keys = composition_keys - (
        COMPOSITION_REQUIRED_KEYS | COMPOSITION_OPTIONAL_KEYS
    )
    _require(
        not missing_composition_keys,
        f"{uid}: missing composition keys "
        f"{sorted(missing_composition_keys)}",
    )
    _require(
        not unknown_composition_keys,
        f"{uid}: unexpected composition keys "
        f"{sorted(unknown_composition_keys)}",
    )
    lines = composition.get("lines")
    if not isinstance(lines, list) or not lines:
        raise CuratedSalokError(f"{uid}: composition must have verse lines")
    if work.get("lines") != lines:
        raise CuratedSalokError(f"{uid}: work lines and composition lines differ")
    for field in LINE_CONTENT_FIELDS:
        values = composition.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedSalokError(
                f"{uid}: {field} length must equal line count ({len(lines)})"
            )
    for index in range(len(lines)):
        for field in LINE_CONTENT_FIELDS:
            _validate_quality_line(
                where=f"{uid} line {index}",
                field=field,
                text=composition[field][index],
                lang="hi" if field.startswith("hindi") else "en",
            )


def _load_validation_inputs(
    *,
    raw_saloks: Mapping[str, Any] | None,
    legacy: Mapping[str, Any] | None,
    migration_map: Mapping[str, Any] | None,
) -> tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]:
    if raw_saloks is None:
        raw_sha = _sha256_file(RAW_SALOKS_PATH)
        _require(
            raw_sha == RAW_SALOKS_SHA256,
            "Raw saloks artifact hash mismatch",
        )
        raw_saloks = _load_json(RAW_SALOKS_PATH)
    if legacy is None:
        legacy_sha = _sha256_file(LEGACY_PATH)
        _require(
            legacy_sha == LEGACY_BASELINE_SHA256,
            "Legacy baseline hash mismatch",
        )
        legacy = _load_json(LEGACY_PATH)
    if migration_map is None:
        migration_sha = _sha256_file(MIGRATION_MAP_PATH)
        _require(
            migration_sha == MIGRATION_MAP_SHA256,
            "Migration map hash mismatch",
        )
        migration_map = _load_json(MIGRATION_MAP_PATH)
    if not isinstance(raw_saloks, Mapping) or not isinstance(
        raw_saloks.get("records"), list
    ):
        raise CuratedSalokError("Raw saloks document must have records list")
    if not isinstance(legacy, Mapping):
        raise CuratedSalokError("Legacy baseline must be a JSON object")
    if not isinstance(migration_map, Mapping):
        raise CuratedSalokError("Migration map must be a JSON object")
    return raw_saloks, legacy, migration_map


def validate_curated_saloks(
    document: Any,
    *,
    raw_saloks: Mapping[str, Any] | None = None,
    legacy: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedSalokError("Curated saloks document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "Curated saloks top-level keys mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "Unexpected curated saloks schema_version",
    )
    _require(
        document.get("generator") == GENERATOR,
        "Unexpected curated saloks generator",
    )
    _require(
        document.get("genre") == CURATED_GENRE,
        "Unexpected curated saloks genre",
    )

    snapshot = document.get("source_snapshot")
    if not isinstance(snapshot, dict):
        raise CuratedSalokError("source_snapshot must be an object")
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
                "collection": "sggs_salok",
                "path": "data/kabir/canonical/raw/sggs_saloks.json",
                "sha256": RAW_SALOKS_SHA256,
            }
        ],
    }
    _require(snapshot == expected_snapshot, "source_snapshot mismatch")

    raw_saloks, legacy, migration_map = _load_validation_inputs(
        raw_saloks=raw_saloks,
        legacy=legacy,
        migration_map=migration_map,
    )
    raw_records = raw_saloks.get("records")
    if not isinstance(raw_records, list):
        raise CuratedSalokError("Raw saloks records must be a list")
    _require(
        len(raw_records) == EXPECTED_WORK_COUNT,
        "Raw saloks record count mismatch during validation",
    )
    raw_by_order: dict[int, Mapping[str, Any]] = {}
    for record in raw_records:
        if not isinstance(record, Mapping):
            raise CuratedSalokError("Raw salok record must be an object")
        try:
            order, expected_composition_id, _scope = _salok_identity(record)
        except CuratedSalokError as exc:
            raise CuratedSalokError(str(exc)) from exc
        if order in raw_by_order:
            raise CuratedSalokError(f"Duplicate raw salok order {order}")
        if record.get("composition_id") != expected_composition_id:
            raise CuratedSalokError(
                f"Raw salok {order}: composition_id mismatch"
            )
        raw_by_order[order] = record
    _require(
        sorted(raw_by_order) == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "Raw salok records must cover orders 1..245",
    )
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if isinstance(record, Mapping)
        and record.get("genre") == CURATED_GENRE
    }
    _require(
        len(migration_works) == EXPECTED_WORK_COUNT,
        "Migration map must contain 245 salok works",
    )

    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedSalokError(str(exc)) from exc
    _require(
        len(works) == EXPECTED_WORK_COUNT,
        f"Curated saloks works count {len(works)} != {EXPECTED_WORK_COUNT}",
    )
    expected_uids = {
        f"kabir_salok_{number}"
        for number in range(1, EXPECTED_WORK_COUNT + 1)
    }
    actual_uids = {work["uid"] for work in works}
    _require(actual_uids == expected_uids, "Curated salok UID set mismatch")

    notes_total = 0
    variants_total = 0
    total_lines = 0
    canonical_lines = 0
    supplemental_lines = 0
    heading_total = 0
    heading_gloss_total = 0
    attributed_numbers: set[int] = set()
    migrated_count = 0
    for expected_order, work in enumerate(works, start=1):
        number = expected_order
        uid = f"kabir_salok_{number}"
        _require(
            work.get("canonical_order") == number,
            f"{uid}: canonical_order must match order 1..245",
        )
        _require(
            work.get("uid") == uid,
            f"{uid}: work order/UID mismatch",
        )
        _validate_work_content(work)
        raw_record = raw_by_order[number]
        _order, expected_composition_id, expected_scope = _salok_identity(
            raw_record
        )
        _require(
            work.get("scope") == expected_scope,
            f"{uid}: scope differs from raw section",
        )
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedSalokError(f"{uid}: missing legacy baseline work")
        if legacy_work.get("genre") != CURATED_GENRE or legacy_work.get(
            "id"
        ) != number:
            raise CuratedSalokError(f"{uid}: legacy identity mismatch")
        for field in PRESERVED_LEGACY_METADATA_FIELDS:
            expected_value = legacy_work.get(field)
            if field == "tags":
                _require(
                    work.get(field) == list(expected_value),
                    f"{uid}: tags differ from legacy baseline",
                )
            else:
                _require(
                    work.get(field) == expected_value,
                    f"{uid}: {field} differs from legacy baseline",
                )
        _require(
            work.get("lines") == raw_record["lines"],
            f"{uid}: curated verse lines differ from canonical raw lines",
        )
        _require(
            work.get("sources") == raw_record["sources"],
            f"{uid}: work sources differ from raw record",
        )
        migration_work = migration_works.get(uid)
        if not isinstance(migration_work, Mapping):
            raise CuratedSalokError(
                f"{uid}: missing migration map work entry"
            )
        expected_content = _legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        composition = work["compositions"][0]
        _require(
            composition.get("composition_id") == expected_composition_id,
            f"{uid}: composition_id mismatch",
        )
        _require(
            composition.get("order") == number,
            f"{uid}: composition order mismatch",
        )
        _require(
            composition.get("title") == legacy_work["title"],
            f"{uid}: composition title mismatch",
        )
        _require(
            composition.get("source_ref") == raw_record["source_ref"],
            f"{uid}: composition source_ref differs from raw record",
        )
        _require(
            composition.get("sources") == raw_record["sources"],
            f"{uid}: composition sources differ from raw record",
        )
        _require(
            composition.get("source_headings")
            == raw_record["source_headings"],
            f"{uid}: composition source_headings differ from raw record",
        )
        for field in LINE_CONTENT_FIELDS:
            _require(
                composition.get(field) == expected_content[field],
                f"{uid}: {field} differs from legacy-derived aligned content",
            )
        expected_heading_glosses = expected_content[
            "source_heading_glosses"
        ]
        if expected_heading_glosses:
            _require(
                composition.get("source_heading_glosses")
                == expected_heading_glosses,
                f"{uid}: source_heading_glosses differ from legacy content",
            )
        else:
            _require(
                "source_heading_glosses" not in composition,
                f"{uid}: unexpected source_heading_glosses",
            )
        expected_notes = raw_record.get("notes", [])
        _require(
            composition.get("notes", []) == expected_notes,
            f"{uid}: composition notes differ from raw record",
        )
        if expected_notes:
            _require(
                "notes" in composition,
                f"{uid}: composition notes missing",
            )
        else:
            _require(
                "notes" not in composition,
                f"{uid}: unexpected composition notes",
            )
        _require(
            "variants" not in composition,
            f"{uid}: unexpected salok variant",
        )
        expected_attribution = raw_record.get("attribution")
        if expected_attribution is not None:
            _require(
                work.get("attribution") == expected_attribution,
                f"{uid}: work attribution differs from raw record",
            )
            _require(
                composition.get("attribution") == expected_attribution,
                f"{uid}: composition attribution differs from raw record",
            )
        else:
            _require(
                "attribution" not in work
                and "attribution" not in composition,
                f"{uid}: unexpected attribution",
            )
        if expected_attribution is not None:
            attributed_numbers.add(number)
        for heading_gloss in expected_heading_glosses:
            heading_gloss_total += 1
            _validate_quality_line(
                where=f"{uid} source heading",
                field="hindi_gloss",
                text=heading_gloss["hindi_gloss"],
                lang="hi",
            )
            _validate_quality_line(
                where=f"{uid} source heading",
                field="english_gloss",
                text=heading_gloss["english_gloss"],
                lang="en",
            )
        heading_total += len(composition.get("source_headings", []))
        notes_total += len(composition.get("notes", []))
        variants_total += len(composition.get("variants", []))
        line_count = len(work["lines"])
        total_lines += line_count
        if expected_scope == "canonical_core":
            canonical_lines += line_count
        else:
            supplemental_lines += line_count
        migrated_count += 1

    _require(total_lines == EXPECTED_MAIN_LINE_COUNT, "Total line count mismatch")
    _require(
        canonical_lines == EXPECTED_CANONICAL_LINE_COUNT,
        "Canonical line count mismatch",
    )
    _require(
        supplemental_lines == EXPECTED_SUPPLEMENTAL_LINE_COUNT,
        "Supplemental line count mismatch",
    )
    _require(notes_total == EXPECTED_NOTE_COUNT, "Total note count mismatch")
    _require(
        variants_total == EXPECTED_VARIANT_COUNT,
        "Total variant count mismatch",
    )
    _require(
        heading_total == EXPECTED_SOURCE_HEADING_COUNT,
        "Total source heading count mismatch",
    )
    _require(
        heading_gloss_total == EXPECTED_SOURCE_HEADING_GLOSS_COUNT,
        "Source heading gloss count mismatch",
    )
    _require(
        attributed_numbers == EXPECTED_ATTRIBUTED_SALOK_NUMBERS,
        "Attributed salok numbers mismatch",
    )
    _require(
        len(attributed_numbers) == EXPECTED_ATTRIBUTED_WORK_COUNT,
        "Attributed work count mismatch",
    )
    _require(
        migrated_count == EXPECTED_MIGRATED_WORK_COUNT,
        "Migrated legacy work count mismatch",
    )

    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedSalokError("summary must be an object")
    _require(
        tuple(summary.keys()) == SUMMARY_KEYS,
        "summary keys mismatch",
    )
    expected_summary = _build_summary(works)
    _require(summary == expected_summary, "summary counts mismatch")
    return document


def serialize_curated_saloks(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_saloks(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_saloks()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_saloks(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_saloks(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_saloks [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_saloks()
    serialized = serialize_curated_saloks(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated saloks: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated saloks: FAIL (committed saloks.json is stale or "
                "differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated saloks: PASS --check "
            f"({summary['works']} works; {summary['main_lines']} lines; "
            f"{summary['canonical_works']} canonical; "
            f"{summary['supplemental_works']} supplemental; "
            f"{summary['attributed_works']} attributed; "
            f"{summary['notes']} notes) -> {OUTPUT_PATH}"
        )
        return 0
    write_curated_saloks(document)
    summary = document["summary"]
    print(
        "Curated saloks: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; "
        f"{summary['canonical_works']} canonical; "
        f"{summary['supplemental_works']} supplemental; "
        f"{summary['attributed_works']} attributed; "
        f"{summary['source_headings']} source headings; "
        f"{summary['notes']} notes) -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
