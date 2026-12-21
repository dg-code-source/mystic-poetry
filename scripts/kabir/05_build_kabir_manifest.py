import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")
MANIFEST_PATH = os.path.join(ROOT, "data", "kabir", "kabir_manifest.js")

with open(DATA_PATH, "r", encoding="utf-8") as handle:
    raw_data = json.load(handle)

if isinstance(raw_data, dict):
    items = list(raw_data.values())
elif isinstance(raw_data, list):
    items = raw_data
else:
    raise SystemExit("Unsupported Kabir data shape")

manifest = []
for item in items:
    uid = item["uid"]
    lines = item.get("lines") or []
    first_line = item.get("first_line") or (lines[0] if lines else item.get("title", ""))
    manifest.append(
        {
            "uid": uid,
            "poet": item.get("poet", "sant-kabir"),
            "poet_name": item.get("poet_name", "संत कबीर दास"),
            "genre": item["genre"],
            "genre_label": item.get("genre_label", "रचना"),
            "id": item.get("id", item.get("num", 1)),
            "title": item.get("title") or item.get("title_hi", ""),
            "theme": item.get("theme") or item.get("theme_hi", item.get("title", "")),
            "theme_en": item.get("theme_en", ""),
            "first_line": first_line,
        }
    )

with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
    handle.write("/**\n * Sant Kabir Das Master Manifest (562 Works)\n */\n")
    handle.write("window.KABIR_MANIFEST = ")
    json.dump(manifest, handle, ensure_ascii=False, indent=2)
    handle.write(";\n")

print(f"Generated {MANIFEST_PATH} with {len(manifest)} entries ({os.path.getsize(MANIFEST_PATH)} bytes)")
