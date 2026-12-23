#!/usr/bin/env python3
"""Phase 4.2: Compile thematic trilingual Markdown editions under content/saami/.

Matches the audit_all_translations.py content parity contract:
  - Title heading matching genre/chapter
  - Verse lines paired with **हिन्दी शब्दार्थ:** and **English Gloss:**
  - Full Hindi and English translations and commentary
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_JSON = ROOT / "data" / "saami" / "saami_data.json"
OUT_DIR = ROOT / "content" / "saami"
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
STRUCTURAL_RE = re.compile(r"^[—–-]*\s*\[[^\]]*\]\s*$")


def render_chapter_md(rec: dict) -> str:
    parts = [
        f"# सामी जा श्लोक — {rec['genre_label']}",
        "",
        f"## {rec['title']}",
        "",
        f"- **Theme:** {rec['theme']} / {rec['theme_en']}",
        f"- **Source:** {rec.get('source_ref', 'san_0570')}",
        f"- **Slokas:** {rec.get('sloka_count', 0)}",
        "",
        "### मूल रचना एवं त्रिभाषी शब्दार्थ (Original Text & Word-by-Word Gloss)",
        "",
    ]

    lines = rec["lines"]
    hi_gloss = rec["hindi_gloss"]
    en_gloss = rec["english_gloss"]
    sloka_cards = rec.get("sloka_cards") or []
    if sloka_cards:
        for card in sloka_cards:
            parts.append(f"#### श्लोक {card['sloka_num']} ({card['source_ref']})")
            parts.append("")
            parts.append("**मूल सम्पूर्ण श्लोक (Full Sloka):**")
            for idx in card["line_indices"]:
                parts.append(f"> {lines[idx]}")
            parts.append("")
            parts.append("**सम्पूर्ण हिन्दी अर्थ (Full Hindi Meaning):**")
            parts.append(card["full_hi"])
            parts.append("")
            parts.append("**Full English Meaning:**")
            parts.append(card["full_en"])
            parts.append("")
            parts.append(f"**व्याख्या (Hindi Explanation):** {card['explanation_hi']}")
            parts.append("")
            parts.append(f"**Explanation (English):** {card['explanation_en']}")
            parts.append("")
            parts.append("**पंक्ति-वार शब्दार्थ (Word-by-Word Gloss):**")
            parts.append("")
            for idx in card["line_indices"]:
                parts.append(f"> {lines[idx]}")
                parts.append(f"**हिन्दी शब्दार्थ:** {hi_gloss[idx]}")
                parts.append(f"**English Gloss:** {en_gloss[idx]}")
                parts.append(f"**हिन्दी पंक्ति-अर्थ:** {rec['hindi_line_translations'][idx]}")
                parts.append(f"**English Line Meaning:** {rec['english_line_translations'][idx]}")
                parts.append("")
            parts.append(f"— [श्लोक {card['sloka_num']}]")
            parts.append("")
    else:
        for idx, line in enumerate(lines):
            if STRUCTURAL_RE.match(line.strip()):
                parts.append(line)
                parts.append("")
                continue
            parts.append(f"> {line}")
            parts.append(f"**हिन्दी शब्दार्थ:** {hi_gloss[idx]}")
            parts.append(f"**English Gloss:** {en_gloss[idx]}")
            parts.append(f"**हिन्दी पंक्ति-अर्थ:** {rec['hindi_line_translations'][idx]}")
            parts.append(f"**English Line Meaning:** {rec['english_line_translations'][idx]}")
            parts.append("")

    parts.extend([
        "### छंदोबद्ध हिन्दी काव्यानुवाद (Poetic Hindi Translation)",
        "",
        rec["hindi_translation"],
        "",
        "### Poetic English Verse Translation",
        "",
        rec["english_translation"],
        "",
        rec["commentary"],
        "",
    ])
    return "\n".join(parts)


def main() -> int:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Remove old generated files inside content/saami only if regenerating
    written = 0
    for uid, rec in data.items():
        fname = f"Saami_{rec['genre'].title().replace('_', '')}_Trilingual.md"
        out_path = OUT_DIR / fname
        md = render_chapter_md(rec)
        assert not ARABIC_RE.search(md), f"Arabic codepoint leaked into {fname}"
        out_path.write_text(md, encoding="utf-8")
        written += 1
        print(f"Wrote {out_path.relative_to(ROOT)} ({len(md)} chars)")
    print(f"Compiled {written} Markdown editions under content/saami/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
