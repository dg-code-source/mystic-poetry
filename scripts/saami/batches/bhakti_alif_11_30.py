#!/usr/bin/env python3
"""Batch 5.8a: Bhakti (Alif) #11-30 (san_0570.pdf pp.513-519, book pp.4-10, Part 2).

Extends existing pilot chapter 'bhakti' (UID 'saami_ang_03_bhakti', id=3),
which already holds pilot slokas #1-10.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "bhakti"
CHAPTER_UID = "saami_ang_03_bhakti"

SLOKAS: list[dict] = [
    {
        "uid": "saami_bhakti_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Bhakti (Alif)",
        "book_page": 4,
        "pdf_page": 513,
        "variants_note": "Part 2 (Bhago Biyo) Bhakti (Alif) #11",
        "lines_dev": [
            "भाउ भगति जी पंग, पीती जिन परतीति सां,",
            "से ॾेई कंधि कलिप खे, सामी थिया सरबंग,",
            "वेना अठई तखत ते, तंग ते रखी तंग,",
            "रातियां ॾीहां रंग, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "bhāu bhagati jī paṁga, pītī jina paratīti sāṁ,",
            "se ɗeī kaṁdhi kalipa khe, sāmī thiyā sarabaṁga,",
            "venā aṭhaī takhata te, taṁga te rakhī taṁga,",
            "rātiyāṁ ɗīhāṁ raṁga, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "जिन्होंने विश्वास के साथ प्रेम-भक्ति का नशा पी लिया,",
            "वे कल्पना को पीठ दिखाकर, सामी कहते हैं, पूर्ण रूप से उसी में लीन हो गए;",
            "आठों पहर आत्मिक तख़्त पर पैर पर पैर धरे निश्चिंत बैठे रहकर,",
            "वे रात-दिन प्रियतम के संग मिलकर आनंद-रंग मनाते हैं।",
        ],
        "en": [
            "Those who drank the intoxicating draught of loving devotion with trust,",
            "Turned their backs on imagination and became, says Saami, wholly absorbed;",
            "Seated at ease on the inner throne all eight watches, leg resting over leg,",
            "Night and day they celebrate in union with the Beloved.",
        ],
        "poetic_hi": (
            "भाव-भक्ति की मस्ती जिनने परतीति संग पी ली,\n"
            "कलिप-भरम को पीठ दिखाकर वे हो गए पूरे साध-संगी;\n"
            "तख़्त पे पैर पे पैर रखे आठों पहर मस्त हैं—\n"
            "सामी! रात-दिन महबूब संग रचाएँ प्रेम की रंग-रलियों वाली होली।"
        ),
        "poetic_en": (
            "They sipped devotion's bracing cup in quiet, steady trust,\n"
            "And left imagined fancies back behind them in the dust.\n"
            "Across the inner throne they sit, legs crossed, unhurried, free—\n"
            "Day and night with their Beloved in unbroken revelry."
        ),
        "explanation_hi": "भक्ति की मस्ती को राजा जैसी बेफ़िक्री के रूपक से दिखाया है: भीतर के सिंहासन पर निश्चिंत आसन और रात-दिन प्रियतम का सान्निध्य।",
        "explanation_en": "True devotion brings royal ease: seated unbothered on the inner throne, night and day in unbroken companionship.",
    },
    {
        "uid": "saami_bhakti_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Bhakti (Alif)",
        "book_page": 4,
        "pdf_page": 513,
        "variants_note": "Part 2 Bhakti (Alif) #12",
        "lines_dev": [
            "भाउ भगति जी पंग, पीती जिन परतीति सां,",
            "से सामी पद सती, थिया महबती मलंग,",
            "सुम्हियां सुखपति सेज ते, तंग ते रखी तंग,",
            "रातियूं ॾीहां रंग, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "bhāu bhagati jī paṁga, pītī jina paratīti sāṁ,",
            "se sāmī pada satī, thiyā mahabatī malaṁga,",
            "sumhiyāṁ sukhapati seja te, taṁga te rakhī taṁga,",
            "rātiyūṁ ɗīhāṁ raṁga, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "जिन्होंने श्रद्धा सहित भाव-भक्ति का प्याला पी लिया,",
            "वे सामी कहते हैं, सत्य-पद में स्थित प्रेमी फ़क़ीर (मलंग) हो गए;",
            "आनंद-शय्या पर निश्चिंत पैर पर पैर धरे सोते हुए,",
            "वे रात-दिन प्रियतम के संग मिलकर प्रेम का रंग मनाते हैं।",
        ],
        "en": [
            "Those who drank the nectar-draught of heartfelt devotion with faith,",
            "Became, says Saami, ecstatic mendicants steadfast in the true state;",
            "Resting on the couch of sovereign peace with leg crossed over leg,",
            "Night and day they share the bliss of union with the Beloved.",
        ],
        "poetic_hi": (
            "जिसने पिया भक्ति-प्याला सच की परतीति धर,\n"
            "वह बन गया प्रेमी मलंग, सत्य-पद में ठहरकर;\n"
            "सुख की सेज पर पैर पसार निश्चिंत सोए सामी—\n"
            "रात-दिन महबूब संग रमे, न कोई चिंता, न डर।"
        ),
        "poetic_en": (
            "Who drinks the wine of tender bhakti with unshaken grace,\n"
            "Becomes a carefree lover rooted in the truthful place.\n"
            "Stretched out on contentment's couch, legs crossed without a sigh—\n"
            "They keep unbroken festival with the Beloved nigh."
        ),
        "explanation_hi": "'महबती मलंग'—सामी भक्ति के आनंद को दरवेश की निश्चिंत फकीरी से जोड़ते हैं, जहाँ कोई सांसारिक डर नहीं बचता।",
        "explanation_en": "Saami calls the seasoned devotee a 'mahabati malang'—a love-drunk dervish sleeping worry-free in peace.",
    },
    {
        "uid": "saami_bhakti_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Bhakti (Alif)",
        "book_page": 5,
        "pdf_page": 514,
        "variants_note": "fn.1 वराए = बिना (कान्सवाए); fn.2 बोध = ज्ञान, समझ; fn.3 अलिमानु = वुमान, ख़्याली गुण; fn.4 निरबाणु = इच्छा-रहित; app. 'में (को)'",
        "lines_dev": [
            "भगति वराए गिआनु, जीअं मूली आब रे,",
            "बोधु वराए न मिटी, अविदिया जो आपिमानु,",
            "समुझी ॾिसु सामी चए, कढी सभु अलिमानु,",
            "निरमलु पदु निरबाणु, हाजिरु ॾिसें हथ ते।",
        ],
        "lines_roman": [
            "bhagati varāe giānu, jīaṁ mūlī āba re,",
            "bodhu varāe na miṭī, avidiyā jo āpimānu,",
            "samujhī ɗisu sāmī cae, kaḍhī sabhu alimānu,",
            "nirmalu padu nirbāṇu, hājiru ɗiseṁ hatha te.",
        ],
        "hi": [
            "भक्ति के बिना ज्ञान वैसा ही रूखा है जैसे पानी के बिना मूली;",
            "और ज्ञान-बोध के बिना अविद्या का अहंकार कभी नहीं मिटता।",
            "सामी कहते हैं, सभी मनगढ़ंत ख़्यालों को हटाकर समझ से देख—",
            "तब तुझे वह निर्मल निर्वाण-पद अपनी हथेली पर ही प्रत्यक्ष दिखाई देगा।",
        ],
        "en": [
            "Knowledge without devotion is dry as a radish without water;",
            "Yet without awakening, ignorance's pride never dissolves.",
            "Look with understanding, says Saami, clearing away all mental fancies—",
            "And you will see the pure state of liberation right upon your palm.",
        ],
        "poetic_hi": (
            "बिन भक्ति ज्ञान सूखा है, जैसे बिन जल मूली जान,\n"
            "बिन बोध के मिटता नहीं अविद्या का अभिमान;\n"
            "मन के सारे वहम निकाल, समझ जगा तू सामी—\n"
            "तेरी हथेली पर ही रखा है निर्मल पद निरबाण।"
        ),
        "poetic_en": (
            "Dry lore without devotion wilts like radishes sans rain,\n"
            "While zeal without awakening leaves ignorance's stain.\n"
            "Sweep every daydream from the mind and look with steady sight—\n"
            "Pure liberation rests right on your open palm in light."
        ),
        "explanation_hi": "भक्ति और ज्ञान एक-दूसरे के पूरक हैं—एक के बिना दूसरा अधूरा रहता है; दोनों मिलें तो मुक्ति हथेली के आंवले जैसी प्रत्यक्ष है।",
        "explanation_en": "Devotion and knowledge balance each other like water and seed; together they put awakening right in your hand.",
    },
    {
        "uid": "saami_bhakti_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Bhakti (Alif)",
        "book_page": 5,
        "pdf_page": 514,
        "variants_note": "fn.5 खुशबूअ (for गंधु)",
        "lines_dev": [
            "भगति मंझि भगवंतु, जीअं गंधु फुलन में,",
            "करोड़न मां को हिकड़ो, समुझे संतु महंतु,",
            "जो कलिपत कढी जीअ मां, सामी थियो बलबंतु,",
            "जंहिंजो आदि न अंतु, सो ॾियो ॾिनाईं ॾेह में।",
        ],
        "lines_roman": [
            "bhagati maṁjhi bhagavaṁtu, jīaṁ gaṁdhu phulana meṁ,",
            "karoṛana māṁ ko hikaṛo, samujhe saṁtu mahaṁtu,",
            "jo kalipata kaḍhī jīa māṁ, sāmī thiyo balabaṁtu,",
            "jaṁhiṁjo ādi na aṁtu, so ɗiyo ɗināīṁ ɗeha meṁ.",
        ],
        "hi": [
            "भक्ति के भीतर भगवान वैसे ही बसे हैं जैसे फूलों में सुगंध;",
            "करोड़ों में कोई एक संत-महंत ही इस भेद को समझ पाता है।",
            "जिसने अपने जी से कल्पना निकाल दी, सामी कहते हैं, वही बलवान बना—",
            "और जिसका न आदि है न अंत, उसी का दीपक उसके तन-देश में जल उठा।",
        ],
        "en": [
            "God dwells inside devotion just as fragrance hides inside a flower;",
            "One rare saint or master among millions perceives this truth.",
            "Who cast imagination from the heart grew mighty, says Saami—",
            "The Beginningless, Endless One lit a lamp right within that body.",
        ],
        "poetic_hi": (
            "फूलों में ज्यों खुशबू बसी, भक्ति में भगवंत,\n"
            "करोड़ों में इक विरला जाने, कोई संत-महंत;\n"
            "मन की कल्पना छोड़ जो सामी बना बलवंत—\n"
            "उसके तन में जला दिया उसने जिसका आदि न अंत।"
        ),
        "poetic_en": (
            "Inside devotion hides the Lord, like perfume in a rose,\n"
            "Yet scarcely one among ten million understands or knows.\n"
            "Who drove out fancy grew in strength, says Saami, calm and free—\n"
            "The Endless lit a living lamp inside that clay body."
        ),
        "explanation_hi": "फूल-सुगंध की उपमा बताती है कि ईश्वर भक्ति से कोई बाहर की अलग वस्तु नहीं, बल्कि उसका अंतर्निहित प्राण है।",
        "explanation_en": "Like scent in a blossom, the Divine isn't separate from sincere devotion—it is its living core.",
    },
    {
        "uid": "saami_bhakti_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Bhakti (Alif)",
        "book_page": 5,
        "pdf_page": 514,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "भगति बिझाए, सहसी जन सीतल किया,",
            "सामी मिलिया सरूप सां, लिव सची लाए,",
            "ममता मिटाए, पीअनि पियारिन प्रेम रसु।",
        ],
        "lines_roman": [
            "bhagati bijhāe, sahasī jana sītala kiyā,",
            "sāmī miliyā sarūpa sāṁ, liva sacī lāe,",
            "mamatā miṭāe, pīani piyārina prema rasu.",
        ],
        "hi": [
            "भक्ति ने भीतर की तपिश बुझाकर हज़ारों जनों को शीतल कर दिया;",
            "सच्ची लौ लगाकर, सामी कहते हैं, वे अपने निज-स्वरूप से मिल गए,",
            "और ममता मिटाकर वे स्वयं प्रेम-रस पीते हैं तथा दूसरों को भी पिलाते हैं।",
        ],
        "en": [
            "Devotion quenched the inner fire and cooled thousands of souls;",
            "Fixing true absorption, says Saami, they met their own true Form;",
            "Erasing possessiveness, they drink the nectar of love and offer it to others.",
        ],
        "poetic_hi": (
            "भक्ति ने आग बुझाकर हज़ारों मन शीतल किए,\n"
            "सच्ची लौ लगा सामी अपने निज-स्वरूप मिले;\n"
            "ममता सारी मेट के, खुद पीएँ औ सबको दें—\n"
            "प्रेम-रस की धारा बहती उनके निर्मल हृदय से।"
        ),
        "poetic_en": (
            "Devotion quenched the fevered blaze and cooled a thousand souls,\n"
            "By steady longing, Saami says, they reached their truest goals.\n"
            "With mine-and-thine dissolved away, they drink love's quiet spring—\n"
            "And pour its soothing sweetness out for every living thing."
        ),
        "explanation_hi": "सच्ची भक्ति केवल स्वयं को शांत नहीं करती, बल्कि ममता मिटाकर प्रेम-रस को चारों ओर बाँटने का सामर्थ्य देती है।",
        "explanation_en": "Real bhakti cools inner turmoil and overflows naturally into selfless sharing of love.",
    },
    {
        "uid": "saami_bhakti_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Bhakti (Alif)",
        "book_page": 6,
        "pdf_page": 515,
        "variants_note": "fn.1 चप्पू = ॻन/ओलू (oar); fn.2 मलाह = बेड़ी हलाअण वारो (boatman)",
        "lines_dev": [
            "करि भाउ भगति, सामी तरु संसारु तूं,",
            "बेड़ी करि विसाह जी, चप्पू महब्बत मति,",
            "सतगुरु पूरु मलाहु करि, पतणु कढु कुमति,",
            "साखी ॼाणी सति, त पहुचीं पारि भरम खों।",
        ],
        "lines_roman": [
            "kari bhāu bhagati, sāmī taru saṁsāru tūṁ,",
            "beṛī kari visāha jī, cappū mahabbata mati,",
            "sataguru pūru malāhu kari, pataṇu kaḍhu kumati,",
            "sākhī ñāṇī sati, ta pahucīṁ pāri bharama khoṁ.",
        ],
        "hi": [
            "सामी कहते हैं, प्रेम-भक्ति करके तू इस संसार-सागर को पार कर ले:",
            "भरोसे की नाव बना और प्रेम-मति का चप्पू पकड़;",
            "पूर्ण सतगुरु को केवट रखकर कुमति को घाट से निकाल बाहर कर,",
            "और सत्य-साक्षी को जानकर भरम के उस पार पहुँच जा।",
        ],
        "en": [
            "Cross this world-ocean, says Saami, through heartfelt devotion:",
            "Build a boat of trust and take loving wisdom for your oar;",
            "Make the perfect Guru your boatman and sweep folly off the landing,",
            "Know the truthful Witness, and you will reach past doubt's far shore.",
        ],
        "poetic_hi": (
            "भाव-भक्ति से सामी, भव-सागर जा तू तर,\n"
            "नाव बना विसाह की, चप्पू प्रेम का धर;\n"
            "पूरा सतगुरु मल्लाह हो, कुमति को दे उतार—\n"
            "सच्चा साखी जान ले, तो भरम के हो जाए पार।"
        ),
        "poetic_en": (
            "Sail across this restless sea with heartfelt bhakti, friend,\n"
            "Carve your boat from steady trust, let love-struck reason bend.\n"
            "Put the perfect Guru on helm, toss folly off the dock—\n"
            "Know the Witness standing true, and clear delusion's rock."
        ),
        "explanation_hi": "नाव (विश्वास), चप्पू (प्रेम-बुद्धि), और मल्लाह (सद्गुरु)—भक्ति-मार्ग का पूरा रूपक एक ही श्लोक में।",
        "explanation_en": "A crisp maritime allegory: boat of faith, oar of love, Guru as captain, leaving folly at the pier.",
    },
    {
        "uid": "saami_bhakti_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Bhakti (Alif)",
        "book_page": 6,
        "pdf_page": 515,
        "variants_note": "Part 2 Bhakti (Alif) #17",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "जन खे ॾिनी सतगुरूअ, अलही इशारत,",
            "पीअनि पीआरिन ब्रह्म रसु, मेटी मोह ममत,",
            "जाग्रत में सुखपति, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "jana khe ɗinī satagurūa, alahī iśārata,",
            "pīani pīārina brahma rasu, meṭī moha mamata,",
            "jāgrata meṁ sukhapati, sadā rahani sāmī cae.",
        ],
        "hi": [
            "भाग्यशाली भक्त कभी किसी दूसरे के सामने झुककर भटकते नहीं;",
            "उन्हें सतगुरु ने असीम ईश्वरीय संकेत दे दिया है।",
            "वे मोह-ममता मिटाकर ब्रह्म-रस पीते और पिलाते हैं,",
            "सामी कहते हैं, वे जागृत अवस्था में भी सदा सुख-सम्राट बने रहते हैं।",
        ],
        "en": [
            "Blessed devotees never drift sideways chasing anything else;",
            "The true Guru gave them a subtle, divine inward sign.",
            "Erasing attachment and 'mine,' they drink and share Brahman's nectar—",
            "Living always, says Saami, as sovereigns of peace right in waking life.",
        ],
        "poetic_hi": (
            "बड़भागी भगत कभी न भटके दूजी ओर,\n"
            "जिसको दिया सतगुरु ने उस अलही इक संकेत की डोर;\n"
            "मोह-ममता मेट के, पीता-पिलाता ब्रह्म-रस—\n"
            "सामी! जागते भी सुखपति रहे, बँधा न काल-विवश।"
        ),
        "poetic_en": (
            "Fortunate devotees never turn toward a second door,\n"
            "The Guru dropped a secret sign that guides them to the core.\n"
            "With mine and longing wiped away, they share the nectar free—\n"
            "Kings of joy, says Saami, while awake in history."
        ),
        "explanation_hi": "सद्गुरु के एक इशारे से भटकन समाप्त होती है और भक्त जागते-सोते आनंद का राजा बन जाता है।",
        "explanation_en": "One genuine clue from the Guru stops wandering and crowns the seeker with waking serenity.",
    },
    {
        "uid": "saami_bhakti_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Bhakti (Alif)",
        "book_page": 6,
        "pdf_page": 515,
        "variants_note": "Part 2 Bhakti (Alif) #18",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "जन खे ॾिनी सतगुरूअ, सामी मति महबति,",
            "भगत ॾिसनि जालीअ में, जानी मंझि जगत,",
            "कटी सभ कामत, अस्थित थिया आकास जां।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "jana khe ɗinī satagurūa, sāmī mati mahabati,",
            "bhagata ɗisani jālīa meṁ, jānī maṁjhi jagata,",
            "kaṭī sabha kāmata, asthita thiyā ākāsa jāṁ.",
        ],
        "hi": [
            "वे धन्य भक्त फिर किसी दूसरी राह की ओर नहीं जाते,",
            "जिन्हें सतगुरु ने, सामी कहते हैं, प्रेममयी प्रज्ञा दे दी है।",
            "वे भक्त इस जगत की झरोखे-सी जाली में ही अपने प्रियतम को देखते हैं,",
            "और सब कामनाएँ काटकर आकाश की भाँति अचल-अलिप्त हो जाते हैं।",
        ],
        "en": [
            "Those blessed devotees never lean aside toward anything else,",
            "To whom the Guru granted, says Saami, love-filled understanding.",
            "Through the lattice of this world they gaze upon their Beloved,",
            "Cutting every craving away to grow vast and still as the sky.",
        ],
        "poetic_hi": (
            "धन्य भगत फिर कभी न डोले दूजे रस्ते पास,\n"
            "जिन्हें सतगुरु ने दिया सामी प्रेम-मती प्रकाश;\n"
            "जग की जाली के आर-पार दिखें प्रीतम साफ़—\n"
            "सारी कामना कट गई, अचल हुए ज्यों आकाश।"
        ),
        "poetic_en": (
            "Blessed devotees refuse to turn toward a lesser track,\n"
            "The Guru gave them loving wit that keeps no curtain back.\n"
            "Behind the world's thin latticework they spy the Friend close by—\n"
            "Every craving snipped away, steady as the sky."
        ),
        "explanation_hi": "'जालीअ में जानी'—संसार बाधक दीवार नहीं, झरोखा है जिसमें से प्रेम-भरी दृष्टि को प्रियतम दिख जाता है।",
        "explanation_en": "For a loving eye, the world stops being a prison wall and turns into latticework revealing the Beloved.",
    },
    {
        "uid": "saami_bhakti_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Bhakti (Alif)",
        "book_page": 7,
        "pdf_page": 516,
        "variants_note": "fn.1 चींतीअ = किटिली (ant); fn.2 कुंजर = हाथी (elephant)",
        "lines_dev": [
            "जेको भगति करे, सामी सदा प्रीति सां,",
            "अविदिया पंड मथे तों, लाहे हेठि धरे,",
            "चींतीअ अऊं कुंजर में, साखी ॾिसी ठरे,",
            "तंहिं खों पेरु परे, कॾहीं थियां कीनकी।",
        ],
        "lines_roman": [
            "jeko bhagati kare, sāmī sadā prīti sāṁ,",
            "avidiyā paṁḍa mathe toṁ, lāhe heṭhi dhare,",
            "cīṁtīa aūṁ kuṁjara meṁ, sākhī ɗisī ṭhare,",
            "taṁhiṁ khoṁ peru pare, kaɗhīṁ thiyāṁ kīnakī.",
        ],
        "hi": [
            "जो कोई सदा प्रीति के साथ भक्ति करता है, सामी कहते हैं,",
            "वह अविद्या की भारी गठरी अपने सिर से उतारकर नीचे रख देता है;",
            "वह चींटी और हाथी—दोनों में एक ही साक्षी को देखकर शीतल होता है,",
            "और उससे एक क़दम भी कभी दूर नहीं हटता।",
        ],
        "en": [
            "Whoever practices devotion with abiding love, says Saami,",
            "Lifts the heavy bundle of ignorance off the head and sets it down;",
            "Seeing the single Witness inside both ant and elephant, the heart grows cool—",
            "Never stepping even a single foot away from that Truth.",
        ],
        "poetic_hi": (
            "जो सामी सदा प्रीति संग भक्ति को सँभाले,\n"
            "अविद्या की गठरी सिर से उतार नीचे डाले;\n"
            "चींटी और हाथी में एक ही साखी देख ठरे—\n"
            "एक क़दम भी दूर न होवे, पग-पग संग चले।"
        ),
        "poetic_en": (
            "Who walks the road of bhakti with a steady, loving grace,\n"
            "Sets down ignorance's heavy sack and slows the frantic pace.\n"
            "In tiny ant and elephant one Witness brings release—\n"
            "Not a single step apart from that unbroken peace."
        ),
        "explanation_hi": "सिर का बोझ उतारना अज्ञान का त्याग है, और चींटी-हाथी समदर्शिता सच्ची भक्ति की पहचान।",
        "explanation_en": "Setting down ignorance lightens the head; honoring the same Witness in ant and elephant proves real devotion.",
    },
    {
        "uid": "saami_bhakti_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Bhakti (Alif)",
        "book_page": 7,
        "pdf_page": 516,
        "variants_note": "Part 2 Bhakti (Alif) #20; L3 lūṁ/nūṁ phrasing checked from scan",
        "lines_dev": [
            "भगति भोली भाउ, कई जंहिं करतार जी,",
            "अची तंहिंसां ओचती, सामी थियो सहाउ,",
            "लूं पी ॾिसी तनि खे, लिव सचायी लाउ,",
            "विचूं भरम वियाउ, त माणे दुर दरस जा।",
        ],
        "lines_roman": [
            "bhagati bholī bhāu, kaī jaṁhiṁ karatāra jī,",
            "acī taṁhiṁsāṁ ocatī, sāmī thiyo sahāu,",
            "lūṁ pī ɗisī tani khe, liva sacāyī lāu,",
            "vicūṁ bharama viyāu, ta māṇe dura darasa jā.",
        ],
        "hi": [
            "जिसने सीधे-सच्चे भोले भाव से कर्तार की भक्ति की,",
            "अचानक आकर, सामी कहते हैं, प्रभु स्वयं उसके सहायक बन गए;",
            "रोम-रोम से उन्हीं को देख और सच्ची लौ लगा—",
            "बीच का भरम दूर हटा, ताकि दर्शन के अमूल्य मोती पा सके।",
        ],
        "en": [
            "Whoever worships the Creator with simple, guileless devotion,",
            "Finds, says Saami, the Lord arriving suddenly as helper;",
            "Gazing at Them through every pore with true absorption—",
            "Sweep doubt from the middle and harvest the pearls of vision.",
        ],
        "poetic_hi": (
            "भोले सच्चे भाव से जिसने की करतार की भगती,\n"
            "आप सहायक हो गए सामी, आ पहुँची कृपा अचानक;\n"
            "रोम-रोम में वही समाएँ, लग जाए सच्ची लौ—\n"
            "बीच से भरम हटा दे, चुन दरस के मोती अनगिनत।"
        ),
        "poetic_en": (
            "Who serves the Maker simply with an open, honest heart,\n"
            "Finds grace arriving suddenly to take the seeker's part.\n"
            "Let every pore behold that Light in deep fidelity—\n"
            "Sweep doubt aside and claim the pearls of clear epiphany."
        ),
        "explanation_hi": "'भोली भाउ'—पाखंड और चतुराई से रहित सरल समर्पण ही ईश्वर को तुरंत खींच लाता है।",
        "explanation_en": "Guileless simplicity draws divine help faster than elaborate cleverness ever could.",
    },
    {
        "uid": "saami_bhakti_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Bhakti (Alif)",
        "book_page": 7,
        "pdf_page": 516,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "संतनि ॻाल्ह चई, नाना भाउ भगति जी,",
            "सामी सिक सचीअ सां, कंहिं विरली जन कई,",
            "पांहिंजी मंझि पई, सुखु लधाइन सम जो।",
        ],
        "lines_roman": [
            "saṁtani ɠālha caī, nānā bhāu bhagati jī,",
            "sāmī sika sacīa sāṁ, kaṁhiṁ viralī jana kaī,",
            "pāṁhiṁjī maṁjhi paī, sukhu ladhāina sama jo.",
        ],
        "hi": [
            "संतों ने भक्ति के अनेक भावों और रूपों की बात कही है,",
            "पर सच्ची तड़प के साथ, सामी कहते हैं, कोई विरला ही उसे करता है;",
            "उसी विरले ने अपने भीतर उतरकर समता का परम सुख पा लिया।",
        ],
        "en": [
            "Saints have spoken of many forms and moods of devotion,",
            "Yet with true longing, says Saami, only a rare seeker practices it;",
            "Stepping into their own core, they discovered the joy of equanimity.",
        ],
        "poetic_hi": (
            "संतों ने तो कह दिए भक्ति के नाना भेद,\n"
            "सामी! सच्ची सिक संग निभाए कोई विरला एक;\n"
            "जो पैठा अपने भीतर ही, भेद-भाव सब खो—\n"
            "पा लिया उसने आनंद परम, समता वाला नेक।"
        ),
        "poetic_en": (
            "The saints described a hundred ways devotion may unfold,\n"
            "Yet scarcely one pursues it with a longing pure and bold.\n"
            "That rare soul stepped inside itself, beyond both praise and sting—\n"
            "And found the quiet luxury that equal vision brings."
        ),
        "explanation_hi": "शास्त्र अनेक भेद गिना सकते हैं, पर सच्ची तड़प से भीतर उतरने वाला ही समभाव के सुख को चखता है।",
        "explanation_en": "Talks enumerate styles of devotion, but only genuine inward yearning yields equanimity.",
    },
    {
        "uid": "saami_bhakti_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Bhakti (Alif)",
        "book_page": 8,
        "pdf_page": 517,
        "variants_note": "Part 2 Bhakti (Alif) #22",
        "lines_dev": [
            "भाॻोती भगत, माणिन सुखु सरूप जो,",
            "समुझी जन सामी चए, अलिही इशारत,",
            "चढ़िया चेतन चित ते, कटी सभ कलिपत,",
            "ऐनु अभेद अद्वैत, बाणी बोलिनि बेहद जी।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, māṇina sukhu sarūpa jo,",
            "samujhī jana sāmī cae, alihī iśārata,",
            "caṛhiyā cetana cita te, kaṭī sabha kalipata,",
            "ainu abheda advaita, bāṇī bolini behada jī.",
        ],
        "hi": [
            "धन्य भक्त अपने निज-स्वरूप के आनंद का रसास्वादन करते हैं;",
            "सामी कहते हैं, ईश्वरीय इशारे को भली-भाँति समझकर,",
            "वे चेतन-चित्त की ऊँचाई पर चढ़ जाते हैं और सब कल्पनाएँ कट जाती हैं—",
            "उनकी वाणी से असीम, अभेद अद्वैत का ही स्वर बहता है।",
        ],
        "en": [
            "Blessed devotees relish the joy of their own true nature;",
            "Understanding the divine hint, says Saami,",
            "They ascend to luminous awareness with all illusions cut away—",
            "Speaking the boundless word of undivided non-duality.",
        ],
        "poetic_hi": (
            "धन्य भगत निज-रूप का सुख सदा ही माणें,\n"
            "अलही इक इशारे को सामी भली पहचानें;\n"
            "चढ़ चेतन के शिखर पे, काट सब कल्पना-जाल—\n"
            "बोली बोलें बेहद वाली, अद्वैत अभेद बेमिसाल।"
        ),
        "poetic_en": (
            "Fortunate lovers savor peace inside their native grace,\n"
            "Reading the subtle heavenly sign across time's open face.\n"
            "They climb awareness' quiet peak and slice each myth in two—\n"
            "Their speech rings boundless, undivided, crystalline, and true."
        ),
        "explanation_hi": "ईश्वर का संकेत समझ लेने पर वाणी स्वतः असीम अद्वैत की हो जाती है।",
        "explanation_en": "Once the subtle inner clue clicks, even ordinary speech echoes boundless oneness.",
    },
    {
        "uid": "saami_bhakti_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Bhakti (Alif)",
        "book_page": 8,
        "pdf_page": 517,
        "variants_note": "Part 2 Bhakti (Alif) #23",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "जन खे ॾिनी सतगुरूअ, सची मति महबति,",
            "ॾिसनि नितु देहीअ में, मधुर मूरति,",
            "कटी सभ कलिपत, सामी माणिन सांत सुखु।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "jana khe ɗinī satagurūa, sacī mati mahabati,",
            "ɗisani nitu dehīa meṁ, madhura mūrati,",
            "kaṭī sabha kalipata, sāmī māṇina sāṁta sukhu.",
        ],
        "hi": [
            "भाग्यशाली भक्त फिर किसी दूसरे आश्रय की ओर नहीं जाते,",
            "जिन्हें सतगुरु ने सच्ची प्रेम-मति प्रदान की है;",
            "वे नित्य इस देह के भीतर ही मधुर मूरत का दर्शन करते हैं,",
            "और सब कल्पनाएँ काटकर, सामी कहते हैं, शांत सुख का भोग करते हैं।",
        ],
        "en": [
            "Blessed devotees never drift toward any second shore,",
            "Whom the Guru gifted with true, love-steeped intelligence;",
            "Daily they behold the sweet Image inside this very body—",
            "Slicing all illusion, says Saami, they live in quiet bliss.",
        ],
        "poetic_hi": (
            "बड़भागी भगत न भटकें दूजे आसरे पार,\n"
            "जिन्हें सतगुरु से मिला प्रेम-मती उपहार;\n"
            "नित निज देही भीतर ही दिखती मधुर मूरत—\n"
            "काट कल्पना सामी पावें शांत सुख अपार।"
        ),
        "poetic_en": (
            "No second refuge tempts the soul whom love has made complete,\n"
            "The Guru poured clear wisdom down, affectionate and sweet.\n"
            "Within the body day by day a gracious Form shines bright—\n"
            "Illusion cut away, says Saami, calm in quiet light."
        ),
        "explanation_hi": "'नितु देहीअ में मधुर मूरति'—बाहर खोजने के बजाय अपने ही भीतर के सामी-स्वरूप का नित्य दर्शन।",
        "explanation_en": "Instead of chasing faraway idols, devotees behold the sweet Presence daily right indoors.",
    },
    {
        "uid": "saami_bhakti_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Bhakti (Alif)",
        "book_page": 8,
        "pdf_page": 517,
        "variants_note": "fn.1 अपिरितु = बेपरवाह, प्यारो (unattached, carefree)",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "मिटियो जंहिंजे मन मां, सामी मोह ममत,",
            "वरती वेदि वीचार सां, ऐनु अभेद अपिरितु,",
            "राई ऐं परबतु, सम ॼाणी सामी चए।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "miṭiyo jaṁhiṁje mana māṁ, sāmī moha mamata,",
            "varatī vedi vīcāra sāṁ, ainu abheda apiritu,",
            "rāī eṁ parabatu, sama ñāṇī sāmī cae.",
        ],
        "hi": [
            "भाग्यशाली भक्त कभी किसी दूसरे मोह की तरफ़ नहीं मुड़ते,",
            "जिनके मन से, सामी कहते हैं, मोह और ममता पूरी तरह मिट गए;",
            "वेद-विचार के द्वारा वे अद्वैत, अभेद और बेपरवाह स्थिति में जीते हैं—",
            "राई और पर्वत दोनों को वे एक-समान जानते हैं।",
        ],
        "en": [
            "Blessed devotees never swerve aside toward a second lure,",
            "Whose minds, says Saami, have erased attachment and 'mine';",
            "Through Vedic inquiry they dwell undivided, unattached, serene—",
            "Knowing a mustard seed and a mountain to be wholly equal.",
        ],
        "poetic_hi": (
            "धन्य भगत दूजी दिशा में कतई न जावें,\n"
            "जिनके मन से मोह-ममता जड़ से मिट जावें;\n"
            "वेद-विचार संग बरतें वे अद्वैत बेपरवाह—\n"
            "राई और पर्वत दोनों सामी इक-सा पावें।"
        ),
        "poetic_en": (
            "The blessed heart avoids the tug of every lesser bait,\n"
            "For clinging and possessiveness have vanished from its gate.\n"
            "Steeped in inquiry, fearless, free, and utterly serene—\n"
            "A mustard seed and mountain stand as equals on its screen."
        ),
        "explanation_hi": "'राई ऐं परबतु सम'—छोटे-बड़े का सांसारिक भेदभाव मिटने पर ही सच्ची समदृष्टि उत्पन्न होती है।",
        "explanation_en": "Equanimity is unmistakable once a speck of mustard seed weighs the same as a mountain peak.",
    },
    {
        "uid": "saami_bhakti_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Bhakti (Alif)",
        "book_page": 9,
        "pdf_page": 518,
        "variants_note": "fn.1 अपिरितु = बेपरवाह, न्यारो",
        "lines_dev": [
            "जीअं हरियो दरखतु, छाया फल फूल सुखु ॾेई,",
            "तीअं सभ कारज करे, भाॻोती भगत,",
            "रखे न रतीअ जेतरी, माया मोह ममत,",
            "ऐनु अभेद अपिरितु, सामी रहे सियाउ में।",
        ],
        "lines_roman": [
            "jīaṁ hariyo darakhatu, chāyā phala phūla sukhu ɗeī,",
            "tīaṁ sabha kāraja kare, bhāɠotī bhagata,",
            "rakhe na ratīa jetarī, māyā moha mamata,",
            "ainu abheda apiritu, sāmī rahe siyāu meṁ.",
        ],
        "hi": [
            "जैसे हरा-भरा वृक्ष निस्वार्थ छाया, फल और फूल देकर सबको सुख देता है,",
            "वैसे ही भाग्यशाली भक्त संसार के सभी काम करता है;",
            "पर मन में रत्ती भर भी माया, मोह या ममता नहीं रखता—",
            "सामी कहते हैं, वह अभेद और न्यारा होकर सदा शीतलता में रहता है।",
        ],
        "en": [
            "Just as a green tree gives shade, fruit, and blossoms for others' joy,",
            "So the blessed devotee performs every duty in the world;",
            "Keeping not a grain of illusion, clinging, or possessiveness—",
            "Undivided and unattached, says Saami, resting always in cool peace.",
        ],
        "poetic_hi": (
            "हरा-भरा ज्यों दरख़्त, छाया-फल-फूल सब दे,\n"
            "यों ही भाॻोती भगत, जग के सारे कारज करे;\n"
            "माया-मोह-ममता का रत्ती भी दाग न रखे—\n"
            "अभेद और न्यारा सामी शीतल छाँव में रहे।"
        ),
        "poetic_en": (
            "As some green tree gives shade and fruit and blossoms without fee,\n"
            "So works the blessed devotee in wide generosity.\n"
            "Not one red grain of clinging clings to heart or open hand—\n"
            "Cool, unattached, and whole, says Saami, rooted in the land."
        ),
        "explanation_hi": "पेड़ जैसा निस्वार्थ कर्म: देना भरपूर, पर बदले में कोई ममता या स्वामित्व न रखना।",
        "explanation_en": "Like a shade tree, the realized lover serves generously while keeping zero claim of ownership.",
    },
    {
        "uid": "saami_bhakti_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Bhakti (Alif)",
        "book_page": 9,
        "pdf_page": 518,
        "variants_note": "Part 2 Bhakti (Alif) #26",
        "lines_dev": [
            "भाॻोती भगत, रखे छिपे कीनकी,",
            "ॾिठो जंहिं देहीअ में, अनीअ आतम ततु,",
            "माणे मौज मुकति जी, मेटी सभ ममत,",
            "राई ऐं परबतु, सम ॼाणी सामी चए।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, rakhe chipe kīnakī,",
            "ɗiṭho jaṁhiṁ dehīa meṁ, anīa ātama tatu,",
            "māṇe mauja mukati jī, meṭī sabha mamata,",
            "rāī eṁ parabatu, sama ñāṇī sāmī cae.",
        ],
        "hi": [
            "धन्य भक्त मन में कोई छल या दुराव छिपाकर नहीं रखते;",
            "उन्हें इसी देह के भीतर अद्वितीय आत्म-तत्व के दर्शन हो गए हैं।",
            "वे समस्त ममता मिटाकर मुक्ति की मौज भोगते हैं,",
            "और राई तथा पर्वत दोनों को, सामी कहते हैं, एक समान जानते हैं।",
        ],
        "en": [
            "Blessed devotees keep nothing hidden or disguised within;",
            "Right inside this body they have seen the matchless essence of Self.",
            "Erasing every 'mine,' they enjoy the buoyant wave of liberation—",
            "Knowing mustard seed and mountain, says Saami, as one and the same.",
        ],
        "poetic_hi": (
            "धन्य भगत कुछ दुराव मन में रखत नाहीं,\n"
            "देख लिया देही में ही अनीत आतम साँईं;\n"
            "ममता मिटा के मुक्त की मौज सदा ही माणें—\n"
            "राई और पर्वत दोनों सामी इक-सा जाणें।"
        ),
        "poetic_en": (
            "The blessed hold no hidden mask, no secret sleight of mind,\n"
            "Within this very flesh the matchless Self is clearly signed.\n"
            "All clinging cleared, they ride the tide of fearless liberty—\n"
            "To them a mustard seed and cliff weigh equal, wholly free."
        ),
        "explanation_hi": "भीतर आत्मा का सीधा अनुभव होते ही सारे छल-कपट और ऊँच-नीच के पैमाने झर जाते हैं।",
        "explanation_en": "Seeing the Self indoors dissolves both secrecy and every false scale of big and small.",
    },
    {
        "uid": "saami_bhakti_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Bhakti (Alif)",
        "book_page": 9,
        "pdf_page": 518,
        "variants_note": "Part 2 Bhakti (Alif) #27",
        "lines_dev": [
            "भगतन खों भगवानु, पलक पराहों न थिये,",
            "अंदर बाहर सरवगति, ॾेई दरसनु दानु,",
            "कटी कोट जनम जो, अंदर जो अभिमानु,",
            "पाए पदु निरबाणु, सामी माणिन सांत सुखु।",
        ],
        "lines_roman": [
            "bhagatana khoṁ bhagavānu, palaka parāhoṁ na thiye,",
            "aṁdara bāhara saravagati, ɗeī darasanu dānu,",
            "kaṭī koṭa janama jo, aṁdara jo abhimānu,",
            "pāe padu nirbāṇu, sāmī māṇina sāṁta sukhu.",
        ],
        "hi": [
            "भगवान अपने भक्तों से एक पलक भर के लिए भी दूर नहीं होते;",
            "अंदर-बाहर सर्वव्यापी होकर वे सदा अपने दर्शन का दान देते हैं।",
            "वे करोड़ों जन्मों का भीतरी अहंकार काट डालते हैं—",
            "और भक्त निर्वाण-पद पाकर, सामी कहते हैं, शांत सुख का अनुभव करते हैं।",
        ],
        "en": [
            "Not for a single blink is God distant from the devotees;",
            "All-pervading inside and out, the Lord grants constant vision.",
            "Slicing away the inner pride built over countless births,",
            "They gain the state of release, says Saami, enjoying tranquil peace.",
        ],
        "poetic_hi": (
            "भगवान अपने भगत से पलक भी दूर न होए,\n"
            "भीतर-बाहर सरवगत, दरस दान नित देए;\n"
            "काट दे कोटि जनम का भीतर का अभिमान—\n"
            "सामी माणें शांत सुख, पाकर पद निरबान।"
        ),
        "poetic_en": (
            "Not for a blink does God withdraw from any faithful soul,\n"
            "Inside and out, all-filling, giving sight that makes them whole.\n"
            "The pride of countless lifetimes snaps in one forgiving gleam—\n"
            "They reach release, says Saami, calm inside peace's stream."
        ),
        "explanation_hi": "भक्त को भगवान को कहीं दूर से बुलाना नहीं पड़ता—वह तो पलक भर को भी आँखों से ओझल नहीं होता।",
        "explanation_en": "God is never absent even for an eyelash blink; vision burns away lifetimes of pride.",
    },
    {
        "uid": "saami_bhakti_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Bhakti (Alif)",
        "book_page": 10,
        "pdf_page": 519,
        "variants_note": "Part 2 Bhakti (Alif) #28",
        "lines_dev": [
            "भगतन खों भगवानु, पलक पराहों न थिये,",
            "करे तिनखे सरबगति, ॾेई दरसनु दानु,",
            "मिटियो तंहिंजे मन मां, देहीअ जो अभिमानु,",
            "पाए पदु निरबाणु, सामी माणिन सहजु सुखु।",
        ],
        "lines_roman": [
            "bhagatana khoṁ bhagavānu, palaka parāhoṁ na thiye,",
            "kare tinakhe sarabagati, ɗeī darasanu dānu,",
            "miṭiyo taṁhiṁje mana māṁ, dehīa jo abhimānu,",
            "pāe padu nirbāṇu, sāmī māṇina sahaju sukhu.",
        ],
        "hi": [
            "भगवान अपने भक्तों से एक पल के लिए भी अलग नहीं होते;",
            "अपने दर्शन का दान देकर वे उन्हें भी सर्वव्यापी बना देते हैं।",
            "उनके मन से देह का सारा अहंकार मिट जाता है—",
            "और वे निर्वाण-पद पाकर, सामी कहते हैं, सहज सुख भोगते हैं।",
        ],
        "en": [
            "Not for a single instant does God part from the devotees;",
            "By granting vision's gift, the Lord renders them all-pervading too.",
            "Pride in the physical frame dissolves out of the mind—",
            "Attaining liberation, says Saami, they live in effortless joy.",
        ],
        "poetic_hi": (
            "इक पल को भी दूर न होवे भगतन से भगवान,\n"
            "दरस दान से कर दे तिनको सरबगत समान;\n"
            "देह का मान-अहं मिटे, मन हो निर्मल-स्वच्छ—\n"
            "पा निरबान सहज सुख माणें सामी सदा प्रत्यक्ष।"
        ),
        "poetic_en": (
            "Never a moment far away stands God from loving kin,\n"
            "By giving sight, the Infinite expands them from within.\n"
            "All clinging to this mortal shell dissolves without a scar—\n"
            "They gain release, says Saami, glad beneath a natural star."
        ),
        "explanation_hi": "'करे तिनखे सरबगति'—ईश्वर का दर्शन भक्त को केवल देखनहार नहीं, बल्कि उसी व्यापक सत्ता में एकाकार कर देता है।",
        "explanation_en": "True vision doesn't keep devotee and God separate—it widens the heart into all-pervading presence.",
    },
    {
        "uid": "saami_bhakti_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Bhakti (Alif)",
        "book_page": 10,
        "pdf_page": 519,
        "variants_note": "fn.1 cross-ref: 'ॾिसो म्हाॻु सफु ४६ भाॻो पहिरियों' (see Part 1 p.46 note on food/kheer/sagu)",
        "lines_dev": [
            "भगतन खों भगवंतु, पासी थीए कीनकी,",
            "खाए खिचड़ी, खीरु, सागु, कलां ऐं पत,",
            "सामी सभ में सारु, जिन ॼातो आतम ततु,",
            "रखे न मनि ममत, ॼाणी रूप सरूप जा।",
        ],
        "lines_roman": [
            "bhagatana khoṁ bhagavaṁtu, pāsī thīe kīnakī,",
            "khāe khicaṛī, khīru, sāgu, kalāṁ eṁ pata,",
            "sāmī sabha meṁ sāru, jina ñāto ātama tatu,",
            "rakhe na mani mamata, ñāṇī rūpa sarūpa jā.",
        ],
        "hi": [
            "भक्तों से भगवान कभी अलग नहीं होते;",
            "भले ही भक्त सादी खिचड़ी, खीर, साग, चने या पत्ते खाएँ।",
            "सामी कहते हैं, जिन्होंने सबके भीतर आत्म-तत्व रूप सार को पहचान लिया,",
            "वे रूप और स्वरूप को एक जानकर मन में कोई ममता नहीं रखते।",
        ],
        "en": [
            "God never parts sideways from true devotees;",
            "Whether they eat humble khichri, milk-rice, greens, chickpeas, or leaves.",
            "Those who recognized the Self's essence in all, says Saami,",
            "Keep zero clinging in the mind, knowing every form as the one Form.",
        ],
        "poetic_hi": (
            "भगतन से भगवंत कभी भी दूर होत नाहीं,\n"
            "खिचड़ी, खीर या साग-पत्ता खावें चाहे कहीं;\n"
            "सामी! जिन जाना आतम-तत्त सबका सार—\n"
            "ममता मिटा के देखें इक स्वरूप अपार।"
        ),
        "poetic_en": (
            "No distance parts the Lord from those who hold true love inside,\n"
            "On khichri, greens, or modest leaves they sit quite satisfied.\n"
            "Who knows the Self as core of all, says Saami, calm and free—\n"
            "Drops clinging and beholds one Form across diversity."
        ),
        "explanation_hi": "सादा भोजन (खिचड़ी-साग) या राजसी खीर—ईश्वर की समीपता भोजन या वेश पर नहीं, आत्म-तत्व के ज्ञान पर निर्भर है।",
        "explanation_en": "God cares nothing for fancy menus—plain khichri or greens suit a heart rooted in the Self.",
    },
    {
        "uid": "saami_bhakti_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Bhakti (Alif)",
        "book_page": 10,
        "pdf_page": 519,
        "variants_note": "Part 2 Bhakti (Alif) #30 finale! Closes Alif section before Bhakti (Be) p.520",
        "lines_dev": [
            "भगतन हथि भगवानु, कीअं वकामी वसि थियो,",
            "सामी चए सतगुरूअ, परची ॾेई परमानु,",
            "कियाऊं सिक सचीअ सां, तनु मनु धनु कुरबानु,",
            "पाए पदु निरबाणु, माहिजु थिया महराण में।",
        ],
        "lines_roman": [
            "bhagatana hathi bhagavānu, kīaṁ vakāmī vasi thiyo,",
            "sāmī cae satagurūa, paracī ɗeī paramānu,",
            "kiyāūṁ sika sacīa sāṁ, tanu manu dhanu kurabānu,",
            "pāe padu nirbāṇu, māhiju thiyā maharāṇa meṁ.",
        ],
        "hi": [
            "भगवान भक्तों के हाथों बिककर कैसे उनके वश में हो गए?",
            "सामी कहते हैं, सतगुरु ने प्रत्यक्ष प्रमाण देकर यह भेद खोला:",
            "उन्होंने सच्ची तड़प के साथ अपना तन, मन और धन क़ुरबान कर दिया—",
            "और निर्वाण-पद पाकर वे सागर (महराण) में समाकर स्वयं सागर हो गए!",
        ],
        "en": [
            "How did God become sold into the hands of devotees, bound by their love?",
            "The true Guru revealed the proof directly, says Saami:",
            "With genuine longing they sacrificed body, mind, and wealth—",
            "Winning release, they merged wholly into the boundless ocean (Mihran)!",
        ],
        "poetic_hi": (
            "भगवान कैसे बिक गए भक्तों के हाथों वश में?\n"
            "सतगुरु ने परतीति से यह भेद बताया सच में:\n"
            "सच्ची सिक संग कर दिया तन-मन-धन क़ुरबान—\n"
            "सामी पा निरबान पद, जा मिले बीच महराण।"
        ),
        "poetic_en": (
            "How did the Lord yield willingly to devotees' embrace?\n"
            "The Guru showed the living proof of that astonishing grace:\n"
            "With honest longing they gave up mind, body, purse, and pride—\n"
            "Won freedom, and dissolved inside the mighty Mihran tide!"
        ),
        "explanation_hi": "भक्ति (अलिफ़) का समापन: प्रेम से तन-मन-धन न्यौछावर करने पर भगवान स्वयं भक्त के वश में आ जाते हैं।",
        "explanation_en": "Closing Bhakti (Alif): total surrender wins the Divine over so completely that drop and ocean merge.",
    },
]
