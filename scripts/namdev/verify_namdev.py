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
import sys
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402

ROOT = HERE.parents[1]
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


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Namdev pipeline hygiene, provenance lock, and corpus readiness."
    )
    parser.add_argument("--hygiene", action="store_true", help="Run forbidden-artifact hygiene check")
    parser.add_argument("--provenance", action="store_true", help="Verify provenance manifest and hashes")
    parser.add_argument("--strict", action="store_true", help="Enforce locked provenance / full corpus readiness")
    parser.add_argument("--summary", action="store_true", help="Print JSON summary report")
    parser.add_argument(
        "--manifest",
        type=Path,
        default=audit_guard.DEFAULT_PROVENANCE_PATH,
        help="Path to provenance_manifest.json",
    )
    args = parser.parse_args(argv)

    run_hygiene = args.hygiene or (not args.provenance and not args.summary)
    run_provenance = args.provenance
    run_readiness = not args.hygiene and not args.provenance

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
