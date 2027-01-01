#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Canonical schema, ID policy, and copyright-firewall validators for Namdev.

Encodes the contracts from ``docs/NAMDEV_PLAN.md`` §2–3 and the frozen Step 0.3
defaults in ``scripts/namdev/logs/REPO_AUDIT.md``:

* public identity (``sant-namdev`` / ``संत नामदेव``), genres, labels, scopes,
  and source families;
* stable UID and composition-ID grammar (including appendix isolation);
* raw verse records (source-extracted only; blocks modern editorial fields);
* canonical/curated work and composition records (line/gloss alignment,
  fresh-authorship firewall, script hygiene, notes/variants for
  ``renderReaderExtras``);
* canonical ordering and unique ``(genre, id)`` / ``composition_id`` checks;
* provenance manifest and source-lock entry validation.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any, Mapping, Sequence

POET_ID = "sant-namdev"
POET_NAME_HI = "संत नामदेव"
POET_NAME_EN = "Sant Namdev"
SCHEMA_VERSION = 1

GENRES: tuple[str, ...] = ("shabad", "abhang", "padavali")
GENRE_LABELS: dict[str, str] = {
    "shabad": "आदि ग्रंथ शब्द",
    "abhang": "अभंग",
    "padavali": "हिंदी पदावली",
}
SOURCE_FAMILIES: tuple[str, ...] = (
    "sggs",
    "wikisource_abhangagatha",
    "hindi_padavali",
    "padavali_v4_appendix",
)
GENRE_SOURCE_FAMILIES: dict[str, tuple[str, ...]] = {
    "shabad": ("sggs",),
    "abhang": ("wikisource_abhangagatha",),
    "padavali": ("hindi_padavali", "padavali_v4_appendix"),
}
SCOPES: tuple[str, ...] = (
    "canonical_core",
    "supplemental_padavali_v4_appendix",
)
SCOPE_LABELS: dict[str, str] = {
    "canonical_core": "मुख्य संकलन (canonical कोर)",
    "supplemental_padavali_v4_appendix": "परिशिष्ट पदावली (खंड 4 पूरक)",
}
APPENDIX_SCOPE = "supplemental_padavali_v4_appendix"
APPENDIX_GROUP_ID = "appendix-v4"
CONTENT_ORIGINS: tuple[str, ...] = ("authored_fresh", "source_extracted")
LOCK_STATUSES: tuple[str, ...] = ("probe_ephemeral", "locked")

UID_PATTERNS: dict[str, re.Pattern[str]] = {
    "shabad": re.compile(r"^namdev_shabad_([1-9][0-9]*)$"),
    "abhang": re.compile(r"^namdev_abhang_([1-9][0-9]*)$"),
    "padavali": re.compile(r"^namdev_padavali_([1-9][0-9]*)$"),
    "padavali_appendix": re.compile(r"^namdev_padavali_appendix_([1-9][0-9]*)$"),
}
COMPOSITION_ID_RE = re.compile(
    r"^(namdev_(?:shabad|abhang|padavali|padavali_appendix)_[1-9][0-9]*)_c([1-9][0-9]*)$"
)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

STRUCTURAL_LINE_RE = re.compile(r"^\s*(?:—\s*\[.*\]|[-–—]{2,})\s*$")
DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
GURMUKHI_RE = re.compile(r"[\u0A00-\u0A7F]")

FORBIDDEN_RAW_FIELDS: frozenset[str] = frozenset(
    {
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
        "hindi_translation",
        "english_translation",
        "translation_hindi",
        "translation_english",
        "translation",
        "transliteration",
        "commentary",
        "editorial_notes",
    }
)

RAW_REQUIRED_KEYS: tuple[str, ...] = (
    "uid",
    "id",
    "genre",
    "source_family",
    "scope",
    "source_ref",
    "source_sha256",
    "content_origin",
    "lines",
    "sources",
    "attribution",
    "notes",
    "variants",
)

CANONICAL_WORK_REQUIRED_KEYS: tuple[str, ...] = (
    "uid",
    "id",
    "poet",
    "poet_name",
    "genre",
    "genre_label",
    "scope",
    "canonical_order",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "lines",
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
    "hindi_translation",
    "english_translation",
    "translation_hindi",
    "translation_english",
    "commentary",
    "tags",
    "sources",
    "source_ref",
    "source_family",
    "source_sha256",
    "content_origin",
    "attribution",
    "notes",
    "variants",
)

COMPOSITION_REQUIRED_KEYS: tuple[str, ...] = (
    "composition_id",
    "order",
    "title",
    "first_line",
    "lines",
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
    "hindi_translation",
    "english_translation",
    "translation_hindi",
    "translation_english",
    "commentary",
    "tags",
    "source_ref",
    "source_family",
    "source_sha256",
    "content_origin",
    "attribution",
    "notes",
    "variants",
)

PROVENANCE_TOP_REQUIRED_KEYS: tuple[str, ...] = (
    "schema_version",
    "poet_id",
    "phase",
    "step",
    "status",
    "updated_at",
    "notes",
    "not_captured_pending_gaps",
    "sources",
)

PROVENANCE_ENTRY_REQUIRED_KEYS: tuple[str, ...] = (
    "id",
    "source_family",
    "role",
    "source_url",
    "local_snapshot_path",
    "format",
    "bytes",
    "sha256",
    "sha1",
    "captured_at",
    "verified_at",
    "ephemeral",
    "lock_status",
    "reverify_before_lock",
    "copyright_status",
    "license_note",
    "contains_excluded_fields",
    "allowed_fields",
    "excluded_fields",
    "disposition",
    "linked_anomalies",
)

DISALLOWED_IMPORT_DISPOSITIONS: frozenset[str] = frozenset(
    {
        "probe_only_not_for_direct_import",
        "unaudited_candidate_not_locked",
        "excluded",
    }
)


class SchemaError(ValueError):
    """Raised when a Namdev record, UID, or provenance manifest is invalid."""


def _is_exact_int(value: Any) -> bool:
    return type(value) is int


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_valid_iso_utc(value: Any) -> bool:
    if not isinstance(value, str) or not ISO_UTC_RE.match(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return False
    return True


def is_structural_line(line: str) -> bool:
    """Return True for intentional structural marker rows (excluded from gloss checks)."""
    return bool(STRUCTURAL_LINE_RE.match(line))


def make_uid(genre: str, work_id: int, *, appendix: bool = False) -> str:
    """Build a canonical stable UID matching the frozen Namdev ID grammar."""
    if genre not in GENRES:
        raise SchemaError(f"unsupported genre: {genre!r}")
    if not (_is_exact_int(work_id) and work_id >= 1):
        raise SchemaError(f"work_id must be a positive integer, got {work_id!r}")
    if appendix:
        if genre != "padavali":
            raise SchemaError("appendix UIDs are only defined for genre='padavali'")
        return f"namdev_padavali_appendix_{work_id}"
    return f"namdev_{genre}_{work_id}"


def make_composition_id(work_uid: str, comp_order: int) -> str:
    """Build a stable composition ID under a collection work UID."""
    parsed = parse_uid(work_uid)
    if parsed is None:
        raise SchemaError(f"invalid parent work UID: {work_uid!r}")
    if not (_is_exact_int(comp_order) and comp_order >= 1):
        raise SchemaError(f"comp_order must be a positive integer, got {comp_order!r}")
    return f"{work_uid}_c{comp_order}"


def parse_uid(uid: Any) -> dict[str, Any] | None:
    """Parse a Namdev work UID into ``{genre, id, appendix}`` or return None."""
    if not isinstance(uid, str):
        return None
    for key, pattern in UID_PATTERNS.items():
        match = pattern.match(uid)
        if match:
            if key == "padavali_appendix":
                return {"genre": "padavali", "id": int(match.group(1)), "appendix": True}
            return {"genre": key, "id": int(match.group(1)), "appendix": False}
    return None


def validate_uid(
    uid: Any,
    *,
    genre: str | None = None,
    work_id: Any = None,
    scope: str | None = None,
    source_family: str | None = None,
) -> list[str]:
    """Validate UID grammar and cross-field consistency with genre/id/scope."""
    errors: list[str] = []
    parsed = parse_uid(uid)
    if parsed is None:
        return [f"invalid UID format: {uid!r}"]
    if genre is not None and parsed["genre"] != genre:
        errors.append(f"UID {uid!r} genre {parsed['genre']!r} != record genre {genre!r}")
    if work_id is not None and _is_exact_int(work_id) and parsed["id"] != work_id:
        errors.append(f"UID {uid!r} number {parsed['id']} != record id {work_id}")
    if scope == APPENDIX_SCOPE or source_family == "padavali_v4_appendix":
        if not parsed["appendix"]:
            errors.append(f"appendix record must use namdev_padavali_appendix_<n> UID, got {uid!r}")
    elif scope == "canonical_core" and parsed["appendix"]:
        errors.append(f"canonical_core record must not use appendix UID {uid!r}")
    return errors


def _validate_scope_and_family(
    genre: Any,
    scope: Any,
    source_family: Any,
    *,
    label: str = "record",
) -> list[str]:
    errors: list[str] = []
    if genre not in GENRES:
        errors.append(f"{label}.genre must be one of {list(GENRES)}, got {genre!r}")
    if scope not in SCOPES:
        errors.append(f"{label}.scope must be one of {list(SCOPES)}, got {scope!r}")
    if source_family not in SOURCE_FAMILIES:
        errors.append(
            f"{label}.source_family must be one of {list(SOURCE_FAMILIES)}, got {source_family!r}"
        )
    if genre in GENRE_SOURCE_FAMILIES and source_family in SOURCE_FAMILIES:
        if source_family not in GENRE_SOURCE_FAMILIES[genre]:
            errors.append(
                f"{label}.source_family {source_family!r} is incompatible with genre {genre!r}"
            )
    if source_family == "padavali_v4_appendix" and scope != APPENDIX_SCOPE:
        errors.append(f"{label}: padavali_v4_appendix requires scope={APPENDIX_SCOPE!r}")
    if scope == APPENDIX_SCOPE and source_family != "padavali_v4_appendix":
        errors.append(f"{label}: scope={APPENDIX_SCOPE!r} requires source_family='padavali_v4_appendix'")
    return errors


def validate_sources_list(sources: Any, *, label: str = "record") -> list[str]:
    """Validate structured ``sources`` provenance references."""
    if not isinstance(sources, list) or not sources:
        return [f"{label}.sources must be a non-empty list"]
    errors: list[str] = []
    for idx, item in enumerate(sources):
        if not isinstance(item, dict):
            errors.append(f"{label}.sources[{idx}] must be an object")
            continue
        if not _is_nonempty_str(item.get("collection")):
            errors.append(f"{label}.sources[{idx}].collection must be a non-empty string")
        if not _is_nonempty_str(item.get("ref")):
            errors.append(f"{label}.sources[{idx}].ref must be a non-empty string")
    return errors


def validate_note_or_variant(item: Any, *, label: str) -> list[str]:
    """Validate a note/variant object compatible with ``renderReaderExtras``."""
    if not isinstance(item, dict):
        return [f"{label} must be a structured object"]
    errors: list[str] = []
    if not _is_nonempty_str(item.get("kind")):
        errors.append(f"{label}.kind must be a non-empty string")
    has_text = _is_nonempty_str(item.get("text"))
    has_note = _is_nonempty_str(item.get("note"))
    if not (has_text or has_note):
        errors.append(f"{label} must contain non-empty 'text' or 'note'")
    if not _is_nonempty_str(item.get("source_ref")):
        errors.append(f"{label}.source_ref must be a non-empty string")
    return errors


def _validate_extras_list(items: Any, *, label: str) -> list[str]:
    if not isinstance(items, list):
        return [f"{label} must be a list"]
    errors: list[str] = []
    for idx, item in enumerate(items):
        errors.extend(validate_note_or_variant(item, label=f"{label}[{idx}]"))
    return errors


def _validate_str_list(value: Any, *, label: str, allow_empty_items: bool = False) -> list[str]:
    if not isinstance(value, list):
        return [f"{label} must be a list of strings"]
    errors: list[str] = []
    for idx, item in enumerate(value):
        if not isinstance(item, str):
            errors.append(f"{label}[{idx}] must be a string")
        elif not allow_empty_items and not item.strip():
            errors.append(f"{label}[{idx}] must be non-empty")
    return errors


def validate_line_alignment(
    lines: Any,
    *,
    hindi_gloss: Any,
    english_gloss: Any,
    hindi_line_translations: Any,
    english_line_translations: Any,
    require_authored: bool = True,
    allow_empty_lines: bool = False,
    label: str = "record",
) -> list[str]:
    """Validate 1:1 line/gloss/line-translation alignment and script hygiene."""
    errors: list[str] = []
    errors.extend(_validate_str_list(lines, label=f"{label}.lines"))
    if errors:
        return errors
    if not allow_empty_lines and not lines:
        errors.append(f"{label}.lines must be non-empty")

    n = len(lines)
    for idx, line in enumerate(lines):
        if GURMUKHI_RE.search(line):
            errors.append(f"{label}.lines[{idx}] contains Gurmukhi script leakage")

    aligned_fields = (
        ("hindi_gloss", hindi_gloss, False),
        ("english_gloss", english_gloss, True),
        ("hindi_line_translations", hindi_line_translations, False),
        ("english_line_translations", english_line_translations, True),
    )
    for fname, arr, is_english in aligned_fields:
        arr_errors = _validate_str_list(arr, label=f"{label}.{fname}", allow_empty_items=True)
        errors.extend(arr_errors)
        if arr_errors:
            continue
        if len(arr) != n:
            errors.append(f"{label}.{fname} length {len(arr)} != lines length {n}")
            continue
        for idx, (line, value) in enumerate(zip(lines, arr)):
            if require_authored and not is_structural_line(line) and not value.strip():
                errors.append(
                    f"{label}.{fname}[{idx}] is empty for non-structural verse line"
                )
            if is_english and value and DEVANAGARI_RE.search(value):
                errors.append(f"{label}.{fname}[{idx}] contains Devanagari in English field")
    return errors


def validate_raw_record(record: Any) -> list[str]:
    """Validate an extracted raw record (source-extracted original verse only)."""
    if not isinstance(record, dict):
        return ["raw record must be a JSON object"]
    errors: list[str] = []

    missing = sorted(set(RAW_REQUIRED_KEYS) - set(record.keys()))
    if missing:
        errors.append(f"raw record missing required keys: {missing}")

    leaked = sorted(set(record.keys()) & FORBIDDEN_RAW_FIELDS)
    if leaked:
        errors.append(f"raw record contains forbidden authored/editorial fields: {leaked}")

    genre = record.get("genre")
    scope = record.get("scope")
    source_family = record.get("source_family")
    work_id = record.get("id")

    if not (_is_exact_int(work_id) and work_id >= 1):
        errors.append(f"raw.id must be a positive integer, got {work_id!r}")
    errors.extend(_validate_scope_and_family(genre, scope, source_family, label="raw"))
    errors.extend(
        validate_uid(
            record.get("uid"),
            genre=genre if genre in GENRES else None,
            work_id=work_id,
            scope=scope if scope in SCOPES else None,
            source_family=source_family if source_family in SOURCE_FAMILIES else None,
        )
    )
    if record.get("content_origin") != "source_extracted":
        errors.append("raw.content_origin must be 'source_extracted'")
    if not _is_nonempty_str(record.get("source_ref")):
        errors.append("raw.source_ref must be a non-empty string")
    if not (isinstance(record.get("source_sha256"), str) and SHA256_RE.match(record["source_sha256"])):
        errors.append("raw.source_sha256 must be a 64-character lowercase hex SHA-256")
    if record.get("attribution") is not None and not _is_nonempty_str(record.get("attribution")):
        errors.append("raw.attribution must be null or a non-empty string")

    errors.extend(_validate_str_list(record.get("lines"), label="raw.lines"))
    lines = record.get("lines") if isinstance(record.get("lines"), list) else []
    if not lines:
        errors.append("raw.lines must be non-empty")

    # SGGS raw records retain verified Gurmukhi witness lines + raga metadata.
    if source_family == "sggs":
        if not _is_nonempty_str(record.get("raga")):
            errors.append("raw.raga is required and must be non-empty for SGGS records")
        gurmukhi_lines = record.get("gurmukhi_lines")
        g_errors = _validate_str_list(gurmukhi_lines, label="raw.gurmukhi_lines")
        errors.extend(g_errors)
        if not g_errors and lines and len(gurmukhi_lines) != len(lines):
            errors.append(
                f"raw.gurmukhi_lines length {len(gurmukhi_lines)} != raw.lines length {len(lines)}"
            )
        if not g_errors:
            for idx, line in enumerate(lines):
                if isinstance(line, str) and GURMUKHI_RE.search(line):
                    errors.append(f"raw.lines[{idx}] contains Gurmukhi script leakage")
    else:
        for idx, line in enumerate(lines):
            if isinstance(line, str) and GURMUKHI_RE.search(line):
                errors.append(f"raw.lines[{idx}] contains Gurmukhi script leakage")

    errors.extend(validate_sources_list(record.get("sources"), label="raw"))
    errors.extend(_validate_extras_list(record.get("notes"), label="raw.notes"))
    errors.extend(_validate_extras_list(record.get("variants"), label="raw.variants"))
    return errors


def _validate_authored_prose_fields(
    record: Mapping[str, Any],
    *,
    require_authored: bool,
    label: str,
) -> list[str]:
    errors: list[str] = []
    for field in (
        "hindi_translation",
        "english_translation",
        "translation_hindi",
        "translation_english",
        "commentary",
    ):
        value = record.get(field)
        if not isinstance(value, str):
            errors.append(f"{label}.{field} must be a string")
        elif require_authored and not value.strip():
            errors.append(f"{label}.{field} must be non-empty")

    ht = record.get("hindi_translation")
    th = record.get("translation_hindi")
    if isinstance(ht, str) and isinstance(th, str) and ht != th:
        errors.append(f"{label}: hindi_translation and translation_hindi must match")

    et = record.get("english_translation")
    te = record.get("translation_english")
    if isinstance(et, str) and isinstance(te, str) and et != te:
        errors.append(f"{label}: english_translation and translation_english must match")

    for eng_field in ("english_translation", "translation_english"):
        val = record.get(eng_field)
        if isinstance(val, str) and val and DEVANAGARI_RE.search(val):
            errors.append(f"{label}.{eng_field} contains Devanagari in English field")

    tags = record.get("tags")
    if not isinstance(tags, list) or (require_authored and not tags):
        errors.append(f"{label}.tags must be a {'non-empty ' if require_authored else ''}list of strings")
    else:
        for idx, tag in enumerate(tags):
            if not _is_nonempty_str(tag):
                errors.append(f"{label}.tags[{idx}] must be a non-empty string")
    return errors


def validate_composition_record(
    comp: Any,
    *,
    work_uid: str,
    expected_order: int | None = None,
    expected_genre: str | None = None,
    expected_scope: str | None = None,
    expected_source_family: str | None = None,
    require_authored: bool = True,
    label: str = "composition",
) -> list[str]:
    """Validate a single entry inside a collection work's ``compositions[]``."""
    if not isinstance(comp, dict):
        return [f"{label} must be a JSON object"]
    errors: list[str] = []

    missing = sorted(set(COMPOSITION_REQUIRED_KEYS) - set(comp.keys()))
    if missing:
        errors.append(f"{label} missing required keys: {missing}")

    order = comp.get("order")
    if not (_is_exact_int(order) and order >= 1):
        errors.append(f"{label}.order must be a positive integer, got {order!r}")
    elif expected_order is not None and order != expected_order:
        errors.append(f"{label}.order {order} != expected {expected_order}")

    cid = comp.get("composition_id")
    cm = COMPOSITION_ID_RE.match(cid) if isinstance(cid, str) else None
    if cm is None:
        errors.append(f"{label}.composition_id is invalid: {cid!r}")
    else:
        if cm.group(1) != work_uid:
            errors.append(f"{label}.composition_id {cid!r} does not belong to work {work_uid!r}")
        if _is_exact_int(order) and int(cm.group(2)) != order:
            errors.append(f"{label}.composition_id {cid!r} suffix does not match order {order}")

    if not _is_nonempty_str(comp.get("title")):
        errors.append(f"{label}.title must be a non-empty string")
    if not _is_nonempty_str(comp.get("first_line")):
        errors.append(f"{label}.first_line must be a non-empty string")
    if not _is_nonempty_str(comp.get("source_ref")):
        errors.append(f"{label}.source_ref must be a non-empty string")
    if not (isinstance(comp.get("source_sha256"), str) and SHA256_RE.match(comp["source_sha256"])):
        errors.append(f"{label}.source_sha256 must be a 64-character lowercase hex SHA-256")
    if comp.get("attribution") is not None and not _is_nonempty_str(comp.get("attribution")):
        errors.append(f"{label}.attribution must be null or a non-empty string")

    sf = comp.get("source_family")
    if sf not in SOURCE_FAMILIES:
        errors.append(f"{label}.source_family must be one of {list(SOURCE_FAMILIES)}")
    elif expected_source_family is not None and sf != expected_source_family:
        errors.append(
            f"{label}.source_family {sf!r} != parent work source_family {expected_source_family!r}"
        )
    if expected_genre is not None and sf in SOURCE_FAMILIES:
        if sf not in GENRE_SOURCE_FAMILIES.get(expected_genre, ()):
            errors.append(f"{label}.source_family {sf!r} incompatible with genre {expected_genre!r}")
    if expected_scope == APPENDIX_SCOPE and sf != "padavali_v4_appendix":
        errors.append(f"{label} inside appendix work must use source_family='padavali_v4_appendix'")

    origin = comp.get("content_origin")
    if require_authored:
        if origin != "authored_fresh":
            errors.append(f"{label}.content_origin must be 'authored_fresh' for authored records")
    elif origin not in CONTENT_ORIGINS:
        errors.append(f"{label}.content_origin must be one of {list(CONTENT_ORIGINS)}")

    errors.extend(
        validate_line_alignment(
            comp.get("lines"),
            hindi_gloss=comp.get("hindi_gloss"),
            english_gloss=comp.get("english_gloss"),
            hindi_line_translations=comp.get("hindi_line_translations"),
            english_line_translations=comp.get("english_line_translations"),
            require_authored=require_authored,
            label=label,
        )
    )
    errors.extend(_validate_authored_prose_fields(comp, require_authored=require_authored, label=label))
    errors.extend(_validate_extras_list(comp.get("notes"), label=f"{label}.notes"))
    errors.extend(_validate_extras_list(comp.get("variants"), label=f"{label}.variants"))
    return errors


def validate_canonical_work(record: Any, *, require_authored: bool = True) -> list[str]:
    """Validate a canonical/curated Namdev work record matching plan §3.3."""
    if not isinstance(record, dict):
        return ["canonical work must be a JSON object"]
    errors: list[str] = []

    missing = sorted(set(CANONICAL_WORK_REQUIRED_KEYS) - set(record.keys()))
    if missing:
        errors.append(f"work missing required keys: {missing}")

    if record.get("poet") != POET_ID:
        errors.append(f"work.poet must be {POET_ID!r}, got {record.get('poet')!r}")
    if record.get("poet_name") != POET_NAME_HI:
        errors.append(f"work.poet_name must be {POET_NAME_HI!r}, got {record.get('poet_name')!r}")

    genre = record.get("genre")
    scope = record.get("scope")
    source_family = record.get("source_family")
    work_id = record.get("id")
    uid = record.get("uid")

    if not (_is_exact_int(work_id) and work_id >= 1):
        errors.append(f"work.id must be a positive integer, got {work_id!r}")
    if not (_is_exact_int(record.get("canonical_order")) and record["canonical_order"] >= 1):
        errors.append(f"work.canonical_order must be a positive integer")

    errors.extend(_validate_scope_and_family(genre, scope, source_family, label="work"))
    if genre in GENRE_LABELS and record.get("genre_label") != GENRE_LABELS[genre]:
        errors.append(
            f"work.genre_label must be {GENRE_LABELS[genre]!r} for genre {genre!r}"
        )
    errors.extend(
        validate_uid(
            uid,
            genre=genre if genre in GENRES else None,
            work_id=work_id,
            scope=scope if scope in SCOPES else None,
            source_family=source_family if source_family in SOURCE_FAMILIES else None,
        )
    )

    if scope == APPENDIX_SCOPE and record.get("group_id") != APPENDIX_GROUP_ID:
        errors.append(
            f"appendix work must set group_id={APPENDIX_GROUP_ID!r}, got {record.get('group_id')!r}"
        )

    for text_field in ("title", "theme", "theme_en", "first_line", "source_ref"):
        if not _is_nonempty_str(record.get(text_field)):
            errors.append(f"work.{text_field} must be a non-empty string")
    if isinstance(record.get("theme_en"), str) and DEVANAGARI_RE.search(record["theme_en"]):
        errors.append("work.theme_en contains Devanagari in English field")

    if genre == "shabad" and not _is_nonempty_str(record.get("raga")):
        errors.append("work.raga is required and must be non-empty for shabad works")

    if not (isinstance(record.get("source_sha256"), str) and SHA256_RE.match(record["source_sha256"])):
        errors.append("work.source_sha256 must be a 64-character lowercase hex SHA-256")
    if record.get("attribution") is not None and not _is_nonempty_str(record.get("attribution")):
        errors.append("work.attribution must be null or a non-empty string")

    origin = record.get("content_origin")
    if require_authored:
        if origin != "authored_fresh":
            errors.append("work.content_origin must be 'authored_fresh' for published/curated works")
    elif origin not in CONTENT_ORIGINS:
        errors.append(f"work.content_origin must be one of {list(CONTENT_ORIGINS)}")

    compositions = record.get("compositions")
    is_collection = compositions is not None
    if is_collection:
        if not isinstance(compositions, list) or not compositions:
            errors.append("work.compositions must be a non-empty list when present")
        else:
            seen_cids: set[str] = set()
            for idx, comp in enumerate(compositions, 1):
                c_errors = validate_composition_record(
                    comp,
                    work_uid=uid if isinstance(uid, str) else "",
                    expected_order=idx,
                    expected_genre=genre if genre in GENRES else None,
                    expected_scope=scope if scope in SCOPES else None,
                    expected_source_family=source_family if source_family in SOURCE_FAMILIES else None,
                    require_authored=require_authored,
                    label=f"work.compositions[{idx - 1}]",
                )
                errors.extend(c_errors)
                if isinstance(comp, dict) and isinstance(comp.get("composition_id"), str):
                    cid = comp["composition_id"]
                    if cid in seen_cids:
                        errors.append(f"duplicate composition_id inside work: {cid!r}")
                    seen_cids.add(cid)

    errors.extend(
        validate_line_alignment(
            record.get("lines"),
            hindi_gloss=record.get("hindi_gloss"),
            english_gloss=record.get("english_gloss"),
            hindi_line_translations=record.get("hindi_line_translations"),
            english_line_translations=record.get("english_line_translations"),
            require_authored=(require_authored and not is_collection),
            allow_empty_lines=is_collection,
            label="work",
        )
    )
    errors.extend(
        _validate_authored_prose_fields(
            record,
            require_authored=(require_authored and not is_collection),
            label="work",
        )
    )
    errors.extend(validate_sources_list(record.get("sources"), label="work"))
    errors.extend(_validate_extras_list(record.get("notes"), label="work.notes"))
    errors.extend(_validate_extras_list(record.get("variants"), label="work.variants"))
    return errors


def validate_canonical_collection_order(works: Sequence[Mapping[str, Any]]) -> list[str]:
    """Validate global UID, ``(genre, id)``, ``composition_id``, and canonical order rules."""
    errors: list[str] = []
    seen_uids: set[str] = set()
    seen_genre_ids: dict[tuple[str, int], str] = {}
    seen_orders: dict[int, str] = {}
    seen_comp_ids: set[str] = set()
    prev_order: int | None = None

    for idx, work in enumerate(works):
        if not isinstance(work, Mapping):
            errors.append(f"works[{idx}] must be an object")
            continue
        uid = work.get("uid")
        if isinstance(uid, str):
            if uid in seen_uids:
                errors.append(f"duplicate work UID: {uid!r}")
            seen_uids.add(uid)

        genre = work.get("genre")
        wid = work.get("id")
        if isinstance(genre, str) and _is_exact_int(wid):
            pair = (genre, wid)
            if pair in seen_genre_ids:
                errors.append(
                    f"route collision: ({genre!r}, {wid}) shared by {seen_genre_ids[pair]!r} and {uid!r}"
                )
            else:
                seen_genre_ids[pair] = str(uid)

        corder = work.get("canonical_order")
        if _is_exact_int(corder):
            if corder in seen_orders:
                errors.append(
                    f"duplicate canonical_order {corder}: {seen_orders[corder]!r} and {uid!r}"
                )
            else:
                seen_orders[corder] = str(uid)
            if prev_order is not None and corder <= prev_order:
                errors.append(
                    f"works out of canonical_order at {uid!r} ({corder} <= {prev_order})"
                )
            prev_order = corder

        comps = work.get("compositions")
        if isinstance(comps, list):
            for comp in comps:
                if isinstance(comp, Mapping) and isinstance(comp.get("composition_id"), str):
                    cid = comp["composition_id"]
                    if cid in seen_comp_ids:
                        errors.append(f"duplicate global composition_id: {cid!r}")
                    seen_comp_ids.add(cid)

    return errors


def validate_provenance_entry(entry: Any, *, require_locked: bool = False) -> list[str]:
    """Validate a single entry in ``data/namdev/provenance_manifest.json``."""
    if not isinstance(entry, dict):
        return ["provenance entry must be a JSON object"]
    errors: list[str] = []

    missing = sorted(set(PROVENANCE_ENTRY_REQUIRED_KEYS) - set(entry.keys()))
    if missing:
        errors.append(f"provenance entry missing required keys: {missing}")

    eid = entry.get("id")
    if not _is_nonempty_str(eid):
        errors.append("provenance.id must be a non-empty string")
    if entry.get("source_family") not in SOURCE_FAMILIES:
        errors.append(f"provenance.source_family must be one of {list(SOURCE_FAMILIES)}")
    for field in (
        "role",
        "source_url",
        "local_snapshot_path",
        "format",
        "copyright_status",
        "license_note",
        "disposition",
    ):
        if not _is_nonempty_str(entry.get(field)):
            errors.append(f"provenance.{field} must be a non-empty string")

    if not (_is_exact_int(entry.get("bytes")) and entry["bytes"] > 0):
        errors.append("provenance.bytes must be a positive integer")
    if not (isinstance(entry.get("sha256"), str) and SHA256_RE.match(entry["sha256"])):
        errors.append("provenance.sha256 must be a 64-character lowercase hex string")
    if not (isinstance(entry.get("sha1"), str) and SHA1_RE.match(entry["sha1"])):
        errors.append("provenance.sha1 must be a 40-character lowercase hex string")
    if not _is_valid_iso_utc(entry.get("captured_at")):
        errors.append("provenance.captured_at must be ISO-8601 UTC")
    if not _is_valid_iso_utc(entry.get("verified_at")):
        errors.append("provenance.verified_at must be ISO-8601 UTC")

    for bfield in ("ephemeral", "reverify_before_lock", "contains_excluded_fields"):
        if type(entry.get(bfield)) is not bool:
            errors.append(f"provenance.{bfield} must be a boolean")

    lock_status = entry.get("lock_status")
    if lock_status not in LOCK_STATUSES:
        errors.append(f"provenance.lock_status must be one of {list(LOCK_STATUSES)}")
    elif lock_status == "locked":
        if entry.get("ephemeral") is True:
            errors.append("locked provenance entry must have ephemeral=false")
        if entry.get("reverify_before_lock") is True:
            errors.append("locked provenance entry must have reverify_before_lock=false")
        lp = entry.get("local_snapshot_path")
        if isinstance(lp, str) and lp.startswith("/tmp/"):
            errors.append("locked provenance entry cannot point to ephemeral /tmp/ path")
    if require_locked and lock_status != "locked":
        errors.append(f"provenance entry {eid!r} is not locked (lock_status={lock_status!r})")

    if entry.get("contains_excluded_fields") is True:
        excluded = entry.get("excluded_fields")
        if not isinstance(excluded, list) or not excluded:
            errors.append("provenance.excluded_fields must be non-empty when contains_excluded_fields=true")

    for lfield in ("allowed_fields", "excluded_fields", "linked_anomalies"):
        errors.extend(_validate_str_list(entry.get(lfield), label=f"provenance.{lfield}"))

    secondary = entry.get("secondary_source_families")
    if secondary is not None:
        if not isinstance(secondary, list):
            errors.append("provenance.secondary_source_families must be a list")
        else:
            for idx, fam in enumerate(secondary):
                if fam not in SOURCE_FAMILIES:
                    errors.append(
                        f"provenance.secondary_source_families[{idx}] invalid: {fam!r}"
                    )
    return errors


def validate_provenance_manifest(manifest: Any, *, require_locked: bool = False) -> list[str]:
    """Validate ``data/namdev/provenance_manifest.json``."""
    if not isinstance(manifest, dict):
        return ["provenance manifest must be a JSON object"]
    errors: list[str] = []

    missing = sorted(set(PROVENANCE_TOP_REQUIRED_KEYS) - set(manifest.keys()))
    if missing:
        errors.append(f"provenance manifest missing required keys: {missing}")

    if not (_is_exact_int(manifest.get("schema_version")) and manifest["schema_version"] == SCHEMA_VERSION):
        errors.append(f"provenance manifest schema_version must be integer {SCHEMA_VERSION}")
    if manifest.get("poet_id") != POET_ID:
        errors.append(f"provenance manifest poet_id must be {POET_ID!r}")
    if not _is_nonempty_str(manifest.get("status")):
        errors.append("provenance manifest status must be a non-empty string")
    if not _is_valid_iso_utc(manifest.get("updated_at")):
        errors.append("provenance manifest updated_at must be ISO-8601 UTC")
    errors.extend(_validate_str_list(manifest.get("notes"), label="provenance.notes"))
    errors.extend(
        _validate_str_list(
            manifest.get("not_captured_pending_gaps"),
            label="provenance.not_captured_pending_gaps",
        )
    )

    sources = manifest.get("sources")
    if not isinstance(sources, list):
        errors.append("provenance manifest sources must be a list")
        return errors

    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for idx, entry in enumerate(sources):
        e_errors = validate_provenance_entry(entry, require_locked=require_locked)
        errors.extend(f"sources[{idx}]: {msg}" for msg in e_errors)
        if isinstance(entry, dict):
            eid = entry.get("id")
            if isinstance(eid, str):
                if eid in seen_ids:
                    errors.append(f"duplicate provenance entry id: {eid!r}")
                seen_ids.add(eid)
            lp = entry.get("local_snapshot_path")
            if isinstance(lp, str):
                if lp in seen_paths:
                    errors.append(f"duplicate provenance local_snapshot_path: {lp!r}")
                seen_paths.add(lp)
    return errors


def ensure_valid(errors: Sequence[str], *, context: str = "schema") -> None:
    """Raise ``SchemaError`` when ``errors`` is non-empty."""
    if errors:
        raise SchemaError(f"invalid {context}: " + "; ".join(errors))
