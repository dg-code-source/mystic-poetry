# New Poet Onboarding Plan (Reusable Playbook & Templates)

> **Purpose:** Fast, repeatable blueprint for adding any new Sufi, Bhakti, Sant, or classical mystic poet to the static archive — preserving existing poets untouched, enforcing copyright hygiene, and plugging in [GENERIC_LLM_OCR_PLAN.md](file:///root/code/mystic-poetry-kabir/docs/GENERIC_LLM_OCR_PLAN.md) cleanly whenever a poet comes from **Archive.org scans or user-provided local scanned PDFs**.
>
> **Reference implementation to clone:** `sant-namdev` (`scripts/namdev/`, `data/namdev/`, `content/namdev/` — `331` works, `2,465` lines, `0` defects).

---

## 1. End-to-End Architecture (Where LLM OCR Plugs In)

```mermaid
flowchart TD
    A["Phase 0: Intake & Baseline Freeze"] --> B["Phase 1: Skeleton, Schema, Provenance & .gitignore"]
    B --> C{"Phase 2: Witness Type"}
    C -->|"Clean Digital (API / Wikisource)"| D["Extract directly to data/poet/raw/*.json"]
    C -->|"Local Scanned PDF (No OCR)"| E["GENERIC_LLM_OCR_PLAN (Path A, Mode 1)"]
    C -->|"Archive.org / PDF + Tesseract OCR"| F["GENERIC_LLM_OCR_PLAN (Path A/B, Mode 3)"]
    E --> G["raw/*.json (immutable, PDF SHA-256)"]
    F --> H["raw/*.json (immutable) + Blind LLM OCR"]
    D --> I["Phase 4: Reconcile & Freeze census.json"]
    G --> J["Phase 3: Crop QA, repair_map.json & Unresolved"]
    H --> J
    J --> I
    I --> K["Phase 5: Style Spec, Lexicon & Fresh Curated Authoring"]
    K --> L["Phase 6: publish.py (manifest, data, Markdown editions)"]
    L --> M["Phase 7: Site Integration (hub, build_site_data, audits, llms, index)"]
    M --> N["Phase 8: Determinism, Regression Gates, Docs & Commit"]
```

**Core principle:** Everything downstream of Phase 3 (`census.json → curated/ → publish.py → data/site/ → audits`) is **identical** regardless of whether the original verse came from BaniDB, Wikisource, a local scanned PDF, or Archive.org.

---

## 2. What Information Is Needed Before Starting (Intake Sheet)

Collect these facts before creating any files for a new poet:

| # | Field | Required? | Example (`sant-namdev`) | Why it matters |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Public `poet_id` / route slug** | Yes | `sant-namdev` (`#/sant-namdev/...`) | Used in URLs, `hub_manifest.js`, `data/site/poets/<id>/`. |
| 2 | **Internal folder/UID short slug** | Yes | `namdev` (`namdev_padavali_1`) | Used in `data/<slug>/`, `scripts/<slug>/`, `content/<slug>/`, UIDs. |
| 3 | **Display name (Hindi + English) & era** | Yes | `संत नामदेव` / `Sant Namdev` (`1270–1350 ई.`) | Hub card, page titles, `llms.txt`. |
| 4 | **Tradition, region, emblem (unique), accent HSL** | Yes | `वारकरी...`, `ना`, `hsl(28, 86%, 52%)` | Avoid emblem collisions with existing poets (`ब, र, फ, मी, क, सा, ना`). |
| 5 | **Genres & Hindi labels** | Yes | `shabad` (`आदि ग्रंथ शब्द`), `abhang` (`अभंग`), `padavali` (`हिंदी पदावली`) | Route structure, manifests, Markdown volumes. |
| 6 | **Source witness list** (URL or local PDF path) | Yes | BaniDB v2, Marathi Wikisource, 1970 Gatha PDF/Archive.org | Locks provenance & selects digital vs. OCR Mode 1/2/3. |
| 7 | **Copyright & exclusion boundaries** | Yes | PD originals only; exclude footnotes, intros, Appendices A–C | Copyright firewall enforced from Day 1. |
| 8 | **Script / language / dialect notes** | Yes | Gurmukhi+Devanagari, Marathi, Braj/Rajasthani (`ष/ख`, `रांम`) | Preserves authentic spellings in OCR and glosses. |
| 9 | **Target scope** (full corpus vs. partial / phase 1) | Yes | `61` SGGS + `100` abhangs + `170` pads | Prevents silent scope creep; separates future appendices cleanly. |
| 10 | **Cross-source overlap expectations** | Helpful | SGGS hymns repeated inside *Padavali* | Decides reconciliation thresholds & `variant_of`/`duplicate_of` links. |
| 11 | **Existing OCR baseline?** (if PDF/scan) | If scan | `DjVu txt` (Mode 3) or `None` (Mode 1) | Picks the exact branch in `GENERIC_LLM_OCR_PLAN.md`. |
| 12 | **Page range, spread/rotation layout** (if PDF/scan) | If scan | pp. `805–872` (verse `807–872`), single-page upright | Needed for Phase 1 extraction & Phase 2 pilot batch. |

---

## 3. Repository Naming & Hygiene Conventions

```text
scripts/<slug>/
  __init__.py, state.py, schema.py, audit_guard.py
  parse_<genre>.py             # one deterministic extractor per witness
  visual_audit_<genre>.py      # clone from scripts/namdev/visual_audit_padavali.py (if scanned)
  apply_ocr_repairs.py         # clone from scripts/namdev/apply_ocr_repairs.py (if scanned)
  reconcile.py, build_census.py, publish.py, verify_<slug>.py
  logs/ (STATE.json, ANOMALIES.jsonl, REPO_AUDIT.md)
  tests/ (test_*.py + fixtures/*.json)

data/<slug>/
  provenance_manifest.json     # SHA-256 locks for every source witness
  repair_map.json              # deterministic OCR/metadata fixes (if scanned)
  lexicon.json                 # shared recurring terms & preferred glosses
  raw/<genre>.json             # IMMUTABLE source-extracted originals
  canonical/ (<genre>_repaired.json, reconciliation.json, census.json)
  curated/<genre>/<genre>_001_050.json   # freshly authored glosses/translations
  <slug>_manifest.js, <slug>_data.json, <slug>_data.js
  .cache/                      # GITIGNORED: PDFs, JPEGs, OCR batches, drafts, reports

content/<slug>/
  <Poet>_<Genre>_Trilingual.md
```

---

## 4. Standard 9-Phase Onboarding Workflow

> **Shortcut:** Instead of writing boilerplate from scratch, copy the reusable stdlib modules from `scripts/namdev/` (`state.py`, `audit_guard.py`, `schema.py`, `apply_ocr_repairs.py`, `visual_audit_padavali.py`, `publish.py`) and adapt poet constants/paths.

### Phase 0 — Intake, Baseline Freeze & Hygiene
- Complete the **Intake Sheet** (§2).
- Add `data/<slug>/.cache/` and `scripts/<slug>/.cache/` rules to `.gitignore` (plus `*.pdf`, `*.djvu`, `*_djvu.txt`, `*.jpg`, `*.png`, `*.webp`, `*.sqlite*` scoped under `data/<slug>/`).
- Record current baseline SHA-256 hashes & counts of existing poets/stotras (`build_site_data.py --check`, `verify_site_structure.py`).
- **Exit gate:** `0` forbidden tracked artifacts; intake approved; baseline recorded.

### Phase 1 — Pipeline Skeleton, Schema & Provenance
- Create `scripts/<slug>/logs/{STATE.json,ANOMALIES.jsonl,REPO_AUDIT.md}`.
- Write `data/<slug>/provenance_manifest.json` using **Template B** (§5). Lock local PDFs with `sha256sum` inside `data/<slug>/.cache/`.
- Define UID grammar (`<short>_<genre>_<n>`), allowed genres, scopes (`canonical_core` + optional `supplemental_*`), and golden unit-test fixtures under `scripts/<slug>/tests/fixtures/`.
- **Exit gate:** `state.py --validate`, `audit_guard.py --hygiene --provenance`, and skeleton unit tests PASS.

### Phase 2 — Witness Acquisition & Extraction *(LLM OCR Entry Point)*
Route each genre through its best witness path:
- **Digital witness (BaniDB / Wikisource / typed PD text):** Fetch into `.cache/`, lock SHA-256, strip platform chrome/templates/modern translations, parse directly to `data/<slug>/raw/<genre>.json`.
- **User-provided local scanned PDF (no existing OCR):** Follow **[GENERIC_LLM_OCR_PLAN.md](file:///root/code/mystic-poetry-kabir/docs/GENERIC_LLM_OCR_PLAN.md) Path A, Mode 1** — verify offset/spreads/rotation → extract `150–300` DPI page images (`pdftoppm` / `PyMuPDF`) → 6-page pilot → blind OCR waves (2–3 concurrent subagents) → merge & validate contiguous pages/headers → structure into immutable `raw/<genre>.json`.
- **Archive.org scan or local PDF *with* existing Tesseract OCR:** Follow **[GENERIC_LLM_OCR_PLAN.md](file:///root/code/mystic-poetry-kabir/docs/GENERIC_LLM_OCR_PLAN.md) Path A or B, Mode 3** — parse Tesseract into immutable `raw/<genre>.json` **and** run strict blind LLM OCR in parallel waves against the actual scans.
- **Exit gate:** Every `raw/*.json` matches locked `source_sha256`, passes schema validation, has zero authored/editorial fields, and passes `parse_<genre>.py --check`.

### Phase 3 — Visual OCR Audit & `repair_map.json` *(For Scanned Witnesses)*
Follow **Phases 5–6 of [GENERIC_LLM_OCR_PLAN.md](file:///root/code/mystic-poetry-kabir/docs/GENERIC_LLM_OCR_PLAN.md)**:
- **Mode 3:** Run `visual_audit_<genre>.py --diff` → inspect category counts (`matra`, `consonant`, `vowel_length`, `word_or_garble`, `nasal_dot_diff`, `nukta_only`, `page_ref`) → crop-verify `2×–4×` zoomed samples, all `unresolved_readings`, and all major garbles → write deterministic `data/<slug>/repair_map.json` (**Template D**), keeping `nasal_dot_diff` / `nukta_only` / `[?]` conservative.
- **Mode 1:** Run an independent **10% random second blind pass** + 100% crop check on every `[?]` spot → log confirmed print typos / damaged patches in `unresolved_readings` (never put literal `[?]` into published `lines`).
- Run `apply_ocr_repairs.py` → `data/<slug>/canonical/<genre>_repaired.json`.
- **Exit gate:** `apply_ocr_repairs.py --check` PASS; `0` over-repairs; `0` line-count / `page_ref` / matra / consonant / vowel-length diffs remaining.

### Phase 4 — Cross-Source Reconciliation & Frozen `census.json`
- Run `reconcile.py` comparing every raw/repaired record across all witnesses for the poet (Jaccard + overlap + manual override table).
- Assign every source record **exactly one** disposition: `unique`, `variant_of`, `duplicate_of`, `linked_cross_source`, or `excluded`.
- Run `build_census.py` to freeze:
  - `canonical_order` (`1..N`), stable UIDs, route uniqueness `(genre, id)`,
  - shard plan (if >~150–200 works or total data >~1.5 MB; flat otherwise),
  - exact arithmetic reconciliation (`unique + duplicate + variant + excluded == total_source_records`).
- **Exit gate:** `reconcile.py --check` and `build_census.py --check` PASS; **zero** silent drops.

### Phase 5 — Style Spec, Lexicon & Fresh Curated Authoring
- Write `docs/<POET>_STYLE_SPEC.md` (register, transliteration convention, gloss separator `·` or `,`, note kinds, Hindi/English tone).
- Seed `data/<slug>/lexicon.json` for recurring poet-specific vocabulary.
- Author `data/<slug>/curated/<genre>/<genre>_<start>_<end>.json` (**Template E**) in manageable waves (`20–50` works per wave; use **Template H** for subagent authoring!).
  - Lock `lines`, `first_line`, `source_sha256` directly from `census.json` + repaired/raw witness.
  - All glosses, line translations, poetic translations, commentary, themes, and tags must be `content_origin: "authored_fresh"` — **zero** copied modern translations, **zero** placeholders, **zero** circular glosses, **zero** Devanagari in English fields.
- **Exit gate:** `verify_<slug>.py --validate-curated data/<slug>/curated/ --require-full-census` PASS.

### Phase 6 — Deterministic Publisher (`publish.py`)
- Join `census.json` + `curated/**/*.json` to atomically write:
  - `data/<slug>/<slug>_manifest.js`
  - `data/<slug>/<slug>_data.json` & `data/<slug>/<slug>_data.js` (exact parity)
  - `content/<slug>/<Poet>_<Genre>_Trilingual.md`
- **Exit gate:** `publish.py --check` PASS; 2× rebuild byte-identical.

### Phase 7 — Exact Site Integration Checklist (Repo Touchpoints)
Update these exact files (verified against current repo structure):
1. [data/hub_manifest.js](file:///root/code/mystic-poetry-kabir/data/hub_manifest.js) — increment `total_compositions`; append poet card (**Template F**); remove from `future_poets` if listed.
2. [scripts/site/build_site_data.py](file:///root/code/mystic-poetry-kabir/scripts/site/build_site_data.py) — add expected work count, poet metadata entry, loader branch (flat or sharded — mirror `sant-namdev` for sharded), search path, and any new `SCOPE_LABELS`.
3. [scripts/site/verify_site_structure.py](file:///root/code/mystic-poetry-kabir/scripts/site/verify_site_structure.py) — add expected work count; add to `SHARDED_POETS` if sharded.
4. [scripts/audit_all_translations.py](file:///root/code/mystic-poetry-kabir/scripts/audit_all_translations.py) — register poet paths & aliases (`<slug>`, `<poet_id>`).
5. [index.html](file:///root/code/mystic-poetry-kabir/index.html) — add poet nav link with exact work count; bump `?v=<YYYYMMDD>-<slug>1` cache-buster on `catalog.js` and `app.js`.
6. [llms.txt](file:///root/code/mystic-poetry-kabir/llms.txt) — add `content/<slug>/*.md` links, manifest/search index links, and updated poet/work totals.
7. `assets/js/app.js` — already shard-aware (no edits needed unless adding a brand-new layout feature; still run `node --check`).
- **Exit gate:** `python3 scripts/site/build_site_data.py` PASS; existing poets + stotras remain **byte-identical**.

### Phase 8 — Final Verification, Docs & Release Commit
Run the full gate suite:
```bash
python3 scripts/<slug>/publish.py --check
python3 scripts/site/build_site_data.py --check
python3 -m unittest discover -s scripts/<slug>/tests
python3 scripts/audit_all_translations.py --strict
python3 scripts/site/verify_site_structure.py
python3 scripts/<slug>/verify_<slug>.py --hygiene --strict
node --check assets/js/app.js
git diff --check
```
Write `docs/<POET>_AUDIT_REPORT.md`, update `README.md` / `AGENTS.md` counts, verify `0` forbidden tracked artifacts, then commit and push.

---

## 5. Ready-to-Use Templates

### Template A — New-Poet Intake Card (`docs/<POET>_INTAKE.md`)
```markdown
- **Public ID / Slug:** `<poet-id>` (`#/<poet-id>/`) | Internal slug: `<slug>`
- **Name (HI / EN):** `<हिंदी नाम>` / `<English Name>` (`<era>`)
- **Tradition / Region:** `<tradition>` | `<region>`
- **Emblem / Color:** `<unique 1–2 chars>` | `hsl(<H>, <S>%, <L>%)`
- **Genres:** `<genre_1>` (`<हिंदी लेबल>`), `<genre_2>` (`<हिंदी लेबल>`)
- **Witness 1:** Digital / Archive.org / Local PDF — `<URL or .cache path>` — `<scope>` — `<Mode 1/2/3>`
- **Witness 2:** ...
- **Layout (if PDF):** single | 2-up spread | rotated | pp. `<start–end>` (verse `<v_start–v_end>`)
- **Copyright Exclusions:** Modern footnotes, intros, translations, commentaries, other-author appendices
- **Script/Dialect Notes:** `<pairs & forms to preserve verbatim>`
- **Target Scope & Sharding:** `<estimated works>` — `flat` (<150 works) | `sharded` (>=150 works)
```

### Template B — `data/<slug>/provenance_manifest.json` Entry
```json
{
  "id": "<slug>_<source_short>_locked",
  "source_family": "<source_family>",
  "role": "primary_verse_witness",
  "source_type": "local_pdf",
  "source_url": null,
  "local_cache_path": "data/<slug>/.cache/<source>.pdf",
  "edition": "<Title, Publisher, Year>",
  "pages_used": "printed pp. <start>-<end> (PDF pp. <p1>-<p2>)",
  "bytes": 0,
  "sha256": "<64-hex sha256sum>",
  "copyright_basis": "Public-domain original verse only; modern editorial matter excluded.",
  "excluded_sections": ["introduction", "footnotes", "commentary", "appendices"],
  "lock_status": "locked",
  "ephemeral": false
}
```
*(For Archive.org sources, set `"source_type": "archive_org"` and populate `"source_url": "https://archive.org/details/<item_id>"` plus `"sha1"` if listed.)*

### Template C — Immutable `raw/<genre>.json` Record
```json
{
  "uid": "<short>_<genre>_1",
  "id": 1,
  "genre": "<genre>",
  "source_family": "<source_family>",
  "scope": "canonical_core",
  "source_ref": "<Edition p. N [src_num]>",
  "source_sha256": "<64-hex locked sha256>",
  "content_origin": "source_extracted",
  "source_number": 1,
  "raga": null,
  "page_ref": "<Edition> p. N",
  "refrain": "<first line verbatim>",
  "lines": ["<line 1 verbatim>", "<line 2 verbatim>"],
  "sources": [{ "collection": "<source_family>", "ref": "<Edition p. N [src_num]>" }],
  "attribution": null,
  "notes": [],
  "variants": []
}
```

### Template D — `data/<slug>/repair_map.json` Skeleton
```json
{
  "schema_version": 1,
  "poet_id": "<poet-id>",
  "source_family": "<source_family>",
  "provenance_id": "<provenance_id>",
  "source_sha256": "<64-hex locked sha256>",
  "notes": ["Deterministic repair rules derived from blind visual OCR audit."],
  "header_rules": [],
  "line_delete_rules": [],
  "targeted_line_rules": [
    {
      "rule_id": "OCR-VIS-0001",
      "source_family": "<source_family>",
      "source_sha256": "<64-hex locked sha256>",
      "uid": "<short>_<genre>_1",
      "line_index": 0,
      "page_ref": "<Edition> p. N",
      "line_ref": "<short>_<genre>_1[0]",
      "old": "<exact post-base raw line>",
      "new": "<verified printed line>",
      "reason": "Verified against zoomed scan crop.",
      "deterministic": true
    }
  ],
  "global_literal_rules": [],
  "page_ref_rules": [],
  "unresolved_readings": [
    {
      "uid": "<short>_<genre>_<k>",
      "line_index": 0,
      "token": "<raw token>",
      "reason": "Genuine physical print damage / verbatim print typo confirmed on scan crop.",
      "source_ref": "<Edition> p. N [<src_num>]"
    }
  ]
}
```

### Template E — Fresh `curated/<genre>/<genre>_001_050.json` Work
```json
{
  "uid": "<short>_<genre>_1",
  "id": 1,
  "poet": "<poet-id>",
  "poet_name": "<हिंदी नाम>",
  "genre": "<genre>",
  "genre_label": "<हिंदी लेबल>",
  "scope": "canonical_core",
  "canonical_order": 1,
  "group_id": "<group-slug>",
  "group_label": "<समूह लेबल>",
  "group_order": 1,
  "source_family": "<source_family>",
  "source_record_id": "<raw uid>",
  "source_ref": "<Edition p. N [src_num]>",
  "source_sha256": "<64-hex locked sha256>",
  "sources": [{ "collection": "<source_family>", "ref": "<Edition p. N [src_num]>" }],
  "attribution": null,
  "lines": ["<EXACT locked line 1>", "<EXACT locked line 2>"],
  "notes": [],
  "variants": [],
  "content_origin": "authored_fresh",
  "first_line": "<EXACT locked line 1>",
  "title": "<हिंदी लेबल> 1: <opening phrase>",
  "theme": "<concise Hindi theme>",
  "theme_en": "<unique English title/theme>",
  "hindi_gloss": ["शब्द (अर्थ) · शब्द (अर्थ)", "..."],
  "english_gloss": ["shabd (meaning) · shabd (meaning)", "..."],
  "hindi_line_translations": ["<line 1 Hindi translation>", "..."],
  "english_line_translations": ["<line 1 English translation>", "..."],
  "hindi_translation": "<full poetic Hindi rendering>",
  "translation_hindi": "<same as hindi_translation>",
  "english_translation": "<full poetic English rendering>",
  "translation_english": "<same as english_translation>",
  "commentary": "<fresh Hindi analytical commentary (>= 45 chars)>",
  "tags": ["<tag1>", "<tag2>"]
}
```

### Template F — `data/hub_manifest.js` Poet Card
```javascript
{
  id: "<poet-id>",
  name: "<हिंदी नाम>",
  name_en: "<English Name>",
  era: "<years ई.>",
  tradition: "<हिंदी परंपरा (English Tradition)>",
  region: "<क्षेत्र (Region)>",
  total_works: 0,
  emblem: "<unique 1-2 chars>",
  color: "hsl(<H>, <S>%, <L>%)",
  accent: "hsla(<H>, <S>%, <L>%, 0.15)",
  quote: "<verified original line>",
  quote_en: "<fresh English translation>",
  quote_source: "<Genre N (ref)>",
  description: "<2-sentence Hindi summary with exact verified work/line counts>",
  genres: [
    { id: "<genre_1>", label: "<हिंदी लेबल>", count: 0, desc: "<verified count + witness note>" }
  ]
}
```

### Template G — Tracking Records (`STATE.json` & `ANOMALIES.jsonl`)
- **`STATE.json`:** Track `schema_version`, `poet_id`, `current_phase`, `current_step`, `status` (`pending | in_progress | done | blocked`), `completed_steps[]`, `last_gate_exit_code`, `next_action`.
- **`ANOMALIES.jsonl` (one JSON object per line):**
  ```json
  {"id":"ANOM-2.1-001","step":"2.1","severity":"info","status":"accepted","category":"source_gap","summary":"<concise description>","resolution":"<policy or deferral>"}
  ```

### Template H — Curated Authoring Wave Prompt Skeleton
```text
Author freshly curated Hindi & English glosses, line translations, poetic
translations, themes, tags, and commentary for <Poet> <genre> works <A>–<B>.

INPUT: data/<slug>/.cache/wave_drafts/src_<A>_<B>.json (locked source fields)
       docs/<POET>_STYLE_SPEC.md, data/<slug>/lexicon.json
OUTPUT: data/<slug>/curated/<genre>/<genre>_<A>_<B>.json

RULES:
- Copy uid, id, lines, first_line, source_ref, source_sha256, notes, variants
  BYTE-FOR-BYTE from locked input — NEVER alter original verse text.
- Set content_origin="authored_fresh". Do NOT copy modern translations or notes.
- Match hindi_gloss, english_gloss, hindi_line_translations, english_line_translations
  lengths EXACTLY to len(lines).
- NO placeholders, NO [?], NO circular glosses ("word (word)"), NO Devanagari
  in English fields, NO duplicate theme_en / translations across works.
- Run: python3 scripts/<slug>/verify_<slug>.py --validate-curated <OUTPUT>
```

---

## 6. Fast Decision Rules

- **Flat vs. sharded site data:** Keep flat (`manifest.json` + single search file, like Kabir/Bulleh/Ravidas) for small corpora (`< ~150` works / `< ~1.5 MB`). Use sharded (copy `sant-namdev` + `docs/NAMDEV_SHARDING_CONTRACT.md`) for larger corpora (`>= ~150` works or multi-genre growth).
- **One phase per turn / checkpoint:** Pause for user review after Phase 0 (intake/copyright), Phase 3 (visual OCR audit report before editing tracked files), Phase 4 (frozen `census.json`), and Phase 8 (final release).
- **Always clone, don't reinvent:** Copy `scripts/namdev/` utilities instead of hand-coding new validators or atomic-write logic.
- **Never commit transient artifacts:** Keep PDFs, JPEGs, OCR batch text files, PIL crop PNGs, and draft-builder scripts inside gitignored `data/<slug>/.cache/`.
