# Generic LLM Visual OCR & Audit Plan (Reusable Playbook for Future Poets)

> **Purpose:** Battle-tested, source-first playbook for digitizing or visually auditing archival Devanagari/Indic poetry scans — from **either a user-provided local scanned PDF or an Archive.org item** — using blind multimodal LLM OCR. Distilled from the 2027-01-02 Sant Namdev Hindi *Padavali* audit (1970 *Shri Namdev Gatha*, `66` verse pages, `230` pads, `1,525` lines, `0` over-repairs, `1,171` Tesseract-corrupted lines fixed).
>
> **Companion reference implementation:** [visual_audit_padavali.py](file:///root/code/mystic-poetry-kabir/scripts/namdev/visual_audit_padavali.py), [apply_ocr_repairs.py](file:///root/code/mystic-poetry-kabir/scripts/namdev/apply_ocr_repairs.py), [NAMDEV_AUDIT_REPORT.md](file:///root/code/mystic-poetry-kabir/docs/NAMDEV_AUDIT_REPORT.md).

---

## 0. Choose the Right Mode First

Before running OCR at all, confirm whether a clean public-domain **digital text witness** already exists (e.g., BaniDB, Wikisource, trusted typed corpus). Only run LLM OCR on scanned books:

| Mode | When to use | Output |
| :--- | :--- | :--- |
| **1. Pure LLM OCR** | No usable Tesseract/DjVu text exists (or OCR is unusable garbage). | Standalone verbatim transcript directly from page images. |
| **2. Visual Proofread** | Existing OCR is mostly clean and you only want to verify flagged spots (`unresolved_readings`, `[?]`, specks). | Verified verdicts + minimal targeted fixes. |
| **3. Full Visual Audit + Repair** *(recommended for scanned books)* | Existing Tesseract OCR has unknown accuracy across Indic matras/conjuncts (`ै`/`ौ`/`ब`/`ष`/`ध`, broken dandas). | Blind standalone transcript + full line/token diff + zoomed crop QA + source-first `repair_map.json` fixes. |

> **Why Mode 3 beats trusting Tesseract:** On Sant Namdev's crisp 1970 scan, Tesseract silently corrupted **`76.8%` of lines (`1,171/1,525`)** — mostly dropping a stroke on Braj `ै` (`708×`) and `ौ` (`89×`), swapping `व→ब` (`86×`), `ळ→ल` (`27×`), `प→ष` (`12×`), `घ→ध` (`9×`), and garbling words like `लूण→ठण`, `कैसैं→कंस`, `नाला→नाहा`, `सुन्ने→सुते`. None of those fail a normal syntax check.

---

## 1. New-Poet Setup Sheet (Fill In Before Starting)

| Parameter | Example (Namdev) | New Poet |
| :--- | :--- | :--- |
| `poet_id` / slug | `sant-namdev` | `<poet-id>` |
| Source input type | Archive.org (`sant-namdev_202406`) | `Local PDF` \| `Archive.org` |
| Source title & edition year | *Shri Namdev Gatha* (1970) | `<title (year)>` |
| Source URL / local PDF path | `https://archive.org/details/sant-namdev_202406` | `<url or data/<poet>/.cache/<file>.pdf>` |
| PDF SHA-256 (local PDF) / SHA-1 | SHA-1 `5adb0203...` (merged PDF SHA-256 `e6987cb8...`) | `<sha256>` |
| Printed page range (cover/divider + verse) | pp. `805–872` (verse `807–872`) | `<p_start–p_end>` |
| PDF page or Archive `leaf` range | `leaf 0873–0940` (verse `0875–0940`) | `<pdf_p_start–pdf_p_end or leaf range>` |
| Single page vs. 2-page spread / rotation | Single page, upright | `single` \| `2-up spread` \| `rotated` |
| Existing OCR baseline? | Yes (`SantNamdev_202406_djvu.txt`, Mode 3) | `None (Mode 1)` \| `Tesseract (Mode 2/3)` |
| Item/poem header pattern | `[२१०८]`–`[२३३७]` (also `\| २२७१ \|`) | `<regex>` |
| Raga / section heading patterns | `राग ...`, 5 `केवल ... पद` headings, `साखी` | `<exact list>` |
| Copyright exclusions | Modern editorial footnotes, intros, Appendices A–C | `<list>` |
| Script / dialect quirks to preserve | `ष` for `ख`, `रांम/नांम`, `नृमल`, archaic Marathi/Rajasthani | `<list>` |
| Gitignored workspace | `data/<poet>/.cache/` | `data/<poet>/.cache/` |

---

## 2. End-to-End 8-Phase Workflow

### Phase 0 — Source Selection, Copyright Firewall & Provenance
1. Place any **user-provided local scanned PDF** inside gitignored `data/<poet>/.cache/` (never copy raw PDFs into tracked folders).
2. Record the source origin (local filename or Archive.org URL), edition year, total PDF page count, byte size, scan PPI/DPI, and SHA-256 (plus SHA-1 if published) in `data/<poet>/provenance_manifest.json`.
   ```bash
   sha256sum data/<poet>/.cache/<source>.pdf
   ls -l data/<poet>/.cache/<source>.pdf
   ```
3. **Copyright firewall:** Import **only** public-domain original verse + factual metadata (page numbers, poem numbers, ragas, collection headings). Exclude modern introductions, commentaries, translations, footnotes, and other-author appendices.
4. **Git hygiene:** Confirm `.gitignore` excludes `data/<poet>/.cache/`, `*.pdf`, `*.djvu`, `*_djvu.txt`, `*.jpg`, `*.png`, `*.webp`, `*.sqlite*`, and OCR dumps **before** extracting any pages.
5. Keep `raw/*.json` (if an existing OCR dump is already locked) **100% immutable**.

### Phase 1 — Boundary Discovery & Page Image Extraction
1. **Check the PDF-to-printed-page offset visually (never guess):** Inspect the page *before* the target section, the title divider + first 1–2 verse pages, and the last verse page + page *after* (confirm end marker and excluded appendix).
2. **Note scan layout issues before batching:** Check whether pages are **single-page upright**, **2-page spreads** (must split left/right into sequential pages first!), **rotated/skewed**, or contain **blank versos / foldouts**.

Choose **Path A** (local PDF) or **Path B** (Archive.org):

#### Path A — User-Provided Local Scanned PDF
First check which PDF renderer is installed locally:
```bash
which pdftoppm gs pdfinfo; python3 -c "import fitz; print('pymupdf', fitz.__doc__[:20])" 2>/dev/null; python3 -c "import pypdf; print('pypdf ok')" 2>/dev/null; python3 -c "import PIL; print('PIL ok')" 2>/dev/null
```
Pick the cleanest available renderer to export **only the target verse page range** (`<PDF_START>`..`<PDF_END>`) as `page_<pdf:04d>.jpg` or `.png` at **`150–300` DPI** (`200–300` DPI preferred if small print/conjuncts; avoid upscaling blurry scans past native scan resolution):
- **Option A1 — `pdftoppm` (poppler-utils, fastest & sharpest):**
  ```bash
  mkdir -p data/<poet>/.cache/pages
  pdftoppm -f <PDF_START> -l <PDF_END> -r 200 -jpeg -jpegopt quality=92 \
    data/<poet>/.cache/<source>.pdf data/<poet>/.cache/pages/page
  ```
- **Option A2 — Python `PyMuPDF` (`fitz`, if `pdftoppm` isn't installed; `pip install pymupdf`):**
  ```python
  import fitz
  from pathlib import Path
  out = Path("data/<poet>/.cache/pages"); out.mkdir(parents=True, exist_ok=True)
  doc = fitz.open("data/<poet>/.cache/<source>.pdf")
  for p in range(PDF_START, PDF_END + 1):  # 1-indexed inclusive
      pix = doc[p - 1].get_pixmap(dpi=200)
      pix.save(out / f"page_{p:04d}.jpg")
  ```
- **Option A3 — Direct embedded-image extraction (when PDF just wraps full-page JPEG scans, zero re-encoding):** Use `pdfimages -j -f <PDF_START> -l <PDF_END>` (poppler) or extract embedded streams in Python if available.
- **2-page spread splitting (if facing pages are scanned together):** Split each image cleanly down the gutter (visually verifying gutter x-offset on 3 sample pages so inner margins aren't clipped!) using Python `PIL` into sequential `left`/`right` page images before Phase 2.
- **Rotation fix (if sideways):** Rotate `90°/180°/270°` losslessly with `PIL` before Phase 2 and verify uprightness visually.
- **Fallback if a local PDF has no renderer installed and packages can't be installed:** Use `read_file` with `DocumentOptions` (`ContentLayers: ["page_image"]`, `MediaResolution: "high"`, `StartPage`/`EndPage` windows of `6` pages) directly on the PDF — note this skips `2×–5×` PIL crops, so use it only for crisp scans or when rendering tools are unavailable.

#### Path B — Archive.org Item (Bypass Giant PDF Downloads)
Instead of downloading a throttled 200+ MB PDF, fetch native full-resolution JPEGs (`scale=1`, lossless aspect at source PPI) via `BookReaderImages.php`:
```text
https://<ia-host>/BookReader/BookReaderImages.php?zip=/<shard>/items/<item_id>/<zip_name>&file=<jp2_dir>/<prefix>_<leaf:04d>.jp2&id=<item_id>&scale=1&rotate=0
```
Save to `data/<poet>/.cache/pages/leaf_<leaf:04d>.jpg`. *(Optional)* Assemble those JPEGs into one merged reference PDF under `data/<poet>/.cache/` (pure-Python JPEG embedding works without `pypdf`/`gs`/`qpdf`) and visually verify boundary pages.

> **Important filename rule:** Both paths feed the exact same Phase 2–8 pipeline — standardize extracted images to zero-padded sequential names (`page_0001.jpg` / `leaf_0875.jpg`) and record the exact `printed ↔ file ↔ pdf_page` table before launching OCR batches.

### Phase 2 — Pilot Batch (First 4–6 Verse Pages)
Run **one** small batch first to lock down:
- Batch size: **`6` pages per batch** works well (balances context size, accuracy, and retry cost).
- Exact output format (`=== PAGE printed=N leaf=leaf_XXXX.jpg pdf=M ===`, item headers, `[FOOTNOTES_EXCLUDED]`, `=== UNCERTAIN NOTES ===`).
- Dialectal/typographic quirks actually present in the print (e.g., `ष` vs `ख`, broken dandas, vertical-bar headers, superscript footnote rings `°` vs `*`, chandrabindu vs anusvara).
- Average ink/scan quality (whether `2×–5×` PIL crops are needed often).

### Phase 3 — Strict Blind Parallel LLM OCR
1. Partition all verse pages into non-overlapping **6-page batches** (`batch_01_p<start>_<end>.txt`, …).
2. **Run 2–3 concurrent vision subagents per wave** (running 6+ high-res vision calls simultaneously triggers `429 RESOURCE_EXHAUSTED` quota errors).
3. **Strict blind-isolation rule:** Every OCR subagent must inspect **only its assigned JPEG scans** (plus its own temporary PIL crops). It must **never** read existing DjVu/Tesseract dumps, `raw/*.json`, `canonical/*.json`, `curated/*.json`, `repair_map.json`, or sibling batch files.
4. **Copy-paste subagent prompt template:**

```text
Perform STRICT BLIND verbatim visual OCR on <N> native JPEG page scans of
<Edition Title & Year> (printed pp. <P_START>–<P_END>, PDF pp. <PDF_START>–<PDF_END>):

- <ABS_PATH>/leaf_<L1>.jpg -> === PAGE printed=<P1> leaf=leaf_<L1>.jpg pdf=<M1> ===
- ...

Write the complete transcript to:
<ABS_PATH>/data/<poet>/.cache/llm_ocr_batches/batch_<XX>_p<P_START>_<P_END>.txt

STRICT RULES:
1. BLIND OCR ONLY: Do NOT read any DjVu/OCR dump, raw/canonical/curated JSON,
   repair_map.json, or other batch files. Look ONLY at the assigned JPEGs
   (and temporary zoomed PIL crops in /tmp or data/<poet>/.cache/ — never use rm -rf).
2. Read every JPEG with read_file using ImageOptions: {"MediaResolution": "high"}.
   For ANY smudged, faint, broken, or ambiguous conjunct/matra/anusvara/numeral,
   crop and upscale 2x–5x using Python PIL and inspect the crop at high resolution.
3. Transcribe EXACTLY what is printed — do NOT normalize spellings or "correct"
   archaic/dialectal forms or print typos! Preserve <script-specific pairs, e.g.
   ष/ख, व/ब, घ/ध, ण/न, ड/ड़/ढ/ढ़>, anusvara vs chandrabindu, nuktas, halants,
   single vs double dandas (।/॥), native numerals, poem headers, raga/section headings,
   and end markers.
4. COPYRIGHT / APPARATUS RULE: Exclude running headers, page numbers (except in
   === PAGE ===), printer signatures, red index marks, and any modern editorial
   footnotes / commentary below a bottom horizontal rule. Emit [FOOTNOTES_EXCLUDED]
   on its own line at the end of any page where footnotes were omitted.
5. For genuinely illegible/smudged characters after zoomed inspection, put [?] inline
   and record page, item number, line, and visual description under
   === UNCERTAIN NOTES === at the very end of the file.
6. Confirm visible printed page numbers match <P_START>–<P_END> (flag any mismatch).
7. Report back concisely: file written, page range confirmed, item numbers covered,
   raga/section headings seen, footnote-excluded pages, and [UNCERTAIN] summary.
```

### Phase 4 — Merge & Structural Continuity Validation
Adapt [visual_audit_padavali.py](file:///root/code/mystic-poetry-kabir/scripts/namdev/visual_audit_padavali.py) (`--merge`) to:
1. Split each batch cleanly at `=== UNCERTAIN NOTES ===` (or `[UNCERTAIN]`) so notes never leak into verse text.
2. Assert exact contiguous **printed page count & `leaf` mapping** (`0` gaps, `0` duplicates).
3. Assert exact contiguous **poem/item header sequence** (`0` missing, `0` extra, `0` duplicates — catch weird print brackets like `| २२७१ |`).
4. **Filter only exact known section/raga headings** — **never** use broad prefix matching like `s.startswith("केवल ")`, which can silently drop real verse lines!
5. Save merged transcript to `data/<poet>/.cache/<Poet>_<Section>_<Year>_llm_ocr.txt` with a collated uncertain-notes appendix.

### Phase 5 — Baseline Diff *(Mode 3)* OR Direct Raw Structuring *(Mode 1)*

- **If NO existing OCR baseline exists (Mode 1 — fresh user-provided PDF):**
  1. Parse the validated merged transcript from Phase 4 directly into `data/<poet>/raw/<genre>.json` (locking `source_sha256` to the PDF SHA-256 in `provenance_manifest.json`).
  2. Flag every inline `[?]` token and `=== UNCERTAIN NOTES ===` entry into `unresolved_readings` in `data/<poet>/repair_map.json` (never put literal `[?]` into published `lines`).
  3. **Strongly recommended:** Run an independent **second blind pass** on a random 10% sample of pages (plus any page with smudges, archaic conjuncts, or `[?]`) and diff Pass 1 vs. Pass 2 to catch single-pass LLM misreads (e.g., `ह्वै` vs `ह्वैं`, `रु` vs `स`).

- **If an existing Tesseract/OCR baseline exists (Mode 3 — Audit + Repair):**
  Run `--diff` comparing the merged blind OCR against your canonical baseline (`padavali_repaired.json` / `<genre>_repaired.json`):
1. Confirm **`0` line-count mismatches** first (resolve any split/merged/deleted line bugs before trusting token diffs).
2. Classify every differing token pair into clear buckets:
   - `matra_e_ai_o_au` (`े↔ै`, `ो↔ौ`, missing `ै`, `॑→ै`)
   - `consonant_pairs` (`व↔ब`, `ळ↔ल`, `प↔ष`, `घ↔ध`, plus poet-script pairs)
   - `vowel_length_u_i` (`ु↔ू`, `ि↔ी`, `इ↔ई`, `उ↔ऊ`)
   - `word_or_garble_diff` (wrong words, dropped glyphs, merged/split tokens, ASCII junk)
   - `zwnj_zwj_only` / `word_split_merge`
   - `nasal_dot_diff` (**danger zone:** dust specks often masquerade as anusvara!)
   - `nukta_only` (**danger zone:** specks masquerade as nuktas!)
   - `anusvara_vs_chandrabindu`
   - `uncertain_scan_patch` (any line with inline `[?]`)
3. Audit **all existing `repair_map.json` rules** against the blind OCR — verify `0` over-repairs (where a prior guess replaced text that was actually printed cleanly).
4. Audit **all `page_ref` metadata** against actual printed page numbers (`off-by-1/2` drift is very common in DjVu pipelines).
5. Separate **published `unique` works** from archival `variant_of` / `duplicate_of` records so effort focuses on live reader impact first.
6. Write the full report to `data/<poet>/.cache/<Poet>_visual_audit_report.md` and **review/approve before editing tracked repo files**.

### Phase 6 — Zoomed-Crop Verification (Second-Pass QA)
Do **not** blindly trust either Tesseract or a single LLM pass on surprising differences. Generate `2×–4×` PIL crops into `data/<poet>/.cache/audit_crops/` and visually inspect:
1. A sample of every systematic rule (`े→ै`, `ो→ौ`, `व→ब`, `प→ष`, `े→ैं`).
2. **100%** of previously flagged `unresolved_readings`.
3. **100%** of severe multi-word or meaning-changing diffs (e.g., garbles, missing stanza numbers, unexpected proper nouns).
4. Any spot where `[?]` occurred (confirm whether it is faint ink vs. genuine physical whiteout/tear/crease).

**Outcome triage (always keep 3 buckets):**
- **(A) Confirmed Tesseract error** → safe to fix in `repair_map.json`.
- **(B) Confirmed verbatim print typo / archaic spelling** (e.g., `विठ्ठस(ल)`, `गुण चास कोटि`, `°पहिल`) → **keep as printed**; document note if helpful.
- **(C) Genuine physical print/scan damage** (e.g., whiteout patch in Namdev `[2179]`) → **do not guess**; keep flagged in `unresolved_readings`.

### Phase 7 — Source-First Repair, Gloss Sync & Regeneration
1. Keep `raw/*.json` **immutable**.
2. Encode repairs deterministically in `data/<poet>/repair_map.json` (each rule locked to witness SHA-256, matching exact raw/post-targeted lines, firing **exactly once**).
   - **Apply:** `matra_e_ai_o_au`, `consonant_pairs`, `vowel_length_u_i`, `word_or_garble_diff`, `zwnj_zwj_only`, `word_split_merge`, resolved `unresolved_readings`, and `page_ref_rules`.
   - **Keep conservative:** `nasal_dot_diff` (only patch unambiguous lexical omissions like `गोविद→गोविंद`, `डिभ→डिंभ`), `nukta_only`, `anusvara_vs_chandrabindu`, and inline `[?]` tokens.
   - **Never put literal `[?]` into published `lines` / `gloss` / `commentary`** — repo verifiers flag `[?]` as placeholder leakage.
   - Keep canonical verse-marker tightening (`॥टेक॥`, `॥१॥`) consistent to avoid churn.
3. Re-run `apply_ocr_repairs.py` → `reconcile.py` → check **`0` unexpected disposition flips** → `build_census.py`.
4. **Sync `curated/` published works:**
   - Sync `lines`, `first_line`, and `notes` (clear resolved `ocr_uncertain` notes).
   - Scan and fix **stale `title` tokens** and **stale `hindi_gloss` / `english_gloss` headwords**.
   - **Crucial quality pass:** grep curated glosses for clues (`अस्पष्ट|uncertain|garbled|raw OCR|संभवतः|त्रुटि|भ्रष्ट`) and fix **meaning-changing** translations (e.g., salt `लूण`, rivulet `नाला`, gold `सुन्ने`, taunt refrain `नामा तू हि झूठा रे`).
   - Sync `source_ref` / `sources[].ref` page numbers for any corrected `page_ref_rules`.
5. Update repair fixture/test counts if tests pin exact counts (`targeted_line_rules`, `applied_replacements`, `unresolved_readings`).
6. Regenerate published outputs (`publish.py` + `build_site_data.py`).

### Phase 8 — Verification Gates, Docs & Clean Git Commit
Run every applicable gate before committing:
- `<repair/reconcile/census/publish> --check` (**all PASS**, deterministic).
- `python3 -m unittest discover -s scripts/<poet>/tests` (**all PASS**).
- `python3 scripts/<poet>/verify_<poet>.py --validate-curated ... --require-full-census` (**PASS**, watch circular glosses — remember `audit_all_translations.py` prints **1-indexed** line numbers!).
- `python3 scripts/audit_all_translations.py --strict` (**all poets PASS, 0 defects**).
- `python3 scripts/site/verify_site_structure.py` (**PASS**).
- `python3 scripts/<poet>/verify_<poet>.py --hygiene --strict` (**0 forbidden artifacts**).
- `node --check assets/js/app.js` and `git diff --check` (**PASS**).
- Re-run `visual_audit_*.py --diff` post-repair and confirm **`0` line-count, `0` page-ref, `0` matra, `0` consonant, and `0` vowel-length diffs remain**.
- Update `<POET>_AUDIT_REPORT.md` + `REPO_AUDIT.md`, then commit **only** tracked pipeline scripts, repair maps, curated/canonical JSONs, site shards, Markdown editions, tests, and docs — **never** PDFs, JPEGs, OCR batch dumps, or `.cache/` files.

---

## 3. Pitfalls Cheat Sheet (Lessons From Sant Namdev)

| Pitfall hit on Namdev | How to avoid next time |
| :--- | :--- |
| Running 6 vision subagents at once hit `429` quota errors | Run **2–3 concurrent batches per wave**. |
| Broad heading filter (`startswith("केवल ")`) dropped 2 real verse lines | Whitelist **exact** heading strings only. |
| Dust specks looked like anusvara (`सतगुरु → सतंगुरु`, `ह्वै → ह्वैं`) | Keep `nasal_dot_diff` and `nukta_only` conservative unless crop-verified. |
| Marker guard skipped real words adjacent to `।`/`॥` (`बेरागी ।`, `बिसरे गोविद ... ।`, `हुं हड`) | Always print and inspect every skipped marker-adjacent diff! |
| `global_literal_rules` hit `0` after full-line `OCR-VIS-*` pre-tightening | Assert `>= 0` (not `>= 1`) for defense-in-depth global rules, or match raw substring only. |
| `PLACEHOLDER_HI_RE` rejects literal `[?]` in published fields | Store `[?]` only in `.cache/` OCR notes; keep damaged spots in `unresolved_readings` notes. |
| `audit_all_translations.py` reports 1-indexed line numbers | `line 2` in audit output = `hindi_gloss[1]` in JSON. |
| Glosses can inherit meaning errors from Tesseract (`ठण`→"unknown", `सुते`→"sleep") | Always grep glosses for `अस्पष्ट/uncertain/संभवतः/OCR` after repairing source verses. |
| `page_ref` drifted off by 1–2 pages on 23/230 pads | Capture printed page number inside `=== PAGE printed=N ===` and add `page_ref_rules`. |
| Print typos look like OCR errors (`विठ्ठस(ल)`, `गुण चास कोटि`, `°पहिल`) | Verify surprising tokens on `2×–4×` crops before editing — preserve verbatim printings. |
| Archive.org giant PDF download throttled at ~55 KB/s | Pull native `scale=1` JPGs via `BookReaderImages.php` (`~60–90s` for 70 pages). |
| Local PDF has 2-page spreads, sideways rotation, or huge file size | Check orientation & spread layout on 3 sample pages first; render only target range at `150–300` DPI, split spreads, and rotate upright before Phase 2. |
| Direct PDF reading skips zoom crops | Extract page images whenever `pdftoppm`/`pymupdf` is available so subagents can run `2×–5×` PIL crops on smudges/conjuncts. |
| Fresh Mode 1 PDF has no Tesseract text to diff against | Run a 10% random second blind pass + 100% crop check on `[?]` / uncertain notes to catch single-pass LLM slips. |

---

## 4. Minimal Success Metrics Checklist

A poet's LLM OCR pass is complete when:
- [ ] `100%` contiguous printed pages and poem headers verified blind (`0` missing/extra/duplicates).
- [ ] `0` line-count mismatches and `0` `page_ref` mismatches vs. printed headers.
- [ ] `0` unreviewed `matra`/`consonant`/`vowel_length` OCR errors remaining post-repair.
- [ ] `0` over-repairs on pre-existing `repair_map.json` rules.
- [ ] Every retained `unresolved_readings` entry is crop-confirmed as either a genuine print typo or physical scan damage.
- [ ] All affected titles, glosses, and meaning-changing translations synced (zero circular glosses, zero stale OCR tokens).
- [ ] All deterministic `--check`, unit test, translation audit, site verifier, and hygiene gates pass with `0` forbidden artifacts in git.
