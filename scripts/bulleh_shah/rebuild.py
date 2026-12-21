import argparse
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT_DIR = ROOT / "scripts" / "bulleh_shah"
DATA_DIR = ROOT / "data" / "bulleh_shah"
CONTENT_DIR = ROOT / "content" / "bulleh_shah"
RAW_CONTENT_DIR = CONTENT_DIR / "raw"
RAW_EXTRACTED_DIR = DATA_DIR / "raw_extracted"
OTHER_WORKS_DIR = DATA_DIR / "other_works"

KAFIAN_SCRIPTS = ["generate_pilot.py"] + sorted(
    (p.name for p in SCRIPT_DIR.glob("process_batch_*_to_*.py")),
    key=lambda name: tuple(int(n) for n in re.findall(r"\d+", name)[:2]),
)

STAGES = {
    "raw": [
        "01_extract_raw.py",
        "generate_clean_devanagari_md.py",
    ],
    "lexicon": [
        "extract_unique_words.py",
        "extract_glosses_from_existing.py",
        "build_complete_glossary.py",
        "build_full_master_dictionary.py",
        "compile_master_lexicon.py",
        "repair_bulleh_glosses.py",
    ],
    "other": [
        "process_athwara.py",
        "process_baranmah.py",
        "complete_dohre_trilingual.py",
        "complete_gandhan_trilingual.py",
        "complete_siharfian_trilingual.py",
    ],
    "kafian": KAFIAN_SCRIPTS
    + ["repair_bulleh_glosses.py", "repair_kafian_alignment.py", "03_assemble_edition.py"],
    "web": [
        "build_web_data.py",
        "build_unified_web_data.py",
    ],
}

PIPELINE_ORDER = ["raw", "lexicon", "other", "kafian", "web"]

REQUIRED_INPUTS = [
    RAW_CONTENT_DIR / "Bulleh_Shah_Kafian.md",
    *[RAW_EXTRACTED_DIR / f"{name}.json" for name in ("athwara", "baranmah", "dohre", "gandhan", "siharfian")],
    *[OTHER_WORKS_DIR / f"{name}.json" for name in ("athwara", "baranmah", "dohre", "gandhan", "siharfian")],
    DATA_DIR / "punjabi_sufi_lexicon.json",
    DATA_DIR / "gloss_repair_map.json",
    DATA_DIR / "gloss_repair_map_en.json",
    *[
        DATA_DIR / f"siharfian_translations_cycle{cycle}.json"
        for cycle in (1, 2, 3)
    ],
    DATA_DIR / "checkpoint.json",
    *[
        CONTENT_DIR / f"Bulleh_Shah_{name}_Trilingual.md"
        for name in ("Kafian", "Athwara", "Baranmah", "Dohre", "Gandhan", "Siharfian")
    ],
]


def validate():
    failures = []
    scripts = sorted({name for group in STAGES.values() for name in group})
    for name in scripts:
        path = SCRIPT_DIR / name
        if not path.is_file():
            failures.append(f"missing script: {path}")
            continue
        source = path.read_text(encoding="utf-8")
        if "c:\\my-code" in source or "c:/my-code" in source:
            failures.append(f"stale Windows path: {path}")
        if re.search(r"""["'](?:data|content)/""", source):
            failures.append(f"cwd-relative data/content path: {path}")
        if (
            "os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))" not in source
            and 'os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "bulleh_shah")' not in source
        ):
            failures.append(f"non-root script path: {path}")
    for path in REQUIRED_INPUTS:
        if not path.is_file():
            failures.append(f"missing pipeline input: {path}")
    if failures:
        print("Bulleh pipeline path check FAILED")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"Bulleh pipeline path check PASS ({len(scripts)} scripts, {len(REQUIRED_INPUTS)} inputs)")
    return 0


def prepare_kafian_checkpoint(dry_run):
    checkpoint = {
        "completed_ids": [],
        "completed_count": 0,
        "last_updated": None,
        "status": "ready",
    }
    checkpoint_path = DATA_DIR / "checkpoint.json"
    print(f"reset {checkpoint_path}", flush=True)
    if not dry_run:
        checkpoint_path.write_text(
            json.dumps(checkpoint, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def run_command(script_name, dry_run):
    command = [sys.executable, str(SCRIPT_DIR / script_name)]
    print("+", shlex.join(command), flush=True)
    if not dry_run:
        subprocess.run(command, cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description="Reproducible Bulleh Shah build pipeline")
    parser.add_argument(
        "--stage",
        choices=PIPELINE_ORDER + ["audit", "all"],
        default="all",
        help="stage to run (default: all)",
    )
    parser.add_argument("--dry-run", action="store_true", help="print commands without running them")
    parser.add_argument("--check", action="store_true", help="validate paths and required inputs, then exit")
    args = parser.parse_args()

    if args.check:
        return validate()

    stages = PIPELINE_ORDER if args.stage == "all" else [args.stage]
    for stage in stages:
        if stage == "audit":
            command = [
                sys.executable,
                str(ROOT / "scripts" / "audit_all_translations.py"),
                "--poet",
                "bulleh_shah",
                "--summary",
            ]
            print("+", shlex.join(command), flush=True)
            if not args.dry_run:
                subprocess.run(command, cwd=ROOT, check=False)
            continue
        if stage == "kafian":
            prepare_kafian_checkpoint(args.dry_run)
        for script_name in STAGES[stage]:
            run_command(script_name, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
