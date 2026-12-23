#!/usr/bin/env python3
"""Phase 1.3 raw ingestion script for Saami Ja Sloka (san_0570 primary witness).

Converts visually proofed, fully vocalized Sindhi verses from san_0570.pdf
(book pp. 1-5, PDF pp. 16-20: Maya (Alif) slokas 1-15) through
translit_sd_to_dev.py into pure NFC Devanagari + Roman JSON with exact
provenance references, variant notes, and ambiguity flags.

Raw Perso-Arabic source text stays strictly out of committed JSON artifacts:
all outputs in data/saami/raw/ contain zero Arabic codepoints (U+0600-U+06FF).
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import translit_sd_to_dev as tr

RAW_DIR = ROOT / "data" / "saami" / "raw"
OUT_SLOKAS = RAW_DIR / "verified_slokas_raw.json"
OUT_TOC = RAW_DIR / "san0570_toc_estimate.json"

SAN0570_SHA256 = "2eff461ca6bc84c4a0aebb0dcedd1c78f3a704448e4fdc7905f84dcfdd951508"
DOUBLE_MATRA_RE = re.compile(r"[\u093E-\u094C]{2}")

# Verified Devanagari/Roman word overrides for vocalized forms in Maya (Alif) 1-15.
# Feeds into Phase 3 data/saami/saami_lexicon.json.
VERIFIED_OVERRIDES: Dict[str, Tuple[str, str]] = {
    "هُوندي": ("हूंदी", "hūṁdī"),
    "تُنهِنجي": ("तुंहिंजी", "tuṁhiṁjī"),
    "پانهِنجي": ("पांहिंजी", "pāṁhiṁjī"),
    "پَنهِنجو": ("पंहिंजो", "paṁhiṁjo"),
    "پانهِنجو": ("पांहिंजो", "pāṁhiṁjo"),
    "پانِهنجا": ("पांहिंजा", "pāṁhiṁjā"),
    "پاڻَهي": ("पाणही", "pāṇahī"),
    "مِنَٿَ": ("मिनथ", "minatha"),
    "مَوتاجِي": ("मोताजी", "motājī"),
    "رِڙهِي": ("रिड़ही", "riṛhī"),
    "ٿِئِين": ("थिईं", "thiīṁ"),
    "ڏيئِي": ("ॾेई", "ɗeī"),
    "تون": ("तूं", "tūṁ"),
    "جيءُ": ("जीउ", "jīu"),
    "سَنسارُ": ("संसारु", "saṁsāru"),
    "سَنسار": ("संसारु", "saṁsāru"),
    "جِيتِي": ("जीती", "jītī"),
    "وِينا": ("विना", "vinā"),
    "ڪِين": ("कीन", "kīna"),
    "ڪين": ("कीन", "kīna"),
    "ڪِيُون": ("कियूं", "kiyūṁ"),
    "گِيانِ": ("गियानि", "giyāni"),
    "جيءَ": ("जीअ", "jīa"),
    "موهَ": ("मोह", "moha"),
    "سَندو": ("संदो", "sando"),
    "هوندو": ("हूंदो", "hūṁdo"),
    "هُوندو": ("हूंदो", "hūṁdo"),
    "جِئَن": ("जीअं", "jīaṁ"),
    "جِئين": ("जीअं", "jīaṁ"),
    "نانگُ": ("नांगु", "nāṁgu"),
    "نوڙِيءَ": ("नोड़ीअ", "noṛīa"),
    "سُپني": ("सुपने", "supne"),
    "ڀَرَمَ": ("भरम", "bharama"),
    "ڀَرمَ": ("भरम", "bharama"),
    "دَرِياهَ": ("दरियाह", "dariyāha"),
    "دَرِياهُ": ("दरियाहु", "dariyāhu"),
    "غوطا": ("ग़ोता", "ġhotā"),
    "کائي": ("खाई", "khāī"),
    "ڪينَڪِي": ("कीनकी", "kīnakī"),
    "مُنهن": ("मुंहं", "muṁhaṁ"),
    "مَڙهيءَ": ("मड़हीअ", "maṛhīa"),
    "سَتِگُرُ": ("सतिगुरु", "satiguru"),
    "سَتِگُرَ": ("सतिगुर", "satigura"),
    "جاڳائِي": ("जाॻाई", "jāɠāī"),
    "جاڳِي": ("जाॻी", "jāɠī"),
    "جاڳيو": ("जाॻियो", "jāɠiyo"),
    "پَنهنجو": ("पंहिंजो", "paṁhiṁjo"),
    "وَڃائي": ("वञाई", "vañāī"),
    "سُپني": ("सुपने", "supne"),
    "چَئي": ("चई", "caī"),
    "چَئِي": ("चई", "caī"),
    "ڪوٽا": ("कोटा", "koṭā"),
    "جَنَمَ": ("जनम", "janama"),
    "لاهي": ("लाही", "lāhī"),
    "ڪونَڪو": ("कोनको", "konako"),
    "جَنهِنڪي": ("जंहिंके", "jaṁhiṁke"),
    "نِندَ": ("निंद", "ninda"),
    "مَون": ("मों", "moṁ"),
    "وِهِي": ("विही", "vihī"),
    "وِڃائي": ("विञाई", "viñāī"),
    "نَگارو": ("नगारो", "nagāro"),
    "نِرباڻَ": ("निरबाण", "nirbāṇa"),
    "جَهانَ": ("जहान", "jahāna"),
    "بِنا": ("बिना", "binā"),
    "تَنتُ": ("तंतु", "tantu"),
    "پاڻو": ("पाणो", "pāṇo"),
    "واڻو": ("वाणो", "vāṇo"),
    "مَتِ": ("मति", "mati"),
    "سُکُو": ("सुखो", "sukho"),
    "کِي": ("खे", "khe"),
    "جَنهِن": ("जंहिं", "jaṁhiṁ"),
    "جِتي": ("जिती", "jitī"),
    "کُوفُ": ("ख़ौफ़ु", "ḵhaufu"),
    "خَوفُ": ("ख़ौफ़ु", "ḵhaufu"),
    "خَلَلُ": ("ख़ललु", "ḵhalalu"),
    "أُٿَندي": ("उथंदे", "uthaṁde"),
    "وِهَندي": ("विहंदे", "vihaṁde"),
    "گُرمُکُ": ("गुरमुखु", "gurumukhu"),
    "مَحَبُوبَنِ": ("महबूबनि", "mahabūbani"),
    "مَحبُوبَنِ": ("महबूबनि", "mahabūbani"),
    "عَمَلُ": ("अमलु", "amalu"),
    "پَتَلُ": ("पतलु", "patalu"),
    "أَوِديا": ("अविदिया", "avidiyā"),
    "أَوِديَا": ("अविदिया", "avidiyā"),
    "اَوِديا": ("अविदिया", "avidiyā"),
    "اَوِدِيا": ("अविदिया", "avidiyā"),
    "گِياٽِ": ("गियान", "giyāna"),
    "گِيانَ": ("गियान", "giyāna"),
    "وِرلو": ("विरलो", "viralo"),
    "جَو": ("जो", "jo"),
    "سَگهي": ("सघे", "saghe"),
    "ڪونَ": ("कोन", "kona"),
    "سَڀَڪَنهِين": ("सभकंहिं", "sabhakaṁhiṁ"),
    "ساکِي": ("साखी", "sākhī"),
    "ساکي": ("साखी", "sākhī"),
    "نَظَرِ": ("नज़र", "nazari"),
    "ڪَئِي": ("कई", "kaī"),
    "ڪَنهِنجي": ("कंहिंजी", "kaṁhiṁjī"),
    "ڪانَ": ("कान", "kāna"),
    "کائي": ("खाई", "khāī"),
    "ڪائي": ("काई", "kāī"),
    "ڳُڻتِيءَ": ("ॻुणतीअ", "ɠuṇatīa"),
    "لِيکي": ("लेखे", "lekhe"),
    "سَنسِي": ("संसे", "saṁse"),
    "سَنسَي": ("संसे", "saṁse"),
    "سَمجهايو": ("समझायो", "samajhāyo"),
    "تَڏي": ("तॾे", "taɗe"),
    "تَڏهن": ("तॾहं", "taɗhaṁ"),
    "سُرجهيو": ("सुरझियो", "surajhiyo"),
    "سَرُوپَ": ("सरूप", "sarūpa"),
    "کون": ("खों", "khoṁ"),
    "مَني": ("मनी", "manī"),
    "بالَڪُ": ("बालकु", "bālaku"),
    "جَاڳائي": ("जाॻाई", "jāɠāī"),
    "ڪَٺو": ("कठो", "kaṭho"),
    "ڪَلِپَتَ": ("कलिपत", "kalipata"),
    "ڪَلَنڪَ": ("कलंक", "kalaṁka"),
    "هَڻِي": ("हणी", "haṇī"),
    "تُرسِنا": ("तिरसना", "tirasanā"),
    "تِرِشنا": ("तिरिशना", "tiriśanā"),
    "مِرگَ": ("मिरग", "miraga"),
    "بُلائي": ("भुलाई", "bhulāī"),
    "ڀُلائي": ("भुलाई", "bhulāī"),
    "ڀُلايو": ("भुलायो", "bhulāyo"),
    "ڏَنا": ("ॾना", "ɗanā"),
    "ٻُڌا": ("ॿुधा", "ɓudhā"),
    "ٻُڌي": ("ॿुधी", "ɓudhī"),
    "ڏِٺا": ("ॾिठा", "ɗiṭhā"),
    "وَهَڻَ": ("वहण", "vahaṇa"),
    "وَهائِي": ("वहाई", "vahāī"),
    "وِجهِي": ("विझी", "vijhī"),
    "ڄارُ": ("ॼारु", "ʄāru"),
    "ڀَلا": ("भला", "bhalā"),
    "ڀَلي": ("भले", "bhale"),
    "ڪِيُون": ("कीऊं", "kīūṁ"),
    "سِي": ("से", "se"),
    "سي": ("से", "se"),
    "چَلي": ("चले", "cale"),
    "پَربَلُ": ("परबलु", "parabalu"),
    "پَرِبَلُ": ("परबलु", "parabalu"),
    "مَهان": ("महान", "mahāna"),
    "سُڌ": ("सुध", "sudha"),
    "پَنج": ("पंज", "paṁja"),
    "سُڀ": ("सभु", "sabhu"),
    "سَڀُ": ("सभु", "sabhu"),
    "سَڀ": ("सभ", "sabha"),
    "وِڌو": ("विधो", "vidho"),
    "وِڌا": ("विधा", "vidhā"),
    "ڪَري": ("करे", "kare"),
    "نِتُ": ("नितु", "nitu"),
    "جُڙي": ("जुड़े", "juṛe"),
    "دُکَ": ("दुख", "dukha"),
    "دُکُ": ("दुखु", "dukhu"),
    "ڇُٽا": ("छुटा", "chuṭā"),
    "ڇَڏايا": ("छॾाया", "chaɗāyā"),
    "ڇَڏي": ("छॾे", "chaɗe"),
    "ڄاڻُ": ("ॼाणु", "ʄāṇu"),
    "ڄاڻي": ("ॼाणे", "ʄāṇe"),
    "مِٽي": ("मिटे", "miṭe"),
    "ڏِسي": ("ॾिसे", "ɗise"),
    "ڏِسِي": ("ॾिसी", "ɗisī"),
    "ڏِسبِي": ("ॾिसबी", "ɗisabī"),
    "ڏِنو": ("ॾिनो", "ɗino"),
    "ڏَنهن": ("ॾन्हं", "ɗaṁhaṁ"),
    "چَڙهِيو": ("चढ़ियो", "caṛhiyo"),
    "وِچ": ("विच", "vica"),
    "مَنجِهه": ("मंझि", "maṁjhi"),
    "مَنجھِ": ("मंझि", "maṁjhi"),
    "مَنجھ": ("मंझ", "maṁjha"),
    "مَنجهه": ("मंझि", "maṁjhi"),
    "پَئِي": ("पई", "paī"),
    "آهي": ("आहे", "āhe"),
    "ڪي": ("के", "ke"),
    "مَهَان": ("महान", "mahāna"),
    "ساڌَڪَ": ("साधक", "sādhaka"),
    "جوڳِي": ("जोॻी", "joɠī"),
    "جَتِي": ("जती", "jatī"),
    "يُؤمِ": ("यूमि", "yūmi"),
    "پُوءِ": ("पूइ", "pūi"),
    "ڪَٿِي": ("कथी", "kathī"),
    "دَرو": ("दरो", "daro"),
    "دُورِ": ("दूरि", "dūri"),
    "ڪوهُ": ("कोहु", "kohu"),
    "پِيارُ": ("पियारु", "piyāru"),
    "آپُ": ("आपु", "āpu"),
    "اَتِ": ("अति", "ati"),
    "اَٿِي": ("अथेई", "atheī"),
    "إِسرارُ": ("इसरारु", "isarāru"),
    "سِپِي": ("सिपी", "sipī"),
    "خُوارُ": ("ख़ुवारु", "ḵhuvāru"),
    "جَلَ": ("जल", "jala"),
    "پَٽُ": ("पटु", "paṭu"),
    "پِتُ": ("पितु", "pitu"),
    "بِهتَر": ("बिहतर", "bihatara"),
    "وَهي": ("वहे", "vahe"),
    "وِسارُ": ("विसारु", "visāru"),
    "اَچَلُ": ("अचलु", "acalu"),
    "پَرِ": ("परि", "pari"),
    "ڀَاءُ": ("भाउ", "bhāu"),
    "ڀَرمُ": ("भरमु", "bharmu"),
    "چَلُ": ("चलु", "calu"),
    "اَندَرِ": ("अंदरि", "aṁdari"),
    "بِسَمَ": ("बिसम", "bisama"),
    "لَڌِي": ("लधी", "ladhī"),
    "نَارِيءَ": ("नारीअ", "nārīa"),
    "بِنا": ("बिना", "binā"),
    "ڊَوڙُون": ("डोड़ूं", "ḍoṛūṁ"),
    "ڏَھَڪايو": ("ॾहकायो", "ɗahakāyo"),
    "ڏَهِڪايو": ("ॾहकायो", "ɗahakāyo"),
    "ڏَهڪايو": ("ॾहकायो", "ɗahakāyo"),
    "وِڃايو": ("विञायो", "viñāyo"),
    "رَهِيو": ("रहियो", "rahiyo"),
    "رَهي": ("रहे", "rahe"),
    "وِيٺو": ("वीठो", "vīṭho"),
    "ويٺو": ("वीठो", "vīṭho"),
    "آچِي": ("अचे", "ace"),
    "اَچي": ("अचे", "ace"),
    "ڪِئَن": ("कीअं", "kīaṁ"),
    "سُکَ": ("सुख", "sukha"),
    "ڪَا": ("का", "kā"),
    "نَه": ("न", "na"),
    "نَ": ("न", "na"),
}

# Visually proofed directly from san_0570.pdf (high resolution), pp. 16-20 (book pp. 1-5).
# Kept only in this ingestion script; zero Arabic codepoints are written to data/saami/raw/*.json.
RAW_SLOKAS = [
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 1,
        "book_page": 1,
        "pdf_page": 16,
        "variants_note": "san_0570 fn: v1 kalapa (Ko); v2 kadhi (Gr, Giya, Ko); v3 rama thani (Ko); v4 jo (Giya, Ko)",
        "sd_lines": [
            "اَڻَ هُوندي بازِي، تُنهِنجي ڪَري سِڌِ ٿِي،",
            "ڪَلِپَتَ جي ڪَلَنڪَ سان، سامِي تو ساجِي،",
            "ڪَڍِين پانهِنجي پاڻَهي، ٿو مِنَٿَ مَوتاجِي،",
            "رِڙهِي ٿِئِين راضِي، پَٽُ ڏيئِي تون پاڻَ کي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 2,
        "book_page": 1,
        "pdf_page": 16,
        "variants_note": "san_0570 fn: v5 darya (Ko)",
        "sd_lines": [
            "ڌَرِين ڪوهُ پِيارُ، سامِي مايا موهَ سان؟",
            "اَٿِي سَڀُ اَوِديا سَندو، اَڻَ هُوندو إِسرارُ،",
            "جِئين نانگُ نوڙِيءَ ۾، سِپِي ۾ سَنسارُ،",
            "ڪَرِ نَ جيءُ خُوارُ، مِرگَ تِرِشنا جي جَلَ ۾۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 3,
        "book_page": 1,
        "pdf_page": 16,
        "variants_note": "san_0570 fn: v6 guru (Gr)",
        "sd_lines": [
            "مايا ڀُلائي، وِڌو جيءُ ڀَرَمَ ۾،",
            "اَڻَ هُوندي دَرِياهَ ۾، غوطا نِتُ کائي،",
            "سامِي ڏِسِي ڪينَڪِي، مُنهن مَڙهيءَ پائي،",
            "سَتِگُرُ جاڳائِي، تَ جاڳِي جُڙي پاڻَ سان۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 4,
        "book_page": 2,
        "pdf_page": 17,
        "variants_note": "san_0570 fn: v1 sami (Gr), sakhi (Ko)",
        "sd_lines": [
            "مايا ڀُلائي، وِڌو جيءُ ڀَرَمَ ۾،",
            "پاڻُ پَنهِنجو پاڻَ ۾، ويٺو وِڃائي،",
            "سُپني ۾ سامِي چَئِي، ڪوٽا جَنَمَ پائي،",
            "اَوِديا پَٽُ لاهي، جاڳِي ڏِسِي ڪينَڪِي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 5,
        "book_page": 2,
        "pdf_page": 17,
        "variants_note": "san_0570 fn: v2 darya (Ko)",
        "sd_lines": [
            "مايا ڀُلائي، وِڌو جيءُ ڀَرَمَ ۾،",
            "پاڻُ پانهِنجو پاڻَ ۾، ويٺو وِڃائي،",
            "اَڻَ هُوندي دَرِياهَ ۾، غوطا نِتُ کائي،",
            "مُنهن مَڙهيءَ پائي، سامِي ڏِسِي ڪينَڪِي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 6,
        "book_page": 2,
        "pdf_page": 17,
        "variants_note": "san_0570 fn: v3 man (Gr); v4 vihi vinjai so (Giya)",
        "sd_lines": [
            "مايا ڀُلائي، وِڌا جيءُ ڀَرَمَ ۾،",
            "سامِي ڏِسي ڪونَڪو، مُنهن مَڙهيءَ پائي،",
            "جَنهِنڪي اَوِديا نِندَ مَون، سَتِگُرُ جاڳائِي،",
            "سو وِهِي وِڃائي نَگارو نِرباڻَ جو۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 7,
        "book_page": 3,
        "pdf_page": 18,
        "variants_note": "san_0570 p.3 clean witness text",
        "sd_lines": [
            "مايا ڀُلائي، وِڌا جيءَ جَهانَ جا،",
            "نانا رُوپَ رَچي ڪَري، بِنا تَنتُ ناهي،",
            "پاڻو واڻو مَتِ کِي، سُکُو وَڌائي،",
            "مُنهن مَڙهيءَ پائي، سامِي ڏِسبِي ڪونَڪو۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 8,
        "book_page": 3,
        "pdf_page": 18,
        "variants_note": "san_0570 fn: v1 kon (Ko); v2 gunatia lekhe dil me (Ko); v3 tadhan (Giya, Ko), tadi (Gr)",
        "sd_lines": [
            "مايا ڀُلايو، سامِي جوڙي جيءَ کي،",
            "نانگُ ڏِسي نوڙِيءَ ۾، ڊَوڙُون ڏَهڪايو،",
            "ڳُڻتِيءَ لِيکي دُکَ جي، سَنسَي مَنجِهه آيو،",
            "سَتِگُرَ سَمجهايو، تَڏي سُمجهي سُرجهيو پاڻَ ۾۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 9,
        "book_page": 3,
        "pdf_page": 18,
        "variants_note": "san_0570 fn: v4 san (Ko); v5 vihi (Ko); v6 tadhin (Ko, Giya); v7 rahi (Gr)",
        "sd_lines": [
            "مايا ڀُلايو، سامِي جيءُ سَرُوپَ کون،",
            "دَبهِي مَني پاڻَ کي، سَنسَي مَنجِهه آيو،",
            "جِئين نَارِيءَ نِندَ ۾، بالَڪُ وِڃايو،",
            "جاڳِي جاڳايو، تَڏي ڪَٺو ڪَلِپَتَ نَ رَهِيو۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 10,
        "book_page": 4,
        "pdf_page": 19,
        "variants_note": "san_0570 fn: v1 man (Ko); v2 ki (Ko)",
        "sd_lines": [
            "مايا مَهان پَربَلُ، جِيتِي وَڃِي نَ جيءَ کون،",
            "وِڌو جَنهِن جَهانَ ۾، اَڻَ هُوندو خَوفُ خَلَلُ،",
            "أُٿَندي وِهَندي نِندَ ۾، سامِي ڇَڏي نَ چَلُ،",
            "ڪو گُرمُکُ رَهي اَچَلُ، جَنهِن جاڳِي ڏِنو پاڻَ کي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 11,
        "book_page": 4,
        "pdf_page": 19,
        "variants_note": "san_0570 fn: v3 hundi (Ko); v4 ki (Ko); absent in Kauromal printed edition",
        "sd_lines": [
            "مَهان چَلُ پَربَلُ، مايا مَحَبُوبَنِ جي،",
            "وِڌو جَنهِن جَهانَ ۾، نانا ڀَاءُ خَلَلُ،",
            "سامِي چَڙهِيو سَڀَ کي، اَڻَ هُوندو عَمَلُ،",
            "پانهِنجو پاڻُ پَتَلُ، ڏيئِي بِنا پاڻَ کي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 12,
        "book_page": 4,
        "pdf_page": 19,
        "variants_note": "san_0570 fn: absent in Kauromal printed edition",
        "sd_lines": [
            "آهي چَلُ پَربَلُ، مايا مَحَبُوبَنِ جي،",
            "جَنهِن اَڻَ هُوندو جوڙي وِڌو، نانا ڀَاءُ خَلَلُ،",
            "سامِي چَڙهِيو سَڀَ کي، اَوِديا جو عَمَلُ،",
            "ڪو وِرلو جَنُ اَچَلُ، جو رَهي گُر گِيانَ سان۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 13,
        "book_page": 5,
        "pdf_page": 20,
        "variants_note": "san_0570 p.5; resolved fn.3: yumi (glossed in witness as 'kama-jita' / conqueror of desire, cognate with Skt. yamin/yama)",
        "sd_lines": [
            "مايا مَهان پَربَلُ، تَرِي سَگهي ڪونَ ڪو،",
            "جَنهِن سَدا، ساڌَڪَ جوڳِي، جَتِي، يُؤمِ ڀُلايا،",
            "مَني بِنا پاڻَ کي، ڪَلِپَتَ جي ڪايا،",
            "سَتِگُرَ ڇَڏايا، سي سامِي ڇُٽا دُکَ کون۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 14,
        "book_page": 5,
        "pdf_page": 20,
        "variants_note": "san_0570 p.5 3-line sloka",
        "sd_lines": [
            "مَهان پَربَلُ ڄاڻُ، مايا مَحَبُوبَنِ جي،",
            "سامِي سَڀَڪَنهِين جو، جَنهِن ڀُلايو پاڻُ،",
            "ساکِي رَهي ساڻُ، سو نَظَرِ اَچي ڪِين کي۔",
        ],
    },
    {
        "section": "maya_alif",
        "section_label_hi": "माया (अलिफ़)",
        "section_label_en": "Maya (Alif)",
        "sloka_num": 15,
        "book_page": 5,
        "pdf_page": 20,
        "variants_note": "san_0570 p.5 clean witness text",
        "sd_lines": [
            "چَلُ پَربَلُ آهي، مايا مَحَبُوبَنِ جي،",
            "ڏِٺا ٻُڌا ڪينَڪِي، سي وَهَڻَ وَهائِي،",
            "وِجهِي ڄارُ ڀَرَمَ جو، ڀَلا ڀُلائِي،",
            "پانهِنجا ڪِيُون ڪائي، ڪَنهِنجي چَلي ڪانَ ڪا۔",
        ],
    },
]


def validate_clean_output(obj: object) -> None:
    blob = json.dumps(obj, ensure_ascii=False)
    arabic_hits = tr.ARABIC_RANGE_RE.findall(blob)
    if arabic_hits:
        raise AssertionError(f"Perso-Arabic codepoints leaked into JSON: {arabic_hits[:10]}")


def build_verified_raw() -> dict:
    records = []
    for item in RAW_SLOKAS:
        dev_lines: List[str] = []
        rom_lines: List[str] = []
        amb_tokens: List[str] = []
        for sd_line in item["sd_lines"]:
            res = tr.transliterate_sd_to_dev(
                sd_line,
                overrides=VERIFIED_OVERRIDES,
                strict=True,
            )
            assert not tr.ARABIC_RANGE_RE.search(res.devanagari), (item["sloka_num"], res.devanagari)
            assert not tr.DEVA_RANGE_RE.search(res.roman), (item["sloka_num"], res.roman)
            assert not DOUBLE_MATRA_RE.search(res.devanagari), (item["sloka_num"], res.devanagari)
            assert "aā" not in res.roman, (item["sloka_num"], res.roman)
            assert res.devanagari == unicodedata.normalize("NFC", res.devanagari)
            dev_lines.append(res.devanagari)
            rom_lines.append(res.roman)
            amb_tokens.extend(res.ambiguous_tokens)

        records.append({
            "uid": f"saami_{item['section']}_{item['sloka_num']:03d}",
            "section": item["section"],
            "section_label_hi": item["section_label_hi"],
            "section_label_en": item["section_label_en"],
            "sloka_num": item["sloka_num"],
            "source_id": "san_0570",
            "source_sha256": SAN0570_SHA256,
            "source_ref": f"san_0570 book p.{item['book_page']} (PDF p.{item['pdf_page']}), {item['section_label_en']} #{item['sloka_num']}",
            "book_page": item["book_page"],
            "pdf_page": item["pdf_page"],
            "verified_method": "high_res_pdf_image_proof",
            "variants_note": item["variants_note"],
            "lines_dev": dev_lines,
            "lines_roman": rom_lines,
            "ambiguous_token_count": len(amb_tokens),
            "needs_secondary_vowel_check": len(amb_tokens) > 0,
        })

    payload = {
        "schema_version": "1.0",
        "primary_source_id": "san_0570",
        "primary_source_sha256": SAN0570_SHA256,
        "script_policy": "Pure NFC Devanagari (Unicode 5.0 Sindhi implosives) + Roman; zero Perso-Arabic codepoints.",
        "total_verified_slokas": len(records),
        "slokas": records,
    }
    validate_clean_output(payload)
    return payload


def build_toc_estimate() -> dict:
    """Summarize san_0570 running-head markers discovered during Phase 1.3 scan (zero Arabic)."""
    toc = {
        "source_id": "san_0570",
        "source_sha256": SAN0570_SHA256,
        "pdf_total_pages": 932,
        "djvu_total_lines": 37759,
        "front_matter_pdf_pages": "1-15 (cover, foreword, Part 1 title)",
        "first_sloka_pdf_page": 16,
        "first_sloka_book_page": 1,
        "slokas_per_page_typical": 3,
        "verified_section_markers_from_ocr": [
            {"section_en": "Maya (Alif)", "djvu_line_start": 473, "pdf_page_start": 16},
            {"section_en": "Maya (Be)", "djvu_line_start": 1266, "pdf_page_start": None},
            {"section_en": "Satsang Mahima (Alif)", "djvu_line_start": 11803, "pdf_page_start": None},
            {"section_en": "Satsang Mahima (Be)", "djvu_line_start": 15140, "pdf_page_start": None},
        ],
        "notes": "Complete section-boundary mapping across all 932 pages (incl. Sami Lughat glossary pages) will be finalized during Phase 2 census.",
    }
    validate_clean_output(toc)
    return toc


def main() -> int:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    slokas_payload = build_verified_raw()
    toc_payload = build_toc_estimate()

    OUT_SLOKAS.write_text(json.dumps(slokas_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_TOC.write_text(json.dumps(toc_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Summary output
    amb_total = sum(r["ambiguous_token_count"] for r in slokas_payload["slokas"])
    print(f"Wrote {OUT_SLOKAS.relative_to(ROOT)}: {slokas_payload['total_verified_slokas']} verified slokas, {amb_total} flagged ambiguous tokens")
    print(f"Wrote {OUT_TOC.relative_to(ROOT)}: {toc_payload['pdf_total_pages']} PDF pages cataloged")
    for rec in slokas_payload["slokas"][:3]:
        print(f"  [{rec['uid']}] {rec['source_ref']}")
        for dl in rec["lines_dev"]:
            print("    ", dl)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
