#!/usr/bin/env python3
"""Phase 5 scalable corpus assembler for Saami Ja Sloka.

Preserves data/saami/pilot_50_source.json unchanged as the historical pilot record
and merges all registered Phase 5 batch modules (scripts/saami/batches/) into
data/saami/saami_corpus_source.json with strict validation:
  - NFC normalization, zero Perso-Arabic codepoints, zero double matras, zero 'aā'
  - Zero Devanagari in Roman/English fields
  - Exact line-count parity (lines_dev == lines_roman == hi == en)
  - Unique, non-empty, non-literal poetic_hi & poetic_en for every sloka
  - Unique, non-empty explanation_hi & explanation_en for every sloka
  - Sequential chapter sloka_num (preserving orig_sloka_num & sub_section in source_ref)
"""
from __future__ import annotations

import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in (str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent / "batches")):
    if p not in sys.path:
        sys.path.insert(0, p)

PILOT_PATH = ROOT / "data" / "saami" / "pilot_50_source.json"
OUT_PATH = ROOT / "data" / "saami" / "saami_corpus_source.json"
SAN0570_SHA256 = "2eff461ca6bc84c4a0aebb0dcedd1c78f3a704448e4fdc7905f84dcfdd951508"

ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")
DOUBLE_MATRA_RE = re.compile(r"[\u093E-\u094C]{2}")


def _validate_sloka(sl: dict) -> None:
    uid = sl["uid"]
    n = len(sl["lines_dev"])
    assert n > 0, f"Empty sloka {uid}"
    assert n == len(sl["lines_roman"]) == len(sl["hi"]) == len(sl["en"]), f"Line count mismatch in {uid}"
    for dl, rl, hi, en in zip(sl["lines_dev"], sl["lines_roman"], sl["hi"], sl["en"]):
        assert dl == unicodedata.normalize("NFC", dl), f"Not NFC in {uid}: {dl}"
        assert not ARABIC_RE.search(dl) and not ARABIC_RE.search(rl), f"Arabic in {uid}"
        assert not ARABIC_RE.search(hi) and not ARABIC_RE.search(en), f"Arabic in {uid}"
        assert not DEVA_RE.search(rl), f"Deva in Roman ({uid}): {rl}"
        assert not DEVA_RE.search(en), f"Deva in English ({uid}): {en}"
        assert not DOUBLE_MATRA_RE.search(dl), f"Double matra ({uid}): {dl}"
        assert "aā" not in rl, f"Double vowel aā ({uid}): {rl}"
        assert dl.strip() and rl.strip() and hi.strip() and en.strip(), f"Blank line in {uid}"

    for key in ("poetic_hi", "poetic_en", "explanation_hi", "explanation_en"):
        val = sl.get(key, "").strip()
        assert val, f"Missing/empty {key} in {uid}"
        assert not ARABIC_RE.search(val), f"Arabic in {uid}.{key}"
    assert not DEVA_RE.search(sl["poetic_en"]), f"Deva in poetic_en ({uid})"
    assert not DEVA_RE.search(sl["explanation_en"]), f"Deva in explanation_en ({uid})"
    assert sl["poetic_hi"].strip() != "\n".join(sl["hi"]).strip(), f"poetic_hi duplicates literal hi ({uid})"
    assert sl["poetic_en"].strip() != "\n".join(sl["en"]).strip(), f"poetic_en duplicates literal en ({uid})"


def main() -> int:
    pilot = json.loads(PILOT_PATH.read_text(encoding="utf-8"))
    chapters_by_uid: dict[str, dict] = {}
    for ch in pilot["chapters"]:
        ch_copy = {k: v for k, v in ch.items() if k != "slokas"}
        ch_copy["slokas"] = [dict(s) for s in ch["slokas"]]
        chapters_by_uid[ch["uid"]] = ch_copy

    batches_pkg = importlib.import_module("batches")
    for mod_name in batches_pkg.BATCH_MODULES:
        mod = importlib.import_module(mod_name)
        ch_uid = mod.CHAPTER_UID
        if ch_uid not in chapters_by_uid:
            meta = dict(mod.CHAPTER_META)
            meta["slokas"] = []
            chapters_by_uid[ch_uid] = meta
        ch = chapters_by_uid[ch_uid]
        existing_uids = {s["uid"] for s in ch["slokas"]}
        for raw_sl in mod.SLOKAS:
            uid = raw_sl["uid"]
            assert uid not in existing_uids, f"Duplicate sloka UID {uid} in {mod_name}"
            existing_uids.add(uid)
            orig_num = raw_sl.get("orig_sloka_num", raw_sl["sloka_num"])
            sub_sec = raw_sl.get("sub_section") or ch["genre"]
            sloka_entry = {
                "uid": uid,
                "sloka_num": raw_sl["sloka_num"],
                "orig_sloka_num": orig_num,
                "sub_section": sub_sec,
                "book_page": raw_sl["book_page"],
                "pdf_page": raw_sl["pdf_page"],
                "source_id": raw_sl.get("source_id", "san_0570"),
                "source_sha256": raw_sl.get("source_sha256", SAN0570_SHA256),
                "source_ref": raw_sl.get(
                    "source_ref",
                    f"san_0570 book p.{raw_sl['book_page']} (PDF p.{raw_sl['pdf_page']}), {sub_sec} #{orig_num}",
                ),
                "variants_note": raw_sl.get("variants_note", ""),
                "lines_dev": [unicodedata.normalize("NFC", x.strip()) for x in raw_sl["lines_dev"]],
                "lines_roman": [x.strip() for x in raw_sl["lines_roman"]],
                "hi": [x.strip() for x in raw_sl["hi"]],
                "en": [x.strip() for x in raw_sl["en"]],
                "poetic_hi": raw_sl["poetic_hi"].strip(),
                "poetic_en": raw_sl["poetic_en"].strip(),
                "explanation_hi": raw_sl["explanation_hi"].strip(),
                "explanation_en": raw_sl["explanation_en"].strip(),
            }
            ch["slokas"].append(sloka_entry)
        if hasattr(mod, "CHAPTER_META_OVERRIDE"):
            ch.update(mod.CHAPTER_META_OVERRIDE)

    chapters = sorted(chapters_by_uid.values(), key=lambda c: c["id"])
    for ch in chapters:
        ch["slokas"].sort(key=lambda s: s["sloka_num"])

    seen_uids: set[str] = set()
    seen_phi: set[str] = set()
    seen_pen: set[str] = set()
    seen_ehi: set[str] = set()
    seen_een: set[str] = set()
    total_slokas = 0

    for ch in chapters:
        seen_nums: set[int] = set()
        for sl in ch["slokas"]:
            uid = sl["uid"]
            assert uid not in seen_uids, f"Global duplicate UID {uid}"
            assert sl["sloka_num"] not in seen_nums, f"Duplicate sloka_num {sl['sloka_num']} in {ch['uid']}"
            seen_uids.add(uid)
            seen_nums.add(sl["sloka_num"])
            _validate_sloka(sl)
            assert sl["poetic_hi"] not in seen_phi, f"Duplicate poetic_hi at {uid}"
            assert sl["poetic_en"] not in seen_pen, f"Duplicate poetic_en at {uid}"
            assert sl["explanation_hi"] not in seen_ehi, f"Duplicate explanation_hi at {uid}"
            assert sl["explanation_en"] not in seen_een, f"Duplicate explanation_en at {uid}"
            seen_phi.add(sl["poetic_hi"])
            seen_pen.add(sl["poetic_en"])
            seen_ehi.add(sl["explanation_hi"])
            seen_een.add(sl["explanation_en"])
            total_slokas += 1

    payload = {
        "schema_version": "1.1",
        "primary_source_id": "san_0570",
        "primary_source_sha256": SAN0570_SHA256,
        "total_chapters": len(chapters),
        "total_slokas": total_slokas,
        "chapters": chapters,
    }
    blob = json.dumps(payload, ensure_ascii=False, indent=2)
    assert not ARABIC_RE.search(blob), "Arabic codepoint leaked into saami_corpus_source.json"
    OUT_PATH.write_text(blob + "\n", encoding="utf-8")
    summary = ", ".join(f"{c['genre']}={len(c['slokas'])}" for c in chapters)
    print(f"Wrote {OUT_PATH.relative_to(ROOT)}: {len(chapters)} chapters, {total_slokas} slokas ({summary})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
