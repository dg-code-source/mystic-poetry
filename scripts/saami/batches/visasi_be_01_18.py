#!/usr/bin/env python3
"""Batch 5.5c: Visasi (Be) #1-18 (san_0570.pdf pp.205-210, book pp.190-195).

Chapter sloka_num: 40..57 (orig_sloka_num: 1..18 under sub_section 'Visasi (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "visasi"
CHAPTER_UID = "saami_ang_02_visasi"

SLOKAS: list[dict] = [
    {
        "uid": "saami_visasi_be_001",
        "sloka_num": 40,
        "orig_sloka_num": 1,
        "sub_section": "Visasi (Be)",
        "book_page": 190,
        "pdf_page": 205,
        "variants_note": "opens Visasi (Be); fn.1 सुकियात = अहो साॻियो (the very same)",
        "lines_dev": [
            "सफ़ाई साधुनि, संत चवनि सुॻियात जो,",
            "समुझे को सामी सचो, विसासी वचनु,",
            "जाॻी ॾिसे जोति में, परमेसरु पूरनु,",
            "मेटी सभु मननु, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "saphāī sādhuni, saṁta cavani suɠiyāta jo,",
            "samujhe ko sāmī saco, visāsī vacanu,",
            "jāɠī ɗise joti meṁ, paramesaru pūranu,",
            "meṭī sabhu mananu, māṇe mauja mukati jī.",
        ],
        "hi": [
            "साधुओं की निर्मलता और सत्य-ज्ञान की ही बात संतजन कहते हैं,",
            "सामी कहते हैं, कोई सच्चा विश्वासी ही इस वचन का मर्म समझता है—",
            "जागकर वह एक ही ज्योति के भीतर पूर्ण परमेश्वर को देख लेता है,",
            "और सारे मन-चिंतन मिटाकर मुक्ति की सहज मौज भोगता है।",
        ],
        "en": [
            "Saints speak of the clarity and true knowing of holy ones,",
            "Only a faithful seeker grasps this genuine word, says Saami;",
            "Waking, he beholds the Complete Lord shining inside one Flame—",
            "Silencing every anxious scheme to revel in release.",
        ],
        "poetic_hi": (
            "साधु की सफ़ाई और सच-ज्ञान ही संत कहें,\n"
            "कोई सच्चा विश्वासी सामी यह वचन समझे;\n"
            "जागकर एक जोत में पूर्ण प्रभु लख ले—\n"
            "सब सोच मिटा मुक्ति की मौज में जीए!"
        ),
        "poetic_en": (
            "Saints praise spotless clarity and wisdom straight and clean,\n"
            "Grasped by a trusting listener where truth is clearly seen.\n"
            "Waking, he sees the Complete Lord shining in one Flame—\n"
            "Hushing mental chatter to rest free of every claim."
        ),
        "explanation_hi": "'विसासी (बे)' का आरंभ ही साफ़-सुथरे विश्वास से होता है—ज्योति में पूर्ण परमेश्वर दिखते ही मन की उधेड़बुन शांत हो जाती है।",
        "explanation_en": "Opening Visasi (Be): seeing the Complete Lord in one Flame hushes restless reasoning.",
    },
    {
        "uid": "saami_visasi_be_002",
        "sloka_num": 41,
        "orig_sloka_num": 2,
        "sub_section": "Visasi (Be)",
        "book_page": 190,
        "pdf_page": 205,
        "variants_note": "line 4 faint mid-glyphs clearly confirmed via formulaic parallel ('जोति ॾिसनि जॻदीस जी')",
        "lines_dev": [
            "सुत सिध साई, वारी विसासिनि जी,",
            "जिनि सभु समुझ सां, परख पचाई,",
            "सुखी थिया सामी चए, अम्रितु फलु खाई,",
            "सभ में समाई, जोति ॾिसनि जॻदीस जी।",
        ],
        "lines_roman": [
            "suta sidha sāī, vārī visāsini jī,",
            "jini sabha samujha sāṁ, parakha pacāī,",
            "sukhī thiyā sāmī cae, amritu phalu khāī,",
            "sabha meṁ samāī, joti ɗisani jaɠadīsa jī.",
        ],
        "hi": [
            "मैं उन विश्वासियों की शुद्ध-सिद्ध कृपा-छाया पर न्योछावर हूँ,",
            "जिन्होंने पूर्ण समझ से सच्ची परख को भीतर पचा-साध लिया,",
            "सामी कहते हैं, वे अमर अमृत-फल चखकर सदा सुखी हो गए—",
            "और सबमें समाई हुई जगदीश की ज्योति के दर्शन करते हैं!",
        ],
        "en": [
            "I bow in praise to the pure shelter of trusting souls,",
            "Who digested true discernment deeply through clear insight;",
            "Tasting the immortal fruit of nectar, they grew joyful, says Saami—",
            "Seeing the Lord's single Flame filling everything!",
        ],
        "poetic_hi": (
            "विश्वासियों की शुद्ध छांव पर वारी जाऊँ,\n"
            "जिन्होंने समझ से परख भीतर पचा ली;\n"
            "अमृत-फल खा सामी सदा सुखी हो गए—\n"
            "सब में समाई जगदीश की जोत देख ली!"
        ),
        "poetic_en": (
            "Bless the serene shelter of hearts anchored deep in trust,\n"
            "Digesting clear discernment till every doubt turns dust.\n"
            "Tasting nectar's timeless fruit, they shine with steady peace—\n"
            "Seeing the Lord's one Flame fill all without cease."
        ),
        "explanation_hi": "'परख पचाई'—ज्ञान को केवल पढ़ना नहीं, पचा लेना ही अमृत-फल चखाकर सर्वत्र जगदीश-ज्योति दिखाता है।",
        "explanation_en": "Digesting discernment turns knowledge into living nectar glowing everywhere.",
    },
    {
        "uid": "saami_visasi_be_003",
        "sloka_num": 42,
        "orig_sloka_num": 3,
        "sub_section": "Visasi (Be)",
        "book_page": 190,
        "pdf_page": 205,
        "variants_note": "vivid free-cup-of-love & deep-ocean intoxication ('मस्तु रहे मेहराण में')",
        "lines_dev": [
            "कंहिंखे कीन मिले, मुफ़्तु पियालो प्रिम जो,",
            "परची पीतो साध संगि, कंहिं विसासीअ वरली,",
            "सामी वधी जंहिं सर लिव, अविद्या बंद अचली,",
            "लोड़े ख़लक़ खली, त भी मस्तु रहे मेहराण में।",
        ],
        "lines_roman": [
            "kaṁhiṁkhe kīna mile, muphtu piyālo prima jo,",
            "paracī pīto sādha saṁgi, kaṁhiṁ visāsīa varalī,",
            "sāmī vadhī jaṁhiṁ sara liva, avidyā baṁda acalī,",
            "loṛe khalaqa khalī, ta bhī mastu rahe meharāṇa meṁ.",
        ],
        "hi": [
            "प्रेम का वह मुफ़्त-अनमोल प्याला हर किसी को नहीं मिलता,",
            "किसी विरले विश्वासी ने ही साधु-संगत में तृप्त होकर उसे पिया है,",
            "सामी कहते हैं, जिसकी लगन बढ़ते ही अविद्या का बंधन अचल रूप से टूट गया—",
            "चाहे पूरी दुनिया बाहर से उसे खोती-ढूँढ़ती रहे, वह भीतर प्रेम-सागर में मस्त रहता है!",
        ],
        "en": [
            "The priceless free cup of love falls never to just anyone,",
            "Only one rare trusting soul drank it content among saints;",
            "As devotion grew, ignorance's bond snapped for good, says Saami—",
            "Though the whole crowd searches outside, he floats glad in the deep sea!",
        ],
        "poetic_hi": (
            "प्रेम का मुफ़्त प्याला हर किसी को न मिले,\n"
            "किसी विरले विश्वासी ने साधु-संग में पिया;\n"
            "जिसकी लिव बढ़ी, अविद्या-बंध टूट गया—\n"
            "सारा जग ढूँढ़े पर वह मेहराण में मस्त रहा!"
        ),
        "poetic_en": (
            "The free-poured cup of love escapes the bargain-hunter's hand,\n"
            "Sipped by one rare trusting heart where humble seekers stand.\n"
            "As longing rose, ignorance's chain snapped clean away—\n"
            "Let crowds search outside while he swims glad in the deep bay."
        ),
        "explanation_hi": "'मुफ़्तु पियालो प्रिम जो'—प्रेम बाज़ार के मोल नहीं मिलता, साधु-संग में सहज कृपा से पिलाया जाता है।",
        "explanation_en": "No money buys the cup of love; it comes freely poured inside holy company.",
    },
    {
        "uid": "saami_visasi_be_004",
        "sloka_num": 43,
        "orig_sloka_num": 4,
        "sub_section": "Visasi (Be)",
        "book_page": 191,
        "pdf_page": 206,
        "variants_note": "fn.1 वलवा = अलख; fn.2-3 तीबरु तसलू = ताज़ो तखो (sharp & fresh); fn.4 ललू = काठु",
        "lines_dev": [
            "विसासी वलवा, ॾिसी कोह अखिनि सां,",
            "सामी कियो जंहिं साध संगि, तर तीबरु तसलू,",
            "चागी ॾिनाईं जॻत जी, लीकी अती ललू,",
            "रखी भाउ भलो, वरती विध विचार सां।",
        ],
        "lines_roman": [
            "visāsī valavā, ɗisī koha akhini sāṁ,",
            "sāmī kiyo jaṁhiṁ sādha saṁgi, tara tībaru tasalū,",
            "cāgī ɗināīṁ jaɠata jī, līkī atī lalū,",
            "rakhī bhāu bhalo, varatī vidha vicāra sāṁ.",
        ],
        "hi": [
            "विश्वासी उस अलख रहस्य को अपनी ही आँखों से प्रत्यक्ष देखता है,",
            "सामी कहते हैं, साधु-संगत में उसने अपनी बुद्धि को तरोताज़ा और तीक्ष्ण किया,",
            "जगत की बनाई संकीर्ण लकीर को उसने कोमलता से पार-त्याग दिया—",
            "और शुभ भाव रखकर पूरे विवेक-विचार से आचरण करता है।",
        ],
        "en": [
            "The trusting seeker beholds the Unseen directly with his own eyes,",
            "Keeping his wits fresh and keen inside holy company, says Saami;",
            "Stepping lightly past the world's cramped dividing line—",
            "He keeps goodwill alive, conducting himself with clear thought.",
        ],
        "poetic_hi": (
            "विश्वासी अपनी आँखों से अलख को देखता है,\n"
            "साधु-संग में सामी मति ताज़ी-तीखी रखता है;\n"
            "जग की संकीर्ण लकीर को लाँघकर वह—\n"
            "शुभ भाव धर पूरे विचार से जीता है!"
        ),
        "poetic_en": (
            "Faithful eyes behold the Unseen plain before them here,\n"
            "Sharpening clarity afresh where humble saints draw near.\n"
            "Stepping calmly past the world's cramped wooden line—\n"
            "Keeping goodwill bright with thoughtful conduct fine."
        ),
        "explanation_hi": "'रखी भाउ भलो'—विवेक की धार का प्रयोग किसी को काटने के लिए नहीं, भला भाव रखकर जीने के लिए होता है।",
        "explanation_en": "Fresh, keen discernment serves goodwill, never harshness.",
    },
    {
        "uid": "saami_visasi_be_005",
        "sloka_num": 44,
        "orig_sloka_num": 5,
        "sub_section": "Visasi (Be)",
        "book_page": 191,
        "pdf_page": 206,
        "variants_note": "fn.5 विध = पूरी रीत; finding the road to Ram's city right indoors",
        "lines_dev": [
            "बिना विध विसाह, कंहिं पदु पातो कीनकी,",
            "पुछी ॾिसु परतीति सां, सामी सभि दानाह,",
            "ठहरी लधी जिनि घर मों, राम नगर जी राह,",
            "मेटी चिंता चाह, इसथित थिया अकास जान।",
        ],
        "lines_roman": [
            "binā vidha visāha, kaṁhiṁ padu pāto kīnakī,",
            "puchī ɗisu paratīti sāṁ, sāmī sabhi dānāha,",
            "ṭhaharī ladhī jini ghara moṁ, rāma nagara jī rāha,",
            "meṭī ciṁtā cāha, isathita thiyā akāsa jāna.",
        ],
        "hi": [
            "सच्ची रीति और विश्वास के बिना किसी ने भी परम पद नहीं पाया,",
            "सामी कहते हैं, श्रद्धापूर्वक सभी ज्ञानियों से पूछकर देख लो—",
            "जिन्होंने अपने घर के भीतर ठहरकर राम-नगर की राह खोज ली,",
            "वे चिंता और चाह मिटाकर आकाश की भाँति अचल हो गए!",
        ],
        "en": [
            "Without true method and trust, no one ever reached the state,",
            "Ask all the wise with honest faith, says Saami, and see:",
            "Those who paused indoors and found the road to Ram's city—",
            "Wiped out worry and desire to stand steady like the sky!",
        ],
        "poetic_hi": (
            "बिन सच्ची रीति और भरोसे पद कोई न पाए,\n"
            "श्रद्धा से सामी सब समझदारों से पूछ आओ;\n"
            "जिन्होंने ठहर घर भीतर राम-नगर की राह पाई—\n"
            "चिंता-चाह मिटा आकाश से अचल हो गए!"
        ),
        "poetic_en": (
            "Without steady method and trust, no heart reaches the goal,\n"
            "Ask any true sage in good faith with an honest soul.\n"
            "Stopping still indoors reveals the road to Ram's own hall—\n"
            "Worry fades, and calm rises sky-high past every wall."
        ),
        "explanation_hi": "'ठहरी लधी जिनि घर मों'—राम-नगर कहीं बाहर नक्शे पर नहीं, ठहरकर घर के भीतर खोजने पर मिलता है।",
        "explanation_en": "Ram's city sits never on a distant map—pause indoors and the trail opens immediately.",
    },
    {
        "uid": "saami_visasi_be_006",
        "sloka_num": 45,
        "orig_sloka_num": 6,
        "sub_section": "Visasi (Be)",
        "book_page": 191,
        "pdf_page": 206,
        "variants_note": "fn.6 बिदेही = बिना देह; carefree living past worry & craving",
        "lines_dev": [
            "बिना विध विसाह, पदु परापित न थिए,",
            "पुछी ॾिसु परतीति सां, दरदवंद दानाह,",
            "मिटी जंहिंजे मन मों, सामी चिंता चाह,",
            "सदा बेपरवाह, रहनि बिदेही देह में।",
        ],
        "lines_roman": [
            "binā vidha visāha, padu parāpita na thie,",
            "puchī ɗisu paratīti sāṁ, daradavaṁda dānāha,",
            "miṭī jaṁhiṁje mana moṁ, sāmī ciṁtā cāha,",
            "sadā beparavāha, rahani bidehī deha meṁ.",
        ],
        "hi": [
            "सही रीति और विश्वास के बिना परम पद प्राप्त नहीं होता,",
            "श्रद्धापूर्वक प्रेम-पीड़ित ज्ञानियों से पूछकर देख लो,",
            "सामी कहते हैं, जिनके मन से चिंता और लालसा मिट चुकी है—",
            "वे देह के भीतर रहते हुए भी सदा बेपरवाह और विदेही रहते हैं!",
        ],
        "en": [
            "Without true method and trust, the state stays out of reach,",
            "Ask tender-hearted sages with trust, and see;",
            "Those whose minds grew empty of worry and craving, says Saami—",
            "Walk carefree forever, bodiless right inside the body!",
        ],
        "poetic_hi": (
            "बिन रीति-भरोसे परम पद प्राप्त न होए,\n"
            "श्रद्धा से दर्दवंद ज्ञानियों से पूछ तो लो;\n"
            "जिसके मन से सामी चिंता और चाह मिटे—\n"
            "सदा बेपरवाह तन में विदेही हो जाए!"
        ),
        "poetic_en": (
            "The high state never bends to hearts devoid of faith and care,\n"
            "Ask yearning sages gently—every voice confirms it there.\n"
            "Once worry and desire clear cleanly from the mind—\n"
            "Carefree, they walk bodiless inside the form confined."
        ),
        "explanation_hi": "'सदा बेपरवाह'—चिंता और चाह दो ही रस्सियाँ हैं; वे ढीली होते ही व्यक्ति देह में रहते हुए आज़ाद है।",
        "explanation_en": "Worry and wanting tie the only cords; drop both and freedom runs carefree right inside this frame.",
    },
    {
        "uid": "saami_visasi_be_007",
        "sloka_num": 46,
        "orig_sloka_num": 7,
        "sub_section": "Visasi (Be)",
        "book_page": 192,
        "pdf_page": 207,
        "variants_note": "completes trio #5-7; waking eye finds the Friend right in front ('सजनु साम्हों')",
        "lines_dev": [
            "बिना विवेक विसाह, पदु परापित न थिए,",
            "इअं चवनि सभि अनीती, दरदवंद दानाह,",
            "मिटी जंहिंजे मन मों, सामी चिंता चाह,",
            "जाॻी कनि निगाह, लधो सजनु साम्हों।",
        ],
        "lines_roman": [
            "binā viveka visāha, padu parāpita na thie,",
            "iaṁ cavani sabhi anītī, daradavaṁda dānāha,",
            "miṭī jaṁhiṁje mana moṁ, sāmī ciṁtā cāha,",
            "jāɠī kani nigāha, ladho sajanu sāṁhoṁ.",
        ],
        "hi": [
            "विवेक और विश्वास के बिना वह परम पद प्राप्त नहीं होता,",
            "अद्वैतदर्शी और दर्दवंद सभी ज्ञानी यही कहते हैं,",
            "सामी कहते हैं, जिनके मन से चिंता और कामना मिट गई—",
            "वे जागकर जैसे ही नज़र उठाते हैं, प्रियतम ठीक सामने मिलते हैं!",
        ],
        "en": [
            "Without discernment and trust, the state is never won,",
            "So speak all non-dual, tender-hearted sages alike;",
            "Those whose minds grew free of worry and craving, says Saami—",
            "Lift waking eyes once, and find the Friend standing straight ahead!",
        ],
        "poetic_hi": (
            "विवेक-विश्वास बिना पद प्राप्त नहीं होए,\n"
            "सब अद्वैती दर्दवंद ज्ञानी यही कह गए;\n"
            "जिनके मन से सामी चिंता और चाह मिटे—\n"
            "जाग नज़र उठाई तो सजन सामने मिल गए!"
        ),
        "poetic_en": (
            "Without discernment wed to trust, the goal eludes each gaze,\n"
            "Every non-dual sage agrees down all the centuries' ways.\n"
            "Once worry and desire melt cleanly from the breast—\n"
            "Lift waking eyes once: the Friend stands waiting right in front!"
        ),
        "explanation_hi": "'जाॻी कनि निगाह, लधो सजनु साम्हों'—इस तिकड़ी की मिठास देखो: प्रियतम कहीं छिपे नहीं, आँख उठते ही सामने खड़े हैं।",
        "explanation_en": "Closing the trio sweetly: the Friend was never hiding—lift awake eyes and He stands directly ahead.",
    },
    {
        "uid": "saami_visasi_be_008",
        "sloka_num": 47,
        "orig_sloka_num": 8,
        "sub_section": "Visasi (Be)",
        "book_page": 192,
        "pdf_page": 207,
        "variants_note": "fn.1 निहचै = सचो विसाहु (unshakable trust); bowing to All once true repose is won",
        "lines_dev": [
            "निहचै बिना नामु, कंहिंखे मिले कीनकी,",
            "तोड़े तप, तीरथ करे, थी नानगो निहकामु,",
            "इअं चवनि ता अनीती, करे अनन आरामु,",
            "समुझी जिन सलामु, सामी कियो सभ खे।",
        ],
        "lines_roman": [
            "nihacai binā nāmu, kaṁhiṁkhe mile kīnakī,",
            "toṛe tapa, tīratha kare, thī nānago nihakāmu,",
            "iaṁ cavani tā anītī, kare anana ārāmu,",
            "samujhī jina salāmu, sāmī kiyo sabha khe.",
        ],
        "hi": [
            "दृढ़ निश्चय और विश्वास के बिना प्रभु का नाम किसी को भी नहीं मिलता,",
            "चाहे कोई वस्त्रहीन निष्काम होकर तप और तीर्थ ही क्यों न कर ले,",
            "अखंड विश्राम में बैठे अद्वैत ज्ञानी यही कहते हैं—",
            "कि सच्ची समझ मिलते ही, सामी कहते हैं, हमने सबको प्रणाम कर लिया!",
        ],
        "en": [
            "Without unshakable trust, the Name falls never to anyone,",
            "Even wandering naked through penances and pilgrimages;",
            "So speak the non-dual sages resting undivided—",
            "Once understanding dawned, says Saami, they bowed in greeting to all!",
        ],
        "poetic_hi": (
            "पक्के निश्चय बिना नाम किसी को न मिले,\n"
            "चाहे नग्न हो तप-तीरथ खूब किया करे;\n"
            "अखंड विश्राम में अद्वैती यही कह गए—\n"
            "समझ आते ही सामी सबको सलाम कर गए!"
        ),
        "poetic_en": (
            "Devoid of steady faith, the Name escapes each seeker's hand,\n"
            "Though bare of robes through shrines and fasts across the land.\n"
            "Resting undivided, true sages clearly tell—\n"
            "Once insight dawns, we bow and greet everyone well!"
        ),
        "explanation_hi": "'सलामु कियो सभ खे'—सच्चा निश्चय घमंडी नहीं बनाता, सबको एक ही रूप जानकर प्रणाम करना सिखाता है।",
        "explanation_en": "True conviction softens pride into a humble greeting offered to everyone.",
    },
    {
        "uid": "saami_visasi_be_009",
        "sloka_num": 48,
        "orig_sloka_num": 9,
        "sub_section": "Visasi (Be)",
        "book_page": 192,
        "pdf_page": 207,
        "variants_note": "binding the five foes & reigning as kings of the realm ('राजा राओल देस जा')",
        "lines_dev": [
            "विसासिनि वठी, वली ॻियात गुरुअ कों,",
            "जिनिखे पीअ पसण जी, सामी सिक घणी,",
            "सती वधाईं सुरतियूं, कलकल सभि कठी,",
            "बधिनि पंज कठी, थी राजा राओल देस जा।",
        ],
        "lines_roman": [
            "visāsini vaṭhī, valī ɠiyāta guruā koṁ,",
            "jinikhe pīa pasaṇa jī, sāmī sika ghaṇī,",
            "satī vadhāīṁ suratiyūṁ, kalakala sabhi kaṭhī,",
            "badhini paṁja kaṭhī, thī rājā rāola desa jā.",
        ],
        "hi": [
            "जिन विश्वासियों ने सतगुरु से ज्ञान प्राप्त कर लिया,",
            "और जिनमें, सामी कहते हैं, प्रियतम के दर्शन की गहरी लगन है—",
            "सारा कोलाहल काटकर उन्होंने अपनी सुरति ऊपर उठा ली,",
            "और पाँचों विकारों को बाँधकर वे अपने आत्म-देश के सच्चे सम्राट बन गए!",
        ],
        "en": [
            "Faithful seekers who gathered wisdom straight from the Guru,",
            "Hearts burning deep with longing to see the Beloved, says Saami—",
            "Cut through every clamor and lifted focus upward;",
            "Binding the five foes fast, they reign as sovereign kings of their own land!",
        ],
        "poetic_hi": (
            "विश्वासियों ने गुरु से सच्चा ज्ञान ले लिया,\n"
            "पिया-दर्शन की सामी जिन्हें गहरी तड़प रहा;\n"
            "सारा शोर काट उन्होंने सुरति ऊँची बढ़ा ली—\n"
            "पाँचों विकार बाँध निज देश के राजा हो गया!"
        ),
        "poetic_en": (
            "Trusting hearts drew lucid knowing from the Guru's door,\n"
            "Longing fiercely to behold the Beloved evermore.\n"
            "Cutting every clamor out to lift attention high—\n"
            "Binding all five foes, they reign as monarchs of the sky!"
        ),
        "explanation_hi": "'बधिनि पंज कठी'—जो बाहर राज्यों को जीते वह नहीं, जो भीतर के पाँच चोरों को बाँध ले वही सच्चा राजा है।",
        "explanation_en": "True royalty binds the five inner thieves rather than conquering outer towns.",
    },
    {
        "uid": "saami_visasi_be_010",
        "sloka_num": 49,
        "orig_sloka_num": 10,
        "sub_section": "Visasi (Be)",
        "book_page": 193,
        "pdf_page": 208,
        "variants_note": "dying to ego finds the priceless Supreme Lord through love ('मरी मालु लधो परमेसरु')",
        "lines_dev": [
            "सती संत सुधो, वचनु चवनि विसाह जो,",
            "कोड़िनि में कंहिं हिकड़े, इक परमी बुझो,",
            "सुखु ॾुखु जंहिं संसार जो, सती सभु वधो,",
            "मरी मालु लधो, परमेसरु खे पिरीति सां।",
        ],
        "lines_roman": [
            "satī saṁta sudho, vacanu cavani visāha jo,",
            "koṛini meṁ kaṁhiṁ hikaṛe, ika paramī bujho,",
            "sukhu ɗukhu jaṁhiṁ saṁsāra jo, satī sabhu vadho,",
            "marī mālu ladho, paramesaru khe pirīti sāṁ.",
        ],
        "hi": [
            "सच्चे संत विश्वास का सीधा और सरल वचन कहते हैं,",
            "करोड़ों में किसी एक प्रेमी ने ही उस परम तत्त्व को ठीक समझा—",
            "जिसने संसार के सुख और दुख दोनों को सत्य से ऊपर रखकर बाँध-छोड़ दिया,",
            "और अहं की ओर से मरकर प्रेमपूर्वक परमेश्वर रूपी असली ख़ज़ाना पा लिया!",
        ],
        "en": [
            "Truthful saints speak trust's straight, plain word,",
            "One lover in millions grasps the Supreme directly;",
            "Setting aside the world's twin tides of joy and grief—",
            "Dying to ego, he won the true wealth of God through love!",
        ],
        "poetic_hi": (
            "सच्चे संत भरोसे का सीधा वचन सुनाएं,\n"
            "करोड़ों में कोई एक प्रेमी परम को समझ पाए;\n"
            "जग के सुख-दुख छोड़ अहं से जो मर गया—\n"
            "प्रीति से परमेश्वर का असली ख़ज़ाना पा गया!"
        ),
        "poetic_en": (
            "Honest saints speak plain trust straight without disguise,\n"
            "One lover in ten million sees the Highest with clear eyes.\n"
            "Stepping past the world's brief sway of comfort and brief pain—\n"
            "Dying to pride, he wins the Lord's own treasure through love's gain."
        ),
        "explanation_hi": "'मरी मालु लधो'—सूफी-संत परंपरा का 'जीते-जी मरना': अहं मरता है तभी प्रेम से परमेश्वर रूपी ख़ज़ाना हाथ लगता है।",
        "explanation_en": "Die to ego while living, and love hands you the one treasure that never fades.",
    },
    {
        "uid": "saami_visasi_be_011",
        "sloka_num": 50,
        "orig_sloka_num": 11,
        "sub_section": "Visasi (Be)",
        "book_page": 193,
        "pdf_page": 208,
        "variants_note": "erasing clinging effortlessly in the Gurmukh's way ('गुरसुखीअ जी गति')",
        "lines_dev": [
            "गुरसुखीअ जी गति, समुझी जंहिं सामी चए,",
            "सहजे तंहिंजे मन मों, मिटी ममता मति,",
            "लिव ॾिनाईं लख में, सुध शुभ शबदि,",
            "तबियो करे नितु, विधु विध विसाह सां।",
        ],
        "lines_roman": [
            "gurasukhīa jī gati, samujhī jaṁhiṁ sāmī cae,",
            "sahaje taṁhiṁje mana moṁ, miṭī mamatā mati,",
            "liva ɗināīṁ lakha meṁ, sudha śubha śabadi,",
            "tabiyo kare nitu, vidhu vidha visāha sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने गुरु-मुख से निकले मार्ग की गति को समझ लिया,",
            "उसके मन से सहज ही ममता और मोह की बुद्धि मिट गई,",
            "उसने पावन शब्द की सुध रखते हुए अपनी लगन एकमात्र लक्ष्य में जोड़ दी—",
            "और अब वह पूरे विश्वास व विधि से नित्य साधना में स्थिर रहता है।",
        ],
        "en": [
            "Whoever understood the Gurmukh's way, says Saami,",
            "Watched possessiveness fade effortlessly from the mind;",
            "Fixing love upon the goal through the auspicious Word—",
            "He keeps steady daily practice grounded in full trust.",
        ],
        "poetic_hi": (
            "जिसने गुरमुखी गति सामी ठीक से जान ली,\n"
            "उसके मन से ममता सहज ही धुल गई;\n"
            "पावन शब्द की सुध धर लक्ष्य में लिव लगाई—\n"
            "नित पूरे भरोसे संग साधना में टिक गई!"
        ),
        "poetic_en": (
            "Whoever catches the Gurmukh's steady pace, says Saami,\n"
            "Feels clinging slip effortlessly from the mind's custody.\n"
            "Anchoring longing on the aim through the pure Word bright—\n"
            "He walks each day securely wrapped in trusting light."
        ),
        "explanation_hi": "गुरुमुखी गति न शोर माँगती है न हठ; शुभ शब्द और विश्वास से ममता अपने आप मिटती है।",
        "explanation_en": "Steady practice in the sacred Word dissolves possessiveness without strain.",
    },
    {
        "uid": "saami_visasi_be_012",
        "sloka_num": 51,
        "orig_sloka_num": 12,
        "sub_section": "Visasi (Be)",
        "book_page": 193,
        "pdf_page": 208,
        "variants_note": "fn.1 मान मठी = मान जो ज़ेवरु (ornament of pride); thirsty even while drinking Ram's nectar!",
        "lines_dev": [
            "विसासिनि वठी, कियो संगु साधूअ जो,",
            "पल पल पीअनि राम रसु, छॾी मान मठी,",
            "सामी लधाईं सम थी, घर मों घर धणी,",
            "तान बी पियास घणी, रखिनि पियाली पाक जी।",
        ],
        "lines_roman": [
            "visāsini vaṭhī, kiyo saṁgu sādhūa jo,",
            "pala pala pīani rāma rasu, chaɗī māna maṭhī,",
            "sāmī ladhāīṁ sama thī, ghara moṁ ghara dhaṇī,",
            "tāna bī piyāsa ghaṇī, rakhini piyālī pāka jī.",
        ],
        "hi": [
            "विश्वासियों ने साधु का संग पकड़कर अपना जीवन सार्थक कर लिया,",
            "अहंकार के आभूषण उतारकर वे पल-पल राम-रस पीते रहते हैं,",
            "सामी कहते हैं, समभाव से उन्होंने घर के भीतर ही घर के स्वामी को पा लिया—",
            "फिर भी उनके हृदय में उस पवित्र प्याले की गहरी प्यास बनी ही रहती है!",
        ],
        "en": [
            "Trusting seekers embraced a true saint's company,",
            "Shedding pride's jewelry, they sip Ram's nectar moment by moment;",
            "In even poise they found the House's Owner indoors, says Saami—",
            "Yet still keep burning thirst for that spotless cup!",
        ],
        "poetic_hi": (
            "विश्वासियों ने साधु का पावन संग कर लिया,\n"
            "अहं के गहने छोड़ पल-पल राम-रस पिया;\n"
            "सम हो घर भीतर सामी घर का धणी पा लिया—\n"
            "तो भी उस पाक प्याले की प्यास बनी रही!"
        ),
        "poetic_en": (
            "Trusting hearts took refuge in a humble saint's company,\n"
            "Slipping off pride's jewels to drink Ram's nectar ceaselessly.\n"
            "They found the Owner right at home in calm equality—\n"
            "Yet kept fresh thirst alive for that pure cup endlessly!"
        ),
        "explanation_hi": "'तान बी पियास घणी'—भक्ति की सुंदरतम पराकाष्ठा! घर के स्वामी को पा लेने के बाद भी प्रेम की प्यास कम नहीं होती, और मीठी हो जाती है।",
        "explanation_en": "Lovers' thirst deepens rather than dulls even after finding the Owner at home.",
    },
    {
        "uid": "saami_visasi_be_013",
        "sloka_num": 52,
        "orig_sloka_num": 13,
        "sub_section": "Visasi (Be)",
        "book_page": 194,
        "pdf_page": 209,
        "variants_note": "trusting ones refuse to spin mental clutter ('विसतारु न कतरु जेतिरो')",
        "lines_dev": [
            "विसासी विसतारु, करनि न कतरु जेतिरो,",
            "जिनिखे ॾिनो सतिगुरूअ, विध सची विचारु,",
            "परची लधाईं पूरबी, पाणु पांहिंजो यारु,",
            "सामी सभु संसारु, आहे जंहिंजे आसरे।",
        ],
        "lines_roman": [
            "visāsī visatāru, karani na kataru jetiro,",
            "jinikhe ɗino satigurūa, vidha sacī vicāru,",
            "paracī ladhāīṁ pūrabī, pāṇu pāṁhiṁjo yāru,",
            "sāmī sabhu saṁsāru, āhe jaṁhiṁje āsare.",
        ],
        "hi": [
            "विश्वासी लोग ज़रा भी व्यर्थ का विस्तार और बखेड़ा नहीं फैलाते,",
            "जिन्हें सतगुरु ने सच्ची रीति और विवेक-विचार दिया है—",
            "उन्होंने तृप्त होकर अपने ही भीतर अपने पुराने प्रियतम को पा लिया,",
            "सामी कहते हैं, जिनके सहारे यह समूचा संसार टिका हुआ है!",
        ],
        "en": [
            "Trusting seekers spin not a single thread of idle sprawl,",
            "Given honest method and reflection by the true Guru;",
            "Content, they discovered their ancient Friend right inside—",
            "The very One, says Saami, on whom the whole world rests.",
        ],
        "poetic_hi": (
            "विश्वासी ज़रा भी झूठा विस्तार न बढ़ाएँ,\n"
            "जिन्हें सतगुरु ने सच्ची विधि-विचार दिए;\n"
            "तृप्त हो खुद में ही अपना पुराना यार पाया—\n"
            "सामी! जिसके आसरे यह सारा जग टिका!"
        ),
        "poetic_en": (
            "Trusting hearts spin not one scrap of needless sprawl,\n"
            "Taught clear, honest inquiry at the Guru's call.\n"
            "Inside themselves they met their oldest Friend serene—\n"
            "Upon whose single pillar leans the entire cosmic scene."
        ),
        "explanation_hi": "'करनि न कतरु जेतिरो'—जितना विश्वास गहरा होता है, बातों का विस्तार उतना ही छोटा और सादा हो जाता है।",
        "explanation_en": "Deep trust trims clutter down to simplicity itself.",
    },
    {
        "uid": "saami_visasi_be_014",
        "sloka_num": 53,
        "orig_sloka_num": 14,
        "sub_section": "Visasi (Be)",
        "book_page": 194,
        "pdf_page": 209,
        "variants_note": "once unreal ego fades, the Seer sees the Complete Self evenly everywhere",
        "lines_dev": [
            "विसासी विसतारु, करे न कतरु जेतिरो,",
            "मिटी जंहिंजे मन मों, अण हूंदो अहंकारु,",
            "परतख पूरनु आतमा, ॾिसे ॾिसणहारु,",
            "हिकु थी हमवारु, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "visāsī visatāru, kare na kataru jetiro,",
            "miṭī jaṁhiṁje mana moṁ, aṇa hūṁdo ahaṁkāru,",
            "paratakha pūranu ātamā, ɗise ɗisaṇahāru,",
            "hiku thī hamavāru, sadā rahe sāmī cae.",
        ],
        "hi": [
            "विश्वासी व्यर्थ का विस्तार ज़रा भी नहीं करता,",
            "जिसके मन से असत् अहंकार पूरी तरह मिट चुका है—",
            "वह द्रष्टा प्रत्यक्ष पूर्ण आत्मा का दर्शन करता रहता है,",
            "और, सामी कहते हैं, एकरूप समतल होकर सदा शांत रहता है।",
        ],
        "en": [
            "The trusting seeker stretches not a thread of idle clutter,",
            "Unreal ego wholly washed away from inside the mind;",
            "The Seer beholds the manifest Complete Self directly—",
            "Forever even and one, says Saami, in calm poise.",
        ],
        "poetic_hi": (
            "विश्वासी ज़रा भी व्यर्थ विस्तार न करे,\n"
            "मन से अनहोना अहंकार मिट ही जाए;\n"
            "देखने वाला प्रत्यक्ष पूर्ण आतम देखे—\n"
            "सदा समतल-एक सामी शांति में रहे!"
        ),
        "poetic_en": (
            "Not a single scrap of clutter builds inside true trust,\n"
            "Unreal pride dissolving cleanly into quiet dust.\n"
            "The Witness sees the Complete Self manifestly plain—\n"
            "Level, one, and steady past every breeze of strain."
        ),
        "explanation_hi": "'हिकु थी हमवारु'—अहंकार जाते ही ऊँच-नीच की पहाड़ियाँ समतल होकर एक ही आत्मा में घुल जाती हैं।",
        "explanation_en": "Once unreal ego vanishes, rough peaks level out into calm oneness.",
    },
    {
        "uid": "saami_visasi_be_015",
        "sloka_num": 54,
        "orig_sloka_num": 15,
        "sub_section": "Visasi (Be)",
        "book_page": 194,
        "pdf_page": 209,
        "variants_note": "fn.1 अरध उरध = हेठाहीं-मथाहीं (high-low); fn.2 निधि = ख़ज़ानो; editorial footnote cites Gurmukhi MS 936",
        "lines_dev": [
            "विसासीअ खे विध, सतिगुर ॾसी सम जी,",
            "परची कियाईं पांहिंजा, सामी कारज सिध,",
            "पोइ कीन पुलिनि जान, अंधो थी अरध उरध,",
            "पाई नूरी निधि, सुम्हियो सुखपत सेज ते।",
        ],
        "lines_roman": [
            "visāsīa khe vidha, satigura ɗasī sama jī,",
            "paracī kiyāīṁ pāṁhiṁjā, sāmī kāraja sidha,",
            "poi kīna pulini jāna, aṁdho thī aradha uradha,",
            "pāī nūrī nidhi, sumhiyo sukhapata seja te.",
        ],
        "hi": [
            "सतगुरु ने विश्वासी को समता की सच्ची विधि दिखा दी,",
            "सामी कहते हैं, उसने प्रसन्नतापूर्वक अपने सारे काम सिद्ध कर लिए,",
            "फिर वह अंधे की भाँति ऊँच-नीच के चक्कर में नहीं भटकता—",
            "बल्कि दिव्य नूर का ख़ज़ाना पाकर सुख-शांति की सेज पर विश्राम करता है!",
        ],
        "en": [
            "The true Guru revealed the method of evenness to the trusting soul,",
            "Happily bringing all his real work to fulfillment, says Saami;",
            "No longer wandering blind up and down between high and low—",
            "Winning the treasure of Light, he sleeps on the couch of sovereign peace!",
        ],
        "poetic_hi": (
            "सतगुरु ने विश्वासी को समता-रीति बताई,\n"
            "सामी! उसने अपने सारे काम सिध किए;\n"
            "अंधे सा फिर ऊँच-नीच में न भटके—\n"
            "नूर-ख़ज़ाना पा सुख-सेज पर चैन से सोए!"
        ),
        "poetic_en": (
            "The true Guru handed trust the art of even sight,\n"
            "Bringing every genuine task smoothly to the light.\n"
            "No more stumbling blind between the lofty and the low—\n"
            "Cradled on the bed of bliss with treasure all aglow."
        ),
        "explanation_hi": "'पाई नूरी निधि'—ऊँच-नीच की चिंता तभी रुकती है जब सतगुरु समता की चाबी से भीतर के प्रकाश-ख़ज़ाने को खोल देते हैं।",
        "explanation_en": "Evenness unlocks the treasury of Light and ends all high-and-low anxiety.",
    },
    {
        "uid": "saami_visasi_be_016",
        "sloka_num": 55,
        "orig_sloka_num": 16,
        "sub_section": "Visasi (Be)",
        "book_page": 195,
        "pdf_page": 210,
        "variants_note": "fn.1 साचु = true; carefree poise grounded in unwavering trust in the Word",
        "lines_dev": [
            "वचन ते विसाहु, सामी रखियो जंहिं सूरमे,",
            "ॾिनो तंहिं अभेदु थी, अखिनि साचु अथाहु,",
            "कंहिंखे सली कीनकी, अनीत सुखु अथाहु,",
            "सदा बेपरवाहु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "vacana te visāhu, sāmī rakhiyo jaṁhiṁ sūrame,",
            "ɗino taṁhiṁ abhedu thī, akhini sācu athāhu,",
            "kaṁhiṁkhe salī kīnakī, anīta sukhu athāhu,",
            "sadā beparavāhu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिस शूरवीर ने सतगुरु के वचन पर अटूट विश्वास रखा,",
            "उसे आँखों के सामने अद्वैत, सच्चा और अथाह दर्शन प्राप्त हो गया,",
            "उसे किसी को कुछ सफाई देने या झुकने की दरकार नहीं रहती—वह अखंड अथाह सुख में डूबा,",
            "सदा बेपरवाह होकर अपने ही आनंदमय हाल में मगन रहता है!",
        ],
        "en": [
            "The brave hero who placed firm trust in the living Word, says Saami,",
            "Received boundless, undivided Truth right before his eyes;",
            "Free of complaints inside bottomless undivided joy—",
            "He lives forever carefree, quiet in his own true state.",
        ],
        "poetic_hi": (
            "जिस सूरमा ने सामी वचन पर भरोसा किया,\n"
            "आँखों आगे अभेद अथाह सच दिख गया;\n"
            "किसी की शिकायत नहीं, अखंड सुख में डूबे—\n"
            "सदा बेपरवाह अपने ही हाल में मस्त रहा!"
        ),
        "poetic_en": (
            "Whoever set unshakable trust upon the Guru's word,\n"
            "Saw boundless Truth right in his eyes, no longer dimly heard.\n"
            "With zero grievance left inside unfathomed joy so bright—\n"
            "Carefree forever, resting calm inside his own daylight."
        ),
        "explanation_hi": "'सदा बेपरवाहु रहे पांहिंजे हाल में'—वचन पर पक्का भरोसा मिलते ही जीवन की सारी बेचैनी मस्त बेपरवाही में बदल जाती है।",
        "explanation_en": "Solid trust in the Word replaces frantic worry with quiet, joyful independence.",
    },
    {
        "uid": "saami_visasi_be_017",
        "sloka_num": 56,
        "orig_sloka_num": 17,
        "sub_section": "Visasi (Be)",
        "book_page": 195,
        "pdf_page": 210,
        "variants_note": "fn.2 रोम रोम = वार वार / every pore; turning inward discovers the path inside every hair-pore!",
        "lines_dev": [
            "वचन ते विसाहु, रखियो जंहिं रहित सां,",
            "सो उलटी अंतरमुखि थियो, दरदवंदु दानाह,",
            "परची लधाईं पद जो, रोम रोम मों राहु,",
            "अनीत सुखु अगाहु, सामी पाई सम थियो।",
        ],
        "lines_roman": [
            "vacana te visāhu, rakhiyo jaṁhiṁ rahita sāṁ,",
            "so ulaṭī aṁtaramukhi thiyo, daradavaṁdu dānāha,",
            "paracī ladhāīṁ pada jo, roma roma moṁ rāhu,",
            "anīta sukhu agāhu, sāmī pāī sama thiyo.",
        ],
        "hi": [
            "जिसने सच्ची रहनी के साथ गुरु-वचन पर विश्वास रखा,",
            "वह प्रेम-दर्दी और समझदार साधक भीतर की ओर अंतर्मुख हो गया,",
            "उसने तृप्त होकर अपने हर रोम-रोम में उस परम पद का रास्ता पा लिया—",
            "और, सामी कहते हैं, अथाह अखंड सुख पाकर वह सर्वत्र सम हो गया!",
        ],
        "en": [
            "Whoever held trust in the Word through honest living,",
            "That yearning, wise seeker turned cleanly inward;",
            "Finding the path to the highest state pulsing in every pore—",
            "Winning boundless undivided joy, says Saami, he grew even everywhere!",
        ],
        "poetic_hi": (
            "सच्ची रहनी संग जिसने वचन पर भरोसा धरा,\n"
            "वह दर्दवंद सुजान भीतर अंतर्मुख हो चला;\n"
            "रोम-रोम में उसे परम पद की राह मिल गई—\n"
            "अथाह अखंड सुख पा सामी सम हो गया!"
        ),
        "poetic_en": (
            "Backing faith with honest conduct, steady and upright,\n"
            "The yearning sage turned inward straight into living light.\n"
            "Every pore disclosed the trail to peace beyond decay—\n"
            "Unfathomed joy made him serene and even every way."
        ),
        "explanation_hi": "'रोम रोम मों राहु'—रास्ता केवल पहाड़ों पर नहीं; अंतर्मुख होने पर शरीर के हर रोम-रोम में उसी पद की राह खुल जाती है।",
        "explanation_en": "Turn inward once, and every pore becomes a doorway to boundless calm.",
    },
    {
        "uid": "saami_visasi_be_018",
        "sloka_num": 57,
        "orig_sloka_num": 18,
        "sub_section": "Visasi (Be)",
        "book_page": 195,
        "pdf_page": 210,
        "variants_note": "paired with #19; heart never slips from the lotus-feet for a single instant ('पासे करे न हिक पलु')",
        "lines_dev": [
            "विसासीअ वरतु, सामी रखियो सच जो,",
            "जंहिंखे ॾिनी सतिगुरूअ, सुक समुझ साबितु,",
            "ॾिसी पांहिंजी दिल में, नाराइण खे नितु,",
            "चरण कँवल कों चितु, पासे करे न हिक पलु।",
        ],
        "lines_roman": [
            "visāsīa varatu, sāmī rakhiyo saca jo,",
            "jaṁhiṁkhe ɗinī satigurūa, suka samujha sābitu,",
            "ɗisī pāṁhiṁjī dila meṁ, nārāiṇa khe nitu,",
            "caraṇa kaṁvala koṁ citu, pāse kare na hika palu.",
        ],
        "hi": [
            "सामी कहते हैं, विश्वासी ने एक ही व्रत रखा—वह है सत्य का व्रत!",
            "जिसे सतगुरु ने अडिग, निर्मल और पक्की समझ प्रदान की,",
            "वह अपने ही दिल के भीतर सदा नारायण के दर्शन करता रहता है—",
            "और उनके चरण-कमलों से अपना चित्त एक पल के लिए भी अलग नहीं करता!",
        ],
        "en": [
            "The trusting seeker kept one true vow—the vow of Truth, says Saami!",
            "Handed clear, unshakable understanding by the true Guru;",
            "Beholding Narayana constantly right inside his own heart—",
            "He never lets his mind drift off the lotus-feet even one instant!",
        ],
        "poetic_hi": (
            "विश्वासी ने सामी बस सच का व्रत रखा है,\n"
            "जिसे सतगुरु ने पक्की समझ का वर दिया है;\n"
            "निज दिल भीतर सदा नारायण को निहारता—\n"
            "चरण-कमल से चित पल भर भी न हटाता!"
        ),
        "poetic_en": (
            "The faithful heart kept one true fast—Truth only, says Saami,\n"
            "Steadied by unshakable grace and deep lucidity.\n"
            "Watching Narayana dwell always inside the breast—\n"
            "Never turning off His lotus-feet one instant from rest."
        ),
        "explanation_hi": "'विसासीअ वरतु सच जो'—सारे बाहरी उपवासों में सर्वश्रेष्ठ व्रत सत्य का है; वही चित्त को चरण-कमलों में सदा थामे रखता है।",
        "explanation_en": "Truth is the highest fast—holding the heart steady at the lotus-feet every single blink.",
    },
]
