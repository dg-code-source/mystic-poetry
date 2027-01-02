# `dg-code-source` GitHub Pages & AI-Discovery Inventory (Step 0.1)

> **Probed:** `2027-01-02T05:29Z` via GitHub public API (`users/dg-code-source/repos`) and live HTTPS `HEAD`/`GET` checks.
> **Totals:** **`13` public repos** (`9` with GitHub Pages live at `HTTP 200`, `4` non-Pages repos).

---

## 1. Host Root (`https://dg-code-source.github.io/`)

| Endpoint | HTTP | Notes |
| :--- | :-: | :--- |
| `/` | `200` | Unified landing page (`dg-code-source/dg-code-source.github.io`, last pushed `2027-01-01`). |
| `/robots.txt` | `200` | Allows `Google-Extended` and `*`; currently points directly to `https://dg-code-source.github.io/mystic-poetry/sitemap.xml` (no `sitemap-index.xml` yet). |
| `/llms.txt` | `404` | Missing (planned in Step `1.3`). |
| `/catalog.json` | `404` | Missing (planned in Step `1.3`). |
| `/sitemap.xml` | `404` | Missing. |
| `/sitemap-index.xml` | `404` | Missing (planned in Step `1.2`). |
| `/.well-known/ai-catalog.json` | `404` | Missing (optional mirror in Step `1.3`). |

---

## 2. Tier 1 — Primary Archive & Content Sites (AI-Discovery + MCP Priority)

| Repo (`id`) | Live Pages URL | Last Pushed | License (GitHub) | `llms.txt` | `sitemap.xml` | `catalog.json` | `CITATION.cff` | Notes & Format |
| :--- | :--- | :---: | :---: | :-: | :-: | :-: | :-: | :--- |
| **`mystic-poetry`** | `https://dg-code-source.github.io/mystic-poetry/` | `2027-01-02` | None listed | **`200`** | **`200`** *(4 HTML only)* | `404` *(only `data/site/catalog.js`)* | `404` | **Reference repo.** 7 poets, 3 stotras, 2,023 works, 45 `.md` editions, flat + sharded JSON (`sant-namdev`). Note: add GitHub description & explicit license note. |
| **`spiritual-translations`** | `https://dg-code-source.github.io/spiritual-translations/` | `2026-12-20` | None listed | `404` | `404` | **`200`** *(root array)* | `404` | Curated EN→HI/Hinglish translations, glossaries, videos/audios (`id`, `url`, `title`, `hindi_title`, `teacher`, `book`, `words`, `status`, ...). **Existing `catalog.json` shape differs** (JSON array, not object) — record `catalog_format` in root registry! |
| **`religious-songs`** | `https://dg-code-source.github.io/religious-songs/` | `2026-12-24` | None listed | `404` | `404` | `404` | `404` | Religious Songs, Bhajans, Mantras & Gurbani Archive (`48` curated entries). |
| **`GuruNanak`** | `https://dg-code-source.github.io/GuruNanak/` | `2026-12-21` | `NOASSERTION` | `404` | `404` | `404` | `404` | Macauliffe's *The Sikh Religion, Vol. 1* (1909) linked to SGGS with phonetic Devanagari. Verify case-sensitive URL path (`/GuruNanak/`). |

---

## 3. Tier 2 — Tools / PWA GitHub Pages Sites (Optional Secondary Inclusion)

| Repo (`id`) | Live Pages URL | Last Pushed | License | Lang | `llms.txt` / `sitemap` / `catalog` | Summary |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`rabab`** | `https://dg-code-source.github.io/rabab/` | `2026-12-28` | None | JS | all `404` | Offline Android Gurbani Rabab Practice PWA |
| **`mp4tools`** | `https://dg-code-source.github.io/mp4tools/` | `2026-12-30` | None | C | all `404` | Lossless MP4 Splitter compiled to 47 KB WASM |
| **`utilities`** | `https://dg-code-source.github.io/utilities/` | `2026-12-20` | None | Python | all `404` | Small CLI utilities (incl. A6-on-A4 booklet PDF generator) |
| **`promptvault`** | `https://dg-code-source.github.io/promptvault/` | `2026-07-25` | `MIT` | JS | all `404` | No GitHub description listed |

---

## 4. Non-Pages Repos (Excluded From Pages Hub by Default)

| Repo | Last Pushed | License | Lang | Summary |
| :--- | :---: | :---: | :---: | :--- |
| `youtube-frame-ocr` | `2026-12-26` | None | Python | Extract text from video frames with OCR |
| `traning-dhamma` | `2026-08-24` | None | Python | Dataset for Dhamma training (note repo spelling `traning-dhamma`) |
| `docs` | `2026-12-18` | None | Python | No description listed |
| `PDF_Password_Removal` | `2026-03-21` | `MIT` | Python | No description listed |

---

## 5. Key Findings for Step `0.2` Review

1. **Include Tier 1 (4 archive sites) in `catalog.json` + MCP first** (`mystic-poetry`, `spiritual-translations`, `religious-songs`, `GuruNanak`); confirm whether Tier 2 (`rabab`, `mp4tools`, `utilities`, `promptvault`) should also appear in the root `llms.txt` / `catalog.json` as lightweight entries.
2. **Schema heterogeneity noted:** `spiritual-translations` already serves a root-level JSON array at `/catalog.json`, while `mystic-poetry` will serve an object at `/data/site/catalog.json` (mirroring `catalog.js`). Add a `"catalog_format"` field in root `catalog.json` so `dg-pages-mcp` parses both cleanly.
3. **Missing licenses / descriptions:** None of the Tier 1 archive repos currently declare an SPDX license in GitHub metadata (`GuruNanak` is `NOASSERTION`; `mystic-poetry` has empty description). Confirm exact license/attribution wording for root `catalog.json` and `CITATION.cff` during Step `0.2`.
4. **Root `robots.txt` already works:** Only needs `Sitemap:` upgraded from `mystic-poetry/sitemap.xml` to `sitemap-index.xml` once sibling sitemaps exist (Step `1.1–1.2`), plus explicit crawler entries if desired.
5. **Case-sensitivity reminder:** `GuruNanak` uses mixed case — preserve `/GuruNanak/` verbatim everywhere.
