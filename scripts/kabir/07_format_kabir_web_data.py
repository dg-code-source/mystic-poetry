import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_JSON_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")
DATA_JS_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.js")
MANIFEST_PATH = os.path.join(ROOT, "data", "kabir", "kabir_manifest.js")

LEGACY_GENRE_MAP = {
    "kabir_shabad": ("shabad", "शब्द"),
    "kabir_salok": ("salok", "सलोक"),
    "kabir_doha": ("doha", "दोहा"),
    "kabir_ramaini": ("ramaini", "रमैणी"),
    "kabir_sakhi": ("sakhi", "साखी अंग"),
    "kabir_pad": ("pad", "पद राग"),
}
FINAL_GENRES = {"shabad", "salok", "doha", "ramaini", "sakhi", "pad"}


def convert_legacy_item(item):
    raw_type = item["type"]
    short_genre, genre_label = LEGACY_GENRE_MAP.get(raw_type, (raw_type, "रचना"))
    num = item.get("num", 1)
    uid = f"kabir_{short_genre}_{num}"
    orig_lines = item.get("original_text", "").split("\n")
    gloss = item.get("glossary", {})
    hi_gloss = gloss.get("hindi", "").split("\n") if gloss.get("hindi") else []
    en_gloss = gloss.get("english", "").split("\n") if gloss.get("english") else []
    hi_trans = item.get("verse_hi") or item.get("translation_hindi", "")
    en_trans = item.get("verse_en") or item.get("translation_english", "")
    entry = {
        "uid": uid,
        "poet": "sant-kabir",
        "poet_name": "संत कबीर दास",
        "genre": short_genre,
        "genre_label": genre_label,
        "id": num,
        "title": item.get("title_hi", item.get("title", "")),
        "theme": item.get("theme_hi", item.get("title_hi", item.get("title", ""))),
        "theme_en": item.get("theme_en", item.get("title", "")),
        "first_line": orig_lines[0] if orig_lines else item.get("title_hi", ""),
        "lines": orig_lines,
        "hindi_gloss": hi_gloss,
        "english_gloss": en_gloss,
        "hindi_translation": hi_trans,
        "english_translation": en_trans,
        "translation_hindi": hi_trans,
        "translation_english": en_trans,
        "commentary": item.get("meaning") or item.get("commentary", ""),
        "tags": item.get("tags", ["Sant Kabir", "Nirguna Bhakti"]),
    }
    for key in ("hindi_line_translations", "english_line_translations"):
        if isinstance(item.get(key), list):
            entry[key] = item[key]
    return entry


def normalize_item(item):
    if "uid" in item and item.get("genre") in FINAL_GENRES and isinstance(item.get("lines"), list):
        entry = dict(item)
        entry.setdefault("poet", "sant-kabir")
        entry.setdefault("poet_name", "संत कबीर दास")
        entry.setdefault("genre_label", LEGACY_GENRE_MAP.get(f"kabir_{entry['genre']}", (None, "रचना"))[1])
        entry.setdefault("title", item.get("title_hi", ""))
        entry.setdefault("theme", item.get("theme_hi", entry["title"]))
        entry.setdefault("theme_en", item.get("title", "") if item.get("title_hi") else "")
        entry.setdefault("first_line", entry["lines"][0] if entry["lines"] else entry["title"])
        entry.setdefault("hindi_gloss", [])
        entry.setdefault("english_gloss", [])
        entry.setdefault("hindi_translation", entry.get("translation_hindi", entry.get("verse_hi", "")))
        entry.setdefault("english_translation", entry.get("translation_english", entry.get("verse_en", "")))
        entry.setdefault("translation_hindi", entry["hindi_translation"])
        entry.setdefault("translation_english", entry["english_translation"])
        entry.setdefault("commentary", entry.get("meaning", ""))
        entry.setdefault("tags", ["Sant Kabir", "Nirguna Bhakti"])
        return entry
    return convert_legacy_item(item)


def build_manifest(entries):
    manifest = []
    for item in entries:
        lines = item.get("lines") or []
        first_line = item.get("first_line") or (lines[0] if lines else item.get("title", ""))
        manifest.append(
            {
                "uid": item["uid"],
                "poet": item.get("poet", "sant-kabir"),
                "poet_name": item.get("poet_name", "संत कबीर दास"),
                "genre": item["genre"],
                "genre_label": item.get("genre_label", "रचना"),
                "id": item.get("id", item.get("num", 1)),
                "title": item.get("title", ""),
                "theme": item.get("theme", item.get("title", "")),
                "theme_en": item.get("theme_en", ""),
                "first_line": first_line,
            }
        )
    return manifest


def main():
    with open(DATA_JSON_PATH, "r", encoding="utf-8") as handle:
        source = json.load(handle)

    if isinstance(source, dict):
        ordered = list(source.values())
    elif isinstance(source, list):
        ordered = source
    else:
        raise SystemExit("Unsupported Kabir source data shape")

    data_dict = {}
    for item in ordered:
        entry = normalize_item(item)
        if entry["uid"] in data_dict:
            raise SystemExit(f"Duplicate Kabir uid: {entry['uid']}")
        data_dict[entry["uid"]] = entry

    manifest = build_manifest(data_dict.values())

    with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
        handle.write("/**\n * Sant Kabir Das Master Manifest (562 Works)\n */\n")
        handle.write("window.KABIR_MANIFEST = ")
        json.dump(manifest, handle, ensure_ascii=False, indent=2)
        handle.write(";\n")
    print(f"Generated {MANIFEST_PATH} with {len(manifest)} entries ({os.path.getsize(MANIFEST_PATH)} bytes)")

    with open(DATA_JS_PATH, "w", encoding="utf-8") as handle:
        handle.write("/**\n * Sant Kabir Das Master Data Store (562 Works)\n */\n")
        handle.write("window.KABIR_DATA = ")
        json.dump(data_dict, handle, ensure_ascii=False, indent=2)
        handle.write(";\n")
    print(f"Generated {DATA_JS_PATH} with {len(data_dict)} entries ({os.path.getsize(DATA_JS_PATH)} bytes)")

    with open(DATA_JSON_PATH, "w", encoding="utf-8") as handle:
        json.dump(data_dict, handle, ensure_ascii=False, indent=2)
    print(f"Updated {DATA_JSON_PATH} with {len(data_dict)} entries ({os.path.getsize(DATA_JSON_PATH)} bytes)")


if __name__ == "__main__":
    main()
