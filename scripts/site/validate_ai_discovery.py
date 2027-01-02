#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate AI/crawler discovery artifacts in mystic-poetry (Step 5.1)."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = "https://dg-code-source.github.io/mystic-poetry/"
HTML_PAGES = ("index.html", "bhaj-govindam.html", "shuddhosi-buddhosi.html", "hanuman-chalisa.html")


def main() -> int:
    errors: list[str] = []

    # 1. Pure JSON checks
    for rel in ("data/site/catalog.json", "data/site/schema.json", "data/site/site_report.json"):
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"missing {rel}")
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: invalid JSON: {exc}")

    # 2. HTML <link> and JSON-LD checks
    for fn in HTML_PAGES:
        txt = (ROOT / fn).read_text(encoding="utf-8")
        for needle in (
            'rel="sitemap" type="application/xml" href="sitemap.xml"',
            'rel="alternate" type="text/plain" href="llms.txt"',
            'rel="alternate" type="application/json" href="data/site/catalog.json"',
        ):
            if needle not in txt:
                errors.append(f"{fn}: missing {needle}")
        m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', txt, re.S)
        if not m:
            errors.append(f"{fn}: missing JSON-LD block")
        else:
            try:
                json.loads(m.group(1))
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{fn}: invalid JSON-LD: {exc}")

    # 3. CITATION.cff presence
    if not (ROOT / "CITATION.cff").is_file():
        errors.append("missing CITATION.cff")

    # 4. llms.txt URL checks (no ?v= query strings; every local file target exists)
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for url in re.findall(r"https://dg-code-source\.github\.io/mystic-poetry/[^\s)\]>\"']+", llms):
        if "?v=" in url:
            errors.append(f"llms.txt URL contains cache-buster ?v=: {url}")
        rel = url[len(BASE_URL) :].rstrip(".,;")
        if rel and not (ROOT / rel).exists():
            errors.append(f"llms.txt broken local target: {rel}")

    # 5. Sitemap XML checks
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for sm in ("sitemap.xml", "sitemap-pages.xml", "sitemap-content.xml"):
        p = ROOT / sm
        if not p.is_file():
            errors.append(f"missing {sm}")
            continue
        try:
            tree = ET.parse(p)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{sm}: invalid XML: {exc}")
            continue
        if sm != "sitemap.xml":
            for node in tree.getroot().findall("s:url/s:loc", ns):
                u = (node.text or "").strip()
                if u.startswith(BASE_URL):
                    rel = u[len(BASE_URL) :]
                    if rel and not (ROOT / rel).is_file():
                        errors.append(f"{sm}: missing target {rel}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("AI discovery validation: PASS (JSON, HTML JSON-LD, CITATION.cff, llms.txt, sitemaps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
