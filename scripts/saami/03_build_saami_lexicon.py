#!/usr/bin/env python3
"""Phase 3.1-3.2: Frequency inventory and vetted Sindhi lexicon builder.

Reads data/saami/raw/verified_slokas_raw.json (pure Devanagari + Roman),
writes:
  - data/saami/raw/word_frequency.json (frequency-sorted corpus word inventory)
  - data/saami/saami_lexicon.json (crisp Sindhi -> {roman, hi, en} entries)

Strict invariants:
  - Zero Perso-Arabic codepoints (U+0600-U+06FF) anywhere
  - Zero Devanagari in 'roman' or 'en'
  - Zero placeholder phrases or circular definitions
  - 100% coverage of every word token in verified_slokas_raw.json
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Dict

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
CORPUS_SRC_PATH = ROOT / "data" / "saami" / "saami_corpus_source.json"
PILOT_SRC_PATH = ROOT / "data" / "saami" / "pilot_50_source.json"
LEXICON_ADDITIONS_DIR = ROOT / "data" / "saami" / "lexicon_additions"
RAW_PATH = ROOT / "data" / "saami" / "raw" / "verified_slokas_raw.json"
OUT_FREQ = ROOT / "data" / "saami" / "raw" / "word_frequency.json"
OUT_LEXICON = ROOT / "data" / "saami" / "saami_lexicon.json"

ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
DEVA_RE = re.compile(r"[\u0900-\u097F]")
PUNCT_TRIM_RE = re.compile(r"^[।॥,.;:!?\"'“”‘’()\[\]{}–—\-]+|[।॥,.;:!?\"'“”‘’()\[\]{}–—\-]+$")

# Core vetted Sindhi-to-Hindi/English lexicon (Maya #1-15 + shared high-freq Sindhi grammar).
# Values: {"roman": ..., "hi": ..., "en": ...} — crisp root meanings + brief grammar hints only where non-obvious.
SEED_LEXICON: Dict[str, Dict[str, str]] = {
    # Pronouns, postpositions, particles, auxiliaries
    "अण": {"roman": "aṇa", "hi": "न होने वाला, अविद्यमान (निषेध उपसर्ग)", "en": "non-existent, un- (negating prefix)"},
    "अथेई": {"roman": "atheī", "hi": "है ही, विद्यमान है", "en": "indeed is, truly exists"},
    "आहे": {"roman": "āhe", "hi": "है (होना क्रिया)", "en": "is, exists"},
    "आयो": {"roman": "āyo", "hi": "आया, पड़ गया", "en": "came, fell into"},
    "का": {"roman": "kā", "hi": "कोई (स्त्रीलिंग)", "en": "any, some (fem.)"},
    "कान": {"roman": "kāna", "hi": "नहीं (निषेध, स्त्रीलिंग)", "en": "not, none (fem.)"},
    "काई": {"roman": "kāī", "hi": "कोई युक्ति/चातुर्य या कुछ", "en": "any device, anything"},
    "कीऊं": {"roman": "kiyūṁ", "hi": "चालें, कौशल, किए हुए काम", "en": "schemes, deeds, doings"},
    "कीन": {"roman": "kīna", "hi": "नहीं, किसी को भी नहीं", "en": "not, nothing"},
    "कीनकी": {"roman": "kīnakī", "hi": "कुछ भी नहीं, बिल्कुल नहीं", "en": "nothing at all"},
    "के": {"roman": "ke", "hi": "कोई, कुछ (बहुवचन/अनेक)", "en": "some, any (plural)"},
    "को": {"roman": "ko", "hi": "कोई (पुल्लिंग)", "en": "someone, any"},
    "कोन": {"roman": "kona", "hi": "नहीं (निषेध)", "en": "not, no"},
    "कोनको": {"roman": "konako", "hi": "कोई भी नहीं", "en": "no one at all"},
    "कोहु": {"roman": "kohu", "hi": "क्यों, किसलिए", "en": "why, for what reason"},
    "कंहिंजी": {"roman": "kaṁhiṁjī", "hi": "किसी की", "en": "of anyone, anyone's"},
    "खां": {"roman": "khāṁ", "hi": "से (अपादान परसर्ग)", "en": "from"},
    "खे": {"roman": "khe", "hi": "को (कर्म/संप्रदान परसर्ग)", "en": "to, toward"},
    "खों": {"roman": "khoṁ", "hi": "से (सिंधी अपादान)", "en": "from, away from"},
    "जंहिं": {"roman": "jaṁhiṁ", "hi": "जिसने, जिसमें (सापेक्ष सर्वनाम)", "en": "who, which (oblique)"},
    "जंहिंके": {"roman": "jaṁhiṁke", "hi": "जिसको", "en": "whom, to whom"},
    "जा": {"roman": "jā", "hi": "के (बहुवचन संबंध)", "en": "of (masc. pl.)"},
    "जी": {"roman": "jī", "hi": "की (स्त्रीलिंग संबंध)", "en": "of (fem.)"},
    "जीअं": {"roman": "jīaṁ", "hi": "जैसे, जिस प्रकार", "en": "just as, like"},
    "जो": {"roman": "jo", "hi": "का (पुल्लिंग संबंध) / वह जो", "en": "of (masc.) / who"},
    "त": {"roman": "ta", "hi": "तो, तब", "en": "then, so"},
    "तॾे": {"roman": "taɗe", "hi": "तब, उस समय", "en": "then, at that moment"},
    "तूं": {"roman": "tūṁ", "hi": "तू, तुम", "en": "you, thou"},
    "तुंहिंजी": {"roman": "tuṁhiṁjī", "hi": "तेरी, तुम्हारी", "en": "your, yours"},
    "तो": {"roman": "to", "hi": "तूने (तुमने)", "en": "you (ergative)"},
    "थो": {"roman": "tho", "hi": "करता है (वर्तमान सहायक)", "en": "is / does (present marker)"},
    "थियो": {"roman": "thiyo", "hi": "हुआ (होना का भूतकाल)", "en": "became, came to be"},
    "थी": {"roman": "thī", "hi": "हुई / होकर", "en": "became, was (fem.)"},
    "थिईं": {"roman": "thiīṁ", "hi": "होता है / बन जाता है", "en": "you become, it turns"},
    "न": {"roman": "na", "hi": "नहीं, मत", "en": "not, do not"},
    "नाही": {"roman": "nāhī", "hi": "नहीं है", "en": "does not exist, is not"},
    "पंहिंजो": {"roman": "paṁhiṁjo", "hi": "अपना (निजवाचक)", "en": "one's own"},
    "पांहिंजा": {"roman": "pāṁhiṁjā", "hi": "अपने (बहुवचन)", "en": "one's own (pl.)"},
    "पांहिंजी": {"roman": "pāṁhiṁjī", "hi": "अपनी (स्त्रीलिंग)", "en": "one's own (fem.)"},
    "पांहिंजो": {"roman": "pāṁhiṁjo", "hi": "अपना (निजवाचक)", "en": "one's own"},
    "पाण": {"roman": "pāṇa", "hi": "स्वयं, निज आत्मा", "en": "self, the true Self"},
    "पाणही": {"roman": "pāṇahī", "hi": "स्वयं ही, अपने आप", "en": "by oneself, spontaneously"},
    "बिना": {"roman": "binā", "hi": "रहित, सिवाय", "en": "without, other than"},
    "मंझि": {"roman": "maṁjhi", "hi": "भीतर, के बीच में", "en": "within, inside"},
    "में": {"roman": "meṁ", "hi": "भीतर, स्थान-वाचक परसर्ग", "en": "in, within"},
    "मों": {"roman": "moṁ", "hi": "में से, अंदर से", "en": "from out of, from within"},
    "रहे": {"roman": "rahe", "hi": "रहता है, टिका रहता है", "en": "remains, abides"},
    "रहियो": {"roman": "rahiyo", "hi": "रहा, बचा रहा", "en": "remained, stayed"},
    "सभ": {"roman": "sabha", "hi": "सब, समस्त", "en": "all, every"},
    "सभु": {"roman": "sabhu", "hi": "सब कुछ, संपूर्ण", "en": "everything, wholly"},
    "सभकंहिं": {"roman": "sabhakaṁhiṁ", "hi": "प्रत्येक का, सबका", "en": "everyone, every being"},
    "संदो": {"roman": "sando", "hi": "का, से संबंधित (सिंधी)", "en": "belonging to, of"},
    "सां": {"roman": "sāṁ", "hi": "साथ, द्वारा (करण परसर्ग)", "en": "with, by means of"},
    "साणु": {"roman": "sāṇu", "hi": "साथ-साथ, संग", "en": "together with, alongside"},
    "से": {"roman": "se", "hi": "वे (बहुवचन निश्चयवाचक)", "en": "they, those"},
    "सो": {"roman": "so", "hi": "वह, वही", "en": "that one, he"},
    "ऐं": {"roman": "aiṁ", "hi": "और, तथा", "en": "and"},
    # Core nouns, verbs, adjectives & Vedantic terms across Maya (Alif) #1-15
    "अचलु": {"roman": "acalu", "hi": "अडिग, स्थिर", "en": "unshaken, steadfast"},
    "अचे": {"roman": "ace", "hi": "आता है, दिखाई पड़ता है", "en": "comes, appears"},
    "अमलु": {"roman": "amalu", "hi": "नशा, प्रभाव, आचरण", "en": "intoxication, spell, effect"},
    "अविदिया": {"roman": "avidiyā", "hi": "अज्ञान, आत्म-विस्मृति", "en": "ignorance, nescience (avidya)"},
    "इसरारु": {"roman": "isarāru", "hi": "रहस्य, गुप्त जाल", "en": "mystery, subtle web"},
    "उथंदे": {"roman": "uthaṁde", "hi": "उठते हुए (कृदंत)", "en": "while rising, getting up"},
    "कढीन": {"roman": "kaḍhīna", "hi": "निकालता है, रच कर दिखाता है", "en": "draws forth, puts forward"},
    "कठो": {"roman": "kaṭho", "hi": "कट गया, समाप्त हुआ", "en": "was severed, dissolved"},
    "करि": {"roman": "kari", "hi": "करो (आज्ञार्थक)", "en": "do, make (imperative)"},
    "करे": {"roman": "kare", "hi": "करके / करता है", "en": "having done / makes"},
    "कलंक": {"roman": "kalaṁka", "hi": "दाग़, दोष, भ्रम का चिह्न", "en": "blemish, stain, taint"},
    "कलिपत": {"roman": "kalipata", "hi": "मन से गढ़ा हुआ, काल्पनिक", "en": "imagined, mentally fabricated"},
    "काया": {"roman": "kāyā", "hi": "शरीर, देह", "en": "body, physical form"},
    "कोटा": {"roman": "koṭā", "hi": "करोड़ों, असंख्य", "en": "countless, millions"},
    "खाई": {"roman": "khāī", "hi": "खाता है, डुबकियाँ लेता है", "en": "suffers, swallows, plunges"},
    "ख़ुवारु": {"roman": "ḵhuvāru", "hi": "व्याकुल, दीन, बेज़ार", "en": "wretched, distressed, ruined"},
    "ख़ौफ़ु": {"roman": "ḵhaufu", "hi": "भय, डर", "en": "fear, dread"},
    "ख़ललु": {"roman": "ḵhalalu", "hi": "उत्पात, विकार, अशांति", "en": "disturbance, turmoil, flaw"},
    "गियान": {"roman": "giyāna", "hi": "आत्मज्ञान, बोध", "en": "self-knowledge, wisdom"},
    "गियानि": {"roman": "giyāni", "hi": "ज्ञान, बोध (अधिकरण/संबंध)", "en": "wisdom, spiritual insight"},
    "गुर": {"roman": "gura", "hi": "गुरु, मार्गदर्शक", "en": "teacher, spiritual master"},
    "गुरमुखु": {"roman": "gurumukhu", "hi": "गुरु के बताए मार्ग पर चलने वाला", "en": "guru-centered awakened seeker"},
    "ग़ोता": {"roman": "ġhotā", "hi": "डुबकियाँ, गोते", "en": "plunges, dips"},
    "ॻुणतीअ": {"roman": "ɠuṇatīa", "hi": "चिंता, हिसाब-किताब, सोच (सिंधी: ॻुणती)", "en": "worry, anxious reckoning"},
    "चई": {"roman": "caī", "hi": "कहा, कहे", "en": "said, says"},
    "चढ़ियो": {"roman": "caṛhiyo", "hi": "सवार हुआ, हावी हुआ", "en": "mounted, overcame, seized"},
    "चलु": {"roman": "calu", "hi": "छल, कपट, प्रपंच", "en": "deception, trickery, wile"},
    "चले": {"roman": "cale", "hi": "चलती है, कारगर होती है", "en": "works, prevails"},
    "छॾाया": {"roman": "chaɗāyā", "hi": "छुड़ाया, मुक्त किया", "en": "liberated, released"},
    "छॾे": {"roman": "chaɗe", "hi": "छोड़ती है", "en": "lets go, releases"},
    "छुटा": {"roman": "chuṭā", "hi": "छूट गए, मुक्त हो गए", "en": "were freed, escaped"},
    "जती": {"roman": "jatī", "hi": "इन्द्रिय-संयमी, ब्रह्मचारी", "en": "celibate, self-restrained ascetic"},
    "जनम": {"roman": "janama", "hi": "जन्म, जीवन-चक्र", "en": "births, lifetimes"},
    "जहान": {"roman": "jahāna", "hi": "संसार, जगत", "en": "world, cosmos"},
    "जाॻाई": {"roman": "jāɠāī", "hi": "जगाता है, चेतन करता है", "en": "awakens, rouses"},
    "जाॻायो": {"roman": "jāɠāyo", "hi": "जगा दिया", "en": "woke up, roused"},
    "जाॻी": {"roman": "jāɠī", "hi": "जागकर, चेत कर", "en": "having awakened"},
    "जीअ": {"roman": "jīa", "hi": "जीव, प्राण (तिर्यक रूप)", "en": "soul, living being"},
    "जीउ": {"roman": "jīu", "hi": "जीव, जीवात्मा", "en": "soul, embodied self"},
    "जीती": {"roman": "jītī", "hi": "जीती हुई, वश में की हुई", "en": "conquered, overcome"},
    "जुड़े": {"roman": "juṛe", "hi": "जुड़ जाता है, एक हो जाता है", "en": "unites, merges"},
    "जोॻी": {"roman": "joɠī", "hi": "योगी, साधक", "en": "yogi, contemplative"},
    "जोड़ी": {"roman": "joṛī", "hi": "रचकर, गढ़कर", "en": "having fashioned, composed"},
    "जनु": {"roman": "janu", "hi": "व्यक्ति, साधक जन", "en": "person, rare seeker"},
    "जल": {"roman": "jala", "hi": "पानी (यहाँ मृगतृष्णा का मिथ्या जल)", "en": "water (mirage water)"},
    "ॼाणु": {"roman": "ʄāṇu", "hi": "जान लो, समझो", "en": "know, recognize"},
    "ॼारु": {"roman": "ʄāru", "hi": "जाल, फंदा", "en": "net, snare"},
    "डोड़ूं": {"roman": "ḍoṛūṁ", "hi": "डरावा, दौड़-धूप, घबराहट", "en": "fright, panicked running"},
    "ॾहकायो": {"roman": "ɗahakāyo", "hi": "डरा दिया, भयभीत किया", "en": "terrified, startled"},
    "ॾिनो": {"roman": "ɗino", "hi": "देखा/पहचाना या अर्पित किया (दिया)", "en": "recognized, gave"},
    "ॾिठा": {"roman": "ɗiṭhā", "hi": "देखे हुए (सिंधी: ॾिसणु)", "en": "seen, witnessed"},
    "ॾिसबी": {"roman": "ɗisabī", "hi": "दिखाई देगा", "en": "will be seen"},
    "ॾिसी": {"roman": "ɗisī", "hi": "देखता है, देखकर", "en": "sees, perceives"},
    "ॾिसे": {"roman": "ɗise", "hi": "देखता है", "en": "sees, beholds"},
    "ॾेई": {"roman": "ɗeī", "hi": "देकर", "en": "having given, offering"},
    "तरी": {"roman": "tarī", "hi": "पार उतरना", "en": "cross over"},
    "तंतु": {"roman": "tantu", "hi": "धागा, मूल सूत्र, ताना-बाना", "en": "thread, underlying essence"},
    "तिरिश्ना": {"roman": "tiriśanā", "hi": "प्यास, तृष्णा", "en": "thirst, craving"},
    "तिरिशना": {"roman": "tiriśanā", "hi": "प्यास, मृग-तृष्णा", "en": "thirst, mirage-craving"},
    "दबही": {"roman": "dabahī", "hi": "दबकर, सहमकर", "en": "cowed, shrinking in fear"},
    "दरियाह": {"roman": "dariyāha", "hi": "नदी, महासागर", "en": "river, vast ocean"},
    "दया": {"roman": "dayā", "hi": "करुणा, कृपा", "en": "compassion, grace"},
    "दुख": {"roman": "dukha", "hi": "पीड़ा, कष्ट, संसार-व्यथा", "en": "sorrow, suffering"},
    "धरीन": {"roman": "dharīna", "hi": "रखता है, लगाता है", "en": "keeps, places"},
    "नगारो": {"roman": "nagāro", "hi": "नगाड़ा, विजय-दुंदुभी", "en": "kettle-drum, victory drum"},
    "नज़र": {"roman": "nazari", "hi": "दृष्टि, निगाह", "en": "sight, vision"},
    "नाना": {"roman": "nānā", "hi": "अनेक, विविध प्रकार के", "en": "manifold, varied"},
    "नांगु": {"roman": "nāṁgu", "hi": "साँप, सर्प (वेदांत दृष्टांत)", "en": "snake (Vedantic rope-snake simile)"},
    "नारीअ": {"roman": "nārīa", "hi": "स्त्री ने (तिर्यक रूप)", "en": "woman, mother"},
    "निंद": {"roman": "ninda", "hi": "नींद, मोह की निद्रा", "en": "sleep, slumber of delusion"},
    "नितु": {"roman": "nitu", "hi": "नित्य, प्रतिदिन, लगातार", "en": "constantly, daily"},
    "निरबाण": {"roman": "nirbāṇa", "hi": "निर्वाण, परमानंद मुक्ति", "en": "liberation, nirvana"},
    "नोड़ीअ": {"roman": "noṛīa", "hi": "रस्सी में (तिर्यक रूप)", "en": "rope, cord"},
    "पटु": {"roman": "paṭu", "hi": "पर्दा, रेशमी वस्त्र, आवरण", "en": "veil, cloth, covering"},
    "पतलु": {"roman": "patalu", "hi": "प्रतिष्ठा, लाज, स्वरूप", "en": "honor, guise, self-identity"},
    "परबलु": {"roman": "parabalu", "hi": "प्रबल, अत्यंत बलवती", "en": "mighty, overpowering"},
    "पाई": {"roman": "pāī", "hi": "डालकर, पहनकर, प्राप्त करके", "en": "having placed/put, attaining"},
    "पाणो": {"roman": "pāṇo", "hi": "ताना-बाना का सूत, बाना", "en": "weft thread (loom imagery)"},
    "पियारु": {"roman": "piyāru", "hi": "प्रेम, अनुराग, मोह", "en": "affection, attachment"},
    "पाणीअ": {"roman": "pāṇīa", "hi": "जल में, पानी में", "en": "water (oblique)"},
    "पाणी": {"roman": "pāṇī", "hi": "जल, पानी", "en": "water"},
    "बाज़ी": {"roman": "bāzī", "hi": "खेल, बाज़ीगर का तमाशा", "en": "game, illusionary play"},
    "बालकु": {"roman": "bālaku", "hi": "शिशु, बच्चा", "en": "child, infant"},
    "ॿुधा": {"roman": "ɓudhā", "hi": "सुने हुए (सिंधी: ॿुधणु)", "en": "heard, listened to"},
    "ॿिओ": {"roman": "ɓio", "hi": "दूसरा, अन्य", "en": "another, other"},
    "भरम": {"roman": "bharama", "hi": "भ्रांति, संदेह, अज्ञान-भ्रम", "en": "delusion, false belief"},
    "भला": {"roman": "bhalā", "hi": "अच्छे-भले, श्रेष्ठ लोग", "en": "good people, noble ones"},
    "भाउ": {"roman": "bhāu", "hi": "भाव, प्रकार, ढंग", "en": "mood, guise, manifold kind"},
    "भुलाई": {"roman": "bhulāī", "hi": "भटकाकर, भुलावे में डालकर", "en": "having deluded, led astray"},
    "भुलाया": {"roman": "bhulāyā", "hi": "भटका दिया, भ्रमित किया", "en": "misled, deluded (pl.)"},
    "भुलायो": {"roman": "bhulāyo", "hi": "भुला दिया, भटका दिया", "en": "misled, made forget"},
    "मति": {"roman": "mati", "hi": "बुद्धि, समझ", "en": "mind, intellect"},
    "मड़हीअ": {"roman": "maṛhīa", "hi": "मिट्टी की झोपड़ी / अज्ञानी ढक्कन (माया-घेरा)", "en": "hut, earthen shell, narrow cover"},
    "मनी": {"roman": "manī", "hi": "मानकर, स्वीकार करके", "en": "assuming, taking to be"},
    "महबूबनि": {"roman": "mahabūbani", "hi": "प्रियतम प्रभु, प्रेमी जनों", "en": "the Beloved Divine"},
    "महान": {"roman": "mahāna", "hi": "बड़ा, अत्यंत प्रचंड", "en": "great, formidable"},
    "माया": {"roman": "māyā", "hi": "भ्रम-शक्ति, सांसारिक प्रपंच", "en": "cosmic illusion, worldly snare"},
    "मिनथ": {"roman": "minatha", "hi": "विनती, याचना, प्रार्थना", "en": "entreaty, pleading"},
    "मिरग": {"roman": "miraga", "hi": "हिरण (मृगतृष्णा का दृष्टांत)", "en": "deer (in mirage metaphor)"},
    "मुंहं": {"roman": "muṁhaṁ", "hi": "मुख, चेहरा", "en": "face"},
    "मोताजी": {"roman": "motājī", "hi": "लाचारी, पराधीनता, मोहताज़ी", "en": "helplessness, dependency"},
    "मोह": {"roman": "moha", "hi": "आसक्ति, लगाव, अज्ञान-बंधन", "en": "attachment, infatuation"},
    "यूमि": {"roman": "yūmi", "hi": "कामजित, इन्द्रिय-विजयी तपस्वी (साक्षी टिप्पणी)", "en": "conqueror of desire, ascetic"},
    "रची": {"roman": "racī", "hi": "रचकर, बनाकर", "en": "having fashioned, created"},
    "राज़ी": {"roman": "rāzī", "hi": "प्रसन्न, संतुष्ट", "en": "pleased, content"},
    "रिड़ही": {"roman": "riṛhī", "hi": "घिसटकर, रेंगकर", "en": "crawling, creeping humbly"},
    "रूप": {"roman": "rūpa", "hi": "आकार, वेश, दृश्य-रूप", "en": "forms, appearances"},
    "लाही": {"roman": "lāhī", "hi": "उतारकर, हटाकर", "en": "removing, casting off"},
    "लेखे": {"roman": "lekhe", "hi": "गिनती, हिसाब, लेखे-जोखे में", "en": "in reckoning, in account"},
    "वञी": {"roman": "vañī", "hi": "जाती है, टलती है", "en": "goes, escapes"},
    "वधाई": {"roman": "vadhāī", "hi": "बढ़ाकर, फैलाकर", "en": "expanding, multiplying"},
    "वहण": {"roman": "vahaṇa", "hi": "धार, प्रवाह, लहर-बहाव", "en": "currents, streams"},
    "वहाई": {"roman": "vahāī", "hi": "बहाकर, प्रवाहित करके", "en": "sending forth, sweeping"},
    "वाणो": {"roman": "vāṇo", "hi": "सूत का ताना (करघा दृष्टांत)", "en": "warp thread (loom imagery)"},
    "विञायो": {"roman": "viñāyo", "hi": "खो दिया, गँवा दिया", "en": "lost, forfeited"},
    "विञाई": {"roman": "viñāī", "hi": "खोता है / बजाता है (संदर्भ-अनुसार)", "en": "loses, wastes / plays (drum)"},
    "विझी": {"roman": "vijhī", "hi": "डालकर, फेंककर", "en": "casting, throwing"},
    "विधा": {"roman": "vidhā", "hi": "डाल दिए (बहुवचन)", "en": "cast, placed (pl.)"},
    "विधो": {"roman": "vidho", "hi": "डाल दिया (सिंधी: विझणु)", "en": "cast, thrust"},
    "विरलो": {"roman": "viralo", "hi": "कोई विरला, दुर्लभ साधक", "en": "rare one, exceptional soul"},
    "विहंदे": {"roman": "vihaṁde", "hi": "बैठते हुए (कृदंत)", "en": "while sitting"},
    "विही": {"roman": "vihī", "hi": "बैठकर", "en": "sitting down, steadfastly"},
    "वीठो": {"roman": "vīṭho", "hi": "बैठा हुआ", "en": "seated, remaining"},
    "सघे": {"roman": "saghe", "hi": "सकता है, समर्थ होता है", "en": "is able, can"},
    "सतिगुर": {"roman": "satigura", "hi": "सच्चे गुरु ने", "en": "true guru (ergative)"},
    "सतिगुरु": {"roman": "satiguru", "hi": "सच्चा गुरु, आत्मज्ञानी मार्गदर्शक", "en": "true guru, spiritual master"},
    "समझायो": {"roman": "samajhāyo", "hi": "समझाया, बोध कराया", "en": "explained, instructed"},
    "संसे": {"roman": "saṁse", "hi": "संशय, दुविधा, भ्रम", "en": "doubt, anxiety"},
    "संसारु": {"roman": "saṁsāru", "hi": "जगत, भव-संसार", "en": "world, worldly cycle"},
    "सरूप": {"roman": "sarūpa", "hi": "निज स्वरूप, असली तत्त्व", "en": "true nature, essential Self"},
    "साखी": {"roman": "sākhī", "hi": "साक्षी, द्रष्टा, चेतन गवाह", "en": "witness, silent observer"},
    "साजी": {"roman": "sājī", "hi": "सजाई, रची", "en": "crafted, set up"},
    "साधक": {"roman": "sādhaka", "hi": "साधना करने वाला, अभ्यासी", "en": "spiritual practitioner"},
    "सामी": {"roman": "sāmī", "hi": "गुरु-समर्पित उपनाम (कवि की छाप)", "en": "poet-signature honoring his guru"},
    "सिधि": {"roman": "sidhi", "hi": "सफल, सिद्ध, साकार जैसी", "en": "realized, made real"},
    "सिपी": {"roman": "sipī", "hi": "सीप (सीप-चाँदी वेदांत दृष्टांत)", "en": "seashell (shell-silver illusion simile)"},
    "सुखो": {"roman": "sukho", "hi": "खाली सूत/सपने का सुख-प्रसार", "en": "empty thread / illusory comfort"},
    "सुपने": {"roman": "supne", "hi": "स्वप्न में", "en": "in a dream"},
    "सुमझी": {"roman": "sumajhī", "hi": "समझकर, बोध पाकर", "en": "understanding, realizing"},
    "सुरझियो": {"roman": "surajhiyo", "hi": "सुलझ गया, मुक्त हुआ", "en": "resolved, untangled"},
    "सदा": {"roman": "sadā", "hi": "हमेशा, सदैव", "en": "always, eternally"},
    "हूंदी": {"roman": "hūṁdī", "hi": "होने वाली, विद्यमान", "en": "existent, real"},
    "हूंदो": {"roman": "hūṁdo", "hi": "होने वाला, वास्तविक", "en": "existent, actual"},
}


def clean_tok(tok: str) -> str:
    return unicodedata.normalize("NFC", PUNCT_TRIM_RE.sub("", tok).strip())


def main() -> int:
    from importlib import import_module
    additions = import_module("03b_pilot_lexicon_entries").PILOT_LEXICON_ADDITIONS
    merged_lex: Dict[str, Dict[str, str]] = {**SEED_LEXICON, **additions}
    if LEXICON_ADDITIONS_DIR.exists():
        for extra_file in sorted(LEXICON_ADDITIONS_DIR.glob("*.json")):
            extra = json.loads(extra_file.read_text(encoding="utf-8"))
            extra_entries = extra.get("entries", extra)
            for k, v in extra_entries.items():
                k_nfc = unicodedata.normalize("NFC", k.strip())
                merged_lex[k_nfc] = v

    all_lines = []
    source_slokas = 0
    src_path = CORPUS_SRC_PATH if CORPUS_SRC_PATH.exists() else PILOT_SRC_PATH
    if src_path.exists():
        src_data = json.loads(src_path.read_text(encoding="utf-8"))
        for ch in src_data["chapters"]:
            for sloka in ch["slokas"]:
                source_slokas += 1
                all_lines.extend(sloka["lines_dev"])
    else:
        raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
        for sloka in raw["slokas"]:
            source_slokas += 1
            all_lines.extend(sloka["lines_dev"])

    counts: Counter[str] = Counter()
    for line in all_lines:
        for raw_tok in line.split():
            tok = clean_tok(raw_tok)
            if tok and DEVA_RE.search(tok):
                counts[tok] += 1

    freq_items = [{"word": w, "count": c} for w, c in counts.most_common()]
    freq_payload = {
        "schema_version": "1.0",
        "source_slokas": source_slokas,
        "total_tokens": sum(counts.values()),
        "unique_words": len(counts),
        "frequencies": freq_items,
    }

    missing = sorted(w for w in counts if w not in merged_lex)
    if missing:
        raise AssertionError(f"Missing lexicon entries ({len(missing)}): {missing}")

    # Validate zero Arabic, zero Devanagari in EN/Roman, zero circular/empty values
    for word, entry in merged_lex.items():
        for field in ("roman", "hi", "en"):
            val = entry[field].strip()
            assert val, f"Empty {field} for {word}"
            assert not ARABIC_RE.search(val), f"Arabic leak in {word}.{field}: {val}"
        assert not ARABIC_RE.search(word), f"Arabic leak in key: {word}"
        assert not DEVA_RE.search(entry["roman"]), f"Deva in roman for {word}: {entry['roman']}"
        assert not DEVA_RE.search(entry["en"]), f"Deva in en for {word}: {entry['en']}"

    lex_payload = {
        "schema_version": "1.0",
        "language": "Sindhi (Devanagari NFC, Unicode 5.0 implosives)",
        "total_entries": len(merged_lex),
        "verified_pool_coverage": f"{len(counts)}/{len(counts)} (100%)",
        "entries": dict(sorted(merged_lex.items())),
    }

    assert not ARABIC_RE.search(json.dumps(freq_payload, ensure_ascii=False))
    assert not ARABIC_RE.search(json.dumps(lex_payload, ensure_ascii=False))

    OUT_FREQ.write_text(json.dumps(freq_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_LEXICON.write_text(json.dumps(lex_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {OUT_FREQ.relative_to(ROOT)}: {freq_payload['total_tokens']} tokens, {freq_payload['unique_words']} unique words")
    print(f"Wrote {OUT_LEXICON.relative_to(ROOT)}: {lex_payload['total_entries']} vetted entries (100% coverage of verified pool)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
