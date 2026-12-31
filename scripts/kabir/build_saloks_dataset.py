# -*- coding: utf-8 -*-
"""Backward-compatible entry point for canonical Kabir salok curation.

The legacy builder that generated the hand-authored
``scripts/kabir/kabir_salok_data.py`` module from ``saloks_part*.py`` has
been retired for canonical Option A work.  This wrapper delegates to the
deterministic canonical salok curator, which writes only
``data/kabir/canonical/curated/saloks.json``.

Usage:
    python3 scripts/kabir/build_saloks_dataset.py [--check]
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical.curate_saloks import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
