# -*- coding: utf-8 -*-
"""Deterministic curated Ramaini content builder for the Kabir canonical core.

Phase 3.7 produces the complete set of seven clean Ramainis in
``data/kabir/canonical/curated/ramainis.json`` from three pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (8 cumulative
  legacy Ramaini works / 2,604 legacy rows; never migrated as verse);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* the immutable raw ``data/kabir/canonical/raw/granthavali_ramainis.json``
  (7 clean non-cumulative Ramainis / 541 main lines, 1 editorial frontmatter
  entry, and the excluded Suho provenance record).

Batch A covers Granth Bavani (35 lines), Satpadi Ramaini (94 lines), and Badi
Ashtapadi Ramaini (127 lines); batch B covers Dupadi (107 lines), Ashtapadi
(67 lines), Barahpadi (77 lines), and Chaupadi (34 lines). Together they yield
7 works / 7 compositions / 541 fresh authored lines. Every line-aligned
Hindi/English gloss and translation is freshly authored in
``ramaini_content_batch_a`` and ``ramaini_content_batch_b``; legacy cumulative
content is not copied. The excluded Suho record is validated as provenance
only and never appears in curated works or compositions. No published data or
Markdown content is modified. Re-running the module must produce byte-identical
JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_ramainis
    python3 -m scripts.kabir.canonical.curate_ramainis --check
    python3 scripts/kabir/canonical/curate_ramainis.py --check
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
from scripts.kabir.canonical import ramaini_content_batch_a as CONTENT  # noqa: E402
from scripts.kabir.canonical import ramaini_content_batch_b as CONTENT_B  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402

LEGACY_PATH = M.LEGACY_PATH
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_RAMAINIS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_ramainis.json"
)
OUTPUT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "ramainis.json"
)

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_ramainis"
CURATED_GENRE = "ramaini"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_RAMAINIS_SHA256 = (
    "554e015adb47dd86d9aa9252b10f95ee26cc7cfa0fc032e6dd0a396dfcbe875f"
)

ALL_KEYS = tuple(S.GV_RAMAINI_KEYS)
AUTHORED_WORKS = {
    **CONTENT.AUTHORED_WORKS,
    **CONTENT_B.AUTHORED_WORKS,
}

EXPECTED_WORK_COUNT = 7
EXPECTED_COMPOSITION_COUNT = 7
EXPECTED_MAIN_LINE_COUNT = 541
EXPECTED_MIGRATED_WORK_COUNT = 0
EXPECTED_AUTHORED_WORK_COUNT = 7
EXPECTED_NOTE_COUNT = 0
EXPECTED_VARIANT_COUNT = 0
EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES = 1

EXPECTED_LEGACY_RAMAINI_WORK_COUNT = 8
EXPECTED_LEGACY_RAMAINI_LINE_COUNT = 2604
EXPECTED_RAW_RECORD_COUNT = S.TARGET_GV_RAMAINI_COUNT  # 7
EXPECTED_RAW_MAIN_LINE_COUNT = S.TARGET_GV_RAMAINI_LINE_COUNT  # 541
EXPECTED_EXCLUDED_SUHO_LINE_COUNT = 23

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
    "migrated_legacy_works",
    "authored_new_works",
    "notes",
    "variants",
    "editorial_frontmatter_entries",
    "hindi_gloss_lines",
    "english_gloss_lines",
    "hindi_line_translation_lines",
    "english_line_translation_lines",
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
WORK_OPTIONAL_KEYS = frozenset({"editorial_frontmatter"})
COMPOSITION_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "title",
        "ramaini_key",
        "ramaini_index",
        "ramaini_title",
        "source_ref",
        "sources",
        "lines",
        *LINE_CONTENT_FIELDS,
    }
)
COMPOSITION_OPTIONAL_KEYS = frozenset({"end_marker"})
FRONTMATTER_ENTRY_KEYS = frozenset(
    {
        "frontmatter_index",
        "ramaini_key",
        "kind",
        "text",
        "source_ref",
    }
)
RAW_TOP_LEVEL_KEYS = frozenset(
    {
        "schema_version",
        "collection",
        "source_files",
        "count",
        "records",
        "ramaini_count",
        "main_count",
        "main_line_count",
        "section_order",
        "frontmatter",
        "excluded_suho",
    }
)
RAW_RECORD_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "ramaini_key",
        "ramaini_index",
        "ramaini_title",
        "title",
        "source_ref",
        "lines",
        "end_marker",
        "sources",
        "notes",
        "variants",
    }
)
RAW_SECTION_ORDER_KEYS = frozenset(
    {
        "order",
        "key",
        "title_hi",
        "source_file",
        "line_count",
        "end_marker",
    }
)
RAW_FRONTMATTER_KEYS = frozenset({"kind", "text", "source_ref"})
RAW_EXCLUDED_SUHO_KEYS = frozenset(
    {"composition_id", "title_hi", "verse_line_count", "end_marker", "notes"}
)
RAW_EXCLUDED_NOTE_KEYS = frozenset({"kind", "text", "source_ref"})

EXPECTED_SOURCE_FILES = [
    {
        "path": "data/kabir/raw/html/Ramaini-Bhakt-Kabir-Ji.html",
        "sha256": (
            "aa39befca8b5be964d045a7b3543d410c3c4d1f7deb0002f08e7dd6d75e90e56"
        ),
        "bytes": 80878,
    }
]
EXPECTED_END_MARKERS = {
    "granth_bavani": None,
    "satpadi": {"raw": "॥3॥", "numbers": [3]},
    "badi_ashtapadi": {"raw": "॥4॥", "numbers": [4]},
    "dupadi": None,
    "ashtapadi": {"raw": "॥5॥", "numbers": [5]},
    "barahpadi": None,
    "chaupadi": None,
}
EXPECTED_FRONTMATTER_TEXT = (
    "[टिप्पणियों के संबंध में स्पष्टीकरण : ‘क’ - संवत् 1561\n"
    "में लिखी हस्तलिखित प्रति, ‘ख’ - संवत् 1881 में लिखी गयी\n"
    "प्रति, देखें- मुख्य सूची/ भूमिका]"
)
EXPECTED_FRONTMATTER_SOURCE_REF = (
    "Ramaini-Bhakt-Kabir-Ji.html#frontmatter-line-4"
)
EXPECTED_EXCLUDED_SUHO_NOTE = (
    "टिप्पणी: ख-प्रति में इसके आगे यह रमैणी है-"
)
EXPECTED_EXCLUDED_SUHO_NOTE_REF = "Ramaini-Bhakt-Kabir-Ji.html#suho-note-1"

EXPECTED_LEGACY_RAMAINI_LINE_COUNTS = {
    "kabir_ramaini_1": 558,
    "kabir_ramaini_2": 535,
    "kabir_ramaini_3": 501,
    "kabir_ramaini_4": 408,
    "kabir_ramaini_5": 282,
    "kabir_ramaini_6": 176,
    "kabir_ramaini_7": 110,
    "kabir_ramaini_8": 34,
}
EXPECTED_SUPERSEDED_RAMAINI_ALIASES = {
    "kabir_ramaini_1": "kabir_pad_16",
    **{
        uid: uid for uid in S.LEGACY_GV_RAMAINI_WORK_UIDS.values()
    },
}

EXPECTED_SUMMARY = {
    "works": EXPECTED_WORK_COUNT,
    "compositions": EXPECTED_COMPOSITION_COUNT,
    "main_lines": EXPECTED_MAIN_LINE_COUNT,
    "migrated_legacy_works": EXPECTED_MIGRATED_WORK_COUNT,
    "authored_new_works": EXPECTED_AUTHORED_WORK_COUNT,
    "notes": EXPECTED_NOTE_COUNT,
    "variants": EXPECTED_VARIANT_COUNT,
    "editorial_frontmatter_entries": EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES,
    "hindi_gloss_lines": EXPECTED_MAIN_LINE_COUNT,
    "english_gloss_lines": EXPECTED_MAIN_LINE_COUNT,
    "hindi_line_translation_lines": EXPECTED_MAIN_LINE_COUNT,
    "english_line_translation_lines": EXPECTED_MAIN_LINE_COUNT,
}


class CuratedRamainiError(RuntimeError):
    """Raised when curated Ramaini inputs or artifacts violate the contract."""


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
        raise CuratedRamainiError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedRamainiError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedRamainiError(message)


def _mapping(value: Any, *, where: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise CuratedRamainiError(f"{where}: expected an object")
    return value


def _string(value: Any, *, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CuratedRamainiError(f"{where}: expected a non-empty string")
    return value


def _positive_int(value: Any, *, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise CuratedRamainiError(f"{where}: expected a positive integer")
    return value


def _ordered_ramaini_targets() -> tuple[dict[str, Any], ...]:
    return tuple(
        {**target, "order": order}
        for order, target in enumerate(S.GV_RAMAINI_TARGETS, start=1)
    )


def _validate_legacy_ramainis(legacy: Mapping[str, Any]) -> None:
    if not isinstance(legacy, Mapping):
        raise CuratedRamainiError("Legacy baseline must be a JSON object")
    ramainis = {
        uid: work
        for uid, work in legacy.items()
        if isinstance(work, Mapping) and work.get("genre") == "ramaini"
    }
    _require(
        len(ramainis) == EXPECTED_LEGACY_RAMAINI_WORK_COUNT,
        "Legacy Ramaini work count mismatch",
    )
    _require(
        set(ramainis) == set(EXPECTED_LEGACY_RAMAINI_LINE_COUNTS),
        "Legacy Ramaini UID set mismatch",
    )
    total_lines = 0
    for uid, expected_lines in EXPECTED_LEGACY_RAMAINI_LINE_COUNTS.items():
        work = ramainis[uid]
        if work.get("uid") != uid:
            raise CuratedRamainiError(f"{uid}: legacy uid field mismatch")
        lines = work.get("lines")
        if not isinstance(lines, list) or len(lines) != expected_lines:
            raise CuratedRamainiError(
                f"{uid}: legacy line count must be {expected_lines}"
            )
        total_lines += len(lines)
    _require(
        total_lines == EXPECTED_LEGACY_RAMAINI_LINE_COUNT,
        "Legacy Ramaini total line count mismatch",
    )


def _validate_migration_ramainis(migration_map: Mapping[str, Any]) -> None:
    works = migration_map.get("works")
    if not isinstance(works, list):
        raise CuratedRamainiError("Migration map works must be a list")
    ramaini_rows = {
        row.get("legacy_uid"): row
        for row in works
        if isinstance(row, Mapping) and row.get("genre") == "ramaini"
    }
    _require(
        len(ramaini_rows) == EXPECTED_LEGACY_RAMAINI_WORK_COUNT,
        "Migration map Ramaini work count mismatch",
    )
    _require(
        set(ramaini_rows) == set(EXPECTED_LEGACY_RAMAINI_LINE_COUNTS),
        "Migration map Ramaini UID set mismatch",
    )
    for uid, expected_count in EXPECTED_LEGACY_RAMAINI_LINE_COUNTS.items():
        row = ramaini_rows[uid]
        expected_target = EXPECTED_SUPERSEDED_RAMAINI_ALIASES[uid]
        if row.get("canonical_work_uid") != expected_target:
            raise CuratedRamainiError(
                f"{uid}: migration canonical_work_uid mismatch"
            )
        if row.get("legacy_line_count") != expected_count:
            raise CuratedRamainiError(
                f"{uid}: migration legacy_line_count mismatch"
            )
        lines = row.get("lines")
        if not isinstance(lines, list) or len(lines) != expected_count:
            raise CuratedRamainiError(
                f"{uid}: migration line count mismatch"
            )
        if uid == "kabir_ramaini_1":
            if (
                row.get("work_mapping_status") != "alias_duplicate"
                or row.get("work_metadata_status")
                != "alias_duplicate_not_migrated"
            ):
                raise CuratedRamainiError(
                    f"{uid}: migration alias status mismatch"
                )
            allowed = {"duplicate_covered", "duplicate_boundary"}
            if any(
                not isinstance(entry, Mapping)
                or entry.get("index") != index
                or entry.get("disposition") not in allowed
                for index, entry in enumerate(lines)
            ):
                raise CuratedRamainiError(
                    f"{uid}: migration duplicate line validation failed"
                )
            continue
        if (
            row.get("work_mapping_status") != "superseded_reference_only"
            or row.get("work_metadata_status")
            != "superseded_pending_fresh_authoring"
        ):
            raise CuratedRamainiError(
                f"{uid}: migration superseded status mismatch"
            )
        for index, entry in enumerate(lines):
            if not isinstance(entry, Mapping):
                raise CuratedRamainiError(
                    f"{uid}: migration line {index} invalid"
                )
            if (
                entry.get("index") != index
                or entry.get("content") != "present"
                or entry.get("disposition") != "superseded_reference"
                or entry.get("content_use") != "superseded_reference"
                or not isinstance(entry.get("targets"), list)
                or not entry.get("targets")
                or entry.get("target_kinds") != ["main"] * len(entry["targets"])
            ):
                raise CuratedRamainiError(
                    f"{uid}: migration superseded line {index} mismatch"
                )


def _load_and_verify_sources() -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
]:
    try:
        legacy, _reconciliation, raws, migration_snapshot = (
            M.load_and_verify_inputs()
        )
    except Exception as exc:  # noqa: BLE001 - stable curated-input error
        raise CuratedRamainiError(str(exc)) from exc
    legacy_sha = _sha256_file(LEGACY_PATH)
    if legacy_sha != LEGACY_BASELINE_SHA256:
        raise CuratedRamainiError(
            "Legacy baseline hash mismatch: "
            f"expected {LEGACY_BASELINE_SHA256}, got {legacy_sha}"
        )
    migration_map = _load_json(MIGRATION_MAP_PATH)
    if not isinstance(migration_map, dict):
        raise CuratedRamainiError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedRamainiError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_ramainis = raws["gv_ramaini"]
    raw_sha = _sha256_file(RAW_RAMAINIS_PATH)
    if raw_sha != RAW_RAMAINIS_SHA256:
        raise CuratedRamainiError(
            "Raw ramainis hash mismatch: "
            f"expected {RAW_RAMAINIS_SHA256}, got {raw_sha}"
        )
    if not isinstance(raw_ramainis, Mapping):
        raise CuratedRamainiError("Raw ramainis artifact must be a JSON object")
    if raw_ramainis.get("count") != EXPECTED_RAW_RECORD_COUNT:
        raise CuratedRamainiError("Raw ramaini count field mismatch")
    _validate_legacy_ramainis(legacy)
    _validate_migration_ramainis(migration_map)
    snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": migration_snapshot["legacy"]["sha256"],
            "works": EXPECTED_LEGACY_RAMAINI_WORK_COUNT,
            "lines": EXPECTED_LEGACY_RAMAINI_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": actual_migration_sha,
        },
        "raw": [
            {
                "collection": "gv_ramaini",
                "path": (
                    "data/kabir/canonical/raw/granthavali_ramainis.json"
                ),
                "sha256": raw_sha,
            }
        ],
    }
    return legacy, migration_map, raw_ramainis, snapshot


def _raw_ramaini_records(
    raw_ramainis: Mapping[str, Any],
) -> list[Mapping[str, Any]]:
    raw = _mapping(raw_ramainis, where="raw ramainis")
    if set(raw) != RAW_TOP_LEVEL_KEYS:
        raise CuratedRamainiError("Raw ramainis top-level keys mismatch")
    if raw.get("schema_version") != "1.0":
        raise CuratedRamainiError("Raw ramainis schema_version mismatch")
    if raw.get("collection") != "gv_ramaini":
        raise CuratedRamainiError("Raw ramainis collection mismatch")
    if raw.get("count") != EXPECTED_RAW_RECORD_COUNT:
        raise CuratedRamainiError("Raw ramainis count field mismatch")
    if raw.get("ramaini_count") != EXPECTED_RAW_RECORD_COUNT:
        raise CuratedRamainiError("Raw ramainis ramaini_count mismatch")
    if raw.get("main_count") != EXPECTED_RAW_RECORD_COUNT:
        raise CuratedRamainiError("Raw ramainis main_count mismatch")
    if raw.get("main_line_count") != EXPECTED_RAW_MAIN_LINE_COUNT:
        raise CuratedRamainiError("Raw ramainis main_line_count mismatch")
    if raw.get("source_files") != EXPECTED_SOURCE_FILES:
        raise CuratedRamainiError("Raw ramainis source_files mismatch")

    targets = _ordered_ramaini_targets()
    _require(
        len(targets) == EXPECTED_RAW_RECORD_COUNT,
        "Schema Ramaini target count mismatch",
    )
    section_order = raw.get("section_order")
    if (
        not isinstance(section_order, list)
        or len(section_order) != EXPECTED_RAW_RECORD_COUNT
    ):
        raise CuratedRamainiError("Raw ramainis section_order count mismatch")
    for index, (entry, target) in enumerate(zip(section_order, targets), start=1):
        entry = _mapping(entry, where=f"raw section_order[{index - 1}]")
        if set(entry) != RAW_SECTION_ORDER_KEYS:
            raise CuratedRamainiError(
                f"raw section_order[{index - 1}] keys mismatch"
            )
        key = target["key"]
        expected_marker = EXPECTED_END_MARKERS[key]
        if (
            entry.get("order") != index
            or entry.get("key") != key
            or entry.get("title_hi") != target["title_hi"]
            or entry.get("source_file") != "Ramaini-Bhakt-Kabir-Ji.html"
            or entry.get("line_count") != target["line_count"]
            or entry.get("end_marker") != expected_marker
        ):
            raise CuratedRamainiError(
                f"raw section_order[{index - 1}] mismatch for {key}"
            )

    records = raw.get("records")
    if not isinstance(records, list) or len(records) != EXPECTED_RAW_RECORD_COUNT:
        raise CuratedRamainiError("Raw ramainis records count mismatch")
    seen_ids: set[str] = set()
    total_lines = 0
    for index, (record, target) in enumerate(zip(records, targets), start=1):
        record = _mapping(record, where=f"raw ramaini record {index}")
        if set(record) != RAW_RECORD_KEYS:
            raise CuratedRamainiError(f"raw ramaini record {index} keys mismatch")
        key = target["key"]
        cid = f"gv_ramaini_{key}"
        source_ref = f"Ramaini-Bhakt-Kabir-Ji.html#{key}"
        expected_marker = EXPECTED_END_MARKERS[key]
        if (
            record.get("composition_id") != cid
            or record.get("order") != index
            or record.get("ramaini_key") != key
            or record.get("ramaini_index") != index
            or record.get("ramaini_title") != target["title_hi"]
            or record.get("title") != target["title_hi"]
            or record.get("source_ref") != source_ref
        ):
            raise CuratedRamainiError(
                f"raw ramaini record {index} identity/order mismatch"
            )
        if cid in seen_ids:
            raise CuratedRamainiError(f"Duplicate raw Ramaini composition {cid}")
        seen_ids.add(cid)
        sources = record.get("sources")
        expected_sources = [{"collection": "gv_ramaini", "ref": source_ref}]
        if sources != expected_sources:
            raise CuratedRamainiError(f"{cid}: raw sources mismatch")
        try:
            S.validate_sources(sources, where=f"{cid}.sources")
        except S.SchemaError as exc:
            raise CuratedRamainiError(str(exc)) from exc
        if record.get("notes") != []:
            raise CuratedRamainiError(f"{cid}: unexpected raw notes")
        if record.get("variants") != []:
            raise CuratedRamainiError(f"{cid}: unexpected raw variants")
        if record.get("end_marker") != expected_marker:
            raise CuratedRamainiError(f"{cid}: raw end_marker mismatch")
        lines = record.get("lines")
        if (
            not isinstance(lines, list)
            or len(lines) != target["line_count"]
            or any(not isinstance(line, str) or not line.strip() for line in lines)
        ):
            raise CuratedRamainiError(f"{cid}: raw lines count/content mismatch")
        if expected_marker is not None:
            if not lines[-1].endswith(expected_marker["raw"]):
                raise CuratedRamainiError(
                    f"{cid}: final raw line lacks end marker"
                )
        total_lines += len(lines)
    if total_lines != EXPECTED_RAW_MAIN_LINE_COUNT:
        raise CuratedRamainiError("Raw ramainis total line count mismatch")

    frontmatter = raw.get("frontmatter")
    if not isinstance(frontmatter, list) or len(frontmatter) != 1:
        raise CuratedRamainiError("Raw ramainis frontmatter must have 1 entry")
    fm = _mapping(frontmatter[0], where="raw ramainis frontmatter")
    if set(fm) != RAW_FRONTMATTER_KEYS:
        raise CuratedRamainiError("Raw ramainis frontmatter keys mismatch")
    if (
        fm.get("kind") != "editorial"
        or fm.get("text") != EXPECTED_FRONTMATTER_TEXT
        or fm.get("source_ref") != EXPECTED_FRONTMATTER_SOURCE_REF
    ):
        raise CuratedRamainiError("Raw ramainis frontmatter content mismatch")

    suho = _mapping(raw.get("excluded_suho"), where="raw excluded_suho")
    if set(suho) != RAW_EXCLUDED_SUHO_KEYS:
        raise CuratedRamainiError("Raw excluded_suho keys mismatch")
    if (
        suho.get("composition_id") != "gv_pad_suho_1"
        or suho.get("title_hi") != "राग सूहौ"
        or suho.get("verse_line_count") != EXPECTED_EXCLUDED_SUHO_LINE_COUNT
        or suho.get("end_marker") != {"raw": "॥1॥", "numbers": [1]}
    ):
        raise CuratedRamainiError("Raw excluded_suho identity mismatch")
    suho_notes = suho.get("notes")
    if not isinstance(suho_notes, list) or len(suho_notes) != 1:
        raise CuratedRamainiError("Raw excluded_suho notes mismatch")
    note = _mapping(suho_notes[0], where="raw excluded_suho note")
    if set(note) != RAW_EXCLUDED_NOTE_KEYS:
        raise CuratedRamainiError("Raw excluded_suho note keys mismatch")
    if (
        note.get("kind") != "kha_prati"
        or note.get("text") != EXPECTED_EXCLUDED_SUHO_NOTE
        or note.get("source_ref") != EXPECTED_EXCLUDED_SUHO_NOTE_REF
    ):
        raise CuratedRamainiError("Raw excluded_suho note content mismatch")

    return records


def _validate_quality_line(
    *, where: str, field: str, text: str, lang: str
) -> None:
    if not isinstance(text, str) or not text.strip():
        raise CuratedRamainiError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN if lang == "en" else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedRamainiError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedRamainiError(
                f"{where}: English {field} contains Devanagari"
            )
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedRamainiError(
                f"{where}: English {field} contains no Latin"
            )
    if field in ("hindi_gloss", "english_gloss") and AUDIT.has_circular_definition(
        text, lang, placeholder
    ):
        raise CuratedRamainiError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _validate_authored_work_metadata(
    key: str,
    raw_record: Mapping[str, Any],
    authored: Mapping[str, Any],
) -> None:
    uid = S.LEGACY_GV_RAMAINI_WORK_UIDS[key]
    work_number = int(uid.rsplit("_", 1)[1])
    for field in ("title", "theme", "theme_en", "commentary"):
        if not isinstance(authored.get(field), str) or not authored[
            field
        ].strip():
            raise CuratedRamainiError(
                f"{key}: authored {field} must be a non-empty string"
            )
        if (
            AUDIT.GLOSS_PLACEHOLDER_HI.search(authored[field])
            or AUDIT.GLOSS_PLACEHOLDER_EN.search(authored[field])
        ):
            raise CuratedRamainiError(
                f"{key}: authored {field} contains placeholder"
            )
    expected_title = (
        f"रमैणी {work_number}: {raw_record['ramaini_title']}"
    )
    if authored["title"] != expected_title:
        raise CuratedRamainiError(f"{key}: authored title mismatch")
    _validate_quality_line(
        where=f"{key} metadata",
        field="theme_en",
        text=authored["theme_en"],
        lang="en",
    )
    tags = authored.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedRamainiError(f"{key}: authored tags must be a non-empty list")


def _authored_line_arrays(
    key: str,
    raw_record: Mapping[str, Any],
    authored: Mapping[str, Any],
) -> dict[str, list[str]]:
    expected_keys = {
        "title",
        "theme",
        "theme_en",
        "tags",
        "commentary",
        *LINE_CONTENT_FIELDS,
    }
    if set(authored) != expected_keys:
        raise CuratedRamainiError(
            f"{key}: authored work keys mismatch"
        )
    _validate_authored_work_metadata(key, raw_record, authored)
    line_count = len(raw_record["lines"])
    arrays: dict[str, list[str]] = {}
    for field in LINE_CONTENT_FIELDS:
        value = authored.get(field)
        if (
            not isinstance(value, list)
            or len(value) != line_count
            or any(not isinstance(item, str) or not item.strip() for item in value)
        ):
            raise CuratedRamainiError(
                f"{key}: {field} must contain {line_count} non-empty strings"
            )
        lang = "hi" if field.startswith("hindi") else "en"
        for index, item in enumerate(value):
            _validate_quality_line(
                where=f"{key} line {index}",
                field=field,
                text=item,
                lang=lang,
            )
        arrays[field] = list(value)
    return arrays


def _build_works(
    raw_ramainis: Mapping[str, Any],
    *,
    authored_works: Mapping[str, Mapping[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    records = _raw_ramaini_records(raw_ramainis)
    by_key = {record["ramaini_key"]: record for record in records}
    authored_works = AUTHORED_WORKS if authored_works is None else authored_works
    if set(authored_works) != set(ALL_KEYS):
        raise CuratedRamainiError(
            "Authored Ramaini keys mismatch"
        )
    frontmatter = raw_ramainis["frontmatter"][0]
    works: list[dict[str, Any]] = []
    for key in ALL_KEYS:
        raw_record = by_key[key]
        uid = S.LEGACY_GV_RAMAINI_WORK_UIDS[key]
        authored = _mapping(
            authored_works.get(key), where=f"authored work {key}"
        )
        arrays = _authored_line_arrays(key, raw_record, authored)
        composition: dict[str, Any] = {
            "composition_id": raw_record["composition_id"],
            "order": raw_record["order"],
            "title": raw_record["title"],
            "ramaini_key": raw_record["ramaini_key"],
            "ramaini_index": raw_record["ramaini_index"],
            "ramaini_title": raw_record["ramaini_title"],
            "source_ref": raw_record["source_ref"],
            "sources": copy.deepcopy(raw_record["sources"]),
            "lines": list(raw_record["lines"]),
        }
        if raw_record["end_marker"] is not None:
            composition["end_marker"] = copy.deepcopy(
                raw_record["end_marker"]
            )
        for field in LINE_CONTENT_FIELDS:
            composition[field] = list(arrays[field])
        work: dict[str, Any] = {
            "uid": uid,
            "genre": CURATED_GENRE,
            "scope": "canonical_core",
            "canonical_order": S.GV_RAMAINI_KEYS.index(key) + 1,
            "title": authored["title"],
            "theme": authored["theme"],
            "theme_en": authored["theme_en"],
            "first_line": raw_record["lines"][0],
            "commentary": authored["commentary"],
            "tags": list(authored["tags"]),
            "content_origin": "new_authored",
            "sources": copy.deepcopy(raw_record["sources"]),
            "lines": list(raw_record["lines"]),
            "compositions": [composition],
        }
        if key == "granth_bavani":
            work["editorial_frontmatter"] = [
                {
                    "frontmatter_index": 0,
                    "ramaini_key": "granth_bavani",
                    "kind": frontmatter["kind"],
                    "text": frontmatter["text"],
                    "source_ref": frontmatter["source_ref"],
                }
            ]
        works.append(work)
    return works


def _build_summary(works: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    compositions = [
        composition
        for work in works
        for composition in work.get("compositions", [])
    ]
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": sum(
            len(composition.get("lines", [])) for composition in compositions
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
            len(composition.get("notes", [])) for composition in compositions
        ),
        "variants": sum(
            len(composition.get("variants", [])) for composition in compositions
        ),
        "editorial_frontmatter_entries": sum(
            len(work.get("editorial_frontmatter", [])) for work in works
        ),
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


def _validate_frontmatter_entry(
    entry: Any,
    *,
    uid: str,
    raw_ramainis: Mapping[str, Any],
) -> None:
    entry = _mapping(entry, where=f"{uid} frontmatter entry")
    if set(entry) != FRONTMATTER_ENTRY_KEYS:
        raise CuratedRamainiError(f"{uid}: frontmatter entry keys mismatch")
    if (
        entry.get("frontmatter_index") != 0
        or entry.get("ramaini_key") != "granth_bavani"
        or entry.get("kind") != "editorial"
        or entry.get("text") != EXPECTED_FRONTMATTER_TEXT
        or entry.get("source_ref") != EXPECTED_FRONTMATTER_SOURCE_REF
    ):
        raise CuratedRamainiError(f"{uid}: frontmatter entry content mismatch")
    if raw_ramainis["frontmatter"][0]["text"] != entry["text"]:
        raise CuratedRamainiError(f"{uid}: frontmatter differs from raw")


def _validate_work_content(
    work: Mapping[str, Any],
    *,
    raw_ramainis: Mapping[str, Any],
) -> None:
    uid = _string(work.get("uid"), where="work uid")
    keys = set(work)
    if not (
        WORK_REQUIRED_KEYS <= keys
        and keys <= WORK_REQUIRED_KEYS | WORK_OPTIONAL_KEYS
    ):
        raise CuratedRamainiError(f"{uid}: work keys mismatch")
    if set(work) - WORK_REQUIRED_KEYS - WORK_OPTIONAL_KEYS:
        raise CuratedRamainiError(f"{uid}: unexpected work keys")
    if work.get("genre") != CURATED_GENRE:
        raise CuratedRamainiError(f"{uid}: genre must be ramaini")
    if work.get("scope") != "canonical_core":
        raise CuratedRamainiError(f"{uid}: scope must be canonical_core")
    if work.get("content_origin") != "new_authored":
        raise CuratedRamainiError(f"{uid}: content_origin must be new_authored")
    _positive_int(work.get("canonical_order"), where=f"{uid}.canonical_order")
    for field in ("title", "theme", "theme_en", "first_line", "commentary"):
        if not isinstance(work.get(field), str) or not work[field].strip():
            raise CuratedRamainiError(
                f"{uid}: {field} must be a non-empty string"
            )
    tags = work.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedRamainiError(f"{uid}: tags must be a non-empty string list")
    for field in LINE_CONTENT_FIELDS:
        if field in work:
            raise CuratedRamainiError(
                f"{uid}: line content must live on the composition, not the work"
            )
    try:
        S.validate_sources(work.get("sources"), where=f"{uid}.sources")
    except S.SchemaError as exc:
        raise CuratedRamainiError(str(exc)) from exc
    for field in ("notes", "variants"):
        if field in work:
            raise CuratedRamainiError(f"{uid}: work {field} not allowed")
    compositions = work.get("compositions")
    if not isinstance(compositions, list) or len(compositions) != 1:
        raise CuratedRamainiError(
            f"{uid}: exactly one composition is required for a Ramaini"
        )
    composition = _mapping(
        compositions[0], where=f"{uid} composition"
    )
    comp_keys = set(composition)
    if not (
        COMPOSITION_REQUIRED_KEYS <= comp_keys
        and comp_keys <= COMPOSITION_REQUIRED_KEYS | COMPOSITION_OPTIONAL_KEYS
    ):
        raise CuratedRamainiError(f"{uid}: composition keys mismatch")
    lines = composition.get("lines")
    if (
        not isinstance(lines, list)
        or not lines
        or any(not isinstance(line, str) or not line.strip() for line in lines)
    ):
        raise CuratedRamainiError(f"{uid}: invalid composition lines")
    if work.get("lines") != lines:
        raise CuratedRamainiError(f"{uid}: work lines and composition lines differ")
    if "end_marker" in composition:
        end_marker = _mapping(
            composition["end_marker"], where=f"{uid}.end_marker"
        )
        if (
            set(end_marker) != {"raw", "numbers"}
            or not isinstance(end_marker.get("raw"), str)
            or not end_marker["raw"].strip()
            or not isinstance(end_marker.get("numbers"), list)
            or not end_marker["numbers"]
            or any(
                not isinstance(number, int) or isinstance(number, bool)
                for number in end_marker["numbers"]
            )
        ):
            raise CuratedRamainiError(f"{uid}: invalid composition end_marker")
    for field in LINE_CONTENT_FIELDS:
        values = composition.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedRamainiError(
                f"{uid}: {field} length must equal line count ({len(lines)})"
            )
        lang = "hi" if field.startswith("hindi") else "en"
        for index, text in enumerate(values):
            _validate_quality_line(
                where=f"{uid} line {index}",
                field=field,
                text=text,
                lang=lang,
            )
    frontmatter = work.get("editorial_frontmatter")
    if "editorial_frontmatter" in work:
        if not isinstance(frontmatter, list) or not frontmatter:
            raise CuratedRamainiError(
                f"{uid}: editorial_frontmatter must be a non-empty list"
            )
        for entry in frontmatter:
            _validate_frontmatter_entry(entry, uid=uid, raw_ramainis=raw_ramainis)


def _load_validation_inputs(
    *,
    raw_ramainis: Mapping[str, Any] | None,
    legacy: Mapping[str, Any] | None,
    migration_map: Mapping[str, Any] | None,
) -> tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]:
    if raw_ramainis is None:
        _require(
            _sha256_file(RAW_RAMAINIS_PATH) == RAW_RAMAINIS_SHA256,
            "Raw ramainis artifact hash mismatch",
        )
        raw_ramainis = _load_json(RAW_RAMAINIS_PATH)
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
        ("raw ramainis", raw_ramainis),
        ("legacy baseline", legacy),
        ("migration map", migration_map),
    ):
        if not isinstance(value, Mapping):
            raise CuratedRamainiError(f"{label} must be a JSON object")
    _validate_legacy_ramainis(legacy)
    _validate_migration_ramainis(migration_map)
    return raw_ramainis, legacy, migration_map


def validate_curated_ramainis(
    document: Any,
    *,
    raw_ramainis: Mapping[str, Any] | None = None,
    legacy: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedRamainiError("Curated ramainis document must be an object")
    if tuple(document.keys()) != TOP_LEVEL_KEYS:
        raise CuratedRamainiError("Curated ramainis top-level keys mismatch")
    if document.get("schema_version") != SCHEMA_VERSION:
        raise CuratedRamainiError("Unexpected curated ramainis schema_version")
    if document.get("generator") != GENERATOR:
        raise CuratedRamainiError("Unexpected curated ramainis generator")
    if document.get("genre") != CURATED_GENRE:
        raise CuratedRamainiError("Unexpected curated ramainis genre")
    expected_snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": LEGACY_BASELINE_SHA256,
            "works": EXPECTED_LEGACY_RAMAINI_WORK_COUNT,
            "lines": EXPECTED_LEGACY_RAMAINI_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": MIGRATION_MAP_SHA256,
        },
        "raw": [
            {
                "collection": "gv_ramaini",
                "path": (
                    "data/kabir/canonical/raw/granthavali_ramainis.json"
                ),
                "sha256": RAW_RAMAINIS_SHA256,
            }
        ],
    }
    if document.get("source_snapshot") != expected_snapshot:
        raise CuratedRamainiError("source_snapshot mismatch")
    raw_ramainis, legacy, migration_map = _load_validation_inputs(
        raw_ramainis=raw_ramainis,
        legacy=legacy,
        migration_map=migration_map,
    )
    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedRamainiError(str(exc)) from exc
    if len(works) != EXPECTED_WORK_COUNT:
        raise CuratedRamainiError(
            f"Curated ramainis works count {len(works)} != {EXPECTED_WORK_COUNT}"
        )
    expected_orders = [
        S.GV_RAMAINI_KEYS.index(key) + 1 for key in ALL_KEYS
    ]
    if [work.get("canonical_order") for work in works] != expected_orders:
        raise CuratedRamainiError(
            "Curated ramaini canonical_order sequence mismatch"
        )
    expected_uids = [
        S.LEGACY_GV_RAMAINI_WORK_UIDS[key] for key in ALL_KEYS
    ]
    if [work.get("uid") for work in works] != expected_uids:
        raise CuratedRamainiError("Curated ramaini UID order mismatch")
    raw_records = _raw_ramaini_records(raw_ramainis)
    raw_by_key = {record["ramaini_key"]: record for record in raw_records}
    for work in works:
        _validate_work_content(work, raw_ramainis=raw_ramainis)
        composition = work["compositions"][0]
        key = composition.get("ramaini_key")
        if key not in ALL_KEYS:
            raise CuratedRamainiError(
                f"{work.get('uid')}: composition ramaini_key outside canonical set"
            )
        raw_record = raw_by_key[key]
        if work["uid"] != S.LEGACY_GV_RAMAINI_WORK_UIDS[key]:
            raise CuratedRamainiError(
                f"{work.get('uid')}: work key/UID mismatch"
            )
        if work["first_line"] != raw_record["lines"][0]:
            raise CuratedRamainiError(
                f"{work.get('uid')}: first_line differs from raw first line"
            )
        if work["lines"] != raw_record["lines"]:
            raise CuratedRamainiError(
                f"{work.get('uid')}: work lines differ from raw record"
            )
        if work["sources"] != raw_record["sources"]:
            raise CuratedRamainiError(
                f"{work.get('uid')}: work sources differ from raw record"
            )
        for field in (
            "composition_id",
            "order",
            "title",
            "ramaini_key",
            "ramaini_index",
            "ramaini_title",
            "source_ref",
            "sources",
            "lines",
        ):
            if composition.get(field) != raw_record[field]:
                raise CuratedRamainiError(
                    f"{work.get('uid')}: composition {field} differs from raw"
                )
        expected_end_marker = raw_record["end_marker"]
        if expected_end_marker is None:
            if "end_marker" in composition:
                raise CuratedRamainiError(
                    f"{work.get('uid')}: unexpected end_marker"
                )
        elif composition.get("end_marker") != expected_end_marker:
            raise CuratedRamainiError(
                f"{work.get('uid')}: end_marker differs from raw"
            )
        expected_frontmatter_work = key == "granth_bavani"
        if expected_frontmatter_work != (
            "editorial_frontmatter" in work
        ):
            raise CuratedRamainiError(
                f"{work.get('uid')}: editorial_frontmatter placement mismatch"
            )
    expected_works = _build_works(raw_ramainis)
    if works != expected_works:
        raise CuratedRamainiError(
            "Curated ramaini works differ from deterministic source-derived build"
        )
    excluded = raw_ramainis["excluded_suho"]
    excluded_texts = {
        note["text"] for note in excluded.get("notes", [])
    }
    for work in works:
        if work["uid"] == excluded["composition_id"] or any(
            composition.get("composition_id") == excluded["composition_id"]
            for composition in work["compositions"]
        ):
            raise CuratedRamainiError(
                "Excluded Suho record must not appear in curated works"
            )
        for composition in work["compositions"]:
            if any(
                line in excluded_texts for line in composition.get("lines", [])
            ):
                raise CuratedRamainiError(
                    "Excluded Suho note must not appear in verse lines"
                )
    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedRamainiError("summary must be an object")
    if tuple(summary.keys()) != SUMMARY_KEYS:
        raise CuratedRamainiError("summary keys mismatch")
    expected_summary = _build_summary(expected_works)
    if summary != expected_summary:
        raise CuratedRamainiError("summary counts mismatch")
    if summary != EXPECTED_SUMMARY:
        raise CuratedRamainiError("summary differs from step expectation")
    return document


def build_curated_ramainis() -> dict[str, Any]:
    _legacy, _migration_map, raw_ramainis, snapshot = (
        _load_and_verify_sources()
    )
    works = _build_works(raw_ramainis)
    document = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_ramainis(document, raw_ramainis=raw_ramainis)
    return document


def serialize_curated_ramainis(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_ramainis(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_ramainis()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_ramainis(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_ramainis(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_ramainis [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_ramainis()
    serialized = serialize_curated_ramainis(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated ramainis: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated ramainis: FAIL (committed ramainis.json is stale or "
                "differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated ramainis: PASS --check "
            f"({summary['works']} works; {summary['compositions']} compositions; "
            f"{summary['main_lines']} lines; {summary['notes']} notes; "
            f"{summary['variants']} variants; "
            f"{summary['authored_new_works']} authored works) -> {OUTPUT_PATH}"
        )
        return 0
    write_curated_ramainis(document)
    summary = document["summary"]
    print(
        "Curated ramainis: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; {summary['notes']} notes; "
        f"{summary['variants']} variants; "
        f"{summary['authored_new_works']} authored works) -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
