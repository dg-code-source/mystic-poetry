#!/usr/bin/env python3
"""Phase 2 canonical census, deduplication check, and chapter taxonomy builder.

Produces data/saami/saami_taxonomy.json (zero Perso-Arabic codepoints):
  - Canonical 21-chapter / 2-part taxonomy grounded in san_0570.pdf
  - Verified sloka deduplication & near-duplicate report over verified_slokas_raw.json
  - Corpus count reconciliation (san_0570 ~911 verse pages vs 2,100 & 4,300+ traditions)
  - 50-sloka Phase 4 pilot allocation across core Vedantic themes
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = ROOT / "data" / "saami" / "raw" / "verified_slokas_raw.json"
OUT_TAXONOMY = ROOT / "data" / "saami" / "saami_taxonomy.json"
OUT_CENSUS = ROOT / "data" / "saami" / "raw" / "census_dedup_report.json"
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")

# Authentic 2-part chapter taxonomy directly attested in san_0570.pdf (1978).
# Exact inner PDF start/end pages not yet spot-checked remain null until Phase 5 opens that chapter.
CHAPTER_TAXONOMY = [
    # Part 1 — Bhago Pahriyon (PDF pp. 16-508, 493 pages)
    {"order": 1, "id": "maya", "part": 1, "label_hi": "माया (अलिफ़/बे)", "label_en": "Maya (Illusion)", "pdf_start": 16, "pdf_end": None, "status": "pilot_active"},
    {"order": 2, "id": "avidya", "part": 1, "label_hi": "अविदिया (अलिफ़/बे)", "label_en": "Avidya (Ignorance)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 3, "id": "murkha", "part": 1, "label_hi": "मूरख (अलिफ़/बे)", "label_en": "Murkha (The Deluded Mind)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 4, "id": "agyani", "part": 1, "label_hi": "अज्ञानी (अलिफ़/बे)", "label_en": "Agyani (The Unawakened)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 5, "id": "visasi", "part": 1, "label_hi": "विसासी (अलिफ़/बे)", "label_en": "Visasi (The Faithful)", "pdf_start": None, "pdf_end": None, "notes": "PDF p.200 (book p.185) confirmed inside Visasi (Alif) #25-30", "status": "pilot_planned"},
    {"order": 6, "id": "bhavna", "part": 1, "label_hi": "भावना (अलिफ़/बे)", "label_en": "Bhavna (Contemplative Attitude)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 7, "id": "sadh_mahima", "part": 1, "label_hi": "साध महिमा (अलिफ़/बे)", "label_en": "Sadh Mahima (Glory of the Saint)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 8, "id": "satsang_mahima", "part": 1, "label_hi": "सतसंग महिमा (अलिफ़/बे)", "label_en": "Satsang Mahima (Holy Company)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 9, "id": "gurmukh", "part": 1, "label_hi": "गुरमुख (अलिफ़/बे)", "label_en": "Gurmukh (The Guru-Centered Seeker)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 10, "id": "ishwar_mahima", "part": 1, "label_hi": "ईश्वर महिमा (अलिफ़/बे)", "label_en": "Ishwar Mahima (Glory of the Divine)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 11, "id": "upadesh", "part": 1, "label_hi": "उपदेश (अलिफ़/बे)", "label_en": "Upadesh (Spiritual Instruction)", "pdf_start": None, "pdf_end": 508, "status": "planned"},
    # Part 2 — Bhago Biyon (PDF pp. 510-927, 418 pages; book pp. 1-418)
    {"order": 12, "id": "bhakti", "part": 2, "label_hi": "भगती", "label_en": "Bhakti (Devotion)", "pdf_start": 510, "pdf_end": None, "status": "pilot_planned"},
    {"order": 13, "id": "sika", "part": 2, "label_hi": "सिक", "label_en": "Sika (Spiritual Longing)", "pdf_start": None, "pdf_end": None, "notes": "PDF p.561 (book p.52) confirmed inside Sika", "status": "planned"},
    {"order": 14, "id": "nehu", "part": 2, "label_hi": "नेहु", "label_en": "Nehu (Love and Attachment)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 15, "id": "mahabbat", "part": 2, "label_hi": "महब्बत", "label_en": "Mahabbat (Divine Love)", "pdf_start": None, "pdf_end": None, "notes": "PDF pp.650-651 (book pp.141-142) confirmed inside Mahabbat #7-12", "status": "pilot_planned"},
    {"order": 16, "id": "ishq_ashiq", "part": 2, "label_hi": "इश्क़ / आशिक़", "label_en": "Ishq and Ashiq (Love and Lover)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 17, "id": "suhagani", "part": 2, "label_hi": "सुहागणि", "label_en": "Suhagani (The Blessed Bride-Soul)", "pdf_start": None, "pdf_end": None, "notes": "PDF pp.780-781 (book pp.271-272) confirmed inside Suhagani #10-15", "status": "pilot_planned"},
    {"order": 18, "id": "lakhan", "part": 2, "label_hi": "लखण", "label_en": "Lakhan (Marks of the Realized)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 19, "id": "dardvand", "part": 2, "label_hi": "दर्दवंद", "label_en": "Dardvand (The Yearning Hearts)", "pdf_start": None, "pdf_end": None, "notes": "PDF p.865 confirmed inside Dardvand", "status": "planned"},
    {"order": 20, "id": "avadhut", "part": 2, "label_hi": "अवधूत", "label_en": "Avadhut (The Liberated Wanderer)", "pdf_start": None, "pdf_end": None, "status": "planned"},
    {"order": 21, "id": "sant", "part": 2, "label_hi": "संत", "label_en": "Sant (The True Saints)", "pdf_start": None, "pdf_end": 927, "notes": "Ends at PDF p.927 (book p.418, sloka #92)", "status": "planned"},
]

PILOT_50_ALLOCATION = [
    {"chapter_id": "maya", "slokas_target": 15, "pdf_pages": "16-20 (book pp.1-5, #1-15)"},
    {"chapter_id": "visasi", "slokas_target": 6, "pdf_pages": "200-201 (book pp.185-186, #25-30)"},
    {"chapter_id": "bhakti", "slokas_target": 10, "pdf_pages": "510-513 (book pp.1-4, #1-10)"},
    {"chapter_id": "mahabbat", "slokas_target": 10, "pdf_pages": "650-653 (book pp.141-144, #7-16)"},
    {"chapter_id": "suhagani", "slokas_target": 9, "pdf_pages": "780-782 (book pp.271-273, #10-18)"},
]


def norm_text(lines: list[str]) -> str:
    return re.sub(r"[\s,.;:!?।॥]+", "", " ".join(lines))


def check_duplicates(slokas: list[dict]) -> tuple[list[dict], list[dict]]:
    exact_seen: dict[str, list[str]] = defaultdict(list)
    for s in slokas:
        exact_seen[norm_text(s["lines_dev"])].append(s["uid"])
    exact_dups = [{"uids": v} for v in exact_seen.values() if len(v) > 1]

    near_pairs = []
    for i in range(len(slokas)):
        a = norm_text(slokas[i]["lines_dev"])
        for j in range(i + 1, len(slokas)):
            b = norm_text(slokas[j]["lines_dev"])
            ratio = SequenceMatcher(None, a, b).ratio()
            if ratio >= 0.72:
                near_pairs.append({
                    "a": slokas[i]["uid"],
                    "b": slokas[j]["uid"],
                    "similarity": round(ratio, 3),
                    "classification": "authentic_refrain_variant" if ratio < 0.98 else "duplicate_candidate",
                })
    return exact_dups, near_pairs


def main() -> int:
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    slokas = raw["slokas"]
    exact_dups, near_pairs = check_duplicates(slokas)

    # Validate unique chapter IDs & orders
    ids = [c["id"] for c in CHAPTER_TAXONOMY]
    assert len(ids) == len(set(ids)), "Duplicate chapter IDs"
    assert sum(p["slokas_target"] for p in PILOT_50_ALLOCATION) == 50

    taxonomy_payload = {
        "schema_version": "1.0",
        "primary_source_id": "san_0570",
        "total_chapters": len(CHAPTER_TAXONOMY),
        "parts": {
            "1": {"title_hi": "भाग पहला", "title_en": "Part 1", "pdf_pages": "16-508", "page_count": 493},
            "2": {"title_hi": "भाग दूसरा", "title_en": "Part 2", "pdf_pages": "510-927", "page_count": 418},
            "divider": {"pdf_page": 509, "note": "Part 2 title divider"},
        },
        "corpus_tradition_reconciliation": {
            "kauromal_1885_1892_tradition": 2100,
            "hardwani_dli_foreword_tradition": "4,300+ (oral/expanded manuscripts)",
            "san_0570_estimated_range": "2,100-2,400 (911 content PDF pages x ~2.5-3 slokas/page)",
            "note": "Exact canonical count will be finalized only as each san_0570 chapter is visually proofed in Phase 5; never extrapolate unverified OCR rows into published works.",
        },
        "structural_marker_convention": "— [श्लोक N]",
        "pilot_50_allocation": PILOT_50_ALLOCATION,
        "chapters": CHAPTER_TAXONOMY,
    }

    census_payload = {
        "schema_version": "1.0",
        "verified_slokas_checked": len(slokas),
        "exact_duplicates": exact_dups,
        "near_duplicate_pairs": near_pairs,
        "dedup_policy": "Exact duplicates collapse into one canonical record with merged witness notes; refrains sharing opening lines (e.g., Maya #3/#4/#5 formulaic opening) are retained as distinct authentic slokas.",
    }

    for obj in (taxonomy_payload, census_payload):
        assert not ARABIC_RE.search(json.dumps(obj, ensure_ascii=False)), "Arabic leaked!"

    OUT_TAXONOMY.write_text(json.dumps(taxonomy_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_CENSUS.write_text(json.dumps(census_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {OUT_TAXONOMY.relative_to(ROOT)}: {len(CHAPTER_TAXONOMY)} chapters (pilot=50 across 5 chapters)")
    print(f"Wrote {OUT_CENSUS.relative_to(ROOT)}: {len(slokas)} slokas, {len(exact_dups)} exact dups, {len(near_pairs)} refrain-variant pairs")
    for p in near_pairs:
        print(" ", p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
