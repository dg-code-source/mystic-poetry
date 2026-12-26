# Sant Kabir Canonical Core Completion Plan (Option A)

**Status:** Ready for incremental execution — Option A (canonical core only)

**Baseline:** `7dc184d` (current `main`; existing unrelated working-tree edits are out of scope)

**Execution tracker:** `docs/KABIR_CANONICAL_TRACKER.md` (created in step 0.1)

**Scope:** Reconstruct and publish the **SGGS Kabir corpus + Granthavali (pads, sakhis, ramainis) + Pad-Parishisht + Sakhi-Parishisht** from the cached source HTML, with accurate counts, provenance, translations/glosses, and a reproducible pipeline.

> **Workflow:** Execute **one checklist step per turn** unless the user explicitly says to continue/run a phase. Update the tracker before replying. **Stop at every phase checkpoint (`*.final`) for user review.** Never commit or push unless explicitly requested. Preserve unrelated working-tree changes. Option A does not claim to be the complete historical Kabir corpus; Bijak, Kabir Sagar, and other recensions are out of scope.

---

## 1. Why this plan exists (audit baseline)

The current 562-record corpus is source-limited and contains structural, counting, and extraction defects:

| Area | Current state | Option A target |
|---|---|---|
| SGGS shabads | 149 records; parser skips unnumbered source entry #26 | **150** entries including #26 |
| SGGS saloks | 245 records; mixes canonical 243, 2 appended extras, and 4 non-Kabir author saloks | **243 canonical** + 4 author attributions; **2 extras** preserved as supplemental SP saloks, clearly labeled |
| Granthavali pads | 17 raag files in alphabetical order; README claims 407 pads; 4 Kha-prati extra pads ignored; Gauri #144 single-danda issue | **17 raags in TOC order; 404 main compositions** (403 numbered + Suho #1) + **4 Kha-prati notes** separated |
| Granthavali sakhis | 59 angs in alphabetical order; 935 markers inflated by notes/OCR; notes flattened | **59 angs in TOC order; clean main-sakhi count frozen from source** (~800–820 estimate) + notes separated |
| Ramainis | 8 records, cumulative duplicates; #1 is a mislabeled Suho pad | **7 clean Ramainis** (Granth Bavani + 6 named); Suho lives only under Pad Raag |
| Pad-Parishisht | Not ingested; 221 pads; 145/150 match SGGS shabads; 76 unmatched | **221 parsed and crosswalked**; matched items linked, 76 classified, reviewed unique items published |
| Sakhi-Parishisht | Not ingested; 192 sakhis/dohas, all match SGGS saloks | **192 parsed and cross-linked**; no duplicate reader works |
| Popular dohas | 84 curated selection, mostly outside GV/SGGS | **84 preserved** as clearly labeled non-canonical supplemental selection; not expanded |
| Pipeline | Hardcoded counts/hand-authored modules; broken parser; generated artifacts not reproducible | Deterministic extraction → reconciliation → migration → build → publish/audit |

---

## 2. Locked scope and default decisions

Defaults below keep existing routes/UI stable and avoid expanding scope. Any exception must be recorded at the relevant phase checkpoint.

| Decision | Default for Option A |
|---|---|
| **Work model** | Preserve existing grouped reader-works model (17 raag works, 59 ang works, etc.) and existing UIDs where possible. Add structured child `compositions[]` and accurate counts/order metadata inside works. |
| **Canonical order** | Reorder display using Granthavali TOC/metadata (`canonical_order`), not by rewriting stable UIDs. Preserve a legacy-UID alias map for any changed/removed work. |
| **Suho** | One full Suho pad under Pad Raag (17th raag in TOC order), reconstructed from the complete text on the Ramaini page (the Pad-Raag-Suho page is truncated). Remove the duplicate Ramaini #1 record. |
| **Ramainis** | 7 non-cumulative works: Granth Bavani + Satpadi, Badi Ashtapadi, Dupadi, Ashtapadi, Barahpadi, Chaupadi. |
| **SGGS saloks** | 243 canonical entries in source order. Mark saloks 212, 213, 220, 242 with author attribution and exclude them from "Kabir-authored" counts. Preserve the 2 appended extras as supplemental saloks labeled `Sakhi-Parishisht` / `SGGS appendix`, not part of canonical 243. |
| **Notes and variants** | `टिप्पणी`, `नोट`, `ख-प्रति` material and page/OCR artifacts are stored in structured `notes`/`variants` fields and excluded from verse lines, main counts, and gloss-coverage requirements. |
| **Parishisht publication** | Keep every PP/SP item in the canonical source + crosswalk. Do not duplicate matched compositions as separate reader works. Publish only reviewed unique items (parishisht-only pads/saloks) with explicit provenance. |
| **Popular dohas** | Keep all 84 records working; label as "Popular selection (curated, not complete/exhaustive)" and exclude from canonical counts. No new doha sourcing or expansion in Option A. |
| **Translations/glosses** | Preservation-first: migrate existing clean curated translations/glosses by normalized text + composition mapping. Author fresh content only for new/corrected compositions or genuinely missing lines. Never use placeholder/template generators. |
| **Sources** | Use cached HTML under `data/kabir/raw/html/` only. Do not scrape new sources unless a real source gap is found and the user approves it. |
| **Target counts** | Freeze exact final counts (including any unique PP additions and final manifest work total) at checkpoint 2.4 before content/build work. |

---

## 3. Canonical data architecture

New deterministic pipeline (legacy scripts remain untouched until Phase 6):

```text
data/kabir/raw/html/                         # immutable cached source HTML
data/kabir/canonical/raw/                    # generated extraction, one JSON per collection
  sggs_shabads.json
  sggs_saloks.json
  granthavali_pads.json
  granthavali_sakhis.json
  granthavali_ramainis.json
  pad_parishisht.json
  sakhi_parishisht.json
  popular_dohas.json
data/kabir/canonical/curated/                # source-of-truth glosses/translations/commentary
  shabads.json
  saloks.json
  pads.json
  sakhis.json
  ramainis.json
  parishisht.json
  popular_dohas.json
data/kabir/canonical/reconciliation.json     # crosswalk, matches, dispositions, frozen census
data/kabir/canonical/kabir_canonical.json    # generated joined canonical dataset (pre-publish)
data/kabir/canonical/legacy_uid_map.json     # old uid -> canonical uid / alias
scripts/kabir/canonical/                     # new pipeline package
  schema.py
  extract_sources.py
  reconcile.py
  migrate_curated.py
  build_canonical.py
  verify_canonical.py
  tests/
data/kabir/kabir_data.json                   # published (switched only in Phase 5)
data/kabir/kabir_data.js
data/kabir/kabir_manifest.js
content/kabir/*.md                           # regenerated published Markdown
```

Rules:
- Do not hand-edit generated files (`canonical/raw/*`, `reconciliation.json`, `kabir_canonical.json`, published JS/JSON/Markdown). Fix extraction/curation/reconciliation source, then regenerate.
- Every canonical work/composition carries `sources[]` provenance (`sggs_shabad`, `gv_pad`, `pad_parishisht`, etc.), `scope` (`canonical_core` / `parishisht_unique` / `supplemental_popular`), and stable IDs.
- Existing published files stay unchanged until the Phase 5 publish step; all intermediate stages are validated in `data/kabir/canonical/`.

---

## 4. Incremental execution plan

### Phase 0 — Foundation, baseline freeze, and test harness

- **0.1 — Create tracker and freeze baseline.**
  - Create `docs/KABIR_CANONICAL_TRACKER.md` with status legend, phase checklist, and session log.
  - Record baseline `git rev-parse HEAD`, SHA-256 hashes of `data/kabir/kabir_data.json`, `kabir_data.js`, `kabir_manifest.js`, all six `content/kabir/*.md`, and the current 562-record/readme claims.
  - Verify `git status --short` to identify unrelated working-tree files that must not be touched.
- **0.2 — Canonical schema and ID policy.**
  - Implement `scripts/kabir/canonical/schema.py` with constants/validators for works, compositions, provenance, notes, variants, attribution, scope, canonical order, legacy UID aliases.
  - Document UID/alias policy for grouped works; preserve existing UIDs and use semantic child composition IDs.
- **0.3 — Golden fixture tests.**
  - Add tests under `scripts/kabir/canonical/tests/` covering: unnumbered shabad #26; salok canonical 243 + 2 appended extras + `मः ३`/`महला ५` headings + 4 authored-salok attributions; Gauri #144 single danda; 4 Kha-prati pad notes; Suho duplication/truncation; non-cumulative Ramaini boundaries; TOC ordering; PP=221 / SP=192; 59 angs; 17 raags.
  - Tests must initially fail against legacy parser behavior/assert targets explicitly; no published data edits.
- **0.4 — Checkpoint 0 (final).**
  - Stop for user review of schema, tests, and baseline report.

**Exit:** baseline/tracker recorded; schema + fixtures committed to working tree; published data untouched.

---

### Phase 1 — Deterministic source extraction

Each step writes one canonical raw JSON collection + focused tests. Existing publish files must stay unchanged.

- **1.1 — SGGS shabads.**
  - Parse all 150 entries including unnumbered #26; preserve source order and end-marker metadata; exclude navigation/chrome.
  - Verify numbers 1–150 each once; #26 body ends `॥4॥2॥476॥`.
- **1.2 — SGGS saloks.**
  - Split source into canonical markers 1–243; retain heading/author metadata (`महला ५`, `मः ३`, 212/213 Nama/Tilocana, 220 Nanak/Mahalla 3, 242 Ravidas); isolate the 2 appended `सलोक कबीर` extras as `outside_canonical`; strip final source note.
  - Verify 243 canonical entries, 4 author labels, 2 extras, no text bleed between markers.
- **1.3 — Granthavali pads.**
  - Parse 17 raag pages in TOC order; extract 404 main pad compositions (403 numbered across 16 raags + Suho #1); isolate 4 Kha-prati extra-pad notes; handle Gauri #144 `।144॥`; reconstruct full Suho pad by cross-checking Ramaini page.
  - Verify per-raag ranges and total 404 main + 4 notes; no note text in main pad lines.
- **1.4 — Granthavali sakhis.**
  - Parse 59 ang pages in TOC order from HTML structure; separate main couplets from `टिप्पणी`/`नोट`/`ख-प्रति` notes and OCR/page artifacts; retain main numbers and couplet boundaries.
  - Freeze exact main-sakhi count per ang and total; verify against clean per-page numbering checks. 935 is not a target.
- **1.5 — Granthavali Ramainis.**
  - Parse 7 sections (Granth Bavani + 6 named) with exact start/end boundaries using DOM bounds, not sibling-to-EOF walks; exclude the Suho pad repeated at page top; verify no cumulative duplication and unique endings.
- **1.6 — Parishisht sources.**
  - Parse `Pad-Parishisht` 221 numbered pads and `Sakhi-Parishisht` 192 numbered sakhis/dohas; preserve source numbering/intro/notes separately.
- **1.7 — Popular dohas freeze.**
  - Extract/verify the 84 current popular dohas from source; mark scope `supplemental_popular`; do not expand.
- **1.8 — Extraction audit.**
  - Add `extract_sources.py` report with counts/checksum/determinism check; rerun to confirm no diff; scan for HTML/nav leakage and unbalanced markers.
- **1.9 — Checkpoint 1 (final).**
  - Stop for review of raw extraction counts, especially final sakhi count and pad/ramaini boundaries.

**Exit:** all eight canonical raw collections generated deterministically with passing tests; audit report recorded in tracker; published data untouched.

---

### Phase 2 — Reconciliation, deduplication, and frozen census

- **2.1 — Crosswalk SGGS ↔ Parishisht ↔ Granthavali.**
  - Implement `scripts/kabir/canonical/reconcile.py` using existing proven normalization (Devanagari consonant skeleton + n-gram prefilters + line-level `SequenceMatcher`).
  - Record scored links for: PP pads ↔ SGGS shabads/GV pads; SP entries ↔ SGGS saloks; SGGS shabads ↔ GV pad variants; author/title variants.
  - Verify known invariants: PP has 145/150 SGGS matches, SP 192 matches 192 SGGS salok entries (190 canonical + 2 extras), #136 has no GV/PP match, salok coverage 190 SP + 49 GV variants + 4 other-author.
- **2.2 — Classify the 76 PP-only pads.**
  - Compare against all GV pads, PP internal duplicates/variants, and SGGS/GV sakhis; produce per-item disposition: `linked:<canonical_id>`, `unique_candidate`, `duplicate_of`, or `exclude:<reason>`.
  - Require zero unexplained items; review ambiguous items manually and record decisions in `reconciliation.json` + tracker.
- **2.3 — Freeze census and reader mapping.**
  - Freeze exact counts: shabads (150), canonical saloks (243) + supplemental extras (2), GV pads (404 main + 4 notes) across 17 raags, GV sakhis (total/per-ang), Ramainis (7), PP (221: linked/unique/excluded), SP (192 linked), popular dohas (84 supplemental).
  - Decide reader grouping/IDs for approved unique PP items (existing raag work vs new grouped work/collection) and record resulting manifest work total + composition counts. Define what appears in each published volume/README claim.
- **2.4 — Checkpoint 2 (final).**
  - Stop for user approval of final census, PP unique additions, and manifest total before content migration.

**Exit:** approved `reconciliation.json`/census with arithmetic cross-checks and no unresolved dispositions.

---

### Phase 3 — Curated content migration and completion

Content source of truth lives in `data/kabir/canonical/curated/*.json`; published files still unchanged until Phase 5. Author new content in reviewed batches; no templates/placeholders.

- **3.1 — Legacy content migration map.**
  - Prefer git-committed baseline `data/kabir/kabir_data.json` as legacy snapshot. Build mapping from legacy works/compositions to canonical IDs by normalized line matching; output mapped/unmapped/changed report.
  - Verify all 562 legacy works are accounted for; no silent translation/gloss loss. Do not overwrite legacy data.
- **3.2 — Shabad content.**
  - Migrate curated translations/glosses for 149 existing shabads; author line-aligned Hindi + English glosses, translations, and commentary for missing #26; verify N-line alignment and zero placeholders.
- **3.3 — Salok content.**
  - Migrate 243 canonical saloks + 2 supplemental SP saloks, preserving existing clean content; add author attribution metadata for 212/213/220/242; verify line alignment and no duplicate extras in canonical sequence.
- **3.4 — Pad Raag content.**
  - Migrate curated per-line content into canonical compositions; separate note/variant lines out of verse coverage; restore TOC order metadata; complete full Suho pad lines/translations beyond the truncated 63-line source.
- **3.5 — Sakhi Ang content.**
  - Migrate curated content onto cleaned main couplets; remove note/variant/OCR lines from gloss coverage; verify every main couplet has valid hi/en glosses and translations, and note fields are intact.
- **3.6 — Ramaini content batch A.**
  - Author fresh line-aligned Hindi + English glosses, translations, and commentary for clean **Granth Bavani, Satpadi Ramaini, Badi Ashtapadi Ramaini** (legacy cumulative content is not migrated as verse).
- **3.7 — Ramaini content batch B.**
  - Author clean content for **Dupadi, Ashtapadi, Barahpadi, Chaupadi Ramainis**; verify all 7 works have correct boundaries and complete line coverage.
- **3.8 — Parishisht unique content (batched).**
  - Author fresh glosses/translations/commentary for approved unique PP items (and any newly exposed supplemental saloks lacking migrated content) in tracker-recorded batches of at most 10 compositions per step until complete. Matched duplicates need no new content.
- **3.9 — Popular dohas scope labeling.**
  - Preserve all 84 existing records/content; add/verify supplemental scope metadata; ensure they remain outside canonical counts.
- **3.10 — Staged content gap audit.**
  - Run content validation over joined canonical candidate: every main verse line has non-empty Hindi/English gloss + translation; line counts align; zero placeholders/circular glosses/Devanagari in English; notes/markers excluded as structural; no missing composition content.
  - Record/fix gaps in follow-up tracker steps before checkpoint.
- **3.11 — Checkpoint 3 (final).**
  - Stop for review of migrated content, newly authored translations, and staged gap audit.

**Exit:** all canonical works/compositions have complete, validated curated content in `canonical/curated/`; migration coverage report shows every legacy work accounted for.

---

### Phase 4 — Staged canonical build and parity checks

- **4.1 — Build joined canonical dataset.**
  - Implement `scripts/kabir/canonical/build_canonical.py` to join raw extraction + reconciliation + curated content + metadata into `data/kabir/canonical/kabir_canonical.json`.
  - Verify deterministic ordering, no duplicate UIDs, every composition has provenance, notes/variants/attribution/scope fields present.
- **4.2 — Stage web data and manifest.**
  - Rewrite/adapt `scripts/kabir/07_format_kabir_web_data.py` (or canonical publisher) to emit staged `kabir_data.json`, `kabir_data.js`, `kabir_manifest.js` under a staging directory from canonical JSON; assert exact JS/JSON parity, manifest/data UID parity, counts equal frozen census, genre labels/counts accurate.
- **4.3 — Stage Markdown volumes.**
  - Update `scripts/kabir/06_compile_kabir_markdown.py` to render staged content from canonical JSON: corrected volume titles/intros/counts, attribution footnotes, supplemental labels, and notes as footnotes. No stale 935/407 claims.
- **4.4 — Legacy UID compatibility check.**
  - Generate/validate `legacy_uid_map.json`; confirm every old published UID either resolves to a canonical work or has documented alias (notably removed duplicate Suho Ramaini → pad Suho); no broken anchors/links in staged Markdown.
- **4.5 — Checkpoint 4 (final).**
  - Stop for review of staged build diff, parity reports, and UID map before touching live files.

**Exit:** staged build passes canonical verification; live published files still unchanged.

---

### Phase 5 — Publish, site integration, and whole-site verification

- **5.1 — Publish Kabir data/manifest.**
  - Replace live `data/kabir/kabir_data.json`, `kabir_data.js`, `kabir_manifest.js` from canonical builder output.
  - Update `scripts/audit_all_translations.py` Kabir `expected_works`, structural handling if needed, and any counts in `scripts/verify_entire_archive.py`; run `python3 scripts/audit_all_translations.py --poet kabir --summary`.
- **5.2 — Publish content Markdown.**
  - Regenerate all Kabir Markdown volumes from canonical source; add any approved new volume/Parishisht section and README links; verify headings/anchors and counts match manifest/data.
- **5.3 — Update hardcoded site metadata.**
  - Update Kabir counts/labels in `data/hub_manifest.js`, `assets/js/app.js` (header comment, total, genre tabs, descriptions), `index.html` if Kabir totals appear, and `README.md` (remove unqualified 149/245/8/935/407 claims; state canonical counts, attributions, supplemental popular dohas, and scope).
  - Do not bundle unrelated working-tree modifications into Kabir edits.
- **5.4 — Whole-site verification.**
  - Run canonical verify + `python3 scripts/audit_all_translations.py --poet kabir --summary` + full `python3 scripts/audit_all_translations.py` + `python3 scripts/verify_entire_archive.py` + staged/content parity tests + `git diff --check`.
  - Update any project docs that cite the old whole-site total if manifest total changed.
- **5.5 — Checkpoint 5 (final).**
  - Stop for user review of published site data/content and audit results.

**Exit:** live site serves verified canonical Kabir core; every audit/parity check passes; all claims in README/hub/UI match manifest.

---

### Phase 6 — Legacy pipeline cleanup and final report

- **6.1 — Disable/replace dangerous legacy rebuilders.**
  - Convert `02_parse_kabir_raw.py`, `build_shabads_dataset.py`, `build_saloks_dataset.py`, `build_granthavali_dataset.py`, `04_build_kabir_translations.py`, `05_build_kabir_manifest.py`, `06_compile_kabir_markdown.py`, `07_format_kabir_web_data.py` into thin wrappers calling the canonical pipeline or clearly marked deprecation stubs; archive/remove unused hand-authored modules after migration is verified.
  - Keep one-off inspection scripts harmless; document canonical commands in tracker/README.
- **6.2 — Reproducibility check.**
  - Rerun extraction + reconciliation + build from clean canonical inputs and verify zero diff against published artifacts; run all tests/audits once more.
- **6.3 — Final report.**
  - Record final counts (SGGS 150 shabads; 243 canonical saloks + 4 attributions + 2 supplemental; 404 GV main pads + 4 Kha notes across 17 raags; clean main sakhi count; 7 Ramainis; 221 PP / 192 SP reconciliation; 84 labeled popular dohas), provenance decisions, and accepted exclusions in tracker.
- **6.4 — Final checkpoint (final).**
  - Stop for user acceptance.

**Exit:** reproducible canonical pipeline is the only rebuild path; legacy defects cannot regenerate bad data; final report complete.

---

## 5. Verification commands (reference)

```bash
python3 -m unittest discover -s scripts/kabir/canonical/tests -p 'test_*.py'
python3 -m scripts.kabir.canonical.extract_sources        # resets canonical/raw deterministically
python3 -m scripts.kabir.canonical.reconcile              # rebuilds reconciliation/census
python3 scripts/kabir/canonical/migrate_curated.py --check
python3 scripts/kabir/canonical/build_canonical.py
python3 scripts/kabir/canonical/verify_canonical.py
python3 scripts/audit_all_translations.py --poet kabir --summary
python3 scripts/audit_all_translations.py
python3 scripts/verify_entire_archive.py
git diff --check
```

Exact invocation paths will be finalized in 0.2; every step records its actual command and output summary in the tracker.

---

## 6. Definition of done (Option A)

- [ ] 150 SGGS shabads parsed/published including #26; full translations/glosses present.
- [ ] 243 canonical SGGS saloks in order with author metadata for 212/213/220/242; 2 appended extras preserved as clearly labeled supplemental SP saloks; no duplicates in canonical sequence.
- [ ] Granthavali pads: 17 raags in TOC order, 404 main compositions including complete Suho, 4 Kha-prati notes separated/excluded from main coverage.
- [ ] Granthavali sakhis: 59 angs in TOC order, clean main count frozen and verified, notes/variants separated.
- [ ] 7 clean Ramainis (Granth Bavani + 6 named), non-cumulative; duplicate Suho removed from Ramaini section.
- [ ] Pad-Parishisht 221 items and Sakhi-Parishisht 192 items reconciled with zero unexplained dispositions; matched items linked, not duplicated; approved unique items published with provenance.
- [ ] 84 popular dohas preserved and clearly labeled as supplemental, outside canonical counts/claims.
- [ ] Every canonical main verse line has valid Hindi/English gloss and translation; text alignment and JS/JSON/Markdown/manifest parity pass.
- [ ] README/hub/app/audit counts and descriptions match manifest; no stale 935/407/149/8/245 claims.
- [ ] Canonical pipeline is reproducible and legacy scripts cannot silently rebuild defective data.
- [ ] All changes documented in tracker; no commits/pushes made without explicit user request.

---

## 7. Out of scope (Option A)

- Bijak, Kabir Sagar, or other recensions not in the cached source set.
- Expanding the 84 popular dohas or popular pad selection.
- Claiming a universal "complete works" canon.
- Scraping new sources without explicit user approval.
