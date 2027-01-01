#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Namdev pipeline verifier skeleton (hygiene, provenance, repair/reconciliation, readiness).

Implements the Phase 1 skeleton for the verification gates in
``docs/NAMDEV_PLAN.md`` §4:

* ``--hygiene [--strict]`` — checks git tracked/staged/non-ignored paths for
  forbidden Namdev caches, binaries, OCR dumps, and images.
* ``--provenance [--strict]`` — validates ``data/namdev/provenance_manifest.json``
  and verifies snapshot hashes (``--strict`` requires ``lock_status='locked'``).
* ``--strict --summary`` — verifies corpus/raw/canonical/curated/published
  artifacts exist and conform to ``schema.py`` and ``shard_contract.py``
  (expected to FAIL cleanly before Phases 2–7 generate data).

Also exposes reusable ``validate_repair_entry`` and
``validate_reconciliation_entry`` helpers for Phases 4–5 and fixtures.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402

ROOT = HERE.parents[1]

PLACEHOLDER_HI_RE = re.compile(
    r"संदर्भ-अर्थ|अर्थ-बोध|सधुक्कड़ी|का\s+भाव|(?:poetic|spiritual)\s+term|term\s*:|TODO|TBD|FIXME|placeholder|\[\?\]",
    re.IGNORECASE,
)
PLACEHOLDER_EN_RE = re.compile(
    r"term\s*:|(?:spiritual|poetic)\s+(?:sense|term)|TODO|TBD|FIXME|placeholder|\[\?\]",
    re.IGNORECASE,
)
CIRCULAR_GLOSS_RE = re.compile(r"([^\s()]+)\s*\(\s*\1\s*\)")
DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
GURMUKHI_RE = re.compile(r"[\u0A00-\u0A7F]")

DEFAULT_CENSUS_PATH = ROOT / "data" / "namdev" / "canonical" / "census.json"
DEFAULT_SGGS_PATH = ROOT / "data" / "namdev" / "raw" / "sggs.json"
DEFAULT_ABHANG_PATH = ROOT / "data" / "namdev" / "raw" / "abhangagatha.json"
DEFAULT_PADAVALI_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"
DEFAULT_LEXICON_PATH = ROOT / "data" / "namdev" / "lexicon.json"
DATA_DIR = ROOT / "data" / "namdev"

REQUIRED_CORPUS_ARTIFACTS: tuple[str, ...] = (
    "data/namdev/raw/sggs.json",
    "data/namdev/raw/abhangagatha.json",
    "data/namdev/raw/padavali.json",
    "data/namdev/canonical/reconciliation.json",
    "data/namdev/canonical/census.json",
    "data/namdev/namdev_manifest.js",
    "data/namdev/namdev_data.json",
    "data/namdev/namdev_data.js",
)

REPAIR_REQUIRED_KEYS: tuple[str, ...] = (
    "rule_id",
    "source_family",
    "source_sha256",
    "page_ref",
    "line_ref",
    "old",
    "new",
    "reason",
    "deterministic",
)

RECONCILIATION_DISPOSITIONS: tuple[str, ...] = (
    "unique",
    "variant_of",
    "duplicate_of",
    "linked_cross_source",
    "excluded",
)
RECONCILIATION_REQUIRED_KEYS: tuple[str, ...] = (
    "source_record_id",
    "source_family",
    "source_ref",
    "disposition",
    "rationale",
    "linked_uid",
)


def validate_repair_entry(entry: Any, *, label: str = "repair") -> list[str]:
    """Validate one deterministic OCR/orthography entry for ``repair_map.json``."""
    if not isinstance(entry, dict):
        return [f"{label} must be an object"]
    errors: list[str] = []
    missing = sorted(set(REPAIR_REQUIRED_KEYS) - set(entry.keys()))
    if missing:
        errors.append(f"{label} missing required keys: {missing}")
    if entry.get("source_family") not in schema.SOURCE_FAMILIES:
        errors.append(f"{label}.source_family invalid: {entry.get('source_family')!r}")
    sha = entry.get("source_sha256")
    if not (isinstance(sha, str) and schema.SHA256_RE.match(sha)):
        errors.append(f"{label}.source_sha256 must be 64-hex SHA-256")
    for k in ("rule_id", "page_ref", "line_ref", "old", "new", "reason"):
        val = entry.get(k)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{label}.{k} must be a non-empty string")
    if isinstance(entry.get("old"), str) and isinstance(entry.get("new"), str):
        if entry["old"] == entry["new"]:
            errors.append(f"{label}: no-op repair (old == new)")
    if entry.get("deterministic") is not True:
        errors.append(f"{label}.deterministic must be true")
    return errors


def validate_reconciliation_entry(entry: Any, *, label: str = "reconciliation") -> list[str]:
    """Validate one crosswalk/deduplication record for ``reconciliation.json``."""
    if not isinstance(entry, dict):
        return [f"{label} must be an object"]
    errors: list[str] = []
    missing = sorted(set(RECONCILIATION_REQUIRED_KEYS) - set(entry.keys()))
    if missing:
        errors.append(f"{label} missing required keys: {missing}")
    if entry.get("source_family") not in schema.SOURCE_FAMILIES:
        errors.append(f"{label}.source_family invalid: {entry.get('source_family')!r}")
    for k in ("source_record_id", "source_ref", "rationale"):
        val = entry.get(k)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{label}.{k} must be a non-empty string")
    disp = entry.get("disposition")
    if disp not in RECONCILIATION_DISPOSITIONS:
        errors.append(f"{label}.disposition invalid: {disp!r}")
    linked_uid = entry.get("linked_uid")
    if disp in ("variant_of", "duplicate_of", "linked_cross_source"):
        if not isinstance(linked_uid, str) or schema.parse_uid(linked_uid) is None:
            errors.append(f"{label}: disposition {disp!r} requires a valid linked_uid")
    elif linked_uid is not None and (not isinstance(linked_uid, str) or schema.parse_uid(linked_uid) is None):
        errors.append(f"{label}.linked_uid must be null or a valid UID")
    return errors


def check_corpus_readiness(repo_root: Path = ROOT) -> dict[str, Any]:
    """Check presence of required raw/canonical/published Namdev artifacts."""
    missing: list[str] = []
    present: list[str] = []
    for rel in REQUIRED_CORPUS_ARTIFACTS:
        if (repo_root / rel).is_file():
            present.append(rel)
        else:
            missing.append(rel)
    return {
        "ready": not missing,
        "present": present,
        "missing": missing,
    }


def validate_lexicon(lexicon_path: Path = DEFAULT_LEXICON_PATH) -> list[str]:
    """Validate freshly authored ``data/namdev/lexicon.json`` quality invariants."""
    errors: list[str] = []
    if not lexicon_path.is_file():
        return [f"missing lexicon file: {lexicon_path}"]
    doc = json.loads(lexicon_path.read_text(encoding="utf-8"))
    if doc.get("content_origin") != "authored_fresh":
        errors.append("lexicon.content_origin must be 'authored_fresh'")
    entries = doc.get("entries")
    if not isinstance(entries, dict) or not entries:
        return ["lexicon.entries must be a non-empty object"]
    for head, info in entries.items():
        if not isinstance(info, dict):
            errors.append(f"lexicon[{head!r}] must be an object")
            continue
        for k in ("roman", "hi", "en", "lang"):
            val = info.get(k)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"lexicon[{head!r}].{k} must be a non-empty string")
        roman = info.get("roman", "")
        en = info.get("en", "")
        hi = info.get("hi", "")
        if isinstance(roman, str) and DEVANAGARI_RE.search(roman):
            errors.append(f"lexicon[{head!r}].roman contains Devanagari")
        if isinstance(en, str):
            if DEVANAGARI_RE.search(en):
                errors.append(f"lexicon[{head!r}].en contains Devanagari")
            if PLACEHOLDER_EN_RE.search(en):
                errors.append(f"lexicon[{head!r}].en contains placeholder wording: {en!r}")
        if isinstance(hi, str):
            if PLACEHOLDER_HI_RE.search(hi):
                errors.append(f"lexicon[{head!r}].hi contains placeholder wording: {hi!r}")
            if hi.strip() == head.strip():
                errors.append(f"lexicon[{head!r}].hi is circular (equals headword)")
    return errors


def _load_expected_sources(repo_root: Path = ROOT) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    census = json.loads((repo_root / "data" / "namdev" / "canonical" / "census.json").read_text(encoding="utf-8"))
    sggs = {r["uid"]: r for r in json.loads((repo_root / "data" / "namdev" / "raw" / "sggs.json").read_text(encoding="utf-8"))["records"]}
    abh = {r["uid"]: r for r in json.loads((repo_root / "data" / "namdev" / "raw" / "abhangagatha.json").read_text(encoding="utf-8"))["records"]}
    pad = {r["uid"]: r for r in json.loads((repo_root / "data" / "namdev" / "canonical" / "padavali_repaired.json").read_text(encoding="utf-8"))["records"]}
    all_src = {**sggs, **abh, **pad}
    by_uid = {w["uid"]: w for w in census["works"]}
    return by_uid, all_src


def validate_curated_paths(
    paths: Sequence[Path],
    *,
    require_full_census: bool = False,
    repo_root: Path = ROOT,
) -> dict[str, Any]:
    """Strictly validate curated wave JSON file(s) against schema, source locks, and quality rules."""
    census_by_uid, all_src = _load_expected_sources(repo_root)
    errors: list[str] = []
    seen_uids: set[str] = set()
    seen_hi_tr: dict[str, str] = {}
    seen_en_tr: dict[str, str] = {}
    seen_themes_en: dict[str, str] = {}
    total_works = 0
    total_lines = 0

    files: list[Path] = []
    for p in paths:
        if p.is_dir():
            files.extend(sorted(p.rglob("*.json")))
        else:
            files.append(p)
    if not files:
        return {"works": 0, "lines": 0, "files": 0, "errors": ["no curated JSON files found"]}

    for fpath in files:
        if not fpath.is_file():
            errors.append(f"missing curated file: {fpath}")
            continue
        try:
            doc = json.loads(fpath.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{fpath}: invalid JSON: {exc}")
            continue
        works = doc.get("works") if isinstance(doc, dict) else None
        if not isinstance(works, list) or not works:
            errors.append(f"{fpath}: expected object with non-empty 'works' array")
            continue
        for idx, work in enumerate(works):
            label = f"{fpath.name}[{idx}]"
            if not isinstance(work, dict):
                errors.append(f"{label}: work must be an object")
                continue
            uid = work.get("uid")
            label = f"{fpath.name}:{uid or idx}"
            werrs = schema.validate_canonical_work(work, require_authored=True)
            errors.extend(f"{label}: {e}" for e in werrs)
            if uid in seen_uids:
                errors.append(f"{label}: duplicate uid {uid!r} across curated files")
            seen_uids.add(str(uid))

            cmeta = census_by_uid.get(str(uid))
            if cmeta is None:
                errors.append(f"{label}: uid {uid!r} not found in frozen census.json")
                continue
            src = all_src[cmeta["source_record_id"]]

            for k in ("id", "genre", "scope", "canonical_order", "source_family", "source_sha256"):
                expected_val = src["source_sha256"] if k == "source_sha256" else cmeta[k]
                if work.get(k) != expected_val:
                    errors.append(f"{label}: {k}={work.get(k)!r} != expected {expected_val!r}")

            if work.get("lines") != src["lines"]:
                errors.append(f"{label}: lines do not exactly match locked source {cmeta['source_record_id']}")
            if work.get("first_line") != src["lines"][0]:
                errors.append(f"{label}: first_line does not match lines[0]")
            if cmeta["genre"] == "shabad" and work.get("gurmukhi_lines") != src["gurmukhi_lines"]:
                errors.append(f"{label}: gurmukhi_lines do not exactly match locked SGGS witness")

            # Quality & anti-placeholder checks.
            for field in ("title", "theme", "commentary"):
                val = work.get(field, "")
                if isinstance(val, str) and PLACEHOLDER_HI_RE.search(val):
                    errors.append(f"{label}: placeholder text in {field}")
            if isinstance(work.get("commentary"), str) and len(work["commentary"].strip()) < 45:
                errors.append(f"{label}: commentary too short ({len(work['commentary'].strip())} chars)")

            for field in ("theme_en", "english_translation", "translation_english"):
                val = work.get(field, "")
                if isinstance(val, str):
                    if DEVANAGARI_RE.search(val):
                        errors.append(f"{label}: Devanagari in {field}")
                    if PLACEHOLDER_EN_RE.search(val):
                        errors.append(f"{label}: placeholder text in {field}")

            for field in ("hindi_gloss", "hindi_line_translations"):
                arr = work.get(field) or []
                for li, item in enumerate(arr):
                    if isinstance(item, str):
                        if PLACEHOLDER_HI_RE.search(item):
                            errors.append(f"{label}: placeholder text in {field}[{li}]")
                        if field == "hindi_gloss" and CIRCULAR_GLOSS_RE.search(item):
                            errors.append(f"{label}: circular gloss in {field}[{li}]")
                        if GURMUKHI_RE.search(item):
                            errors.append(f"{label}: Gurmukhi leakage in {field}[{li}]")

            for field in ("english_gloss", "english_line_translations"):
                arr = work.get(field) or []
                for li, item in enumerate(arr):
                    if isinstance(item, str):
                        if DEVANAGARI_RE.search(item):
                            errors.append(f"{label}: Devanagari in {field}[{li}]")
                        if PLACEHOLDER_EN_RE.search(item):
                            errors.append(f"{label}: placeholder text in {field}[{li}]")
                        if field == "english_gloss" and CIRCULAR_GLOSS_RE.search(item):
                            errors.append(f"{label}: circular gloss in {field}[{li}]")

            ht = (work.get("hindi_translation") or "").strip()
            et = (work.get("english_translation") or "").strip()
            te = (work.get("theme_en") or "").strip().lower()
            if ht:
                if ht in seen_hi_tr:
                    errors.append(f"{label}: duplicate hindi_translation also used by {seen_hi_tr[ht]}")
                else:
                    seen_hi_tr[ht] = str(uid)
            if et:
                if et in seen_en_tr:
                    errors.append(f"{label}: duplicate english_translation also used by {seen_en_tr[et]}")
                else:
                    seen_en_tr[et] = str(uid)
            if te:
                if te in seen_themes_en:
                    errors.append(f"{label}: duplicate theme_en also used by {seen_themes_en[te]}")
                else:
                    seen_themes_en[te] = str(uid)

            total_works += 1
            total_lines += len(work.get("lines") or [])

    if require_full_census:
        missing_uids = sorted(set(census_by_uid.keys()) - seen_uids)
        if missing_uids:
            errors.append(f"census coverage incomplete: {len(missing_uids)} missing (first: {missing_uids[:5]})")

    return {"works": total_works, "lines": total_lines, "files": len(files), "errors": errors}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Namdev pipeline hygiene, provenance lock, lexicon, curated waves, and readiness."
    )
    parser.add_argument("--hygiene", action="store_true", help="Run forbidden-artifact hygiene check")
    parser.add_argument("--provenance", action="store_true", help="Verify provenance manifest and hashes")
    parser.add_argument("--validate-lexicon", action="store_true", help="Validate data/namdev/lexicon.json")
    parser.add_argument(
        "--validate-curated",
        nargs="+",
        type=Path,
        default=None,
        help="Validate one or more curated wave JSON files or directories",
    )
    parser.add_argument("--require-full-census", action="store_true", help="Require all 331 census UIDs")
    parser.add_argument("--strict", action="store_true", help="Enforce locked provenance / full corpus readiness")
    parser.add_argument("--summary", action="store_true", help="Print JSON summary report")
    parser.add_argument(
        "--manifest",
        type=Path,
        default=audit_guard.DEFAULT_PROVENANCE_PATH,
        help="Path to provenance_manifest.json",
    )
    args = parser.parse_args(argv)

    explicit_mode = bool(args.hygiene or args.provenance or args.validate_lexicon or args.validate_curated)
    run_hygiene = args.hygiene or (not explicit_mode and not args.summary)
    run_provenance = args.provenance
    run_readiness = not explicit_mode

    errors: list[str] = []
    summary: dict[str, Any] = {}

    if run_hygiene:
        violations = audit_guard.check_git_hygiene(ROOT)
        summary["hygiene_violations"] = len(violations)
        if violations:
            errors.extend(f"hygiene: {p}: {r}" for p, r in violations)
        elif not args.summary:
            print("Namdev hygiene check: PASS (0 forbidden artifacts)")

    if run_provenance:
        try:
            rep = audit_guard.verify_provenance_hashes(
                args.manifest,
                require_locked=args.strict,
            )
            summary["provenance"] = {
                "checked": rep["checked"],
                "passed": rep["passed"],
                "errors": len(rep["errors"]),
                "require_locked": args.strict,
            }
            if rep["errors"]:
                errors.extend(f"provenance: {e}" for e in rep["errors"])
            elif not args.summary:
                print(f"Namdev provenance check: PASS ({rep['passed']}/{rep['checked']} verified)")
        except audit_guard.GuardError as exc:
            summary["provenance"] = {"error": str(exc), "require_locked": args.strict}
            errors.append(f"provenance: {exc}")

    if args.validate_lexicon:
        lex_errs = validate_lexicon()
        summary["lexicon_errors"] = len(lex_errs)
        if lex_errs:
            errors.extend(f"lexicon: {e}" for e in lex_errs)
        elif not args.summary:
            print("Namdev lexicon check: PASS")

    if args.validate_curated:
        cur_rep = validate_curated_paths(
            args.validate_curated,
            require_full_census=args.require_full_census,
        )
        summary["curated"] = {
            "files": cur_rep["files"],
            "works": cur_rep["works"],
            "lines": cur_rep["lines"],
            "errors": len(cur_rep["errors"]),
        }
        if cur_rep["errors"]:
            errors.extend(f"curated: {e}" for e in cur_rep["errors"][:50])
            if len(cur_rep["errors"]) > 50:
                errors.append(f"curated: ... ({len(cur_rep['errors']) - 50} more errors)")
        elif not args.summary:
            print(
                f"Namdev curated check: PASS ({cur_rep['works']} works, "
                f"{cur_rep['lines']} lines across {cur_rep['files']} file(s))"
            )

    if run_readiness:
        readiness = check_corpus_readiness(ROOT)
        summary["readiness"] = readiness
        if not readiness["ready"]:
            errors.append(
                f"corpus not ready: {len(readiness['missing'])} required artifacts missing "
                f"(first: {readiness['missing'][0]})"
            )
        elif not args.summary:
            print(f"Namdev corpus readiness: PASS ({len(readiness['present'])} artifacts present)")

    summary["result"] = "PASS" if not errors else "FAIL"
    summary["error_count"] = len(errors)

    if args.summary:
        print(json.dumps(summary, ensure_ascii=False))
    for err in errors:
        print(f"VERIFY ERROR: {err}", file=sys.stderr)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
