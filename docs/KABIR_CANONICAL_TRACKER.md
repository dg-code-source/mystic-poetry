# Sant Kabir Canonical Core Tracker (Option A)

**Plan:** `docs/KABIR_CANONICAL_COMPLETION_PLAN.md`

**Audit baseline:** `7dc184d` (Kabir published files unchanged)

**Execution base commit:** `b18c0ea docs(kabir): add Option A canonical completion plan`

**Working folder / branch:** `/mnt/sdcard/Download/code/mystic-poetry-kabir` on `kabir-plan-a` (tracks `origin/main`)

**Execution mode:** continuous within a phase (user directive 2026-12-27): complete each checklist step, update tracker, commit and push that step to `origin/main`, continue to the next step, and stop only at each phase checkpoint for review. Push only the completed step's intended files.

---

## Current Status

- **Overall state:** Phase 1 in progress (`7/9` steps; `11/42` total); 1.7 complete
- **Current phase:** Phase 1 — Deterministic source extraction
- **Current step:** `1.7` Popular dohas freeze complete; next `1.8` Extraction audit
- **Step status:** `1.1`–`1.7` `[x]` done; `1.8`–`1.9` `[ ]` pending
- **Next action:** execute `1.8` extraction audit (audit report counts/checksums/determinism, HTML/nav leakage and marker-balance scan)
- **Blockers:** none
- **Last updated:** 2026-12-28
- **Working tree note:** Phase 1.7 changes committed and pushed to `origin/main`; published data/content untouched; next step 1.8 pending

### Pause / Resume Protocol

- **On pause:** record exact next action and working-tree state here, mark current step `[~]` or return to `[ ]` if untouched, append a Session Log row, and stop.
- **On resume:** read `AGENTS.md`, plan, and this tracker; run `git status --short`; continue the first `[ ]`/`[~]` step only; verify before updating checkboxes.
- **After each step:** update Current Status, progress counts, checklist, Session Log with files/commands/evidence; commit and push that step to `origin/main` (user directive 2026-12-27); continue within the phase.
- **Phase gate:** stop only at each phase's checkpoint step for user review and report the phase complete.
- **Publishing:** push completed phase commits to `origin/main` only when the user requests a push (standing request for this execution).

---

## Progress Summary

| Phase | Done | Total | State |
|---|---:|---:|---|
| Phase 0 — Foundation | 4 | 4 | Complete — committed/pushed |
| Phase 1 — Source extraction | 7 | 9 | In progress (1.1–1.7 done) |
| Phase 2 — Reconciliation & census | 0 | 4 | Pending |
| Phase 3 — Curated content migration/completion | 0 | 11 | Pending |
| Phase 4 — Staged build & parity | 0 | 5 | Pending |
| Phase 5 — Publish & verification | 0 | 5 | Pending |
| Phase 6 — Legacy cleanup & final report | 0 | 4 | Pending |
| **Total** | **11** | **42** | **In progress** |

---

## Baseline Snapshot (Step 0.1)

### Current published counts (`data/kabir/kabir_data.json`)

- Total works: **562**
- By genre: shabad **149**, salok **245**, doha **84**, ramaini **8**, sakhi **59** (angs), pad **17** (raags)
- Total lines: **10,824**
- README/hub/app claims: 149 shabads, 245 saloks, 84 dohas, 8 ramainis, 59 sakhi angs / 935 sakhis, 17 pad raags / 407 pads

### Baseline SHA-256

| File | SHA-256 |
|---|---|
| `data/kabir/kabir_data.json` | `77c103f2376c41716cd3823a2bf84f64312e9ef4e1f184fb5a9823effba79789` |
| `data/kabir/kabir_data.js` | `03d93607a7969d2cd667edbaddd5d8c2710208b76350f3c9ecff2e491f2b34d9` |
| `data/kabir/kabir_manifest.js` | `e82bcc4f5044f48a80b24e637a55d2b480cbe5fc4edadf8d978048de1e29a8b6` |
| `content/kabir/Sant_Kabir_Shabad_Trilingual.md` | `246225adab0b5725230cd53ef7180da9139b6c29952130e1f23b8c2eab7348e4` |
| `content/kabir/Sant_Kabir_Salok_Trilingual.md` | `db9901296c6ed637f252a3baa44814107cd2c439a9c795aeace88fd5e3301756` |
| `content/kabir/Sant_Kabir_Dohe_Trilingual.md` | `b40d6039c928c370776096ad6aefabe961879f324a985072db958270a7c9d7d5` |
| `content/kabir/Sant_Kabir_Ramaini_Trilingual.md` | `39735e36609f779c6cd96910c5481e72df8b61e0354f3b2e6c22cc743040c348` |
| `content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md` | `97b5d1506e399275cc5545ef170f03725d2ca39fcf67e4ac245dcc34017b1d2b` |
| `content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md` | `03a68dddd3f64b95fd5028ddabba9a73317c59a75b72eecd6ce2d06e0081a265` |

---

## Checklist

Status legend: `[ ]` pending, `[~]` in progress, `[x]` done, `[!]` blocked, `[-]` cancelled/accepted-with-reason.

### Phase 0 — Foundation, baseline freeze, and test harness

- [x] **0.1** Create tracker and freeze baseline (commit, published hashes, counts, README/hub/app claims); confirm working-tree state.
- [x] **0.2** Add canonical schema and ID policy (`scripts/kabir/canonical/schema.py`): enums, target constants, provenance/notes/variants/attribution/composition/work validators, legacy UID alias validation.
- [x] **0.3** Add golden fixture and source-invariant tests under `scripts/kabir/canonical/tests/` for shabad #26, salok 243+2 extras/authors, Gauri `।144॥`, 4 Kha-prati pad notes, Suho/Ramaini sections, PP=221/SP=192, 59 angs, 17 raags; pending legacy-target assertions marked expected failure.
- [x] **0.4** Checkpoint 0: Phase 0 verified (`21` tests OK, `3` expected failures; `py_compile` PASS; published data untouched), committed and pushed to `origin/main`; stopped for user review.

### Phase 1 — Deterministic source extraction

- [x] **1.1** SGGS shabads extraction: 150 entries including unnumbered #26; source order and end-marker metadata; tests.
- [x] **1.2** SGGS saloks extraction: 243 canonical markers, 4 author attributions, 2 appended extras isolated, final note stripped; tests.
- [x] **1.3** Granthavali pads extraction: 17 raags in TOC order, 404 main pads (incl. full Suho), 4 Kha-prati notes separated, Gauri `।144॥` handled; tests.
- [x] **1.4** Granthavali sakhis extraction: 59 angs in TOC order, clean main couplets, notes/variants/OCR separated, main count frozen; tests.
- [x] **1.5** Granthavali Ramainis extraction: 7 non-cumulative sections (Granth Bavani + 6 named), Suho excluded; tests.
- [x] **1.6** Parishisht extraction: PP 221 numbered pads + SP 192 numbered entries with notes preserved; tests.
- [x] **1.7** Popular dohas freeze: verify/extract 84, mark supplemental scope, no expansion; tests.
- [ ] **1.8** Extraction audit: report counts/checksums, deterministic rerun no diff, scan for HTML/nav leakage and marker balance.
- [ ] **1.9** Checkpoint 1: raw extraction counts verified, committed/pushed, stop for user review (especially final sakhi count and pad/ramaini boundaries).

### Phase 2 — Reconciliation, deduplication, and frozen census

- [ ] **2.1** Crosswalk SGGS ↔ Parishisht ↔ Granthavali with scored links; verify known invariants.
- [ ] **2.2** Classify 76 PP-only pads with disposition and zero unexplained items; record manual decisions.
- [ ] **2.3** Freeze exact census and reader-work mapping (including unique PP additions and final manifest work total).
- [ ] **2.4** Checkpoint 2: approved reconciliation/census, committed/pushed, stop for user review.

### Phase 3 — Curated content migration and completion

- [ ] **3.1** Build legacy-content migration map from baseline `kabir_data.json`; account for all 562 legacy works with no silent loss.
- [ ] **3.2** Shabad content: migrate 149, author #26 gloss/translations/commentary, verify alignment.
- [ ] **3.3** Salok content: migrate 243 canonical + 2 supplemental, add attributions for 212/213/220/242, verify alignment.
- [ ] **3.4** Pad content: migrate into compositions, separate notes, restore TOC order, complete full Suho pad content beyond truncated source.
- [ ] **3.5** Sakhi content: migrate onto clean main couplets, exclude notes/OCR from coverage, verify notes retained.
- [ ] **3.6** Ramaini content batch A: Granth Bavani, Satpadi, Badi Ashtapadi authored cleanly.
- [ ] **3.7** Ramaini content batch B: Dupadi, Ashtapadi, Barahpadi, Chaupadi authored cleanly.
- [ ] **3.8** Parishisht unique content: author approved unique PP (and any supplemental) content in tracker-recorded batches of ≤10 per step.
- [ ] **3.9** Popular dohas: preserve 84 content, verify supplemental scope metadata, outside canonical counts.
- [ ] **3.10** Staged content gap audit: all main verse lines validated; fix gaps before checkpoint.
- [ ] **3.11** Checkpoint 3: content completion/migration verified, committed/pushed, stop for user review.

### Phase 4 — Staged canonical build and parity checks

- [ ] **4.1** Build joined canonical dataset with provenance/notes/variants/attribution/scope; deterministic validate.
- [ ] **4.2** Stage web data + manifest from canonical JSON; verify JS/JSON/manifest parity and frozen counts.
- [ ] **4.3** Stage Markdown volumes with corrected titles/intros/counts/footnotes; no stale claims.
- [ ] **4.4** Legacy UID compatibility/alias map validation; no broken anchors/links.
- [ ] **4.5** Checkpoint 4: staged build diff/parity verified, committed/pushed, stop for user review before live switch.

### Phase 5 — Publish, site integration, and whole-site verification

- [ ] **5.1** Publish Kabir data/manifest; update `audit_all_translations.py` counts/structure; run Kabir gate.
- [ ] **5.2** Publish content Markdown volumes and README links.
- [ ] **5.3** Update Kabir metadata in `data/hub_manifest.js`, `assets/js/app.js`, `index.html` if needed, `README.md`; remove stale claims.
- [ ] **5.4** Run canonical verify, Kabir gate, whole-site audit, archive verifier, `git diff --check`; update stale whole-site counts.
- [ ] **5.5** Checkpoint 5: live publish verified, committed/pushed, stop for user review.

### Phase 6 — Legacy pipeline cleanup and final report

- [ ] **6.1** Convert legacy rebuilders to canonical wrappers/deprecation stubs; archive unused hand-authored modules after verified migration.
- [ ] **6.2** Reproducibility check: rerun extraction → reconciliation → build with zero diff.
- [ ] **6.3** Final report: counts, provenance decisions, accepted exclusions recorded in tracker.
- [ ] **6.4** Final checkpoint: acceptance, committed/pushed, stop for user review.

---

## Session Log

| Date | Step | Result | Files / Evidence |
|---|---|---|---|
| 2026-12-26 | 0.1 | Done | Created `docs/KABIR_CANONICAL_TRACKER.md`; froze execution base `b18c0ea` and baseline hashes/counts for 3 web data files + 6 content Markdown files; recorded baseline 562 works (149/245/84/8/59/17) and 10,824 lines; worktree clean before changes. |
| 2026-12-26 | 0.2 | Done | Added `scripts/kabir/canonical/__init__.py` and `schema.py` (SCHEMA_VERSION 1.0): work genres/scopes/source collections/note/variant enums; target constants for 150 shabads (#26), 243 canonical saloks + 2 supplemental + 4 authored saloks, 17 raag targets summing 404 main pads + 4 Kha notes, 59 angs, 7 Ramainis, PP 221, SP 192, 84 popular dohas; validators for provenance, notes, variants, attribution, compositions, works, legacy UID map; cross-check `validate_target_constants()`. |
| 2026-12-26 | 0.3 | Done | Added `scripts/kabir/canonical/tests/` with `fixtures/golden_work.json`, `fixtures/golden_targets.json`, `test_schema.py`, `test_source_fixtures.py`, `test_pending_targets.py`. Ran `python3 -m unittest discover -s scripts/kabir/canonical/tests -p 'test_*.py' -v` → **Ran 21 tests, OK (expected failures=3)**. `python3 -m py_compile` on schema/tests → exit 0. Published data unchanged. |
| 2026-12-26 | 0.4 | Done | Phase 0 checkpoint: baseline/tracker, schema, and tests verified; 3 explicit expected-failure assertions document legacy gaps (149 shabads, 8 Ramainis incl. Suho, missing scope metadata). `python3 scripts/audit_all_translations.py --poet kabir --summary` → PASS (562 works, 10,824 lines, 0 failing checks). No corpus/published files changed. Phase 0 complete (4/4; total 4/42). Committed and pushed to `origin/main`; stopped for review before Phase 1. |
| 2026-12-27 | 1.1 | Done | Added `scripts/kabir/canonical/extract_sources.py` and `scripts/kabir/canonical/tests/test_extract_sggs_shabads.py`; generated `data/kabir/canonical/raw/sggs_shabads.json` → 150 records in source order, #26 unnumbered with recovered title `गज साढे तै तै धोतीआ तिहरे पाइनि तग` and end marker `॥४॥२॥476॥` `[4,2,476]`, #150 final note stripped to structured `source_note`, end markers parsed for all records, source SHA-256 frozen. `python3 -m unittest discover -s scripts/kabir/canonical/tests -p 'test_*.py' -v` → 27 tests OK (expected failures=3); `python3 -m py_compile ...` exit 0; `git diff --check` exit 0; published data/content unchanged. |
| 2026-12-27 | workflow | Updated | User directive: do not pause per step; commit and push each completed step (`1.1`, `1.2`, …) and continue within the phase, pausing only at phase completion/checkpoint; same for all phases. |
| 2026-12-27 | 1.2 | Done | Extended `extract_sources.py` with SGGS salok extraction and added `test_extract_sggs_saloks.py`; generated `sggs_saloks.json` → 245 records: 243 canonical in order with markers 1–243, 6 interspersed source headings attached to saloks 209/210/211/214/220/221, attributions on 212/213/220/242, 2 appended `सलोक कबीर` extras isolated as `outside_canonical` with `sggs_salok_supplement` provenance, final source note stripped to structured `source_note`. Tests 34 OK (expected failures=3); `py_compile` exit 0; `git diff --check` exit 0; published data/content untouched. |
| 2026-12-27 | 1.3 | Done | Extended `extract_sources.py` with Granthavali pad extraction and added `test_extract_granthavali_pads.py`; generated `data/kabir/canonical/raw/granthavali_pads.json` → 404 main pads across 17 TOC-ordered raags (403 numbered serial ranges 1–403 + full 23-line Suho #1 at order 404) with 2,907 main lines accounted once; 4 Kha-prati extra-pad variants isolated (`gaudi:6`, `gaudi:42`, `gaudi:130`, `asavari:250`); 29 source notes separated (28 `kha_prati`, 1 `tipani`); Gauri frontmatter preserved; Gauri #144 `।144॥` and Dhanasri #403 `॥403॥` parsed; Suho cross-checked against Ramaini page and 36-line truncated appended Ramaini excluded; 19 source hashes recorded (TOC + 17 pads + Ramaini). Focused 9 tests OK; full suite 43 OK (expected failures=3); `py_compile` / `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged. |
| 2026-12-28 | 1.4 | Done | Added frozen sakhi targets/keys (`TARGET_GV_MAIN_SAKHI_COUNT=807`, 59 per-ang counts summing 807) to `schema.py`, golden fixture, and schema tests; extended `extract_sources.py` with deterministic Granthavali sakhi extraction and added `test_extract_granthavali_sakhis.py`; generated `data/kabir/canonical/raw/granthavali_sakhis.json` → 807 main sakhis across 59 TOC-ordered angs (806 two-line + Besaas #1 six-line merged), 1,618 main lines, 2,074 source lines accounted exactly once; 177 notes (173 `kha_prati`, 4 `tipani`), 137 variants (118 `kha_prati_extra_sakhi`, 19 `text_variant`), 1 Gurudev editorial frontmatter entry preserved separately; intro modes and panel blocks classified, duplicate P12 #18–20 kept as variants, P12 #30 OCR marker `30॥` recovered with source line preserved; 60 source hashes (TOC + 59 pages). Focused 9 tests OK; full suite 52 OK (expected failures=3); `py_compile` / `git diff --check` PASS; rerun byte-identical (`2c68ab57…`); baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). |
| 2026-12-28 | 1.5 | Done | Added frozen Ramaini targets (`TARGET_GV_RAMAINI_COUNT=7`, `TARGET_GV_RAMAINI_LINE_COUNT=541`, 7 per-section line counts) and validation to `schema.py`, golden fixture, and schema tests; extended `extract_sources.py` with DOM-bounded heading extraction and added `test_extract_granthavali_ramainis.py`; generated `data/kabir/canonical/raw/granthavali_ramainis.json` → 7 non-cumulative sections in order (Granth Bavani 35, Satpadi 94 incl. internal `॥2॥` and final `॥3॥`, Badi Ashtapadi 127 final `॥4॥`, Dupadi 107, Ashtapadi 67 final `॥5॥`, Barahpadi 77, Chaupadi 34), 541 main lines accounted exactly once; Suho excluded with cross-check (23 verse lines + trailing Kha-prati note preserved in `excluded_suho`), editorial frontmatter preserved separately, no notes/variants inside target sections, 1 source hash. Focused 7 tests OK; full suite 59 OK (expected failures=3); `py_compile` / `git diff --check` PASS; rerun byte-identical (`554e015a…`); baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). |
| 2026-12-28 | 1.6 | Done | Added Parishisht target line/note constants to `schema.py`, golden fixture, and schema tests; extended `extract_sources.py` with deterministic Pad-Parishisht and Sakhi-Parishisht extraction and added `test_extract_parishisht.py`; generated `data/kabir/canonical/raw/pad_parishisht.json` → 221 numbered pads in order with 1,739 main verse lines, editorial intro preserved separately, and 1 embedded `टिप्पणी` note separated from verse and attached to pad 133 (`note-L1178`); generated `data/kabir/canonical/raw/sakhi_parishisht.json` → 192 numbered two-line entries with 384 main lines, editorial intro preserved separately, 0 notes; all source lines accounted once, no HTML/nav leakage, source hashes frozen. Focused 7 tests OK; full suite 66 OK (expected failures=3); `py_compile` / `git diff --check` PASS; rerun byte-identical (`pad_parishisht` `fa093b8c…`, `sakhi_parishisht` `3e3da7ac…`); baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). |
| 2026-12-28 | 1.7 | Done | Added optional composition `scope` validation to `schema.py` and extended `test_schema.py`; extended `extract_sources.py` with deterministic extractor for the cached popular doha source (`HindiDoheBhagatKabir.html`, headings/alphabet labels removed as navigation chrome) and added `test_extract_popular_dohas.py`; generated `data/kabir/canonical/raw/popular_dohas.json` → 84 two-line dohas / 168 lines in source order with `scope: supplemental_popular` on document and every record, `selection_note: Popular selection (curated, not complete/exhaustive)`, no expansion, all extracted lines verified identical to the 84 current published dohas, no HTML/nav leakage; 1 source hash frozen. Focused 4 tests OK; full suite 70 OK (expected failures=3); `py_compile` / `git diff --check` PASS; rerun byte-identical (`3c70c5ae…`); baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). |
