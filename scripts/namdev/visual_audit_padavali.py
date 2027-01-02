#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge and audit blind LLM visual OCR batches against 1970 Hindi Padavali data.

Reusable companion to ``scripts/namdev/apply_ocr_repairs.py``. Expects local,
gitignored blind OCR batch transcripts under
``data/namdev/.cache/llm_ocr_batches/batch_*.txt`` (never committed to git).

Commands:
    python3 scripts/namdev/visual_audit_padavali.py --merge
    python3 scripts/namdev/visual_audit_padavali.py --diff
    python3 scripts/namdev/visual_audit_padavali.py --merge --diff
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "namdev" / ".cache"
DEFAULT_BATCH_DIR = CACHE_DIR / "llm_ocr_batches"
DEFAULT_MERGED_OUT = CACHE_DIR / "Namdev_Hindi_Padavali_1970_llm_ocr.txt"
DEFAULT_REPAIRED_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"
DEFAULT_RECON_PATH = ROOT / "data" / "namdev" / "canonical" / "reconciliation.json"
DEFAULT_DIFF_OUT = CACHE_DIR / "padavali_post_repair_diff.json"

DEV_TO_ASCII = str.maketrans("०१२३४५६७८९", "0123456789")
SPLIT_RE = re.compile(r"^(?:\[UNCERTAIN\]|=== UNCERTAIN NOTES ===)\s*$")
PAGE_RE = re.compile(r"^=== PAGE printed=(\d+) leaf=(leaf_\d+\.jpg) pdf=(\d+) ===$")
PAD_RE = re.compile(r"^[\[|]\s*([०-९]+)\s*[\]|]\s*$")

SECTION_HEADINGS = {
    "केवल पूना प्रति में प्राप्त होनेवाले पद",
    "केवल पंढरपुर प्रति में प्राप्त होनेवाले पद",
    "केवल घुमान प्रति में प्राप्त होनेवाले पद",
    "केवल ग्रन्थ साहब में प्राप्त होनेवाले पद",
    "केवल सबंगी में प्राप्त होनेवाले पद",
    "अन्य स्रोतों से प्राप्त पद",
    "साखी",
}

EXPECTED_PAGES = list(range(807, 873))
EXPECTED_PADS = list(range(2108, 2338))


def _dev_int(text: str) -> int:
    return int(text.translate(DEV_TO_ASCII))


def _is_raga_heading(line: str) -> bool:
    return line.startswith("राग ") and len(line) < 40 and "॥" not in line and "।" not in line


def merge_batches(batch_dir: Path = DEFAULT_BATCH_DIR, out_path: Path = DEFAULT_MERGED_OUT) -> str:
    """Merge independent blind OCR batch files and validate page/pad continuity."""
    batches = sorted(batch_dir.glob("batch_*.txt"))
    if len(batches) != 11:
        raise RuntimeError(f"Expected 11 batch files in {batch_dir}, found {len(batches)}")

    body_chunks: list[str] = []
    notes_chunks: list[str] = []
    pages_seen: list[tuple[int, str, int, str]] = []
    pads_seen: list[int] = []

    for batch in batches:
        lines = batch.read_text(encoding="utf-8").splitlines()
        split_idx = next((i for i, ln in enumerate(lines) if SPLIT_RE.match(ln.strip())), None)
        body = lines[:split_idx] if split_idx is not None else lines
        notes = lines[split_idx + 1 :] if split_idx is not None else []
        while body and not body[-1].strip():
            body.pop()
        body_chunks.append("\n".join(body))

        for ln in body:
            s = ln.strip()
            mp = PAGE_RE.match(s)
            if mp:
                pages_seen.append((int(mp.group(1)), mp.group(2), int(mp.group(3)), batch.name))
                continue
            md = PAD_RE.match(s)
            if md:
                pads_seen.append(_dev_int(md.group(1)))

        note_text = "\n".join(notes).strip()
        if note_text:
            notes_chunks.append(f"--- {batch.name} ---\n{note_text}")

    got_pages = [p[0] for p in pages_seen]
    if got_pages != EXPECTED_PAGES:
        raise RuntimeError(f"Page continuity check failed: got {len(got_pages)} pages")
    if pads_seen != EXPECTED_PADS:
        missing = sorted(set(EXPECTED_PADS) - set(pads_seen))
        extra = sorted(set(pads_seen) - set(EXPECTED_PADS))
        raise RuntimeError(f"Pad continuity check failed: missing={missing}, extra={extra}")

    header = (
        "# 1970 Shri Namdev Gatha — Hindi Padavali (pp. 807–872, merged PDF pp. 3–68)\n"
        "# Strict blind verbatim LLM visual OCR merged from 11 independent batches (66 pages)\n"
        "# Modern editorial apparatus / running headers / red अनुक्रमणिका links excluded.\n"
    )
    merged = (
        header
        + "\n\n"
        + "\n\n".join(body_chunks)
        + "\n\n=== COLLATED UNCERTAIN NOTES (ALL 11 BATCHES) ===\n\n"
        + "\n\n".join(notes_chunks)
        + "\n"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(merged, encoding="utf-8")
    return merged


def parse_llm_pads(merged_text: str) -> dict[int, dict[str, list]]:
    """Parse merged blind OCR transcript into pad_number -> lines/pages."""
    body = merged_text.split("=== COLLATED UNCERTAIN NOTES")[0]
    pads: dict[int, dict[str, list]] = {}
    cur_page: int | None = None
    cur_pad: int | None = None
    for raw_ln in body.splitlines():
        s = raw_ln.strip()
        if not s or s.startswith("#") or s == "[FOOTNOTES_EXCLUDED]" or s in ("• • •", "•••"):
            continue
        mp = PAGE_RE.match(s)
        if mp:
            cur_page = int(mp.group(1))
            continue
        md = PAD_RE.match(s)
        if md:
            cur_pad = _dev_int(md.group(1))
            pads[cur_pad] = {"lines": [], "pages": []}
            continue
        if s in SECTION_HEADINGS or _is_raga_heading(s):
            continue
        if cur_pad is not None:
            pads[cur_pad]["lines"].append(s)
            pads[cur_pad]["pages"].append(cur_page)
    return pads


def _strip_punct(text: str) -> str:
    t = unicodedata.normalize("NFC", text)
    t = re.sub(r"॥\s*([०-९]+|टेक|रहाऊ)\s*॥", "", t)
    t = re.sub(r"[।॥,;:.\-–—!•\*°]+", " ", t)
    return t.strip()


def _classify_pair(rs: str, ls: str) -> str:
    if "[?]" in ls:
        return "uncertain_scan_patch"
    if rs == ls:
        return "exact"
    if rs.replace("\u200d", "").replace("\u200c", "") == ls.replace("\u200d", "").replace("\u200c", ""):
        return "zwnj_zwj_only"
    if rs.replace("\u0902", "\u0901") == ls.replace("\u0902", "\u0901"):
        return "anusvara_vs_chandrabindu"
    if rs.replace("\u0902", "").replace("\u0901", "") == ls.replace("\u0902", "").replace("\u0901", ""):
        return "nasal_dot_diff"
    if rs.replace("\u093c", "") == ls.replace("\u093c", ""):
        return "nukta_only"
    if rs.replace(" ", "") == ls.replace(" ", ""):
        return "word_split_merge"

    def n_eai(x: str) -> str:
        return (
            x.replace("\u0947", "\u0948")
            .replace("\u094b", "\u094c")
            .replace("\u0951", "\u0948")
            .replace("\u0902", "")
            .replace("\u0901", "")
            .replace("\u200d", "")
            .replace("\u200c", "")
        )

    if n_eai(rs) == n_eai(ls):
        return "matra_e_ai_o_au"

    def n_cons(x: str) -> str:
        return (
            n_eai(x)
            .replace("\u0935", "\u092c")
            .replace("\u0933", "\u0932")
            .replace("\u092a", "\u0937")
            .replace("\u0918", "\u0927")
            .replace("\u093c", "")
        )

    if n_cons(rs) == n_cons(ls):
        return "consonant_v_b_L_l_p_sh_gh_dh"

    def n_len(x: str) -> str:
        return (
            n_cons(x)
            .replace("\u0941", "\u0942")
            .replace("\u093f", "\u0940")
            .replace("\u0907", "\u0908")
            .replace("\u0909", "\u090a")
        )

    if n_len(rs) == n_len(ls):
        return "vowel_length_u_i"
    return "word_or_garble_diff"


def diff_against_canonical(
    merged_text: str,
    repaired_path: Path = DEFAULT_REPAIRED_PATH,
    recon_path: Path = DEFAULT_RECON_PATH,
) -> dict:
    """Compare all 230 pads against padavali_repaired.json and classify residuals."""
    llm_pads = parse_llm_pads(merged_text)
    rep_doc = json.loads(repaired_path.read_text(encoding="utf-8"))
    rec_doc = json.loads(recon_path.read_text(encoding="utf-8"))

    rep_by_num = {r["source_number"]: r for r in rep_doc["records"]}
    disp_by_uid = {
        e["source_record_id"]: e["disposition"]
        for e in rec_doc["entries"]
        if e.get("source_family") == "hindi_padavali"
    }

    cats: Counter[str] = Counter()
    cats_unique: Counter[str] = Counter()
    line_count_mismatches: list[tuple[int, str, int, int]] = []
    page_ref_mismatches: list[tuple[int, str, int, int]] = []
    substantive_lines = 0
    residual_word_diffs: list[dict] = []

    for snum in EXPECTED_PADS:
        r = rep_by_num[snum]
        lp = llm_pads[snum]
        uid = r["uid"]
        disp = disp_by_uid[uid]
        m = re.search(r"p\.\s*(\d+)", r["page_ref"])
        if m and int(m.group(1)) != lp["pages"][0]:
            page_ref_mismatches.append((snum, uid, int(m.group(1)), lp["pages"][0]))
        if len(r["lines"]) != len(lp["lines"]):
            line_count_mismatches.append((snum, uid, len(r["lines"]), len(lp["lines"])))
            continue
        for li, (rl, ll) in enumerate(zip(r["lines"], lp["lines"])):
            rc = _strip_punct(rl).split()
            lc = _strip_punct(ll).split()
            if rc == lc:
                continue
            substantive_lines += 1
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, rc, lc).get_opcodes():
                if tag == "equal":
                    continue
                rs, ls = " ".join(rc[i1:i2]), " ".join(lc[j1:j2])
                cat = _classify_pair(rs, ls)
                cats[cat] += 1
                if disp == "unique":
                    cats_unique[cat] += 1
                if cat == "word_or_garble_diff":
                    residual_word_diffs.append(
                        {"snum": snum, "uid": uid, "disp": disp, "page": lp["pages"][li], "li": li, "rep": rs, "llm": ls}
                    )

    return {
        "summary": {
            "pads": len(EXPECTED_PADS),
            "line_count_mismatches": len(line_count_mismatches),
            "page_ref_mismatches": len(page_ref_mismatches),
            "substantive_diff_lines": substantive_lines,
            "categories_all": dict(cats.most_common()),
            "categories_unique": dict(cats_unique.most_common()),
        },
        "line_count_mismatches": line_count_mismatches,
        "page_ref_mismatches": page_ref_mismatches,
        "residual_word_diffs": residual_word_diffs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge and audit blind LLM visual OCR batches for Hindi Padavali.")
    parser.add_argument("--merge", action="store_true", help="Merge 11 blind OCR batches and validate continuity.")
    parser.add_argument("--diff", action="store_true", help="Diff merged blind OCR against padavali_repaired.json.")
    parser.add_argument("--batch-dir", type=Path, default=DEFAULT_BATCH_DIR)
    parser.add_argument("--merged", type=Path, default=DEFAULT_MERGED_OUT)
    parser.add_argument("--diff-out", type=Path, default=DEFAULT_DIFF_OUT)
    args = parser.parse_args()

    if not args.merge and not args.diff:
        args.diff = True

    if args.merge:
        merged_text = merge_batches(args.batch_dir, args.merged)
        print(f"Merged 11 batches (66 pages, 230 pads) -> {args.merged} ({len(merged_text.encode('utf-8'))} B)")
    else:
        merged_text = args.merged.read_text(encoding="utf-8")

    if args.diff:
        report = diff_against_canonical(merged_text)
        args.diff_out.parent.mkdir(parents=True, exist_ok=True)
        args.diff_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report["summary"], ensure_ascii=False, indent=2))
        print(f"Diff report written -> {args.diff_out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
