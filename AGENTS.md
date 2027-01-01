# AGENTS.md

## Project

Static mystic-poetry reader at `/mnt/sdcard/Download/code/mystic-poetry` (GitHub Pages, no Node build step). Data lives in `data/<poet>/*_data.js` + manifests; Markdown editions live in `content/`; Python scripts generate and validate corpus data.

## Translation Correction Workflow (Recommended)

Before translation-correction work, a useful starting point:

1. Read `docs/TRANSLATION_CORRECTION_PLAN.md`.
2. Read `docs/TRANSLATION_CORRECTION_TRACKER.md`.
3. Check `git status --short` and recent commits to confirm the starting state.

The tracker is the preferred persistent record of progress, rather than relying on chat history.

### Step-by-step execution

- Default approach is one tracker checklist step per turn.
- Work on the next pending/in-progress step.
- After completing a step, consider updating the tracker before replying:
  - tick/change the step status (`[x]`, `[~]`, `[!]`);
  - update `## Current Status` (phase, step, next action, last updated, blockers);
  - append a row to `## Session Log` with files changed, commands/results, and verification evidence;
  - update progress counters.
- Then stop and report: what completed, files changed, verification results, and the next pending step.
- Continuing to the next step automatically is best reserved for when the user explicitly says to continue/run a phase/autopilot.
- At the end of each phase (`*.4` / final phase step), pause for user review before starting the next phase.
- If the user says pause/stop, finish the current atomic command if safe, record the resume point in the tracker, and stop.
- On resume, inspect the tracker, verify working-tree state, and continue the first pending/in-progress step. Avoid skipping ahead or restarting completed work.
- If blocked, mark the step `[!]`, record the blocker and needed decision in the tracker, and stop.

### Status legend

- `[ ]` pending
- `[~]` in progress
- `[x]` done
- `[!]` blocked
- `[-]` cancelled / accepted with documented reason

## Namdev Ingestion Workflow (Recommended)

Before Namdev work, a useful starting point:

1. Read `docs/NAMDEV_PLAN.md`.
2. Load `scripts/namdev/logs/STATE.json` and `scripts/namdev/logs/REPO_AUDIT.md`.
3. Check `git status --short` and recent commits to confirm the starting state.

The state files are the preferred persistent record of progress, rather than relying on chat history.

- Default approach is one sub-phase (`X.Y`) per turn, working on the next pending/in-progress step.
- After completing a step: run its exit gate, log anomaly/missing/duplicate events in `scripts/namdev/logs/ANOMALIES.jsonl`, update `STATE.json` atomically, update `REPO_AUDIT.md`, then report metrics and stop.
- After each completed sub-phase (`X.Y`) passes its exit gate and state/audit logs are updated, commit the intended files and push upstream to git (unless blocked or the user says not to); never commit caches, PDFs, OCR dumps, or other transient/binary artifacts.
- Continuing to the next step automatically is best reserved for when the user explicitly says continue/run a phase/autopilot.
- Pausing for user review at every `*.final` checkpoint and when blocked (`[!]` / `blocked`) is recommended.
- **Copyright note:** Prefer publishing Namdev originals and factual metadata. Glosses, line translations, poetic translations, commentary, themes, and tags can be freshly authored; avoid copying modern translations or editorial prose.
- **Provenance:** Prefer locking verified source originals with SHA-256 in `data/namdev/provenance_manifest.json`. Keeping caches, PDFs, scans, SQLite, OCR dumps, PNG/JPG/WebP, and other binary/transient artifacts out of git (in gitignored cache directories) is recommended.
- Prefer fixing raw/canonical/curated sources and `repair_map.json` first, then regenerating `data/namdev/*` and `data/site/**`, rather than hand-editing generated artifacts.
- Default public poet ID is `sant-namdev` (routes `#/sant-namdev/...`); pipeline workspace is `scripts/namdev/` and `data/namdev/`. Try to keep the existing six poets and three stotras unchanged.

## Quality Guidelines

- Prefer fixing source data/lexicons/generators first, then regenerating JS, JSON, and Markdown outputs, rather than hand-editing generated artifacts to pass a check.
- Preserve original verse text.
- Avoid placeholders, circular definitions, and Devanagari in English glosses or English translations.
- Aim for JS/JSON/content parity and canonical manifest counts (2,023 site works / 5,426 compositions / 29,703 lines across 7 poets + 3 stotras; Sant Namdev 331 works / 2,465 lines complete).
- Kabir structural blank gloss rows (935 `— [...]` markers + 79 headings/notes) are intentional; excluding them from missing-gloss failures helps.
- Consider running `python3 scripts/audit_all_translations.py --poet <poet>` after each poet rebuild and `git diff --check` before reporting completion.
- Note: `scripts/audit_all_5_poets.py` and existing per-poet verifiers currently produce false confidence; implementing the whole-site gate in Phase 0 before corpus edits is recommended.

## Git

- Prefer committing or pushing when the user requests it.
- `8815bc1 feat(site): add line translations to gloss cards` is committed but not pushed.
- When committing, inspect `git status`, `git diff`, and recent log; stage intended files and avoid committing secrets.

## Environment

- Working directory: `/mnt/sdcard/Download/code/mystic-poetry`
- `node` is available locally for JS syntax (`node --check`) and VM smoke checks; Python works for data/logic verification.
- Use `python3`; existing scripts assume repo-root-relative paths unless noted (Bulleh legacy scripts under `scripts/bulleh_shah/` have stale paths that can be repaired in Phase 3).

## Key Files

- Plan: `docs/TRANSLATION_CORRECTION_PLAN.md`
- Tracker: `docs/TRANSLATION_CORRECTION_TRACKER.md`
- Namdev plan / report: `docs/NAMDEV_PLAN.md`, `docs/NAMDEV_AUDIT_REPORT.md`
- Namdev state/audit: `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/ANOMALIES.jsonl`
- Namdev data / content: `data/namdev/`, `content/namdev/`
- Line-translation UI: `assets/js/app.js` (`buildLineTranslations`)
- Data: `data/bulleh_shah/`, `data/sant_ravidas/`, `data/sheikh_farid/`, `data/meerabai/`, `data/kabir/`, `data/saami/`, `data/namdev/`
- Content: `content/**/*.md`
- Audits: `scripts/audit_all_translations.py`, `scripts/verify_entire_archive.py`, `scripts/site/verify_site_structure.py`, `scripts/namdev/verify_namdev.py`
