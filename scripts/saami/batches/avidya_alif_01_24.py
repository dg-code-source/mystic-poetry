#!/usr/bin/env python3
"""Batch 5.2a: Avidya (Alif) #1-24 (san_0570.pdf pp.52-59, book pp.37-44).

Adds Chapter 2 ('avidya', UID 'saami_ang_06_avidya', id=6) so existing live
pilot chapter UIDs remain 100% stable. Visually proofed from high-resolution
san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "avidya"
CHAPTER_UID = "saami_ang_06_avidya"

CHAPTER_META = {
    "uid": "saami_ang_06_avidya",
    "genre": "avidya",
    "genre_label": "अविदिया (अलिफ़/बे)",
    "id": 6,
    "title": "अविदिया प्रकरण 1: हीअ कंहिं लाई आहे, अविदिया ॾाइणि जीअ खे",
    "theme": "अविद्या, अज्ञान-भ्रम और विवेक-जागृति (भाग 1, अलिफ़ श्लोक 1–24)",
    "theme_en": "Avidya, Nescience and Awakening of Discernment (Part 1, Alif Slokas 1–24)",
    "tags": ["avidya", "ignorance", "advaita", "vedanta", "satguru", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 37–44 (PDF pp. 52–59), Avidya (Alif) #1–24",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अविदिया अलिफ़, श्लोक 1–24)\n"
        "1. **अविद्या की आग और बाज़ीगर का खेल (1–9)**: अविद्या कोई बाहरी शत्रु नहीं, बल्कि रस्सी में साँप देखने का वही पुराना भ्रम है जो भीतर ही भीतर बिना आग के जलाता है और मनुष्य को मदारी के बंदर जैसा नचाता है।\n"
        "2. **अविद्या की कुटिया और आत्म-घात (10–18)**: धतूरे के नशे, चंडाली की ठगी और झूठी कुटनी की तुलना द्वारा सामी बताते हैं कि जीव स्वयं ही कल्पना से अपना सच्चा मूलधन गँवा बैठता है।\n"
        "3. **झोलो, कुहाड़ी और काँच का सौदा (19–24)**: अविद्या का झोंका आँखों पर पर्दा डाल देता है—व्यक्ति स्वयं ही कल्पना की कुहाड़ी से अपने को मारता है और आत्म-धन छोड़कर काँच के टुकड़े पल्ले बाँधता है। मुक्ति कोरे कर्मकांड या थोथे ज्ञान से नहीं, बल्कि सतगुरु की कृपा और स्वरूप से जुड़ने पर मिलती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_avidya_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Avidya (Alif)",
        "book_page": 37,
        "pdf_page": 52,
        "variants_note": "opens Chapter 2 (Avidya) with rope-snake & clay-hut warning",
        "lines_dev": [
            "हीअ कंहिं लाई आहे, अविदिया ॾाइणि जीअ खे,",
            "सेवकु जाणी पांहिंजो, सतिगुर तूं समुझाए,",
            "नांगु ॾिसी लूड़ीअ में, भुलिनि भोली भाए,",
            "मुंहं मड़हीअ में पाइ, त सीतलु थिएं सामी चए।",
        ],
        "lines_roman": [
            "hīa kaṁhiṁ lāī āhe, avidiyā ɗāiṇi jīa khe,",
            "sevaku jāṇī pāṁhiṁjo, satigura tūṁ samujhāe,",
            "nāṁgu ɗisī lūṛīa meṁ, bhulini bholī bhāe,",
            "muṁhaṁ maṛahīa meṁ pāi, ta sītalu thieṁ sāmī cae.",
        ],
        "hi": [
            "जीव को यह अविद्या रूपी डाइन भला किसने लगा दी है?",
            "हे सतगुरु! मुझे अपना सेवक जानकर आप स्वयं समझा दीजिए,",
            "भोले भाव से लोग रस्सी में साँप देखकर भरमा जाते हैं,",
            "सामी कहते हैं, देह-झोपड़ी से मुँह भीतर मोड़ ले तो तू अभी शीतल हो जाए।",
        ],
        "en": [
            "Who has set this witch of ignorance upon the living soul?",
            "Knowing me as Your servant, O true Guru, explain it to me,",
            "In innocent mistake folk see a snake coiled in a rope,",
            "Draw your face inside your quiet hut, says Saami, and grow cool and calm.",
        ],
        "poetic_hi": (
            "किसने यह अविद्या-डाइन जीव के पीछे लगा दी है?\n"
            "अपना सेवक जान सतगुरु आप ही राह बता दें;\n"
            "भोलेपन से रस्सी को साँप समझ सब भरमाते—\n"
            "सामी! भीतर झोपड़ी में मुख कर लो, मन शीतल हो जाए।"
        ),
        "poetic_en": (
            "Who fastened this dark witch of nescience to the helpless soul?\n"
            "Count me Your servant, Guru true, and make the riddle whole.\n"
            "In simple error folk behold a serpent in a twine—\n"
            "Turn back inside your quiet hut, and cool calm peace is thine."
        ),
        "explanation_hi": "अविद्या प्रकरण का आरंभ शिष्य की विनम्र जिज्ञासा से होता है—जैसे रस्सी में साँप का भय अकारण है, वैसे ही देह-अहंकार से भीतर लौटते ही सारा ताप तुरंत शीतल हो जाता है।",
        "explanation_en": "Chapter 2 opens with a disciple's humble plea. Once the imagined rope-snake is seen for what it is, turning quietly inward cools every restless fever.",
    },
    {
        "uid": "saami_avidya_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Avidya (Alif)",
        "book_page": 37,
        "pdf_page": 52,
        "variants_note": "var. कीन (गर, गिया); ॾिठोसीं (को); ती (को)",
        "lines_dev": [
            "सामी कीअं अड़िनि, तूं अविदिया जी अैमान में,",
            "सुखी ॾिठो कोन को, जंहिंके लप चढ़े,",
            "रातियूं ॾींहं सड़े, सो बिना बाह अंदर में।",
        ],
        "lines_roman": [
            "sāmī kīaṁ aṛini, tūṁ avidiyā jī aimāna meṁ,",
            "sukhī ɗiṭho kona ko, jaṁhiṁke lapa caṛhe,",
            "rātiyūṁ ɗīṁhaṁ saṛe, so binā bāha aṁdara meṁ.",
        ],
        "hi": [
            "ओ सामी! तू भला अविद्या के भ्रम-पाश में क्यों फँसता है?",
            "जिसे इसका दाह (ज्वाला) चढ़ गया, उसे कभी किसी ने सुखी नहीं देखा,",
            "वह तो बिना किसी बाहरी आग के ही दिन-रात भीतर ही भीतर जलता रहता है।",
        ],
        "en": [
            "O Saami, why get snared inside the creed of ignorance?",
            "No one seized by her burning fever has ever been seen happy—",
            "Day and night he smolders inside without any visible flame.",
        ],
        "poetic_hi": (
            "हे सामी! अविद्या के भरम में क्यों जा अटका है?\n"
            "जिसको इसकी आँच लगी वह कब सुखी दिखा है?\n"
            "बिन बाहर की आग के वह रात-दिन भीतर जलता है!"
        ),
        "poetic_en": (
            "O Saami, why stay tangled in ignorance's heavy claim?\n"
            "None caught within her fevered grip has known a happy day—\n"
            "He burns inside both night and noon without an outward flame."
        ),
        "explanation_hi": "अविद्या कोई दिखने वाली आग नहीं है, पर चिंता, मोह और तुलना बनकर वह दिन-रात अंतःकरण को भीतर से जलाती रहती है।",
        "explanation_en": "No smoke rises outside, yet ignorance burns day and night within as anxiety, resentment, and craving.",
    },
    {
        "uid": "saami_avidya_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Avidya (Alif)",
        "book_page": 37,
        "pdf_page": 52,
        "variants_note": "var. तो (को); गुलोलो (गर) for गुलेलो",
        "lines_dev": [
            "रन विधो रोलो, जुदाईअ जो जॻ में,",
            "सामी कियाईं सभ खे, बनाई भोलो,",
            "कंहिं गुरमुख हणीसु गियान जो, ग़ैबी गुलेलो,",
            "अण हूंदो भोलो, मेटी वेठो मन मों।",
        ],
        "lines_roman": [
            "rana vidho rolo, judāīa jo jaɠa meṁ,",
            "sāmī kiyāīṁ sabha khe, banāī bholo,",
            "kaṁhiṁ guramukha haṇīsu giyāna jo, ġaibī gulelo,",
            "aṇa hūṁdo bholo, meṭī veṭho mana moṁ.",
        ],
        "hi": [
            "इस छद्म स्त्री (अविद्या) ने जगत में वियोग (द्वैत) का भारी उपद्रव मचा दिया,",
            "सामी कहते हैं, उसने सबको भोला-अज्ञानी बनाकर भरमा दिया,",
            "किसी गुरमुख ने ज्ञान का गुप्त गुलेल-पत्थर उस पर दे मारा,",
            "और उस अस्तित्वहीन भ्रम को अपने मन से सदा के लिए मिटाकर शांत बैठ गया।",
        ],
        "en": [
            "This temptress threw a clamor of separation across the world,",
            "Turning everyone into simple dupes, says Saami,",
            "Only some Gurmukh struck her with the unseen sling-shot of wisdom,",
            "And wiped that unreal blunder cleanly from his mind.",
        ],
        "poetic_hi": (
            "जुदाई का झगड़ा इसने जग भर में फैलाया,\n"
            "सामी! सबको भोला बना खूब इसने भरमाया;\n"
            "किसी गुरमुख ने ज्ञान का गुप्त गुलेल चलाया—\n"
            "झूठे भरम को मन से मिटाकर निश्चिंत बैठ आया।"
        ),
        "poetic_en": (
            "She tossed the riot of division wide across the land,\n"
            "Making dupes of everyone beneath her subtle hand.\n"
            "One Gurmukh launched the unseen sling of wisdom crisp and true—\n"
            "And wiped the phantom folly from his mind completely through."
        ),
        "explanation_hi": "'गियान जो ग़ैबी गुलेलो' (ज्ञान की अदृश्य गुलेल) एक अनूठा ग्राम्य रूपक है—सटीक विवेक का एक छोटा प्रहार ही पूरे अस्तित्वहीन भ्रम को तोड़ देता है।",
        "explanation_en": "One well-aimed stone from the unseen slingshot of wisdom shatters the whole unreal commotion of separation inside the mind.",
    },
    {
        "uid": "saami_avidya_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Avidya (Alif)",
        "book_page": 38,
        "pdf_page": 53,
        "variants_note": "gl. अजीबनि = महबूब/प्रियतम; var. अॻियान (को)",
        "lines_dev": [
            "ही ही मंझि मरनि, मूरख मन जी भाअ तो,",
            "ॿोरी पवंदे कीनकी, लोड़ी बारि भरनि,",
            "संसे मंझि सामी चए, नाहक़ु कोह मरनि,",
            "समुझी सिरु धरनि, आॻिया अजीबनि जी।",
        ],
        "lines_roman": [
            "hī hī maṁjhi marani, mūrakha mana jī bhāa to,",
            "ɓorī pavaṁde kīnakī, loṛī bāri bharani,",
            "saṁse maṁjhi sāmī cae, nāhaqu kohu marani,",
            "samujhī siru dharani, āɠiyā ajībani jī.",
        ],
        "hi": [
            "मूर्ख लोग अपने मन की वासनाओं में 'हाय-हाय' करते मर जाते हैं,",
            "कुछ भी हाथ न आने पर वे जलती आग में भार डालते रहते हैं,",
            "सामी कहते हैं, भला वे व्यर्थ ही संशय में क्यों मरते हैं?",
            "सत्य समझकर वे प्रियतम की आज्ञा सिर पर धारण क्यों नहीं करते?",
        ],
        "en": [
            "Fools perish sighing 'alas, alas' inside the whims of mind,",
            "Gaining nothing at all, they keep piling fuel onto the blaze,",
            "Why do they die in vain inside anxious doubt, asks Saami—",
            "Why not understand and bow their heads to the Beloved's command?",
        ],
        "poetic_hi": (
            "मन की चाह में मूर्ख हाय-हाय कर मरते हैं,\n"
            "कुछ मिले नहीं तो भी व्यर्थ बोझ ढोते रहते हैं;\n"
            "सामी! संशय में भला बेवजह क्यों यूँ घुलते हो?\n"
            "समझकर प्रियतम की रज़ा शीश पर क्यों न धरते हो?"
        ),
        "poetic_en": (
            "Fools waste away with sighs and groans inside each passing whim,\n"
            "Heaping fuel on empty fires while all around grows dim.\n"
            "Why perish needlessly in doubt, says Saami—turn and see:\n"
            "Accept the Beloved's quiet will in wise humility."
        ),
        "explanation_hi": "अपनी ही कल्पनाओं से लड़ते हुए व्यर्थ दुखी होने के बजाय परमात्मा की आज्ञा ('आॻिया') और सहज प्रवाह को स्वीकार कर लेना ही शांति का मार्ग है।",
        "explanation_en": "Instead of burning away inside anxious doubt, bowing gracefully to the Beloved's order ('āɠiyā') replaces friction with peace.",
    },
    {
        "uid": "saami_avidya_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Avidya (Alif)",
        "book_page": 38,
        "pdf_page": 53,
        "variants_note": "gl. अथाह = बहती गहरी धारा; सुध सिध = स्वतः सिद्ध/पाणमुरादो; var. जंहिंम (को), जंहिंमान (गर)",
        "lines_dev": [
            "विया सभ लोक लुढ़ी, अविदिया जी अथाह में,",
            "जंहिं मों लथी न हिकड़ी, क़ोलही जल फुड़ी,",
            "इहा ॻाल्ह सही कई, कंहिं जोगीसर जुॻी,",
            "जंहिंजी गंढि छुटी, सुध सिध सामी चए।",
        ],
        "lines_roman": [
            "viyā sabha loka luṛhī, avidiyā jī athāha meṁ,",
            "jaṁhiṁ moṁ lathī na hikaṛī, qolahī jala phuṛī,",
            "ihā ɠālha sahī kaī, kaṁhiṁ jogīsara juɠī,",
            "jaṁhiṁjī gaṁḍhi chuṭī, sudha sidha sāmī cae.",
        ],
        "hi": [
            "सब लोग अविद्या की अथाह धारा में बहकर चले गए,",
            "जहाँ किसी के हाथ एक बूँद सच्चा जल भी नहीं लगा,",
            "किसी महायोगी ने इस रहस्य को सही-सही जान लिया,",
            "सामी कहते हैं, जिसकी अज्ञान-गाँठ खुलते ही वह स्वतः सिद्ध हो गया।",
        ],
        "en": [
            "All folk drifted helplessly away down ignorance's fathomless stream,",
            "From which not even a single drop of real water could be drawn,",
            "Some master yogi saw clearly through this secret fact,",
            "And with his knot untied, says Saami, stood effortlessly realized.",
        ],
        "poetic_hi": (
            "अविद्या की गहरी धार में सब लोग बह गए,\n"
            "एक बूँद भी सच्चे जल की कहीं न पा सके;\n"
            "किसी महायोगी ने यह असली बात जान ली—\n"
            "गाँठ खुलते ही सामी वे स्वतः सिद्ध हो गए।"
        ),
        "poetic_en": (
            "Down nescience's bottomless tide the multitudes went swept,\n"
            "Where not a single drop of living water could be kept.\n"
            "One master yogi saw right through the mirage running wide—\n"
            "And grew spontaneously free the moment his knot untied."
        ),
        "explanation_hi": "अविद्या का पूरा सागर वास्तव में मृगतृष्णा है—उसमें से एक भी वास्तविक बूँद नहीं निकलती। यह सत्य समझते ही साधक बिना बाहरी श्रम के स्वतः सिद्ध ('सुध सिध') हो जाता है।",
        "explanation_en": "Not one real drop of water fills ignorance's roaring river. The instant that knot breaks, realization stands effortless and natural.",
    },
    {
        "uid": "saami_avidya_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Avidya (Alif)",
        "book_page": 38,
        "pdf_page": 53,
        "variants_note": "var. बाज़ीगर जे हथि ते नच नचे (को); famous puppet/monkey simile",
        "lines_dev": [
            "सारो जॻु नचे, तो अविदिया जी अहंकार में,",
            "जीअं बांदरु बाज़ीगर जी, हथि में नितु नचे,",
            "विरले कंहिं गुरमुख खे, वेठी सांति अचे,",
            "जंहिंके संत सचे, सामी लायो लख में।",
        ],
        "lines_roman": [
            "sāro jaɠu nace, to avidiyā jī ahaṁkāra meṁ,",
            "jīaṁ bāṁdaru bāzīgara jī, hathi meṁ nitu nace,",
            "virale kaṁhiṁ guramukha khe, veṭhī sāṁti ace,",
            "jaṁhiṁke saṁta sace, sāmī lāyo lakha meṁ.",
        ],
        "hi": [
            "सारा जगत अविद्या के अहंकार में नाचता रहता है,",
            "जैसे कोई बंदर मदारी (बाज़ीगर) के हाथ के इशारे पर रोज़ नाचता है,",
            "किसी विरले गुरमुख को ही सच्ची स्थिर शांति प्राप्त होती है,",
            "जिसे, सामी कहते हैं, सच्चे संत ने अलख लक्ष्य से जोड़ दिया है।",
        ],
        "en": [
            "The entire world dances inside the ego of ignorance,",
            "Just as a monkey dances every day at a juggler's hand,",
            "Only to some rare Gurmukh does deep seated stillness come—",
            "The one whom true saints, says Saami, linked to the Unseen Goal.",
        ],
        "poetic_hi": (
            "अविद्या के अहंकार में सारा जग नाच रहा,\n"
            "बाज़ीगर के हाथ पर बंदर ज्यों रोज़ नाच रहा;\n"
            "किसी विरले गुरमुख को ही सच्ची शांति मिली—\n"
            "सामी! जिसे सच्चे संत ने अलख से जोड़ दिया।"
        ),
        "poetic_en": (
            "The whole world dances madly in ignorance's pride,\n"
            "Just like a trained monkey at a juggler's snapping side.\n"
            "Calm stillness visits only one Gurmukh rare and whole—\n"
            "Whom honest saints have tethered straight unto the Unseen Goal."
        ),
        "explanation_hi": "जब तक अहंकार डोरी थामे है, मनुष्य स्वतंत्र नहीं बल्कि मदारी के इशारे पर नाचने वाले बंदर जैसा है। सच्चे संत की संगत उस डोरी को काटकर शांत करती है।",
        "explanation_en": "Ego pulls the strings while we mistake the dance for freedom. Meeting true saints snaps the juggler's cord and brings quiet stillness.",
    },
    {
        "uid": "saami_avidya_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Avidya (Alif)",
        "book_page": 39,
        "pdf_page": 54,
        "variants_note": "gl. फास = फंदा; सापुरसु = सत्पुरुष; हाउ = हार",
        "lines_dev": [
            "दुखी सभु संसारु, फातो अविदिया फास में,",
            "सुखी विरलो सापुरसु, कढियो जंहिं अहंकारु,",
            "सामी सॼणु हारु, पाई परचियो पाण में।",
        ],
        "lines_roman": [
            "dukhī sabhu saṁsāru, phāto avidiyā phāsa meṁ,",
            "sukhī viralo sāpurasu, kaḍhiyo jaṁhiṁ ahaṁkāru,",
            "sāmī saɉaṇu hāru, pāī paraciyo pāṇa meṁ.",
        ],
        "hi": [
            "सारा संसार अविद्या के फंदे में फँसकर दुखी हो रहा है,",
            "कोई विरला सत्पुरुष ही सुखी है जिसने अहंकार को बाहर निकाल फेंका,",
            "सामी कहते हैं, वह प्रियतम के प्रेम का हार पहनकर अपने आप में मग्न रहता है।",
        ],
        "en": [
            "All the world sits miserable, trapped in ignorance's snare,",
            "Happy is the rare noble soul who cast out ego's weight—",
            "Wearing the Beloved's garland, says Saami, attuned inside himself.",
        ],
        "poetic_hi": (
            "अविद्या के फंदे में फँस जग सारा दुखी है,\n"
            "जिसने अहं निकाला बस वही सत्पुरुष सुखी है;\n"
            "सामी! प्रियतम का हार पहने वह आपे में मगन रहे।"
        ),
        "poetic_en": (
            "Caught fast inside the snare of nescience, all the world complains;\n"
            "One rare true soul casts out his pride and walks unbound by chains,\n"
            "Garlanded in the Beloved's grace, content where Self remains."
        ),
        "explanation_hi": "सुख और दुख का सीधा गणित है—अहंकार भीतर हो तो अविद्या का फंदा दुख देगा; अहंकार निकाल फेंको तो प्रियतम-प्रेम की माला स्वतः गले पड़ जाती है।",
        "explanation_en": "Ego tightens ignorance's noose; dropping ego immediately garlands the seeker in calm joy within the Self.",
    },
    {
        "uid": "saami_avidya_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Avidya (Alif)",
        "book_page": 39,
        "pdf_page": 54,
        "variants_note": "gl. भूत = पैदा करने वाला; चेतन = परमात्मा; var. मिड़योई (को)",
        "lines_dev": [
            "बिना दर दरे, तो जगतु सभोई जीअ में,",
            "अण हूंदी अविदिया भूत खे, सही कोन करे,",
            "विरले कंहिं गुरमुख कियो, पोची पतु परे,",
            "सामी ॾिसी तरे, सभु चमत्कारु चेतन जो।",
        ],
        "lines_roman": [
            "binā dara dare, to jagatu sabhoī jīa meṁ,",
            "aṇa hūṁdī avidiyā bhūta khe, sahī kona kare,",
            "virale kaṁhiṁ guramukha kiyo, pocī patu pare,",
            "sāmī ɗisī tare, sabhu camatakāru cetana jo.",
        ],
        "hi": [
            "सारा जगत अपने मन में बिना किसी द्वार के ही भटकता-डरता रहता है,",
            "इस अस्तित्वहीन अविद्या के भूत को कोई ठीक से पहचानता नहीं,",
            "किसी विरले गुरमुख ने आवरण (पर्दे) को परे हटा दिया,",
            "और, सामी कहते हैं, सब ओर शुद्ध चेतना का चमत्कार देखकर तर गया।",
        ],
        "en": [
            "The whole world runs from door to door where no door stands,",
            "None sees straight through the phantom ghost of unreal nescience,",
            "Only some rare Gurmukh pushed the covering veil aside,",
            "And seeing all as consciousness's wonder, says Saami, crossed over.",
        ],
        "poetic_hi": (
            "बिन दरवाज़े सारा जग मन में दर-दर डोलता है,\n"
            "अविद्या के झूठे भूत को कोई न सही बोलता है;\n"
            "किसी विरले गुरमुख ने पर्दा परे हटा दिया—\n"
            "सामी! सब में चेतन का चमत्कार देख पार उतर गया।"
        ),
        "poetic_en": (
            "Where no door exists, the crowd knocks anxiously from door to door,\n"
            "Never naming nescience's ghost for the nothing at its core.\n"
            "One rare Gurmukh slid back the veil and laughed to see the whole—\n"
            "Every spark a miracle of one conscious living Soul."
        ),
        "explanation_hi": "जिस पल अविद्या का पर्दा हटता है, जगत शत्रु नहीं रहता बल्कि 'सभु चमत्कारु चेतन जो' (एक ही परम चेतना की अद्भुत लीला) दिखाई देता है।",
        "explanation_en": "Lift the veil of phantom nescience and the threatening world dissolves into 'the miracle of pure Consciousness.'",
    },
    {
        "uid": "saami_avidya_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Avidya (Alif)",
        "book_page": 39,
        "pdf_page": 54,
        "variants_note": "gl. भीख = माँगना; classic sleeping-king beggar simile",
        "lines_dev": [
            "सभ जी घरु आहे, ब्रह्म पदारथु राम धनु,",
            "अविदिया जीअ अंधा किया, विया विञाई,",
            "जीअं राजा निंड में, भीख करे काई,",
            "सतिगुर जाॻाई, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "sabha jī gharu āhe, brahma padārathu rāma dhanu,",
            "avidiyā jīa aṁdhā kiyā, viyā viñāī,",
            "jīaṁ rājā niṁḍa meṁ, bhīkha kare kāī,",
            "satigura jāɠāī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "ब्रह्म-पदार्थ और राम-धन तो सबके ही घर में विद्यमान है,",
            "पर अविद्या ने जीवों को अंधा कर दिया और वे उसे गँवा बैठे,",
            "जैसे कोई राजा गहरी नींद में सपना देखकर भीख माँग रहा हो—",
            "सामी कहते हैं, सतगुरु जगा दें तो वह तुरंत सुखी हो जाए।",
        ],
        "en": [
            "The treasure of Brahman and Ram's wealth rest inside everyone's home,",
            "Yet ignorance blinded souls, and they let it slip away—",
            "Like a king asleep begging alms from door to door in a dream!",
            "Once the true Guru wakes him, says Saami, happiness returns at once.",
        ],
        "poetic_hi": (
            "ब्रह्म-पदार्थ और राम-धन सबके ही घर रखा है,\n"
            "अविद्या ने अंधा किया, सो जीवों ने गँवा रखा है;\n"
            "जैसे राजा नींद में घर-घर भीख माँगता फिरे—\n"
            "सतगुरु जगा दें सामी, पल भर में सुख आ खड़ा है!"
        ),
        "poetic_en": (
            "Brahman's jewel and Ram's own gold sit inside every chest,\n"
            "Yet blinded by forgetfulness, souls miss what they possess.\n"
            "Just like a king who begs for bread inside a heavy dream—\n"
            "Till the Guru shakes him wide awake to see his kingdom gleam!"
        ),
        "explanation_hi": "जीव दरिद्र नहीं है—वह सोया हुआ सम्राट है! सतगुरु उसे कुछ नया धन नहीं देते, केवल नींद से जगाकर उसके ही घर में रखा राम-धन दिखा देते हैं।",
        "explanation_en": "Like a dreaming monarch begging pennies, the soul forgets the treasure already lying inside its own home. The Guru's wake-up call restores royalty instantly.",
    },
    {
        "uid": "saami_avidya_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Avidya (Alif)",
        "book_page": 40,
        "pdf_page": 55,
        "variants_note": "vivid image: datura intoxicant ('धातूरो')",
        "lines_dev": [
            "अविदिया मन रची, सा विड़ही वेठी मन खे,",
            "जीअं धातूरो तार में, मारे पाणु पची,",
            "को परेमी पियो परतीति सां, बला कों बची,",
            "जंहिंके समुझ सची, सामी ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "avidiyā mana racī, sā viṛahī veṭhī mana khe,",
            "jīaṁ dhātūro tāra meṁ, māre pāṇu pacī,",
            "ko paremī piyo paratīti sāṁ, balā koṁ bacī,",
            "jaṁhiṁke samujha sacī, sāmī ɗinī satigurūa.",
        ],
        "hi": [
            "मन से उपजी अविद्या स्वयं ही मन से लिपटकर भिड़ बैठी है,",
            "जैसे धतूरे के नशे में व्यक्ति स्वयं को ही झुलसाकर मार डालता है,",
            "कोई प्रेमी अटूट विश्वास के सहारे इस बला से बच निकला,",
            "जिसे, सामी कहते हैं, सतगुरु ने सच्ची समझ प्रदान की।",
        ],
        "en": [
            "Bred by the mind, ignorance sits grappling with the mind itself,",
            "Like one drugged on datura who beats and ruins himself,",
            "Only some lover escaped this plague through steadfast trust,",
            "Granted true understanding, says Saami, by the perfect Guru.",
        ],
        "poetic_hi": (
            "मन से जन्मी अविद्या मन से ही उलझ बैठी,\n"
            "धतूरे के नशे सी खुद को ही खपाने बैठी;\n"
            "कोई प्रेमी विश्वास से इस बला से बच गया—\n"
            "सामी! जिसे सतगुरु ने सच्ची समझ दे दी।"
        ),
        "poetic_en": (
            "Born of the mind, dark nescience turns to wrestle with the mind,\n"
            "Like datura's bitter wine that leaves the drinker bruised and blind.\n"
            "One lover slipped past all her harm through steady trust and grace—\n"
            "Blessed with real understanding from the Guru's shining face."
        ),
        "explanation_hi": "अविद्या कहीं बाहर से नहीं आती—मन ही उसे पैदा करता है और फिर उसी से लड़कर थकता है। धतूरे का नशा केवल सतगुरु से प्राप्त सच्चे विवेक से उतरता है।",
        "explanation_en": "Mind-born ignorance resembles datura poisoning: the afflicted mind fights and wounds itself. True Guru-given clarity sobers it at once.",
    },
    {
        "uid": "saami_avidya_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Avidya (Alif)",
        "book_page": 40,
        "pdf_page": 55,
        "variants_note": "var. जीअ (गर)",
        "lines_dev": [
            "अविदिया रची मन, भुली सुध सरूप कों,",
            "सा घेरी वेठी मन खे, अहिड़ी ॾाइणि रन,",
            "समुझी ॾिसु हरिजन, तूं ॾेई सुरति सरूप खे।",
        ],
        "lines_roman": [
            "avidiyā racī mana, bhulī sudha sarūpa koṁ,",
            "sā gherī veṭhī mana khe, ahiṛī ɗāiṇi rana,",
            "samujhī ɗisu harijana, tūṁ ɗeī surati sarūpa khe.",
        ],
        "hi": [
            "शुद्ध स्वरूप की सुध भूलकर मन ने स्वयं अविद्या रच ली,",
            "अब वही डाइन जैसी अविद्या मन को घेरकर बैठ गई है,",
            "हे हरिजन! अब समझकर देख—तू अपनी सुरति निज स्वरूप की ओर लगा दे।",
        ],
        "en": [
            "Forgetting its own pure Form, the mind invented ignorance,",
            "And now that fierce witch sits encircling the mind itself,",
            "Look with insight, O servant of Hari—turn your mindfulness back to the Self.",
        ],
        "poetic_hi": (
            "शुद्ध रूप भूलकर मन ने खुद अविद्या गढ़ी,\n"
            "अब वही डाइन चारों ओर घेर कर जा खड़ी;\n"
            "हे हरिजन! समझकर अपनी सुरति स्वरूप में जोड़ रे!"
        ),
        "poetic_en": (
            "Forgetting its pure native Form, the mind spun nescience's snare,\n"
            "And now that witch sits hedging it in shadow everywhere.\n"
            "Turn back your focus to the Self, O servant of the Lord!"
        ),
        "explanation_hi": "जिस पल शुद्ध स्वरूप से ध्यान हटा, उसी पल अविद्या ने घेरा डाल लिया। उपाय सीधा है—लड़ने के बजाय ध्यान ('सुरति') वापस स्वरूप की ओर मोड़ दो।",
        "explanation_en": "Forgetfulness builds the trap; remembering frees it. Redirecting attention ('surati') to the pure Self breaks the witch's encirclement.",
    },
    {
        "uid": "saami_avidya_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Avidya (Alif)",
        "book_page": 40,
        "pdf_page": 55,
        "variants_note": "gl. मणी = झूठी अकड़/कौड़ी; कला = हुनर/ज्ञान",
        "lines_dev": [
            "बारी हिक बला, विड़ही वेठी सभ खे,",
            "जोड़ी जीअनि खे हणे, थी रातियूं ॾींहं कला,",
            "मोड़ी मुंहं मणीअ कों, विया के विरला,",
            "जिनखे गियान कला, सामी ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "bārī hika balā, viṛahī veṭhī sabha khe,",
            "joṛī jīani khe haṇe, thī rātiyūṁ ɗīṁhaṁ kalā,",
            "moṛī muṁhaṁ maṇīa koṁ, viyā ke viralā,",
            "jinakhe giyāna kalā, sāmī ɗinī satigurūa.",
        ],
        "hi": [
            "यह एक प्रचंड बला सबको लपेटकर बैठी हुई है,",
            "दिन-रात तरह-तरह की चालाकियाँ कर यह जीवों को आहत करती रहती है,",
            "कुछ ही विरले इस झूठे अहं/कौड़ी से मुँह मोड़कर पार गए,",
            "जिन्हें, सामी कहते हैं, सतगुरु ने ज्ञान की सच्ची कला सिखा दी।",
        ],
        "en": [
            "A mighty calamity sits grappling with everyone alike,",
            "Day and night plying new tricks, she strikes all living souls,",
            "Only a rare few turned away from her hollow glitter—",
            "Those whom the true Guru taught the art of wisdom, says Saami.",
        ],
        "poetic_hi": (
            "एक बड़ी बला है जो सबको लपेट बैठी,\n"
            "रात-दिन नए छल रच जीवों को मार बैठी;\n"
            "कोई विरले ही झूठे मान से मुँह मोड़ पाए—\n"
            "सामी! जिन्हें सतगुरु ने ज्ञान की कला सिखाई।"
        ),
        "poetic_en": (
            "One fierce calamity wraps tight around each living breast,\n"
            "Day and night striking every soul with tricks that never rest.\n"
            "Only a rare few turned their face from false pride's glitter cheap—\n"
            "Taught by the true Guru that skill of wisdom clear and deep."
        ),
        "explanation_hi": "अविद्या के छल की काट तर्क नहीं बल्कि 'गियान कला' (आत्म-ज्ञान का जीवंत कौशल) है, जो सतगुरु की सानिध्य से सीखने को मिलती है।",
        "explanation_en": "Only the living craft of wisdom ('giyāna kalā') received from the true Guru outwits ignorance's round-the-clock trickery.",
    },
    {
        "uid": "saami_avidya_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Avidya (Alif)",
        "book_page": 41,
        "pdf_page": 56,
        "variants_note": "gl. चंडाली = अशुद्ध/पलीत; वाच = वाणी/बढ़ाई; विलायत वाली = आध्यात्मिक लोक का स्वामी (सतगुरु)",
        "lines_dev": [
            "अविदिया चंडाली, विड़ही वेठी जीअ खे,",
            "जोड़ी विधाइं वाच जी, अण हूंदी जाली,",
            "निरपे राजु कसी करे, कियाईं कंगाली,",
            "विलायत वाली, को सामी ते सायो करे।",
        ],
        "lines_roman": [
            "avidiyā caṁḍālī, viṛahī veṭhī jīa khe,",
            "joṛī vidhāiṁ vāca jī, aṇa hūṁdī jālī,",
            "nirape rāju kasī kare, kiyāīṁ kaṁgālī,",
            "vilāyata vālī, ko sāmī te sāyo kare.",
        ],
        "hi": [
            "यह अपवित्र अविद्या जीव से चिपटकर भिड़ बैठी है,",
            "उसने व्यर्थ के शब्दों और कल्पना की नकली जाली फैला रखी है,",
            "राजा (आत्मा) का राज्य छीनकर उसने उसे कंगाल बना दिया—",
            "आध्यात्मिक लोक के स्वामी (सतगुरु) ही सामी पर कृपा-छाया करें!",
        ],
        "en": [
            "Impure ignorance sits locked in battle with the soul,",
            "Weaving an unreal mesh of hollow talk and endless claims,",
            "Robbing the sovereign king of his throne, she left him destitute—",
            "May the Master of the spiritual realm cast His shade on Saami!",
        ],
        "poetic_hi": (
            "पलीत अविद्या जीव के गले आ चिपटी है,\n"
            "बिन वजूद की बातों का जाल फैला बैठी है;\n"
            "राजा का राज छीन उसे कंगाल बना दिया—\n"
            "सामी पर आतम-स्वामी सतगुरु छाया करें रे!"
        ),
        "poetic_en": (
            "Foul ignorance sits clinging close to wrestle with the soul,\n"
            "Weaving unreal webs of talk that claim a kingdom whole.\n"
            "She stripped a royal sovereign bare to beg beside the gate—\n"
            "Lord of the inner realm, cast shade on Saami's weary state!"
        ),
        "explanation_hi": "'विलायत वाली' (आध्यात्मिक जगत का स्वामी) सतगुरु के प्रति अत्यंत भावपूर्ण पुकार है—वही अविद्या द्वारा छीना गया आत्म-राज्य वापस दिला सकते हैं।",
        "explanation_en": "'Master of the inner realm' ('vilāyata vālī') blends Sufi dignity with Vedanta: only the Satguru restores the sovereignty stolen by ignorance.",
    },
    {
        "uid": "saami_avidya_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Avidya (Alif)",
        "book_page": 41,
        "pdf_page": 56,
        "variants_note": "vivid rope-snake image echoing Avidya #1",
        "lines_dev": [
            "अविदिया मंझि आयो, मूरखु मने पाण खे,",
            "संसे जो सामी चए, भूत पनीअ लायो,",
            "जीअं भोली पाण खे, फंदरी फासायो,",
            "ॾूरों ॾेखायो, नांगु ॾिसी लूड़ीअ में।",
        ],
        "lines_roman": [
            "avidiyā maṁjhi āyo, mūrakhu mane pāṇa khe,",
            "saṁse jo sāmī cae, bhūta panīa lāyo,",
            "jīaṁ bholī pāṇa khe, phaṁdarī phāsāyo,",
            "ɗūroṁ ɗekhāyo, nāṁgu ɗisī lūṛīa meṁ.",
        ],
        "hi": [
            "अविद्या के भीतर आकर मूर्ख स्वयं को (देह/सीमित) मान बैठा,",
            "सामी कहते हैं, उसने अपने ही ऊपर संशय का भूत सवार कर लिया,",
            "जैसे कोई भोला प्राणी अपने ही फंदे में स्वयं को फँसा ले,",
            "और दूर से ही रस्सी में साँप देखकर घबरा उठे।",
        ],
        "en": [
            "Stepping inside ignorance, the fool accepts a false self-image,",
            "Summoning a ghost of doubt straight onto his own head, says Saami,",
            "Like a naive soul tangling himself in his very own noose,",
            "Startled from afar at a snake imagined in a rope.",
        ],
        "poetic_hi": (
            "अविद्या में फँस मूर्ख खुद को ही देह मान बैठा,\n"
            "सामी! संशय का भूत अपने आप सिर बैठा;\n"
            "भोले प्राणी की तरह खुद ही फंदे में उलझा—\n"
            "दूर से रस्सी में साँप देख डरकर चीख बैठा।"
        ),
        "poetic_en": (
            "Stepping into nescience's fog, the fool accepts a lie,\n"
            "Haunting himself with ghosts of doubt beneath a quiet sky.\n"
            "Just like a simpleton caught fast inside a snare he laid—\n"
            "Flung back in panic from a rope he took for cobra's blade."
        ),
        "explanation_hi": "भय का भूत बाहर नहीं बैठा—हम स्वयं रस्सी को साँप मानकर दूर से ही घबरा जाते हैं और अपने ही हाथों बंधन में फँसते हैं।",
        "explanation_en": "Fear always stands at a distance from clarity. The ghost of doubt survives only until we step close enough to inspect the rope.",
    },
    {
        "uid": "saami_avidya_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Avidya (Alif)",
        "book_page": 41,
        "pdf_page": 56,
        "variants_note": "var. परची (को) for रची",
        "lines_dev": [
            "तिड़ो जीअ अंधो, अविदिया मंझि अची करे,",
            "ॾई वेठो पाणहीं, अॻियों सुख संदो,",
            "रातियूं ॾींहं धंधो, सामी रची सिखटो।",
        ],
        "lines_roman": [
            "tiṛo jīa aṁdho, avidiyā maṁjhi acī kare,",
            "ɗaī veṭho pāṇahī, aɠiyoṁ sukha saṁdo,",
            "rātiyūṁ ɗīṁhaṁ dhaṁdho, sāmī racī sikhaṭo.",
        ],
        "hi": [
            "अविद्या में आकर अंधा जीव भीतर से तितर-बितर व व्याकुल हो गया,",
            "वह अपने आगे ही रखे सच्चे सुख को स्वयं छोड़कर बैठ गया,",
            "सामी कहते हैं, और दिन-रात व्यर्थ धंधों में लिप्त होकर भटकता रहता है।",
        ],
        "en": [
            "Entering ignorance, the blinded soul splits into restlessness,",
            "Turning away by itself from the joy standing right before it,",
            "Caught day and night, says Saami, inside exhausting schemes.",
        ],
        "poetic_hi": (
            "अविद्या में पड़ अंधा जीव व्याकुल हो भटका,\n"
            "आगे ही धरा सुख छोड़ आप ही दूर लटका;\n"
            "सामी! रात-दिन झूठे धंधों में ही उलझ रहा रे।"
        ),
        "poetic_en": (
            "Blinded by nescience, the poor soul fractures into care,\n"
            "Turning its back upon the bliss already waiting there—\n"
            "Caught day and night in busy toil that vanishes to air."
        ),
        "explanation_hi": "सच्चा सुख भविष्य में नहीं, ठीक आगे ('अॻियों') रखा है—पर व्यर्थ के दिन-रात के धंधे हमें उसकी ओर देखने ही नहीं देते।",
        "explanation_en": "Contentment rests directly ahead, yet frantic round-the-clock busyness keeps our back turned to it.",
    },
    {
        "uid": "saami_avidya_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Avidya (Alif)",
        "book_page": 42,
        "pdf_page": 57,
        "variants_note": "var. तॾे (को, गिया), जॾहीं (को, गिया), ते में (गर); gl. भरमु = पत/भ्रम",
        "lines_dev": [
            "कलपित सिध कियो, अण हूंदो संसारु सभु,",
            "सुपने में सामी चए, जीअं नाना रूपु थियो,",
            "पाणु भुलाई पांहिंजो, संसे मंझि पियो,",
            "तॾे भरमु वियो, जॾे जाॻी जुड़ियो पाण सां।",
        ],
        "lines_roman": [
            "kalapita sidha kiyo, aṇa hūṁdo saṁsāru sabhu,",
            "supane meṁ sāmī cae, jīaṁ nānā rūpu thiyo,",
            "pāṇu bhulāī pāṁhiṁjo, saṁse maṁjhi piyo,",
            "taɗe bharamu viyo, jaɗe jāɠī juṛiyo pāṇa sāṁ.",
        ],
        "hi": [
            "इस अस्तित्वहीन समस्त संसार को कल्पना ने ही सिद्ध (सच्चा-सा) कर दिया,",
            "सामी कहते हैं, जैसे स्वप्न में अनेक रूप प्रकट हो जाते हैं,",
            "अपने आप को भुलाकर जीव संशय में आ गिरा—",
            "और भ्रम तभी गया जब वह जागकर स्वयं अपने आप से जुड़ गया।",
        ],
        "en": [
            "Imagination alone rendered this un-existent world seemingly real,",
            "Just as countless shapes arise inside a dream, says Saami;",
            "Forgetting his own Self, he tumbled deep in doubt—",
            "And error fled the instant he woke and reunited with himself.",
        ],
        "poetic_hi": (
            "कल्पना ने ही यह न होने वाला जग सच कर दिखाया,\n"
            "सामी! जैसे सपने में नाना रूप निकल आया;\n"
            "खुद को भूलकर जीव गहरे संशय में गिर गया—\n"
            "भ्रम तभी मिटा जब जागकर निज से जुड़ पाया।"
        ),
        "poetic_en": (
            "Fancy alone made this unreal world seem carved of stone,\n"
            "Just as a host of shifting shapes fills up a dream alone.\n"
            "Forgetting self, the soul fell down inside a cloud of doubt—\n"
            "And error died the breath it woke and saw within, without."
        ),
        "explanation_hi": "जैसे स्वप्न को किसी हथियार से नहीं बल्कि जागकर समाप्त किया जाता है, वैसे ही संसार-भ्रम केवल स्वयं से जुड़ने ('जुड़ियो पाण सां') से मिटता है।",
        "explanation_en": "Dreams do not break under force—only waking ends them. Reunion with one's own Self dispels the entire dream of doubt instantly.",
    },
    {
        "uid": "saami_avidya_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Avidya (Alif)",
        "book_page": 42,
        "pdf_page": 57,
        "variants_note": "var. कियो (को); मान (गर); echoes #16 with call to 'सुध विचारु'",
        "lines_dev": [
            "अण हूंदो संसारु, कलपित करे सिध थियो,",
            "जीअं सुपने में सिध थियो, नाना विध वहंवारु,",
            "समुझी ॾिसु सामी चए, करे सुध विचारु,",
            "त अविदिया जो अहंकारु, मिटी वञे ई मन मों।",
        ],
        "lines_roman": [
            "aṇa hūṁdo saṁsāru, kalapita kare sidha thiyo,",
            "jīaṁ supane meṁ sidha thiyo, nānā vidha vahaṁvāru,",
            "samujhī ɗisu sāmī cae, kare sudha vicāru,",
            "ta avidiyā jo ahaṁkāru, miṭī vañe ī mana moṁ.",
        ],
        "hi": [
            "यह अस्तित्वहीन संसार केवल कल्पना से ही सिद्ध प्रतीत होता है,",
            "जैसे स्वप्न में तरह-तरह के व्यवहार सच्चे बन जाते हैं,",
            "सामी कहते हैं, शुद्ध विवेक-विचार करके स्वयं समझकर देख लो—",
            "तो अविद्या का सारा अहंकार इसी मन से अभी मिट जाए।",
        ],
        "en": [
            "This non-existent world appears real solely through imagination,",
            "Just as varied transactions feel completely solid in a dream;",
            "Look with clear reflection, says Saami, and understand it well—",
            "And the pride of ignorance vanishes straight out of your mind.",
        ],
        "poetic_hi": (
            "न होने वाला जग बस कल्पना से सच्चा लगता है,\n"
            "सपने में जैसे सारा व्यवहार खरा लगता है;\n"
            "शुद्ध विचार करके सामी एक बार देख तो ले—\n"
            "अविद्या का अहंकार अभी मन से मिट जाता है!"
        ),
        "poetic_en": (
            "Fancy dresses up a world that never truly grew,\n"
            "As bargains inside sleeping dreams look solid, loud, and true.\n"
            "Pause once with clean reflection, says Saami, look within—\n"
            "And ignorance's pride dissolves as though it had not been."
        ),
        "explanation_hi": "'सुध विचारु' (शुद्ध आत्म-विवेक) ही सबसे तेज़ औषधि है; एक बार शांत होकर जाँचते ही अहंकार के पाँव उखड़ जाते हैं।",
        "explanation_en": "Clear, calm inquiry ('sudha vicāru') needs no decade of struggle—one honest look dissolves ignorance's pride from the mind.",
    },
    {
        "uid": "saami_avidya_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Avidya (Alif)",
        "book_page": 42,
        "pdf_page": 57,
        "variants_note": "gl. निरमल = साफ़; आरूड़ी = कूड़े का ढेर/सद्गुरु-शरण (print note)",
        "lines_dev": [
            "कलपित जी कूड़ी, चोट लगी हिन जीअ खे,",
            "चाह रखियाईं चित्त में, चमारी चुहड़ी,",
            "तंहिं विञायो घर जी, निज निरमल मूड़ी,",
            "कधी आरूड़ी, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "kalapita jī kūṛī, coṭa lagī hina jīa khe,",
            "cāha rakhiyāīṁ citta meṁ, camārī cuhaṛī,",
            "taṁhiṁ viñāyo ghara jī, nija niramala mūṛī,",
            "kadhī ārūṛī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "इस जीव को कल्पना की झूठी और गहरी चोट लग गई है,",
            "अपने चित्त में इसने तुच्छ और मलिन इच्छाएँ पाल रखी हैं,",
            "जिससे इसने अपने घर की निज निर्मल पूँजी (आत्म-धन) गँवा दी,",
            "सामी कहते हैं, इस कूड़े (कल्पना-मैल) को बाहर फेंक दे तो सुखी हो जाए।",
        ],
        "en": [
            "A false blow struck this soul from hollow imagination,",
            "Nursing base, dusty cravings deep inside the heart,",
            "It squandered the clean native capital of its own house—",
            "Sweep out that trash-heap, says Saami, and joy is yours.",
        ],
        "poetic_hi": (
            "कल्पना की झूठी चोट इस जीव को आ लगी है,\n"
            "मन में मलिन कामनाएँ भरकर यूँ बैठ गई है;\n"
            "अपनी ही निज निर्मल पूँजी इसने गँवा डाली—\n"
            "सामी! यह कूड़ा बाहर फेंक दो, अभी सुखी हो जाओ!"
        ),
        "poetic_en": (
            "A phantom blow struck down this soul from fancy's hollow fist,\n"
            "Till nursing dusty cravings, its native wealth was missed.\n"
            "Sweep clean the heap of rubbish gathered round the inner door—\n"
            "And peace, says Saami, settles back forevermore."
        ),
        "explanation_hi": "'निज निरमल मूड़ी' (हमारा मूल, शुद्ध आत्म-धन) कहीं खोया नहीं—बस मलिन कामनाओं के कूड़े ('आरूड़ी') से ढक गया है; उसे निकालते ही सहज सुख वापस मिलता है।",
        "explanation_en": "Sweeping away the accumulated trash-heap of stale wishes uncovers the pure native capital ('niramala mūṛī') resting right inside.",
    },
    {
        "uid": "saami_avidya_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Avidya (Alif)",
        "book_page": 43,
        "pdf_page": 58,
        "variants_note": "var. अखिन (को), मञी (को), पंहिंजी (को); vivid gust-of-wind image ('झोलो')",
        "lines_dev": [
            "अविदिया जो झोलो, यारी लॻो जीअ खे,",
            "तंहिं कला सभ कढी करे, सामी कियो भोलो,",
            "अची वयो अखियन ते, अण हूंदो ओलो,",
            "भरम जो भोलो, मनी वेठो पाण में।",
        ],
        "lines_roman": [
            "avidiyā jo jholo, yārī laɠo jīa khe,",
            "taṁhiṁ kalā sabha kaḍhī kare, sāmī kiyo bholo,",
            "acī vayo akhiyana te, aṇa hūṁdo olo,",
            "bharama jo bholo, manī veṭho pāṇa meṁ.",
        ],
        "hi": [
            "हे मित्र! जीव को अविद्या की तेज़ आँधी (झोंका) लग गई है,",
            "सामी कहते हैं, उसने सारी सूझ-बूझ निकालकर जीव को भोला-मूढ़ बना दिया,",
            "आँखों के सामने एक अस्तित्वहीन पर्दा (ओला) आकर तन गया,",
            "और वह भ्रम के इस धोखे को ही अपने भीतर सच मान बैठा।",
        ],
        "en": [
            "O friend, a fierce gust of ignorance struck the living soul,",
            "Stripping away its skill and leaving it stunned and naive, says Saami;",
            "An unreal screen dropped straight before its very eyes,",
            "And it sits taking that mirage of error for its own true self.",
        ],
        "poetic_hi": (
            "हे मित्र! अविद्या का झोंका जो जीव को आ लगा,\n"
            "सारी समझ निकालकर सामी उसे भोला बना गया;\n"
            "आँखों पर बिन वजूद का एक पर्दा आ पड़ा—\n"
            "भ्रम के इसी धोखे को वह अपना आप मान बैठा।"
        ),
        "poetic_en": (
            "A sudden squall of ignorance blew straight across the soul,\n"
            "Swept off its wit and left it simple, missing half the whole.\n"
            "An unreal veil dropped flat across its ordinary sight—\n"
            "And sitting behind the screen, it swears the darkness is the light."
        ),
        "explanation_hi": "'झोलो' और 'ओलो'—एक झोंका जो आँखों पर अदृश्य पर्दा डाल देता है। असलियत वहीं सामने है, बस कल्पना का वह झीना पर्दा हटाने की देर है।",
        "explanation_en": "Reality stands completely unobstructed behind the thin screen ('olo') dropped by ignorance's gust.",
    },
    {
        "uid": "saami_avidya_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Avidya (Alif)",
        "book_page": 43,
        "pdf_page": 58,
        "variants_note": "gl. अनाड़ी = अणसधरी/अज्ञानी; मुनाई = कूड़ाई; ताड़ी = लत/आग; var. खे (गर), पांहिंजी (गर, गिया)",
        "lines_dev": [
            "अविदिया अनाड़ी, कोड़िन किया कीतरा,",
            "मनाई मस्तान थिया, सामी सिर दाढ़ी,",
            "लाई विया लोक में, तमा जी ताड़ी,",
            "कलपित कुहाड़ी, हणनि पांहिंजे पाण खे।",
        ],
        "lines_roman": [
            "avidiyā anāṛī, koṛina kiyā kītarā,",
            "manāī mastāna thiyā, sāmī sira dāṛhī,",
            "lāī viyā loka meṁ, tamā jī tāṛī,",
            "kalapita kuhāṛī, haṇani pāṁhiṁje pāṇa khe.",
        ],
        "hi": [
            "अविवेकी अविद्या ने करोड़ों लोगों को अनजाना-मूर्ख बना दिया,",
            "सामी कहते हैं, सिर-दाढ़ी तक सफ़ेद हो गए फिर भी वे झूठे नशे में मदमस्त बने रहे,",
            "जगत में लालच की ताड़ी (लत) लगा कर सब चलते रहे,",
            "और कल्पना की कुहाड़ी से अपने ही आप को काटते रहे।",
        ],
        "en": [
            "Clumsy ignorance turned tens of millions into unlearned dupes,",
            "Even gray-haired and bearded, says Saami, they stay drunk on illusion,",
            "Steeped in the toddy of greed across the whole wide world—",
            "Striking their very own selves with the axe of imagination!",
        ],
        "poetic_hi": (
            "अनाड़ी अविद्या ने करोड़ों को बेसुध बना दिया,\n"
            "बाल-दाढ़ी पक गए पर नशा न उतरा सामी;\n"
            "लालच की ताड़ी पीकर दुनिया झूमती रही—\n"
            "कल्पना की कुहाड़ी अपने ही पाँव चलाती रही!"
        ),
        "poetic_en": (
            "Blind ignorance turned millions out unlearned in the way,\n"
            "Still drunken though both beard and crown have long since turned to gray.\n"
            "Swilling the bitter wine of greed through every busy lane—\n"
            "Swinging the axe of fancy straight into their own domain."
        ),
        "explanation_hi": "आयु बढ़ने ('सिर दाढ़ी') से विवेक नहीं आता। कल्पना की कुहाड़ी सबसे तेज़ वार बाहर नहीं, बल्कि स्वयं की शांति पर ही करती है।",
        "explanation_en": "Gray hair alone cures nothing. Swinging the axe of fantasy wounds no enemy—it chops down one's own inner peace.",
    },
    {
        "uid": "saami_avidya_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Avidya (Alif)",
        "book_page": 43,
        "pdf_page": 58,
        "variants_note": "var. गियात (गर, गिया) for गियानु; vivid thief metaphor ('चोर फती')",
        "lines_dev": [
            "अविदिया जीअ मथी, सामी कियो सरूप कों,",
            "वेठो पांहिंजो पाणहीं, आतम गियानु लुटी,",
            "सुपने में रुअंदो रहे, विधो चोर फती,",
            "कलपित कीर कती, बिना जाॻी पांहिंजी।",
        ],
        "lines_roman": [
            "avidiyā jīa mathī, sāmī kiyo sarūpa koṁ,",
            "veṭho pāṁhiṁjo pāṇahī, ātama giyānu luṭī,",
            "supane meṁ ruaṁdo rahe, vidho cora phatī,",
            "kalapita kīra katī, binā jāɠī pāṁhiṁjī.",
        ],
        "hi": [
            "ओ सामी! अविद्या ने जीव को उसके निज स्वरूप से विमुख कर मथ डाला,",
            "वह स्वयं ही अपना आत्म-ज्ञान लुटाए बैठा है,",
            "जैसे कोई व्यक्ति स्वप्न में चोर द्वारा ठगे जाने पर रोता रहे,",
            "बिना जागे ही वह कल्पना के उस्तरे (छुरे) से स्वयं को काटता रहता है।",
        ],
        "en": [
            "Ignorance churned the soul away from its true Form, says Saami,",
            "Leaving it seated there robbed of its own Self-knowledge,",
            "Weeping inside a dream as though a thief had broken in—",
            "Slashed by fantasy's blade while refusing to wake up.",
        ],
        "poetic_hi": (
            "अविद्या ने जीव को स्वरूप से मोड़ मथ डाला,\n"
            "खुद ही अपना आतम-ज्ञान लुटवाकर बैठ डाला;\n"
            "सपने में चोर की मार खाकर रोता रहता है—\n"
            "बिन जागे कल्पना की धार से खुद ही कटता है!"
        ),
        "poetic_en": (
            "Churning the soul away from Being, nescience stole its grace,\n"
            "Leaving it robbed of Self-knowing inside its very place.\n"
            "Weeping inside a dream as though a burglar cleared the shelf—\n"
            "Cut by a razor made of thought until it wakes itself."
        ),
        "explanation_hi": "चोर ने कोई असली धन नहीं चुराया—हम केवल स्वप्न में लुटने का रोना रो रहे हैं। जागते ही वह चोर और उसका छुरा दोनों ग़ायब हो जाते हैं।",
        "explanation_en": "No thief really stole Self-knowledge; the robbery happens only inside the dream of forgetfulness.",
    },
    {
        "uid": "saami_avidya_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Avidya (Alif)",
        "book_page": 44,
        "pdf_page": 59,
        "variants_note": "gl. साखी = साक्षी; सुध = साफ़/शुद्ध",
        "lines_dev": [
            "अविदिया जो अहंकारु, यारी लॻो जीअ खे,",
            "मनी वेठो पाणहीं, अण हूंदो संसारु,",
            "मिली साध संगत सां, करे न सुध विचारु,",
            "साखी सिरजणहारु, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "avidiyā jo ahaṁkāru, yārī laɠo jīa khe,",
            "manī veṭho pāṇahī, aṇa hūṁdo saṁsāru,",
            "milī sādha saṁgata sāṁ, kare na sudha vicāru,",
            "sākhī sirajaṇahāru, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "हे मित्र! जीव को अविद्या का अहंकार लग गया है,",
            "जिससे वह अस्तित्वहीन संसार को स्वयं ही सच मानकर बैठ गया,",
            "साधु-संगत में मिलकर भी यदि वह शुद्ध विचार न करे,",
            "तो, सामी कहते हैं, उसे वह साक्षी सृष्टिकर्ता बिल्कुल नहीं दिखाई देगा।",
        ],
        "en": [
            "O friend, the pride of ignorance has gripped the living soul,",
            "Making it take this un-existent world for solid truth;",
            "Even meeting saintly company, if it avoids pure reflection,",
            "It will never behold, says Saami, the witnessing Creator.",
        ],
        "poetic_hi": (
            "हे मित्र! अविद्या का अहंकार जो जीव को लगा,\n"
            "बिन वजूद के जग को वह सच मान बैठ रहा;\n"
            "साधु-संग मिलकर भी यदि शुद्ध विचार न करे—\n"
            "सामी! साक्षी सिरजनहार उसे कैसे दिखे भला?"
        ),
        "poetic_en": (
            "O friend, the pride of nescience holds tight within the breast,\n"
            "Declaring this unreal world the truest and the best.\n"
            "Even beside the holy saints, without clear inward thought—\n"
            "The witnessing Creator stays unseen, completely missed."
        ),
        "explanation_hi": "केवल बाहरी सत्संग में बैठने से लाभ अधूरा रहता है; जब तक 'सुध विचारु' (स्वयं के अनुभव पर शांत मनन) न हो, साक्षी परमात्मा प्रकट नहीं होता।",
        "explanation_en": "Physical presence in holy company is only the doorway; pure reflection ('sudha vicāru') is what opens sight of the witnessing Creator.",
    },
    {
        "uid": "saami_avidya_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Avidya (Alif)",
        "book_page": 44,
        "pdf_page": 59,
        "variants_note": "gl. किरतु = कर्म-धंधा; कपोल गियानु = कोरा/थोथा ज्ञान; var. मञी (को), तॾे (को), जॾहीं (को, गिया)",
        "lines_dev": [
            "अविदिया जो अैमानु, मिटे न किरतु करम सां,",
            "तोड़े सभ साधन करे, कथे कपोल गियानु,",
            "लधी तॾे निरबाणु, जॾे सामी जुड़ी सरूप सां।",
        ],
        "lines_roman": [
            "avidiyā jo aimānu, miṭe na kiratu karama sāṁ,",
            "toṛe sabha sādhana kare, kathe kapola giyānu,",
            "ladhī taɗe nirabāṇu, jaɗe sāmī juṛī sarūpa sāṁ.",
        ],
        "hi": [
            "अविद्या का यह गहरा भ्रम बाहरी कर्मकांडों से नहीं मिटता,",
            "चाहे कोई सारे साधन कर डाले और थोथा किताबी ज्ञान बखाने,",
            "सामी कहते हैं, निर्वाण तभी प्राप्त होता है जब आत्मा अपने स्वरूप से जुड़ जाती है।",
        ],
        "en": [
            "The stronghold of ignorance yields to no outward ritual or work,",
            "Though one perform every rite and recite empty borrowed lore—",
            "Nirvana arrives only when, says Saami, one unites with the true Self.",
        ],
        "poetic_hi": (
            "अविद्या का यह भ्रम कर्म-कांडों से नहीं मिटता,\n"
            "चाहे सब साधन करो और थोथा ज्ञान बखानो;\n"
            "निर्वाण तो सामी तभी मिला जब निज स्वरूप से जुड़े!"
        ),
        "poetic_en": (
            "No ritual labor wipes away dark nescience's stubborn claim,\n"
            "Though one perform a hundred rites and preach from empty fame.\n"
            "Nirvana dawns the hour, says Saami, Self unites with Self!"
        ),
        "explanation_hi": "कर्मकांड और कोरा शाब्दिक ज्ञान ('कपोल गियानु') अहंकार को और पुष्ट कर सकते हैं। सच्चा निर्वाण केवल स्वरूप में सीधे जुड़ने से ही मिलता है।",
        "explanation_en": "Empty book-learning and outward rites can even reinforce ego. Liberation arrives solely through direct union with one's own Being.",
    },
    {
        "uid": "saami_avidya_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Avidya (Alif)",
        "book_page": 44,
        "pdf_page": 59,
        "variants_note": "gl. कचु = नाकाम/काँच जैसी तुच्छ चीज़; var. खे (को)",
        "lines_dev": [
            "सदा जीअ जले, तो अविदिया जी अैमान में,",
            "आतम धनु छॾी करे, तो बंधे कचु पले,",
            "सियाणो जाणी पाण खे, कंहिंके कीन सले,",
            "सामी पाणु मले, तो मती पांहिंजी मुंहं ते।",
        ],
        "lines_roman": [
            "sadā jīa jale, to avidiyā jī aimāna meṁ,",
            "ātama dhanu chaɗī kare, to baṁdhe kacu pale,",
            "siyāṇo jāṇī pāṇa khe, kaṁhiṁke kīna sale,",
            "sāmī pāṇu male, to matī pāṁhiṁjī muṁhaṁ te.",
        ],
        "hi": [
            "जीव अविद्या के भ्रम में सदा जलता रहता है,",
            "आत्म-धन को छोड़कर वह तुच्छ काँच (नाशवान वस्तुएँ) अपने पल्ले बाँध लेता है,",
            "स्वयं को चतुर-सयाना मानकर वह किसी से यह भेद भी नहीं कहता—",
            "सामी कहते हैं, और इस तरह अपने ही मुँह पर कालिख (धूल) मल लेता है।",
        ],
        "en": [
            "The soul burns endlessly inside the creed of ignorance,",
            "Dropping the treasure of the Self to tie up worthless glass in its hem;",
            "Thinking itself clever, it tells the secret to no one—",
            "And smears dust, says Saami, straight across its own face.",
        ],
        "poetic_hi": (
            "अविद्या के भरम में जीव सदा ही जलता रहे,\n"
            "आतम-धन छोड़ पल्ले में काँच के टुकड़े बाँध रहे;\n"
            "खुद को सयाना जान किसी से भेद न कहे—\n"
            "सामी! यों वह अपने ही मुँह पर राख मलता रहे।"
        ),
        "poetic_en": (
            "Forever smoldering inside the rule of ignorance,\n"
            "It drops the Self's real gold to hoard dull shards of glass for pence.\n"
            "Believing itself clever, it keeps silent on its loss—\n"
            "And rubs dust on its own face, paying twice the heavy cost."
        ),
        "explanation_hi": "आत्म-धन (हीरा) छोड़कर सांसारिक आडंबर (काँच) बाँध लेना और ऊपर से स्वयं को सयाना मानना—यही अविद्या का सबसे बड़ा आत्म-धोखा है।",
        "explanation_en": "Trading the diamond of the Self for worthless shards of glass—while congratulating oneself on cleverness—is ignorance's sharpest irony.",
    },
]
