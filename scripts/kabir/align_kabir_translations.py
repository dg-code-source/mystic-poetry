# -*- coding: utf-8 -*-
"""Add explicit line translation mappings for Kabir's summary translations.

Salok/Shabad works with paragraph translations are reflowed to match their
original line count. Granthavali Pad/Ramaini/Sakhi full translations are
thematic summaries, so their clean line-by-line translations are stored in
explicit `hindi_line_translations` / `english_line_translations` arrays while
the full summary translation remains untouched.
"""

import argparse
import copy
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "scripts", "sant_ravidas"))

from audit_all_translations import (  # noqa: E402
    DEVANAGARI_RE,
    is_kabir_structural,
)
from repair_kabir_glosses import build_definitions, repair_line  # noqa: E402
from translation_alignment import align_translation, split_lines  # noqa: E402

DATA_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")
SUMMARY_GENRES = {"pad", "ramaini", "sakhi"}
TRANSLATION_KEYS = {"hi": "hindi_translation", "en": "english_translation"}
GLOSS_KEYS = {"hi": "hindi_gloss", "en": "english_gloss"}
EXPLICIT_KEYS = {"hi": "hindi_line_translations", "en": "english_line_translations"}
PAREN_RE = re.compile(r"([^\s()]+)\s*\(((?:[^()]|\([^()]*\))*)\)")


def strip_nested_parens(text):
    out = str(text or "")
    previous = None
    while previous != out:
        previous = out
        out = re.sub(r"\([^()]*\)", " ", out)
    return re.sub(r"\s+", " ", out).strip()


def choose_line_meaning(meaning, fallback_word, lang):
    text = strip_nested_parens(meaning)
    if not text:
        return fallback_word

    term_match = re.match(
        r"^(?:(?:a\s+)?(?:poetic|spiritual)\s+)?term\s*:\s*(.*)$",
        text,
        re.IGNORECASE,
    )
    if term_match:
        text = term_match.group(1).strip()
        if not text:
            return fallback_word

    if re.match(r"^(?:(?:poetic|spiritual)\s+)?term$", text, re.IGNORECASE) or re.match(
        r"^spiritual\s+(?:sense|term)$", text, re.IGNORECASE
    ):
        return fallback_word
    if lang == "en" and DEVANAGARI_RE.search(text):
        return fallback_word
    if lang == "hi" and re.match(r"^[A-Za-z\s.'-]+$", text):
        return fallback_word

    first = next((part.strip() for part in re.split(r"[,/]", text) if part.strip()), "")
    return first or text or fallback_word


def literal_line_translation(gloss_text, lang):
    if not gloss_text:
        return ""
    text = str(gloss_text).replace("\r", "")
    text = PAREN_RE.sub(
        lambda match: choose_line_meaning(match.group(2), match.group(1), lang),
        text,
    )
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s+([,.;:!?।॥])", r"\1", text).strip()
    if lang == "hi":
        text = re.sub(r"का\s+भाव", "का अर्थ", text)
    if lang == "en":
        text = re.sub(r"[\u0900-\u097F]+", "", text)
        text = re.sub(r"\s{2,}", " ", text).strip()
        if text:
            text = text[0].upper() + text[1:]
    return text


def is_aligned(item, lang):
    line_count = len(item.get("lines") or [])
    if item.get("genre") in SUMMARY_GENRES:
        explicit = item.get(EXPLICIT_KEYS[lang])
        if not isinstance(explicit, list) or len(explicit) != line_count:
            return False
        for line, value in zip(item.get("lines") or [], explicit):
            if not is_kabir_structural(line) and not str(value or "").strip():
                return False
        return True
    translated = split_lines(item.get(TRANSLATION_KEYS[lang]))
    return len(translated) == line_count or len(translated) == line_count * 2


def build_summary_lines(item, lang, definitions):
    glosses = item.get(GLOSS_KEYS[lang]) or []
    lines = item.get("lines") or []
    if len(glosses) != len(lines):
        raise ValueError(f"{item['uid']}: {GLOSS_KEYS[lang]} length mismatch")
    result = []
    stats = {"pairs": Counter(), "tokens": Counter()}
    for line, gloss in zip(lines, glosses):
        if is_kabir_structural(line):
            result.append("")
            continue
        clean_gloss = repair_line(gloss, lang, definitions, stats)
        mapped = literal_line_translation(clean_gloss, lang)
        if not mapped.strip():
            raise ValueError(f"{item['uid']}: empty line mapping for {line!r}")
        result.append(mapped)
    return result


def token_bag(text):
    return Counter(re.findall(r"[A-Za-z\u0900-\u097F]+", str(text).lower()))


def align_data(data):
    definitions = build_definitions()
    before_misaligned = Counter()
    after_misaligned = Counter()
    actions = Counter()
    preserved_clean_fields = 0
    preserved_paired_fields = 0

    for uid, item in data.items():
        if not isinstance(item, dict) or "lines" not in item:
            continue
        line_count = len(item["lines"])
        original = copy.deepcopy(item)

        for lang in ("hi", "en"):
            full_key = TRANSLATION_KEYS[lang]
            explicit_key = EXPLICIT_KEYS[lang]
            text = str(item.get(full_key) or "")
            existing_lines = split_lines(text)
            if not is_aligned(item, lang):
                before_misaligned[lang] += 1

            if item.get("genre") in SUMMARY_GENRES:
                if len(existing_lines) == line_count or len(existing_lines) == line_count * 2:
                    preserved_clean_fields += 1
                    item.pop(explicit_key, None)
                    actions[f"{lang}:kept_full"] += 1
                else:
                    explicit = build_summary_lines(item, lang, definitions)
                    item[explicit_key] = explicit
                    actions[f"{lang}:explicit_mapping"] += 1
                continue

            item.pop(explicit_key, None)
            if len(existing_lines) == line_count:
                preserved_clean_fields += 1
                actions[f"{lang}:kept_exact"] += 1
                continue
            if len(existing_lines) == line_count * 2:
                preserved_paired_fields += 1
                actions[f"{lang}:kept_paired"] += 1
                continue

            aligned_text = align_translation(text, line_count, allow_paired=False)
            if len(split_lines(aligned_text)) != line_count:
                raise ValueError(
                    f"{uid}: unable to align {lang} translation to {line_count} lines"
                )
            if token_bag(aligned_text) != token_bag(text):
                raise ValueError(f"{uid}: reflow changed words in {lang} translation")
            item[full_key] = aligned_text
            item[f"translation_{'hindi' if lang == 'hi' else 'english'}"] = aligned_text
            actions[f"{lang}:reflowed_full"] += 1

        for lang in ("hi", "en"):
            if not is_aligned(item, lang):
                after_misaligned[lang] += 1
            if item.get("genre") not in SUMMARY_GENRES:
                before_text = original.get(TRANSLATION_KEYS[lang]) or ""
                after_text = item.get(TRANSLATION_KEYS[lang]) or ""
                if len(split_lines(before_text)) in (line_count, line_count * 2):
                    if before_text != after_text:
                        raise ValueError(f"{uid}: changed preserved {lang} translation")
            elif item.get(TRANSLATION_KEYS[lang]) != original.get(TRANSLATION_KEYS[lang]):
                raise ValueError(f"{uid}: changed full summary {lang} translation")

    summary = {
        "before_misaligned": dict(before_misaligned),
        "after_misaligned": dict(after_misaligned),
        "actions": dict(sorted(actions.items())),
        "preserved_clean_fields": preserved_clean_fields,
        "preserved_paired_fields": preserved_paired_fields,
        "paired_salok_english": sum(
            1
            for item in data.values()
            if isinstance(item, dict)
            and item.get("genre") == "salok"
            and len(split_lines(item.get(TRANSLATION_KEYS["en"]) or ""))
            == len(item.get("lines") or []) * 2
        ),
        "explicit_mappings": {
            lang: sum(
                1
                for item in data.values()
                if isinstance(item, dict) and EXPLICIT_KEYS[lang] in item
            )
            for lang in ("hi", "en")
        },
    }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write alignments to kabir_data.json")
    parser.add_argument("--data", default=DATA_PATH, help="path to Kabir JSON data")
    args = parser.parse_args()

    with open(args.data, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise SystemExit("Expected uid-keyed Kabir data object")

    summary = align_data(data)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary["after_misaligned"]:
        raise SystemExit("Alignment incomplete")
    if args.write:
        with open(args.data, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
        print(f"Wrote {args.data}")
    else:
        print("Dry run only; pass --write to update the data file")


if __name__ == "__main__":
    main()
