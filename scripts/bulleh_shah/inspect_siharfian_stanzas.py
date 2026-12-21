import os
import sys, json
sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah")

s = json.load(open(os.path.join(DATA_DIR, 'raw_extracted', 'siharfian.json'), encoding='utf-8'))
for c_idx, cycle in enumerate(s, 1):
    print(f"=== Cycle {c_idx}: {cycle['cycle']} ===")
    for st_idx, st in enumerate(cycle['stanzas'][:5], 1):
        print(f"  Stanza {st_idx}: {st['letter']} ({len(st['lines'])} lines)")
        print(f"    Line 1: {st['lines'][0]}")
