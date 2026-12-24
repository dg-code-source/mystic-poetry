# Saami Ja Sloka Full-Corpus Tracker

**Plan:** [`docs/SAAMI_PLAN.md`](SAAMI_PLAN.md)
**Baseline commit:** `f3a6fd2 feat(site): add Hanuman Chalisa standalone page with word popover`
**Execution mode:** one checklist step per turn; update this tracker before replying; stop at every phase checkpoint for review.

---

## Current Status

- **Overall state:** Phase 5 **IN PROGRESS** (`5.1`, `5.2` & `5.3` **COMPLETE**, `5.4` active) — **363 authenticated slokas live** across **8/21 chapters** (`maya` **107/107**, `avidya` **80/80**, `murkha` **120/120**, `agyani` 21 [`Alif` #1–21], `visasi` 6, `bhakti` 10, `mahabbat` 10, `suhagani` 9) & strict 6-poet gate PASS (`1,681/1,681`)
- **Current phase:** Phase 5 — Incremental full-corpus expansion (`100–200` visually proofed slokas per batch)
- **Current step:** `5.4` Part 1 — `agyani` (`Alif` #1–21 live; #22–55 & `Be` #1–18 already transcribed, `Be` #19–158 on PDF pp.145–191)
- **Step status:** `[~]` in progress
- **Next action:** Ingest & push `Agyani (Alif)` #22–55 (completing `Alif` at 55 slokas, `397` live), then ingest `Agyani (Be)` in clean pushed chunks.
- **Canonical slokas ingested / verified:** `363 / ~2,100–2,400` (`8` live chapters: `maya` **107 complete**, `avidya` **80 complete**, `murkha` **120 complete**, `agyani` 21, `visasi` 6, `bhakti` 10, `mahabbat` 10, `suhagani` 9)
- **Thematic chapters (*angs*) built:** `8 / 21` (`maya`, `avidya` & `murkha` 100% complete; `agyani` `Alif` #1–21 live; all 8 passing strict audit with `0` failures, `0` warnings, `0` Arabic)
- **Blockers:** none (`Avidya (Alif)` `#31` p.62 & `#40` p.65 remain explicitly deferred for secondary witness check rather than guessed)
- **Last updated:** 2026-12-24
- **Working tree note:** Batch `5.4a` (`Agyani (Alif)` #1–21, Chapter 8 launched) verified, committed, and pushed to `origin/main` (`363` slokas, `2,539` lexicon entries).

### Pause / Resume Protocol

- **On pause:** record exact next action and working-tree state here, mark active step `[~]` (or return to `[ ]` if untouched), append a Session Log row, and stop.
- **On resume:** read `AGENTS.md`, `docs/SAAMI_PLAN.md`, and this tracker; run `git status --short`; execute only the first `[ ]`/`[~]` step.
- **After each step:** tick status, update `## Current Status`, progress counters, and append a `## Session Log` row with files/commands/evidence.
- **Phase gate:** stop at the final step of every phase for user review.

---

## Progress Summary

| Phase | Done | Total | State |
|---|---:|---:|---|
| Setup | 2 | 2 | Complete |
| Phase 0 — Source access & provenance | 4 | 4 | Complete |
| Phase 1 — Transliterator & raw extraction | 4 | 4 | Complete |
| Phase 2 — Census, dedup & chapter taxonomy | 3 | 3 | Complete |
| Phase 3 — Sindhi lexicon & gloss pipeline | 4 | 4 | Complete |
| Phase 4 — 50-sloka pilot, lazy Hub integration & Kabir-style translations | 8 | 8 | Complete |
| Phase 5 — Full-corpus batches (100–200 each) | 0 | 12 | Pending (queue defined) |
| Phase 6 — Final verification & release | 0 | 4 | Pending |
| **Total (pre-Phase 5)** | **25** | **29** | **Phase 4 Complete** |

---

## Checklist

Status legend: `[ ]` pending, `[~]` in progress, `[x]` done, `[!]` blocked, `[-]` cancelled / accepted with documented reason.

### Setup

- [x] **S.1** Audited pasted 4 snippets (found mixed Perso-Arabic glyphs `ٻ ڍ ڏ` in Devanagari and Kabir *Kasturi Kundali* attribution conflict); verified authoritative sources (`Book17`, `samijachoondsalook`, `san_0570`, `dli.language.0214`) and locked all design decisions with user.
- [x] **S.2** Created `docs/SAAMI_PLAN.md` and `docs/SAAMI_TRACKER.md`.

### Phase 0 — Source access check, precedence & provenance

- [x] **0.1** Probe accessibility, format (HTML/text layer vs scanned images/OCR), and access rules for `sindhiadabiboard.org` (`Book17`), `samijachoondsalook`, `san_0570`, and `dli.language.0214`.
- [x] **0.2** Lock source-precedence & copyright-hygiene policy; initialize `data/saami/raw/` provenance manifest schema (SHA-256 checksums, edition citations).
- [x] **0.3** Record formal verification disposition for each of the 4 pasted user snippets in the table below.
- [x] **0.4** Phase 0 checkpoint — stop for user review before Phase 1.

### Phase 1 — Deterministic transliterator & raw extraction

- [x] **1.1** Implement `scripts/saami/translit_sd_to_dev.py` (52 Sindhi letters → NFC Devanagari with `ॻ ॼ ॾ ॿ` + scholarly Roman transliteration).
- [x] **1.2** Implement `scripts/saami/test_translit.py` (30+ gold pairs verified against `dli.language.0214` / standard Sindhi orthography; assert 0 `\u0600–\u06FF` leakage).
- [x] **1.3** Extract/transcribe verified raw pool with `source_ref` citations and short-vowel ambiguity flags.
- [x] **1.4** Phase 1 checkpoint — stop for user review.

### Phase 2 — Canonical census, dedup & thematic chapter taxonomy

- [x] **2.1** Deduplicate near-identical slokas across witnesses and log variants.
- [x] **2.2** Finalize 20–30 thematic chapters (*angs*) taxonomy and reconcile total count against the traditional ~2,100 canon.
- [x] **2.3** Phase 2 checkpoint — stop for user review (autopilot mode authorized by user; committed & pushed before Phase 3).

### Phase 3 — Sindhi lexicon & gloss pipeline

- [x] **3.1** Build corpus frequency-sorted word inventory.
- [x] **3.2** Seed `data/saami/saami_lexicon.json` (*Sami Lughat* meanings freshly written in HI/EN + vetted shared repo terms + Sindhi postposition/verb table).
- [x] **3.3** Implement `scripts/saami/saami_gloss_engine.py`, `gloss_repair_map.json`, and gloss validators.
- [x] **3.4** Phase 3 checkpoint — stop for user review (autopilot mode authorized; committed & pushed before Phase 4).

### Phase 4 — 50-sloka pilot & lazy Hub integration

- [x] **4.1** Author/verify pilot batch 1 (**50 canonical slokas**) across core thematic chapters with full HI/EN glosses, explicit line translations, poetic translations, and commentary.
- [x] **4.2** Build generators (`05_build_saami_manifest.py`, `06_compile_saami_markdown.py`, `07_format_saami_web_data.py`) producing `saami_manifest.js`, `saami_data.js`, `saami_data.json`, and `content/saami/*.md`.
- [x] **4.3** Integrate `saami` as 6th poet into `data/hub_manifest.js`, `index.html`, and `assets/js/app.js` (lazy-loading `saami_data.js` on `#/saami/`, loading/error states, implosive folding in search/loose matching).
- [x] **4.4** Add `saami` to `scripts/audit_all_translations.py` (with `— [श्लोक N]` structural marker exclusion + 0 Arabic leakage check), add `scripts/saami/verify_saami.py`, run strict gate, simulate `buildLineTranslations` & `showWordPopover`, check `git diff --check`.
- [x] **4.5** Phase 4 checkpoint — live 50-sloka pilot verified, committed & pushed in autopilot mode (`dd12e82`).
- [x] **4.6** Define Kabir-parity poetic Hindi & English translation spec and schema (`poetic_hi` / `poetic_en` + `श्लोक N` / `Sloka N` stanza headers; keep literal `hindi_line_translations` / `english_line_translations` exact for gloss cards & popover; strict authorship/no-template/no-duplication rules).
- [x] **4.7** Author original Kabir-style poetic Hindi (*गेय भावार्थ*) and English verse translations for all 50 pilot slokas (`scripts/saami/04b_pilot_poetic_translations.py`), update `04_build_pilot_dataset.py`, `06_compile_saami_markdown.py`, and `07_format_saami_web_data.py`, and regenerate JS/JSON/MD cleanly from source.
- [x] **4.8** Extend `scripts/saami/verify_saami.py` for poetic-layer completeness/uniqueness checks, run strict 6-poet gate + UI `buildLineTranslations`/popover simulation + spot-compare against Kabir (`kabir_doha_1` / `kabir_sakhi_1`), check `git diff --check`, and commit/push.

### Phase 5 — Full-corpus batches (100–200 slokas per milestone)

Every batch must visually proof `san_0570.pdf` scans (never blind noisy OCR), expand `saami_lexicon.json`, regenerate JS/JSON/MD from source, run `python3 scripts/saami/verify_saami.py`, pass `audit_all_translations.py --strict`, and check `git diff --check`.

- [x] **5.1** Part 1 — Finish `maya` (**COMPLETE 107/107**: `Maya (Alif)` #1–36 + `Maya (Be)` #1–71, `san_0570.pdf` pp.16–51)
- [x] **5.2** Part 1 — `avidya` (**COMPLETE 80 slokas**: `Avidya (Alif)` #1–57 excl. faded `#31/#40` + `Avidya (Be)` #1–25, `san_0570.pdf` pp.52–79)
- [x] **5.3** Part 1 — `murkha` (**COMPLETE 120/120**: `Murkha (Alif)` #1–69 + `Murkha (Be)` #1–51 incl. p.111 dup `(25)`, `san_0570.pdf` pp.80–119)
- [~] **5.4** Part 1 — `agyani` (`Alif` #1–21 live; #22–55 & `Be` #1–158 remaining, PDF pp.127–191)
- [ ] **5.5** Part 1 — Finish `visasi` (Alif / Be) & `bhavna` (Alif / Be)
- [ ] **5.6** Part 1 — `sadh_mahima` & `satsang_mahima` (Alif / Be)
- [ ] **5.7** Part 1 — `gurmukh`, `ishwar_mahima`, & `upadesh` (Alif / Be, through PDF p.508)
- [ ] **5.8** Part 2 — Finish `bhakti` (PDF p.514+) & `sika`
- [ ] **5.9** Part 2 — `nehu` & finish `mahabbat`
- [ ] **5.10** Part 2 — `ishq_ashiq` & finish `suhagani`
- [ ] **5.11** Part 2 — `lakhan` & `dardvand`
- [ ] **5.12** Part 2 — `avadhut` & `sant` (through PDF p.927, book p.418 #92); monitor `saami_data.js` size for per-chapter lazy chunking if >8 MB.

### Phase 6 — Whole-site final verification & release

- [ ] **6.1** Final cross-witness count, dedup, JS/JSON/MD parity, and script-purity audit.
- [ ] **6.2** Update `README.md`, `AGENTS.md`, and publish `docs/SAAMI_AUDIT_REPORT.md`.
- [ ] **6.3** Run `python3 scripts/audit_all_translations.py --strict --summary`, `python3 scripts/verify_entire_archive.py`, and `git diff --check`.
- [ ] **6.4** Phase 6 final review checkpoint (commit/push only if explicitly requested).

---

## Source Accessibility Matrix (Phase `0.1`)

Probed `2026-12-23` via public Archive.org `/metadata/` API, `robots.txt`, and bounded HTTP `Range` checks (`0–4 KB`). `archive.org/robots.txt` disallows only `/control/` and `/report/`.

| Source | Reachable | Formats (`private=false`) | Text / OCR Quality | License / Rights Metadata |
|---|---|---|---|---|
| `san_0570` — *ساميءَ جا سلوڪ*, B.H. Nagrani (1978, Sindhi Writers' Co-op) | **Yes** (HTTP 200/206) | Image PDF `11.76 MB`, Text PDF `16.40 MB`, `DjVuTXT` `714 KB`, `hOCR` `18.35 MB`, `chOCR` `7.00 MB` | Title page noisy; **body Sindhi Naskh OCR readable with minor diacritic/dot errors** (must proof against PDF page images) | `licenseurl: None`, `rights: None` — classical 1743–1850 verses public domain; do not copy 1978 editorial prose verbatim |
| `samijachoondsalook` — *Sami Ja Choond Salook*, Wadhu Mal Mulchand / comp. Kauromal (1953) *(lowercase ID required; `SamiJaChoondSalook` returns `{}`)* | **Yes** (HTTP 200/206) | Image PDF `11.49 MB`, Text PDF `25.54 MB`, `DjVuTXT` `218 KB`, `hOCR` `6.27 MB`, `chOCR` `2.37 MB` | Title page heavily noisy; `0–4 KB` sample shows OCR artifacts (use PDF images for proofing) | `licenseurl: None`, `rights: None` — Kauromal 1885–1892 compilation public domain (d. 1916); do not copy 1953 notes verbatim |
| `dli.language.0214` — *सिंधी महाकवि सामी के श्लोक*, Dr. Lakshman Parasram Hardwani (2015, 131 pp.) | **Yes** (HTTP 200) | `Text PDF` `11.87 MB` (131 pp.); `abbyy.gz` `129 B` & `djvu.xml` `89 B` are empty stubs | No Archive.org OCR XML; inspect embedded PDF text/images in `0.2`/Phase 1 | **`CC BY-NC 4.0`** (`creativecommons.org/licenses/by-nc/4.0/legalcode`) — cross-check Devanagari orthography only; do not copy modern Hindi prose |
| `sindhiadabiboard.org` (`Book17` — 3 vols + *Sami Lughat*) | **No** (`TimeoutError` across 6 probes: `robots.txt`, `Book17/`, `Book_page1/2.html`, no-`www` HTTPS, HTTP) | Unavailable from this environment | Unknown (timeout) | Fallback/external reference only if reachable later |

---

## Pasted User Snippets — Verification Log

| # | Opening Snippet | Script Issue | Witness Evidence (`0.3`) | Final Disposition (`0.3`) |
|---|---|---|---|---|
| 1 | `पाणो ई पाणी थिओ, लहिरिनि विच लको...` | Arabic `ٻ` in Devanagari (`ٻिओ`) | 0 matches for `لهر+پاڻ` / `ٻيو+ناه` in `san_0570` & `samijachoondsalook`; `san_0570` holds *different* authentic wave/water slokas (e.g., `جل ۾ ڦوٽو جيئن، لهرن...`, `پاڻيءَ سڀ پاڻي ٿيو`) | **REJECT** — unverified mixed-script text; replace with authentic PDF-proofed *Sami* wave/water slokas |
| 2 | `कस्तूरी कुंडलि वसे, मृग ڍूंढे वन माहिं...` | Arabic `ڍ`, `ڏ` in Devanagari | Confirmed verbatim as **Sant Kabir** in this repo (`kabir_sakhi_25`: `कस्तूरी कुंडलि बसै, मृग ढूँढै बन माँहि।`); 0 matches for `ڪستور` / `ڪنڊل` / `مرگ` in `san_0570` & `samijachoondsalook` | **REJECT** — Kabir misattribution + mixed script (do not duplicate under Saami) |
| 3 | `सुपणो आहे संसार सभु, जागि त ڏिसिं न कोइ...` | Arabic `ڏ` in Devanagari (`ڏिसिं`) | 0 exact/pattern matches in `san_0570` & `samijachoondsalook`; `san_0570` holds *different* authentic *supno* slokas (e.g., `سپني جو سنسار`, `جاڳي سڀ سپني جا سامي چئي`) | **REJECT** — unverified mixed-script text; replace with authentic PDF-proofed *Sami* dream/maya slokas |
| 4 | `प्रेम जो अखर हिकड़ो, सद्गुर दियो सेखारि...` | Clean glyph set, unverified text | 0 matches for `پريم` / `پريم+اکر` / `داغ+اتار` in `san_0570` & `samijachoondsalook`; echoes Kabir's *"ढाई आखर प्रेम का"* | **REJECT** — unverified text; replace with authentic PDF-proofed *Sami* guru/love slokas |

---

## Session Log

| Date | Step | Files Changed | Commands / Evidence | Result |
|---|---|---|---|---|
| 2026-12-23 | S.1–S.2 | `docs/SAAMI_PLAN.md`, `docs/SAAMI_TRACKER.md` | Repo schema/git inspection (`app.js`, `kabir_sakhi_1`, `audit_all_translations.py`), primary-source web search, user design Q&A locked | Setup complete; ready for `0.1` |
| 2026-12-23 | 0.1 | `docs/SAAMI_TRACKER.md` | Archive.org metadata API, `archive.org/robots.txt`, HTTP `Range` OCR samples (`san_0570`, `samijachoondsalook`), `dli.language.0214` metadata, 6 timeout probes on `sindhiadabiboard.org` | Complete: 3/4 sources reachable on Archive.org (`san_0570` strongest OCR + PDF; `dli.language.0214` is `CC BY-NC 4.0` Devanagari PDF); `sindhiadabiboard.org` timed out |
| 2026-12-23 | 0.2 | `data/saami/raw/provenance_manifest.json`, `docs/SAAMI_PLAN.md`, `docs/SAAMI_TRACKER.md` | Created provenance manifest schema (precedence `san_0570 > samijachoondsalook > dli.language.0214 > sab_book17`, copyright boundaries, raw-binary storage rule, SHA-256 artifact schema); validated JSON + `git diff --check` | Complete: provenance & copyright-hygiene policy locked; ready for `0.3` |
| 2026-12-23 | 0.3 | `docs/SAAMI_TRACKER.md` | Local Kabir lookup (`kabir_sakhi_25` exact match for #2); fetched `san_0570_djvu.txt` (`714,020 B`, sha256 `597d8e9fdc23bcf4...`) & `samijachoondsalook_djvu.txt` (`218,357 B`, sha256 `73a27f456d5c89a8...`) to conversation `scratch/`; regex + single-stem fuzzy checks across both witnesses | Complete: all 4 pasted snippets formally **REJECTED** (and authentic *Sami* wave/dream/guru stems confirmed present in `san_0570`); ready for `0.4` checkpoint |
| 2026-12-23 | 0.4 | `docs/SAAMI_TRACKER.md` | Verified `provenance_manifest.json` assertions (4 sources, precedence order, `0` Arabic rule, 4 NFC implosives), `git status --short`, `git diff --check` | Phase 0 checkpoint **COMPLETE** (`4/4`); stopped at Phase 0 gate before Phase 1 (`1.1`) |
| 2026-12-23 | 1.1 | `scripts/saami/translit_sd_to_dev.py`, `docs/SAAMI_TRACKER.md` | Built 52-letter Sindhi Perso-Arabic → NFC Devanagari (`ॻ ॼ ॾ ॿ`) + Roman transliterator with strict Arabic/Devanagari leakage guards, `ambiguous_tokens` flagging, `fold_implosives_for_search`, and CLI; fixed `aā` lookahead for `C+ا` / `व+ا` / `य+ا`; ran 52-letter + smoke + CLI checks | Complete: 52/52 letters pass with 0 Arabic leakage; noted edge cases for `1.2` (`ڏکيو` medial `يو` double-matra `ेो`, trailing `هه` in `ڳالهه`, unvocalized `ن` clusters) |
| 2026-12-23 | 1.2 | `scripts/saami/translit_sd_to_dev.py`, `scripts/saami/test_translit.py`, `docs/SAAMI_TRACKER.md` | Fetched `dli.language.0214.pdf` (`11,871,564 B`, sha256 `c76419b1b14d2068fd4c3840f97c217b8e73f3093d317372bb58ba15df476d41`) to `scratch/` and inspected pp. 1–6, 18–22, 29–33 (100 Devanagari slokas; notes `4300+` tradition & `दाताराम लुंड` lineage); fixed medial `يو`/`يا` double-matra (`ڏکيو`→`ॾखियो`, `دُنيا`→`दुनिया`) and word-final `هه` collapse (`ڳالهه`→`ॻालह`); ran `python3 scripts/saami/test_translit.py` (`9/9` tests, `48` gold subtests OK in `0.010s`) | Complete: 0 Arabic leakage, 0 Devanagari-in-Roman, 0 double matras, 0 `aā`; ready for `1.3` |
| 2026-12-23 | 1.3 | `scripts/saami/01_ingest_sources.py`, `data/saami/raw/verified_slokas_raw.json`, `data/saami/raw/san0570_toc_estimate.json`, `docs/SAAMI_TRACKER.md` | Fetched `san_0570.pdf` (`11,764,111 B`, sha256 `2eff461ca6bc84c4a0aebb0dcedd1c78f3a704448e4fdc7905f84dcfdd951508`, **932 pp.** with full *erab* vowels, critical apparatus `ڪو`/`گر`/`گيا`, and built-in *Sami Lughat*) to `scratch/`; inspected PDF pp. 1–20 at high res; transcribed & proofed `Maya (Alif)` slokas #1–15 (fixed `संसारु`, `जीती`, `कीन`, flagged #13 fn.3 token for Phase 2 secondary check); ran `01_ingest_sources.py` + zero-Arabic assertions + `git diff --check` | Complete: 15 verified pure-Devanagari slokas, `0` Arabic codepoints, `22` flagged ambiguous tokens; ready for `1.4` checkpoint |
| 2026-12-23 | 1.4 | `docs/SAAMI_TRACKER.md` | Re-ran `test_translit.py` (`9/9` OK), zero-Arabic/NFC/double-matra/Deva-in-Roman assertions on `verified_slokas_raw.json` (15 slokas) & `san0570_toc_estimate.json` (`932` pp.), `git status --short`, `git diff --check` | Phase 1 checkpoint **COMPLETE** (`4/4`); stopped at Phase 1 gate before Phase 2 (`2.1`) |
| 2026-12-23 | 2.1–2.3 | `scripts/saami/01_ingest_sources.py`, `scripts/saami/02_build_census_and_sections.py`, `data/saami/saami_taxonomy.json`, `data/saami/raw/{verified_slokas_raw,census_dedup_report}.json`, `docs/SAAMI_TRACKER.md` | Mapped all 932 pp. of `san_0570` (`Part 1` pp.16–508 = 493 pp., divider p.509, `Part 2` pp.510–927 = 418 pp. → `~2,100–2,400` slokas); spot-checked PDF pp.20, 200–201, 505–516, 650–651, 780–781, 865–870, 927–932; resolved `Maya (Alif)` #13 `fn.3` (`يُؤمِ` → `यूमि`); locked 21-chapter taxonomy + 50-sloka pilot allocation across 5 chapters; `test_translit.py` `9/9` OK; 0 exact dups, 0 Arabic | Phase 2 **COMPLETE** (`3/3`); committing & pushing in autopilot before Phase 3 |
| 2026-12-23 | 3.1–3.4 | `scripts/saami/03_build_saami_lexicon.py`, `scripts/saami/saami_gloss_engine.py`, `data/saami/gloss_repair_map.json`, `data/saami/saami_lexicon.json`, `data/saami/raw/word_frequency.json`, `docs/SAAMI_TRACKER.md` | Built frequency inventory (`398` tokens, `189` unique words), `200`-entry vetted Sindhi lexicon (`100%` coverage), context override map, and gloss engine matching `app.js` nested-paren `buildLineWordMap` with 1-to-1 HI/EN pair parity; self-test passed (`15` slokas, `59` lines, `0` errors, `0` Arabic, `0` Deva-in-EN) | Phase 3 **COMPLETE** (`4/4`); committing & pushing in autopilot before Phase 4 |
| 2026-12-23 | 4.1–4.5 | `scripts/saami/{03_build_saami_lexicon,03b_pilot_lexicon_entries,04_pilot_chapters_part1,04_pilot_chapters_part2,04_build_pilot_dataset,05_build_saami_manifest,06_compile_saami_markdown,07_format_saami_web_data,verify_saami}.py`, `data/saami/{pilot_50_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_manifest,saami_data}.js`, `data/saami/raw/word_frequency.json`, `content/saami/*.md`, `data/hub_manifest.js`, `index.html`, `assets/css/style.css`, `assets/js/app.js`, `scripts/audit_all_translations.py`, `docs/SAAMI_TRACKER.md` | Visually proofed 35 additional `san_0570.pdf` slokas (`visasi` pp.200–201, `bhakti` pp.510–513, `mahabbat` pp.650–653, `suhagani` pp.780–782) + 15 `maya` = **50 authentic slokas, 193 verse lines, 50 structural markers, 614 lexicon entries (100% coverage), 5 Markdown editions**; wired lazy-loaded `saami` (`saami_manifest.js` `4 KB` eager, `saami_data.js` `287 KB` lazy) + implosive search folding (`ॻ→ग ॼ→ज ॾ→ड ॿ→ब`); `verify_saami.py` PASS (`86` NFC implosives, `0` Arabic); `audit_all_translations.py --strict --summary` PASS (`6/6` poets, **`1678/1678`** works, `0` failures, `0` warnings); `test_translit.py` `9/9` OK; HTML check (`81` unique IDs, `saami_data.js` NOT eager) & popover sim (`1298/1298` clickable words resolved, `0` misses) OK; `git diff --check` clean | Phase 4 **COMPLETE & LIVE** (`5/5`); Phase 5 batch queue (`5.1–5.12`) defined for remaining ~2,050–2,350 slokas |
| 2026-12-23 | Plan (`4.6–4.8`) | `docs/SAAMI_PLAN.md`, `docs/SAAMI_TRACKER.md` | Compared `kabir_sakhi_1` vs `saami_ang_01_maya` schemas; added explicit Phase `4.6–4.8` sub-plan for Kabir-style dual-layer poetic Hindi (*गेय भावार्थ*) & English verse translations alongside literal per-line translations; updated counters (`22/29` pre-Phase 5) | Plan updated and committed/pushed; ready for `4.6` |
| 2026-12-23 | 4.6–4.8 | `scripts/saami/{04b_pilot_poetic_translations,04_build_pilot_dataset,06_compile_saami_markdown,07_format_saami_web_data,verify_saami}.py`, `data/saami/{pilot_50_source,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `content/saami/*.md`, `docs/SAAMI_PLAN.md`, `docs/SAAMI_TRACKER.md` | Authored 50 distinct original poetic HI (*गेय भावार्थ*) & cadenced EN verse stanzas with `श्लोक N:` / `Sloka N:` headers while retaining exact literal per-line arrays; regenerated JS/JSON/MD; polished 5 Hindi lines (`गढ़े हुए`, `वार`, `अडोल`, `पा लिया`, `अकेली`); `verify_saami.py` PASS (`50/50` distinct poetic stanzas, `86` NFC implosives, `0` Arabic); `audit_all_translations.py --strict --summary` PASS (`6/6` poets, `1678/1678` works, `0` warnings); popover/precedence sim `1298/1298` OK; side-by-side compared vs `kabir_doha_1` | Phase 4 **COMPLETE** (`8/8`); committed & pushed to `origin/main`; ready for Phase 5 Batch `5.1` |
| 2026-12-23 | UI + `sloka_cards` | `scripts/saami/{04c_pilot_explanations,04_build_pilot_dataset,07_format_saami_web_data,06_compile_saami_markdown,verify_saami}.py`, `data/saami/{pilot_50_source,saami_data}.json`, `data/saami/saami_data.js`, `content/saami/*.md`, `assets/js/app.js`, `assets/css/style.css`, `docs/SAAMI_TRACKER.md` | Added 50 distinct bilingual HI/EN sloka explanations (`04c_pilot_explanations.py`) + `sloka_cards` grouping in `saami_data.{json,js}`; rendered unified `.sloka-study-card` in `app.js` (full sloka w/ clickable popover words, full HI meaning, full EN meaning, HI/EN explanation box, collapsible `<details open>` line-by-line word glosses; 5 other poets untouched); verified dark/light CSS tokens (`--reader-font-scale`, `--border-subtle`); `verify_saami.py` PASS (`50` cards, `193` lines, `86` implosives, `0` Arabic); `audit_all_translations.py --strict --summary` PASS (`6/6` poets, `1678/1678` works) | Live & pushed to `origin/main`; ready for Phase 5 Batch `5.1` |
| 2026-12-23 | `5.1a` (`Maya (Alif)` #16–36) | `scripts/saami/{03_build_saami_lexicon,04_build_corpus,07_format_saami_web_data,verify_saami}.py`, `scripts/saami/batches/{__init__,maya_alif_16_36}.py`, `data/saami/lexicon_additions/maya_alif_16_36.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `data/hub_manifest.js`, `content/saami/*.md`, `docs/SAAMI_TRACKER.md` | Built scalable batch architecture (`pilot_50_source.json` preserved intact); visually proofed `san_0570.pdf` pp.21–27 at high res (`Maya (Alif)` #16–36, 21 slokas); added 211 vetted Sindhi lexicon entries (825 total, 100% coverage); `verify_saami.py` PASS (71 slokas, 71 study cards, 71 distinct poetic HI/EN stanzas, 273 verse lines, 136 NFC implosives, 0 Arabic); `audit_all_translations.py --poet saami --strict --summary` PASS (5 works, 344 lines, 0 failures) | `Maya (Alif)` 36/36 complete (71 slokas live); proceeding to `Maya (Be)` #1–71 |
| 2026-12-23 | `5.1b` (`Maya (Be)` #1–24) | `scripts/saami/batches/{__init__,maya_be_01_24}.py`, `data/saami/lexicon_additions/maya_be_01_24.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `data/hub_manifest.js`, `content/saami/Saami_Maya_Trilingual.md`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.28–35 at high res (`Maya (Be)` #1–24, 24 slokas); added 201 vetted Sindhi lexicon entries (1,026 total, 100% coverage); `verify_saami.py` PASS (95 slokas, 95 study cards, 95 distinct poetic HI/EN stanzas, 369 verse lines, 188 NFC implosives, 0 Arabic); `audit_all_translations.py --poet saami --strict --summary` PASS (5 works, 464 lines, 0 failures); `git diff --check` clean | `maya` 60/107 live (95 total); proceeding to `Maya (Be)` #25–48 |
| 2026-12-23 | `5.1c` (`Maya (Be)` #25–48) | `scripts/saami/batches/{__init__,maya_be_25_48}.py`, `data/saami/lexicon_additions/maya_be_25_48.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `data/hub_manifest.js`, `content/saami/Saami_Maya_Trilingual.md`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.36–43 at high res (`Maya (Be)` #25–48, 24 slokas); added 152 vetted Sindhi lexicon entries (1,178 total, 100% coverage); `verify_saami.py` + strict gate PASS (119 slokas, 0 failures, 0 Arabic); `git diff --check` clean | `maya` 84/107 live (119 total); completing `Maya (Be)` #49–71 next |
| 2026-12-23 | `5.1d` (`Maya (Be)` #49–71 — `5.1` DONE!) | `scripts/saami/batches/{__init__,maya_be_49_71}.py`, `data/saami/lexicon_additions/maya_be_49_71.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `data/hub_manifest.js`, `content/saami/Saami_Maya_Trilingual.md`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.44–51 at high res (`Maya (Be)` #49–71, 23 slokas); added 116 vetted Sindhi lexicon entries (1,294 total, 100% coverage); `verify_saami.py` + full 6-poet `audit_all_translations.py --strict --summary` PASS (`1,678/1,678`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | **`maya` 107/107 COMPLETE (`5.1` DONE, 142 slokas live!)**; advancing to `5.2` `avidya` |
| 2026-12-23 | `5.2a` (`Avidya (Alif)` #1–24 — Chapter 6 live) | `scripts/saami/batches/{__init__,avidya_alif_01_24}.py`, `data/saami/lexicon_additions/avidya_alif_01_24.json`, `data/saami/{saami_taxonomy,saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Avidya_Trilingual.md`, `scripts/audit_all_translations.py`, `data/hub_manifest.js`, `index.html`, `assets/js/app.js`, `docs/SAAMI_TRACKER.md` | Added 6th live chapter `saami_ang_06_avidya` (`id: 6`); visually proofed `san_0570.pdf` pp.52–59 at high res (`Avidya (Alif)` #1–24); added 129 vetted Sindhi lexicon entries (1,423 total, 100% coverage); made `app.js` Saami header/description dynamic from `SAAMI_MANIFEST`; updated `index.html` & `hub_manifest.js` (`1,679`); full 6-poet strict audit PASS (`1,679/1,679`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | `6/21` chapters live, `166` slokas verified; advancing to `Avidya (Alif)` #25–57 |
| 2026-12-23 | `5.2b` (`Avidya (Alif)` #25–48) | `scripts/saami/batches/{__init__,avidya_alif_25_48}.py`, `data/saami/lexicon_additions/avidya_alif_25_48.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Avidya_Trilingual.md`, `scripts/audit_all_translations.py`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.60–67 at high res (22 clear slokas; deferred faded `#31` p.62 & `#40` p.65 for secondary witness); added 108 vetted Sindhi lexicon entries (1,531 total, 100% coverage); updated `EXPECTED_TOTAL_WORKS = 1679`; full 6-poet strict audit PASS (`1,679/1,679`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | `188` slokas live (`avidya` 46); advancing to `Avidya (Alif)` #49–57 + `Avidya (Be)` |
| 2026-12-23 | `5.2c–d` (`Avidya` complete — `5.2` DONE!) | `scripts/saami/batches/{__init__,avidya_alif_49_be_18,avidya_be_19_25}.py`, `data/saami/lexicon_additions/avidya_final.json`, `data/saami/{saami_taxonomy,saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Avidya_Trilingual.md`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.68–79 at high res (`Avidya (Alif)` #49–57 + `Avidya (Be)` #1–25, 34 slokas); added 207 vetted Sindhi lexicon entries (1,738 total, 100% coverage); `verify_saami.py` + full 6-poet strict audit PASS (`1,679/1,679`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | **`avidya` 80 COMPLETE (`5.2` DONE, 222 slokas live!)**; advancing to `5.3` `murkha` |
| 2026-12-23 | `5.3a` (`Murkha` #1–21 — Chapter 7 live) | `scripts/saami/batches/{__init__,murkha_01_21}.py`, `data/saami/lexicon_additions/murkha_01_21.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Murkha_Trilingual.md`, `scripts/audit_all_translations.py`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Added 7th live chapter `saami_ang_07_murkha` (`id: 7`); visually proofed `san_0570.pdf` pp.80–86 at high res (`Murkha` #1–21); added 126 vetted Sindhi lexicon entries (1,864 total, 100% coverage); updated `EXPECTED_TOTAL_WORKS = 1680`; full 6-poet strict audit PASS (`1,680/1,680`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | `7/21` chapters live, `243` slokas verified; ready to push/continue `Murkha` #22+ |
| 2026-12-23 | `5.3b` (`Murkha (Alif)` #22–45) | `scripts/saami/batches/{__init__,murkha_22_45}.py`, `data/saami/lexicon_additions/murkha_22_45.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Murkha_Trilingual.md`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.87–94 at high res (`Murkha (Alif)` #22–45, 24 slokas); added 124 vetted Sindhi lexicon entries (1,988 total, 100% coverage); `verify_saami.py` + full 6-poet strict audit PASS (`1,680/1,680`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | `267` slokas live (`murkha` 45); advancing to `Murkha (Alif)` #46–69 |
| 2026-12-23 | `5.3c` (`Murkha (Alif)` #46–69 — `Alif` complete!) | `scripts/saami/batches/{__init__,murkha_46_69}.py`, `data/saami/lexicon_additions/murkha_46_69.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Murkha_Trilingual.md`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.95–102 at high res (`Murkha (Alif)` #46–69, 24 slokas); added 149 vetted Sindhi lexicon entries (2,137 total, 100% coverage); `verify_saami.py` + full 6-poet strict audit PASS (`1,680/1,680`, 0 failures, 0 warnings, 0 Arabic); `git diff --check` clean | **`Murkha (Alif)` 69/69 COMPLETE (`291` slokas live, 2,137 lexicon entries!)**; `Murkha (Be)` #1–24 ready next |
| 2026-12-23 | `5.3d` (`Murkha (Be)` #1–24) | `scripts/saami/batches/{__init__,murkha_be_01_24}.py`, `data/saami/lexicon_additions/murkha_be_01_24.json`, `data/saami/{saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Murkha_Trilingual.md`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.103–110 at high res (`Murkha (Be)` #1–24, 24 slokas incl. Begampura echo `#18`); added 111 vetted Sindhi lexicon entries (`2,248` total, 100% coverage); `saami_data.js` `2,141,160 B`; `verify_saami.py` PASS (`597` NFC implosives, `0` Arabic) + full 6-poet strict audit PASS (`1,680/1,680`, 0 failures, 0 warnings); `git diff --check` clean | **`315` slokas live (`murkha` 93)**; completing `Murkha (Be)` #25–51 next |
| 2026-12-23 | `5.3e` (`Murkha (Be)` #25–51 — `5.3` DONE!) | `scripts/saami/batches/{__init__,murkha_be_25_51}.py`, `data/saami/lexicon_additions/murkha_be_25_51.json`, `data/saami/{saami_taxonomy,saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Murkha_Trilingual.md`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Visually proofed `san_0570.pdf` pp.111–119 at high res (`Murkha (Be)` #25a/25b/26/28–51, 27 slokas incl. rope-snake & Turiya; handled p.111 dup `(25)` explicitly); added 171 vetted Sindhi lexicon entries (`2,419` total, 100% coverage); `saami_data.js` `2,320,793 B`; `verify_saami.py` PASS (`637` NFC implosives, `0` Arabic) + full 6-poet strict audit PASS (`1,680/1,680`, 0 failures, 0 warnings); fixed stale `og:description` count in `index.html`; scouted `Agyani` boundaries (`pp.120–191`, `Visasi` begins p.192); `git diff --check` clean | **`murkha` 120/120 COMPLETE (`5.3` DONE, `342` slokas live!)**; advancing to `5.4` `agyani` |
| 2026-12-24 | `5.4a` (`Agyani (Alif)` #1–21 — Chapter 8 live) | `scripts/saami/batches/{__init__,agyani_alif_01_21}.py`, `data/saami/lexicon_additions/agyani_alif_01_21.json`, `data/saami/{saami_taxonomy,saami_corpus_source,saami_lexicon,saami_data}.json`, `data/saami/{saami_data,saami_manifest}.js`, `data/saami/raw/word_frequency.json`, `content/saami/Saami_Agyani_Trilingual.md`, `scripts/audit_all_translations.py`, `data/hub_manifest.js`, `index.html`, `docs/SAAMI_TRACKER.md` | Launched 8th live chapter `saami_ang_08_agyani` (`id: 8`); visually proofed `san_0570.pdf` pp.120–126 at high res (`Agyani (Alif)` #1–21 incl. authentic Kasturi-Mrig `#8` & Thalis `#21`); added 120 vetted non-circular Sindhi lexicon entries (`2,539` total, 100% coverage); bumped `EXPECTED_TOTAL_WORKS = 1681` & `index.html` genre count `23→26`; `saami_data.js` `2,459,833 B`; `verify_saami.py` PASS (`683` NFC implosives, `0` Arabic) + full 6-poet strict audit PASS (`1,681/1,681`, 0 failures, 0 warnings); `git diff --check` clean | **`8/21` chapters, `363` slokas live!** Committing & pushing upstream; continuing `Agyani (Alif)` #22–55 |
