#!/usr/bin/env python3
"""Batch 5.10m: Suhagani (Alif) #19-32 (san_0570.pdf pp.783-787, book pp.274-278, Part 2).

Extends existing pilot chapter 'suhagani' (UID 'saami_ang_05_suhagani', id=5),
following pilot slokas #10-18.
14 visually proofed slokas; highlights include inner adornment (#19, #23),
cooling the three fevers (#24), Ganga-Gaya-Mecca behind (#29), and seven doors in the chest (#30).
"""
from __future__ import annotations

CHAPTER_ID = "suhagani"
CHAPTER_UID = "saami_ang_05_suhagani"

SLOKAS: list[dict] = [
    {
        "uid": "saami_suhagani_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Suhagani (Alif)",
        "book_page": 274,
        "pdf_page": 783,
        "variants_note": "Part 2 Suhagani (Alif) #19",
        "lines_dev": [
            "सुहागणि सींगारु, करे कीन कलपित जा,",
            "परची पांहिंजे पीअ सां, लाई जंहिं लिव तार,",
            "अठई पहर अंदर में, सामी रखी सनियारु,",
            "भोगे भोग अपार, तां भी रहे अलेपु आकास जान।",
        ],
        "lines_roman": [
            "suhāgaṇi sīṁgāru, kare kīna kalapita jā,",
            "paracī pāṁhiṁje pīa sāṁ, lāī jaṁhiṁ liva tāra,",
            "aṭhaī pahara aṁdara meṁ, sāmī rakhī saniyāru,",
            "bhoge bhoga apāra, tāṁ bhī rahe alepu ākāsa jāna.",
        ],
        "hi": [
            "सच्ची सुहागिन कल्पना के बनावटी शृंगार नहीं करती,",
            "अपने प्रियतम से मिलकर उसने प्रेम की अटूट तार जोड़ ली है।",
            "सामी कहते हैं, आठों पहर वह भीतर ही सच्चा स्नेह संजोए रखती है—",
            "अपार सुख भोगकर भी वह आकाश की तरह सदैव निर्लेप रहती है।",
        ],
        "en": [
            "The true bride wears no borrowed ornaments spun of daydream,",
            "Reconciled with her Lord, she keeps longing's unbroken wire.",
            "Tending inner warmth all eight watches, says Saami—",
            "Even tasting boundless joy, she stays unstained like sky.",
        ],
        "poetic_hi": (
            "सुहागिन न करे कभी बनावटी सिंगार,\n"
            "प्रीतम संग जुड़कर जोड़ी लिव की अखंड तार;\n"
            "आठों पहर भीतर सामी रखे सच्चा अनुराग—\n"
            "भोगे सुख अपार फिर भी अलिप्त ज्यों आकास।"
        ),
        "poetic_en": (
            "No true bride decorates herself in hollow fantasy,\n"
            "Linked straight to the Beloved through longing pure and free.\n"
            "Warm inside all eight watches, says Saami, she stays—\n"
            "Unstained through endless joy like sky in open space."
        ),
        "explanation_hi": "सच्चा शृंगार बाहरी आभूषण नहीं, बल्कि आठों पहर की अंतरंग लिव और आकाश-सी निर्लेपता है।",
        "explanation_en": "True bridal ornament is unbroken inner longing joined to sky-like detachment.",
    },
    {
        "uid": "saami_suhagani_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Suhagani (Alif)",
        "book_page": 274,
        "pdf_page": 783,
        "variants_note": "Part 2 Suhagani (Alif) #20; 3-line sloka",
        "lines_dev": [
            "सा राणिनि जी राणी, जंहिं लधो सुखु सुहाग जो,",
            "साहुरनि ऐं पेकनि में, सहजी सियाणी,",
            "सामी शह पाणी, सा पलक पराहूं न थीए।",
        ],
        "lines_roman": [
            "sā rāṇini jī rāṇī, jaṁhiṁ ladho sukhu suhāga jo,",
            "sāhurani aiṁ pekanī meṁ, sahajī siyāṇī,",
            "sāmī śaha pāṇī, sā palaka parāhūṁ na thīe.",
        ],
        "hi": [
            "वही रानियों की रानी है जिसने अखंड सुहाग का सच्चा सुख पा लिया,",
            "ससुराल और मायके दोनों में वह सहज और समझदार रहती है।",
            "सामी कहते हैं, वह अपने स्वामी को पाकर एक पल के लिए भी दूर नहीं होती।",
        ],
        "en": [
            "She reigns as queen of queens who claimed true wedded joy,",
            "Poised and wise across both birth-home and in-laws' roof.",
            "Winning her Lord, says Saami, she never blinks away.",
        ],
        "poetic_hi": (
            "रानियों की रानी वही जिसे मिला सुहाग-सुख,\n"
            "ससुराल-मायके दोनों रहे सहज न हो कोई दुख;\n"
            "सामी पाकर निज स्वामी एक पल न होवे दूर—\n"
            "हरदम छाया रहे भीतर प्रेम का सच्चा नूर।"
        ),
        "poetic_en": (
            "Queen over queens is she who wins true wedded rest,\n"
            "Graceful in both earthly home and the Beloved's nest.\n"
            "Once her Lord is hers, says Saami, calm and bright—\n"
            "Never a single blink breaks off His steady sight."
        ),
        "explanation_hi": "जिस आत्मा ने दोनों लोक सँवार लिए, वह एक पल को भी स्वामी से पृथक नहीं होती।",
        "explanation_en": "Grace across both worlds keeps the bride soul joined every blink to her Lord.",
    },
    {
        "uid": "saami_suhagani_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Suhagani (Alif)",
        "book_page": 274,
        "pdf_page": 783,
        "variants_note": "Part 2 Suhagani (Alif) #21; 3-line sloka",
        "lines_dev": [
            "सुहागणि खे सतु, सामी ॾिनो सतगुरूअ,",
            "जाण वञाई पांहिंजी, आज्ञा मंझि वरतु,",
            "पावे कट मकटु, पोची रहो पिरिनि सां।",
        ],
        "lines_roman": [
            "suhāgaṇi khe satu, sāmī ɗino satagurūa,",
            "jāṇa vañāī pāṁhiṁjī, ājñā maṁjhi varatu,",
            "pāve kaṭa makaṭu, pocī raho pirini sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सतगुरु ने सुहागिन को सत्य का यह सार दे दिया—",
            "अपनी चतुरई भुलाकर सदा प्रभु की आज्ञा के अनुसार चल।",
            "ताकि सारे दोष-काँटे कट जाएं और तू सदैव प्रियतम के संग पहुँची रहे।",
        ],
        "en": [
            "The true Guru handed the bride this essence of truth, says Saami:",
            "Drop your cleverness and move softly inside His command.",
            "Every thorn drops clean away, keeping you close beside the Friend.",
        ],
        "poetic_hi": (
            "सुहागिन को सतगुरु ने सामी दिया सत्य-सार,\n"
            "चतुराई भुला आज्ञा में कर पूरा व्यवहार;\n"
            "सब कांटे-कपट कट जाएं मिले प्रीतम-पास—\n"
            "हरदम बनी रहे सदा सुखमय सुहाग-आस।"
        ),
        "poetic_en": (
            "The Guru left one jewel of truth inside the bride's warm hand:\n"
            "Forget proud cleverness and walk beneath His plain command.\n"
            "Prickly thorns and knots fall clear before the shining door—\n"
            "Arriving safe beside the Beloved forevermore."
        ),
        "explanation_hi": "चतुराई छोड़ प्रभु-आज्ञा में चलना ही सुहागिन का सबसे सरल गुरु-मंत्र है।",
        "explanation_en": "Trading cleverness for humble obedience carries the bride safely to the Beloved.",
    },
    {
        "uid": "saami_suhagani_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Suhagani (Alif)",
        "book_page": 275,
        "pdf_page": 784,
        "variants_note": "Part 2 Suhagani (Alif) #22",
        "lines_dev": [
            "संसो कोहु करे, सुहागणि दुक सुक जो,",
            "खाविंदु जंहिंजे कछ में, पलक न थीए परे,",
            "रखी लिव नैणनि में, सामी सदा तरे,",
            "मंझींहिं तारि तरी, ॿी लहर न लोड़े तंहिंखे।",
        ],
        "lines_roman": [
            "saṁso kohu kare, suhāgaṇi duka suka jo,",
            "khāviṁdu jaṁhiṁje kacha meṁ, palaka na thīe pare,",
            "rakhī liva naiṇani meṁ, sāmī sadā tare,",
            "maṁjhīṁhiṁ tāri tarī, ɓī lahara na loṛe taṁhiṁkhe.",
        ],
        "hi": [
            "अरे, सच्ची सुहागिन दुःख और सुख का संशय भला क्यों करे?",
            "जब उसका स्वामी स्वयं उसके आलिंगन में है और एक पल भी दूर नहीं होता।",
            "आँखों में प्रेम-लिव टिकाकर, सामी कहते हैं, वह सदैव पार उतर जाती है—",
            "गहरी धार तैर चुकने पर अब कोई दूसरी लहर उसे बहा नहीं सकती।",
        ],
        "en": [
            "Why should the true bride fret over fortune's joy or grief,",
            "When her Lord lies close in her embrace, never one blink away?",
            "Keeping longing inside her eyes, says Saami, she crosses safe—",
            "No stray wave can ever sweep her off the farther shore.",
        ],
        "poetic_hi": (
            "संशय क्यों करे सुहागिन दुख-सुख की बात,\n"
            "खाविंद जिसके पास है न दूर एक भी रात;\n"
            "नैनों बीच लिव धर सामी पार उतर जाए—\n"
            "धार तैर चुकी उसे कोई लहर न फिर बहाए।"
        ),
        "poetic_en": (
            "Why fret over joy or sorrow once the Bridegroom holds you tight,\n"
            "Never shifting one short blink through daylight or through night?\n"
            "Keeping steady longing bright, she swims the deepest tide—\n"
            "No second wave can tug her back from the peaceful side."
        ),
        "explanation_hi": "प्रियतम के आलिंगन में रहने वाली सुहागिन को भव-सागर की कोई लहर फिर भयभीत नहीं करती।",
        "explanation_en": "Held close in the Beloved's embrace, no wave of fortune can disturb her peace.",
    },
    {
        "uid": "saami_suhagani_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Suhagani (Alif)",
        "book_page": 275,
        "pdf_page": 784,
        "variants_note": "fn.1 bhāgyavān (Ko.), fn.3 pāni (Ko.); Part 2 Suhagani (Alif) #23",
        "lines_dev": [
            "अदब री अभाॻ, कनि सींगारु सरीर जो,",
            "सोपि सुपीरिनि खे, कहिं विरलीअ ॾिनी वाॻ,",
            "अची जाॻिया जंहिंजा, सामी भारे भाॻ,",
            "छॾी नाना राॻ, माणे सुखु सुहाग जो।",
        ],
        "lines_roman": [
            "adaba rī abhāɠa, kani sīṁgāru sarīra jo,",
            "sopi supīrini khe, kahiṁ viralīa ɗinī vāɠa,",
            "acī jāɠiyā jaṁhiṁjā, sāmī bhāre bhāɠa,",
            "chaɗī nānā rāɠa, māṇe sukhu suhāga jo.",
        ],
        "hi": [
            "अदब और विनम्रता से रहित अभागिनें केवल बाहरी देह का शृंगार करती हैं,",
            "पर किसी विरली ने ही अपने जीवन की बागडोर सुंदर प्रियतम को सौंप दी।",
            "सामी कहते हैं, उसी के महान सौभाग्य जाग उठे—",
            "नाना सांसारिक राग-मोह छोड़कर वह अखंड सुहाग का सुख भोगती है।",
        ],
        "en": [
            "Unfortunate ones lacking reverence merely dress the outer flesh,",
            "Yet one rare bride placed her reins straight in the Beloved's hand.",
            "Her great fortune woke at last, says Saami—",
            "Leaving scattered attachments to enjoy true wedded joy.",
        ],
        "poetic_hi": (
            "अदब बिना अभागिन करे बस देह-सिंगार,\n"
            "विरली ने ही सौंप दी प्रियतम को निज डोर;\n"
            "सामी जागे भाग्य उसके अनोखे और महान—\n"
            "नाना राग छोड़ भोगे अखंड सुहाग-वितान।"
        ),
        "poetic_en": (
            "Without quiet reverence, fools only paint the outer skin,\n"
            "While one rare bride handed the reins straight to the Lord within.\n"
            "Her brightest fortune opened wide, says Saami, fresh and clear—\n"
            "Dropping scattered pulls to relish wedded comfort here."
        ),
        "explanation_hi": "'सुपिरी खे ॾिनी वाॻ'—असली सौभाग्य बाहरी साज-सज्जा में नहीं, जीवन की बागडोर प्रभु को सौंपने में है।",
        "explanation_en": "Handing life's reins to the Beloved wakes the only fortune that lasts.",
    },
    {
        "uid": "saami_suhagani_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Suhagani (Alif)",
        "book_page": 275,
        "pdf_page": 784,
        "variants_note": "Part 2 Suhagani (Alif) #24; cooling the three fevers",
        "lines_dev": [
            "हुई तात तती, तंहिंखे परची सीतलु कियो,",
            "तपति तीनि तापन जी, रही न हिक रती,",
            "जाण वञाई पांहिंजी, महब्बत मंझि मती,",
            "पाई भरम पती, सामी लॾे लाड़ में।",
        ],
        "lines_roman": [
            "huī tāta tatī, taṁhiṁkhe paracī sītalu kiyo,",
            "tapati tīni tāpana jī, rahī na hika ratī,",
            "jāṇa vañāī pāṁhiṁjī, mahabbata maṁjhi matī,",
            "pāī bharama patī, sāmī laɗe lāṛa meṁ.",
        ],
        "hi": [
            "जो आत्मा विरह-ताप से बहुत तपी हुई थी, उसे प्रियतम ने पहचानकर शीतल कर दिया,",
            "अब तीनों तापों (दैहिक, दैविक, भौतिक) की जलन रत्ती भर भी नहीं बची।",
            "अपनी चतुरई खोकर वह प्रेम के आनंद में पूर्ण डूब गई—",
            "सारे भ्रम मिटाकर, सामी कहते हैं, वह दुलार-स्नेह में आनंद से झूलती है।",
        ],
        "en": [
            "Scorched fiercely by fever, she grew cool once reconciled with Him,",
            "Not a speck of the threefold burning ache stayed left behind.",
            "Losing self-conceit, steeped deeply in love's sweetness—",
            "Clearing illusion off, says Saami, she sways in tender care.",
        ],
        "poetic_hi": (
            "विरह-ताप से तपी हुई वह परख शीतल होय,\n"
            "तीनों तापों की जलन रत्ती भर न रह सोय;\n"
            "चतुराई भुला प्रेम में पूरी डूब गई—\n"
            "सामी भरम मिटा लाड़ में सुख से झूल गई।"
        ),
        "poetic_en": (
            "Once fevered hot with longing, closeness cooled her thoroughly,\n"
            "Not one spark of life's three fires remained to trouble free.\n"
            "Dropping clever claims, wholly bathed in loving grace—\n"
            "Mist cleared off, says Saami, she sways inside His warm embrace."
        ),
        "explanation_hi": "'तीनि तापन'—दैहिक, दैविक और भौतिक तीनों संताप प्रियतम की शीतल दृष्टि से शांत हो जाते हैं।",
        "explanation_en": "Reconciliation with the Beloved cools all three classical fevers of existence.",
    },
    {
        "uid": "saami_suhagani_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Suhagani (Alif)",
        "book_page": 276,
        "pdf_page": 785,
        "variants_note": "Part 2 Suhagani (Alif) #25; 3-line sloka",
        "lines_dev": [
            "मुठी पाणु म बणु, मतां ॾिसें दुखु दुहाग जो,",
            "पोइ भाअ भट्ठीअ में, सामी महब्बत मणु,",
            "त सहजी सुहागणि, होइ कंति परची।",
        ],
        "lines_roman": [
            "muṭhī pāṇu ma baṇu, matāṁ ɗiseṁ dukhu duhāga jo,",
            "poi bhāa bhaṭṭhīa meṁ, sāmī mahabbata maṇu,",
            "ta sahajī suhāgaṇi, hoi kaṁti paracī.",
        ],
        "hi": [
            "ओ भोली, व्यर्थ ही अपनी अकड़ मत बना, कहीं दुहाग (वियोग) का दुःख न देखना पड़े,",
            "सामी कहते हैं, अपने मन को प्रेम की भट्टी की आँच में डालकर गला दे,",
            "तभी सहज ही तू अपने स्वामी को मनाकर सच्ची सुहागिन बन सकेगी।",
        ],
        "en": [
            "Foolish bride, stop puffing up—lest you taste abandonment's grief!",
            "Melt your heart-gold, says Saami, inside love's hot furnace,",
            "And effortlessly you will win the Husband as His true bride.",
        ],
        "poetic_hi": (
            "भोली झूठी अकड़ न रख, कहीं दुख दुहाग न आए,\n"
            "सामी प्रेम की भट्टी में मन को खूब गलाए;\n"
            "तब सहज ही सुहागिन बन प्रीतम ले रिझाय—\n"
            "अखंड सुहाग मिल सके अहं जब मिट जाए।"
        ),
        "poetic_en": (
            "Simple heart, drop stubborn pride lest widowhood draw near—\n"
            "Toss the mind in love's hot kiln until it runs bright clear.\n"
            "Then effortlessly, says Saami, the Groom welcomes you in—\n"
            "Claiming you His faithful bride once ego burns thin."
        ),
        "explanation_hi": "अहं की अकड़ दुहाग (वियोग) देती है; प्रेम की भट्टी में गलने पर ही अखंड सुहाग मिलता है।",
        "explanation_en": "Melting ego inside love's kiln turns fear of abandonment into effortless union.",
    },
    {
        "uid": "saami_suhagani_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Suhagani (Alif)",
        "book_page": 276,
        "pdf_page": 785,
        "variants_note": "Part 2 Suhagani (Alif) #26; 3-line sloka",
        "lines_dev": [
            "पिरिनि री पैई, दुहागणि दुखन में,",
            "सामी सुहागणि जा, विया संसा सभेई,",
            "तंहिंखे पुछे केही, सजनु जंहिंजे कछ में।",
        ],
        "lines_roman": [
            "pirini rī paī, duhāgaṇi dukhana meṁ,",
            "sāmī suhāgaṇi jā, viyā saṁsā sabheī,",
            "taṁhiṁkhe puche kehī, sajaṇu jaṁhiṁje kacha meṁ.",
        ],
        "hi": [
            "प्रियतम के बिना अभागिन दुहागिन सदा दुःखों में पड़ी रहती है,",
            "जबकि, सामी कहते हैं, सच्ची सुहागिन के सारे संशय दूर हो चुके हैं।",
            "भला उसकी कमी कौन पूछ सकता है जिसका सजन स्वयं उसकी गोद में हो?",
        ],
        "en": [
            "Without the Beloved, the forsaken bride tumbles into grief,",
            "While every doubt, says Saami, fled far from the true bride.",
            "Who dares question her fortune when the Friend lies in her arms?",
        ],
        "poetic_hi": (
            "प्रीतम बिन दुहागिन रहे दुखों के बंधन,\n"
            "सामी सुहागिन के मिटे संशय और सब तन;\n"
            "कौन पूछे क्या कमी जब सजन गले लग सोय—\n"
            "अटल सौभाग्य खिल गया न कोई चिंता होय।"
        ),
        "poetic_en": (
            "Apart from Him, the lonely one lies tangled deep in pain,\n"
            "While every doubt slips cleanly off the true bride's golden chain.\n"
            "What lack can touch a soul held safely in the Friend's embrace?\n"
            "No rival grief can darken such unbroken quiet grace."
        ),
        "explanation_hi": "जहाँ प्रियतम स्वयं हृदय की गोद में हो, वहाँ किसी संशय या अभाव का कोई स्थान नहीं बचता।",
        "explanation_en": "Held inside the Beloved's embrace, neither doubt nor lack can ever linger.",
    },
    {
        "uid": "saami_suhagani_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Suhagani (Alif)",
        "book_page": 276,
        "pdf_page": 785,
        "variants_note": "fn.1 ghaṭṭā/pharuṇā; variant 'pāṁhiṁjī (Ko.)'; Part 2 Suhagani (Alif) #27",
        "lines_dev": [
            "दुहागणि खे दुखु, दर दराने केतरा,",
            "सजनु जंहिंजे कछ में, तंहिंखे दुखु न भुख,",
            "नकी साड़े पारो, नकी लॻे लुक,",
            "सभु मिटाई जुक, सन्मुख ॾिसी सुपिरी।",
        ],
        "lines_roman": [
            "duhāgaṇi khe dukhu, dara darāne ketarā,",
            "sajaṇu jaṁhiṁje kacha meṁ, taṁhiṁkhe dukhu na bhukha,",
            "nakī sāṛe pāro, nakī laɠe luka,",
            "sabhu miṭāī juka, sanmukha ɗisī suparī.",
        ],
        "hi": [
            "दुहागिन को तो दर-दर भटकते हुए अनेक दुःख उठाने पड़ते हैं,",
            "पर जिसका सजन स्वयं उसके साथ हो, उसे न कोई दुःख है न भूख।",
            "न उसे कड़ाके की सर्दी जलाती है और न गरम लू सताती है—",
            "सारी झिझक मिटाकर वह सुंदर प्रियतम को सदा प्रत्यक्ष सन्मुख देखती है।",
        ],
        "en": [
            "The parted bride endures countless sorrows door to door,",
            "Yet she who holds the Friend feels neither ache nor hunger.",
            "No frost can burn her skin, no blistering wind can scorch—",
            "Dropping all fear, she sees the Beloved face to face.",
        ],
        "poetic_hi": (
            "दुहागिन दर-दर दुख सहे पाती न आराम,\n"
            "सजन संग जिसके उसे न दुख न भूख का काम;\n"
            "न पाला जलाए कभी न लगे गरम लू-धार—\n"
            "सारी झिझक मिटाकर सन्मुख देखे यार।"
        ),
        "poetic_en": (
            "Stray misery stalks the parted bride from door to dusty door,\n"
            "While she who holds the Friend feels hunger, frost, or heat no more.\n"
            "No winter chill can bite her, no blazing wind can sear—\n"
            "Clearing timidity away, His living face stands clear."
        ),
        "explanation_hi": "'नकी साड़े पारो, नकी लॻे लुक'—प्रियतम के सान्निध्य में सर्दी-गरमी और भूख-दुःख दोनों अपना बल खो देते हैं।",
        "explanation_en": "In the Beloved's arms, frost and desert wind lose their sting alike.",
    },
    {
        "uid": "saami_suhagani_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Suhagani (Alif)",
        "book_page": 277,
        "pdf_page": 786,
        "variants_note": "Part 2 Suhagani (Alif) #28; 3-line sloka",
        "lines_dev": [
            "पिरिनि हथु रखी, निमाणी निहालु कई,",
            "परची कियाऊं पांहिंजी, सुहागणि सखी,",
            "आत्म रसु चखी, सामी लधो लालु थी।",
        ],
        "lines_roman": [
            "pirini hathu rakhī, nimāṇī nihālu kaī,",
            "paracī kiyāūṁ pāṁhiṁjī, suhāgaṇi sakhī,",
            "ātama rasu cakhī, sāmī ladho lālu thī.",
        ],
        "hi": [
            "प्रियतम ने स्वयं अपना वरद-हस्त रखकर उस विनम्र आत्मा को निहाल कर दिया,",
            "सखी की तरह अपनाकर उसे अपनी सच्ची सुहागिन बना लिया।",
            "आत्म-रस चखकर, सामी कहते हैं, वह अनमोल लाल पाकर स्वयं लाल हो गई।",
        ],
        "en": [
            "Resting His hand upon her head, the Beloved made the humble rich,",
            "Reconciling her straight into His own true bride and friend.",
            "Tasting the Self's nectar, says Saami, she won the ruby red.",
        ],
        "poetic_hi": (
            "प्रीतम ने हाथ रख किया निमाणी को निहाल,\n"
            "परख सखी सुहागिन बना मिटाया सब मलाल;\n"
            "आत्म-रस चखकर सामी पा लिया अनोखा लाल—\n"
            "रोम-रोम लाल हुआ निखरा जीवन-हाल।"
        ),
        "poetic_en": (
            "One gentle hand upon her brow turned humble poverty rich,\n"
            "Welcoming her beside Himself without a single hitch.\n"
            "Sipping the Self's own nectar sweet, says Saami, bright she shone—\n"
            "Glowing like the priceless ruby claimed as all her own."
        ),
        "explanation_hi": "प्रियतम का कृपा-हस्त विनम्र साधिका को आत्म-रस का अमूल्य लाल बना देता है।",
        "explanation_en": "Grace's touch lifts the humble bride straight into ruby-red realization.",
    },
    {
        "uid": "saami_suhagani_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Suhagani (Alif)",
        "book_page": 277,
        "pdf_page": 786,
        "variants_note": "Part 2 Suhagani (Alif) #29; Ganga-Gaya-Mecca behind",
        "lines_dev": [
            "परची जंहिं पको, लधो पेरु पिरिनि जो,",
            "सो रही पांहिंजे हाल में, रातियूं ॾींह तको,",
            "पाए सुम्हियो कछ में, सामी यारु पको,",
            "गंगा गया मको, पवनि कीन पलिन जा।",
        ],
        "lines_roman": [
            "paracī jaṁhiṁ pako, ladho peru pirini jo,",
            "so rahī pāṁhiṁje hāla meṁ, rātiyūṁ ɗīṁha tako,",
            "pāe sumhiyo kacha meṁ, sāmī yāru pako,",
            "gaṁgā gayā mako, pavani kīna palina jā.",
        ],
        "hi": [
            "जिस सुहागिन ने पक्के विश्वास से प्रियतम का पदचिह्न पा लिया,",
            "वह रात-दिन उसी का ध्यान धरते हुए अपने सहज हाल में रहती है।",
            "सामी कहते हैं, अपने पक्के यार को गोद में पाकर वह निश्चिंत सो गई—",
            "अब उसके लिए गंगा, गया और मक्का भी बहुत पीछे छूट जाते हैं।",
        ],
        "en": [
            "Once she traced with certainty the Beloved's steady track,",
            "Day and night she rested watching cleanly in her state.",
            "Sleeping safe in the steadfast Friend's embrace, says Saami—",
            "Ganga, Gaya, and Mecca fall far behind her heels.",
        ],
        "poetic_hi": (
            "पक्का परख लिया जिसने प्रीतम का पग-द्वार,\n"
            "रात-दिन निज हाल में रहे वही एकतार;\n"
            "गोद में सामी पक्के यार को ले सो गई शांत—\n"
            "गंगा गया और मक्का सब पीछे पड़े नितांत।"
        ),
        "poetic_en": (
            "Once certain of the Beloved's footprint on the floor,\n"
            "She kept her quiet gaze intact behind her peaceful door.\n"
            "Asleep inside the steady Friend's embrace, says Saami—\n"
            "Ganga, Gaya, and Mecca lie far back across the sea."
        ),
        "explanation_hi": "'गंगा गया मको'—बाहरी तीर्थों से ऊपर प्रियतम की अंतरंग गोद में प्राप्त शांति ही सच्चा तीर्थ है।",
        "explanation_en": "Ganga, Gaya, and Mecca all recede before rest in the Beloved's own arms.",
    },
    {
        "uid": "saami_suhagani_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Suhagani (Alif)",
        "book_page": 277,
        "pdf_page": 786,
        "variants_note": "Part 2 Suhagani (Alif) #30; seven doors of the heart-palace",
        "lines_dev": [
            "माड़ीअ सत दरियूं, सीने में ॾिसु सोजहरो,",
            "वेनो तंहिं महल में, खाविन्दु ॾेई दरियूं,",
            "उन्हिं खिलवत खास में, के पहुचनि प्रेम परियूं,",
            "सामी रहनि तरियूं, पाए सुखु सुहाग जो।",
        ],
        "lines_roman": [
            "māṛīa sata dariyūṁ, sīne meṁ ɗisu sojaharo,",
            "veno taṁhiṁ mahala meṁ, khāviṁdu ɗeī dariyūṁ,",
            "unhiṁ khilavata khāsa meṁ, ke pahucani prema pariyūṁ,",
            "sāmī rahani tariyūṁ, pāe sukhu suhāga jo.",
        ],
        "hi": [
            "ऊँची अट्टालिका के सात दरवाज़े हैं—जरा अपने ही सीने में उस उजाले को देख!",
            "उसी महल के भीतर स्वयं स्वामी द्वार पर विराजमान है।",
            "उस ख़ास एकांत कक्ष में कुछ विरली प्रेम-परी जैसी सुहागिनें ही पहुँचती हैं,",
            "और, सामी कहते हैं, अखंड सुहाग का सुख पाकर सदा के लिए तर जाती हैं।",
        ],
        "en": [
            "Seven doors crown the tall pavilion—look inside your chest for light!",
            "Right inside that palace waits the Lord granting entry.",
            "Only a few love-angels ever reach that intimate chamber—",
            "Winning wedded bliss, says Saami, saved forevermore.",
        ],
        "poetic_hi": (
            "सात द्वार हैं माड़ी के, सीने में देख उजास,\n"
            "उसी महल के बीच बैठा स्वामी खुद ही पास;\n"
            "खास एकांत में पहुंच सकीं कुछ प्रेम-परी सुजान—\n"
            "सामी तर गईं वे सब पाकर सुहाग-निधान।"
        ),
        "poetic_en": (
            "Seven doors open in the loft—spot the lantern in your chest!\n"
            "Inside that palace sits the Lord welcoming each blessed guest.\n"
            "Scarce a few bright angels of love step through that private room—\n"
            "Claiming lasting wedded joy beyond all mortal gloom."
        ),
        "explanation_hi": "'माड़ीअ सत दरियूं'—हृदय के भीतर सात द्वारों वाले प्रकाश-महल में ही प्रभु का विशेष एकांत कक्ष है।",
        "explanation_en": "The seven-doored inner loft houses the quiet radiance where love's angels gather.",
    },
    {
        "uid": "saami_suhagani_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Suhagani (Alif)",
        "book_page": 278,
        "pdf_page": 787,
        "variants_note": "Part 2 Suhagani (Alif) #31",
        "lines_dev": [
            "दुहागणि पेई, दर दरानी दुख में,",
            "चब चबेंदी रातिड़ी, विहामी वई,",
            "सामी सुहागणि खे, आहे पति केही,",
            "जंहिं तनु मनु धनु ॾेई, वरु रिझायो पांहिंजो।",
        ],
        "lines_roman": [
            "duhāgaṇi peī, dara darānī dukha meṁ,",
            "caba cabeṁdī rātiṛī, vihāmī vaī,",
            "sāmī suhāgaṇi khe, āhe pati kehī,",
            "jaṁhiṁ tanu manu dhanu ɗeī, varu rijhāyo pāṁhiṁjo.",
        ],
        "hi": [
            "दुहागिन तो दर-दर भटकते हुए दुःखों में पड़ी रही,",
            "करवटें बदलते और पछताते हुए उसकी सारी रात बीत गई।",
            "पर, सामी कहते हैं, सच्ची सुहागिन की कैसी अनुपम लाज और मान है—",
            "जिसने तन, मन और धन अर्पित करके अपने स्वामी को रिझा लिया।",
        ],
        "en": [
            "The forsaken bride lingered door to door in sorrow,",
            "Tossing sleeplessly until the whole dark night slipped past.",
            "Yet how bright shines the honor of the true bride, says Saami—",
            "Who gave body, mind, and wealth to win her Husband's smile.",
        ],
        "poetic_hi": (
            "दुहागिन दर-दर दुख में रोती रही निराश,\n"
            "करवट बदलते रात बीती हुई न भोर-प्रकाश;\n"
            "सामी सच्ची सुहागिन की कैसी निराली शान—\n"
            "तन-मन-धन सौंप रिझाया अपना पति महान।"
        ),
        "poetic_en": (
            "Wandered door to dusty door, the lonely bride wept through,\n"
            "Turning sleeplessly till dark faded into morning dew.\n"
            "How radiant stands the honor of the bride who gave her all—\n"
            "Body, mind, and fortune traded for the Beloved's call."
        ),
        "explanation_hi": "बिना समर्पण के जीवन की रात पछतावे में कटती है; तन-मन-धन अर्पण ही सच्ची प्रतिष्ठा है।",
        "explanation_en": "Giving frame, mind, and wealth turns sleepless waiting into honored union.",
    },
    {
        "uid": "saami_suhagani_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Suhagani (Alif)",
        "book_page": 278,
        "pdf_page": 787,
        "variants_note": "Part 2 Suhagani (Alif) #32; closes Suhagani (Alif)!",
        "lines_dev": [
            "सकी कोन सकी, पुछे सुखु सुहाग जो,",
            "मुशिकनि कुशिकनि कीनकी, नेड़ी रमज़ रखी,",
            "सामी सिक सचीअ सां, सारी लख लकी,",
            "चाणी जंहिं चखी, ॻाल्हि न बुझे तंहिं कों।",
        ],
        "lines_roman": [
            "sakī kona sakī, puche sukhu suhāga jo,",
            "muśikani kuśikani kīnakī, neṛī ramaja rakhī,",
            "sāmī sika sacīa sāṁ, sārī lakha lakī,",
            "cāṇī jaṁhiṁ cakhī, ɠālhi na bujhe taṁhiṁ koṁ.",
        ],
        "hi": [
            "कोई भी सांसारिक सखी-संबंधी सच्चे सुहाग के सुख को नहीं जान-पूछ पाता,",
            "न उसमें कोई शिकायत होती है, न झगड़ा—वह तो केवल निकट का गुप्त रहस्य है।",
            "सामी कहते हैं, सच्ची लगन से उस अनंत को पूरी तरह परखकर,",
            "जिसने उसका स्वाद चख लिया, वह फिर शब्दों की चर्चा में नहीं उलझती।",
        ],
        "en": [
            "No outside companion can measure true wedded joy,",
            "Holding neither gripe nor strain—only a close, hushed secret.",
            "Tracking the Unseen cleanly with honest longing, says Saami—",
            "Once she has tasted it firsthand, chatter fades away.",
        ],
        "poetic_hi": (
            "सगी-सखी कोई भी न पूछे सुहाग का स्वाद,\n"
            "शिकवा कुछ न भीतर बस गुप्त प्रेम की याद;\n"
            "सामी सच्ची लगन से लखकर देखा अनंत—\n"
            "जिसने चखा वह रस फिर बात न करे अनंत।"
        ),
        "poetic_en": (
            "No neighbor woman guesses the taste of wedded peace,\n"
            "Free of gripes, holding only hushed closeness without cease.\n"
            "Seeking out the Unseen straight with honest longing's light—\n"
            "Once tasted on the tongue, mere chatter fades from sight."
        ),
        "explanation_hi": "'चाणी जंहिं चखी'—सुहाग का सुख पूछने-बखानने से नहीं, प्रत्यक्ष चखने से ही जाना जाता है।",
        "explanation_en": "Closing Suhagani (Alif), true bliss is tasted directly, past all idle talk.",
    },
]
