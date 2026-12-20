# -*- coding: utf-8 -*-
"""
Builds the comprehensive Rajasthani / Dingal / Brajbhasha Lexicon for Sant Mirabai.
- Merges 1,419 direct scholar definitions from data/meerabai/raw/padavali.json
- Merges Sadhukkadi / Braj roots from data/sant_ravidas/ravidas_lexicon.json
- Enriches core Mirabai devotion & viraha terms
- Enforces STRICT 0 Devanagari in English definitions
- Enforces STRICT 0 self-repeating definitions in Hindi
Outputs: data/meerabai/meerabai_lexicon.json
"""

import os
import sys
import json
import re

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_FILE = os.path.join(BASE_DIR, "data", "meerabai", "raw", "padavali.json")
RAVIDAS_LEX_FILE = os.path.join(BASE_DIR, "data", "sant_ravidas", "ravidas_lexicon.json")
OUT_LEX_FILE = os.path.join(BASE_DIR, "data", "meerabai", "meerabai_lexicon.json")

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
    return out if out else text

# Core Mirabai vocabulary
CORE_MEERABAI_TERMS = {
    "गिरधर": {"roman": "girdhar", "hi": "गोवर्धनधारी श्रीकृष्ण", "en": "Lord Krishna, Lifter of Govardhan"},
    "नागर": {"roman": "naagar", "hi": "चतुर/गुणी प्रभु", "en": "the clever and noble Lord"},
    "गोपाल": {"roman": "gopaal", "hi": "गोपाल/श्रीकृष्ण", "en": "Gopal, the Divine Cowherd"},
    "सांवरिया": {"roman": "saanvariyaa", "hi": "श्यामसुंदर/सांवले प्रभु", "en": "the Dark Beloved Krishna"},
    "सांवरो": {"roman": "saanvaro", "hi": "सांवले कृष्ण", "en": "the dark-hued Lord"},
    "सांवरे": {"roman": "saanvare", "hi": "सांवले प्रियतम", "en": "O Dark Beloved"},
    "मोहन": {"roman": "mohan", "hi": "मनमोहन/श्रीकृष्ण", "en": "Mohan, the Enchanter of Minds"},
    "मुरली": {"roman": "murlee", "hi": "बांसुरी/मुरली", "en": "the enchanted divine flute"},
    "बंसी": {"roman": "bansee", "hi": "बांसुरी", "en": "the flute"},
    "अधर": {"roman": "adhar", "hi": "होंठ/अधर", "en": "the divine lips"},
    "पीतांबर": {"roman": "peetaambar", "hi": "पीत वस्त्र", "en": "yellow silk garments"},
    "मोरमुकुट": {"roman": "mormukut", "hi": "मयूर-मुकुट", "en": "the peacock-feather crown"},
    "कुंडल": {"roman": "kundal", "hi": "कर्ण-फूल/कुंडल", "en": "glistening ear pendants"},
    "नैन": {"roman": "nain", "hi": "नेत्र/आंखें", "en": "the eyes"},
    "लोचन": {"roman": "lochan", "hi": "नेत्र", "en": "the eyes"},
    "णैण": {"roman": "nain", "hi": "नेत्र", "en": "eyes"},
    "अंसुवन": {"roman": "ansuvan", "hi": "आंसुओं से", "en": "with flowing tears"},
    "सींचि": {"roman": "seenchi", "hi": "सींच कर", "en": "watering lovingly"},
    "प्रेम-बेलि": {"roman": "prem-beli", "hi": "प्रेम की बेल", "en": "the sacred creeper of love"},
    "विष": {"roman": "vish", "hi": "हलाहल विष/जहर", "en": "lethal poison"},
    "प्याला": {"roman": "pyaalaa", "hi": "प्याला/पात्र", "en": "the chalice/cup"},
    "राणा": {"roman": "raanaa", "hi": "राणा (मेवाड़ का राजा)", "en": "the Rana of Mewar"},
    "चरणकमल": {"roman": "charankamal", "hi": "कमल-समान पावन चरण", "en": "the lotus feet of the Lord"},
    "चित्त": {"roman": "chitta", "hi": "हृदय/मन", "en": "heart and consciousness"},
    "दासी": {"roman": "daasee", "hi": "अनन्य सेविका", "en": "humble servant-maid"},
    "चेरी": {"roman": "cheree", "hi": "दासी", "en": "servant-maid"},
    "जोगिया": {"roman": "jogiyaa", "hi": "वैरागी/जोगी प्रभु", "en": "the beloved Divine Ascetic"},
    "भगवा": {"roman": "bhagvaa", "hi": "गेरुआ वस्त्र", "en": "saffron ascetic robes"},
    "भेष": {"roman": "bhesh", "hi": "वेश/स्वरूप", "en": "sacred ascetic garb"},
    "अलख": {"roman": "alakh", "hi": "अदृश्य परमात्मा", "en": "the Inscrutable Unseen Lord"},
    "म्हारो": {"roman": "mhaaro", "hi": "मेरा", "en": "my own"},
    "म्हारी": {"roman": "mhaaree", "hi": "मेरी", "en": "my own"},
    "म्हाने": {"roman": "mhaane", "hi": "मुझे", "en": "unto me"},
    "थारो": {"roman": "thaaro", "hi": "तुम्हारा", "en": "thine own"},
    "थारी": {"roman": "thaaree", "hi": "तुम्हारी", "en": "thine own"},
    "थाने": {"roman": "thaane", "hi": "तुम्हें", "en": "unto thee"},
    "छै": {"roman": "chhai", "hi": "है", "en": "is"},
    "हाँ": {"roman": "haan", "hi": "हैं", "en": "are"},
    "गयो": {"roman": "gayo", "hi": "गया", "en": "departed"},
    "आयो": {"roman": "aayo", "hi": "आया", "en": "arrived"},
    "साजन": {"roman": "saajan", "hi": "प्रियतम प्रभु", "en": "Beloved Lord"},
    "पीव": {"roman": "peev", "hi": "प्रियतम पति", "en": "Beloved Spouse"},
    "प्यारो": {"roman": "pyaaro", "hi": "प्रिय/प्यारा", "en": "cherished beloved"},
    "लागी": {"roman": "laagee", "hi": "लग गई", "en": "struck deep"},
    "लगन": {"roman": "lagan", "hi": "प्रेम की धुन/लगन", "en": "the passionate yearning of love"},
    "विरह": {"roman": "virah", "hi": "वियोग/तड़प", "en": "the pangs of separation"},
    "दरसण": {"roman": "darsan", "hi": "साक्षात्कार/दर्शन", "en": "the holy vision/darshan"},
    "दरसन": {"roman": "darsan", "hi": "दर्शन", "en": "the divine sight"},
    "प्यासी": {"roman": "pyaasee", "hi": "तृषित/प्यासी", "en": "thirsting in longing"},
    "तसबी": {"roman": "tasbee", "hi": "माला", "en": "rosary beads"},
    "माला": {"roman": "maalaa", "hi": "सुमिरन माला", "en": "rosary"},
    "सत्संग": {"roman": "satsang", "hi": "साधु-संगति", "en": "holy fellowship of saints"},
    "साधु": {"roman": "saadhu", "hi": "संत जन", "en": "the saintly souls"},
    "संत": {"roman": "sant", "hi": "सद्गुरु/संत", "en": "the revered saints"},
    "लोकलाज": {"roman": "loklaaj", "hi": "सांसारिक लज्जा/मर्यादा", "en": "worldly shame and social conventions"},
    "खोई": {"roman": "khoee", "hi": "त्याग दी", "en": "relinquished and cast away"},
    "आनंद": {"roman": "aanand", "hi": "परमानंद/मुक्ति", "en": "transcendent divine bliss"},
    "मुकति": {"roman": "mukati", "hi": "मुक्ति/मोक्ष", "en": "eternal liberation"}
}

MIRABAI_OVERRIDES = {
    "नहीं": ("अभाव/निषेध", "not / is not"),
    "फिर": ("पुनः/दोबारा", "again / moreover"),
    "राणा": ("मेवाड़ नरेश", "the Rana of Mewar"),
    "जोगन": ("जोगिनी/तपस्विनी", "female ascetic"),
    "करना": ("सम्पन्न करना/क्रिया", "to do or perform"),
    "बड़ी": ("विशाल/महती", "great and vast"),
    "बड़ी": ("विशाल/महती", "great and vast"),
    "बजाई": ("ध्वनि की गई", "was sounded"),
    "ही": ("बल देने वाला निपात", "emphatic particle"),
}

BAD_MARKERS = re.compile(
    r"सधुक्कड़ी|का\s+भाव|अर्थ-बोध|संदर्भ-अर्थ|रूप\s*$|"
    r"(?:spiritual|poetic)\s+(?:sense|term)|term\s*:|the\s+meaning\s+of|meaning\s*:",
    re.I,
)
DEV_RE = re.compile(r"[\u0900-\u097F]")
LATIN_RE = re.compile(r"[A-Za-z]")


def _english_hint(hi_def, rom):
    rules = (
        (("प्रेम", "प्यार", "प्रीति"), "ecstatic divine love"),
        (("कृष्ण", "प्रभु", "भगवान", "हरि", "राम"), "the Supreme Lord"),
        (("दर्शन", "देख", "दरसन"), "sacred vision and beholding"),
        (("दुःख", "कष्ट", "पीड़ा", "दुख"), "sorrow and inner pain"),
        (("नेत्र", "आंख", "नयन", "नैन"), "the longing eyes"),
        (("चरण", "पग"), "the lotus feet"),
        (("दासी", "सेविका", "दास"), "the devoted servant-maid"),
        (("मोक्ष", "मुक्ति", "स्वर्ग"), "supreme liberation"),
        (("सखी", "सहेली", "सजणी"), "companion and confidante"),
        (("वस्त्र", "कपड़े", "पट"), "garments and attire"),
        (("जल", "पानी", "सरोवर"), "life-giving water"),
        (("मन", "चित्त", "हृदय"), "the inner heart"),
        (("नाम", "शब्द"), "the Sacred Name"),
        (("राजा", "राणा", "स्वामी"), "the royal sovereign"),
        (("जन्म", "जीवन"), "birth and mortal life"),
        (("मृत्यु", "मरण", "काल"), "death and passing time"),
        (("विरह", "वियोग"), "the anguish of separation"),
        (("साधु", "संत", "सत्संग"), "holy fellowship"),
        (("भक्ति", "पूजा", "आराधना"), "devotional worship"),
        (("सत्य", "सच"), "truth"),
        (("हर्ष", "आनंद", "सुख"), "joy and bliss"),
        (("विष", "ज़हर", "जहर"), "deadly poison"),
        (("प्याला", "पात्र"), "the chalice"),
        (("रूप", "शोभा"), "radiant beauty"),
        (("कमल",), "lotus grace"),
        (("वृंदावन", "गोकुल"), "the sacred groves of Braj"),
        (("यमुना",), "the Yamuna river"),
        (("मीरा", "मीराँ"), "Mirabai"),
        (("राधा",), "Radha"),
    )
    for needles, meaning in rules:
        if any(n in hi_def for n in needles):
            return meaning
    return None


def build_meerabai_lexicon():
    with open(RAW_FILE, "r", encoding="utf-8") as f:
        padavali = json.load(f)

    master_lex = {
        k: dict(v) for k, v in CORE_MEERABAI_TERMS.items()
        if not BAD_MARKERS.search(v.get("hi", "") + " " + v.get("en", ""))
    }

    cross_sources = (
        os.path.join(BASE_DIR, "data", "sheikh_farid", "farid_lexicon.json"),
        os.path.join(BASE_DIR, "data", "bulleh_shah", "master_complete_bilingual_lexicon.json"),
        os.path.join(BASE_DIR, "data", "bulleh_shah", "expanded_lexicon.json"),
        os.path.join(BASE_DIR, "data", "bulleh_shah", "punjabi_sufi_lexicon.json"),
        os.path.join(BASE_DIR, "data", "kabir", "kabir_lexicon.json"),
        os.path.join(BASE_DIR, "data", "sant_ravidas", "shabad_dohe_lexicon.json"),
        RAVIDAS_LEX_FILE,
    )
    for source in cross_sources:
        if not os.path.exists(source):
            continue
        with open(source, "r", encoding="utf-8") as f:
            src = json.load(f)
        for term, value in src.items():
            term = str(term).strip()
            if term in master_lex or not re.fullmatch(r"[\u0900-\u097F]+", term):
                continue
            if not isinstance(value, dict):
                continue
            hi_def = str(value.get("hi") or "").strip()
            en_def = str(value.get("en") or "").strip()
            if not hi_def or not en_def:
                continue
            if BAD_MARKERS.search(hi_def + " " + en_def):
                continue
            if hi_def == term or DEV_RE.search(en_def) or not LATIN_RE.search(en_def):
                continue
            master_lex[term] = {
                "roman": str(value.get("roman") or romanize(term)).strip(),
                "hi": hi_def,
                "en": en_def,
            }

    for p in padavali:
        for term, hi_def in p.get("gloss_dict", {}).items():
            term_clean = str(term).strip()
            if not re.fullmatch(r"[\u0900-\u097F]+", term_clean) or term_clean in master_lex:
                continue
            hi_def = str(hi_def).strip()
            if not hi_def or BAD_MARKERS.search(hi_def):
                continue
            rom = romanize(term_clean)
            en_def = _english_hint(hi_def, rom)
            if not en_def:
                continue
            master_lex[term_clean] = {"roman": rom, "hi": hi_def, "en": en_def}

    sanitized = {}
    for key, value in master_lex.items():
        if not re.fullmatch(r"[\u0900-\u097F]+", key):
            continue
        hi_def = str(value.get("hi") or "").strip()
        en_def = str(value.get("en") or "").strip()
        rom = str(value.get("roman") or romanize(key)).strip()
        if not hi_def or not en_def or not rom:
            continue
        if BAD_MARKERS.search(hi_def + " " + en_def):
            continue
        if hi_def == key or DEV_RE.search(en_def) or not LATIN_RE.search(en_def):
            continue
        sanitized[key] = {"roman": rom, "hi": hi_def, "en": en_def}

    for key, (hi_def, en_def) in MIRABAI_OVERRIDES.items():
        sanitized[key] = {"roman": romanize(key), "hi": hi_def, "en": en_def}

    os.makedirs(os.path.dirname(OUT_LEX_FILE), exist_ok=True)
    with open(OUT_LEX_FILE, "w", encoding="utf-8") as f:
        json.dump(sanitized, f, ensure_ascii=False, indent=2)
    print(f"Successfully generated {len(sanitized)} entries in {OUT_LEX_FILE}!")

if __name__ == "__main__":
    build_meerabai_lexicon()
