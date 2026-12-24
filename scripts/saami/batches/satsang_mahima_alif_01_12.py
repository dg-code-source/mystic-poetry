#!/usr/bin/env python3
"""Batch 5.6f: Satsang Mahima (Alif) #1-12 (san_0570.pdf pp.243-246, book pp.23-26).

Launches 11th live chapter 'satsang_mahima' (UID 'saami_ang_11_satsang_mahima', id=11)!
Includes Janaka-Sanaka-Sukadeva-Datta roll-call (#12) & mirage-water (#9).
Visually proofed straight from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "satsang_mahima"
CHAPTER_UID = "saami_ang_11_satsang_mahima"

CHAPTER_META = {
    "uid": "saami_ang_11_satsang_mahima",
    "genre": "satsang_mahima",
    "genre_label": "सतसंग महिमा (अलिफ़/बे)",
    "id": 11,
    "title": "सतसंग महिमा प्रकरण: आहिनि अगम अपार, राहनि राम मिलण जूं",
    "theme": "सत्संग का अद्वितीय मार्ग, रोम-रोम में दर्शन और जनक-सनक-शुकदेव-दत्त की साखी (भाग 1, अलिफ़ श्लोक 1–12)",
    "theme_en": "Glory of Holy Company, Seeing the Beloved in Every Pore & Ancient Sages (Part 1, Alif Slokas 1–12)",
    "tags": ["satsang_mahima", "satsang", "holy-company", "advaita", "vedanta", "part-1"],
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 23–26 (PDF pp. 243–246), Satsang Mahima (Alif) #1–12",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (सतसंग महिमा अलिफ़, श्लोक 1–12)\n"
        "1. **राम-मिलन की एक सीधी राह (1–3)**: यद्यपि ईश्वर तक पहुँचने के असंख्य मार्ग कहे जाते हैं, संत सामी के अनुसार सबका निचोड़ एक ही है—सच्ची साधु-संगति।\n"
        "2. **अंतर्मुखी झरोखा और रोम-रोम में मूरत (4–8)**: द्वार-द्वार जाकर विरह का ढिंढोरा पीटने की आवश्यकता नहीं; सत्संग से मिली चाबी अंदर का ताला खोलते ही हर रोम में प्रियतम की मूरत चमक उठती है।\n"
        "3. **मृगतृष्णा का भंग और ऋषि-परंपरा (9–12)**: संसार को मृगतृष्णा और स्वप्न जानकर पुरुषार्थ करें; #12 में स्वयं सहस्र-फण शेषनाग, जनक, सनक, शुकदेव और दत्तात्रेय के संग सत्संग की अद्वितीय महिमा गाई गई है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_satsang_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 23,
        "pdf_page": 243,
        "variants_note": "opens Satsang Mahima (Alif); fn.1 अगम = बेअंत; fn.2 अपार = बेहद; fn.3 निरवारु = ज़ाहिरु/अगह्री; var 'राहूं (गर)'",
        "lines_dev": [
            "आहिनि अगम अपार, राहनि राम मिलण जूं,",
            "तिन सभेई में हिकड़ी, साध संगति निरवारु,",
            "सामी मिलु तन्हिं सां, करे प्रिम पियारु,",
            "त दोसत जो दीदारु, ॾिसीं बेहद भरम री।",
        ],
        "lines_roman": [
            "āhini agama apāra, rāhini rāma milaṇa jūṁ,",
            "tina sabheī meṁ hikaṛī, sādha saṁgati niravāru,",
            "sāmī milu tanhiṁ sāṁ, kare prima piyāru,",
            "ta dosata jo dīdāru, ɗisīṁ behada bharama rī.",
        ],
        "hi": [
            "राम से मिलने की राहें तो अनंत और अपार हैं,",
            "पर उन सबमें सबसे सीधी और स्पष्ट एक ही है—सच्ची साधु-संगति!",
            "सामी कहते हैं, प्रेम और स्नेह से उस संगति में जुड़ जाओ,",
            "तो बिना किसी भरम के बेहद में उस मित्र-प्रभु के प्रत्यक्ष दर्शन कर सकोगे!",
        ],
        "en": [
            "Boundless and countless run the roads leading to Ram,",
            "Yet standing clearest among them all is one: the company of true saints;",
            "Join them with tender love and affection, says Saami—",
            "And behold the Friend directly in the boundless, free of doubt!",
        ],
        "poetic_hi": (
            "राम-मिलन की राहें तो सामी, अगम-अपार बताईं,\n"
            "उन सबमें एक सीधी-प्रकट, साधु-संगति गाईं;\n"
            "प्रेम-प्यार से मिल जा उसमें, छोड़ सभी संदेह—\n"
            "बेहद दोसत का दीदार पा, बिना भरम के गेह!"
        ),
        "poetic_en": (
            "Endless and uncharted spread the highways back to Ram,\n"
            "One shines clearest of them all: good saints calm and warm.\n"
            "Join their circle simply with affection bright and true—\n"
            "Doubt drops off, says Saami, and the Friend steps into view."
        ),
        "explanation_hi": "हज़ार साधनाएँ अपनी जगह हैं, पर संत सामी के अनुसार सबसे सीधी और सुगम राह सच्ची सत्संगति है।",
        "explanation_en": "Amid countless spiritual highways, Saami names true company as the clearest shortcut straight to the Friend.",
    },
    {
        "uid": "saami_satsang_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 23,
        "pdf_page": 243,
        "variants_note": "fn.4 कलियाणु = भलो, सुखु; apparatus: 'भूलाऊं (को)', 'निज सार (गया)', 'रहिं (गया, गर)'",
        "lines_dev": [
            "अथी सभु कलियाणु, भरमु भुलाऊं दूरि करि,",
            "मिली महद जननि सां, छिन मातरु पदु जाणु,",
            "पसी पांहिंजो पाणु, तूं सामी रहु सियार में।",
        ],
        "lines_roman": [
            "athī sabhu kaliyāṇu, bharamu bhulāūṁ dūri kari,",
            "milī mahada janani sāṁ, china mātaru padu jāṇu,",
            "pasī pāṁhiṁjo pāṇu, tūṁ sāmī rahu siyāra meṁ.",
        ],
        "hi": [
            "सारे भ्रम और भटकाव दूर करते ही जीवन में संपूर्ण कल्याण ही कल्याण है,",
            "महापुरुषों के साथ केवल एक क्षण मात्र बैठकर ही परम पद पहचान लो,",
            "सामी कहते हैं, अपने आप को प्रत्यक्ष देखकर सदा जाग्रत होश में बने रहो!",
        ],
        "en": [
            "Pure well-being waits once you clear illusion and straying away,",
            "Even one brief moment beside great souls reveals the highest state;",
            "Seeing your own true Self, says Saami, stay poised in clear alertness!",
        ],
        "poetic_hi": (
            "सब कल्याण ही है सामी, भरम-भूल कर दूर,\n"
            "संतों संग एक छिन बैठ, जान ले पद भरपूर;\n"
            "अपना आप देख भीतर—\n"
            "सदा सचेत होश में रह, मिटे अंधियारा क्रूर!"
        ),
        "poetic_en": (
            "Pure blessing greets you once you sweep your straying fog aside,\n"
            "One single breath beside great saints throws open doors wide.\n"
            "Look directly at yourself—\n"
            "And dwell awake, says Saami, calm on clarity's shelf."
        ),
        "explanation_hi": "परम पद वर्षों की तपस्या नहीं मांगता; महापुरुषों के संग एक सजग क्षण भी जीवन की दिशा बदल देता है।",
        "explanation_en": "Awakening does not count decades; one attentive moment beside great souls points straight at yourself.",
    },
    {
        "uid": "saami_satsang_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 23,
        "pdf_page": 243,
        "variants_note": "clean high-res scan on san_0570.pdf p.243",
        "lines_dev": [
            "अथी सभु कलियाणु, भरमु भुलाऊं दूरि करि,",
            "मिली साध संगति सां, सामी पाणु सुञाणु,",
            "इहा उदिया जाणु, पाअणु परमेसर जो।",
        ],
        "lines_roman": [
            "athī sabhu kaliyāṇu, bharamu bhulāūṁ dūri kari,",
            "milī sādha saṁgati sāṁ, sāmī pāṇu suñāṇu,",
            "ihā udiyā jāṇu, pāaṇu paramesara jo.",
        ],
        "hi": [
            "भ्रम और भुलक्कड़पन दूर हटाओ तो हर ओर कल्याण ही है,",
            "सामी कहते हैं, साधु-संगति में बैठकर अपने असली आप को पहचान लो,",
            "यही परमेश्वर को प्राप्त करने की सच्ची युक्ति और उषा-किरण समझो!",
        ],
        "en": [
            "All welfare shines once doubt and forgetfulness are cleared away,",
            "Inside the company of saints, recognize your true Self, says Saami;",
            "Know this alone to be the real dawn and clue for finding God!",
        ],
        "poetic_hi": (
            "कल्याण ही कल्याण है, भरम-भुलक्कड़ दूर कर,\n"
            "साधु-संग मिल सामी, अपना आप पहचान धर;\n"
            "परमेसर पाने की यही—\n"
            "सच्ची उदिया-युक्ति जान, भटकन छोड़ अब घर!"
        ),
        "poetic_en": (
            "Clear forgetfulness and doubt—all good already stands,\n"
            "Know yourself inside good company across these waking lands.\n"
            "Call that the true sunrise clue—\n"
            "For reaching God directly, says Saami, inside you."
        ),
        "explanation_hi": "ईश्वर कहीं दूर से नहीं मिलते; सत्संग में स्वयं की पहचान होना ही परमात्म-प्राप्ति का सूर्योदय है।",
        "explanation_en": "Finding God is not a long expedition—knowing yourself in saintly company is already the sunrise.",
    },
    {
        "uid": "saami_satsang_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 24,
        "pdf_page": 244,
        "variants_note": "fn.1 वाई = बोली (speech/talk); apparatus: 'सामी (को)'",
        "lines_dev": [
            "दरि दरि कीम ॿुधाए, सामी सिक पिरिनि जी,",
            "मिली साध संगति सां, वाईअ सभ वञाए,",
            "पाई ॻियात गुरूअ जी, अंतरमुखि मनु लाए,",
            "त लूंअ लूंअ मंझि लकाए, मूरत महबूबनि जी।",
        ],
        "lines_roman": [
            "dari dari kīma ḇudhāe, sāmī sika pirini jī,",
            "milī sādha saṁgati sāṁ, vāīa sabha vañāe,",
            "pāī g̱iyāta gurūa jī, aṁtaramukhi manu lāe,",
            "ta lūṁa lūṁa maṁjhi lakāe, mūrati mahabūbani jī.",
        ],
        "hi": [
            "सामी कहते हैं, अपने प्रियतम के प्रेम की तड़प को घर-घर जाकर मत सुनाते फिरो!",
            "साधु-संगति में जुड़कर बाहर की सारी बेकार बकवास विसर्जित कर दो,",
            "गुरु से आत्म-ज्ञान पाकर मन को सहज ही अंतर्मुखी लगा दो,",
            "तब तुम्हारे रोम-रोम के भीतर स्वयं प्रियतम की मूरत चमक उठेगी!",
        ],
        "en": [
            "Never go door to door broadcasting your longing for the Beloved, says Saami!",
            "Joining the company of saints, let all idle chatter drop away;",
            "Receiving the Guru's wisdom, bend your attention cleanly inward—",
            "And inside every single pore the Beloved's living form will glow!",
        ],
        "poetic_hi": (
            "घर-घर न सुनाता फिर सामी, प्रीतम-लगन की पीर,\n"
            "साधु-संग मिल व्यर्थ बोली, सब बहा दे तीर;\n"
            "गुरु-ग्यान पाकर मन को भीतर जोड़ एक बार—\n"
            "रोम-रोम में झलकेगी, महबूब की मूरत यार!"
        ),
        "poetic_en": (
            "Quit knocking door to door to broadcast longing for the Friend,\n"
            "In saintly company let useless chatter hit its end.\n"
            "Take wisdom from the Guru and bend attention home—\n"
            "Every pore will glow with His form, says Saami, wherever you roam."
        ),
        "explanation_hi": "सच्ची विरह-तड़प शोर नहीं मचाती; वाणी थमने और मन के भीतर मुड़ते ही हर रोम में दर्शन होता है।",
        "explanation_en": "Genuine longing guards its quiet: hush idle talk, face inward, and every pore becomes a shrine.",
    },
    {
        "uid": "saami_satsang_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 24,
        "pdf_page": 244,
        "variants_note": "fn.2 झरोके = दरी, जाअ; fn.3 लूंअ लूंअ = रोम रोम; var 'हबु (को, गया)'",
        "lines_dev": [
            "दरि दरि कीम ॿुधाए, हक़ु हक़ीक़त ॻाल्हड़ी,",
            "मिली महद जननि सां, झाती झरोके पाए,",
            "अविद्या कुल्फ़ अंदर जो लथु कुंजीअ सां लाहे,",
            "त लूंअ लूंअ मंझि लकाए, मूरत महबूबनि जी।",
        ],
        "lines_roman": [
            "dari dari kīma ḇudhāe, haqu haqīqata g̱ālhaṛī,",
            "milī mahada janani sāṁ, jhātī jharoke pāe,",
            "avidyā kulfa aṁdara jo lathu kuṁjīa sāṁ lāhe,",
            "ta lūṁa lūṁa maṁjhi lakāe, mūrati mahabūbani jī.",
        ],
        "hi": [
            "सत्य और हक़ीक़त की पावन बात दर-दर पर मत बिखेरते फिरो,",
            "महापुरुषों के संग बैठकर भीतर के झरोखे से एक बार झाँककर देखो,",
            "अंदर लगे अविद्या के ताले को सत्संग की कुंजी से उतार दो,",
            "तब रोम-रोम के भीतर स्वयं महबूब की मूरत दमक उठेगी!",
        ],
        "en": [
            "Do not hawk the secret talk of ultimate Truth at every doorway,",
            "Sitting with great souls, peek quietly through the inner lattice window;",
            "Open ignorance's inner padlock with the key of wisdom—",
            "And watch the Beloved's living form shine inside every pore!",
        ],
        "poetic_hi": (
            "दर-दर न लुटाता फिर, हक़-हक़ीक़त की बात,\n"
            "संतों संग झरोखे से झाँक, भीतर देख प्रभात;\n"
            "अविद्या का ताला चाबी से खोल उतार—\n"
            "रोम-रोम में जगमगाए, महबूब की मूरत यार!"
        ),
        "poetic_en": (
            "Stop advertising hidden Truth from street corner to gate,\n"
            "Sit beside great saints and peep inside the inner grate.\n"
            "Slip wisdom's key inside the lock that ignorance kept tight—\n"
            "Every pore will blaze with His image, luminous and bright."
        ),
        "explanation_hi": "परम सत्य बहस का सामान नहीं; भीतर के झरोखे पर चाबी लगते ही वह रोम-रोम में जगमगा उठता है।",
        "explanation_en": "Ultimate Truth is meant to be unlocked silently from the inside lattice, not debated on every porch.",
    },
    {
        "uid": "saami_satsang_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 24,
        "pdf_page": 244,
        "variants_note": "fn.4 चौकी = आस्तानु, जाअ (seat/throne)",
        "lines_dev": [
            "इहा पोथी पढ़ु, जंहिं सां लहीं अलख खे,",
            "मिली साध संगति सां, चेतन चौकी चढ़ु,",
            "अविद्या मंझि न अड़ु, समुझ री सामी चए।",
        ],
        "lines_roman": [
            "ihā pothī paṛhu, jaṁhiṁ sāṁ lahīṁ alakha khe,",
            "milī sādha saṁgati sāṁ, cetana caukī caṛhu,",
            "avidyā maṁjhi na aṛu, samujha rī sāmī cae.",
        ],
        "hi": [
            "वही एक सच्ची पोथी पढ़ो जिससे अलख प्रभु की प्राप्ति हो,",
            "साधु-संगति में जुड़कर शुद्ध चेतना की ऊँची चौकी पर आसन जमाओ,",
            "सामी कहते हैं, बिना समझ के अविद्या के कीचड़ में मत अटकते रहो!",
        ],
        "en": [
            "Read that one real book by which you discover the Unseen,",
            "In saintly company climb straight onto the seat of pure Consciousness;",
            "Stop getting stuck inside ignorance, devoid of insight, says Saami!",
        ],
        "poetic_hi": (
            "वही एक पोथी पढ़ मना, जिससे अलख मिले,\n"
            "साधु-संग मिल चेतन की ऊँची चौकी पे चढ़े;\n"
            "बिना समझ सामी—\n"
            "अविद्या के जाल में यूँ ही मत अटक मरे!"
        ),
        "poetic_en": (
            "Read the single living book that brings the Unseen near,\n"
            "Climb Awareness' throne beside the saints whose gaze is clear.\n"
            "Empty of understanding—\n"
            "Quit snagging feet inside the mud of fog, says Saami here."
        ),
        "explanation_hi": "ग्रंथ बहुत हैं, पर असली पोथी वही है जो चेतना की चौकी पर बिठाकर अलख से मिला दे।",
        "explanation_en": "Skip endless shelves—study only what seats you on Awareness' throne and puts the Unseen in reach.",
    },
    {
        "uid": "saami_satsang_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 25,
        "pdf_page": 245,
        "variants_note": "apparatus: 'पांहिंजो (को)'",
        "lines_dev": [
            "अजाइबु आहे, संगति साधू जन जी,",
            "अविद्या मैलु अंदर मूं, धोई सभ लाहे,",
            "सामी लखाए, पांहिंजो पाणु अखिनि सां।",
        ],
        "lines_roman": [
            "ajāibu āhe, saṁgati sādhū jana jī,",
            "avidyā mailu aṁdara mūṁ, dhoī sabha lāhe,",
            "sāmī lakhāe, pāṁhiṁjo pāṇu akhini sāṁ.",
        ],
        "hi": [
            "सच्चे साधु-जनों की संगति सचमुच बड़ी अद्भुत और निराली होती है!",
            "वह भीतर जमी अविद्या की सारी मैल को जड़ से धोकर उतार देती है,",
            "और सामी कहते हैं, इन्हीं आँखों के सामने तुम्हारा अपना असली रूप दिखा देती है!",
        ],
        "en": [
            "Truly astonishing is the living company of genuine saints!",
            "Scrubbing every stain of ignorance cleanly from inside;",
            "It shows you your very own true Self right before your eyes, says Saami!",
        ],
        "poetic_hi": (
            "अजब-निराली महिमा है, साधु-जन संग की,\n"
            "भीतर की अविद्या-मैल धो, मिटा दे रंग दंग की;\n"
            "सामी! सीधा दिखला दे—\n"
            "अपना असली आप इन्हीं आँखों से एक क्षण की!"
        ),
        "poetic_en": (
            "Marvelous past telling is the circle of good saints,\n"
            "Washing ignorance's grime past all outer paints.\n"
            "Plain before your waking sight—\n"
            "It hands you back yourself, says Saami, crystal bright."
        ),
        "explanation_hi": "सत्संग कोई प्रवचन-सभा नहीं, वह साबुन है जो भीतर की मैल धोकर तुम्हें तुमसे ही मिलवा देता है।",
        "explanation_en": "True company is not a lecture hall—it is clear water washing away dust so you finally see yourself.",
    },
    {
        "uid": "saami_satsang_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 25,
        "pdf_page": 245,
        "variants_note": "fn.1 बजर कपाट = सख़्त दरवाज़ा; apparatus: 'विसाहु (गर)'",
        "lines_dev": [
            "कूड़ा घड़म घात, मूरख मन जी भाउ तूं,",
            "मिली साध संगति सां, वठु विसाहूं वात,",
            "त खोली बजर कपाट, कामिल ॾिनी कल सां।",
        ],
        "lines_roman": [
            "kūṛā ghaṛama ghāta, mūrakha mana jī bhāu tūṁ,",
            "milī sādha saṁgati sāṁ, vaṭhu visāhūṁ vāta,",
            "ta kholī bajara kapāṭa, kāmila ɗinī kala sāṁ.",
        ],
        "hi": [
            "अरे मूर्ख मन! झूठे घड़ंत और कपट के दाँव-पेंच छोड़ दे,",
            "साधु-संगति में जाकर विश्वास से भरी सीधी बात ग्रहण कर,",
            "तब वे पूर्ण संत अपनी दिव्य कला से तेरे भीतर के वज्र-कपाट खोल देंगे!",
        ],
        "en": [
            "O foolish mind, stop spinning crooked schemes and false traps!",
            "Meet the company of saints and take up the word of steady trust;",
            "Then perfected masters, with quiet art, will swing your diamond-hard doors wide!",
        ],
        "poetic_hi": (
            "मूरख मन! झूठी चाल और घड़त छोड़ अब यार,\n"
            "साधु-संग से पकड़ ले विश्वास-भरी विचार;\n"
            "खोल वज्र-कपाट तेरे—\n"
            "कामिल संत दे दें कला से, भीतर का दीदार!"
        ),
        "poetic_en": (
            "Foolish mind, drop forged excuses and clever crooked plots,\n"
            "Take trust's straight counsel from the saints to slip those rusted knots.\n"
            "Then diamond doors swing open—\n"
            "With perfected craft they wake the light no lock can ever hold."
        ),
        "explanation_hi": "चतुराई और बहाने भीतर के दरवाज़े पर ताला लगाते हैं; भरोसा ही वह कला है जिससे वज्र-कपाट खुलते हैं।",
        "explanation_en": "Clever excuses bolt the gate tighter; honest trust lets masters swing diamond doors wide open.",
    },
    {
        "uid": "saami_satsang_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 25,
        "pdf_page": 245,
        "variants_note": "apparatus: 'ख़ासु (को)'; mirage-water motif",
        "lines_dev": [
            "सामी जाणिज छलु, काया माया कुल खे,",
            "जिअं सुखु सपने जो, मिरगह तरिश्ना जो जलु,",
            "जाॻी कढी जीअ मूं, गुरुगम खामु ख़ललु,",
            "करे जनमु सफलु, मिली साध संगति सां।",
        ],
        "lines_roman": [
            "sāmī jāṇija chalu, kāyā māyā kula khe,",
            "jiaṁ sukhu sapane jo, miragaha tariśnā jo jalu,",
            "jāg̱ī kaḍhī jīa mūṁ, gurugama khāmu khalalu,",
            "kare janamu saphalu, milī sādha saṁgati sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, इस देह, माया और परिवार के मोह को छल ही समझना,",
            "यह सब सपने के सुख और हिरन की मृगतृष्णा के पानी जैसा मिथ्या है!",
            "जागकर गुरुगम ज्ञान से मन के भीतर का कच्चा उपद्रव बाहर निकाल दो,",
            "और साधु-संगति में जुड़कर अपना मनुष्य जन्म सफल कर लो!",
        ],
        "en": [
            "Recognize body, wealth, and clan-clinging as passing mirage, says Saami,",
            "Fleeting like dream-pleasure and desert water chasing a thirsty deer;",
            "Wake up and clear raw disturbance out through the Guru's insight—",
            "And make this human birth bear true fruit in saintly company!",
        ],
        "poetic_hi": (
            "काया-माया-कुल का खेल, सामी छल पहिचान,\n"
            "सपने का सुख जैसे हो, मृगतृष्णा जल समान;\n"
            "जागकर निकाल जी से गुरुगम से कच्चा ख़लल—\n"
            "साधु-संग मिल कर ले, अपना मानव जनम सफल!"
        ),
        "poetic_en": (
            "Spot body, wealth, and clan-pride as mirage upon the plain,\n"
            "Like joy dreamt in a bedroom or fake pools in desert rain.\n"
            "Wake up and sweep raw static out by the Guru's quiet lamp—\n"
            "Make human birth bear real fruit inside the saints' own camp."
        ),
        "explanation_hi": "रेगिस्तान का मृगजल प्यास नहीं बुझाता; सत्संग में जागकर कच्चे भ्रम निकाल देना ही मानव जीवन की सार्थकता है।",
        "explanation_en": "Mirage water never quenched a deer—waking inside saintly company turns a fleeting birth fruitful.",
    },
    {
        "uid": "saami_satsang_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 26,
        "pdf_page": 246,
        "variants_note": "fn.1 पुरखारथु = कोशिश; fn.2 समरथु = बलवानु; fn.3 अकथु = चवण खां बाहर; fn.4 लोड़ी = गोल्ही",
        "lines_dev": [
            "करि पुरखारथु, मिली महद जननि सां,",
            "ममता विञाई मन जी, सामी थीं समरथु,",
            "त आतमु पदु अकथु, लोड़ी लहीं घर मूं।",
        ],
        "lines_roman": [
            "kari purakhārathu, milī mahada janani sāṁ,",
            "mamatā viñāī mana jī, sāmī thīṁ samarathu,",
            "ta ātamu padu akathu, loṛī lahīṁ ghara mūṁ.",
        ],
        "hi": [
            "महापुरुषों के साथ जुड़कर सच्चा पुरुषार्थ और प्रयास करो,",
            "मन से ममता को विसर्जित कर, सामी कहते हैं, भीतर से सामर्थ्यवान बनो,",
            "तब उस अकथनीय आत्म-पद को तुम खोजकर अपने ही घर के भीतर पा लोगे!",
        ],
        "en": [
            "Join noble souls and put forward earnest spiritual effort,",
            "Letting clinging leave the mind, grow strong inside, says Saami;",
            "Then you will search and discover that indescribable Self right inside your home!",
        ],
        "poetic_hi": (
            "संतों के संग मिल मना, कर सच्चा पुरखारथु,\n"
            "मन की ममता खोय सामी, भीतर से हो समरथु;\n"
            "तब वह अकथ आतम-पद—\n"
            "खोजते ही मिल जावेगा, अपने ही घर के पथु!"
        ),
        "poetic_en": (
            "Step beside great souls and give one earnest, steady try,\n"
            "Let clinging drop until true strength rises calm inside.\n"
            "Then the Self beyond all words—\n"
            "Awaits discovery right indoors, says Saami, where life abides."
        ),
        "explanation_hi": "सत्संग आलस्य नहीं सिखाता; वह ममता हटाकर भीतर ही अकथनीय घर खोजने का असली पुरुषार्थ जगाता है।",
        "explanation_en": "Holy company never breeds laziness—it fires the real courage needed to uncover what lives indoors.",
    },
    {
        "uid": "saami_satsang_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 26,
        "pdf_page": 246,
        "variants_note": "fn.5 मुरचो = आमों सामों थिणु, दूबदू थिणु, मेलो; apparatus: 'कोड़िन (को)', 'जंहिं (को)'",
        "lines_dev": [
            "सभ कों पदु ऊंचो, साध संगति हरि भगति जो,",
            "कोड़िनि में को हिकड़ो, समुझे साधु सचो,",
            "लायो तंहिं मरुचो, सामी सुपिरिनि सां।",
        ],
        "lines_roman": [
            "sabha koṁ padu ūṁco, sādha saṁgati hari bhagati jo,",
            "koṛini meṁ ko hikaṛo, samujhe sādhu saco,",
            "lāyo taṁhiṁ maruco, sāmī supirini sāṁ.",
        ],
        "hi": [
            "साधु-संगति और हरि-भक्ति का पद सबसे ऊँचा है,",
            "पर करोड़ों में कोई एक विरला ही इस सच्ची साधुता को समझ पाता है,",
            "सामी कहते हैं, उसी ने सचमुच प्रियतम से आमने-सामने का मोर्चा जोड़ा है!",
        ],
        "en": [
            "Higher than every other station stands saintly company and love for God,",
            "Yet only one in tens of millions grasps the honest saint's worth;",
            "That rare soul alone locks gaze face to face with the Beloved, says Saami!",
        ],
        "poetic_hi": (
            "सबसे ऊँचा पद है सामी, साधु-संग और हरि-भक्त का,\n"
            "कोड़िन में कोई एक समझे, सच्चा मोल संत का;\n"
            "उसी ने सीधे सामी यार—\n"
            "प्रीतम से जोड़ा मुरचा, आमने-सामने प्यार!"
        ),
        "poetic_en": (
            "Above all worldly ranks stand saints and simple love for God,\n"
            "One soul in millions wakes to catch the beauty on that road.\n"
            "He alone locks straight gaze—\n"
            "Face to face with the Beloved, says Saami, in open praise."
        ),
        "explanation_hi": "हरि-भक्ति और सत्संग की कीमत भीड़ नहीं आंक सकती; करोड़ों में कोई एक ही आमने-सामने मिलन का साहस करता है।",
        "explanation_en": "Crowds miss the highest rank on earth; one soul in millions dares to meet the Beloved head-on.",
    },
    {
        "uid": "saami_satsang_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 26,
        "pdf_page": 246,
        "variants_note": "5-line sloka! fn.6 गावनि = गाइनि; fn.7 सहस फणियां = हज़ारनि फणनि वारा (Sheshnag); fn.8-11 जनकु, सनकु, सुकदेवु, दतु = नाला पुरशनि जा",
        "lines_dev": [
            "किती ॻायां, महिमा साध संगति जी,",
            "सिध साधक जोगी जती, गावनि सहस फणियां,",
            "जनकु, सनकु, सुकदेवु, दतु,",
            "सामी दास बखियां,",
            "जिन की वाक वणियां, से सभेई सुधरिया।",
        ],
        "lines_roman": [
            "kitī g̱āyāṁ, mahimā sādha saṁgati jī,",
            "sidha sādhaka jogī jatī, gāvani sahasa phaṇiyāṁ,",
            "janaku, sanaku, sukadevu, datu,",
            "sāmī dāsa bakhiyāṁ,",
            "jina kī vāka vaṇiyāṁ, se sabheī sudhariyā.",
        ],
        "hi": [
            "साधु-संगति की महिमा भला मैं कितनी गाकर सुनाऊँ?",
            "सिद्ध, साधक, योगी, यती और यहाँ तक कि सहस्र फनों वाला शेषनाग भी इसका यश गाते हैं!",
            "राजा जनक, सनक, शुकदेव और दत्तात्रेय जैसे महापुरुष—",
            "उन सबकी वाणी से सेवक सामी यही दोहराते हैं—",
            "जिन्होंने उस पावन वचन को हृदय में उतार लिया, वे सब भवसागर से तर गए!",
        ],
        "en": [
            "How deeply can I ever sing the glory of holy company?",
            "Adepts, seekers, yogis, celibates—even thousand-hooded Sheshnag—sing its praise!",
            "Janaka, Sanaka, Sukadeva, and Dattatreya alike—",
            "Humbly servant Saami recounts their testimony—",
            "Whoever savored their living speech was wholly redeemed!",
        ],
        "poetic_hi": (
            "कितनी गाऊँ महिमा मैं, साधु-संगति महान की?\n"
            "सिद्ध, साधक, जोगी, जती और सहस-फन शेषनाग भी गावें जी;\n"
            "जनक, सनक, शुकदेव, दत्त—\n"
            "सेवक सामी यही बखान करे—\n"
            "जिनकी जीभ पे यह वाक रमे, वे सारे सुधरें और तरें!"
        ),
        "poetic_en": (
            "How could one tongue finish praising saints in fellowship?\n"
            "Adepts, yogis, thousand-hooded Sheshnag lift it to their lip!\n"
            "Janaka, Sanaka, Sukadeva, Datta—\n"
            "Humble servant Saami echoes the ancient song:\n"
            "Every soul who savors that Word turns whole and strong!"
        ),
        "explanation_hi": "जनक (गृहस्थ), सनक (बाल-ऋषि), शुकदेव (विरक्त) और दत्तात्रेय (अवधूत)—चारों परंपराएँ एक ही बिंदु पर मिलती हैं: सत्संग।",
        "explanation_en": "King Janaka, boy-sage Sanaka, renunciant Sukadeva, and wild Datta all converge on one root: holy company.",
    },
]
