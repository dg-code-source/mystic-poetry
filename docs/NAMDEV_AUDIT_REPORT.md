# Sant Namdev Ingestion — Final Audit & Release Report

**Plan:** `docs/NAMDEV_PLAN.md`  
**Sharding Contract:** `docs/NAMDEV_SHARDING_CONTRACT.md`  
**Style Spec:** `docs/NAMDEV_STYLE_SPEC.md`  
**Public Poet ID / Routes:** `sant-namdev` (`#/sant-namdev/`, `#/sant-namdev/<genre>/`, `#/sant-namdev/<genre>-<id>`)  
**Pipeline Workspace:** `scripts/namdev/` · `data/namdev/` · `content/namdev/`  
**Status:** **PASS — Complete (Phases 0–8; ready for final acceptance at Step `8.3`)**  
**Date:** 2027-01-01

---

## 1. Executive Summary

Sant Namdev (`संत नामदेव`, 1270–1350 CE) has been ingested, reconciled, freshly translated across all three trilingual layers, published deterministically, and integrated into the Mystic Poetry Archive via the additive sharded manifest/search contract — with **zero defects**, **zero forbidden tracked artifacts**, **double-rebuild byte determinism**, and **`23/23` byte-for-byte invariance** across the six existing poets and three classical stotras.

| Metric | Baseline (Step 0.1) | Added (Sant Namdev) | Final Site Total |
|---|---:|---:|---:|
| Poets | 6 | 1 | **7** |
| Classical Stotras | 3 | 0 | **3** |
| Works | 1,692 | 331 | **2,023** |
| Compositions | 5,095 | 331 | **5,426** |
| Lines | 27,238 | 2,465 | **29,703** |
| Generated Site Files (`data/site/`) | 1,689 | +341 | **2,030** |
| Site Size (`data/site/`) | 52,606,792 B | +7,528,761 B | **60,135,553 B** |
| Generated Markdown Editions (`content/`) | 42 | +3 | **45** |

---

## 2. Source Families, Provenance Locks & Copyright Firewall

Originals were imported strictly from public-domain / access witnesses with factual metadata only; **every** gloss, line translation, poetic translation, theme, tag, and commentary entry is freshly authored (`content_origin: "authored_fresh"`). No modern copyrighted translations, BaniDB English fields, Callewaert & Lath (1989), or 1970 *Shri Namdev Gatha* editorial prose/footnotes were copied.

### Locked Witnesses (`data/namdev/provenance_manifest.json` — `4` locked, `7` ephemeral probes; `11/11` verified)

| Provenance ID | Witness | Bytes | SHA-256 | Role |
|---|---|---:|---|---|
| `sggs_banidb_writer13_locked` | BaniDB v2 API (`writerId=13`, Gurmukhi only) | 346,601 | `5761995ddac0c85e0f275c2b7d45b2942f892238ed793c2e7c5ccff5f16ce156` | `61` SGGS hymns (`60` BaniDB IDs; `shabadId=2754` split at `verseId=30799`), `699` lines, `33` angs, `18` raags |
| `wikisource_mr_abhangagatha_locked` | Marathi Wikisource (`pageid=5055`, `revid=173076`) | 108,848 | `12cabd22f4c50b8792cf3f53f9a6facf91521f718b124e35f346e6876bec8140` | `100` Marathi abhangs (`710` lines; partial witness; `#82` truncated) |
| `archive_1970_gatha_202406_locked` | Archive.org `sant-namdev_202406` OCR (`pp. 805–872`) | 3,976,077 | `b46ae08f275940942cf8d2118929e66b417c1b11d8bd01ae6815b2f600ee97c7` | Primary witness for `230` Hindi *Padavali* pads (`[2108]–[2337]`, `1,533→1,525` repaired lines) |
| `archive_1970_gatha_namdevgatha_locked` | Archive.org `Namdevgatha` OCR (`pp. 805–872`) | 4,089,931 | `fd66157b75f4c47fa4160410a3f845751dcd2b419fe3d3c79b352445ea1418d7` | Secondary cross-check OCR witness for Hindi *Padavali* |

- Seven historical discovery probes (`banidb_openapi_v2`, `sggs_banidb_writer13_search`, `sggs_banidb_writer13_ang_lines`, `wikisource_mr_abhangagatha_rev173076`, `archive_1970_gatha_namdevgatha_djvu`, `archive_1970_gatha_202406_djvu`, `archive_old_gatha_djvu`) remain tagged `lock_status: "probe_ephemeral"` by design.
- All raw dumps, OCR texts, wave packets, and caches live strictly in gitignored `data/namdev/.cache/` (**`0` forbidden tracked artifacts**).
- `padavali_v4_appendix.json` stays an empty omitted sentinel (`0` records; `ANOM-4.1-002`) because no public-domain Vol. 4 appendix witness was identified.

---

## 3. Frozen Census & Cross-Source Reconciliation

Reconciled across all **`391`** locked source records (`data/namdev/canonical/reconciliation.json` & `data/namdev/canonical/census.json`):

- **`unique` (published):** **`331`** works / `331` compositions / `2,465` lines
  - `shabad` (`आदि ग्रंथ शब्द`, `sggs`): **`61`** works, **`699`** lines, `18` raags (`39` duplicate reprints + `20` recension variants linked; `57/61` hymns carry a *Padavali* parallel)
  - `abhang` (`अभंग`, `wikisource_abhangagatha`): **`100`** works, **`710`** lines (`99` with signature, `#82` truncated)
  - `padavali` (`हिंदी पदावली`, `hindi_padavali`): **`170`** works, **`1,056`** lines (`core_ragas`: 130, `poona_only`: 14, `pandharpur_only`: 13, `ghuman_only`: 5, `sabangi_only`: 3, `other_sources`: 4, `sakhi`: 1; `namdev_padavali_101` carries linked Pandharpur variant)
- **`duplicate_of` (linked, not republished):** **`39`** (`25/25` `granth_sahib_only` `[2305]–[2329]` + `14/14` `core_ragas` SGGS reprints)
- **`variant_of` (linked, not republished):** **`21`** (`20` Hindi/Rajasthani SGGS recension variants + `1` Pandharpur *Padavali* recension variant)
- **`excluded`:** **`0`**
- **Arithmetic invariant:** `331 + 39 + 21 + 0 = 391` (`invariant_holds: true`)

---

## 4. Translation, Gloss & Commentary Quality Metrics

- **Curated source files:** `8` files under `data/namdev/curated/` (`shabad`: 2, `abhang`: 2, `padavali`: 4), `4,821,055` B.
- **Lexicon:** `164` freshly authored Sant Bhasha / Old Hindi / SGGS / Marathi entries in `data/namdev/lexicon.json`.
- **Whole-site strict audit (`audit_all_translations.py --strict --summary`):** **`RESULT: PASS (7 passed, 0 failed)`** across `2,023/2,023` works (`namdev`: `331` works, `2,465` lines, **`0` failing checks**).
- **Phase 6 & 7 quality checks:**
  - `canonical_order` `1..331` contiguous; `331/331` exact `lines`, `first_line`, `source_sha256`, and `notes` match locked sources (`61/61` SGGS Gurmukhi/metadata exact match).
  - Uniqueness: `331/331` unique `hindi_translation`, `english_translation`, `theme`, `theme_en`, and `title`.
  - Zero empty verse glosses, zero placeholders, zero Devanagari in English fields, zero Gurmukhi in Hindi fields, zero circular definitions (including `12` Hindi `circular_definition_hi_lines` hits caught by `audit_all_translations.py --strict` in Step `7.3` and fixed directly at source before regeneration).
  - Commentary lengths: min **`261`**, avg **`452`**, max **`918`** chars (every entry starts with `### `); `4–5` tags per work.
  - Special witness preservation: all **`5/5`** `ocr_uncertain` *Padavali* works (`16, 60, 135, 150, 161`) retain verbatim `lines`/`notes` and document uncertainty in commentary; truncated `namdev_abhang_82` (`ANOM-3.2-001`) ends literally at `हरी म्हणे मज` with no invented ending.
- **Published outputs (`scripts/namdev/publish.py`):**
  - `data/namdev/namdev_manifest.js` (`368,597` B, `331` entries)
  - `data/namdev/namdev_data.json` (`4,761,190` B) & `data/namdev/namdev_data.js` (`4,761,299` B) — **exact JSON parity**
  - `content/namdev/Sant_Namdev_Shabad_Trilingual.md` (`722,104` B), `Sant_Namdev_Abhang_Trilingual.md` (`971,721` B), `Sant_Namdev_Padavali_Trilingual.md` (`1,452,564` B) — `331` anchors, `34` notes, `60` witness variants.

---

## 5. Sharded Site-Layer Budgets & Frontend Verification

| Artifact | Actual Bytes | Hard Budget | Utilization | Status |
|---|---:|---:|---:|---|
| `data/site/catalog.js` | 97,142 | 262,144 | 37.1% | PASS |
| `data/site/poets/sant-namdev/manifest.json` | 1,303 | 102,400 | 1.3% | PASS |
| `data/site/poets/sant-namdev/manifests/shabad.json` | 64,103 | 307,200 | 20.9% | PASS |
| `data/site/poets/sant-namdev/manifests/abhang.json` | 109,264 | 307,200 | 35.6% | PASS |
| `data/site/poets/sant-namdev/manifests/padavali-1.json` | 91,354 | 307,200 | 29.7% | PASS |
| `data/site/poets/sant-namdev/manifests/padavali-2.json` | 90,810 | 307,200 | 29.6% | PASS |
| `data/site/search/sant-namdev.json` | 1,113 | 102,400 | 1.1% | PASS |
| `data/site/search/sant-namdev/shabad.json` | 613,385 | 1,048,576 | 58.5% | PASS |
| `data/site/search/sant-namdev/abhang.json` | 812,158 | 1,048,576 | 77.5% | PASS |
| `data/site/search/sant-namdev/padavali-1.json` | 555,738 | 1,048,576 | 53.0% | PASS |
| `data/site/search/sant-namdev/padavali-2.json` | 628,852 | 1,048,576 | 60.0% | PASS |
| Max `sant-namdev` work chunk | 59,769 | 256,000 | 23.3% | PASS |

- `index.html` eagerly loads only `data/site/catalog.js?v=20270101-namdev1` and `assets/js/app.js?v=20270101-namdev1`.
- Frontend Node.js VM smoke tests (`Step 7.4`): **`7/7` PASS** — `#/sant-namdev/` landing fetches **`0` files**; genre browse fetches index + matching genre shard only; `#/sant-namdev/padavali-120` fetches only `manifests/padavali-2.json` + `namdev_padavali_120.json`; bookmarks resolve only target shards; search loads only matching genre search shards with cache reuse; legacy flat poets remain unchanged.

---

## 6. Anomalies Ledger Summary (`scripts/namdev/logs/ANOMALIES.jsonl`)

- Total entries: **`26`** (`19` accepted, `3` resolved, `1` excluded, `3` superseded historical `open` rows).
- **Unresolved open blocking anomalies: `0`.**
- Notable accepted items: `ANOM-2.1-001` (`60` BaniDB IDs → `61` canonical SGGS hymns), `ANOM-2.1-002` (Kabir saloks `#212–213` kept in `sant-kabir` to preserve baseline), `ANOM-3.2-001` (truncated Abhang `#82`), `ANOM-4.1-002` (omitted Vol. 4 appendix), `ANOM-5.1-001` (`14` documented unresolved *Padavali* OCR tokens), `ANOM-5.2-001` (`39` reprints + `21` recension variants).

---

## 7. Verification Gates & Evidence

All gates passed cleanly across Phases 7.5 and 8.1:

- `python3 scripts/namdev/extract_sggs_candidates.py --check` → **PASS** (`61 hymns, 699 lines`)
- `python3 scripts/namdev/parse_sggs.py --check` → **PASS** (`61 hymns, 699 lines`)
- `python3 scripts/namdev/parse_abhangagatha.py --check` → **PASS** (`100 abhangs, 710 lines`)
- `python3 scripts/namdev/parse_padavali.py --check` → **PASS** (`230 pads, 1533 lines`)
- `python3 scripts/namdev/apply_ocr_repairs.py --check` → **PASS** (`230 pads, 1525 lines, 435 replacements`)
- `python3 scripts/namdev/reconcile.py --check` → **PASS** (`391 -> 331 unique, 39 dup, 21 var`)
- `python3 scripts/namdev/build_census.py --check` → **PASS** (`331 works, 2465 lines`)
- `python3 scripts/namdev/publish.py --check` (+ 2× rebuild determinism) → **PASS (`6/6` byte-identical)**
- `python3 scripts/site/build_site_data.py --check` (+ 2× rebuild determinism) → **PASS (`12/12` key files byte-identical)**
- `python3 scripts/site/verify_site_structure.py` → **PASS (`2023 works, 5426 compositions, 29703 lines, 7 poets, 3 stotras, 3495 collection entries`)**
- `python3 scripts/audit_all_translations.py --strict --summary` → **PASS (`7 passed, 0 failed`)**
- `python3 scripts/verify_entire_archive.py` → **PASS (`7 passed, 0 failed`)**
- `python3 scripts/namdev/verify_namdev.py --summary` / `--validate-lexicon` / `--validate-curated --require-full-census` → **PASS (`ready: true, error_count: 0`)**
- `python3 scripts/namdev/audit_guard.py --hygiene --provenance` → **PASS (`0` violations, `11/11` verified)**
- `python3 -m unittest discover -s scripts/namdev/tests` → **PASS (`52/52` in `11.182s`)**
- `node --check assets/js/app.js` → **PASS**
- Existing six-poet + three-stotra SHA-256 invariance → **`23/23` identical**
- Forbidden tracked artifacts scan → **`0` found**
- `python3 scripts/namdev/state.py --validate` & `git diff --check` → **PASS**

---

## 8. Residual Decisions & Future Work

1. **Vol. 4 *Padavali* appendix (`ANOM-4.1-002`):** omitted (`0` works) pending identification of a cleared public-domain witness. Schema, `SCOPE_ORDER`/`SCOPE_LABELS`, and `appendix-v4` group wiring are already implemented.
2. **SGGS Hindi/Rajasthani recensions (`20` works):** linked as `variant_of` records on their primary SGGS hymns (`331` total) rather than duplicated as standalone entries (`351` alternative).
3. **Ephemeral probe entries (`7` of `11` in `provenance_manifest.json`):** preserved as `probe_ephemeral` historical audit records; strict witness locks cover all `4/4` production source snapshots.
4. **Abhang `#82` truncation (`ANOM-3.2-001`) & `14` unresolved *Padavali* OCR readings:** faithfully preserved as-is until a printed-page image check or older PD witness collation is scheduled.

---

## 9. Key Milestone Commits (`origin/main`)

- Phase 0: `3395f09`, `44335d5`, `23a69d9`, `8f6a506`, `3c7abd5` (plan, source audit, defaults, Checkpoint 0)
- Phase 1: `c62bb06`, `9846dbd`, `d446387`, `754e70d`, `78237ac` (state plane, schema, sharding contract, golden fixtures, Checkpoint 1)
- Phase 2: `dd83e79`, `d2dbb8f`, `b09f230`, `16ab9f3` (SGGS `61` hymns, tests, Checkpoint 2)
- Phase 3: `dfacadc`, `db16fb8`, `1faf47b`, `9c2a966` (*Abhangagatha* `100` abhangs, tests, Checkpoint 3)
- Phase 4: `b86aa05`, `2393021`, `b357f9f`, `e0823f5` (*Padavali* `230` pads, OCR repair map, Checkpoint 4)
- Phase 5: `dc3fdad`, `c75701c` (whole-source cleanup, `391 -> 331` reconciliation & frozen census, Checkpoint 5)
- Phase 6: `33a9376`, `d41d799`, `b8addfc`, `ec734ba`, `837a3c0` (style spec/lexicon, `331/331` curated authoring, Checkpoint 6)
- Phase 7: `6e5823c`, `8979694`, `06570a2`, `d1bec48`, `ac8cd0f` (publisher, sharded `data/site/`, 7-poet audits/`llms.txt`, frontend shard loaders/`index.html`, Checkpoint 7)
- Phase 8: `7e03717` (Step `8.1` regression/determinism/hygiene), plus Steps `8.2` (this report & docs) and `8.3` (final acceptance milestone `2bfd2b2`).

---

## 10. Post-Phase-8 Visual OCR Audit & Repair Pass (`2027-01-02`)

- **Scope:** Complete 100% blind verbatim visual OCR across all `66` verse pages (`pp. 807–872`, `[२१०८]–[२३३७]`, `1,525` lines) of the merged 1970 *Shri Namdev Gatha* Hindi *Padavali* PDF (`911×1460` native `150` DPI scans kept in gitignored `data/namdev/.cache/`), followed by line-by-line diff against `padavali_repaired.json`, zoomed crop verification, and source-first Option 3 (R1 + R2 + R3) repairs.
- **Tesseract Errors Found & Repaired:**
  - `1,171/1,525` lines (`76.8%`) differed substantively from the printed scan (`1,932` token-level diffs; `1,360` on the `170` published `unique` pads) — led by systematic `े→ै` (`708×`), `ो→ौ` (`89×`), `व→ब` (`86×`), `े→ैं` (`60×`), `ु→ू` (`35×`), `ळ→ल` (`27×`), `प→ष` (`12×`), `घ→ध` (`9×`), and `529` word/garble errors (e.g., `ठण→लूण`, `से→सबै`, `क्री→की`, `नाहा→नाला`, `सुते→सुन्ने` ("of gold"), `कंस कीज→कैसैं कीजै`, `नामातृ हिझूठारे→नामा तू हि झूठा रे`, `र्ठा→रूठा`, `भूद्ध→भृङ्ग`, `सौतळ→सीतल`, `म्रम्हंड→ब्रम्हंड`).
  - Existing `59` `targeted_line_rules`: **`0/59` over-repaired**.
  - Added **`1,091` `OCR-VIS-*` rules** (`targeted_line_rules`: `59 → 1,150`) + optional **`page_ref_rules` (`23` pads)** in `scripts/namdev/apply_ocr_repairs.py`, keeping `nasal_dot_diff`, `nukta_only`, `anusvara_vs_chandrabindu`, and inline `[?]` spots conservative (`raw/padavali.json` immutable witness SHA-256 unchanged).
- **`unresolved_readings` (`14 → 2`):**
  - **12 resolved/explained** via pixel inspection (`#2` `निवः!रे→निवारि`, `#3` `जोऊ 1→जीऊ ।`, `#4` `आइ ह→आइ ॥`, `#5` `राम*→राम`, `#6` `* प्राण...दीर्स→प्राण...दीसै`, `#7` `* हूठी माइआा→झूठी माइआ`, `#8` `यही: पुजा→यही पूजा`, `#9` `:→।`, `#10` `तुरक्‌→तुरकू`, `#11` `आइ््‌आ→आइआ`, `#12` `*पहिल→°पहिल` [no footnote on p. 862], `#13` `ःसबदःअनाहद→सबद अनाहद`).
  - **2 retained:** `namdev_padavali_185` `[2292]` `विठ्ठस(ल)` (confirmed verbatim 1970 print typo on p. 856) and `namdev_padavali_72` `[2179]` `रू .॥ई` (confirmed physical whiteout/print damage on p. 824; previously mislabeled p. 821).
- **Curated & Site Sync:** Updated `169/170` published *Padavali* works (`767` lines, `64` titles, `126` gloss headwords, `15` `source_ref` page numbers, plus scholarly meaning fixes and `3` circular-gloss fixes); `0` cross-source disposition/link flips in `reconciliation.json` (`331` unique, `39` duplicate, `21` variant).
- **Verification:** `apply_ocr_repairs.py --check`, `reconcile.py --check`, `build_census.py --check`, `publish.py --check`, `unittest` (`52/52`), `build_site_data.py` (`2,023` works / `5,426` comps / `29,703` lines / `2,030` files / `60,135,020` B), `audit_all_translations.py --strict` (`7 passed, 0 failed`), `verify_site_structure.py` (`PASS`), `verify_namdev.py --hygiene --strict` (`0` violations), `node --check assets/js/app.js`, and `git diff --check` all **PASS**.
