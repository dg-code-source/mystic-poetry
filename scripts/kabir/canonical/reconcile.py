# -*- coding: utf-8 -*-
"""Deterministic crosswalk and reconciliation for the Kabir canonical corpus.

Phase 2.1-2.2 reads the immutable extracted raw collections under
``data/kabir/canonical/raw`` and writes a reproducible
``data/kabir/canonical/reconciliation.json``. Matching uses:

* Unicode NFC normalization and a Devanagari consonant skeleton that strips
  matras, punctuation, digits, whitespace, and line boundaries;
* character 3-gram Dice prefilters to choose a small deterministic candidate
  set; and
* ``difflib.SequenceMatcher`` ratios on the consonant skeletons for final
  scoring.

No published data or Markdown content is touched. Re-running the module must
produce byte-identical JSON.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from scripts.kabir.canonical import schema

ROOT = Path(__file__).resolve().parents[3]
RAW_DIR = ROOT / "data" / "kabir" / "canonical" / "raw"
OUTPUT_PATH = ROOT / "data" / "kabir" / "canonical" / "reconciliation.json"

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.reconcile"

RAW_COLLECTION_FILES = (
    ("sggs_shabad", "sggs_shabads.json"),
    ("sggs_salok", "sggs_saloks.json"),
    ("gv_pad", "granthavali_pads.json"),
    ("gv_sakhi", "granthavali_sakhis.json"),
    ("gv_ramaini", "granthavali_ramainis.json"),
    ("pad_parishisht", "pad_parishisht.json"),
    ("sakhi_parishisht", "sakhi_parishisht.json"),
    ("popular_doha", "popular_dohas.json"),
)

# Matching thresholds. The large separation between true matches and the best
# non-match in every crosswalk keeps these decisions stable.
THRESHOLDS = {
    "pp_sggs_shabad": 0.6,
    "sp_sggs_salok": 0.7,
    "sggs_shabad_gv_pad": 0.5,
    "sggs_salok_gv_sakhi_variant": 0.5,
    "pp_gv_pad_direct": 0.5,
}

PREFILTER_LIMITS = {
    "pp_sggs_shabad": 20,
    "sp_sggs_salok": 20,
    "sggs_shabad_gv_pad": 20,
    "sggs_salok_gv_sakhi_variant": 60,
    "pp_gv_pad_direct": 20,
}

NGRAM_SIZE = 3
SCORE_DECIMALS = 6

# Devanagari consonant letters, including nukta forms and the extended
# Devanagari letters covered by the source orthography.
CONSONANT_CHAR_CLASS = "\u0915-\u0939\u0958-\u095f\u0979-\u097f"
CONSONANT_RE = re.compile(f"[{CONSONANT_CHAR_CLASS}]")

# Reviewed manual decisions for saloks whose GV parallel is below the automatic
# sequence threshold or whose matching needs textual/contextual confirmation.
# Keeping these here (not in the generated JSON) makes the decisions reviewable
# and reproducible.
REVIEWED_SALOK_GV_OVERRIDES: dict[int, dict[str, Any]] = {
    11: {
        "gv_sakhi_id": "gv_sakhi_sadh_7",
        "variant_index": None,
        "reason": (
            "Reviewed: the sandal sapling amidst ढाक/पलास and the sandal "
            "nearness maxim belongs to the साध अंग parallel "
            "gv_sakhi_sadh_7 (चन्दन का बिड़ा, बैठ्या आक पलास ... जे होत उन पास), "
            "not the differently worded nearness maxim in "
            "gv_sakhi_niguna_12 (चंदन के निड़ै, नींव भि चंदन होइ)."
        ),
    },
    46: {
        "gv_sakhi_id": "gv_sakhi_nindya_1",
        "variant_index": None,
        "reason": (
            "Parallel in the निंद्या अंग: both open with people slandering a "
            "fool who lacks spiritual knowledge (लोगु कि निंदै बपुड़ा ... नाही "
            "गिआनु vs लोगे विचारा नींदई ... न पाया ग्याँन) and turn on "
            "remaining fixed in Ram. The second line is recensionally "
            "different, so the automatic full-sequence score is below 0.5."
        ),
    },
}

REVIEWED_SALOK_GV_NOTES: dict[int, str] = {
    42: (
        "Reviewed: SGGS saloks 42 and 83 are parallel recensions of the same "
        "gv_sakhi_gurshish_hera_4 couplet; many-to-one is intentional."
    ),
    45: (
        "Reviewed: reading/company of Ram and enduring public slander matches "
        "gv_sakhi_kathni_bina_karni_1."
    ),
    53: (
        "Reviewed: हरना दूबला ... लाख अहेरी matches the Kha-prati extra sakhi "
        "attached to gv_sakhi_kaal_21 (हरणी दूबली ... लख अहेड़ी)."
    ),
    83: (
        "Reviewed: parallel with SGGS salok 42 and the same "
        "gv_sakhi_gurshish_hera_4 couplet."
    ),
    143: (
        "Reviewed: matches text_variant #15 of gv_sakhi_chaanak_11 "
        "(साषत ते सूकर भला, सूचा राखे गाँव ...)."
    ),
    147: (
        "Reviewed: matches Kha-prati extra sakhi #18 attached to "
        "gv_sakhi_jiwan_mritak_14 (रोड़ा भया तो क्या भया ...)."
    ),
    148: (
        "Reviewed: matches Kha-prati extra sakhi #19 attached to "
        "gv_sakhi_jiwan_mritak_14 (खेह भई तो क्या भया ...)."
    ),
    149: (
        "Reviewed: matches Kha-prati extra sakhi #20 attached to "
        "gv_sakhi_jiwan_mritak_14 (पाणीं भया तो क्या भया ...)."
    ),
    154: (
        "Reviewed: matches the Kha-prati extra sakhi 'एक अचंभा देखिया, हीरा "
        "हाटि बिकाइ ...' attached to gv_sakhi_aparish_1."
    ),
}


# Manual review decisions for all 76 Pad-Parishisht pads that do not meet the
# automatic PP->SGGS shabad threshold. Each PP number appears exactly once and
# receives a terminal disposition: ``linked:<canonical_id>``, ``unique_candidate``,
# ``duplicate_of:<pp_id>``, or ``exclude:<reason>``. Notes record the textual
# evidence for recension links and for ambiguous near-matches retained as unique.
CANONICAL_TARGET_PREFIXES = (
    "sggs_shabad_",
    "sggs_salok_",
    "gv_pad_",
    "gv_sakhi_",
    "gv_ramaini_",
    "pad_parishisht_",
    "sakhi_parishisht_",
)

PP_ONLY_DISPOSITIONS: dict[int, dict[str, Any]] = {
    2: {
        "disposition": "linked:gv_pad_gaudi_131",
        "review_note": (
            "Direct PP->GV link (0.580357) confirmed: four of five lines "
            "parallel Gauri 131 (tree shade, goose pond, Ram rasa); the "
            "remaining line is recensional wording, not a separate work."
        ),
    },
    3: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    4: {
        "disposition": "linked:gv_pad_ramkali_153",
        "review_note": (
            "Direct PP->GV link (0.521505) confirmed: sky-vessel, single-"
            "ananda, and three-worlds lines parallel Ramkali 153; opening "
            "lines are recensional."
        ),
    },
    6: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    7: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: only the conventional Sarangpani signature echo "
            "appears elsewhere; no composition-level parallel; retained unique."
        ),
    },
    10: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: share the opening retort couplet (राम न "
            "जपहुँ ... अभागे) with the Kha-prati extra-pad variant 0 attached "
            "to gv_pad_gaudi_127 (whole variant score 0.437 < 0.5), but the "
            "other three lines are distinct; retained as unique pad."
        ),
    },
    13: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: line 4 parallels gv_pad_gaudi_43:3 (0.766), "
            "but the other four lines and the composition differ (whole "
            "score 0.381); retained unique."
        ),
    },
    14: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    18: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: shares the तुरसी बिरवा / कबीरा नाऊँ closing "
            "motif with gv_pad_gaudi_76 lines 11-12 (line 1 score 0.737), but "
            "sets it in Banaras/Vrindavan Krishna imagery with distinct lines "
            "(whole score 0.182); retained unique."
        ),
    },
    20: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    25: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: line 4 parallels gv_pad_gaudi_93:3 and "
            "gv_pad_sorath_295:3 (0.850/0.780), a floating verse motif; the "
            "other lines and whole composition are distinct (0.366); "
            "retained unique."
        ),
    },
    26: {
        "disposition": "linked:gv_pad_gaudi_8",
        "review_note": (
            "Direct PP->GV link (0.568493) confirmed: seven of eight lines "
            "parallel Gauri 8 (upside-down breath-wheel and yoga vocabulary)."
        ),
    },
    30: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    31: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    33: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    36: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: only the closing signature line parallels "
            "gv_pad_gaudi_82:6 (0.745); the first three lines and composition "
            "are distinct (whole score 0.444); retained unique."
        ),
    },
    37: {
        "disposition": "linked:gv_pad_gaudi_118",
        "review_note": (
            "Direct PP->GV link (0.517647) confirmed: four-line composition "
            "reworks Gauri 118's arrow-wound, one-form-all-women, and "
            "forehead-fate verses."
        ),
    },
    42: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    45: {
        "disposition": "linked:gv_pad_gaudi_117",
        "review_note": (
            "Reviewed manual link (direct score 0.468 < 0.5): four lines "
            "recast Gauri 117 lines 2-4 (Hari as husband, bridal adornment, "
            "one-bed union) with a new closing benediction."
        ),
    },
    58: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    59: {
        "disposition": "linked:gv_pad_ramkali_193",
        "review_note": (
            "Direct PP->GV link (0.596273) confirmed: nine-line weaver/cloth "
            "allegory matches Ramkali 193 throughout with recensional variants."
        ),
    },
    63: {
        "disposition": "linked:gv_pad_ramkali_179",
        "review_note": (
            "Direct PP->GV link (0.519802) confirmed: ten-line guru/birth-"
            "death/sunya dialogue matches Ramkali 179 throughout."
        ),
    },
    71: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: shares only the floating चोवा चंदन couplet with "
            "gv_pad_gaudi_93/gv_pad_sorath_295; the remaining five lines and "
            "composition are distinct; retained unique."
        ),
    },
    72: {
        "disposition": "linked:gv_pad_asavari_245",
        "review_note": (
            "Direct PP->GV link (0.593156) confirmed: seven-line dream, moth, "
            "and hunter allegory matches Asavari 245 with minor wording changes."
        ),
    },
    77: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    80: {
        "disposition": "linked:gv_pad_gaudi_32",
        "review_note": (
            "Reviewed manual link (direct score 0.492 < 0.5): ten lines "
            "parallel Gauri 32 throughout (broken thread, five elements, no "
            "maker, indestructible sky) with recast middle lines."
        ),
    },
    82: {
        "disposition": "linked:gv_pad_gaudi_114",
        "review_note": (
            "Reviewed manual link (direct score 0.465 < 0.5): all four lines "
            "reorder and recast Gauri 114 (Ram as protector, three worlds' "
            "burden, poison-mother image)."
        ),
    },
    86: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: line 2 parallels gv_pad_gaudi_43:2 (0.681) "
            "and line 4 parallels gv_pad_basant_382:4/381:4 (0.766/0.636), "
            "shared motifs across two different pads rather than one "
            "recension (whole 0.421/0.402); retained unique."
        ),
    },
    88: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    91: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    93: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    97: {
        "disposition": "linked:gv_pad_gaudi_24",
        "additional_links": ["sggs_shabad_7", "gv_pad_gaudi_124"],
        "review_note": (
            "Composite reviewed: lines 1-4 reproduce SGGS shabad 7 (also "
            "recensed in gv_pad_gaudi_124, line scores 0.71-0.78), and lines "
            "5-9 reproduce gv_pad_gaudi_24 main (scores to 0.952); primary "
            "link gv_pad_gaudi_24 with additional links sggs_shabad_7 and "
            "gv_pad_gaudi_124, not a separate composition."
        ),
    },
    98: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    99: {
        "disposition": "linked:gv_pad_sorath_281",
        "review_note": (
            "Reviewed manual link (direct score 0.471 < 0.5): dance, garland, "
            "and clay-pot imagery matches Sorath 281, which preserves the same "
            "verses in reverse order."
        ),
    },
    101: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    102: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    103: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    106: {
        "disposition": "linked:gv_pad_gaudi_1",
        "review_note": (
            "Reviewed manual link (direct score 0.382 < 0.5, line mean 0.62): "
            "eight-line wedding of body and Ram recasts Gauri 1's marriage "
            "imagery and closing line."
        ),
    },
    110: {
        "disposition": "linked:gv_pad_bhairun_360",
        "review_note": (
            "Direct PP->GV link (0.531915) confirmed: five-line trembling-"
            "bride/tank recension matches Bhairun 360."
        ),
    },
    126: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    132: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    133: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: 36-line fifteen-tithi composition; no GV pad/variant, "
            "GV sakhi/variant, ramaini, PP-internal, or SGGS match above "
            "0.179; retained unique (its attached note stays structured)."
        ),
    },
    134: {
        "disposition": "linked:gv_pad_gaudi_11",
        "review_note": (
            "Reviewed manual link (direct score 0.475 < 0.5): six-line "
            "wonder-list (son before mother, lion herding cow, fish on tree) "
            "recasts Gauri 11."
        ),
    },
    135: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    137: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    138: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: only the conventional कहत कबीर सुनहु रे संतहु "
            "signature formula has line echoes; no composition parallel; "
            "retained unique."
        ),
    },
    139: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    140: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    142: {
        "disposition": "linked:gv_pad_gaudi_12",
        "review_note": (
            "Reviewed manual link (direct score 0.451 < 0.5): nine-line "
            "musical-animal wonder (elephant rabab, buffalo devotion, corpse "
            "wedding) recasts Gauri 12."
        ),
    },
    143: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    145: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    148: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    149: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    151: {
        "disposition": "linked:gv_ramaini_granth_bavani",
        "review_note": (
            "Reviewed manual link: 92-line Bavan Akkhar expands "
            "gv_ramaini_granth_bavani (whole hit 0.4307; PP lines 1-2 and "
            "35-64 correspond to GV lines 1-2 and 7-35, 29 of 35 GV lines) "
            "with the missing alphabet verses; treated as an expanded "
            "recension of the same Ramaini, full text retained in PP."
        ),
    },
    152: {
        "disposition": "linked:gv_pad_asavari_240",
        "review_note": (
            "Reviewed manual link (direct score 0.494 < 0.5, one exact line, "
            "line mean 0.66): eight-line conception/old-age/maya pad recasts "
            "Asavari 240."
        ),
    },
    157: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    160: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    161: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    163: {
        "disposition": "linked:gv_pad_gaudi_120",
        "review_note": (
            "Direct PP->GV link (0.511111) confirmed: four-line water/fire "
            "and bird/tree metaphor matches Gauri 120 lines 1-3 with a recast "
            "ending."
        ),
    },
    166: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    169: {
        "disposition": "linked:gv_pad_gaudi_15",
        "review_note": (
            "Direct PP->GV link (0.578231) confirmed: seven-line 'Yam turned "
            "back' praise matches Gauri 15 closely (line mean 0.81)."
        ),
    },
    170: {
        "disposition": "linked:gv_pad_gaudi_133",
        "review_note": (
            "Direct PP->GV link (0.511111) confirmed: ten-line yogi discourse "
            "recension matches Gauri 133 across opening, middle, and closing."
        ),
    },
    171: {
        "disposition": "linked:gv_pad_asavari_248",
        "review_note": (
            "Reviewed manual link (direct score 0.335 < 0.5, line mean 0.59): "
            "ten-line yogi/tirtha/wealth renunciation recasts Asavari 248 "
            "with the same repeated 'ant tau marana' refrain."
        ),
    },
    172: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    173: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    176: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    187: {
        "disposition": "unique_candidate",
        "review_note": (
            "Ambiguous reviewed: only the closing line parallels "
            "gv_pad_gaudi_139:6 (0.826); the first three lines and whole "
            "composition are distinct (0.339); retained unique."
        ),
    },
    188: {
        "disposition": "linked:gv_pad_gaudi_88",
        "review_note": (
            "Reviewed manual recension link (whole 0.344 < 0.5): lines 1-4 "
            "parallel Gauri 88's camel-cloth/forest, ash/stone, and "
            "departing-soul imagery (line scores 0.651/0.500/0.522/0.571); "
            "last two lines recast the moral close."
        ),
    },
    189: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    194: {
        "disposition": "linked:gv_pad_gaudi_23",
        "review_note": (
            "Reviewed manual link (direct score 0.305 < 0.5; target ranked "
            "second behind Sorath 271): eight-line six-chakras/body-fortress "
            "pad recasts Gauri 23 (mind awake, thieves steal the house, "
            "nine doors)."
        ),
    },
    198: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    200: {
        "disposition": "linked:gv_pad_bhairun_354",
        "review_note": (
            "Reviewed manual link (direct score 0.431 < 0.5): five-line "
            "churning-of-Hari pad parallels Bhairun 354 (body-pot, four "
            "elements, churned butter)."
        ),
    },
    205: {
        "disposition": "linked:gv_pad_asavari_230",
        "review_note": (
            "Reviewed manual link (direct score 0.444 < 0.5, line mean 0.65): "
            "eight-line in-laws/sister-in-law/sam-ninda lament recasts "
            "Asavari 230."
        ),
    },
    207: {
        "disposition": "linked:gv_pad_gaudi_33",
        "additional_links": ["gv_pad_gaudi_82"],
        "review_note": (
            "Composite reviewed: lines 1-3 parallel gv_pad_gaudi_82 lines "
            "1-3 (0.667/0.578/0.776) and lines 4-10 recast gv_pad_gaudi_33 "
            "lines 1-7 (line 5 score 0.850); primary link gv_pad_gaudi_33 "
            "with additional link gv_pad_gaudi_82, not a separate work."
        ),
    },
    210: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: no substantial parallel in GV pads/variants, GV "
            "sakhis/variants, ramainis, PP-internal, or SGGS; retained unique."
        ),
    },
    220: {
        "disposition": "unique_candidate",
        "review_note": (
            "Reviewed: only a conventional कबीर...समाई signature echo "
            "appears elsewhere; no composition-level parallel; retained unique."
        ),
    },
}


class ReconciliationError(RuntimeError):
    """Raised when raw inputs or reconciliation invariants are invalid."""


# ---------------------------------------------------------------------------
# Normalization, prefiltering, and scoring helpers
# ---------------------------------------------------------------------------


def normalize_text(text: str) -> str:
    """Return NFC-normalized text with normalized line endings."""
    normalized = unicodedata.normalize("NFC", text)
    return normalized.replace("\r\n", "\n").replace("\r", "\n")


def consonant_skeleton(text: str) -> str:
    """Extract the Devanagari consonant skeleton of *text*."""
    return "".join(ch for ch in normalize_text(text) if CONSONANT_RE.match(ch))


def skeleton_lines(lines: Sequence[str]) -> tuple[str, ...]:
    """Return non-empty consonant skeletons for each source line."""
    return tuple(
        skeleton
        for line in lines
        if (skeleton := consonant_skeleton(line))
    )


def joined_skeleton(lines: Sequence[str]) -> str:
    """Return one consonant skeleton for all lines with boundaries stripped."""
    return consonant_skeleton("\n".join(lines))


def character_ngrams(skeleton: str, n: int = NGRAM_SIZE) -> frozenset[str]:
    """Return the set of character n-grams (or the string itself if shorter)."""
    if not skeleton:
        return frozenset()
    if len(skeleton) < n:
        return frozenset({skeleton})
    return frozenset(skeleton[i : i + n] for i in range(len(skeleton) - n + 1))


def dice_coefficient(left: frozenset[str], right: frozenset[str]) -> float:
    """Dice similarity for two n-gram sets (0.0 when both are empty)."""
    total = len(left) + len(right)
    if total == 0:
        return 0.0
    return (2.0 * len(left & right)) / total


def sequence_similarity(left: str, right: str) -> float:
    """SequenceMatcher ratio with autojunk disabled (identical to 1.0)."""
    if not left and not right:
        return 1.0
    if not left or not right:
        return 0.0
    return SequenceMatcher(None, left, right, autojunk=False).ratio()


def round_score(value: float) -> float:
    return round(float(value), SCORE_DECIMALS)


@dataclass(frozen=True)
class PreparedTarget:
    """A main record or variant text prepared for candidate matching."""

    key: str
    record_id: str
    variant_index: int | None
    variant_kind: str
    record: Mapping[str, Any]
    source_lines: tuple[str, ...]
    skeleton: str
    grams: frozenset[str]


@dataclass(frozen=True)
class ScoredTarget:
    score: float
    prefilter: float
    target: PreparedTarget


def prepare_lines(
    record: Mapping[str, Any],
    *,
    lines: Sequence[str],
    key: str,
    record_id: str,
    variant_index: int | None,
    variant_kind: str,
) -> PreparedTarget:
    prepared_lines = tuple(lines)
    skeleton = joined_skeleton(prepared_lines)
    return PreparedTarget(
        key=key,
        record_id=record_id,
        variant_index=variant_index,
        variant_kind=variant_kind,
        record=record,
        source_lines=prepared_lines,
        skeleton=skeleton,
        grams=character_ngrams(skeleton),
    )


def prepare_record(record: Mapping[str, Any]) -> PreparedTarget:
    record_id = record["composition_id"]
    return prepare_lines(
        record,
        lines=record["lines"],
        key=record_id,
        record_id=record_id,
        variant_index=None,
        variant_kind="main",
    )


def prepare_record_targets(
    records: Iterable[Mapping[str, Any]],
    *,
    include_variants: bool = False,
) -> list[PreparedTarget]:
    """Prepare main records and optionally their structured text variants."""
    targets: list[PreparedTarget] = []
    for record in records:
        targets.append(prepare_record(record))
        if not include_variants:
            continue
        record_id = record["composition_id"]
        for index, variant in enumerate(record.get("variants", [])):
            targets.append(
                prepare_lines(
                    record,
                    lines=variant["text"].splitlines(),
                    key=f"{record_id}#variant:{index}",
                    record_id=record_id,
                    variant_index=index,
                    variant_kind=variant["kind"],
                )
            )
    return targets


def select_prefilter_candidates(
    query_skeleton: str,
    query_grams: frozenset[str],
    targets: Sequence[PreparedTarget],
    limit: int,
) -> list[tuple[float, PreparedTarget]]:
    """Return the top *limit* targets by 3-gram Dice, deterministically sorted."""
    ranked: list[tuple[float, str, PreparedTarget]] = []
    for target in targets:
        prefilter = dice_coefficient(query_grams, target.grams)
        ranked.append((prefilter, target.key, target))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [(prefilter, target) for prefilter, _key, target in ranked[:limit]]


def score_candidates(
    query_skeleton: str,
    query_grams: frozenset[str],
    targets: Sequence[PreparedTarget],
    limit: int,
) -> list[ScoredTarget]:
    """Prefilter then score candidates with SequenceMatcher."""
    candidates = select_prefilter_candidates(
        query_skeleton, query_grams, targets, limit
    )
    scored = [
        ScoredTarget(
            score=sequence_similarity(query_skeleton, target.skeleton),
            prefilter=prefilter,
            target=target,
        )
        for prefilter, target in candidates
    ]
    scored.sort(key=lambda item: (-item.score, -item.prefilter, item.target.key))
    return scored


def best_candidate(
    query_lines: Sequence[str],
    targets: Sequence[PreparedTarget],
    *,
    limit: int,
) -> ScoredTarget:
    query_skeleton = joined_skeleton(query_lines)
    query_grams = character_ngrams(query_skeleton)
    scored = score_candidates(query_skeleton, query_grams, targets, limit)
    if not scored:
        raise ReconciliationError("No candidate targets available for matching")
    return scored[0]


def find_prepared_target(
    targets: Sequence[PreparedTarget],
    *,
    record_id: str,
    variant_index: int | None,
) -> PreparedTarget:
    for target in targets:
        if target.record_id == record_id and target.variant_index == variant_index:
            return target
    raise ReconciliationError(
        f"Requested target {record_id!r} variant {variant_index!r} not found"
    )


# ---------------------------------------------------------------------------
# Raw loading and snapshot
# ---------------------------------------------------------------------------


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_raw_collections(raw_dir: Path = RAW_DIR) -> dict[str, dict[str, Any]]:
    documents: dict[str, dict[str, Any]] = {}
    missing: list[str] = []
    for collection, filename in RAW_COLLECTION_FILES:
        path = raw_dir / filename
        if not path.exists():
            missing.append(str(path))
            continue
        documents[collection] = json.loads(path.read_text(encoding="utf-8"))
    if missing:
        raise ReconciliationError(
            "Missing raw collection file(s): " + ", ".join(missing)
        )
    return documents


def build_source_snapshot(
    raw_dir: Path, documents: Mapping[str, Mapping[str, Any]]
) -> dict[str, Any]:
    files: list[dict[str, Any]] = []
    for collection, filename in RAW_COLLECTION_FILES:
        path = raw_dir / filename
        document = documents[collection]
        records = document.get("records", [])
        files.append(
            {
                "file": filename,
                "collection": collection,
                "count": len(records),
                "sha256": sha256_file(path),
            }
        )
    return {"raw_files": files}


def validate_raw_counts(documents: Mapping[str, Mapping[str, Any]]) -> None:
    expected = {
        "sggs_shabad": schema.TARGET_SGGS_SHABAD_COUNT,
        "sggs_salok": schema.TARGET_SGGS_SALOK_TOTAL_RECORDS,
        "gv_pad": schema.TARGET_GV_MAIN_PAD_COUNT,
        "gv_sakhi": schema.TARGET_GV_MAIN_SAKHI_COUNT,
        "gv_ramaini": schema.TARGET_GV_RAMAINI_COUNT,
        "pad_parishisht": schema.TARGET_PAD_PARISHISHT_COUNT,
        "sakhi_parishisht": schema.TARGET_SAKHI_PARISHISHT_COUNT,
        "popular_doha": schema.TARGET_POPULAR_DOHA_COUNT,
    }
    for collection, target in expected.items():
        actual = len(documents[collection]["records"])
        if actual != target:
            raise ReconciliationError(
                f"{collection}: raw record count {actual} != frozen target {target}"
            )


# ---------------------------------------------------------------------------
# Crosswalk builders
# ---------------------------------------------------------------------------


def _salok_identity(record: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "sggs_salok_id": record["composition_id"],
        "salok_number": record.get("salok_number"),
        "canonical": bool(record.get("canonical")),
        "supplement_number": record.get("supplement_number"),
        "author": record.get("author", "Kabir"),
        "source_headings": list(record.get("source_headings", [])),
    }


def build_pp_sggs_shabads_crosswalk(
    pp_records: Sequence[Mapping[str, Any]],
    shabad_records: Sequence[Mapping[str, Any]],
    shabad_targets: Sequence[PreparedTarget],
) -> dict[str, Any]:
    threshold = THRESHOLDS["pp_sggs_shabad"]
    limit = PREFILTER_LIMITS["pp_sggs_shabad"]
    links: list[dict[str, Any]] = []
    unmatched_pp: list[dict[str, Any]] = []
    for pp in sorted(pp_records, key=lambda item: item["order"]):
        best = best_candidate(pp["lines"], shabad_targets, limit=limit)
        shabad = best.target.record
        if best.score >= threshold:
            links.append(
                {
                    "pp_id": pp["composition_id"],
                    "pp_number": pp["pad_number"],
                    "pp_title": pp["title"],
                    "sggs_shabad_id": shabad["composition_id"],
                    "shabad_number": shabad["shabad_number"],
                    "source_number": shabad.get("source_number"),
                    "sggs_title": shabad["title"],
                    "score": round_score(best.score),
                    "prefilter_dice": round_score(best.prefilter),
                }
            )
        else:
            unmatched_pp.append(
                {
                    "pp_id": pp["composition_id"],
                    "pp_number": pp["pad_number"],
                    "best_candidate_id": shabad["composition_id"],
                    "best_score": round_score(best.score),
                }
            )
    matched_shabad_ids = {link["sggs_shabad_id"] for link in links}
    unmatched_shabads = [
        {
            "sggs_shabad_id": shabad["composition_id"],
            "shabad_number": shabad["shabad_number"],
            "source_number": shabad.get("source_number"),
        }
        for shabad in sorted(shabad_records, key=lambda item: item["order"])
        if shabad["composition_id"] not in matched_shabad_ids
    ]
    return {
        "threshold": threshold,
        "prefilter_limit": limit,
        "source_count": len(pp_records),
        "target_count": len(shabad_records),
        "matched_count": len(links),
        "unmatched_pp_count": len(unmatched_pp),
        "unmatched_shabad_count": len(unmatched_shabads),
        "links": links,
        "unmatched_pp": unmatched_pp,
        "unmatched_sggs_shabads": unmatched_shabads,
    }


def build_sp_sggs_saloks_crosswalk(
    sp_records: Sequence[Mapping[str, Any]],
    salok_targets: Sequence[PreparedTarget],
) -> dict[str, Any]:
    threshold = THRESHOLDS["sp_sggs_salok"]
    limit = PREFILTER_LIMITS["sp_sggs_salok"]
    links: list[dict[str, Any]] = []
    unmatched_sp: list[dict[str, Any]] = []
    for sp in sorted(sp_records, key=lambda item: item["order"]):
        best = best_candidate(sp["lines"], salok_targets, limit=limit)
        salok = best.target.record
        if best.score >= threshold:
            link = {
                "sp_id": sp["composition_id"],
                "sp_number": sp["sakhi_number"],
                "sp_title": sp["title"],
                "score": round_score(best.score),
                "prefilter_dice": round_score(best.prefilter),
            }
            link.update(_salok_identity(salok))
            links.append(link)
        else:
            unmatched_sp.append(
                {
                    "sp_id": sp["composition_id"],
                    "sp_number": sp["sakhi_number"],
                    "best_candidate_id": salok["composition_id"],
                    "best_score": round_score(best.score),
                }
            )
    matched_salok_ids = {link["sggs_salok_id"] for link in links}
    return {
        "threshold": threshold,
        "prefilter_limit": limit,
        "source_count": len(sp_records),
        "target_count": len(salok_targets),
        "matched_count": len(links),
        "matched_canonical_count": sum(1 for link in links if link["canonical"]),
        "matched_supplemental_count": sum(
            1 for link in links if not link["canonical"]
        ),
        "unmatched_sp_count": len(unmatched_sp),
        "unmatched_sggs_salok_ids": sorted(
            target.record_id
            for target in salok_targets
            if target.record_id not in matched_salok_ids
        ),
        "links": links,
        "unmatched_sp": unmatched_sp,
    }


def build_sggs_shabads_gv_pads_crosswalk(
    shabad_records: Sequence[Mapping[str, Any]],
    gv_pad_targets: Sequence[PreparedTarget],
) -> tuple[dict[str, Any], dict[str, ScoredTarget]]:
    threshold = THRESHOLDS["sggs_shabad_gv_pad"]
    limit = PREFILTER_LIMITS["sggs_shabad_gv_pad"]
    links: list[dict[str, Any]] = []
    unmatched: list[dict[str, Any]] = []
    by_shabad: dict[str, ScoredTarget] = {}
    for shabad in sorted(shabad_records, key=lambda item: item["order"]):
        best = best_candidate(shabad["lines"], gv_pad_targets, limit=limit)
        by_shabad[shabad["composition_id"]] = best
        target = best.target
        pad = target.record
        if best.score >= threshold:
            links.append(
                {
                    "sggs_shabad_id": shabad["composition_id"],
                    "shabad_number": shabad["shabad_number"],
                    "sggs_title": shabad["title"],
                    "gv_pad_id": target.record_id,
                    "gv_variant_index": target.variant_index,
                    "gv_variant_kind": target.variant_kind,
                    "gv_raag_key": pad["raag_key"],
                    "gv_pad_number": pad["pad_number"],
                    "gv_title": pad["title"],
                    "score": round_score(best.score),
                    "prefilter_dice": round_score(best.prefilter),
                }
            )
        else:
            unmatched.append(
                {
                    "sggs_shabad_id": shabad["composition_id"],
                    "shabad_number": shabad["shabad_number"],
                    "best_candidate_id": target.record_id,
                    "best_variant_index": target.variant_index,
                    "best_variant_kind": target.variant_kind,
                    "best_score": round_score(best.score),
                }
            )
    return (
        {
            "threshold": threshold,
            "prefilter_limit": limit,
            "source_count": len(shabad_records),
            "target_count": len(gv_pad_targets),
            "matched_count": len(links),
            "unmatched_count": len(unmatched),
            "links": links,
            "unmatched": unmatched,
        },
        by_shabad,
    )


def build_pp_gv_pads_crosswalk(
    pp_records: Sequence[Mapping[str, Any]],
    pp_shabad_links: Sequence[Mapping[str, Any]],
    shabad_gv: Mapping[str, ScoredTarget],
    gv_pad_targets: Sequence[PreparedTarget],
) -> tuple[dict[str, Any], dict[str, ScoredTarget]]:
    threshold = THRESHOLDS["pp_gv_pad_direct"]
    limit = PREFILTER_LIMITS["pp_gv_pad_direct"]
    direct_links: list[dict[str, Any]] = []
    direct_best: dict[str, ScoredTarget] = {}
    for pp in sorted(pp_records, key=lambda item: item["order"]):
        best = best_candidate(pp["lines"], gv_pad_targets, limit=limit)
        direct_best[pp["composition_id"]] = best
        target = best.target
        pad = target.record
        if best.score >= threshold:
            direct_links.append(
                {
                    "pp_id": pp["composition_id"],
                    "pp_number": pp["pad_number"],
                    "pp_title": pp["title"],
                    "gv_pad_id": target.record_id,
                    "gv_variant_index": target.variant_index,
                    "gv_variant_kind": target.variant_kind,
                    "gv_raag_key": pad["raag_key"],
                    "gv_pad_number": pad["pad_number"],
                    "gv_title": pad["title"],
                    "score": round_score(best.score),
                    "prefilter_dice": round_score(best.prefilter),
                }
            )

    pp_by_id = {pp["composition_id"]: pp for pp in pp_records}
    bridge_links: list[dict[str, Any]] = []
    for pp_link in sorted(pp_shabad_links, key=lambda item: item["pp_number"]):
        shabad_id = pp_link["sggs_shabad_id"]
        shabad_gv_best = shabad_gv.get(shabad_id)
        if shabad_gv_best is None or shabad_gv_best.score < THRESHOLDS["sggs_shabad_gv_pad"]:
            continue
        pp_id = pp_link["pp_id"]
        pp = pp_by_id[pp_id]
        gv_target = shabad_gv_best.target
        direct_best_for_pp = direct_best[pp_id]
        if (
            direct_best_for_pp.target.record_id == gv_target.record_id
            and direct_best_for_pp.target.variant_index == gv_target.variant_index
        ):
            direct_score = direct_best_for_pp.score
        else:
            query_skel = joined_skeleton(pp["lines"])
            direct_score = sequence_similarity(query_skel, gv_target.skeleton)
        pad = gv_target.record
        bridge_links.append(
            {
                "pp_id": pp_id,
                "pp_number": pp["pad_number"],
                "sggs_shabad_id": shabad_id,
                "shabad_number": pp_link["shabad_number"],
                "gv_pad_id": gv_target.record_id,
                "gv_variant_index": gv_target.variant_index,
                "gv_variant_kind": gv_target.variant_kind,
                "gv_raag_key": pad["raag_key"],
                "gv_pad_number": pad["pad_number"],
                "gv_title": pad["title"],
                "pp_sggs_score": pp_link["score"],
                "sggs_gv_score": round_score(shabad_gv_best.score),
                "direct_pp_gv_score": round_score(direct_score),
                "direct_meets_threshold": direct_score >= threshold,
                "direct_best_agrees": bool(
                    direct_best_for_pp.target.record_id == gv_target.record_id
                    and direct_best_for_pp.target.variant_index
                    == gv_target.variant_index
                ),
            }
        )

    matched_direct_ids = {link["pp_id"] for link in direct_links}
    crosswalk = {
        "threshold": threshold,
        "prefilter_limit": limit,
        "direct": {
            "source_count": len(pp_records),
            "target_count": len(gv_pad_targets),
            "matched_count": len(direct_links),
            "links": direct_links,
            "unmatched_pp_ids": [
                pp["composition_id"]
                for pp in sorted(pp_records, key=lambda item: item["order"])
                if pp["composition_id"] not in matched_direct_ids
            ],
        },
        "bridge": {
            "matched_count": len(bridge_links),
            "links": bridge_links,
        },
    }
    return crosswalk, direct_best


def build_pp_only_dispositions(
    pp_records: Sequence[Mapping[str, Any]],
    pp_sggs: Mapping[str, Any],
    direct_best: Mapping[str, ScoredTarget],
) -> dict[str, Any]:
    """Resolve every PP-only pad to one reviewed disposition.

    ``PP_ONLY_DISPOSITIONS`` is the reviewed decision table. This function
    joins it to the raw PP records and to the deterministic direct PP->GV best
    candidate so the generated JSON records both the decision and the scored
    evidence behind it.
    """
    unmatched_ids = {entry["pp_id"] for entry in pp_sggs["unmatched_pp"]}
    unmatched_pp = sorted(
        (
            record
            for record in pp_records
            if record["composition_id"] in unmatched_ids
        ),
        key=lambda item: item["order"],
    )
    _require(
        len(unmatched_pp) == pp_sggs["unmatched_pp_count"],
        "PP-only dispositions: unmatched PP id count mismatch",
    )
    numbers = [record["pad_number"] for record in unmatched_pp]
    _require(
        len(numbers) == len(set(numbers)),
        "PP-only dispositions: duplicate PP number in unmatched set",
    )
    _require(
        set(numbers) == set(PP_ONLY_DISPOSITIONS),
        "PP-only dispositions: reviewed decision table must cover exactly the "
        "unmatched PP pads",
    )

    threshold = THRESHOLDS["pp_gv_pad_direct"]
    counts = {
        "linked": 0,
        "unique_candidate": 0,
        "duplicate_of": 0,
        "exclude": 0,
    }
    items: list[dict[str, Any]] = []
    for record in unmatched_pp:
        number = record["pad_number"]
        decision = PP_ONLY_DISPOSITIONS[number]
        disposition = decision["disposition"]
        review_note = decision["review_note"]
        additional_links = list(decision.get("additional_links", []))
        _require(
            isinstance(review_note, str) and bool(review_note.strip()),
            f"PP-only dispositions: missing review note for PP {number}",
        )
        _require(
            all(
                isinstance(link, str) and bool(link.strip())
                for link in additional_links
            ),
            f"PP-only dispositions: invalid additional link for PP {number}",
        )

        category, separator, target_id = disposition.partition(":")
        _require(
            category in counts,
            f"PP-only dispositions: invalid disposition {disposition!r}",
        )
        if category == "unique_candidate":
            _require(
                separator == "" and target_id == "",
                f"PP-only dispositions: unique_candidate must not carry a target: PP {number}",
            )
            linked_id = None
        else:
            _require(
                separator == ":" and bool(target_id.strip()),
                f"PP-only dispositions: {category} requires a target: PP {number}",
            )
            linked_id = target_id
            if category == "linked":
                _require(
                    linked_id not in additional_links,
                    f"PP-only dispositions: primary link repeated in additional links: PP {number}",
                )
        _require(
            len(additional_links) == len(set(additional_links)),
            f"PP-only dispositions: duplicate additional links: PP {number}",
        )
        _require(
            category == "linked" or not additional_links,
            f"PP-only dispositions: additional links require a linked disposition: PP {number}",
        )

        best = direct_best[record["composition_id"]]
        direct_candidate = {
            "gv_pad_id": best.target.record_id,
            "gv_variant_index": best.target.variant_index,
            "gv_variant_kind": best.target.variant_kind,
            "score": round_score(best.score),
            "meets_threshold": best.score >= threshold,
        }
        counts[category] += 1
        items.append(
            {
                "pp_id": record["composition_id"],
                "pp_number": number,
                "pp_title": record["title"],
                "disposition": disposition,
                "category": category,
                "linked_canonical_id": linked_id,
                "additional_links": additional_links,
                "review_method": "manual_review",
                "review_note": review_note,
                "direct_pp_gv_candidate": direct_candidate,
            }
        )

    _require(
        sum(counts.values()) == len(items) == len(unmatched_pp),
        "PP-only dispositions: category counts do not sum to total",
    )
    return {
        "total": len(items),
        "counts": counts,
        "items": items,
    }


def build_sggs_saloks_gv_sakhis_crosswalk(
    salok_records: Sequence[Mapping[str, Any]],
    sp_links: Sequence[Mapping[str, Any]],
    gv_sakhi_targets: Sequence[PreparedTarget],
) -> tuple[dict[str, Any], dict[str, Any]]:
    threshold = THRESHOLDS["sggs_salok_gv_sakhi_variant"]
    limit = PREFILTER_LIMITS["sggs_salok_gv_sakhi_variant"]
    sp_covered_ids = {link["sggs_salok_id"] for link in sp_links}
    canonical = sorted(
        (record for record in salok_records if record.get("canonical")),
        key=lambda item: item["order"],
    )
    other_author = [
        record
        for record in canonical
        if record["composition_id"] not in sp_covered_ids
        and record.get("author", "Kabir") != "Kabir"
    ]
    kabir_uncovered = [
        record
        for record in canonical
        if record["composition_id"] not in sp_covered_ids
        and record.get("author", "Kabir") == "Kabir"
    ]

    links: list[dict[str, Any]] = []
    unmatched: list[dict[str, Any]] = []
    for salok in kabir_uncovered:
        query_skeleton = joined_skeleton(salok["lines"])
        query_grams = character_ngrams(query_skeleton)
        scored = score_candidates(
            query_skeleton, query_grams, gv_sakhi_targets, limit
        )
        auto_best = scored[0]
        override = REVIEWED_SALOK_GV_OVERRIDES.get(salok["salok_number"])
        if override is not None:
            chosen_target = find_prepared_target(
                gv_sakhi_targets,
                record_id=override["gv_sakhi_id"],
                variant_index=override["variant_index"],
            )
            chosen_score = sequence_similarity(
                query_skeleton, chosen_target.skeleton
            )
            chosen = ScoredTarget(
                score=chosen_score,
                prefilter=dice_coefficient(query_grams, chosen_target.grams),
                target=chosen_target,
            )
            method = "reviewed_override"
            review_note = override["reason"]
        else:
            chosen = auto_best if auto_best.score >= threshold else None
            method = "auto"
            review_note = REVIEWED_SALOK_GV_NOTES.get(salok["salok_number"])

        if chosen is None:
            unmatched.append(
                {
                    "sggs_salok_id": salok["composition_id"],
                    "salok_number": salok["salok_number"],
                    "best_candidate_id": auto_best.target.record_id,
                    "best_variant_index": auto_best.target.variant_index,
                    "best_score": round_score(auto_best.score),
                }
            )
            continue

        target = chosen.target
        gv_record = target.record
        link: dict[str, Any] = {
            "sggs_salok_id": salok["composition_id"],
            "salok_number": salok["salok_number"],
            "author": salok.get("author", "Kabir"),
            "gv_sakhi_id": target.record_id,
            "gv_variant_index": target.variant_index,
            "gv_variant_kind": target.variant_kind,
            "gv_ang_key": gv_record["ang_key"],
            "gv_sakhi_number": gv_record["sakhi_number"],
            "gv_title": gv_record["title"],
            "score": round_score(chosen.score),
            "prefilter_dice": round_score(chosen.prefilter),
            "method": method,
            "threshold": threshold,
        }
        if review_note:
            link["review_note"] = review_note
        # Keep the automatic best as a transparent runner-up for review.
        link["auto_best_candidate"] = {
            "gv_sakhi_id": auto_best.target.record_id,
            "gv_variant_index": auto_best.target.variant_index,
            "gv_variant_kind": auto_best.target.variant_kind,
            "score": round_score(auto_best.score),
        }
        links.append(link)

    other_author_payload = []
    for record in other_author:
        payload = _salok_identity(record)
        payload["attribution"] = record.get("attribution")
        other_author_payload.append(payload)

    matched_salok_ids = {link["sggs_salok_id"] for link in links}
    supplemental_links = [
        link for link in sp_links if not link["canonical"]
    ]
    coverage = {
        "canonical_total": len(canonical),
        "covered_by_sakhi_parishisht": sum(
            1 for record in canonical if record["composition_id"] in sp_covered_ids
        ),
        "covered_by_gv_sakhi_variant": len(links),
        "other_author": len(other_author_payload),
        "other_author_salok_numbers": [
            record["salok_number"] for record in other_author
        ],
        "covered_total": (
            sum(
                1
                for record in canonical
                if record["composition_id"] in sp_covered_ids
            )
            + len(links)
            + len(other_author_payload)
        ),
        "supplemental_covered_by_sakhi_parishisht": len(supplemental_links),
        "supplemental_saloks_total": sum(
            1 for record in salok_records if not record.get("canonical")
        ),
        "all_canonical_accounted": (
            sum(
                1
                for record in canonical
                if record["composition_id"] in sp_covered_ids
            )
            + len(links)
            + len(other_author_payload)
            == len(canonical)
        ),
        "gv_matched_salok_numbers": [
            link["salok_number"] for link in links
        ],
    }
    crosswalk = {
        "threshold": threshold,
        "prefilter_limit": limit,
        "scope": (
            "Kabir-authored canonical saloks not covered by Sakhi-Parishisht; "
            "matched against Granthavali sakhi main texts and structured variants"
        ),
        "source_count": len(kabir_uncovered),
        "target_count": len(gv_sakhi_targets),
        "matched_count": len(links),
        "unmatched_count": len(unmatched),
        "reviewed_override_count": sum(
            1 for link in links if link["method"] == "reviewed_override"
        ),
        "links": links,
        "unmatched": unmatched,
        "other_author_saloks": other_author_payload,
    }
    return crosswalk, coverage


def build_metadata_variants(
    documents: Mapping[str, Mapping[str, Any]],
    pp_sggs: Mapping[str, Any],
    sp_saloks: Mapping[str, Any],
    shabad_gv: Mapping[str, Any],
    salok_gv: Mapping[str, Any],
) -> dict[str, Any]:
    shabads = documents["sggs_shabad"]["records"]
    saloks = documents["sggs_salok"]["records"]
    pp_records = documents["pad_parishisht"]["records"]
    sp_records = documents["sakhi_parishisht"]["records"]
    gv_pads = documents["gv_pad"]["records"]
    gv_sakhis = documents["gv_sakhi"]["records"]

    author_attributions = []
    for record in sorted(saloks, key=lambda item: item["order"]):
        if record["composition_id"] not in {f"sggs_salok_{n}" for n in schema.OTHER_AUTHOR_SALOKS}:
            continue
        attribution = record.get("attribution") or {}
        author_attributions.append(
            {
                "sggs_salok_id": record["composition_id"],
                "salok_number": record["salok_number"],
                "author": record["author"],
                "evidence": attribution.get("evidence"),
                "note": attribution.get("note"),
                "source_headings": list(record.get("source_headings", [])),
            }
        )

    source_headings = []
    for record in sorted(saloks, key=lambda item: item["order"]):
        headings = list(record.get("source_headings", []))
        if not headings:
            continue
        source_headings.append(
            {
                "sggs_salok_id": record["composition_id"],
                "salok_number": record.get("salok_number"),
                "supplement_number": record.get("supplement_number"),
                "author": record.get("author", "Kabir"),
                "headings": headings,
            }
        )

    unnumbered_shabads = []
    for record in sorted(shabads, key=lambda item: item["order"]):
        if record.get("source_number") is None:
            unnumbered_shabads.append(
                {
                    "sggs_shabad_id": record["composition_id"],
                    "shabad_number": record["shabad_number"],
                    "source_number": record.get("source_number"),
                    "title": record["title"],
                    "note": (
                        "Source entry has no printed number; retained at its "
                        "source position as shabad 26 with an incipit title."
                    ),
                }
            )

    sp_by_salok = {link["sggs_salok_id"]: link["sp_id"] for link in sp_saloks["links"]}
    supplemental_saloks = []
    for record in sorted(saloks, key=lambda item: item["order"]):
        if record.get("canonical"):
            continue
        supplemental_saloks.append(
            {
                "sggs_salok_id": record["composition_id"],
                "supplement_number": record.get("supplement_number"),
                "salok_number": record.get("salok_number"),
                "source_headings": list(record.get("source_headings", [])),
                "author": record.get("author", "Kabir"),
                "matched_sp_id": sp_by_salok.get(record["composition_id"]),
            }
        )

    pp_links = pp_sggs["links"]
    sh_gv_links = shabad_gv["links"]
    sp_links = sp_saloks["links"]
    salok_gv_links = salok_gv["links"]

    pp_title_differs = sum(
        1 for link in pp_links if link["pp_title"] != link["sggs_title"]
    )
    shabad_gv_title_differs = sum(
        1 for link in sh_gv_links if link["sggs_title"] != link["gv_title"]
    )
    sp_salok_label_differs = sum(
        1
        for link in sp_links
        if link["sp_title"]
        != (
            f"सलोक {link['salok_number']}"
            if link.get("salok_number") is not None
            else "परिशिष्ट सलोक"
        )
    )
    salok_gv_title_differs = sum(
        1 for link in salok_gv_links if link["gv_title"]
    )

    return {
        "author_attributions": author_attributions,
        "source_headings": source_headings,
        "unnumbered_shabads": unnumbered_shabads,
        "supplemental_saloks": supplemental_saloks,
        "title_schemes": {
            "pp_pads": {
                "count": len(pp_records),
                "field": "title",
                "pattern": "पद परिशिष्ट {pad_number}",
            },
            "sp_entries": {
                "count": len(sp_records),
                "field": "title",
                "pattern": "साखी परिशिष्ट {sakhi_number}",
            },
            "sggs_shabads": {
                "count": len(shabads),
                "field": "title",
                "pattern": "incipit-based title; one unnumbered entry recovered",
            },
            "gv_pads": {
                "count": len(gv_pads),
                "field": "title",
                "pattern": "{raag_title} {pad_number}",
            },
            "gv_sakhis": {
                "count": len(gv_sakhis),
                "field": "title",
                "pattern": "{ang_title} {sakhi_number}",
            },
        },
        "matched_title_differences": {
            "pp_pad_vs_sggs_shabad": {
                "matched": len(pp_links),
                "title_differs_count": pp_title_differs,
                "note": "PP uses generic ordinal titles; SGGS uses incipit titles.",
            },
            "sggs_shabad_vs_gv_pad": {
                "matched": len(sh_gv_links),
                "title_differs_count": shabad_gv_title_differs,
                "note": "SGGS uses incipit titles; GV uses '<raag> <number>' titles.",
            },
            "sp_entry_vs_sggs_salok": {
                "matched": len(sp_links),
                "title_differs_count": sp_salok_label_differs,
                "note": (
                    "SP uses generic ordinal titles; SGGS saloks use numbered "
                    "entries and optional source headings."
                ),
            },
            "sggs_salok_vs_gv_sakhi": {
                "matched": len(salok_gv_links),
                "title_differs_count": salok_gv_title_differs,
                "note": "SGGS saloks have no title field; GV sakhis use '<ang> <number>' titles.",
            },
        },
    }


# ---------------------------------------------------------------------------
# Frozen census and reader-work mapping (Phase 2.3)
# ---------------------------------------------------------------------------


def _collection_stats(records: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    return {
        "records": len(records),
        "main_lines": sum(len(record["lines"]) for record in records),
        "notes": sum(len(record.get("notes", [])) for record in records),
        "variants": sum(len(record.get("variants", [])) for record in records),
    }


def _combine_stats(*parts: Mapping[str, int]) -> dict[str, int]:
    keys = ("records", "main_lines", "notes", "variants")
    return {key: sum(part[key] for part in parts) for key in keys}


def build_census(
    documents: Mapping[str, Mapping[str, Any]],
    pp_only_dispositions: Mapping[str, Any],
) -> dict[str, Any]:
    """Build the frozen manifest census and reader-work mapping.

    Every count is derived from the immutable raw collections and the reviewed
    PP-only dispositions, then asserted against the frozen targets in
    :mod:`scripts.kabir.canonical.schema`.
    """

    def check(condition: bool, message: str) -> None:
        if not condition:
            raise ReconciliationError(f"census: {message}")

    shabads = documents["sggs_shabad"]["records"]
    saloks = documents["sggs_salok"]["records"]
    gv_pads = documents["gv_pad"]["records"]
    gv_sakhis = documents["gv_sakhi"]["records"]
    gv_ramainis = documents["gv_ramaini"]["records"]
    pp_records = documents["pad_parishisht"]["records"]
    sp_records = documents["sakhi_parishisht"]["records"]
    dohas = documents["popular_doha"]["records"]

    # --- Raw collection partitions -------------------------------------
    check(
        [record["shabad_number"] for record in shabads]
        == list(range(1, schema.TARGET_SGGS_SHABAD_COUNT + 1)),
        "shabad numbers must be 1..150 in source order",
    )
    check(
        [record["order"] for record in shabads]
        == list(range(1, schema.TARGET_SGGS_SHABAD_COUNT + 1)),
        "shabad orders must be contiguous",
    )
    check(
        all(
            record["composition_id"]
            == f"sggs_shabad_{record['shabad_number']}"
            for record in shabads
        ),
        "unexpected SGGS shabad composition id",
    )
    check(
        [record["order"] for record in saloks]
        == list(range(1, schema.TARGET_SGGS_SALOK_TOTAL_RECORDS + 1)),
        "salok orders must be contiguous",
    )
    salok_canonical = [record for record in saloks if record["canonical"]]
    salok_supplemental = [
        record for record in saloks if not record["canonical"]
    ]
    check(
        len(salok_canonical) == schema.TARGET_SGGS_SALOK_CANONICAL_COUNT
        and len(salok_supplemental)
        == schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT,
        "salok canonical/supplemental split mismatch",
    )
    check(
        [record["salok_number"] for record in salok_canonical]
        == list(range(1, schema.TARGET_SGGS_SALOK_CANONICAL_COUNT + 1))
        and all(
            record["composition_id"] == f"sggs_salok_{record['salok_number']}"
            for record in salok_canonical
        ),
        "canonical salok numbering mismatch",
    )
    check(
        [record["supplement_number"] for record in salok_supplemental]
        == list(
            range(1, schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT + 1)
        )
        and all(
            record["composition_id"]
            == f"sggs_salok_supplement_{record['supplement_number']}"
            for record in salok_supplemental
        ),
        "supplemental salok numbering mismatch",
    )
    check(
        [record["doha_number"] for record in dohas]
        == list(range(1, schema.TARGET_POPULAR_DOHA_COUNT + 1))
        and all(
            record["composition_id"]
            == f"popular_doha_{record['doha_number']}"
            for record in dohas
        ),
        "popular doha numbering mismatch",
    )
    check(
        [record["order"] for record in gv_ramainis]
        == list(range(1, schema.TARGET_GV_RAMAINI_COUNT + 1)),
        "ramaini order mismatch",
    )
    check(
        [raag["order"] for raag in documents["gv_pad"]["raag_order"]]
        == list(range(1, schema.TARGET_GV_PAD_RAAG_COUNT + 1))
        and [raag["key"] for raag in documents["gv_pad"]["raag_order"]]
        == list(schema.GV_PAD_RAAG_KEYS),
        "GV pad raag order mismatch",
    )
    check(
        [ang["order"] for ang in documents["gv_sakhi"]["ang_order"]]
        == list(range(1, schema.TARGET_GV_SAKHI_ANG_COUNT + 1))
        and [ang["key"] for ang in documents["gv_sakhi"]["ang_order"]]
        == list(schema.GV_SAKHI_ANG_KEYS),
        "GV sakhi ang order mismatch",
    )
    check(
        [record["order"] for record in pp_records]
        == list(range(1, schema.TARGET_PAD_PARISHISHT_COUNT + 1))
        and [record["pad_number"] for record in pp_records]
        == list(range(1, schema.TARGET_PAD_PARISHISHT_COUNT + 1)),
        "PP record order/pad numbers mismatch",
    )

    dispositions_by_number = {
        item["pp_number"]: item
        for item in pp_only_dispositions["items"]
    }
    unique_pp_numbers = sorted(
        number
        for number, item in dispositions_by_number.items()
        if item["category"] == "unique_candidate"
    )
    check(
        unique_pp_numbers == list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        "unique PP set/order mismatch",
    )
    pp_by_number = {
        record["pad_number"]: record for record in pp_records
    }
    unique_pp_records = [pp_by_number[number] for number in unique_pp_numbers]
    unique_pp_set = set(unique_pp_numbers)
    linked_pp_records = [
        record
        for record in pp_records
        if record["pad_number"] not in unique_pp_set
    ]
    check(
        [record["composition_id"] for record in unique_pp_records]
        == [f"pad_parishisht_{number}" for number in unique_pp_numbers],
        "unique PP composition IDs mismatch",
    )
    check(
        [
            record["composition_id"]
            for record in unique_pp_records
            if record.get("notes")
        ]
        == list(schema.READER_UNIQUE_PP_NOTE_COMPOSITION_IDS),
        "unique PP note-bearing composition mismatch",
    )
    check(
        len(linked_pp_records) == schema.TARGET_PP_LINKED_TOTAL_COUNT,
        "linked PP record count mismatch",
    )

    collection_names = (
        "sggs_shabad",
        "sggs_salok",
        "gv_pad",
        "gv_sakhi",
        "gv_ramaini",
        "pad_parishisht",
        "sakhi_parishisht",
        "popular_doha",
    )
    collection_records = {
        "sggs_shabad": shabads,
        "sggs_salok": saloks,
        "gv_pad": gv_pads,
        "gv_sakhi": gv_sakhis,
        "gv_ramaini": gv_ramainis,
        "pad_parishisht": pp_records,
        "sakhi_parishisht": sp_records,
        "popular_doha": dohas,
    }
    raw_by_collection = {
        name: _collection_stats(collection_records[name])
        for name in collection_names
    }
    raw_stats = _combine_stats(
        *(raw_by_collection[name] for name in collection_names)
    )
    check(
        raw_stats
        == {"records": 2110, "main_lines": 9536, "notes": 209, "variants": 141},
        f"unexpected raw totals {raw_stats}",
    )

    shabad_stats = raw_by_collection["sggs_shabad"]
    salok_stats = raw_by_collection["sggs_salok"]
    gv_pad_stats = raw_by_collection["gv_pad"]
    sakhi_stats = raw_by_collection["gv_sakhi"]
    ramaini_stats = raw_by_collection["gv_ramaini"]
    pp_stats = raw_by_collection["pad_parishisht"]
    sp_stats = raw_by_collection["sakhi_parishisht"]
    doha_stats = raw_by_collection["popular_doha"]

    salok_canonical_stats = _collection_stats(salok_canonical)
    salok_supplemental_stats = _collection_stats(salok_supplemental)
    check(
        salok_canonical_stats
        == {
            "records": 243,
            "main_lines": schema.TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT,
            "notes": 0,
            "variants": 0,
        },
        f"unexpected canonical salok stats {salok_canonical_stats}",
    )
    check(
        salok_supplemental_stats
        == {
            "records": 2,
            "main_lines": schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT,
            "notes": schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_NOTE_COUNT,
            "variants": 0,
        },
        f"unexpected supplemental salok stats {salok_supplemental_stats}",
    )
    unique_pp_stats = _collection_stats(unique_pp_records)
    linked_pp_stats = _collection_stats(linked_pp_records)
    check(
        unique_pp_stats
        == {
            "records": schema.TARGET_PP_UNIQUE_COUNT,
            "main_lines": schema.TARGET_PP_UNIQUE_LINE_COUNT,
            "notes": schema.TARGET_PP_UNIQUE_NOTE_COUNT,
            "variants": 0,
        },
        f"unexpected unique PP stats {unique_pp_stats}",
    )
    check(
        linked_pp_stats == {"records": 172, "main_lines": 1400, "notes": 0, "variants": 0},
        f"unexpected linked PP stats {linked_pp_stats}",
    )
    check(
        sp_stats == {"records": 192, "main_lines": 384, "notes": 0, "variants": 0},
        f"unexpected SP stats {sp_stats}",
    )
    check(
        shabad_stats["records"] == schema.TARGET_SGGS_SHABAD_COUNT
        and shabad_stats["main_lines"] == schema.TARGET_SGGS_SHABAD_LINE_COUNT
        and shabad_stats["notes"] == schema.TARGET_SGGS_SHABAD_NOTE_COUNT
        and shabad_stats["variants"] == 0,
        f"unexpected shabad stats {shabad_stats}",
    )
    check(
        gv_pad_stats
        == {
            "records": schema.TARGET_GV_MAIN_PAD_COUNT,
            "main_lines": schema.TARGET_GV_MAIN_PAD_LINE_COUNT,
            "notes": schema.TARGET_GV_MAIN_PAD_NOTE_COUNT,
            "variants": schema.TARGET_GV_MAIN_PAD_VARIANT_COUNT,
        },
        f"unexpected GV pad stats {gv_pad_stats}",
    )
    check(
        sakhi_stats
        == {
            "records": schema.TARGET_GV_MAIN_SAKHI_COUNT,
            "main_lines": schema.TARGET_GV_MAIN_SAKHI_LINE_COUNT,
            "notes": schema.TARGET_GV_MAIN_SAKHI_NOTE_COUNT,
            "variants": schema.TARGET_GV_MAIN_SAKHI_VARIANT_COUNT,
        },
        f"unexpected sakhi stats {sakhi_stats}",
    )
    check(
        ramaini_stats
        == {
            "records": schema.TARGET_GV_RAMAINI_COUNT,
            "main_lines": schema.TARGET_GV_RAMAINI_LINE_COUNT,
            "notes": 0,
            "variants": 0,
        },
        f"unexpected ramaini stats {ramaini_stats}",
    )
    check(
        doha_stats
        == {
            "records": schema.TARGET_POPULAR_DOHA_COUNT,
            "main_lines": schema.TARGET_POPULAR_DOHA_LINE_COUNT,
            "notes": 0,
            "variants": 0,
        },
        f"unexpected doha stats {doha_stats}",
    )

    # --- Reader grouping and per-genre composition statistics ---------
    pad_stats = _combine_stats(gv_pad_stats, unique_pp_stats)
    stats_by_genre = {
        "shabad": shabad_stats,
        "salok": salok_stats,
        "doha": doha_stats,
        "ramaini": ramaini_stats,
        "sakhi": sakhi_stats,
        "pad": pad_stats,
    }

    # Shabad reader mapping: one work and one composition per shabad.
    shabad_mapping = {
        "work_uid_pattern": "kabir_shabad_{shabad_number}",
        "work_id_rule": "shabad_number (numeric id equals shabad number)",
        "canonical_order_rule": "shabad_number (1..150; source order)",
        "composition_id_pattern": "sggs_shabad_{shabad_number}",
        "scope": "canonical_core",
        "work_count": len(shabads),
        "composition_count": len(shabads),
        "main_line_count": shabad_stats["main_lines"],
        "note_count": shabad_stats["notes"],
        "variant_count": shabad_stats["variants"],
        "added_legacy_work_uid": "kabir_shabad_26",
        "note": (
            "All existing kabir_shabad_<N> UIDs (1..25, 27..150) are preserved; "
            "kabir_shabad_26 is the single new shabad work completing 1..150."
        ),
    }

    # Salok reader mapping: one work and one composition per salok; the two
    # appended SGGS extras stay after canonical 1..243 in an appendix scope.
    salok_canonical_mapping = {
        "work_uid_pattern": "kabir_salok_{salok_number}",
        "work_id_rule": "salok_number (numeric id equals salok number)",
        "canonical_order_rule": "salok_number (1..243; canonical SGGS sequence)",
        "composition_id_pattern": "sggs_salok_{salok_number}",
        "scope": "canonical_core",
        "work_count": len(salok_canonical),
        "composition_count": len(salok_canonical),
        "main_line_count": salok_canonical_stats["main_lines"],
        "note_count": salok_canonical_stats["notes"],
        "variant_count": salok_canonical_stats["variants"],
    }
    salok_supplemental_items = []
    for record in salok_supplemental:
        composition_id = record["composition_id"]
        work_uid = schema.READER_SUPPLEMENTAL_SALOK_WORK_UIDS[composition_id]
        work_id = int(work_uid.rsplit("_", 1)[1])
        check(
            work_id == record["order"] == 244 + record["supplement_number"] - 1,
            f"unexpected supplemental salok work id for {composition_id}",
        )
        salok_supplemental_items.append(
            {
                "supplement_number": record["supplement_number"],
                "composition_id": composition_id,
                "salok_number": None,
                "work_uid": work_uid,
                "work_id": work_id,
                "canonical_order": record["order"],
                "scope": "supplemental_sggs_appendix",
                "main_line_count": len(record["lines"]),
                "note_count": len(record.get("notes", [])),
            }
        )
    salok_mapping = {
        "canonical": salok_canonical_mapping,
        "supplemental": {
            "scope": "supplemental_sggs_appendix",
            "label_hi": "परिशिष्ट सलोक (श्री गुरु ग्रंथ साहिब परिशिष्ट)",
            "label_en": "Supplemental SGGS Appendix Saloks",
            "placement": (
                "Published after canonical salok 243 in a separately labeled "
                "appendix section; not counted as canonical saloks."
            ),
            "work_count": len(salok_supplemental_items),
            "composition_count": len(salok_supplemental_items),
            "main_line_count": salok_supplemental_stats["main_lines"],
            "note_count": salok_supplemental_stats["notes"],
            "variant_count": salok_supplemental_stats["variants"],
            "items": salok_supplemental_items,
        },
    }

    # Doha reader mapping: supplemental popular works outside canonical core.
    doha_mapping = {
        "work_uid_pattern": "kabir_doha_{doha_number}",
        "work_id_rule": "doha_number (numeric id equals doha number)",
        "canonical_order_rule": "doha_number (1..84; supplemental selection order)",
        "composition_id_pattern": "popular_doha_{doha_number}",
        "scope": "supplemental_popular",
        "work_count": len(dohas),
        "composition_count": len(dohas),
        "main_line_count": doha_stats["main_lines"],
        "note_count": doha_stats["notes"],
        "variant_count": doha_stats["variants"],
        "selection_note": documents["popular_doha"].get(
            "selection_note", "Popular selection (curated, not complete/exhaustive)"
        ),
    }

    # Ramaini reader mapping: 7 canonical one-composition works; legacy
    # kabir_ramaini_2..8 UIDs are preserved.
    ramaini_entries = []
    for record in gv_ramainis:
        key = record["ramaini_key"]
        work_uid = schema.LEGACY_GV_RAMAINI_WORK_UIDS[key]
        work_id = int(work_uid.rsplit("_", 1)[1])
        ramaini_entries.append(
            {
                "canonical_order": record["order"],
                "ramaini_key": key,
                "title_hi": record["ramaini_title"],
                "work_uid": work_uid,
                "work_id": work_id,
                "composition_id": record["composition_id"],
                "scope": "canonical_core",
                "main_line_count": len(record["lines"]),
            }
        )
    check(
        [entry["ramaini_key"] for entry in ramaini_entries]
        == list(schema.GV_RAMAINI_KEYS),
        "ramaini key order mismatch",
    )
    excluded_suho = documents["gv_ramaini"]["excluded_suho"]
    ramaini_mapping = {
        "scope": "canonical_core",
        "order_rule": (
            "canonical_order = 1..7 source section order; one work and one "
            "composition per Ramaini"
        ),
        "work_count": len(ramaini_entries),
        "composition_count": len(ramaini_entries),
        "main_line_count": ramaini_stats["main_lines"],
        "note_count": ramaini_stats["notes"],
        "variant_count": ramaini_stats["variants"],
        "entries": ramaini_entries,
        "excluded_suho": {
            "composition_id": excluded_suho["composition_id"],
            "verse_line_count": excluded_suho["verse_line_count"],
            "published_once_as_work_uid": "kabir_pad_16",
            "legacy_alias_uid": schema.LEGACY_REMOVED_SUHO_RAMAINI_UID,
            "note": (
                "Repeated Suho pad excluded from the Ramaini section; published "
                "once as the 23-line Pad-Suho work kabir_pad_16, and legacy "
                "kabir_ramaini_1 aliases to kabir_pad_16."
            ),
        },
    }

    # Sakhi reader mapping: 59 grouped ang works preserve existing legacy
    # numeric UIDs while canonical_order follows the canonical ang TOC.
    sakhi_entries = []
    for ang in documents["gv_sakhi"]["ang_order"]:
        key = ang["key"]
        group = [
            record for record in gv_sakhis if record["ang_key"] == key
        ]
        work_uid = schema.LEGACY_GV_SAKHI_WORK_UIDS[key]
        work_id = int(work_uid.rsplit("_", 1)[1])
        check(
            [record["sakhi_number"] for record in group]
            == list(range(1, ang["main_count"] + 1))
            and [
                record["composition_id"] for record in group
            ]
            == [f"gv_sakhi_{key}_{number}" for number in range(1, ang["main_count"] + 1)],
            f"sakhi composition order mismatch for ang {key}",
        )
        group_stats = _collection_stats(group)
        sakhi_entries.append(
            {
                "canonical_order": ang["order"],
                "ang_key": key,
                "title_hi": ang["title_hi"],
                "work_uid": work_uid,
                "work_id": work_id,
                "scope": "canonical_core",
                "composition_count": len(group),
                "main_line_count": group_stats["main_lines"],
                "note_count": group_stats["notes"],
                "variant_count": group_stats["variants"],
                "first_composition_id": group[0]["composition_id"],
                "last_composition_id": group[-1]["composition_id"],
            }
        )
    check(
        sum(entry["composition_count"] for entry in sakhi_entries)
        == schema.TARGET_GV_MAIN_SAKHI_COUNT
        and sum(entry["main_line_count"] for entry in sakhi_entries)
        == schema.TARGET_GV_MAIN_SAKHI_LINE_COUNT
        and sum(entry["note_count"] for entry in sakhi_entries)
        == schema.TARGET_GV_MAIN_SAKHI_NOTE_COUNT
        and sum(entry["variant_count"] for entry in sakhi_entries)
        == schema.TARGET_GV_MAIN_SAKHI_VARIANT_COUNT,
        "sakhi per-ang totals mismatch",
    )
    sakhi_mapping = {
        "scope": "canonical_core",
        "order_rule": (
            "canonical_order = canonical ang TOC order 1..59; existing legacy "
            "work UID kabir_sakhi_<N> and numeric work id are preserved for "
            "each ang; composition order = source sakhi order within the ang"
        ),
        "work_count": len(sakhi_entries),
        "composition_count": sum(
            entry["composition_count"] for entry in sakhi_entries
        ),
        "main_line_count": sakhi_stats["main_lines"],
        "note_count": sakhi_stats["notes"],
        "variant_count": sakhi_stats["variants"],
        "angs": sakhi_entries,
    }

    # Pad reader mapping: 17 grouped GV raag works preserving legacy UIDs
    # plus one new grouped work kabir_pad_18 for the 49 unique PP pads.
    gv_pad_entries = []
    for raag in documents["gv_pad"]["raag_order"]:
        key = raag["key"]
        group = [
            record for record in gv_pads if record["raag_key"] == key
        ]
        work_uid = schema.LEGACY_GV_PAD_WORK_UIDS[key]
        work_id = int(work_uid.rsplit("_", 1)[1])
        expected_pad_numbers = list(
            range(raag["first_pad_number"], raag["last_pad_number"] + 1)
        )
        check(
            len(group) == raag["main_count"]
            and [record["pad_number"] for record in group]
            == expected_pad_numbers
            and [
                record["composition_id"] for record in group
            ]
            == [f"gv_pad_{key}_{number}" for number in expected_pad_numbers],
            f"GV pad composition order mismatch for raag {key}",
        )
        group_stats = _collection_stats(group)
        gv_pad_entries.append(
            {
                "canonical_order": raag["order"],
                "raag_key": key,
                "title_hi": raag["title_hi"],
                "work_uid": work_uid,
                "work_id": work_id,
                "scope": "canonical_core",
                "composition_count": len(group),
                "main_line_count": group_stats["main_lines"],
                "note_count": group_stats["notes"],
                "variant_count": group_stats["variants"],
                "first_composition_id": group[0]["composition_id"],
                "last_composition_id": group[-1]["composition_id"],
                "first_pad_number": group[0]["pad_number"],
                "last_pad_number": group[-1]["pad_number"],
            }
        )
    check(
        sum(entry["composition_count"] for entry in gv_pad_entries)
        == schema.TARGET_GV_MAIN_PAD_COUNT
        and sum(entry["main_line_count"] for entry in gv_pad_entries)
        == schema.TARGET_GV_MAIN_PAD_LINE_COUNT
        and sum(entry["note_count"] for entry in gv_pad_entries)
        == schema.TARGET_GV_MAIN_PAD_NOTE_COUNT
        and sum(entry["variant_count"] for entry in gv_pad_entries)
        == schema.TARGET_GV_MAIN_PAD_VARIANT_COUNT,
        "GV pad per-raag totals mismatch",
    )
    unique_pp_mapping = {
        "work_uid": schema.READER_UNIQUE_PP_WORK_UID,
        "work_id": schema.READER_UNIQUE_PP_WORK_ID,
        "canonical_order": schema.READER_UNIQUE_PP_WORK_CANONICAL_ORDER,
        "scope": "parishisht_unique",
        "title_hi": schema.READER_UNIQUE_PP_WORK_TITLE_HI,
        "title_en": schema.READER_UNIQUE_PP_WORK_TITLE_EN,
        "composition_count": len(unique_pp_records),
        "main_line_count": unique_pp_stats["main_lines"],
        "note_count": unique_pp_stats["notes"],
        "variant_count": unique_pp_stats["variants"],
        "source_pad_numbers": unique_pp_numbers,
        "composition_ids": [
            record["composition_id"] for record in unique_pp_records
        ],
        "note_composition_ids": [
            record["composition_id"]
            for record in unique_pp_records
            if record.get("notes")
        ],
        "placement": (
            "Pad volume appendix section after the 17 GV raag sections; pad "
            "genre work #18 (route #/sant-kabir/pad-18 resolves kabir_pad_18)."
        ),
        "disposition_source": (
            "pp_only_dispositions: all 49 unique_candidate items reviewed"
        ),
    }
    pad_mapping = {
        "order_rule": (
            "canonical_order = GV raag TOC order 1..17; unique PP grouped work "
            "canonical_order 18; composition order = source order within work"
        ),
        "work_count": len(gv_pad_entries) + 1,
        "composition_count": sum(
            entry["composition_count"] for entry in gv_pad_entries
        )
        + len(unique_pp_records),
        "work_scope_counts": {
            "canonical_core": len(gv_pad_entries),
            "parishisht_unique": 1,
        },
        "composition_scope_counts": {
            "canonical_core": sum(
                entry["composition_count"] for entry in gv_pad_entries
            ),
            "parishisht_unique": len(unique_pp_records),
        },
        "gv_raags": gv_pad_entries,
        "unique_pp": unique_pp_mapping,
    }

    # --- Reader accounting --------------------------------------------
    pp_linked_to_sggs = schema.TARGET_PP_LINKED_TO_SGGS_SHABAD_COUNT
    pp_only_linked = pp_only_dispositions["counts"]["linked"]
    pp_linked_total = len(linked_pp_records)
    check(
        pp_linked_total == pp_linked_to_sggs + pp_only_linked
        == schema.TARGET_PP_LINKED_TOTAL_COUNT,
        "PP linked partition mismatch",
    )
    check(
        pp_linked_total + len(unique_pp_records)
        == len(pp_records)
        == schema.TARGET_PAD_PARISHISHT_COUNT,
        "PP total partition mismatch",
    )
    sp_linked_total = len(sp_records)
    sp_linked_supplemental = len(salok_supplemental)
    sp_linked_canonical = sp_linked_total - sp_linked_supplemental
    check(
        sp_linked_total == schema.TARGET_SP_LINKED_COUNT
        and sp_linked_canonical == 190
        and sp_linked_supplemental == 2,
        "SP linked partition mismatch",
    )

    linked_records = pp_linked_total + sp_linked_total
    linked_main_lines = (
        linked_pp_stats["main_lines"] + sp_stats["main_lines"]
    )
    linked_notes = linked_pp_stats["notes"] + sp_stats["notes"]
    linked_variants = linked_pp_stats["variants"] + sp_stats["variants"]
    reader_stats = _combine_stats(*(stats_by_genre[genre] for genre in schema.WORK_GENRES))
    check(
        raw_stats["records"] == reader_stats["records"] + linked_records
        and raw_stats["main_lines"]
        == reader_stats["main_lines"] + linked_main_lines
        and raw_stats["notes"] == reader_stats["notes"] + linked_notes
        and raw_stats["variants"] == reader_stats["variants"] + linked_variants,
        "raw/reader accounting does not balance",
    )

    reader_accounting = {
        "raw": {
            "records": raw_stats["records"],
            "main_lines": raw_stats["main_lines"],
            "notes": raw_stats["notes"],
            "variants": raw_stats["variants"],
            "by_collection": raw_by_collection,
        },
        "pp_partition": {
            "total": len(pp_records),
            "matched_to_sggs_shabad": pp_linked_to_sggs,
            "pp_only_linked": pp_only_linked,
            "linked_total": pp_linked_total,
            "unique_published": len(unique_pp_records),
            "excluded": pp_only_dispositions["counts"]["exclude"],
            "duplicate_of": pp_only_dispositions["counts"]["duplicate_of"],
            "linked_main_lines": linked_pp_stats["main_lines"],
            "unique_main_lines": unique_pp_stats["main_lines"],
            "unique_composition_ids": [
                record["composition_id"] for record in unique_pp_records
            ],
        },
        "sp_partition": {
            "total": sp_linked_total,
            "linked_total": sp_linked_total,
            "linked_canonical": sp_linked_canonical,
            "linked_supplemental": sp_linked_supplemental,
            "unique_published": 0,
            "linked_main_lines": sp_stats["main_lines"],
        },
        "reconciled_away": {
            "records": linked_records,
            "main_lines": linked_main_lines,
            "notes": linked_notes,
            "variants": linked_variants,
            "breakdown": {
                "pp_linked": pp_linked_total,
                "sp_linked": sp_linked_total,
            },
        },
        "reader": {
            "compositions": reader_stats["records"],
            "main_lines": reader_stats["main_lines"],
            "notes": reader_stats["notes"],
            "variants": reader_stats["variants"],
        },
        "cross_checks": {
            "raw_records_equal_reader_plus_reconciled_away": raw_stats["records"]
            == reader_stats["records"] + linked_records,
            "raw_lines_equal_reader_plus_reconciled_away": raw_stats["main_lines"]
            == reader_stats["main_lines"] + linked_main_lines,
            "raw_notes_equal_reader_plus_reconciled_away": raw_stats["notes"]
            == reader_stats["notes"] + linked_notes,
            "raw_variants_equal_reader_plus_reconciled_away": raw_stats["variants"]
            == reader_stats["variants"] + linked_variants,
            "pp_partition_sums_to_221": pp_linked_total
            + len(unique_pp_records)
            + pp_only_dispositions["counts"]["duplicate_of"]
            + pp_only_dispositions["counts"]["exclude"]
            == len(pp_records),
            "sp_all_linked": sp_linked_total == len(sp_records),
        },
    }

    # --- Manifest counts ----------------------------------------------
    work_counts_by_genre = {
        "shabad": shabad_mapping["work_count"],
        "salok": salok_mapping["canonical"]["work_count"]
        + salok_mapping["supplemental"]["work_count"],
        "doha": doha_mapping["work_count"],
        "ramaini": ramaini_mapping["work_count"],
        "sakhi": sakhi_mapping["work_count"],
        "pad": pad_mapping["work_count"],
    }
    composition_counts_by_genre = {
        genre: stats_by_genre[genre]["records"] for genre in schema.WORK_GENRES
    }
    main_line_counts_by_genre = {
        genre: stats_by_genre[genre]["main_lines"] for genre in schema.WORK_GENRES
    }
    note_counts_by_genre = {
        genre: stats_by_genre[genre]["notes"] for genre in schema.WORK_GENRES
    }
    variant_counts_by_genre = {
        genre: stats_by_genre[genre]["variants"] for genre in schema.WORK_GENRES
    }

    work_scope_counts = {
        "canonical_core": (
            shabad_mapping["work_count"]
            + salok_mapping["canonical"]["work_count"]
            + ramaini_mapping["work_count"]
            + sakhi_mapping["work_count"]
            + pad_mapping["work_scope_counts"]["canonical_core"]
        ),
        "parishisht_unique": pad_mapping["work_scope_counts"][
            "parishisht_unique"
        ],
        "supplemental_sggs_appendix": salok_mapping["supplemental"][
            "work_count"
        ],
        "supplemental_popular": doha_mapping["work_count"],
    }
    composition_scope_counts = {
        "canonical_core": (
            shabad_stats["records"]
            + salok_canonical_stats["records"]
            + ramaini_stats["records"]
            + sakhi_stats["records"]
            + gv_pad_stats["records"]
        ),
        "parishisht_unique": unique_pp_stats["records"],
        "supplemental_sggs_appendix": salok_supplemental_stats["records"],
        "supplemental_popular": doha_stats["records"],
    }
    main_line_scope_counts = {
        "canonical_core": (
            shabad_stats["main_lines"]
            + salok_canonical_stats["main_lines"]
            + ramaini_stats["main_lines"]
            + sakhi_stats["main_lines"]
            + gv_pad_stats["main_lines"]
        ),
        "parishisht_unique": unique_pp_stats["main_lines"],
        "supplemental_sggs_appendix": salok_supplemental_stats["main_lines"],
        "supplemental_popular": doha_stats["main_lines"],
    }
    manifest = {
        "work_total": sum(work_counts_by_genre.values()),
        "work_counts_by_genre": work_counts_by_genre,
        "work_counts_by_scope": work_scope_counts,
        "composition_total": sum(composition_counts_by_genre.values()),
        "composition_counts_by_genre": composition_counts_by_genre,
        "composition_counts_by_scope": composition_scope_counts,
        "main_line_total": sum(main_line_counts_by_genre.values()),
        "main_line_counts_by_genre": main_line_counts_by_genre,
        "main_line_counts_by_scope": main_line_scope_counts,
        "note_total": sum(note_counts_by_genre.values()),
        "note_counts_by_genre": note_counts_by_genre,
        "variant_total": sum(variant_counts_by_genre.values()),
        "variant_counts_by_genre": variant_counts_by_genre,
    }
    check(
        work_counts_by_genre == schema.TARGET_READER_WORK_COUNTS
        and work_scope_counts == schema.TARGET_READER_WORK_SCOPE_COUNTS
        and composition_counts_by_genre
        == schema.TARGET_READER_COMPOSITION_COUNTS
        and composition_scope_counts
        == schema.TARGET_READER_COMPOSITION_SCOPE_COUNTS
        and main_line_counts_by_genre == schema.TARGET_READER_MAIN_LINE_COUNTS
        and main_line_scope_counts
        == schema.TARGET_READER_MAIN_LINE_SCOPE_COUNTS
        and note_counts_by_genre == schema.TARGET_READER_NOTE_COUNTS
        and variant_counts_by_genre == schema.TARGET_READER_VARIANT_COUNTS,
        "computed manifest disagrees with frozen schema targets",
    )
    check(
        manifest["work_total"] == schema.TARGET_READER_WORK_TOTAL == 563
        and manifest["composition_total"]
        == schema.TARGET_READER_COMPOSITION_TOTAL
        == 1746
        and manifest["main_line_total"]
        == schema.TARGET_READER_MAIN_LINE_TOTAL
        == 7752
        and manifest["note_total"] == schema.TARGET_READER_NOTE_TOTAL == 209
        and manifest["variant_total"]
        == schema.TARGET_READER_VARIANT_TOTAL
        == 141,
        "manifest totals mismatch",
    )

    # --- Legacy UID compatibility -------------------------------------
    legacy_preserved_counts = dict(schema.LEGACY_WORK_COUNTS_BY_GENRE)
    legacy_preserved_counts["ramaini"] -= len(
        schema.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS
    )
    legacy_compatibility = {
        "legacy_work_total": schema.TARGET_LEGACY_WORK_TOTAL,
        "legacy_counts_by_genre": dict(schema.LEGACY_WORK_COUNTS_BY_GENRE),
        "legacy_uids_preserved_in_manifest": sum(
            legacy_preserved_counts.values()
        ),
        "legacy_preserved_counts_by_genre": legacy_preserved_counts,
        "aliases": dict(schema.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS),
        "new_canonical_work_uids": list(
            schema.TARGET_NEW_CANONICAL_WORK_UIDS
        ),
        "manifest_work_total": manifest["work_total"],
        "equation": (
            "561 preserved legacy UIDs + 2 new canonical UIDs "
            "(kabir_shabad_26, kabir_pad_18) = 563 manifest works; legacy "
            "total 562 includes the removed duplicate kabir_ramaini_1 "
            "aliased to kabir_pad_16."
        ),
    }

    # --- Published volumes and README claims ---------------------------
    def volume_entry(
        *,
        order: int,
        genre: str,
        filename: str,
        work_grouping: str,
        works_by_scope: Mapping[str, int],
        compositions_by_scope: Mapping[str, int],
        volume_title: str,
        volume_claim_hi: str,
        volume_claim_en: str,
        readme_claim_hi: str,
        readme_claim_en: str,
    ) -> dict[str, Any]:
        stats = stats_by_genre[genre]
        return {
            "order": order,
            "genre": genre,
            "file": f"content/kabir/{filename}",
            "work_grouping": work_grouping,
            "work_count": sum(works_by_scope.values()),
            "work_counts_by_scope": dict(works_by_scope),
            "composition_count": sum(compositions_by_scope.values()),
            "composition_counts_by_scope": dict(compositions_by_scope),
            "main_line_count": stats["main_lines"],
            "note_count": stats["notes"],
            "variant_count": stats["variants"],
            "volume_title": volume_title,
            "volume_claim_hi": volume_claim_hi,
            "volume_claim_en": volume_claim_en,
            "readme_claim_hi": readme_claim_hi,
            "readme_claim_en": readme_claim_en,
        }

    published_volumes = [
        volume_entry(
            order=1,
            genre="shabad",
            filename="Sant_Kabir_Shabad_Trilingual.md",
            work_grouping="One reader work and one composition per SGGS shabad.",
            works_by_scope={"canonical_core": 150},
            compositions_by_scope={"canonical_core": 150},
            volume_title=(
                "संत कबीर: संपूर्ण 150 शब्द "
                "(Sant Kabir: Complete 150 Shabads)"
            ),
            volume_claim_hi=(
                "श्री गुरु ग्रंथ साहिब जी में दर्ज संपूर्ण 150 रागबद्ध शब्द "
                "(अनुक्रमांक रहित शब्द 26 सहित; 1,689 मुख्य पंक्तियाँ)।"
            ),
            volume_claim_en=(
                "Complete 150 raag-bound SGGS shabads, including recovered "
                "unnumbered shabad 26; 1,689 main lines."
            ),
            readme_claim_hi=(
                "**150 आदि ग्रंथ शब्द** (श्री गुरु ग्रंथ साहिब जी में दर्ज "
                "संपूर्ण 150 रागबद्ध शब्द, शब्द 26 सहित)"
            ),
            readme_claim_en=(
                "**150 SGGS Shabads** (complete 150 raag-bound shabads, "
                "including recovered unnumbered shabad 26)"
            ),
        ),
        volume_entry(
            order=2,
            genre="salok",
            filename="Sant_Kabir_Salok_Trilingual.md",
            work_grouping=(
                "One reader work and one composition per salok: 243 canonical "
                "works in sequence followed by 2 supplemental appendix works."
            ),
            works_by_scope={
                "canonical_core": 243,
                "supplemental_sggs_appendix": 2,
            },
            compositions_by_scope={
                "canonical_core": 243,
                "supplemental_sggs_appendix": 2,
            },
            volume_title=(
                "संत कबीर: 243 मूल सलोक एवं 2 परिशिष्ट सलोक "
                "(Sant Kabir: 243 Canonical Saloks and 2 Supplemental Saloks)"
            ),
            volume_claim_hi=(
                "श्री गुरु ग्रंथ साहिब जी के 243 मूल सलोक (239 कबीर-रचित तथा "
                "212/213 नामा, 220 गुरु अमर दास एवं 242 रविदास श्रेय-सहित) "
                "एवं पृथक् परिशिष्ट खंड में 2 अतिरिक्त सलोक "
                "(कुल 490 मुख्य पंक्तियाँ)।"
            ),
            volume_claim_en=(
                "243 canonical SGGS saloks (239 Kabir-authored plus 4 "
                "attributed: Nama 212/213, Guru Amar Das 220, Ravidas 242) "
                "plus 2 supplemental appendix saloks; 490 main lines total."
            ),
            readme_claim_hi=(
                "**243 मूल आदि ग्रंथ सलोक** (239 कबीर-रचित तथा "
                "नामा/गुरु अमर दास/रविदास श्रेय-सहित) एवं पृथक् परिशिष्ट में "
                "**2 अतिरिक्त सलोक**"
            ),
            readme_claim_en=(
                "**243 canonical SGGS saloks** (239 Kabir-authored plus 4 "
                "attributed to Nama, Guru Amar Das, and Ravidas) and "
                "**2 supplemental appendix saloks**"
            ),
        ),
        volume_entry(
            order=3,
            genre="doha",
            filename="Sant_Kabir_Dohe_Trilingual.md",
            work_grouping="One reader work and one composition per popular doha.",
            works_by_scope={"supplemental_popular": 84},
            compositions_by_scope={"supplemental_popular": 84},
            volume_title=(
                "संत कबीर: 84 प्रचलित दोहे — पूरक संग्रह "
                "(Sant Kabir: 84 Popular Dohas — Supplemental Selection)"
            ),
            volume_claim_hi=(
                "84 प्रचलित दोहे (168 पंक्तियाँ) — पूरक/लोकप्रिय चयन, "
                "canonical कोर गणना से बाहर; यह सम्पूर्ण या अंतिम संग्रह का "
                "दावा नहीं है।"
            ),
            volume_claim_en=(
                "84 popular dohas (168 lines) presented as a curated "
                "supplemental selection outside canonical core counts; not "
                "complete or exhaustive."
            ),
            readme_claim_hi=(
                "**84 प्रचलित दोहे** (पूरक/लोकप्रिय चयन; canonical कोर गणना से बाहर)"
            ),
            readme_claim_en=(
                "**84 popular dohas** (curated supplemental selection outside "
                "canonical core counts; not complete/exhaustive)"
            ),
        ),
        volume_entry(
            order=4,
            genre="ramaini",
            filename="Sant_Kabir_Ramaini_Trilingual.md",
            work_grouping="One reader work and one composition per canonical Ramaini.",
            works_by_scope={"canonical_core": 7},
            compositions_by_scope={"canonical_core": 7},
            volume_title=(
                "संत कबीर: संपूर्ण 7 रमैणी "
                "(Sant Kabir: Complete 7 Ramainis)"
            ),
            volume_claim_hi=(
                "7 canonical रमैणी (ग्रंथ बावनी, सतपदी, बड़ी अष्टपदी, दुपदी, "
                "अष्टपदी, बारहपदी, चौपदी; 541 मुख्य पंक्तियाँ); राग सूहौ "
                "रमैणी खंड से हटाकर पद राग सूहौ (kabir_pad_16) में एक बार "
                "प्रकाशित है।"
            ),
            volume_claim_en=(
                "Complete 7 canonical Ramainis (Granth Bavani, Satpadi, Badi "
                "Ashtapadi, Dupadi, Ashtapadi, Barahpadi, Chaupadi; 541 main "
                "lines); the repeated Suho Ramaini is published once as "
                "Pad-Suho (kabir_pad_16)."
            ),
            readme_claim_hi=(
                "**7 दार्शनिक रमैणी** (ग्रंथ बावनी, सतपदी, बड़ी अष्टपदी, "
                "दुपदी, अष्टपदी, बारहपदी, चौपदी; राग सूहौ पद खंड में)"
            ),
            readme_claim_en=(
                "**7 canonical Ramainis** (Granth Bavani, Satpadi, Badi "
                "Ashtapadi, Dupadi, Ashtapadi, Barahpadi, Chaupadi; Suho pad "
                "published once under Pad Suho `kabir_pad_16`)"
            ),
        ),
        volume_entry(
            order=5,
            genre="sakhi",
            filename="Sant_Kabir_Granthavali_Sakhi_Trilingual.md",
            work_grouping=(
                "59 grouped reader works by ang (existing legacy kabir_sakhi_<N> "
                "UIDs preserved); 807 main sakhi compositions inside the angs."
            ),
            works_by_scope={"canonical_core": 59},
            compositions_by_scope={"canonical_core": 807},
            volume_title=(
                "कबीर ग्रंथावली: संपूर्ण 59 साखी अंग — 807 मुख्य साखियाँ "
                "(Kabir Granthavali: Complete 59 Sakhi Angs — 807 Main Sakhis)"
            ),
            volume_claim_hi=(
                "कबीर ग्रंथावली के 59 साखी अंग canonical TOC क्रम में — 807 "
                "शुद्ध मुख्य साखियाँ (1,618 मुख्य पंक्तियाँ; 806 द्विपदी "
                "साखियाँ तथा बेसास #1 छह-पंक्ति साखी); 177 टिप्पणियाँ एवं "
                "137 पाठांतर पृथक् संरक्षित हैं।"
            ),
            volume_claim_en=(
                "59 Sakhi Angs in canonical TOC order containing 807 clean "
                "main sakhis (1,618 main lines: 806 two-line sakhis plus the "
                "six-line Besaas #1 sakhi); 177 notes and 137 variants kept "
                "separately."
            ),
            readme_claim_hi=(
                "**59 साखी अंग — 807 मुख्य साखियाँ** (canonical TOC क्रम; "
                "टिप्पणी एवं पाठांतर पृथक्)"
            ),
            readme_claim_en=(
                "**59 Sakhi Angs — 807 main sakhis** (canonical TOC order; "
                "177 notes and 137 variants kept separately)"
            ),
        ),
        volume_entry(
            order=6,
            genre="pad",
            filename="Sant_Kabir_Granthavali_Pad_Trilingual.md",
            work_grouping=(
                "17 grouped reader works by GV raag (legacy kabir_pad_1..17 "
                "UIDs preserved, canonical_order follows TOC) plus 1 grouped "
                "Pad-Parishisht appendix work kabir_pad_18 for 49 unique PP pads."
            ),
            works_by_scope={
                "canonical_core": 17,
                "parishisht_unique": 1,
            },
            compositions_by_scope={
                "canonical_core": 404,
                "parishisht_unique": 49,
            },
            volume_title=(
                "कबीर ग्रंथावली: 17 पद राग (404 पद) एवं पद परिशिष्ट "
                "(49 अप्रतिरूप पद) (Kabir Granthavali: 17 Pad Raags (404 Pads) "
                "and Pad-Parishisht Appendix (49 Unique Pads))"
            ),
            volume_claim_hi=(
                "कबीर ग्रंथावली के 17 पद राग canonical TOC क्रम में — 404 "
                "मुख्य पद (2,907 मुख्य पंक्तियाँ; 4 Kha-prati अतिरिक्त-पद "
                "पाठांतर एवं 29 टिप्पणियाँ पृथक्; सम्पूर्ण 23-पंक्ति राग सूहौ "
                "सहित) तथा पद परिशिष्ट का 1 समूहित कार्य kabir_pad_18 — 49 "
                "अप्रतिरूप पद (339 पंक्तियाँ; PP 133 की 1 टिप्पणी सुरक्षित); "
                "कुल 18 पद कार्य, 453 पद रचनाएँ, 3,246 मुख्य पंक्तियाँ।"
            ),
            volume_claim_en=(
                "17 GV Pad Raags in canonical TOC order (404 main pads, "
                "2,907 main lines; 4 Kha-prati extra-pad variants and 29 "
                "notes separated; including the full 23-line Suho) plus one "
                "grouped Pad-Parishisht appendix work kabir_pad_18 with 49 "
                "unique pads (339 lines; 1 note on PP 133 retained): 18 pad "
                "works, 453 pads, 3,246 main lines."
            ),
            readme_claim_hi=(
                "**17 पद राग — 404 मुख्य पद** (ग्रंथावली; Kha-prati पाठांतर "
                "पृथक्) एवं **पद परिशिष्ट — 49 अप्रतिरूप पद** (कुल 18 पद कार्य, "
                "453 पद)"
            ),
            readme_claim_en=(
                "**17 GV Pad Raags — 404 main pads** and **Pad-Parishisht "
                "appendix — 49 unique pads** (18 pad works, 453 pads total)"
            ),
        ),
    ]

    readme_claims = {
        "kabir_work_total": manifest["work_total"],
        "kabir_composition_total": manifest["composition_total"],
        "kabir_heading_en": "Sant Kabir Das — 563 Masterpieces",
        "kabir_heading_hi": (
            "भाग 5: संत कबीर दास (Sant Kabir Das — 563 Masterpieces)"
        ),
        "kabir_summary_hi": (
            "संत कबीर दास — 563 प्रकाशित कार्य (कुल 1,746 रचनाएँ): 150 शब्द, "
            "243 मूल सलोक + 2 परिशिष्ट सलोक, 7 रमैणी, 59 साखी अंगों में "
            "807 मुख्य साखियाँ, 17 रागों में 404 पद + पद परिशिष्ट का 1 कार्य "
            "(49 अप्रतिरूप पद), तथा पूरक रूप में 84 प्रचलित दोहे।"
        ),
        "kabir_summary_en": (
            "Sant Kabir Das — 563 published works (1,746 compositions): "
            "150 shabads; 243 canonical saloks + 2 supplemental appendix "
            "saloks; 7 Ramainis; 807 main sakhis across 59 ang works; "
            "404 GV pads across 17 raag works + 1 Pad-Parishisht work "
            "with 49 unique pads; and 84 popular dohas as a curated "
            "supplemental selection outside canonical core counts."
        ),
        "archive_total_claim": 1674,
        "archive_total_derivation": (
            "1673 legacy README archive total - 562 legacy Kabir + 563 "
            "canonical Kabir = 1674"
        ),
        "hub_total_compositions_claim": 1692,
        "hub_total_derivation": (
            "1691 legacy hub total_compositions - 562 legacy Kabir + 563 "
            "canonical Kabir = 1692"
        ),
        "volume_count": len(published_volumes),
        "legacy_claims_replaced": [
            {
                "legacy": "562 Masterpieces (Kabir)",
                "canonical": (
                    "563 manifest works = 476 canonical_core + 1 "
                    "parishisht_unique + 2 supplemental_sggs_appendix + 84 "
                    "supplemental_popular"
                ),
            },
            {
                "legacy": "149 आदि ग्रंथ शब्द",
                "canonical": "150 आदि ग्रंथ शब्द (added kabir_shabad_26)",
            },
            {
                "legacy": "245 आदि ग्रंथ सलोक as one canonical count",
                "canonical": (
                    "243 canonical_core saloks + 2 supplemental_sggs_appendix "
                    "saloks"
                ),
            },
            {
                "legacy": "8 दार्शनिक रमैणी",
                "canonical": (
                    "7 canonical Ramainis; removed duplicate Suho aliases to "
                    "kabir_pad_16"
                ),
            },
            {
                "legacy": "935 साखियाँ",
                "canonical": (
                    "807 main sakhis across 59 angs; notes/variants separated"
                ),
            },
            {
                "legacy": "407 पद",
                "canonical": (
                    "404 GV pads across 17 raags + 49 unique PP pads in "
                    "kabir_pad_18"
                ),
            },
        ],
        "sync_targets": [
            "README.md",
            "data/hub_manifest.js",
            "assets/js/app.js",
            "index.html",
        ],
    }

    census = {
        "scope_policy": {
            "canonical_core": (
                "Published canonical core works/compositions: 150 shabads, "
                "243 canonical saloks, 7 Ramainis, 807 sakhis in 59 ang works, "
                "and 404 GV pads in 17 raag works."
            ),
            "parishisht_unique": (
                "49 reviewed unique Pad-Parishisht pads published once in new "
                "grouped reader work kabir_pad_18 (Pad volume appendix)."
            ),
            "supplemental_sggs_appendix": (
                "2 appended SGGS-salok extras (works kabir_salok_244/245) kept "
                "after canonical salok 243 in a labeled appendix; outside "
                "canonical_core."
            ),
            "supplemental_popular": (
                "84 curated popular dohas (works kabir_doha_1..84) outside "
                "canonical_core; curated, not complete/exhaustive."
            ),
        },
        "scope_labels": {
            "parishisht_unique": {
                "title_hi": schema.READER_UNIQUE_PP_WORK_TITLE_HI,
                "title_en": schema.READER_UNIQUE_PP_WORK_TITLE_EN,
            },
            "supplemental_sggs_appendix": {
                "title_hi": "परिशिष्ट सलोक (श्री गुरु ग्रंथ साहिब परिशिष्ट)",
                "title_en": "Supplemental SGGS Appendix Saloks",
            },
            "supplemental_popular": {
                "title_hi": "पूरक/प्रचलित दोहे",
                "title_en": "Supplemental Popular Dohas",
            },
        },
        "reader_accounting": reader_accounting,
        "manifest": manifest,
        "legacy_uid_compatibility": legacy_compatibility,
        "reader_work_mapping": {
            "id_policy": (
                "Preserve every existing legacy work UID and numeric id; add "
                "kabir_shabad_26 (id 26) and kabir_pad_18 (id 18); alias the "
                "removed duplicate kabir_ramaini_1 to kabir_pad_16."
            ),
            "order_policy": (
                "canonical_order follows canonical source TOC/source order per "
                "genre; legacy UIDs and numeric work ids are not renumbered. "
                "Sakhi and GV pad works therefore keep legacy UIDs while their "
                "canonical_order reflects the canonical ang/raag TOC."
            ),
            "shabad": shabad_mapping,
            "salok": salok_mapping,
            "doha": doha_mapping,
            "ramaini": ramaini_mapping,
            "sakhi": sakhi_mapping,
            "pad": pad_mapping,
        },
        "published_volumes": published_volumes,
        "readme_claims": readme_claims,
    }
    return census


# ---------------------------------------------------------------------------
# Document assembly and invariant validation
# ---------------------------------------------------------------------------


def build_reconciliation(raw_dir: Path = RAW_DIR) -> dict[str, Any]:
    schema.validate_target_constants()
    documents = load_raw_collections(raw_dir)
    validate_raw_counts(documents)
    snapshot = build_source_snapshot(raw_dir, documents)

    shabads = documents["sggs_shabad"]["records"]
    saloks = documents["sggs_salok"]["records"]
    gv_pads = documents["gv_pad"]["records"]
    gv_sakhis = documents["gv_sakhi"]["records"]
    pp_records = documents["pad_parishisht"]["records"]
    sp_records = documents["sakhi_parishisht"]["records"]

    shabad_targets = prepare_record_targets(shabads)
    salok_targets = prepare_record_targets(saloks)
    gv_pad_targets = prepare_record_targets(gv_pads, include_variants=True)
    gv_sakhi_targets = prepare_record_targets(gv_sakhis, include_variants=True)

    pp_sggs = build_pp_sggs_shabads_crosswalk(
        pp_records, shabads, shabad_targets
    )
    sp_saloks = build_sp_sggs_saloks_crosswalk(sp_records, salok_targets)
    shabad_gv, shabad_gv_by_shabad = build_sggs_shabads_gv_pads_crosswalk(
        shabads, gv_pad_targets
    )
    pp_gv, pp_gv_direct_best = build_pp_gv_pads_crosswalk(
        pp_records, pp_sggs["links"], shabad_gv_by_shabad, gv_pad_targets
    )
    pp_only_dispositions = build_pp_only_dispositions(
        pp_records, pp_sggs, pp_gv_direct_best
    )
    salok_gv, salok_coverage = build_sggs_saloks_gv_sakhis_crosswalk(
        saloks, sp_saloks["links"], gv_sakhi_targets
    )
    metadata_variants = build_metadata_variants(
        documents, pp_sggs, sp_saloks, shabad_gv, salok_gv
    )
    census = build_census(documents, pp_only_dispositions)

    pp_matched_shabad_ids = {
        link["sggs_shabad_id"] for link in pp_sggs["links"]
    }
    shabad_gv_link_by_id = {
        link["sggs_shabad_id"]: link for link in shabad_gv["links"]
    }
    unmatched_shabad_136 = next(
        entry
        for entry in shabad_gv["unmatched"]
        if entry["sggs_shabad_id"] == "sggs_shabad_136"
    )
    shabad_136_pp_match = "sggs_shabad_136" in pp_matched_shabad_ids

    invariants = {
        "pp_total": len(pp_records),
        "pp_matched_to_sggs_shabads": pp_sggs["matched_count"],
        "pp_only_count": pp_sggs["unmatched_pp_count"],
        "sggs_shabad_total": len(shabads),
        "sggs_shabads_without_pp_match": pp_sggs["unmatched_shabad_count"],
        "sggs_shabads_without_pp_match_ids": [
            item["sggs_shabad_id"] for item in pp_sggs["unmatched_sggs_shabads"]
        ],
        "sggs_salok_records_total": len(saloks),
        "sggs_salok_canonical_total": sum(
            1 for record in saloks if record.get("canonical")
        ),
        "sggs_salok_supplemental_total": sum(
            1 for record in saloks if not record.get("canonical")
        ),
        "sp_total": len(sp_records),
        "sp_matched_to_sggs_saloks": sp_saloks["matched_count"],
        "sp_matched_canonical": sp_saloks["matched_canonical_count"],
        "sp_matched_supplemental": sp_saloks["matched_supplemental_count"],
        "canonical_saloks_covered_by_sp": salok_coverage[
            "covered_by_sakhi_parishisht"
        ],
        "canonical_kabir_saloks_covered_by_gv_variant": salok_coverage[
            "covered_by_gv_sakhi_variant"
        ],
        "canonical_other_author_saloks": salok_coverage["other_author"],
        "canonical_salok_coverage_total": salok_coverage["covered_total"],
        "canonical_salok_coverage_complete": salok_coverage[
            "all_canonical_accounted"
        ],
        "pp_gv_direct_matches": pp_gv["direct"]["matched_count"],
        "pp_gv_bridge_matches": pp_gv["bridge"]["matched_count"],
        "pp_only_disposition_total": pp_only_dispositions["total"],
        "pp_only_linked": pp_only_dispositions["counts"]["linked"],
        "pp_only_unique_candidates": pp_only_dispositions["counts"][
            "unique_candidate"
        ],
        "pp_only_duplicates": pp_only_dispositions["counts"]["duplicate_of"],
        "pp_only_excluded": pp_only_dispositions["counts"]["exclude"],
        "pp_only_manual_links": sum(
            1
            for item in pp_only_dispositions["items"]
            if item["category"] == "linked"
            and not (
                item["direct_pp_gv_candidate"]["meets_threshold"]
                and item["direct_pp_gv_candidate"]["gv_pad_id"]
                == item["linked_canonical_id"]
                and item["direct_pp_gv_candidate"]["gv_variant_index"] is None
            )
        ),
        "pp_only_direct_links": sum(
            1
            for item in pp_only_dispositions["items"]
            if item["category"] == "linked"
            and item["direct_pp_gv_candidate"]["meets_threshold"]
            and item["direct_pp_gv_candidate"]["gv_pad_id"]
            == item["linked_canonical_id"]
            and item["direct_pp_gv_candidate"]["gv_variant_index"] is None
        ),
        "sggs_shabads_matched_to_gv_pads": shabad_gv["matched_count"],
        "sggs_shabad_136_pp_match": shabad_136_pp_match,
        "sggs_shabad_136_gv_match": "sggs_shabad_136"
        in shabad_gv_link_by_id,
        "sggs_shabad_136_best_gv_score": unmatched_shabad_136["best_score"],
        "sggs_shabad_136_best_gv_candidate": unmatched_shabad_136[
            "best_candidate_id"
        ],
        "manifest_work_total": census["manifest"]["work_total"],
        "manifest_composition_total": census["manifest"]["composition_total"],
        "manifest_main_line_total": census["manifest"]["main_line_total"],
        "manifest_note_total": census["manifest"]["note_total"],
        "manifest_variant_total": census["manifest"]["variant_total"],
        "unique_pp_published": census["reader_accounting"]["pp_partition"][
            "unique_published"
        ],
    }

    document: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "source_snapshot": snapshot,
        "method": {
            "normalization": (
                "Unicode NFC; Devanagari consonant skeleton "
                f"matching [{CONSONANT_CHAR_CLASS}], dropping matras, punctuation, "
                "digits, whitespace, and line boundaries"
            ),
            "prefilter": (
                f"character {NGRAM_SIZE}-gram Dice similarity on the consonant "
                "skeleton, deterministic top-N candidates per query"
            ),
            "score": (
                "difflib.SequenceMatcher(None, left, right, autojunk=False).ratio() "
                "on consonant skeletons, rounded to "
                f"{SCORE_DECIMALS} decimals"
            ),
            "thresholds": dict(THRESHOLDS),
            "prefilter_limits": dict(PREFILTER_LIMITS),
            "score_decimals": SCORE_DECIMALS,
        },
        "crosswalks": {
            "pp_pads_to_sggs_shabads": pp_sggs,
            "sp_entries_to_sggs_saloks": sp_saloks,
            "sggs_shabads_to_gv_pads": shabad_gv,
            "pp_pads_to_gv_pads": pp_gv,
            "sggs_saloks_to_gv_sakhis": salok_gv,
        },
        "pp_only_dispositions": pp_only_dispositions,
        "salok_coverage": salok_coverage,
        "metadata_variants": metadata_variants,
        "census": census,
        "invariants": invariants,
    }
    validate_reconciliation(document)
    return document


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ReconciliationError(message)


def validate_census(
    census: Mapping[str, Any],
    pp_only_dispositions: Mapping[str, Any] | None = None,
) -> None:
    """Validate the frozen Phase 2.3 census and reader-work mapping."""

    def check(condition: bool, message: str) -> None:
        _require(condition, f"census: {message}")

    check(isinstance(census, dict), "census must be an object")
    expected_top_keys = {
        "scope_policy",
        "scope_labels",
        "reader_accounting",
        "manifest",
        "legacy_uid_compatibility",
        "reader_work_mapping",
        "published_volumes",
        "readme_claims",
    }
    check(set(census) == expected_top_keys, "top-level keys mismatch")

    # --- Scope policy and labels --------------------------------------
    scope_policy = census["scope_policy"]
    scope_labels = census["scope_labels"]
    check(
        scope_policy
        == {
            "canonical_core": (
                "Published canonical core works/compositions: 150 shabads, "
                "243 canonical saloks, 7 Ramainis, 807 sakhis in 59 ang works, "
                "and 404 GV pads in 17 raag works."
            ),
            "parishisht_unique": (
                "49 reviewed unique Pad-Parishisht pads published once in new "
                "grouped reader work kabir_pad_18 (Pad volume appendix)."
            ),
            "supplemental_sggs_appendix": (
                "2 appended SGGS-salok extras (works kabir_salok_244/245) kept "
                "after canonical salok 243 in a labeled appendix; outside "
                "canonical_core."
            ),
            "supplemental_popular": (
                "84 curated popular dohas (works kabir_doha_1..84) outside "
                "canonical_core; curated, not complete/exhaustive."
            ),
        },
        "scope_policy mismatch",
    )
    check(
        scope_labels
        == {
            "parishisht_unique": {
                "title_hi": schema.READER_UNIQUE_PP_WORK_TITLE_HI,
                "title_en": schema.READER_UNIQUE_PP_WORK_TITLE_EN,
            },
            "supplemental_sggs_appendix": {
                "title_hi": "परिशिष्ट सलोक (श्री गुरु ग्रंथ साहिब परिशिष्ट)",
                "title_en": "Supplemental SGGS Appendix Saloks",
            },
            "supplemental_popular": {
                "title_hi": "पूरक/प्रचलित दोहे",
                "title_en": "Supplemental Popular Dohas",
            },
        },
        "scope_labels mismatch",
    )

    # --- Raw/reader accounting ----------------------------------------
    accounting = census["reader_accounting"]
    check(
        isinstance(accounting, dict)
        and set(accounting)
        == {
            "raw",
            "pp_partition",
            "sp_partition",
            "reconciled_away",
            "reader",
            "cross_checks",
        },
        "reader_accounting keys mismatch",
    )
    expected_raw_by_collection = {
        "sggs_shabad": {
            "records": 150,
            "main_lines": 1689,
            "notes": 1,
            "variants": 0,
        },
        "sggs_salok": {
            "records": 245,
            "main_lines": 490,
            "notes": 1,
            "variants": 0,
        },
        "gv_pad": {
            "records": 404,
            "main_lines": 2907,
            "notes": 29,
            "variants": 4,
        },
        "gv_sakhi": {
            "records": 807,
            "main_lines": 1618,
            "notes": 177,
            "variants": 137,
        },
        "gv_ramaini": {
            "records": 7,
            "main_lines": 541,
            "notes": 0,
            "variants": 0,
        },
        "pad_parishisht": {
            "records": 221,
            "main_lines": 1739,
            "notes": 1,
            "variants": 0,
        },
        "sakhi_parishisht": {
            "records": 192,
            "main_lines": 384,
            "notes": 0,
            "variants": 0,
        },
        "popular_doha": {
            "records": 84,
            "main_lines": 168,
            "notes": 0,
            "variants": 0,
        },
    }
    check(
        accounting["raw"]
        == {
            "records": 2110,
            "main_lines": 9536,
            "notes": 209,
            "variants": 141,
            "by_collection": expected_raw_by_collection,
        },
        "raw accounting mismatch",
    )
    expected_unique_ids = [
        f"pad_parishisht_{number}"
        for number in schema.READER_UNIQUE_PP_PAD_NUMBERS
    ]
    check(
        accounting["pp_partition"]
        == {
            "total": 221,
            "matched_to_sggs_shabad": schema.TARGET_PP_LINKED_TO_SGGS_SHABAD_COUNT,
            "pp_only_linked": schema.TARGET_PP_ONLY_LINKED_COUNT,
            "linked_total": schema.TARGET_PP_LINKED_TOTAL_COUNT,
            "unique_published": schema.TARGET_PP_UNIQUE_COUNT,
            "excluded": 0,
            "duplicate_of": 0,
            "linked_main_lines": 1400,
            "unique_main_lines": schema.TARGET_PP_UNIQUE_LINE_COUNT,
            "unique_composition_ids": expected_unique_ids,
        },
        "PP partition mismatch",
    )
    check(
        accounting["sp_partition"]
        == {
            "total": schema.TARGET_SAKHI_PARISHISHT_COUNT,
            "linked_total": schema.TARGET_SP_LINKED_COUNT,
            "linked_canonical": 190,
            "linked_supplemental": schema.TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT,
            "unique_published": 0,
            "linked_main_lines": schema.TARGET_SAKHI_PARISHISHT_LINE_COUNT,
        },
        "SP partition mismatch",
    )
    check(
        accounting["reconciled_away"]
        == {
            "records": 364,
            "main_lines": 1784,
            "notes": 0,
            "variants": 0,
            "breakdown": {
                "pp_linked": schema.TARGET_PP_LINKED_TOTAL_COUNT,
                "sp_linked": schema.TARGET_SP_LINKED_COUNT,
            },
        },
        "reconciled-away accounting mismatch",
    )
    check(
        accounting["reader"]
        == {
            "compositions": schema.TARGET_READER_COMPOSITION_TOTAL,
            "main_lines": schema.TARGET_READER_MAIN_LINE_TOTAL,
            "notes": schema.TARGET_READER_NOTE_TOTAL,
            "variants": schema.TARGET_READER_VARIANT_TOTAL,
        },
        "reader accounting totals mismatch",
    )
    expected_cross_checks = {
        "raw_records_equal_reader_plus_reconciled_away",
        "raw_lines_equal_reader_plus_reconciled_away",
        "raw_notes_equal_reader_plus_reconciled_away",
        "raw_variants_equal_reader_plus_reconciled_away",
        "pp_partition_sums_to_221",
        "sp_all_linked",
    }
    cross_checks = accounting["cross_checks"]
    check(
        isinstance(cross_checks, dict)
        and set(cross_checks) == expected_cross_checks
        and all(value is True for value in cross_checks.values()),
        "accounting cross-checks must all be true",
    )
    check(
        accounting["raw"]["records"]
        == accounting["reader"]["compositions"]
        + accounting["reconciled_away"]["records"]
        and accounting["raw"]["main_lines"]
        == accounting["reader"]["main_lines"]
        + accounting["reconciled_away"]["main_lines"]
        and accounting["raw"]["notes"]
        == accounting["reader"]["notes"]
        + accounting["reconciled_away"]["notes"]
        and accounting["raw"]["variants"]
        == accounting["reader"]["variants"]
        + accounting["reconciled_away"]["variants"],
        "raw accounting does not equal reader plus reconciled-away",
    )
    if pp_only_dispositions is not None:
        check(
            sorted(
                item["pp_number"]
                for item in pp_only_dispositions["items"]
                if item["category"] == "unique_candidate"
            )
            == list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
            "unique PP census set disagrees with dispositions",
        )

    # --- Manifest ------------------------------------------------------
    expected_manifest = {
        "work_total": schema.TARGET_READER_WORK_TOTAL,
        "work_counts_by_genre": dict(schema.TARGET_READER_WORK_COUNTS),
        "work_counts_by_scope": dict(schema.TARGET_READER_WORK_SCOPE_COUNTS),
        "composition_total": schema.TARGET_READER_COMPOSITION_TOTAL,
        "composition_counts_by_genre": dict(
            schema.TARGET_READER_COMPOSITION_COUNTS
        ),
        "composition_counts_by_scope": dict(
            schema.TARGET_READER_COMPOSITION_SCOPE_COUNTS
        ),
        "main_line_total": schema.TARGET_READER_MAIN_LINE_TOTAL,
        "main_line_counts_by_genre": dict(
            schema.TARGET_READER_MAIN_LINE_COUNTS
        ),
        "main_line_counts_by_scope": dict(
            schema.TARGET_READER_MAIN_LINE_SCOPE_COUNTS
        ),
        "note_total": schema.TARGET_READER_NOTE_TOTAL,
        "note_counts_by_genre": dict(schema.TARGET_READER_NOTE_COUNTS),
        "variant_total": schema.TARGET_READER_VARIANT_TOTAL,
        "variant_counts_by_genre": dict(schema.TARGET_READER_VARIANT_COUNTS),
    }
    check(census["manifest"] == expected_manifest, "manifest mismatch")
    check(
        accounting["reader"]["compositions"]
        == expected_manifest["composition_total"]
        and accounting["reader"]["main_lines"]
        == expected_manifest["main_line_total"]
        and accounting["reader"]["notes"] == expected_manifest["note_total"]
        and accounting["reader"]["variants"]
        == expected_manifest["variant_total"],
        "reader accounting disagrees with manifest totals",
    )

    # --- Legacy UID compatibility --------------------------------------
    legacy = census["legacy_uid_compatibility"]
    expected_preserved_counts = dict(schema.LEGACY_WORK_COUNTS_BY_GENRE)
    expected_preserved_counts["ramaini"] -= len(
        schema.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS
    )
    check(
        isinstance(legacy, dict)
        and set(legacy)
        == {
            "legacy_work_total",
            "legacy_counts_by_genre",
            "legacy_uids_preserved_in_manifest",
            "legacy_preserved_counts_by_genre",
            "aliases",
            "new_canonical_work_uids",
            "manifest_work_total",
            "equation",
        },
        "legacy_uid_compatibility keys mismatch",
    )
    check(
        legacy["legacy_work_total"]
        == schema.TARGET_LEGACY_WORK_TOTAL
        == 562
        and legacy["legacy_counts_by_genre"]
        == schema.LEGACY_WORK_COUNTS_BY_GENRE,
        "legacy counts mismatch",
    )
    check(
        legacy["legacy_uids_preserved_in_manifest"]
        == sum(expected_preserved_counts.values())
        == 561
        and legacy["legacy_preserved_counts_by_genre"]
        == expected_preserved_counts,
        "preserved legacy UID counts mismatch",
    )
    check(
        legacy["aliases"] == dict(schema.LEGACY_REMOVED_SUHO_RAMAINI_ALIAS)
        and legacy["new_canonical_work_uids"]
        == list(schema.TARGET_NEW_CANONICAL_WORK_UIDS),
        "legacy aliases or new UID list mismatch",
    )
    check(
        legacy["manifest_work_total"] == expected_manifest["work_total"] == 563
        and legacy["legacy_uids_preserved_in_manifest"]
        + len(schema.TARGET_NEW_CANONICAL_WORK_UIDS)
        == expected_manifest["work_total"]
        and legacy["legacy_uids_preserved_in_manifest"]
        + len(legacy["aliases"])
        == legacy["legacy_work_total"],
        "legacy compatibility arithmetic mismatch",
    )
    check(
        legacy["equation"]
        == (
            "561 preserved legacy UIDs + 2 new canonical UIDs "
            "(kabir_shabad_26, kabir_pad_18) = 563 manifest works; legacy "
            "total 562 includes the removed duplicate kabir_ramaini_1 "
            "aliased to kabir_pad_16."
        ),
        "legacy compatibility equation mismatch",
    )

    # --- Reader-work mapping -------------------------------------------
    mapping = census["reader_work_mapping"]
    check(
        isinstance(mapping, dict)
        and set(mapping)
        == {
            "id_policy",
            "order_policy",
            "shabad",
            "salok",
            "doha",
            "ramaini",
            "sakhi",
            "pad",
        },
        "reader_work_mapping keys mismatch",
    )
    for policy_key in ("id_policy", "order_policy"):
        check(
            isinstance(mapping[policy_key], str) and mapping[policy_key].strip(),
            f"{policy_key} must be a non-empty string",
        )

    def check_mapping_fields(
        entry: Any,
        expected: Mapping[str, Any],
        where: str,
    ) -> None:
        check(isinstance(entry, dict), f"{where} must be an object")
        for key, value in expected.items():
            check(entry.get(key) == value, f"{where}.{key} mismatch")
        check(
            all(
                isinstance(entry.get(key), str) and entry[key].strip()
                for key in ("work_uid_pattern", "work_id_rule", "canonical_order_rule")
                if key in entry
            ),
            f"{where} textual rules must be non-empty",
        )

    shabad = mapping["shabad"]
    check_mapping_fields(
        shabad,
        {
            "work_uid_pattern": "kabir_shabad_{shabad_number}",
            "composition_id_pattern": "sggs_shabad_{shabad_number}",
            "scope": "canonical_core",
            "work_count": 150,
            "composition_count": 150,
            "main_line_count": 1689,
            "note_count": 1,
            "variant_count": 0,
            "added_legacy_work_uid": "kabir_shabad_26",
        },
        "shabad mapping",
    )
    check(
        isinstance(shabad.get("note"), str) and bool(shabad["note"].strip()),
        "shabad mapping note must be non-empty",
    )

    salok = mapping["salok"]
    check(
        isinstance(salok, dict)
        and set(salok) == {"canonical", "supplemental"},
        "salok mapping keys mismatch",
    )
    check_mapping_fields(
        salok["canonical"],
        {
            "work_uid_pattern": "kabir_salok_{salok_number}",
            "composition_id_pattern": "sggs_salok_{salok_number}",
            "scope": "canonical_core",
            "work_count": 243,
            "composition_count": 243,
            "main_line_count": 486,
            "note_count": 0,
            "variant_count": 0,
        },
        "salok canonical mapping",
    )
    expected_supplemental_items = [
        {
            "supplement_number": 1,
            "composition_id": "sggs_salok_supplement_1",
            "salok_number": None,
            "work_uid": "kabir_salok_244",
            "work_id": 244,
            "canonical_order": 244,
            "scope": "supplemental_sggs_appendix",
            "main_line_count": 2,
            "note_count": 0,
        },
        {
            "supplement_number": 2,
            "composition_id": "sggs_salok_supplement_2",
            "salok_number": None,
            "work_uid": "kabir_salok_245",
            "work_id": 245,
            "canonical_order": 245,
            "scope": "supplemental_sggs_appendix",
            "main_line_count": 2,
            "note_count": 1,
        },
    ]
    supplemental = salok["supplemental"]
    check(
        isinstance(supplemental, dict)
        and set(supplemental)
        == {
            "scope",
            "label_hi",
            "label_en",
            "placement",
            "work_count",
            "composition_count",
            "main_line_count",
            "note_count",
            "variant_count",
            "items",
        },
        "salok supplemental mapping keys mismatch",
    )
    check(
        supplemental["scope"] == "supplemental_sggs_appendix"
        and supplemental["label_hi"]
        == "परिशिष्ट सलोक (श्री गुरु ग्रंथ साहिब परिशिष्ट)"
        and supplemental["label_en"] == "Supplemental SGGS Appendix Saloks"
        and isinstance(supplemental["placement"], str)
        and supplemental["placement"].strip()
        and supplemental["work_count"] == 2
        and supplemental["composition_count"] == 2
        and supplemental["main_line_count"] == 4
        and supplemental["note_count"] == 1
        and supplemental["variant_count"] == 0
        and supplemental["items"] == expected_supplemental_items,
        "salok supplemental mapping mismatch",
    )

    doha = mapping["doha"]
    check_mapping_fields(
        doha,
        {
            "work_uid_pattern": "kabir_doha_{doha_number}",
            "composition_id_pattern": "popular_doha_{doha_number}",
            "scope": "supplemental_popular",
            "work_count": 84,
            "composition_count": 84,
            "main_line_count": 168,
            "note_count": 0,
            "variant_count": 0,
            "selection_note": (
                "Popular selection (curated, not complete/exhaustive)"
            ),
        },
        "doha mapping",
    )

    ramaini = mapping["ramaini"]
    check(
        isinstance(ramaini, dict)
        and set(ramaini)
        == {
            "scope",
            "order_rule",
            "work_count",
            "composition_count",
            "main_line_count",
            "note_count",
            "variant_count",
            "entries",
            "excluded_suho",
        },
        "ramaini mapping keys mismatch",
    )
    check(
        ramaini["scope"] == "canonical_core"
        and isinstance(ramaini["order_rule"], str)
        and ramaini["order_rule"].strip()
        and ramaini["work_count"] == 7
        and ramaini["composition_count"] == 7
        and ramaini["main_line_count"] == 541
        and ramaini["note_count"] == 0
        and ramaini["variant_count"] == 0,
        "ramaini mapping totals mismatch",
    )
    ramaini_entries = ramaini["entries"]
    check(
        isinstance(ramaini_entries, list) and len(ramaini_entries) == 7,
        "ramaini entries count mismatch",
    )
    for index, (key, target) in enumerate(
        zip(schema.GV_RAMAINI_KEYS, schema.GV_RAMAINI_TARGETS), start=1
    ):
        work_uid = schema.LEGACY_GV_RAMAINI_WORK_UIDS[key]
        expected_entry = {
            "canonical_order": index,
            "ramaini_key": key,
            "title_hi": target["title_hi"],
            "work_uid": work_uid,
            "work_id": int(work_uid.rsplit("_", 1)[1]),
            "composition_id": f"gv_ramaini_{key}",
            "scope": "canonical_core",
            "main_line_count": target["line_count"],
        }
        check(
            ramaini_entries[index - 1] == expected_entry,
            f"ramaini entry {index} mismatch",
        )
    excluded_suho = ramaini["excluded_suho"]
    check(
        isinstance(excluded_suho, dict)
        and set(excluded_suho)
        == {
            "composition_id",
            "verse_line_count",
            "published_once_as_work_uid",
            "legacy_alias_uid",
            "note",
        }
        and excluded_suho["composition_id"] == "gv_pad_suho_1"
        and excluded_suho["verse_line_count"] == 23
        and excluded_suho["published_once_as_work_uid"] == "kabir_pad_16"
        and excluded_suho["legacy_alias_uid"] == "kabir_ramaini_1"
        and isinstance(excluded_suho["note"], str)
        and excluded_suho["note"].strip(),
        "excluded Suho Ramaini mapping mismatch",
    )

    sakhi = mapping["sakhi"]
    check(
        isinstance(sakhi, dict)
        and set(sakhi)
        == {
            "scope",
            "order_rule",
            "work_count",
            "composition_count",
            "main_line_count",
            "note_count",
            "variant_count",
            "angs",
        },
        "sakhi mapping keys mismatch",
    )
    check(
        sakhi["scope"] == "canonical_core"
        and isinstance(sakhi["order_rule"], str)
        and sakhi["order_rule"].strip()
        and sakhi["work_count"] == 59
        and sakhi["composition_count"] == 807
        and sakhi["main_line_count"] == 1618
        and sakhi["note_count"] == 177
        and sakhi["variant_count"] == 137,
        "sakhi mapping totals mismatch",
    )
    sakhi_angs = sakhi["angs"]
    check(
        isinstance(sakhi_angs, list) and len(sakhi_angs) == 59,
        "sakhi ang entries count mismatch",
    )
    sakhi_entry_keys = {
        "canonical_order",
        "ang_key",
        "title_hi",
        "work_uid",
        "work_id",
        "scope",
        "composition_count",
        "main_line_count",
        "note_count",
        "variant_count",
        "first_composition_id",
        "last_composition_id",
    }
    for index, target in enumerate(schema.GV_SAKHI_ANG_TARGETS, start=1):
        key = target["key"]
        work_uid = schema.LEGACY_GV_SAKHI_WORK_UIDS[key]
        entry = sakhi_angs[index - 1]
        check(
            isinstance(entry, dict)
            and set(entry) == sakhi_entry_keys
            and entry["canonical_order"] == index
            and entry["ang_key"] == key
            and entry["title_hi"] == target["title_hi"]
            and entry["work_uid"] == work_uid
            and entry["work_id"] == int(work_uid.rsplit("_", 1)[1])
            and entry["scope"] == "canonical_core"
            and entry["composition_count"] == target["main_count"]
            and entry["first_composition_id"] == f"gv_sakhi_{key}_1"
            and entry["last_composition_id"]
            == f"gv_sakhi_{key}_{target['main_count']}"
            and isinstance(entry["main_line_count"], int)
            and not isinstance(entry["main_line_count"], bool)
            and entry["main_line_count"] >= entry["composition_count"]
            and isinstance(entry["note_count"], int)
            and not isinstance(entry["note_count"], bool)
            and entry["note_count"] >= 0
            and isinstance(entry["variant_count"], int)
            and not isinstance(entry["variant_count"], bool)
            and entry["variant_count"] >= 0,
            f"sakhi ang entry {index} mismatch",
        )
    check(
        len({entry["work_uid"] for entry in sakhi_angs}) == 59
        and sorted(entry["work_id"] for entry in sakhi_angs)
        == list(range(1, 60))
        and sum(entry["composition_count"] for entry in sakhi_angs) == 807
        and sum(entry["main_line_count"] for entry in sakhi_angs) == 1618
        and sum(entry["note_count"] for entry in sakhi_angs) == 177
        and sum(entry["variant_count"] for entry in sakhi_angs) == 137,
        "sakhi ang entries arithmetic mismatch",
    )

    pad = mapping["pad"]
    check(
        isinstance(pad, dict)
        and set(pad)
        == {
            "order_rule",
            "work_count",
            "composition_count",
            "work_scope_counts",
            "composition_scope_counts",
            "gv_raags",
            "unique_pp",
        },
        "pad mapping keys mismatch",
    )
    check(
        isinstance(pad["order_rule"], str)
        and pad["order_rule"].strip()
        and pad["work_count"] == 18
        and pad["composition_count"] == 453
        and pad["work_scope_counts"]
        == {"canonical_core": 17, "parishisht_unique": 1}
        and pad["composition_scope_counts"]
        == {"canonical_core": 404, "parishisht_unique": 49},
        "pad mapping totals mismatch",
    )
    gv_raags = pad["gv_raags"]
    check(
        isinstance(gv_raags, list) and len(gv_raags) == 17,
        "GV pad raag entries count mismatch",
    )
    gv_pad_entry_keys = {
        "canonical_order",
        "raag_key",
        "title_hi",
        "work_uid",
        "work_id",
        "scope",
        "composition_count",
        "main_line_count",
        "note_count",
        "variant_count",
        "first_composition_id",
        "last_composition_id",
        "first_pad_number",
        "last_pad_number",
    }
    for index, target in enumerate(schema.GV_PAD_RAAG_TARGETS, start=1):
        key = target["key"]
        work_uid = schema.LEGACY_GV_PAD_WORK_UIDS[key]
        serial_parts = target["serial_range"].split("–")
        first_pad_number = int(serial_parts[0])
        last_pad_number = int(serial_parts[-1])
        entry = gv_raags[index - 1]
        check(
            isinstance(entry, dict)
            and set(entry) == gv_pad_entry_keys
            and entry["canonical_order"] == index
            and entry["raag_key"] == key
            and entry["title_hi"] == target["title_hi"]
            and entry["work_uid"] == work_uid
            and entry["work_id"] == int(work_uid.rsplit("_", 1)[1])
            and entry["scope"] == "canonical_core"
            and entry["composition_count"] == target["main_count"]
            and entry["first_composition_id"]
            == f"gv_pad_{key}_{first_pad_number}"
            and entry["last_composition_id"]
            == f"gv_pad_{key}_{last_pad_number}"
            and entry["first_pad_number"] == first_pad_number
            and entry["last_pad_number"] == last_pad_number
            and isinstance(entry["main_line_count"], int)
            and not isinstance(entry["main_line_count"], bool)
            and entry["main_line_count"] >= entry["composition_count"]
            and isinstance(entry["note_count"], int)
            and not isinstance(entry["note_count"], bool)
            and entry["note_count"] >= 0
            and isinstance(entry["variant_count"], int)
            and not isinstance(entry["variant_count"], bool)
            and entry["variant_count"] >= 0,
            f"GV pad raag entry {index} mismatch",
        )
    check(
        len({entry["work_uid"] for entry in gv_raags}) == 17
        and sorted(entry["work_id"] for entry in gv_raags)
        == list(range(1, 18))
        and sum(entry["composition_count"] for entry in gv_raags) == 404
        and sum(entry["main_line_count"] for entry in gv_raags) == 2907
        and sum(entry["note_count"] for entry in gv_raags) == 29
        and sum(entry["variant_count"] for entry in gv_raags) == 4,
        "GV pad raag entries arithmetic mismatch",
    )
    unique_pp = pad["unique_pp"]
    expected_unique_pp = {
        "work_uid": schema.READER_UNIQUE_PP_WORK_UID,
        "work_id": schema.READER_UNIQUE_PP_WORK_ID,
        "canonical_order": schema.READER_UNIQUE_PP_WORK_CANONICAL_ORDER,
        "scope": "parishisht_unique",
        "title_hi": schema.READER_UNIQUE_PP_WORK_TITLE_HI,
        "title_en": schema.READER_UNIQUE_PP_WORK_TITLE_EN,
        "composition_count": 49,
        "main_line_count": 339,
        "note_count": 1,
        "variant_count": 0,
        "source_pad_numbers": list(schema.READER_UNIQUE_PP_PAD_NUMBERS),
        "composition_ids": expected_unique_ids,
        "note_composition_ids": list(
            schema.READER_UNIQUE_PP_NOTE_COMPOSITION_IDS
        ),
    }
    check(
        isinstance(unique_pp, dict)
        and set(unique_pp)
        == set(expected_unique_pp)
        | {"placement", "disposition_source"},
        "unique PP mapping keys mismatch",
    )
    for key, value in expected_unique_pp.items():
        check(unique_pp.get(key) == value, f"unique PP mapping.{key} mismatch")
    check(
        isinstance(unique_pp.get("placement"), str)
        and unique_pp["placement"].strip()
        and isinstance(unique_pp.get("disposition_source"), str)
        and unique_pp["disposition_source"].strip(),
        "unique PP placement/disposition_source must be non-empty",
    )

    # --- Published volume contracts ------------------------------------
    volumes = census["published_volumes"]
    check(
        isinstance(volumes, list) and len(volumes) == 6,
        "published_volumes must contain 6 volumes",
    )
    volume_keys = {
        "order",
        "genre",
        "file",
        "work_grouping",
        "work_count",
        "work_counts_by_scope",
        "composition_count",
        "composition_counts_by_scope",
        "main_line_count",
        "note_count",
        "variant_count",
        "volume_title",
        "volume_claim_hi",
        "volume_claim_en",
        "readme_claim_hi",
        "readme_claim_en",
    }
    volume_specs = [
        {
            "order": 1,
            "genre": "shabad",
            "file": "content/kabir/Sant_Kabir_Shabad_Trilingual.md",
            "work_count": 150,
            "work_counts_by_scope": {"canonical_core": 150},
            "composition_count": 150,
            "composition_counts_by_scope": {"canonical_core": 150},
            "main_line_count": 1689,
            "note_count": 1,
            "variant_count": 0,
            "required_tokens": ["150", "1,689", "26"],
            "forbidden_numbers": ["149"],
        },
        {
            "order": 2,
            "genre": "salok",
            "file": "content/kabir/Sant_Kabir_Salok_Trilingual.md",
            "work_count": 245,
            "work_counts_by_scope": {
                "canonical_core": 243,
                "supplemental_sggs_appendix": 2,
            },
            "composition_count": 245,
            "composition_counts_by_scope": {
                "canonical_core": 243,
                "supplemental_sggs_appendix": 2,
            },
            "main_line_count": 490,
            "note_count": 1,
            "variant_count": 0,
            "required_tokens": ["243", "239", "2", "490"],
            "forbidden_numbers": ["245"],
        },
        {
            "order": 3,
            "genre": "doha",
            "file": "content/kabir/Sant_Kabir_Dohe_Trilingual.md",
            "work_count": 84,
            "work_counts_by_scope": {"supplemental_popular": 84},
            "composition_count": 84,
            "composition_counts_by_scope": {"supplemental_popular": 84},
            "main_line_count": 168,
            "note_count": 0,
            "variant_count": 0,
            "required_tokens": ["84", "168"],
            "forbidden_numbers": ["562"],
        },
        {
            "order": 4,
            "genre": "ramaini",
            "file": "content/kabir/Sant_Kabir_Ramaini_Trilingual.md",
            "work_count": 7,
            "work_counts_by_scope": {"canonical_core": 7},
            "composition_count": 7,
            "composition_counts_by_scope": {"canonical_core": 7},
            "main_line_count": 541,
            "note_count": 0,
            "variant_count": 0,
            "required_tokens": ["7", "541", "kabir_pad_16"],
            "forbidden_numbers": ["8"],
        },
        {
            "order": 5,
            "genre": "sakhi",
            "file": "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md",
            "work_count": 59,
            "work_counts_by_scope": {"canonical_core": 59},
            "composition_count": 807,
            "composition_counts_by_scope": {"canonical_core": 807},
            "main_line_count": 1618,
            "note_count": 177,
            "variant_count": 137,
            "required_tokens": ["59", "807", "1,618", "177", "137", "806"],
            "forbidden_numbers": ["935"],
        },
        {
            "order": 6,
            "genre": "pad",
            "file": "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md",
            "work_count": 18,
            "work_counts_by_scope": {
                "canonical_core": 17,
                "parishisht_unique": 1,
            },
            "composition_count": 453,
            "composition_counts_by_scope": {
                "canonical_core": 404,
                "parishisht_unique": 49,
            },
            "main_line_count": 3246,
            "note_count": 30,
            "variant_count": 4,
            "required_tokens": [
                "17",
                "404",
                "2,907",
                "29",
                "49",
                "339",
                "453",
                "18",
                "3,246",
                "kabir_pad_18",
            ],
            "forbidden_numbers": ["407"],
        },
    ]
    for volume, spec in zip(volumes, volume_specs):
        check(
            isinstance(volume, dict) and set(volume) == volume_keys,
            f"volume {spec['order']} keys mismatch",
        )
        for key in (
            "order",
            "genre",
            "file",
            "work_count",
            "work_counts_by_scope",
            "composition_count",
            "composition_counts_by_scope",
            "main_line_count",
            "note_count",
            "variant_count",
        ):
            check(
                volume[key] == spec[key],
                f"volume {spec['order']} {key} mismatch",
            )
        for key in (
            "work_grouping",
            "volume_title",
            "volume_claim_hi",
            "volume_claim_en",
            "readme_claim_hi",
            "readme_claim_en",
        ):
            check(
                isinstance(volume[key], str) and volume[key].strip(),
                f"volume {spec['order']} {key} must be non-empty",
            )
        combined_text = " ".join(
            volume[key]
            for key in (
                "volume_title",
                "volume_claim_hi",
                "volume_claim_en",
                "readme_claim_hi",
                "readme_claim_en",
            )
        )
        for token in spec["required_tokens"]:
            if token.replace(",", "").isdigit() and "," not in token:
                found = re.search(
                    rf"(?<!\d){re.escape(token)}(?!\d)", combined_text
                )
            else:
                found = token in combined_text
            check(
                bool(found),
                f"volume {spec['order']} claims must mention {token}",
            )
        for number in spec["forbidden_numbers"]:
            check(
                re.search(
                    rf"(?<!\d){re.escape(number)}(?!\d)", combined_text
                )
                is None,
                f"volume {spec['order']} claims contain stale count {number}",
            )

    check(
        sum(volume["work_count"] for volume in volumes)
        == expected_manifest["work_total"]
        and sum(volume["composition_count"] for volume in volumes)
        == expected_manifest["composition_total"]
        and sum(volume["main_line_count"] for volume in volumes)
        == expected_manifest["main_line_total"]
        and sum(volume["note_count"] for volume in volumes)
        == expected_manifest["note_total"]
        and sum(volume["variant_count"] for volume in volumes)
        == expected_manifest["variant_total"],
        "published volume totals must equal manifest totals",
    )
    for scope in schema.SCOPES:
        check(
            sum(
                volume["work_counts_by_scope"].get(scope, 0)
                for volume in volumes
            )
            == expected_manifest["work_counts_by_scope"][scope]
            and sum(
                volume["composition_counts_by_scope"].get(scope, 0)
                for volume in volumes
            )
            == expected_manifest["composition_counts_by_scope"][scope],
            f"published volume scope counts mismatch for {scope}",
        )

    # --- README claims -------------------------------------------------
    readme = census["readme_claims"]
    expected_readme_keys = {
        "kabir_work_total",
        "kabir_composition_total",
        "kabir_heading_en",
        "kabir_heading_hi",
        "kabir_summary_hi",
        "kabir_summary_en",
        "archive_total_claim",
        "archive_total_derivation",
        "hub_total_compositions_claim",
        "hub_total_derivation",
        "volume_count",
        "legacy_claims_replaced",
        "sync_targets",
    }
    check(
        isinstance(readme, dict) and set(readme) == expected_readme_keys,
        "readme_claims keys mismatch",
    )
    check(
        readme["kabir_work_total"] == 563
        and readme["kabir_composition_total"] == 1746
        and readme["kabir_heading_en"]
        == "Sant Kabir Das — 563 Masterpieces"
        and readme["kabir_heading_hi"]
        == "भाग 5: संत कबीर दास (Sant Kabir Das — 563 Masterpieces)"
        and readme["archive_total_claim"] == 1674
        and readme["archive_total_derivation"]
        == (
            "1673 legacy README archive total - 562 legacy Kabir + 563 "
            "canonical Kabir = 1674"
        )
        and readme["hub_total_compositions_claim"] == 1692
        and readme["hub_total_derivation"]
        == (
            "1691 legacy hub total_compositions - 562 legacy Kabir + 563 "
            "canonical Kabir = 1692"
        )
        and readme["volume_count"] == len(volumes) == 6,
        "readme totals/derivations mismatch",
    )
    summary_tokens = {
        "kabir_summary_hi": [
            "563",
            "1,746",
            "150",
            "243",
            "2",
            "7",
            "59",
            "807",
            "17",
            "404",
            "1",
            "49",
            "84",
        ],
        "kabir_summary_en": [
            "563",
            "1,746",
            "150",
            "243",
            "2",
            "7",
            "59",
            "807",
            "17",
            "404",
            "1",
            "49",
            "84",
        ],
    }
    stale_numbers = ["562", "149", "245", "935", "407"]
    for summary_key, tokens in summary_tokens.items():
        summary = readme[summary_key]
        check(
            isinstance(summary, str) and summary.strip(),
            f"{summary_key} must be non-empty",
        )
        for token in tokens:
            if token.replace(",", "").isdigit() and "," not in token:
                found = re.search(
                    rf"(?<!\d){re.escape(token)}(?!\d)", summary
                )
            else:
                found = token in summary
            check(
                bool(found),
                f"{summary_key} must mention {token}",
            )
        for number in stale_numbers:
            check(
                re.search(
                    rf"(?<!\d){re.escape(number)}(?!\d)", summary
                )
                is None,
                f"{summary_key} contains stale count {number}",
            )
    replacements = readme["legacy_claims_replaced"]
    expected_legacy_claims = [
        "562 Masterpieces (Kabir)",
        "149 आदि ग्रंथ शब्द",
        "245 आदि ग्रंथ सलोक as one canonical count",
        "8 दार्शनिक रमैणी",
        "935 साखियाँ",
        "407 पद",
    ]
    check(
        isinstance(replacements, list)
        and len(replacements) == 6
        and [item.get("legacy") for item in replacements]
        == expected_legacy_claims
        and all(
            isinstance(item, dict)
            and set(item) == {"legacy", "canonical"}
            and isinstance(item["canonical"], str)
            and item["canonical"].strip()
            for item in replacements
        ),
        "readme legacy claim replacements mismatch",
    )
    expected_replacement_tokens = [
        ["563", "476", "1", "2", "84"],
        ["150", "kabir_shabad_26"],
        ["243", "2"],
        ["7", "kabir_pad_16"],
        ["807", "59"],
        ["404", "17", "49", "kabir_pad_18"],
    ]
    for item, tokens in zip(replacements, expected_replacement_tokens):
        for token in tokens:
            check(
                token in item["canonical"],
                f"README replacement for {item['legacy']!r} must mention {token}",
            )
    check(
        readme["sync_targets"]
        == [
            "README.md",
            "data/hub_manifest.js",
            "assets/js/app.js",
            "index.html",
        ],
        "readme sync_targets mismatch",
    )


def validate_reconciliation(document: Mapping[str, Any]) -> None:
    """Assert crosswalk counts, scores, uniqueness, and known invariants."""
    crosswalks = document["crosswalks"]
    pp_sggs = crosswalks["pp_pads_to_sggs_shabads"]
    sp_saloks = crosswalks["sp_entries_to_sggs_saloks"]
    shabad_gv = crosswalks["sggs_shabads_to_gv_pads"]
    pp_gv = crosswalks["pp_pads_to_gv_pads"]
    salok_gv = crosswalks["sggs_saloks_to_gv_sakhis"]
    coverage = document["salok_coverage"]
    invariants = document["invariants"]

    def check_scores(links: Sequence[Mapping[str, Any]], where: str) -> None:
        for link in links:
            score = link.get("score")
            _require(
                isinstance(score, (int, float))
                and not isinstance(score, bool)
                and 0.0 <= float(score) <= 1.0,
                f"{where}: invalid score {score!r}",
            )
            if "prefilter_dice" in link:
                prefilter = link["prefilter_dice"]
                _require(
                    isinstance(prefilter, (int, float))
                    and not isinstance(prefilter, bool)
                    and 0.0 <= float(prefilter) <= 1.0,
                    f"{where}: invalid prefilter score {prefilter!r}",
                )

    # PP -> SGGS shabads
    check_scores(pp_sggs["links"], "pp_pads_to_sggs_shabads.links")
    pp_ids = [link["pp_id"] for link in pp_sggs["links"]]
    shabad_ids = [link["sggs_shabad_id"] for link in pp_sggs["links"]]
    _require(
        len(pp_ids) == len(set(pp_ids)) == pp_sggs["matched_count"],
        "PP->SGGS: duplicate or miscounted PP ids",
    )
    _require(
        len(shabad_ids) == len(set(shabad_ids)),
        "PP->SGGS: one SGGS shabad matched to multiple PP pads",
    )
    _require(
        all(link["score"] >= pp_sggs["threshold"] for link in pp_sggs["links"]),
        "PP->SGGS: link below threshold",
    )
    _require(pp_sggs["matched_count"] == 145, "PP->SGGS: expected 145 matches")
    _require(pp_sggs["source_count"] == 221, "PP->SGGS: expected 221 PP pads")
    _require(pp_sggs["target_count"] == 150, "PP->SGGS: expected 150 shabads")
    _require(
        pp_sggs["unmatched_pp_count"] == 76,
        "PP->SGGS: expected 76 unmatched PP pads",
    )
    _require(
        pp_sggs["unmatched_shabad_count"] == 5,
        "PP->SGGS: expected 5 unmatched SGGS shabads",
    )
    _require(
        invariants["sggs_shabad_136_pp_match"] is False,
        "shabad 136 must not have a PP match",
    )
    _require(
        invariants["sggs_shabad_136_gv_match"] is False,
        "shabad 136 must not have a GV match",
    )
    _require(
        invariants["sggs_shabad_136_best_gv_score"]
        < shabad_gv["threshold"],
        "shabad 136 best GV score must be below threshold",
    )
    _require(
        "sggs_shabad_136" in invariants["sggs_shabads_without_pp_match_ids"],
        "shabad 136 must be listed among PP-unmatched shabads",
    )

    # SP -> SGGS saloks
    check_scores(sp_saloks["links"], "sp_entries_to_sggs_saloks.links")
    sp_ids = [link["sp_id"] for link in sp_saloks["links"]]
    salok_ids = [link["sggs_salok_id"] for link in sp_saloks["links"]]
    _require(
        len(sp_ids) == len(set(sp_ids)) == 192 and sp_saloks["matched_count"] == 192,
        "SP->SGGS: expected 192 one-to-one matches",
    )
    _require(len(salok_ids) == len(set(salok_ids)), "SP->SGGS: duplicate targets")
    _require(
        sp_saloks["matched_canonical_count"] == 190
        and sp_saloks["matched_supplemental_count"] == 2,
        "SP->SGGS: expected 190 canonical + 2 supplemental matches",
    )
    _require(
        all(link["score"] >= sp_saloks["threshold"] for link in sp_saloks["links"]),
        "SP->SGGS: link below threshold",
    )

    # SGGS shabads -> GV pads
    check_scores(shabad_gv["links"], "sggs_shabads_to_gv_pads.links")
    _require(shabad_gv["source_count"] == 150, "SGGS->GV: expected 150 shabads")
    _require(
        shabad_gv["matched_count"] == 33,
        "SGGS->GV: expected 33 pad links",
    )
    _require(
        all(link["score"] >= shabad_gv["threshold"] for link in shabad_gv["links"]),
        "SGGS->GV: link below threshold",
    )
    _require(
        len({link["sggs_shabad_id"] for link in shabad_gv["links"]})
        == shabad_gv["matched_count"],
        "SGGS->GV: duplicate source link",
    )

    # PP -> GV pads
    check_scores(
        pp_gv["direct"]["links"], "pp_pads_to_gv_pads.direct.links"
    )
    _require(
        all(
            link["score"] >= pp_gv["threshold"]
            for link in pp_gv["direct"]["links"]
        ),
        "PP->GV direct: link below threshold",
    )
    _require(
        all(link["direct_best_agrees"] for link in pp_gv["bridge"]["links"]),
        "PP->GV bridge: direct and bridge targets disagree",
    )
    _require(
        pp_gv["bridge"]["matched_count"]
        == len(pp_gv["bridge"]["links"]),
        "PP->GV bridge count mismatch",
    )
    _require(
        pp_gv["direct"]["matched_count"] == len(pp_gv["direct"]["links"]),
        "PP->GV direct count mismatch",
    )
    _require(
        pp_gv["direct"]["matched_count"] == 38,
        "PP->GV direct: expected 38 matches",
    )
    _require(
        pp_gv["bridge"]["matched_count"] == 29,
        "PP->GV bridge: expected 29 matches",
    )

    # PP-only pad dispositions (Phase 2.2)
    dispositions = document["pp_only_dispositions"]
    items = dispositions["items"]
    unmatched_by_number = {
        entry["pp_number"]: entry for entry in pp_sggs["unmatched_pp"]
    }
    _require(
        dispositions["total"] == len(items) == 76,
        "PP-only dispositions: expected 76 items",
    )
    item_numbers = [item["pp_number"] for item in items]
    _require(
        len(item_numbers) == len(set(item_numbers)),
        "PP-only dispositions: duplicate PP number",
    )
    _require(
        set(item_numbers)
        == set(unmatched_by_number)
        == set(PP_ONLY_DISPOSITIONS),
        "PP-only dispositions: items must cover exactly the unmatched PP pads",
    )
    _require(
        {item["pp_id"] for item in items}
        == {
            unmatched_by_number[number]["pp_id"]
            for number in item_numbers
        },
        "PP-only dispositions: pp_id does not match unmatched PP entry",
    )
    direct_link_by_pp = {
        link["pp_id"]: link for link in pp_gv["direct"]["links"]
    }
    expected_counts = {
        "linked": 0,
        "unique_candidate": 0,
        "duplicate_of": 0,
        "exclude": 0,
    }
    direct_link_items = 0
    manual_link_items = 0
    for item in items:
        number = item["pp_number"]
        expected_decision = PP_ONLY_DISPOSITIONS[number]
        disposition = item["disposition"]
        _require(
            disposition == expected_decision["disposition"],
            f"PP-only dispositions: disposition mismatch for PP {number}",
        )
        _require(
            item["review_note"] == expected_decision["review_note"]
            and isinstance(item["review_note"], str)
            and bool(item["review_note"].strip()),
            f"PP-only dispositions: review note mismatch for PP {number}",
        )
        _require(
            item["additional_links"]
            == list(expected_decision.get("additional_links", [])),
            f"PP-only dispositions: additional links mismatch for PP {number}",
        )
        _require(
            item["review_method"] == "manual_review",
            f"PP-only dispositions: invalid review method for PP {number}",
        )
        category, separator, target_id = disposition.partition(":")
        _require(
            category in expected_counts,
            f"PP-only dispositions: invalid category for PP {number}",
        )
        _require(
            item["category"] == category,
            f"PP-only dispositions: category mismatch for PP {number}",
        )
        if category == "unique_candidate":
            _require(
                separator == "" and target_id == "",
                f"PP-only dispositions: malformed unique disposition for PP {number}",
            )
            _require(
                item["linked_canonical_id"] is None,
                f"PP-only dispositions: unique item has linked id for PP {number}",
            )
            _require(
                item["additional_links"] == [],
                f"PP-only dispositions: unique item has additional links for PP {number}",
            )
        else:
            _require(
                separator == ":" and bool(target_id),
                f"PP-only dispositions: missing target for PP {number}",
            )
            _require(
                item["linked_canonical_id"] == target_id,
                f"PP-only dispositions: linked id mismatch for PP {number}",
            )
            if category == "linked":
                _require(
                    target_id != item["pp_id"],
                    f"PP-only dispositions: self link for PP {number}",
                )
                _require(
                    target_id.startswith(CANONICAL_TARGET_PREFIXES),
                    f"PP-only dispositions: unknown target prefix for PP {number}",
                )
                _require(
                    len(item["additional_links"])
                    == len(set(item["additional_links"])),
                    f"PP-only dispositions: duplicate additional links for PP {number}",
                )
                for extra in item["additional_links"]:
                    _require(
                        extra != target_id
                        and extra != item["pp_id"]
                        and extra.startswith(CANONICAL_TARGET_PREFIXES),
                        f"PP-only dispositions: invalid additional link for PP {number}",
                    )
            else:
                _require(
                    item["additional_links"] == [],
                    f"PP-only dispositions: non-linked item has additional links for PP {number}",
                )

        candidate = item["direct_pp_gv_candidate"]
        score = candidate.get("score")
        _require(
            isinstance(score, (int, float))
            and not isinstance(score, bool)
            and 0.0 <= float(score) <= 1.0,
            f"PP-only dispositions: invalid direct candidate score for PP {number}",
        )
        _require(
            isinstance(candidate.get("gv_pad_id"), str)
            and candidate["gv_pad_id"].startswith("gv_pad_")
            and (
                candidate.get("gv_variant_index") is None
                or (
                    isinstance(candidate["gv_variant_index"], int)
                    and not isinstance(candidate["gv_variant_index"], bool)
                    and candidate["gv_variant_index"] >= 0
                )
            )
            and isinstance(candidate.get("gv_variant_kind"), str)
            and bool(candidate["gv_variant_kind"]),
            f"PP-only dispositions: invalid direct candidate for PP {number}",
        )
        _require(
            candidate.get("meets_threshold")
            is (float(score) >= pp_gv["threshold"]),
            f"PP-only dispositions: threshold flag mismatch for PP {number}",
        )
        direct_link = direct_link_by_pp.get(item["pp_id"])
        if direct_link is None:
            _require(
                candidate["meets_threshold"] is False,
                f"PP-only dispositions: direct link missing for PP {number}",
            )
        else:
            _require(
                candidate["meets_threshold"] is True
                and candidate["gv_pad_id"] == direct_link["gv_pad_id"]
                and candidate["gv_variant_index"]
                == direct_link["gv_variant_index"]
                and candidate["gv_variant_kind"]
                == direct_link["gv_variant_kind"]
                and candidate["score"] == direct_link["score"],
                f"PP-only dispositions: direct candidate differs from direct link for PP {number}",
            )
        expected_counts[category] += 1
        if category == "linked":
            if (
                candidate["meets_threshold"]
                and candidate["gv_pad_id"] == item["linked_canonical_id"]
                and candidate["gv_variant_index"] is None
            ):
                direct_link_items += 1
            else:
                manual_link_items += 1

    _require(
        dispositions["counts"] == expected_counts,
        "PP-only dispositions: counts object mismatch",
    )
    _require(
        expected_counts
        == {
            "linked": 27,
            "unique_candidate": 49,
            "duplicate_of": 0,
            "exclude": 0,
        },
        "PP-only dispositions: expected 27 linked + 49 unique candidates",
    )
    _require(
        direct_link_items == 11 and manual_link_items == 16,
        "PP-only dispositions: expected 11 direct + 16 manual PP-only links",
    )
    _require(
        invariants["pp_only_disposition_total"] == 76
        and invariants["pp_only_linked"] == 27
        and invariants["pp_only_unique_candidates"] == 49
        and invariants["pp_only_duplicates"] == 0
        and invariants["pp_only_excluded"] == 0
        and invariants["pp_only_direct_links"] == 11
        and invariants["pp_only_manual_links"] == 16,
        "PP-only disposition invariants mismatch",
    )

    # SGGS saloks -> GV sakhis/variants
    check_scores(salok_gv["links"], "sggs_saloks_to_gv_sakhis.links")
    _require(
        salok_gv["matched_count"] == len(salok_gv["links"]) == 49,
        "SGGS salok->GV: expected 49 matched Kabir saloks",
    )
    _require(
        len({link["sggs_salok_id"] for link in salok_gv["links"]}) == 49,
        "SGGS salok->GV: duplicate source salok",
    )
    reviewed_numbers = set()
    for link in salok_gv["links"]:
        auto_best = link.get("auto_best_candidate") or {}
        _require(
            isinstance(auto_best.get("score"), (int, float))
            and 0.0 <= float(auto_best["score"]) <= 1.0,
            f"SGGS salok->GV: invalid auto-best score {link['sggs_salok_id']}",
        )
        if link["method"] == "auto":
            _require(
                link["score"] >= salok_gv["threshold"],
                f"SGGS salok->GV auto link below threshold: {link['sggs_salok_id']}",
            )
        else:
            _require(
                link["method"] == "reviewed_override"
                and bool(link.get("review_note")),
                f"SGGS salok->GV: invalid reviewed override {link['sggs_salok_id']}",
            )
            reviewed_numbers.add(link["salok_number"])
    _require(
        reviewed_numbers == set(REVIEWED_SALOK_GV_OVERRIDES),
        "SGGS salok->GV: reviewed override set mismatch",
    )
    _require(
        salok_gv["reviewed_override_count"] == len(REVIEWED_SALOK_GV_OVERRIDES) == 2,
        "SGGS salok->GV: expected 2 reviewed overrides",
    )
    _require(
        set(coverage["other_author_salok_numbers"])
        == set(schema.OTHER_AUTHOR_SALOKS),
        "Salok coverage: other-author set mismatch",
    )
    _require(
        coverage["canonical_total"] == 243
        and coverage["covered_by_sakhi_parishisht"] == 190
        and coverage["covered_by_gv_sakhi_variant"] == 49
        and coverage["other_author"] == 4
        and coverage["covered_total"] == 243
        and coverage["all_canonical_accounted"] is True,
        "Salok coverage arithmetic failed",
    )
    _require(
        coverage["supplemental_covered_by_sakhi_parishisht"] == 2
        and coverage["supplemental_saloks_total"] == 2,
        "Supplemental salok coverage failed",
    )

    # Metadata variants
    metadata = document["metadata_variants"]
    _require(
        len(metadata["author_attributions"]) == 4,
        "Metadata: expected 4 other-author attributions",
    )
    _require(
        len(metadata["source_headings"]) == 7,
        "Metadata: expected source headings on 7 salok records",
    )
    _require(
        len(metadata["unnumbered_shabads"]) == 1
        and metadata["unnumbered_shabads"][0]["shabad_number"] == 26,
        "Metadata: expected unnumbered shabad 26",
    )
    _require(
        len(metadata["supplemental_saloks"]) == 2
        and all(
            item["matched_sp_id"] for item in metadata["supplemental_saloks"]
        ),
        "Metadata: expected 2 matched supplemental saloks",
    )

    # Frozen census and reader-work mapping (Phase 2.3)
    _require("census" in document, "Missing frozen census object")
    census = document["census"]
    validate_census(census, dispositions)
    _require(
        invariants["manifest_work_total"]
        == census["manifest"]["work_total"]
        == 563
        and invariants["manifest_composition_total"]
        == census["manifest"]["composition_total"]
        == 1746
        and invariants["manifest_main_line_total"]
        == census["manifest"]["main_line_total"]
        == 7752
        and invariants["manifest_note_total"]
        == census["manifest"]["note_total"]
        == 209
        and invariants["manifest_variant_total"]
        == census["manifest"]["variant_total"]
        == 141
        and invariants["unique_pp_published"]
        == census["reader_accounting"]["pp_partition"]["unique_published"]
        == 49,
        "Census invariants mismatch",
    )


def serialize_reconciliation(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_reconciliation(
    document: Mapping[str, Any] | None = None,
    output_path: Path = OUTPUT_PATH,
) -> Path:
    if document is None:
        document = build_reconciliation()
    validate_reconciliation(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_reconciliation(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print(
            "usage: python3 -m scripts.kabir.canonical.reconcile",
            file=sys.stderr,
        )
        return 2
    document = build_reconciliation()
    path = write_reconciliation(document)
    invariants = document["invariants"]
    print(
        "Reconciliation: PASS "
        f"(PP->SGGS {invariants['pp_matched_to_sggs_shabads']}/"
        f"{invariants['pp_total']}; SP->SGGS "
        f"{invariants['sp_matched_to_sggs_saloks']}; "
        f"salok coverage {invariants['canonical_salok_coverage_total']}/"
        f"{invariants['sggs_salok_canonical_total']}; "
        f"GV salok variants "
        f"{invariants['canonical_kabir_saloks_covered_by_gv_variant']}; "
        f"PP-only linked/unique "
        f"{invariants['pp_only_linked']}/"
        f"{invariants['pp_only_unique_candidates']}; "
        f"shabad 136 PP/GV match "
        f"{invariants['sggs_shabad_136_pp_match']}/"
        f"{invariants['sggs_shabad_136_gv_match']}) -> {path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
