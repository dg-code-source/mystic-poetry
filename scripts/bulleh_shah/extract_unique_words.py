import os
import sys
import json
import re

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah")
OTHER_WORKS_DIR = os.path.join(DATA_DIR, "other_works")
all_words = set()
for fn in [os.path.join(OTHER_WORKS_DIR, "dohre.json"), os.path.join(OTHER_WORKS_DIR, "gandhan.json"), os.path.join(OTHER_WORKS_DIR, "siharfian.json")]:
    data = json.load(open(fn, encoding='utf-8'))
    txt = json.dumps(data, ensure_ascii=False)
    for l in re.findall(r'"original":\s*"([^"]+)"', txt):
        words = re.findall(r'[\u0900-\u097F]+', l)
        for w in words:
            cw = re.sub(r'[\s।॥,\.\?\!\:\-\(\)\"\'०-९0-9]+', '', w).strip()
            if cw:
                all_words.add(cw)

print(f"Total unique words across Dohre, Gandhan, Siharfian: {len(all_words)}")
output_path = os.path.join(DATA_DIR, "words_to_translate.json")
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(sorted(list(all_words)), f, ensure_ascii=False, indent=2)
print(f"Saved to {output_path}")
