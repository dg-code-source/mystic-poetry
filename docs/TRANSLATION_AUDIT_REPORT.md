# Whole-Site Translation & Gloss Audit Report

**Snapshot:** Final (Phase 6, step 6.3)
**Generated (UTC):** 2026-12-21T15:48:17Z
**Baseline commit:** `8815bc1 feat(site): add line translations to gloss cards`
**Final verification commit:** `d3c6ff9` (before this report update)
**Gate:** `scripts/audit_all_translations.py`
**Command:** `python3 scripts/audit_all_translations.py --strict --json /tmp/translation_audit_final.json --summary`
**Exit status:** `0` (strict mode)
**Canonical coverage:** 1,673 / 1,673 works; 5 of 5 poets passing
**Warnings / allowlisted issues:** 0 warnings; 0 allowlisted issues

## Overall result

**PASS** — 5 passed, 0 failed. All 1,673 canonical works across Baba Bulleh Shah, Sant Ravidas, Baba Sheikh Farid, Sant Mirabai, and Sant Kabir pass the shared strict translation and gloss gate with zero failing checks.

The Phase 0 baseline recorded 0/5 poets passing and 56 failing checks. All documented baseline defects have been corrected; the final gate reports no failures and no warnings. Detail of the historical baseline remains available in the Phase 0 commit history.

## Per-poet summary

| Poet | Works | Store keys | Lines | Structural rows excluded | Verse lines | Content files | Failed checks | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bulleh_shah` | 351 | 511 | 3,729 | 0 | 3,729 | 6 | 0 | PASS |
| `sant_ravidas` | 208 | 208 | 1,663 | 0 | 1,663 | 3 | 0 | PASS |
| `sheikh_farid` | 134 | 134 | 341 | 0 | 341 | 2 | 0 | PASS |
| `meerabai` | 418 | 418 | 2,966 | 0 | 2,966 | 1 | 0 | PASS |
| `kabir` | 562 | 562 | 10,824 | 1,014 | 9,810 | 6 | 0 | PASS |
| **Total** | **1,673** | **1,833** | **19,523** | **1,014** | **18,509** | **18** | **0** | **PASS** |

`Store keys` includes the 160 intentional Bulleh Shah numeric alias keys; canonical manifest coverage is 1,673 works in every poet case. Manifest duplicate UIDs: 0. Data JS vs JSON canonical mismatches: 0.

## Final quality metrics

| Check | Final result |
|---|---:|
| Canonical manifest works | 1,673 / 1,673 |
| Data JS canonical works | 1,673 / 1,673 |
| Data JSON canonical works | 1,673 / 1,673 |
| All five JS/JSON pairs exact-equal | 5 / 5 |
| Content volumes checked | 18 |
| Content parity failures (translations/glosses) | 0 |
| Empty canonical verse gloss lines (HI / EN) | 0 / 0 |
| Gloss placeholder lines / tokens (HI / EN) | 0 / 0 |
| Translation placeholder lines / tokens (HI / EN) | 0 / 0 |
| Circular-definition lines (HI / EN) | 0 / 0 |
| English Devanagari lines (gloss + translation) | 0 |
| English gloss lines without Latin letters | 0 |
| Generated-template markers in translations | 0 |
| Generated-template markers in content | 0 |
| Duplicate Hindi / English translation groups | 0 / 0 |
| Translation alignment fallbacks (HI / EN) | 0 / 0 |
| Paired translation works (HI / EN) | 51 / 237 |
| Explicit line-translation mappings (HI / EN) | 84 / 84 |
| Allowlisted issues | 0 |
| Strict-mode warnings | 0 |

### Line-translation UI simulation

`buildLineTranslations` behavior was simulated in Python over every canonical work using the same explicit-array, N-line, 2N-pairing, Bulleh stanza, and gloss-fallback precedence as `assets/js/app.js`:

- Works simulated: **1,673**
- Total lines simulated: **19,523** (18,509 verse + 1,014 intentional Kabir structural rows)
- Empty non-structural line outputs (HI / EN): **0 / 0**
- Placeholder line outputs (HI / EN): **0 / 0**
- English Devanagari line outputs: **0**

All works therefore render complete line-level translation outputs without falling back to gloss-derived text, except intentional structural blank rows.

## Documented allowances and design decisions

No allowlist file exists or is used (`scripts/audit_all_translations_allowlist.json` is absent; `--allowlist` was not supplied; `allowlisted_issues` is empty for every poet). The gate recognizes the following documented structural allowances:

1. **Bulleh Shah numeric alias keys:** 160 identical numeric aliases are present in both JS and JSON data stores for UI compatibility (`allowed_alias_keys_js`=160, `allowed_alias_keys_json`=160). They do not add canonical works; manifest coverage remains 351/351.
2. **Kabir structural blank rows:** 1,014 blank gloss rows are intentionally retained and excluded from missing-gloss checks (935 `— [...]` marker rows + 79 heading/note rows). All 9,810 verse lines have non-empty glosses and translations.
3. **UI-valid paired translations:** 51 Ravidas Dohe works use paired HI/EN translations (`2N` lines), and 186 Kabir Salok works use paired English translations (`2N` lines). The remaining works are N-line aligned; explicit line arrays cover 84 Hindi and 84 English Granthavali summary works. No fallback works remain.
4. **Storage equality:** all five poet data stores have exact JS=JSON equality. Sant Ravidas JSON is stored keyed by UID, matching its JS data store; the generator was updated to emit this shape and the JSON was regenerated.

## Phase completion summary

- **Phase 1 (Sheikh Farid):** 134/134 works, 341 lines; template translations and placeholder glosses removed; 0 failures.
- **Phase 2 (Mirabai):** 418/418 works, 2,966 lines; template translations and placeholder glosses removed; 0 failures.
- **Phase 3 (Bulleh Shah):** 351/351 works, 3,729 lines; 160 alias keys documented; 0 failures.
- **Phase 4 (Sant Ravidas):** 208/208 works, 1,663 lines; 51 paired Dohe works; placeholder glosses removed; 0 failures.
- **Phase 5 (Sant Kabir):** 562/562 works, 10,824 lines, 1,014 structural rows excluded; 951 gloss pairs repaired across 211 works; 72 Hindi / 17 English full translations reflowed; 84+84 explicit line maps added; 186 paired English Salok works preserved; 0 failures.

## Verification commands

```bash
python3 scripts/audit_all_translations.py --strict --json /tmp/translation_audit_final.json --summary
python3 scripts/verify_entire_archive.py
git diff --check
```

Additional final verification artifacts captured during Phase 6:

- `/tmp/translation_verification_final.json` — per-poet invariants, JS/JSON equality, content parity, placeholder/circular/template/duplicate/alignment counts.
- `/tmp/simulate_build_line_translations.json` — line-translation UI simulation totals.
- `/tmp/translation_audit_final.json` — strict whole-site gate report.

## Final acceptance

- 1,673 / 1,673 canonical works present in manifests and canonical JS/JSON stores; 5/5 poets pass in strict mode.
- All five JS/JSON pairs are exact-equal; all 18 Markdown content volumes pass parity checks.
- Zero placeholders, circular definitions, generated-template markers, mixed-script English defects, empty verse glosses, duplicate translation groups, content parity misses, or alignment fallbacks.
- All documented allowances are structural/UI-compatibility only, with zero allowlisted defects.

---

*Final status: PASS — whole-site translation and gloss correction verification complete (1,673/1,673 works, 5/5 poets, 0 failing checks).*
