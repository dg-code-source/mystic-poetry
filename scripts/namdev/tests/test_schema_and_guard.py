#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for scripts/namdev/schema.py and scripts/namdev/audit_guard.py."""

from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

NAMDEV_DIR = Path(__file__).resolve().parents[1]
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import audit_guard as ag  # noqa: E402
import schema as sc  # noqa: E402

SAMPLE_SHA256 = "a" * 64
SAMPLE_SHA1 = "b" * 40


def _raw_sggs(**overrides: object) -> dict[str, object]:
    rec: dict[str, object] = {
        "uid": "namdev_shabad_1",
        "id": 1,
        "genre": "shabad",
        "source_family": "sggs",
        "scope": "canonical_core",
        "source_ref": "SGGS Ang 345",
        "source_sha256": SAMPLE_SHA256,
        "content_origin": "source_extracted",
        "raga": "गउड़ी",
        "gurmukhi_lines": ["ਦੇਵਾ ਪਾਹਨ ਤਾਰੀਅਲੇ ॥"],
        "lines": ["देवा पाहन तारीअले ॥"],
        "sources": [{"collection": "sggs", "ref": "Ang 345"}],
        "attribution": None,
        "notes": [],
        "variants": [],
    }
    rec.update(overrides)
    return rec


def _canonical_work(**overrides: object) -> dict[str, object]:
    work: dict[str, object] = {
        "uid": "namdev_shabad_1",
        "id": 1,
        "poet": "sant-namdev",
        "poet_name": "संत नामदेव",
        "genre": "shabad",
        "genre_label": "आदि ग्रंथ शब्द",
        "scope": "canonical_core",
        "canonical_order": 1,
        "title": "देवा पाहन तारीअले",
        "theme": "भक्ति और कृपा",
        "theme_en": "Devotion and grace",
        "first_line": "देवा पाहन तारीअले ॥",
        "raga": "गउड़ी",
        "lines": ["देवा पाहन तारीअले ॥", "— [रहाउ]"],
        "hindi_gloss": ["देवा (हे प्रभु)", ""],
        "english_gloss": ["deva (O Lord)", ""],
        "hindi_line_translations": ["हे देव, तुमने पत्थर भी तार दिए।", ""],
        "english_line_translations": ["O Lord, You carried even stones across.", ""],
        "hindi_translation": "हे प्रभु, तेरी कृपा से पत्थर भी भवसागर पार कर गए।",
        "english_translation": "O Lord, by Your grace even stones crossed the ocean of existence.",
        "translation_hindi": "हे प्रभु, तेरी कृपा से पत्थर भी भवसागर पार कर गए।",
        "translation_english": "O Lord, by Your grace even stones crossed the ocean of existence.",
        "commentary": "प्रस्तुत पद में नामदेव ईश्वरीय कृपा की असीम शक्ति का स्मरण करते हैं।",
        "tags": ["भक्ति", "कृपा"],
        "sources": [{"collection": "sggs", "ref": "Ang 345"}],
        "source_ref": "SGGS Ang 345",
        "source_sha256": SAMPLE_SHA256,
        "source_family": "sggs",
        "content_origin": "authored_fresh",
        "attribution": None,
        "notes": [{"kind": "textual", "text": "उदाहरण टिप्पणी", "source_ref": "SGGS Ang 345"}],
        "variants": [{"kind": "orthography", "note": "उदाहरण पाठांतर", "source_ref": "SGGS Ang 345"}],
    }
    work.update(overrides)
    return work


def _composition(work_uid: str = "namdev_abhang_1", order: int = 1, **overrides: object) -> dict[str, object]:
    comp: dict[str, object] = {
        "composition_id": sc.make_composition_id(work_uid, order),
        "order": order,
        "title": f"अभंग {order}",
        "first_line": "प्रथम नमन करुं गणनाथा ।",
        "lines": ["प्रथम नमन करुं गणनाथा ।"],
        "hindi_gloss": ["प्रथम (सबसे पहले)"],
        "english_gloss": ["pratham (first)"],
        "hindi_line_translations": ["सबसे पहले मैं गणनाथ को नमन करता हूँ।"],
        "english_line_translations": ["First I bow to Gananatha."],
        "hindi_translation": "आरंभ में प्रभु को विनम्र प्रणाम।",
        "english_translation": "A humble salutation to the Lord at the beginning.",
        "translation_hindi": "आरंभ में प्रभु को विनम्र प्रणाम।",
        "translation_english": "A humble salutation to the Lord at the beginning.",
        "commentary": "मंगलाचरण के भाव में रचित अभंग।",
        "tags": ["प्रार्थना"],
        "source_ref": f"Wikisource revid=173076 #{order}",
        "source_sha256": SAMPLE_SHA256,
        "source_family": "wikisource_abhangagatha",
        "content_origin": "authored_fresh",
        "attribution": None,
        "notes": [],
        "variants": [],
    }
    comp.update(overrides)
    return comp


class SchemaTests(unittest.TestCase):
    def test_uid_grammar_and_appendix_rules(self) -> None:
        self.assertEqual(sc.make_uid("shabad", 1), "namdev_shabad_1")
        self.assertEqual(sc.make_uid("abhang", 42), "namdev_abhang_42")
        self.assertEqual(sc.make_uid("padavali", 7), "namdev_padavali_7")
        self.assertEqual(
            sc.make_uid("padavali", 3, appendix=True),
            "namdev_padavali_appendix_3",
        )
        self.assertEqual(
            sc.make_composition_id("namdev_abhang_1", 2),
            "namdev_abhang_1_c2",
        )

        # Reject leading zeros, zero ID, wrong prefix, or mismatched appendix scope.
        for bad in ("namdev_shabad_0", "namdev_shabad_01", "sant_namdev_shabad_1", "kabir_shabad_1"):
            self.assertTrue(sc.validate_uid(bad), f"expected invalid UID: {bad}")
        self.assertTrue(
            sc.validate_uid("namdev_padavali_1", genre="padavali", work_id=1, scope=sc.APPENDIX_SCOPE)
        )
        self.assertTrue(
            sc.validate_uid("namdev_padavali_appendix_1", genre="padavali", work_id=1, scope="canonical_core")
        )
        with self.assertRaises(sc.SchemaError):
            sc.make_uid("abhang", 1, appendix=True)

    def test_raw_record_valid_and_blocks_editorial_leakage(self) -> None:
        self.assertEqual(sc.validate_raw_record(_raw_sggs()), [])

        # Blocks modern translation / commentary / editorial fields in raw records.
        leaked = _raw_sggs(translation="copied translation", commentary="editor note")
        errs = sc.validate_raw_record(leaked)
        self.assertTrue(any("forbidden authored/editorial fields" in e for e in errs), errs)

        # Requires Gurmukhi witness and raga for SGGS raw records.
        missing_g = _raw_sggs(gurmukhi_lines=[])
        self.assertTrue(any("gurmukhi_lines" in e for e in sc.validate_raw_record(missing_g)))
        missing_raga = _raw_sggs(raga="")
        self.assertTrue(any("raga" in e for e in sc.validate_raw_record(missing_raga)))

        # Rejects Gurmukhi leakage in Devanagari published lines.
        mixed = _raw_sggs(lines=["ਦੇਵਾ पाहन"])
        self.assertTrue(any("Gurmukhi script leakage" in e for e in sc.validate_raw_record(mixed)))

    def test_canonical_work_alignment_scripts_and_copyright_firewall(self) -> None:
        self.assertEqual(sc.validate_canonical_work(_canonical_work()), [])

        # Copyright firewall: authored work cannot claim source_extracted.
        wrong_origin = _canonical_work(content_origin="source_extracted")
        errs = sc.validate_canonical_work(wrong_origin)
        self.assertTrue(any("authored_fresh" in e for e in errs), errs)

        # Non-structural blank gloss row must fail; structural marker row passes.
        blank_gloss = _canonical_work(hindi_gloss=["", ""])
        errs = sc.validate_canonical_work(blank_gloss)
        self.assertTrue(any("empty for non-structural" in e for e in errs), errs)

        # Devanagari in English field must fail.
        dev_in_eng = _canonical_work(english_gloss=["deva (हे प्रभु)", ""])
        errs = sc.validate_canonical_work(dev_in_eng)
        self.assertTrue(any("Devanagari in English" in e for e in errs), errs)

        # Mismatched translation_hindi / hindi_translation must fail.
        mismatch = _canonical_work(translation_hindi="अलग अनुवाद")
        errs = sc.validate_canonical_work(mismatch)
        self.assertTrue(any("must match" in e for e in errs), errs)

        # Notes/variants require structured objects with source_ref.
        bad_note = _canonical_work(notes=[{"kind": "textual", "text": "no source"}])
        errs = sc.validate_canonical_work(bad_note)
        self.assertTrue(any("source_ref" in e for e in errs), errs)

    def test_collection_work_and_canonical_ordering(self) -> None:
        col_work = _canonical_work(
            uid="namdev_abhang_1",
            id=1,
            genre="abhang",
            genre_label="अभंग",
            source_family="wikisource_abhangagatha",
            canonical_order=1,
            lines=[],
            hindi_gloss=[],
            english_gloss=[],
            hindi_line_translations=[],
            english_line_translations=[],
            hindi_translation="",
            english_translation="",
            translation_hindi="",
            translation_english="",
            commentary="",
            tags=["संग्रह"],
            sources=[{"collection": "wikisource_abhangagatha", "ref": "revid=173076"}],
            compositions=[_composition("namdev_abhang_1", 1), _composition("namdev_abhang_1", 2)],
        )
        del col_work["raga"]
        self.assertEqual(sc.validate_canonical_work(col_work), [])

        appendix_work = _canonical_work(
            uid="namdev_padavali_appendix_10",
            id=10,
            genre="padavali",
            genre_label="हिंदी पदावली",
            scope=sc.APPENDIX_SCOPE,
            group_id=sc.APPENDIX_GROUP_ID,
            source_family="padavali_v4_appendix",
            canonical_order=2,
            sources=[{"collection": "padavali_v4_appendix", "ref": "TBD"}],
        )
        del appendix_work["raga"]
        self.assertEqual(sc.validate_canonical_work(appendix_work), [])
        self.assertEqual(sc.validate_canonical_collection_order([col_work, appendix_work]), [])

        # Detect route collision (same genre, id) between canonical padavali and appendix.
        pad_collision = copy.deepcopy(appendix_work)
        pad_collision["uid"] = "namdev_padavali_10"
        pad_collision["scope"] = "canonical_core"
        pad_collision["source_family"] = "hindi_padavali"
        pad_collision["canonical_order"] = 3
        errs = sc.validate_canonical_collection_order([appendix_work, pad_collision])
        self.assertTrue(any("route collision" in e for e in errs), errs)

        # Detect out-of-order canonical_order.
        swapped = [appendix_work, col_work]
        errs = sc.validate_canonical_collection_order(swapped)
        self.assertTrue(any("out of canonical_order" in e for e in errs), errs)

    def test_live_provenance_manifest_validates(self) -> None:
        manifest = ag.load_provenance_manifest(ag.DEFAULT_PROVENANCE_PATH)
        self.assertGreaterEqual(len(manifest["sources"]), 8)
        locked = [s for s in manifest["sources"] if s["lock_status"] == "locked"]
        self.assertGreaterEqual(len(locked), 1)
        # Strict require_locked still rejects remaining ephemeral probe entries.
        errs = sc.validate_provenance_manifest(manifest, require_locked=True)
        self.assertTrue(any("not locked" in e for e in errs), errs)


class AuditGuardTests(unittest.TestCase):
    def test_forbidden_artifact_detection(self) -> None:
        bad_paths = [
            "data/namdev/.cache/page.json",
            "scripts/namdev/.cache/raw.txt",
            "data/namdev/downloads/book.pdf",
            "data/namdev/scans/p1.png",
            "data/namdev/ocr/out.txt",
            "data/namdev/raw/foo.PDF",
            "data/namdev/raw/foo.djvu",
            "data/namdev/raw/foo_djvu.txt",
            "data/namdev/raw/foo.ocr.txt",
            "data/namdev/raw/index.sqlite3",
            "scripts/namdev/cache.db",
            "scripts/namdev/img.webp",
            "content/namdev/archive.tar.gz",
        ]
        good_paths = [
            "data/namdev/provenance_manifest.json",
            "data/namdev/raw/sggs.json",
            "data/namdev/namdev_manifest.js",
            "scripts/namdev/schema.py",
            "scripts/namdev/logs/STATE.json",
            "content/namdev/Sant_Namdev_Shabad_Trilingual.md",
            "assets/img/logo.png",  # outside Namdev scope
        ]
        violations = ag.scan_paths_for_forbidden(bad_paths + good_paths)
        violated_set = {p for p, _ in violations}
        self.assertEqual(violated_set, set(bad_paths))

    def test_provenance_hash_verification_and_record_lock_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            snap = Path(tmp) / "witness.json"
            data = b'{"lines":["test"]}\n'
            snap.write_bytes(data)
            sha256 = hashlib.sha256(data).hexdigest()
            sha1 = hashlib.sha1(data).hexdigest()

            manifest = {
                "schema_version": 1,
                "poet_id": "sant-namdev",
                "phase": "2",
                "step": "2.1",
                "status": "locked",
                "updated_at": "2027-01-01T11:20:00Z",
                "notes": ["unit test"],
                "not_captured_pending_gaps": [],
                "sources": [
                    {
                        "id": "sggs_locked_test",
                        "source_family": "sggs",
                        "role": "locked_witness",
                        "source_url": "https://example.org/sggs",
                        "local_snapshot_path": str(snap),
                        "format": "json",
                        "bytes": len(data),
                        "sha256": sha256,
                        "sha1": sha1,
                        "captured_at": "2027-01-01T11:20:00Z",
                        "verified_at": "2027-01-01T11:20:00Z",
                        "ephemeral": False,
                        "lock_status": "locked",
                        "reverify_before_lock": False,
                        "copyright_status": "pd_original_verse",
                        "license_note": "Public domain original verse.",
                        "contains_excluded_fields": False,
                        "allowed_fields": ["lines"],
                        "excluded_fields": [],
                        "disposition": "locked_witness",
                        "linked_anomalies": [],
                    }
                ],
            }
            # Avoid /tmp/ rejection for locked entry check in non-/tmp simulation via mock path string test.
            if str(snap).startswith("/tmp/"):
                manifest["sources"][0]["lock_status"] = "probe_ephemeral"
                manifest["sources"][0]["ephemeral"] = True
                manifest["sources"][0]["reverify_before_lock"] = True

            manifest_path = Path(tmp) / "provenance_manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            report = ag.verify_provenance_hashes(manifest_path)
            self.assertEqual(report["errors"], [])
            self.assertEqual(report["passed"], 1)

            rec = _raw_sggs(source_sha256=sha256)
            self.assertEqual(ag.verify_record_source_hashes([rec], manifest), [])

            # Tampered snapshot fails hash check.
            snap.write_bytes(data + b" ")
            bad_report = ag.verify_provenance_hashes(manifest_path)
            self.assertTrue(bad_report["errors"])

            # Wrong family or disallowed disposition fails record check.
            bad_fam = _raw_sggs(source_sha256=sha256, genre="abhang", uid="namdev_abhang_1", source_family="wikisource_abhangagatha")
            self.assertTrue(ag.verify_record_source_hashes([bad_fam], manifest))

            manifest["sources"][0]["disposition"] = "probe_only_not_for_direct_import"
            self.assertTrue(ag.verify_record_source_hashes([rec], manifest))

    def test_live_hygiene_and_provenance_cli(self) -> None:
        self.assertEqual(ag.main(["--hygiene", "--provenance"]), 0)
        # --require-locked must fail while entries are still probe_ephemeral.
        self.assertEqual(ag.main(["--provenance", "--require-locked"]), 1)


if __name__ == "__main__":
    unittest.main()
