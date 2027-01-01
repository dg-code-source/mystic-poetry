#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Export gitignored per-wave source packets for Phase 6 authoring.

Reads ``data/namdev/canonical/census.json``, ``reconciliation.json``, and the
locked source files, writing compact wave packets under gitignored
``data/namdev/.cache/wave_packets/`` so every wave author reads exact original
lines, metadata, notes, and linked variant summaries without re-parsing raw dumps.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "data" / "namdev" / ".cache" / "wave_packets"

WAVES = [
    ("6.2", "shabad", 1, 61, "wave_6_2_shabad.json"),
    ("6.3a", "abhang", 1, 50, "wave_6_3a_abhang_1_50.json"),
    ("6.3b", "abhang", 51, 100, "wave_6_3b_abhang_51_100.json"),
    ("6.4a", "padavali", 1, 85, "wave_6_4a_padavali_1_85.json"),
    ("6.4b", "padavali", 86, 170, "wave_6_4b_padavali_86_170.json"),
]

GENRE_LABELS = {
    "shabad": "आदि ग्रंथ शब्द",
    "abhang": "अभंग",
    "padavali": "हिंदी पदावली",
}


def main() -> int:
    census = json.loads((ROOT / "data" / "namdev" / "canonical" / "census.json").read_text(encoding="utf-8"))
    recon = json.loads((ROOT / "data" / "namdev" / "canonical" / "reconciliation.json").read_text(encoding="utf-8"))
    sggs = {r["uid"]: r for r in json.loads((ROOT / "data" / "namdev" / "raw" / "sggs.json").read_text(encoding="utf-8"))["records"]}
    abh = {r["uid"]: r for r in json.loads((ROOT / "data" / "namdev" / "raw" / "abhangagatha.json").read_text(encoding="utf-8"))["records"]}
    pad = {r["uid"]: r for r in json.loads((ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json").read_text(encoding="utf-8"))["records"]}
    all_src = {**sggs, **abh, **pad}

    # Build reconciliation witness variant notes keyed by target canonical UID.
    witness_variants: dict[str, list[dict[str, str]]] = {}
    for e in recon["entries"]:
        if e["disposition"] in ("duplicate_of", "variant_of") and e.get("linked_uid"):
            kind = "reprint_witness" if e["disposition"] == "duplicate_of" else "recension_variant"
            witness_variants.setdefault(e["linked_uid"], []).append(
                {
                    "kind": kind,
                    "text": f"{e['source_record_id']} ({e['source_ref']}): {e['rationale']}",
                    "source_ref": e["source_ref"],
                }
            )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for wave_id, genre, lo, hi, fname in WAVES:
        items: list[dict[str, Any]] = []
        for w in census["works"]:
            if w["genre"] == genre and lo <= w["id"] <= hi:
                src = all_src[w["source_record_id"]]
                rec: dict[str, Any] = {
                    "uid": w["uid"],
                    "id": w["id"],
                    "poet": "sant-namdev",
                    "poet_name": "संत नामदेव",
                    "genre": genre,
                    "genre_label": GENRE_LABELS[genre],
                    "scope": w["scope"],
                    "canonical_order": w["canonical_order"],
                    "group_id": w["group_id"],
                    "group_label": w["group_label"],
                    "group_order": w["group_order"],
                    "source_family": w["source_family"],
                    "source_record_id": w["source_record_id"],
                    "source_ref": src["source_ref"],
                    "source_sha256": src["source_sha256"],
                    "sources": src["sources"],
                    "attribution": src.get("attribution"),
                    "lines": src["lines"],
                    "notes": src.get("notes", []),
                    "variants": list(src.get("variants", [])) + witness_variants.get(w["uid"], []),
                }
                if genre == "shabad":
                    for extra in (
                        "raga", "raga_en", "raga_gurmukhi", "raga_id", "ang", "angs",
                        "banidb_shabad_id", "gurmukhi_lines", "verse_ids", "rahaao_indices",
                        "end_marker", "end_marker_gurmukhi",
                    ):
                        rec[extra] = src[extra]
                elif genre == "abhang":
                    rec["truncated"] = src.get("truncated", False)
                    rec["signature_present"] = src.get("signature_present", True)
                else:
                    rec["section"] = src.get("section")
                    rec["source_number"] = src.get("source_number")
                items.append(rec)
        out_p = OUT_DIR / fname
        payload = {"wave_id": wave_id, "genre": genre, "works": items}
        out_p.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {out_p.name}: {len(items)} works, {sum(len(x['lines']) for x in items)} lines, {out_p.stat().st_size} B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
