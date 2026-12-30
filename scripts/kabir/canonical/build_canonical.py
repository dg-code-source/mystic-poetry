# -*- coding: utf-8 -*-
"""Deterministic Phase 4.1 joined canonical dataset builder for Kabir Option A.

The builder joins the six curated source-of-truth documents in
``data/kabir/canonical/curated/`` with the immutable raw extraction
collections and the frozen reconciliation census into
``data/kabir/canonical/kabir_canonical.json``.

It verifies in one deterministic pass:

* pinned input snapshots for every curated, raw, and reconciliation input;
* deterministic ordering by genre (``schema.WORK_GENRES``), work
  ``canonical_order``, and composition ``order``;
* globally unique work UIDs and composition IDs, plus strictly ordered
  per-work composition orders and matching work/composition line
  concatenation;
* verbatim raw line, notes, variants, provenance, and attribution parity for
  every curated composition, while preserving raw source metadata that is not
  duplicated in curated records;
* frozen census counts (563 works / 1,746 compositions / 7,752 main lines /
  209 notes / 141 variants) and scope partitions against both ``schema.py``
  and ``reconciliation.json``;
* normalized per-work and per-composition ``scope``, ``sources``, ``notes``,
  ``variants``, and ``attribution`` fields, with schema validation; and
* metadata copied from reconciliation (scope labels/policy, published volume
  metadata, legacy UID compatibility) and curated selection notes.

Published data and Markdown content are never modified by this step.

Usage:
    python3 -m scripts.kabir.canonical.build_canonical
    python3 -m scripts.kabir.canonical.build_canonical --check
    python3 scripts/kabir/canonical/build_canonical.py --check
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

from scripts.kabir.canonical import schema as S  # noqa: E402

CURATED_DIR = ROOT / "data" / "kabir" / "canonical" / "curated"
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"
RECONCILIATION_PATH = ROOT / "data" / "kabir" / "canonical" / "reconciliation.json"
OUTPUT_PATH = ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"

SCHEMA_VERSION = S.SCHEMA_VERSION
GENERATOR = "scripts.kabir.canonical.build_canonical"
DATASET_NAME = "kabir_canonical"

POET = "sant-kabir"
POET_NAME = "संत कबीर दास"
GENRE_LABELS = {
    "shabad": "शब्द",
    "salok": "सलोक",
    "doha": "दोहा",
    "ramaini": "रमैणी",
    "sakhi": "साखी अंग",
    "pad": "पद राग",
}
CONTENT_ORIGINS = ("legacy_migrated", "new_authored")
ALLOWED_CONTENT_ORIGINS = frozenset(CONTENT_ORIGINS)

CURATED_FILES = (
    ("shabad", "shabads.json"),
    ("salok", "saloks.json"),
    ("doha", "popular_dohas.json"),
    ("ramaini", "ramainis.json"),
    ("sakhi", "sakhis.json"),
    ("pad", "pads.json"),
)
RAW_FILES = (
    "sggs_shabads.json",
    "sggs_saloks.json",
    "granthavali_pads.json",
    "granthavali_sakhis.json",
    "granthavali_ramainis.json",
    "pad_parishisht.json",
    "sakhi_parishisht.json",
    "popular_dohas.json",
)
EXPECTED_RAW_COLLECTIONS = {
    "sggs_shabads.json": "sggs_shabad",
    "sggs_saloks.json": "sggs_salok",
    "granthavali_pads.json": "gv_pad",
    "granthavali_sakhis.json": "gv_sakhi",
    "granthavali_ramainis.json": "gv_ramaini",
    "pad_parishisht.json": "pad_parishisht",
    "sakhi_parishisht.json": "sakhi_parishisht",
    "popular_dohas.json": "popular_doha",
}
GENRE_RAW_FILES = {
    "shabad": ("sggs_shabads.json",),
    "salok": ("sggs_saloks.json",),
    "doha": ("popular_dohas.json",),
    "ramaini": ("granthavali_ramainis.json",),
    "sakhi": ("granthavali_sakhis.json",),
    "pad": ("granthavali_pads.json", "pad_parishisht.json"),
}
LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
LINE_SUMMARY_KEYS = {
    "hindi_gloss": "hindi_gloss_lines",
    "english_gloss": "english_gloss_lines",
    "hindi_line_translations": "hindi_line_translation_lines",
    "english_line_translations": "english_line_translation_lines",
}
WORK_REQUIRED_STRINGS = (
    "uid",
    "genre",
    "scope",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "commentary",
    "content_origin",
)
WORK_OPTIONAL_STRINGS = (
    "hindi_translation",
    "english_translation",
)
COMPOSITION_REQUIRED_STRINGS = (
    "composition_id",
    "title",
    "source_ref",
)

REQUIRED_WORK_FIELDS = (
    "uid",
    "id",
    "poet",
    "poet_name",
    "genre",
    "genre_label",
    "scope",
    "canonical_order",
    "content_origin",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "commentary",
    "tags",
    "sources",
    "notes",
    "variants",
    "attribution",
    "lines",
    "compositions",
)
REQUIRED_COMPOSITION_FIELDS = (
    "composition_id",
    "order",
    "scope",
    "title",
    "source_ref",
    "sources",
    "lines",
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
    "notes",
    "variants",
    "attribution",
)
METADATA_KEYS = (
    "poet",
    "poet_name",
    "genre_labels",
    "scope_policy",
    "scope_labels",
    "published_volumes",
    "legacy_uid_compatibility",
    "selection_notes",
    "raw_accounting",
)
TOP_LEVEL_KEYS = (
    "schema_version",
    "generator",
    "dataset",
    "source_snapshot",
    "metadata",
    "summary",
    "works",
)

# Canonical output key ordering (any extra keys are appended alphabetically).
WORK_KEY_ORDER = (
    "uid",
    "id",
    "poet",
    "poet_name",
    "genre",
    "genre_label",
    "scope",
    "canonical_order",
    "content_origin",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "commentary",
    "tags",
    "sources",
    "editorial_frontmatter",
    "legacy_uids",
    "notes",
    "variants",
    "attribution",
    "lines",
    "compositions",
)
COMPOSITION_KEY_ORDER = (
    "composition_id",
    "order",
    "scope",
    "title",
    "source_ref",
    "sources",
    "raag_key",
    "raag_index",
    "raag_title",
    "pad_number",
    "ang_key",
    "ang_index",
    "ang_title",
    "sakhi_number",
    "ramaini_key",
    "ramaini_index",
    "ramaini_title",
    "end_marker",
    "doha_number",
    "shabad_number",
    "source_number",
    "salok_number",
    "supplement_number",
    "canonical",
    "section",
    "author",
    "lines",
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
    "source_headings",
    "source_heading_glosses",
    "notes",
    "variants",
    "attribution",
    "theme",
    "theme_en",
    "commentary",
)


class CanonicalBuildError(ValueError):
    """Raised when inputs cannot form a valid canonical dataset."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CanonicalBuildError(message)


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_sha256(value: Any) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(char in "0123456789abcdef" for char in value)
    )


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _relative_path(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def load_inputs() -> tuple[
    dict[str, dict[str, Any]],
    dict[str, dict[str, Any]],
    dict[str, Any],
    dict[str, Any],
]:
    curated: dict[str, dict[str, Any]] = {}
    curated_snapshot = []
    for genre, filename in CURATED_FILES:
        path = CURATED_DIR / filename
        _require(path.is_file(), f"missing curated input {path}")
        curated[genre] = _load_json(path)
        curated_snapshot.append(
            {
                "genre": genre,
                "path": _relative_path(path),
                "sha256": _sha256_file(path),
            }
        )

    raw: dict[str, dict[str, Any]] = {}
    raw_snapshot = []
    for filename in RAW_FILES:
        path = RAW_DIR / filename
        _require(path.is_file(), f"missing raw input {path}")
        document = _load_json(path)
        raw[filename] = document
        raw_snapshot.append(
            {
                "file": filename,
                "collection": document.get("collection"),
                "path": _relative_path(path),
                "sha256": _sha256_file(path),
            }
        )

    _require(
        RECONCILIATION_PATH.is_file(),
        f"missing reconciliation input {RECONCILIATION_PATH}",
    )
    reconciliation = _load_json(RECONCILIATION_PATH)
    snapshot = {
        "curated": curated_snapshot,
        "raw": raw_snapshot,
        "reconciliation": {
            "path": _relative_path(RECONCILIATION_PATH),
            "sha256": _sha256_file(RECONCILIATION_PATH),
        },
    }
    return curated, raw, reconciliation, snapshot


def _ordered_dict(
    source: Mapping[str, Any], key_order: Sequence[str]
) -> dict[str, Any]:
    ordered: dict[str, Any] = {}
    for key in key_order:
        if key in source:
            ordered[key] = source[key]
    for key in sorted(k for k in source if k not in ordered):
        ordered[key] = source[key]
    return ordered


def _parse_work_id(uid: str, genre: str) -> int:
    prefix = f"kabir_{genre}_"
    _require(
        uid.startswith(prefix) and uid[len(prefix) :].isdigit(),
        f"work uid {uid!r} does not match genre {genre!r}",
    )
    value = int(uid[len(prefix) :])
    _require(value >= 1, f"work uid {uid!r} has invalid numeric id")
    return value


def _validate_text_field(value: Any, where: str) -> None:
    _require(_is_nonempty_str(value), f"{where} must be a non-empty string")


def _validate_string_list(
    value: Any, where: str, *, nonempty: bool = False
) -> None:
    _require(isinstance(value, list), f"{where} must be a list")
    if nonempty:
        _require(bool(value), f"{where} must not be empty")
    for index, item in enumerate(value):
        _require(
            _is_nonempty_str(item),
            f"{where}[{index}] must be a non-empty string",
        )


def _validate_raw_documents(
    raw: Mapping[str, Mapping[str, Any]],
) -> tuple[
    dict[str, tuple[str, str, Mapping[str, Any]]],
    dict[str, dict[str, int]],
    dict[str, int],
]:
    _require(
        isinstance(raw, Mapping),
        "raw inputs must be a mapping of filename to document",
    )
    raw_index: dict[str, tuple[str, str, Mapping[str, Any]]] = {}
    by_collection: dict[str, dict[str, int]] = {
        collection: {
            "records": 0,
            "main_lines": 0,
            "notes": 0,
            "variants": 0,
        }
        for collection in EXPECTED_RAW_COLLECTIONS.values()
    }
    total = {"records": 0, "main_lines": 0, "notes": 0, "variants": 0}
    for filename in RAW_FILES:
        document = raw.get(filename)
        _require(
            isinstance(document, Mapping),
            f"raw document {filename!r} must be an object",
        )
        expected_collection = EXPECTED_RAW_COLLECTIONS[filename]
        collection = document.get("collection")
        _require(
            collection == expected_collection,
            f"raw document {filename!r} collection {collection!r} != "
            f"{expected_collection!r}",
        )
        records = document.get("records")
        _require(isinstance(records, list), f"raw {filename!r} records must be a list")
        _require(
            document.get("count") == len(records),
            f"raw {filename!r} count does not match its records length",
        )
        for record in records:
            _require(
                isinstance(record, Mapping),
                f"raw record in {filename!r} must be an object",
            )
            composition_id = record.get("composition_id")
            _require(
                _is_nonempty_str(composition_id),
                f"raw record in {filename!r} has invalid composition_id",
            )
            _require(
                composition_id not in raw_index,
                f"duplicate raw composition_id {composition_id!r}",
            )
            lines = record.get("lines")
            _require(
                isinstance(lines, list) and bool(lines),
                f"raw record {composition_id!r} lines must be a non-empty list",
            )
            _validate_string_list(
                lines, f"raw record {composition_id!r} lines", nonempty=True
            )
            notes = record.get("notes", [])
            variants = record.get("variants", [])
            _require(
                isinstance(notes, list),
                f"raw record {composition_id!r} notes must be a list",
            )
            _require(
                isinstance(variants, list),
                f"raw record {composition_id!r} variants must be a list",
            )
            raw_index[composition_id] = (filename, expected_collection, record)
            bucket = by_collection[expected_collection]
            bucket["records"] += 1
            bucket["main_lines"] += len(lines)
            bucket["notes"] += len(notes)
            bucket["variants"] += len(variants)
            total["records"] += 1
            total["main_lines"] += len(lines)
            total["notes"] += len(notes)
            total["variants"] += len(variants)
    return raw_index, by_collection, total


def _expected_raw_filename(
    genre: str,
    composition: Mapping[str, Any],
    work_scope: str,
) -> str:
    if genre == "pad":
        if "raag_key" in composition:
            return "granthavali_pads.json"
        if work_scope == "parishisht_unique":
            return "pad_parishisht.json"
        raise CanonicalBuildError(
            f"pad composition {composition.get('composition_id')!r} has no "
            "raag_key and is not in a parishisht_unique work"
        )
    candidates = GENRE_RAW_FILES[genre]
    _require(
        len(candidates) == 1,
        f"genre {genre!r} requires disambiguation for raw source lookup",
    )
    return candidates[0]


def _validate_attribution_value(
    attribution: Any, where: str
) -> dict[str, Any] | None:
    if attribution is None:
        return None
    try:
        return S.validate_attribution(attribution, where=where)
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc


def _normalize_work(
    work: Any,
    genre: str,
    *,
    raw_index: Mapping[str, tuple[str, str, Mapping[str, Any]]],
    seen_work_uids: set[str],
    seen_composition_ids: set[str],
) -> dict[str, Any]:
    _require(isinstance(work, Mapping), f"{genre} work must be an object")
    for field in WORK_REQUIRED_STRINGS:
        _validate_text_field(
            work.get(field), f"{genre} work field {field!r}"
        )
    uid = work["uid"]
    _require(uid.startswith("kabir_"), f"work uid {uid!r} must start with 'kabir_'")
    _require(uid not in seen_work_uids, f"duplicate work uid {uid!r}")
    seen_work_uids.add(uid)
    work_id = _parse_work_id(uid, genre)
    _require(
        work["genre"] == genre,
        f"work {uid!r} genre {work['genre']!r} does not match {genre!r}",
    )
    scope = work["scope"]
    _require(scope in S.SCOPES, f"work {uid!r} has invalid scope {scope!r}")
    origin = work["content_origin"]
    _require(
        origin in ALLOWED_CONTENT_ORIGINS,
        f"work {uid!r} has invalid content_origin {origin!r}",
    )
    canonical_order = work.get("canonical_order")
    _require(
        isinstance(canonical_order, int)
        and not isinstance(canonical_order, bool)
        and canonical_order >= 1,
        f"work {uid!r} canonical_order must be a positive integer",
    )
    for optional in WORK_OPTIONAL_STRINGS:
        if optional in work:
            _validate_text_field(
                work[optional], f"work {uid!r} field {optional!r}"
            )
    tags = work.get("tags")
    _validate_string_list(tags, f"work {uid!r} tags", nonempty=True)
    sources = work.get("sources")
    try:
        S.validate_sources(sources, where=f"work[{uid}].sources")
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    _require(bool(sources), f"work {uid!r} sources must not be empty")
    work_lines = work.get("lines")
    _validate_string_list(work_lines, f"work {uid!r} lines", nonempty=True)

    if "editorial_frontmatter" in work:
        _require(
            isinstance(work["editorial_frontmatter"], list),
            f"work {uid!r} editorial_frontmatter must be a list",
        )
        for index, entry in enumerate(work["editorial_frontmatter"]):
            _require(
                isinstance(entry, Mapping),
                f"work {uid!r} editorial_frontmatter[{index}] must be an object",
            )
            _validate_text_field(
                entry.get("text"),
                f"work {uid!r} editorial_frontmatter[{index}].text",
            )

    work_notes = work.get("notes", [])
    work_variants = work.get("variants", [])
    try:
        S.validate_notes(work_notes, where=f"work[{uid}]")
        S.validate_variants(work_variants, where=f"work[{uid}]")
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    work_attribution = _validate_attribution_value(
        work.get("attribution"), f"work[{uid}].attribution"
    )

    compositions = work.get("compositions")
    _require(
        isinstance(compositions, list) and bool(compositions),
        f"work {uid!r} must contain at least one composition",
    )
    for index, composition in enumerate(compositions):
        _require(
            isinstance(composition, Mapping),
            f"work {uid!r} composition[{index}] must be an object",
        )
        _require(
            _is_positive_int(composition.get("order")),
            f"work {uid!r} composition[{index}] order must be a positive integer",
        )
    ordered_compositions = sorted(
        compositions, key=lambda comp: comp["order"]
    )
    ordered_orders = [comp["order"] for comp in ordered_compositions]
    _require(
        len(set(ordered_orders)) == len(ordered_orders),
        f"work {uid!r} has duplicate composition orders",
    )
    normalized_compositions = []
    expected_lines: list[str] = []
    expected_sources: list[dict[str, Any]] = []
    for composition in ordered_compositions:
        comp_out = _normalize_composition(
            composition,
            genre=genre,
            work_uid=uid,
            work_scope=scope,
            work_attribution=work_attribution,
            raw_index=raw_index,
            seen_composition_ids=seen_composition_ids,
        )
        normalized_compositions.append(comp_out)
        expected_lines.extend(comp_out["lines"])
        for source in comp_out["sources"]:
            if source not in expected_sources:
                expected_sources.append(source)
    _require(
        list(work_lines) == expected_lines,
        f"work {uid!r} lines do not equal concatenated composition lines",
    )
    _require(
        list(sources) == expected_sources,
        f"work {uid!r} sources do not aggregate its composition provenance",
    )

    normalized: dict[str, Any] = {
        "uid": uid,
        "id": work_id,
        "poet": POET,
        "poet_name": POET_NAME,
        "genre": genre,
        "genre_label": GENRE_LABELS[genre],
        "scope": scope,
        "canonical_order": canonical_order,
        "content_origin": origin,
        "title": work["title"],
        "theme": work["theme"],
        "theme_en": work["theme_en"],
        "first_line": work["first_line"],
    }
    for optional in WORK_OPTIONAL_STRINGS:
        if optional in work:
            normalized[optional] = work[optional]
    normalized.update(
        {
            "commentary": work["commentary"],
            "tags": copy.deepcopy(tags),
            "sources": copy.deepcopy(sources),
            "notes": copy.deepcopy(work_notes),
            "variants": copy.deepcopy(work_variants),
            "attribution": copy.deepcopy(work_attribution),
            "lines": copy.deepcopy(work_lines),
            "compositions": normalized_compositions,
        }
    )
    for optional in ("editorial_frontmatter", "legacy_uids"):
        if optional in work:
            normalized[optional] = copy.deepcopy(work[optional])
    for key in sorted(k for k in work if k not in normalized):
        normalized[key] = copy.deepcopy(work[key])
    normalized = _ordered_dict(normalized, WORK_KEY_ORDER)

    try:
        S.validate_work(normalized, where=f"work[{uid}]")
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    return normalized


def _is_positive_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _normalize_composition(
    composition: Any,
    *,
    genre: str,
    work_uid: str,
    work_scope: str,
    work_attribution: Mapping[str, Any] | None,
    raw_index: Mapping[str, tuple[str, str, Mapping[str, Any]]],
    seen_composition_ids: set[str],
) -> dict[str, Any]:
    _require(
        isinstance(composition, Mapping),
        f"work {work_uid!r} composition must be an object",
    )
    for field in COMPOSITION_REQUIRED_STRINGS:
        _validate_text_field(
            composition.get(field),
            f"work {work_uid!r} composition field {field!r}",
        )
    composition_id = composition["composition_id"]
    _require(
        composition_id not in seen_composition_ids,
        f"duplicate composition_id {composition_id!r}",
    )
    seen_composition_ids.add(composition_id)
    order = composition.get("order")
    _require(
        _is_positive_int(order),
        f"composition {composition_id!r} order must be a positive integer",
    )
    comp_scope = composition.get("scope", work_scope)
    _require(
        comp_scope in S.SCOPES,
        f"composition {composition_id!r} has invalid scope {comp_scope!r}",
    )
    _require(
        comp_scope == work_scope,
        f"composition {composition_id!r} scope {comp_scope!r} does not match "
        f"work scope {work_scope!r}",
    )
    sources = composition.get("sources")
    try:
        S.validate_sources(
            sources, where=f"composition[{composition_id}].sources"
        )
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    _require(
        bool(sources),
        f"composition {composition_id!r} sources must not be empty",
    )
    lines = composition.get("lines")
    _validate_string_list(
        lines, f"composition {composition_id!r} lines", nonempty=True
    )
    for field in LINE_CONTENT_FIELDS:
        values = composition.get(field)
        _require(
            isinstance(values, list) and len(values) == len(lines),
            f"composition {composition_id!r} field {field!r} must align with "
            f"{len(lines)} lines",
        )
        for index, value in enumerate(values):
            _require(
                _is_nonempty_str(value),
                f"composition {composition_id!r} {field}[{index}] must be a "
                "non-empty string",
            )

    raw_filename = _expected_raw_filename(genre, composition, work_scope)
    raw_entry = raw_index.get(composition_id)
    _require(
        raw_entry is not None,
        f"composition {composition_id!r} has no raw source record",
    )
    raw_doc_filename, _raw_collection, raw_record = raw_entry
    _require(
        raw_doc_filename == raw_filename,
        f"composition {composition_id!r} raw source file "
        f"{raw_doc_filename!r} != expected {raw_filename!r}",
    )
    _require(
        raw_record.get("lines") == lines,
        f"composition {composition_id!r} lines differ from raw lines",
    )
    raw_notes = raw_record.get("notes", [])
    raw_variants = raw_record.get("variants", [])
    raw_sources = raw_record.get("sources")
    _require(
        raw_sources is not None and raw_sources == sources,
        f"composition {composition_id!r} sources differ from raw provenance",
    )
    _require(
        raw_record.get("composition_id") == composition_id,
        f"raw record id mismatch for {composition_id!r}",
    )
    # Curated records may refine the display ``title`` (for example popular
    # dohas), but all other shared raw metadata must agree verbatim.
    for key in sorted(set(composition).intersection(raw_record)):
        if key == "title":
            continue
        _require(
            composition[key] == raw_record[key],
            f"composition {composition_id!r} field {key!r} differs from raw",
        )

    notes = composition.get("notes", [])
    variants = composition.get("variants", [])
    _require(
        notes == raw_notes,
        f"composition {composition_id!r} notes differ from raw notes",
    )
    _require(
        variants == raw_variants,
        f"composition {composition_id!r} variants differ from raw variants",
    )
    try:
        S.validate_notes(notes, where=f"composition[{composition_id}]")
        S.validate_variants(variants, where=f"composition[{composition_id}]")
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc

    comp_attribution_raw = composition.get("attribution")
    if (
        work_attribution is not None
        and comp_attribution_raw is not None
        and comp_attribution_raw != work_attribution
    ):
        raise CanonicalBuildError(
            f"composition {composition_id!r} attribution differs from work "
            "attribution"
        )
    attribution_candidate = (
        comp_attribution_raw
        if comp_attribution_raw is not None
        else work_attribution
    )
    if "attribution" in raw_record and raw_record["attribution"] is not None:
        if (
            attribution_candidate is not None
            and raw_record["attribution"] != attribution_candidate
        ):
            raise CanonicalBuildError(
                f"composition {composition_id!r} attribution differs from raw "
                "attribution"
            )
        if attribution_candidate is None:
            attribution_candidate = raw_record["attribution"]
    attribution = _validate_attribution_value(
        attribution_candidate, f"composition[{composition_id}].attribution"
    )
    if attribution is not None and work_attribution is None:
        raise CanonicalBuildError(
            f"composition {composition_id!r} carries attribution but work "
            f"{work_uid!r} does not"
        )

    normalized: dict[str, Any] = copy.deepcopy(dict(composition))
    normalized["composition_id"] = composition_id
    normalized["order"] = order
    normalized["scope"] = work_scope
    normalized["title"] = composition["title"]
    normalized["source_ref"] = composition["source_ref"]
    normalized["sources"] = copy.deepcopy(sources)
    normalized["lines"] = copy.deepcopy(lines)
    for field in LINE_CONTENT_FIELDS:
        normalized[field] = copy.deepcopy(composition[field])
    normalized["notes"] = copy.deepcopy(notes)
    normalized["variants"] = copy.deepcopy(variants)
    normalized["attribution"] = copy.deepcopy(attribution)
    # Preserve source metadata from raw extraction that curated content does
    # not already carry (never overwriting curated fields).
    for key in sorted(raw_record):
        if key not in normalized:
            normalized[key] = copy.deepcopy(raw_record[key])
    normalized = _ordered_dict(normalized, COMPOSITION_KEY_ORDER)

    try:
        S.validate_composition(
            normalized, where=f"composition[{composition_id}]"
        )
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    return normalized


def _validate_curated_summary(
    document: Mapping[str, Any],
    genre: str,
    works: Sequence[Mapping[str, Any]],
) -> None:
    summary = document.get("summary")
    _require(
        isinstance(summary, Mapping),
        f"curated {genre!r} summary must be an object",
    )
    compositions = [
        comp for work in works for comp in work["compositions"]
    ]
    main_lines = sum(len(comp["lines"]) for comp in compositions)
    notes = sum(len(work["notes"]) for work in works) + sum(
        len(comp["notes"]) for comp in compositions
    )
    variants = sum(len(work["variants"]) for work in works) + sum(
        len(comp["variants"]) for comp in compositions
    )
    expected: dict[str, int] = {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": main_lines,
        "notes": notes,
        "variants": variants,
    }
    for field in LINE_CONTENT_FIELDS:
        expected[LINE_SUMMARY_KEYS[field]] = main_lines
    origin_counts = {origin: 0 for origin in CONTENT_ORIGINS}
    for work in works:
        origin_counts[work["content_origin"]] += 1
    expected["authored_new_works"] = origin_counts["new_authored"]
    expected["migrated_legacy_works"] = origin_counts["legacy_migrated"]
    expected["editorial_frontmatter_entries"] = sum(
        len(work.get("editorial_frontmatter", [])) for work in works
    )
    scope_counts = {scope: 0 for scope in S.SCOPES}
    for work in works:
        scope_counts[work["scope"]] += 1
    expected["canonical_works"] = scope_counts["canonical_core"]
    expected["supplemental_works"] = scope_counts["supplemental_sggs_appendix"]
    expected["supplemental_popular_works"] = scope_counts["supplemental_popular"]
    expected["parishisht_unique_works"] = scope_counts["parishisht_unique"]
    expected["attributed_works"] = sum(
        1 for work in works if work["attribution"] is not None
    )
    expected["source_headings"] = sum(
        len(comp.get("source_headings", [])) for comp in compositions
    )
    expected["content_complete_compositions"] = len(compositions)
    expected["pending_content_compositions"] = 0

    for key, value in expected.items():
        if key not in summary:
            if key in {
                "works",
                "compositions",
                "main_lines",
                "notes",
                "variants",
                "hindi_gloss_lines",
                "english_gloss_lines",
                "hindi_line_translation_lines",
                "english_line_translation_lines",
            }:
                raise CanonicalBuildError(
                    f"curated {genre!r} summary is missing required key {key!r}"
                )
            continue
        _require(
            summary[key] == value,
            f"curated {genre!r} summary[{key!r}]={summary[key]!r} != "
            f"{value!r}",
        )


def _validate_snapshot(snapshot: Any) -> dict[str, Any]:
    _require(isinstance(snapshot, Mapping), "source_snapshot must be an object")
    _require(
        set(snapshot) == {"curated", "raw", "reconciliation"},
        "source_snapshot must contain curated, raw, and reconciliation",
    )
    curated = snapshot.get("curated")
    raw = snapshot.get("raw")
    reconciliation = snapshot.get("reconciliation")
    _require(isinstance(curated, list), "source_snapshot.curated must be a list")
    _require(isinstance(raw, list), "source_snapshot.raw must be a list")
    _require(
        len(curated) == len(CURATED_FILES),
        "source_snapshot.curated must pin six curated inputs",
    )
    _require(
        len(raw) == len(RAW_FILES),
        "source_snapshot.raw must pin eight raw inputs",
    )
    for entry, (genre, filename) in zip(curated, CURATED_FILES):
        _require(
            isinstance(entry, Mapping)
            and set(entry) == {"genre", "path", "sha256"},
            "invalid curated source_snapshot entry",
        )
        _require(
            entry.get("genre") == genre,
            "curated source_snapshot genre/order mismatch",
        )
        _require(
            entry.get("path") == f"data/kabir/canonical/curated/{filename}",
            f"curated source_snapshot path mismatch for {genre!r}",
        )
        _require(
            _is_sha256(entry.get("sha256")),
            f"invalid curated source_snapshot sha256 for {genre!r}",
        )
    for entry, filename in zip(raw, RAW_FILES):
        _require(
            isinstance(entry, Mapping)
            and set(entry) == {"file", "collection", "path", "sha256"},
            "invalid raw source_snapshot entry",
        )
        _require(
            entry.get("file") == filename,
            "raw source_snapshot file/order mismatch",
        )
        _require(
            entry.get("collection") == EXPECTED_RAW_COLLECTIONS[filename],
            f"raw source_snapshot collection mismatch for {filename!r}",
        )
        _require(
            entry.get("path") == f"data/kabir/canonical/raw/{filename}",
            f"raw source_snapshot path mismatch for {filename!r}",
        )
        _require(
            _is_sha256(entry.get("sha256")),
            f"invalid raw source_snapshot sha256 for {filename!r}",
        )
    _require(
        isinstance(reconciliation, Mapping)
        and set(reconciliation) == {"path", "sha256"},
        "invalid reconciliation source_snapshot entry",
    )
    _require(
        reconciliation.get("path") == "data/kabir/canonical/reconciliation.json",
        "reconciliation source_snapshot path mismatch",
    )
    _require(
        _is_sha256(reconciliation.get("sha256")),
        "invalid reconciliation source_snapshot sha256",
    )
    return copy.deepcopy(dict(snapshot))


def _validate_census_against_summary(
    reconciliation: Mapping[str, Any],
    summary: Mapping[str, Any],
    *,
    genre_scope_summary: Mapping[str, Any],
) -> None:
    census = reconciliation.get("census")
    _require(isinstance(census, Mapping), "reconciliation census must be an object")
    manifest = census.get("manifest")
    _require(
        isinstance(manifest, Mapping),
        "reconciliation census.manifest must be an object",
    )
    _require(
        manifest.get("work_total") == summary["works"],
        "reconciliation work_total disagrees with built works",
    )
    _require(
        manifest.get("work_counts_by_genre") == summary["works_by_genre"],
        "reconciliation work_counts_by_genre disagrees with built works",
    )
    _require(
        manifest.get("work_counts_by_scope") == summary["works_by_scope"],
        "reconciliation work_counts_by_scope disagrees with built works",
    )
    _require(
        manifest.get("composition_total") == summary["compositions"],
        "reconciliation composition_total disagrees with built compositions",
    )
    _require(
        manifest.get("composition_counts_by_genre")
        == summary["compositions_by_genre"],
        "reconciliation composition_counts_by_genre disagrees",
    )
    _require(
        manifest.get("composition_counts_by_scope")
        == summary["compositions_by_scope"],
        "reconciliation composition_counts_by_scope disagrees",
    )
    _require(
        manifest.get("main_line_total") == summary["main_lines"],
        "reconciliation main_line_total disagrees",
    )
    _require(
        manifest.get("main_line_counts_by_genre")
        == summary["main_lines_by_genre"],
        "reconciliation main_line_counts_by_genre disagrees",
    )
    _require(
        manifest.get("main_line_counts_by_scope")
        == summary["main_lines_by_scope"],
        "reconciliation main_line_counts_by_scope disagrees",
    )
    _require(
        manifest.get("note_total") == summary["notes"],
        "reconciliation note_total disagrees",
    )
    _require(
        manifest.get("note_counts_by_genre") == summary["notes_by_genre"],
        "reconciliation note_counts_by_genre disagrees",
    )
    _require(
        manifest.get("variant_total") == summary["variants"],
        "reconciliation variant_total disagrees",
    )
    _require(
        manifest.get("variant_counts_by_genre") == summary["variants_by_genre"],
        "reconciliation variant_counts_by_genre disagrees",
    )

    scope_policy = census.get("scope_policy")
    scope_labels = census.get("scope_labels")
    _require(
        isinstance(scope_policy, Mapping)
        and all(_is_nonempty_str(scope_policy.get(scope)) for scope in S.SCOPES),
        "reconciliation scope_policy must describe all scopes",
    )
    _require(
        isinstance(scope_labels, Mapping)
        and all(
            isinstance(scope_labels.get(scope), Mapping)
            and _is_nonempty_str(scope_labels[scope].get("title_hi"))
            and _is_nonempty_str(scope_labels[scope].get("title_en"))
            for scope in S.SCOPES
            if scope != "canonical_core"
        ),
        "reconciliation scope_labels must describe supplemental scopes",
    )

    volumes = census.get("published_volumes")
    _require(
        isinstance(volumes, list) and len(volumes) == len(S.WORK_GENRES),
        "reconciliation published_volumes must cover six volumes",
    )
    volume_genres = [
        volume.get("genre")
        for volume in volumes
        if isinstance(volume, Mapping)
    ]
    _require(
        volume_genres == list(S.WORK_GENRES),
        "reconciliation published_volumes genre order mismatch",
    )
    for volume in volumes:
        genre = volume["genre"]
        _require(
            volume.get("work_count") == summary["works_by_genre"][genre],
            f"published volume {genre!r} work_count disagrees",
        )
        _require(
            volume.get("composition_count")
            == summary["compositions_by_genre"][genre],
            f"published volume {genre!r} composition_count disagrees",
        )
        _require(
            volume.get("main_line_count") == summary["main_lines_by_genre"][genre],
            f"published volume {genre!r} main_line_count disagrees",
        )
        _require(
            volume.get("note_count") == summary["notes_by_genre"][genre],
            f"published volume {genre!r} note_count disagrees",
        )
        _require(
            volume.get("variant_count") == summary["variants_by_genre"][genre],
            f"published volume {genre!r} variant_count disagrees",
        )
        _require(
            volume.get("work_counts_by_scope")
            == {
                scope: count
                for scope, count in genre_scope_summary["works"][genre].items()
                if count
            },
            f"published volume {genre!r} work_counts_by_scope disagrees",
        )
        _require(
            volume.get("composition_counts_by_scope")
            == {
                scope: count
                for scope, count in genre_scope_summary["compositions"][
                    genre
                ].items()
                if count
            },
            f"published volume {genre!r} composition_counts_by_scope disagrees",
        )


def _validate_frozen_summary(
    summary: Mapping[str, Any],
    genre_scope_summary: Mapping[str, Any],
) -> None:
    _require(
        summary["works"] == S.TARGET_READER_WORK_TOTAL,
        "built work total does not match frozen target",
    )
    _require(
        summary["compositions"] == S.TARGET_READER_COMPOSITION_TOTAL,
        "built composition total does not match frozen target",
    )
    _require(
        summary["main_lines"] == S.TARGET_READER_MAIN_LINE_TOTAL,
        "built main line total does not match frozen target",
    )
    _require(
        summary["notes"] == S.TARGET_READER_NOTE_TOTAL,
        "built note total does not match frozen target",
    )
    _require(
        summary["variants"] == S.TARGET_READER_VARIANT_TOTAL,
        "built variant total does not match frozen target",
    )
    _require(
        summary["works_by_genre"] == S.TARGET_READER_WORK_COUNTS,
        "built work counts by genre do not match frozen target",
    )
    _require(
        summary["compositions_by_genre"]
        == S.TARGET_READER_COMPOSITION_COUNTS,
        "built composition counts by genre do not match frozen target",
    )
    _require(
        summary["main_lines_by_genre"] == S.TARGET_READER_MAIN_LINE_COUNTS,
        "built main line counts by genre do not match frozen target",
    )
    _require(
        summary["works_by_scope"] == S.TARGET_READER_WORK_SCOPE_COUNTS,
        "built work counts by scope do not match frozen target",
    )
    _require(
        summary["compositions_by_scope"]
        == S.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
        "built composition counts by scope do not match frozen target",
    )
    _require(
        summary["main_lines_by_scope"]
        == S.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
        "built main line counts by scope do not match frozen target",
    )
    _require(
        summary["notes_by_genre"] == S.TARGET_READER_NOTE_COUNTS,
        "built note counts by genre do not match frozen target",
    )
    _require(
        summary["variants_by_genre"] == S.TARGET_READER_VARIANT_COUNTS,
        "built variant counts by genre do not match frozen target",
    )
    _require(
        sum(summary["works_by_genre"].values()) == summary["works"]
        and sum(summary["works_by_scope"].values()) == summary["works"],
        "built work summary totals are inconsistent",
    )
    _require(
        sum(summary["compositions_by_genre"].values()) == summary["compositions"]
        and sum(summary["compositions_by_scope"].values())
        == summary["compositions"],
        "built composition summary totals are inconsistent",
    )
    _require(
        sum(summary["main_lines_by_genre"].values()) == summary["main_lines"]
        and sum(summary["main_lines_by_scope"].values()) == summary["main_lines"],
        "built main line summary totals are inconsistent",
    )
    # ``genre_scope_summary`` is used by the reconciliation volume checks.
    for genre in S.WORK_GENRES:
        _require(
            sum(genre_scope_summary["works"][genre].values())
            == summary["works_by_genre"][genre],
            f"built {genre!r} work genre/scope table is inconsistent",
        )
        _require(
            sum(
                genre_scope_summary["compositions"][genre].values()
            )
            == summary["compositions_by_genre"][genre],
            f"built {genre!r} composition genre/scope table is inconsistent",
        )
        _require(
            sum(genre_scope_summary["main_lines"][genre].values())
            == summary["main_lines_by_genre"][genre],
            f"built {genre!r} line genre/scope table is inconsistent",
        )


def _summarize_works(
    works: Sequence[Mapping[str, Any]],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Compute canonical summary counters from normalized works."""
    works_by_genre = {genre: 0 for genre in S.WORK_GENRES}
    compositions_by_genre = {genre: 0 for genre in S.WORK_GENRES}
    main_lines_by_genre = {genre: 0 for genre in S.WORK_GENRES}
    notes_by_genre = {genre: 0 for genre in S.WORK_GENRES}
    variants_by_genre = {genre: 0 for genre in S.WORK_GENRES}
    works_by_scope = {scope: 0 for scope in S.SCOPES}
    compositions_by_scope = {scope: 0 for scope in S.SCOPES}
    main_lines_by_scope = {scope: 0 for scope in S.SCOPES}
    works_by_origin = {origin: 0 for origin in CONTENT_ORIGINS}
    genre_scope_summary = {
        "works": {
            genre: {scope: 0 for scope in S.SCOPES} for genre in S.WORK_GENRES
        },
        "compositions": {
            genre: {scope: 0 for scope in S.SCOPES} for genre in S.WORK_GENRES
        },
        "main_lines": {
            genre: {scope: 0 for scope in S.SCOPES} for genre in S.WORK_GENRES
        },
    }
    editorial_frontmatter_entries = 0
    notes_total = 0
    variants_total = 0
    for work in works:
        genre = work["genre"]
        scope = work["scope"]
        works_by_genre[genre] += 1
        works_by_scope[scope] += 1
        works_by_origin[work["content_origin"]] += 1
        genre_scope_summary["works"][genre][scope] += 1
        editorial_frontmatter_entries += len(
            work.get("editorial_frontmatter", [])
        )
        work_notes = len(work["notes"])
        work_variants = len(work["variants"])
        notes_total += work_notes
        variants_total += work_variants
        notes_by_genre[genre] += work_notes
        variants_by_genre[genre] += work_variants
        for composition in work["compositions"]:
            line_count = len(composition["lines"])
            comp_notes = len(composition["notes"])
            comp_variants = len(composition["variants"])
            compositions_by_genre[genre] += 1
            main_lines_by_genre[genre] += line_count
            notes_by_genre[genre] += comp_notes
            variants_by_genre[genre] += comp_variants
            compositions_by_scope[scope] += 1
            main_lines_by_scope[scope] += line_count
            genre_scope_summary["compositions"][genre][scope] += 1
            genre_scope_summary["main_lines"][genre][scope] += line_count
            notes_total += comp_notes
            variants_total += comp_variants

    summary = {
        "works": len(works),
        "compositions": sum(compositions_by_genre.values()),
        "main_lines": sum(main_lines_by_genre.values()),
        "notes": notes_total,
        "variants": variants_total,
        "editorial_frontmatter_entries": editorial_frontmatter_entries,
        "works_by_genre": works_by_genre,
        "compositions_by_genre": compositions_by_genre,
        "main_lines_by_genre": main_lines_by_genre,
        "notes_by_genre": notes_by_genre,
        "variants_by_genre": variants_by_genre,
        "works_by_scope": works_by_scope,
        "compositions_by_scope": compositions_by_scope,
        "main_lines_by_scope": main_lines_by_scope,
        "works_by_content_origin": works_by_origin,
    }
    return summary, genre_scope_summary


def _validate_metadata(
    metadata: Any,
    summary: Mapping[str, Any],
    genre_scope_summary: Mapping[str, Any],
    known_uids: set[str],
) -> dict[str, Any]:
    _require(isinstance(metadata, Mapping), "canonical metadata must be an object")
    _require(
        tuple(metadata.keys()) == METADATA_KEYS,
        "canonical metadata keys/order mismatch",
    )
    _require(metadata["poet"] == POET, "canonical metadata poet mismatch")
    _require(
        metadata["poet_name"] == POET_NAME,
        "canonical metadata poet_name mismatch",
    )
    _require(
        metadata["genre_labels"] == GENRE_LABELS,
        "canonical metadata genre_labels mismatch",
    )

    scope_policy = metadata["scope_policy"]
    _require(
        isinstance(scope_policy, Mapping)
        and set(scope_policy) == set(S.SCOPES)
        and all(
            _is_nonempty_str(scope_policy[scope]) for scope in S.SCOPES
        ),
        "canonical metadata scope_policy mismatch",
    )

    scope_labels = metadata["scope_labels"]
    supplemental_scopes = [scope for scope in S.SCOPES if scope != "canonical_core"]
    _require(
        isinstance(scope_labels, Mapping)
        and set(scope_labels) == set(supplemental_scopes),
        "canonical metadata scope_labels scopes mismatch",
    )
    for scope in supplemental_scopes:
        entry = scope_labels[scope]
        _require(
            isinstance(entry, Mapping)
            and set(entry) == {"title_hi", "title_en"}
            and _is_nonempty_str(entry["title_hi"])
            and _is_nonempty_str(entry["title_en"]),
            f"canonical metadata scope_labels[{scope!r}] invalid",
        )

    volumes = metadata["published_volumes"]
    _require(
        isinstance(volumes, list) and len(volumes) == len(S.WORK_GENRES),
        "canonical metadata published_volumes must cover six volumes",
    )
    for index, (volume, genre) in enumerate(zip(volumes, S.WORK_GENRES), start=1):
        _require(isinstance(volume, Mapping), "published volume must be an object")
        _require(volume.get("order") == index, "published volume order mismatch")
        _require(
            volume.get("genre") == genre,
            "published volume genre order mismatch",
        )
        for field in (
            "file",
            "work_grouping",
            "volume_title",
            "volume_claim_hi",
            "volume_claim_en",
            "readme_claim_hi",
            "readme_claim_en",
        ):
            _require(
                _is_nonempty_str(volume.get(field)),
                f"published volume {genre!r} field {field!r} must be non-empty",
            )
        _require(
            volume.get("work_count") == summary["works_by_genre"][genre],
            f"published volume {genre!r} work_count disagrees",
        )
        _require(
            volume.get("composition_count")
            == summary["compositions_by_genre"][genre],
            f"published volume {genre!r} composition_count disagrees",
        )
        _require(
            volume.get("main_line_count") == summary["main_lines_by_genre"][genre],
            f"published volume {genre!r} main_line_count disagrees",
        )
        _require(
            volume.get("note_count") == summary["notes_by_genre"][genre],
            f"published volume {genre!r} note_count disagrees",
        )
        _require(
            volume.get("variant_count") == summary["variants_by_genre"][genre],
            f"published volume {genre!r} variant_count disagrees",
        )
        _require(
            volume.get("work_counts_by_scope")
            == {
                scope: count
                for scope, count in genre_scope_summary["works"][genre].items()
                if count
            },
            f"published volume {genre!r} work_counts_by_scope disagrees",
        )
        _require(
            volume.get("composition_counts_by_scope")
            == {
                scope: count
                for scope, count in genre_scope_summary["compositions"][
                    genre
                ].items()
                if count
            },
            f"published volume {genre!r} composition_counts_by_scope disagrees",
        )

    legacy_compat = metadata["legacy_uid_compatibility"]
    _require(
        isinstance(legacy_compat, Mapping),
        "canonical metadata legacy_uid_compatibility must be an object",
    )
    _require(
        legacy_compat.get("legacy_work_total") == S.TARGET_LEGACY_WORK_TOTAL,
        "legacy_work_total mismatch",
    )
    _require(
        legacy_compat.get("legacy_counts_by_genre")
        == S.LEGACY_WORK_COUNTS_BY_GENRE,
        "legacy_counts_by_genre mismatch",
    )
    expected_preserved = dict(S.LEGACY_WORK_COUNTS_BY_GENRE)
    expected_preserved["ramaini"] -= 1
    _require(
        legacy_compat.get("legacy_uids_preserved_in_manifest")
        == summary["works"] - len(S.TARGET_NEW_CANONICAL_WORK_UIDS),
        "legacy_uids_preserved_in_manifest mismatch",
    )
    _require(
        legacy_compat.get("legacy_preserved_counts_by_genre")
        == expected_preserved,
        "legacy_preserved_counts_by_genre mismatch",
    )
    aliases = legacy_compat.get("aliases")
    try:
        S.validate_legacy_uid_map(aliases, known_uids=known_uids)
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    _require(
        aliases == S.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS,
        "legacy alias map mismatch",
    )
    new_uids = legacy_compat.get("new_canonical_work_uids")
    _require(
        new_uids == list(S.TARGET_NEW_CANONICAL_WORK_UIDS),
        "new_canonical_work_uids mismatch",
    )
    _require(
        all(uid in known_uids for uid in new_uids),
        "new canonical work UID is not present in works",
    )
    _require(
        legacy_compat.get("manifest_work_total") == summary["works"],
        "legacy manifest_work_total mismatch",
    )
    _require(
        _is_nonempty_str(legacy_compat.get("equation")),
        "legacy compatibility equation must be non-empty",
    )

    selection_notes = metadata["selection_notes"]
    _require(
        isinstance(selection_notes, Mapping)
        and all(
            key in S.WORK_GENRES and _is_nonempty_str(value)
            for key, value in selection_notes.items()
        ),
        "canonical metadata selection_notes invalid",
    )

    raw_accounting = metadata["raw_accounting"]
    _require(
        isinstance(raw_accounting, Mapping)
        and all(
            isinstance(raw_accounting.get(field), int)
            and not isinstance(raw_accounting.get(field), bool)
            and raw_accounting[field] >= 0
            for field in ("records", "main_lines", "notes", "variants")
        ),
        "canonical metadata raw_accounting totals invalid",
    )
    by_collection = raw_accounting.get("by_collection")
    expected_collections = set(EXPECTED_RAW_COLLECTIONS.values())
    _require(
        isinstance(by_collection, Mapping)
        and set(by_collection) == expected_collections,
        "canonical metadata raw_accounting collections mismatch",
    )
    totals = {"records": 0, "main_lines": 0, "notes": 0, "variants": 0}
    for collection, counts in by_collection.items():
        _require(
            isinstance(counts, Mapping)
            and set(counts) == set(totals)
            and all(
                isinstance(counts[field], int)
                and not isinstance(counts[field], bool)
                and counts[field] >= 0
                for field in totals
            ),
            f"raw_accounting[{collection!r}] invalid",
        )
        for field in totals:
            totals[field] += counts[field]
    _require(
        all(raw_accounting[field] == totals[field] for field in totals),
        "raw_accounting totals disagree with by_collection",
    )
    _require(
        raw_accounting["records"] >= summary["compositions"]
        and raw_accounting["main_lines"] >= summary["main_lines"]
        and raw_accounting["notes"] >= summary["notes"]
        and raw_accounting["variants"] >= summary["variants"],
        "raw_accounting is smaller than reader dataset",
    )
    return copy.deepcopy(dict(metadata))


def build_canonical_dataset(
    curated: Mapping[str, Mapping[str, Any]],
    raw: Mapping[str, Mapping[str, Any]],
    reconciliation: Mapping[str, Any],
    snapshot: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate and join inputs into the canonical dataset document."""
    _require(
        isinstance(curated, Mapping),
        "curated inputs must be a mapping of genre to document",
    )
    _require(
        isinstance(reconciliation, Mapping),
        "reconciliation input must be an object",
    )
    _require(
        reconciliation.get("schema_version") == SCHEMA_VERSION,
        "reconciliation schema_version mismatch",
    )
    _require(
        reconciliation.get("generator") == "scripts.kabir.canonical.reconcile",
        "reconciliation generator mismatch",
    )
    normalized_snapshot = _validate_snapshot(snapshot)
    raw_index, raw_by_collection, raw_total = _validate_raw_documents(raw)

    census = reconciliation.get("census")
    _require(isinstance(census, Mapping), "reconciliation census must be an object")
    reader_accounting = census.get("reader_accounting")
    _require(
        isinstance(reader_accounting, Mapping),
        "reconciliation census.reader_accounting must be an object",
    )
    raw_accounting = reader_accounting.get("raw")
    _require(
        isinstance(raw_accounting, Mapping)
        and raw_accounting.get("records") == raw_total["records"]
        and raw_accounting.get("main_lines") == raw_total["main_lines"]
        and raw_accounting.get("notes") == raw_total["notes"]
        and raw_accounting.get("variants") == raw_total["variants"]
        and raw_accounting.get("by_collection") == raw_by_collection,
        "raw extraction accounting disagrees with reconciliation census",
    )

    seen_work_uids: set[str] = set()
    seen_composition_ids: set[str] = set()
    normalized_by_genre: dict[str, list[dict[str, Any]]] = {}
    works_flat: list[dict[str, Any]] = []
    for genre, _filename in CURATED_FILES:
        document = curated.get(genre)
        _require(
            isinstance(document, Mapping),
            f"curated document for {genre!r} must be an object",
        )
        _require(
            document.get("schema_version") == SCHEMA_VERSION,
            f"curated {genre!r} schema_version mismatch",
        )
        _require(
            _is_nonempty_str(document.get("generator")),
            f"curated {genre!r} generator must be a non-empty string",
        )
        _require(
            document.get("genre") == genre,
            f"curated document for {genre!r} has genre {document.get('genre')!r}",
        )
        _require(
            isinstance(document.get("source_snapshot"), Mapping),
            f"curated {genre!r} source_snapshot must be an object",
        )
        works = document.get("works")
        _require(
            isinstance(works, list) and bool(works),
            f"curated {genre!r} works must be a non-empty list",
        )
        normalized_works = []
        for work in works:
            normalized_work = _normalize_work(
                work,
                genre,
                raw_index=raw_index,
                seen_work_uids=seen_work_uids,
                seen_composition_ids=seen_composition_ids,
            )
            normalized_works.append(normalized_work)
        normalized_works.sort(key=lambda item: item["canonical_order"])
        orders = [item["canonical_order"] for item in normalized_works]
        _require(
            orders == list(range(1, len(normalized_works) + 1)),
            f"curated {genre!r} canonical_order values must be contiguous "
            "1..N without duplicates",
        )
        _validate_curated_summary(document, genre, normalized_works)
        normalized_by_genre[genre] = normalized_works
        works_flat.extend(normalized_works)

    # Metadata from reconciliation/curated inputs.
    scope_policy = copy.deepcopy(census["scope_policy"])
    scope_labels = copy.deepcopy(census["scope_labels"])
    legacy_compat = copy.deepcopy(census.get("legacy_uid_compatibility"))
    _require(
        isinstance(legacy_compat, Mapping),
        "reconciliation legacy_uid_compatibility must be an object",
    )
    aliases = legacy_compat.get("aliases")
    _require(
        isinstance(aliases, Mapping),
        "reconciliation legacy_uid_compatibility.aliases must be an object",
    )
    try:
        S.validate_legacy_uid_map(aliases, known_uids=set(seen_work_uids))
    except S.SchemaError as exc:
        raise CanonicalBuildError(str(exc)) from exc
    new_uids = legacy_compat.get("new_canonical_work_uids")
    _require(
        isinstance(new_uids, list)
        and len(new_uids) == len(S.TARGET_NEW_CANONICAL_WORK_UIDS)
        and set(new_uids) == set(S.TARGET_NEW_CANONICAL_WORK_UIDS)
        and all(uid in seen_work_uids for uid in new_uids),
        "reconciliation new_canonical_work_uids mismatch",
    )
    _require(
        legacy_compat.get("manifest_work_total") == S.TARGET_READER_WORK_TOTAL,
        "reconciliation manifest_work_total mismatch",
    )

    selection_notes: dict[str, str] = {}
    for genre, _filename in CURATED_FILES:
        document = curated[genre]
        note = document.get("selection_note")
        if note is not None:
            _validate_text_field(
                note, f"curated {genre!r} selection_note"
            )
            selection_notes[genre] = note
        for key, scope in (
            ("scope_label_hi", "title_hi"),
            ("scope_label_en", "title_en"),
        ):
            if key in document:
                label_scope = document.get("scope")
                _require(
                    label_scope in scope_labels
                    and document[key] == scope_labels[label_scope][scope],
                    f"curated {genre!r} {key} disagrees with scope_labels",
                )

    summary, genre_scope_summary = _summarize_works(works_flat)
    _validate_frozen_summary(summary, genre_scope_summary)
    _validate_census_against_summary(
        reconciliation, summary, genre_scope_summary=genre_scope_summary
    )

    # Validate raw-only reconciled-away record partition.
    curated_ids = set(seen_composition_ids)
    raw_only = {
        composition_id: entry
        for composition_id, entry in raw_index.items()
        if composition_id not in curated_ids
    }
    reconciled_away = reader_accounting.get("reconciled_away")
    raw_only_lines = sum(len(entry[2].get("lines", [])) for entry in raw_only.values())
    raw_only_notes = sum(len(entry[2].get("notes", [])) for entry in raw_only.values())
    raw_only_variants = sum(
        len(entry[2].get("variants", [])) for entry in raw_only.values()
    )
    _require(
        isinstance(reconciled_away, Mapping)
        and reconciled_away.get("records") == len(raw_only)
        and reconciled_away.get("main_lines") == raw_only_lines
        and reconciled_away.get("notes") == raw_only_notes
        and reconciled_away.get("variants") == raw_only_variants,
        "raw-only record partition disagrees with reconciliation census",
    )
    breakdown = reconciled_away.get("breakdown")
    actual_breakdown = {
        key: sum(
            1
            for _filename, entry_collection, _record in raw_only.values()
            if entry_collection == collection
        )
        for key, collection in (
            ("pp_linked", "pad_parishisht"),
            ("sp_linked", "sakhi_parishisht"),
        )
    }
    _require(
        breakdown == actual_breakdown,
        "raw-only record collection breakdown disagrees with reconciliation census",
    )
    _require(
        isinstance(reader_accounting.get("reader"), Mapping)
        and reader_accounting["reader"].get("compositions") == summary["compositions"]
        and reader_accounting["reader"].get("main_lines") == summary["main_lines"]
        and reader_accounting["reader"].get("notes") == summary["notes"]
        and reader_accounting["reader"].get("variants") == summary["variants"],
        "reconciliation reader accounting disagrees with built dataset",
    )

    metadata = {
        "poet": POET,
        "poet_name": POET_NAME,
        "genre_labels": dict(GENRE_LABELS),
        "scope_policy": scope_policy,
        "scope_labels": scope_labels,
        "published_volumes": copy.deepcopy(census["published_volumes"]),
        "legacy_uid_compatibility": legacy_compat,
        "selection_notes": selection_notes,
        "raw_accounting": copy.deepcopy(raw_accounting),
    }

    document = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "dataset": DATASET_NAME,
        "source_snapshot": normalized_snapshot,
        "metadata": metadata,
        "summary": summary,
        "works": works_flat,
    }
    validate_canonical_document(document)
    return document


def validate_canonical_document(document: Any) -> dict[str, Any]:
    """Re-validate a completed canonical dataset structure and invariants."""
    _require(isinstance(document, Mapping), "canonical document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "canonical document keys/order mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "canonical document schema_version mismatch",
    )
    _require(
        document.get("generator") == GENERATOR,
        "canonical document generator mismatch",
    )
    _require(
        document.get("dataset") == DATASET_NAME,
        "canonical document dataset marker mismatch",
    )
    _validate_snapshot(document.get("source_snapshot"))
    works = document.get("works")
    _require(isinstance(works, list) and bool(works), "canonical works must be a list")
    seen_uids: set[str] = set()
    seen_comp_ids: set[str] = set()
    expected_order = [
        (genre, order)
        for genre in S.WORK_GENRES
        for order in range(1, S.TARGET_READER_WORK_COUNTS[genre] + 1)
    ]
    actual_order = []
    for work in works:
        _require(isinstance(work, Mapping), "canonical work must be an object")
        uid = work.get("uid")
        _require(_is_nonempty_str(uid), "canonical work uid must be non-empty")
        _require(uid not in seen_uids, f"duplicate work uid {uid!r}")
        seen_uids.add(uid)
        for field in REQUIRED_WORK_FIELDS:
            _require(
                field in work,
                f"work {uid!r} is missing required field {field!r}",
            )
        genre = work.get("genre")
        _require(
            genre in S.WORK_GENRES,
            f"work {uid!r} has invalid genre {genre!r}",
        )
        _require(
            work.get("id") == _parse_work_id(uid, genre),
            f"work {uid!r} id does not match its uid",
        )
        _require(work.get("poet") == POET, f"work {uid!r} poet mismatch")
        _require(
            work.get("poet_name") == POET_NAME,
            f"work {uid!r} poet_name mismatch",
        )
        _require(
            work.get("genre_label") == GENRE_LABELS[genre],
            f"work {uid!r} genre_label mismatch",
        )
        _require(
            work.get("content_origin") in ALLOWED_CONTENT_ORIGINS,
            f"work {uid!r} has invalid content_origin",
        )
        for field in ("title", "theme", "theme_en", "first_line", "commentary"):
            _require(
                _is_nonempty_str(work.get(field)),
                f"work {uid!r} field {field!r} must be non-empty",
            )
        tags = work.get("tags")
        _validate_string_list(tags, f"work {uid!r} tags", nonempty=True)
        _require(
            work.get("scope") in S.SCOPES,
            f"work {uid!r} has invalid scope",
        )
        _require(
            isinstance(work.get("sources"), list) and bool(work["sources"]),
            f"work {uid!r} sources must not be empty",
        )
        _require(
            isinstance(work.get("notes"), list),
            f"work {uid!r} notes must be a list",
        )
        _require(
            isinstance(work.get("variants"), list),
            f"work {uid!r} variants must be a list",
        )
        try:
            S.validate_work(work, where=f"work[{uid}]")
        except S.SchemaError as exc:
            raise CanonicalBuildError(str(exc)) from exc
        actual_order.append((genre, work["canonical_order"]))

        compositions = work.get("compositions")
        _require(
            isinstance(compositions, list) and bool(compositions),
            f"work {uid!r} must contain at least one composition",
        )
        orders = []
        expected_lines: list[str] = []
        expected_sources: list[dict[str, Any]] = []
        work_attribution = work.get("attribution")
        for composition in compositions:
            _require(
                isinstance(composition, Mapping),
                f"work {uid!r} composition must be an object",
            )
            cid = composition.get("composition_id")
            _require(
                _is_nonempty_str(cid),
                f"work {uid!r} composition_id must be non-empty",
            )
            _require(
                cid not in seen_comp_ids,
                f"duplicate composition_id {cid!r}",
            )
            seen_comp_ids.add(cid)
            for field in REQUIRED_COMPOSITION_FIELDS:
                _require(
                    field in composition,
                    f"composition {cid!r} is missing required field {field!r}",
                )
            _require(
                _is_nonempty_str(composition.get("title")),
                f"composition {cid!r} title must be non-empty",
            )
            _require(
                _is_nonempty_str(composition.get("source_ref")),
                f"composition {cid!r} source_ref must be non-empty",
            )
            _require(
                isinstance(composition.get("sources"), list)
                and bool(composition["sources"]),
                f"composition {cid!r} sources must not be empty",
            )
            _require(
                composition.get("scope") == work["scope"],
                f"composition {cid!r} scope disagrees with work",
            )
            lines = composition.get("lines")
            _validate_string_list(
                lines, f"composition {cid!r} lines", nonempty=True
            )
            for field in LINE_CONTENT_FIELDS:
                values = composition.get(field)
                _require(
                    isinstance(values, list) and len(values) == len(lines),
                    f"composition {cid!r} field {field!r} must align with lines",
                )
                _validate_string_list(
                    values,
                    f"composition {cid!r} {field}",
                    nonempty=True,
                )
            _require(
                isinstance(composition.get("notes"), list),
                f"composition {cid!r} notes must be a list",
            )
            _require(
                isinstance(composition.get("variants"), list),
                f"composition {cid!r} variants must be a list",
            )
            comp_attribution = composition.get("attribution")
            if work_attribution is None:
                _require(
                    comp_attribution is None,
                    f"composition {cid!r} attribution missing on work",
                )
            else:
                _require(
                    comp_attribution == work_attribution,
                    f"composition {cid!r} attribution disagrees with work",
                )
            try:
                S.validate_composition(
                    composition, where=f"composition[{cid}]"
                )
            except S.SchemaError as exc:
                raise CanonicalBuildError(str(exc)) from exc
            orders.append(composition["order"])
            expected_lines.extend(lines)
            for source in composition["sources"]:
                if source not in expected_sources:
                    expected_sources.append(source)
        _require(
            len(set(orders)) == len(orders) and orders == sorted(orders),
            f"work {uid!r} compositions are not in strictly increasing order",
        )
        _require(
            list(work["lines"]) == expected_lines,
            f"work {uid!r} lines do not equal concatenated composition lines",
        )
        _require(
            list(work["sources"]) == expected_sources,
            f"work {uid!r} sources do not aggregate its composition provenance",
        )
    _require(
        actual_order == expected_order,
        "canonical works are not in deterministic genre/canonical_order sequence",
    )

    summary, genre_scope_summary = _summarize_works(works)
    _require(
        document.get("summary") == summary,
        "canonical summary disagrees with works",
    )
    _validate_frozen_summary(summary, genre_scope_summary)
    _validate_metadata(
        document.get("metadata"),
        summary,
        genre_scope_summary,
        seen_uids,
    )
    return document


def build_canonical() -> dict[str, Any]:
    curated, raw, reconciliation, snapshot = load_inputs()
    return build_canonical_dataset(curated, raw, reconciliation, snapshot)


def serialize_canonical(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_canonical(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_canonical()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_canonical_document(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(serialize_canonical(document), encoding="utf-8")
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.build_canonical [--check]",
            file=sys.stderr,
        )
        return 2
    try:
        document = build_canonical()
        serialized = serialize_canonical(document)
    except (CanonicalBuildError, OSError, ValueError) as exc:
        print(f"Canonical dataset: FAIL ({exc})", file=sys.stderr)
        return 1
    summary = document["summary"]
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Canonical dataset: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Canonical dataset: FAIL (committed kabir_canonical.json is "
                "stale or differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        print(
            "Canonical dataset: PASS --check "
            f"({summary['works']} works; {summary['compositions']} compositions; "
            f"{summary['main_lines']} main lines; {summary['notes']} notes; "
            f"{summary['variants']} variants) -> {OUTPUT_PATH}"
        )
        return 0
    write_canonical(document)
    print(
        "Canonical dataset: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} main lines; {summary['notes']} notes; "
        f"{summary['variants']} variants; "
        f"{summary['editorial_frontmatter_entries']} frontmatter entries) -> "
        f"{OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
