# -*- coding: utf-8 -*-
"""Backward-compatible entry point for canonical Granthavali curation.

The legacy builder that generated the hand-authored
``scripts/kabir/kabir_granthavali_data.py`` module (with stale 8-Ramaini,
935-sakhi, and 17-raag/407-pad counts) has been retired for canonical Option A
work.  This wrapper delegates to the deterministic canonical pad, sakhi, and
Ramaini curators in canonical order.  It writes only the curated artifacts
under ``data/kabir/canonical/curated/`` and never modifies live data/content.

Usage:
    python3 scripts/kabir/build_granthavali_dataset.py [--check]
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import (  # noqa: E402
    curate_pads,
    curate_ramainis,
    curate_sakhis,
)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    for module in (curate_pads, curate_sakhis, curate_ramainis):
        code = module.main(args)
        if code:
            return code
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
