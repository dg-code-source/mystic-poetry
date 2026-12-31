# -*- coding: utf-8 -*-
"""Backward-compatible entry point for canonical popular-doha curation.

The legacy builder that generated the hand-authored
``scripts/kabir/kabir_doha_data.py`` module from ``dohas_21_50.py`` and
``dohas_51_84.py`` has been retired for canonical Option A work.  This
wrapper delegates to the deterministic canonical doha curator, which writes
only ``data/kabir/canonical/curated/popular_dohas.json``.

Usage:
    python3 scripts/kabir/build_dohas_dataset.py [--check]
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical.curate_dohas import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
