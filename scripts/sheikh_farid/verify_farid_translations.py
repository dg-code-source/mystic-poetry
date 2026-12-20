# -*- coding: utf-8 -*-
"""Baba Sheikh Farid quality verification.

Legacy entry point retained for compatibility. It now delegates to the shared
whole-site quality gate (scripts/audit_all_translations.py) instead of using
partial presence-only checks that could report false confidence.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for candidate in (BASE_DIR, os.path.join(BASE_DIR, "scripts")):
    if candidate not in sys.path:
        sys.path.insert(0, candidate)

from audit_all_translations import main as run_translation_audit


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    print("Baba Sheikh Farid: delegating to scripts/audit_all_translations.py")
    argv = ["--summary", *["--poet", "sheikh_farid"]]
    return run_translation_audit(argv)


if __name__ == "__main__":
    sys.exit(main())
