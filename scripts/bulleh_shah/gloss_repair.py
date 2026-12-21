# -*- coding: utf-8 -*-
import json
import os
import re
import sys
import unicodedata

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAP_PATH = os.path.join(BASE_DIR, "data", "bulleh_shah", "gloss_repair_map.json")
MAP_EN_PATH = os.path.join(BASE_DIR, "data", "bulleh_shah", "gloss_repair_map_en.json")

sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))
from audit_all_translations import (  # noqa: E402
    GLOSS_PLACEHOLDER_EN,
    GLOSS_PLACEHOLDER_HI,
    PAREN_PAIR_RE,
    is_circular_pair,
)

with open(MAP_PATH, "r", encoding="utf-8") as map_file:
    HI_REPAIR_MAP = json.load(map_file)
with open(MAP_EN_PATH, "r", encoding="utf-8") as map_file:
    EN_REPAIR_MAP = json.load(map_file)

VOWELS = {
    "अ": "a", "आ": "aa", "इ": "i", "ई": "ee", "उ": "u", "ऊ": "oo",
    "ऋ": "ri", "ॠ": "ree", "ऌ": "li", "ए": "e", "ऐ": "ai",
    "ओ": "o", "औ": "au", "ऑ": "o", "ऍ": "e", "ऎ": "e", "ऒ": "o",
}
MATRAS = {
    "ा": "aa", "ि": "i", "ी": "ee", "ु": "u", "ू": "oo",
    "ृ": "ri", "ॄ": "ree", "ॢ": "li", "े": "e", "ै": "ai",
    "ो": "o", "ौ": "au", "ॉ": "o", "ॅ": "e", "ॆ": "e", "ॊ": "o",
}
CONSONANTS = {
    "क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ng",
    "च": "ch", "छ": "chh", "ज": "j", "झ": "jh", "ञ": "ny",
    "ट": "t", "ठ": "th", "ड": "d", "ढ": "dh", "ण": "n",
    "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
    "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m",
    "य": "y", "र": "r", "ल": "l", "ळ": "l", "व": "v",
    "श": "sh", "ष": "sh", "स": "s", "ह": "h", "ऱ": "r", "ऴ": "zh",
    "क़": "q", "ख़": "kh", "ग़": "gh", "ज़": "z", "फ़": "f",
    "ड़": "d", "ढ़": "dh", "य़": "y",
}
DEVANAGARI_RUN_RE = re.compile(r"[\u0900-\u0963\u0966-\u097F]+")
DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
LATIN_RE = re.compile(r"[A-Za-z]")

HI_PLACEHOLDER_REPLACEMENTS = (
    (re.compile(r"संदर्भ-अर्थ"), "प्रसंग-अर्थ"),
    (re.compile(r"अर्थ-बोध"), "अर्थ"),
    (re.compile(r"सधुक्कड़ी"), "सरल भाषा"),
    (re.compile(r"का\s+भाव"), "का आशय"),
    (re.compile(r"\b(?:poetic|spiritual)\s+term\b", re.IGNORECASE), "काव्य-शब्द"),
    (re.compile(r"\bterm\s*:", re.IGNORECASE), "शब्द:"),
)
EN_PLACEHOLDER_REPLACEMENTS = (
    (re.compile(r"\bterm\s*:", re.IGNORECASE), "gloss:"),
    (re.compile(r"\b(?:spiritual|poetic)\s+(?:sense|term)\b", re.IGNORECASE), "meaning"),
)


def romanize(text):
    chars = list(unicodedata.normalize("NFC", str(text)))
    result = []
    index = 0
    while index < len(chars):
        char = chars[index]
        if char in VOWELS:
            result.append(VOWELS[char])
        elif char in CONSONANTS:
            base = CONSONANTS[char]
            following = index + 1
            while following < len(chars) and chars[following] == "\u093c":
                following += 1
            if following < len(chars):
                next_char = chars[following]
                if next_char == "्":
                    result.append(base)
                    index = following
                elif next_char in MATRAS:
                    result.append(base + MATRAS[next_char])
                    index = following
                else:
                    result.append(base + "a")
            else:
                result.append(base)
        elif char in MATRAS:
            result.append(MATRAS[char])
        elif char in ("ं", "ँ", "ङ"):
            result.append("n")
        elif char == "ः":
            result.append("h")
        elif char in ("\u093c", "्"):
            pass
        elif "०" <= char <= "९":
            result.append(str(ord(char) - ord("०")))
        elif DEVANAGARI_RE.match(char):
            pass
        else:
            result.append(char)
        index += 1
    output = "".join(result)
    output = re.sub(r"a+$", "a", output)
    output = re.sub(r"\s+([,.;:!?])", r"\1", output)
    return re.sub(r"\s+", " ", output).strip()


def romanize_english_gloss(text):
    output = str(text).replace("॥", ".").replace("।", ".")
    output = DEVANAGARI_RUN_RE.sub(lambda match: romanize(match.group(0)), output)
    output = DEVANAGARI_RE.sub("", output)
    output = re.sub(r"\s+([,.;:!?])", r"\1", output)
    return re.sub(r"\s+", " ", output).strip()


def repair_hindi_gloss(text):
    if text is None:
        return ""
    output = str(text).replace("॥", "।").strip()
    for pattern, replacement in HI_PLACEHOLDER_REPLACEMENTS:
        output = pattern.sub(replacement, output)

    def replace_pair(match):
        headword, definition = match.group(1), match.group(2)
        if "(" in definition or GLOSS_PLACEHOLDER_HI.search(definition):
            return match.group(0)
        if not is_circular_pair(headword, definition, "hi"):
            return match.group(0)
        key = headword.rstrip("'")
        replacement = HI_REPAIR_MAP.get(key)
        if not replacement:
            return match.group(0)
        return f"{headword} ({replacement})"

    output = PAREN_PAIR_RE.sub(replace_pair, output)
    return re.sub(r"\s+", " ", output).strip()


def repair_english_gloss(text):
    if text is None:
        return ""
    output = romanize_english_gloss(text)
    for pattern, replacement in EN_PLACEHOLDER_REPLACEMENTS:
        output = pattern.sub(replacement, output)

    def replace_pair(match):
        headword, definition = match.group(1), match.group(2)
        if "(" in definition or GLOSS_PLACEHOLDER_EN.search(definition):
            return match.group(0)
        if not is_circular_pair(headword, definition, "en"):
            return match.group(0)
        key = headword.rstrip("'")
        replacement = EN_REPAIR_MAP.get(key)
        if not replacement:
            return match.group(0)
        return f"{headword} ({replacement})"

    output = PAREN_PAIR_RE.sub(replace_pair, output)
    return re.sub(r"\s+", " ", output).strip()
