# -*- coding: utf-8 -*-
"""Backward-compatible entry point for canonical Kabir source extraction.

The legacy HTML parser that wrote ``data/kabir/raw/kabir_all_raw.json`` has
been retired for canonical Option A work.  This wrapper delegates to the
deterministic canonical extractor, which reads the cached HTML sources under
``data/kabir/raw/html/`` and writes only the canonical raw collections under
``data/kabir/canonical/raw/``.  It never modifies live reader data or content.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical.extract_sources import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
