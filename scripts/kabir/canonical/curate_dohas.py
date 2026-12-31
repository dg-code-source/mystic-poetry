# -*- coding: utf-8 -*-
"""Deterministic curated Popular Doha content builder for the Kabir core.

Phase 3.9 produces ``data/kabir/canonical/curated/popular_dohas.json`` from
three pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (84 dohas);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* the immutable raw ``data/kabir/canonical/raw/popular_dohas.json`` (84
  supplemental popular dohas extracted in Step 1.7).

All 84 existing dohas keep their legacy glosses, translations, commentary, and
metadata. Verse lines always come verbatim from the canonical raw extraction.
Every work and composition is explicitly marked with scope
``supplemental_popular`` and the collection carries the frozen supplemental
label and selection note "Popular selection (curated, not complete/exhaustive)".
The summary records ``canonical_works: 0`` so these records stay outside
canonical core counts.

No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_dohas
    python3 -m scripts.kabir.canonical.curate_dohas --check
    python3 scripts/kabir/canonical/curate_dohas.py --check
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
from scripts.kabir.canonical import migrate_curated as M  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402

LEGACY_PATH = M.LEGACY_PATH
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_DOHAS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "popular_dohas.json"
)
OUTPUT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "popular_dohas.json"
)

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_dohas"
CURATED_GENRE = "doha"
EXPECTED_SCOPE = "supplemental_popular"
EXPECTED_SCOPE_LABEL_HI = "पूरक/प्रचलित दोहे"
EXPECTED_SCOPE_LABEL_EN = "Supplemental Popular Dohas"
EXPECTED_SELECTION_NOTE = (
    "Popular selection (curated, not complete/exhaustive)"
)
RAW_SOURCE_FILENAME = "HindiDoheBhagatKabir.html"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_DOHAS_SHA256 = (
    "3c70c5aefe812aadd0cb099ab89af0122170810eae2c8f82c5403390cc0afd88"
)

EXPECTED_WORK_COUNT = S.TARGET_POPULAR_DOHA_COUNT  # 84
EXPECTED_COMPOSITION_COUNT = 84
EXPECTED_MAIN_LINE_COUNT = S.TARGET_POPULAR_DOHA_LINE_COUNT  # 168
EXPECTED_MIGRATED_WORK_COUNT = 84
EXPECTED_MIGRATED_LEGACY_LINE_COUNT = 168
EXPECTED_AUTHORED_WORK_COUNT = 0
EXPECTED_NOTE_COUNT = 0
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
    "scope",
    "scope_label_hi",
    "scope_label_en",
    "selection_note",
    "source_snapshot",
    "summary",
    "works",
)
SUMMARY_KEYS = (
    "works",
    "compositions",
    "main_lines",
    "canonical_works",
    "supplemental_popular_works",
    "migrated_legacy_works",
    "authored_new_works",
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
COMPOSITION_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "doha_number",
        "scope",
        "title",
        "source_ref",
        "sources",
        "lines",
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    }
)


class CuratedDohaError(RuntimeError):
    """Raised when curated doha inputs or artifacts violate the contract."""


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
        raise CuratedDohaError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedDohaError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedDohaError(message)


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
        raise CuratedDohaError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedDohaError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_dohas = raws["popular_doha"]
    raw_sha = _sha256_file(RAW_DOHAS_PATH)
    if raw_sha != RAW_DOHAS_SHA256:
        raise CuratedDohaError(
            "Raw popular dohas hash mismatch: "
            f"expected {RAW_DOHAS_SHA256}, got {raw_sha}"
        )
    if not isinstance(raw_dohas, dict):
        raise CuratedDohaError("Raw popular dohas must be a JSON object")
    if len(raw_dohas.get("records", [])) != EXPECTED_WORK_COUNT:
        raise CuratedDohaError("Raw popular dohas record count mismatch")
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
                "collection": "popular_doha",
                "path": "data/kabir/canonical/raw/popular_dohas.json",
                "sha256": raw_sha,
            }
        ],
    }
    return legacy, migration_map, raw_dohas, snapshot


def _raw_records_by_number(
    raw_dohas: Mapping[str, Any],
) -> dict[int, Mapping[str, Any]]:
    """Validate supplemental scope metadata and return raw records by number."""
    if not isinstance(raw_dohas, Mapping):
        raise CuratedDohaError("Raw popular dohas must be an object")
    if raw_dohas.get("collection") != "popular_doha":
        raise CuratedDohaError("Raw popular dohas collection mismatch")
    if raw_dohas.get("count") != EXPECTED_WORK_COUNT or raw_dohas.get(
        "main_count"
    ) != EXPECTED_WORK_COUNT:
        raise CuratedDohaError("Raw popular dohas count mismatch")
    if raw_dohas.get("main_line_count") != EXPECTED_MAIN_LINE_COUNT:
        raise CuratedDohaError("Raw popular dohas line count mismatch")
    if raw_dohas.get("scope") != EXPECTED_SCOPE:
        raise CuratedDohaError(
            "Raw popular dohas document must be marked supplemental_popular"
        )
    if raw_dohas.get("selection_note") != EXPECTED_SELECTION_NOTE:
        raise CuratedDohaError("Raw popular dohas selection note mismatch")
    records = raw_dohas.get("records")
    if not isinstance(records, list) or len(records) != EXPECTED_WORK_COUNT:
        raise CuratedDohaError("Raw popular dohas records must have 84 entries")
    by_number: dict[int, Mapping[str, Any]] = {}
    for record in records:
        if not isinstance(record, Mapping):
            raise CuratedDohaError("Raw popular doha record must be an object")
        order = record.get("order")
        number = record.get("doha_number")
        if (
            not isinstance(order, int)
            or isinstance(order, bool)
            or not 1 <= order <= EXPECTED_WORK_COUNT
        ):
            raise CuratedDohaError("Raw popular doha order must be 1..84")
        if number != order:
            raise CuratedDohaError(
                f"Raw popular doha order {order}: doha_number mismatch"
            )
        if order in by_number:
            raise CuratedDohaError(f"Duplicate raw popular doha order {order}")
        expected_id = f"popular_doha_{order}"
        if record.get("composition_id") != expected_id:
            raise CuratedDohaError(
                f"Raw popular doha {order}: composition_id mismatch"
            )
        if record.get("title") != f"दोहा {order}":
            raise CuratedDohaError(f"Raw popular doha {order}: title mismatch")
        expected_ref = f"{RAW_SOURCE_FILENAME}#{order}"
        if record.get("source_ref") != expected_ref:
            raise CuratedDohaError(
                f"Raw popular doha {order}: source_ref mismatch"
            )
        expected_sources = [
            {"collection": "popular_doha", "ref": expected_ref}
        ]
        if record.get("sources") != expected_sources:
            raise CuratedDohaError(
                f"Raw popular doha {order}: sources mismatch"
            )
        if record.get("scope") != EXPECTED_SCOPE:
            raise CuratedDohaError(
                f"Raw popular doha {order}: must be supplemental_popular"
            )
        if record.get("end_marker") is not None:
            raise CuratedDohaError(
                f"Raw popular doha {order}: unexpected end_marker"
            )
        if record.get("notes") != [] or record.get("variants") != []:
            raise CuratedDohaError(
                f"Raw popular doha {order}: unexpected notes/variants"
            )
        lines = record.get("lines")
        if (
            not isinstance(lines, list)
            or len(lines) != 2
            or any(
                not isinstance(line, str)
                or not line.strip()
                or "\n" in line
                for line in lines
            )
        ):
            raise CuratedDohaError(
                f"Raw popular doha {order}: expected two clean verse lines"
            )
        try:
            S.validate_composition(record, where=expected_id)
        except S.SchemaError as exc:
            raise CuratedDohaError(str(exc)) from exc
        by_number[order] = record
    if sorted(by_number) != list(range(1, EXPECTED_WORK_COUNT + 1)):
        raise CuratedDohaError("Raw popular doha orders must cover 1..84")
    return by_number


def _validate_migration_entry(
    migration_work: Mapping[str, Any],
    *,
    uid: str,
    raw_record: Mapping[str, Any],
) -> None:
    number = raw_record["doha_number"]
    if migration_work.get("legacy_uid") != uid:
        raise CuratedDohaError(f"{uid}: migration map legacy uid mismatch")
    if migration_work.get("legacy_id") != number:
        raise CuratedDohaError(f"{uid}: migration map legacy id mismatch")
    if migration_work.get("genre") != CURATED_GENRE:
        raise CuratedDohaError(f"{uid}: migration map genre mismatch")
    if migration_work.get("canonical_work_uid") != uid:
        raise CuratedDohaError(f"{uid}: migration map canonical uid mismatch")
    if migration_work.get("work_mapping_status") != "mapped_retained":
        raise CuratedDohaError(f"{uid}: migration work is not mapped_retained")
    if migration_work.get("work_metadata_status") != "retained_to_canonical_work":
        raise CuratedDohaError(f"{uid}: migration metadata is not retained")
    raw_lines = raw_record["lines"]
    _require(
        migration_work.get("legacy_line_count") == len(raw_lines)
        and migration_work.get("nonempty_line_count") == len(raw_lines)
        and migration_work.get("blank_line_count") == 0,
        f"{uid}: migration line-count metadata mismatch",
    )
    _require(
        migration_work.get("line_dispositions") == {
            "mapped_retained": len(raw_lines)
        },
        f"{uid}: migration line dispositions mismatch",
    )
    _require(
        migration_work.get("line_content_uses") == {
            "retained_active": len(raw_lines)
        },
        f"{uid}: migration line content uses mismatch",
    )
    _require(
        migration_work.get("line_match_methods") == {"exact": len(raw_lines)},
        f"{uid}: migration line match methods mismatch",
    )
    mapped_lines = migration_work.get("lines")
    if (
        not isinstance(mapped_lines, list)
        or len(mapped_lines) != len(raw_lines)
    ):
        raise CuratedDohaError(f"{uid}: migration line count mismatch")
    for index, line in enumerate(mapped_lines):
        if not isinstance(line, Mapping):
            raise CuratedDohaError(f"{uid}: migration line must be an object")
        expected_target = f"main:{raw_record['composition_id']}:{index}"
        if line.get("index") != index:
            raise CuratedDohaError(f"{uid}: migration line index mismatch")
        if line.get("content") != "present":
            raise CuratedDohaError(
                f"{uid} line {index}: migration content must be present"
            )
        if line.get("disposition") != "mapped_retained":
            raise CuratedDohaError(
                f"{uid} line {index}: migration disposition is not "
                "mapped_retained"
            )
        if line.get("content_use") != "retained_active":
            raise CuratedDohaError(
                f"{uid} line {index}: migration content is not retained active"
            )
        if line.get("match_method") != "exact":
            raise CuratedDohaError(
                f"{uid} line {index}: migration match method must be exact"
            )
        if line.get("targets") != [expected_target]:
            raise CuratedDohaError(
                f"{uid} line {index}: unexpected migration target "
                f"{line.get('targets')!r}"
            )
        if line.get("target_kinds") != ["main"]:
            raise CuratedDohaError(
                f"{uid} line {index}: migration target kinds must be main"
            )


def _legacy_line_arrays(
    legacy_work: Mapping[str, Any],
    raw_record: Mapping[str, Any],
    migration_work: Mapping[str, Any],
) -> dict[str, list[str]]:
    uid = str(legacy_work.get("uid", ""))
    if not uid:
        raise CuratedDohaError("Legacy doha work is missing uid")
    _validate_migration_entry(
        migration_work, uid=uid, raw_record=raw_record
    )
    raw_lines = raw_record["lines"]
    legacy_lines = legacy_work.get("lines")
    if legacy_lines != raw_lines:
        raise CuratedDohaError(
            f"{uid}: legacy and canonical raw lines differ"
        )
    line_count = len(raw_lines)
    glosses: dict[str, list[str]] = {}
    for field in ("hindi_gloss", "english_gloss"):
        value = legacy_work.get(field)
        if (
            not isinstance(value, list)
            or len(value) != line_count
            or any(
                not isinstance(item, str) or not item.strip()
                for item in value
            )
        ):
            raise CuratedDohaError(
                f"{uid}: invalid line-aligned legacy {field}"
            )
        glosses[field] = list(value)
    translations: dict[str, list[str]] = {}
    for field, mirror_field, target in (
        ("hindi_translation", "translation_hindi", "hindi_line_translations"),
        (
            "english_translation",
            "translation_english",
            "english_line_translations",
        ),
    ):
        whole = legacy_work.get(field)
        mirror = legacy_work.get(mirror_field)
        if not isinstance(whole, str) or not whole.strip():
            raise CuratedDohaError(f"{uid}: missing legacy {field}")
        if whole != mirror:
            raise CuratedDohaError(f"{uid}: legacy {field} mirror differs")
        rows = whole.split("\n")
        if len(rows) != line_count or any(not row.strip() for row in rows):
            raise CuratedDohaError(
                f"{uid}: {field} is not line-aligned to {line_count} lines"
            )
        if "\n".join(rows) != whole:
            raise CuratedDohaError(
                f"{uid}: {field} split is not reversible"
            )
        translations[target] = rows
    return {
        "hindi_gloss": glosses["hindi_gloss"],
        "english_gloss": glosses["english_gloss"],
        "hindi_line_translations": translations["hindi_line_translations"],
        "english_line_translations": translations["english_line_translations"],
    }


def _composition(
    raw_record: Mapping[str, Any],
    legacy_work: Mapping[str, Any],
    line_content: Mapping[str, Any],
) -> dict[str, Any]:
    return {
        "composition_id": raw_record["composition_id"],
        "order": raw_record["order"],
        "doha_number": raw_record["doha_number"],
        "scope": EXPECTED_SCOPE,
        "title": legacy_work["title"],
        "source_ref": raw_record["source_ref"],
        "sources": copy.deepcopy(raw_record["sources"]),
        "lines": list(raw_record["lines"]),
        "hindi_gloss": list(line_content["hindi_gloss"]),
        "english_gloss": list(line_content["english_gloss"]),
        "hindi_line_translations": list(
            line_content["hindi_line_translations"]
        ),
        "english_line_translations": list(
            line_content["english_line_translations"]
        ),
    }


def _build_works(
    legacy: Mapping[str, Any],
    migration_map: Mapping[str, Any],
    raw_dohas: Mapping[str, Any],
) -> list[dict[str, Any]]:
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if isinstance(record, Mapping)
        and record.get("genre") == CURATED_GENRE
    }
    _require(
        len(migration_works) == EXPECTED_WORK_COUNT,
        "migration map must contain 84 doha works",
    )
    raw_by_number = _raw_records_by_number(raw_dohas)
    works: list[dict[str, Any]] = []
    for number in range(1, EXPECTED_WORK_COUNT + 1):
        uid = f"kabir_doha_{number}"
        raw_record = raw_by_number[number]
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedDohaError(f"Missing legacy doha {uid}")
        if legacy_work.get("uid") != uid:
            raise CuratedDohaError(f"{uid}: legacy uid mismatch")
        if legacy_work.get("genre") != CURATED_GENRE:
            raise CuratedDohaError(f"{uid}: legacy genre mismatch")
        if legacy_work.get("id") != number:
            raise CuratedDohaError(f"{uid}: legacy id mismatch")
        if legacy_work.get("first_line") != raw_record["lines"][0]:
            raise CuratedDohaError(f"{uid}: legacy first_line mismatch")
        migration_work = migration_works.get(uid)
        if not isinstance(migration_work, Mapping):
            raise CuratedDohaError(
                f"{uid}: missing migration map work entry"
            )
        line_content = _legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        work: dict[str, Any] = {
            "uid": uid,
            "genre": CURATED_GENRE,
            "scope": EXPECTED_SCOPE,
            "canonical_order": number,
            "title": legacy_work["title"],
            "theme": legacy_work["theme"],
            "theme_en": legacy_work["theme_en"],
            "first_line": legacy_work["first_line"],
            "commentary": legacy_work["commentary"],
            "tags": list(legacy_work["tags"]),
            "content_origin": "legacy_migrated",
            "sources": copy.deepcopy(raw_record["sources"]),
            "lines": list(raw_record["lines"]),
            "compositions": [
                _composition(raw_record, legacy_work, line_content)
            ],
        }
        works.append(work)
    return works


def build_curated_dohas() -> dict[str, Any]:
    legacy, migration_map, raw_dohas, snapshot = (
        _load_and_verify_sources()
    )
    works = _build_works(legacy, migration_map, raw_dohas)
    document: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "scope": EXPECTED_SCOPE,
        "scope_label_hi": EXPECTED_SCOPE_LABEL_HI,
        "scope_label_en": EXPECTED_SCOPE_LABEL_EN,
        "selection_note": EXPECTED_SELECTION_NOTE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_dohas(
        document,
        raw_dohas=raw_dohas,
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
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": sum(len(work["lines"]) for work in works),
        "canonical_works": sum(
            1 for work in works if work.get("scope") == "canonical_core"
        ),
        "supplemental_popular_works": sum(
            1
            for work in works
            if work.get("scope") == "supplemental_popular"
        ),
        "migrated_legacy_works": sum(
            1
            for work in works
            if work.get("content_origin") == "legacy_migrated"
        ),
        "authored_new_works": sum(
            1
            for work in works
            if work.get("content_origin") == "new_authored"
        ),
        "notes": sum(
            len(composition.get("notes", []))
            for composition in compositions
        )
        + sum(len(work.get("notes", [])) for work in works),
        "variants": sum(
            len(composition.get("variants", []))
            for composition in compositions
        )
        + sum(len(work.get("variants", [])) for work in works),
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
        raise CuratedDohaError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN
        if lang == "en"
        else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedDohaError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedDohaError(
                f"{where}: English {field} contains Devanagari"
            )
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedDohaError(
                f"{where}: English {field} contains no Latin letters"
            )
    if field in (
        "hindi_gloss",
        "english_gloss",
    ) and AUDIT.has_circular_definition(text, lang, placeholder):
        raise CuratedDohaError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _validate_work_content(work: Mapping[str, Any]) -> None:
    uid = work["uid"]
    work_keys = set(work)
    missing_work_keys = WORK_REQUIRED_KEYS - work_keys
    unknown_work_keys = work_keys - WORK_REQUIRED_KEYS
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
        f"{uid}: genre must be doha",
    )
    _require(
        work.get("scope") == EXPECTED_SCOPE,
        f"{uid}: scope must be supplemental_popular",
    )
    _require(
        work.get("content_origin") == "legacy_migrated",
        f"{uid}: content_origin must be legacy_migrated",
    )
    for field in ("title", "theme", "theme_en", "first_line", "commentary"):
        if not isinstance(work.get(field), str) or not work[field].strip():
            raise CuratedDohaError(
                f"{uid}: {field} must be a non-empty string"
            )
    tags = work.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedDohaError(f"{uid}: tags must be a non-empty string list")
    for field in LINE_CONTENT_FIELDS:
        if field in work:
            raise CuratedDohaError(
                f"{uid}: line content must live on the composition, not the work"
            )
    if "notes" in work or "variants" in work:
        raise CuratedDohaError(
            f"{uid}: notes/variants must not be stored at work level"
        )
    compositions = work.get("compositions")
    if not isinstance(compositions, list) or len(compositions) != 1:
        raise CuratedDohaError(
            f"{uid}: exactly one composition is required for a doha"
        )
    composition = compositions[0]
    if not isinstance(composition, Mapping):
        raise CuratedDohaError(f"{uid}: composition must be an object")
    composition_keys = set(composition)
    missing_composition_keys = (
        COMPOSITION_REQUIRED_KEYS - composition_keys
    )
    unknown_composition_keys = (
        composition_keys - COMPOSITION_REQUIRED_KEYS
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
    _require(
        composition.get("scope") == EXPECTED_SCOPE,
        f"{uid}: composition scope must be supplemental_popular",
    )
    lines = composition.get("lines")
    if not isinstance(lines, list) or not lines:
        raise CuratedDohaError(
            f"{uid}: composition must have verse lines"
        )
    if work.get("lines") != lines:
        raise CuratedDohaError(
            f"{uid}: work lines and composition lines differ"
        )
    for field in LINE_CONTENT_FIELDS:
        values = composition.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedDohaError(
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
    raw_dohas: Mapping[str, Any] | None,
    legacy: Mapping[str, Any] | None,
    migration_map: Mapping[str, Any] | None,
) -> tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]:
    if raw_dohas is None:
        raw_sha = _sha256_file(RAW_DOHAS_PATH)
        _require(
            raw_sha == RAW_DOHAS_SHA256,
            "Raw popular dohas artifact hash mismatch",
        )
        raw_dohas = _load_json(RAW_DOHAS_PATH)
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
    if not isinstance(raw_dohas, Mapping) or not isinstance(
        raw_dohas.get("records"), list
    ):
        raise CuratedDohaError(
            "Raw popular dohas document must have records list"
        )
    if not isinstance(legacy, Mapping):
        raise CuratedDohaError("Legacy baseline must be a JSON object")
    if not isinstance(migration_map, Mapping):
        raise CuratedDohaError("Migration map must be a JSON object")
    return raw_dohas, legacy, migration_map


def validate_curated_dohas(
    document: Any,
    *,
    raw_dohas: Mapping[str, Any] | None = None,
    legacy: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedDohaError("Curated dohas document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "Curated dohas top-level keys mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "Unexpected curated dohas schema_version",
    )
    _require(
        document.get("generator") == GENERATOR,
        "Unexpected curated dohas generator",
    )
    _require(
        document.get("genre") == CURATED_GENRE,
        "Unexpected curated dohas genre",
    )
    _require(
        document.get("scope") == EXPECTED_SCOPE,
        "Curated dohas document scope must be supplemental_popular",
    )
    _require(
        document.get("scope_label_hi") == EXPECTED_SCOPE_LABEL_HI,
        "Curated dohas scope_label_hi mismatch",
    )
    _require(
        document.get("scope_label_en") == EXPECTED_SCOPE_LABEL_EN,
        "Curated dohas scope_label_en mismatch",
    )
    _require(
        document.get("selection_note") == EXPECTED_SELECTION_NOTE,
        "Curated dohas selection_note mismatch",
    )

    snapshot = document.get("source_snapshot")
    if not isinstance(snapshot, dict):
        raise CuratedDohaError("source_snapshot must be an object")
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
                "collection": "popular_doha",
                "path": "data/kabir/canonical/raw/popular_dohas.json",
                "sha256": RAW_DOHAS_SHA256,
            }
        ],
    }
    _require(snapshot == expected_snapshot, "source_snapshot mismatch")

    raw_dohas, legacy, migration_map = _load_validation_inputs(
        raw_dohas=raw_dohas,
        legacy=legacy,
        migration_map=migration_map,
    )
    raw_by_number = _raw_records_by_number(raw_dohas)
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if isinstance(record, Mapping)
        and record.get("genre") == CURATED_GENRE
    }
    _require(
        len(migration_works) == EXPECTED_WORK_COUNT,
        "Migration map must contain 84 doha works",
    )

    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedDohaError(str(exc)) from exc
    _require(
        len(works) == EXPECTED_WORK_COUNT,
        f"Curated dohas works count {len(works)} != {EXPECTED_WORK_COUNT}",
    )
    expected_uids = {
        f"kabir_doha_{number}"
        for number in range(1, EXPECTED_WORK_COUNT + 1)
    }
    actual_uids = {work["uid"] for work in works}
    _require(actual_uids == expected_uids, "Curated doha UID set mismatch")

    notes_total = 0
    variants_total = 0
    total_lines = 0
    canonical_works = 0
    supplemental_popular_works = 0
    migrated_count = 0
    for expected_order, work in enumerate(works, start=1):
        number = expected_order
        uid = f"kabir_doha_{number}"
        _require(
            work.get("canonical_order") == number,
            f"{uid}: canonical_order must match order 1..84",
        )
        _require(
            work.get("uid") == uid,
            f"{uid}: work order/UID mismatch",
        )
        _validate_work_content(work)
        raw_record = raw_by_number[number]
        _require(
            work.get("scope") == EXPECTED_SCOPE,
            f"{uid}: work scope differs from supplemental_popular",
        )
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedDohaError(f"{uid}: missing legacy baseline work")
        if (
            legacy_work.get("uid") != uid
            or legacy_work.get("genre") != CURATED_GENRE
            or legacy_work.get("id") != number
        ):
            raise CuratedDohaError(f"{uid}: legacy identity mismatch")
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
            raise CuratedDohaError(
                f"{uid}: missing migration map work entry"
            )
        expected_content = _legacy_line_arrays(
            legacy_work, raw_record, migration_work
        )
        composition = work["compositions"][0]
        _require(
            composition.get("composition_id")
            == raw_record["composition_id"],
            f"{uid}: composition_id mismatch",
        )
        _require(
            composition.get("order") == number,
            f"{uid}: composition order mismatch",
        )
        _require(
            composition.get("doha_number") == number,
            f"{uid}: composition doha_number mismatch",
        )
        _require(
            composition.get("scope") == EXPECTED_SCOPE,
            f"{uid}: composition scope mismatch",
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
            composition.get("lines") == raw_record["lines"],
            f"{uid}: composition lines differ from raw record",
        )
        for field in LINE_CONTENT_FIELDS:
            _require(
                composition.get(field) == expected_content[field],
                f"{uid}: {field} differs from legacy-derived aligned content",
            )
        _require(
            "notes" not in composition
            and "variants" not in composition
            and "attribution" not in composition,
            f"{uid}: unexpected composition notes/variants/attribution",
        )
        notes_total += len(composition.get("notes", []))
        variants_total += len(composition.get("variants", []))
        total_lines += len(work["lines"])
        if work["scope"] == "canonical_core":
            canonical_works += 1
        elif work["scope"] == EXPECTED_SCOPE:
            supplemental_popular_works += 1
        if work["content_origin"] == "legacy_migrated":
            migrated_count += 1

    _require(
        total_lines == EXPECTED_MAIN_LINE_COUNT,
        "Total line count mismatch",
    )
    _require(
        notes_total == EXPECTED_NOTE_COUNT,
        "Total note count mismatch",
    )
    _require(
        variants_total == EXPECTED_VARIANT_COUNT,
        "Total variant count mismatch",
    )
    _require(
        canonical_works == 0,
        "Popular dohas must remain outside canonical core counts",
    )
    _require(
        supplemental_popular_works == EXPECTED_WORK_COUNT,
        "Supplemental popular work count mismatch",
    )
    _require(
        migrated_count == EXPECTED_MIGRATED_WORK_COUNT,
        "Migrated legacy work count mismatch",
    )

    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedDohaError("summary must be an object")
    _require(
        tuple(summary.keys()) == SUMMARY_KEYS,
        "summary keys mismatch",
    )
    expected_summary = _build_summary(works)
    _require(summary == expected_summary, "summary counts mismatch")
    return document


def serialize_curated_dohas(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_dohas(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_dohas()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_dohas(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_dohas(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_dohas [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_dohas()
    serialized = serialize_curated_dohas(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated dohas: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated dohas: FAIL (committed popular_dohas.json is stale "
                "or differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated dohas: PASS --check "
            f"({summary['works']} works; {summary['main_lines']} lines; "
            f"{summary['canonical_works']} canonical; "
            f"{summary['supplemental_popular_works']} supplemental popular; "
            f"{summary['notes']} notes) -> {OUTPUT_PATH}"
        )
        return 0
    write_curated_dohas(document)
    summary = document["summary"]
    print(
        "Curated dohas: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; "
        f"{summary['canonical_works']} canonical; "
        f"{summary['supplemental_popular_works']} supplemental popular; "
        f"{summary['migrated_legacy_works']} migrated legacy; "
        f"{summary['notes']} notes) -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
