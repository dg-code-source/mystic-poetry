#!/usr/bin/env python3
"""Batch 5.9p: Mahabbat (Be) #1-17 (san_0570.pdf pp.684-689, book pp.175-180, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4).
Sequential sloka_num: 109..125 (preserving orig_sloka_num: 1..17).
17 visually proofed slokas; highlights include Gorakh-Narada-Dattatreya (#1),
Dhanna Bhagat's faith (#6, #9), royal thrones renounced (#13), and Turiya (#15).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_be_001",
        "sloka_num": 109,
        "orig_sloka_num": 1,
        "sub_section": "Mahabbat (Be)",
        "book_page": 175,
        "pdf_page": 684,
        "variants_note": "Part 2 Mahabbat (Be) #1; Gorakh, Narada, and Dattatreya witness",
        "lines_dev": [
            "महबतिनि जो मतु, कामिलु आहे कहड़ो,",
            "सचु जाणनि साईंअ खे, जाणनि जूठु जगतु,",
            "सामी पुछु परतीति सां, गोरखु नारदु दतु,",
            "छॾी वेलु वकतु, लंघी चड़हिया चित ते।",
        ],
        "lines_roman": [
            "mahabatini jo matu, kāmilu āhe kahaṛo,",
            "sacu jāṇani sāīṁa khe, jāṇani jūṭhu jagatu,",
            "sāmī puchu paratīti sāṁ, gorakhu nāradu datu,",
            "chaɗī velu vakatu, laṁghī caṛhiyā cita te.",
        ],
        "hi": [
            "सच्चे प्रेमियों का सिद्धांत कितना पूर्ण और अडिग है!",
            "वे केवल एक स्वामी को सत्य जानते हैं और संसार को झूठा समझते हैं।",
            "सामी कहते हैं, विश्वास से पूछ लो—गोरख, नारद और दत्तात्रेय ने भी,",
            "समय और मुहूर्त छोड़कर अपने चित्त के शिखर को लांघ लिया।",
        ],
        "en": [
            "How complete and steady is the creed of true lovers!",
            "They know the Lord alone as truth and the world as hollow.",
            "Ask with trust, says Saami—Gorakh, Narada, and Dattatreya too",
            "Left clocks and seasons behind and ascended past the mind.",
        ],
        "poetic_hi": (
            "प्रेमियों का मत देखो कितना पूर्ण और पक्का,\n"
            "एक साईं को सच जानें, जग को जानें कच्चा;\n"
            "गोरख-नारद-दत्त भी सामी कहें यही पुकार—\n"
            "घड़ी-मुहूर्त छोड़कर चढ़ गए चित के पार।"
        ),
        "poetic_en": (
            "How whole and steady stands the rule that guides a lover's heart!\n"
            "The Lord alone is real to them, the world a fleeting part.\n"
            "Ask Gorakh, Narada, Dattatreya—each left time behind,\n"
            "And vaulted cleanly upward past the borders of the mind."
        ),
        "explanation_hi": "गोरख, नारद और दत्तात्रेय के साक्ष्य से सामी बताते हैं कि सच्चा प्रेम समय-मुहूर्त से परे चित्त-विजय सिखाता है।",
        "explanation_en": "Citing Gorakh, Narada, and Dattatreya anchors love's creed in the timeless sant-yogi lineage.",
    },
    {
        "uid": "saami_mahabbat_be_002",
        "sloka_num": 110,
        "orig_sloka_num": 2,
        "sub_section": "Mahabbat (Be)",
        "book_page": 175,
        "pdf_page": 684,
        "variants_note": "fn.1 shama (lamp/flame); Part 2 Mahabbat (Be) #2",
        "lines_dev": [
            "कायरु कीन अचे, महब्बत जे मैदान में,",
            "देही जाणे पाण खे, कियो कचु कचे,",
            "सामी चए को सूरमो, रहसी रंगि रचे,",
            "जीएं पतंगु मचे, शमा ॾिसी सोजहरो।",
        ],
        "lines_roman": [
            "kāyaru kīna ace, mahabbata je maidāna meṁ,",
            "dehī jāṇe pāṇa khe, kiyo kacu kace,",
            "sāmī cae ko sūramo, rahasī raṁgi race,",
            "jīeṁ pataṁgu mace, śamā ɗisī sojaharo.",
        ],
        "hi": [
            "कोई कायर प्रेम के मैदान में कभी पैर नहीं रख सकता,",
            "देह को ही अपना स्वरूप मानने वाला अधकचरी समझ से पीछे रह जाता है।",
            "सामी कहते हैं, कोई शूरवीर ही प्रेम के रंग में सदा रंगा रहता है,",
            "जैसे उजली लौ देखकर पतंगा स्वयं को उसमें झोंक देता है।",
        ],
        "en": [
            "No coward ever steps upon the open field of love,",
            "Taking the body for the self leaves him half-baked in fear.",
            "Only a warrior, says Saami, stays dyed deep in love's hue—",
            "Burning like a moth that sights the bright flame and dives in.",
        ],
        "poetic_hi": (
            "कायर कैसे उतर सके इस प्रेम के मैदान,\n"
            "देह को अपना आप मान कर रह जाए अनजान;\n"
            "सामी कोई शूरवीर ही रंगे प्रेम के रंग—\n"
            "ज्यों उजियाली शमा देख मच पड़े पतंग।"
        ),
        "poetic_en": (
            "No timid soul dares walk upon affection's battleground,\n"
            "Mistaking flesh for self keeps half-ripe courage earthward bound.\n"
            "Only a hero, says Saami, keeps love's vivid hue—\n"
            "Diving like the eager moth where bright lamps burn straight through."
        ),
        "explanation_hi": "देह-अभिमानी व्यक्ति प्रेम-क्षेत्र में टिक नहीं पाता; पतंगे जैसी निर्भीक समर्पण-शक्ति चाहिए।",
        "explanation_en": "Cowardly body-identification shrinks from love; fearless moth-like surrender wins the field.",
    },
    {
        "uid": "saami_mahabbat_be_003",
        "sloka_num": 111,
        "orig_sloka_num": 3,
        "sub_section": "Mahabbat (Be)",
        "book_page": 175,
        "pdf_page": 684,
        "variants_note": "Part 2 Mahabbat (Be) #3",
        "lines_dev": [
            "पेरु बुझी पाए, महब्बत जे मैदान में,",
            "ॾिसी अॾ मुनि खे, मतां भउ खाए,",
            "आस अंदेशो देह जो, जीअंदे जलाए,",
            "सामी समाए, तॾी दरि दोसनि जे।",
        ],
        "lines_roman": [
            "peru bujhī pāe, mahabbata je maidāna meṁ,",
            "ɗisī aɗa muni khe, matāṁ bhau khāe,",
            "āsa aṁdeśo deha jo, jīaṁde jalāe,",
            "sāmī samāe, taɗī dari dosani je.",
        ],
        "hi": [
            "प्रेम के मैदान में सोच-समझकर अपना कदम रखना,",
            "कहीं आधी बाज़ी देखकर ही डर के मारे घबरा न जाना।",
            "देह की आशा और आशंका को जीते-जी भस्म कर दो—",
            "सामी कहते हैं, तभी तुम प्रियतम के द्वार में प्रवेश पाओगे।",
        ],
        "en": [
            "Test your footing well before stepping onto love's field,",
            "Lest half-grown resolve catch fright when trials show their face.",
            "Burn up hope and worry for the body while still alive—",
            "Only then, says Saami, will the Beloved's gate swing open.",
        ],
        "poetic_hi": (
            "कदम जरा बूझकर रख प्रेम के मैदान,\n"
            "कहीं अध-राह डर जाए न मन बेचैन-हैरान;\n"
            "देह की आशा-फिक्र को जीते-जी दे जला—\n"
            "सामी तब ही खुल सके प्रीतम का दर भला।"
        ),
        "poetic_en": (
            "Measure well your stepping-stone before you enter love,\n"
            "Lest half-done courage falter when storms gather from above.\n"
            "Burn away all bodily anxiety and craving while alive—\n"
            "Only then, says Saami, at the Friend's door you arrive."
        ),
        "explanation_hi": "प्रेम का पथ अधकचरे उत्साह का नहीं है; देह की आशा-आशंका जलाने पर ही द्वार खुलता है।",
        "explanation_en": "Love demands wholehearted resolve: bodily hope and fear must turn to ash before the gate opens.",
    },
    {
        "uid": "saami_mahabbat_be_004",
        "sloka_num": 112,
        "orig_sloka_num": 4,
        "sub_section": "Mahabbat (Be)",
        "book_page": 176,
        "pdf_page": 685,
        "variants_note": "fn.1 gahaka (buyers); Part 2 Mahabbat (Be) #4",
        "lines_dev": [
            "बेहद ना बोली, सामी हद जे जीअ सां,",
            "सम करनी वधि विचार सां, अनहद हुंदी औली,",
            "अची मिलियो महबती, गोथ मंझूं गोती,",
            "लधी गंद खोली, जॾे गाहका ॾिसी गुण जो।",
        ],
        "lines_roman": [
            "behada nā bolī, sāmī hada je jīa sāṁ,",
            "sama karanī vadhi vicāra sāṁ, anahada huṁdī aulī,",
            "acī miliyo mahabatī, gotha maṁjhūṁ gotī,",
            "ladhī gaṁda kholī, jaɗe gāhaka ɗisī guṇa jo.",
        ],
        "hi": [
            "सीमित बुद्धि के जीव से असीम की बात सीधे कैसे कही जाए, सामी कहते हैं?",
            "समान आचरण और उच्च विचार से ही वह अनाहत-मर्म निकट आता है।",
            "जब गाँव-बस्ती के बीच कोई खोजी प्रेमी आकर मिल गया,",
            "गुण का सच्चा ग्राहक देखकर उसने अपनी गाँठ में बँधा रत्न खोल दिखाया।",
        ],
        "en": [
            "How tell the Boundless straight to minds trapped inside limits?",
            "Steady conduct and deep thought draw the unstruck secret near.",
            "When a true lover reached the town searching out a pearl,",
            "Finding a worthy buyer of merit, he untied his knotted bundle.",
        ],
        "poetic_hi": (
            "बेहद की बात न हो सके हद वाले जीव संग,\n"
            "सम करनी और विचार से खुले अनाहत रंग;\n"
            "आ मिला कोई प्रेमी गोताखोर जो गांव बीच—\n"
            "गुण का ग्राहक देख कर दी रत्न-गांठ खींच।"
        ),
        "poetic_en": (
            "Who speaks the Boundless plainly to a mind inside a cage?\n"
            "Even deeds and steady thought turn truth's unwritten page.\n"
            "When a diver-lover wandered through the crowded little street—\n"
            "He untied his hidden knot once a worthy buyer stepped to meet."
        ),
        "explanation_hi": "'गंद खोली जॾे गाहका ॾिसी गुण जो'—अनमोल अध्यात्म-धन केवल योग्य और गुण-पारखी साधक के आगे खोला जाता है।",
        "explanation_en": "Deep wisdom is shared only where humble conduct reveals a true buyer of merit.",
    },
    {
        "uid": "saami_mahabbat_be_005",
        "sloka_num": 113,
        "orig_sloka_num": 5,
        "sub_section": "Mahabbat (Be)",
        "book_page": 176,
        "pdf_page": 685,
        "variants_note": "Part 2 Mahabbat (Be) #5; companion to Alif #50",
        "lines_dev": [
            "दोसत ॾिनी दीद, जंहिंखे परची पांहिंजी,",
            "मरी थिया महबती, सामी सभु शहीद,",
            "हाजुरु रहनि हजूर में, माहल मुलि खरीद,",
            "अठई पहर ईद, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "dosata ɗinī dīda, jaṁhiṁkhe paracī pāṁhiṁjī,",
            "marī thiyā mahabatī, sāmī sabhu śahīda,",
            "hājuru rahani hajūra meṁ, māhala muli kharīda,",
            "aṭhaī pahara īda, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "प्रियतम ने स्वयं उसे अपनी दीद-दृष्टि दी जिसे निज आत्म-परख हो गई,",
            "वे सभी प्रेमी, सामी कहते हैं, अहं मिटाकर सच्चे शहीद हो गए।",
            "सदा सन्मुख हजूर में उपस्थित रहकर मानो उन्होंने पूरा मूल्य चुकाकर महल खरीद लिया,",
            "और आठों पहर प्रियतम संग मिलकर नित्य ईद मनाते हैं।",
        ],
        "en": [
            "The Friend granted sight to those who recognized their own truth,",
            "All those lovers died to self as faithful witnesses, says Saami.",
            "Standing before the Presence, they bought the palace at full price—",
            "Keeping Eid all eight watches, united with the Beloved.",
        ],
        "poetic_hi": (
            "प्रीतम ने उसे दरस दिया जिसे निज पहचान हुई,\n"
            "अहं को मारकर प्रेमी सामी सब शहीद हुई;\n"
            "हाज़िर रहकर हज़ूर में पूरा मोल चुकाय—\n"
            "आठों पहर मनाएं ईद प्रीतम-गले लगाय।"
        ),
        "poetic_en": (
            "The Friend showed Himself to hearts that knew their inward grace,\n"
            "Dying as witnesses, says Saami, inside love's bright embrace.\n"
            "Paying full price to dwell forever in His open hall—\n"
            "All eight watches celebrate the feast beyond recall."
        ),
        "explanation_hi": "पूर्ण मूल्य (अहं-समर्पण) चुकाकर प्राप्त हुआ सान्निध्य हर पहर को मिलन-ईद बना देता है।",
        "explanation_en": "Buying presence at the full price of ego turns every watch into continuous celebration.",
    },
    {
        "uid": "saami_mahabbat_be_006",
        "sloka_num": 114,
        "orig_sloka_num": 6,
        "sub_section": "Mahabbat (Be)",
        "book_page": 176,
        "pdf_page": 685,
        "variants_note": "fn.2 mili/jananu san, fn.3 Dhanna Bhagat story (cross-ref appendix); Part 2 Mahabbat (Be) #6",
        "lines_dev": [
            "परमेसरु पहने, सामी संसो न रहे,",
            "इहा ॻाल्हि अंदर में, को महबती मने,",
            "परची लाहे पांहिंजा, बेड़ा साण बने,",
            "जीएं धरी ध्यानु धने, ठाकर खे पैदा कियो।",
        ],
        "lines_roman": [
            "parameśaru pahane, sāmī saṁso na rahe,",
            "ihā ɠālhi aṁdara meṁ, ko mahabatī mane,",
            "paracī lāhe pāṁhiṁjā, beṛā sāṇa bane,",
            "jīeṁ dharī dhyānu dhane, ṭhākara khe paidā kiyo.",
        ],
        "hi": [
            "परमेश्वर को अपने भीतर पहचान लेने पर, सामी कहते हैं, कोई संशय नहीं रहता,",
            "इस गूढ़ बात को केवल कोई सच्चा प्रेमी ही हृदय से मानता है।",
            "विश्वासपूर्वक वह अपनी नाव को सुख से किनारे लगा देता है—",
            "जैसे भगत धन्ना ने अटूट ध्यान लगाकर पत्थर में से भी ठाकुर प्रकट कर दिया।",
        ],
        "en": [
            "Once God is met directly, says Saami, no doubt stays behind,",
            "A secret deep within that only true lovers trust.",
            "With settled faith they bring their loaded ferry cleanly to shore—",
            "Just as Dhanna Bhagat's steadfast devotion called the Lord from stone.",
        ],
        "poetic_hi": (
            "भीतर प्रभू को पहचान मिटता सभी संदेह,\n"
            "कोई प्रेमी ही माने यह गूढ़ अंतर-स्नेह;\n"
            "अपनी नाव किनारे लाए श्रद्धा से भर लेय—\n"
            "ज्यों धन्ना भगत ध्यान से पाहन में प्रभू देय।"
        ),
        "poetic_en": (
            "Meet God directly once, says Saami, and doubt dies away,\n"
            "A secret whispered inside the heart that faithful lovers obey.\n"
            "With quiet trust they moor their boat beside the destined stone—\n"
            "Just as Dhanna's steady gaze called God out from the rock alone."
        ),
        "explanation_hi": "धन्ना भगत का प्रसंग सिद्ध करता है कि सच्चा निष्कपट विश्वास जड़ पत्थर में भी चेतन प्रभु को जगा सकता है।",
        "explanation_en": "Dhanna Bhagat's classic story proves single-hearted faith awakens the Divine even from stone.",
    },
    {
        "uid": "saami_mahabbat_be_007",
        "sloka_num": 115,
        "orig_sloka_num": 7,
        "sub_section": "Mahabbat (Be)",
        "book_page": 177,
        "pdf_page": 686,
        "variants_note": "Part 2 Mahabbat (Be) #7; paired with Be #8",
        "lines_dev": [
            "जीएं बेड़ीअ जो पूरु, तीएं संगु संसार जो,",
            "हलियो वञे हिकलो, पल में शाहु मजूरु,",
            "सुझे को सामी चए, महबती मजकूरु,",
            "सटी संसो सूरु, माणे सुखु सरूप जो।",
        ],
        "lines_roman": [
            "jīeṁ beṛīa jo pūru, tīeṁ saṁgu saṁsāra jo,",
            "haliyo vañe hikalo, pala meṁ śāhu majūru,",
            "sujhe ko sāmī cae, mahabatī majakūru,",
            "saṭī saṁso sūru, māṇe sukhu sarūpa jo.",
        ],
        "hi": [
            "जैसे नाव पर बैठे यात्रियों का साथ क्षणिक होता है, वैसा ही जगत का मेल है,",
            "एक पल में राजा हो या मज़दूर, हर कोई अकेला ही चला जाता है।",
            "सामी कहते हैं, इसे कोई प्रबुद्ध प्रेमी ही समझ पाता है—",
            "संशय और शोक को फेंककर वह निज स्वरूप का सुख भोगता है।",
        ],
        "en": [
            "Like passengers sharing a ferry is every worldly tie—",
            "In one blink king and laborer alike walk off alone.",
            "Only a discerning lover, says Saami, sees it plain—",
            "Tossing doubt and sorrow aside to enjoy his own true Form.",
        ],
        "poetic_hi": (
            "नौका-यात्री मेल-सा है यह जग-परिवार,\n"
            "एक पल में शाह-मज़ूर सब चले अकेले पार;\n"
            "सामी बिरला प्रेमी ही समझे यह सच्ची रीति—\n"
            "संशय-शूल त्यागकर भोगे स्वरूप-प्रतीति।"
        ),
        "poetic_en": (
            "Earth's crowd is just a boatload crossing one short river bend,\n"
            "In a blink both king and worker walk off lonely at the end.\n"
            "A noted lover catches clear the lesson plain in view—\n"
            "Dropping doubt and pain to savor joy forever true."
        ),
        "explanation_hi": "राजा और मज़दूर दोनों नाव से अकेले उतरते हैं; यही बोध प्रेमी को संशय से मुक्त करता है।",
        "explanation_en": "Knowing king and laborer leave life's ferry alike frees the lover from anxious attachment.",
    },
    {
        "uid": "saami_mahabbat_be_008",
        "sloka_num": 116,
        "orig_sloka_num": 8,
        "sub_section": "Mahabbat (Be)",
        "book_page": 177,
        "pdf_page": 686,
        "variants_note": "Part 2 Mahabbat (Be) #8; companion to Be #7",
        "lines_dev": [
            "जीएं बेड़ीअ जो पूरु, तीएं संगु संसार जो,",
            "समझे को सामी चए, महबती मजकूरु,",
            "मिटियो जंहिंजे मन मूं, निमित संसो सूरु,",
            "हाजिरां हजूरु, सुतह ॾिसी सुहिणे।",
        ],
        "lines_roman": [
            "jīeṁ beṛīa jo pūru, tīeṁ saṁgu saṁsāra jo,",
            "samajhe ko sāmī cae, mahabatī majakūru,",
            "miṭiyo jaṁhiṁje mana mūṁ, nimita saṁso sūru,",
            "hājirāṁ hajūru, sutaha ɗisī suhiṇe.",
        ],
        "hi": [
            "संसार का संग ठीक नाव की सवारी जैसा अस्थायी है,",
            "सामी कहते हैं, कोई प्रबुद्ध प्रेमी ही इस सत्य को गहराई से समझता है।",
            "जिसके मन से निमित्त-जन्य संशय और पीड़ा सदा को मिट गए,",
            "वह सुंदर प्रभु को स्वतः ही सर्वत्र प्रत्यक्ष उपस्थित देखता है।",
        ],
        "en": [
            "Like a ferry crowd passing over is the world's brief company,",
            "Understood, says Saami, only by the seasoned lover.",
            "From whose mind doubt and sorrow rooted in causes vanished—",
            "Seeing the Handsome Lord spontaneously present face to face.",
        ],
        "poetic_hi": (
            "नौका-सवारी जैसा जग का छोटा-सा संग,\n"
            "बिरला प्रेमी बूझ सके इसका अनोखा रंग;\n"
            "मिट गया कारण-संशय और सब मन का शूल—\n"
            "सुंदर हाज़िर प्रभू को देखे स्वतः ही अनुकूल।"
        ),
        "poetic_en": (
            "Passing like a ferry load, earth's fellowship moves on,\n"
            "A truth the watchful lover grasps before the day is gone.\n"
            "When doubt and sorrow woven tight in causes melt away—\n"
            "The Lovely One stands visible right here in open day."
        ),
        "explanation_hi": "कारण-आधारित संशय मिटते ही सुंदर परमात्मा स्वतः प्रत्येक स्थान पर हाज़िर दिखाई देता है।",
        "explanation_en": "Once causal doubts drop away, the Beloved stands visible spontaneously everywhere.",
    },
    {
        "uid": "saami_mahabbat_be_009",
        "sloka_num": 117,
        "orig_sloka_num": 9,
        "sub_section": "Mahabbat (Be)",
        "book_page": 177,
        "pdf_page": 686,
        "variants_note": "Part 2 Mahabbat (Be) #9; second Dhanna Bhagat citation",
        "lines_dev": [
            "महबती मने, को जीअंदे मरणु जग में,",
            "सामी जंहिंखे सबक जो, पियो परोला कनि,",
            "समझी इहे ॻाल्हि खे, बेड़ो लाए बने,",
            "जीएं धरी ध्यानु धने, पत्थर मूं पैदा कियो।",
        ],
        "lines_roman": [
            "mahabatī mane, ko jīaṁde maraṇu jaga meṁ,",
            "sāmī jaṁhiṁkhe sabaka jo, piyo parolā kani,",
            "samajhī ihe ɠālhi khe, beṛo lāe bane,",
            "jīeṁ dharī dhyānu dhane, patthara mūṁ paidā kiyo.",
        ],
        "hi": [
            "कोई सच्चा प्रेमी ही इस जगत में जीते-जी मरना स्वीकार करता है,",
            "जिसे, सामी कहते हैं, इस पावन पाठ का पक्का संकेत मिल गया।",
            "इस मर्म को समझकर उसने अपनी नाव को किनारे लगा लिया,",
            "जैसे धन्ना भगत ने एकनिष्ठ ध्यान से पत्थर से प्रभु प्रकट कर दिया।",
        ],
        "en": [
            "Only a rare lover agrees to die to self while breathing,",
            "Receiving, says Saami, clear instruction in that living lesson.",
            "Grasping this single truth, he steered his vessel safely home—",
            "Just as Dhanna's steady focus brought the Lord forth from stone.",
        ],
        "poetic_hi": (
            "जग में जीते-जी मरे कोई बिरला प्रेमी यार,\n"
            "जिसको मिल गया सामी सच्चे सबक का सार;\n"
            "समझकर बेड़ा सहज ही पार किनारे लाए—\n"
            "धन्ना-सा ध्यान धरे पत्थर से प्रभू पाए।"
        ),
        "poetic_en": (
            "Scarce is the living lover brave enough to die in life,\n"
            "Taught by a crisp clear lesson far beyond all noisy strife.\n"
            "Holding that single clue, he brings his boat safe to the pier—\n"
            "Just as Dhanna's steadfast love called God from stone right here."
        ),
        "explanation_hi": "'जीअंदे मरणु' (जीते-जी अहं-मृत्यु) और धन्ना भगत की निष्ठा—दोनों एक ही आत्म-समर्पण के रूप हैं।",
        "explanation_en": "Dying to self while alive and Dhanna's unwavering faith express one act of surrender.",
    },
    {
        "uid": "saami_mahabbat_be_010",
        "sloka_num": 118,
        "orig_sloka_num": 10,
        "sub_section": "Mahabbat (Be)",
        "book_page": 178,
        "pdf_page": 687,
        "variants_note": "Part 2 Mahabbat (Be) #10",
        "lines_dev": [
            "जंहिंखे लोड़ लॻी, पकी पीअ पिसण जी,",
            "सो महबती मलंगु थियो, छॾी लाह लॻी,",
            "सामी समझी साध संगि, नाना भ्रांत भॻी,",
            "अलेहु जोति जगि, सुतह ॾिनाईं सरब गति।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe loṛa laɠī, pakī pīa pisaṇa jī,",
            "so mahabatī malaṁgu thiyo, chaɗī lāha laɠī,",
            "sāmī samajhī sādha saṁgi, nānā bhrāṁta bhaɠī,",
            "alehu joti jagi, sutaha ɗināīṁ saraba gati.",
        ],
        "hi": [
            "जिसे अपने प्रियतम से मिलने की पक्की लगन लग गई,",
            "वह लाभ-हानि की आसक्ति छोड़कर मस्त प्रेमी फ़कीर हो गया।",
            "सामी कहते हैं, साधु-संग में समझ पाकर उसके अनेक भ्रम भाग गए,",
            "और स्वतः ही असीम ज्योति जगमगा उठी जिसे उसने सर्वत्र देखा।",
        ],
        "en": [
            "Whoever felt the ripe, urgent pull to meet the Beloved,",
            "Dropped worldly profit and loss to become a free ecstatic lover.",
            "Through saints' fellowship, says Saami, countless illusions fled—",
            "A boundless lamp shone spontaneously in every moving thing.",
        ],
        "poetic_hi": (
            "प्रीतम-मिलन की लगन पक्की जिसको लग जाय,\n"
            "लाभ-हानि सब छोड़कर मस्त फ़कीर बन जाय;\n"
            "संत-संग से भागे अनेक भ्रम के सब जाल—\n"
            "अलिप्त ज्योति खुद जली दिखी हर घट सर्वकाल।"
        ),
        "poetic_en": (
            "Once longing ripens fiercely to behold the Beloved's face,\n"
            "Profit and loss drop off into a wanderer's open grace.\n"
            "Inside the saints' warm fellowship, delusions turn and flee—\n"
            "A spotless lamp lights up itself in everything we see."
        ),
        "explanation_hi": "पक्की तड़प के आते ही लाभ-हानि छूटती है और सर्वत्र असीम ज्योति स्वतः दिखाई देने लगती है।",
        "explanation_en": "Mature longing sheds gain-and-loss thinking and unveils spontaneous light everywhere.",
    },
    {
        "uid": "saami_mahabbat_be_011",
        "sloka_num": 119,
        "orig_sloka_num": 11,
        "sub_section": "Mahabbat (Be)",
        "book_page": 178,
        "pdf_page": 687,
        "variants_note": "Part 2 Mahabbat (Be) #11; parallel variant of Alif #56",
        "lines_dev": [
            "महबती मलंगु, कोड़िनि में को हिकड़ो,",
            "जंहिं ॾेई कंधि कलिप खे, कियो साधू संगु संगु,",
            "अंदर बाहर आतमा, ॾिसी ऐन अभंगु,",
            "लुणु लुणु लाई रंगु, सामी लालु गुलालु थियो।",
        ],
        "lines_roman": [
            "mahabatī malaṁgu, koṛini meṁ ko hikaṛo,",
            "jaṁhiṁ ɗeī kaṁdhi kalipa khe, kiyo sādhū saṁgu saṁgu,",
            "aṁdara bāhara ātamā, ɗisī aina abhaṁgu,",
            "luṇu luṇu lāī raṁgu, sāmī lālu gulālu thiyo.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही मस्त प्रेमी फ़कीर होता है,",
            "जिसने कल्पना को पीठ देकर सच्चे साधुओं का संग चुना।",
            "भीतर और बाहर एक अखंड आत्मा का प्रत्यक्ष दर्शन कर,",
            "हर रोम में रंग चढ़ गया और, सामी कहते हैं, वह लाल गुलाल हो गया।",
        ],
        "en": [
            "Out of ten million souls, rare is the ecstatic lover,",
            "Who turned away from fantasy to keep the saints' company.",
            "Seeing one unbroken Self inside and out alike,",
            "Every pore took color till he blazed bright crimson-red.",
        ],
        "poetic_hi": (
            "करोड़ों में कोई एक मस्त फ़कीर कहाए,\n"
            "कल्पना से मुँह मोड़कर साधू-संग निभाए;\n"
            "भीतर-बाहर एक अखंड आत्म-तेज निहार—\n"
            "सामी रोम-रोम रँग गया लाल गुलाल अपार।"
        ),
        "poetic_en": (
            "Rare in ten million rises one wild wanderer in grace,\n"
            "Turning his back on daydream webs to join the saints' embrace.\n"
            "One seamless Self stands visible inside and all around—\n"
            "Each pore glows bright with crimson dye where quiet joy is found."
        ),
        "explanation_hi": "'अलफ़ #56' के इस पाठांतर में सामी पुनः साधु-संग और अखंड आत्म-दर्शन के लाल गुलाल-रंग को गाते हैं।",
        "explanation_en": "Echoing Alif #56, this Be variant celebrates saints' company painting every pore crimson.",
    },
    {
        "uid": "saami_mahabbat_be_012",
        "sloka_num": 120,
        "orig_sloka_num": 12,
        "sub_section": "Mahabbat (Be)",
        "book_page": 178,
        "pdf_page": 687,
        "variants_note": "fn.1 akhaṇḍa/pūraṇa, fn.2 fārighu/ājo (free); Part 2 Mahabbat (Be) #12; parallel variant of Alif #70",
        "lines_dev": [
            "महबतीअ माणिकु, लधो दिल दरियाह मूं,",
            "अंदर बाहर आतमा, हरदम ॾिसी हिकु,",
            "सहजी थियो सामी चए, फूली कोन फारिकु,",
            "लियो सां कॾी लिखु, पल पल पीए प्रेम रसु।",
        ],
        "lines_roman": [
            "mahabatīa māṇiku, ladho dila dariyāha mūṁ,",
            "aṁdara bāhara ātamā, haradama ɗisī hiku,",
            "sahajī thiyo sāmī cae, phūlī kona phāriku,",
            "liyo sāṁ kaɗī likhu, pala pala pīe prema rasu.",
        ],
        "hi": [
            "प्रेमी ने अपने ही हृदय-सागर से अनमोल मणि पा ली,",
            "हर पल वह भीतर और बाहर एक ही आत्मा को देखता है।",
            "सामी कहते हैं, वह सहज और मुक्त होकर कभी अभिमान से नहीं फूलता,",
            "और सारे चिंता-लेखे मिटाकर पल-पल प्रेम-रस पीता है।",
        ],
        "en": [
            "From his heart's deep river the lover drew the priceless ruby,",
            "Every instant beholding one Self within and all around.",
            "Simple and unburdened, says Saami, untouched by swelling pride—",
            "Wiping karmic accounts clean, he drinks love's juice each beat.",
        ],
        "poetic_hi": (
            "दिल-दरिया से पा गया प्रेमी अमोलक लाल,\n"
            "हरदम भीतर-बाहर एक ही आत्मा देख निहाल;\n"
            "सहज-मुक्त हो सामी कभी न भूले गुमान—\n"
            "लेखा-जोखा पोंछकर पिए पल-पल प्रेम-पान।"
        ),
        "poetic_en": (
            "Out of the river in his chest he raised the ruby bright,\n"
            "Seeing one Self inside and out in every passing sight.\n"
            "Light and free, says Saami, immune to vanity's swell—\n"
            "Wiping every ledger clean, he drinks love's quiet well."
        ),
        "explanation_hi": "'अलफ़ #70' के इस पाठ में मणि 'दिल दरियाह' से निकलती है—जो मुक्त होकर हर पल प्रेम-रस पीने का प्रतीक है।",
        "explanation_en": "Here the ruby rises directly from the heart's river, freeing the lover from ledgers and pride.",
    },
    {
        "uid": "saami_mahabbat_be_013",
        "sloka_num": 121,
        "orig_sloka_num": 13,
        "sub_section": "Mahabbat (Be)",
        "book_page": 179,
        "pdf_page": 688,
        "variants_note": "Part 2 Mahabbat (Be) #13; parallel variant of Alif #55",
        "lines_dev": [
            "महबती मगना, पासे थियनि न बीअ कों,",
            "छत्र सिंहासन राज सुख, तियाॻी जन ॾिना,",
            "जाणनि सभु सुहिणे जी, नाना रूप रचना,",
            "पाणी मंझि बिना, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "mahabatī maganā, pāse thiyani na bīa koṁ,",
            "chatra siṁhāsana rāja sukha, tiyāɠī jana ɗinā,",
            "jāṇani sabhu suhiṇe jī, nānā rūpa racanā,",
            "pāṇī maṁjhi binā, sadā rahani sāmī cae.",
        ],
        "hi": [
            "आनंद-मग्न प्रेमी किसी दूसरे की ओर मुँह नहीं मोड़ते,",
            "त्यागी जनों ने छत्र, सिंहासन और राज-सुख तक दान दे दिए।",
            "वे अनेक रूपों की इस रचना को केवल स्वप्न-खेल जानते हैं,",
            "सामी कहते हैं, वे जल में अलग रहते हुए सदा अलिप्त बने रहते हैं।",
        ],
        "en": [
            "Absorbed lovers never drift aside toward another,",
            "Those renouncers handed away royal canopies, thrones, and luxury.",
            "Knowing this shifting array of forms as dreamlike play,",
            "They live inside the waters, says Saami, forever untouched.",
        ],
        "poetic_hi": (
            "मग्न प्रेमी न फिरें कभी किसी दूजे द्वार,\n"
            "छत्र-सिंहासन राज-सुख दान किए सब बार;\n"
            "नाना रूप जगत के मानें स्वप्न-रचित एक खेल—\n"
            "सामी जल में भिन्न रहें ज्यों बूँद का निर्मल मेल।"
        ),
        "poetic_en": (
            "Steeped in joy, those lovers never look toward another shore,\n"
            "Even crowns and cushioned thrones they hand out at the door.\n"
            "Earth's shifting shapes they view as dream across a quiet lake—\n"
            "Floating clean inside the tide, says Saami, wide awake."
        ),
        "explanation_hi": "'महबती मगना'—राजसी सुख भी स्वप्नवत् मानने वाला भक्त संसार में रहते हुए सर्वथा असंग रहता है।",
        "explanation_en": "Viewing even royal splendor as dream lets the absorbed lover remain detached amid the world.",
    },
    {
        "uid": "saami_mahabbat_be_014",
        "sloka_num": 122,
        "orig_sloka_num": 14,
        "sub_section": "Mahabbat (Be)",
        "book_page": 179,
        "pdf_page": 688,
        "variants_note": "fn.1 ṭhahu-ṭhahu husandī (mocking), fn.2 nezā (spear), fn.3 dhandho (trade); Part 2 Mahabbat (Be) #14",
        "lines_dev": [
            "महबती मतलबु, कहिंसां रखनि कीनकी,",
            "रहे जंहिंजे रूह में, रातियां ॾीहां रब्बु,",
            "चड़हिया ठह ठह कुंद ते, कती कलप कसबु,",
            "तोड़े लाए लोकु लक़बु, तां भी सम रहनि सामी चए।",
        ],
        "lines_roman": [
            "mahabatī matalabu, kahiṁsāṁ rakhani kīnakī,",
            "rahe jaṁhiṁje rūha meṁ, rātiyāṁ ɗīhāṁ rabbu,",
            "caṛhiyā ṭhaha ṭhaha kuṁda te, katī kalapa kasabu,",
            "toṛe lāe loku laqabu, tāṁ bhī sama rahani sāmī cae.",
        ],
        "hi": [
            "सच्चे प्रेमी किसी से कोई स्वार्थ नहीं रखते,",
            "जिनकी आत्मा में रात-दिन स्वयं परमात्मा बसता है।",
            "वे लोक-हँसी के बीच भी कल्पना के धंधे काटकर मानो शूल-शिखर पर हँसते-हँसते चढ़ गए,",
            "जगत भले ही ताने और उपाधियाँ दे, सामी कहते हैं, वे समभाव में रहते हैं।",
        ],
        "en": [
            "True lovers harbor no selfish claim on anyone,",
            "Because the Lord abides inside their spirit night and day.",
            "Cutting illusion's trade, they smile climbing straight onto the spear—",
            "Let crowds pin mocking titles on them, still they stay serene.",
        ],
        "poetic_hi": (
            "न रखें किसी से गरज वे जिनके मन में रब,\n"
            "रात-दिन भीतर वास करे प्रभु, कैसा लोक-तलब;\n"
            "कल्पना-धंधा काट हँसते चढ़े नेजे के वार—\n"
            "सामी ताने कितने हों, रहते सम निरंकार।"
        ),
        "poetic_en": (
            "No selfish errand moves the heart where God keeps steady reign,\n"
            "Day and night His presence leaves no room for petty gain.\n"
            "Cutting daydream business loose, they laugh up spear-tip height—\n"
            "Though gossips cast their labels, still they rest in even light."
        ),
        "explanation_hi": "'कुंद ते चड़हिया'—दुनिया की हँसी और कष्टों में भी आत्म-समता बनाए रखना सच्चे प्रेमी का साहस है।",
        "explanation_en": "Smiling even on a spear of ridicule shows love's unshakable inward poise.",
    },
    {
        "uid": "saami_mahabbat_be_015",
        "sloka_num": 123,
        "orig_sloka_num": 15,
        "sub_section": "Mahabbat (Be)",
        "book_page": 179,
        "pdf_page": 688,
        "variants_note": "fn.4 turiya pada (fourth state beyond duality); Part 2 Mahabbat (Be) #15",
        "lines_dev": [
            "महबती मधरी, बाणी बोलिनि बेहदी,",
            "वठे जन विसाह सां, गुर कों गिआन घड़ी,",
            "ॾिनाऊं आकास जान, तन में पदु तुरी,",
            "मेटी पली पुरी, सामाणा सामी चए।",
        ],
        "lines_roman": [
            "mahabatī madharī, bāṇī bolini behadī,",
            "vaṭhe jana visāha sāṁ, gura koṁ giāna ghaṛī,",
            "ɗināūṁ ākāsa jāna, tana meṁ padu turī,",
            "meṭī palī purī, sāmāṇā sāmī cae.",
        ],
        "hi": [
            "मधुर स्वभाव वाले प्रेमी असीम तत्व की वाणी बोलते हैं,",
            "जिन्होंने विश्वास के साथ गुरु से ज्ञान की घड़ी ग्रहण कर ली।",
            "उन्होंने इसी देह के भीतर आकाश-समान व्यापक तुरीया पद को देख लिया,",
            "और पाप-पुण्य के द्वैत मिटाकर, सामी कहते हैं, उसी में समा गए।",
        ],
        "en": [
            "Gentle lovers speak in tones drawn from the boundless realm,",
            "Receiving wisdom's hour from their Guru with steady trust.",
            "Right inside this body they sighted sky-like Turiya—",
            "Erasing petty splits, says Saami, they melted into One.",
        ],
        "poetic_hi": (
            "मधुर-भाषी प्रेमी बोलें बेहद की ही बान,\n"
            "पा गए श्रद्धा से गुरु-ज्ञान की घड़ी महान;\n"
            "देह में देखा आकाश-सा तुरीया पद असीम—\n"
            "सामी सब पहेली मिटा हो गए तन्मय भीम।"
        ),
        "poetic_en": (
            "Sweet-voiced lovers carry speech straight from the shoreless sky,\n"
            "Trusted with the Guru's hour where sleeping shadows fly.\n"
            "Inside this very frame they saw the sky-wide fourth estate—\n"
            "Erasing cramped divisions, says Saami, past the gate."
        ),
        "explanation_hi": "'पदु तुरी' (तुरीयावस्था)—जाग्रत, स्वप्न और सुषुप्ति से परे चौथा परम पद जो इसी देह में प्राप्त होता है।",
        "explanation_en": "Turiya—the fourth state beyond waking, dreaming, and sleep—is realized right inside this body.",
    },
    {
        "uid": "saami_mahabbat_be_016",
        "sloka_num": 124,
        "orig_sloka_num": 16,
        "sub_section": "Mahabbat (Be)",
        "book_page": 180,
        "pdf_page": 689,
        "variants_note": "fn.1 dabdabo/teja (radiance); Part 2 Mahabbat (Be) #16",
        "lines_dev": [
            "महबती मुशताक़, पासे थियनि न बीअ कों,",
            "ॾिठो जिन अखिन सां, दरसन जो दीमाकु,",
            "सदा रहनि सामी चए, परचिंता कों पाकु,",
            "बोलिनि अलइह वाकु, ऐनि अबेदु अलइती।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, pāse thiyani na bīa koṁ,",
            "ɗiṭho jina akhina sāṁ, darasana jo dīmāku,",
            "sadā rahani sāmī cae, paraciṁtā koṁ pāku,",
            "bolini alaiha vāku, aini abedu alaitī.",
        ],
        "hi": [
            "उत्कट प्रेमी कभी किसी दूसरे की ओर नहीं मुड़ते,",
            "जिन्होंने अपनी आँखों से दिव्य दर्शन का तेजस्वी वैभव देख लिया।",
            "सामी कहते हैं, वे पराई चिंता और द्वैत से सदा निर्मल रहते हैं,",
            "और साक्षात् अद्वैत, असीम और अलौकिक वाणी बोलते हैं।",
        ],
        "en": [
            "Ardent lovers never step aside toward another,",
            "Having sighted with their own eyes the majesty of vision.",
            "Forever clean of anxious worry, says Saami, they abide—",
            "Speaking rare and boundless words of direct non-duality.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी जाएं न दूजी किसी डगर,\n"
            "दर्शन का देखा तेज अपनी आँखों में भर;\n"
            "पर-चिंता से पाक रहें सामी सदा निशंक—\n"
            "बोलें अद्भुत बानी अबेद-असीम अकंक।"
        ),
        "poetic_en": (
            "Ardent lovers never drift toward a rival lane,\n"
            "Their own eyes caught the majesty where vision shines so plain.\n"
            "Washed clean of second-hand concern, says Saami, light they move—\n"
            "Speaking rare, unbounded truth no scholar can disprove."
        ),
        "explanation_hi": "'दरसन जो दीमाकु'—साक्षात् दर्शन का प्रताप मन से सारी चिंता हटाकर अद्वैत वाणी जगा देता है।",
        "explanation_en": "Direct sight's radiance clears worry and gives rise to fearless non-dual speech.",
    },
    {
        "uid": "saami_mahabbat_be_017",
        "sloka_num": 125,
        "orig_sloka_num": 17,
        "sub_section": "Mahabbat (Be)",
        "book_page": 180,
            "pdf_page": 689,
        "variants_note": "fn.2 diliyūṁ (hearts), fn.3 matalabu (desire); Part 2 Mahabbat (Be) #17",
        "lines_dev": [
            "महबती महबूब, पाणी वेहना कछ में,",
            "सामी परची पाण में, नितु खिलवत करनि खूब,",
            "लथी लाल पलंग ते, करी हिकु कलूब,",
            "ममता सान मतलूबु, रखनि न रतीअ जेतरी।",
        ],
        "lines_roman": [
            "mahabatī mahabūba, pāṇī vehanā kacha meṁ,",
            "sāmī paracī pāṇa meṁ, nitu khilavata karani khūba,",
            "lathī lāla palaṁga te, karī hiku kalūba,",
            "mamatā sāna matalūbu, rakhani na ratīa jetarī.",
        ],
        "hi": [
            "प्रेमी और प्रियतम मानो एक ही आलिंगन में पास-पास बैठते हैं,",
            "सामी कहते हैं, आत्म-बोध पाकर वे नित्य सुंदर एकांत-मिलन करते हैं।",
            "लाल पलंग पर बैठकर उन्होंने अपने हृदयों को एकरूप कर लिया,",
            "और ममता तथा स्वार्थ की इच्छा रत्ती भर भी नहीं रखते।",
        ],
        "en": [
            "Lover and Beloved sit tucked closely side by side,",
            "Knowing themselves, says Saami, they keep sweet solitude daily.",
            "Resting on the crimson couch, they fuse their hearts as one—",
            "Keeping not a single grain of pride or selfish wish.",
        ],
        "poetic_hi": (
            "प्रेमी और प्रीतम बैठें मानो एक ही पास,\n"
            "निज-परख से नित्य रचें सुंदर एकांत-वास;\n"
            "लाल पलंग पर दिल मिलाकर हुए एक-प्राण—\n"
            "ममता-मतलब तनिक न रखें रत्ती भर गुमान।"
        ),
        "poetic_en": (
            "Lover and Beloved sit tucked close inside one fold,\n"
            "Keeping daily solitude where quiet truth is told.\n"
            "Upon the crimson couch their hearts blend smoothly into one—\n"
            "Not a grain of claiming left beneath the rising sun."
        ),
        "explanation_hi": "'खिलवत' (अंतरंग एकांत) और 'करी हिकु कलूब' (एक हृदय)—यह निःस्वार्थ प्रेम के अद्वैत आलिंगन का बिंब है।",
        "explanation_en": "Inner solitude fuses two hearts into one, leaving zero room for selfish claiming.",
    },
]
