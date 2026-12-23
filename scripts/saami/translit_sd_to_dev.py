#!/usr/bin/env python3
"""Deterministic Perso-Arabic Sindhi -> Devanagari & Roman transliterator.

Internal ingestion tool for the Saami Ja Sloka corpus pipeline.
Never publishes Perso-Arabic script; all Devanagari outputs are NFC-normalized
and strictly confined to pure Devanagari (U+0900..U+097F) using Unicode 5.0
Sindhi implosive codepoints:
  ڳ -> ॻ (U+097B, gga)
  ڄ -> ॼ (U+097C, jja)
  ڏ -> ॾ (U+097E, ddda)
  ٻ -> ॿ (U+097F, bba)

Note on unvocalized Sindhi script:
Printed Sindhi often omits short-vowel diacritics (zabar/zer/pesh). This module
maps every letter deterministically using explicit diacritics when present,
supports an optional verified word-level override dictionary, and flags tokens
whose short vowels were inferred so Phase 1.3+ can proof them against PDF page
images and Devanagari witnesses.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Tuple

# Unicode ranges
ARABIC_RANGE_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RANGE_RE = re.compile(r"[\u0900-\u097F]")

# Diacritics (harakat / erab)
ZABAR = "\u064E"     # fatha (a)
ZER = "\u0650"       # kasra (i)
PESH = "\u064F"      # damma (u)
SHADDA = "\u0651"    # gemination
SUKUN = "\u0652"     # jazm / virama
TANWIN_AN = "\u064B" # fathatan (an)
TANWIN_IN = "\u064D" # kasratan (in)
TANWIN_UN = "\u064C" # dammatan (un)
DAGGER_ALIF = "\u0670"
SUPERSCRIPT_RE = re.compile(r"[\u0653-\u065F\u06D6-\u06ED]")
HARAKAT = {ZABAR, ZER, PESH, SHADDA, SUKUN, TANWIN_AN, TANWIN_IN, TANWIN_UN, DAGGER_ALIF}

# Independent Devanagari vowels vs dependent matras
INDEP_VOWEL = {
    "a": "अ",
    "aa": "आ",
    "i": "इ",
    "ii": "ई",
    "u": "उ",
    "uu": "ऊ",
    "e": "ए",
    "ai": "ऐ",
    "o": "ओ",
    "au": "औ",
    "an": "अं",
    "in": "इं",
    "un": "उं",
}
MATRA = {
    "a": "",
    "aa": "ा",
    "i": "ि",
    "ii": "ी",
    "u": "ु",
    "uu": "ू",
    "e": "े",
    "ai": "ै",
    "o": "ो",
    "au": "ौ",
    "an": "ं",
    "in": "िं",
    "un": "ुं",
}
ROMAN_VOWEL = {
    "a": "a",
    "aa": "ā",
    "i": "i",
    "ii": "ī",
    "u": "u",
    "uu": "ū",
    "e": "e",
    "ai": "ai",
    "o": "o",
    "au": "au",
    "an": "aṁ",
    "in": "iṁ",
    "un": "uṁ",
}

# Canonical 52-letter Sindhi consonant inventory (+ common variant codepoints).
# Crucial Sindhi distinction:
#   ڪ (U+06AA) = क (k, unaspirated)
#   ک (U+06A9) = ख (kh, aspirated)  <-- NOT Urdu/Persian /k/!
# Implosives use Unicode 5.0 Devanagari single-codepoint letters.
CONSONANT_MAP: Dict[str, Tuple[str, str]] = {
    # Labials
    "ب": ("ब", "b"),
    "ٻ": ("ॿ", "ɓ"),
    "ڀ": ("भ", "bh"),
    "پ": ("प", "p"),
    "ڦ": ("फ", "ph"),
    "ف": ("फ़", "f"),
    "م": ("म", "m"),
    # Dentals / Alveolars
    "ت": ("त", "t"),
    "ٿ": ("थ", "th"),
    "د": ("द", "d"),
    "ڌ": ("ध", "dh"),
    "ڏ": ("ॾ", "ɗ"),
    "ن": ("न", "n"),
    "ل": ("ल", "l"),
    "ر": ("र", "r"),
    # Retroflexes
    "ٽ": ("ट", "ṭ"),
    "ٺ": ("ठ", "ṭh"),
    "ڊ": ("ड", "ḍ"),
    "ڍ": ("ढ", "ḍh"),
    "ڻ": ("ण", "ṇ"),
    "ڙ": ("ड़", "ṛ"),
    # Palatals / Affricates
    "ج": ("ज", "j"),
    "ڄ": ("ॼ", "ʄ"),
    "ڃ": ("ञ", "ñ"),
    "چ": ("च", "c"),
    "ڇ": ("छ", "ch"),
    # Velars / Uvulars
    "ڪ": ("क", "k"),
    "ک": ("ख", "kh"),
    "گ": ("ग", "g"),
    "ڳ": ("ॻ", "ɠ"),
    "ڱ": ("ङ", "ṅ"),
    "ق": ("क़", "q"),
    "خ": ("ख़", "ḵh"),
    "غ": ("ग़", "ġh"),
    # Sibilants / Fricatives / Glottals (incl. Perso-Arabic loans)
    "ث": ("स", "s"),
    "س": ("स", "s"),
    "ص": ("स", "s"),
    "ش": ("श", "sh"),
    "ذ": ("ज़", "z"),
    "ز": ("ज़", "z"),
    "ض": ("ज़", "z"),
    "ظ": ("ज़", "z"),
    "ط": ("त", "t"),
    "ح": ("ह", "h"),
    "ه": ("ह", "h"),
    "ھ": ("ह", "h"),
    "ہ": ("ह", "h"),
    "ة": ("त", "t"),
    # Semivowels / Vowel-consonants when explicitly consonantal
    "و": ("व", "v"),
    "ي": ("य", "y"),
}

# Sindhi aspirated digraphs written with he / do-chashmi he (ھ / ه).
# Checked before single-consonant lookup so جھ -> झ and گھ -> घ.
ASPIRATE_DIGRAPHS: Dict[str, Tuple[str, str]] = {
    "جھ": ("झ", "jh"),
    "جه": ("झ", "jh"),
    "گھ": ("घ", "gh"),
    "گه": ("घ", "gh"),
    "بھ": ("भ", "bh"),
    "پھ": ("फ", "ph"),
    "تھ": ("थ", "th"),
    "ٹھ": ("ठ", "ṭh"),
    "ٽھ": ("ठ", "ṭh"),
    "چھ": ("छ", "ch"),
    "دھ": ("ध", "dh"),
    "ڈھ": ("ढ", "ḍh"),
    "ڊھ": ("ढ", "ḍh"),
    "ڑھ": ("ढ़", "ṛh"),
    "ڙھ": ("ढ़", "ṛh"),
    "کھ": ("ख", "kh"),
}

# Punctuation & digits normalization
PUNCT_MAP: Dict[str, Tuple[str, str]] = {
    "،": (",", ","),
    "؛": (";", ";"),
    "؟": ("?", "?"),
    "۔": ("।", "."),
    "٪": ("%", "%"),
    "٫": (".", "."),
    "٬": (",", ","),
    "\u200c": ("", ""),  # ZWNJ
    "\u200d": ("", ""),  # ZWJ
    "\u200e": ("", ""),  # LRM
    "\u200f": ("", ""),  # RLM
    "\u0640": ("", ""),  # tatweel / kashida
    "«": ('"', '"'),
    "»": ('"', '"'),
    "﴾": ("(", "("),
    "﴿": (")", ")"),
}

DIGIT_MAP: Dict[str, Tuple[str, str]] = {
    "۰": ("०", "0"), "۱": ("१", "1"), "۲": ("२", "2"), "۳": ("३", "3"), "۴": ("४", "4"),
    "۵": ("५", "5"), "۶": ("६", "6"), "۷": ("७", "7"), "۸": ("८", "8"), "۹": ("९", "9"),
    "٠": ("०", "0"), "١": ("१", "1"), "٢": ("२", "2"), "٣": ("३", "3"), "٤": ("४", "4"),
    "٥": ("५", "5"), "٦": ("६", "6"), "٧": ("७", "7"), "٨": ("८", "8"), "٩": ("९", "9"),
}

# Letter normalization for variant Arabic codepoints commonly produced by OCR/keyboards.
CHAR_NORM: Dict[str, str] = {
    "ی": "ي",   # Farsi/Urdu yeh -> Arabic/Sindhi yeh
    "ى": "ي",   # alef maqsura handled carefully below before fallback
    "ك": "ڪ",   # Arabic kaf in Sindhi OCR contexts -> Sindhi swash kaf
    "أ": "ا",
    "إ": "ا",
    "ٱ": "ا",
    "ۀ": "ه",
    "ۃ": "ة",
    "ؤ": "ؤ",
    "ئ": "ئ",
    "ں": "ں",
}

# Pre-seeded verified canonical Sindhi spellings (zero Arabic in values).
# Kept minimal here; bulk entries belong in data/saami/saami_lexicon.json (Phase 3).
BUILTIN_OVERRIDES: Dict[str, Tuple[str, str]] = {
    "سامي": ("सामी", "sāmī"),
    "ساميءَ": ("सामीअ", "sāmīa"),
    "سلوڪ": ("सलोक", "saloka"),
    "پاڻ": ("पाण", "pāṇa"),
    "پاڻي": ("पाणी", "pāṇī"),
    "پاڻيءَ": ("पाणीअ", "pāṇīa"),
    "آهي": ("आहे", "āhe"),
    "ٿيو": ("थियो", "thiyo"),
    "ٻيو": ("ॿिओ", "ɓio"),
    "ڏيئي": ("ॾेई", "ɗeī"),
    "سنسار": ("संसार", "sansāra"),
    "مايا": ("माया", "māyā"),
    "سپنو": ("सुपनो", "supno"),
    "سڀ": ("सभु", "sabhu"),
    "سچ": ("सच", "saca"),
    "جيئن": ("जीअं", "jīaṁ"),
    "تنهنجي": ("तुंहिंजी", "tuṁhiṁjī"),
    "پانهنجي": ("पांहिंजी", "pāṁhiṁjī"),
    "ستگرو": ("सतगुरु", "satguru"),
    "سڌ": ("सिधि", "sidhi"),
    "۾": ("में", "meṁ"),
    "جي": ("जी", "jī"),
    "جو": ("जो", "jo"),
    "جا": ("जा", "jā"),
    "سان": ("सां", "sāṁ"),
    "کان": ("खां", "khāṁ"),
    "کي": ("खे", "khe"),
    "تي": ("ते", "te"),
    "تون": ("तूं", "tūṁ"),
    "مان": ("मां", "māṁ"),
    "نه": ("न", "na"),
    "ن": ("न", "na"),
    "ت": ("त", "ta"),
    "تہ": ("त", "ta"),
    "۽": ("ऐं", "aiṁ"),
}

# Sindhi 52-letter canonical inventory (exported for unit tests).
SINDHI_52_LETTERS: Tuple[str, ...] = (
    "ا", "ب", "ٻ", "ڀ", "ت", "ٿ", "ٽ", "ٺ", "ث", "پ",
    "ج", "ڄ", "جه", "ڃ", "چ", "ڇ", "ح", "خ", "د", "ڌ",
    "ڊ", "ڍ", "ڏ", "ذ", "ر", "ڙ", "ز", "س", "ش", "ص",
    "ض", "ط", "ظ", "ع", "غ", "ف", "ڦ", "ق", "ڪ", "ک",
    "گ", "ڳ", "گه", "ڱ", "ل", "م", "ن", "ڻ", "و", "ه",
    "ء", "ي",
)

TOKEN_SPLIT_RE = re.compile(r"(\s+|[^\s]+)")
WORD_EDGE_RE = re.compile(r"^([،؛؟۔\"'“”‘’()\[\]{}«»﴾﴿.,;:!?—–\-]*)(.*?)([،؛؟۔\"'“”‘’()\[\]{}«»﴾﴿.,;:!?—–\-]*)$")


@dataclass
class TranslitResult:
    devanagari: str
    roman: str
    unmapped_chars: List[str] = field(default_factory=list)
    ambiguous_tokens: List[str] = field(default_factory=list)


def _normalize_arabic_word(word: str, *, preserve_final_maqsura: bool = True) -> str:
    """Normalize variant codepoints while retaining Sindhi-distinctive letters."""
    out: List[str] = []
    for i, ch in enumerate(word):
        if ch == "ى" and preserve_final_maqsura and i == len(word) - 1:
            out.append("ى")
            continue
        if SUPERSCRIPT_RE.match(ch):
            continue
        out.append(CHAR_NORM.get(ch, ch))
    return "".join(out)


def _strip_harakat(s: str) -> str:
    return "".join(ch for ch in s if ch not in HARAKAT)


def _read_harakat(chars: str, pos: int) -> Tuple[Optional[str], bool, int]:
    """Read consecutive diacritics after a base letter.

    Returns (vowel_key_or_None, has_shadda, next_pos).
    vowel_key is one of: 'a','i','u','an','in','un','sukun', or None.
    """
    vowel: Optional[str] = None
    shadda = False
    n = len(chars)
    while pos < n and chars[pos] in HARAKAT:
        d = chars[pos]
        if d == SHADDA:
            shadda = True
        elif d == ZABAR:
            vowel = "a"
        elif d == ZER:
            vowel = "i"
        elif d == PESH:
            vowel = "u"
        elif d == TANWIN_AN:
            vowel = "an"
        elif d == TANWIN_IN:
            vowel = "in"
        elif d == TANWIN_UN:
            vowel = "un"
        elif d == DAGGER_ALIF:
            vowel = "aa"
        elif d == SUKUN:
            vowel = "sukun"
        pos += 1
    return vowel, shadda, pos


def _emit_consonant(
    dev_out: List[str],
    rom_out: List[str],
    dev_c: str,
    rom_c: str,
    vowel: Optional[str],
    shadda: bool,
    *,
    is_final: bool,
) -> None:
    if shadda:
        dev_out.append(dev_c + "्" + dev_c)
        rom_out.append(rom_c + rom_c)
    else:
        dev_out.append(dev_c)
        rom_out.append(rom_c)

    if vowel == "sukun":
        dev_out.append("्")
    elif vowel is not None:
        dev_out.append(MATRA[vowel])
        rom_out.append(ROMAN_VOWEL[vowel])
    else:
        # Inherent 'a' is written without virama in Devanagari; in Roman omit final schwa
        # unless marked explicitly (keeps readable Sindhi/Hindi orthography).
        if not is_final:
            rom_out.append("a")


def _translit_word_rules(raw_word: str) -> Tuple[str, str, List[str], bool]:
    """Rule-based conversion of one normalized Sindhi word (no surrounding punctuation)."""
    word = _normalize_arabic_word(raw_word)
    dev_out: List[str] = []
    rom_out: List[str] = []
    unmapped: List[str] = []
    ambiguous = False

    # Collapse Sindhi word-final double-he (هه / هھ, e.g. ڳالهه -> ڳاله, ساهه -> ساه)
    # when not preceded by a space or solitary.
    if len(_strip_harakat(word)) >= 3 and word.endswith(("هه", "هھ", "ھه", "ھھ")):
        word = word[:-1]

    has_explicit_erab = any(ch in HARAKAT for ch in word)
    n = len(word)
    i = 0

    while i < n:
        ch = word[i]

        # Special single-char Sindhi token/form: ں (noon ghunna) -> nasalization
        if ch == "ں":
            dev_out.append("ं")
            rom_out.append("ṁ")
            i += 1
            continue

        # Alef maqsura at end of word -> ā
        if ch == "ى":
            dev_out.append("ा")
            rom_out.append("ā")
            i += 1
            continue

        # Bari ye (occasionally appears in OCR/loanwords) -> e
        if ch == "ے":
            if i == 0:
                dev_out.append(INDEP_VOWEL["e"])
            else:
                dev_out.append(MATRA["e"])
            rom_out.append("e")
            i += 1
            continue

        # Alif madda -> आ / ā
        if ch == "آ":
            _, _, i = _read_harakat(word, i + 1)
            dev_out.append(INDEP_VOWEL["aa"])
            rom_out.append(ROMAN_VOWEL["aa"])
            continue

        # Alif: initial vowel carrier or medial/final long ā
        if ch == "ا":
            v, _, next_i = _read_harakat(word, i + 1)
            if i == 0:
                # Initial ا followed by و or ي
                if next_i < n and word[next_i] == "و":
                    v_next, _, after_w = _read_harakat(word, next_i + 1)
                    if v == "a":
                        vk = "au"
                    elif v == "u":
                        vk = "uu"
                    else:
                        vk = "o"
                        if v is None:
                            ambiguous = True
                    dev_out.append(INDEP_VOWEL[vk])
                    rom_out.append(ROMAN_VOWEL[vk])
                    i = after_w
                    continue
                if next_i < n and word[next_i] == "ي":
                    v_next, _, after_y = _read_harakat(word, next_i + 1)
                    if v == "a":
                        vk = "ai"
                    elif v == "i":
                        vk = "ii"
                    else:
                        vk = "e"
                        if v is None:
                            ambiguous = True
                    dev_out.append(INDEP_VOWEL[vk])
                    rom_out.append(ROMAN_VOWEL[vk])
                    i = after_y
                    continue
                vk = v if v in INDEP_VOWEL else "a"
                if v is None:
                    ambiguous = True
                dev_out.append(INDEP_VOWEL[vk])
                rom_out.append(ROMAN_VOWEL[vk])
            else:
                if v == "an":
                    dev_out.append("ां")
                    rom_out.append("āṁ")
                else:
                    dev_out.append("ा")
                    rom_out.append("ā")
            i = next_i
            continue

        # Ayn: treat as vowel carrier
        if ch == "ع":
            v, _, next_i = _read_harakat(word, i + 1)
            if i == 0:
                vk = v if v in INDEP_VOWEL else "a"
                if v is None:
                    ambiguous = True
                dev_out.append(INDEP_VOWEL[vk])
                rom_out.append(ROMAN_VOWEL[vk])
            elif v in MATRA:
                dev_out.append(MATRA[v])
                rom_out.append(ROMAN_VOWEL[v])
            i = next_i
            continue

        # Hamza forms (Sindhi oblique marker ءَ, ءِ, ءُ, plus ئ and ؤ)
        if ch == "ء":
            v, _, next_i = _read_harakat(word, i + 1)
            vk = v if v in INDEP_VOWEL else "a"
            dev_out.append(INDEP_VOWEL[vk])
            rom_out.append(ROMAN_VOWEL[vk])
            i = next_i
            continue

        if ch == "ؤ":
            v, _, next_i = _read_harakat(word, i + 1)
            vk = v if v in ("u", "uu", "o", "au") else "o"
            dev_out.append(INDEP_VOWEL[vk])
            rom_out.append(ROMAN_VOWEL[vk])
            i = next_i
            continue

        if ch == "ئ":
            v, _, next_i = _read_harakat(word, i + 1)
            if next_i < n and word[next_i] == "ي":
                _, _, after_y = _read_harakat(word, next_i + 1)
                dev_out.append(INDEP_VOWEL["ii"])
                rom_out.append(ROMAN_VOWEL["ii"])
                i = after_y
                continue
            vk = v if v in INDEP_VOWEL else "i"
            dev_out.append(INDEP_VOWEL[vk])
            rom_out.append(ROMAN_VOWEL[vk])
            i = next_i
            continue

        # Noon followed by word end? In Sindhi, final -ن after long vowel is often nasalization
        # only when verified via lexicon; keep plain न by default so we don't corrupt ن/तन/मन.

        # Aspirated digraphs (e.g., جھ -> झ, گھ -> घ).
        # Avoid consuming final ه when preceded by standalone ج/گ if erab sits between them.
        if i + 1 < n and word[i : i + 2] in ASPIRATE_DIGRAPHS:
            dg = word[i : i + 2]
            dev_c, rom_c = ASPIRATE_DIGRAPHS[dg]
            v, sh, next_i = _read_harakat(word, i + 2)
            # Lookahead for long alif (ا) right after digraph so Roman emits 'ā', not 'aā'
            if v in (None, "a") and next_i < n and word[next_i] == "ا":
                v_a, _, after_a = _read_harakat(word, next_i + 1)
                vk = "aa" if v_a != "an" else "an"
                if sh:
                    dev_out.append(dev_c + "्" + dev_c)
                    rom_out.append(rom_c + rom_c)
                else:
                    dev_out.append(dev_c)
                    rom_out.append(rom_c)
                dev_out.append("ां" if vk == "an" else MATRA["aa"])
                rom_out.append("āṁ" if vk == "an" else ROMAN_VOWEL["aa"])
                i = after_a
                continue
            # Lookahead for vowel-letter و / ي right after digraph
            if v in (None, "a", "u") and next_i < n and word[next_i] == "و":
                v_w, sh_w, after_w = _read_harakat(word, next_i + 1)
                if not sh_w and (v_w is None or after_w == n):
                    vk = "au" if v == "a" else ("uu" if v == "u" else "o")
                    dev_out.append(dev_c + MATRA[vk])
                    rom_out.append(rom_c + ROMAN_VOWEL[vk])
                    i = after_w
                    continue
            # Also check Aspirate Digraph + ي followed by ا / و (e.g. ٿيو -> थियो)
            if v in (None, "a", "i") and next_i < n and word[next_i] == "ي":
                v_y, sh_y, after_y = _read_harakat(word, next_i + 1)
                if not sh_y and v_y is None and after_y < n and word[after_y] in ("ا", "و"):
                    dev_out.append((dev_c + "्" if sh else "") + dev_c + ("" if v == "a" else MATRA["i"]))
                    rom_out.append((rom_c if sh else "") + rom_c + ("a" if v == "a" else "i"))
                    if v is None:
                        ambiguous = True
                    i = next_i
                    continue
                if not sh_y and v_y is None:
                    vk = "ai" if v == "a" else ("ii" if after_y == n else "e")
                    dev_out.append(dev_c + MATRA[vk])
                    rom_out.append(rom_c + ROMAN_VOWEL[vk])
                    i = after_y
                    continue
            _emit_consonant(dev_out, rom_out, dev_c, rom_c, v, sh, is_final=(next_i == n))
            i = next_i
            continue

        # Vowel-letter و / ي handling when word-medial/final as mater lectionis
        if ch == "و":
            v, sh, next_i = _read_harakat(word, i + 1)
            if i == 0 or sh or v in ("a", "i", "u"):
                # Peek long alif (ا) after consonantal و so Roman emits 'vā', not 'vaā'
                if v in (None, "a") and next_i < n and word[next_i] == "ا":
                    v_a, _, after_a = _read_harakat(word, next_i + 1)
                    dev_out.append(("व्" if sh else "") + "व" + ("ां" if v_a == "an" else MATRA["aa"]))
                    rom_out.append(("vv" if sh else "v") + ("āṁ" if v_a == "an" else ROMAN_VOWEL["aa"]))
                    i = after_a
                    continue
                # Consonantal व
                _emit_consonant(dev_out, rom_out, "व", "v", v, sh, is_final=(next_i == n))
            else:
                dev_out.append(MATRA["o"])
                rom_out.append(ROMAN_VOWEL["o"])
                if next_i != n:
                    ambiguous = True
            i = next_i
            continue

        if ch == "ي":
            v, sh, next_i = _read_harakat(word, i + 1)
            if i == 0 or sh or v in ("a", "i", "u"):
                # Peek long alif (ا) after consonantal ي so Roman emits 'yā', not 'yaā'
                if v in (None, "a") and next_i < n and word[next_i] == "ا":
                    v_a, _, after_a = _read_harakat(word, next_i + 1)
                    dev_out.append(("य्" if sh else "") + "य" + ("ां" if v_a == "an" else MATRA["aa"]))
                    rom_out.append(("yy" if sh else "y") + ("āṁ" if v_a == "an" else ROMAN_VOWEL["aa"]))
                    i = after_a
                    continue
                _emit_consonant(dev_out, rom_out, "य", "y", v, sh, is_final=(next_i == n))
            elif next_i < n and word[next_i] in ("ا", "و"):
                # Word-medial ي followed by ا/و (e.g. دنيا -> दुनिया, ڏکيو -> ॾखियो):
                # act as consonant य (avoiding double matras like ेा / ेो).
                nxt = word[next_i]
                v_n, sh_n, after_n = _read_harakat(word, next_i + 1)
                if nxt == "ا" and not sh_n:
                    dev_out.append("य" + ("ां" if v_n == "an" else MATRA["aa"]))
                    rom_out.append("y" + ("āṁ" if v_n == "an" else ROMAN_VOWEL["aa"]))
                    i = after_n
                    continue
                if nxt == "و" and not sh_n and v_n is None:
                    dev_out.append("य" + MATRA["o"])
                    rom_out.append("y" + ROMAN_VOWEL["o"])
                    ambiguous = True
                    i = after_n
                    continue
                _emit_consonant(dev_out, rom_out, "य", "y", v, sh, is_final=False)
            elif next_i == n:
                dev_out.append(MATRA["ii"])
                rom_out.append(ROMAN_VOWEL["ii"])
            else:
                dev_out.append(MATRA["e"])
                rom_out.append(ROMAN_VOWEL["e"])
                ambiguous = True
            i = next_i
            continue

        # Single consonant from Sindhi 52-letter inventory (+ Perso-Arabic loans)
        if ch in CONSONANT_MAP:
            dev_c, rom_c = CONSONANT_MAP[ch]
            v, sh, next_i = _read_harakat(word, i + 1)

            # Peek long alif (ا) immediately following consonant so Roman emits 'ā', not 'aā'
            if v in (None, "a") and next_i < n and word[next_i] == "ا":
                v_a, _, after_a = _read_harakat(word, next_i + 1)
                if sh:
                    dev_out.append(dev_c + "्" + dev_c)
                    rom_out.append(rom_c + rom_c)
                else:
                    dev_out.append(dev_c)
                    rom_out.append(rom_c)
                if v_a == "an":
                    dev_out.append("ां")
                    rom_out.append("āṁ")
                else:
                    dev_out.append(MATRA["aa"])
                    rom_out.append(ROMAN_VOWEL["aa"])
                i = after_a
                continue

            # Peek vowel-letter و immediately following consonant (when consonant has no sukun/erab conflict)
            if v in (None, "a", "u") and next_i < n and word[next_i] == "و":
                v_w, sh_w, after_w = _read_harakat(word, next_i + 1)
                if not sh_w and v_w is None:
                    vk = "au" if v == "a" else ("uu" if v == "u" else "o")
                    if v is None:
                        ambiguous = True
                    if sh:
                        dev_out.append(dev_c + "्" + dev_c)
                        rom_out.append(rom_c + rom_c)
                    else:
                        dev_out.append(dev_c)
                        rom_out.append(rom_c)
                    dev_out.append(MATRA[vk])
                    rom_out.append(ROMAN_VOWEL[vk])
                    i = after_w
                    continue

            # Peek vowel-letter ي immediately following consonant
            if v in (None, "a", "i") and next_i < n and word[next_i] == "ي":
                v_y, sh_y, after_y = _read_harakat(word, next_i + 1)
                # If ي is immediately followed by ا or و (e.g. ڏکيو -> ॾखियो, دنيا -> दुनिया),
                # emit short 'ि' on this consonant and leave ي to render as य + vowel.
                if not sh_y and v_y is None and after_y < n and word[after_y] in ("ا", "و"):
                    if sh:
                        dev_out.append(dev_c + "्" + dev_c)
                        rom_out.append(rom_c + rom_c)
                    else:
                        dev_out.append(dev_c)
                        rom_out.append(rom_c)
                    if v == "a":
                        dev_out.append(MATRA["a"])
                        rom_out.append(ROMAN_VOWEL["a"])
                    else:
                        dev_out.append(MATRA["i"])
                        rom_out.append(ROMAN_VOWEL["i"])
                        if v is None:
                            ambiguous = True
                    i = next_i
                    continue
                if not sh_y and v_y is None:
                    if v == "a":
                        vk = "ai"
                    elif v == "i":
                        vk = "ii"
                    elif after_y == n:
                        vk = "ii"
                    else:
                        vk = "e"
                        ambiguous = True
                    if sh:
                        dev_out.append(dev_c + "्" + dev_c)
                        rom_out.append(rom_c + rom_c)
                    else:
                        dev_out.append(dev_c)
                        rom_out.append(rom_c)
                    dev_out.append(MATRA[vk])
                    rom_out.append(ROMAN_VOWEL[vk])
                    i = after_y
                    continue

            # Unvocalized word-final ه in Sindhi is often short -a/-u/-o or silent;
            # keep explicit ह only when solitary or preceded by vowel diacritic, else flag.
            _emit_consonant(dev_out, rom_out, dev_c, rom_c, v, sh, is_final=(next_i == n))
            i = next_i
            continue

        # Stray combining diacritic
        if ch in HARAKAT:
            i += 1
            continue

        # Digits & punctuation
        if ch in DIGIT_MAP:
            dev_d, rom_d = DIGIT_MAP[ch]
            dev_out.append(dev_d)
            rom_out.append(rom_d)
            i += 1
            continue

        if ch in PUNCT_MAP:
            dev_p, rom_p = PUNCT_MAP[ch]
            dev_out.append(dev_p)
            rom_out.append(rom_p)
            i += 1
            continue

        # Already ASCII / Latin / Devanagari passthrough
        if ch.isascii() or DEVA_RANGE_RE.match(ch):
            dev_out.append(ch)
            rom_out.append(ch)
            i += 1
            continue

        # Unmapped Arabic or unexpected character
        unmapped.append(f"{ch!r}(U+{ord(ch):04X})")
        i += 1

    # Flag unvocalized multi-consonant words lacking explicit short vowels
    if not has_explicit_erab and len(_strip_harakat(word)) >= 2:
        ambiguous = True

    dev_str = unicodedata.normalize("NFC", "".join(dev_out))
    rom_str = unicodedata.normalize("NFC", "".join(rom_out))
    return dev_str, rom_str, unmapped, ambiguous


def _map_punct(s: str) -> Tuple[str, str]:
    dev_parts: List[str] = []
    rom_parts: List[str] = []
    for ch in s:
        if ch in PUNCT_MAP:
            dp, rp = PUNCT_MAP[ch]
            dev_parts.append(dp)
            rom_parts.append(rp)
        elif ch in DIGIT_MAP:
            dd, rd = DIGIT_MAP[ch]
            dev_parts.append(dd)
            rom_parts.append(rd)
        else:
            dev_parts.append(ch)
            rom_parts.append(ch)
    return "".join(dev_parts), "".join(rom_parts)


def transliterate_sd_to_dev(
    text: str,
    *,
    overrides: Optional[Mapping[str, Tuple[str, str]]] = None,
    use_builtin_overrides: bool = True,
    strict: bool = True,
) -> TranslitResult:
    """Convert Perso-Arabic Sindhi text to pure NFC Devanagari + Roman.

    Args:
        text: Input Sindhi string (Perso-Arabic).
        overrides: Optional verified word -> (devanagari, roman) mapping.
        use_builtin_overrides: Apply curated BUILTIN_OVERRIDES seed map.
        strict: Raise ValueError if any Arabic codepoint remains in output.
    """
    merged_overrides: Dict[str, Tuple[str, str]] = {}
    if use_builtin_overrides:
        for k, v in BUILTIN_OVERRIDES.items():
            merged_overrides[_normalize_arabic_word(k)] = v
    if overrides:
        for k, v in overrides.items():
            merged_overrides[_normalize_arabic_word(k)] = v

    # Secondary stripped-harakat lookup only for unambiguous overrides
    stripped_overrides: Dict[str, Tuple[str, str]] = {}
    for k, v in merged_overrides.items():
        sk = _strip_harakat(k)
        stripped_overrides.setdefault(sk, v)

    dev_tokens: List[str] = []
    rom_tokens: List[str] = []
    unmapped_all: List[str] = []
    ambiguous_all: List[str] = []

    for tok in TOKEN_SPLIT_RE.findall(text):
        if not tok:
            continue
        if tok.isspace():
            dev_tokens.append(tok)
            rom_tokens.append(tok)
            continue

        m = WORD_EDGE_RE.match(tok)
        lead, core, trail = m.groups() if m else ("", tok, "")
        lead_dev, lead_rom = _map_punct(lead)
        trail_dev, trail_rom = _map_punct(trail)

        if not core:
            dev_tokens.append(lead_dev + trail_dev)
            rom_tokens.append(lead_rom + trail_rom)
            continue

        norm_core = _normalize_arabic_word(core)
        hit = merged_overrides.get(norm_core) or stripped_overrides.get(_strip_harakat(norm_core))
        if hit:
            c_dev, c_rom = hit
            dev_tokens.append(lead_dev + unicodedata.normalize("NFC", c_dev) + trail_dev)
            rom_tokens.append(lead_rom + unicodedata.normalize("NFC", c_rom) + trail_rom)
            continue

        c_dev, c_rom, unmapped, ambiguous = _translit_word_rules(core)
        if unmapped:
            unmapped_all.extend(unmapped)
        if ambiguous:
            ambiguous_all.append(core)
        dev_tokens.append(lead_dev + c_dev + trail_dev)
        rom_tokens.append(lead_rom + c_rom + trail_rom)

    dev_final = unicodedata.normalize("NFC", "".join(dev_tokens))
    rom_final = unicodedata.normalize("NFC", "".join(rom_tokens))

    if strict:
        leaked_dev = ARABIC_RANGE_RE.findall(dev_final)
        leaked_rom = ARABIC_RANGE_RE.findall(rom_final)
        leaked_deva_in_rom = DEVA_RANGE_RE.findall(rom_final)
        if unmapped_all or leaked_dev or leaked_rom:
            raise ValueError(
                f"Arabic/unmapped leakage detected: unmapped={unmapped_all}, "
                f"leaked_dev={leaked_dev}, leaked_rom={leaked_rom}"
            )
        if leaked_deva_in_rom:
            raise ValueError(f"Devanagari leaked into Roman output: {leaked_deva_in_rom}")

    return TranslitResult(
        devanagari=dev_final,
        roman=rom_final,
        unmapped_chars=unmapped_all,
        ambiguous_tokens=ambiguous_all,
    )


def fold_implosives_for_search(text: str) -> str:
    """Fold Unicode 5.0 Sindhi implosives to plain Devanagari for search matching."""
    return (
        text.replace("ॻ", "ग")
        .replace("ॼ", "ज")
        .replace("ॾ", "ड")
        .replace("ॿ", "ब")
    )


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Transliterate Perso-Arabic Sindhi to pure Devanagari + Roman.")
    parser.add_argument("--text", help="Inline Sindhi text to transliterate.")
    parser.add_argument("--no-overrides", action="store_true", help="Disable BUILTIN_OVERRIDES seed map.")
    parser.add_argument("--json", action="store_true", help="Output JSON object.")
    args = parser.parse_args(argv)

    if args.text is None:
        raw = sys.stdin.read()
    else:
        raw = args.text

    res = transliterate_sd_to_dev(raw, use_builtin_overrides=not args.no_overrides)
    if args.json:
        print(json.dumps({
            "devanagari": res.devanagari,
            "roman": res.roman,
            "unmapped_chars": res.unmapped_chars,
            "ambiguous_tokens": res.ambiguous_tokens,
        }, ensure_ascii=False, indent=2))
    else:
        print("DEV:", res.devanagari)
        print("ROM:", res.roman)
        if res.ambiguous_tokens:
            print("AMBIGUOUS:", ", ".join(res.ambiguous_tokens))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
