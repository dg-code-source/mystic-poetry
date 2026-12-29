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
        "invariants": invariants,
    }
    validate_reconciliation(document)
    return document


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ReconciliationError(message)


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
