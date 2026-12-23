#!/usr/bin/env python3
"""Batch 5.3a: Murkha #1-21 (san_0570.pdf pp.80-86, book pp.65-71).

Adds Chapter 7 ('murkha', UID 'saami_ang_07_murkha', id=7).
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "murkha"
CHAPTER_UID = "saami_ang_07_murkha"

CHAPTER_META = {
    "uid": "saami_ang_07_murkha",
    "genre": "murkha",
    "genre_label": "मूरख (अलिफ़/बे)",
    "id": 7,
    "title": "मूरख प्रकरण 1: अमोलकु आहे, माणकु देही दीप रतनु",
    "theme": "मूढ़ मन की चेतावनी, मानव-जन्म का मूल्य और विवेक (भाग 1, श्लोक 1–21)",
    "theme_en": "Warnings to the Deluded Mind and Value of Human Birth (Part 1, Slokas 1–21)",
    "tags": ["murkha", "chetavni", "advaita", "human-birth", "satguru", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 65–71 (PDF pp. 80–86), Murkha #1–21",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (मूरख प्रकरण, श्लोक 1–21)\n"
        "1. **अमोलक माणक और अमृत-विष का उलटफेर (1–6)**: इस देह में अमूल्य आत्म-मणि छिपा है, फिर भी मूढ़ मन अमृत छोड़कर विष खाता है और खारे कल्लर में कौड़ियाँ बटोरता है।\n"
        "2. **घर में राम, बाहर तलाश (7–12)**: 'घर में रामु वसे'—सामी का यह अमर सूत्र याद दिलाता है कि दसों दिशाओं में जप-तप और भटकाव व्यर्थ है जब तक भीतर की आँख न खुले।\n"
        "3. **हीरे की हानि और मकड़ी का जाल (13–21)**: जैसे मकड़ी अपने ही जाले में फँसती है, वैसे ही मूर्ख कल्पना की फाँस में अटककर मानव-जन्म का अनमोल हीरा कंकड़-काँच के बदले गँवा देता है। सतसंग ही वह जौहरी-शाला है जहाँ असली हीरे की पहचान लौटती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_murkha_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Murkha",
        "book_page": 65,
        "pdf_page": 80,
        "variants_note": "gl. अमोलकु = बेबहा; दीपु = चमकदार/चिंतामणि रत्न; विख = ज़हर; var. देह (को)",
        "lines_dev": [
            "अमोलकु आहे, माणकु देही दीप रतनु,",
            "कूनियूं कौड़ कलर में, थो मूरखु मिलाई,",
            "अमिरतु छॾी हथ मों, विरसी विख खाई,",
            "मुंहं मड़हीअ पाई, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "amolaku āhe, māṇaku dehī dīpa ratanu,",
            "kūniyūṁ kauṛa kalara meṁ, tho mūrakhu milāī,",
            "amiratu chaɗī hatha moṁ, virasī vikha khāī,",
            "muṁhaṁ maṛahīa pāī, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "इस शरीर में अत्यंत अमूल्य चमकदार मणि-रत्न (आत्मा) विद्यमान है,",
            "पर मूर्ख खारी मिट्टी (कल्लर) में कौड़ियाँ बटोरकर उसे मिला देता है,",
            "हाथ में आए अमृत को छोड़कर वह क्रोधित-खिन्न होकर विष खाता है,",
            "मिट्टी की झोपड़ी (देह) में मुँह डाले सामी उसे कुछ भी नहीं दिखता।",
        ],
        "en": [
            "A priceless, blazing gem-ruby rests inside this very body,",
            "Yet the fool mixes it away chasing cowrie-shells in salty dust,",
            "Dropping nectar from his hand, he sourly swallows poison—",
            "Face buried inside a hut of clay, says Saami, he sees nothing at all.",
        ],
        "poetic_hi": (
            "इस तन में अमोलक माणक-दीप रतन है,\n"
            "पर मूर्ख खारी मिट्टी में कौड़ियाँ बटोरता फिरे;\n"
            "हाथ का अमृत छोड़ रूठकर विष खाता है—\n"
            "देह-झोपड़ी में मुँह छिपा सामी कुछ न दिखता है!"
        ),
        "poetic_en": (
            "A priceless ruby glows inside this very mortal frame,\n"
            "Yet the fool hunts dull cowrie-shells out on the salty plain.\n"
            "Dropping nectar from his palm, he turns to swallow gall—\n"
            "Face buried in a hut of clay, blind to it all."
        ),
        "explanation_hi": "'मूरख' प्रकरण का आरंभ ही चेतावनी से होता है—मनुष्य के पास चिंतामणि जैसा अमूल्य आत्म-रत्न है, पर वह कौड़ियों के पीछे उसे भुलाए बैठा है।",
        "explanation_en": "Opening Murkha, Saami confronts the tragedy of swapping a priceless inner ruby for cowrie-shells scattered in barren dust.",
    },
    {
        "uid": "saami_murkha_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Murkha",
        "book_page": 65,
        "pdf_page": 80,
        "variants_note": "gl. नालितु = द्वैत; अवधूते = वैरागी/संत; var. पाणु (को)",
        "lines_dev": [
            "अण हूंदी रांदि रची, नाराइण नालितु जी,",
            "तंहिं में मुआ कीतरा, मूरख लोक पची,",
            "पांदु कठी पधरी कई, कंहिं अवधूत अची,",
            "जंहिंके समुझ सची, सामी ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "aṇa hūṁdī rāṁdi racī, nārāiṇa nālitu jī,",
            "taṁhiṁ meṁ muā kītarā, mūrakha loka pacī,",
            "pāṁdu kaṭhī padharī kaī, kaṁhiṁ avadhūta acī,",
            "jaṁhiṁke samujha sacī, sāmī ɗinī satigurūa.",
        ],
        "hi": [
            "नारायण ने द्वैत-भाव की यह अस्तित्वहीन लीला (खेल) रच दी है,",
            "उसी में उलझकर और खपकर कितने ही मूर्ख लोग मर गए,",
            "किसी आए हुए अवधूत ने आवरण हटाकर रास्ता साफ़-स्पष्ट कर दिया,",
            "जिसे, सामी कहते हैं, सतगुरु ने सच्ची समझ प्रदान की।",
        ],
        "en": [
            "Narayana staged this un-existent game of seeming twoness,",
            "In which countless foolish folk wore themselves to death,",
            "Until some wandering avadhut cleared the path wide open—",
            "Endowed with true understanding, says Saami, by the perfect Guru.",
        ],
        "poetic_hi": (
            "द्वैत की अनहोनी रास नारायण ने रच डाली,\n"
            "जिसमें उलझ कितने ही मूर्खों ने जान गँवा डाली;\n"
            "किसी अवधूत ने आकर राह साफ़-सुथरी कर दी—\n"
            "सामी! जिसे सतगुरु ने सच्ची समझ दे डाली!"
        ),
        "poetic_en": (
            "God staged an unreal pastime painted in seeming two,\n"
            "Where countless fools burned out their days chasing what never grew.\n"
            "One visiting avadhut swept the tangled trail wide clear—\n"
            "Blessed with real understanding from the Guru standing near."
        ),
        "explanation_hi": "'अवधूत' वह मुक्त संत है जो द्वैत की लीला से बाहर आकर दूसरों के लिए भी रास्ता स्पष्ट ('पधरी') कर देता है।",
        "explanation_en": "Stepping outside the game of duality, the realized avadhut makes the clear road plainly visible to seekers.",
    },
    {
        "uid": "saami_murkha_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Murkha",
        "book_page": 65,
        "pdf_page": 80,
        "variants_note": "gl. ओली = पर्दे में; दिसा = दिशाएँ; समरथु = बलवान/सर्वसमर्थ",
        "lines_dev": [
            "अविदिया जी ओली, मूरख पाणु विञाइयो,",
            "चरे जान चेतो छॾी, दह दिसा फोली,",
            "साखी समरथु सारु तो, घट घट मंझि बोली,",
            "सामी बुत खोली, तंहिंके ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "avidiyā jī olī, mūrakha pāṇu viñāiyo,",
            "care jāna ceto chaɗī, daha disā pholī,",
            "sākhī samarathu sāru to, ghaṭa ghaṭa maṁjhi bolī,",
            "sāmī buta kholī, taṁhiṁke ɗise kīnakī.",
        ],
        "hi": [
            "अविद्या के पर्दे में पड़कर मूर्ख ने अपना आपा खो दिया,",
            "पागल की भाँति होश छोड़कर वह दसों दिशाओं में ढूँढ़ता फिरता है,",
            "पर वह सर्वसमर्थ साक्षी तत्त्व तो हर घट के भीतर ही बोल रहा है—",
            "सामी कहते हैं, देह के भीतर झाँके बिना उसे कुछ भी नहीं दिखता।",
        ],
        "en": [
            "Behind the veil of ignorance the fool has lost himself,",
            "Ditching awareness like a madman, he searches all ten directions,",
            "Yet the mighty Witness speaks right inside every single heart—",
            "Opening this earthen body, says Saami, he still sees nothing at all.",
        ],
        "poetic_hi": (
            "अविद्या के पर्दे में मूर्ख ने आपा गँवा दिया,\n"
            "पागल सा सुध छोड़ दसों दिशाएँ छान लिया;\n"
            "समर्थ साक्षी तो हर घट के भीतर बोल रहा—\n"
            "तन-पिंजरा खोल सामी उसे कुछ न दिख रहा!"
        ),
        "poetic_en": (
            "Behind dark nescience's curtain the fool forgets his name,\n"
            "Ransacking all ten quarters like one maddened by a game.\n"
            "Yet the mighty Witness speaks straight inside every chest—\n"
            "Staring right through this frame of clay, he misses all the rest."
        ),
        "explanation_hi": "परमात्मा कहीं दस दिशाओं में छिपा नहीं—वह 'घट घट मंझि बोली' (हर हृदय के भीतर बोल रहा है), बस अविद्या का पर्दा आँख के आगे है।",
        "explanation_en": "Instead of scanning ten directions, listen inward: the Witness already speaks right inside every heart.",
    },
    {
        "uid": "saami_murkha_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Murkha",
        "book_page": 66,
        "pdf_page": 81,
        "variants_note": "gl. पलाली = घास काटने वाला; चानणो = चाँदनी/आत्मज्योति",
        "lines_dev": [
            "अविदिया पलाली, जोड़ी कचरो जीअ खे,",
            "वेठो पीर फ़क़ीर थी, मूरखु मवाली,",
            "आयो छॾियाईं कोनको, आसानो खाली,",
            "सामी सवाली, पाणु घुमे तो पिंडो।",
        ],
        "lines_roman": [
            "avidiyā palālī, joṛī kacaro jīa khe,",
            "veṭho pīra faqīra thī, mūrakhu mavālī,",
            "āyo chaɗiyāīṁ konako, āsāno khālī,",
            "sāmī savālī, pāṇu ghume to piṁḍo.",
        ],
        "hi": [
            "अविद्या ने घास-कचरे जैसा व्यर्थ बोझ जीव के लिए इकट्ठा कर दिया,",
            "यह मदमस्त मूर्ख बाहरी पीर-फ़क़ीर बनकर बैठ जाता है,",
            "कोई भी सच्चा अनुभव उसके आसन पर आया नहीं—भीतर से वह खाली है,",
            "सामी कहते हैं, याचक बनकर वह केवल अपने ही देह-अहं में चक्कर लगाता रहता है।",
        ],
        "en": [
            "Ignorance gathered a heap of chaff and rubbish for the soul,",
            "Yet the swaggering fool sits playing pir and fakir,",
            "No living realization ever graced his seat—it stays hollow,",
            "Begging, says Saami, he circles endlessly around his own body.",
        ],
        "poetic_hi": (
            "अविद्या ने कचरा जोड़ जीव पर लाद दिया,\n"
            "बहरूपिया मूर्ख पीर-फ़क़ीर बन बैठ गया;\n"
            "भीतर आसन खाली रहा, कोई सच्चा न आया—\n"
            "सामी! भिखारी बन खुद अपने ही गिर्द घूमा!"
        ),
        "poetic_en": (
            "Ignorance stacked dry chaff and clutter round the soul,\n"
            "While the cocky fool plays saint and puts on a beggar's cowl.\n"
            "His inner seat stays bare, unvisited by Truth—\n"
            "Circling his own body, a beggar still in truth."
        ),
        "explanation_hi": "बाहरी वेश (पीर-फ़क़ीर का चोला) पहन लेने से खाली आसन नहीं भरता; अहंकार के रहते साधक भीतर से याचक ही बना रहता है।",
        "explanation_en": "Putting on saintly robes cannot fill an empty heart; ego leaves even a costumed ascetic circling as a beggar.",
    },
    {
        "uid": "saami_murkha_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Murkha",
        "book_page": 66,
        "pdf_page": 81,
        "variants_note": "var. छॾियान (गर, गिया); परची (को); तॾहीं (गिया, को); जॾहीं (गिया, को)",
        "lines_dev": [
            "रची मन खललु, फाहीअ फातो पाणहीं,",
            "सामी समुझे कीनकी, मूरखु माया झलु,",
            "सांति न पाए मिरग जान, ॾिसी मिरगही जलु,",
            "तॾी थिए अचलु, जॾी परची ॾिसे पाण खे।",
        ],
        "lines_roman": [
            "racī mana khalalu, phāhīa phāto pāṇahīṁ,",
            "sāmī samujhe kīnakī, mūrakhu māyā jhalu,",
            "sāṁti na pāe miraga jāna, ɗisī miragahī jalu,",
            "taɗī thie acalu, jaɗī paracī ɗise pāṇa khe.",
        ],
        "hi": [
            "मन में उपद्रव (खलल) रचकर जीव अपने ही आप फंदे में फँस गया,",
            "सामी कहते हैं, मूर्ख माया के उस छल को बिल्कुल नहीं समझता,",
            "मृगतृष्णा का जल देखकर हिरण की भाँति उसे कभी शांति नहीं मिलती,",
            "वह तभी अचल-स्थिर होता है जब परिचित होकर अपने आप को देख लेता है।",
        ],
        "en": [
            "Brewing turmoil in his mind, he snared himself in his own noose,",
            "The fool never grasps the trick of Maya, says Saami;",
            "Chasing mirage-water like a stag, he knows no peace—",
            "Steady only on the day he turns home to behold himself.",
        ],
        "poetic_hi": (
            "मन में खलल रचा खुद ही फंदे में फँसा,\n"
            "सामी! मूर्ख ने माया का छल न ज़रा समझा;\n"
            "मृगतृष्णा देख हिरन सा कभी न पाया चैन—\n"
            "अचल तभी हुआ जब खुद को पहचान देखा!"
        ),
        "poetic_en": (
            "Stirring turmoil in the mind, he steps into his own trap,\n"
            "Foolish before Maya's wave without a lucid gap.\n"
            "Like a stag chasing desert shimmer, rest never comes near—\n"
            "Still only when he knows himself and sees his true Self clear."
        ),
        "explanation_hi": "'मन खललु' (मन की अशांति) ही अपनी ही बुनी फाँस है। बाहर की दौड़ थमकर जब दृष्टि स्वयं पर लौटती है तभी अचल स्थिरता मिलती है।",
        "explanation_en": "Restless agitation builds its own trap. Real stillness arrives the instant attention turns home to the Self.",
    },
    {
        "uid": "saami_murkha_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Murkha",
        "book_page": 66,
        "pdf_page": 81,
        "variants_note": "gl. छाया = परछाईं; var. मञी (गर), पंहिंजी (गर)",
        "lines_dev": [
            "अण हूंदी माया, अविदिया करे सिध थी,",
            "मनी वेठो पाणहीं, पांहिंजा पराया,",
            "सामी जाणे जीअ सत, कलपित जी काया,",
            "दरख़त जी छाया, जाॻी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "aṇa hūṁdī māyā, avidiyā kare sidha thī,",
            "manī veṭho pāṇahīṁ, pāṁhiṁjā parāyā,",
            "sāmī jāṇe jīa sata, kalapita jī kāyā,",
            "darakhata jī chāyā, jāɠī ɗise kīnakī.",
        ],
        "hi": [
            "यह अस्तित्वहीन माया अविद्या के कारण ही सच्ची-सी सिद्ध हो गई,",
            "जीव स्वयं ही 'अपने' और 'पराये' का भेद मानकर बैठ गया,",
            "सामी कहते हैं, वह कल्पना से रची काया को ही सत्य जान बैठा,",
            "जैसे वृक्ष की छाया हो—जागने पर वह कुछ भी शेष नहीं दिखाई देती।",
        ],
        "en": [
            "Un-existent Maya turned seemingly real solely through ignorance,",
            "By himself the fool sits dividing 'my own' from 'stranger',",
            "Taking this fancied body for solid truth, says Saami—",
            "Like the shadow of a tree, vanishing once awake!",
        ],
        "poetic_hi": (
            "न होने वाली माया अविद्या से सच बन गई,\n"
            "आप ही जीव ने 'अपने-पराये' की लकीर खींच दी;\n"
            "कल्पित काया को ही सच्चा मान बैठा सामी—\n"
            "पेड़ की छाया सी है, जागे तो कुछ न रही!"
        ),
        "poetic_en": (
            "Unreal Maya grew solid solely through ignorance blind,\n"
            "Drawing sharp lines of 'mine' and 'theirs' across the trusting mind.\n"
            "Counting fancied clay as truth—wait till the light breaks free:\n"
            "It vanishes like afternoon shade beneath a quiet tree."
        ),
        "explanation_hi": "वृक्ष की छाया ('दरख़त जी छाया') वास्तविक नहीं होती पर धूप में बड़ी स्पष्ट दिखती है—उसी प्रकार कल्पना-जनित देह और अपना-पराया जागते ही मिट जाते हैं।",
        "explanation_en": "Sharp as a tree's shadow looks on sunny ground, you cannot pack it up or hold it. Body-identity fades just as quietly upon waking.",
    },
    {
        "uid": "saami_murkha_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Murkha",
        "book_page": 67,
        "pdf_page": 82,
        "variants_note": "gl. भूलो = भुल/धोखा; var. कंहिं (गिया, को); लजा (गर, गिया)",
        "lines_dev": [
            "अण हूंदो भूलो भरमु, मूरखु मनियो मति रे,",
            "न कंहिं ज़ोरु ज़ुलुमु कियो, न कंहिं लज शरमु,",
            "नितु कला काइ सिर ते, रखे न मन मरमु,",
            "जे करता करे करमु, त सामी का सुधि पवे।",
        ],
        "lines_roman": [
            "aṇa hūṁdo bhūlo bharamu, mūrakhu maniyo mati re,",
            "na kaṁhiṁ zoru zulumu kiyo, na kaṁhiṁ laja śaramu,",
            "nitu kalā kāi sira te, rakhe na mana maramu,",
            "je karatā kare karamu, ta sāmī kā sudhi pave.",
        ],
        "hi": [
            "बुद्धि के बिना मूर्ख ने अस्तित्वहीन भूल और भ्रम को सच मान लिया,",
            "इस पर न किसी ने ज़ोर-ज़ुल्म किया है और न उसे कोई संकोच-शर्म है,",
            "नित्य अपने सिर पर झूठे उपाय लादकर भी मन में विवेक-मर्म नहीं रखता—",
            "सामी कहते हैं, यदि कर्तार कृपा कर दे तो ही उसे कोई सुध आ सकती है।",
        ],
        "en": [
            "Senseless, the fool accepted unreal blunder and doubt as truth,",
            "Forced by no tyrant's hand, restrained by no shame at all;",
            "Piling daily schemes on his head without a trace of discernment—",
            "Only if the Creator sends grace, says Saami, can awareness dawn.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख ने झूठे भरम को सच मान लिया,\n"
            "न किसी ने ज़ुल्म किया, न इसे कोई शर्म रहा;\n"
            "नित बोझ सिर पर रखे, मन में मर्म न ज़रा—\n"
            "करतार कृपा करें सामी, तभी कोई सुध पड़े!"
        ),
        "poetic_en": (
            "Witless, the fool bowed down to unreal blunder as king—\n"
            "Forced by no cruel hand, held back by no shame's sting.\n"
            "Loading schemes upon his brow with zero depth inside—\n"
            "Till the Creator grants His grace, no clarity arrives."
        ),
        "explanation_hi": "हमें किसी बाहरी अत्याचारी ने बंधन में नहीं डाला—हमारी अपनी ही बेहोशी और विवेक-हीनता हमें फँसाती है। कृपा से ही पहली सुध जागती है।",
        "explanation_en": "No external tyrant forced delusion on us—only our own unexamined habit. Grace sparks the first quiet awakening.",
    },
    {
        "uid": "saami_murkha_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Murkha",
        "book_page": 67,
        "pdf_page": 82,
        "variants_note": "gl. ॻोली = खोजकर; मेहराणु = महासागर (अंतर्मन); पसे = देखे; famous 'घर में रामु वसे'",
        "lines_dev": [
            "घर में रामु वसे, बाहिर ॻोलिंदे जीअ नितु,",
            "पाई मुंहं मेहराण में, सामी कीन पसे,",
            "पांहिंजो पाणु फसे, तो मूरखु अविदिया फास में।",
        ],
        "lines_roman": [
            "ghara meṁ rāmu vase, bāhira ɠoliṁde jīa nitu,",
            "pāī muṁhaṁ meharāṇa meṁ, sāmī kīna pase,",
            "pāṁhiṁjo pāṇu phase, to mūrakhu avidiyā phāsa meṁ.",
        ],
        "hi": [
            "राम तो अपने ही घर (हृदय) में बसते हैं, पर जीव नित्य बाहर खोजता फिरता है,",
            "अंतर्मन के महासागर (मेहराण) में मुँह झुकाकर, सामी कहते हैं, वह कभी नहीं देखता,",
            "और इस तरह मूर्ख स्वयं ही अपने आप को अविद्या के फंदे में फँसा लेता है।",
        ],
        "en": [
            "Ram dwells inside the very house, yet daily the soul hunts outside,",
            "Never lowering its gaze into the inner ocean, says Saami—",
            "And so the fool tangles himself straight into ignorance's snare.",
        ],
        "poetic_hi": (
            "घर में राम बसें, जीव रोज़ बाहर खोजता है,\n"
            "भीतर के महासागर में कभी न झाँकता है;\n"
            "सामी! मूर्ख खुद ही अविद्या-फंदे में फँसता है!"
        ),
        "poetic_en": (
            "Ram abides right inside the house, yet daily we hunt outdoors,\n"
            "Never gazing down into the heart's own ocean shores—\n"
            "And so the fool traps his own foot inside the net he lores."
        ),
        "explanation_hi": "सिंधी संत काव्य का सुप्रसिद्ध पद—'मेहराण' (विशाल नदी/सागर) हमारे भीतर है। बाहर खोजने की आदत ही मूर्खता की मूल फाँस है।",
        "explanation_en": "'Meharāṇa' evokes the mighty Indus flooding inside the heart. Hunting outside while Ram lives indoors is the fool's simplest blunder.",
    },
    {
        "uid": "saami_murkha_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Murkha",
        "book_page": 67,
        "pdf_page": 82,
        "variants_note": "gl. दह = दस; दहे = तपाए/आज़ारे; paired with #8",
        "lines_dev": [
            "घर में रामु रहे, मूरखु ॻोले दह दिसा,",
            "जप तप साधन जोग में, सामी देह दहे,",
            "नाहक़ु ॾुखु सहे, तो पनी ॾेई पाण खे।",
        ],
        "lines_roman": [
            "ghara meṁ rāmu rahe, mūrakhu ɠole daha disā,",
            "japa tapa sādhana joga meṁ, sāmī deha dahe,",
            "nāhaqu ɗukhu sahe, to panī ɗeī pāṇa khe.",
        ],
        "hi": [
            "राम तो भीतर घर में ही रहते हैं, पर मूर्ख उन्हें दसों दिशाओं में ढूँढ़ता है,",
            "जप, तप, साधन और हठयोग में, सामी कहते हैं, वह अपनी देह को व्यर्थ तपाता रहता है,",
            "और स्वयं को दोष देकर अकारण ही दुख सहता रहता है।",
        ],
        "en": [
            "Ram abides inside the house, yet the fool scans ten directions,",
            "Scorching the body in chants, austerities, and yogic strain, says Saami—",
            "Enduring needless pain while piling blame upon himself.",
        ],
        "poetic_hi": (
            "घर में ही राम रहें, मूर्ख दसों दिशाएँ छानता है,\n"
            "जप-तप और हठयोग में सामी तन जलाता है;\n"
            "व्यर्थ दुख सहे और खुद को ही दोष लगाता है!"
        ),
        "poetic_en": (
            "Ram waits right indoors while the fool hunts east and west,\n"
            "Scorching flesh in vows and strain that grant no hour of rest—\n"
            "Blaming himself in needless grief instead of turning blest."
        ),
        "explanation_hi": "कठोर बाहरी जप-तप यदि भीतर बैठे राम की सुध न जगाएँ, तो वे केवल शरीर को व्यर्थ तपाने का श्रम बन जाते हैं।",
        "explanation_en": "Chants and harsh vows become pointless pain when they distract attention from Ram already dwelling indoors.",
    },
    {
        "uid": "saami_murkha_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Murkha",
        "book_page": 68,
        "pdf_page": 83,
        "variants_note": "gl. देह वद = अहंकार-कल्पना/दलीलें; var. तॾहीं (को, गिया), जॾहीं (को, गिया)",
        "lines_dev": [
            "भुली पाणु पती, तो मूरखु झोड़ी चाह सां,",
            "तुहति वद जाणी पाण खे, रातियूं ॾींहं पती,",
            "लधी चोटी मती, जॾी सामी मिली सरूप सां।",
        ],
        "lines_roman": [
            "bhulī pāṇu patī, to mūrakhu jhoṛī cāha sāṁ,",
            "tuhati vada jāṇī pāṇa khe, rātiyūṁ ɗīṁhaṁ patī,",
            "ladhī coṭī matī, jaɗī sāmī milī sarūpa sāṁ.",
        ],
        "hi": [
            "स्वयं को भूलकर मूर्ख इच्छाओं के झुरमुट (भटकाव) में फँसता रहा,",
            "अहंकारी दलीलों में खुद को 'मैं' मानकर वह दिन-रात पिसता रहा,",
            "उसे सर्वोपरि विवेक तभी मिला, सामी कहते हैं, जब वह निज स्वरूप से जा मिला।",
        ],
        "en": [
            "Forgetting himself, the fool gets caught in thickets of craving,",
            "Puffing himself up in ego-arguments night and day—",
            "True crowning wisdom dawns only when, says Saami, he meets his Self.",
        ],
        "poetic_hi": (
            "खुद को भूल मूर्ख चाह के झाड़ में उलझ रहा,\n"
            "'मैं-मैं' की दलीलों में रात-दिन पिसता रहा;\n"
            "सामी! सच्ची मति तभी मिली जब स्वरूप से जा मिला!"
        ),
        "poetic_en": (
            "Forgetting himself, the fool stays caught in tangles of desire,\n"
            "Spinning proud debates both night and day without tiring of fire—\n"
            "Crowned with true wit the hour he meets the Self rising higher."
        ),
        "explanation_hi": "बौद्धिक दलीलों ('तुहति वद') में अहंकार और फूलता है; असली 'चोटी की मति' स्वरूप-मिलन से ही प्राप्त होती है।",
        "explanation_en": "Arguing for ego leaves the mind stuck in craving's thicket; highest wisdom arrives in direct meeting with the Self.",
    },
    {
        "uid": "saami_murkha_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Murkha",
        "book_page": 68,
        "pdf_page": 83,
        "variants_note": "gl. बांदर (गर); 'भोलो भरम में फातो' = naive ape trapped by hand in jar!",
        "lines_dev": [
            "पंहिंजो पाणु मरे, तो मूरखु जीअ मन में,",
            "जीअं भोलो भरम में, फातो मुठि भरे,",
            "जाॻी अविदिया निंड मों, करे न पतु परे,",
            "सतिगुर मेहर करे, त सामी छुटे ॾुख कों।",
        ],
        "lines_roman": [
            "paṁhiṁjo pāṇu mare, to mūrakhu jīa mana meṁ,",
            "jīaṁ bholo bharama meṁ, phāto muṭhi bhare,",
            "jāɠī avidiyā niṁḍa moṁ, kare na patu pare,",
            "satigura mehara kare, ta sāmī chuṭe ɗukha koṁ.",
        ],
        "hi": [
            "मूर्ख अपने मन के भीतर ही स्वयं को मारता-खपाता रहता है,",
            "जैसे कोई भोला बंदर/मूर्ख मुट्ठी भरने के लालच में भ्रम के घड़े में फँस जाए,",
            "अविद्या की नींद से जागकर वह पर्दे को परे नहीं हटाता—",
            "सामी कहते हैं, यदि सतगुरु दया करें तो ही वह इस दुख से मुक्त हो जाए।",
        ],
        "en": [
            "The fool exhausts himself to death inside his own mind,",
            "Like a naive ape trapped by refusing to open his clenched fist;",
            "He will not wake from nescience's sleep or push the veil aside—",
            "Only if the true Guru shows mercy, says Saami, does pain end.",
        ],
        "poetic_hi": (
            "मूर्ख अपने मन में आप ही खुद को मारे,\n"
            "मुट्ठी भरे लालची सा भरम के घड़े फँस जाए;\n"
            "अविद्या की नींद से जाग पर्दा न हटाए—\n"
            "सतगुरु मेहर करें सामी, तभी दुख छूट जाए!"
        ),
        "poetic_en": (
            "The fool wears down his very life inside a restless mind,\n"
            "Snared like a greedy monkey whose fist will not unwind.\n"
            "Refusing still to lift the veil or leave nescience's night—\n"
            "Till Guru-mercy opens his grip and sets his pain to flight."
        ),
        "explanation_hi": "'फातो मुठि भरे'—प्रसिद्ध लोक-कथा का संकेत! बंदर का हाथ घड़े में इसलिए नहीं फँसता कि घड़ा छोटा है, बल्कि इसलिए कि वह मुट्ठी नहीं खोलता।",
        "explanation_en": "Just like the monkey trap in folklore, the hand stays stuck solely because ego refuses to let go of its fistful.",
    },
    {
        "uid": "saami_murkha_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Murkha",
        "book_page": 68,
        "pdf_page": 83,
        "variants_note": "paired with #11; spider/ape metaphor turning back to 'सरूप'",
        "lines_dev": [
            "जीअ करे तोंजह, भुली पांहिंजो पाण सां,",
            "जीअं फाहीअ में फसे, भोलो भरी मुठि,",
            "ॾिसी वेठो पुठि, सामी चए सरूप खे।",
        ],
        "lines_roman": [
            "jīa kare toṁjaha, bhulī pāṁhiṁjo pāṇa sāṁ,",
            "jīaṁ phāhīa meṁ phase, bholo bharī muṭhi,",
            "ɗisī veṭho puṭhi, sāmī cae sarūpa khe.",
        ],
        "hi": [
            "अपने आप को भूलकर यह जीव व्यर्थ ही खोज-तलाश करता रहता है,",
            "जैसे कोई भोला मुट्ठी भरने के चक्कर में फंदे में फँस जाता है,",
            "सामी कहते हैं, और इस तरह अपने ही स्वरूप की ओर पीठ फेरकर बैठ जाता है।",
        ],
        "en": [
            "Forgetting himself, the soul keeps straining after shadows,",
            "Caught inside the noose like a simpleton clutching a full fist—",
            "And sits, says Saami, with his back turned squarely to the Self.",
        ],
        "poetic_hi": (
            "आपा भूलकर जीव व्यर्थ इधर-उधर खोजे,\n"
            "मुट्ठी भरने के लालच में फंदे में उलझे;\n"
            "सामी! यूँ ही अपने स्वरूप को पीठ दिखा बैठा!"
        ),
        "poetic_en": (
            "Forgetting itself, the soul goes straining far and wide,\n"
            "Caught like a naive fool with a fistful clenched inside—\n"
            "Turning its back upon the Self where peace has never died."
        ),
        "explanation_hi": "मुट्ठी खोलते ही न फंदा बचेगा, न पीठ फेरने की मजबूरी—दृष्टि तुरंत स्वरूप की ओर मुड़ जाएगी।",
        "explanation_en": "Opening the clenched fist frees the hand and turns the gaze straight back to the Self.",
    },
    {
        "uid": "saami_murkha_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Murkha",
        "book_page": 69,
        "pdf_page": 84,
        "variants_note": "gl. ॿिआई = द्वैत; कुदी = छलांग लगाई; गगन = आकाश; 'सीतलु रहे सियाउ में'",
        "lines_dev": [
            "ॿिआईअ मंझि ॿुडी, मूरख मुआ कीतरा,",
            "को सामी साधु लंघी पियो, करिपा साणु कुदी,",
            "चाढ़ी जंहिं गुर गियान सां, गगन मंझि गुदी,",
            "लोड़ी करे लाउ लधी, तान थी सीतलु रहे सियाउ में।",
        ],
        "lines_roman": [
            "ɓiāīa maṁjhi ɓuḍī, mūrakha muā kītarā,",
            "ko sāmī sādhu laṁghī piyo, karipā sāṇu kudī,",
            "cāṛhī jaṁhiṁ gura giyāna sāṁ, gagana maṁjhi gudī,",
            "loṛī kare lāu ladhī, tāna thī sītalu rahe siyāu meṁ.",
        ],
        "hi": [
            "द्वैत (दूसरेपन) में डूबकर न जाने कितने मूर्ख मर गए,",
            "सामी कहते हैं, कोई साधु कृपा की छलांग लगाकर पार उतर गया,",
            "जिसने गुरु-ज्ञान के सहारे अपनी चेतना-गुड्डी को ऊँचे आकाश में चढ़ा दिया,",
            "सच्चा प्रेम-लाभ पाकर वह अपने सहज स्वभाव में सदा शीतल व शांत रहता है।",
        ],
        "en": [
            "Drowning inside duality, countless fools perished,",
            "Only some saint leaped clear by grace to the far shore, says Saami,",
            "Flying his kite high into the sky on the wind of Guru-wisdom—",
            "Gaining true love's harvest, he stays cool in natural poise.",
        ],
        "poetic_hi": (
            "द्वैत में डूबकर कितने मूर्ख मर गए,\n"
            "सामी! कोई साधु कृपा की छलांग से तर गए;\n"
            "गुरु-ज्ञान संग चेतना की गुड्डी गगन चढ़ा दी—\n"
            "सच्चा लाभ पाकर सहज भाव में शीतल हो गए!"
        ),
        "poetic_en": (
            "Sunk inside duality, how many fools went down,\n"
            "While one saint leaped clean past the tide on mercy's solid ground—\n"
            "Flying his kite high through the sky on Guru-wisdom's breeze,\n"
            "Cool inside his native poise and richly blessed with ease."
        ),
        "explanation_hi": "'गगन मंझि गुदी' (आकाश में पतंग उड़ाना)—जब सुरति गुरु-ज्ञान की हवा पर चढ़कर गगन में ऊँची उड़ती है, तो नीचे के द्वैत-कीचड़ का असर नहीं छूता।",
        "explanation_en": "Flying the soul's kite high in Guru-wisdom lifts attention cleanly out of duality's muddy flood.",
    },
    {
        "uid": "saami_murkha_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Murkha",
        "book_page": 69,
        "pdf_page": 84,
        "variants_note": "gl. पुन्यां = पीछे; var. विया (को), न थे (गिया), दरियाह (को)",
        "lines_dev": [
            "मदन मंझि मुआ, गियानी धियानी गिरसती,",
            "सुधी राह छॾी करे, पाइनि पैर पुनां,",
            "वाॾूं वार समुझ रे, कलपित काल कुना,",
            "मूरख रहनि रुना, सामी सुधि सरूप कों।",
        ],
        "lines_roman": [
            "madana maṁjhi muā, giyānī dhiyānī girasatī,",
            "sudhī rāha chaɗī kare, pāini paira punāṁ,",
            "vāɗūṁ vāra samujha re, kalapita kāla kunā,",
            "mūrakha rahani runā, sāmī sudhi sarūpa koṁ.",
        ],
        "hi": [
            "वासना-मद में बड़े-बड़े ज्ञानी, ध्यानी और गृहस्थ भी मर-खप गए,",
            "सीधा रास्ता छोड़कर वे पीछे उलटे पाँव चलते हैं,",
            "समझ के बिना बार-बार कल्पना और काल के भँवर में घूमते हुए,",
            "सामी कहते हैं, मूर्ख अपने स्वरूप की सुध खोकर सदा रोते रहते हैं।",
        ],
        "en": [
            "Scholars, meditators, and householders alike perished in passion,",
            "Leaving the straight road, they step backward on their own heels,",
            "Spinning again and again in the whirlpool of fancy and time—",
            "Weeping without awareness of their true Form, says Saami.",
        ],
        "poetic_hi": (
            "मद में ज्ञानी, ध्यानी, गृहस्थ सब मार खा गए,\n"
            "सीधी राह छोड़ उलटे पीछे पाँव चला गए;\n"
            "बिन समझ बार-बार कल्पना के भँवर घूमते—\n"
            "निज स्वरूप भूल सामी मूर्ख रोते रह गए!"
        ),
        "poetic_en": (
            "Scholars, yogis, householders all fell to passion's tide,\n"
            "Leaving the straight road to walk backward in stubborn pride.\n"
            "Whirled round and round in pools of time without clear wit to see—\n"
            "Weeping still, forgotten by their own reality."
        ),
        "explanation_hi": "सीधा रास्ता बहुत सरल है—पर जब तक अहं और वासना बाकी है, ज्ञानी-ध्यानी भी उलटे कदम चलकर भटक जाते हैं।",
        "explanation_en": "Titles like scholar or meditator never protect against stepping backward off the simple straight path.",
    },
    {
        "uid": "saami_murkha_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Murkha",
        "book_page": 69,
        "pdf_page": 84,
        "variants_note": "gl. चुणन = वछ/छोटे बच्चे/झोपड़ी? Actually बुझने/बनने की कल्पना; var. कीन (गर)",
        "lines_dev": [
            "लखिन जीअ लुड़हनि, ता अण हूंदी दरियाह में,",
            "चगो जाणी चित्त में, मूरख कीन मुड़नि,",
            "सामी किन छुड़नि, जी ॿधा कलपित पांहिंजीअ?",
        ],
        "lines_roman": [
            "lakhina jīa luṛahani, tā aṇa hūṁdī dariyāha meṁ,",
            "cago jāṇī citta meṁ, mūrakha kīna muṛani,",
            "sāmī kina chuṛani, jī ɓadhā kalapita pāṁhiṁjīa?",
        ],
        "hi": [
            "लाखों जीव उस अस्तित्वहीन दरिया में बहे चले जाते हैं,",
            "मन में उसे भला-अच्छा मानकर मूर्ख कभी पीछे नहीं मुड़ते,",
            "सामी कहते हैं, अपनी ही कल्पना से बँधे हुए ये भला कैसे छूटें?",
        ],
        "en": [
            "Hundreds of thousands drift off down that un-existent river,",
            "Deeming it pleasant in mind, fools never once turn back—",
            "Bound by their very own fancies, asks Saami, how could they break free?",
        ],
        "poetic_hi": (
            "लाखों जीव न होने वाले दरिया में बह जाते हैं,\n"
            "मन में अच्छा मान मूर्ख पलट न आते हैं;\n"
            "अपनी ही कल्पना में बँधे सामी कैसे छूट पाएँ?"
        ),
        "poetic_en": (
            "Hundreds of thousands drift away down rivers never made,\n"
            "Calling it sweet inside the mind and refusing to evade—\n"
            "Tied by their very own design, how can they win the shade?"
        ),
        "explanation_hi": "जब तक हम खुद की रची धारा को सुखद ('चगो') मानते हैं, तब तक बाहर निकलने की इच्छा ही नहीं जागती।",
        "explanation_en": "So long as the mind calls its prison pleasant, it never turns back toward the door.",
    },
    {
        "uid": "saami_murkha_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Murkha",
        "book_page": 70,
        "pdf_page": 85,
        "variants_note": "gl. कालु = मौत; ज़ोर जुवालु = ज़बरदस्ती; निहालु/बीहाल; var. कंहिं (को)",
        "lines_dev": [
            "सामी कलपित कालु, मूरख मनियो पाणहीं,",
            "न कंहिं मीड़ मिनत कई, न कंहिं ज़ोरु जुवालु,",
            "भुली सार सरूप कों, दर दर करे सवालु,",
            "सदा रहे बीहालु, जाॻी ॾिसे न पाण खे।",
        ],
        "lines_roman": [
            "sāmī kalapita kālu, mūrakhu maniyo pāṇahīṁ,",
            "na kaṁhiṁ mīṛa minata kaī, na kaṁhiṁ zoru juvālu,",
            "bhulī sāra sarūpa koṁ, dara dara kare savālu,",
            "sadā rahe bīhālu, jāɠī ɗise na pāṇa khe.",
        ],
        "hi": [
            "सामी कहते हैं, मूर्ख ने स्वयं ही काल्पनिक काल-मृत्यु को सच मान लिया,",
            "न किसी ने उस पर मिन्नत-विनती थोपी और न किसी ने ज़ोर-ज़बरदस्ती की,",
            "निज सार-स्वरूप को भूलकर वह घर-घर याचना करता फिरता है,",
            "और सदा बेहाल रहता है क्योंकि जागकर अपने आप को नहीं देखता।",
        ],
        "en": [
            "All by himself the fool bought into imagined death, says Saami,",
            "No one pleaded with him to yield, no one dragged him by force;",
            "Forgetting his essential Form, he begs from door to door—",
            "Forever wretched because he will not wake and see himself.",
        ],
        "poetic_hi": (
            "कल्पित काल को मूर्ख ने खुद ही सच मान लिया,\n"
            "न किसी ने ज़ोर डाला न मिन्नत कर ठेल दिया;\n"
            "निज स्वरूप को भूल दर-दर भीख माँगता है—\n"
            "सामी! सदा बेहाल रहा, जाग खुद को न देख लिया!"
        ),
        "poetic_en": (
            "By his own hand the fool bowed down to fancied death and dread,\n"
            "Pressed by no force, begged by no voice, misled by his own head.\n"
            "Forgetting what he really is, he begs from gate to gate—\n"
            "Wretched forever till he wakes and sees his native state."
        ),
        "explanation_hi": "किसी ने ज़बरदस्ती हमें क़ैद नहीं किया—अपने स्वरूप को भूलना ही हमें दर-दर का याचक और सदा बेहाल बनाए रखता है।",
        "explanation_en": "No jailer holds the lock—we turn ourselves into anxious beggars simply by forgetting what we are.",
    },
    {
        "uid": "saami_murkha_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Murkha",
        "book_page": 70,
        "pdf_page": 85,
        "variants_note": "gl. रिवाज = रीत; घरु = निज आत्मधाम; हारयो = खो दिया; priceless jewel of human birth",
        "lines_dev": [
            "नाना निहारे, मूरखु मन जी भाअ तो,",
            "चई हिक ज़बान सां, सभ खे ॾेखारे,",
            "घरु पांहिंजो न ॾिसे, सामी संयारे,",
            "हिरफ़त कियो हारे, हीरो जनमु हथन मों।",
        ],
        "lines_roman": [
            "nānā nihāre, mūrakhu mana jī bhāa to,",
            "caī hika zabāna sāṁ, sabha khe ɗekhāre,",
            "gharu pāṁhiṁjo na ɗise, sāmī saṁyāre,",
            "hiraphata kiyo hāre, hīro janamu hathana moṁ.",
        ],
        "hi": [
            "मूर्ख अपने मन की इच्छाओं के पीछे अनेक दिखावे करता है,",
            "सबको दिखाने के लिए वह एक (पाखंडी) ज़बान से बड़ी-बड़ी बातें करता है,",
            "सामी कहते हैं, वह सँभलकर अपना निज घर कभी नहीं देखता,",
            "और कारीगरी-चालाकी में ही हाथों से मानव-जन्म का अनमोल हीरा गँवा देता है।",
        ],
        "en": [
            "The fool stares endlessly after the whims of his own mind,",
            "Boasting loudly with glib tongue to impress the whole crowd,",
            "Never turning carefully to inspect his own house, says Saami—",
            "And through clever craft loses the diamond of human birth right from his hands.",
        ],
        "poetic_hi": (
            "मन की चाह में मूर्ख नाना स्वाँग रचाता है,\n"
            "एक ज़बान से बोल सबको खूब दिखाता है;\n"
            "अपना घर न देखे, न सामी सँभल पाए—\n"
            "चालाकी में ही हीरा-जनम हाथों से गँवाता है!"
        ),
        "poetic_en": (
            "Chasing each fancy of the mind, the fool puts on a show,\n"
            "Talking big with clever tongue so every eye will know.\n"
            "Never pausing inside his own true house to look and heed—\n"
            "He drops the diamond of his birth for hollow worldly speed."
        ),
        "explanation_hi": "'हीरो जनमु हथन मों हारे'—मनुष्य जीवन एक दुर्लभ हीरा है; केवल दूसरों को दिखाने की चालाकी में उसे गँवाना सबसे बड़ा घाटा है।",
        "explanation_en": "Performing cleverly to impress others lets the diamond of human life slip straight between our fingers.",
    },
    {
        "uid": "saami_murkha_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Murkha",
        "book_page": 70,
        "pdf_page": 85,
        "variants_note": "gl. अणमुलहा = अनमोल; अमोलकु = बेबहा; echoes Murkha #1",
        "lines_dev": [
            "मूरखु विख खाई, तो आतम अमिरतु खे छॾी,",
            "हीरा लाल अणमुलहा, तो रोले विञाई,",
            "सामी ॾिसे कीनकी, मुंहं मड़हीअ पाई,",
            "हठु कियो हारे, तो माणकु देह अमोल खे।",
        ],
        "lines_roman": [
            "mūrakhu vikha khāī, to ātama amiratu khe chaɗī,",
            "hīrā lāla aṇamulahā, to role viñāī,",
            "sāmī ɗise kīnakī, muṁhaṁ maṛahīa pāī,",
            "haṭhu kiyo hāre, to māṇaku deha amola khe.",
        ],
        "hi": [
            "आत्म-अमृत को छोड़कर मूर्ख विष का सेवन करता है,",
            "अनमोल हीरे और लाल को वह धूल-मिट्टी में उलझाकर खो देता है,",
            "मिट्टी की झोपड़ी (देह) में मुँह डाले सामी उसे कुछ नहीं सूझता,",
            "हठ के कारण वह इस अमूल्य शरीर रूपी माणक को हार बैठता है।",
        ],
        "en": [
            "Leaving the nectar of the Self, the fool swallows bitter poison,",
            "Wandering blindly, he forfeits priceless diamonds and rubies;",
            "Face buried inside a clay hut, says Saami, he sees nothing—",
            "And through stubbornness loses the priceless jewel of this body.",
        ],
        "poetic_hi": (
            "आतम-अमृत छोड़ मूर्ख विष पीता जाता है,\n"
            "हीरा-लाल अनमोल धूल में खोता जाता है;\n"
            "देह-झोपड़ी में मुँह छिपा सामी कुछ न देखे—\n"
            "हठ में अमोल माणक-तन यूँ हारता जाता है!"
        ),
        "poetic_en": (
            "Turning away from Self's sweet nectar, the fool drinks venom sour,\n"
            "Dropping priceless rubies in the dust of every hour.\n"
            "Face hidden in a hut of clay, he misses all that's real—\n"
            "Losing through stubborn pride this ruby body beyond appeal."
        ),
        "explanation_hi": "हठ ('हठु') ही वह ज़िद है जो मनुष्य को अमृत छोड़कर विष पीने और अमूल्य रत्न को मिट्टी में मिलाने पर मजबूर करती है।",
        "explanation_en": "Stubborn pride is costly: it pushes nectar aside to drink venom and tosses away a priceless birth.",
    },
    {
        "uid": "saami_murkha_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Murkha",
        "book_page": 71,
        "pdf_page": 86,
        "variants_note": "gl. सियारी = समझदार/संभाले; echoes #17",
        "lines_dev": [
            "साहिबु विसारे, जुड़ियो जीअ जगत सां,",
            "हीरा लाल अणमुलहा, हिरफ़त कियो हारे,",
            "अलती ॾिसे कीनकी, सामी संयारे,",
            "मूरखु तो मारे, पंहिंजी हथिन पाण खे।",
        ],
        "lines_roman": [
            "sāhibu visāre, juṛiyo jīa jagata sāṁ,",
            "hīrā lāla aṇamulahā, hiraphata kiyo hāre,",
            "alatī ɗise kīnakī, sāmī saṁyāre,",
            "mūrakhu to māre, paṁhiṁjī hathina pāṇa khe.",
        ],
        "hi": [
            "परम स्वामी (साहब) को भुलाकर जीव जगत से जुड़ बैठा,",
            "व्यर्थ की चतुराई-कारीगरी में उसने अनमोल हीरे-लाल गँवा दिए,",
            "सामी कहते हैं, वह विवेक से सँभलकर कुछ भी नहीं देखता—",
            "और इस तरह मूर्ख अपने ही हाथों से अपना नाश कर बैठता है।",
        ],
        "en": [
            "Forgetting the Master, the soul clung fast to the world,",
            "Squandering priceless diamonds and rubies through clever craft;",
            "Never pausing to see clearly, says Saami, with steady care—",
            "The fool destroys himself by his very own hands.",
        ],
        "poetic_hi": (
            "साहब भुलाकर जीव जगत से जा जुड़ा,\n"
            "चालाकी में अनमोल हीरे-लाल खो गया;\n"
            "सँभलकर सामी ज़रा भी न सत्य देखा—\n"
            "मूर्ख अपने ही हाथों अपना घात कर गया!"
        ),
        "poetic_en": (
            "Forgetting the Lord, the soul tied fast to things that pass away,\n"
            "Spending priceless gems on hollow tricks of every day.\n"
            "Blind to the clear road right beside, says Saami—see his plight:\n"
            "Slaying his own true happiness with his own hands in broad light."
        ),
        "explanation_hi": "परम सत्य से बड़ा कोई शत्रु नहीं—असली घात हम स्वयं अपने हाथों ('पंहिंजी हथिन') साहब को भुलाकर करते हैं।",
        "explanation_en": "No enemy harms us half so sharply as forgetting the Master and undoing ourselves with our own hands.",
    },
    {
        "uid": "saami_murkha_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Murkha",
        "book_page": 71,
        "pdf_page": 86,
        "variants_note": "gl. झगड़ा/कंकड़; नफ़ो = फ़ायदा; ताणी = तंगी/बिगाड़; ॾांवरु = कौड़ी/चालाक",
        "lines_dev": [
            "पांहिंजो पाणु हणे, तो मूरखु झुगड़ा मति रे,",
            "हीरा लाल फ़ना करे, तो कंकड़ कचु कठे,",
            "सामी ॾिसे कीनकी, नफ़ो नुक़सानु बुझे,",
            "ताणी मंझि तठे, तो ॾांवरु जान पाण खे।",
        ],
        "lines_roman": [
            "pāṁhiṁjo pāṇu haṇe, to mūrakhu jhugaṛā mati re,",
            "hīrā lāla phanā kare, to kaṁkaṛa kacu kaṭhe,",
            "sāmī ɗise kīnakī, napho nuqsānu bujhe,",
            "tāṇī maṁjhi taṭhe, to ɗāṁvaru jāna pāṇa khe.",
        ],
        "hi": [
            "मतिहीन मूर्ख झगड़े-बखेड़े में पड़कर स्वयं को ही मारता है,",
            "अनमोल हीरे और लाल बर्बाद कर वह कंकड़ और काँच बटोरता रहता है,",
            "सामी कहते हैं, वह नफ़े और नुक़सान का अंतर बिल्कुल नहीं समझता,",
            "और किसी लालची सौदेबाज़ की तरह अपने ही आप को संकट में उलझा देता है।",
        ],
        "en": [
            "Brainlessly quarreling, the fool strikes blows at himself,",
            "Destroying diamonds and rubies to pile up pebbles and glass;",
            "Blind to real profit and loss, says Saami—",
            "He traps himself inside strife like a reckless trader.",
        ],
        "poetic_hi": (
            "झगड़े में बिन मति मूर्ख खुद को ही मारे,\n"
            "हीरा-लाल गँवा कंकड़-काँच सँवारे;\n"
            "नफ़ा-नुक़सान न जाने सामी ज़रा भी—\n"
            "व्यर्थ के विवादों में अपना आपा उलझाए!"
        ),
        "poetic_en": (
            "Pick-fighting senselessly, the fool wounds his own breast,\n"
            "Tossing out rubies just to hoard pebbles and broken glass.\n"
            "Blind to true profit and true loss, says Saami, watch him spin—\n"
            "Snaring himself inside the mess his own greed pulled him in."
        ),
        "explanation_hi": "आध्यात्मिक व्यापार का सबसे सरल पैमाना 'नफ़ा-नुक़सान' समझना है—कंकड़-काँच जुटाने में हीरे लुटाना शुद्ध घाटा है।",
        "explanation_en": "Trading diamonds for pebbles and glass—while calling oneself shrewd—exposes the comedy of worldly arithmetic.",
    },
    {
        "uid": "saami_murkha_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Murkha",
        "book_page": 71,
        "pdf_page": 86,
        "variants_note": "gl. लिही = लेखा/अहं; ॾांवरु = जानवर/पशु (variant: कौड़ी वाला); फासाई = फँसाता है",
        "lines_dev": [
            "मूरखु विञाई, तो हीरो जनमु हथन मों,",
            "मिली साध संगत सां, लिखी न लाई,",
            "ॾांवरु जान पाण खे, तो फंदरी फासाई,",
            "मुंहं मड़हीअ पाई, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "mūrakhu viñāī, to hīro janamu hathana moṁ,",
            "milī sādha saṁgata sāṁ, likhī na lāī,",
            "ɗāṁvaru jāna pāṇa khe, to phaṁdarī phāsāī,",
            "muṁhaṁ maṛahīa pāī, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "मूर्ख अपने हाथों से मानव-जन्म का अमूल्य हीरा गँवा बैठता है,",
            "साधु-संगत से मिलकर भी वह अपनी लेखा-पूंजी (ध्यान) नहीं लगाता,",
            "पशु की तरह वह स्वयं को ही बंधन के फंदे में फँसाता रहता है—",
            "मिट्टी की झोपड़ी (देह) में मुँह डाले सामी उसे कुछ भी नहीं दिखता।",
        ],
        "en": [
            "The fool lets the diamond of human birth slip straight from his hands,",
            "Even meeting saintly fellowship, he never joins his heart to it;",
            "Like a trapped animal, he steps straight into the noose—",
            "Face buried in a hut of clay, says Saami, he sees nothing beyond.",
        ],
        "poetic_hi": (
            "मूर्ख हाथों से हीरा-जनम गँवा बैठता है,\n"
            "साधु-संग पाकर भी ध्यान न लगा पाता है;\n"
            "पशु सा खुद ही फंदे में उलझ जाता है—\n"
            "देह-झोपड़ी में मुँह छिपा सामी कुछ न देख पाता है!"
        ),
        "poetic_en": (
            "The diamond of this human birth slips from his careless hand;\n"
            "Even among the holy saints, his heart stays dry as sand.\n"
            "Like a wild creature stepping straight into a hidden snare—\n"
            "Face tucked inside a hut of clay, he misses all that's fair."
        ),
        "explanation_hi": "सत्संग मिलना दुर्लभ सौभाग्य है, पर केवल उपस्थिति पर्याप्त नहीं—मन को वहाँ 'लगाना' ('लिखी लाई') ही मानव-जन्म के हीरे की रक्षा करता है।",
        "explanation_en": "Grace brings holy company within reach, yet real treasure begins only when the heart commits itself instead of stepping back into old snares.",
    },
]
