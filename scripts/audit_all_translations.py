#!/usr/bin/env python3
"""Whole-site canonical translation and gloss audit for mystic-poetry.

Runs manifest-driven checks across the five canonical poets in the static
reader. It validates JS/JSON parity, gloss and translation quality, duplicate
translations, line-translation alignment and Markdown content parity.

Exit status:
  0  no defects (and no warnings in --strict mode)
  1  one or more audit failures
  2  CLI, allowlist or JSON output error

Examples:
  python3 scripts/audit_all_translations.py --poet kabir --summary
  python3 scripts/audit_all_translations.py --json /tmp/translation_audit.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ALLOWLIST = ROOT / "scripts" / "audit_all_translations_allowlist.json"
MAX_SAMPLES = 5
EXPECTED_TOTAL_WORKS = 2023

POETS = {
    "bulleh_shah": {
        "label": "Bulleh Shah",
        "expected_works": 351,
        "manifest": "data/bulleh_shah/manifest.js",
        "manifest_global": "BULLEH_SHAH_MANIFEST",
        "data_js": "data/bulleh_shah/kafian_data.js",
        "data_js_global": "BULLEH_SHAH_DATA",
        "data_json": "data/bulleh_shah/kafian_data.json",
        "content_dir": "content/bulleh_shah",
        "schema": "bulleh",
        "full_globals": ("hi", "en"),
    },
    "sant_ravidas": {
        "label": "Sant Ravidas",
        "expected_works": 208,
        "manifest": "data/sant_ravidas/ravidas_manifest.js",
        "manifest_global": "RAVIDAS_MANIFEST",
        "data_js": "data/sant_ravidas/ravidas_data.js",
        "data_js_global": "RAVIDAS_DATA",
        "data_json": "data/sant_ravidas/ravidas_data.json",
        "content_dir": "content/sant_ravidas",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
    "sheikh_farid": {
        "label": "Sheikh Farid",
        "expected_works": 134,
        "manifest": "data/sheikh_farid/farid_manifest.js",
        "manifest_global": "FARID_MANIFEST",
        "data_js": "data/sheikh_farid/farid_data.js",
        "data_js_global": "FARID_DATA",
        "data_json": "data/sheikh_farid/farid_data.json",
        "content_dir": "content/sheikh_farid",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
    "meerabai": {
        "label": "Mirabai",
        "expected_works": 418,
        "manifest": "data/meerabai/meerabai_manifest.js",
        "manifest_global": "MEERABAI_MANIFEST",
        "data_js": "data/meerabai/meerabai_data.js",
        "data_js_global": "MEERABAI_DATA",
        "data_json": "data/meerabai/meerabai_data.json",
        "content_dir": "content/meerabai",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
    "kabir": {
        "label": "Kabir",
        "expected_works": 563,
        "manifest": "data/kabir/kabir_manifest.js",
        "manifest_global": "KABIR_MANIFEST",
        "data_js": "data/kabir/kabir_data.js",
        "data_js_global": "KABIR_DATA",
        "data_json": "data/kabir/kabir_data.json",
        "content_dir": "content/kabir",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
    "saami": {
        "label": "Sant Saami",
        "expected_works": 18,
        "manifest": "data/saami/saami_manifest.js",
        "manifest_global": "SAAMI_MANIFEST",
        "data_js": "data/saami/chapters",
        "data_js_global": "SAAMI_DATA",
        "data_js_chunked": True,
        "data_json": "data/saami/saami_data.json",
        "content_dir": "content/saami",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
    "namdev": {
        "label": "Sant Namdev",
        "expected_works": 331,
        "manifest": "data/namdev/namdev_manifest.js",
        "manifest_global": "NAMDEV_MANIFEST",
        "data_js": "data/namdev/namdev_data.js",
        "data_js_global": "NAMDEV_DATA",
        "data_json": "data/namdev/namdev_data.json",
        "content_dir": "content/namdev",
        "schema": "flat",
        "full_globals": ("hi", "en"),
    },
}

POET_ALIASES = {
    "bulleh": "bulleh_shah",
    "bulleh_shah": "bulleh_shah",
    "bullehshah": "bulleh_shah",
    "kafian": "bulleh_shah",
    "ravidas": "sant_ravidas",
    "sant_ravidas": "sant_ravidas",
    "farid": "sheikh_farid",
    "sheikh_farid": "sheikh_farid",
    "mirabai": "meerabai",
    "meerabai": "meerabai",
    "kabir": "kabir",
    "saami": "saami",
    "sami": "saami",
    "sant_saami": "saami",
    "namdev": "namdev",
    "sant_namdev": "namdev",
    "sant-namdev": "namdev",
}

TRANSLATION_KEYS = {
    "hi": ("hindi_translation", "translation_hindi", "verse_hi"),
    "en": ("english_translation", "translation_english", "verse_en"),
}

LINE_TRANSLATION_KEYS = {
    "hi": "hindi_line_translations",
    "en": "english_line_translations",
}

STANZA_TRANSLATION_KEYS = {
    "hi": "poetic_hindi",
    "en": "poetic_english",
}

DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
LATIN_RE = re.compile(r"[A-Za-z]")
GLOSS_PLACEHOLDER_HI = re.compile(
    r"संदर्भ-अर्थ|अर्थ-बोध|सधुक्कड़ी|का\s+भाव|(?:poetic|spiritual)\s+term|term\s*:",
    re.IGNORECASE,
)
GLOSS_PLACEHOLDER_EN = re.compile(
    r"term\s*:|(?:spiritual|poetic)\s+(?:sense|term)",
    re.IGNORECASE,
)
GENERATED_TEMPLATE_HI = re.compile(
    r"प्रभु के बिना इस संसार में कोई भी सहारा नहीं है"
    r"|सद्गुरु की पावन वाणी का मनन"
    r"|हरि के अनन्य प्रेम में डूबकर आत्मा परमानंद को प्राप्त होती है"
    r"|प्रभु के पावन नाम के बिना"
    r"|अपनी इस अनन्य दासी का उद्धार करो"
)
GENERATED_TEMPLATE_EN = re.compile(
    r"the sacred word the sacred word"
    r"|without the Sovereign Lord, none can sustain the mortal soul"
    r"|ponder the Master['’]s wisdom deep and make this mortal journey whole"
    r"|immersed in Hari['’]s ecstatic love, eternal bliss is conveyed"
    r"|bereft of the Sacred Name, no other refuge can be displayed"
    r"|the Beloved Lord(?:\s*[,;:]?\s*the Beloved Lord)+",
    re.IGNORECASE,
)

KABIR_STRUCTURAL_PATTERNS = (
    re.compile(r"^[—–-]*\s*\[[^\]]*\]\s*$"),
    re.compile(r"^टिप्पणी\s*:?(?:\s|$)"),
    re.compile(r"^पद\s*[-–]\s*राग(?:\s|$)"),
    re.compile(r"^Pad\s+Raag(?:\s|$)"),
    re.compile(r"^(?:ख|क)\s*[-–]?\s*प्रति(?:\s|$)"),
    re.compile(r"^ख\s+में(?:\s|$)"),
)

PAREN_PAIR_RE = re.compile(
    r"([A-Za-z\u0900-\u097F][\w'\u0900-\u097F.-]*)\s*"
    r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)"
)
PAREN_RE = re.compile(r"\([^()]*\)")
CIRCULAR_META = {
    "mean",
    "means",
    "meaning",
    "lit",
    "literally",
    "same",
    "as",
    "term",
    "poetic",
    "spiritual",
    "sense",
    "i.e",
    "का",
    "भाव",
    "अर्थ",
    "मतलब",
    "ही",
    "भी",
    "है",
    "हैं",
    "था",
    "थी",
    "थे",
    "होना",
    "होता",
    "होती",
    "होते",
}

ENGLISH_INLINE_GLOSS_RE = re.compile(
    r"^\s*(?:[-*]\s*)?(?:>\s*)?\*\*English Gloss:\*\*\s*(.*)$",
    re.IGNORECASE,
)
HINDI_INLINE_GLOSS_RE = re.compile(
    r"^\s*(?:[-*]\s*)?(?:>\s*)?\*\*(?:हिन्दी शब्दार्थ|हिंदी शब्दार्थ|हिन्दी):\*\*\s*(.*)$"
)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+(.*)$")


class AuditLoadError(Exception):
    pass


def preview(value, limit=180):
    text = re.sub(r"\s+", " ", str(value)).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def normalized_text(value):
    return re.sub(r"\s+", " ", str(value)).strip()


def markdown_plain(text):
    text = re.sub(r"^\s*(?:>\s*)+", "", text, flags=re.MULTILINE)
    text = text.replace("*", "").replace("`", "").replace("_", "")
    return normalized_text(text)


def strip_nested_parens(text):
    previous = None
    out = str(text)
    while previous != out:
        previous = out
        out = PAREN_RE.sub(" ", out)
    return out


def tokenize(text):
    text = unicodedata.normalize("NFC", str(text)).lower().replace("’", "'")
    return re.findall(r"[a-z\u0900-\u097F]+(?:['-][a-z\u0900-\u097F]+)*", text)


def is_circular_pair(headword, definition, lang):
    head_tokens = tokenize(headword)
    raw_definition = strip_nested_parens(definition).strip()
    def_tokens = tokenize(raw_definition)
    if not head_tokens or not def_tokens:
        return False
    head_set = set(head_tokens)
    def_set = set(def_tokens)
    if not head_set.intersection(def_set):
        return False
    if (
        lang == "en"
        and len(def_tokens) == 1
        and def_tokens == head_tokens
        and re.search(r"[A-Za-z]", raw_definition)
        and re.search(r"[A-Za-z]", raw_definition).group(0).isupper()
    ):
        return False
    return def_set <= head_set | CIRCULAR_META


def has_circular_definition(text, lang, placeholder_pattern=None):
    for headword, definition in PAREN_PAIR_RE.findall(str(text)):
        if "(" in definition:
            continue
        if placeholder_pattern is not None and placeholder_pattern.search(definition):
            continue
        if is_circular_pair(headword, definition, lang):
            return True
    return False


def is_kabir_structural(line):
    stripped = str(line).strip()
    return any(pattern.search(stripped) for pattern in KABIR_STRUCTURAL_PATTERNS)


def load_js_assignment(path, global_name):
    text = path.read_text(encoding="utf-8")
    match = re.search(r"window\." + re.escape(global_name) + r"\s*=\s*", text)
    if not match:
        raise AuditLoadError(f"{path}: window.{global_name} assignment not found")
    payload = text[match.end():].strip()
    if payload.endswith(";"):
        payload = payload[:-1].rstrip()
    try:
        return json.loads(payload)
    except json.JSONDecodeError as exc:
        raise AuditLoadError(f"{path}: invalid JSON assignment for {global_name}: {exc}") from exc


def load_chunked_js_dir(directory, global_name):
    if not directory.is_dir():
        raise AuditLoadError(f"{directory}: chunk directory not found")
    chunk_files = sorted(directory.glob("*.js"))
    if not chunk_files:
        raise AuditLoadError(f"{directory}: no .js chunk files found")
    pattern = re.compile(
        r"window\." + re.escape(global_name) + r'\[\s*"([^"]+)"\s*\]\s*=\s*'
    )
    merged = {}
    duplicates = []
    for path in chunk_files:
        text = path.read_text(encoding="utf-8")
        match = pattern.search(text)
        if not match:
            raise AuditLoadError(f"{path}: chunk assignment for window.{global_name}[uid] not found")
        uid = match.group(1)
        if uid != path.stem:
            raise AuditLoadError(f"{path}: chunk uid {uid!r} does not match filename {path.stem!r}")
        payload = text[match.end():].strip()
        if payload.endswith(";"):
            payload = payload[:-1].rstrip()
        try:
            obj = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise AuditLoadError(f"{path}: invalid JSON payload for {uid}: {exc}") from exc
        if uid in merged:
            duplicates.append(uid)
        merged[uid] = obj
    return merged, duplicates


def load_json_file(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AuditLoadError(f"{path}: cannot load JSON: {exc}") from exc


def normalize_dataset(raw, label):
    if isinstance(raw, list):
        result = {}
        duplicates = []
        for item in raw:
            if not isinstance(item, dict) or not isinstance(item.get("uid"), str):
                raise AuditLoadError(f"{label}: list item missing string uid")
            uid = item["uid"]
            if uid in result:
                duplicates.append(uid)
            result[uid] = item
        return result, duplicates
    if isinstance(raw, dict):
        return raw, []
    raise AuditLoadError(f"{label}: dataset must be an object or list")


def load_manifest(path, global_name):
    raw = load_js_assignment(path, global_name)
    if not isinstance(raw, list):
        raise AuditLoadError(f"{path}: manifest is not a list")
    uids = []
    duplicates = []
    for item in raw:
        if not isinstance(item, dict) or not isinstance(item.get("uid"), str):
            raise AuditLoadError(f"{path}: manifest item missing string uid")
        uid = item["uid"]
        if uid in uids:
            duplicates.append(uid)
        uids.append(uid)
    return uids, duplicates


def find_first_diff(left, right, path=""):
    if type(left) is not type(right):
        return {"path": path or "$", "js": preview(left), "json": preview(right)}
    if isinstance(left, dict):
        left_keys = set(left)
        right_keys = set(right)
        if left_keys != right_keys:
            missing_js = sorted(right_keys - left_keys)
            missing_json = sorted(left_keys - right_keys)
            return {
                "path": path or "$",
                "js": "missing keys: " + ", ".join(missing_js) if missing_js else "has keys",
                "json": "missing keys: " + ", ".join(missing_json) if missing_json else "has keys",
            }
        for key in sorted(left_keys):
            child_path = f"{path}.{key}" if path else str(key)
            diff = find_first_diff(left[key], right[key], child_path)
            if diff:
                return diff
        return None
    if isinstance(left, list):
        if len(left) != len(right):
            return {
                "path": path or "$",
                "js": f"list length {len(left)}",
                "json": f"list length {len(right)}",
            }
        for index, (left_item, right_item) in enumerate(zip(left, right)):
            diff = find_first_diff(left_item, right_item, f"{path}[{index}]")
            if diff:
                return diff
        return None
    if left != right:
        return {"path": path or "$", "js": preview(left), "json": preview(right)}
    return None


def split_translation_lines(text):
    if not text:
        return []
    return [
        line.strip()
        for line in re.split(r"\n+", str(text).replace("\r", ""))
        if line.strip()
    ]


def pair_translation_lines(lines):
    paired = []
    for index in range(0, len(lines) - 1, 2):
        paired.append(normalized_text(lines[index] + " " + lines[index + 1]))
    return paired


def first_truthy(work, keys):
    for key in keys:
        value = work.get(key)
        if value:
            return value
    return ""


def stanza_poetic_text(stanza, lang):
    value = stanza.get(STANZA_TRANSLATION_KEYS[lang])
    if isinstance(value, list):
        return "\n".join(str(item) for item in value)
    return str(value) if value else ""


def joined_poetic_translation(work, lang):
    stanzas = work.get("stanzas")
    if not isinstance(stanzas, list):
        return ""
    parts = []
    for stanza in stanzas:
        if not isinstance(stanza, dict):
            continue
        text = stanza_poetic_text(stanza, lang)
        if text:
            parts.append(text)
    return "\n\n".join(parts)


def work_translation_text(work, lang, is_bulleh):
    raw = first_truthy(work, TRANSLATION_KEYS[lang])
    if raw:
        return raw if isinstance(raw, str) else str(raw)
    if is_bulleh:
        return joined_poetic_translation(work, lang)
    stanzas = work.get("stanzas")
    if isinstance(stanzas, list) and stanzas:
        return joined_poetic_translation(work, lang)
    return ""


def explicit_line_translations(work, lang, line_count, rows=None):
    raw = work.get(LINE_TRANSLATION_KEYS[lang])
    if not isinstance(raw, list) or len(raw) != line_count:
        return None
    values = ["" if value is None else str(value) for value in raw]
    if rows is not None:
        for row, value in zip(rows, values):
            if not row.get("structural") and not value.strip():
                return None
    return values


def alignment_info(work, line_count, is_bulleh, rows=None):
    hi_trans = work_translation_text(work, "hi", is_bulleh)
    en_trans = work_translation_text(work, "en", is_bulleh)
    hi_split = split_translation_lines(hi_trans)
    en_split = split_translation_lines(en_trans)
    can_pair = isinstance(work.get("lines"), list) and len(work.get("lines")) == line_count

    hi_lines = explicit_line_translations(work, "hi", line_count, rows)
    en_lines = explicit_line_translations(work, "en", line_count, rows)
    hi_paired = False
    en_paired = False

    if hi_lines is None and len(hi_split) == line_count and line_count >= 0:
        hi_lines = hi_split[:]
    elif hi_lines is None and can_pair and len(hi_split) == line_count * 2:
        hi_lines = pair_translation_lines(hi_split)
        hi_paired = True

    if en_lines is None and len(en_split) == line_count and line_count >= 0:
        en_lines = en_split[:]
    elif en_lines is None and can_pair and len(en_split) == line_count * 2:
        en_lines = pair_translation_lines(en_split)
        en_paired = True

    if (hi_lines is None or en_lines is None) and is_bulleh:
        stanzas = work.get("stanzas")
        if isinstance(stanzas, list) and stanzas:
            hi_all = []
            en_all = []
            hi_ok = True
            en_ok = True
            for stanza in stanzas:
                if not isinstance(stanza, dict):
                    hi_ok = en_ok = False
                    continue
                stanza_lines = stanza.get("lines")
                count = len(stanza_lines) if isinstance(stanza_lines, list) else 0
                ph_raw = stanza.get("poetic_hindi")
                pe_raw = stanza.get("poetic_english")
                if isinstance(ph_raw, list):
                    ph = [str(item) for item in ph_raw]
                elif ph_raw:
                    ph = split_translation_lines(ph_raw)
                else:
                    ph = []
                if isinstance(pe_raw, list):
                    pe = [str(item) for item in pe_raw]
                elif pe_raw:
                    pe = split_translation_lines(pe_raw)
                else:
                    pe = []
                if len(ph) == count and count > 0:
                    hi_all.extend(ph)
                else:
                    hi_ok = False
                if len(pe) == count and count > 0:
                    en_all.extend(pe)
                else:
                    en_ok = False
            if hi_ok and len(hi_all) == line_count:
                hi_lines = hi_all
                hi_paired = False
            if en_ok and len(en_all) == line_count:
                en_lines = en_all
                en_paired = False

    return {
        "hi_fallback": hi_lines is None,
        "en_fallback": en_lines is None,
        "hi_paired": hi_paired,
        "en_paired": en_paired,
    }


def extract_rows(work, is_bulleh, uid, fs):
    rows = []
    if is_bulleh:
        stanzas = work.get("stanzas")
        if not isinstance(stanzas, list):
            fs.add("invalid_structure_works", uid, sample="missing stanzas list")
            return rows
        for stanza_index, stanza in enumerate(stanzas):
            if not isinstance(stanza, dict):
                fs.add(
                    "invalid_structure_works",
                    uid,
                    sample=f"stanza {stanza_index + 1} is not an object",
                )
                continue
            lines = stanza.get("lines")
            if not isinstance(lines, list):
                fs.add(
                    "invalid_structure_works",
                    uid,
                    sample=f"stanza {stanza_index + 1} missing lines list",
                )
                continue
            for line_index, line in enumerate(lines):
                if not isinstance(line, dict):
                    fs.add(
                        "invalid_structure_works",
                        uid,
                        sample=f"stanza {stanza_index + 1} line {line_index + 1} is not an object",
                    )
                    continue
                original = "" if line.get("original") is None else str(line.get("original"))
                hi = "" if line.get("hindi_gloss") is None else str(line.get("hindi_gloss"))
                en = "" if line.get("english_gloss") is None else str(line.get("english_gloss"))
                rows.append(
                    {
                        "line": original,
                        "hi": hi,
                        "en": en,
                        "loc": f"stanza {stanza_index + 1} line {line_index + 1}",
                        "structural": False,
                    }
                )
        return rows

    lines = work.get("lines")
    if not isinstance(lines, list):
        fs.add("invalid_structure_works", uid, sample="missing lines list")
        return rows
    glosses = {}
    for lang, key in (("hi", "hindi_gloss"), ("en", "english_gloss")):
        raw_glosses = work.get(key)
        if raw_glosses is None:
            raw_glosses = []
        if not isinstance(raw_glosses, list):
            fs.add("invalid_structure_works", uid, sample=f"{key} is not a list")
            raw_glosses = []
        if len(raw_glosses) != len(lines):
            fs.add(
                f"gloss_length_mismatch_{lang}_works",
                uid,
                sample=f"{key} has {len(raw_glosses)} entries for {len(lines)} lines",
            )
        glosses[lang] = raw_glosses
    for index, original in enumerate(lines):
        hi_raw = glosses["hi"][index] if index < len(glosses["hi"]) else ""
        en_raw = glosses["en"][index] if index < len(glosses["en"]) else ""
        rows.append(
            {
                "line": "" if original is None else str(original),
                "hi": "" if hi_raw is None else str(hi_raw),
                "en": "" if en_raw is None else str(en_raw),
                "loc": f"line {index + 1}",
                "structural": False,
            }
        )
    return rows


def check_gloss_line(lang, text, uid, loc, structural, fs, is_kabir):
    if not text.strip():
        if not structural:
            fs.add(
                f"empty_{'hindi' if lang == 'hi' else 'english'}_gloss_lines",
                uid,
                sample={"uid": uid, "loc": loc, "text": ""},
            )
        return

    if lang == "en":
        if DEVANAGARI_RE.search(text):
            fs.add(
                "english_gloss_devanagari_lines",
                uid,
                sample={"uid": uid, "loc": loc, "text": preview(text)},
            )
        if not LATIN_RE.search(text):
            fs.add(
                "english_gloss_no_latin_letters_lines",
                uid,
                sample={"uid": uid, "loc": loc, "text": preview(text)},
            )

    placeholder_pattern = GLOSS_PLACEHOLDER_EN if lang == "en" else GLOSS_PLACEHOLDER_HI
    matches = placeholder_pattern.findall(text)
    if matches:
        accepted = fs.add(
            f"gloss_placeholder_{lang}_lines",
            uid,
            sample={"uid": uid, "loc": loc, "text": preview(text)},
        )
        if accepted:
            fs.info(f"gloss_placeholder_{lang}_tokens", len(matches))

    if has_circular_definition(text, lang, placeholder_pattern):
        fs.add(
            f"circular_definition_{lang}_lines",
            uid,
            sample={"uid": uid, "loc": loc, "text": preview(text)},
        )


class Findings:
    def __init__(self, poet_key, allowlist):
        self.poet_key = poet_key
        self.allowed = defaultdict(set)
        if isinstance(allowlist, dict):
            poet_allow = allowlist.get(poet_key, {})
            if isinstance(poet_allow, dict):
                for category, keys in poet_allow.items():
                    if isinstance(keys, list):
                        self.allowed[category] = {str(key) for key in keys}
        self.metrics = Counter()
        self.failed = set()
        self.works = defaultdict(set)
        self.samples = defaultdict(list)
        self.allowlisted = Counter()
        self.warnings = Counter()
        self.warning_samples = defaultdict(list)

    def is_allowed(self, category, key):
        if key is None:
            return False
        return str(key) in self.allowed.get(category, set())

    def add(self, category, uid=None, value=1, sample=None, key=None):
        allow_key = key if key is not None else uid
        if self.is_allowed(category, allow_key):
            self.allowlisted[category] += 1
            return False
        self.failed.add(category)
        self.metrics[category] += value
        if uid:
            self.works[category].add(uid)
        if sample is not None and len(self.samples[category]) < MAX_SAMPLES:
            self.samples[category].append(sample)
        return True

    def info(self, category, value=1):
        self.metrics[category] += value

    def warn(self, category, value=1, sample=None):
        self.warnings[category] += value
        if sample is not None and len(self.warning_samples[category]) < MAX_SAMPLES:
            self.warning_samples[category].append(sample)

    def failures_json(self):
        result = {}
        for category in sorted(self.failed):
            entry = {"count": self.metrics[category]}
            if self.works[category]:
                entry["works_affected"] = len(self.works[category])
            entry["samples"] = self.samples[category]
            result[category] = entry
        return result

    def warnings_json(self):
        return {
            category: {"count": count, "samples": self.warning_samples[category]}
            for category, count in sorted(self.warnings.items())
        }


def check_dataset_keys(poet_key, manifest_uids, manifest_set, js_map, json_map, fs):
    allowed_js = set()
    allowed_json = set()

    def classify_aliases(mapping, side):
        allowed = set()
        category = f"data_{side}_extra_keys"
        for key in mapping:
            if key in manifest_set:
                continue
            if poet_key == "bulleh_shah" and re.fullmatch(r"\d+", str(key)):
                number = int(key)
                canonical = f"kafi_{number}"
                if canonical in manifest_set:
                    if key in mapping and mapping.get(key) == mapping.get(canonical):
                        allowed.add(key)
                        continue
                    fs.add(
                        "alias_mismatch_keys",
                        key,
                        sample=f"{side} alias {key} does not equal {canonical}",
                    )
                    continue
            fs.add(category, key, sample=f"unexpected {side} key: {key}")
        return allowed

    allowed_js = classify_aliases(js_map, "js")
    allowed_json = classify_aliases(json_map, "json")
    fs.info("allowed_alias_keys_js", len(allowed_js))
    fs.info("allowed_alias_keys_json", len(allowed_json))
    only_js = sorted(allowed_js - allowed_json)
    only_json = sorted(allowed_json - allowed_js)
    for key in only_js:
        fs.add("alias_parity_mismatch_keys", key, sample=f"JS alias only: {key}")
    for key in only_json:
        fs.add("alias_parity_mismatch_keys", key, sample=f"JSON alias only: {key}")

    for uid in manifest_uids:
        if uid not in js_map:
            fs.add("data_js_missing_works", uid, sample={"uid": uid, "text": "missing from JS data"})
        if uid not in json_map:
            fs.add("data_json_missing_works", uid, sample={"uid": uid, "text": "missing from JSON data"})
        if uid in js_map and uid in json_map:
            diff = find_first_diff(js_map[uid], json_map[uid])
            if diff:
                fs.add("js_json_mismatch_works", uid, sample=diff)

    return len(allowed_js & allowed_json)


def validate_translation_types(uid, work, lang, fs):
    for key in TRANSLATION_KEYS[lang]:
        if key in work:
            value = work[key]
            if value not in (None, "") and not isinstance(value, str):
                fs.add(
                    f"invalid_translation_type_{lang}_works",
                    uid,
                    sample=f"{key} is {type(value).__name__}",
                )


def audit_work(uid, work, poet_key, is_bulleh, fs):
    if not isinstance(work, dict):
        fs.add("invalid_structure_works", uid, sample="work is not an object")
        return {"rows": [], "hi_text": "", "en_text": ""}

    rows = extract_rows(work, is_bulleh, uid, fs)
    line_count = len(rows)
    for row in rows:
        if poet_key in ("kabir", "saami"):
            row["structural"] = is_kabir_structural(row["line"])
        structural = row["structural"]
        if poet_key == "saami":
            for fld, val in (("line", row["line"]), ("hi_gloss", row["hi"]), ("en_gloss", row["en"])):
                if ARABIC_RE.search(str(val)):
                    fs.add("arabic_codepoint_leakage", uid, row["loc"], sample=f"{fld}: {preview(val)}")
        check_gloss_line("hi", row["hi"], uid, row["loc"], structural, fs, poet_key in ("kabir", "saami"))
        check_gloss_line("en", row["en"], uid, row["loc"], structural, fs, poet_key in ("kabir", "saami"))

    for lang in ("hi", "en"):
        validate_translation_types(uid, work, lang, fs)
        explicit_key = LINE_TRANSLATION_KEYS[lang]
        if explicit_key in work:
            explicit = work.get(explicit_key)
            label = "hindi" if lang == "hi" else "english"
            if not isinstance(explicit, list):
                fs.add(
                    f"line_translation_length_mismatch_{label}_works",
                    uid,
                    sample=f"{explicit_key} is not a list",
                )
            elif len(explicit) != line_count:
                fs.add(
                    f"line_translation_length_mismatch_{label}_works",
                    uid,
                    sample=f"{explicit_key} has {len(explicit)} entries for {line_count} lines",
                )
            else:
                pattern = GLOSS_PLACEHOLDER_EN if lang == "en" else GLOSS_PLACEHOLDER_HI
                for row, value in zip(rows, explicit):
                    text = "" if value is None else str(value)
                    if row["structural"]:
                        continue
                    if not text.strip():
                        fs.add(
                            f"empty_line_translation_{label}_lines",
                            uid,
                            sample={"uid": uid, "loc": row["loc"], "text": ""},
                        )
                        continue
                    matches = pattern.findall(text)
                    if matches:
                        accepted = fs.add(
                            f"line_translation_placeholder_{label}_lines",
                            uid,
                            sample={"uid": uid, "loc": row["loc"], "text": preview(text)},
                        )
                        if accepted:
                            fs.info(
                                f"line_translation_placeholder_{label}_tokens",
                                len(matches),
                            )
                    if lang == "en" and DEVANAGARI_RE.search(text):
                        fs.add(
                            "english_line_translation_devanagari_lines",
                            uid,
                            sample={"uid": uid, "loc": row["loc"], "text": preview(text)},
                        )

    hi_text = work_translation_text(work, "hi", is_bulleh)
    en_text = work_translation_text(work, "en", is_bulleh)
    placement = {"hi": hi_text, "en": en_text}
    placeholder_pattern = {"hi": GLOSS_PLACEHOLDER_HI, "en": GLOSS_PLACEHOLDER_EN}
    template_pattern = {"hi": GENERATED_TEMPLATE_HI, "en": GENERATED_TEMPLATE_EN}
    label = {"hi": "hindi", "en": "english"}

    for lang in ("hi", "en"):
        text = placement[lang]
        if not text.strip():
            fs.add(
                f"empty_translation_{label[lang]}_works",
                uid,
                sample={"uid": uid, "text": "empty translation"},
            )
        if lang == "en" and DEVANAGARI_RE.search(text):
            fs.add(
                "english_translation_devanagari_works",
                uid,
                sample={"uid": uid, "text": preview(text)},
            )
        matches = placeholder_pattern[lang].findall(text)
        if matches:
            accepted = fs.add(
                f"translation_placeholder_{label[lang]}_works",
                uid,
                sample={"uid": uid, "text": preview(text)},
            )
            if accepted:
                fs.info(f"translation_placeholder_{label[lang]}_tokens", len(matches))
        template_matches = template_pattern[lang].findall(text)
        if template_matches:
            accepted = fs.add(
                f"generated_template_marker_{label[lang]}_works",
                uid,
                sample={"uid": uid, "text": preview(text), "markers": len(template_matches)},
            )
            if accepted:
                fs.info(
                    f"generated_template_marker_{label[lang]}_occurrences",
                    len(template_matches),
                )

    alignment = alignment_info(work, line_count, is_bulleh, rows=rows)
    if alignment["hi_fallback"]:
        fs.add(
            "translation_fallback_hindi_works",
            uid,
            sample={"uid": uid, "text": f"{line_count} verse lines need gloss-line fallback"},
        )
    elif alignment["hi_paired"]:
        fs.info("paired_hindi_translation_works", 1)
    if alignment["en_fallback"]:
        fs.add(
            "translation_fallback_english_works",
            uid,
            sample={"uid": uid, "text": f"{line_count} verse lines need gloss-line fallback"},
        )
    elif alignment["en_paired"]:
        fs.info("paired_english_translation_works", 1)

    return {"rows": rows, "hi_text": hi_text, "en_text": en_text}


def classify_heading(heading):
    plain = heading.lower()
    if "english" in plain and ("gloss" in plain or "word-by-word" in plain):
        return "en_gloss"
    if ("हिन्दी" in heading or "हिंदी" in heading) and "शब्दार्थ" in heading:
        return "hi_gloss"
    return "other"


def audit_content(poet_key, cfg, manifest_uids, work_results, fs):
    content_dir = ROOT / cfg["content_dir"]
    files = sorted(content_dir.glob("*.md")) if content_dir.is_dir() else []
    if not files:
        fs.add(
            "content_files_missing",
            sample=f"no Markdown editions in {cfg['content_dir']}",
        )
        return
    fs.info("content_files", len(files))

    raw_texts = []
    for path in files:
        try:
            raw_texts.append((path, path.read_text(encoding="utf-8")))
        except OSError as exc:
            fs.add("content_read_error", sample=f"{path}: {exc}")
    if not raw_texts:
        return
    plain_corpus = markdown_plain("\n".join(text for _, text in raw_texts))
    if poet_key == "saami":
        for path, text in raw_texts:
            if ARABIC_RE.search(text):
                fs.add("content_arabic_leakage", sample=str(path.name))

    for uid in manifest_uids:
        result = work_results.get(uid)
        if not result:
            continue
        work = result["work"]
        if cfg["schema"] == "bulleh":
            stanzas = work.get("stanzas") if isinstance(work.get("stanzas"), list) else []
            for lang in ("hi", "en"):
                missing_text = None
                for stanza in stanzas:
                    if not isinstance(stanza, dict):
                        continue
                    text = normalized_text(stanza_poetic_text(stanza, lang))
                    if text and text not in plain_corpus:
                        missing_text = text
                        break
                if missing_text is not None:
                    fs.add(
                        f"content_parity_translation_{lang}_missing_works",
                        uid,
                        sample={"uid": uid, "text": preview(missing_text)},
                    )
        else:
            for lang in ("hi", "en"):
                text = normalized_text(result[f"{lang}_text"])
                if text and text not in plain_corpus:
                    fs.add(
                        f"content_parity_translation_{lang}_missing_works",
                        uid,
                        sample={"uid": uid, "text": preview(text)},
                    )

        for lang in ("hi", "en"):
            for row in result["rows"]:
                gloss = normalized_text(row[lang])
                if not gloss:
                    continue
                if gloss not in plain_corpus:
                    fs.add(
                        f"content_parity_gloss_{lang}_missing_works",
                        uid,
                        sample={"uid": uid, "loc": row["loc"], "text": preview(gloss)},
                    )
                    break

    for path, text in raw_texts:
        section = "other"
        in_fence = False
        for line_number, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            heading_match = HEADING_RE.match(line)
            if heading_match and not in_fence:
                section = classify_heading(heading_match.group(1))
                continue

            sample_prefix = f"{path.name}:{line_number}"
            matches = GENERATED_TEMPLATE_HI.findall(line)
            if matches:
                accepted = fs.add(
                    "content_generated_marker_hi_lines",
                    sample=f"{sample_prefix}: {preview(line)}",
                )
                if accepted:
                    fs.info("content_generated_marker_hi_occurrences", len(matches))
            matches = GENERATED_TEMPLATE_EN.findall(line)
            if matches:
                accepted = fs.add(
                    "content_generated_marker_en_lines",
                    sample=f"{sample_prefix}: {preview(line)}",
                )
                if accepted:
                    fs.info("content_generated_marker_en_occurrences", len(matches))

            en_payload = None
            hi_payload = None
            en_match = ENGLISH_INLINE_GLOSS_RE.match(line)
            hi_match = HINDI_INLINE_GLOSS_RE.match(line)
            if en_match:
                en_payload = en_match.group(1)
            elif hi_match:
                hi_payload = hi_match.group(1)
            elif in_fence:
                if section == "en_gloss":
                    en_payload = line
                elif section == "hi_gloss":
                    hi_payload = line

            if en_payload is not None and en_payload.strip():
                if DEVANAGARI_RE.search(en_payload):
                    fs.add(
                        "content_english_gloss_devanagari_lines",
                        sample=f"{sample_prefix}: {preview(en_payload)}",
                    )
                if not LATIN_RE.search(en_payload):
                    fs.add(
                        "content_english_gloss_no_latin_lines",
                        sample=f"{sample_prefix}: {preview(en_payload)}",
                    )
                matches = GLOSS_PLACEHOLDER_EN.findall(en_payload)
                if matches:
                    accepted = fs.add(
                        "content_english_gloss_placeholder_lines",
                        sample=f"{sample_prefix}: {preview(en_payload)}",
                    )
                    if accepted:
                        fs.info("content_english_gloss_placeholder_tokens", len(matches))

            if hi_payload is not None and hi_payload.strip():
                matches = GLOSS_PLACEHOLDER_HI.findall(hi_payload)
                if matches:
                    accepted = fs.add(
                        "content_hindi_gloss_placeholder_lines",
                        sample=f"{sample_prefix}: {preview(hi_payload)}",
                    )
                    if accepted:
                        fs.info("content_hindi_gloss_placeholder_tokens", len(matches))


def check_duplicate_translations(uid_texts, lang, fs):
    groups = defaultdict(list)
    for uid, text in uid_texts:
        key = normalized_text(text)
        if key:
            groups[key].append(uid)
    category = f"duplicate_{'hindi' if lang == 'hi' else 'english'}_translation_groups"
    works_info = f"duplicate_{'hindi' if lang == 'hi' else 'english'}_translation_works"
    for key, uids in sorted(groups.items(), key=lambda item: (-len(item[1]), item[0])):
        if len(uids) < 2:
            continue
        group_key = "|".join(sorted(uids))
        accepted = fs.add(
            category,
            key=group_key,
            sample={"uids": uids, "text": preview(key)},
        )
        if accepted:
            fs.info(works_info, len(uids))


def audit_poet(poet_key, cfg, allowlist, strict):
    fs = Findings(poet_key, allowlist)
    report = {
        "label": cfg["label"],
        "schema": cfg["schema"],
        "expected_works": cfg["expected_works"],
        "manifest_works": 0,
        "manifest_duplicate_uids": 0,
        "data_js_canonical_works": 0,
        "data_json_canonical_works": 0,
        "allowed_alias_keys": 0,
        "total_lines": 0,
        "structural_lines": 0,
        "verse_lines": 0,
        "content_files": 0,
        "metrics": {},
        "failures": {},
        "warnings": {},
        "allowlisted_issues": {},
        "passed": False,
    }

    try:
        manifest_path = ROOT / cfg["manifest"]
        manifest_uids, duplicate_manifest = load_manifest(
            manifest_path, cfg["manifest_global"]
        )
        if cfg.get("data_js_chunked"):
            js_map, duplicate_js = load_chunked_js_dir(
                ROOT / cfg["data_js"], cfg["data_js_global"]
            )
        else:
            js_raw = load_js_assignment(ROOT / cfg["data_js"], cfg["data_js_global"])
            js_map, duplicate_js = normalize_dataset(js_raw, str(ROOT / cfg["data_js"]))
        json_raw = load_json_file(ROOT / cfg["data_json"])
        json_map, duplicate_json = normalize_dataset(json_raw, str(ROOT / cfg["data_json"]))

        unique_manifest = sorted(set(manifest_uids), key=manifest_uids.index)
        manifest_set = set(unique_manifest)
        report["manifest_works"] = len(unique_manifest)
        report["manifest_duplicate_uids"] = len(duplicate_manifest)
        for uid in duplicate_manifest:
            fs.add("manifest_duplicate_uids", uid, sample=f"duplicate manifest uid: {uid}")
        if len(unique_manifest) != cfg["expected_works"]:
            fs.add(
                "manifest_count_mismatch_works",
                sample=f"expected {cfg['expected_works']}, found {len(unique_manifest)}",
            )
        for uid in duplicate_js:
            fs.add("data_js_duplicate_uids", uid, sample=f"duplicate JS uid: {uid}")
        for uid in duplicate_json:
            fs.add("data_json_duplicate_uids", uid, sample=f"duplicate JSON uid: {uid}")

        report["data_js_canonical_works"] = sum(
            1 for uid in unique_manifest if uid in js_map
        )
        report["data_json_canonical_works"] = sum(
            1 for uid in unique_manifest if uid in json_map
        )
        report["allowed_alias_keys"] = check_dataset_keys(
            poet_key, unique_manifest, manifest_set, js_map, json_map, fs
        )

        is_bulleh = cfg["schema"] == "bulleh"
        work_results = {}
        hi_texts = []
        en_texts = []
        total_lines = 0
        structural_lines = 0
        for uid in unique_manifest:
            work = js_map.get(uid)
            if not isinstance(work, dict):
                continue
            result = audit_work(uid, work, poet_key, is_bulleh, fs)
            result["work"] = work
            work_results[uid] = result
            total_lines += len(result["rows"])
            structural_rows = sum(1 for row in result["rows"] if row["structural"])
            structural_lines += structural_rows
            hi_texts.append((uid, result["hi_text"]))
            en_texts.append((uid, result["en_text"]))

        report["total_lines"] = total_lines
        report["structural_lines"] = structural_lines
        report["verse_lines"] = total_lines - structural_lines

        check_duplicate_translations(hi_texts, "hi", fs)
        check_duplicate_translations(en_texts, "en", fs)
        audit_content(poet_key, cfg, unique_manifest, work_results, fs)
    except AuditLoadError as exc:
        fs.add("load_error", sample=str(exc))
    except Exception as exc:
        fs.add("audit_exception", sample=f"{type(exc).__name__}: {exc}")

    failing_categories = set(fs.failed)
    if strict:
        failing_categories.update(fs.warnings)
    report["passed"] = not failing_categories
    report["metrics"] = dict(sorted(fs.metrics.items()))
    report["failures"] = fs.failures_json()
    report["warnings"] = fs.warnings_json()
    report["allowlisted_issues"] = {
        category: count for category, count in sorted(fs.allowlisted.items()) if count
    }
    report["content_files"] = fs.metrics.get("content_files", 0)
    return report


def normalize_allowlist(raw):
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        raise ValueError("allowlist root must be a JSON object")
    source = raw.get("allow", raw)
    if not isinstance(source, dict):
        raise ValueError("allowlist 'allow' section must be an object")
    result = {}
    for poet_key, categories in source.items():
        if not isinstance(categories, dict):
            raise ValueError(f"allowlist for {poet_key} must be an object")
        normalized = {}
        for category, keys in categories.items():
            if not isinstance(keys, list):
                raise ValueError(
                    f"allowlist keys for {poet_key}.{category} must be a list"
                )
            normalized[category] = [str(key) for key in keys]
        result[poet_key] = normalized
    return result


def resolve_poets(requested):
    if not requested:
        return list(POETS)
    selected = []
    for value in requested:
        if value == "all":
            for key in POETS:
                if key not in selected:
                    selected.append(key)
            continue
        for name in value.split(","):
            name = name.strip()
            if not name:
                continue
            key = POET_ALIASES.get(name)
            if key is None:
                raise ValueError(f"unknown poet '{name}'")
            if key not in selected:
                selected.append(key)
    return selected or list(POETS)


def format_sample(sample):
    if isinstance(sample, dict):
        parts = []
        if "uid" in sample:
            parts.append(f"uid={sample['uid']}")
        if "uids" in sample:
            parts.append("uids=" + ",".join(sample["uids"]))
        if "loc" in sample:
            parts.append(str(sample["loc"]))
        if "markers" in sample:
            parts.append(f"markers={sample['markers']}")
        if "path" in sample:
            parts.append(f"path={sample['path']}")
        if "text" in sample:
            parts.append(f"text={sample['text']}")
        if "js" in sample or "json" in sample:
            parts.append(f"js={sample.get('js', '')} | json={sample.get('json', '')}")
        return "; ".join(parts)
    return str(sample)


def render_text(report, summary_only=False):
    lines = []
    checked = len(report["poets"])
    total_works = report["summary"]["canonical_works_total"]
    lines.append(
        f"Translation audit: {total_works}/{EXPECTED_TOTAL_WORKS} canonical works across {checked} poet(s)"
    )
    for poet_key, poet_report in report["poets"].items():
        status = "PASS" if poet_report["passed"] else "FAIL"
        failed = poet_report["failures"]
        lines.append(
            f"{status} {poet_key}: {poet_report['manifest_works']} works, "
            f"{poet_report['total_lines']} lines, {len(failed)} failing checks"
        )
        if summary_only:
            if failed:
                lines.append("  " + ", ".join(sorted(failed)))
            continue
        for category in sorted(failed):
            entry = failed[category]
            detail = f"count={entry['count']}"
            if "works_affected" in entry:
                detail += f", works={entry['works_affected']}"
            lines.append(f"  - {category}: {detail}")
            for sample in entry.get("samples", [])[:3]:
                lines.append(f"      {format_sample(sample)}")
        warnings = poet_report.get("warnings", {})
        for category in sorted(warnings):
            lines.append(f"  ! warning {category}: count={warnings[category]['count']}")
    lines.append(
        f"RESULT: {'PASS' if report['passed'] else 'FAIL'} "
        f"({report['summary']['poets_passed']} passed, {report['summary']['poets_failed']} failed)"
    )
    return "\n".join(lines)


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Audit canonical translations, glosses, alignment and Markdown content.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Poets: bulleh_shah (aliases: bulleh, kafian), sant_ravidas (ravidas), "
            "sheikh_farid (farid), meerabai (mirabai), kabir."
        ),
    )
    parser.add_argument(
        "--poet",
        action="append",
        metavar="NAME",
        help="audit one poet (repeatable or comma-separated); default: all five",
    )
    parser.add_argument(
        "--json",
        metavar="PATH",
        help="write the full JSON report to PATH; use '-' for JSON only on stdout",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="print one status line and failing category names per poet",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat warnings as failures",
    )
    parser.add_argument(
        "--allowlist",
        metavar="PATH",
        help=f"JSON allowlist file (default: {DEFAULT_ALLOWLIST.relative_to(ROOT)} if present)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(add_help=False)
    args = parse_args(argv)
    try:
        selected = resolve_poets(args.poet)
    except ValueError as exc:
        parser.error(str(exc))

    allowlist = {}
    allowlist_path = None
    if args.allowlist:
        allowlist_path = Path(args.allowlist)
        if not allowlist_path.is_file():
            parser.error(f"allowlist not found: {allowlist_path}")
    elif DEFAULT_ALLOWLIST.is_file():
        allowlist_path = DEFAULT_ALLOWLIST
    if allowlist_path is not None:
        try:
            raw_allowlist = json.loads(allowlist_path.read_text(encoding="utf-8"))
            allowlist = normalize_allowlist(raw_allowlist)
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            parser.error(f"invalid allowlist {allowlist_path}: {exc}")

    reports = {}
    for poet_key in selected:
        reports[poet_key] = audit_poet(poet_key, POETS[poet_key], allowlist, args.strict)

    passed_count = sum(1 for item in reports.values() if item["passed"])
    total_manifest = sum(item["manifest_works"] for item in reports.values())
    canonical_total = sum(item["data_js_canonical_works"] for item in reports.values())
    report = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "root": str(ROOT),
        "strict": bool(args.strict),
        "expected_total_works": EXPECTED_TOTAL_WORKS,
        "allowlist": str(allowlist_path) if allowlist_path else None,
        "passed": all(item["passed"] for item in reports.values()),
        "poets": reports,
        "summary": {
            "poets_checked": len(reports),
            "poets_passed": passed_count,
            "poets_failed": len(reports) - passed_count,
            "manifest_works_total": total_manifest,
            "canonical_js_works_total": canonical_total,
            "canonical_works_total": total_manifest if len(selected) == len(POETS) else total_manifest,
            "failed_checks": {
                poet_key: sorted(item["failures"]) for poet_key, item in reports.items() if item["failures"]
            },
        },
    }

    if args.json == "-":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_text(report, summary_only=args.summary))
        if args.json:
            output_path = Path(args.json)
            try:
                if output_path.parent and str(output_path.parent) not in ("", "."):
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_text(
                    json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
            except OSError as exc:
                print(f"error: cannot write JSON report {output_path}: {exc}", file=sys.stderr)
                return 2
            print(f"Wrote JSON report: {output_path}")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
