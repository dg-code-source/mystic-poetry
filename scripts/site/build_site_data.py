#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the compact, lazy-loadable site data layer for Mystic Poetry.

Reads the existing published manifests and work data (never modifying them)
and writes deterministic site-facing artifacts under ``data/site/``:

* ``catalog.js`` — compact hub/library catalog loaded by ``index.html``
  (poet metadata, genre counts, stotra cards, future-poet cards, manifest URLs).
* ``poets/<poet>/manifest.json`` — enriched navigation manifest with counts,
  chunk URLs and composition TOC metadata for multi-composition works.
* ``poets/<poet>/works/<uid>.json`` — per-work JSON chunks for lazy loading
  (Saami keeps its existing per-chapter JS chunks via ``chunk_type: "js"``).
* ``site_report.json`` — deterministic build/parity report.

The full aggregate data files (e.g. 18 MB ``kabir_data.js``) stay untouched for
existing audits/tests but are no longer loaded by ``index.html``.

Usage:
    python3 scripts/site/build_site_data.py
    python3 scripts/site/build_site_data.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import html as html_lib
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[2]
SITE_DIR = ROOT / "data" / "site"
GENERATOR = "scripts/site/build_site_data.py"
SCHEMA_VERSION = 1
SEARCH_SCHEMA_VERSION = 1
SEARCH_SCOPES = ("all", "original", "gloss", "translation", "commentary")
STOTRA_GROUP_ID = "stotras"
STOTRA_GROUP_NAME = "स्तोत्र एवं पवित्र ग्रंथ"
EXPECTED_STOTRA_VERSES = {
    "bhaj-govindam": 33,
    "shuddhosi-buddhosi": 8,
    "hanuman-chalisa": 43,
}

EXPECTED_WORK_TOTALS = {
    "bulleh-shah": 351,
    "sant-ravidas": 208,
    "sheikh-farid": 134,
    "meerabai": 418,
    "sant-kabir": 563,
    "saami": 18,
    "sant-namdev": 331,
}
EXPECTED_SITE_TOTAL = 2023
EXPECTED_KABIR = {
    "works": 563,
    "compositions": 1746,
    "lines": 7752,
    "notes": 209,
    "variants": 141,
}

POETS: tuple[dict[str, Any], ...] = (
    {
        "id": "bulleh-shah",
        "manifest": "data/bulleh_shah/manifest.js",
        "data_json": "data/bulleh_shah/kafian_data.json",
        "data_layout": "by_uid_field",
    },
    {
        "id": "sant-ravidas",
        "manifest": "data/sant_ravidas/ravidas_manifest.js",
        "data_json": "data/sant_ravidas/ravidas_data.json",
        "data_layout": "by_uid_key",
    },
    {
        "id": "sheikh-farid",
        "manifest": "data/sheikh_farid/farid_manifest.js",
        "data_json": "data/sheikh_farid/farid_data.json",
        "data_layout": "by_uid_key",
    },
    {
        "id": "meerabai",
        "manifest": "data/meerabai/meerabai_manifest.js",
        "data_json": "data/meerabai/meerabai_data.json",
        "data_layout": "by_uid_key",
    },
    {
        "id": "sant-kabir",
        "manifest": "data/kabir/kabir_manifest.js",
        "data_json": "data/kabir/kabir_data.json",
        "data_layout": "by_uid_key",
    },
    {
        "id": "saami",
        "manifest": "data/saami/saami_manifest.js",
        "data_json": "data/saami/saami_data.json",
        "data_layout": "by_uid_key",
        "chunk_type": "js",
    },
    {
        "id": "sant-namdev",
        "manifest": "data/namdev/namdev_manifest.js",
        "data_json": "data/namdev/namdev_data.json",
        "data_layout": "by_uid_key",
        "sharded": True,
    },
)

STOTRAS: tuple[dict[str, Any], ...] = (
    {
        "id": "bhaj-govindam",
        "title": "भज गोविन्दम् (मोहमुद्गरः)",
        "subtitle": "श्री आदि शंकराचार्य विरचित • सम्पूर्ण 33 श्लोक",
        "emblem": "ॐ",
        "count_label": "33 श्लोक",
        "description": (
            "देवनागरी संस्कृत, क्लिक-शब्दार्थ पॉपअप, IAST लिप्यन्तरण, हिन्दी अर्थ एवं "
            "English meaning सहित सम्पूर्ण भज गोविन्दम् स्तोत्र — खोज, खण्ड-फिल्टर एवं "
            "प्रिंट सुविधा के साथ।"
        ),
        "url": "bhaj-govindam.html",
    },
    {
        "id": "shuddhosi-buddhosi",
        "title": "शुद्धोऽसि बुद्धोऽसि (मदालसोपदेशः)",
        "subtitle": "श्री मार्कण्डेयपुराण (अध्याय 25) • सम्पूर्ण 8 श्लोक",
        "emblem": "म",
        "count_label": "8 श्लोक",
        "description": (
            "रानी मदालसा की अमर अद्वैत लोरी — देवनागरी संस्कृत, संधि-विच्छेद शब्दार्थ "
            "पॉपअप, IAST लिप्यन्तरण, हिन्दी अर्थ एवं English meaning सहित।"
        ),
        "url": "shuddhosi-buddhosi.html",
    },
    {
        "id": "hanuman-chalisa",
        "title": "श्री हनुमान चालीसा",
        "subtitle": "गोस्वामी तुलसीदास विरचित • 40 चौपाइयाँ एवं 3 दोहे",
        "emblem": "ह",
        "count_label": "40 चौपाइयाँ + 3 दोहे",
        "description": (
            "मूल अवधी पाठ, क्लिक-शब्दार्थ पॉपअप, IAST लिप्यन्तरण, हिन्दी भावार्थ एवं "
            "English meaning सहित सम्पूर्ण श्री हनुमान चालीसा — खोज, खण्ड-फिल्टर एवं "
            "प्रिंट सुविधा के साथ।"
        ),
        "url": "hanuman-chalisa.html",
    },
)

STRUCTURAL_LINE_RE = re.compile(r"^\s*(?:—\s*\[.*\]|[-–—]{2,})\s*$")


class SiteDataError(ValueError):
    """Raised when source data or generated site data is invalid."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise SiteDataError(message)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2)


def _compact_json(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode(
        "utf-8"
    )


def _read_js_json_payload(path: Path) -> Any:
    """Extract a pure-JSON array/object assigned after ``=`` in a data JS file."""
    _require(path.is_file(), f"missing source file: {path}")
    text = path.read_text(encoding="utf-8")
    match = re.search(r"=\s*([\[{].*[\]}])\s*;", text, re.S)
    _require(match is not None, f"cannot find JSON assignment in {path}")
    try:
        return json.loads(match.group(1))
    except json.JSONDecodeError as exc:
        raise SiteDataError(f"invalid JSON payload in {path}: {exc}") from exc


# ---------------------------------------------------------------------------
# Minimal JS-object literal parser for data/hub_manifest.js (unquoted keys)
# ---------------------------------------------------------------------------

class _JSLiteralParser:
    def __init__(self, text: str) -> None:
        self.text = text
        self.i = 0
        self.n = len(text)

    def parse(self) -> Any:
        self._skip_ws()
        value = self._parse_value()
        self._skip_ws()
        _require(self.i == self.n, f"unexpected trailing JS content at offset {self.i}")
        return value

    def _skip_ws(self) -> None:
        while self.i < self.n:
            ch = self.text[self.i]
            if ch in " \t\r\n\ufeff":
                self.i += 1
            elif self.text.startswith("//", self.i):
                nl = self.text.find("\n", self.i)
                self.i = self.n if nl == -1 else nl + 1
            elif self.text.startswith("/*", self.i):
                end = self.text.find("*/", self.i + 2)
                _require(end != -1, "unterminated JS block comment")
                self.i = end + 2
            else:
                break

    def _parse_value(self) -> Any:
        self._skip_ws()
        _require(self.i < self.n, "unexpected end of JS literal")
        ch = self.text[self.i]
        if ch == "{":
            return self._parse_object()
        if ch == "[":
            return self._parse_array()
        if ch in "\"'":
            return self._parse_string()
        if ch == "-" or ch.isdigit():
            return self._parse_number()
        ident = self._parse_identifier()
        if ident == "true":
            return True
        if ident == "false":
            return False
        if ident in ("null", "undefined"):
            return None
        raise SiteDataError(f"unsupported JS token {ident!r} at offset {self.i}")

    def _parse_object(self) -> dict[str, Any]:
        self.i += 1  # {
        out: dict[str, Any] = {}
        self._skip_ws()
        while self.i < self.n and self.text[self.i] != "}":
            self._skip_ws()
            if self.text[self.i] in "\"'":
                key = self._parse_string()
            else:
                key = self._parse_identifier()
            self._skip_ws()
            _require(self.i < self.n and self.text[self.i] == ":", "expected ':'")
            self.i += 1
            out[key] = self._parse_value()
            self._skip_ws()
            if self.i < self.n and self.text[self.i] == ",":
                self.i += 1
                self._skip_ws()
                continue
            break
        _require(self.i < self.n and self.text[self.i] == "}", "expected '}'")
        self.i += 1
        return out

    def _parse_array(self) -> list[Any]:
        self.i += 1  # [
        out: list[Any] = []
        self._skip_ws()
        while self.i < self.n and self.text[self.i] != "]":
            out.append(self._parse_value())
            self._skip_ws()
            if self.i < self.n and self.text[self.i] == ",":
                self.i += 1
                self._skip_ws()
                continue
            break
        _require(self.i < self.n and self.text[self.i] == "]", "expected ']'")
        self.i += 1
        return out

    def _parse_string(self) -> str:
        quote = self.text[self.i]
        self.i += 1
        chars: list[str] = []
        while self.i < self.n:
            ch = self.text[self.i]
            if ch == quote:
                self.i += 1
                return "".join(chars)
            if ch == "\\":
                self.i += 1
                _require(self.i < self.n, "unterminated escape")
                esc = self.text[self.i]
                self.i += 1
                mapping = {
                    "n": "\n",
                    "r": "\r",
                    "t": "\t",
                    "b": "\b",
                    "f": "\f",
                    "/": "/",
                    "\\": "\\",
                    "\"": "\"",
                    "'": "'",
                }
                if esc in mapping:
                    chars.append(mapping[esc])
                elif esc == "u":
                    code = self.text[self.i : self.i + 4]
                    _require(len(code) == 4, "invalid unicode escape")
                    chars.append(chr(int(code, 16)))
                    self.i += 4
                elif esc == "x":
                    code = self.text[self.i : self.i + 2]
                    _require(len(code) == 2, "invalid hex escape")
                    chars.append(chr(int(code, 16)))
                    self.i += 2
                else:
                    chars.append(esc)
            else:
                chars.append(ch)
                self.i += 1
        raise SiteDataError("unterminated JS string")

    def _parse_number(self) -> Any:
        match = re.match(r"-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?", self.text[self.i :])
        _require(match is not None, "invalid JS number")
        token = match.group(0)
        self.i += len(token)
        if any(ch in token for ch in ".eE"):
            return float(token)
        return int(token)

    def _parse_identifier(self) -> str:
        match = re.match(r"[A-Za-z_$][A-Za-z0-9_$\-]*", self.text[self.i :])
        _require(match is not None, f"invalid JS identifier at offset {self.i}")
        token = match.group(0)
        self.i += len(token)
        return token


def parse_hub_manifest() -> dict[str, Any]:
    path = ROOT / "data" / "hub_manifest.js"
    _require(path.is_file(), "missing data/hub_manifest.js")
    text = path.read_text(encoding="utf-8")
    marker = re.search(r"window\.MYSTIC_POETS_HUB\s*=\s*", text)
    _require(marker is not None, "cannot find window.MYSTIC_POETS_HUB assignment")
    body = text[marker.end() :]
    body = body.rsplit(";", 1)[0] if body.rstrip().endswith(";") else body
    parsed = _JSLiteralParser(body).parse()
    _require(isinstance(parsed, dict), "hub manifest must be an object")
    return parsed


def _load_poet_data(cfg: Mapping[str, Any], manifest: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    path = ROOT / str(cfg["data_json"])
    _require(path.is_file(), f"missing poet data: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    _require(isinstance(raw, dict), f"poet data must be an object: {path}")
    records: dict[str, Any] = {}
    if cfg["data_layout"] == "by_uid_key":
        for uid in (item["uid"] for item in manifest):
            _require(uid in raw, f"{cfg['id']}: missing record {uid}")
            record = raw[uid]
            _require(isinstance(record, dict), f"{cfg['id']}: record {uid} is not an object")
            records[uid] = record
    else:
        by_uid: dict[str, Any] = {}
        for value in raw.values():
            if isinstance(value, dict) and isinstance(value.get("uid"), str):
                uid = value["uid"]
                if uid in by_uid:
                    _require(by_uid[uid] == value, f"{cfg['id']}: conflicting duplicate uid {uid}")
                else:
                    by_uid[uid] = value
        for item in manifest:
            uid = item["uid"]
            record = raw.get(uid) or by_uid.get(uid)
            _require(isinstance(record, dict), f"{cfg['id']}: missing record {uid}")
            records[uid] = record
    return records


def _first_verse_line(lines: Iterable[Any]) -> str:
    for line in lines:
        text = str(line or "").strip()
        if text and not STRUCTURAL_LINE_RE.match(text):
            return text
    return ""


def _composition_toc(poet_id: str, record: Mapping[str, Any]) -> list[dict[str, Any]]:
    compositions = record.get("compositions")
    if isinstance(compositions, list) and len(compositions) > 1:
        toc: list[dict[str, Any]] = []
        for index, comp in enumerate(compositions, 1):
            if not isinstance(comp, dict):
                continue
            comp_lines = comp.get("lines") or []
            toc.append(
                {
                    "index": index,
                    "order": comp.get("order"),
                    "composition_id": comp.get("composition_id"),
                    "title": comp.get("title") or f"रचना {index}",
                    "first_line": _first_verse_line(comp_lines),
                    "line_count": len(comp_lines),
                    "note_count": len(comp.get("notes") or []),
                    "variant_count": len(comp.get("variants") or []),
                    "source_ref": comp.get("source_ref"),
                    "scope": comp.get("scope"),
                }
            )
        return toc

    if poet_id == "saami":
        cards = record.get("sloka_cards") or []
        lines = record.get("lines") or []
        if len(cards) > 1:
            toc = []
            for index, card in enumerate(cards, 1):
                if not isinstance(card, dict):
                    continue
                idxs = card.get("line_indices") or []
                card_lines = [lines[i] for i in idxs if isinstance(i, int) and 0 <= i < len(lines)]
                sloka_num = card.get("sloka_num")
                toc.append(
                    {
                        "index": index,
                        "sloka_num": sloka_num,
                        "title": f"श्लोक {sloka_num}",
                        "first_line": _first_verse_line(card_lines),
                        "line_count": len(idxs),
                        "note_count": 0,
                        "variant_count": 0,
                        "source_ref": card.get("source_ref"),
                    }
                )
            return toc
    return []


def _record_line_count(record: Mapping[str, Any]) -> int:
    lines = record.get("lines")
    if isinstance(lines, list):
        return len(lines)
    # Bulleh Shah records carry verse lines inside ``stanzas[].lines[]``.
    stanzas = record.get("stanzas")
    if isinstance(stanzas, list):
        return sum(
            len(stanza.get("lines") or [])
            for stanza in stanzas
            if isinstance(stanza, dict)
        )
    original_verses = record.get("original_verses")
    if isinstance(original_verses, list):
        return len(original_verses)
    return 0


def _counts_for_record(record: Mapping[str, Any]) -> dict[str, int]:
    line_count = _record_line_count(record)
    compositions = record.get("compositions")
    notes = record.get("notes") or []
    variants = record.get("variants") or []
    if isinstance(compositions, list) and compositions:
        composition_count = len(compositions)
        note_count = len(notes) + sum(
            len(comp.get("notes") or []) for comp in compositions if isinstance(comp, dict)
        )
        variant_count = len(variants) + sum(
            len(comp.get("variants") or []) for comp in compositions if isinstance(comp, dict)
        )
    elif isinstance(record.get("sloka_cards"), list) and record["sloka_cards"]:
        composition_count = len(record["sloka_cards"])
        note_count = len(notes)
        variant_count = len(variants)
    else:
        composition_count = 1
        note_count = len(notes)
        variant_count = len(variants)
    return {
        "line_count": line_count,
        "composition_count": composition_count,
        "note_count": note_count,
        "variant_count": variant_count,
    }


# ---------------------------------------------------------------------------
# Phase 2 directory / landing metadata (deterministic, generated)
# ---------------------------------------------------------------------------

RANGE_GROUP_THRESHOLD = 60
RANGE_GROUP_SIZE = 50
SAKHI_ANG_GROUP_SIZE = 15

SCOPE_ORDER = {
    "canonical_core": 1,
    "parishisht_unique": 2,
    "supplemental_sggs_appendix": 3,
    "supplemental_popular": 4,
    "supplemental_padavali_v4_appendix": 5,
}
SCOPE_LABELS = {
    "canonical_core": "मुख्य संकलन (canonical कोर)",
    "parishisht_unique": "पद परिशिष्ट (अप्रतिरूप)",
    "supplemental_sggs_appendix": "परिशिष्ट सलोक",
    "supplemental_popular": "पूरक / लोकप्रिय चयन",
    "supplemental_padavali_v4_appendix": "परिशिष्ट पदावली (खंड 4 पूरक)",
}
ATTRIBUTION_LABELS = {
    "Nama": "नामा",
    "Guru Amar Das (Mahalla 3)": "गुरु अमर दास (महला 3)",
    "Ravidas": "रविदास",
}
RANGE_PREFIX = {
    ("sant-kabir", "shabad"): "शब्द",
    ("sant-kabir", "doha"): "दोहा",
    ("sant-kabir", "salok"): "सलोक",
    ("sant-ravidas", "padaavali"): "पद",
    ("sheikh-farid", "salok"): "सलोक",
}


def _range_group_assignments(
    items: Sequence[Mapping[str, Any]], prefix: str, size: int
) -> list[dict[str, Any]]:
    buckets: dict[int, list[tuple[int, int]]] = {}
    for pos, item in enumerate(items):
        wid = int(item.get("id") or 0)
        bucket = ((wid - 1) // size) if wid > 0 else 0
        buckets.setdefault(bucket, []).append((pos, wid))
    out: list[dict[str, Any]] = [{} for _ in items]
    for order, bucket in enumerate(sorted(buckets), 1):
        entries = buckets[bucket]
        ids = [wid for _, wid in entries if wid > 0]
        lo = min(ids) if ids else 0
        hi = max(ids) if ids else 0
        label = f"{prefix} {lo}" if lo == hi else f"{prefix} {lo}–{hi}"
        gid = f"range-{lo}-{hi}"
        for pos, _ in entries:
            out[pos] = {
                "group_id": gid,
                "group_label": label,
                "group_order": order,
            }
    return out


def _assign_group_metadata(poet_id: str, manifest_entries: list[dict[str, Any]]) -> None:
    """Attach deterministic directory group + scope labels to every work."""
    by_genre: dict[str, list[int]] = {}
    for index, item in enumerate(manifest_entries):
        by_genre.setdefault(str(item.get("genre")), []).append(index)

    for genre, positions in by_genre.items():
        items = [manifest_entries[pos] for pos in positions]
        count = len(items)
        genre_label = str(items[0].get("genre_label") or genre)
        assignments: list[dict[str, Any]] = []

        if poet_id == "meerabai" and genre == "padaavali":
            seen_parts: list[int] = []
            for item in items:
                try:
                    part = int(item.get("part"))
                except (TypeError, ValueError):
                    part = 0
                if part not in seen_parts:
                    seen_parts.append(part)
            for item in items:
                try:
                    part = int(item.get("part"))
                except (TypeError, ValueError):
                    part = 0
                order = seen_parts.index(part) + 1 if part else 1
                assignments.append(
                    {
                        "group_id": f"part-{part or order}",
                        "group_label": f"भाग {part}" if part else genre_label,
                        "group_order": order,
                    }
                )

        elif poet_id == "bulleh-shah" and genre in ("kafi", "siharfian"):
            seen_sections: list[str] = []
            for item in items:
                section = str(item.get("section") or "")
                if section and section not in seen_sections:
                    seen_sections.append(section)
            for item in items:
                section = str(item.get("section") or "")
                order = seen_sections.index(section) + 1 if section else 1
                assignments.append(
                    {
                        "group_id": f"section-{order}",
                        "group_label": section or genre_label,
                        "group_order": order,
                    }
                )

        elif poet_id == "sant-kabir" and genre == "pad":
            for item in items:
                parishisht = str(item.get("scope")) == "parishisht_unique" or bool(
                    item.get("supplemental")
                )
                if parishisht:
                    assignments.append(
                        {
                            "group_id": "parishisht",
                            "group_label": "पद परिशिष्ट (अप्रतिरूप)",
                            "group_order": 2,
                        }
                    )
                else:
                    assignments.append(
                        {
                            "group_id": "core",
                            "group_label": "मुख्य राग-पद",
                            "group_order": 1,
                        }
                    )

        elif poet_id == "sant-kabir" and genre == "sakhi":
            ids = [int(item.get("id") or 0) for item in items]
            max_id = max(ids) if ids else 0
            for item, wid in zip(items, ids):
                bucket = ((wid - 1) // SAKHI_ANG_GROUP_SIZE) if wid > 0 else 0
                start = bucket * SAKHI_ANG_GROUP_SIZE + 1
                end = min((bucket + 1) * SAKHI_ANG_GROUP_SIZE, max_id or start)
                assignments.append(
                    {
                        "group_id": f"ang-{start}-{end}",
                        "group_label": f"अंग {start}–{end}" if end > start else f"अंग {start}",
                        "group_order": bucket + 1,
                    }
                )

        elif poet_id == "sant-kabir" and genre == "salok":
            core_positions = [
                i
                for i, item in enumerate(items)
                if not item.get("supplemental")
                and str(item.get("scope")) != "supplemental_sggs_appendix"
                and not item.get("attribution_author")
            ]
            core_items = [items[i] for i in core_positions]
            core_groups = _range_group_assignments(core_items, "सलोक", RANGE_GROUP_SIZE)
            core_mapping = {pos: core_groups[k] for k, pos in enumerate(core_positions)}
            max_core_order = max((g["group_order"] for g in core_groups), default=0)
            attr_order = max_core_order + 1
            appendix_order = max_core_order + 2
            for pos, item in enumerate(items):
                if item.get("supplemental") or str(item.get("scope")) == "supplemental_sggs_appendix":
                    assignments.append(
                        {
                            "group_id": "appendix",
                            "group_label": "परिशिष्ट सलोक",
                            "group_order": appendix_order,
                        }
                    )
                elif item.get("attribution_author"):
                    assignments.append(
                        {
                            "group_id": "attribution",
                            "group_label": "श्रेय-सहित सलोक",
                            "group_order": attr_order,
                        }
                    )
                else:
                    assignments.append(core_mapping[pos])

        elif poet_id == "sant-kabir" and genre == "doha":
            assignments = _range_group_assignments(items, "दोहा", RANGE_GROUP_SIZE)

        elif poet_id == "sant-namdev":
            for item in items:
                if item.get("supplemental") or str(item.get("scope")) == "supplemental_padavali_v4_appendix":
                    assignments.append(
                        {
                            "group_id": "appendix-v4",
                            "group_label": "परिशिष्ट (खंड 4)",
                            "group_order": 99,
                        }
                    )
                else:
                    assignments.append(
                        {
                            "group_id": str(item.get("group_id") or "all"),
                            "group_label": str(item.get("group_label") or genre_label),
                            "group_order": int(item.get("group_order") or 1),
                        }
                    )

        elif count > RANGE_GROUP_THRESHOLD:
            prefix = RANGE_PREFIX.get((poet_id, genre), genre_label)
            assignments = _range_group_assignments(items, prefix, RANGE_GROUP_SIZE)

        else:
            assignments = [
                {
                    "group_id": "all",
                    "group_label": genre_label,
                    "group_order": 1,
                }
                for _ in items
            ]

        _require(len(assignments) == count, f"{poet_id}/{genre}: group assignment length mismatch")
        for pos, assignment in zip(positions, assignments):
            entry = manifest_entries[pos]
            entry["group_id"] = assignment["group_id"]
            entry["group_label"] = assignment["group_label"]
            entry["group_order"] = int(assignment["group_order"])
            scope = str(entry.get("scope") or "")
            scope_label = ""
            if scope and scope != "canonical_core":
                scope_label = SCOPE_LABELS.get(scope, scope)
            elif entry.get("supplemental"):
                scope_label = "पूरक"
            if scope_label:
                entry["scope_label"] = scope_label
            attr = entry.get("attribution_author")
            if attr:
                entry["attribution_label"] = (
                    f"श्रेय: {ATTRIBUTION_LABELS.get(str(attr), str(attr))}"
                )


def _pick_directory_ref(item: Mapping[str, Any]) -> dict[str, Any]:
    toc = item.get("composition_toc") or []
    is_collection = isinstance(toc, list) and len(toc) > 1
    comp_index = toc[0].get("index") if is_collection and toc else None
    return {
        "uid": item.get("uid"),
        "genre": item.get("genre"),
        "genre_label": item.get("genre_label"),
        "id": item.get("id"),
        "title": item.get("title"),
        "first_line": item.get("first_line") or "",
        "comp_index": comp_index,
        "is_collection": is_collection,
    }


def _build_poet_directory(
    poet_id: str,
    hub_poet: Mapping[str, Any],
    manifest_entries: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    genre_meta = list(hub_poet.get("genres") or [])
    genres_out: list[dict[str, Any]] = []
    for genre in genre_meta:
        gid = str(genre.get("id"))
        items = [item for item in manifest_entries if item.get("genre") == gid]
        groups_map: dict[str, dict[str, Any]] = {}
        for item in items:
            key = str(item.get("group_id"))
            if key not in groups_map:
                groups_map[key] = {
                    "id": key,
                    "label": str(item.get("group_label")),
                    "order": int(item.get("group_order", 1)),
                    "count": 0,
                    "composition_count": 0,
                    "first_id": int(item.get("id") or 0),
                    "last_id": int(item.get("id") or 0),
                }
            group = groups_map[key]
            wid = int(item.get("id") or 0)
            group["count"] += 1
            group["composition_count"] += int(item.get("composition_count", 1))
            group["first_id"] = min(group["first_id"], wid)
            group["last_id"] = max(group["last_id"], wid)
        groups = sorted(
            groups_map.values(), key=lambda g: (g["order"], g["first_id"], g["id"])
        )
        genres_out.append(
            {
                "id": gid,
                "label": genre.get("label", gid),
                "description": genre.get("desc", ""),
                "count": len(items),
                "composition_count": sum(
                    int(item.get("composition_count", 1)) for item in items
                ),
                "line_count": sum(int(item.get("line_count", 0)) for item in items),
                "groups": groups,
            }
        )

    scope_map: dict[str, dict[str, Any]] = {}
    for item in manifest_entries:
        scope = str(item.get("scope") or "")
        if not scope and item.get("supplemental"):
            scope = "supplemental"
        if not scope:
            continue
        if scope not in scope_map:
            scope_map[scope] = {
                "id": scope,
                "label": SCOPE_LABELS.get(scope, scope),
                "count": 0,
                "composition_count": 0,
                "line_count": 0,
                "_first": len(scope_map),
            }
        entry = scope_map[scope]
        entry["count"] += 1
        entry["composition_count"] += int(item.get("composition_count", 1))
        entry["line_count"] += int(item.get("line_count", 0))
    scope_groups = sorted(
        (
            {k: v for k, v in entry.items() if k != "_first"}
            for entry in scope_map.values()
        ),
        key=lambda e: (SCOPE_ORDER.get(str(e["id"]), 99), str(e["id"])),
    )

    attr_map: dict[str, dict[str, Any]] = {}
    for item in manifest_entries:
        raw = item.get("attribution_author")
        if not raw:
            continue
        key = str(raw)
        if key not in attr_map:
            attr_map[key] = {
                "author": key,
                "label": ATTRIBUTION_LABELS.get(key, key),
                "count": 0,
                "_first": len(attr_map),
            }
        attr_map[key]["count"] += 1
    attributions = [
        {k: v for k, v in entry.items() if k != "_first"}
        for entry in sorted(attr_map.values(), key=lambda e: e["_first"])
    ]

    featured: list[dict[str, Any]] = []
    used_uids: set[str] = set()
    for genre in genre_meta:
        gid = str(genre.get("id"))
        first_in_genre = next(
            (item for item in manifest_entries if item.get("genre") == gid), None
        )
        if not first_in_genre or first_in_genre.get("uid") in used_uids:
            continue
        featured.append(_pick_directory_ref(first_in_genre))
        used_uids.add(str(first_in_genre.get("uid")))
        if len(featured) >= 4:
            break
    if len(featured) < 4:
        for item in manifest_entries:
            uid = str(item.get("uid"))
            if uid in used_uids:
                continue
            featured.append(_pick_directory_ref(item))
            used_uids.add(uid)
            if len(featured) >= 4:
                break

    start_item = manifest_entries[0]
    start_reading = _pick_directory_ref(start_item)

    landing_groups: list[dict[str, Any]] = []
    if poet_id == "saami":
        part_buckets: dict[str, list[str]] = {"part-1": [], "part-2": [], "other": []}
        for genre in genre_meta:
            gid = str(genre.get("id"))
            item = next(
                (entry for entry in manifest_entries if entry.get("genre") == gid), None
            )
            tags = item.get("tags") if item else []
            part = "other"
            if isinstance(tags, list):
                for tag in tags:
                    if isinstance(tag, str) and tag in ("part-1", "part-2"):
                        part = tag
                        break
            part_buckets[part].append(gid)
        labels = {
            "part-1": "भाग 1",
            "part-2": "भाग 2",
            "other": "अन्य अध्याय",
        }
        for key in ("part-1", "part-2", "other"):
            genre_ids = part_buckets[key]
            if not genre_ids:
                continue
            landing_groups.append(
                {
                    "id": key,
                    "label": labels[key],
                    "genre_ids": genre_ids,
                    "count": len(genre_ids),
                }
            )

    return {
        "genres": genres_out,
        "landing_groups": landing_groups,
        "scope_groups": scope_groups,
        "attributions": attributions,
        "supplemental_work_count": sum(
            1 for item in manifest_entries if item.get("supplemental")
        ),
        "start_reading": start_reading,
        "featured": featured,
    }


# ---------------------------------------------------------------------------
# Phase 4 full-text search indexes (deterministic, generated)
# ---------------------------------------------------------------------------

SEARCH_FILE_NAMES = {
    "bulleh-shah": "data/site/search/bulleh-shah.json",
    "sant-ravidas": "data/site/search/sant-ravidas.json",
    "sheikh-farid": "data/site/search/sheikh-farid.json",
    "meerabai": "data/site/search/meerabai.json",
    "sant-kabir": "data/site/search/sant-kabir.json",
    "saami": "data/site/search/saami.json",
    "sant-namdev": "data/site/search/sant-namdev.json",
}
STOTRA_SEARCH_FILE = "data/site/search/stotras.json"


def _text_lines(value: Any, *, skip_structural: bool = True) -> list[str]:
    """Flatten strings / lists of strings / note-like dicts into clean lines."""
    if value is None:
        return []
    if isinstance(value, str):
        return [
            line.strip()
            for line in value.replace("\r", "").split("\n")
            if line.strip()
        ]
    if isinstance(value, (list, tuple)):
        out: list[str] = []
        for item in value:
            out.extend(_text_lines(item, skip_structural=skip_structural))
        return out
    if isinstance(value, dict):
        parts: list[str] = []
        for key in ("text", "note", "content"):
            if value.get(key):
                parts.extend(_text_lines(value.get(key), skip_structural=skip_structural))
        return parts
    return []


def _uniq_text_lines(values: Iterable[Any], *, skip_structural: bool = True) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for value in values:
        for line in _text_lines(value, skip_structural=skip_structural):
            if skip_structural and STRUCTURAL_LINE_RE.match(line):
                continue
            if line in seen:
                continue
            seen.add(line)
            out.append(line)
    return out


def _joined_text(values: Iterable[Any], *, skip_structural: bool = True) -> str:
    return "\n".join(_uniq_text_lines(values, skip_structural=skip_structural))


def _make_search_entry(
    *,
    uid: str,
    genre: str,
    work_id: Any,
    comp: int | None,
    original: str,
    gloss: str,
    translation: str,
    commentary: str,
) -> dict[str, Any]:
    entry: dict[str, Any] = {
        "uid": uid,
        "genre": genre,
        "id": work_id,
    }
    if comp is not None:
        entry["comp"] = int(comp)
    for key, value in (
        ("original", original),
        ("gloss", gloss),
        ("translation", translation),
        ("commentary", commentary),
    ):
        if value:
            entry[key] = value
    return entry


def _extract_bulleh_entry(item: Mapping[str, Any], record: Mapping[str, Any]) -> dict[str, Any]:
    stanzas = record.get("stanzas") or []
    originals: list[Any] = [record.get("original_verses")]
    glosses: list[Any] = []
    translations: list[Any] = []
    for stanza in stanzas:
        if not isinstance(stanza, dict):
            continue
        for line in stanza.get("lines") or []:
            if not isinstance(line, dict):
                continue
            originals.append(line.get("original"))
            glosses.append(line.get("hindi_gloss"))
            glosses.append(line.get("english_gloss"))
        translations.append(stanza.get("poetic_hindi"))
        translations.append(stanza.get("poetic_english"))
    commentary: list[Any] = [record.get("commentary"), record.get("historical_context")]
    return _make_search_entry(
        uid=str(item["uid"]),
        genre=str(item.get("genre") or record.get("genre") or ""),
        work_id=item.get("id"),
        comp=None,
        original=_joined_text(originals),
        gloss=_joined_text(glosses),
        translation=_joined_text(translations),
        commentary=_joined_text(commentary),
    )


def _extract_generic_entry(item: Mapping[str, Any], record: Mapping[str, Any]) -> dict[str, Any]:
    original = _joined_text([record.get("lines"), record.get("original_verses")])
    gloss = _joined_text([record.get("hindi_gloss"), record.get("english_gloss")])
    translation = _joined_text(
        [
            record.get("hindi_line_translations"),
            record.get("english_line_translations"),
            record.get("hindi_translation"),
            record.get("english_translation"),
            record.get("translation_hindi"),
            record.get("translation_english"),
        ]
    )
    commentary = _joined_text(
        [
            record.get("commentary"),
            record.get("historical_context"),
            record.get("notes"),
            record.get("variants"),
        ]
    )
    return _make_search_entry(
        uid=str(item["uid"]),
        genre=str(item.get("genre") or record.get("genre") or ""),
        work_id=item.get("id"),
        comp=None,
        original=original,
        gloss=gloss,
        translation=translation,
        commentary=commentary,
    )


def _extract_kabir_entries(item: Mapping[str, Any], record: Mapping[str, Any]) -> list[dict[str, Any]]:
    uid = str(item["uid"])
    genre = str(item.get("genre") or record.get("genre") or "")
    work_id = item.get("id")
    comps = [c for c in (record.get("compositions") or []) if isinstance(c, dict)]
    entries: list[dict[str, Any]] = []
    if len(comps) > 1:
        for idx, comp in enumerate(comps, 1):
            originals: list[Any] = [comp.get("lines")]
            glosses: list[Any] = [comp.get("hindi_gloss"), comp.get("english_gloss")]
            translations: list[Any] = [
                comp.get("hindi_line_translations"),
                comp.get("english_line_translations"),
            ]
            commentary: list[Any] = [
                comp.get("commentary"),
                comp.get("notes"),
                comp.get("variants"),
            ]
            # Work-level poetic summary/commentary belongs once to the work;
            # attach it to the first composition instead of repeating it on
            # every composition of a large collection.
            if idx == 1:
                translations.extend(
                    [record.get("hindi_translation"), record.get("english_translation")]
                )
                commentary.append(record.get("commentary"))
            entries.append(
                _make_search_entry(
                    uid=uid,
                    genre=genre,
                    work_id=work_id,
                    comp=idx,
                    original=_joined_text(originals),
                    gloss=_joined_text(glosses),
                    translation=_joined_text(translations),
                    commentary=_joined_text(commentary),
                )
            )
        return entries

    comp = comps[0] if comps else {}
    original = _joined_text([record.get("lines"), comp.get("lines")])
    gloss = _joined_text(
        [
            record.get("hindi_gloss"),
            record.get("english_gloss"),
            comp.get("hindi_gloss"),
            comp.get("english_gloss"),
        ]
    )
    translation = _joined_text(
        [
            record.get("hindi_line_translations"),
            record.get("english_line_translations"),
            record.get("hindi_translation"),
            record.get("english_translation"),
            comp.get("hindi_line_translations"),
            comp.get("english_line_translations"),
        ]
    )
    commentary = _joined_text(
        [
            record.get("commentary"),
            comp.get("commentary"),
            comp.get("notes"),
            comp.get("variants"),
        ]
    )
    entries.append(
        _make_search_entry(
            uid=uid,
            genre=genre,
            work_id=work_id,
            comp=None,
            original=original,
            gloss=gloss,
            translation=translation,
            commentary=commentary,
        )
    )
    return entries


def _extract_saami_entries(item: Mapping[str, Any], record: Mapping[str, Any]) -> list[dict[str, Any]]:
    uid = str(item["uid"])
    genre = str(item.get("genre") or record.get("genre") or "")
    work_id = item.get("id")
    lines = record.get("lines") or []
    hi_gloss = record.get("hindi_gloss") or []
    en_gloss = record.get("english_gloss") or []
    hi_trans = record.get("hindi_line_translations") or []
    en_trans = record.get("english_line_translations") or []
    cards = [c for c in (record.get("sloka_cards") or []) if isinstance(c, dict)]
    multi = len(cards) > 1
    entries: list[dict[str, Any]] = []
    for idx, card in enumerate(cards, 1):
        indices = [
            i
            for i in (card.get("line_indices") or [])
            if isinstance(i, int) and 0 <= i < len(lines)
        ]
        originals: list[Any] = [lines[i] for i in indices]
        glosses: list[Any] = []
        translations: list[Any] = []
        for arr in (hi_gloss, en_gloss):
            glosses.extend(arr[i] for i in indices if i < len(arr))
        for arr in (hi_trans, en_trans):
            translations.extend(arr[i] for i in indices if i < len(arr))
        translations.extend([card.get("full_hi"), card.get("full_en")])
        commentary: list[Any] = [card.get("explanation_hi"), card.get("explanation_en")]
        if idx == 1:
            commentary.append(record.get("commentary"))
        entries.append(
            _make_search_entry(
                uid=uid,
                genre=genre,
                work_id=work_id,
                comp=idx if multi else None,
                original=_joined_text(originals),
                gloss=_joined_text(glosses, skip_structural=False),
                translation=_joined_text(translations, skip_structural=False),
                commentary=_joined_text(commentary, skip_structural=False),
            )
        )
    return entries


def _extract_namdev_entries(item: Mapping[str, Any], record: Mapping[str, Any]) -> list[dict[str, Any]]:
    original = _joined_text([record.get("lines"), record.get("gurmukhi_lines")])
    gloss = _joined_text([record.get("hindi_gloss"), record.get("english_gloss")])
    translation = _joined_text(
        [
            record.get("hindi_line_translations"),
            record.get("english_line_translations"),
            record.get("hindi_translation"),
            record.get("english_translation"),
        ]
    )
    commentary = _joined_text(
        [
            record.get("commentary"),
            record.get("notes"),
            record.get("variants"),
        ]
    )
    return [
        _make_search_entry(
            uid=str(item["uid"]),
            genre=str(item.get("genre") or record.get("genre") or ""),
            work_id=item.get("id"),
            comp=None,
            original=original,
            gloss=gloss,
            translation=translation,
            commentary=commentary,
        )
    ]


def _build_poet_search_entries(
    poet_id: str,
    manifest_entries: Sequence[Mapping[str, Any]],
    records: Mapping[str, Any],
) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    by_uid: dict[str, list[dict[str, Any]]] = {}
    for item in manifest_entries:
        uid = str(item["uid"])
        record = records[uid]
        if poet_id == "bulleh-shah":
            own = [_extract_bulleh_entry(item, record)]
        elif poet_id == "sant-kabir":
            own = _extract_kabir_entries(item, record)
        elif poet_id == "sant-namdev":
            own = _extract_namdev_entries(item, record)
        elif poet_id == "saami":
            own = _extract_saami_entries(item, record)
        else:
            own = [_extract_generic_entry(item, record)]

        expected_comps = int(item.get("composition_count", 1))
        _require(
            len(own) == expected_comps,
            f"{poet_id}:{uid}: search entries {len(own)} != compositions {expected_comps}",
        )
        for entry in own:
            _require(
                bool(entry.get("original")),
                f"{poet_id}:{uid}: search entry has no original text",
            )
        if expected_comps > 1:
            comp_indices = [e.get("comp") for e in own]
            _require(
                comp_indices == list(range(1, expected_comps + 1)),
                f"{poet_id}:{uid}: non-contiguous search composition indices {comp_indices[:5]}",
            )
        else:
            _require(
                own[0].get("comp") is None,
                f"{poet_id}:{uid}: single-composition entry must not set comp",
            )
        by_uid[uid] = own
        entries.extend(own)

    _require(
        len(by_uid) == len(manifest_entries),
        f"{poet_id}: search index covers {len(by_uid)} works, expected {len(manifest_entries)}",
    )
    return entries


# ---------------------------------------------------------------------------
# Stotra search index extraction from standalone HTML pages
# ---------------------------------------------------------------------------

_ARTICLE_RE = re.compile(
    r'<article\b([^>]*)class="[^"]*\bbg-verse-card\b[^"]*"([^>]*)>(.*?)</article>',
    re.S,
)


def _html_fragment_text(fragment: str) -> str:
    text = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html_lib.unescape(text)
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.split("\n")]
    return "\n".join(line for line in lines if line)


def _extract_class_fragment(inner: str, tag: str, class_name: str) -> str:
    pattern = re.compile(
        rf'<{tag}\b[^>]*class="[^"]*\b{re.escape(class_name)}\b[^"]*"[^>]*>(.*?)</{tag}>',
        re.S,
    )
    match = pattern.search(inner)
    return match.group(1) if match else ""


def _extract_class_text(inner: str, tag: str, class_name: str) -> str:
    return _html_fragment_text(_extract_class_fragment(inner, tag, class_name))


def _extract_stotra_search_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for stotra in STOTRAS:
        stotra_id = str(stotra["id"])
        page = ROOT / str(stotra["url"])
        _require(page.is_file(), f"missing stotra page: {page}")
        text = page.read_text(encoding="utf-8")
        found = 0
        for match in _ARTICLE_RE.finditer(text):
            attrs = f"{match.group(1)} {match.group(2)}"
            inner = match.group(3)
            anchor_match = re.search(r'\bid="([^"]+)"', attrs)
            anchor = anchor_match.group(1) if anchor_match else f"verse-{found + 1}"
            data_verse_match = re.search(r'\bdata-verse="([^"]+)"', attrs)
            data_section_match = re.search(r'\bdata-section="([^"]+)"', attrs)
            title = _extract_class_text(inner, "span", "bg-verse-num") or f"श्लोक {found + 1}"
            theme = _extract_class_text(inner, "span", "bg-verse-theme")
            section = _extract_class_text(inner, "span", "bg-verse-section-tag")
            data_section = data_section_match.group(1) if data_section_match else ""
            original = "\n".join(
                part
                for part in (
                    _extract_class_text(inner, "div", "bg-sanskrit"),
                    _extract_class_text(inner, "div", "bg-iast"),
                )
                if part
            )
            meaning_hi = _extract_class_text(inner, "div", "bg-meaning-hi")
            meaning_en = _extract_class_text(inner, "div", "bg-meaning-en")
            # Strip the visible "हिन्दी अर्थ" / "English Meaning" labels so
            # searches for labels do not match every verse.
            meaning_hi = re.sub(r"^हिन्दी अर्थ\s*", "", meaning_hi)
            meaning_en = re.sub(r"^English Meaning\s*", "", meaning_en)
            translation = "\n".join(p for p in (meaning_hi, meaning_en) if p)
            if not original:
                raise SiteDataError(f"{stotra_id}: verse {anchor} has no source text")
            entry: dict[str, Any] = {
                "stotra": stotra_id,
                "stotra_title": str(stotra["title"]),
                "verse": (
                    int(data_verse_match.group(1))
                    if data_verse_match and data_verse_match.group(1).isdigit()
                    else found + 1
                ),
                "title": title,
                "url": f"{stotra['url']}#{anchor}",
                "original": original,
            }
            if theme:
                entry["theme"] = theme
            if section:
                entry["section"] = section
            if data_section:
                entry["data_section"] = data_section
            if translation:
                entry["translation"] = translation
            entries.append(entry)
            found += 1
        expected = EXPECTED_STOTRA_VERSES.get(stotra_id)
        _require(
            expected is not None and found == expected,
            f"{stotra_id}: parsed {found} search entries, expected {expected}",
        )
    return entries


def _build_expected() -> tuple[dict[str, bytes], dict[str, Any]]:
    hub = parse_hub_manifest()
    hub_poets = {poet["id"]: poet for poet in hub.get("poets", [])}
    _require(set(hub_poets) == set(EXPECTED_WORK_TOTALS), "hub poet ids changed unexpectedly")

    files: dict[str, bytes] = {}
    catalog_poets: list[dict[str, Any]] = []
    report_poets: dict[str, Any] = {}
    search_catalog_poets: dict[str, Any] = {}
    search_report_poets: dict[str, Any] = {}
    total_works = 0
    total_compositions = 0
    total_lines = 0
    search_total_entries = 0
    search_total_bytes = 0

    kabir_totals = {"works": 0, "compositions": 0, "lines": 0, "notes": 0, "variants": 0}

    for cfg in POETS:
        poet_id = cfg["id"]
        manifest_path = ROOT / cfg["manifest"]
        manifest_raw = _read_js_json_payload(manifest_path)
        _require(isinstance(manifest_raw, list), f"{poet_id}: manifest is not a list")
        _require(manifest_raw, f"{poet_id}: empty manifest")
        uids = [item.get("uid") for item in manifest_raw]
        _require(all(isinstance(uid, str) and uid for uid in uids), f"{poet_id}: bad uid")
        _require(len(set(uids)) == len(uids), f"{poet_id}: duplicate manifest uid")
        expected_count = EXPECTED_WORK_TOTALS[poet_id]
        _require(
            len(manifest_raw) == expected_count,
            f"{poet_id}: expected {expected_count} works, found {len(manifest_raw)}",
        )

        records = _load_poet_data(cfg, manifest_raw)
        hub_poet = hub_poets[poet_id]
        _require(
            int(hub_poet.get("total_works", -1)) == expected_count,
            f"{poet_id}: hub total_works disagrees with manifest",
        )

        genre_counts = Counter(str(item.get("genre")) for item in manifest_raw)
        hub_genres = hub_poet.get("genres") or []
        hub_genre_ids = [g.get("id") for g in hub_genres]
        _require(
            set(hub_genre_ids) == set(genre_counts),
            f"{poet_id}: hub genres disagree with manifest genres",
        )
        for genre in hub_genres:
            gid = genre["id"]
            _require(
                int(genre.get("count", -1)) == genre_counts[gid],
                f"{poet_id}: genre {gid} count mismatch",
            )

        manifest_entries: list[dict[str, Any]] = []
        poet_lines = 0
        poet_comps = 0
        works_dir = f"data/site/poets/{poet_id}/works"
        for item in manifest_raw:
            uid = item["uid"]
            record = records[uid]
            counts = _counts_for_record(record)
            # Preserve existing manifest counts if present and require parity.
            for key in ("line_count", "composition_count", "note_count", "variant_count"):
                if key in item:
                    _require(
                        int(item[key]) == counts[key],
                        f"{poet_id}:{uid}: manifest {key} mismatch ({item[key]} != {counts[key]})",
                    )
            if poet_id == "saami" and "sloka_count" in item:
                _require(
                    int(item["sloka_count"]) == counts["composition_count"],
                    f"saami:{uid}: sloka_count disagrees with sloka_cards",
                )

            enriched = dict(item)
            enriched["line_count"] = counts["line_count"]
            enriched["composition_count"] = counts["composition_count"]
            enriched["note_count"] = counts["note_count"]
            enriched["variant_count"] = counts["variant_count"]
            toc = _composition_toc(poet_id, record)
            if toc:
                enriched["composition_toc"] = toc

            if cfg.get("chunk_type") == "js":
                chunk_url = item.get("data_url")
                _require(
                    isinstance(chunk_url, str) and (ROOT / chunk_url).is_file(),
                    f"saami:{uid}: missing chunk file {chunk_url!r}",
                )
                chunk_bytes = (ROOT / chunk_url).read_bytes()
                chunk_text = chunk_bytes.decode("utf-8")
                _require(
                    f'window.SAAMI_DATA["{uid}"]' in chunk_text,
                    f"saami:{uid}: chunk does not assign expected uid",
                )
                chunk_hash = _sha256_bytes(chunk_bytes)[:12]
                enriched["chunk"] = f"{chunk_url}?v={chunk_hash}"
                enriched["chunk_type"] = "js"
            else:
                chunk_path = f"{works_dir}/{uid}.json"
                chunk_bytes = _compact_json(record)
                chunk_hash = _sha256_bytes(chunk_bytes)[:12]
                files[chunk_path] = chunk_bytes
                enriched["chunk"] = f"{chunk_path}?v={chunk_hash}"
                enriched["chunk_type"] = "json"

            manifest_entries.append(enriched)
            poet_lines += counts["line_count"]
            poet_comps += counts["composition_count"]

        _assign_group_metadata(poet_id, manifest_entries)
        directory = _build_poet_directory(poet_id, hub_poet, manifest_entries)

        search_entries = _build_poet_search_entries(poet_id, manifest_entries, records)
        _require(
            len(search_entries) == poet_comps,
            f"{poet_id}: search entries {len(search_entries)} != poet compositions {poet_comps}",
        )

        is_sharded = bool(cfg.get("sharded"))
        if is_sharded:
            namdev_scripts = str(ROOT / "scripts" / "namdev")
            if namdev_scripts not in sys.path:
                sys.path.insert(0, namdev_scripts)
            import shard_contract  # noqa: E402

            census_path = ROOT / "data" / "namdev" / "canonical" / "census.json"
            _require(census_path.is_file(), f"{poet_id}: missing census file {census_path}")
            census_doc = json.loads(census_path.read_text(encoding="utf-8"))
            shard_specs = list(census_doc["shard_plan"]["shards"])

            entry_by_uid = {str(e["uid"]): e for e in search_entries}
            manifest_shards_meta: list[dict[str, Any]] = []
            manifest_shards_docs: dict[str, Any] = {}
            search_shards_meta: list[dict[str, Any]] = []
            search_shards_docs: dict[str, Any] = {}
            covered_uids: set[str] = set()
            budget_checks: dict[str, bool] = {}

            for sp in shard_specs:
                sid = str(sp["id"])
                sgenre = str(sp["genre"])
                id_min = int(sp["id_min"])
                id_max = int(sp["id_max"])
                s_items = [
                    e for e in manifest_entries
                    if e.get("genre") == sgenre and id_min <= int(e.get("id") or 0) <= id_max
                ]
                _require(s_items, f"{poet_id}: empty shard {sid}")
                s_comps = sum(int(e.get("composition_count", 1)) for e in s_items)
                s_lines = sum(int(e.get("line_count", 0)) for e in s_items)
                _require(
                    len(s_items) == int(sp["works"]) and s_lines == int(sp["lines"]),
                    f"{poet_id}: shard {sid} disagrees with frozen census.json",
                )

                m_rel = f"data/site/poets/{poet_id}/manifests/{sid}.json"
                m_bytes = _compact_json(s_items)
                m_sha = _sha256_bytes(m_bytes)
                m_ver = m_sha[:12]
                files[m_rel] = m_bytes
                manifest_shards_docs[sid] = s_items
                budget_checks[f"manifest_shard:{sid}"] = len(m_bytes) <= shard_contract.BUDGET_MANIFEST_SHARD_BYTES
                manifest_shards_meta.append(
                    {
                        "id": sid,
                        "genre": sgenre,
                        "id_min": id_min,
                        "id_max": id_max,
                        "works": len(s_items),
                        "compositions": s_comps,
                        "lines": s_lines,
                        "url": f"{m_rel}?v={m_ver}",
                        "version": m_ver,
                        "sha256": m_sha,
                        "bytes": len(m_bytes),
                    }
                )

                s_entries = [entry_by_uid[str(e["uid"])] for e in s_items]
                covered_uids.update(str(e["uid"]) for e in s_items)
                ss_doc = {
                    "schema_version": SEARCH_SCHEMA_VERSION,
                    "kind": "poet_search_index",
                    "poet": poet_id,
                    "counts": {
                        "works": len(s_items),
                        "compositions": s_comps,
                        "entries": len(s_entries),
                    },
                    "entries": s_entries,
                }
                ss_rel = f"data/site/search/{poet_id}/{sid}.json"
                ss_bytes = _compact_json(ss_doc)
                ss_sha = _sha256_bytes(ss_bytes)
                ss_ver = ss_sha[:12]
                files[ss_rel] = ss_bytes
                search_shards_docs[sid] = ss_doc
                budget_checks[f"search_shard:{sid}"] = len(ss_bytes) <= shard_contract.BUDGET_SEARCH_SHARD_BYTES
                search_shards_meta.append(
                    {
                        "id": sid,
                        "genre": sgenre,
                        "url": f"{ss_rel}?v={ss_ver}",
                        "version": ss_ver,
                        "sha256": ss_sha,
                        "entries": len(s_entries),
                        "works": len(s_items),
                        "bytes": len(ss_bytes),
                    }
                )

            _require(
                covered_uids == {str(e["uid"]) for e in manifest_entries},
                f"{poet_id}: shards do not cover all manifest entries exactly",
            )

            manifest_index_doc = {
                "schema_version": SCHEMA_VERSION,
                "kind": shard_contract.MANIFEST_INDEX_KIND,
                "poet": poet_id,
                "counts": {
                    "works": expected_count,
                    "compositions": poet_comps,
                    "lines": poet_lines,
                },
                "shards": manifest_shards_meta,
            }
            manifest_bytes = _compact_json(manifest_index_doc)
            manifest_sha = _sha256_bytes(manifest_bytes)
            manifest_hash = manifest_sha[:12]
            manifest_out = f"data/site/poets/{poet_id}/manifest.json"
            files[manifest_out] = manifest_bytes
            budget_checks["manifest_index"] = len(manifest_bytes) <= shard_contract.BUDGET_MANIFEST_INDEX_BYTES

            search_doc = {
                "schema_version": SEARCH_SCHEMA_VERSION,
                "kind": shard_contract.SEARCH_SHARD_INDEX_KIND,
                "poet": poet_id,
                "counts": {
                    "works": expected_count,
                    "compositions": poet_comps,
                    "entries": len(search_entries),
                },
                "shards": search_shards_meta,
            }
            search_bytes = _compact_json(search_doc)
            search_sha = _sha256_bytes(search_bytes)
            search_hash = search_sha[:12]
            search_out = SEARCH_FILE_NAMES[poet_id]
            search_url = f"{search_out}?v={search_hash}"
            files[search_out] = search_bytes
            budget_checks["search_index"] = len(search_bytes) <= shard_contract.BUDGET_SEARCH_INDEX_BYTES
            work_chunk_max = max(len(files[f"{works_dir}/{e['uid']}.json"]) for e in manifest_entries)
            budget_checks["work_chunk_max"] = work_chunk_max <= shard_contract.BUDGET_WORK_CHUNK_BYTES

            search_catalog_poets[poet_id] = {
                "url": search_url,
                "version": search_hash,
                "entries": len(search_entries),
                "works": expected_count,
                "sharded": True,
            }
            search_report_poets[poet_id] = {
                "url": search_url,
                "version": search_hash,
                "entries": len(search_entries),
                "works": expected_count,
                "bytes": len(search_bytes) + sum(s["bytes"] for s in search_shards_meta),
                "sha256": search_sha,
                "sharded": True,
                "shards": len(search_shards_meta),
            }
            search_total_entries += len(search_entries)
            search_total_bytes += len(search_bytes) + sum(s["bytes"] for s in search_shards_meta)

            catalog_poet = dict(hub_poet)
            catalog_poet["total_works"] = expected_count
            catalog_poet["composition_total"] = poet_comps
            catalog_poet["line_total"] = poet_lines
            catalog_poet["manifest_url"] = f"{manifest_out}?v={manifest_hash}"
            catalog_poet["manifest_version"] = manifest_hash
            catalog_poet["manifest_sharded"] = True
            catalog_poet["directory"] = directory
            catalog_poet["search_index_url"] = search_url
            catalog_poet["search_index_version"] = search_hash
            catalog_poet["search_entry_count"] = len(search_entries)
            catalog_poets.append(catalog_poet)

            bundle_errors = shard_contract.validate_sharded_bundle(
                manifest_index=manifest_index_doc,
                manifest_shards=manifest_shards_docs,
                search_index=search_doc,
                search_shards=search_shards_docs,
                work_chunks={str(e["uid"]): records[str(e["uid"])] for e in manifest_entries},
                catalog_poet_entry=catalog_poet,
                catalog_search_entry=search_catalog_poets[poet_id],
                poet_id=poet_id,
            )
            _require(not bundle_errors, f"{poet_id}: shard contract failed: {bundle_errors[:10]}")
            _require(all(budget_checks.values()), f"{poet_id}: byte budget failed: {budget_checks}")

            report_poets[poet_id] = {
                "works": expected_count,
                "compositions": poet_comps,
                "lines": poet_lines,
                "manifest_sha256": manifest_sha,
                "manifest_version": manifest_hash,
                "manifest_sharded": True,
                "manifest_shards": manifest_shards_meta,
                "genres": dict(sorted(genre_counts.items())),
                "chunk_type": cfg.get("chunk_type", "json"),
                "chunk_files": expected_count,
                "directory_groups": sum(
                    len(genre.get("groups") or []) for genre in directory["genres"]
                ),
                "landing_featured": len(directory["featured"]),
                "search_entries": len(search_entries),
                "search_index_url": search_url,
                "search_index_version": search_hash,
                "search_index_sha256": search_sha,
                "search_index_bytes": len(search_bytes),
                "search_sharded": True,
                "search_shards": search_shards_meta,
                "budget_checks": budget_checks,
            }
        else:
            search_doc = {
                "schema_version": SEARCH_SCHEMA_VERSION,
                "kind": "poet_search_index",
                "poet": poet_id,
                "counts": {
                    "works": expected_count,
                    "compositions": poet_comps,
                    "entries": len(search_entries),
                },
                "entries": search_entries,
            }
            search_bytes = _compact_json(search_doc)
            search_hash = _sha256_bytes(search_bytes)[:12]
            search_out = SEARCH_FILE_NAMES[poet_id]
            search_url = f"{search_out}?v={search_hash}"
            files[search_out] = search_bytes
            search_catalog_poets[poet_id] = {
                "url": search_url,
                "version": search_hash,
                "entries": len(search_entries),
                "works": expected_count,
            }
            search_report_poets[poet_id] = {
                "url": search_url,
                "version": search_hash,
                "entries": len(search_entries),
                "works": expected_count,
                "bytes": len(search_bytes),
                "sha256": _sha256_bytes(search_bytes),
            }
            search_total_entries += len(search_entries)
            search_total_bytes += len(search_bytes)

            manifest_bytes = (
                json.dumps(manifest_entries, ensure_ascii=False, separators=(",", ":")) + "\n"
            ).encode("utf-8")
            manifest_hash = _sha256_bytes(manifest_bytes)[:12]
            manifest_out = f"data/site/poets/{poet_id}/manifest.json"
            files[manifest_out] = manifest_bytes

            catalog_poet = dict(hub_poet)
            catalog_poet["total_works"] = expected_count
            catalog_poet["composition_total"] = poet_comps
            catalog_poet["line_total"] = poet_lines
            catalog_poet["manifest_url"] = f"{manifest_out}?v={manifest_hash}"
            catalog_poet["manifest_version"] = manifest_hash
            catalog_poet["directory"] = directory
            catalog_poet["search_index_url"] = search_url
            catalog_poet["search_index_version"] = search_hash
            catalog_poet["search_entry_count"] = len(search_entries)
            catalog_poets.append(catalog_poet)

            report_poets[poet_id] = {
                "works": expected_count,
                "compositions": poet_comps,
                "lines": poet_lines,
                "manifest_sha256": _sha256_bytes(manifest_bytes),
                "manifest_version": manifest_hash,
                "genres": dict(sorted(genre_counts.items())),
                "chunk_type": cfg.get("chunk_type", "json"),
                "chunk_files": 0 if cfg.get("chunk_type") == "js" else expected_count,
                "directory_groups": sum(
                    len(genre.get("groups") or []) for genre in directory["genres"]
                ),
                "landing_featured": len(directory["featured"]),
                "search_entries": len(search_entries),
                "search_index_url": search_url,
                "search_index_version": search_hash,
                "search_index_sha256": _sha256_bytes(search_bytes),
                "search_index_bytes": len(search_bytes),
            }
        total_works += expected_count
        total_compositions += poet_comps
        total_lines += poet_lines
        if poet_id == "sant-kabir":
            kabir_totals = {
                "works": expected_count,
                "compositions": poet_comps,
                "lines": poet_lines,
                "notes": sum(int(item["note_count"]) for item in manifest_entries),
                "variants": sum(int(item["variant_count"]) for item in manifest_entries),
            }

    _require(total_works == EXPECTED_SITE_TOTAL, f"site total {total_works} != {EXPECTED_SITE_TOTAL}")
    _require(
        int(hub.get("total_compositions", -1)) == EXPECTED_SITE_TOTAL,
        "hub total_compositions disagrees with expected site total",
    )
    _require(kabir_totals == EXPECTED_KABIR, f"Kabir frozen totals changed: {kabir_totals}")

    stotra_search_entries = _extract_stotra_search_entries()
    _require(
        len(stotra_search_entries) == sum(EXPECTED_STOTRA_VERSES.values()),
        f"stotra search entries {len(stotra_search_entries)} != expected {sum(EXPECTED_STOTRA_VERSES.values())}",
    )
    stotra_search_doc = {
        "schema_version": SEARCH_SCHEMA_VERSION,
        "kind": "stotra_search_index",
        "counts": {
            "stotras": len(STOTRAS),
            "entries": len(stotra_search_entries),
        },
        "entries": stotra_search_entries,
    }
    stotra_search_bytes = _compact_json(stotra_search_doc)
    stotra_search_hash = _sha256_bytes(stotra_search_bytes)[:12]
    stotra_search_url = f"{STOTRA_SEARCH_FILE}?v={stotra_search_hash}"
    files[STOTRA_SEARCH_FILE] = stotra_search_bytes
    stotra_search_meta = {
        "url": stotra_search_url,
        "version": stotra_search_hash,
        "entries": len(stotra_search_entries),
        "bytes": len(stotra_search_bytes),
        "sha256": _sha256_bytes(stotra_search_bytes),
    }
    search_total_entries += len(stotra_search_entries)
    search_total_bytes += len(stotra_search_bytes)

    catalog: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generated_by": GENERATOR,
        "title": hub.get("title", "रहस्यवादी काव्य महाकोश | Mystic Poetry Archive"),
        "subtitle": hub.get("subtitle", ""),
        "total_compositions": total_works,
        "counts": {
            "poets": len(catalog_poets),
            "stotras": len(STOTRAS),
            "works": total_works,
            "compositions": total_compositions,
            "lines": total_lines,
        },
        "poets": catalog_poets,
        "stotras": [dict(item) for item in STOTRAS],
        "stotra_group": {"id": STOTRA_GROUP_ID, "label": STOTRA_GROUP_NAME},
        "future_poets": [dict(item) for item in hub.get("future_poets", [])],
        "search": {
            "schema_version": SEARCH_SCHEMA_VERSION,
            "scopes": list(SEARCH_SCOPES),
            "poets": search_catalog_poets,
            "stotras": {
                "url": stotra_search_url,
                "version": stotra_search_hash,
                "entries": len(stotra_search_entries),
            },
        },
    }
    version_basis = json.dumps(catalog, ensure_ascii=False, sort_keys=True).encode("utf-8")
    catalog["version"] = _sha256_bytes(version_basis)[:12]
    catalog_bytes = (
        "/**\n"
        " * Mystic Poetry Site Catalog (generated by scripts/site/build_site_data.py)\n"
        " * Do not edit by hand; run the generator to refresh.\n"
        " */\n"
        "window.MYSTIC_SITE_CATALOG = "
        + _canonical_json(catalog)
        + ";\n"
    ).encode("utf-8")
    files["data/site/catalog.js"] = catalog_bytes
    files["data/site/catalog.json"] = (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    schema_src = ROOT / "scripts" / "site" / "schema.json"
    if schema_src.is_file():
        files["data/site/schema.json"] = schema_src.read_bytes()

    report = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "counts": {
            "poets": len(catalog_poets),
            "stotras": len(STOTRAS),
            "works": total_works,
            "compositions": total_compositions,
            "lines": total_lines,
            "json_chunk_files": sum(1 for key in files if key.endswith(".json") and "/works/" in key),
            "files": 0,  # filled below
            "bytes": 0,
        },
        "kabir": kabir_totals,
        "poets": report_poets,
        "catalog_version": catalog["version"],
        "catalog_sha256": _sha256_bytes(catalog_bytes),
        "search": {
            "schema_version": SEARCH_SCHEMA_VERSION,
            "scopes": list(SEARCH_SCOPES),
            "total_entries": search_total_entries,
            "total_poet_entries": total_compositions,
            "total_stotra_entries": len(stotra_search_entries),
            "total_bytes": search_total_bytes,
            "poets": search_report_poets,
            "stotras": stotra_search_meta,
        },
        "checks": {
            "site_total_matches_hub": True,
            "kabir_frozen_totals_match": True,
            "hub_genre_counts_match_manifests": True,
            "chunks_match_manifest_counts": True,
            "saami_chunks_existing": True,
            "search_indexes_cover_manifests": True,
            "stotra_search_indexes_cover_pages": True,
        },
    }
    files["data/site/site_report.json"] = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    # Fill file count/bytes deterministically without creating a recursive hash.
    report["counts"]["files"] = len(files)
    report["counts"]["bytes"] = sum(len(data) for data in files.values())
    files["data/site/site_report.json"] = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return files, report


def build_site_data() -> dict[str, Any]:
    files, report = _build_expected()
    if SITE_DIR.exists():
        for existing in sorted(SITE_DIR.rglob("*")):
            if existing.is_file():
                rel = existing.relative_to(ROOT).as_posix()
                if rel not in files:
                    existing.unlink()
        for directory in sorted(SITE_DIR.rglob("*"), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
    for rel, content in sorted(files.items()):
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return report


def check_site_data() -> tuple[bool, list[str]]:
    files, report = _build_expected()
    problems: list[str] = []
    for rel, expected in sorted(files.items()):
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"missing: {rel}")
            continue
        actual = path.read_bytes()
        if actual != expected:
            problems.append(f"outdated: {rel}")
    if SITE_DIR.exists():
        for existing in sorted(SITE_DIR.rglob("*")):
            if existing.is_file():
                rel = existing.relative_to(ROOT).as_posix()
                if rel not in files:
                    problems.append(f"unexpected: {rel}")
    return not problems, problems


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify generated site data without writing")
    args = parser.parse_args(argv)

    if args.check:
        ok, problems = check_site_data()
        if ok:
            _, report = _build_expected()
            print(
                "Site data check: PASS "
                f"({report['counts']['works']} works, {report['counts']['compositions']} compositions, "
                f"{report['counts']['lines']} lines, {report['counts']['files']} files)"
            )
            return 0
        print("Site data check: FAIL")
        for problem in problems[:50]:
            print(f"  - {problem}")
        if len(problems) > 50:
            print(f"  ... and {len(problems) - 50} more")
        return 1

    report = build_site_data()
    print(
        "Site data build: PASS "
        f"({report['counts']['works']} works, {report['counts']['compositions']} compositions, "
        f"{report['counts']['lines']} lines, {report['counts']['files']} files, "
        f"{report['counts']['bytes']} bytes) -> {SITE_DIR.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
