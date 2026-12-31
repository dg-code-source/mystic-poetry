import os
import re
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

# One-off read-only landing-page inspection helper. It prefers the tracked
# cached HTML and never overwrites files under data/kabir/raw/html/.
cache_path = os.path.join("data", "kabir", "raw", "html", "BhaktKabir.html")
if os.path.exists(cache_path):
    with open(cache_path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    print(f"Reading cached {cache_path} ({len(html)} chars)")
else:
    url = 'https://hindi-kavita.com/BhaktKabir.php'
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'},
    )
    print(f"Fetching {url}...")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} chars (not saved)")
    except Exception as e:
        print(f"Error: {e}")
        raise SystemExit(1)

links = []
for href, text in re.findall(
    r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',
    html,
    flags=re.I | re.S,
):
    clean_text = re.sub(r'<[^>]+>', '', text).strip()
    if '.php' in href:
        links.append((href, clean_text))

print(f"\nFound {len(links)} links:")
for href, clean_text in links:
    print(f"  {href} -> {clean_text}")
