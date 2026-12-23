#!/usr/bin/env python3
"""Saami Ja Sloka verification script.

Delegates to the shared whole-site strict gate (scripts/audit_all_translations.py)
and runs Saami-specific script-purity, implosive-NFC, and gloss-pair-parity checks.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for candidate in (str(ROOT), str(ROOT / "scripts"), str(ROOT / "scripts" / "saami")):
    if candidate not in sys.path:
        sys.path.insert(0, candidate)

from audit_all_translations import main as run_translation_audit
import translit_sd_to_dev as tr

ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")
DOUBLE_MATRA_RE = re.compile(r"[\u093E-\u094C]{2}")
PAIR_RE = re.compile(r"([^\s()]+)\s*\(((?:[^()]|\([^()]*\))*)\)")
STRUCTURAL_RE = re.compile(r"^[—–-]*\s*\[[^\]]*\]\s*$")


def check_saami_invariants() -> None:
    data_js = (ROOT / "data" / "saami" / "saami_data.js").read_text(encoding="utf-8")
    data_json_raw = (ROOT / "data" / "saami" / "saami_data.json").read_text(encoding="utf-8")
    manifest_js = (ROOT / "data" / "saami" / "saami_manifest.js").read_text(encoding="utf-8")

    for label, text in (("saami_data.js", data_js), ("saami_data.json", data_json_raw), ("saami_manifest.js", manifest_js)):
        if ARABIC_RE.search(text):
            raise AssertionError(f"Perso-Arabic codepoint leaked into {label}")

    obj_json = json.loads(data_json_raw)
    m = re.search(r"window\.SAAMI_DATA\s*=\s*(\{.*\})\s*;\s*$", data_js, re.S)
    assert m, "Could not parse window.SAAMI_DATA"
    obj_js = json.loads(m.group(1))
    assert obj_js == obj_json, "JS and JSON parity mismatch"

    implosive_count = 0
    verse_lines = 0
    total_slokas = 0
    for uid, rec in obj_json.items():
        total_slokas += rec.get("sloka_count", 0)
        lines = rec["lines"]
        hi_g = rec["hindi_gloss"]
        en_g = rec["english_gloss"]
        hi_lt = rec["hindi_line_translations"]
        en_lt = rec["english_line_translations"]
        assert len(lines) == len(hi_g) == len(en_g) == len(hi_lt) == len(en_lt), uid
        for dl, hg, eg, ht, et in zip(lines, hi_g, en_g, hi_lt, en_lt):
            assert dl == unicodedata.normalize("NFC", dl), f"Not NFC in {uid}: {dl}"
            if STRUCTURAL_RE.match(dl.strip()):
                assert not hg and not eg and not ht and not et, f"Non-empty structural row in {uid}"
                continue
            assert not DOUBLE_MATRA_RE.search(dl), f"Double matra in {uid}: {dl}"
            assert not DEVA_RE.search(eg) and not DEVA_RE.search(et), f"Deva in EN in {uid}"
            hp = PAIR_RE.findall(hg)
            ep = PAIR_RE.findall(eg)
            assert len(hp) == len(ep) > 0, f"Gloss pair mismatch in {uid}: {len(hp)} vs {len(ep)} | {dl}"
            implosive_count += sum(dl.count(ch) for ch in ("ॻ", "ॼ", "ॾ", "ॿ"))
            verse_lines += 1

    # Confirm search folding works on real implosives
    assert tr.fold_implosives_for_search("ॻालह ॼाणु ॾिसु ॿिओ") == "गालह जाणु डिसु बिओ"
    print(
        f"SAAMI INVARIANTS OK: {len(obj_json)} chapters, {total_slokas} slokas, "
        f"{verse_lines} verse lines, {implosive_count} NFC Sindhi implosives, 0 Arabic"
    )


def main() -> int:
    check_saami_invariants()
    return run_translation_audit(["--poet", "saami", "--strict", "--summary"])


if __name__ == "__main__":
    raise SystemExit(main())
