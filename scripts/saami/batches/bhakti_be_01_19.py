#!/usr/bin/env python3
"""Batch 5.8b: Bhakti (Be) #1-19 (san_0570.pdf pp.520-526, book pp.11-17, Part 2).

Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "bhakti"
CHAPTER_UID = "saami_ang_03_bhakti"

SLOKAS: list[dict] = [
    {
        "uid": "saami_bhakti_be_001",
        "sloka_num": 31,
        "orig_sloka_num": 1,
        "sub_section": "Bhakti (Be)",
        "book_page": 11,
        "pdf_page": 520,
        "variants_note": "Part 2 Bhakti (Be) #1",
        "lines_dev": [
            "ठाकुरु विकाणो, सामी हथि संतन जे,",
            "पासी रखियाईं प्रीति सां, मंदाई माणो,",
            "सेवा करे सेवकु थी, परचे सभ पाणो,",
            "लिखी लुआणो, भंवर जां भगति ते।",
        ],
        "lines_roman": [
            "ṭhākuru vikāṇo, sāmī hathi saṁtana je,",
            "pāsī rakhiyāīṁ prīti sāṁ, maṁdāī māṇo,",
            "sevā kare sevaku thī, parace sabha pāṇo,",
            "likhī luāṇo, bhaṁvara jāṁ bhagati te.",
        ],
        "hi": [
            "सामी कहते हैं, प्रभु संतों के हाथों में बिक चुके हैं;",
            "प्रेम के वश होकर उन्होंने अपना बड़प्पन और मान एक ओर रख दिया।",
            "वे स्वयं सेवक बनकर सेवा करते हैं और सबको सहज ही प्रसन्न करते हैं,",
            "तथा भौंरे की तरह भक्ति की सुगंध पर सदा मंडराते-लुभाते रहते हैं।",
        ],
        "en": [
            "The Lord has been sold into the hands of the saints, says Saami;",
            "Out of tender love He set aside all grandeur and pride.",
            "Serving humbly like a servant, He pleases every heart—",
            "Drawn irresistibly to devotion like a bumblebee to nectar.",
        ],
        "poetic_hi": (
            "संतन के हाथों बिक गए सामी स्वयं ही ठाकुर-राम,\n"
            "प्रीत खातिर एक तरफ़ रख दिया अपना सारा मान;\n"
            "सेवक बनकर सेवा करें, सबको रीझें नित ही—\n"
            "भँवरे ज्यों भक्ति के रस पर मंडराते सुबह-शाम।"
        ),
        "poetic_en": (
            "Into the gentle hands of saints the Sovereign Lord is sold,\n"
            "For love He lays aside His crown, His splendor, and His gold.\n"
            "He plays the humble servant's part to cheer each trusting guest—\n"
            "And hovers like a honeybee on bhakti's open breast."
        ),
        "explanation_hi": "'ठाकुरु विकाणो'—ईश्वर ज्ञान की ऊँची बहसों से नहीं, बल्कि संतों के निस्वार्थ प्रेम के हाथों बिककर सेवक बन जाते हैं।",
        "explanation_en": "No clever debate buys God; humble devotion wins the Sovereign over like a bee drawn to pollen.",
    },
    {
        "uid": "saami_bhakti_be_002",
        "sloka_num": 32,
        "orig_sloka_num": 2,
        "sub_section": "Bhakti (Be)",
        "book_page": 11,
        "pdf_page": 520,
        "variants_note": "Part 2 Bhakti (Be) #2; Raga Bilaval & Basant",
        "lines_dev": [
            "जंहिंजो आदि न अंतु, तोल मोलु न माप का,",
            "सो परची थियो पांहीं, भगतन वसि भगवंतु,",
            "सामी जन सोघो रखियो, ॻिआनि सचीअ गुरमंतु,",
            "बिलावलु बसंतु, ॻाईंदा वतनि गोठ में।",
        ],
        "lines_roman": [
            "jaṁhiṁjo ādi na aṁtu, tola molu na māpa kā,",
            "so paracī thiyo pāṁhīṁ, bhagatana vasi bhagavaṁtu,",
            "sāmī jana sogho rakhiyo, ɠiāni sacīa guramaṁtu,",
            "bilāvalu basantu, ɠāīṁdā vatani goṭha meṁ.",
        ],
        "hi": [
            "जिसका न आदि है न अंत, न कोई तौल, मोल या माप है,",
            "वही भगवान प्रसन्न होकर स्वयं भक्तों के वश में आ गए।",
            "सामी कहते हैं, जिन्होंने सच्चे ज्ञान और गुरुमंत्र को संभालकर रखा,",
            "वे अपने घर-गाँव में बिलावल और बसंत राग गाते हुए आनंद में विचरते हैं।",
        ],
        "en": [
            "The One without beginning or end, beyond weight, price, or measure,",
            "Became pleased and yielded freely into the devotees' keeping.",
            "Those who held the Guru's true mantra carefully, says Saami,",
            "Roam their village happily singing Raga Bilaval and spring-song Basant.",
        ],
        "poetic_hi": (
            "जिसका आदि न अंत कोई, मोल-तोल न माप,\n"
            "वही भगवंत भक्तन के वश रीझ के आए आप;\n"
            "जिनने सामी गुरुमंतर हिया में लिया सँभाल—\n"
            "गाते फिरें गाँव में राग बिलावल-बसंत कमाल।"
        ),
        "poetic_en": (
            "Beyond beginning, end, or scale, untagged by coin or weight,\n"
            "That Lord grows pleased and yields Himself inside a lover's gate.\n"
            "Who guards the Guru's steady word, says Saami, calm and free—\n"
            "Walks homeward singing Bilaval and springtime melody."
        ),
        "explanation_hi": "बिलावल प्रातःकालीन उल्लास का राग है और बसंत नवजीवन का—भक्त का पूरा जीवन ही प्रभात और वसंत बन जाता है।",
        "explanation_en": "Bilaval is morning joy and Basant is spring renewal—loving devotion turns everyday life into song.",
    },
    {
        "uid": "saami_bhakti_be_003",
        "sloka_num": 33,
        "orig_sloka_num": 3,
        "sub_section": "Bhakti (Be)",
        "book_page": 11,
        "pdf_page": 520,
        "variants_note": "fn.1 मंतर; fn.2 अबूझ (incomprehensible); fn.3 घरु (house/abode); Narada voice",
        "lines_dev": [
            "भगत पियारा ॼाणु, नारद माखी सभ खों,",
            "जनि मुंहींजी नांवटी, ॾिनो पांहिंजो पाणु,",
            "संसो कढी जीअ मां, सम रहनि सभ साणु,",
            "पूरी तनि जो पाणु, सामी छॾियां कीनकी।",
        ],
        "lines_roman": [
            "bhagata piyārā ñāṇu, nārada mākhī sabha khoṁ,",
            "jani muṁhīṁjī nāṁvaṭī, ɗino pāṁhiṁjo pāṇu,",
            "saṁso kaḍhī jīa māṁ, sama rahani sabha sāṇu,",
            "pūrī tani jo pāṇu, sāmī chaɗiyāṁ kīnakī.",
        ],
        "hi": [
            "नारद से प्रभु कहते हैं: भक्त मुझे सबसे अधिक प्यारे हैं—यह जान ले,",
            "जिन्होंने मेरे नाम की धुन में अपना आपा तक समर्पित कर दिया।",
            "वे मन से संदेह निकालकर सबके साथ समभाव से रहते हैं,",
            "सामी कहते हैं, उनका घर-संसार (आवश्यकताएँ) पूरा करने में मैं कभी पीछे नहीं हटता।",
        ],
        "en": [
            "Know, O Narada, that devotees are dearest to Me of all—",
            "They offered up their very selves for My Name's quiet spell.",
            "Casting doubt out of the heart, they stay even with everyone;",
            "I never abandon fulfilling their needs and refuge, says Saami.",
        ],
        "poetic_hi": (
            "नारद जानो भक्त ही मुझे सबसे अधिक पियार,\n"
            "मेरी नाम-लगन पे जिनने वार दिया संसार;\n"
            "संसो काट जो सम रहें सबके संग समान—\n"
            "उनका घर पूरा करूँ सामी, छोड़ूँ नहीं निधान।"
        ),
        "poetic_en": (
            "Know, Narada, my devotees stand dearest to My heart,\n"
            "They laid their very selves aside to keep My Name apart.\n"
            "With doubt expelled, they greet each soul in calm equality—\n"
            "I tend their household every day and keep them safe with Me."
        ),
        "explanation_hi": "नारद-भक्ति-सूत्र और गीता की परंपरा में यह श्लोक ईश्वर के अपने मुख से भक्तों के प्रति आश्वासन सुनाता है।",
        "explanation_en": "Echoing Narada Bhakti Sutra and the Gita, the Lord personally pledges care for the egoless devotee.",
    },
    {
        "uid": "saami_bhakti_be_004",
        "sloka_num": 34,
        "orig_sloka_num": 4,
        "sub_section": "Bhakti (Be)",
        "book_page": 12,
        "pdf_page": 521,
        "variants_note": "fn.1 ओत-प्रोत (woven through warp and woof); Narada voice",
        "lines_dev": [
            "ॾिसी जीउ ठरे, नारद निज भगतन खे,",
            "मां धारियां धियानु तंहिंजो, जो मुंहींजो धियानु धरे,",
            "ओत प्रोत ॼाणी करे, थियां कीन परे,",
            "सामी कीन सरे, बिना भगति आहार जी।",
        ],
        "lines_roman": [
            "ɗisī jīu ṭhare, nārada nija bhagatana khe,",
            "māṁ dhāriyāṁ dhiyānu taṁhiṁjo, jo muṁhīṁjo dhiyānu dhare,",
            "ota prota ñāṇī kare, thiyāṁ kīna pare,",
            "sāmī kīna sare, binā bhagati āhāra jī.",
        ],
        "hi": [
            "हे नारद, अपने भक्तों को देखकर मेरा हृदय शीतल हो जाता है;",
            "जो मेरा ध्यान धरता है, मैं स्वयं उसका ध्यान रखता हूँ।",
            "उनसे ओत-प्रोत (तने-बाने की तरह एकाकार) होकर मैं कभी दूर नहीं होता,",
            "सामी कहते हैं, मुझे भी भक्ति के भोजन के बिना चैन नहीं पड़ता।",
        ],
        "en": [
            "Seeing My devotees cools My heart, O Narada;",
            "I keep my focus on whoever holds steady focus on Me.",
            "Woven into them like warp and woof, I never move away—",
            "Without the nourishment of devotion, says Saami, even I cannot do.",
        ],
        "poetic_hi": (
            "नारद निज भक्तन को देख जीअ मोरा ठरे,\n"
            "मैं ध्याता हूँ उसी को जो मेरा ध्यान धरे;\n"
            "ओत-प्रोत हो संग बसूँ, दूर न होवें पास—\n"
            "भक्ति-भोजन बिन सामी मेरी भी न मिटे प्यास।"
        ),
        "poetic_en": (
            "My heart grows cool, O Narada, whenever lovers appear,\n"
            "I think upon the faithful mind that holds My memory near.\n"
            "Woven as warp and weft together, nothing moves us wide—\n"
            "Even I stay hungry till devotion feeds inside."
        ),
        "explanation_hi": "'बिना भगति आहार जी'—प्रेम एकतरफ़ा नहीं है; जैसे भक्त को प्रभु की प्यास है, वैसे ही प्रभु को भी भक्ति की भूख होती है।",
        "explanation_en": "Love runs both ways: Saami pictures the Infinite Himself living on the nourishment of sincere bhakti.",
    },
    {
        "uid": "saami_bhakti_be_005",
        "sloka_num": 35,
        "orig_sloka_num": 5,
        "sub_section": "Bhakti (Be)",
        "book_page": 12,
        "pdf_page": 521,
        "variants_note": "Part 2 Bhakti (Be) #5; Narada voice",
        "lines_dev": [
            "ॼाणिज शुद्ध सरूपु, नारद निज भगतन खे,",
            "तारण कारण संसार जे, धारियुं इहो रूपु,",
            "सामी वचनु अनूपु, सति चवां तो मसत सां।",
        ],
        "lines_roman": [
            "ñāṇija śuddha sarūpu, nārada nija bhagatana khe,",
            "tāraṇa kāraṇa saṁsāra je, dhāriyuṁ iho rūpu,",
            "sāmī vacanu anūpu, sati cavāṁ to masata sāṁ.",
        ],
        "hi": [
            "हे नारद, अपने सच्चे भक्तों को मेरा ही शुद्ध स्वरूप जानो;",
            "संसार को तारने के लिए ही उन्होंने यह मानव-रूप धारण किया है।",
            "सामी कहते हैं, यह अनुपम वचन मैं मस्ती के साथ एकदम सत्य कह रहा हूँ।",
        ],
        "en": [
            "Know My true devotees, O Narada, to be the pure Form itself;",
            "They put on this bodily guise solely to carry the world across.",
            "This matchless word, says Saami, I tell you joyfully as plain truth.",
        ],
        "poetic_hi": (
            "नारद जानो भक्त ही हैं मेरा शुद्ध सरूप,\n"
            "जग तारण के कारण धारे यह मानव रूप;\n"
            "अनुपम बचन है सामी, कहूँ मैं मस्त हो साँच—\n"
            "भक्त-प्रभु इक जोत हैं, तनिक भी नाही आँच।"
        ),
        "poetic_en": (
            "Take every true devotee, Narada, for pure Reality,\n"
            "They wore this mortal garment just to ferry souls across the sea.\n"
            "I speak this matchless promise with ecstatic certainty—\n"
            "Lover and Beloved shine in plain identity."
        ),
        "explanation_hi": "तीन पंक्तियों का गूढ़ वचन: भक्त केवल उपासक नहीं, बल्कि संसार के उद्धार हेतु प्रकट शुद्ध चेतना के रूप हैं।",
        "explanation_en": "A crisp 3-line statement honoring saints and lovers as living doorways of redemption.",
    },
    {
        "uid": "saami_bhakti_be_006",
        "sloka_num": 36,
        "orig_sloka_num": 6,
        "sub_section": "Bhakti (Be)",
        "book_page": 12,
        "pdf_page": 521,
        "variants_note": "fn.1 पलो = चंगी तरह मिली, ताॼी थी; fn.2 रलो = हिरदे में रोलो; fn.3 कलो = लीको वारी छॾियाईं",
        "lines_dev": [
            "भाॻोती पलो, सामी घुरनि सजो,",
            "रखिनि न रतीअ जेतरी, रिदै मंझि रलो,",
            "जागी हनियाऊं जगत जी, लिखी अते कलो,",
            "करी पाकु पलो, सन्मुख थिया सरूप जे।",
        ],
        "lines_roman": [
            "bhāɠotī palo, sāmī ghurani sajo,",
            "rakhini na ratīa jetarī, ridai maṁjhi ralo,",
            "jāgī haniyāūṁ jagata jī, likhī ate kalo,",
            "karī pāku palo, sanmukha thiyā sarūpa je.",
        ],
        "hi": [
            "सामी कहते हैं, भाग्यशाली साधकों का पहलू सदा सच के साथ बँधा रहता है,",
            "वे हृदय के भीतर रत्ती भर भी मैल या खलबली नहीं रखते।",
            "जागकर उन्होंने संसार के सारे पुराने हिसाब-किताब पर लकीर फेर दी,",
            "और अपना दामन पवित्र कर वे निज-स्वरूप के ठीक सन्मुख खड़े हो गए।",
        ],
        "en": [
            "Blessed lovers keep their hem clean and wholly tuned to truth, says Saami;",
            "Leaving not a single grain of unrest inside the heart.",
            "Awakening, they drew a bold line crossing out the world's accounts—",
            "And purifying their robe, stood face to face before the true Form.",
        ],
        "poetic_hi": (
            "धन्य भगत का पल्लू सदा सच से रहे बँधा,\n"
            "मन में रत्ती भर न रखें जग वाला कुछ झगड़ा;\n"
            "जाग के फेर दी लकीर जगत के सारे लेखे पे—\n"
            "साफ़ पाक पल्ला कर सामी आए सरूप सन्मुखे।"
        ),
        "poetic_en": (
            "The blessed keep their garment's hem swept free of every stain,\n"
            "Not one red speck of static lingers in the heart's domain.\n"
            "Awake, they drew one slashing line through worldly ledgers old—\n"
            "Stood cleanly facing their true Form, fearless, bright, and bold."
        ),
        "explanation_hi": "'लिखी अते कलो'—जाग्रत व्यक्ति पुराने राग-द्वेष के बहीखातों को खारिज करके निर्मल हृदय से सत्य के सामने खड़ा होता है।",
        "explanation_en": "Waking up means drawing a clean line across old grudges and facing Truth with an uncluttered heart.",
    },
    {
        "uid": "saami_bhakti_be_007",
        "sloka_num": 37,
        "orig_sloka_num": 7,
        "sub_section": "Bhakti (Be)",
        "book_page": 13,
        "pdf_page": 522,
        "variants_note": "Part 2 Bhakti (Be) #7",
        "lines_dev": [
            "भाॻोती भजनु, हरदम करनि हिकड़ो,",
            "जंहिंमें तूं मां नाहि का, तको माया मनु,",
            "ॾिसनि देह अभिमान रे, परमेश्वरु पूरनु,",
            "सदा मस्त मग्नु, सामी रहनि सियाउ में।",
        ],
        "lines_roman": [
            "bhāɠotī bhajanu, haradama karani hikaṛo,",
            "jaṁhiṁmeṁ tūṁ māṁ nāhi kā, tako māyā manu,",
            "ɗisani deha abhimāna re, parameśvaru pūraṇu,",
            "sadā masta magnu, sāmī rahani siyāu meṁ.",
        ],
        "hi": [
            "भाग्यशाली भक्त हर पल बस एक ही भजन करते हैं,",
            "जिसमें न 'मैं-तू' का भेद रहता है, न माया और मन की खींचतान।",
            "देह के अभिमान से रहित होकर वे पूर्ण परमेश्वर के दर्शन करते हैं,",
            "और सामी कहते हैं, सदा मस्त-मग्न होकर शीतलता में निवास करते हैं।",
        ],
        "en": [
            "Fortunate seekers practice one unbroken song at every breath,",
            "With zero 'you' or 'me,' and free of maya's restless mind.",
            "Stripped of bodily pride, they gaze upon the Full Supreme—",
            "Living always drunk on quiet joy, says Saami, in cool repose.",
        ],
        "poetic_hi": (
            "धन्य भगत हर साँस इक ही भजन में रत रहें,\n"
            "जहाँ न 'तू-मैं' भेद कोई, न माया-मन की लय;\n"
            "देह-अभिमान बिन देख लें परमेश्वर पूरण—\n"
            "मस्त-मगन सामी सदा शीतल छाँव में बसें।"
        ),
        "poetic_en": (
            "The blessed hum one ceaseless chant through every breath they draw,\n"
            "Where 'I' and 'you' dissolve past maya's restless, grasping law.\n"
            "Unburdened of bodily pride, they see the Whole complete—\n"
            "Immersed in glad serenity, says Saami, cool and sweet."
        ),
        "explanation_hi": "सच्चा भजन केवल माला जपना नहीं, वह अवस्था है जहाँ 'तू' और 'मैं' की दीवार गिर जाए।",
        "explanation_en": "True bhajan isn't noise on beads—it is the silence where 'you' and 'I' dissolve.",
    },
    {
        "uid": "saami_bhakti_be_008",
        "sloka_num": 38,
        "orig_sloka_num": 8,
        "sub_section": "Bhakti (Be)",
        "book_page": 13,
        "pdf_page": 522,
        "variants_note": "Part 2 Bhakti (Be) #8",
        "lines_dev": [
            "भगत भाॻोती, बोली मिठो मोहणो,",
            "जंहिंखे ॾिनी सतगुरूअ, सामी गिआन गती,",
            "ॾिसी देह अभिमान रे, परतख परमाण पती,",
            "जीअं लोई रंग रती, तीअं रतो रहे रंग में।",
        ],
        "lines_roman": [
            "bhagata bhāɠotī, bolī miṭho mohaṇo,",
            "jaṁhiṁkhe ɗinī satagurūa, sāmī giāna gatī,",
            "ɗisī deha abhimāna re, paratakha paramāṇa patī,",
            "jīaṁ loī raṁga ratī, tīaṁ rato rahe raṁga meṁ.",
        ],
        "hi": [
            "वे भाग्यशाली भक्त मीठी और मनमोहक वाणी बोलने वाले होते हैं,",
            "जिन्हें सतगुरु ने, सामी कहते हैं, ज्ञान की उत्तम गति प्रदान की।",
            "देह के अभिमान से परे वे प्रत्यक्ष प्रमाण-रूप स्वामी को देखते हैं—",
            "और जैसे लाल रंग में रँगी लोई (कंबल), वैसे ही वे प्रेम-रंग में रँगे रहते हैं।",
        ],
        "en": [
            "Blessed devotees speak sweetly with a gentle, winning voice,",
            "Granted the steady stride of wisdom by the Guru, says Saami.",
            "Past bodily conceit they see the living Lord directly—",
            "Steeped through and through in joy like a wool blanket dyed crimson.",
        ],
        "poetic_hi": (
            "धन्य भगत की बोली मीठी, मन को मोहे सदा,\n"
            "जिसे सतगुरु से मिला सामी ज्ञान का सच्चा पदा;\n"
            "देह-मान बिन देख ले प्रत्यक्ष प्रभु का संग—\n"
            "जैसे लाल रँगी लोई, वैसे रता रहे रंग में।"
        ),
        "poetic_en": (
            "The blessed speak in honeyed tones that soften every ear,\n"
            "The Guru's steady wisdom lit their inward compass clear.\n"
            "Beyond bodily pride they greet the Lord right face to face—\n"
            "Soaked deep like crimson wool inside that everlasting grace."
        ),
        "explanation_hi": "'लोई रंग रती'—ऊपर से पोता गया रंग उतर जाता है, पर ऊनी लोई के रेशों में रचा रंग कभी नहीं छूटता।",
        "explanation_en": "Painted surfaces chip quickly, while dye boiled into raw wool becomes permanent.",
    },
    {
        "uid": "saami_bhakti_be_009",
        "sloka_num": 39,
        "orig_sloka_num": 9,
        "sub_section": "Bhakti (Be)",
        "book_page": 13,
        "pdf_page": 522,
        "variants_note": "fn.1 कलाल = शराब कढी पीआरन वारा (wine-distiller)",
        "lines_dev": [
            "हरि भगतन जी चाल, नियारी नाना भरम खों,",
            "अंदर सियाणा सूरमा, बाहर हाल बेहाल,",
            "सरणि आए सिकनि जे, सामी कनि प्रितपाल,",
            "करिपा सां कलाल, पीअनि पीआरिन राम रसु।",
        ],
        "lines_roman": [
            "hari bhagatana jī cāla, niyārī nānā bharama khoṁ,",
            "aṁdara siyāṇā sūramā, bāhara hāla behāla,",
            "saraṇi āe sikani je, sāmī kani pritapāla,",
            "karipā sāṁ kalāla, pīani pīārina rāma rasu.",
        ],
        "hi": [
            "हरि-भक्तों की चाल दुनिया के अनेक भरमों से एकदम निराली होती है;",
            "भीतर से वे बड़े सयाने और शूरवीर होते हैं, पर बाहर से सरल-बेहाल दीखते हैं।",
            "जो कोई तड़प के साथ उनकी शरण आता है, सामी कहते हैं, वे उसका पालन करते हैं—",
            "और कलाल (मद-वितरक) की तरह कृपा से राम-रस पीते और पिलाते हैं।",
        ],
        "en": [
            "The gait of God's devotees differs wholly from worldly illusion;",
            "Wise and valiant inside, outwardly unassuming and ragged.",
            "Whoever comes yearning for refuge, says Saami, they shelter kindly—",
            "Like generous vintners, sipping and pouring out Ram's nectar.",
        ],
        "poetic_hi": (
            "हरि-भक्तन की चाल निराली, सब भरमों से पार,\n"
            "अंदर सयाने सूरमे, बाहर दीखें बेहाल;\n"
            "शरण पड़े जो सिक संग, सामी करें प्रतिपाल—\n"
            "राम-रस पीवें और पिलावें, कृपा के सच्चे कलाल।"
        ),
        "poetic_en": (
            "God's lovers walk a quirky path beyond each common snare,\n"
            "Sharp heroes underneath, yet outwardly stripped clean and bare.\n"
            "Whoever seeks their door in tears receives a steady shield—\n"
            "They drink and pour Ram's nectar like true vintners of the field."
        ),
        "explanation_hi": "दिखावा करने वालों के ठीक उलट: भक्त भीतर से सिंह जैसा दृढ़ और बाहर से बिल्कुल सहज होता है।",
        "explanation_en": "Inside, lions of courage; outside, disarming simplicity serving Ram's wine to the thirsty.",
    },
    {
        "uid": "saami_bhakti_be_010",
        "sloka_num": 40,
        "orig_sloka_num": 10,
        "sub_section": "Bhakti (Be)",
        "book_page": 14,
        "pdf_page": 523,
        "variants_note": "fn.1 सूरमा; fn.2 दो-ब-दो (face to face); fn.3 लश्कर (army); fn.4 मस्त",
        "lines_dev": [
            "हरिजनु कीन हटे, प्रेम प्रीति विसाह खों,",
            "सूरमो जां सन्मुख लड़े, संसो सभु सटे,",
            "मारे नाना दल खे, कलिपत सभ कटे,",
            "सहजी सोव कटे, सामी मन मवास खों।",
        ],
        "lines_roman": [
            "harijanu kīna haṭe, prema prīti visāha khoṁ,",
            "sūramo jāṁ sanmukha laṛe, saṁso sabhu saṭe,",
            "māre nānā dala khe, kalipata sabha kaṭe,",
            "sahajī sova kaṭe, sāmī mana mavāsa khoṁ.",
        ],
        "hi": [
            "हरिजन प्रेम, प्रीति और विश्वास के मार्ग से कभी पीछे नहीं हटता;",
            "शूरवीर की तरह आमने-सामने लड़कर वह सारा संदेह दूर फेंक देता है।",
            "वह मन की अनेक सेनाओं को परास्त कर सभी कल्पनाएँ काट डालता है,",
            "और सामी कहते हैं, सहज ही मदमस्त मन रूपी गढ़ (मवास) को जीत लेता है।",
        ],
        "en": [
            "God's servant never retreats from love, affection, and trust;",
            "Fighting face to face like a warrior, they toss aside all doubt.",
            "Routing the mind's many legions and slicing every fantasy,",
            "They easily subdue, says Saami, the stubborn stronghold of the mind.",
        ],
        "poetic_hi": (
            "हरिजन प्रेम-परतीति के पथ से कदे न हटे,\n"
            "शूरवीर ज्यों सन्मुख लड़े, सारा संसो झट सटे;\n"
            "काट कल्पना-दल सारे, ले सहज ही जीत—\n"
            "मस्त मन के किले को सामी कर दे भय-रहीत।"
        ),
        "poetic_en": (
            "God's servant never backs away from love and steady faith,\n"
            "Like some bold soldier, facing doubt, they shatter every wraith.\n"
            "The phantom armies scatter fast, illusions split in two—\n"
            "They take the rebel fortress of the mind, says Saami, through."
        ),
        "explanation_hi": "आध्यात्मिक वीरता का युद्ध बाहर किसी और से नहीं, अपने ही चंचल मन की सेनाओं से लड़ा जाता है।",
        "explanation_en": "Real heroism fights face to face against doubt and the runaway armies of one's own mind.",
    },
    {
        "uid": "saami_bhakti_be_011",
        "sloka_num": 41,
        "orig_sloka_num": 11,
        "sub_section": "Bhakti (Be)",
        "book_page": 14,
        "pdf_page": 523,
        "variants_note": "fn.5 बाग़ खिजाँ = वीरान; fn.6 अर्ज़; fn.7 दाप/धप (hope); fn.8 पसंद पोआं",
        "lines_dev": [
            "ॾिसी बाग खिजाँ, आराणीअ अरदास की,",
            "खाविंद बुधु बांहें जूं, आहे भरियूं अरजां,",
            "अठई पहर अंदर में, तो तुंहींजी दाव दजां,",
            "सामी तॾी सज्जण, जॾहीं परची करें पांहिंजो।",
        ],
        "lines_roman": [
            "ɗisī bāga khijāṁ, ārāṇīa aradāsa kī,",
            "khāviṁda budhu bāṁheṁ jūṁ, āhe bhariyūṁ arajāṁ,",
            "aṭhaī pahara aṁdara meṁ, to tuṁhīṁjī dāva dajāṁ,",
            "sāmī taɗī sajjaṇa, jaɗhīṁ paracī kareṁ pāṁhiṁjo.",
        ],
        "hi": [
            "उपवन को पतझड़ में मुरझाया देख माली (साधक) ने यह अरदास की:",
            "हे स्वामी! अपनी सेविका की आर्त पुकार और प्रार्थना सुन लो;",
            "आठों पहर मेरे भीतर बस तुम्हारा ही आसरा और तड़प जल रही है—",
            "सामी कहते हैं, मुझे तभी चैन (भलाई) मिले जब तू रीझकर मुझे अपना बना ले!",
        ],
        "en": [
            "Seeing the garden turning dry in autumn, the gardener pleaded:",
            "Master, hear Your servant's prayer rising from aching sighs!",
            "Across all eight watches inside, my lone hope burns only for You—",
            "I prosper only, says Saami, when You turn kindly and claim me as Yours!",
        ],
        "poetic_hi": (
            "पतझड़ में उजड़ा बाग देख, आराणी ने की अरदास,\n"
            "ख़ाविंद सुन लो दासी की, भरी आह भरी आस;\n"
            "आठों पहर भीतर मेरे बस तेरी ही इक चाह—\n"
            "सामी तब ही सँवरूँ जब तू रीझ पकड़े बाँह।"
        ),
        "poetic_en": (
            "Seeing the garden bleached by autumn, the keeper raised a cry:\n"
            "O Master, hear Your servant's plea, each whispered tear and sigh.\n"
            "Through all eight watches in my breast only Your hope burns on—\n"
            "I blossom only when You smile and call this wanderer home."
        ),
        "explanation_hi": "भक्त का सबसे विनम्र स्वर: सूखे बगीचे में माली की तरह बिना किसी दंभ के प्रभु से अपना लेने की प्रार्थना।",
        "explanation_en": "Like a gardener begging rain for a parched orchard, humility opens the heart straight to grace.",
    },
    {
        "uid": "saami_bhakti_be_012",
        "sloka_num": 42,
        "orig_sloka_num": 12,
        "sub_section": "Bhakti (Be)",
        "book_page": 14,
        "pdf_page": 523,
        "variants_note": "Part 2 Bhakti (Be) #12",
        "lines_dev": [
            "लूं लूं जापु जपिनि, मिली भगत भगवंत जा,",
            "तनि तापनि जी ताप में, सामी कीन अचनि,",
            "भेडु कढी भरपूर थी, कलिपत कंधि कचिनि,",
            "सदा रगे रचनि, मिली करे महबूब सां।",
        ],
        "lines_roman": [
            "lūṁ lūṁ jāpu japini, milī bhagata bhagavaṁta jā,",
            "tani tāpani jī tāpa meṁ, sāmī kīna acani,",
            "bheḍu kaḍhī bharapūra thī, kalipata kaṁdhi kacini,",
            "sadā rage racani, milī kare mahabūba sāṁ.",
        ],
        "hi": [
            "भगवान के भक्त मिलकर रोम-रोम से अजपा-जाप करते रहते हैं;",
            "सामी कहते हैं, वे दैहिक-मानसिक तीनों तापों की आँच में कभी नहीं आते।",
            "अंतर का भेद मिटाकर वे पूर्ण हो जाते हैं और कल्पनाओं की दीवारें ढह जाती हैं,",
            "वे सदा प्रियतम से मिलकर उन्हीं के प्रेम-रंग में रचे-बसे रहते हैं।",
        ],
        "en": [
            "Gathered together, God's devotees hum the Name through every pore;",
            "They never step inside the scorch of the threefold worldly fevers, says Saami.",
            "Pulling out duality, they stand full as imagined walls crumble—",
            "Steeped forever in union, glowing with the Beloved's hue.",
        ],
        "poetic_hi": (
            "रोम-रोम से जाप जपें मिल भगत भगवंत के,\n"
            "तीन ताप की आँच में सामी वे कतई न आएँ;\n"
            "भेद निकाल भरपूर हुए, कल्पनाएँ सब ढह गईं—\n"
            "महबूब संग मिल सदा उसी के रंग में रच जाएँ।"
        ),
        "poetic_en": (
            "Through every pore the lovers hum the Name in quiet choir,\n"
            "Untouched, says Saami, by the scorch of threefold earthly fire.\n"
            "Division cleared, they stand complete while phantom walls give way—\n"
            "Forever tinted by the Friend inside unbroken day."
        ),
        "explanation_hi": "तीन ताप (आध्यात्मिक, आधिदैविक, आधिभौतिक) वहीं तक सताते हैं जहाँ तक मन में भेद और कल्पना बनी रहती है।",
        "explanation_en": "When prayer saturates every pore, even the three classic fevers of existence lose their grip.",
    },
    {
        "uid": "saami_bhakti_be_013",
        "sloka_num": 43,
        "orig_sloka_num": 13,
        "sub_section": "Bhakti (Be)",
        "book_page": 15,
        "pdf_page": 524,
        "variants_note": "Part 2 Bhakti (Be) #13",
        "lines_dev": [
            "लूं लूं जापु जपे, बिना भेद भरम जे,",
            "कलिपत कढी जीअ जी, अविदिया पाड़ पटे,",
            "साखी ॾिसी सभ में, कंहिं सां कीन तपे,",
            "सामी सदा टपे, पुनी पांहिंजे शश जे।",
        ],
        "lines_roman": [
            "lūṁ lūṁ jāpu jape, binā bheda bharama je,",
            "kalipata kaḍhī jīa jī, avidiyā pāṛa paṭe,",
            "sākhī ɗisī sabha meṁ, kaṁhiṁ sāṁ kīna tape,",
            "sāmī sadā ṭape, punī pāṁhiṁje śaśa je.",
        ],
        "hi": [
            "जो बिना भेद और भरम के रोम-रोम से जाप करता है,",
            "वह मन से कल्पना निकालकर अविद्या की जड़ ही उखाड़ फेंकता है।",
            "सबमें एक ही साक्षी को देखकर वह किसी पर क्रोध से नहीं तपता,",
            "सामी कहते हैं, वह सदा अपने शीतल आत्म-चंद्रमा की पुण्य छाया में तृप्त रहता है।",
        ],
        "en": [
            "Who chants through every pore, clean of duality and doubt,",
            "Pulls fantasy out of the heart and uproots ignorance completely.",
            "Seeing the single Witness in all, they flare in anger at no one—",
            "Living serene, says Saami, under their own inner moon's cool light.",
        ],
        "poetic_hi": (
            "बिन भेद-भरम जो रोम-रोम जाप जपे नित,\n"
            "कलिप निकाले जी से, उखाड़े अविद्या की जड़;\n"
            "सबमें साखी देख के किसी से न तपे कदे—\n"
            "सामी शीतल आत्म-चंद की छाँव में रहे सदा मद।"
        ),
        "poetic_en": (
            "Who breathes the Name through every pore, untroubled by deceit,\n"
            "Extracts all fantasy and rips out ignorance's root.\n"
            "One Witness seen in every face leaves anger out of room—\n"
            "Forever cool, says Saami, underneath the inner moon."
        ),
        "explanation_hi": "भीतर समदृष्टि जगे तो क्रोध (तपिश) बुझता है और आत्मा का चंद्रमा शीतल शांति बरसाता है।",
        "explanation_en": "Realizing the same Witness everywhere cools anger into tranquil moonlight.",
    },
    {
        "uid": "saami_bhakti_be_014",
        "sloka_num": 44,
        "orig_sloka_num": 14,
        "sub_section": "Bhakti (Be)",
        "book_page": 15,
        "pdf_page": 524,
        "variants_note": "apparatus: 'जंहिंखे (गिया)', 'तंहिंखे (गिया)'",
        "lines_dev": [
            "भगति ॾिनी भगवान, जन खे परची पांहिंजी,",
            "तन सामी सभई किया, जप तप दान इस्नान,",
            "राज भोग सुख सरग जे, इच्छा रखिनि कान,",
            "रहनि मंझि जहान, सदा अलेप कंवल जां।",
        ],
        "lines_roman": [
            "bhagati ɗinī bhagavāna, jana khe paracī pāṁhiṁjī,",
            "tana sāmī sabhaī kiyā, japa tapa dāna isnāna,",
            "rāja bhoga sukha saraga je, icchā rakhini kāna,",
            "rahani maṁjhi jahāna, sadā alepa kaṁvala jāṁ.",
        ],
        "hi": [
            "प्रसन्न होकर भगवान ने जिन जनों को अपनी भक्ति प्रदान की,",
            "सामी कहते हैं, उन्होंने मानो सभी जप, तप, दान और तीर्थ-स्नान पूरे कर लिए।",
            "वे राज-पाट, भोग या स्वर्ग के सुखों की तनिक भी इच्छा नहीं रखते,",
            "और संसार में रहते हुए भी सदा कमल के पत्ते की तरह अलिप्त रहते हैं।",
        ],
        "en": [
            "To whom God gladly granted devotion out of free grace,",
            "Have already fulfilled, says Saami, all chanting, penance, charity, and sacred baths.",
            "Harboring no wish for thrones, luxuries, or heavenly comforts,",
            "They live inside the world spotless as a lotus leaf.",
        ],
        "poetic_hi": (
            "रीझ के जिनको भगति प्रभु ने आप दई,\n"
            "सामी जप-तप-दान-स्नान सब पूरे हो गए तहीं;\n"
            "राज-भोग औ सरग सुख की तनिक न इच्छा धरें—\n"
            "जग भीतर भी कमल के पत्ते ज्यों अलेप रहें।"
        ),
        "poetic_en": (
            "To whom the Lord has gladly poured devotion's quiet grace,\n"
            "All penance, gifts, and pilgrimage are summed in that embrace.\n"
            "No throne or shiny paradise attracts a lingering stare—\n"
            "They ride the pond like lotus leaves, unspotted everywhere."
        ),
        "explanation_hi": "सच्ची भक्ति में सभी बाह्य कर्मकांड स्वतः समा जाते हैं—भक्त स्वर्ग की भी कामना नहीं करता।",
        "explanation_en": "Sincere bhakti completes every outer ritual at once and leaves heaven-chasing behind.",
    },
    {
        "uid": "saami_bhakti_be_015",
        "sloka_num": 45,
        "orig_sloka_num": 15,
        "sub_section": "Bhakti (Be)",
        "book_page": 15,
        "pdf_page": 524,
        "variants_note": "Part 2 Bhakti (Be) #15",
        "lines_dev": [
            "भगति ॾिनी भगवान, जंहिंखे परची पांहिंजी,",
            "तंहिं सामी सभई किया, जप तप दान इस्नान,",
            "जनम मरण सुख दुख जे, कलिपत रखी कान,",
            "इअं वेद पुराण, चवनि वेद विचार सां।",
        ],
        "lines_roman": [
            "bhagati ɗinī bhagavāna, jaṁhiṁkhe paracī pāṁhiṁjī,",
            "taṁhiṁ sāmī sabhaī kiyā, japa tapa dāna isnāna,",
            "janama maraṇa sukha dukha je, kalipata rakhī kāna,",
            "iaṁ veda purāṇa, cavani veda vicāra sāṁ.",
        ],
        "hi": [
            "प्रभु ने प्रसन्न होकर जिसे अपनी भक्ति का वरदान दिया,",
            "सामी कहते हैं, उसने सारे जप, तप, दान और स्नान साध लिए।",
            "वह जन्म-मरण और सुख-दुख के सभी मानसिक भ्रम छोड़ देता है—",
            "वेद और पुराण भी यही बात गहन तत्व-विचार सहित कहते हैं।",
        ],
        "en": [
            "Whoever gladly received devotion directly from God,",
            "Has fulfilled, says Saami, every chant, austerity, gift, and ritual bath.",
            "Keeping zero mental fiction about birth, death, pleasure, or pain—",
            "This very truth the Vedas and Puranas declare with clear reflection.",
        ],
        "poetic_hi": (
            "रीझ के प्रभु ने जिसको भक्ति का दान दिया,\n"
            "सामी जप-तप-दान-स्नान सब उसने साध लिया;\n"
            "जनम-मरण औ सुख-दुख की कल्पना रही न कोय—\n"
            "वेद-पुरान विचार कर यही साखी कहें दोय।"
        ),
        "poetic_en": (
            "Who won devotion freely from the smiling Lord of grace,\n"
            "Has finished every penance, vow, and bath in one embrace.\n"
            "Birth, death, delight, and sorrow lose their painted fantasy—\n"
            "Veda and Purana join to vouch this clarity."
        ),
        "explanation_hi": "भक्ति केवल भावुकता नहीं; वह वेद-पुराण के ज्ञान की तरह जन्म-मरण के भ्रम को भी मिटा देती है।",
        "explanation_en": "Genuine devotion pairs directly with Vedantic inquiry to shatter birth-and-death illusions.",
    },
    {
        "uid": "saami_bhakti_be_016",
        "sloka_num": 46,
        "orig_sloka_num": 16,
        "sub_section": "Bhakti (Be)",
        "book_page": 16,
        "pdf_page": 525,
        "variants_note": "Part 2 Bhakti (Be) #16",
        "lines_dev": [
            "भगति ॾिनी भगवान, जन खे परची पांहिंजी,",
            "से पीअनि पीआरिन प्रेम रसु, नेही निरअभिमान,",
            "सामी साध संगति रे, बी सुध रखिनि कान,",
            "रहनि मंझि जहान, सदा नियारा नभ जां।",
        ],
        "lines_roman": [
            "bhagati ɗinī bhagavāna, jana khe paracī pāṁhiṁjī,",
            "se pīani pīārina prema rasu, nehī niraabhimāna,",
            "sāmī sādha saṁgati re, bī sudha rakhini kāna,",
            "rahani maṁjhi jahāna, sadā niyārā nabha jāṁ.",
        ],
        "hi": [
            "जिन्हें भगवान ने रीझकर अपनी भक्ति सौंप दी,",
            "वे निरभिमानी प्रेमी सदा प्रेम-रस पीते और पिलाते रहते हैं।",
            "सामी कहते हैं, साधु-संगत के बिना उन्हें किसी और चीज़ की सुध नहीं रहती,",
            "और वे संसार में रहकर भी आकाश की तरह सदा न्यारे-अलिप्त रहते हैं।",
        ],
        "en": [
            "Those whom God gladly blessed with devotion,",
            "Humble lovers, sip and share the sweetness of love.",
            "Beyond good company, says Saami, they hold no other craving—",
            "Dwelling inside the world detached and clear as the open sky.",
        ],
        "poetic_hi": (
            "रीझ के जिनको भगति प्रभु ने आप दई,\n"
            "निरभिमानी नेही वे प्रेम-रस पीवें-पिलावें नित ही;\n"
            "साधु-संगति बिन सामी दूजी सुध न रखें कोय—\n"
            "जग में बसते पर आकाश ज्यों न्यारे ही होय।"
        ),
        "poetic_en": (
            "Whom God has warmly handed the bright jewel of devotion,\n"
            "Humble friends, they drink and pass love's quiet potion.\n"
            "No craving stirs outside good company, says Saami, bold and high—\n"
            "They live within the city yet detached as open sky."
        ),
        "explanation_hi": "'नियारा नभ जां'—आकाश हर चीज़ को अपने भीतर समेटता है फिर भी किसी से मैला नहीं होता।",
        "explanation_en": "Sky holds clouds, smoke, and birds without getting stained—that is the saint's poise in the world.",
    },
    {
        "uid": "saami_bhakti_be_017",
        "sloka_num": 47,
        "orig_sloka_num": 17,
        "sub_section": "Bhakti (Be)",
        "book_page": 16,
        "pdf_page": 525,
        "variants_note": "Part 2 Bhakti (Be) #17",
        "lines_dev": [
            "भगति ॾिनी भगवान, जन खे परची पांहिंजी,",
            "सामी तनि संतन जी, मुशकिल थिए आसान,",
            "काया माया कुल जी, कलिपत रखिनि कान,",
            "रहनि मंझि जहान, सदा अलेप आकाश जां।",
        ],
        "lines_roman": [
            "bhagati ɗinī bhagavāna, jana khe paracī pāṁhiṁjī,",
            "sāmī tani saṁtana jī, muśakila thie āsāna,",
            "kāyā māyā kula jī, kalipata rakhini kāna,",
            "rahani maṁjhi jahāna, sadā alepa ākāśa jāṁ.",
        ],
        "hi": [
            "भगवान ने प्रसन्न होकर जिन्हें अपनी भक्ति प्रदान की,",
            "सामी कहते हैं, उन संतों की हर कठिन घड़ी सहज ही आसान हो जाती है।",
            "वे काया, माया और कुल-वंश के किसी भी भ्रम को मन में नहीं रखते,",
            "और संसार में रहते हुए भी आकाश की तरह सदा अलेप बने रहते हैं।",
        ],
        "en": [
            "Those whom God joyfully graced with devotion,",
            "Find every knotted hardship turning effortless, says Saami.",
            "Keeping zero illusion about body, wealth, or family pride,",
            "They live inside the world untouched as the spotless sky.",
        ],
        "poetic_hi": (
            "रीझ के जिनको भगति स्वयं दई भगवान,\n"
            "सामी उन संतन की मुश्किल हो जाए आसान;\n"
            "काया, माया, कुल-गौरव का भ्रम न रखत कोय—\n"
            "जग में रह के भी आकाश ज्यों सदा अलेप होय।"
        ),
        "poetic_en": (
            "Whom God has warmly blessed with devotion's steady light,\n"
            "Every tangled crisis smooths and opens in their sight.\n"
            "Free of body, clan, and maya's borrowed pedigree—\n"
            "They move across the world unstained as sky above the sea."
        ),
        "explanation_hi": "काया, माया और कुल का झूठा अभिमान हटते ही जीवन की बड़ी से बड़ी कठिनाई हल्की हो जाती है।",
        "explanation_en": "Drop illusions around body, money, and pedigree—hard knots unravel almost by themselves.",
    },
    {
        "uid": "saami_bhakti_be_018",
        "sloka_num": 48,
        "orig_sloka_num": 18,
        "sub_section": "Bhakti (Be)",
        "book_page": 16,
        "pdf_page": 525,
        "variants_note": "Part 2 Bhakti (Be) #18",
        "lines_dev": [
            "भगति ॾिनी भगवान, जन खे परची पांहिंजी,",
            "सहजे थिया सामी चए, से नेही निरबाण,",
            "जनम मरण दुख सुख जी, कलिपत करिनि कान,",
            "रहनि मंझि जहान, सदा अलेप आकाश जां।",
        ],
        "lines_roman": [
            "bhagati ɗinī bhagavāna, jana khe paracī pāṁhiṁjī,",
            "sahaje thiyā sāmī cae, se nehī nirabāṇa,",
            "janama maraṇa dukha sukha jī, kalipata karini kāna,",
            "rahani maṁjhi jahāna, sadā alepa ākāśa jāṁ.",
        ],
        "hi": [
            "भगवान ने प्रसन्न होकर जिन जनों को अपनी भक्ति दे दी,",
            "वे प्रेमी सहज ही, सामी कहते हैं, निर्वाण-पद को प्राप्त हो गए।",
            "वे जन्म-मरण और दुख-सुख की कोई भी झूठी कल्पना नहीं करते,",
            "और जगत के भीतर रहते हुए भी आकाश की तरह सदा अलेप रहते हैं।",
        ],
        "en": [
            "Those whom God freely gifted with devotion,",
            "Became lovers effortlessly liberated, says Saami.",
            "Fabricating no worries over birth, death, grief, or gain,",
            "They dwell inside the world pure and untouched as the sky.",
        ],
        "poetic_hi": (
            "रीझ के प्रभु ने जिनको भक्ति अपनी देई,\n"
            "सहज ही निरबान हुए सामी वे सच्चे नेही;\n"
            "जनम-मरण औ दुख-सुख की कलिप करें न मान—\n"
            "जग में बसते सदा अलेप ज्यों निर्मल आसमान।"
        ),
        "poetic_en": (
            "To whom the Lord has smiled and passed devotion's quiet key,\n"
            "They step into release with ease, affectionate and free.\n"
            "Untangled from imagined woes of birth, decay, and sigh—\n"
            "They walk through noisy crowds untouched as clear, unclouded sky."
        ),
        "explanation_hi": "मुक्ति के लिए जंगल भागना आवश्यक नहीं—संसार में रहते हुए कल्पना-शून्य होना ही आकाशवत् अलिप्तता है।",
        "explanation_en": "Liberation doesn't require hiding in caves; releasing mental fictions gives sky-like freedom right here.",
    },
    {
        "uid": "saami_bhakti_be_019",
        "sloka_num": 49,
        "orig_sloka_num": 19,
        "sub_section": "Bhakti (Be)",
        "book_page": 17,
        "pdf_page": 526,
        "variants_note": "Part 2 Bhakti (Be) #19",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "जन खे ॾिनी सतगुरूअ, मध भरी महब्बत,",
            "सामी माणिन सहज सुखु, कटी सभ कलिपत,",
            "रहनि मंझि जगत, सदा अलेप आकाश जां।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "jana khe ɗinī satagurūa, madha bharī mahabbata,",
            "sāmī māṇina sahaju sukhu, kaṭī sabha kalipata,",
            "rahani maṁjhi jagata, sadā alepa ākāśa jāṁ.",
        ],
        "hi": [
            "भाग्यशाली भक्त फिर किसी दूसरे द्वार की ओर नहीं भटकते,",
            "जिन्हें सतगुरु ने मधुर मस्ती से भरी प्रेम-भक्ति प्रदान की।",
            "सब कल्पनाएँ काटकर, सामी कहते हैं, वे सहज सुख का आनंद भोगते हैं,",
            "और इस जगत में रहते हुए भी आकाश की भाँति सदा अलिप्त रहते हैं।",
        ],
        "en": [
            "Blessed devotees never turn aside toward a second door,",
            "Whom the Guru gave love brimming like sweet nectar-wine.",
            "Slicing all illusion, says Saami, they live in natural joy—",
            "Dwelling in the world untouched as the vast open sky.",
        ],
        "poetic_hi": (
            "धन्य भगत न मुड़ते कभी दूजे द्वारे पास,\n"
            "जिन्हें सतगुरु से मिली मधुरी प्रेम-मिठास;\n"
            "सारी कल्पना काट के सामी माणें सहज सुख—\n"
            "जग में अलेप आकाश ज्यों, तनिक न आवत दुख।"
        ),
        "poetic_en": (
            "No rival lure can bend the heart once love is steeped in wine,\n"
            "The Guru poured a honeyed cup that keeps the spirit fine.\n"
            "All fantasies trimmed clean away, ease greets each morning eye—\n"
            "Living right among us all, unstained as open sky."
        ),
        "explanation_hi": "'मध भरी महब्बत'—प्रेम कोई सूखी साधना नहीं, बल्कि सद्गुरु से प्राप्त मधुर जीवन-रस है।",
        "explanation_en": "Saami calls the Guru's gift 'honey-filled love'—bhakti as sweetness, never grim austerity.",
    },
]
