# -*- coding: utf-8 -*-
"""Deterministic curated Shabad content builder for the Kabir canonical core.

Phase 3.2 produces ``data/kabir/canonical/curated/shabads.json`` from three
pinned inputs:

* the frozen legacy baseline snapshot
  ``data/kabir/canonical/legacy_baseline.json`` (byte-identical to the
  original ``data/kabir/kabir_data.json`` preserved before Phase 5) (149 shabads);
* the deterministic ``data/kabir/canonical/migration_map.json`` from Step 3.1;
* the immutable raw ``data/kabir/canonical/raw/sggs_shabads.json`` (150
  shabads including the unnumbered source entry at position 26).

The 149 existing shabads keep their legacy glosses, line-aligned translations
(derived from the whole-work newline translations), commentary, and metadata.
The missing unnumbered shabad #26 receives fresh line-aligned Hindi and English
glosses, translations, and commentary authored below. Verse lines always come
verbatim from the canonical raw extraction; notes remain structured metadata.

No published data or Markdown content is modified. Re-running the module must
produce byte-identical JSON.

Usage:
    python3 -m scripts.kabir.canonical.curate_shabads
    python3 -m scripts.kabir.canonical.curate_shabads --check
    python3 scripts/kabir/canonical/curate_shabads.py --check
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
RAW_SHABADS_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "raw" / "sggs_shabads.json"
)
OUTPUT_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "curated" / "shabads.json"
)

SCHEMA_VERSION = "1.0"
GENERATOR = "scripts.kabir.canonical.curate_shabads"
CURATED_GENRE = "shabad"

LEGACY_BASELINE_SHA256 = M.LEGACY_BASELINE_SHA256
MIGRATION_MAP_SHA256 = (
    "d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0"
)
RAW_SHABADS_SHA256 = (
    "3465eab877b23388b0ebccd842328b64604f8781e00b7ac3e4bf61b8b22dfd4b"
)

EXPECTED_WORK_COUNT = S.TARGET_SGGS_SHABAD_COUNT  # 150
EXPECTED_COMPOSITION_COUNT = 150
EXPECTED_MAIN_LINE_COUNT = S.TARGET_SGGS_SHABAD_LINE_COUNT  # 1689
EXPECTED_NOTE_COUNT = S.TARGET_SGGS_SHABAD_NOTE_COUNT  # 1
EXPECTED_VARIANT_COUNT = 0
EXPECTED_MIGRATED_WORK_COUNT = 149
EXPECTED_MIGRATED_LEGACY_LINE_COUNT = 1678
EXPECTED_AUTHORED_WORK_COUNT = 1
EXPECTED_AUTHORED_SHABAD_NUMBER = 26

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
    "authored_new_works",
    "notes",
    "variants",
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
    "commentary",
    "tags",
)


# ---------------------------------------------------------------------------
# Fresh authored content for unnumbered shabad #26 (source position 26)
# ---------------------------------------------------------------------------

AUTHORED_SHABAD_26: Mapping[str, Any] = {
    "theme": "पाखंडी संतों का खंडन और सच्चे सतगुरु की पहचान",
    "theme_en": (
        "Exposing Hypocritical Saints and Recognizing the True Guru"
    ),
    "tags": [
        "Sant Kabir",
        "Nirguna Bhakti",
        "Shabad",
        "Sri Guru Granth Sahib",
        "Raga",
    ],
    "commentary": (
        "### शब्द 26: गज साढे तै तै धोतीआ तिहरे पाइनि तग — दार्शनिक मीमांसा\n\n"
        "यह शब्द स्रोत में बिना संख्या के मिलता है और स्रोत-क्रम की दृष्टि से "
        "शब्द 26 के स्थान पर सुरक्षित है। कबीर यहाँ काशी के उन दिखावटी साधु-बाबाओं "
        "पर तीखा व्यंग्य करते हैं जो बाहरी वेश, जपमाली, लोटे और शुद्धता के नियमों से "
        "श्रेष्ठता का दावा करते हैं, किंतु व्यवहार में लोगों का शोषण करते हैं।\n\n"
        "**पाठ-क्रम और भाव:** शब्द में कुल 11 पंक्तियाँ हैं। पहली तीन पंक्तियों में "
        "ऐसे संतों का चित्र खींचा गया है—साढ़े तीन गज़ कपड़े की तीन कोनों वाली धोती, गले में "
        "जपमाली, हाथ में लोटा और मुँह पर ‘अपरस’ होने का दावा; फिर भी कबीर उन्हें "
        "‘बनारस के ठग’ कहते हैं। रहाउ में वे स्पष्ट करते हैं कि ऐसे संत उन्हें नहीं "
        "भाते, क्योंकि वे डाल सहित पेड़ निगलते हैं—अर्थात् समाज को पूरा निगल जाते हैं। "
        "बर्तन माँजने, ईंधन धोने और धरती खोदकर दो चूल्हे बनाने का वर्णन बाह्य शुद्धि के "
        "अहंकार पर व्यंग्य है, जिसकी कीमत सामान्य गृहस्थ चुकाते हैं।\n\n"
        "**दार्शनिक निष्कर्ष:** कबीर के अनुसार स्वयं को ‘अपरस’ कहने वाला पाखंडी "
        "अभिमानी होता है और अपने कुटुम्ब तक को डुबो देता है। व्यक्ति जिस भाव और कर्म में "
        "लगा है, वह उसी के अनुसार फल पाता है। कर्मकांड और वेश-भूषा से मुक्ति नहीं मिलती; "
        "जिसे सच्चा सतगुरु मिल जाए, उसका पुनर्जन्म समाप्त हो जाता है। यह शब्द सच्ची "
        "आध्यात्मिकता और दिखावटी धार्मिकता के भेद को स्पष्ट करता है।"
    ),
    "hindi_gloss": [
        (
            "गज (गज़/लंबाई की माप) साढे (साढ़े तीन के अर्थ में) "
            "तै तै (काट-छाँट कर) धोतीआ (धोती) तिहरे (तीन कोनों वाली) "
            "पाइनि (पहनते हैं) तग (वस्त्र) ॥"
        ),
        (
            "गली (गले में) जिन्हा (जिनके) जपमालीआ (जपमालियाँ) "
            "लोटे (कटोरे/कमंडलु) हथि (हाथ में) निबग (निर्लिप्तता का दिखावा "
            "करने वाले) ॥"
        ),
        (
            "ओइ (वे) हरि (भगवान) के (संबंधसूचक) संत (महात्मा) न (नहीं) "
            "आखीअहि (कहे जाते हैं) बानारसि (काशी/बनारस) के (संबंधसूचक) "
            "ठग (ठग/धोखेबाज़) ॥१॥"
        ),
        (
            "ऐसे (इस प्रकार के) संत (महात्मा) न (नहीं) मो (मुझे) कउ (को) "
            "भावहि (भाते हैं) ॥"
        ),
        (
            "डाला (डाल/शाखा) सिउ (सहित) पेडा (पेड़) गटकावहि (निगल जाते हैं) "
            "॥१॥ रहाउ (विराम/मुख्य भाव) ॥"
        ),
        (
            "बासन (बर्तन) मांजि (माँजकर) चरावहि (चढ़ाते हैं) ऊपरि (ऊपर) "
            "काठी (ईंधन/लकड़ी) धोइ (धोकर) जलावहि (जलाते हैं) ॥"
        ),
        (
            "बसुधा (धरती) खोदि (खोदकर) करहि (बनाते हैं) दुइ (दो) "
            "चूल्हे (भट्ठियाँ) सारे (सभी) माणस (मनुष्यों को) खावहि (खा जाते हैं) ॥२॥"
        ),
        (
            "ओइ (वे) पापी (दोषी) सदा (निरंतर) फिरहि (घूमते हैं) "
            "अपराधी (दोषी) मुखहु (मुँह से) अपरस (स्पर्श-रहित/निर्लेप) "
            "कहावहि (कहलाते हैं) ॥"
        ),
        (
            "सदा (सर्वदा) सदा (निरंतर) फिरहि (भटकते हैं) अभिमानी (घमंडी) "
            "सगल (समस्त) कुट्मब (कुटुम्ब) डुबावहि (डुबो देते हैं) ॥३॥"
        ),
        (
            "जितु (जिसमें) को (किसी को) लाइआ (लगाया गया) तित (उसी में) "
            "ही (केवल) लागा (लगा रहता है) तैसे (तदनुसार) करम (कर्म) "
            "कमावै (कमाता है) ॥"
        ),
        (
            "कहु (कहता है) कबीर (संत कबीर) जिसु (जिसे) सतिगुरु (सच्चा सद्गुरु) "
            "भेटै (मिलता है) पुनरपि (फिर से) जनमि (जन्म में) न (नहीं) "
            "आवै (आता है) ॥४॥२॥४७६॥"
        ),
    ],
    "english_gloss": [
        (
            "gaj (yard measure) saadhe (with a half, i.e. three and a half) "
            "tai tai (cut and measured) dhoteeaa (dhotis) tihare "
            "(three-cornered) paini (they wear) tag (cloth) ."
        ),
        (
            "gali (around the neck) jinha (whose) japmaleeaa (prayer beads) "
            "lote (water pots) hath (in hand) nibag (posing as detached and "
            "pure) ."
        ),
        (
            "oi (they) hari (the Lord) ke (of) sant (saints) na (not) "
            "aakheeahi (are called) banarasi (of Banaras) ke (of) thag "
            "(thugs, deceivers) . ||1||"
        ),
        "aise (such) sant (saints) na (not) mo (to me) kau (to) bhaavahi (are pleasing) .",
        (
            "daalaa (branch) siu (along with) pedaa (tree) gatkaavahi "
            "(they swallow) . ||1|| rahaau (pause) ."
        ),
        (
            "baasan (cooking vessels) maanji (scrubbing clean) chiraavahi "
            "(they place on the fire) oopari (upon) kaathee (firewood) dhoi "
            "(washing) jalaavahi (they burn) ."
        ),
        (
            "basudhaa (the earth) khodi (digging) karahi (they make) dui "
            "(two) choolhe (hearths) saare (all) maanas (people) khaavahi "
            "(they devour) . ||2||"
        ),
        (
            "oi (they) paapee (sinners) sadaa (always) phirahi (wander about) "
            "apaaraadhee (guilty offenders) mukhahu (with their mouths) aparas "
            "(untouched, passionless) kahaavahi (call themselves) ."
        ),
        (
            "sadaa (forever) sadaa (always) phirahi (they wander) abhimaanee "
            "(prideful) sagal (entire) kutmab (family) dubaavahi (they drown) "
            ". ||3||"
        ),
        (
            "jitu (in whatever) ko (one) laaiaa (has been placed) tit (to "
            "that very) hee (indeed) laagaa (remains attached) taise "
            "(accordingly) karam (deeds) kamaavai (performs) ."
        ),
        (
            "kahu (says) Kabeer (Sant Kabir) jisu (whoever) satiguru (True "
            "Guru) bhetai (meets) punarapi (again) janami (into birth) na "
            "(not) aavai (comes) . ||4||2||476||"
        ),
    ],
    "hindi_line_translations": [
        "वे साढ़े तीन गज़ कपड़े की तीन कोनों वाली धोती काट-छाँटकर पहनते हैं।",
        "जिनके गले में जपमालियाँ और हाथ में लोटे हैं, वे निर्मलता का दिखावा करते हैं।",
        "वे भगवान के संत नहीं कहे जाते; वे तो बनारस के ठग हैं॥१॥",
        "ऐसे संत मुझे नहीं भाते।",
        "वे डाल-पत्तों सहित पेड़ को निगल जाते हैं॥१॥ रहाउ॥",
        "वे बर्तन माँजकर उन्हें आग पर चढ़ाते हैं और ईंधन धोकर जलाते हैं।",
        "वे धरती खोदकर दो चूल्हे बनाते हैं और सारे मनुष्यों को खा जाते हैं॥२॥",
        "वे पापी और दोषी सदा घूमते फिरते हैं; मुँह से स्वयं को अपरस कहलाते हैं।",
        "वे सर्वदा अभिमानी बने भटकते हैं और अपने पूरे कुटुम्ब को डुबो देते हैं॥३॥",
        "जिसे जिस कर्म में लगाया गया है, वह उसी में लगा रहता है और तदनुसार कर्म करता है।",
        "कबीर कहते हैं: जिसे सच्चा सतगुरु मिल जाए, वह फिर जन्म में नहीं आता॥४॥२॥४७६॥",
    ],
    "english_line_translations": [
        "They cut three and a half yards of cloth into a three-cornered loincloth and wear it.",
        "They wear rosaries around their necks and carry water pots in their hands, posing as detached and pure.",
        "They are not called saints of the Lord; they are the thugs of Banaras. ||1||",
        "Such saints do not please me.",
        "They swallow the tree along with its branches. ||1||Pause||",
        "They scrub their cooking vessels and set them on the fire; they wash the firewood and burn it.",
        "They dig up the earth and make two hearths, and devour all the people. ||2||",
        "These sinners and offenders always wander about; with their mouths they call themselves untouched and passionless.",
        "They always wander about full of pride and drown their entire family. ||3||",
        "Each one remains attached to whatever he has been attached to, and acts accordingly.",
        "Says Kabir, whoever meets the True Guru does not enter birth again. ||4||2||476||",
    ],
}


class CuratedShabadError(RuntimeError):
    """Raised when curated shabad inputs or artifacts violate the contract."""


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
        raise CuratedShabadError(f"Unable to read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CuratedShabadError(f"Invalid JSON in {path}: {exc}") from exc


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratedShabadError(message)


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
        raise CuratedShabadError("Migration map must be a JSON object")
    actual_migration_sha = _sha256_file(MIGRATION_MAP_PATH)
    if actual_migration_sha != MIGRATION_MAP_SHA256:
        raise CuratedShabadError(
            "Migration map hash mismatch: "
            f"expected {MIGRATION_MAP_SHA256}, got {actual_migration_sha}"
        )
    raw_shabads = raws["sggs_shabad"]
    raw_sha = _sha256_file(RAW_SHABADS_PATH)
    if raw_sha != RAW_SHABADS_SHA256:
        raise CuratedShabadError(
            "Raw shabads hash mismatch: "
            f"expected {RAW_SHABADS_SHA256}, got {raw_sha}"
        )
    if len(raw_shabads.get("records", [])) != EXPECTED_WORK_COUNT:
        raise CuratedShabadError("Raw shabads record count mismatch")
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
                "collection": "sggs_shabad",
                "path": "data/kabir/canonical/raw/sggs_shabads.json",
                "sha256": raw_sha,
            }
        ],
    }
    return legacy, migration_map, raw_shabads, snapshot


def _legacy_line_arrays(
    legacy_work: Mapping[str, Any], raw_record: Mapping[str, Any]
) -> dict[str, list[str]]:
    lines = raw_record["lines"]
    line_count = len(lines)
    if len(legacy_work["lines"]) != line_count:
        raise CuratedShabadError(
            f"{legacy_work['uid']}: legacy/raw line count mismatch"
        )
    for field in ("hindi_gloss", "english_gloss"):
        value = legacy_work.get(field)
        if (
            not isinstance(value, list)
            or len(value) != line_count
            or any(not str(item).strip() for item in value)
        ):
            raise CuratedShabadError(
                f"{legacy_work['uid']}: invalid line-aligned {field}"
            )
    translations: dict[str, list[str]] = {}
    for field, target in (
        ("hindi_translation", "hindi_line_translations"),
        ("english_translation", "english_line_translations"),
    ):
        whole = legacy_work.get(field)
        if not isinstance(whole, str):
            raise CuratedShabadError(
                f"{legacy_work['uid']}: missing legacy {field}"
            )
        rows = whole.split("\n")
        if len(rows) != line_count or any(not row.strip() for row in rows):
            raise CuratedShabadError(
                f"{legacy_work['uid']}: {field} is not line-aligned to "
                f"{line_count} lines"
            )
        if "\n".join(rows) != whole:
            raise CuratedShabadError(
                f"{legacy_work['uid']}: {field} split is not reversible"
            )
        translations[target] = rows
    return {
        "hindi_gloss": list(legacy_work["hindi_gloss"]),
        "english_gloss": list(legacy_work["english_gloss"]),
        "hindi_line_translations": translations["hindi_line_translations"],
        "english_line_translations": translations["english_line_translations"],
    }


def _authored_line_arrays(
    raw_record: Mapping[str, Any],
) -> dict[str, list[str]]:
    line_count = len(raw_record["lines"])
    arrays: dict[str, list[str]] = {}
    for field in LINE_CONTENT_FIELDS:
        value = AUTHORED_SHABAD_26.get(field)
        if (
            not isinstance(value, list)
            or len(value) != line_count
            or any(not isinstance(item, str) or not item.strip() for item in value)
        ):
            raise CuratedShabadError(
                f"AUTHORED_SHABAD_26.{field} must contain {line_count} "
                "non-empty strings"
            )
        arrays[field] = list(value)
    return arrays


def _validate_migration_entry(
    migration_work: Mapping[str, Any], *,
    uid: str,
    raw_record: Mapping[str, Any],
) -> None:
    if migration_work.get("legacy_uid") != uid:
        raise CuratedShabadError(f"{uid}: migration map legacy uid mismatch")
    if migration_work.get("canonical_work_uid") != uid:
        raise CuratedShabadError(f"{uid}: migration map canonical uid mismatch")
    if migration_work.get("work_mapping_status") != "mapped_retained":
        raise CuratedShabadError(f"{uid}: migration work is not mapped_retained")
    if migration_work.get("work_metadata_status") != "retained_to_canonical_work":
        raise CuratedShabadError(f"{uid}: migration metadata is not retained")
    mapped_lines = migration_work.get("lines")
    raw_lines = raw_record["lines"]
    if not isinstance(mapped_lines, list) or len(mapped_lines) != len(raw_lines):
        raise CuratedShabadError(f"{uid}: migration line count mismatch")
    for index, line in enumerate(mapped_lines):
        expected_target = f"main:{raw_record['composition_id']}:{index}"
        if line.get("index") != index:
            raise CuratedShabadError(f"{uid}: migration line index mismatch")
        if line.get("disposition") != "mapped_retained":
            raise CuratedShabadError(
                f"{uid} line {index}: migration disposition is not mapped_retained"
            )
        if line.get("targets") != [expected_target]:
            raise CuratedShabadError(
                f"{uid} line {index}: unexpected migration target "
                f"{line.get('targets')!r}"
            )


def _composition(
    raw_record: Mapping[str, Any],
    line_arrays: Mapping[str, Sequence[str]],
) -> dict[str, Any]:
    composition: dict[str, Any] = {
        "composition_id": raw_record["composition_id"],
        "order": raw_record["order"],
        "title": raw_record["title"],
        "source_ref": raw_record["source_ref"],
        "sources": copy.deepcopy(raw_record["sources"]),
        "lines": list(raw_record["lines"]),
        "hindi_gloss": list(line_arrays["hindi_gloss"]),
        "english_gloss": list(line_arrays["english_gloss"]),
        "hindi_line_translations": list(
            line_arrays["hindi_line_translations"]
        ),
        "english_line_translations": list(
            line_arrays["english_line_translations"]
        ),
    }
    notes = raw_record.get("notes", [])
    if notes:
        composition["notes"] = copy.deepcopy(notes)
    return composition


def build_curated_shabads() -> dict[str, Any]:
    legacy, migration_map, raw_shabads, snapshot = _load_and_verify_sources()
    migration_works = {
        record["legacy_uid"]: record
        for record in migration_map.get("works", [])
        if record.get("genre") == "shabad"
    }
    _require(
        len(migration_works) == EXPECTED_MIGRATED_WORK_COUNT,
        "migration map must contain 149 shabad works",
    )
    raw_by_number = {
        record["shabad_number"]: record
        for record in raw_shabads["records"]
    }
    _require(
        sorted(raw_by_number) == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "raw shabad numbers must be 1..150",
    )

    works: list[dict[str, Any]] = []
    composed_count = 0
    for number in range(1, EXPECTED_WORK_COUNT + 1):
        uid = f"kabir_shabad_{number}"
        raw_record = raw_by_number[number]
        expected_composition_id = f"sggs_shabad_{number}"
        _require(
            raw_record.get("composition_id") == expected_composition_id,
            f"{uid}: raw composition id mismatch",
        )
        _require(
            raw_record.get("order") == number,
            f"{uid}: raw order mismatch",
        )

        if number == EXPECTED_AUTHORED_SHABAD_NUMBER:
            _require(
                uid not in legacy,
                "authored shabad #26 must not exist in legacy baseline",
            )
            line_arrays = _authored_line_arrays(raw_record)
            title = f"शब्द {number}: {raw_record['title']}"
            work: dict[str, Any] = {
                "uid": uid,
                "genre": CURATED_GENRE,
                "scope": "canonical_core",
                "canonical_order": number,
                "title": title,
                "theme": AUTHORED_SHABAD_26["theme"],
                "theme_en": AUTHORED_SHABAD_26["theme_en"],
                "first_line": raw_record["lines"][0],
                "commentary": AUTHORED_SHABAD_26["commentary"],
                "tags": list(AUTHORED_SHABAD_26["tags"]),
                "content_origin": "new_authored",
                "sources": copy.deepcopy(raw_record["sources"]),
            }
        else:
            legacy_work = legacy.get(uid)
            if not isinstance(legacy_work, dict):
                raise CuratedShabadError(f"Missing legacy shabad {uid}")
            if legacy_work.get("genre") != CURATED_GENRE:
                raise CuratedShabadError(f"{uid}: legacy genre mismatch")
            if legacy_work.get("id") != number:
                raise CuratedShabadError(f"{uid}: legacy id mismatch")
            migration_work = migration_works.get(uid)
            if not isinstance(migration_work, dict):
                raise CuratedShabadError(
                    f"{uid}: missing migration map work entry"
                )
            _validate_migration_entry(
                migration_work, uid=uid, raw_record=raw_record
            )
            line_arrays = _legacy_line_arrays(legacy_work, raw_record)
            work = {
                "uid": uid,
                "genre": CURATED_GENRE,
                "scope": "canonical_core",
                "canonical_order": legacy_work["id"],
                "title": legacy_work["title"],
                "theme": legacy_work["theme"],
                "theme_en": legacy_work["theme_en"],
                "first_line": legacy_work["first_line"],
                "commentary": legacy_work["commentary"],
                "tags": list(legacy_work["tags"]),
                "content_origin": "legacy_migrated",
                "sources": copy.deepcopy(raw_record["sources"]),
            }

        composition = _composition(raw_record, line_arrays)
        work["lines"] = list(raw_record["lines"])
        work["compositions"] = [composition]
        works.append(work)
        composed_count += 1

    _require(
        composed_count == EXPECTED_COMPOSITION_COUNT,
        "composition count mismatch",
    )
    works.sort(key=lambda item: item["canonical_order"])

    document: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generator": GENERATOR,
        "genre": CURATED_GENRE,
        "source_snapshot": snapshot,
        "summary": _build_summary(works),
        "works": works,
    }
    validate_curated_shabads(document, raw_shabads=raw_shabads)
    return document


def _build_summary(works: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    compositions = [
        composition
        for work in works
        for composition in work.get("compositions", [])
    ]
    main_lines = sum(len(work["lines"]) for work in works)
    notes = sum(
        len(composition.get("notes", [])) for composition in compositions
    ) + sum(len(work.get("notes", [])) for work in works)
    variants = sum(
        len(composition.get("variants", [])) for composition in compositions
    ) + sum(len(work.get("variants", [])) for work in works)
    return {
        "works": len(works),
        "compositions": len(compositions),
        "main_lines": main_lines,
        "migrated_legacy_works": sum(
            1
            for work in works
            if work.get("content_origin") == "legacy_migrated"
        ),
        "authored_new_works": sum(
            1 for work in works if work.get("content_origin") == "new_authored"
        ),
        "notes": notes,
        "variants": variants,
        "hindi_gloss_lines": sum(
            len(composition.get("hindi_gloss", []))
            for composition in compositions
        ),
        "english_gloss_lines": sum(
            len(composition.get("english_gloss", []))
            for composition in compositions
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


def _validate_quality_line(
    *,
    where: str,
    field: str,
    text: str,
    lang: str,
) -> None:
    if not isinstance(text, str) or not text.strip():
        raise CuratedShabadError(f"{where}: {field} must be a non-empty string")
    placeholder = (
        AUDIT.GLOSS_PLACEHOLDER_EN if lang == "en" else AUDIT.GLOSS_PLACEHOLDER_HI
    )
    if placeholder.search(text):
        raise CuratedShabadError(f"{where}: {field} contains placeholder")
    if lang == "en":
        if AUDIT.DEVANAGARI_RE.search(text):
            raise CuratedShabadError(
                f"{where}: English {field} contains Devanagari"
            )
        if not AUDIT.LATIN_RE.search(text):
            raise CuratedShabadError(
                f"{where}: English {field} contains no Latin letters"
            )
    if field in ("hindi_gloss", "english_gloss") and AUDIT.has_circular_definition(
        text, lang, placeholder
    ):
        raise CuratedShabadError(
            f"{where}: {field} contains a circular gloss definition"
        )


def _validate_work_content(work: Mapping[str, Any]) -> None:
    uid = work["uid"]
    _require(
        work.get("genre") == CURATED_GENRE,
        f"{uid}: genre must be shabad",
    )
    _require(
        work.get("scope") == "canonical_core",
        f"{uid}: scope must be canonical_core",
    )
    _require(
        work.get("content_origin") in ("legacy_migrated", "new_authored"),
        f"{uid}: invalid content_origin",
    )
    for field in ("title", "theme", "theme_en", "first_line", "commentary"):
        if not isinstance(work.get(field), str) or not work[field].strip():
            raise CuratedShabadError(f"{uid}: {field} must be a non-empty string")
    tags = work.get("tags")
    if (
        not isinstance(tags, list)
        or not tags
        or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
    ):
        raise CuratedShabadError(f"{uid}: tags must be a non-empty string list")
    for field in LINE_CONTENT_FIELDS:
        if field in work:
            raise CuratedShabadError(
                f"{uid}: line content must live on the composition, not the work"
            )
    compositions = work.get("compositions")
    if not isinstance(compositions, list) or len(compositions) != 1:
        raise CuratedShabadError(
            f"{uid}: exactly one composition is required for a shabad"
        )
    composition = compositions[0]
    lines = composition.get("lines")
    if not isinstance(lines, list) or not lines:
        raise CuratedShabadError(f"{uid}: composition must have verse lines")
    if composition.get("composition_id") != f"sggs_shabad_{work['canonical_order']}":
        raise CuratedShabadError(f"{uid}: composition_id mismatch")
    if composition.get("order") != work["canonical_order"]:
        raise CuratedShabadError(f"{uid}: composition order mismatch")
    if work.get("lines") != lines:
        raise CuratedShabadError(f"{uid}: work lines and composition lines differ")
    for field in LINE_CONTENT_FIELDS:
        values = composition.get(field)
        if not isinstance(values, list) or len(values) != len(lines):
            raise CuratedShabadError(
                f"{uid}: {field} length must equal line count ({len(lines)})"
            )
    for index in range(len(lines)):
        for field in ("hindi_gloss", "english_gloss"):
            _validate_quality_line(
                where=f"{uid} line {index}",
                field=field,
                text=composition[field][index],
                lang="hi" if field.startswith("hindi") else "en",
            )
        for field in (
            "hindi_line_translations",
            "english_line_translations",
        ):
            _validate_quality_line(
                where=f"{uid} line {index}",
                field=field,
                text=composition[field][index],
                lang="hi" if field.startswith("hindi") else "en",
            )


def validate_curated_shabads(
    document: Any,
    *,
    raw_shabads: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise CuratedShabadError("Curated shabads document must be an object")
    _require(
        tuple(document.keys()) == TOP_LEVEL_KEYS,
        "Curated shabads top-level keys mismatch",
    )
    _require(
        document.get("schema_version") == SCHEMA_VERSION,
        "Unexpected curated shabads schema_version",
    )
    _require(
        document.get("generator") == GENERATOR,
        "Unexpected curated shabads generator",
    )
    _require(
        document.get("genre") == CURATED_GENRE,
        "Unexpected curated shabads genre",
    )

    snapshot = document.get("source_snapshot")
    if not isinstance(snapshot, dict):
        raise CuratedShabadError("source_snapshot must be an object")
    _require(
        set(snapshot) == {"legacy", "migration_map", "raw"},
        "source_snapshot keys mismatch",
    )
    legacy_snapshot = snapshot["legacy"]
    _require(
        isinstance(legacy_snapshot, dict)
        and set(legacy_snapshot) == {"path", "sha256", "works", "lines"}
        and legacy_snapshot["path"] == "data/kabir/kabir_data.json"
        and legacy_snapshot["sha256"] == LEGACY_BASELINE_SHA256
        and legacy_snapshot["works"] == EXPECTED_MIGRATED_WORK_COUNT
        and legacy_snapshot["lines"] == EXPECTED_MIGRATED_LEGACY_LINE_COUNT,
        "legacy source_snapshot mismatch",
    )
    migration_snapshot = snapshot["migration_map"]
    _require(
        isinstance(migration_snapshot, dict)
        and set(migration_snapshot) == {"path", "sha256"}
        and migration_snapshot["path"]
        == "data/kabir/canonical/migration_map.json"
        and migration_snapshot["sha256"] == MIGRATION_MAP_SHA256,
        "migration_map source_snapshot mismatch",
    )
    raw_snapshot = snapshot["raw"]
    _require(
        isinstance(raw_snapshot, list)
        and len(raw_snapshot) == 1
        and isinstance(raw_snapshot[0], dict)
        and raw_snapshot[0]
        == {
            "collection": "sggs_shabad",
            "path": "data/kabir/canonical/raw/sggs_shabads.json",
            "sha256": RAW_SHABADS_SHA256,
        },
        "raw source_snapshot mismatch",
    )

    works = document.get("works")
    try:
        S.validate_works(works)
    except S.SchemaError as exc:
        raise CuratedShabadError(str(exc)) from exc
    _require(
        len(works) == EXPECTED_WORK_COUNT,
        f"Curated shabads works count {len(works)} != {EXPECTED_WORK_COUNT}",
    )

    if raw_shabads is None:
        raw_sha = _sha256_file(RAW_SHABADS_PATH)
        _require(
            raw_sha == RAW_SHABADS_SHA256,
            "Raw shabads artifact hash mismatch",
        )
        raw_shabads = _load_json(RAW_SHABADS_PATH)
    if not isinstance(raw_shabads, Mapping):
        raise CuratedShabadError("Raw shabads document must be an object")
    raw_records = raw_shabads.get("records")
    if not isinstance(raw_records, list):
        raise CuratedShabadError("Raw shabads records must be a list")
    _require(
        len(raw_records) == EXPECTED_WORK_COUNT,
        "Raw shabads record count mismatch during validation",
    )
    raw_by_number = {
        record["shabad_number"]: record
        for record in raw_records
        if isinstance(record, Mapping)
        and isinstance(record.get("shabad_number"), int)
    }
    _require(
        sorted(raw_by_number) == list(range(1, EXPECTED_WORK_COUNT + 1)),
        "Raw shabads records must cover numbers 1..150",
    )

    expected_uids = {
        f"kabir_shabad_{number}" for number in range(1, EXPECTED_WORK_COUNT + 1)
    }
    actual_uids = {work["uid"] for work in works}
    _require(actual_uids == expected_uids, "Curated shabad UID set mismatch")

    notes_total = 0
    variants_total = 0
    total_lines = 0
    migrated_count = 0
    authored_count = 0
    for expected_order, work in enumerate(works, start=1):
        number = expected_order
        uid = work["uid"]
        _require(
            work.get("canonical_order") == number,
            f"{uid}: works must be ordered and canonical_order 1..150",
        )
        _require(
            uid == f"kabir_shabad_{number}",
            f"{uid}: work order/UID mismatch",
        )
        _require(
            work.get("title", "").startswith(f"शब्द {number}: "),
            f"{uid}: title must use canonical number prefix",
        )
        _validate_work_content(work)
        raw_record = raw_by_number.get(number)
        if not isinstance(raw_record, dict):
            raise CuratedShabadError(f"{uid}: missing raw record")
        _require(
            work["lines"] == raw_record["lines"],
            f"{uid}: curated verse lines differ from canonical raw lines",
        )
        _require(
            work.get("sources") == raw_record["sources"],
            f"{uid}: work sources differ from raw record",
        )
        if work["content_origin"] == "new_authored":
            _require(
                work.get("first_line") == raw_record["lines"][0],
                f"{uid}: authored first_line differs from raw first line",
            )
        composition = work["compositions"][0]
        _require(
            composition.get("title") == raw_record["title"]
            and composition.get("source_ref") == raw_record["source_ref"]
            and composition.get("sources") == raw_record["sources"],
            f"{uid}: composition metadata differs from raw record",
        )
        if work["content_origin"] == "new_authored":
            _require(
                number == EXPECTED_AUTHORED_SHABAD_NUMBER
                and work["title"]
                == f"शब्द {number}: {raw_record['title']}"
                and work["theme"] == AUTHORED_SHABAD_26["theme"]
                and work["theme_en"] == AUTHORED_SHABAD_26["theme_en"]
                and work["commentary"] == AUTHORED_SHABAD_26["commentary"]
                and work["tags"] == list(AUTHORED_SHABAD_26["tags"]),
                f"{uid}: authored work metadata differs from source text",
            )
            for field in LINE_CONTENT_FIELDS:
                _require(
                    composition.get(field)
                    == list(AUTHORED_SHABAD_26[field]),
                    f"{uid}: authored {field} differs from source text",
                )
        expected_notes = raw_record.get("notes", [])
        actual_notes = composition.get("notes", [])
        _require(
            actual_notes == expected_notes,
            f"{uid}: composition notes differ from raw record",
        )
        _require(
            "notes" not in work and "variants" not in work,
            f"{uid}: notes/variants must not be duplicated at work level",
        )
        _require(
            "variants" not in composition,
            f"{uid}: unexpected shabad variant",
        )
        notes_total += len(actual_notes)
        variants_total += len(composition.get("variants", []))
        total_lines += len(work["lines"])
        if work["content_origin"] == "legacy_migrated":
            migrated_count += 1
        else:
            authored_count += 1
            _require(
                number == EXPECTED_AUTHORED_SHABAD_NUMBER,
                f"{uid}: only shabad #26 may be newly authored",
            )

    _require(total_lines == EXPECTED_MAIN_LINE_COUNT, "Total line count mismatch")
    _require(notes_total == EXPECTED_NOTE_COUNT, "Total note count mismatch")
    _require(
        variants_total == EXPECTED_VARIANT_COUNT,
        "Total variant count mismatch",
    )
    _require(
        migrated_count == EXPECTED_MIGRATED_WORK_COUNT,
        "Migrated legacy work count mismatch",
    )
    _require(
        authored_count == EXPECTED_AUTHORED_WORK_COUNT,
        "Authored work count mismatch",
    )

    summary = document.get("summary")
    if not isinstance(summary, dict):
        raise CuratedShabadError("summary must be an object")
    _require(
        tuple(summary.keys()) == SUMMARY_KEYS,
        "summary keys mismatch",
    )
    expected_summary = _build_summary(works)
    _require(summary == expected_summary, "summary counts mismatch")
    return document


def serialize_curated_shabads(document: Mapping[str, Any]) -> str:
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def write_curated_shabads(
    document: Mapping[str, Any] | None = None,
    output_path: Path | None = None,
) -> Path:
    if document is None:
        document = build_curated_shabads()
    if output_path is None:
        output_path = OUTPUT_PATH
    validate_curated_shabads(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        serialize_curated_shabads(document), encoding="utf-8"
    )
    return output_path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    check = args == ["--check"]
    if args and not check:
        print(
            "usage: python3 -m scripts.kabir.canonical.curate_shabads [--check]",
            file=sys.stderr,
        )
        return 2
    document = build_curated_shabads()
    serialized = serialize_curated_shabads(document)
    if check:
        if not OUTPUT_PATH.is_file():
            print(
                f"Curated shabads: FAIL (missing {OUTPUT_PATH})",
                file=sys.stderr,
            )
            return 1
        existing = OUTPUT_PATH.read_text(encoding="utf-8")
        if existing != serialized:
            print(
                "Curated shabads: FAIL (committed shabads.json is stale or "
                "differs from deterministic rebuild)",
                file=sys.stderr,
            )
            return 1
        summary = document["summary"]
        print(
            "Curated shabads: PASS --check "
            f"({summary['works']} works; {summary['main_lines']} lines; "
            f"{summary['migrated_legacy_works']} migrated legacy; "
            f"{summary['authored_new_works']} authored; "
            f"{summary['notes']} notes) -> {OUTPUT_PATH}"
        )
        return 0
    write_curated_shabads(document)
    summary = document["summary"]
    print(
        "Curated shabads: PASS "
        f"({summary['works']} works; {summary['compositions']} compositions; "
        f"{summary['main_lines']} lines; "
        f"{summary['migrated_legacy_works']} migrated legacy; "
        f"{summary['authored_new_works']} authored; {summary['notes']} notes) "
        f"-> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
