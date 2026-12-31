# -*- coding: utf-8 -*-
"""Backward-compatible entry point for the Phase 4.3 staged Kabir compiler.

The legacy compiler that rewrote ``content/kabir/*.md`` directly from the
published legacy dataset has been retired for canonical Option A work.  This
wrapper delegates to the deterministic canonical content-stage publisher,
which writes only under ``data/kabir/canonical/staged/content/kabir/`` and
never modifies live ``content/kabir/`` files.

Usage:
    python3 scripts/kabir/06_compile_kabir_markdown.py [--check]
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical.publish_content_stage import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
