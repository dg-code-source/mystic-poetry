#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hygiene (forbidden-artifact) and source-lock hash guard for Namdev pipeline.

Implements:

* forbidden-artifact detection matching ``.gitignore`` rules for
  ``data/namdev/``, ``scripts/namdev/``, and ``content/namdev/``;
* git tracked / staged / non-ignored working-tree hygiene check;
* SHA-256 / SHA-1 snapshot verification against ``provenance_manifest.json``;
* record-to-provenance source-hash verification (rejecting unknown hashes,
  mismatched source families, and disallowed probe-only/excluded entries).

Usage:
    python3 scripts/namdev/audit_guard.py --hygiene
    python3 scripts/namdev/audit_guard.py --provenance
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import schema  # noqa: E402

ROOT = HERE.parents[1]
DEFAULT_PROVENANCE_PATH = ROOT / "data" / "namdev" / "provenance_manifest.json"

NAMDEV_PREFIXES: tuple[str, ...] = (
    "data/namdev/",
    "scripts/namdev/",
    "content/namdev/",
)
FORBIDDEN_DIR_NAMES: frozenset[str] = frozenset(
    {".cache", "cache", "downloads", "scans", "ocr"}
)
FORBIDDEN_EXTENSIONS: tuple[str, ...] = (
    ".pdf",
    ".djvu",
    ".sqlite",
    ".sqlite3",
    ".db",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".tif",
    ".tiff",
    ".zip",
    ".tar",
    ".tar.gz",
    ".gz",
)
FORBIDDEN_SUFFIXES: tuple[str, ...] = ("_djvu.txt", ".ocr.txt")


class GuardError(ValueError):
    """Raised when hygiene or provenance-lock verification fails."""


def _normalize_posix(path_str: str) -> str:
    norm = path_str.replace("\\", "/").lstrip("./")
    while "//" in norm:
        norm = norm.replace("//", "/")
    return norm


def is_forbidden_path(path_str: str) -> str | None:
    """Return a violation reason if ``path_str`` is a forbidden Namdev artifact."""
    norm = _normalize_posix(path_str)
    if not norm.startswith(NAMDEV_PREFIXES):
        return None

    parts = norm.split("/")
    for seg in parts[:-1]:
        if seg.lower() in FORBIDDEN_DIR_NAMES:
            return f"forbidden directory segment '{seg}'"

    lower = norm.lower()
    for suffix in FORBIDDEN_SUFFIXES:
        if lower.endswith(suffix):
            return f"forbidden OCR/dump suffix '{suffix}'"
    for ext in FORBIDDEN_EXTENSIONS:
        if lower.endswith(ext):
            return f"forbidden binary/transient extension '{ext}'"
    return None


def scan_paths_for_forbidden(paths: Sequence[str]) -> list[tuple[str, str]]:
    """Return ``(path, reason)`` pairs for all forbidden Namdev paths."""
    violations: list[tuple[str, str]] = []
    seen: set[str] = set()
    for raw in paths:
        norm = _normalize_posix(raw)
        if not norm or norm in seen:
            continue
        seen.add(norm)
        reason = is_forbidden_path(norm)
        if reason is not None:
            violations.append((norm, reason))
    return violations


def collect_git_paths(repo_root: Path = ROOT) -> list[str]:
    """Collect tracked, staged, and non-ignored working-tree paths from git."""
    paths: list[str] = []
    tracked = subprocess.check_output(
        ["git", "-C", str(repo_root), "ls-files"], text=True
    ).splitlines()
    paths.extend(tracked)

    staged = subprocess.check_output(
        ["git", "-C", str(repo_root), "diff", "--cached", "--name-only"], text=True
    ).splitlines()
    paths.extend(staged)

    status = subprocess.check_output(
        ["git", "-C", str(repo_root), "status", "--porcelain"], text=True
    ).splitlines()
    for line in status:
        if len(line) < 4:
            continue
        entry = line[3:]
        if " -> " in entry:
            entry = entry.split(" -> ", 1)[1]
        paths.append(entry.strip().strip('"'))
    return paths


def check_git_hygiene(repo_root: Path = ROOT) -> list[tuple[str, str]]:
    """Check tracked, staged, and non-ignored working-tree files for violations."""
    return scan_paths_for_forbidden(collect_git_paths(repo_root))


def file_digests(path: Path) -> dict[str, Any]:
    """Compute exact byte size, SHA-256, and SHA-1 for ``path``."""
    raw = Path(path).read_bytes()
    return {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "sha1": hashlib.sha1(raw).hexdigest(),
    }


def load_provenance_manifest(
    manifest_path: Path = DEFAULT_PROVENANCE_PATH,
    *,
    require_locked: bool = False,
) -> dict[str, Any]:
    """Load and schema-validate ``provenance_manifest.json``."""
    target = Path(manifest_path)
    if not target.is_file():
        raise GuardError(f"missing provenance manifest: {target}")
    try:
        manifest = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GuardError(f"failed to parse provenance manifest {target}: {exc}") from exc
    errors = schema.validate_provenance_manifest(manifest, require_locked=require_locked)
    if errors:
        raise GuardError("invalid provenance manifest: " + "; ".join(errors))
    return manifest


def verify_provenance_hashes(
    manifest_path: Path = DEFAULT_PROVENANCE_PATH,
    *,
    require_locked: bool = False,
    allow_missing_ephemeral: bool = False,
) -> dict[str, Any]:
    """Verify every snapshot entry in ``provenance_manifest.json`` against disk."""
    manifest = load_provenance_manifest(manifest_path, require_locked=require_locked)
    checked = 0
    passed = 0
    missing_ephemeral: list[str] = []
    errors: list[str] = []

    for entry in manifest["sources"]:
        checked += 1
        eid = entry["id"]
        lp = Path(entry["local_snapshot_path"])
        if not lp.is_file():
            if allow_missing_ephemeral and entry["ephemeral"] is True:
                missing_ephemeral.append(eid)
                continue
            errors.append(f"{eid}: snapshot missing at {lp}")
            continue

        actual = file_digests(lp)
        if actual["bytes"] != entry["bytes"]:
            errors.append(
                f"{eid}: byte size mismatch ({actual['bytes']} != {entry['bytes']})"
            )
            continue
        if actual["sha256"] != entry["sha256"]:
            errors.append(
                f"{eid}: sha256 mismatch ({actual['sha256']} != {entry['sha256']})"
            )
            continue
        if actual["sha1"] != entry["sha1"]:
            errors.append(
                f"{eid}: sha1 mismatch ({actual['sha1']} != {entry['sha1']})"
            )
            continue
        passed += 1

    return {
        "checked": checked,
        "passed": passed,
        "missing_ephemeral": missing_ephemeral,
        "errors": errors,
    }


def verify_record_source_hashes(
    records: Sequence[Mapping[str, Any]],
    manifest: Mapping[str, Any],
    *,
    require_locked: bool = False,
) -> list[str]:
    """Verify each record's ``source_sha256`` resolves to an allowed manifest entry."""
    by_hash: dict[str, list[Mapping[str, Any]]] = {}
    for entry in manifest.get("sources") or []:
        if not isinstance(entry, Mapping):
            continue
        digest = entry.get("sha256")
        if isinstance(digest, str):
            by_hash.setdefault(digest, []).append(entry)

    errors: list[str] = []
    for idx, rec in enumerate(records):
        rid = str(rec.get("uid") or rec.get("composition_id") or f"records[{idx}]")
        digest = rec.get("source_sha256")
        fam = rec.get("source_family")
        if not isinstance(digest, str) or digest not in by_hash:
            errors.append(f"{rid}: source_sha256 {digest!r} not found in provenance manifest")
            continue

        matches = by_hash[digest]
        fam_matches = [
            e
            for e in matches
            if e.get("source_family") == fam
            or fam in (e.get("secondary_source_families") or [])
        ]
        if not fam_matches:
            errors.append(
                f"{rid}: source_sha256 {digest[:12]}... does not match source_family {fam!r}"
            )
            continue

        allowed = [
            e
            for e in fam_matches
            if e.get("disposition") not in schema.DISALLOWED_IMPORT_DISPOSITIONS
            and (not require_locked or e.get("lock_status") == "locked")
        ]
        if not allowed:
            dispositions = [e.get("disposition") for e in fam_matches]
            lock_states = [e.get("lock_status") for e in fam_matches]
            errors.append(
                f"{rid}: source_sha256 {digest[:12]}... is not importable "
                f"(dispositions={dispositions}, lock_status={lock_states}, require_locked={require_locked})"
            )
    return errors


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check Namdev artifact hygiene and provenance snapshot hashes."
    )
    parser.add_argument(
        "--hygiene",
        action="store_true",
        help="Scan git tracked, staged, and non-ignored working-tree paths for forbidden artifacts",
    )
    parser.add_argument(
        "--provenance",
        action="store_true",
        help="Validate provenance_manifest.json and verify local snapshot hashes",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_PROVENANCE_PATH,
        help="Path to provenance_manifest.json",
    )
    parser.add_argument(
        "--require-locked",
        action="store_true",
        help="Fail if any provenance entry is not lock_status='locked'",
    )
    parser.add_argument(
        "--allow-missing-ephemeral",
        action="store_true",
        help="Allow ephemeral probe snapshots to be absent on disk",
    )
    args = parser.parse_args(argv)

    if not args.hygiene and not args.provenance:
        args.hygiene = True
        args.provenance = True

    failed = False
    if args.hygiene:
        violations = check_git_hygiene(ROOT)
        if violations:
            failed = True
            for path, reason in violations:
                print(f"HYGIENE ERROR: {path}: {reason}", file=sys.stderr)
        else:
            print("Hygiene check: PASS (0 forbidden Namdev artifacts)")

    if args.provenance:
        try:
            report = verify_provenance_hashes(
                args.manifest,
                require_locked=args.require_locked,
                allow_missing_ephemeral=args.allow_missing_ephemeral,
            )
        except GuardError as exc:
            print(f"PROVENANCE ERROR: {exc}", file=sys.stderr)
            return 1
        if report["errors"]:
            failed = True
            for err in report["errors"]:
                print(f"PROVENANCE ERROR: {err}", file=sys.stderr)
        else:
            miss = len(report["missing_ephemeral"])
            suffix = f", missing_ephemeral={miss}" if miss else ""
            print(
                f"Provenance check: PASS ({report['passed']}/{report['checked']} verified{suffix})"
            )

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
