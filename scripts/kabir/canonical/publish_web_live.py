# -*- coding: utf-8 -*-
"""Deterministic Phase 5.1 live web data/manifest publisher for Kabir Option A.

Reads the reviewed canonical build through the Phase 4.2 staged web publisher
and publishes the accepted staged bytes verbatim to the live reader files:

* ``data/kabir/kabir_data.json``
* ``data/kabir/kabir_data.js``
* ``data/kabir/kabir_manifest.js``

Before writing, the staged files and report on disk are checked against the
deterministic rebuild so only reviewed canonical output can reach the live
reader. The live files are byte-identical to the accepted staged files and
reruns are idempotent.

Usage:
    python3 -m scripts.kabir.canonical.publish_web_live
    python3 -m scripts.kabir.canonical.publish_web_live --check
    python3 scripts/kabir/canonical/publish_web_live.py --check
"""

from __future__ import annotations

import copy
import hashlib
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import publish_web_stage as STAGE  # noqa: E402

LIVE_DATA_DIR = ROOT / "data" / "kabir"
LIVE_FILE_NAMES = (
    "kabir_data.json",
    "kabir_data.js",
    "kabir_manifest.js",
)
STAGED_FILE_NAMES = LIVE_FILE_NAMES + ("web_stage_report.json",)


class WebLiveError(ValueError):
    """Raised when live web publication or freshness verification fails."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise WebLiveError(message)


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _verify_stage_matches_bundle(bundle: Mapping[str, Any]) -> None:
    files = bundle["files"]
    for filename in STAGED_FILE_NAMES:
        if filename == "web_stage_report.json":
            path = STAGE.REPORT_PATH
        else:
            path = STAGE.STAGE_DIR / filename
        _require(
            path.is_file(),
            f"missing staged artifact before live publish: {path}",
        )
        try:
            existing = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise WebLiveError(
                f"cannot read staged artifact {path}: {exc}"
            ) from exc
        _require(
            existing == files[filename],
            f"stale or modified staged artifact before live publish: {path}",
        )


def build_live_bundle(
    document: Mapping[str, Any] | None = None,
    *,
    verify_stage: bool = True,
) -> dict[str, Any]:
    """Build the deterministic staged bundle and verify staged disk parity."""
    try:
        bundle = STAGE.build_stage_bundle(document)
    except STAGE.WebStageError as exc:
        raise WebLiveError(str(exc)) from exc
    _require(
        isinstance(bundle, dict)
        and set(bundle) >= {"data", "manifest", "report", "files"},
        "staged bundle contract invalid",
    )
    report = bundle["report"]
    _require(
        isinstance(report, Mapping)
        and report.get("checks") == {
            key: True for key in STAGE.CHECK_KEYS
        },
        "staged web report checks must all pass",
    )
    if verify_stage:
        _verify_stage_matches_bundle(bundle)
    return bundle


def _validate_live_directory(live_dir: Path) -> None:
    resolved = live_dir.resolve()
    _require(
        resolved != ROOT.resolve(),
        "live publication directory must not be the repository root",
    )
    _require(
        resolved != STAGE.STAGE_DIR.resolve(),
        "live publication directory must not be the staged directory",
    )


def _validate_bundle_files(bundle: Mapping[str, Any]) -> Mapping[str, str]:
    files = bundle.get("files")
    _require(
        isinstance(files, Mapping),
        "staged bundle files must be an object",
    )
    _require(
        set(files) == set(STAGED_FILE_NAMES),
        "staged bundle files key set mismatch",
    )
    for filename in STAGED_FILE_NAMES:
        _require(
            isinstance(files[filename], str) and bool(files[filename]),
            f"staged bundle file {filename!r} must be non-empty text",
        )
    return files


def _build_live_report(
    bundle: Mapping[str, Any],
    live_dir: Path,
    files: Mapping[str, str],
) -> dict[str, Any]:
    outputs = {}
    for filename in LIVE_FILE_NAMES:
        text = files[filename]
        outputs[filename] = {
            "path": _display_path(live_dir / filename),
            "sha256": _sha256_text(text),
            "bytes": len(text.encode("utf-8")),
        }
    report = bundle["report"]
    return {
        "live_dir": _display_path(live_dir),
        "stage_dir": report["stage_dir"],
        "source": copy.deepcopy(report["source"]),
        "outputs": outputs,
        "totals": copy.deepcopy(report["totals"]),
        "checks": {
            **{key: True for key in STAGE.CHECK_KEYS},
            "stage_artifacts_fresh": True,
            "live_matches_staged_canonical_build": True,
        },
    }


def write_live_web(
    bundle: Mapping[str, Any] | None = None,
    *,
    live_dir: Path | None = None,
) -> dict[str, Path]:
    """Write accepted staged web bytes to the live data directory."""
    if bundle is None:
        bundle = build_live_bundle()
    files = _validate_bundle_files(bundle)
    destination = LIVE_DATA_DIR if live_dir is None else Path(live_dir)
    _validate_live_directory(destination)
    destination.mkdir(parents=True, exist_ok=True)
    written: dict[str, Path] = {}
    for filename in LIVE_FILE_NAMES:
        path = destination / filename
        path.write_bytes(files[filename].encode("utf-8"))
        written[filename] = path
    return written


def check_live_web(
    document: Mapping[str, Any] | None = None,
    *,
    live_dir: Path | None = None,
) -> dict[str, Any]:
    """Assert the live files are byte-identical to the canonical rebuild."""
    bundle = build_live_bundle(document)
    files = _validate_bundle_files(bundle)
    destination = LIVE_DATA_DIR if live_dir is None else Path(live_dir)
    _validate_live_directory(destination)
    for filename in LIVE_FILE_NAMES:
        path = destination / filename
        if not path.is_file():
            raise WebLiveError(f"missing live file: {path}")
        try:
            existing = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise WebLiveError(f"cannot read live file {path}: {exc}") from exc
        _require(
            existing == files[filename],
            f"stale or modified live file: {path} "
            "(does not match deterministic canonical rebuild)",
        )
    return _build_live_report(bundle, destination, files)


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.publish_web_live "
            "[--check]",
            file=sys.stderr,
        )
        return 2
    try:
        if check:
            report = check_live_web()
        else:
            bundle = build_live_bundle()
            write_live_web(bundle)
            report = check_live_web()
    except (WebLiveError, OSError, ValueError) as exc:
        print(f"Web live: FAIL ({exc})", file=sys.stderr)
        return 1
    totals = report["totals"]
    print(
        "Web live: PASS"
        + (" --check" if check else "")
        + f" ({totals['works']} works; {totals['compositions']} compositions; "
        f"{totals['main_lines']} main lines; {totals['notes']} notes; "
        f"{totals['variants']} variants; JS/JSON parity; manifest/data UID "
        f"parity; matches staged canonical build) -> {LIVE_DATA_DIR}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
