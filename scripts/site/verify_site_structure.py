#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify generated site data and app shell wiring for Mystic Poetry.

Checks:
* generated site data still matches ``build_site_data.py --check``;
* compact catalog and per-poet manifests agree on counts, genres and chunks;
* every collected work's composition TOC resolves to a real composition
  (the exact lookup used by ``assets/js/app.js``);
* ``index.html`` loads only the compact catalog + app shell (no eager corpus);
* required Phase 1 app routes/views and CSS hooks are present;
* crawler metadata is unrestricted, with valid ``sitemap.xml`` and
  ``llms.txt`` static content links.

Usage:
    python3 scripts/site/verify_site_structure.py
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from build_site_data import check_site_data  # noqa: E402

ROOT = HERE.parents[1]
CATALOG_PATH = ROOT / "data" / "site" / "catalog.js"
CATALOG_JSON_PATH = ROOT / "data" / "site" / "catalog.json"
INDEX_PATH = ROOT / "index.html"
APP_PATH = ROOT / "assets" / "js" / "app.js"
CSS_PATH = ROOT / "assets" / "css" / "style.css"
STOTRAM_CSS_PATH = ROOT / "assets" / "css" / "bhaj-govindam.css"
REPORT_PATH = ROOT / "data" / "site" / "site_report.json"

EXPECTED_COUNTS = {
    "poets": 7,
    "stotras": 3,
    "works": 2023,
    "compositions": 5426,
    "lines": 29703,
}
EXPECTED_SEARCH_SCOPES = ["all", "original", "gloss", "translation", "commentary"]
EXPECTED_STOTRA_VERSES = {
    "bhaj-govindam": 33,
    "shuddhosi-buddhosi": 8,
    "hanuman-chalisa": 43,
}
EXPECTED_SEARCH_TOTAL_ENTRIES = EXPECTED_COUNTS["compositions"] + sum(EXPECTED_STOTRA_VERSES.values())
STOTRA_IDS = tuple(EXPECTED_STOTRA_VERSES)
EXPECTED_KABIR = {"works": 563, "compositions": 1746, "lines": 7752}
EXPECTED_POET_WORKS = {
    "bulleh-shah": 351,
    "sant-ravidas": 208,
    "sheikh-farid": 134,
    "meerabai": 418,
    "sant-kabir": 563,
    "saami": 18,
    "sant-namdev": 331,
}
SHARDED_POETS = frozenset({"sant-namdev"})


def fail(problems: list[str], message: str) -> None:
    problems.append(message)


CRAWL_BASE_URL = "https://dg-code-source.github.io/mystic-poetry"
CRAWL_PAGES = tuple(sorted(path.name for path in ROOT.glob("*.html")))
CANONICAL_PAGES = ("index.html",) + tuple(name for name in CRAWL_PAGES if name != "index.html")
SITEMAP_PATH = ROOT / "sitemap.xml"
LLMS_PATH = ROOT / "llms.txt"


def verify_crawlability(problems: list[str]) -> None:
    """Verify clean crawler metadata, sitemap, and static llms.txt index."""
    restrictive = re.compile(
        r"\b(?:noindex|nofollow|nosnippet|noarchive|noimageindex|noai|notranslate|none)\b",
        re.I,
    )
    for name in CRAWL_PAGES:
        text = (ROOT / name).read_text(encoding="utf-8")
        for tag in re.findall(r"<meta\b[^>]*>", text, re.I):
            if re.search(r"name\s*=\s*['\"]?(?:robots|googlebot)\b", tag, re.I) and restrictive.search(tag):
                fail(problems, f"{name} contains restrictive robots meta: {tag}")
        if 'rel="alternate" type="text/plain" href="llms.txt"' not in text:
            fail(problems, f"{name} missing llms.txt alternate link")
        if 'rel="sitemap" type="application/xml" href="sitemap.xml"' not in text:
            fail(problems, f"{name} missing sitemap link")
        if 'rel="alternate" type="application/json" href="data/site/catalog.json"' not in text:
            fail(problems, f"{name} missing catalog.json alternate link")

    if not SITEMAP_PATH.is_file():
        fail(problems, "missing sitemap.xml")
    else:
        import xml.etree.ElementTree as ET

        try:
            tree = ET.parse(SITEMAP_PATH)
        except Exception as exc:  # noqa: BLE001
            fail(problems, f"sitemap.xml is not valid XML: {exc}")
        else:
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            root_el = tree.getroot()
            if root_el.tag.endswith("sitemapindex"):
                locs = []
                for sm_node in root_el.findall("s:sitemap/s:loc", ns):
                    sm_url = str(sm_node.text or "").strip()
                    prefix = f"{CRAWL_BASE_URL}/"
                    if not sm_url.startswith(prefix):
                        fail(problems, f"sitemap.xml unexpected child sitemap URL: {sm_url}")
                        continue
                    child_path = ROOT / sm_url[len(prefix) :]
                    if not child_path.is_file():
                        fail(problems, f"sitemap.xml missing child sitemap file: {child_path.name}")
                        continue
                    try:
                        child_tree = ET.parse(child_path)
                    except Exception as exc:  # noqa: BLE001
                        fail(problems, f"{child_path.name} is not valid XML: {exc}")
                        continue
                    locs.extend(
                        str(node.text).strip()
                        for node in child_tree.getroot().findall("s:url/s:loc", ns)
                        if node.text
                    )
            else:
                locs = [
                    str(node.text).strip()
                    for node in root_el.findall("s:url/s:loc", ns)
                    if node.text
                ]
            expected_urls = [f"{CRAWL_BASE_URL}/"] + [
                f"{CRAWL_BASE_URL}/{name}" for name in CANONICAL_PAGES[1:]
            ]
            for url in expected_urls:
                if url not in locs:
                    fail(problems, f"sitemap.xml missing canonical URL: {url}")

    if not LLMS_PATH.is_file():
        fail(problems, "missing llms.txt")
    else:
        text = LLMS_PATH.read_text(encoding="utf-8")
        if f"{CRAWL_BASE_URL}/" not in text:
            fail(problems, "llms.txt missing canonical site URL")
        urls = re.findall(
            r"https://dg-code-source\.github\.io/mystic-poetry/[^\s)\]>\"']+", text
        )
        linked_paths: set[str] = set()
        for url in urls:
            rel = url[len(CRAWL_BASE_URL) + 1 :].split("#", 1)[0].split("?", 1)[0]
            if not rel:
                continue
            if not (ROOT / rel).exists():
                fail(problems, f"llms.txt links missing path: {rel}")
            linked_paths.add(rel)
        for name in CANONICAL_PAGES[1:]:
            if name not in linked_paths:
                fail(problems, f"llms.txt missing canonical page: {name}")
        for md in sorted((ROOT / "content").glob("*/*_Trilingual.md")):
            rel = md.relative_to(ROOT).as_posix()
            if rel not in linked_paths:
                fail(problems, f"llms.txt missing Markdown edition: {rel}")
        for manifest in sorted((ROOT / "data" / "site" / "poets").glob("*/manifest.json")):
            rel = manifest.relative_to(ROOT).as_posix()
            if rel not in linked_paths:
                fail(problems, f"llms.txt missing poet manifest: {rel}")
        for index in sorted((ROOT / "data" / "site" / "search").glob("*.json")):
            rel = index.relative_to(ROOT).as_posix()
            if rel not in linked_paths:
                fail(problems, f"llms.txt missing search index: {rel}")
        sample_work = "data/site/poets/sant-kabir/works/kabir_shabad_1.json"
        if sample_work not in linked_paths:
            fail(problems, "llms.txt missing sample per-work JSON link")


def parse_catalog() -> dict[str, Any]:
    text = CATALOG_PATH.read_text(encoding="utf-8")
    match = re.search(r"window\.MYSTIC_SITE_CATALOG\s*=\s*(\{.*\})\s*;\s*$", text, re.S)
    if not match:
        raise ValueError("catalog.js does not contain window.MYSTIC_SITE_CATALOG assignment")
    return json.loads(match.group(1))


def load_chunk(item: dict[str, Any]) -> dict[str, Any]:
    url = str(item.get("chunk") or "")
    path = ROOT / url.split("?", 1)[0]
    text = path.read_text(encoding="utf-8")
    if item.get("chunk_type") == "js" or path.suffix == ".js":
        marker = f'window.SAAMI_DATA["{item["uid"]}"]'
        start = text.index(marker)
        payload = text[text.index("=", start) + 1 :].strip()
        if payload.endswith(";"):
            payload = payload[:-1]
        return json.loads(payload)
    return json.loads(text)


def verify_toc(poet_id: str, item: dict[str, Any], toc: list[dict[str, Any]]) -> list[str]:
    problems: list[str] = []
    try:
        record = load_chunk(item)
    except Exception as exc:  # noqa: BLE001 - report any chunk parse error
        return [f"{poet_id}:{item.get('uid')}: cannot read chunk: {exc}"]

    if poet_id == "saami":
        cards = record.get("sloka_cards") or []
        if len(cards) != len(toc):
            problems.append(f"{poet_id}:{item['uid']}: TOC length {len(toc)} != saami cards {len(cards)}")
        for index, entry in enumerate(toc, 1):
            if int(entry.get("index", -1)) != index:
                problems.append(f"{poet_id}:{item['uid']}: non-contiguous TOC index {entry.get('index')}")
                continue
            if index > len(cards):
                problems.append(f"{poet_id}:{item['uid']}: TOC entry {index} has no sloka card")
                continue
            # The app selects sloka cards by 1-based TOC position.
            card = cards[index - 1]
            card_lines = card.get("line_indices") or []
            if len(card_lines) != int(entry.get("line_count", -1)):
                problems.append(f"{poet_id}:{item['uid']}: sloka {index} line count mismatch")
            expected_title = f"श्लोक {card.get('sloka_num')}"
            if str(entry.get("title")) != expected_title:
                problems.append(f"{poet_id}:{item['uid']}: sloka {index} title mismatch")
        return problems

    comps = record.get("compositions") or []
    if len(comps) != len(toc):
        problems.append(f"{poet_id}:{item['uid']}: TOC length {len(toc)} != compositions {len(comps)}")
    for index, entry in enumerate(toc, 1):
        if int(entry.get("index", -1)) != index:
            problems.append(f"{poet_id}:{item['uid']}: non-contiguous TOC index {entry.get('index')}")
            continue
        if index > len(comps):
            problems.append(f"{poet_id}:{item['uid']}: TOC entry {index} has no composition")
            continue
        # The app selects compositions by 1-based TOC position (source order
        # values may be non-contiguous across sections).
        comp = comps[index - 1]
        comp_lines = comp.get("lines") or []
        if len(comp_lines) != int(entry.get("line_count", -1)):
            problems.append(f"{poet_id}:{item['uid']}: composition {index} line count mismatch")
        expected_title = str(comp.get("title") or f"रचना {index}")
        if str(entry.get("title")) != expected_title:
            problems.append(f"{poet_id}:{item['uid']}: composition {index} title mismatch")
    return problems


def verify_directory_ref(
    poet_id: str,
    label: str,
    ref: Any,
    manifest_by_uid: dict[str, dict[str, Any]],
    problems: list[str],
) -> dict[str, Any] | None:
    if not isinstance(ref, dict):
        fail(problems, f"{poet_id}: {label} is not an object")
        return None
    uid = ref.get("uid")
    item = manifest_by_uid.get(str(uid))
    if item is None:
        fail(problems, f"{poet_id}: {label} references unknown uid {uid!r}")
        return None
    for key in ("genre", "id", "title"):
        if ref.get(key) != item.get(key):
            fail(problems, f"{poet_id}: {label} {key} disagrees with manifest ({ref.get(key)!r} != {item.get(key)!r})")
    if str(ref.get("first_line") or "") != str(item.get("first_line") or ""):
        fail(problems, f"{poet_id}: {label} first_line disagrees with manifest")
    if ref.get("genre_label") != item.get("genre_label"):
        fail(problems, f"{poet_id}: {label} genre_label disagrees with manifest")
    toc = item.get("composition_toc") or []
    is_collection = len(toc) > 1
    if bool(ref.get("is_collection")) != is_collection:
        fail(problems, f"{poet_id}: {label} is_collection disagrees with manifest TOC")
    comp_index = ref.get("comp_index")
    if is_collection:
        expected_index = toc[0].get("index") if toc else None
        if comp_index != expected_index:
            fail(problems, f"{poet_id}: {label} comp_index {comp_index!r} != first TOC index {expected_index!r}")
    elif comp_index not in (None, 0):
        fail(problems, f"{poet_id}: {label} has comp_index on non-collection work")
    return item


def main() -> int:
    problems: list[str] = []

    ok, data_problems = check_site_data()
    if not ok:
        problems.extend(f"site data: {p}" for p in data_problems)

    try:
        catalog = parse_catalog()
    except Exception as exc:  # noqa: BLE001
        print(f"Site structure check: FAIL\n  - catalog parse: {exc}")
        return 1

    counts = catalog.get("counts") or {}
    for key, expected in EXPECTED_COUNTS.items():
        if int(counts.get(key, -1)) != expected:
            fail(problems, f"catalog count {key}={counts.get(key)} != {expected}")

    report: dict[str, Any] = {}
    if not REPORT_PATH.is_file():
        fail(problems, "missing data/site/site_report.json")
    else:
        try:
            report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            fail(problems, f"cannot parse site_report.json: {exc}")
        if report:
            report_counts = report.get("counts") or {}
            for key, expected in EXPECTED_COUNTS.items():
                if int(report_counts.get(key, -1)) != expected:
                    fail(problems, f"report count {key}={report_counts.get(key)} != {expected}")
            if report.get("catalog_version") != catalog.get("version"):
                fail(problems, "report catalog_version disagrees with catalog version")
            actual_sha = hashlib.sha256(CATALOG_PATH.read_bytes()).hexdigest()
            if report.get("catalog_sha256") != actual_sha:
                fail(problems, "report catalog_sha256 disagrees with catalog.js bytes")
            checks = report.get("checks") or {}
            if not checks or not all(bool(v) for v in checks.values()):
                fail(problems, f"report checks not all true: {checks}")
            report_kabir = report.get("kabir") or {}
            for key, expected in EXPECTED_KABIR.items():
                if int(report_kabir.get(key, -1)) != expected:
                    fail(problems, f"report kabir {key}={report_kabir.get(key)} != {expected}")

    namdev_scripts = str(ROOT / "scripts" / "namdev")
    if namdev_scripts not in sys.path:
        sys.path.insert(0, namdev_scripts)
    import shard_contract  # noqa: E402

    catalog_bytes = CATALOG_PATH.read_bytes()
    if len(catalog_bytes) > shard_contract.BUDGET_CATALOG_BYTES:
        fail(
            problems,
            f"catalog.js size {len(catalog_bytes)} exceeds budget {shard_contract.BUDGET_CATALOG_BYTES}",
        )
    if not CATALOG_JSON_PATH.is_file():
        fail(problems, "missing data/site/catalog.json")
    else:
        try:
            catalog_json = json.loads(CATALOG_JSON_PATH.read_text(encoding="utf-8"))
            if catalog_json != catalog:
                fail(problems, "data/site/catalog.json disagrees with data/site/catalog.js")
        except Exception as exc:  # noqa: BLE001
            fail(problems, f"cannot parse data/site/catalog.json: {exc}")

    poets = catalog.get("poets") or []
    if len(poets) != EXPECTED_COUNTS["poets"]:
        fail(problems, f"catalog poets={len(poets)} != {EXPECTED_COUNTS['poets']}")

    search_meta = catalog.get("search")
    if not isinstance(search_meta, dict):
        fail(problems, "catalog missing generated search index metadata")
        search_meta = {}
    if search_meta:
        if int(search_meta.get("schema_version", -1)) != 1:
            fail(problems, f"search schema_version changed: {search_meta.get('schema_version')!r}")
        if search_meta.get("scopes") != EXPECTED_SEARCH_SCOPES:
            fail(problems, f"search scopes disagree: {search_meta.get('scopes')!r}")
    search_catalog_poets = search_meta.get("poets") or {}
    if set(search_catalog_poets) != set(EXPECTED_POET_WORKS):
        fail(problems, f"search catalog poets disagree: {sorted(search_catalog_poets)}")
    search_report = report.get("search") if isinstance(report.get("search"), dict) else {}
    if report and not search_report:
        fail(problems, "site_report.json missing search metadata")
    if search_report:
        if int(search_report.get("schema_version", -1)) != 1:
            fail(problems, "report search schema_version mismatch")
        if search_report.get("scopes") != EXPECTED_SEARCH_SCOPES:
            fail(problems, "report search scopes mismatch")
        if int(search_report.get("total_entries", -1)) != EXPECTED_SEARCH_TOTAL_ENTRIES:
            fail(
                problems,
                f"report search total_entries={search_report.get('total_entries')} != {EXPECTED_SEARCH_TOTAL_ENTRIES}",
            )
        if int(search_report.get("total_poet_entries", -1)) != EXPECTED_COUNTS["compositions"]:
            fail(problems, "report search total_poet_entries mismatch")
        if int(search_report.get("total_stotra_entries", -1)) != sum(EXPECTED_STOTRA_VERSES.values()):
            fail(problems, "report search total_stotra_entries mismatch")
    search_report_poets = search_report.get("poets") if isinstance(search_report.get("poets"), dict) else {}
    search_bytes_total = 0
    search_entries_total = 0

    total_comps = 0
    total_lines = 0
    total_works = 0
    collection_entries_checked = 0
    for poet in poets:
        poet_id = str(poet.get("id", ""))
        if poet_id not in EXPECTED_POET_WORKS:
            fail(problems, f"unexpected poet id {poet_id!r}")
            continue
        manifest_url = str(poet.get("manifest_url") or "")
        manifest_path = ROOT / manifest_url.split("?", 1)[0]
        if not manifest_path.is_file():
            fail(problems, f"{poet_id}: missing manifest {manifest_path}")
            continue
        manifest_raw_bytes = manifest_path.read_bytes()
        manifest_doc = json.loads(manifest_raw_bytes.decode("utf-8"))
        try:
            manifest_kind = shard_contract.detect_manifest_kind(manifest_doc)
        except shard_contract.ShardContractError as exc:
            fail(problems, f"{poet_id}: {exc}")
            continue
        is_sharded_poet = poet_id in SHARDED_POETS
        manifest_shards_docs: dict[str, Any] = {}
        if is_sharded_poet:
            if manifest_kind != "sharded":
                fail(problems, f"{poet_id}: expected sharded manifest index, got {manifest_kind}")
                continue
            if poet.get("manifest_sharded") is not True:
                fail(problems, f"{poet_id}: catalog manifest_sharded must be true")
            manifest = []
            for smeta in manifest_doc.get("shards") or []:
                sid = str(smeta.get("id") or "")
                s_url = str(smeta.get("url") or "")
                s_path = ROOT / s_url.split("?", 1)[0]
                if not s_path.is_file():
                    fail(problems, f"{poet_id}: missing manifest shard file {s_path}")
                    continue
                s_raw = s_path.read_bytes()
                s_sha = hashlib.sha256(s_raw).hexdigest()
                if s_sha != smeta.get("sha256") or len(s_raw) != smeta.get("bytes"):
                    fail(problems, f"{poet_id}: manifest shard {sid} byte/sha256 mismatch")
                if f"?v={s_sha[:12]}" not in s_url or smeta.get("version") != s_sha[:12]:
                    fail(problems, f"{poet_id}: manifest shard {sid} version URL mismatch")
                s_doc = json.loads(s_raw.decode("utf-8"))
                manifest_shards_docs[sid] = s_doc
                if isinstance(s_doc, list):
                    manifest.extend(s_doc)
        else:
            if manifest_kind != "flat":
                fail(problems, f"{poet_id}: legacy poet must keep flat array manifest")
                continue
            if poet.get("manifest_sharded") is True:
                fail(problems, f"{poet_id}: legacy poet must not set manifest_sharded=true")
            manifest = manifest_doc
        if len(manifest) != EXPECTED_POET_WORKS[poet_id]:
            fail(problems, f"{poet_id}: manifest works={len(manifest)} != {EXPECTED_POET_WORKS[poet_id]}")

        uids = [item.get("uid") for item in manifest]
        if len(set(uids)) != len(uids):
            fail(problems, f"{poet_id}: duplicate manifest uid")
        manifest_by_uid = {str(item.get("uid")): item for item in manifest}

        directory = poet.get("directory")
        if not isinstance(directory, dict):
            fail(problems, f"{poet_id}: catalog poet missing generated directory metadata")
            directory = {}
        else:
            for key in (
                "genres",
                "landing_groups",
                "scope_groups",
                "attributions",
                "supplemental_work_count",
                "start_reading",
                "featured",
            ):
                if key not in directory:
                    fail(problems, f"{poet_id}: directory missing key {key}")

            # Per-work group metadata must exist and match directory genre groups.
            for item in manifest:
                uid = item.get("uid")
                if not item.get("group_id") or not item.get("group_label"):
                    fail(problems, f"{poet_id}:{uid}: missing generated group metadata")
                if not isinstance(item.get("group_order"), int) or item.get("group_order") < 1:
                    fail(problems, f"{poet_id}:{uid}: invalid group_order")
                scope = str(item.get("scope") or "")
                if (scope and scope != "canonical_core") or item.get("supplemental"):
                    if not item.get("scope_label"):
                        fail(problems, f"{poet_id}:{uid}: missing scope_label for scope/supplemental")
                if item.get("attribution_author") and not item.get("attribution_label"):
                    fail(problems, f"{poet_id}:{uid}: missing attribution_label")

            dir_genres = directory.get("genres") or []
            catalog_genre_ids = [str(g.get("id")) for g in (poet.get("genres") or [])]
            if [str(g.get("id")) for g in dir_genres] != catalog_genre_ids:
                fail(problems, f"{poet_id}: directory genre order/ids disagree with catalog genres")
            dir_by_genre = {str(g.get("id")): g for g in dir_genres}
            for gid in catalog_genre_ids:
                g = dir_by_genre.get(gid)
                if not g:
                    fail(problems, f"{poet_id}: directory missing genre {gid}")
                    continue
                items = [item for item in manifest if str(item.get("genre")) == gid]
                if int(g.get("count", -1)) != len(items):
                    fail(problems, f"{poet_id}:{gid}: directory count {g.get('count')} != manifest {len(items)}")
                if int(g.get("composition_count", -1)) != sum(int(i.get("composition_count", 1)) for i in items):
                    fail(problems, f"{poet_id}:{gid}: directory composition_count mismatch")
                if int(g.get("line_count", -1)) != sum(int(i.get("line_count", 0)) for i in items):
                    fail(problems, f"{poet_id}:{gid}: directory line_count mismatch")
                computed_groups: dict[str, dict[str, Any]] = {}
                for item in items:
                    key = str(item.get("group_id"))
                    if key not in computed_groups:
                        computed_groups[key] = {
                            "id": key,
                            "label": str(item.get("group_label")),
                            "order": int(item.get("group_order", 1)),
                            "count": 0,
                            "composition_count": 0,
                            "first_id": int(item.get("id") or 0),
                            "last_id": int(item.get("id") or 0),
                        }
                    group = computed_groups[key]
                    wid = int(item.get("id") or 0)
                    group["count"] += 1
                    group["composition_count"] += int(item.get("composition_count", 1))
                    group["first_id"] = min(group["first_id"], wid)
                    group["last_id"] = max(group["last_id"], wid)
                expected_groups = sorted(
                    computed_groups.values(),
                    key=lambda entry: (entry["order"], entry["first_id"], entry["id"]),
                )
                if g.get("groups") != expected_groups:
                    fail(problems, f"{poet_id}:{gid}: directory groups disagree with manifest group metadata")
                if not g.get("description"):
                    fail(problems, f"{poet_id}:{gid}: missing directory description")

            # Scope groups and supplemental count.
            computed_scopes: dict[str, dict[str, int]] = {}
            supplemental_count = 0
            for item in manifest:
                if item.get("supplemental"):
                    supplemental_count += 1
                scope = str(item.get("scope") or "")
                if not scope and item.get("supplemental"):
                    scope = "supplemental"
                if not scope:
                    continue
                entry = computed_scopes.setdefault(scope, {"count": 0, "composition_count": 0, "line_count": 0})
                entry["count"] += 1
                entry["composition_count"] += int(item.get("composition_count", 1))
                entry["line_count"] += int(item.get("line_count", 0))
            scope_groups = directory.get("scope_groups") or []
            if sorted(str(s.get("id")) for s in scope_groups) != sorted(computed_scopes.keys()):
                fail(problems, f"{poet_id}: directory scope_groups disagree with manifest scopes")
            for sg in scope_groups:
                sid = str(sg.get("id"))
                if not sg.get("label"):
                    fail(problems, f"{poet_id}: scope {sid} missing label")
                expected = computed_scopes.get(sid)
                if expected:
                    for key in ("count", "composition_count", "line_count"):
                        if int(sg.get(key, -1)) != expected[key]:
                            fail(problems, f"{poet_id}: scope {sid} {key} mismatch")
            if int(directory.get("supplemental_work_count", -1)) != supplemental_count:
                fail(problems, f"{poet_id}: supplemental_work_count mismatch")

            # Attributions.
            attr_order: list[str] = []
            attr_counts: dict[str, int] = {}
            for item in manifest:
                raw = item.get("attribution_author")
                if not raw:
                    continue
                key = str(raw)
                if key not in attr_counts:
                    attr_order.append(key)
                    attr_counts[key] = 0
                attr_counts[key] += 1
            attributions = directory.get("attributions") or []
            if [(str(a.get("author")), int(a.get("count", -1))) for a in attributions] != [
                (key, attr_counts[key]) for key in attr_order
            ]:
                fail(problems, f"{poet_id}: directory attributions disagree with manifest attribution_author")
            for attr in attributions:
                if not attr.get("label"):
                    fail(problems, f"{poet_id}: attribution {attr.get('author')} missing label")

            # Landing groups (Saami part grouping).
            landing_groups = directory.get("landing_groups") or []
            seen_landing_genres: list[str] = []
            for lg in landing_groups:
                if not lg.get("id") or not lg.get("label"):
                    fail(problems, f"{poet_id}: landing group missing id/label")
                ids = lg.get("genre_ids") or []
                if not ids:
                    fail(problems, f"{poet_id}: landing group {lg.get('id')} has no genres")
                if int(lg.get("count", -1)) != len(ids):
                    fail(problems, f"{poet_id}: landing group {lg.get('id')} count mismatch")
                for gid in ids:
                    if gid not in catalog_genre_ids:
                        fail(problems, f"{poet_id}: landing group references unknown genre {gid}")
                    if gid in seen_landing_genres:
                        fail(problems, f"{poet_id}: genre {gid} appears in multiple landing groups")
                    seen_landing_genres.append(gid)
            if landing_groups and set(seen_landing_genres) != set(catalog_genre_ids):
                fail(problems, f"{poet_id}: landing_groups do not cover all genres")
            if poet_id == "saami":
                got = [(str(lg.get("id")), len(lg.get("genre_ids") or [])) for lg in landing_groups]
                if got != [("part-1", 10), ("part-2", 7), ("other", 1)]:
                    fail(problems, f"saami: landing group layout changed: {got}")

            # Start-reading and featured refs.
            start_ref = verify_directory_ref(
                poet_id, "start_reading", directory.get("start_reading"), manifest_by_uid, problems
            )
            featured = directory.get("featured") or []
            if len(featured) != 4:
                fail(problems, f"{poet_id}: expected 4 featured refs, got {len(featured)}")
            featured_uids = []
            for idx, ref in enumerate(featured):
                item = verify_directory_ref(
                    poet_id, f"featured[{idx}]", ref, manifest_by_uid, problems
                )
                if item:
                    featured_uids.append(str(item.get("uid")))
            if len(set(featured_uids)) != len(featured_uids):
                fail(problems, f"{poet_id}: duplicate featured refs")
            if start_ref is not None and poet_id in ("bulleh-shah", "sant-ravidas", "sheikh-farid", "meerabai", "sant-kabir"):
                if not featured_uids or str(start_ref.get("uid")) != str(directory["featured"][0].get("uid")):
                    fail(problems, f"{poet_id}: first featured ref should be the start-reading work")

            # Frozen Phase 2 metadata expectations.
            if poet_id == "sant-kabir":
                kabir_scopes = [(str(s.get("id")), int(s.get("count", -1))) for s in scope_groups]
                if kabir_scopes != [
                    ("canonical_core", 476),
                    ("parishisht_unique", 1),
                    ("supplemental_sggs_appendix", 2),
                    ("supplemental_popular", 84),
                ]:
                    fail(problems, f"sant-kabir: scope group counts changed: {kabir_scopes}")
                if supplemental_count != 87:
                    fail(problems, f"sant-kabir: supplemental_work_count changed: {supplemental_count}")
                kabir_attrs = [(str(a.get("author")), int(a.get("count", -1))) for a in attributions]
                if kabir_attrs != [("Nama", 2), ("Guru Amar Das (Mahalla 3)", 1), ("Ravidas", 1)]:
                    fail(problems, f"sant-kabir: attribution counts changed: {kabir_attrs}")

            # Build report parity.
            rp = (report.get("poets") or {}).get(poet_id)
            if report and not isinstance(rp, dict):
                fail(problems, f"{poet_id}: missing report entry")
            elif isinstance(rp, dict):
                if int(rp.get("directory_groups", -1)) != sum(len(g.get("groups") or []) for g in dir_genres):
                    fail(problems, f"{poet_id}: report directory_groups mismatch")
                if int(rp.get("landing_featured", -1)) != len(featured):
                    fail(problems, f"{poet_id}: report landing_featured mismatch")

        genres = {str(g.get("id")): int(g.get("count", -1)) for g in (poet.get("genres") or [])}
        manifest_genres = Counter(str(item.get("genre")) for item in manifest)
        if dict(manifest_genres) != genres:
            fail(problems, f"{poet_id}: manifest genre counts disagree with catalog")

        poet_comps = 0
        poet_lines = 0
        for item in manifest:
            uid = item.get("uid")
            chunk_url = str(item.get("chunk") or "")
            chunk_path = ROOT / chunk_url.split("?", 1)[0]
            if not chunk_url or not chunk_path.is_file():
                fail(problems, f"{poet_id}:{uid}: missing chunk {chunk_url!r}")
                continue
            if not item.get("chunk_type"):
                fail(problems, f"{poet_id}:{uid}: missing chunk_type")
            poet_comps += int(item.get("composition_count", 0))
            poet_lines += int(item.get("line_count", 0))

            toc = item.get("composition_toc") or []
            if len(toc) > 1:
                toc_problems = verify_toc(poet_id, item, toc)
                problems.extend(toc_problems)
                collection_entries_checked += len(toc)

        total_works += len(manifest)
        total_comps += poet_comps
        total_lines += poet_lines

        # Phase 4 full-text search index for this poet.
        search_poet_meta = search_catalog_poets.get(poet_id)
        if not isinstance(search_poet_meta, dict):
            fail(problems, f"{poet_id}: missing catalog search index metadata")
        else:
            search_url = str(search_poet_meta.get("url") or "")
            search_version = str(search_poet_meta.get("version") or "")
            search_path = ROOT / search_url.split("?", 1)[0]
            search_catalog_entries = int(search_poet_meta.get("entries", -1))
            search_catalog_works = int(search_poet_meta.get("works", -1))
            if search_catalog_entries != poet_comps:
                fail(problems, f"{poet_id}: search entries={search_catalog_entries} != compositions={poet_comps}")
            if search_catalog_works != len(manifest):
                fail(problems, f"{poet_id}: search works={search_catalog_works} != manifest={len(manifest)}")
            if not search_path.is_file():
                fail(problems, f"{poet_id}: missing search index file {search_path}")
            else:
                search_raw = search_path.read_bytes()
                search_sha = hashlib.sha256(search_raw).hexdigest()
                search_bytes_total += len(search_raw)
                if len(search_version) != 12 or not search_sha.startswith(search_version):
                    fail(problems, f"{poet_id}: search version/hash mismatch")
                if f"?v={search_version}" not in search_url:
                    fail(problems, f"{poet_id}: search URL missing version query")
                try:
                    search_doc = json.loads(search_raw.decode("utf-8"))
                except Exception as exc:  # noqa: BLE001
                    fail(problems, f"{poet_id}: cannot parse search index: {exc}")
                    search_doc = {}
                if isinstance(search_doc, dict):
                    try:
                        search_kind = shard_contract.detect_search_kind(search_doc)
                    except shard_contract.ShardContractError as exc:
                        fail(problems, f"{poet_id}: {exc}")
                        search_kind = ""
                    if is_sharded_poet:
                        if search_kind != "sharded":
                            fail(problems, f"{poet_id}: expected sharded search index, got {search_kind}")
                        if search_poet_meta.get("sharded") is not True:
                            fail(problems, f"{poet_id}: catalog search sharded must be true")
                        search_shards_docs: dict[str, Any] = {}
                        work_chunks_loaded: dict[str, Any] = {}
                        shard_entries_all: list[Any] = []
                        shard_bytes_sum = 0
                        for smeta in search_doc.get("shards") or []:
                            sid = str(smeta.get("id") or "")
                            ss_url = str(smeta.get("url") or "")
                            ss_path = ROOT / ss_url.split("?", 1)[0]
                            if not ss_path.is_file():
                                fail(problems, f"{poet_id}: missing search shard file {ss_path}")
                                continue
                            ss_raw = ss_path.read_bytes()
                            ss_sha = hashlib.sha256(ss_raw).hexdigest()
                            shard_bytes_sum += len(ss_raw)
                            if ss_sha != smeta.get("sha256") or len(ss_raw) != smeta.get("bytes"):
                                fail(problems, f"{poet_id}: search shard {sid} byte/sha256 mismatch")
                            if f"?v={ss_sha[:12]}" not in ss_url or smeta.get("version") != ss_sha[:12]:
                                fail(problems, f"{poet_id}: search shard {sid} version URL mismatch")
                            ss_doc = json.loads(ss_raw.decode("utf-8"))
                            search_shards_docs[sid] = ss_doc
                            if isinstance(ss_doc, dict) and isinstance(ss_doc.get("entries"), list):
                                shard_entries_all.extend(ss_doc["entries"])
                        search_bytes_total += shard_bytes_sum
                        search_entries_total += len(shard_entries_all)
                        for item in manifest:
                            uid = str(item["uid"])
                            c_path = ROOT / str(item["chunk"]).split("?", 1)[0]
                            if c_path.is_file():
                                c_raw = c_path.read_bytes()
                                if len(c_raw) > shard_contract.BUDGET_WORK_CHUNK_BYTES:
                                    fail(problems, f"{poet_id}:{uid}: work chunk exceeds budget")
                                work_chunks_loaded[uid] = json.loads(c_raw.decode("utf-8"))
                        bundle_errs = shard_contract.validate_sharded_bundle(
                            manifest_index=manifest_doc,
                            manifest_shards=manifest_shards_docs,
                            search_index=search_doc,
                            search_shards=search_shards_docs,
                            work_chunks=work_chunks_loaded,
                            catalog_poet_entry=poet,
                            catalog_search_entry=search_poet_meta,
                            poet_id=poet_id,
                        )
                        for b_err in bundle_errs:
                            fail(problems, f"{poet_id}: shard contract: {b_err}")
                        report_search_poet = search_report_poets.get(poet_id)
                        if not isinstance(report_search_poet, dict):
                            fail(problems, f"{poet_id}: missing report search metadata")
                        else:
                            for key, expected in (
                                ("url", search_url),
                                ("version", search_version),
                                ("entries", search_catalog_entries),
                                ("works", search_catalog_works),
                                ("bytes", len(search_raw) + shard_bytes_sum),
                                ("sha256", search_sha),
                                ("sharded", True),
                            ):
                                if report_search_poet.get(key) != expected:
                                    fail(
                                        problems,
                                        f"{poet_id}: report search {key}={report_search_poet.get(key)!r} != {expected!r}",
                                    )
                    else:
                        if search_kind != "flat":
                            fail(problems, f"{poet_id}: legacy poet must keep flat poet_search_index")
                        if search_poet_meta.get("sharded") is True:
                            fail(problems, f"{poet_id}: legacy poet search must not set sharded=true")
                        if search_doc.get("poet") != poet_id:
                            fail(problems, f"{poet_id}: search index poet field mismatch")
                        if int((search_doc.get("schema_version") or -1)) != 1:
                            fail(problems, f"{poet_id}: search index schema_version mismatch")
                        entries = search_doc.get("entries")
                        if not isinstance(entries, list):
                            fail(problems, f"{poet_id}: search index entries not a list")
                            entries = []
                        if len(entries) != poet_comps:
                            fail(problems, f"{poet_id}: search index length={len(entries)} != compositions={poet_comps}")
                        by_uid: dict[str, list[Any]] = {}
                        for entry in entries:
                            if not isinstance(entry, dict):
                                fail(problems, f"{poet_id}: search index has non-object entry")
                                continue
                            uid = str(entry.get("uid") or "")
                            item = manifest_by_uid.get(uid)
                            if item is None:
                                fail(problems, f"{poet_id}: search entry unknown uid {uid!r}")
                                continue
                            if str(entry.get("genre")) != str(item.get("genre")):
                                fail(problems, f"{poet_id}:{uid}: search entry genre mismatch")
                            if not isinstance(entry.get("original"), str) or not entry["original"].strip():
                                fail(problems, f"{poet_id}:{uid}: search entry missing original text")
                            for field in ("gloss", "translation", "commentary"):
                                if field in entry and not isinstance(entry.get(field), str):
                                    fail(problems, f"{poet_id}:{uid}: search field {field} is not a string")
                            by_uid.setdefault(uid, []).append(entry.get("comp"))
                        if set(by_uid) != set(manifest_by_uid):
                            fail(problems, f"{poet_id}: search entries do not cover manifest works")
                        for uid, comps in by_uid.items():
                            item = manifest_by_uid.get(uid)
                            if item is None:
                                continue
                            expected_comps = int(item.get("composition_count", 1))
                            if expected_comps > 1:
                                if sorted(c for c in comps if isinstance(c, int)) != list(range(1, expected_comps + 1)):
                                    fail(problems, f"{poet_id}:{uid}: non-contiguous search composition indices")
                            elif any(c is not None for c in comps):
                                fail(problems, f"{poet_id}:{uid}: single-composition search entry sets comp")
                        counts = search_doc.get("counts") or {}
                        if int(counts.get("entries", -1)) != len(entries):
                            fail(problems, f"{poet_id}: search index internal entries count mismatch")
                        if int(counts.get("works", -1)) != len(by_uid):
                            fail(problems, f"{poet_id}: search index internal works count mismatch")
                        search_entries_total += len(entries)
                        report_search_poet = search_report_poets.get(poet_id)
                        if not isinstance(report_search_poet, dict):
                            fail(problems, f"{poet_id}: missing report search metadata")
                        else:
                            for key, expected in (
                                ("url", search_url),
                                ("version", search_version),
                                ("entries", search_catalog_entries),
                                ("works", search_catalog_works),
                                ("bytes", len(search_raw)),
                                ("sha256", search_sha),
                            ):
                                if report_search_poet.get(key) != expected:
                                    fail(
                                        problems,
                                        f"{poet_id}: report search {key}={report_search_poet.get(key)!r} != {expected!r}",
                                    )

        if poet_comps != int(poet.get("composition_total", -1)):
            fail(problems, f"{poet_id}: composition_total mismatch")
        if poet_lines != int(poet.get("line_total", -1)):
            fail(problems, f"{poet_id}: line_total mismatch")
        if poet_id == "sant-kabir":
            if (len(manifest), poet_comps, poet_lines) != (
                EXPECTED_KABIR["works"],
                EXPECTED_KABIR["compositions"],
                EXPECTED_KABIR["lines"],
            ):
                fail(problems, "Kabir canonical work/composition/line totals changed")

    if total_works != EXPECTED_COUNTS["works"]:
        fail(problems, f"summed works={total_works} != {EXPECTED_COUNTS['works']}")
    if total_comps != EXPECTED_COUNTS["compositions"]:
        fail(problems, f"summed compositions={total_comps} != {EXPECTED_COUNTS['compositions']}")
    if total_lines != EXPECTED_COUNTS["lines"]:
        fail(problems, f"summed lines={total_lines} != {EXPECTED_COUNTS['lines']}")

    stotra_pages: dict[str, str] = {}
    for stotra in catalog.get("stotras") or []:
        url = str(stotra.get("url") or "")
        stotra_path = ROOT / url
        if not stotra_path.is_file():
            fail(problems, f"stotra page missing: {url}")
        else:
            stotra_pages[str(stotra.get("id") or "")] = stotra_path.read_text(encoding="utf-8")

    # Phase 4 stotra search index metadata/content.
    search_stotras_meta = search_meta.get("stotras") if isinstance(search_meta.get("stotras"), dict) else {}
    stotra_search_url = str(search_stotras_meta.get("url") or "")
    stotra_search_version = str(search_stotras_meta.get("version") or "")
    stotra_search_path = ROOT / stotra_search_url.split("?", 1)[0]
    if not search_stotras_meta:
        fail(problems, "catalog missing stotra search index metadata")
    elif not stotra_search_path.is_file():
        fail(problems, f"missing stotra search index file {stotra_search_path}")
    else:
        stotra_search_raw = stotra_search_path.read_bytes()
        stotra_search_sha = hashlib.sha256(stotra_search_raw).hexdigest()
        search_bytes_total += len(stotra_search_raw)
        if len(stotra_search_version) != 12 or not stotra_search_sha.startswith(stotra_search_version):
            fail(problems, "stotra search version/hash mismatch")
        if f"?v={stotra_search_version}" not in stotra_search_url:
            fail(problems, "stotra search URL missing version query")
        try:
            stotra_search_doc = json.loads(stotra_search_raw.decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            fail(problems, f"cannot parse stotra search index: {exc}")
            stotra_search_doc = {}
        if isinstance(stotra_search_doc, dict):
            if stotra_search_doc.get("kind") != "stotra_search_index":
                fail(problems, f"unexpected stotra search kind {stotra_search_doc.get('kind')!r}")
            if int(stotra_search_doc.get("schema_version") or -1) != 1:
                fail(problems, "stotra search schema_version mismatch")
            stotra_entries = stotra_search_doc.get("entries")
            if not isinstance(stotra_entries, list):
                fail(problems, "stotra search entries not a list")
                stotra_entries = []
            expected_total = sum(EXPECTED_STOTRA_VERSES.values())
            if len(stotra_entries) != expected_total:
                fail(problems, f"stotra search entries={len(stotra_entries)} != {expected_total}")
            if int(search_stotras_meta.get("entries", -1)) != len(stotra_entries):
                fail(problems, "catalog stotra search entries mismatch")
            per_stotra: Counter[str] = Counter()
            for entry in stotra_entries:
                if not isinstance(entry, dict):
                    fail(problems, "stotra search has non-object entry")
                    continue
                sid = str(entry.get("stotra") or "")
                if sid not in EXPECTED_STOTRA_VERSES:
                    fail(problems, f"stotra search unknown stotra {sid!r}")
                    continue
                per_stotra[sid] += 1
                if not isinstance(entry.get("original"), str) or not entry["original"].strip():
                    fail(problems, f"{sid}: stotra search entry missing original text")
                if not entry.get("title") or not entry.get("stotra_title"):
                    fail(problems, f"{sid}: stotra search entry missing title metadata")
                url = str(entry.get("url") or "")
                page_url, _, anchor = url.partition("#")
                if page_url != f"{sid}.html" or not anchor:
                    fail(problems, f"{sid}: invalid stotra search URL {url!r}")
                page_html = stotra_pages.get(sid, "")
                if page_html and f'id="{anchor}"' not in page_html:
                    fail(problems, f"{sid}: stotra search anchor missing: {anchor!r}")
            if dict(per_stotra) != EXPECTED_STOTRA_VERSES:
                fail(problems, f"stotra search per-stotra counts changed: {dict(per_stotra)}")
            counts = stotra_search_doc.get("counts") or {}
            if int(counts.get("entries", -1)) != len(stotra_entries) or int(counts.get("stotras", -1)) != 3:
                fail(problems, "stotra search internal counts mismatch")
            search_entries_total += len(stotra_entries)
        report_stotra = search_report.get("stotras") if isinstance(search_report.get("stotras"), dict) else {}
        if not report_stotra:
            fail(problems, "report missing stotra search metadata")
        else:
            for key, expected in (
                ("url", stotra_search_url),
                ("version", stotra_search_version),
                ("entries", int(search_stotras_meta.get("entries", -1))),
                ("bytes", len(stotra_search_raw)),
                ("sha256", stotra_search_sha),
            ):
                if report_stotra.get(key) != expected:
                    fail(problems, f"report stotra search {key} mismatch")

    if search_report:
        if int(search_report.get("total_entries", -1)) != search_entries_total:
            fail(problems, "report search total_entries disagrees with generated indexes")
        if int(search_report.get("total_bytes", -1)) != search_bytes_total:
            fail(problems, "report search total_bytes disagrees with generated indexes")

    # Phase 4 unified stotram shell/navigation hooks.
    for sid in STOTRA_IDS:
        page_html = stotra_pages.get(sid)
        if not page_html:
            fail(problems, f"missing stotra page for shell check: {sid}")
            continue
        for required in (
            f'data-stotra-id="{sid}"',
            'class="bg-stotra-subnav"',
            'class="bg-stotra-nav-link is-active"',
            'aria-current="page"',
            'class="bg-jump-card"',
            'class="bg-bottom-nav"',
            'class="nav-home-btn"',
            'href="index.html#/search"',
            'href="index.html#/"',
            'id="theme-toggle-btn"',
            f'src="assets/js/{sid}.js"',
        ):
            if required not in page_html:
                fail(problems, f"{sid}.html missing Phase 4 shell hook: {required}")
        for other in STOTRA_IDS:
            if f'href="{other}.html"' not in page_html:
                fail(problems, f"{sid}.html missing cross-link to {other}.html")
        if 'class="footer-links"' not in page_html:
            fail(problems, f"{sid}.html missing footer links block")

    html = INDEX_PATH.read_text(encoding="utf-8")
    for required in [
        "data/site/catalog.js",
        "assets/js/app.js",
        'id="hub-view"',
        'id="poet-workspace-view"',
        'id="library-page-view"',
        'id="genre-browse-view"',
        'id="poem-reader-view"',
        'id="site-breadcrumb"',
        'id="hub-poets-grid"',
        'id="hub-stotras-section"',
        'id="header-search-form"',
        'id="search-input"',
        'id="hub-search-form"',
        'id="hub-search-input"',
        'href="#/search"',
        'href="#/bookmarks"',
        'href="#/recent"',
        'href="bhaj-govindam.html"',
        'href="shuddhosi-buddhosi.html"',
        'href="hanuman-chalisa.html"',
        'id="sidebar-collapse-btn"',
        'id="sidebar-search-clear"',
        'id="sidebar-context-bar"',
        'id="sidebar-jump-form"',
        'id="sidebar-jump-input"',
        'id="welcome-stats-row"',
        'id="welcome-continue-slot"',
        'id="welcome-scope-notes"',
        'id="welcome-featured"',
        'id="welcome-start-btn"',
        'id="welcome-search-btn"',
        'class="landing-section-heading"',
        'id="reader-progress"',
        'id="reader-progress-bar"',
        'id="reader-toolbar"',
        'id="poem-scope-badge"',
        'id="poem-attribution-badge"',
        'id="poem-notes-badge"',
        'id="poem-variants-badge"',
        'id="compact-mode-toggle"',
        'id="reader-theme-btn"',
        'id="copy-link-btn"',
        'id="reader-section-nav"',
        'id="reader-nav-original"',
        'id="reader-nav-gloss"',
        'id="reader-nav-trans"',
        'id="reader-nav-commentary"',
        'id="reader-nav-notes"',
        'id="reader-nav-variants"',
        'id="reader-section-select"',
        'id="section-toggle-original"',
        'id="section-toggle-gloss"',
        'id="section-toggle-translations"',
        'id="section-notes"',
        'id="section-variants"',
        'id="poem-notes-container"',
        'id="poem-variants-container"',
        'id="nav-back-toc-btn"',
        'id="reader-work-nav"',
        'id="nav-prev-work-btn"',
        'id="nav-next-work-btn"',
        'id="reader-mobile-bar"',
        'id="mobile-toc-btn"',
        'id="mobile-prev-btn"',
        'id="mobile-next-btn"',
    ]:
        if required not in html:
            fail(problems, f"index.html missing required hook: {required}")
    eager = re.findall(
        r'<script[^>]+src="[^"]*(?:_data\.js|_manifest\.js)[^"]*"',
        html,
        re.I,
    )
    if eager:
        fail(problems, f"index.html still eager-loads corpus scripts: {eager}")
    if "महाकोश" not in html or "2,023" not in html:
        fail(problems, "index.html hub shell metadata missing")

    app = APP_PATH.read_text(encoding="utf-8")
    for required in [
        "window.MYSTIC_SITE_CATALOG",
        "ensureManifestLoaded",
        "ensureManifestIndexLoaded",
        "ensureManifestForGenre",
        "ensureManifestForWork",
        "ensurePoetSearchShardIndexLoaded",
        "ensureWorkLoaded",
        "buildCompositionRecord",
        "showCollectionToc",
        "showGenreBrowse",
        "showSearchPage",
        "showBookmarksPage",
        "showRecentPage",
        "handleRoute",
        "getPoetDirectory",
        "renderSidebarContextBar",
        "jumpToSidebarNumber",
        "openMobileSidebar",
        "closeMobileSidebar",
        "setSidebarCollapsed",
        "saveSidebarState",
        "scheduleSidebarSearch",
        "SIDEBAR_SEARCH_DEBOUNCE",
        "mystic_sidebar_state",
        "sidebar-genre-select",
        "sidebar-load-more",
        "buildCompositionRecord",
        "updatePoemHeaderMeta",
        "renderReaderExtras",
        "applySectionCollapsedState",
        "toggleSectionCollapse",
        "applyCompactMode",
        "toggleCompactMode",
        "updateReadingProgress",
        "updateReaderScrollSpy",
        "jumpToReaderSection",
        "focusReaderLine",
        "copyReaderDeepLink",
        "PREF_COMPACT_MODE_KEY",
        "PREF_COLLAPSED_SECTIONS_KEY",
        "PREF_READER_SCROLL_KEY",
        "SEARCH_PAGE_SIZE",
        "SEARCH_SCOPES",
        "normalizeSearchScope",
        "tokenizeSearchQuery",
        "ensurePoetSearchIndexLoaded",
        "ensureStotraSearchIndexLoaded",
        "collectQuerySearchResults",
        "collectFilteredWorkResults",
        "evaluatePoetSearchEntry",
        "evaluateStotraSearchEntry",
        "renderSearchHitCard",
        "search-page-scope",
        "search-page-work",
        "search-load-more",
        "data-search-kind",
        "stotra-hit",
        "data-stat-action",
        "handleLandingStatAction",
        "isAllWorks",
        "updateReaderToolbarVisibility",
        "setReaderToolbarHidden",
        "resetReaderToolbar",
        "reader-toolbar-hidden",
        "reader-mobile-bar-hidden",
        "setReaderMobileBarHidden",
        "READER_BOTTOM_BAR_REVEAL_STEPS",
    ]:
        if required not in app:
            fail(problems, f"app.js missing required symbol: {required}")
    for pref in [
        "mystic_view_mode",
        "mystic_font_scale",
        "mystic_sidebar_collapsed",
        "mystic_compact_mode",
        "mystic_collapsed_sections",
        "mystic_reader_scroll",
    ]:
        if pref not in app:
            fail(problems, f"app.js missing persisted preference key: {pref}")
    for route in ["'search'", "'bookmarks'", "'recent'"]:
        if route not in app:
            fail(problems, f"app.js missing route handler marker: {route}")
    for legacy_global in [
        "window.KABIR_DATA",
        "window.BULLEH_SHAH_DATA",
        "window.KABIR_MANIFEST",
        "window.SAAMI_MANIFEST",
        "window.MYSTIC_POETS_HUB",
    ]:
        if legacy_global in app:
            fail(problems, f"app.js still depends on eager global: {legacy_global}")

    css = CSS_PATH.read_text(encoding="utf-8")
    if css.count("{") != css.count("}"):
        fail(problems, f"style.css unbalanced braces: {css.count('{')} vs {css.count('}')}")
    for hook in [
        ".site-breadcrumb",
        ".browse-view",
        ".library-page-view",
        ".toc-row",
        ".continue-grid",
        ".search-result-card",
    ]:
        if hook not in css:
            fail(problems, f"style.css missing Phase 1 hook: {hook}")
    for hook in [
        ".sidebar-collapse-btn",
        ".sidebar-genre-select",
        ".sidebar-collection-mode",
        ".sidebar-group-heading",
        ".sidebar-context-bar",
        ".sidebar-jump-form",
        ".kafi-bookmark-btn",
        ".sidebar-more-row",
        ".poet-landing-stats",
        ".landing-stat:hover",
        ".landing-stat:focus-visible",
        ".landing-group-grid",
        ".genre-subgroup-chip",
        ".poet-continue-slot",
        ".poet-scope-notes",
        ".featured-grid",
        ".welcome-cta-row",
        "body.drawer-open",
        ".sidebar.mobile-open",
        "[hidden]",
    ]:
        if hook not in css:
            fail(problems, f"style.css missing Phase 2 hook: {hook}")
    for hook in [
        ".reader-progress",
        ".reader-toolbar",
        ".reader-toolbar-hidden",
        ".reader-section-nav",
        ".reader-section-link",
        ".section-collapse-btn",
        ".line-anchor-btn",
        ".line-highlight",
        ".reader-extra-details",
        ".reader-bottom-nav",
        ".reader-work-nav",
        ".compact-mode",
        ".toc-toolbar",
        ".toc-jump-form",
        ".toc-badge",
        ".reader-mobile-bar",
        ".reader-mobile-bar-hidden",
        ".mobile-bar-btn",
    ]:
        if hook not in css:
            fail(problems, f"style.css missing Phase 3 hook: {hook}")
    for hook in [
        ".search-result-comp",
        ".search-result-field-label",
        ".search-result-snippet-full",
        ".search-result-source",
        ".search-summary-note",
    ]:
        if hook not in css:
            fail(problems, f"style.css missing Phase 4 hook: {hook}")

    if not STOTRAM_CSS_PATH.is_file():
        fail(problems, "missing assets/css/bhaj-govindam.css")
    else:
        stotram_css = STOTRAM_CSS_PATH.read_text(encoding="utf-8")
        if stotram_css.count("{") != stotram_css.count("}"):
            fail(
                problems,
                f"bhaj-govindam.css unbalanced braces: {stotram_css.count('{')} vs {stotram_css.count('}')}",
            )
        for hook in (
            ".bg-stotra-subnav",
            ".bg-stotra-nav-link",
            ".bg-stotra-nav-count",
            ".bg-jump-card",
            "position: sticky",
            ".bg-bottom-nav .nav-home-btn",
            ".bg-page .bg-stotra-subnav",
        ):
            if hook not in stotram_css:
                fail(problems, f"bhaj-govindam.css missing Phase 4 stotram hook: {hook}")

    # ---- Phase 5: accessibility, resilience, print & performance hooks ----
    if html.count("<main") != 1 or html.count("</main>") != 1:
        fail(problems, "index.html must contain exactly one <main> landmark")
    for required in [
        'class="skip-link"',
        'href="#main-content"',
        'id="main-content"',
        'class="site-main"',
        'tabindex="-1"',
        'id="shortcuts-help-btn"',
        'aria-haspopup="dialog"',
        'aria-controls="shortcuts-dialog"',
        'id="shortcuts-dialog"',
        'role="dialog"',
        'aria-modal="true"',
        'id="shortcuts-close-btn"',
        'role="tablist"',
        'role="tab"',
        'aria-selected="true"',
        'id="word-popover"',
    ]:
        if required not in html:
            fail(problems, f"index.html missing Phase 5 accessibility hook: {required}")
    if re.search(r'<main[^>]*class="[^"]*main-reader', html):
        fail(problems, "index.html still has a nested <main class=\"main-reader\">")
    view_tabs = re.findall(r'<button[^>]*class="view-tab[^"]*"[^>]*data-mode="', html)
    if len(view_tabs) != 4:
        fail(problems, f"index.html expected 4 role=tab view tabs, found {len(view_tabs)}")
    for required in [
        "prefersReducedMotion",
        "smoothBehavior",
        "focusElement",
        "getFocusable",
        "trapFocus",
        "openShortcutsDialog",
        "closeShortcutsDialog",
        "focusGlobalSearch",
        "loadingStatusHtml",
        "role=\"alert\"",
        "role=\"status\"",
        "aria-live",
        "aria-busy",
        "TOC_SEARCH_DEBOUNCE",
        "tocSearchTimer",
        "aria-selected",
        "tabindex",
        "ArrowRight",
        "ArrowLeft",
        "ctrlKey",
        "metaKey",
    ]:
        if required not in app:
            fail(problems, f"app.js missing Phase 5 resilience hook: {required}")
    if re.search(r"behavior\s*:\s*['\"]smooth['\"]", app):
        fail(problems, "app.js contains raw smooth scrolling; use smoothBehavior()")
    search_start = app.find("function showSearchPage")
    bookmarks_start = app.find("function showBookmarksPage")
    if search_start >= 0 and bookmarks_start > search_start:
        search_body = app[search_start:bookmarks_start]
        if "ensureAllManifestsLoaded" in search_body:
            fail(problems, "showSearchPage still eagerly loads all manifests")
        if "ensureManifestForGenre(poetId" not in search_body and "ensureManifestLoaded(poetId)" not in search_body:
            fail(problems, "showSearchPage missing selective manifest loading")
    else:
        fail(problems, "could not locate showSearchPage/showBookmarksPage boundaries")
    for hook in [
        ".skip-link",
        ".site-main",
        ".shortcuts-dialog",
        ".shortcuts-card",
        ".shortcuts-list",
        ".site-loading-state",
        ".site-loading-spinner",
        ".site-error-card",
        ".site-main:focus",
        "@media print",
        "@media (prefers-reduced-motion: reduce)",
        "@media (pointer: coarse)",
        "scroll-behavior: auto",
    ]:
        if hook not in css:
            fail(problems, f"style.css missing Phase 5 hook: {hook}")

    stotra_shells = [
        "bhaj-govindam.html",
        "shuddhosi-buddhosi.html",
        "hanuman-chalisa.html",
    ]
    stotra_scripts = [
        "assets/js/bhaj-govindam.js",
        "assets/js/shuddhosi-buddhosi.js",
        "assets/js/hanuman-chalisa.js",
    ]
    for name in stotra_shells:
        page = (ROOT / name).read_text(encoding="utf-8")
        for required in [
            'class="skip-link"',
            'href="#bg-main"',
            'id="bg-main"',
            'tabindex="-1"',
            'id="shortcuts-help-btn"',
            'aria-haspopup="dialog"',
            'aria-controls="shortcuts-dialog"',
            'id="shortcuts-dialog"',
            'role="dialog"',
            'aria-modal="true"',
            'id="shortcuts-close-btn"',
            'id="word-popover"',
        ]:
            if required not in page:
                fail(problems, f"{name} missing Phase 5 accessibility hook: {required}")
        if page.count("<main") != 1:
            fail(problems, f"{name} must contain exactly one <main> landmark")
    for rel in stotra_scripts:
        script = (ROOT / rel).read_text(encoding="utf-8")
        for required in [
            "prefersReducedMotion",
            "smoothBehavior",
            "focusElement",
            "getFocusable",
            "trapFocus",
            "openShortcutsDialog",
            "closeShortcutsDialog",
            "isEditableTarget",
        ]:
            if required not in script:
                fail(problems, f"{rel} missing Phase 5 shortcut/popover hook: {required}")
        if re.search(r"behavior\s*:\s*['\"]smooth['\"]", script):
            fail(problems, f"{rel} contains raw smooth scrolling; use smoothBehavior()")
    for hook in (
        "@media print",
        "@media (prefers-reduced-motion: reduce)",
        "@media (pointer: coarse)",
        ".bg-main:focus",
        ".bg-page .skip-link",
        ".bg-page .shortcuts-dialog",
    ):
        if hook not in stotram_css:
            fail(problems, f"bhaj-govindam.css missing Phase 5 stotram hook: {hook}")

    verify_crawlability(problems)

    if problems:
        print(f"Site structure check: FAIL ({len(problems)} problems)")
        for problem in problems[:50]:
            print(f"  - {problem}")
        if len(problems) > 50:
            print(f"  ... and {len(problems) - 50} more")
        return 1

    print(
        "Site structure check: PASS "
        f"({total_works} works, {total_comps} compositions, {total_lines} lines, "
        f"{len(poets)} poets, {len(catalog.get('stotras') or [])} stotras, "
        f"{collection_entries_checked} collection entries checked)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
