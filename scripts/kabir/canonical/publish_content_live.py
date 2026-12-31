# -*- coding: utf-8 -*-
"""Deterministic Phase 5.2 live Markdown volume publisher for Kabir Option A.

Reads the reviewed canonical build through the Phase 4.3 staged content
publisher and publishes the accepted staged bytes verbatim to the live reader
volumes under ``content/kabir/``:

* ``content/kabir/Sant_Kabir_Shabad_Trilingual.md``
* ``content/kabir/Sant_Kabir_Salok_Trilingual.md``
* ``content/kabir/Sant_Kabir_Dohe_Trilingual.md``
* ``content/kabir/Sant_Kabir_Ramaini_Trilingual.md``
* ``content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md``
* ``content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md``

Before writing, the staged files and report on disk are checked against the
deterministic rebuild so only reviewed canonical output can reach the live
reader. Live files are byte-identical to the accepted staged files and reruns
are idempotent. Live Markdown anchors, TOC links, and footnotes are also
verified against the canonical dataset.

Usage:
    python3 -m scripts.kabir.canonical.publish_content_live
    python3 -m scripts.kabir.canonical.publish_content_live --check
    python3 scripts/kabir/canonical/publish_content_live.py --check
"""

from __future__ import annotations

import copy
import hashlib
import sys
from pathlib import Path, PurePosixPath
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import (  # noqa: E402
    publish_content_stage as STAGE,
    verify_canonical as VERIFY,
)

LIVE_ROOT = ROOT / "content"
LIVE_CONTENT_DIR = LIVE_ROOT / "kabir"


class ContentLiveError(ValueError):
    """Raised when live Markdown publication or freshness verification fails."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ContentLiveError(message)


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _validate_relative_path(relative: str) -> PurePosixPath:
    _require(
        isinstance(relative, str) and bool(relative),
        "staged content relative path must be non-empty text",
    )
    posix = PurePosixPath(relative)
    _require(
        posix.parts[:2] == ("content", "kabir")
        and len(posix.parts) == 3
        and posix.suffix == ".md"
        and ".." not in posix.parts,
        f"unsafe staged content path {relative!r}",
    )
    return posix


def _validate_bundle_files(bundle: Mapping[str, Any]) -> Mapping[str, str]:
    files = bundle.get("files")
    report = bundle.get("report")
    _require(
        isinstance(report, Mapping),
        "staged content report must be an object",
    )
    volumes = report.get("volumes")
    _require(
        isinstance(volumes, list) and bool(volumes),
        "staged content report volumes must be a non-empty list",
    )
    expected: set[str] = set()
    for volume in volumes:
        _require(
            isinstance(volume, Mapping)
            and isinstance(volume.get("file"), str),
            "staged content report volume missing file path",
        )
        expected.add(volume["file"])
    _require(
        isinstance(files, Mapping),
        "staged content files must be an object",
    )
    _require(
        set(files) == expected,
        "staged content files must match the staged content report volumes",
    )
    for relative in files:
        _validate_relative_path(relative)
        _require(
            isinstance(files[relative], str) and bool(files[relative]),
            f"staged content file {relative!r} must be non-empty text",
        )
    return files


def _verify_stage_matches_bundle(bundle: Mapping[str, Any]) -> None:
    files = _validate_bundle_files(bundle)
    for relative, expected in files.items():
        path = STAGE.STAGE_ROOT / relative
        _require(
            path.is_file(),
            f"missing staged content artifact before live publish: {path}",
        )
        try:
            existing = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise ContentLiveError(
                f"cannot read staged content artifact {path}: {exc}"
            ) from exc
        _require(
            existing == expected,
            "stale or modified staged content artifact before live publish: "
            f"{path}",
        )
    report_path = STAGE.REPORT_PATH
    _require(
        report_path.is_file(),
        f"missing staged content report before live publish: {report_path}",
    )
    try:
        report_text = report_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ContentLiveError(
            f"cannot read staged content report {report_path}: {exc}"
        ) from exc
    _require(
        report_text == STAGE.serialize_report(bundle["report"]),
        "stale or modified staged content report before live publish: "
        f"{report_path}",
    )


def build_live_bundle(
    document: Mapping[str, Any] | None = None,
    *,
    verify_stage: bool = True,
) -> dict[str, Any]:
    """Build the deterministic staged content bundle and verify disk parity."""
    if document is None:
        document = STAGE.load_canonical()
    try:
        bundle = STAGE.build_content_bundle(document)
    except STAGE.ContentStageError as exc:
        raise ContentLiveError(str(exc)) from exc
    _require(
        isinstance(bundle, dict)
        and set(bundle) >= {"files", "report", "info"},
        "staged content bundle contract invalid",
    )
    report = bundle["report"]
    _require(
        isinstance(report, Mapping)
        and report.get("checks")
        == {key: True for key in STAGE.CHECK_KEYS},
        "staged content report checks must all pass",
    )
    _validate_bundle_files(bundle)
    if verify_stage:
        _verify_stage_matches_bundle(bundle)
    result = dict(bundle)
    result["document"] = document
    return result


def _validate_live_directory(live_dir: Path) -> None:
    resolved = live_dir.resolve()
    forbidden = {
        ROOT.resolve(),
        LIVE_ROOT.resolve(),
        STAGE.STAGE_ROOT.resolve(),
        STAGE.CONTENT_STAGE_DIR.resolve(),
    }
    _require(
        resolved not in forbidden,
        "live content directory must not be the repository root, content "
        "root, staged root, or staged content directory",
    )


def _live_paths(
    destination: Path, files: Mapping[str, str]
) -> dict[str, Path]:
    return {
        relative: destination / PurePosixPath(relative).name
        for relative in files
    }


def _validate_live_file_set(
    destination: Path, files: Mapping[str, str]
) -> None:
    expected = {
        PurePosixPath(relative).name for relative in files
    }
    existing = {
        path.name
        for path in destination.glob("*.md")
        if path.is_file()
    }
    _require(
        existing == expected,
        "live content volume file set mismatch: "
        f"expected {sorted(expected)}, found {sorted(existing)}",
    )


def _build_live_report(
    bundle: Mapping[str, Any],
    live_dir: Path,
    files: Mapping[str, str],
    markdown_report: Mapping[str, Any],
) -> dict[str, Any]:
    stage_report = bundle["report"]
    genre_by_relative: dict[str, str] = {}
    for volume in stage_report["volumes"]:
        genre_by_relative[volume["file"]] = volume["genre"]
    outputs: dict[str, dict[str, Any]] = {}
    for relative in files:
        genre = genre_by_relative.get(relative)
        _require(
            isinstance(genre, str) and bool(genre),
            f"staged volume metadata missing genre for {relative!r}",
        )
        target = live_dir / PurePosixPath(relative).name
        outputs[genre] = {
            "path": _display_path(target),
            "sha256": _sha256_text(files[relative]),
            "bytes": len(files[relative].encode("utf-8")),
        }
    return {
        "live_dir": _display_path(live_dir),
        "stage_dir": stage_report["stage_dir"],
        "source": copy.deepcopy(stage_report["source"]),
        "outputs": outputs,
        "totals": copy.deepcopy(stage_report["totals"]),
        "markdown": copy.deepcopy(dict(markdown_report)),
        "checks": {
            **{key: True for key in STAGE.CHECK_KEYS},
            "stage_artifacts_fresh": True,
            "live_matches_staged_canonical_build": True,
            "live_markdown_anchors_toc_footnotes_resolve": True,
        },
    }


def write_live_content(
    bundle: Mapping[str, Any] | None = None,
    *,
    live_dir: Path | None = None,
) -> dict[str, Path]:
    """Write accepted staged Markdown bytes to the live content directory."""
    if bundle is None:
        bundle = build_live_bundle()
    files = _validate_bundle_files(bundle)
    destination = LIVE_CONTENT_DIR if live_dir is None else Path(live_dir)
    _validate_live_directory(destination)
    destination.mkdir(parents=True, exist_ok=True)
    written: dict[str, Path] = {}
    for relative, text in files.items():
        path = destination / PurePosixPath(relative).name
        path.write_bytes(text.encode("utf-8"))
        written[relative] = path
    return written


def check_live_content(
    document: Mapping[str, Any] | None = None,
    *,
    live_dir: Path | None = None,
) -> dict[str, Any]:
    """Assert live Markdown files match the canonical rebuild and links."""
    bundle = build_live_bundle(document)
    files = _validate_bundle_files(bundle)
    destination = LIVE_CONTENT_DIR if live_dir is None else Path(live_dir)
    _validate_live_directory(destination)
    _validate_live_file_set(destination, files)
    live_paths = _live_paths(destination, files)
    for relative, expected in files.items():
        path = live_paths[relative]
        if not path.is_file():
            raise ContentLiveError(f"missing live content file: {path}")
        try:
            existing = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise ContentLiveError(
                f"cannot read live content file {path}: {exc}"
            ) from exc
        _require(
            existing == expected,
            f"stale or modified live content file: {path} "
            "(does not match deterministic canonical rebuild)",
        )
    try:
        markdown_report = VERIFY.verify_staged_markdown_links(
            bundle.get("document"), destination
        )
    except (
        VERIFY.CanonicalVerificationError,
        OSError,
        ValueError,
    ) as exc:
        raise ContentLiveError(
            f"live Markdown anchor/link verification failed: {exc}"
        ) from exc
    return _build_live_report(
        bundle, destination, files, markdown_report
    )


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.publish_content_live "
            "[--check]",
            file=sys.stderr,
        )
        return 2
    try:
        if check:
            report = check_live_content()
        else:
            bundle = build_live_bundle()
            write_live_content(bundle)
            report = check_live_content()
    except (ContentLiveError, OSError, ValueError) as exc:
        print(f"Content live: FAIL ({exc})", file=sys.stderr)
        return 1
    totals = report["totals"]
    markdown = report["markdown"]["totals"]
    print(
        "Content live: PASS"
        + (" --check" if check else "")
        + f" ({totals['volumes']} volumes; {totals['works']} works; "
        f"{totals['compositions']} compositions; "
        f"{totals['main_lines']} main lines; {totals['notes']} notes; "
        f"{totals['variants']} variants; "
        f"{totals['attributions']} attribution footnotes; "
        f"{markdown['anchors']} anchors; "
        f"{markdown['toc_links']} TOC links; "
        f"{markdown['footnote_references']} footnotes) -> "
        f"{LIVE_CONTENT_DIR}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
