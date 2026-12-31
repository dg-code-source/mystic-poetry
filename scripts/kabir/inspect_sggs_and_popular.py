import os
import re
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

# One-off cached-source inspection helper. It is read-only: it prefers the
# tracked cached HTML and never overwrites files under data/kabir/raw/html/.
pages = [
    "HindiShabadBhagatKabir.php",
    "HindiSalokBhagatKabir.php",
    "HindiDoheBhagatKabir.php",
    "HindiPadBhagatKabir.php"
]

base_url = "https://hindi-kavita.com/"

for page in pages:
    cache_path = os.path.join("data", "kabir", "raw", "html", f"{page}.html")
    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()
        source_note = f"cached {cache_path}"
    else:
        url = base_url + page
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                html = resp.read().decode('utf-8', errors='ignore')
            source_note = f"fetched {url} (not saved)"
        except Exception as e:
            print(f"\n=================== {page} ===================")
            print(f"Error {page}: {e}")
            continue

    print(f"\n=================== {page} ===================")
    print(f"Read {page} from {source_note} ({len(html)} chars)")

    # Minimal read-only tag/heading scan without mutating any files.
    headings = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', html, flags=re.I | re.S)
    print(f"Headings count: {len(headings)}")
    for raw_heading in headings[:5]:
        heading = re.sub(r'<[^>]+>', '', raw_heading).strip()
        print(f"  H: {heading}")

    text = re.sub(r'<[^>]+>', ' ', html)
    salok_matches = re.findall(r'॥(\d+)॥', text)
    if salok_matches:
        print(
            "Salok number markers found: "
            f"{len(salok_matches)}, max: {max(int(x) for x in salok_matches)}"
        )
