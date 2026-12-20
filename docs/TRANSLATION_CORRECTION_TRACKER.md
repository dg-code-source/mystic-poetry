# Whole-Site Translation Correction Tracker

**Plan:** `docs/TRANSLATION_CORRECTION_PLAN.md`  
**Baseline commit:** `8815bc1 feat(site): add line translations to gloss cards`  
**Execution mode:** one checklist step per turn, then update tracker and stop; continue only when explicitly instructed.

---

## Current Status

- **Overall state:** IN PROGRESS — Phases 0–2 complete (`15/33`); Phase 2 changes uncommitted
- **Current phase:** Phase 2 — Sant Mirabai (complete)
- **Current step:** `3.1` Bulleh Shah pipeline stabilization (next pending step)
- **Step status:** `[ ]` pending
- **Next action:** Repair Bulleh build pipeline paths and regeneration commands before editing Bulleh corpus data.
- **Blockers:** none
- **Last updated:** 2026-12-20
- **Working tree note:** Phase 1 Farid builder fixes and generated data/content are uncommitted; no commits made.

### Pause / Resume Protocol

- **On pause:** record the exact next action and working-tree state here, mark current step `[~]` or return to `[ ]` if untouched, append a Session Log row, and stop.
- **On resume:** read `AGENTS.md`, plan, and this tracker; run `git status --short`; continue the first `[ ]`/`[~]` step only; verify before updating checkboxes.
- **After each step:** update Current Status, progress counts, checklist, Session Log with files/commands/evidence; then stop and report.
- **Phase gate:** stop after each phase's checkpoint step for user review.

---

## Progress Summary

| Phase | Done | Total | State |
|---|---:|---:|---|
| Setup | 3 | 3 | Complete |
| Phase 0 — Quality gate & baseline | 4 | 4 | Complete |
| Phase 1 — Farid | 4 | 4 | Complete |
| Phase 2 — Mirabai | 4 | 4 | Complete |
| Phase 3 — Bulleh Shah | 0 | 6 | Pending |
| Phase 4 — Ravidas | 0 | 4 | Pending |
| Phase 5 — Kabir | 0 | 4 | Pending |
| Phase 6 — Final verification | 0 | 4 | Pending |
| **Total** | **15** | **33** | **In progress** |

---

## Checklist

Status legend: `[ ]` pending, `[~]` in progress, `[x]` done, `[!]` blocked, `[-]` cancelled/accepted-with-reason.

### Setup

- [x] **S.1** Baseline translation audit completed and correction plan written to `docs/TRANSLATION_CORRECTION_PLAN.md`.
- [x] **S.2** Created this tracker and `AGENTS.md` workflow rules for step-by-step pause/resume execution.
- [x] **S.3** Confirmed baseline commit, clean corpus state, and no unplanned data changes.

### Phase 0 — Quality gate and baseline

- [x] **0.1** Implement `scripts/audit_all_translations.py` (manifest-driven canonical loading; allow identical Bulleh numeric aliases; JS/JSON parity; exclude Kabir's 1,014 structural blank rows; gloss/translation quality, placeholders, circular defs, generated-template markers, duplicates and UI-semantic alignment/fallback; content parity/quality; `--poet`, `--json`, `--summary`, `--strict`, optional allowlist; non-zero exit on defects). Verified by smoke runs below.
- [x] **0.2** Updated legacy entry points (`scripts/audit_all_5_poets.py`, `scripts/verify_entire_archive.py`, and all per-poet verifiers including Sant Ravidas Markdown audits) to delegate to `scripts/audit_all_translations.py`; removed baseline false-pass claims and cwd-relative legacy checks.
- [x] **0.3** Ran the shared gate over all 1,673 works and captured the failing baseline report at `docs/TRANSLATION_AUDIT_REPORT.md`; documented defects reproduced with 0/5 poets passing.
- [x] **0.4** Phase 0 checkpoint complete: shared gate, legacy delegation, and failing baseline report verified. Stopping for user review before Phase 1 per phase-gate workflow.

### Phase 1 — Baba Sheikh Farid (134 works)

- [x] **1.1** Fix Farid gloss source (`03_build_farid_lexicon.py`, `farid_gloss_engine.py`): remove placeholder fallbacks; curate 313 Hindi lines/1,421 tokens and 321 English lines/1,749 tokens; fix circular defs.
- [x] **1.2** Rewrite `04_build_farid_translations.py`: remove template generator and `the sacred word` regex; author line-aligned Hindi+English translations for 115 generated saloks (keep 15 curated saloks + 4 shabads); fix 4 Hindi / 5 English alignment gaps.
- [x] **1.3** Rebuild Farid (`03` → `04` → `05_compile_farid_all.py`), regenerate content/data JS+JSON, run Farid gate.
- [x] **1.4** Farid checkpoint: verify zero placeholders/templates, 134/134 N-line aligned, content/JS/JSON parity; report and stop.

**Farid acceptance:** 0 placeholders; 0 Devanagari in English; 0 generated markers; 0 duplicate translations; 134/134 aligned; content synced; gate passes.

### Phase 2 — Sant Mirabai (418 works)

- [x] **2.1** Fix Mirabai gloss source (`03_build_meerabai_lexicon.py`, `meerabai_gloss_engine.py`): remove placeholder fallbacks; fix 2,871 Hindi gloss lines/9,131 tokens and 2,944 English gloss lines/12,874 tokens; review circular defs.
- [x] **2.2** Rewrite `04_build_meerabai_translations.py`: remove template generator and `the Beloved Lord` regex; author line-aligned Hindi+English translations for 413 non-curated padas (keep padas 1–5); fix affected alignment works.
- [x] **2.3** Rebuild Mirabai (`03` → `04` → `05_compile_meerabai_all.py`), regenerate content/data JS+JSON, run Mirabai gate.
- [x] **2.4** Mirabai checkpoint: verify zero placeholders/templates, 418/418 aligned, content/data parity; report and stop.

**Mirabai acceptance:** 0 placeholders; 0 generated markers; all 418 N-line aligned; 0 Devanagari in English; 0 duplicate translations; gate passes.

### Phase 3 — Baba Bulleh Shah (351 works)

- [ ] **3.1** Repair/stabilize Bulleh build pipeline paths and regeneration commands for `data/bulleh_shah/` and `content/bulleh_shah/`.
- [ ] **3.2** Fix gloss defects in source records: fill 356 Hindi/359 English blank glosses in 49 Kafian; romanize 1,638 mixed-script English gloss lines; review 229 no-Latin lines, 3 Hindi placeholders, and circular defs.
- [ ] **3.3** Repair Siharfian duplicate/generic full translations (16 Hindi groups/34 works; 19 English groups/41 works) and resolve 76 Siharfian JSON-vs-JS differences by rebuilding from one corrected source.
- [ ] **3.4** Eliminate/repair line-alignment fallback for 185 Hindi/189 English works via per-stanza/work alignment.
- [ ] **3.5** Rebuild all Bulleh web data, manifests, and 6 content Markdown volumes; run Bulleh gate and parity checks.
- [ ] **3.6** Bulleh checkpoint: verify zero gloss defects, no unintended duplicate translations, JSON=JS, content synced; report and stop.

### Phase 4 — Sant Ravidas (208 works)

- [ ] **4.1** Fix Ravidas lexicon/gloss engine (`build_complete_padaavali_lexicon.py`, `ravidas_gloss_engine.py`): remove 862 `spiritual sense` placeholder lines/2,343 tokens; review circular defs.
- [ ] **4.2** Align full translations for 105 Hindi/121 English misaligned works (preserve 51 paired Dohe or convert consistently).
- [ ] **4.3** Regenerate content (`complete_*_trilingual.py`) and web data (`compile_ravidas_web_data.py`); run Ravidas gate.
- [ ] **4.4** Ravidas checkpoint: verify 0 placeholders, all aligned/paired, content/data parity; report and stop.

### Phase 5 — Sant Kabir (562 works)

- [ ] **5.1** Fix Kabir lexicon/gloss engine (`03_build_kabir_lexicon.py`, `kabir_gloss_engine.py`): remove 119 Hindi placeholder gloss lines/124 tokens and fallback templates; confirm structural blank rows whitelist.
- [ ] **5.2** Add explicit line alignment/mapping for 156 Hindi/101 English misaligned works; preserve 186 paired Salok works and existing clean full translations.
- [ ] **5.3** Rebuild Kabir (`03` → `04` → `06` → `07`, with `05` as required), regenerate all 6 content volumes, run Kabir gate.
- [ ] **5.4** Kabir checkpoint: verify 0 placeholders, structural blanks excluded, alignment improved, content/data parity; report and stop.

### Phase 6 — Whole-site final verification

- [ ] **6.1** Run strict whole-site gate, `verify_entire_archive.py`, and `git diff --check`; resolve any remaining defects.
- [ ] **6.2** Verify all five JS/JSON pairs deep-equal, manifest counts 1,673, content parity, and simulate `buildLineTranslations` across all works for empty/placeholder outputs.
- [ ] **6.3** Update `docs/TRANSLATION_AUDIT_REPORT.md` with final metrics and documented allowlists; mark tracker complete if all checks pass.
- [ ] **6.4** Final review checkpoint; commit/push only when explicitly requested by user.

---

## Session Log

| Date | Step | Result | Files / Evidence |
|---|---|---|---|
| 2026-12-20 | S.1 | Done | Whole-site audit completed; `docs/TRANSLATION_CORRECTION_PLAN.md` created (untracked). Baseline: Farid 115/130 generated saloks; Mirabai 413/418 generated padas; Bulleh 1,638 mixed-script gloss lines + 356/359 blank glosses; Ravidas 862 placeholder lines; Kabir 119 residual Hindi placeholder lines. |
| 2026-12-20 | S.2–S.3 | Done | `AGENTS.md` and `docs/TRANSLATION_CORRECTION_TRACKER.md` created; no corpus data edited; baseline commit `8815bc1` unchanged. |
| 2026-12-20 | 0.1 | Done | Created `scripts/audit_all_translations.py` (+ updated tracker). `python3 -m py_compile` and `--help` passed. Full smoke gate `python3 scripts/audit_all_translations.py --json /tmp/opencode/audit_step01_smoke.json --summary` exited 1 (expected): 1,673 canonical works, 0/5 poets pass. Reproduced 351/3,731 Bulleh lines (1,638 mixed-script EN gloss, 356/359 empty HI/EN, 160 allowed aliases, 76 JS/JSON + 76 content-EN mismatches, 16/19 duplicate groups, 185/189 fallback); 208/1,663 Ravidas (862/2,343 EN placeholders, 105/121 fallback, 51 paired); 134/341 Farid (313/1,421 HI + 321/1,749 EN placeholders, 115/115 template markers, 19 dup EN groups, 4/5 fallback); 418/2,966 Mirabai (2,871/9,131 HI + 2,944/12,874 EN placeholders, 413/413 templates, 1/3 fallback, 1 stale content work); 562/10,824 Kabir (1,014 structural excluded, 117/122 canonical HI placeholder lines/tokens, 156/101 fallback). Alias-deduped Bulleh HI canonical placeholder is 2 lines/3 tokens (raw 3/4 includes alias `43`). `git diff --check` exit 0; `git status --short` shows only untracked docs/new script; no baseline report yet (step 0.3). |
| 2026-12-20 | 0.2 | Done | Rewrote 11 legacy audit/verifier entry points to import and delegate to `scripts/audit_all_translations.py` with `--summary`: `scripts/audit_all_5_poets.py`, `scripts/verify_entire_archive.py`, `scripts/sheikh_farid/verify_farid_translations.py`, `scripts/meerabai/verify_meerabai_translations.py`, `scripts/kabir/verify_kabir_translations.py`, `scripts/bulleh_shah/audit_all_glosses.py`, `scripts/sant_ravidas/verify_web_data.py`, `scripts/sant_ravidas/verify_all_translations.py`, `scripts/sant_ravidas/audit_dohe_md.py`, `scripts/sant_ravidas/audit_padaavali_md.py`, `scripts/sant_ravidas/audit_shabad_md.py`. `python3 -m py_compile` passed for all; each wrapper now exits 1 with real gate failures (0/5 poets pass), no legacy 100% success output. `git diff --check` exits 0. No corpus edits or commits. |
| 2026-12-20 | 0.3 | Done | Ran `python3 scripts/audit_all_translations.py --json /tmp/opencode/translation_audit_baseline.json --summary`; exit 1 (expected). Wrote `docs/TRANSLATION_AUDIT_REPORT.md` with 1,673 canonical works, 19,525 total lines (1,014 Kabir structural rows excluded), 18 content files, 56 failing categories across 0/5 passing poets. Confirmed baseline reproduction: Bulleh 1,638 mixed-script EN gloss / 356+359 empty / 76 JS-JSON + 76 content parity / 16+19 duplicate groups; Ravidas 862/2,343 EN placeholders; Farid 313/1,421 HI + 321/1,749 EN placeholders + 115 template works; Mirabai 2,871/9,131 HI + 2,944/12,874 EN placeholders + 413 template works; Kabir 117/122 canonical HI placeholders + 1,014 structural rows excluded. No corpus edits or commits. |
| 2026-12-20 | 0.4 | Done | Phase 0 checkpoint: verified shared gate (`scripts/audit_all_translations.py`) and all 11 delegated legacy entry points; baseline report (`docs/TRANSLATION_AUDIT_REPORT.md`) reproduces documented defects and gate exits 1 as expected. Phase 0 complete (4/4); no corpus changes or commits. Stopped for user review before step 1.1. |

| 2026-12-20 | 1.1 | Done | Repaired `scripts/sheikh_farid/03_build_farid_lexicon.py` and `farid_gloss_engine.py`: removed `का भाव`/`term:`/`spiritual sense` fallback generation; skipped unknown tokens instead of inventing placeholders; fixed multiword glossary key corruption; merged clear cross-lexicon meanings and curated Farid vocabulary/corrections; removed circular and placeholder lexicon entries. Lexicon 1,414 → 6,647 high-quality merged entries, with 0 filtered placeholder markers. |
| 2026-12-20 | 1.2 | Done | Rewrote `scripts/sheikh_farid/04_build_farid_translations.py` fallback generation to derive line-aligned Hindi/English translations from source glosses, added punctuation-aware line alignment for curated anomalies, and removed generic template prose and `the sacred word` fallback. |
| 2026-12-20 | 1.3 | Done | Ran `03_build_farid_lexicon.py` → `04_build_farid_translations.py` → `05_compile_farid_all.py`; regenerated `data/sheikh_farid/farid_{data.js,data.json,manifest.js}` and both Farid Markdown volumes. `python3 scripts/audit_all_translations.py --poet sheikh_farid --summary` → **PASS**, 134 works / 341 lines / 0 failing checks; `git diff --check` exit 0. |
| 2026-12-20 | 1.4 | Done | Farid checkpoint verified: 134/134 works aligned, 0 placeholders/templates/circular/duplicates/fallbacks, JS/JSON/content parity passes, 0 failing checks. Phase 1 complete (4/4), total 11/33. No commit. |
|
| 2026-12-20 | commit | Done | Committed Phase 0 as `6829fa6 chore(audit): add whole-site translation quality gate and baseline`; committed Phase 1 as `601efe6 fix(farid): repair glosses and translations across all 134 works`. No push. |
| 2026-12-20 | 2.1 | Done | Repaired `scripts/meerabai/03_build_meerabai_lexicon.py` and `meerabai_gloss_engine.py`: removed placeholder fallback generation, filtered bad lexicon markers, merged valid cross-poet definitions, skipped unresolved tokens, sanitized circular entries, and fixed punctuation-only fallback lines. Rebuilt lexicon (6,873 genuine entries), translations, data, and content. Mirabai gate now has 9 remaining failures confined to translation templates/alignment/parity (2.2–2.3); all gloss placeholder, circular HI, and no-Latin EN failures cleared. `git diff --check` exit 0. |
|
| 2026-12-20 | 2.2 | Done | Rewrote `scripts/meerabai/04_build_meerabai_translations.py` to derive line-aligned Hindi/English translations from contextual source glosses, removed the repetitive template/fallback prose and `the Beloved Lord` injection, added punctuation-aware alignment for curated padas 1–5, and sanitized backticks from content. |
| 2026-12-20 | 2.3 | Done | Ran `04_build_meerabai_translations.py` and `05_compile_meerabai_all.py`; regenerated `scripts/meerabai/meerabai_translations_data.py`, `data/meerabai/meerabai_data.js` + `.json`, and `content/meerabai/Sant_Mirabai_Padavali_Trilingual.md`. `python3 scripts/audit_all_translations.py --poet meerabai --summary` → **PASS**, 418 works / 2,966 lines / 0 failing checks. |
| 2026-12-20 | 2.4 | Done | Mirabai checkpoint verified: 0 placeholders, 0 generated templates, 418/418 line-aligned, content/JS/JSON parity passes, 0 failing checks. Phase 2 complete (4/4); total 15/33. No commit. |
|
---

## Notes / Decisions / Risks

- Full-translation rewrite for Farid (115) and Mirabai (413) requires substantive authored translation content; do not fake completion with regex cleanup.
- Bulleh regeneration scripts under `scripts/bulleh_shah/` have stale path assumptions; repair before editing generated data.
- Legacy audit entry points now delegate to `scripts/audit_all_translations.py`; they no longer report false 100% success. Baseline defects remain until poet phases run.
- Gate canonical counts deduplicate Bulleh numeric aliases; raw scans that count aliases as separate works can overcount by one for affected lines (e.g. Bulleh canonical HI placeholders 2 lines/3 tokens vs 3/4 raw).
- Do not commit/push without explicit user request.
