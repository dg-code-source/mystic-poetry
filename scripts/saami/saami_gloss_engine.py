#!/usr/bin/env python3
"""Phase 3.3: Aligned word-by-word gloss engine & validator for Saami Ja Sloka.

Generates Kabir/Bulleh-compatible inline gloss lines:
  hindi_gloss:   "देवनागरी (हिन्दी अर्थ) ..."
  english_gloss: "roman (english meaning) ..."

Supports context overrides via data/saami/gloss_repair_map.json and enforces:
  - 0 Perso-Arabic codepoints anywhere
  - 0 Devanagari inside English glosses or Roman transliterations
  - 0 placeholder phrases or circular definitions
  - 100% token coverage across all non-structural verse lines
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
LEXICON_PATH = ROOT / "data" / "saami" / "saami_lexicon.json"
REPAIR_PATH = ROOT / "data" / "saami" / "gloss_repair_map.json"

ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")
LATIN_RE = re.compile(r"[A-Za-z]")
EDGE_RE = re.compile(r"^([।॥,.;:!?\"'“”‘’()\[\]{}–—\-]*)(.*?)([।॥,.;:!?\"'“”‘’()\[\]{}–—\-]*)$")
PLACEHOLDER_HI_RE = re.compile(
    r"संदर्भ-अर्थ|अर्थ-बोध|सधुक्कड़ी|का\s+भाव|(?:poetic|spiritual)\s+term|term\s*:|TODO|TBD",
    re.IGNORECASE,
)
PLACEHOLDER_EN_RE = re.compile(
    r"term\s*:|(?:spiritual|poetic)\s+(?:sense|term)|TODO|TBD",
    re.IGNORECASE,
)
STRUCTURAL_RE = re.compile(r"^[—–-]*\s*\[[^\]]*\]\s*$")


def load_lexicon(path: Path = LEXICON_PATH) -> Dict[str, Dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["entries"]


def load_repair_map(path: Path = REPAIR_PATH) -> Dict[str, Dict[str, str]]:
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("overrides", {})


def _normalize_trail_en(trail: str) -> str:
    return trail.replace("।", ".").replace("॥", ".")


def build_gloss_line_pair(
    dev_line: str,
    *,
    uid: str = "",
    line_idx: int = 0,
    lexicon: Dict[str, Dict[str, str]],
    repair_map: Dict[str, Dict[str, str]],
) -> Tuple[str, str]:
    """Build aligned (hindi_gloss, english_gloss) strings for one Devanagari verse line."""
    if not dev_line.strip() or STRUCTURAL_RE.match(dev_line.strip()):
        return "", ""

    hi_parts: List[str] = []
    en_parts: List[str] = []

    for raw_tok in dev_line.split():
        m = EDGE_RE.match(raw_tok)
        lead, core, trail = m.groups() if m else ("", raw_tok, "")
        core_nfc = unicodedata.normalize("NFC", core.strip())
        if not core_nfc:
            if lead or trail:
                hi_parts.append(lead + trail)
                en_parts.append(_normalize_trail_en(lead + trail))
            continue

        ctx_key = f"{uid}|{line_idx}|{core_nfc}"
        entry = repair_map.get(ctx_key) or repair_map.get(core_nfc) or lexicon.get(core_nfc)
        if not entry:
            raise KeyError(f"Missing Saami lexicon gloss for token {core_nfc!r} (ctx={ctx_key})")

        hi_meaning = entry["hi"].strip()
        en_meaning = entry["en"].strip()
        roman = entry["roman"].strip()
        lead_en = _normalize_trail_en(lead)
        trail_en = _normalize_trail_en(trail)

        hi_parts.append(f"{lead}{core_nfc} ({hi_meaning}){trail}")
        en_parts.append(f"{lead_en}{roman} ({en_meaning}){trail_en}")

    hi_line = " ".join(hi_parts)
    en_line = " ".join(en_parts)
    validate_gloss_line_pair(dev_line, hi_line, en_line, context=f"{uid}:{line_idx}")
    return hi_line, en_line


def validate_gloss_line_pair(dev_line: str, hi_line: str, en_line: str, *, context: str = "") -> None:
    if STRUCTURAL_RE.match(dev_line.strip()):
        if hi_line.strip() or en_line.strip():
            raise ValueError(f"Structural row must have empty glosses ({context})")
        return

    for label, txt in (("dev", dev_line), ("hi", hi_line), ("en", en_line)):
        if ARABIC_RE.search(txt):
            raise ValueError(f"Arabic codepoint leaked into {label} ({context}): {txt}")

    if not hi_line.strip() or not en_line.strip():
        raise ValueError(f"Empty gloss on verse line ({context}): {dev_line}")
    if DEVA_RE.search(en_line):
        raise ValueError(f"Devanagari leaked into English gloss ({context}): {en_line}")
    if not LATIN_RE.search(en_line):
        raise ValueError(f"English gloss lacks Latin letters ({context}): {en_line}")
    if PLACEHOLDER_HI_RE.search(hi_line):
        raise ValueError(f"Placeholder in Hindi gloss ({context}): {hi_line}")
    if PLACEHOLDER_EN_RE.search(en_line):
        raise ValueError(f"Placeholder in English gloss ({context}): {en_line}")

    # Check 1-to-1 pair parity (required by app.js positional buildLineWordMap)
    # and exact token == gloss circularity using app.js-compatible nested paren regex.
    pair_re = re.compile(r"([^\s()]+)\s*\(((?:[^()]|\([^()]*\))*)\)")
    hi_pairs = pair_re.findall(hi_line)
    en_pairs = pair_re.findall(en_line)
    if len(hi_pairs) != len(en_pairs):
        raise ValueError(
            f"Gloss pair count mismatch ({context}): hi={len(hi_pairs)} en={len(en_pairs)}"
        )
    for word, gloss in hi_pairs:
        w_clean = EDGE_RE.sub(r"\2", word).strip()
        if w_clean == gloss.strip():
            raise ValueError(f"Circular Hindi gloss ({context}): {w_clean} ({gloss})")
    for word, gloss in en_pairs:
        w_clean = EDGE_RE.sub(r"\2", word).strip().lower()
        if w_clean == gloss.strip().lower():
            raise ValueError(f"Circular English gloss ({context}): {w_clean} ({gloss})")


def self_test() -> int:
    raw = json.loads((ROOT / "data" / "saami" / "raw" / "verified_slokas_raw.json").read_text(encoding="utf-8"))
    lex = load_lexicon()
    rep = load_repair_map()
    line_count = 0
    for s in raw["slokas"]:
        for idx, dl in enumerate(s["lines_dev"]):
            hi, en = build_gloss_line_pair(dl, uid=s["uid"], line_idx=idx, lexicon=lex, repair_map=rep)
            assert hi and en
            line_count += 1
    # Check structural blank marker handling
    assert build_gloss_line_pair("— [श्लोक 1]", lexicon=lex, repair_map=rep) == ("", "")
    # Print sample
    s0 = raw["slokas"][0]
    hi0, en0 = build_gloss_line_pair(s0["lines_dev"][0], uid=s0["uid"], line_idx=0, lexicon=lex, repair_map=rep)
    print(f"GLOSS ENGINE OK: {len(raw['slokas'])} slokas, {line_count} verse lines validated (0 errors)")
    print("  DEV:", s0["lines_dev"][0])
    print("  HI :", hi0)
    print("  EN :", en0)
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
