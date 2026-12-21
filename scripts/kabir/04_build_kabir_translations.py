# -*- coding: utf-8 -*-
"""Finalize the curated Sant Kabir dataset.

The curated glosses and translations in data/kabir/kabir_data.json are the
canonical source for the reader. This script repairs flagged gloss definitions,
aligns full translations / adds explicit line mappings, validates the dataset,
and writes the canonical JSON back in place.
"""

import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "scripts", "kabir"))

from align_kabir_translations import align_data  # noqa: E402
from audit_all_translations import (  # noqa: E402
    GLOSS_PLACEHOLDER_EN,
    GLOSS_PLACEHOLDER_HI,
    has_circular_definition,
)
from repair_kabir_glosses import build_definitions, repair_line  # noqa: E402

DATA_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")
RAW_PATH = os.path.join(ROOT, "data", "kabir", "raw", "kabir_all_raw.json")
GENRE_BY_RAW_TYPE = {
    "kabir_shabad": "shabad",
    "kabir_salok": "salok",
    "kabir_doha": "doha",
    "kabir_ramaini": "ramaini",
    "kabir_sakhi": "sakhi",
    "kabir_pad": "pad",
}
EXPECTED_COUNTS = {
    "shabad": 149,
    "salok": 245,
    "doha": 84,
    "ramaini": 8,
    "sakhi": 59,
    "pad": 17,
}


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def repair_glosses(data):
    definitions = build_definitions()
    stats = {"pairs": Counter(), "tokens": Counter(), "works": 0}
    for uid, item in data.items():
        changed = False
        for lang, key in (("hi", "hindi_gloss"), ("en", "english_gloss")):
            glosses = item.get(key)
            if not isinstance(glosses, list):
                continue
            repaired = []
            for line in glosses:
                new_line = repair_line(line, lang, definitions, stats)
                if new_line != line:
                    changed = True
                repaired.append(new_line)
            item[key] = repaired
        if changed:
            stats["works"] += 1
    return stats


def validate(data):
    if not isinstance(data, dict):
        raise SystemExit("Expected curated data/kabir/kabir_data.json to be a uid-keyed object")

    raw = load_json(RAW_PATH)
    expected = {
        f"kabir_{GENRE_BY_RAW_TYPE[item['type']]}_{item['num']}"
        for item in raw
    }
    if set(data) != expected:
        missing = sorted(expected - set(data))
        extra = sorted(set(data) - expected)
        raise SystemExit(f"Kabir UID mismatch: missing={missing[:5]} extra={extra[:5]}")

    by_genre = Counter()
    for uid, item in data.items():
        if not isinstance(item, dict) or item.get("uid") != uid:
            raise SystemExit(f"{uid}: invalid entry or uid mismatch")
        genre = item.get("genre")
        if genre not in EXPECTED_COUNTS:
            raise SystemExit(f"{uid}: unknown genre {genre!r}")
        by_genre[genre] += 1
        lines = item.get("lines")
        if not isinstance(lines, list) or not lines:
            raise SystemExit(f"{uid}: missing lines")
        for key in ("hindi_gloss", "english_gloss"):
            glosses = item.get(key)
            if not isinstance(glosses, list) or len(glosses) != len(lines):
                raise SystemExit(f"{uid}: {key} length mismatch")
        for key in ("hindi_translation", "english_translation"):
            if not str(item.get(key) or "").strip():
                raise SystemExit(f"{uid}: empty {key}")
        item["translation_hindi"] = item["hindi_translation"]
        item["translation_english"] = item["english_translation"]

        for lang, key, pattern in (
            ("hi", "hindi_gloss", GLOSS_PLACEHOLDER_HI),
            ("en", "english_gloss", GLOSS_PLACEHOLDER_EN),
        ):
            for line in item[key]:
                if pattern.search(str(line)) or has_circular_definition(str(line), lang, pattern):
                    raise SystemExit(f"{uid}: unresolved gloss in {key}")

    if dict(by_genre) != EXPECTED_COUNTS:
        raise SystemExit(f"Genre counts mismatch: {dict(sorted(by_genre.items()))}")


def main():
    data = load_json(DATA_PATH)
    repair_stats = repair_glosses(data)
    summary = align_data(data)
    validate(data)

    with open(DATA_PATH, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)

    print(f"Finalized {len(data)} curated Kabir works in {DATA_PATH}")
    print(
        "Repair pass: "
        f"works={repair_stats['works']} "
        f"hi={repair_stats['pairs']['hi']} en={repair_stats['pairs']['en']}"
    )
    print(
        "Alignment: "
        f"reflowed hi={summary['actions'].get('hi:reflowed_full', 0)} "
        f"en={summary['actions'].get('en:reflowed_full', 0)}; "
        f"explicit mappings hi={summary['explicit_mappings']['hi']} "
        f"en={summary['explicit_mappings']['en']}; "
        f"after misaligned={summary['after_misaligned']}"
    )


if __name__ == "__main__":
    main()
