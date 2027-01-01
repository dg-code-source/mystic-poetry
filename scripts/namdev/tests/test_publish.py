# -*- coding: utf-8 -*-
"""Tests for deterministic Namdev publisher (Phase 7.1)."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS_DIR = HERE.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
import publish  # noqa: E402

ROOT = SCRIPTS_DIR.parents[1]


class TestNamdevPublish(unittest.TestCase):
    def test_deterministic_bundle_and_parity(self) -> None:
        meta1, out1 = publish.build_bundle(ROOT)
        meta2, out2 = publish.build_bundle(ROOT)

        self.assertEqual(meta1["works"], 331)
        self.assertEqual(meta1["lines"], 2465)
        self.assertEqual(len(out1), 6)
        self.assertEqual(out1.keys(), out2.keys())
        for path in out1:
            self.assertEqual(out1[path], out2[path], f"non-deterministic output: {path}")

        data_json = json.loads(out1[ROOT / "data/namdev/namdev_data.json"].decode("utf-8"))
        data_js_text = out1[ROOT / "data/namdev/namdev_data.js"].decode("utf-8")
        data_js = json.loads(data_js_text.split("window.NAMDEV_DATA = ", 1)[1].rstrip()[:-1])
        self.assertEqual(data_json, data_js)
        self.assertEqual(len(data_json), 331)

        manifest_js_text = out1[ROOT / "data/namdev/namdev_manifest.js"].decode("utf-8")
        manifest = json.loads(manifest_js_text.split("window.NAMDEV_MANIFEST = ", 1)[1].rstrip()[:-1])
        self.assertEqual(len(manifest), 331)
        self.assertEqual([m["uid"] for m in manifest], list(data_json.keys()))
        for m in manifest:
            if m["genre"] == "shabad":
                self.assertIn("raga", m)
                self.assertIn("ang", m)
            self.assertEqual(m["composition_count"], 1)
            self.assertEqual(m["supplemental"], False)

    def test_markdown_anchors_and_zero_placeholder_markers(self) -> None:
        _, outputs = publish.build_bundle(ROOT)
        data_json = json.loads(outputs[ROOT / "data/namdev/namdev_data.json"].decode("utf-8"))
        combined_md = "\n".join(
            outputs[ROOT / "content/namdev" / spec["filename"]].decode("utf-8")
            for spec in publish.VOLUME_SPECS
        )
        for uid, rec in data_json.items():
            anchor = f'<a name="{rec["genre"]}-{rec["id"]}"></a>'
            self.assertIn(anchor, combined_md, f"missing anchor for {uid}")
            self.assertIn(f"`{uid}`", combined_md, f"missing uid in markdown for {uid}")
        for bad in ("संदर्भ-अर्थ", "अर्थ-बोध", "सधुक्कड़ी", "spiritual sense", "poetic term", "TODO", "TBD", "FIXME"):
            self.assertNotIn(bad, combined_md, f"forbidden string {bad!r} in generated markdown")


if __name__ == "__main__":
    unittest.main()
