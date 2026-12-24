#!/usr/bin/env python3
"""Phase 4.2+: Assemble data/saami/saami_data.json and chunked data/saami/chapters/<uid>.js.

Reads data/saami/saami_corpus_source.json (or pilot_50_source.json fallback) +
saami_lexicon.json + gloss_repair_map.json, generates Kabir-flat-schema records
with exact per-chapter JS == JSON parity, and enforces zero Perso-Arabic leakage
and zero Devanagari in English/Roman fields.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import saami_gloss_engine as ge

CORPUS_JSON = ROOT / "data" / "saami" / "saami_corpus_source.json"
SRC_JSON = CORPUS_JSON if CORPUS_JSON.exists() else (ROOT / "data" / "saami" / "pilot_50_source.json")
OUT_JSON = ROOT / "data" / "saami" / "saami_data.json"
OUT_CHUNKS_DIR = ROOT / "data" / "saami" / "chapters"
LEGACY_OUT_JS = ROOT / "data" / "saami" / "saami_data.js"
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")


def main() -> int:
    src = json.loads(SRC_JSON.read_text(encoding="utf-8"))
    lex = ge.load_lexicon()
    rep = ge.load_repair_map()

    out: dict[str, dict] = {}
    total_slokas = 0
    total_verse_lines = 0
    total_structural = 0

    for ch in src["chapters"]:
        lines: list[str] = []
        hi_gloss: list[str] = []
        en_gloss: list[str] = []
        hi_line_tr: list[str] = []
        en_line_tr: list[str] = []

        hi_poetic_blocks: list[str] = []
        en_poetic_blocks: list[str] = []
        sloka_cards: list[dict] = []

        for s_idx, sl in enumerate(ch["slokas"]):
            hi_poetic_blocks.append(f"श्लोक {sl['sloka_num']}:\n{sl['poetic_hi'].strip()}")
            en_poetic_blocks.append(f"Sloka {sl['sloka_num']}:\n{sl['poetic_en'].strip()}")
            if s_idx > 0:
                lines.append(f"— [श्लोक {ch['slokas'][s_idx - 1]['sloka_num']}]")
                hi_gloss.append("")
                en_gloss.append("")
                hi_line_tr.append("")
                en_line_tr.append("")
                total_structural += 1

            line_indices: list[int] = []
            for l_idx, dl in enumerate(sl["lines_dev"]):
                dl_nfc = unicodedata.normalize("NFC", dl.strip())
                hg, eg = ge.build_gloss_line_pair(
                    dl_nfc,
                    uid=sl["uid"],
                    line_idx=l_idx,
                    lexicon=lex,
                    repair_map=rep,
                )
                hi_t = sl["hi"][l_idx].strip()
                en_t = sl["en"][l_idx].strip()
                assert not ARABIC_RE.search(hi_t) and not ARABIC_RE.search(en_t)
                assert not DEVA_RE.search(en_t), f"Deva in English translation: {en_t}"
                line_indices.append(len(lines))
                lines.append(dl_nfc)
                hi_gloss.append(hg)
                en_gloss.append(eg)
                hi_line_tr.append(hi_t)
                en_line_tr.append(en_t)
                total_verse_lines += 1

            sloka_cards.append({
                "sloka_num": sl["sloka_num"],
                "line_indices": line_indices,
                "source_ref": sl["source_ref"],
                "full_hi": sl["poetic_hi"].strip(),
                "full_en": sl["poetic_en"].strip(),
                "explanation_hi": sl["explanation_hi"].strip(),
                "explanation_en": sl["explanation_en"].strip(),
            })
            total_slokas += 1

        # Trailing delimiter matching Kabir Sakhi Ang convention
        last_num = ch["slokas"][-1]["sloka_num"]
        lines.append(f"— [श्लोक {last_num}]")
        hi_gloss.append("")
        en_gloss.append("")
        hi_line_tr.append("")
        en_line_tr.append("")
        total_structural += 1

        hi_full = "\n\n".join(hi_poetic_blocks)
        en_full = "\n\n".join(en_poetic_blocks)

        rec = {
            "uid": ch["uid"],
            "poet": "saami",
            "poet_name": "संत सामी (भाई चैनराई)",
            "genre": ch["genre"],
            "genre_label": ch["genre_label"],
            "id": ch["id"],
            "title": ch["title"],
            "theme": ch["theme"],
            "theme_en": ch["theme_en"],
            "first_line": lines[0],
            "sloka_count": len(ch["slokas"]),
            "source_ref": ch["source_ref"],
            "lines": lines,
            "hindi_gloss": hi_gloss,
            "english_gloss": en_gloss,
            "hindi_line_translations": hi_line_tr,
            "english_line_translations": en_line_tr,
            "hindi_translation": hi_full,
            "english_translation": en_full,
            "translation_hindi": hi_full,
            "translation_english": en_full,
            "sloka_cards": sloka_cards,
            "commentary": ch["commentary"],
            "tags": ch["tags"],
        }
        out[ch["uid"]] = rec

    json_text = json.dumps(out, ensure_ascii=False, indent=2)
    assert not ARABIC_RE.search(json_text), "Arabic codepoint leaked into saami_data.json"
    OUT_JSON.write_text(json_text + "\n", encoding="utf-8")

    OUT_CHUNKS_DIR.mkdir(parents=True, exist_ok=True)
    expected_stems = set(out.keys())
    for stale in OUT_CHUNKS_DIR.glob("*.js"):
        if stale.stem not in expected_stems:
            stale.unlink()

    total_chunk_bytes = 0
    max_chunk_bytes = 0
    for uid, rec in out.items():
        chunk_json = json.dumps(rec, ensure_ascii=False, indent=2)
        chunk_js = (
            "window.SAAMI_DATA = window.SAAMI_DATA || {};\n"
            f'window.SAAMI_DATA["{uid}"] = {chunk_json};\n'
        )
        assert not ARABIC_RE.search(chunk_js), f"Arabic codepoint leaked into chunk {uid}.js"
        chunk_path = OUT_CHUNKS_DIR / f"{uid}.js"
        chunk_path.write_text(chunk_js, encoding="utf-8")
        sz = chunk_path.stat().st_size
        total_chunk_bytes += sz
        max_chunk_bytes = max(max_chunk_bytes, sz)

    if LEGACY_OUT_JS.exists():
        LEGACY_OUT_JS.unlink()

    print(
        f"Wrote {OUT_JSON.relative_to(ROOT)} & {len(out)} chunks in {OUT_CHUNKS_DIR.relative_to(ROOT)}: "
        f"{total_slokas} slokas, {total_verse_lines} verse lines, {total_structural} structural markers "
        f"(total chunks {total_chunk_bytes} bytes, max chunk {max_chunk_bytes} bytes)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
