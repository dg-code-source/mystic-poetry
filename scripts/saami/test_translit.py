#!/usr/bin/env python3
"""Unit tests for scripts/saami/translit_sd_to_dev.py.

Covers:
  - All 52 canonical Perso-Arabic Sindhi letters (zero Arabic leakage, NFC output)
  - Unicode 5.0 Sindhi implosives (ॻ ॼ ॾ ॿ) & search folding
  - Crucial Sindhi ڪ (k) vs ک (kh) distinction and aspirated digraphs
  - Regression tests for Phase 1.1 smoke edge cases (medial يو/يا, trailing هه, aā)
  - 30+ gold word pairs cross-checked against standard Sindhi orthography and
    dli.language.0214 PDF pp. 21-24 (orthography only; Hardwani simplifies
    implosives, so canonical tests preserve ॻ ॼ ॾ ॿ while verifying search fold)
  - Strict-mode rejection of unmapped Arabic codepoints
  - Override dictionary precedence and punctuation/digit conversion
"""
from __future__ import annotations

import re
import sys
import unicodedata
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import translit_sd_to_dev as t

DOUBLE_MATRA_RE = re.compile(r"[\u093E-\u094C]{2}")


# 38 gold pairs: (perso_arabic_sindhi, expected_devanagari, expected_roman, note)
# Cross-checked against standard Sindhi orthography and dli.language.0214 pp. 21-24.
GOLD_PAIRS = [
    # Core implosives & distinctive Sindhi consonants (use_builtin_overrides=False)
    ("ٻ", "ॿ", "ɓ", "bilabial implosive U+097F"),
    ("ڄ", "ॼ", "ʄ", "palatal implosive U+097C"),
    ("ڏ", "ॾ", "ɗ", "retroflex/dental implosive U+097E"),
    ("ڳ", "ॻ", "ɠ", "velar implosive U+097B"),
    ("ڪ", "क", "k", "Sindhi swash kaf = unaspirated k"),
    ("ک", "ख", "kh", "Sindhi keheh = aspirated kh"),
    ("ٽ", "ट", "ṭ", "retroflex t"),
    ("ٺ", "ठ", "ṭh", "retroflex th"),
    ("ڊ", "ड", "ḍ", "retroflex d"),
    ("ڍ", "ढ", "ḍh", "retroflex dh"),
    ("ڻ", "ण", "ṇ", "retroflex n"),
    ("ڙ", "ड़", "ṛ", "retroflex flap r"),
    ("ڱ", "ङ", "ṅ", "velar nasal"),
    ("ڃ", "ञ", "ñ", "palatal nasal"),
    ("ڀ", "भ", "bh", "aspirated b"),
    ("ٿ", "थ", "th", "aspirated t"),
    ("ڌ", "ध", "dh", "aspirated d"),
    ("ڇ", "छ", "ch", "aspirated c"),
    ("ڦ", "फ", "ph", "aspirated p"),
    ("گه", "घ", "gh", "aspirated digraph gh"),
    ("جه", "झ", "jh", "aspirated digraph jh"),
    # Regression tests from 1.1 smoke
    ("ڏکيو", "ॾखियो", "ɗakhiyo", "medial يو avoids double matra ेो"),
    ("ٿيو", "थियो", "thiyo", "single-letter aspirate + يو"),
    ("دُنيا", "दुनिया", "duniyā", "vocalized medial يا avoids double matra"),
    ("دنيا", "दनिया", "daniyā", "unvocalized medial يا avoids double matra (flagged ambiguous)"),
    ("پيو", "पियो", "piyo", "medial يو after labial"),
    ("ڳالهه", "ॻालह", "ɠālah", "word-final double-he collapse"),
    ("ساهه", "साह", "sāh", "word-final double-he collapse"),
    ("واٽ", "वाट", "vāṭ", "consonantal و + ا avoids aā"),
    ("يار", "यार", "yār", "initial consonantal ي + ا avoids aā"),
    ("بازي", "बाज़ी", "bāzī", "C + ا avoids aā"),
    ("مايا", "माया", "māyā", "repeated C + ا"),
    # Gold vocabulary cross-checked against dli.language.0214 PDF pp. 21-24
    ("اَڻَ", "अण", "aṇa", "dli.language.0214 p.22"),
    ("ڪَلِپَتَ", "कलिपत", "kalipata", "dli.language.0214 p.22"),
    ("سِڌِ", "सिधि", "sidhi", "dli.language.0214 p.22"),
    ("ڏِسُ", "ॾिसु", "ɗisu", "dli.language.0214 p.22 (Hardwani simplifies to डिसु)"),
    ("سَودو", "सौदो", "saudo", "dli.language.0214 p.23"),
    ("ڪَرْتا", "कर्ता", "kartā", "explicit sukun maps to conjunct कर्ता"),
    ("ڪَرتا", "करता", "karatā", "dli.language.0214 p.21 (without explicit sukun)"),
    ("رَچي", "रची", "racī", "dli.language.0214 p.21"),
    ("قُدِرَت", "क़ुदिरत", "qudirat", "dli.language.0214 p.21"),
    ("ڌَرِتي", "धरिती", "dharitī", "dli.language.0214 p.24"),
    ("ڌَوَلُ", "धवलु", "dhavalu", "dli.language.0214 p.24"),
    ("آڪاسُ", "आकासु", "ākāsu", "dli.language.0214 p.24"),
    ("پَوَنُ", "पवनु", "pavanu", "dli.language.0214 p.24"),
    ("ڪَداچِت", "कदाचित", "kadācit", "dli.language.0214 p.24"),
    ("پَرِڪاس", "परिकास", "parikās", "dli.language.0214 p.24"),
    ("بيحَدِ", "बेहदि", "behadi", "dli.language.0214 p.24"),
]


class TranslitTests(unittest.TestCase):
    def test_all_52_sindhi_letters_zero_leakage(self):
        self.assertEqual(len(t.SINDHI_52_LETTERS), 52)
        for ch in t.SINDHI_52_LETTERS:
            res = t.transliterate_sd_to_dev(ch, use_builtin_overrides=False, strict=True)
            self.assertEqual(res.unmapped_chars, [], f"Unmapped in {ch!r}")
            self.assertIsNone(t.ARABIC_RANGE_RE.search(res.devanagari), f"Arabic leak dev: {ch!r} -> {res.devanagari!r}")
            self.assertIsNone(t.ARABIC_RANGE_RE.search(res.roman), f"Arabic leak rom: {ch!r} -> {res.roman!r}")
            self.assertIsNone(t.DEVA_RANGE_RE.search(res.roman), f"Deva leak rom: {ch!r} -> {res.roman!r}")
            self.assertEqual(res.devanagari, unicodedata.normalize("NFC", res.devanagari))

    def test_gold_pairs_without_overrides(self):
        self.assertGreaterEqual(len(GOLD_PAIRS), 30)
        for sd, exp_dev, exp_rom, note in GOLD_PAIRS:
            with self.subTest(sd=sd, note=note):
                res = t.transliterate_sd_to_dev(sd, use_builtin_overrides=False, strict=True)
                self.assertEqual(res.devanagari, exp_dev, f"{note}: {sd} -> {res.devanagari!r} != {exp_dev!r}")
                self.assertEqual(res.roman, exp_rom, f"{note}: {sd} -> {res.roman!r} != {exp_rom!r}")
                self.assertEqual(res.devanagari, unicodedata.normalize("NFC", res.devanagari))
                self.assertIsNone(DOUBLE_MATRA_RE.search(res.devanagari), f"Double matra in {res.devanagari!r}")
                self.assertNotIn("aā", res.roman, f"Double vowel aā in {res.roman!r}")
                self.assertIsNone(t.ARABIC_RANGE_RE.search(res.devanagari))
                self.assertIsNone(t.DEVA_RANGE_RE.search(res.roman))

    def test_builtin_overrides_and_custom_override(self):
        res = t.transliterate_sd_to_dev("ساميءَ جا سلوڪ", strict=True)
        self.assertEqual(res.devanagari, "सामीअ जा सलोक")
        self.assertEqual(res.roman, "sāmīa jā saloka")

        # External override supersedes builtin and rules (e.g., Phase 3 lexicon)
        res2 = t.transliterate_sd_to_dev(
            "هُوندو ڳِچيءَ",
            overrides={"هُوندو": ("हूंदो", "hūṁdo"), "ڳِچيءَ": ("ॻचीअ", "ɠacīa")},
            strict=True,
        )
        self.assertEqual(res2.devanagari, "हूंदो ॻचीअ")
        self.assertEqual(res2.roman, "hūṁdo ɠacīa")

    def test_verse_line_integrity(self):
        samples = [
            "اَڻَ هُوندي بازِي، تُنهنجي ڪري سِڌِ ٿِي۔",
            "ڪَلِپَتَ جي ڪَلَنڪَ سان، سامي تو ساجي،",
            "ٻيو ناھي، پاڻيءَ ۾ ڏيئي",
            "ڳالهه ڄاڻڻ ڏکيو آهي، ٻار واٽ وڃي",
        ]
        for line in samples:
            res = t.transliterate_sd_to_dev(line, strict=True)
            self.assertIsNone(t.ARABIC_RANGE_RE.search(res.devanagari))
            self.assertIsNone(t.ARABIC_RANGE_RE.search(res.roman))
            self.assertIsNone(t.DEVA_RANGE_RE.search(res.roman))
            self.assertIsNone(DOUBLE_MATRA_RE.search(res.devanagari), f"Double matra in {res.devanagari!r}")
            self.assertNotIn("aā", res.roman, f"Found aā in {res.roman!r}")

    def test_ambiguity_flagging(self):
        unvocalized = t.transliterate_sd_to_dev("ڪري", use_builtin_overrides=False)
        self.assertIn("ڪري", unvocalized.ambiguous_tokens)

        vocalized = t.transliterate_sd_to_dev("ڪَرِتا", use_builtin_overrides=False)
        self.assertEqual(vocalized.ambiguous_tokens, [])

    def test_punctuation_and_digits(self):
        res = t.transliterate_sd_to_dev("سلوڪ ۱، ۲؛ ۳؟ ۔", strict=True)
        self.assertEqual(res.devanagari, "सलोक १, २; ३? ।")
        self.assertEqual(res.roman, "saloka 1, 2; 3? .")

    def test_search_implosive_folding(self):
        self.assertEqual(t.fold_implosives_for_search("ॿिओ ॾिसु ॻालह ॼाण"), "बिओ डिसु गालह जाण")
        self.assertEqual(t.fold_implosives_for_search("ॿिओ"), "बिओ")
        self.assertEqual(t.fold_implosives_for_search("ॾिसु"), "डिसु")
        self.assertEqual(t.fold_implosives_for_search("ॻचीअ"), "गचीअ")
        self.assertEqual(t.fold_implosives_for_search("ॼाणण"), "जाणण")

    def test_strict_mode_rejects_unmapped_arabic(self):
        with self.assertRaises(ValueError):
            t.transliterate_sd_to_dev("\u060B", strict=True)  # Afghani sign (unmapped)

    def test_dli_simplification_matches_after_fold(self):
        # Verify our NFC implosive output folds directly to Hardwani's simplified spelling
        self.assertEqual(
            t.fold_implosives_for_search(t.transliterate_sd_to_dev("ڏِسُ", use_builtin_overrides=False).devanagari),
            "डिसु",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
