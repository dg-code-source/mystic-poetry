# -*- coding: utf-8 -*-
"""DEPRECATED: legacy in-place Kabir translation rebuilder (disabled).

The old script repaired/realigned glosses and translations and then
overwrote the live ``data/kabir/kabir_data.json`` in place using stale
legacy counts.  That path is retired for canonical Option A work and this
stub refuses to run rather than risk corrupting live published data.

Use the deterministic canonical pipeline instead::

    python3 scripts/kabir/canonical/curate_shabads.py [--check]
    python3 scripts/kabir/canonical/curate_saloks.py [--check]
    python3 scripts/kabir/canonical/curate_pads.py [--check]
    python3 scripts/kabir/canonical/curate_sakhis.py [--check]
    python3 scripts/kabir/canonical/curate_ramainis.py [--check]
    python3 scripts/kabir/canonical/curate_dohas.py [--check]
    python3 scripts/kabir/canonical/audit_content_gaps.py --check
    python3 scripts/kabir/canonical/build_canonical.py [--check]

Publishing live reader files is a separate, reviewed step through
``scripts/kabir/canonical/publish_web_live.py`` and
``scripts/kabir/canonical/publish_content_live.py``.
"""

import sys


def main() -> int:
    print(
        "DEPRECATED: 04_build_kabir_translations.py is disabled; it used "
        "to overwrite data/kabir/kabir_data.json in place.",
        file=sys.stderr,
    )
    print(
        "Use the canonical curate_* / audit_content_gaps / build_canonical "
        "commands under scripts/kabir/canonical/ instead.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
