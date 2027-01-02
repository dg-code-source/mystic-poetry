# GitHub-Only AI Agent, Scraper & MCP Discovery Plan (`dg-code-source.github.io`)

> **Goal:** Make `https://dg-code-source.github.io/` and every individual repository hosted under it easily discoverable, cleanly scrapeable, citable, and usable via MCP — **100% on GitHub for $0 (no external server, no VPS, no PyPI/npm account required).**
>
> **Reference repo state verified (`mystic-poetry`):** Already has [llms.txt](file:///root/code/mystic-poetry-kabir/llms.txt), [sitemap.xml](file:///root/code/mystic-poetry-kabir/sitemap.xml) (4 HTML pages only), static `.md` editions (`45`), static JSON manifests/works/search shards, `.github/workflows/deploy-pages.yml`, and `<link rel="sitemap">` + `<link rel="alternate" type="text/plain" href="llms.txt">` in [index.html](file:///root/code/mystic-poetry-kabir/index.html). Missing: pure `catalog.json`, `sitemap-content.xml`, JSON-LD, `CITATION.cff`, bulk JSONL release export, host-root registry, and MCP server package.

---

## 0. Scope Boundary (What GitHub Can vs. Cannot Do)

| In Scope — 100% GitHub ($0) | Out of Scope (Needs External Runtime) |
| :--- | :--- |
| Host-root `robots.txt`, `sitemap-index.xml`, `llms.txt`, `catalog.json` | Live 24/7 **remote** Streamable HTTP MCP endpoint (`https://.../mcp`) |
| Per-repo pure `catalog.json`, `sitemap-content.xml`, `schema.json`, `CITATION.cff`, HTML `<link>` + JSON-LD | Custom HTTP response headers (`Link:`, `X-Robots-Tag`) |
| Static `.md` & JSON/sharded endpoints over HTTPS (UTF-8, CORS `*`, no auth) | Server-side dynamic search API / POST handlers |
| Bulk RAG export (`corpus.jsonl.gz`) via **GitHub Releases** | |
| Automated regeneration, link validation & cross-repo sync via **GitHub Actions** | |
| GitHub-hosted read-only **`stdio` MCP server** run via `uvx` / `npx` straight from GitHub | |

---

## 1. Target Architecture

```mermaid
flowchart LR
    U["AI Agent / Crawler / MCP Client"] --> R["dg-code-source.github.io (Root Repo)"]
    R --> R1["/robots.txt + /sitemap-index.xml"]
    R --> R2["/llms.txt + /catalog.json"]
    R2 --> S1["/mystic-poetry/ (llms.txt, catalog.json, sitemap-content.xml, .md, JSON shards)"]
    R2 --> S2["/<other-repo>/ (same standard contract)"]
    S1 --> REL["GitHub Releases: corpus.jsonl.gz + SHA256SUMS.txt"]
    MCP["dg-code-source/dg-pages-mcp (GitHub-hosted stdio MCP)"] --> R2
    MCP --> S1
    MCP --> S2
    GA["GitHub Actions (on push to main)"] -.->|"repository_dispatch"| R
```

---

## 2. Phased Implementation Plan

### Phase 0 — Ecosystem Inventory (15 min)
1. List every GitHub Pages repo under `https://github.com/dg-code-source` that should be AI-discoverable.
2. For each repo, record: `id`, Pages URL, repo URL, `llms.txt` status, machine-readable data format (`static-json`, `markdown`, `html`, `docs`), license/copyright status, and update workflow.
3. **Exit gate:** Complete inventory table ready to populate Phase 1's root `/catalog.json`.

---

### Phase 1 — Host-Root Hub (`dg-code-source/dg-code-source.github.io`)
GitHub Pages honors `robots.txt` and top-level discovery files **only** on the user site repo (`dg-code-source.github.io`).

**Files to create/update at repo root:**
1. **`robots.txt`** — allow crawlers & point to `sitemap-index.xml` (**Template A**).
2. **`sitemap-index.xml`** — list every sub-repo's sitemap URL (**Template B**).
3. **`llms.txt`** — concise directory of every sub-repo with 1-line summary, license, link to `<repo>/llms.txt`, and link to `<repo>/catalog.json`.
4. **`catalog.json`** — pure JSON registry of every sub-repo (no `window.*` JS wrapper!) (**Template C**).
5. *(Optional)* **`/.well-known/ai-catalog.json`** — copy or symlinked/generated mirror of `catalog.json` for agents probing `/.well-known/`.

**Exit gate:** Verify via `curl -fsSL`:
- `https://dg-code-source.github.io/robots.txt`
- `https://dg-code-source.github.io/sitemap-index.xml`
- `https://dg-code-source.github.io/llms.txt`
- `https://dg-code-source.github.io/catalog.json` (valid UTF-8 JSON, `0` broken child URLs).

---

### Phase 2 — Per-Repo Agent Contract (Start With `mystic-poetry`, Then Repeat)
Standardize every sub-repo around these 6 lightweight static deliverables:

1. **Pure `catalog.json` (no JS wrapper):**
   - In `mystic-poetry`, update `scripts/site/build_site_data.py` to emit **`data/site/catalog.json`** right next to `data/site/catalog.js` (identical data, pure JSON so any client runs `json.loads()` without stripping `window.* =`).
   - Add a `format` / `sharded` field per poet (e.g., `"manifest_kind": "sharded"` for `sant-namdev`, `"flat"` for the other 6 poets) so agents don't have to guess.
2. **Expanded sitemap (`sitemap-content.xml`):**
   - Keep `sitemap.xml` (or convert it into a `<sitemapindex>` referencing `sitemap-pages.xml` + `sitemap-content.xml`).
   - Include **all 45 static Markdown edition URLs** and top-level JSON manifest/index URLs so non-JS crawlers bypass the `#/...` hash-SPA blind spot.
3. **HTML `<head>` discovery + JSON-LD (`index.html` + static HTML pages):**
   - Keep existing `<link rel="sitemap">` and `<link rel="alternate" type="text/plain" href="llms.txt">`.
   - Add `<link rel="alternate" type="application/json" href="data/site/catalog.json">`.
   - Add `<script type="application/ld+json">` (`Dataset` / `CollectionPage`, **Template D**).
4. **Concise schema doc (`data/site/schema.json` or `data/site/api_contract.json`):**
   - Document exact JSON keys (`uid`, `poet`, `genre`, `title`, `theme`, `lines`, `hindi_gloss`, `english_gloss`, `hindi_translation`, `english_translation`, `commentary`, `notes`, `variants`, `source_ref`) and flat vs. sharded index contract.
5. **Citation & license clarity (`CITATION.cff` + `license` field):**
   - Add root `CITATION.cff` (**Template E**) and state clearly in `llms.txt` / `catalog.json` what is public-domain original verse vs. freshly authored glosses/commentary, plus canonical citation format (`uid` + `source_ref` + URL).
6. **Clean URLs in `llms.txt`:**
   - Never require `?v=...` cache-busters inside `llms.txt` or `catalog.json` (reserve `?v=` for browser `<script>` tags only).
   - Ensure `llms.txt` links to `data/site/catalog.json` (not only `catalog.js`).

**Exit gate:** `catalog.json` parses cleanly; `sitemap*.xml` is valid XML; `verify_site_structure.py` checks `catalog.json` parity with `catalog.js` and `0` broken links in `llms.txt`.

---

### Phase 3 — Bulk RAG Snapshot via GitHub Releases (Optional, Zero Repo Bloat)
For scrapers/RAG pipelines that want the **entire** corpus in one download instead of 2,000+ HTTP requests:

1. Add a small script `scripts/site/export_jsonl.py` that outputs `corpus.jsonl.gz` (one self-contained work JSON per line, including `canonical_url` + `source_ref` + `license`!) and `SHA256SUMS.txt`.
2. Add a GitHub Actions workflow `.github/workflows/export-release.yml` (on tag or `workflow_dispatch` / weekly) that builds `corpus.jsonl.gz` and attaches it to a rolling `latest-data` **GitHub Release** — never committed into git history!
3. Link the Release URL inside `llms.txt` and `catalog.json` (`"bulk_export_url"`).

**Exit gate:** Download URL returns valid gzipped JSONL matching `site_report.json` work/line counts and `SHA256SUMS.txt`.

---

### Phase 4 — GitHub-Hosted Read-Only `stdio` MCP Server ($0)
Create one small standalone repo **`https://github.com/dg-code-source/dg-pages-mcp`** (Python `FastMCP` with `pyproject.toml`, or TypeScript `@modelcontextprotocol/sdk`). Users run it directly from GitHub with **zero hosting and no PyPI/npm publish needed**:
- Python: `uvx --from git+https://github.com/dg-code-source/dg-pages-mcp dg-pages-mcp`
- Node: `npx -y github:dg-code-source/dg-pages-mcp`

**Data flow:** Fetch `https://dg-code-source.github.io/catalog.json` → cache in `~/.cache/dg-pages-mcp/` (TTL e.g. `1h`, ETag/`If-None-Match` friendly) → fetch only requested child `catalog.json`, manifests/shards, search shards, and individual work JSONs lazily!

**Minimal read-only tool surface (bounded outputs + always cite URL & `source_ref`):**
| Tool | Inputs | Returns |
| :--- | :--- | :--- |
| `list_sites()` | none | All sites from root `/catalog.json` (`id`, `title`, `url`, `updated`, `license`). |
| `describe_site(site_id)` | `site_id` | Repo `llms.txt` summary, counts, collections, schema URL, bulk export URL. |
| `list_collections(site_id, filter?)` | `site_id`, optional filter | Poets/genres/categories from flat or sharded manifests (e.g., `sant-namdev`). |
| `search(query, site_id?, collection?, limit=10)` | `query`, optional filters (`limit<=25`) | Ranked matches with snippet, `uid`, `collection`, `source_ref`, and canonical URL. |
| `get_item(site_id, uid)` | `site_id`, `uid` | Exact static work JSON (bounded size; full glosses/translations/notes/variants + citation). |
| `get_markdown(site_id, path, offset=0, max_chars=8000)` | `site_id`, allowlisted `.md` path | Sliced static Markdown edition text (prevents context overflow). |

**MCP Resources:** `site://catalog`, `site://{site_id}/llms.txt`, `site://{site_id}/items/{uid}`.

**Safety & reliability rules:**
- Strictly **read-only**, HTTPS allowlist limited to `https://dg-code-source.github.io/` (and GitHub Releases for bulk export if used).
- Reject path traversal (`..`) and non-allowlisted URLs.
- Cap response lengths (`max_chars`, `limit <= 25`).
- Handle both **flat** (`sant-kabir`) and **sharded** (`sant-namdev`) manifest/search structures transparently.
- Always include `canonical_url` and `source_ref` in results.

**Advertise the MCP repo** in root `llms.txt`, root `catalog.json` (`"mcp_server": "https://github.com/dg-code-source/dg-pages-mcp"`), and `README.md` with the client config (**Template G**).

*(Fallback note: Because the repos are public, MCP clients can also browse raw repo files via GitHub's official MCP server — `dg-pages-mcp` is simply faster, smaller, and citation-aware for structured data.)*

---

### Phase 5 — Automated Freshness & Cross-Repo Sync (GitHub Actions)
1. **Per-repo CI (in `mystic-poetry` and siblings):**
   - Run generator + `verify_site_structure.py` + JSON/XML validation on every PR/push.
   - Verify every relative/absolute file listed in `llms.txt` and `sitemap-content.xml` exists.
2. **Cross-repo root sync (`repository_dispatch`):**
   - On push to `main` in any sub-repo (after Pages deploys), trigger `repository_dispatch` (**Template F**) to `dg-code-source/dg-code-source.github.io`.
   - A small Action in `dg-code-source.github.io` fetches each registered site's `catalog.json` / `site_report.json`, updates counts and `updated` dates in root `/catalog.json`, `/llms.txt`, and `/sitemap-index.xml`, and commits if changed.
   - *(Secret needed: a single fine-grained GitHub PAT scoped **only** to `contents:write` on `dg-code-source.github.io`, or `actions:write` for dispatch.)*

---

## 3. Ready-to-Use Templates

### Template A — Root `robots.txt` (`dg-code-source.github.io`)
```text
User-agent: *
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: https://dg-code-source.github.io/sitemap-index.xml
```

### Template B — Root `sitemap-index.xml`
```xml
<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap>
    <loc>https://dg-code-source.github.io/mystic-poetry/sitemap.xml</loc>
    <lastmod>2027-01-02</lastmod>
  </sitemap>
  <!-- Add each additional GitHub Pages repo sitemap here -->
</sitemapindex>
```

### Template C — Root `/catalog.json`
```json
{
  "schema_version": 1,
  "owner": "dg-code-source",
  "base_url": "https://dg-code-source.github.io/",
  "llms_txt": "https://dg-code-source.github.io/llms.txt",
  "mcp_server": "https://github.com/dg-code-source/dg-pages-mcp",
  "updated": "2027-01-02",
  "sites": [
    {
      "id": "mystic-poetry",
      "title": "Mystic Poetry Archive (रहस्यवादी काव्य महाकोश)",
      "url": "https://dg-code-source.github.io/mystic-poetry/",
      "repo": "https://github.com/dg-code-source/mystic-poetry",
      "llms_txt": "https://dg-code-source.github.io/mystic-poetry/llms.txt",
      "catalog_json": "https://dg-code-source.github.io/mystic-poetry/data/site/catalog.json",
      "site_report": "https://dg-code-source.github.io/mystic-poetry/data/site/site_report.json",
      "sitemap": "https://dg-code-source.github.io/mystic-poetry/sitemap.xml",
      "bulk_export": null,
      "format": "static-json-and-markdown",
      "license": "Public-domain originals; freshly authored glosses/translations/commentary",
      "counts": { "poets": 7, "stotras": 3, "works": 2023, "compositions": 5426, "lines": 29703 },
      "updated": "2027-01-02"
    }
  ]
}
```

### Template D — HTML `<head>` Discovery + JSON-LD (`mystic-poetry/index.html`)
```html
<link rel="sitemap" type="application/xml" href="sitemap.xml">
<link rel="alternate" type="text/plain" href="llms.txt" title="Static content index for crawlers and LLMs">
<link rel="alternate" type="application/json" href="data/site/catalog.json" title="Machine-readable archive catalog">
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "Mystic Poetry Archive (रहस्यवादी काव्य महाकोश)",
  "url": "https://dg-code-source.github.io/mystic-poetry/",
  "description": "Trilingual archive of 2,023 works (5,426 compositions / 29,703 lines) across seven Indian mystic poets plus three classical stotras.",
  "inLanguage": ["hi", "en", "pa", "mr", "sd", "sa"],
  "distribution": [
    {
      "@type": "DataDownload",
      "encodingFormat": "application/json",
      "contentUrl": "https://dg-code-source.github.io/mystic-poetry/data/site/catalog.json"
    },
    {
      "@type": "DataDownload",
      "encodingFormat": "text/plain",
      "contentUrl": "https://dg-code-source.github.io/mystic-poetry/llms.txt"
    }
  ]
}
</script>
```

### Template E — `CITATION.cff`
```yaml
cff-version: 1.2.0
message: "If you cite verses or translations from this archive, include the work uid and source_ref."
title: "Mystic Poetry Archive"
url: "https://dg-code-source.github.io/mystic-poetry/"
repository-code: "https://github.com/dg-code-source/mystic-poetry"
authors:
  - name: "Mystic Poetry Heritage Project"
license-url: "https://github.com/dg-code-source/mystic-poetry"
```

### Template F — Cross-Repo Sync Trigger (`.github/workflows/notify-root.yml`)
```yaml
name: Notify root hub
on:
  push:
    branches: [main]
    paths: ["data/site/**", "llms.txt", "sitemap*.xml"]
jobs:
  dispatch:
    runs-on: ubuntu-latest
    steps:
      - name: Trigger root catalog refresh
        env:
          GH_TOKEN: ${{ secrets.ROOT_HUB_DISPATCH_TOKEN }}
        run: |
          gh api repos/dg-code-source/dg-code-source.github.io/dispatches \
            -f event_type=site_updated \
            -f client_payload[site]="${{ github.event.repository.name }}"
```

### Template G — MCP Client Config (`uvx`, Zero Hosting)
```json
{
  "mcpServers": {
    "dg-pages": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/dg-code-source/dg-pages-mcp",
        "dg-pages-mcp"
      ]
    }
  }
}
```

---

## 4. Incremental Execution Rules & Commit Checklist (`X.Y`)

### Execution Rules
- **One atomic step (`X.Y`) per turn:** execute the next pending `[ ]` step only.
- **Verify → Track → Commit → Push → Stop:** run that step's exact verification command, tick `[x]` and update **Current Status** below, commit only that step's intended files with the suggested commit message, push, and pause (do not auto-advance unless explicitly told).
- **Phase boundaries (`*.final`):** pause for user review before starting the next phase.
- **Rollback safety:** each step is small, single-repo, and independently reversible with `git revert <sha>`.
- **Status legend:** `[ ]` pending · `[~]` in progress · `[x]` done · `[!]` blocked · `[-]` skipped/deferred.

### Current Status
- **Phase / Step:** Phases `0`, `1`, `2`, `4`, and `5.1–5.3` **complete & live**; `3.1–3.2` complete (`export-release.yml` triggered for first Release); remaining optional follow-ups: `3.3` (link Release URL once published), `ROOT_HUB_DISPATCH_TOKEN` secret setup, and `5.4` (sibling-repo rollout PRs)
- **Next action:** Confirm `latest-data` Release succeeds (`3.3`), optionally configure `ROOT_HUB_DISPATCH_TOKEN`, then onboard sibling repos (`spiritual-translations`, `religious-songs`, `GuruNanak`) one repo per PR (`5.4`)
- **Blockers:** None (note: `uvx` CLI not installed in this container; Python `ArchiveClient` verified live against all 12 `HTTP 200` endpoints)

### Step-by-Step Atomic Commit Checklist

| Status | Step | Repo | Atomic Deliverable (Files Touched) | Verification Command | Suggested Commit | Rollback |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| [x] | **0.1** | `mystic-poetry` | Inventory all `dg-code-source` Pages repos in `docs/GITHUB_AI_INVENTORY.md` | `git diff --check` + confirm live URLs (`curl -I`) | `docs: inventory dg-code-source GitHub Pages repos (0.1)` | `git revert` |
| [x] | **0.2 (final)** | `mystic-poetry` | User review of repo list, license wording, and phase order | User sign-off (`Tier 1` primary + `Tier 2` lightweight; PD originals + freshly authored prose attribution wording) | *(checkpoint — autopilot approved)* | — |
| [x] | **2.1** | `mystic-poetry` | Emit pure `data/site/catalog.json` (no JS wrapper) alongside `catalog.js` in `scripts/site/build_site_data.py` (+ parity check in `verify_site_structure.py`) | `python3 scripts/site/build_site_data.py --check && python3 scripts/site/verify_site_structure.py && python3 -m json.tool data/site/catalog.json >/dev/null` | `feat(ai): emit pure data/site/catalog.json with parity check (2.1)` | `git revert` |
| [x] | **2.2** | `mystic-poetry` | Add `data/site/schema.json` documenting flat vs. sharded shapes & work fields | `python3 -m json.tool data/site/schema.json >/dev/null` | `docs(ai): add data/site/schema.json contract (2.2)` | `git revert` |
| [x] | **2.3** | `mystic-poetry` | Generate `sitemap-content.xml` covering all 45 static `.md` editions + JSON manifests; link from `sitemap.xml` | XML parse check + `curl`/file-exists check for every `<loc>` | `feat(seo): add sitemap-content.xml for static Markdown and JSON (2.3)` | `git revert` |
| [x] | **2.4** | `mystic-poetry` | Add `<link rel="alternate" type="application/json" href="data/site/catalog.json">` + `application/ld+json` (`Dataset`) to `index.html` (and static stotras) | JSON-LD parse check + `verify_site_structure.py` | `feat(seo): add catalog.json link and JSON-LD metadata (2.4)` | `git revert` |
| [x] | **2.5** | `mystic-poetry` | Add `CITATION.cff` and update `llms.txt` to link `catalog.json`, `schema.json`, and `sitemap-content.xml` (no `?v=` params) | `git diff --check` + URL/file-exists check on `llms.txt` | `docs(ai): add CITATION.cff and link catalog/schema in llms.txt (2.5)` | `git revert` |
| [x] | **2.6 (final)** | `mystic-poetry` | Full `mystic-poetry` gate check & user review before root hub work | `verify_site_structure.py && build_sitemaps.py --check && git diff --check` | *(checkpoint — autopilot)* | — |
| [x] | **1.1** | `dg-code-source.github.io` | Add/update root `robots.txt` allowing crawlers and pointing to `sitemap-index.xml` | `curl -fsSL https://dg-code-source.github.io/robots.txt` (`200`) | `chore(seo): update root robots.txt for AI crawlers (1.1)` (`4f664d6`) | `git revert` |
| [x] | **1.2** | `dg-code-source.github.io` | Add root `sitemap-index.xml` pointing to each repo's `sitemap.xml` | XML parse + live `200` | `feat(seo): add root sitemap-index.xml (1.2)` (`9fb21f4`) | `git revert` |
| [x] | **1.3** | `dg-code-source.github.io` | Add root `catalog.json` (+ `/.well-known/ai-catalog.json`) and root `llms.txt` | JSON parse + all 8 sites live `200` | `feat(ai): add root catalog.json and llms.txt hub (1.3)` (`9e77e2f`) | `git revert` |
| [x] | **1.4 (final)** | `dg-code-source.github.io` | Verify all live root URLs & continue | 12/12 live `HEAD` checks returned `200` | *(checkpoint — live verified)* | — |
| [x] | **3.1** | `mystic-poetry` | Add `scripts/site/export_jsonl.py` generating `corpus.jsonl.gz` + `SHA256SUMS.txt` | `2,023` works exported (`8,939,131` B) & `sha256sum -c` OK | `feat(ai): add bulk JSONL corpus exporter (3.1)` (`2940fec`) | `git revert` |
| [x] | **3.2** | `mystic-poetry` | Add `.github/workflows/export-release.yml` publishing rolling `latest-data` GitHub Release | Dispatched for first build | `ci(ai): publish bulk corpus.jsonl.gz via GitHub Releases (3.2)` (`eb2791e`) | `git revert` |
| [ ] | **3.3 (final)** | `mystic-poetry` | Link Release URL in `llms.txt` once first `latest-data` Release finishes | `curl -IL` Release asset | `docs(ai): link bulk JSONL release export (3.3)` | `git revert` |
| [x] | **4.1** | `dg-pages-mcp` | Scaffold repo (`pyproject.toml`, `README.md`, read-only HTTPS allowlist fetcher + TTL cache) | `py_compile` + `2/2` unit tests PASS | `feat: scaffold dg-pages-mcp with allowlisted cached fetcher (4.1)` (`fbc5fdb`) | `git revert` |
| [x] | **4.2** | `dg-pages-mcp` | Implement `list_sites`, `describe_site`, `list_collections`, `search`, `get_item`, `get_markdown` core (flat + sharded + array) | Live `ArchiveClient` smoke test PASS | `feat: add catalog, collection, search, item, and markdown core (4.2)` (`af17a91`) | `git revert` |
| [x] | **4.3** | `dg-pages-mcp` | Add FastMCP stdio server entrypoint and MCP resources | `py_compile` + pushed to GitHub | `feat: add FastMCP stdio server entrypoint and resources (4.3)` (`23edf62`) | `git revert` |
| [x] | **4.4 (final)** | `dg-pages-mcp` + root | Public repo live & advertised in root `catalog.json` / `llms.txt` (`uvx` check left for client machine since `uvx` not installed here) | `https://github.com/dg-code-source/dg-pages-mcp` live | *(advertised in `9e77e2f`)* | `git revert` |
| [x] | **5.1** | `mystic-poetry` | Add `scripts/site/validate_ai_discovery.py` + `.github/workflows/validate-ai-discovery.yml` | `validate_ai_discovery.py` PASS | `ci(ai): validate catalog, sitemap, and llms.txt links (5.1)` (`a2fcef9`) | `git revert` |
| [x] | **5.2** | `dg-code-source.github.io` | Add `scripts/refresh_catalog.py` + `.github/workflows/sync-catalog.yml` (`repository_dispatch`) | `py_compile` + pushed (`82b55e9`) | `ci(ai): auto-refresh root catalog on site_updated dispatch (5.2)` (`82b55e9`) | `git revert` |
| [x] | **5.3** | `mystic-poetry` | Add `.github/workflows/notify-root.yml` (graceful no-op until `ROOT_HUB_DISPATCH_TOKEN` secret is added) | Pushed (`e80f8dc`) | `ci(ai): notify root hub on main site updates (5.3)` (`e80f8dc`) | `git revert` |
| [ ] | **5.4 (final)** | Sibling repos | Repeat Phase 2 + `5.3` incrementally for `spiritual-translations`, `religious-songs`, `GuruNanak` (one repo per PR) | Root `catalog.json` lists updated links with HTTP 200 | *(final acceptance checkpoint)* | — |

> **Recommended order:** `0.1–0.2` → `2.1–2.6` (`mystic-poetry` reference first) → `1.1–1.4` (`dg-code-source.github.io` hub) → `3.1–3.3` (optional bulk export) → `4.1–4.4` (`dg-pages-mcp` repo) → `5.1–5.4` (automation & sibling rollout).
