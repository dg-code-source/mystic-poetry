#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import json
import os
import re
import sys
import unicodedata

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPT_DIR = os.path.join(BASE_DIR, "scripts", "bulleh_shah")
DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah")
KAFIAN_DIR = os.path.join(DATA_DIR, "kafian")
OTHER_DIR = os.path.join(DATA_DIR, "other_works")

sys.path.insert(0, SCRIPT_DIR)
import gloss_repair as gr  # noqa: E402
import sufi_gloss_engine as engine  # noqa: E402
from audit_all_translations import has_circular_definition  # noqa: E402

LEXICON_FILES = (
    "master_complete_bilingual_lexicon.json",
    "punjabi_sufi_lexicon.json",
    "expanded_lexicon.json",
)
OTHER_FILES = ("athwara", "baranmah", "dohre", "gandhan", "siharfian")
LATIN_RE = gr.LATIN_RE
_GENERATED = {}
_LINE_GLOSSES = {}


def load_json(path):
    with open(path, "r", encoding="utf-8") as source:
        return json.load(source)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as target:
        target.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def line_key(original):
    text = unicodedata.normalize("NFC", str(original or "")).lower()
    text = re.sub(r"[।॥,.;:!?\"'()\-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def build_line_memory():
    def add_record(record):
        if not isinstance(record, dict):
            return
        original = record.get("original")
        if not isinstance(original, str):
            return
        key = line_key(original)
        if not key:
            return
        entry = _LINE_GLOSSES.setdefault(key, {"hi": None, "en": None})
        raw_hi = record.get("hindi_gloss")
        if isinstance(raw_hi, str) and "(" in raw_hi:
            fixed_hi = gr.repair_hindi_gloss(raw_hi)
            if "(" in fixed_hi and not has_circular_definition(fixed_hi, "hi"):
                entry["hi"] = fixed_hi
        raw_en = record.get("english_gloss")
        if isinstance(raw_en, str) and LATIN_RE.search(raw_en):
            fixed_en = gr.repair_english_gloss(raw_en)
            if LATIN_RE.search(fixed_en) and not gr.DEVANAGARI_RE.search(fixed_en):
                entry["en"] = fixed_en

    def expand_raw(values, originals):
        if len(values) >= len(originals):
            return values
        if not values:
            return []
        split = split_gloss_to_lines(values[-1], originals[len(values) - 1:])
        if split is not None and len(split) == len(originals) - len(values) + 1:
            return values[:-1] + split
        return values

    def add_stanza(stanza):
        originals = stanza.get("original")
        if not isinstance(originals, list):
            return
        originals = ["" if item is None else str(item) for item in originals]
        hi_values = expand_raw(raw_gloss_values(stanza.get("hindi_gloss")), originals)
        en_values = expand_raw(raw_gloss_values(stanza.get("english_gloss")), originals)
        for idx, original in enumerate(originals):
            add_record({
                "original": original,
                "hindi_gloss": hi_values[idx] if idx < len(hi_values) else "",
                "english_gloss": en_values[idx] if idx < len(en_values) else "",
            })

    def walk(obj):
        if isinstance(obj, list):
            for item in obj:
                walk(item)
            return
        if not isinstance(obj, dict):
            return
        if isinstance(obj.get("original"), str) and (
            "hindi_gloss" in obj or "english_gloss" in obj
        ):
            add_record(obj)
            return
        if isinstance(obj.get("original"), list) and (
            "hindi_gloss" in obj or "english_gloss" in obj
        ):
            add_stanza(obj)
            return
        for value in obj.values():
            if isinstance(value, (dict, list)):
                walk(value)

    for name in sorted(os.listdir(KAFIAN_DIR)):
        if name.startswith("kafi_") and name.endswith(".json"):
            walk(load_json(os.path.join(KAFIAN_DIR, name)))
    for base_name in OTHER_FILES:
        path = os.path.join(OTHER_DIR, base_name + ".json")
        if os.path.isfile(path):
            walk(load_json(path))


def generation_text(original):
    text = "" if original is None else str(original)
    previous = None
    while previous != text:
        previous = text
        text = re.sub(r"\([^()]*\)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def generate_pair(original):
    text = generation_text(original)
    if text not in _GENERATED:
        _GENERATED[text] = engine.generate_line_gloss(text)
    return _GENERATED[text]


def raw_gloss_values(raw):
    if isinstance(raw, list):
        return ["" if item is None else str(item).strip() for item in raw]
    if isinstance(raw, str):
        text = raw.strip()
        if not text:
            return []
        stripped_lines = [line.strip() for line in text.splitlines() if line.strip()]
        if len(stripped_lines) > 1:
            return stripped_lines
        return [text]
    return []


def line_tokens(original):
    text = unicodedata.normalize("NFC", str(original or "")).replace("’", "'")
    return re.findall(r"[A-Za-z\u0900-\u097F0-9]+(?:['-][A-Za-z\u0900-\u097F0-9]+)*", text)


def find_line_start(original, gloss, cursor):
    for token in line_tokens(original):
        pattern = re.compile(
            r"(?<![\w\u0900-\u097F])" + re.escape(token) + r"(?![\w\u0900-\u097F])"
        )
        match = pattern.search(gloss, cursor)
        if match:
            return match.start()
    return None


def split_gloss_to_lines(gloss, originals):
    gloss = str(gloss or "").strip()
    if len(originals) <= 1:
        return [gloss] if gloss else None
    if not gloss:
        return None
    starts = [0]
    cursor = 0
    for original in originals[1:]:
        found = find_line_start(original, gloss, cursor)
        if found is None or found <= starts[-1]:
            return None
        starts.append(found)
        cursor = found + 1
    pieces = []
    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(gloss)
        piece = gloss[start:end].strip(" ,;")
        pieces.append(piece)
    if not all(pieces):
        return None
    return pieces


def fix_single_value(value, original, lang):
    remembered = _LINE_GLOSSES.get(line_key(original), {})
    if lang == "hi":
        repaired = gr.repair_hindi_gloss(value)
        if repaired and "(" in repaired and not has_circular_definition(repaired, "hi"):
            return repaired, value
        if remembered.get("hi"):
            return remembered["hi"], value
        generated_hi, _ = generate_pair(original)
        repaired = gr.repair_hindi_gloss(generated_hi)
        return repaired or gr.repair_hindi_gloss(value), value

    raw_text = "" if value is None else str(value).strip()
    if LATIN_RE.search(raw_text):
        repaired = gr.repair_english_gloss(raw_text)
        if LATIN_RE.search(repaired):
            return repaired, raw_text
    if remembered.get("en"):
        return remembered["en"], raw_text
    _, generated_en = generate_pair(original)
    repaired = gr.repair_english_gloss(generated_en)
    if not LATIN_RE.search(repaired):
        repaired = gr.repair_english_gloss(raw_text)
    return repaired, raw_text


def align_gloss_values(raw, originals, lang):
    count = len(originals)
    raw_values = raw_gloss_values(raw)
    values = list(raw_values)
    if count == 0:
        return [], raw_values, raw_values
    if len(values) > count:
        values = values[:count]
    if len(values) < count:
        if values:
            base = values[:-1]
            suffix = originals[len(values) - 1:]
            split = split_gloss_to_lines(values[-1], suffix)
            if split is not None and len(split) == len(suffix):
                values = base + split
            elif len(values) == 1 and all(item == originals[0] for item in originals):
                values = values * count
            else:
                generated = [
                    generate_pair(original)[0 if lang == "hi" else 1]
                    for original in suffix
                ]
                values = base + generated
        else:
            values = [
                generate_pair(original)[0 if lang == "hi" else 1]
                for original in originals
            ]
    if len(values) < count:
        values.extend(
            generate_pair(original)[0 if lang == "hi" else 1]
            for original in originals[len(values):]
        )
    values = values[:count]
    fixed = []
    for value, original in zip(values, originals):
        repaired, _ = fix_single_value(value, original, lang)
        fixed.append(repaired)
    return fixed, raw_values, fixed


def repair_line_record(record):
    if not isinstance(record, dict):
        return 0
    original = record.get("original")
    if not isinstance(original, str):
        return 0
    if "hindi_gloss" not in record and "english_gloss" not in record:
        return 0
    old_hi = record.get("hindi_gloss", "")
    old_en = record.get("english_gloss", "")
    new_hi, _ = fix_single_value("" if old_hi is None else str(old_hi).strip(), original, "hi")
    new_en, _ = fix_single_value("" if old_en is None else str(old_en).strip(), original, "en")
    changed = 0
    if new_hi != old_hi:
        record["hindi_gloss"] = new_hi
        changed += 1
    if new_en != old_en:
        record["english_gloss"] = new_en
        changed += 1
    return changed


def repair_line_records(obj):
    changed = 0
    if isinstance(obj, list):
        for item in obj:
            changed += repair_line_records(item)
        return changed
    if not isinstance(obj, dict):
        return 0
    original = obj.get("original")
    if isinstance(original, str) and (
        "hindi_gloss" in obj or "english_gloss" in obj
    ):
        return repair_line_record(obj)
    for value in obj.values():
        if isinstance(value, (dict, list)):
            changed += repair_line_records(value)
    return changed


def stanza_originals(stanza):
    original = stanza.get("original")
    if isinstance(original, list):
        return ["" if item is None else str(item) for item in original]
    if isinstance(original, str):
        return [original]
    return []


def repair_stanza(stanza):
    if not isinstance(stanza, dict):
        return 0
    originals = stanza_originals(stanza)
    if not originals:
        return 0
    changed = 0
    for field, lang in (("hindi_gloss", "hi"), ("english_gloss", "en")):
        current = stanza.get(field)
        fixed, raw_values, _ = align_gloss_values(current, originals, lang)
        if field not in stanza or fixed != current:
            stanza[field] = fixed
            changed += max(1, sum(1 for left, right in zip(raw_values, fixed) if left != right))
    return changed


def repair_kafian(target):
    changed_files = 0
    changed_entries = 0
    for name in sorted(os.listdir(KAFIAN_DIR)):
        if not name.startswith("kafi_") or not name.endswith(".json"):
            continue
        path = os.path.join(KAFIAN_DIR, name)
        data = load_json(path)
        changed = 0
        for stanza in data.get("annotated_stanzas", []):
            if isinstance(stanza, dict):
                changed += repair_line_records(stanza.get("lines", []))
        for stanza in data.get("stanzas", []):
            changed += repair_stanza(stanza)
        if changed:
            changed_files += 1
            changed_entries += changed
            if target:
                save_json(path, data)
    return changed_files, changed_entries


def repair_other(target):
    changed_files = 0
    changed_entries = 0
    for base_name in OTHER_FILES:
        path = os.path.join(OTHER_DIR, base_name + ".json")
        if not os.path.isfile(path):
            continue
        data = load_json(path)
        changed = repair_line_records(data)
        if changed:
            changed_files += 1
            changed_entries += changed
            if target:
                save_json(path, data)
    return changed_files, changed_entries


def repair_lexicons(target):
    changed_files = 0
    changed_entries = 0
    for name in LEXICON_FILES:
        path = os.path.join(DATA_DIR, name)
        if not os.path.isfile(path):
            continue
        data = load_json(path)
        changed = 0
        if isinstance(data, dict):
            for head, meaning in gr.HI_REPAIR_MAP.items():
                entry = data.get(head)
                if entry is None:
                    continue
                if isinstance(entry, dict):
                    if entry.get("hi") != meaning:
                        entry["hi"] = meaning
                        changed += 1
                elif isinstance(entry, str) and entry != meaning:
                    data[head] = meaning
                    changed += 1
            for entry in data.values():
                if not isinstance(entry, dict):
                    continue
                for field, repairer in (("hi", gr.repair_hindi_gloss), ("en", gr.repair_english_gloss)):
                    old = entry.get(field)
                    if not isinstance(old, str):
                        continue
                    new = repairer(old)
                    if new != old:
                        entry[field] = new
                        changed += 1
        if changed:
            changed_files += 1
            changed_entries += changed
            if target:
                save_json(path, data)
    return changed_files, changed_entries


def main():
    parser = argparse.ArgumentParser(description="Repair Bulleh Shah glosses and lexicons")
    parser.add_argument(
        "--target",
        choices=("all", "lexicon", "sources", "kafian", "other"),
        default="all",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    write = not args.dry_run
    build_line_memory()
    result = {}
    if args.target in ("all", "lexicon"):
        files, entries = repair_lexicons(write)
        result["lexicon_files"] = files
        result["lexicon_entries"] = entries
    if args.target in ("all", "sources", "kafian"):
        files, entries = repair_kafian(write)
        result["kafian_files"] = files
        result["kafian_glosses"] = entries
    if args.target in ("all", "sources", "other"):
        files, entries = repair_other(write)
        result["other_files"] = files
        result["other_glosses"] = entries
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
