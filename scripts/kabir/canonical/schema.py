# -*- coding: utf-8 -*-
"""Canonical schema, target constants, and validators for Kabir Option A.

This module is the Phase 0 contract for the deterministic pipeline. Extraction,
reconciliation, migration, and publication scripts in later phases import these
constants and validators so every stage agrees on IDs, provenance, scope, and
target counts.

No external dependencies (stdlib only).
"""

from __future__ import annotations

from typing import Any, Iterable, Mapping, MutableMapping, Sequence

SCHEMA_VERSION = "1.0"

# ---------------------------------------------------------------------------
# Enumerations
# ---------------------------------------------------------------------------

WORK_GENRES = ("shabad", "salok", "doha", "ramaini", "sakhi", "pad")

SCOPES = (
    "canonical_core",
    "parishisht_unique",
    "supplemental_sggs_appendix",
    "supplemental_popular",
)

SOURCE_COLLECTIONS = (
    "sggs_shabad",
    "sggs_salok",
    "sggs_salok_supplement",
    "gv_pad",
    "gv_sakhi",
    "gv_ramaini",
    "pad_parishisht",
    "sakhi_parishisht",
    "popular_doha",
)

NOTE_KINDS = (
    "tipani",
    "note",
    "kha_prati",
    "editorial",
    "ocr",
    "source_note",
)

VARIANT_KINDS = (
    "text_variant",
    "kha_prati_extra_pad",
    "kha_prati_extra_sakhi",
    "duplicate_note",
    "other",
)

# ---------------------------------------------------------------------------
# Frozen Option A targets (source baseline)
# ---------------------------------------------------------------------------

TARGET_SGGS_SHABAD_COUNT = 150
TARGET_SGGS_SHABAD_UNNUMBERED_NUMBERS = (26,)
TARGET_SGGS_SHABAD_LINE_COUNT = 1689
TARGET_SGGS_SHABAD_NOTE_COUNT = 1

TARGET_SGGS_SALOK_CANONICAL_COUNT = 243
TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT = 2
TARGET_SGGS_SALOK_TOTAL_RECORDS = 245
TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT = 486
TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT = 4
TARGET_SGGS_SALOK_CANONICAL_KABIR_AUTHORED_COUNT = 239
TARGET_SGGS_SALOK_SUPPLEMENTAL_NOTE_COUNT = 1

# Canonical saloks in the Salok Kabir section attributed to other authors.
# These remain in canonical sequence with attribution metadata but are excluded
# from Kabir-authored counts.
OTHER_AUTHOR_SALOKS = {
    212: {
        "author": "Nama",
        "evidence": "नामा ... कहै तिलोचनु",
        "note": "Non-Kabir author salok included in the Salok Kabir sequence.",
    },
    213: {
        "author": "Nama",
        "evidence": "नामा कहै तिलोचना",
        "note": "Non-Kabir author salok included in the Salok Kabir sequence.",
    },
    220: {
        "author": "Guru Amar Das (Mahalla 3)",
        "evidence": "मः ३ ... नानक",
        "note": "Mahalla 3 salok included in the Salok Kabir sequence.",
    },
    242: {
        "author": "Ravidas",
        "evidence": "सति भाखै रविदास",
        "note": "Non-Kabir author salok included in the Salok Kabir sequence.",
    },
}

TARGET_GV_PAD_RAAG_COUNT = 17
TARGET_GV_MAIN_PAD_COUNT = 404  # 403 numbered across 16 raags + Suho #1
TARGET_GV_MAIN_PAD_LINE_COUNT = 2907
TARGET_GV_MAIN_PAD_NOTE_COUNT = 29
TARGET_GV_MAIN_PAD_VARIANT_COUNT = 4
TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT = 4
TARGET_GV_KHA_PRATI_PAD_NOTE_REFS = (
    "gaudi:6",
    "gaudi:42",
    "gaudi:130",
    "asavari:250",
)

# Canonical TOC order and per-raag main-pad counts.
# Each raag has one grouped reader work; compositions live inside it.
GV_PAD_RAAG_TARGETS = (
    {"key": "gaudi", "title_hi": "राग गौड़ी", "main_count": 152, "serial_range": "1–152"},
    {"key": "ramkali", "title_hi": "राग रामकली", "main_count": 49, "serial_range": "153–201"},
    {"key": "asavari", "title_hi": "राग आसावरी", "main_count": 60, "serial_range": "202–261"},
    {"key": "sorath", "title_hi": "राग सोरठि", "main_count": 38, "serial_range": "262–299"},
    {"key": "kedaro", "title_hi": "राग केदारौ", "main_count": 20, "serial_range": "300–319"},
    {"key": "maru", "title_hi": "राग मारू", "main_count": 3, "serial_range": "320–322"},
    {"key": "todi", "title_hi": "राग टोड़ी", "main_count": 2, "serial_range": "323–324"},
    {"key": "bhairun", "title_hi": "राग भैरूँ", "main_count": 37, "serial_range": "325–361"},
    {"key": "bilawal", "title_hi": "राग बिलावल", "main_count": 12, "serial_range": "362–373"},
    {"key": "lalit", "title_hi": "राग ललित", "main_count": 3, "serial_range": "374–376"},
    {"key": "basant", "title_hi": "राग बसंत", "main_count": 13, "serial_range": "377–389"},
    {"key": "mali_gaudi", "title_hi": "राग माली गौड़ी", "main_count": 3, "serial_range": "390–392"},
    {"key": "kalyan", "title_hi": "राग कल्याण", "main_count": 1, "serial_range": "393"},
    {"key": "sarang", "title_hi": "राग सारंग", "main_count": 2, "serial_range": "394–395"},
    {"key": "malar", "title_hi": "राग मलार", "main_count": 2, "serial_range": "396–397"},
    {"key": "dhanasri", "title_hi": "राग धनाश्री", "main_count": 6, "serial_range": "398–403"},
    {"key": "suho", "title_hi": "राग सूहौ", "main_count": 1, "serial_range": "1"},
)

GV_PAD_RAAG_KEYS = tuple(item["key"] for item in GV_PAD_RAAG_TARGETS)

TARGET_GV_SAKHI_ANG_COUNT = 59
# Frozen from the clean source extraction; legacy 935 includes notes/OCR/variants.
TARGET_GV_MAIN_SAKHI_COUNT = 807
TARGET_GV_MAIN_SAKHI_LINE_COUNT = 1618
TARGET_GV_MAIN_SAKHI_NOTE_COUNT = 177
TARGET_GV_MAIN_SAKHI_VARIANT_COUNT = 137

# Canonical TOC order and frozen per-ang main-sakhi counts.
# Each ang has one grouped reader work; sakhis live inside it.
GV_SAKHI_ANG_TARGETS = (
    {"key": "gurudev", "title_hi": "गुरुदेव कौ अंग", "main_count": 35},
    {"key": "sumiran", "title_hi": "सुमिरण कौ अंग", "main_count": 32},
    {"key": "birha", "title_hi": "बिरह कौ अंग", "main_count": 45},
    {"key": "gyan_birha", "title_hi": "ग्यान बिरह कौ अंग", "main_count": 10},
    {"key": "parcha", "title_hi": "परचा कौ अंग", "main_count": 48},
    {"key": "ras", "title_hi": "रस कौ अंग", "main_count": 8},
    {"key": "laambi", "title_hi": "लांबि कौ अंग", "main_count": 4},
    {"key": "jarna", "title_hi": "जर्णा कौ अंग", "main_count": 5},
    {"key": "hairan", "title_hi": "हैरान कौ अंग", "main_count": 2},
    {"key": "lai", "title_hi": "लै कौ अंग", "main_count": 3},
    {"key": "nihkarmi_patibrata", "title_hi": "निहकर्मी पतिब्रता कौ अंग", "main_count": 18},
    {"key": "chitavani", "title_hi": "चितावणी कौ अंग", "main_count": 62},
    {"key": "man", "title_hi": "मन कौ अंग", "main_count": 30},
    {"key": "sushim_marg", "title_hi": "सूषिम मारग कौ अंग", "main_count": 10},
    {"key": "sushim_janm", "title_hi": "सूषिम जनम कौ अंग", "main_count": 2},
    {"key": "maya", "title_hi": "माया कौ अंग", "main_count": 32},
    {"key": "chaanak", "title_hi": "चाँणक कौ अंग", "main_count": 22},
    {"key": "karni_bina_kathni", "title_hi": "करणीं बिना कथणीं कौ अंग", "main_count": 5},
    {"key": "kathni_bina_karni", "title_hi": "कथणीं बिना करणी कौ अंग", "main_count": 4},
    {"key": "kami_nar", "title_hi": "कामी नर कौ अंग", "main_count": 27},
    {"key": "sahaj", "title_hi": "सहज कौ अंग", "main_count": 4},
    {"key": "sanch", "title_hi": "साँच कौ अंग", "main_count": 17},
    {"key": "bhram_vidhaunsan", "title_hi": "भ्रम विधौंसण कौ अंग", "main_count": 11},
    {"key": "bhesh", "title_hi": "भेष कौ अंग", "main_count": 26},
    {"key": "kusangat", "title_hi": "कुसंगति कौ अंग", "main_count": 7},
    {"key": "sangat", "title_hi": "संगति कौ अंग", "main_count": 8},
    {"key": "asadh", "title_hi": "असाध कौ अंग", "main_count": 3},
    {"key": "sadh", "title_hi": "साध कौ अंग", "main_count": 13},
    {"key": "sadh_sashibhoot", "title_hi": "साध साषीभूत कौ अंग", "main_count": 21},
    {"key": "sadh_mahima", "title_hi": "साध महिमाँ कौ अंग", "main_count": 11},
    {"key": "madh", "title_hi": "मधि कौ अंग", "main_count": 11},
    {"key": "sargrahi", "title_hi": "सारग्राही कौ अंग", "main_count": 4},
    {"key": "vichar", "title_hi": "विचार कौ अंग", "main_count": 11},
    {"key": "updesh", "title_hi": "उपदेश कौ अंग", "main_count": 10},
    {"key": "besaas", "title_hi": "बेसास कौ अंग", "main_count": 21},
    {"key": "peev_pichhanan", "title_hi": "पीव पिछाँणन कौ अंग", "main_count": 4},
    {"key": "birktaai", "title_hi": "बिर्कताई कौ अंग", "main_count": 10},
    {"key": "samrathaai", "title_hi": "सम्रथाई कौ अंग", "main_count": 12},
    {"key": "kusabad", "title_hi": "कुसबद कौ अंग", "main_count": 4},
    {"key": "sabad", "title_hi": "सबद कौ अंग", "main_count": 8},
    {"key": "jiwan_mritak", "title_hi": "जीवन मृतक कौ अंग", "main_count": 14},
    {"key": "chit_kapati", "title_hi": "चित कपटी कौ अंग", "main_count": 3},
    {"key": "gurshish_hera", "title_hi": "गुरुसिष हेरा कौ अंग", "main_count": 13},
    {"key": "het_preeti_saneh", "title_hi": "हेत प्रीति सनेह कौ अंग", "main_count": 4},
    {"key": "sura_tan", "title_hi": "सूरा तन कौ अंग", "main_count": 41},
    {"key": "kaal", "title_hi": "काल कौ अंग", "main_count": 32},
    {"key": "sajivani", "title_hi": "सजीवनी कौ अंग", "main_count": 7},
    {"key": "aparish", "title_hi": "अपारिष कौ अंग", "main_count": 1},
    {"key": "parish", "title_hi": "पारिष कौ अंग", "main_count": 3},
    {"key": "upjan", "title_hi": "उपजणि कौ अंग", "main_count": 12},
    {"key": "daya_nirbairta", "title_hi": "दया निरबैरता कौ अंग", "main_count": 3},
    {"key": "sundar", "title_hi": "सुंदरि कौ अंग", "main_count": 5},
    {"key": "kasturiyan_mrig", "title_hi": "कस्तूरियाँ मृग कौ अंग", "main_count": 9},
    {"key": "nindya", "title_hi": "निंद्या कौ अंग", "main_count": 9},
    {"key": "niguna", "title_hi": "निगुणाँ कौ अंग", "main_count": 12},
    {"key": "binati", "title_hi": "बीनती कौ अंग", "main_count": 7},
    {"key": "sashibhoot", "title_hi": "साषीभूत कौ अंग", "main_count": 3},
    {"key": "beli", "title_hi": "बेलि कौ अंग", "main_count": 6},
    {"key": "abihad", "title_hi": "अबिहड़ कौ अंग", "main_count": 3},
)

GV_SAKHI_ANG_KEYS = tuple(item["key"] for item in GV_SAKHI_ANG_TARGETS)

TARGET_GV_RAMAINI_COUNT = 7
TARGET_GV_RAMAINI_LINE_COUNT = 541
GV_RAMAINI_TARGETS = (
    {"key": "granth_bavani", "title_hi": "ग्रंथ बावनी", "line_count": 35},
    {"key": "satpadi", "title_hi": "सतपदी रमैणी", "line_count": 94},
    {"key": "badi_ashtapadi", "title_hi": "बड़ी अष्टपदी रमैणी", "line_count": 127},
    {"key": "dupadi", "title_hi": "दुपदी रमैणी", "line_count": 107},
    {"key": "ashtapadi", "title_hi": "अष्टपदी रमैणी", "line_count": 67},
    {"key": "barahpadi", "title_hi": "बारहपदी रमैणी", "line_count": 77},
    {"key": "chaupadi", "title_hi": "चौपदी रमैणी", "line_count": 34},
)
GV_RAMAINI_KEYS = tuple(item["key"] for item in GV_RAMAINI_TARGETS)

TARGET_PAD_PARISHISHT_COUNT = 221
TARGET_PAD_PARISHISHT_LINE_COUNT = 1739
TARGET_PAD_PARISHISHT_NOTE_COUNT = 1
TARGET_PP_LINKED_TO_SGGS_SHABAD_COUNT = 145
TARGET_PP_ONLY_LINKED_COUNT = 27
TARGET_PP_LINKED_TOTAL_COUNT = 172
TARGET_PP_UNIQUE_COUNT = 49
TARGET_PP_UNIQUE_LINE_COUNT = 339
TARGET_PP_UNIQUE_NOTE_COUNT = 1
TARGET_SAKHI_PARISHISHT_COUNT = 192
TARGET_SAKHI_PARISHISHT_LINE_COUNT = 384
TARGET_SAKHI_PARISHISHT_NOTE_COUNT = 0
TARGET_SP_LINKED_COUNT = 192
TARGET_POPULAR_DOHA_COUNT = 84
TARGET_POPULAR_DOHA_LINE_COUNT = 168

# ---------------------------------------------------------------------------
# Frozen Phase 2.3 reader-work mapping and manifest census
# ---------------------------------------------------------------------------

# Existing published reader UIDs are preserved; display order moves to the
# canonical TOC order through ``canonical_order``.
LEGACY_GV_RAMAINI_WORK_UIDS = {
    "granth_bavani": "kabir_ramaini_2",
    "satpadi": "kabir_ramaini_3",
    "badi_ashtapadi": "kabir_ramaini_4",
    "dupadi": "kabir_ramaini_5",
    "ashtapadi": "kabir_ramaini_6",
    "barahpadi": "kabir_ramaini_7",
    "chaupadi": "kabir_ramaini_8",
}

# Before Phase 2, kabir_ramaini_1 was a duplicate, mislabelled Suho pad.
# The Pad-Suho work keeps its existing UID (kabir_pad_16); the removed legacy
# ramaini UID resolves there in the Phase 4 legacy alias map.
LEGACY_REMOVED_SUHO_RAMAINI_UID = "kabir_ramaini_1"
LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID = "kabir_pad_16"

LEGACY_GV_PAD_WORK_UIDS = {
    "gaudi": "kabir_pad_6",
    "ramkali": "kabir_pad_13",
    "asavari": "kabir_pad_1",
    "sorath": "kabir_pad_15",
    "kedaro": "kabir_pad_8",
    "maru": "kabir_pad_12",
    "todi": "kabir_pad_17",
    "bhairun": "kabir_pad_3",
    "bilawal": "kabir_pad_4",
    "lalit": "kabir_pad_9",
    "basant": "kabir_pad_2",
    "mali_gaudi": "kabir_pad_11",
    "kalyan": "kabir_pad_7",
    "sarang": "kabir_pad_14",
    "malar": "kabir_pad_10",
    "dhanasri": "kabir_pad_5",
    "suho": "kabir_pad_16",
}

LEGACY_GV_SAKHI_WORK_UIDS = {
    "gurudev": "kabir_sakhi_16",
    "sumiran": "kabir_sakhi_52",
    "birha": "kabir_sakhi_9",
    "gyan_birha": "kabir_sakhi_17",
    "parcha": "kabir_sakhi_37",
    "ras": "kabir_sakhi_40",
    "laambi": "kabir_sakhi_29",
    "jarna": "kabir_sakhi_20",
    "hairan": "kabir_sakhi_18",
    "lai": "kabir_sakhi_30",
    "nihkarmi_patibrata": "kabir_sakhi_35",
    "chitavani": "kabir_sakhi_13",
    "man": "kabir_sakhi_32",
    "sushim_marg": "kabir_sakhi_56",
    "sushim_janm": "kabir_sakhi_55",
    "maya": "kabir_sakhi_33",
    "chaanak": "kabir_sakhi_11",
    "karni_bina_kathni": "kabir_sakhi_24",
    "kathni_bina_karni": "kabir_sakhi_26",
    "kami_nar": "kabir_sakhi_23",
    "sahaj": "kabir_sakhi_45",
    "sanch": "kabir_sakhi_48",
    "bhram_vidhaunsan": "kabir_sakhi_7",
    "bhesh": "kabir_sakhi_6",
    "kusangat": "kabir_sakhi_28",
    "sangat": "kabir_sakhi_49",
    "asadh": "kabir_sakhi_3",
    "sadh": "kabir_sakhi_42",
    "sadh_sashibhoot": "kabir_sakhi_44",
    "sadh_mahima": "kabir_sakhi_43",
    "madh": "kabir_sakhi_31",
    "sargrahi": "kabir_sakhi_50",
    "vichar": "kabir_sakhi_59",
    "updesh": "kabir_sakhi_57",
    "besaas": "kabir_sakhi_5",
    "peev_pichhanan": "kabir_sakhi_39",
    "birktaai": "kabir_sakhi_10",
    "samrathaai": "kabir_sakhi_47",
    "kusabad": "kabir_sakhi_27",
    "sabad": "kabir_sakhi_41",
    "jiwan_mritak": "kabir_sakhi_21",
    "chit_kapati": "kabir_sakhi_12",
    "gurshish_hera": "kabir_sakhi_15",
    "het_preeti_saneh": "kabir_sakhi_19",
    "sura_tan": "kabir_sakhi_54",
    "kaal": "kabir_sakhi_22",
    "sajivani": "kabir_sakhi_46",
    "aparish": "kabir_sakhi_2",
    "parish": "kabir_sakhi_38",
    "upjan": "kabir_sakhi_58",
    "daya_nirbairta": "kabir_sakhi_14",
    "sundar": "kabir_sakhi_53",
    "kasturiyan_mrig": "kabir_sakhi_25",
    "nindya": "kabir_sakhi_36",
    "niguna": "kabir_sakhi_34",
    "binati": "kabir_sakhi_8",
    "sashibhoot": "kabir_sakhi_51",
    "beli": "kabir_sakhi_4",
    "abihad": "kabir_sakhi_1",
}

READER_SUPPLEMENTAL_SALOK_WORK_UIDS = {
    "sggs_salok_supplement_1": "kabir_salok_244",
    "sggs_salok_supplement_2": "kabir_salok_245",
}

# The 49 reviewed unique Pad-Parishisht pads are raag-less in the source and
# cannot be attributed to an existing raag work. They form one new grouped pad
# work/collection with preserved child composition IDs pad_parishisht_<N>.
READER_UNIQUE_PP_WORK_UID = "kabir_pad_18"
READER_UNIQUE_PP_WORK_ID = 18
READER_UNIQUE_PP_WORK_CANONICAL_ORDER = 18
READER_UNIQUE_PP_WORK_TITLE_HI = "पद परिशिष्ट: अप्रतिरूप पद"
READER_UNIQUE_PP_WORK_TITLE_EN = "Pad-Parishisht: Unique Pads"

# Exact reviewed unique Pad-Parishisht pad numbers, in canonical pad-number
# order. Child composition IDs preserve the source IDs pad_parishisht_<N>.
READER_UNIQUE_PP_PAD_NUMBERS = (
    3,
    6,
    7,
    10,
    13,
    14,
    18,
    20,
    25,
    30,
    31,
    33,
    36,
    42,
    58,
    71,
    77,
    86,
    88,
    91,
    93,
    98,
    101,
    102,
    103,
    126,
    132,
    133,
    135,
    137,
    138,
    139,
    140,
    143,
    145,
    148,
    149,
    157,
    160,
    161,
    166,
    172,
    173,
    176,
    187,
    189,
    198,
    210,
    220,
)
READER_UNIQUE_PP_NOTE_COMPOSITION_IDS = ("pad_parishisht_133",)

TARGET_READER_WORK_COUNTS = {
    "shabad": 150,
    "salok": 245,
    "doha": 84,
    "ramaini": 7,
    "sakhi": 59,
    "pad": 18,
}
TARGET_READER_WORK_TOTAL = 563
TARGET_READER_COMPOSITION_COUNTS = {
    "shabad": 150,
    "salok": 245,
    "doha": 84,
    "ramaini": 7,
    "sakhi": 807,
    "pad": 453,
}
TARGET_READER_COMPOSITION_TOTAL = 1746
TARGET_READER_MAIN_LINE_COUNTS = {
    "shabad": 1689,
    "salok": 490,
    "doha": 168,
    "ramaini": 541,
    "sakhi": 1618,
    "pad": 3246,
}
TARGET_READER_MAIN_LINE_TOTAL = 7752
TARGET_READER_NOTE_TOTAL = 209
TARGET_READER_VARIANT_TOTAL = 141
TARGET_READER_WORK_SCOPE_COUNTS = {
    "canonical_core": 476,
    "parishisht_unique": 1,
    "supplemental_sggs_appendix": 2,
    "supplemental_popular": 84,
}
TARGET_READER_COMPOSITION_SCOPE_COUNTS = {
    "canonical_core": 1611,
    "parishisht_unique": 49,
    "supplemental_sggs_appendix": 2,
    "supplemental_popular": 84,
}
TARGET_READER_MAIN_LINE_SCOPE_COUNTS = {
    "canonical_core": 7241,
    "parishisht_unique": 339,
    "supplemental_sggs_appendix": 4,
    "supplemental_popular": 168,
}
TARGET_READER_NOTE_COUNTS = {
    "shabad": 1,
    "salok": 1,
    "doha": 0,
    "ramaini": 0,
    "sakhi": 177,
    "pad": 30,
}
TARGET_READER_VARIANT_COUNTS = {
    "shabad": 0,
    "salok": 0,
    "doha": 0,
    "ramaini": 0,
    "sakhi": 137,
    "pad": 4,
}

# Legacy published baseline (562 works: 149 shabads, 245 saloks, 84 dohas,
# 8 ramainis, 59 sakhi angs, 17 pad raags). Excluding the removed duplicate
# Suho Ramaini leaves 561 preserved UIDs; adding kabir_shabad_26 and
# kabir_pad_18 yields the canonical manifest total of 563 works.
TARGET_LEGACY_WORK_TOTAL = 562
LEGACY_WORK_COUNTS_BY_GENRE = {
    "shabad": 149,
    "salok": 245,
    "doha": 84,
    "ramaini": 8,
    "sakhi": 59,
    "pad": 17,
}
TARGET_NEW_CANONICAL_WORK_UIDS = ("kabir_shabad_26", "kabir_pad_18")
LEGACY_REMOVED_SUHO_RAMAINI_ALIAS = {
    LEGACY_REMOVED_SUHO_RAMAINI_UID: LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID,
}


class SchemaError(ValueError):
    """Raised when a canonical record violates the Option A schema."""


# ---------------------------------------------------------------------------
# Low-level helpers
# ---------------------------------------------------------------------------


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _require_str(obj: Mapping[str, Any], key: str, *, where: str) -> str:
    value = obj.get(key)
    if not _is_nonempty_str(value):
        raise SchemaError(f"{where}: '{key}' must be a non-empty string")
    return value


def _require_positive_int(obj: Mapping[str, Any], key: str, *, where: str) -> int:
    value = obj.get(key)
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise SchemaError(f"{where}: '{key}' must be a positive integer")
    return value


def _require_list(obj: Mapping[str, Any], key: str, *, where: str) -> list[Any]:
    value = obj.get(key)
    if not isinstance(value, list):
        raise SchemaError(f"{where}: '{key}' must be a list")
    return value


def _validate_string_list(value: Any, *, where: str, field: str, nonempty: bool = False) -> list[str]:
    if not isinstance(value, list):
        raise SchemaError(f"{where}: '{field}' must be a list")
    for index, item in enumerate(value):
        if not _is_nonempty_str(item):
            raise SchemaError(f"{where}: {field}[{index}] must be a non-empty string")
    if nonempty and not value:
        raise SchemaError(f"{where}: '{field}' must not be empty")
    return value


def _validate_optional_string_list(obj: Mapping[str, Any], key: str, *, where: str) -> None:
    if key in obj:
        _validate_string_list(obj[key], where=where, field=key)


# ---------------------------------------------------------------------------
# Record validators
# ---------------------------------------------------------------------------


def validate_provenance(entry: Any, *, where: str = "provenance") -> dict[str, Any]:
    if not isinstance(entry, dict):
        raise SchemaError(f"{where}: provenance entry must be an object")
    collection = entry.get("collection")
    if collection not in SOURCE_COLLECTIONS:
        raise SchemaError(
            f"{where}: invalid source collection {collection!r}; expected one of {SOURCE_COLLECTIONS}"
        )
    _require_str(entry, "ref", where=where)
    if "score" in entry:
        score = entry["score"]
        if not isinstance(score, (int, float)) or isinstance(score, bool) or not (0.0 <= float(score) <= 1.0):
            raise SchemaError(f"{where}: 'score' must be a number between 0 and 1")
    return entry


def validate_sources(sources: Any, *, where: str) -> list[dict[str, Any]]:
    if not isinstance(sources, list) or not sources:
        raise SchemaError(f"{where}: 'sources' must be a non-empty list")
    for index, entry in enumerate(sources):
        validate_provenance(entry, where=f"{where}.sources[{index}]")
    return sources


def validate_note(note: Any, *, where: str = "note") -> dict[str, Any]:
    if not isinstance(note, dict):
        raise SchemaError(f"{where}: note must be an object")
    kind = note.get("kind")
    if kind not in NOTE_KINDS:
        raise SchemaError(f"{where}: invalid note kind {kind!r}; expected one of {NOTE_KINDS}")
    _require_str(note, "text", where=where)
    if "source_ref" in note:
        _require_str(note, "source_ref", where=where)
    return note


def validate_notes(notes: Any, *, where: str) -> list[dict[str, Any]]:
    if not isinstance(notes, list):
        raise SchemaError(f"{where}: 'notes' must be a list")
    for index, note in enumerate(notes):
        validate_note(note, where=f"{where}.notes[{index}]")
    return notes


def validate_variant(variant: Any, *, where: str = "variant") -> dict[str, Any]:
    if not isinstance(variant, dict):
        raise SchemaError(f"{where}: variant must be an object")
    kind = variant.get("kind")
    if kind not in VARIANT_KINDS:
        raise SchemaError(f"{where}: invalid variant kind {kind!r}; expected one of {VARIANT_KINDS}")
    _require_str(variant, "text", where=where)
    for optional in ("source_ref", "related_to", "note"):
        if optional in variant:
            _require_str(variant, optional, where=where)
    return variant


def validate_variants(variants: Any, *, where: str) -> list[dict[str, Any]]:
    if not isinstance(variants, list):
        raise SchemaError(f"{where}: 'variants' must be a list")
    for index, variant in enumerate(variants):
        validate_variant(variant, where=f"{where}.variants[{index}]")
    return variants


def validate_attribution(attribution: Any, *, where: str = "attribution") -> dict[str, Any]:
    if not isinstance(attribution, dict):
        raise SchemaError(f"{where}: attribution must be an object")
    _require_str(attribution, "author", where=where)
    _require_str(attribution, "evidence", where=where)
    if "note" in attribution:
        _require_str(attribution, "note", where=where)
    return attribution


def _validate_line_lengths(record: Mapping[str, Any], *, where: str) -> None:
    lines = record.get("lines")
    if not isinstance(lines, list):
        return
    for key in (
        "hindi_gloss",
        "english_gloss",
        "hindi_line_translations",
        "english_line_translations",
    ):
        if key in record:
            value = record[key]
            if not isinstance(value, list) or len(value) != len(lines):
                raise SchemaError(f"{where}: '{key}' length must equal lines length ({len(lines)})")


def validate_composition(
    composition: Any,
    *,
    where: str = "composition",
    seen_ids: set[str] | None = None,
) -> dict[str, Any]:
    if not isinstance(composition, dict):
        raise SchemaError(f"{where}: composition must be an object")
    composition_id = _require_str(composition, "composition_id", where=where)
    if seen_ids is not None:
        if composition_id in seen_ids:
            raise SchemaError(f"{where}: duplicate composition_id {composition_id!r}")
        seen_ids.add(composition_id)
    _require_positive_int(composition, "order", where=where)
    lines = composition.get("lines")
    _validate_string_list(lines, where=where, field="lines", nonempty=True)
    if "title" in composition:
        _require_str(composition, "title", where=where)
    if "scope" in composition and composition["scope"] not in SCOPES:
        raise SchemaError(
            f"{where}: invalid scope {composition['scope']!r}; expected one of {SCOPES}"
        )
    if "source_ref" in composition:
        _require_str(composition, "source_ref", where=where)
    if "raag_key" in composition:
        if composition["raag_key"] not in GV_PAD_RAAG_KEYS:
            raise SchemaError(f"{where}: invalid raag_key {composition['raag_key']!r}")
    if "pad_number" in composition:
        _require_positive_int(composition, "pad_number", where=where)
    if "sources" in composition:
        validate_sources(composition["sources"], where=where)
    if "notes" in composition:
        validate_notes(composition["notes"], where=where)
    if "variants" in composition:
        validate_variants(composition["variants"], where=where)
    if "attribution" in composition and composition["attribution"] is not None:
        validate_attribution(composition["attribution"], where=f"{where}.attribution")
    _validate_line_lengths(composition, where=where)
    return composition


def validate_work(work: Any, *, where: str = "work") -> dict[str, Any]:
    if not isinstance(work, dict):
        raise SchemaError(f"{where}: work must be an object")
    uid = _require_str(work, "uid", where=where)
    where = f"work[{uid}]"
    if not uid.startswith("kabir_"):
        raise SchemaError(f"{where}: uid must start with 'kabir_'")
    genre = work.get("genre")
    if genre not in WORK_GENRES:
        raise SchemaError(f"{where}: invalid genre {genre!r}; expected one of {WORK_GENRES}")
    scope = work.get("scope")
    if scope not in SCOPES:
        raise SchemaError(f"{where}: invalid scope {scope!r}; expected one of {SCOPES}")
    _require_str(work, "title", where=where)
    for optional in ("theme", "theme_en", "first_line", "commentary"):
        if optional in work:
            if not isinstance(work[optional], str):
                raise SchemaError(f"{where}: '{optional}' must be a string")
    lines = work.get("lines")
    _validate_string_list(lines, where=where, field="lines", nonempty=True)
    validate_sources(work.get("sources"), where=where)
    _require_positive_int(work, "canonical_order", where=where)

    if "notes" in work:
        validate_notes(work["notes"], where=where)
    if "variants" in work:
        validate_variants(work["variants"], where=where)
    if "attribution" in work and work["attribution"] is not None:
        validate_attribution(work["attribution"], where=f"{where}.attribution")
    if "legacy_uids" in work:
        legacy = _validate_string_list(work["legacy_uids"], where=where, field="legacy_uids")
        if len(set(legacy)) != len(legacy):
            raise SchemaError(f"{where}: duplicate legacy_uids entries")
        if uid in legacy:
            raise SchemaError(f"{where}: legacy_uids must not include the canonical uid itself")
    if "compositions" in work:
        compositions = work["compositions"]
        if not isinstance(compositions, list):
            raise SchemaError(f"{where}: 'compositions' must be a list")
        seen_ids: set[str] = set()
        seen_orders: set[int] = set()
        for index, composition in enumerate(compositions):
            validate_composition(
                composition,
                where=f"{where}.compositions[{index}]",
                seen_ids=seen_ids,
            )
            order = composition["order"]
            if order in seen_orders:
                raise SchemaError(f"{where}: duplicate composition order {order}")
            seen_orders.add(order)

    _validate_line_lengths(work, where=where)
    return work


def validate_works(works: Any) -> list[dict[str, Any]]:
    if not isinstance(works, list):
        raise SchemaError("works must be a list")
    seen: set[str] = set()
    for index, work in enumerate(works):
        validate_work(work, where=f"work[{index}]")
        uid = work["uid"]
        if uid in seen:
            raise SchemaError(f"duplicate canonical uid {uid!r}")
        seen.add(uid)
    return works


def validate_legacy_uid_map(
    mapping: Any,
    *,
    known_uids: Iterable[str] | None = None,
) -> dict[str, str]:
    """Validate legacy -> canonical UID aliases.

    Many legacy UIDs may point to the same canonical work. Targets must differ
    from their source key. If known_uids is supplied, all targets must exist.
    """
    if not isinstance(mapping, dict):
        raise SchemaError("legacy_uid_map must be an object")
    known = set(known_uids) if known_uids is not None else None
    result: dict[str, str] = {}
    for legacy_uid, canonical_uid in mapping.items():
        if not _is_nonempty_str(legacy_uid):
            raise SchemaError("legacy_uid_map: keys must be non-empty strings")
        if not _is_nonempty_str(canonical_uid):
            raise SchemaError(f"legacy_uid_map[{legacy_uid!r}]: target must be a non-empty string")
        if legacy_uid == canonical_uid:
            raise SchemaError(f"legacy_uid_map[{legacy_uid!r}]: alias must not map to itself")
        if known is not None and canonical_uid not in known:
            raise SchemaError(
                f"legacy_uid_map[{legacy_uid!r}]: target {canonical_uid!r} is not a known canonical uid"
            )
        result[legacy_uid] = canonical_uid
    return result


# ---------------------------------------------------------------------------
# Small census helpers (used by tests and later phases)
# ---------------------------------------------------------------------------


def target_gv_main_pad_count() -> int:
    return sum(item["main_count"] for item in GV_PAD_RAAG_TARGETS)


def target_gv_main_sakhi_count() -> int:
    return sum(item["main_count"] for item in GV_SAKHI_ANG_TARGETS)


def target_gv_ramaini_line_count() -> int:
    return sum(item["line_count"] for item in GV_RAMAINI_TARGETS)


def target_sggs_salok_record_count() -> int:
    return TARGET_SGGS_SALOK_CANONICAL_COUNT + TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT


def validate_target_constants() -> None:
    """Self-check the frozen target tables for arithmetic/ordering errors."""
    if len(GV_PAD_RAAG_TARGETS) != TARGET_GV_PAD_RAAG_COUNT:
        raise SchemaError("GV_PAD_RAAG_TARGETS count disagrees with TARGET_GV_PAD_RAAG_COUNT")
    if len(set(GV_PAD_RAAG_KEYS)) != len(GV_PAD_RAAG_KEYS):
        raise SchemaError("GV_PAD_RAAG_TARGETS contains duplicate keys")
    if target_gv_main_pad_count() != TARGET_GV_MAIN_PAD_COUNT:
        raise SchemaError(
            f"GV_PAD_RAAG_TARGETS main counts sum to {target_gv_main_pad_count()}, "
            f"expected {TARGET_GV_MAIN_PAD_COUNT}"
        )
    if len(GV_SAKHI_ANG_TARGETS) != TARGET_GV_SAKHI_ANG_COUNT:
        raise SchemaError(
            "GV_SAKHI_ANG_TARGETS count disagrees with TARGET_GV_SAKHI_ANG_COUNT"
        )
    if len(set(GV_SAKHI_ANG_KEYS)) != len(GV_SAKHI_ANG_KEYS):
        raise SchemaError("GV_SAKHI_ANG_TARGETS contains duplicate keys")
    if any(
        not isinstance(item.get("title_hi"), str) or not item["title_hi"].strip()
        for item in GV_SAKHI_ANG_TARGETS
    ):
        raise SchemaError("GV_SAKHI_ANG_TARGETS entries must define title_hi")
    if target_gv_main_sakhi_count() != TARGET_GV_MAIN_SAKHI_COUNT:
        raise SchemaError(
            f"GV_SAKHI_ANG_TARGETS main counts sum to {target_gv_main_sakhi_count()}, "
            f"expected {TARGET_GV_MAIN_SAKHI_COUNT}"
        )
    if len(GV_RAMAINI_TARGETS) != TARGET_GV_RAMAINI_COUNT:
        raise SchemaError("GV_RAMAINI_TARGETS count disagrees with TARGET_GV_RAMAINI_COUNT")
    if len(set(GV_RAMAINI_KEYS)) != len(GV_RAMAINI_KEYS):
        raise SchemaError("GV_RAMAINI_TARGETS contains duplicate keys")
    if any(
        not isinstance(item.get("title_hi"), str) or not item["title_hi"].strip()
        for item in GV_RAMAINI_TARGETS
    ):
        raise SchemaError("GV_RAMAINI_TARGETS entries must define title_hi")
    if any(
        not isinstance(item.get("line_count"), int)
        or isinstance(item.get("line_count"), bool)
        or item["line_count"] < 1
        for item in GV_RAMAINI_TARGETS
    ):
        raise SchemaError("GV_RAMAINI_TARGETS entries must define a positive line_count")
    if target_gv_ramaini_line_count() != TARGET_GV_RAMAINI_LINE_COUNT:
        raise SchemaError(
            f"GV_RAMAINI_TARGETS line counts sum to {target_gv_ramaini_line_count()}, "
            f"expected {TARGET_GV_RAMAINI_LINE_COUNT}"
        )
    for name, value in (
        ("TARGET_PAD_PARISHISHT_COUNT", TARGET_PAD_PARISHISHT_COUNT),
        ("TARGET_PAD_PARISHISHT_LINE_COUNT", TARGET_PAD_PARISHISHT_LINE_COUNT),
        ("TARGET_PAD_PARISHISHT_NOTE_COUNT", TARGET_PAD_PARISHISHT_NOTE_COUNT),
        ("TARGET_SAKHI_PARISHISHT_COUNT", TARGET_SAKHI_PARISHISHT_COUNT),
        ("TARGET_SAKHI_PARISHISHT_LINE_COUNT", TARGET_SAKHI_PARISHISHT_LINE_COUNT),
        ("TARGET_SAKHI_PARISHISHT_NOTE_COUNT", TARGET_SAKHI_PARISHISHT_NOTE_COUNT),
    ):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise SchemaError(f"{name} must be a non-negative integer")
    if TARGET_PAD_PARISHISHT_LINE_COUNT < TARGET_PAD_PARISHISHT_COUNT:
        raise SchemaError("pad parishisht line target is smaller than its count")
    if TARGET_SAKHI_PARISHISHT_LINE_COUNT < TARGET_SAKHI_PARISHISHT_COUNT:
        raise SchemaError("sakhi parishisht line target is smaller than its count")
    if target_sggs_salok_record_count() != TARGET_SGGS_SALOK_TOTAL_RECORDS:
        raise SchemaError("salok target counts disagree with TARGET_SGGS_SALOK_TOTAL_RECORDS")
    if set(OTHER_AUTHOR_SALOKS) != {212, 213, 220, 242}:
        raise SchemaError("OTHER_AUTHOR_SALOKS must contain exactly saloks 212, 213, 220, 242")
    for record in list(OTHER_AUTHOR_SALOKS.values()):
        validate_attribution(record)
    if len(TARGET_GV_KHA_PRATI_PAD_NOTE_REFS) != TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT:
        raise SchemaError("Kha-prati note refs count disagrees with target count")

    # Source line/note totals frozen in step 2.3.
    if TARGET_SGGS_SHABAD_LINE_COUNT != 1689:
        raise SchemaError("unexpected SGGS shabad line target")
    if TARGET_SGGS_SHABAD_NOTE_COUNT != 1:
        raise SchemaError("unexpected SGGS shabad note target")
    if (
        TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT
        + TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT
        != 490
    ):
        raise SchemaError("SGGS salok line targets must sum to 490")
    if (
        TARGET_SGGS_SALOK_CANONICAL_KABIR_AUTHORED_COUNT
        + len(OTHER_AUTHOR_SALOKS)
        != TARGET_SGGS_SALOK_CANONICAL_COUNT
    ):
        raise SchemaError("canonical salok authorship counts disagree with total")
    if TARGET_GV_MAIN_PAD_LINE_COUNT != 2907:
        raise SchemaError("unexpected GV pad line target")
    if TARGET_GV_MAIN_SAKHI_LINE_COUNT != 1618:
        raise SchemaError("unexpected GV sakhi line target")
    if TARGET_GV_RAMAINI_LINE_COUNT != 541:
        raise SchemaError("unexpected GV ramaini line target")
    if TARGET_POPULAR_DOHA_LINE_COUNT != 168:
        raise SchemaError("unexpected popular doha line target")
    if (
        TARGET_PP_LINKED_TO_SGGS_SHABAD_COUNT + TARGET_PP_ONLY_LINKED_COUNT
        != TARGET_PP_LINKED_TOTAL_COUNT
    ):
        raise SchemaError("PP linked total disagrees with component counts")
    if (
        TARGET_PP_LINKED_TOTAL_COUNT + TARGET_PP_UNIQUE_COUNT
        != TARGET_PAD_PARISHISHT_COUNT
    ):
        raise SchemaError("PP linked + unique counts must equal 221")
    if TARGET_SP_LINKED_COUNT != TARGET_SAKHI_PARISHISHT_COUNT:
        raise SchemaError("SP linked count must equal 192")

    # Reader mapping constants and legacy compatibility tables.
    genre_set = set(WORK_GENRES)
    scope_set = set(SCOPES)
    if SCOPES != (
        "canonical_core",
        "parishisht_unique",
        "supplemental_sggs_appendix",
        "supplemental_popular",
    ):
        raise SchemaError("unexpected scope enum")
    if tuple(LEGACY_GV_RAMAINI_WORK_UIDS) != GV_RAMAINI_KEYS:
        raise SchemaError("LEGACY_GV_RAMAINI_WORK_UIDS key order mismatch")
    if sorted(LEGACY_GV_RAMAINI_WORK_UIDS.values()) != [
        f"kabir_ramaini_{number}" for number in range(2, 9)
    ]:
        raise SchemaError("LEGACY_GV_RAMAINI_WORK_UIDS values must be 2..8")
    if tuple(LEGACY_GV_PAD_WORK_UIDS) != GV_PAD_RAAG_KEYS:
        raise SchemaError("LEGACY_GV_PAD_WORK_UIDS key order mismatch")
    if sorted(
        int(uid.rsplit("_", 1)[1]) for uid in LEGACY_GV_PAD_WORK_UIDS.values()
    ) != list(range(1, TARGET_GV_PAD_RAAG_COUNT + 1)):
        raise SchemaError("LEGACY_GV_PAD_WORK_UIDS values must cover 1..17")
    if tuple(LEGACY_GV_SAKHI_WORK_UIDS) != GV_SAKHI_ANG_KEYS:
        raise SchemaError("LEGACY_GV_SAKHI_WORK_UIDS key order mismatch")
    if sorted(
        int(uid.rsplit("_", 1)[1]) for uid in LEGACY_GV_SAKHI_WORK_UIDS.values()
    ) != list(range(1, TARGET_GV_SAKHI_ANG_COUNT + 1)):
        raise SchemaError("LEGACY_GV_SAKHI_WORK_UIDS values must cover 1..59")
    if len(READER_SUPPLEMENTAL_SALOK_WORK_UIDS) != (
        TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT
    ):
        raise SchemaError("supplemental salok work mapping count mismatch")
    if sorted(READER_SUPPLEMENTAL_SALOK_WORK_UIDS) != [
        f"sggs_salok_supplement_{number}"
        for number in range(1, TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT + 1)
    ] or sorted(READER_SUPPLEMENTAL_SALOK_WORK_UIDS.values()) != [
        "kabir_salok_244",
        "kabir_salok_245",
    ]:
        raise SchemaError("supplemental salok work mapping is invalid")
    if READER_UNIQUE_PP_WORK_UID != "kabir_pad_18" or (
        READER_UNIQUE_PP_WORK_ID != 18
        or READER_UNIQUE_PP_WORK_CANONICAL_ORDER != 18
    ):
        raise SchemaError("unexpected unique PP reader work constants")
    if READER_UNIQUE_PP_WORK_UID in LEGACY_GV_PAD_WORK_UIDS.values():
        raise SchemaError("unique PP work UID collides with legacy GV pad UID")
    if (
        len(READER_UNIQUE_PP_PAD_NUMBERS) != TARGET_PP_UNIQUE_COUNT
        or list(READER_UNIQUE_PP_PAD_NUMBERS)
        != sorted(set(READER_UNIQUE_PP_PAD_NUMBERS))
        or any(
            not isinstance(number, int)
            or isinstance(number, bool)
            or not 1 <= number <= TARGET_PAD_PARISHISHT_COUNT
            for number in READER_UNIQUE_PP_PAD_NUMBERS
        )
    ):
        raise SchemaError("READER_UNIQUE_PP_PAD_NUMBERS must be 49 unique sorted PP numbers")
    if READER_UNIQUE_PP_NOTE_COMPOSITION_IDS != ("pad_parishisht_133",):
        raise SchemaError("unexpected unique PP note composition")
    if len(READER_UNIQUE_PP_NOTE_COMPOSITION_IDS) != TARGET_PP_UNIQUE_NOTE_COUNT or (
        any(
            composition_id
            != f"pad_parishisht_{composition_id.rsplit('_', 1)[-1]}"
            for composition_id in READER_UNIQUE_PP_NOTE_COMPOSITION_IDS
        )
        or not any(
            composition_id == f"pad_parishisht_{number}"
            for composition_id in READER_UNIQUE_PP_NOTE_COMPOSITION_IDS
            for number in READER_UNIQUE_PP_PAD_NUMBERS
        )
    ):
        raise SchemaError("unique PP note composition must belong to the unique PP set")

    # Legacy compatibility constants must be self-consistent and unambiguous.
    if (
        LEGACY_REMOVED_SUHO_RAMAINI_UID
        in LEGACY_GV_RAMAINI_WORK_UIDS.values()
    ):
        raise SchemaError("removed legacy Ramaini UID is still assigned")
    if LEGACY_REMOVED_SUHO_RAMAINI_TARGET_UID != LEGACY_GV_PAD_WORK_UIDS["suho"]:
        raise SchemaError("removed Suho Ramaini alias must target the Suho pad work")
    if TARGET_NEW_CANONICAL_WORK_UIDS != ("kabir_shabad_26", "kabir_pad_18"):
        raise SchemaError("unexpected new canonical work UID list")
    if set(TARGET_NEW_CANONICAL_WORK_UIDS) & set(
        LEGACY_GV_RAMAINI_WORK_UIDS.values()
    ) or set(TARGET_NEW_CANONICAL_WORK_UIDS) & set(
        LEGACY_GV_PAD_WORK_UIDS.values()
    ):
        raise SchemaError("new canonical work UID collides with preserved legacy UIDs")
    if set(READER_SUPPLEMENTAL_SALOK_WORK_UIDS) != {
        f"sggs_salok_supplement_{number}"
        for number in range(1, TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT + 1)
    } or set(READER_SUPPLEMENTAL_SALOK_WORK_UIDS.values()) != {
        f"kabir_salok_{number}"
        for number in range(
            TARGET_SGGS_SALOK_CANONICAL_COUNT + 1,
            TARGET_SGGS_SALOK_CANONICAL_COUNT
            + TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT
            + 1,
        )
    }:
        raise SchemaError("supplemental salok work UIDs must extend canonical saloks")

    for name, mapping, total in (
        ("TARGET_READER_WORK_COUNTS", TARGET_READER_WORK_COUNTS, TARGET_READER_WORK_TOTAL),
        (
            "TARGET_READER_COMPOSITION_COUNTS",
            TARGET_READER_COMPOSITION_COUNTS,
            TARGET_READER_COMPOSITION_TOTAL,
        ),
        (
            "TARGET_READER_MAIN_LINE_COUNTS",
            TARGET_READER_MAIN_LINE_COUNTS,
            TARGET_READER_MAIN_LINE_TOTAL,
        ),
        (
            "TARGET_READER_WORK_SCOPE_COUNTS",
            TARGET_READER_WORK_SCOPE_COUNTS,
            TARGET_READER_WORK_TOTAL,
        ),
        (
            "TARGET_READER_COMPOSITION_SCOPE_COUNTS",
            TARGET_READER_COMPOSITION_SCOPE_COUNTS,
            TARGET_READER_COMPOSITION_TOTAL,
        ),
        (
            "TARGET_READER_MAIN_LINE_SCOPE_COUNTS",
            TARGET_READER_MAIN_LINE_SCOPE_COUNTS,
            TARGET_READER_MAIN_LINE_TOTAL,
        ),
        ("TARGET_READER_NOTE_COUNTS", TARGET_READER_NOTE_COUNTS, TARGET_READER_NOTE_TOTAL),
        (
            "TARGET_READER_VARIANT_COUNTS",
            TARGET_READER_VARIANT_COUNTS,
            TARGET_READER_VARIANT_TOTAL,
        ),
    ):
        expected_keys = scope_set if "SCOPE" in name else genre_set
        if set(mapping) != expected_keys:
            raise SchemaError(f"{name} keys must match WORK_GENRES/SCOPES")
        if sum(mapping.values()) != total:
            raise SchemaError(f"{name} values must sum to {total}")

    if TARGET_READER_WORK_COUNTS["pad"] != TARGET_GV_PAD_RAAG_COUNT + 1:
        raise SchemaError("pad work count must be 17 GV raags + 1 unique PP work")
    if TARGET_READER_COMPOSITION_COUNTS["pad"] != (
        TARGET_GV_MAIN_PAD_COUNT + TARGET_PP_UNIQUE_COUNT
    ):
        raise SchemaError("pad composition count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["pad"] != (
        TARGET_GV_MAIN_PAD_LINE_COUNT + TARGET_PP_UNIQUE_LINE_COUNT
    ):
        raise SchemaError("pad main line count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["shabad"] != TARGET_SGGS_SHABAD_LINE_COUNT:
        raise SchemaError("shabad line count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["salok"] != (
        TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT
        + TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT
    ):
        raise SchemaError("salok line count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["doha"] != TARGET_POPULAR_DOHA_LINE_COUNT:
        raise SchemaError("doha line count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["ramaini"] != TARGET_GV_RAMAINI_LINE_COUNT:
        raise SchemaError("ramaini line count mismatch")
    if TARGET_READER_MAIN_LINE_COUNTS["sakhi"] != TARGET_GV_MAIN_SAKHI_LINE_COUNT:
        raise SchemaError("sakhi line count mismatch")
    if TARGET_READER_NOTE_COUNTS["sakhi"] != TARGET_GV_MAIN_SAKHI_NOTE_COUNT or (
        TARGET_READER_NOTE_COUNTS["pad"]
        != TARGET_GV_MAIN_PAD_NOTE_COUNT + TARGET_PP_UNIQUE_NOTE_COUNT
    ):
        raise SchemaError("note count mapping mismatch")
    if TARGET_READER_VARIANT_COUNTS["sakhi"] != TARGET_GV_MAIN_SAKHI_VARIANT_COUNT or (
        TARGET_READER_VARIANT_COUNTS["pad"] != TARGET_GV_MAIN_PAD_VARIANT_COUNT
    ):
        raise SchemaError("variant count mapping mismatch")
    if sum(LEGACY_WORK_COUNTS_BY_GENRE.values()) != TARGET_LEGACY_WORK_TOTAL:
        raise SchemaError("legacy work counts must sum to 562")
    if set(LEGACY_WORK_COUNTS_BY_GENRE) != genre_set:
        raise SchemaError("legacy work counts keys must match WORK_GENRES")
    if len(TARGET_NEW_CANONICAL_WORK_UIDS) != 2:
        raise SchemaError("expected two new canonical work UIDs")
    if len(LEGACY_REMOVED_SUHO_RAMAINI_ALIAS) != 1:
        raise SchemaError("expected exactly one removed legacy Ramaini alias")
    preserved = TARGET_LEGACY_WORK_TOTAL - len(LEGACY_REMOVED_SUHO_RAMAINI_ALIAS)
    if preserved + len(TARGET_NEW_CANONICAL_WORK_UIDS) != TARGET_READER_WORK_TOTAL:
        raise SchemaError("legacy preservation + new works must equal 563")
    if TARGET_READER_WORK_SCOPE_COUNTS["canonical_core"] != (
        TARGET_READER_WORK_COUNTS["shabad"]
        + TARGET_SGGS_SALOK_CANONICAL_COUNT
        + TARGET_READER_WORK_COUNTS["ramaini"]
        + TARGET_READER_WORK_COUNTS["sakhi"]
        + TARGET_GV_PAD_RAAG_COUNT
    ):
        raise SchemaError("canonical_core work scope total mismatch")
    if TARGET_READER_WORK_SCOPE_COUNTS["supplemental_sggs_appendix"] != (
        TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT
    ) or TARGET_READER_WORK_SCOPE_COUNTS["parishisht_unique"] != 1 or (
        TARGET_READER_WORK_SCOPE_COUNTS["supplemental_popular"]
        != TARGET_POPULAR_DOHA_COUNT
    ):
        raise SchemaError("reader work scope counts mismatch")
    if (
        TARGET_READER_WORK_COUNTS["shabad"] != TARGET_SGGS_SHABAD_COUNT
        or TARGET_READER_WORK_COUNTS["salok"] != TARGET_SGGS_SALOK_TOTAL_RECORDS
        or TARGET_READER_WORK_COUNTS["doha"] != TARGET_POPULAR_DOHA_COUNT
        or TARGET_READER_WORK_COUNTS["ramaini"] != TARGET_GV_RAMAINI_COUNT
        or TARGET_READER_WORK_COUNTS["sakhi"] != TARGET_GV_SAKHI_ANG_COUNT
    ):
        raise SchemaError("reader work counts disagree with source targets")
    if (
        TARGET_READER_COMPOSITION_COUNTS["shabad"] != TARGET_SGGS_SHABAD_COUNT
        or TARGET_READER_COMPOSITION_COUNTS["salok"]
        != TARGET_SGGS_SALOK_TOTAL_RECORDS
        or TARGET_READER_COMPOSITION_COUNTS["doha"] != TARGET_POPULAR_DOHA_COUNT
        or TARGET_READER_COMPOSITION_COUNTS["ramaini"] != TARGET_GV_RAMAINI_COUNT
        or TARGET_READER_COMPOSITION_COUNTS["sakhi"]
        != TARGET_GV_MAIN_SAKHI_COUNT
    ):
        raise SchemaError("reader composition counts disagree with source targets")
    if (
        TARGET_READER_NOTE_COUNTS["shabad"] != TARGET_SGGS_SHABAD_NOTE_COUNT
        or TARGET_READER_NOTE_COUNTS["salok"]
        != TARGET_SGGS_SALOK_SUPPLEMENTAL_NOTE_COUNT
        or TARGET_READER_NOTE_COUNTS["doha"] != 0
        or TARGET_READER_NOTE_COUNTS["ramaini"] != 0
        or TARGET_READER_NOTE_COUNTS["sakhi"]
        != TARGET_GV_MAIN_SAKHI_NOTE_COUNT
        or TARGET_READER_NOTE_COUNTS["pad"]
        != TARGET_GV_MAIN_PAD_NOTE_COUNT + TARGET_PP_UNIQUE_NOTE_COUNT
    ):
        raise SchemaError("reader note counts disagree with source targets")
    if (
        TARGET_READER_VARIANT_COUNTS["shabad"] != 0
        or TARGET_READER_VARIANT_COUNTS["salok"] != 0
        or TARGET_READER_VARIANT_COUNTS["doha"] != 0
        or TARGET_READER_VARIANT_COUNTS["ramaini"] != 0
        or TARGET_READER_VARIANT_COUNTS["sakhi"]
        != TARGET_GV_MAIN_SAKHI_VARIANT_COUNT
        or TARGET_READER_VARIANT_COUNTS["pad"]
        != TARGET_GV_MAIN_PAD_VARIANT_COUNT
    ):
        raise SchemaError("reader variant counts disagree with source targets")
    if TARGET_READER_COMPOSITION_SCOPE_COUNTS["canonical_core"] != (
        TARGET_SGGS_SHABAD_COUNT
        + TARGET_SGGS_SALOK_CANONICAL_COUNT
        + TARGET_GV_RAMAINI_COUNT
        + TARGET_GV_MAIN_SAKHI_COUNT
        + TARGET_GV_MAIN_PAD_COUNT
    ):
        raise SchemaError("canonical_core composition scope total mismatch")
    if TARGET_READER_MAIN_LINE_SCOPE_COUNTS["canonical_core"] != (
        TARGET_SGGS_SHABAD_LINE_COUNT
        + TARGET_SGGS_SALOK_CANONICAL_LINE_COUNT
        + TARGET_GV_RAMAINI_LINE_COUNT
        + TARGET_GV_MAIN_SAKHI_LINE_COUNT
        + TARGET_GV_MAIN_PAD_LINE_COUNT
    ):
        raise SchemaError("canonical_core main line scope total mismatch")
    if (
        TARGET_READER_COMPOSITION_SCOPE_COUNTS["supplemental_sggs_appendix"]
        != TARGET_SGGS_SALOK_SUPPLEMENTAL_COUNT
        or TARGET_READER_COMPOSITION_SCOPE_COUNTS["supplemental_popular"]
        != TARGET_POPULAR_DOHA_COUNT
        or TARGET_READER_COMPOSITION_SCOPE_COUNTS["parishisht_unique"]
        != TARGET_PP_UNIQUE_COUNT
    ):
        raise SchemaError("non-core composition scope counts mismatch")
    if (
        TARGET_READER_MAIN_LINE_SCOPE_COUNTS["supplemental_sggs_appendix"]
        != TARGET_SGGS_SALOK_SUPPLEMENTAL_LINE_COUNT
        or TARGET_READER_MAIN_LINE_SCOPE_COUNTS["supplemental_popular"]
        != TARGET_POPULAR_DOHA_LINE_COUNT
        or TARGET_READER_MAIN_LINE_SCOPE_COUNTS["parishisht_unique"]
        != TARGET_PP_UNIQUE_LINE_COUNT
    ):
        raise SchemaError("non-core main line scope counts mismatch")
    if (
        TARGET_READER_MAIN_LINE_TOTAL
        != TARGET_READER_MAIN_LINE_SCOPE_COUNTS["canonical_core"]
        + TARGET_READER_MAIN_LINE_SCOPE_COUNTS["supplemental_sggs_appendix"]
        + TARGET_READER_MAIN_LINE_SCOPE_COUNTS["supplemental_popular"]
        + TARGET_READER_MAIN_LINE_SCOPE_COUNTS["parishisht_unique"]
    ):
        raise SchemaError("reader main line total disagrees with scope totals")
    if (
        TARGET_READER_WORK_COUNTS
        != {
            "shabad": 150,
            "salok": 245,
            "doha": 84,
            "ramaini": 7,
            "sakhi": 59,
            "pad": 18,
        }
        or TARGET_READER_COMPOSITION_COUNTS
        != {
            "shabad": 150,
            "salok": 245,
            "doha": 84,
            "ramaini": 7,
            "sakhi": 807,
            "pad": 453,
        }
        or TARGET_READER_MAIN_LINE_COUNTS
        != {
            "shabad": 1689,
            "salok": 490,
            "doha": 168,
            "ramaini": 541,
            "sakhi": 1618,
            "pad": 3246,
        }
    ):
        raise SchemaError("frozen reader census constants changed")
