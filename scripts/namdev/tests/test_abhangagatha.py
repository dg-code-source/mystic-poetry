#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unicode/orthography normalization, dedup, and determinism tests for Abhangagatha."""

from __future__ import annotations

import difflib
import hashlib
import json
import re
import sys
import unicodedata
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import audit_guard as ag  # noqa: E402
import parse_abhangagatha as pa  # noqa: E402
import schema as sc  # noqa: E402

ROOT = NAMDEV_DIR.parents[1]
RAW_PATH = ROOT / "data" / "namdev" / "raw" / "abhangagatha.json"


def _load_fixture() -> dict[str, object]:
    return json.loads((FIXTURES_DIR / "abhangagatha_qa_fixture.json").read_text(encoding="utf-8"))


class AbhangagathaTests(unittest.TestCase):
    def test_synthetic_extraction_and_normalization_rules(self) -> None:
        fx = _load_fixture()
        entries = pa.extract_abhang_entries(fx["synthetic_wikitext"])
        self.assertEqual([n for n, _, _ in entries], [1, 2, 3, 4])
        self.assertIn("missing_number_period", entries[0][2])
        self.assertIn("joined_wrapped_line", entries[1][2])
        self.assertIn("split_embedded_entry", entries[2][2])
        self.assertIn("split_embedded_entry", entries[3][2])

        counts: dict[str, int] = {}
        normed_1 = pa._normalize_text(entries[0][1], counts)
        self.assertIn("दुःख", normed_1)
        normed_2 = pa._normalize_text(entries[1][1], counts)
        self.assertIn("\u200c", normed_2)  # ZWNJ preserved
        normed_4 = pa._normalize_text(entries[3][1], counts)
        self.assertIn("प्रातःकाळी", normed_4)
        self.assertNotIn("\u200e", normed_4)  # LRM stripped
        self.assertEqual(counts["ascii_colon_to_visarga_u0903"], 2)
        self.assertEqual(counts["strip_lrm_u200e"], 1)

        with self.assertRaisesRegex(RuntimeError, "markup/HTML leaked"):
            pa.extract_abhang_entries(fx["leaking_wikitext"])

    def test_live_abhangagatha_schema_lock_and_counts(self) -> None:
        fx = _load_fixture()
        doc = json.loads(RAW_PATH.read_text(encoding="utf-8"))
        self.assertEqual(doc["counts"], fx["expected_counts"])
        self.assertEqual(doc["truncated_ids"], fx["expected_truncated_ids"])
        self.assertTrue(doc["partial_witness"])
        self.assertEqual(
            doc["normalization_log"]["rules"]["ascii_colon_to_visarga_u0903"],
            fx["expected_visarga_normalizations"],
        )

        recs = doc["records"]
        self.assertEqual(len(recs), 100)
        manifest = ag.load_provenance_manifest(ag.DEFAULT_PROVENANCE_PATH)
        self.assertEqual(ag.verify_record_source_hashes(recs, manifest, require_locked=True), [])

        zwnj_total = 0
        allowed_non_dev = {" ", "(", ")", "-", ".", "\u200c"}
        for idx, rec in enumerate(recs, 1):
            self.assertEqual(sc.validate_raw_record(rec), [], rec["uid"])
            self.assertEqual(rec["uid"], f"namdev_abhang_{idx}")
            self.assertEqual(rec["id"], idx)
            self.assertEqual(rec["source_number"], idx)
            self.assertTrue(rec["lines"])
            self.assertEqual(rec["refrain"], rec["lines"][0])
            for lidx, line in enumerate(rec["lines"]):
                self.assertEqual(line, unicodedata.normalize("NFC", line))
                self.assertEqual(line, line.strip())
                self.assertNotIn("  ", line)
                self.assertNotIn("\u200e", line)
                self.assertIsNone(pa.TEMPLATE_LEAK_RE.search(line))
                # Ensure no merged stanza markers remain on a single line.
                ms = list(re.finditer(r"[॥।]\s*[०-९]+\s*[॥।]", line))
                self.assertFalse(
                    len(ms) > 1 or (ms and ms[0].end() < len(line.rstrip())),
                    f"merged stanza in {rec['uid']}[{lidx}]: {line}",
                )
                for ch in line:
                    if ch == "\u200c":
                        zwnj_total += 1
                    self.assertTrue(
                        ch in allowed_non_dev or ("\u0900" <= ch <= "\u097f"),
                        f"unexpected char U+{ord(ch):04X} in {rec['uid']}[{lidx}]",
                    )
        self.assertEqual(zwnj_total, fx["expected_zwnj_count"])

        # Short-E U+090E instances preserved verbatim (never guessed silently).
        by_uid = {r["uid"]: r for r in recs}
        for spec in fx["short_e_preserved"]:
            self.assertIn(spec["word_hint"], by_uid[spec["uid"]]["lines"][spec["line_index"]])
        self.assertTrue(by_uid["namdev_abhang_82"]["truncated"])
        self.assertFalse(by_uid["namdev_abhang_82"]["signature_present"])

    def test_no_internal_abhangagatha_duplication(self) -> None:
        recs = json.loads(RAW_PATH.read_text(encoding="utf-8"))["records"]
        self.assertEqual(len({r["uid"] for r in recs}), 100)
        self.assertEqual(len({r["refrain"] for r in recs}), 100)
        norm = [re.sub(r"[॥।०-९\s]+", "", " ".join(r["lines"])) for r in recs]
        self.assertEqual(len(set(norm)), 100)
        for i in range(len(norm)):
            for j in range(i + 1, len(norm)):
                ratio = difflib.SequenceMatcher(None, norm[i], norm[j]).ratio()
                self.assertLess(
                    ratio,
                    0.50,
                    f"near-duplicate abhangs: {recs[i]['uid']} vs {recs[j]['uid']} ({ratio:.3f})",
                )

    def test_deterministic_regeneration_hash(self) -> None:
        regen = (
            json.dumps(pa.build_raw_abhangagatha_document(normalize=True), ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(regen).hexdigest(),
            hashlib.sha256(RAW_PATH.read_bytes()).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
