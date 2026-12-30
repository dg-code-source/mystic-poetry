# Sant Kabir Canonical Core Tracker (Option A)

**Plan:** `docs/KABIR_CANONICAL_COMPLETION_PLAN.md`

**Audit baseline:** `7dc184d` (Kabir published files unchanged)

**Execution base commit:** `b18c0ea docs(kabir): add Option A canonical completion plan`

**Working folder / branch:** `/mnt/sdcard/Download/code/mystic-poetry-kabir` on `kabir-plan-a` (tracks `origin/main`)

**Execution mode:** continuous within a phase (user directive 2026-12-27): complete each checklist step, update tracker, commit and push that step to `origin/main`, continue to the next step, and stop only at each phase checkpoint for review. Push only the completed step's intended files.

---

## Current Status

- **Overall state:** Phase 3 in progress (`2/11` steps; `19/42` total); Step 3.2 Shabad content complete and committed/pushed
- **Current phase:** Phase 3 — Curated content migration and completion
- **Current step:** `3.2` complete; next `3.3` Salok content
- **Step status:** `3.1`–`3.2` `[x]` done; `3.3`–`3.11` `[ ]` pending
- **Next action:** execute `3.3` Salok content (migrate 243 canonical + 2 supplemental saloks; add attributions for 212/213/220/242; verify line alignment and no duplicate extras in canonical sequence)
- **Blockers:** none
- **Last updated:** 2026-12-30
- **Working tree note:** Step 3.2 files committed/pushed: `scripts/kabir/canonical/curate_shabads.py`, `scripts/kabir/canonical/tests/test_curate_shabads.py`, `data/kabir/canonical/curated/shabads.json`; raw collections, reconciliation artifact, migration map, and published data/content untouched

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
| Phase 1 — Source extraction | 9 | 9 | Complete — committed/pushed; checkpoint 1 awaiting review |
| Phase 2 — Reconciliation & census | 4 | 4 | Complete — committed/pushed; Checkpoint 2 awaiting user review |
| Phase 3 — Curated content migration/completion | 2 | 11 | In progress — Step 3.2 complete |
| Phase 4 — Staged build & parity | 0 | 5 | Pending |
| Phase 5 — Publish & verification | 0 | 5 | Pending |
| Phase 6 — Legacy cleanup & final report | 0 | 4 | Pending |
| **Total** | **19** | **42** | **Phase 3 in progress (3.1–3.2 complete)** |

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

## Phase 1 Extraction Audit (Step 1.8)

**Audit command:** `python3 -m scripts.kabir.canonical.extract_sources` → `Extraction audit: PASS`; rerun raw JSON hashes identical.

| Raw collection | Collection | Records | Main lines | Notes | Variants | Source files | SHA-256 |
|---|---|---:|---:|---:|---:|---:|---|
| `sggs_shabads.json` | `sggs_shabad` | 150 | 1,689 | 1 | 0 | 1 | `3465eab877b23388b0ebccd842328b64604f8781e00b7ac3e4bf61b8b22dfd4b` |
| `sggs_saloks.json` | `sggs_salok` | 245 | 490 | 1 | 0 | 1 | `4a6eac70a900d8f0448c0f311325d309118a7678b7ce5759bcee0c666c9b2d82` |
| `granthavali_pads.json` | `gv_pad` | 404 | 2,907 | 29 | 4 | 19 | `1d98d9f5d8791f8ec9b3551147ff83c1232208b6827782a7c9ddd09cec0bd0b7` |
| `granthavali_sakhis.json` | `gv_sakhi` | 807 | 1,618 | 177 | 137 | 60 | `2c68ab579fcd21a46183a4324e081647b5ba5b7926cb6b177c520d446a9935ec` |
| `granthavali_ramainis.json` | `gv_ramaini` | 7 | 541 | 0 | 0 | 1 | `554e015adb47dd86d9aa9252b10f95ee26cc7cfa0fc032e6dd0a396dfcbe875f` |
| `pad_parishisht.json` | `pad_parishisht` | 221 | 1,739 | 1 | 0 | 1 | `fa093b8c92d0f84c1ae42621e29121fffcb5616cf3c51bc834a763fa447cbda2` |
| `sakhi_parishisht.json` | `sakhi_parishisht` | 192 | 384 | 0 | 0 | 1 | `3e3da7ac0af998c266e36ce8c8d6c44e9668d347b65484fa469a6ec4eb42d1f0` |
| `popular_dohas.json` | `popular_doha` | 84 | 168 | 0 | 0 | 1 | `3c70c5aefe812aadd0cb099ab89af0122170810eae2c8f82c5403390cc0afd88` |

- **Totals:** 8 collections · 2,110 records · 9,536 main lines · 209 notes · 141 variants · 5 frontmatter entries · 85 source-file references (83 unique cached HTML files) · 2,564,172 bytes · aggregate checksum `f1291373b312d86b69b0e84d4a1ff7333519b8d36c9f228584856e1072839c54`.
- **Checks:** collections/metadata/counts/reported_counts/source_hashes/schema/deterministic/artifacts_fresh all PASS; `html_leakage=0`, `nav_leakage=0`, `unbalanced_markers=0`. The two documented non-standard source marker forms (Gauri #144 `।144॥` and Chitavani #30 `30॥`) are explicitly tolerated; no other marker anomalies.
- **Counts detail:** sggs_saloks 245 = 243 canonical + 2 supplemental; gv_pad 404 main across 17 raags (+4 Kha-prati extra-pad variants, 29 notes); gv_sakhi 807 main across 59 angs; gv_ramaini 7 sections / 541 lines; pad_parishisht 221 pads / 1,739 lines / 1 note; sakhi_parishisht 192 entries / 384 lines / 0 notes; popular_dohas 84 supplemental / 168 lines.
- **Checkpoint 1 (Step 1.9):** PASS — all eight raw collections verified deterministically with audit PASS, full suite 77 OK (3 expected legacy failures), rerun raw hashes byte-identical, published data/content baseline hashes unchanged; **stopped for user review** before Phase 2. Review focus: final Granthavali sakhi count **807** across 59 angs (806 two-line + Besaas #1 six-line; 177 notes and 137 variants separated; legacy 935 is not a target) and pad/ramaini boundaries (404 pads across 17 raags incl. full 23-line Suho; 7 non-cumulative Ramainis / 541 lines with repeated Suho excluded; Gauri #144 `।144॥` and Dhanasri #403 `॥403॥` markers preserved).

---

## Phase 2 Reconciliation (Steps 2.1–2.3)

**Generator:** `scripts/kabir/canonical/reconcile.py` · **Artifact:** `data/kabir/canonical/reconciliation.json` (SHA-256 `416379ffe67f33400e690b4a357c7cee722b8a0dc6ccb3f6fceff1afd70e46a5`) · **Tests:** `scripts/kabir/canonical/tests/test_reconcile.py`

- **Method:** Unicode NFC normalization; Devanagari consonant skeleton (drops matras, punctuation, digits, whitespace, and line boundaries); character 3-gram Dice prefilter (deterministic top-N per query); `difflib.SequenceMatcher(..., autojunk=False).ratio()` final score rounded to 6 decimals. Thresholds: PP→SGGS shabad `>=0.6` (top 20), SP→SGGS salok `>=0.7` (top 20), SGGS shabad→GV pad `>=0.5` (top 20, includes 4 variants), PP→GV direct `>=0.5` (top 20, includes 4 variants), Salok→GV sakhi `>=0.5` (top 60, includes 137 variants).
- **PP ↔ SGGS shabads:** 221 PP = **145** matched one-to-one (no PP maps two-to-one) + **76** PP-only; 150 SGGS = 145 matched + **5** unmatched (`sggs_shabad_7`, `_16`, `_103`, `_136`, `_144`).
- **SP ↔ SGGS saloks:** 192 SP = **192** one-to-one matches (**190** canonical + **2** supplemental: `sggs_salok_supplement_1` ↔ SP 191, `_2` ↔ SP 192); 53 canonical saloks uncovered by SP (49 Kabir + 4 other-author).
- **Salok coverage:** 243 canonical = **190** SP + **49** GV sakhi/GV variant + **4** other-author (`212`, `213`, `220`, `242`); complete, zero unmatched.
  - Reviewed overrides (`method: reviewed_override`): salok **11** → `gv_sakhi_sadh_7` main (score `0.523077`; auto-best `gv_sakhi_niguna_12` `0.53125`; sandal/पलास parallel); salok **46** → `gv_sakhi_nindya_1` main (score `0.447761`; auto-best `gv_sakhi_kami_nar_25` `0.477612`; निंद्या parallel; below threshold).
  - Low-scoring auto parallels: salok 45 → `gv_sakhi_kathni_bina_karni_1` main (`0.57971`), 143 → `gv_sakhi_chaanak_11` text_variant 1 (`0.580645`), 147 → `gv_sakhi_jiwan_mritak_14` extra sakhi 0 (`0.586207`), 53 → `gv_sakhi_kaal_21` extra sakhi 0 (`0.736842`), 148/149 → `jiwan_mritak_14` extra sakhis 1/2 (`0.740741`), 154 → `gv_sakhi_aparish_1` extra sakhi 4 (`0.77193`).
  - Many-to-one allowed: saloks 42 and 83 both → `gv_sakhi_gurshish_hera_4` main; tie at `0.75` for salok 126 resolves to main `gv_sakhi_birha_44` over `gv_sakhi_samrathaai_12` variant.
- **SGGS shabads ↔ GV pads:** **33/150** matches `>=0.5` (incl. shabad 6 → `gv_pad_gaudi_125` at `0.507463`); **117** unmatched; shabad **136** has no PP and no GV match (best candidate `gv_pad_bilawal_367` at `0.314465`, below threshold).
- **PP ↔ GV pads:** **38** direct matches `>=0.5`; **29** bridge matches via SGGS; all bridge links agree with the direct best candidate (4 bridge direct scores fall slightly below `0.5` while agreeing).
- **Metadata variants:** 4 non-Kabir author attributions with evidence; 7 source-heading records (saloks 209/210/211/214 `महला ५ ॥`, 220 `मः ३ ॥`, 221 `मः ५ ॥`, supplemental 1 `सलोक कबीर ॥`); unnumbered shabad **26** retained with recovered incipit title; 2 supplemental saloks mapped to SP 191/192; title-scheme differences recorded for all matched crosswalk rows (145/33/192/49).
- **PP-only dispositions (Step 2.2):** all **76/76** PP-only pads resolved with zero unexplained items: **27 linked** (`linked:<canonical_id>`), **49 unique_candidate**, **0 duplicate_of**, **0 exclude**; no PP-internal duplicates or editorial/chrome items were found. Linked split: **11** direct PP→GV links (PP 2→`gv_pad_gaudi_131`, 4→`gv_pad_ramkali_153`, 26→`gv_pad_gaudi_8`, 37→`gv_pad_gaudi_118`, 59→`gv_pad_ramkali_193`, 63→`gv_pad_ramkali_179`, 72→`gv_pad_asavari_245`, 110→`gv_pad_bhairun_360`, 163→`gv_pad_gaudi_120`, 169→`gv_pad_gaudi_15`, 170→`gv_pad_gaudi_133`) + **16** manually reviewed links (45→`gv_pad_gaudi_117`, 80→`gv_pad_gaudi_32`, 82→`gv_pad_gaudi_114`, 97→`gv_pad_gaudi_24` with additional `sggs_shabad_7`/`gv_pad_gaudi_124`, 99→`gv_pad_sorath_281`, 106→`gv_pad_gaudi_1`, 134→`gv_pad_gaudi_11`, 142→`gv_pad_gaudi_12`, 151→`gv_ramaini_granth_bavani`, 152→`gv_pad_asavari_240`, 171→`gv_pad_asavari_248`, 188→`gv_pad_gaudi_88`, 194→`gv_pad_gaudi_23`, 200→`gv_pad_bhairun_354`, 205→`gv_pad_asavari_230`, 207→`gv_pad_gaudi_33` with additional `gv_pad_gaudi_82`). Ambiguous near-matches retained unique with recorded notes: PP 10 (opening couplet parallels `gv_pad_gaudi_127` extra-pad variant), 13 (`gaudi_43` single line), 18 (`gaudi_76` shared motif), 25/71 (floating `चोवा चंदन` couplet), 36 (`gaudi_82` closing line), 86 (`gaudi_43`/`basant_382` two motifs), 187 (`gaudi_139` closing line); PP 151 treated as expanded Bavan Akkhar recension of `gv_ramaini_granth_bavani`; PP 133's attached note retained structured.
- **Verification (Step 2.2):** full canonical suite **98 OK (3 expected failures)**; `python3 -m scripts.kabir.canonical.extract_sources` audit PASS with raw hashes unchanged; reconciliation rerun byte-identical (`416379ff…`); `py_compile` PASS; `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines, 0 failing checks).

### Step 2.3 — Frozen census and reader-work mapping

- **Generator/artifact/validation:** Added `build_census` and `validate_census` to `scripts/kabir/canonical/reconcile.py`; added frozen reader-census/legacy-mapping constants and validation to `scripts/kabir/canonical/schema.py`; extended `scripts/kabir/canonical/tests/test_schema.py`, `tests/fixtures/golden_targets.json`, and `tests/test_reconcile.py` (census manifest/accounting/mapping/volume/README tests + tamper mutations). `data/kabir/canonical/reconciliation.json` now includes deterministic `census` (SHA-256 `3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd`; rerun byte-identical).
- **Reader manifest census:** **563 works** = shabads 150 + saloks 245 (243 canonical_core + 2 supplemental_sggs_appendix) + dohas 84 (supplemental_popular) + ramainis 7 + sakhi ang works 59 + pad works 18; **1,746 compositions** = 150 + 245 + 84 + 7 + 807 + 453; **7,752 main lines** = 1,689 + 490 + 168 + 541 + 1,618 + 3,246; **209 notes** = shabad 1 + salok 1 + sakhi 177 + pad 30; **141 variants** = sakhi 137 + pad 4. Scope counts: works canonical_core 476 / parishisht_unique 1 / supplemental_sggs_appendix 2 / supplemental_popular 84; compositions 1,611 / 49 / 2 / 84; main lines 7,241 / 339 / 4 / 168.
- **Raw-to-reader accounting:** 2,110 raw records = 1,746 reader compositions + 172 linked PP + 192 linked SP; 9,536 raw lines = 7,752 reader + 1,400 linked PP + 384 SP; all 209 notes and 141 variants retained. PP 221 = 145 matched to SGGS + 27 PP-only linked = 172 linked + 49 unique published + 0 excluded/duplicate; SP 192/192 linked (190 canonical + 2 supplemental).
- **Reader grouping/IDs:** Preserve all existing legacy UIDs/numeric ids; add `kabir_shabad_26` (id 26); add new grouped work `kabir_pad_18` (id 18, canonical_order 18, scope `parishisht_unique`, title `पद परिशिष्ट: अप्रतिरूप पद` / `Pad-Parishisht: Unique Pads`) holding 49 compositions `pad_parishisht_<N>` in ascending pad-number order (`3, 6, 7, 10, 13, 14, 18, 20, 25, 30, 31, 33, 36, 42, 58, 71, 77, 86, 88, 91, 93, 98, 101, 102, 103, 126, 132, 133, 135, 137, 138, 139, 140, 143, 145, 148, 149, 157, 160, 161, 166, 172, 173, 176, 187, 189, 198, 210, 220`; 339 lines; note retained on `pad_parishisht_133`). Keep 245 salok works (243 canonical 1..243 + 2 supplemental `kabir_salok_244/245`), 7 Ramainis with legacy `kabir_ramaini_2..8`, 59 grouped sakhi ang works, and 17 grouped GV pad raag works in canonical TOC display order (`canonical_order`), preserving legacy UIDs/ids. Legacy 562 = 561 preserved UIDs + removed duplicate `kabir_ramaini_1` (alias → `kabir_pad_16`); 561 preserved + 2 new canonical UIDs (`kabir_shabad_26`, `kabir_pad_18`) = **563** manifest works.
- **Published-volume plan (6 volumes):** No 7th volume; keep the 6 existing Markdown files and put the 49 unique PP pads as a clearly labeled `Pad-Parishisht` appendix section inside `content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md` (Pad volume claim: 17 GV raag works / 404 main pads / 2,907 lines + 1 grouped `kabir_pad_18` work / 49 unique pads / 339 lines / 1 note = 18 pad works, 453 compositions, 3,246 lines). Frozen volume/README claims: Shabad 150 (includes recovered unnumbered #26; 1,689 lines); Salok 243 canonical (239 Kabir + 4 attributed: Nama 212/213, Guru Amar Das 220, Ravidas 242) + 2 supplemental appendix (486+4=490 lines); Doha 84 supplemental popular outside canonical counts (168 lines); Ramaini 7 canonical (541 lines; Suho published once as `kabir_pad_16`); Sakhi 59 ang works / 807 main sakhis (806 two-line + Besaas #1 six-line; 1,618 lines) with 177 notes and 137 variants separated.
- **README/site-wide claims frozen for Phase 5:** Kabir heading/summary **563** works / **1,746** compositions; README archive total **1,674** (`1,673 - 562 + 563`); hub `total_compositions` **1,692** (`1,691 - 562 + 563`); sync targets `README.md`, `data/hub_manifest.js`, `assets/js/app.js`, `index.html`. Legacy claims replaced: 562 works → 563; 149 shabads → 150; 245-as-one-canonical-saloks → 243 canonical + 2 appendix; 8 ramainis → 7; 935 sakhis → 807 main sakhis/59 angs; 407 pads → 404 GV pads/17 raags + 49 unique PP pads/`kabir_pad_18`.

### Checkpoint 2 (Step 2.4)

- **Verification:** `python3 -m scripts.kabir.canonical.reconcile` PASS and deterministic byte-identical (`reconciliation.json` SHA-256 `3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd`); full canonical suite **104 OK (expected failures=3)**; `extract_sources` audit PASS with all raw hashes unchanged; `py_compile` and `git diff --check` PASS; baseline published hashes unchanged; `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 legacy works, 10,824 lines, 0 failing checks); Step 2.3 committed/pushed as `a43bbe2 feat(kabir): complete Phase 2.3 frozen census` to `origin/main`.
- **Review focus:** frozen manifest **563 works / 1,746 compositions / 7,752 main lines / 209 notes / 141 variants**; scope counts canonical_core 476 works (1,611 compositions) + parishisht_unique 1 work (49 compositions) + supplemental_sggs_appendix 2 works (2 compositions) + supplemental_popular 84 works (84 compositions); all 49 PP-only unique pads grouped into one new Kabir pad work `kabir_pad_18` (id 18, `parishisht_unique`, 339 lines, 1 retained note) placed in the Pad volume appendix (still 6 volumes); legacy 562 = 561 preserved UIDs + 1 removed duplicate alias (`kabir_ramaini_1` → `kabir_pad_16`) + 2 new UIDs (`kabir_shabad_26`, `kabir_pad_18`) = 563; PP 221 = 172 linked + 49 unique, SP 192/192 linked; six volumes and README archive total 1,674 / hub total 1,692 frozen.
- **Status:** PASS — **stopped for user review**; do not start Phase 3 until user approves Checkpoint 2.

---

## Phase 3 Curated Content Migration (Steps 3.1–3.2)

**Generator:** `scripts/kabir/canonical/migrate_curated.py` · **Artifact:** `data/kabir/canonical/migration_map.json` (SHA-256 `d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0`; deterministic rerun byte-identical) · **Tests:** `scripts/kabir/canonical/tests/test_migrate_curated.py` (15 new tests)

- **Inputs pinned:** legacy baseline `data/kabir/kabir_data.json` SHA-256 `77c103f2…` (562 works / 10,824 lines); frozen `reconciliation.json` SHA-256 `3dd4815e…`; 8 raw collection hashes verified against the reconciliation snapshot. Published data/content remain untouched.
- **Target universe:** **8,333** raw content targets = main 7,752 + variant 300 + note 217 + variant_note 4 + source_heading 7 + editorial_frontmatter 17 + excluded_appendix 36; **563** owned canonical work UIDs + 11 unowned editorial targets. Target IDs are deterministic and prefixed by kind (`main:<composition>:<line>`, `note:<composition>:<note>:<line>`, `variant:<composition>:<variant>:<line>`, `variant_note:<composition>:<variant>:<line>`, `source_heading:<composition>:<heading>`, `editorial_frontmatter:<collection>:<frontmatter>:<line>`, `excluded_appendix:<composition>:<appendix>:<line>`).
- **Coverage partition:** **7,218 mapped content targets** (shabad 1,678 + salok 496 + doha 168 + sakhi 1,870 + pad 3,006) = retained active 7,182 + excluded appendix 36; superseded reference-only 541 (all clean Ramaini main targets); raw-only 574. Raw-only split = new canonical works 354 (kabir_shabad_26 main 11 + kabir_pad_18 main 339 + PP note 4) + legacy main/variant/note gaps 202 + supplemental metadata 2 (salok 244/245 headings) + editorial frontmatter 16 (pad 2, sakhi 3, unowned ramaini/PP/SP 11). Raw-only items are tracked as canonical content gaps, not legacy loss.
- **Legacy accounting:** all **562 works / 10,824 lines** accounted (10,824 = 9,810 non-empty rows + 1,014 blank rows; 9,810 = retained active 7,171 + excluded appendix 36 + superseded reference 2,046 + duplicate_of_retained 23 + duplicate_of_superseded 534). By genre line counts: shabad 1,678 (all present), salok 496 (all), doha 168 (all), ramaini 2,604 (2,603 present / 1 blank boundary), sakhi 2,806 (1,868 present / 938 blank), pad 3,072 (2,997 present / 75 blank). All 562 works carry 16 non-empty work metadata fields (8,992 values): 554 retained works migrate all 16 (8,864 values); 7 superseded cumulative Ramainis + `kabir_ramaini_1` alias explicitly not migrated (128 values, with reasons). `unmapped.legacy_unmapped` is zero works/lines/non-empty rows.
- **Line dispositions:** mapped_retained 7,182 + mapped_excluded_appendix 36 + superseded_reference 2,046 + duplicate_covered 557 + duplicate_boundary 1 + structural_marker 1,002. Blank split: structural markers 1,002 (sakhi doha markers 935 + standalone tipani 33 + pad raag headers 34) + blank_mapped_target 11 + duplicate_boundary 1 = 1,014. No non-empty legacy row lacks a target; all mapped targets exist in the target universe.
- **Matching report:** exact 8,997 + normalized 102 + skeleton 601 + fuzzy 122 = 9,822 matched line records; 8 multi-hit ambiguities recorded (kabir_pad_6 59/330/881 3-way ties; kabir_sakhi_11 30; kabir_sakhi_29 6/9; kabir_sakhi_41 18/21) all resolved deterministically; changed report lists 825 non-exact mappings with legacy text, target text(s), method, and fuzzy scores 0.88–0.980392. Per genre methods (exact/normalized/skeleton/fuzzy): shabad 1,257/0/299/122; salok 251/0/245/0; doha 168/0/0/0; ramaini 2,589/15/0/0; sakhi 1,771/43/56/0; pad 2,961/44/1/0.
- **Special cases:** `kabir_ramaini_2..8` cumulative works map 2,046 lines onto 541 clean raw Ramaini targets as superseded references (21 boundary lines join previous section last line + embedded section title + next section line0); `kabir_ramaini_1` (558 lines) is an alias duplicate: lines 0–22 duplicate `kabir_pad_16` lines 2–24 (23 Suho main targets), line 23 blank boundary maps suho note + granth_bavani line0, lines 24–557 duplicate `kabir_ramaini_2` lines 1–534 (534 lines), work metadata not migrated. `kabir_pad_16` lines 27–62 map 36 excluded appendix lines; PP linked 172 (145 SGGS + 27 reviewed links), SP linked 192, excluded_suho raw duplicate (23 lines + 1 note) covered by `gv_pad_suho_1` targets. Editorial frontmatter: pad line 2 (`'ख' - संवत् 1881…`) maps `editorial_frontmatter:gv_pad:0:2` under `kabir_pad_6`; remaining 16 frontmatter lines are raw-only (`kabir_pad_6` 2, `kabir_sakhi_16` 3, unowned 11).
- **Verification:** `python3 -m scripts.kabir.canonical.migrate_curated` PASS; direct-path `python3 scripts/kabir/canonical/migrate_curated.py --check` and module `--check` PASS; rerun artifact byte-identical; full canonical suite **119 OK (expected failures=3)**; `extract_sources` audit PASS with 8 raw hashes unchanged; `reconcile` PASS with hash unchanged; `py_compile` and `git diff --check` PASS; baseline published hashes unchanged (`kabir_data.json` `77c103f2…`, `kabir_data.js` `03d93607…`, `kabir_manifest.js` `e82bcc4f…`); `audit_all_translations.py --poet kabir --summary` PASS (562 works, 10,824 lines, 0 failing checks). Committed/pushed; next step 3.2.

### Step 3.2 — Shabad content

**Generator:** `scripts/kabir/canonical/curate_shabads.py` · **Artifact:** `data/kabir/canonical/curated/shabads.json` (SHA-256 `97bb9026fa895ae2702f79fffe745dd6c148f882c665e15823b4f07b100e033d`; deterministic rerun byte-identical) · **Tests:** `scripts/kabir/canonical/tests/test_curate_shabads.py` (16 new tests)

- **Inputs pinned:** legacy baseline `data/kabir/kabir_data.json` (`77c103f2…`; 149 shabads / 1,678 lines), Step 3.1 `data/kabir/canonical/migration_map.json` (`d60e105c…`), and raw `data/kabir/canonical/raw/sggs_shabads.json` (`3465eab8…`). Published data/content unchanged until Phase 5.
- **Migrated legacy content (149 works):** all legacy shabad metadata preserved verbatim (`title`, `theme`, `theme_en`, `first_line`, `commentary`, `tags`); Hindi/English line glosses preserved verbatim; whole-work newline translations converted losslessly to `hindi_line_translations` / `english_line_translations` (mirrors `translation_hindi`/`translation_english` verified identical); verse text taken from canonical raw extraction (147 legacy works have orthographic/end-marker differences from raw source; raw is authoritative and migration targets map positionally). 149 works / 1,678 lines, all aligned.
- **Authored missing #26:** `kabir_shabad_26` restored at order 26 with recovered incipit title `शब्द 26: गज साढे तै तै धोतीआ तिहरे पाइनि तग`, 11 raw verse lines, fresh Hindi + English glosses and line translations for every line, theme/theme_en, tags, and philosophical commentary. Difficult idioms handled without placeholders (e.g. `गज साढे … धोतीआ` rendered as साढ़े तीन गज़ / three and a half yards; `निबग`, `डाला सिउ पेडा गटकावहि`, `अपरस` glossed contextually).
- **Structure and quality:** **150 works / 150 compositions / 1,689 main lines**; each work has one `sggs_shabad_N` composition carrying `lines`, `hindi_gloss`, `english_gloss`, `hindi_line_translations`, `english_line_translations` all exactly N-line aligned (1,689 values per field); 1 retained structured note (`kabir_shabad_150` `source_note` verbatim) and 0 variants. Zero placeholders, zero circular gloss definitions, zero Devanagari in English glosses/translations, no empty content.
- **Verification:** full canonical suite **135 OK (expected failures=3)**; `extract_sources` audit PASS with all 8 raw hashes unchanged (aggregate `f1291373…`); `reconcile` PASS (`reconciliation.json` hash unchanged `3dd4815e…`); module and direct-path `curate_shabads --check` PASS; deterministic rerun byte-identical; `py_compile` and `git diff --check` PASS; baseline published hashes unchanged (`kabir_data.json` `77c103f2…`, `kabir_data.js` `03d93607…`, `kabir_manifest.js` `e82bcc4f…`); `audit_all_translations.py --poet kabir --summary` PASS (562 works, 10,824 lines, 0 failing checks). Committed/pushed; next step 3.3.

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
- [x] **1.8** Extraction audit: report counts/checksums, deterministic rerun no diff, scan for HTML/nav leakage and marker balance.
- [x] **1.9** Checkpoint 1: raw extraction counts verified, committed/pushed, stop for user review (especially final sakhi count and pad/ramaini boundaries).

### Phase 2 — Reconciliation, deduplication, and frozen census

- [x] **2.1** Crosswalk SGGS ↔ Parishisht ↔ Granthavali with scored links; verify known invariants.
- [x] **2.2** Classify 76 PP-only pads with disposition and zero unexplained items; record manual decisions (27 linked + 49 unique_candidate; 0 duplicate/exclude; all notes in `reconciliation.json`).
- [x] **2.3** Freeze exact census and reader-work mapping (including unique PP additions and final manifest work total).
- [x] **2.4** Checkpoint 2: approved reconciliation/census, committed/pushed, stop for user review.

### Phase 3 — Curated content migration and completion

- [x] **3.1** Build legacy-content migration map from baseline `kabir_data.json`; account for all 562 legacy works with no silent loss.
- [x] **3.2** Shabad content: migrate 149, author #26 gloss/translations/commentary, verify alignment.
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
| 2026-12-28 | 1.8 | Done | Added deterministic extraction audit report and hygiene scanners to `extract_sources.py` (counts/targets/checksums/source-hash verification/determinism/artifact-match, HTML/nav leakage scan, numeric marker balance scan) and added `test_extraction_audit.py`; audit recorded in tracker section `Phase 1 Extraction Audit (Step 1.8)` with 8 collections, 2,110 records, 9,536 main lines, 209 notes, 141 variants, 85 source refs (83 unique), aggregate SHA-256 `f1291373…`; all checks PASS, `html_leakage=0`, `nav_leakage=0`, `unbalanced_markers=0`. Focused 7 tests OK; full suite 77 OK (expected failures=3); `py_compile` / `git diff --check` PASS; extraction rerun raw JSON hashes byte-identical; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). |
| 2026-12-28 | 1.9 | Done | Checkpoint 1: verified all 8 raw collections (2,110 records, 9,536 main lines, 209 notes, 141 variants; aggregate SHA-256 `f1291373…`) via `python3 -m scripts.kabir.canonical.extract_sources` → audit PASS, rerun raw JSON hashes byte-identical; full suite 77 OK (expected failures=3); `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). Confirmed review focus: final sakhi count 807 across 59 angs; 404 pads across 17 raags incl. full 23-line Suho; 7 non-cumulative Ramainis / 541 lines excluding repeated Suho; Parishisht 221/1,739/1 and 192/384/0; 84 supplemental popular dohas. Committed and pushed to `origin/main`; stopped for user review before Phase 2. |
| 2026-12-28 | 2.1 | Done | Added `scripts/kabir/canonical/reconcile.py` (NFC + consonant skeleton, 3-gram Dice prefilter, `SequenceMatcher`, deterministic JSON writer/validator) and `scripts/kabir/canonical/tests/test_reconcile.py`; generated `data/kabir/canonical/reconciliation.json` SHA-256 `c7d8b6ed7c352b5a2903f5fabe0698317a665afec2a80d0b05e6d4c811da6c1f` (deterministic rerun byte-identical). Invariants: PP→SGGS 145/221 (76 PP-only), SP→SGGS 192/192 (190 canonical + 2 supplemental), salok coverage 190+49 GV variants+4 other-author=243, SGGS→GV pads 33/150, PP→GV direct 38 + bridge 29, #136 no PP/GV match (best GV 0.314465 < 0.5); 2 reviewed salok overrides (11→sadh_7, 46→nindya_1) and metadata variants recorded; full suite 97 OK (expected failures=3); `extract_sources` audit PASS/raw hashes unchanged; `py_compile` and `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). Committed and pushed; next step 2.2. |
| 2026-12-29 | 2.2 | Done | Added reviewed `PP_ONLY_DISPOSITIONS` table and deterministic `build_pp_only_dispositions`/validation to `scripts/kabir/canonical/reconcile.py`; extended `scripts/kabir/canonical/tests/test_reconcile.py` (new 76-item disposition/tamper tests); regenerated `data/kabir/canonical/reconciliation.json` SHA-256 `416379ffe67f33400e690b4a357c7cee722b8a0dc6ccb3f6fceff1afd70e46a5` (deterministic rerun byte-identical). All 76 PP-only pads resolved: 27 linked (11 direct + 16 manual; includes composite PP 97/207 and expanded ramaini PP 151) + 49 unique_candidate + 0 duplicate_of + 0 exclude; zero unexplained; review notes recorded per item. Full suite 98 OK (expected failures=3); `extract_sources` audit PASS/raw hashes unchanged; `py_compile` and `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). Committed and pushed; next step 2.3. |
| 2026-12-29 | 2.3 | Done | Added frozen reader census/legacy-UID mapping constants + validation to `scripts/kabir/canonical/schema.py`; added `build_census`/`validate_census`, census section, and manifest invariants to `scripts/kabir/canonical/reconcile.py`; extended `tests/test_schema.py`, `tests/fixtures/golden_targets.json`, and `tests/test_reconcile.py` (census/accounting/mapping/volume/README tests + tamper mutations). Regenerated `data/kabir/canonical/reconciliation.json` SHA-256 `3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd` (deterministic rerun byte-identical). Frozen manifest: 563 works / 1,746 compositions / 7,752 main lines / 209 notes / 141 variants (works by genre 150/245/84/7/59/18; scopes canonical_core 476, parishisht_unique 1, supplemental_sggs_appendix 2, supplemental_popular 84); 49 unique PP pads grouped as `kabir_pad_18` (id 18, `parishisht_unique`) inside Pad volume appendix; legacy 562 = 561 preserved + `kabir_ramaini_1` alias → `kabir_pad_16` + 2 new UIDs (`kabir_shabad_26`, `kabir_pad_18`) = 563; 6 published volumes/claims and README archive 1,674 / hub 1,692 frozen. Full suite **104 OK (expected failures=3)**; `extract_sources` audit PASS/raw hashes unchanged; `py_compile` and `git diff --check` PASS; baseline published hashes and `audit_all_translations.py --poet kabir --summary` PASS unchanged (562 works, 10,824 lines). Committed and pushed; next step 2.4. |
| 2026-12-29 | 2.4 | Done | Checkpoint 2 verified: Step 2.3 commit `a43bbe2` on `origin/main`; reconciliation artifact SHA-256 `3dd4815e4cd3f1a1102250b8a45b6e5603df09be2273751bbc9c445e702419dd` deterministic; full canonical suite 104 OK (expected failures=3); extraction audit PASS/raw hashes unchanged; `py_compile`/`git diff --check` PASS; baseline published hashes unchanged; `audit_all_translations.py --poet kabir --summary` PASS (562 works, 10,824 lines). Frozen census approved for review: 563 works / 1,746 compositions / 7,752 main lines; scopes 476/1/2/84 works; 49 unique PP in `kabir_pad_18`/Pad volume appendix (6 volumes kept); legacy arithmetic 561+2=563 with `kabir_ramaini_1`→`kabir_pad_16`; README 1,674/hub 1,692 claims frozen. Phase 2 complete (4/4; 17/42); committed/pushed checkpoint tracker; **stopped for user review before Phase 3**. |
| 2026-12-29 | 3.1 | Done | Added `scripts/kabir/canonical/migrate_curated.py` (pinned baseline/reconciliation/raw verification, deterministic target universe 8,333, line matchers, cumulative Ramaini mapping, coverage/accounting reports, strict validator, direct-path/module CLI) and `scripts/kabir/canonical/tests/test_migrate_curated.py` (15 tests incl. tamper rejection and both CLI invocations); generated deterministic `data/kabir/canonical/migration_map.json` SHA-256 `d60e105cf77fb3ffd679ed26a66e5bc889a45c9ca445648809384b04006513b0` (byte-identical rerun). Accounted all 562 works / 10,824 lines / 9,810 non-empty rows / 1,014 blank rows with zero legacy unmapped; 16 work metadata fields × 562 = 8,992 values (554 retained works migrated, 7 superseded Ramainis + 1 alias not migrated); coverage partition 7,218 mapped content + 541 superseded reference (clean Ramaini main targets) + 574 raw-only canonical content gaps (new works 354, legacy gaps 202, supplemental metadata 2, editorial frontmatter 16); 8 multi-hit ambiguities resolved; 825 non-exact matches reported with texts/methods/scores. Verification: full suite **119 OK (expected failures=3)**; `extract_sources` audit PASS/raw hashes unchanged; `reconcile` PASS/hash unchanged; direct-path and module `migrate_curated --check` PASS; `py_compile`/`git diff --check` PASS; baseline published hashes unchanged; `audit_all_translations.py --poet kabir --summary` PASS (562 works, 10,824 lines). Committed/pushed; next step 3.2. |
| 2026-12-30 | 3.2 | Done | Added `scripts/kabir/canonical/curate_shabads.py` (pinned legacy/migration/raw inputs, deterministic builder/validator, strict authored-content checks, direct-path/module CLI) and `scripts/kabir/canonical/tests/test_curate_shabads.py` (16 tests incl. source-pin/tamper checks and both CLI paths); generated `data/kabir/canonical/curated/shabads.json` SHA-256 `97bb9026fa895ae2702f79fffe745dd6c148f882c665e15823b4f07b100e033d` (byte-identical rerun). Migrated 149 legacy shabads preserving metadata, glosses, and line-aligned translations; authored missing #26 (11 lines, Hindi/English glosses/translations/commentary/theme, contextual idiom handling); 150 works / 150 compositions / 1,689 lines / 1,689 values per content field / 1 note / 0 variants; zero placeholders, circular glosses, or Devanagari in English. Verification: full suite **135 OK (expected failures=3)**; `extract_sources` audit PASS/raw hashes unchanged; `reconcile` PASS/hash unchanged; direct-path and module `curate_shabads --check` PASS; `py_compile`/`git diff --check` PASS; baseline published hashes unchanged; `audit_all_translations.py --poet kabir --summary` PASS (562 works, 10,824 lines). Committed/pushed; next step 3.3. |
