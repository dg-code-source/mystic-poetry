import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah")

with open(os.path.join(DATA_DIR, "raw_kafian.json"), "r", encoding="utf-8") as f:
    raw = json.load(f)

output_path = os.path.join(DATA_DIR, "temp_inspect.txt")
with open(output_path, "w", encoding="utf-8") as out:
    for k in raw:
        if 26 <= k["id"] <= 30:
            out.write(f"=== KAFI {k['id']}: {k['title']} ===\n")
            out.write(f"Section: {k.get('section', '')}\n")
            for i, st in enumerate(k.get("stanzas", []), 1):
                out.write(f"-- Stanza {i} --\n")
                out.write("\n".join(st) + "\n\n")
            out.write("=" * 60 + "\n\n")



print(f"Wrote to {output_path}")


