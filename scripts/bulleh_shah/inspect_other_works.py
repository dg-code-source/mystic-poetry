# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_OTHER_WORKS_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah", "raw_other_works")

for name in ['gandhan', 'dohre', 'siharfian']:
    path = os.path.join(RAW_OTHER_WORKS_DIR, f'{name}.html')
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    print(f'==============================')
    print(f'=== {name.upper()} ===')
    print(f'==============================')
    h2_idx = html.find('</h2>')
    snippet = html[h2_idx+5:h2_idx+2000] if h2_idx != -1 else html[:2000]
    # Remove script and style tags
    clean_snippet = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', snippet, flags=re.DOTALL)
    print(clean_snippet[:1500])
