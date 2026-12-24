#!/usr/bin/env python3
"""Batch 5.4e: Agyani (Be) #19-36 (san_0570.pdf pp.145-150, book pp.130-135).

Chapter sloka_num: 74..91 (orig_sloka_num: 19..36 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "घट-आकाश महा-आकाश, समता और निर्भय आत्म-दर्शन (भाग 1, अलिफ़ 1–55 व बे 1–36)",
    "theme_en": "Pot-Space and Infinite Sky, Equanimity and Fearless Self-Vision (Alif #1–55 & Be #1–36)",
    "source_ref": "san_0570 Part 1, book pp. 105–135 (PDF pp. 120–150), Agyani (Alif #1–55, Be #1–36)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_019",
        "sloka_num": 74,
        "orig_sloka_num": 19,
        "sub_section": "Agyani (Be)",
        "book_page": 130,
        "pdf_page": 145,
        "variants_note": "line 4 first two words show faint ink smudge in scan; read contextually as 'तपु भजनु सियारो'",
        "lines_dev": [
            "मुंहं कारो, मोचारो, अंदर कारी आदमीअ कों,",
            "समुझे सुजाणु को सूरमो, इहो इशारो,",
            "चढ़े वजाए चित ते, निरभउ नगारो,",
            "तपु भजनु सियारो, सामी वहे सरीर में।",
        ],
        "lines_roman": [
            "muṁhaṁ kāro, mocāro, aṁdara kārī ādamīa koṁ,",
            "samujhe sujāṇu ko sūramo, iho iśāro,",
            "caṛhe vajāe cita te, nirabhau nagāro,",
            "tapu bhajanu siyāro, sāmī vahe sarīra meṁ.",
        ],
        "hi": [
            "बाहर से सुंदर मुख होने पर भी भीतर का मैल मनुष्य का मुँह काला कर देता है,",
            "कोई समझदार शूरवीर ही इस गहरे संकेत को पकड़ता है—",
            "और ऊँचे चित्त पर चढ़कर निर्भय होकर विजय का नगाड़ा बजाता है,",
            "सामी कहते हैं, तब उसके तन में शीतल तप और भजन सहज बहता रहता है।",
        ],
        "en": [
            "A handsome face stays blackened when darkness lurks inside a person,",
            "Only some knowing hero catches this quiet signal—",
            "Climbing high inside the heart to beat the fearless drum;",
            "Cool devotion and discipline, says Saami, flow gently through the body.",
        ],
        "poetic_hi": (
            "अंदर की कालिख से सुंदर मुख भी काला होता,\n"
            "कोई सुजान सूरमा ही यह इशारा बूझ पाता;\n"
            "चित्त के शिखर चढ़ निर्भय नगाड़ा बजाए—\n"
            "सामी! शीतल तप-भजन उसके तन में बहता!"
        ),
        "poetic_en": (
            "Darkness indoors dims the brightest face upon the street,\n"
            "One waking hero catches what this silent hint repeats.\n"
            "Beating the fearless kettle-drum atop a steady heart—\n"
            "Cool practice and devotion flow freely through each part."
        ),
        "explanation_hi": "'निरभउ नगारो'—बाहरी चमक नहीं, भीतर की उज्ज्वलता ही साधक के जीवन में निर्भयता का नगाड़ा और शीतल भजन जगाती है।",
        "explanation_en": "Clear conscience beats the fearless drum indoors far louder than any polished outer face.",
    },
    {
        "uid": "saami_agyani_be_020",
        "sloka_num": 75,
        "orig_sloka_num": 20,
        "sub_section": "Agyani (Be)",
        "book_page": 130,
        "pdf_page": 145,
        "variants_note": "fn.1 साकी = ॾिसंदड़ (Witness); honey-bee/fly mind stuck in body-wealth-lineage",
        "lines_dev": [
            "मन जी माखी, चित जी चरिया थिया,",
            "काया, माया, कुल में, कलपिनि लितु कानकी,",
            "कंहिं साधूअ ॻालह सही कई, सामी थी साकी,",
            "छॾी हलाकी, जुड़ियो रहे जॻदीस सां।",
        ],
        "lines_roman": [
            "mana jī mākhī, cita jī cariyā thiyā,",
            "kāyā, māyā, kula meṁ, kalapini litu kānakī,",
            "kaṁhiṁ sādhūa ɠālaha sahī kaī, sāmī thī sākī,",
            "chaɗī halākī, juṛiyo rahe jaɠadīsa sāṁ.",
        ],
        "hi": [
            "मन की मक्खी और चित्त के पागलपन में लोग बौरा गए,",
            "काया, माया और कुल के बीच व्यर्थ ही कल्पना करते रहते हैं,",
            "किसी साधु ने ही साक्षी बनकर, सामी कहते हैं, सच्ची बात समझ ली—",
            "और सारी थकान-कष्ट छोड़कर जगदीश से सहज जुड़ा रहता है।",
        ],
        "en": [
            "Driven frantic by a buzzing fly-mind and restless thought,",
            "They daydream idly over body, wealth, and lineage;",
            "Only some saint verified the truth as Witness, says Saami—",
            "Dropping weariness to stay steadily united with the Lord.",
        ],
        "poetic_hi": (
            "मन की मक्खी और चित्त के आवेश में पागल हुए,\n"
            "काया-माया-कुल की व्यर्थ कल्पना करते रहे;\n"
            "साक्षी बन किसी साधु ने सामी बात सही की—\n"
            "सारी ख्वारी छोड़ जगदीश से जुड़े रह गए!"
        ),
        "poetic_en": (
            "Whirled frantic by a buzzing mind chasing restless dreams,\n"
            "Spinning fancies over body, coin, and family schemes.\n"
            "One saint stood back as Witness and verified what's true—\n"
            "Dropping every ache to stay united, Lord, with You."
        ),
        "explanation_hi": "'मन जी माखी'—भिनभिनाते मन के बीच जो साक्षी बनकर ठहर जाता है, वह थकान छोड़कर जगदीश से सहज जुड़ जाता है।",
        "explanation_en": "Stepping back as silent Witness stills the buzzing mind into steady connection with God.",
    },
    {
        "uid": "saami_agyani_be_021",
        "sloka_num": 76,
        "orig_sloka_num": 21,
        "sub_section": "Agyani (Be)",
        "book_page": 130,
        "pdf_page": 145,
        "variants_note": "fn.2 पर पीति = भउ वारा (fearful/dependent); fn.3 रहसी = ख़ुश थी (rejoicing)",
        "lines_dev": [
            "इहा वॾी अनीती, पवनि नाना जूनी में,",
            "परिछिन जाणी पाण खे, सदा रहनि पर पीति,",
            "सामी साधूजन खे, हाणे सची रस रीति,",
            "पूरनु करे परतीति, रहसी मिलिया राम सां।",
        ],
        "lines_roman": [
            "ihā vaɗī anītī, pavani nānā jūnī meṁ,",
            "parichina jāṇī pāṇa khe, sadā rahani para pīti,",
            "sāmī sādhūjana khe, hāṇe sacī rasa rīti,",
            "pūranu kare paratīti, rahasī miliyā rāma sāṁ.",
        ],
        "hi": [
            "यही बड़ी उलटबांसी और अनीति है कि वे नाना योनियों में गिरते रहते हैं,",
            "स्वयं को सीमित मानकर सदा पराधीन और भयभीत बने रहते हैं,",
            "सामी कहते हैं, साधुजनों ने अब सच्चे रस की रीति जान ली है—",
            "और पूर्ण विश्वास करके वे आनंदपूर्वक राम से मिल जाते हैं!",
        ],
        "en": [
            "What a sad reversal that they tumble through countless wombs,",
            "Counting themselves small, forever fearful of others;",
            "Now saints have learned the true way of nectar, says Saami—",
            "Trusting wholly, they rejoice united with Ram!",
        ],
        "poetic_hi": (
            "यही बड़ी अनीति जो नाना योनियों में गिरें,\n"
            "खुद को सीमित मान सदा डरे-पराधीन रहें;\n"
            "सामी! साधुजन को अब सच्ची रीत मिली—\n"
            "पूरा भरोसा कर हँसते राम से जा मिलें!"
        ),
        "poetic_en": (
            "How strange to fall across a hundred wombs in endless spin,\n"
            "Shrinking small and trembling at every outer din.\n"
            "Now saints have caught the living way of sweetness, plain and bright—\n"
            "Trusting wholly, meeting Ram with hearts full of delight."
        ),
        "explanation_hi": "'पूरनु करे परतीति'—छोटा मानने से डर जन्मता है; पूर्ण भरोसा आते ही साधु आनंद से राम से मिल जाता है।",
        "explanation_en": "Fear thrives on feeling finite; wholehearted trust brings saints joyfully home to Ram.",
    },
    {
        "uid": "saami_agyani_be_022",
        "sloka_num": 77,
        "orig_sloka_num": 22,
        "sub_section": "Agyani (Be)",
        "book_page": 131,
        "pdf_page": 146,
        "variants_note": "fn.1 अचीत = बे-फ़िकर; fn.2 मीत = दोस्त; fn.3 सुचेत = सचाॻ",
        "lines_dev": [
            "पुरिचिंता पलीत, किया जीअ जहान जा,",
            "कोड़िनि में को हिकड़ो, रहे अलिपु अचीत,",
            "परची लधो जंहिं पांहिंजो, आदी अद्वैत मीत,",
            "सदाईं सुचेत, सामी रहे सिया में।",
        ],
        "lines_roman": [
            "puriciṁtā palīta, kiyā jīa jahāna jā,",
            "koṛini meṁ ko hikaṛo, rahe alipu acīta,",
            "paracī ladho jaṁhiṁ pāṁhiṁjo, ādī advaita mīta,",
            "sadāīṁ suceta, sāmī rahe siyā meṁ.",
        ],
        "hi": [
            "गहरी चिंता ने जगत के जीवों को मलिन और व्याकुल कर दिया है,",
            "करोड़ों में कोई एक ही अलिप्त और बेफ़िक्र रहता है—",
            "जिसने भीतर अपने उस आदि अद्वैत मित्र को पहचानकर पा लिया,",
            "वह, सामी कहते हैं, सदा सुचेत होकर परम शांति-समता में बसता है।",
        ],
        "en": [
            "Heavy worry leaves the world's souls muddied and worn out,",
            "Only one in millions dwells spotless and carefree—",
            "The one who recognized and found his primal non-dual Friend;",
            "Always wide-awake, says Saami, he abides in quiet calm.",
        ],
        "poetic_hi": (
            "गहरी चिंता ने जग के जीव मैले कर डाले,\n"
            "करोड़ों में कोई एक ही अलिप्त-बेफ़िक्र रहा;\n"
            "भीतर जिसने अपना आदि अद्वैत मीत पाया—\n"
            "सामी! सदा सुचेत शांत समता में बसा!"
        ),
        "poetic_en": (
            "Gnawing worry clouds the minds of creatures far and wide,\n"
            "One soul in millions walks unstained, carefree from inside.\n"
            "Meeting his own primal Friend where twoness slips away—\n"
            "Awake and steady, says Saami, resting calm all day."
        ),
        "explanation_hi": "'आदी अद्वैत मीत'—असली मित्र बाहर नहीं, भीतर ही आदि काल से बैठा है; उससे पहचान होते ही चिंता धुल जाती है।",
        "explanation_en": "Finding the primal non-dual Friend indoors washes away every anxious wrinkle.",
    },
    {
        "uid": "saami_agyani_be_023",
        "sloka_num": 78,
        "orig_sloka_num": 23,
        "sub_section": "Agyani (Be)",
        "book_page": 131,
        "pdf_page": 146,
        "variants_note": "ICONIC Advaita pot-space vs infinite-sky analogy! fn.5 घट अकास; fn.6 महा अकास",
        "lines_dev": [
            "जनमे मरे जीअ, परिछिन जाणी पाण खे,",
            "सामी ॾिसे न सम थी, पुरलख पूरनु पीअ,",
            "विरले कंहिं गुरमुख जो, मिटियो संसो सीअ,",
            "मनमुखु रहे सदाईं, घट अकास महा अकास जान।",
        ],
        "lines_roman": [
            "janame mare jīa, parichina jāṇī pāṇa khe,",
            "sāmī ɗise na sama thī, purakha pūranu pīa,",
            "virale kaṁhiṁ guramukha jo, miṭiyo saṁso sīa,",
            "manamukhu rahe sadāīṁ, ghaṭa akāsa mahā akāsa jāna.",
        ],
        "hi": [
            "स्वयं को छोटा और सीमित मानकर यह जीव जन्मता-मरता रहता है,",
            "सामी कहते हैं, समता के अभाव में वह पूर्ण प्रियतम को नहीं देख पाता,",
            "किसी विरले गुरमुख का ही संदेह और शीत-ताप मिट सका—",
            "और वह सदा घट-आकाश को महा-आकाश की भाँति एक ही देखता है!",
        ],
        "en": [
            "Counting itself tiny, the soul cycles through birth and death,",
            "Without evenness, says Saami, missing the Complete Beloved;",
            "Only some rare Gurmukh shed all doubt and shifting chill—",
            "Seeing pot-space and the boundless Sky as wholly one!",
        ],
        "poetic_hi": (
            "खुद को सीमित मान जीव जनमे और मरे,\n"
            "बिन समता सामी पूर्ण पिया देख न सके;\n"
            "किसी विरले गुरमुख का ही संदेह मिटा रे—\n"
            "घट-आकाश और महा-आकाश एक देख सके!"
        ),
        "poetic_en": (
            "Thinking itself tiny, the soul circles birth and tomb,\n"
            "Missing the Complete Beloved inside its narrow room.\n"
            "One rare Gurmukh clears all doubt, calm past shifting breeze—\n"
            "Knowing jar-space and wide Sky are one across all seas."
        ),
        "explanation_hi": "वेदांत की अमर घट-आकाश / महा-आकाश उपमा—घड़े के टूटते ही या रहते हुए भी भीतर का आकाश और बाहर का महा-आकाश सदा एक ही हैं।",
        "explanation_en": "Advaita's famed pot-space and open-sky image: walls only pretend to divide what was always one expanse.",
    },
    {
        "uid": "saami_agyani_be_024",
        "sloka_num": 79,
        "orig_sloka_num": 24,
        "sub_section": "Agyani (Be)",
        "book_page": 131,
        "pdf_page": 146,
        "variants_note": "greed driving souls through crores of births vs climbing waking consciousness under a saint's shade",
        "lines_dev": [
            "तमअ तरकाई, छॾिया जीअ जहान जा,",
            "पवनि भव सागर में, कोटि जनम पाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "लिव सची लाई, चढ़ियो चेतन चित ते।",
        ],
        "lines_roman": [
            "tamaa tarakāī, chaɗiyā jīa jahāna jā,",
            "pavani bhava sāgara meṁ, koṭi janama pāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "liva sacī lāī, caṛhiyo cetana cita te.",
        ],
        "hi": [
            "लालच के बहकावे में आकर जगत के जीवों ने अपना मूल छोड़ दिया,",
            "करोड़ों जन्म पाकर वे बार-बार भवसागर में गिरते रहते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की कृपा-छाया में बच सका—",
            "जिसने सच्ची लगन जोड़कर जाग्रत चेतन चित्त की ऊँचाई पा ली।",
        ],
        "en": [
            "Lured off course by greed, the world's souls let go of their anchor,",
            "Tumbling through crores of births across the world-ocean;",
            "Only some brave hero stayed safe under a saint's shade, says Saami—",
            "Fixing honest love to ascend pure waking awareness.",
        ],
        "poetic_hi": (
            "लालच के भटकावे से जग ने राह छोड़ दी,\n"
            "करोड़ों जनम पाकर भवसागर गिर पड़ी;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "सच्ची लिव लगा चेतन शिखर चढ़ गई!"
        ),
        "poetic_en": (
            "Pulled off trail by greed, souls tossed their anchor on the shore,\n"
            "Falling through ten million births across the ocean floor.\n"
            "One hero safe beneath a saint fixed love steadfast and true—\n"
            "Climbing onto waking mind where skies shine wide and blue."
        ),
        "explanation_hi": "साधु की छाया और सच्ची लगन—दोनों मिलकर करोड़ों जन्मों के लालच-प्रवाह को थामकर चेतन चित्त पर स्थिर कर देते हैं।",
        "explanation_en": "A saint's shelter paired with sincere longing steadies awareness past greed's endless current.",
    },
    {
        "uid": "saami_agyani_be_025",
        "sloka_num": 80,
        "orig_sloka_num": 25,
        "sub_section": "Agyani (Be)",
        "book_page": 132,
        "pdf_page": 147,
        "variants_note": "fn.1 सिकी = सिसकी/रोई; fn.2 पुलकी = प्रेम में गदगद; fn.3 मतकी = मस्त",
        "lines_dev": [
            "तमअ में तरकी, पिया सभि जीअ जहान जा,",
            "गोता खाअनि ग़ैब जा, साहु कढिनि सिकी,",
            "लंघी चढ़ियो लख ते, को परेमी पुलकी,",
            "ममता जी मतकी, जंहिं सती वञी साध संगि।",
        ],
        "lines_roman": [
            "tamaa meṁ tarakī, piyā sabhi jīa jahāna jā,",
            "gotā khāani ġaiba jā, sāhu kaḍhini sikī,",
            "laṁghī caṛhiyo lakha te, ko paremī pulakī,",
            "mamatā jī matakī, jaṁhiṁ satī vañī sādha saṁgi.",
        ],
        "hi": [
            "लालच के गर्त में डूबकर जगत के सभी जीव जा गिरे,",
            "वे अनदेखे भँवरों में गोते खाते हुए सिसक-रोकर साँसें खींचते हैं,",
            "कोई आनंद-पुलकित प्रेमी ही इसे लाँघकर परम लक्ष्य पर जा चढ़ा—",
            "जिसने साधु-संगत में जाकर ममता की मदहोशी और मटकी फोड़ डाली।",
        ],
        "en": [
            "Sunk deep in greed, every soul in the world tumbled down,",
            "Gulping waves in the dark, gasping breaths between sobs;",
            "Only some thrilled lover leapt clean over onto the goal—",
            "Shattering clinging's intoxication inside holy company.",
        ],
        "poetic_hi": (
            "लालच में डूबकर जग के जीव गिर गए,\n"
            "गहरे गोते खाते सिसक-सिसक साँस खींचे;\n"
            "कोई पुलकित प्रेमी ही लाँघ शिखर चढ़ गया—\n"
            "साधु-संग में जिसने ममता की मटकी फोड़ दी!"
        ),
        "poetic_en": (
            "Sunk inside greed's pit, the world keeps tumbling through the tide,\n"
            "Gasping breaths between cold sobs with nowhere dry to hide.\n"
            "One thrilled lover vaulted high straight past the spinning flood—\n"
            "Breaking clinging's painted jar where humble seekers stood."
        ),
        "explanation_hi": "'परेमी पुलकी'—आध्यात्मिक उत्कर्ष डर से नहीं, साधु-संग में प्रेम की पुलक और ममता की मटकी टूटने से आता है।",
        "explanation_en": "Break clinging's dizzying jar among saints, and sobs turn into thrilled ascent.",
    },
    {
        "uid": "saami_agyani_be_026",
        "sloka_num": 81,
        "orig_sloka_num": 26,
        "sub_section": "Agyani (Be)",
        "book_page": 132,
        "pdf_page": 147,
        "variants_note": "fn.4 सावधानु = ख़बरदार (alert, awake)",
        "lines_dev": [
            "तमअ तरकाई, विधा जीअ वहण में,",
            "गोता खाअनि ग़ैब जा, कोटि जनम पाई,",
            "सामी मिलियो सरुप सां, को नीही लिव लाई,",
            "जंहिंखे जाॻाई, सतिगुर सावधानु कियो।",
        ],
        "lines_roman": [
            "tamaa tarakāī, vidhā jīa vahaṇa meṁ,",
            "gotā khāani ġaiba jā, koṭi janama pāī,",
            "sāmī miliyo sarupa sāṁ, ko nīhī liva lāī,",
            "jaṁhiṁkhe jāɠāī, satigura sāvaḍhānu kiyo.",
        ],
        "hi": [
            "लालच के प्रवाह ने जीवों को तेज़ धार में झोंक दिया,",
            "करोड़ों जन्म पाकर वे अज्ञान के गर्त में गोते खाते रहते हैं,",
            "सामी कहते हैं, कोई प्रेमी ही लगन लगाकर अपने स्वरूप से मिल पाया—",
            "जिसे सतगुरु ने जगाकर सदा के लिए सावधान और सचेत कर दिया।",
        ],
        "en": [
            "Greed's rush pitched living souls straight into the raging stream,",
            "Swallowing plunge on plunge across ten million births;",
            "Only some lover met true Being through steady longing, says Saami—",
            "Shaken awake and kept alert by the true Guru.",
        ],
        "poetic_hi": (
            "लालच ने जीवों को तेज़ धार में झोंक दिया,\n"
            "करोड़ों जनम पाकर गोते खाते रह गए;\n"
            "कोई प्रेमी लिव लगा सामी रूप से मिल गया—\n"
            "जिसे सतगुरु ने जगा सदा सावधान कर दिया!"
        ),
        "poetic_en": (
            "Greed hurled souls headfirst into the roaring river's bend,\n"
            "Plunging blind across ten million births without an end.\n"
            "One lover met true Form through focus steady and clear—\n"
            "Roused awake and watchful by the Guru standing near."
        ),
        "explanation_hi": "'सतिगुर सावधानु कियो'—गुरु किसी सपने में नहीं सुलाते, बल्कि भीतर से झकझोरकर सावधान कर देते हैं।",
        "explanation_en": "A real Guru never lulls seekers to sleep; He shakes them wide-awake and alert.",
    },
    {
        "uid": "saami_agyani_be_027",
        "sloka_num": 82,
        "orig_sloka_num": 27,
        "sub_section": "Agyani (Be)",
        "book_page": 132,
        "pdf_page": 147,
        "variants_note": "fn.5 समतावान = हिक दिरिशट वारा (equal-sighted); kings, ministers & merchants alike suffer duality",
        "lines_dev": [
            "दुइत सभि दुखी, किया जीअ जहान जा,",
            "शाह, वज़ीर, अमीर, पीर, महाजन मुखी,",
            "सदा रहनि सामी चए, समतावान सुखी,",
            "बिना रस रुखी, ॻालह न करनि गुझ जी।",
        ],
        "lines_roman": [
            "duita sabhi dukhī, kiyā jīa jahāna jā,",
            "śāha, vazīra, amīra, pīra, mahājana mukhī,",
            "sadā rahani sāmī cae, samatāvāna sukhī,",
            "binā rasa rukhī, ɠālaha na karani gujha jī.",
        ],
        "hi": [
            "द्वैत और भेदभाव ने जगत के सभी जीवों को दुखी कर रखा है—",
            "चाहे वे बादशाह हों, वज़ीर हों, अमीर, पीर या बड़े महाजन मुखिया हों,",
            "सामी कहते हैं, सदा सुखी तो केवल एक-दृष्टि समतावान ही रहते हैं—",
            "जो बिना प्रेम-रस की रूखी और कोरी गूढ़ बातें नहीं करते।",
        ],
        "en": [
            "Duality has rendered every soul in the world unhappy—",
            "Emperor, minister, noble, pir, and chief merchant alike;",
            "Only the equal-sighted stay truly happy, says Saami—",
            "Never trading dry, loveless talk of hidden mysteries.",
        ],
        "poetic_hi": (
            "द्वैत ने सारे जग के जीव दुखी बना दिए—\n"
            "शाह, वज़ीर, अमीर, पीर, महाजन सभी फिरे;\n"
            "सदा सुखी केवल समतावान रहते हैं सामी—\n"
            "बिन रस रूखी गुप्त बातें नहीं किया करें!"
        ),
        "poetic_en": (
            "Twoness leaves every rank across the globe in steady pain—\n"
            "King, vizier, lord, pir, and merchant counted in one chain.\n"
            "Only equal-sighted hearts stay joyful through and through—\n"
            "Never peddling dry secrets bereft of nectar true."
        ),
        "explanation_hi": "पद और सत्ता—शाह से महाजन तक—दुख नहीं मिटाते; केवल एक-दृष्टि ('समतावान') और प्रेम-रस ही सच्चा सुख देता है।",
        "explanation_en": "Neither crown nor ledger lifts duality's sorrow; only equal sight steeped in living sweetness brings calm.",
    },
    {
        "uid": "saami_agyani_be_028",
        "sloka_num": 83,
        "orig_sloka_num": 28,
        "sub_section": "Agyani (Be)",
        "book_page": 133,
        "pdf_page": 148,
        "variants_note": "fn.1 जागृति = पढ़ती; fn.2 वरनु = आश्रम/जात; fn.3 अयन = undivided/identical",
        "lines_dev": [
            "जाॻती बिना जन, भुली कीन भरम जो,",
            "सामी लॻो सभु खे, ॿुधी वाचा विघनु,",
            "को नीही निरबाणु थियो, छॾी जात वरनु,",
            "ॾिठो जंहिं अयन, अंदर बाहिर आतमा।",
        ],
        "lines_roman": [
            "jāɠatī binā jana, bhulī kīna bharama jo,",
            "sāmī laɠo sabha khe, ɓudhī vācā vighanu,",
            "ko nīhī nirabāṇu thiyo, chaɗī jāta varanu,",
            "ɗiṭho jaṁhiṁ ayana, aṁdara bāhira ātamā.",
        ],
        "hi": [
            "जागृत विवेक के बिना लोग भ्रम में भटकते ही रहते हैं,",
            "सामी कहते हैं, सुनी-सुनाई बातों की बाधा सबको आ लगी है,",
            "कोई सच्चा प्रेमी ही जाति और वर्ण-आश्रम को छोड़कर निर्वाण हो गया—",
            "जिसने भीतर और बाहर सर्वत्र एक ही अभिन्न आत्मा देख लिया!",
        ],
        "en": [
            "Lacking waking clarity, people stay caught in illusion,",
            "Tripped up by borrowed words and empty hearsay, says Saami;",
            "Only some true lover dropped caste and station for Nirvana—",
            "Seeing one seamless Self shining indoors and out.",
        ],
        "poetic_hi": (
            "बिन जागृति लोग भरम से बाहर न आते,\n"
            "सुनी-सुनाई वाणी का विघ्न सब पर छा जाते;\n"
            "कोई प्रेमी जाति-वर्ण छोड़ निर्वाण हो गया—\n"
            "अंदर-बाहर जिसने एक ही आतम देख लिया!"
        ),
        "poetic_en": (
            "Without waking clarity, souls stay caught inside the net,\n"
            "Snagged on borrowed speeches that leave the heart upset.\n"
            "One lover shed caste and rank to step inside Nirvana—\n"
            "Seeing one seamless Self indoors and out as pure Dharma."
        ),
        "explanation_hi": "संत रविदास व कबीर की ही समता-गूँज! 'छॾी जात वरनु'—जब भीतर-बाहर एक ही आत्मा दिखता है तो जाति और आश्रम के बंधन अपने आप छूट जाते हैं।",
        "explanation_en": "Echoing Ravidas and Kabir: once the single Self shines everywhere, caste and status drop off effortlessly.",
    },
    {
        "uid": "saami_agyani_be_029",
        "sloka_num": 84,
        "orig_sloka_num": 29,
        "sub_section": "Agyani (Be)",
        "book_page": 133,
        "pdf_page": 148,
        "variants_note": "crossing the mirage river with complete trust in God ('तवक्कल साणु तरी')",
        "lines_dev": [
            "करे चाह चरी, छॾे ख़लक़ ख़ुदा जी,",
            "मिरग तिरिशना जी वह में, वहनि वरी वरी,",
            "सामी लंघियो को सूरमो, तवक्कल साणु तरी,",
            "जंहिंखे गुरु ग़ुरी, सुरकी ॾिनी सच जी।",
        ],
        "lines_roman": [
            "kare cāha carī, chaɗe khalaqa khudā jī,",
            "miraga tiriśanā jī vaha meṁ, vahani varī varī,",
            "sāmī laṁghiyo ko sūramo, tavakkala sāṇu tarī,",
            "jaṁhiṁkhe guru ġurī, surakī ɗinī saca jī.",
        ],
        "hi": [
            "पागल तृष्णा के पीछे भागते हुए लोग ख़ुदा की बनाई दुनिया की सच्ची मर्यादा छोड़ देते हैं,",
            "और मृगतृष्णा की धारा में बार-बार बहते चले जाते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही पूर्ण भरोसे ('तवक्कल') से तैरकर पार निकल गया—",
            "जिसे सतगुरु ने गोता लगाकर सत्य का एक पावन घूँट पिला दिया।",
        ],
        "en": [
            "Chasing crazed desire, crowds turn away from God's creation,",
            "Swept round and round again down the stream of mirage thirst;",
            "Only one brave hero swam safe across by trust, says Saami—",
            "Given one living sip of Truth by the gracious Guru.",
        ],
        "poetic_hi": (
            "दीवानी चाह में लोग ख़ुदा की राह छोड़ दें,\n"
            "मृगतृष्णा की धार में बार-बार बहते रहें;\n"
            "कोई सूरमा तवक्कल से तैर पार निकल गया—\n"
            "जिसे गुरु ने गहरा उतर सच का घूँट दे दिया!"
        ),
        "poetic_en": (
            "Crazed by craving, crowds forget the Maker's own domain,\n"
            "Carried down the mirage river again and yet again.\n"
            "One hero swam across by trust ('tavakkala'), whole and bright—\n"
            "Given one pure sip of Truth by a Guru deep in light."
        ),
        "explanation_hi": "'तवक्कल साणु तरी'—सूफी समर्पण ('तवक्कल') और गुरु-प्रदत्त सत्य के घूँट का अपूर्व संगम।",
        "explanation_en": "Pairing Sufi surrender ('tavakkala') with the Guru's sip of Truth turns the mirage flood passable.",
    },
    {
        "uid": "saami_agyani_be_030",
        "sloka_num": 85,
        "orig_sloka_num": 30,
        "sub_section": "Agyani (Be)",
        "book_page": 133,
        "pdf_page": 148,
        "variants_note": "fn.4 चपल = चंचल/चालाक; petty craving hides equanimity while rare thinker unites with essence",
        "lines_dev": [
            "छुहेरी चमारी, चाह चपल चिंता परी,",
            "सामी कसी समता सुखु, ॾुखी ॾेखारी,",
            "रहे अलिपु अकास जान, को विरलो विचारी,",
            "सती पदु सारी, मिलियो सार सरूप सां।",
        ],
        "lines_roman": [
            "chuharī camārī, cāha capala ciṁtā parī,",
            "sāmī kasī samatā sukhu, ɗukhī ɗekhārī,",
            "rahe alipu akāsa jāna, ko viralo vicārī,",
            "satī padu sārī, miliyo sāra sarūpa sāṁ.",
        ],
        "hi": [
            "ओछी और तुच्छ लालसा के चंचल झंझट व चिंता में पड़कर,",
            "सामी कहते हैं, लोगों ने समता का सुख छीनकर स्वयं को दुखी दिखा दिया,",
            "कोई विरला विचारवान ही आकाश की भाँति अलिप्त रहता है—",
            "और सत्य-पद को साधकर मूल सार-स्वरूप से एक हो जाता है।",
        ],
        "en": [
            "Caught inside restless petty desires and anxious schemes,",
            "They stripped away evenness and walked out gloomy, says Saami;",
            "Only one rare thinker stays stainless like the sky—",
            "Perfecting the true state, united with essential Being.",
        ],
        "poetic_hi": (
            "ओछी लालसा और चंचल चिंता में उलझकर,\n"
            "सामी! समता का सुख खो दुखी बन दिखाते रहे;\n"
            "कोई विरला विचारी आकाश सा अलिप्त रहा—\n"
            "सत्य-पद साध सार-स्वरूप में मिल गया!"
        ),
        "poetic_en": (
            "Tangled up in petty wants and flickering worry's sway,\n"
            "They cast away serenity and groaned through every day.\n"
            "One rare thinker stands unstained like open morning air—\n"
            "Perfecting truth and meeting Being shining everywhere."
        ),
        "explanation_hi": "ओछी चाह समता को खा जाती है; अलिप्त विचार ही व्यक्ति को सार-स्वरूप तक ले जाता है।",
        "explanation_en": "Restless petty craving drains calm; detached reflection restores essential Being.",
    },
    {
        "uid": "saami_agyani_be_031",
        "sloka_num": 86,
        "orig_sloka_num": 31,
        "sub_section": "Agyani (Be)",
        "book_page": 134,
        "pdf_page": 149,
        "variants_note": "craving sweeps souls into hell-plunges while the hero holds non-dual discernment ('अनीतु विवेक')",
        "lines_dev": [
            "तिरिशना जी अलपक, विधा वाच वहण में,",
            "टुबियूं खाअनि नरक जूं, बिना वैराग विवेक,",
            "सामी समुझो सूरमो, करे अनीतु विवेक,",
            "हिरदे रखी टैक, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "tiriśanā jī alapaka, vidhā vāca vahaṇa meṁ,",
            "ṭubiyūṁ khāani naraka jūṁ, binā vairāga viveka,",
            "sāmī samujho sūramo, kare anītu viveka,",
            "hirade rakhī ṭaika, māṇe mauja mukati jī.",
        ],
        "hi": [
            "तृष्णा के भँवर ने जीवों को व्यर्थ बातों के बहाव में झोंक दिया,",
            "वैराग्य और विवेक के बिना वे नरक की डुबकियाँ खाते रहते हैं,",
            "सामी कहते हैं, कोई समझदार शूरवीर ही अखंड विवेक साधता है—",
            "और हृदय में दृढ़ आश्रय रखकर मुक्ति की मौज भोगता है।",
        ],
        "en": [
            "The pull of craving cast them out into chatter's sweeping current,",
            "Gulping hellish plunges without detachment or clear mind;",
            "Only the knowing hero practices undivided discernment, says Saami—",
            "Holding firm trust in the heart, rejoicing in freedom.",
        ],
        "poetic_hi": (
            "तृष्णा की लहर ने बातों की धार में डाल दिया,\n"
            "बिन वैराग-विवेक वे नरक-गोते खाते रहे;\n"
            "कोई जागा सूरमा ही अद्वैत विवेक साधे—\n"
            "हृदय में टेक धर सामी मुक्ति-मौज में जीए!"
        ),
        "poetic_en": (
            "Craving's swirl tossed travelers down chatter's rapid stream,\n"
            "Plunging deep in fiery pain without clear sight's gleam.\n"
            "One waking hero wields discernment steady and unsplit—\n"
            "Anchored inside the heart where freedom's lamp is lit."
        ),
        "explanation_hi": "'बिना वैराग विवेक'—विवेक और वैराग्य के बिना पानी में उतरना केवल डुबकियाँ खाना है; हृदय की टेक ही स्थिरता देती है।",
        "explanation_en": "Detachment and clear discernment are the twin floats keeping seekers steady above craving's whirlpool.",
    },
    {
        "uid": "saami_agyani_be_032",
        "sloka_num": 87,
        "orig_sloka_num": 32,
        "sub_section": "Agyani (Be)",
        "book_page": 134,
        "pdf_page": 149,
        "variants_note": "slandering thief wastes priceless human birth vs truthful ones finding the original Unseen home",
        "lines_dev": [
            "चंचल चोरु चुगुलु, सचु सुञाणनि कीनकी,",
            "कोहिनि ख़ाम ख़ियाल सां, माणकु जनमु अमूलु,",
            "सचारनि सोधी लधो, अलख घरु असुलु,",
            "कती कलपित कुलु, सामी माणिनि सांति सुखु।",
        ],
        "lines_roman": [
            "caṁcala coru cugulu, sacu suñāṇani kīnakī,",
            "kohini khāma khiyāla sāṁ, māṇaku janamu amūlu,",
            "sacārani sodhī ladho, alakha gharu asulu,",
            "katī kalapita kulu, sāmī māṇini sāṁti sukhu.",
        ],
        "hi": [
            "चंचल, चोर और चुगलखोर लोग सत्य को बिल्कुल नहीं पहचानते,",
            "कच्चे ख़यालों में फँसकर वे इस अमूल्य माणक-जन्म को नष्ट कर देते हैं,",
            "सत्यनिष्ठ साधकों ने खोजकर अपना आदि अलख घर पा लिया—",
            "और सारी कल्पनाएँ काट फेंककर, सामी कहते हैं, वे शांत सुख भोगते हैं।",
        ],
        "en": [
            "Restless thieves and backbiters never recognize the Truth,",
            "Slicing away this priceless ruby birth on raw, shallow thoughts;",
            "Truthful seekers searched deeply and found their primal Unseen home—",
            "Cutting away every fancy, says Saami, enjoying serene peace.",
        ],
        "poetic_hi": (
            "चंचल चोर और चुगलखोर सच को न जानें,\n"
            "कच्चे ख़यालों से अमोल माणक-जनम काटें;\n"
            "सच्चों ने खोजकर आदि अलख घर पा लिया—\n"
            "कल्पना काट सामी शांत सुख में जीते हैं!"
        ),
        "poetic_en": (
            "Fickle thieves and gossips miss the Truth right at their toes,\n"
            "Whittling this rare ruby life on every breeze that blows.\n"
            "Truthful hearts searched deep and found their Unseen home of old—\n"
            "Slicing fancy clean away in peace beyond all gold."
        ),
        "explanation_hi": "चोरी और चुगली बाहर के लोगों से पहले अपने ही माणक-जन्म को काट देती है; सत्यनिष्ठा सीधे असली घर ले जाती है।",
        "explanation_en": "Backbiting and deceit steal most from oneself; honesty walks straight home.",
    },
    {
        "uid": "saami_agyani_be_033",
        "sloka_num": 88,
        "orig_sloka_num": 33,
        "sub_section": "Agyani (Be)",
        "book_page": 134,
        "pdf_page": 149,
        "variants_note": "fn.1 मूड़ा = मूरख; fn.2 सचोड़ा = सचार; hollow deeds vs calm truthfulness",
        "lines_dev": [
            "करम करनि कूड़ा, पाणी सघनि न पीअ खे,",
            "भुली पवनि पाणहीं, ममता में मूड़ा,",
            "माणिनि दूर दरस जी, सम थी सचोड़ा,",
            "सदा गोरा गोड़ा, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "karama karani kūṛā, pāṇī saghani na pīa khe,",
            "bhulī pavani pāṇahīṁ, mamatā meṁ mūṛā,",
            "māṇini dūra darasa jī, sama thī sacoṛā,",
            "sadā gorā goṛā, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "झूठे कर्म करने वाले लोग कभी प्रियतम तक पहुँच नहीं पाते,",
            "भ्रम में पड़कर वे मूर्ख स्वयं ही ममता में गिर जाते हैं,",
            "जबकि सच्चे जन समता में रहकर दूर-दूर तक दर्शन का सुख भोगते हैं—",
            "और, सामी कहते हैं, सदा गंभीर व अचल रहकर शांति में बसते हैं।",
        ],
        "en": [
            "Performing hollow rituals, they never reach the Beloved,",
            "Blundering straight into clinging all by themselves, the fools;",
            "Meanwhile honest seekers stay even, enjoying clear vision—",
            "Ever grave and grounded, says Saami, resting in quiet calm.",
        ],
        "poetic_hi": (
            "झूठे कर्म कर वे पिया को कभी न पा सकें,\n"
            "भूलकर खुद ही ममता के गर्त में गिर पड़ें;\n"
            "सच्चे जन समता में रह दूर-दर्शन पाएँ—\n"
            "सदा गंभीर अचल सामी शांति में रह जाएँ!"
        ),
        "poetic_en": (
            "Acting out false rituals, they never reach the Beloved's door,\n"
            "Tumbling by their own step straight onto clinging's floor.\n"
            "Truthful hearts stay balanced, drinking far-off Vision bright—\n"
            "Steady, calm, and deep, says Saami, resting in cool light."
        ),
        "explanation_hi": "'पाणी सघनि न पीअ खे'—प्रियतम तक झूठी चालें नहीं पहुँचतीं; गंभीर और समतायुक्त सच्चाई सहज ही वहाँ ले जाती है।",
        "explanation_en": "False show falls short of the Beloved; grounded, unhurried truth arrives naturally.",
    },
    {
        "uid": "saami_agyani_be_034",
        "sloka_num": 89,
        "orig_sloka_num": 34,
        "sub_section": "Agyani (Be)",
        "book_page": 135,
        "pdf_page": 150,
        "variants_note": "paired with #33; telling false tales without knowing oneself",
        "lines_dev": [
            "क़िसा करे कूड़ा, ॿुधाइनि ॿियनि खे,",
            "पाणु पछाणनि कीनकी, मंदा मति मूड़ा,",
            "माणिनि सुखु सरूप जो, साधू सचोड़ा,",
            "सदा गोरा गोड़ा, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "qisā kare kūṛā, ɓudhāini ɓiyani khe,",
            "pāṇu pachāṇani kīnakī, maṁdā mati mūṛā,",
            "māṇini sukhu sarūpa jo, sādhū sacoṛā,",
            "sadā gorā goṛā, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "झूठे क़िस्से गढ़कर वे दूसरों को सुनाते फिरते हैं,",
            "पर वे मंदबुद्धि मूर्ख अपने आप को बिल्कुल नहीं पहचानते,",
            "सच्चे साधुजन ही निज स्वरूप का सुख भोगते हैं—",
            "और, सामी कहते हैं, सदा गंभीर व शांत समता में टिके रहते हैं।",
        ],
        "en": [
            "Spinning false tales, they broadcast them to everybody else,",
            "Too dull-witted ever to recognize their very own selves;",
            "Only truthful saints savor the bliss of true Being—",
            "Always composed and grounded, says Saami, inside calm poise.",
        ],
        "poetic_hi": (
            "झूठे क़िस्से गढ़ वे औरों को सुनाते हैं,\n"
            "मंदबुद्धि खुद को ज़रा भी न पहचानते हैं;\n"
            "सच्चे साधु ही निज रूप का सुख पाते हैं—\n"
            "सामी! गंभीर अचल शांत समता में जीते हैं!"
        ),
        "poetic_en": (
            "Weaving tall tales freely to entertain the crowd,\n"
            "Blind to who stands right inside their own chest proud.\n"
            "Only truthful saints enjoy the bliss of Being whole—\n"
            "Grave, grounded, and peaceful, says Saami, to the soul."
        ),
        "explanation_hi": "दूसरों को क़िस्से सुनाने से ज्ञान नहीं बढ़ता; स्वयं को पहचानते ही भीतर गंभीर शांति उतरती है।",
        "explanation_en": "Spinning stories entertains neighbors; quiet self-recognition brings real stillness.",
    },
    {
        "uid": "saami_agyani_be_035",
        "sloka_num": 90,
        "orig_sloka_num": 35,
        "sub_section": "Agyani (Be)",
        "book_page": 135,
        "pdf_page": 150,
        "variants_note": "seeing the equal Atman indoors and out ('ॾिसी सम, अंदर बाहिर आतमा')",
        "lines_dev": [
            "करे जीअ करम, फाहीअ फाथा पाणहीं,",
            "सदा रहनि संसार जी, वसा मंझि वहम,",
            "को आशिक़ चढ़ियो अच ते, छॾी कूड़ा कम,",
            "सामी ॾिसी सम, अंदर बाहिर आतमा।",
        ],
        "lines_roman": [
            "kare jīa karama, phāhīa phāthā pāṇahīṁ,",
            "sadā rahani saṁsāra jī, vasā maṁjhi vahama,",
            "ko āśiqa caṛhiyo aca te, chaɗī kūṛā kama,",
            "sāmī ɗisī sama, aṁdara bāhira ātamā.",
        ],
        "hi": [
            "जीव कर्मों में उलझकर अपने ही हाथों फंदे में जा फँसे,",
            "वे सदा संसार के वश में और वहम-संदेह के बीच रहते हैं,",
            "कोई सच्चा आशिक़ ही झूठे काम छोड़कर शिखर पर चढ़ गया—",
            "सामी कहते हैं, भीतर और बाहर एक ही सम आत्मा को देखकर!",
        ],
        "en": [
            "Tangling in busy deeds, souls caught themselves in the noose,",
            "Living always under worldly sway and creeping suspicion;",
            "One true lover dropped hollow work and climbed to the peak—",
            "Seeing one equal Self, says Saami, inside and out.",
        ],
        "poetic_hi": (
            "कर्मों में उलझ जीव खुद फंदे में फँस गए,\n"
            "सदा जग के वश और वहम के बीच रह गए;\n"
            "झूठे काम छोड़ कोई आशिक़ शिखर चढ़ गया—\n"
            "सामी! भीतर-बाहर एक ही आतम देख लिया!"
        ),
        "poetic_en": (
            "Caught inside restless deeds, they tied their own snare fast,\n"
            "Bound under worldly fear and suspicion overcast.\n"
            "One bold lover dropped false tasks and stood atop the height—\n"
            "Seeing one equal Self indoors and out in plain light."
        ),
        "explanation_hi": "'वसा मंझि वहम'—जहाँ वहम हो वहाँ संसार भारी है; सम-दृष्टि आते ही हर झूठा कर्म हल्का होकर छूट जाता है।",
        "explanation_en": "Suspicion keeps the world heavy; equal vision drops false deeds and opens the peak.",
    },
    {
        "uid": "saami_agyani_be_036",
        "sloka_num": 91,
        "orig_sloka_num": 36,
        "sub_section": "Agyani (Be)",
        "book_page": 135,
        "pdf_page": 150,
        "variants_note": "standing beyond sin, merit, grief & joy ('पाप पुनु ॾुख सुख कों, को परेमी रहे परे')",
        "lines_dev": [
            "कपटी कपतु करे, फाहीअ फाथा पाणहीं,",
            "पवनि भव सागर में, नाना रूप धरे,",
            "पाप पुनु ॾुख सुख कों, को परेमी रहे परे,",
            "सामी ॾिसी तरे, अंदर बाहिर आतमा।",
        ],
        "lines_roman": [
            "kapaṭī kapatu kare, phāhīa phāthā pāṇahīṁ,",
            "pavani bhava sāgara meṁ, nānā rūpa dhare,",
            "pāpa punu ɗukha sukha koṁ, ko paremī rahe pare,",
            "sāmī ɗisī tare, aṁdara bāhira ātamā.",
        ],
        "hi": [
            "छली-कपटी लोग छल करते-करते अपने ही फंदे में फँस जाते हैं,",
            "नाना रूप धारण कर वे भवसागर में गिरते रहते हैं,",
            "कोई सच्चा प्रेमी ही पाप-पुण्य और सुख-दुख के द्वंद्व से पार रहता है—",
            "और, सामी कहते हैं, भीतर-बाहर एक ही आत्मा देखकर पार उतर जाता है!",
        ],
        "en": [
            "Practicing deceit, schemers snare themselves in their own net,",
            "Putting on shape after shape as they drop in the world-sea;",
            "Only some true lover stands beyond sin, merit, grief, and joy—",
            "Crossing over safe, says Saami, seeing the Self inside and out.",
        ],
        "poetic_hi": (
            "कपटी छल कर खुद ही फंदे में फँस जाते,\n"
            "नाना रूप धर भवसागर में गिरते जाते;\n"
            "कोई प्रेमी पाप-पुण्य सुख-दुख से दूर रहे—\n"
            "सामी! भीतर-बाहर आतम देख पार उतर जाते!"
        ),
        "poetic_en": (
            "Deceivers twist clever tricks and snare their own two feet,\n"
            "Dropping through the ocean masked in every role they meet.\n"
            "One lover stays far out past blame, praise, joy, and ache—\n"
            "Crossing clean once Self shines everywhere awake."
        ),
        "explanation_hi": "'पाप पुनु ॾुख सुख कों परे'—गीता के 'द्वंद्वातीत' भाव की सहज सिंधी वाणी! भीतर-बाहर एक आत्मा दिखते ही चारों द्वंद्व पार हो जाते हैं।",
        "explanation_en": "Echoing the Gita's call beyond pairs of opposites: seeing one Self everywhere lifts the lover past sin, merit, joy, and pain.",
    },
]
