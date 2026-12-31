# -*- coding: utf-8 -*-
"""Deterministic Phase 4.4 legacy UID compatibility and link verifier.

Generates ``data/kabir/canonical/legacy_uid_map.json`` mapping every one of the
562 legacy published work UIDs to its canonical work UID:

* 561 legacy UIDs are preserved identity mappings in the canonical manifest;
* 1 removed duplicate, ``kabir_ramaini_1`` (mislabelled Suho pad), is the
  documented alias to ``kabir_pad_16`` (Rāg Sūho pad work).

The module also verifies the two new canonical UIDs (``kabir_shabad_26`` and
``kabir_pad_18``) are not legacy keys, validates the pinned migration map and
canonical compatibility metadata against the frozen legacy baseline
snapshot ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to
the pre-Phase-5 ``data/kabir/kabir_data.json``), and audits all six staged
Markdown volumes for unique work anchors, resolving
table-of-contents/relative links, and
one-to-one footnote references/definitions. It additionally re-runs the Phase
4.2 staged web check and Phase 4.3 staged content check.

Usage:
    python3 -m scripts.kabir.canonical.verify_canonical
    python3 -m scripts.kabir.canonical.verify_canonical --check
    python3 scripts/kabir/canonical/verify_canonical.py --check
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import (  # noqa: E402
    migrate_curated,
    publish_content_stage,
    publish_web_stage,
    schema as S,
)

CANONICAL_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
)
MIGRATION_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
)
LEGACY_BASELINE_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "legacy_baseline.json"
)
LEGACY_UID_MAP_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "legacy_uid_map.json"
)
STAGED_CONTENT_DIR = (
    ROOT / "data" / "kabir" / "canonical" / "staged" / "content" / "kabir"
)

CANONICAL_SHA256 = (
    "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
)
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
LEGACY_BASELINE_SHA256 = (
    "77c103f2376c41716cd3823a2bf84f64312e9ef4e1f184fb5a9823effba79789"
)

SCHEMA_VERSION = S.SCHEMA_VERSION
GENERATOR = "scripts.kabir.canonical.verify_canonical"
EXPECTED_LEGACY_COUNT = S.TARGET_LEGACY_WORK_TOTAL
EXPECTED_PRESERVED_COUNT = 561
EXPECTED_ALIAS_COUNT = 1
EXPECTED_CANONICAL_COUNT = S.TARGET_READER_WORK_TOTAL
EXPECTED_NEW_UIDS = tuple(S.TARGET_NEW_CANONICAL_WORK_UIDS)
EXPECTED_ALIASES = dict(S.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS)

MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\n]+)\)")
HREF_RE = re.compile(r'\bhref="([^"]*)"')
ANCHOR_RE = publish_content_stage.ANCHOR_RE
FOOTNOTE_REF_RE = publish_content_stage.FOOTNOTE_REF_RE
FOOTNOTE_DEF_RE = publish_content_stage.FOOTNOTE_DEF_RE

CHECK_KEYS = (
    "canonical_source_pinned",
    "migration_map_pinned",
    "legacy_baseline_pinned",
    "legacy_baseline_uid_coverage",
    "legacy_uid_map_complete",
    "legacy_alias_documented",
    "new_canonical_uids_accounted",
    "legacy_counts_match_metadata",
    "staged_markdown_anchors_unique",
    "staged_markdown_toc_links_resolve",
    "staged_markdown_links_resolve",
    "staged_markdown_footnotes_resolve",
    "staged_content_stage_fresh",
    "staged_web_stage_fresh",
)


class CanonicalVerificationError(ValueError):
    """Raised when legacy compatibility or staged link verification fails."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CanonicalVerificationError(message)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _relative_default(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def serialize_legacy_uid_map(mapping: Mapping[str, str]) -> str:
    return json.dumps(
        dict(mapping), ensure_ascii=False, indent=2, sort_keys=True
    ) + "\n"


def load_canonical(path: Path | None = None) -> dict[str, Any]:
    source_path = CANONICAL_PATH if path is None else Path(path)
    _require(
        source_path.is_file(),
        f"canonical dataset missing: {source_path}",
    )
    digest = _sha256_file(source_path)
    _require(
        digest == CANONICAL_SHA256,
        "canonical dataset hash mismatch: "
        f"expected {CANONICAL_SHA256}, found {digest}",
    )
    try:
        return publish_content_stage.load_canonical(source_path)
    except publish_content_stage.ContentStageError as exc:
        raise CanonicalVerificationError(str(exc)) from exc


def load_migration_map(path: Path | None = None) -> dict[str, Any]:
    source_path = MIGRATION_MAP_PATH if path is None else Path(path)
    _require(
        source_path.is_file(),
        f"migration map missing: {source_path}",
    )
    digest = _sha256_file(source_path)
    _require(
        digest == MIGRATION_MAP_SHA256,
        "migration map hash mismatch: "
        f"expected {MIGRATION_MAP_SHA256}, found {digest}",
    )
    try:
        document = json.loads(source_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CanonicalVerificationError(
            f"cannot parse migration map: {exc}"
        ) from exc
    _require(
        isinstance(document, dict),
        "migration map must be an object",
    )
    return document


def load_legacy_baseline(path: Path | None = None) -> dict[str, Any]:
    source_path = LEGACY_BASELINE_PATH if path is None else Path(path)
    _require(
        source_path.is_file(),
        f"legacy baseline missing: {source_path}",
    )
    digest = _sha256_file(source_path)
    _require(
        digest == LEGACY_BASELINE_SHA256,
        "legacy baseline hash mismatch: "
        f"expected {LEGACY_BASELINE_SHA256}, found {digest}",
    )
    try:
        document = json.loads(source_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CanonicalVerificationError(
            f"cannot parse legacy baseline: {exc}"
        ) from exc
    _require(
        isinstance(document, dict),
        "legacy baseline must be a JSON object",
    )
    _validate_legacy_baseline(document)
    return document


def _validate_legacy_baseline(baseline: Mapping[str, Any]) -> None:
    _require(
        isinstance(baseline, Mapping),
        "legacy baseline must be an object",
    )
    _require(
        len(baseline) == EXPECTED_LEGACY_COUNT,
        f"legacy baseline work count {len(baseline)} != "
        f"{EXPECTED_LEGACY_COUNT}",
    )
    genre_counts = {genre: 0 for genre in S.WORK_GENRES}
    for legacy_uid, record in baseline.items():
        _require(
            isinstance(legacy_uid, str) and bool(legacy_uid),
            "legacy baseline has invalid UID key",
        )
        _require(
            isinstance(record, Mapping),
            f"legacy baseline work {legacy_uid!r} must be an object",
        )
        _require(
            record.get("uid") == legacy_uid,
            f"legacy baseline work {legacy_uid!r} uid mismatch",
        )
        genre = record.get("genre")
        _require(
            genre in genre_counts,
            f"legacy baseline work {legacy_uid!r} has invalid genre "
            f"{genre!r}",
        )
        genre_counts[genre] += 1
    _require(
        genre_counts == S.LEGACY_WORK_COUNTS_BY_GENRE,
        "legacy baseline genre counts mismatch",
    )


def _validate_canonical_compatibility(
    document: Mapping[str, Any],
) -> tuple[set[str], dict[str, str], list[str]]:
    _require(
        isinstance(document, Mapping),
        "canonical dataset must be an object",
    )
    try:
        _works = document["works"]
        metadata = document["metadata"]
    except (KeyError, TypeError) as exc:
        raise CanonicalVerificationError(
            f"canonical dataset missing required fields: {exc}"
        ) from exc
    _require(
        isinstance(_works, list) and all(isinstance(w, Mapping) for w in _works),
        "canonical works must be a list of objects",
    )
    _require(
        isinstance(metadata, Mapping),
        "canonical metadata must be an object",
    )
    work_uids = [work.get("uid") for work in _works]
    _require(
        all(isinstance(uid, str) and bool(uid) for uid in work_uids),
        "canonical work missing UID",
    )
    _require(
        len(set(work_uids)) == len(work_uids),
        "canonical work UIDs are not unique",
    )
    known_uids = set(work_uids)
    _require(
        len(known_uids) == EXPECTED_CANONICAL_COUNT,
        f"canonical work count {len(known_uids)} != {EXPECTED_CANONICAL_COUNT}",
    )

    compatibility = metadata.get("legacy_uid_compatibility")
    _require(
        isinstance(compatibility, Mapping),
        "canonical legacy_uid_compatibility missing",
    )
    _require(
        compatibility.get("legacy_work_total") == EXPECTED_LEGACY_COUNT,
        "legacy_work_total mismatch",
    )
    _require(
        compatibility.get("legacy_counts_by_genre")
        == S.LEGACY_WORK_COUNTS_BY_GENRE,
        "legacy_counts_by_genre mismatch",
    )
    _require(
        compatibility.get("legacy_uids_preserved_in_manifest")
        == EXPECTED_PRESERVED_COUNT,
        "legacy_uids_preserved_in_manifest mismatch",
    )
    expected_preserved = dict(S.LEGACY_WORK_COUNTS_BY_GENRE)
    expected_preserved["ramaini"] -= 1
    _require(
        compatibility.get("legacy_preserved_counts_by_genre")
        == expected_preserved,
        "legacy_preserved_counts_by_genre mismatch",
    )
    aliases = compatibility.get("aliases")
    try:
        validated_aliases = S.validate_legacy_uid_map(
            aliases, known_uids=known_uids
        )
    except S.SchemaError as exc:
        raise CanonicalVerificationError(str(exc)) from exc
    _require(
        validated_aliases == EXPECTED_ALIASES,
        "canonical legacy aliases mismatch",
    )
    new_uids = compatibility.get("new_canonical_work_uids")
    _require(
        new_uids == list(EXPECTED_NEW_UIDS),
        "new_canonical_work_uids mismatch",
    )
    _require(
        all(uid in known_uids for uid in new_uids),
        "new canonical UID missing from canonical works",
    )
    _require(
        compatibility.get("manifest_work_total") == EXPECTED_CANONICAL_COUNT,
        "manifest_work_total mismatch",
    )
    _require(
        isinstance(compatibility.get("equation"), str)
        and bool(compatibility["equation"].strip()),
        "legacy compatibility equation missing",
    )
    return known_uids, validated_aliases, list(new_uids)


def _validate_migration_source(
    document: Mapping[str, Any],
    migration_map: Mapping[str, Any],
    legacy_baseline: Mapping[str, Any] | None = None,
) -> tuple[list[Mapping[str, Any]], set[str], dict[str, str], list[str]]:
    known_uids, aliases, new_uids = _validate_canonical_compatibility(
        document
    )
    if legacy_baseline is None:
        legacy_baseline = load_legacy_baseline()
    _validate_legacy_baseline(legacy_baseline)
    _require(
        isinstance(migration_map, Mapping),
        "migration map must be an object",
    )
    try:
        migrate_curated.validate_migration_map(migration_map)
    except (migrate_curated.MigrationError, KeyError, TypeError, ValueError) as exc:
        raise CanonicalVerificationError(
            f"migration map validation failed: {exc}"
        ) from exc
    snapshot = migration_map.get("source_snapshot")
    _require(
        isinstance(snapshot, Mapping),
        "migration map source_snapshot missing",
    )
    legacy_snapshot = snapshot.get("legacy")
    _require(
        isinstance(legacy_snapshot, Mapping),
        "migration map legacy snapshot missing",
    )
    _require(
        legacy_snapshot.get("path") == "data/kabir/kabir_data.json"
        and legacy_snapshot.get("sha256") == LEGACY_BASELINE_SHA256
        and legacy_snapshot.get("works") == EXPECTED_LEGACY_COUNT,
        "migration map legacy snapshot mismatch",
    )
    works = migration_map.get("works")
    _require(
        isinstance(works, list) and len(works) == EXPECTED_LEGACY_COUNT,
        "migration map works must contain 562 legacy works",
    )
    seen: set[str] = set()
    genre_counts = {genre: 0 for genre in S.WORK_GENRES}
    for record in works:
        _require(
            isinstance(record, Mapping),
            "migration map work record must be an object",
        )
        legacy_uid = record.get("legacy_uid")
        target_uid = record.get("canonical_work_uid")
        genre = record.get("genre")
        status = record.get("work_mapping_status")
        _require(
            isinstance(legacy_uid, str) and bool(legacy_uid),
            "migration map work missing legacy_uid",
        )
        _require(
            legacy_uid not in seen,
            f"duplicate legacy UID {legacy_uid!r} in migration map",
        )
        seen.add(legacy_uid)
        _require(
            isinstance(target_uid, str) and target_uid in known_uids,
            f"legacy UID {legacy_uid!r} targets unknown canonical UID "
            f"{target_uid!r}",
        )
        _require(
            genre in genre_counts,
            f"legacy UID {legacy_uid!r} has invalid genre {genre!r}",
        )
        genre_counts[genre] += 1
        baseline_record = legacy_baseline.get(legacy_uid)
        _require(
            isinstance(baseline_record, Mapping)
            and baseline_record.get("uid") == legacy_uid
            and baseline_record.get("genre") == genre,
            f"legacy UID {legacy_uid!r} disagrees with pinned published "
            "baseline",
        )
        if legacy_uid in aliases:
            _require(
                target_uid == aliases[legacy_uid]
                and status == "alias_duplicate",
                f"legacy alias {legacy_uid!r} mapping mismatch",
            )
        else:
            _require(
                target_uid == legacy_uid
                and status in ("mapped_retained", "superseded_reference_only"),
                f"legacy preserved UID {legacy_uid!r} mapping mismatch",
            )
    _require(
        genre_counts == S.LEGACY_WORK_COUNTS_BY_GENRE,
        "migration map legacy genre counts mismatch",
    )
    old_uids = set(seen)
    _require(
        old_uids == set(legacy_baseline),
        "migration map legacy UIDs disagree with pinned published baseline",
    )
    _require(
        aliases == EXPECTED_ALIASES,
        "legacy alias set mismatch",
    )
    _require(
        old_uids - known_uids == set(aliases),
        "removed legacy UIDs must equal documented alias keys",
    )
    _require(
        known_uids - old_uids == set(new_uids),
        "new canonical UIDs must equal canonical works absent from legacy",
    )
    _require(
        len(old_uids & known_uids) == EXPECTED_PRESERVED_COUNT,
        "preserved legacy UID count mismatch",
    )
    _require(
        not (set(new_uids) & old_uids),
        "new canonical UID unexpectedly present in legacy baseline",
    )
    return works, known_uids, aliases, new_uids


def build_legacy_uid_map(
    document: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
    legacy_baseline: Mapping[str, Any] | None = None,
) -> dict[str, str]:
    if document is None:
        document = load_canonical()
    if migration_map is None:
        migration_map = load_migration_map()
    works, _known_uids, aliases, _new_uids = _validate_migration_source(
        document, migration_map, legacy_baseline
    )
    mapping: dict[str, str] = {}
    for record in works:
        legacy_uid = record["legacy_uid"]
        target_uid = record["canonical_work_uid"]
        expected_target = aliases.get(legacy_uid, legacy_uid)
        _require(
            target_uid == expected_target,
            f"legacy UID {legacy_uid!r} resolved to {target_uid!r}, "
            f"expected {expected_target!r}",
        )
        mapping[legacy_uid] = target_uid
    _require(
        len(mapping) == EXPECTED_LEGACY_COUNT,
        "legacy UID map must contain 562 entries",
    )
    _require(
        {key: value for key, value in mapping.items() if key != value}
        == aliases,
        "legacy UID map alias entries mismatch",
    )
    return {key: mapping[key] for key in sorted(mapping)}


def validate_legacy_uid_map(
    mapping: Any,
    document: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
    legacy_baseline: Mapping[str, Any] | None = None,
) -> dict[str, int]:
    if document is None:
        document = load_canonical()
    if migration_map is None:
        migration_map = load_migration_map()
    _require(
        isinstance(mapping, Mapping),
        "legacy_uid_map must be an object",
    )
    expected = build_legacy_uid_map(
        document, migration_map, legacy_baseline
    )
    _require(
        all(
            isinstance(key, str)
            and isinstance(value, str)
            and bool(key)
            and bool(value)
            for key, value in mapping.items()
        ),
        "legacy_uid_map keys and values must be non-empty strings",
    )
    keys = set(mapping)
    expected_keys = set(expected)
    missing = sorted(expected_keys - keys)
    extra = sorted(keys - expected_keys)
    _require(
        not missing,
        f"legacy_uid_map missing legacy UIDs: {missing[:5]}",
    )
    _require(
        not extra,
        f"legacy_uid_map has unexpected UIDs: {extra[:5]}",
    )
    wrong = sorted(
        key for key in expected if mapping.get(key) != expected[key]
    )
    _require(
        not wrong,
        f"legacy_uid_map targets mismatch for: {wrong[:5]}",
    )
    aliases = {
        key: value for key, value in mapping.items() if key != value
    }
    _require(
        aliases == EXPECTED_ALIASES,
        "legacy_uid_map alias entries mismatch",
    )
    known_uids, metadata_aliases, _new_uids = _validate_canonical_compatibility(
        document
    )
    _require(
        aliases == metadata_aliases,
        "legacy_uid_map aliases disagree with canonical metadata",
    )
    try:
        S.validate_legacy_uid_map(aliases, known_uids=known_uids)
    except S.SchemaError as exc:
        raise CanonicalVerificationError(str(exc)) from exc
    return {
        "legacy_work_total": len(mapping),
        "resolved_identity": len(mapping) - len(aliases),
        "resolved_alias": len(aliases),
        "canonical_work_total": len(known_uids),
        "new_canonical_work_uids": len(EXPECTED_NEW_UIDS),
        "unresolved": 0,
    }


def write_legacy_uid_map(
    mapping: Mapping[str, str] | None = None,
    *,
    output_path: Path | None = None,
    document: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
    legacy_baseline: Mapping[str, Any] | None = None,
) -> Path:
    if document is None:
        document = load_canonical()
    if migration_map is None:
        migration_map = load_migration_map()
    if mapping is None:
        mapping = build_legacy_uid_map(
            document, migration_map, legacy_baseline
        )
    validate_legacy_uid_map(
        mapping, document, migration_map, legacy_baseline
    )
    target = LEGACY_UID_MAP_PATH if output_path is None else Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        serialize_legacy_uid_map(mapping), encoding="utf-8"
    )
    return target


def check_legacy_uid_map(
    path: Path | None = None,
    *,
    document: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
    legacy_baseline: Mapping[str, Any] | None = None,
) -> dict[str, int]:
    if document is None:
        document = load_canonical()
    if migration_map is None:
        migration_map = load_migration_map()
    source_path = LEGACY_UID_MAP_PATH if path is None else Path(path)
    _require(
        source_path.is_file(),
        f"legacy UID map missing: {source_path}",
    )
    try:
        text = source_path.read_text(encoding="utf-8")
        mapping = json.loads(text)
    except (OSError, ValueError) as exc:
        raise CanonicalVerificationError(
            f"cannot parse legacy UID map: {exc}"
        ) from exc
    stats = validate_legacy_uid_map(
        mapping, document, migration_map, legacy_baseline
    )
    expected_text = serialize_legacy_uid_map(mapping)
    _require(
        text == expected_text,
        f"legacy UID map formatting is not deterministic: {source_path}",
    )
    return stats


def _parse_link_target(raw_target: str) -> tuple[str, str]:
    target = raw_target.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1].strip()
    elif any(char.isspace() for char in target):
        target = target.split(None, 1)[0]
    if "#" in target:
        path_part, fragment = target.split("#", 1)
    else:
        path_part, fragment = target, ""
    return path_part, fragment


def _anchors_in_text(text: str) -> list[str]:
    return ANCHOR_RE.findall(text)


def _validate_markdown_links(
    source_path: Path,
    text: str,
    anchors: Sequence[str],
    content_dir: Path,
) -> int:
    anchor_set = set(anchors)
    resolved = 0
    raw_targets = MARKDOWN_LINK_RE.findall(text)
    raw_targets.extend(HREF_RE.findall(text))
    for raw_target in raw_targets:
        path_part, fragment = _parse_link_target(raw_target)
        parsed = urlsplit(raw_target)
        if parsed.scheme in ("http", "https", "mailto"):
            resolved += 1
            continue
        if not path_part:
            _require(
                bool(fragment) and fragment in anchor_set,
                f"{source_path.name}: broken fragment link #{fragment}",
            )
            resolved += 1
            continue
        target_path = (source_path.parent / path_part).resolve()
        root = content_dir.resolve()
        _require(
            target_path.is_file(),
            f"{source_path.name}: broken relative link {raw_target!r}",
        )
        try:
            target_path.relative_to(root)
        except ValueError as exc:
            raise CanonicalVerificationError(
                f"{source_path.name}: relative link escapes staged content "
                f"root: {raw_target!r}"
            ) from exc
        if fragment:
            target_text = target_path.read_text(encoding="utf-8")
            _require(
                fragment in set(_anchors_in_text(target_text)),
                f"{source_path.name}: broken cross-file anchor "
                f"{raw_target!r}",
            )
        resolved += 1
    return resolved


def verify_staged_markdown_links(
    document: Mapping[str, Any] | None = None,
    content_dir: Path | None = None,
) -> dict[str, Any]:
    if document is None:
        document = load_canonical()
    _require(
        isinstance(document, Mapping)
        and isinstance(document.get("metadata"), Mapping)
        and isinstance(document.get("works"), list),
        "canonical dataset structure invalid",
    )
    root = STAGED_CONTENT_DIR if content_dir is None else Path(content_dir)
    volumes = document["metadata"].get("published_volumes")
    _require(
        isinstance(volumes, list) and len(volumes) == len(S.WORK_GENRES),
        "canonical published_volumes invalid",
    )
    works_by_genre: dict[str, list[Mapping[str, Any]]] = {
        genre: [] for genre in S.WORK_GENRES
    }
    for work in document["works"]:
        _require(
            isinstance(work, Mapping) and work.get("genre") in works_by_genre,
            "canonical work missing genre",
        )
        works_by_genre[work["genre"]].append(work)

    stats_by_genre: dict[str, dict[str, Any]] = {}
    total_anchors = 0
    total_links = 0
    total_refs = 0
    total_defs = 0
    for volume in volumes:
        genre = volume.get("genre")
        _require(genre in works_by_genre, f"invalid volume genre {genre!r}")
        file_path = volume.get("file")
        _require(
            isinstance(file_path, str) and file_path.endswith(".md"),
            f"invalid staged file path for {genre!r}",
        )
        path = root / Path(file_path).name
        _require(path.is_file(), f"staged Markdown missing: {path}")
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise CanonicalVerificationError(
                f"cannot read staged Markdown {path}: {exc}"
            ) from exc
        expected_anchors = [
            f"{publish_content_stage.GENRE_PREFIX[genre]}-{work['id']}"
            for work in works_by_genre[genre]
        ]
        anchors = _anchors_in_text(text)
        _require(
            len(anchors) == len(set(anchors)),
            f"{path.name}: duplicate work anchors",
        )
        _require(
            anchors == expected_anchors,
            f"{path.name}: work anchors disagree with canonical works",
        )
        inline_targets = MARKDOWN_LINK_RE.findall(text)
        toc_fragments: list[str] = []
        for raw_target in inline_targets:
            path_part, fragment = _parse_link_target(raw_target)
            target_url = urlsplit(raw_target)
            if not path_part and not target_url.scheme and fragment:
                toc_fragments.append(fragment)
        _require(
            toc_fragments == expected_anchors,
            f"{path.name}: table-of-contents links do not match anchors",
        )
        resolved_links = _validate_markdown_links(
            path, text, anchors, root
        )
        refs = FOOTNOTE_REF_RE.findall(text)
        defs = FOOTNOTE_DEF_RE.findall(text)
        _require(
            len(defs) == len(set(defs)),
            f"{path.name}: duplicate footnote definitions",
        )
        _require(
            set(refs) == set(defs) and len(refs) == len(defs),
            f"{path.name}: footnote references/definitions disagree",
        )
        stats_by_genre[genre] = {
            "path": _relative_default(path),
            "anchors": len(anchors),
            "toc_links": len(toc_fragments),
            "links_resolved": resolved_links,
            "footnote_references": len(refs),
            "footnote_definitions": len(defs),
        }
        total_anchors += len(anchors)
        total_links += len(toc_fragments)
        total_refs += len(refs)
        total_defs += len(defs)
    return {
        "stage_dir": _relative_default(root),
        "volumes": stats_by_genre,
        "totals": {
            "volumes": len(stats_by_genre),
            "anchors": total_anchors,
            "toc_links": total_links,
            "links_resolved": sum(
                entry["links_resolved"] for entry in stats_by_genre.values()
            ),
            "footnote_references": total_refs,
            "footnote_definitions": total_defs,
        },
    }


def verify_canonical(
    document: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
    *,
    legacy_baseline: Mapping[str, Any] | None = None,
    content_dir: Path | None = None,
    legacy_map_path: Path | None = None,
    check_stages: bool = True,
) -> dict[str, Any]:
    if document is None:
        document = load_canonical()
    if migration_map is None:
        migration_map = load_migration_map()
    if legacy_baseline is None:
        legacy_baseline = load_legacy_baseline()
    _validate_canonical_compatibility(document)
    _validate_migration_source(document, migration_map, legacy_baseline)
    legacy_stats = check_legacy_uid_map(
        legacy_map_path,
        document=document,
        migration_map=migration_map,
        legacy_baseline=legacy_baseline,
    )
    markdown_report = verify_staged_markdown_links(document, content_dir)
    if check_stages:
        try:
            publish_content_stage.check_content_stage(document)
            publish_web_stage.check_web_stage(document)
        except (
            publish_content_stage.ContentStageError,
            publish_web_stage.WebStageError,
        ) as exc:
            raise CanonicalVerificationError(str(exc)) from exc
    return {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "source": {
            "path": _relative_default(CANONICAL_PATH),
            "sha256": CANONICAL_SHA256,
        },
        "migration_map": {
            "path": _relative_default(MIGRATION_MAP_PATH),
            "sha256": MIGRATION_MAP_SHA256,
        },
        "legacy_baseline": {
            "path": _relative_default(LEGACY_BASELINE_PATH),
            "sha256": LEGACY_BASELINE_SHA256,
            "works": len(legacy_baseline),
        },
        "legacy_uid_map": {
            "path": _relative_default(
                LEGACY_UID_MAP_PATH
                if legacy_map_path is None
                else Path(legacy_map_path)
            ),
            "sha256": _sha256_file(
                LEGACY_UID_MAP_PATH
                if legacy_map_path is None
                else Path(legacy_map_path)
            ),
            **legacy_stats,
        },
        "staged_markdown": markdown_report,
        "checks": {key: True for key in CHECK_KEYS},
    }


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.verify_canonical "
            "[--check]",
            file=sys.stderr,
        )
        return 2
    try:
        document = load_canonical()
        migration_map = load_migration_map()
        legacy_baseline = load_legacy_baseline()
        if not check:
            write_legacy_uid_map(
                document=document,
                migration_map=migration_map,
                legacy_baseline=legacy_baseline,
            )
        report = verify_canonical(
            document,
            migration_map,
            legacy_baseline=legacy_baseline,
        )
    except (
        CanonicalVerificationError,
        OSError,
        ValueError,
    ) as exc:
        print(f"Canonical verification: FAIL ({exc})", file=sys.stderr)
        return 1
    legacy = report["legacy_uid_map"]
    markdown = report["staged_markdown"]["totals"]
    print(
        "Canonical verification: PASS"
        + (" --check" if check else "")
        + f" (legacy UID map {legacy['legacy_work_total']} = "
        f"{legacy['resolved_identity']} preserved + "
        f"{legacy['resolved_alias']} alias; "
        f"{markdown['volumes']} staged Markdown volumes; "
        f"{markdown['anchors']} anchors; "
        f"{markdown['toc_links']} TOC links; "
        f"{markdown['links_resolved']} resolved links; "
        f"{markdown['footnote_references']} footnotes) -> "
        f"{LEGACY_UID_MAP_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
