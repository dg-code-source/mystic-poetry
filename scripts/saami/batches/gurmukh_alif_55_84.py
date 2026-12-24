#!/usr/bin/env python3
"""Batch 5.7c: Gurmukh (Alif) #55-84 (san_0570.pdf pp.343-352, book pp.123-132).

27 crystal-clear slokas (#75 p.349 and #82-83 p.352 are partially faded and
cleanly deferred for Phase 6.1 witness check). Highlights: Anal Haq (#55), Raga
Ramkali (#65), ledger settled while alive (#68-70), eight watches guard (#79),
and unbroken inner lamp (#84).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_alif_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 123,
        "pdf_page": 343,
        "variants_note": "clean high-res scan on san_0570.pdf p.343; footnotes explain maykhano, masjid, Ana al-Haqq",
        "lines_dev": [
            "समुझियो जंहिं सबकु, सफा सलूक जो,",
            "मिटियो तंहिंजी मन मूं, सामी वञी सभु शकु,",
            "मयहाली मसिजद में, जाणे कोन फ़रकु,",
            "बोली अना-अल-हक़ु, मिली महद जननि सां।",
        ],
        "lines_roman": [
            "samujhiyo jaṁhiṁ sabaku, safā salūka jo,",
            "miṭiyo taṁhiṁjī mana mūṁ, sāmī vañī sabhu śaku,",
            "mayahālī masijada meṁ, jāṇe kona faraqu,",
            "bolī anā-ala-haqu, milī mahada janani sāṁ.",
        ],
        "hi": [
            "जिसने निर्मल साधु-आचरण और इस श्लोक का सच्चा पाठ समझ लिया,",
            "सामी कहते हैं, उसके मन से हर प्रकार का शक हमेशा के लिए मिट गया;",
            "अब उसे मदिरालय (प्रेम-शाला) और मस्जिद के बीच कोई अंतर नहीं दिखता—",
            "वह 'अना-अल-हक़' (मैं ही सत्य-ब्रह्म हूँ) पुकारकर महान संतों में जा मिलता है!",
        ],
        "en": [
            "Whoever truly grasped the clean lesson of this path,",
            "Watched every last shred of doubt leave the mind, says Saami;",
            "Seeing zero split anymore between tavern and mosque—",
            "He cries 'Ana al-Haqq!' (I am Truth) and stands beside the great sages!",
        ],
        "poetic_hi": (
            "सच्चे आचरण का सबक़, समझ लिया जिसने,\n"
            "मिट गया सब शक मन से, सामी जिया अपने;\n"
            "मयख़ाने और मस्जिद में, देखे न तनिक फ़र्क़—\n"
            "'अना-अल-हक़' बोल मिला, महापुरुषों के अर्क़!"
        ),
        "poetic_en": (
            "Whoever actually reads the spotless lesson on this page,\n"
            "Watches every stubborn doubt quit howling in its cage.\n"
            "Zero fence divides the tavern from the quiet mosque—\n"
            "Shouting 'I am Truth!' he walks among the sages' host."
        ),
        "explanation_hi": "सामी अद्वैत वेदांत और सूफ़ी परंपरा को जोड़ते हैं: शक मिटने पर मंदिर-मस्जिद-मदिरालय सब एक सत्य हैं।",
        "explanation_en": "Saami bridges Vedanta and Sufism: once doubt ends, tavern and mosque vanish into Mansur's Truth.",
    },
    {
        "uid": "saami_gurmukh_alif_056",
        "sloka_num": 56,
        "orig_sloka_num": 56,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 123,
        "pdf_page": 343,
        "variants_note": "clean high-res scan on san_0570.pdf p.343; footnote 5 glosses marm=bhed",
        "lines_dev": [
            "समुझियो जन मरमु, सामी सुपिरिनि जो,",
            "मिटियो तिन जी मन मूं, परालो भरमु,",
            "जपु तपु धियानु धरमु, तिन सहजी सभोई कियो।",
        ],
        "lines_roman": [
            "samujhiyo jana maramu, sāmī supirini jo,",
            "miṭiyo tina jī mana mūṁ, parālo bharamu,",
            "japu tapu dhiyānu dharamu, tina sahajī sabhoī kiyo.",
        ],
        "hi": [
            "सामी कहते हैं, जिन जनों ने प्रियतम के असली मर्म को पहचान लिया,",
            "उनके मन से सदियों पुराना भ्रम अपने आप मिट गया,",
            "और जप, तप, ध्यान तथा धर्म—मानो सब कुछ सहज ही एक साथ पूरा हो गया!",
        ],
        "en": [
            "Those who understood the Beloved's real secret, says Saami,",
            "Felt age-old illusion wash cleanly from their minds—",
            "Accomplishing chant, penance, meditation, and dharma effortlessly in one stroke!",
        ],
        "poetic_hi": (
            "प्रीतम का मर्म बूझ लिया, सामी जिन जनों ने,\n"
            "मिट गया पुराना भ्रम, निर्मल उन मनों में;\n"
            "जप-तप और ध्यान-धर्म, सब सहज ही सधे—\n"
            "बिना कठिन दौड़-धूप के, भवसागर से बचे!"
        ),
        "poetic_en": (
            "Once someone catches the Beloved's secret bright and plain,\n"
            "Ancient illusion simply peels right off the busy brain.\n"
            "Chants, penance, focus, and right duty happen all at once—\n"
            "Done effortlessly, says Saami, no anxious scramble left."
        ),
        "explanation_hi": "प्रियतम का एक मर्म समझते ही सारे जप-तप-ध्यान सहज ही पूर्ण फल दे देते हैं।",
        "explanation_en": "Knowing the Beloved's secret quietly fulfills every chant, fast, and duty at once.",
    },
    {
        "uid": "saami_gurmukh_alif_057",
        "sloka_num": 57,
        "orig_sloka_num": 57,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 123,
        "pdf_page": 343,
        "variants_note": "clean high-res scan on san_0570.pdf p.343; footnotes gloss rahsi=sik, poi=potindar",
        "lines_dev": [
            "समुझी सभोई, संतनि बलु बाणीअ चई,",
            "पएं गल गुरुअ जी, रहसीअ सां रोई,",
            "कढी पांहिंजे जीअ मूं, दुबधा सभ धोई,",
            "त पल बिना पोई, लहें दरु दोस्तनि जो।",
        ],
        "lines_roman": [
            "samujhī sabhoī, saṁtani balu bāṇīa caī,",
            "paeṁ gala gurua jī, rahasīa sāṁ roī,",
            "kaḍhī pāṁhiṁje jīa mūṁ, dubadhā sabha dhoī,",
            "t pala binā poī, laheṁ daru dostani jo.",
        ],
        "hi": [
            "वाणी कहती है, संतों की दी हुई सीख का बल भली-भाँति समझ लो,",
            "सच्ची तड़प के साथ रोते-पुकारते गुरु के गले लग जाओ;",
            "अपने हृदय से सारी दुविधा बाहर निकालकर धो डालो—",
            "तो बिना एक पल की देर के तुम्हें प्रियतम मित्र का द्वार मिल जाएगा!",
        ],
        "en": [
            "Take in the full strength of what the saints have spoken,",
            "Fall upon the Guru's neck weeping with sincere longing;",
            "Wash every drop of doubt completely out of your chest—",
            "And without a blink's delay you reach the Friend's open door!",
        ],
        "poetic_hi": (
            "संत-वाणी का बल बूझो, कहती बाणी आज,\n"
            "सिक से रो गुरु-गल लगो, छोड़ जगत का लाज;\n"
            "दिल की दुविधा धो डालो, मिटे द्वैत की मार—\n"
            "पल की देर बिना पाओ, प्यारे दोस्त का द्वार!"
        ),
        "poetic_en": (
            "Grasp the full power of what noble saints have said,\n"
            "Drop pride and weep across the Guru's shoulder unafraid.\n"
            "Scrub every double-minded worry neatly out the heart—\n"
            "No breath of wait remains before the Friend's gates swing apart."
        ),
        "explanation_hi": "सच्ची व्याकुलता से गुरु-शरण लेने और दुविधा धोते ही एक पल में मिलन संभव हो जाता है।",
        "explanation_en": "Sincere surrender and washed-clean doubt open the Beloved's door without delay.",
    },
    {
        "uid": "saami_gurmukh_alif_058",
        "sloka_num": 58,
        "orig_sloka_num": 58,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 124,
        "pdf_page": 344,
        "variants_note": "clean high-res scan on san_0570.pdf p.344; footnotes gloss surjha=samjho, urjha=munjha, kibaru=wadai",
        "lines_dev": [
            "सुरझा सी चइनि, जन कढी अरजह अंदर मूं,",
            "उलटाई इंद्रिनि खे, सबर मंझि रहनि,",
            "कंहिं सां कण जेत्रो, कीन किबरु रखनि,",
            "सामी सदा ॾिसनि, संमुखु पांहिंजे सुपिरिनि।",
        ],
        "lines_roman": [
            "surajhā sī caini, jana kaḍhī arajaha aṁdara mūṁ,",
            "ulaṭāī iṁdrini khe, sabara maṁjhi rahani,",
            "kaṁhiṁ sāṁ kaṇa jetro, kīna kibaru rakhani,",
            "sāmī sadā ɗisani, saṁmukhu pāṁhiṁje supirini.",
        ],
        "hi": [
            "उन्हें सुलझा हुआ और सच्चा समझो, जिन्होंने भीतर से उलझनें निकाल दी हैं,",
            "वे इंद्रियों का रुख अंदर मोड़कर धीरज और संतोष में रहते हैं;",
            "किसी के प्रति भी राई के दाने जितना अभिमान नहीं रखते—",
            "और, सामी कहते हैं, सदा अपने प्रियतम को ठीक सामने निहारते हैं!",
        ],
        "en": [
            "Call them truly untangled who swept knots cleanly out of the heart—",
            "Turning the senses inward to dwell calm in patience;",
            "Holding not even a tiny speck of pride toward anyone—",
            "They behold their Beloved straight ahead forever, says Saami!",
        ],
        "poetic_hi": (
            "सुलझे जन वे ही हैं, जो उलझन दें निकाल,\n"
            "इंद्री पलट सबर में, रहें सदा ख़ुशहाल;\n"
            "कण-भर भी न अहं रखें, किसी के आगे आज—\n"
            "सामी सम्मुख प्रिय देखें, अटल प्रेम का राज!"
        ),
        "poetic_en": (
            "Call only those untangled who pulled knots out by the root,\n"
            "Turning wild senses back indoors where patient calm bears fruit.\n"
            "Zero grain of arrogance toward any neighbor's face—\n"
            "They watch the Beloved right ahead, says Saami, full of grace."
        ),
        "explanation_hi": "सुलझे साधक की पहचान है—इंद्रिय-संयम, राई-भर भी अभिमान न होना और हर पल प्रभु का सन्निध्य।",
        "explanation_en": "Real clarity shows as quiet senses, zero grain of pride, and steady presence of the Friend.",
    },
    {
        "uid": "saami_gurmukh_alif_059",
        "sloka_num": 59,
        "orig_sloka_num": 59,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 124,
        "pdf_page": 344,
        "variants_note": "clean high-res scan on san_0570.pdf p.344; footnote notes absent in Giyani/Korimal",
        "lines_dev": [
            "सतिगुर पुरखु दयालु, लधो जंहिं लोड़ी करे,",
            "सो सामी सहिजी थियो, नज़र मंझि निहालु,",
            "परुची ॾिनाइनि पांहिंजो, अलिप रूपु रसालु,",
            "कटी कलिपत कालु, सुम्हियो सुखपति सेज ते।",
        ],
        "lines_roman": [
            "satigura purakhu dayālu, ladho jaṁhiṁ loṛī kare,",
            "so sāmī sahijī thiyo, nazara maṁjhi nihālu,",
            "parucī ɗināini pāṁhiṁjo, alipa rūpu rasālu,",
            "kaṭī kalipata kālu, sumhiyo sukhapati seja te.",
        ],
        "hi": [
            "जिसने खोज-तलाश करके दयालु सद्गुरु-पुरुष को पा लिया,",
            "सामी कहते हैं, वह सहज ही उनकी एक कृपा-दृष्टि में धन्य हो गया;",
            "गुरु ने प्रसन्न होकर उसे अपना निर्लेप और रसमय रूप दिखा दिया—",
            "और कल्पना का काल काटकर वह आनंद-स्वामी की सेज पर सुख से सो गया!",
        ],
        "en": [
            "Whoever searched and found a merciful true Guru,",
            "Grew completely blessed in a single easy glance, says Saami;",
            "Pleased, He revealed His own unstained, radiant beauty—",
            "Slicing illusion's death-fear away to sleep on the Lord of Joy's bed!",
        ],
        "poetic_hi": (
            "दयालु सद्गुरु खोज लिया, जिसने पावन आज,\n"
            "एक नज़र में सामी हुआ, निहाल और सरताज;\n"
            "अलिप रसमय रूप दिखा, मिटाया कल्पित काल—\n"
            "सुखपति-सेज विश्राम करे, निश्चिंत सदा ख़ुशहाल!"
        ),
        "poetic_en": (
            "Search until you catch the smile of a merciful true guide—\n"
            "One easy glance, says Saami, satisfies deep inside.\n"
            "Gladly He reveals His stainless beauty to your head—\n"
            "Cutting phantom death clean off to rest on joy's own bed."
        ),
        "explanation_hi": "दयालु सद्गुरु की एक कृपा-नज़र कल्पना का काल काटकर आनंद की शांत सेज पर सुला देती है।",
        "explanation_en": "One glance from a kind Guru dissolves imagined dread into peaceful repose.",
    },
    {
        "uid": "saami_gurmukh_alif_060",
        "sloka_num": 60,
        "orig_sloka_num": 60,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 124,
        "pdf_page": 344,
        "variants_note": "clean high-res scan on san_0570.pdf p.344; footnote 6 glosses pero=nishan",
        "lines_dev": [
            "सतिगुर समुझायो, सा समुझ ॾिनी सभ का तनिनि,",
            "जंहिंखे आतम पद जो, पेरो हथ आयो,",
            "सो साधु गुझो न रहे, छपियो छपायो,",
            "सामी समायो, साखी पांहिंजो पाण थियो।",
        ],
        "lines_roman": [
            "satigura samujhāyo, sā samujha ɗinī sabha kā tanini,",
            "jaṁhiṁkhe ātama pada jo, pero hatha āyo,",
            "so sādhu gujho n rahe, chapiyo chapāyo,",
            "sāmī samāyo, sākhī pāṁhiṁjo pāṇa thiyo.",
        ],
        "hi": [
            "सद्गुरु ने उसे समझाया और हर तरह की सच्ची सूझ प्रदान की—",
            "कि जिसके हाथ में आत्म-पद का पक्का सुराग आ गया,",
            "वह साधु छिपाने की लाख कोशिश करने पर भी छिप नहीं सकता,",
            "सामी कहते हैं, वह उसी में समाकर स्वयं अपना साक्षी बन जाता है!",
        ],
        "en": [
            "The true Guru taught him and handed over every clear insight;",
            "Once the trail of the Self's state lands squarely in your palm,",
            "That saint cannot stay hidden no matter how hard he hides—",
            "Merging fully, he becomes his very own Witness, says Saami!",
        ],
        "poetic_hi": (
            "सद्गुरु ने समझा दिया, दे कर सुबुद्धि सार,\n"
            "आतम-पद का चिह्न मिला, खुला भीतर द्वार;\n"
            "वह साधु छुपाए न छुपे, लाख करे उपाय—\n"
            "सामी स्वयं साखी बने, सहज ही रहा समाय!"
        ),
        "poetic_en": (
            "Once a Guru hands you clear sense of every inward sign,\n"
            "And the Self's bright footprint lands directly where you shine,\n"
            "That saint can't stay tucked out of view no matter where he flies—\n"
            "He becomes his own calm Witness, says Saami, before all eyes."
        ),
        "explanation_hi": "आत्म-बोध पाने वाला साधु लाख छिपने पर भी अपनी निर्मल शांति से दूर से पहचान लिया जाता है।",
        "explanation_en": "Realized peace shines quietly through any disguise, becoming its own clear Witness.",
    },
    {
        "uid": "saami_gurmukh_alif_061",
        "sloka_num": 61,
        "orig_sloka_num": 61,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 125,
        "pdf_page": 345,
        "variants_note": "clean high-res scan on san_0570.pdf p.345; footnotes gloss jugati=dhang, mukati=mukti",
        "lines_dev": [
            "सतिगुर हिक जुगति, सोधी ॾसी सिख खे,",
            "सो सहजी सिख सनउ थियो, कढी ममता मति,",
            "चीटीअ अऊं कुंजर में, साखी ॾिसी सति,",
            "सदा नित मुकति, सामी जाणे पाण खे।",
        ],
        "lines_roman": [
            "satigura hika jugati, sodhī ɗasī sikha khe,",
            "so sahajī sikha sanau thiyo, kaḍhī mamatā mati,",
            "cīṭīa aūṁ kuṁjara meṁ, sākhī ɗisī sati,",
            "sadā nita mukati, sāmī jāṇe pāṇa khe.",
        ],
        "hi": [
            "सद्गुरु ने शिष्य को एक सटीक और सीधी युक्ति परखकर बता दी,",
            "जिससे ममता की बुद्धि निकालकर वह शिष्य सहज ही सीधा और निर्मल हो गया;",
            "अब वह चींटी और हाथी दोनों में उसी एक सत्य साक्षी को देखता है,",
            "और, सामी कहते हैं, अपने आपको सदा के लिए मुक्त जानता है!",
        ],
        "en": [
            "The true Guru tested and showed his student one crisp knack,",
            "So the disciple dropped clinging and straightened out effortlessly;",
            "Seeing one True Witness inside both ant and elephant—",
            "He knows himself forever free right now, says Saami!",
        ],
        "poetic_hi": (
            "सद्गुरु ने बताई एक, सच्ची युक्ति आज,\n"
            "ममता मिटा सीधा हुआ, सँवरा शिष्य का काज;\n"
            "चींटी और हाथी में देखे, साखी एक समान—\n"
            "सामी सदा मुक्त खुद को, जाने वह सुजान!"
        ),
        "poetic_en": (
            "One crisp secret from the Guru sets a wandering student straight,\n"
            "Dropping clinging cleanly without having long to wait.\n"
            "Seeing one true Witness inside ant and elephant—\n"
            "He knows himself released right now, says Saami, permanent."
        ),
        "explanation_hi": "गुरु की एक सच्ची युक्ति से ममता छूटते ही इसी क्षण मुक्ति और समदृष्टि प्रत्यक्ष हो जाती है।",
        "explanation_en": "One crisp pointer frees a student immediately into equal Witness-sight and lasting liberty.",
    },
    {
        "uid": "saami_gurmukh_alif_062",
        "sloka_num": 62,
        "orig_sloka_num": 62,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 125,
        "pdf_page": 345,
        "variants_note": "clean high-res scan on san_0570.pdf p.345; footnote 3 glosses hazuri=pesh achanu",
        "lines_dev": [
            "संत रची सूरी, बारी बावन बाहरी,",
            "तिन्ह ते को गुरमुखु चढ़े, हठ रे हज़ूरी,",
            "जंहिं दरसु ॾिनो दोस जो, नेणनि सां नूरी,",
            "हीअ परोली पूरी, सामी सली सो सतिगुरु।",
        ],
        "lines_roman": [
            "saṁta racī sūrī, bārī bāvana bāharī,",
            "tinha te ko guramukhu caṛhe, haṭha re hazūrī,",
            "jaṁhiṁ darasu ɗino dosa jo, neṇani sāṁ nūrī,",
            "hīa parolī pūrī, sāmī salī so satiguru.",
        ],
        "hi": [
            "संतों ने बाहरी द्वारों से परे एक ऊँचा निर्भय शिखर रच रखा है,",
            "कोई गुरमुख ही हठ छोड़कर विनय से उस उपस्थिति में चढ़ पाता है;",
            "जिसने ज्योतिर्मय आँखों से प्रियतम मित्र का दर्शन करा दिया—",
            "सामी कहते हैं, वही सच्चा सद्गुरु इस पूरी पहेली का मर्म खोल देता है!",
        ],
        "en": [
            "Saints built a high lookout far outside worldly doors,",
            "Where only a rare Gurmukh climbs without stubbornness into Presence;",
            "Who reveals the Friend's face through luminous eyes—",
            "That true Guru unlocks this whole riddle cleanly, says Saami!",
        ],
        "poetic_hi": (
            "बाहरी द्वार से दूर रखी, संतों ने ऊँची आस,\n"
            "बिन हठ गुरमुख चढ़ गया, सामी प्रिय के पास;\n"
            "नूरानी नैनों से दिखाया, प्यारे दोस्त का रूप—\n"
            "पूरी पहेली सद्गुरु ने, सुलझाई अनूप!"
        ),
        "poetic_en": (
            "Outside worldly doorways stands the saints' brave lookout tower,\n"
            "Climbed only when a Gurmukh drops stiff will inside that hour.\n"
            "Luminous eyes show the Beloved standing clear and near—\n"
            "That true Guru cracks the riddle wide, says Saami, crystal clear."
        ),
        "explanation_hi": "हठ छोड़कर ही गुरु की कृपा से इस जीवन की सबसे बड़ी पहेली खुलती है और ज्योतिर्मय दर्शन होता है।",
        "explanation_en": "Dropping stubbornness lets a radiant Guru unlock the entire riddle of existence.",
    },
    {
        "uid": "saami_gurmukh_alif_063",
        "sloka_num": 63,
        "orig_sloka_num": 63,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 125,
        "pdf_page": 345,
        "variants_note": "clean high-res scan on san_0570.pdf p.345; footnote 4 glosses akhanditu=abhang",
        "lines_dev": [
            "संतनि जो परतापु, विरलो को गुरमुखु लखे,",
            "मिटियो जंहिंजी मन मूं, सामी चए पुंन पापु,",
            "जाण वञाई पांहिंजी, जपे अखंडितु जापु,",
            "लंघे वरु सरापु, चढ़ियो अलिप अच ते।",
        ],
        "lines_roman": [
            "saṁtani jo paratāpu, viralo ko guramukhu lakhe,",
            "miṭiyo jaṁhiṁjī mana mūṁ, sāmī cae puṁna pāpu,",
            "jāṇa vañāī pāṁhiṁjī, jape akhaṁḍitu jāpu,",
            "laṁghe varu sarāpu, caṛhiyo alipa aca te.",
        ],
        "hi": [
            "संतों के तेज और प्रताप को कोई विरला गुरमुख ही पहचान पाता है,",
            "सामी कहते हैं, जिसके मन से पुण्य और पाप दोनों का द्वंद्व मिट गया;",
            "अपनी छोटी अक्ल गँवाकर वह अखंड अजपा जाप में लीन रहता है—",
            "और वरदान व शाप दोनों को लाँघकर निर्लेप ऊँचे शिखर पर चढ़ जाता है!",
        ],
        "en": [
            "Only a rare Gurmukh recognizes the quiet radiance of saints—",
            "One whose mind cleared past both virtue and sin alike, says Saami;",
            "Dropping self-cleverness to hum one unbroken inner chant—",
            "Past both blessing and curse, he stands high on the stainless peak!",
        ],
        "poetic_hi": (
            "संतों का प्रताप लखे, विरला गुरमुख कोई,\n"
            "पाप-पुण्य मन से मिटा, सामी द्वंद्व न होई;\n"
            "चतुराई भुलाकर जपे, अखंडित अजपा जाप—\n"
            "निर्लेप शिखर चढ़ गया, लाँघा वर-सराप!"
        ),
        "poetic_en": (
            "Rare is the eye that measures out a saint's plain dignity,\n"
            "Wiping both good-mark and bad-mark clean of memory.\n"
            "Dropping smartness for an inner chant that never breaks—\n"
            "Past both blessing and curse, says Saami, stainless heights he takes."
        ),
        "explanation_hi": "पाप-पुण्य और वर-शाप के द्वंद्व से ऊपर उठना ही संतों का सच्चा प्रताप और अखंड जाप है।",
        "explanation_en": "Rising above both sin/merit and curse/blessing marks unbroken chant and saintly strength.",
    },
    {
        "uid": "saami_gurmukh_alif_064",
        "sloka_num": 64,
        "orig_sloka_num": 64,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 126,
        "pdf_page": 346,
        "variants_note": "clean high-res scan on san_0570.pdf p.346; footnote 1 glosses qiswa=janjal",
        "lines_dev": [
            "संतनि जो रस्तो, निरमलु नियारो सभ कों,",
            "विरलो को गुरमुखु चढ़े, सामी रंगि रतो,",
            "कढियो जंहिं क़िसवा, अविद्या जो अंदर मूं।",
        ],
        "lines_roman": [
            "saṁtani jo rasto, niramalu niyāro sabha koṁ,",
            "viralo ko guramukhu caṛhe, sāmī raṁgi rato,",
            "kaḍhiyo jaṁhiṁ qisavā, avidiyā jo aṁdara mūṁ.",
        ],
        "hi": [
            "संतों का मार्ग सबसे निर्मल, स्वच्छ और अनोखा है,",
            "सामी कहते हैं, प्रेम-रंग में रँगा कोई विरला गुरमुख ही इस पर चढ़ पाता है—",
            "जिसने अपने भीतर से अविद्या का सारा उलझा हुआ जंजाल निकाल फेंका!",
        ],
        "en": [
            "The saints' road stands cleaner and brighter than every other lane;",
            "Only a rare Gurmukh dyed in love climbs up it, says Saami—",
            "One who swept ignorance's knotty tangle straight out of his chest!",
        ],
        "poetic_hi": (
            "संतों का रस्ता सबसे, निर्मल और निराल,\n"
            "सामी रंग में रँग चढ़ा, गुरमुख अचल विशाल;\n"
            "भीतर से बाहर किया, अविद्या का जंजाल—\n"
            "स्वच्छ पंथ पर चल पड़ा, निश्चल और निहाल!"
        ),
        "poetic_en": (
            "The lane of saints stays cleaner than every crowded street,\n"
            "Climbed by one dyed Gurmukh, says Saami, calm and fleet—\n"
            "Who swept ignorance's thick cobwebs completely out indoors,\n"
            "Walking free where spotless breeze forever gently pours."
        ),
        "explanation_hi": "संतों की राह सबसे अलग और निर्मल है—इस पर वही चढ़ता है जो अविद्या का जंजाल बाहर रख आए।",
        "explanation_en": "The saints' clean lane opens only to those willing to drop ignorance's tangle indoors.",
    },
    {
        "uid": "saami_gurmukh_alif_065",
        "sloka_num": 65,
        "orig_sloka_num": 65,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 126,
        "pdf_page": 346,
        "variants_note": "clean high-res scan on san_0570.pdf p.346; footnotes gloss amali=khumar, Ramkali=raga",
        "lines_dev": [
            "संतनि साणु मिली, गुरमुखि सारु सही कियो,",
            "सामी रहे समाधि में, सदाईं अमली,",
            "गावे राम कली, चेतन चिद आकाश में।",
        ],
        "lines_roman": [
            "saṁtani sāṇu milī, guramukhi sāru sahī kiyo,",
            "sāmī rahe samādhi meṁ, sadāīṁ amalī,",
            "gāve rāma kalī, cetana cida ākāśa meṁ.",
        ],
        "hi": [
            "संतों के संग मिलकर गुरमुख ने जीवन के सच्चे सार को ठीक से समझ लिया,",
            "सामी कहते हैं, वह सदा प्रेम की शांत मस्ती में गहरी समाधि लगाए रहता है,",
            "और शुद्ध चेतना के अनंत आकाश में मधुर 'रामकली' राग गाता रहता है!",
        ],
        "en": [
            "Meeting the saints, the Gurmukh nailed down the genuine essence,",
            "Dwelling forever quietly steeped in deep stillness, says Saami—",
            "Singing morning Raga Ramkali inside the bright sky of pure Consciousness!",
        ],
        "poetic_hi": (
            "संतों संग मिल गुरमुख ने, बूझा सच्चा सार,\n"
            "सदा समाधि-खुमारी में, सामी रहे उदार;\n"
            "गाए पावन रामकली, चेतन चिदाकाश—\n"
            "अनहद स्वर गूँजे सदा, मिटे काल की प्यास!"
        ),
        "poetic_en": (
            "Beside good saints the Gurmukh locked the core completely fast,\n"
            "Steeped forever in serene absorption that will last.\n"
            "Humming sweet morning Ramkali inside Awareness's sky—\n"
            "No outside instrument needed, says Saami, calm and high."
        ),
        "explanation_hi": "सच्ची समाधि का अर्थ है—भीतर के चिदाकाश में निरंतर प्रभात-राग रामकली जैसा जाग्रत आनंद।",
        "explanation_en": "True absorption sings like dawn-raga Ramkali right inside the open sky of Consciousness.",
    },
    {
        "uid": "saami_gurmukh_alif_066",
        "sloka_num": 66,
        "orig_sloka_num": 66,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 126,
        "pdf_page": 346,
        "variants_note": "clean high-res scan on san_0570.pdf p.346",
        "lines_dev": [
            "दया मंझि दयालु, अथे दया मंझि दयाल जी,",
            "समुझी ॾिसु सामी चए, तूं कढी ख़ाम ख़ियालु,",
            "दया री दोसनि जी, अथे बी सभ कलिपत कालु,",
            "नज़र मंझि निहालु, गुरमुख तेथड़ा केतिरा।",
        ],
        "lines_roman": [
            "dayā maṁjhi dayālu, athe dayā maṁjhi dayāla jī,",
            "samujhī ɗisu sāmī cae, tūṁ kaḍhī khāma khiyālu,",
            "dayā rī dosani jī, athe bī sabha kalipata kālu,",
            "nazara maṁjhi nihālu, guramukha tethaṛā ketirā.",
        ],
        "hi": [
            "दयालु प्रभु की दया स्वयं दया के भीतर ही रची-बसी है,",
            "सामी कहते हैं, कच्चे ख़याल निकालकर ज़रा समझदारी से देख तो सही—",
            "प्रियतम की दया के बिना बाक़ी सब उपाय कल्पना का काल भर हैं;",
            "उनकी एक कृपा-दृष्टि से कितने ही गुरमुख धन्य और निहाल हो गए!",
        ],
        "en": [
            "The Merciful Himself abides right inside mercy's heart;",
            "Clear out raw guesswork and take a sober look, says Saami—",
            "Without the Beloved's grace, everything else is just phantom doom,",
            "While countless Gurmukhs blossomed blessed beneath one kind glance!",
        ],
        "poetic_hi": (
            "दया बीच दयाल बसे, दया की गहरी रीत,\n"
            "कच्चे ख़याल निकाल देख, सामी सच्ची प्रीत;\n"
            "बिन प्रियतम की दया के, सब कल्पित जंजाल—\n"
            "एक नज़र में कितने ही, गुरमुख हुए निहाल!"
        ),
        "poetic_en": (
            "The Merciful dwells wrapped inside pure mercy through and through;\n"
            "Throw out half-baked thinking and behold what stands as true.\n"
            "Without the Beloved's grace, each scheme is hollow doom—\n"
            "Yet countless Gurmukhs, says Saami, broke out in blessed bloom."
        ),
        "explanation_hi": "सारी साधना के ऊपर प्रभु की दया है—बिना कृपा सब अटकलें हैं, कृपा से एक नज़र काफी है।",
        "explanation_en": "Grace anchors every path: without it all plans are hollow; one kind glance fulfills all.",
    },
    {
        "uid": "saami_gurmukh_alif_067",
        "sloka_num": 67,
        "orig_sloka_num": 67,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 127,
        "pdf_page": 347,
        "variants_note": "clean high-res scan on san_0570.pdf p.347",
        "lines_dev": [
            "परुची गुर पतो, ॾिनो पदु अवाच जो,",
            "जुड़ी पांहिंजे पाण सां, सामी रंगि रतो,",
            "अजबु अण चीतो, ॻाल्हि न करे गुझ जी।",
        ],
        "lines_roman": [
            "parucī gura pato, ɗino padu avāca jo,",
            "juṛī pāṁhiṁje pāṇa sāṁ, sāmī raṁgi rato,",
            "ajabu aṇa cīto, g̱ālhi n kare gujha jī.",
        ],
        "hi": [
            "सद्गुरु ने प्रसन्न होकर अनिर्वचनीय परम पद का सीधा पता दे दिया,",
            "सामी कहते हैं, अपने आप से जुड़कर वह प्रेम-रंग में सराबोर हो गया—",
            "ऐसा अद्भुत और अकल्पनीय अनुभव है कि वह किसी से उस रहस्य का बखान नहीं करता!",
        ],
        "en": [
            "Pleased, the Guru handed out the address of the wordless state;",
            "Joining his own true Self, he soaked deep in Love's dye, says Saami—",
            "An unthinkable wonder so bright he keeps its secret unspoken!",
        ],
        "poetic_hi": (
            "गुर ने ख़ुश हो दे दिया, पद अवाच का ठौर,\n"
            "निज पाण से जुड़ सामी, रँगा प्रेम के दौर;\n"
            "अद्भुत और अकल्प वह, कही न जाए बात—\n"
            "मौन रहकर संभाले, अनमोल वह सौग़ात!"
        ),
        "poetic_en": (
            "Pleased, the Guru slipped a note pointing past all words;\n"
            "Joined to himself and dyed bright red, unbothered by the herds.\n"
            "A marvel past imagining too rich to tell aloud—\n"
            "He guards the silent treasure, says Saami, calm past crowd."
        ),
        "explanation_hi": "वाच से परे के पद का अद्भुत अनुभव वाणी में नहीं बल्कि शांत मौन में ही सुरक्षित रहता है।",
        "explanation_en": "That unthinkable, wordless arrival asks quiet reverence rather than loud telling.",
    },
    {
        "uid": "saami_gurmukh_alif_068",
        "sloka_num": 68,
        "orig_sloka_num": 68,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 127,
        "pdf_page": 347,
        "variants_note": "clean high-res scan on san_0570.pdf p.347",
        "lines_dev": [
            "परुची जंहिं पातो, गुरगम मुंहु मढ़ीअ में,",
            "सामी सुपिरिनि खे, तंहिं सहजी सुञातो,",
            "वारी कतु खातो, जीअंदी विन्यो जम सां।",
        ],
        "lines_roman": [
            "parucī jaṁhiṁ pāto, guragama muṁhu maṛhīa meṁ,",
            "sāmī supirini khe, taṁhiṁ sahajī suñāto,",
            "vārī katu khāto, jīaṁdī vinyo jama sāṁ.",
        ],
        "hi": [
            "जिसने प्रसन्न मन से गुरु-गम पाकर संत-कुटिया की ओर अपना मुख मोड़ा,",
            "सामी कहते हैं, उसने सहज ही अपने प्रियतम को पहचान लिया—",
            "और जीते-जी ही अपना कर्म-लेखा चुकाकर वह यमराज के सामने निर्भय जा खड़ा हुआ!",
        ],
        "en": [
            "Whoever gladly stepped toward the Guru's hermitage and learned the way,",
            "Recognized his Beloved effortlessly, says Saami—",
            "Settling his entire ledger clean while breathing, fearless before Death!",
        ],
        "poetic_hi": (
            "गुरगम पाकर ख़ुशी से, कुटिया ओर मुड़ा,\n"
            "सामी सहज ही प्रियतम, अपने आप मिला;\n"
            "लेखा चुका के जीते-जी, निश्चिंत हुआ तमाम—\n"
            "जम के आगे निडर चले, मिटा सब काम!"
        ),
        "poetic_en": (
            "Face the humble hermitage gladly to learn the clue,\n"
            "And recognize the Beloved with ease, says Saami, true.\n"
            "Closing your ledger right on time while breath still fills your chest—\n"
            "You walk straight past King Death himself, calm and unoppressed."
        ),
        "explanation_hi": "गुरु की कुटिया से मिला आत्मज्ञान जीते-जी कर्मों का खाता बंद कर मृत्यु-भय मिटा देता है।",
        "explanation_en": "Insight from the Guru settles life's ledger early and removes all dread of Death.",
    },
    {
        "uid": "saami_gurmukh_alif_069",
        "sloka_num": 69,
        "orig_sloka_num": 69,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 127,
        "pdf_page": 347,
        "variants_note": "clean high-res scan on san_0570.pdf p.347",
        "lines_dev": [
            "परुची जंहिं पातो, गुरगम मुंहु मढ़ीअ में,",
            "सामी तंहिं सरूप खे, सुतह सुञातो,",
            "जाॻी वारियाइनि जम जो, जीअंदी कतु खातो,",
            "वाती ना वातो, वरती पियो विचार सां।",
        ],
        "lines_roman": [
            "parucī jaṁhiṁ pāto, guragama muṁhu maṛhīa meṁ,",
            "sāmī taṁhiṁ sarūpa khe, sutaha suñāto,",
            "jāg̱ī vāriyāini jama jo, jīaṁdī katu khāto,",
            "vātī nā vāto, varatī piyo vicāra sāṁ.",
        ],
        "hi": [
            "जिसने संतुष्ट होकर गुरु-गम की कुटिया की ओर मुख मोड़ा,",
            "सामी कहते हैं, उसने स्वयं सहज ही अपने वास्तविक स्वरूप को पहचान लिया;",
            "जागकर जीते-जी ही यमराज का खाता बंद कर दिया—",
            "और अब मुँह से व्यर्थ बोल-चाल छोड़ विवेक के साथ व्यवहार करता है!",
        ],
        "en": [
            "Whoever happily turned his face toward the Guru's hut,",
            "Effortlessly knew his own genuine Being, says Saami;",
            "Waking to close Death's ledger right while still alive—",
            "Dropping empty lip-talk, he acts with clear reflection!",
        ],
        "poetic_hi": (
            "गुरगम कुटिया ओर मुड़ा, जो रख सच्चा भाव,\n"
            "सामी निज सरूप बूझा, छूटा भटकन-चाव;\n"
            "जाग के जीते-जी मिटाया, जम का लेखा-भार—\n"
            "बकवास छोड़ अब चलता है, पावन लिए विचार!"
        ),
        "poetic_en": (
            "Turn warmly toward the Guru's hut and know yourself complete,\n"
            "Waking to close Yama's account before your footsteps meet.\n"
            "No loud bragging clutters up the gentle life you steer—\n"
            "Moving through plain errands, says Saami, thoughtful and clear."
        ),
        "explanation_hi": "आत्मबोध का सादा प्रमाण है: मृत्यु से पहले मुक्ति और वाणी-संयम के साथ विवेकपूर्ण आचरण।",
        "explanation_en": "Knowing oneself frees one from Death early and swaps loud boasting for calm conduct.",
    },
    {
        "uid": "saami_gurmukh_alif_070",
        "sloka_num": 70,
        "orig_sloka_num": 70,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 128,
        "pdf_page": 348,
        "variants_note": "clean high-res scan on san_0570.pdf p.348",
        "lines_dev": [
            "परुची जंहिं पातो, गुरमुखि गिआनु मढ़ीअ में,",
            "तंहिं सामी सुपिरिनि खे, सुतह सुञातो,",
            "वारी कतु खातो, जीअंदी विन्यो जम सां।",
        ],
        "lines_roman": [
            "parucī jaṁhiṁ pāto, guramukhi giyānu maṛhīa meṁ,",
            "taṁhiṁ sāmī supirini khe, sutaha suñāto,",
            "vārī katu khāto, jīaṁdī vinyo jama sāṁ.",
        ],
        "hi": [
            "जिसने प्रसन्न भाव से संत-कुटिया में आकर गुरु-मुख ज्ञान प्राप्त किया,",
            "सामी कहते हैं, उसने सहज ही अपने प्रियतम को भीतर पहचान लिया,",
            "और जीते-जी अपना सारा हिसाब चुकाकर मृत्यु का भय पार कर लिया!",
        ],
        "en": [
            "Whoever happily received Gurmukh wisdom inside the quiet hut,",
            "Effortlessly knew the Beloved right inside, says Saami—",
            "Balancing the account while alive to walk straight past Yama!",
        ],
        "poetic_hi": (
            "कुटिया आ ख़ुशी से लिया, गुरमुख ज्ञान अमोल,\n"
            "सामी सहज ही प्रिय मिला, खुले हृदय के पोल;\n"
            "लेखा पूरा कर जीते-जी, निडर खड़ा हो जाए—\n"
            "जम का डर भी पास नहीं, सहज मुक्त कहलाए!"
        ),
        "poetic_en": (
            "Collect Gurmukh insight gladly in the humble room of peace,\n"
            "And spot the Friend directly till your searching worries cease.\n"
            "Settling karma's ledger clean while breath is warm and bright—\n"
            "You walk straight past King Yama, says Saami, calm in light."
        ),
        "explanation_hi": "#68–70 की तिकड़ी एक ही संदेश पक्का करती है: जीते-जी गुरु-ज्ञान से मुक्ति ही वास्तविक जीवन है।",
        "explanation_en": "This tight trio underlines one promise: Guru-wisdom settles accounts before death arrives.",
    },
    {
        "uid": "saami_gurmukh_alif_071",
        "sloka_num": 71,
        "orig_sloka_num": 71,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 128,
        "pdf_page": 348,
        "variants_note": "clean high-res scan on san_0570.pdf p.348; footnotes gloss palalu=trash, nihal=prasann",
        "lines_dev": [
            "परुची जंहिं पलालु, गुरमुखि कढियो घर मूं,",
            "तंहिंखे लॻे कीनकी, सामी कलिपत कालु,",
            "जाणे जाणु कढी करे, सभु ख़ावंद जो ख़ियालु,",
            "सदाईं निहालु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "parucī jaṁhiṁ palālu, guramukhi kaḍhiyo ghara mūṁ,",
            "taṁhiṁkhe lag̱e kīnakī, sāmī kalipata kālu,",
            "jāṇe jāṇu kaḍhī kare, sabhu khāvaṁda jo khiyālu,",
            "sadāīṁ nihālu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "जिस गुरमुख ने संतुष्ट होकर अपने मन-घर से सारा कूड़ा-कचरा बाहर झाड़ दिया,",
            "सामी कहते हैं, उसे कल्पना का काल फिर कभी नहीं छू सकता;",
            "अपनी छोटी अक्ल हटाकर वह सब कुछ स्वामी का ही खेल-ख़याल जानता है—",
            "और सदा प्रसन्न होकर अपने सहज हाल में रहता है!",
        ],
        "en": [
            "Once a glad Gurmukh sweeps all rubbish cleanly out of his house,",
            "Phantom death can never lay a finger on him, says Saami;",
            "Tossing self-cleverness aside, he sees every act as the Master's care—",
            "Forever cheerful and content inside his own plain state!",
        ],
        "poetic_hi": (
            "गुरमुख ने घर-भीतर से, कचरा दिया निकाल,\n"
            "सामी उसे न छू सके, कल्पित भरम-काल;\n"
            "अपनी अक्ल हटा माने, सब मालिक का ध्यान—\n"
            "सदा निहाल अपने हाल, रहे अटल सुजान!"
        ),
        "poetic_en": (
            "Sweep every heap of dusty junk straight out the inner floor,\n"
            "And phantom death forgets your address, says Saami, evermore.\n"
            "Dropping know-it-all pride to trust the Master's steady plan—\n"
            "Forever light and smiling wide, you stay a happy soul."
        ),
        "explanation_hi": "मन-घर की सफाई कर सब कुछ स्वामी पर छोड़ देना ही सदा प्रसन्न रहने का सरल उपाय है।",
        "explanation_en": "Sweeping junk indoors and trusting the Master keeps one cheerily immune to phantom dread.",
    },
    {
        "uid": "saami_gurmukh_alif_072",
        "sloka_num": 72,
        "orig_sloka_num": 72,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 128,
        "pdf_page": 348,
        "variants_note": "clean high-res scan on san_0570.pdf p.348; footnotes gloss wirudhu=oppose, judhu=battle",
        "lines_dev": [
            "जंहिंखे पेई सुध, गुरगम इश्क़ अभेद जी,",
            "सामी तंहिंजी सीर में, बुधी विई बुध,",
            "कंहिं सां करे कीनकी, वाती अऊं विरुधु,",
            "जोड़ी विन्यो जुधु, संमुखु सुपिरिनि सां।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe peī sudha, guragama ishqa abheda jī,",
            "sāmī taṁhiṁjī sīra meṁ, budhī viī budha,",
            "kaṁhiṁ sāṁ kare kīnakī, vātī aūṁ virudhu,",
            "joṛī vinyo judhu, saṁmukhu supirini sāṁ.",
        ],
        "hi": [
            "जिसको गुरु-गम से अद्वैत इश्क़ की सच्ची सूझ लग गई,",
            "सामी कहते हैं, उस प्रेम की गहरी धारा में उसकी कोरी बुद्धि डूब गई;",
            "अब वह किसी के साथ भी तकरार या विरोध की बात नहीं करता—",
            "और सब झगड़े समाप्त कर सीधे प्रियतम के सम्मुख जा जुड़ा है!",
        ],
        "en": [
            "Whoever caught wind of the Guru's undivided love,",
            "Watched bookish intellect sink deep in that midstream, says Saami;",
            "He picks zero quarrels or feuds with anyone around—",
            "Ending the long battle to stand face to face with the Beloved!",
        ],
        "poetic_hi": (
            "गुरगम अद्वैत इश्क़ की, जिसे पड़ गई सुध,\n"
            "उस गहरी धारा में डूबी, सामी कोरी बुध;\n"
            "किसी से न करे बहस-विरोध, छोड़े सब तकरार—\n"
            "युद्ध समाप्त हो मिल गया, प्यारे प्रिय का द्वार!"
        ),
        "poetic_en": (
            "Once news of undivided love drops cleanly from the guide,\n"
            "Dry intellect simply sinks beneath that rushing tide.\n"
            "No loud debate, no grumpy feud survives on tongue or ear—\n"
            "All fighting ends, says Saami, face to face with the Beloved dear."
        ),
        "explanation_hi": "अद्वैत प्रेम की धारा में तर्क-बुद्धि डूब जाती है, तब विरोध शांत होकर सीधा मिलन होता है।",
        "explanation_en": "Undivided love drowns nitpicking logic and ends every quarrel in direct presence.",
    },
    {
        "uid": "saami_gurmukh_alif_073",
        "sloka_num": 73,
        "orig_sloka_num": 73,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 129,
        "pdf_page": 349,
        "variants_note": "clean high-res scan on san_0570.pdf p.349; footnote 1 glosses niranjan=paramatma",
        "lines_dev": [
            "गुरगम जंहिं समुझी, नित निरंजन देवा जी,",
            "तंहिं कों रही कानका, सामी ॻाल्हि गुझी,",
            "कियाइनि हथ कंजी, अलिप देस अगम जी।",
        ],
        "lines_roman": [
            "guragama jaṁhiṁ samujhī, nita niraṁjana devā jī,",
            "taṁhiṁ koṁ rahī kānakā, sāmī g̱ālhi gujhī,",
            "kiyāini hatha kaṁjī, alipa desa agama jī.",
        ],
        "hi": [
            "जिसने गुरु-गम से उस नित्य निरंजन देव को समझ लिया,",
            "सामी कहते हैं, उसके आगे अब कोई भी बात छिपी या गुप्त नहीं रही—",
            "मानो उसके हाथ में उस निर्लेप और अगम देश की सच्ची कुंजी आ गई!",
        ],
        "en": [
            "Whoever understood the eternal, spotless Lord through the Guru,",
            "Found not a single secret left locked away, says Saami—",
            "Holding right in hand the master key to the boundless stainless Land!",
        ],
        "poetic_hi": (
            "नित्य निरंजन देव की, गुरगम बूझी बात,\n"
            "कोई रहस्य न छुप सका, मिटी अँधेरी रात;\n"
            "हाथ लगी अब कुंजी सामी, अलिप अगम के देश—\n"
            "सब दरवाज़े खुल गए, सहज अचल संदेश!"
        ),
        "poetic_en": (
            "Catch the eternal Spotless One through steady Guru-sense,\n"
            "And not a single hidden gate stays locked behind a fence.\n"
            "The key to that unstained expanse sits squarely in your palm—\n"
            "Walk straight indoors, says Saami, utterly clear and calm."
        ),
        "explanation_hi": "निरंजन की समझ मिलते ही कोई रहस्य बंद नहीं रहता—अगम देश की कुंजी स्वयं हाथ में आ जाती है।",
        "explanation_en": "Knowing the spotless One leaves no vault shut; the key to the boundless Land sits in hand.",
    },
    {
        "uid": "saami_gurmukh_alif_074",
        "sloka_num": 74,
        "orig_sloka_num": 74,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 129,
        "pdf_page": 349,
        "variants_note": "clean high-res scan on san_0570.pdf p.349",
        "lines_dev": [
            "जंहिं समुझायो, गुरगम पांहिंजे मन खे,",
            "सूनु तंहिं जो पाणहीं, अलिथी ठहर आयो,",
            "सामी समायो, जगत ॾिनाइनि जोति में।",
        ],
        "lines_roman": [
            "jaṁhiṁ samujhāyo, guragama pāṁhiṁje mana khe,",
            "sūnu taṁhiṁ jo pāṇahīṁ, alithī ṭhahara āyo,",
            "sāmī samāyo, jagata ɗināini joti meṁ.",
        ],
        "hi": [
            "जिसने गुरु-गम के विवेक से अपने ही मन को ठीक तरह समझा लिया,",
            "उसका भटकाव अपने आप ही निर्लेप स्थिर ठहराव पर आ पहुँचा—",
            "और, सामी कहते हैं, वह जगत के पार दिव्य ज्योति में समा गया!",
        ],
        "en": [
            "Whoever patiently taught his own mind through Guru-wisdom,",
            "Saw empty wandering land naturally on unstained ground—",
            "Merging straight into the radiant Light beyond the world, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम से समझा दिया, जिसने अपना मन,\n"
            "भटकन आप ही ठहर गई, निर्मल हुआ जीवन;\n"
            "सामी सहज समा गया, जगत-पार उस जोति—\n"
            "जहाँ न अंधेरा पास है, न कोई मलिन मोती!"
        ),
        "poetic_en": (
            "Talk your own wild mind down gently using Guru-light,\n"
            "And drifting halts by itself upon unstained height.\n"
            "Past passing towns and markets, says Saami, calm and free—\n"
            "It folds inside the single Lamp shining eternally."
        ),
        "explanation_hi": "किसी और को नहीं, अपने ही मन को गुरु-गम समझा लेने से शांत ज्योति में सहज विलय हो जाता है।",
        "explanation_en": "Teaching one's own mind through Guru-sense settles restlessness naturally into Light.",
    },
    {
        "uid": "saami_gurmukh_alif_076",
        "sloka_num": 76,
        "orig_sloka_num": 76,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 130,
        "pdf_page": 350,
        "variants_note": "clean high-res scan on san_0570.pdf p.350; #75 p.349 faded, deferred; footnote 1 glosses tangi=chinta",
        "lines_dev": [
            "जंहिंजी प्रीति लॻी, अंतर मुखि गुर गियाति सां,",
            "कढी तंहिं अंदर मूं, सामी सभ तंगी,",
            "अलिप जोति जॻी, ॾिनाइनि घट घट में।",
        ],
        "lines_roman": [
            "jaṁhiṁjī prīti lag̱ī, aṁtara mukhi gura giyāti sāṁ,",
            "kaḍhī taṁhiṁ aṁdara mūṁ, sāmī sabha taṁgī,",
            "alipa joti jag̱ī, ɗināini ghaṭa ghaṭa meṁ.",
        ],
        "hi": [
            "जिसकी प्रीति अंतर्मुखी गुरु-ज्ञान से जुड़ गई,",
            "सामी कहते हैं, उसने अपने भीतर से सारी चिंता और संकीर्णता निकाल फेंकी—",
            "और हर घट के भीतर वही निर्लेप ज्योति जगमगाती हुई दिख पड़ी!",
        ],
        "en": [
            "Whoever fell in love with inward Guru-wisdom,",
            "Tossed every anxious tightness out of the chest, says Saami—",
            "Spotting one spotless Lamp blazing inside every living heart!",
        ],
        "poetic_hi": (
            "अंतर्मुखी गुरु-ज्ञान से, जिसे लग गई प्रीत,\n"
            "सामी चिंता निकल गई, बदली भीतर रीत;\n"
            "जगमग निर्लेप जोति जगी, घट-घट के दरबार—\n"
            "मिट गया सारा अँधेरा, हुआ सहज प्रकाश!"
        ),
        "poetic_en": (
            "Once someone loves the inward path the Guru lights indoors,\n"
            "Each tight knot empties straight out across the heart's floors.\n"
            "One stainless Lamp ignites inside each body, high and low—\n"
            "Every room, says Saami, wears that exact steady glow."
        ),
        "explanation_hi": "अंतर्मुखी प्रेम से भीतर की तंगी निकलते ही हर प्राणी में एक ही ज्योति दिखने लगती है।",
        "explanation_en": "Inward devotion clears tight worry until one spotless Lamp glows in every heart.",
    },
    {
        "uid": "saami_gurmukh_alif_077",
        "sloka_num": 77,
        "orig_sloka_num": 77,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 130,
        "pdf_page": 350,
        "variants_note": "clean high-res scan on san_0570.pdf p.350; footnote 1 glosses chatan=sakhtiyan",
        "lines_dev": [
            "तोड़े लख लॻनि, चाणां हरुफ़ हिसाब जूं,",
            "गुरमुख ग्राहक गुण जा, पलक न पासो कनि,",
            "पलो जाणे पांहिंजो, संमुखु सदा रहनि,",
            "सामी समुझियो जन, पको पेरु पिरिनि जो।",
        ],
        "lines_roman": [
            "toṛe lakha lag̱ani, cāṇāṁ harufa hisāba jūṁ,",
            "guramukha grāhaka guṇa jā, palaka n pāso kani,",
            "palo jāṇe pāṁhiṁjo, saṁmukhu sadā rahani,",
            "sāmī samujhiyo jana, pako peru pirini jo.",
        ],
        "hi": [
            "चाहे लाखों हिसाब-किताब की कठोर चोटें ही क्यों न पड़ें,",
            "सच्चे गुरमुख गुणों के पारखी ग्राहक होते हैं—वे पल भर भी मुँह नहीं मोड़ते;",
            "अपने वास्तविक पल्ले को पहचानकर वे सदा प्रभु के सम्मुख अडिग रहते हैं,",
            "और, सामी कहते हैं, प्रियतम के पक्के चरण-चिह्न को मजबूती से समझ लेते हैं!",
        ],
        "en": [
            "Though a hundred thousand harsh blows of reckoning land,",
            "Gurmukhs buy real virtue and never flinch for a single blink;",
            "Knowing their true measure, they stand straight facing the Lord—",
            "Tracking the Beloved's firm footprints with certainty, says Saami!",
        ],
        "poetic_hi": (
            "चाहे लाख थपेड़े पड़ें, हिसाब-किताब की धार,\n"
            "गुरमुख ग्राहक गुण के हैं, पल न टलें उस पार;\n"
            "पल्ला अपना जानकर, सम्मुख रहें अटल—\n"
            "सामी पक्के पैर प्रिय के, पहचानें निर्मल!"
        ),
        "poetic_en": (
            "Let a hundred thousand reckonings slap hard across the face,\n"
            "True Gurmukhs shop for goodness and never leave their place.\n"
            "Knowing what belongs inside their hem, facing straight ahead—\n"
            "They read the Beloved's firm footprints, says Saami, clear and stead."
        ),
        "explanation_hi": "कठिन परीक्षाओं के बीच भी गुण-ग्राही गुरमुख अपनी दिशा और प्रियतम के चरण-चिह्न नहीं छोड़ता।",
        "explanation_en": "Even under hard reckoning, the virtue-loving Gurmukh keeps eyes locked on the Friend's trail.",
    },
    {
        "uid": "saami_gurmukh_alif_078",
        "sloka_num": 78,
        "orig_sloka_num": 78,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 130,
        "pdf_page": 350,
        "variants_note": "clean high-res scan on san_0570.pdf p.350; footnote 2 notes variant chinta",
        "lines_dev": [
            "तृष्णा घटाई, सो जगियासी जगत में,",
            "मिली साध संगति सां, मुंहु मढ़ीअ पाई,",
            "गुरगम ॾिसी पाण खे, अविद्या पटु लाही,",
            "ममता मिटाई, सामी रहे सबर में।",
        ],
        "lines_roman": [
            "tṛṣṇā ghaṭāī, so jagiyāsī jagata meṁ,",
            "milī sādha saṁgati sāṁ, muṁhu maṛhīa pāī,",
            "guragama ɗisī pāṇa khe, avidiyā paṭu lāhī,",
            "mamatā miṭāī, sāmī rahe sabara meṁ.",
        ],
        "hi": [
            "संसार में सच्चा जिज्ञासु वही है जो अपनी तृष्णा घटाता जाता है,",
            "साधु-संगति में जुड़कर वह संत-कुटिया की ओर अपना मुख करता है;",
            "गुरु-गम से स्वयं को देखकर अविद्या का परदा उतार देता है—",
            "और ममता मिटाकर, सामी कहते हैं, सदा धीरज और संतोष में रहता है!",
        ],
        "en": [
            "The genuine seeker in this world trims down craving day by day,",
            "Turning toward the saints' humble hut in good company;",
            "Seeing himself via Guru-insight to peel ignorance's veil off—",
            "He erases clinging and abides calm in patience, says Saami!",
        ],
        "poetic_hi": (
            "तृष्णा घटाए जगत में, वही सच्चा जिज्ञासु,\n"
            "साधु-संग मिल कुटिया ओर, रखे विश्वासु;\n"
            "गुरगम से निज को लखा, अविद्या पट हटा—\n"
            "ममता मिटा सामी रहे, सबर-सुख सटा!"
        ),
        "poetic_en": (
            "Trim down greedy wanting and prove your search rings true,\n"
            "Sitting beside humble saints to catch the open view.\n"
            "Peeling off ignorance's cloth by Guru-clarity—\n"
            "Wiping clinging out, says Saami, patient poise stays free."
        ),
        "explanation_hi": "सच्ची जिज्ञासा का पहला व्यावहारिक क़दम तृष्णा घटाना और संतोष में टिकना है।",
        "explanation_en": "Genuine inquiry begins practically: shrink craving, drop clinging, and dwell patient.",
    },
    {
        "uid": "saami_gurmukh_alif_079",
        "sloka_num": 79,
        "orig_sloka_num": 79,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 131,
        "pdf_page": 351,
        "variants_note": "clean high-res scan on san_0570.pdf p.351; footnote 1 glosses walan=josh/boil",
        "lines_dev": [
            "अठ ई पहर पलनि, गुरमुखि पांहिंजे पाण खे,",
            "सामी सम विसाह सां, पंजई दूत दलनि,",
            "अंदर वल वलनि, बाहर वाफ़नि कीनकी।",
        ],
        "lines_roman": [
            "aṭha ī pahara palani, guramukhi pāṁhiṁje pāṇa khe,",
            "sāmī sama visāha sāṁ, paṁjaī dūta dalani,",
            "aṁdara vala valani, bāhara vāfani kīnakī.",
        ],
        "hi": [
            "सच्चे गुरमुख दिन-रात के आठों पहर स्वयं को सँभालकर पालते-रखते हैं,",
            "सामी कहते हैं, समता और विश्वास के साथ वे पाँचों विकार-दूतों को कुचल देते हैं—",
            "उनका प्रेम भीतर ही गुपचुप उबलता-खिलता रहता है, पर वे बाहर कभी डींग नहीं उड़ाते!",
        ],
        "en": [
            "Through all eight watches of day and night, Gurmukhs guard themselves,",
            "Crushing the five rogue foes with balanced trust, says Saami—",
            "Bubbling warmly with quiet love indoors, spilling zero boasts outside!",
        ],
        "poetic_hi": (
            "आठों पहर सँभालते, गुरमुख अपना आप,\n"
            "समता-विश्वास से दलते, पाँचों दूत संताप;\n"
            "भीतर ही उमड़ें लहरें, बाहर मौन अपार—\n"
            "सामी कभी न उफ़नती, दिखावे की बहार!"
        ),
        "poetic_en": (
            "All eight watches round the clock true Gurmukhs tend their ground,\n"
            "Routing all five rebel foes in even trust profound.\n"
            "Deep waves simmer peacefully inside the quiet chest—\n"
            "Zero bragging splashes out, says Saami, unimpressed."
        ),
        "explanation_hi": "आठों पहर सजग साधना भीतर उफ़नती रहती है पर बाहर से दिखावा बिल्कुल नहीं करती।",
        "explanation_en": "Round-the-clock watchfulness simmers softly inside without spilling a single public boast.",
    },
    {
        "uid": "saami_gurmukh_alif_080",
        "sloka_num": 80,
        "orig_sloka_num": 80,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 131,
        "pdf_page": 351,
        "variants_note": "clean high-res scan on san_0570.pdf p.351",
        "lines_dev": [
            "अंतर मुखि आतमी, जोड़े मनु जुगति सां,",
            "हली हठ छॾी करे, भगवंत जी भक्ती,",
            "चीटीअ अऊं कुंजर में, साखी सम जाणी,",
            "मौजां सो माणे, सामी सुपिरिनि सां।",
        ],
        "lines_roman": [
            "aṁtara mukhi ātamī, joṛe manu jugati sāṁ,",
            "halī haṭha chaɗī kare, bhagavaṁta jī bhaktī,",
            "cīṭīa aūṁ kuṁjara meṁ, sākhī sama jāṇī,",
            "maujāṁ so māṇe, sāmī supirini sāṁ.",
        ],
        "hi": [
            "अंतर्मुखी आत्म-साधक उचित युक्ति से अपने मन को जोड़ लेता है,",
            "ज़िद और हठ छोड़कर वह सीधे भगवान की सरल भक्ति के मार्ग पर चलता है;",
            "चींटी और हाथी दोनों में उसी एक साक्षी को समान जानता है—",
            "और, सामी कहते हैं, अपने प्रियतम के साथ सदा आनंद की मौज भोगता है!",
        ],
        "en": [
            "The inward seeker links his mind with gentle, honest knack,",
            "Dropping stubborn forcing to walk straight in simple devotion to God;",
            "Knowing one identical Witness inside both ant and elephant—",
            "He enjoys easy gladness beside the Beloved, says Saami!",
        ],
        "poetic_hi": (
            "अंतर्मुखी आतम-जन, जोड़े मन की डोर,\n"
            "ज़िद और हठ त्याग चले, प्रभु-भक्ति की ओर;\n"
            "चींटी और गजराज में, साखी एक समान—\n"
            "सामी प्रिय संग मौज ले, सहज सुखी सुजान!"
        ),
        "poetic_en": (
            "The inward heart tunes steady mind without a forced grimace,\n"
            "Dropping stubborn grit to walk straight in devotion's grace.\n"
            "Seeing one calm Witness inside ant and elephant—\n"
            "He revels beside the Friend, says Saami, light and content."
        ),
        "explanation_hi": "ज़िद और हठ से नहीं, सरल भक्ति और समदृष्टि से प्रियतम संग सहज आनंद मिलता है।",
        "explanation_en": "Simple devotion without stubborn strain brings easy joy and equal sight.",
    },
    {
        "uid": "saami_gurmukh_alif_081",
        "sloka_num": 81,
        "orig_sloka_num": 81,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 131,
        "pdf_page": 351,
        "variants_note": "clean high-res scan on san_0570.pdf p.351; footnote 3 notes variant ahwal",
        "lines_dev": [
            "इहो करे सवालु, जगियासी जगदीस खे,",
            "ॾिई संगु साधनि जो, कटी कलिपत कालु,",
            "रहे न रातीअ जेत्रो, सामी जगत जंजालु,",
            "बुधी हालु हवालु, परुच करे पांहिंजो।",
        ],
        "lines_roman": [
            "iho kare savālu, jagiyāsī jagadīsa khe,",
            "ɗiī saṁgu sādhani jo, kaṭī kalipata kālu,",
            "rahe n rātīa jetro, sāmī jagata jaṁjālu,",
            "budhī hālu havālu, paruca kare pāṁhiṁjo.",
        ],
        "hi": [
            "सच्चा जिज्ञासु जगदीश्वर से बस यही एक प्रार्थना करता है—",
            "मुझे संतों का संग देकर कल्पना के काल से मुक्त कर दीजिए,",
            "ताकि, सामी कहते हैं, मेरे भीतर राई-रत्ती जितना भी जगत का जंजाल न बचे,",
            "और मेरी दशा सुनकर आप मुझे अपना बनाकर संतुष्ट कर दें!",
        ],
        "en": [
            "The earnest seeker asks the Lord of Worlds just one request:",
            "Grant me saints' company and slice illusion's doom away,",
            "Leaving not even a tiny seed of worldly tangle inside, says Saami—",
            "Hear my true state and claim me peacefully as Your own!",
        ],
        "poetic_hi": (
            "यही सवाल करे जिज्ञासु, जगदीश्वर से आज,\n"
            "साधू-संग दे काट दो, कल्पित काल-मिजाज;\n"
            "रत्ती भर भी न रहे, सामी जग-जंजाल—\n"
            "सुनकर मेरा हाल अब, करो अपना और निहाल!"
        ),
        "poetic_en": (
            "One single prayer the earnest seeker lifts to the Lord of All:\n"
            "Hand me saints' company to cut illusion's dark recall.\n"
            "Leave not a speck of worldly tangle stuck indoors, says Saami—\n"
            "Hear my plain tale and fold me peacefully back home."
        ),
        "explanation_hi": "सच्चे जिज्ञासु की प्रार्थना धन-पद नहीं, बल्कि संत-संग और जंजाल-मुक्त आत्म-शांति होती है।",
        "explanation_en": "An honest seeker prays not for status, only for saints' company and untangled peace.",
    },
    {
        "uid": "saami_gurmukh_alif_084",
        "sloka_num": 84,
        "orig_sloka_num": 84,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 132,
        "pdf_page": 352,
        "variants_note": "clean high-res scan on san_0570.pdf p.352; #82-83 faded, deferred",
        "lines_dev": [
            "कियो जंहिं बरे, गुरगम पंधु अंदर जो,",
            "सामी तंहिंजी घर में, अखंड जोति बरे,",
            "ॾिसी मुंहु महबूब जो, रातियूं ॾींहां ठरे,",
            "मंझिहिं तरि तरे, लहरा न लोड़े तंहिंखे।",
        ],
        "lines_roman": [
            "kiyo jaṁhiṁ bare, guragama paṁdhu aṁdara jo,",
            "sāmī taṁhiṁjī ghara meṁ, akhaṁḍa joti bare,",
            "ɗisī muṁhu mahabūba jo, rātiyūṁ ɗīṁhāṁ ṭhare,",
            "maṁjhihiṁ tari tare, laharā n loṛe taṁhiṁkhe.",
        ],
        "hi": [
            "जिसने गुरु-गम के सहारे भीतर की ओर जाने वाली राह पर यात्रा पूरी की,",
            "सामी कहते हैं, उसके घर के भीतर अखंड ज्योति सदा जलती रहती है;",
            "प्रियतम का मुख देखकर वह रात और दिन परम शीतल रहता है—",
            "और गहराई के बीच ही सहज पार उतर जाता है, कोई लहर उसे बहा नहीं सकती!",
        ],
        "en": [
            "Whoever walked the inward road lighting the Guru's lamp,",
            "Keeps an unbroken flame burning right at home, says Saami;",
            "Gazing on the Beloved's face cools both night and day—",
            "Floating cleanly through the deeps where no wave can sweep him away!",
        ],
        "poetic_hi": (
            "गुरगम पथ भीतर चला, जिसने सामी आज,\n"
            "उसके घर में हर घड़ी, अखंड ज्योति का राज;\n"
            "प्रियतम का मुख देखके, रात-दिन शीतल होय—\n"
            "गहरी धार सहज तरे, लहर डुबाए न कोय!"
        ),
        "poetic_en": (
            "Walk down the inward road lit bright by steady Guru-sense,\n"
            "And one unbroken lamp stays burning clear without suspense.\n"
            "Gazing on the Beloved's face cools both dark and noon—\n"
            "No wave can yank you off the deep, says Saami, calm in tune."
        ),
        "explanation_hi": "भीतर की यात्रा पूरी होते ही अखंड ज्योति जल उठती है और संसार की लहरें साधक को डिगा नहीं पातीं।",
        "explanation_en": "Inside the home lit by an unbroken flame, no outer wave can capsize the traveler.",
    },
]
