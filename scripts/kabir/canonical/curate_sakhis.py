# -*- coding: utf-8 -*-
"""Deterministic curated Sakhi content builder for the Kabir canonical core.

Phase 3.5 produces ``data/kabir/canonical/curated/sakhis.json`` from three
pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (59 sakhi
  ang works / 2,806 legacy rows);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* the immutable raw ``data/kabir/canonical/raw/granthavali_sakhis.json``
  (59 angs, 807 main sakhis / 1,618 main lines, 177 notes, 137 variants).

Each reader work preserves its legacy UID, metadata, and raag/ang TOC order.
Legacy line content is migrated onto the clean two-line main sakhis (six lines
for Besaas #1); note/variant/OCR rows are excluded from verse coverage and raw
notes/variants are attached verbatim. Seven main lines absent from the legacy
baseline receive fresh, line-aligned Hindi/English glosses and translations.
No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_sakhis
    python3 -m scripts.kabir.canonical.curate_sakhis --check
    python3 scripts/kabir/canonical/curate_sakhis.py --check
"""

from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import audit_all_translations as AUDIT  # noqa: E402
from scripts.kabir.canonical import migrate_curated as M  # noqa: E402
from scripts.kabir.canonical import schema as S  # noqa: E402

LEGACY_PATH = M.LEGACY_PATH
MIGRATION_MAP_PATH = ROOT / "data" / "kabir" / "canonical" / "migration_map.json"
RAW_SAKHIS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "granthavali_sakhis.json"
)
OUTPUT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "sakhis.json"
)

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_sakhis"
CURATED_GENRE = "sakhi"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_SAKHIS_SHA256 = (
    "2c68ab579fcd21a46183a4324e081647b5ba5b7926cb6b177c520d446a9935ec"
)

EXPECTED_WORK_COUNT = S.TARGET_GV_SAKHI_ANG_COUNT  # 59
EXPECTED_COMPOSITION_COUNT = S.TARGET_GV_MAIN_SAKHI_COUNT  # 807
EXPECTED_MAIN_LINE_COUNT = S.TARGET_GV_MAIN_SAKHI_LINE_COUNT  # 1618
EXPECTED_NOTE_COUNT = S.TARGET_GV_MAIN_SAKHI_NOTE_COUNT  # 177
EXPECTED_VARIANT_COUNT = S.TARGET_GV_MAIN_SAKHI_VARIANT_COUNT  # 137
EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES = 1
EXPECTED_MIGRATED_WORK_COUNT = 59
EXPECTED_MIGRATED_LEGACY_LINE_COUNT = 2806
EXPECTED_LEGACY_MAPPED_MAIN_LINES = 1611
EXPECTED_AUTHORED_GAP_LINES = 7
EXPECTED_RAW_SOURCE_LINE_COUNT = 2074
EXPECTED_BESAAS_LINE_COUNT = 6
EXPECTED_STANDARD_SAKHI_LINE_COUNT = 2
EXPECTED_SAKHI_SOURCE_FILE_COUNT = 60
EXPECTED_FRONTMATTER_LINE_COUNT = 3

LINE_CONTENT_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)
TOP_LEVEL_KEYS = (
    "schema_version",
    "generator",
    "genre",
    "source_snapshot",
    "summary",
    "works",
)
SUMMARY_KEYS = (
    "works",
    "compositions",
    "main_lines",
    "migrated_legacy_works",
    "legacy_mapped_main_lines",
    "authored_gap_lines",
    "notes",
    "variants",
    "editorial_frontmatter_entries",
    "hindi_gloss_lines",
    "english_gloss_lines",
    "hindi_line_translation_lines",
    "english_line_translation_lines",
)
PRESERVED_LEGACY_METADATA_FIELDS = (
    "title",
    "theme",
    "theme_en",
    "first_line",
    "hindi_translation",
    "english_translation",
    "commentary",
    "tags",
)
WORK_REQUIRED_KEYS = frozenset(
    {
        "uid",
        "genre",
        "scope",
        "canonical_order",
        *PRESERVED_LEGACY_METADATA_FIELDS,
        "content_origin",
        "sources",
        "lines",
        "compositions",
    }
)
WORK_OPTIONAL_KEYS = frozenset({"editorial_frontmatter"})
COMPOSITION_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "title",
        "ang_key",
        "ang_index",
        "ang_title",
        "sakhi_number",
        "source_ref",
        "sources",
        "lines",
        *LINE_CONTENT_FIELDS,
    }
)
COMPOSITION_OPTIONAL_KEYS = frozenset({"notes", "variants"})
FRONTMATTER_ENTRY_KEYS = frozenset(
    {
        "frontmatter_index",
        "ang_key",
        "ang_index",
        "kind",
        "text",
        "source_ref",
    }
)
RAW_TOP_LEVEL_KEYS = frozenset(
    {
        "schema_version",
        "collection",
        "source_files",
        "count",
        "records",
        "ang_count",
        "main_count",
        "main_line_count",
        "note_count",
        "variant_count",
        "source_line_count",
        "ang_order",
        "frontmatter",
    }
)
RAW_RECORD_REQUIRED_KEYS = frozenset(
    {
        "composition_id",
        "order",
        "ang_key",
        "ang_index",
        "ang_title",
        "sakhi_number",
        "title",
        "source_ref",
        "lines",
        "end_marker",
        "sources",
        "notes",
        "variants",
    }
)
RAW_FRONTMATTER_REQUIRED_KEYS = frozenset(
    {"ang_key", "ang_index", "kind", "text", "source_ref"}
)

EXPECTED_SUMMARY = {
    "works": EXPECTED_WORK_COUNT,
    "compositions": EXPECTED_COMPOSITION_COUNT,
    "main_lines": EXPECTED_MAIN_LINE_COUNT,
    "migrated_legacy_works": EXPECTED_MIGRATED_WORK_COUNT,
    "legacy_mapped_main_lines": EXPECTED_LEGACY_MAPPED_MAIN_LINES,
    "authored_gap_lines": EXPECTED_AUTHORED_GAP_LINES,
    "notes": EXPECTED_NOTE_COUNT,
    "variants": EXPECTED_VARIANT_COUNT,
    "editorial_frontmatter_entries": EXPECTED_EDITORIAL_FRONTMATTER_ENTRIES,
    "hindi_gloss_lines": EXPECTED_MAIN_LINE_COUNT,
    "english_gloss_lines": EXPECTED_MAIN_LINE_COUNT,
    "hindi_line_translation_lines": EXPECTED_MAIN_LINE_COUNT,
    "english_line_translation_lines": EXPECTED_MAIN_LINE_COUNT,
}


# ---------------------------------------------------------------------------
# Fresh authored content for 7 main lines absent from the legacy baseline
# ---------------------------------------------------------------------------

AUTHORED_LINE_CONTENT: Mapping[str, Mapping[str, Any]] = {
    "main:gv_sakhi_chitavani_30:0": {
        "text": "इहि औसरि चेत्या नहीं, पसु ज्यूँ पाली देह।",
        "hindi_gloss": (
            "इहि (इस) औसरि (अवसर पर) चेत्या नहीं (सचेत/सावधान नहीं हुआ), "
            "पसु (पशु) ज्यूँ (की भाँति) पाली (पाली/पोसी) देह (शरीर)।"
        ),
        "english_gloss": (
            "ihi (this) ausari (opportunity) chetya nahin (did not become aware), "
            "pasu jyun (like an animal) pali (cherished) deh (body).."
        ),
        "hindi_line_translation": (
            "इस उपयुक्त अवसर पर भी तू सचेत नहीं हुआ; तूने पशु की भाँति "
            "केवल अपने शरीर को पाला।"
        ),
        "english_line_translation": (
            "Even at this opportune moment you did not awake; like a beast "
            "you merely tended your body."
        ),
    },
    "main:gv_sakhi_chitavani_30:1": {
        "text": "राम नाम जाण्या नहीं, अति पड़ी मुख षेह्ड्ड30॥",
        "hindi_gloss": (
            "राम (ईश्वर) नाम (नाम-स्मरण) जाण्या नहीं (नहीं जाना), "
            "अति (अत्यंत) पड़ी (पड़ गई) मुख (मुख पर) षेह्ड्ड "
            "(स्रोत-पाठ; कलंक/कालिमा)॥30॥"
        ),
        "english_gloss": (
            "ram (Lord) nam (name) janya nahin (did not know), "
            "ati (utterly) padi (fell) mukh (on the face) shehdd "
            "(corrupted source reading: mark of disgrace)..30.."
        ),
        "hindi_line_translation": (
            "तूने राम-नाम नहीं जाना; अत्यंत कलंक तेरे मुख पर पड़ गया॥30॥"
        ),
        "english_line_translation": (
            "You never came to know the Lord's name; utter disgrace has "
            "fallen upon your face. ..30.."
        ),
    },
    "main:gv_sakhi_besaas_1:0": {
        "text": "जिनि नर हरि जठराँह, उदिकै थैं षंड प्रगट कियौ।",
        "hindi_gloss": (
            "जिनि (जिस) नर (प्राणी) हरि (प्रभु) जठराँह (जठर/गर्भ में), "
            "उदिकै थैं (उदर-जल से) षंड (शरीर-रूप/खंड) प्रगट कियौ "
            "(प्रकट किया)।"
        ),
        "english_gloss": (
            "jini (whose) nar (mortal) hari (Lord) jatharanh (in the womb), "
            "udikai thain (from the generative waters) shand (bodily frame) "
            "pragat kiyau (brought forth).."
        ),
        "hindi_line_translation": (
            "जिस प्राणी का हरि ने जठर में उदर-जल से शरीर-रूप प्रकट किया,"
        ),
        "english_line_translation": (
            "In the womb the Lord brought forth the mortal's bodily frame "
            "from the generative waters;"
        ),
    },
    "main:gv_sakhi_besaas_1:1": {
        "text": "सिरजे श्रवण कर चरन, जीव जीभ मुख तास दीयो॥",
        "hindi_gloss": (
            "सिरजे (रचे) श्रवण (कान) कर (हाथ) चरन (चरण/पैर), "
            "जीव (प्राण) जीभ (जिह्वा) मुख (मुँह) तास (श्वास/प्राण-वायु) "
            "दीयो (दिया)॥"
        ),
        "english_gloss": (
            "siraje (fashioned) shravan (ears) kar (hands) charan (feet), "
            "jiv (life) jibh (tongue) mukh (mouth) taas (breath) deeyo "
            "(gave).."
        ),
        "hindi_line_translation": (
            "उसने कान, हाथ और पैर रचे तथा प्राण, जिह्वा, मुख और श्वास दिए।"
        ),
        "english_line_translation": (
            "He fashioned ears, hands and feet, and gave life, tongue, "
            "mouth and breath."
        ),
    },
    "main:gv_sakhi_besaas_1:2": {
        "text": "उरध पाव अरध सीस, बीस पषां इम रषियौ।",
        "hindi_gloss": (
            "उरध (ऊपर) पाव (पैर) अरध (आधा) सीस (सिर), बीस (गिनती "
            "की संख्या) पषां (पार्श्व/पसलियाँ) इम (इस प्रकार) रषियौ "
            "(रचाया)।"
        ),
        "english_gloss": (
            "uradh (upward) pav (feet) aradh (half) sees (head), "
            "bees (twenty) pashan (side ribs) im (thus) rashiyau (shaped).."
        ),
        "hindi_line_translation": (
            "पैर ऊपर, सिर आधा और बीस पसलियाँ—इस प्रकार उसने शरीर गढ़ा।"
        ),
        "english_line_translation": (
            "With feet upward, half a head and twenty ribs, He shaped him thus."
        ),
    },
    "main:gv_sakhi_besaas_1:3": {
        "text": "अंन पान जहां जरै, तहाँ तैं अनल न चषियौ॥",
        "hindi_gloss": (
            "अंन (अन्न) पान (जल) जहां (जहाँ) जरै (पचते/जलते हैं), "
            "तहाँ (वहाँ) तैं (से) अनल (अग्नि) न (नहीं) चषियौ "
            "(उसे जलाती/स्पर्श करती)॥"
        ),
        "english_gloss": (
            "ann (food) paan (water) jahan (where) jarai (are consumed), "
            "tahan (there) tain (from) anal (fire) na (not) chashiyau "
            "(scorches him).."
        ),
        "hindi_line_translation": (
            "जहाँ अन्न-जल पचते हैं, वहाँ की अग्नि उसे नहीं जलाती।"
        ),
        "english_line_translation": (
            "Where food and water are consumed, the inner fire there does "
            "not scorch him."
        ),
    },
    "main:gv_sakhi_gurshish_hera_12:0": {
        "text": "प्रेमी ढूँढ़त मैं फिरौं, प्रेमी मिलै न कोइ।",
        "hindi_gloss": (
            "प्रेमी (सच्चा प्रेमी) ढूँढ़त (ढूँढ़ता हुआ) मैं (स्वयं) फिरौं "
            "(फिरता हूँ), प्रेमी (प्रेमी/प्रेमी-जन) मिलै (मिले) न (नहीं) "
            "कोइ (कोई)।"
        ),
        "english_gloss": (
            "premi (true lover) dhundhat (searching) main (I) phiraun "
            "(wander), premi (a lover) milai (is met) na (not) koi (anyone).."
        ),
        "hindi_line_translation": (
            "मैं प्रेमी को ढूँढ़ता हुआ फिरता हूँ, पर कोई सच्चा प्रेमी नहीं मिलता।"
        ),
        "english_line_translation": (
            "Searching for a true lover I wander, yet I meet no lover anywhere."
        ),
    },
}


class CuratedSakhiError(RuntimeError):
    """Raised when curated sakhi inputs or artifacts violate the contract."""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise CuratedSakhiError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedSakhiError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedSakhiError(message)


def _mapping(value: Any, *, where: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise CuratedSakhiError(f"{where}: expected an object")
    return value


def _string(value: Any, *, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CuratedSakhiError(f"{where}: expected a non-empty string")
    return value


def _positive_int(value: Any, *, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise CuratedSakhiError(f"{where}: expected a positive integer")
    return value


def _nonnegative_int(value: Any, *, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise CuratedSakhiError(f"{where}: expected a non-negative integer")
    return value


def _ordered_ang_targets() -> tuple[dict[str, Any], ...]:
    return tuple(
        {**target, "order": order}
        for order, target in enumerate(S.GV_SAKHI_ANG_TARGETS, start=1)
    )


def _load_and_verify_sources() -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
]:
    legacy, _reconciliation, raws, migration_snapshot = (
        M.load_and_verify_inputs()
    )
    migration_map = _load_json(MIGRATION_MAP_PATH)
    if not isinstance(migration_map, dict):
        raise CuratedSakhiError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedSakhiError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_sakhis = raws["gv_sakhi"]
    raw_sha = _sha256_file(RAW_SAKHIS_PATH)
    if raw_sha != RAW_SAKHIS_SHA256:
        raise CuratedSakhiError(
            "Raw sakhis hash mismatch: "
            f"expected {RAW_SAKHIS_SHA256}, got {raw_sha}"
        )
    if not isinstance(raw_sakhis, Mapping):
        raise CuratedSakhiError("Raw sakhis artifact must be a JSON object")
    if raw_sakhis.get("count") != EXPECTED_COMPOSITION_COUNT:
        raise CuratedSakhiError("Raw sakhi count field mismatch")
    snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": migration_snapshot["legacy"]["sha256"],
            "works": EXPECTED_MIGRATED_WORK_COUNT,
            "lines": EXPECTED_MIGRATED_LEGACY_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": actual_migration_sha,
        },
        "raw": [
            {
                "collection": "gv_sakhi",
                "path": "data/kabir/canonical/raw/granthavali_sakhis.json",
                "sha256": raw_sha,
            },
        ],
    }
    return legacy, migration_map, raw_sakhis, snapshot


def _raw_sakhi_records(raw_sakhis: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    raw = _mapping(raw_sakhis, where="raw sakhis")
    if set(raw) != RAW_TOP_LEVEL_KEYS:
        raise CuratedSakhiError("Raw sakhis top-level keys mismatch")
    if raw.get("collection") != "gv_sakhi":
        raise CuratedSakhiError("Raw sakhis collection mismatch")
    if raw.get("schema_version") != "1.0":
        raise CuratedSakhiError("Raw sakhis schema_version mismatch")
    if raw.get("count") != EXPECTED_COMPOSITION_COUNT:
        raise CuratedSakhiError("Raw sakhis count field mismatch")
    if raw.get("ang_count") != EXPECTED_WORK_COUNT:
        raise CuratedSakhiError("Raw sakhis ang_count field mismatch")
    if raw.get("main_count") != EXPECTED_COMPOSITION_COUNT:
        raise CuratedSakhiError("Raw sakhis main_count field mismatch")
    if raw.get("main_line_count") != EXPECTED_MAIN_LINE_COUNT:
        raise CuratedSakhiError("Raw sakhis main_line_count field mismatch")
    if raw.get("note_count") != EXPECTED_NOTE_COUNT:
        raise CuratedSakhiError("Raw sakhis note_count field mismatch")
    if raw.get("variant_count") != EXPECTED_VARIANT_COUNT:
        raise CuratedSakhiError("Raw sakhis variant_count field mismatch")
    if raw.get("source_line_count") != EXPECTED_RAW_SOURCE_LINE_COUNT:
        raise CuratedSakhiError("Raw sakhis source_line_count field mismatch")
    source_files = raw.get("source_files")
    if (
        not isinstance(source_files, list)
        or len(source_files) != EXPECTED_SAKHI_SOURCE_FILE_COUNT
    ):
        raise CuratedSakhiError("Raw sakhis source_files count mismatch")

    ang_order = raw.get("ang_order")
    if not isinstance(ang_order, list) or len(ang_order) != EXPECTED_WORK_COUNT:
        raise CuratedSakhiError("Raw sakhis ang_order must have 59 entries")
    targets = _ordered_ang_targets()
    seen_angs: set[str] = set()
    ang_source_files: dict[str, str] = {}
    for index, (ang, target) in enumerate(zip(ang_order, targets), start=1):
        if not isinstance(ang, Mapping):
            raise CuratedSakhiError(f"Raw sakhis ang_order[{index - 1}] invalid")
        if (
            ang.get("order") != index
            or ang.get("key") != target["key"]
            or ang.get("title_hi") != target["title_hi"]
            or ang.get("main_count") != target["main_count"]
        ):
            raise CuratedSakhiError(
                f"Raw sakhis ang_order[{index - 1}] mismatch for {target['key']}"
            )
        if ang.get("key") in seen_angs:
            raise CuratedSakhiError("Raw sakhis duplicate ang key")
        seen_angs.add(ang.get("key"))
        if not isinstance(ang.get("source_file"), str) or not ang.get(
            "source_file"
        ):
            raise CuratedSakhiError("Raw sakhis ang source_file missing")
        ang_source_files[ang["key"]] = ang["source_file"]
        if ang.get("first_sakhi_number") != 1:
            raise CuratedSakhiError("Raw sakhis ang first_sakhi_number mismatch")
        if ang.get("last_sakhi_number") != target["main_count"]:
            raise CuratedSakhiError("Raw sakhis ang last_sakhi_number mismatch")

    records = raw.get("records")
    if not isinstance(records, list) or len(records) != EXPECTED_COMPOSITION_COUNT:
        raise CuratedSakhiError("Raw sakhis records count mismatch")
    expected_by_ang = {target["key"]: target for target in targets}
    counts: dict[str, int] = {target["key"]: 0 for target in targets}
    seen_orders: set[int] = set()
    seen_numbers: dict[str, set[int]] = {target["key"]: set() for target in targets}
    total_lines = 0
    total_notes = 0
    total_variants = 0
    for order, record in enumerate(records, start=1):
        if not isinstance(record, Mapping):
            raise CuratedSakhiError(f"Raw sakhi record {order} must be an object")
        if set(record) != RAW_RECORD_REQUIRED_KEYS:
            raise CuratedSakhiError(f"Raw sakhi record {order} keys mismatch")
        if record.get("order") != order or order in seen_orders:
            raise CuratedSakhiError(f"Raw sakhi record {order} order mismatch")
        seen_orders.add(order)
        ang_key = record.get("ang_key")
        target = expected_by_ang.get(ang_key)
        if target is None:
            raise CuratedSakhiError(f"Raw sakhi record {order} unknown ang_key")
        if (
            record.get("ang_index") != target["order"]
            or record.get("ang_title") != target["title_hi"]
        ):
            raise CuratedSakhiError(f"Raw sakhi record {order} ang identity mismatch")
        counts[ang_key] += 1
        sakhi_number = _positive_int(
            record.get("sakhi_number"), where=f"raw sakhi {order} sakhi_number"
        )
        if (
            sakhi_number != counts[ang_key]
            or sakhi_number in seen_numbers[ang_key]
        ):
            raise CuratedSakhiError(
                f"Raw sakhi record {order} sakhi_number sequence mismatch"
            )
        seen_numbers[ang_key].add(sakhi_number)
        expected_id = f"gv_sakhi_{ang_key}_{sakhi_number}"
        if record.get("composition_id") != expected_id:
            raise CuratedSakhiError(
                f"Raw sakhi record {order} composition_id mismatch"
            )
        if record.get("title") != f"{target['title_hi']} {sakhi_number}":
            raise CuratedSakhiError(f"Raw sakhi record {order} title mismatch")
        source_ref = _string(
            record.get("source_ref"), where=f"raw sakhi {order} source_ref"
        )
        expected_source_ref = (
            f"{ang_source_files[ang_key]}#{sakhi_number}"
        )
        if source_ref != expected_source_ref:
            raise CuratedSakhiError(f"Raw sakhi record {order} source_ref mismatch")
        lines = record.get("lines")
        if not isinstance(lines, list) or not lines:
            raise CuratedSakhiError(f"Raw sakhi record {order} lines missing")
        if any(not isinstance(line, str) or not line.strip() for line in lines):
            raise CuratedSakhiError(f"Raw sakhi record {order} line invalid")
        expected_len = (
            EXPECTED_BESAAS_LINE_COUNT
            if expected_id == "gv_sakhi_besaas_1"
            else EXPECTED_STANDARD_SAKHI_LINE_COUNT
        )
        if len(lines) != expected_len:
            raise CuratedSakhiError(
                f"Raw sakhi record {order} line count mismatch"
            )
        total_lines += len(lines)
        sources = record.get("sources")
        if not isinstance(sources, list) or len(sources) != 1:
            raise CuratedSakhiError(f"Raw sakhi record {order} sources mismatch")
        source = _mapping(sources[0], where=f"raw sakhi {order} source")
        if (
            source.get("collection") != "gv_sakhi"
            or source.get("ref") != source_ref
        ):
            raise CuratedSakhiError(f"Raw sakhi record {order} source mismatch")
        notes = record.get("notes")
        variants = record.get("variants")
        if not isinstance(notes, list) or not isinstance(variants, list):
            raise CuratedSakhiError(f"Raw sakhi record {order} notes/variants invalid")
        for note in notes:
            try:
                S.validate_note(note, where=f"raw sakhi {order} note")
            except S.SchemaError as exc:
                raise CuratedSakhiError(str(exc)) from exc
        for variant in variants:
            try:
                S.validate_variant(variant, where=f"raw sakhi {order} variant")
            except S.SchemaError as exc:
                raise CuratedSakhiError(str(exc)) from exc
            if variant.get("related_to") != expected_id:
                raise CuratedSakhiError(
                    f"Raw sakhi record {order} variant related_to mismatch"
                )
        total_notes += len(notes)
        total_variants += len(variants)
        end_marker = record.get("end_marker")
        if not isinstance(end_marker, Mapping):
            raise CuratedSakhiError(f"Raw sakhi record {order} end_marker invalid")
        if not isinstance(end_marker.get("raw"), str) or not isinstance(
            end_marker.get("numbers"), list
        ):
            raise CuratedSakhiError(f"Raw sakhi record {order} end_marker invalid")
    for target in targets:
        if counts[target["key"]] != target["main_count"]:
            raise CuratedSakhiError(
                f"Raw ang {target['key']} count {counts[target['key']]} != "
                f"{target['main_count']}"
            )
    if total_lines != EXPECTED_MAIN_LINE_COUNT:
        raise CuratedSakhiError("Raw sakhis main line total mismatch")
    if total_notes != EXPECTED_NOTE_COUNT:
        raise CuratedSakhiError("Raw sakhis notes total mismatch")
    if total_variants != EXPECTED_VARIANT_COUNT:
        raise CuratedSakhiError("Raw sakhis variants total mismatch")

    frontmatter = raw.get("frontmatter")
    if not isinstance(frontmatter, list) or len(frontmatter) != 1:
        raise CuratedSakhiError("Raw sakhis frontmatter must have 1 entry")
    entry = _mapping(frontmatter[0], where="raw sakhis frontmatter")
    if set(entry) != RAW_FRONTMATTER_REQUIRED_KEYS:
        raise CuratedSakhiError("Raw sakhis frontmatter keys mismatch")
    if (
        entry.get("ang_key") != "gurudev"
        or entry.get("ang_index") != 1
        or entry.get("kind") != "editorial"
    ):
        raise CuratedSakhiError("Raw sakhis frontmatter identity mismatch")
    _string(entry.get("text"), where="raw sakhis frontmatter text")
    _string(entry.get("source_ref"), where="raw sakhis frontmatter source_ref")
    if entry.get("source_ref") != f"{ang_source_files['gurudev']}#frontmatter-L5":
        raise CuratedSakhiError("Raw sakhis frontmatter source_ref mismatch")
    if len(entry["text"].split("\n")) != EXPECTED_FRONTMATTER_LINE_COUNT:
        raise CuratedSakhiError("Raw sakhis frontmatter line count mismatch")
    return records


def _validate_quality_line(
    *, where: str, field: str, text: str, lang: str
) -> None:
    if not isinstance(text, str) or not text.strip():
        raise CuratedSakhiError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN if lang == "en" else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedSakhiError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedSakhiError(f"{where}: English {field} contains Devanagari")
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedSakhiError(f"{where}: English {field} contains no Latin")
    if field in ("hindi_gloss", "english_gloss") and AUDIT.has_circular_definition(
        text, lang, placeholder
    ):
        raise CuratedSakhiError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _aggregate_sources(
    compositions: Sequence[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    sources: list[dict[str, Any]] = []
    seen: set[str] = set()
    for composition in compositions:
        for source in composition.get("sources", []):
            key = json.dumps(
                source, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            )
            if key in seen:
                continue
            seen.add(key)
            sources.append(copy.deepcopy(source))
    return sources


def _parse_target(target: str, *, kind: str, where: str) -> list[str]:
    parts = target.split(":")
    if not parts or parts[0] != kind:
        raise CuratedSakhiError(f"{where}: target prefix mismatch {target!r}")
    return parts


def _validate_sakhi_target(
    target: str,
    kind: str,
    *,
    records_by_cid: Mapping[str, Mapping[str, Any]],
    raw_sakhis: Mapping[str, Any],
    where: str,
    allowed_ang: str,
) -> None:
    parts = _parse_target(target, kind=kind, where=where)
    if kind in ("main", "note", "variant"):
        if len(parts) not in (3, 4):
            raise CuratedSakhiError(f"{where}: malformed {kind} target {target!r}")
        record = records_by_cid.get(parts[1])
        if record is None or record.get("ang_key") != allowed_ang:
            raise CuratedSakhiError(
                f"{where}: {kind} target outside work {target!r}"
            )
        if kind == "main":
            if len(parts) != 3 or not parts[2].isdigit():
                raise CuratedSakhiError(f"{where}: malformed main target {target!r}")
            if int(parts[2]) >= len(record["lines"]):
                raise CuratedSakhiError(f"{where}: main target out of range")
            return
        if len(parts) != 4 or not parts[2].isdigit() or not parts[3].isdigit():
            raise CuratedSakhiError(f"{where}: malformed {kind} target {target!r}")
        index, line_index = int(parts[2]), int(parts[3])
        key = "notes" if kind == "note" else "variants"
        items = record.get(key, [])
        if index >= len(items):
            raise CuratedSakhiError(f"{where}: {kind} index out of range")
        lines = str(items[index].get("text", "")).split("\n")
        if line_index >= len(lines):
            raise CuratedSakhiError(f"{where}: {kind} line out of range")
        return
    if kind == "editorial_frontmatter":
        if len(parts) != 4 or parts[1] != "gv_sakhi":
            raise CuratedSakhiError(
                f"{where}: malformed frontmatter target {target!r}"
            )
        if not parts[2].isdigit() or not parts[3].isdigit():
            raise CuratedSakhiError(
                f"{where}: malformed frontmatter target {target!r}"
            )
        if allowed_ang != "gurudev":
            raise CuratedSakhiError(
                f"{where}: frontmatter target assigned to non-gurudev work"
            )
        fm_index, line_index = int(parts[2]), int(parts[3])
        frontmatter = raw_sakhis.get("frontmatter", [])
        if fm_index >= len(frontmatter):
            raise CuratedSakhiError(f"{where}: frontmatter index out of range")
        lines = str(frontmatter[fm_index].get("text", "")).split("\n")
        if line_index >= len(lines):
            raise CuratedSakhiError(f"{where}: frontmatter line out of range")
        return
    raise CuratedSakhiError(f"{where}: unsupported target kind {kind!r}")


def _allowed_targets_for_ang(
    ang_key: str,
    *,
    records: Sequence[Mapping[str, Any]],
    raw_sakhis: Mapping[str, Any],
) -> set[str]:
    allowed: set[str] = set()
    for record in records:
        cid = record["composition_id"]
        for index in range(len(record["lines"])):
            allowed.add(f"main:{cid}:{index}")
        for note_index, note in enumerate(record.get("notes", [])):
            for line_index in range(len(str(note.get("text", "")).split("\n"))):
                allowed.add(f"note:{cid}:{note_index}:{line_index}")
        for variant_index, variant in enumerate(record.get("variants", [])):
            for line_index in range(
                len(str(variant.get("text", "")).split("\n"))
            ):
                allowed.add(f"variant:{cid}:{variant_index}:{line_index}")
    if ang_key == "gurudev":
        for fm_index, entry in enumerate(raw_sakhis.get("frontmatter", [])):
            if entry.get("ang_key") != ang_key:
                continue
            for line_index in range(len(str(entry.get("text", "")).split("\n"))):
                allowed.add(
                    f"editorial_frontmatter:gv_sakhi:{fm_index}:{line_index}"
                )
    return allowed


def _migration_target_rows(
    migration_work: Mapping[str, Any],
    *,
    uid: str,
    legacy_work: Mapping[str, Any],
    records: Sequence[Mapping[str, Any]],
    raw_sakhis: Mapping[str, Any],
) -> dict[str, Mapping[str, Any]]:
    if not isinstance(migration_work, Mapping):
        raise CuratedSakhiError(f"{uid}: migration work must be an object")
    if migration_work.get("legacy_uid") != uid:
        raise CuratedSakhiError(f"{uid}: migration legacy_uid mismatch")
    if migration_work.get("canonical_work_uid") != uid:
        raise CuratedSakhiError(f"{uid}: migration canonical_work_uid mismatch")
    if migration_work.get("genre") != CURATED_GENRE:
        raise CuratedSakhiError(f"{uid}: migration genre mismatch")
    if migration_work.get("work_mapping_status") != "mapped_retained":
        raise CuratedSakhiError(f"{uid}: migration work status mismatch")
    if migration_work.get("work_metadata_status") != "retained_to_canonical_work":
        raise CuratedSakhiError(f"{uid}: migration metadata status mismatch")
    legacy_lines = legacy_work.get("lines")
    if not isinstance(legacy_lines, list) or not legacy_lines:
        raise CuratedSakhiError(f"{uid}: legacy lines must be a non-empty list")
    migration_lines = migration_work.get("lines")
    if not isinstance(migration_lines, list) or len(migration_lines) != len(
        legacy_lines
    ):
        raise CuratedSakhiError(f"{uid}: migration line count mismatch")
    if migration_work.get("legacy_line_count") != len(legacy_lines):
        raise CuratedSakhiError(f"{uid}: migration legacy_line_count mismatch")
    if migration_work.get("legacy_id") != legacy_work.get("id"):
        raise CuratedSakhiError(f"{uid}: migration legacy_id mismatch")
    records_by_cid = {record["composition_id"]: record for record in records}
    ang_key = next(
        key
        for key, mapped_uid in S.LEGACY_GV_SAKHI_WORK_UIDS.items()
        if mapped_uid == uid
    )
    allowed_targets = _allowed_targets_for_ang(
        ang_key, records=records, raw_sakhis=raw_sakhis
    )
    target_rows: dict[str, Mapping[str, Any]] = {}
    for index, entry in enumerate(migration_lines):
        if not isinstance(entry, Mapping):
            raise CuratedSakhiError(f"{uid}: migration line {index} invalid")
        if entry.get("index") != index:
            raise CuratedSakhiError(f"{uid}: migration line index mismatch")
        content = entry.get("content")
        disposition = entry.get("disposition")
        content_use = entry.get("content_use")
        targets = entry.get("targets")
        kinds = entry.get("target_kinds")
        if not isinstance(targets, list) or not isinstance(kinds, list):
            raise CuratedSakhiError(f"{uid}: migration line targets invalid")
        if len(targets) != len(kinds):
            raise CuratedSakhiError(f"{uid}: migration targets/kinds mismatch")
        if content not in ("present", "blank"):
            raise CuratedSakhiError(f"{uid}: migration line content invalid")
        if disposition == "structural_marker":
            if (
                content != "blank"
                or content_use != "structural_blank"
                or targets
                or kinds
                or entry.get("marker_kind")
                not in ("sakhi_doha_marker", "standalone_tipani_marker")
            ):
                raise CuratedSakhiError(
                    f"{uid}: invalid structural marker at {index}"
                )
            associated = entry.get("associated_target_id")
            if not isinstance(associated, str) or associated not in allowed_targets:
                raise CuratedSakhiError(
                    f"{uid}: invalid structural marker association at {index}"
                )
            continue
        if disposition != "mapped_retained":
            raise CuratedSakhiError(
                f"{uid}: invalid migration disposition {disposition!r}"
            )
        if not targets:
            raise CuratedSakhiError(f"{uid}: mapped line {index} has no targets")
        if content_use not in ("retained_active", "blank_mapped_target"):
            raise CuratedSakhiError(f"{uid}: invalid content_use at {index}")
        if content_use == "retained_active" and content != "present":
            raise CuratedSakhiError(f"{uid}: retained line not present at {index}")
        if content_use == "blank_mapped_target" and content != "blank":
            raise CuratedSakhiError(f"{uid}: blank target not blank at {index}")
        if content_use == "retained_active":
            if not isinstance(legacy_lines[index], str) or not legacy_lines[
                index
            ].strip():
                raise CuratedSakhiError(
                    f"{uid}: retained line has blank legacy text at {index}"
                )
        if content_use == "blank_mapped_target":
            for field in LINE_CONTENT_FIELDS:
                values = legacy_work.get(field)
                if (
                    not isinstance(values, list)
                    or index >= len(values)
                    or not isinstance(values[index], str)
                    or values[index].strip()
                ):
                    raise CuratedSakhiError(
                        f"{uid}: blank mapped target has content at {index}"
                    )
        for target, kind in zip(targets, kinds):
            if target in target_rows:
                raise CuratedSakhiError(f"{uid}: duplicate target {target!r}")
            if target not in allowed_targets:
                raise CuratedSakhiError(
                    f"{uid}: unexpected target {target!r}"
                )
            _validate_sakhi_target(
                target,
                kind,
                records_by_cid=records_by_cid,
                raw_sakhis=raw_sakhis,
                where=uid,
                allowed_ang=ang_key,
            )
            if kind == "main":
                if content != "present" or content_use != "retained_active":
                    raise CuratedSakhiError(
                        f"{uid}: main target must be retained active: {target!r}"
                    )
                if kinds != ["main"]:
                    raise CuratedSakhiError(
                        f"{uid}: main target mixed with other kinds: {index}"
                    )
            target_rows[target] = entry
    return target_rows


def _legacy_line_arrays(
    legacy_work: Mapping[str, Any], *, uid: str
) -> dict[str, list[str]]:
    lines = legacy_work.get("lines")
    if not isinstance(lines, list) or not lines:
        raise CuratedSakhiError(f"{uid}: legacy lines must be a non-empty list")
    arrays: dict[str, list[str]] = {}
    for field in LINE_CONTENT_FIELDS:
        values = legacy_work.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedSakhiError(f"{uid}: invalid legacy {field} length")
        arrays[field] = values
    return arrays


def _line_content(
    legacy_work: Mapping[str, Any],
    target_rows: Mapping[str, Mapping[str, Any]],
    raw_record: Mapping[str, Any],
    *,
    uid: str,
) -> tuple[dict[str, list[str]], int]:
    cid = raw_record["composition_id"]
    legacy_lines = legacy_work.get("lines")
    legacy_arrays = _legacy_line_arrays(legacy_work, uid=uid)
    result: dict[str, list[str]] = {field: [] for field in LINE_CONTENT_FIELDS}
    authored_count = 0
    for line_index, raw_line in enumerate(raw_record["lines"]):
        target = f"main:{cid}:{line_index}"
        authored = AUTHORED_LINE_CONTENT.get(target)
        if authored is not None:
            if authored.get("text") != raw_line:
                raise CuratedSakhiError(
                    f"{cid}: authored text mismatch at line {line_index}"
                )
            authored_keys = {
                "hindi_gloss": "hindi_gloss",
                "english_gloss": "english_gloss",
                "hindi_line_translations": "hindi_line_translation",
                "english_line_translations": "english_line_translation",
            }
            for field in LINE_CONTENT_FIELDS:
                value = authored.get(authored_keys[field])
                _validate_quality_line(
                    where=f"{cid} authored line {line_index}",
                    field=field,
                    text=value,
                    lang="hi" if field.startswith("hindi") else "en",
                )
                result[field].append(value)
            authored_count += 1
            continue
        entry = target_rows.get(target)
        if (
            entry is None
            or entry.get("disposition") != "mapped_retained"
            or entry.get("content") != "present"
            or entry.get("content_use") != "retained_active"
            or entry.get("target_kinds") != ["main"]
        ):
            raise CuratedSakhiError(f"{cid}: invalid main mapping line {line_index}")
        legacy_index = entry.get("index")
        if (
            not isinstance(legacy_index, int)
            or isinstance(legacy_index, bool)
            or not 0 <= legacy_index < len(legacy_lines)
        ):
            raise CuratedSakhiError(f"{cid}: legacy index out of range")
        if not isinstance(legacy_lines[legacy_index], str) or not legacy_lines[
            legacy_index
        ].strip():
            raise CuratedSakhiError(f"{cid}: mapped legacy line is blank")
        for field in LINE_CONTENT_FIELDS:
            value = legacy_arrays[field][legacy_index]
            _validate_quality_line(
                where=f"{cid} line {line_index}",
                field=field,
                text=value,
                lang="hi" if field.startswith("hindi") else "en",
            )
            result[field].append(value)
    return result, authored_count


def _work_metadata(
    legacy_work: Mapping[str, Any], *, uid: str, expected_id: int
) -> dict[str, Any]:
    if legacy_work.get("uid") != uid:
        raise CuratedSakhiError(f"{uid}: legacy uid mismatch")
    if legacy_work.get("genre") != CURATED_GENRE:
        raise CuratedSakhiError(f"{uid}: legacy genre mismatch")
    if legacy_work.get("id") != expected_id:
        raise CuratedSakhiError(f"{uid}: legacy id mismatch")
    for field, mirror in (
        ("hindi_translation", "translation_hindi"),
        ("english_translation", "translation_english"),
    ):
        value = legacy_work.get(field)
        if not isinstance(value, str) or not value.strip():
            raise CuratedSakhiError(f"{uid}: missing legacy {field}")
        if legacy_work.get(mirror) != value:
            raise CuratedSakhiError(f"{uid}: legacy {field} mirror mismatch")
    metadata: dict[str, Any] = {}
    for field in PRESERVED_LEGACY_METADATA_FIELDS:
        value = legacy_work.get(field)
        if field == "tags":
            if (
                not isinstance(value, list)
                or not value
                or any(not isinstance(tag, str) or not tag.strip() for tag in value)
            ):
                raise CuratedSakhiError(f"{uid}: invalid legacy tags")
            metadata[field] = list(value)
        elif not isinstance(value, str) or not value.strip():
            raise CuratedSakhiError(f"{uid}: invalid legacy {field}")
        else:
            metadata[field] = value
    return metadata


def _frontmatter_entries(
    raw_sakhis: Mapping[str, Any], *, ang_key: str
) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for fm_index, raw_entry in enumerate(raw_sakhis.get("frontmatter", [])):
        if raw_entry.get("ang_key") != ang_key:
            continue
        entries.append(
            {
                "frontmatter_index": fm_index,
                "ang_key": raw_entry["ang_key"],
                "ang_index": raw_entry["ang_index"],
                "kind": raw_entry["kind"],
                "text": raw_entry["text"],
                "source_ref": raw_entry["source_ref"],
            }
        )
    return entries


def _build_composition(
    raw_record: Mapping[str, Any],
    line_content: Mapping[str, Sequence[str]],
) -> dict[str, Any]:
    composition: dict[str, Any] = {
        "composition_id": raw_record["composition_id"],
        "order": raw_record["order"],
        "title": raw_record["title"],
        "ang_key": raw_record["ang_key"],
        "ang_index": raw_record["ang_index"],
        "ang_title": raw_record["ang_title"],
        "sakhi_number": raw_record["sakhi_number"],
        "source_ref": raw_record["source_ref"],
        "sources": copy.deepcopy(raw_record["sources"]),
        "lines": list(raw_record["lines"]),
    }
    for field in LINE_CONTENT_FIELDS:
        composition[field] = list(line_content[field])
    if raw_record.get("notes"):
        composition["notes"] = copy.deepcopy(raw_record["notes"])
    if raw_record.get("variants"):
        composition["variants"] = copy.deepcopy(raw_record["variants"])
    return composition


def _build_work(
    ang_target: Mapping[str, Any],
    *,
    group: Sequence[Mapping[str, Any]],
    legacy_work: Mapping[str, Any],
    migration_work: Mapping[str, Any],
    raw_sakhis: Mapping[str, Any],
    expected_uid: str,
) -> tuple[dict[str, Any], int]:
    ang_key = ang_target["key"]
    uid = expected_uid
    if len(group) != ang_target["main_count"]:
        raise CuratedSakhiError(f"{uid}: ang {ang_key} composition count mismatch")
    if list(group) != sorted(group, key=lambda item: item["order"]):
        raise CuratedSakhiError(f"{uid}: raw group is not in source order")
    if [record["sakhi_number"] for record in group] != list(
        range(1, ang_target["main_count"] + 1)
    ):
        raise CuratedSakhiError(f"{uid}: raw group sakhi numbering mismatch")
    if any(record["ang_key"] != ang_key for record in group):
        raise CuratedSakhiError(f"{uid}: raw group ang_key mismatch")
    expected_id = int(uid.rsplit("_", 1)[1])
    metadata = _work_metadata(legacy_work, uid=uid, expected_id=expected_id)
    target_rows = _migration_target_rows(
        migration_work,
        uid=uid,
        legacy_work=legacy_work,
        records=group,
        raw_sakhis=raw_sakhis,
    )
    expected_main_targets = {
        f"main:{record['composition_id']}:{line_index}"
        for record in group
        for line_index in range(len(record["lines"]))
    }
    authored_targets = {
        target
        for target in expected_main_targets
        if target in AUTHORED_LINE_CONTENT
    }
    mapped_main_targets = {
        target
        for target, entry in target_rows.items()
        if entry.get("target_kinds") == ["main"]
    }
    if mapped_main_targets != expected_main_targets - authored_targets:
        raise CuratedSakhiError(
            f"{uid}: migration main-target coverage mismatch"
        )
    if authored_targets & mapped_main_targets:
        raise CuratedSakhiError(
            f"{uid}: authored target also present in migration map"
        )
    compositions: list[dict[str, Any]] = []
    authored_count = 0
    for raw_record in group:
        line_content, authored = _line_content(
            legacy_work, target_rows, raw_record, uid=uid
        )
        authored_count += authored
        compositions.append(_build_composition(raw_record, line_content))
    work: dict[str, Any] = {
        "uid": uid,
        "genre": CURATED_GENRE,
        "scope": "canonical_core",
        "canonical_order": ang_target["order"],
    }
    work.update(metadata)
    work["content_origin"] = "legacy_migrated"
    work["sources"] = _aggregate_sources(compositions)
    work["lines"] = [line for comp in compositions for line in comp["lines"]]
    work["compositions"] = compositions
    frontmatter = _frontmatter_entries(raw_sakhis, ang_key=ang_key)
    if frontmatter:
        work["editorial_frontmatter"] = frontmatter
    return work, authored_count


def _build_works(
    legacy: Mapping[str, Any],
    migration_map: Mapping[str, Any],
    raw_sakhis: Mapping[str, Any],
) -> tuple[list[dict[str, Any]], int]:
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if isinstance(record, Mapping)
        and record.get("genre") == CURATED_GENRE
    }
    expected_uids = set(S.LEGACY_GV_SAKHI_WORK_UIDS.values())
    if set(migration_works) != expected_uids:
        raise CuratedSakhiError("Migration map must contain exactly 59 sakhi works")
    raw_records = _raw_sakhi_records(raw_sakhis)
    records_by_ang: dict[str, list[Mapping[str, Any]]] = {}
    for record in raw_records:
        records_by_ang.setdefault(record["ang_key"], []).append(record)
    works: list[dict[str, Any]] = []
    authored_total = 0
    for ang_target in _ordered_ang_targets():
        key = ang_target["key"]
        uid = S.LEGACY_GV_SAKHI_WORK_UIDS[key]
        group = records_by_ang.get(key, [])
        legacy_work = legacy.get(uid)
        if not isinstance(legacy_work, Mapping):
            raise CuratedSakhiError(f"Missing legacy sakhi work {uid}")
        migration_work = migration_works.get(uid)
        if not isinstance(migration_work, Mapping):
            raise CuratedSakhiError(f"Missing migration sakhi work {uid}")
        work, authored = _build_work(
            ang_target,
            group=group,
            legacy_work=legacy_work,
            migration_work=migration_work,
            raw_sakhis=raw_sakhis,
            expected_uid=uid,
        )
        authored_total += authored
        works.append(work)
    works.sort(key=lambda item: item["canonical_order"])
    if authored_total != EXPECTED_AUTHORED_GAP_LINES:
        raise CuratedSakhiError(
            f"Authored gap lines {authored_total} != {EXPECTED_AUTHORED_GAP_LINES}"
        )
    return works, authored_total


def _build_summary(works: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    compositions = [
        composition
        for work in works
        for composition in work.get("compositions", [])
    ]
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": sum(len(work["lines"]) for work in works),
        "migrated_legacy_works": sum(
            1 for work in works if work.get("content_origin") == "legacy_migrated"
        ),
        "legacy_mapped_main_lines": sum(
            len(work["lines"]) for work in works
        )
        - sum(
            1
            for composition in compositions
            for index in range(len(composition["lines"]))
            if f"main:{composition['composition_id']}:{index}"
            in AUTHORED_LINE_CONTENT
        ),
        "authored_gap_lines": sum(
            1
            for composition in compositions
            for index in range(len(composition["lines"]))
            if f"main:{composition['composition_id']}:{index}"
            in AUTHORED_LINE_CONTENT
        ),
        "notes": sum(
            len(composition.get("notes", [])) for composition in compositions
        )
        + sum(len(work.get("notes", [])) for work in works),
        "variants": sum(
            len(composition.get("variants", [])) for composition in compositions
        )
        + sum(len(work.get("variants", [])) for work in works),
        "editorial_frontmatter_entries": sum(
            len(work.get("editorial_frontmatter", [])) for work in works
        ),
        "hindi_gloss_lines": sum(
            len(composition.get("hindi_gloss", [])) for composition in compositions
        ),
        "english_gloss_lines": sum(
            len(composition.get("english_gloss", [])) for composition in compositions
        ),
        "hindi_line_translation_lines": sum(
            len(composition.get("hindi_line_translations", []))
            for composition in compositions
        ),
        "english_line_translation_lines": sum(
            len(composition.get("english_line_translations", []))
            for composition in compositions
        ),
    }


def _validate_frontmatter_entry(entry: Any, *, uid: str) -> None:
    entry = _mapping(entry, where=f"{uid} frontmatter")
    if set(entry) != FRONTMATTER_ENTRY_KEYS:
        raise CuratedSakhiError(f"{uid}: frontmatter keys mismatch")
    _nonnegative_int(entry.get("frontmatter_index"), where=f"{uid} frontmatter_index")
    _string(entry.get("ang_key"), where=f"{uid} frontmatter ang_key")
    _positive_int(entry.get("ang_index"), where=f"{uid} frontmatter ang_index")
    _string(entry.get("kind"), where=f"{uid} frontmatter kind")
    _string(entry.get("text"), where=f"{uid} frontmatter text")
    _string(entry.get("source_ref"), where=f"{uid} frontmatter source_ref")


def _validate_work_content(work: Mapping[str, Any]) -> None:
    uid = work["uid"]
    work_keys = set(work)
    missing_work_keys = WORK_REQUIRED_KEYS - work_keys
    unknown_work_keys = work_keys - (WORK_REQUIRED_KEYS | WORK_OPTIONAL_KEYS)
    if missing_work_keys:
        raise CuratedSakhiError(f"{uid}: missing work keys {sorted(missing_work_keys)}")
    if unknown_work_keys:
        raise CuratedSakhiError(
            f"{uid}: unexpected work keys {sorted(unknown_work_keys)}"
        )
    if work.get("genre") != CURATED_GENRE:
        raise CuratedSakhiError(f"{uid}: genre must be sakhi")
    if work.get("scope") != "canonical_core":
        raise CuratedSakhiError(f"{uid}: scope must be canonical_core")
    if work.get("content_origin") != "legacy_migrated":
        raise CuratedSakhiError(f"{uid}: content_origin must be legacy_migrated")
    for field in (
        "title",
        "theme",
        "theme_en",
        "first_line",
        "hindi_translation",
        "english_translation",
        "commentary",
    ):
        _string(work.get(field), where=f"{uid} {field}")
    tags = work.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedSakhiError(f"{uid}: invalid tags")
    compositions = work.get("compositions")
    if not isinstance(compositions, list) or not compositions:
        raise CuratedSakhiError(f"{uid}: compositions must be a non-empty list")
    flattened: list[str] = []
    for index, composition in enumerate(compositions):
        if not isinstance(composition, Mapping):
            raise CuratedSakhiError(f"{uid}: composition {index} must be an object")
        comp_keys = set(composition)
        missing_comp = COMPOSITION_REQUIRED_KEYS - comp_keys
        unknown_comp = comp_keys - (
            COMPOSITION_REQUIRED_KEYS | COMPOSITION_OPTIONAL_KEYS
        )
        if missing_comp:
            raise CuratedSakhiError(
                f"{uid}: composition {index} missing keys {sorted(missing_comp)}"
            )
        if unknown_comp:
            raise CuratedSakhiError(
                f"{uid}: composition {index} unexpected keys {sorted(unknown_comp)}"
            )
        lines = composition.get("lines")
        if (
            not isinstance(lines, list)
            or not lines
            or any(not isinstance(line, str) or not line.strip() for line in lines)
        ):
            raise CuratedSakhiError(f"{uid}: composition {index} invalid lines")
        cid = _string(
            composition.get("composition_id"),
            where=f"{uid} composition {index} id",
        )
        _positive_int(composition.get("order"), where=f"{uid}/{cid} order")
        _positive_int(composition.get("ang_index"), where=f"{uid}/{cid} ang_index")
        _positive_int(
            composition.get("sakhi_number"), where=f"{uid}/{cid} sakhi_number"
        )
        for field in ("title", "ang_key", "ang_title", "source_ref"):
            _string(composition.get(field), where=f"{uid}/{cid} {field}")
        if not isinstance(composition.get("sources"), list) or not composition["sources"]:
            raise CuratedSakhiError(f"{uid}/{cid}: sources must be non-empty")
        for field in LINE_CONTENT_FIELDS:
            values = composition.get(field)
            if not isinstance(values, list) or len(values) != len(lines):
                raise CuratedSakhiError(
                    f"{uid}/{cid}: {field} length must equal line count"
                )
            for line_index, value in enumerate(values):
                _validate_quality_line(
                    where=f"{uid}/{cid} line {line_index}",
                    field=field,
                    text=value,
                    lang="hi" if field.startswith("hindi") else "en",
                )
        for optional in ("notes", "variants"):
            if optional not in composition:
                continue
            items = composition[optional]
            if not isinstance(items, list) or not items:
                raise CuratedSakhiError(
                    f"{uid}/{cid}: {optional} must be a non-empty list when present"
                )
            try:
                if optional == "notes":
                    S.validate_notes(items, where=f"{uid}/{cid}")
                else:
                    S.validate_variants(items, where=f"{uid}/{cid}")
            except S.SchemaError as exc:
                raise CuratedSakhiError(str(exc)) from exc
        flattened.extend(lines)
    if work.get("lines") != flattened:
        raise CuratedSakhiError(f"{uid}: work lines differ from composition lines")
    frontmatter = work.get("editorial_frontmatter")
    if frontmatter is not None:
        if not isinstance(frontmatter, list) or not frontmatter:
            raise CuratedSakhiError(f"{uid}: editorial_frontmatter must be a list")
        for entry in frontmatter:
            _validate_frontmatter_entry(entry, uid=uid)


def _load_validation_inputs(
    *,
    raw_sakhis: Mapping[str, Any] | None,
    legacy: Mapping[str, Any] | None,
    migration_map: Mapping[str, Any] | None,
) -> tuple[Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]]:
    if raw_sakhis is None:
        _require(
            _sha256_file(RAW_SAKHIS_PATH) == RAW_SAKHIS_SHA256,
            "Raw sakhis artifact hash mismatch",
        )
        raw_sakhis = _load_json(RAW_SAKHIS_PATH)
    if legacy is None:
        _require(
            _sha256_file(LEGACY_PATH) == LEGACY_BASELINE_SHA256,
            "Legacy baseline hash mismatch",
        )
        legacy = _load_json(LEGACY_PATH)
    if migration_map is None:
        _require(
            _sha256_file(MIGRATION_MAP_PATH) == MIGRATION_MAP_SHA256,
            "Migration map hash mismatch",
        )
        migration_map = _load_json(MIGRATION_MAP_PATH)
    for label, value in (
        ("raw sakhis", raw_sakhis),
        ("legacy baseline", legacy),
        ("migration map", migration_map),
    ):
        if not isinstance(value, Mapping):
            raise CuratedSakhiError(f"{label} must be a JSON object")
    return raw_sakhis, legacy, migration_map


def validate_curated_sakhis(
    document: Any,
    *,
    raw_sakhis: Mapping[str, Any] | None = None,
    legacy: Mapping[str, Any] | None = None,
    migration_map: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedSakhiError("Curated sakhis document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "Curated sakhis top-level keys mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "Unexpected curated sakhis schema_version",
    )
    _require(
        document.get("generator") == GENERATOR,
        "Unexpected curated sakhis generator",
    )
    _require(
        document.get("genre") == CURATED_GENRE,
        "Unexpected curated sakhis genre",
    )
    expected_snapshot = {
        "legacy": {
            "path": "data/kabir/kabir_data.json",
            "sha256": LEGACY_BASELINE_SHA256,
            "works": EXPECTED_MIGRATED_WORK_COUNT,
            "lines": EXPECTED_MIGRATED_LEGACY_LINE_COUNT,
        },
        "migration_map": {
            "path": "data/kabir/canonical/migration_map.json",
            "sha256": MIGRATION_MAP_SHA256,
        },
        "raw": [
            {
                "collection": "gv_sakhi",
                "path": "data/kabir/canonical/raw/granthavali_sakhis.json",
                "sha256": RAW_SAKHIS_SHA256,
            },
        ],
    }
    _require(
        document.get("source_snapshot") == expected_snapshot,
        "source_snapshot mismatch",
    )
    raw_sakhis, legacy, migration_map = _load_validation_inputs(
        raw_sakhis=raw_sakhis,
        legacy=legacy,
        migration_map=migration_map,
    )
    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedSakhiError(str(exc)) from exc
    _require(
        len(works) == EXPECTED_WORK_COUNT,
        f"Curated sakhis works count {len(works)} != {EXPECTED_WORK_COUNT}",
    )
    _require(
        [work.get("canonical_order") for work in works]
        == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "Curated sakhi canonical_order sequence mismatch",
    )
    for work in works:
        _validate_work_content(work)
    expected_works, authored_total = _build_works(
        legacy, migration_map, raw_sakhis
    )
    _require(authored_total == EXPECTED_AUTHORED_GAP_LINES, "authored line count mismatch")
    _require(
        works == expected_works,
        "Curated sakhi works differ from deterministic source-derived build",
    )
    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedSakhiError("summary must be an object")
    _require(tuple(summary.keys()) == SUMMARY_KEYS, "summary keys mismatch")
    expected_summary = _build_summary(expected_works)
    _require(summary == expected_summary, "summary counts mismatch")
    _require(summary == EXPECTED_SUMMARY, "summary differs from step expectation")
    return document


def build_curated_sakhis() -> dict[str, Any]:
    legacy, migration_map, raw_sakhis, snapshot = _load_and_verify_sources()
    works, _authored_total = _build_works(legacy, migration_map, raw_sakhis)
    document = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_sakhis(
        document,
        raw_sakhis=raw_sakhis,
        legacy=legacy,
        migration_map=migration_map,
    )
    return document


def serialize_curated_sakhis(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_sakhis(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_sakhis()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_sakhis(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_sakhis(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_sakhis [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_sakhis()
    serialized = serialize_curated_sakhis(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated sakhis: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated sakhis: FAIL (committed sakhis.json is stale or "
                "differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated sakhis: PASS --check "
            f"({summary['works']} works; {summary['compositions']} compositions; "
            f"{summary['main_lines']} lines; {summary['notes']} notes; "
            f"{summary['variants']} variants; "
            f"{summary['authored_gap_lines']} authored gap lines) -> {OUTPUT_PATH}"
        )
        return 0
    write_curated_sakhis(document)
    summary = document["summary"]
    print(
        "Curated sakhis: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; {summary['notes']} notes; "
        f"{summary['variants']} variants; "
        f"{summary['authored_gap_lines']} authored gap lines) -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
