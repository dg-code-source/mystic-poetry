# Sant Namdev Sharded Site Contract & Integration Checklist

**Frozen in:** Step 1.3 (`docs/NAMDEV_PLAN.md` §3.4–3.6)  
**Validator module:** `scripts/namdev/shard_contract.py`  
**Status:** Contract frozen; no existing site or frontend files modified yet (integration happens in Phase 7 after Phase 5 census freeze).

---

## 1. Compatibility & Flat-Manifest Fallback Policy

The six existing poets (`bulleh-shah`, `sant-ravidas`, `sheikh-farid`, `meerabai`, `sant-kabir`, `saami`) keep their legacy single-file shapes unchanged:

| Artifact | Legacy flat poets (6 existing) | Sharded poet (`sant-namdev`) |
|---|---|---|
| `data/site/poets/<poet>/manifest.json` | JSON **array** of manifest entries | JSON **object** (`kind: "poet_manifest_index"`) pointing to `manifests/<id>.json` arrays |
| `data/site/search/<poet>.json` | JSON **object** (`kind: "poet_search_index"`) with `entries[]` | JSON **object** (`kind: "poet_search_index_shards"`) pointing to `search/sant-namdev/<id>.json` docs |
| `catalog.poets[i].manifest_sharded` | omitted (or `false`) | `true` |
| `catalog.search.poets[poet].sharded` | omitted (or `false`) | `true` |
| `data/site/poets/<poet>/works/<uid>.json` | JSON work chunk | Same shape (hard ≤ 250 KiB budget) |

Shape discriminators (`shard_contract.detect_manifest_kind` / `detect_search_kind` and matching checks in `assets/js/app.js`):

- `Array.isArray(manifestDoc)` → legacy flat path unchanged.
- `manifestDoc?.kind === "poet_manifest_index"` → sharded manifest loader.
- `searchDoc?.kind === "poet_search_index"` → legacy flat search path unchanged.
- `searchDoc?.kind === "poet_search_index_shards"` → sharded search loader.

---

## 2. Hard Byte Budgets (Uncompressed UTF-8 Compact JSON)

| Artifact | Budget | Overflow action |
|---|---:|---|
| `data/site/catalog.js` | **≤ 256 KiB** (262,144 B) | Move Namdev `directory` into lazy `directory.json`. |
| `data/site/poets/sant-namdev/manifest.json` | **≤ 100 KiB** (102,400 B) | Reduce shard count by grouping adjacent ID ranges cleanly. |
| `data/site/search/sant-namdev.json` | **≤ 100 KiB** (102,400 B) | Same as above. |
| `data/site/poets/sant-namdev/manifests/<id>.json` | **≤ 300 KiB** (307,200 B) | Split genre shard deterministically by ID range in Phase 5 census. |
| `data/site/poets/sant-namdev/works/<uid>.json` | **≤ 250 KiB** (256,000 B) | Split oversized collection work into bounded sibling works in Phase 5. |
| `data/site/search/sant-namdev/<id>.json` | **≤ 1 MiB** (1,048,576 B) | Split search shard deterministically by genre/ID range. |

---

## 3. Exact JSON Shapes

### 3.1 Manifest index — `data/site/poets/sant-namdev/manifest.json`

Exact keys: `schema_version` (`1`), `kind` (`"poet_manifest_index"`), `poet` (`"sant-namdev"`), `counts` (`{"works", "compositions", "lines"}`), `shards[]`.  
Each shard metadata object carries exact keys: `id`, `genre`, `id_min`, `id_max`, `works`, `compositions`, `lines`, `url` (`data/site/poets/sant-namdev/manifests/<id>.json?v=<12-hex>`), `version` (`sha256[:12]`), `sha256` (full 64-hex), `bytes`.  
ID ranges within the same genre must be non-overlapping; index `counts` must equal the sum of shard metadata.

### 3.2 Manifest shard — `data/site/poets/sant-namdev/manifests/<id>.json`

JSON **array** of existing manifest entry objects (matching `sant-kabir`):

- Required keys: `uid`, `poet`, `poet_name`, `genre`, `genre_label`, `scope`, `canonical_order`, `id`, `title`, `theme`, `theme_en`, `first_line`, `composition_count`, `line_count`, `note_count`, `variant_count`, `content_origin`, `supplemental`, `attribution_author`, `chunk` (versioned `?v=<12-hex>`), `chunk_type` (`"json"`), `group_id`, `group_label`, `group_order`.
- Namdev-specific optional/conditional keys: `raga` (required for `genre: "shabad"`), `scope_label` (required when `scope != "canonical_core"`), `composition_toc` (required when `composition_count > 1`; each item carries `index`, `order`, `composition_id`, `title`, `first_line`, `line_count`, `note_count`, `variant_count`, `source_ref`, `scope`).

### 3.3 Search shard index — `data/site/search/sant-namdev.json`

Exact keys: `schema_version` (`1`), `kind` (`"poet_search_index_shards"`), `poet` (`"sant-namdev"`), `counts` (`{"works", "compositions", "entries"}`), `shards[]`.  
Each shard metadata object carries exact keys: `id`, `genre`, `url` (`data/site/search/sant-namdev/<id>.json?v=<12-hex>`), `version` (`sha256[:12]`), `sha256`, `entries`, `works`, `bytes`.

### 3.4 Search shard — `data/site/search/sant-namdev/<id>.json`

Standard `poet_search_index` object (`schema_version`, `kind: "poet_search_index"`, `poet`, `counts: {"works", "compositions", "entries"}`, `entries[]`). Each entry contains `uid`, `genre`, `id`, optional `comp` (1-based for collection works), and optional non-empty `original`, `gloss`, `translation`, `commentary`. Every composition appears in **exactly one** search shard; the union across shards equals all published compositions.

### 3.5 Catalog poet & directory entry

Preserves all live `data/site/catalog.js` poet keys (`id`, `name`, `name_en`, `era`, `tradition`, `region`, `total_works`, `emblem`, `color`, `accent`, `quote`, `quote_en`, `quote_source`, `description`, `genres`, `composition_total`, `line_total`, `manifest_url`, `manifest_version`, `directory`, `search_index_url`, `search_index_version`, `search_entry_count`) plus `manifest_sharded: true`.  
`directory` retains exact keys: `genres`, `landing_groups`, `scope_groups`, `attributions`, `supplemental_work_count`, `start_reading`, `featured`.  
`catalog.search.poets["sant-namdev"]` keeps `url` (shard index), `version`, `entries`, `works`, plus `sharded: true`.

### 3.6 Scope Labels & Grouping Additions

Preserve all existing Kabir/site scopes untouched; add one entry for Namdev appendix:

- Existing reused: `canonical_core` → `"मुख्य संकलन (canonical कोर)"` (`SCOPE_ORDER = 1`)
- Additive: `supplemental_padavali_v4_appendix` → `"परिशिष्ट पदावली (खंड 4 पूरक)"` (`SCOPE_ORDER = 5`)
- Appendix manifest entries set `supplemental: true`, `scope: "supplemental_padavali_v4_appendix"`, `scope_label: "परिशिष्ट पदावली (खंड 4 पूरक)"`, `group_id: "appendix-v4"`, `group_label: "परिशिष्ट (खंड 4)"`.

---

## 4. `scripts/site/build_site_data.py` Integration Checklist (Phase 7.2)

- [ ] Append `sant-namdev` to `POETS`: `{"id": "sant-namdev", "manifest": "data/namdev/namdev_manifest.js", "data_json": "data/namdev/namdev_data.json", "data_layout": "by_uid_key", "sharded": True}` (existing 6 poets untouched).
- [ ] Update `EXPECTED_WORK_TOTALS["sant-namdev"]` and `EXPECTED_SITE_TOTAL` **strictly from approved Phase 5 `data/namdev/canonical/census.json`** (do not hand-guess counts).
- [ ] Add `"supplemental_padavali_v4_appendix": 5` to `SCOPE_ORDER` and `"परिशिष्ट पदावली (खंड 4 पूरक)"` to `SCOPE_LABELS`.
- [ ] Add `"sant-namdev": "data/site/search/sant-namdev.json"` to `SEARCH_FILE_NAMES`.
- [ ] Extend `_assign_group_metadata`:
  - `shabad`: group by `raga` (deterministic canonical order) or range if > `RANGE_GROUP_THRESHOLD` (match census).
  - `abhang`: range/collection groups matching census.
  - `padavali`: main entries → `"core"` / range groups; `supplemental_padavali_v4_appendix` → `group_id: "appendix-v4"`, `group_label: "परिशिष्ट (खंड 4)"`, ordered after core.
- [ ] Implement `_extract_namdev_entries(item, record)`: reuse `_extract_kabir_entries` logic (single work → 1 entry with `comp=None`; collection work → 1 entry per composition with 1-based `comp`, attaching work-level summary/commentary once on `comp=1`; structural marker rows skipped via `STRUCTURAL_LINE_RE`).
- [ ] Add shard emission branch gated on `poet_cfg.get("sharded")`:
  - Emit `manifests/<shard_id>.json` (compact JSON array), `manifest.json` (`poet_manifest_index`), `search/sant-namdev/<shard_id>.json` (`poet_search_index`), `search/sant-namdev.json` (`poet_search_index_shards`), and `works/<uid>.json`.
  - Validate every emitted artifact against `shard_contract.py` byte budgets and `validate_sharded_bundle`.
  - Set `catalog_poet["manifest_sharded"] = True` and `catalog["search"]["poets"]["sant-namdev"]["sharded"] = True`.
  - Add additive fields to `site_report.json["poets"]["sant-namdev"]`: `manifest_sharded`, `manifest_shards`, `search_sharded`, `search_shards`, `budget_checks`.
- [ ] Verify existing six poets' manifest, search, and work-chunk bytes/SHA-256 remain identical to baseline.

---

## 5. `scripts/site/verify_site_structure.py` Assertion Checklist (Phase 7.3)

- [ ] Update `EXPECTED_COUNTS` (`poets: 7`, plus census totals) and `EXPECTED_POET_WORKS["sant-namdev"]`; keep `EXPECTED_KABIR` and all 6 existing poet totals frozen.
- [ ] Branch on `detect_manifest_kind` / `detect_search_kind`:
  - Legacy 6 poets: assert `manifest.json` is an array, `search/<poet>.json` is flat `poet_search_index`, and `manifest_sharded` / `sharded` are absent or `false`.
  - `sant-namdev`: assert `manifest.json` is `poet_manifest_index`, `search/sant-namdev.json` is `poet_search_index_shards`, every shard file exists, byte size/SHA-256/version `?v=<12-hex>` match index metadata, all budgets pass, non-overlapping ID ranges pass, and `validate_search_union` has zero missing/duplicate compositions.
- [ ] Confirm `catalog.js` ≤ 256 KiB and `index.html` still eagerly loads only `data/site/catalog.js` + `assets/js/app.js`.
- [ ] Confirm every collection `composition_toc` entry resolves to a real composition inside its work chunk.
- [ ] Confirm `llms.txt` links Namdev manifest index, search index, and generated `content/namdev/*_Trilingual.md` volumes; `sitemap.xml` stays valid.

---

## 6. `assets/js/app.js` Loader Behavior Checklist (Phase 7.4)

- [ ] Landing `#/sant-namdev/`: reads `catalog.directory` only (zero manifest/search fetches).
- [ ] Genre browse `#/sant-namdev/<genre>/`: fetch manifest index → fetch only shards matching active genre (cache in memory by shard ID + version).
- [ ] Work/composition route `#/sant-namdev/<genre>-<id>[/<comp>]`: fetch manifest index → resolve shard by `(genre, id_min..id_max)` → fetch shard → fetch one work chunk.
- [ ] `?view=all`: progressively fetch remaining manifest shards with loading indicator and `state.routeToken` stale-route cancellation.
- [ ] Search: fetch search shard index → fetch shards matching poet/genre filter (or progressively for global search with loading indicator and `state.routeToken` cancellation); preserve 50-result pagination (`और दिखाएं`) and debouncing.
- [ ] Bookmarks/recent: resolve saved UIDs via targeted shard lookup rather than loading all shards on landing.
- [ ] Existing flat array manifest / flat search path remains completely unchanged.
