"""Modular Phase 5 batch registry for Saami Ja Sloka.

Each batch module exposes:
  - CHAPTER_ID: str (matches saami_taxonomy.json chapter id, e.g. 'maya')
  - CHAPTER_UID: str (e.g. 'saami_ang_01_maya')
  - SLOKAS: list[dict] (pure NFC Devanagari, Roman, literal hi/en, poetic hi/en, explanations)
  - Optional CHAPTER_META_OVERRIDE: dict (updated title/theme/source_ref/commentary)
"""
from __future__ import annotations

BATCH_MODULES: list[str] = [
    "maya_alif_16_36",
    "maya_be_01_24",
    "maya_be_25_48",
    "maya_be_49_71",
    "avidya_alif_01_24",
    "avidya_alif_25_48",
    "avidya_alif_49_be_18",
    "avidya_be_19_25",
    "murkha_01_21",
    "murkha_22_45",
    "murkha_46_69",
    "murkha_be_01_24",
    "murkha_be_25_51",
    "agyani_alif_01_21",
    "agyani_alif_22_39",
    "agyani_alif_40_55",
    "agyani_be_01_18",
    "agyani_be_19_36",
    "agyani_be_37_54",
    "agyani_be_55_72",
    "agyani_be_73_90",
    "agyani_be_91_108",
    "agyani_be_109_126",
    "agyani_be_127_144",
    "agyani_be_145_158",
    "visasi_alif_31_39",
    "visasi_be_01_18",
    "visasi_be_19_31",
    "visasi_alif_01_24",
    "bhavna_01_10",
    "sadh_mahima_alif_01_21",
    "sadh_mahima_alif_22_35",
    "sadh_mahima_be_01_12",
    "sadh_mahima_be_13_18",
    "sadh_mahima_be_19_30",
    "satsang_mahima_alif_01_12",
    "satsang_mahima_alif_13_24",
    "satsang_mahima_alif_25_36",
    "satsang_mahima_alif_37_48",
    "satsang_mahima_alif_49_60",
    "satsang_mahima_alif_61_72",
    "satsang_mahima_alif_73_84",
    "satsang_mahima_alif_85_96",
    "satsang_mahima_alif_97_108",
    "satsang_mahima_alif_109_120",
    "satsang_mahima_alif_121_132",
    "satsang_mahima_alif_133_144",
    "satsang_mahima_be_01_15",
    "sadh_sangat_alif_01_23",
    "sadh_sangat_alif_25_47",
    "sadh_sangat_be_01_24",
    "sadh_sangat_be_25_38",
]
