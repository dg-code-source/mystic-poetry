# -*- coding: utf-8 -*-
"""Explicit Phase 0 gap assertions against the legacy 562-work publication.

These tests intentionally fail on the legacy parser output. They are marked
expectedFailure so the Phase 0 suite stays green; when Phase 5 publishes the
canonical dataset they will become unexpected successes and must be promoted to
normal assertions (or replaced by canonical-build tests).
"""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import schema  # noqa: E402

DATA_PATH = ROOT / "data" / "kabir" / "kabir_data.json"


class PendingLegacyTargetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        cls.items = list(cls.data.values()) if isinstance(cls.data, dict) else cls.data

    @unittest.expectedFailure
    def test_published_shabad_count_reaches_150(self):
        shabads = [item for item in self.items if item.get("genre") == "shabad"]
        self.assertEqual(len(shabads), schema.TARGET_SGGS_SHABAD_COUNT)

    @unittest.expectedFailure
    def test_published_ramainis_are_clean_seven_without_suho(self):
        ramainis = [item for item in self.items if item.get("genre") == "ramaini"]
        self.assertEqual(len(ramainis), schema.TARGET_GV_RAMAINI_COUNT)
        for item in ramainis:
            self.assertNotIn("सूहौ", item.get("title", ""))

    @unittest.expectedFailure
    def test_published_works_carry_canonical_scope(self):
        for item in self.items:
            self.assertIn(item.get("scope"), schema.SCOPES)


if __name__ == "__main__":
    unittest.main()
