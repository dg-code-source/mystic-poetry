# -*- coding: utf-8 -*-
"""Deterministic Phase 3.10 staged content-gap audit for Kabir Option A.

The audit joins all six curated source-of-truth documents in
``data/kabir/canonical/curated/`` against the immutable raw extraction
collections and the frozen reconciliation census. It verifies:

* the joined candidate has the frozen 563 works / 1,746 compositions / 7,752
  main lines / 209 notes / 141 variants and all expected scope partitions;
* every curated composition maps to exactly one raw record, with verbatim
  verse lines and raw notes/variants retained only in structured fields;
* every main verse line has aligned, non-empty Hindi/English gloss and
  translation arrays;
* placeholders, circular glosses, Devanagari in English fields, missing Latin
  letters in English fields, and structural marker rows are absent;
* no work or composition has missing/pending content; and
* every curated document summary agrees with its actual content.

The report is stored at ``data/kabir/canonical/content_gap_audit.json`` and is
deterministic across reruns. Published data and Markdown content are never
modified.

Usage:
    python3 -m scripts.kabir.canonical.audit_content_gaps
    python3 -m scripts.kabir.canonical.audit_content_gaps --check
    python3 scripts/kabir/canonical/audit_content_gaps.py --check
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
from scripts.kabir.canonical import schema as S  # noqa: E402

CURATED_DIR = ROOT / "data" / "kabir" / "canonical" / "curated"
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"
RECONCILIATION_PATH = ROOT / "data" / "kabir" / "canonical" / "reconciliation.json"
OUTPUT_PATH = ROOT / "data" / "kabir" / "canonical" / "content_gap_audit.json"

SCHEMA_VERSION = S.SCHEMA_VERSION
GENERATOR = "scripts.kabir.canonical.audit_content_gaps"
REPORT_NAME = "content_gap_audit"

# Canonical genre/report order and source artifacts.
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

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
ENGLISH_LINE_FIELDS = frozenset(
    {"english_gloss", "english_line_translations"}
)
GLOSS_FIELDS = frozenset({"hindi_gloss", "english_gloss"})
LINE_FIELD_SUMMARY_KEYS = {
    "hindi_gloss": "hindi_gloss_lines",
    "english_gloss": "english_gloss_lines",
    "hindi_line_translations": "hindi_line_translation_lines",
    "english_line_translations": "english_line_translation_lines",
}

GENRE_RAW_COLLECTIONS = {
    "shabad": frozenset({"sggs_shabad"}),
    "salok": frozenset({"sggs_salok"}),
    "doha": frozenset({"popular_doha"}),
    "ramaini": frozenset({"gv_ramaini"}),
    "sakhi": frozenset({"gv_sakhi"}),
    "pad": frozenset({"gv_pad", "pad_parishisht"}),
}
WORK_METADATA_FIELDS = (
    "uid",
    "genre",
    "scope",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "commentary",
)
ALLOWED_CONTENT_ORIGINS = frozenset({"legacy_migrated", "new_authored"})

CHECK_KEYS = (
    "schema_valid",
    "unique_ids",
    "census_matches_frozen",
    "census_matches_reconciliation",
    "compositions_present",
    "line_counts_aligned",
    "line_content_nonempty",
    "no_placeholders",
    "no_circular_glosses",
    "no_english_devanagari",
    "english_has_latin",
    "structural_markers_excluded",
    "notes_variants_isolated",
    "raw_line_parity",
    "raw_record_partition",
    "summaries_consistent",
    "popular_dohas_outside_canonical",
    "no_pending_content",
)


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _relative_path(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def load_inputs() -> tuple[
    dict[str, dict[str, Any]],
    dict[str, dict[str, Any]],
    dict[str, Any],
    dict[str, Any],
]:
    """Load all curated, raw, and reconciliation inputs with a hash snapshot."""
    curated: dict[str, dict[str, Any]] = {}
    curated_snapshot: list[dict[str, Any]] = []
    for genre, filename in CURATED_FILES:
        path = CURATED_DIR / filename
        curated[genre] = _load_json(path)
        curated_snapshot.append(
            {
                "genre": genre,
                "path": _relative_path(path),
                "sha256": _sha256_file(path),
            }
        )

    raw: dict[str, dict[str, Any]] = {}
    raw_snapshot: list[dict[str, Any]] = []
    for filename in RAW_FILES:
        path = RAW_DIR / filename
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


def _empty_metrics() -> dict[str, Any]:
    return {
        "works": 0,
        "compositions": 0,
        "main_lines": 0,
        "notes": 0,
        "variants": 0,
        "editorial_frontmatter_entries": 0,
        "content_complete_compositions": 0,
        "pending_content_compositions": 0,
        "line_field_counts": {field: 0 for field in LINE_CONTENT_FIELDS},
        "work_scopes": {scope: 0 for scope in S.SCOPES},
        "composition_scopes": {scope: 0 for scope in S.SCOPES},
        "main_line_scopes": {scope: 0 for scope in S.SCOPES},
    }


def _add_metrics(target: dict[str, Any], source: Mapping[str, Any]) -> None:
    for key in (
        "works",
        "compositions",
        "main_lines",
        "notes",
        "variants",
        "editorial_frontmatter_entries",
        "content_complete_compositions",
        "pending_content_compositions",
    ):
        target[key] += source[key]
    for field in LINE_CONTENT_FIELDS:
        target["line_field_counts"][field] += source["line_field_counts"][field]
    for scope in S.SCOPES:
        target["work_scopes"][scope] += source["work_scopes"][scope]
        target["composition_scopes"][scope] += source["composition_scopes"][scope]
        target["main_line_scopes"][scope] += source["main_line_scopes"][scope]


def _add_issue(
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
    check: str | Sequence[str],
    kind: str,
    detail: str,
    *,
    path: str | None = None,
    uid: str | None = None,
    composition_id: str | None = None,
    field: str | None = None,
    line_index: int | None = None,
) -> None:
    check_names = (check,) if isinstance(check, str) else check
    for name in check_names:
        if name not in checks:
            raise KeyError(f"Unknown content audit check: {name}")
        checks[name] = False
    issue: dict[str, Any] = {"kind": kind, "detail": detail}
    if path is not None:
        issue["path"] = path
    if uid is not None:
        issue["uid"] = uid
    if composition_id is not None:
        issue["composition_id"] = composition_id
    if field is not None:
        issue["field"] = field
    if line_index is not None:
        issue["line_index"] = line_index
    issues.append(issue)


def _build_raw_index(
    raw_documents: Mapping[str, Mapping[str, Any]],
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
) -> tuple[
    dict[str, tuple[str, str, Mapping[str, Any]]],
    list[tuple[str, str, Mapping[str, Any]]],
]:
    raw_index: dict[str, tuple[str, str, Mapping[str, Any]]] = {}
    raw_entries: list[tuple[str, str, Mapping[str, Any]]] = []
    for filename in RAW_FILES:
        document = raw_documents.get(filename)
        if not isinstance(document, Mapping):
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "schema_invalid",
                f"raw document {filename!r} must be an object",
                path=f"data/kabir/canonical/raw/{filename}",
            )
            continue
        collection = document.get("collection")
        records = document.get("records")
        if not isinstance(records, list):
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "schema_invalid",
                f"raw document {filename!r} records must be a list",
                path=f"data/kabir/canonical/raw/{filename}",
            )
            continue
        for record in records:
            if not isinstance(record, Mapping):
                _add_issue(
                    issues,
                    checks,
                    "schema_valid",
                    "schema_invalid",
                    f"raw record in {filename!r} must be an object",
                    path=f"data/kabir/canonical/raw/{filename}",
                )
                continue
            composition_id = record.get("composition_id")
            if not _is_nonempty_str(composition_id):
                _add_issue(
                    issues,
                    checks,
                    "schema_valid",
                    "schema_invalid",
                    f"raw record in {filename!r} has invalid composition_id",
                    path=f"data/kabir/canonical/raw/{filename}",
                )
                continue
            if composition_id in raw_index:
                _add_issue(
                    issues,
                    checks,
                    "raw_record_partition",
                    "duplicate_raw_composition",
                    f"duplicate raw composition_id {composition_id!r}",
                    path=f"data/kabir/canonical/raw/{filename}",
                    composition_id=composition_id,
                )
                continue
            entry = (filename, str(collection), record)
            raw_index[composition_id] = entry
            raw_entries.append((composition_id, str(collection), record))
    return raw_index, raw_entries


def _check_work_metadata(
    work: Mapping[str, Any],
    genre: str,
    path: str,
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
) -> None:
    uid = work.get("uid") if _is_nonempty_str(work.get("uid")) else None
    for field in WORK_METADATA_FIELDS:
        if not _is_nonempty_str(work.get(field)):
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "missing_work_metadata",
                f"work metadata field {field!r} is empty or missing",
                path=path,
                uid=uid,
                field=field,
            )
    tags = work.get("tags")
    if not isinstance(tags, list) or not tags or not all(
        _is_nonempty_str(tag) for tag in tags
    ):
        _add_issue(
            issues,
            checks,
            "schema_valid",
            "missing_work_metadata",
            "work tags must be a non-empty list of non-empty strings",
            path=path,
            uid=uid,
            field="tags",
        )
    if work.get("genre") != genre:
        _add_issue(
            issues,
            checks,
            "schema_valid",
            "genre_mismatch",
            f"work genre {work.get('genre')!r} does not match {genre!r}",
            path=path,
            uid=uid,
            field="genre",
        )
    if work.get("scope") not in S.SCOPES:
        _add_issue(
            issues,
            checks,
            "schema_valid",
            "invalid_scope",
            f"invalid work scope {work.get('scope')!r}",
            path=path,
            uid=uid,
            field="scope",
        )
    origin = work.get("content_origin")
    if origin not in ALLOWED_CONTENT_ORIGINS:
        _add_issue(
            issues,
            checks,
            ("schema_valid", "no_pending_content"),
            "pending_or_invalid_content_origin",
            f"invalid or pending content_origin {origin!r}",
            path=path,
            uid=uid,
            field="content_origin",
        )
    sources = work.get("sources")
    if not isinstance(sources, list) or not sources:
        _add_issue(
            issues,
            checks,
            "schema_valid",
            "missing_provenance",
            "work sources must be a non-empty list",
            path=path,
            uid=uid,
            field="sources",
        )


def _check_line_content_value(
    value: Any,
    field: str,
    *,
    path: str,
    uid: str | None,
    composition_id: str | None,
    line_index: int,
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
) -> bool:
    """Validate one aligned line-content value; return True if non-empty."""
    if not isinstance(value, str) or not value.strip():
        _add_issue(
            issues,
            checks,
            "line_content_nonempty",
            "empty_line_content",
            f"{field} is empty or not a string for a main verse line",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
        return False

    english = field in ENGLISH_LINE_FIELDS
    lang = "en" if english else "hi"
    placeholder_pattern = (
        AUDIT.GLOSS_PLACEHOLDER_EN if english else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder_pattern.search(value):
        _add_issue(
            issues,
            checks,
            "no_placeholders",
            "placeholder",
            "placeholder token found in line content",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
    template_pattern = (
        AUDIT.GENERATED_TEMPLATE_EN if english else AUDIT.GENERATED_TEMPLATE_HI
    )
    if template_pattern.search(value):
        _add_issue(
            issues,
            checks,
            "no_placeholders",
            "placeholder",
            "generated template marker found in line content",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
    if (
        field in GLOSS_FIELDS
        and "(" in value
        and AUDIT.has_circular_definition(value, lang, placeholder_pattern)
    ):
        _add_issue(
            issues,
            checks,
            "no_circular_glosses",
            "circular_gloss",
            "circular gloss definition found",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
    if english and AUDIT.DEVANAGARI_RE.search(value):
        _add_issue(
            issues,
            checks,
            "no_english_devanagari",
            "english_devanagari",
            "Devanagari codepoint found in English field",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
    if english and not AUDIT.LATIN_RE.search(value):
        _add_issue(
            issues,
            checks,
            "english_has_latin",
            "missing_latin_in_english",
            "English field has no Latin letters",
            path=path,
            uid=uid,
            composition_id=composition_id,
            field=field,
            line_index=line_index,
        )
    return True


def _check_document_summary(
    document: Mapping[str, Any],
    metrics: Mapping[str, Any],
    origin_counts: Mapping[str, int],
    scope_detail: Mapping[str, Any],
    path: str,
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
) -> None:
    summary = document.get("summary")
    if not isinstance(summary, dict):
        _add_issue(
            issues,
            checks,
            "summaries_consistent",
            "summary_mismatch",
            "document summary must be an object",
            path=path,
        )
        return

    required = {
        "works": metrics["works"],
        "compositions": metrics["compositions"],
        "main_lines": metrics["main_lines"],
        "notes": metrics["notes"],
        "variants": metrics["variants"],
        **{
            LINE_FIELD_SUMMARY_KEYS[field]: metrics["line_field_counts"][field]
            for field in LINE_CONTENT_FIELDS
        },
    }
    optional = {
        "content_complete_compositions": metrics[
            "content_complete_compositions"
        ],
        "pending_content_compositions": metrics["pending_content_compositions"],
        "authored_new_works": origin_counts["new_authored"],
        "migrated_legacy_works": origin_counts["legacy_migrated"],
        "editorial_frontmatter_entries": metrics[
            "editorial_frontmatter_entries"
        ],
        "canonical_works": metrics["work_scopes"]["canonical_core"],
        "supplemental_works": metrics["work_scopes"][
            "supplemental_sggs_appendix"
        ],
        "supplemental_popular_works": metrics["work_scopes"][
            "supplemental_popular"
        ],
        "parishisht_unique_works": metrics["work_scopes"][
            "parishisht_unique"
        ],
        "parishisht_unique_compositions": scope_detail[
            "parishisht_unique_compositions"
        ],
        "parishisht_unique_main_lines": scope_detail[
            "parishisht_unique_main_lines"
        ],
        "gv_raag_works": scope_detail["gv_raag_works"],
        "gv_compositions": scope_detail["gv_compositions"],
        "gv_main_lines": scope_detail["gv_main_lines"],
        "authored_pp_compositions": scope_detail[
            "parishisht_unique_compositions"
        ],
        "pending_pp_compositions": 0,
        "pending_authored_works": 0,
        "attributed_works": scope_detail["attributed_works"],
        "source_headings": scope_detail["source_headings"],
    }
    for key, expected in required.items():
        if key not in summary:
            _add_issue(
                issues,
                checks,
                "summaries_consistent",
                "summary_mismatch",
                f"summary is missing required key {key!r}",
                path=path,
                field=key,
            )
        elif summary[key] != expected:
            _add_issue(
                issues,
                checks,
                "summaries_consistent",
                "summary_mismatch",
                f"summary[{key!r}]={summary[key]!r}; expected {expected!r}",
                path=path,
                field=key,
            )
    for key, expected in optional.items():
        if key in summary and summary[key] != expected:
            _add_issue(
                issues,
                checks,
                "summaries_consistent",
                "summary_mismatch",
                f"summary[{key!r}]={summary[key]!r}; expected {expected!r}",
                path=path,
                field=key,
            )


def _check_census_partition(
    label: str,
    actual: Mapping[str, int],
    expected: Mapping[str, int],
    issues: list[dict[str, Any]],
    checks: dict[str, bool],
    check: str,
) -> None:
    if dict(actual) != dict(expected):
        _add_issue(
            issues,
            checks,
            check,
            f"census_mismatch_{label}",
            f"{label} counts {dict(actual)!r} do not equal expected {dict(expected)!r}",
        )


def audit_inputs(
    curated_documents: Mapping[str, Mapping[str, Any]],
    raw_documents: Mapping[str, Mapping[str, Any]],
    reconciliation: Mapping[str, Any],
    snapshot: Mapping[str, Any],
) -> dict[str, Any]:
    """Run the complete content-gap audit on loaded in-memory inputs."""
    checks = {key: True for key in CHECK_KEYS}
    issues: list[dict[str, Any]] = []

    raw_index, raw_entries = _build_raw_index(
        raw_documents, issues, checks
    )

    seen_work_uids: set[str] = set()
    seen_composition_ids: set[str] = set()
    curated_composition_ids: set[str] = set()
    genre_reports: list[dict[str, Any]] = []
    totals = _empty_metrics()
    raw_total_lines = 0
    raw_total_notes = 0
    raw_total_variants = 0
    for _composition_id, _collection, record in raw_entries:
        lines = record.get("lines")
        if isinstance(lines, list):
            raw_total_lines += len(lines)
        notes = record.get("notes")
        if isinstance(notes, list):
            raw_total_notes += len(notes)
        variants = record.get("variants")
        if isinstance(variants, list):
            raw_total_variants += len(variants)

    for genre, filename in CURATED_FILES:
        path = f"data/kabir/canonical/curated/{filename}"
        document = curated_documents.get(genre)
        metrics = _empty_metrics()
        genre_report: dict[str, Any] = {
            "genre": genre,
            "path": path,
            "works": 0,
            "compositions": 0,
            "main_lines": 0,
            "notes": 0,
            "variants": 0,
            "editorial_frontmatter_entries": 0,
            "content_complete_compositions": 0,
            "pending_content_compositions": 0,
            "line_field_counts": {
                field: 0 for field in LINE_CONTENT_FIELDS
            },
            "work_scopes": {scope: 0 for scope in S.SCOPES},
            "composition_scopes": {scope: 0 for scope in S.SCOPES},
            "main_line_scopes": {scope: 0 for scope in S.SCOPES},
        }
        if not isinstance(document, Mapping):
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "schema_invalid",
                "curated document must be an object",
                path=path,
            )
            genre_reports.append(genre_report)
            continue
        if document.get("genre") != genre:
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "genre_mismatch",
                f"document genre {document.get('genre')!r} does not match {genre!r}",
                path=path,
                field="genre",
            )
        works = document.get("works")
        if not isinstance(works, list) or not works:
            _add_issue(
                issues,
                checks,
                "compositions_present",
                "missing_compositions",
                "document works must be a non-empty list",
                path=path,
                field="works",
            )
            works = []

        try:
            S.validate_works(copy.deepcopy(works))
        except S.SchemaError as exc:
            _add_issue(
                issues,
                checks,
                "schema_valid",
                "schema_invalid",
                str(exc),
                path=path,
            )

        origins = {"legacy_migrated": 0, "new_authored": 0}
        scope_detail = {
            "parishisht_unique_compositions": 0,
            "parishisht_unique_main_lines": 0,
            "gv_raag_works": 0,
            "gv_compositions": 0,
            "gv_main_lines": 0,
            "attributed_works": 0,
            "source_headings": 0,
        }
        metrics["works"] = len(works)

        for work in works:
            if not isinstance(work, Mapping):
                _add_issue(
                    issues,
                    checks,
                    "schema_valid",
                    "schema_invalid",
                    "work must be an object",
                    path=path,
                )
                continue
            uid = work.get("uid")
            if _is_nonempty_str(uid):
                if uid in seen_work_uids:
                    _add_issue(
                        issues,
                        checks,
                        "unique_ids",
                        "duplicate_work_uid",
                        f"duplicate work uid {uid!r}",
                        path=path,
                        uid=uid,
                    )
                seen_work_uids.add(uid)
            else:
                uid = None

            _check_work_metadata(work, genre, path, issues, checks)
            scope = work.get("scope")
            if scope not in S.SCOPES:
                scope = None
            if work.get("content_origin") in ALLOWED_CONTENT_ORIGINS:
                origins[work["content_origin"]] += 1
            if scope is not None:
                metrics["work_scopes"][scope] += 1
            if work.get("attribution") not in (None, {}):
                scope_detail["attributed_works"] += 1
            if genre == "pad" and scope == "canonical_core":
                scope_detail["gv_raag_works"] += 1

            frontmatter = work.get("editorial_frontmatter")
            if isinstance(frontmatter, list):
                metrics["editorial_frontmatter_entries"] += len(frontmatter)
            elif frontmatter is not None:
                _add_issue(
                    issues,
                    checks,
                    "schema_valid",
                    "schema_invalid",
                    "editorial_frontmatter must be a list",
                    path=path,
                    uid=uid,
                    field="editorial_frontmatter",
                )

            compositions = work.get("compositions")
            if not isinstance(compositions, list) or not compositions:
                _add_issue(
                    issues,
                    checks,
                    "compositions_present",
                    "missing_compositions",
                    "work must contain at least one composition",
                    path=path,
                    uid=uid,
                    field="compositions",
                )
                compositions = []

            work_lines_expected: list[Any] = []
            for composition in compositions:
                if not isinstance(composition, Mapping):
                    _add_issue(
                        issues,
                        checks,
                        "schema_valid",
                        "schema_invalid",
                        "composition must be an object",
                        path=path,
                        uid=uid,
                    )
                    continue
                composition_id = composition.get("composition_id")
                if not _is_nonempty_str(composition_id):
                    _add_issue(
                        issues,
                        checks,
                        "schema_valid",
                        "schema_invalid",
                        "composition_id is missing or invalid",
                        path=path,
                        uid=uid,
                    )
                    composition_id = None
                else:
                    if composition_id in seen_composition_ids:
                        _add_issue(
                            issues,
                            checks,
                            "unique_ids",
                            "duplicate_composition_id",
                            f"duplicate composition_id {composition_id!r}",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                        )
                    seen_composition_ids.add(composition_id)
                    curated_composition_ids.add(composition_id)

                effective_scope = composition.get("scope", scope)
                if effective_scope not in S.SCOPES:
                    effective_scope = None
                else:
                    metrics["composition_scopes"][effective_scope] += 1

                lines = composition.get("lines")
                if not isinstance(lines, list) or not lines:
                    _add_issue(
                        issues,
                        checks,
                        "compositions_present",
                        "missing_composition_content",
                        "composition must have at least one main verse line",
                        path=path,
                        uid=uid,
                        composition_id=composition_id,
                        field="lines",
                    )
                    lines = []
                else:
                    work_lines_expected.extend(lines)
                    if scope is not None:
                        metrics["main_line_scopes"][scope] += len(lines)
                    if genre == "pad" and scope == "canonical_core":
                        scope_detail["gv_main_lines"] += len(lines)
                    if effective_scope == "parishisht_unique":
                        scope_detail["parishisht_unique_main_lines"] += len(
                            lines
                        )
                    if genre == "pad" and effective_scope == "parishisht_unique":
                        scope_detail["parishisht_unique_compositions"] += 1
                    if genre == "pad" and scope == "canonical_core":
                        scope_detail["gv_compositions"] += 1
                    for line_index, line in enumerate(lines):
                        if not _is_nonempty_str(line):
                            _add_issue(
                                issues,
                                checks,
                                "line_content_nonempty",
                                "empty_main_line",
                                "main verse line is empty or not a string",
                                path=path,
                                uid=uid,
                                composition_id=composition_id,
                                field="lines",
                                line_index=line_index,
                            )
                        elif AUDIT.is_kabir_structural(line):
                            _add_issue(
                                issues,
                                checks,
                                "structural_markers_excluded",
                                "structural_marker_in_main_lines",
                                "structural note/marker found in main verse lines",
                                path=path,
                                uid=uid,
                                composition_id=composition_id,
                                field="lines",
                                line_index=line_index,
                            )

                metrics["compositions"] += 1
                metrics["main_lines"] += len(lines)

                headings = composition.get("source_headings")
                if isinstance(headings, list):
                    scope_detail["source_headings"] += len(headings)

                notes = composition.get("notes", [])
                if isinstance(notes, list):
                    metrics["notes"] += len(notes)
                else:
                    _add_issue(
                        issues,
                        checks,
                        "notes_variants_isolated",
                        "notes_variants_mismatch_raw",
                        "composition notes must be a list",
                        path=path,
                        uid=uid,
                        composition_id=composition_id,
                        field="notes",
                    )
                    notes = []
                variants = composition.get("variants", [])
                if isinstance(variants, list):
                    metrics["variants"] += len(variants)
                else:
                    _add_issue(
                        issues,
                        checks,
                        "notes_variants_isolated",
                        "notes_variants_mismatch_raw",
                        "composition variants must be a list",
                        path=path,
                        uid=uid,
                        composition_id=composition_id,
                        field="variants",
                    )
                    variants = []

                raw_entry = (
                    raw_index.get(composition_id)
                    if composition_id is not None
                    else None
                )
                raw_record = None
                if composition_id is not None and raw_entry is None:
                    _add_issue(
                        issues,
                        checks,
                        "raw_record_partition",
                        "missing_raw_composition",
                        "curated composition has no raw source record",
                        path=path,
                        uid=uid,
                        composition_id=composition_id,
                    )
                elif raw_entry is not None:
                    _raw_filename, raw_collection, raw_record = raw_entry
                    if raw_collection not in GENRE_RAW_COLLECTIONS[genre]:
                        _add_issue(
                            issues,
                            checks,
                            "raw_record_partition",
                            "raw_collection_mismatch",
                            f"raw collection {raw_collection!r} is invalid for genre {genre!r}",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field="collection",
                        )
                    raw_lines = raw_record.get("lines")
                    if isinstance(raw_lines, list) and lines != raw_lines:
                        _add_issue(
                            issues,
                            checks,
                            "raw_line_parity",
                            "line_text_mismatch_raw",
                            "curated main lines differ from raw record lines",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field="lines",
                        )
                    if notes != raw_record.get("notes", []):
                        _add_issue(
                            issues,
                            checks,
                            "notes_variants_isolated",
                            "notes_variants_mismatch_raw",
                            "curated notes differ from raw record notes",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field="notes",
                        )
                    if variants != raw_record.get("variants", []):
                        _add_issue(
                            issues,
                            checks,
                            "notes_variants_isolated",
                            "notes_variants_mismatch_raw",
                            "curated variants differ from raw record variants",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field="variants",
                        )

                complete = True
                for field in LINE_CONTENT_FIELDS:
                    values = composition.get(field)
                    if not isinstance(values, list):
                        complete = False
                        _add_issue(
                            issues,
                            checks,
                            ("line_counts_aligned", "line_content_nonempty"),
                            "line_count_mismatch",
                            f"{field} must be an aligned list",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field=field,
                        )
                        continue
                    metrics["line_field_counts"][field] += len(values)
                    if len(values) != len(lines):
                        complete = False
                        _add_issue(
                            issues,
                            checks,
                            "line_counts_aligned",
                            "line_count_mismatch",
                            f"{field} has {len(values)} entries for {len(lines)} lines",
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            field=field,
                        )
                    for line_index in range(len(lines)):
                        value = (
                            values[line_index]
                            if line_index < len(values)
                            else None
                        )
                        if not _check_line_content_value(
                            value,
                            field,
                            path=path,
                            uid=uid,
                            composition_id=composition_id,
                            line_index=line_index,
                            issues=issues,
                            checks=checks,
                        ):
                            complete = False
                if complete:
                    metrics["content_complete_compositions"] += 1
                else:
                    metrics["pending_content_compositions"] += 1

            work_lines = work.get("lines")
            if isinstance(work_lines, list) and work_lines != work_lines_expected:
                _add_issue(
                    issues,
                    checks,
                    "line_counts_aligned",
                    "work_lines_mismatch",
                    "work lines do not equal concatenated composition lines",
                    path=path,
                    uid=uid,
                    field="lines",
                )

        if metrics["pending_content_compositions"]:
            _add_issue(
                issues,
                checks,
                "no_pending_content",
                "pending_content",
                f"{metrics['pending_content_compositions']} composition(s) lack complete content",
                path=path,
            )

        _check_document_summary(
            document,
            metrics,
            origins,
            scope_detail,
            path,
            issues,
            checks,
        )
        _add_metrics(totals, metrics)
        genre_report = {
            "genre": genre,
            "path": path,
            **metrics,
        }
        genre_reports.append(genre_report)

    # Frozen census and reconciliation comparisons.
    actual_work_by_genre = {
        report["genre"]: report["works"] for report in genre_reports
    }
    actual_composition_by_genre = {
        report["genre"]: report["compositions"] for report in genre_reports
    }
    actual_line_by_genre = {
        report["genre"]: report["main_lines"] for report in genre_reports
    }
    actual_note_by_genre = {
        report["genre"]: report["notes"] for report in genre_reports
    }
    actual_variant_by_genre = {
        report["genre"]: report["variants"] for report in genre_reports
    }
    _check_census_partition(
        "works_by_genre",
        actual_work_by_genre,
        S.TARGET_READER_WORK_COUNTS,
        issues,
        checks,
        "census_matches_frozen",
    )
    _check_census_partition(
        "compositions_by_genre",
        actual_composition_by_genre,
        S.TARGET_READER_COMPOSITION_COUNTS,
        issues,
        checks,
        "census_matches_frozen",
    )
    _check_census_partition(
        "main_lines_by_genre",
        actual_line_by_genre,
        S.TARGET_READER_MAIN_LINE_COUNTS,
        issues,
        checks,
        "census_matches_frozen",
    )
    _check_census_partition(
        "notes_by_genre",
        actual_note_by_genre,
        S.TARGET_READER_NOTE_COUNTS,
        issues,
        checks,
        "census_matches_frozen",
    )
    _check_census_partition(
        "variants_by_genre",
        actual_variant_by_genre,
        S.TARGET_READER_VARIANT_COUNTS,
        issues,
        checks,
        "census_matches_frozen",
    )
    for label, actual, expected in (
        ("works", totals["works"], S.TARGET_READER_WORK_TOTAL),
        (
            "compositions",
            totals["compositions"],
            S.TARGET_READER_COMPOSITION_TOTAL,
        ),
        ("main_lines", totals["main_lines"], S.TARGET_READER_MAIN_LINE_TOTAL),
        ("notes", totals["notes"], S.TARGET_READER_NOTE_TOTAL),
        ("variants", totals["variants"], S.TARGET_READER_VARIANT_TOTAL),
        (
            "work_scopes",
            totals["work_scopes"],
            S.TARGET_READER_WORK_SCOPE_COUNTS,
        ),
        (
            "composition_scopes",
            totals["composition_scopes"],
            S.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
        ),
        (
            "main_line_scopes",
            totals["main_line_scopes"],
            S.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
        ),
    ):
        _check_census_partition(
            f"total_{label}",
            actual if isinstance(actual, Mapping) else {"value": actual},
            expected if isinstance(expected, Mapping) else {"value": expected},
            issues,
            checks,
            "census_matches_frozen",
        )

    manifest = None
    if isinstance(reconciliation, Mapping):
        census = reconciliation.get("census")
        if isinstance(census, Mapping):
            candidate = census.get("manifest")
            if isinstance(candidate, Mapping):
                manifest = candidate
    if manifest is None:
        _add_issue(
            issues,
            checks,
            "census_matches_reconciliation",
            "census_mismatch_reconciliation",
            "reconciliation census.manifest is missing or invalid",
        )
    else:
        for manifest_key, actual, expected in (
            (
                "work_counts_by_genre",
                actual_work_by_genre,
                S.TARGET_READER_WORK_COUNTS,
            ),
            (
                "composition_counts_by_genre",
                actual_composition_by_genre,
                S.TARGET_READER_COMPOSITION_COUNTS,
            ),
            (
                "main_line_counts_by_genre",
                actual_line_by_genre,
                S.TARGET_READER_MAIN_LINE_COUNTS,
            ),
            (
                "note_counts_by_genre",
                actual_note_by_genre,
                S.TARGET_READER_NOTE_COUNTS,
            ),
            (
                "variant_counts_by_genre",
                actual_variant_by_genre,
                S.TARGET_READER_VARIANT_COUNTS,
            ),
            (
                "work_counts_by_scope",
                totals["work_scopes"],
                S.TARGET_READER_WORK_SCOPE_COUNTS,
            ),
            (
                "composition_counts_by_scope",
                totals["composition_scopes"],
                S.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
            ),
            (
                "main_line_counts_by_scope",
                totals["main_line_scopes"],
                S.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
            ),
        ):
            stored = manifest.get(manifest_key)
            if dict(actual) != dict(expected) or stored != dict(expected):
                _add_issue(
                    issues,
                    checks,
                    "census_matches_reconciliation",
                    "census_mismatch_reconciliation",
                    f"reconciliation manifest {manifest_key!r} disagrees with actual/frozen counts",
                )
        for manifest_key, expected in (
            ("work_total", S.TARGET_READER_WORK_TOTAL),
            ("composition_total", S.TARGET_READER_COMPOSITION_TOTAL),
            ("main_line_total", S.TARGET_READER_MAIN_LINE_TOTAL),
            ("note_total", S.TARGET_READER_NOTE_TOTAL),
            ("variant_total", S.TARGET_READER_VARIANT_TOTAL),
        ):
            actual_total = {
                "work_total": totals["works"],
                "composition_total": totals["compositions"],
                "main_line_total": totals["main_lines"],
                "note_total": totals["notes"],
                "variant_total": totals["variants"],
            }[manifest_key]
            if actual_total != expected or manifest.get(manifest_key) != expected:
                _add_issue(
                    issues,
                    checks,
                    "census_matches_reconciliation",
                    "census_mismatch_reconciliation",
                    f"reconciliation manifest {manifest_key!r} disagrees with actual/frozen counts",
                )

    # Raw-only records must be exactly the linked PP/SP records that are not
    # reader compositions.
    raw_only = [
        (composition_id, collection, record)
        for composition_id, collection, record in raw_entries
        if composition_id not in curated_composition_ids
    ]
    raw_only_by_collection: dict[str, int] = {}
    raw_only_lines = 0
    for _cid, collection, record in raw_only:
        raw_only_by_collection[collection] = (
            raw_only_by_collection.get(collection, 0) + 1
        )
        lines = record.get("lines")
        if isinstance(lines, list):
            raw_only_lines += len(lines)
    expected_raw_only = {
        "pad_parishisht": S.TARGET_PP_LINKED_TOTAL_COUNT,
        "sakhi_parishisht": S.TARGET_SP_LINKED_COUNT,
    }
    expected_raw_only_lines = (
        S.TARGET_PAD_PARISHISHT_LINE_COUNT
        - S.TARGET_PP_UNIQUE_LINE_COUNT
        + S.TARGET_SAKHI_PARISHISHT_LINE_COUNT
    )
    if (
        raw_only_by_collection != expected_raw_only
        or len(raw_only) != sum(expected_raw_only.values())
        or raw_only_lines != expected_raw_only_lines
    ):
        _add_issue(
            issues,
            checks,
            "raw_record_partition",
            "raw_partition_mismatch",
            "unused raw records must be exactly 172 linked PP + 192 linked SP "
            f"records / {expected_raw_only_lines} lines; got "
            f"{raw_only_by_collection} / {len(raw_only)} records / {raw_only_lines} lines",
        )

    # Popular dohas must remain supplemental and outside canonical counts.
    doha_document = curated_documents.get("doha")
    if isinstance(doha_document, Mapping):
        doha_summary = doha_document.get("summary")
        doha_summary = doha_summary if isinstance(doha_summary, dict) else {}
        if (
            doha_document.get("scope") != "supplemental_popular"
            or doha_summary.get("canonical_works") != 0
            or doha_summary.get("supplemental_popular_works")
            != S.TARGET_POPULAR_DOHA_COUNT
            or any(
                work.get("scope") != "supplemental_popular"
                for work in doha_document.get("works", [])
                if isinstance(work, Mapping)
            )
        ):
            _add_issue(
                issues,
                checks,
                "popular_dohas_outside_canonical",
                "popular_doha_scope_mismatch",
                "popular dohas must be supplemental_popular with canonical_works=0",
                path="data/kabir/canonical/curated/popular_dohas.json",
            )
    elif "doha" not in curated_documents:
        _add_issue(
            issues,
            checks,
            "popular_dohas_outside_canonical",
            "popular_doha_scope_mismatch",
            "popular doha document is missing",
            path="data/kabir/canonical/curated/popular_dohas.json",
        )

    issues.sort(
        key=lambda item: (
            item.get("kind", ""),
            item.get("path", ""),
            item.get("composition_id", ""),
            item.get("field", ""),
            item.get("line_index", -1)
            if isinstance(item.get("line_index"), int)
            else -1,
            item.get("uid", ""),
            item.get("detail", ""),
        )
    )
    ok = not issues and all(checks.values())
    return {
        "report": REPORT_NAME,
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "source_snapshot": snapshot,
        "genres": genre_reports,
        "totals": {
            **totals,
            "raw_records": len(raw_entries),
            "raw_main_lines": raw_total_lines,
            "raw_notes": raw_total_notes,
            "raw_variants": raw_total_variants,
            "linked_raw_only_records": len(raw_only),
            "linked_raw_only_main_lines": raw_only_lines,
            "linked_raw_only_by_collection": raw_only_by_collection,
        },
        "checks": checks,
        "issues": issues,
        "ok": ok,
    }


def build_content_gap_audit() -> dict[str, Any]:
    curated, raw, reconciliation, snapshot = load_inputs()
    return audit_inputs(curated, raw, reconciliation, snapshot)


def serialize_content_gap_audit(report: Mapping[str, Any]) -> str:
    return json.dumps(report, ensure_ascii=False, indent=2) + "\n"


def write_content_gap_audit(
    report: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if report is None:
        report = build_content_gap_audit()
    if output_path is None:
        output_path = OUTPUT_PATH
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_content_gap_audit(report), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.audit_content_gaps [--check]",
            file=sys.stderr,
        )
        return 2
    report = build_content_gap_audit()
    serialized = serialize_content_gap_audit(report)
    summary = report["totals"]
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Content gap audit: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Content gap audit: FAIL (committed content_gap_audit.json is "
                "stale or differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        if not report["ok"]:
            print(
                f"Content gap audit: FAIL ({len(report['issues'])} issue(s))",
                file=sys.stderr,
            )
            for issue in report["issues"][:20]:
                print(
                    f"  {issue['kind']}: {issue['detail']}",
                    file=sys.stderr,
                )
            return 1
        print(
            "Content gap audit: PASS --check "
            f"({summary['works']} works; {summary['compositions']} compositions; "
            f"{summary['main_lines']} main lines; "
            f"{summary['content_complete_compositions']} complete; "
            f"{summary['pending_content_compositions']} pending; "
            f"{len(report['issues'])} issues) -> {OUTPUT_PATH}"
        )
        return 0
    write_content_gap_audit(report)
    if not report["ok"]:
        print(
            f"Content gap audit: FAIL ({len(report['issues'])} issue(s)) -> "
            f"{OUTPUT_PATH}",
            file=sys.stderr,
        )
        for issue in report["issues"][:20]:
            print(
                f"  {issue['kind']}: {issue['detail']}",
                file=sys.stderr,
            )
        return 1
    print(
        "Content gap audit: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} main lines; "
        f"{summary['content_complete_compositions']} complete; "
        f"{summary['pending_content_compositions']} pending; "
        f"{len(report['issues'])} issues; "
        f"{summary['notes']} notes; {summary['variants']} variants) -> "
        f"{OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
