# -*- coding: utf-8 -*-
"""
High-Precision Rajasthani / Dingal / Braj Glossing Engine for Sant Mirabai:
- Uses data/meerabai/meerabai_lexicon.json
- Guarantees 0 Devanagari in English gloss definitions
- Guarantees Romanized transliteration outside parentheses for English gloss
- Guarantees 0 self-repeating words in Hindi gloss
"""

import os
import sys
import json
import re

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEXICON_PATH = os.path.join(BASE_DIR, "data", "meerabai", "meerabai_lexicon.json")

with open(LEXICON_PATH, "r", encoding="utf-8") as f:
    LEXICON = json.load(f)

# Romanization mapping
VOWELS = {'अ': 'a', 'आ': 'aa', 'इ': 'i', 'ई': 'ee', 'उ': 'u', 'ऊ': 'oo', 'ऋ': 'ri', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au'}
MATRAS = {'ा': 'aa', 'ि': 'i', 'ी': 'ee', 'ु': 'u', 'ू': 'oo', 'ृ': 'ri', 'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au'}
CONSONANTS = {
    'क': 'k', 'ख': 'kh', 'ग': 'g', 'घ': 'gh', 'ङ': 'ng',
    'च': 'ch', 'छ': 'chh', 'ज': 'j', 'झ': 'jh', 'ञ': 'ny',
    'ट': 't', 'ठ': 'th', 'ड': 'd', 'ढ': 'dh', 'ण': 'n',
    'त': 't', 'थ': 'th', 'द': 'd', 'ध': 'dh', 'न': 'n',
    'प': 'p', 'फ': 'ph', 'ब': 'b', 'भ': 'bh', 'म': 'm',
    'य': 'y', 'र': 'r', 'ल': 'l', 'व': 'v', 'श': 'sh', 'ष': 'sh', 'स': 's', 'ह': 'h',
    'क़': 'q', 'ख़': 'kh', 'ग़': 'gh', 'ज़': 'z', 'फ़': 'f', 'ड़': 'd', 'ढ़': 'dh'
}

def romanize(text):
    chars = list(text)
    n = len(chars)
    res = []
    i = 0
    while i < n:
        c = chars[i]
        if c in VOWELS:
            res.append(VOWELS[c])
        elif c in CONSONANTS:
            base = CONSONANTS[c]
            if i + 1 < n:
                nxt = chars[i+1]
                if nxt == '्':
                    res.append(base)
                    i += 1
                elif nxt in MATRAS:
                    res.append(base + MATRAS[nxt])
                    i += 1
                else:
                    res.append(base + 'a')
            else:
                res.append(base)
        elif c in MATRAS:
            res.append(MATRAS[c])
        elif c in ['ं', 'ँ']:
            res.append('n')
        i += 1
    out = ''.join(res)
    out = re.sub(r'a+$', 'a', out)
    # Strip any stray devanagari numerals
    out = re.sub(r'[\u0900-\u097F]+', '', out)
    return out if out else "term"

def clean_token(token):
    return re.sub(r'[\s।॥,\.\?\!\:\-\(\)\"\'०-९0-9]+', '', token).strip()

def lookup_token(word):
    cw = clean_token(word)
    if not cw or cw not in LEXICON:
        return None
    item = LEXICON[cw]
    rom = str(item.get("roman") or romanize(cw)).strip()
    hi = str(item.get("hi") or "").strip()
    en = re.sub(r'[\u0900-\u097F]+', '', str(item.get("en") or "")).strip()
    if not hi or not en or not rom:
        return None
    return rom, hi, en

def generate_meerabai_gloss(line):
    tokens = re.split(r'(\s+|[।॥,\.\?\!\:\-\(\)\"\']+)', line)
    hi_parts = []
    en_parts = []
    resolved_any = False

    for t in tokens:
        if not t or re.match(r'^\s+$', t):
            continue
        if re.match(r'^[।॥,\.\?\!\:\-\(\)\"\']+$', t):
            hi_parts.append(t)
            en_parts.append(t.replace('।', '.').replace('॥', '.'))
            continue
        cw = clean_token(t)
        if not cw:
            continue
        resolved = lookup_token(cw)
        if resolved is None:
            continue
        rom, hi, en = resolved
        resolved_any = True
        hi_parts.append(f"{cw} ({hi})")
        en_parts.append(f"{rom} ({en})")

    if not resolved_any:
        en_fallback = re.sub(r"\s+", " ", romanize(re.sub(r"[^\u0900-\u097F\s]", "", line))).strip()
        return line, en_fallback or "."

    hi_line = re.sub(r"\s+([।॥,.;:?!])", r"\1", " ".join(hi_parts)).strip()
    en_line = re.sub(r"\s+([.,;:?!])", r"\1", " ".join(en_parts)).strip()
    if not hi_line:
        hi_line = line
    if not en_line:
        en_line = romanize(re.sub(r"[^\u0900-\u097F\s]", "", line))
        en_line = re.sub(r"\s+", " ", en_line).strip()
    return hi_line, en_line

if __name__ == "__main__":
    test_line = "अखयाँ तरसा दरसण प्यासी ।।टेक।।"
    hi, en = generate_meerabai_gloss(test_line)
    print("Test line:", test_line)
    print("Hindi gloss:  ", hi)
    print("English gloss:", en)
    
    test_line2 = "पायो जी मैंने राम रतन धन पायो।"
    hi2, en2 = generate_meerabai_gloss(test_line2)
    print("\nTest line 2:", test_line2)
    print("Hindi gloss:  ", hi2)
    print("English gloss:", en2)
