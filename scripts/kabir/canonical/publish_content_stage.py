# -*- coding: utf-8 -*-
"""Deterministic Phase 4.3 staged Markdown volume compiler for Kabir Option A.

Reads the completed canonical dataset (``data/kabir/canonical/kabir_canonical.json``)
and renders application-ready staged Markdown volumes under
``data/kabir/canonical/staged/content/kabir/`` using the exact corrected
volume titles, claims, counts, scope labels, and policies from
``metadata.published_volumes`` / ``metadata.scope_labels``.

Every volume contains:

* corrected title, bilingual introduction, edition counts, and scope policy;
* a canonical-order table of contents whose relative anchor links resolve to
  one unique entry anchor per work (legacy ``genre-id`` anchor names);
* per-entry canonical UID/scope/order/origin metadata and supplemental scope
  section banners/labels;
* attribution footnotes for attributed saloks (Nama, Guru Amar Das, Ravidas);
* editorial frontmatter blocks and source-heading metadata;
* original verse, aligned Hindi/English glosses, work translations (derived
  from aligned line translations where needed), and commentary;
* all work/composition notes and variants as referenced Markdown footnotes;
* no stale 935-sakhi / 407-pad / legacy-total claims.

It also writes a deterministic parity report at
``data/kabir/canonical/content_stage_report.json``. Published files under
``content/kabir/`` are never modified.

Usage:
    python3 -m scripts.kabir.canonical.publish_content_stage
    python3 -m scripts.kabir.canonical.publish_content_stage --check
    python3 scripts/kabir/canonical/publish_content_stage.py --check
    python3 scripts/kabir/06_compile_kabir_markdown.py --check
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import build_canonical, schema as S  # noqa: E402

CANONICAL_PATH = ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
CANONICAL_SHA256 = (
    "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66"
)
STAGE_ROOT = ROOT / "data" / "kabir" / "canonical" / "staged"
CONTENT_STAGE_DIR = STAGE_ROOT / "content" / "kabir"
REPORT_PATH = ROOT / "data" / "kabir" / "canonical" / "content_stage_report.json"
LIVE_ROOT = ROOT / "content"
LIVE_CONTENT_DIR = LIVE_ROOT / "kabir"

SCHEMA_VERSION = S.SCHEMA_VERSION
GENERATOR = "scripts.kabir.canonical.publish_content_stage"
REPORT_NAME = "content_stage_report"

POET = "sant-kabir"
POET_NAME = "संत कबीर दास"
GENRE_ORDER = tuple(S.WORK_GENRES)
GENRE_PREFIX = {
    "shabad": "shabad",
    "salok": "salok",
    "doha": "doha",
    "ramaini": "ramaini",
    "sakhi": "sakhi",
    "pad": "pad",
}
GENRE_LABELS = {
    "shabad": "शब्द",
    "salok": "सलोक",
    "doha": "दोहा",
    "ramaini": "रमैणी",
    "sakhi": "साखी अंग",
    "pad": "पद राग",
}
LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
SCOPE_ORDER = tuple(S.SCOPES)
VOLUME_SUBTITLE = (
    "त्रिभाषी अध्ययन संस्करण: मूल देवनागरी, पदच्छेद, शब्दार्थ, "
    "काव्यानुवाद एवं दार्शनिक मीमांसा"
)
CANONICAL_CORE_SCOPE_LABEL = "मूल पाठ / Canonical Core"
FORBIDDEN_STALE_TOKENS = (
    "935",
    "407",
    "562",
    "Complete 149",
    "149 शब्द",
    "Complete 245",
    "245 सलोक",
    "Complete 84",
    "84 अमर दोहे",
    "Complete 17 Pad Raags",
)
ANCHOR_RE = re.compile(r'<a name="([^"]+)"></a>')
TOC_LINK_RE = re.compile(r"\]\(#([^)]+)\)")
FOOTNOTE_REF_RE = re.compile(r"\[\^([^\]]+)\](?!:)")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^([^\]]+)\]:", re.MULTILINE)

CHECK_KEYS = (
    "canonical_source_pinned",
    "volumes_match_published_metadata",
    "corrected_titles_and_counts",
    "toc_anchor_links_resolve",
    "footnote_references_resolve",
    "attribution_footnotes_present",
    "supplemental_scope_labels_present",
    "notes_rendered_as_footnotes",
    "variants_rendered_as_footnotes",
    "editorial_frontmatter_rendered",
    "source_headings_rendered",
    "stale_claims_absent",
    "canonical_content_parity",
)


class ContentStageError(ValueError):
    """Raised when canonical input or staged Markdown output is invalid."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ContentStageError(message)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_text(text: str) -> str:
    return _sha256_bytes(text.encode("utf-8"))


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _relative_default(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _json_payload(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2)


def serialize_report(report: Mapping[str, Any]) -> str:
    return _json_payload(report) + "\n"


def serialize_markdown(text: str) -> str:
    return text.rstrip("\n") + "\n"


def load_canonical(path: Path | None = None) -> dict[str, Any]:
    source_path = CANONICAL_PATH if path is None else Path(path)
    _require(source_path.is_file(), f"canonical dataset missing: {source_path}")
    digest = _sha256_file(source_path)
    _require(
        digest == CANONICAL_SHA256,
        "canonical dataset hash mismatch: "
        f"expected {CANONICAL_SHA256}, found {digest}",
    )
    try:
        document = json.loads(source_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ContentStageError(f"cannot parse canonical dataset: {exc}") from exc
    try:
        build_canonical.validate_canonical_document(document)
    except (build_canonical.CanonicalBuildError, S.SchemaError) as exc:
        raise ContentStageError(str(exc)) from exc
    return document


def _work_note_count(work: Mapping[str, Any]) -> int:
    return len(work["notes"]) + sum(
        len(composition["notes"]) for composition in work["compositions"]
    )


def _work_variant_count(work: Mapping[str, Any]) -> int:
    return len(work["variants"]) + sum(
        len(composition["variants"]) for composition in work["compositions"]
    )


def _work_attribution_count(work: Mapping[str, Any]) -> int:
    return 1 if work.get("attribution") else 0


def _work_frontmatter_count(work: Mapping[str, Any]) -> int:
    return len(work.get("editorial_frontmatter", []))


def _work_source_heading_count(work: Mapping[str, Any]) -> int:
    return sum(
        len(composition.get("source_headings", []))
        for composition in work["compositions"]
    )


def _scope_label(metadata: Mapping[str, Any], scope: str) -> str:
    if scope == "canonical_core":
        return CANONICAL_CORE_SCOPE_LABEL
    labels = metadata.get("scope_labels", {}).get(scope)
    _require(
        isinstance(labels, Mapping)
        and isinstance(labels.get("title_hi"), str)
        and bool(labels["title_hi"])
        and isinstance(labels.get("title_en"), str)
        and bool(labels["title_en"]),
        f"missing bilingual scope label for {scope!r}",
    )
    return f"{labels['title_hi']} / {labels['title_en']}"


def _non_core_label(metadata: Mapping[str, Any], scope: str) -> str:
    labels = metadata["scope_labels"][scope]
    return f"{labels['title_hi']} / {labels['title_en']}"


def _escape_table_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\r\n", " ").replace("\n", " ")


def _code_block(text: str, language: str = "text") -> str:
    fence = "```"
    while fence in text:
        fence += "`"
    return f"{fence}{language}\n{text}\n{fence}"


def _inline_single_line(text: str) -> str:
    return text.replace("\r\n", " ").replace("\n", " ")


def _footnote_continuation(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\n", "  \n    ")


def _footnote_definition(fid: str, body: str) -> str:
    return f"[^{fid}]: {_footnote_continuation(body)}"


def _footnote_id(kind: str, owner: str, index: int | None, used: set[str]) -> str:
    clean = re.sub(r"[^A-Za-z0-9_-]", "-", owner)
    if index is None:
        fid = f"{kind}-{clean}"
    else:
        fid = f"{kind}-{clean}-{index}"
    _require(fid not in used, f"duplicate footnote id {fid!r}")
    used.add(fid)
    return fid


def _flatten_composition_lines(
    work: Mapping[str, Any], field: str
) -> list[str]:
    values: list[str] = []
    for composition in work["compositions"]:
        field_values = composition[field]
        _require(
            isinstance(field_values, list)
            and len(field_values) == len(composition["lines"]),
            f"work {work['uid']!r} composition "
            f"{composition['composition_id']!r} field {field!r} is not "
            "line-aligned",
        )
        values.extend(field_values)
    return values


def _validate_content_source(document: Any) -> dict[str, Any]:
    try:
        build_canonical.validate_canonical_document(document)
    except (build_canonical.CanonicalBuildError, S.SchemaError) as exc:
        raise ContentStageError(str(exc)) from exc
    _require(
        isinstance(document, Mapping),
        "canonical dataset must be an object",
    )
    metadata = document.get("metadata")
    _require(
        isinstance(metadata, Mapping),
        "canonical metadata must be an object",
    )
    _require(metadata.get("poet") == POET, "canonical metadata poet mismatch")
    _require(
        metadata.get("poet_name") == POET_NAME,
        "canonical metadata poet_name mismatch",
    )
    _require(
        metadata.get("genre_labels") == GENRE_LABELS,
        "canonical metadata genre_labels mismatch",
    )
    scope_policy = metadata.get("scope_policy")
    _require(
        isinstance(scope_policy, Mapping),
        "canonical metadata scope_policy must be an object",
    )
    volumes = metadata.get("published_volumes")
    _require(
        isinstance(volumes, list) and len(volumes) == len(GENRE_ORDER),
        "canonical published_volumes must contain six volumes",
    )
    _require(
        [volume.get("order") for volume in volumes]
        == list(range(1, len(GENRE_ORDER) + 1)),
        "published_volumes order must be 1..6",
    )
    _require(
        [volume.get("genre") for volume in volumes] == list(GENRE_ORDER),
        "published_volumes genre order mismatch",
    )
    works_by_genre: dict[str, list[dict[str, Any]]] = {
        genre: [] for genre in GENRE_ORDER
    }
    for work in document["works"]:
        works_by_genre[work["genre"]].append(work)

    seen_files: set[str] = set()
    for volume in volumes:
        genre = volume["genre"]
        works = works_by_genre[genre]
        for field in (
            "file",
            "work_grouping",
            "volume_title",
            "volume_claim_hi",
            "volume_claim_en",
        ):
            _require(
                isinstance(volume.get(field), str) and bool(volume[field]),
                f"published volume {genre!r} missing non-empty {field!r}",
            )
        file_path = volume["file"]
        posix = PurePosixPath(file_path)
        _require(
            posix.parts[:2] == ("content", "kabir")
            and posix.suffix == ".md"
            and ".." not in posix.parts
            and len(posix.parts) == 3,
            f"invalid published volume path {file_path!r}",
        )
        _require(file_path not in seen_files, f"duplicate volume file {file_path!r}")
        seen_files.add(file_path)

        _require(
            len(works) == volume.get("work_count"),
            f"volume {genre!r} work_count disagrees with canonical works",
        )
        compositions = sum(len(work["compositions"]) for work in works)
        main_lines = sum(len(work["lines"]) for work in works)
        notes = sum(_work_note_count(work) for work in works)
        variants = sum(_work_variant_count(work) for work in works)
        _require(
            compositions == volume.get("composition_count"),
            f"volume {genre!r} composition_count disagrees with works",
        )
        _require(
            main_lines == volume.get("main_line_count"),
            f"volume {genre!r} main_line_count disagrees with works",
        )
        _require(
            notes == volume.get("note_count"),
            f"volume {genre!r} note_count disagrees with works",
        )
        _require(
            variants == volume.get("variant_count"),
            f"volume {genre!r} variant_count disagrees with works",
        )
        actual_work_scopes = {
            scope: sum(1 for work in works if work["scope"] == scope)
            for scope in SCOPE_ORDER
            if any(work["scope"] == scope for work in works)
        }
        declared_work_scopes = {
            scope: count
            for scope, count in volume.get("work_counts_by_scope", {}).items()
            if count
        }
        _require(
            actual_work_scopes == declared_work_scopes,
            f"volume {genre!r} work scope counts disagree with metadata",
        )
        actual_composition_scopes = {
            scope: sum(
                len(work["compositions"])
                for work in works
                if work["scope"] == scope
            )
            for scope in SCOPE_ORDER
            if any(work["scope"] == scope for work in works)
        }
        declared_composition_scopes = {
            scope: count
            for scope, count in volume.get(
                "composition_counts_by_scope", {}
            ).items()
            if count
        }
        _require(
            actual_composition_scopes == declared_composition_scopes,
            f"volume {genre!r} composition scope counts disagree with metadata",
        )
        orders = [work["canonical_order"] for work in works]
        _require(
            orders == list(range(1, len(works) + 1)),
            f"volume {genre!r} canonical orders must be contiguous 1..N",
        )
        for position, work in enumerate(works, start=1):
            _require(
                work["canonical_order"] == position == orders[position - 1],
                f"volume {genre!r} work order mismatch",
            )
            _require(
                work["genre"] == genre,
                f"work {work['uid']!r} genre disagrees with volume",
            )
            scope = work["scope"]
            _require(scope in SCOPE_ORDER, f"invalid scope {scope!r}")
            if scope != "canonical_core":
                _require(
                    isinstance(scope_policy.get(scope), str)
                    and bool(scope_policy[scope]),
                    f"missing scope policy for {scope!r}",
                )
                _non_core_label(metadata, scope)
            _require(
                isinstance(work.get("theme"), str) and bool(work["theme"]),
                f"work {work['uid']!r} missing theme",
            )
            _require(
                isinstance(work.get("theme_en"), str) and bool(work["theme_en"]),
                f"work {work['uid']!r} missing theme_en",
            )
            _require(
                isinstance(work.get("commentary"), str)
                and bool(work["commentary"]),
                f"work {work['uid']!r} missing commentary",
            )
            flat_lines: list[str] = []
            for composition in work["compositions"]:
                _require(
                    isinstance(composition.get("lines"), list)
                    and bool(composition["lines"]),
                    f"composition {composition.get('composition_id')!r} has no lines",
                )
                _require(
                    all(
                        isinstance(line, str) and bool(line.strip())
                        for line in composition["lines"]
                    ),
                    f"composition {composition.get('composition_id')!r} has empty lines",
                )
                flat_lines.extend(composition["lines"])
                for field in LINE_CONTENT_FIELDS:
                    values = composition[field]
                    _require(
                        isinstance(values, list)
                        and len(values) == len(composition["lines"])
                        and all(
                            isinstance(value, str) and bool(value.strip())
                            for value in values
                        ),
                        f"composition {composition.get('composition_id')!r} "
                        f"field {field!r} has invalid aligned content",
                    )
            _require(
                work["lines"] == flat_lines,
                f"work {work['uid']!r} flat lines disagree with compositions",
            )

    all_works = sum(len(works) for works in works_by_genre.values())
    _require(
        all_works == len(document["works"])
        == S.TARGET_READER_WORK_TOTAL,
        "canonical works are not fully accounted by published volumes",
    )
    return {"volumes": volumes, "works_by_genre": works_by_genre}


def _format_attribution(attribution: Mapping[str, Any]) -> str:
    author = _inline_single_line(str(attribution.get("author", "")))
    note = _inline_single_line(str(attribution.get("note", "")))
    evidence = _inline_single_line(str(attribution.get("evidence", "")))
    parts = [f"**श्रेय / Attribution — {author}**"]
    if note:
        parts.append(note)
    if evidence:
        parts.append(f"प्रमाण / Evidence: `{evidence}`")
    return " · ".join(parts)


def _format_note(note: Mapping[str, Any]) -> str:
    kind = str(note.get("kind", "note"))
    text = str(note.get("text", ""))
    source = str(note.get("source_ref", ""))
    body = f"**टिप्पणी / Note ({kind})** — {text}"
    if source:
        body += f" · स्रोत / Source: `{source}`"
    return body


def _format_variant(variant: Mapping[str, Any]) -> str:
    kind = str(variant.get("kind", "variant"))
    meta: list[str] = []
    if variant.get("related_to"):
        meta.append(f"related_to: `{variant['related_to']}`")
    if variant.get("note_ref"):
        meta.append(f"note_ref: `{variant['note_ref']}`")
    if variant.get("pad_number") is not None:
        meta.append(f"pad_number: {variant['pad_number']}")
    if variant.get("note"):
        meta.append(f"note: {variant['note']}")
    if variant.get("source_ref"):
        meta.append(f"source: `{variant['source_ref']}`")
    end_marker = variant.get("end_marker")
    if isinstance(end_marker, Mapping) and end_marker.get("raw"):
        meta.append(f"end_marker: `{end_marker['raw']}`")
    head = f"**पाठांतर / Variant ({kind})**"
    if meta:
        head += " — " + "; ".join(meta)
    text = str(variant.get("text", ""))
    return f"{head}\n\n{text}"


def _work_translations(work: Mapping[str, Any]) -> tuple[str, str]:
    hi_translation = work.get("hindi_translation")
    if hi_translation is None:
        hi_translation = "\n".join(
            _flatten_composition_lines(work, "hindi_line_translations")
        )
    en_translation = work.get("english_translation")
    if en_translation is None:
        en_translation = "\n".join(
            _flatten_composition_lines(work, "english_line_translations")
        )
    _require(
        isinstance(hi_translation, str) and bool(hi_translation.strip()),
        f"work {work['uid']!r} missing Hindi translation",
    )
    _require(
        isinstance(en_translation, str) and bool(en_translation.strip()),
        f"work {work['uid']!r} missing English translation",
    )
    return hi_translation, en_translation


def _scope_breakdown(
    metadata: Mapping[str, Any], works: Sequence[Mapping[str, Any]]
) -> str:
    scope_counts: dict[str, int] = {
        scope: sum(1 for work in works if work["scope"] == scope)
        for scope in SCOPE_ORDER
        if any(work["scope"] == scope for work in works)
    }
    return "; ".join(
        f"{_scope_label(metadata, scope)}: {scope_counts[scope]:,} works"
        for scope in SCOPE_ORDER
        if scope_counts.get(scope)
    )


def _toc_row(work: Mapping[str, Any], metadata: Mapping[str, Any]) -> str:
    anchor = f"{GENRE_PREFIX[work['genre']]}-{work['id']}"
    title_cell = _escape_table_cell(work["title"])
    if work.get("attribution"):
        title_cell += (
            " · श्रेय: "
            + _escape_table_cell(work["attribution"]["author"])
        )
    theme_cell = _escape_table_cell(work["theme"])
    scope_cell = _escape_table_cell(_scope_label(metadata, work["scope"]))
    return (
        f"| {work['canonical_order']} | [{title_cell}](#{anchor}) | "
        f"{theme_cell} | {scope_cell} |"
    )


def _render_work(
    work: Mapping[str, Any],
    metadata: Mapping[str, Any],
    footnote_defs: list[tuple[str, str]],
    used_footnotes: set[str],
) -> str:
    lines: list[str] = []
    anchor = f"{GENRE_PREFIX[work['genre']]}-{work['id']}"
    scope_label = _scope_label(metadata, work["scope"])
    lines.append(f'<a name="{anchor}"></a>')
    lines.append(f"## {work['title']}")
    lines.append(f"**English Title:** {work['theme_en']}")
    lines.append(f"**मुख्य विषय / Theme:** {work['theme']}")
    lines.append("")

    attribution = work.get("attribution")
    if attribution:
        fid = _footnote_id("attr", work["uid"], None, used_footnotes)
        lines.append(
            f"**श्रेय / Attribution:** {attribution['author']}[^{fid}]"
        )
        footnote_defs.append((fid, _format_attribution(attribution)))
    lines.append(
        f"**Canonical UID:** `{work['uid']}` · **Scope:** {scope_label} · "
        f"**Order:** {work['canonical_order']} · "
        f"**Origin:** `{work['content_origin']}`"
    )
    lines.append("")

    for frontmatter in work.get("editorial_frontmatter", []):
        lines.append(
            "### 📝 संपादकीय प्रारंभिक सामग्री (Editorial Frontmatter)"
        )
        lines.append(_code_block(str(frontmatter["text"])))
        line_glosses = frontmatter.get("line_glosses", [])
        if line_glosses:
            lines.append("")
            lines.append("**पंक्ति-शब्दार्थ / Line Glosses:**")
            for gloss in line_glosses:
                index = int(gloss["line_index"]) + 1
                lines.append(f"- **पंक्ति {index} / Line {index}:**")
                if gloss.get("hindi_gloss"):
                    lines.append(
                        f"  - **हिंदी शब्दार्थ:** {gloss['hindi_gloss']}"
                    )
                if gloss.get("english_gloss"):
                    lines.append(
                        f"  - **English Gloss:** {gloss['english_gloss']}"
                    )
                if gloss.get("hindi_line_translation"):
                    lines.append(
                        f"  - **हिंदी अनुवाद:** {gloss['hindi_line_translation']}"
                    )
                if gloss.get("english_line_translation"):
                    lines.append(
                        "  - **English Translation:** "
                        f"{gloss['english_line_translation']}"
                    )
        lines.append("")

    heading_entries: list[
        tuple[str, str, Mapping[str, Any] | None]
    ] = []
    for composition in work["compositions"]:
        glosses = {
            int(item["heading_index"]): item
            for item in composition.get("source_heading_glosses", [])
        }
        for index, heading in enumerate(composition.get("source_headings", [])):
            heading_entries.append(
                (composition["composition_id"], heading, glosses.get(index))
            )
    if heading_entries:
        lines.append("### 🔖 स्रोत शीर्षक (Source Headings)")
        for composition_id, heading, gloss in heading_entries:
            entry = f"- **{heading}** (`{composition_id}`)"
            if gloss:
                if gloss.get("hindi_gloss"):
                    entry += f" — **हिंदी शब्दार्थ:** {gloss['hindi_gloss']}"
                if gloss.get("english_gloss"):
                    entry += f" · **English Gloss:** {gloss['english_gloss']}"
            lines.append(entry)
        lines.append("")

    lines.append("### 📜 मूल रचना (Original Text - Devanagari)")
    lines.append(_code_block("\n".join(work["lines"])))
    lines.append("")

    composition_meta = [
        composition
        for composition in work["compositions"]
        if composition.get("theme")
        or composition.get("theme_en")
        or composition.get("commentary")
    ]
    if composition_meta:
        lines.append("### 🧩 रचना-विवरण (Composition Details)")
        for composition in composition_meta:
            lines.append(
                f"- **{composition['title']}** "
                f"(`{composition['composition_id']}`)"
            )
            meta: list[str] = []
            if composition.get("theme"):
                meta.append(f"**Theme (हिंदी):** {composition['theme']}")
            if composition.get("theme_en"):
                meta.append(
                    f"**Theme (English):** {composition['theme_en']}"
                )
            if meta:
                lines.append("  - " + " · ".join(meta))
            if composition.get("commentary"):
                lines.append(
                    "  - **मीमांसा / Commentary:** "
                    f"{composition['commentary']}"
                )
        lines.append("")

    note_variant_lines: list[str] = []
    if work["notes"] or work["variants"]:
        markers: list[str] = []
        for index, note in enumerate(work["notes"]):
            fid = _footnote_id("note", work["uid"], index, used_footnotes)
            markers.append(f"[^{fid}]")
            footnote_defs.append((fid, _format_note(note)))
        for index, variant in enumerate(work["variants"]):
            fid = _footnote_id("variant", work["uid"], index, used_footnotes)
            markers.append(f"[^{fid}]")
            footnote_defs.append((fid, _format_variant(variant)))
        note_variant_lines.append(
            f"- **कार्य / Work** (`{work['uid']}`): " + " ".join(markers)
        )
    for composition in work["compositions"]:
        markers = []
        for index, note in enumerate(composition["notes"]):
            fid = _footnote_id(
                "note", composition["composition_id"], index, used_footnotes
            )
            markers.append(f"[^{fid}]")
            footnote_defs.append((fid, _format_note(note)))
        for index, variant in enumerate(composition["variants"]):
            fid = _footnote_id(
                "variant",
                composition["composition_id"],
                index,
                used_footnotes,
            )
            markers.append(f"[^{fid}]")
            footnote_defs.append((fid, _format_variant(variant)))
        if markers:
            note_variant_lines.append(
                f"- **{composition['title']}** "
                f"(`{composition['composition_id']}`): " + " ".join(markers)
            )
    if note_variant_lines:
        lines.append("### 🧾 टिप्पणियाँ एवं पाठांतर (Notes and Variants)")
        lines.extend(note_variant_lines)
        lines.append("")

    gloss_hi = _flatten_composition_lines(work, "hindi_gloss")
    gloss_en = _flatten_composition_lines(work, "english_gloss")
    lines.append(
        "### 🔍 पदच्छेद एवं त्रिभाषी शब्दार्थ (Word-by-Word Trilingual Gloss)"
    )
    lines.append("#### 🇮🇳 हिंदी शब्दार्थ (Hindi Word-by-Word Meaning)")
    lines.append(_code_block("\n".join(gloss_hi)))
    lines.append("")
    lines.append(
        "#### 🌍 English Word-by-Word Gloss (Transliteration & Meaning)"
    )
    lines.append(_code_block("\n".join(gloss_en)))
    lines.append("")

    hi_translation, en_translation = _work_translations(work)
    lines.append("### 🪶 छंदोबद्ध काव्यानुवाद (Metered Poetic Translations)")
    lines.append("#### 🇮🇳 आधुनिक हिंदी पद्यानुवाद (Hindi Poetic Verse)")
    lines.append(hi_translation)
    lines.append("")
    lines.append("#### 🇬🇧 Lyrical English Verse Translation")
    lines.append(en_translation)
    lines.append("")
    lines.append(
        "### 💡 दार्शनिक एवं आध्यात्मिक मीमांसा (Philosophical Commentary)"
    )
    lines.append(work["commentary"])
    lines.append("")
    lines.append("---")
    lines.append("")
    return "\n".join(lines)


def _render_volume(
    document: Mapping[str, Any],
    volume: Mapping[str, Any],
    works: Sequence[Mapping[str, Any]],
) -> str:
    metadata = document["metadata"]
    scope_counts: dict[str, int] = {
        scope: sum(1 for work in works if work["scope"] == scope)
        for scope in SCOPE_ORDER
        if any(work["scope"] == scope for work in works)
    }
    lines: list[str] = [
        f"# {volume['volume_title']}",
        f"### {VOLUME_SUBTITLE}",
        "",
        f"> **ग्रंथ परिचय**: {volume['volume_claim_hi']}",
        ">",
        f"> **Volume Summary:** {volume['volume_claim_en']}",
        ">",
        f"> **संस्करण गणना / Edition Counts:** "
        f"{volume['work_count']:,} works · "
        f"{volume['composition_count']:,} compositions · "
        f"{volume['main_line_count']:,} main lines · "
        f"{volume['note_count']:,} notes · "
        f"{volume['variant_count']:,} variants",
        ">",
        "> **क्षेत्र विभाजन / Scope Breakdown:** "
        + _scope_breakdown(metadata, works),
    ]
    for scope in SCOPE_ORDER:
        if scope != "canonical_core" and scope_counts.get(scope):
            lines.append(">")
            lines.append(
                "> **वर्ग सूचना / Scope Policy — "
                f"{_non_core_label(metadata, scope)}:** "
                f"{metadata['scope_policy'][scope]}"
            )
    lines.extend(["", "---", ""])
    lines.append(
        "## 📜 विषय-सूची (Table of Contents - "
        f"{volume['work_count']} Works / "
        f"{volume['composition_count']} Compositions)"
    )
    lines.append("")
    lines.append(
        "| क्र.सं. | शीर्षक (Title) | मुख्य विषय (Theme) | वर्ग (Scope) |"
    )
    lines.append("|---|---|---|---|")
    for work in works:
        lines.append(_toc_row(work, metadata))
    lines.extend(["", "---", ""])

    footnote_defs: list[tuple[str, str]] = []
    used_footnotes: set[str] = set()
    previous_scope: str | None = None
    for work in works:
        scope = work["scope"]
        if scope != "canonical_core" and scope != previous_scope:
            lines.append(f"## 📎 {_scope_label(metadata, scope)}")
            lines.append("")
        lines.append(
            _render_work(work, metadata, footnote_defs, used_footnotes)
        )
        previous_scope = scope

    if footnote_defs:
        lines.append("---")
        lines.append("")
        for fid, body in footnote_defs:
            lines.append(_footnote_definition(fid, body))
            lines.append("")
    return serialize_markdown("\n".join(lines))


def _render_all_volumes(
    document: Mapping[str, Any], info: Mapping[str, Any]
) -> dict[str, str]:
    files: dict[str, str] = {}
    for volume in info["volumes"]:
        works = info["works_by_genre"][volume["genre"]]
        files[volume["file"]] = _render_volume(document, volume, works)
    return files


def _expected_footnote_bodies(
    works: Sequence[Mapping[str, Any]],
) -> dict[str, str]:
    bodies: dict[str, str] = {}
    for work in works:
        uid = work["uid"]
        if work.get("attribution"):
            bodies[f"attr-{uid}"] = _format_attribution(work["attribution"])
        for index, note in enumerate(work["notes"]):
            bodies[f"note-{uid}-{index}"] = _format_note(note)
        for index, variant in enumerate(work["variants"]):
            bodies[f"variant-{uid}-{index}"] = _format_variant(variant)
        for composition in work["compositions"]:
            comp_id = re.sub(
                r"[^A-Za-z0-9_-]", "-", composition["composition_id"]
            )
            for index, note in enumerate(composition["notes"]):
                bodies[f"note-{comp_id}-{index}"] = _format_note(note)
            for index, variant in enumerate(composition["variants"]):
                bodies[f"variant-{comp_id}-{index}"] = _format_variant(
                    variant
                )
    return bodies


def _validate_rendered_volume(
    document: Mapping[str, Any],
    volume: Mapping[str, Any],
    works: Sequence[Mapping[str, Any]],
    text: str,
) -> dict[str, int]:
    metadata = document["metadata"]
    file_path = volume["file"]
    _require(
        text.startswith(
            f"# {volume['volume_title']}\n"
            f"### {VOLUME_SUBTITLE}\n\n"
        ),
        f"{file_path}: corrected volume title/subtitle header mismatch",
    )
    _require(
        f"> **ग्रंथ परिचय**: {volume['volume_claim_hi']}\n" in text
        and f"> **Volume Summary:** {volume['volume_claim_en']}\n" in text,
        f"{file_path}: corrected volume introduction/claims missing",
    )
    edition_counts = (
        f"> **संस्करण गणना / Edition Counts:** "
        f"{volume['work_count']:,} works · "
        f"{volume['composition_count']:,} compositions · "
        f"{volume['main_line_count']:,} main lines · "
        f"{volume['note_count']:,} notes · "
        f"{volume['variant_count']:,} variants"
    )
    _require(
        edition_counts in text,
        f"{file_path}: edition counts line mismatch",
    )
    scope_breakdown = (
        "> **क्षेत्र विभाजन / Scope Breakdown:** "
        + _scope_breakdown(metadata, works)
    )
    _require(
        scope_breakdown in text,
        f"{file_path}: scope breakdown line mismatch",
    )
    toc_header = (
        "## 📜 विषय-सूची (Table of Contents - "
        f"{volume['work_count']} Works / "
        f"{volume['composition_count']} Compositions)"
    )
    _require(toc_header in text, f"{file_path}: TOC header mismatch")
    _require(
        "| क्र.सं. | शीर्षक (Title) | मुख्य विषय (Theme) | "
        "वर्ग (Scope) |\n|---|---|---|---|" in text,
        f"{file_path}: TOC table header mismatch",
    )

    expected_anchors = [
        f"{GENRE_PREFIX[work['genre']]}-{work['id']}" for work in works
    ]
    anchors = ANCHOR_RE.findall(text)
    _require(
        len(anchors) == len(expected_anchors)
        and len(set(anchors)) == len(anchors),
        f"{file_path}: anchor count/uniqueness mismatch",
    )
    _require(
        anchors == expected_anchors,
        f"{file_path}: entry anchor sequence mismatch",
    )
    toc_links = TOC_LINK_RE.findall(text)
    _require(
        toc_links == expected_anchors,
        f"{file_path}: table-of-contents links do not match work anchors",
    )
    _require(
        set(toc_links) <= set(anchors),
        f"{file_path}: broken table-of-contents anchor link",
    )
    for work in works:
        _require(
            _toc_row(work, metadata) in text,
            f"{file_path}: TOC row mismatch for {work['uid']!r}",
        )

    expected_defs = _expected_footnote_bodies(works)
    expected_fids = set(expected_defs)
    defs = FOOTNOTE_DEF_RE.findall(text)
    _require(
        len(defs) == len(set(defs)),
        f"{file_path}: duplicate footnote definitions",
    )
    _require(
        set(defs) == expected_fids,
        f"{file_path}: footnote definition set disagrees with canonical content",
    )
    for fid, body in expected_defs.items():
        _require(
            _footnote_definition(fid, body) in text,
            f"{file_path}: footnote definition body mismatch for {fid!r}",
        )
    refs = FOOTNOTE_REF_RE.findall(text)
    _require(
        len(refs) == len(expected_fids) and set(refs) == expected_fids,
        f"{file_path}: footnote references do not resolve one-to-one",
    )
    attr_fids = {fid for fid in expected_fids if fid.startswith("attr-")}
    note_fids = {fid for fid in expected_fids if fid.startswith("note-")}
    variant_fids = {
        fid for fid in expected_fids if fid.startswith("variant-")
    }
    _require(
        len(attr_fids)
        == sum(_work_attribution_count(work) for work in works),
        f"{file_path}: attribution footnote count mismatch",
    )
    _require(
        len(note_fids) == sum(_work_note_count(work) for work in works),
        f"{file_path}: note footnote count mismatch",
    )
    _require(
        len(variant_fids)
        == sum(_work_variant_count(work) for work in works),
        f"{file_path}: variant footnote count mismatch",
    )

    expected_frontmatter_count = sum(
        _work_frontmatter_count(work) for work in works
    )
    _require(
        text.count(
            "### 📝 संपादकीय प्रारंभिक सामग्री "
            "(Editorial Frontmatter)\n"
        )
        == expected_frontmatter_count,
        f"{file_path}: editorial frontmatter block count mismatch",
    )
    expected_heading_count = sum(
        1
        for work in works
        if any(
            composition.get("source_headings")
            for composition in work["compositions"]
        )
    )
    _require(
        text.count("### 🔖 स्रोत शीर्षक (Source Headings)\n")
        == expected_heading_count,
        f"{file_path}: source headings block count mismatch",
    )

    for work in works:
        uid = work["uid"]
        scope_label = _scope_label(metadata, work["scope"])
        _require(
            f'<a name="'
            f'{GENRE_PREFIX[work["genre"]]}-{work["id"]}"></a>\n'
            f"## {work['title']}\n"
            f"**English Title:** {work['theme_en']}\n"
            f"**मुख्य विषय / Theme:** {work['theme']}\n" in text,
            f"{file_path}: missing entry header for {uid!r}",
        )
        _require(
            f"**Canonical UID:** `{uid}` · **Scope:** {scope_label} · "
            f"**Order:** {work['canonical_order']} · "
            f"**Origin:** `{work['content_origin']}`" in text,
            f"{file_path}: missing provenance metadata for {uid!r}",
        )
        if work.get("attribution"):
            _require(
                f"**श्रेय / Attribution:** {work['attribution']['author']}"
                f"[^attr-{uid}]" in text,
                f"{file_path}: missing attribution footnote reference for {uid!r}",
            )
        frontmatter = work.get("editorial_frontmatter", [])
        for item in frontmatter:
            _require(
                _code_block(str(item["text"])) in text,
                f"{file_path}: missing editorial frontmatter text for {uid!r}",
            )
            for gloss in item.get("line_glosses", []):
                index = int(gloss["line_index"]) + 1
                _require(
                    f"- **पंक्ति {index} / Line {index}:**" in text,
                    f"{file_path}: missing frontmatter line gloss for {uid!r}",
                )
                if gloss.get("hindi_gloss"):
                    _require(
                        f"  - **हिंदी शब्दार्थ:** {gloss['hindi_gloss']}"
                        in text,
                        f"{file_path}: missing frontmatter Hindi gloss "
                        f"for {uid!r}",
                    )
                if gloss.get("english_gloss"):
                    _require(
                        f"  - **English Gloss:** {gloss['english_gloss']}"
                        in text,
                        f"{file_path}: missing frontmatter English gloss "
                        f"for {uid!r}",
                    )
                if gloss.get("hindi_line_translation"):
                    _require(
                        f"  - **हिंदी अनुवाद:** "
                        f"{gloss['hindi_line_translation']}" in text,
                        f"{file_path}: missing frontmatter Hindi translation "
                        f"for {uid!r}",
                    )
                if gloss.get("english_line_translation"):
                    _require(
                        f"  - **English Translation:** "
                        f"{gloss['english_line_translation']}" in text,
                        f"{file_path}: missing frontmatter English translation "
                        f"for {uid!r}",
                    )
        for composition in work["compositions"]:
            heading_glosses = {
                int(item["heading_index"]): item
                for item in composition.get("source_heading_glosses", [])
            }
            for index, heading in enumerate(
                composition.get("source_headings", [])
            ):
                entry = f"- **{heading}** (`{composition['composition_id']}`)"
                gloss = heading_glosses.get(index)
                if gloss:
                    if gloss.get("hindi_gloss"):
                        entry += (
                            f" — **हिंदी शब्दार्थ:** {gloss['hindi_gloss']}"
                        )
                    if gloss.get("english_gloss"):
                        entry += (
                            f" · **English Gloss:** {gloss['english_gloss']}"
                        )
                _require(
                    entry in text,
                    f"{file_path}: missing source heading for {uid!r}",
                )

        _require(
            _code_block("\n".join(work["lines"])) in text,
            f"{file_path}: missing original verse block for {uid!r}",
        )
        _require(
            _code_block(
                "\n".join(_flatten_composition_lines(work, "hindi_gloss"))
            )
            in text,
            f"{file_path}: missing Hindi gloss block for {uid!r}",
        )
        _require(
            _code_block(
                "\n".join(_flatten_composition_lines(work, "english_gloss"))
            )
            in text,
            f"{file_path}: missing English gloss block for {uid!r}",
        )
        hi_translation, en_translation = _work_translations(work)
        _require(
            f"#### 🇮🇳 आधुनिक हिंदी पद्यानुवाद (Hindi Poetic Verse)\n"
            f"{hi_translation}\n" in text,
            f"{file_path}: missing Hindi translation for {uid!r}",
        )
        _require(
            f"#### 🇬🇧 Lyrical English Verse Translation\n"
            f"{en_translation}\n" in text,
            f"{file_path}: missing English translation for {uid!r}",
        )
        _require(
            "### 💡 दार्शनिक एवं आध्यात्मिक मीमांसा "
            f"(Philosophical Commentary)\n{work['commentary']}\n" in text,
            f"{file_path}: missing commentary for {uid!r}",
        )

        meta_compositions = [
            composition
            for composition in work["compositions"]
            if composition.get("theme")
            or composition.get("theme_en")
            or composition.get("commentary")
        ]
        if meta_compositions:
            _require(
                "### 🧩 रचना-विवरण (Composition Details)\n" in text,
                f"{file_path}: missing composition details block for {uid!r}",
            )
            for composition in meta_compositions:
                _require(
                    f"- **{composition['title']}** "
                    f"(`{composition['composition_id']}`)" in text,
                    f"{file_path}: missing composition details entry "
                    f"for {uid!r}",
                )
                if composition.get("theme"):
                    _require(
                        f"**Theme (हिंदी):** {composition['theme']}" in text,
                        f"{file_path}: missing composition Hindi theme "
                        f"for {uid!r}",
                    )
                if composition.get("theme_en"):
                    _require(
                        f"**Theme (English):** {composition['theme_en']}"
                        in text,
                        f"{file_path}: missing composition English theme "
                        f"for {uid!r}",
                    )
                if composition.get("commentary"):
                    _require(
                        f"  - **मीमांसा / Commentary:** "
                        f"{composition['commentary']}" in text,
                        f"{file_path}: missing composition commentary "
                        f"for {uid!r}",
                    )

    non_core_scopes = [
        scope
        for scope in SCOPE_ORDER
        if scope != "canonical_core"
        and any(work["scope"] == scope for work in works)
    ]
    for scope in non_core_scopes:
        label = _scope_label(metadata, scope)
        banner = f"## 📎 {label}\n"
        _require(
            banner in text,
            f"{file_path}: missing supplemental scope banner for {scope!r}",
        )
        first_scope_index = next(
            index
            for index, work in enumerate(works)
            if work["scope"] == scope
        )
        first_scope_anchor = expected_anchors[first_scope_index]
        _require(
            text.index(banner)
            < text.index(f'<a name="{first_scope_anchor}"></a>'),
            f"{file_path}: supplemental banner not before scope entries "
            f"for {scope!r}",
        )
        policy_line = (
            "> **वर्ग सूचना / Scope Policy — "
            f"{_non_core_label(metadata, scope)}:** "
            f"{metadata['scope_policy'][scope]}"
        )
        _require(
            policy_line in text,
            f"{file_path}: missing scope policy note for {scope!r}",
        )
    for token in FORBIDDEN_STALE_TOKENS:
        _require(
            token not in text,
            f"{file_path}: stale claim token {token!r} found",
        )
    return {
        "anchors": len(anchors),
        "toc_rows": len(toc_links),
        "footnote_references": len(refs),
        "footnote_definitions": len(defs),
        "attribution_footnotes": len(attr_fids),
        "note_footnotes": len(note_fids),
        "variant_footnotes": len(variant_fids),
    }


def validate_rendered_volumes(
    document: Mapping[str, Any],
    files: Mapping[str, str],
    *,
    info: Mapping[str, Any] | None = None,
) -> dict[str, dict[str, int]]:
    """Validate staged Markdown structure and exact deterministic render."""
    if info is None:
        info = _validate_content_source(document)
    expected_files = _render_all_volumes(document, info)
    _require(
        isinstance(files, Mapping),
        "staged content files must be a mapping",
    )
    _require(
        set(files) == set(expected_files),
        "staged Markdown volume file set mismatch",
    )
    stats: dict[str, dict[str, int]] = {}
    for volume in info["volumes"]:
        file_path = volume["file"]
        text = files[file_path]
        _require(
            isinstance(text, str),
            f"{file_path}: staged volume must be text",
        )
        works = info["works_by_genre"][volume["genre"]]
        stats[volume["genre"]] = _validate_rendered_volume(
            document, volume, works, text
        )
        _require(
            text == expected_files[file_path],
            f"{file_path}: staged Markdown differs from deterministic render",
        )
    return stats


def _build_report(
    document: Mapping[str, Any],
    info: Mapping[str, Any],
    files: Mapping[str, str],
) -> dict[str, Any]:
    outputs: dict[str, dict[str, Any]] = {}
    volumes_report: list[dict[str, Any]] = []
    totals = {
        "volumes": 0,
        "works": 0,
        "compositions": 0,
        "main_lines": 0,
        "notes": 0,
        "variants": 0,
        "editorial_frontmatter_entries": 0,
        "attributions": 0,
        "source_headings": 0,
    }
    for volume in info["volumes"]:
        genre = volume["genre"]
        works = info["works_by_genre"][genre]
        file_path = volume["file"]
        text = files[file_path]
        staged_path = STAGE_ROOT / file_path
        output_info = {
            "path": _relative_default(staged_path),
            "sha256": _sha256_text(text),
            "bytes": len(text.encode("utf-8")),
        }
        outputs[genre] = output_info
        works_by_scope = {
            scope: sum(1 for work in works if work["scope"] == scope)
            for scope in SCOPE_ORDER
            if any(work["scope"] == scope for work in works)
        }
        compositions_by_scope = {
            scope: sum(
                len(work["compositions"])
                for work in works
                if work["scope"] == scope
            )
            for scope in SCOPE_ORDER
            if any(work["scope"] == scope for work in works)
        }
        notes = sum(_work_note_count(work) for work in works)
        variants = sum(_work_variant_count(work) for work in works)
        attributions = sum(_work_attribution_count(work) for work in works)
        frontmatter_entries = sum(
            _work_frontmatter_count(work) for work in works
        )
        source_headings = sum(_work_source_heading_count(work) for work in works)
        volume_info = {
            "order": volume["order"],
            "genre": genre,
            "file": file_path,
            "staged_path": output_info["path"],
            "volume_title": volume["volume_title"],
            "sha256": output_info["sha256"],
            "bytes": output_info["bytes"],
            "works": len(works),
            "compositions": sum(len(work["compositions"]) for work in works),
            "main_lines": sum(len(work["lines"]) for work in works),
            "notes": notes,
            "variants": variants,
            "attributions": attributions,
            "editorial_frontmatter_entries": frontmatter_entries,
            "source_headings": source_headings,
            "works_by_scope": works_by_scope,
            "compositions_by_scope": compositions_by_scope,
        }
        volumes_report.append(volume_info)
        totals["volumes"] += 1
        totals["works"] += volume_info["works"]
        totals["compositions"] += volume_info["compositions"]
        totals["main_lines"] += volume_info["main_lines"]
        totals["notes"] += notes
        totals["variants"] += variants
        totals["editorial_frontmatter_entries"] += frontmatter_entries
        totals["attributions"] += attributions
        totals["source_headings"] += source_headings
    return {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "report": REPORT_NAME,
        "source": {
            "path": _relative_default(CANONICAL_PATH),
            "sha256": CANONICAL_SHA256,
        },
        "stage_dir": _relative_default(CONTENT_STAGE_DIR),
        "outputs": outputs,
        "volumes": volumes_report,
        "totals": totals,
        "checks": {key: True for key in CHECK_KEYS},
    }


def build_content_bundle(
    document: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build deterministic staged Markdown files and parity report objects."""
    if document is None:
        document = load_canonical()
    info = _validate_content_source(document)
    files = _render_all_volumes(document, info)
    validate_rendered_volumes(document, files, info=info)
    report = _build_report(document, info, files)
    return {"files": files, "report": report, "info": info}


def _validate_stage_root(stage_root: Path) -> None:
    resolved = stage_root.resolve()
    forbidden = {
        ROOT.resolve(),
        LIVE_ROOT.resolve(),
        LIVE_CONTENT_DIR.resolve(),
    }
    _require(
        resolved not in forbidden,
        "staging root must not be the repository root or live content root",
    )


def write_content_stage(
    bundle: Mapping[str, Any] | None = None,
    *,
    stage_root: Path | None = None,
    report_path: Path | None = None,
) -> dict[str, Path]:
    if bundle is None:
        bundle = build_content_bundle()
    files = bundle["files"]
    out_root = STAGE_ROOT if stage_root is None else Path(stage_root)
    report_out = REPORT_PATH if report_path is None else Path(report_path)
    _validate_stage_root(out_root)
    report_out.parent.mkdir(parents=True, exist_ok=True)
    written: dict[str, Path] = {}
    for relative, text in files.items():
        posix = PurePosixPath(relative)
        _require(
            posix.parts[:2] == ("content", "kabir")
            and ".." not in posix.parts,
            f"unsafe staged content path {relative!r}",
        )
        target = out_root / relative
        _require(
            target.resolve()
            != (ROOT / relative).resolve(),
            f"staged content target would overwrite live file {relative!r}",
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        written[relative] = target
    report_out.write_text(
        serialize_report(bundle["report"]), encoding="utf-8"
    )
    written["content_stage_report.json"] = report_out
    return written


def check_content_stage(
    document: Mapping[str, Any] | None = None,
    *,
    stage_root: Path | None = None,
    report_path: Path | None = None,
) -> dict[str, Any]:
    bundle = build_content_bundle(document)
    files = bundle["files"]
    out_root = STAGE_ROOT if stage_root is None else Path(stage_root)
    report_out = REPORT_PATH if report_path is None else Path(report_path)
    for relative, expected_text in files.items():
        path = out_root / relative
        if not path.is_file():
            raise ContentStageError(f"missing staged content file: {path}")
        existing = path.read_text(encoding="utf-8")
        if existing != expected_text:
            raise ContentStageError(
                f"stale or modified staged content file: {path} "
                "(does not match deterministic rebuild)"
            )
    if not report_out.is_file():
        raise ContentStageError(f"missing staged report: {report_out}")
    if report_out.read_text(encoding="utf-8") != serialize_report(
        bundle["report"]
    ):
        raise ContentStageError(
            f"stale or modified staged report: {report_out} "
            "(does not match deterministic rebuild)"
        )
    return bundle["report"]


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.publish_content_stage "
            "[--check]",
            file=sys.stderr,
        )
        return 2
    try:
        if check:
            report = check_content_stage()
        else:
            bundle = build_content_bundle()
            write_content_stage(bundle)
            report = bundle["report"]
    except (ContentStageError, OSError, ValueError) as exc:
        print(f"Content stage: FAIL ({exc})", file=sys.stderr)
        return 1
    totals = report["totals"]
    print(
        "Content stage: PASS"
        + (" --check" if check else "")
        + f" ({totals['volumes']} volumes; {totals['works']} works; "
        f"{totals['compositions']} compositions; "
        f"{totals['main_lines']} main lines; {totals['notes']} notes; "
        f"{totals['variants']} variants; "
        f"{totals['attributions']} attribution footnotes) -> "
        f"{CONTENT_STAGE_DIR}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
