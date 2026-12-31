# -*- coding: utf-8 -*-
"""DEPRECATED: legacy translation-alignment writer (disabled).

The old helper aligned translations and could overwrite the live
``data/kabir/kabir_data.json`` in place.  That legacy path is retired for
canonical Option A work and this stub refuses to run.  Translation content
is curated deterministically through ``scripts/kabir/canonical/curate_*.py``.
"""

import sys


def main() -> int:
    print(
        "DEPRECATED: align_kabir_translations.py is disabled; it targeted "
        "the retired live data/kabir/kabir_data.json workflow.",
        file=sys.stderr,
    )
    print(
        "Use the canonical curate_* modules and their --check gates instead.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
