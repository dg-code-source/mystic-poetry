#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate and validate static sitemap files for Mystic Poetry Archive.

Writes:
  - sitemap-pages.xml   (canonical HTML pages)
  - sitemap-content.xml (static Markdown editions + key JSON discovery endpoints)
  - sitemap.xml         (sitemapindex linking both)

Usage:
    python3 scripts/site/build_sitemaps.py
    python3 scripts/site/build_sitemaps.py --check
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = "https://dg-code-source.github.io/mystic-poetry/"
HTML_PAGES = (
    ("", "weekly", "1.0"),
    ("bhaj-govindam.html", "monthly", "0.8"),
    ("shuddhosi-buddhosi.html", "monthly", "0.8"),
    ("hanuman-chalisa.html", "monthly", "0.8"),
)
STATIC_ENDPOINTS = (
    "llms.txt",
    "CITATION.cff",
    "data/site/catalog.json",
    "data/site/schema.json",
    "data/site/site_report.json",
)


def _discover_content_paths() -> list[str]:
    paths: list[str] = []
    for ep in STATIC_ENDPOINTS:
        if (ROOT / ep).is_file():
            paths.append(ep)
    for md in sorted((ROOT / "content").rglob("*.md")):
        rel = md.relative_to(ROOT).as_posix()
        if "/raw/" in rel:
            continue
        paths.append(rel)
    for mf in sorted((ROOT / "data" / "site" / "poets").glob("*/manifest.json")):
        paths.append(mf.relative_to(ROOT).as_posix())
    for sf in sorted((ROOT / "data" / "site" / "search").glob("*.json")):
        paths.append(sf.relative_to(ROOT).as_posix())
    return paths


def _render_urlset(entries: list[tuple[str, str, str, str]]) -> str:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, freq, prio in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{prio}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def _render_sitemapindex(items: list[tuple[str, str]]) -> str:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in items:
        lines.append("  <sitemap>")
        lines.append(f"    <loc>{escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </sitemap>")
    lines.append("</sitemapindex>")
    return "\n".join(lines) + "\n"


def build_outputs(lastmod: str) -> dict[str, str]:
    page_entries = [(BASE_URL + rel, lastmod, freq, prio) for rel, freq, prio in HTML_PAGES]
    content_entries = [(BASE_URL + rel, lastmod, "monthly", "0.7") for rel in _discover_content_paths()]
    return {
        "sitemap-pages.xml": _render_urlset(page_entries),
        "sitemap-content.xml": _render_urlset(content_entries),
        "sitemap.xml": _render_sitemapindex(
            [
                (BASE_URL + "sitemap-pages.xml", lastmod),
                (BASE_URL + "sitemap-content.xml", lastmod),
            ]
        ),
    }


def validate_xml_files(outputs: dict[str, str]) -> list[str]:
    errors: list[str] = []
    for name, xml_text in outputs.items():
        try:
            tree = ET.fromstring(xml_text)
        except ET.ParseError as exc:
            errors.append(f"{name}: invalid XML: {exc}")
            continue
        for loc_el in tree.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
            url = (loc_el.text or "").strip()
            if not url.startswith(BASE_URL):
                errors.append(f"{name}: unexpected base URL {url!r}")
                continue
            rel = url[len(BASE_URL) :]
            if rel and name != "sitemap.xml" and not (ROOT / rel).is_file():
                errors.append(f"{name}: missing target file {rel}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate existing sitemap files without writing")
    parser.add_argument("--lastmod", default="2027-01-02", help="ISO YYYY-MM-DD lastmod value")
    args = parser.parse_args()

    outputs = build_outputs(args.lastmod)
    errs = validate_xml_files(outputs)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.check:
        for name, expected in outputs.items():
            p = ROOT / name
            if not p.is_file():
                print(f"CHECK FAIL: missing {name}", file=sys.stderr)
                return 1
            if p.read_text(encoding="utf-8") != expected:
                print(f"CHECK FAIL: outdated {name}", file=sys.stderr)
                return 1
        print(f"Sitemaps check: PASS ({len(outputs)} files)")
        return 0

    for name, content in outputs.items():
        (ROOT / name).write_text(content, encoding="utf-8")
    cnt = outputs["sitemap-content.xml"].count("<loc>")
    print(f"Sitemaps written: PASS (4 HTML pages, {cnt} content/data URLs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
