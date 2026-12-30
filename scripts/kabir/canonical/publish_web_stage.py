# -*- coding: utf-8 -*-
"""Deterministic Phase 4.2 staged web data/manifest publisher for Kabir Option A.

Reads the completed canonical dataset (``data/kabir/canonical/kabir_canonical.json``)
and emits application-compatible staged reader files under
``data/kabir/canonical/staged/``:

* ``kabir_data.json`` — UID-keyed reader work records with flattened
  line-aligned content arrays plus canonical scope/provenance/notes/variants/
  attribution/composition metadata;
* ``kabir_data.js`` — ``window.KABIR_DATA`` assignment whose JSON payload is
  byte-identical to ``kabir_data.json`` (minus the file's trailing newline);
* ``kabir_manifest.js`` — ``window.KABIR_MANIFEST`` entries in canonical
  display order with the exact same UIDs and accurate per-genre/scope counts.

It also writes a deterministic parity report at
``data/kabir/canonical/web_stage_report.json``. Published files under
``data/kabir/`` and ``content/kabir/`` are never touched.

Usage:
    python3 -m scripts.kabir.canonical.publish_web_stage
    python3 -m scripts.kabir.canonical.publish_web_stage --check
    python3 scripts/kabir/canonical/publish_web_stage.py --check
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

from scripts.kabir.canonical import build_canonical, schema as S  # noqa: E402

CANONICAL_PATH = ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
CANONICAL_SHA256 = (
    "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
)
STAGE_DIR = ROOT / "data" / "kabir" / "canonical" / "staged"
DATA_JSON_PATH = STAGE_DIR / "kabir_data.json"
DATA_JS_PATH = STAGE_DIR / "kabir_data.js"
MANIFEST_JS_PATH = STAGE_DIR / "kabir_manifest.js"
REPORT_PATH = ROOT / "data" / "kabir" / "canonical" / "web_stage_report.json"
LIVE_DATA_DIR = ROOT / "data" / "kabir"

SCHEMA_VERSION = S.SCHEMA_VERSION
GENERATOR = "scripts.kabir.canonical.publish_web_stage"
REPORT_NAME = "web_stage_report"

POET = build_canonical.POET
POET_NAME = build_canonical.POET_NAME
GENRE_ORDER = tuple(S.WORK_GENRES)
GENRE_LABELS = dict(build_canonical.GENRE_LABELS)
CONTENT_ORIGINS = tuple(build_canonical.CONTENT_ORIGINS)
LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)

WEB_WORK_KEY_ORDER = (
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
    "lines",
    "hindi_gloss",
    "english_gloss",
    "hindi_translation",
    "english_translation",
    "translation_hindi",
    "translation_english",
    "hindi_line_translations",
    "english_line_translations",
    "commentary",
    "tags",
    "sources",
    "editorial_frontmatter",
    "legacy_uids",
    "notes",
    "variants",
    "attribution",
    "compositions",
)
MANIFEST_KEY_ORDER = (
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
)
CHECK_KEYS = (
    "canonical_source_pinned",
    "data_js_json_exact_parity",
    "manifest_js_payload_valid",
    "manifest_data_uid_parity",
    "manifest_order_matches_data",
    "counts_match_frozen_census",
    "genre_labels_accurate",
    "line_arrays_aligned",
    "manifest_counts_match_works",
    "notes_variants_match_census",
)


class WebStageError(ValueError):
    """Raised when canonical input or staged web output is invalid."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise WebStageError(message)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_text(text: str) -> str:
    return _sha256_bytes(text.encode("utf-8"))


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _relative_default(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _json_payload(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2)


def _data_js_header(work_count: int) -> str:
    return (
        "/**\n"
        f" * Sant Kabir Das Master Data Store ({work_count} Works; "
        "Canonical Staged Build)\n"
        " */\n"
        "window.KABIR_DATA = "
    )


def _manifest_js_header(work_count: int) -> str:
    return (
        "/**\n"
        f" * Sant Kabir Das Master Manifest ({work_count} Works; "
        "Canonical Staged Build)\n"
        " */\n"
        "window.KABIR_MANIFEST = "
    )


def serialize_data_json(data: Mapping[str, Any]) -> str:
    return _json_payload(data) + "\n"


def serialize_data_js(data: Mapping[str, Any]) -> str:
    return _data_js_header(len(data)) + _json_payload(data) + ";\n"


def serialize_manifest_js(manifest: Sequence[Mapping[str, Any]]) -> str:
    return _manifest_js_header(len(manifest)) + _json_payload(manifest) + ";\n"


def serialize_report(report: Mapping[str, Any]) -> str:
    return _json_payload(report) + "\n"


def load_canonical(path: Path | None = None) -> dict[str, Any]:
    source_path = CANONICAL_PATH if path is None else Path(path)
    _require(source_path.is_file(), f"canonical dataset missing: {source_path}")
    digest = _sha256_file(source_path)
    _require(
        digest == CANONICAL_SHA256,
        "canonical dataset hash mismatch: "
        f"expected {CANONICAL_SHA256}, found {digest}",
    )
    try:
        document = json.loads(source_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise WebStageError(f"cannot parse canonical dataset: {exc}") from exc
    build_canonical.validate_canonical_document(document)
    return document


def _flatten_composition_lines(
    work: Mapping[str, Any], field: str
) -> list[str]:
    values: list[str] = []
    for composition in work["compositions"]:
        values.extend(copy.deepcopy(composition[field]))
    return values


def _work_note_count(work: Mapping[str, Any]) -> int:
    return len(work["notes"]) + sum(
        len(composition["notes"]) for composition in work["compositions"]
    )


def _work_variant_count(work: Mapping[str, Any]) -> int:
    return len(work["variants"]) + sum(
        len(composition["variants"]) for composition in work["compositions"]
    )


def _expected_work_keys(work: Mapping[str, Any]) -> tuple[str, ...]:
    optional = {
        key for key in ("editorial_frontmatter", "legacy_uids") if key in work
    }
    return tuple(
        key
        for key in WEB_WORK_KEY_ORDER
        if key not in ("editorial_frontmatter", "legacy_uids")
        or key in optional
    )


def _build_web_work(work: Mapping[str, Any]) -> dict[str, Any]:
    lines = list(work["lines"])
    flattened = {
        field: _flatten_composition_lines(work, field)
        for field in LINE_CONTENT_FIELDS
    }
    _require(
        all(len(values) == len(lines) for values in flattened.values()),
        f"work {work['uid']!r} line content arrays are not line-aligned",
    )
    hindi_line = flattened["hindi_line_translations"]
    english_line = flattened["english_line_translations"]
    if "hindi_translation" in work:
        hindi_translation = work["hindi_translation"]
    else:
        hindi_translation = "\n".join(hindi_line)
    if "english_translation" in work:
        english_translation = work["english_translation"]
    else:
        english_translation = "\n".join(english_line)
    _require(
        isinstance(hindi_translation, str) and bool(hindi_translation.strip()),
        f"work {work['uid']!r} Hindi translation must be non-empty",
    )
    _require(
        isinstance(english_translation, str)
        and bool(english_translation.strip()),
        f"work {work['uid']!r} English translation must be non-empty",
    )

    values: dict[str, Any] = {
        "uid": work["uid"],
        "id": work["id"],
        "poet": work["poet"],
        "poet_name": work["poet_name"],
        "genre": work["genre"],
        "genre_label": work["genre_label"],
        "scope": work["scope"],
        "canonical_order": work["canonical_order"],
        "content_origin": work["content_origin"],
        "title": work["title"],
        "theme": work["theme"],
        "theme_en": work["theme_en"],
        "first_line": work["first_line"],
        "lines": lines,
        "hindi_gloss": flattened["hindi_gloss"],
        "english_gloss": flattened["english_gloss"],
        "hindi_translation": hindi_translation,
        "english_translation": english_translation,
        "translation_hindi": hindi_translation,
        "translation_english": english_translation,
        "hindi_line_translations": hindi_line,
        "english_line_translations": english_line,
        "commentary": work["commentary"],
        "tags": copy.deepcopy(work["tags"]),
        "sources": copy.deepcopy(work["sources"]),
        "notes": copy.deepcopy(work["notes"]),
        "variants": copy.deepcopy(work["variants"]),
        "attribution": copy.deepcopy(work["attribution"]),
        "compositions": copy.deepcopy(work["compositions"]),
    }
    if "editorial_frontmatter" in work:
        values["editorial_frontmatter"] = copy.deepcopy(
            work["editorial_frontmatter"]
        )
    if "legacy_uids" in work:
        values["legacy_uids"] = copy.deepcopy(work["legacy_uids"])
    return {
        key: values[key]
        for key in WEB_WORK_KEY_ORDER
        if key in values
    }


def _build_manifest_entry(work: Mapping[str, Any]) -> dict[str, Any]:
    attribution = work.get("attribution")
    values = {
        "uid": work["uid"],
        "poet": work["poet"],
        "poet_name": work["poet_name"],
        "genre": work["genre"],
        "genre_label": work["genre_label"],
        "scope": work["scope"],
        "canonical_order": work["canonical_order"],
        "id": work["id"],
        "title": work["title"],
        "theme": work["theme"],
        "theme_en": work["theme_en"],
        "first_line": work["first_line"],
        "composition_count": len(work["compositions"]),
        "line_count": len(work["lines"]),
        "note_count": _work_note_count(work),
        "variant_count": _work_variant_count(work),
        "content_origin": work["content_origin"],
        "supplemental": work["scope"] != "canonical_core",
        "attribution_author": (
            attribution["author"] if isinstance(attribution, Mapping) else None
        ),
    }
    return {key: values[key] for key in MANIFEST_KEY_ORDER}


def build_stage_data(document: Mapping[str, Any]) -> dict[str, Any]:
    _validate_canonical_document(document)
    data: dict[str, Any] = {}
    for work in document["works"]:
        uid = work["uid"]
        _require(uid not in data, f"duplicate canonical work uid {uid!r}")
        data[uid] = _build_web_work(work)
    return data


def build_stage_manifest(
    document: Mapping[str, Any],
) -> list[dict[str, Any]]:
    _validate_canonical_document(document)
    return [_build_manifest_entry(work) for work in document["works"]]


def _validate_canonical_document(document: Any) -> dict[str, Any]:
    try:
        build_canonical.validate_canonical_document(document)
    except (build_canonical.CanonicalBuildError, S.SchemaError) as exc:
        raise WebStageError(str(exc)) from exc
    _require(
        isinstance(document, Mapping),
        "canonical dataset must be an object",
    )
    metadata = document.get("metadata")
    _require(
        isinstance(metadata, Mapping),
        "canonical metadata must be an object",
    )
    _require(
        metadata.get("poet") == POET,
        "canonical metadata poet mismatch",
    )
    _require(
        metadata.get("poet_name") == POET_NAME,
        "canonical metadata poet_name mismatch",
    )
    _require(
        metadata.get("genre_labels") == GENRE_LABELS,
        "canonical metadata genre_labels mismatch",
    )
    return document


def _empty_counts(keys: Sequence[str]) -> dict[str, int]:
    return {key: 0 for key in keys}


def validate_web_stage(
    document: Mapping[str, Any],
    data: Any,
    manifest: Any,
) -> dict[str, Any]:
    """Deep-validate staged data/manifest against canonical source and census."""
    _validate_canonical_document(document)
    works = document["works"]
    expected_uids = [work["uid"] for work in works]
    expected_count = len(works)
    _require(
        expected_count == S.TARGET_READER_WORK_TOTAL,
        "canonical work count disagrees with frozen manifest total",
    )
    _require(isinstance(data, dict), "staged data must be a UID-keyed object")
    _require(
        list(data.keys()) == expected_uids,
        "staged data keys/order do not match canonical work order",
    )
    _require(
        isinstance(manifest, list),
        "staged manifest must be a list",
    )
    _require(
        len(manifest) == expected_count,
        "staged manifest length disagrees with canonical works",
    )
    manifest_uids = [
        entry.get("uid") if isinstance(entry, Mapping) else None
        for entry in manifest
    ]
    _require(
        manifest_uids == list(data.keys()),
        "manifest/data UID parity or display order mismatch",
    )

    works_by_genre = _empty_counts(GENRE_ORDER)
    compositions_by_genre = _empty_counts(GENRE_ORDER)
    main_lines_by_genre = _empty_counts(GENRE_ORDER)
    notes_by_genre = _empty_counts(GENRE_ORDER)
    variants_by_genre = _empty_counts(GENRE_ORDER)
    works_by_scope = _empty_counts(S.SCOPES)
    compositions_by_scope = _empty_counts(S.SCOPES)
    main_lines_by_scope = _empty_counts(S.SCOPES)
    works_by_origin = _empty_counts(CONTENT_ORIGINS)
    totals = {
        "works": 0,
        "compositions": 0,
        "main_lines": 0,
        "notes": 0,
        "variants": 0,
        "editorial_frontmatter_entries": 0,
    }

    manifest_compositions = 0
    manifest_lines = 0
    manifest_notes = 0
    manifest_variants = 0

    for work, entry in zip(works, manifest):
        uid = work["uid"]
        record = data[uid]
        _require(
            isinstance(record, dict),
            f"staged data record {uid!r} must be an object",
        )
        expected_keys = _expected_work_keys(work)
        _require(
            tuple(record.keys()) == expected_keys,
            f"staged data record {uid!r} key set/order mismatch",
        )

        direct_fields = (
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
            "compositions",
        )
        for field in direct_fields:
            _require(
                record[field] == work[field],
                f"staged data record {uid!r} field {field!r} mismatch",
            )
        for optional in ("editorial_frontmatter", "legacy_uids"):
            if optional in work:
                _require(
                    record.get(optional) == work[optional],
                    f"staged data record {uid!r} field {optional!r} mismatch",
                )
            else:
                _require(
                    optional not in record,
                    f"staged data record {uid!r} unexpectedly has {optional!r}",
                )

        _require(
            record["genre_label"] == GENRE_LABELS[work["genre"]],
            f"work {uid!r} genre_label is inaccurate",
        )
        lines = record["lines"]
        _require(
            isinstance(lines, list) and bool(lines),
            f"work {uid!r} lines must be a non-empty list",
        )
        _require(
            lines == work["lines"],
            f"work {uid!r} flat lines disagree with canonical work",
        )
        for field in LINE_CONTENT_FIELDS:
            values = record[field]
            _require(
                isinstance(values, list) and len(values) == len(lines),
                f"work {uid!r} field {field!r} is not line-aligned",
            )
            _require(
                all(isinstance(value, str) and value.strip() for value in values),
                f"work {uid!r} field {field!r} has empty content",
            )
            expected_values = [
                value
                for composition in work["compositions"]
                for value in composition[field]
            ]
            _require(
                values == expected_values,
                f"work {uid!r} flattened {field!r} disagrees with compositions",
            )
        expected_hi = (
            work["hindi_translation"]
            if "hindi_translation" in work
            else "\n".join(record["hindi_line_translations"])
        )
        expected_en = (
            work["english_translation"]
            if "english_translation" in work
            else "\n".join(record["english_line_translations"])
        )
        _require(
            record["hindi_translation"] == expected_hi
            and record["translation_hindi"] == expected_hi,
            f"work {uid!r} Hindi translation mirror mismatch",
        )
        _require(
            record["english_translation"] == expected_en
            and record["translation_english"] == expected_en,
            f"work {uid!r} English translation mirror mismatch",
        )
        _require(
            isinstance(entry, dict)
            and tuple(entry.keys()) == MANIFEST_KEY_ORDER,
            f"manifest entry {uid!r} key set/order mismatch",
        )
        expected_entry = _build_manifest_entry(work)
        _require(
            entry == expected_entry,
            f"manifest entry {uid!r} disagrees with canonical work",
        )

        genre = work["genre"]
        scope = work["scope"]
        origin = work["content_origin"]
        works_by_genre[genre] += 1
        compositions_by_genre[genre] += len(work["compositions"])
        main_lines_by_genre[genre] += len(lines)
        note_count = _work_note_count(work)
        variant_count = _work_variant_count(work)
        notes_by_genre[genre] += note_count
        variants_by_genre[genre] += variant_count
        works_by_scope[scope] += 1
        compositions_by_scope[scope] += len(work["compositions"])
        main_lines_by_scope[scope] += len(lines)
        works_by_origin[origin] += 1
        totals["works"] += 1
        totals["compositions"] += len(work["compositions"])
        totals["main_lines"] += len(lines)
        totals["notes"] += note_count
        totals["variants"] += variant_count
        totals["editorial_frontmatter_entries"] += len(
            work.get("editorial_frontmatter", [])
        )

        manifest_compositions += entry["composition_count"]
        manifest_lines += entry["line_count"]
        manifest_notes += entry["note_count"]
        manifest_variants += entry["variant_count"]

    _require(
        works_by_genre == S.TARGET_READER_WORK_COUNTS,
        "works-by-genre counts disagree with frozen census",
    )
    _require(
        compositions_by_genre == S.TARGET_READER_COMPOSITION_COUNTS,
        "compositions-by-genre counts disagree with frozen census",
    )
    _require(
        main_lines_by_genre == S.TARGET_READER_MAIN_LINE_COUNTS,
        "main-lines-by-genre counts disagree with frozen census",
    )
    _require(
        notes_by_genre == S.TARGET_READER_NOTE_COUNTS,
        "notes-by-genre counts disagree with frozen census",
    )
    _require(
        variants_by_genre == S.TARGET_READER_VARIANT_COUNTS,
        "variants-by-genre counts disagree with frozen census",
    )
    _require(
        works_by_scope == S.TARGET_READER_WORK_SCOPE_COUNTS,
        "works-by-scope counts disagree with frozen census",
    )
    _require(
        compositions_by_scope == S.TARGET_READER_COMPOSITION_SCOPE_COUNTS,
        "compositions-by-scope counts disagree with frozen census",
    )
    _require(
        main_lines_by_scope == S.TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
        "main-lines-by-scope counts disagree with frozen census",
    )
    _require(
        totals["works"] == S.TARGET_READER_WORK_TOTAL
        and totals["compositions"] == S.TARGET_READER_COMPOSITION_TOTAL
        and totals["main_lines"] == S.TARGET_READER_MAIN_LINE_TOTAL
        and totals["notes"] == S.TARGET_READER_NOTE_TOTAL
        and totals["variants"] == S.TARGET_READER_VARIANT_TOTAL,
        "staged totals disagree with frozen census",
    )
    _require(
        manifest_compositions == totals["compositions"]
        and manifest_lines == totals["main_lines"]
        and manifest_notes == totals["notes"]
        and manifest_variants == totals["variants"],
        "manifest aggregate counts disagree with staged works",
    )
    summary = document["summary"]
    _require(
        totals["works"] == summary["works"]
        and totals["compositions"] == summary["compositions"]
        and totals["main_lines"] == summary["main_lines"]
        and totals["notes"] == summary["notes"]
        and totals["variants"] == summary["variants"]
        and totals["editorial_frontmatter_entries"]
        == summary["editorial_frontmatter_entries"],
        "staged totals disagree with canonical summary",
    )

    return {
        "totals": totals,
        "works_by_genre": works_by_genre,
        "compositions_by_genre": compositions_by_genre,
        "main_lines_by_genre": main_lines_by_genre,
        "notes_by_genre": notes_by_genre,
        "variants_by_genre": variants_by_genre,
        "works_by_scope": works_by_scope,
        "compositions_by_scope": compositions_by_scope,
        "main_lines_by_scope": main_lines_by_scope,
        "works_by_content_origin": works_by_origin,
        "genre_labels": dict(GENRE_LABELS),
    }


def validate_serialized_artifacts(
    files: Mapping[str, str],
    data: Mapping[str, Any],
    manifest: Sequence[Mapping[str, Any]],
) -> None:
    """Assert exact JS/JSON payload parity for staged serialized files."""
    data_json_text = files["kabir_data.json"]
    data_js_text = files["kabir_data.js"]
    manifest_js_text = files["kabir_manifest.js"]

    _require(
        data_json_text == serialize_data_json(data),
        "staged kabir_data.json is not canonical deterministic JSON",
    )
    _require(
        data_js_text == serialize_data_js(data),
        "staged kabir_data.js does not exactly wrap staged JSON data",
    )
    _require(
        manifest_js_text == serialize_manifest_js(manifest),
        "staged kabir_manifest.js is not canonical deterministic JS",
    )

    data_payload = data_json_text[:-1]
    data_prefix = _data_js_header(len(data))
    _require(
        data_js_text.startswith(data_prefix)
        and data_js_text.endswith(";\n"),
        "staged kabir_data.js wrapper is invalid",
    )
    js_payload = data_js_text[len(data_prefix) : -2]
    _require(
        js_payload == data_payload,
        "staged JS/JSON payload text mismatch",
    )
    _require(
        json.loads(js_payload) == json.loads(data_json_text),
        "staged JS/JSON parsed object mismatch",
    )

    manifest_prefix = _manifest_js_header(len(manifest))
    _require(
        manifest_js_text.startswith(manifest_prefix)
        and manifest_js_text.endswith(";\n"),
        "staged kabir_manifest.js wrapper is invalid",
    )
    manifest_payload = manifest_js_text[len(manifest_prefix) : -2]
    _require(
        json.loads(manifest_payload) == list(manifest),
        "staged manifest JS payload mismatch",
    )


def build_stage_report(
    document: Mapping[str, Any],
    files: Mapping[str, str],
    stats: Mapping[str, Any],
) -> dict[str, Any]:
    output_paths = {
        "kabir_data_json": DATA_JSON_PATH,
        "kabir_data_js": DATA_JS_PATH,
        "kabir_manifest_js": MANIFEST_JS_PATH,
    }
    outputs = {}
    for key, path in output_paths.items():
        filename = path.name
        text = files[filename]
        outputs[key] = {
            "path": _relative_default(path),
            "sha256": _sha256_text(text),
            "bytes": len(text.encode("utf-8")),
        }
    return {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "report": REPORT_NAME,
        "source": {
            "path": _relative_default(CANONICAL_PATH),
            "sha256": CANONICAL_SHA256,
        },
        "stage_dir": _relative_default(STAGE_DIR),
        "outputs": outputs,
        "totals": copy.deepcopy(dict(stats["totals"])),
        "works_by_genre": copy.deepcopy(
            dict(stats["works_by_genre"])
        ),
        "compositions_by_genre": copy.deepcopy(
            dict(stats["compositions_by_genre"])
        ),
        "main_lines_by_genre": copy.deepcopy(
            dict(stats["main_lines_by_genre"])
        ),
        "notes_by_genre": copy.deepcopy(
            dict(stats["notes_by_genre"])
        ),
        "variants_by_genre": copy.deepcopy(
            dict(stats["variants_by_genre"])
        ),
        "works_by_scope": copy.deepcopy(
            dict(stats["works_by_scope"])
        ),
        "compositions_by_scope": copy.deepcopy(
            dict(stats["compositions_by_scope"])
        ),
        "main_lines_by_scope": copy.deepcopy(
            dict(stats["main_lines_by_scope"])
        ),
        "works_by_content_origin": copy.deepcopy(
            dict(stats["works_by_content_origin"])
        ),
        "genre_labels": copy.deepcopy(dict(stats["genre_labels"])),
        "checks": {key: True for key in CHECK_KEYS},
    }


def build_stage_bundle(
    document: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build deterministic staged data/manifest/report objects and file text."""
    if document is None:
        document = load_canonical()
    _validate_canonical_document(document)
    data = build_stage_data(document)
    manifest = build_stage_manifest(document)
    stats = validate_web_stage(document, data, manifest)
    files = {
        "kabir_data.json": serialize_data_json(data),
        "kabir_data.js": serialize_data_js(data),
        "kabir_manifest.js": serialize_manifest_js(manifest),
    }
    validate_serialized_artifacts(files, data, manifest)
    report = build_stage_report(document, files, stats)
    files["web_stage_report.json"] = serialize_report(report)
    return {
        "data": data,
        "manifest": manifest,
        "report": report,
        "files": files,
    }


def _validate_stage_directory(stage_dir: Path) -> None:
    resolved = stage_dir.resolve()
    _require(
        resolved != LIVE_DATA_DIR.resolve(),
        "staging directory must not be the live data/kabir directory",
    )
    _require(
        resolved != ROOT.resolve(),
        "staging directory must not be the repository root",
    )


def write_web_stage(
    bundle: Mapping[str, Any] | None = None,
    *,
    stage_dir: Path | None = None,
    report_path: Path | None = None,
) -> dict[str, Path]:
    if bundle is None:
        bundle = build_stage_bundle()
    files = bundle["files"]
    out_dir = STAGE_DIR if stage_dir is None else Path(stage_dir)
    report_out = REPORT_PATH if report_path is None else Path(report_path)
    _validate_stage_directory(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    report_out.parent.mkdir(parents=True, exist_ok=True)
    written = {}
    for filename in (
        "kabir_data.json",
        "kabir_data.js",
        "kabir_manifest.js",
    ):
        path = out_dir / filename
        path.write_text(files[filename], encoding="utf-8")
        written[filename] = path
    report_out.write_text(
        files["web_stage_report.json"], encoding="utf-8"
    )
    written["web_stage_report.json"] = report_out
    return written


def check_web_stage(
    document: Mapping[str, Any] | None = None,
    *,
    stage_dir: Path | None = None,
    report_path: Path | None = None,
) -> dict[str, Any]:
    bundle = build_stage_bundle(document)
    files = bundle["files"]
    out_dir = STAGE_DIR if stage_dir is None else Path(stage_dir)
    report_out = REPORT_PATH if report_path is None else Path(report_path)
    for filename in (
        "kabir_data.json",
        "kabir_data.js",
        "kabir_manifest.js",
    ):
        path = out_dir / filename
        if not path.is_file():
            raise WebStageError(f"missing staged file: {path}")
        existing = path.read_text(encoding="utf-8")
        if existing != files[filename]:
            raise WebStageError(
                f"stale or modified staged file: {path} "
                "(does not match deterministic rebuild)"
            )
    if not report_out.is_file():
        raise WebStageError(f"missing staged report: {report_out}")
    if report_out.read_text(encoding="utf-8") != files["web_stage_report.json"]:
        raise WebStageError(
            f"stale or modified staged report: {report_out} "
            "(does not match deterministic rebuild)"
        )
    return bundle["report"]


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.publish_web_stage "
            "[--check]",
            file=sys.stderr,
        )
        return 2
    try:
        if check:
            report = check_web_stage()
        else:
            bundle = build_stage_bundle()
            write_web_stage(bundle)
            report = bundle["report"]
    except (WebStageError, OSError, ValueError) as exc:
        print(f"Web stage: FAIL ({exc})", file=sys.stderr)
        return 1
    totals = report["totals"]
    print(
        "Web stage: PASS"
        + (" --check" if check else "")
        + f" ({totals['works']} works; {totals['compositions']} compositions; "
        f"{totals['main_lines']} main lines; {totals['notes']} notes; "
        f"{totals['variants']} variants; JS/JSON parity; "
        f"manifest/data UID parity) -> {STAGE_DIR}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
