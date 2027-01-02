#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply deterministic OCR repair rules from ``data/namdev/repair_map.json``.

Leaves ``data/namdev/raw/padavali.json`` untouched as the immutable extracted
witness and writes ``data/namdev/canonical/padavali_repaired.json`` atomically.
Every rule in ``repair_map.json`` is validated via
``verify_namdev.validate_repair_entry`` and must match the locked witness
SHA-256. Unresolved readings become structured ``ocr_uncertain`` notes rather
than guessed/invented text.

Usage:
    python3 scripts/namdev/apply_ocr_repairs.py
    python3 scripts/namdev/apply_ocr_repairs.py --check
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Sequence

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import audit_guard  # noqa: E402
import schema  # noqa: E402
import state  # noqa: E402
import verify_namdev  # noqa: E402

ROOT = HERE.parents[1]
DEFAULT_RAW_PATH = ROOT / "data" / "namdev" / "raw" / "padavali.json"
DEFAULT_REPAIR_MAP_PATH = ROOT / "data" / "namdev" / "repair_map.json"
DEFAULT_OUTPUT_PATH = ROOT / "data" / "namdev" / "canonical" / "padavali_repaired.json"


def validate_repair_map(repair_map: dict[str, Any]) -> list[str]:
    """Validate all rule arrays in ``data/namdev/repair_map.json``."""
    errors: list[str] = []
    if repair_map.get("schema_version") != 1:
        errors.append("repair_map.schema_version must be 1")
    if repair_map.get("poet_id") != schema.POET_ID:
        errors.append(f"repair_map.poet_id must be {schema.POET_ID!r}")
    seen_ids: set[str] = set()
    for section in ("header_rules", "line_delete_rules", "targeted_line_rules", "global_literal_rules", "page_ref_rules"):
        rules = repair_map.get(section)
        if section == "page_ref_rules" and rules is None:
            continue
        if not isinstance(rules, list):
            errors.append(f"repair_map.{section} must be a list")
            continue
        for idx, rule in enumerate(rules):
            errors.extend(verify_namdev.validate_repair_entry(rule, label=f"{section}[{idx}]"))
            if isinstance(rule, dict) and isinstance(rule.get("rule_id"), str):
                rid = rule["rule_id"]
                if rid in seen_ids:
                    errors.append(f"duplicate rule_id: {rid!r}")
                seen_ids.add(rid)
    unresolved = repair_map.get("unresolved_readings")
    if not isinstance(unresolved, list):
        errors.append("repair_map.unresolved_readings must be a list")
    else:
        for idx, item in enumerate(unresolved):
            if not isinstance(item, dict):
                errors.append(f"unresolved_readings[{idx}] must be an object")
                continue
            for req in ("uid", "line_index", "token", "reason", "source_ref"):
                if req not in item:
                    errors.append(f"unresolved_readings[{idx}] missing {req!r}")
    return errors


def build_repaired_padavali_document(
    *,
    raw_path: Path = DEFAULT_RAW_PATH,
    repair_map_path: Path = DEFAULT_REPAIR_MAP_PATH,
    manifest_path: Path = audit_guard.DEFAULT_PROVENANCE_PATH,
) -> dict[str, Any]:
    raw_doc = json.loads(raw_path.read_text(encoding="utf-8"))
    repair_map = json.loads(repair_map_path.read_text(encoding="utf-8"))
    map_errors = validate_repair_map(repair_map)
    if map_errors:
        raise RuntimeError(f"invalid repair_map.json: {map_errors[:5]}")

    if raw_doc["source_sha256"] != repair_map["source_sha256"]:
        raise RuntimeError("repair_map.source_sha256 != raw/padavali.json source_sha256")

    manifest = audit_guard.load_provenance_manifest(manifest_path)
    records = copy.deepcopy(raw_doc["records"])
    by_uid = {r["uid"]: r for r in records}

    # Index delete & targeted rules by uid so line indices refer to raw indices.
    delete_by_uid: dict[str, list[dict[str, Any]]] = {}
    for rule in repair_map["line_delete_rules"]:
        delete_by_uid.setdefault(rule["uid"], []).append(rule)

    targeted_by_uid: dict[str, list[dict[str, Any]]] = {}
    for rule in repair_map["targeted_line_rules"]:
        targeted_by_uid.setdefault(rule["uid"], []).append(rule)

    unresolved_by_uid: dict[str, list[dict[str, Any]]] = {}
    for item in repair_map["unresolved_readings"]:
        unresolved_by_uid.setdefault(item["uid"], []).append(item)

    page_ref_by_uid: dict[str, dict[str, Any]] = {}
    for rule in repair_map.get("page_ref_rules") or []:
        if rule["uid"] in page_ref_by_uid:
            raise RuntimeError(f"duplicate page_ref_rule for {rule['uid']}")
        page_ref_by_uid[rule["uid"]] = rule

    global_rules = repair_map["global_literal_rules"]

    lines_before = 0
    lines_after = 0
    deleted_lines = 0
    applied_replacements = 0
    repaired_uids: set[str] = set()
    rule_hit_counts: dict[str, int] = {}

    for rec in records:
        uid = rec["uid"]
        orig_lines = list(rec["lines"])
        lines_before += len(orig_lines)
        applied_refs: list[str] = []

        # Validate & apply targeted replacements on original raw indices first.
        work_lines = list(orig_lines)
        for rule in targeted_by_uid.get(uid, []):
            idx = int(rule["line_index"])
            old = rule["old"]
            new = rule["new"]
            if idx < 0 or idx >= len(work_lines) or old not in work_lines[idx]:
                raise RuntimeError(f"targeted rule {rule['rule_id']} failed to match {uid}[{idx}]")
            work_lines[idx] = work_lines[idx].replace(old, new, 1)
            applied_replacements += 1
            applied_refs.append(rule["rule_id"])
            rule_hit_counts[rule["rule_id"]] = rule_hit_counts.get(rule["rule_id"], 0) + 1
            repaired_uids.add(uid)

        # Mark deleted noise lines by raw index.
        del_indices: set[int] = set()
        for rule in delete_by_uid.get(uid, []):
            idx = int(rule["line_index"])
            if idx < 0 or idx >= len(orig_lines) or orig_lines[idx] != rule["old"]:
                raise RuntimeError(f"delete rule {rule['rule_id']} failed exact match on {uid}[{idx}]")
            del_indices.add(idx)
            deleted_lines += 1
            applied_replacements += 1
            applied_refs.append(rule["rule_id"])
            rule_hit_counts[rule["rule_id"]] = rule_hit_counts.get(rule["rule_id"], 0) + 1
            repaired_uids.add(uid)

        # Drop deleted lines and apply global deterministic punctuation rules.
        final_lines: list[str] = []
        for idx, line in enumerate(work_lines):
            if idx in del_indices:
                continue
            cur = line
            for rule in global_rules:
                if rule["old"] in cur:
                    cnt = cur.count(rule["old"])
                    cur = cur.replace(rule["old"], rule["new"])
                    applied_replacements += cnt
                    if rule["rule_id"] not in applied_refs:
                        applied_refs.append(rule["rule_id"])
                    rule_hit_counts[rule["rule_id"]] = rule_hit_counts.get(rule["rule_id"], 0) + cnt
                    repaired_uids.add(uid)
            cur = unicodedata.normalize("NFC", re.sub(r" +", " ", cur).strip())
            if cur:
                final_lines.append(cur)

        rec["lines"] = final_lines
        rec["refrain"] = final_lines[0]
        rec["repair_refs"] = applied_refs
        lines_after += len(final_lines)

        prule = page_ref_by_uid.get(uid)
        if prule is not None:
            if rec.get("page_ref") != prule["old"]:
                raise RuntimeError(
                    f"page_ref rule {prule['rule_id']} failed match on {uid}: {rec.get('page_ref')!r} != {prule['old']!r}"
                )
            rec["page_ref"] = prule["new"]
            applied_replacements += 1
            applied_refs.append(prule["rule_id"])
            rule_hit_counts[prule["rule_id"]] = rule_hit_counts.get(prule["rule_id"], 0) + 1
            repaired_uids.add(uid)

        for item in unresolved_by_uid.get(uid, []):
            rec["notes"].append(
                {
                    "kind": "ocr_uncertain",
                    "text": f"Unresolved OCR token {item['token']!r} at raw line {item['line_index']}: {item['reason']}",
                    "source_ref": item["source_ref"],
                }
            )

        errs = schema.validate_raw_record(rec)
        if errs:
            raise RuntimeError(f"repaired record failed schema validation for {uid}: {errs}")

    # Verify every single record still traces to the locked witness SHA-256.
    lock_errs = audit_guard.verify_record_source_hashes(records, manifest, require_locked=True)
    if lock_errs:
        raise RuntimeError(f"provenance lock check failed: {lock_errs[:5]}")

    # Sanity-check every targeted/delete/page_ref rule fired at least once.
    for section in ("line_delete_rules", "targeted_line_rules", "page_ref_rules"):
        for rule in repair_map.get(section) or []:
            if rule_hit_counts.get(rule["rule_id"], 0) != 1:
                raise RuntimeError(f"expected rule {rule['rule_id']} to fire exactly once")

    return {
        "schema_version": 1,
        "poet_id": schema.POET_ID,
        "source_family": "hindi_padavali",
        "provenance_id": raw_doc["provenance_id"],
        "source_sha256": raw_doc["source_sha256"],
        "repair_map_path": "data/namdev/repair_map.json",
        "counts": {
            "records": len(records),
            "lines_before": lines_before,
            "lines_after": lines_after,
            "deleted_noise_lines": deleted_lines,
            "repaired_records": len(repaired_uids),
            "applied_replacements": applied_replacements,
            "header_rules_documented": len(repair_map["header_rules"]),
            "unresolved_count": len(repair_map["unresolved_readings"]),
        },
        "rule_hit_counts": dict(sorted(rule_hit_counts.items())),
        "records": records,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Apply deterministic OCR repairs from data/namdev/repair_map.json."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output path (default: data/namdev/canonical/padavali_repaired.json)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing output matches deterministic regeneration",
    )
    args = parser.parse_args(argv)

    doc = build_repaired_padavali_document()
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
            f"Padavali repair check: PASS ({c['records']} pads, {c['lines_before']}->{c['lines_after']} lines, "
            f"{c['repaired_records']} repaired records, {c['applied_replacements']} replacements, "
            f"{c['unresolved_count']} unresolved)"
        )
        return 0

    state.atomic_write_bytes(args.output, payload)
    c = doc["counts"]
    print(
        f"Padavali repaired written: {args.output} ({c['records']} pads, {c['lines_before']}->{c['lines_after']} lines, "
        f"{c['repaired_records']} repaired records, {c['applied_replacements']} replacements, "
        f"{c['unresolved_count']} unresolved)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
