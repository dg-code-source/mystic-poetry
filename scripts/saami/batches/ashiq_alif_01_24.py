#!/usr/bin/env python3
"""Batch 5.10e: Ashiq (Alif) #1-24 (san_0570.pdf pp.725-732, book pp.216-223, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18),
following Ishq (87 slokas: Alif #1-67 + Be #1-20).
Sequential sloka_num: 88..111 (preserving orig_sloka_num: 1..24).
24 visually proofed slokas; highlights include lovers becoming Beloved (#1),
hidden cave (#3), priceless ruby (#6), world bowing (#12), boundless been (#13),
crossing three worlds (#20-22), and playful lover's quarrel with God (#23).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ashiq_alif_001",
        "sloka_num": 88,
        "orig_sloka_num": 1,
        "sub_section": "Ashiq (Alif)",
        "book_page": 216,
        "pdf_page": 725,
        "variants_note": "variant 'rahani (Gi.)'; Part 2 Ashiq (Alif) #1",
        "lines_dev": [
            "आशिक से चवनि, जिन ते आशिकु पाण थियो,",
            "जिते ॾिसनि नेण भरे, तिते पिरिनि ॾिसनि,",
            "अथंदी वहंदी नींद में, सामी मिलिया रहनि,",
            "अहड़े रंगि रचनि, से आशिक माशूक थिया।",
        ],
        "lines_roman": [
            "āśika se cavani, jina te āśiku pāṇa thiyo,",
            "jite ɗisani neṇa bhare, tite pirini ɗisani,",
            "athaṁdī vahaṁdī nīṁda meṁ, sāmī miliyā rahani,",
            "ahaṛe raṁgi racani, se āśika māśūka thiyā.",
        ],
        "hi": [
            "वे ही सच्चे आशिक़ कहलाते हैं जिन पर स्वयं प्रियतम भी आशिक़ हो गया,",
            "जहाँ भी वे आँख भरकर देखते हैं, वहीं उन्हें प्रियतम दिखाई देते हैं।",
            "आते-जाते और नींद में भी, सामी कहते हैं, वे उसी में मिले रहते हैं—",
            "ऐसे गहरे रंग में रँगकर वे आशिक़ स्वयं माशूक़ (प्रियतम) बन गए।",
        ],
        "en": [
            "Only those are true lovers whom the Beloved Himself loves back,",
            "Wherever their brimming eyes rest, they behold the Beloved.",
            "Coming, going, and even sleeping, says Saami, they stay united—",
            "So steeped in that bright dye, lover and Beloved become one.",
        ],
        "poetic_hi": (
            "वे ही आशिक़ जिन पर खुद प्रीतम आशिक़ होय,\n"
            "जहाँ निगाह भर के देखें वहीं साजन सोय;\n"
            "आते-जाते नींद बीच सामी मिलें हर बार—\n"
            "ऐसे रंग में रँग आशिक़ बन गए माशूक़ यार।"
        ),
        "poetic_en": (
            "Call only those true lovers whom the Beloved loves in turn,\n"
            "Wherever brimming eyes look out, His gentle features burn.\n"
            "Coming, going, lost in sleep, united past all seam—\n"
            "Dyed so deep in love, they grow the very Friend they dream."
        ),
        "explanation_hi": "'आशिक माशूक थिया'—आशिक़ प्रकरण के पहले ही श्लोक में प्रेमी और प्रियतम की अद्वैत एकता घोषित है।",
        "explanation_en": "Opening Ashiq, lover and Beloved dissolve cleanly into one mutual embrace.",
    },
    {
        "uid": "saami_ashiq_alif_002",
        "sloka_num": 89,
        "orig_sloka_num": 2,
        "sub_section": "Ashiq (Alif)",
        "book_page": 216,
        "pdf_page": 725,
        "variants_note": "fn.1 saraha (praise); Part 2 Ashiq (Alif) #2",
        "lines_dev": [
            "आशिकनि जी राह, जुदा सभु जहान कों,",
            "हलनि हठु छॾी करे, बिना चिंता चाह,",
            "कहिंजी रखनि कीनकी, पिरिनि री परवाह,",
            "सदा कनि सलाह, सामी सुपीरिनि जी।",
        ],
        "lines_roman": [
            "āśikani jī rāha, judā sabhu jahāna koṁ,",
            "halani haṭhu chaɗī kare, binā ciṁtā cāha,",
            "kahiṁjī rakhani kīnakī, pirini rī paravāha,",
            "sadā kani salāha, sāmī supīrini jī.",
        ],
        "hi": [
            "सच्चे आशिक़ों का मार्ग पूरे संसार से बिल्कुल निराला होता है,",
            "वे हठ, चिंता और व्यर्थ इच्छा छोड़कर सरलता से चलते हैं।",
            "प्रियतम के सिवा उन्हें किसी और की तनिक भी परवाह नहीं रहती,",
            "और, सामी कहते हैं, वे सदैव अपने सुंदर प्रियतम की ही सराहना करते हैं।",
        ],
        "en": [
            "True lovers travel down a lane distinct from all the world,",
            "Walking light, stripped of stubbornness, fret, and greedy wish.",
            "Caring nothing for anyone apart from the Beloved—",
            "Forever, says Saami, they sing the Lovely One's quiet praise.",
        ],
        "poetic_hi": (
            "आशिक़ों की राह है सारे जग से निराल,\n"
            "हठ-चिंता-चाह छोड़कर चलें सहज-खुशहाल;\n"
            "प्रीतम बिन किसी की न रखें तनिक परवाह—\n"
            "सामी हरदम गाएं सुंदर प्रियतम की सलाह।"
        ),
        "poetic_en": (
            "Lovers take a footpath set apart from crowded lanes,\n"
            "Uncluttered by stiff pride or fretting over worldly gains.\n"
            "Minding nothing else alive except the Friend's own grace—\n"
            "They praise, says Saami, endlessly the Beloved's shining face."
        ),
        "explanation_hi": "हठ, चिंता और लोक-परवाह छोड़ने से ही आशिक़ी की निराली राह खुलती है।",
        "explanation_en": "Dropping stubbornness, worry, and public praise opens the lover's distinct lane.",
    },
    {
        "uid": "saami_ashiq_alif_003",
        "sloka_num": 90,
        "orig_sloka_num": 3,
        "sub_section": "Ashiq (Alif)",
        "book_page": 216,
        "pdf_page": 725,
        "variants_note": "fn.2 samajhī, fn.3 kana (bank/current), fn.4 rasto (path); Part 2 Ashiq (Alif) #3",
        "lines_dev": [
            "बुझी पांज पेरु, इश्क जी आराह में,",
            "सोकम कों सोकम थी, सुपीरियान जो सेरु,",
            "मोटी मोटियो कोनको, गैबी बुझी गहिरु,",
            "चालिमि क़ंदु न फेरु, अती औलीन गार अजीब जी।",
        ],
        "lines_roman": [
            "bujhī pāṁja peru, iśka jī ārāha meṁ,",
            "sokama koṁ sokama thī, supīriyāna jo seru,",
            "moṭī moṭiyo konako, gaibī bujhī gahiru,",
            "cālimi qaṁdu na pheru, atī aulīna gāra ajība jī.",
        ],
        "hi": [
            "इश्क़ की गहरी धार में अपना कदम समझकर धर,",
            "प्रियतम का वह मार्ग आनंद में भी परम आनंद देने वाला है।",
            "जिसने उस अदृश्य गहराई को जान लिया वह कभी लौटकर वापस नहीं मुड़ा—",
            "वहाँ उस अद्भुत प्रियतम की रहस्यमयी गुफा है जहाँ बंधन वापस नहीं आते।",
        ],
        "en": [
            "Gauge your step wisely inside love's swift, deep river,",
            "The Beloved's road shines smoother and sweeter than mere ease.",
            "No one who grasped its unseen depth ever turned back home—",
            "There waits the Wondrous One's hidden cave past every bond.",
        ],
        "poetic_hi": (
            "कदम समझकर धर तू इश्क़ की गहरी धार,\n"
            "प्रीतम-रास्ता सुख से भी बढ़कर सुख-अपार;\n"
            "गैबी गहराई बूझकर कभी न लौटा कोई—\n"
            "अजब गुफा में बंधन मिटे सदा अटल होई।"
        ),
        "poetic_en": (
            "Measure well your stepping inside love's rushing tide,\n"
            "The Friend's path opens gentler than comfort's shallow pride.\n"
            "Once tasting that invisible deep, nobody turns back out—\n"
            "Inside the Wondrous One's quiet cave no fetter lingers round."
        ),
        "explanation_hi": "'औलीन गार अजीब जी'—प्रेम की अदृश्य गहराई में उतरने के बाद लौटने का प्रश्न ही नहीं बचता।",
        "explanation_en": "Entering the hidden cave of unseen love leaves no urge to turn backward.",
    },
    {
        "uid": "saami_ashiq_alif_004",
        "sloka_num": 91,
        "orig_sloka_num": 4,
        "sub_section": "Ashiq (Alif)",
        "book_page": 217,
        "pdf_page": 726,
        "variants_note": "fn.1 machi (fish); Part 2 Ashiq (Alif) #4",
        "lines_dev": [
            "जीएं जल री मीन, तीएं आशिक मरनि अजीब री,",
            "सची सिक अंदर जी, कहिंखे सलिनि कीन,",
            "सदा रहनि लिव लीन, सामी दरस दीदार में।",
        ],
        "lines_roman": [
            "jīeṁ jala rī mīna, tīeṁ āśika marani ajība rī,",
            "sacī sika aṁdara jī, kahiṁkhe salini kīna,",
            "sadā rahani liva līna, sāmī darasa dīdāra meṁ.",
        ],
        "hi": [
            "जैसे जल के बिना मछली तड़पकर मर जाती है, वैसे ही आशिक़ अद्भुत प्रभु के बिना नहीं जी सकते,",
            "अपने हृदय की सच्ची चाहत का भेद वे किसी से नहीं कहते।",
            "सामी कहते हैं, वे सदैव दर्शन और दीदार की लिव में लीन रहते हैं।",
        ],
        "en": [
            "Like a fish dying out of water, lovers fade without the Wondrous One,",
            "Guarding their heart's genuine longing from every outside ear.",
            "Forever, says Saami, they rest rapt in sight and vision.",
        ],
        "poetic_hi": (
            "ज्यों जल बिन मीन मरे त्यों आशिक़ प्रभु के बिन,\n"
            "मन की सच्ची लगन कभी कहते नहीं गिन-गिन;\n"
            "सामी हरदम लिव-लीन रहें दरस-दीदार बीच—\n"
            "नैनों में ही अमृत रहे हर साँस भीतर सींच।"
        ),
        "poetic_en": (
            "As fish gasp dry outside their pond, lovers wilt apart from God,\n"
            "Keeping inward yearning hushed wherever footsteps trod.\n"
            "Folded tight in steady gaze, says Saami, calm they stay—\n"
            "Forever steeped inside the sight that brightens night and day."
        ),
        "explanation_hi": "भीतर की सच्ची चाहत को मौन रखकर दीदार में डूबे रहना आशिक़ की पहचान है।",
        "explanation_en": "Keeping yearning secret while living inside sight mirrors the fish's bond with water.",
    },
    {
        "uid": "saami_ashiq_alif_005",
        "sloka_num": 92,
        "orig_sloka_num": 5,
        "sub_section": "Ashiq (Alif)",
        "book_page": 217,
        "pdf_page": 726,
        "variants_note": "fn.2 muhaṁ/chata (face/direction); Part 2 Ashiq (Alif) #5",
        "lines_dev": [
            "आशिक अघाड़े, ॻाल्हि न करनि गुझ जी,",
            "कियाऊं कलप कॾी करे, मुहकम मुहाड़े,",
            "लाई वेना लख सां, सामी सम ताड़े,",
            "ॾिसनि ॾिहाड़े, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "āśika aghāṛe, ɠālhi na karani gujha jī,",
            "kiyāūṁ kalapa kaɗī kare, muhakama muhāṛe,",
            "lāī venā lakha sāṁ, sāmī sama tāṛe,",
            "ɗisani ɗihāṛe, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "सच्चे आशिक़ गुप्त रहस्य की बात खोलकर सबको नहीं सुनाते,",
            "कल्पना को निकाल फेंककर उन्होंने अपना मुख दृढ़ता से भीतर मोड़ लिया।",
            "सामी कहते हैं, समभाव से ताकते हुए वे अलक्ष्य में ध्यान लगाकर बैठ गए,",
            "और प्रतिदिन अपनी ही आँखों से अपने आत्म-स्वरूप को देखते हैं।",
        ],
        "en": [
            "True lovers never spill out secret mysteries to the street,",
            "Clearing daydream clutter, they set firm faces straight ahead.",
            "Watching evenly toward the Unseen, says Saami, calm they sit—",
            "Beholding themselves firsthand each day with their own eyes.",
        ],
        "poetic_hi": (
            "गूढ़ भेद न खोलते आशिक़ जग के द्वार,\n"
            "कल्पना निकाल दृढ़ मोड़ा मन का विचार;\n"
            "समता संग अलख में लगन लगाकर धीर—\n"
            "निज नैनों रोज़ देखें निज रूप गभीर।"
        ),
        "poetic_en": (
            "They never toss their hidden pearls out to a passing street,\n"
            "Clearing fantasy away to fix their gaze discreet.\n"
            "Even-eyed upon the Unseen, says Saami, poised they stay—\n"
            "Meeting their own living Self each quiet waking day."
        ),
        "explanation_hi": "'पांहिंजी अखिन पाण खे'—मौन संयम और समभाव से साधक नित्य स्व-साक्षात्कार करता है।",
        "explanation_en": "Quiet restraint and steady focus yield daily firsthand vision of the Self.",
    },
    {
        "uid": "saami_ashiq_alif_006",
        "sloka_num": 93,
        "orig_sloka_num": 6,
        "sub_section": "Ashiq (Alif)",
        "book_page": 217,
        "pdf_page": 726,
        "variants_note": "fn.3 amulhu/alabhya (priceless); Part 2 Ashiq (Alif) #6; 3-line sloka",
        "lines_dev": [
            "निहारी नैणनि, लधो पेरु पलक मूं,",
            "बिन बन विच सीर में, मिली मौजां कनि,",
            "जिते अमोहिया लाल आहनि, तकियो करे तंहिं में।",
        ],
        "lines_roman": [
            "nihārī naiṇani, ladho peru palaka mūṁ,",
            "bina bana vica sīra meṁ, milī maujāṁ kani,",
            "jite amohiyā lāla āhani, takiyo kare taṁhiṁ meṁ.",
        ],
        "hi": [
            "आँखों से गहराई से निहारकर उन्होंने एक ही पल में वह पदचिह्न पा लिया,",
            "घने जंगल और गहरी धार के बीच भी वे प्रेम में मिलकर आनंद मनाते हैं।",
            "जहाँ वे अमूल्य लाल रत्न विद्यमान हैं, उसी धाम में उन्होंने अपना डेरा जमा लिया।",
        ],
        "en": [
            "Gazing keenly with clear eyes, they caught the track in one blink,",
            "Rejoicing even amid wild woods and rushing currents.",
            "Right where priceless rubies wait, they pitched their lasting camp.",
        ],
        "poetic_hi": (
            "निहारकर नैनों ने पल भर में खोज लिया ठौर,\n"
            "वन और धार बीच भी मिल करें आनंद-दौर;\n"
            "अमूल्य लाल जहाँ हैं वहीं जमाया ध्यान—\n"
            "सामी कोई भटकाव नहीं मिला परम स्थान।"
        ),
        "poetic_en": (
            "Sharp eyes caught the golden track inside a single blink,\n"
            "Finding cheer through tangled woods and rivers to the brink.\n"
            "Where priceless rubies cluster bright, they set their quiet tent—\n"
            "Settled home at last where stray desires are wholly spent."
        ),
        "explanation_hi": "'अमोहिया लाल'—दृष्टि निर्मल होते ही वन और भंवर के बीच भी अनमोल रत्न का ठिकाना मिल जाता है।",
        "explanation_en": "Clear sight finds the priceless rubies even amid wilderness and rapid currents.",
    },
    {
        "uid": "saami_ashiq_alif_007",
        "sloka_num": 94,
        "orig_sloka_num": 7,
        "sub_section": "Ashiq (Alif)",
        "book_page": 218,
        "pdf_page": 727,
        "variants_note": "fn.1 saphāīa sāṁ nihārī (gazing cleanly); Part 2 Ashiq (Alif) #7",
        "lines_dev": [
            "लिताड़े नैणनि, लधो पेरु पलक मूं,",
            "नाना भाँति छॾी करे, हाजुरु हिकु ॾिसनि,",
            "महबूबनि जे मुंहुं कों, पलक न पासो कनि,",
            "सदा ग़र्क रहनि, सामी सार सरूप में।",
        ],
        "lines_roman": [
            "litāṛe naiṇani, ladho peru palaka mūṁ,",
            "nānā bhāṁti chaɗī kare, hājuru hiku ɗisani,",
            "mahabūbani je muṁhuṁ koṁ, palaka na pāso kani,",
            "sadā garqa rahani, sāmī sāra sarūpa meṁ.",
        ],
        "hi": [
            "साफ़ आँखों से निहारते हुए उन्होंने पल भर में सच्चा मार्ग पा लिया,",
            "अनेक रूपों के भ्रम छोड़कर वे एक ही प्रत्यक्ष प्रभु को देखते हैं।",
            "प्रियतम के मुखड़े से वे एक पल को भी अपनी दृष्टि नहीं मोड़ते,",
            "और, सामी कहते हैं, सदैव सार-स्वरूप में डूबे रहते हैं।",
        ],
        "en": [
            "With scrubbed, steady eyes they spotted the path in a blink,",
            "Dropping scattered shapes to see the One standing present.",
            "Never turning their gaze off the Beloved's shining face—",
            "Forever submerged, says Saami, inside essential Being.",
        ],
        "poetic_hi": (
            "निर्मल नैनों ने पल भर में पा लिया सच मार्ग,\n"
            "नाना रूप छोड़ देखें एक हाज़िर अनुराग;\n"
            "प्रीतम-मुख से पलक भर कभी न मोड़ें नैन—\n"
            "सामी सार-स्वरूप में डूबे रहें दिन-रैन।"
        ),
        "poetic_en": (
            "Washed clean, their eyes recovered the true path inside a blink,\n"
            "Dropping many shapes to watch the One standing near the brink.\n"
            "Not a flicker drifts away from the Beloved's face—\n"
            "Drenched forever inside Being in serene embrace."
        ),
        "explanation_hi": "निर्मल दृष्टि नानात्व हटाकर एक ही प्रत्यक्ष उपस्थित प्रियतम को निरंतर निहारती है।",
        "explanation_en": "Scrubbed sight drops multiplicity and rests undivided upon the Beloved.",
    },
    {
        "uid": "saami_ashiq_alif_008",
        "sloka_num": 95,
        "orig_sloka_num": 8,
        "sub_section": "Ashiq (Alif)",
        "book_page": 218,
        "pdf_page": 727,
        "variants_note": "fn.2 aṇīvārā/nokadāra (sharp-pointed), variant 'jaṁhiṁkhe/āśika (Ko.)'; Part 2 Ashiq (Alif) #8",
        "lines_dev": [
            "जेके लॻा तीर, अणियाला इश्क जा,",
            "से पसण काण पिरिनि जी, फटिया फिरनि फ़कीर,",
            "कतियाऊं कलफत जा, जाॻी सभु जंज़ीर,",
            "सामी चड़हिया सीर, सन्मुख ॾिसनि सुपिरी।",
        ],
        "lines_roman": [
            "jeke laɠā tīra, aṇiyālā iśka jā,",
            "se pasaṇa kāṇa pirini jī, phaṭiyā phirani phakīra,",
            "katiyāūṁ kalaphata jā, jāɠī sabhu jaṁjīra,",
            "sāmī caṛhiyā sīra, sanmukha ɗisani suparī.",
        ],
        "hi": [
            "जिन्हें इश्क़ के नुकीले तीर आर-पार लग गए,",
            "वे प्रियतम के दर्शन के लिए घायल होकर फ़कीर बने घूमते हैं।",
            "जागकर उन्होंने क्लेश की सारी ज़ंजीरें काट डालीं,",
            "और, सामी कहते हैं, गहरी धार पर चढ़कर अब सुंदर प्रियतम को सन्मुख देखते हैं।",
        ],
        "en": [
            "Those struck clean by love's razor-sharp arrows,",
            "Wander wounded as mendicants searching out the Beloved's sight.",
            "Waking wide, they sliced away every chain of distress—",
            "Riding the deep stream, says Saami, they see Him face to face.",
        ],
        "poetic_hi": (
            "जिसको लगे तीर तीखे इश्क़ के भरपूर,\n"
            "प्रीतम-दरस खातिर घूमे घायल-फ़कीर दूर;\n"
            "जागकर कलफ़त की सारी काट दी ज़ंजीर—\n"
            "सामी धार चढ़कर सन्मुख देखे सुंदर पीर।"
        ),
        "poetic_en": (
            "Struck cleanly by the sharp bright arrows love lets fly,\n"
            "Wounded mendicants go roaming underneath the sky.\n"
            "Awake at last, they cut loose every rattling chain of grief—\n"
            "Riding the mid-current straight toward His shining face."
        ),
        "explanation_hi": "'अणियाला तीर'—विरह की तीक्ष्ण चोट ही जागृति लाती है और क्लेश की ज़ंजीरें काटती है।",
        "explanation_en": "Love's keen arrow snaps the sleeper awake and breaks every chain of sorrow.",
    },
    {
        "uid": "saami_ashiq_alif_009",
        "sloka_num": 96,
        "orig_sloka_num": 9,
        "sub_section": "Ashiq (Alif)",
        "book_page": 218,
        "pdf_page": 727,
        "variants_note": "Part 2 Ashiq (Alif) #9",
        "lines_dev": [
            "पेही ॾिनो जन, सामी सुपीरिनि खे,",
            "पसी ऐनि अखिन सां, हिक पलक न पासो कनि,",
            "कलफत कॾी जीअ मूं, सामी सम रहनि,",
            "तां भी सिक सिखनि, लोड़े वाक़िफ़ थिया विरह जा।",
        ],
        "lines_roman": [
            "pehī ɗino jana, sāmī supīrini khe,",
            "pasī aini akhina sāṁ, hika palaka na pāso kani,",
            "kalaphata kaɗī jīa mūṁ, sāmī sama rahani,",
            "tāṁ bhī sika sikhani, loṛe vāqifa thiyā viraha jā.",
        ],
        "hi": [
            "जिन्होंने भीतर प्रवेश कर, सामी कहते हैं, सुंदर प्रियतम को देख लिया,",
            "साक्षात् अपनी आँखों से निहारकर वे एक पल को भी मुख नहीं मोड़ते।",
            "मन से सारी चिंता निकालकर वे समभाव में रहते हैं,",
            "फिर भी विरह के अनुभवी रहकर सदा प्रेम की शिक्षा ग्रहण करते रहते हैं।",
        ],
        "en": [
            "Entering within, says Saami, they beheld the lovely Beloved,",
            "Gazing straight with their own eyes, never turning once away.",
            "Clearing trouble out of heart, they stay calmly even—",
            "Yet seasoned in longing's way, keep learning love anew.",
        ],
        "poetic_hi": (
            "भीतर पैठ जिन्होंने देखा सुंदर प्रीतम राय,\n"
            "एक पलक न फिरते निज नैनों रूप समाय;\n"
            "कलफ़त काट सम भाव रहें सामी शांत गंभीर—\n"
            "विरह-वाक़िफ़ हो नित्य सीखें प्रेम-रीति धीर।"
        ),
        "poetic_en": (
            "Stepping inward, says Saami, they found the Beloved right there,\n"
            "Never glancing off the sight glowing bright and fair.\n"
            "Emptied of distress, their poised minds stay level and serene—\n"
            "Still seasoned in sweet longing for the light they've seen."
        ),
        "explanation_hi": "प्रियतम से साक्षात्कार के बाद भी सच्चे आशिक़ विरह की नम्रता और सीखने की लगन नहीं छोड़ते।",
        "explanation_en": "Even in steady union, seasoned lovers keep the humble tenderness of longing.",
    },
    {
        "uid": "saami_ashiq_alif_010",
        "sloka_num": 97,
        "orig_sloka_num": 10,
        "sub_section": "Ashiq (Alif)",
        "book_page": 219,
        "pdf_page": 728,
        "variants_note": "Part 2 Ashiq (Alif) #10; 3-line sloka",
        "lines_dev": [
            "अलइती आशिकु, कोड़िनि में को हिकड़ो,",
            "जो सामी ॾिसी सुपिरी, अंदर बाहर हिकु,",
            "ॾेई सतु तिलकु, सैल करे सभु बाग़ जो।",
        ],
        "lines_roman": [
            "alaītī āśiku, koṛini meṁ ko hikaṛo,",
            "jo sāmī ɗisī supirī, aṁdara bāhara hiku,",
            "ɗeī satu tilaku, saila kare sabhu bāga jo.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही ऐसा अनोखा आशिक़ होता है,",
            "जो, सामी कहते हैं, भीतर और बाहर एक ही सुंदर प्रभु को देखता है।",
            "माथे पर सत्य का तिलक लगाकर वह इस पूरे सृष्टि-उपवन की आनंदमय सैर करता है।",
        ],
        "en": [
            "Out of ten million souls, rare is that unearthly lover,",
            "Who sees, says Saami, one sole Beloved inside and out.",
            "Marked with the tilak of truth, he strolls the entire garden free.",
        ],
        "poetic_hi": (
            "करोड़ों में एक अनोखा आशिक़ मिल पावे,\n"
            "भीतर-बाहर एक ही सामी सुपिरी दरसावे;\n"
            "सत्य का तिलक लगा माथे सैल करे संसार—\n"
            "पूरा बाग़ लगे उसे प्रीतम का दरबार।"
        ),
        "poetic_en": (
            "One radiant lover stands out rare from millions passing by,\n"
            "Seeing one Beloved shine inside and in the sky.\n"
            "Bearing truth's quiet brow-mark, carefree he walks the grove—\n"
            "Every corner of the garden blooms as a house of love."
        ),
        "explanation_hi": "'सतु तिलकु'—भीतर-बाहर अद्वैत दर्शन होते ही संपूर्ण जगत उद्यान की सैर बन जाता है।",
        "explanation_en": "Wearing truth's brow-mark turns the whole world into a sunlit garden stroll.",
    },
    {
        "uid": "saami_ashiq_alif_011",
        "sloka_num": 98,
        "orig_sloka_num": 11,
        "sub_section": "Ashiq (Alif)",
        "book_page": 219,
        "pdf_page": 728,
        "variants_note": "fn.1 rukha (direction/face), variant 'sika (Ko.)'; Part 2 Ashiq (Alif) #11",
        "lines_dev": [
            "बेहनि कीन भजनि, आशिक अॻियां अजीब जी,",
            "सामी रुखु सही करे, आज्ञा मंझि रहनि,",
            "जीअण मरण दुख सुख जो, संसो सोचु न कनि,",
            "हलाया हलनि, जाण वञाई पांहिंजी।",
        ],
        "lines_roman": [
            "behani kīna bhajani, āśika aɠiyāṁ ajība jī,",
            "sāmī rukhu sahī kare, ājñā maṁjhi rahani,",
            "jīaṇa maraṇa dukha sukha jo, saṁso socu na kani,",
            "halāyā halani, jāṇa vañāī pāṁhiṁjī.",
        ],
        "hi": [
            "आशिक़ उस अद्भुत प्रभु के सामने खड़े रहकर कभी पीठ दिखाकर नहीं भागते,",
            "सामी कहते हैं, सही दिशा पहचानकर वे उसकी आज्ञा में ही रहते हैं।",
            "जीवन-मरण और सुख-दुःख का कोई संशय या शोक वे नहीं करते,",
            "अपनी चतुरई खोकर वे बस उसी के चलाए सहज ही चलते हैं।",
        ],
        "en": [
            "Lovers stand their ground before the Wondrous One, never fleeing,",
            "Facing His direction squarely, says Saami, under His command.",
            "Untroubled by birth, death, joy, or sorrow's changing tide—",
            "Dropping self-conceit, they walk wherever He guides them.",
        ],
        "poetic_hi": (
            "अद्भुत प्रभु के सामने आशिक़ भागें नाहिं,\n"
            "सामी सही दिशा लख रहें आज्ञा मांहि;\n"
            "जीना-मरना दुख-सुख संशय न धरें पास—\n"
            "चतुराई भुला चलें उसी के चलाए दास।"
        ),
        "poetic_en": (
            "Standing before the Wondrous One, lovers never turn and run,\n"
            "Facing His bright compass squarely till the day is done.\n"
            "Unshaken by birth, dying, pain, or passing ease—\n"
            "Letting clever plans go, they move as He decrees."
        ),
        "explanation_hi": "'हलाया हलनि'—अपनी चालाकी छोड़कर प्रभु की मर्ज़ी से चलना ही निर्भय आशिक़ी है।",
        "explanation_en": "Dropping self-will to walk as guided removes all worry of birth, death, and fortune.",
    },
    {
        "uid": "saami_ashiq_alif_012",
        "sloka_num": 99,
        "orig_sloka_num": 12,
        "sub_section": "Ashiq (Alif)",
        "book_page": 219,
        "pdf_page": 728,
        "variants_note": "Part 2 Ashiq (Alif) #12; world pays homage",
        "lines_dev": [
            "दौलतिनि जो दमु, गुझो रहे न गोठ में,",
            "जाॻी कियो जन ज़ोर सां, बलाऊं भसमु,",
            "रखनि न रतीअ जेतरी, कहिंसां गोदड़ो ग़मु,",
            "सामी सभु आलमु, झुकी भरे मुजरा।",
        ],
        "lines_roman": [
            "daulatini jo damu, gujho rahe na goṭha meṁ,",
            "jāɠī kiyo jana jora sāṁ, balāūṁ bhasamu,",
            "rakhani na ratīa jetarī, kahiṁsāṁ goḍaṛo gamu,",
            "sāmī sabhu ālamu, jhukī bhare mujarā.",
        ],
        "hi": [
            "आत्म-दौलत से समृद्ध आशिक़ की महक गाँव-बस्ती में छिपकर नहीं रहती,",
            "जागकर उसने पूरे बल से सारी बाधाओं और विपत्तियों को भस्म कर दिया।",
            "किसी से भी वह रत्ती भर ग़म या दुराव नहीं रखता—",
            "सामी कहते हैं, पूरा संसार स्वयं झुककर उसे सलाम करता है।",
        ],
        "en": [
            "The breath of spiritually wealthy lovers cannot stay hidden in town,",
            "Waking in strength, they burned every lurking affliction to ash.",
            "Carrying not a grain of grievance toward a single soul—",
            "The whole wide world, says Saami, bows down to salute them.",
        ],
        "poetic_hi": (
            "आत्म-धनी का दम कभी छुपे न जग-ग्राम,\n"
            "जागकर पूरे ज़ोर से किया विपदा भस्म तमाम;\n"
            "रत्ती भर भी ग़म न रखें किसी से संसार—\n"
            "सामी सारा आलम झुक करे मुजरा बारंबार।"
        ),
        "poetic_en": (
            "True wealth's fragrance never hides behind a village door,\n"
            "Awake in strength, they burn affliction to ash upon the floor.\n"
            "Not a crumb of bitterness lingers toward a soul—\n"
            "Till the whole world bows politely before a heart made whole."
        ),
        "explanation_hi": "जिसके भीतर किसी के लिए द्वेष न हो और विपत्तियाँ भस्म हो चुकी हों, सारा संसार स्वतः उसका सम्मान करता है।",
        "explanation_en": "A heart purged of grievance earns effortless respect from the whole world.",
    },
    {
        "uid": "saami_ashiq_alif_013",
        "sloka_num": 100,
        "orig_sloka_num": 13,
        "sub_section": "Ashiq (Alif)",
        "book_page": 220,
        "pdf_page": 729,
        "variants_note": "Part 2 Ashiq (Alif) #13; boundless been/harp",
        "lines_dev": [
            "बुधी बेहद बीन, आशिक सभु अलॻु थिया,",
            "ॾिसी मुंहुं महबूब जो, मुशिकनि कुशिकनि कीन,",
            "रहनि पांहिंजे हाल में, सामी चए तल्लीन,",
            "जीएं जल कों मीन, पलक पराहूं न थीए।",
        ],
        "lines_roman": [
            "budhī behada bīna, āśika sabhu alaɠu thiyā,",
            "ɗisī muṁhuṁ mahabūba jo, muśikani kuśikani kīna,",
            "rahani pāṁhiṁje hāla meṁ, sāmī cae tallīna,",
            "jīeṁ jala koṁ mīna, palaka parāhūṁ na thīe.",
        ],
        "hi": [
            "असीम वीणा (बेहद बीन) का नाद सुनकर सभी आशिक़ संसार से निराले हो गए,",
            "प्रियतम का मुखड़ा देखकर उन्हें कोई शिकायत या क्लेश नहीं रह गया।",
            "सामी कहते हैं, वे अपने सहज हाल में पूरी तरह तल्लीन रहते हैं,",
            "जैसे मछली पानी से एक पल के लिए भी दूर नहीं होती।",
        ],
        "en": [
            "Hearing the boundless lute, lovers stepped cleanly apart,",
            "Sighting the Beloved's face swept every gripe away.",
            "Deeply absorbed inside their calm, says Saami, they abide—",
            "Like a fish never blinking off the water at its side.",
        ],
        "poetic_hi": (
            "बेहद बीन सुन आशिक़ हुए सबसे निराल,\n"
            "प्रीतम-मुख देख मिट गए सब शिकवे-सवाल;\n"
            "निज हाल में तल्लीन रहें सामी अखंड धार—\n"
            "ज्यों जल से एक पल न दूर हो मीन का प्यार।"
        ),
        "poetic_en": (
            "Catching the shoreless lute, they stepped free of crowded clamor,\n"
            "One look upon the Friend cleared out all gripe and stammer.\n"
            "Folded quietly inside their natural state they rest—\n"
            "Like fish that never blink away from water's cool breast."
        ),
        "explanation_hi": "'बेहद बीन'—अनाहत वीणा की ध्वनि सुनते ही सारी शिकायतें गलकर एकरस तल्लीनता बन जाती हैं।",
        "explanation_en": "Hearing the boundless inner lute melts every grievance into fish-like constancy.",
    },
    {
        "uid": "saami_ashiq_alif_014",
        "sloka_num": 101,
        "orig_sloka_num": 14,
        "sub_section": "Ashiq (Alif)",
        "book_page": 220,
        "pdf_page": 729,
        "variants_note": "fn.1 sika/abhyāsa kani (cultivate); Part 2 Ashiq (Alif) #14",
        "lines_dev": [
            "पाणी था भरनि, आशिक ॻाल्हि इश्क जी,",
            "सामी चए संसार में, हुनर साणु हलनि,",
            "सुतह सिध सही कियो, इहो भेदु पलनि,",
            "जाॻी ॾिठो जनि, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "pāṇī thā bharani, āśika ɠālhi iśka jī,",
            "sāmī cae saṁsāra meṁ, hunara sāṇu halani,",
            "sutaha sidha sahī kiyo, iho bhedu palani,",
            "jāɠī ɗiṭho jani, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "सच्चे आशिक़ मानो इश्क़ के गहरे सरोवर से नित्य पानी भरते रहते हैं,",
            "सामी कहते हैं, संसार में वे बड़े कौशल और संयत हुनर से चलते हैं।",
            "अपने आप सिद्ध हुए इस सीधे भेद को वे हृदय में सँभालते हैं,",
            "कि उन्होंने जागकर अपनी ही आँखों से अपने आत्म-स्वरूप को देख लिया।",
        ],
        "en": [
            "Lovers quietly draw water from love's deep, living well,",
            "Walking through the world, says Saami, with graceful skill.",
            "They cherish this simple mystery revealed without a strain—",
            "Waking wide to behold themselves directly with their own eyes.",
        ],
        "poetic_hi": (
            "इश्क़-सरोवर से आशिक़ नित भरें अमिट नीर,\n"
            "सामी जग में हुनर संग चलें शांत और धीर;\n"
            "सहज-सिद्ध यह भेद सहेजा हिया के पास—\n"
            "निज नैनों खुद देख लिया निज आत्म-उजास।"
        ),
        "poetic_en": (
            "Quietly they dip their jars deep in love's bright well,\n"
            "Moving through this busy world gracefully and well.\n"
            "Treasuring the open truth found without pretense—\n"
            "Waking up to see themselves past every borrowed lens."
        ),
        "explanation_hi": "'हुनर साणु हलनि'—आत्म-साक्षात्कार से प्राप्त कौशल संसार में रहते हुए सहज संतुलन सिखाता है।",
        "explanation_en": "Self-realization gives quiet craft to move gracefully amid daily life.",
    },
    {
        "uid": "saami_ashiq_alif_015",
        "sloka_num": 102,
        "orig_sloka_num": 15,
        "sub_section": "Ashiq (Alif)",
        "book_page": 220,
        "pdf_page": 729,
        "variants_note": "Part 2 Ashiq (Alif) #15",
        "lines_dev": [
            "प्रीत रखी पूरी, आशिक चड़हिया अच ते,",
            "सामी काण सजन जी, सनाऊं सूरी,",
            "खल लाहे ॾियनि पांहिंजी, हथिन हजूरी,",
            "नैननि सां नूरी, लख लाई लालु थिया।",
        ],
        "lines_roman": [
            "prīta rakhī pūrī, āśika caṛhiyā aca te,",
            "sāmī kāṇa sajana jī, sanāūṁ sūrī,",
            "khala lāhe ɗiyani pāṁhiṁjī, hathina hajūrī,",
            "nainani sāṁ nūrī, lakha lāī lālu thiyā.",
        ],
        "hi": [
            "पूर्ण प्रीति रखकर आशिक़ सर्वोच्च शिखर पर चढ़ गए,",
            "सामी कहते हैं, प्रियतम की लाज रखते हुए उन्होंने शूली भी स्वीकार कर ली।",
            "स्वयं प्रत्यक्ष उपस्थित रहकर अपने हाथों अपनी अहं-खाल उतार दी,",
            "और ज्योतिर्मय नेत्रों से उस अनंत का दर्शन कर स्वयं लाल हो गए।",
        ],
        "en": [
            "Keeping love whole, true lovers ascended the summit high,",
            "Enduring the stake itself, says Saami, for the Friend's honor.",
            "Standing present, with their own hands they peeled off ego's hide—",
            "Fixing radiant eyes on the Unseen, they turned ruby-red.",
        ],
        "poetic_hi": (
            "पूरी प्रीत निभाकर आशिक़ चढ़े ऊँचे शिखर,\n"
            "सामी सजन-काण खातिर सूली भी ली धर;\n"
            "अपने हाथ निज खाल उतार बने हजूर—\n"
            "नैनों में नूर समाते हुए लाल भरपूर।"
        ),
        "poetic_en": (
            "Keeping love intact, they climbed high onto the peak,\n"
            "Bearing even the gallows lightly without growing weak.\n"
            "With willing hands they slipped off pride before His open face—\n"
            "Shining ruby-bright inside radiant vision's grace."
        ),
        "explanation_hi": "'नैननि सां नूरी, लख लाई लालु थिया'—अनंत पर दृष्टि टिकते ही साधक स्वयं उसी ज्योति के रंग में रँग जाता है।",
        "explanation_en": "Fixing radiant eyes on the Unseen dyes the lover into its glowing ruby light.",
    },
    {
        "uid": "saami_ashiq_alif_016",
        "sloka_num": 103,
        "orig_sloka_num": 16,
        "sub_section": "Ashiq (Alif)",
        "book_page": 221,
        "pdf_page": 730,
        "variants_note": "Part 2 Ashiq (Alif) #16; 3-line sloka",
        "lines_dev": [
            "अलइती इश्कु, लोरी लॻो जन खे,",
            "से कहिंखे चवनि कीनकी, लधो लपेटियो लखु,",
            "अंदर बाहर हिकु, सामी ॾिसनि सुपिरी।",
        ],
        "lines_roman": [
            "alaītī iśku, lorī laɠo jana khe,",
            "se kahiṁkhe cavani kīnakī, ladho lapeṭiyo lakhu,",
            "aṁdara bāhara hiku, sāmī ɗisani suparī.",
        ],
        "hi": [
            "जिन पर उस अनोखे इश्क़ की मधुर लोरी और धुन सवार हो गई,",
            "वे किसी को कुछ बताते नहीं—चुपचाप उस अमूल्य अनंत को पाकर सहेजे रहते हैं।",
            "सामी कहते हैं, वे भीतर और बाहर एक ही सुंदर प्रियतम को देखते हैं।",
        ],
        "en": [
            "Over whom that rare love sang its lulling, secret pull,",
            "Tell nobody aloud—quietly folding the Unseen inside.",
            "Within and without, says Saami, they see the single Beloved.",
        ],
        "poetic_hi": (
            "अद्भुत इश्क़ की लोरी जिसको मन लग जाए,\n"
            "कहें न किसी से कुछ चुप लपेटे लख पाएं;\n"
            "भीतर-बाहर एक ही सामी सुपिरी दिखे—\n"
            "मौन-मगन उस रस का कोई वर्णन न लिखे।"
        ),
        "poetic_en": (
            "Over whom love's rare lullaby casts its quiet hum,\n"
            "Holds the priceless Unseen close without a boastful drum.\n"
            "Inside and out alike, says Saami, plain before the eye—\n"
            "One single Beloved fills the earth and open sky."
        ),
        "explanation_hi": "'लधो लपेटियो लखु'—सर्वोच्च उपलब्धि को दिखावे में नहीं, बल्कि मौन हृदय में सहेजा जाता है।",
        "explanation_en": "The priceless Unseen is best folded quietly inside rather than paraded aloud.",
    },
    {
        "uid": "saami_ashiq_alif_017",
        "sloka_num": 104,
        "orig_sloka_num": 17,
        "sub_section": "Ashiq (Alif)",
        "book_page": 221,
        "pdf_page": 730,
        "variants_note": "fn.1 tīru (shore/bank), fn.2 sarba-jña (all-knowing); Part 2 Ashiq (Alif) #17",
        "lines_dev": [
            "आशिक अनिह डगु, गुर-गमु लधो घर मूं,",
            "तंहिं में तदरूपु थी, परची रखियाऊं पगु,",
            "पहुता पूरण पद में, साक्षी थी सरबगु,",
            "जाॻी ॾिनाऊं जगु, सामी सभु सुपिनो।",
        ],
        "lines_roman": [
            "āśika aniha ḍagu, gura-gamu ladho ghara mūṁ,",
            "taṁhiṁ meṁ tadarūpu thī, paracī rakhiyāūṁ pagu,",
            "pahutā pūraṇa pada meṁ, sākṣī thī sarabagu,",
            "jāɠī ɗināūṁ jagu, sāmī sabhu supino.",
        ],
        "hi": [
            "असीम राह वाले आशिक़ ने गुरु-गम का मार्ग अपने ही घर से खोज लिया,",
            "उसी में तद्रूप होकर और भली-भाँति परखकर उसने अपना कदम रखा।",
            "साक्षी और सर्वज्ञ होकर वह पूर्ण पद तक जा पहुँचा,",
            "और जागकर, सामी कहते हैं, पूरे संसार को एक सपना जान लिया।",
        ],
        "en": [
            "Boundless-footed lovers uncovered Guru-lore inside their homes,",
            "Growing one with it, testing well where every step belongs.",
            "Standing as all-knowing witness, they reached the whole estate—",
            "And waking wide, says Saami, saw this world is only dream.",
        ],
        "poetic_hi": (
            "असीम पथिक आशिक़ ने घर में पाया गुरु-गम द्वार,\n"
            "तद्रूप हो परख के रखा पक्का कदम उधार;\n"
            "साक्षी-सर्वज्ञ बन पहुंचा पूरण पद अचल—\n"
            "सामी जागकर देखा जग केवल स्वप्न-सकल।"
        ),
        "poetic_en": (
            "Endless-striding lovers found Guru-wisdom right at home,\n"
            "Testing every foothold close before they chose to roam.\n"
            "All-knowing witnesses, they stepped onto the boundless floor—\n"
            "Waking clean, says Saami, to see earth as dream once more."
        ),
        "explanation_hi": "'गुर-गमु लधो घर मूं'—बाहरी तीर्थाटन से नहीं, अपने घर के भीतर से ही पूर्ण पद और स्वप्न-बोध मिलता है।",
        "explanation_en": "Guru-wisdom lives right at home, awakening witness-knowledge that sees the world as dream.",
    },
    {
        "uid": "saami_ashiq_alif_018",
        "sloka_num": 105,
        "orig_sloka_num": 18,
        "sub_section": "Ashiq (Alif)",
        "book_page": 221,
        "pdf_page": 730,
        "variants_note": "fn.3 āsaro (shelter/support); Part 2 Ashiq (Alif) #18; 3-line sloka",
        "lines_dev": [
            "आशिकनि अचणु, पांहिंजो घरु कियो पाणहीं,",
            "समझी ॾिनाऊं जीअ में, कूड़ो कलपित मड़हु,",
            "वठनी वेना ओटु, सामी सुपीरिनि जो।",
        ],
        "lines_roman": [
            "āśikani acaṇu, pāṁhiṁjo gharu kiyo pāṇahīṁ,",
            "samajhī ɗināūṁ jīa meṁ, kūṛo kalapita maṛahu,",
            "vaṭhanī venā oṭu, sāmī supīrini jo.",
        ],
        "hi": [
            "आशिक़ों ने स्वयं अपना सच्चा घर अपने ही भीतर बना लिया,",
            "हृदय में समझकर उन्होंने कल्पना के झूठे झोंपड़े को छोड़ दिया।",
            "और, सामी कहते हैं, वे अब केवल सुंदर प्रियतम की ओट लेकर बैठे हैं।",
        ],
        "en": [
            "Lovers built their lasting home right inside themselves,",
            "Seeing through the hollow hut that fantasy had patched.",
            "Now, says Saami, they shelter solely in the Beloved's shade.",
        ],
        "poetic_hi": (
            "आशिक़ों ने खुद अपना घर भीतर लिया बनाय,\n"
            "कल्पना का झूठा मड़ह मन से दिया बहाय;\n"
            "अब सामी ओट लेकर बैठे सुपिरी के पास—\n"
            "अटल छांव पाकर मिटे जग के झूठे त्रास।"
        ),
        "poetic_en": (
            "True lovers raised their lasting house deep in their own heart,\n"
            "Letting daydream's leaky shed fall quietly apart.\n"
            "Resting calm, says Saami, beneath the Beloved's eaves—\n"
            "Protected from the shifting storms a hollow shelter leaves."
        ),
        "explanation_hi": "कल्पना का झूठा मड़ह छोड़कर प्रियतम की ओट लेना ही सुरक्षित घर है।",
        "explanation_en": "Trading fantasy's fragile shack for the Beloved's shelter builds a lasting home.",
    },
    {
        "uid": "saami_ashiq_alif_019",
        "sloka_num": 106,
        "orig_sloka_num": 19,
        "sub_section": "Ashiq (Alif)",
        "book_page": 222,
        "pdf_page": 731,
        "variants_note": "Part 2 Ashiq (Alif) #19",
        "lines_dev": [
            "पुकारी वेदांत, सारु लखाए सभु खे,",
            "समझे को सामी चए, आशिकु इशारत,",
            "पूरणु जाणी पीअ खे, मेटे मोह ममत,",
            "सदा करे महब्बत, संतनि सचारनि जी।",
        ],
        "lines_roman": [
            "pukārī vedāṁta, sāru lakhāe sabhu khe,",
            "samajhe ko sāmī cae, āśiku iśārata,",
            "pūraṇu jāṇī pīa khe, meṭe moha mamata,",
            "sadā kare mahabbata, saṁtani sacārani jī.",
        ],
        "hi": [
            "वेदांत पुकार-पुकार कर सबको जीवन का सार समझाता है,",
            "पर, सामी कहते हैं, कोई सच्चा आशिक़ ही उसका सूक्ष्म संकेत समझ पाता है।",
            "प्रियतम को पूर्ण जानकर वह मोह और ममता मिटा देता है,",
            "और सदैव सत्यनिष्ठ संतों से हार्दिक प्रेम रखता है।",
        ],
        "en": [
            "Vedanta cries aloud to point the essence out to all,",
            "Yet only a lover, says Saami, catches the quiet hint.",
            "Knowing the Beloved complete, he clears clinging and pride—",
            "Forever cherishing the love of honest, steady saints.",
        ],
        "poetic_hi": (
            "वेदांत पुकारे सबको सार-तत्त्व पहचान,\n"
            "सामी कोई आशिक़ ही समझे इशारा महान;\n"
            "प्रीतम पूर्ण जान मिटाए मोह और ममत्व—\n"
            "सदा प्रेम करे उन सच्चे संतों का तत्त्व।"
        ),
        "poetic_en": (
            "Vedanta heralds truth aloud for every ear to hear,\n"
            "Yet only lovers read its quiet gesture crystal clear.\n"
            "Knowing the Friend complete, they wipe clinging cleanly off—\n"
            "Forever treasuring honest saints where scoffers merely scoff."
        ),
        "explanation_hi": "वेदांत का संकेत शब्दों की बहस नहीं, बल्कि मोह मिटाकर सच्चे संतों से प्रेम करना है।",
        "explanation_en": "Only love catches Vedanta's subtle hint: shed clinging and honor genuine saints.",
    },
    {
        "uid": "saami_ashiq_alif_020",
        "sloka_num": 107,
        "orig_sloka_num": 20,
        "sub_section": "Ashiq (Alif)",
        "book_page": 222,
        "pdf_page": 731,
        "variants_note": "fn.1 sacā, fn.2 ghaṭa (vessel/shore); Part 2 Ashiq (Alif) #20; trio #20-22",
        "lines_dev": [
            "फुरणी किया फोका, फोरी जीअ जहान जा,",
            "पवनि भउ सागर में, मति पाई मोका,",
            "को आशिकु चड़हियो अच ते, लंघी तिन्ही लोका,",
            "जंहिंखे रमज रोका, सामी ॾिनी सतगुरूअ।",
        ],
        "lines_roman": [
            "phuraṇī kiyā phokā, phorī jīa jahāna jā,",
            "pavani bhau sāgara meṁ, mati pāī mokā,",
            "ko āśiku caṛhiyo aca te, laṁghī tinhī lokā,",
            "jaṁhiṁkhe ramaja rokā, sāmī ɗinī satagurūa.",
        ],
        "hi": [
            "मन की चंचल फुरना ने संसार के जीवों को खोखला और बेसुध कर दिया है,",
            "गलत बुद्धि से मौके गँवाकर वे भव-सागर में गिर पड़ते हैं।",
            "कोई बिरला आशिक़ ही तीनों लोक लाँघकर उस परम शिखर पर चढ़ सका,",
            "जिसे, सामी कहते हैं, सतगुरु ने नकद और प्रत्यक्ष रहस्य सौंप दिया।",
        ],
        "en": [
            "Restless thoughts emptied out the souls across this earth,",
            "Losing their chance through clouded minds, they drop into fear's sea.",
            "Rare is the lover crossing all three worlds onto the peak—",
            "Handed the direct cash-true secret, says Saami, by his Guru.",
        ],
        "poetic_hi": (
            "फुरना ने जीवों को किया खाली और अचेत,\n"
            "चूक गए अवसर भव-सागर डूबे रेत;\n"
            "बिरला आशिक़ तीनों लोक लांघ चढ़ा शिखर पार—\n"
            "सामी सतगुरु दे गए नकद रहस्य का सार।"
        ),
        "poetic_en": (
            "Buzzing thoughts hollowed out the crowd across the land,\n"
            "Slipping into fear's deep tide with chances left on sand.\n"
            "Rare is the lover stepping past three worlds onto the crest—\n"
            "Paid the live, direct secret straight from the Guru's breast."
        ),
        "explanation_hi": "'रमज रोका'—सद्गुरु से मिला सीधा अनुभूत रहस्य ही तीनों लोकों के पार पहुँचाता है।",
        "explanation_en": "Only the Guru's direct secret carries a lover beyond all three restless worlds.",
    },
    {
        "uid": "saami_ashiq_alif_021",
        "sloka_num": 108,
        "orig_sloka_num": 21,
        "sub_section": "Ashiq (Alif)",
        "book_page": 222,
        "pdf_page": 731,
        "variants_note": "fn.3 fārighu (free); Part 2 Ashiq (Alif) #21; companion to #20",
        "lines_dev": [
            "फुरणी कों फारिकु, सामी रहे को सूरमो,",
            "जंहिंखे ॾिनो सतगुरूअ, ऐनि अबेद इश्कु,",
            "वेनो अनिह तखत ते, लाई सतु तिलकु,",
            "हरदमु ॾिसी हिकु, अंदर बाहर आतमा।",
        ],
        "lines_roman": [
            "phuraṇī koṁ phāriku, sāmī rahe ko sūramo,",
            "jaṁhiṁkhe ɗino satagurūa, aini abeda iśku,",
            "veno aniha takhata te, lāī satu tilaku,",
            "haradamu ɗisī hiku, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "कोई शूरवीर ही, सामी कहते हैं, चंचल फुरना से मुक्त रह पाता है,",
            "जिसे सतगुरु ने साक्षात् अद्वैत इश्क़ का वरदान दे दिया।",
            "सत्य का तिलक लगाकर वह अद्वितीय तख़्त पर जा बैठता है,",
            "और हर पल भीतर और बाहर एक ही आत्मा को देखता है।",
        ],
        "en": [
            "Only a hero, says Saami, stays free of buzzing thoughts,",
            "Once the true Guru grants direct, non-dual love.",
            "Marked with truth's tilak, he sits upon the matchless throne—",
            "Every breath beholding one sole Self inside and out.",
        ],
        "poetic_hi": (
            "फुरना से मुक्त रहे कोई शूरवीर सुजान,\n"
            "जिसे सतगुरु दे गए अभेद इश्क़ का ज्ञान;\n"
            "सत्य-तिलक लगा बैठा अनिह तख़्त पर आज—\n"
            "हरदम भीतर-बाहर एक आत्म-तेज का राज।"
        ),
        "poetic_en": (
            "Rare is the warrior standing clear of mind's incessant hum,\n"
            "Blessed once the Guru gifts non-dual love to come.\n"
            "Wearing truth's brow-mark, seated firm upon that matchless chair—\n"
            "Every breath beholds one Self shining everywhere."
        ),
        "explanation_hi": "चंचल विचारों से मुक्ति किसी साधारण प्रयास से नहीं, बल्कि सतगुरु के अद्वैत प्रेम से सधती है।",
        "explanation_en": "Heroic freedom from mental noise blooms when non-dual love crowns the brow.",
    },
    {
        "uid": "saami_ashiq_alif_022",
        "sloka_num": 109,
        "orig_sloka_num": 22,
        "sub_section": "Ashiq (Alif)",
        "book_page": 223,
        "pdf_page": 732,
        "variants_note": "fn.1 śoka/cintāūṁ (sorrows); Part 2 Ashiq (Alif) #22; closes trio #20-22",
        "lines_dev": [
            "फुरणी फुरी फोक, किया जीअ जहान जा,",
            "परचनि जाणनि पाण खे, सामी सहनि सोक,",
            "को आशिकु चड़हियो अच ते, लंघी तिन्ही लोक,",
            "मारी वेनो झोक, आधी अती घर में।",
        ],
        "lines_roman": [
            "phuraṇī phurī phoka, kiyā jīa jahāna jā,",
            "paracani jāṇani pāṇa khe, sāmī sahani soka,",
            "ko āśiku caṛhiyo aca te, laṁghī tinhī lokā,",
            "mārī veno jhoka, ādhī atī ghara meṁ.",
        ],
        "hi": [
            "व्यर्थ फुरना ने संसार के जीवों को खोखला और अशांत बना दिया,",
            "स्वयं को जाने बिना वे सदा शोक और चिंताएँ झेलते रहते हैं।",
            "कोई बिरला आशिक़ ही तीनों लोक लाँघकर उस शिखर पर चढ़ा—",
            "और आधी रात को अपने ही घर में चुपचाप आसन मारकर बैठ गया।",
        ],
        "en": [
            "Idle thoughts swept through and hollowed out the crowd,",
            "Forgetting themselves, says Saami, they swallow grief on grief.",
            "Only a rare lover vaulted all three worlds onto the peak—",
            "Dropping anchor quietly inside his house at midnight.",
        ],
        "poetic_hi": (
            "फुरना ने खोखला किया सारा जग-संसार,\n"
            "बिन निज-पहचान सहते शोक और भार;\n"
            "बिरला आशिक़ तीनों लोक लांघ चढ़ा शिखर-पार—\n"
            "आधी रात निज घर में मार लिया आराम-द्वार।"
        ),
        "poetic_en": (
            "Stray ripples swept across the earth and left its seekers dry,\n"
            "Forgetting who they are, they bear sorrow's endless cry.\n"
            "One rare lover leaped all three worlds straight to the height—\n"
            "Pitching camp inside his own home at the quiet midnight."
        ),
        "explanation_hi": "'आधी अती घर में'—संसार के तीन लोक पार कर आशिक़ अंततः अपने ही मौन घर में विश्राम पाता है।",
        "explanation_en": "Past all three worlds, the lover settles home inside midnight stillness.",
    },
    {
        "uid": "saami_ashiq_alif_023",
        "sloka_num": 110,
        "orig_sloka_num": 23,
        "sub_section": "Ashiq (Alif)",
        "book_page": 223,
        "pdf_page": 732,
        "variants_note": "Part 2 Ashiq (Alif) #23; playful lover's quarrel with God",
        "lines_dev": [
            "आशिकनि झेड़ो, सामी लायो यार सां,",
            "विझीन कोहु बिचीअ में, कूड़ो बखेड़ो,",
            "असां कियो तुंहिंजो, ॾोह गुनाहु केहड़ो?",
            "वेही निबेड़ो, सन्मुख करि कहिं जी।",
        ],
        "lines_roman": [
            "āśikani jheṛo, sāmī lāyo yāra sāṁ,",
            "vijhīna kohu bicīa meṁ, kūṛo bakheṛo,",
            "asāṁ kiyo tuṁhiṁjo, ɗoha gunāhu kehaṛo?",
            "vehī nibeṛo, sanmukha kari kahiṁ jī.",
        ],
        "hi": [
            "आशिक़ों ने, सामी कहते हैं, अपने यार से ही मीठा झगड़ा ठान लिया—",
            "तू हम दोनों के बीच यह झूठा बखेड़ा क्यों डाल रहा है?",
            "आख़िर हमने तेरा कौन-सा अपराध या गुनाह किया है?",
            "आ जा, आमने-सामने बैठकर अभी सारा हिसाब निपटा लें!",
        ],
        "en": [
            "Lovers picked a bold, playful quarrel straight with their Friend:",
            "Why toss this hollow static right between the two of us?",
            "What crime or trespass have we ever committed against You?",
            "Sit down face to face right now and settle this whole case!",
        ],
        "poetic_hi": (
            "आशिक़ों ने सामी ठाना यार संग मीठा झेड़,\n"
            "बीच में क्यों डाल रहे हो झूठा भेद-बखेड़?\n"
            "कहो हमने कौन गुनाह या दोष किया है आज—\n"
            "आ बैठ सन्मुख निपटा लें सारा प्रेम-काज!"
        ),
        "poetic_en": (
            "Bold lovers start a teasing fight right with their dearest Friend:\n"
            "Why pile this hollow quarrel where our meetings never end?\n"
            "Name the fault or trespass we have ever done to You—\n"
            "Sit face to face right here and settle every ledger true!"
        ),
        "explanation_hi": "सूर और बुल्ले शाह की ही तरह सामी का यह प्रणय-कलह प्रभु से परम आत्मीयता और अधिकार-भाव दर्शाता है।",
        "explanation_en": "Playful scolding shows fearless intimacy—demanding God sit down and settle things face to face.",
    },
    {
        "uid": "saami_ashiq_alif_024",
        "sloka_num": 111,
        "orig_sloka_num": 24,
        "sub_section": "Ashiq (Alif)",
        "book_page": 223,
        "pdf_page": 732,
        "variants_note": "fn.1 judā, fn.2 śoka/cintāūṁ; variant 'gharo (Ko.)'; Part 2 Ashiq (Alif) #24",
        "lines_dev": [
            "आशिकनि अंतमु, लधी संद समझ जी,",
            "पाणु कॾी थिया पाण में, सामी चए सोकमु,",
            "चड़ही वेना चोड़ोल में, लाहे गोदड़ो ग़मु,",
            "दोसत बाझूं दमु, खाली कॾनि कोनको।",
        ],
        "lines_roman": [
            "āśikani aṁtamu, ladhī saṁda samajha jī,",
            "pāṇu kaɗī thiyā pāṇa meṁ, sāmī cae sokamu,",
            "caṛhī venā coṛola meṁ, lāhe goḍaṛo gamu,",
            "dosata bājhūṁ damu, khālī kaɗani konako.",
        ],
        "hi": [
            "अंततः आशिक़ों ने सच्ची समझ की सीमा और मर्म को पा लिया,",
            "अपने आप से अलग होकर, सामी कहते हैं, वे आत्म-सुख में स्थित हो गए।",
            "शोक और ग़म की गठरी उतारकर वे आनंद की शाही पालकी में बैठ गए—",
            "अब प्रियतम की याद के बिना वे एक भी साँस खाली नहीं छोड़ते।",
        ],
        "en": [
            "At last the lovers grasped the crowning limit of clear sense,",
            "Stepping free of small self into quiet ease, says Saami.",
            "Dropping heavy grief, they mounted bliss's lofty chair—",
            "Never letting one bare breath pass empty of the Friend.",
        ],
        "poetic_hi": (
            "आशिक़ों ने पा लिया सच्ची समझ का अंत,\n"
            "आप को निकाल निज सुख में टिके सामी संत;\n"
            "शोक-ग़म की गठरी उतार चोड़ोल पर सवार—\n"
            "प्रीतम बिन एक भी साँस न छोड़ें वे बेकार।"
        ),
        "poetic_en": (
            "At last they reached the utmost edge of understanding clear,\n"
            "Stepping out of narrow self to settle calm right here.\n"
            "Unloading grief, they climbed aloft on joy's high palanquin—\n"
            "Not a single breath runs empty of the Friend within."
        ),
        "explanation_hi": "'दोसत बाझूं दमु खाली न कॾनि'—आशिक़ी की चरम दशा हर एक साँस को प्रियतम-स्मरण से भर देती है।",
        "explanation_en": "Peak understanding wastes not a single breath outside remembrance of the Beloved.",
    },
]
