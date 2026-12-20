# Whole-Site Translation & Gloss Correction Plan

**Status:** Ready for execution (planning complete; no corpus corrections applied yet)  
**Execution tracker:** `docs/TRANSLATION_CORRECTION_TRACKER.md` (step-by-step pause/resume; read `AGENTS.md` first)  
**Baseline commit:** `8815bc1 feat(site): add line translations to gloss cards`  
**Scope:** All 1,673 canonically served works across Baba Bulleh Shah (351), Sant Ravidas (208), Baba Sheikh Farid (134), Sant Mirabai (418), and Sant Kabir (562)  
**Outputs in scope:** Web data (`*_data.js`, `*_data.json`, manifests), content Markdown editions (`content/**/*.md`), generator scripts, and verification/audit tooling.

---

## 1. Objective

Audit and correct translation and word-by-word gloss quality across the whole site, not just Kabir. The completed line-translation UI must not expose placeholder, mixed-script, canned, or semantically empty glosses/translations.

This plan fixes defects at their source (lexicons, gloss engines, translation generators, and source JSON) before rebuilding generated JS/JSON/Markdown outputs.

---

## 2. Baseline Audit Findings (canonical manifest works)

| Poet | Works / lines | Gloss defects | Full translation defects | Site alignment fallback | Other |
|---|---:|---|---|---|---|
| **Baba Sheikh Farid** | 134 / 341 | 313 Hindi gloss lines (1,421 placeholder tokens: `का भाव` etc.); 321 English gloss lines (1,749 tokens: `term:`, `poetic term`, `spiritual sense`); circular definitions flagged for review | **115 of 130 saloks are template-generated garbage.** Only 15 curated saloks + 4 curated shabads are authentic. Generated works repeat canned Hindi clauses and inject `the sacred word` repeatedly into English verse. 19 duplicate English groups cover 79 works. | 4 Hindi / 5 English works (shabads/selected saloks) | Content Markdown is stale with the same defects |
| **Sant Mirabai** | 418 / 2,966 | 2,871 Hindi gloss lines (9,131 placeholder tokens); 2,944 English gloss lines (12,874 tokens); extensive circular definitions | **413 of 418 padas are template-generated.** Only padas 1–5 are curated. Generated Hindi repeats `हरि के अनन्य प्रेम में डूबकर...`; generated English repeats `the Beloved Lord` and `immersed in Hari's ecstatic love...`. 3 duplicate English groups cover 7 works. | 1 Hindi / 3 English works | Content Markdown is stale with the same defects |
| **Baba Bulleh Shah** | 351 / 3,731 | 1,638 English gloss lines contain Devanagari headwords (all Kafian); 229 non-empty English gloss lines have no Latin letters; **356 Hindi / 359 English gloss lines are empty across 49 Kafian**; 3 Hindi placeholder lines | 16 Hindi duplicate translation groups (34 works) and 19 English groups (41 works), mostly repeated generic Siharfian translations; source originals differ | **185 Hindi / 189 English works** cannot use full-translation line alignment | `kafian_data.json` is stale versus JS in 76 Siharfian works (`stanzas[0].poetic_english[0]` has Devanagari in JSON, romanized in JS); content Markdown carries mixed-script glosses and needs regeneration from corrected source |
| **Sant Ravidas** | 208 / 1,663 | 862 English gloss lines contain 2,343 `spiritual sense` placeholders (all Padaavali); circular definitions flagged for review | Full translations are unique, non-placeholder, and contain no Devanagari in English; legit `Hari, Hari...` repetition only | **105 Hindi / 121 English works** fall back to gloss-derived line translations; 51 Dohe works already pair correctly (`2N` lines) | Content Markdown contains the same Padaavali English gloss placeholders |
| **Sant Kabir** | 562 / 10,824 | **119 Hindi gloss lines contain 124 residual placeholders** (`संदर्भ-अर्थ`, `अर्थ-बोध`, etc.); 0 English placeholders; 0 Devanagari in English | Full translations are clean of template loops/duplicates/Devanagari; 156 Hindi / 101 English works do not align N-line (long prose/paragraph translations; 186 English Salok works pair correctly to `2N`) | 156 Hindi / 101 English works | 1,014 blank gloss rows are **structural**, not defects: 935 `— [...]` line markers + 79 headings/notes; audit must whitelist these |

### Why existing audits falsely passed

- `scripts/audit_all_5_poets.py` checks only `full_en` for Bulleh instead of English gloss lines; it misses 1,638 mixed-script gloss lines and reports Bulleh as clean.
- `scripts/verify_entire_archive.py` checks counts and some Devanagari in limited fields; it does not detect placeholder templates, generated verse, duplicate full translations, empty verse glosses, or JS/JSON drift.
- `scripts/sheikh_farid/verify_farid_translations.py`, `scripts/meerabai/verify_meerabai_translations.py`, `scripts/sant_ravidas/verify_web_data.py`, and `scripts/bulleh_shah/audit_all_glosses.py` check presence/length/limited patterns but not semantic placeholder/generation quality.
- `scripts/kabir/verify_kabir_translations.py` catches some placeholders but misses `संदर्भ-अर्थ`/`अर्थ-बोध`.

---

## 3. Root Causes to Remove

1. **Template translation generators**
   - `scripts/sheikh_farid/04_build_farid_translations.py`: for non-curated saloks, generates lines from raw originals plus fixed Hindi tails, then runs `re.sub(r'[\u0900-\u097F]+', 'the sacred word', en_v)`. This produces repeated `the sacred word` garbage.
   - `scripts/meerabai/04_build_meerabai_translations.py`: same pattern for 413 non-curated padas, injecting `the Beloved Lord` and repeating fixed Hindi clauses.
   - These fallback generators must be deleted; all works must have explicit curated N-line translations.
2. **Placeholder gloss fallbacks**
   - `scripts/sheikh_farid/03_build_farid_lexicon.py` emits `f"{w} का भाव"` and `f"term: {rom}"`; `farid_gloss_engine.py` emits `f"{cw} का भाव"`.
   - `scripts/meerabai/03_build_meerabai_lexicon.py` emits `f"{k} का भाव"`, `f"term: {rom}"`, `f"poetic term ({rom})"`; `meerabai_gloss_engine.py` emits `f"{cw} का भाव"`.
   - `scripts/sant_ravidas/build_complete_padaavali_lexicon.py` emits `f"{rom} (spiritual sense)"`.
   - `scripts/kabir/03_build_kabir_lexicon.py` emits `f"अर्थ: {k} का भाव"`; `kabir_gloss_engine.py` emits `f"{cw} का भाव"` / `f"{cw} का आध्यात्मिक भाव"`.
3. **Missing / mixed-script source gloss data**
   - Bulleh Kafian source records contain blank gloss fields and hardcoded Devanagari headwords in `english_gloss` (e.g. batches `66_to_70`, `106_to_110`, `111_to_115`, `156_to_160`).
4. **Stale generated artifacts**
   - Bulleh `kafian_data.json` vs `kafian_data.js` drift; Bulleh legacy build scripts under `scripts/bulleh_shah/` still use obsolete paths (`scripts/data`, root-level Markdown), so regeneration must be repaired/standardized.
   - Content Markdown was not regenerated after prior data repairs.
5. **Audit blind spots**
   - Existing checks count works, not quality; line-alignment fallback depends on gloss quality.

---

## 4. Quality Standards (definition of done)

- **Originals:** untouched.
- **Hindi/English glosses:**
  - No empty glosses on actual verse lines.
  - English gloss contains Latin-script headword/definition only, zero Devanagari.
  - No placeholders: `term:`, `poetic term`, `spiritual sense`, `spiritual term`, `का भाव` fallback templates, `संदर्भ-अर्थ`, `अर्थ-बोध`, etc.
  - No circular definitions (`word (word / same word ...)` unless genuinely explanatory and reviewed).
  - Contextual meaning for the verse, not generic headword repetition.
- **Full Hindi/English translations:**
  - Authentic, coherent, context-specific verse translations for every work.
  - English has zero Devanagari and zero token-injection loops (`the sacred word`, `the Beloved Lord`, canned clauses).
  - No duplicate/template translations across different works unless the source verses are genuinely identical (verify originals first).
  - Line-aligned with original verse (`N` lines, or explicit documented pairing for doha/salok two-line units) so the gloss-card translation uses the real full translation first; fallback is safety only.
- **Data parity:** JS and JSON payloads match; manifest counts match; content Markdown reflects corrected data.
- **Verification:** New whole-site quality gate exits non-zero on any regression and passes all 1,673 canonical works.

---

## 5. Step-by-Step Execution Plan

### Phase 0 — Build the quality gate and freeze the baseline

1. Add `scripts/audit_all_translations.py` (canonical manifest-driven; avoid double-counting Bulleh numeric alias keys):
   - Load manifest + canonical JS per poet; validate work counts and JS/JSON parity.
   - For every canonical work, classify actual verse lines vs structural non-verse rows (whitelist Kabir `— [...]` markers and 79 note/heading rows).
   - Fail on:
     - empty Hindi/English gloss on actual verse line;
     - Devanagari in English gloss or English full translation;
     - placeholder patterns in Hindi/English gloss and full translations;
     - circular definitions beyond reviewed allowlist;
     - generated template markers (`the sacred word`, `the Beloved Lord`, canned Hindi/English clauses);
     - duplicate full translations across distinct works;
     - full-translation line counts not equal `N` or explicit allowed pairing (`2N`), report per-work fallback rate;
     - content Markdown vs web data mismatches (gloss/translation sampling or regeneration hash).
   - Support `--poet <name>`, `--json` report path, `--summary`, and strict exit code.
2. Update/replace misleading checks:
   - Fix `scripts/audit_all_5_poets.py` to use canonical JS + English gloss checks and delegate to the new gate.
   - Fix `scripts/verify_entire_archive.py` and per-poet verifiers to call shared checks; no “100% verified” unless zero defect counts.
   - Add a Bulleh structural empty-row classifier to avoid false positives on marker rows where applicable.
3. Run gate before edits; save baseline report to `docs/TRANSLATION_AUDIT_REPORT.md` (generated or manually captured snapshot) for before/after evidence.
4. Commit tooling only: `test(audit): add whole-site translation quality gate`.

**Exit criteria:** Gate runs over all 1,673 works, reproduces baseline defects, and fails.

---

### Phase 1 — Baba Sheikh Farid (pilot: smallest corrupted corpus, 134 works)

1. **Fix gloss source**
   - Edit `scripts/sheikh_farid/03_build_farid_lexicon.py` and `farid_gloss_engine.py`:
     - remove `f"{w} का भाव"`, `f"term: {rom}"` and fallback placeholders;
     - create contextual lexicon/override entries for every unresolved token;
     - review remaining circular definitions and replace with real meanings.
2. **Rewrite full translations**
   - Edit `scripts/sheikh_farid/04_build_farid_translations.py`:
     - delete generic `generate_salok_entry` fallback and `re.sub(Devanagari, 'the sacred word', ...)`;
     - supply curated line-aligned Hindi + English translations for all **115 generated saloks** (retain 15 curated saloks + 4 shabads);
     - ensure each work has `N` translation lines and authentic meaning; fix alignment for `farid_shabad_2/3/4`, `farid_salok_1/99`.
3. **Rebuild and verify**
   ```bash
   python3 scripts/sheikh_farid/03_build_farid_lexicon.py
   python3 scripts/sheikh_farid/04_build_farid_translations.py
   python3 scripts/sheikh_farid/05_compile_farid_all.py
   python3 scripts/audit_all_translations.py --poet sheikh_farid
   ```
4. **Regenerate content** via `05_compile_farid_all.py` (writes `content/sheikh_farid/*.md`, `farid_manifest.js`, `farid_data.js`, `farid_data.json`); verify content matches data.
5. Commit per logical change (generator/lexicon, translations/data/content).

**Acceptance criteria:** 0 Hindi/English placeholder tokens; 0 generic marker works; 0 Devanagari in English; all 134 works N-line aligned; 0 duplicate translations; no blank verse glosses; new gate passes Farid; content and JS/JSON synced.

---

### Phase 2 — Sant Mirabai (largest corrupted corpus, 418 works)

1. **Fix gloss source**
   - Edit `scripts/meerabai/03_build_meerabai_lexicon.py` and `meerabai_gloss_engine.py`:
     - remove `f"{k} का भाव"`, `f"term: {rom}"`, `f"poetic term ({rom})"` and fallbacks;
     - curate contextual Hindi/English meanings for unresolved words; remove circular definitions.
2. **Rewrite full translations**
   - Edit `scripts/meerabai/04_build_meerabai_translations.py`:
     - delete generated fallback for non-curated padas and `re.sub(..., 'the Beloved Lord', ...)`;
     - supply authentic line-aligned Hindi + English translations for all **413 non-curated padas** (retain curated padas 1–5);
     - fix alignment gaps for the 4 affected works.
3. **Rebuild and verify**
   ```bash
   python3 scripts/meerabai/03_build_meerabai_lexicon.py
   python3 scripts/meerabai/04_build_meerabai_translations.py
   python3 scripts/meerabai/05_compile_meerabai_all.py
   python3 scripts/audit_all_translations.py --poet meerabai
   ```
4. **Content regeneration** via `05_compile_meerabai_all.py` (`content/meerabai/Sant_Mirabai_Padavali_Trilingual.md`, manifest/data JS+JSON); verify content parity.
5. Commit logically.

**Acceptance criteria:** 0 placeholders; 0 generated template markers; all 418 works N-line aligned; 0 Devanagari in English; no circular defs; 0 duplicates; gate passes; content/data synced.

---

### Phase 3 — Baba Bulleh Shah (351 works; mixed gloss/data sync issues)

1. **Repair reproducible build path first**
   - Fix/standardize Bulleh regeneration so `data/bulleh_shah/kafian_data.json`, `kafian_data.js`, manifests, and `content/bulleh_shah/*.md` are rebuilt from the correct `data/bulleh_shah/` source paths. Legacy scripts currently assume nonexistent `scripts/data` and root-level Markdown.
2. **Create one-time/curated gloss repair source**
   - Add a script/data patch (or edit source batch/source JSON records) to:
     - fill **356 Hindi / 359 English** empty glosses in 49 Kafian with contextual word-by-word glosses;
     - rewrite **1,638 English gloss lines** so headwords are romanized/Latin-only (use consistent transliteration e.g. `kehna`, `yaar`; preserve English meaning in parentheses);
     - review/fix the 229 non-empty English gloss lines lacking Latin letters and 3 Hindi placeholder lines;
     - remove circular definitions flagged by the gate.
3. **Fix duplicated/incorrect Siharfian translations**
   - Compare source lines for the **16 Hindi / 19 English duplicate groups** (34/41 works); replace generic repeated translations with work-specific N-line translations (or per-stanza arrays) where originals differ.
   - Fix `kafian_data.json` vs `.js` drift for the **76 Siharfian works** by rebuilding both from the same corrected source (JS `'Alif'`, `'Zoe'` forms are the expected Latin script; never Devanagari in English).
4. **Make per-stanza translation alignment explicit**
   - Ensure each stanza’s `poetic_hindi` and `poetic_english` arrays align to each line (or align work-level translation to N lines) for the **185 Hindi / 189 English fallback works**; fallback only as safety.
5. **Rebuild/regenerate and verify**
   - Repair content generators under `scripts/bulleh_shah/` so all six content Markdown volumes regenerate from corrected source data.
   - Run JSON/JS/content parity checks and `python3 scripts/audit_all_translations.py --poet bulleh_shah`.
6. Commit in stages (gloss repair, translation repair, JSON/JS/content rebuild).

**Acceptance criteria:** 0 empty verse glosses; 0 Devanagari in English gloss/translation; 0 placeholders; no duplicate Siharfian translations unless source identical; JSON=JS; all 6 content MDs synced; alignment fallback eliminated or explicitly approved.

---

### Phase 4 — Sant Ravidas (208 works; gloss + alignment)

1. **Fix Padaavali gloss lexicon**
   - Edit `scripts/sant_ravidas/build_complete_padaavali_lexicon.py` and `ravidas_gloss_engine.py`:
     - remove `f"{rom} (spiritual sense)"` placeholders;
     - replace all **862 English gloss lines / 2,343 tokens** with real contextual English meanings;
     - review/fix circular definitions.
2. **Align full translations**
   - For **105 Hindi / 121 English** misaligned works, align `hindi_translation` / `english_translation` to N original lines (preserving 51 paired Dohe as 2N or converting to N while keeping UI pairing valid); keep authentic translation text.
3. **Regenerate content + web data**
   ```bash
   python3 scripts/sant_ravidas/build_complete_padaavali_lexicon.py
   python3 scripts/sant_ravidas/complete_shabad_trilingual.py
   python3 scripts/sant_ravidas/complete_padaavali_trilingual.py
   python3 scripts/sant_ravidas/complete_dohe_trilingual.py
   python3 scripts/sant_ravidas/compile_ravidas_web_data.py
   python3 scripts/audit_all_translations.py --poet sant_ravidas
   ```
   (Check exact content generator dependencies before running; `compile_ravidas_web_data.py` writes manifest/data JS+JSON, while content scripts write the three Markdown volumes.)
4. Commit logically.

**Acceptance criteria:** 0 `spiritual sense` placeholders; 0 circular defs; content matches glosses; full translations line-aligned for all works (or explicit pairing); gate passes.

---

### Phase 5 — Sant Kabir (562 works; targeted cleanup)

1. **Fix residual Hindi gloss placeholders**
   - Edit `scripts/kabir/03_build_kabir_lexicon.py` and `kabir_gloss_engine.py` to remove `संदर्भ-अर्थ`, `अर्थ-बोध`, and `f"अर्थ: {k} का भाव"` fallback generation.
   - Replace **119 Hindi gloss lines / 124 placeholder tokens** with contextual meanings; verify 0 English placeholders and 0 Devanagari remain.
2. **Align line translations**
   - For **156 Hindi / 101 English** works without N-line alignment, add explicit line-aligned translation arrays where the long prose translations cannot map 1:1; preserve the 186 English Salok pairings (`2N`) and 2N scheme where appropriate.
   - Keep structural marker/note rows blank but whitelisted from missing-gloss checks.
3. **Rebuild and verify**
   ```bash
   python3 scripts/kabir/03_build_kabir_lexicon.py
   python3 scripts/kabir/04_build_kabir_translations.py
   python3 scripts/kabir/06_compile_kabir_markdown.py
   python3 scripts/kabir/07_format_kabir_web_data.py
   python3 scripts/audit_all_translations.py --poet kabir
   ```
   (Check whether `05_build_kabir_manifest.py` must run before/after `06`/`07`; current `07_format_kabir_web_data.py` writes final data/manifest.)
4. Verify all 6 `content/kabir/*.md` volumes match data; commit.

**Acceptance criteria:** 0 placeholders; 0 actual empty verse glosses (structural rows excluded); line-translation fallback rate minimized with explicit mapping; content/data/JS/JSON synced; gate passes.

---

### Phase 6 — Whole-site final verification and release

1. Run strict gate across all poets and archive verifier:
   ```bash
   python3 scripts/audit_all_translations.py --strict --json /tmp/translation_audit_final.json
   python3 scripts/verify_entire_archive.py
   git diff --check
   ```
2. Verify:
   - 1,673/1,673 works present in manifests/data;
   - JS vs JSON deep equality for all five poets;
   - content Markdown parity with data;
   - placeholders = 0, English Devanagari on gloss/translations = 0, generated template loops = 0, empty canonical verse glosses = 0;
   - no stale duplicate translation groups;
   - line-translation fallback remaining count reviewed and accepted.
3. Simulate `buildLineTranslations` in Python for all works and confirm no placeholder/empty line outputs; optionally serve `python3 -m http.server` for manual spot-check (no Node/browser test environment).
4. Update `docs/TRANSLATION_AUDIT_REPORT.md` with final metrics and any accepted allowlist entries.
5. Commit each poet/phase cleanly; push only after all gates pass and user confirms.

---

## 6. File Map / Source-to-Output Pipeline

| Poet | Edit sources | Rebuild commands | Generated outputs |
|---|---|---|---|
| Farid | `scripts/sheikh_farid/03_build_farid_lexicon.py`, `farid_gloss_engine.py`, `04_build_farid_translations.py` | `03` → `04` → `05_compile_farid_all.py` | `data/sheikh_farid/farid_manifest.js`, `farid_data.js/.json`; `content/sheikh_farid/*.md` |
| Mirabai | `scripts/meerabai/03_build_meerabai_lexicon.py`, `meerabai_gloss_engine.py`, `04_build_meerabai_translations.py` | `03` → `04` → `05_compile_meerabai_all.py` | `data/meerabai/meerabai_manifest.js`, `meerabai_data.js/.json`; `content/meerabai/Sant_Mirabai_Padavali_Trilingual.md` |
| Bulleh | source Kafian JSON / `data/bulleh_shah/other_works/*.json`; repaired Bulleh build scripts; `scripts/bulleh_shah/build_unified_web_data.py` (fix paths) | source patch → unified data build → content generator | `data/bulleh_shah/*`; `content/bulleh_shah/*.md` |
| Ravidas | `scripts/sant_ravidas/build_complete_padaavali_lexicon.py`, `ravidas_gloss_engine.py`; translation data as needed | lexicon → content scripts (`complete_*_trilingual.py`) → `compile_ravidas_web_data.py` | `data/sant_ravidas/ravidas_manifest.js`, `ravidas_data.js/.json`; `content/sant_ravidas/*.md` |
| Kabir | `scripts/kabir/03_build_kabir_lexicon.py`, `kabir_gloss_engine.py`; translation data for alignment | `03` → `04` → (`05`) → `06_compile_kabir_markdown.py` → `07_format_kabir_web_data.py` | `data/kabir/kabir_manifest.js`, `kabir_data.js/.json`; `content/kabir/*.md` |
| Shared QA | `scripts/audit_all_translations.py`; updated `audit_all_5_poets.py`, `verify_entire_archive.py`, per-poet verifiers | run after each poet and at end | `docs/TRANSLATION_AUDIT_REPORT.md` |

---

## 7. Commit / Order Strategy

1. `test(audit): add whole-site translation quality gate` (Phase 0).
2. `fix(farid): replace template translations and placeholder glosses`, `rebuild farid data/content`. Verify + commit.
3. `fix(mirabai): replace template translations and placeholder glosses`, `rebuild meerabai data/content`. Verify + commit.
4. `fix(bulleh): repair Kafian glosses and Siharfian translations; sync data/content`. Verify + commit.
5. `fix(ravidas): remove English gloss placeholders and align translations`, `rebuild data/content`. Verify + commit.
6. `fix(kabir): clean residual Hindi gloss placeholders and improve line alignment`, `rebuild data/content`. Verify + commit.
7. Final verification/report commit; push only when all gates pass and user confirms.

**Do not** hand-edit generated Markdown/JS/JSON only to make an audit pass; fix source/generator first, then regenerate parity outputs.
