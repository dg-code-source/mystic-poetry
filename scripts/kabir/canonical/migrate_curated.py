# -*- coding: utf-8 -*-
"""Deterministic legacy-content migration map for the Kabir canonical core.

Phase 3.1 reads the frozen legacy baseline snapshot
``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the original
``data/kabir/kabir_data.json`` baseline preserved before Phase 5 publication),
the immutable extracted raw collections under ``data/kabir/canonical/raw``,
and the frozen ``data/kabir/canonical/reconciliation.json`` census. It writes a
deterministic ``data/kabir/canonical/migration_map.json`` that:

* maps every one of the 562 legacy works (10,824 legacy lines) to canonical
  work/composition targets or to an explicit structural/superseded/duplicate
  disposition;
* accounts for every non-empty gloss/translation row and every legacy
  work-level metadata field;
* builds the complete raw target universe (8,333 content targets: main lines,
  variants, notes, variant notes, source headings, editorial frontmatter, and
  excluded appendices) and partitions it into targets covered by legacy
  content, targets referenced only by superseded cumulative Ramaini text, and
  raw-only targets requiring review/authoring;
* records duplicate/covered raw inputs (linked Pad-Parishisht and
  Sakhi-Parishisht records, the excluded Suho duplicate, and the removed
  legacy ``kabir_ramaini_1`` duplicate) explicitly.

No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.migrate_curated
    python3 -m scripts.kabir.canonical.migrate_curated --check
    python3 scripts/kabir/canonical/migrate_curated.py --check
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import reconcile as R  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402

LEGACY_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
)
RECONCILIATION_PATH = ROOT / "data" / "kabir" / "canonical" / "reconciliation.json"
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"
OUTPUT_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.migrate_curated"

# Frozen baseline hashes. The generator refuses to run if these inputs change;
# published data migration happens only in Phase 5 after curated content review.
LEGACY_BASELINE_SHA256 = (
    "77c103f2376c41716cd3823a2bf84f64312e9ef4e1f184fb5a9823effba79789"
)
RECONCILIATION_BASELINE_SHA256 = (
    "3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd"
)

EXPECTED_LEGACY_WORK_COUNT = S.TARGET_LEGACY_WORK_TOTAL  # 562
EXPECTED_LEGACY_LINE_COUNT = 10824
EXPECTED_LEGACY_NONEMPTY_LINE_COUNT = 9810
EXPECTED_LEGACY_BLANK_LINE_COUNT = 1014
EXPECTED_LEGACY_GENRE_LINE_COUNTS = {
    "shabad": 1678,
    "salok": 496,
    "doha": 168,
    "ramaini": 2604,
    "sakhi": 2806,
    "pad": 3072,
}
EXPECTED_LEGACY_GENRE_NONEMPTY_COUNTS = {
    "shabad": 1678,
    "salok": 496,
    "doha": 168,
    "ramaini": 2603,
    "sakhi": 1868,
    "pad": 2997,
}
GENRE_ORDER = ("shabad", "salok", "doha", "ramaini", "sakhi", "pad")

EXPECTED_TARGET_COUNT = 8333
EXPECTED_TARGET_KIND_COUNTS = {
    "main": 7752,
    "variant": 300,
    "note": 217,
    "excluded_appendix": 36,
    "editorial_frontmatter": 17,
    "source_heading": 7,
    "variant_note": 4,
}
EXPECTED_TARGET_WORK_COUNT = 564  # 563 canonical work UIDs + unowned editorial targets
EXPECTED_TARGET_OWNED_WORK_COUNT = 563
EXPECTED_TARGET_UNOWNED_COUNT = 11
EXPECTED_COVERAGE_CLASS_COUNTS = {
    "mapped_content": 7218,
    "superseded_reference_only": 541,
    "raw_only": 574,
}
EXPECTED_CONTENT_PARTITION_COUNTS = {
    "retained_active": 7182,
    "excluded_appendix": 36,
    "superseded_reference_only": 541,
    "raw_only": 574,
}
EXPECTED_MAPPED_CONTENT_BY_GENRE = {
    "shabad": 1678,
    "salok": 496,
    "doha": 168,
    "sakhi": 1870,
    "pad": 3006,
}
EXPECTED_RAW_ONLY_BY_KIND = {
    "main": 357,
    "note": 184,
    "variant": 16,
    "variant_note": 0,
    "source_heading": 1,
    "editorial_frontmatter": 16,
    "excluded_appendix": 0,
}
EXPECTED_RAW_ONLY_BY_REASON = {
    "new_canonical_work_content_gap": 354,
    "legacy_main_variant_note_gap": 202,
    "supplemental_metadata_gap": 2,
    "editorial_frontmatter_gap": 16,
}
EXPECTED_RAW_ONLY_WORK_COUNTS = {
    "<unowned>": 11,
    "kabir_pad_6": 2,
    "kabir_pad_18": 343,
    "kabir_sakhi_16": 19,
    "kabir_salok_244": 1,
    "kabir_salok_245": 1,
    "kabir_shabad_26": 11,
    "kabir_shabad_150": 1,
    # The 59 sakhi works share 204 raw-only targets in total.
}
EXPECTED_NONEMPTY_CONTENT_USE_COUNTS = {
    "retained_active": 7171,
    "excluded_appendix": 36,
    "superseded_reference": 2046,
    "duplicate_of_retained": 23,
    "duplicate_of_superseded": 534,
}
EXPECTED_BLANK_CONTENT_USE_COUNTS = {
    "structural_blank": 1002,
    "blank_mapped_target": 11,
    "duplicate_boundary": 1,
}
EXPECTED_LINE_DISPOSITION_COUNTS = {
    "mapped_retained": 7182,
    "mapped_excluded_appendix": 36,
    "superseded_reference": 2046,
    "duplicate_covered": 557,
    "duplicate_boundary": 1,
    "structural_marker": 1002,
}
EXPECTED_WORK_MIGRATION_STATUS_COUNTS = {
    "mapped_retained": 554,
    "superseded_reference_only": 7,
    "alias_duplicate": 1,
}
EXPECTED_WORK_METADATA_STATUS_COUNTS = {
    "retained_to_canonical_work": 554,
    "superseded_pending_fresh_authoring": 7,
    "alias_duplicate_not_migrated": 1,
}
EXPECTED_LEGACY_WORK_FIELDS = (
    "uid",
    "poet",
    "poet_name",
    "genre",
    "genre_label",
    "id",
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "translation_hindi",
    "translation_english",
    "commentary",
    "tags",
)
EXPECTED_LINE_CONTENT_FIELDS = {
    "shabad": ("hindi_gloss", "english_gloss"),
    "salok": ("hindi_gloss", "english_gloss"),
    "doha": ("hindi_gloss", "english_gloss"),
    "ramaini": (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ),
    "sakhi": (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ),
    "pad": (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ),
}
EXPECTED_WORK_FIELD_VALUE_COUNT = 562 * len(EXPECTED_LEGACY_WORK_FIELDS)
EXPECTED_NONEMPTY_WORK_FIELD_VALUE_COUNT = EXPECTED_WORK_FIELD_VALUE_COUNT
EXPECTED_MIGRATED_WORK_FIELD_VALUE_COUNT = 554 * len(EXPECTED_LEGACY_WORK_FIELDS)
EXPECTED_NOT_MIGRATED_WORK_FIELD_VALUE_COUNT = 8 * len(EXPECTED_LEGACY_WORK_FIELDS)

CONTENT_TARGET_KINDS = (
    "main",
    "note",
    "variant",
    "variant_note",
    "source_heading",
    "editorial_frontmatter",
    "excluded_appendix",
)
VALID_LINE_DISPOSITIONS = (
    "mapped_retained",
    "mapped_excluded_appendix",
    "superseded_reference",
    "duplicate_covered",
    "duplicate_boundary",
    "structural_marker",
)
VALID_TARGET_COVERAGE = (
    "mapped_retained",
    "mapped_excluded_appendix",
    "superseded_reference_only",
    "raw_only",
)
VALID_CONTENT_USE = (
    "retained_active",
    "blank_mapped_target",
    "excluded_appendix",
    "superseded_reference",
    "duplicate_of_retained",
    "duplicate_of_superseded",
    "structural_blank",
    "duplicate_boundary",
)
VALID_MATCH_METHODS = ("exact", "normalized", "skeleton", "fuzzy")
FUZZY_THRESHOLD = 0.85
SCORE_DECIMALS = 6

ZERO_WIDTH_RE = re.compile("[\u200c\u200d]")
WHITESPACE_RE = re.compile(r"\s+")
TIPANI_PREFIX_RE = re.compile(r"^\s*(?:टिप्पणी|नोट)\s*[:：]\s*")
OPEN_BRACKETS = "({["
CLOSE_BRACKETS = ")}]"
STRUCTURAL_TIPANI_FORMS = ("टिप्पणी:", "टिप्पणी")


class MigrationError(RuntimeError):
    """Raised when legacy inputs or migration-map invariants are invalid."""


# ---------------------------------------------------------------------------
# Normalization and matching helpers
# ---------------------------------------------------------------------------


def normalize_for_match(text: str) -> str:
    """NFC-normalized, whitespace-collapsed text without zero-width joiners."""
    normalized = R.normalize_text(text)
    normalized = ZERO_WIDTH_RE.sub("", normalized)
    return WHITESPACE_RE.sub(" ", normalized).strip()


def strip_forms(text: str) -> tuple[str, ...]:
    """Return deterministic normalization forms (bracket/tipani stripped).

    The raw normalized text is always included first; recursive bracket removal
    and a leading ``टिप्पणी:``/``नोट:`` prefix strip produce additional forms.
    """
    forms: list[str] = []
    queue: list[str] = [normalize_for_match(text)]
    seen: set[str] = set()
    while queue:
        current = queue.pop(0)
        if current in seen:
            continue
        seen.add(current)
        if current and current not in forms:
            forms.append(current)
        if len(current) > 1:
            if current[0] in OPEN_BRACKETS and current[-1] in CLOSE_BRACKETS:
                interior = current[1:-1].strip()
                if interior:
                    queue.append(interior)
            if current[0] in OPEN_BRACKETS:
                stripped = current[1:].strip()
                if stripped:
                    queue.append(stripped)
            if current[-1] in CLOSE_BRACKETS:
                stripped = current[:-1].strip()
                if stripped:
                    queue.append(stripped)
        prefix_match = TIPANI_PREFIX_RE.match(current)
        if prefix_match:
            rest = current[prefix_match.end() :].strip()
            if rest and rest != current:
                queue.append(rest)
    return tuple(forms)


def signatures(text: str) -> tuple[frozenset[str], frozenset[str]]:
    forms = strip_forms(text)
    norms = frozenset(forms)
    skeletons = frozenset(
        skeleton
        for form in forms
        if (skeleton := R.consonant_skeleton(form))
    )
    return norms, skeletons


def compare_text(
    legacy_text: str,
    target_text: str,
    *,
    allow_fuzzy: bool = False,
) -> tuple[str | None, float | None]:
    """Classify how a legacy line matches a target line.

    Returns ``(method, similarity)`` where method is one of exact, normalized,
    skeleton, or fuzzy (only when *allow_fuzzy* and score >= 0.85), otherwise
    ``(None, None)``.
    """
    if legacy_text == target_text:
        return "exact", None
    legacy_norms, legacy_skeletons = signatures(legacy_text)
    target_norms, target_skeletons = signatures(target_text)
    if legacy_norms & target_norms:
        return "normalized", None
    if legacy_skeletons & target_skeletons:
        return "skeleton", None
    if allow_fuzzy:
        left = R.consonant_skeleton(legacy_text)
        right = R.consonant_skeleton(target_text)
        similarity = R.sequence_similarity(left, right)
        if similarity >= FUZZY_THRESHOLD:
            return "fuzzy", round(similarity, SCORE_DECIMALS)
    return None, None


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
        raise MigrationError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise MigrationError(f"Invalid JSON in {path}: {exc}") from exc


# ---------------------------------------------------------------------------
# Input loading and verification
# ---------------------------------------------------------------------------


def load_and_verify_inputs(
    *,
    legacy_path: Path = LEGACY_PATH,
    reconciliation_path: Path = RECONCILIATION_PATH,
    raw_dir: Path = RAW_DIR,
) -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, dict[str, Any]],
    dict[str, Any],
]:
    legacy_path = Path(legacy_path)
    reconciliation_path = Path(reconciliation_path)
    raw_dir = Path(raw_dir)

    if not legacy_path.is_file():
        raise MigrationError(f"Missing legacy baseline: {legacy_path}")
    if not reconciliation_path.is_file():
        raise MigrationError(f"Missing reconciliation artifact: {reconciliation_path}")
    if not raw_dir.is_dir():
        raise MigrationError(f"Missing raw collection directory: {raw_dir}")

    legacy_sha = _sha256_file(legacy_path)
    if legacy_sha != LEGACY_BASELINE_SHA256:
        raise MigrationError(
            "Legacy baseline hash mismatch: "
            f"expected {LEGACY_BASELINE_SHA256}, got {legacy_sha}"
        )
    reconciliation_sha = _sha256_file(reconciliation_path)
    if reconciliation_sha != RECONCILIATION_BASELINE_SHA256:
        raise MigrationError(
            "Reconciliation hash mismatch: "
            f"expected {RECONCILIATION_BASELINE_SHA256}, got {reconciliation_sha}"
        )

    legacy = _load_json(legacy_path)
    reconciliation = _load_json(reconciliation_path)
    if not isinstance(legacy, dict):
        raise MigrationError("Legacy baseline must be a JSON object")
    if not isinstance(reconciliation, dict):
        raise MigrationError("Reconciliation artifact must be a JSON object")
    try:
        R.validate_reconciliation(reconciliation)
    except Exception as exc:  # noqa: BLE001 - wrap for a stable CLI error
        raise MigrationError(f"Reconciliation validation failed: {exc}") from exc

    try:
        raws = R.load_raw_collections(raw_dir)
        R.validate_raw_counts(raws)
    except Exception as exc:  # noqa: BLE001 - wrap for a stable CLI error
        raise MigrationError(f"Raw collection validation failed: {exc}") from exc

    raw_snapshot = reconciliation.get("source_snapshot", {}).get("raw_files")
    if not isinstance(raw_snapshot, list) or len(raw_snapshot) != len(
        R.RAW_COLLECTION_FILES
    ):
        raise MigrationError("Reconciliation raw snapshot is incomplete")
    expected_by_collection = {
        entry["collection"]: entry for entry in raw_snapshot
    }
    if set(expected_by_collection) != set(raws):
        raise MigrationError(
            "Reconciliation raw collections do not match loaded collections"
        )

    raw_manifest: list[dict[str, Any]] = []
    for collection, filename in R.RAW_COLLECTION_FILES:
        raw_path = raw_dir / filename
        if not raw_path.is_file():
            raise MigrationError(f"Missing raw file: {raw_path}")
        expected = expected_by_collection[collection]
        actual_sha = _sha256_file(raw_path)
        actual_count = len(raws[collection].get("records", []))
        if expected.get("file") != filename:
            raise MigrationError(f"Unexpected raw filename for {collection}")
        if expected.get("sha256") != actual_sha:
            raise MigrationError(f"Raw hash mismatch for {filename}")
        if expected.get("count") != actual_count:
            raise MigrationError(f"Raw record count mismatch for {filename}")
        if raws[collection].get("count") != actual_count:
            raise MigrationError(f"Raw document count mismatch for {filename}")
        raw_manifest.append(
            {
                "file": filename,
                "collection": collection,
                "count": actual_count,
                "sha256": actual_sha,
            }
        )

    snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": legacy_sha,
            "bytes": legacy_path.stat().st_size,
            "works": len(legacy),
            "lines": sum(len(work["lines"]) for work in legacy.values()),
        },
        "reconciliation": {
            "path": "data/kabir/canonical/reconciliation.json",
            "sha256": reconciliation_sha,
            "bytes": reconciliation_path.stat().st_size,
            "manifest_work_total": reconciliation["census"]["manifest"][
                "work_total"
            ],
            "manifest_composition_total": reconciliation["census"]["manifest"][
                "composition_total"
            ],
        },
        "raw_files": raw_manifest,
    }
    return legacy, reconciliation, raws, snapshot


# ---------------------------------------------------------------------------
# Raw target universe (8,333 deterministic content targets)
# ---------------------------------------------------------------------------


def _target_id_for(
    *,
    kind: str,
    composition_id: str | None,
    source_collection: str,
    line_index: int | None,
    note_index: int | None,
    variant_index: int | None,
    heading_index: int | None,
    frontmatter_index: int | None,
    appendix_index: int | None,
) -> str:
    if kind == "main":
        return f"main:{composition_id}:{line_index}"
    if kind == "note":
        return f"note:{composition_id}:{note_index}:{line_index}"
    if kind == "variant":
        return f"variant:{composition_id}:{variant_index}:{line_index}"
    if kind == "variant_note":
        return f"variant_note:{composition_id}:{variant_index}:{line_index}"
    if kind == "source_heading":
        return f"source_heading:{composition_id}:{heading_index}"
    if kind == "editorial_frontmatter":
        return (
            f"editorial_frontmatter:{source_collection}:"
            f"{frontmatter_index}:{line_index}"
        )
    if kind == "excluded_appendix":
        return (
            f"excluded_appendix:{composition_id}:{appendix_index}:{line_index}"
        )
    raise MigrationError(f"Unknown target kind: {kind}")


def _add_target(
    output: list[dict[str, Any]],
    seen_ids: set[str],
    *,
    work_uid: str | None,
    composition_id: str | None,
    source_collection: str,
    kind: str,
    order: int,
    text: str,
    line_index: int | None = None,
    note_index: int | None = None,
    variant_index: int | None = None,
    heading_index: int | None = None,
    frontmatter_index: int | None = None,
    appendix_index: int | None = None,
    note_kind: str | None = None,
    variant_kind: str | None = None,
    source_ref: str | None = None,
) -> None:
    target_id = _target_id_for(
        kind=kind,
        composition_id=composition_id,
        source_collection=source_collection,
        line_index=line_index,
        note_index=note_index,
        variant_index=variant_index,
        heading_index=heading_index,
        frontmatter_index=frontmatter_index,
        appendix_index=appendix_index,
    )
    if target_id in seen_ids:
        raise MigrationError(f"Duplicate target_id generated: {target_id}")
    seen_ids.add(target_id)
    output.append(
        {
            "target_id": target_id,
            "work_uid": work_uid,
            "composition_id": composition_id,
            "source_collection": source_collection,
            "kind": kind,
            "order": order,
            "line_index": line_index,
            "note_index": note_index,
            "variant_index": variant_index,
            "heading_index": heading_index,
            "frontmatter_index": frontmatter_index,
            "appendix_index": appendix_index,
            "note_kind": note_kind,
            "variant_kind": variant_kind,
            "source_ref": source_ref,
            "_text": text,
        }
    )


def _add_frontmatter_targets(
    output: list[dict[str, Any]],
    seen_ids: set[str],
    entries: Sequence[Mapping[str, Any]],
    *,
    source_collection: str,
    work_uid_resolver: Any,
) -> None:
    for fm_index, entry in enumerate(entries):
        work_uid = work_uid_resolver(entry)
        for line_index, line in enumerate(entry["text"].split("\n")):
            _add_target(
                output,
                seen_ids,
                work_uid=work_uid,
                composition_id=None,
                source_collection=source_collection,
                kind="editorial_frontmatter",
                order=-100000 + fm_index * 100 + line_index,
                text=line,
                line_index=line_index,
                frontmatter_index=fm_index,
                source_ref=entry.get("source_ref"),
            )


def _add_variant_and_note_targets(
    output: list[dict[str, Any]],
    seen_ids: set[str],
    *,
    work_uid: str | None,
    composition_id: str,
    source_collection: str,
    base_order: int,
    record: Mapping[str, Any],
) -> None:
    for note_index, note in enumerate(record.get("notes", [])):
        for line_index, line in enumerate(note["text"].split("\n")):
            _add_target(
                output,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection=source_collection,
                kind="note",
                order=base_order + 3000 + note_index * 10 + line_index,
                text=line,
                line_index=line_index,
                note_index=note_index,
                note_kind=note.get("kind"),
                source_ref=note.get("source_ref"),
            )
    for variant_index, variant in enumerate(record.get("variants", [])):
        if variant.get("note"):
            for line_index, line in enumerate(variant["note"].split("\n")):
                _add_target(
                    output,
                    seen_ids,
                    work_uid=work_uid,
                    composition_id=composition_id,
                    source_collection=source_collection,
                    kind="variant_note",
                    order=base_order + 4000 + variant_index * 10 + line_index,
                    text=line,
                    line_index=line_index,
                    variant_index=variant_index,
                    note_kind=variant.get("kind"),
                    source_ref=variant.get("source_ref"),
                )
        for line_index, line in enumerate(variant["text"].split("\n")):
            _add_target(
                output,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection=source_collection,
                kind="variant",
                order=base_order + 5000 + variant_index * 10 + line_index,
                text=line,
                line_index=line_index,
                variant_index=variant_index,
                variant_kind=variant.get("kind"),
                source_ref=variant.get("source_ref"),
            )


def build_targets(raws: Mapping[str, Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Build and deterministically sort the complete raw target universe."""
    targets: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    # SGGS shabads (150 works: 1,689 main lines + 1 note line).
    for record in raws["sggs_shabad"]["records"]:
        work_uid = f"kabir_shabad_{record['shabad_number']}"
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="sggs_shabad",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="sggs_shabad",
            base_order=base_order,
            record=record,
        )

    # SGGS saloks (243 canonical + 2 supplemental; 490 main + 7 headings + 1 note).
    for record in raws["sggs_salok"]["records"]:
        if record.get("canonical"):
            work_uid = f"kabir_salok_{record['salok_number']}"
        else:
            work_uid = S.READER_SUPPLEMENTAL_SALOK_WORK_UIDS[
                record["composition_id"]
            ]
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for heading_index, heading in enumerate(record.get("source_headings", [])):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="sggs_salok",
                kind="source_heading",
                order=base_order - 500 + heading_index,
                text=heading,
                heading_index=heading_index,
                source_ref=record.get("source_ref"),
            )
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="sggs_salok",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="sggs_salok",
            base_order=base_order,
            record=record,
        )

    # Popular supplemental dohas (84 works / 168 main lines).
    for record in raws["popular_doha"]["records"]:
        work_uid = f"kabir_doha_{record['doha_number']}"
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="popular_doha",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="popular_doha",
            base_order=base_order,
            record=record,
        )

    # Granthavali Ramainis (7 clean non-cumulative sections / 541 main lines).
    for record in raws["gv_ramaini"]["records"]:
        work_uid = S.LEGACY_GV_RAMAINI_WORK_UIDS[record["ramaini_key"]]
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="gv_ramaini",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="gv_ramaini",
            base_order=base_order,
            record=record,
        )

    # Granthavali sakhis (807 main sakhis / 1,618 main lines + notes + variants).
    for record in raws["gv_sakhi"]["records"]:
        work_uid = S.LEGACY_GV_SAKHI_WORK_UIDS[record["ang_key"]]
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="gv_sakhi",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="gv_sakhi",
            base_order=base_order,
            record=record,
        )

    # Granthavali pads (404 main pads / 2,907 main lines + notes + variants).
    for record in raws["gv_pad"]["records"]:
        work_uid = S.LEGACY_GV_PAD_WORK_UIDS[record["raag_key"]]
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="gv_pad",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="gv_pad",
            base_order=base_order,
            record=record,
        )

    # Excluded pad appendix (Granth Bavani excerpt appended to Suho pad file).
    for appendix_index, appendix in enumerate(
        raws["gv_pad"].get("excluded_appendices", [])
    ):
        work_uid = S.LEGACY_GV_PAD_WORK_UIDS[appendix["raag_key"]]
        composition_id = appendix["after_composition_id"]
        for line_index, line in enumerate(appendix["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="gv_pad",
                kind="excluded_appendix",
                order=90000000 + appendix_index * 1000 + line_index,
                text=line,
                line_index=line_index,
                appendix_index=appendix_index,
                source_ref=appendix.get("source_file"),
            )

    # Unique PP pads published together as kabir_pad_18 (49 pads / 339 lines).
    pp_records = {
        record["pad_number"]: record
        for record in raws["pad_parishisht"]["records"]
    }
    for pad_number in S.READER_UNIQUE_PP_PAD_NUMBERS:
        if pad_number not in pp_records:
            raise MigrationError(f"Missing unique PP record for pad {pad_number}")
        record = pp_records[pad_number]
        work_uid = S.READER_UNIQUE_PP_WORK_UID
        composition_id = record["composition_id"]
        base_order = record["order"] * 10000
        for line_index, line in enumerate(record["lines"]):
            _add_target(
                targets,
                seen_ids,
                work_uid=work_uid,
                composition_id=composition_id,
                source_collection="pad_parishisht",
                kind="main",
                order=base_order + line_index * 10,
                text=line,
                line_index=line_index,
                source_ref=record.get("source_ref"),
            )
        _add_variant_and_note_targets(
            targets,
            seen_ids,
            work_uid=work_uid,
            composition_id=composition_id,
            source_collection="pad_parishisht",
            base_order=base_order,
            record=record,
        )

    # Editorial frontmatter (pad, sakhi, ramaini, PP, SP; 17 lines total).
    _add_frontmatter_targets(
        targets,
        seen_ids,
        raws["gv_pad"].get("frontmatter", []),
        source_collection="gv_pad",
        work_uid_resolver=lambda entry: S.LEGACY_GV_PAD_WORK_UIDS.get(
            entry.get("raag_key")
        ),
    )
    _add_frontmatter_targets(
        targets,
        seen_ids,
        raws["gv_sakhi"].get("frontmatter", []),
        source_collection="gv_sakhi",
        work_uid_resolver=lambda entry: S.LEGACY_GV_SAKHI_WORK_UIDS.get(
            entry.get("ang_key")
        ),
    )
    _add_frontmatter_targets(
        targets,
        seen_ids,
        raws["gv_ramaini"].get("frontmatter", []),
        source_collection="gv_ramaini",
        work_uid_resolver=lambda _entry: None,
    )
    _add_frontmatter_targets(
        targets,
        seen_ids,
        raws["pad_parishisht"].get("frontmatter", []),
        source_collection="pad_parishisht",
        work_uid_resolver=lambda _entry: None,
    )
    _add_frontmatter_targets(
        targets,
        seen_ids,
        raws["sakhi_parishisht"].get("frontmatter", []),
        source_collection="sakhi_parishisht",
        work_uid_resolver=lambda _entry: None,
    )

    def sort_key(target: Mapping[str, Any]) -> tuple[Any, ...]:
        def _none_last(value: Any) -> int:
            return -1 if value is None else int(value)

        return (
            target["order"],
            target["kind"],
            target["composition_id"] or "",
            _none_last(target.get("note_index")),
            _none_last(target.get("variant_index")),
            _none_last(target.get("line_index")),
            target["target_id"],
        )

    targets.sort(key=sort_key)
    for target in targets:
        norms, skeletons = signatures(target["_text"])
        target["_norms"] = norms
        target["_skeletons"] = skeletons

    # Frozen target-universe checks.
    if len(targets) != EXPECTED_TARGET_COUNT:
        raise MigrationError(
            f"Target universe count {len(targets)} != {EXPECTED_TARGET_COUNT}"
        )
    kind_counts = Counter(target["kind"] for target in targets)
    if dict(kind_counts) != EXPECTED_TARGET_KIND_COUNTS:
        raise MigrationError(
            f"Target kind counts mismatch: {dict(kind_counts)}"
        )
    work_uids = {target["work_uid"] for target in targets}
    if len(work_uids) != EXPECTED_TARGET_WORK_COUNT:
        raise MigrationError(
            f"Target work count {len(work_uids)} != {EXPECTED_TARGET_WORK_COUNT}"
        )
    unowned = sum(1 for target in targets if target["work_uid"] is None)
    if unowned != EXPECTED_TARGET_UNOWNED_COUNT:
        raise MigrationError(
            f"Unowned target count {unowned} != {EXPECTED_TARGET_UNOWNED_COUNT}"
        )
    return targets


def public_target(target: Mapping[str, Any]) -> dict[str, Any]:
    """Return the serialized form of a target (without internal text cache)."""
    result: dict[str, Any] = {
        "target_id": target["target_id"],
        "work_uid": target["work_uid"],
        "composition_id": target["composition_id"],
        "source_collection": target["source_collection"],
        "kind": target["kind"],
        "order": target["order"],
    }
    for key in (
        "line_index",
        "note_index",
        "variant_index",
        "heading_index",
        "frontmatter_index",
        "appendix_index",
        "note_kind",
        "variant_kind",
        "source_ref",
    ):
        value = target.get(key)
        if value is not None:
            result[key] = value
    if "coverage" in target:
        result["coverage"] = target["coverage"]
    return result


# ---------------------------------------------------------------------------
# Legacy line content and work metadata helpers
# ---------------------------------------------------------------------------


def legacy_line_content_states(work: Mapping[str, Any]) -> list[str]:
    """Validate parallel legacy content arrays and return present/blank states."""
    genre = work["genre"]
    if genre not in EXPECTED_LINE_CONTENT_FIELDS:
        raise MigrationError(f"Unknown legacy genre: {genre}")
    expected_fields = EXPECTED_LINE_CONTENT_FIELDS[genre]
    actual_fields = tuple(
        field
        for field in (
            "hindi_gloss",
            "english_gloss",
            "hindi_line_translations",
            "english_line_translations",
        )
        if field in work
    )
    if actual_fields != expected_fields:
        raise MigrationError(
            f"{work['uid']}: legacy content fields {actual_fields} != "
            f"{expected_fields}"
        )
    line_count = len(work["lines"])
    for field in actual_fields:
        if len(work[field]) != line_count:
            raise MigrationError(
                f"{work['uid']}: {field} length {len(work[field])} != "
                f"{line_count}"
            )
    states: list[str] = []
    for index in range(line_count):
        flags = [
            bool(str(work[field][index]).strip()) for field in actual_fields
        ]
        if any(flags) and not all(flags):
            raise MigrationError(
                f"{work['uid']} line {index}: mixed content presence across "
                f"{actual_fields}"
            )
        states.append("present" if all(flags) else "blank")
    return states


def _legacy_work_fields_present(work: Mapping[str, Any]) -> tuple[str, ...]:
    genre = work["genre"]
    expected_keys = set(EXPECTED_LEGACY_WORK_FIELDS) | {
        "lines",
        *EXPECTED_LINE_CONTENT_FIELDS[genre],
    }
    actual_keys = set(work.keys())
    if actual_keys != expected_keys:
        missing = sorted(expected_keys - actual_keys)
        extra = sorted(actual_keys - expected_keys)
        raise MigrationError(
            f"{work['uid']}: unexpected work keys (missing={missing}, "
            f"extra={extra})"
        )
    return tuple(EXPECTED_LEGACY_WORK_FIELDS)


def _is_nonempty_work_field(value: Any) -> bool:
    if isinstance(value, list):
        return bool(value) and all(str(item).strip() for item in value)
    if isinstance(value, str):
        return bool(value.strip())
    return value is not None


def legacy_work_field_summary(
    work: Mapping[str, Any], metadata_status: str
) -> dict[str, Any]:
    present = list(_legacy_work_fields_present(work))
    nonempty: list[str] = []
    empty: list[str] = []
    for field in present:
        if _is_nonempty_work_field(work[field]):
            nonempty.append(field)
        else:
            empty.append(field)

    if work["translation_hindi"] != work["hindi_translation"]:
        raise MigrationError(
            f"{work['uid']}: translation_hindi does not mirror hindi_translation"
        )
    if work["translation_english"] != work["english_translation"]:
        raise MigrationError(
            f"{work['uid']}: translation_english does not mirror "
            "english_translation"
        )

    if metadata_status == "retained_to_canonical_work":
        migrated_nonempty = list(nonempty)
        not_migrated_nonempty: list[str] = []
    elif metadata_status in (
        "superseded_pending_fresh_authoring",
        "alias_duplicate_not_migrated",
    ):
        migrated_nonempty = []
        not_migrated_nonempty = list(nonempty)
    else:
        raise MigrationError(f"Unknown work metadata status: {metadata_status}")

    if len(present) != len(EXPECTED_LEGACY_WORK_FIELDS):
        raise MigrationError(f"{work['uid']}: unexpected field count")
    return {
        "present": present,
        "nonempty": nonempty,
        "empty": empty,
        "migrated_nonempty": migrated_nonempty,
        "not_migrated_nonempty": not_migrated_nonempty,
        "duplicate_mirrors": {
            "translation_hindi": "hindi_translation",
            "translation_english": "english_translation",
        },
    }


# ---------------------------------------------------------------------------
# Deterministic greedy matcher (ordered candidates + cursor preference)
# ---------------------------------------------------------------------------


def work_target_indices(
    targets: Sequence[Mapping[str, Any]], work_uid: str
) -> list[int]:
    indices = [
        index
        for index, target in enumerate(targets)
        if target["work_uid"] == work_uid
    ]
    return sorted(
        indices,
        key=lambda index: (
            targets[index]["order"],
            targets[index]["kind"],
            targets[index]["composition_id"] or "",
            targets[index].get("line_index") or 0,
            targets[index]["target_id"],
        ),
    )


class WorkMatcher:
    def __init__(
        self,
        target_indices: Sequence[int],
        targets: Sequence[Mapping[str, Any]],
    ) -> None:
        self.targets = targets
        self.target_indices = list(target_indices)
        self.norm_index: dict[str, list[int]] = defaultdict(list)
        self.skeleton_index: dict[str, list[int]] = defaultdict(list)
        for index in self.target_indices:
            target = targets[index]
            for norm in sorted(target["_norms"]):
                self.norm_index[norm].append(index)
            for skeleton in sorted(target["_skeletons"]):
                self.skeleton_index[skeleton].append(index)

    def _candidates(self, line: str) -> list[int]:
        line_norms, line_skeletons = signatures(line)
        candidate_map: set[int] = set()
        for norm in line_norms:
            candidate_map.update(self.norm_index.get(norm, ()))
        if not candidate_map:
            for skeleton in line_skeletons:
                candidate_map.update(self.skeleton_index.get(skeleton, ()))
        return sorted(candidate_map)

    def match(
        self,
        lines: Sequence[str],
        flags: Sequence[str | None],
    ) -> tuple[
        dict[int, tuple[int, str, int]],
        list[tuple[Any, ...]],
        list[tuple[int, int]],
    ]:
        used: set[int] = set()
        cursor = 0
        previous_composition: str | None = None
        results: dict[int, tuple[int, str, int]] = {}
        diagnostics: list[tuple[Any, ...]] = []
        ambiguous: list[tuple[int, int]] = []

        for line_index, line in enumerate(lines):
            if flags[line_index] is not None:
                continue
            candidates = self._candidates(line)
            if not candidates:
                diagnostics.append(("nomatch", line_index, line))
                continue
            if len(candidates) > 1:
                ambiguous.append((line_index, len(candidates)))
            line_norms, line_skeletons = signatures(line)
            normalized_line = normalize_for_match(line)

            def score(target_index: int) -> tuple[int, int, int, int]:
                target = self.targets[target_index]
                if normalized_line == normalize_for_match(target["_text"]):
                    rank = 0
                elif line_norms & target["_norms"]:
                    rank = 1
                else:
                    rank = 2
                is_used = 1 if target_index in used else 0
                same_composition = (
                    1
                    if previous_composition is not None
                    and target["composition_id"] == previous_composition
                    else 0
                )
                if target_index >= cursor:
                    distance = target_index - cursor
                else:
                    distance = (cursor - target_index) + (
                        0 if same_composition else 100000
                    )
                return (rank, is_used, distance, target_index)

            chosen_index = min(candidates, key=score)
            target = self.targets[chosen_index]
            if chosen_index in used:
                diagnostics.append(
                    (
                        "duplicate_target",
                        line_index,
                        target["kind"],
                        target["composition_id"],
                    )
                )
            if (
                chosen_index < cursor
                and target["composition_id"] != previous_composition
            ):
                diagnostics.append(
                    (
                        "backward_jump",
                        line_index,
                        target["kind"],
                        target["composition_id"],
                        chosen_index,
                        cursor,
                    )
                )
            used.add(chosen_index)
            cursor = max(cursor, chosen_index + 1)
            previous_composition = target["composition_id"]

            if line == target["_text"]:
                method = "exact"
            elif line_norms & target["_norms"]:
                method = "normalized"
            elif line_skeletons & target["_skeletons"]:
                method = "skeleton"
            else:
                diagnostics.append(("unclassified_match", line_index))
                continue
            results[line_index] = (chosen_index, method, len(candidates))

        return results, diagnostics, ambiguous


def _compact_counts(counter: Mapping[str, int], keys: Sequence[str]) -> dict[str, int]:
    return {
        key: int(counter[key])
        for key in keys
        if int(counter.get(key, 0))
    }


def _mapped_line_record(
    *,
    index: int,
    content: str,
    disposition: str,
    content_use: str,
    method: str,
    target_ids: Sequence[str],
    similarity: float | None = None,
    candidate_count: int | None = None,
    embedded_title: str | None = None,
    duplicate_of: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "index": index,
        "content": content,
        "disposition": disposition,
        "content_use": content_use,
        "match_method": method,
        "targets": list(target_ids),
        "target_kinds": [
            target_id.split(":", 1)[0] for target_id in target_ids
        ],
    }
    if similarity is not None:
        record["similarity"] = similarity
    if candidate_count is not None and candidate_count > 1:
        record["candidate_count"] = candidate_count
    if embedded_title is not None:
        record["embedded_title"] = embedded_title
    if duplicate_of is not None:
        record["duplicate_of"] = dict(duplicate_of)
    return record


def _structural_line_record(
    *,
    index: int,
    marker_kind: str,
    associated_target_id: str | None,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "index": index,
        "content": "blank",
        "disposition": "structural_marker",
        "content_use": "structural_blank",
        "marker_kind": marker_kind,
        "targets": [],
        "target_kinds": [],
    }
    if associated_target_id is not None:
        record["associated_target_id"] = associated_target_id
    return record


# ---------------------------------------------------------------------------
# Genre mappers
# ---------------------------------------------------------------------------


def _check_work_record(
    work: Mapping[str, Any],
    *,
    canonical_work_uid: str,
    work_mapping_status: str,
    metadata_status: str,
    lines: Sequence[Mapping[str, Any]],
    extra: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    content_states = legacy_line_content_states(work)
    if len(content_states) != len(lines):
        raise MigrationError(
            f"{work['uid']}: mapped lines {len(lines)} != {len(content_states)}"
        )
    for index, (state, record) in enumerate(zip(content_states, lines)):
        if record.get("index") != index:
            raise MigrationError(
                f"{work['uid']}: line index mismatch at {index}"
            )
        if record.get("content") != state:
            raise MigrationError(
                f"{work['uid']} line {index}: content state mismatch"
            )

    disposition_counts = Counter(record["disposition"] for record in lines)
    content_use_counts = Counter(record["content_use"] for record in lines)
    method_counts = Counter(
        line["match_method"] for line in lines if line.get("match_method")
    )
    nonempty_count = sum(1 for state in content_states if state == "present")
    blank_count = len(content_states) - nonempty_count

    record: dict[str, Any] = {
        "legacy_uid": work["uid"],
        "legacy_id": work["id"],
        "genre": work["genre"],
        "canonical_work_uid": canonical_work_uid,
        "work_mapping_status": work_mapping_status,
        "work_metadata_status": metadata_status,
        "legacy_line_count": len(lines),
        "nonempty_line_count": nonempty_count,
        "blank_line_count": blank_count,
        "line_dispositions": _compact_counts(
            disposition_counts, VALID_LINE_DISPOSITIONS
        ),
        "line_content_uses": _compact_counts(content_use_counts, VALID_CONTENT_USE),
        "line_match_methods": _compact_counts(method_counts, VALID_MATCH_METHODS),
        "work_fields": legacy_work_field_summary(work, metadata_status),
    }
    if extra:
        for key, value in extra.items():
            if key in record:
                raise MigrationError(f"Duplicate work record key: {key}")
            record[key] = value
    record["lines"] = list(lines)
    return record


def map_positional_shabad_work(
    uid: str,
    work: Mapping[str, Any],
    targets: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    indices = [
        index
        for index in work_target_indices(targets, uid)
        if targets[index]["kind"] == "main"
    ]
    indices.sort(key=lambda index: targets[index]["line_index"])
    lines = work["lines"]
    if len(indices) != len(lines):
        raise MigrationError(
            f"{uid}: shabad target lines {len(indices)} != legacy {len(lines)}"
        )
    states = legacy_line_content_states(work)
    mapped: list[dict[str, Any]] = []
    for line_index, target_index in enumerate(indices):
        target = targets[target_index]
        method, similarity = compare_text(
            lines[line_index], target["_text"], allow_fuzzy=True
        )
        if method is None:
            left = R.consonant_skeleton(lines[line_index])
            right = R.consonant_skeleton(target["_text"])
            ratio = R.sequence_similarity(left, right)
            raise MigrationError(
                f"{uid} line {line_index}: no shabad match "
                f"(similarity {ratio:.6f})"
            )
        content = states[line_index]
        mapped.append(
            _mapped_line_record(
                index=line_index,
                content=content,
                disposition="mapped_retained",
                content_use=(
                    "retained_active" if content == "present" else "blank_mapped_target"
                ),
                method=method,
                target_ids=[target["target_id"]],
                similarity=similarity,
            )
        )
    return mapped


def _map_greedy_targets(
    uid: str,
    work: Mapping[str, Any],
    targets: Sequence[Mapping[str, Any]],
    *,
    target_kinds: Sequence[str] | None = None,
    structural_flags: Sequence[str | None] | None = None,
    marker_association: Mapping[str, str] | None = None,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Map a work's non-structural lines via deterministic greedy matching."""
    indices = work_target_indices(targets, uid)
    if target_kinds is not None:
        allowed = set(target_kinds)
        indices = [
            index for index in indices if targets[index]["kind"] in allowed
        ]
    if not indices:
        raise MigrationError(f"{uid}: no candidate targets for {work['genre']}")
    lines = work["lines"]
    states = legacy_line_content_states(work)
    flags = (
        list(structural_flags)
        if structural_flags is not None
        else [None] * len(lines)
    )
    if len(flags) != len(lines):
        raise MigrationError(f"{uid}: structural flags length mismatch")

    matcher = WorkMatcher(indices, targets)
    results, diagnostics, ambiguous = matcher.match(lines, flags)
    if diagnostics:
        raise MigrationError(f"{uid}: greedy matching diagnostics: {diagnostics}")

    mapped_indices = sorted(results)
    mapped: list[dict[str, Any]] = []
    for line_index in range(len(lines)):
        marker_kind = flags[line_index]
        if marker_kind is not None:
            associated: int | None = None
            direction = (marker_association or {}).get(marker_kind, "next")
            if direction == "previous":
                candidates = [i for i in mapped_indices if i < line_index]
                if candidates:
                    associated = candidates[-1]
            else:
                candidates = [i for i in mapped_indices if i > line_index]
                if candidates:
                    associated = candidates[0]
            if states[line_index] != "blank":
                raise MigrationError(
                    f"{uid} line {line_index}: structural marker has content"
                )
            associated_target_id = (
                targets[results[associated][0]]["target_id"]
                if associated is not None
                else None
            )
            mapped.append(
                _structural_line_record(
                    index=line_index,
                    marker_kind=marker_kind,
                    associated_target_id=associated_target_id,
                )
            )
            continue

        if line_index not in results:
            raise MigrationError(f"{uid} line {line_index}: no mapping result")
        target_index, method, candidate_count = results[line_index]
        target = targets[target_index]
        content = states[line_index]
        if target["kind"] == "excluded_appendix":
            disposition = "mapped_excluded_appendix"
            content_use = "excluded_appendix"
        else:
            disposition = "mapped_retained"
            content_use = (
                "retained_active" if content == "present" else "blank_mapped_target"
            )
        mapped.append(
            _mapped_line_record(
                index=line_index,
                content=content,
                disposition=disposition,
                content_use=content_use,
                method=method,
                target_ids=[target["target_id"]],
                candidate_count=candidate_count,
            )
        )

    ambiguity_notes = [
        f"{uid}:{line_index}:{count}" for line_index, count in ambiguous
    ]
    return mapped, ambiguity_notes


def _pad_structural_flags(lines: Sequence[str]) -> list[str | None]:
    flags: list[str | None] = []
    for index, line in enumerate(lines):
        if index < 2 and (
            line.startswith("पद - राग") or line.startswith("Pad Raag")
        ):
            flags.append("pad_raag_header")
        elif normalize_for_match(line) in STRUCTURAL_TIPANI_FORMS:
            flags.append("standalone_tipani_marker")
        else:
            flags.append(None)
    return flags


def _sakhi_structural_flags(lines: Sequence[str]) -> list[str | None]:
    flags: list[str | None] = []
    for line in lines:
        if line.startswith("— [दोहा"):
            flags.append("sakhi_doha_marker")
        elif normalize_for_match(line) in STRUCTURAL_TIPANI_FORMS:
            flags.append("standalone_tipani_marker")
        else:
            flags.append(None)
    return flags


def map_ramaini_works(
    legacy: Mapping[str, Any],
    raws: Mapping[str, Mapping[str, Any]],
    targets: Sequence[Mapping[str, Any]],
) -> dict[str, tuple[list[dict[str, Any]], dict[str, Any]]]:
    """Map cumulative Ramainis to clean section targets as superseded refs.

    ``kabir_ramaini_2..8`` are cumulative suffixes of the seven clean raw
    sections. Their legacy lines are mapped only as superseded reference
    targets (fresh content is authored in Steps 3.6/3.7). ``kabir_ramaini_1``
    is a removed duplicate alias: 23 Suho pad lines + 1 boundary line + 534
    duplicated ``kabir_ramaini_2`` lines.
    """
    raw_records = sorted(
        raws["gv_ramaini"]["records"], key=lambda record: record["order"]
    )
    target_index_by_id = {
        target["target_id"]: index for index, target in enumerate(targets)
    }
    target_lookup: dict[tuple[str, int], Mapping[str, Any]] = {}
    for target in targets:
        if (
            target["kind"] == "main"
            and target["composition_id"] is not None
            and (target["work_uid"] or "").startswith("kabir_ramaini_")
        ):
            key = (target["composition_id"], target["line_index"])
            if key in target_lookup:
                raise MigrationError(f"Duplicate ramaini main target {key}")
            target_lookup[key] = target
    if len(target_lookup) != S.TARGET_GV_RAMAINI_LINE_COUNT:
        raise MigrationError(
            f"Ramaini main target count {len(target_lookup)} != "
            f"{S.TARGET_GV_RAMAINI_LINE_COUNT}"
        )

    results: dict[str, tuple[list[dict[str, Any]], dict[str, Any]]] = {}
    referenced_ramaini_targets: set[str] = set()

    for start_index in range(len(raw_records)):
        start_record = raw_records[start_index]
        work_uid = S.LEGACY_GV_RAMAINI_WORK_UIDS[start_record["ramaini_key"]]
        work = legacy[work_uid]
        states = legacy_line_content_states(work)
        entries: list[dict[str, Any]] = []
        for record in raw_records[start_index:]:
            for line_index, line in enumerate(record["lines"]):
                target = target_lookup[(record["composition_id"], line_index)]
                if line_index == 0 and entries:
                    previous = entries[-1]
                    previous["target_ids"].append(target["target_id"])
                    previous["embedded_title"] = record["ramaini_title"]
                    previous["joined_text"] = (
                        targets[previous["primary_target_index"]]["_text"]
                        + record["ramaini_title"]
                        + line
                    )
                else:
                    entries.append(
                        {
                            "primary_target_index": target_index_by_id[
                                target["target_id"]
                            ],
                            "target_ids": [target["target_id"]],
                            "text": line,
                            "joined_text": None,
                            "embedded_title": None,
                        }
                    )
        if len(entries) != len(work["lines"]):
            raise MigrationError(
                f"{work_uid}: cumulative entries {len(entries)} != "
                f"legacy lines {len(work['lines'])}"
            )
        mapped: list[dict[str, Any]] = []
        for index, entry in enumerate(entries):
            if entry["embedded_title"] is not None:
                comparison_text = entry["joined_text"]
            else:
                comparison_text = entry["text"]
            method, _similarity = compare_text(
                work["lines"][index], comparison_text, allow_fuzzy=False
            )
            if method not in ("exact", "normalized"):
                raise MigrationError(
                    f"{work_uid} line {index}: unexpected cumulative match "
                    f"{method!r}"
                )
            if states[index] != "present":
                raise MigrationError(
                    f"{work_uid} line {index}: cumulative content unexpectedly blank"
                )
            mapped.append(
                _mapped_line_record(
                    index=index,
                    content="present",
                    disposition="superseded_reference",
                    content_use="superseded_reference",
                    method=method,
                    target_ids=entry["target_ids"],
                    embedded_title=entry["embedded_title"],
                )
            )
            referenced_ramaini_targets.update(entry["target_ids"])
        results[work_uid] = (
            mapped,
            {
                "canonical_work_uid": work_uid,
                "work_mapping_status": "superseded_reference_only",
                "metadata_status": "superseded_pending_fresh_authoring",
                "extra": None,
            },
        )

    # Every clean raw Ramaini main target is referenced by the superseded
    # cumulative legacy works (541/541).
    if len(referenced_ramaini_targets) != S.TARGET_GV_RAMAINI_LINE_COUNT:
        raise MigrationError(
            "Cumulative Ramaini mappings do not cover all clean raw targets: "
            f"{len(referenced_ramaini_targets)}"
        )

    # Removed duplicate alias kabir_ramaini_1.
    alias_uid = S.LEGACY_REMOVED_SUHO_RAMAINI_UID
    alias_work = legacy[alias_uid]
    target_uid = S.LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID
    pad_work = legacy[target_uid]
    ramaini_2 = legacy["kabir_ramaini_2"]
    ramaini_2_lines = results["kabir_ramaini_2"][0]
    states = legacy_line_content_states(alias_work)
    if len(alias_work["lines"]) != 558 or states[23] != "blank":
        raise MigrationError("kabir_ramaini_1 structural shape changed")
    if any(state != "present" for i, state in enumerate(states) if i != 23):
        raise MigrationError("kabir_ramaini_1 non-boundary lines must have content")
    for field in (
        "lines",
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ):
        if alias_work[field][:23] != pad_work[field][2:25]:
            raise MigrationError(
                f"kabir_ramaini_1 lines 0..22 no longer duplicate "
                f"kabir_pad_16 {field}[2:25]"
            )
        if alias_work[field][24:] != ramaini_2[field][1:]:
            raise MigrationError(
                f"kabir_ramaini_1 lines 24..557 no longer duplicate "
                f"kabir_ramaini_2 {field}[1:]"
            )

    excluded_suho = raws["gv_ramaini"].get("excluded_suho")
    if not excluded_suho or not excluded_suho.get("notes"):
        raise MigrationError("Missing excluded Suho note data")
    expected_boundary = (
        excluded_suho["notes"][0]["text"]
        + raw_records[0]["ramaini_title"]
        + raw_records[0]["lines"][0]
    )
    if alias_work["lines"][23] != expected_boundary:
        raise MigrationError("kabir_ramaini_1 boundary line shape changed")

    target_ids = {target["target_id"] for target in targets}
    suho_note_targets = sorted(
        {
            target["target_id"]
            for target in targets
            if target["composition_id"] == "gv_pad_suho_1"
            and target["kind"] == "note"
            and target["note_index"] == 0
            and target["line_index"] == 0
        }
    )
    if len(suho_note_targets) != 1:
        raise MigrationError(
            f"Expected one Suho note target, found {suho_note_targets}"
        )
    suho_note_target_id = suho_note_targets[0]
    granth_bavani_line0_id = "main:gv_ramaini_granth_bavani:0"
    if granth_bavani_line0_id not in target_ids:
        raise MigrationError("Missing granth_bavani line 0 target")

    alias_lines: list[dict[str, Any]] = []
    for index in range(23):
        pad_target_id = f"main:gv_pad_suho_1:{index}"
        if pad_target_id not in target_ids:
            raise MigrationError(f"Missing Suho pad target {pad_target_id}")
        alias_lines.append(
            _mapped_line_record(
                index=index,
                content="present",
                disposition="duplicate_covered",
                content_use="duplicate_of_retained",
                method="exact",
                target_ids=[pad_target_id],
                duplicate_of={
                    "work_uid": target_uid,
                    "line_index": index + 2,
                },
            )
        )
    alias_lines.append(
        _mapped_line_record(
            index=23,
            content="blank",
            disposition="duplicate_boundary",
            content_use="duplicate_boundary",
            method="exact",
            target_ids=[suho_note_target_id, granth_bavani_line0_id],
            embedded_title=raw_records[0]["ramaini_title"],
            duplicate_of={
                "excluded_source": "granthavali_ramainis.excluded_suho",
                "note_target_id": suho_note_target_id,
                "section_start_work_uid": "kabir_ramaini_2",
                "section_start_line_index": 0,
            },
        )
    )
    for index in range(24, 558):
        source_line_index = index - 24
        # Legacy aliases duplicate ramaini_2 lines 1..534 (not 0..533).
        source = ramaini_2_lines[source_line_index + 1]
        alias_lines.append(
            _mapped_line_record(
                index=index,
                content="present",
                disposition="duplicate_covered",
                content_use="duplicate_of_superseded",
                method=source["match_method"],
                target_ids=source["targets"],
                embedded_title=source.get("embedded_title"),
                duplicate_of={
                    "work_uid": "kabir_ramaini_2",
                    "line_index": source_line_index + 1,
                },
            )
        )
    results[alias_uid] = (
        alias_lines,
        {
            "canonical_work_uid": target_uid,
            "work_mapping_status": "alias_duplicate",
            "metadata_status": "alias_duplicate_not_migrated",
            "extra": {"alias_target_work_uid": target_uid},
        },
    )
    return results


# ---------------------------------------------------------------------------
# Artifact assembly helpers
# ---------------------------------------------------------------------------


def _work_sort_key(item: tuple[str, Mapping[str, Any]]) -> tuple[Any, ...]:
    uid, work = item
    return (GENRE_ORDER.index(work["genre"]), int(work["id"]), uid)


def _expected_genre_for_work_uid(work_uid: str | None) -> str | None:
    if not work_uid:
        return None
    prefix_map = (
        ("kabir_shabad_", "shabad"),
        ("kabir_salok_", "salok"),
        ("kabir_doha_", "doha"),
        ("kabir_ramaini_", "ramaini"),
        ("kabir_sakhi_", "sakhi"),
        ("kabir_pad_", "pad"),
    )
    for prefix, genre in prefix_map:
        if work_uid.startswith(prefix):
            return genre
    raise MigrationError(f"Unrecognized work_uid prefix: {work_uid}")


def build_work_records(
    legacy: Mapping[str, Mapping[str, Any]],
    raws: Mapping[str, Mapping[str, Any]],
    targets: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    ramaini_results = map_ramaini_works(legacy, raws, targets)
    records: list[dict[str, Any]] = []

    for uid, work in sorted(legacy.items(), key=_work_sort_key):
        genre = work["genre"]
        if genre == "shabad":
            lines = map_positional_shabad_work(uid, work, targets)
            record = _check_work_record(
                work,
                canonical_work_uid=uid,
                work_mapping_status="mapped_retained",
                metadata_status="retained_to_canonical_work",
                lines=lines,
            )
        elif genre in ("salok", "doha"):
            lines, _ambiguity_notes = _map_greedy_targets(uid, work, targets)
            record = _check_work_record(
                work,
                canonical_work_uid=uid,
                work_mapping_status="mapped_retained",
                metadata_status="retained_to_canonical_work",
                lines=lines,
            )
        elif genre == "ramaini":
            lines, meta = ramaini_results[uid]
            record = _check_work_record(
                work,
                canonical_work_uid=meta["canonical_work_uid"],
                work_mapping_status=meta["work_mapping_status"],
                metadata_status=meta["metadata_status"],
                lines=lines,
                extra=meta.get("extra"),
            )
        elif genre == "sakhi":
            structure = _sakhi_structural_flags(work["lines"])
            lines, _ambiguity_notes = _map_greedy_targets(
                uid,
                work,
                targets,
                structural_flags=structure,
                marker_association={
                    "sakhi_doha_marker": "previous",
                    "standalone_tipani_marker": "next",
                },
            )
            record = _check_work_record(
                work,
                canonical_work_uid=uid,
                work_mapping_status="mapped_retained",
                metadata_status="retained_to_canonical_work",
                lines=lines,
            )
        elif genre == "pad":
            structure = _pad_structural_flags(work["lines"])
            lines, _ambiguity_notes = _map_greedy_targets(
                uid,
                work,
                targets,
                structural_flags=structure,
                marker_association={
                    "pad_raag_header": "next",
                    "standalone_tipani_marker": "next",
                },
            )
            record = _check_work_record(
                work,
                canonical_work_uid=uid,
                work_mapping_status="mapped_retained",
                metadata_status="retained_to_canonical_work",
                lines=lines,
            )
        else:
            raise MigrationError(f"Unsupported legacy genre: {genre}")
        records.append(record)

    target_work_uids = {
        target["work_uid"] for target in targets if target["work_uid"] is not None
    }
    legacy_uids = set(legacy)
    if target_work_uids - legacy_uids != set(S.TARGET_NEW_CANONICAL_WORK_UIDS):
        raise MigrationError(
            "Target-only works do not equal frozen new canonical UIDs: "
            f"{sorted(target_work_uids - legacy_uids)}"
        )
    if legacy_uids - target_work_uids != {S.LEGACY_REMOVED_SUHO_RAMAINI_UID}:
        raise MigrationError(
            "Legacy-only works do not equal removed Suho Ramaini alias: "
            f"{sorted(legacy_uids - target_work_uids)}"
        )
    return records


def _compute_target_coverage(
    targets: Sequence[dict[str, Any]],
    work_records: Sequence[Mapping[str, Any]],
) -> dict[str, Counter[str]]:
    target_ids = {target["target_id"] for target in targets}
    reference_dispositions: dict[str, set[str]] = defaultdict(set)
    for work_record in work_records:
        for line in work_record["lines"]:
            for target_id in line.get("targets", []):
                if target_id not in target_ids:
                    raise MigrationError(
                        f"{work_record['legacy_uid']} line {line['index']}: "
                        f"unknown target {target_id}"
                    )
                reference_dispositions[target_id].add(line["disposition"])

    coverage_counts: dict[str, Counter[str]] = {
        "kind_total": Counter(),
        "kind_coverage": Counter(),
    }
    for target in targets:
        dispositions = reference_dispositions.get(target["target_id"], set())
        if "mapped_retained" in dispositions:
            coverage = "mapped_retained"
        elif "mapped_excluded_appendix" in dispositions:
            coverage = "mapped_excluded_appendix"
        elif dispositions & {
            "superseded_reference",
            "duplicate_covered",
            "duplicate_boundary",
        }:
            coverage = "superseded_reference_only"
        else:
            coverage = "raw_only"
        target["coverage"] = coverage
        coverage_counts["kind_total"][target["kind"]] += 1
        coverage_counts["kind_coverage"][(target["kind"], coverage)] += 1
    return coverage_counts


def _raw_only_gap_reason(target: Mapping[str, Any]) -> str:
    if target["kind"] == "editorial_frontmatter":
        return "editorial_frontmatter_gap"
    if target["work_uid"] in S.TARGET_NEW_CANONICAL_WORK_UIDS:
        return "new_canonical_work_content_gap"
    if target["work_uid"] in (
        S.READER_SUPPLEMENTAL_SALOK_WORK_UIDS["sggs_salok_supplement_1"],
        S.READER_SUPPLEMENTAL_SALOK_WORK_UIDS["sggs_salok_supplement_2"],
    ):
        return "supplemental_metadata_gap"
    return "legacy_main_variant_note_gap"


# ---------------------------------------------------------------------------
# Aggregation, reports, validation, and CLI
# ---------------------------------------------------------------------------

RAW_ONLY_REASONS = (
    "new_canonical_work_content_gap",
    "legacy_main_variant_note_gap",
    "supplemental_metadata_gap",
    "editorial_frontmatter_gap",
)
TARGET_COVERAGES = (
    "mapped_retained",
    "mapped_excluded_appendix",
    "superseded_reference_only",
    "raw_only",
)
WORK_MAPPING_STATUSES = (
    "mapped_retained",
    "superseded_reference_only",
    "alias_duplicate",
)
WORK_METADATA_STATUSES = (
    "retained_to_canonical_work",
    "superseded_pending_fresh_authoring",
    "alias_duplicate_not_migrated",
)
UNMAPPED_EXTRA_KEYS = ("reason", "similarity")


def _full_counts(counter: Mapping[str, int], keys: Sequence[str]) -> dict[str, int]:
    return {key: int(counter.get(key, 0)) for key in keys}


def _aggregate_works(work_records: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    for genre in GENRE_ORDER:
        if not any(record["genre"] == genre for record in work_records):
            raise MigrationError(f"No legacy works found for genre {genre}")
    by_genre: dict[str, Any] = {}
    for genre in GENRE_ORDER:
        works = [record for record in work_records if record["genre"] == genre]
        lines = [line for work in works for line in work["lines"]]
        disposition_counts = Counter(
            line["disposition"] for line in lines
        )
        content_use_counts = Counter(line["content_use"] for line in lines)
        method_counts = Counter(
            line["match_method"]
            for line in lines
            if line.get("match_method") is not None
        )
        mapping_counts = Counter(
            work["work_mapping_status"] for work in works
        )
        metadata_counts = Counter(
            work["work_metadata_status"] for work in works
        )
        nonempty_count = sum(
            1 for work in works for line in work["lines"]
            if line["content"] == "present"
        )
        by_genre[genre] = {
            "work_count": len(works),
            "line_count": len(lines),
            "nonempty_line_count": nonempty_count,
            "blank_line_count": len(lines) - nonempty_count,
            "line_dispositions": _full_counts(
                disposition_counts, VALID_LINE_DISPOSITIONS
            ),
            "line_content_uses": _full_counts(
                content_use_counts, VALID_CONTENT_USE
            ),
            "line_match_methods": _full_counts(
                method_counts, VALID_MATCH_METHODS
            ),
            "work_mapping_statuses": _full_counts(
                mapping_counts, WORK_MAPPING_STATUSES
            ),
            "work_metadata_statuses": _full_counts(
                metadata_counts, WORK_METADATA_STATUSES
            ),
        }
    return by_genre


def _build_work_metadata_accounting(
    work_records: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    field_stats = {
        field: {
            "present": 0,
            "nonempty": 0,
            "migrated_nonempty": 0,
            "not_migrated_nonempty": 0,
        }
        for field in EXPECTED_LEGACY_WORK_FIELDS
    }
    mapping_counts = Counter(
        record["work_mapping_status"] for record in work_records
    )
    metadata_counts = Counter(
        record["work_metadata_status"] for record in work_records
    )
    not_migrated_works: list[str] = []
    for record in work_records:
        work_fields = record["work_fields"]
        if record["work_metadata_status"] != "retained_to_canonical_work":
            not_migrated_works.append(record["legacy_uid"])
        for field in work_fields["present"]:
            field_stats[field]["present"] += 1
        for field in work_fields["nonempty"]:
            field_stats[field]["nonempty"] += 1
        for field in work_fields["migrated_nonempty"]:
            field_stats[field]["migrated_nonempty"] += 1
        for field in work_fields["not_migrated_nonempty"]:
            field_stats[field]["not_migrated_nonempty"] += 1

    total_values = sum(item["present"] for item in field_stats.values())
    nonempty_values = sum(item["nonempty"] for item in field_stats.values())
    migrated_values = sum(
        item["migrated_nonempty"] for item in field_stats.values()
    )
    not_migrated_values = sum(
        item["not_migrated_nonempty"] for item in field_stats.values()
    )
    return {
        "work_count": len(work_records),
        "expected_fields": list(EXPECTED_LEGACY_WORK_FIELDS),
        "field_value_count": total_values,
        "nonempty_field_value_count": nonempty_values,
        "migrated_field_value_count": migrated_values,
        "not_migrated_field_value_count": not_migrated_values,
        "all_fields_present": all(
            item["present"] == len(work_records)
            for item in field_stats.values()
        ),
        "all_fields_nonempty": all(
            item["nonempty"] == len(work_records)
            for item in field_stats.values()
        ),
        "by_field": field_stats,
        "work_mapping_statuses": _full_counts(
            mapping_counts, WORK_MAPPING_STATUSES
        ),
        "work_metadata_statuses": _full_counts(
            metadata_counts, WORK_METADATA_STATUSES
        ),
        "not_migrated_work_uids": sorted(not_migrated_works),
        "duplicate_mirrors": {
            "translation_hindi": "hindi_translation",
            "translation_english": "english_translation",
        },
        "note": (
            "All 562 works have 16 metadata fields (8,992 non-empty field "
            "values). Retained works migrate all metadata; superseded "
            "cumulative Ramainis and the removed kabir_ramaini_1 duplicate "
            "are explicitly not migrated rather than silently discarded. "
            "translation_hindi/english mirror hindi/english_translation "
            "for every work."
        ),
    }


def _build_line_metadata_accounting(
    work_records: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    genre_stats: dict[str, Any] = {}
    total_rows = 0
    nonempty_rows = 0
    blank_rows = 0
    nonempty_field_values = 0
    for genre in GENRE_ORDER:
        works = [record for record in work_records if record["genre"] == genre]
        lines = [line for work in works for line in work["lines"]]
        fields = EXPECTED_LINE_CONTENT_FIELDS[genre]
        row_nonempty = sum(1 for line in lines if line["content"] == "present")
        row_blank = len(lines) - row_nonempty
        field_values = row_nonempty * len(fields)
        total_rows += len(lines)
        nonempty_rows += row_nonempty
        blank_rows += row_blank
        nonempty_field_values += field_values
        genre_stats[genre] = {
            "fields": list(fields),
            "field_count": len(fields),
            "line_count": len(lines),
            "nonempty_row_count": row_nonempty,
            "blank_row_count": row_blank,
            "nonempty_field_value_count": field_values,
        }
    nonempty_uses = Counter(
        line["content_use"]
        for record in work_records
        for line in record["lines"]
        if line["content"] == "present"
    )
    disposition_counts = Counter(
        line["disposition"]
        for record in work_records
        for line in record["lines"]
    )
    content_use_counts = Counter(
        line["content_use"]
        for record in work_records
        for line in record["lines"]
    )
    by_field: dict[str, dict[str, int]] = {}
    for field in (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ):
        field_genres = [
            genre
            for genre in GENRE_ORDER
            if field in EXPECTED_LINE_CONTENT_FIELDS[genre]
        ]
        field_nonempty_rows = sum(
            genre_stats[genre]["nonempty_row_count"] for genre in field_genres
        )
        total_rows_with_field = sum(
            genre_stats[genre]["line_count"] for genre in field_genres
        )
        by_field[field] = {
            "genres": field_genres,
            "row_count": total_rows_with_field,
            "nonempty_row_count": field_nonempty_rows,
            "blank_row_count": total_rows_with_field - field_nonempty_rows,
        }
    return {
        "line_total": total_rows,
        "nonempty_row_total": nonempty_rows,
        "blank_row_total": blank_rows,
        "nonempty_field_value_total": nonempty_field_values,
        "all_content_fields_row_aligned": True,
        "by_genre": genre_stats,
        "by_field": by_field,
        "line_dispositions": _full_counts(
            disposition_counts, VALID_LINE_DISPOSITIONS
        ),
        "line_content_uses": _full_counts(
            content_use_counts, VALID_CONTENT_USE
        ),
        "nonempty_row_content_uses": {
            key: int(nonempty_uses.get(key, 0))
            for key in (
                "retained_active",
                "excluded_appendix",
                "superseded_reference",
                "duplicate_of_retained",
                "duplicate_of_superseded",
            )
        },
        "blank_row_content_uses": {
            key: int(content_use_counts.get(key, 0))
            for key in (
                "structural_blank",
                "blank_mapped_target",
                "duplicate_boundary",
            )
        },
    }


def _build_changed_report(
    work_records: Sequence[Mapping[str, Any]],
    legacy: Mapping[str, Mapping[str, Any]],
    targets: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    match_totals: Counter[str] = Counter()
    match_by_genre: dict[str, Counter[str]] = {
        genre: Counter() for genre in GENRE_ORDER
    }
    target_text = {target["target_id"]: target["_text"] for target in targets}
    non_exact_lines: list[dict[str, Any]] = []
    for record in work_records:
        genre = record["genre"]
        legacy_uid = record["legacy_uid"]
        legacy_lines = legacy[legacy_uid]["lines"]
        for line in record["lines"]:
            method = line.get("match_method")
            if method is None:
                continue
            match_totals[method] += 1
            match_by_genre[genre][method] += 1
            if method == "exact":
                continue
            entry: dict[str, Any] = {
                "legacy_uid": legacy_uid,
                "genre": genre,
                "line_index": line["index"],
                "method": method,
                "legacy_text": legacy_lines[line["index"]],
                "targets": list(line["targets"]),
                "target_texts": [
                    target_text[target_id] for target_id in line["targets"]
                ],
            }
            if "similarity" in line:
                entry["similarity"] = line["similarity"]
            if "embedded_title" in line:
                entry["embedded_title"] = line["embedded_title"]
            non_exact_lines.append(entry)
    return {
        "match_method_totals": _full_counts(match_totals, VALID_MATCH_METHODS),
        "match_methods_by_genre": {
            genre: _full_counts(counts, VALID_MATCH_METHODS)
            for genre, counts in match_by_genre.items()
        },
        "non_exact_line_count": len(non_exact_lines),
        "non_exact_lines": non_exact_lines,
    }


def _build_duplicate_coverage(
    legacy: Mapping[str, Mapping[str, Any]],
    reconciliation: Mapping[str, Any],
    raws: Mapping[str, Mapping[str, Any]],
    targets: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    target_ids = {target["target_id"] for target in targets}
    pp_records = raws["pad_parishisht"]["records"]
    pp_numbers_all = {record["pad_number"] for record in pp_records}
    sp_records = raws["sakhi_parishisht"]["records"]
    sp_composition_ids = sorted(
        record["composition_id"] for record in sp_records
    )

    pp_match_links = reconciliation["crosswalks"]["pp_pads_to_sggs_shabads"][
        "links"
    ]
    pp_matched_numbers = {link["pp_number"] for link in pp_match_links}
    pp_only_items = reconciliation["pp_only_dispositions"]["items"]
    pp_unique_numbers = {
        item["pp_number"]
        for item in pp_only_items
        if item["category"] == "unique_candidate"
    }
    pp_only_linked_numbers = {
        item["pp_number"]
        for item in pp_only_items
        if item["category"] == "linked"
    }
    pp_excluded_or_duplicate_numbers = {
        item["pp_number"]
        for item in pp_only_items
        if item["category"] in ("duplicate_of", "exclude")
    }
    if not (
        len(pp_matched_numbers) == 145
        and len(pp_only_linked_numbers) == 27
        and len(pp_unique_numbers) == 49
        and not pp_excluded_or_duplicate_numbers
        and not (pp_matched_numbers & pp_only_linked_numbers)
        and not (pp_matched_numbers & pp_unique_numbers)
        and not (pp_only_linked_numbers & pp_unique_numbers)
        and (
            pp_matched_numbers
            | pp_only_linked_numbers
            | pp_unique_numbers
        )
        == pp_numbers_all
    ):
        raise MigrationError("PP linked/unique partition does not match raw PP 221")
    if tuple(sorted(pp_unique_numbers)) != tuple(S.READER_UNIQUE_PP_PAD_NUMBERS):
        raise MigrationError("PP unique pad numbers disagree with schema")
    linked_pp_numbers = pp_matched_numbers | pp_only_linked_numbers
    linked_pp_composition_ids = sorted(
        f"pad_parishisht_{number}" for number in linked_pp_numbers
    )
    if len(linked_pp_composition_ids) != 172:
        raise MigrationError("Expected 172 linked PP records")
    if len(pp_match_links) != 145 or len(pp_only_linked_numbers) != 27:
        raise MigrationError("Unexpected linked PP crosswalk counts")

    sp_links = reconciliation["crosswalks"]["sp_entries_to_sggs_saloks"][
        "links"
    ]
    if (
        len(sp_records) != 192
        or len(sp_links) != 192
        or len(sp_composition_ids) != 192
        or len({link["sp_id"] for link in sp_links}) != 192
    ):
        raise MigrationError("Linked SP accounting mismatch")

    excluded_suho = raws["gv_ramaini"].get("excluded_suho") or {}
    suho_pad_records = [
        record
        for record in raws["gv_pad"]["records"]
        if record["composition_id"] == "gv_pad_suho_1"
    ]
    if len(suho_pad_records) != 1:
        raise MigrationError("Missing raw gv_pad_suho_1 record")
    suho_pad = suho_pad_records[0]
    if not (
        excluded_suho.get("composition_id") == "gv_pad_suho_1"
        and excluded_suho.get("verse_line_count") == len(suho_pad["lines"])
        and len(suho_pad["lines"]) == 23
    ):
        raise MigrationError("Excluded Suho duplicate verse line count mismatch")
    excluded_notes = excluded_suho.get("notes", [])
    pad_notes = suho_pad.get("notes", [])
    if not (
        len(excluded_notes) == 1
        and len(pad_notes) == 1
        and excluded_notes[0]["text"] == pad_notes[0]["text"]
    ):
        raise MigrationError("Excluded Suho duplicate note mismatch")
    suho_covered_targets = [
        f"main:gv_pad_suho_1:{line_index}"
        for line_index in range(len(suho_pad["lines"]))
    ]
    suho_covered_targets.extend(
        sorted(
            target["target_id"]
            for target in targets
            if target["composition_id"] == "gv_pad_suho_1"
            and target["kind"] == "note"
        )
    )
    for target_id in suho_covered_targets:
        if target_id not in target_ids:
            raise MigrationError(f"Excluded Suho reference missing target {target_id}")

    alias_work = legacy[S.LEGACY_REMOVED_SUHO_RAMAINI_UID]
    return {
        "linked_pad_parishisht": {
            "count": len(linked_pp_composition_ids),
            "matched_to_sggs_shabads": len(pp_matched_numbers),
            "pp_only_linked_to_gv_or_ramaini": len(pp_only_linked_numbers),
            "composition_ids": linked_pp_composition_ids,
            "note": (
                "Already covered by canonical SGGS shabad targets (145) or "
                "reviewed links to GV pad/Ramaini targets (27); excluded "
                "from the raw target universe and raw-only gaps."
            ),
        },
        "linked_sakhi_parishisht": {
            "count": len(sp_composition_ids),
            "canonical_salok_targets": 190,
            "supplemental_salok_targets": 2,
            "composition_ids": sp_composition_ids,
            "note": (
                "All 192 SP entries are reconciled one-to-one to canonical "
                "salok targets (190 canonical + 2 supplemental); excluded "
                "from the raw target universe and raw-only gaps."
            ),
        },
        "excluded_suho_ramaini_source": {
            "source_path": "granthavali_ramainis.excluded_suho",
            "composition_id": "gv_pad_suho_1",
            "verse_line_count": len(suho_pad["lines"]),
            "note_count": len(pad_notes),
            "covered_by_legacy_work": S.LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID,
            "covered_by_targets": sorted(suho_covered_targets),
            "note": (
                "The raw Ramaini page repeats the 23-line Suho pad plus its "
                "Kha-prati note already present in GV pad targets; retained "
                "once through kabir_pad_16 and not a raw-only target gap."
            ),
        },
        "legacy_ramaini_1_alias": {
            "removed_work_uid": S.LEGACY_REMOVED_SUHO_RAMAINI_UID,
            "alias_target_work_uid": S.LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID,
            "legacy_line_count": len(alias_work["lines"]),
            "duplicate_suho_pad_lines": 23,
            "duplicate_ramaini_2_lines": 534,
            "blank_boundary_lines": 1,
            "note": (
                "Removed duplicate Suho/Ramaini work aliased to kabir_pad_16: "
                "lines 0..22 duplicate kabir_pad_16 lines 2..24 across all "
                "five fields; line 23 is a blank note/title/section boundary; "
                "lines 24..557 duplicate kabir_ramaini_2 lines 1..534."
            ),
        },
    }


def _raw_only_entry(target: Mapping[str, Any]) -> dict[str, Any]:
    entry = public_target(target)
    entry["reason"] = _raw_only_gap_reason(target)
    return entry


def _compute_raw_only_reports(
    targets: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    raw_only = [target for target in targets if target["coverage"] == "raw_only"]
    by_kind = Counter(target["kind"] for target in raw_only)
    by_reason = Counter(_raw_only_gap_reason(target) for target in raw_only)
    by_work: Counter[str] = Counter(
        target["work_uid"] if target["work_uid"] is not None else "<unowned>"
        for target in raw_only
    )
    items = [_raw_only_entry(target) for target in raw_only]
    return {
        "count": len(items),
        "by_kind": _full_counts(by_kind, CONTENT_TARGET_KINDS),
        "by_reason": _full_counts(by_reason, RAW_ONLY_REASONS),
        "by_work": {
            key: int(by_work[key]) for key in sorted(by_work)
        },
        "items": items,
    }


def _build_invariants(
    *,
    work_records: Sequence[Mapping[str, Any]],
    targets: Sequence[Mapping[str, Any]],
    raw_only_report: Mapping[str, Any],
    duplicate_coverage: Mapping[str, Any],
    line_accounting: Mapping[str, Any],
) -> dict[str, Any]:
    line_dispositions = Counter(
        line["disposition"]
        for record in work_records
        for line in record["lines"]
    )
    nonempty_uses = Counter(
        line["content_use"]
        for record in work_records
        for line in record["lines"]
        if line["content"] == "present"
    )
    blank_uses = Counter(
        line["content_use"]
        for record in work_records
        for line in record["lines"]
        if line["content"] == "blank"
    )
    mapping_counts = Counter(
        record["work_mapping_status"] for record in work_records
    )
    metadata_counts = Counter(
        record["work_metadata_status"] for record in work_records
    )
    coverage_counts = Counter(target["coverage"] for target in targets)
    mapped_content_count = (
        coverage_counts["mapped_retained"]
        + coverage_counts["mapped_excluded_appendix"]
    )
    raw_only = raw_only_report
    target_kinds = Counter(target["kind"] for target in targets)
    owned_works = {
        target["work_uid"]
        for target in targets
        if target["work_uid"] is not None
    }
    ambiguous_lines = [
        line
        for record in work_records
        for line in record["lines"]
        if int(line.get("candidate_count", 1)) > 1
    ]
    return {
        "legacy_work_total": len(work_records),
        "ambiguous_legacy_line_count": len(ambiguous_lines),
        "ambiguous_legacy_work_count": len(
            {record["legacy_uid"] for record in work_records
             if any(int(line.get("candidate_count", 1)) > 1
                    for line in record["lines"])}
        ),
        "legacy_line_total": sum(len(record["lines"]) for record in work_records),
        "legacy_nonempty_content_row_total": int(
            line_accounting["nonempty_row_total"]
        ),
        "legacy_blank_line_total": int(line_accounting["blank_row_total"]),
        "legacy_nonempty_content_field_value_total": int(
            line_accounting["nonempty_field_value_total"]
        ),
        "legacy_unmapped_work_total": 0,
        "legacy_unmapped_line_total": 0,
        "legacy_unmapped_nonempty_content_row_total": 0,
        "work_mapping_mapped_retained": int(
            mapping_counts["mapped_retained"]
        ),
        "work_mapping_superseded_reference_only": int(
            mapping_counts["superseded_reference_only"]
        ),
        "work_mapping_alias_duplicate": int(mapping_counts["alias_duplicate"]),
        "work_metadata_retained_to_canonical_work": int(
            metadata_counts["retained_to_canonical_work"]
        ),
        "work_metadata_superseded_pending_fresh_authoring": int(
            metadata_counts["superseded_pending_fresh_authoring"]
        ),
        "work_metadata_alias_duplicate_not_migrated": int(
            metadata_counts["alias_duplicate_not_migrated"]
        ),
        "line_disposition_mapped_retained": int(
            line_dispositions["mapped_retained"]
        ),
        "line_disposition_mapped_excluded_appendix": int(
            line_dispositions["mapped_excluded_appendix"]
        ),
        "line_disposition_superseded_reference": int(
            line_dispositions["superseded_reference"]
        ),
        "line_disposition_duplicate_covered": int(
            line_dispositions["duplicate_covered"]
        ),
        "line_disposition_duplicate_boundary": int(
            line_dispositions["duplicate_boundary"]
        ),
        "line_disposition_structural_marker": int(
            line_dispositions["structural_marker"]
        ),
        "nonempty_content_use_retained_active": int(
            nonempty_uses["retained_active"]
        ),
        "nonempty_content_use_excluded_appendix": int(
            nonempty_uses["excluded_appendix"]
        ),
        "nonempty_content_use_superseded_reference": int(
            nonempty_uses["superseded_reference"]
        ),
        "nonempty_content_use_duplicate_of_retained": int(
            nonempty_uses["duplicate_of_retained"]
        ),
        "nonempty_content_use_duplicate_of_superseded": int(
            nonempty_uses["duplicate_of_superseded"]
        ),
        "blank_content_use_structural_blank": int(
            blank_uses["structural_blank"]
        ),
        "blank_content_use_blank_mapped_target": int(
            blank_uses["blank_mapped_target"]
        ),
        "blank_content_use_duplicate_boundary": int(
            blank_uses["duplicate_boundary"]
        ),
        "target_total": len(targets),
        "target_main_count": int(target_kinds["main"]),
        "target_note_count": int(target_kinds["note"]),
        "target_variant_count": int(target_kinds["variant"]),
        "target_variant_note_count": int(target_kinds["variant_note"]),
        "target_source_heading_count": int(target_kinds["source_heading"]),
        "target_editorial_frontmatter_count": int(
            target_kinds["editorial_frontmatter"]
        ),
        "target_excluded_appendix_count": int(
            target_kinds["excluded_appendix"]
        ),
        "target_mapped_content_count": mapped_content_count,
        "target_mapped_retained_count": int(coverage_counts["mapped_retained"]),
        "target_mapped_excluded_appendix_count": int(
            coverage_counts["mapped_excluded_appendix"]
        ),
        "target_superseded_reference_only_count": int(
            coverage_counts["superseded_reference_only"]
        ),
        "target_raw_only_count": int(coverage_counts["raw_only"]),
        "target_owned_work_count": len(owned_works),
        "target_unowned_count": sum(
            1 for target in targets if target["work_uid"] is None
        ),
        "raw_only_main_count": int(raw_only["by_kind"]["main"]),
        "raw_only_note_count": int(raw_only["by_kind"]["note"]),
        "raw_only_variant_count": int(raw_only["by_kind"]["variant"]),
        "raw_only_source_heading_count": int(
            raw_only["by_kind"]["source_heading"]
        ),
        "raw_only_editorial_frontmatter_count": int(
            raw_only["by_kind"]["editorial_frontmatter"]
        ),
        "raw_only_new_canonical_work_content_gap": int(
            raw_only["by_reason"]["new_canonical_work_content_gap"]
        ),
        "raw_only_legacy_main_variant_note_gap": int(
            raw_only["by_reason"]["legacy_main_variant_note_gap"]
        ),
        "raw_only_supplemental_metadata_gap": int(
            raw_only["by_reason"]["supplemental_metadata_gap"]
        ),
        "raw_only_editorial_frontmatter_gap": int(
            raw_only["by_reason"]["editorial_frontmatter_gap"]
        ),
        "duplicate_linked_pp_count": int(
            duplicate_coverage["linked_pad_parishisht"]["count"]
        ),
        "duplicate_linked_sp_count": int(
            duplicate_coverage["linked_sakhi_parishisht"]["count"]
        ),
        "duplicate_excluded_suho_line_count": int(
            duplicate_coverage["excluded_suho_ramaini_source"][
                "verse_line_count"
            ]
        ),
    }


def _build_ambiguities(
    work_records: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    ambiguities: list[dict[str, Any]] = []
    for record in work_records:
        for line in record["lines"]:
            if int(line.get("candidate_count", 1)) > 1:
                ambiguities.append(
                    {
                        "legacy_uid": record["legacy_uid"],
                        "genre": record["genre"],
                        "line_index": line["index"],
                        "candidate_count": line["candidate_count"],
                        "method": line["match_method"],
                        "targets": list(line["targets"]),
                    }
                )
    return ambiguities


def build_migration_map(
    legacy: Mapping[str, Mapping[str, Any]] | None = None,
    reconciliation: Mapping[str, Any] | None = None,
    raws: Mapping[str, Mapping[str, Any]] | None = None,
    snapshot: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build the complete deterministic legacy-content migration map."""
    if legacy is None or reconciliation is None or raws is None or snapshot is None:
        if any(item is not None for item in (legacy, reconciliation, raws, snapshot)):
            raise MigrationError(
                "Provide either all loaded inputs or none of them"
            )
        legacy, reconciliation, raws, snapshot = load_and_verify_inputs()

    if len(legacy) != EXPECTED_LEGACY_WORK_COUNT:
        raise MigrationError(
            f"Legacy work count {len(legacy)} != {EXPECTED_LEGACY_WORK_COUNT}"
        )

    targets = build_targets(raws)
    work_records = build_work_records(legacy, raws, targets)
    _compute_target_coverage(targets, work_records)
    duplicate_coverage = _build_duplicate_coverage(
        legacy, reconciliation, raws, targets
    )
    public_targets = [public_target(target) for target in targets]

    by_genre = _aggregate_works(work_records)
    line_accounting = _build_line_metadata_accounting(work_records)
    work_metadata = _build_work_metadata_accounting(work_records)
    changed_report = _build_changed_report(work_records, legacy, targets)
    raw_only_report = _compute_raw_only_reports(targets)

    coverage_counter = Counter(target["coverage"] for target in targets)
    kind_counter = Counter(target["kind"] for target in targets)
    kind_coverage: dict[str, Counter[str]] = {
        kind: Counter() for kind in CONTENT_TARGET_KINDS
    }
    for target in targets:
        kind_coverage[target["kind"]][target["coverage"]] += 1
    coverage_class = {
        "mapped_content": int(
            coverage_counter["mapped_retained"]
            + coverage_counter["mapped_excluded_appendix"]
        ),
        "superseded_reference_only": int(
            coverage_counter["superseded_reference_only"]
        ),
        "raw_only": int(coverage_counter["raw_only"]),
    }
    target_universe = {
        "target_count": len(targets),
        "by_kind": _full_counts(kind_counter, CONTENT_TARGET_KINDS),
        "by_coverage": _full_counts(coverage_counter, TARGET_COVERAGES),
        "by_coverage_class": coverage_class,
        "by_kind_coverage": {
            kind: _full_counts(kind_coverage[kind], TARGET_COVERAGES)
            for kind in CONTENT_TARGET_KINDS
        },
        "owned_work_count": len(
            {target["work_uid"] for target in targets if target["work_uid"]}
        ),
        "unowned_target_count": sum(
            1 for target in targets if target["work_uid"] is None
        ),
    }

    legacy_unmapped_lines = [
        {"legacy_uid": record["legacy_uid"], "line_index": line["index"]}
        for record in work_records
        for line in record["lines"]
        if line["disposition"] not in VALID_LINE_DISPOSITIONS
        or (
            line["disposition"] != "structural_marker"
            and not line.get("targets")
        )
    ]
    legacy_unmapped_works = [
        record["legacy_uid"]
        for record in work_records
        if record["work_mapping_status"] not in WORK_MAPPING_STATUSES
    ]
    mapped_report = {
        "legacy_work_total": len(work_records),
        "legacy_works_mapped_retained": int(
            by_genre_total(by_genre, "work_mapping_statuses", "mapped_retained")
        ),
        "legacy_works_superseded_reference_only": int(
            by_genre_total(
                by_genre, "work_mapping_statuses", "superseded_reference_only"
            )
        ),
        "legacy_works_alias_duplicate": int(
            by_genre_total(by_genre, "work_mapping_statuses", "alias_duplicate")
        ),
        "legacy_line_total": len(
            [line for record in work_records for line in record["lines"]]
        ),
        "line_dispositions": {
            key: int(line_accounting["line_dispositions"][key])
            for key in VALID_LINE_DISPOSITIONS
        },
        "target_counts_by_coverage": {
            key: int(coverage_counter[key]) for key in TARGET_COVERAGES
        },
        "target_mapped_content_count": int(
            coverage_class["mapped_content"]
        ),
        "by_genre": by_genre,
        "work_metadata": work_metadata,
        "line_content_accounting": line_accounting,
    }
    unmapped_report = {
        "legacy_unmapped": {
            "work_count": len(legacy_unmapped_works),
            "works": sorted(legacy_unmapped_works),
            "line_count": len(legacy_unmapped_lines),
            "lines": legacy_unmapped_lines,
            "nonempty_content_row_count": 0,
        },
        "raw_only_targets": raw_only_report,
    }
    changed_report["work_changes"] = {
        "legacy_work_total": len(work_records),
        "reader_work_total_canonical": 563,
        "legacy_work_disposition": "562 legacy works = 561 preserved UIDs + 1 removed duplicate alias",
        "preserved_legacy_work_count": 561,
        "superseded_cumulative_ramaini_work_count": 7,
        "alias_duplicate_work_count": 1,
        "new_canonical_work_uids": list(S.TARGET_NEW_CANONICAL_WORK_UIDS),
        "removed_work_alias": {
            S.LEGACY_REMOVED_SUHO_RAMAINI_UID: S.LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID
        },
        "canonical_work_arithmetic": "562 legacy - 1 removed alias + 2 new canonical works = 563",
        "raw_only_target_count": int(raw_only_report["count"]),
        "raw_only_targets_are_canonical_gaps_not_legacy_loss": True,
    }
    invariants = _build_invariants(
        work_records=work_records,
        targets=targets,
        raw_only_report=raw_only_report,
        duplicate_coverage=duplicate_coverage,
        line_accounting=line_accounting,
    )
    document = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "method": {
            "matching": (
                "Per-work deterministic line matching: positional for SGGS "
                "shabads; greedy over target signatures for saloks, dohas, "
                "pads, and sakhis; cumulative boundary reconstruction for "
                "Ramainis."
            ),
            "normalization": (
                "NFC + collapsed whitespace + zero-width joiner removal; "
                "recursive outer bracket/leading टिप्पणी:/नोट: strip for "
                "normalized/skeleton forms; fuzzy only for shabad positional "
                "matching at consonant-skeleton similarity >= 0.85."
            ),
            "fuzzy_threshold": FUZZY_THRESHOLD,
            "match_methods": list(VALID_MATCH_METHODS),
            "target_order": (
                "Deterministic order by raw source order, target kind, "
                "composition id, indices, and target id."
            ),
            "non_destructive": (
                "Reads committed legacy baseline and immutable raw collections; "
                "does not modify published data, JS, manifests, or Markdown."
            ),
        },
        "source_snapshot": snapshot,
        "target_universe": target_universe,
        "legacy_accounting": {
            "work_total": len(work_records),
            "line_total": sum(len(record["lines"]) for record in work_records),
            "nonempty_line_total": int(
                line_accounting["nonempty_row_total"]
            ),
            "blank_line_total": int(line_accounting["blank_row_total"]),
            "genre_order": list(GENRE_ORDER),
            "by_genre": by_genre,
            "work_metadata": work_metadata,
            "line_content_accounting": line_accounting,
        },
        "works": work_records,
        "targets": public_targets,
        "ambiguities": _build_ambiguities(work_records),
        "duplicate_coverage": duplicate_coverage,
        "reports": {
            "mapped": mapped_report,
            "unmapped": unmapped_report,
            "changed": changed_report,
        },
        "invariants": invariants,
    }
    validate_migration_map(document)
    return document


def by_genre_total(
    by_genre: Mapping[str, Mapping[str, Any]],
    field: str,
    key: str,
) -> int:
    return sum(
        int(genre_data.get(field, {}).get(key, 0))
        for genre_data in by_genre.values()
    )


def validate_migration_map(document: Mapping[str, Any]) -> None:
    """Validate the migration map's counts, coverage, and no-loss accounting."""

    def require(condition: bool, message: str) -> None:
        if not condition:
            raise MigrationError(message)

    require(document.get("schema_version") == SCHEMA_VERSION, "schema version mismatch")
    require(document.get("generator") == GENERATOR, "generator mismatch")
    method = document.get("method")
    require(isinstance(method, dict), "missing method")
    require(
        method.get("fuzzy_threshold") == FUZZY_THRESHOLD,
        "method fuzzy threshold",
    )
    require(method.get("match_methods") == list(VALID_MATCH_METHODS), "method match methods")
    snapshot = document.get("source_snapshot")
    require(isinstance(snapshot, dict), "missing source_snapshot")
    require(
        snapshot.get("legacy", {}).get("sha256") == LEGACY_BASELINE_SHA256,
        "legacy baseline snapshot hash",
    )
    require(
        snapshot.get("reconciliation", {}).get("sha256")
        == RECONCILIATION_BASELINE_SHA256,
        "reconciliation snapshot hash",
    )
    raw_snapshot_files = snapshot.get("raw_files")
    require(
        isinstance(raw_snapshot_files, list)
        and [entry.get("collection") for entry in raw_snapshot_files]
        == [collection for collection, _filename in R.RAW_COLLECTION_FILES],
        "raw snapshot collections",
    )
    require("target_universe" in document, "missing target_universe")
    require("legacy_accounting" in document, "missing legacy_accounting")
    require("duplicate_coverage" in document, "missing duplicate_coverage")
    require("reports" in document, "missing reports")
    require("works" in document and isinstance(document["works"], list), "missing works")
    require("targets" in document and isinstance(document["targets"], list), "missing targets")

    legacy_accounting = document["legacy_accounting"]
    by_genre = legacy_accounting["by_genre"]
    require(
        legacy_accounting["work_total"] == EXPECTED_LEGACY_WORK_COUNT == 562,
        "legacy work total",
    )
    require(
        legacy_accounting["line_total"] == EXPECTED_LEGACY_LINE_COUNT == 10824,
        "legacy line total",
    )
    require(
        legacy_accounting["nonempty_line_total"]
        == EXPECTED_LEGACY_NONEMPTY_LINE_COUNT
        == 9810,
        "legacy nonempty line total",
    )
    require(
        legacy_accounting["blank_line_total"]
        == EXPECTED_LEGACY_BLANK_LINE_COUNT
        == 1014,
        "legacy blank line total",
    )
    for genre in GENRE_ORDER:
        genre_data = by_genre[genre]
        require(
            genre_data["line_count"] == EXPECTED_LEGACY_GENRE_LINE_COUNTS[genre],
            f"legacy genre line count {genre}",
        )
        require(
            genre_data["nonempty_line_count"]
            == EXPECTED_LEGACY_GENRE_NONEMPTY_COUNTS[genre],
            f"legacy genre nonempty count {genre}",
        )
        require(
            genre_data["blank_line_count"]
            == EXPECTED_LEGACY_GENRE_LINE_COUNTS[genre]
            - EXPECTED_LEGACY_GENRE_NONEMPTY_COUNTS[genre],
            f"legacy genre blank count {genre}",
        )
        require(
            sum(genre_data["line_dispositions"].values())
            == genre_data["line_count"],
            f"genre disposition sum {genre}",
        )
        require(
            sum(genre_data["line_content_uses"].values())
            == genre_data["line_count"],
            f"genre content-use sum {genre}",
        )
        require(
            sum(genre_data["line_match_methods"].values())
            <= genre_data["line_count"],
            f"genre method sum {genre}",
        )
        require(
            sum(genre_data["work_mapping_statuses"].values())
            == genre_data["work_count"],
            f"genre mapping status sum {genre}",
        )

    works = document["works"]
    require(len(works) == EXPECTED_LEGACY_WORK_COUNT, "works list count")
    require(len({record["legacy_uid"] for record in works}) == 562, "duplicate legacy UID")
    require(
        {record["genre"] for record in works} == set(GENRE_ORDER),
        "work genres",
    )
    require(
        sum(record["legacy_line_count"] for record in works) == 10824,
        "work line counts",
    )
    require(
        sum(record["nonempty_line_count"] for record in works) == 9810,
        "work nonempty counts",
    )
    require(
        sum(record["blank_line_count"] for record in works) == 1014,
        "work blank counts",
    )

    # Recompute per-genre aggregates and per-work summaries from the line
    # records; this rejects tampered summaries even when totals still add up.
    expected_by_genre: dict[str, Any] = {}
    for genre in GENRE_ORDER:
        genre_records = [record for record in works if record["genre"] == genre]
        genre_lines = [line for record in genre_records for line in record["lines"]]
        genre_dispositions = Counter(line["disposition"] for line in genre_lines)
        genre_uses = Counter(line["content_use"] for line in genre_lines)
        genre_methods = Counter(
            line["match_method"]
            for line in genre_lines
            if line.get("match_method") is not None
        )
        genre_mapping = Counter(
            record["work_mapping_status"] for record in genre_records
        )
        genre_metadata = Counter(
            record["work_metadata_status"] for record in genre_records
        )
        nonempty_count = sum(
            1 for line in genre_lines if line["content"] == "present"
        )
        expected_by_genre[genre] = {
            "work_count": len(genre_records),
            "line_count": len(genre_lines),
            "nonempty_line_count": nonempty_count,
            "blank_line_count": len(genre_lines) - nonempty_count,
            "line_dispositions": _full_counts(
                genre_dispositions, VALID_LINE_DISPOSITIONS
            ),
            "line_content_uses": _full_counts(genre_uses, VALID_CONTENT_USE),
            "line_match_methods": _full_counts(
                genre_methods, VALID_MATCH_METHODS
            ),
            "work_mapping_statuses": _full_counts(
                genre_mapping, WORK_MAPPING_STATUSES
            ),
            "work_metadata_statuses": _full_counts(
                genre_metadata, WORK_METADATA_STATUSES
            ),
        }
    require(by_genre == expected_by_genre, "by_genre summary recomputation")
    require(
        document["reports"]["mapped"]["by_genre"] == by_genre,
        "mapped report by_genre parity",
    )

    for record in works:
        uid = record["legacy_uid"]
        lines = record["lines"]
        require(
            record["nonempty_line_count"]
            == sum(1 for line in lines if line["content"] == "present"),
            f"{uid}: nonempty line count",
        )
        require(
            record["blank_line_count"]
            == sum(1 for line in lines if line["content"] == "blank"),
            f"{uid}: blank line count",
        )
        require(
            record["nonempty_line_count"] + record["blank_line_count"]
            == record["legacy_line_count"],
            f"{uid}: nonempty+blank line count",
        )
        require(
            record["line_dispositions"]
            == _compact_counts(
                Counter(line["disposition"] for line in lines),
                VALID_LINE_DISPOSITIONS,
            ),
            f"{uid}: line dispositions",
        )
        require(
            record["line_content_uses"]
            == _compact_counts(
                Counter(line["content_use"] for line in lines),
                VALID_CONTENT_USE,
            ),
            f"{uid}: line content uses",
        )
        require(
            record["line_match_methods"]
            == _compact_counts(
                Counter(
                    line["match_method"]
                    for line in lines
                    if line.get("match_method") is not None
                ),
                VALID_MATCH_METHODS,
            ),
            f"{uid}: line match methods",
        )
        work_fields = record["work_fields"]
        require(
            work_fields["present"] == list(EXPECTED_LEGACY_WORK_FIELDS)
            and work_fields["nonempty"] == list(EXPECTED_LEGACY_WORK_FIELDS)
            and work_fields["empty"] == [],
            f"{uid}: work field presence",
        )
        if record["work_metadata_status"] == "retained_to_canonical_work":
            require(
                work_fields["migrated_nonempty"]
                == list(EXPECTED_LEGACY_WORK_FIELDS)
                and work_fields["not_migrated_nonempty"] == [],
                f"{uid}: retained work field migration",
            )
        else:
            require(
                work_fields["migrated_nonempty"] == []
                and work_fields["not_migrated_nonempty"]
                == list(EXPECTED_LEGACY_WORK_FIELDS),
                f"{uid}: unmigrated work field accounting",
            )

    work_metadata = legacy_accounting["work_metadata"]
    require(work_metadata["work_count"] == 562, "work metadata count")
    require(
        work_metadata["field_value_count"]
        == EXPECTED_WORK_FIELD_VALUE_COUNT,
        "work metadata total field values",
    )
    require(
        work_metadata["nonempty_field_value_count"]
        == EXPECTED_NONEMPTY_WORK_FIELD_VALUE_COUNT,
        "work metadata nonempty field values",
    )
    require(
        work_metadata["migrated_field_value_count"]
        == EXPECTED_MIGRATED_WORK_FIELD_VALUE_COUNT,
        "work metadata migrated field values",
    )
    require(
        work_metadata["not_migrated_field_value_count"]
        == EXPECTED_NOT_MIGRATED_WORK_FIELD_VALUE_COUNT,
        "work metadata not-migrated field values",
    )
    require(work_metadata["all_fields_present"], "metadata fields present")
    require(work_metadata["all_fields_nonempty"], "metadata fields nonempty")
    require(
        work_metadata["work_mapping_statuses"]
        == EXPECTED_WORK_MIGRATION_STATUS_COUNTS,
        "work metadata mapping statuses",
    )
    require(
        work_metadata["work_metadata_statuses"]
        == EXPECTED_WORK_METADATA_STATUS_COUNTS,
        "work metadata statuses",
    )
    for field in EXPECTED_LEGACY_WORK_FIELDS:
        field_data = work_metadata["by_field"][field]
        require(field_data["present"] == 562, f"field present {field}")
        require(field_data["nonempty"] == 562, f"field nonempty {field}")
        require(field_data["migrated_nonempty"] == 554, f"field migrated {field}")
        require(field_data["not_migrated_nonempty"] == 8, f"field not migrated {field}")
    require(
        work_metadata["not_migrated_work_uids"]
        == sorted(
            record["legacy_uid"]
            for record in works
            if record["work_metadata_status"]
            != "retained_to_canonical_work"
        ),
        "not-migrated work UID list",
    )
    require(
        document["reports"]["mapped"]["work_metadata"] == work_metadata,
        "mapped report work metadata parity",
    )

    line_accounting = legacy_accounting["line_content_accounting"]
    require(
        line_accounting["line_total"] == 10824
        and line_accounting["nonempty_row_total"] == 9810
        and line_accounting["blank_row_total"] == 1014,
        "line content accounting totals",
    )
    require(
        line_accounting["nonempty_field_value_total"] == 34556,
        "line nonempty field value total",
    )
    require(line_accounting["all_content_fields_row_aligned"], "content row alignment")
    require(
        sum(line_accounting["line_dispositions"].values()) == 10824,
        "line disposition sum",
    )
    require(
        sum(line_accounting["line_content_uses"].values()) == 10824,
        "line content-use sum",
    )
    require(
        line_accounting["nonempty_row_content_uses"]
        == EXPECTED_NONEMPTY_CONTENT_USE_COUNTS,
        "nonempty content-use accounting",
    )
    require(
        line_accounting["blank_row_content_uses"]
        == EXPECTED_BLANK_CONTENT_USE_COUNTS,
        "blank content-use accounting",
    )
    require(
        document["reports"]["mapped"]["line_content_accounting"]
        == line_accounting,
        "mapped report line content parity",
    )
    by_field = line_accounting["by_field"]
    for field in (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ):
        field_genres = [
            genre
            for genre in GENRE_ORDER
            if field in EXPECTED_LINE_CONTENT_FIELDS[genre]
        ]
        field_data = by_field[field]
        require(field_data["genres"] == field_genres, f"field genres {field}")
        require(
            field_data["row_count"]
            == sum(by_genre[genre]["line_count"] for genre in field_genres)
            and field_data["nonempty_row_count"]
            == sum(
                by_genre[genre]["nonempty_line_count"]
                for genre in field_genres
            )
            and field_data["blank_row_count"]
            == sum(by_genre[genre]["blank_line_count"] for genre in field_genres),
            f"field content counts {field}",
        )

    targets = document["targets"]
    require(len(targets) == EXPECTED_TARGET_COUNT == 8333, "target count")
    target_ids = [target["target_id"] for target in targets]
    require(len(set(target_ids)) == len(target_ids) == 8333, "unique target ids")
    kinds = Counter(target["kind"] for target in targets)
    require(
        dict(kinds) == EXPECTED_TARGET_KIND_COUNTS,
        "target kind counts",
    )
    coverage = Counter(target["coverage"] for target in targets)
    require(
        _full_counts(coverage, TARGET_COVERAGES)
        == {
            "mapped_retained": 7182,
            "mapped_excluded_appendix": 36,
            "superseded_reference_only": 541,
            "raw_only": 574,
        },
        "target coverage counts",
    )
    require(
        len({target["work_uid"] for target in targets}) == 564,
        "target owned work count",
    )
    require(
        sum(1 for target in targets if target["work_uid"] is None) == 11,
        "target unowned count",
    )
    require(
        document["target_universe"]["by_coverage_class"]
        == EXPECTED_COVERAGE_CLASS_COUNTS,
        "coverage class counts",
    )
    kind_coverage: dict[str, Counter[str]] = {
        kind: Counter() for kind in CONTENT_TARGET_KINDS
    }
    for target in targets:
        require(
            target["kind"] in CONTENT_TARGET_KINDS,
            f"invalid target kind {target['kind']}",
        )
        require(
            target["coverage"] in TARGET_COVERAGES,
            f"invalid target coverage {target['coverage']}",
        )
        require(
            target["target_id"].split(":", 1)[0] == target["kind"],
            f"target id/kind mismatch {target['target_id']}",
        )
        kind_coverage[target["kind"]][target["coverage"]] += 1
    expected_universe = {
        "target_count": len(targets),
        "by_kind": _full_counts(kinds, CONTENT_TARGET_KINDS),
        "by_coverage": _full_counts(coverage, TARGET_COVERAGES),
        "by_coverage_class": {
            "mapped_content": int(
                coverage["mapped_retained"]
                + coverage["mapped_excluded_appendix"]
            ),
            "superseded_reference_only": int(
                coverage["superseded_reference_only"]
            ),
            "raw_only": int(coverage["raw_only"]),
        },
        "by_kind_coverage": {
            kind: _full_counts(kind_coverage[kind], TARGET_COVERAGES)
            for kind in CONTENT_TARGET_KINDS
        },
        "owned_work_count": len(
            {target["work_uid"] for target in targets if target["work_uid"]}
        ),
        "unowned_target_count": sum(
            1 for target in targets if target["work_uid"] is None
        ),
    }
    require(
        document["target_universe"] == expected_universe,
        "target universe recomputation",
    )

    target_by_id = {target["target_id"]: target for target in targets}
    line_dispositions = Counter(
        line["disposition"] for record in works for line in record["lines"]
    )
    require(
        _full_counts(line_dispositions, VALID_LINE_DISPOSITIONS)
        == EXPECTED_LINE_DISPOSITION_COUNTS,
        "line disposition expected counts",
    )
    mapping_counts = Counter(
        record["work_mapping_status"] for record in works
    )
    require(
        _full_counts(mapping_counts, WORK_MAPPING_STATUSES)
        == EXPECTED_WORK_MIGRATION_STATUS_COUNTS,
        "work mapping expected counts",
    )
    metadata_counts = Counter(
        record["work_metadata_status"] for record in works
    )
    require(
        _full_counts(metadata_counts, WORK_METADATA_STATUSES)
        == EXPECTED_WORK_METADATA_STATUS_COUNTS,
        "work metadata expected counts",
    )
    expected_mapped_report = {
        "legacy_work_total": 562,
        "legacy_works_mapped_retained": 554,
        "legacy_works_superseded_reference_only": 7,
        "legacy_works_alias_duplicate": 1,
        "legacy_line_total": 10824,
        "line_dispositions": _full_counts(
            line_dispositions, VALID_LINE_DISPOSITIONS
        ),
        "target_counts_by_coverage": _full_counts(coverage, TARGET_COVERAGES),
        "target_mapped_content_count": 7218,
        "by_genre": by_genre,
        "work_metadata": work_metadata,
        "line_content_accounting": line_accounting,
    }
    require(
        document["reports"]["mapped"] == expected_mapped_report,
        "mapped report recomputation",
    )

    non_exact_count = 0
    for record in works:
        uid = record["legacy_uid"]
        lines = record["lines"]
        require(
            len(lines) == record["legacy_line_count"],
            f"{uid}: line record count",
        )
        require(
            [line["index"] for line in lines] == list(range(len(lines))),
            f"{uid}: line indices",
        )
        if record["work_mapping_status"] == "mapped_retained":
            require(
                record["work_metadata_status"] == "retained_to_canonical_work",
                f"{uid}: metadata status for retained work",
            )
        elif record["work_mapping_status"] == "superseded_reference_only":
            require(
                record["work_metadata_status"]
                == "superseded_pending_fresh_authoring",
                f"{uid}: metadata status for superseded work",
            )
        elif record["work_mapping_status"] == "alias_duplicate":
            require(
                record["work_metadata_status"] == "alias_duplicate_not_migrated",
                f"{uid}: metadata status for alias",
            )
        for line in lines:
            require(
                line["disposition"] in VALID_LINE_DISPOSITIONS,
                f"{uid}: invalid line disposition",
            )
            require(
                line["content_use"] in VALID_CONTENT_USE,
                f"{uid}: invalid content use",
            )
            require(
                line["content"] in ("present", "blank"),
                f"{uid}: invalid content state",
            )
            if line["disposition"] == "structural_marker":
                require(not line.get("targets"), f"{uid}: structural marker target")
                require(
                    line["content_use"] == "structural_blank",
                    f"{uid}: structural marker content use",
                )
                require(line["content"] == "blank", f"{uid}: structural marker content")
            else:
                require(
                    bool(line.get("targets")),
                    f"{uid}: non-structural line missing targets",
                )
            if line["content"] == "present":
                require(
                    line["content_use"]
                    not in (
                        "structural_blank",
                        "blank_mapped_target",
                        "duplicate_boundary",
                    ),
                    f"{uid}: present line blank content use",
                )
            else:
                require(
                    line["content_use"]
                    in (
                        "structural_blank",
                        "blank_mapped_target",
                        "duplicate_boundary",
                    ),
                    f"{uid}: blank line non-blank content use",
                )
            for target_id in line.get("targets", []):
                require(target_id in target_by_id, f"{uid}: unknown target {target_id}")
            require(
                line.get("target_kinds", [])
                == [
                    target_id.split(":", 1)[0]
                    for target_id in line.get("targets", [])
                ],
                f"{uid}: target kinds mismatch",
            )
            if line["disposition"] == "duplicate_covered":
                require(
                    line["content"] == "present"
                    and line["content_use"] in (
                        "duplicate_of_retained",
                        "duplicate_of_superseded",
                    ),
                    f"{uid}: duplicate covered content accounting",
                )
            if line["disposition"] == "duplicate_boundary":
                require(
                    line["content"] == "blank"
                    and line["content_use"] == "duplicate_boundary",
                    f"{uid}: duplicate boundary content accounting",
                )
            if line["disposition"] == "superseded_reference":
                require(
                    line["content"] == "present"
                    and line["content_use"] == "superseded_reference",
                    f"{uid}: superseded reference content accounting",
                )
            if line["disposition"] == "mapped_excluded_appendix":
                require(
                    line["content"] == "present"
                    and line["content_use"] == "excluded_appendix",
                    f"{uid}: excluded appendix content accounting",
                )
            if "match_method" in line:
                require(
                    line["match_method"] in VALID_MATCH_METHODS,
                    f"{uid}: invalid match method",
                )
                if line["match_method"] != "exact":
                    non_exact_count += 1

    changed = document["reports"]["changed"]
    require(
        changed["non_exact_line_count"] == non_exact_count,
        "changed non-exact count",
    )
    require(
        len(changed["non_exact_lines"]) == non_exact_count,
        "changed non-exact list length",
    )
    match_totals: Counter[str] = Counter()
    match_by_genre: dict[str, Counter[str]] = {
        genre: Counter() for genre in GENRE_ORDER
    }
    expected_non_exact_keys: list[tuple[Any, ...]] = []
    for record in works:
        uid = record["legacy_uid"]
        genre = record["genre"]
        for line in record["lines"]:
            method = line.get("match_method")
            if method is None:
                continue
            match_totals[method] += 1
            match_by_genre[genre][method] += 1
            if method != "exact":
                expected_non_exact_keys.append(
                    (
                        uid,
                        line["index"],
                        method,
                        tuple(line["targets"]),
                    )
                )
    require(
        changed["match_method_totals"]
        == _full_counts(match_totals, VALID_MATCH_METHODS),
        "changed match method totals",
    )
    require(
        changed["match_methods_by_genre"]
        == {
            genre: _full_counts(counts, VALID_MATCH_METHODS)
            for genre, counts in match_by_genre.items()
        },
        "changed match methods by genre",
    )
    actual_non_exact_keys = [
        (
            item["legacy_uid"],
            item["line_index"],
            item["method"],
            tuple(item["targets"]),
        )
        for item in changed["non_exact_lines"]
    ]
    require(
        actual_non_exact_keys == expected_non_exact_keys,
        "changed non-exact entry order",
    )
    for item in changed["non_exact_lines"]:
        require(
            isinstance(item.get("legacy_text"), str)
            and isinstance(item.get("target_texts"), list)
            and len(item["target_texts"]) == len(item["targets"]),
            "changed non-exact text fields",
        )
    require(
        len(document.get("ambiguities", [])) == 8,
        "ambiguities length",
    )
    for item in document["ambiguities"]:
        require(
            item["candidate_count"] > 1
            and item["targets"]
            and item["method"] in VALID_MATCH_METHODS,
            "invalid ambiguity record",
        )

    raw_only_report = document["reports"]["unmapped"]["raw_only_targets"]
    require(
        raw_only_report["count"] == 574,
        "raw-only report count",
    )
    require(
        raw_only_report["by_kind"] == EXPECTED_RAW_ONLY_BY_KIND,
        "raw-only by kind",
    )
    require(
        raw_only_report["by_reason"] == EXPECTED_RAW_ONLY_BY_REASON,
        "raw-only by reason",
    )
    for work_uid, expected_count in EXPECTED_RAW_ONLY_WORK_COUNTS.items():
        require(
            raw_only_report["by_work"].get(work_uid) == expected_count,
            f"raw-only work count {work_uid}",
        )
    require(
        sum(
            count
            for work_uid, count in raw_only_report["by_work"].items()
            if work_uid.startswith("kabir_sakhi_")
        )
        == 204,
        "raw-only sakhi total",
    )
    expected_raw_only_items = [
        _raw_only_entry(target)
        for target in targets
        if target["coverage"] == "raw_only"
    ]
    require(
        raw_only_report["items"] == expected_raw_only_items,
        "raw-only item recomputation",
    )
    require(
        raw_only_report["by_kind"]
        == _full_counts(
            Counter(item["kind"] for item in expected_raw_only_items),
            CONTENT_TARGET_KINDS,
        ),
        "raw-only by-kind recomputation",
    )
    require(
        raw_only_report["by_reason"]
        == _full_counts(
            Counter(item["reason"] for item in expected_raw_only_items),
            RAW_ONLY_REASONS,
        ),
        "raw-only by-reason recomputation",
    )
    expected_raw_only_by_work = Counter(
        item["work_uid"] if item["work_uid"] is not None else "<unowned>"
        for item in expected_raw_only_items
    )
    require(
        raw_only_report["by_work"]
        == {
            key: int(expected_raw_only_by_work[key])
            for key in sorted(expected_raw_only_by_work)
        },
        "raw-only by-work recomputation",
    )
    require(
        raw_only_report["count"] == len(raw_only_report["items"]) == 574,
        "raw-only item count",
    )
    legacy_unmapped = document["reports"]["unmapped"]["legacy_unmapped"]
    require(
        legacy_unmapped["work_count"] == 0
        and legacy_unmapped["works"] == []
        and legacy_unmapped["line_count"] == 0
        and legacy_unmapped["lines"] == []
        and legacy_unmapped["nonempty_content_row_count"] == 0,
        "legacy unmapped must be zero",
    )

    duplicate = document["duplicate_coverage"]
    require(
        duplicate["linked_pad_parishisht"]["count"] == 172
        and len(duplicate["linked_pad_parishisht"]["composition_ids"]) == 172
        and duplicate["linked_pad_parishisht"]["matched_to_sggs_shabads"] == 145
        and duplicate["linked_pad_parishisht"]["pp_only_linked_to_gv_or_ramaini"]
        == 27,
        "duplicate linked PP coverage",
    )
    require(
        duplicate["linked_sakhi_parishisht"]["count"] == 192
        and len(duplicate["linked_sakhi_parishisht"]["composition_ids"]) == 192
        and duplicate["linked_sakhi_parishisht"]["canonical_salok_targets"]
        == 190
        and duplicate["linked_sakhi_parishisht"]["supplemental_salok_targets"]
        == 2,
        "duplicate linked SP coverage",
    )
    suho_duplicate = duplicate["excluded_suho_ramaini_source"]
    require(
        suho_duplicate["composition_id"] == "gv_pad_suho_1"
        and suho_duplicate["verse_line_count"] == 23
        and suho_duplicate["note_count"] == 1
        and len(suho_duplicate["covered_by_targets"]) == 24
        and all(
            target_id in target_by_id
            for target_id in suho_duplicate["covered_by_targets"]
        ),
        "duplicate excluded Suho coverage",
    )
    alias_coverage = duplicate["legacy_ramaini_1_alias"]
    require(
        alias_coverage["removed_work_uid"] == S.LEGACY_REMOVED_SUHO_RAMAINI_UID
        and alias_coverage["alias_target_work_uid"]
        == S.LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID
        and alias_coverage["legacy_line_count"] == 558
        and alias_coverage["duplicate_suho_pad_lines"] == 23
        and alias_coverage["duplicate_ramaini_2_lines"] == 534
        and alias_coverage["blank_boundary_lines"] == 1,
        "duplicate legacy ramaini alias coverage",
    )

    invariants = document["invariants"]
    expected_invariants = {
        "legacy_work_total": 562,
        "ambiguous_legacy_line_count": 8,
        "ambiguous_legacy_work_count": 4,
        "legacy_line_total": 10824,
        "legacy_nonempty_content_row_total": 9810,
        "legacy_blank_line_total": 1014,
        "legacy_nonempty_content_field_value_total": 34556,
        "legacy_unmapped_work_total": 0,
        "legacy_unmapped_line_total": 0,
        "legacy_unmapped_nonempty_content_row_total": 0,
        "work_mapping_mapped_retained": 554,
        "work_mapping_superseded_reference_only": 7,
        "work_mapping_alias_duplicate": 1,
        "work_metadata_retained_to_canonical_work": 554,
        "work_metadata_superseded_pending_fresh_authoring": 7,
        "work_metadata_alias_duplicate_not_migrated": 1,
        "line_disposition_mapped_retained": 7182,
        "line_disposition_mapped_excluded_appendix": 36,
        "line_disposition_superseded_reference": 2046,
        "line_disposition_duplicate_covered": 557,
        "line_disposition_duplicate_boundary": 1,
        "line_disposition_structural_marker": 1002,
        "nonempty_content_use_retained_active": 7171,
        "nonempty_content_use_excluded_appendix": 36,
        "nonempty_content_use_superseded_reference": 2046,
        "nonempty_content_use_duplicate_of_retained": 23,
        "nonempty_content_use_duplicate_of_superseded": 534,
        "blank_content_use_structural_blank": 1002,
        "blank_content_use_blank_mapped_target": 11,
        "blank_content_use_duplicate_boundary": 1,
        "target_total": 8333,
        "target_main_count": 7752,
        "target_note_count": 217,
        "target_variant_count": 300,
        "target_variant_note_count": 4,
        "target_source_heading_count": 7,
        "target_editorial_frontmatter_count": 17,
        "target_excluded_appendix_count": 36,
        "target_mapped_content_count": 7218,
        "target_mapped_retained_count": 7182,
        "target_mapped_excluded_appendix_count": 36,
        "target_superseded_reference_only_count": 541,
        "target_raw_only_count": 574,
        "target_owned_work_count": 563,
        "target_unowned_count": 11,
        "raw_only_main_count": 357,
        "raw_only_note_count": 184,
        "raw_only_variant_count": 16,
        "raw_only_source_heading_count": 1,
        "raw_only_editorial_frontmatter_count": 16,
        "raw_only_new_canonical_work_content_gap": 354,
        "raw_only_legacy_main_variant_note_gap": 202,
        "raw_only_supplemental_metadata_gap": 2,
        "raw_only_editorial_frontmatter_gap": 16,
        "duplicate_linked_pp_count": 172,
        "duplicate_linked_sp_count": 192,
        "duplicate_excluded_suho_line_count": 23,
    }
    require(
        set(invariants) == set(expected_invariants),
        "invariant key set",
    )
    for key, expected in expected_invariants.items():
        require(invariants.get(key) == expected, f"invariant {key}")


def serialize_migration_map(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_migration_map(
    document: Mapping[str, Any] | None = None,
    output_path: Path = OUTPUT_PATH,
) -> Path:
    if document is None:
        document = build_migration_map()
    validate_migration_map(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_migration_map(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.migrate_curated [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_migration_map()
    serialized = serialize_migration_map(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Migration map: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Migration map: FAIL (committed migration_map.json is stale "
                "or differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        print(
            "Migration map: PASS --check "
            f"({document['invariants']['legacy_work_total']} legacy works; "
            f"{document['invariants']['target_total']} targets; "
            f"{document['invariants']['target_mapped_content_count']} mapped "
            f"content; {document['invariants']['target_raw_only_count']} "
            f"raw-only) -> {OUTPUT_PATH}"
        )
        return 0
    write_migration_map(document)
    invariants = document["invariants"]
    print(
        "Migration map: PASS "
        f"({invariants['legacy_work_total']} legacy works; "
        f"{invariants['legacy_line_total']} lines; "
        f"{invariants['legacy_nonempty_content_row_total']} non-empty content "
        f"rows; {invariants['target_total']} targets; "
        f"{invariants['target_mapped_content_count']} mapped content; "
        f"{invariants['target_superseded_reference_only_count']} superseded "
        f"reference; {invariants['target_raw_only_count']} raw-only) -> "
        f"{OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

