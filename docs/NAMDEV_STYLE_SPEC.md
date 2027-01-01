# Sant Namdev Translation, Gloss & Commentary Style Spec (Step 6.1)

Applies to all **331** frozen canonical works (`2,465` lines) in `data/namdev/canonical/census.json` (`61` SGGS `shabad`, `100` Marathi `abhang`, `170` Hindi `padavali`).

## 1. Copyright Firewall (Hard Rule)
- Every `title`, `theme`, `theme_en`, `hindi_gloss`, `english_gloss`, `hindi_line_translations`, `english_line_translations`, `hindi_translation`, `english_translation`, `translation_hindi`, `translation_english`, `commentary`, and `tags` entry MUST be freshly authored (`content_origin: "authored_fresh"`).
- Never copy, paraphrase closely, or adapt modern copyrighted translations, BaniDB English fields, Callewaert & Lath (1989), or 1970 *Shri Namdev Gatha* editorial prose/commentary/footnotes.
- Original `lines` (and `gurmukhi_lines` for SGGS) are preserved **byte-for-byte** from locked sources. Do not modify or guess uncertain OCR readings (`ocr_uncertain` notes stay attached).

## 2. Canonical Work Schema (Curated Wave Files)
Each wave file under `data/namdev/curated/<genre>/<batch>.json` is a JSON object:
```json
{
  "schema_version": 1,
  "poet_id": "sant-namdev",
  "wave_id": "6.2",
  "genre": "shabad",
  "works": [ ... ]
}
```
Each item in `works` passes `scripts/namdev/schema.py::validate_canonical_work` AND preserves exact metadata from `census.json` and the locked source record:
- `poet`: `"sant-namdev"`, `poet_name`: `"संत नामदेव"`
- `genre` / `genre_label`: `"shabad"`/`"आदि ग्रंथ शब्द"`, `"abhang"`/`"अभंग"`, `"padavali"`/`"हिंदी पदावली"`
- `scope`: `"canonical_core"`, `canonical_order`, `uid`, `id`, `group_id`, `group_label`, `group_order`
- `title`: `"<genre_label> <id>: <short meaningful Hindi opening phrase>"`
- `theme`: concise natural Hindi thematic title (specific to this poem, never generic/repeated)
- `theme_en`: concise natural English thematic title (zero Devanagari!)
- `first_line`: exact `lines[0]`
- `lines`: exact locked array from source (length `N`)
- `hindi_gloss`: length `N` — contextual word-by-word gloss in `शब्द (सटीक संदर्भ-अर्थ)` style (never placeholders like `संदर्भ-अर्थ`, `अर्थ-बोध`, `का भाव`, or circular definitions)
- `english_gloss`: length `N` — contextual word-by-word gloss in `romanized_word (concise English meaning)` style (**zero Devanagari!**)
- `hindi_line_translations`: length `N` — faithful, idiomatic 1:1 Hindi rendering of each verse line (preserve verse numbers `॥१॥`, `॥ रहाउ ॥` / `॥ टेक ॥` naturally)
- `english_line_translations`: length `N` — faithful, idiomatic 1:1 English rendering of each verse line (**zero Devanagari!**, preserve stanza markers like `||1||`, `||1|| Pause ||`)
- `hindi_translation` & `translation_hindi`: identical strings — flowing literary Hindi translation of the full poem (`"\n".join(...)` or cohesive verse rendering)
- `english_translation` & `translation_english`: identical strings — flowing literary English translation of the full poem (**zero Devanagari!**)
- `commentary`: freshly authored concise Hindi analytical note (`### <context>\n<2-4 sentences specific to this poem's imagery, devotion, meter/raga, or narrative>`)
- `tags`: 2–5 specific tags (e.g. `["संत नामदेव", "विट्ठल भक्ति", "नाम-स्मरण"]` or English/mixed tags matching repo style)
- `sources`, `source_ref`, `source_family`, `source_sha256`, `content_origin: "authored_fresh"`, `attribution`
- `notes`, `variants`: preserve source notes and attach linked duplicate/variant provenance summaries from `reconciliation.json` (for SGGS works and `namdev_padavali_101`).
- For `shabad`: also preserve `raga`, `raga_en`, `raga_gurmukhi`, `raga_id`, `ang`, `angs`, `banidb_shabad_id`, `gurmukhi_lines`, `verse_ids`, `rahaao_indices`, `end_marker`, `end_marker_gurmukhi`.

## 3. Quality Invariants Enforced by `verify_namdev.py --validate-curated`
- Zero empty verse-line glosses or line translations.
- Zero Devanagari (`U+0900–U+097F`) in `theme_en`, `english_gloss`, `english_line_translations`, `english_translation`, `translation_english`.
- Zero Gurmukhi (`U+0A00–U+0A7F`) in `lines`.
- Zero placeholder/template phrases (`TODO`, `TBD`, `FIXME`, `placeholder`, `संदर्भ-अर्थ`, `अर्थ-बोध`, `term:`, `spiritual sense`, `poetic term`).
- Zero circular glosses where definition repeats the headword unchanged.
- Zero duplicate `hindi_translation` or `english_translation` across distinct works.
- Consistent vocabulary & Romanization guided by `data/namdev/lexicon.json`.
- For truncated `namdev_abhang_82`: translate literally through `हरी म्हणे मज` and explicitly note the mid-line truncation in `commentary` (never invent a missing ending).
- For unresolved OCR words (`ocr_uncertain` notes in `padavali`): translate cautiously in context and note the uncertain witness reading in `commentary` where relevant; never alter original `lines`.
