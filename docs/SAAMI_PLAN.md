# Plan: Full Authenticated *Saami Ja Sloka* Corpus (6th Canonical Poet)

**Status:** Phase `0–4.8` **COMPLETE & LIVE** (`25/29` pre-Phase 5) — 50 pilot slokas carry dual-layer literal + Kabir-style poetic HI/EN translations; Phase 5 batch queue ready at `5.1`
**Tracker:** [`docs/SAAMI_TRACKER.md`](SAAMI_TRACKER.md)
**Subject:** Saami / Swami — **Bhai Chainrai Bachomal Lund** (1743–1850, Shikarpur, Sindh), disciple of Swami Meghraj
**Corpus target:** Full authenticated canon (~2,100 traditional Vedantic slokas), delivered in audit-gated batches starting with a **50-sloka pilot**

---

## 1. Confirmed Design Decisions

| Area | Decision |
|---|---|
| **Architecture & UX** | Full **6th-poet integration into the Grand Heritage Hub** (`index.html` + `assets/js/app.js`), mirroring Kabir and Bulleh Shah. Uses the flat record schema (`lines`, `hindi_gloss`, `english_gloss`, `hindi_translation`, `english_translation`, `hindi_line_translations`, `english_line_translations`, `commentary`) to inherit inline word-by-word gloss cards, `buildLineTranslations`, and the click-to-define `showWordPopover` overlay (original Devanagari word + Roman transliteration + Hindi + English + poet frequency + line-meaning fallback). |
| **Entry Granularity** | **Thematic chapters / *angs*** (~20–30 chapters holding the ~2,100 slokas), matching Kabir's Granthavali *Sakhi Angs* pattern (`kabir_sakhi_1`, etc.) so the sidebar stays fast, browsable, and coherent. Within each chapter, individual slokas are delimited by `— [श्लोक N]` marker rows (structural rows excluded from missing-gloss checks, matching Kabir). |
| **Output Script** | **Devanagari only** in published JS, JSON, Markdown, and UI. No Perso-Arabic Sindhi text is displayed anywhere in the site. |
| **Implosive Convention** | **Standard Unicode 5.0 Sindhi Devanagari single-codepoint implosives:** **`ॻ`** (U+097B, *gga*), **`ॼ`** (U+097C, *jja*), **`ॾ`** (U+097E, *ddda*), **`ॿ`** (U+097F, *bba*), plus standard Devanagari nukta consonants (`क़ ख़ ग़ ज़ फ़ ड़ ढ़`). All codepoints stay inside `\u0900–\u097F`. In `assets/js/app.js` search normalization only (`looseWordKey` / search index), fold `ॻ→ग`, `ॼ→ज`, `ॾ→ड`, `ॿ→ब` so plain Hindi keyboard queries match authentic Sindhi spellings. |
| **Gloss Style** | **Crisp Sindhi-to-Hindi/English root meanings with short grammar/idiom hints only where non-obvious** (e.g., `ॿिओ (दूसरा/अन्य)`, `थिओ (हुआ; होना का भूतकाल)`). Zero placeholders, zero circular definitions, zero Devanagari in English glosses/translations/Roman fields. |
| **Data Loading** | **Lazy-load `data/saami/saami_data.js`** only when the user navigates to `#/saami/` (keep the existing 5 poets eager-loaded and untouched for now). `data/saami/saami_manifest.js` stays lightweight and eagerly loaded so Hub search, counts, and sidebar metadata work immediately. |
| **Milestones & Pacing** | Start with a **50-sloka verified pilot** end-to-end (pipeline + Hub integration + lazy loader + strict audit gate). After checkpoint review, expand in **100–200 sloka batches** toward ~2,100. |
| **Workflow & Tracking** | Track progress in `docs/SAAMI_TRACKER.md` following the **one-checklist-step-per-turn** checkpoint discipline from `AGENTS.md` (stop at every phase checkpoint for review; never commit or push unless requested). |
| **Four Pasted User Slokas** | **Do not ingest unverified/mixed-script text.** During initial check, all 4 pasted snippets contained Perso-Arabic characters (`ٻ`, `ڍ`, `ڏ`) embedded inside Devanagari, and #2 (*Kasturi Kundali*) is a Kabir doha paraphrase. Each snippet will be logged in `docs/SAAMI_TRACKER.md` and included **only** if confirmed verbatim in a primary edition; otherwise replaced with authentic *Sami Ja Sloka* verses on the same themes. |

---

## 2. Authenticated Primary Sources

The classical Sindhi verses of Saami (1743–1850) are public domain. Modern copyrighted prose translations must **not** be copied verbatim; all Hindi/English glosses, line translations, and commentary are authored freshly while cross-checking meanings against scholarly references.

| Role | Source | Script | Reference / URL | Status (`0.1`) |
|---|---|---|---|---|
| **Primary Base Witness (Priority 1)** | *ساميءَ جا سلوڪ (Saamia ja Salook)*, ed. **B.H. Nagrani** (1978, Sindhi Writers' Co-operative Society) | Perso-Arabic Sindhi (Naskh) | `https://archive.org/details/san_0570` | **Reachable** (PDF + readable body `DjVuTXT` OCR `714 KB`) |
| **Secondary Print Witness (Priority 2)** | *Sami Ja Choond Salook* (1953; orig. comp. **Diwan Kauromal Chandanmal Khilnani**; notes by Wadhu Mal Mulchand) | Perso-Arabic Sindhi | `https://archive.org/details/samijachoondsalook` | **Reachable** (lowercase ID; PDF image proofing, noisy OCR) |
| **Devanagari Orthography Cross-Check (Priority 3)** | *सिंधी महाकवि सामी के श्लोक*, **Dr. Lakshman Parasram Hardwani** (2015, 131 pp., `CC BY-NC 4.0`) | Devanagari + Hindi | `https://archive.org/details/dli.language.0214` | **Reachable** (`11.87 MB` `Text PDF`; no Archive OCR XML) |
| **External Fallback Witness (Priority 4)** | *ساميءَ جا سلوڪ* (3 vols + *Sami Lughat*, arranged by Gul Muhammad Tunio / intro Shaikh Ayaz), **Sindhi Adabi Board** | Perso-Arabic Sindhi | `sindhiadabiboard.org/catalogue/shaikh_ayaz/Book17` | **Unreachable** (`TimeoutError` on 6 probes `2026-12-23`) |

> **Provenance & storage hygiene (`0.2`):** Machine-readable precedence rules, copyright boundaries, and SHA-256 artifact tracking live in [`data/saami/raw/provenance_manifest.json`](../data/saami/raw/provenance_manifest.json). Large downloaded PDF/hOCR/chOCR binaries (11–25 MB each) must stay out of git (use gitignored cache/scratch paths and record SHA-256 digests in the manifest).

> **Internal transliteration note:** Even though zero Arabic text is published on the site, ingesting from Perso-Arabic Sindhi witnesses requires a deterministic, unit-tested private transliterator (`scripts/saami/translit_sd_to_dev.py`) plus short-vowel disambiguation verified against PDF page images and Hardwani (`dli.language.0214`). Any archived raw source excerpts/caches stay strictly outside published JS, JSON, Markdown, and UI files.

---

## 3. Target Data Schema & Repository Layout

### Record Schema (per thematic chapter / *ang*)

Matches `data/kabir/kabir_data.js` (`kabir_sakhi_*` flat schema):

```json
{
  "uid": "saami_ang_01",
  "poet": "saami",
  "poet_name": "संत सामी (भाई चैनराई)",
  "genre": "maya",
  "genre_label": "माया",
  "id": 1,
  "title": "माया प्रकरण 1: अण हूंदी बाज़ी...",
  "theme": "माया और अद्वैत बोध",
  "theme_en": "Maya and Non-Dual Insight",
  "first_line": "<first Devanagari line>",
  "source_ref": "SAB Book17, Vol 1, <section>, slokas 1–N | cross-checked: <alt>",
  "lines": [
    "<pure Devanagari line 1>",
    "<pure Devanagari line 2>",
    "— [श्लोक 1]",
    "<pure Devanagari line 3>"
  ],
  "hindi_gloss": [
    "शब्द (अर्थ) ...",
    "शब्द (अर्थ) ...",
    "",
    "..."
  ],
  "english_gloss": [
    "roman (english meaning) ...",
    "roman (english meaning) ...",
    "",
    "..."
  ],
  "hindi_translation": "<line-aligned Hindi translation>",
  "english_translation": "<line-aligned English translation, 0 Devanagari>",
  "hindi_line_translations": ["...", "...", "", "..."],
  "english_line_translations": ["...", "...", "", "..."],
  "commentary": "### दार्शनिक एवं आध्यात्मिक विश्लेषण\n...",
  "tags": ["advaita", "maya", "vedanta"]
}
```

### Planned Files & Directories

- `docs/SAAMI_PLAN.md` — this plan
- `docs/SAAMI_TRACKER.md` — persistent batch tracker & session log
- `data/saami/`:
  - `raw/` — archived source metadata, witness notes, SHA-256 provenance manifest
  - `saami_lexicon.json` — vetted Sindhi→Hindi/English/Roman lexicon
  - `gloss_repair_map.json` — explicit overrides for context-sensitive homographs/idioms
  - `saami_manifest.js` — lightweight eager-loaded chapter catalog (titles, themes, sloka counts, search keywords)
  - `saami_data.js` / `saami_data.json` — lazy-loaded canonical chapter dataset (exact JS = JSON parity)
- `content/saami/` — thematic trilingual Markdown editions (`Saami_<Section>_Trilingual.md`)
- `scripts/saami/`:
  - `translit_sd_to_dev.py` & `test_translit.py`
  - `01_ingest_sources.py`
  - `02_build_census_and_sections.py`
  - `03_build_saami_lexicon.py`
  - `04_build_saami_translations.py`
  - `05_build_saami_manifest.py`
  - `06_compile_saami_markdown.py`
  - `07_format_saami_web_data.py`
  - `verify_saami.py` (delegates to shared `scripts/audit_all_translations.py --poet saami` plus Saami-specific Unicode/Arabic-leakage checks)
- Shared integration touchpoints (Phase 4 only, after pilot batch is verified):
  - `data/hub_manifest.js`
  - `index.html` (Saami Hub card + footer link + `saami_manifest.js` script tag; **no** eager `saami_data.js` tag)
  - `assets/js/app.js` (register `saami`, dynamic lazy-loader for `saami_data.js` with loading/error states, implosive folding in search/loose matching)
  - `assets/css/style.css` (only if `ॻ ॼ ॾ ॿ` font fallback needs refinement)
  - `scripts/audit_all_translations.py` (add `saami` poet entry, register `— [श्लोक N]` structural rows, update canonical total count)
  - `README.md` & `AGENTS.md` (updated totals once Saami ships live in Phase 4 / Phase 6)

---

## 4. Phased Execution Roadmap

### Phase 0 — Source Access Check, Precedence & Provenance
- **0.1** Probe accessibility of the four primary/secondary sources (`Book17` HTML/images, `samijachoondsalook`, `san_0570`, `dli.language.0214`); document which have clean text/HTML vs scanned OCR/images, respecting all access rules and robots/rate limits.
- **0.2** Lock source-precedence & copyright-hygiene policy (public-domain Sindhi verse text only; original glosses/translations/commentary; SHA-256 provenance manifest in `data/saami/raw/`).
- **0.3** Record formal authenticity disposition table for the 4 pasted user snippets.
- **0.4** Phase 0 checkpoint — stop for user review before building ingestion/transliteration tooling.

### Phase 1 — Deterministic Transliterator & Raw Extraction
- **1.1** Build `scripts/saami/translit_sd_to_dev.py` mapping all 52 Perso-Arabic Sindhi letters (incl. implosives `ٻ→ॿ`, `ڏ→ॾ`, `ڄ→ॼ`, `ڳ→ॻ`, retroflexes `ٽ ٺ ڊ ڍ ڻ ڙ`, nasals `ڱ ڃ`) to NFC Devanagari + scholarly Roman transliteration.
- **1.2** Build `scripts/saami/test_translit.py` with 30+ gold test pairs cross-checked against Hardwani (`dli.language.0214`) and standard Sindhi orthography; enforce `0` Arabic codepoints (`\u0600–\u06FF`) in Devanagari outputs.
- **1.3** Extract/transcribe the first verified raw thematic pool (starting with pilot themes + census inventory from primary witness) with exact `source_ref` metadata and flag any missing short-vowel ambiguities.
- **1.4** Phase 1 checkpoint — verify transliterator tests and sample raw records; stop for user review.

### Phase 2 — Canonical Census, Dedup & Thematic Chapter Taxonomy
- **2.1** Deduplicate near-identical slokas across witnesses; preserve variant notes in source metadata rather than duplicate entries.
- **2.2** Finalize the **20–30 thematic chapters (*angs*)** taxonomy (aligned with traditional *Sami Ja Sloka* headings such as *Ishwar Mahima*, *Maya*, *Avidya/Agyan*, *Atma/Brahm*, *Sadguru*, *Satsang*, *Vairagya*, *Prem/Bhakti*, *Chetavni/Niti*) and reconcile total sloka count against the traditional ~2,100 figure.
- **2.3** Phase 2 checkpoint — confirm final chapter plan and sloka census; stop for user review.

### Phase 3 — Sindhi Lexicon & Gloss Pipeline
- **3.1** Generate frequency-sorted word inventory over ingested raw verses.
- **3.2** Build `data/saami/saami_lexicon.json` seeded from *Sami Lughat* meanings (freshly written in Hindi/English), vetted shared Sant/Sufi/Vedantic terms from existing repo lexicons, and a Sindhi morphology/postposition table (`जो/जी/जा/जे`, `खे`, `मां`, `में`, `थी/थिओ/थिया`, `आहे/आ`, `न/नाहिं`, `पाण`, `पाणेही`).
- **3.3** Build `scripts/saami/saami_gloss_engine.py` + `gloss_repair_map.json` generating aligned `hindi_gloss` (`शब्द (हिन्दी अर्थ)`) and `english_gloss` (`roman (english meaning)`) strings with strict validation (`0` placeholders, `0` circular defs, `0` Devanagari in English, `0` Arabic in Devanagari).
- **3.4** Phase 3 checkpoint — review sample gloss output & lexicon coverage; stop for user review.

### Phase 4 — 50-Sloka Pilot Batch & End-to-End Hub Integration
- **4.1** Author/verify **pilot batch 1 (50 canonical slokas)** grouped into initial thematic chapters (covering *Maya*, *Atma/Advaita*, *Sadguru*, *Vairagya*, *Prem*) with complete glosses, explicit line-level Hindi/English translations, poetic translations, and scholarly commentary.
- **4.2** Build manifest, JS/JSON web data, and Markdown generators (`05_build_saami_manifest.py`, `06_compile_saami_markdown.py`, `07_format_saami_web_data.py`).
- **4.3** Wire `saami` into `hub_manifest.js`, `index.html`, and `assets/js/app.js` with **lazy-loading** of `data/saami/saami_data.js` on route `#/saami/` (loading indicator, error/retry UI, no impact on initial load for the other 5 poets) plus implosive folding (`ॻ→ग`, `ॼ→ज`, `ॾ→ड`, `ॿ→ब`) in search/loose matching.
- **4.4** Extend `scripts/audit_all_translations.py` for `saami` (including structural `— [श्लोक N]` exclusions + `0` Arabic-leakage rule), verify `verify_saami.py`, run `python3 scripts/audit_all_translations.py --strict --summary`, simulate `buildLineTranslations` & `showWordPopover`, check `git diff --check`, and confirm the 5 existing poets remain 1,673/1,673 green.
- **4.5** Phase 4 pilot checkpoint — live 50-sloka pilot verified, committed & pushed (`dd12e82`).

#### Additional Phase 4 Sub-Plan — Kabir-Style Hindi & English Verse Translations (`4.6–4.8`)

Currently `saami_data.js` populates `hindi_translation` / `english_translation` by joining the literal per-line translations (`hindi_line_translations` / `english_line_translations`), whereas Kabir's reader view presents **distinct, literary, flowing poetic renderings** (*छंदोबद्ध काव्यानुवाद / गेय भावार्थ* & *Poetic English Verse Translation*) alongside literal line meanings, glosses, and commentary. Sub-steps `4.6–4.8` bring all 50 pilot slokas (and every future Phase 5 batch) up to Kabir's dual-layer translation standard:

- **4.6 Define Kabir-Parity Translation Spec & Schema (`scripts/saami/` + `pilot_50_source.json`):**
  - Keep `hindi_line_translations` and `english_line_translations` **strictly 1-to-1 literal/faithful per original line** (powers inline gloss cards and word-popover line fallback without losing positional accuracy).
  - Add dedicated per-sloka poetic fields `poetic_hi` and `poetic_en` (and regenerate `hindi_translation` / `english_translation` + `translation_hindi` / `translation_english` from them) formatted with clear sloka headers (`श्लोक N` / `Sloka N`) matching Kabir's readable stanza separation in the `छंदोबद्ध काव्यानुवाद` reader card.
  - Lock **style & quality rules** matching Kabir:
    - **Hindi (*गेय भावार्थ*):** natural, lyrical Hindi couplets/quatrains preserving Sindhi Vedantic/Sufi metaphors (*अण हूंदी बाज़ी*, *रस्सी-सर्प*, *सीप-चाँदी*, *मृगतृष्णा*, *सुहागणि*, *सावण-मांघ*), poet signature (`सामी`), concise explanatory clarity, zero awkward word-for-word calques.
    - **English (*Poetic Verse*):** cadenced, devotional-philosophical English stanzas (lightly metered/parallelized like Kabir's translations; never archaic filler or forced rhyme that distorts meaning), zero Devanagari (`\u0900–\u097F`), zero Arabic (`\u0600–\u06FF`).
    - **Authorship & copyright hygiene:** 100% original compositions — never copy modern prose/translations from `san_0570` (1978), `samijachoondsalook` (1953), or `dli.language.0214` (2015 `CC BY-NC 4.0`).
    - **No duplication or templates:** each sloka receives a distinct rendering honoring its exact refrain variations (e.g. `Maya #3`, `#4`, `#5`, `#6`).
  - Document the optional UI tab improvement (if needed): keep `buildLineTranslations` precedence unchanged (explicit line arrays always win over joined poetic translations, so gloss-card alignment never regresses!).
- **4.7 Author Poetic Hindi & English Translations for All 50 Pilot Slokas & Regenerate Outputs:**
  - Author `poetic_hi` & `poetic_en` for all 5 chapters: `maya` (15), `visasi` (6), `bhakti` (10), `mahabbat` (10), and `suhagani` (9) in a source module (`scripts/saami/04b_pilot_poetic_translations.py`) merged by `04_build_pilot_dataset.py`.
  - Update `07_format_saami_web_data.py` to emit poetic stanza-numbered `hindi_translation`/`english_translation` (and aliases) while retaining exact `hindi_line_translations`/`english_line_translations`.
  - Update `06_compile_saami_markdown.py` to render **both** sections clearly inside `content/saami/*.md`: (a) line-by-line literal meanings alongside glosses and (b) full Kabir-style poetic Hindi & English verse translations.
  - Regenerate `pilot_50_source.json`, `saami_data.json`, `saami_data.js`, `saami_manifest.js`, and `content/saami/*.md` cleanly from source.
- **4.8 Translation Quality Audit & Strict Gate Verification:**
  - Extend `scripts/saami/verify_saami.py` to verify every sloka has non-empty, distinct `poetic_hi` and `poetic_en`, zero Arabic, zero Devanagari in English, zero placeholder/template strings, and exact line-translation alignment.
  - Run `python3 scripts/saami/verify_saami.py`, `python3 scripts/audit_all_translations.py --strict --summary`, line-translation + popover simulation, and `git diff --check`; inspect at least 1 representative sloka per chapter side-by-side against Kabir (`kabir_doha_1` / `kabir_sakhi_1`).
  - Commit & push Phase `4.6–4.8` before continuing Phase 5 batches (and apply this exact dual-layer standard to every Phase 5 batch `5.1–5.12`).

### Phase 5 — Incremental Full-Corpus Expansion (100–200 Slokas per Batch)
- Expand chapter by chapter / volume by volume in **100–200 sloka batches** until the full authenticated ~2,100-sloka corpus is complete.
- Track exact batch IDs, chapter UIDs, sloka totals, and audit results in `docs/SAAMI_TRACKER.md`.
- After **every** batch: regenerate JS/JSON/MD from source, run `python3 scripts/audit_all_translations.py --poet saami --strict`, and check `git diff --check`.
- Monitor `saami_data.js` size; if it grows excessively large for a single lazy fetch, evaluate per-section chunked lazy loading before completing all ~2,100 slokas.

### Phase 6 — Whole-Site Final Verification & Release Checkpoint
- Reconcile final sloka counts, chapter counts, JS/JSON/Markdown parity, and cross-witness provenance.
- Update `README.md`, `AGENTS.md`, and publish `docs/SAAMI_AUDIT_REPORT.md`.
- Run `python3 scripts/audit_all_translations.py --strict --summary`, `python3 scripts/verify_entire_archive.py`, and `git diff --check`.
- Final review checkpoint (commit/push only if explicitly requested by the user).

---

## 5. Verification Gates & Non-Negotiables

- Zero Perso-Arabic codepoints (`\u0600–\u06FF`) in any published Devanagari, gloss, translation, Roman, or Markdown field.
- Zero Devanagari codepoints (`\u0900–\u097F`) in English glosses, English translations, or Roman transliteration.
- Zero placeholder tokens, circular definitions, or generated-template strings.
- Exact JS = JSON parity for `data/saami/saami_data.{js,json}` and parity with `content/saami/*.md`.
- Zero regressions on existing 5 canonical poets (1,673 works).
- Source-first edits only: fix lexicons/repair maps/source JSON, then regenerate JS/JSON/MD.
- `git diff --check` clean before every checkpoint.
