# Whole-Site Structure & Navigation Improvement Plan

**Status:** Finalized v2 — Phases 1–5 complete (2027-01-01); awaiting final user review  
**Scope:** `index.html` (6 poets, 1,692 works) + the 3 standalone stotram pages (`bhaj-govindam.html`, `shuddhosi-buddhosi.html`, `hanuman-chalisa.html`)  
**Related:** `docs/KABIR_CANONICAL_TRACKER.md` (canonical corpus completed), `README.md`

### Confirmed decisions (2026-12-31)

| Decision | Choice |
|---|---|
| Rollout | Whole site in phases; Kabir first as pilot corpus, then all other poets + 3 stotram pages before acceptance |
| Collection reading | TOC + one composition per page by default, optional "read all" view |
| Navigation layout | Collapsible context-sensitive sidebar + breadcrumbs + dedicated genre/collection pages |
| Search | Full-text (lines, glosses, translations) + dedicated filtered results page with shareable URL |
| URL architecture | Keep hash-based SPA; add composition/search/genre/bookmark routes; preserve legacy links |
| Stotrams | Unify shell + library catalog + include in global search where practical |
| Visual style | Preserve current dark/gold Hindi-first bilingual identity; modernize layout/navigation only |
| Execution | Finalize plan, then implement phase by phase and report after each phase; no git commits unless requested |

---

## 1. Diagnosis — why navigation and scrolling feel hard today

Evidence from the current site code and data:

1. **Works and compositions are collapsed into one giant page.**
   - Kabir has **74 multi-composition works**: 17 raag works containing 404 pads (e.g. `#/sant-kabir/pad-6` = **152 pads / 971 lines**), 59 ang works containing 807 sakhis (e.g. `kabir_sakhi_13` = **62 sakhis / 124 lines**), and `kabir_pad_18` = **49 pads / 339 lines**.
   - Saami chapters contain up to **107 slokas**, each rendered as a large study card.
   - The reader renders *all* lines of a work at once, and in "सम्पूर्ण पाठ" mode stacks four full sections: original text, word-by-word gloss (with line translations), Hindi/English verse translations, and commentary. A single page therefore becomes thousands of DOM blocks with no internal navigation.
   - There is no table of contents, no per-composition URL, no "jump to pad/sakhi", no collapse/expand of long sections, and no composition-level prev/next.
2. **Flat sidebar does not scale.**
   - Kabir's sidebar renders **all 563 works** as one flat list; genre tabs scroll horizontally with hidden overflow and no hierarchy beyond one level.
   - No grouping (raag / ang / section / part), no pagination or "load more", no jump-to-number, no debounce on search input, no breadcrumb, no indication of where you are inside a collection.
   - The same sidebar has 563+ DOM nodes from first paint and re-renders the entire list on every keystroke.
3. **The hub loads almost the entire corpus up front.**
   - `index.html` eagerly loads full data scripts for 5 poets: Kabir ~19 MB, Bulleh Shah ~6.1 MB, Meerabai ~2.2 MB, Ravidas ~1.8 MB, Farid ~0.4 MB (~29.5 MB uncompressed JS) + ~1.1 MB of manifests, before the user picks anything. Only Saami is chunked/lazy-loaded.
   - This is the biggest mobile speed and memory problem, even before navigation.
4. **Search is shallow and has no destination page.**
   - Global search checks only manifest `title`, `first_line`, `theme`; it does not search verse lines, glosses, or translations.
   - Results are capped at 10 per poet inside a dropdown, with no filters, no snippets/highlighting, no full results page, no URL for sharing a search.
   - On poet pages the header search only filters the sidebar; the sidebar search is unthrottled.
5. **Routing is too shallow for the content.**
   - Routes exist only for `#/`, `#/<poet>/`, and `#/<poet>/<genre>-<id>`.
   - There is no route for a genre browse view, an individual composition inside a collection, a collection TOC, search results, bookmarks, or recent reading. Filter/search state is not reflected in the URL, so back/forward and sharing are limited.
6. **Hub and standalone pages are long and inconsistent.**
   - The hub is a tall single page with full poet cards, three stotram cards, a "coming soon" section, and footer; navigation depends on scrolling.
   - The 3 stotram pages use a separate header/footer/theme system and are not part of global search or library navigation.
   - Bookmarks/recent reading/continue-reading are missing or fragmented (the bookmark button routes through Bulleh Shah's context).

---

## 2. Goals and non-goals

### Goals
- Make every level of the archive reachable in a few obvious clicks: **Library → Poet → Section/Genre → Work/Collection → Composition → Line/Word**.
- Remove scroll walls: open one composition at a time for collection works; add TOC, section navigation, collapse, prev/next, jump controls.
- Make the site fast: no full corpus loaded on the hub; lazy-load per poet/work; build a lightweight offline search index.
- Make navigation state visible and shareable: breadcrumbs, URL routes for works/compositions/search/filters, back/forward support, "continue reading".
- Give the whole site (all 6 poets + 3 stotras) one consistent shell, catalog, search, theme, and mobile experience.
- Keep the canonical content untouched: counts (Kabir 563 works / 1,746 compositions / 7,752 lines; site audit 1,692; archive 1,674), translations, notes, variants, and existing Markdown/JSON parity must remain unchanged.
- Keep generators as the source of truth: site-facing manifests/chunks/search indexes are generated and verified, never hand-edited.

### Non-goals
- No retranslation, no corpus edits, no re-counting or re-scoping of canonical works.
- No new poets/content (coming-soon cards may be simplified, not implemented).
- No backend/server; everything remains static GitHub Pages.
- Not changing translation correction workflow or canonical verification rules.

---

## 3. Target information architecture

```
Library (Hub)
├── Search (global, full-text)
├── Bookmarks / Continue Reading
├── Poets
│   └── Poet landing
│       ├── Section / Genre browse  (e.g. Shabad, Salok, Pad, Sakhi, Ramaini, Doha; Kafi, Dohre…)
│       │   └── Work / Collection (e.g. राग गौड़ी, साखी अंग 13, सामी अध्याय 1)
│       │       └── Composition (e.g. गौड़ी 12, साखी 4, श्लोक 1)
│       │           └── Lines, word gloss, translation, commentary, notes/variants
│       └── Collection works expose their composition list before reading
└── Stotras & Sacred Texts
    ├── भज गोविन्दम्
    ├── शुद्धोऽसि बुद्धोऽसि
    └── श्री हनुमान चालीसा
```

### Proposed URL scheme (hash SPA, backwards compatible)

| View | Proposed URL | Notes |
|---|---|---|
| Library home | `#/` | unchanged |
| Search | `#/search?q=...&poet=...&genre=...` | new; full results page |
| Bookmarks | `#/bookmarks` | new; cross-poet |
| Recent / continue reading | `#/recent` (optional section on home too) | localStorage-backed |
| Poet landing | `#/<poet>/` | unchanged; can add genre browse links |
| Genre browse | `#/<poet>/<genre>/` (e.g. `#/sant-kabir/pad/`) | new; grouped/filterable list |
| Existing work route | `#/<poet>/<genre>-<id>` | **kept valid**; single-composition works open reader; collection works open collection TOC |
| Collection composition | `#/<poet>/<genre>-<id>/<compOrder>` (e.g. `#/sant-kabir/pad-6/12`) | new; stable order within canonical work; optional "read all" mode |
| Stotram pages | `bhaj-govindam.html` etc. | file URLs kept; shell unified |

Compatibility rule: any previously shared link (`#/sant-kabir/sakhi-1`, `#/saami/`, etc.) must continue to resolve. For collection works the old route lands on the collection overview/TOC instead of the old 971-line wall; no broken links.

---

## 4. Page-by-page UX plan

### 4.1 Library home (Hub)
- Compact hero: title, one-line intro, 4 stats, no oversized scroll block.
- **Primary search** with hint of deep search; entering opens `/search` results page (instant suggestions optional).
- **Continue reading / Recently viewed** row (localStorage) and quick links to Bookmarks.
- Poet cards become compact library cards: name, era/tradition, counts, genre chips that jump directly to a genre browse page, primary "Open archive". Keep visual identity.
- **Stotras & Sacred Texts** grouped in the same visual system as poets.
- Collapse/trim "Coming soon" section; keep footer links; add "Browse all genres" shortcut.
- Whole hub should fit comfortably in ~2–3 mobile screens before footer.

### 4.2 Poet landing
- Poet intro, count summary, optional "Start reading" / featured works.
- **Browse by section** cards showing genre name, work/composition counts, and meaningful subgroup chips (e.g. Kabir Pad → 17 raags + परिशिष्ट; Sakhi → 59 angs; Bulleh Kafi → भाग 1–4 by section; Saami → 18 chapters).
- Clear notice for supplemental/non-core scopes (salok appendix, popular dohas, attributions) without crowding.

### 4.3 Sidebar / directory (desktop + mobile drawer)
- Context-sensitive navigation:
  - Outside a collection: grouped work list under the active genre.
  - Inside a collection: show a "← राग गौड़ी के सभी पद" back link and the collection's composition list.
- Replace horizontal-only genre tabs with a **vertical/dropdown section selector** or accordion showing counts; keep scrollable chips only as a secondary quick filter if useful.
- Group headings based on manifest metadata:
  - Kabir: genre → scope/canonical group; pads by raag; sakhis by ang; saloks by canonical/appendix/attribution; dohas separate supplemental group.
  - Bulleh: genre → `section` (भाग), Ravidas: genre; Mirabai: `part`; Saami: 18 chapters (already grouped, add counts).
- **Pagination / incremental rendering**: show 25–50 items per batch with "और दिखाएं" and a number jump box for large lists; never render 563 items at once.
- Debounced search; result count; empty state; color-coded active item; bookmark star inline.
- Mobile: full-height drawer/sheet with sticky genre selector and search; close button, backdrop, focus trap, Escape.
- Desktop: sidebar collapsible so readers can maximize reading width; state remembered.

### 4.4 Collection work page (TOC)
For works with `compositions.length > 1` (Kabir raag/ang/Pad-Parishisht works, Saami chapters, future collections):
- Header: breadcrumb, work title (e.g. राग गौड़ी), meta (raag, 152 pads, 971 lines, source/scope), actions (bookmark, copy link, "पहला पद पढ़ें", optional "सभी पढ़ें").
- **Composition list/table of contents**: cards or rows with `#`, title (e.g. गौड़ी 12), first line, line count, notes/variants badges; search/filter within collection; maybe jump-to-number; paginate long collections (25–50 per batch) or render lightweight rows.
- Clicking a row opens the composition reader route. Prev/next from within reader moves across compositions in the same work.
- Optional "Read all" view for users who want continuous reading, with sticky mini-TOC/jump and collapsed gloss/translation; not the default.
- For single-composition works, skip this page and open the reader directly (current behavior).

### 4.5 Composition reader
- Header: breadcrumb `महाकोश / संत कबीर / पद / राग गौड़ी / गौड़ी 12`; title; meta badges (genre, raag/ang, number, attribution, scope); notes/variants count.
- **Sticky reader toolbar** (desktop and mobile):
  - view tabs: सम्पूर्ण / केवल मूल पाठ / पदच्छेद-शब्दार्थ / काव्यानुवाद-भावार्थ (persist last choice);
  - font A−/A+, theme, bookmark, copy, copy deep link;
  - TOC dropdown/jump to section.
- **Section navigation**: sticky/secondary nav for मूल पाठ, शब्दार्थ, काव्यानुवाद, भावार्थ with scroll-spy; collapsible sections; notes and variants in collapsible `<details>` instead of inline walls; optional "compact reading" toggle that hides glosses while reading.
- Line/verse presentation: keep clickable word popover; add anchor per stanza/line group if useful; long works (e.g. Ramaini 127 lines) get section jump and "compact" default hint.
- Bottom navigation: prev/next **composition within work** and prev/next **work**; back to collection TOC; back to hub; back-to-top; mobile sticky bottom bar with TOC / prev / next.
- Persist reading preferences, last viewed composition, scroll position per route; browser back restores list/filter/search state (URL-driven).

### 4.6 Search
- Dedicated search results page with query, total count, filters (poet, genre, work, scope), highlighted snippets, pagination/load-more.
- Two-layer search:
  1. Instant metadata search from manifests (titles, first lines, themes, numbers) — available without loading full index.
  2. Full-text search across original lines, glosses, translations, commentary — from generated per-poet search index loaded on demand.
- Header/hub search both route to the same full results page; poet workspace search can default to "this poet" with an "all poets" toggle.
- Debounce input (~200–250ms), keep keyboard `/` shortcut, Escape clears/closes; URL reflects query/filters for sharing and back-forward.
- Empty state with suggested queries (e.g. बेगमपुरा, साखी, माया); loading state while index fetches; graceful error retry.

### 4.7 Bookmarks, recent, and reading convenience
- Dedicated `#/bookmarks` page across poets, grouped by poet/genre, with remove/open actions.
- "Continue reading" / recently viewed works/compositions stored in localStorage; shown on home and poet landing.
- Saved reading preferences (theme already exists; add view mode, font scale, sidebar state).
- Copy button includes current work/composition link; optional "share" via clipboard.

### 4.8 Stotram pages
- Adopt the same shared header/footer/theme tokens and "← महाकोश" navigation; make cross-links between the 3 stotras consistent.
- Register them in a unified library catalog so they appear as a "Stotras" collection on the hub and (phase 6) in global search results.
- Keep their existing section filters, word popovers, print and search; add sticky TOC/jump if not already present.

---

## 5. Data, performance, and generator plan

### 5.1 Loading model
- **Never eagerly load all poet data.** Generalize the existing Saami lazy pattern:
  - Hub loads only shell + compact manifests/catalog + app code.
  - Selecting a poet loads that poet's manifest and only the requested work/composition data.
- **Chunk data further** for large corpora:
  - Generate per-work (or per-genre, with collection splitting) JSON chunks and `data_url` entries in generated manifests; load on demand.
  - Kabir is easiest because canonical data already has `compositions` with per-composition lines/glosses/translations; generate composition metadata/TOC into the navigation manifest and per-work/composition data chunks in `publish_web_stage` (or a new staged site-data stage).
  - Other poets: build site chunks from their existing published data outputs in a generator stage; do not hand-edit generated files.
- Keep legacy `*_data.js` / canonical artifacts intact for parity checks/tests; the app stops loading the 30 MB aggregate scripts.

### 5.2 Offline search index
- New generator stage builds per-poet search index files (e.g. `data/search/<poet>.json`) from canonical/published data: normalized title, first line, theme, all lines, glosses, translations, composition/work references.
- Normalization must mirror app search folding (lowercase, implosive folding, nukta/chandrabindu handling) consistently; store display snippets and source pointers.
- Load index on first search/full-text request; cache in memory; result rendering paginated.
- Verification: coverage checks against manifests (every work/composition searchable; counts match), no missing content.

### 5.3 Rendering performance
- Paginate/virtualize sidebar and collection TOC lists (25–50 per batch); render only the active composition (no 971-line DOM).
- Debounce search input; memoize word index across views; avoid re-rendering full lists on every keystroke.
- Lazy-load stotram search indexes if included.
- Add cache-busting query/hash versions on CSS/JS/data (e.g. `?v=<build hash>`) or rely on filenames; document.
- Mobile targets: hub usable on 360px width; no hidden essential controls; sidebar full-screen drawer; 44px touch targets; reader toolbar stays reachable.

### 5.4 Generator-first discipline and verification gates
- Site-facing artifacts (library catalog, enriched navigation manifests, work/composition chunks, search index, build version metadata) are produced by scripts in `scripts/` from canonical/published sources; never hand-edit generated files.
- Kabir canonical pipeline remains unchanged as source of truth; extend the publish stage (or add a separate site-data stage) and its `--check` gates.
- Add/extend Python checks:
  - counts unchanged: Kabir 563 works / 1,746 compositions / 7,752 lines / 209 notes / 141 variants; site audit 1,692; archive 1,674;
  - every work/composition represented in navigation manifest and search index; route coverage (existing + new) has no dead entries;
  - generated chunk contents equal source data (no lost fields/glosses/translations/notes/variants);
  - existing full canonical test suite remains green;
  - JSON/JS/Markdown parity untouched.
- No browser/Node test runtime is assumed locally; UI changes are verified via Python/static checks plus manual desktop/mobile checks (and live GitHub Pages review).

---

## 6. "Best elements for better site management"

1. **Single generated library catalog** (`site catalog`) aggregating poets, sections, genres, works, counts, URLs, scope flags, and stotras — drives hub cards, navigation, search scope, and tests from one source.
2. **Generated navigation metadata**: work/composition TOC summaries (id/title/first line/line count/notes/variants/raag/ang/part/section) in manifests so browsing does not require loading full verse data.
3. **Consistent design system/shell**: one header/footer/breadcrumb/theme token set shared by SPA and stotrams; reusable components for cards, tabs, directory, reader toolbar, empty states.
4. **URL-driven state**: routes/query params for composition, search, filters, combined with localStorage for preferences/bookmarks/recent. Shareable, bookmarkable, back/forward-safe.
5. **Reader ergonomics**: breadcrumbs, section nav/scroll-spy, collapsible notes/variants, compact mode, prev/next at both composition and work level, copy link, persistent font/view settings.
6. **Search as a first-class page**: full-text index, filters, highlighted snippets, query in URL, suggested queries.
7. **Scalable lists**: grouping + pagination/load-more + jump-to-number, debounced search, mobile bottom bar/drawer.
8. **Content scope clarity**: clearly distinguish canonical core vs supplemental (salok appendix, popular dohas, attributions, Pad-Parishisht) in labels/cards without changing counts.
9. **Build governance**: deterministic build, generated chunks/indexes, cache versioning, data-parity and route-coverage gates, regression tests, README command updates.
10. **Accessibility & resilience**: skip link, focus management for drawer/popover, ARIA labels/live regions, reduced-motion, loading/error/retry states, print-friendly reader.

---

## 7. Phased implementation roadmap

### Phase 0 — Audit, baseline, and frozen decisions
- Measure current initial payload, DOM node counts on worst pages (`pad-6`, `sakhi-13`, Saami largest chapter), and mobile layout.
- Finalize route map/aliases, taxonomy fields per poet, and acceptance checklist.
- Confirm canonical counts/hashes baseline (should remain untouched).
- Deliverable: this plan updated with agreed decisions + measurements.

### Phase 1 — Shared shell, catalog, routes, and fast first load
- Create generated site catalog + enriched navigation manifests and chunk URLs; add generator/verification scripts.
- Stop eager-loading 5 full poet data files in `index.html`; implement per-poet/per-work lazy loading.
- Introduce route-driven app state and new routes (`#/search`, `#/bookmarks`, `#/recent`, `#/<poet>/<genre>/`, composition path) while preserving legacy routes.
- Restructure hub (compact hero, continue-reading row, compact cards, unified stotram section) and shared header/breadcrumb/footer; add cache-busting.
- Deliverable: fast hub + working new routes, all old links valid.

### Phase 2 — Poet landing and scalable navigation
- Rework poet landing overview + genre cards with counts/subgroups.
- Replace flat sidebar with context-sensitive grouped directory, section selector, pagination/load-more, number jump, debounced search, collection children view; collapsible desktop sidebar and full-screen mobile drawer.
- Add breadcrumbs and reader/list state restoration.
- Deliverable: Kabir, Bulleh, Ravidas, Farid, Meerabai, Saami browsable without long flat lists; mobile drawer usable.

### Phase 3 — Collection TOC + composition reader (fix scroll walls)
- Add collection work page/TOC for multi-composition works; composition route and data rendering from `compositions`/chunks.
- Reader redesign: sticky toolbar, section nav/scroll-spy, collapsible sections/notes/variants, compact mode, composition + work prev/next, back to TOC, mobile bottom bar, deep-link copy, persistent prefs, line anchors, reading progress.
- Handle Saami sloka cards as compositions or paginated sloka list consistently where sensible; Kabir raag/ang works fully composition-based.
- Deliverable: `pad-6` no longer renders 152 pads/971 lines on one page; every Kabir composition has a stable URL; long Sakhi ang/Saami chapter navigable.

### Phase 4 — Search, bookmarks, recent, and stotram integration
- Build offline full-text search indexes via generator; implement `/search` results page with filters, snippets, highlighting, pagination, URL state; hook header/hub/poet search.
- Implement cross-poet bookmarks page and continue-reading/recent surfaces; persist preferences.
- Unify 3 stotram pages shell/navigation and add to catalog/library navigation; add to search if index permits.
- Deliverable: search finds words in lines/glosses/translations; bookmarks/recent work across poets; stotrams feel part of one site.

### Phase 5 — Polish, accessibility, verification, final acceptance
- Responsive/a11y pass (focus trap, keyboard shortcuts, skip link, contrast, reduced motion, touch targets), loading/error/retry, print styles.
- Performance pass: list pagination, debounce, chunk prefetch policy, payload budgets; verify no regressions.
- Extend Python verification gates/tests, update README commands, rerun full canonical suite and audits (counts unchanged), final manual desktop/mobile review.
- Deliverable: final checkpoint/acceptance; no content/data changes; all gates pass.

(Phases 1–5 can be delivered sequentially with user checkpoints; Kabir should be the first pilot corpus in Phases 1–3 because it has the hardest cases, then the same components apply to the other poets.)

---

## 8. Acceptance criteria

- Hub → any poet → any genre → any work/collection → any composition is reachable with clear navigation; breadcrumbs show location.
- Kabir: all **563 works** and **1,746 compositions** reachable; e.g. Gauri's 152 pads open individually (`#/sant-kabir/pad-6/12`), not as a single 971-line page.
- Saami: all 18 chapters navigable; 100+ sloka chapters do not render one giant unpaginated wall; sloka anchors/deep links work.
- Bulleh, Ravidas, Farid, Meerabai: grouped lists and reader work with the same shell; long genres (e.g. 160 kafis, 418 padas) paginated/filterable.
- All legacy routes still resolve (no broken shared URLs).
- Initial hub load does not fetch full poet data corpora; initial payload budget agreed in Phase 0 and met; open work loads only needed chunk.
- Search covers titles/first lines/themes and full text (lines/glosses/translations) with a dedicated results page, filters, and shareable URL.
- Bookmarks/continue reading work across poets and survive reloads.
- Existing content untouched: canonical counts/hashes, translations/notes/variants, Markdown/JSON parity; existing 320 canonical tests + whole-site audits/archive verifier pass.
- Mobile (360–430px), tablet, desktop: drawer/list/reader usable without horizontal-only hidden controls; touch targets/accessibility checks pass.
- All generated artifacts reproducible with zero diff on rerun.

---

## 9. Decisions log (resolved)

All eight questions were answered on 2026-12-31; see **Confirmed decisions** at the top of this document. No open decisions remain for Phase 1. Future phases may surface smaller implementation choices, which will be resolved with the recommended option and recorded in the phase report.

---

## 10. Phase 1 implementation record

**Completed:** 2026-12-31  
**Next phase:** Phase 2 — poet landing and scalable navigation (pending user go-ahead)

### Generated site data layer
- Added `scripts/site/build_site_data.py` + `scripts/site/__init__.py`, generating deterministic artifacts under `data/site/` from the published manifests/data (source corpus files untouched):
  - `data/site/catalog.js` (26,986 bytes): 6 poets, 36 genres, 3 stotras, future-poet cards, counts, manifest URLs with version hashes.
  - `data/site/poets/<poet>/manifest.json` (6 enriched arrays): counts, genre labels, versioned `chunk` URLs, `chunk_type`, and composition TOC metadata for Kabir (74 collections) and Saami (18 chapters).
  - `data/site/poets/<poet>/works/<uid>.json`: 1,674 per-work JSON chunks; Saami continues using existing chapter JS chunks with version query strings.
  - `data/site/site_report.json` (deterministic build/parity report).
- Added `scripts/site/verify_site_structure.py`: validates deterministic data, catalog/manifest/chunk parity, all 3,495 Kabir/Saami collection TOC entries resolve to the expected composition/sloka and line count, and checks shell/route/CSS wiring.
- Frozen counts preserved: 1,692 site works, 5,095 compositions, 27,238 lines; Kabir 563 works / 1,746 compositions / 7,752 lines.

### Shell, routes, and reader behavior
- `index.html`: removed all eager aggregate poet data scripts; now loads only `data/site/catalog.js` and `assets/js/app.js` (cache-busted CSS/JS), with compact hub hero, global search entry, quick links, continue-reading row, catalog-rendered poet cards/stotras/future grid, shared breadcrumb nav, and `#library-page-view`.
- `assets/js/app.js`: catalog-driven poet setup; lazy manifest JSON fetch and per-work chunk loading (JSON fetch or Saami JS script); route parser and views for:
  - `#/`, `#/search?q=&poet=&genre=`, `#/bookmarks`, `#/recent`
  - `#/<poet>/` landing with genre cards
  - `#/<poet>/<genre>/` genre browse (paginated 60 at a time)
  - `#/<poet>/<genre>-<id>` reader or collection TOC, `?view=all` read-all, and `#/<poet>/<genre>-<id>/<index>` composition reader (Kabir `compositions`, Saami `sloka_cards`)
  - Legacy hash routes (`#kafi-*`, `#dohre-*`, `#baranmah-*`, `#athwara-*`, `#gandhan-*`, `#siharfi-*`, `#shabad-*`, `#pada-*`, `#padaavali-*`, `#doha-*`, `#dohe-*`, `#salok-*`) redirect into the new poet routes.
- Composition routing selects by 1-based TOC position (array index), not source `order`/`sloka_num`, because 1,070 Kabir TOC entries and 561 Saami entries have non-contiguous source numbers (`pad_parishisht`, continuing Sakhi angs, omitted Saami sloka numbers). Verified with `pad-18/3` → `पद परिशिष्ट 7` and Saami `visasi-2/9` → `श्लोक 18`.
- Breadcrumbs cover poet / genre / collection / composition; read-all breadcrumb is labelled `(सम्पूर्ण संग्रह)` without duplicating the work title.
- Metadata search results page (shareable URL with poet/genre filters, escaped snippets/highlighting, pagination) ships in Phase 1; cross-poet bookmarks page, localStorage recent reading/continue-reading, and genre pages are live. Full-text search (lines/glosses/translations) remains Phase 4.
- `assets/css/style.css`: appended Phase 1 styles for compact hub, continue reading, breadcrumb, browse/TOC views, search/bookmarks/recent pages, collection tags, and responsive breakpoints, preserving existing dark/gold tokens and theme classes.
- Initial hub local shell payload is ~289 KB raw (index + CSS + JS + catalog) versus ~29.7 MB of eager aggregate poet data previously loaded. No manifest or work chunk is fetched on the hub.

### Verification evidence
- `python3 scripts/site/build_site_data.py --check` → `Site data check: PASS (1692 works, 5095 compositions, 27238 lines, 1682 files)`.
- `python3 scripts/site/verify_site_structure.py` → `Site structure check: PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)`.
- `node --check assets/js/app.js` → syntax OK; `git diff --check` → clean.
- Ad-hoc Node mock route harness (107 assertions, no browser runtime in env): all 6 poet landings + all 36 genre browse pages, single works across all 6 poets, Kabir `pad-6/12`, `pad-18/3`, `pad-6?view=all` (971 lines), Saami `maya-1/5`, `visasi-2/9`, composition next/prev, search/empty/XSS/filter cases, cross-poet bookmarks, recent + hub continue-reading, and 13 legacy redirects all passed.
- `python3 scripts/audit_all_translations.py --summary` → `PASS (6 passed, 0 failed)`, 1,692/1,692 canonical works.
- `python3 -m unittest discover -s scripts/kabir/canonical/tests -p 'test_*.py'` → `Ran 320 tests in 498.195s — OK`; migration map `PASS --check` (562 legacy works; 8,333 targets; 7,218 mapped content; 574 raw-only).
- Canonical corpus files unchanged; `data/site/` generated artifacts reproduce byte-for-byte under `--check`.

### Deferred to later phases (as planned)
- Phase 2: grouped/paginated/debounced sidebar directory, collapsible desktop sidebar, refined poet landing, reader state restoration.
- Phase 3: full composition reader/TOC polish (sticky toolbar, section nav, collapsible notes/variants, anchors), and Saami sloka-list pagination.
- Phase 4: full-text search index/results with line/gloss/translation snippets; unified stotram shell + search integration.
- Phase 5: accessibility/performance/print polish and final verification gates.

---

## 11. Phase 2 implementation record

**Completed:** 2026-12-31  
**Next phase:** Phase 3 — collection TOC + composition reader (pending user go-ahead)

### Generated directory metadata
- Extended `scripts/site/build_site_data.py` (and regenerated `data/site/` deterministically, without touching corpus or legacy `*_data.js`/Markdown):
  - Manifest entries now include `group_id`, `group_label`, `group_order`, plus optional `scope_label` and `attribution_label` for labeling.
  - Catalog poet entries include a generated `directory` object: per-genre counts/line counts/description and ordered groups, `landing_groups` (Saami part 1/2/other = 10/7/1 chapters), `scope_groups`, `attributions`, `supplemental_work_count`, `start_reading`, and 4 `featured` refs.
  - `site_report.json` records per-poet `directory_groups` and `landing_featured` parity fields.
  - Verified metadata: all 6 poets have 4 featured refs and a start-reading ref; Kabir scopes = canonical core 476 / parishisht 1 / SGGS appendix 2 / popular supplemental 84, `supplemental_work_count` = 87, attributions = Nama 2 + Guru Amar Das 1 + Ravidas 1; all 36 genres expose ordered subgroup metadata.
- Extended `scripts/site/verify_site_structure.py` to validate directory metadata against manifests (group order/counts, scope/attribution counts, landing-group coverage and Saami 10/7/1 layout, start/featured references and uniqueness, report parity, frozen Kabir metadata), plus required Phase 2 HTML hooks, JS symbols/preference keys, and CSS hooks.
- Added `data/site/` outputs remain deterministic and pass `build_site_data.py --check` byte-for-byte.

### Poet landing
- `showPoetWelcome` now renders a 4-stat row (works, compositions, lines, genres), poet-filtered continue-reading cards (hidden when no local history), genre cards with work/composition/line counts and subgroup chips, Saami part-grouped landing blocks, a scope/attribution notice (including Kabir's 476 core works, 87 supplemental works, and attribution chips), 4 featured cards, and a start-reading CTA; fallback path remains for legacy `meta.genres`.
- Landing filter/query state is URL-shareable via `?genre=&q=` and restored on route entry; selecting a genre/search on a landing updates the URL with `history.replaceState`.

### Sidebar directory and navigation
- Replaced flat horizontal tabs with a vertical genre/section `<select>` containing all works + per-genre counts + bookmarks count; list renders generated group headings when a genre is active and genre headings for all/bookmarks views.
- Incremental 30-item batches with remaining-count "और दिखाएं" button; number jump expands to include the target, highlights/scrolls/focuses it, and toasts; debounced 200 ms sidebar search with clear button, result counts, empty states, and inline bookmark stars.
- Collection context shows back link to genre, collection title, 30-item child composition list with load-more, auto-expands to the active composition, highlights the active child, and shows current composition/TOC links in the context bar.
- Per-poet sidebar state (`mystic_sidebar_state`): works filter/query/limit/scroll and per-collection limit/scroll persist and restore across navigation/poets.
- Desktop sidebar collapses via in-sidebar button or header toggle (`.sidebar-collapsed` + `.collapsed`), persists in `mystic_sidebar_collapsed`, and moves focus to the header toggle when collapsing from inside.
- Mobile ≤850px uses a full-screen drawer (`mobile-open`) with backdrop, body scroll lock, `role="dialog"`/`aria-modal`, Tab/Shift+Tab focus trap, Escape/close-button closing, focus restoration, ARIA state updates, and auto-close on resize to desktop.
- Persisted reading preferences: `mystic_view_mode`, `mystic_font_scale`, `mystic_sidebar_collapsed`, with boot-time rehydration and synced view tabs.

### Verification evidence
- `python3 scripts/site/build_site_data.py --check` → `Site data check: PASS (1692 works, 5095 compositions, 27238 lines, 1682 files)`.
- `python3 scripts/site/verify_site_structure.py` → `Site structure check: PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)`.
- `node --check assets/js/app.js` → syntax OK; CSS braces balanced (911/911); `git diff --check` → clean.
- Local Node mock-DOM route harness (`/tmp/opencode/test_all.js`, no browser runtime in env): extended from 107 to **241 assertions**, all passing. Phase 2 coverage includes all 6 landings/stats/scope/featured/start links, Saami 10/7/1 groups, directory option counts, grouped list/load-more/jump highlight/toast, debounced search/clear/URL sync, landing `?genre=&q=` restoration, bookmark star updates, collection context/children/active auto-expand/load-more, collection jump navigation, saved works/collection state restore, desktop collapse persistence/focus/header toggle, mobile drawer open/aria/focus-trap/Escape/close/resize-close, font scale/view mode persistence, and fresh-boot preference rehydration.
- `python3 scripts/audit_all_translations.py --summary` → `PASS (6 passed, 0 failed)`, 1,692/1,692 canonical works; Kabir 563 works / 7,752 lines unchanged.
- Changed files: `assets/js/app.js`, `assets/css/style.css`, `index.html`, generated `data/site/`, `scripts/site/`, `docs/SITE_STRUCTURE_PLAN.md`. No corpus, `*_data.js`, JSON content, or Markdown content files modified; no commits/pushes made.

### Deferred to later phases (as planned)
- Phase 3: full composition reader/TOC polish (sticky toolbar, section nav/scroll-spy, collapsible notes/variants, anchors, prev/next, mobile bottom bar), and Saami sloka-list pagination.
- Phase 4: full-text search index/results with line/gloss/translation snippets and filters; cross-poet stotram shell/search integration.
- Phase 5: accessibility/performance/print polish and final verification gates.

---

## 12. Phase 3 implementation record

**Completed:** 2026-12-31  
**Next phase:** Phase 4 — search, bookmarks, recent, and stotram integration

### Collection TOC
- `showCollectionToc` now renders a sticky `.toc-toolbar` containing the collection search input and a composition-number jump form (`#toc-jump-form`), plus collection copy-link (`#toc-copy-link-btn`) and bookmark toggle (`#toc-bookmark-btn`) actions in the header.
- TOC rows expose `data-toc-index`, HTML-escaped titles/first lines, per-row note/variant count badges (`.toc-note-badge`, `.toc-variant-badge`), and retain incremental 60-row load-more and debounced/filterable search.
- Composition jump accepts numbers `1..N`, maps via TOC position/index, resets the input, and toasts on out-of-range input; works for Kabir/Saami/other collections alike.
- Saami chapters use the same TOC shell/jump/pagination and make each sloka card addressable as a composition with 1-based TOC position routing, card title/line metadata, and deep-linked reader sections.

### Composition reader
- Reader header now surfaces scope, attribution (work manifest or composition `attribution`), note-count, and variant-count badges. `buildCompositionRecord` preserves composition-level `notes`/`variants`/`attribution` data.
- Sticky `#reader-toolbar` sits outside the header card and includes the four existing view-mode tabs, font A-/A+, compact-mode toggle, theme toggle, copy-composition and copy-deep-link buttons, bookmark toggle, section nav buttons, and a section `<select>` jump control.
- Added section wrappers/head controls with collapse buttons for original text, gloss, and translations; collapsed state persists in `mystic_collapsed_sections` and rehydrates on boot/next render. Compact mode hides gloss/word-hint blocks, compresses cards, persists in `mystic_compact_mode`, and syncs `aria-pressed`/active styles.
- Notes and variants render in dedicated hidden-unless-present cards (`#section-notes`, `#section-variants`) using collapsible `<details>` items (`.reader-extra-details`), with kind/related/source metadata and line breaks preserved. They hide in narrow view modes and reappear in "all".
- Original text lines now carry stable `id="line-N"`/`data-line-number` anchors and a `.line-anchor-btn`; `focusReaderLine` highlights/scolls to the target, clears section collapse or view-mode hiding if needed, and can update the URL. Verse/sloka cards also expose `data-reader-line` metadata.
- Composition deep links support `?line=N`, copy-link includes the active line or composition route, and scroll-spy updates the active section nav on scroll. Reading progress bar (`#reader-progress`) updates width/`aria-valuenow`; per-route scroll positions persist in `mystic_reader_scroll` and restore on revisit.
- Bottom nav now distinguishes composition prev/next, back-to-collection (`#nav-back-toc-btn`), return-to-hub, and work-level prev/next (`#reader-work-nav`); mobile ≤850px gets a fixed bottom bar (`#reader-mobile-bar`) with TOC/prev/next controls. Existing view-tab `.onclick` compatibility is preserved via shared event binding.
- Navigation resets reader chrome (progress/highlight/body state) when leaving the reader; init rehydrates compact/collapsed preferences.

### Verification evidence
- `python3 scripts/site/build_site_data.py --check` → `Site data check: PASS (1692 works, 5095 compositions, 27238 lines, 1682 files)`.
- `python3 scripts/site/verify_site_structure.py` → `Site structure check: PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)`; extended with Phase 3 required HTML hooks, JS symbols/preference keys, and CSS hooks.
- `node --check assets/js/app.js` → syntax OK; CSS braces balanced (1026/1026); `git diff --check` → clean.
- Local Node mock-DOM route harness (`/tmp/opencode/test_all.js`, no browser runtime in env): extended from 241 to **302 assertions**, all passing. Phase 3 coverage includes composition chrome/back-to-TOC/work nav/mobile prev-next, line anchors and deep-link highlight/copy-link hash, TOC toolbar/jump validation/bookmark/copy/search/pagination badges, Kabir sakhi-16 notes/variants rendering and view-mode toggles, section collapse persistence, section nav/select, compact-mode persistence/toggle, deep-link `?line=` routing, reading progress/scroll-spy/scroll persistence/restore, fresh-boot compact/collapsed preference rehydration, and Saami TOC jump/sloka card metadata/scope badge consistency.
- `python3 scripts/audit_all_translations.py --summary` → `PASS (6 passed, 0 failed)`, 1,692/1,692 canonical works; Kabir 563 works / 7,752 lines unchanged.
- Changed files: `assets/js/app.js`, `assets/css/style.css`, `index.html`, `scripts/site/verify_site_structure.py`, `docs/SITE_STRUCTURE_PLAN.md`; generated `data/site/` remains deterministic. No corpus, `*_data.js`, JSON content, or Markdown content files modified; no commits/pushes made.

### Deferred to later phases (as planned)
- Phase 4: full-text search index/results with line/gloss/translation snippets and filters; cross-poet bookmarks/recent pages; unify 3 stotram page shells and catalog/search integration.
- Phase 5: accessibility/performance/print polish and final verification gates.

---

## 13. Phase 4 implementation record

**Completed:** 2026-12-31  
**Next phase:** Phase 5 — accessibility/performance/print polish and final verification gates (pending user go-ahead)

### Generated full-text search indexes
- Extended `scripts/site/build_site_data.py` to generate deterministic offline search indexes under `data/site/search/`: six per-poet JSON indexes (`bulleh-shah.json`, `sant-ravidas.json`, `sheikh-farid.json`, `meerabai.json`, `sant-kabir.json`, `saami.json`) plus `stotras.json` (7 files; 24,814,955 bytes total).
- Index fields: `original`, `gloss`, `translation`, `commentary`, with schema version and scope metadata (`all`, `original`, `gloss`, `translation`, `commentary`). Entries cover all **5,095** poet compositions plus **84** stotram verses (**5,179** total): Kabir 1,746 composition entries, Saami 2,238 sloka entries, Bulleh 351, Ravidas 208, Farid 134, Meerabai 418, stotras 33+8+43.
- Extraction preserves source text and excludes structural blank/heading markers; fields are deduplicated within each work/composition while retaining all translations, commentary, notes and variants. Kabir maps one entry per composition; Saami maps one entry per sloka card via `line_indices`; stotram entries are parsed from the standalone HTML `.bg-verse-card` articles (Devanagari/IAST, meanings, theme, section, anchor URL).
- `data/site/catalog.js` now carries versioned, cache-busted `search` metadata (scopes, per-poet URLs/versions/entries/works, stotras URL/entries); `site_report.json` records search counts/hashes/bytes and adds `search_indexes_cover_manifests` / `stotra_search_indexes_cover_pages` checks. Canonical counts and corpus files are untouched.

### Full-text search, bookmarks, and recent
- `assets/js/app.js` loads poet/stotra indexes on demand with in-memory caching and versioned URLs; `#/search` now merges metadata and full-text matches with AND-term matching, fold-insensitive search (`foldSearchText`), ranking, deduplication of work-level metadata hits for collections, source-field badges, highlighted snippets (`<mark>`), and total counts.
- Search filters and URL state support `q`, `poet` (including `stotras`), `genre`, `work`, and `scope`; the same state drives the search page form and reload/share links. Full-text scopes filter full-text fields only while metadata remains searchable. Result rows show poet/work/composition/stotra badges and deep links (`#/<poet>/.../<comp>` or `<stotra>.html#<anchor>`).
- Results paginate in 50-row batches with an `#search-load-more` control showing remaining count; broad queries tested from 50 → 100 rendered cards. Empty states, retry/error handling, and escaped XSS query/result output are preserved.
- Header search (global or poet-filtered when inside a poet workspace), hub search, and a new poet landing `#welcome-search-btn` CTA all route into the unified full-text search page; search placeholders reflect full-text scope. Cross-poet bookmarks page (grouped by poet, remove action), recent page with clear, hub/poet continue-reading surfaces, and localStorage persistence remain live and verified.

### Unified stotram integration
- All three standalone stotram pages (`bhaj-govindam.html`, `shuddhosi-buddhosi.html`, `hanuman-chalisa.html`) now share a unified masthead/subnav (`bg-stotra-subnav`) linking Mahakosh home, global search, and all three stotras with active/`aria-current` state; each has cyclic prev/home/next bottom navigation and footer links to library/search/bookmarks/recent/stotras and all six poets.
- Added a sticky compact jump TOC (`.bg-jump-card`, sticky top offset, scrollable wrapped grid), enlarged scroll margins, mobile sizing, and print hiding for the subnav. Existing section filters, word popovers, copy/print/search/theme scripts and verse content are preserved unchanged.
- Hub catalog already renders all three stotra cards; stotra pages and footer navigation now cross-link all three, and stotram entries are searchable from `#/search` with links to their verse anchors.

### Verification evidence
- `python3 scripts/site/build_site_data.py --check` → `Site data check: PASS (1692 works, 5095 compositions, 27238 lines, 1689 files)` (7 new search index files).
- `python3 scripts/site/verify_site_structure.py` → `Site structure check: PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)`; extended to validate per-poet/stotra search metadata, file hashes/versions, index entry coverage and composition indices, report parity, stotra shell/nav/sticky/print hooks, Phase 4 app symbols, and CSS hooks.
- `node --check assets/js/app.js` → syntax OK; CSS braces balanced (`style.css` 1031/1031, `bhaj-govindam.css` 105/105); `git diff --check` → clean.
- Local Node mock-DOM route harness (`/tmp/opencode/test_all.js`, no browser runtime in env): extended from 302 to **343 assertions**, all passing. Phase 4 coverage includes original/gloss/translation/commentary full-text scopes, scope exclusion, work filter, load-more 50→100, stotra verse/translation search and stotra-only filter, search form URL state, header/hub/poet search hooks, and static stotram shell/nav/sticky/print checks for all 3 pages.
- `python3 scripts/audit_all_translations.py --summary` → `PASS (6 passed, 0 failed)`, 1,692/1,692 canonical works; Kabir 563 works / 7,752 lines unchanged.
- Changed files: `assets/js/app.js`, `assets/css/style.css`, `assets/css/bhaj-govindam.css`, `index.html`, `bhaj-govindam.html`, `shuddhosi-buddhosi.html`, `hanuman-chalisa.html`, `scripts/site/build_site_data.py`, `scripts/site/verify_site_structure.py`, generated `data/site/`, `docs/SITE_STRUCTURE_PLAN.md`. No corpus, `*_data.js`, JSON content, or Markdown content files modified; no commits/pushes made.

### Deferred to Phase 5 (as planned)
- Accessibility/performance/print polish, loading/error/retry refinements, payload/list-pagination review, README command updates, final canonical/audit gates, and manual desktop/mobile review.

---

## 14. Phase 5 implementation record

**Completed:** 2027-01-01  
**Status:** Final phase implemented; all automated gates pass; awaiting user review before commit/push

### Accessibility and keyboard navigation
- Added a visible-on-focus skip link (`#main-content` / `#bg-main`) on `index.html` and all three stotram pages.
- Converted the SPA to a single `<main id="main-content" class="site-main" tabindex="-1">` landmark wrapping hub/workspace/library views; replaced the nested reader `<main class="main-reader">` with a `<div>`. Stotra `#bg-main` also receives `tabindex="-1"`.
- Added a header keyboard-shortcuts button (`#shortcuts-help-btn`, `aria-haspopup="dialog"`, `aria-controls`, `aria-expanded`) and a static accessible shortcuts dialog (`#shortcuts-dialog`, `role="dialog"`, `aria-modal="true"`) on all four pages. `?` opens help, `Ctrl/Cmd+K` and `/` focus the appropriate search input, `Esc` closes; dialogs trap Tab, restore focus to the trigger, and close on backdrop click. Shortcuts ignore editable targets.
- SPA view-mode tabs now use `role="tablist"` / `role="tab"` / `aria-selected` with roving `tabindex` and ArrowLeft/ArrowRight/Home/End activation; stotra view tabs retain `aria-pressed`.
- Word popovers on all pages declare `aria-modal="true"`, move focus to `#wp-close` on open, trap Tab, close on Escape, and restore focus to the originating word.
- Added shared focus helpers (`prefersReducedMotion`, `smoothBehavior`, `focusElement`, `getFocusable`, `trapFocus`, `isEditableTarget`) and replaced programmatic smooth scrolling with reduced-motion-aware behavior in SPA and stotra scripts.
- Raised faint-text contrast tokens (`#8b9bb4` dark, `#6b6255` light) and added `:focus-visible`/touch-target polish.

### Loading, error, and retry states
- Added accessible loading shells (`role="status"`, `aria-live`, `aria-busy="true"`, spinner) for the sidebar list, search page, and bookmarks shell; preserved existing loading text.
- Route error cards now expose `role="alert"` / `aria-live="assertive"` and move focus to the retry button.
- Search page now loads only what the current query/filters need:
  - no criteria → no manifest/index fetches;
  - query search → manifests + search indexes only for the requested poet(s) (or all six when unfiltered; none for `poet=stotras`), plus the stotra index only for stotras/unfiltered non-genre searches;
  - metadata-only filters → selected poet manifest, all manifests when unfiltered, and catalog-only for `poet=stotras`.
- TOC search is debounced (200 ms) with immediate filtering when cleared and stale-timer guards.

### Print, touch, and reduced motion
- Replaced the minimal print rule with comprehensive SPA print styling: hides chrome/controls/popovers/dialogs, flattens view containers, removes backgrounds/shadows, prints cards with page-break protection, and keeps original/gloss/translation text black on white.
- Extended stotra print styles to hide skip link, shortcuts dialog, controls, word hints, and popovers while keeping verse text printable.
- Added coarse-pointer / ≤850 px touch target rules (≥44 px) across SPA and stotra controls, plus stotra reduced-motion styles.

### Performance and payload review
- List pagination, debounced sidebar/TOC search, on-demand manifest/chunk/index fetching, and cache-busted asset versions (`?v=20261231-site4`) remain in place. No corpus files are eager-loaded from `index.html`.
- Measured pre-commit payloads: `index.html` 34,338 B (gzip 8,118), `style.css` 154,598 B (gzip 23,489), `bhaj-govindam.css` 18,153 B (gzip 3,555), `app.js` 233,551 B (gzip 50,441), `catalog.js` 81,485 B (gzip 11,701). Generated `data/site/` remains 1,689 files / 52,606,802 B and unchanged by Phase 5.
- Note: this environment has no browser/visual runtime, so final manual desktop/mobile visual review is deferred to the user's review; responsive CSS breakpoints and interactions were verified statically and through the Node mock-DOM harness.

### Verification and docs
- Extended `scripts/site/verify_site_structure.py` with Phase 5 static checks: single `<main>`, skip links, shortcuts dialog/button ARIA, tab ARIA, popover `aria-modal`, loading/error semantics, reduced-motion/print/touch CSS, debounce and selective manifest loading, and no raw smooth scroll behavior.
- Updated `README.md` to reflect canonical site counts (1,692 works / 5,095 compositions / 27,238 lines; classical archive 1,674), Sant Saami/3 stotras, site architecture, and the site generator/verifier/audit commands.
- Extended `/tmp/opencode/test_all.js` from 343 to **441 assertions**, adding Phase 5 coverage for static shell accessibility, stotram shells/scripts, CSS hooks/contrast/braces, view-tab ARIA/keyboard, selective manifest/index loading, loading/error/retry semantics and focus, shortcuts dialog focus/backdrop/Escape, `Ctrl/Cmd+K`/`/` behavior with editable guard, word popover focus trap/restore, and reduced-motion scroll behavior; updated TOC search test for debounce.
- Gate results:
  - `python3 scripts/site/build_site_data.py --check` → `PASS (1692 works, 5095 compositions, 27238 lines, 1689 files)`.
  - `python3 scripts/site/verify_site_structure.py` → `PASS (1692 works, 5095 compositions, 27238 lines, 6 poets, 3 stotras, 3495 collection entries checked)`.
  - `node --check` on `assets/js/app.js` and all three stotra scripts → syntax OK.
  - `node /tmp/opencode/test_all.js` → `ALL CHECKS PASSED: 441`.
  - `python3 scripts/audit_all_translations.py --summary` → `RESULT: PASS (6 passed, 0 failed)` (1,692/1,692 canonical works).
  - CSS brace balance: `style.css` 1,077/1,077, `bhaj-govindam.css` 113/113.
  - `git diff --check` → clean.
- Changed files: `index.html`, `bhaj-govindam.html`, `shuddhosi-buddhosi.html`, `hanuman-chalisa.html`, `assets/css/style.css`, `assets/css/bhaj-govindam.css`, `assets/js/app.js`, `assets/js/bhaj-govindam.js`, `assets/js/shuddhosi-buddhosi.js`, `assets/js/hanuman-chalisa.js`, `scripts/site/verify_site_structure.py`, `README.md`, `docs/SITE_STRUCTURE_PLAN.md`. No corpus, `*_data.js`, JSON content, Markdown content, or generated `data/site/` files modified; no commit/push made.
