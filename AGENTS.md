# AGENTS.md

## Project

Static mystic-poetry reader at `/mnt/sdcard/Download/code/mystic-poetry` (GitHub Pages, no Node build step). Data lives in `data/<poet>/*_data.js` + manifests; Markdown editions live in `content/`; Python scripts generate and validate corpus data.

## Translation Correction Workflow (Mandatory)

Before doing any translation-correction work:

1. Read `docs/TRANSLATION_CORRECTION_PLAN.md`.
2. Read `docs/TRANSLATION_CORRECTION_TRACKER.md`.
3. Check `git status --short` and recent commits to confirm starting state.

The tracker is the persistent source of truth for progress; do not rely on chat history.

### Step-by-step execution

- Default mode is **one tracker checklist step per turn**.
- Execute only the next pending/in-progress step.
- After completing a step, update the tracker **before** replying:
  - tick/change the step status (`[x]`, `[~]`, `[!]`);
  - update `## Current Status` (phase, step, next action, last updated, blockers);
  - append a row to `## Session Log` with files changed, commands/results, and verification evidence;
  - update progress counters.
- Then stop and report: what completed, files changed, verification results, and the next pending step.
- Continue to the next step automatically **only** when the user explicitly says to continue/run a phase/autopilot.
- At the end of every phase (`*.4` / final phase step), stop for user review before starting the next phase.
- If the user says pause/stop, finish the current atomic command if safe, record the exact resume point in the tracker, and stop.
- On resume, inspect the tracker, verify working-tree state, and continue the first `[ ]`/`[~]` step. Never skip ahead or silently restart completed work.
- If blocked, mark the step `[!]`, record the blocker and needed decision in the tracker, and stop.

### Status legend

- `[ ]` pending
- `[~]` in progress
- `[x]` done
- `[!]` blocked
- `[-]` cancelled / accepted with documented reason

## Namdev Ingestion Workflow (Mandatory)

Before doing any Namdev work:

1. Read `docs/NAMDEV_PLAN.md`.
2. Load `scripts/namdev/logs/STATE.json` and `scripts/namdev/logs/REPO_AUDIT.md`.
3. Check `git status --short` and recent commits to confirm starting state.

The state files are the persistent source of truth; do not rely on chat history.

- Default mode is **one sub-phase (`X.Y`) per turn**; execute only the next pending/in-progress step.
- After completing a step: run its exit gate, log every anomaly/missing/duplicate event in `scripts/namdev/logs/ANOMALIES.jsonl`, update `STATE.json` atomically, update `REPO_AUDIT.md`, then report metrics and stop.
- Continue to the next step automatically **only** when the user explicitly says continue/run a phase/autopilot.
- Stop for user review at every `*.final` checkpoint and whenever blocked (`[!]` / `blocked`).
- **Copyright firewall:** publish only Namdev originals and factual metadata. All glosses, line translations, poetic translations, commentary, themes, and tags must be newly authored; never copy modern translations or editorial prose.
- **Provenance:** lock verified source originals with SHA-256 in `data/namdev/provenance_manifest.json`. Never commit caches, PDFs, scans, SQLite, OCR dumps, PNG/JPG/WebP, or other binary/transient artifacts; keep them in gitignored cache directories.
- Fix raw/canonical/curated sources and `repair_map.json` first, then regenerate `data/namdev/*` and `data/site/**`; never hand-edit generated artifacts.
- Default public poet ID is `sant-namdev` (routes `#/sant-namdev/...`); pipeline workspace is `scripts/namdev/` and `data/namdev/`. Namdev must not regress the existing six poets or three stotras.

## Quality Rules

- Fix source data/lexicons/generators first, then regenerate JS, JSON, and Markdown outputs; never hand-edit generated artifacts just to pass a check.
- Preserve original verse text.
- No placeholders/circular definitions/Devanagari in English glosses or English translations.
- Keep JS/JSON/content parity and canonical manifest counts (1,674 works).
- Kabir structural blank gloss rows (935 `— [...]` markers + 79 headings/notes) are intentional; exclude them from missing-gloss failures.
- Run `python3 scripts/audit_all_translations.py --poet <poet>` after each poet rebuild and `git diff --check` before reporting completion.
- Note: `scripts/audit_all_5_poets.py` and existing per-poet verifiers currently produce false confidence; the new whole-site gate must be implemented in Phase 0 before corpus edits.

## Git

- **Never commit or push unless the user explicitly requests it.**
- `8815bc1 feat(site): add line translations to gloss cards` is committed but not pushed.
- When commit is requested, inspect `git status`, `git diff`, and recent log; stage only intended files; never commit secrets.

## Environment

- Working directory: `/mnt/sdcard/Download/code/mystic-poetry`
- No Node/browser test runtime; use Python for data/logic verification.
- Use `python3`; existing scripts assume repo-root-relative paths unless noted (Bulleh legacy scripts under `scripts/bulleh_shah/` currently have stale paths and need repair in Phase 3).

## Key Files

- Plan: `docs/TRANSLATION_CORRECTION_PLAN.md`
- Tracker: `docs/TRANSLATION_CORRECTION_TRACKER.md`
- Namdev plan: `docs/NAMDEV_PLAN.md`
- Namdev state/audit: `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/ANOMALIES.jsonl`
- Namdev data: `data/namdev/`
- Line-translation UI: `assets/js/app.js` (`buildLineTranslations`)
- Data: `data/bulleh_shah/`, `data/sant_ravidas/`, `data/sheikh_farid/`, `data/meerabai/`, `data/kabir/`
- Content: `content/**/*.md`
- Audits: `scripts/audit_all_5_poets.py`, `scripts/verify_entire_archive.py`, per-poet `verify_*.py` / `audit_all_glosses.py`
