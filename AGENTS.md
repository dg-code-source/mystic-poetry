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

## Quality Rules

- Fix source data/lexicons/generators first, then regenerate JS, JSON, and Markdown outputs; never hand-edit generated artifacts just to pass a check.
- Preserve original verse text.
- No placeholders/circular definitions/Devanagari in English glosses or English translations.
- Keep JS/JSON/content parity and canonical manifest counts (1,673 works).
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
- Line-translation UI: `assets/js/app.js` (`buildLineTranslations`)
- Data: `data/bulleh_shah/`, `data/sant_ravidas/`, `data/sheikh_farid/`, `data/meerabai/`, `data/kabir/`
- Content: `content/**/*.md`
- Audits: `scripts/audit_all_5_poets.py`, `scripts/verify_entire_archive.py`, per-poet `verify_*.py` / `audit_all_glosses.py`
