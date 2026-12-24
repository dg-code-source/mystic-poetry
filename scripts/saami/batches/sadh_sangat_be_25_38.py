#!/usr/bin/env python3
"""Batch 5.6v: Sadh Sangat Mahima (Be) #25-38 (san_0570.pdf pp.320-324, book pp.100-104).

CLOSES Sadh Sangat Mahima (82 proofed, 3 faded/ambiguous deferred) and ALL OF
Step 5.6 (satsang_mahima chapter = 235 verified slokas across Satsang Mahima
Alif/Be + Sadh Sangat Mahima Alif/Be; Gurmukh begins on PDF p.325!).
"""
from __future__ import annotations

CHAPTER_ID = "satsang_mahima"
CHAPTER_UID = "saami_ang_11_satsang_mahima"

CHAPTER_META_OVERRIDE: dict = {
    "title": "सतसंग एवं साध संगत महिमा (अलिफ़/बे) — Holy Company",
    "theme": "सतसंग महिमा (153) व साध संगत महिमा (82) — जनक-सनक, बेगमपुरा, नूर महल, हीरा-हाट व प्रेम-हिंडोला (235 प्रमाणित श्लोक, सम्पूर्ण)",
    "theme_en": "Satsang Mahima (153) & Sadh Sangat Mahima (82): Ancient Sages, Begampura, Gem-Shop & Swing of Love (235 verified slokas, complete)",
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 23–104 (PDF pp. 243–324): Satsang Mahima Alif/Be (153 proofed, 6 deferred) & Sadh Sangat Mahima Alif/Be (82 proofed, 3 deferred)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (सतसंग एवं साध संगत महिमा, 235 प्रमाणित श्लोक — सम्पूर्ण)\n"
        "1. **सतसंग महिमा (अलिफ़/बे, 153 श्लोक, PDF pp.243–295)**: वेद-दर्शन और तीर्थों से ऊपर सीधी सत्संग-राह, जनक-सनक-शुकदेव-दत्त (#12), धर्मराज का नमन (#64), बेगमपुरा (#96), नूर महल (#118), जाति-निरसन (#137), मिश्री-ढेला (#138), और बाज़ार में प्रेम-पलंग (बे #6)।\n"
        "2. **साध संगत महिमा (अलिफ़, 44 श्लोक, PDF pp.296–311)**: रावण/राजा रावल देश के स्वामी, संतों की हीरे-लाल हाट (#35), प्रेम के लड्डू (#44), हरदम प्रेम-हिंडोला (#45–46), और साहसी मल्लाह संग भक्ति-जहाज़ (#47)।\n"
        "3. **साध संगत महिमा (बे, 38 श्लोक, PDF pp.312–324)**: लँगोटी और कथरी में दिव्य राजा (#3, #19), चूल पर निर्बाध किवाड़ (#24), जल-बुलबुला समापन (#28–29), राग बिलावल (#31), और निंदा-स्तुति से ऊपर जाग्रत जीवन (#33, #37–38)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_sangat_be_025",
        "sloka_num": 231,
        "orig_sloka_num": 25,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 100,
        "pdf_page": 320,
        "variants_note": "clean high-res scan on san_0570.pdf p.320",
        "lines_dev": [
            "जंहिंखे साध संगति, कियो उपदेशु अलिथी,",
            "मिटी तंहिंजी मन मूं, सामी सभ कपटि,",
            "जग में जग जहड़ो थी, वरते साणु सुमति,",
            "लखियो कियाइनि तति, जते ॾींहु न राति का।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe sādha saṁgati, kiyo upadeśu alithī,",
            "miṭī taṁhiṁjī mana mūṁ, sāmī sabha kapaṭi,",
            "jaga meṁ jaga jahaṛo thī, varate sāṇu sumati,",
            "lakhiyo kiyāini tati, jate ɗīṁhu n rāti kā.",
        ],
        "hi": [
            "जिसको साधु-संगति ने निर्लेप और सच्चा उपदेश दे दिया,",
            "सामी कहते हैं, उसके मन से सारा कपट और छल मिट गया;",
            "संसार में रहते हुए वह संसार जैसा सहज और समझदारी से व्यवहार करता है,",
            "पर भीतर उस तत्व को लख लेता है जहाँ न दिन होता है और न कोई रात!",
        ],
        "en": [
            "Whoever received unstained teaching from saintly company,",
            "Watched every trace of guile drop out of the mind, says Saami;",
            "Moving smoothly among worldly folk with steady common sense,",
            "He beholds the timeless Essence where neither day nor night exists!",
        ],
        "poetic_hi": (
            "निर्लेप उपदेश पाया जिसने, साधू-संगति माँहि,\n"
            "मिट गया सारा कपट मन से, सामी रही न छाँहि;\n"
            "जग में जग-सा रह सुमति से, सहज निभावे रीत—\n"
            "लखा तत्व वह जहाँ न दिन-रत, अखंड ज्योति अतीत!"
        ),
        "poetic_en": (
            "Once saintly company hands down its stainless, quiet word,\n"
            "All sly deceit drains out the heart, says Saami, calm and stirred.\n"
            "He walks among plain worldly folk with gentle steady grace—\n"
            "Yet holds the Essence where no dawn or midnight shows a trace."
        ),
        "explanation_hi": "सच्चा उपदेश मनुष्य को दिखावा नहीं, बल्कि बाहर सहज व्यवहार और भीतर काल-रहित बोध सिखाता है।",
        "explanation_en": "Real instruction keeps outer conduct simple while anchoring sight where day and night dissolve.",
    },
    {
        "uid": "saami_sadh_sangat_be_026",
        "sloka_num": 232,
        "orig_sloka_num": 26,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 100,
        "pdf_page": 320,
        "variants_note": "clean high-res scan on san_0570.pdf p.320",
        "lines_dev": [
            "वरतो जंहिं वचनु, सचो साध संगति जो,",
            "पातो तंहिं पूरबी, विसासीअ वतनु,",
            "सभ में हिकु चेतनु चई, पाई आतम धनु,",
            "मेटी सभु मनणु, माणे मुकति मौज सां।",
        ],
        "lines_roman": [
            "varato jaṁhiṁ vacanu, saco sādha saṁgati jo,",
            "pāto taṁhiṁ pūrabī, visāsīa vatanu,",
            "sabha meṁ hiku cetanu caī, pāī ātama dhanu,",
            "meṭī sabhu manaṇu, māṇe mukati mauja sāṁ.",
        ],
        "hi": [
            "जिसने साधु-संगति के सच्चे वचन को अपने जीवन में उतार लिया,",
            "उसने अपना आदि, पुरातन और भरोसेमंद वतन पा लिया;",
            "सबमें एक ही चेतन तत्व जानकर उसने अमूल्य आत्म-धन प्राप्त किया,",
            "और सारी मानसिक गणना-चिंता मिटाकर वह आनंद की मौज में मुक्ति भोगता है!",
        ],
        "en": [
            "Whoever put the true word of saintly company to daily use,",
            "Returned straight to his primal, trustworthy homeland;",
            "Calling one Consciousness alive in all, he claimed Self-wealth—",
            "Wiping mental tallying clean, he savors freedom in joy!",
        ],
        "poetic_hi": (
            "संत-वचन को जीवन में, उतारा जिसने ठीक,\n"
            "पाया पहला निज वतन, सहज विश्वसनीय लीक;\n"
            "सबमें एक ही चेतन जान, पाया आतम-धन सार—\n"
            "मन की गिनती मिट गई, मौज से मुक्त अपार!"
        ),
        "poetic_en": (
            "Whoever lived the honest word saints gave him to apply,\n"
            "Came home to his first homeland beneath a trusted sky.\n"
            "Naming one Awareness in all, he banked the Self's real gold—\n"
            "Dropping mental scorecards clean, free and uncontrolled."
        ),
        "explanation_hi": "संतों के वचन को आचरण में लाना ही अपने आदि घर लौटना और चिंतामुक्त मुक्ति पाना है।",
        "explanation_en": "Living saints' words returns one to the primal homeland in carefree, uncalculated freedom.",
    },
    {
        "uid": "saami_sadh_sangat_be_027",
        "sloka_num": 233,
        "orig_sloka_num": 27,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 100,
        "pdf_page": 320,
        "variants_note": "clean high-res scan on san_0570.pdf p.320; footnote 1 glosses dabu=dhang, rachu",
        "lines_dev": [
            "जंहिंखे आयो दबु, सुतह साध संगति जो,",
            "मिटियो तंहिंजे मन मूं, सामी लालच लबु,",
            "पाई वेठो कच में, रातियूं ॾींहां रबु,",
            "रखी ऐन अदबु, सेवा करे सेवकु थी।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe āyo dabu, sutaha sādha saṁgati jo,",
            "miṭiyo taṁhiṁje mana mūṁ, sāmī lālaca labu,",
            "pāī veṭho kaca meṁ, rātiyūṁ ɗīṁhāṁ rabu,",
            "rakhe aina adabu, sevā kare sevaku thī.",
        ],
        "hi": [
            "जिसके भीतर सहज ही साधु-संगति का रंग-ढंग उतर आया,",
            "सामी कहते हैं, उसके मन से सारा लालच और लोभ समाप्त हो गया;",
            "वह रात और दिन अपने प्रभु को गोद के पास ही पा बैठा,",
            "और फिर भी परम विनय (अदब) रखकर एक विनम्र सेवक बन सेवा करता रहता है!",
        ],
        "en": [
            "Whoever naturally caught the flavor and way of saintly company,",
            "Watched greed and grabbing vanish out of the heart, says Saami;",
            "Holding the Lord right inside his lap through night and day—",
            "He keeps perfect humility, serving gladly like a loyal servant!",
        ],
        "poetic_hi": (
            "जिसके अंदर चढ़ गया, साधू-संग का ढंग,\n"
            "लालच-लोभ मिट सामी कहें, बचा न कोई जंग;\n"
            "रात-दिन गोद में रब मिले, फिर भी रखे अदब—\n"
            "सेवक होकर सेवा करे, अहं मिटा दे सब!"
        ),
        "poetic_en": (
            "Whoever naturally absorbs the taste of saintly grace,\n"
            "Watches greed and grabbing vanish without a single trace.\n"
            "Holding God snug day and night inside his chest, says Saami—\n"
            "He stays respectful, serving low like the humblest servant."
        ),
        "explanation_hi": "प्रभु को पास पाकर भी अहंकार नहीं आता—बल्कि परम अदब और सेवा-भाव और गहरा होता है।",
        "explanation_en": "Finding the Lord close at hand deepens humility and courteous service rather than pride.",
    },
    {
        "uid": "saami_sadh_sangat_be_028",
        "sloka_num": 234,
        "orig_sloka_num": 28,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 101,
        "pdf_page": 321,
        "variants_note": "clean high-res scan on san_0570.pdf p.321",
        "lines_dev": [
            "जंहिंखे रसु आयो, सचो साध संगति जो,",
            "तंहिं प्रेमीअ परतीति सां, मुहकमु मनु लायो,",
            "पूरनु जाणी पीअ खे, सभु संसो मिटायो,",
            "सामी समायो, जल पपोटो जल में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, saco sādha saṁgati jo,",
            "taṁhiṁ premīa paratīti sāṁ, muhakamu manu lāyo,",
            "pūranu jāṇī pīa khe, sabhu saṁso miṭāyo,",
            "sāmī samāyo, jala papoṭo jala meṁ.",
        ],
        "hi": [
            "जिसको साधु-संगति का सच्चा रस आ गया,",
            "उस प्रेमी ने विश्वास के साथ अपना मन मजबूती से उसमें लगा दिया;",
            "प्रियतम को परिपूर्ण जानकर उसने सारा संशय मिटा दिया,",
            "और, सामी कहते हैं, जैसे पानी का बुलबुला पानी में घुल जाए, वह उसी में समा गया!",
        ],
        "en": [
            "Whoever caught the genuine nectar of saintly company,",
            "Locked his trusting heart steadfastly upon it in love;",
            "Knowing the Beloved as Complete, he wiped out every doubt—",
            "Dissolving like a water-bubble back into water, says Saami!",
        ],
        "poetic_hi": (
            "सच्चा रस आ गया जिसे, साधू-संगति माँहि,\n"
            "प्रेमी ने विश्वास से, मन जोड़ा वहीं छाँहि;\n"
            "प्रिय को पूरन जानकर, सब संशय दिए टाल—\n"
            "सामी समाया ऐसे ज्यों, जल-बुलबुला जल-ताल!"
        ),
        "poetic_en": (
            "Once real sweetness hits the tongue from sitting by true saints,\n"
            "A faithful lover anchors heart without complaints.\n"
            "Knowing the Friend complete, he wipes out every doubt—\n"
            "Melting back, says Saami, like a bubble in the stream."
        ),
        "explanation_hi": "सत्संग का सच्चा रस लगते ही सारा संशय कटता है और 'मैं' पानी के बुलबुले-सा एकरस समा जाता है।",
        "explanation_en": "Tasting good company ends doubt until the separate self dissolves like a bubble in water.",
    },
    {
        "uid": "saami_sadh_sangat_be_029",
        "sloka_num": 235,
        "orig_sloka_num": 29,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 101,
        "pdf_page": 321,
        "variants_note": "clean high-res scan on san_0570.pdf p.321",
        "lines_dev": [
            "जंहिंखे रसु आयो, सचो साध संगति जो,",
            "तंहिं करे तियाॻु तमअ जो, लिनु सां मनु लायो,",
            "पाई पूरन पदवी, सभु संसो मिटायो,",
            "जिअं सामी समायो, जल पपोटो जल में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, saco sādha saṁgati jo,",
            "taṁhiṁ kare tiyāg̱u tamaa jo, linu sāṁ manu lāyo,",
            "pāī pūrana padavī, sabhu saṁso miṭāyo,",
            "jiaṁ sāmī samāyo, jala papoṭo jala meṁ.",
        ],
        "hi": [
            "जिसने साधु-संगति के सच्चे रस का स्वाद चख लिया,",
            "उसने लोभ-लालच छोड़कर एकाग्र लगन के साथ मन प्रभु में लगा दिया;",
            "परिपूर्ण पदवी प्राप्त कर उसने हर प्रकार का संशय दूर कर दिया—",
            "और, सामी कहते हैं, पानी के बुलबुले की तरह जल में समा गया!",
        ],
        "en": [
            "Whoever tasted the genuine nectar of saintly company,",
            "Dropped avarice and riveted his mind steadily in longing;",
            "Winning the Complete station, he erased every lingering doubt—",
            "Slipping seamlessly home like a bubble inside water, says Saami!",
        ],
        "poetic_hi": (
            "संत-संग का सच्चा रस, जिसे गया है भाय,\n"
            "लोभ-तमअ को त्यागकर, मन लगन से लाय;\n"
            "पूरन पदवी पा गया, संशय दिया मिटाय—\n"
            "सामी जल-पपोटे ज्यों, जल में रहा समाय!"
        ),
        "poetic_en": (
            "Once saintly sweetness lands alive inside an earnest heart,\n"
            "He sheds tight greed and nails his gaze completely on the part.\n"
            "Claiming the Complete seat, he sweeps each doubt away—\n"
            "Blending back, says Saami, like a bubble in the bay."
        ),
        "explanation_hi": "लोभ-लालच का त्याग और स्थिर लगन साधक को जल-बुलबुले जैसी सहज अद्वैत एकता देते हैं।",
        "explanation_en": "Letting go of greed in steady focus brings effortless bubble-in-water union.",
    },
    {
        "uid": "saami_sadh_sangat_be_030",
        "sloka_num": 236,
        "orig_sloka_num": 30,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 101,
        "pdf_page": 321,
        "variants_note": "clean high-res scan on san_0570.pdf p.321; footnotes gloss kasu=badbu, sasu=chand",
        "lines_dev": [
            "जंहिंखे आयो रसु, सचो साध संगति जो,",
            "मिलियो सो महबूब सां, कटी कलिपत कसु,",
            "सुखी करे सामी चए, सभ खे ॾिई ॾसु,",
            "जिअं सूरजु ससु, करे सियारक सोझरो।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe āyo rasu, saco sādha saṁgati jo,",
            "miliyo so mahabūba sāṁ, kaṭī kalipata kasu,",
            "sukhī kare sāmī cae, sabha khe ɗiī ɗasu,",
            "jiaṁ sūraju sasu, kare siyāraka sojharo.",
        ],
        "hi": [
            "जिसने साधु-संगति का सच्चा आनंद पा लिया,",
            "वह कल्पना का मैल काटकर सीधे प्रियतम से जा मिला;",
            "सामी कहते हैं, वह सबको सच्चा संकेत देकर सुखी करता है—",
            "जैसे सूर्य और चंद्रमा जग को उज्ज्वल प्रकाश और शीतल चाँदनी से भर देते हैं!",
        ],
        "en": [
            "Whoever tasted the genuine joy of saintly company,",
            "Cut away illusion's rust and met the Beloved face to face;",
            "Handing every seeker the clear clue, he spreads ease, says Saami—",
            "Lighting up the world like sun and moon shining clean overhead!",
        ],
        "poetic_hi": (
            "पाया रस सत्संग का, काटा कल्पित कसु,\n"
            "प्रियतम से मिल एक हुआ, मिटा सब अशुभ वसु;\n"
            "सबको सच्चा सुराग दे, सामी करे सुख-दान—\n"
            "सूरज-चाँद समान हो, उजला करे जहान!"
        ),
        "poetic_en": (
            "Who drinks the real nectar poured inside a saintly room,\n"
            "Scrapes illusion's tarnish clean and meets the Friend in bloom.\n"
            "Sharing the clear trail freely, he eases every load—\n"
            "Bright as sun and moon, says Saami, lighting the dark road."
        ),
        "explanation_hi": "सच्चा ज्ञानी केवल स्वयं सुखी नहीं होता—सूर्य-चंद्र की तरह सबको प्रकाश और राह दिखाता है।",
        "explanation_en": "An awakened soul never hoards peace; like sun and moon, she lights the way for everyone.",
    },
    {
        "uid": "saami_sadh_sangat_be_031",
        "sloka_num": 237,
        "orig_sloka_num": 31,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 102,
        "pdf_page": 322,
        "variants_note": "clean high-res scan on san_0570.pdf p.322; footnote 1 glosses bilawalu=joy/Raga Bilaval",
        "lines_dev": [
            "जंहिंखे चढ़ियो अमलु, सचो साध संगति जो,",
            "सहजी थियो सामी चए, तंहिंजो जनमु सफलु,",
            "सुम्हियो सुखपति सेज ते, मेटी सभु ख़ललु,",
            "बेहद बिलावलु, मिली करे महबूब सां।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe caṛhiyo amalu, saco sādha saṁgati jo,",
            "sahajī thiyo sāmī cae, taṁhiṁjo janamu safalu,",
            "sumhiyo sukhapati seja te, meṭī sabhu khalalu,",
            "behada bilāvalu, milī kare mahabūba sāṁ.",
        ],
        "hi": [
            "जिसको साधु-संगति की सच्ची लगन और खुमारी चढ़ गई,",
            "सामी कहते हैं, सहज ही उसका मनुष्य-जन्म सफल हो गया;",
            "सारे विघ्न और हलचल मिटाकर वह आनंद-स्वामी की सेज पर विश्राम कर गया,",
            "और प्रियतम से मिलकर उसके भीतर असीम बिलावल (प्रभात-आनंद) गूँज उठा!",
        ],
        "en": [
            "Whoever caught the steady sweet buzz of saintly company,",
            "Saw his birth ripen effortlessly into success, says Saami;",
            "Clearing every disturbance, he rested easy on the Lord of Joy's bed—",
            "Singing boundless Raga Bilaval united with the Beloved!",
        ],
        "poetic_hi": (
            "चढ़ गया सच्चा अमल जिसे, साधू-संग का आज,\n"
            "सहज सफल जनम हुआ, सँवरे सारे काज;\n"
            "सारे ख़लल मिटा सोया, सुखपति-सेज सुहावन—\n"
            "प्रियतम मिल सामी रचा, बेहद बिलावल पावन!"
        ),
        "poetic_en": (
            "Once saintly company's quiet buzz climbs warmly through the vein,\n"
            "A human birth arrives complete, says Saami, free of strain.\n"
            "Sweeping trouble off the bed of bliss to rest unmarred—\n"
            "Boundless morning Bilaval rings out beside the Beloved Lord!"
        ),
        "explanation_hi": "सत्संग की गहरी मस्ती हर विघ्न शांत कर जीवन को प्रियतम-मिलन का प्रभात राग बिलावल बना देती है।",
        "explanation_en": "Deep devotion in good company clears every disturbance into a boundless dawn-song of union.",
    },
    {
        "uid": "saami_sadh_sangat_be_032",
        "sloka_num": 238,
        "orig_sloka_num": 32,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 102,
        "pdf_page": 322,
        "variants_note": "clean high-res scan on san_0570.pdf p.322; footnote 2 glosses jatan=koshish",
        "lines_dev": [
            "जंहिंखे लगन लॻी, सामी साध संगति जी,",
            "तंहिंजी जुहद जतन रे, सहजी परांति पॻी,",
            "जाॻी ॾिठाइनि जग मूं, जगमग जोति जॻी,",
            "छॾी नाह नंॻी, इस्थिति थियो आकाश जान।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe lagana lag̱ī, sāmī sādha saṁgati jī,",
            "taṁhiṁjī juhada jatana re, sahajī parāṁti pag̱ī,",
            "jāg̱ī ɗiṭhāini jaga mūṁ, jagamaga joti jag̱ī,",
            "chaɗī nāha naṁg̱ī, isthiti thiyo ākāśa jāna.",
        ],
        "hi": [
            "सामी कहते हैं, जिसको साधु-संगति की सच्ची लगन लग गई,",
            "बिना भारी तपस्या या दौड़-धूप के ही उसकी साधना सहज पूरी हो गई;",
            "जागने पर उसने पूरे जगत के भीतर जगमगाती दिव्य ज्योति जलती देख ली,",
            "और झूठे 'मैं-पन' को उघाड़कर छोड़ते ही वह आकाश जैसा शांत-स्थिर हो गया!",
        ],
        "en": [
            "Whoever caught real longing for saintly company, says Saami,",
            "Saw his journey complete effortlessly without grueling strain;",
            "Waking, he spotted one shimmering Light blazing through the world—",
            "Stripping false selfhood bare, he grew steady as the sky!",
        ],
        "poetic_hi": (
            "सच्ची लगन लग गई जिसे, साधू-संगति पास,\n"
            "बिन कठिन जतन के सहज, खिल उठी दिव्य आश;\n"
            "जागकर देखा जग में, जगमग ज्योति अनूप—\n"
            "झूठा अहं उतार सामी, हुआ आकाश-सरूप!"
        ),
        "poetic_en": (
            "Once steady longing pulls a soul into the saints' domain,\n"
            "The goal arrives without the sweat of exhausting strain.\n"
            "Waking to glimpse one glittering lamp shining across the earth—\n"
            "Stripping false pride, says Saami, sky-like calmness comes to birth."
        ),
        "explanation_hi": "सच्ची लगन कठिन हठ से ज़्यादा तेज़ काम करती है—भीतर जगमग ज्योति दिखते ही चित्त आकाश हो जाता है।",
        "explanation_en": "Sincere longing outruns hard striving; seeing the shimmering Light leaves one sky-vast.",
    },
    {
        "uid": "saami_sadh_sangat_be_033",
        "sloka_num": 239,
        "orig_sloka_num": 33,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 102,
        "pdf_page": 322,
        "variants_note": "clean high-res scan on san_0570.pdf p.322",
        "lines_dev": [
            "जंहिंखे साध संगति, लख लखाई अलिथी,",
            "मिटी तंहिंजी मन मूं, सहजी ममता मति,",
            "कंहिंजी करे कीनकी, निंदिया अऊं उसतति,",
            "जागरत में सुखपति, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe sādha saṁgati, lakha lakhāī alithī,",
            "miṭī taṁhiṁjī mana mūṁ, sahajī mamatā mati,",
            "kaṁhiṁjī kare kīnakī, niṁdiyā aūṁ usatati,",
            "jāgarata meṁ sukhapati, sadā rahe sāmī cae.",
        ],
        "hi": [
            "जिसको साधु-संगति ने उस निर्लेप सत्य का प्रत्यक्ष बोध करा दिया,",
            "उसके मन से सहज ही ममता और 'मेरा-तेरा' की बुद्धि मिट गई;",
            "अब वह न किसी की निंदा करता है और न झूठी स्तुति,",
            "और, सामी कहते हैं, जाग्रत होश में सदा आनंद-स्वामी के साथ टिका रहता है!",
        ],
        "en": [
            "Whoever had the unstained clue revealed in saintly company,",
            "Watched clinging-minded thinking fade out easily;",
            "He trades neither slander nor flattery with anyone on earth—",
            "Dwelling forever awake inside the Lord of Joy, says Saami!",
        ],
        "poetic_hi": (
            "निर्लेप बोध दे दिया, जिसने साधू-संग,\n"
            "मिट गई मन से ममता-मति, बदला सारा ढंग;\n"
            "न करे निंदा किसी की, न झूठी प्रशंसा गान—\n"
            "जाग्रत सुखपति संग सामी, सदा अचल पहचान!"
        ),
        "poetic_en": (
            "Once saintly company flashes the spotless clue inside,\n"
            "Possessive habits drop away and quietly subside.\n"
            "Neither cutting slander nor slick praise marks what he says—\n"
            "Wide awake in joy's calm Lord, says Saami, all his days."
        ),
        "explanation_hi": "निर्लेप ज्ञान का सरल प्रमाण है—निंदा और चापलूसी दोनों से मुक्ति और जाग्रत आनंद।",
        "explanation_en": "Spotless clarity shows up plainly: zero slander, zero flattery, steady wakeful peace.",
    },
    {
        "uid": "saami_sadh_sangat_be_034",
        "sloka_num": 240,
        "orig_sloka_num": 34,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 103,
        "pdf_page": 323,
        "variants_note": "clean high-res scan on san_0570.pdf p.323; footnote 1 glosses tati=uhi/tathi",
        "lines_dev": [
            "जंहिंखे साध संगति, अखियूं ॾिनियूं अलिथी,",
            "मिली तंहिं महबूब सां, मेटी ममता मति,",
            "जाते तूं मान नाहिं का, तकियो कियाइनि तति,",
            "जागरत में सुखपति, सामी सदाईं ॾिसे।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe sādha saṁgati, akhiyūṁ ɗiniyūṁ alithī,",
            "milī taṁhiṁ mahabūba sāṁ, meṭī mamatā mati,",
            "jāte tūṁ māna nāhiṁ kā, takiyo kiyāini tati,",
            "jāgarata meṁ sukhapati, sāmī sadāīṁ ɗise.",
        ],
        "hi": [
            "जिसको साधु-संगति ने निर्लेप ज्ञान की नई आँखें दे दीं,",
            "वह ममता की बुद्धि मिटाकर सीधे प्रियतम से मिल गया;",
            "जहाँ किसी प्रकार का अहंकार या 'मैं' नहीं टिकता, वहीं उसने अपना सहारा (तकिया) बनाया,",
            "और, सामी कहते हैं, जाग्रत अवस्था में सदा आनंद-स्वामी को देखता रहता है!",
        ],
        "en": [
            "Whoever received unstained eyes from saintly company,",
            "Wiped clinging away and walked straight into the Beloved;",
            "Right where pride and 'I' cannot stand, he set his pillow down—",
            "Beholding the Lord of Joy wide awake forever, says Saami!",
        ],
        "poetic_hi": (
            "निर्लेप आँखें मिल गईं, जिसे साधू-संगति माँहि,\n"
            "ममता मिटा प्रियतम मिले, कोई झिझक अब नाहिं;\n"
            "जहाँ मान-अभिमान नहीं, वहीं जमाया धाम—\n"
            "जाग्रत सुखपति देखे सामी, सदा अखंड विराम!"
        ),
        "poetic_en": (
            "Handed fresh, unstained eyes beside a saintly friend,\n"
            "He wiped out clinging and walked straight where lovers blend.\n"
            "Right where pride can find no chair, he set his quiet rest—\n"
            "Wide awake in joy's own Lord, says Saami, forever blessed."
        ),
        "explanation_hi": "संत-संग की निर्मल दृष्टि साधक को वहीं विश्राम देती है जहाँ अभिमान के लिए जगह ही नहीं रहती।",
        "explanation_en": "Clear eyes learned from saints rest precisely where pride has no foothold left.",
    },
    {
        "uid": "saami_sadh_sangat_be_035",
        "sloka_num": 241,
        "orig_sloka_num": 35,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 103,
        "pdf_page": 323,
        "variants_note": "clean high-res scan on san_0570.pdf p.323",
        "lines_dev": [
            "सदनि सौदाई, तंहिंखे जीअ जहान जा,",
            "जंहिं साध संगति जी, रज मस्तकि लाई,",
            "सो कूड़ी जाणी कल्पना, पांहिंजी पराई,",
            "तुही निहाई, संधि लधाइनि सम जी।",
        ],
        "lines_roman": [
            "sadani saudāī, taṁhiṁkhe jīa jahāna jā,",
            "jaṁhiṁ sādha saṁgati jī, raja mastaki lāī,",
            "so kūṛī jāṇī kalapanā, pāṁhiṁjī parāī,",
            "tuhī nihāī, saṁdhi ladhāini sama jī.",
        ],
        "hi": [
            "संसार के लोग उस साधक को पागल और दीवाना पुकारते हैं,",
            "जिसने साधु-संगति के चरणों की धूल अपने माथे पर लगा ली;",
            "पर उसने 'अपने-पराये' की सारी कल्पना को झूठा पहचान लिया,",
            "और उसी स्थिर ध्यान में उसे समदृष्टि और अद्वैत मिलन का रहस्य मिल गया!",
        ],
        "en": [
            "Worldly crowds call that one mad and out of his head,",
            "Who daubed the dust of saintly company across his brow;",
            "Knowing 'mine' and 'yours' as hollow fabrication,",
            "He discovered right there the secret union of even sight!",
        ],
        "poetic_hi": (
            "संसार जिसे पागल कहे, दुनिया कहे सौदाई,\n"
            "जिसने साधू-संग की, रज मस्तक पर लाई;\n"
            "अपने-पराये की कल्पना, झूठी उसने जान—\n"
            "उसी ध्यान में मिल गई, समता की पहचान!"
        ),
        "poetic_en": (
            "The neighborhood calls him half-cracked who dares to rub his brow,\n"
            "With humble dust from saintly floors without a royal bow.\n"
            "Judging 'mine' and 'other' pure invention made of air—\n"
            "He spotted equal union's secret shining squarely there."
        ),
        "explanation_hi": "संतों की चरण-धूलि माथे लगाने वाला संसार की नज़र में दीवाना दिखे पर भीतर अद्वैत समता पा लेता है।",
        "explanation_en": "Rubbing saints' dust on the brow looks strange to crowds, yet uncovers even-eyed union.",
    },
    {
        "uid": "saami_sadh_sangat_be_036",
        "sloka_num": 242,
        "orig_sloka_num": 36,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 103,
        "pdf_page": 323,
        "variants_note": "clean high-res scan on san_0570.pdf p.323",
        "lines_dev": [
            "सभुको फलु पाए, करे करम भला बुरा,",
            "सामी बचियो को सूरमो, साधूअ जी सिहाए,",
            "वरते वेद विचार सां, ममता मिटाए,",
            "जाड़ी वाझाय, ताड़े सजणु सामूंहों।",
        ],
        "lines_roman": [
            "sabhuko falu pāe, kare karama bhalā burā,",
            "sāmī baciyo ko sūramo, sādhūa jī sihāe,",
            "varate veda vicāra sāṁ, mamatā miṭāe,",
            "jāṛī vājhāya, tāṛe sajaṇu sāmūṁhoṁ.",
        ],
        "hi": [
            "अच्छे या बुरे कर्म करते हुए हर कोई अपने किए का फल भोगता ही है,",
            "सामी कहते हैं, कोई शूरवीर ही सच्चे साधु की सहायता से बच पाता है;",
            "वह ममता मिटाकर वेद-विचार और विवेक से जीवन जीता है,",
            "और गहरी ललक के साथ अपने प्रियतम मित्र को सीधे सामने निहारता है!",
        ],
        "en": [
            "Good deeds or bad, every mortal reaps what karma pays back;",
            "Only a rare hero escapes with a true saint's backing, says Saami—",
            "Erasing clinging to walk by Vedantic inquiry and good sense,",
            "Yearning eagerly to gaze upon the Beloved straight ahead!",
        ],
        "poetic_hi": (
            "अच्छे-बुरे कर्मों का, हर कोई भोगे फल,\n"
            "बच पाया कोई शूरवीर, साधू-सहाय के बल;\n"
            "ममता मिटा विचार से, चले वेद के संग—\n"
            "सामी ताके सज्जन सामने, ललक भरी उमंग!"
        ),
        "poetic_en": (
            "Good acts or foul, each traveler collects the exact bill;\n"
            "A rare brave soul slips free by saintly backing, calm and still.\n"
            "Wiping clinging out through clear inquiry and grace—\n"
            "He watches longingly, says Saami, for the Friend's own face."
        ),
        "explanation_hi": "कर्मफल के चक्र से बाहर निकलने का सीधा सहारा संत-सहायता, विवेक और अनन्य प्रेम-दृष्टि है।",
        "explanation_en": "Saintly help, clear inquiry, and direct longing lift one clear of karma's cycle.",
    },
    {
        "uid": "saami_sadh_sangat_be_037",
        "sloka_num": 243,
        "orig_sloka_num": 37,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 104,
        "pdf_page": 324,
        "variants_note": "clean high-res scan on san_0570.pdf p.324; footnotes gloss uparati=tyagi, usatati=saraha",
        "lines_dev": [
            "सभ खे साध संगति, लख लखाई अलिथी,",
            "समुझे थियो को सूरमो, अविद्या का उपरति,",
            "कंहिंजी करे कीनकी, निंदिया अऊं उसतति,",
            "जागरत में सुखपति, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "sabha khe sādha saṁgati, lakha lakhāī alithī,",
            "samujhe thiyo ko sūramo, avidiyā kā uparati,",
            "kaṁhiṁjī kare kīnakī, niṁdiyā aūṁ usatati,",
            "jāgarata meṁ sukhapati, sadā rahe sāmī cae.",
        ],
        "hi": [
            "साधु-संगति ने सबको उस निर्लेप परम तत्व का इशारा दिखा दिया है,",
            "कोई शूरवीर ही उसे समझकर अविद्या से पूर्ण विरक्त हो पाता है;",
            "अब वह न किसी की निंदा करता है और न कोरी प्रशंसा,",
            "और, सामी कहते हैं, जाग्रत होश में सदा आनंद-स्वामी के संग रहता है!",
        ],
        "en": [
            "Saintly company points out the unstained mark to everyone alike,",
            "Yet only a rare hero catches it and steps free of ignorance;",
            "He deals neither in slander nor in flattering praise—",
            "Remaining forever wide awake in the Lord of Joy, says Saami!",
        ],
        "poetic_hi": (
            "सबको साधू-संग ने, निर्लेप लख दिखाया,\n"
            "विरला शूरवीर अविद्या से, विरक्त हो निकल आया;\n"
            "निंदा-स्तुति छोड़ दोनों, शांत सदा निज भाव—\n"
            "जाग्रत सुखपति संग सामी, अटल प्रेम-स्वभाव!"
        ),
        "poetic_en": (
            "Good company holds the spotless signal open to all eyes;\n"
            "One hero reads it right and walks free past ignorance's lies.\n"
            "No slander sours his tongue, no flattery buys his ear—\n"
            "Awake inside the Lord of Joy, says Saami, crystal clear."
        ),
        "explanation_hi": "इशारा सबके लिए खुला है—समझकर अविद्या छोड़ने वाला निंदा-स्तुति से ऊपर उठकर जाग्रत रहता है।",
        "explanation_en": "The clue stands open to all; the brave who drop ignorance live above blame and praise.",
    },
    {
        "uid": "saami_sadh_sangat_be_038",
        "sloka_num": 244,
        "orig_sloka_num": 38,
        "sub_section": "Sadh Sangat Mahima (Be)",
        "book_page": 104,
        "pdf_page": 324,
        "variants_note": "closes Sadh Sangat Mahima (Be) & Step 5.6; clean high-res scan on san_0570.pdf p.324; footnote 3 glosses achati=layak",
        "lines_dev": [
            "सभ खे साध संगति, थी अलख लखाई,",
            "कंहिं प्रेमीअ ॾिठो, करे मनु अचति,",
            "लखी गुर विचार सां, सची सार रहति,",
            "मंझिहिं पाण परत, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "sabha khe sādha saṁgati, thī alakha lakhāī,",
            "kaṁhiṁ premīa ɗiṭho, kare manu acati,",
            "lakhī gura vicāra sāṁ, sacī sāra rahati,",
            "maṁjhihiṁ pāṇa parata, sadā rahe sāmī cae.",
        ],
        "hi": [
            "साधु-संगति सबको उस अलख तत्व का दर्शन करा देती है,",
            "किसी सच्चे प्रेमी ने अपना मन पात्र और निर्मल बनाकर उसे देख भी लिया;",
            "गुरु-विचार से उसने जीवन की सच्ची और सारयुक्त रहनी को पहचान लिया,",
            "और, सामी कहते हैं, वह सदा अपने ही भीतर स्वयं के प्रति समर्पित होकर रहता है!",
        ],
        "en": [
            "Saintly company reveals the Unseen to every open visitor;",
            "Some sincere lover made her heart worthy and beheld Him plain—",
            "Discovering through the Guru's inquiry the real essence of living,",
            "Forever turned inward within her very own Self, says Saami!",
        ],
        "poetic_hi": (
            "सबको साधू-संगति ने, अलख दिया दिखलाय,\n"
            "पात्र बनाकर मन प्रेमी ने, देख लिया सुहाय;\n"
            "गुरु-विचार से जान ली, सच्ची सार-रहति—\n"
            "सामी सदा निज भीतर, एकरस अटल स्थिति!"
        ),
        "poetic_en": (
            "Good company holds the Unseen right out in public view;\n"
            "One worthy lover cleared her heart and gazed completely through.\n"
            "By Guru-wisdom seizing life's genuine way to be—\n"
            "Forever home inside herself, says Saami, calm and free."
        ),
        "explanation_hi": "साध-संगत का समापन यही है: पात्र मन, गुरु-विचार और सच्ची रहनी से अपने ही भीतर अखंड विश्राम।",
        "explanation_en": "Closing Sadh Sangat Mahima: a worthy mind, Guru-inquiry, and honest living anchor you at home within.",
    },
]
