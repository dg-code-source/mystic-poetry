#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic Namdev publisher (Phase 7.1).

Joins the frozen canonical census (``data/namdev/canonical/census.json``) with
all freshly authored curated wave files (``data/namdev/curated/**/*.json``) to
generate:

* ``data/namdev/namdev_manifest.js`` (``window.NAMDEV_MANIFEST = [...]``)
* ``data/namdev/namdev_data.json`` (uid-keyed JSON object, 331 works)
* ``data/namdev/namdev_data.js`` (``window.NAMDEV_DATA = ...`` exact parity)
* ``content/namdev/Sant_Namdev_Shabad_Trilingual.md`` (61 works, 699 lines)
* ``content/namdev/Sant_Namdev_Abhang_Trilingual.md`` (100 works, 710 lines)
* ``content/namdev/Sant_Namdev_Padavali_Trilingual.md`` (170 works, 1,056 lines)

Supports ``--check`` to assert byte-for-byte freshness without modifying disk.
All writes are atomic (same-directory temp file + fsync + replace).
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import schema  # noqa: E402
import state as state_mod  # noqa: E402
import verify_namdev  # noqa: E402

ROOT = HERE.parents[1]
CURATED_DIR = ROOT / "data" / "namdev" / "curated"
CENSUS_PATH = ROOT / "data" / "namdev" / "canonical" / "census.json"
OUT_DATA_DIR = ROOT / "data" / "namdev"
OUT_CONTENT_DIR = ROOT / "content" / "namdev"

SCOPE_DISPLAY = {
    "canonical_core": "मूल पाठ / Canonical Core",
    "supplemental_padavali_v4_appendix": "परिशिष्ट पदावली / Supplemental Appendix (Vol. 4)",
}

VOLUME_SPECS: tuple[dict[str, str], ...] = (
    {
        "genre": "shabad",
        "filename": "Sant_Namdev_Shabad_Trilingual.md",
        "title_hi": "संत नामदेव: संपूर्ण 61 आदि ग्रंथ शब्द (Sant Namdev: Complete 61 SGGS Shabads)",
        "summary_hi": (
            "श्री गुरु ग्रंथ साहिब जी (BaniDB writerId=13, 18 राग, 33 अंग) में संकलित संत नामदेव के "
            "संपूर्ण 61 शब्द; मूल देवनागरी व गुरमुखी साक्षी सहित नवनिर्मित शब्दार्थ, अनुवाद एवं मीमांसा।"
        ),
        "summary_en": (
            "Complete 61 SGGS hymns attributed to Bhagat Namdev Ji (18 raags, 33 angs, BaniDB writerId=13), "
            "with locked Devanagari and Gurmukhi originals plus freshly authored glosses, translations, and commentary."
        ),
    },
    {
        "genre": "abhang",
        "filename": "Sant_Namdev_Abhang_Trilingual.md",
        "title_hi": "संत नामदेव: मराठी अभंगगाथा — 100 अभंग (Sant Namdev: Marathi Abhangagatha, 100 Abhangs)",
        "summary_hi": (
            "मराठी विकिस्रोत (pageid=5055, revid=173076) के आंशिक साक्षी से संकलित 100 मराठी अभंग "
            "(अभंग 82 मूल साक्षी में अधूरा); नवनिर्मित हिंदी-अंग्रेजी शब्दार्थ, अनुवाद एवं टिप्पणी सहित।"
        ),
        "summary_en": (
            "100 Marathi abhangs from the partial Marathi Wikisource witness (pageid=5055, revid=173076; "
            "abhang 82 preserved mid-line as truncated), with freshly authored Hindi and English glosses, translations, and notes."
        ),
    },
    {
        "genre": "padavali",
        "filename": "Sant_Namdev_Padavali_Trilingual.md",
        "title_hi": "संत नामदेव: हिंदी पदावली — 170 पद (Sant Namdev: Hindi Padavali, 170 Unique Pads)",
        "summary_hi": (
            "1970 श्रीनामदेव गाथा (पृ. 805–872) से पुनर्निर्मित एवं आदि ग्रंथ शब्दों के विरुद्ध समन्वित "
            "170 अद्वितीय हिंदी पद (39 पुनरावृत्तियाँ व 21 पाठांतर संबद्ध); खंड 4 परिशिष्ट साक्षी अप्राप्त होने से अनुपस्थित।"
        ),
        "summary_en": (
            "170 unique Hindi pads extracted and repaired from the 1970 Shri Namdev Gatha witness (pp. 805–872) "
            "and reconciled against SGGS (39 reprints and 21 recension variants linked; Vol. 4 appendix omitted pending witness)."
        ),
    },
)


class PublishError(ValueError):
    """Raised when Namdev publication validation or freshness checks fail."""


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _load_validated_works(repo_root: Path = ROOT) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    curated_dir = repo_root / "data" / "namdev" / "curated"
    census_path = repo_root / "data" / "namdev" / "canonical" / "census.json"
    if not census_path.is_file():
        raise PublishError(f"missing census file: {census_path}")
    rep = verify_namdev.validate_curated_paths(
        [curated_dir],
        require_full_census=True,
        repo_root=repo_root,
    )
    if rep["errors"]:
        raise PublishError(
            f"curated validation failed ({len(rep['errors'])} errors): {rep['errors'][:5]}"
        )

    census = json.loads(census_path.read_text(encoding="utf-8"))
    works: list[dict[str, Any]] = []
    for path in sorted(curated_dir.rglob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        for rec in doc["works"]:
            cloned = copy.deepcopy(rec)
            werrs = schema.validate_canonical_work(cloned, require_authored=True)
            if werrs:
                raise PublishError(f"{cloned.get('uid')}: schema error: {werrs[:3]}")
            works.append(cloned)

    works.sort(key=lambda w: int(w["canonical_order"]))
    expected_total = int(census["arithmetic"]["published_unique_works"])
    if len(works) != expected_total:
        raise PublishError(f"work count {len(works)} != census {expected_total}")
    expected_lines = int(census["arithmetic"]["published_lines"])
    actual_lines = sum(len(w["lines"]) for w in works)
    if actual_lines != expected_lines:
        raise PublishError(f"line count {actual_lines} != census {expected_lines}")
    return census, works


def _build_manifest_entry(work: Mapping[str, Any]) -> dict[str, Any]:
    scope = str(work["scope"])
    entry: dict[str, Any] = {
        "uid": work["uid"],
        "poet": work["poet"],
        "poet_name": work["poet_name"],
        "genre": work["genre"],
        "genre_label": work["genre_label"],
        "scope": scope,
        "canonical_order": int(work["canonical_order"]),
        "id": int(work["id"]),
        "title": work["title"],
        "theme": work["theme"],
        "theme_en": work["theme_en"],
        "first_line": work["first_line"],
        "composition_count": 1,
        "line_count": len(work["lines"]),
        "note_count": len(work.get("notes") or []),
        "variant_count": len(work.get("variants") or []),
        "content_origin": work["content_origin"],
        "supplemental": scope != "canonical_core",
        "attribution_author": work.get("attribution"),
        "group_id": work["group_id"],
        "group_label": work["group_label"],
        "group_order": int(work["group_order"]),
    }
    if work["genre"] == "shabad":
        entry["raga"] = work["raga"]
        entry["raga_en"] = work["raga_en"]
        entry["ang"] = work["ang"]
    return entry


def _clean_cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def _render_markdown_volume(spec: Mapping[str, str], works: Sequence[Mapping[str, Any]]) -> str:
    genre = spec["genre"]
    total_works = len(works)
    total_lines = sum(len(w["lines"]) for w in works)
    total_notes = sum(len(w.get("notes") or []) for w in works)
    total_variants = sum(len(w.get("variants") or []) for w in works)
    scope_counts: dict[str, int] = {}
    for w in works:
        sc = str(w["scope"])
        scope_counts[sc] = scope_counts.get(sc, 0) + 1
    scope_summary = " · ".join(
        f"{SCOPE_DISPLAY.get(sc, sc)}: {cnt} works"
        for sc, cnt in sorted(scope_counts.items())
    )

    out: list[str] = [
        f"# {spec['title_hi']}",
        "### त्रिभाषी अध्ययन संस्करण: मूल पाठ, पदच्छेद, शब्दार्थ, अनुवाद एवं मीमांसा",
        "",
        f"> **ग्रंथ परिचय**: {spec['summary_hi']}",
        ">",
        f"> **Volume Summary:** {spec['summary_en']}",
        ">",
        (
            f"> **संस्करण गणना / Edition Counts:** {total_works} works · {total_works} compositions · "
            f"{total_lines:,} main lines · {total_notes} notes · {total_variants} variants"
        ),
        ">",
        f"> **क्षेत्र विभाजन / Scope Breakdown:** {scope_summary}",
        ">",
        "> **कॉपीराइट व साक्षी सूचना:** मूल पाठ सार्वजनिक डोमेन से हैं; शब्दार्थ, अनुवाद एवं मीमांसा नवनिर्मित (`authored_fresh`) हैं।",
        "",
        "---",
        "",
        f"## विषय-सूची (Table of Contents - {total_works} Works / {total_works} Compositions)",
        "",
        "| क्र.सं. | शीर्षक (Title) | मुख्य विषय (Theme) | वर्ग (Scope) |",
        "|---|---|---|---|",
    ]

    for w in works:
        anchor = f"{genre}-{w['id']}"
        scope_lbl = SCOPE_DISPLAY.get(str(w["scope"]), str(w["scope"]))
        out.append(
            f"| {w['id']} | [{_clean_cell(w['title'])}](#{anchor}) | {_clean_cell(w['theme'])} | {scope_lbl} |"
        )

    out.extend(["", "---", ""])

    for w in works:
        anchor = f"{genre}-{w['id']}"
        scope_lbl = SCOPE_DISPLAY.get(str(w["scope"]), str(w["scope"]))
        meta_parts = [
            f"**Canonical UID:** `{w['uid']}`",
            f"**Scope:** {scope_lbl}",
            f"**Order:** {w['canonical_order']}",
            f"**Origin:** `{w['content_origin']}`",
        ]
        if genre == "shabad":
            meta_parts.append(f"**Raga:** {w['raga']} ({w['raga_en']})")
            meta_parts.append(f"**Ang:** {w['ang']}")
        elif genre == "abhang" and w.get("truncated"):
            meta_parts.append("**Status:** Truncated source witness")

        out.extend(
            [
                f'<a name="{anchor}"></a>',
                f"## {w['title']}",
                f"**English Title:** {w['theme_en']}",
                f"**मुख्य विषय / Theme:** {w['theme']}",
                "",
                " · ".join(meta_parts),
                f"**Source Ref:** {w['source_ref']}",
                "",
                "### 📜 मूल रचना (Original Text - Devanagari)",
                "```text",
                *w["lines"],
                "```",
            ]
        )

        if genre == "shabad" and w.get("gurmukhi_lines"):
            out.extend(
                [
                    "",
                    "#### गुरमुखी मूल पाठ (SGGS Gurmukhi Witness)",
                    "```text",
                    *w["gurmukhi_lines"],
                    "```",
                ]
            )

        out.extend(
            [
                "",
                "### 🔍 पदच्छेद एवं त्रिभाषी शब्दार्थ (Word-by-Word Trilingual Gloss)",
                "#### 🇮🇳 हिंदी शब्दार्थ (Hindi Word-by-Word Meaning)",
                "```text",
                *w["hindi_gloss"],
                "```",
                "",
                "#### 🌍 English Word-by-Word Gloss (Transliteration & Meaning)",
                "```text",
                *w["english_gloss"],
                "```",
                "",
                "### 🪶 काव्यानुवाद (Poetic Translations)",
                "#### 🇮🇳 आधुनिक हिंदी पद्यानुवाद (Hindi Poetic Verse)",
                w["hindi_translation"],
                "",
                "#### 🇬🇧 Lyrical English Verse Translation",
                w["english_translation"],
                "",
                "### 💡 दार्शनिक एवं आध्यात्मिक मीमांसा (Philosophical Commentary)",
                w["commentary"],
            ]
        )

        notes = w.get("notes") or []
        variants = w.get("variants") or []
        if notes or variants:
            out.extend(
                [
                    "",
                    "#### पाठ-टिप्पणी एवं साक्षी संदर्भ (Textual Notes & Witness Cross-References)",
                ]
            )
            for nt in notes:
                out.append(f"- **Note (`{nt.get('kind', 'note')}`):** {nt.get('text', '')}")
            for vr in variants:
                out.append(f"- **Variant (`{vr.get('kind', 'variant')}`):** {vr.get('text', '')}")

        out.extend(["", "---", ""])

    return "\n".join(out)


def build_bundle(repo_root: Path = ROOT) -> tuple[dict[str, Any], dict[Path, bytes]]:
    """Build all deterministic Namdev published data and Markdown outputs in memory."""
    census, works = _load_validated_works(repo_root)
    manifest_entries = [_build_manifest_entry(w) for w in works]
    data_map = {str(w["uid"]): w for w in works}

    manifest_json_text = json.dumps(manifest_entries, ensure_ascii=False, indent=2)
    manifest_js_text = (
        "/**\n"
        f" * Sant Namdev Master Manifest ({len(works)} Works; Canonical Freshly Authored Build)\n"
        " */\n"
        f"window.NAMDEV_MANIFEST = {manifest_json_text};\n"
    )

    data_json_text = json.dumps(data_map, ensure_ascii=False, indent=2) + "\n"
    data_js_text = (
        "/**\n"
        f" * Sant Namdev Master Data Store ({len(works)} Works; Canonical Freshly Authored Build)\n"
        " */\n"
        f"window.NAMDEV_DATA = {data_json_text[:-1]};\n"
    )

    out_data_dir = repo_root / "data" / "namdev"
    out_content_dir = repo_root / "content" / "namdev"

    outputs: dict[Path, bytes] = {
        out_data_dir / "namdev_manifest.js": manifest_js_text.encode("utf-8"),
        out_data_dir / "namdev_data.json": data_json_text.encode("utf-8"),
        out_data_dir / "namdev_data.js": data_js_text.encode("utf-8"),
    }

    by_genre: dict[str, list[dict[str, Any]]] = {"shabad": [], "abhang": [], "padavali": []}
    for w in works:
        by_genre[str(w["genre"])].append(w)

    volume_stats: dict[str, dict[str, Any]] = {}
    for spec in VOLUME_SPECS:
        g = spec["genre"]
        g_works = by_genre[g]
        md_bytes = _render_markdown_volume(spec, g_works).encode("utf-8")
        out_p = out_content_dir / spec["filename"]
        outputs[out_p] = md_bytes
        volume_stats[g] = {
            "file": out_p.relative_to(repo_root).as_posix(),
            "works": len(g_works),
            "lines": sum(len(w["lines"]) for w in g_works),
            "bytes": len(md_bytes),
            "sha256": _sha256_bytes(md_bytes),
        }

    # Verify JS/JSON exact parity before returning.
    js_prefix_end = data_js_text.index("window.NAMDEV_DATA = ") + len("window.NAMDEV_DATA = ")
    js_payload = data_js_text[js_prefix_end:].rstrip()
    assert js_payload.endswith(";"), "namdev_data.js must end with semicolon"
    parsed_js = json.loads(js_payload[:-1])
    parsed_json = json.loads(data_json_text)
    if parsed_js != parsed_json:
        raise PublishError("namdev_data.js and namdev_data.json parity check failed")

    m_prefix_end = manifest_js_text.index("window.NAMDEV_MANIFEST = ") + len("window.NAMDEV_MANIFEST = ")
    parsed_manifest = json.loads(manifest_js_text[m_prefix_end:].rstrip()[:-1])
    if len(parsed_manifest) != len(works):
        raise PublishError("namdev_manifest.js work count mismatch")

    meta = {
        "works": len(works),
        "compositions": len(works),
        "lines": sum(len(w["lines"]) for w in works),
        "notes": sum(len(w.get("notes") or []) for w in works),
        "variants": sum(len(w.get("variants") or []) for w in works),
        "files": {
            p.relative_to(repo_root).as_posix(): {
                "bytes": len(b),
                "sha256": _sha256_bytes(b),
            }
            for p, b in outputs.items()
        },
        "volumes": volume_stats,
        "census_status": census.get("status"),
    }
    return meta, outputs


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Publish deterministic Namdev web data and Markdown editions.")
    parser.add_argument("--check", action="store_true", help="Verify outputs match disk byte-for-byte without writing.")
    parser.add_argument("--summary", action="store_true", help="Print JSON summary.")
    args = parser.parse_args(argv)

    try:
        meta, outputs = build_bundle(ROOT)
    except PublishError as exc:
        print(f"PUBLISH ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        mismatches: list[str] = []
        for path, expected in outputs.items():
            rel = path.relative_to(ROOT).as_posix()
            if not path.is_file():
                mismatches.append(f"missing: {rel}")
            elif path.read_bytes() != expected:
                mismatches.append(f"stale/modified: {rel}")
        if mismatches:
            for m in mismatches:
                print(f"PUBLISH CHECK ERROR: {m}", file=sys.stderr)
            return 1
        if args.summary:
            print(json.dumps(meta, ensure_ascii=False, indent=2))
        else:
            print(
                f"Namdev publish check: PASS ({meta['works']} works, {meta['lines']} lines, "
                f"{meta['notes']} notes, {meta['variants']} variants, {len(outputs)} files)"
            )
        return 0

    for path, content in outputs.items():
        state_mod.atomic_write_bytes(path, content)

    if args.summary:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
    else:
        print(
            f"Namdev publish: WROTE {len(outputs)} files ({meta['works']} works, "
            f"{meta['lines']} lines, {meta['notes']} notes, {meta['variants']} variants)"
        )
        for rel, info in meta["files"].items():
            print(f"  {rel}: {info['bytes']} B, sha256={info['sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
