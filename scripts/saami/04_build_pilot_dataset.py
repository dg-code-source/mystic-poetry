#!/usr/bin/env python3
"""Phase 4.1: Assemble data/saami/pilot_50_source.json from verified slokas.

Combines:
  - Maya (Alif) #1-15 from data/saami/raw/verified_slokas_raw.json + newly authored line translations
  - Visasi (Alif) #25-30 (san_0570.pdf pp.200-201)
  - Bhakti #1-10 (san_0570.pdf pp.510-513)
  - Mahabbat #7-16 (san_0570.pdf pp.650-653)
  - Suhagani #10-18 (san_0570.pdf pp.780-782)
Total = 50 authenticated slokas across 5 thematic chapters (Parts 1 & 2).
"""
from __future__ import annotations

import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

RAW_PATH = ROOT / "data" / "saami" / "raw" / "verified_slokas_raw.json"
OUT_PATH = ROOT / "data" / "saami" / "pilot_50_source.json"
SAN0570_SHA256 = "2eff461ca6bc84c4a0aebb0dcedd1c78f3a704448e4fdc7905f84dcfdd951508"

ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")
DOUBLE_MATRA_RE = re.compile(r"[\u093E-\u094C]{2}")


def _validate_sloka(sl: dict) -> None:
    n = len(sl["lines_dev"])
    assert n == len(sl["lines_roman"]) == len(sl["hi"]) == len(sl["en"]), f"Line count mismatch in {sl['uid']}"
    for dl, rl, hi, en in zip(sl["lines_dev"], sl["lines_roman"], sl["hi"], sl["en"]):
        assert dl == unicodedata.normalize("NFC", dl), f"Not NFC: {dl}"
        assert not ARABIC_RE.search(dl) and not ARABIC_RE.search(rl)
        assert not ARABIC_RE.search(hi) and not ARABIC_RE.search(en)
        assert not DEVA_RE.search(rl), f"Deva in Roman: {rl}"
        assert not DEVA_RE.search(en), f"Deva in English: {en}"
        assert not DOUBLE_MATRA_RE.search(dl), f"Double matra: {dl}"
        assert "aā" not in rl, f"Double vowel aā: {rl}"
        assert dl.strip() and hi.strip() and en.strip()


def _pack_chapter(meta: dict, slokas: list[dict], section_id: str) -> dict:
    packed = []
    for s in slokas:
        uid = s.get("uid") or f"saami_{section_id}_{s['sloka_num']:03d}"
        entry = {
            "uid": uid,
            "sloka_num": s["sloka_num"],
            "book_page": s["book_page"],
            "pdf_page": s["pdf_page"],
            "source_id": "san_0570",
            "source_sha256": SAN0570_SHA256,
            "source_ref": f"san_0570 book p.{s['book_page']} (PDF p.{s['pdf_page']}), {meta['genre']} #{s['sloka_num']}",
            "variants_note": s["variants_note"],
            "lines_dev": s["lines_dev"],
            "lines_roman": s["lines_roman"],
            "hi": s["hi"],
            "en": s["en"],
        }
        _validate_sloka(entry)
        packed.append(entry)
    return {**meta, "slokas": packed}


def main() -> int:
    poetic_mod = importlib.import_module("04b_pilot_poetic_translations").POETIC_TRANSLATIONS
    expl_mod = importlib.import_module("04c_pilot_explanations").SLOKA_EXPLANATIONS
    p1 = importlib.import_module("04_pilot_chapters_part1")
    p2 = importlib.import_module("04_pilot_chapters_part2")
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))

    maya_slokas = []
    for s in raw["slokas"]:
        num = s["sloka_num"]
        tr = p1.MAYA_LINE_TRANSLATIONS[num]
        maya_slokas.append({
            "uid": s["uid"],
            "sloka_num": num,
            "book_page": s["book_page"],
            "pdf_page": s["pdf_page"],
            "variants_note": s["variants_note"],
            "lines_dev": s["lines_dev"],
            "lines_roman": s["lines_roman"],
            "hi": tr["hi"],
            "en": tr["en"],
        })

    chapters = [
        _pack_chapter(p1.MAYA_CHAPTER_META, maya_slokas, "maya_alif"),
        _pack_chapter(p1.VISASI_CHAPTER_META, p1.VISASI_SLOKAS, "visasi_alif"),
        _pack_chapter(p2.BHAKTI_CHAPTER_META, p2.BHAKTI_SLOKAS, "bhakti"),
        _pack_chapter(p2.MAHABBAT_CHAPTER_META, p2.MAHABBAT_SLOKAS, "mahabbat"),
        _pack_chapter(p2.SUHAGANI_CHAPTER_META, p2.SUHAGANI_SLOKAS, "suhagani"),
    ]

    total_slokas = 0
    seen_poetic_hi: set[str] = set()
    seen_poetic_en: set[str] = set()
    seen_expl_hi: set[str] = set()
    seen_expl_en: set[str] = set()
    for ch in chapters:
        for sl in ch["slokas"]:
            uid = sl["uid"]
            pt = poetic_mod.get(uid)
            assert pt, f"Missing poetic translation for {uid}"
            phi = pt["poetic_hi"].strip()
            pen = pt["poetic_en"].strip()
            assert phi and pen, f"Empty poetic translation for {uid}"
            assert not ARABIC_RE.search(phi) and not ARABIC_RE.search(pen), f"Arabic in poetic translation {uid}"
            assert not DEVA_RE.search(pen), f"Devanagari in poetic_en {uid}"
            assert phi != "\n".join(sl["hi"]).strip(), f"poetic_hi duplicates literal hi for {uid}"
            assert pen != "\n".join(sl["en"]).strip(), f"poetic_en duplicates literal en for {uid}"
            assert phi not in seen_poetic_hi, f"Duplicate poetic_hi at {uid}"
            assert pen not in seen_poetic_en, f"Duplicate poetic_en at {uid}"
            seen_poetic_hi.add(phi)
            seen_poetic_en.add(pen)
            sl["poetic_hi"] = phi
            sl["poetic_en"] = pen

            ex = expl_mod.get(uid)
            assert ex, f"Missing explanation for {uid}"
            ehi = ex["hi"].strip()
            een = ex["en"].strip()
            assert ehi and een, f"Empty explanation for {uid}"
            assert not ARABIC_RE.search(ehi) and not ARABIC_RE.search(een), f"Arabic in explanation {uid}"
            assert not DEVA_RE.search(een), f"Devanagari in explanation_en {uid}"
            assert ehi not in seen_expl_hi, f"Duplicate explanation_hi at {uid}"
            assert een not in seen_expl_en, f"Duplicate explanation_en at {uid}"
            seen_expl_hi.add(ehi)
            seen_expl_en.add(een)
            sl["explanation_hi"] = ehi
            sl["explanation_en"] = een
            total_slokas += 1
    assert total_slokas == 50, f"Expected 50 pilot slokas, got {total_slokas}"

    payload = {
        "schema_version": "1.0",
        "primary_source_id": "san_0570",
        "primary_source_sha256": SAN0570_SHA256,
        "total_chapters": len(chapters),
        "total_slokas": total_slokas,
        "chapters": chapters,
    }
    blob = json.dumps(payload, ensure_ascii=False, indent=2)
    assert not ARABIC_RE.search(blob), "Arabic leaked into pilot_50_source.json"
    OUT_PATH.write_text(blob + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH.relative_to(ROOT)}: {len(chapters)} chapters, {total_slokas} verified slokas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
