# Sant Namdev Corpus & Site Integration Plan (v2)

**Status:** Planning complete — adapted to the current site architecture; execution not started.  
**Working directory:** `/mnt/sdcard/Download/code/mystic-poetry-kabir` (static GitHub Pages site; no Node build step).  
**Baseline commit:** `47114b0 feat(site): add crawler sitemap, llms index and metadata` on `kabir-plan-a` (tracking `origin/main`).  
**Prepared:** 2027-01-01  
**Scope:** Sant Namdev (Bhagat Namdev / संत नामदेव) — SGGS 61 hymns, Marathi Wikisource *Abhangagatha*, Hindi *Padavali* + Vol. 4 appendix, published as the 7th poet without regressing the existing six poets or three stotras.  
**Companion plan superseded:** the supplied standalone `/data/namdev/` + dedicated-loader Namdev plan. This v2 keeps its phases, source scope, copyright firewall and state-control loop, and adapts the storage/loading layer to the live site contract.

---

## 0. Mandatory execution protocol (applies to every phase)

Before doing any work in a turn:

1. Read `docs/NAMDEV_PLAN.md` (this file).
2. Load `scripts/namdev/logs/STATE.json` and `scripts/namdev/logs/REPO_AUDIT.md`.
3. Run `git status --short` and inspect the current step; never rely on chat history for progress.

Execution rules:

- Execute **one checklist sub-phase (`X.Y`) per turn** by default. Continue to the next sub-phase only when the user explicitly says continue / run a phase / autopilot.
- Before changing files, confirm the current step in `STATE.json`; after completing the step:
  1. run the step's exit gate (plus `git diff --check` where files were edited);
  2. append any anomaly/missing/duplicate event to `scripts/namdev/logs/ANOMALIES.jsonl`;
  3. update `STATE.json` **atomically** (write a temp file in the same directory, `fsync`, `os.replace`);
  4. update `REPO_AUDIT.md` with commands, results, file hashes, and evidence;
  5. report a brief metrics summary and the next pending step, then stop.
- If a gate fails or a source decision is needed, mark the step `[!]` / `blocked` in `STATE.json`, record the exact command, error and required decision, and stop. Never advance past a failed gate.
- **Phase checkpoints (`*.final`) always stop for user review** before starting the next phase.
- On pause: finish the current atomic command if safe, record the exact resume point and working-tree state in `STATE.json` and `REPO_AUDIT.md`, and stop. On resume: verify `git status --short`, continue the first pending/in-progress step only, and do not skip ahead.
- **Git:** follow `AGENTS.md` — never commit or push unless the user explicitly requests it. Milestone checkpoints are recorded in `STATE.json`; if the user explicitly authorizes milestone-commit mode, commit only the intended files for that milestone and never binaries/caches.
- **Update the state before replying** after every step; the tracker/state is the source of truth, not this chat.

### State and audit log files

| Path | Purpose |
|---|---|
| `docs/NAMDEV_PLAN.md` | This plan (human-readable source of phase/step definitions). |
| `scripts/namdev/logs/STATE.json` | Machine-readable control state: current phase/step, status, completed steps, blockers, last gate command/exit code, metrics, next action, resume hint, timestamps. |
| `scripts/namdev/logs/REPO_AUDIT.md` | Baseline audit, frozen existing-site hashes/counts, per-step commands/results/evidence, checkpoint summaries. |
| `scripts/namdev/logs/ANOMALIES.jsonl` | Append-only JSON Lines log of every missing, extra, duplicate, uncertain-attribution, OCR/orthography or source-change event with disposition and resolution. |
| `scripts/namdev/state.py` | Atomic state/checkpoint helper and validator (created in step 1.1). |

`STATE.json` shape (frozen in step 1.1):

```json
{
  "schema_version": 1,
  "plan": "docs/NAMDEV_PLAN.md",
  "current_phase": "0",
  "current_step": "0.1",
  "status": "pending|in_progress|blocked|done",
  "completed_steps": [],
  "blocked": {"step": null, "reason": null, "needed": null},
  "last_gate": {"command": null, "exit_code": null, "finished_at": null},
  "metrics": {},
  "next_action": "Execute step 0.1",
  "resume_hint": null,
  "last_updated": null
}
```

`ANOMALIES.jsonl` event fields: `id`, `timestamp`, `phase`, `step`, `source_family`, `source_ref`, `kind`, `detail`, `evidence`, `disposition`, `resolution`, `linked_uid`. Dispositions are `open`, `resolved`, `accepted` or `excluded`; no unexplained anomaly may remain at a phase checkpoint.

---

## 1. What changed from the supplied Namdev plan

The supplied plan was written for a standalone Namdev pipeline with `/data/namdev/` loaded by a dedicated frontend loader. The current site already has a generic catalog/generator/lazy-loading contract, so the updated plan reuses it instead of duplicating it.

| Supplied plan assumption | Current-site reality (measured 2027-01-01) | Adopted change in this plan |
|---|---|---|
| Frontend fetches `/data/namdev/` through a Namdev-only loader | `index.html` eagerly loads only `data/site/catalog.js` + `assets/js/app.js`. `build_site_data.py` generates `data/site/poets/<poet>/manifest.json`, per-work chunks, and `data/site/search/<poet>.json`; `app.js` loads them on demand. | Namdev publishes through the generic `data/site/` layer. `data/namdev/` holds canonical/curated source files and parity artifacts (for audits/builds), not a second frontend API. |
| One manifest and one search index per poet are fine | Kabir manifest is **981 KB** for 563 works; Kabir search index is **7.48 MB**; Saami search index is **10.54 MB**. The catalog is only ~81 KB. Namdev has ~2,700+ expected entries, so naive files would be multi-MB on first poet open/search. | Add an additive **sharded contract** for Namdev manifests and search indexes (and a reusable generic loader in `app.js`), with explicit size budgets. Existing six poets keep their current single-file shape unchanged. |
| Sharding is a late add-on | Site data generator and verifier currently assume flat manifest arrays/search docs. | Freeze the shard schema and budgets in **Phase 1**, validate it in generator/verifier, and exercise it with fixtures before corpus publication. |
| Dedicated `verify_namdev.py` is sufficient | `AGENTS.md` requires the generated site gate (`build_site_data.py --check`), `verify_site_structure.py`, `audit_all_translations.py`, archive verifier, JS/JSON/content parity, and `git diff --check`. | Keep a Namdev-specific strict verifier, then integrate Namdev into all existing site/audit gates and frozen baseline checks. |
| Milestone commits are automatic | `AGENTS.md`: never commit/push unless explicitly requested. | Record milestone checkpoints; commit/push only when authorized. Never stage caches/PDFs/SQLite/OCR/PNG artifacts. |
| Counts and taxonomy can be filled during build | Existing counts are frozen in generator/verifier constants (`1,692` site works / `5,095` compositions / `27,238` lines at baseline) and audits. | Update all constants/static docs from one frozen Namdev census in Phase 5, after source reconciliation and review; preserve all existing poet counts exactly. |

---

## 2. Corpus scope, sources and copyright firewall

### 2.1 Source families and target genres

| Source family | Target content | Public genre (default, frozen in Phase 5) | Key challenge |
|---|---|---|---|
| **SGGS** | 61 hymns/compositions attributed to Bhagat Namdev in Sri Guru Granth Sahib | `shabad` ("आदि ग्रंथ शब्द") | Preserve Gurmukhi witness text and raga/ang metadata; compare/derive normalized Devanagari per site convention; log attribution/extra/missing cases. |
| **Marathi Wikisource — Abhangagatha** | Marathi abhangs from the Wikisource *Abhangagatha* pages | `abhang` ("अभंग") | Wiki markup/templates, revisions, duplicate transclusions, signatures/refrains, Unicode cleanliness; no copied editorial notes. |
| **Hindi Padavali + Vol. 4 appendix** | Hindi *Padavali* pads plus the Vol. 4 appendix | `padavali` ("हिंदी पदावली") / appendix scope within `padavali` | Scanned/OCR witness needs page-level repair provenance; isolate appendix as a clearly labelled supplemental section. |

Defaults to be confirmed/frozen in Phase 5:

- Public poet ID/slug: **`sant-namdev`** (URLs `#/sant-namdev/…`), consistent with `sant-kabir` / `sant-ravidas`; internal pipeline directories remain `scripts/namdev/` and `data/namdev/`. If the user prefers `namdev`, change it once before Phase 1 schema freeze.
- Published `lines` are normalized Devanagari original verse text per the existing site reader contract. For SGGS, the verified Gurmukhi witness is retained in source/canonical provenance and checked line-by-line; it is not silently discarded. No mixed-script leakage in published fields.
- Vol. 4 appendix is not merged blindly into the main Padavali count: it gets its own `scope`/`group_id` and is counted separately in the frozen census and in UI labels.
- SGGS shabads default to one work per hymn (grouped by raga metadata); Abhangagatha and Padavali use source-ordered, bounded works/collections whose exact grouping is frozen in Phase 5 (chunk budget enforced). Stable UIDs are never reused or renumbered.

### 2.2 Copyright firewall (hard rule)

Only **Namdev originals + factual metadata** may be imported from sources.

- All Hindi/English glosses, word-by-word meanings, line translations, poetic translations, commentaries, themes, tags and notes must be **newly authored** for this project.
- Do **not** copy or adapt modern translations, footnotes, introductions, editorial commentary, or Wiktionary/Wikisource editor prose, including copyrighted SGGS English translations or modern Padavali editions.
- Record source URL/revision/page, access date, copyright/public-domain rationale and SHA-256 in `data/namdev/provenance_manifest.json`. If a page's original Namdev verse is public domain but surrounding editorial text is not, exclude the editorial text.
- Any factual metadata reused under a license requiring attribution gets an explicit attribution record; when in doubt, use only the original verse and independently written metadata.
- Automated checks must fail if `content_origin` is not `authored_fresh` for authored fields or if source editorial prose/templates leak into curated outputs.

### 2.3 Provenance lock and artifact hygiene

- Lock each verified source snapshot with SHA-256 (and revision/page identifiers) in `data/namdev/provenance_manifest.json`. A changed source must fail verification until reviewed and re-locked.
- **Never commit** downloaded caches, PDFs, scans, SQLite databases, OCR dumps, PNG/JPG/WebP images, or other binary/transient artifacts. Use gitignored cache directories (e.g. `data/namdev/.cache/`, `scripts/namdev/.cache/`) and record only hashes/provenance plus cleaned public-domain verse JSON in git.
- Add targeted `.gitignore` entries and a pre-checkpoint guard that fails if forbidden paths/extensions appear in changed or staged files.
- Every correction to OCR/orthography is deterministic via `data/namdev/repair_map.json` (old/new/reason/page-ref) or explicitly logged; never silently rewrite originals.

---

## 3. Target site architecture and data contract

### 3.1 Source → generated-site flow

```text
verified source snapshots (gitignored cache; SHA-256 locked)
        ↓ extract / normalize / reconcile
data/namdev/raw/*.json                    # clean extracted public-domain verse + source refs
data/namdev/canonical/reconciliation.json # duplicates/variants/crosswalks/dispositions
data/namdev/canonical/census.json         # frozen counts, IDs, grouping, shards
data/namdev/curated/**/*.json             # authored glosses/translations/commentary (source of truth)
        ↓ publish generator (scripts/namdev/publish.py)
data/namdev/namdev_manifest.js            # aggregate source manifest for build/audit
data/namdev/namdev_data.json + .js        # exact JS=JSON parity artifacts; never eager-loaded by site
content/namdev/*_Trilingual.md            # generated Markdown editions
        ↓ scripts/site/build_site_data.py
data/site/catalog.js                      # compact hub catalog (generated)
data/site/poets/sant-namdev/manifest.json # shard index (object)
data/site/poets/sant-namdev/manifests/*.json  # manifest shards (arrays of existing entry shape)
data/site/poets/sant-namdev/works/*.json  # per-work chunks (existing record shape)
data/site/search/sant-namdev.json         # search shard index
data/site/search/sant-namdev/*.json       # full-text search shards
data/site/site_report.json                # generated validation report
```

Rules: never hand-edit generated artifacts (`data/site/**`, `data/namdev/*_manifest.js`, `namdev_data.*`, `content/namdev/*.md`, `site_report.json`). Fix raw/canonical/curated/repair-map sources and regenerate.

### 3.2 Public identity, routes and UI integration

- Poet card entry appended to `data/hub_manifest.js` (do not reorder existing poets): `sant-namdev`, Hindi/English names, era/tradition/region, emblem/color/accent, quote with source, description, genres/counts. Remove nothing from `future_poets`.
- Routes use the existing hash SPA unchanged:
  - `#/sant-namdev/` — poet landing (uses generated catalog `directory` metadata; no full manifest fetch);
  - `#/sant-namdev/<genre>/` — genre browse;
  - `#/sant-namdev/<genre>-<id>` — single work reader or collection TOC;
  - `#/sant-namdev/<genre>-<id>/<compIndex>` — composition reader;
  - `?view=all` / existing search/bookmark/recent routes work through the generic catalog.
- Data fields used by the existing reader remain compatible: `lines`, `hindi_gloss`, `english_gloss`, `hindi_line_translations`, `english_line_translations`, `hindi_translation`, `english_translation`, `translation_hindi`, `translation_english`, `commentary`, `tags`, `sources`, `notes`, `variants`, `attribution`, optional `compositions`. Add `raga` for SGGS entries (the UI already has `poem-raga-badge`) and Namdev scope labels/groups in `build_site_data.py` and `app.js`.
- `index.html` continues to eagerly load only `data/site/catalog.js` and `assets/js/app.js`; no aggregate Namdev data script may be added to the page.

### 3.3 Canonical/curated record schema (compatible with existing reader)

Every published work/composition must carry:

```json
{
  "uid": "namdev_shabad_1",
  "id": 1,
  "poet": "sant-namdev",
  "poet_name": "संत नामदेव",
  "genre": "shabad",
  "genre_label": "आदि ग्रंथ शब्द",
  "scope": "canonical_core",
  "canonical_order": 1,
  "title": "…",
  "theme": "…",
  "theme_en": "…",
  "first_line": "…",
  "raga": "…",
  "lines": ["…"],
  "hindi_gloss": ["शब्द (अर्थ) …"],
  "english_gloss": ["roman (english meaning) …"],
  "hindi_line_translations": ["…"],
  "english_line_translations": ["…"],
  "hindi_translation": "…",
  "english_translation": "…",
  "translation_hindi": "…",
  "translation_english": "…",
  "commentary": "…",
  "tags": ["…"],
  "sources": [{"collection": "sggs", "ref": "…"}],
  "source_ref": "…",
  "source_family": "sggs|wikisource_abhangagatha|hindi_padavali|padavali_v4_appendix",
  "source_sha256": "…",
  "content_origin": "authored_fresh|source_extracted",
  "attribution": null,
  "notes": [],
  "variants": []
}
```

- Content fields (`hindi_gloss`, `english_gloss`, `hindi_line_translations`, `english_line_translations`) align 1:1 with `lines` where lines are actual verse; intentional structural marker rows are documented/whitelisted and excluded from missing-gloss checks (same principle as Kabir).
- If collection works are used, `compositions[]` entries carry the same content fields and stable `composition_id`/`order`/`title`/`source_ref`; the reader selects by 1-based TOC index as today.
- `notes`/`variants` use structured objects understood by `renderReaderExtras` (`kind`, `text`/`note`, `source_ref`).
- Raw/canonical source records additionally preserve original-script witness data (e.g. SGGS Gurmukhi lines) in source/canonical files; published chunks carry normalized Devanagari plus provenance references.

### 3.4 Additive sharded manifest/search contract (Namdev; reusable for large poets)

Existing poets retain their current format: array `manifest.json`, `search/<poet>.json` with `entries[]`. For `sant-namdev` only (until/unless another poet crosses budgets):

1. **Manifest index** — `data/site/poets/sant-namdev/manifest.json`:

```json
{
  "schema_version": 1,
  "kind": "poet_manifest_index",
  "poet": "sant-namdev",
  "counts": {"works": 0, "compositions": 0, "lines": 0},
  "shards": [
    {
      "id": "shabad",
      "genre": "shabad",
      "id_min": 1,
      "id_max": 61,
      "works": 61,
      "compositions": 61,
      "lines": 0,
      "url": "data/site/poets/sant-namdev/manifests/shabad.json?v=<12-hex>",
      "version": "<12-hex>",
      "sha256": "<full sha256>",
      "bytes": 0
    }
  ]
}
```

- Each shard URL returns a JSON **array of manifest entries with the existing entry shape**, including `uid`, `id`, `genre`, `title`, `first_line`, counts, `chunk`/`chunk_type`, `group_id/group_label/group_order`, scope/attribution fields.
- Shard boundaries are deterministic by genre and ID range / size budget; shard IDs are stable and URL-versioned with content hash. Catalog marks this poet with `manifest_sharded: true`; `manifest_url` points to the index.
- Catalog's compact `directory` remains the source for landing cards, genre totals, groups, scopes, featured/start-reading refs so `#/sant-namdev/` does not load all shards.

2. **Search index index** — `data/site/search/sant-namdev.json`:

```json
{
  "schema_version": 1,
  "kind": "poet_search_index_shards",
  "poet": "sant-namdev",
  "counts": {"works": 0, "compositions": 0, "entries": 0},
  "shards": [
    {
      "id": "shabad",
      "genre": "shabad",
      "url": "data/site/search/sant-namdev/shabad.json?v=<12-hex>",
      "version": "<12-hex>",
      "sha256": "<full sha256>",
      "entries": 61,
      "works": 61,
      "bytes": 0
    }
  ]
}
```

- Each shard file is a normal `poet_search_index` document (`schema_version`, `kind`, `poet`, `counts`, `entries[]`) covering its shard's compositions with existing entry fields (`uid`, `genre`, `id`, optional `comp`, `original`, `gloss`, `translation`, `commentary`). A composition appears in exactly one search shard; the union of shards covers every composition and passes the same count/coverage checks as today.
- `catalog.search.poets["sant-namdev"]` keeps `url` (index), `version`, `entries`, `works`, plus `sharded: true`.

3. **Work chunks** — `data/site/poets/sant-namdev/works/<uid>.json?v=…`, schema unchanged. If a collection chunk would exceed budget, split it into bounded sibling works in Phase 5 rather than shipping an oversized chunk.

### 3.5 Size budgets and loading behavior

Hard generator/verifier budgets (deterministic; tunable only by explicit plan amendment):

| Artifact | Budget |
|---|---|
| `data/site/catalog.js` | ≤ 256 KiB uncompressed (current ~81 KiB); if exceeded, move Namdev `directory` into a separately loaded `directory.json`. |
| Manifest index / search index | ≤ 100 KiB each. |
| Manifest shard | ≤ 300 KiB each. |
| Work chunk | ≤ 250 KiB each. |
| Search shard | ≤ 1 MiB each. |
| Initial hub load | Still only `catalog.js` + `app.js`; no Namdev fetch until a Namdev route or search needs it. |

Frontend loading rules:

- **Landing:** catalog directory only (no manifest/search fetch).
- **Genre browse / sidebar:** fetch manifest index, then only shards matching the active genre (and explicit “all works” loads remaining shards on demand with loading state).
- **Work/composition route:** fetch manifest index → resolved shard → one work chunk; existing composition TOC/read-all behavior retained.
- **Search:** search index index → fetch only shards needed for selected poet/genre; unfiltered global search fetches Namdev shards progressively with a visible loading/progress state and stale-route cancellation. Keep existing 50-result pagination (`और दिखाएं`) and debouncing.
- **Bookmarks/recent:** resolve saved UIDs by loading only required shard(s) or a compact lookup; never load every Namdev shard just to render landing.
- **Resilience:** reuse existing loading/error/retry UI, respect `state.routeToken`, and cache fetched shards in memory. Existing six poets remain on the legacy single-manifest path with unchanged behavior.

### 3.6 Site integration touchpoints (planned, not yet edited)

- `scripts/site/build_site_data.py`: add `POETS` config for Namdev, expected totals/census constants, Namdev grouping/scope rules, Namdev search extractor, shard emission, report fields; preserve existing poet outputs/checks.
- `scripts/site/verify_site_structure.py`: expected 7 poets + counts, validate Namdev shard index/shards/chunks/search union, budgets, and keep frozen existing-poet/Kabir checks.
- `assets/js/app.js`: shard-aware manifest/search helpers and caller updates; existing array path unchanged.
- `data/hub_manifest.js`: add `sant-namdev` card and update hub site total.
- `index.html`, `README.md`, `AGENTS.md`, `llms.txt`: update counts, description/search placeholder, Namdev cards/links and content links (from generated report/census; never hand-guess counts).
- `scripts/audit_all_translations.py`: register Namdev (`POETS`/aliases/expected works/schema/content dir) and run existing quality checks; `scripts/verify_entire_archive.py` message/count updated.
- `content/namdev/*_Trilingual.md`: generated Markdown volumes, linked from `llms.txt`.
- `sitemap.xml`: unchanged unless a static HTML page is added (hash routes are not included); verify crawlability stays green.

---

## 4. Verification gates (must pass at the relevant step)

| Gate | Command | Requirement |
|---|---|---|
| Namdev state | `python3 scripts/namdev/state.py --validate` | Valid schema, valid current step, no malformed state. |
| Namdev unit tests | `python3 -m unittest discover -s scripts/namdev/tests -p 'test_*.py'` | All pass, including schema/shard/lock/atomic-state fixtures. |
| Source lock | `python3 scripts/namdev/verify_namdev.py --provenance --strict` | Every raw record maps to a locked SHA-256 source; no drift. |
| Namdev content | `python3 scripts/namdev/verify_namdev.py --strict --summary` | Zero placeholder/template/circular/alignment/script defects; content parity. |
| Site generator | `python3 scripts/site/build_site_data.py --check` | Generated site data exactly matches source; all shard budgets/counts pass. |
| Site structure | `python3 scripts/site/verify_site_structure.py` | 7-poet catalog, sharded contract, TOC/chunks/search, crawlability, eager-load shell all pass. |
| Shared translation audit | `python3 scripts/audit_all_translations.py --strict --summary` (and `--poet namdev --strict`) | All 7 poets + stotras pass; existing counts/quality unchanged. |
| Archive verifier | `python3 scripts/verify_entire_archive.py` | Delegated whole-site gate passes. |
| Hygiene | `python3 scripts/namdev/verify_namdev.py --hygiene --strict` and `git diff --check` | No forbidden artifacts/caches staged; no whitespace errors. |
| Determinism | rerun relevant generators + `--check` | Byte-identical outputs (including manifest/search shard hashes). |

Content quality rules mirror `AGENTS.md`: preserve originals; no placeholders/circular definitions; no Devanagari in English glosses/translations; no copied modern translations/commentary; no template-generated verse; line arrays aligned; structural blank rows only where intentional and documented.

---

## 5. Phased execution plan

### Phase 0 — Repository audit, baseline freeze and source feasibility

- **0.1 — Baseline audit and state initialization.**
  - Record branch, HEAD, `git status --short`, existing site counts (`6 poets, 3 stotras, 1,692 works, 5,095 compositions, 27,238 lines` at baseline), catalog/report hashes, Kabir/Saami payload sizes, content file count, and existing gate results (`build_site_data.py --check`, `verify_site_structure.py`, `audit_all_translations.py --summary`, `verify_entire_archive.py`, `git diff --check`).
  - Create `scripts/namdev/logs/STATE.json` (initial plan registry), `scripts/namdev/logs/REPO_AUDIT.md`, and empty `scripts/namdev/logs/ANOMALIES.jsonl`.
  - Record frozen existing-poet invariants that Namdev must not change: existing counts, existing 5/6-poet audit results, existing Kabir totals and data hashes.
- **0.2 — Source access and copyright audit.**
  - Probe the three source families (SGGS 61 Namdev hymns, Marathi Wikisource *Abhangagatha*, Hindi *Padavali* + Vol. 4 appendix). Record exact URL/revision/page/access date/format (HTML/text/scan/OCR), availability, approximate record counts, and any access restrictions/rate limits.
  - Verify public-domain status of Namdev originals and exclude copyrighted/modern translation or editorial text per §2.2. Record fallback witness policy for blocked or partial sources; log every gap in `ANOMALIES.jsonl`.
- **0.3 — Freeze public identity and integration defaults review.**
  - Confirm default poet ID `sant-namdev`, genre IDs/labels, appendix scope naming, content volume names, and route examples in `REPO_AUDIT.md`.
  - Add first-pass source entries to `data/namdev/provenance_manifest.json` only for sources whose snapshots/hashes are actually captured (do not invent entries).
  - Add targeted `.gitignore` entries for Namdev caches/forbidden artifacts.
- **0.4 — Checkpoint 0 (final).** Verify no existing site/corpus files changed; review source disposition, copyright firewall and baseline audit; stop for user review.

**Exit gate:** `REPO_AUDIT.md` and `STATE.json` exist with baseline hashes/counts and source status; no Namdev data published; no forbidden artifacts tracked.

### Phase 1 — Schemas, control plane, sharding contract and fixture tests

- **1.1 — Implement state/control plane.**
  - Add `scripts/namdev/state.py`: load/validate/save state atomically (`tempfile` same directory + `fsync` + `os.replace`), checkpoint gate recording, blocked-step handling, step-progress validation, anomaly append helper, and `--validate` CLI. Add tests for atomic-write recovery/refusal on failed gate.
- **1.2 — Canonical schema and ID policy.**
  - Add `scripts/namdev/schema.py` with validators for raw/canonical work and composition records, provenance/source lock entries, notes/variants, scopes/source families, line/content alignment, stable UID grammar (`namdev_shabad_<n>`, `namdev_abhang_<n>`, `namdev_padavali_<n>`, appendix IDs), canonical ordering and collection/composition grouping.
  - Add `scripts/namdev/audit_guard.py` for forbidden-artifact detection and source-hash checks.
- **1.3 — Freeze sharded site contract and generator plan.**
  - Document/encode JSON schemas and fixtures for manifest index/shards, search index/shards, work chunks, catalog poet/directory entry, scope labels/groups and budgets in §3.4–3.5.
  - Write the exact `build_site_data.py` integration checklist (POETS config, expected totals, grouping function, search extractor, report fields) and verifier assertions. Include fallback behavior for existing flat manifests.
- **1.4 — Pipeline skeleton and golden fixtures.**
  - Create `scripts/namdev/tests/` fixtures for: SGGS line markers/rahaao, Marathi punctuation/refrains, OCR repair log entries, duplicates/variants, Appendix scope, shard boundary/size rules, provenance mismatch, forbidden artifact detection.
  - Confirm tests fail appropriately before data exists; `python3 -m py_compile`/unittest runner passes for schema/state/guard tests. No corpus/site data edits.
- **1.5 — Checkpoint 1 (final).** Review schema, shard contract, fixture coverage and state engine; stop for user review before source extraction.

**Exit gate:** schema/state/guard tests pass; sharding contract and budgets are frozen; existing site artifacts remain untouched.

### Phase 2 — SGGS 61 hymns extraction

- **2.1 — Lock SGGS witness.**
  - Capture source snapshot into gitignored cache, record URL/revision/hash/byte size in `provenance_manifest.json`, extract all Namdev-attributed candidates with raga/ang/source refs, and log gaps/extra attributions in `ANOMALIES.jsonl`.
- **2.2 — Parse 61 hymns.**
  - Deterministic extractor for `data/namdev/raw/sggs.json`: raga heading, hymn/shabad identifier, verse lines, rahaao/refrain, end markers, source attribution; preserve verified Gurmukhi witness lines and produce normalized Devanagari published lines per site convention. Exclude navigation/editorial chrome.
  - Verify expected **61** compositions (if the source yields a different count, stop, log every item and require review rather than adjusting silently).
- **2.3 — Normalize, cross-check and test.**
  - Verify line counts, first lines, markers, raga metadata, stable UIDs, source refs and deterministic rerun hashes; add golden fixtures and parsed-count tests; ensure no duplication inside SGGS.
- **2.4 — Checkpoint 2 (final).** Report count, line total, anomalies and tests; stop for review.

**Exit gate:** `raw/sggs.json` deterministic, schema-valid, 61/61 reconciled or anomalies explicitly reviewed; source hash locked.

### Phase 3 — Marathi Wikisource Abhangagatha extraction

- **3.1 — Fetch and lock Wikisource pages.**
  - Use MediaWiki/static retrieval respecting robots/rate limits; record page titles, revision IDs/oldids, retrieval timestamps and SHA-256 for every page; cache only outside git. Map the Abhangagatha index/subpages; log missing/redirected pages and duplicate transclusions in `ANOMALIES.jsonl`.
- **3.2 — Extract abhang units.**
  - Parse `data/namdev/raw/abhangagatha.json`: source number/title, टेक/refrain, stanzas, signature lines (e.g. नामा/नामदेव), attribution and source refs; strip MediaWiki markup/templates and editorial notes/prose. Preserve Marathi original text; identify non-Namdev items and log them.
- **3.3 — Unicode/orthography normalization and QA.**
  - Apply deterministic normalization (NFC, whitespace/punctuation cleanup, template/mojibake scan) with rule-level logging; keep any uncertain reading in notes/anomalies rather than guessing. Deduplicate repeated page transclusions via source IDs/line comparison; verify deterministic extraction and fixtures; report counts and extracted-line metrics.
- **3.4 — Checkpoint 3 (final).** Review coverage, duplicates/missing list and sample records; stop for review.

**Exit gate:** all accessible abhangs extracted and schema-valid with revisions/hashes locked; unresolved items logged and classified; no editorial text included.

### Phase 4 — Hindi Padavali + Vol. 4 appendix extraction

- **4.1 — Lock Padavali and appendix witnesses.**
  - Capture public-domain digital/scan/OCR source(s) for the Hindi Padavali and Vol. 4 appendix; record source hashes, page ranges, scan/OCR nature, access metadata and copyright status. Store PDFs/images/OCR dumps only in gitignored cache. Log missing/uncertain pages in `ANOMALIES.jsonl`.
- **4.2 — Extract pads and isolate appendix.**
  - Parse `data/namdev/raw/padavali.json` and `data/namdev/raw/padavali_v4_appendix.json`: numbering, title/refrain, verse lines, signature, page-level source refs; exclude introductions/editorial notes. Keep appendix entries separately tagged (`scope`/`group`) with their own source refs.
- **4.3 — OCR/transcription repair pipeline.**
  - Build `data/namdev/repair_map.json` for deterministic OCR/Devanagari ligature fixes; every non-trivial correction records old/new text, page/line ref and reason; unresolved/uncertain readings become structured notes or open anomalies, never invented text. Produce tests/fixtures and metrics (records, lines, repaired tokens, unresolved count).
- **4.4 — Checkpoint 4 (final).** Review extraction counts, repair-map sample, appendix separation and unresolved anomalies; stop for review.

**Exit gate:** both Padavali raw collections deterministic and schema-valid; repair provenance complete; appendix scoped separately; no OCR artifacts in git.

### Phase 5 — Cross-source repair, deduplication, reconciliation and frozen census

- **5.1 — Whole-source orthography/OCR cleanup pass.**
  - Apply repair rules across all families; scan for mojibake, template/HTML leakage, stray Latin/Gurmukhi in published Devanagari lines, whitespace/punctuation anomalies; regenerate raw/canonical files deterministically and log corrections. No silent edits outside repair map/log.
- **5.2 — Deduplicate and crosswalk sources.**
  - Implement `scripts/namdev/reconcile.py` using normalized Devanagari consonant-skeleton + n-gram/SequenceMatcher (same proven approach as Kabir reconciliation, with documented thresholds). Compare SGGS, Abhangagatha, Padavali and Vol. 4 appendix records; write `data/namdev/canonical/reconciliation.json` with one disposition per source record (`unique`, `variant_of`, `duplicate_of`, `linked_*`, `excluded`) and review rationale.
  - Every potential missing/extra/duplicate/attribution-uncertain item is logged; ambiguous matches are manually reviewed and recorded. Never drop a source record silently: duplicates/variants stay linked with provenance.
- **5.3 — Freeze census, taxonomy and reader grouping.**
  - Freeze genres/labels, scopes (including appendix), canonical order, stable UIDs, collection/composition grouping, shard plan (IDs/ranges) and attribution rules in `data/namdev/canonical/census.json`.
  - Reconcile arithmetic: total source records = published works/compositions + linked duplicates/variants + documented exclusions; record per-family works/compositions/lines/notes/variants; check expected SGGS 61 and all source counts.
  - Record exact future site totals: new Namdev works/compositions/lines and updated site totals for `build_site_data.py`, `verify_site_structure.py`, `audit_all_translations.py`, docs and index metadata. Preserve existing poet totals unchanged.
- **5.4 — Census audit and checkpoint 5 (final).**
  - Verify determinism, schema, source-lock hashes, arithmetic invariants, zero unexplained anomalies and zero forbidden files; write audit evidence; stop for user approval of frozen census/taxonomy before authoring translations.

**Exit gate:** approved `census.json` + `reconciliation.json`; all source records accounted for; shard/work grouping fits budgets; zero open critical anomalies.

### Phase 6 — Translations, glosses, commentary and audit waves

- **6.1 — Lexicon, style spec and wave schedule.**
  - Build `data/namdev/lexicon.json` and `gloss_repair_map.json` from source word inventory plus curated Marathi/Sant Bhasha/Namdev terms; definitions freshly authored in Hindi/English/Roman; no placeholders, circular definitions, or Devanagari in English glosses.
  - Freeze the dual-layer translation style (faithful 1:1 line translations in `hindi_line_translations`/`english_line_translations`; literary Hindi/English full renderings in `hindi_translation`/`english_translation`; fresh commentary/themes/tags). Match existing Kabir/Saami quality conventions and `AGENTS.md` rules.
  - Freeze deterministic wave batches from the Phase 5 shard plan (each batch is one sub-phase/step in `STATE.json` once census is approved).
- **6.2 — SGGS translation wave.**
  - Author/verify curated JSON for all 61 hymns: contextual Hindi/English glosses for every actual line, exact N-line translations, poetic renderings, themes, tags, commentary, source refs; preserve originals. Run strict Namdev quality checks; log defects until zero.
- **6.3 — Abhangagatha translation and audit waves.**
  - Process each frozen Abhang shard/batch in order (one batch per turn/step); author fresh glosses, line translations, poetic translations, commentary, themes/tags; save under `data/namdev/curated/abhang/` as source of truth. Every wave passes `verify_namdev.py --strict` and updates `STATE.json` metrics before checkpointing.
- **6.4 — Padavali and Vol. 4 appendix translation and audit waves.**
  - Same wave discipline under `data/namdev/curated/padavali/`; keep appendix clearly labelled supplemental in metadata/scope; same quality gates as main corpus.
- **6.5 — Whole-Namdev content audit and checkpoint 6 (final).**
  - Run complete strict audit across all works: line/gloss alignment, no empty verse glosses, no placeholders/circular definitions, no Devanagari in English translations/glosses, no template-generated/duplicate translations (unless originals empirically identical), commentary presence, source preservation, JS/JSON/content parity in publisher preview. Require zero defects/open critical anomalies; stop for review.

**Exit gate:** all frozen Namdev works have complete, freshly authored, audited content; zero open critical defects; originals untouched.

### Phase 7 — Publisher, generated site data and frontend integration

- **7.1 — Namdev publisher.**
  - Implement `scripts/namdev/publish.py` to join canonical + curated sources into `data/namdev/namdev_manifest.js`, `namdev_data.json`, `namdev_data.js` (exact parity) and generated `content/namdev/*_Trilingual.md` volumes from the frozen census. Include deterministic hashes and `--check`; test idempotent rebuild.
- **7.2 — Extend site-data generator.**
  - Update `scripts/site/build_site_data.py` for `sant-namdev`: POETS config, census totals, directory grouping (SGGS by raga/range, Abhang/Padavali groups, appendix scope), scope/attribution labels, Namdev search entry extraction from canonical record shape, sharded manifest/search emission with budgets, catalog/report updates.
  - Keep existing six poets' manifest/search data shape and counts unchanged; update only global totals/versions/generated catalog where Namdev adds content.
- **7.3 — Integrate audits and static discovery.**
  - Update `scripts/audit_all_translations.py` (Namdev poet config/aliases, expected works, schema/content handling, `EXPECTED_TOTAL_WORKS`), `scripts/verify_entire_archive.py` wording if needed, and `scripts/site/verify_site_structure.py` (7 poets, Namdev sharded contract/counts/budgets, frozen existing checks).
  - Update `llms.txt` with Namdev manifest/search/Markdown links so crawlability checks pass; confirm `sitemap.xml` remains valid (no new static HTML page).
- **7.4 — Frontend integration.**
  - Update `data/hub_manifest.js` (append `sant-namdev` card + updated site total), `assets/js/app.js` (generic shard-aware manifest/search loaders, route/filter handling, lazy fetch/caching/progress/error handling, RAGA/scope/group badges, pagination/search loading; existing flat path untouched), and `index.html` static meta/counts/search placeholder.
  - Static verification: eager assets remain only catalog + app; routes/pagination/shard references are testable via Python verifier; check no JS syntax regressions with available static tools; no manual/browser runtime assumed locally.
- **7.5 — Integration gate and checkpoint 7 (final).**
  - Run `build_site_data.py --check`, `verify_site_structure.py`, Namdev strict verifier, full `audit_all_translations.py --strict --summary`, `verify_entire_archive.py`, `git diff --check`, hygiene/determinism checks; inspect generated Namdev payload sizes/budgets and existing-site parity. Stop for review.

**Exit gate:** full site generator/verifier/audit pass with Namdev integrated; existing poets/corpus unchanged beyond intended global metadata totals; all shard budgets satisfied.

### Phase 8 — Release validation, documentation and final checkpoint

- **8.1 — Full regression, determinism and hygiene validation.**
  - Run all gates from §4; rebuild twice and compare generated hashes; verify source locks against cached originals; verify zero forbidden binaries/caches in git status/diff; verify all existing frozen counts/hashes and Namdev census counts; check `llms.txt`/`sitemap.xml`/crawlability.
  - Verify Markdown/JS/JSON/content parity and deterministic output; ensure no open blocking anomalies remain.
- **8.2 — Documentation and release report.**
  - Update `README.md`, `AGENTS.md`, `llms.txt`, `index.html` static claims/counts and commands from the frozen census/report; update `docs/SITE_STRUCTURE_PLAN.md` references only if needed for the 7-poet totals.
  - Write `docs/NAMDEV_AUDIT_REPORT.md` with source families, provenance/lock hashes, frozen counts, translation/gloss/commentary quality metrics, shard/payload sizes, anomalies and resolutions, gates/evidence, residual decisions.
  - Finalize `REPO_AUDIT.md` and `STATE.json` status.
- **8.3 — Final review checkpoint and milestone record.**
  - Stop for user acceptance and report final metrics/decisions. Record milestone commit message(s) and changed-file summary; commit/push only if explicitly authorized, and never include forbidden artifacts/caches.

**Exit gate:** all gates green, docs/counts consistent, user accepts final checkpoint; repository state clean of unintended changes.

---

## 6. Baseline measurements (for Phase 0 comparison)

Captured from the current working tree on 2027-01-01:

- Site catalog: **6 poets + 3 stotras**, **1,692 works / 5,095 compositions / 27,238 lines**, 1,689 generated site files, **52,606,792 bytes**.
- Existing site data layer: 6 poet manifests (Bulleh 213.6 KiB, Meerabai 324.6 KiB, Saami 625.0 KiB, Kabir 958.2 KiB, Ravidas 160.0 KiB, Farid 107.5 KiB); 7 search files total **24,814,955 bytes** (largest: Saami 10.54 MB, Kabir 7.48 MB); catalog **81 KB**.
- Existing canonical/classical archive total in README: **1,674 works**; shared audit currently expects **1,692** site works across six poets; `verify_site_structure.py` enforces 6 poets / 3 stotras / frozen Kabir totals.
- Existing user-facing docs/crawlability: `index.html` eagerly loads only `catalog.js` + `app.js`; `sitemap.xml` and `llms.txt` cover static HTML pages, Markdown editions, poet manifests and search indexes.

Phase 0.1 must re-run and record these dynamically into `REPO_AUDIT.md` (commit/hash/command output evidence) before any Namdev edits.

---

## 7. Definition of done

- All Phase 0–8 checks complete with final checkpoint approved.
- Frozen Namdev census accounts for every source record: works/compositions/lines/notes/variants, per-family coverage, duplicates/variants and exclusions documented; source SHA-256 locks and repair map verified.
- SGGS 61 hymns, Wikisource Abhangagatha, Hindi Padavali and Vol. 4 appendix originals preserved and published under `sant-namdev` with stable UIDs, provenance refs, freshly authored Hindi/English glosses, line translations, poetic translations and commentary.
- Zero placeholders/circular glosses/template verse/script leakage/copied modern translations; zero open critical anomalies.
- Generated source aggregates (`data/namdev/*`) and site layer (`data/site/**`) are generated from source-of-truth files and verified deterministic; JS/JSON/Markdown parity passes.
- Sharded manifest/search contract implemented and budgeted; initial site load unchanged; Namdev routes/search/pagination work; existing six poets and three stotras unchanged in counts/content/quality.
- `build_site_data.py --check`, `verify_site_structure.py`, `audit_all_translations.py --strict --summary`, `verify_entire_archive.py`, Namdev verifier/tests, hygiene and `git diff --check` all pass.
- Docs (`README.md`, `AGENTS.md`, `llms.txt`, `index.html`, `docs/NAMDEV_AUDIT_REPORT.md`, logs) reflect frozen totals and evidence. No forbidden artifacts committed.
