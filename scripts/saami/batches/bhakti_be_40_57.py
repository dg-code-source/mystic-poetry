#!/usr/bin/env python3
"""Batch 5.8d: Bhakti (Be) #40-57 (san_0570.pdf pp.533-538, book pp.24-29, Part 2).

Skips #48 (p.535, L3 bottom half faded/smudged) — deferred for Phase 6.1
secondary-witness check. Closes Chapter 3 'bhakti' COMPLETE at 85 verified slokas.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "bhakti"
CHAPTER_UID = "saami_ang_03_bhakti"

CHAPTER_META_OVERRIDE: dict = {
    "title": "भगती (Bhakti — Devotion)",
    "theme": "प्रेम-भक्ति, समर्पण, गुरु-कृपा, समदृष्टि और अद्वैत अनुभूति के 85 प्रमाणित श्लोक।",
    "theme_en": "85 authenticated slokas on heartfelt devotion, surrender, Guru's grace, equal vision, and non-dual realization.",
    "source_ref": "san_0570 Part 2 (book pp.1-29, PDF pp.510-538): Bhakti (Alif) #1-30 & Bhakti (Be) #1-57 (#39 doublet noted, #48 faded deferred)",
    "commentary": (
        "Complete Bhakti ang from san_0570 Part 2 (pp.510-538): 30 Alif slokas and 55 distinct proofed Be slokas "
        "(print #39 noted as a doublet of #38; #48 on p.535 deferred due to faded L3 ink). Visually proofed from "
        "high-resolution scans with fresh original Hindi/English literal lines, Kabir-style poetic stanzas, and bilingual explanations."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_bhakti_be_040",
        "sloka_num": 69,
        "orig_sloka_num": 40,
        "sub_section": "Bhakti (Be)",
        "book_page": 24,
        "pdf_page": 533,
        "variants_note": "Part 2 Bhakti (Be) #40",
        "lines_dev": [
            "चमियो कीन छपे, सूरजु जां संसार में,",
            "कढी जंहिं कृपा सां, कलिपत सभ खपे,",
            "भ्याईअ रे बापणु छॾे, जागी रामु जपे,",
            "गारी मंझि गमे, तान पी रहे अलेप आकाश जां।",
        ],
        "lines_roman": [
            "camiyo kīna chape, sūraju jāṁ saṁsāra meṁ,",
            "kaḍhī jaṁhiṁ kṛpā sāṁ, kalipata sabha khape,",
            "bhyāīa re bāpaṇu chaɗe, jāgī rāmu jape,",
            "gārī maṁjhi game, tāna pī rahe alepa ākāśa jāṁ.",
        ],
        "hi": [
            "संसार में चमकता सूर्य भला कैसे छिप सकता है?",
            "प्रभु की कृपा से जिसने सारी कल्पनाएँ मिटा दीं,",
            "वह भय और पराएपन को छोड़कर जागते हुए राम का जाप करता है—",
            "और भीड़-भाड़ या निंदा के बीच भी आकाश की तरह अलिप्त बना रहता है।",
        ],
        "en": [
            "How can a blazing sun stay hidden in the world?",
            "By grace, every imagined fiction has dissolved away;",
            "Dropping fear and duality, awake they chant Ram's Name—",
            "Remaining untouched as the open sky even amid clamor and slander.",
        ],
        "poetic_hi": (
            "सूरज ज्यों चमक गया जो, कैसे जगत में छिपा रहे?\n"
            "कृपा से जिसने कलिप खपाई, सामी अचल खड़ा रहे;\n"
            "भय और परायापन छोड़ के जागी राम जपे—\n"
            "गाली-भीड़ बीच भी वह आकाश ज्यों अलेप रहे।"
        ),
        "poetic_en": (
            "How could the rising morning sun hide out beneath a hat?\n"
            "When grace consumes illusion's noise, truth simply stays as that.\n"
            "Past fear and otherness, awake, they hum the Name of Ram—\n"
            "Unstained as open sky amidst the jostle and the storm."
        ),
        "explanation_hi": "भीतर का प्रकाश छिपाना नहीं पड़ता; जब भय छूटता है तो निंदा-स्तुति दोनों के बीच आकाशवत् शांति रहती है।",
        "explanation_en": "Inner sunlight never hides—and blame or noise rolls past it like clouds across blue sky.",
    },
    {
        "uid": "saami_bhakti_be_041",
        "sloka_num": 70,
        "orig_sloka_num": 41,
        "sub_section": "Bhakti (Be)",
        "book_page": 24,
        "pdf_page": 533,
        "variants_note": "Part 2 Bhakti (Be) #41",
        "lines_dev": [
            "नारायण जे नाम जो, धरियो जन धियानु,",
            "कोरे कसी कढियो, तनि अंदर मां अभिमानु,",
            "सामी रहनि साफ सदा, पाए गुर गिआनु,",
            "लधमिकी भगवानु, मालिमु मंझेंथी थियो।",
        ],
        "lines_roman": [
            "nārāyaṇa je nāma jo, dhariyo jana dhiyānu,",
            "kore kasī kaḍhiyo, tani aṁdara māṁ abhimānu,",
            "sāmī rahani sāpha sadā, pāe gura giānu,",
            "ladhamikī bhagavānu, mālimu maṁjheṁthī thiyo.",
        ],
        "hi": [
            "जिन जनों ने नारायण के नाम का सच्चा ध्यान धारण किया,",
            "उन्होंने भीतर से अहंकार को कसकर खुरच-निकाल बाहर किया।",
            "सामी कहते हैं, गुरु-ज्ञान पाकर वे सदा साफ़-निर्मल रहते हैं—",
            "और भीतर ही भगवान को पाकर प्रत्यक्ष जान जाते हैं।",
        ],
        "en": [
            "Those who fixed their focus firmly on Narayana's Name,",
            "Scoured and pulled pride firmly out from inside themselves.",
            "Receiving Guru's wisdom, says Saami, they stay spotless forever—",
            "Discovering God known clearly right inside their own breast.",
        ],
        "poetic_hi": (
            "नारायण के नाम का जिन जन धरा धियान,\n"
            "खुरच-निकाल दिया भीतर से कसके अभिमान;\n"
            "सामी गुरु-ज्ञान पाके निर्मल रहे सदेव—\n"
            "भीतर ही पहचान लिया स्वयं ही मालिक-देव।"
        ),
        "poetic_en": (
            "Who held attention steady on the Name of Narayana,\n"
            "Scraped ego firmly by the root out of the hidden barn.\n"
            "Lit clean by Guru's wisdom, says Saami, crystal bright—\n"
            "They recognized the Sovereign known inside their very light."
        ),
        "explanation_hi": "'कोरे कसी कढियो'—जंग लगे बर्तन की तरह अहंकार को भी लगन से रगड़कर साफ़ करना पड़ता है।",
        "explanation_en": "Stubborn ego is like rust on brass—steady remembrance scours it clean until God shines through.",
    },
    {
        "uid": "saami_bhakti_be_042",
        "sloka_num": 71,
        "orig_sloka_num": 42,
        "sub_section": "Bhakti (Be)",
        "book_page": 24,
        "pdf_page": 533,
        "variants_note": "fn.1 जत (camel-drivers/herders); fn.2 पाओली (low-caste/shudra weavers); classic caste-erasing bhakti list",
        "lines_dev": [
            "जनी लिव लाई, से सभ लाल गुलाल थिया,",
            "जत, बिचारा, पाओली, मोची, खती, नाई,",
            "चढ़िया अणी अज ते, विञाई वाई,",
            "सामी सदाई, माणिन दुर दरस जा।",
        ],
        "lines_roman": [
            "janī liva lāī, se sabha lāla gulāla thiyā,",
            "jata, bicārā, pāolī, mocī, khatī, nāī,",
            "caṛhiyā aṇī aja te, viñāī vāī,",
            "sāmī sadāī, māṇina dura darasa jā.",
        ],
        "hi": [
            "जिन-जिन ने प्रभु से सच्ची लौ लगाई, वे सब लाल-गुलाल (अनमोल माणिक) हो गए!",
            "जत, बेचारे, जुलाहे (पाओली), मोची, धोबी और नाई—",
            "सभी ने व्यर्थ बकवास छोड़ आज ही अध्यात्म के शिखर पर चढ़ाई कर दी,",
            "और सामी कहते हैं, वे सदा प्रभु-दर्शन के मोती भोग रहे हैं!",
        ],
        "en": [
            "All who fixed true longing turned into glowing rubies!",
            "Camel-herders, humble laborers, weavers, cobblers, washermen, barbers—",
            "Dropping idle chatter, today they climbed straight to the crest,",
            "Savoring forever, says Saami, the pearls of divine vision!",
        ],
        "poetic_hi": (
            "जिसने सच्ची लौ लगाई, सब लाल-गुलाल हुए,\n"
            "जत, बिचारा, पाओली, मोची, खती, नाई सब निहाल हुए;\n"
            "छोड़ के कोरी वाई, आज चोटी चढ़े अपार—\n"
            "सामी माणें सदा दरस के मोती बे-शुमार।"
        ),
        "poetic_en": (
            "Whoever kept true longing glowed like rubies red and bright—\n"
            "Herder, weaver, cobbler, washerman, barber stood in light.\n"
            "They ditched empty gossip, climbed the peak without delay—\n"
            "And pocket pearls of vision, says Saami, day by day!"
        ),
        "explanation_hi": "भक्ति का क्रांतिकारी उद्घोष: ऊँच-नीच या जाति नहीं, केवल सच्ची लौ मनुष्य को लाल-गुलाल (रत्न) बनाती है।",
        "explanation_en": "A fierce egalitarian verse: sincere longing turns every working caste alike into priceless rubies.",
    },
    {
        "uid": "saami_bhakti_be_043",
        "sloka_num": 72,
        "orig_sloka_num": 43,
        "sub_section": "Bhakti (Be)",
        "book_page": 25,
        "pdf_page": 534,
        "variants_note": "fn.1 छॾी (leaving); fn.2 दकी (pushing aside/hiding); app. 'जंहिं (को)'",
        "lines_dev": [
            "सामी कीन रजी, ॻाल्हियूं बुधी तुंहींजूं,",
            "तुंहींजे कारणि सुपिरिन, ॾिनुमि सभु तजी,",
            "मिटी लायमि मुंह खे, बुधी जग सजी,",
            "ॾेई दरसु कढी, पाणु लखाईं कीनकी।",
        ],
        "lines_roman": [
            "sāmī kīna rajī, ɠālhiyūṁ budhī tuṁhīṁjūṁ,",
            "tuṁhīṁje kāraṇi supirina, ɗinumi sabhu tajī,",
            "miṭī lāyami muṁha khe, budhī jaga sajī,",
            "ɗeī darasu kaḍhī, pāṇu lakhāīṁ kīnakī.",
        ],
        "hi": [
            "सामी कहते हैं, तेरी ही बातें सुन-सुनकर मन फिर भी तृप्त नहीं होता;",
            "हे प्रियतम! तेरे लिए मैंने सब कुछ त्यागकर सौंप दिया।",
            "सारे जगत की बातों से मुँह पर मिट्टी मल ली (लज्जा छोड़ दी)—",
            "अब तो अपना दर्शन देकर मुझे अपना आपा क्यों नहीं दिखाते?",
        ],
        "en": [
            "Hearing Your tales, says Saami, this heart never grows full;",
            "For Your sake, Beloved, I abandoned and surrendered everything.",
            "Smearing dust across my face to care nothing for the whole world's talk—",
            "Reveal Your vision cleanly now—why still hide Yourself?",
        ],
        "poetic_hi": (
            "सामी तेरी बातें सुन जी कभी न हुआ तृप्त,\n"
            "तेरे कारण सुपिरिन सब कुछ दिया मैंने तज;\n"
            "जग की सुन मुँह मिट्टी मल छोड़ी लाज अपार—\n"
            "अब तो दरस दिखा दे, क्यों छिपा रहे सरकार?"
        ),
        "poetic_en": (
            "No tale of Yours, says Saami, ever satisfies this thirst,\n"
            "For Your sake, O Beloved, I gave up the world right first.\n"
            "I wiped off pride with humble dust past gossip's hollow stare—\n"
            "Now step out clear before my eyes; why hide out anywhere?"
        ),
        "explanation_hi": "प्रेम की मीठी उलाहना: दुनिया की लोक-लाज छोड़कर सब सौंप दिया, अब और परदा न रखो।",
        "explanation_en": "A lover's bold complaint: after throwing shame and world away, why keep the curtain drawn?",
    },
    {
        "uid": "saami_bhakti_be_044",
        "sloka_num": 73,
        "orig_sloka_num": 44,
        "sub_section": "Bhakti (Be)",
        "book_page": 25,
        "pdf_page": 534,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "रखी जन रजा, परची पांहिंजे पिउ सां,",
            "से करणी खों फारिगु थिया, छॾी लोक लजा,",
            "मिली कनि मजा, सामी शुद्ध सरूप सां।",
        ],
        "lines_roman": [
            "rakhī jana rajā, paracī pāṁhiṁje piu sāṁ,",
            "se karaṇī khoṁ phārigu thiyā, chaɗī loka lajā,",
            "milī kani majā, sāmī śuddha sarūpa sāṁ.",
        ],
        "hi": [
            "जिन्होंने अपने प्रियतम से रीझकर उसकी रज़ा को सिर-माथे रखा,",
            "वे लोक-लाज छोड़कर दिखावे के कर्मों से मुक्त हो गए।",
            "सामी कहते हैं, वे अब शुद्ध निज-स्वरूप के संग मिलकर आनंद मनाते हैं।",
        ],
        "en": [
            "Those who pleased their Beloved and accepted Divine will gladly,",
            "Dropped worldly shame and grew free of forced, showy deeds.",
            "United with pure true Form, says Saami, they revel in delight.",
        ],
        "poetic_hi": (
            "रीझ के प्रिय की रज़ा जिन्होंने सिर-माथे धर ली,\n"
            "लोक-लाज को छोड़, दिखावे से छुट्टी कर ली;\n"
            "शुद्ध सरूप के संग मिल सामी मनाएँ मौज—\n"
            "बिन बंधन के प्रेम में सदा अखंड खोज।"
        ),
        "poetic_en": (
            "Who gladly smiled and honored the Beloved's sovereign will,\n"
            "Left social shame and rigid stunts behind upon the hill.\n"
            "Merged close inside pure Being, says Saami, light as air—\n"
            "They taste quiet celebration free of every snare."
        ),
        "explanation_hi": "'करणी खों फारिगु'—जब प्रेम की रज़ा स्वीकार हो जाए तो बोझिल कर्मकांड का तनाव समाप्त हो जाता है।",
        "explanation_en": "Saying yes to divine will frees you from tense, performative righteousness.",
    },
    {
        "uid": "saami_bhakti_be_045",
        "sloka_num": 74,
        "orig_sloka_num": 45,
        "sub_section": "Bhakti (Be)",
        "book_page": 25,
        "pdf_page": 534,
        "variants_note": "3-line sloka; app. 'जंहिं (को)', 'खे (को)', 'जी (को)'",
        "lines_dev": [
            "ॾिठो जन दीदारु, सामी सुपिरिन जो,",
            "चढ़ियो रहे चित जी, नैननि खे तकरारु,",
            "अतरे नाल खुमारु, अठई पहर अखिन में।",
        ],
        "lines_roman": [
            "ɗiṭho jana dīdāru, sāmī supirina jo,",
            "caṛhiyo rahe cita jī, nainani khe takarāru,",
            "atare nāla khumāru, aṭhaī pahara akhina meṁ.",
        ],
        "hi": [
            "जिन्होंने अपने प्रियतम का दीदार कर लिया, सामी कहते हैं,",
            "उनके चित्त पर एक निराला नशा चढ़ा रहता है और आँखें पलक झपकाने से भी झगड़ती हैं।",
            "उनकी आँखों में आठों पहर मानो इत्र-सुगंध जैसा प्रेम-खुमार छाया रहता है।",
        ],
        "en": [
            "Those who caught sight of the Beloved's face, says Saami,",
            "Wear steady rapture on the mind while eyes quarrel even with blinking;",
            "Perfumed intoxication lingers inside their gaze all eight watches.",
        ],
        "poetic_hi": (
            "जिन देखा सामी सुपिरिन का अद्भुत दीदार,\n"
            "चित्त पे चढ़ा खुमार रहे, नैन करें तकरार;\n"
            "आठों पहर आँखों में इत्र-सा रहे ख़ुमार—\n"
            "पलक झपके कैसे भला जब सन्मुख हो दिलदार?"
        ),
        "poetic_en": (
            "Who once beheld the Beloved's living countenance, says Saami,\n"
            "Carries bright wonder while the eyes refuse to blink away.\n"
            "Sweet perfume-drunk serenity fills every waking glance—\n"
            "All twenty-four hours shining in one unbroken trance."
        ),
        "explanation_hi": "'अतरे नाल खुमारु'—प्रेम का नशा कड़वी मदिरा नहीं, इत्र जैसी शीतल-सुगंधित मदहोशी है।",
        "explanation_en": "Not dizzy liquor—vision leaves eyes soaked in the cool fragrance of rosewater and perfume.",
    },
    {
        "uid": "saami_bhakti_be_046",
        "sloka_num": 75,
        "orig_sloka_num": 46,
        "sub_section": "Bhakti (Be)",
        "book_page": 26,
        "pdf_page": 535,
        "variants_note": "Part 2 Bhakti (Be) #46",
        "lines_dev": [
            "जागी ॾिठो जन, सामी सुपिरिन खे,",
            "से लखननि जे निरवार खों, पलक न पासो कनि,",
            "तध गरमी दुख भुख अज, सरती सभ सहनि,",
            "अठई पहर रहनि, अखियूं बधी हथड़ा।",
        ],
        "lines_roman": [
            "jāgī ɗiṭho jana, sāmī supirina khe,",
            "se lakhanani je niravāra khoṁ, palaka na pāso kani,",
            "tadha garamī dukha bhukha aja, saratī sabha sahani,",
            "aṭhaī pahara rahani, akhiyūṁ badhī hathaṛā.",
        ],
        "hi": [
            "जिन्होंने जागकर अपने प्रियतम को देख लिया, सामी कहते हैं,",
            "वे उन सत्य-लक्षणों के निश्चय से एक पलक भी पीछे नहीं हटते।",
            "सर्दी, गर्मी, दुख, भूख और प्यास—सब सहज धैर्य से सह लेते हैं,",
            "और आठों पहर मानो आँखों पर हाथ जोड़े विनम्र समर्पण में रहते हैं।",
        ],
        "en": [
            "Those who woke and saw the Beloved directly, says Saami,",
            "Never swerve one blink from certainty of those sure signs.",
            "Cold, heat, sorrow, hunger, and thirst—they endure all patiently,",
            "Standing all eight watches with eyes lowered and palms joined in grace.",
        ],
        "poetic_hi": (
            "जाग के जिनने देख लिया सामी सुपिरिन पास,\n"
            "पलक भर न डोलें कभी सत्य-लखन विश्वास;\n"
            "सर्दी, गरमी, दुख-भूख सहें वे धैर्य अपार—\n"
            "आठों पहर अखियूँ झुकी, जुड़े हाथ निहार।"
        ),
        "poetic_en": (
            "Who woke and met the Beloved right in steady light,\n"
            "Refuse to drift a single blink away from inner sight.\n"
            "Frost, heat, hunger, thirst, and grief pass quietly as rain—\n"
            "Palms folded across every hour, steady, mild, and plain."
        ),
        "explanation_hi": "सच्चे दर्शन का चिह्न सर्दी-गर्मी व दुख-सुख में समता और अटूट विनम्रता है।",
        "explanation_en": "Proof of genuine vision shows up in quiet stamina through heat, cold, hunger, and folded hands.",
    },
    {
        "uid": "saami_bhakti_be_047",
        "sloka_num": 76,
        "orig_sloka_num": 47,
        "sub_section": "Bhakti (Be)",
        "book_page": 26,
        "pdf_page": 535,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "ॾिनी अलख परे, मूरत महबूबन जी,",
            "जीअण मरण दुख सुख जी, आपदा सभ टरे,",
            "सामी जीउ ठरे, सुम्हियो सुखपति सेज ते।",
        ],
        "lines_roman": [
            "ɗinī alakha pare, mūrata mahabūbana jī,",
            "jīaṇa maraṇa dukha sukha jī, āpadā sabha ṭare,",
            "sāmī jīu ṭhare, sumhiyo sukhapati seja te.",
        ],
        "hi": [
            "अलक्ष्य से परे उस प्रियतम की दिव्य मूरत जब प्रकट हो गई,",
            "तब जीने-मरने और सुख-दुख की सारी आपदाएँ टल गईं।",
            "सामी कहते हैं, जी शांत-शीतल होकर सुख-सम्राट की सेज पर निश्चिंत सो गया!",
        ],
        "en": [
            "When the Beloved's image dawned past the invisible horizon,",
            "Every calamity of birth, death, pleasure, and grief rolled away.",
            "The heart cooled completely, says Saami, sleeping carefree on sovereignty's couch!",
        ],
        "poetic_hi": (
            "अलख पार की मूरत जब हिय में दीनी आप,\n"
            "जनम-मरण औ सुख-दुख का मिटा सकल संताप;\n"
            "शीतल हो मन-प्राण सामी सुख से गए सोय—\n"
            "सुखपति की सेज पे अब चिंता रही न कोय।"
        ),
        "poetic_en": (
            "When the Beloved's radiance shone past the unseen wall,\n"
            "Storms of birth, death, grief, and gain stopped threatening at all.\n"
            "The heart grew cool, says Saami, stretching out without a care—\n"
            "Asleep upon a royal bed with quiet everywhere."
        ),
        "explanation_hi": "प्रियतम का एक स्पष्ट झलक सारे द्वंद्व की आपदाओं को टालकर निश्चिंत विश्राम देता है।",
        "explanation_en": "One steady glimpse past the curtain dismisses all storm warnings and lets the heart finally rest.",
    },
    {
        "uid": "saami_bhakti_be_049",
        "sloka_num": 77,
        "orig_sloka_num": 49,
        "sub_section": "Bhakti (Be)",
        "book_page": 27,
        "pdf_page": 536,
        "variants_note": "Part 2 Bhakti (Be) #49 (#48 on p.535 deferred due to faded L3 ink)",
        "lines_dev": [
            "जंहिंखे रसु आयो, भारी भाउ भगति जो,",
            "तंहिं मिली साध संगति सां, संसो मिटायो,",
            "लंघी चढ़ियो लख ते, विरले वरायो,",
            "सामी समायो, ॾिसी सभु आलम में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, bhārī bhāu bhagati jo,",
            "taṁhiṁ milī sādha saṁgati sāṁ, saṁso miṭāyo,",
            "laṁghī caṛhiyo lakha te, virale varāyo,",
            "sāmī samāyo, ɗisī sabhu ālama meṁ.",
        ],
        "hi": [
            "जिसे प्रेम-भक्ति का गहरा रस चखने को मिल गया,",
            "उसने साधु-संगत में मिलकर अपना सारा संदेह मिटा दिया।",
            "लाखों से पार ऊपर चढ़कर उस विरले ने लक्ष्य को पा लिया—",
            "और सामी कहते हैं, पूरे संसार में उसी एक को देख वह स्वयं उसी में समा गया।",
        ],
        "en": [
            "Who tasted the rich nectar of heartfelt devotion,",
            "Met good company and dissolved every lingering doubt.",
            "Crossing beyond a hundred thousand rungs, that rare soul climbed to the Goal—",
            "Seeing the One in all the cosmos, says Saami, they merged right in.",
        ],
        "poetic_hi": (
            "जिसने चखा गहरा रस प्रेम-भक्ति वाला,\n"
            "साधु-संगति में मिटा दिया संसो-भ्रम सारा;\n"
            "लाख लाँघ के चढ़ गया कोई विरला ही पार—\n"
            "सारे आलम में देख उसे सामी हुआ एकाकार।"
        ),
        "poetic_en": (
            "Whoever sipped the deeper draft of tender bhakti's grace,\n"
            "Erased all doubt in company where kindly voices trace.\n"
            "Stepping beyond a hundred thousand gates, rare winners climb—\n"
            "See One across the cosmos, says Saami, merged past time."
        ),
        "explanation_hi": "भक्ति का रस जब सत्संग से जुड़ता है तो लाखों सीमाएँ पार कर सारा संसार एक ही स्वरूप में सिमट जाता है।",
        "explanation_en": "Add good company to sincere bhakti, and one-pointed vision expands until cosmos and Self merge.",
    },
    {
        "uid": "saami_bhakti_be_050",
        "sloka_num": 78,
        "orig_sloka_num": 50,
        "sub_section": "Bhakti (Be)",
        "book_page": 27,
        "pdf_page": 536,
        "variants_note": "apparatus: 'जंहिंजो (को)', 'बोरी भारु', 'लहरी (को)', 'हिन (को)'",
        "lines_dev": [
            "जिन जो मुंहु महबूब ॾे, से उरवार न पारि,",
            "लती तन जो लखियो, जिते बेड़ी न भारि,",
            "थड़ लहिरियूं लख तार, तनि नजरि न आयूं नैण रे।",
        ],
        "lines_roman": [
            "jina jo muṁhu mahabūba ɗe, se uravāra na pāri,",
            "latī tana jo lakhiyo, jite beṛī na bhāri,",
            "thaṛa lahiriyūṁ lakha tāra, tani najari na āyūṁ naiṇa re.",
        ],
        "hi": [
            "जिनका मुख सदा अपने प्रियतम की ओर रहता है, वे न इस पार अटकते हैं न उस पार;",
            "उन्हें वहीं की झलक मिल जाती है जहाँ न नाव की ज़रूरत है न बोझ की।",
            "उनकी आँखों के सामने लाखों उफनती लहरों का ठौर भी कोई अस्तित्व नहीं रखता!",
        ],
        "en": [
            "Whose faces turn steadily toward the Beloved belong neither to this shore nor that;",
            "They glimpse the shoreless realm needing neither boat nor freight.",
            "Before their gaze, even a hundred thousand towering waves vanish completely!",
        ],
        "poetic_hi": (
            "जिनका मुख महबूब ओर, न इस पार न उस पार,\n"
            "पा लिया ऐसा घाट जहाँ न बेड़ी न कोई भार;\n"
            "लाखों उठती लहरें भी न तिनके आगे ठहरें—\n"
            "प्रेम-नज़र में सामी सब तरंगें एक ही लय में बहें।"
        ),
        "poetic_en": (
            "Whose gaze stays on the Beloved belongs to neither bank,\n"
            "They found a place past ferryboat, freight, oar, and plank.\n"
            "A hundred thousand surging waves dissolve beneath that stare—\n"
            "Nothing shakes an eye fixed deep beyond the storm out there."
        ),
        "explanation_hi": "'जिते बेड़ी न भारि'—परम तट वह नहीं जहाँ नाव से पहुँचे, बल्कि वह है जहाँ से नाव और लहर दोनों की चिंता खत्म हो जाए।",
        "explanation_en": "Look solely at the Beloved, and both ferryboats and towering storms fade into backdrop.",
    },
    {
        "uid": "saami_bhakti_be_051",
        "sloka_num": 79,
        "orig_sloka_num": 51,
        "sub_section": "Bhakti (Be)",
        "book_page": 27,
        "pdf_page": 536,
        "variants_note": "Part 2 Bhakti (Be) #51; classic patasha (sugar-drop) dissolving in water",
        "lines_dev": [
            "अची घरि वासो, सामी सुपिरिन कियो,",
            "महबूबन जे मुंह खों, करियां कीअं पासो,",
            "पाणु न रहियो पाण में, ॾिसी तमाशो,",
            "जीअं पताशो, पाणीअ मंझि पाणी थियो।",
        ],
        "lines_roman": [
            "acī ghari vāso, sāmī supirina kiyo,",
            "mahabūbana je muṁha khoṁ, kariyāṁ kīaṁ pāso,",
            "pāṇu na rahiyo pāṇa meṁ, ɗisī tamāśo,",
            "jīaṁ patāśo, pāṇīa maṁjhi pāṇī thiyo.",
        ],
        "hi": [
            "सामी कहते हैं, प्रियतम ने स्वयं मेरे घर आकर डेरा डाल दिया;",
            "अब मैं अपने महबूब के मुख से भला अपना मुँह कैसे फेरूँ?",
            "यह अद्भुत तमाशा देख मेरा अपना आपा ही मुझमें न रहा—",
            "जैसे पानी में घुलते ही बताशा स्वयं पानी ही हो जाता है!",
        ],
        "en": [
            "The Beloved arrived and made a home right inside my house, says Saami;",
            "How could I ever turn my face away from such a Beloved?",
            "Watching this wondrous play, no separate self remained in me—",
            "Just as a sugar-drop dissolves and turns wholly into water!",
        ],
        "poetic_hi": (
            "मेरे घर ही आ बसे सामी आज मेरे दिलदार,\n"
            "कैसे मुख फेरूँ अब छोड़ ऐसा प्यार?\n"
            "तमाशा देख मेरा आपा मुझमें कहीं न रहा—\n"
            "जैसे घुलता बताशा पाणी में पाणी ही हो गया!"
        ),
        "poetic_en": (
            "Right inside my humble house the Friend took up a stay,\n"
            "How could I ever tilt my face or wander off away?\n"
            "Watching this astonishing show, my 'self' slipped clean away—\n"
            "Like sugar-candy turning water inside the bright bay!"
        ),
        "explanation_hi": "बताशा पानी में घुलकर पानी ही हो जाता है—भक्त और भगवान के एकाकार की सबसे मधुर भारतीय उपमा।",
        "explanation_en": "Drop a sugar-puff in tea and watch separate shape vanish into sweetness: Saami's gentlest Advaita image.",
    },
    {
        "uid": "saami_bhakti_be_052",
        "sloka_num": 80,
        "orig_sloka_num": 52,
        "sub_section": "Bhakti (Be)",
        "book_page": 28,
        "pdf_page": 537,
        "variants_note": "3-line sloka; app. 'वियो (को)', 'वेनो (को)'",
        "lines_dev": [
            "अगु न ॼाणुं ॼाण, न को साह बिही जो हिकड़ो,",
            "लाई चसु चरियो करे, पोइ कढी वई पाण,",
            "हाणे थियो लियो मंझि वठाण, पानी पांहिंजो पियो।",
        ],
        "lines_roman": [
            "agu na ñāṇuṁ ñāṇa, na ko sāha bihī jo hikaṛo,",
            "lāī casu cariyo kare, poi kaḍhī vaī pāṇa,",
            "hāṇe thiyo liyo maṁjhi vaṭhāṇa, pānī pāṁhiṁjo piyo.",
        ],
        "hi": [
            "पहले न कोई ज्ञान की गुमान-भरी समझ थी, न एक क्षण बैठकर साँस लेने की ख़बर;",
            "प्रेम की एक चिनगारी ने ऐसा बावली कर दिया कि 'मैं' को ही बाहर निकाल दिया।",
            "अब तो वह अपने ही घर-ठिकाने (वठाण) में लीन होकर अपना ही अमृत-पानी पी रहा है!",
        ],
        "en": [
            "First there was zero proud knowing, not even a single resting breath;",
            "Then a spark of madness swept in and drove the ego out.",
            "Now wholly absorbed inside its own abode, it drinks its own clear water!",
        ],
        "poetic_hi": (
            "पहले थी न ज्ञान-समझ, न टिकने की कोइ साँस,\n"
            "प्रेम की चस ने बावला कर दूर करी सब फाँस;\n"
            "अब निज ही वठाण में लीन हो सामी आज—\n"
            "अपना पानी आप पीवे, पूरा हुआ सब काज।"
        ),
        "poetic_en": (
            "At first no clever knowing stirred, no pause to catch a breath,\n"
            "Then sudden love struck wild and flushed old ego out to death.\n"
            "Now tucked inside its native house, completely reconciled—\n"
            "It drinks from its own crystal spring, quiet, whole, and mild."
        ),
        "explanation_hi": "'पानी पांहिंजो पियो'—बाहर की प्यास शांत होती है जब आत्मा अपने ही स्रोत से पीने लगे।",
        "explanation_en": "No more begging wells down the road: awakening teaches you to drink straight from your own spring.",
    },
    {
        "uid": "saami_bhakti_be_053",
        "sloka_num": 81,
        "orig_sloka_num": 53,
        "sub_section": "Bhakti (Be)",
        "book_page": 28,
        "pdf_page": 537,
        "variants_note": "fn.1 सरा = काना गाह जो किस्मु (reeds); fn.2 घुघ = मींह वस्यो (heavy rain/mist); fn.3 किरां = ओंदाही (darkness); fn.4 नांव = गोटु (village/refuge)",
        "lines_dev": [
            "लखीअ लधो नांव, अची दरि दोस्तन जे,",
            "पिरिन धरियो पांहिंजो, निमाणीअ ते नांव,",
            "सुका सरा सावा थिया, अऊं घुघ किरां,",
            "अची तिरीस आउं, सामी सभ दुखन खों।",
        ],
        "lines_roman": [
            "lakhīa ladho nāṁva, acī dari dostana je,",
            "pirina dhariyo pāṁhiṁjo, nimāṇīa te nāṁva,",
            "sukā sarā sāvā thiyā, aūṁ ghugha kirāṁ,",
            "acī tirīsa āuṁ, sāmī sabha dukhana khoṁ.",
        ],
        "hi": [
            "प्रियतम के द्वार पर आकर इस विनीत आत्मा ने अपना सच्चा ठिकाना पा लिया;",
            "प्रियतम ने स्वयं इस दीन-निमाणी पर अपनी कृपा का हाथ (नाम) रख दिया।",
            "बरसते मेघों और अंधियारे के बीच सूखे सरकंडे फिर से हरे हो उठे—",
            "सामी कहते हैं, अब मैं आकर सभी दुखों से पार तर गई!",
        ],
        "en": [
            "Arriving at the Beloved's door, this humble soul found safe harbor;",
            "The Friend bestowed His very Name upon the meek one.",
            "Through rainclouds and dark gloom, dry withered reeds grew green again—",
            "Now I have come and crossed clear past all sorrows, says Saami!",
        ],
        "poetic_hi": (
            "दोस्तन के द्वारे आ इस दीन ने पाया ठाम,\n"
            "प्रियतम ने निमाणी पे आप धरा निज नाम;\n"
            "सूखे सरकंडे हरे हुए, बरसा कृपा का मेह—\n"
            "सामी सब दुखों से तिर गई, छूट गई सब देह।"
        ),
        "poetic_en": (
            "Arriving at the Beloved's door, the humble found a home,\n"
            "The Friend inscribed His sheltering Name where barefoot wanderers roam.\n"
            "Dry reeds turned green beneath soft rain across the darkened plain—\n"
            "I crossed right past all sorrows now, says Saami, free of pain."
        ),
        "explanation_hi": "प्रियतम की कृपा सूखे सरकंडों को फिर हरा कर देती है—सबसे निराश हृदय भी नवजीवन पा लेता है।",
        "explanation_en": "Grace turns brown reeds emerald overnight; no heart is ever too dry for rain.",
    },
    {
        "uid": "saami_bhakti_be_054",
        "sloka_num": 82,
        "orig_sloka_num": 54,
        "sub_section": "Bhakti (Be)",
        "book_page": 28,
        "pdf_page": 537,
        "variants_note": "3-line sloka; love-wine & Mihran ocean",
        "lines_dev": [
            "पियाली मंझूं प्रेम जी, दुखोथी दौलत,",
            "पीतो जन भरि करे, से थिया मतारा मस्त,",
            "से कचिनि कीन अखत, माहिजु थिया महराण में।",
        ],
        "lines_roman": [
            "piyālī maṁjhūṁ prema jī, dukhothī daulata,",
            "pīto jana bhari kare, se thiyā matārā masta,",
            "se kacini kīna akhata, māhiju thiyā maharāṇa meṁ.",
        ],
        "hi": [
            "प्रेम के प्याले के भीतर ही अनमोल दौलत छिपी होती है;",
            "जिन्होंने इसे भर-भरकर पिया, वे मतवाले और मस्त हो गए।",
            "वे फिर कचहरी या लोक-कथाओं के चक्कर में नहीं फँसते—सागर (महराण) में मिलकर स्वयं सागर हो जाते हैं!",
        ],
        "en": [
            "Inside the cup of love sits hidden treasure beyond price;",
            "Those who filled and drank it deep became intoxicated with bliss.",
            "No worldly claim binds them again—dissolved wholly into the boundless ocean (Mihran)!",
        ],
        "poetic_hi": (
            "प्रेम के प्याले बीच ही सच्ची दौलत जान,\n"
            "जिन भर-भर पिया इसे, हुए मतवारे सुजान;\n"
            "दुनिया के झंझटों से सामी वे अब दूर हैं—\n"
            "महराण सागर में समा, आनंद से भरपूर हैं।"
        ),
        "poetic_en": (
            "Inside love's modest earthenware sits wealth no mint can hold,\n"
            "Who filled the brim and drank it deep grew luminous and bold.\n"
            "No petty trial holds them down, no courtroom, bell, or pen—\n"
            "Dissolved inside the Mihran sea, at home for good again."
        ),
        "explanation_hi": "'पियाली मंझूं प्रेम जी'—तीन पंक्तियों में प्रेम की मस्ती और महासागर में विलय का सुंदर चित्र।",
        "explanation_en": "Three compact lines: drink love's modest cup and watch your drop join the Mihran ocean.",
    },
    {
        "uid": "saami_bhakti_be_055",
        "sloka_num": 83,
        "orig_sloka_num": 55,
        "sub_section": "Bhakti (Be)",
        "book_page": 29,
        "pdf_page": 538,
        "variants_note": "fn.1 बा-हाल (soundly, truly); fn.2 आमो (tiny speck); fn.3 निशान; fn.4 जरो (atom); app. 'तंहिंजी (को)', 'जगत (को)', 'बे-हाल (को)'",
        "lines_dev": [
            "बंदगी बा-हाल, करोड़न मंझूं को करे,",
            "मिटियो जंहिंजे मन मां, सामी जग जंजालु,",
            "रहियो न रतीअ जेतरी, हिन मथे रति रवालु,",
            "मंझी हाल निहालु, मिली थियो महबूब सां।",
        ],
        "lines_roman": [
            "baṁdagī bā-hāla, karoṛana maṁjhūṁ ko kare,",
            "miṭiyo jaṁhiṁje mana māṁ, sāmī jaga jaṁjālu,",
            "rahiyo na ratīa jetarī, hina mathe rati ravālu,",
            "maṁjhī hāla nihālu, milī thiyo mahabūba sāṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही सच्चे दिल और सचेत भाव से बंदगी करता है,",
            "जिसके मन से, सामी कहते हैं, जगत का सारा जंजाल मिट गया।",
            "उसके भीतर रत्ती भर या अणु भर भी मैल और निशान नहीं बचता—",
            "अपने आनंद में निहाल होकर वह सीधे प्रियतम से मिल जाता है!",
        ],
        "en": [
            "Scarcely one in millions performs worship whole and true,",
            "Whose mind has cleared away, says Saami, all the world's entanglements.",
            "Not a grain or speck of dust remains upon that brow—",
            "Radiant in blissful grace, they merge straight into the Beloved!",
        ],
        "poetic_hi": (
            "सच्ची बंदगी बा-हाल करोड़ों में कोइ करे,\n"
            "जिसके मन से सामी जग-जंजाल मिट झरे;\n"
            "रत्ती भर भी न रहे उस पे मैल या निशान—\n"
            "हाल-निहाल हो मिले महबूब से सुजान।"
        ),
        "poetic_en": (
            "One soul in millions worships clean with living, open breath,\n"
            "Untangled from the market's knots and quieted of death.\n"
            "Not one red speck of clinging dust stays clinging to their crown—\n"
            "Glowing bright with blissful peace, the Beloved takes them home."
        ),
        "explanation_hi": "'बंदगी बा-हाल'—सिर्फ रस्म-अदायगी नहीं, बल्कि जंजाल-रहित सचेत हृदय की जीवित उपासना।",
        "explanation_en": "'Bandagi ba-hal' contrasts living, uncluttered worship with mechanical routine.",
    },
    {
        "uid": "saami_bhakti_be_056",
        "sloka_num": 84,
        "orig_sloka_num": 56,
        "sub_section": "Bhakti (Be)",
        "book_page": 29,
        "pdf_page": 538,
        "variants_note": "app. 'तुंहींजी (को)', 'रचियो (को)'; giant banyan tree metaphor",
        "lines_dev": [
            "जागीयो भगति अंकूरु, वरखा सां गुरूअ जी,",
            "सो वधी बोड़ बिरछु थियो, दह दिसां भरपूरु,",
            "तंहिं साखी फलु लगो, अनीह आतम सूरु,",
            "हाजिरा हजूरु, सामी ॾिसी न रहियो।",
        ],
        "lines_roman": [
            "jāgīyo bhagati aṁkūru, varakhā sāṁ gurūa jī,",
            "so vadhī boṛa birachu thiyo, daha disāṁ bharapūru,",
            "taṁhiṁ sākhī phalu lago, anīha ātama sūru,",
            "hājirā hajūru, sāmī ɗisī na rahiyo.",
        ],
        "hi": [
            "गुरु-कृपा की वर्षा से भीतर भक्ति का अंकुर फूटकर जाग उठा,",
            "और बढ़ते-बढ़ते दसों दिशाओं में फैला विशाल वट-वृक्ष (बोड़) बन गया।",
            "उस पर अद्वितीय आत्म-सूर्य रूपी साक्षी-फल लगा—",
            "तब सामी कहते हैं, प्रत्यक्ष उपस्थित प्रभु को देख कुछ और शेष ही न रहा!",
        ],
        "en": [
            "By the Guru's rain, devotion's tender sprout awoke within,",
            "Growing into a mighty banyan tree filling all ten directions.",
            "On its branches ripened the Witness-fruit, the matchless sun of Self—",
            "Seeing the Lord vividly present, says Saami, nothing else remained!",
        ],
        "poetic_hi": (
            "गुरु-कृपा की बरखा से भक्ति-अंकुर जाग उठा,\n"
            "बढ़के बना विशाल बड़, दसों दिश में छाया घना;\n"
            "उस पे लगा साखी फल, अनुपम आतम-सूर—\n"
            "सामी हाज़िर-हज़ूर देख, मिटा हर दूर-दस्तूर।"
        ),
        "poetic_en": (
            "The Guru's rain woke bhakti's shoot straight through the quiet loam,\n"
            "It swelled into a banyan filling all ten quarters home.\n"
            "Its branches bore the Witness fruit, the matchless sun inside—\n"
            "Before the vivid Present Lord, says Saami, all else died."
        ),
        "explanation_hi": "गुरु की कृपा बरसात है, भक्ति का नन्हा अंकुर विशाल वट-वृक्ष बनता है और उस पर आत्म-सूर्य का फल लगता है।",
        "explanation_en": "Rain, sprout, ten-direction banyan, solar fruit: Saami's sweeping picture of how devotion matures.",
    },
    {
        "uid": "saami_bhakti_be_057",
        "sloka_num": 85,
        "orig_sloka_num": 57,
        "sub_section": "Bhakti (Be)",
        "book_page": 29,
        "pdf_page": 538,
        "variants_note": "3-line finale; fn.5 तोॾी = राग जो किस्मु (Raga Todi); closes Bhakti chapter!",
        "lines_dev": [
            "कतण जी कोढी, अंतु अबोली न करे,",
            "सामी सदाई रहे, आंगण में ओधी,",
            "तंदु तंदु सां तोॾी, ॻाल्ह गैर कढी करे।",
        ],
        "lines_roman": [
            "kataṇa jī koḍhī, aṁtu abolī na kare,",
            "sāmī sadāī rahe, āṁgaṇa meṁ odhī,",
            "taṁdu taṁdu sāṁ toḍī, ɠālha gaira kaḍhī kare.",
        ],
        "hi": [
            "सच्ची कताई करने वाली (भक्त) कभी भी काम छोड़ अबोली (अहंकार से मूक) नहीं होती;",
            "सामी कहते हैं, वह सदा अपने आँगन में झुककर नम्रता से सूत कातती रहती है—",
            "और पराए भेद-विचार निकालकर एक-एक तागा तोड़ी राग की तान में जोड़ती रहती है!",
        ],
        "en": [
            "The eager spinner never quits or turns proudly silent,",
            "Humbly bent in her own courtyard, says Saami, she keeps spinning—",
            "Clearing every thought of 'other,' she weaves thread after thread in Raga Todi!",
        ],
        "poetic_hi": (
            "सूत कातणे वाली सच्ची, कधी न हो उदास,\n"
            "सामी अपने आँगन में झुकी करे अभ्यास;\n"
            "गैर-भेद सब निकाल के, जोड़े इक-इक तार—\n"
            "तोड़ी राग में गाए नाम, निज चरखे की झंकार।"
        ),
        "poetic_en": (
            "The ardent spinner never sulks or lays her wheel away,\n"
            "Bent humbly in her courtyard, she keeps spinning day by day.\n"
            "Clearing out all thoughts of 'other,' fiber joins to thread—\n"
            "Singing morning Raga Todi till every knot is shed."
        ),
        "explanation_hi": "भक्ति अंग का मधुर समापन: चरखा कातने वाली की लगन, आँगन की विनम्रता और सुबह के तोड़ी राग की लय।",
        "explanation_en": "Closing Bhakti: humble courtyard spinning turning each breath into morning Raga Todi.",
    },
]
