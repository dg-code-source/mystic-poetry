#!/usr/bin/env python3
"""Batch 5.7y: Upadesh Part 2 (Be) #1-15 (san_0570.pdf pp.499-503, book pp.279-283).

14 distinct crystal-clear slokas visually proofed at high resolution (#11 on
p.502 noted as near-identical print doublet of #9). Highlights: true monarch
in satsang (#1), temple & mosque both rest in your own support (#4), Creation
in Creator & Creator in Creation (#9/#11, #10), Shiva-Shakti inside this
body (#12), and mocking fake ash-smeared gluttons (#14).
"""
from __future__ import annotations

CHAPTER_ID = "upadesh"
CHAPTER_UID = "saami_ang_14_upadesh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_upadesh_b2_be_001",
        "sloka_num": 165,
        "orig_sloka_num": 1,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 279,
        "pdf_page": 499,
        "variants_note": "opens Upadesh Part 2 (Be)! clean high-res scan on san_0570.pdf p.499",
        "lines_dev": [
            "नकी खाउ, न भुख मरु, नकी जाॻु, न सुमु,",
            "नकी हारि, न हठु करि, अकी गिरुआ, न गुमु,",
            "मिली साध संगति सां, मतलबु करि मालूम,",
            "जंहिंजो हले हुकमु, सामी सोई पातशाहु।",
        ],
        "lines_roman": [
            "nakī khāu, n bhukha maru, nakī jāɠu, n sumu,",
            "nakī hāri, n haṭhu kari, akī giruā, n gumu,",
            "milī sādha saṁgati sāṁ, matlabu kari mālūma,",
            "jaṁhiṁjo hale hukamu, sāmī soī pātaśāhu.",
        ],
        "hi": [
            "न तो अति भोग कर और न ही भूखों मर, न ज़बरदस्ती जाग और न दिन भर सोता रह,",
            "न हिम्मत हार, न ज़िद कर, न गेरुआ वेश धरकर घमंड या गुमसुम हो;",
            "साधु-संगति में मिलकर जीवन का सच्चा मतलब जान ले—",
            "सामी कहते हैं, जिसका अपने मन पर हुक्म चलता है वही असली बादशाह है!",
        ],
        "en": [
            "Neither gorge nor starve yourself, neither force vigils nor sleep all day;",
            "Neither give up nor turn stubborn, nor strut in ochre robes;",
            "Sit in good company and discover what life is actually for—",
            "He whose word governs his own mind is the true emperor, says Saami!",
        ],
        "poetic_hi": (
            "न खा अति न भूख मर, न जाग-सुप्ति हठ,\n"
            "न हार न ज़िद गेरुआ पहन, न गुम हो जीवन-तट;\n"
            "साधु-संग मिल मतलब जान ले, सच्चा सार-निबाह—\n"
            "जिसका चले हुक्म मन पर, सामी वही पातशाह!"
        ),
        "poetic_en": (
            "Skip stuffing, skip starving, skip rigid sleep-fights too;\n"
            "Skip quitting, stubborn pride, and loud ochre robes brand-new.\n"
            "Keep saintly friends and figure out the point of drawing breath—\n"
            "Rule your own mind, says Saami, and wear the crown till death."
        ),
        "explanation_hi": "मध्यम मार्ग और साधु-संग से मन को वश में करने वाला ही सच्चा बादशाह है।",
        "explanation_en": "Skip extremes and ochre theatre; self-mastery earned in good company is real kingship.",
    },
    {
        "uid": "saami_upadesh_b2_be_002",
        "sloka_num": 166,
        "orig_sloka_num": 2,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 279,
        "pdf_page": 499,
        "variants_note": "clean high-res scan on san_0570.pdf p.499; mythic Anal bird soaring in sky",
        "lines_dev": [
            "परची पूरो पह, सामी ॾिनो सतिगुरुअ,",
            "अण हूंदी दरियाह जी, वह में बली न रुहु,",
            "उलटी अलख अभेद खे, लिनु सचीअ सां लहु,",
            "रातियूं ॾींहान रहु, अनल जान आकाश में।",
        ],
        "lines_roman": [
            "paracī pūro paha, sāmī ɗino satigurua,",
            "aṇa hūṁdī dariyāha jī, vaha meṁ balī n ruhu,",
            "ulaṭī alakha abheda khe, linu sacīa sāṁ lahu,",
            "rātiyūṁ ɗīṁhāna rahu, anala jāna ākāśa meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने प्रेमपूर्वक यही पूर्ण उपाय सिखा दिया:",
            "इस असत्य संसार रूपी दरिया के प्रवाह में भूलकर भी मत बह;",
            "अंदर उलटकर सच्ची लगन से उस अलख अभेद को प्राप्त कर ले—",
            "और रात-दिन अनल पक्षी की तरह ऊँचे आकाश में विहार करता रह!",
        ],
        "en": [
            "The True Guru lovingly shared this full strategy, says Saami:",
            "Refuse to drift away inside the stream of this unreal river;",
            "Turn back inward with sincere love to meet the undivided Unseen—",
            "And soar day and night high in sky like the mythic Anal bird!",
        ],
        "poetic_hi": (
            "सतिगुरु दीना पूरा पह, सामी सत्य-विचार,\n"
            "असत् दरिया की धार में, कभी न बह निज-यार;\n"
            "उलट अलख अभेद ले, सच्ची लगन लगाय—\n"
            "दिन-रात अनल पक्षी ज्यों, रहे गगन उड़ जाय!"
        ),
        "poetic_en": (
            "The Guru handed over the complete plan, crisp and plain:\n"
            "Don't wash away inside the tide of this unreal rain.\n"
            "Turn back inside with honest love to clasp the seamless One—\n"
            "Day and night like mythic Anal flying near the sun."
        ),
        "explanation_hi": "जगत-प्रवाह में न बहकर अंतर्मुखी होने वाला साधक अनल पक्षी की तरह आकाश में मुक्त रहता है।",
        "explanation_en": "Turn past the unreal river's drift and cruise sky-high like the fabled Anal bird.",
    },
    {
        "uid": "saami_upadesh_b2_be_003",
        "sloka_num": 167,
        "orig_sloka_num": 3,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 279,
        "pdf_page": 499,
        "variants_note": "clean scan on san_0570.pdf p.499; footnote 1 glosses grabbing/seizing",
        "lines_dev": [
            "सभु खे कालु क़हारु, मारी अची औचती,",
            "कनियों वञी कुआ में, जवानु बुढो अऔं बारु,",
            "छॾी तमअ तन धन जी, तूं भी थीअ तियारु,",
            "मतां करे इतबारु, सामी वहें सुवास तूं।",
        ],
        "lines_roman": [
            "sabhu khe kālu qahāru, mārī acī aucatī,",
            "kaniyoṁ vañī kuā meṁ, javānu buḍho aauṁ bāru,",
            "chaɗī tamaa tana dhana jī, tūṁ bhī thīa tiyāru,",
            "matāṁ kare itabāru, sāmī vaheṁ suvāsa tūṁ.",
        ],
        "hi": [
            "भयंकर काल अचानक आकर सबको एक दिन मार गिराता है,",
            "जवान, बूढ़े और बच्चे — सबको उठाकर अंधे कुएँ (क़ब्र) में डाल देता है;",
            "तन और धन का लालच छोड़कर तू भी समय से तैयार हो जा—",
            "सामी कहते हैं, अपनी साँसों पर झूठा भरोसा करके बेफ़िक्र मत बैठ!",
        ],
        "en": [
            "Crushing Death drops in unannounced and strikes down everyone,",
            "Tossing youth, elder, and child alike straight into the dark pit;",
            "Drop greed for flesh and coins—make yourself ready too!",
            "Stop banking blind confidence on your own breath, says Saami!",
        ],
        "poetic_hi": (
            "काल क़हार अचानक आ, मारे सब संसार,\n"
            "कुएँ डाले एक-से, जुवान-बूढ़ा-बार;\n"
            "तन-धन लालच छोड़ के, हो जा अभी तैयार—\n"
            "साँस का सामी इतबार कर, बैठ न हो लाचार!"
        ),
        "poetic_en": (
            "Ruthless Death steps unannounced to flatten young and old,\n"
            "Pitching child and graybeard down into the pit's dark fold.\n"
            "Drop greed for cash and breathing clay—get packed and ready now;\n"
            "Don't bet the farm on one more breath, says Saami, anyhow."
        ),
        "explanation_hi": "मृत्यु किसी उम्र की प्रतीक्षा नहीं करती; तन-धन का मोह त्याग सजग रहना चाहिए।",
        "explanation_en": "Death spares neither child nor elder; pack light of greed and never gamble on breath.",
    },
    {
        "uid": "saami_upadesh_b2_be_004",
        "sloka_num": 168,
        "orig_sloka_num": 4,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 280,
        "pdf_page": 500,
        "variants_note": "clean scan on san_0570.pdf p.500; iconic temple-and-mosque unity line!",
        "lines_dev": [
            "राम मिलण जी रीति, सामी ॾसे सतिगुरुअ,",
            "अनीथ वाक अगम जी, पोरी रखु बोलीअ,",
            "छॾी भेद भरम खे, जाॻी अवसरु जीति,",
            "ॾेहरो अऔं मसीति, आहे तुंहिंजे आसरे।",
        ],
        "lines_roman": [
            "rāma milaṇa jī rīti, sāmī ɗase satigurua,",
            "anītha vāka agama jī, porī rakhu bolīa,",
            "chaɗī bheda bharama khe, jāɠī avasaru jīti,",
            "ɗeharo aauṁ masīti, āhe tuṁhiṁje āsare.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने राम से मिलने की सच्ची रीति समझा दी:",
            "उस अखंड अगम्य वाणी को पूरे विश्वास से अपने मन में संजोकर रख;",
            "सारे भेद और भ्रम छोड़कर जाग और इस अनमोल अवसर को जीत ले—",
            "क्योंकि मंदिर और मस्जिद — दोनों ही तेरे अपने ही सहारे टिके हुए हैं!",
        ],
        "en": [
            "The True Guru shared the real art of meeting Ram, says Saami:",
            "Keep that undivided, unreachable word treasured in your chest;",
            "Drop every split and haze, wake up, and seize this living hour—",
            "Both temple and mosque stand solely upon your own support!",
        ],
        "poetic_hi": (
            "राम-मिलन की रीति वह, सामी सतगुरु दीन्ह,\n"
            "अखंड अगम वाणी सही, हृदय बाँध प्रवीन;\n"
            "भेद-भ्रम सब छोड़कर, जाग जीत ले वक़्त—\n"
            "देहरा और मसीत दोनों, तेरे आसरे सख़्त!"
        ),
        "poetic_en": (
            "The Guru laid out plain how to meet Ram right on the spot:\n"
            "Keep that unbroken timeless word tucked warm in inner thought.\n"
            "Clear error out, wake sharp, and win the hour while it glows—\n"
            "Both temple spire and mosque dome rest on you alone."
        ),
        "explanation_hi": "मंदिर और मस्जिद दोनों का मूल आधार मनुष्य के भीतर का एक ही चेतन ब्रह्म है।",
        "explanation_en": "Temple and mosque hold no rivalry—both rest directly upon the same aware Self inside you.",
    },
    {
        "uid": "saami_upadesh_b2_be_005",
        "sloka_num": 169,
        "orig_sloka_num": 5,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 280,
        "pdf_page": 500,
        "variants_note": "clean high-res scan on san_0570.pdf p.500",
        "lines_dev": [
            "नकी खाउ, न भुख मरु, नकी जाॻु, न सुमु,",
            "नकी तियाॻु, न गिरहणु करि, नकी विहु, न घुमु,",
            "आहे जंहिंजे आसरे, सो सामी करि मालूम,",
            "गियान सूरज री गुमु, अविद्या ऊंधहि न थी।",
        ],
        "lines_roman": [
            "nakī khāu, n bhukha maru, nakī jāɠu, n sumu,",
            "nakī tiyāɠu, n girahaṇu kari, nakī vihu, n ghumu,",
            "āhe jaṁhiṁje āsare, so sāmī kari mālūma,",
            "giyāna sūraja rī gumu, avidiyā ūṁdhahi n thī.",
        ],
        "hi": [
            "न अति भोग कर न भूखों मर, न ज़बरदस्ती जाग न सोता रह,",
            "न दिखावे का त्याग कर न संग्रह, न स्थिर बैठ रह न व्यर्थ घूमता फिर;",
            "सामी कहते हैं, बस उस आधार को जान ले जिस पर सब कुछ टिका है—",
            "क्योंकि ज्ञान-सूर्य के बिना अविद्या का अँधेरा कभी दूर नहीं होता!",
        ],
        "en": [
            "Neither gorge nor starve, neither force sleepless nights nor doze all day;",
            "Neither brag of renouncing nor hoard, neither freeze nor roam lost;",
            "Simply know the One supporting everything, says Saami—",
            "Without the sun of wisdom, ignorance's dark never clears!",
        ],
        "poetic_hi": (
            "न अति खा न भूख मर, न जाग-निद्रा धार,\n"
            "न त्याग न संग्रह कर, न बैठा घूम अपार;\n"
            "जिसके आसरे सब टिका, सामी सो जान ले—\n"
            "ज्ञान-सूर्य बिन कभी नहीं, अविद्या-तिमिर ढले!"
        ),
        "poetic_en": (
            "No gorging, no starving, no extreme sleep or forced pace;\n"
            "No showy giving-up, no hoarding, no frantic endless chase.\n"
            "Just spot the single Ground supporting all that stands around—\n"
            "Without wisdom's rising sun, night holds the open ground."
        ),
        "explanation_hi": "सभी अतिवादों से ऊपर उठकर एकमात्र आधार-तत्व को पहचानना ही अविद्या-निवारण का सूर्य है।",
        "explanation_en": "Skip extremes of diet, posture, or vow; only wisdom's sun disperses ignorance's dark.",
    },
    {
        "uid": "saami_upadesh_b2_be_006",
        "sloka_num": 170,
        "orig_sloka_num": 6,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 280,
        "pdf_page": 500,
        "variants_note": "clean high-res scan on san_0570.pdf p.500",
        "lines_dev": [
            "सतिगुरु सहज शियाउ, ॾिनो इशारो अनीती,",
            "सामी समझे तंहिंखे, न की कॾु न पा,",
            "पूरनु ॼाणी पाणखे, चिंता सभु चुका,",
            "भानवीं राजु कमा, भानवीं बनु परसन थी।",
        ],
        "lines_roman": [
            "satiguru sahaja śiyāu, ɗino iśāro anītī,",
            "sāmī samajhe taṁhiṁkhe, n kī kaɗu n pā,",
            "pūranu ʝāṇī pāṇakhe, ciṁtā sabhu cukā,",
            "bhānavīṁ rāju kamā, bhānavīṁ banu parasana thī.",
        ],
        "hi": [
            "सद्गुरु ने उस सहज सत्य की ओर एक अखंड इशारा भर कर दिया,",
            "सामी कहते हैं, उसे समझकर फिर न कुछ जोड़ने को है न कुछ निकालने को;",
            "अपने-आपको पूर्ण जानकर सारी चिंताएँ समाप्त कर दे—",
            "फिर चाहे राज-काज कर चाहे प्रसन्न होकर जंगल में रह, सब बराबर है!",
        ],
        "en": [
            "The True Guru flashed one undivided hint toward effortless Reality;",
            "Once understood, nothing needs adding or peeling off, says Saami—",
            "Knowing yourself whole, settle every anxious thought for good:",
            "Rule a kingdom if you wish, or roam the forest smiling free!",
        ],
        "poetic_hi": (
            "सतगुरु सहज सत्य का, दिया इशारो एक,\n"
            "न कुछ काढ़ न पा सामी, समझ यही विवेक;\n"
            "पूरण जान स्वयं खे, चिंता सकल मिटाय—\n"
            "चाहे राज कमा तू, चाहे वन खुश जाय!"
        ),
        "poetic_en": (
            "One seamless finger-point lit up the effortless Real straight;\n"
            "Add zero props and strip zero parts—just see it whole and great.\n"
            "Know yourself complete and pay each anxious debt in full—\n"
            "Then wear a crown or walk the woods, serene and joyful."
        ),
        "explanation_hi": "आत्म-पूर्णता के बोध के बाद गृहस्थ-राज हो या वनवास, हर स्थिति में एक ही प्रसन्नता रहती है।",
        "explanation_en": "Once wholeness is known, kingdom and forest carry identical cheerful freedom.",
    },
    {
        "uid": "saami_upadesh_b2_be_007",
        "sloka_num": 171,
        "orig_sloka_num": 7,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 281,
        "pdf_page": 501,
        "variants_note": "clean scan on san_0570.pdf p.501; footnote 1 glosses restlessly wandering",
        "lines_dev": [
            "सतिगुरु ॻाल्ह सरलि, ॿुधाई बालक चवे,",
            "नकी खाउ, न भुख मरु, नकी रोउ, न खिलु,",
            "नकी विहु, गुफा में, नकी चलु बि चलु,",
            "ममता मिटाई मिलु, सुतह सिदि सरूप सां।",
        ],
        "lines_roman": [
            "satiguru ɠālha sarali, ɓudhāī bālaka cave,",
            "nakī khāu, n bhukha maru, nakī rou, n khilu,",
            "nakī vihu, guphā meṁ, nakī calu bi calu,",
            "mamatā miṭāī milu, sutaha sidi sarūpa sāṁ.",
        ],
        "hi": [
            "सद्गुरु ने बालक की तरह सरल और सीधी बात समझाकर कह दी:",
            "न अति खा न भूखों मर, न विलाप कर न अट्टहास में बह;",
            "न गुफा में छिपकर बैठ रह न चंचल बन दर-दर भटक—",
            "बस मन की ममता मिटाकर स्वयं-सिद्ध स्वरूप से सीधे मिल जा!",
        ],
        "en": [
            "Simple as a child, the True Guru laid out the plain truth:",
            "Neither gorge nor starve, neither burst into sobs nor giddy laughs;",
            "Neither hide away inside a cave nor sprint around distracted—",
            "Simply wipe out clinging and meet self-proven Being directly!",
        ],
        "poetic_hi": (
            "सतगुरु सीधी बात कही, सरल बाल-बयान,\n"
            "न खा-भूख न रो-हँस, न दोनों के अभिमान;\n"
            "गुफा न बैठ न चंचल घूम, केवल धरो विवेक—\n"
            "ममता मिटा सरूप मिल, स्वतः सिद्ध वह एक!"
        ),
        "poetic_en": (
            "Plain as a child, the Guru cut straight past all solemn schemes:\n"
            "Skip gorging, starving, loud sobs, and wild laughing extremes.\n"
            "Skip cave-retreats and restless tramping round the dusty track—\n"
            "Just drop clinging and greet your own self-proven Being back."
        ),
        "explanation_hi": "गुफा-वास या चंचल भटकाव नहीं, ममता मिटाकर सहज रूप से स्वरूप में मिलना ही सरलतम उपदेश है।",
        "explanation_en": "Skip caves and frantic tours; clearing clinging meets Being straight where you stand.",
    },
    {
        "uid": "saami_upadesh_b2_be_008",
        "sloka_num": 172,
        "orig_sloka_num": 8,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 281,
        "pdf_page": 501,
        "variants_note": "clean high-res scan on san_0570.pdf p.501",
        "lines_dev": [
            "ॾींदो सचु न जाइ, जॾी लॾी कूड़ खे,",
            "परचिनु ॼाणी पाणखे, फाहीअ मंझि न फाह,",
            "अथे माया मोह जी, बेहद डाढी बाह,",
            "पंड मथी तूं लाह, त सुखी थिएं सामी चए।",
        ],
        "lines_roman": [
            "ɗīṁdo sacu n jāi, jaɗī laɗī kūṛa khe,",
            "paracinu ʝāṇī pāṇakhe, phāhīa maṁjhi n phāha,",
            "athe māyā moha jī, behada ḍāḍhī bāha,",
            "paṁḍa mathī tūṁ lāha, ta sukhī thieṁ sāmī cae.",
        ],
        "hi": [
            "यदि तू झूठ का बोझ लादे रखेगा तो सच्चाई तुझे कभी नहीं मिलेगी,",
            "अपनी असली पहचान जानकर व्यर्थ के फंदे में मत फँस;",
            "माया और मोह की आग बहुत ही प्रचंड और दाहक है—",
            "सिर से यह बोझीली गठरी उतार फेंक, तभी सुखी हो पाएगा, सामी कहते हैं!",
        ],
        "en": [
            "Truth refuses to settle where falsehood stays loaded up;",
            "Know yourself clearly and refuse to step into the snare;",
            "The fire of maya and clinging burns fierce and boundless—",
            "Lift that bundle right off your head and live happy, says Saami!",
        ],
        "poetic_hi": (
            "झूठ लदे सच ना मिले, कभी किसी भी ठौर,\n"
            "अपनी पहचान जान ले, फंदे न फँस बभौर;\n"
            "माया-मोह की आग है, बेहद डाढ़ी जान—\n"
            "सिर से गठरी लाह सामी, पा ले सुख महान!"
        ),
        "poetic_en": (
            "Truth skips the porch stacked high with bales of polished lies;\n"
            "Know who you are before the snare loops tight before your eyes.\n"
            "Maya and clinging scorch like wild unbridled summer flame—\n"
            "Drop that bundle off your crown and smile past every claim."
        ),
        "explanation_hi": "झूठ और मोह की भारी गठरी सिर पर रखे रहने से दुख बढ़ता है; उसे उतारते ही सुख मिलता है।",
        "explanation_en": "Unload falsehood off the crown to step out of maya's fierce heat into ease.",
    },
    {
        "uid": "saami_upadesh_b2_be_009",
        "sloka_num": 173,
        "orig_sloka_num": 9,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 281,
        "pdf_page": 501,
        "variants_note": "clean scan on san_0570.pdf p.501; #11 on p.502 is near-identical doublet differing only in उलटी ॾिसु अखिनि सां",
        "lines_dev": [
            "हज़ारनि जी हिक, ॻाल्ह ॿुधाई सतिगुरुअ,",
            "ख़लक़ वसे ख़ालिक़ में, ख़ालिक़ु मंझि ख़लक़,",
            "पेही ॾिसु परतीति सां, सामी रखी सिक,",
            "कोह चपें तो झख, दरि दरि दीवाननि जान।",
        ],
        "lines_roman": [
            "hazārani jī hika, ɠālha ɓudhāī satigurua,",
            "ḵẖalaqa vase ḵẖāliqa meṁ, ḵẖāliqu maṁjhi ḵẖalaqa,",
            "pehī ɗisu paratīti sāṁ, sāmī rakhī sika,",
            "koha capeṁ to jhakha, dari dari dīvānani jāna.",
        ],
        "hi": [
            "सद्गुरु ने हज़ारों बातों का निचोड़ बस एक ही वाक्य में कह दिया:",
            "सारी सृष्टि स्रष्टा में बसती है और स्रष्टा पूरी सृष्टि के भीतर बसा है;",
            "सामी कहते हैं, सच्ची लगन और विश्वास से अपने भीतर पैठकर देख ले—",
            "वरना दर-दर दीवानों की तरह व्यर्थ झक क्यों मारता फिरता है?",
        ],
        "en": [
            "The True Guru boiled a thousand lessons down to one sentence:",
            "Creation lives inside the Creator, and the Creator inside creation!",
            "Step indoors with longing and trust to see it, says Saami—",
            "Why rave door-to-door like lost beggars chasing shadows?",
        ],
        "poetic_hi": (
            "हज़ार बातों की इक कही, सतगुरु सार-विचार,\n"
            "ख़लक़ बसे ख़ालिक़ बीच, ख़ालिक़ ख़लक़-मझार;\n"
            "पैठ परख विश्वास-सिक, सामी भीतर देख—\n"
            "दर-दर झक क्यों मारता, दीवानों के भेख!"
        ),
        "poetic_en": (
            "The Guru packed a thousand books inside a single line:\n"
            "The Maker dwells inside the made, the made inside the Shrine.\n"
            "Walk inward lit by longing's trust and test it on the spot—\n"
            "Quit raving door to door outside complaining of your lot."
        ),
        "explanation_hi": "हज़ारों उपदेशों का सार एक ही है: ख़ालिक़ और ख़लक़ परस्पर ओतप्रोत हैं—भीतर विश्वास से देख।",
        "explanation_en": "One line sums a thousand sermons: Creator and cosmos interpenetrate right here.",
    },
    {
        "uid": "saami_upadesh_b2_be_010",
        "sloka_num": 174,
        "orig_sloka_num": 10,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 282,
        "pdf_page": 502,
        "variants_note": "clean high-res scan on san_0570.pdf p.502",
        "lines_dev": [
            "सतिगुरु सहज शियाउ, कियो उपदेसु अनीती,",
            "रखी विसाहु वचन ते, न की कॾु न पा,",
            "पाणु वराई पाण में, सामी सम लिनु ला,",
            "त ख़लक़ मंझि ख़ुदा, ॾिसीन ख़लक़ ख़ुदा में।",
        ],
        "lines_roman": [
            "satiguru sahaja śiyāu, kiyo upadesu anītī,",
            "rakhī visāhu vacana te, n kī kaɗu n pā,",
            "pāṇu varāī pāṇa meṁ, sāmī sama linu lā,",
            "ta ḵẖalaqa maṁjhi ḵẖudā, ɗisīna ḵẖalaqa ḵẖudā meṁ.",
        ],
        "hi": [
            "सद्गुरु ने उस सहज सत्य की अखंड शिक्षा देते हुए कहा:",
            "वचन पर पूरा विश्वास रखकर न उसमें कुछ निकाल और न ही कुछ जोड़;",
            "सामी कहते हैं, अपने-आपको अपने-आप में लीन कर समभाव से लगन लगा—",
            "तो तुझे ख़लक़ के भीतर ख़ुदा और ख़ुदा के भीतर पूरी ख़लक़ दिखाई देगी!",
        ],
        "en": [
            "Pointing toward effortless Truth, the True Guru taught one unbroken rule:",
            "Trust the word whole—add nothing to it, shave nothing off!",
            "Fold yourself back into Self with even longing, says Saami—",
            "And spot God inside creation, and creation inside God!",
        ],
        "poetic_hi": (
            "सतगुरु सहज सत्य का, दिया अखंड उपदेश,\n"
            "वचन पर विश्वास धर, कुछ न जोड़ न शेष;\n"
            "आपा आप समेट ले, सामी सम-लगन ला—\n"
            "ख़लक़ बीच ख़ुदा दिखे, ख़लक़ बीच ख़ुदा!"
        ),
        "poetic_en": (
            "Keep faith intact, the Guru spoke, past any extra tweak—\n"
            "Add zero props and pare no edge from truth you came to seek.\n"
            "Fold self right back in balanced love, says Saami, clear and broad:\n"
            "Creation shines inside of God, and God inside the clod."
        ),
        "explanation_hi": "गुरु-वचन पर अविचल निष्ठा रखते ही सृष्टि और ईश्वर का पारस्परिक अभेद प्रत्यक्ष हो जाता है।",
        "explanation_en": "Unedited trust in Guru-wisdom reveals God inside creation and creation inside God.",
    },
    {
        "uid": "saami_upadesh_b2_be_012",
        "sloka_num": 175,
        "orig_sloka_num": 12,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 282,
        "pdf_page": 502,
        "variants_note": "clean scan on san_0570.pdf p.502; #11 noted in #9 as print doublet; Shiva-Shakti inside body",
        "lines_dev": [
            "आतम परापति, कोल्हे पूरन पद में,",
            "कोड़िनि में को हिकड़ो, ब्रह्मी पहुचे तपि,",
            "मिटी जंहिंजी मन मूं, सामी ममता मति,",
            "सुतह शिव सकति, ॾिसी पांहिंजी डिल में।",
        ],
        "lines_roman": [
            "ātama parāpati, kolhe pūrana pada meṁ,",
            "koṛini meṁ ko hikaṛo, brahmī pahuce tapi,",
            "miṭī jaṁhiṁjī mana mūṁ, sāmī mamatā mati,",
            "sutaha śiva sakati, ɗisī pāṁhiṁjī ḍila meṁ.",
        ],
        "hi": [
            "पूर्ण पद में आत्म-प्राप्ति भला किसे सरलता से मिली है?",
            "करोड़ों में कोई एक विरला ही तप-साधना से ब्रह्म-पद तक पहुँच पाता है;",
            "सामी कहते हैं, जिसके मन से ममता की बुद्धि पूरी तरह मिट चुकी हो—",
            "वह स्वयं अपने शरीर के भीतर ही शिव और शक्ति का अखंड मिलन देख लेता है!",
        ],
        "en": [
            "How rare it is to stand complete inside Self-realization!",
            "One soul in ten million arrives home at the door of Brahman;",
            "Once clinging thought dissolves clean off the mind, says Saami—",
            "They behold Shiva and Shakti shining united right inside their own frame!",
        ],
        "poetic_hi": (
            "आतम-प्राप्ति पूरण पद, कठिन सहज न पाय,\n"
            "करोड़ों में कोउ इक ही, ब्रह्म-ठौर तपि जाय;\n"
            "ममता मिटे मन थकी, सामी निश्चय जान—\n"
            "स्वतः शिव-सकति लखे, निज-डिल बीच समान!"
        ),
        "poetic_en": (
            "Who stands unlocked inside the whole completion of the Self?\n"
            "One soul among ten million climbs past ego's narrow shelf.\n"
            "Once clinging fades away from thought, says Saami, clear and still—\n"
            "Shiva and Shakti shine as one inside this body's hill."
        ),
        "explanation_hi": "ममता-रहित विरले ब्रह्मज्ञानी को अपनी ही देह में शिव और शक्ति का अभेद दिखाई देता है।",
        "explanation_en": "Free of clinging, the rare seeker finds Shiva and Shakti united inside the body.",
    },
    {
        "uid": "saami_upadesh_b2_be_013",
        "sloka_num": 176,
        "orig_sloka_num": 13,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 283,
        "pdf_page": 503,
        "variants_note": "clean high-res scan on san_0570.pdf p.503",
        "lines_dev": [
            "जंहिंखे जताऊं, अची समुझ सरूप जी,",
            "सजणु आहे साम्हों, तंहिंखे तताऊं,",
            "चोलो चेतन रंग में, रहसि वताऊं,",
            "इअं अताऊं, सालिकनि सामी चए।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe jatāūṁ, acī samujha sarūpa jī,",
            "sajaṇu āhe sāmhoṁ, taṁhiṁkhe tatāūṁ,",
            "colo cetana raṁga meṁ, rahasi vatāūṁ,",
            "iaṁ atāūṁ, sālikani sāmī cae.",
        ],
        "hi": [
            "जिन्हें अपने स्वरूप की सच्ची समझ आकर जाग्रत हो गई,",
            "उन्हें प्यारा साजन बिल्कुल ठीक सामने ही दिखाई पड़ता है;",
            "चेतन के रंग में अपना चोला रँगकर वे प्रसन्नचित्त विचरते हैं—",
            "सामी कहते हैं, सच्चे साधकों को यही परम देन मिलती रहती है!",
        ],
        "en": [
            "To those whom understanding of true Being wakes and greets,",
            "The Beloved stands straight out in front, unmistakable;",
            "Wearing a tunic dyed bright in Consciousness, they stroll in joy—",
            "Such is the generous gift true travelers receive, says Saami!",
        ],
        "poetic_hi": (
            "जिसको आई समझ वह, निज-सरूप-पहचान,\n"
            "सजन खड़ा सन्मुख उसे, दिखे अखंड-सुजान;\n"
            "चेतन-रंग चोलो रँग, खुश-मन फिरें निशंक—\n"
            "सामी यही अता हुई, सालिक-संत-अंक!"
        ),
        "poetic_en": (
            "Whoever wakes to recognize pure Being's native art,\n"
            "Spots the Beloved waiting plain right out before the heart.\n"
            "Clad in a robe steeped deep in Consciousness, they walk in cheer—\n"
            "Such is the quiet prize, says Saami, pilgrims gather here."
        ),
        "explanation_hi": "स्वरूप-बोध जगते ही साधक चेतन-रंग में रँगा हुआ सदा प्रियतम के सामीप्य में विचरता है।",
        "explanation_en": "Knowing Being dyes daily life in gladness right out in front of the Friend.",
    },
    {
        "uid": "saami_upadesh_b2_be_014",
        "sloka_num": 177,
        "orig_sloka_num": 14,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 283,
        "pdf_page": 503,
        "variants_note": "clean scan on san_0570.pdf p.503; biting satire of hypocritical ash-smeared ascetics",
        "lines_dev": [
            "घर जो करे ज़ियानु, माउ मारी तंहिं शरम जी,",
            "अहो अवधूतनि जो, सामी समुझ गियानु,",
            "मथी लाई लिंग खे, खाउ पेरा पकवानु,",
            "जाॻी ॾिसु जहानु, आहे कंहिंजे आसरे।",
        ],
        "lines_roman": [
            "ghara jo kare ziyānu, māu mārī taṁhiṁ śarama jī,",
            "aho avadhūtani jo, sāmī samujha giyānu,",
            "mathī lāī liṁga khe, khāu perā pakavānu,",
            "jāɠī ɗisu jahānu, āhe kaṁhiṁje āsare.",
        ],
        "hi": [
            "जो घर-परिवार बर्बाद करे और लाज-शरम को मारकर बैठा रहे,",
            "सामी कहते हैं, भला इसे तुम अवधूतों का ज्ञान समझते हो क्या?",
            "शरीर पर राख मलकर बस पेड़े और पकवान उड़ाते फिरते हैं—",
            "अरे जागकर देख, यह सारा संसार वास्तव में किसके सहारे टिका है!",
        ],
        "en": [
            "Wrecking one's household and burying shame dead in the dirt—",
            "Call that the wisdom of true avadhuts? asks Saami!",
            "Smearing ashes across the skin just to gobble rich sweets—",
            "Wake up and see who actually holds the entire world together!",
        ],
        "poetic_hi": (
            "घर का करे नुक़सान जो, लाज-शरम दफनाय,\n"
            "अवधूतों का ज्ञान यही, सामी कहा न जाय;\n"
            "भस्म लगा देह पर, खाए पेड़े-पकवान—\n"
            "जाग देख जग किस आसरे, टिका है भगवान!"
        ),
        "poetic_en": (
            "Wrecking a home and burying shame beneath a solemn grin—\n"
            "Do you call that mystic wisdom or just laziness dressed thin?\n"
            "Dusting the limbs in ash while hunting platters piled with sweets—\n"
            "Wake up and spot whose quiet strength upholds these living streets."
        ),
        "explanation_hi": "परिवार उजाड़कर भस्म-आडंबर और पकवान-लोभ में लिप्त पाखंडियों पर सामी का तीखा व्यंग्य है।",
        "explanation_en": "Saami mocks false ascetics who abandon duty and smear ash merely to feast on sweets.",
    },
    {
        "uid": "saami_upadesh_b2_be_015",
        "sloka_num": 178,
        "orig_sloka_num": 15,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 283,
        "pdf_page": 503,
        "variants_note": "clean high-res scan on san_0570.pdf p.503",
        "lines_dev": [
            "निश्चो ॾेई लिनु, सामी चियो सतिगुरुअ,",
            "बन्ही ॾिठी पाणखे, नाहक़ु कपु म किजु,",
            "उलटी ॾिसु अखिनि सां, सुतह सिदि सूरजु,",
            "सारो बाग़ु सब्ज़ु, कियो जंहिं करुणा सां।",
        ],
        "lines_roman": [
            "niśco ɗeī linu, sāmī ciyo satigurua,",
            "banhī ɗiṭhī pāṇakhe, nāhaqu kapu ma kiju,",
            "ulaṭī ɗisu akhini sāṁ, sutaha sidi sūraju,",
            "sāro bāġu sabzu, kiyo jaṁhiṁ karuṇā sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने पक्का निश्चय देकर लगन जगा दी:",
            "ख़ुद को बंधन में बाँधा हुआ देखकर व्यर्थ ही चीख़-पुकार और झगड़ा मत कर;",
            "आँखों को भीतर उलटकर उस स्वयं-सिद्ध सूरज को देख—",
            "जिसने अपनी करुणा से यह सारा हरा-भरा बाग़ (सृष्टि) सजाया है!",
        ],
        "en": [
            "Steadying certainty inside longing, the Guru spoke, says Saami:",
            "Stop cutting yourself in panic pretending to be trapped!",
            "Turn your eyes inward to behold that self-lit Sun—",
            "Whose tender mercy keeps this entire garden green!",
        ],
        "poetic_hi": (
            "निश्चय दे लगन जगा, सतगुरु सामी बोल,\n"
            "बंधा मान आपा न कर, व्यर्थ झगड़ा-डोल;\n"
            "उलट नयन देख ले, स्वतः सिद्ध वह भानु—\n"
            "करुणा से हरा भरा किया, सारा बाग़ जहानु!"
        ),
        "poetic_en": (
            "Rooting firm trust in longing's core, the Guru made it clear:\n"
            "Stop slashing chains that never wrapped around your freedom here.\n"
            "Turn eyes back in and meet the self-lit Sun beyond compare—\n"
            "Whose mercy keeps the whole green garden blooming everywhere."
        ),
        "explanation_hi": "व्यर्थ का भय छोड़कर करुणामय स्वयं-सिद्ध सूर्य को देखने से सारा जीवन हरा-भरा हो जाता है।",
        "explanation_en": "Turn inward past panic to meet the merciful Sun keeping the whole garden lush.",
    },
]
