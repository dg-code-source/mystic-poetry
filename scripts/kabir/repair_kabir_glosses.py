# -*- coding: utf-8 -*-
"""Repair placeholder and circular definitions in curated Kabir glosses.

The curated gloss arrays in data/kabir/kabir_data.json are preserved in place;
only flagged headword definitions are replaced using the curated repair lexicon.
"""

import argparse
import json
import os
import re
import sys
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from audit_all_translations import (  # noqa: E402
    GLOSS_PLACEHOLDER_EN,
    GLOSS_PLACEHOLDER_HI,
    PAREN_PAIR_RE,
    has_circular_definition,
    is_circular_pair,
)

DATA_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")
LEXICON_PATH = os.path.join(ROOT, "data", "kabir", "kabir_lexicon.json")
MAP_PATH = os.path.join(ROOT, "data", "kabir", "gloss_repair_map.json")


def normalize_key(value):
    return unicodedata.normalize("NFC", str(value)).strip().strip(",.;:।॥")


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def build_definitions():
    repair_map = load_json(MAP_PATH)
    lexicon = load_json(LEXICON_PATH)
    normalized_lexicon = {normalize_key(k): v for k, v in lexicon.items()}
    definitions = {}
    for source in (normalized_lexicon, repair_map):
        for word, entry in source.items():
            key = normalize_key(word)
            if key and entry.get("hi") and entry.get("en"):
                definitions[key] = entry
    return definitions


def repair_line(text, lang, definitions, stats):
    pattern = GLOSS_PLACEHOLDER_EN if lang == "en" else GLOSS_PLACEHOLDER_HI

    def replace_pair(match):
        headword, definition = match.group(1), match.group(2)
        flagged = bool(pattern.search(definition))
        if not flagged and "(" not in definition and not pattern.search(definition):
            flagged = is_circular_pair(headword, definition, lang)
        if not flagged:
            return match.group(0)
        key = normalize_key(headword)
        entry = definitions.get(key)
        if not entry:
            raise KeyError(f"Missing repair definition for {headword!r} ({lang})")
        stats["pairs"][lang] += 1
        stats["tokens"][f"{lang}:{key}"] += 1
        return f"{headword} ({entry[lang]})"

    return PAREN_PAIR_RE.sub(replace_pair, str(text))


def run(write):
    definitions = build_definitions()
    data = load_json(DATA_PATH)
    if not isinstance(data, dict):
        raise SystemExit("Expected data/kabir/kabir_data.json to be a uid-keyed object")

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

    remaining_placeholder = 0
    remaining_circular = {"hi": 0, "en": 0}
    for uid, item in data.items():
        for lang, key in (("hi", "hindi_gloss"), ("en", "english_gloss")):
            glosses = item.get(key)
            if not isinstance(glosses, list):
                continue
            pattern = GLOSS_PLACEHOLDER_EN if lang == "en" else GLOSS_PLACEHOLDER_HI
            for line in glosses:
                remaining_placeholder += len(pattern.findall(str(line)))
                if has_circular_definition(str(line), lang, pattern):
                    remaining_circular[lang] += 1

    print(f"Repaired works: {stats['works']}")
    print(f"Repaired pairs: hi={stats['pairs']['hi']} en={stats['pairs']['en']}")
    print(f"Remaining placeholder tokens: {remaining_placeholder}")
    print(f"Remaining circular gloss lines: hi={remaining_circular['hi']} en={remaining_circular['en']}")

    if remaining_placeholder or any(remaining_circular.values()):
        raise SystemExit("Repair incomplete; refusing to report success")

    if write:
        with open(DATA_PATH, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
        print(f"Wrote {DATA_PATH}")
    else:
        print("Dry run only; pass --write to update data/kabir/kabir_data.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write repairs back to kabir_data.json")
    args = parser.parse_args()
    run(args.write)


if __name__ == "__main__":
    main()
