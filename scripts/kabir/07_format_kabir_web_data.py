# -*- coding: utf-8 -*-
"""Backward-compatible entry point for canonical Kabir web staging.

The legacy formatter that converted the old dataset into live
``data/kabir/kabir_data.json``, ``kabir_data.js``, and
``kabir_manifest.js`` files has been retired for canonical Option A work.
This wrapper delegates to the deterministic staged web publisher, which
reads the canonical dataset and writes the staged reader files and parity
report under ``data/kabir/canonical/staged/`` (plus ``web_stage_report.json``).
It never modifies live ``data/kabir/`` files.

Usage:
    python3 scripts/kabir/07_format_kabir_web_data.py [--check]
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical.publish_web_stage import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
