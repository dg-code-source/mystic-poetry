# -*- coding: utf-8 -*-
"""DEPRECATED: legacy gloss-repair writer (disabled).

The old helper repaired flagged glosses and could overwrite the live
``data/kabir/kabir_data.json`` in place.  That legacy path is retired for
canonical Option A work and this stub refuses to run.  Gloss content is
curated deterministically through ``scripts/kabir/canonical/curate_*.py`` and
validated by ``scripts/kabir/canonical/audit_content_gaps.py``.
"""

import sys


def main() -> int:
    print(
        "DEPRECATED: repair_kabir_glosses.py is disabled; it targeted the "
        "retired live data/kabir/kabir_data.json workflow.",
        file=sys.stderr,
    )
    print(
        "Use the canonical curate_* modules and audit_content_gaps --check.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
