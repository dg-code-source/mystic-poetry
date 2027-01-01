#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-source deduplication and crosswalk reconciliation for Sant Namdev.

Compares all locked source records across:
  - ``data/namdev/raw/sggs.json`` (61 hymns)
  - ``data/namdev/raw/abhangagatha.json`` (100 Marathi abhangs)
  - ``data/namdev/canonical/padavali_repaired.json`` (230 Hindi pads)
  - ``data/namdev/raw/padavali_v4_appendix.json`` (0 records, omitted sentinel)

Uses normalized Devanagari consonant-skeleton 3-gram Jaccard, containment
overlap, and ``SequenceMatcher`` ratio plus a documented manually reviewed
override table for Rajasthani/Hindi recension variants below the high-confidence
reprint band. Every source record receives exactly one validated disposition in
``data/namdev/canonical/reconciliation.json``; no source record is ever dropped
silently.

Usage:
    python3 scripts/namdev/reconcile.py
    python3 scripts/namdev/reconcile.py --check
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import schema  # noqa: E402
import state  # noqa: E402
import verify_namdev  # noqa: E402

ROOT = HERE.parents[1]
SGGS_PATH = ROOT / "data" / "namdev" / "raw" / "sggs.json"
ABHANG_PATH = ROOT / "data" / "namdev" / "raw" / "abhangagatha.json"
PADAVALI_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"
APPENDIX_PATH = ROOT / "data" / "namdev" / "raw" / "padavali_v4_appendix.json"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "canonical" / "reconciliation.json"

# Exact/near-verbatim SGGS reprint threshold (empirical gap: 0.725..0.937 vs <=0.415).
DUPLICATE_JACCARD_THRESHOLD = 0.70
DUPLICATE_OVERLAP_THRESHOLD = 0.80

MARKER_RE = re.compile(
    r"॥\s*(?:रहाउ|रहाऊ|टेक|धृ०?|ध्रु०?|[०-९]+)\s*॥|॥|।|,|-|\*|:|\(|\)|!|1|\.|[०-९]+|\s+"
)
MATRAS_RE = re.compile(r"[\u0900-\u0903\u093A-\u094F\u0951-\u0957\u0962\u0963\u200c\u200d]")
VOWELS_AND_FOLD = str.maketrans(
    {
        "अ": "",
        "आ": "",
        "इ": "",
        "ई": "",
        "उ": "",
        "ऊ": "",
        "ऋ": "",
        "ऌ": "",
        "ऍ": "",
        "ऎ": "",
        "ए": "",
        "ऐ": "",
        "ऑ": "",
        "ऒ": "",
        "ओ": "",
        "औ": "",
        "ळ": "ल",
        "ण": "न",
        "श": "स",
        "ष": "ख",
        "व": "ब",
    }
)

# Manually reviewed Hindi/Rajasthani recension variants of authoritative SGGS hymns
# (and 1 internal Pandharpur variant of a core_ragas pad) verified by side-by-side
# reading in Step 5.2.
MANUAL_VARIANT_OVERRIDES: dict[str, tuple[str, str]] = {
    "namdev_padavali_6": (
        "namdev_shabad_36",
        "Manually reviewed Rajasthani/Hindi recension variant of SGGS shabad 36 ('सभै घट रामु बोलै' / 'एकल माटी कुंजर चीटी').",
    ),
    "namdev_padavali_17": (
        "namdev_shabad_4",
        "Manually reviewed recension variant of SGGS shabad 4 ('मनु मेरो गजु जिहबा मेरी काती', 'कहा करउ जाती').",
    ),
    "namdev_padavali_18": (
        "namdev_shabad_30",
        "Manually reviewed recension variant of SGGS shabad 30 ('आनीले कागदु काटीले गूडी', 'मन राम नामा बेधीअले').",
    ),
    "namdev_padavali_22": (
        "namdev_shabad_5",
        "Manually reviewed recension variant of SGGS shabad 5 ('सापु कुंच छोडै बिखु नही छाडै', 'काहे कउ कीजै धिआनु जपंना').",
    ),
    "namdev_padavali_27": (
        "namdev_shabad_18",
        "Manually reviewed recension variant of SGGS shabad 18 ('कउन को कलंकु रहिओ', 'एकादसी ब्रतु रहै').",
    ),
    "namdev_padavali_49": (
        "namdev_shabad_51",
        "Manually reviewed shorter recension variant of SGGS shabad 51 ('संसारु समुंदे तारि गोुबिंदे', 'लोभ लहरि अति नीझर').",
    ),
    "namdev_padavali_57": (
        "namdev_shabad_24",
        "Manually reviewed shorter recension variant of SGGS shabad 24 ('ऐसे रामा ऐसे हेरउ', 'अनत न फेरउ').",
    ),
    "namdev_padavali_58": (
        "namdev_shabad_26",
        "Manually reviewed shorter recension variant of SGGS shabad 26 ('मोहि लागती तालाबेली', 'पानीआ बिनु मीनु तलफै').",
    ),
    "namdev_padavali_60": (
        "namdev_shabad_3",
        "Manually reviewed expanded recension variant of SGGS shabad 3 ('आनीले कुंभ भराईले ऊदक', 'जत्र जाउ तत बीठलु भैला').",
    ),
    "namdev_padavali_61": (
        "namdev_shabad_53",
        "Manually reviewed recension variant of SGGS shabad 53 ('काएं रे मन बिखिआ बन जाइ', 'जैसे मीनु पानी महि रहै').",
    ),
    "namdev_padavali_62": (
        "namdev_shabad_23",
        "Manually reviewed recension variant of SGGS shabad 23 ('असुमेध जगने', 'तुला पुरख दाने', 'तउ न पुजहि हरि कीरति नामा').",
    ),
    "namdev_padavali_69": (
        "namdev_shabad_50",
        "Manually reviewed recension variant of SGGS shabad 50 ('साहिबु संकटवै सेवकु भजै', 'भगति न छोडउ भावै लोगु हसै'; SGGS 50 also has reprint padavali_219).",
    ),
    "namdev_padavali_90": (
        "namdev_shabad_33",
        "Manually reviewed expanded recension variant of SGGS shabad 33 ('छोडि छोडि रे पाखंडी मन कपटु न कीजै'; SGGS 33 also has reprint padavali_158).",
    ),
    "namdev_padavali_93": (
        "namdev_shabad_49",
        "Manually reviewed recension variant of SGGS shabad 49 ('आउ कलंदर केसवा', 'अबदाली भेसवा').",
    ),
    "namdev_padavali_98": (
        "namdev_shabad_31",
        "Manually reviewed expanded recension variant of SGGS shabad 31 ('बैरागी रामहि गावउगो', 'सबदि अतीत अनाहदि राता').",
    ),
    "namdev_padavali_114": (
        "namdev_shabad_44",
        "Manually reviewed shorter recension variant of SGGS shabad 44 ('जैसी भूखे प्रीति अनाज', 'ऐसी नामे प्रीति नराइण').",
    ),
    "namdev_padavali_117": (
        "namdev_shabad_46",
        "Manually reviewed recension variant of SGGS shabad 46 ('संडा मरका जाइ पुकारे', 'राम नामा जपिबो करै').",
    ),
    "namdev_padavali_124": (
        "namdev_shabad_39",
        "Manually reviewed shorter recension variant of SGGS shabad 39 ('जो न भजंते नाराइणा तिन का मै न करउ दरसना').",
    ),
    "namdev_padavali_130": (
        "namdev_shabad_57",
        "Manually reviewed recension variant of SGGS shabad 57 ('सूदु सूदु करि मारि उठाइओ कहा करउ बाप बीठुला', temple expulsion hymn).",
    ),
    "namdev_padavali_139": (
        "namdev_shabad_12",
        "Manually reviewed recension variant of SGGS shabad 12 ('हमरो करता रामु सनेही', 'मारकंडे ते को अधिकाई').",
    ),
    "namdev_padavali_181": (
        "namdev_padavali_118",
        "Manually reviewed Pandharpur-section recension variant of core_ragas padavali_118 ('जे बोलिये तो कहिये राम', 'राम नाम मेरे हिरदै', 'बलि जाउं').",
    ),
}

# Borderline pairs inspected manually and confirmed to be DISTINCT compositions.
REVIEWED_DISTINCT_NOTES: list[dict[str, str]] = [
    {
        "pair": "namdev_padavali_10 <-> namdev_shabad_17",
        "reason": "Shares minor vocabulary only; distinct openings and themes ('धृग ते बकता' vs 'कोई बोलै निरवा').",
    },
    {
        "pair": "namdev_padavali_29 <-> namdev_padavali_56",
        "reason": "Shares one formulaic line ('थावर जंगम कीट पतंगा'); otherwise completely distinct compositions.",
    },
    {
        "pair": "namdev_padavali_87 <-> namdev_padavali_187",
        "reason": "Shares common devotional motifs ('राम ही माई रामही बाप', 'सुमरी सुमरी उतरे पार'); distinct lyrics and structure.",
    },
    {
        "pair": "namdev_padavali_64 <-> namdev_padavali_98",
        "reason": "Shared yogic vocabulary ('अनहद'/'अनाहद', 'बेनु'); distinct compositions.",
    },
]


def consonant_skeleton(lines: Sequence[str]) -> str:
    joined = "".join(MARKER_RE.sub("", ln) for ln in lines)
    nfd = unicodedata.normalize("NFD", joined)
    stripped = MATRAS_RE.sub("", nfd)
    return stripped.translate(VOWELS_AND_FOLD)


def trigrams(text: str) -> set[str]:
    if len(text) < 3:
        return {text} if text else set()
    return {text[i : i + 3] for i in range(len(text) - 2)}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def containment(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def build_reconciliation_document(
    *,
    sggs_path: Path = SGGS_PATH,
    abhang_path: Path = ABHANG_PATH,
    padavali_path: Path = PADAVALI_PATH,
    appendix_path: Path = APPENDIX_PATH,
) -> dict[str, Any]:
    sggs_doc = json.loads(sggs_path.read_text(encoding="utf-8"))
    abh_doc = json.loads(abhang_path.read_text(encoding="utf-8"))
    pad_doc = json.loads(padavali_path.read_text(encoding="utf-8"))
    appx_doc = json.loads(appendix_path.read_text(encoding="utf-8"))

    if appx_doc.get("records"):
        raise RuntimeError("expected empty omitted Vol. 4 appendix sentinel")

    sggs_recs = sggs_doc["records"]
    abh_recs = abh_doc["records"]
    pad_recs = pad_doc["records"]

    sggs_feats = [(r, consonant_skeleton(r["lines"])) for r in sggs_recs]
    sggs_grams = [(r, sk, trigrams(sk)) for r, sk in sggs_feats]
    abh_grams = [(r, sk := consonant_skeleton(r["lines"]), trigrams(sk)) for r in abh_recs]
    pad_grams = [(r, sk := consonant_skeleton(r["lines"]), trigrams(sk)) for r in pad_recs]

    entries: list[dict[str, Any]] = []
    # Track compact canonical UIDs assigned to unique records.
    canonical_pad_counter = 0
    unique_canonical_map: dict[str, str] = {}

    # 1. SGGS: all 61 authoritative Guru Granth Sahib hymns are unique.
    for rec in sggs_recs:
        uid = rec["uid"]
        unique_canonical_map[uid] = uid
        entry = {
            "source_record_id": uid,
            "source_family": "sggs",
            "source_ref": rec["source_ref"],
            "disposition": "unique",
            "rationale": "Authoritative locked SGGS witness hymn (Gurmukhi-verified Devanagari transliteration).",
            "linked_uid": None,
            "canonical_uid": uid,
            "metrics": None,
        }
        entries.append(entry)

    # 2. Abhangagatha: check max similarity against SGGS and Padavali; all 100 are unique.
    max_abh_sggs = 0.0
    max_abh_pad = 0.0
    for rec, ask, ag in abh_grams:
        best_s = max(((jaccard(ag, sg), sr["uid"]) for sr, _, sg in sggs_grams), key=lambda x: x[0])
        best_p = max(((jaccard(ag, pg), pr["uid"]) for pr, _, pg in pad_grams), key=lambda x: x[0])
        max_abh_sggs = max(max_abh_sggs, best_s[0])
        max_abh_pad = max(max_abh_pad, best_p[0])
        if best_s[0] >= 0.15 or best_p[0] >= 0.15:
            raise RuntimeError(f"unexpected Abhang cross-source match for {rec['uid']}: {best_s}, {best_p}")
        uid = rec["uid"]
        unique_canonical_map[uid] = uid
        entries.append(
            {
                "source_record_id": uid,
                "source_family": "wikisource_abhangagatha",
                "source_ref": rec["source_ref"],
                "disposition": "unique",
                "rationale": (
                    f"Distinct Marathi abhang from locked Wikisource revid=173076 "
                    f"(max jaccard vs SGGS={best_s[0]:.3f}, vs Padavali={best_p[0]:.3f})."
                ),
                "linked_uid": None,
                "canonical_uid": uid,
                "metrics": {
                    "best_sggs_uid": best_s[1],
                    "best_sggs_jaccard": round(best_s[0], 4),
                    "best_padavali_uid": best_p[1],
                    "best_padavali_jaccard": round(best_p[0], 4),
                },
            }
        )

    # 3. Padavali: detect exact SGGS duplicates automatically, apply manual variant overrides,
    #    assign compact sequential canonical UIDs namdev_padavali_1..N to unique pads.
    dup_sggs_targets: set[str] = set()
    used_overrides: set[str] = set()

    for rec, psk, pg in pad_grams:
        src_id = rec["uid"]
        section = rec.get("section", "")
        best_j, best_ov, best_sr, best_ssk = max(
            (
                (jaccard(pg, sg), containment(pg, sg), sr, ssk)
                for sr, ssk, sg in sggs_grams
            ),
            key=lambda x: x[0],
        )
        skel_ratio = difflib.SequenceMatcher(None, psk, best_ssk).ratio()
        metrics = {
            "best_sggs_uid": best_sr["uid"],
            "jaccard_3gram": round(best_j, 4),
            "containment": round(best_ov, 4),
            "skeleton_ratio": round(skel_ratio, 4),
            "section": section,
        }

        if best_j >= DUPLICATE_JACCARD_THRESHOLD and best_ov >= DUPLICATE_OVERLAP_THRESHOLD:
            dup_sggs_targets.add(best_sr["uid"])
            entries.append(
                {
                    "source_record_id": src_id,
                    "source_family": "hindi_padavali",
                    "source_ref": rec["source_ref"],
                    "disposition": "duplicate_of",
                    "rationale": (
                        f"Near-verbatim 1970 Gatha ({section}) reprint of authoritative SGGS hymn "
                        f"{best_sr['uid']} (3-gram Jaccard={best_j:.3f}, containment={best_ov:.3f}, "
                        f"skeleton_ratio={skel_ratio:.3f}); linked as duplicate witness rather than republished."
                    ),
                    "linked_uid": best_sr["uid"],
                    "canonical_uid": None,
                    "metrics": metrics,
                }
            )
            continue

        if src_id in MANUAL_VARIANT_OVERRIDES:
            target_uid, reason = MANUAL_VARIANT_OVERRIDES[src_id]
            used_overrides.add(src_id)
            if target_uid.startswith("namdev_padavali_"):
                # Measure against target Padavali record as well.
                t_rec, t_sk, t_g = next(x for x in pad_grams if x[0]["uid"] == target_uid)
                metrics = {
                    "target_uid": target_uid,
                    "jaccard_3gram": round(jaccard(pg, t_g), 4),
                    "containment": round(containment(pg, t_g), 4),
                    "skeleton_ratio": round(difflib.SequenceMatcher(None, psk, t_sk).ratio(), 4),
                    "section": section,
                }
            entries.append(
                {
                    "source_record_id": src_id,
                    "source_family": "hindi_padavali",
                    "source_ref": rec["source_ref"],
                    "disposition": "variant_of",
                    "rationale": reason,
                    "linked_uid": target_uid,
                    "canonical_uid": None,
                    "metrics": metrics,
                }
            )
            continue

        # Sanity guard: all granth_sahib_only pads must resolve as duplicates of SGGS.
        if section == "granth_sahib_only":
            raise RuntimeError(f"granth_sahib_only record {src_id} failed duplicate threshold: {metrics}")

        canonical_pad_counter += 1
        new_uid = schema.make_uid("padavali", canonical_pad_counter)
        unique_canonical_map[src_id] = new_uid
        entries.append(
            {
                "source_record_id": src_id,
                "source_family": "hindi_padavali",
                "source_ref": rec["source_ref"],
                "disposition": "unique",
                "rationale": (
                    f"Unique Hindi Padavali composition ({section}); best SGGS 3-gram Jaccard={best_j:.3f} "
                    f"({best_sr['uid']}). Assigned canonical UID {new_uid}."
                ),
                "linked_uid": None,
                "canonical_uid": new_uid,
                "metrics": metrics,
            }
        )

    if used_overrides != set(MANUAL_VARIANT_OVERRIDES.keys()):
        missing = sorted(set(MANUAL_VARIANT_OVERRIDES.keys()) - used_overrides)
        raise RuntimeError(f"unused MANUAL_VARIANT_OVERRIDES: {missing}")

    # Remap linked_uid for internal Padavali variants to the target's canonical UID.
    for entry in entries:
        luid = entry["linked_uid"]
        if luid is not None:
            if luid not in unique_canonical_map:
                raise RuntimeError(f"dangling or non-unique linked_uid {luid!r} in {entry['source_record_id']}")
            entry["linked_source_record_id"] = luid
            entry["linked_uid"] = unique_canonical_map[luid]

    # Validate every entry against verify_namdev contract.
    seen_src: set[str] = set()
    disp_counts: dict[str, int] = {d: 0 for d in verify_namdev.RECONCILIATION_DISPOSITIONS}
    for idx, entry in enumerate(entries):
        errs = verify_namdev.validate_reconciliation_entry(entry, label=f"entries[{idx}]")
        if errs:
            raise RuntimeError(f"invalid reconciliation entry: {errs}")
        sid = entry["source_record_id"]
        if sid in seen_src:
            raise RuntimeError(f"duplicate source_record_id: {sid}")
        seen_src.add(sid)
        disp_counts[entry["disposition"]] += 1

    total_src = len(sggs_recs) + len(abh_recs) + len(pad_recs)
    if len(entries) != total_src:
        raise RuntimeError(f"reconciliation count mismatch: {len(entries)} != {total_src}")
    if sum(disp_counts.values()) != total_src:
        raise RuntimeError("disposition sum mismatch")

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "method": {
            "primary_key": "NFD-stripped Devanagari consonant skeleton with ळ->ल, ण->न, श->स, ष->ख, व->ब folding",
            "duplicate_thresholds": {
                "jaccard_3gram_min": DUPLICATE_JACCARD_THRESHOLD,
                "containment_min": DUPLICATE_OVERLAP_THRESHOLD,
            },
            "manual_variant_overrides_count": len(MANUAL_VARIANT_OVERRIDES),
            "note": (
                "No source record is silently dropped. Exact/near-verbatim SGGS reprints "
                "(14 core_ragas [148..161] + 25 granth_sahib_only [198..222]) are linked as "
                "duplicate_of; 20 Hindi/Rajasthani recensions of SGGS hymns + 1 Pandharpur "
                "recension of padavali_118 are linked as variant_of."
            ),
        },
        "inputs": {
            "sggs_records": len(sggs_recs),
            "abhangagatha_records": len(abh_recs),
            "padavali_repaired_records": len(pad_recs),
            "padavali_v4_appendix_records": 0,
            "total_source_records": total_src,
        },
        "counts": {
            "total_entries": len(entries),
            **disp_counts,
            "distinct_sggs_with_padavali_duplicate": len(dup_sggs_targets),
            "distinct_sggs_with_any_padavali_parallel": len(
                {
                    e["linked_uid"]
                    for e in entries
                    if e["source_family"] == "hindi_padavali"
                    and e["linked_uid"]
                    and e["linked_uid"].startswith("namdev_shabad_")
                }
            ),
            "padavali_unique_canonical": canonical_pad_counter,
            "max_abhang_sggs_jaccard": round(max_abh_sggs, 4),
            "max_abhang_padavali_jaccard": round(max_abh_pad, 4),
        },
        "reviewed_distinct_notes": REVIEWED_DISTINCT_NOTES,
        "entries": entries,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Deduplicate and crosswalk all Sant Namdev source records."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/canonical/reconciliation.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_reconciliation_document()
    payload = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    if args.check:
        if not args.output.is_file():
            print(f"CHECK FAIL: missing {args.output}", file=sys.stderr)
            return 1
        if args.output.read_bytes() != payload:
            print(f"CHECK FAIL: {args.output} differs from deterministic regeneration", file=sys.stderr)
            return 1
        c = doc["counts"]
        print(
            f"Reconciliation check: PASS ({c['total_entries']} entries: "
            f"unique={c['unique']}, duplicate_of={c['duplicate_of']}, "
            f"variant_of={c['variant_of']}, excluded={c['excluded']}; "
            f"SGGS w/ parallel={c['distinct_sggs_with_any_padavali_parallel']}/61)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"Reconciliation written: {args.output} ({c['total_entries']} entries: "
        f"unique={c['unique']}, duplicate_of={c['duplicate_of']}, "
        f"variant_of={c['variant_of']}, excluded={c['excluded']}; "
        f"SGGS w/ parallel={c['distinct_sggs_with_any_padavali_parallel']}/61)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
