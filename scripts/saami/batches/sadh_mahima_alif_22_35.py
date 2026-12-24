#!/usr/bin/env python3
"""Batch 5.6b: Sadh Mahima (Alif) #22-35 (san_0570.pdf pp.228-232, book pp.8-12).

Completes Sadh Mahima (Alif) 35/35! Visually proofed from high-resolution
san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "sadh_mahima"
CHAPTER_UID = "saami_ang_10_sadh_mahima"

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 8,
        "pdf_page": 228,
        "variants_note": "fn.1 वड़े = घुड़ी (entered); apparatus: 'वञी (को)'",
        "lines_dev": [
            "वेद पुराण पढ़े, मैलु न मिटी मन जी,",
            "तप तीरथ साधना करे, ॾिनो गुफ़ा मंझि वड़े,",
            "समुझ री सामी चए, उलटी मैलु चढ़े,",
            "पगी परम घड़ी, मिली महद जननि सां।",
        ],
        "lines_roman": [
            "veda purāṇa paṛhe, mailu na miṭī mana jī,",
            "tapa tīratha sādhanā kare, ɗino gufā maṁjhi vaṛe,",
            "samujha rī sāmī cae, ulaṭī mailu caṛhe,",
            "pagī parama ghaṛī, milī mahada janani sāṁ.",
        ],
        "hi": [
            "वेद और पुराण पढ़ने से भी मन का मैल नहीं मिटा,",
            "तप, तीर्थ और साधना करते हुए गुफा में जा घुसे,",
            "सामी कहते हैं, बिना समझ के तो उलटा अहंकार का मैल और चढ़ता जाता है,",
            "मगर जब महापुरुषों का साथ मिला, तब वह परम पावन घड़ी आ पहुँची!",
        ],
        "en": [
            "Reading Vedas and Puranas never wiped the mind's grime away,",
            "Practicing penance and pilgrimages, he even climbed into a cave;",
            "Without clear understanding, grime only thickens further, says Saami—",
            "Until the supreme hour finally struck in the company of great souls!",
        ],
        "poetic_hi": (
            "वेद-पुराण पढ़ डाले, पर मन की मैल न छूटी,\n"
            "तप-तीरथ कर गुफा जा घुसे, गाँठ न फिर भी टूटी;\n"
            "बिना समझ सामी, उलटा अहं-मैल चढ़ता जाय—\n"
            "मिली परम घड़ी तब, जब संत-संग मिल जाय!"
        ),
        "poetic_en": (
            "He read the Vedas cover-through, yet grime stayed on the glass,\n"
            "He tried austerities and caves, and watched the years still pass.\n"
            "Without clear insight, dirt piles thicker every day, says Saami—\n"
            "The golden hour arrives once true saints step onto your way."
        ),
        "explanation_hi": "बिना विवेक के तप और ग्रंथ-पाठ अहंकार की परत और मोटी करते हैं; सच्चा रूपांतरण संत-संग में ही घटता है।",
        "explanation_en": "Hard penance without insight only feeds spiritual ego; real cleansing happens beside living saints.",
    },
    {
        "uid": "saami_sadh_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 8,
        "pdf_page": 228,
        "variants_note": "fn.2 विमल = निरमल; fn.3 ज़हमत = तकलीफ़; apparatus: 'जन (को)', 'में (को)'",
        "lines_dev": [
            "वेद विमल आहिनि, साधू हिन संसार में,",
            "नाड़ निहारी मन जी, दिब दारूं ॾसिनि,",
            "ज़हमत कोट जनम जी, हिक लहज़े मंझि लाहिनि,",
            "जोड़ी जाॻाइनि, कामिल पांहिंजी कल सां।",
        ],
        "lines_roman": [
            "veda vimala āhini, sādhū hina saṁsāra meṁ,",
            "nāṛa nihārī mana jī, diba dārūṁ ɗasini,",
            "zahamata koṭa janama jī, hika lahaze maṁjhi lāhini,",
            "joṛī jāg̱āini, kāmila pāṁhiṁjī kala sāṁ.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु स्वयं निर्मल वैद्य हैं,",
            "मन की नब्ज़ परखकर वे दिव्य औषधि देते हैं,",
            "करोड़ों जन्मों का कष्ट और रोग वे एक ही पल में उतार देते हैं,",
            "और अपनी पूर्ण कला से साधक को भीतर ही जगाकर जोड़ देते हैं!",
        ],
        "en": [
            "Spotless physicians walk this world in true saints,",
            "Checking the pulse of the mind, they prescribe divine medicine;",
            "In a single moment they lift the torment of ten million births—",
            "And wake you whole, says the poet, with their perfected healing craft!",
        ],
        "poetic_hi": (
            "इस जग में निर्मल वैद्य हैं, सच्चे साधु-संत महान,\n"
            "मन की नाड़ी परख के, दिव्य दवा करें प्रदान;\n"
            "कोट जनम की पीर-तकलीफ़, पलक झपकते धोय—\n"
            "अपनी कामिल कला से, भीतर जोड़ जगा दें सोय!"
        ),
        "poetic_en": (
            "Pure doctors move among us wearing saints' plain grace,\n"
            "Reading the mind's subtle pulse and healing every trace.\n"
            "Torment of ten million births vanishes in a single beat—\n"
            "With perfected craft they wake you whole, serene, and sweet."
        ),
        "explanation_hi": "शरीर के डॉक्टर बहुत हैं, पर मन की नब्ज़ देखकर जन्मों का दुख काटने वाले वैद्य केवल संत हैं।",
        "explanation_en": "Unlike bodily physicians, saints read the pulse of the mind and cure ancestral torment in one sitting.",
    },
    {
        "uid": "saami_sadh_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 8,
        "pdf_page": 228,
        "variants_note": "clean high-res scan on san_0570.pdf p.228",
        "lines_dev": [
            "हिरस हलाक कियो, सामी सभ संसार खे,",
            "काया माया कुल जी, वह में वही वियो,",
            "कोड़िनि में को हिकड़ो, पांहिंजे मंझि पियो,",
            "जंहिंखे संगु थियो, संतनि सापुरसनि जो।",
        ],
        "lines_roman": [
            "hirasa halāka kiyo, sāmī sabha saṁsāra khe,",
            "kāyā māyā kula jī, vaha meṁ vahī viyo,",
            "koṛini meṁ ko hikaṛo, pāṁhiṁje maṁjhi piyo,",
            "jaṁhiṁkhe saṁgu thiyo, saṁtani sāpurasani jo.",
        ],
        "hi": [
            "सामी कहते हैं, लालच और तृष्णा ने सारे संसार को तबाह कर डाला,",
            "हर कोई देह, माया और परिवार के तेज़ बहाव में बह गया,",
            "करोड़ों में कोई एक विरला ही अपने भीतर उतर पाया,",
            "जिसे संतों और महापुरुषों का सच्चा साथ नसीब हुआ!",
        ],
        "en": [
            "Greed has ruined the entire world, says Saami,",
            "Sweeping everyone downstream in body, wealth, and family ties;",
            "Only one rare soul among millions slips safely inside himself—",
            "The one blessed with the company of true, noble saints!",
        ],
        "poetic_hi": (
            "हिरस-लालच ने सामी, सारा जग तबाह किया,\n"
            "काया-माया-कुल के बहाव में, हर कोई बह गया;\n"
            "कोड़िन में कोई एक ही, अपने भीतर उतर पाय—\n"
            "जिसे संत-महापुरस का, सच्चा संग मिल जाय!"
        ),
        "poetic_en": (
            "Craving wrecked the whole wide world, as Saami warns aloud,\n"
            "Wealth, body, and kin sweep down the current like a cloud.\n"
            "Only one in millions steps quietly back inside—\n"
            "The lucky soul who found true saints standing by his side."
        ),
        "explanation_hi": "लोभ की बाढ़ सबको बहा ले जाती है; करोड़ों में कोई एक ही सत्संग के किनारे लगकर अपने घर पहुँचता है।",
        "explanation_en": "Greed pulls crowds downstream like floodwater; only saintly company offers solid ground indoors.",
    },
    {
        "uid": "saami_sadh_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 9,
        "pdf_page": 229,
        "variants_note": "clean high-res scan on san_0570.pdf p.229",
        "lines_dev": [
            "विरलो को आहे, साधू जनु संसार में,",
            "जो जिगियासीअ जी जीअ जो, संसो मिटाए,",
            "अविद्या पटु लाहे, सामी लखाए सार खे।",
        ],
        "lines_roman": [
            "viralo ko āhe, sādhū janu saṁsāra meṁ,",
            "jo jigiyāsīa jī jīa jo, saṁso miṭāe,",
            "avidyā paṭu lāhe, sāmī lakhāe sāra khe.",
        ],
        "hi": [
            "इस संसार में ऐसा सच्चा साधु कोई विरला ही होता है,",
            "जो जिज्ञासु के भीतर बसे संशय को जड़ से मिटा देता है,",
            "और अविद्या का परदा हटाकर, सामी कहते हैं, परम सार को प्रत्यक्ष दिखा देता है!",
        ],
        "en": [
            "Rare in this world is such a genuine saint,",
            "Who wipes every trace of doubt straight out of the seeker's heart;",
            "Lifting ignorance's curtain, says Saami, he reveals the living Essence!",
        ],
        "poetic_hi": (
            "जग में विरला ही मिले, कोई साधु-संत सुजान,\n"
            "जो जिज्ञासु के हृदय का, हर संसो करे निदान;\n"
            "अविद्या का पट हटा—\n"
            "सामी! सीधा दिखा दे, परम सार की शान!"
        ),
        "poetic_en": (
            "Scarce in all this crowded world stands a genuine saint,\n"
            "Who wipes away the seeker's doubt without a single taint.\n"
            "Drawing back illusion's veil—\n"
            "He shows, says Saami, living Truth past every dusty tale."
        ),
        "explanation_hi": "सच्चा संत बातों से नहीं, परदा हटाकर संशय मिटाने की क्षमता से पहचाना जाता है।",
        "explanation_en": "A rare true saint proves himself by clearing doubt and lifting the veil straight off Reality.",
    },
    {
        "uid": "saami_sadh_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 9,
        "pdf_page": 229,
        "variants_note": "apparatus: 'जन (को)'",
        "lines_dev": [
            "विरला जन कीई, साधू हिन संसार में,",
            "कढिया जिन अंदर मूं, संसा सभेई,",
            "सही कियाऊं सभ में, पिरिनि खे पेही,",
            "सनमुखु थिया सेई, सामी सुपिरिनि जी।",
        ],
        "lines_roman": [
            "viralā jana kīī, sādhū hina saṁsāra meṁ,",
            "kaḍhiyā jina aṁdara mūṁ, saṁsā sabheī,",
            "sahī kiyāūṁ sabha meṁ, pirini khe pehī,",
            "sanamukhu thiyā seī, sāmī supirini jī.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु गिने-चुने विरले ही हैं,",
            "जिन्होंने अपने भीतर से सारे के सारे संशय बाहर निकाल फेंके,",
            "सबके भीतर पैठकर उन्होंने एक प्रियतम को पहचान लिया,",
            "सामी कहते हैं, ऐसे ही साधक प्रियतम के आमने-सामने खड़े होते हैं!",
        ],
        "en": [
            "Rare and few are genuine saints in this vast world,",
            "Who pulled every single doubt cleanly out from within;",
            "Seeing through every form, they recognized the Beloved inside all—",
            "Those alone stand face to face with the Beloved, says Saami!",
        ],
        "poetic_hi": (
            "विरले थोड़े ही मिलें, साधु इस संसार,\n"
            "भीतर से सारे संसो निकाल, हो गए हल्के-पार;\n"
            "सब में पैठ पहचाना एक प्रीतम-प्यार—\n"
            "सामी! सन्मुख खड़े वही, साक्षात् दीदार!"
        ),
        "poetic_en": (
            "Few and rare are honest saints walking earth's wide street,\n"
            "Clearing every inner doubt from head down to their feet.\n"
            "Spotting one Beloved shining inside every frame—\n"
            "Face to face, says Saami, they greet the living Flame."
        ),
        "explanation_hi": "सबके भीतर उसी एक प्रियतम को देख लेना ही संशय मिटाने और ईश्वर के सन्मुख होने की असली कुंजी है।",
        "explanation_en": "Spotting the Beloved inside every creature wipes away doubt and seats you face to face with Grace.",
    },
    {
        "uid": "saami_sadh_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 9,
        "pdf_page": 229,
        "variants_note": "clean high-res scan on san_0570.pdf p.229",
        "lines_dev": [
            "सदा एकानती, साधू जन संसार में,",
            "परुची पांहिंजे घर में, पाती जिन झाती,",
            "सामी सुञाती, मूरति महबूबनि जी।",
        ],
        "lines_roman": [
            "sadā ekānatī, sādhū jana saṁsāra meṁ,",
            "parucī pāṁhiṁje ghara meṁ, pātī jina jhātī,",
            "sāmī suñātī, mūrati mahabūbani jī.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु सदा भीतर के एकांत में रमे रहते हैं,",
            "संतुष्ट होकर उन्होंने अपने ही अंतःघर में झाँककर देख लिया,",
            "सामी कहते हैं, वहीं उन्होंने प्रियतम की असली मूरत पहचान ली!",
        ],
        "en": [
            "Forever dwelling in inner solitude are saints in this world,",
            "Content, they simply peeked inside their very own home;",
            "Right there, says Saami, they recognized the Beloved's living form!",
        ],
        "poetic_hi": (
            "सदा एकांती रहते सामी, साधु इस संसार,\n"
            "परुच अपने घर भीतर ही, झाँक लिए एक बार;\n"
            "कहीं बाहर गए नहीं—\n"
            "वहीं पहचान ली उन्होंने, महबूब की मूरत यार!"
        ),
        "poetic_en": (
            "Steeped in quiet solitude, saints walk amid the town,\n"
            "Happy just to glance indoors instead of chasing round.\n"
            "Zero miles outside the door—\n"
            "They knew the Beloved's image, says Saami, at their very core."
        ),
        "explanation_hi": "एकांत के लिए जंगल ज़रूरी नहीं; अपने ही घर में संतुष्ट झाँकते ही प्रियतम की सूरत मिल जाती है।",
        "explanation_en": "Solitude is not a distant mountain; one satisfied glance inside your own home reveals the Beloved.",
    },
    {
        "uid": "saami_sadh_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 10,
        "pdf_page": 230,
        "variants_note": "fn.1 लेपु = ईश्वर जो कांकी (zero stain/taint of karma or world)",
        "lines_dev": [
            "सदाईं निरमल, साधू जन संसार में,",
            "लेपु न लगी तिन खे, जेअं जल रहनि कँवल,",
            "अंदर सम सीतल, बाहर तता ताउ जान।",
        ],
        "lines_roman": [
            "sadāīṁ niramala, sādhū jana saṁsāra meṁ,",
            "lepu na lagī tina khe, jeaṁ jala rahani kaṁvala,",
            "aṁdara sama sītala, bāhara tatā tāu jāna.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु सदा निर्मल और बेदाग़ रहते हैं,",
            "उन्हें जगत का लेप कभी नहीं लगता, ठीक जैसे जल में रहते हुए भी कमल सूखा रहता है!",
            "भीतर से वे सदा सम और शीतल होते हैं, भले बाहर से धूप-तपन जैसे तेज़ दिखें!",
        ],
        "en": [
            "Forever spotless remain true saints amid this world,",
            "Untouched by stain, just as lotus petals rest dry upon water;",
            "Cool and even deep inside, though seeming fiery hot outside!",
        ],
        "poetic_hi": (
            "सदा निर्मल रहते हैं सामी, साधु इस संसार,\n"
            "लेप न लागे जल में जैसे, कमल खिला तैयार;\n"
            "अंदर सम-शीतल गहरे—\n"
            "भले बाहर से दिखें मानो, तेज़ ताप-अंगार!"
        ),
        "poetic_en": (
            "Spotless always walk true saints amidst the muddy stream,\n"
            "Unstained as the lotus floating dry upon the gleam.\n"
            "Even and cool deep inside—\n"
            "Though scorching bright like summer heat on the outer side."
        ),
        "explanation_hi": "कमल की तरह निर्लेप रहना और बाहर से सरल-तीक्ष्ण होते हुए भी भीतर से शीतल रहना ही संत-स्वभाव है।",
        "explanation_en": "Like a lotus leaf shedding water, saints stay cool within even when life blazes hot outside.",
    },
    {
        "uid": "saami_sadh_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 10,
        "pdf_page": 230,
        "variants_note": "fn.1 मन री = ग़ुराइब अऊं चुॻति; fn.2 निरखनि = ॾिसनि (see)",
        "lines_dev": [
            "सदा सम रहनि, साधू जन संसार में,",
            "ॿुधनि ॻाल्हाइनि मन री, नेणनि सां निरखनि,",
            "खाइनि पीअनि खुश थी, हाज सयाणी करिनि,",
            "हलाया हलनि, सामी सुपिरिनि जा।",
        ],
        "lines_roman": [
            "sadā sama rahani, sādhū jana saṁsāra meṁ,",
            "ḇudhani g̱ālhāini mana rī, neṇani sāṁ nirakhani,",
            "khāini pīani khuśa thī, hāja sayāṇī karini,",
            "halāyā halani, sāmī supirini jā.",
        ],
        "hi": [
            "इस संसार में साधु जन सदा समभाव में जीते हैं,",
            "वे बिना किसी छल या अहं के सुनते-बोलते हैं और शांत नयनों से सबको देखते हैं,",
            "प्रसन्न मन से खाते-पीते और सहज समझदारी से व्यवहार करते हैं,",
            "सामी कहते हैं, वे तो केवल प्रियतम के चलाए ही चलते हैं!",
        ],
        "en": [
            "Forever even-poised live true saints within this world,",
            "Listening and speaking free of ego, observing calmly with clear eyes;",
            "Eating and drinking gladly, tending every worldly need with grace—",
            "Walking only as the Beloved moves them, says Saami!",
        ],
        "poetic_hi": (
            "सदा समभाव में रहते सामी, साधु इस संसार,\n"
            "बिन अहं सुनें-बोलें, नयन रखें निर्मल-निहार;\n"
            "ख़ुश हो खाएं-पीएं, करें समझ से सब काम—\n"
            "चलावे जब प्रीतम तभी चलें, साक्षी रूप तमाम!"
        ),
        "poetic_en": (
            "Steady and unshaken move the saints among the street,\n"
            "Listening free of agenda, calm eyes warm and sweet.\n"
            "Eating, drinking cheerfully, handling chores with grace—\n"
            "Stepping only as the Beloved leads them, says Saami, in each place."
        ),
        "explanation_hi": "संतों का जीवन असामान्य चमत्कार नहीं, बल्कि अहं-रहित होकर रोज़ के काम खुशी-खुशी प्रभु की मर्ज़ी पर छोड़ना है।",
        "explanation_en": "True sainthood looks delightfully ordinary: eat, speak, and work cleanly while letting the Beloved steer.",
    },
    {
        "uid": "saami_sadh_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 10,
        "pdf_page": 230,
        "variants_note": "fn.3 पचाई = आलोकरी, पसाई (revealing/realizing); apparatus: 'में (को)'",
        "lines_dev": [
            "भगति पचाई, साधू जन सीतल थिया,",
            "पाणु ॾिनाऊं पाक में, अविद्या पटु लाही,",
            "सामी चढ़िया सैर ते, ममता मिटाई,",
            "जग खे जाॻाई, वाट ॾसनि विसाह जी।",
        ],
        "lines_roman": [
            "bhagati pacāī, sādhū jana sītala thiyā,",
            "pāṇu ɗināūṁ pāka meṁ, avidyā paṭu lāhī,",
            "sāmī caṛhiyā saira te, mamatā miṭāī,",
            "jaga khe jāg̱āī, vāṭa ɗasani visāha jī.",
        ],
        "hi": [
            "भक्ति को पूरी तरह आत्मसात कर साधु जन परम शीतल हो गए,",
            "अविद्या का परदा उतारकर उन्होंने स्वयं को उस पावन सत्ता में सौंप दिया,",
            "सामी कहते हैं, ममता मिटाकर वे आनंद की ऊँची सैर पर चढ़ गए,",
            "और सोए हुए जगत को जगाकर उसे विश्वास की सीधी राह दिखाते हैं!",
        ],
        "en": [
            "Ripening devotion wholly inside, true saints grew deeply cool,",
            "Dropping ignorance's curtain, they offered themselves into the Pure;",
            "Erasing clinging, they climbed into carefree flight, says Saami—",
            "Waking the sleeping world to point straight down trust's road!",
        ],
        "poetic_hi": (
            "भक्ति पचाकर हृदय में, साधु हुए शीतल-शांत,\n"
            "अविद्या-पट उतार, पाक में सौंपा तन-मन एकांत;\n"
            "ममता मिटाकर सामी, ऊँची सैर पे चढ़ जाय—\n"
            "सोते जग को जगाके, विश्वास-बाट दिखाय!"
        ),
        "poetic_en": (
            "Digesting love to its full depth, saints rested calm and cool,\n"
            "Handing self to the Spotless One beyond illusion's school.\n"
            "Scrubbing clinging off, says Saami, they soared into clear skies—\n"
            "Waking sleepers here to show where trust's straight highway lies."
        ),
        "explanation_hi": "जब भक्ति केवल बोलने की नहीं, पचने की चीज़ बनती है तभी साधक संसार को जगाने लायक होता है।",
        "explanation_en": "Only devotion fully digested cools the soul enough to wake sleeping neighbors onto faith's road.",
    },
    {
        "uid": "saami_sadh_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 11,
        "pdf_page": 231,
        "variants_note": "apparatus: 'पांहिंजी (को, गया)'",
        "lines_dev": [
            "साधू सद करे, सार लखाइनि सभ खे,",
            "भरमु छॾे को भाॻवानु, ॾेखिया मन धरे,",
            "ॾिसी पांहिंजे पाण खे, निरमल नेण भरे,",
            "पलक न थिए परे, सामी तंहिं कों सुपिरिनि।",
        ],
        "lines_roman": [
            "sādhū sada kare, sāra lakhāini sabha khe,",
            "bharamu chaɗe ko bhāg̱avānu, ɗekhiyā mana dhare,",
            "ɗisī pāṁhiṁje pāṇa khe, niramala neṇa bhare,",
            "palaka na thie pare, sāmī taṁhiṁ koṁ supirini.",
        ],
        "hi": [
            "साधु सबको पुकार-पुकारकर जीवन का परम सार दिखाते हैं,",
            "कोई भाग्यवान ही भ्रम छोड़कर उनके उपदेश को मन में धारण करता है,",
            "अपने ही स्वरूप को देखकर उसकी निर्मल आँखें प्रेम से भर आती हैं,",
            "सामी कहते हैं, फिर प्रियतम उससे एक पल भी दूर नहीं होता!",
        ],
        "en": [
            "Saints call aloud to show the single Essence to everyone,",
            "Yet only a blessed soul drops doubt and holds that counsel close;",
            "Seeing his very own true Self, his spotless eyes brim full—",
            "And the Beloved never steps a blink away from him, says Saami!",
        ],
        "poetic_hi": (
            "पुकार-पुकार साधु जन, सबको सार दिखायँ,\n"
            "कोई भाग्यवान भरम छोड़, उसे मन भीतर बसायँ;\n"
            "निज-स्वरूप को देख उसके, निर्मल नयन भर आयँ—\n"
            "सामी! एक पल भी प्रीतम, उससे दूर न जायँ!"
        ),
        "poetic_en": (
            "Saints call out in open daylight, pointing to the core,\n"
            "Only the fortunate drop doubt and shut delusion's door.\n"
            "Meeting his own radiant Self, clear tears brim in his eyes—\n"
            "Never one blink away, says Saami, the Beloved stays nearby."
        ),
        "explanation_hi": "संतों की पुकार सबके लिए है; जो भ्रम छोड़कर सुन ले, उसके नयन अपने ही प्रभु-दर्शन से भर आते हैं।",
        "explanation_en": "Saints broadcast Truth freely; whoever drops doubt to listen wakes with brimming eyes to an ever-near Friend.",
    },
    {
        "uid": "saami_sadh_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 11,
        "pdf_page": 231,
        "variants_note": "fn.1 सिख = सिखिया (disciple); apparatus: 'में (गर)'",
        "lines_dev": [
            "ॾसी छॾाइनि, था करम साधू जन सिख खे,",
            "जुगति सां जोड़ी करे, अंतरमुखि लाइनि,",
            "अविद्या कोट जनम जी, मन मूं मिटाइनि,",
            "सामी लखाइनि, आतम पदु अखिनि सां।",
        ],
        "lines_roman": [
            "ɗasī chaɗāini, thā karama sādhū jana sikha khe,",
            "jugati sāṁ joṛī kare, aṁtaramukhi lāini,",
            "avidyā koṭa janama jī, mana mūṁ miṭāini,",
            "sāmī lakhāini, ātama padu akhini sāṁ.",
        ],
        "hi": [
            "साधु जन शिष्य को सच्चा बोध देकर कर्मों के बंधन छुड़वा देते हैं,",
            "कुशल युक्ति से जोड़कर उसे सहज ही अंतर्मुखी बना देते हैं,",
            "करोड़ों जन्मों की संचित अविद्या को मन से मिटा देते हैं,",
            "और सामी कहते हैं, इन्हीं आँखों से आत्म-पद का साक्षात्कार करा देते हैं!",
        ],
        "en": [
            "Showing clear Truth, saints free the disciple from karmic knots,",
            "Joining him skillfully, they turn his gaze peacefully inward;",
            "Wiping ten million lifetimes' ignorance clean from the mind—",
            "They reveal the Self's high state, says Saami, before his very eyes!",
        ],
        "poetic_hi": (
            "राह दिखा साधु जन, शिष्य के करम छुड़ायँ,\n"
            "सही जुगत से जोड़ उसे, अंतरमुखी बनायँ;\n"
            "कोट जनम की अविद्या सारी, मन से देयँ मिटाय—\n"
            "सामी! आतम-पद इन्हीं आँखों से, प्रत्यक्ष देयँ दिखाय!"
        ),
        "poetic_en": (
            "Pointing clear, true saints untie the student's karmic bind,\n"
            "Guiding him with steady craft to turn the gaze inside.\n"
            "Clearing ten million lives of fog straight from the waking mind—\n"
            "Right before his eyes, says Saami, the Self shines unconfined."
        ),
        "explanation_hi": "संत पहले बाहरी कर्म-जाल ढीला करते हैं और फिर सही युक्ति से शिष्य का मुख भीतर मोड़ देते हैं।",
        "explanation_en": "True teachers loosen tangled habits first, then turn the seeker's lamp straight inward.",
    },
    {
        "uid": "saami_sadh_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 11,
        "pdf_page": 231,
        "variants_note": "fn.2 किवाड़ु = दरवाज़ो; fn.3 सुरति = समुझ ख़ियालु; fn.4 निरति = दीद रोशनी; apparatus: 'किवाड़ु सुरति समाणी (को)'",
        "lines_dev": [
            "सहजे खुलियो किवाड़ु, सुरति समाणी निरति में,",
            "जोति ॾिसी जगदीस जी, हद बेहद निरधारु,",
            "संसो सोकु मिटी वियो, पाई पदु अपारु,",
            "तिनड़ो जग जैकारु, सामी सापुरसनि जो।",
        ],
        "lines_roman": [
            "sahaje khuliyo kivāṛu, surati samāṇī nirati meṁ,",
            "joti ɗisī jagadīsa jī, hada behada niradhāru,",
            "saṁso soku miṭī viyo, pāī padu apāru,",
            "tinaṛo jaga jaikāru, sāmī sāpurasani jo.",
        ],
        "hi": [
            "भीतर का बंद किवाड़ सहज ही खुल गया और सुरति निर्मल निरति में समा गई!",
            "हद और बेहद से परे, निराधार जगत-स्वामी की अखंड ज्योति दिख गई,",
            "सारा संशय और शोक मिट गया और वह अपार परम पद मिल गया,",
            "सामी कहते हैं, ऐसे संतों और महापुरुषों की सारा जगत जयकार करता है!",
        ],
        "en": [
            "Effortlessly the inner door swung wide as awareness merged into clear sight!",
            "Beholding the Lord's propless Light beyond both limit and limitless;",
            "Doubt and sorrow vanished wholly upon winning the boundless state—",
            "And all creation hails those noble saints in triumph, says Saami!",
        ],
        "poetic_hi": (
            "सहज खुल गया किवाड़, सुरति निरति में समाई,\n"
            "हद-बेहद से परे जगदीश की जोति दिखाई;\n"
            "संसो-शोक सब मिटे, अपार पद पाया आज—\n"
            "सामी! जग जयकार करे, संत-महापुरस का राज!"
        ),
        "poetic_en": (
            "Softly swung the inner door; thought dissolved into pure sight!\n"
            "Past all bound and boundless shone the Lord's unpropped bright Light.\n"
            "Doubt and sorrow swept away before the endless peak—\n"
            "All the world shouts praise, says Saami, for the saints who live so meek."
        ),
        "explanation_hi": "'सुरति' (ध्यान-चेतना) जब शांत होकर 'निरति' (स्पष्ट साक्षी-दृष्टि) में घुल जाती है, तभी भीतर का द्वार सहज खुलता है।",
        "explanation_en": "When focused attention ('Surati') relaxes into effortless clear seeing ('Nirati'), the door opens by itself.",
    },
    {
        "uid": "saami_sadh_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 12,
        "pdf_page": 232,
        "variants_note": "clean high-res scan on san_0570.pdf p.232",
        "lines_dev": [
            "सभ जी पुजाइनि, सामी ऊंचा सापुरस,",
            "ख़ाली कंहिं खे कीनकी, मरुद मोटाइनि,",
            "ॾसी भाउ अंदर जो, पांदु पलक पाइनि,",
            "सेवक कों लाहिनि, अविद्या पटु अंदर जो।",
        ],
        "lines_roman": [
            "sabha jī pujāini, sāmī ūṁcā sāpurasa,",
            "khālī kaṁhiṁ khe kīnakī, maruda moṭāini,",
            "ɗasī bhāu aṁdara jo, pāṁdu palaka pāini,",
            "sevaka koṁ lāhini, avidyā paṭu aṁdara jo.",
        ],
        "hi": [
            "सामी कहते हैं, वे उच्च कोटि के महापुरुष सबकी सच्ची आस पूरी करते हैं,",
            "वे वीर-दयालु संत किसी को भी अपने द्वार से ख़ाली हाथ नहीं लौटाते,",
            "भीतर की सच्ची भावना देखकर वे पलक झपकते ही अपना कृपा-आँचल फैला देते हैं,",
            "और सेवक के हृदय से अविद्या का सारा परदा उतार देते हैं!",
        ],
        "en": [
            "Those exalted saints fulfill the deepest prayer of everyone, says Saami,",
            "Never once turning any seeker away empty-handed from their door;",
            "Reading the earnest heart within, in a blink they cast their sheltering cloak—",
            "Lifting ignorance's curtain right off the faithful servant's soul!",
        ],
        "poetic_hi": (
            "सबकी आस पुजाते हैं सामी, ऊँचे महापुरस महान,\n"
            "ख़ाली कभी न लौटावें द्वार से, ऐसे वीर दयावान;\n"
            "अंतर-भाव देख पल में, डालें कृपा का पांद—\n"
            "सेवक के मन से उतार दें, अविद्या का पट तमाम!"
        ),
        "poetic_en": (
            "Exalted saints fulfill the wish of every earnest guest,\n"
            "Never sending one soul home empty from their threshold blest.\n"
            "Reading love inside the heart, they spread their robe in flight—\n"
            "Drawing ignorance's curtain off the servant's inner light."
        ),
        "explanation_hi": "संत के द्वार पर दिखावे की नहीं, भीतर के भाव की परख होती है—सच्ची प्यास हो तो कोई ख़ाली नहीं लौटता।",
        "explanation_en": "At a saint's door only earnest hunger counts—no sincere heart leaves empty-handed.",
    },
    {
        "uid": "saami_sadh_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 12,
        "pdf_page": 232,
        "variants_note": "fn.1 बोध = जाण (direct knowing); closes Sadh Mahima (Alif) 35/35",
        "lines_dev": [
            "चउंण मंझि चउंनि, था साधू सुध सरूप जी,",
            "मननु कढी मन मूं, की गुरुमुख समुझनि,",
            "से सामी सदा रहनि, बुधि वराई बोध में।",
        ],
        "lines_roman": [
            "cauṁṇa maṁjhi cauṁni, thā sādhū sudha sarūpa jī,",
            "mananu kaḍhī mana mūṁ, kī gurumukha samujhani,",
            "se sāmī sadā rahani, budhi varāī bodha meṁ.",
        ],
        "hi": [
            "संत जन अपनी वाणी में बार-बार शुद्ध आत्म-स्वरूप की ही बात कहते हैं,",
            "पर मन से कोरी कल्पनाएँ निकालकर कोई विरला गुरुमुख ही इसे समझता है,",
            "सामी कहते हैं, ऐसे साधक अपनी बुद्धि को प्रत्यक्ष बोध में मोड़कर सदा आनंद में रहते हैं!",
        ],
        "en": [
            "Within every word they speak, saints remind us of pure Being,",
            "Yet only a Gurmukh clears mental guessing out to grasp it;",
            "Turning intellect straight into direct Knowing, says Saami, they abide at peace!",
        ],
        "poetic_hi": (
            "कहने को तो साधु नित, शुद्ध सरूप सुनायँ,\n"
            "मनन-कल्पना मन से निकाल, कोई गुरुमुख समझ पायँ;\n"
            "बुद्धि को बोध में मोड़कर—\n"
            "सामी! वे सदा अपने आनंद-घर में ठहरायँ!"
        ),
        "poetic_en": (
            "Every sentence saints repeat points back to pure Being bright,\n"
            "Yet only a Gurmukh clears mind-spin out to greet the light.\n"
            "Bending clever wit to direct Knowing calm and clear—\n"
            "Forever, says Saami, they abide right here."
        ),
        "explanation_hi": "सोचने-विचारने वाली बुद्धि जब प्रत्यक्ष बोध (अनुभव) में बदल जाती है, तब साधु-वाणी का असली मर्म खुलता है।",
        "explanation_en": "True understanding completes the jump from busy intellect into quiet, direct Knowing.",
    },
]
