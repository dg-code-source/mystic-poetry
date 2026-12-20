# Whole-Site Translation & Gloss Audit Report

**Snapshot:** Baseline (Phase 0, step 0.3)  
**Generated (UTC):** 2026-12-20T04:16:11Z  
**Baseline commit:** `8815bc1 feat(site): add line translations to gloss cards`  
**Gate:** `scripts/audit_all_translations.py`  
**Command:** `python3 scripts/audit_all_translations.py --json /tmp/opencode/translation_audit_baseline.json --summary`  
**Exit status:** `1` (expected — baseline defects present)  
**Canonical coverage:** 1673 / 1673 works; 5 of 5 poets failing

## Overall result

**FAIL** — 0 passed, 5 failed. No corpus corrections have been applied yet; this report freezes the baseline before Phase 1.

## Per-poet summary

| Poet | Works | Lines | Structural rows excluded | Verse lines | Content files | Failed checks | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| `bulleh_shah` | 351 | 3731 | 0 | 3731 | 6 | 15 | FAIL |
| `sant_ravidas` | 208 | 1663 | 0 | 1663 | 3 | 7 | FAIL |
| `sheikh_farid` | 134 | 341 | 0 | 341 | 2 | 13 | FAIL |
| `meerabai` | 418 | 2966 | 0 | 2966 | 1 | 16 | FAIL |
| `kabir` | 562 | 10824 | 1014 | 9810 | 6 | 5 | FAIL |
| **Total** | **1673** | **19525** | **1014** | **18511** | **18** | **56** | **FAIL** |

## Reproduction of documented baseline defects

- **Baba Bulleh Shah:** 1,638 Devanagari-in-English gloss lines; 356 Hindi / 359 English empty gloss lines; 229 non-empty English gloss lines without Latin letters; 185 Hindi / 189 English translation-alignment fallbacks; 16 Hindi duplicate groups (34 works) and 19 English duplicate groups (41 works); 76 JS/JSON mismatches and 76 content English-translation parity misses; 160 identical numeric aliases accepted per format; 2 canonical Hindi placeholder lines / 3 tokens (raw alias-inclusive 3 / 4).
- **Sant Ravidas:** 862 English gloss placeholder lines / 2,343 tokens and 0 empty verse gloss failures; 105 Hindi / 121 English alignment fallbacks; 51 paired Dohe works remain UI-valid; 1 Hindi translation placeholder work. Content still carries the 862 English gloss placeholders.
- **Baba Sheikh Farid:** 115 template-marker Hindi works and 115 template-marker English works; 313 Hindi gloss placeholder lines / 1,421 tokens; 321 English gloss placeholder lines / 1,749 tokens; 19 duplicate English translation groups covering 79 works; 4 Hindi / 5 English alignment fallbacks; stale generated markers remain in content Markdown.
- **Sant Mirabai:** 413 template-marker Hindi works and 413 template-marker English works; 2,871 Hindi gloss placeholder lines / 9,131 tokens; 2,944 English gloss placeholder lines / 12,874 tokens; 1 Hindi content translation mismatch and 1 English content translation mismatch plus 1 Hindi gloss parity miss; 1 Hindi / 3 English alignment fallbacks; 3 duplicate English groups covering 7 works. Generated markers remain in content Markdown.
- **Sant Kabir:** 1,014 structural blank gloss rows excluded (935 `— [...]` markers + 79 heading/note rows); 117 canonical Hindi gloss placeholder lines / 122 tokens; 156 Hindi / 101 English alignment fallbacks; 186 English paired Salok works remain UI-valid; 0 English gloss placeholders, 0 empty verse gloss failures, 0 JS/JSON mismatches.

The gate also surfaces circular-definition candidates requiring contextual review during each poet phase: Bulleh Shah 1,183 Hindi lines; Ravidas 8 Hindi / 7 English lines; Farid 2 Hindi / 46 English lines; Mirabai 16 Hindi / 1,012 English lines; Kabir 759 Hindi lines (structural rows excluded).

## Failure details by poet

### `bulleh_shah` — Bulleh Shah

- Works: 351 / expected 351
- Lines: 3731 total, 0 structural, 3731 verse
- Data JS canonical works: 351; JSON canonical works: 351
- Content files checked: 6
- Result: **FAIL** (15 failing categories)

| Category | Count | Works affected | Example |
|---|---:|---:|---|
| `circular_definition_hi_lines` | 1183 | 215 | uid=kafi_1; loc=stanza 1 line 1; text=आ (आओ) मिल (मिलो) यार (प्रियतम/सखा) सार (सुध/संभाल) लै (लो) मेरी (मेरी), मेरी (मेरी) जान (प्राण/जीवन) दुक्खां (दुखों) ने (ने) घेरी (घेर लिया है) । |
| `content_english_gloss_devanagari_lines` | 1638 | — | Bulleh_Shah_Kafian_Trilingual.md:7867: जां (when) मैं (I) सबक (lesson) इश्क (of divine love) दा (of) पढ़आ (studied), मसजद (mosque) कोलों (from) जीउड़ा (my heart) डरिआ (fled in dread), |
| `content_english_gloss_no_latin_lines` | 229 | — | Bulleh_Shah_Kafian_Trilingual.md:9471: कदी आ मिल यार प्यारिआ । |
| `content_hindi_gloss_placeholder_lines` | 2 | — | Bulleh_Shah_Kafian_Trilingual.md:6540: अहद दे विच ('अहद' के भीतर) मीम ('मीम' अक्षर / मुहम्मद का भाव) रलाइआ (मिला दिया), तां (तब) कीता (किया) ऐड (इतना विशाल) पसार (संसार का फैलाव) । |
| `content_parity_translation_en_missing_works` | 76 | 76 | uid=siharfi_1; text=With the sacred letter 'Alif', the fire of longing flames high; Tears flow like blood from weeping eyes, paleness covers my sigh. All worldly ties dissolve away; at the Beloved'... |
| `duplicate_english_translation_groups` | 19 | — | uids=['siharfi_36', 'siharfi_57', 'siharfi_64']; text=In the contemplation of letter 'He', the inner gates swing wide; Forsaking empty worldly pomps, the soul speaks with her Guide. Through Master's wisdom drinking deep  |
| `duplicate_hindi_translation_groups` | 16 | — | uids=['siharfi_34', 'siharfi_41', 'siharfi_63']; text=अक्षर 'जीम' की साधना में, अंतर के कपाट खोले, संसार के बाह्य आडंबर त्यागे, आत्मा प्रभु संग बोले। सद्गुरु के पावन ज्ञान से, अद्वैत का अमृत घोले, बुल्ले शाह! प्रभु-प्रेम |
| `empty_english_gloss_lines` | 359 | 49 | uid=kafi_69; loc=stanza 5 line 4; text= |
| `empty_hindi_gloss_lines` | 356 | 48 | uid=kafi_69; loc=stanza 5 line 4; text= |
| `english_gloss_devanagari_lines` | 1638 | 110 | uid=kafi_51; loc=stanza 1 line 1; text=जां (when) मैं (I) सबक (lesson) इश्क (of divine love) दा (of) पढ़आ (studied), मसजद (mosque) कोलों (from) जीउड़ा (my heart) डरिआ (fled in dread), |
| `english_gloss_no_latin_letters_lines` | 229 | 41 | uid=kafi_59; loc=stanza 2 line 4; text=कदी आ मिल यार प्यारिआ । |
| `gloss_placeholder_hi_lines` | 2 | 2 | uid=kafi_43; loc=stanza 1 line 13; text=अहद दे विच ('अहद' के भीतर) मीम ('मीम' अक्षर / मुहम्मद का भाव) रलाइआ (मिला दिया), तां (तब) कीता (किया) ऐड (इतना विशाल) पसार (संसार का फैलाव) । |
| `js_json_mismatch_works` | 76 | 76 | js=With the sacred letter 'Alif', the fire of longing flames high;; json=With the sacred letter 'अलफ़', the fire of longing flames high;; path=stanzas[0].poetic_english[0] |
| `translation_fallback_english_works` | 189 | 189 | uid=kafi_1; text=11 verse lines need gloss-line fallback |
| `translation_fallback_hindi_works` | 185 | 185 | uid=kafi_1; text=11 verse lines need gloss-line fallback |

Selected metrics: `allowed_alias_keys_js`=160, `allowed_alias_keys_json`=160, `circular_definition_hi_lines`=1183, `content_english_gloss_devanagari_lines`=1638, `content_english_gloss_no_latin_lines`=229, `content_hindi_gloss_placeholder_lines`=2, `content_hindi_gloss_placeholder_tokens`=3, `content_parity_translation_en_missing_works`=76, `duplicate_english_translation_groups`=19, `duplicate_english_translation_works`=41, `duplicate_hindi_translation_groups`=16, `duplicate_hindi_translation_works`=34, `empty_english_gloss_lines`=359, `empty_hindi_gloss_lines`=356, `english_gloss_devanagari_lines`=1638, `english_gloss_no_latin_letters_lines`=229, `gloss_placeholder_hi_lines`=2, `gloss_placeholder_hi_tokens`=3, `js_json_mismatch_works`=76, `translation_fallback_english_works`=189, `translation_fallback_hindi_works`=185.

### `sant_ravidas` — Sant Ravidas

- Works: 208 / expected 208
- Lines: 1663 total, 0 structural, 1663 verse
- Data JS canonical works: 208; JSON canonical works: 208
- Content files checked: 3
- Result: **FAIL** (7 failing categories)

| Category | Count | Works affected | Example |
|---|---:|---:|---|
| `circular_definition_en_lines` | 7 | 7 | uid=ravidas_dohe_31; loc=line 2; text=angaang (angaang) kati (having severed/destroyed) bhuni (earth/ground) girai (falls down) , tau (then/still) na (not) chhaadai (renounces/leaves) khet (fields) |
| `circular_definition_hi_lines` | 8 | 8 | uid=ravidas_shabad_3; loc=line 8; text=बाजीगर (जादूगर/बाजीगर प्रभु) सउ (से) मुहि (मुझको/मुझे) प्रीति (प्रेम संबंधी) बनि (बनकर/वन में) आई (आई है) |
| `content_english_gloss_placeholder_lines` | 862 | — | Sant_Ravidas_Padaavali_Trilingual.md:154: akhi (akhi (spiritual sense)) lakhi (hundreds of thousands (in/having done)) lai (bringing) naheen (not/never) kaa (of) kahi (from (unto/in)) pandit (learned scholar/priest) , k. |
| `gloss_placeholder_en_lines` | 862 | 115 | uid=ravidas_padaavali_1; loc=line 1; text=akhi (akhi (spiritual sense)) lakhi (hundreds of thousands (in/having done)) lai (bringing) naheen (not/never) kaa (of) kahi (from (unto/in)) pandit (learned scholar/priest) , k. |
| `translation_fallback_english_works` | 121 | 121 | uid=ravidas_shabad_8; text=9 verse lines need gloss-line fallback |
| `translation_fallback_hindi_works` | 105 | 105 | uid=ravidas_shabad_10; text=19 verse lines need gloss-line fallback |
| `translation_placeholder_hindi_works` | 1 | 1 | uid=ravidas_padaavali_108; text=हे मेरे मन! उस सर्व-समर्थ परमात्मा की शरण को पहचान और उसी की शरण में जा, जिसके आदि, अंत और मध्य का थाह आज तक कोई नहीं पा सका! करोड़ों बिगड़े काम संवर जाते हैं और देह के समस्त सं... |

Selected metrics: `allowed_alias_keys_js`=0, `allowed_alias_keys_json`=0, `circular_definition_en_lines`=7, `circular_definition_hi_lines`=8, `content_english_gloss_placeholder_lines`=862, `content_english_gloss_placeholder_tokens`=2343, `gloss_placeholder_en_lines`=862, `gloss_placeholder_en_tokens`=2343, `paired_english_translation_works`=51, `paired_hindi_translation_works`=51, `translation_fallback_english_works`=121, `translation_fallback_hindi_works`=105, `translation_placeholder_hindi_tokens`=1, `translation_placeholder_hindi_works`=1.

### `sheikh_farid` — Sheikh Farid

- Works: 134 / expected 134
- Lines: 341 total, 0 structural, 341 verse
- Data JS canonical works: 134; JSON canonical works: 134
- Content files checked: 2
- Result: **FAIL** (13 failing categories)

| Category | Count | Works affected | Example |
|---|---:|---:|---|
| `circular_definition_en_lines` | 46 | 4 | uid=farid_shabad_1; loc=line 1; text=dilahu (dilahu) muhabati (authentic divine affection) jinnh (jinnh) seee (term: seee) sachiaa (the truly righteous souls) |
| `circular_definition_hi_lines` | 2 | 2 | uid=farid_salok_125; loc=line 2; text=इहु (इहु का भाव) तनु (काया/शरीर) लहरी (लहरी का भाव) गडु (गडु का भाव) थिआ (थिआ का भाव) सचे (सचे का भाव) तेरी (तेरी ही) आस (आस का भाव) |
| `content_english_gloss_placeholder_lines` | 321 | — | Sheikh_Farid_Salok_Trilingual.md:175: malaku (the Angel of Death (Azrael)) ji (spiritual term (ji)) kannee (with the mortal ears) suneedaa (was once heard spoken) muhu (his terrifying countenance) dekhaale (shall re... |
| `content_generated_marker_en_lines` | 250 | — | Sheikh_Farid_Salok_Trilingual.md:620: O Farid, the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word—without the Sovereign Lord, none can sus... |
| `content_generated_marker_hi_lines` | 250 | — | Sheikh_Farid_Salok_Trilingual.md:614: हे फरीद! फरीदा अखी देखि पतीणीआं सुणि सुणि रीणे कंन—प्रभु के बिना इस संसार में कोई भी सहारा नहीं है; |
| `content_hindi_gloss_placeholder_lines` | 313 | — | Sheikh_Farid_Salok_Trilingual.md:164: जिंदु (जीवात्मा/प्राण) निमाणी (निमाणी का भाव) कढीऐ (खींच निकाली जाती है) हडा (हड्डियों को) कू (को) कड़काइ (कड़का कर/तोड़ कर) |
| `duplicate_english_translation_groups` | 19 | — | uids=['farid_salok_12', 'farid_salok_27', 'farid_salok_35', 'farid_salok_38', 'farid_salok_42', 'farid_salok_53', 'farid_salok_55', 'farid_salok_57', 'farid_salok_70', 'farid_salok_88']; text=O Farid, the sacred word the |
| `generated_template_marker_english_works` | 115 | 115 | uid=farid_salok_11; text=O Farid, the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word the sacred word—without the Sovereign Lord, none can sus... |
| `generated_template_marker_hindi_works` | 115 | 115 | uid=farid_salok_11; text=हे फरीद! फरीदा अखी देखि पतीणीआं सुणि सुणि रीणे कंन—प्रभु के बिना इस संसार में कोई भी सहारा नहीं है; साख पकंदी आईआ होर करेंदी वंन—सद्गुरु की पावन वाणी का मनन कर अपने जीवन को सार्... |
| `gloss_placeholder_en_lines` | 321 | 134 | uid=farid_salok_1; loc=line 2; text=malaku (the Angel of Death (Azrael)) ji (spiritual term (ji)) kannee (with the mortal ears) suneedaa (was once heard spoken) muhu (his terrifying countenance) dekhaale (shall re... |
| `gloss_placeholder_hi_lines` | 313 | 134 | uid=farid_salok_1; loc=line 3; text=जिंदु (जीवात्मा/प्राण) निमाणी (निमाणी का भाव) कढीऐ (खींच निकाली जाती है) हडा (हड्डियों को) कू (को) कड़काइ (कड़का कर/तोड़ कर) |
| `translation_fallback_english_works` | 5 | 5 | uid=farid_salok_1; text=8 verse lines need gloss-line fallback |
| `translation_fallback_hindi_works` | 4 | 4 | uid=farid_salok_99; text=4 verse lines need gloss-line fallback |

Selected metrics: `allowed_alias_keys_js`=0, `allowed_alias_keys_json`=0, `circular_definition_en_lines`=46, `circular_definition_hi_lines`=2, `content_english_gloss_placeholder_lines`=321, `content_english_gloss_placeholder_tokens`=1749, `content_generated_marker_en_lines`=250, `content_generated_marker_en_occurrences`=1098, `content_generated_marker_hi_lines`=250, `content_generated_marker_hi_occurrences`=250, `content_hindi_gloss_placeholder_lines`=313, `content_hindi_gloss_placeholder_tokens`=1421, `duplicate_english_translation_groups`=19, `duplicate_english_translation_works`=79, `generated_template_marker_english_occurrences`=1098, `generated_template_marker_english_works`=115, `generated_template_marker_hindi_occurrences`=250, `generated_template_marker_hindi_works`=115, `gloss_placeholder_en_lines`=321, `gloss_placeholder_en_tokens`=1749, `gloss_placeholder_hi_lines`=313, `gloss_placeholder_hi_tokens`=1421, `translation_fallback_english_works`=5, `translation_fallback_hindi_works`=4.

### `meerabai` — Mirabai

- Works: 418 / expected 418
- Lines: 2966 total, 0 structural, 2966 verse
- Data JS canonical works: 418; JSON canonical works: 418
- Content files checked: 1
- Result: **FAIL** (16 failing categories)

| Category | Count | Works affected | Example |
|---|---:|---:|---|
| `circular_definition_en_lines` | 1012 | 331 | uid=meerabai_pada_2; loc=line 4; text=joothe (term: joothe) phal (fruit of actions) leenhe (term: leenhe) raam (The All-Pervading Lord (Ram)) , prem (Divine Love) kee (of) prateet (term: prateet) traan (traan) |
| `circular_definition_hi_lines` | 16 | 15 | uid=meerabai_pada_8; loc=line 4; text=सतं (सतं का भाव) देख (देखकर) दौड (दौड का भाव) आई (आई है) , जगत (संसार) देख (देखकर) रोई (रोई रूप) |
| `content_english_gloss_placeholder_lines` | 2944 | — | Sant_Mirabai_Padavali_Trilingual.md:456: akhayaan (yearning eyes) tarasa (poetic term (tarasa)) darsan (the holy vision/darshan) pyaasee (thirsting in longing) .. tek (central refrain/anchor) |
| `content_generated_marker_en_lines` | 2938 | — | Sant_Mirabai_Padavali_Trilingual.md:775: the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord—bereft of the Sacred Name, no other refuge can be displayed; |
| `content_generated_marker_hi_lines` | 2938 | — | Sant_Mirabai_Padavali_Trilingual.md:766: अब कोऊ कछु कहो दिल लागा रे।।टेक—प्रभु के पावन नाम के बिना इस जीवन में कोई दूसरा सहारा नहीं है; |
| `content_hindi_gloss_placeholder_lines` | 2871 | — | Sant_Mirabai_Padavali_Trilingual.md:448: मग (मग का भाव) जोवाँ (प्रतीक्षा करती हूँ) दिण (दिवस/दिन) बीताँ (बीत गए) सजणी (हे सखी/सहचरी) , णैण (नेत्र) पड्या (पड्या का भाव) दुखरासी (दुःखों का अंबार) |
| `content_parity_gloss_hi_missing_works` | 1 | 1 | uid=meerabai_pada_317; loc=line 4; text=विष (हलाहल विष/जहर) को (को/की ओर) प्यालो (प्यालो का भाव) भेजियो (भेजियो का भाव) जी (परम आदरणीय प्रभु) , `जाओ (`जाओ रूप) मीरा (मीरा का भाव) पास (समीप) ,' |
| `content_parity_translation_en_missing_works` | 1 | 1 | uid=meerabai_pada_317; text=the Beloved Lord, the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord—immersed in Hari's ecstatic love, eternal bliss is convey... |
| `content_parity_translation_hi_missing_works` | 1 | 1 | uid=meerabai_pada_317; text=राणाजी, म्हांरी प्रीति पुरबली मैं कांई करूं—हरि के अनन्य प्रेम में डूबकर आत्मा परमानंद को प्राप्त होती है; राम नाम बिन नहीं आवड़े, हिबड़ो झोला खाय—हरि के अनन्य प्रेम में डूबकर आ... |
| `duplicate_english_translation_groups` | 3 | — | uids=['meerabai_pada_140', 'meerabai_pada_186', 'meerabai_pada_322']; text=the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord—bereft of the Sacred Name, no other refuge can be displayed; the Beloved Lord |
| `generated_template_marker_english_works` | 413 | 413 | uid=meerabai_pada_6; text=the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord the Beloved Lord—bereft of the Sacred Name, no other refuge can be displaye... |
| `generated_template_marker_hindi_works` | 413 | 413 | uid=meerabai_pada_6; text=अब कोऊ कछु कहो दिल लागा रे।।टेक—प्रभु के पावन नाम के बिना इस जीवन में कोई दूसरा सहारा नहीं है; जाकी प्रीति लगी लालन से, कँचन मिला सुहागा रे—हरि के अनन्य प्रेम में डूबकर आत्मा पर... |
| `gloss_placeholder_en_lines` | 2944 | 418 | uid=meerabai_pada_1; loc=line 1; text=akhayaan (yearning eyes) tarasa (poetic term (tarasa)) darsan (the holy vision/darshan) pyaasee (thirsting in longing) .. tek (central refrain/anchor) |
| `gloss_placeholder_hi_lines` | 2871 | 418 | uid=meerabai_pada_1; loc=line 2; text=मग (मग का भाव) जोवाँ (प्रतीक्षा करती हूँ) दिण (दिवस/दिन) बीताँ (बीत गए) सजणी (हे सखी/सहचरी) , णैण (नेत्र) पड्या (पड्या का भाव) दुखरासी (दुःखों का अंबार) |
| `translation_fallback_english_works` | 3 | 3 | uid=meerabai_pada_1; text=5 verse lines need gloss-line fallback |
| `translation_fallback_hindi_works` | 1 | 1 | uid=meerabai_pada_5; text=5 verse lines need gloss-line fallback |

Selected metrics: `allowed_alias_keys_js`=0, `allowed_alias_keys_json`=0, `circular_definition_en_lines`=1012, `circular_definition_hi_lines`=16, `content_english_gloss_placeholder_lines`=2944, `content_english_gloss_placeholder_tokens`=12874, `content_generated_marker_en_lines`=2938, `content_generated_marker_en_occurrences`=5414, `content_generated_marker_hi_lines`=2938, `content_generated_marker_hi_occurrences`=2938, `content_hindi_gloss_placeholder_lines`=2871, `content_hindi_gloss_placeholder_tokens`=9131, `content_parity_gloss_hi_missing_works`=1, `content_parity_translation_en_missing_works`=1, `content_parity_translation_hi_missing_works`=1, `duplicate_english_translation_groups`=3, `duplicate_english_translation_works`=7, `generated_template_marker_english_occurrences`=5414, `generated_template_marker_english_works`=413, `generated_template_marker_hindi_occurrences`=2938, `generated_template_marker_hindi_works`=413, `gloss_placeholder_en_lines`=2944, `gloss_placeholder_en_tokens`=12874, `gloss_placeholder_hi_lines`=2871, `gloss_placeholder_hi_tokens`=9131, `translation_fallback_english_works`=3, `translation_fallback_hindi_works`=1.

### `kabir` — Kabir

- Works: 562 / expected 562
- Lines: 10824 total, 1014 structural, 9810 verse
- Data JS canonical works: 562; JSON canonical works: 562
- Content files checked: 6
- Result: **FAIL** (5 failing categories)

| Category | Count | Works affected | Example |
|---|---:|---:|---|
| `circular_definition_hi_lines` | 759 | 139 | uid=kabir_shabad_8; loc=line 5; text=सूरज (सूरज, सूरज का) चंदु (चंद्रमा) करहि (अभ्यास करना, प्रदर्शन करना, करना, कार्य करना) उजीआरा (प्रकाश, रोशनी, आत्मज्ञान) ॥ |
| `content_hindi_gloss_placeholder_lines` | 117 | — | Sant_Kabir_Shabad_Trilingual.md:349: किआ (क्या, कैसे, कौन, क्यों?) जपु (पूजा) किआ (क्या, कैसे, कौन, क्यों?) तपु (जो तपस्या करता हो, तपस्वी) किआ (क्या, कैसे, कौन, क्यों?) ब्रत (तेज़) पूजा (पूजा, संदर्भ-अर्थ) ॥ |
| `gloss_placeholder_hi_lines` | 117 | 83 | uid=kabir_shabad_3; loc=line 1; text=किआ (क्या, कैसे, कौन, क्यों?) जपु (पूजा) किआ (क्या, कैसे, कौन, क्यों?) तपु (जो तपस्या करता हो, तपस्वी) किआ (क्या, कैसे, कौन, क्यों?) ब्रत (तेज़) पूजा (पूजा, संदर्भ-अर्थ) ॥ |
| `translation_fallback_english_works` | 101 | 101 | uid=kabir_shabad_6; text=8 verse lines need gloss-line fallback |
| `translation_fallback_hindi_works` | 156 | 156 | uid=kabir_shabad_6; text=8 verse lines need gloss-line fallback |

Selected metrics: `allowed_alias_keys_js`=0, `allowed_alias_keys_json`=0, `circular_definition_hi_lines`=759, `content_hindi_gloss_placeholder_lines`=117, `content_hindi_gloss_placeholder_tokens`=122, `gloss_placeholder_hi_lines`=117, `gloss_placeholder_hi_tokens`=122, `paired_english_translation_works`=186, `translation_fallback_english_works`=101, `translation_fallback_hindi_works`=156.

## Acceptance baseline

- Gate exits non-zero and reproduces all documented baseline defects.
- JSON/JS pair parity, manifest counts, UI-semantic alignment, content parity, placeholders, mixed-script, templates and duplicate translations are all enforced by the shared gate.
- Existing legacy audit entry points now delegate to the shared gate and no longer print false 100% success claims.
- No corpus source, generated data, or content files were modified for this snapshot.

---

*Next step: Phase 0 checkpoint review, then Phase 1 — Baba Sheikh Farid correction.*
