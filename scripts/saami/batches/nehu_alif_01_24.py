#!/usr/bin/env python3
"""Batch 5.9g: Nehu / Nehi (Alif) #1-24 (san_0570.pdf pp.614-621, book pp.105-112, Part 2).

Launches Chapter 17 'nehu' (UID 'saami_ang_17_nehu', id=17).
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "nehu"
CHAPTER_UID = "saami_ang_17_nehu"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "नेहु / नेही (अलिफ़/बे)",
    "id": 17,
    "title": "नेहु / नेही (Nehu — The Loving One)",
    "theme": "सच्चे प्रेमी (नेही) की निस्पृहता, विरह-मिलन, नारायण-ध्यान और अद्वैत समदृष्टि के प्रमाणित श्लोक।",
    "theme_en": "Authenticated slokas on the true lover (Nehi): detachment, longing and union, focus on Narayana, and equal vision.",
    "tags": ["नेहु", "नेही", "प्रेम", "विरह", "नारायण", "part-2"],
    "source_ref": "san_0570 Part 2 (book pp.105-138, PDF pp.614-647): Nehi (Alif) & Nehi (Be)",
    "commentary": (
        "Nehi (the loving one) chapter from san_0570 Part 2 (pp.614-647), immediately following Prema and preceding Mahabbat. "
        "Visually proofed from high-resolution scans with fresh original Hindi/English literal lines, Kabir-style poetic stanzas, and bilingual explanations."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_nehu_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Nehu (Alif)",
        "book_page": 105,
        "pdf_page": 614,
        "variants_note": "fn.1 बे-तरफ़दार, अलग (impartial/aloof); opening of Nehi chapter",
        "lines_dev": [
            "नेहु बिना नादान, वेदु पढ़ी वादी थिया,",
            "बालिण कनि बियाईअ सां, जप तप दान इस्नान,",
            "नेही नारायण री, बी सुध रखनि कान,",
            "रहनि मंझि जहान, निरपख नियारा नभ जां।",
        ],
        "lines_roman": [
            "nehu binā nadāna, vedu paṛhī vādī thiyā,",
            "bāliṇa kani biyāīa sāṁ, japa tapa dāna isnāna,",
            "nehī nārāyaṇa rī, bī sudha rakhani kāna,",
            "rahani maṁjhi jahāna, nirapakha niyārā nabha jāṁ.",
        ],
        "hi": [
            "प्रेम (नेह) के बिना नादान लोग वेद पढ़-पढ़कर भी केवल झगड़ालू (वादी) बन गए;",
            "द्वैत भाव रख वे बच्चों की तरह जप, तप, दान और स्नान का खेल करते हैं।",
            "पर सच्चे नेही नारायण के सिवा किसी और बात की सुध नहीं रखते,",
            "और जगत में रहकर भी निष्पक्ष तथा आकाश की तरह न्यारे रहते हैं!",
        ],
        "en": [
            "Without affection, fools read the Vedas only to turn argumentative;",
            "Clinging to duality, they play childish games of chanting, penance, alms, and baths.",
            "True lovers keep zero memory of anything besides Narayana—",
            "Walking through the world impartial and detached as the open sky!",
        ],
        "poetic_hi": (
            "नेह बिना नादान वेद पढ़ वादी हुए तमाम,\n"
            "बचपने में द्वैत संग करें जप-तप-दान-इस्नान;\n"
            "नेही नारायण बिन दूजी सुध न रखें जान—\n"
            "जग भीतर निरपख रहें न्यारे ज्यों आसमान।"
        ),
        "poetic_en": (
            "Without real love, book-readers turn Vedas into courtroom brawls,\n"
            "Playing childish penance games inside divided walls.\n"
            "True lovers leave all errands out save Narayana alone—\n"
            "Impartial in the crowd, unstained as open sky is shown."
        ),
        "explanation_hi": "नेही अध्याय का आरंभ: बिना प्रेम के वेद पढ़ना सिर्फ़ बहस की आदत बढ़ाता है, जबकि नेह निष्पक्ष आकाशवत् दृष्टि देता है।",
        "explanation_en": "Opening Nehi: reading scripture without love breeds debate; love breeds impartial sky-like poise.",
    },
    {
        "uid": "saami_nehu_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Nehu (Alif)",
        "book_page": 105,
        "pdf_page": 614,
        "variants_note": "Part 2 Nehu (Alif) #2",
        "lines_dev": [
            "नेहु बिना नादान, वेदु पढ़ी वादी थिया,",
            "परलकु ॾिसनि न बीअ खे, अंधा कनि अलिमानु,",
            "अस्थित थिया अंदर में, के नेही निरबाण,",
            "रहनि मंझि जहान, सामी अलेप आकाश जां।",
        ],
        "lines_roman": [
            "nehu binā nadāna, vedu paṛhī vādī thiyā,",
            "paralaku ɗisani na bīa khe, aṁdhā kani alimānu,",
            "asthita thiyā aṁdara meṁ, ke nehī nirabāṇa,",
            "rahani maṁjhi jahāna, sāmī alepa ākāśa jāṁ.",
        ],
        "hi": [
            "नेह के बिना अज्ञानी लोग वेद पढ़कर भी केवल वाद-विवाद करते रह गए;",
            "उस अलक्ष्य को भीतर न देख अँधों की तरह व्यर्थ गुमान पालते रहे।",
            "पर कुछ मुक्त (निर्वाण) नेही अपने ही भीतर स्थिर हो गए—",
            "और सामी कहते हैं, संसार में रहते हुए भी आकाश की तरह अलेप बने रहे!",
        ],
        "en": [
            "Without love, ignorant folk read Vedas merely to argue;",
            "Missing the Unseen inside, blind pride swells with hollow claims.",
            "Only a few liberated lovers settle still within—",
            "Living through the world spotless as sky, says Saami!",
        ],
        "poetic_hi": (
            "नेह बिन नादान वेद पढ़ बनें केवल वादी,\n"
            "अलख न देखें, अंधे पालें घमंड की आंधी;\n"
            "कुछ नेही निरबाण अंदर हुए अचल शांत—\n"
            "सामी जग में रहें अलेप नभ ज्यों एकांत।"
        ),
        "poetic_en": (
            "Without affection, scripture-buffs just quarrel on the bench,\n"
            "Blind to the Unseen right inside, pride thickens like a stench.\n"
            "A few free lovers anchor calm inside the quiet hall—\n"
            "Untouched as open sky right through this marketplace's sprawl."
        ),
        "explanation_hi": "भीतर अलख न दिखे तो ज्ञान भी अहंकार ('अलिमानु') बन जाता है; नेही उसे अचल शांति में बदल देता है।",
        "explanation_en": "Scholarship without inner sight fuels conceit; love anchors you quietly inside.",
    },
    {
        "uid": "saami_nehu_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Nehu (Alif)",
        "book_page": 105,
        "pdf_page": 614,
        "variants_note": "Part 2 Nehu (Alif) #3; chakor-bee-fish-bird longing quartet",
        "lines_dev": [
            "पलक न लाए परे, नेही नारायण खों,",
            "मन में चंदु चकोर जां, दरसन धियानु धरे,",
            "भंवरु रहे न वास रे, जल रे मीन मरे,",
            "सामी तॾी ठरे, जॾी पवे बूंद पपीहे खे।",
        ],
        "lines_roman": [
            "palaka na lāe pare, nehī nārāyaṇa khoṁ,",
            "mana meṁ caṁdu cakora jāṁ, darasana dhiyānu dhare,",
            "bhaṁvaru rahe na vāsa re, jala re mīna mare,",
            "sāmī taɗī ṭhare, jaɗī pave būṁda papīhe khe.",
        ],
        "hi": [
            "सच्चा नेही नारायण से एक पलक भर के लिए भी दूर नहीं हटता;",
            "चकोर के मन में बसे चंद्रमा की तरह वह निरंतर दर्शन का ध्यान धरता है।",
            "भौंरा सुगंध के बिना नहीं रह पाता और मछली जल के बिना मर जाती है—",
            "सामी कहते हैं, जी तभी ठंडा होता है जब पपीहे को स्वाति की बूँद मिल जाए!",
        ],
        "en": [
            "Not for a single blink does the lover step away from Narayana;",
            "Like the chakor holding the moon inside its heart, they meditate on vision.",
            "Bees cannot stay away from fragrance, fish die deprived of water—",
            "Peace arrives only, says Saami, when the raindrop reaches the thirsty bird!",
        ],
        "poetic_hi": (
            "पलक न हटाए परे नेही नारायण पास,\n"
            "चकोर ज्यों चाँद का रखे मन में ध्यान-आस;\n"
            "सुगंध बिन भँवरा न रहे, मीन मरे बिन नीर—\n"
            "पपीहे को बूँद मिले तब सामी ठरे शरीर।"
        ),
        "poetic_en": (
            "Not a single blink parts lover from Narayana's face,\n"
            "Like chakor cradling moons inside the mind's quiet space.\n"
            "No bee avoids perfume, no fish survives on dusty plain—\n"
            "Cool calm descends when thirsty birds catch heaven's drop of rain."
        ),
        "explanation_hi": "चकोर, भौंरा, मछली और पपीहा—चार अनन्य उपमाओं से नारायण-प्रेम की अखंड निष्ठा।",
        "explanation_en": "Chakor, bee, fish, and rainbird—four inseparable emblems of steady love.",
    },
    {
        "uid": "saami_nehu_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Nehu (Alif)",
        "book_page": 106,
        "pdf_page": 615,
        "variants_note": "Part 2 Nehu (Alif) #4",
        "lines_dev": [
            "वेनो धियानु धरे, नेही नारायण जो,",
            "सो नारायण नेहीअ खों, पलक न लंघी परे,",
            "अवसि पोइ अभेदु थी, ॾिसनि नैण परे,",
            "बिना कलिप करे, सामी ॻाल्ह सुहबति सां।",
        ],
        "lines_roman": [
            "veno dhiyānu dhare, nehī nārāyaṇa jo,",
            "so nārāyaṇa nehīa khoṁ, palaka na laṁghī pare,",
            "avasi poi abhedu thī, ɗisani naiṇa pare,",
            "binā kalipa kare, sāmī ɠālha suhabati sāṁ.",
        ],
        "hi": [
            "जो नेही शांत बैठकर नारायण का ध्यान लगाता है,",
            "वह नारायण भी अपने नेही से एक पलक भर को दूर नहीं जाते।",
            "अंततः दोनों अभेद होकर उन्हीं आँखों से एक-दूसरे को देखते हैं—",
            "और कल्पना से रहित होकर, सामी कहते हैं, सच्ची संगत में संवाद करते हैं!",
        ],
        "en": [
            "When the lover sits quietly meditating on Narayana,",
            "Narayana never drifts a single blink away from that lover.",
            "In the end, wholly undivided, they look through the same eyes—",
            "Speaking cleanly in true companionship free of fiction, says Saami!",
        ],
        "poetic_hi": (
            "बैठ के ध्यान धरे जो नेही नारायण का,\n"
            "पलक भी दूर न होवे सामी वह साजन सच्चा;\n"
            "अंत में अभेद हो निहारें नैनों से नैन—\n"
            "बिना कलिप सुहबति में पाते जीवन-चैन।"
        ),
        "poetic_en": (
            "Sit calmly holding Narayana inside your quiet breast,\n"
            "And not a blink does Narayana wander from the guest.\n"
            "Merged past any seam, both gaze with one unbroken eye—\n"
            "Sharing honest fellowship without a phantom sigh."
        ),
        "explanation_hi": "ध्यान एकतरफ़ा नहीं—तुम जहाँ बैठकर ध्यान लगाओगे, वहीं नारायण भी पलक झपकाए बिना बैठे मिलते हैं।",
        "explanation_en": "Sit down to remember Narayana and discover He never stood up to leave.",
    },
    {
        "uid": "saami_nehu_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Nehu (Alif)",
        "book_page": 106,
        "pdf_page": 615,
        "variants_note": "Part 2 Nehu (Alif) #5; everyday loving service",
        "lines_dev": [
            "वेनो निहारे, नारायणु नेहिन ॾे,",
            "देहुरा धारे, जपु करे, गायूं नितु चारे,",
            "तेलु मली मंदिर खे, हंदियूं सँवारे,",
            "सामी सँवारे, सेवा करे सेवकु थी।",
        ],
        "lines_roman": [
            "veno nihāre, nārāyaṇu nehina ɗe,",
            "dehurā dhāre, japu kare, gāyūṁ nitu cāre,",
            "telu malī maṁdira khe, haṁdiyūṁ saṁvāre,",
            "sāmī saṁvāre, sevā kare sevaku thī.",
        ],
        "hi": [
            "नारायण स्वयं बैठे हुए अपने प्रेमियों की ओर प्रेम से निहारते रहते हैं;",
            "प्रेमी देवालय सँवारता है, जाप करता है और नित्य गायें चराता है।",
            "मंदिर में तेल-दीपक सँभालकर और बर्तन-चौका साफ़ कर—",
            "सामी कहते हैं, वह सच्चा सेवक बनकर नित्य सहज सेवा करता है!",
        ],
        "en": [
            "Narayana sits watching His lovers with warm affection;",
            "While the lover tends the shrine, chants, and grazes cattle daily.",
            "Pouring lamp-oil in the temple and scrubbing pots spotless—",
            "Acting as humble servant, says Saami, they turn chores into devotion!",
        ],
        "poetic_hi": (
            "नारायण बैठे निहारें नेहिन की ओर सदा,\n"
            "नेही देहुरा सँवारे, गाय चराए नित्य जपा;\n"
            "मंदिर तेल-दीया रख, साफ़ करे सब ठाम—\n"
            "सेवक बन सामी करे सहज सेवा का काम।"
        ),
        "poetic_en": (
            "Narayana sits smiling warmly at His loving crew,\n"
            "Who tend the shrine, hum quiet prayers, and graze the cattle too.\n"
            "Wiping lamp rims, scouring bowls till every corner glows—\n"
            "Simple daily chores turn worship wherever love flows."
        ),
        "explanation_hi": "सामी का धरती से जुड़ा धर्म: गाय चराना, दीया जलाना और बर्तन माँजना—ये सब ही नारायण की ऊँची सेवा हैं।",
        "explanation_en": "No ivory towers here—grazing cows, oiling lamps, and scrubbing pans are top-shelf devotion.",
    },
    {
        "uid": "saami_nehu_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Nehu (Alif)",
        "book_page": 106,
        "pdf_page": 615,
        "variants_note": "fn.1 ॻटियल, अर्स बोस (trapped/aching); app. 'सरूप जी (को)'",
        "lines_dev": [
            "पल पल पुकारे, नेही नैण भरी करे,",
            "आउ मुंहींजा सुपिरिन, वेहु न विसारे,",
            "तुंहींजे इश्क़ अलग कियो, लाई लिव लारे,",
            "मुअन खे मारे, मेलो कंदें कन सां?",
        ],
        "lines_roman": [
            "pala pala pukāre, nehī naiṇa bharī kare,",
            "āu muṁhīṁjā supirina, vehu na visāre,",
            "tuṁhīṁje iśqa alaga kiyo, lāī liva lāre,",
            "muana khe māre, melo kaṁdeṁ kana sāṁ?",
        ],
        "hi": [
            "आँखें भरकर वह नेही पल-पल पुकार रहा है:",
            "हे मेरे प्रियतम! आ जाओ, अब दूर बैठकर मत भुलाओ।",
            "तेरे इश्क़ ने मुझे सबसे अलग कर दिया और तेरी धुन में उलझा दिया—",
            "पहले से मरे हुए को और मारकर आख़िर किससे मिलन करोगे?",
        ],
        "en": [
            "With brimming eyes the lover calls out every single pulse:",
            "Come, my Beloved—do not sit far off forgetting me!",
            "Your love set me apart from crowds and strung me to one tune—",
            "If You slay one already dead, whom will You meet?",
        ],
        "poetic_hi": (
            "पल-पल पुकारे नेही भर के दोनों नैन,\n"
            "आओ सुपिरिन मेरे, बैठ के दो नैन-चैन;\n"
            "इश्क़ ने अलग किया, लगाई तेरी ही आस—\n"
            "मुए को मार के किससे मिलोगे दिल-पास?"
        ),
        "poetic_en": (
            "With brimming eyes the lover calls through every ticking beat:\n"
            "Come near, Beloved—don't forget me from Your distant seat.\n"
            "Your love pulled me from crowds and tied my sight to You alone—\n"
            "Finish off a ghost, and who'll stay left upon the stone?"
        ),
        "explanation_hi": "आर्त पुकार में छिपा मीठा तर्क: अगर विरह में ही मिट गया तो मिलने आओगे किससे?",
        "explanation_en": "Playful urgency in tears: if waiting kills me first, who will greet You at the door?",
    },
    {
        "uid": "saami_nehu_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Nehu (Alif)",
        "book_page": 107,
        "pdf_page": 616,
        "variants_note": "Part 2 Nehu (Alif) #7; light ink blur on L2 right end, corroborated carefully",
        "lines_dev": [
            "निमाटो नेही, नितु दांहूं करे दर्द सां,",
            "तुंहींजी सिक सोघो कियो, तिरी दिल दीनी,",
            "बिरधु सुञाणी पांहिंजो, आउ पिरिन तूहें,",
            "सामी चए विही, करियुं मुंहीं मुक़ाबिल ॻाल्हियूं।",
        ],
        "lines_roman": [
            "nimāṭo nehī, nitu dāṁhūṁ kare darda sāṁ,",
            "tuṁhīṁjī sika sogho kiyo, tirī dila dīnī,",
            "biradhu suñāṇī pāṁhiṁjo, āu pirina tūheṁ,",
            "sāmī cae vihī, kariyuṁ muṁhī muqābila ɠālhiyūṁ.",
        ],
        "hi": [
            "यह विनम्र नेही दर्द के साथ नित्य पुकार लगाता है:",
            "तेरी तड़प ने मेरे दिल को कसकर बाँध लिया है और मैंने वह तुझे सौंप दिया।",
            "अपने दयालु स्वभाव (बिरद) को पहचानकर हे प्रियतम, तू स्वयं आ जा—",
            "सामी कहते हैं, बैठकर मेरे साथ आमने-सामने दिल की बातें कर!",
        ],
        "en": [
            "This humble lover cries out daily through deep ache:",
            "Your longing gripped this heart tight, and I handed it to You.",
            "Remember Your gracious pledge and come Yourself, Beloved—",
            "Sit down with me, says Saami, and let us talk face to face!",
        ],
        "poetic_hi": (
            "दीन नेही नित दर्द संग करे यही पुकार,\n"
            "तेरी सिक ने दिल बाँधा, दिया तुझको यार;\n"
            "बिरद अपना पहचान के आ जा सुपिरिन पास—\n"
            "बैठ सामी आमने-सामने बोलें दिल की आस।"
        ),
        "poetic_en": (
            "This modest lover cries out daily through an aching chest:\n"
            "Your longing grabbed my heart and left it wholly Yours to keep.\n"
            "Remember Your old vow of grace and step inside the gate—\n"
            "Pull up a chair and talk things through face-to-face before it's late."
        ),
        "explanation_hi": "'करियुं मुंहीं मुक़ाबिल ॻाल्हियूं'—प्रभु कोई दूर का राजा नहीं, आमने-सामने बैठकर बतियाने वाला मित्र है।",
        "explanation_en": "Forget formal audiences—Saami invites the Beloved to pull up a chair and chat.",
    },
    {
        "uid": "saami_nehu_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Nehu (Alif)",
        "book_page": 107,
        "pdf_page": 616,
        "variants_note": "fn.1 लखी (seeing/knowing); Part 2 Nehu (Alif) #8",
        "lines_dev": [
            "पांहिंजो कियो पाणु, मूरख पाइनि मति रे,",
            "पटी तकि कला सां, पिसनि प्रीति पकाणु,",
            "सामी वेना सम थी, के नेही निरबाण,",
            "जनकी प्रीति पछाण, सतगुर ॾिनी सरूप जी।",
        ],
        "lines_roman": [
            "pāṁhiṁjo kiyo pāṇu, mūrakha pāini mati re,",
            "paṭī taki kalā sāṁ, pisani prīti pakāṇu,",
            "sāmī venā sama thī, ke nehī nirabāṇa,",
            "janakī prīti pachāṇa, satagura ɗinī sarūpa jī.",
        ],
        "hi": [
            "मूर्ख लोग विवेक के बिना अपने अहंकार को ही सबसे बड़ा मान बैठते हैं;",
            "पर जो बुद्धि और कला से प्रीति के पक्के मार्ग पर चलते हैं,",
            "सामी कहते हैं, वे मुक्त नेही समभाव में स्थित हो जाते हैं—",
            "जिन्हें सतगुरु ने निज-स्वरूप की सच्ची प्रीति पहचान कराई है!",
        ],
        "en": [
            "Without wit, fools crown their own small ego supreme;",
            "While discerning souls step cleanly onto mature love's road.",
            "Poised in equality sit the liberated lovers, says Saami—",
            "Given clear recognition of true Form's love by the Guru!",
        ],
        "poetic_hi": (
            "बिन मति मूरख खुद को ही मान बैठे महान,\n"
            "कला-विवेक संग पावें प्रेमी पक्का ठान;\n"
            "सामी सम हो बैठ गए वे नेही निरबान—\n"
            "सतगुरु ने दी जिन्हें सरूप-प्रीति पहचान।"
        ),
        "poetic_en": (
            "Short on wit, fools crown the petty ego lord of all,\n"
            "While steady hearts walk cleanly through love's ripened hall.\n"
            "Seated even-eyed stand the liberated ones, says Saami—\n"
            "Handed true recognition straight from the Guru's warmth."
        ),
        "explanation_hi": "अज्ञान हमें खुद का पुजारी बनाता है; सद्गुरु की प्रीति समभाव में स्थिर कर देती है।",
        "explanation_en": "Ego worship shrinks the room; the Guru's love expands it into equal poise.",
    },
    {
        "uid": "saami_nehu_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Nehu (Alif)",
        "book_page": 107,
        "pdf_page": 616,
        "variants_note": "Part 2 Nehu (Alif) #9",
        "lines_dev": [
            "पांहिंजो कियो पाणु, मूरख पाइनि मति रे,",
            "ढोलर जां देह में, ताती थासनि ताण,",
            "सामी चढ़िया सीरु ते, के नेही निरबाण,",
            "जनकी प्रीति पछाण, सतगुर ॾिनी सरूप जी।",
        ],
        "lines_roman": [
            "pāṁhiṁjo kiyo pāṇu, mūrakha pāini mati re,",
            "ḍholara jāṁ deha meṁ, tātī thāsani tāṇa,",
            "sāmī caṛhiyā sīru te, ke nehī nirabāṇa,",
            "janakī prīti pachāṇa, satagura ɗinī sarūpa jī.",
        ],
        "hi": [
            "बिना समझ के मूर्ख लोग अपने अहंकार को ही सँभालकर बैठे रहते हैं,",
            "और इस नश्वर देह में तपती तृष्णाओं के पीछे दौड़ते हैं।",
            "पर सामी कहते हैं, कुछ मुक्त नेही सीधी धारा पर सवार हो गए—",
            "जिन्हें सतगुरु ने निज-स्वरूप की प्रीति की पहचान दे दी!",
        ],
        "en": [
            "Without insight, fools keep worshipping their own ego,",
            "Chasing hot feverish cravings inside this fleeting frame.",
            "Yet liberated lovers climbed straight onto the steady tide, says Saami—",
            "Taught to recognize the love of their own true Form by the Guru!",
        ],
        "poetic_hi": (
            "मूरख बिन मति खुद के गुमान में ही उलझे,\n"
            "तन में तपते लालच के पीछे भागें-भटकें;\n"
            "सामी सीधी धार चढ़े वे नेही निरबान—\n"
            "सतगुरु दी जिन्हें सरूप-प्रीति की पहचान।"
        ),
        "poetic_en": (
            "Witless crowds stand guard around their fragile pride,\n"
            "Racing hot ambitions underneath a mortal hide.\n"
            "Free lovers stepped aboard the steady tide, says Saami—\n"
            "Lit by the Guru's steady hint of native beauty."
        ),
        "explanation_hi": "देह की गर्मी में दौड़ने के बजाय धारा पर सवार हो जाओ—यही नेही की सरल चाल है।",
        "explanation_en": "Stop running feverish errands inside clay; step lightly onto the living river.",
    },
    {
        "uid": "saami_nehu_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Nehu (Alif)",
        "book_page": 108,
        "pdf_page": 617,
        "variants_note": "fn.1 ख़ातिर जमअ, दिल जाउ (reassured/contented)",
        "lines_dev": [
            "भुलनि खों भरमु, मथे कंहिं मरण जो,",
            "मही वेना पाण खे, रतु बिन हॾ चमु,",
            "को नेही निरवैरु रहे, सामी सम सोहमु,",
            "जंहिंकी ख़ातिर जमअ, कई समुझाई सतगुरूअ।",
        ],
        "lines_roman": [
            "bhulani khoṁ bharamu, mathe kaṁhiṁ maraṇa jo,",
            "mahī venā pāṇa khe, ratu bina haɗa camu,",
            "ko nehī niravairu rahe, sāmī sama sohamu,",
            "jaṁhiṁkī khātira jamaa, kaī samujhāī satagurūa.",
        ],
        "hi": [
            "भूले हुए लोगों को सदा सिर पर मृत्यु का भरम सताता रहता है;",
            "रक्त, हड्डी और चमड़े के शरीर को ही वे अपना आपा मान बैठते हैं।",
            "पर सामी कहते हैं, कोई निर्वैर नेही समभाव और 'सोऽहम्' में स्थित रहता है—",
            "जिसे सतगुरु ने समझाकर हृदय में पक्की निश्चिंतता भर दी हो!",
        ],
        "en": [
            "Lost folk stay haunted by death hovering overhead,",
            "Taking blood, bone, and skin to be the whole self.",
            "Only a malice-free lover rests even inside 'I am That,' says Saami—",
            "Reassured completely by the true Guru's clear teaching!",
        ],
        "poetic_hi": (
            "भूले लोगों के सिर सदा मरण का भरम डोले,\n"
            "खून-हड्डी-चमड़े को ही अपना आपा बोले;\n"
            "निर्वैर नेही सम रहे सामी सोऽहम्-धाम—\n"
            "सतगुरु समझा के कर दिया मन को आराम।"
        ),
        "poetic_en": (
            "Lost folk walk beneath death's shadow every restless hour,\n"
            "Confusing blood and skin and bone with lasting inner power.\n"
            "Free of grudges, one lover stays anchored in 'I am That'—\n"
            "Calmly assured by Guru's word past every threat."
        ),
        "explanation_hi": "हड्डी-चमड़े से ऊपर उठकर 'सोऽहम्' में स्थित होते ही मृत्यु का भय अपने आप विदा हो जाता है।",
        "explanation_en": "Realize you're bigger than blood and bone, and death's shadow loses all sting.",
    },
    {
        "uid": "saami_nehu_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Nehu (Alif)",
        "book_page": 108,
        "pdf_page": 617,
        "variants_note": "fn.2 सहदशीलता वारा (tolerant/forbearing); moth & glowing lamp",
        "lines_dev": [
            "परची जीअं पतंग, जली मथा जोति में,",
            "तीअं दोस्तीअ जी दौर में, नेही बिया निसंग,",
            "लाली लाल गुलाल थिया, रहति सचीअ जा रंग,",
            "सहणु सीलु सतसंग, सामी किया सतगुरूअ।",
        ],
        "lines_roman": [
            "paracī jīaṁ pataṁga, jalī mathā joti meṁ,",
            "tīaṁ dostīa jī daura meṁ, nehī biyā nisaṁga,",
            "lālī lāla gulāla thiyā, rahati sacīa jā raṁga,",
            "sahaṇu sīlu satasaṁga, sāmī kiyā satagurūa.",
        ],
        "hi": [
            "जैसे पतंगा रीझकर स्वयं दीपक की ज्योति में जलकर लीन हो जाता है,",
            "वैसे ही मैत्री-प्रेम के इस उत्सव में नेही निडर होकर उतर पड़ते हैं।",
            "सच्चे आचरण के रंग में वे लाल-गुलाल (माणिक) बन जाते हैं—",
            "सामी कहते हैं, सतगुरु ने उन्हें सहनशीलता, शील और सत्संग का वरदान दिया है!",
        ],
        "en": [
            "Just as a moth gladly burns straight into the bright flame,",
            "So lovers enter friendship's feast without a trace of fear.",
            "Dyed into honest living, they glow like crimson rubies—",
            "Blessed by the Guru with patience, grace, and saints' company, says Saami!",
        ],
        "poetic_hi": (
            "परची पतंगा ज्यों जल जाए जोत के बीच,\n"
            "यों दोस्ती-दौर में नेही बे-ख़ौफ़ न सीच;\n"
            "लाली लाल गुलाल हुए सच्ची रहत के रंग—\n"
            "सहन-शील सतसंग दिया सतगुरु ने संग।"
        ),
        "poetic_en": (
            "As the moth dives joyfully inside the lamp's warm fire,\n"
            "So fearless lovers step straight into friendship's bright choir.\n"
            "Tinted bright as crimson rubies through honest living's art—\n"
            "Endurance, grace, and kindly friends stamped firmly on the heart."
        ),
        "explanation_hi": "'सहणु सीलु सतसंग'—सहनशीलता और विनम्र शील के बिना प्रेम का रंग गाढ़ा नहीं होता।",
        "explanation_en": "Add patience and gentle manners to fiery love, and the ruby shine lasts.",
    },
    {
        "uid": "saami_nehu_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Nehu (Alif)",
        "book_page": 108,
        "pdf_page": 617,
        "variants_note": "fn.3 वेनो (seated); unlocked door of love!",
        "lines_dev": [
            "दोस्त दरवाजो, पटी छॾियो प्रेम जो,",
            "पेही अची को बाहलों, नेही निवाजो,",
            "जंहिंखे कियो सतगुरूअ, अटक खों आजो,",
            "विही बिराजो, सामी सुखपति सेज ते।",
        ],
        "lines_roman": [
            "dosta daravājo, paṭī chaɗiyo prema jo,",
            "pehī acī ko bāhaloṁ, nehī nivājo,",
            "jaṁhiṁkhe kiyo satagurūa, aṭaka khoṁ ājo,",
            "vihī birājo, sāmī sukhapati seja te.",
        ],
        "hi": [
            "मित्र ने अपने प्रेम का दरवाज़ा पूरी तरह खोल छोड़ा है;",
            "कोई आदरणीय नेही आगे बढ़कर उसके भीतर प्रवेश कर लेता है।",
            "जिसे सतगुरु ने हर बाधा और अटक से मुक्त कर दिया—",
            "सामी कहते हैं, वह सुख-सम्राट की सेज पर निर्भय विराजमान हो गया!",
        ],
        "en": [
            "The Friend flung the door of love completely wide open;",
            "Only a respectful, bold lover steps right inside.",
            "Freed from every snag by the true Guru—",
            "They take their sovereign seat on peace's couch, says Saami!",
        ],
        "poetic_hi": (
            "दोस्त ने खोल दिया प्रेम का सब दरवाज़ा,\n"
            "नेही आदर संग पैठा बन के घर का राजा;\n"
            "सतगुरु ने जिसे अटक से कर दिया आज़ाद—\n"
            "सुखपति की सेज बिराजो सामी, निर्भय आबाद।"
        ),
        "poetic_en": (
            "The Friend unlatched love's heavy door and swung it open wide,\n"
            "An honored, gentle lover steps right warmly back inside.\n"
            "Cleared cleanly of each stubborn snag beneath the Guru's hand—\n"
            "Seated on peace's sovereign couch across a sunny land."
        ),
        "explanation_hi": "'पटी छॾियो'—द्वार तो पहले से खुला पड़ा है; भीतर आने की हिम्मत बस एक क़दम की है।",
        "explanation_en": "No keys hidden under the mat—the door stands wide open whenever you step in.",
    },
    {
        "uid": "saami_nehu_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Nehu (Alif)",
        "book_page": 109,
        "pdf_page": 618,
        "variants_note": "Part 2 Nehu (Alif) #13; slight print ink smudge on L1-L3 right edges, carefully read from scan",
        "lines_dev": [
            "पांहिंजी पाण मंझि, बुधी जंहिं ब्रह्मा ज्ञान,",
            "भुली सुख सुरग जा, पासी कनि परमाण,",
            "नेहन जी नंदिन खों, नेही थिया निरवाण,",
            "पाणु वराई पाण, सामी जाणिनि सरवगत।",
        ],
        "lines_roman": [
            "pāṁhiṁjī pāṇa maṁjhi, budhī jaṁhiṁ brahmā jñāna,",
            "bhulī sukha suraga jā, pāsī kani paramāṇa,",
            "nehana jī naṁdina khoṁ, nehī thiyā niravāṇa,",
            "pāṇu varāī pāṇa, sāmī jāṇini saravagata.",
        ],
        "hi": [
            "जिसने अपने ही भीतर ब्रह्म-ज्ञान की वाणी सुन ली,",
            "वह स्वर्ग के सुखों को भूलकर प्रत्यक्ष प्रमाण का अनुगामी हो गया।",
            "प्रेम की निर्मल नदी से होकर वे नेही मुक्त हो गए—",
            "और अपने आप से मिलकर, सामी कहते हैं, सर्वव्यापी को जान गए!",
        ],
        "en": [
            "Who heard Brahma's wisdom straight inside themselves,",
            "Forgot heavenly comforts to follow living proof.",
            "Through love's bright stream those lovers reached release—",
            "Merging Self with Self, says Saami, they know the All-Pervading!",
        ],
        "poetic_hi": (
            "अपने आपे भीतर सुन लिया ब्रह्म का ज्ञान,\n"
            "स्वर्ग-सुख भुला के पा लिया प्रत्यक्ष प्रमाण;\n"
            "नेह की नदी बीच तिर के हुए निरबान—\n"
            "आपे में मिल सामी जाना सरवगत भगवान।"
        ),
        "poetic_en": (
            "Hearing pure wisdom echo inside their own quiet hall,\n"
            "Heaven's shiny promises ceased tempting them at all.\n"
            "Drifting down affection's stream straight into calm release—\n"
            "One Self joined with Self, they know the All-Pervading peace."
        ),
        "explanation_hi": "स्वर्ग के सुख से बड़ी बात अपने ही भीतर सर्वव्यापी को पहचान लेना है।",
        "explanation_en": "Knowing the All-Pervading indoors outshines every brochure of paradise.",
    },
    {
        "uid": "saami_nehu_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Nehu (Alif)",
        "book_page": 109,
        "pdf_page": 618,
        "variants_note": "3-line sloka; fn.1 अच्छा रहत; fn.2 माया रहित यानी परमात्मा; fn.3 नूरो/निधान",
        "lines_dev": [
            "गुर गम जंहिं लायो, नेहु निरंजन देव सां,",
            "सामी लधो सुख नेंह, लहो लहायो,",
            "जागी विञायो, अविद्या भरमु अंदर मूं।",
        ],
        "lines_roman": [
            "gura gama jaṁhiṁ lāyo, nehu niraṁjana deva sāṁ,",
            "sāmī ladho sukha neṁha, laho lahāyo,",
            "jāgī viñāyo, avidiyā bharamu aṁdara mūṁ.",
        ],
        "hi": [
            "जिसने गुरु-गम के सहारे उस माया-रहित निरंजन देव से नेह लगाया,",
            "सामी कहते हैं, उसने सच्चे प्रेम का महासुख और भारी लाभ पा लिया;",
            "और जागते ही अपने भीतर से अविद्या का सारा भरम मिटा डाला!",
        ],
        "en": [
            "Who fastened love to the spotless Lord through the Guru's clue,",
            "Gained the vast joy and dividend of true affection, says Saami—",
            "Waking up and sweeping ignorance's mist clean from within!",
        ],
        "poetic_hi": (
            "गुरु-गम से जिसने जोड़ा निरंजन संग नेह,\n"
            "सामी पाया परम सुख, मिटा सारा संदेह;\n"
            "जाग के भीतर से हटा दिया अविद्या-भ्रम—\n"
            "असली लाभ जीवन का हुआ आज उत्तम।"
        ),
        "poetic_en": (
            "Guided by the Guru's key to love the Spotless One,\n"
            "They harvested love's bright reward before the day was done.\n"
            "Waking up to clear away the haze from deep inside—\n"
            "Nothing misty lingers where calm daylight comes to bide."
        ),
        "explanation_hi": "'निरंजन' यानी जिस पर माया का अंजन (कालिख) नहीं चढ़ता—उससे नेह लगाना ही सच्ची कमाई है।",
        "explanation_en": "Love the One untouched by maya's soot, and watch inner fog lift effortlessly.",
    },
    {
        "uid": "saami_nehu_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Nehu (Alif)",
        "book_page": 109,
        "pdf_page": 618,
        "variants_note": "Part 2 Nehu (Alif) #15; helpless physicians vs love's cure",
        "lines_dev": [
            "जंहिं हबीब हणी, लारक लाती नेह जी,",
            "वनी तंहिं चोटीअ खों, सामी सची कणी,",
            "घटीअ लिकी कीन परे, लूं लूं चाह घणी,",
            "नाली तबीबन, तुंहींजूं सब थियूं कमियूं।",
        ],
        "lines_roman": [
            "jaṁhiṁ habība haṇī, lāraka lātī neha jī,",
            "vanī taṁhiṁ coṭīa khoṁ, sāmī sacī kaṇī,",
            "ghaṭīa likī kīna pare, lūṁ lūṁ cāha ghaṇī,",
            "nālī tabībana, tuṁhīṁjūṁ saba thiyūṁ kamiyūṁ.",
        ],
        "hi": [
            "प्रियतम (हबीब) ने जिसे नेह की मीठी चोट मारकर जगा दिया,",
            "सामी कहते हैं, वह चोटी की सच्ची कनी (शिखर-धुन) में चढ़ गया।",
            "घाट-घटी में वह कहीं छिप नहीं पाता, रोम-रोम में गहरी चाह बसी है—",
            "हे हकीमो! तुम्हारी सारी दवाएँ इस प्रेम-रोग के आगे फीकी पड़ गईं!",
        ],
        "en": [
            "Struck softly by the Beloved's arrow of affection,",
            "They caught the surest peak-spark, says Saami.",
            "Impossible to hide in any lane—every pore brims with longing—",
            "O doctors, all your remedies fall completely short before this ache!",
        ],
        "poetic_hi": (
            "जिसको हबीब ने मारी नेह की मीठी चोट,\n"
            "सामी चोटी चढ़ गया छोड़ जगत की खोट;\n"
            "रोम-रोम में चाह बसी, अब छिपे कहीं नाहीं—\n"
            "हकीमों की सब दवाइयाँ पड़ गईं कम ताहीं!"
        ),
        "poetic_en": (
            "Struck by the Beloved's tender arrow sharp and sweet,\n"
            "They scaled the brightest peak leaving the dust beneath their feet.\n"
            "Every pore brims openly—too bright to stay disguised—\n"
            "Leaving every clinic's pills politely paralyzed."
        ),
        "explanation_hi": "'तबीबन तुंहींजूं सब थियूं कमियूं'—प्रेम का रोग किसी वैद्य या हकीम की पुड़िया से नहीं, केवल प्रियतम के मिलने से ठीक होता है।",
        "explanation_en": "No apothecary bottles a cure for love—only the Beloved writes that prescription.",
    },
    {
        "uid": "saami_nehu_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Nehu (Alif)",
        "book_page": 110,
        "pdf_page": 619,
        "variants_note": "Part 2 Nehu (Alif) #16",
        "lines_dev": [
            "तो बिनु रहे कीअं, बिरहनि इश्क़ लपेटी,",
            "तनु मनु धनु पलाई, ॾिनो तुंहींजे नेह,",
            "सिकंदी तिड़िया ॾींहं, आउ दया रखु दिल में।",
        ],
        "lines_roman": [
            "to binu rahe kīaṁ, virahani iśqa lapeṭī,",
            "tanu manu dhanu palāī, ɗino tuṁhīṁje neha,",
            "sikaṁdī tiṛiyā ɗīhaṁ, āu dayā rakhu dila meṁ.",
        ],
        "hi": [
            "प्रेम में लिपटी यह विरहणी भला तेरे बिना कैसे रह सकती है?",
            "तेरे नेह पर उसने तन, मन और धन सब कुछ अर्पित कर दिया है;",
            "तरसते-तरसते दिन बीतते जा रहे हैं—अब दिल में दया रखकर आ जाओ!",
        ],
        "en": [
            "Wrapped tight inside love, how can this aching bride live without You?",
            "She laid body, mind, and wealth entirely down for Your affection;",
            "Days slip past in yearning—bring mercy in Your heart and come!",
        ],
        "poetic_hi": (
            "तेरे बिना कैसे रहे यह इश्क़-लिपटी नार?\n"
            "तन-मन-धन सब दे दिया तेरे नेह के द्वार;\n"
            "तरस-तरस के दिन गए, अब दया दिल में ला—\n"
            "देर न कर मेरे साजना, जल्दी मिल जा आ।"
        ),
        "poetic_en": (
            "Wrapped tight inside affection, how can this bride survive apart?\n"
            "Mind, body, purse, and pride all sit stacked inside Your heart.\n"
            "Longing days slip swiftly past across the open plain—\n"
            "Let mercy open up Your door and greet me once again."
        ),
        "explanation_hi": "सीधा-सरल तीन पंक्तियों का समर्पण: जब सब कुछ दिया जा चुका है, तब अब बस दया का आगमन शेष है।",
        "explanation_en": "Three unadorned lines: when everything is handed over, only mercy remains.",
    },
    {
        "uid": "saami_nehu_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Nehu (Alif)",
        "book_page": 110,
        "pdf_page": 619,
        "variants_note": "fn.1 दर्शन (sight/glimpse); Part 2 Nehu (Alif) #17",
        "lines_dev": [
            "नेहु इहोड़ी, जंहिंखे इश्क़ अजीब जी,",
            "सो वेनो दरस दरियाह में, बियाई सभ बोड़ी,",
            "सामी मुंहु मोड़ी, कंहिं ॾे ॾिसी कीनकी।",
        ],
        "lines_roman": [
            "nehu ihoṛī, jaṁhiṁkhe iśqa ajība jī,",
            "so veno darasa dariyāha meṁ, biyāī sabha boṛī,",
            "sāmī muṁhu moṛī, kaṁhiṁ ɗe ɗisī kīnakī.",
        ],
        "hi": [
            "जिसके भीतर उस अद्भुत प्रभु के इश्क़ की ऐसी गहरी लगन है,",
            "वह द्वैत को डुबोकर सीधे दर्शन की दरिया में बैठ गया है।",
            "सामी कहते हैं, वह मुँह मोड़कर फिर किसी दूसरे की ओर देखता ही नहीं!",
        ],
        "en": [
            "Whoever carries such rare love for the Wondrous One,",
            "Drowned all duality and sits straight inside vision's river.",
            "Turning away from side shows, says Saami, they glance at nothing else!",
        ],
        "poetic_hi": (
            "ऐसा नेह अजीब का जिसके भीतर होय,\n"
            "द्वैत डुबो के दरस के दरिया बैठा सोय;\n"
            "सामी मुँह मोड़ के अब देखे दूजी ओर न—\n"
            "इक ही धारा बीच बहे, छूटा जग का शोर।"
        ),
        "poetic_en": (
            "Where love for the Astonishing runs deep past every mark,\n"
            "Duality sinks cleanly down beneath the vision-bark.\n"
            "Head turned wholly toward the stream, says Saami, calm and free—\n"
            "Zero side glances linger toward passing pageantry."
        ),
        "explanation_hi": "'बियाई सभ बोड़ी'—जैसे भारी पत्थर नदी में डूब जाता है, वैसे ही द्वैत भी दर्शन की दरिया में डूब जाता है।",
        "explanation_en": "Sink duality right to the riverbed, and vision flows uninterrupted.",
    },
    {
        "uid": "saami_nehu_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Nehu (Alif)",
        "book_page": 110,
        "pdf_page": 619,
        "variants_note": "3-line sloka; Part 2 Nehu (Alif) #18",
        "lines_dev": [
            "जे तूं पहतीं पारि पिरिन खे, त ख़बरु ॾे करी,",
            "नेई निआपो नेह जो, वहिलो आउ वरी,",
            "चेतो करि चरी, मतां ढकी कंहिं डारियो।",
        ],
        "lines_roman": [
            "je tūṁ pahatīṁ pāri pirina khe, ta khabaru ɗe karī,",
            "neī niāpo neha jo, vahilo āu varī,",
            "ceto kari carī, matāṁ ḍhakī kaṁhiṁ ḍāriyo.",
        ],
        "hi": [
            "यदि तू उस पार प्रियतम तक पहुँच जाए तो मेरी ख़बर ज़रूर दे देना!",
            "मेरे नेह का संदेश लेकर जल्दी लौट आना—",
            "अरे ओ बावली, होशियार रहना, कहीं रास्ते में किसी पराए के जाल में न उलझ जाना!",
        ],
        "en": [
            "If you reach the far shore where the Beloved waits, pass my news!",
            "Carry love's quick letter straight back without delay—",
            "Stay wide awake, wild messenger, lest someone divert you off the way!",
        ],
        "poetic_hi": (
            "पहुँच जो जाओ उस पार प्रीतम के द्वार,\n"
            "देना ख़बर मेरी वहाँ नेह भरी पुकार;\n"
            "संदेशा ले के झटपट फिर आ जाना पास—\n"
            "होश रखना बावली, कहीं छूटे ना विश्वास।"
        ),
        "poetic_en": (
            "If you cross to the far bank where the Friend waits in light,\n"
            "Drop news of this small heart and bring love's message right.\n"
            "Stay brisk and watchful on the road, wild courier of mine—\n"
            "Don't let stray roadside chatter steal your urgent sign."
        ),
        "explanation_hi": "मन रूपी दूत को सामी की चेतावनी: संदेश पहुँचाते समय रास्ते की भटकन से सचेत रहो।",
        "explanation_en": "A charming tip to the wandering mind: deliver the letter without stopping at every stall.",
    },
    {
        "uid": "saami_nehu_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Nehu (Alif)",
        "book_page": 111,
        "pdf_page": 620,
        "variants_note": "fn.1 पक, बे-शक (sure/certain)",
        "lines_dev": [
            "जॾहांको जानिब सीं, थियो नेहु लगी रिवाजु,",
            "विसरी वियो कीनकी, तॾहांको तकरारु,",
            "याद असालकी यारु, असीं भी याद करियुं था यार खे।",
        ],
        "lines_roman": [
            "jaɗahāṁko jāniba sīṁ, thiyo nehu lagī rivāju,",
            "visarī viyo kīnakī, taɗahāṁko takarāru,",
            "yāda asālakī yāru, asīṁ bhī yāda kariyuṁ thā yāra khe.",
        ],
        "hi": [
            "जब से प्रियतम के साथ मेरे नेह की यह अटूट रीत जुड़ गई,",
            "तब से मन से सारे झगड़े और तकरार पूरी तरह विसर गए;",
            "वह यार भी हमें याद रखता है और हम भी निश्चय ही उसी यार को याद करते रहते हैं!",
        ],
        "en": [
            "Ever since affection took root between me and the Beloved,",
            "Every noisy quarrel slipped cleanly out of memory;",
            "That Friend holds us close in mind—and surely we keep remembering the Friend!",
        ],
        "poetic_hi": (
            "जब से जानिब संग लगी नेह वाली यह रीत,\n"
            "बिसर गए सब झगड़े, मिटी तकरार की जीत;\n"
            "यार हमें जो याद करे, हम भी करें उसे याद—\n"
            "अटल पक्की दोस्ती रही सामी आबाद।"
        ),
        "poetic_en": (
            "Since loving closeness settled in between the Friend and me,\n"
            "Old fights and bitter quarrels walked clean off memory.\n"
            "The Friend keeps us inside the heart, and we keep Him in view—\n"
            "One steady back-and-forth of grace, unbroken, warm, and true."
        ),
        "explanation_hi": "'तकरारु' गायब होते ही यार की याद दोनों तरफ़ से एक साथ बहने लगती है।",
        "explanation_en": "Drop the arguments and notice remembrance flows smoothly in both directions.",
    },
    {
        "uid": "saami_nehu_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Nehu (Alif)",
        "book_page": 111,
        "pdf_page": 620,
        "variants_note": "Part 2 Nehu (Alif) #20; app. 'रखियाईं (को), छॾी (गिया)'",
        "lines_dev": [
            "जंहिंखे नेहु निरमरु, मोड़ी कियो मरम सां,",
            "मिटियो तंहिंजे मन मूं, भुलाणो भरमु,",
            "लिव ॾिनाईं लक में, सामी सभु आलमु,",
            "दोस वराई दमु, खाली कई कोटकर।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe nehu niramaru, moṛī kiyo marama sāṁ,",
            "miṭiyo taṁhiṁje mana mūṁ, bhulāṇo bharamu,",
            "liva ɗināīṁ laka meṁ, sāmī sabhu ālamu,",
            "dosa varāī damu, khālī kaī koṭakara.",
        ],
        "hi": [
            "जिसे मर्म सहित निर्मल और कोमल नेह लग गया,",
            "उसके मन से भटकन और भरम सदा के लिए मिट गए।",
            "लाखों के बीच उसने सारे संसार को उसी एक लौ से देखा—",
            "और मित्र की श्वास में डूबकर, सामी कहते हैं, अंदर का घर अहं से ख़ाली कर दिया!",
        ],
        "en": [
            "Once tender, spotless love settled deep with clear insight,",
            "Wandering and confusion drained right off the mind.",
            "Through crowds they held focus seeing the whole world in One, says Saami—",
            "Breathing the Friend's breath, they cleared every brick of ego from the house!",
        ],
        "poetic_hi": (
            "जिसको निर्मल नेह लगा मरम भरी रीति,\n"
            "मिट गया मन का भ्रम-भटकन, जगी साँची प्रीति;\n"
            "सामी सब आलम देखा इक लिव के उजियार—\n"
            "दोस्त-दम संग ख़ाली किया अहं वाला द्वार।"
        ),
        "poetic_en": (
            "Where spotless, gentle love took root with quiet subtlety,\n"
            "Confusion packed its suitcase up and left immediately.\n"
            "Across the crowd one single light unified the hall—\n"
            "Sweeping empty every corner once cluttered with pride's wall."
        ),
        "explanation_hi": "'खाली कई'—भीतर जब अहंकार की भीड़ ख़ाली हो जाती है तब दोस्त की साँस अपने आप भरती है।",
        "explanation_en": "Clear the furniture of pride out first, and the Friend's breath fills every room.",
    },
    {
        "uid": "saami_nehu_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Nehu (Alif)",
        "book_page": 111,
        "pdf_page": 620,
        "variants_note": "Part 2 Nehu (Alif) #21; lamp lit inside the heart (dila meṁ)",
        "lines_dev": [
            "जंहिं ॾे निहारी, नेही नैण भरी करे,",
            "तंहिंखे पियालो प्रेम जो, पूरणु पियारे,",
            "करे मस्त दया सां, अचरजु ॾेखारे,",
            "बाणियां चए बारे, ॾियो रखी दिल में।",
        ],
        "lines_roman": [
            "jaṁhiṁ ɗe nihārī, nehī naiṇa bharī kare,",
            "taṁhiṁkhe piyālo prema jo, pūraṇu piyāre,",
            "kare masta dayā sāṁ, acaraju ɗekhāre,",
            "bāṇiyāṁ cae bāre, ɗiyo rakhī dila meṁ.",
        ],
        "hi": [
            "जिसकी ओर सच्चा नेही आँखें भरकर प्रेम से निहारता है,",
            "उसे वह पूर्ण प्रेम का प्याला भरपूर पिला देता है।",
            "दया से उसे मस्त करके वह अद्भुत लीला दिखाता है—",
            "और सामी कहते हैं, दिल के भीतर ही एक अमर दीपक जला देता है!",
        ],
        "en": [
            "Whoever catches the tender gaze of a loving soul,",
            "Gets poured a full, overflowing cup of love.",
            "Dazzling them gently into serene bliss and wonder—",
            "They light a steady lamp right inside the heart, says Saami!",
        ],
        "poetic_hi": (
            "जिसकी ओर नेही निहारे भर प्रेम के नैन,\n"
            "पूरण प्रेम का प्याला पिला दे सहज चैन;\n"
            "दया से मस्त कर अचरज रूप दिखाए—\n"
            "सामी दिल के भीतर ही अमिट दीप जलाए।"
        ),
        "poetic_en": (
            "Whoever meets the brimming glance of one who truly loves,\n"
            "Receives a brimming goblet poured gently from above.\n"
            "Lifting wonder straight to bliss through kindness quiet and smart—\n"
            "They place a lit lamp steadily right inside the heart."
        ),
        "explanation_hi": "सच्चे प्रेमी की एक निगाह भी दूसरे के दिल में दीपक जला देने की ताक़त रखती है।",
        "explanation_en": "One warm glance from a genuine lover passes the flame straight into your chest.",
    },
    {
        "uid": "saami_nehu_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Nehu (Alif)",
        "book_page": 112,
        "pdf_page": 621,
        "variants_note": "Part 2 Nehu (Alif) #22; blooming garden (gulzar) of liberation",
        "lines_dev": [
            "नेहीअ कियो निरवारु, सामी सति असति जो,",
            "कटी तंहिं कलिपना, ॾिठो ॾिसण हारु,",
            "अची तंहिंजे लीन थी, जंहिंमें सभु संसारु,",
            "सदा रहे गुलज़ारु, निमाटो निरबाण में।",
        ],
        "lines_roman": [
            "nehīa kiyo niravāru, sāmī sati asati jo,",
            "kaṭī taṁhiṁ kalipanā, ɗiṭho ɗisaṇa hāru,",
            "acī taṁhiṁje līna thī, jaṁhiṁmeṁ sabhu saṁsāru,",
            "sadā rahe gulazāru, nimāṭo nirabāṇa meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, नेही ने सत्य और असत्य का स्पष्ट निश्चय कर लिया;",
            "कल्पना को काटकर उसने स्वयं देखने वाले (साक्षी) को देख लिया।",
            "जिसके भीतर सारा संसार समाया है, उसी में वह लीन हो गया—",
            "और विनम्र होकर निर्वाण के खिले बगीचे (गुलज़ार) में सदा बस गया!",
        ],
        "en": [
            "The lover settled cleanly between real and unreal, says Saami;",
            "Cutting fantasy away, they beheld the Seer itself.",
            "Merging right into the One who holds the entire cosmos—",
            "Humbly they bloom forever in liberation's garden (gulzar)!",
        ],
        "poetic_hi": (
            "नेही ने किया निश्चय सामी सत-असत सार,\n"
            "काट कल्पना देख लिया वह सच्चा देखनहार;\n"
            "जिसमें सारा संसार उसी में लीन हुए—\n"
            "गुलज़ार निरबाण बीच सदा नम्र खिले।"
        ),
        "poetic_en": (
            "Love drew the clean line clearly between the real and fake,\n"
            "Sliced fantasy right down and saw the Seer wide awake.\n"
            "Melting softly into Him who holds the cosmic frame—\n"
            "Forever fresh as gardens blooming past all praise or blame."
        ),
        "explanation_hi": "'गुलज़ारु निरबाण में'—मोक्ष कोई सूना रेगिस्तान नहीं, प्रेम के कारण सदा खिला रहने वाला बगीचा है।",
        "explanation_en": "Liberation isn't bare granite—Saami pictures nirvana as a perpetually blooming garden.",
    },
    {
        "uid": "saami_nehu_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Nehu (Alif)",
        "book_page": 112,
        "pdf_page": 621,
        "variants_note": "Part 2 Nehu (Alif) #23",
        "lines_dev": [
            "नेहीअ कियो नियाउ, वेही वेदि सचीअ सां,",
            "तंहिंखे सति असति जो, सच्चो पियो समाउ,",
            "वेनो अनीथ तखत ते, मेटी दुनिया दाउ,",
            "ॼाणी दिलबर दाउ, सामी माणे सांत सुखु।",
        ],
        "lines_roman": [
            "nehīa kiyo niyāu, vehī vedi sacīa sāṁ,",
            "taṁhiṁkhe sati asati jo, sacco piyo samāu,",
            "veno anītha takhata te, meṭī duniyā dāu,",
            "ñāṇī dilabara dāu, sāmī māṇe sāṁta sukhu.",
        ],
        "hi": [
            "नेही ने सच्चे वेद-विचार के संग बैठकर निष्पक्ष न्याय कर लिया;",
            "उसे सत्य और असत्य की पूरी और सच्ची समझ भीतर समा गई।",
            "दुनियादारी के दाँव-पेंच मिटाकर वह असीम सिंहासन पर बैठ गया—",
            "और दिलबर के ढंग को पहचानकर, सामी कहते हैं, शांत सुख भोग रहा है!",
        ],
        "en": [
            "Sitting with clear inquiry, the lover gave a fair verdict;",
            "Truth and falsehood sorted neatly right inside the chest.",
            "Clearing worldly scheming off to take the Boundless throne—",
            "Knowing the Beloved's art, says Saami, they live in quiet peace!",
        ],
        "poetic_hi": (
            "नेही ने किया न्याय वेद सच्चे संग बैठ,\n"
            "सत और असत की समझ हिय में गई पैठ;\n"
            "दुनिया के दाँव मिटा बैठा अनीथ तख़्त—\n"
            "दिलबर दाँव जान सामी माणता शांत सुख।"
        ),
        "poetic_en": (
            "Sitting calmly beside inquiry, love passed a fair decree,\n"
            "Real and cardboard sorted cleanly out immediately.\n"
            "Ditching marketplace maneuvers for the Boundless chair—\n"
            "Knowing the Beloved's touch, calm peace fills all the air."
        ),
        "explanation_hi": "जब विवेक का न्याय हो जाता है तो दिलबर के खेल को समझने की शांत कला आ जाती है।",
        "explanation_en": "Settle real from fake once, and the Beloved's playful hand stops surprising you.",
    },
    {
        "uid": "saami_nehu_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Nehu (Alif)",
        "book_page": 112,
        "pdf_page": 621,
        "variants_note": "3-line sloka; fn.1 जाप (chant/knowledge); Nagas, Naths & Avadhuts bowing to love!",
        "lines_dev": [
            "नागन कीन नवायो, नाथु निवायो नेह,",
            "असल अवधूतन खे, मड़िई अना मेह,",
            "कन जागंदी ॾींहं, कन खे पलक में परचो थियो।",
        ],
        "lines_roman": [
            "nāgana kīna navāyo, nāthu nivāyo neha,",
            "asala avadhūtana khe, maṛiī anā meha,",
            "kana jāgaṁdī ɗīhaṁ, kana khe palaka meṁ paraco thiyo.",
        ],
        "hi": [
            "कठिन नाग-हठ ने भले ही न झुकाया हो, पर प्रेम ने नाथ-योगियों को भी झुका दिया!",
            "सच्चे अवधूतों पर प्रेम की अपार वर्षा सदा होती रहती है—",
            "कोई दिन भर जागकर तप करता है, और किसी को पलक झपकते ही मिलन मिल जाता है!",
        ],
        "en": [
            "Rigid discipline couldn't bend the proud—yet love bowed even the Naths!",
            "True Avadhuts sit forever under boundless rain of love—",
            "Some wake day after day striving, while others meet union in a single blink!",
        ],
        "poetic_hi": (
            "कठिन हठ से न झुके, नेह ने नाथ झुकाया,\n"
            "सच्चे अवधूतों पे प्रेम-मेघ नित छाया;\n"
            "कोई दिन भर जागता फिरे, खोजे सामी राह—\n"
            "किसी को पलक झपकते ही मिल जाती वाह।"
        ),
        "poetic_en": (
            "Tough austerity left stone unbent—love bowed the Nath himself!\n"
            "True Avadhuts stand drenched in ceaseless rain past shelf on shelf.\n"
            "Some labor round the clock on guard searching every street—\n"
            "While others blink once, smile aloud, and fall right at His feet."
        ),
        "explanation_hi": "'नाथु निवायो नेह'—जहाँ कठोर हठयोग हार जाता है, वहाँ एक कोमल प्रेम की बूंद नाथ-अवधूत सबको झुका देती है।",
        "explanation_en": "Where iron austerity stalls out, one soft raindrop of love bows even wandering masters.",
    },
]
