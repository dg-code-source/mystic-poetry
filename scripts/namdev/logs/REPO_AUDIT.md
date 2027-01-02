# Namdev Repository Audit Log

Plan: `docs/NAMDEV_PLAN.md` (sha256 `fe8f99b9a082ec5e466defb35989d30849efe8fb363730bf59a7d16626f6bb01`).

## Baseline Environment (Step 0.1)

- Working directory: `/mnt/sdcard/Download/code/mystic-poetry-kabir`
- Branch: `kabir-plan-a` tracking `origin/main`
- HEAD: `44335d5bf65ddba3ac989d4b84a2efeac3b1d0e4` (`docs(agents): soften mandatory and restrictive wording`)
  - Contains plan commit `3395f09` (`docs(namdev): add ingestion plan and agent workflow`) on top of site baseline `47114b0` (`feat(site): add crawler sitemap, llms index and metadata`).
- Initial `git status --short`: clean (no modifications or untracked files).
- Audit timestamp: `2027-01-01T10:08:12Z`

## Baseline Site Census

From `data/site/site_report.json` (sha256 `d26be2855e276b2d0f78e20d98118c3a5e8db816ef49048d71f2d0b49aee46e4`):

- Poets: **6**; Stotras: **3**
- Works: **1,692**; Compositions: **5,095**; Lines: **27,238**
- JSON chunk files: **1,674**; generated site files: **1,689**
- Site bytes in report: **52,606,792**; on-disk measured: **52,606,802** (1,689 files)
- Catalog: `data/site/catalog.js`, **81,485 bytes**, sha256 `b2716296763303ff0e16d5c1ac897ef9f4e176bc4a4a7506dfc7aa7205c701eb`
- Generated content Markdown files: **42** under `content/`

### Per-poet baseline payloads

| Poet ID | Works | Comps | Lines | Manifest bytes | Manifest sha256 | Search bytes | Search sha256 |
|---|---:|---:|---:|---:|---|---:|---|
| `bulleh-shah` | 351 | 351 | 3,729 | 218,757 | `5f82d13c85133b22729efd685403b22f4eb576b3088fcdaa3c26f15871f98e68` | 2,807,293 | `dc6b1266e0957046849ac3a7636b9980cf8da248b99e9ef2a8866ecfd0c5ce81` |
| `sant-ravidas` | 208 | 208 | 1,663 | 163,802 | `415e9da2480dd78d9793c304092f29005c02738e80a36c8ed8ae6ea4b1d2fe1a` | 1,670,992 | `854051a1290096d5a2c6b08f0f4373c6e282955cd1742dfde87b667c1b8704e6` |
| `sheikh-farid` | 134 | 134 | 341 | 110,045 | `c3a79d567f28e1389433cd59171cab4165ecb2a6d15d959e6075593e0aec00a6` | 312,647 | `2295e4f2825466cf126f25674c8ed785d258a5d9b63c65fe6e174f1ed930f6a6` |
| `meerabai` | 418 | 418 | 2,966 | 332,340 | `669d033d1f939b117d70e9cee9d7a276a26f1fc9b9fa11bda5b45c9b30edef16` | 1,896,362 | `296c315c0d3f3a9f83d7681e2b5eae3fb428cbe2612cfd3520892354f999e4b9` |
| `sant-kabir` | 563 | 1,746 | 7,752 | 981,153 | `c0af64dbd54731cbda7891e0dae2400fd0ee03f2082f8f59e81322ffd5bab3c0` | 7,482,338 | `60ef00c58c422aca0f429817985abe64bc409ef23a864db0b441339b223dcc13` |
| `saami` | 18 | 2,238 | 10,787 | 639,964 | `410f2eb36d3a419dc0a28cd5fca2f418efec6997c3e07b2a439e868c770da035` | 10,543,449 | `c272e753825f02bf93c86dc9447a590886dd10a70a6a2b6410267e7ca7e3d9e9` |
| `stotras` (search) | 3 pages | 84 entries | — | — | — | 101,874 | `f95f06723490fa3abab0d7993c24af8aff5cc56edf4239204b92c36e058ab99b` |

Largest payloads (problem statement for sharding): `saami` search index **10,543,449 bytes (~10.05 MiB)** and `sant-kabir` manifest **981,153 bytes (~958.2 KiB)**; `sant-kabir` search index **7,482,338 bytes (~7.13 MiB)**.

### Kabir frozen totals

- Works: **563**; Compositions: **1,746**; Lines: **7,752**; Notes: **209**; Variants: **141**
- `data/kabir/kabir_manifest.js` sha256 `9596715e8cd7d575c785e1f6985876218fafa8616c83a33bdfa509e9d65726f7`
- `data/kabir/kabir_data.json` sha256 `aabd6be1b83f463af67ed849800ccd24a90b605a2142957b54af6ce81f18587c`
- `data/kabir/kabir_data.js` sha256 `46beba0f7aed8d084500c994ff6c1075bb90238aa24980fb68ca609043dcc9a4`
- Site manifest/search hashes as in per-poet table above.

### Key baseline file hashes

| File | sha256 |
|---|---|
| `data/hub_manifest.js` | `eaeae72a8378bc8bfca5df9e056d7aff2b71a4463f0a28ec35614c81b6de84ba` |
| `index.html` | `15bb9c91a2632b7837bfd4b810ce25ce39cb5d1274858922d9dfea3be7e84dcd` |
| `llms.txt` | `354f81efb337a322ce67c03d0544f9ed3592c533ae01b2a45edff06c5f92b42b` |
| `README.md` | `9c7945a012746b34070b4e034348efd6ec3be360a407bb6d1839bd5fa9e6c596` |
| `AGENTS.md` | `f2fc0ad47280f148a43d0cb8374b9b2ea89839f8a63ca1898e4ec50ef4a9525c` |
| `docs/NAMDEV_PLAN.md` | `fe8f99b9a082ec5e466defb35989d30849efe8fb363730bf59a7d16626f6bb01` |
| `scripts/site/build_site_data.py` | `9ab7b1ff086f08c05d35b1565a3ef6b1ea7b9ccfbe6e0f8afdde6dc8a3978fb2` |
| `scripts/site/verify_site_structure.py` | `90d27ac8a3afe5dbe4dc1f34e2c8dc697beaa8afdfaff62ef292663c0d2768af` |
| `scripts/audit_all_translations.py` | `fd47afddb7be6b5a96ef0cbd3a21905b8b0a0a14add6b759d992a79f37dc65af` |
| `scripts/verify_entire_archive.py` | `9e90acf70585b2e846d257f8fc9e935b196dd1deeb7980730547f8367704e3d7` |
| `data/saami/saami_data.json` | `04b2772a07db6dade92e4fd529a55b95f2c0065bc0a260ba24ef2b8348661dfe` |

## Baseline Gate Results

All baseline gates passed before any Namdev files were added.

| Command | Exit | Result |
|---|---:|---|
| `python3 scripts/site/build_site_data.py --check` | 0 | `Site data check: PASS (1692 works, 5095 compositions, 27238 lines, 1689 files)` |
| `python3 scripts/site/verify_site_structure.py` | 0 | `Site structure check: PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)` |
| `python3 scripts/audit_all_translations.py --summary` | 0 | `Translation audit: 1692/1692 canonical works across 6 poet(s)`; all six PASS (`bullah_shah` 351, `sant_ravidas` 208, `sheikh_farid` 134, `meerabai` 418, `kabir` 563, `saami` 18); `RESULT: PASS (6 passed, 0 failed)` |
| `python3 scripts/verify_entire_archive.py` | 0 | Delegates to shared gate; same 6-poet PASS result |
| `git diff --check` | 0 | No whitespace errors |

## Frozen Existing-Poet Invariants

Namdev integration must preserve these exactly (counts, per-poet manifest/search bytes and sha256, and existing poet data hashes). Global generated artifacts (`catalog.js`, `site_report.json`, hub totals, docs counts) are expected to change only when Namdev content is added in Phases 5/7.

- Poets remain `bulleh-shah`, `sant-ravidas`, `sheikh-farid`, `meerabai`, `sant-kabir`, `saami` with baseline counts and hashes above.
- Stotras remain 3 pages / 84 search entries; baseline search hash above.
- Kabir totals (563 works / 1,746 compositions / 7,752 lines / 209 notes / 141 variants) and data hashes above remain unchanged.
- Baseline audit PASS across all six poets with zero failing checks.
- Site baseline remains 1,692 works / 5,095 compositions / 27,238 lines until the frozen Namdev census in Phase 5 authorizes new totals.

## Session Log

### 2027-01-01 — Step 0.1: Baseline audit and state initialization

- Actions: captured baseline environment, site census, payload sizes, file hashes, and gate results; created `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`, and empty `scripts/namdev/logs/ANOMALIES.jsonl`.
- Existing site/corpus files changed: none.
- Anomalies: none.
- State: step `0.1` completed; next pending step `0.2` (source access and copyright audit).

## Source Access and Copyright Audit (Step 0.2)

- Audit timestamp: `2027-01-01T10:33:48Z`
- Scope: three source families required by the plan — SGGS 61 Namdev hymns, Marathi Wikisource *Abhangagatha*, and Hindi *Padavali* + Vol. 4 appendix.
- Probe snapshots are ephemeral and live only in `/tmp/opencode/namdev-probe/` (not tracked, not yet locked in `data/namdev/provenance_manifest.json`). No Namdev data, site files, or provenance files were added in this step.

### Source access findings

| Family / witness | URLs and revision identifiers | Accessed | Format | Counts / coverage / access notes | Copyright disposition |
|---|---|---|---|---|---|
| **SGGS — BaniDB API v2** | `https://api.banidb.com/v2/openapi.json`; `/v2/angs/{pageNo}`; `/v2/search/{query}`; `/v2/writers` | 2027-01-01 | JSON API | Writer ID `13` = `Bhagat Naam Dev Ji` confirmed via `/v2/writers` (`/v2/writers/13` returns 404). Search `ਨ` with `writer=13&source=G&searchtype=1&results=50` returns `totalResults: 272` (6 pages); fetching each hit ang ±1 yields **60 unique shabads / 699 lines / 33 angs / 18 raags** (angs 345, 485, 486, 525, 656, 657, 692, 693, 694, 718, 727, 857, 858, 873, 874, 875, 972, 973, 988, 1105, 1163, 1164, 1165, 1166, 1167, 1195, 1196, 1252, 1253, 1292, 1318, 1350, 1351). Thirteen common-character searches (`ਨ`, `ਾ`, `ਰ`, `ਹ`, `ਕ`, `ਸ`, `ਦ`, `ਮ`, `ਤ`, `ਇ`, `ਉ`, `ੈ`, `ੋ`) all converge on the same 60; angs 1400–1430 have no writer-13 lines. **Gap:** canonical plan expects 61; BaniDB ang 1293 contains only Ravi Das lines (shabads 4691–4693), no writer-13 line. Secondary references claim 61 and mention ang 1293 — unresolved (see `ANOM-0.2-001`). No auth required; OpenAPI documents 100 requests/minute/IP (`429` beyond); transient `IncompleteRead` occurred and succeeded on retry. | Original SGGS Gurmukhi verse is public domain. Import **only original Gurmukhi lines + factual raga/ang/writer/shabad metadata**; exclude BaniDB English translations, transliterations, notes, UI chrome, and other editorial matter (modern copyrighted content). |
| **Marathi Wikisource — *Abhangagatha*** | `https://mr.wikisource.org/wiki/नामदेव_अभंगगाथा`; MediaWiki API `pageid=5055`, latest `revid=173076` (2023-04-08T12:28:01Z, 106,878 bytes), 10 revisions total, earliest `revid=13646` (2016-10-10T14:56:03Z, 17,918 bytes) | 2027-01-01 | MediaWiki wikitext / HTML (UTF-8) | Snapshot `wikisource_abhangagatha.txt`: 106,878 bytes, sha256 `25a9242c795058f96f3b5ff309c08a198374435d92d6f9cea49ba0215a3fe666`. Contains **100 numbered entries** (`१`–`१००`, all present, no duplicates), 1,414 danda characters (`॥`). Templates include `साचा:प्रताधिकार मुक्त साहित्य` and `साचा:स्त्रोत नसलेली पाने`; categories include `वर्ग:प्रताधिकार मुक्त साहित्य-भारत`, `वर्ग:स्त्रोत नसलेली पाने`, `वर्ग:तपासणी करायचे साहित्य`, `वर्ग:नामदेव महाराज साहित्य`, `वर्ग:संतसाहित्य`. Only page in the Namdev category at probe time. **Gap:** no explicit source citation; only 100 abhangs, hence a **partial witness** (not the complete Gatha). No auth; standard Wikimedia API access. | Original Namdev abhangs are public domain; page carries PD-India templates/categories but lacks cited source. Treat as partial witness with provenance caveat; extract only original verse, strip wiki markup/templates/editorial prose, and cross-check/fallback to locked PD scan where needed (see `ANOM-0.2-002`). |
| **Archive.org — 1970 *Shri Namdev Gatha*** | `https://archive.org/details/Namdevgatha` (added 2020-10-28; `licenseurl` CC Public Domain Mark) and `https://archive.org/details/sant-namdev_202406` (added 2024-06-19; creator “The department of literature and tradition of Maharashtra”; metadata date `1970-11-01`; **no license field**). Same PDF `SantNamdev.pdf`: 205,610,264 bytes, sha1 `5adb020330f922291d65162e0c3c4b113ed49974`. OCR text `SantNamdev_djvu.txt`: 4,089,931 bytes, sha1 `2322c183b04660a025ff84580ba3b2cdcd6cc0c0`, sha256 `fd66157b75f4c47fa4160410a3f845751dcd2b419fe3d3c79b352445ea1418d7`; `sant-namdev_202406` OCR: 3,976,077 bytes, sha256 `b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7`. Item description links upstream `https://sahitya.marathi.gov.in/scans/Shri%20Namdev%20Gatha.pdf` (197 MB); that host failed DNS resolution in this environment on 2027-01-01 (Archive.org derivatives accessible without auth). | 2027-01-01 | PDF scan + DjVu OCR text (UTC-8 text, OCR noise present) | Front matter: *श्रीनामदेव गाथा*, Maharashtra State Literature and Culture Board, Mumbai; first published **9 November 1970**, reprints **1982** and **June 2008**. Structure from OCR: Marathi abhangs through `[२१०७]`; **Hindi Padavali pp. 805–872** (begins p. 807 at `[२१०८]` under `राग टोडी`, explicitly states it reproduces the Pune University / Dr Bhagirath Mishra edition with pad #15 excepted); **Kabir Granth Sahib pads pp. 862–865**; **Appendix A** family/other abhangs pp. 873–1012; **Appendix B** unpublished abhangs; **Appendix C** pilgrimage/indices/dictionaries. Full scan is large; OCR has substantial errors needing page-image repair. | Namdev originals are public domain, but 1970 government edition’s introductions, selection/arrangement, notes, appendices, and editorial prose are modern editorial matter still protected under India’s 60-year government-work term (1970 + 60; not expired before 2031). Archive.org PD Mark is **not** conclusive clearance for editorial matter. Use only as **access witness for public-domain Namdev original verse** with page-level refs; exclude all introductions, notes, appendices, modern translations, and editorial prose (see `ANOM-0.2-003`). |
| **Archive.org — older witness candidate** | `https://archive.org/details/sant-namdev-gatha` (`Sant Namdev gatha old`, Tattvavivechak; OCR title page shows 1894; no license field) | 2027-01-01 | DjVu OCR text | Snapshot `Namdev_gatha_old_djvu.txt`: 3,838,767 bytes, sha256 `2ab029bf67b008a8d71ba11f43a6113f7886a474a19424b362197145f423283a`. Not yet audited page-by-page; potential older PD fallback witness for Marathi verses. | Original verse likely public domain; scan/edition still needs copyright and OCR-quality verification before use. Do not count as locked source yet. |
| **Hindi Padavali — modern editions / online texts** | *Sant Namdeva ki Hindi Padavali*, ed. Bhagirath Mishra & Rajnarain Maurya, Poona University, pp. 77+132, Rs 15 (publication year **1964** per secondary references; to confirm). *The Hindi Padavali of Namdev*, Winand M. Callewaert & Mukund Lath, Motilal Banarsidass 1989, 430/438 pp, ISBN 9788120806078. Online pad texts: Kavishala (2020), Kavitakosh (2015), TransLiteral (2015, pads 1–229). | 2027-01-01 | Bibliographic/web probes; no cleared scan of the 1964 edition located | No accessible public-domain scan/OCR of the 1964 Hindi Padavali located on Archive.org or web probes. 1989 Callewaert & Lath is a modern critical edition/translation; online text pages lack clear provenance/license; no reuse rights assumed. The 1970 Gatha pp. 805–872 reproduces the 1964 edition with one exception and is the only located full-text witness for Hindi pad originals. **No public-domain witness for Vol. 4 appendix identified** (see `ANOM-0.2-004`, `ANOM-0.2-005`, `ANOM-0.2-007`). | Modern editions/translations/commentary are copyrighted and excluded. Original Hindi pads by Namdev are public domain; extract only original verse from a cleared witness with page-level provenance. |
| **Other Archive.org items screened** | `sant-namdev_202509`; `001SantNaamDevachiAbhangGathaMarathi`; `sant-namdev-hindi-l.-g.-jog`; `Namdev` (modern English monograph) | 2027-01-01 | Metadata / item listing | No clear license fields; `sant-namdev-hindi-l.-g.-jog` is a modern NBT Hindi book and `Namdev` a modern English monograph with copyrighted translations/editorial matter; multi-part `001SantNaamDevachiAbhangGathaMarathi` not verified. | Excluded from import pool unless later cleared for original verse only; modern translations/editorial prose excluded. |

### Copyright rules for later phases

- **Import:** Namdev original verse plus factual metadata (raga, ang, page, numbering, source ref/revision/URL, SHA-256).
- **Exclude:** modern translations/transliterations, introductions, notes, commentary, editorial prose, non-Namdev appendices, wiki markup/prose, and BaniDB UI/English fields. Archive PD Mark does not cover the 1970 edition’s editorial matter.
- **Author fresh:** all glosses, translations, commentary, themes, tags, and descriptions (`content_origin: authored_fresh`); do not adapt modern translations or editor prose.
- **Lock provenance:** add only captured/locked snapshots to `data/namdev/provenance_manifest.json` in later steps; none created in 0.2.

### Fallback witness policy

- **SGGS:** Use BaniDB v2 for original Gurmukhi verse and raga/ang metadata; retry/cache within the 100 req/min limit. If the 60-vs-61 or attribution gap remains in Phase 2, cross-check a locked public-domain SGGS scan and log differences; never copy BaniDB translations/notes or silently change counts.
- **Wikisource Abhangagatha:** Treat revid `173076` as a partial PD-India witness (100 abhangs, source uncited). For missing or uncertain text, use a locked PD scan of the 1970 Gatha or older 1894 witness for original Marathi verse with page-level refs; exclude editorial prose/notes and log unresolved items.
- **Hindi Padavali + Vol. 4 appendix:** Use 1970 Gatha pp. 805–872 only as a partial witness for original Namdev pads, verified against page images and SHA-256 locked; exclude editorial frontmatter/notes/commentary, Kabir pads, and Appendices A–C. Vol. 4 appendix remains unidentified: resolve/clear before Phase 4 or mark blocked; do not invent or substitute text. Caches/PDFs/OCR stay gitignored.
- **General:** log blocked/partial gaps in `ANOMALIES.jsonl`, keep page-level provenance, and never substitute modern translations/editorial prose or change counts without review.

### Open source gaps logged in Step 0.2

- `ANOM-0.2-001` — SGGS BaniDB witness yields 60 shabads / 699 lines vs canonical 61; ang 1293 has no writer-13 lines (`open`; reconcile in Phase 2).
- `ANOM-0.2-002` — Wikisource page lacks source citation and contains only 100 numbered abhangs (`accepted` partial witness with caveat/fallback).
- `ANOM-0.2-003` — Archive.org 1970 Gatha license/PD Mark does not clear modern editorial matter; government edition term unresolved for editorial content (`accepted` with strict verse-only extraction and exclusions).
- `ANOM-0.2-004` — No public-domain scan/OCR of Hindi Padavali (1964 edition or earlier) located (`open`; Phase 4 witness decision required).
- `ANOM-0.2-005` — “Vol. 4 appendix” source/witness not identified in probes or 1970 Gatha contents (`open`; clarify before Phase 4).
- `ANOM-0.2-006` — BaniDB API transient `IncompleteRead` and 100 req/min rate limit (`accepted`; retries/caching, request budgeting).
- `ANOM-0.2-007` — Modern Hindi Padavali editions and online pad texts have no clear reuse rights (`excluded`; only original verse from cleared PD witness).

### 2027-01-01 — Step 0.2: Source access and copyright audit

- Actions: probed BaniDB API v2 (SGGS writer 13, angs, search, OpenAPI), Marathi Wikisource MediaWiki API/page snapshot/revisions/categories/templates, Archive.org metadata and OCR derivatives for 1970 *Shri Namdev Gatha* and older witness, and bibliographic/web availability for Hindi Padavali editions and online pad collections; verified copyright/exclusion rules and documented fallback witness policy.
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json` (logs only).
- Existing site/corpus files changed: none; no tracked snapshots, PDFs, OCR dumps, or provenance entries added.
- Anomalies logged: 7 (`ANOM-0.2-001` through `ANOM-0.2-007`); 3 open, 3 accepted with documented constraints, 1 excluded. Critical unresolved items: SGGS 60-vs-61 reconciliation; Hindi Padavali public-domain witness; Vol. 4 appendix identity/witness.
- Verification: probe counts/hashes recorded above; source snapshots kept only in `/tmp/opencode/namdev-probe/`; `git diff --check` and working-tree scope checked.
- State: step `0.2` completed; next pending step `0.3` (freeze public identity and integration defaults review).
- Follow-up: simplified copyright/fallback policy wording; import/exclusion rules, anomalies, and state unchanged.

## Public Identity and Integration Defaults (Step 0.3)

- Recorded timestamp: `2027-01-01T11:00:59Z`
- Scope: confirm default public identity, genres/labels, appendix scope naming, content volume names, route examples, gitignore rules, and first-pass provenance inventory without creating Namdev site data or altering existing six-poet/three-stotra files.

### Confirmed public identity defaults

| Field | Frozen default | Notes |
|---|---|---|
| Public poet ID / slug | `sant-namdev` | Matches `sant-kabir` / `sant-ravidas`; hub card appended last in `data/hub_manifest.js` in Phase 7. |
| Hindi display name | `संत नामदेव` | Matches `docs/NAMDEV_PLAN.md` §3.3 (`poet_name`). |
| English display name | `Sant Namdev` | SGGS context notes attribution `Bhagat Namdev Ji` where applicable. |
| Emblem (provisional) | `ना` | Unique vs existing emblems (`ब`, `र`, `फ`, `मी`, `क`, `सा`); era/color/accent/quote/description finalized in Phase 7 from verified originals. |
| Pipeline directories | `scripts/namdev/`, `data/namdev/`, `content/namdev/` | Internal workspace paths per `docs/NAMDEV_PLAN.md` §2.1 & §3.1. |
| Gitignored cache dirs | `data/namdev/.cache/`, `scripts/namdev/.cache/` (plus `cache/`, `downloads/`, `scans/`, `ocr/`) | Raw downloads, PDFs, DjVu/OCR dumps, SQLite, images, archives stay outside git. |
| Site data paths (planned, not created yet) | `data/site/poets/sant-namdev/manifest.json`, `manifests/<shard>.json`, `works/<uid>.json`; `data/site/search/sant-namdev.json`, `search/sant-namdev/<shard>.json` | Additive sharded contract per `docs/NAMDEV_PLAN.md` §3.4–3.5; existing six poets keep flat files. |

### Genre IDs, labels, source families, and UID grammar

| Genre ID | Hindi label | Source family | UID grammar | Scope default | Status |
|---|---|---|---|---|---|
| `shabad` | `आदि ग्रंथ शब्द` | `sggs` | `namdev_shabad_<n>` | `canonical_core` | Provisional count pending `ANOM-0.2-001` (60 vs 61). |
| `abhang` | `अभंग` | `wikisource_abhangagatha` (+ locked PD fallback once cleared) | `namdev_abhang_<n>` | `canonical_core` | Provisional count pending Phase 3 extraction/PD fallback (`ANOM-0.2-002`). |
| `padavali` | `हिंदी पदावली` | `hindi_padavali` | `namdev_padavali_<n>` | `canonical_core` | Provisional count pending `ANOM-0.2-004` (PD witness decision). |
| `padavali` (appendix scope) | `हिंदी पदावली` (group: `परिशिष्ट (खंड 4)`) | `padavali_v4_appendix` | `namdev_padavali_appendix_<n>` (provisional) | `supplemental_padavali_v4_appendix` | Conditional — blocked pending source identification (`ANOM-0.2-005`). |

- Note: `shabad` / `"आदि ग्रंथ शब्द"` matches `sant-ravidas` and `sant-kabir`. Exact counts, canonical ordering, and single-vs-collection grouping remain provisional until Phase 5 `census.json` freeze.

### Appendix scope naming

Follows the existing `SCOPE_LABELS` / `supplemental_*` pattern in `scripts/site/build_site_data.py` without modifying existing Kabir scopes:

- `canonical_core` → `"मुख्य संकलन (canonical कोर)"` (reused from existing `build_site_data.py`) — main SGGS, Abhangagatha, and main Hindi Padavali works.
- `supplemental_padavali_v4_appendix` → `"परिशिष्ट पदावली (खंड 4 पूरक)"` (proposed Namdev label for Phase 7) — isolated Vol. 4 appendix entries within `genre: "padavali"`, `group_id: "appendix-v4"`, `group_label: "परिशिष्ट (खंड 4)"`, counted separately from main Padavali totals.
- Do not merge Vol. 4 appendix into `canonical_core` or confuse it with 1970 Gatha Appendices A–C (excluded modern editorial/other-author material per `ANOM-0.2-003` and `ANOM-0.2-005`).

### Content volume names (planned, not generated yet)

Follows the existing `Sant_<Poet>_<Section>_Trilingual.md` pattern under `content/namdev/`:

- `content/namdev/Sant_Namdev_Shabad_Trilingual.md` — SGGS hymns
- `content/namdev/Sant_Namdev_Abhang_Trilingual.md` — Abhangagatha (Phase 5 may split into deterministic suffixed parts if volume size warrants it)
- `content/namdev/Sant_Namdev_Padavali_Trilingual.md` — main Hindi Padavali
- `content/namdev/Sant_Namdev_Padavali_Appendix_V4_Trilingual.md` — conditional; emitted only if Vol. 4 appendix is identified, cleared, and approved (`ANOM-0.2-005`)

### Hash-SPA route examples (existing router unchanged)

- `#/sant-namdev/` — poet landing (catalog `directory` metadata only; no manifest shard fetch)
- `#/sant-namdev/shabad/` — SGGS shabad genre browse
- `#/sant-namdev/shabad-1` — single SGGS shabad reader (`namdev_shabad_1`)
- `#/sant-namdev/abhang/` — Abhang genre browse
- `#/sant-namdev/abhang-1` — abhang work reader or collection TOC (shape frozen in Phase 5)
- `#/sant-namdev/abhang-1/1` — first composition reader if `abhang-1` is a collection work
- `#/sant-namdev/padavali/` — Hindi Padavali browse (appendix entries remain under `padavali` with separate `supplemental_padavali_v4_appendix` / `appendix-v4` filter)
- `#/sant-namdev/padavali-1` — Padavali work reader or collection TOC
- `#/sant-namdev/padavali-1/1` — first composition reader if `padavali-1` is a collection work
- `#/sant-namdev/?view=all` — all-works view (loads remaining shards on demand)

### First-pass provenance manifest (`data/namdev/provenance_manifest.json`)

All 7 entries correspond strictly to ephemeral probe snapshots currently present and freshly SHA-256/SHA-1 verified in `/tmp/opencode/namdev-probe/` on `2027-01-01T11:00:59Z`. Every entry is marked `lock_status: "probe_ephemeral"`, `ephemeral: true`, `reverify_before_lock: true` and must be re-verified or re-fetched into gitignored cache before locking in Phases 2–4. No entry was invented for `SantNamdev.pdf` (metadata-only reference, not downloaded locally) or for unidentified `padavali_v4_appendix`.

| Provenance ID | Local probe file | Bytes | SHA-256 | Role / status |
|---|---|---:|---|---|
| `banidb_openapi_v2` | `banidb_openapi.json` | 48,272 | `4b0d81cd0aa778430cf7563230058d50fd9f1acdf096b3492bee4140318afcbc` | `api_spec` / `accepted_reference` (declares NPOSL license) |
| `sggs_banidb_writer13_search` | `sggs_namdev_search.json` | 1,155,633 | `ebba0360fc7789062e80d19add12b276f8565745105cbc4b54413135c82a5d31` | `probe_search_index` / contains excluded `translation`, `transliteration` fields |
| `sggs_banidb_writer13_ang_lines` | `sggs_namdev_ang_lines.json` | 297,423 | `7637ec0b75926b7cf3119e98259e53a2feae2fa9f5a332f4bf3f12939e8fdb1f` | `probe_verse_witness` / 699 lines, 60 shabads, 33 angs, 18 raags, `writerId=13` |
| `wikisource_mr_abhangagatha_rev173076` | `wikisource_abhangagatha.txt` | 106,878 | `25a9242c795058f96f3b5ff309c08a198374435d92d6f9cea49ba0215a3fe666` | `probe_partial_witness` / 100 abhangs, uncited; `revid=173076` |
| `archive_1970_gatha_namdevgatha_djvu` | `SantNamdev_djvu.txt` | 4,089,931 | `fd66157b75f4c47fa4160410a3f845751dcd2b419fe3d3c79b352445ea1418d7` | `probe_ocr_derivative` / 1970 Gatha OCR; editorial matter excluded |
| `archive_1970_gatha_202406_djvu` | `SantNamdev_202406_djvu.txt` | 3,976,077 | `b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7` | `probe_ocr_derivative` / alternate 1970 OCR; editorial matter excluded |
| `archive_old_gatha_djvu` | `Namdev_gatha_old_djvu.txt` | 3,838,767 | `2ab029bf67b008a8d71ba11f43a6113f7886a474a19424b362197145f423283a` | `probe_ocr_candidate` / older 1894 Tattvavivechak candidate, unaudited |

### `.gitignore` hygiene updates

Added targeted Namdev rules covering cache/staging dirs (`data/namdev/.cache/`, `scripts/namdev/.cache/`, `data/namdev/cache/`, `scripts/namdev/cache/`, `data/namdev/downloads/`, `data/namdev/scans/`, `data/namdev/ocr/`) and binary/transient extensions scoped under `data/namdev/` and `scripts/namdev/` (`.pdf`, `.djvu`, `*_djvu.txt`, `.ocr.txt`, `.sqlite`, `.sqlite3`, `.db`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.tif`, `.tiff`, `.zip`, `.tar`, `.tar.gz`, `.gz`). Tracked JSON/JS/Markdown files remain unignored.

### 2027-01-01 — Step 0.3: Freeze public identity and integration defaults review

- Actions: confirmed public poet ID (`sant-namdev`), genre IDs/labels (`shabad`, `abhang`, `padavali`), appendix scope naming (`supplemental_padavali_v4_appendix` / `group_id: appendix-v4`), content volume names (`content/namdev/Sant_Namdev_*_Trilingual.md`), and hash-SPA route examples; re-verified all 7 ephemeral probe snapshots in `/tmp/opencode/namdev-probe/` (bytes, SHA-256, SHA-1) and created first-pass `data/namdev/provenance_manifest.json`; added 41 targeted Namdev `.gitignore` patterns (7 dirs + 34 scoped extensions); logged 2 accepted informational findings (`ANOM-0.3-001`, `ANOM-0.3-002`).
- Files changed: `.gitignore`, `data/namdev/provenance_manifest.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none (28/28 baseline file hashes identical to Step 0.1).
- Verification: `provenance_manifest.json` 7/7 snapshots hash-verified (no missing/extra); `ANOMALIES.jsonl` 9 rows valid (`3 open`, `5 accepted`, `1 excluded`); `.gitignore` check 19 ignored / 7 unignored; `build_site_data.py --check` PASS (`1692 works, 5095 compositions, 27238 lines, 1689 files`); `verify_site_structure.py` PASS (`6 poets, 3 stotras, 3495 collection entries checked`); `git diff --check` PASS.
- State: step `0.3` completed; next pending step `0.4` (Checkpoint 0 final). Pausing for user review before `0.4`.

## Checkpoint 0 (Final) — Phase 0 Exit Review (Step 0.4)

- Checkpoint timestamp: `2027-01-01T11:07:18Z`
- Phase 0 steps completed: `0.1` (baseline audit), `0.2` (source/copyright audit), `0.3` (defaults, first-pass provenance, `.gitignore`), `0.4` (Checkpoint 0 final).
- Branch / baseline: `kabir-plan-a` tracking `origin/main`; only 7 files changed across `47114b0..HEAD`, all strictly within Phase 0 scope (`.gitignore`, `AGENTS.md`, `docs/NAMDEV_PLAN.md`, `data/namdev/provenance_manifest.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`).

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| No Namdev site/pipeline data published | PASS | All 11 target paths absent (`data/site/poets/sant-namdev`, `data/site/search/sant-namdev*`, `data/namdev/{raw,canonical,curated,namdev_*,repair_map.json}`, `content/namdev`); `data/namdev/` contains only `provenance_manifest.json`. |
| Forbidden-artifact hygiene | PASS | `0` forbidden tracked files in `git ls-files`; tracked Namdev files limited to `data/namdev/provenance_manifest.json` and `scripts/namdev/logs/{ANOMALIES.jsonl,REPO_AUDIT.md,STATE.json}`. |
| Baseline file invariance | PASS | `28/28` frozen baseline SHA-256 hashes identical to Step 0.1. |
| Provenance manifest integrity | PASS | `7/7` ephemeral probe snapshots in `/tmp/opencode/namdev-probe/` match recorded bytes, SHA-256, and SHA-1 (`lock_status: "probe_ephemeral"`, `0` locked witnesses). |
| Anomaly ledger integrity | PASS | `9` rows valid (`3 open`, `5 accepted`, `1 excluded`), `0` unexplained anomalies. |
| `python3 scripts/site/build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `python3 scripts/site/verify_site_structure.py` | PASS | `1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked`. |
| `python3 scripts/audit_all_translations.py --summary` | PASS | `1692/1692` works across `6` poets (`bulleh_shah` 351, `sant_ravidas` 208, `sheikh_farid` 134, `meerabai` 418, `kabir` 563, `saami` 18); `6 passed, 0 failed`. |
| `python3 scripts/verify_entire_archive.py` | PASS | Delegated whole-site gate: `6 passed, 0 failed`. |
| `git diff --check` | PASS | Clean (no whitespace errors). |

### Source disposition & copyright firewall summary

- **SGGS (`sggs`):** Public-domain Gurmukhi original verse + factual raga/ang/writer/shabad metadata via BaniDB v2 (NPOSL attribution noted per `ANOM-0.3-002`; rate-limit/retry per `ANOM-0.2-006`). Modern `translation`/`transliteration` fields in `sggs_namdev_search.json` are excluded from import. Open gap: `ANOM-0.2-001` (60 shabads / 699 lines vs canonical 61; ang 1293 discrepancy).
- **Marathi Wikisource (`wikisource_abhangagatha`):** `revid=173076` (100 numbered abhangs) accepted as a partial uncited PD-India witness (`ANOM-0.2-002`); MediaWiki templates, categories, empty `[[\u200e]]` link, and LRM marks (`ANOM-0.3-001`) must be stripped in Phase 3; locked PD scan fallback needed for complete corpus.
- **Hindi Padavali (`hindi_padavali`):** Modern editions/online sites excluded (`ANOM-0.2-007`). 1970 *Shri Namdev Gatha* OCR derivatives are verse-only access witnesses with modern editorial matter, introductions, notes, Kabir pads, and Appendices A–C excluded (`ANOM-0.2-003`). Open gap: `ANOM-0.2-004` (no PD scan/OCR of 1964 edition or earlier located).
- **Vol. 4 appendix (`padavali_v4_appendix`):** Unidentified (`ANOM-0.2-005`); no raw data or provenance entry created; must be identified/cleared before Phase 4.
- **Authorship rule:** Only Namdev original verse and factual metadata imported; all glosses, line translations, poetic translations, commentary, themes, and tags authored fresh (`content_origin: "authored_fresh"`).

### 2027-01-01 — Step 0.4: Checkpoint 0 (final)

- Actions: verified Phase 0 exit criteria across git scope (`47114b0..HEAD`), absent Namdev published/pipeline paths, forbidden tracked files, 7/7 probe manifest hashes, 9/9 explained anomalies, 28/28 frozen baseline hashes, and all four whole-site verification gates; recorded Checkpoint 0 summary and advanced `STATE.json` atomically to `current_phase: "1"`, `current_step: "1.1"` (`status: "pending"`, paused for user review).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 0**, then **1.1 — Implement state/control plane** (`scripts/namdev/state.py`).

### 2027-01-01 — Step 1.1: Implement state/control plane

- Prerequisite: user approved Checkpoint 0 (`apptove`), authorizing Phase 1.
- Actions: added stdlib-only `scripts/namdev/state.py` (frozen `STATE.json` v1 schema, canonical base step & Phase 6 wave step progression validation, atomic temp+`fsync`+`os.replace` writes with temp cleanup and sdcard-safe directory-`fsync` fallback, gate recording, strict refusal to advance on failed gate/skipped step/active blocker, blocker mark/clear lifecycle, atomic `ANOMALIES.jsonl` validation/append with duplicate-ID guard, `--validate`/`--summary` CLI), `scripts/namdev/__init__.py`, and `scripts/namdev/tests/test_state.py` (11 unit tests).
- Files changed: `scripts/namdev/__init__.py`, `scripts/namdev/state.py`, `scripts/namdev/tests/test_state.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`9` total: `3 open`, `5 accepted`, `1 excluded`).
- Verification: `py_compile` PASS; `python3 scripts/namdev/state.py --validate --summary` PASS (`phase=1, step=1.1, status=pending, completed=4; anomalies=9`); `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py' -v` PASS (`11/11` in `0.227s`); `git diff --check` PASS.
- State: step `1.1` completed via `state.complete_step` + `state.save_state`; next pending step `1.2` (`schema.py` and `audit_guard.py`).

### 2027-01-01 — Step 1.2: Canonical schema and ID policy

- Actions: added stdlib-only `scripts/namdev/schema.py` (identity/genre/scope/source-family constants matching frozen Step 0.3 defaults, UID & composition-ID grammar including `namdev_padavali_appendix_<n>`, raw verse validator blocking leaked authored/editorial fields and requiring SGGS Gurmukhi witness + raga, canonical/curated work and collection `compositions[]` validators aligned with `renderReaderExtras` `kind`/`text`/`note`/`source_ref`, line/gloss/line-translation alignment and script-leakage guards, global `canonical_order` and `(genre, id)` route-collision checks, and provenance manifest/entry validators supporting both `probe_ephemeral` and `locked`), `scripts/namdev/audit_guard.py` (forbidden-artifact detection matching `.gitignore`, git tracked/staged/working-tree hygiene scanner, SHA-256/SHA-1 snapshot verification, record-to-provenance hash/family/disposition lock checks, and `--hygiene`/`--provenance` CLI), and `scripts/namdev/tests/test_schema_and_guard.py` (8 new tests).
- Files changed: `scripts/namdev/schema.py`, `scripts/namdev/audit_guard.py`, `scripts/namdev/tests/test_schema_and_guard.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`9` total: `3 open`, `5 accepted`, `1 excluded`).
- Verification: `py_compile` PASS; `python3 scripts/namdev/audit_guard.py --hygiene --provenance` PASS (`0` forbidden artifacts, `7/7` probe snapshots verified; `--require-locked` rightly exits 1 while ephemeral); `python3 scripts/namdev/state.py --validate` PASS; `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py' -v` PASS (`19/19` in `1.314s`); `git diff --check` PASS.
- State: step `1.2` completed via `state.complete_step` + `state.save_state`; next pending step `1.3` (freeze sharded site contract and generator plan).

### 2027-01-01 — Step 1.3: Freeze sharded site contract and generator plan

- Actions: inspected live `data/site/catalog.js`, `data/site/poets/sant-kabir/manifest.json`, `data/site/search/sant-kabir.json`, and `data/site/site_report.json` shapes plus `build_site_data.py` search extractors; added `scripts/namdev/shard_contract.py` (frozen byte budgets, `poet_manifest_index` / manifest shard / `poet_search_index_shards` / search shard / work chunk / catalog poet & `directory` validators, `detect_manifest_kind`/`detect_search_kind` flat-vs-sharded discriminators, non-overlapping ID-range & `sha256[:12]` URL version checks, exact-once `validate_search_union`, end-to-end `validate_sharded_bundle`), `docs/NAMDEV_SHARDING_CONTRACT.md` (exact JSON shapes, budgets, appendix scope/group additions, flat-manifest fallback policy, and Phase 7 checklists for `build_site_data.py`, `verify_site_structure.py`, and `assets/js/app.js`), and `scripts/namdev/tests/test_shard_contract.py` (6 new tests).
- Files changed: `scripts/namdev/shard_contract.py`, `docs/NAMDEV_SHARDING_CONTRACT.md`, `scripts/namdev/tests/test_shard_contract.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`9` total: `3 open`, `5 accepted`, `1 excluded`).
- Verification: `py_compile` PASS; live flat compatibility check PASS (`6` catalog poets, `sant-kabir` manifest/search flat); `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py' -v` PASS (`25/25` in `1.794s`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `7/7` verified); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `1.3` completed via `state.complete_step` + `state.save_state`; next pending step `1.4` (pipeline skeleton and golden fixtures).

### 2027-01-01 — Step 1.4: Pipeline skeleton and golden fixtures

- Actions: added verifier skeleton `scripts/namdev/verify_namdev.py` (`--hygiene [--strict]`, `--provenance [--strict]`, `--strict --summary` readiness check, plus reusable `validate_repair_entry` and `validate_reconciliation_entry` helpers), 8 golden JSON fixtures under `scripts/namdev/tests/fixtures/` (`sggs_rahaao_fixture.json`, `marathi_abhang_fixture.json`, `ocr_repair_fixture.json`, `duplicates_variants_fixture.json`, `appendix_scope_fixture.json`, `shard_boundary_fixture.json`, `provenance_mismatch_fixture.json`, `forbidden_artifacts_fixture.json`), and `scripts/namdev/tests/test_golden_fixtures.py` (9 new tests).
- Files changed: `scripts/namdev/verify_namdev.py`, `scripts/namdev/tests/fixtures/*.json` (8 files), `scripts/namdev/tests/test_golden_fixtures.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`9` total: `3 open`, `5 accepted`, `1 excluded`).
- Verification: `py_compile` PASS; `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py' -v` PASS (`34/34` in `2.742s`); `verify_namdev.py --hygiene --strict` PASS (`0` forbidden artifacts); `verify_namdev.py --provenance --strict` rightly exited `1` (`probe_ephemeral`); `verify_namdev.py --strict --summary` rightly exited `1` (`8` required corpus artifacts absent); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `1.4` completed via `state.complete_step` + `state.save_state`; next pending step `1.5` (Checkpoint 1 final).

## Checkpoint 1 (Final) — Phase 1 Exit Review (Step 1.5)

- Checkpoint timestamp: `2027-01-01T11:31:13Z`
- Phase 1 steps completed: `1.1` (`state.py` + atomic/gate tests), `1.2` (`schema.py`, `audit_guard.py` + tests), `1.3` (`shard_contract.py`, `docs/NAMDEV_SHARDING_CONTRACT.md` + tests), `1.4` (`verify_namdev.py` skeleton, 8 golden JSON fixtures + tests), `1.5` (Checkpoint 1 final).
- Scope (`3c7abd5..HEAD`): **21 files**, strictly under `scripts/namdev/` and `docs/NAMDEV_SHARDING_CONTRACT.md`. Zero existing six-poet, three-stotra, generator, or frontend files modified.

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| Phase 1 scope (`3c7abd5..HEAD`) | PASS | `21` files, all under `scripts/namdev/` or `docs/NAMDEV_SHARDING_CONTRACT.md`. |
| No Namdev published/pipeline data | PASS | `data/namdev/` contains only `provenance_manifest.json`; site/content Namdev paths absent. |
| Baseline file invariance | PASS | `28/28` frozen baseline SHA-256 hashes identical to Step 0.1. |
| `python3 -m py_compile` (10 modules/tests) | PASS | Clean compilation across `scripts/namdev/*.py` and `scripts/namdev/tests/*.py`. |
| `python3 scripts/namdev/state.py --validate` | PASS | `phase=1, step=1.5, status=pending, completed=8; anomalies=9`. |
| `python3 scripts/namdev/verify_namdev.py --hygiene --strict` | PASS | `0` forbidden Namdev artifacts. |
| `python3 scripts/namdev/audit_guard.py --hygiene --provenance` | PASS | `0` violations, `7/7` ephemeral probe snapshots verified. |
| `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py'` | PASS | `34/34` tests in `1.999s` (state, schema, guard, shard contract, 8 golden fixtures, pre-data strict failures). |
| `python3 scripts/site/build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `python3 scripts/site/verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `git diff --check` | PASS | Clean (no whitespace errors). |

### Phase 1 deliverables ready for Phase 2–7

- Control plane: `scripts/namdev/state.py` (atomic writes, step-progression & failed-gate refusal, blocker lifecycle, atomic anomaly append).
- Schema & copyright firewall: `scripts/namdev/schema.py` (UID grammar, raw editorial-leakage ban, SGGS Gurmukhi witness preservation, 1:1 alignment, `authored_fresh` enforcement, provenance lock validation).
- Hygiene & hash guard: `scripts/namdev/audit_guard.py` (forbidden artifact scanner + SHA-256/SHA-1 lock & record-hash verification).
- Sharding contract: `scripts/namdev/shard_contract.py` + `docs/NAMDEV_SHARDING_CONTRACT.md` (budgets, flat-manifest fallback, Phase 7 checklists).
- Verifier skeleton & fixtures: `scripts/namdev/verify_namdev.py` + 8 golden fixtures under `scripts/namdev/tests/fixtures/`.

### 2027-01-01 — Step 1.5: Checkpoint 1 (final)

- Actions: verified Phase 1 scope, absent published Namdev data, 28/28 baseline hashes, all 10 Python modules/tests compiled, state/hygiene/provenance checks, 34/34 unit tests, `build_site_data.py --check`, `verify_site_structure.py`, and `git diff --check`; advanced `STATE.json` atomically to `current_phase: "2"`, `current_step: "2.1"` (`status: "pending"`, paused for user review).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 1**, then **2.1 — Lock SGGS witness** (also note open `ANOM-0.2-001` 60-vs-61 reconciliation scheduled for Phase 2).

### 2027-01-01 — Step 2.1: Lock SGGS witness

- Prerequisite: user approved Checkpoint 1 (`continue`), authorizing Phase 2.
- Actions:
  - Re-fetched all **33 SGGS angs** (`345, 485, 486, 525, 656, 657, 692–694, 718, 727, 857–858, 873–875, 972–973, 988, 1105, 1163–1167, 1195–1196, 1252–1253, 1292, 1318, 1350–1351`) from BaniDB `/v2/angs/{pageNo}` with polite pacing (`0.35s` sleep + retry/backoff), saving **only** `writerId=13` Gurmukhi `unicode` lines and factual metadata (`ang`, `shabadId`, `verseId`, `lineNo`, `raag`, `writer`; zero modern translations/transliterations/larivaar/visraam) to gitignored `data/namdev/.cache/sggs_banidb_writer13_locked.json` (`346,601` bytes, sha256 `5761995ddac0c85e0f275c2b7d45b2942f892238ed793c2e7c5ccff5f16ce156`, sha1 `13041ac9492f36adacf9e1351e4943a042aa7e68`).
  - Confirmed exact 699-line parity with Step 0.2 probe.
  - **Resolved `ANOM-0.2-001` (60 vs 61) via `ANOM-2.1-001`:** end-marker scan across all 60 BaniDB `shabadId`s found exactly one merged entry — **`shabadId=2754` (Raag Todee, Ang 718)** contains two complete hymns ending at `verseId=30799` (`॥੨॥੧॥`) and `verseId=30805` (`॥੨॥੨॥`), followed by `shabadId=2755` (`॥੪॥੩॥`). Splitting `2754` yields **61 canonical SGGS Namdev hymns** (`1+5+2+3+5+3+2+1+7+4+3+1+12+3+3+2+1+3 = 61`, 699 lines, 33 angs, 18 raags).
  - Checked Ang `1375–1376` (*Salok Bhagat Kabir Ji* #212–213, `shabadId=5180`): BaniDB tags both `writerId=12` (Kabir); already live in `sant-kabir` (`kabir_salok_212`, `kabir_salok_213`) with `attribution.author="Nama"`. Logged as `ANOM-2.1-002` (`accepted`; excluded from Namdev's 61 shabads to preserve baseline and avoid cross-poet duplication).
  - Locked `sggs_banidb_writer13_locked` in `data/namdev/provenance_manifest.json` (now `8` entries: `1 locked`, `7 probe_ephemeral`); updated `scripts/namdev/tests/test_schema_and_guard.py` count assertion accordingly.
  - Added deterministic `scripts/namdev/extract_sggs_candidates.py` and generated `data/namdev/canonical/sggs_candidates.json` (`61` candidates `namdev_shabad_1..61`).
- Files changed: `data/namdev/provenance_manifest.json`, `data/namdev/canonical/sggs_candidates.json`, `scripts/namdev/extract_sggs_candidates.py`, `scripts/namdev/tests/test_schema_and_guard.py`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`. (Gitignored cache: `data/namdev/.cache/sggs_banidb_writer13_locked.json`.)
- Existing site/corpus files changed: none.
- Anomalies: `3` appended (`ANOM-2.1-001` resolved `ANOM-0.2-001`; `ANOM-2.1-002` accepted extra-attribution Kabir saloks #212–213; `ANOM-2.1-003` accepted `headers=[]` metadata note). Ledger totals: `12` rows (`3 open` raw rows, of which `ANOM-0.2-001` is resolved by `ANOM-2.1-001`, leaving `2` unresolved open gaps: `ANOM-0.2-004`, `ANOM-0.2-005`; `7 accepted`, `1 resolved`, `1 excluded`).
- Verification: `py_compile` PASS; `extract_sggs_candidates.py --check` PASS (`61 hymns from 60 BaniDB IDs, 699 lines, 33 angs, 18 raags`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `8/8` verified); `state.py --validate` PASS; `unittest discover` PASS (`34/34` in `2.555s`); `git diff --check` PASS.
- State: step `2.1` completed via `state.complete_step` + `state.save_state`; next pending step `2.2` (parse 61 SGGS hymns into `data/namdev/raw/sggs.json`).

### 2027-01-01 — Step 2.2: Parse 61 SGGS hymns

- Actions: audited all 66 unique non-ASCII codepoints across the 699 locked Gurmukhi lines (catching `U+0A72` IRI sequence `ਜਾੲਂੀ`, `U+0A75` yakash `ਉਜੵਾਰਾ`, 12 `U+0A51` udaat cases including `ਚੀਨਿੑ`/`ਚੜਿੑਓ`, and 5 `BINDI+II` ordering cases like `ਗਨਂੀ`); implemented deterministic `scripts/namdev/parse_sggs.py` (`--check` supported, splits `shabadId=2754` at `verseId=30799` per `ANOM-2.1-001`, preserves `gurmukhi_lines`, maps 18 `RAAG_DEVANAGARI` labels, tracks exact `rahaao_indices` with word-boundary regex excluding verb `रहाउगो`, validates every record via `schema.validate_raw_record` and `audit_guard.verify_record_source_hashes(..., require_locked=True)`); generated `data/namdev/raw/sggs.json` (`210,267` bytes, sha256 `4f00f40a61eb06edc96f891d7901c01f16a97ebc970f5e7d77edbb4df0a8ef8e`); updated `test_golden_fixtures.py` pre-data readiness assertion to use an isolated empty temp directory now that `raw/sggs.json` exists.
- Files changed: `scripts/namdev/parse_sggs.py`, `data/namdev/raw/sggs.json`, `scripts/namdev/tests/test_golden_fixtures.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`12` rows: `2` unresolved open gaps `ANOM-0.2-004`/`ANOM-0.2-005`, `ANOM-0.2-001` resolved by `ANOM-2.1-001`, `7` accepted, `1` resolved, `1` excluded).
- Verification: `py_compile` PASS; `parse_sggs.py --check` PASS (`61 hymns, 699 lines, 33 angs, 18 raags, 61 rahaao lines`, zero Gurmukhi leakage, zero ASCII digits, exactly 1 rahaao marker per hymn); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `8/8` verified); `state.py --validate` PASS; `unittest discover` PASS (`34/34` in `2.026s`); `git diff --check` PASS.
- State: step `2.2` completed via `state.complete_step` + `state.save_state`; next pending step `2.3` (normalize, cross-check, golden tests for parsed SGGS).

### 2027-01-01 — Step 2.3: Normalize, cross-check, and test SGGS

- Actions: audited `data/namdev/raw/sggs.json` for normalization (NFC, trimmed, single-spaced, pure Devanagari + space across all 699 lines), global uniqueness (`699/699` `verse_ids`, `61/61` first lines, `61/61` `source_refs`), and pairwise internal similarity (zero pairs `>= 0.45`); added golden fixture `scripts/namdev/tests/fixtures/sggs_transliteration_fixture.json` (18 edge-case pairs, 18-raag counts, `Raag Todee` split spec, `रहाउगो` non-marker check) and `scripts/namdev/tests/test_sggs.py` (5 new tests covering transliteration edge cases, live schema/counts/lock, candidate cross-check & `2754` split, zero internal duplication, and byte-identical deterministic regeneration SHA-256).
- Files changed: `scripts/namdev/tests/fixtures/sggs_transliteration_fixture.json`, `scripts/namdev/tests/test_sggs.py`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: none added (`12` rows; `2` unresolved open gaps `ANOM-0.2-004`, `ANOM-0.2-005`).
- Verification: `py_compile` PASS; `extract_sggs_candidates.py --check` PASS; `parse_sggs.py --check` PASS; `unittest discover` PASS (`39/39` in `4.484s`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `8/8` verified); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `2.3` completed via `state.complete_step` + `state.save_state`; next pending step `2.4` (Checkpoint 2 final).

## Checkpoint 2 (Final) — Phase 2 Exit Review (Step 2.4)

- Checkpoint timestamp: `2027-01-01T11:44:07Z`
- Phase 2 steps completed: `2.1` (lock SGGS witness, resolve `ANOM-0.2-001`, extract 61 candidates), `2.2` (`parse_sggs.py`, generate `data/namdev/raw/sggs.json`), `2.3` (normalization/dedup/determinism checks, `test_sggs.py` + golden fixture), `2.4` (Checkpoint 2 final).
- Scope (`78237ac..HEAD`): **12 files**, strictly under `scripts/namdev/` and `data/namdev/`. Zero existing six-poet, three-stotra, generator, or frontend files modified.

### SGGS Corpus Summary

- **Counts:** **61 canonical hymns** (`namdev_shabad_1..61`, reconciled from 60 BaniDB `shabadId`s via `shabadId=2754` split at `verseId=30799` on Ang 718), **699 lines**, **33 angs**, **18 raags**, **61 rahaao lines** (exactly 1 per hymn).
- **Per-raag breakdown:** Gauree 1, Aasaa 5, Gujri 2, Sorath 3, Dhanaasree 5, Todee 3, Tilang 2, Bilaaval 1, Gond 7, Raamkalee 4, Maalee Gauraa 3, Maaroo 1, Bhairao 12, Basant 3, Saarang 3, Malaar 2, Kaanraa 1, Prabhaatee 3 (sum = **61**).
- **Locked witness (gitignored):** `data/namdev/.cache/sggs_banidb_writer13_locked.json` (`346,601` bytes, sha256 `5761995ddac0c85e0f275c2b7d45b2942f892238ed793c2e7c5ccff5f16ce156`, sha1 `13041ac9492f36adacf9e1351e4943a042aa7e68`).
- **Parsed raw output:** `data/namdev/raw/sggs.json` (`210,267` bytes, sha256 `4f00f40a61eb06edc96f891d7901c01f16a97ebc970f5e7d77edbb4df0a8ef8e`), pure NFC Devanagari + space, zero Gurmukhi leakage, zero ASCII digits, verified Gurmukhi witness lines preserved 1:1.

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| Phase 2 scope (`78237ac..HEAD`) | PASS | `12` files, all under `scripts/namdev/` or `data/namdev/`. |
| No site publication & cache gitignored | PASS | Namdev site/content paths absent; `data/namdev/.cache/sggs_banidb_writer13_locked.json` confirmed gitignored. |
| Baseline file invariance | PASS | `28/28` frozen baseline SHA-256 hashes identical to Step 0.1. |
| `extract_sggs_candidates.py --check` | PASS | `61 hymns from 60 BaniDB IDs, 699 lines, 33 angs, 18 raags`. |
| `parse_sggs.py --check` | PASS | `61 hymns, 699 lines, 33 angs, 18 raags, 61 rahaao lines` (byte-identical). |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `8/8` verified (`1 locked`, `7 probe_ephemeral`). |
| `state.py --validate` | PASS | `phase=2, step=2.4, status=pending, completed=12; anomalies=12`. |
| `unittest discover -s scripts/namdev/tests` | PASS | `39/39` tests in `3.180s`. |
| `build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `git diff --check` | PASS | Clean. |

### Anomalies status at Checkpoint 2

- **Resolved in Phase 2:** `ANOM-0.2-001` (60 vs 61) resolved by `ANOM-2.1-001` (`shabadId=2754` split at `verseId=30799`).
- **Accepted in Phase 2:** `ANOM-2.1-002` (*Salok Kabir* #212–213 remain in `sant-kabir` to preserve baseline and avoid cross-poet duplication), `ANOM-2.1-003` (`headers=[]` metadata note).
- **Unresolved open gaps (for Phase 4):** `ANOM-0.2-004` (Hindi *Padavali* PD scan/OCR witness), `ANOM-0.2-005` (“Vol. 4 appendix” source/witness unidentified).

### 2027-01-01 — Step 2.4: Checkpoint 2 (final)

- Actions: verified Phase 2 scope, gitignored locked SGGS cache, zero site publication, 28/28 baseline hashes, deterministic SGGS checks, hygiene/provenance, 39/39 unit tests, `build_site_data.py --check`, `verify_site_structure.py`, and `git diff --check`; recorded Checkpoint 2 summary and advanced `STATE.json` atomically to `current_phase: "3"`, `current_step: "3.1"` (`status: "pending"`, paused for user review).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 2**, then **3.1 — Fetch and lock Wikisource pages** (Marathi *Abhangagatha*).

### 2027-01-01 — Step 3.1: Fetch and lock Marathi Wikisource pages

- Prerequisite: user approved Checkpoint 2 and authorized full Phase 3 (`3.1`–`3.4`).
- Actions: queried `mr.wikisource.org/w/api.php` (polite UA/pacing) for `वर्ग:नामदेव महाराज साहित्य`, `allpages` prefixes (`नामदेव`, `संत नामदेव`, `नामदेव अभंगगाथा`), fulltext search (`नामदेव अभंगगाथा` across ns `0|104|106`, `नामा म्हणे`, `नामदेव अभंग`), and `pageid=5055` revision/metadata/links/templates/categories/redirects; confirmed `नामदेव अभंगगाथा` (`pageid=5055`, `revid=173076`, `2023-04-08T12:28:01Z`, `106,878` bytes) is the sole *Abhangagatha* page (`0` subpages, `0` redirects) and is **byte-identical** to the Step 0.2 probe (`25a9242c795058f96f3b5ff309c08a198374435d92d6f9cea49ba0215a3fe666`). Saved locked MediaWiki JSON wrapper to gitignored `data/namdev/.cache/wikisource_abhangagatha_rev173076.json` (`108,848` bytes, sha256 `12cabd22f4c50b8792cf3f53f9a6facf91521f718b124e35f346e6876bec8140`, sha1 `71ff74dc44493f3c28e8afd6bfc843c0f53c419a`). Locked `wikisource_mr_abhangagatha_locked` in `data/namdev/provenance_manifest.json` (`9` entries: `2 locked`, `7 probe_ephemeral`). Followed author redirect `साहित्यिक:नामदेव` → `साहित्यिक:नामदेव दामाजी रेळेकर` (`revid=53375`): logged missing redlink `हरिपाठ/श्री नामदेव हरिपाठ` (`ANOM-3.1-001`) and out-of-scope anthology/prayer mentions (`ANOM-3.1-002`); excluded author biography prose.
- Files changed: `data/namdev/provenance_manifest.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`. (Gitignored cache: `data/namdev/.cache/wikisource_abhangagatha_rev173076.json`.)
- Existing site/corpus files changed: none.
- Anomalies: `2` appended (`ANOM-3.1-001` missing redlink, `ANOM-3.1-002` anthology/prayer scope note). Ledger totals: `14` rows (`3 open` raw rows, `2` unresolved `ANOM-0.2-004`/`ANOM-0.2-005`; `9 accepted`, `1 resolved`, `1 excluded`).
- Verification: `audit_guard.py --hygiene --provenance` PASS (`0` violations, `9/9` verified); `state.py --validate` PASS; `unittest discover` PASS (`39/39`); `git diff --check` PASS.
- State: step `3.1` completed via `state.complete_step` + `state.save_state`; next pending step `3.2` (extract abhang units).

### 2027-01-01 — Step 3.2: Extract Marathi Wikisource abhang units

- Actions: implemented deterministic `scripts/namdev/parse_abhangagatha.py` (`--check` supported) reading locked `data/namdev/.cache/wikisource_abhangagatha_rev173076.json`, stripping all MediaWiki templates/categories/empty wikilinks/LRM marks, joining wrapped continuation lines (`#32`, `#48`), splitting embedded double-dot entries (`#43`–`#48`), splitting spaced stanza markers (`#13`, `#38`, `#43`), normalizing 9 ASCII-colon visargas (`:` → `ः`, rule-logged), preserving ZWNJ (`U+200C`, 7 occurrences), and validating all 100 records via `schema.validate_raw_record` + `audit_guard.verify_record_source_hashes(..., require_locked=True)`; generated `data/namdev/raw/abhangagatha.json` (`212,217` bytes, sha256 `9f61b8a8ec8f25c8d10fa1c7ca9624839d78c4f21e7f0287655b61ae25f178e1`).
- Files changed: `scripts/namdev/parse_abhangagatha.py`, `data/namdev/raw/abhangagatha.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: `3` appended (`ANOM-3.2-001` `#82` truncated mid-line/unsigned; `ANOM-3.2-002` layout/punctuation quirks `#1,#9,#21,#24,#32,#43–48,#13,#38`; `ANOM-3.2-003` `#4` inline parenthetical `( म्ह.चारीवेद )`). Ledger totals: `17` rows (`3 open` raw rows, `2` unresolved `ANOM-0.2-004`/`ANOM-0.2-005`; `12 accepted`, `1 resolved`, `1 excluded`).
- Verification: `py_compile` PASS; `parse_abhangagatha.py --check` PASS (`100 abhangs, 710 stanza lines, 99 with signature, 1 truncated`, `0` merged stanzas); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `9/9` verified); `git diff --check` PASS.
- State: step `3.2` completed via `state.complete_step` + `state.save_state`; next pending step `3.3` (Unicode/orthography normalization, dedup QA, tests).

### 2027-01-01 — Step 3.3: Unicode/orthography normalization and QA

- Actions: added golden fixture `scripts/namdev/tests/fixtures/abhangagatha_qa_fixture.json` and `scripts/namdev/tests/test_abhangagatha.py` (4 new tests verifying synthetic extraction/joins/splits, visarga & LRM rules, ZWNJ preservation, markup-leak rejection, live schema/lock/counts/no-merged-stanzas, zero internal duplicates/near-duplicates `< 0.50`, and byte-identical deterministic SHA-256 rerun); logged `ANOM-3.3-001` (`accepted`, preserving 2 Devanagari short-E `U+090E` occurrences verbatim: `#1` `ऎसें`, `#2` `ऎके`).
- Files changed: `scripts/namdev/tests/fixtures/abhangagatha_qa_fixture.json`, `scripts/namdev/tests/test_abhangagatha.py`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: `1` appended (`ANOM-3.3-001` short-E `U+090E` preserved verbatim). Ledger totals: `18` rows (`3 open` raw rows, `2` unresolved `ANOM-0.2-004`/`ANOM-0.2-005`; `13 accepted`, `1 resolved`, `1 excluded`).
- Verification: `py_compile` PASS; `parse_abhangagatha.py --check` PASS (`100 abhangs, 710 stanza lines, 99 with signature, 1 truncated`); `unittest discover` PASS (`43/43`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `9/9` verified); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `3.3` completed via `state.complete_step` + `state.save_state`; next pending step `3.4` (Checkpoint 3 final).

## Checkpoint 3 (Final) — Phase 3 Exit Review (Step 3.4)

- Checkpoint timestamp: `2027-01-01T11:52:23Z`
- Phase 3 steps completed: `3.1` (fetch & lock `mr.wikisource.org` `pageid=5055`, `revid=173076`, map category/search/author links), `3.2` (`parse_abhangagatha.py` → `data/namdev/raw/abhangagatha.json`), `3.3` (golden fixture, `test_abhangagatha.py`, `ANOM-3.3-001`), `3.4` (Checkpoint 3 final).
- Scope (`16ab9f3..HEAD`): **8 files**, strictly under `scripts/namdev/` and `data/namdev/`. Zero existing six-poet, three-stotra, generator, or frontend files modified.

### Abhangagatha Corpus Summary (Partial Witness)

- **Counts:** **100 numbered abhangs** (`namdev_abhang_1..100`, `0` missing, `0` duplicates, `0` internal near-duplicates `< 0.50`), **710 stanza lines**, **99 with Namdev signature**, **1 truncated** (`#82`, mid-line after `॥२७॥ हरी म्हणे मज`).
- **Locked witness (gitignored):** `data/namdev/.cache/wikisource_abhangagatha_rev173076.json` (`108,848` bytes, wrapper sha256 `12cabd22f4c50b8792cf3f53f9a6facf91521f718b124e35f346e6876bec8140`; raw wikitext content `106,878` bytes, sha256 `25a9242c795058f96f3b5ff309c08a198374435d92d6f9cea49ba0215a3fe666`).
- **Parsed raw output:** `data/namdev/raw/abhangagatha.json` (`212,217` bytes, sha256 `9f61b8a8ec8f25c8d10fa1c7ca9624839d78c4f21e7f0287655b61ae25f178e1`).
- **Normalization & hygiene:** NFC normalized, all MediaWiki templates/categories/empty `[[\u200e]]` stripped, `9` ASCII-colon visargas (`:` → `ः`) normalized and rule-logged, `7` `U+200C` ZWNJ marks preserved, `0` merged stanza markers, `2` short-E `U+090E` occurrences preserved verbatim (`#1` `ऎसें`, `#2` `ऎके`).

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| Phase 3 scope (`16ab9f3..HEAD`) | PASS | `8` files, all under `scripts/namdev/` or `data/namdev/`. |
| No site publication & cache gitignored | PASS | Namdev site/content paths absent; `wikisource_abhangagatha_rev173076.json` confirmed gitignored. |
| Baseline file invariance | PASS | `28/28` frozen baseline SHA-256 hashes identical to Step 0.1. |
| `extract_sggs_candidates.py --check` / `parse_sggs.py --check` | PASS | `61 hymns, 699 lines, 33 angs, 18 raags, 61 rahaao lines`. |
| `parse_abhangagatha.py --check` | PASS | `100 abhangs, 710 stanza lines, 99 with signature, 1 truncated`. |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `9/9` verified (`2 locked`, `7 probe_ephemeral`). |
| `state.py --validate` | PASS | `phase=3, step=3.4, status=pending, completed=16; anomalies=18`. |
| `unittest discover -s scripts/namdev/tests` (Step 3.3) | PASS | `43/43` tests in `8.426s` (no code modified since Step 3.3). |
| `build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `git diff --check` | PASS | Clean. |

### Anomalies status at Checkpoint 3

- **Logged in Phase 3 (all `accepted` with documented disposition):** `ANOM-3.1-001` (redlink `हरिपाठ/श्री नामदेव हरिपाठ`), `ANOM-3.1-002` (anthology/prayer mentions out of scope), `ANOM-3.2-001` (`#82` truncated/unsigned), `ANOM-3.2-002` (wikitext layout/punctuation defects `#1,#9,#21,#24,#32,#43–48,#13,#38`), `ANOM-3.2-003` (`#4` parenthetical `( म्ह.चारीवेद )`), `ANOM-3.3-001` (2 short-E `U+090E` preserved verbatim).
- **Unresolved open gaps blocking Phase 4:**
  - `ANOM-0.2-004` — No PD scan/OCR of 1964 Hindi *Padavali* located (decision required: use 1970 *Shri Namdev Gatha* pp. 805–872 verse-only access witness with strict editorial exclusions, or locate another PD scan).
  - `ANOM-0.2-005` — “Vol. 4 appendix” source/witness unidentified (clarify source or approve omitting until identified).

### 2027-01-01 — Step 3.4: Checkpoint 3 (final)

- Actions: verified Phase 3 scope, gitignored Wikisource locked cache, zero site publication, 28/28 baseline hashes, deterministic SGGS & Abhangagatha checks, hygiene/provenance (`9/9`), `build_site_data.py --check`, `verify_site_structure.py`, and `git diff --check`; recorded Checkpoint 3 summary and advanced `STATE.json` atomically to `current_phase: "4"`, `current_step: "4.1"` (`status: "pending"`, paused for user review before Phase 4).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 3** + witness decisions for `ANOM-0.2-004` (Hindi *Padavali*) and `ANOM-0.2-005` (Vol. 4 appendix) before **4.1 — Lock Padavali and appendix witnesses**.

### 2027-01-01 — Step 4.1: Lock Padavali and appendix witnesses

- Prerequisite: user replied `approove all` — approving Checkpoint 3, keeping Wikisource's 100 abhangs as the locked Marathi Wikisource witness, approving 1970 *Shri Namdev Gatha* pp. 805–872 as a verse-only access witness for Hindi *Padavali* (`ANOM-0.2-004`), and approving omission of the unidentified Vol. 4 appendix until identified (`ANOM-0.2-005`).
- Actions:
  - Copied and SHA-256/SHA-1 verified both 1970 *Shri Namdev Gatha* DjVu OCR derivatives into gitignored `data/namdev/.cache/`:
    - Primary witness: `SantNamdev_202406_djvu.txt` (`3,976,077` bytes, sha256 `b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7`, sha1 `2c7e9949c674ad5e2dab501d0230613cfb05bfbb`). Hindi *Padavali* spans lines **`38221`–`41465`** (`[२१०८]`–`[२३३७]`, **230 candidate headers**, Appendix A excluded from line `41466`).
    - Secondary cross-check witness: `SantNamdev_djvu.txt` (`4,089,931` bytes, sha256 `fd66157b75f4c47fa4160410a3f845751dcd2b419fe3d3c79b352445ea1418d7`, sha1 `2322c183b04660a025ff84580ba3b2cdcd6cc0c0`). Hindi *Padavali* spans lines **`41331`–`44622`** (`212` clean candidate headers, Appendix A excluded from line `44623`).
  - **Correction (`ANOM-4.1-003`):** direct inspection of pp. 862–865 (`SantNamdev_202406_djvu.txt` lines `40920`–`41095`) shows **Namdev's own *Guru Granth Sahib* hymns** (`[२३०८]` *मारवाडि जैसे नीरु*, `[२३०९]` *पहिल पुरिए पुंडरक वना*, `[२३१८]` OCR `[२१३१८]` *रे जिहबा करऊ सत खंड*, `[२३१९]` *दूध कठोरे गड़वै पानी*), **not** Kabir Granth Sahib pads as noted in Step 0.2. These will be cross-checked/reconciled against locked `data/namdev/raw/sggs.json` in Phase 5.
  - Locked `archive_1970_gatha_202406_locked` and `archive_1970_gatha_namdevgatha_locked` in `data/namdev/provenance_manifest.json` (`11` entries: **`4 locked`**, `7 probe_ephemeral`).
  - Created explicit omitted-scope sentinel `data/namdev/raw/padavali_v4_appendix.json` (`records: []`, `status: "omitted_pending_source_identification"`, linked to `ANOM-4.1-002`; zero invented verses).
- Files changed: `data/namdev/provenance_manifest.json`, `data/namdev/raw/padavali_v4_appendix.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`. (Gitignored caches: `data/namdev/.cache/SantNamdev_202406_djvu.txt`, `data/namdev/.cache/SantNamdev_djvu.txt`.)
- Existing site/corpus files changed: none.
- Anomalies: `3` appended (`ANOM-4.1-001` resolved `ANOM-0.2-004` via user decision; `ANOM-4.1-002` accepted/deferred `ANOM-0.2-005` as omitted pending source ID; `ANOM-4.1-003` resolved Step 0.2 pp. 862–865 mislabeling). Ledger totals: `21` rows (`0` unresolved open gaps remaining; `3` historical `open` rows superseded/addressed by `ANOM-2.1-001`, `ANOM-4.1-001`, `ANOM-4.1-002`; `14 accepted`, `3 resolved`, `1 excluded`).
- Verification: `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `state.py --validate` PASS; `unittest discover` PASS (`43/43`); `git diff --check` PASS.
- State: step `4.1` completed via `state.complete_step` + `state.save_state`; next pending step `4.2` (extract Hindi *Padavali* pads into `data/namdev/raw/padavali.json`).

### 2027-01-01 — Step 4.2: Extract Hindi Padavali and keep Vol. 4 appendix isolated

- Actions: implemented deterministic `scripts/namdev/parse_padavali.py` (`--check` supported) reading locked `data/namdev/.cache/SantNamdev_202406_djvu.txt` (lines `38221`–`41465`, printed pp. `807`–`872`, stopping strictly before Appendix A `परिशिष्ट 'अ'` at line `41466`); handled 12 OCR-misread header numbers (`2147, 2162, 2217, 2223, 2236, 2238, 2277, 2297, 2311, 2312, 2318, 2336`), 1 pipe-bracket header (`[२२७१|`), and 1 missing closing bracket (`[२१८०`); stripped `170` running-header, printer-signature (`एन ४२४७-*`), standalone page-number, section-label, raga-header, and OCR-divider lines; generated `data/namdev/raw/padavali.json` (`446,701` bytes, sha256 `a2be77528e8f56e13c2685054e6f29d5cd5c87626b34de76ac4db47e6e5057df`, **`230` records**, **`1,533` lines**, **`0` editorial/header leaks**). Section breakdown: `core_ragas` 164 (15 ragas), `poona_only` 14 (`[2272]–[2285]`), `pandharpur_only` 14 (`[2286]–[2299]`), `ghuman_only` 5 (`[2300]–[2304]`), `granth_sahib_only` 25 (`[2305]–[2329]`, crosswalked in Phase 5), `sabangi_only` 3 (`[2330]–[2332]`), `other_sources` 4 (`[2333]–[2336]`), `sakhi` 1 (`[2337]`, 26 lines / 13 couplets). Kept `data/namdev/raw/padavali_v4_appendix.json` untouched (`records: []`, omitted per `ANOM-4.1-002`).
- Files changed: `scripts/namdev/parse_padavali.py`, `data/namdev/raw/padavali.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: `2` appended (`ANOM-4.2-001` OCR header-number/bracket defects; `ANOM-4.2-002` OCR character-level noise queued for Step 4.3 `repair_map.json`). Ledger totals: `23` rows (`0` unresolved open gaps; `16 accepted`, `3 resolved`, `1 excluded`, `3` superseded historical `open` rows).
- Verification: `py_compile` PASS; `parse_padavali.py --check` PASS (`230 pads, 1533 lines, 12 header repairs, 170 noise lines stripped`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `state.py --validate` PASS; `unittest discover` PASS (`43/43`); `git diff --check` PASS.
- State: step `4.2` completed via `state.complete_step` + `state.save_state`; next pending step `4.3` (OCR/transcription repair pipeline & `data/namdev/repair_map.json`).

### 2027-01-01 — Step 4.3: OCR/transcription repair pipeline and `repair_map.json`

- Actions:
  - Authored deterministic repair map `data/namdev/repair_map.json` (`14` header rules documented, `8` exact line-delete rules `OCR-DEL-001..008`, `15` targeted punctuation/marker rules `OCR-MRK-001..015`, `27` global literal danda/marker rules `OCR-DND-001..027`, and `12` explicit `unresolved_readings` kept verbatim rather than guessed). Every rule matches locked `SantNamdev_202406_djvu.txt` SHA-256 (`b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7`) and passes `verify_namdev.validate_repair_entry`.
  - Audited all remaining non-Devanagari characters and running-header variants across `raw/padavali.json`, catching and removing 6 leaked OCR noise lines beyond `190[3]` and `114[0]`: `53[6]` (`मामदेव गाथा ८१९`), `61[4]` (`नामवेव गाथा ८२१`), `137[8]` (`नामवेव गाथा`), `140[10]` (`ट्श्ड नामवेव गाथा`), `181[0]` (orphan `'ी'`, fixing `namdev_padavali_181` refrain), and `186[2]` (`नामदेब गाथा * ८५७`). Also fixed `166[9]` (`॥ ९ |` → `॥९॥`), `228[3]` (`॥ ४ |` → `॥४॥`), `200[6]` (`।॥!` → `॥`), and `193[4]` (`॥॥३॥` → `॥३॥` via `OCR-DND-027`). Legitimate ZWJ (`U+200D`, `21`) and verse-caesura commas (`207`) are preserved.
  - Implemented `scripts/namdev/apply_ocr_repairs.py` (`--check` supported), leaving `data/namdev/raw/padavali.json` immutable (`446,701` B, sha256 `a2be77528e8f56e13c2685054e6f29d5cd5c87626b34de76ac4db47e6e5057df`) and writing `data/namdev/canonical/padavali_repaired.json` (`463,576` B, sha256 `93b46c5bb5b3d6691142655aea763e1053acbc0644f3788612eb0ea5fa549729`; **`230` pads, `1,533→1,525` lines, `8` deleted noise lines, `183` repaired records, `370` replacements, `12` `ocr_uncertain` notes**, `0` unused rules).
  - Added golden fixture `scripts/namdev/tests/fixtures/ocr_padavali_repair_fixture.json` and `scripts/namdev/tests/test_padavali.py` (`4` new tests covering raw counts/omitted Vol. 4 appendix, `repair_map.json` validation & lock, repaired cleanliness/zero defect patterns/unresolved notes, and byte-identical regeneration hashes for both `parse_padavali.py` and `apply_ocr_repairs.py`).
- Files changed: `data/namdev/repair_map.json`, `data/namdev/canonical/padavali_repaired.json`, `scripts/namdev/apply_ocr_repairs.py`, `scripts/namdev/tests/fixtures/ocr_padavali_repair_fixture.json`, `scripts/namdev/tests/test_padavali.py`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Anomalies: `1` appended (`ANOM-4.3-001` accepted — summarizes `8` deleted noise/header lines, `370` deterministic replacements, and `12` unresolved readings deferred verbatim for Phase 5 reconciliation/page-image review). Ledger totals: `24` rows (`0` unresolved open gaps; `17` accepted, `3` resolved, `1` excluded, `3` superseded historical `open` rows).
- Verification: `py_compile` PASS; `parse_padavali.py --check` PASS; `apply_ocr_repairs.py --check` PASS; `unittest discover -s scripts/namdev/tests -p 'test_*.py' -v` PASS (**`47/47`** in `13.104s`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `4.3` completed via `state.complete_step` + `state.save_state`; next pending step `4.4` (Checkpoint 4 final).

## Checkpoint 4 (Final) — Phase 4 Exit Review (Step 4.4)

- Checkpoint timestamp: `2027-01-01T12:08:35Z`
- Phase 4 steps completed: `4.1` (lock both 1970 *Shri Namdev Gatha* OCR witnesses; resolve `ANOM-0.2-004` via `ANOM-4.1-001`; omit unidentified Vol. 4 appendix via `ANOM-4.1-002`; correct pp. 862–865 mislabeling via `ANOM-4.1-003`), `4.2` (`parse_padavali.py` → `data/namdev/raw/padavali.json`), `4.3` (`repair_map.json` + `apply_ocr_repairs.py` → `data/namdev/canonical/padavali_repaired.json`, `test_padavali.py` + fixture, `ANOM-4.3-001`), `4.4` (Checkpoint 4 final).
- Scope (`9c2a966..HEAD`): **12 files**, strictly under `data/namdev/` and `scripts/namdev/`. Zero existing six-poet, three-stotra, generator, or frontend files modified.

### Hindi Padavali Corpus Summary (Verse-Only Access Witness)

- **Raw witness output:** `data/namdev/raw/padavali.json` (`446,701` B, sha256 `a2be77528e8f56e13c2685054e6f29d5cd5c87626b34de76ac4db47e6e5057df`) — **`230/230`** pads (`[2108]`–`[2337]`), **`1,533`** lines, `12` OCR header repairs, `170` noise lines stripped (immutable).
- **Repaired canonical output:** `data/namdev/canonical/padavali_repaired.json` (`463,576` B, sha256 `93b46c5bb5b3d6691142655aea763e1053acbc0644f3788612eb0ea5fa549729`) — **`230` pads**, **`1,533→1,525` lines**, **`8` deleted noise/header lines**, **`183` repaired records**, **`370` applied replacements**, **`14` documented header rules**, **`12` unresolved `ocr_uncertain` notes**, `0` unused rules.
- **Section breakdown:** `core_ragas` 164 (15 ragas), `poona_only` 14 (`[2272]–[2285]`), `pandharpur_only` 14 (`[2286]–[2299]`), `ghuman_only` 5 (`[2300]–[2304]`), `granth_sahib_only` 25 (`[2305]–[2329]`, to reconcile against locked `raw/sggs.json` in Phase 5), `sabangi_only` 3 (`[2330]–[2332]`), `other_sources` 4 (`[2333]–[2336]`), `sakhi` 1 (`[2337]`, 26 lines / 13 couplets).
- **Vol. 4 appendix sentinel:** `data/namdev/raw/padavali_v4_appendix.json` (`records: []`, `status: "omitted_pending_source_identification"`, per `ANOM-4.1-002`).
- **Locked witnesses (all gitignored under `data/namdev/.cache/`):** `SantNamdev_202406_djvu.txt` (`3,976,077` B, sha256 `b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7`), `SantNamdev_djvu.txt` (`4,089,931` B, sha256 `fd66157b75f4c47fa4160410a3f845751dcd2b419fe3d3c79b352445ea1418d7`).

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| Phase 4 scope (`9c2a966..HEAD`) | PASS | `12` files, all under `data/namdev/` or `scripts/namdev/`. |
| No site publication & caches gitignored | PASS | `git ls-files` shows `0` Namdev site/content files and `0` tracked cache files; all `4` locked caches match `.gitignore:19`. |
| Baseline file invariance | PASS | `27/28` Step 0.1 hashes identical (all six poets, three stotras, `catalog.js`, `site_report.json`, Kabir, Saami, scripts, `docs/NAMDEV_PLAN.md`, `index.html`, `llms.txt`, `README.md`, `hub_manifest.js`); sole diff is `AGENTS.md`, updated once in Step 0.2 commit `23a69d9` (`d5cb6e068656edac602d47b852882841c887a8ccfc140a6d9d21b8b3537601de`) to add the sub-phase commit/push rule (`28/28` vs `23a69d9`). |
| `extract_sggs_candidates.py --check` | PASS | `61 hymns from 60 BaniDB IDs, 699 lines, 33 angs, 18 raags`. |
| `parse_sggs.py --check` | PASS | `61 hymns, 699 lines, 33 angs, 18 raags, 61 rahaao lines`. |
| `parse_abhangagatha.py --check` | PASS | `100 abhangs, 710 stanza lines, 99 with signature, 1 truncated`. |
| `parse_padavali.py --check` | PASS | `230 pads, 1533 lines, 12 header repairs, 170 noise lines stripped`. |
| `apply_ocr_repairs.py --check` | PASS | `230 pads, 1533->1525 lines, 183 repaired records, 370 replacements, 12 unresolved`. |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `11/11` verified (`4 locked`, `7 probe_ephemeral`). |
| `state.py --validate` | PASS | `phase=4, step=4.4, status=pending, completed=20; anomalies=24`. |
| `unittest discover -s scripts/namdev/tests` (Step 4.3) | PASS | `47/47` tests in `13.104s` (no code modified since Step 4.3). |
| `build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `git diff --check` | PASS | Clean. |

### Anomalies status at Checkpoint 4

- **Total ledger rows:** `24` (`0` unresolved open gaps; `3` superseded historical `open` rows: `ANOM-0.2-001→ANOM-2.1-001`, `ANOM-0.2-004→ANOM-4.1-001`, `ANOM-0.2-005→ANOM-4.1-002`; `17` accepted, `3` resolved, `1` excluded).
- **Queued for Phase 5:**
  - `5.1`: Whole-source orthography/OCR cleanup pass (including remaining stray punctuation/apostrophes/dots and the `12` `ocr_uncertain` Padavali tokens + `2` Abhangagatha `U+090E` occurrences + `#4` parenthetical `( म्ह.चारीवेद )`).
  - `5.2`: Cross-source deduplication & crosswalk (`scripts/namdev/reconcile.py` → `data/namdev/canonical/reconciliation.json`), crucially reconciling `granth_sahib_only` (`25` pads `[2305]–[2329]`) against locked `raw/sggs.json` (`61` hymns) and cross-checking Abhangagatha `#82` truncation.
  - `5.3`: Freeze `data/namdev/canonical/census.json` (taxonomy, UIDs, collection grouping, shard plan, future site totals).

### 2027-01-01 — Step 4.4: Checkpoint 4 (final)

- Actions: verified Phase 4 scope (`9c2a966..HEAD`), gitignored caches, zero Namdev site publication, `27/28` Step 0.1 baseline hashes (`28/28` vs `23a69d9`; `AGENTS.md` updated in Step 0.2), all 5 deterministic `--check` gates, hygiene/provenance (`11/11`), `state.py --validate`, `build_site_data.py --check`, `verify_site_structure.py`, and `git diff --check`; recorded Checkpoint 4 summary and advanced `STATE.json` atomically to `current_phase: "5"`, `current_step: "5.1"` (`status: "pending"`, paused for user review before Phase 5).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 4**, then **5.1 — Whole-source orthography/OCR cleanup**.

### 2027-01-01 — Step 5.1: Whole-source orthography/OCR cleanup pass

- Prerequisite: user approved Checkpoint 4 (`approve, continue`).
- Actions:
  - Ran full-corpus structural & non-Devanagari audit across all `391` records / `2,934` lines (`raw/sggs.json`, `raw/abhangagatha.json`, `canonical/padavali_repaired.json`) for mojibake, control/invisible chars, HTML/MediaWiki/template leakage, stray Latin/Gurmukhi/ASCII digits, NFC violations, whitespace defects, double virama/matras, orphan leading matras, and punctuation-spacing defects:
    - **`raw/sggs.json` (`61` hymns, `699` lines):** `0` mojibake, `0` leaks, `0` Latin/Gurmukhi/ASCII digits, **`0` non-Devanagari characters** — left untouched.
    - **`raw/abhangagatha.json` (`100` abhangs, `710` lines):** `0` mojibake, `0` leaks, `0` Latin/Gurmukhi/ASCII digits; retains only `7` legitimate ZWNJ (`U+200C`), `1` compound hyphen (`रोहिणी-उदरीं`), documented parenthetical `( म्ह.चारीवेद )` (`ANOM-3.2-003`), and `2` documented short-E `U+090E` readings (`ANOM-3.3-001`) — left untouched.
    - **`canonical/padavali_repaired.json` (`230` pads, `1,525` lines):** `0` mojibake, `0` leaks, `0` Latin/Gurmukhi, `0` double matras. Added `44` targeted ink-speck/hyphen rules (`OCR-MRK-016..059`: `2` inter-word dot→space fixes `रुपु.बखानिआ`/`दोइ.जन`, `3` stray hyphens removed leaving only `5` genuine compound hyphens, `1` `॥ ५'॥`→`॥५॥`, `19` stray apostrophe ink specks removed, `19` stray period ink specks removed), `5` global punctuation-spacing rules (`OCR-DND-028..032`: `। ।`→`॥` and `॥ १/२/३/५ ॥`→`॥१/२/३/५॥`), and `2` new `unresolved_readings` (`169[1]` `ःसबदःअनाहद`, `72[0]` `रू .॥ई`) to `data/namdev/repair_map.json`.
  - Regenerated `data/namdev/canonical/padavali_repaired.json` deterministically (`466,721` B, sha256 `200fe59b2610ea6e2517bc5ee7f50f2a89ec38dc72e501402465f95ec890a309`): **`230` pads, `1,533→1,525` lines, `8` deleted noise lines, `195` repaired records, `435` applied replacements, `14` documented header rules, `14` unresolved `ocr_uncertain` notes, `0` unused rules**. Residual non-Devanagari chars: `,` (207), ZWJ `U+200D` (21), compound `-` (5), plus documented unresolved items (`*`: 4, ZWNJ: 4, `:`: 2, `.`: 1, `(`/`)`: 1, `!`: 1, `1`: 1). All `'`, `। ।`, `॥ [०-९] ॥`, `॥।`, `।॥`, `।।`, `॥॥`, and `|` counts are **`0`**.
  - Updated `scripts/namdev/tests/fixtures/ocr_padavali_repair_fixture.json` and `scripts/namdev/tests/test_padavali.py` with tightened invariants and spot checks.
- Files changed: `data/namdev/repair_map.json`, `data/namdev/canonical/padavali_repaired.json`, `scripts/namdev/tests/fixtures/ocr_padavali_repair_fixture.json`, `scripts/namdev/tests/test_padavali.py`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none. Raw witnesses (`raw/sggs.json`, `raw/abhangagatha.json`, `raw/padavali.json`, `raw/padavali_v4_appendix.json`) unchanged.
- Anomalies: `1` appended (`ANOM-5.1-001` accepted — whole-source orthography audit summary + `2` newly flagged unresolved Padavali tokens `169[1]` and `72[0]`). Ledger totals: `25` rows (`0` unresolved open gaps; `18` accepted, `3` resolved, `1` excluded, `3` superseded historical `open` rows).
- Verification: all `5` `--check` generators PASS (`extract_sggs_candidates`, `parse_sggs`, `parse_abhangagatha`, `parse_padavali`, `apply_ocr_repairs`); `unittest discover` PASS (**`47/47`** in `13.613s`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `state.py --validate` PASS; `git diff --check` PASS.
- State: step `5.1` completed via `state.complete_step` + `state.save_state`; next pending step `5.2` (deduplicate and crosswalk sources via `scripts/namdev/reconcile.py`).

### 2027-01-01 — Step 5.2: Cross-source deduplication and crosswalk (`reconcile.py`)

- Actions:
  - Implemented deterministic `scripts/namdev/reconcile.py` (`--check` supported) using NFD-stripped Devanagari consonant-skeleton (`ळ→ल, ण→न, श→स, ष→ख, व→ब`) 3-gram Jaccard, containment overlap, and `SequenceMatcher` ratio across all `391` locked source records (`61` SGGS, `100` Marathi *Abhangagatha*, `230` repaired Hindi *Padavali*, `0` omitted Vol. 4 appendix), supplemented by `21` manually verified recension-variant overrides and `4` manually reviewed distinct-pair notes.
  - Generated `data/namdev/canonical/reconciliation.json` (`251,582` B, sha256 `73ebb482e05a267757d60d1a4e402a3394f3d1eb86812bd3438fb119f5ddb3b4`):
    - **`unique`: `331`** (`61` SGGS, `100` Abhangagatha, `170` Hindi *Padavali* assigned compact canonical UIDs `namdev_padavali_1..170`).
    - **`duplicate_of`: `39`** — all `25/25` `granth_sahib_only` pads (`[2305]–[2329]`, `jac 0.725–0.935`, `ov 0.849–0.970`) + all `14/14` contiguous `core_ragas` SGGS reprints (`padavali_148..161`, `jac 0.781–0.937`, `ov 0.898–0.978`), mapping 1-to-1 to `39` distinct SGGS hymns.
    - **`variant_of`: `21`** — `20` Hindi/Rajasthani recension variants of SGGS hymns (including manually verified `padavali_60→shabad_3`, `padavali_130→shabad_57`, `padavali_69→shabad_50`; `shabad_33` and `shabad_50` each hold both a reprint and a recension variant) + `1` Pandharpur recension variant (`padavali_181→padavali_118`, remapped to canonical `namdev_padavali_101`).
    - **`excluded`: `0`**; **distinct SGGS hymns with at least one Padavali parallel: `57/61`** (only `shabad_17, 56, 58, 59` lack a Padavali parallel).
    - **Marathi *Abhangagatha* independence:** max 3-gram Jaccard vs SGGS = `0.0656`, vs Padavali = `0.0806` (`100/100` unique).
  - Every entry passes `verify_namdev.validate_reconciliation_entry`; zero dangling or chained `linked_uid` targets; `331 + 39 + 21 + 0 == 391`.
- Anomalies: `1` appended (`ANOM-5.2-001` accepted — documents the `39` SGGS reprints, `21` recension variants, and `4` reviewed distinct pairs). Ledger totals: `26` rows (`0` unresolved open gaps; `19` accepted, `3` resolved, `1` excluded, `3` superseded historical `open` rows).
- State: step `5.2` completed via `state.complete_step` + `state.save_state`; next pending step `5.3`.

### 2027-01-01 — Step 5.3: Freeze census, taxonomy, UIDs, and shard plan (`build_census.py`)

- Actions:
  - Implemented deterministic `scripts/namdev/build_census.py` (`--check` supported) and generated `data/namdev/canonical/census.json` (`225,936` B, sha256 `a1ab72b1811824a66ace3c3c4314df1c20fdc8ee2d406224814cc929f5908e0b`).
  - **Frozen canonical census (`331` unique works / `331` compositions / `2,465` lines):**
    - `shabad` (`आदि ग्रंथ शब्द`, `sggs`): **`61`** works, **`699`** lines, `18` raags (`39` linked duplicate reprints, `20` linked recension variants).
    - `abhang` (`अभंग`, `wikisource_abhangagatha`): **`100`** works, **`710`** lines (partial witness).
    - `padavali` (`हिंदी पदावली`, `hindi_padavali`): **`170`** works, **`1,056`** lines (`core_ragas` 130, `poona_only` 14, `pandharpur_only` 13, `ghuman_only` 5, `sabangi_only` 3, `other_sources` 4, `sakhi` 1; `1` linked variant).
    - `supplemental_padavali_v4_appendix`: `0` works (omitted sentinel per `ANOM-4.1-002`).
  - **Frozen shard plan (4 shards, matching `docs/NAMDEV_SHARDING_CONTRACT.md` budgets):** `shabad` (`1..61`, 699 L), `abhang` (`1..100`, 710 L), `padavali-1` (`1..85`, 478 L), `padavali-2` (`86..170`, 578 L).
  - **Exact arithmetic:** `331` published + `39` duplicates + `21` variants + `0` exclusions = **`391`** source records (`invariant_holds: true`).
  - **Future site totals (existing 6 poets untouched):** **`7` poets, `3` stotras, `2,023` works, `5,426` compositions, `29,703` lines**.
  - **Alternative noted for Checkpoint 5 review:** publishing the `20` Hindi/Rajasthani SGGS recensions separately would expand `padavali` from `170` to `190` works (`351` total) instead of linking them as variants on their primary SGGS hymns (`331` total).
  - Added unit tests in `scripts/namdev/tests/test_reconciliation_and_census.py` (`3` new tests).
- State: step `5.3` completed via `state.complete_step` + `state.save_state`; next pending step `5.4` (Checkpoint 5 final).

## Checkpoint 5 (Final) — Phase 5 Exit Review (Step 5.4)

- Checkpoint timestamp: `2027-01-01T12:18:40Z`
- Phase 5 steps completed: `5.1` (whole-source orthography/OCR cleanup, commit `dc3fdad`), `5.2` (`reconcile.py` → `reconciliation.json`), `5.3` (`build_census.py` → `census.json`, `test_reconciliation_and_census.py`), `5.4` (Checkpoint 5 final).
- Scope (`e0823f5..HEAD`): strictly under `data/namdev/` and `scripts/namdev/`. Zero existing six-poet, three-stotra, generator, or frontend files modified.

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| No site publication & caches gitignored | PASS | `0` Namdev published site/content files; `0` tracked cache files; `4/4` locked caches gitignored. |
| Baseline file invariance | PASS | `27/28` Step 0.1 hashes unchanged (`AGENTS.md` updated once in Step 0.2 `23a69d9`; `28/28` unchanged vs `23a69d9`). |
| `extract_sggs_candidates.py --check` | PASS | `61 hymns from 60 BaniDB IDs, 699 lines, 33 angs, 18 raags`. |
| `parse_sggs.py --check` | PASS | `61 hymns, 699 lines, 33 angs, 18 raags, 61 rahaao lines`. |
| `parse_abhangagatha.py --check` | PASS | `100 abhangs, 710 stanza lines, 99 with signature, 1 truncated`. |
| `parse_padavali.py --check` | PASS | `230 pads, 1533 lines, 12 header repairs, 170 noise lines stripped`. |
| `apply_ocr_repairs.py --check` | PASS | `230 pads, 1533->1525 lines, 195 repaired records, 435 replacements, 14 unresolved`. |
| `reconcile.py --check` | PASS | `391 entries: unique=331, duplicate_of=39, variant_of=21, excluded=0; SGGS w/ parallel=57/61`. |
| `build_census.py --check` | PASS | `331 works, 331 comps, 2465 lines; 391 accounted; future site=7 poets, 2023 works, 5426 comps, 29703 lines`. |
| `unittest discover -s scripts/namdev/tests` | PASS | **`50/50`** tests in `14.013s`. |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `11/11` verified (`4 locked`, `7 probe_ephemeral`). |
| `state.py --validate` | PASS | `phase=5, step=5.4 -> 6.1, status=pending, completed=25; anomalies=26`. |
| `build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `git diff --check` | PASS | Clean. |

### 2027-01-01 — Step 5.4: Checkpoint 5 (final)

- Actions: verified all 7 deterministic `--check` generators, `50/50` unit tests, hygiene/provenance (`11/11`), baseline invariance, `build_site_data.py --check`, `verify_site_structure.py`, and `git diff --check`; recorded Checkpoint 5 summary and advanced `STATE.json` atomically to `current_phase: "6"`, `current_step: "6.1"` (`status: "pending"`, paused for user approval of the frozen `census.json` / `reconciliation.json` before authoring Phase 6 translations).
- Files changed: `scripts/namdev/reconcile.py`, `scripts/namdev/build_census.py`, `scripts/namdev/tests/test_reconciliation_and_census.py`, `data/namdev/canonical/reconciliation.json`, `data/namdev/canonical/census.json`, `scripts/namdev/logs/ANOMALIES.jsonl`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 5 (frozen census: `331` unique works / `2,465` lines vs optional `351` if publishing the `20` SGGS Hindi/Rajasthani recensions separately)**, then **6.1 — Lexicon, style spec, and wave schedule**.

### 2027-01-01 — Step 6.1: Lexicon, style spec, curated verifier, and wave packets

- Prerequisite: user approved Checkpoint 5 (`331` unique works / `2,465` lines) and authorized full Phase 6.
- Actions:
  - Authored `docs/NAMDEV_STYLE_SPEC.md` (dual-layer translation style, copyright firewall, exact schema & quality rules for all 331 works).
  - Authored `data/namdev/lexicon.json` (166 freshly authored Sant Bhasha / Old Hindi / SGGS / Marathi vocabulary entries with `roman`, `hi`, `en`, `lang`; zero placeholders, zero circular definitions, zero Devanagari in English/Roman fields) and `data/namdev/gloss_repair_map.json` (override-ready deterministic gloss cleanup registry).
  - Extended `scripts/namdev/verify_namdev.py` with `--validate-lexicon`, `--validate-curated <paths...>`, and `--require-full-census` enforcing exact locked `lines`/`gurmukhi_lines`/`source_sha256` preservation, `content_origin: "authored_fresh"`, 1:1 line/gloss/translation alignment, zero placeholders/circular glosses, zero Devanagari in English fields, zero Gurmukhi leakage, zero duplicate translations/themes, and commentary length.
  - Added `scripts/namdev/export_wave_packets.py` and generated gitignored source wave packets under `data/namdev/.cache/wave_packets/` covering all `331` works / `2,465` lines (`shabad`: 61/699L, `abhang`: 50/301L + 50/409L, `padavali`: 85/478L + 85/578L).
- Files changed: `docs/NAMDEV_STYLE_SPEC.md`, `data/namdev/lexicon.json`, `data/namdev/gloss_repair_map.json`, `scripts/namdev/verify_namdev.py`, `scripts/namdev/export_wave_packets.py`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Verification: `py_compile` PASS; `verify_namdev.py --validate-lexicon` PASS; `export_wave_packets.py` PASS (`331` works, `2,465` lines); `test_golden_fixtures.py` PASS (`9/9`); `state.py --validate` PASS; `git diff --check` clean.
- State: step `6.1` completed via `state.complete_step` + `state.save_state`; next pending step `6.2` (SGGS translation wave, followed by `6.3a`, `6.3b`, `6.4a`, `6.4b`, and `6.5` whole-Namdev audit / Checkpoint 6).

### 2027-01-01 — Step 6.2: Complete SGGS shabad translation wave (61/61 hymns, 699/699 lines)

- Actions:
  - Verified pre-existing untracked `data/namdev/curated/shabad/shabad_001_030.json` (`30` works, `304` lines, `492,382` B, sha256 `c7a3c093868983a5681fa33461937486abaaba4e4f1575b0ef5d25d3ad045c5b`).
  - Freshly authored SGGS shabads `31–61` (`31` works, `395` lines) across three balanced slices (`31–46`, `47–48`, `49–61`) directly from locked Devanagari/Gurmukhi originals per `docs/NAMDEV_STYLE_SPEC.md` and `data/namdev/lexicon.json`, then merged into `data/namdev/curated/shabad/shabad_031_061.json` (`wave_id: "6.2b"`, `622,431` B, sha256 `70bdc9c9caf6c68c4e1eb35572951c48d55006ada7cee03d62e85cedde451a97`).
  - Caught and repaired `1` case-insensitive circular gloss in `namdev_shabad_47` `english_gloss[27]` (`hari (Hari)` -> `hari (the Lord Hari)`); verified `0` empty glosses, `0` case-insensitive circular glosses, `0` placeholders, `0` Devanagari in English fields, `0` Gurmukhi leakage in Hindi fields, exact `lines`/`gurmukhi_lines`/`verse_ids`/`rahaao_indices`/`end_marker`/`source_sha256` equality against `data/namdev/raw/sggs.json` across all `61/61` hymns (including preserved spellings `सोुइन`, `गोुबिंदे`, `सोु`, `गोुसाई`).
  - Note: verified `data/namdev/lexicon.json` contains `164` entries (matching `STATE.json` `lexicon_entries: 164`; Step `6.1` prose above wrote `166`).
- Files changed (committed for Step `6.2`): `data/namdev/curated/shabad/shabad_001_030.json`, `data/namdev/curated/shabad/shabad_031_061.json`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Left untracked (for Steps `6.3`–`6.4`): `data/namdev/curated/abhang/abhang_001_050.json` (`50` works, `301` lines), `data/namdev/curated/padavali/padavali_001_043.json` (`43` works, `194` lines), `data/namdev/curated/padavali/padavali_129_170.json` (`42` works, `328` lines) — cross-checked together with `shabad/` (`196` works, `1,522` lines PASS).
- Existing site/corpus files changed: none.
- Verification: `verify_namdev.py --validate-curated data/namdev/curated/shabad` PASS (`61 works, 699 lines across 2 file(s)`); `verify_namdev.py --validate-curated data/namdev/curated` PASS (`196 works, 1522 lines across 5 file(s)`); `verify_namdev.py --validate-lexicon` PASS; `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `build_site_data.py --check` PASS (`1692 works, 5095 compositions, 27238 lines, 1689 files`); `verify_site_structure.py` PASS (`6 poets, 3 stotras, 3495 collection entries checked`); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `6.2` completed via `state.complete_step` + `state.save_state`; next pending step `6.3` (Marathi Abhangagatha translation wave — `1–50` drafted untracked, `51–100` remaining).

### 2027-01-01 — Step 6.3: Complete Marathi Abhangagatha translation wave (100/100 abhangs, 710/710 lines)

- Actions:
  - Verified pre-existing untracked `data/namdev/curated/abhang/abhang_001_050.json` (`50` works, `301` lines, `677,746` B, sha256 `b07c4eae8c6ee457303550e04c45628af2cc9a8ca636fa76c6e705c28512133d`).
  - Freshly authored Marathi abhangs `51–100` (`50` works, `409` lines) across three balanced slices (`51–68`, `69–84`, `85–100`) directly from locked Wikisource originals per `docs/NAMDEV_STYLE_SPEC.md` and `data/namdev/lexicon.json`, then merged into `data/namdev/curated/abhang/abhang_051_100.json` (`wave_id: "6.3b"`, `824,700` B, sha256 `c9dbfa3262343559bb9e51311f7974a060a0ad1ca8646ef97f272447a62414ea`).
  - Confirmed `namdev_abhang_82` (`truncated: true`, `signature_present: false`, `28` lines) ends literally at `हरी म्हणे मज` -> `"हरि कहते हैं, मुझे..."` / `"Hari says, to me..."` with no invented ending and explicit truncation commentary citing `ANOM-3.2-001`.
  - Verified `0` empty glosses, `0` case-insensitive circular glosses, `0` placeholders, `0` Devanagari in English fields, `0` Gurmukhi leakage, all `### ` commentary headings, and exact `lines`/`source_sha256`/`truncated`/`signature_present` match against `data/namdev/raw/abhangagatha.json` across all `100/100` abhangs (`710` lines).
- Files changed (committed for Step `6.3`): `data/namdev/curated/abhang/abhang_001_050.json`, `data/namdev/curated/abhang/abhang_051_100.json`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Left untracked (for Step `6.4`): `data/namdev/curated/padavali/padavali_001_043.json` (`43` works, `194` lines), `data/namdev/curated/padavali/padavali_129_170.json` (`42` works, `328` lines) — cross-checked together with `shabad/` and `abhang/` (`246` works, `1,931` lines PASS).
- Existing site/corpus files changed: none.
- Verification: `verify_namdev.py --validate-curated data/namdev/curated/abhang` PASS (`100 works, 710 lines across 2 file(s)`); `verify_namdev.py --validate-curated data/namdev/curated` PASS (`246 works, 1931 lines across 6 file(s)`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `build_site_data.py --check` PASS (`1692 works, 5095 compositions, 27238 lines, 1689 files`); `verify_site_structure.py` PASS (`6 poets, 3 stotras, 3495 collection entries checked`); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `6.3` completed via `state.complete_step` + `state.save_state`; next pending step `6.4` (Hindi Padavali wave — `1–43` and `129–170` drafted untracked, `44–128` remaining: `85` works / `534` lines).

### 2027-01-01 — Step 6.4: Complete Hindi Padavali translation wave (170/170 pads, 1,056/1,056 lines; 331/331 total curated)

- Actions:
  - Verified pre-existing untracked `data/namdev/curated/padavali/padavali_001_043.json` (`43` works, `194` lines, `462,421` B, sha256 `e1a0c90c8fa4039e96920c13d6dae253b6d84c9ce4219b12dbd03b58b6ed2fd3`) and `padavali_129_170.json` (`42` works, `328` lines, `625,923` B, sha256 `9668b3dbe893ba894828e484d1534fd6efa211c6df0b4db2e381e98e09354667`).
  - Freshly authored Hindi *Padavali* pads `44–128` (`85` works, `534` lines) across four balanced slices (`44–63`, `64–83`, `84–106`, `107–128`) directly from locked `canonical/padavali_repaired.json` originals per `docs/NAMDEV_STYLE_SPEC.md` and `data/namdev/lexicon.json`, using consistent ` · ` gloss separators, then merged into:
    - `data/namdev/curated/padavali/padavali_044_083.json` (`wave_id: "6.4a2"`, `40` works, `270` lines, `547,068` B, sha256 `007942333e87f2cee1038c19408ad600a3cace03d33e414d6cdca28210a3b9b2`)
    - `data/namdev/curated/padavali/padavali_084_128.json` (`wave_id: "6.4b1"`, `45` works, `264` lines, `568,384` B, sha256 `6d5408fdb2b217c94f420ea16985ff237125e0f9f0ebd0a7dab6af408f022311`)
  - Preserved `namdev_padavali_60` `ocr_uncertain` reading (`'रू .॥ई'`) and `notes` verbatim with cautious translation and explicit commentary note; preserved `namdev_padavali_101` Pandharpur `recension_variant` verbatim; documented Old Hindi/1970 OCR orthography variants in commentaries without modifying `lines`.
  - Deep-audited all **`331/331` curated works (`2,465` lines across `8` files)**: `0` line/sha256/notes mismatches, `0` translation-join parity mismatches, `0` missing `### ` commentary headings, `0` empty gloss lines, `0` case-insensitive circular glosses.
- Files changed: `data/namdev/curated/padavali/padavali_001_043.json`, `data/namdev/curated/padavali/padavali_044_083.json`, `data/namdev/curated/padavali/padavali_084_128.json`, `data/namdev/curated/padavali/padavali_129_170.json`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing site/corpus files changed: none.
- Verification: `verify_namdev.py --validate-curated data/namdev/curated/padavali` PASS (`170 works, 1056 lines across 4 file(s)`); `verify_namdev.py --validate-curated data/namdev/curated --require-full-census` PASS (`331 works, 2465 lines across 8 file(s)`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `build_site_data.py --check` PASS (`1692 works, 5095 compositions, 27238 lines, 1689 files`); `verify_site_structure.py` PASS (`6 poets, 3 stotras, 3495 collection entries checked`); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `6.4` completed via `state.complete_step` + `state.save_state`; next pending step `6.5` (whole-Namdev content audit and Checkpoint 6 final).

## Checkpoint 6 (Final) — Phase 6 Exit Review (Step 6.5)

- Checkpoint timestamp: `2027-01-01T13:07:44Z`
- Phase 6 steps completed: `6.1` (`33a9376` — style spec, `164`-entry lexicon, gloss repair map, verifier, wave packets), `6.2` (`d41d799` — SGGS `61/61` hymns, `699` lines), `6.3` (`b8addfc` — Marathi *Abhangagatha* `100/100` abhangs, `710` lines), `6.4` (`ec734ba` — Hindi *Padavali* `170/170` pads, `1,056` lines), `6.5` (Checkpoint 6 final).
- Scope (`33a9376..HEAD`): strictly `8` curated JSON files under `data/namdev/curated/` + `scripts/namdev/logs/STATE.json` + `scripts/namdev/logs/REPO_AUDIT.md`. `git diff --name-only 47114b0..HEAD` outside `data/namdev/`, `scripts/namdev/`, `docs/NAMDEV_*`, `AGENTS.md`, `.gitignore`: **`NONE`**. Zero Namdev site/content publication files exist yet (scheduled for Phase 7).

### Curated corpus summary (`331` works / `2,465` lines / `8` files / `4,821,055` B)

| File | Works | Lines | Bytes | SHA-256 |
|---|---:|---:|---:|---|
| `data/namdev/curated/shabad/shabad_001_030.json` | 30 | 304 | 492,382 | `c7a3c093868983a5681fa33461937486abaaba4e4f1575b0ef5d25d3ad045c5b` |
| `data/namdev/curated/shabad/shabad_031_061.json` | 31 | 395 | 622,431 | `70bdc9c9caf6c68c4e1eb35572951c48d55006ada7cee03d62e85cedde451a97` |
| `data/namdev/curated/abhang/abhang_001_050.json` | 50 | 301 | 677,746 | `b07c4eae8c6ee457303550e04c45628af2cc9a8ca636fa76c6e705c28512133d` |
| `data/namdev/curated/abhang/abhang_051_100.json` | 50 | 409 | 824,700 | `c9dbfa3262343559bb9e51311f7974a060a0ad1ca8646ef97f272447a62414ea` |
| `data/namdev/curated/padavali/padavali_001_043.json` | 43 | 194 | 462,421 | `e1a0c90c8fa4039e96920c13d6dae253b6d84c9ce4219b12dbd03b58b6ed2fd3` |
| `data/namdev/curated/padavali/padavali_044_083.json` | 40 | 270 | 547,068 | `007942333e87f2cee1038c19408ad600a3cace03d33e414d6cdca28210a3b9b2` |
| `data/namdev/curated/padavali/padavali_084_128.json` | 45 | 264 | 568,384 | `6d5408fdb2b217c94f420ea16985ff237125e0f9f0ebd0a7dab6af408f022311` |
| `data/namdev/curated/padavali/padavali_129_170.json` | 42 | 328 | 625,923 | `9668b3dbe893ba894828e484d1534fd6efa211c6df0b4db2e381e98e09354667` |

### Strict quality & exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| Full 331-work strict Python audit | PASS | `0` defects: `canonical_order` `1..331` contiguous; `331/331` exact `lines`/`first_line`/`source_sha256`/`notes` preservation; `61/61` SGGS `gurmukhi_lines`/`verse_ids`/`rahaao_indices`/`end_marker`/`raga`/`ang`/`banidb_shabad_id`; `58` variant-linked works (`57` SGGS + `namdev_padavali_101`) match `reconciliation.json`; `0` empty/circular/placeholder/script-leak defects; `hi_tr=331`, `en_tr=331`, `theme_hi=331`, `theme_en=331`, `titles=331` unique; `commentary` `min=261` / `avg=452` / `max=918` chars (all `### `); `tags` `4–5` per work; `5/5` `ocr_uncertain` pads (`16, 60, 135, 150, 161`) noted in commentary; `namdev_abhang_82` truncated (`ANOM-3.2-001`) preserved without invented ending. |
| `verify_namdev.py --validate-curated data/namdev/curated --require-full-census` | PASS | `331 works, 2465 lines across 8 file(s)`. |
| `verify_namdev.py --validate-lexicon` | PASS | `164` freshly authored entries. |
| 7 deterministic generator `--check` gates | PASS | `extract_sggs_candidates`, `parse_sggs`, `parse_abhangagatha`, `parse_padavali`, `apply_ocr_repairs`, `reconcile`, `build_census`. |
| `unittest discover -s scripts/namdev/tests` | PASS | `50/50` tests in `11.247s`. |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `11/11` verified (`4 locked`, `7 probe_ephemeral`). |
| Baseline file invariance | PASS | `15/16` key Step 0.1 hashes unchanged (`AGENTS.md` updated once in Step `0.2` `23a69d9`; `16/16` unchanged vs `23a69d9`). |
| `build_site_data.py --check` | PASS | `1692 works, 5095 compositions, 27238 lines, 1689 files`. |
| `verify_site_structure.py` | PASS | `6 poets, 3 stotras, 3495 collection entries checked`. |
| `state.py --validate` & `git diff --check` | PASS | `phase=6, step=6.5 -> 7.1, status=pending, completed=30; anomalies=26` (`0` unresolved open gaps). |

### 2027-01-01 — Step 6.5: Checkpoint 6 (final)

- Actions: executed full 331-work strict audit, all 7 deterministic `--check` gates, `50/50` unit tests, hygiene/provenance (`11/11`), baseline invariance check, site-data/structure gates, and scope isolation check; note that `namdev_manifest.js`, `namdev_data.json`, `namdev_data.js`, and Markdown/site outputs are intentionally deferred to Phase 7 (`7.1–7.5`).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Existing site/corpus files changed: none.
- Next pending step: **User review & approval of Checkpoint 6**, then **7.1 — Namdev publisher (`scripts/namdev/publish.py`)**.

### 2027-01-01 — Step 7.1: Deterministic Namdev publisher (`scripts/namdev/publish.py`)

- Prerequisite: user approved Checkpoint 6 (`continue`).
- Actions:
  - Implemented deterministic, atomic publisher `scripts/namdev/publish.py` (`--check`, `--summary`) joining `data/namdev/canonical/census.json` with all `8` curated files under `data/namdev/curated/` (strictly verified via `verify_namdev.validate_curated_paths(..., require_full_census=True)` + `schema.validate_canonical_work`).
  - Published `6` deterministic outputs (`331` works, `331` compositions, `2,465` lines, `34` notes, `60` variants):
    - `data/namdev/namdev_manifest.js`: `368,597` B, sha256 `3ee0876977448ec0c3b672f7cc10fe80364df23096ee4fd5a7d4c8334c4be976`
    - `data/namdev/namdev_data.json`: `4,760,745` B, sha256 `96de0bbf6e21a3ba74fc10767adedb11123ac253f0224387de8ccd91c0f54639`
    - `data/namdev/namdev_data.js`: `4,760,854` B, sha256 `becaebf2ac774ece00e5189d366d3473d023e1871925fc56c6dcce964506840f` (exact JSON parity)
    - `content/namdev/Sant_Namdev_Shabad_Trilingual.md`: `721,992` B, sha256 `686ede794f82bdf0653a900a76fcef544824abb7fb884223d00fb02783bceeb2`
    - `content/namdev/Sant_Namdev_Abhang_Trilingual.md`: `971,664` B, sha256 `dad43fd900c22d0dfcac15cfb7a771feb0a4cb4d862b088e466e326206f7ef97`
    - `content/namdev/Sant_Namdev_Padavali_Trilingual.md`: `1,452,288` B, sha256 `9624d5b829d212b264f010e23957dfebf501780fa95d55d49621ce51541dc4bf`
  - Added `scripts/namdev/tests/test_publish.py` (`2` new tests: idempotency/JS-JSON parity + Markdown anchor/placeholder check) and updated `scripts/namdev/tests/test_golden_fixtures.py` (`test_verifier_readiness_and_provenance_strict_checks`) to assert `vn.main(["--strict", "--summary"]) == 0` now that all `8/8` required corpus artifacts exist (keeping the empty-root failure check intact).
  - Added the `3` static `content/namdev/*_Trilingual.md` edition links to `llms.txt` (leaving top archive summary and manifest/search links at 6 poets until Steps `7.2`–`7.3`).
- Files changed: `scripts/namdev/publish.py`, `scripts/namdev/tests/test_publish.py`, `scripts/namdev/tests/test_golden_fixtures.py`, `data/namdev/namdev_manifest.js`, `data/namdev/namdev_data.json`, `data/namdev/namdev_data.js`, `content/namdev/Sant_Namdev_Shabad_Trilingual.md`, `content/namdev/Sant_Namdev_Abhang_Trilingual.md`, `content/namdev/Sant_Namdev_Padavali_Trilingual.md`, `llms.txt`, `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Existing six-poet / three-stotra / `data/site/` files changed: none.
- Verification: idempotent 2× publish + `publish.py --check` PASS (`331 works, 2465 lines, 34 notes, 60 variants, 6 files`); `verify_namdev.py --summary` PASS (`ready: true, error_count: 0`); `unittest discover -s scripts/namdev/tests` PASS (`52/52` in `12.749s`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `build_site_data.py --check` PASS (`1692 works, 5095 compositions, 27238 lines, 1689 files`); `verify_site_structure.py` PASS (`6 poets, 3 stotras, 3495 collection entries checked`); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `7.1` completed via `state.complete_step` + `state.save_state`; next pending step `7.2` (extend `scripts/site/build_site_data.py` with sharded `sant-namdev` output).

### 2027-01-01 — Step 7.2: Extend `build_site_data.py` with sharded `sant-namdev` output

- Actions:
  - Snapshotted `23` baseline SHA-256 hashes covering all six existing poets' `manifest.json`, `search/<poet>.json`, `works/*.json` aggregates, and `search/stotras.json` prior to regeneration.
  - Added `sant-namdev` metadata and genre counts (`331` works) and updated `total_compositions: 2023` in `data/hub_manifest.js`.
  - Extended `scripts/site/build_site_data.py` per `docs/NAMDEV_SHARDING_CONTRACT.md` §4:
    - Added `sant-namdev` (`sharded: True`) to `POETS`, `EXPECTED_WORK_TOTALS["sant-namdev"] = 331`, `EXPECTED_SITE_TOTAL = 2023`, `supplemental_padavali_v4_appendix` to `SCOPE_ORDER`/`SCOPE_LABELS`, and `SEARCH_FILE_NAMES["sant-namdev"]`.
    - Preserved frozen census grouping (`raag-*`, `abhangagatha-wikisource`, `padavali` section groups, plus `appendix-v4` support) in `_assign_group_metadata`.
    - Added `_extract_namdev_entries` indexing both Devanagari `lines` and SGGS `gurmukhi_lines`.
    - Added `cfg.get("sharded")` emission branch emitting `manifests/<id>.json`, `manifest.json` (`poet_manifest_index`), `search/sant-namdev/<id>.json`, `search/sant-namdev.json` (`poet_search_index_shards`), `works/<uid>.json`, catalog `manifest_sharded: true` / `sharded: true` flags, and `site_report.json` shard/budget metadata — validated inline against `scripts/namdev/shard_contract.py`.
  - Rebuilt `data/site/`: **`2,023` works, `5,426` compositions, `29,703` lines, `2,030` files (`60,134,663` B)** — matching frozen Phase 5 `census.json` exactly (`+341` files = `331` work chunks + `2` indexes + `8` shards).
- Budget & invariance metrics:
  - Existing 6 poets + 3 stotras invariance: **`23/23` identical** (`diffs=[]`).
  - `catalog.js`: `97,142` B / `262,144` B; `manifest_index`: `1,303` B / `102,400` B; `search_index`: `1,113` B / `102,400` B; max work chunk: `59,769` B / `256,000` B.
  - Manifest shards (≤ `307,200` B): `shabad` `64,103` B, `abhang` `109,264` B, `padavali-1` `91,354` B, `padavali-2` `90,810` B.
  - Search shards (≤ `1,048,576` B): `shabad` `613,385` B, `abhang` `812,158` B, `padavali-1` `555,738` B, `padavali-2` `628,852` B.
  - `budget_checks`: all `11/11` `True`; `shard_contract.validate_sharded_bundle`: `0` errors.
- Files changed: `data/hub_manifest.js`, `scripts/site/build_site_data.py`, `data/site/catalog.js`, `data/site/site_report.json`, `data/site/poets/sant-namdev/**` (`336` files), `data/site/search/sant-namdev.json`, `data/site/search/sant-namdev/**` (`4` files), `scripts/namdev/logs/STATE.json`, `scripts/namdev/logs/REPO_AUDIT.md`.
- Note: `verify_site_structure.py` and `audit_all_translations.py` still expect `6` poets / `1,692` works until Step `7.3` updates them as scheduled in `docs/NAMDEV_PLAN.md`.
- Verification: `py_compile` PASS; `build_site_data.py` PASS; `build_site_data.py --check` PASS; `23/23` invariance PASS; `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `7.2` completed via `state.complete_step` + `state.save_state`; next pending step `7.3` (update `audit_all_translations.py`, `verify_site_structure.py`, and `llms.txt`).

### 2027-01-01 — Step 7.3: Integrate whole-site audits & static discovery (7 poets / 2,023 works PASS)

- Actions:
  - Updated `scripts/audit_all_translations.py` (`EXPECTED_TOTAL_WORKS = 2023`, added `namdev` config and `namdev`/`sant_namdev`/`sant-namdev` aliases).
  - Updated `scripts/verify_entire_archive.py` banner/docstring to `2,023 works`.
  - Updated `scripts/site/verify_site_structure.py` to `EXPECTED_COUNTS = {poets: 7, stotras: 3, works: 2023, compositions: 5426, lines: 29703}`, added `catalog.js` ≤ `256 KiB` budget check, and branched on `shard_contract.detect_manifest_kind` / `detect_search_kind` (enforcing flat arrays/indexes on the 6 legacy poets and full `shard_contract.validate_sharded_bundle` + byte/SHA-256/version/chunk-budget checks on `sant-namdev`).
  - Updated `llms.txt` top summary (`2,023 works / 5,426 compositions / 29,703 lines across seven Indian mystic poets`), home link description, and links to `data/site/poets/sant-namdev/manifest.json` and `data/site/search/sant-namdev.json`.
  - First strict audit caught **`12` Hindi `circular_definition_hi_lines` hits** (0 EN hits) where `audit_all_translations.is_circular_pair` strips meta words (`है`/`का`/`ही`/`भी`): fixed all `12` directly in their curated source files (`abhang_86` L9, `abhang_98` L1, `padavali_1` L2, `padavali_2` L3, `padavali_8` L3, `padavali_16` L2, `padavali_52` L2, `padavali_108` L1, `padavali_118` L0, `shabad_13` L7, `shabad_46` L12, `shabad_54` L3), then regenerated via `publish.py` and `build_site_data.py` (`2,023` works, `5,426` comps, `29,703` lines, `2,030` files, `60,135,553` B).
- Verification:
  - `audit_all_translations.py --strict --summary`: **`RESULT: PASS (7 passed, 0 failed)`** (`2023/2023` works, `0` failing checks on all 7 poets incl. `namdev: 331 works, 2465 lines`).
  - `verify_entire_archive.py`: **`RESULT: PASS (7 passed, 0 failed)`**.
  - `verify_site_structure.py`: **`PASS (2023 works, 5426 compositions, 29703 lines, 7 poets, 3 stotras, 3495 collection entries checked)`**.
  - `publish.py --check` PASS (`331w, 2465L, 34n, 60v, 6 files`); `verify_namdev.py --validate-curated --require-full-census` PASS; `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `23/23` existing six-poet + stotra invariance PASS; `unittest` PASS (`52/52` in `11.344s`); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `7.3` completed via `state.complete_step` + `state.save_state`; next pending step `7.4` (frontend integration in `assets/js/app.js` and `index.html`).

### 2027-01-01 — Step 7.4: Frontend shard-aware loader integration (`assets/js/app.js`, `index.html`)

- Actions:
  - Extended `assets/js/app.js` with generic flat + sharded manifest/search loaders (`isShardedManifestPoet`, `isShardedSearchPoet`, `mergePoetManifestEntries`, `ensureManifestIndexLoaded`, `ensureManifestShardsLoaded`, `ensureManifestForGenre`, `ensureManifestForWork`, `ensureManifestForUids`, `ensurePoetSearchShardIndexLoaded`), leaving all 6 legacy flat poets' execution paths unchanged.
  - Wired per-route lazy loading with `state.routeToken` cancellation and progress reporting: `#/sant-namdev/` landing renders from `catalog.directory` (`0` fetches); genre browse fetches only matching genre shards; work routes fetch only the covering shard + 1 work chunk (also fixed `ensureWorkLoaded` to call `ensureManifestForUids` instead of `ensureManifestLoaded`); sidebar dropdown triggers targeted shard loads on demand; bookmarks resolve saved UIDs via targeted shards; search loads only matching genre search shards with cache reuse across queries.
  - Updated `index.html` static metadata/title/description/OG/header/search placeholder/footer counts from `1,692` (6 poets) to `2,023` (7 poets incl. Sant Namdev), added `#/sant-namdev/` footer link, and bumped script cache-busters to `?v=20270101-namdev1` (eager scripts remain only `catalog.js` + `app.js`).
  - Updated `scripts/site/verify_site_structure.py` string checks (`"2,023"` + sharded loader hook names + selective `ensureManifestForGenre` check in `showSearchPage`).
- Files changed: `assets/js/app.js`, `index.html`, `scripts/site/verify_site_structure.py`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Verification: `node --check assets/js/app.js` PASS; `7/7` Node.js VM shard smoke tests PASS (`0` fetches on `#/sant-namdev/`, targeted `shabad`/`padavali-2`/`abhang` shard fetches on browse/work/bookmarks/search, cache reuse on full Namdev search, legacy flat `sheikh-farid` intact); `verify_site_structure.py` PASS (`2023 works, 5426 compositions, 29703 lines, 7 poets, 3 stotras, 3495 collection entries checked`); `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified); `git diff --check` clean.
- Anomalies: none new (ledger remains `26` rows, `0` unresolved open gaps).
- State: step `7.4` completed via `state.complete_step` + `state.save_state`; next pending step `7.5` (Phase 7 integration gate and Checkpoint 7 final).

## Checkpoint 7 (Final) — Phase 7 Exit Review (Step 7.5)

- Checkpoint timestamp: `2027-01-01T13:50:40Z`
- Phase 7 commits on `origin/main`:
  - `6e5823c` — Step `7.1`: `scripts/namdev/publish.py`, `namdev_manifest.js`, `namdev_data.{json,js}`, `3` `content/namdev/*_Trilingual.md` volumes, `test_publish.py`, `llms.txt` MD links
  - `8979694` — Step `7.2`: `data/hub_manifest.js`, `scripts/site/build_site_data.py` sharded `sant-namdev` output (`2,023` works / `5,426` comps / `29,703` lines / `2,030` files)
  - `06570a2` — Step `7.3`: `audit_all_translations.py`, `verify_entire_archive.py`, `verify_site_structure.py` sharded contract checks, `llms.txt` 7-poet summary + manifest/search links, `12` source Hindi circular-gloss fixes regenerated
  - `d1bec48` — Step `7.4`: shard-aware lazy loaders in `assets/js/app.js` (`7/7` Node smoke tests PASS), `index.html` static counts updated to `2,023` (7 poets), cache-busters bumped to `?v=20270101-namdev1`

### Exit-gate summary

| Check | Result | Evidence |
|---|---|---|
| `build_site_data.py --check` | PASS | `2023 works, 5426 compositions, 29703 lines, 2030 files` (`60,135,553` B, `2,005` JSON work chunks). |
| `verify_site_structure.py` | PASS | `2023 works, 5426 compositions, 29703 lines, 7 poets, 3 stotras, 3495 collection entries checked`. |
| `audit_all_translations.py --strict --summary` | PASS | **`7 passed, 0 failed`** (`2023/2023` works, `0` failing checks across all 7 poets incl. `namdev: 331w, 2465L`). |
| `verify_entire_archive.py` | PASS | **`7 passed, 0 failed`** (`2023/2023` works). |
| `publish.py --check` | PASS | `331 works, 2465 lines, 34 notes, 60 variants, 6 files`. |
| `verify_namdev.py --summary` / `--validate-lexicon` / `--validate-curated --require-full-census` | PASS | `ready: true, error_count: 0`; `164` lexicon entries; `331 works, 2465 lines across 8 file(s)`. |
| `audit_guard.py --hygiene --provenance` | PASS | `0` violations, `11/11` verified (`4 locked`, `7 probe_ephemeral`). |
| `reconcile.py --check` & `build_census.py --check` | PASS | `391 -> 331 unique, 39 dup, 21 var, 0 excluded`; future site totals exact. |
| `unittest discover -s scripts/namdev/tests` | PASS | `52/52` tests in `13.682s`. |
| `node --check assets/js/app.js` (+ Step `7.4` Node VM smoke tests) | PASS | Zero syntax issues; `7/7` shard-isolation & cache-reuse tests PASS. |
| Existing 6-poet + 3-stotra invariance | PASS | **`23/23` identical** (`diffs=[]`). |
| Payload budgets (`catalog`, indexes, shards, chunks) | PASS | `catalog.js` `97,142 / 262,144` B; `manifest_index` `1,303 / 102,400` B; `search_index` `1,113 / 102,400` B; max work chunk `59,769 / 256,000` B; `11/11` `budget_checks: True`. |
| `state.py --validate` & `git diff --check` | PASS | `phase=7, step=7.5 -> 8.1, status=pending, completed=35; anomalies=26` (`0` unresolved open gaps). |

### 2027-01-01 — Step 7.5: Checkpoint 7 (final)

- Actions: executed full Phase 7 integration gate suite confirming all 7 poets / 2,023 works, all shard budgets, `23/23` six-poet + stotra invariance, and clean working tree; advanced `STATE.json` atomically to `current_phase: "8"`, `current_step: "8.1"` (`status: "pending"`, paused for user review before Phase 8 release validation, docs, and final report).
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Next pending step: **User review & approval of Checkpoint 7**, then **Phase 8 (`8.1` full regression/determinism/hygiene validation, `8.2` docs & `docs/NAMDEV_AUDIT_REPORT.md`, `8.3` final acceptance checkpoint)**.

### 2027-01-01 — Step 8.1: Full regression, double-rebuild determinism, and hygiene validation

- Prerequisite: user authorized Steps `8.1`, `8.2`, and `8.3` (`continue 8.1, 8.2 and 8.3`).
- Actions & results:
  - All `7` Namdev deterministic `--check` gates: **PASS** (`extract_sggs_candidates`, `parse_sggs`, `parse_abhangagatha`, `parse_padavali`, `apply_ocr_repairs`, `reconcile`, `build_census`).
  - Double-rebuild determinism: `publish.py` 2× rebuild **PASS (`6/6` byte-identical)**; `build_site_data.py` 2× rebuild **PASS (`12/12` key files byte-identical)**.
  - Existing six-poet + three-stotra invariance: **`23/23` identical** (`diffs=[]`).
  - Forbidden tracked artifacts scan (`git ls-files`): **`0` found** (no caches, PDFs, DjVu, SQLite, images, or OCR dumps tracked).
  - Full verifiers & checks: `publish.py --check` PASS, `build_site_data.py --check` PASS (`2023w, 5426c, 29703L, 2030 files`), `verify_site_structure.py` PASS (`7 poets, 3 stotras, 3495 collection entries`), `verify_namdev.py --summary` PASS (`ready: true, error_count: 0`), `audit_guard.py --hygiene --provenance` PASS (`0` violations, `11/11` verified), `state.py --validate` PASS (`anomalies=26`, `0` unresolved open gaps), `unittest` PASS (`52/52` in `11.182s`), `node --check assets/js/app.js` PASS, `git diff --check` clean.
  - Note: `audit_all_translations.py --strict --summary` and `verify_entire_archive.py` verified **`PASS (7 passed, 0 failed)`** at Step `7.5` (`ac8cd0f`), with zero corpus/data changes since.
- Files changed: `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- State: step `8.1` completed via `state.complete_step` + `state.save_state`; next step `8.2` (documentation and `docs/NAMDEV_AUDIT_REPORT.md`).

### 2027-01-01 — Step 8.2: Documentation and release report (`docs/NAMDEV_AUDIT_REPORT.md`, `README.md`, `AGENTS.md`)

- Actions:
  - Authored `docs/NAMDEV_AUDIT_REPORT.md` summarizing source families & SHA-256 locks, frozen `391 -> 331` census & reconciliation, translation/gloss/commentary quality metrics, sharded byte budgets (`11/11` PASS), `23/23` six-poet + stotra invariance, anomalies ledger (`26` rows, `0` unresolved open gaps), verification evidence, residual decisions, and milestone commits.
  - Updated `README.md` to `7 poets + 3 stotras / 2,023 works / 5,426 compositions / 29,703 lines`, added `भाग 6: संत नामदेव (331 Unique Works)` with all 3 Markdown links, and added the Sant Namdev rebuild pipeline commands.
  - Updated `AGENTS.md` canonical counts (`2,023` site works), `node` availability note, and Key Files references (`docs/NAMDEV_AUDIT_REPORT.md`, `data/namdev/`, `content/namdev/`, `scripts/audit_all_translations.py`, `verify_site_structure.py`, `verify_namdev.py`).
- Files changed: `docs/NAMDEV_AUDIT_REPORT.md`, `README.md`, `AGENTS.md`, `scripts/namdev/logs/REPO_AUDIT.md`, `scripts/namdev/logs/STATE.json`.
- Verification: `state.py --validate`, `git diff --check` clean; no corpus/code/site files changed.
- State: step `8.2` completed via `state.complete_step` + `state.save_state`; next step `8.3` (final review checkpoint and milestone record).

## Final Milestone Record — Step 8.3 (ALL PHASES 0–8 COMPLETE)

- Finalized timestamp: `2027-01-01T13:55:00Z`
- Overall status: **`done` (`38/38` completed steps across Phases 0–8)**; awaiting final user acceptance.
- Final site totals: **`7` poets, `3` classical stotras, `2,023` works, `5,426` compositions, `29,703` lines, `2,030` generated site files (`60,135,553` B), `45` Markdown editions.**
- Sant Namdev (`sant-namdev`): **`331` unique works / `331` compositions / `2,465` lines** (`61` SGGS shabads, `100` Marathi abhangs, `170` Hindi *Padavali* pads; `39` duplicate reprints + `21` recension variants linked; `0` excluded; Vol. 4 appendix omitted pending PD witness).
- Quality & invariance: **`0` audit defects** (`audit_all_translations.py --strict`: `7/7` PASS, `2,023/2,023` works), **`23/23`** existing six-poet + three-stotra SHA-256 invariance identical, **`11/11`** shard byte budgets PASS, **`6/6`** `publish.py` & **`12/12`** `build_site_data.py` 2× rebuild determinism PASS, **`52/52`** unit tests PASS, **`7/7`** Node.js shard smoke tests PASS, **`0` forbidden tracked artifacts**, **`0` unresolved open anomalies**.
- Milestone commit chain on `origin/main` (since `47114b0`): Phase 0 (`3395f09..3c7abd5`), Phase 1 (`c62bb06..78237ac`), Phase 2 (`dd83e79..16ab9f3`), Phase 3 (`dfacadc..9c2a966`), Phase 4 (`b86aa05..e0823f5`), Phase 5 (`dc3fdad..c75701c`), Phase 6 (`33a9376..837a3c0`), Phase 7 (`6e5823c..ac8cd0f`), Phase 8 (`7e03717`, `4167cd1`, and this final Step `8.3` milestone commit).
- Audit report: `docs/NAMDEV_AUDIT_REPORT.md`.

### 2027-01-02 — Post-Phase-8 Visual OCR Audit & Repair Pass (Option 3: R1 + R2 + R3)

- Scope: full 66-page blind verbatim visual OCR of 1970 *Shri Namdev Gatha* Hindi *Padavali* (`pp. 807–872`, `[२१०८]–[२३३७]`, `1,525` lines) against native `911×1460` JPG scans in gitignored `data/namdev/.cache/`, diffed line-by-line against `padavali_repaired.json`, followed by zoomed crop verification and source-first repairs.
- Repairs applied:
  - Added optional `page_ref_rules` support to `scripts/namdev/apply_ocr_repairs.py`.
  - Updated `data/namdev/repair_map.json`: `1,091` `OCR-VIS-*` rules (`targeted_line_rules`: `59 -> 1,150`), `23` `page_ref_rules`, `applied_replacements`: `435 -> 1,289`, `repaired_records`: `195 -> 230`, `unresolved_readings`: `14 -> 2` (`namdev_padavali_185` `[2292]` literal print typo `विठ्ठस(ल)` p. 856; `namdev_padavali_72` `[2179]` physical whiteout damage `रु … ाई` p. 824). Conservative policy retained for `nasal_dot_diff`, `nukta_only`, `anusvara_vs_chandrabindu`, and inline `[?]` spots.
  - Updated `data/namdev/curated/padavali/*.json` (`169/170` works, `767` lines, `64` titles, `126` gloss headwords, `15` `source_ref` page numbers, scholarly meaning fixes incl. `ठण→लूण`, `नाहा→नाला`, `सुते→सुन्ने` ("of gold"), `नामातृ हिझूठारे→नामा तू हि झूठा रे`, `कंस कीज→कैसैं कीजै`, `भूद्ध→भृङ्ग`, `सौतळ→सीतल`, `म्रम्हंड→ब्रम्हंड`, and `3` circular-gloss fixes).
  - Updated `scripts/namdev/tests/fixtures/ocr_padavali_repair_fixture.json` and `scripts/namdev/tests/test_padavali.py`.
  - Regenerated `padavali_repaired.json`, `reconciliation.json` (`0` disposition/link flips), `census.json`, all `6` `publish.py` artifacts (`331` works / `2,465` lines / `31` notes / `60` variants), and `data/site/**` (`2,023` works / `5,426` comps / `29,703` lines / `2,030` files / `60,135,020` B).
- Verification: `apply_ocr_repairs.py --check`, `reconcile.py --check`, `build_census.py --check`, `publish.py --check`, `unittest` (`52/52`), `audit_all_translations.py --strict` (`7 passed, 0 failed`), `verify_site_structure.py` (`PASS`), `verify_namdev.py --hygiene --strict` (`0` violations), `node --check assets/js/app.js`, and `git diff --check` all **PASS**.
- `STATE.json` remains `phase=8, step=8.3, status=done, completed=38`.
