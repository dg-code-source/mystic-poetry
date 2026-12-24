#!/usr/bin/env python3
"""Batch 5.7e: Gurmukh (Alif) #97-119 (san_0570.pdf pp.357-364, book pp.137-144).

23 crystal-clear slokas (#120 p.364 has faded ink in L2/L3, deferred for Phase
6.1 witness check). Highlights: Sage Agastya sipping ignorance dry (#98), Guru's
collyrium (#101), womb of rebirth (#103), no cave-fleeing needed (#110), rooftop
terrace (#117), and inner mirror across ten directions (#119).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_alif_097",
        "sloka_num": 97,
        "orig_sloka_num": 97,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 137,
        "pdf_page": 357,
        "variants_note": "clean high-res scan on san_0570.pdf p.357",
        "lines_dev": [
            "हरि जसु नित ॿुधनि, गुरमुख साध संगति में,",
            "नाना वाक विसाल जा, परुची पाण चवनि,",
            "ॿुधी ॿुधाई सभु जो, सामी कारजु कनि,",
            "सदा सम रहनि, इस्थिति आतम पद में।",
        ],
        "lines_roman": [
            "hari jasu nita ɓudhani, guramukha sādha saṁgati meṁ,",
            "nānā vāka visāla jā, parucī pāṇa cavani,",
            "ɓudhī ɓudhāī sabhu jo, sāmī kāraju kani,",
            "sadā sama rahani, isthiti ātama pada meṁ.",
        ],
        "hi": [
            "गुरमुख साधु-संगति में बैठकर रोज़ हरि का यश सुनते रहते हैं,",
            "और प्रसन्न होकर मिलन के अनेक दिव्य वचन स्वयं सुनाते हैं;",
            "सुनते और सुनाते हुए वे सबका कल्याणकारी काम साधते हैं, सामी कहते हैं,",
            "और सदा समभाव में रहकर आत्म-पद में स्थिर टिकते हैं!",
        ],
        "en": [
            "Gurmukhs listen daily to the Lord's praise inside saintly company,",
            "Gladly sharing varied verses of union themselves;",
            "Hearing and teaching, they lift everyone's work forward, says Saami—",
            "Dwelling even-minded and steadfast in the Self's calm state!",
        ],
        "poetic_hi": (
            "हरि-यश नित सुनते रहें, गुरमुख साधू-संग,\n"
            "मिलन-वाक्य नाना कहें, ख़ुश हो भरी उमंग;\n"
            "सुनते-सुनाते सबका काज, सामी दें सँवार—\n"
            "सदा समरस टिके रहें, आतम-पद आधार!"
        ),
        "poetic_en": (
            "Each day Gurmukhs hear the Lord's praise inside true company,\n"
            "Sharing glad verses of union warmly and openly.\n"
            "Listening and speaking, they carry everyone's good along—\n"
            "Even-eyed in the Self, says Saami, calm and strong."
        ),
        "explanation_hi": "हरि-यश सुनने-सुनाने से समदृष्टि गहरी होती है और समाज का भी कल्याण होता है।",
        "explanation_en": "Hearing and sharing praise inside good company deepens steadiness and helps all around.",
    },
    {
        "uid": "saami_gurmukh_alif_098",
        "sloka_num": 98,
        "orig_sloka_num": 98,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 137,
        "pdf_page": 357,
        "variants_note": "clean high-res scan on san_0570.pdf p.357; footnotes explain Rishi Agastya & achamana sip",
        "lines_dev": [
            "बाणीअ कमर ॿधाए, कंहिं की गिआनु गुरुअ जो,",
            "परुची प्रीति सचीअ सां, अंतर मुखि लिनु लाए,",
            "आगसति जान आचमन करी, अविद्या सिंधु सुकाए,",
            "रहें बोलीअ बाअ, त सहजी मिलनि सुपिरिनि।",
        ],
        "lines_roman": [
            "bāṇīa kamara ɓadhāe, kaṁhiṁ kī giyānu gurua jo,",
            "parucī prīti sacīa sāṁ, aṁtara mukhi linu lāe,",
            "āgasati jāna ācamana karī, avidiyā siṁdhu sukāe,",
            "raheṁ bolīa bāa, t sahajī milani supirini.",
        ],
        "hi": [
            "जिसने विवेक-वाणी की कमर कसकर सद्गुरु का सच्चा ज्ञान थाम लिया,",
            "और सच्चे प्रेम से संतुष्ट होकर अंतर्मुखी लगन लगा ली;",
            "जैसे ऋषि अगस्त्य ने एक आचमन में समुद्र सोख लिया था, वैसे ही अविद्या का सागर सुखा दो—",
            "और व्यर्थ बोल से परे मौन में रहो, तो सहज ही प्रियतम मिल जाते हैं!",
        ],
        "en": [
            "Girding resolve tightly around the Guru's wisdom-word,",
            "Turning love happily inward with steady honesty—",
            "Drink ignorance's ocean dry in one sip like Sage Agastya!",
            "Abiding calm beyond chatter, you meet the Beloved effortlessly!",
        ],
        "poetic_hi": (
            "कमर बाँध गुरु-ज्ञान की, वाणी पर रख ध्यान,\n"
            "सच्ची प्रीत अंतर्मुखी, जोड़ एक सम्मान;\n"
            "अगस्त्य-सा आचमन कर, अविद्या-सिंधु सुखा—\n"
            "बकवास छोड़ मौन रह, सहज मिलें पिया!"
        ),
        "poetic_en": (
            "Cinched tight around the Guru's word with steady inward aim,\n"
            "Fix honest love deep down inside without a noisy claim.\n"
            "Like Agastya sipping oceans dry, drain ignorance in one breath—\n"
            "Stay quiet past loud chatter and meet the Friend till death."
        ),
        "explanation_hi": "ऋषि अगस्त्य की तरह एक गहरी अंतर्मुखी डुबकी अविद्या के पूरे समुद्र को सुखा सकती है।",
        "explanation_en": "One focused inward sip—like Sage Agastya's—dries ignorance's whole ocean in an instant.",
    },
    {
        "uid": "saami_gurmukh_alif_099",
        "sloka_num": 99,
        "orig_sloka_num": 99,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 137,
        "pdf_page": 357,
        "variants_note": "clean high-res scan on san_0570.pdf p.357",
        "lines_dev": [
            "कियो जंहिं अहवालु, पांहिंजो सभु हरिजन सां,",
            "कढी सभु अंदर मूं, सामी ख़ाम ख़ियालु,",
            "नज़र मंझि निहालु, तंहिंखे गुर पूरी परुची कियो।",
        ],
        "lines_roman": [
            "kiyo jaṁhiṁ ahavālu, pāṁhiṁjo sabhu harijana sāṁ,",
            "kaḍhī sabhu aṁdara mūṁ, sāmī khāma khiyālu,",
            "nazara maṁjhi nihālu, taṁhiṁkhe gura pūrī parucī kiyo.",
        ],
        "hi": [
            "जिसने अपने दिल का पूरा हाल निश्छल होकर हरि-भक्तों के आगे खोल दिया,",
            "सामी कहते हैं, और भीतर के सारे कच्चे ख़याल बाहर निकाल फेंके—",
            "पूर्ण सद्गुरु ने एक ही कृपा-नज़र में प्रसन्न होकर उसे धन्य और निहाल कर दिया!",
        ],
        "en": [
            "Whoever laid his whole heart open honestly before God's servants,",
            "Sweeping every raw daydream out of the chest, says Saami—",
            "Saw the complete Guru smile with one glance and fulfill him!",
        ],
        "poetic_hi": (
            "अपना सारा हाल जिसने, हरिजन को दिया बताय,\n"
            "कच्चे ख़याल निकाल सामी, मन लिया स्वच्छ बनाय;\n"
            "एक नज़र में निहाल किया, पूरन सद्गुरु देव—\n"
            "सँवर गई बिगड़ी बात सब, मिटी भटकन-टेव!"
        ),
        "poetic_en": (
            "Pour your whole plain story honestly before God's gentle friends,\n"
            "Clearing out half-baked daydreams where steady calm begins.\n"
            "One single smile from a complete Guru lifts you up right there—\n"
            "Fulfilled completely, says Saami, light as morning air."
        ),
        "explanation_hi": "सच्चे संतों के आगे निष्कपट हृदय खोलने मात्र से गुरु-कृपा सहज फलती है।",
        "explanation_en": "Opening an honest heart before sincere devotees invites immediate fulfilling grace.",
    },
    {
        "uid": "saami_gurmukh_alif_100",
        "sloka_num": 100,
        "orig_sloka_num": 100,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 138,
        "pdf_page": 358,
        "variants_note": "clean high-res scan on san_0570.pdf p.358; footnotes gloss dvait/advait/heeta",
        "lines_dev": [
            "द्वैत मंझि अद्वैत, संत लकाइनि सभ खे,",
            "कोड़नि में को हिकड़ो, समुझे सिक सचेत,",
            "कियो जंहिं कलिपत रे, हरि भगतनि सां हेत,",
            "जाणी अलिप नित, सामी मानुख देह खे।",
        ],
        "lines_roman": [
            "dvaita maṁjhi advaita, saṁta lakāini sabha khe,",
            "koṛani meṁ ko hikaṛo, samujhe sika saceta,",
            "kiyo jaṁhiṁ kalipata re, hari bhagatani sāṁ heta,",
            "jāṇī alipa nita, sāmī mānukha deha khe.",
        ],
        "hi": [
            "संत सबको दो-पन के भीतर ही एक अद्वैत का दर्शन कराते हैं,",
            "पर करोड़ों में कोई एक ही सचेत और प्रेमी साधक इसे समझ पाता है;",
            "जिसने बिना किसी स्वार्थ-कल्पना के हरि-भक्तों से सच्चा प्रेम किया—",
            "सामी कहते हैं, उसने इस मनुष्य-देह के भीतर भी नित्य निर्लेप आत्मा को जान लिया!",
        ],
        "en": [
            "Saints point out oneness right inside the swirl of two;",
            "Yet one alert, longing seeker in ten million catches it;",
            "Loving God's devotees with zero hidden agenda—",
            "He knows the eternal stainless Self inside this human frame, says Saami!",
        ],
        "poetic_hi": (
            "द्वैत के बीच अद्वैत को, संत दिखाएँ साफ़,\n"
            "करोड़ों में को एक बूझे, सचेत प्रेम निष्पाप;\n"
            "बिन कल्पना हरि-भक्तों से, जिसने जोड़ा हेत—\n"
            "मनुष्य-देह में सामी जाना, नित्य निर्लेप चेत!"
        ),
        "poetic_en": (
            "Saints show plain oneness shining right inside this twofold scene;\n"
            "One alert heart in ten million spots what their gestures mean.\n"
            "Loving God's friends with zero angle, honest through and through—\n"
            "Even in human clay, says Saami, stainless Being gleams true."
        ),
        "explanation_hi": "द्वैत से भागने की नहीं, बल्कि उसी के बीच नित्य निर्लेप अद्वैत देखने की कला संत सिखाते हैं।",
        "explanation_en": "Saints teach seeing spotless oneness right inside duality, not fleeing human life.",
    },
    {
        "uid": "saami_gurmukh_alif_101",
        "sloka_num": 101,
        "orig_sloka_num": 101,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 138,
        "pdf_page": 358,
        "variants_note": "clean high-res scan on san_0570.pdf p.358; footnotes gloss anjanu=surmo, manani=ego-imagination",
        "lines_dev": [
            "सरगुणु में निरगुणु, विरलो को गुरमुखु लखे,",
            "सामी जंहिंखे सतिगुरुअ, गियान अंजनु,",
            "कढी मैलु मननि, सुधो रहे सियार में।",
        ],
        "lines_roman": [
            "saraguṇu meṁ niraguṇu, viralo ko guramukhu lakhe,",
            "sāmī jaṁhiṁkhe satigurua, giyāna aṁjanu,",
            "kaḍhī mailu manani, sudho rahe siyāra meṁ.",
        ],
        "hi": [
            "साकार सृष्टि के भीतर निराकार को कोई विरला गुरमुख ही देख पाता है—",
            "सामी कहते हैं, वही जिसकी आँखों में सद्गुरु ने ज्ञान का अंजन (सुरमा) लगा दिया,",
            "और जिसने 'मेरा-मैं' का मैल निकालकर होश में सीधा जीवन जिया!",
        ],
        "en": [
            "Only a rare Gurmukh spots the Formless inside every formed thing—",
            "The one whose eyes the true Guru lined with wisdom's kohl, says Saami—",
            "Scrubbing self-centered soot away to walk upright and awake!",
        ],
        "poetic_hi": (
            "सगुण बीच जो निर्गुण लखे, विरला गुरमुख कोई,\n"
            "सामी जिसकी आँख में, सद्गुरु-अंजन होई;\n"
            "मैल अहं का काटकर, रहे होश में सीधा—\n"
            "मिटे धुँधलका आँख का, दिखे सत्य असीधा!"
        ),
        "poetic_en": (
            "Rare is the eye that sees the Formless wearing everyday shape,\n"
            "Lined with the Guru's soothing kohl so shadows can't escape.\n"
            "Washing self-importance clean to stand awake and straight—\n"
            "Clear vision wakes, says Saami, calm inside the gate."
        ),
        "explanation_hi": "सद्गुरु के ज्ञान-अंजन से आँखें खुलते ही सगुण संसार के भीतर निर्गुण स्पष्ट दिखने लगता है।",
        "explanation_en": "Wisdom's kohl clears ego's film so the Formless shows plainly inside every form.",
    },
    {
        "uid": "saami_gurmukh_alif_102",
        "sloka_num": 102,
        "orig_sloka_num": 102,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 138,
        "pdf_page": 358,
        "variants_note": "clean high-res scan on san_0570.pdf p.358",
        "lines_dev": [
            "सभेई हैरान, ॾिठा माया मोह में,",
            "विरलो को गुरमुखु रहे, सम सीतलु निरबानु,",
            "जंहिंखे आतम गियानु, सामी ॾिनो सतिगुरुअ।",
        ],
        "lines_roman": [
            "sabheī hairāna, ɗiṭhā māyā moha meṁ,",
            "viralo ko guramukhu rahe, sama sītalu nirabānu,",
            "jaṁhiṁkhe ātama giyānu, sāmī ɗino satigurua.",
        ],
        "hi": [
            "माया के मोह में फँसकर सभी लोग हैरान-परेशान ही दिखे,",
            "कोई विरला गुरमुख ही सदा समदर्शी, शीतल और निष्कलंक रहता है—",
            "जिसे, सामी कहते हैं, सद्गुरु ने आत्म-ज्ञान का दान दे दिया है!",
        ],
        "en": [
            "Nearly everyone appears bewildered inside maya's clinging spell;",
            "Only a rare Gurmukh abides balanced, cool, and spotless—",
            "Gifted Self-knowledge straight from a true Guru, says Saami!",
        ],
        "poetic_hi": (
            "सब हैरान परेशान दिखे, माया-मोह की धूल,\n"
            "विरला गुरमुख शीतल रहे, सम-निर्वाण अनुकूल;\n"
            "आतम-ज्ञान दिया सामी, जिसे सद्गुरु देव—\n"
            "सदा शांत निष्कंप रहे, अटल प्रेम की टेव!"
        ),
        "poetic_en": (
            "The crowd looks dizzy and perplexed inside attachment's storm;\n"
            "One rare Gurmukh keeps even poise, unbothered, cool, and warm.\n"
            "Given clear knowledge of the Self from the Guru's steady hand—\n"
            "He stays untouched, says Saami, serene across the land."
        ),
        "explanation_hi": "जहाँ दुनिया मोह में व्याकुल है, वहीं आत्म-ज्ञानी गुरमुख समभाव और शीतलता से टिका रहता है।",
        "explanation_en": "Amid widespread bewilderment, Self-knowledge keeps one balanced, cool, and unstained.",
    },
    {
        "uid": "saami_gurmukh_alif_103",
        "sloka_num": 103,
        "orig_sloka_num": 103,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 139,
        "pdf_page": 359,
        "variants_note": "clean high-res scan on san_0570.pdf p.359; footnote 1 explains gara=womb/cave of rebirth",
        "lines_dev": [
            "जेको दासु थियो, संतनि जो विसाह सां,",
            "संसो तंहिंजी जीअ मूं, सामी सभु वियो,",
            "मोटी कीन पियो, गरभ जूनि जी गारा में।",
        ],
        "lines_roman": [
            "jeko dāsu thiyo, saṁtani jo visāha sāṁ,",
            "saṁso taṁhiṁjī jīa mūṁ, sāmī sabhu viyo,",
            "moṭī kīna piyo, garabha jūni jī gārā meṁ.",
        ],
        "hi": [
            "जो भी सच्चे विश्वास से संतों का विनम्र दास बन गया,",
            "सामी कहते हैं, उसके हृदय से सारा संशय हमेशा के लिए चला गया,",
            "और फिर कभी वह लौटकर गर्भ-योनि की अँधेरी गुफ़ा में नहीं गिरा!",
        ],
        "en": [
            "Whoever became a humble servant of saints in firm trust,",
            "Watched every doubt exit the heart completely, says Saami—",
            "Never tumbling back into the dark cave of birth and womb again!",
        ],
        "poetic_hi": (
            "संतों का जो दास हुआ, रख मन में विश्वास,\n"
            "मिटा संशय भीतर से, सामी हुई प्रकाश;\n"
            "फिर न लौटा गर्भ-गुफ़ा, जूनि के अंधकार—\n"
            "जन्म-मरण के चक्र से, सहजी उतरा पार!"
        ),
        "poetic_en": (
            "Become a humble friend to saints in steady, quiet trust,\n"
            "And watch each nagging doubt blow off like wind-swept summer dust.\n"
            "You never loop back down again to the womb's dark earthen cave—\n"
            "Free of the turning wheel, says Saami, calm past birth and grave."
        ),
        "explanation_hi": "संत-सेवा और अडिग श्रद्धा संशय काटकर आवागमन के चक्र से सदा के लिए मुक्त कर देती है।",
        "explanation_en": "Trusting service beside saints ends doubt and breaks the dark loop of repeated birth.",
    },
    {
        "uid": "saami_gurmukh_alif_104",
        "sloka_num": 104,
        "orig_sloka_num": 104,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 139,
        "pdf_page": 359,
        "variants_note": "clean high-res scan on san_0570.pdf p.359",
        "lines_dev": [
            "जेको ॻाल्हि मञे, संतनि सापुरसनि जी,",
            "सो पांहिंजी अखिनि पाणही, ॾिसी भोल भञे,",
            "लंघे पारि वञे, सहजी अविद्या सिंधु कों।",
        ],
        "lines_roman": [
            "jeko g̱ālhi mañe, saṁtani sāpurusani jī,",
            "so pāṁhiṁjī akhini pāṇahī, ɗisī bhola bhañe,",
            "laṁghe pāri vañe, sahajī avidiyā siṁdhu koṁ.",
        ],
        "hi": [
            "जो कोई संतों और महापुरुषों की सच्ची सीख मान लेता है,",
            "वह अपनी ही आँखों से प्रत्यक्ष देखकर सारे भ्रम और भूलें तोड़ देता है,",
            "और सहज ही अविद्या के विशाल समुद्र को पार कर उस पार पहुँच जाता है!",
        ],
        "en": [
            "Whoever takes the plain counsel of noble saints to heart,",
            "Sees directly with his own eyes and smashes every old mistake—",
            "Sailing effortlessly past ignorance's entire ocean!",
        ],
        "poetic_hi": (
            "संतों-सापुरुषों की बात, माने जो धर ध्यान,\n"
            "अपनी आँखों देखके, तोड़े भूल-अज्ञान;\n"
            "सहज लाँघकर चल पड़े, अविद्या-सिंधु के पार—\n"
            "निर्भय तट पर जा लगे, मिटे भटकन-भार!"
        ),
        "poetic_en": (
            "Take honest words from noble saints cleanly inside your mind,\n"
            "See with your own clear eyes and crack old errors left behind.\n"
            "Without a storm you sail straight past ignorance's wide sea—\n"
            "Stepping out on solid shore, light, clear, and free."
        ),
        "explanation_hi": "संत-वचन आँख मूंदकर मानने नहीं, अपनी ही आँखों से देखकर भ्रम तोड़ने के लिए होते हैं।",
        "explanation_en": "Saintly counsel invites direct sight with your own eyes, shattering error effortlessly.",
    },
    {
        "uid": "saami_gurmukh_alif_105",
        "sloka_num": 105,
        "orig_sloka_num": 105,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 139,
        "pdf_page": 359,
        "variants_note": "clean high-res scan on san_0570.pdf p.359; footnote 2 notes variant wali dinaini",
        "lines_dev": [
            "जेकी संत चियो, सो सेवक रखियो सिर ते,",
            "वरी ॾिनाउ कीनकी, तन जो करमु कियो,",
            "छॾी नाह थियो, सामी सुपिरिनि सां।",
        ],
        "lines_roman": [
            "jekī saṁta ciyo, so sevaka rakhiyo sira te,",
            "varī ɗināu kīnaki, tana jo karamu kiyo,",
            "chaɗī nāha thiyo, sāmī supirini sāṁ.",
        ],
        "hi": [
            "संतों ने जो भी कहा, सच्चे सेवक ने उसे सादर सिर-माथे पर धारण किया,",
            "तन से निष्काम कर्म करते हुए भी उसने कोई अभिमान-दावा वापस न रखा—",
            "और 'मैं-पन' छोड़कर, सामी कहते हैं, वह अपने प्रियतम से एक हो गया!",
        ],
        "en": [
            "Every word the saints uttered, the faithful servant bowed to honor;",
            "Doing body's work without reclaiming credit for himself—",
            "Dropping 'I', he stood united with the Beloved, says Saami!",
        ],
        "poetic_hi": (
            "संतों ने जो कुछ कहा, सेवक धरा सिर-माथ,\n"
            "तन का कर्म निभाया पर, रखा न कोई दाव;\n"
            "छोड़ अहं का नाम-निशान, सामी हुआ निहाल—\n"
            "प्रियतम संग एक हुआ, मिटा सभी जंजाल!"
        ),
        "poetic_en": (
            "Whatever saints advised, the humble servant bowed to keep,\n"
            "Carrying out plain daily work without a boast to reap.\n"
            "Dropping 'I' cleanly aside, says Saami, calm and free—\n"
            "He stepped directly inside love with the Beloved eternally."
        ),
        "explanation_hi": "आज्ञा-पालन, निष्काम कर्म और 'मैं' का त्याग साधक को सीधे प्रियतम से एक कर देता है।",
        "explanation_en": "Honor, selfless work, and dropping 'I' fold the servant directly into the Beloved.",
    },
    {
        "uid": "saami_gurmukh_alif_106",
        "sloka_num": 106,
        "orig_sloka_num": 106,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 140,
        "pdf_page": 360,
        "variants_note": "clean high-res scan on san_0570.pdf p.360; footnote 1 glosses ghata=every body",
        "lines_dev": [
            "जेको सिरु रखी, लाए प्रीत गुरुअ जी,",
            "सो सहजी सिक सचीअ सां, अलिप रसु चखी,",
            "घट घट मंझि लखी, सामी सार सरूप खे।",
        ],
        "lines_roman": [
            "jeko siru rakhī, lāe prīta gurua jī,",
            "so sahajī sika sacīa sāṁ, alipa rasu cakhī,",
            "ghaṭa ghaṭa maṁjhi lakhī, sāmī sāra sarūpa khe.",
        ],
        "hi": [
            "जो कोई अपना सिर-अहंकार नत करके सद्गुरु से सच्ची प्रीति जोड़ लेता है,",
            "वह सहज ही सच्ची तड़प के साथ निर्लेप आनंद का रस चखता है—",
            "और, सामी कहते हैं, हर घट के भीतर उसी सार-स्वरूप को देख लेता है!",
        ],
        "en": [
            "Whoever bows his head low and fastens love to the Guru,",
            "Tastes the spotless nectar effortlessly through honest longing—",
            "Spotting the Essential Form inside every single body, says Saami!",
        ],
        "poetic_hi": (
            "सिर झुकाकर प्रीति जिसने, जोड़ी सद्गुरु पास,\n"
            "सच्ची सिक से चख लिया, अलिप रसमय स्वास;\n"
            "घट-घट के भीतर लखा, सामी सार-सरूप—\n"
            "सबका मूल एक ही है, निर्मल ज्योति अनूप!"
        ),
        "poetic_en": (
            "Set your head low before the Guru and fasten love inside,\n"
            "Drinking spotless nectar straight where honest longings glide.\n"
            "Spotting the Essential Form in every chest and face—\n"
            "One single glow fills all, says Saami, brimming full of grace."
        ),
        "explanation_hi": "विनम्र प्रेम से निर्लेप रस मिलता है और हर शरीर के भीतर वही एक सार-स्वरूप दिखाई पड़ता है।",
        "explanation_en": "Humble love yields spotless sweetness and reveals one Essence in every living chest.",
    },
    {
        "uid": "saami_gurmukh_alif_107",
        "sloka_num": 107,
        "orig_sloka_num": 107,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 140,
        "pdf_page": 360,
        "variants_note": "clean high-res scan on san_0570.pdf p.360; footnote 2 notes alchemy/perfume sense",
        "lines_dev": [
            "जेको समेटी, पसरियो आणे घर में,",
            "सो सहजी सुपिरिनि खे, पिरंगीअ जान पीती,",
            "सुखी थी लेटी, सामी सुखपति सेज ते।",
        ],
        "lines_roman": [
            "jeko sameṭī, pasariyo āṇe ghara meṁ,",
            "so sahajī supirini khe, piraṁgīa jāna pītī,",
            "sukhī thī leṭī, sāmī sukhapati seja te.",
        ],
        "hi": [
            "जो कोई बिखरे मन को समेटकर अपने ही घर-भीतर वापस ले आता है,",
            "वह सहज ही प्रियतम को कीमियागर के अमृत की तरह घूँट-घूँट पी लेता है—",
            "और, सामी कहते हैं, आनंद-स्वामी की सेज पर सुख से विश्राम कर लेट जाता है!",
        ],
        "en": [
            "Whoever gathers scattered roaming back indoors to rest at home,",
            "Drinks the Beloved effortlessly like an alchemist's rare elixir—",
            "Stretching out utterly happy on the Lord of Joy's bed, says Saami!",
        ],
        "poetic_hi": (
            "फैला मन समेटकर, जो ले आए घर माँहि,\n"
            "प्रियतम अमृत घूँट पी, सहज रसायन छाँहि;\n"
            "सुखी होकर लेट जाए, सुखपति-सेज सुजान—\n"
            "सामी अटल विश्राम है, छूटा भटकन-मान!"
        ),
        "poetic_en": (
            "Call scattered roaming gently home inside one quiet wall,\n"
            "And sip the Friend like alchemy—no effort left at all.\n"
            "Stretched out happy on joy's bed, says Saami, light and bright—\n"
            "Every noisy scramble drops behind you in the night."
        ),
        "explanation_hi": "बिखरी वृत्तियों को घर-भीतर समेटना ही प्रियतम का अमृत पीना और सच्चा विश्राम है।",
        "explanation_en": "Gathering scattered thoughts home is drinking the elixir and resting easy in joy.",
    },
    {
        "uid": "saami_gurmukh_alif_108",
        "sloka_num": 108,
        "orig_sloka_num": 108,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 140,
        "pdf_page": 360,
        "variants_note": "clean high-res scan on san_0570.pdf p.360; footnote 3 glosses nawaja=kripa kai",
        "lines_dev": [
            "जेके नवाजा, सामी पूरे सतिगुरुअ,",
            "दुख सुख लाभ अलाभ कों, थिया अलिथी आजा,",
            "रहनि पांहिंजे हाल में, तमअ रे ताजा,",
            "राजनि जा राजा, काण न कनि कंहिंजी।",
        ],
        "lines_roman": [
            "jeke navājā, sāmī pūre satigurua,",
            "dukha sukha lābha alābha koṁ, thiyā alithī ājā,",
            "rahani pāṁhiṁje hāla meṁ, tamaa re tājā,",
            "rājani jā rājā, kāṇa n kani kaṁhiṁjī.",
        ],
        "hi": [
            "सामी कहते हैं, जिन पर परिपूर्ण सद्गुरु ने अपनी कृपा बरसाई,",
            "वे दुख-सुख और लाभ-हानि से निर्लेप होकर बिल्कुल मुक्त हो गए;",
            "लोभ से अछूते होकर वे अपने सहज हाल में सदा तरोताज़ा रहते हैं—",
            "राजाओं के भी सच्चे राजा बनकर वे किसी के मोहताज या अधीन नहीं रहते!",
        ],
        "en": [
            "Those blessed by a complete true Guru's grace, says Saami,",
            "Walk unstained and free past pain, pleasure, profit, and loss;",
            "Fresh and spotless without greed inside their own plain state—",
            "Kings of kings, they owe not one bow of fear to anyone!",
        ],
        "poetic_hi": (
            "जिनको सामी कृपा की, पूरन सद्गुरु देव,\n"
            "दुख-सुख लाभ-अलाभ से, मुक्त हुए निर्लेप;\n"
            "लोभ बिना ताज़ा रहें, अपने हाल के राज—\n"
            "राजाओं के भी राजा वे, किसी के न मोहताज!"
        ),
        "poetic_en": (
            "Those favored by a complete Guru's smile walk unchained past loss,\n"
            "Unmoved by pain or profit, free of greed's demanding boss.\n"
            "Fresh inside their own calm state without a single owe—\n"
            "Kings above kings, says Saami, fearing no earthly blow."
        ),
        "explanation_hi": "गुरु-कृपा लाभ-हानि और लोभ से मुक्त कर मनुष्य को किसी का मोहताज नहीं रहने देती।",
        "explanation_en": "Guru-grace lifts one above profit, loss, and greed into fearless sovereignty.",
    },
    {
        "uid": "saami_gurmukh_alif_109",
        "sloka_num": 109,
        "orig_sloka_num": 109,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 141,
        "pdf_page": 361,
        "variants_note": "clean high-res scan on san_0570.pdf p.361; footnotes gloss gal=katha, mahil=merged",
        "lines_dev": [
            "जेकी चियो गुरनि, सा वेदनि साख ॾिनी,",
            "दाना दीवाना संत जन, बी ॻाल्हि का न चवनि,",
            "मतु सभिनी जो हिकड़ो, जे अलिप देस रहनि,",
            "सामी समुझो जिनि, सी माहिल थिया मिहराण में।",
        ],
        "lines_roman": [
            "jekī ciyo gurani, sā vedani sākha ɗinī,",
            "dānā dīvānā saṁta jana, bī g̱ālhi kā n cavani,",
            "matu sabhinī jo hikaṛo, je alipa desa rahani,",
            "sāmī samujho jini, sī māhila thiyā mihrāṇa meṁ.",
        ],
        "hi": [
            "जो सच्ची बात सद्गुरुओं ने कही, उसी पर वेदों ने भी गवाही दी है,",
            "बुद्धिमान और प्रेम-मत्त संत जन कभी कोई दूसरी उलझी बात नहीं कहते;",
            "निर्लेप देश के सभी निवासियों का एक ही मत और सिद्धांत होता है—",
            "और, सामी कहते हैं, जिन्होंने इसे समझ लिया वे मिहराण-महासागर में लीन हो गए!",
        ],
        "en": [
            "What the Gurus spoke, the Vedas signed off in witness too;",
            "Wise, love-drunk saints never peddle any second message;",
            "All dwellers of the Stainless Land hold one single teaching—",
            "Those who grasped it plunged home into the Mihran sea, says Saami!",
        ],
        "poetic_hi": (
            "जो कहा गुरुओं ने वही, वेदों ने दी साख,\n"
            "दाना-दीवाने संत जन, कहें न दूजी बात;\n"
            "निर्लेप देश के वासियों का, एक ही मत-ज्ञान—\n"
            "बूझ लिया जिसने सामी, समा गया मिहराण!"
        ),
        "poetic_en": (
            "The Vedas backed the very truth the steady Gurus taught;\n"
            "Wise, love-drunk saints repeat no second contradictory thought.\n"
            "Dwellers of the Stainless Land share just one single key—\n"
            "Whoever reads it, says Saami, dives into the Mihran sea."
        ),
        "explanation_hi": "सभी सच्चे गुरुओं, संतों और शास्त्रों का निचोड़ एक ही है—उसे समझते ही सागर-विलय हो जाता है।",
        "explanation_en": "Every authentic sage and scripture shares one message, leading straight into the vast ocean.",
    },
    {
        "uid": "saami_gurmukh_alif_110",
        "sloka_num": 110,
        "orig_sloka_num": 110,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 141,
        "pdf_page": 361,
        "variants_note": "clean high-res scan on san_0570.pdf p.361; footnotes gloss wiraktu=tyagi, sapati=sachai",
        "lines_dev": [
            "जाॻी बिना जगतु, पली कीन भरम जो,",
            "लोड़े बन गुफ़ा में, वेही थी विरक्तु,",
            "इअं चवनि ता संत जन, सामी करे सपति,",
            "मन मूं कढु ममत, त सुतह सम सीतलु थिईं।",
        ],
        "lines_roman": [
            "jāg̱ī binā jagatu, palī kīna bharama jo,",
            "loṛe bana gufā meṁ, vehī thī viraktu,",
            "iaṁ cavani tā saṁta jana, sāmī kare sapati,",
            "mana mūṁ kaḍhu mamata, t sutaha sama sītalu thiīṁ.",
        ],
        "hi": [
            "सच्चे जागरण के बिना संसार का कोई भ्रम पीछा नहीं छोड़ता,",
            "चाहे कोई त्यागी बनकर जंगलों और गुफ़ाओं में ही जाकर क्यों न बैठ जाए;",
            "सामी कहते हैं, सच्चे संत-जन पूरी निश्चयात्मकता से यही कहते हैं—",
            "अपने मन से ममता निकाल दो, तो तुम सहज ही समदर्शी और शीतल हो जाओगे!",
        ],
        "en": [
            "Without waking up, no illusion leaves you alone—",
            "Even if you wander off as a hermit to sit in forest caves!",
            "True saints affirm this straight and plain, says Saami:",
            "Pull clinging out of your mind and grow cool and even right where you are!",
        ],
        "poetic_hi": (
            "बिन जागे जग-भ्रम कभी, पीछा छोड़े नाहिं,\n"
            "चाहे त्यागी बन बैठो, बन-गुफ़ा के माँहि;\n"
            "संत कहें निश्चय यही, सामी सुनो पुकार—\n"
            "मन से ममता काट दो, शीतल हो इस पार!"
        ),
        "poetic_en": (
            "Without waking, chasing fog tags right behind your heels,\n"
            "Even if you hide in mountain caves for monk-like meals.\n"
            "True saints keep swearing this plain line, says Saami, verified:\n"
            "Evict clinging from the mind and cool down deep inside!"
        ),
        "explanation_hi": "जंगल-गुफ़ा में बैठने से भ्रम नहीं कटता; मन से ममता निकलते ही यहीं शीतलता आ जाती है।",
        "explanation_en": "Forest caves fix nothing by themselves; removing clinging cools the mind right here.",
    },
    {
        "uid": "saami_gurmukh_alif_111",
        "sloka_num": 111,
        "orig_sloka_num": 111,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 141,
        "pdf_page": 361,
        "variants_note": "clean high-res scan on san_0570.pdf p.361; footnote 5 glosses gulami=freedom",
        "lines_dev": [
            "जाॻियो जगियासी, कोड़नि में को हिकड़ो,",
            "जंहिं जीअंदी कटी जम सां, किली ग़ुलामी,",
            "वञी थियो वासी, सामी पद अवाच जो।",
        ],
        "lines_roman": [
            "jāg̱iyo jagiyāsī, koṛani meṁ ko hikaṛo,",
            "jaṁhiṁ jīaṁdī kaṭī jama sāṁ, kilī g̱ulāmī,",
            "vañī thiyo vāsī, sāmī pada avāca jo.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही सच्चा जिज्ञासु पूरी तरह जाग पाता है,",
            "जिसने जीते-जी ही मृत्यु की ग़ुलामी की जंजीर काट डाली—",
            "और, सामी कहते हैं, अनिर्वचनीय परम पद का स्थायी निवासी बन गया!",
        ],
        "en": [
            "Just one earnest seeker in ten million actually wakes up,",
            "Snapping slavery to Death cleanly while still breathing—",
            "Moving in as a steady resident of the wordless state, says Saami!",
        ],
        "poetic_hi": (
            "जागा कोई जिज्ञासु एक, करोड़ों में आज,\n"
            "जीते-जी काटी ग़ुलामी, मिटा जम का राज;\n"
            "सामी बना निवासी जा, उस अवाच पद-धाम—\n"
            "जहाँ न डर न बंधना, सदा अखंड विराम!"
        ),
        "poetic_en": (
            "One seeker in ten million jolts awake before the bell,\n"
            "Cutting slavery to Death while breathing sound and well.\n"
            "He moves in permanent and free, says Saami, past all tongue—\n"
            "Inside the wordless quiet realm where no alarm is rung."
        ),
        "explanation_hi": "मृत्यु के भय की ग़ुलामी जीते-जी कट जाती है जब साधक वाणी से परे के पद में बस जाता है।",
        "explanation_en": "Real waking breaks Death's bondage early and settles you home beyond speech.",
    },
    {
        "uid": "saami_gurmukh_alif_112",
        "sloka_num": 112,
        "orig_sloka_num": 112,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 142,
        "pdf_page": 362,
        "variants_note": "clean high-res scan on san_0570.pdf p.362",
        "lines_dev": [
            "जाॻियो जगियासी, कोड़नि में को हिकड़ो,",
            "कटी जंहिं जहान सां, जीअंदी ग़ुलामी,",
            "वञी थियो वासी, सामी देस अगम जो।",
        ],
        "lines_roman": [
            "jāg̱iyo jagiyāsī, koṛani meṁ ko hikaṛo,",
            "kaṭī jaṁhiṁ jahāna sāṁ, jīaṁdī g̱ulāmī,",
            "vañī thiyo vāsī, sāmī desa agama jo.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही सच्चा जिज्ञासु जाग उठता है,",
            "जिसने जीते-जी ही संसार की परतंत्रता और ग़ुलामी काट फेंकी—",
            "और, सामी कहते हैं, उस अगम और असीम देश का निवासी बन गया!",
        ],
        "en": [
            "Just one earnest seeker in ten million wakes fully,",
            "Slicing worldly servitude clean away while alive—",
            "Taking up residence in the boundless Land, says Saami!",
        ],
        "poetic_hi": (
            "करोड़ों में कोई एक ही, जिज्ञासु जागा आज,\n"
            "जीते-जी तोड़ी ग़ुलामी, छोड़ा जग-मिजाज;\n"
            "सामी जा निवासी बना, अगम असीम के देश—\n"
            "मुक्त पवन बहती जहाँ, अटल सुख-संदेश!"
        ),
        "poetic_en": (
            "One seeker in ten million actually wakes clear and free,\n"
            "Slicing ties of servitude to worldly tyranny.\n"
            "Claiming residence straight inside the Boundless Land, says Saami—\n"
            "Where open skies stay luminous forever, vast and calm."
        ),
        "explanation_hi": "#111 का यह जोड़ीदार श्लोक संसार की ग़ुलामी काटने को अगम देश की नागरिकता बताता है।",
        "explanation_en": "Paired with #111: ending worldly bondage while alive opens citizenship in the boundless Land.",
    },
    {
        "uid": "saami_gurmukh_alif_113",
        "sloka_num": 113,
        "orig_sloka_num": 113,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 142,
        "pdf_page": 362,
        "variants_note": "clean high-res scan on san_0570.pdf p.362; right edge of line 3 slightly faint",
        "lines_dev": [
            "जुगति सां हले, गुरमुखु सम संसार में,",
            "ॿधाइनि गुर गियाति सां, आतम धनु पले,",
            "कंहिंखे कीन सले, सामी सुखु पिरिनि जो।",
        ],
        "lines_roman": [
            "jugati sāṁ hale, guramukhu sama saṁsāra meṁ,",
            "ɓadhāini gura giyāti sāṁ, ātama dhanu pale,",
            "kaṁhiṁkhe kīna sale, sāmī sukhu pirini jo.",
        ],
        "hi": [
            "सच्चा गुरमुख संसार में समभाव और कौशल (युक्ति) से चलता है,",
            "गुरु-ज्ञान के सहारे उसने अमूल्य आत्म-धन अपने पल्ले में बाँध रखा है—",
            "और, सामी कहते हैं, वह प्रियतम के उस भीतरी सुख का किसी से ढिंढोरा नहीं पीटता!",
        ],
        "en": [
            "The Gurmukh moves evenly and skillfully through everyday life,",
            "Tying the Self's wealth safe in his hem through Guru-wisdom—",
            "Never announcing the Beloved's quiet joy aloud, says Saami!",
        ],
        "poetic_hi": (
            "युक्ति-समता से चले, गुरमुख जग के बीच,\n"
            "गुर-ज्ञान से बाँध लिया, आतम-धन सब खींच;\n"
            "किसी से न बखाने वह, सामी प्रियतम-सुख—\n"
            "गुप्त ख़ज़ाना दिल रखे, निर्मल शांत मुख!"
        ),
        "poetic_en": (
            "With smooth good sense the Gurmukh moves across the daily square,\n"
            "Self-wealth knotted in his hem by Guru-wisdom there.\n"
            "He never airs the Beloved's joy out on a megaphone—\n"
            "Quiet treasure stays indoors, says Saami, calm and known."
        ),
        "explanation_hi": "सच्चा धन पल्ले में सँभालकर भी गुरमुख उसका शोर नहीं मचाता—यही परिपक्वता है।",
        "explanation_en": "Real maturity carries inner wealth safely within without boasting in the street.",
    },
    {
        "uid": "saami_gurmukh_alif_114",
        "sloka_num": 114,
        "orig_sloka_num": 114,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 142,
        "pdf_page": 362,
        "variants_note": "clean high-res scan on san_0570.pdf p.362",
        "lines_dev": [
            "जानीअ सां जोड़े, अऊं तनिनि जी गोलड़ी,",
            "जगति ॾेई बिए खे, मिथिया कों मोड़े,",
            "चकीअ सां चोड़े, अविद्या गंढि अंदर जी।",
        ],
        "lines_roman": [
            "jānīa sāṁ joṛe, aūṁ tanini jī golaṛī,",
            "jagati ɗeī bie khe, mithiyā koṁ moṛe,",
            "cakīa sāṁ coṛe, avidiyā gaṁḍhi aṁdara jī.",
        ],
        "hi": [
            "जो संत जीव को प्रियतम से जोड़ देते हैं, मैं उन संतों की विनम्र दासी हूँ—",
            "वे जगत की ओर से दूसरी मिथ्या आस हटाकर मन को भीतर मोड़ते हैं,",
            "और साधना की चक्की से पीसकर भीतर की अविद्या-गाँठ तोड़ देते हैं!",
        ],
        "en": [
            "I am the humble maidservant of those who link souls with the Beloved!",
            "Turning away from secondhand falsehood in the world,",
            "They crush ignorance's hard inner knot clean open!",
        ],
        "poetic_hi": (
            "जानी से जो जोड़ दें, मैं हूँ उनकी दास,\n"
            "झूठे जग से मोड़ मन, जगा दें निज आस;\n"
            "अविद्या की कठोर गाँठ, चक्की-सम दें तोड़—\n"
            "भीतर निर्मल कर दें वे, सारे उलझे जोड़!"
        ),
        "poetic_en": (
            "I stand the humblest servant of those linking heart to Friend,\n"
            "Turning false distraction back where truth begins to mend.\n"
            "Grinding like a steady mill, they crack ignorance's knot—\n"
            "Clearing tangled darkness from each tight forgotten spot."
        ),
        "explanation_hi": "संतों के प्रति विनम्रता इसलिए कि वे मिथ्या से मोड़कर अविद्या की सबसे सख्त गाँठ तोड़ देते हैं।",
        "explanation_en": "Humility toward true guides springs from how cleanly they break ignorance's tight knot.",
    },
    {
        "uid": "saami_gurmukh_alif_115",
        "sloka_num": 115,
        "orig_sloka_num": 115,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 143,
        "pdf_page": 363,
        "variants_note": "clean high-res scan on san_0570.pdf p.363; footnotes gloss saru=talao, damaru=janjal",
        "lines_dev": [
            "गुरगम आदि अखरु, पढ़ियो जंहिं परतीति सां,",
            "वदिया वाच अवाच जो, आयो तंहिंखे करु,",
            "परुची ॾिठाइनि पाण में, अलिप आतम सरु,",
            "अविद्या दुखु डमरु, मीटी वियो मन मूं।",
        ],
        "lines_roman": [
            "guragama ādi akharu, paṛhiyo jaṁhiṁ paratīti sāṁ,",
            "vadiyā vāca avāca jo, āyo taṁhiṁkhe karu,",
            "parucī ɗiṭhāini pāṇa meṁ, alipa ātama saru,",
            "avidiyā dukhu ḍamaru, mīṭī viyo mana mūṁ.",
        ],
        "hi": [
            "जिसने विश्वास के साथ गुरु-गम का आदि अक्षर पढ़ और समझ लिया,",
            "उसके हाथ में वाणी और अवाणी दोनों का सच्चा कौशल आ गया;",
            "संतुष्ट होकर उसने अपने भीतर निर्लेप आत्मा का निर्मल सरोवर देख लिया—",
            "और अविद्या के दुखों का सारा डमरू-शोर मन से हमेशा के लिए मिट गया!",
        ],
        "en": [
            "Whoever read the Guru's primal syllable with honest trust,",
            "Held mastery of both speech and silence squarely in hand;",
            "Gladly beholding the spotless lake of the Self right within—",
            "Ignorance's noisy drum of grief wiped clean out of the mind!",
        ],
        "poetic_hi": (
            "गुरगम आदि अक्षर पढ़ा, जिसने रख विश्वास,\n"
            "वाच-अवाच का बल मिला, खुला ज्ञान-प्रकाश;\n"
            "अपने भीतर देख लिया, अलिप आतम-ताल—\n"
            "अविद्या-दुख का डमरू मिटा, निश्चल और निहाल!"
        ),
        "poetic_en": (
            "Read the Guru's first plain syllable with quiet faith inside,\n"
            "And hold both word and silence gently in your open stride.\n"
            "Right within gleams calm and spotless the Self's clear lake—\n"
            "Ignorance's banging drum stops rattling your awake."
        ),
        "explanation_hi": "आदि अक्षर के बोध से वाणी-मौन दोनों सधते हैं और मन का अविद्या-शोर शांत हो जाता है।",
        "explanation_en": "Grasping the primal syllable masters both speech and silence inside the clear Self-pool.",
    },
    {
        "uid": "saami_gurmukh_alif_116",
        "sloka_num": 116,
        "orig_sloka_num": 116,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 143,
        "pdf_page": 363,
        "variants_note": "clean high-res scan on san_0570.pdf p.363; footnotes gloss upadhi=janjal, kalah/vivadi=argument",
        "lines_dev": [
            "गुरगम कियो यादि, जाॻी जंहिं जगदीस खे,",
            "मिटी तंहिंजी मन मूं, सामी सभ अपाधि,",
            "कंहिं सां करे कीनकी, कूड़ी कलहु विवादि,",
            "ही मंझि समाधि, रली पियो विचार सां।",
        ],
        "lines_roman": [
            "guragama kiyo yādi, jāg̱ī jaṁhiṁ jagadīsa khe,",
            "miṭī taṁhiṁjī mana mūṁ, sāmī sabha apādhi,",
            "kaṁhiṁ sāṁ kare kīnakī, kūṛī kalahu vivādi,",
            "hī maṁjhi samādhi, ralī piyo vicāra sāṁ.",
        ],
        "hi": [
            "जिसने जागकर गुरु-गम के माध्यम से जगदीश्वर को स्मरण कर लिया,",
            "सामी कहते हैं, उसके मन से सारी उपाधि और परेशानियाँ मिट गईं;",
            "अब वह किसी से भी झूठी कलह या बहस-विवाद नहीं करता—",
            "और विवेक के साथ गहरी समाधि में आनंदपूर्वक लीन रहता है!",
        ],
        "en": [
            "Whoever woke to remember the Lord of Worlds through Guru-insight,",
            "Watched every nagging burden wipe cleanly off the mind, says Saami;",
            "He enters zero hollow bickering or bitter argument with anyone—",
            "Blending calmly inside stillness through crisp reflection!",
        ],
        "poetic_hi": (
            "जागकर याद जगदीश की, गुरगम से की जिसने,\n"
            "मिट गईं सब उपाधियाँ, सामी मन अपने;\n"
            "कलह-विवाद न किसी संग, झूठी बहस त्याग—\n"
            "विचार-समाधि में रमे, अचल शांत अनुराग!"
        ),
        "poetic_en": (
            "Wake up recalling the Lord of Worlds by Guru-clarity,\n"
            "And watch each heavy bother slip right out into the sea.\n"
            "Zero pointless arguments or noisy quarrels start—\n"
            "Clear reflection melts directly into a peaceful heart."
        ),
        "explanation_hi": "व्यर्थ कलह-विवाद समाप्त होकर विचारमय समाधि में टिकना ही सच्चे स्मरण की निशानी है।",
        "explanation_en": "True remembrance ends petty debates and settles quietly into clear, thoughtful stillness.",
    },
    {
        "uid": "saami_gurmukh_alif_117",
        "sloka_num": 117,
        "orig_sloka_num": 117,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 143,
        "pdf_page": 363,
        "variants_note": "clean high-res scan on san_0570.pdf p.363; footnote 5 glosses chaubari=rooftop balcony",
        "lines_dev": [
            "अगम हिक घड़ी, जंहिं परुची ॾिठो पाण खे,",
            "विई तंहिंजी जीअ मूं, ममता मैल सड़ी,",
            "चौबारीअ चढ़ी, सैलु करे सभि कंहिं जो।",
        ],
        "lines_roman": [
            "agama hika ghaṛī, jaṁhiṁ parucī ɗiṭho pāṇa khe,",
            "viī taṁhiṁjī jīa mūṁ, mamatā maila saṛī,",
            "caubārīa caṛhī, sailu kare sabhi kaṁhiṁ jo.",
        ],
        "hi": [
            "अगम के एक ही क्षण में जिसने संतुष्ट होकर अपने आप को देख लिया,",
            "उसके हृदय से ममता और मैल जलकर हमेशा के लिए राख हो गया—",
            "और अब वह ऊँची चौबारी (छत के झरोखे) पर चढ़कर सारे संसार के तमाशे की सैर देखता है!",
        ],
        "en": [
            "Whoever caught a single boundless moment and beheld himself gladly,",
            "Watched clinging's soot burn instantly to ash indoors—",
            "Climbing the upper rooftop terrace to watch the entire world stroll by!",
        ],
        "poetic_hi": (
            "अगम की एक घड़ी में, देख लिया निज आप,\n"
            "जलकर भस्म हो गया, ममता-मैल संताप;\n"
            "ऊँची चौबारी चढ़कर, देखे सारा सैल—\n"
            "संसार-खेल निहारे पर, रहे मुक्त निर्मैल!"
        ),
        "poetic_en": (
            "One boundless instant where you glimpse your own true face right through,\n"
            "Burns clinging's grimy soot to ash and sets the spirit new.\n"
            "You climb the breezy rooftop porch to watch the wide parade—\n"
            "Watching the whole market roll beneath calm open shade."
        ),
        "explanation_hi": "आत्म-दर्शन की एक घड़ी ममता जलाकर साधक को ऊपर छत पर खड़े निष्पक्ष दर्शक जैसा बना देती है।",
        "explanation_en": "One glimpse of oneself burns clinging off and sets you free on the breezy rooftop terrace.",
    },
    {
        "uid": "saami_gurmukh_alif_118",
        "sloka_num": 118,
        "orig_sloka_num": 118,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 144,
        "pdf_page": 364,
        "variants_note": "clean high-res scan on san_0570.pdf p.364",
        "lines_dev": [
            "गुरगम गंद गीरु, कढियो जंहिं अंदर मूं,",
            "सो साखी थी संसार जो, सामी करे सैरु,",
            "किमिया साणु केरु, घड़ी दरस दीदार जो।",
        ],
        "lines_roman": [
            "guragama gaṁda gīru, kaḍhiyo jaṁhiṁ aṁdara mūṁ,",
            "so sākhī thī saṁsāra jo, sāmī kare sairu,",
            "kimiyā sāṇu keru, ghaṛī darasa dīdāra jo.",
        ],
        "hi": [
            "जिसने गुरु-गम के सहारे अपने भीतर का सारा मैल और गाँठ बाहर निकाल फेंका,",
            "सामी कहते हैं, वह संसार का शांत साक्षी बनकर सहज सैर करता है—",
            "और कीमियागर के कौशल की तरह हर घड़ी प्रियतम के दीदार को निखारता रहता है!",
        ],
        "en": [
            "Whoever swept every lump of filth indoors out through Guru-insight,",
            "Walks the whole world like a calm Witness on a quiet stroll, says Saami—",
            "Refining the alchemy of direct sight moment by moment!",
        ],
        "poetic_hi": (
            "गुरगम से निकाल दिया, भीतर का सब गंद,\n"
            "साक्षी बन संसार में, सैर करे स्वच्छंद;\n"
            "किमियागर की रीत से, सामी हर घड़ी देख—\n"
            "दरस-दीदार में लीन रहे, मिटा भरम की रेख!"
        ),
        "poetic_en": (
            "Sweep every stubborn clump of grit out via Guru-light,\n"
            "And stroll this busy world as Witness, easy and upright.\n"
            "Like a sharp alchemist refining gold from hour to hour—\n"
            "Direct sight brightens calm and steady, says Saami, in full flower."
        ),
        "explanation_hi": "भीतर की सफाई के बाद जीवन संसार की सहज सैर और हर पल दीदार की रसायन-क्रिया बन जाता है।",
        "explanation_en": "Sweeping grime away turns daily life into a calm stroll steeped in direct sight.",
    },
    {
        "uid": "saami_gurmukh_alif_119",
        "sloka_num": 119,
        "orig_sloka_num": 119,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 144,
        "pdf_page": 364,
        "variants_note": "clean high-res scan on san_0570.pdf p.364; footnote explains all 10 directions",
        "lines_dev": [
            "गुरगम जंहिं कियो, शीशो सफ अंदर जो,",
            "अलिप आतम देव जो, तंहिं परलाउ पियो,",
            "अंदर बाहर दह दिसां, ॾिसी कीन ॿियो,",
            "कारजु सिधि थियो, सामी तंहिं सापुरुष जो।",
        ],
        "lines_roman": [
            "guragama jaṁhiṁ kiyo, śīśo safa aṁdara jo,",
            "alipa ātama deva jo, taṁhiṁ paralāu piyo,",
            "aṁdara bāhara daha disāṁ, ɗisī kīna ɓiyo,",
            "kāraju sidhi thiyo, sāmī taṁhiṁ sāpuruṣa jo.",
        ],
        "hi": [
            "जिसने गुरु-गम से अपने भीतर का दर्पण (शीशा) पूरी तरह स्वच्छ कर लिया,",
            "उसमें निर्लेप आत्म-देव का उज्ज्वल प्रतिबिंब सहज ही उतर पड़ा;",
            "भीतर, बाहर और दसों दिशाओं में उसे अब कुछ भी दूसरा नहीं दिखता—",
            "और, सामी कहते हैं, उस महापुरुष का जीवन-कार्य पूर्ण रूप से सिद्ध हो गया!",
        ],
        "en": [
            "Whoever polished the inner mirror clean through Guru-insight,",
            "Caught the bright reflection of the spotless Self shining right inside;",
            "Indoors, out, and across all ten directions he spots zero second thing—",
            "That noble soul's entire errand stands accomplished, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम से चमका लिया, भीतर का दर्पण आज,\n"
            "अलिप आतम-देव का, उतरा तेज समाज;\n"
            "दसों दिशा बाहर-भीतर, दिखे न कुछ भी और—\n"
            "सामी उस सापुरुष के, सध गए सारे ठौर!"
        ),
        "poetic_en": (
            "Polish your inner glass clear through with steady Guru-grace,\n"
            "And watch the spotless Self flash back bright across its face.\n"
            "Indoors, out, across ten quarters—nothing two stays shown;\n"
            "That noble soul's life-task, says Saami, reaches full-grown."
        ),
        "explanation_hi": "भीतर का दर्पण साफ़ होते ही दसों दिशाओं में एक ही आत्म-देव झलकते हैं और जीवन सार्थक हो जाता है।",
        "explanation_en": "A clean inner mirror shows one Self across all ten directions, fulfilling life completely.",
    },
]
