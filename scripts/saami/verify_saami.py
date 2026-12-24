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
    data_json_raw = (ROOT / "data" / "saami" / "saami_data.json").read_text(encoding="utf-8")
    manifest_js = (ROOT / "data" / "saami" / "saami_manifest.js").read_text(encoding="utf-8")
    chunks_dir = ROOT / "data" / "saami" / "chapters"

    for label, text in (("saami_data.json", data_json_raw), ("saami_manifest.js", manifest_js)):
        if ARABIC_RE.search(text):
            raise AssertionError(f"Perso-Arabic codepoint leaked into {label}")

    obj_json = json.loads(data_json_raw)
    assert chunks_dir.is_dir(), f"Missing chunks directory: {chunks_dir}"
    chunk_files = sorted(chunks_dir.glob("*.js"))
    assert {p.stem for p in chunk_files} == set(obj_json.keys()), (
        f"Chunk file mismatch: {sorted(p.stem for p in chunk_files)} vs {sorted(obj_json.keys())}"
    )

    obj_js = {}
    for cf in chunk_files:
        raw = cf.read_text(encoding="utf-8")
        if ARABIC_RE.search(raw):
            raise AssertionError(f"Perso-Arabic codepoint leaked into {cf.name}")
        m = re.search(r'window\.SAAMI_DATA\["([^"]+)"\]\s*=\s*(\{.*\})\s*;\s*$', raw, re.S)
        assert m, f"Could not parse chunk assignment in {cf.name}"
        assert m.group(1) == cf.stem, f"Chunk UID mismatch in {cf.name}: {m.group(1)}"
        obj_js[m.group(1)] = json.loads(m.group(2))
    assert obj_js == obj_json, "Chunked JS and JSON parity mismatch"

    m_man = re.search(r"window\.SAAMI_MANIFEST\s*=\s*(\[.*\])\s*;\s*$", manifest_js, re.S)
    assert m_man, "Could not parse window.SAAMI_MANIFEST"
    manifest_items = json.loads(m_man.group(1))
    assert len(manifest_items) == len(obj_json), "Manifest count mismatch"
    for item in manifest_items:
        expected_url = f"data/saami/chapters/{item['uid']}.js"
        assert item.get("data_url") == expected_url, f"Bad data_url for {item['uid']}: {item.get('data_url')}"
        assert (ROOT / expected_url).is_file(), f"Missing chunk file: {expected_url}"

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

    # Verify Kabir-style poetic layer in saami_corpus_source.json (or pilot_50_source.json fallback)
    corpus_path = ROOT / "data" / "saami" / "saami_corpus_source.json"
    src_path = corpus_path if corpus_path.exists() else (ROOT / "data" / "saami" / "pilot_50_source.json")
    corpus = json.loads(src_path.read_text(encoding="utf-8"))
    expected_slokas = corpus["total_slokas"]
    seen_phi, seen_pen = set(), set()
    poetic_count = 0
    for ch in corpus["chapters"]:
        rec = obj_json[ch["uid"]]
        for sl in ch["slokas"]:
            phi = sl.get("poetic_hi", "").strip()
            pen = sl.get("poetic_en", "").strip()
            assert phi and pen, f"Missing poetic layer in {sl['uid']}"
            assert not ARABIC_RE.search(phi) and not ARABIC_RE.search(pen)
            assert not DEVA_RE.search(pen)
            assert phi != "\n".join(sl["hi"]).strip(), f"poetic_hi matches literal in {sl['uid']}"
            assert pen != "\n".join(sl["en"]).strip(), f"poetic_en matches literal in {sl['uid']}"
            assert phi not in seen_phi and pen not in seen_pen, f"Duplicate poetic stanza in {sl['uid']}"
            assert phi in rec["hindi_translation"], f"poetic_hi missing in chapter hindi_translation: {sl['uid']}"
            assert pen in rec["english_translation"], f"poetic_en missing in chapter english_translation: {sl['uid']}"
            seen_phi.add(phi)
            seen_pen.add(pen)
            poetic_count += 1
    assert poetic_count == total_slokas == expected_slokas

    # Verify sloka_cards cover every verse line once with complete full meanings + bilingual explanations
    card_count = 0
    covered_lines = 0
    seen_ex_hi, seen_ex_en = set(), set()
    for uid, rec in obj_json.items():
        cards = rec.get("sloka_cards")
        assert isinstance(cards, list) and len(cards) == rec["sloka_count"], f"Missing/bad sloka_cards in {uid}"
        seen_idx = []
        for c in cards:
            assert c["line_indices"], f"Empty line_indices in {uid}"
            seen_idx.extend(c["line_indices"])
            for k in ("full_hi", "full_en", "explanation_hi", "explanation_en"):
                val = str(c.get(k, "")).strip()
                assert val, f"Empty {k} in {uid} #{c['sloka_num']}"
                assert not ARABIC_RE.search(val), f"Arabic in {uid} #{c['sloka_num']} {k}"
            assert not DEVA_RE.search(c["full_en"]) and not DEVA_RE.search(c["explanation_en"])
            assert c["explanation_hi"] not in seen_ex_hi and c["explanation_en"] not in seen_ex_en
            seen_ex_hi.add(c["explanation_hi"])
            seen_ex_en.add(c["explanation_en"])
            card_count += 1
        expected_idx = [i for i, l in enumerate(rec["lines"]) if not STRUCTURAL_RE.match(l.strip())]
        assert seen_idx == expected_idx, f"sloka_cards line_indices mismatch in {uid}"
        covered_lines += len(seen_idx)
    assert card_count == expected_slokas and covered_lines == verse_lines

    # Confirm search folding works on real implosives
    assert tr.fold_implosives_for_search("ॻालह ॼाणु ॾिसु ॿिओ") == "गालह जाणु डिसु बिओ"
    print(
        f"SAAMI INVARIANTS OK: {len(obj_json)} chapters, {total_slokas} slokas, "
        f"{card_count} full sloka study cards w/ HI/EN explanations, "
        f"{poetic_count} distinct poetic HI/EN stanzas, "
        f"{verse_lines} verse lines, {implosive_count} NFC Sindhi implosives, 0 Arabic"
    )


def main() -> int:
    check_saami_invariants()
    return run_translation_audit(["--poet", "saami", "--strict", "--summary"])


if __name__ == "__main__":
    raise SystemExit(main())
