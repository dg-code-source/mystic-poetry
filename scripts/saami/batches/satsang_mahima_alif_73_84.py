#!/usr/bin/env python3
"""Batch 5.6l: Satsang Mahima (Alif) #73-84 (san_0570.pdf pp.267-270, book pp.47-50).

Includes peacocks dancing to thunder (#73), arrow of satsang (#74), not a dry stalk
empty of God (#80), sovereign king (#83), and Rang-Mahal inside the hut (#84)!
Visually proofed straight from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "satsang_mahima"
CHAPTER_UID = "saami_ang_11_satsang_mahima"

SLOKAS: list[dict] = [
    {
        "uid": "saami_satsang_alif_073",
        "sloka_num": 73,
        "orig_sloka_num": 73,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 47,
        "pdf_page": 267,
        "variants_note": "fn.1 लोड़ा = तलब; fn.2 ओरा = रहाणु; fn.3 दौरा = हालत; fn.4 गरज = गजगोड़; peacock-thunder motif",
        "lines_dev": [
            "जिन खे लगी लोड़ा, सामी सुपिरिनि जी,",
            "से मिली साध संगति सां, आशिक़ ओदनि ओरा,",
            "प्रीति वधाई पांहिंजी, माणिनि दरसन दौरा,",
            "जिअं नचनि मोर, ॿुधी गरज गगन जी।",
        ],
        "lines_roman": [
            "jina khe lagī loṛā, sāmī supirini jī,",
            "se milī sādha saṁgati sāṁ, āśiqa odani orā,",
            "prīti vadhāī pāṁhiṁjī, māṇini darasana daurā,",
            "jiaṁ nacani mora, ḇudhī garaja gagana jī.",
        ],
        "hi": [
            "सामी कहते हैं, जिन्हें प्रियतम से मिलने की तीव्र तलब लग गई,",
            "वे प्रेमी साधु-संगति में जुड़कर वहीं शांत आसन जमा लेते हैं,",
            "अपनी प्रीति बढ़ाते हुए वे दर्शन के आनंद-रंग भोगते हैं—",
            "जैसे आकाश में बादलों की गरज सुनते ही मोर नाच उठते हैं!",
        ],
        "en": [
            "Those seized by deep yearning for the Beloved, says Saami,",
            "Step into saintly company and settle warmly right there;",
            "Growing love stronger, they relish waves of direct Vision—",
            "Just as peacocks break into dance hearing thunder in the sky!",
        ],
        "poetic_hi": (
            "जिन्हें लगी तलब सामी, प्रीतम के मिलन की,\n"
            "वे आशिक़ साधु-संग आ, धर लें डगर गगन की;\n"
            "प्रीत बढ़ा दरसन की मौज भोगें बार-बार—\n"
            "जैसे घन-गरज सुनकर, नाच उठे मोर-प्यार!"
        ),
        "poetic_en": (
            "Hearts struck by sudden hunger to behold the Beloved's face,\n"
            "Walk into saintly company and linger in that place.\n"
            "Deepening love, they savor radiant waves of sight—\n"
            "Like peacocks breaking into dance at thunder in the height."
        ),
        "explanation_hi": "जिस तरह मेघ-गर्जना सुनकर मोर सहज नाचने लगते हैं, सच्चे प्रेमी संत-वाणी सुनते ही आनंद में झूम उठते हैं।",
        "explanation_en": "Just as clouds wake peacocks without choreography, saintly speech sets longing hearts dancing.",
    },
    {
        "uid": "saami_satsang_alif_074",
        "sloka_num": 74,
        "orig_sloka_num": 74,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 47,
        "pdf_page": 267,
        "variants_note": "fn.5 पिछो अॻो = अॻु पोइ (past and future)",
        "lines_dev": [
            "जंहिंखे बाणु लॻो, सामी साध संगति जो,",
            "तंहिं उलटी अंतरमुखि थी, पांहिंजो पोलु पॻो,",
            "चढ़ियो अनीत अच ते, विकटी दूरि दॻो,",
            "पिछो अऊं अॻो, जाणे सभु सजण जो।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe bāṇu lag̱o, sāmī sādha saṁgati jo,",
            "taṁhiṁ ulaṭī aṁtaramukhi thī, pāṁhiṁjo polu pag̱o,",
            "caṛhiyo anīta aca te, vikaṭī dūri dag̱o,",
            "picho aūṁ ag̱o, jāṇe sabhu sajaṇa jo.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सच्ची साधु-संगति का प्रेम-बाण लग गया,",
            "वह उलटकर अंतर्मुखी हो गया और अपने भीतर का सारा खोखलापन चीर डाला,",
            "भ्रम के कठिन रास्ते पार कर वह अखंड की ऊँची चोटी पर चढ़ गया,",
            "और अब वह आगे-पीछे (भूत-भविष्य) सब कुछ उसी सज्जन-प्रभु का ही मानता है!",
        ],
        "en": [
            "Whoever felt the sharp arrow of saintly company strike home, says Saami,",
            "Turned cleanly inward and pierced right through his own hollow core;",
            "Scaling the Undivided crest far past crooked snares—",
            "He knows both past and future belong wholly to the Friend!",
        ],
        "poetic_hi": (
            "जिसे बाण लग गया सामी, साधु-संगति का तीर,\n"
            "उलट अंतरमुखी हो उसने, अपना पोल किया चीर;\n"
            "कठिन डगर लाँघ चढ़ा अखंड के शिखर-द्वार—\n"
            "आगा-पीछा सब जाने, बस सज्जन-प्रीतम यार!"
        ),
        "poetic_en": (
            "Struck cleanly by the arrow shot inside the saints' calm hall,\n"
            "He spun indoors and poked straight through his hollow ego-wall.\n"
            "Climbing the Undivided peak past snares along the trail—\n"
            "Both yesterday and tomorrow, says Saami, belong to the Friend past fail."
        ),
        "explanation_hi": "सत्संग का बाण चोट नहीं देता, वह भीतर के खोखलेपन को भेदकर भूत-भविष्य की चिंता मित्र पर छुड़वा देता है।",
        "explanation_en": "That arrow heals instead of wounding—piercing pride until both past and future rest in the Friend.",
    },
    {
        "uid": "saami_satsang_alif_075",
        "sloka_num": 75,
        "orig_sloka_num": 75,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 47,
        "pdf_page": 267,
        "variants_note": "apparatus: 'इबद (को)'",
        "lines_dev": [
            "जंहिंखे लपेटियो, अची इश्क़ अजीब जी,",
            "तंहिं मिली साध संगति सां, संसो सभु मिटियो,",
            "घरी पांहिंजे घर में, पूरनु पदु पीतियो,",
            "सुखी थी लेटियो, सामी सुखपत सेज ते।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe lapeṭiyo, acī iśqa ajība jī,",
            "taṁhiṁ milī sādha saṁgati sāṁ, saṁso sabhu miṭiyo,",
            "gharī pāṁhiṁje ghara meṁ, pūranu padu pītiyo,",
            "sukhī thī leṭiyo, sāmī sukhapata seja te.",
        ],
        "hi": [
            "जिसे उस अद्भुत दिव्य प्रेम ने आकर अपने आगोश में लपेट लिया,",
            "साधु-संगति से जुड़ते ही उसके सारे संशय मिट गए,",
            "अपने ही घर के भीतर उसने परिपूर्ण परम पद का रस पी लिया,",
            "और सामी कहते हैं, अब वह सुखी होकर आनंद की सेज पर निश्चिंत सोता है!",
        ],
        "en": [
            "Whoever was suddenly wrapped warm by that wondrous Love,",
            "Joined holy company and watched every last doubt disappear;",
            "Indoors inside his own house he drank the Complete state—",
            "Now stretched out peacefully, says Saami, upon the couch of sovereign joy!",
        ],
        "poetic_hi": (
            "जिसे लपेट लिया सामी, अजब इश्क़ ने आय,\n"
            "साधु-संग मिल उसका सारा संसो गया मिटाय;\n"
            "अपने ही घर में पी लिया पूरन पद-पियाला—\n"
            "सुखी हो लेटा सुख-सेज पर, निश्चिंत मतवाला!"
        ),
        "poetic_en": (
            "Wrapped suddenly in wondrous Love arriving out of blue,\n"
            "In saintly company every doubt melted clean right through.\n"
            "Right inside his own house he drank the Full state neat—\n"
            "Sprawled easy on joy's royal couch, says Saami, calm and sweet."
        ),
        "explanation_hi": "जब दिव्य प्रेम लपेटता है तो घर के भीतर ही परिपूर्ण रस मिल जाता है और मन निश्चिंत होकर विश्राम करता है।",
        "explanation_en": "Once wondrous love catches you, you drink the Full state at home and sleep without a single alarm.",
    },
    {
        "uid": "saami_satsang_alif_076",
        "sloka_num": 76,
        "orig_sloka_num": 76,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 48,
        "pdf_page": 268,
        "variants_note": "fn.1 साउ = स्वाद; apparatus: 'शाउ (गर)'",
        "lines_dev": [
            "जंहिंखे आयो साउ, सामी साध संगति जो,",
            "अची लॻो तंहिंजो, सहजी दिलबर दाउ,",
            "मिटी दुनिया भाउ, सभ घटि ॾिसे सुपिरिनि।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe āyo sāu, sāmī sādha saṁgati jo,",
            "acī lag̱o taṁhiṁjo, sahajī dilabara dāu,",
            "miṭī duniyā bhāu, sabha ghaṭi ɗise supirini.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सच्ची साधु-संगति का असली स्वाद आ गया,",
            "उसका प्रियतम से मिलने का सुंदर दाँव सहज ही लग गया,",
            "संसार की ओर का खिंचाव मिटते ही वह हर एक हृदय में प्रियतम को देखने लगा!",
        ],
        "en": [
            "Whoever caught the real savor of saintly company, says Saami,",
            "Won effortlessly the Heart-stealer's golden turn;",
            "Worldly clinging gone, he beholds the Beloved inside every heart!",
        ],
        "poetic_hi": (
            "जिसे स्वाद लग गया सामी, साधु-संगति का एक बार,\n"
            "सहज ही उसका दाँव लगा, दिलबर का दीदार;\n"
            "दुनिया का मोह मिटते ही—\n"
            "हर घट में दिखे उसे, अपना प्रीतम-यार!"
        ),
        "poetic_en": (
            "Catch just one sip of savor inside the saints' bright hall,\n"
            "Effortlessly the Beloved's turn drops right at your call.\n"
            "Worldly fondness wiped away—\n"
            "Every heart holds Him, says Saami, plain as day."
        ),
        "explanation_hi": "एक बार असली स्वाद लग जाए तो दुनिया की मिठास फीकी पड़ जाती है और हर दिल में वही एक प्रियतम दिखता है।",
        "explanation_en": "Taste real nectar once and cheap candy stops tempting you—every heart reveals the Beloved.",
    },
    {
        "uid": "saami_satsang_alif_077",
        "sloka_num": 77,
        "orig_sloka_num": 77,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 48,
        "pdf_page": 268,
        "variants_note": "apparatus: 'निहरायो (गिया)', 'ॾिनाईं (को)', 'निहरायो (गर)'",
        "lines_dev": [
            "जंहिंखे रसु आयो, सामी साध संगति जो,",
            "तंहिं मोड़ी मन मोह सां, अंतरमुखि लायो,",
            "गुरुगम सारु सही करे, संसो मिटायो,",
            "निहो निहायो, सुखु लधाईं सम जो।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, sāmī sādha saṁgati jo,",
            "taṁhiṁ moṛī mana moha sāṁ, aṁtaramukhi lāyo,",
            "gurugama sāru sahī kare, saṁso miṭāyo,",
            "niho nihāyo, sukhu ladhāīṁ sama jo.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे साधु-संगति का सच्चा रस आ गया,",
            "उसने मन को बाहरी मोह से मोड़कर भीतर की ओर लगा दिया,",
            "गुरुगम ज्ञान का सार पहचानकर उसने हर संशय मिटा दिया,",
            "और प्रेम से भीतर निहारकर उसने समता का शांत सुख पा लिया!",
        ],
        "en": [
            "Whoever tasted the true savor of saintly company, says Saami,",
            "Peeled the mind back from clinging and pointed it inward;",
            "Recognizing the Guru's essence, he erased all doubt—",
            "Gazing deep in love, he discovered the quiet bliss of even poise!",
        ],
        "poetic_hi": (
            "जिसे रस आ गया सामी, साधु-संग के द्वार,\n"
            "मोह से मन मोड़ उसने, जोड़ा भीतर यार;\n"
            "गुरुगम सार पहचान सब संसो दिया मिटाय—\n"
            "प्रेम से निहार उसने, समता-सुख लिया पाय!"
        ),
        "poetic_en": (
            "Once savor wakes inside you beside good saints, says Saami,\n"
            "You peel the mind off clinging and turn the gaze in free.\n"
            "Knowing the Guru's core, every doubt runs dry—\n"
            "Looking deep in love, calm balance greets your eye."
        ),
        "explanation_hi": "मन की दिशा बाहर से भीतर मुड़ते ही गुरुगम सार प्रकट होता है और समता का स्थायी सुख मिलता है।",
        "explanation_en": "Just pivot attention from outside bait back indoors—the Guru's essence dissolves doubt into poise.",
    },
    {
        "uid": "saami_satsang_alif_078",
        "sloka_num": 78,
        "orig_sloka_num": 78,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 48,
        "pdf_page": 268,
        "variants_note": "clean high-res scan on san_0570.pdf p.268",
        "lines_dev": [
            "जंहिंखे रसु आयो, सामी साध संगति जो,",
            "तंहिं परुची लधो पेछरो, निहो निहायो,",
            "सुतह समायो, साखीअ सार सरूप में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, sāmī sādha saṁgati jo,",
            "taṁhiṁ parucī ladho pecharo, niho nihāyo,",
            "sutaha samāyo, sākhīa sāra sarūpa meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सच्ची साधु-संगति का रस आ गया,",
            "उसने संतुष्ट होकर भीतर प्रेम से झाँककर असली मूल-निशान खोज लिया,",
            "और वह अपने आप ही साक्षी और सार-स्वरूप में समा गया!",
        ],
        "en": [
            "Whoever tasted the genuine savor of saintly company, says Saami,",
            "Contented, looked warmly within and found the final root-clue;",
            "Merging effortlessly into the Witness, the Essence of pure Being!",
        ],
        "poetic_hi": (
            "जिसे रस मिल गया सामी, साधु-संगति साथ,\n"
            "परुच प्रेम से झाँक उसने, पकड़ा मूल-अंत का हाथ;\n"
            "सहज ही फिर वह—\n"
            "साक्षी सार-सरूप में, लीन हुआ दिन-रात!"
        ),
        "poetic_en": (
            "Once savor touches you inside the saints' calm space,\n"
            "Content, you peek with love and spot the origin's trace.\n"
            "Effortlessly melting—\n"
            "Into Witness and pure Being, says Saami, full of grace."
        ),
        "explanation_hi": "प्रेम भरी एक शांत नज़र भीतर के मूल को पकड़कर जीव को साक्षी-स्वरूप में सहज लीन कर देती है।",
        "explanation_en": "One calm look guided by love finds the root clue and dissolves you into Witness.",
    },
    {
        "uid": "saami_satsang_alif_079",
        "sloka_num": 79,
        "orig_sloka_num": 79,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 49,
        "pdf_page": 269,
        "variants_note": "apparatus: 'दर घर (गिया, गर)'",
        "lines_dev": [
            "जंहिंखे रसु आयो, सामी साध संगति जो,",
            "सो घरु दरु सभु छॾी करे, सुख में समायो,",
            "सतिगुरू जो सायो, सदा जाणे सिर ते।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, sāmī sādha saṁgati jo,",
            "so gharu daru sabhu chaɗī kare, sukha meṁ samāyo,",
            "satigurū jo sāyo, sadā jāṇe sira te.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे साधु-संगति का रस आ गया,",
            "उसने घर-द्वार की सारी आसक्ति छोड़कर सहज सुख में विश्राम पा लिया,",
            "वह सदा अपने सिर के ऊपर सद्गुरु की कृपा-छाया अनुभव करता है!",
        ],
        "en": [
            "Whoever tasted the nectar of saintly company, says Saami,",
            "Released clinging to house and gate and rested deep in peace;",
            "Always feeling the true Guru's sheltering shade right overhead!",
        ],
        "poetic_hi": (
            "जिसे रस आ गया सामी, साधु-संगति के पास,\n"
            "घर-दर की ममता छोड़, पाया सुख-आवास;\n"
            "सदा सिर के ऊपर—\n"
            "सद्गुरु का साया जानकर, रहा निडर-उल्लास!"
        ),
        "poetic_en": (
            "Catch one deep sip beside true saints, says Saami, light and clear,\n"
            "House-clinging falls away and peace unfolds right here.\n"
            "Always overhead—\n"
            "The true Guru's cool shadow guards each step you tread."
        ),
        "explanation_hi": "जिसके सिर पर सद्गुरु की छाया का भरोसा हो, वह घर-द्वार की चिंताओं से ऊपर उठकर शांत हो जाता है।",
        "explanation_en": "Knowing the Guru's shade stays overhead takes the panic out of holding onto house and property.",
    },
    {
        "uid": "saami_satsang_alif_080",
        "sloka_num": 80,
        "orig_sloka_num": 80,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 49,
        "pdf_page": 269,
        "variants_note": "fn.1 खसु = कखु कानो (single straw/stalk)",
        "lines_dev": [
            "जंहिंखे रसु आयो, सामी साध संगति जो,",
            "मिटी तंहिंजे मन मूं, कोट जनम जी कसु,",
            "निरमल नाराइण जो, ॿुधी ओली जसु,",
            "खावंद बाझों खसु, ख़ाली ॾिसे कोनको।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, sāmī sādha saṁgati jo,",
            "miṭī taṁhiṁje mana mūṁ, koṭa janama jī kasu,",
            "niramala nārāiṇa jo, ḇudhī olī jasu,",
            "khāvaṁda bājhoṁ khasu, khālī ɗise konako.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे साधु-संगति का रस आ गया,",
            "उसके मन से करोड़ों जन्मों की जमी हुई मैल मिट गई,",
            "निर्मल नारायण का पावन यश सुनते ही,",
            "उसे मालिक के बिना एक सूखा तिनका भी ख़ाली नहीं दिखाई देता!",
        ],
        "en": [
            "Whoever tasted the savor of saintly company, says Saami,",
            "Watched ten million lifetimes' crust vanish from his mind;",
            "Hearing the bright praise of spotless Narayana—",
            "He sees not even a single dry stalk empty of the Master!",
        ],
        "poetic_hi": (
            "जिसे रस आ गया सामी, साधु-संग के द्वार,\n"
            "मिट गई मन से कोट जनम की, ज़ंग-मैल का भार;\n"
            "निर्मल नाराइण का जब सुना पावन जस—\n"
            "मालिक बिन तिनका एक भी, ख़ाली न दिखे बस!"
        ),
        "poetic_en": (
            "Once savor wakes inside the saints' bright hall, says Saami,\n"
            "Ten million lives of crust wash cleanly out for free.\n"
            "Hearing spotless Narayana's bright praise fill the day—\n"
            "Not one dry blade of straw stands bare of Him, they say."
        ),
        "explanation_hi": "जन्मों का मैल धुलते ही पूरा संसार भर जाता है—एक सूखा तिनका भी ईश्वर से ख़ाली नहीं दिखता।",
        "explanation_en": "Scrub ancestral rust clean away and even a single dry straw hums with the Master's presence.",
    },
    {
        "uid": "saami_satsang_alif_081",
        "sloka_num": 81,
        "orig_sloka_num": 81,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 49,
        "pdf_page": 269,
        "variants_note": "fn.2 सरवसु = सभु कुझ (everything); apparatus: 'सरस (को)', 'गावनि (गर, गिया)'",
        "lines_dev": [
            "जंहिंखे रसु आयो, सामी साध संगति जो,",
            "सो पिए पियालो प्रिम जो, ॾेई सभु सरवसु,",
            "गुरुगम कढी जीअ मूं, कोड़ी कलिपित कसु,",
            "गाइनि तंहिंजो जसु, वेद पुराण मिली करे।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe rasu āyo, sāmī sādha saṁgati jo,",
            "so pie piyālo prima jo, ɗeī sabhu saravasu,",
            "gurugama kaḍhī jīa mūṁ, koṛī kalipita kasu,",
            "gāini taṁhiṁjo jasu, veda purāṇa milī kare.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे साधु-संगति का सच्चा रस आ गया,",
            "वह अपना सब कुछ न्योछावर कर प्रेम का प्याला पी लेता है,",
            "गुरुगम से हृदय की झूठी कल्पना और ज़ंग खुरचकर बाहर निकाल देता है—",
            "और स्वयं वेद और पुराण मिलकर उसका यशगान करते हैं!",
        ],
        "en": [
            "Whoever tasted the nectar of saintly company, says Saami,",
            "Offers up everything he owns to drink love's brimming cup;",
            "Scraping imagined rust clean out by the Guru's insight—",
            "Vedas and Puranas join together just to sing his praise!",
        ],
        "poetic_hi": (
            "जिसे रस मिल गया सामी, साधु-संग के द्वार,\n"
            "सब कुछ दे के पी लिया, प्रेम-पियाला यार;\n"
            "गुरुगम से मन की खुरच निकाली, कलिपित ज़ंग तमाम—\n"
            "वेद-पुराण मिल गावें उसका, उज्ज्वल नाम-सलाम!"
        ),
        "poetic_en": (
            "Catch savor once beside good saints, says Saami, bold and true—\n"
            "Hand over everything you own to drink love's cup straight through.\n"
            "Scraping imagined rust clean off by the Guru's quiet lamp—\n"
            "Vedas and Puranas gather to sing praise inside his camp."
        ),
        "explanation_hi": "जब साधक सब कुछ अर्पित कर प्रेम का प्याला पीता है, तब शास्त्र भी उसके जीवन की गवाही बन जाते हैं।",
        "explanation_en": "Give everything for one real cup of love and even the ancient books applaud from the sidelines.",
    },
    {
        "uid": "saami_satsang_alif_082",
        "sloka_num": 82,
        "orig_sloka_num": 82,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 50,
        "pdf_page": 270,
        "variants_note": "clean high-res scan on san_0570.pdf p.270",
        "lines_dev": [
            "जंहिंखे रंगु लॻो, सामी साध संगति जो,",
            "अथी तंहिंजी घर मूं, अविद्या पूठु पॻो,",
            "कियाईं साफ़ु समुझ सां, पिछो अऊं अॻो,",
            "विकटी दूरि दॻो, सुतह मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe raṁgu lag̱o, sāmī sādha saṁgati jo,",
            "athī taṁhiṁjī ghara mūṁ, avidyā pūṭhu pag̱o,",
            "kiyāīṁ sāfu samujha sāṁ, picho aūṁ ag̱o,",
            "vikaṭī dūri dag̱o, sutaha miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सच्ची साधु-संगति का रंग लग गया,",
            "उसके घर से अविद्या का पीछा ही छूट गया और उसकी कमर टूट गई,",
            "विवेक से उसने अपना भूत और भविष्य दोनों साफ़-स्वच्छ कर लिए,",
            "कठिन उलझनों से दूर होकर वह अपने आप ही शुद्ध स्वरूप से मिल गया!",
        ],
        "en": [
            "Whoever caught the bright dye of saintly company, says Saami,",
            "Watched ignorance's backbone snap cleanly inside his home;",
            "Scrubbing both past and future crystal clear through wisdom—",
            "Stepping clear of crooked snares, he met pure Being effortlessly!",
        ],
        "poetic_hi": (
            "जिसे रंग लग गया सामी, साधु-संगति का लाल,\n"
            "घर से उसके टूटा झट, अविद्या का जंजाल;\n"
            "बुधि से साफ़ किए उसने, आगे-पीछे के दाग़—\n"
            "कठिन डगर से हट सहज ही, मिला सरूप बेदाग़!"
        ),
        "poetic_en": (
            "Dip once inside the saints' deep dye, says Saami, bold and clear,\n"
            "Ignorance's crooked back snaps right in your house here.\n"
            "Scouring past and future spotless through pure clarity—\n"
            "Free of snares, you step straight home to Being effortlessly."
        ),
        "explanation_hi": "सत्संग के पक्के रंग के आगे अविद्या की कमर टूट जाती है और भूत-भविष्य दोनों के हिसाब साफ़ हो जाते हैं।",
        "explanation_en": "Real company snaps ignorance's spine indoors, washing yesterday's regret and tomorrow's dread clean.",
    },
    {
        "uid": "saami_satsang_alif_083",
        "sloka_num": 83,
        "orig_sloka_num": 83,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 50,
        "pdf_page": 270,
        "variants_note": "fn.1 पंज कठी = दरी/पांजि (conquering five foes); apparatus: 'ता भी (गर)', 'त ब (को)'",
        "lines_dev": [
            "जंहिंखे ॻाल्हि वणी, सामी साध संगति जी,",
            "सो चढ़ियो अनीत अच ते, वठी इश्क़ अणी,",
            "असतुति निंदा लोक जी, वेठो सभ कणी,",
            "तोड़ी पंज कठी, त भी राजा राओल देस जो।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe g̱ālhi vaṇī, sāmī sādha saṁgati jī,",
            "so caṛhiyo anīta aca te, vaṭhī iśqa aṇī,",
            "asatuti niṁdā loka jī, veṭho sabha kaṇī,",
            "toṛī paṁja kaṭhī, ta bhī rājā rāola desa jo.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे साधु-संगति की बात हृदय में भा गई,",
            "वह प्रेम की धार थामकर अखंड की ऊँची चोटी पर चढ़ गया,",
            "संसार की स्तुति और निंदा—दोनों का कचरा झाड़कर शांत बैठ गया,",
            "पाँचों विकारों को तोड़-बाँधकर भी वह अपने ही देश का स्वतंत्र सम्राट् बना रहता है!",
        ],
        "en": [
            "Whoever truly relished the saints' clear word, says Saami,",
            "Grasped love's sharp blade and climbed the Undivided peak;",
            "Brushing aside both praise and slander from the crowd—",
            "Tying down all five foes, he rules as sovereign king of his own realm!",
        ],
        "poetic_hi": (
            "साधु-संग की बात सामी, जिसे मन भीतर भा गई,\n"
            "प्रेम-अणी ले अखंड की, ऊँची चोटी पे छा गई;\n"
            "स्तुति-निंदा लोक की झाड़, रहा शांत-अडोल—\n"
            "पाँचों विकार तोड़-बाँधकर, राजा रहा राओल!"
        ),
        "poetic_en": (
            "Let saintly speech ring sweet inside your chest, says Saami,\n"
            "Ride love's sharp edge straight up the Undivided crest free.\n"
            "Brushing public praise and blame like lint off your coat—\n"
            "All five rebels tied, you reign as sovereign king afloat."
        ),
        "explanation_hi": "निंदा-प्रशंसा से पार होकर जो पाँच विकारों को बाँध लेता है, वह बिना राज-गद्दी के भी सच्चा सम्राट् है।",
        "explanation_en": "Past gossip and applause, subduing the five inner rebels crowns you king of your own country.",
    },
    {
        "uid": "saami_satsang_alif_084",
        "sloka_num": 84,
        "orig_sloka_num": 84,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 50,
        "pdf_page": 270,
        "variants_note": "fn.2 झुॻी = झोपड़ी (hut); fn.3 झलमल = झिम झिम (sparkling); apparatus: 'जनहीं (गिया, गर)', 'कनि (गिया, गर)'",
        "lines_dev": [
            "जिनहीं ॾिनी दिल, सामी साध संगति खे,",
            "सो परुची ॾिसी पूरबी, झुॻी में झलमल,",
            "चढ़ी रंग महल, मौजां करे ममत री।",
        ],
        "lines_roman": [
            "jinahīṁ ɗinī dila, sāmī sādha saṁgati khe,",
            "so parucī ɗisī pūrabī, jhug̱ī meṁ jhalamala,",
            "caṛhī raṁga mahala, maujāṁ kare mamata rī.",
        ],
        "hi": [
            "सामी कहते हैं, जिन्होंने अपना दिल साधु-संगति को सौंप दिया,",
            "वे संतुष्ट होकर अपनी छोटी-सी झोपड़ी में ही आदि प्रकाश की झिलमिलाहट देखते हैं,",
            "और भीतर के रंग-महल में चढ़कर ममता-रहित हो आनंद की मौजें लूटते हैं!",
        ],
        "en": [
            "Those who handed their hearts to saintly company, says Saami,",
            "Content, behold the ancient radiance sparkling right inside their hut;",
            "Climbing into the inner painted palace, they revel free of clinging!",
        ],
        "poetic_hi": (
            "जिन्होंने दिल दे दिया सामी, साधु-संग के द्वार,\n"
            "परुच देखा झोपड़ी में ही, आदि-तेज उजियार;\n"
            "भीतर के रंग-महल चढ़—\n"
            "ममता बिन मौज उड़ाएँ, खुल गए सभी किवाड़!"
        ),
        "poetic_en": (
            "Hand your heart wholeheartedly to saintly company,\n"
            "Content, watch ancient sparkles gleam inside your hut for free.\n"
            "Climbing up the painted palace—\n"
            "Reveling past clinging, says Saami, calm and free."
        ),
        "explanation_hi": "राज-महल के लिए ईंट-पत्थर नहीं चाहिए; दिल साफ़ हो तो अपनी छोटी झोपड़ी में ही रंग-महल झिलमिला उठता है।",
        "explanation_en": "No marble palace required—hand over your heart and watch the Rang-Mahal sparkle right inside a mud hut.",
    },
]
