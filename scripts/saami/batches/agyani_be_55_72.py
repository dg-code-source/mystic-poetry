#!/usr/bin/env python3
"""Batch 5.4g: Agyani (Be) #55-72 (san_0570.pdf pp.157-162, book pp.142-147).

Chapter sloka_num: 110..127 (orig_sloka_num: 55..72 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "आधी रात और प्रभात, दिल में दीदार व सम-शीतल जीवन (भाग 1, अलिफ़ 1–55 व बे 1–72)",
    "theme_en": "Midnight and Dawn, Vision Inside the Heart and Cool Evenness (Alif #1–55 & Be #1–72)",
    "source_ref": "san_0570 Part 1, book pp. 105–147 (PDF pp. 120–162), Agyani (Alif #1–55, Be #1–72)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_055",
        "sloka_num": 110,
        "orig_sloka_num": 55,
        "sub_section": "Agyani (Be)",
        "book_page": 142,
        "pdf_page": 157,
        "variants_note": "midnight blindness vs eternal dawn ('सदाईं परभात') for awakened souls",
        "lines_dev": [
            "अंधा आधीअ रात, ॾिसनि मति मशाल री,",
            "ॿनी ॾेई पाण खे, कनि पराई तात,",
            "सामी सुजाॻनि खे, सदाईं परभात,",
            "पाई आतम ॻियात, इसथित रहनि अकास जान।",
        ],
        "lines_roman": [
            "aṁdhā ādhīa rāta, ɗisani mati maśāla rī,",
            "ɓanī ɗeī pāṇa khe, kani parāī tāta,",
            "sāmī sujāɠani khe, sadāīṁ parabhāta,",
            "pāī ātama ɠiyāta, isathita rahani akāsa jāna.",
        ],
        "hi": [
            "विवेक की मशाल के बिना अंधों को आधी रात जैसा घुप अँधेरा दिखता है,",
            "स्वयं को बाँधकर वे दूसरों की ही नक़ल और पराई चाह करते रहते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों के लिए सदा ही निर्मल प्रभात खिली रहती है—",
            "आत्म-ज्ञान पाकर वे आकाश की भाँति अचल बने रहते हैं।",
        ],
        "en": [
            "Without wisdom's torch, blind eyes see only deep midnight,",
            "Tying themselves down while chasing borrowed desires;",
            "Yet for awakened souls, says Saami, eternal dawn shines bright—",
            "Grounded in Self-knowledge, standing steady like the sky.",
        ],
        "poetic_hi": (
            "बिन मति की मशाल अंधों को आधी रात दिखे,\n"
            "खुद को बाँधकर वे पराई तात किया करें;\n"
            "जागृत जनों को सामी सदा ही प्रभात खिली—\n"
            "आतम-ज्ञान पा आकाश से अचल बने रहें!"
        ),
        "poetic_en": (
            "Without insight's torch, the blind walk lost in midnight black,\n"
            "Binding themselves up to chase another's hollow track.\n"
            "For wide-awake hearts, says Saami, endless morning breaks—\n"
            "Steady as the open sky where quiet knowing wakes."
        ),
        "explanation_hi": "'सुजाॻनि खे सदाईं परभात'—अज्ञानी की रात बाहर नहीं भीतर है; आत्म-ज्ञान मिलते ही सदा के लिए प्रभात हो जाती है।",
        "explanation_en": "Midnight lives in borrowed craving; Self-knowledge opens a dawn that never sets.",
    },
    {
        "uid": "saami_agyani_be_056",
        "sloka_num": 111,
        "orig_sloka_num": 56,
        "sub_section": "Agyani (Be)",
        "book_page": 142,
        "pdf_page": 157,
        "variants_note": "fn.1 सावधानु = ख़बरदार; faint ink near middle of line 1 read from context as 'अहं-मद माया काया कुल जो'",
        "lines_dev": [
            "अंधा कनि अणअणु, माया काया कुल जो,",
            "कालु न ॾिसनि कंध ते, कसियो वेठो कानु,",
            "विरलो को गुरमुख रहे, सामी सावधानु,",
            "जंहिंखे आतम ॻियानु, सुत ॾिनो सतिगुरूअ।",
        ],
        "lines_roman": [
            "aṁdhā kani aṇaaṇu, māyā kāyā kula jo,",
            "kālu na ɗisani kaṁdha te, kasiyo veṭho kānu,",
            "viralo ko guramukha rahe, sāmī sāvadhānu,",
            "jaṁhiṁkhe ātama ɠiyānu, suta ɗino satigurūa.",
        ],
        "hi": [
            "अंधे लोग माया, काया और कुल के व्यर्थ कण-कण का हिसाब करते रहते हैं,",
            "कंधे पर तीर ताने बैठे काल को वे देख ही नहीं पाते,",
            "सामी कहते हैं, कोई विरला गुरमुख ही सावधान और सचेत रहता है—",
            "जिसे सतगुरु ने शुद्ध आत्म-ज्ञान प्रदान कर दिया है।",
        ],
        "en": [
            "Blind minds fuss over every speck of wealth, flesh, and lineage,",
            "Never noticing Death crouched on their shoulder with drawn bow;",
            "Only one rare Gurmukh stays watchful and alert, says Saami—",
            "Blessed with pure Self-knowledge by the true Guru.",
        ],
        "poetic_hi": (
            "अंधे माया-काया-कुल का कण-कण गिना करें,\n"
            "कंधे पर बाण ताने काल को कभी न देखें;\n"
            "कोई विरला गुरमुख ही सामी सावधान रहा—\n"
            "जिसे सतगुरु ने शुद्ध आतम-ज्ञान दिया!"
        ),
        "poetic_en": (
            "Blind souls count each crumb of coin, of body, and of clan,\n"
            "Unaware of Death poised overhead aiming at their span.\n"
            "One rare Gurmukh keeps awake, watchful, steady, pure—\n"
            "Handed true Self-knowledge by the Guru sure."
        ),
        "explanation_hi": "फिर वही चेतावनी—छोटे-छोटे दांव-हिसाब में डूबे रहने से कंधे पर ताना हुआ बाण ओझल हो जाता है; सावधानी ही गुरु-उपहार है।",
        "explanation_en": "Fussing over tiny scraps hides the drawn bow; watchfulness is the Guru's finest gift.",
    },
    {
        "uid": "saami_agyani_be_057",
        "sloka_num": 112,
        "orig_sloka_num": 57,
        "sub_section": "Agyani (Be)",
        "book_page": 142,
        "pdf_page": 157,
        "variants_note": "fn.2 बानी = गूगरी (heavy load/clatter); seeing the Beloved inside the heart ('दिल में दिल जानी')",
        "lines_dev": [
            "अंधा ईमानी, सचु सुञाणनि कीनकी,",
            "कनियूं वतनि पाण सां, भरम जी बानी,",
            "इसथित रहे अकास जान, को विरलो विॻियानी,",
            "दिल में दिल जानी, सामी ॾिठो जंहिं सम थी।",
        ],
        "lines_roman": [
            "aṁdhā īmānī, sacu suñāṇani kīnakī,",
            "kaniyūṁ vatani pāṇa sāṁ, bharama jī bānī,",
            "isathita rahe akāsa jāna, ko viralo viɠiyānī,",
            "dila meṁ dila jānī, sāmī ɗiṭho jaṁhiṁ sama thī.",
        ],
        "hi": [
            "अभिमानी अंधे लोग सत्य को बिल्कुल नहीं पहचानते,",
            "भ्रम का भारी बोझ-झंझट वे सदा अपने कंधों पर ढोते घूमते हैं,",
            "कोई विरला विज्ञानी ही आकाश की भाँति अचल रहता है—",
            "जिसने समभाव से, सामी कहते हैं, अपने ही दिल में दिल-जानी प्रियतम को देख लिया।",
        ],
        "en": [
            "Pride-blinded fools never recognize the living Truth,",
            "Dragging illusion's heavy rattle across their own shoulders;",
            "Only one rare knower stays steady like the wide sky—",
            "Seeing the Heart's Beloved right inside the heart, says Saami, evenly.",
        ],
        "poetic_hi": (
            "अभिमानी अंधे सच को ज़रा न पहचानते,\n"
            "भरम की भारी पोटली कंधे पर ढोए घूमते;\n"
            "कोई विरला विज्ञानी आकाश सा अचल रहे—\n"
            "सामी! दिल भीतर दिल-जानी सम हो देख ले!"
        ),
        "poetic_en": (
            "Haughty blind ones stroll right past the living Truth each day,\n"
            "Carrying illusion's noisy rattle along the dusty way.\n"
            "One rare knower stays unmoved like open morning skies—\n"
            "Seeing the Heart's own Beloved evenly inside."
        ),
        "explanation_hi": "'दिल में दिल जानी'—बाहर की भागदौड़ रुकते ही समभाव के दर्पण में दिल के भीतर ही प्रियतम प्रत्यक्ष हो जाते हैं।",
        "explanation_en": "Set down illusion's sack, and the Heart's Beloved appears evenly right inside the chest.",
    },
    {
        "uid": "saami_agyani_be_058",
        "sloka_num": 113,
        "orig_sloka_num": 58,
        "sub_section": "Agyani (Be)",
        "book_page": 143,
        "pdf_page": 158,
        "variants_note": "crores of guesses cast the soul into the stream vs watchful saints climbing the goal",
        "lines_dev": [
            "अण हूंदी अॻियान, विधा जीअ वहण में,",
            "गोता खाअनि ग़ैब जा, कोटि करे अनुमान,",
            "लंघी चढ़िया लख ते, साधूजन सुजान,",
            "सदा सावधान, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "aṇa hūṁdī aɠiyāna, vidhā jīa vahaṇa meṁ,",
            "gotā khāani ġaiba jā, koṭi kare anumāna,",
            "laṁghī caṛhiyā lakha te, sādhūjana sujāna,",
            "sadā sāvadhāna, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "असत् अज्ञान ने जीवों को तेज़ धारा में झोंक दिया,",
            "करोड़ों अटकलें-अनुमान लगाते हुए वे गहरे गर्त में गोते खाते रहते हैं,",
            "जबकि सुजान साधुजन इसे लाँघकर परम लक्ष्य पर चढ़ गए—",
            "और, सामी कहते हैं, सदा सावधान रहकर शांति-समता में बसते हैं।",
        ],
        "en": [
            "Unreal ignorance plunged souls straight into the raging flood,",
            "Swallowing dark plunges while spinning ten million guesses;",
            "Meanwhile wise saints crossed clean over onto the peak—",
            "Always alert and calm, says Saami, inside serene poise.",
        ],
        "poetic_hi": (
            "झूठे अज्ञान ने जीव धारा में डाल दिए,\n"
            "करोड़ों अटकल लगाते गोते खाते रह गए;\n"
            "सुजान साधुजन लाँघ परम लक्ष्य चढ़ गए—\n"
            "सदा सावधान सामी समता में बस गए!"
        ),
        "poetic_en": (
            "Hollow ignorance tossed living souls straight down the tide,\n"
            "Spinning endless guesses while dark billows closed inside.\n"
            "Wise saints vaulted cleanly past to scale the highest mark—\n"
            "Always vigilant, says Saami, serene beyond the dark."
        ),
        "explanation_hi": "अटकलों की संख्या बढ़ने से नाव पार नहीं होती; सावधान जागृति सीधे लक्ष्य के पार पहुँचाती है।",
        "explanation_en": "A million guesses never cross the river; steady watchfulness steps cleanly onto the peak.",
    },
    {
        "uid": "saami_agyani_be_059",
        "sloka_num": 114,
        "orig_sloka_num": 59,
        "sub_section": "Agyani (Be)",
        "book_page": 143,
        "pdf_page": 158,
        "variants_note": "longing ('सिक') turns every difficulty into ease ('मुश्किल आसानी')",
        "lines_dev": [
            "अंधा अॻियानी, सचु सुञाणनि कीनकी,",
            "कोही माणक देह खे, वतनि वीरानी,",
            "सामी सुजाॻनि ॾिठो, दिल में दिल जानी,",
            "मुश्किल आसानी, समुझाई कनि सिक जी।",
        ],
        "lines_roman": [
            "aṁdhā aɠiyānī, sacu suñāṇani kīnakī,",
            "kohī māṇaka deha khe, vatani vīrānī,",
            "sāmī sujāɠani ɗiṭho, dila meṁ dila jānī,",
            "muśakila āsānī, samujhāī kani sika jī.",
        ],
        "hi": [
            "अंधे और अज्ञानी लोग सत्य को बिल्कुल नहीं पहचानते,",
            "इस माणक जैसी देह को नष्ट करके वे वीरानी में भटकते रहते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों ने अपने दिल में ही दिल-जानी को देख लिया—",
            "और सच्ची लगन से उन्होंने हर कठिन राह को आसान कर दिखाया!",
        ],
        "en": [
            "Blind and unknowing souls never recognize the Truth,",
            "Spending this ruby body roaming desolate wastes;",
            "Yet awakened ones found the Beloved inside their own hearts, says Saami—",
            "Turning every hard knot easy through sincere longing.",
        ],
        "poetic_hi": (
            "अंधे अज्ञानी सच को कभी न जान सके,\n"
            "माणक-तन काट वीरानों में भटकते रहे;\n"
            "जाग्रत जनों ने सामी दिल में दिल-जानी देखा—\n"
            "सच्ची सिक से हर मुश्किल आसान कर गए!"
        ),
        "poetic_en": (
            "Sightless dupes walk past the Truth and lose this ruby frame,\n"
            "Roaming empty deserts with no shelter and no aim.\n"
            "Awake ones see the Heart's Beloved glowing in the chest—\n"
            "Turning every climb smooth through longing deep and blest."
        ),
        "explanation_hi": "'मुश्किल आसानी, कनि सिक जी'—जहाँ तर्क थककर कठिन लगता है, वहाँ प्रेम की लगन उसे खेल जैसा सरल बना देती है।",
        "explanation_en": "Sincere longing softens every hard stretch where dry effort stalls.",
    },
    {
        "uid": "saami_agyani_be_060",
        "sloka_num": 115,
        "orig_sloka_num": 60,
        "sub_section": "Agyani (Be)",
        "book_page": 143,
        "pdf_page": 158,
        "variants_note": "fn.1 हक़ानी = हक़/सच वारा, सचार (truthful seekers of God)",
        "lines_dev": [
            "अंधा अॻियानी, सचु सुञाणनि कीनकी,",
            "जनमनि मरनि मति री, ॿधी ईमानी,",
            "सामी सुजाॻनि ॾिठो, दिल में दिल जानी,",
            "हरिदमु हक़ानी, माणिनि मौज मुकति जी।",
        ],
        "lines_roman": [
            "aṁdhā aɠiyānī, sacu suñāṇani kīnakī,",
            "janamani marani mati rī, ɓadhī īmānī,",
            "sāmī sujāɠani ɗiṭho, dila meṁ dila jānī,",
            "haridamu haqānī, māṇini mauja mukati jī.",
        ],
        "hi": [
            "अंधे और अज्ञानी लोग सत्य को बिल्कुल नहीं पहचानते,",
            "समझ के बिना वे अभिमान में बँधकर जन्मते और मरते रहते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों ने दिल के भीतर दिल-जानी को देख लिया—",
            "और वे सत्यनिष्ठ ('हक़ानी') हर साँस मुक्ति की आनंद-मौज भोगते हैं!",
        ],
        "en": [
            "Blind, unknowing minds never recognize the Truth,",
            "Tied up in pride, cycling senseless through birth and death;",
            "Yet awakened ones beheld the Heart's Beloved within, says Saami—",
            "Living true every single breath inside the joy of release.",
        ],
        "poetic_hi": (
            "अंधे अज्ञानी सच को ज़रा न पहचान सके,\n"
            "बिन मति अहं में बँध जनमते-मरते रहे;\n"
            "जाग्रत जनों ने सामी दिल में दिल-जानी पाया—\n"
            "हर दम सच्चे हक़ानी मुक्ति-मौज में जीए!"
        ),
        "poetic_en": (
            "Unknowing eyes miss Truth completely, bound inside their pride,\n"
            "Tumbling senseless round rebirth where endless changes glide.\n"
            "Awake ones meet the Heart's Beloved resting calm within—\n"
            "Every breath held true to God where freedom's waves begin."
        ),
        "explanation_hi": "'हरिदमु हक़ानी'—मुक्ति मरने के बाद का इंतज़ार नहीं, हर साँस में सत्य से जुड़कर जीने का आनंद है।",
        "explanation_en": "Freedom is never postponed till death—true seekers taste it breath by breath.",
    },
    {
        "uid": "saami_agyani_be_061",
        "sloka_num": 116,
        "orig_sloka_num": 61,
        "sub_section": "Agyani (Be)",
        "book_page": 144,
        "pdf_page": 159,
        "variants_note": "fn.1 अपाधी = जो पर में ख़ुश हो; fn.2 दाधी = भारी कष्ट/तपिश",
        "lines_dev": [
            "अंधा अपाधी, सचु सुञाणनि कीनकी,",
            "खटिनि पांहिंजी पाणहीं, रोई पीती दाधी,",
            "सुजाॻनि सही करी, समता मति साधी,",
            "सदा समाधी, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "aṁdhā apādhī, sacu suñāṇani kīnakī,",
            "khaṭini pāṁhiṁjī pāṇahīṁ, roī pītī dādhī,",
            "sujāɠani sahī karī, samatā mati sādhī,",
            "sadā samādhī, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "बाहर-पराये में सुख ढूँढ़ने वाले अंधे लोग सत्य को बिल्कुल नहीं पहचानते,",
            "रो-रोकर और जल-भुनकर वे स्वयं ही अपने लिए दुख की कमाई करते हैं,",
            "जबकि जाग्रत जनों ने सच को साधकर समता-बुद्धि स्थिर कर ली—",
            "और, सामी कहते हैं, सदा सहज समाधि में रहकर शीतल शांति भोगते हैं।",
        ],
        "en": [
            "Blind seekers chasing joy outside themselves miss Truth entirely,",
            "Earning only scorched tears through their own weeping toil;",
            "Yet awakened souls confirmed truth and steadied equal vision—",
            "Ever in quiet samadhi, says Saami, resting in serene calm.",
        ],
        "poetic_hi": (
            "पराये में सुख ढूँढ़ते अंधे सच न जान सके,\n"
            "रो-रो और जलकर खुद दुख ही कमाते रहे;\n"
            "जाग्रत जनों ने समता-बुद्धि ठीक से साध ली—\n"
            "सदा सहज समाधि में सामी शांत बने रहे!"
        ),
        "poetic_en": (
            "Chasing joy in outer corners, blind ones miss the core,\n"
            "Weeping hard to earn themselves a bitter, burning store.\n"
            "Awakened hearts steadied poise with clear, unbroken sight—\n"
            "Resting ever in samadhi bathed in quiet light."
        ),
        "explanation_hi": "'सदा समाधी'—साधक के लिए समाधि केवल आँख बंद करने के दस मिनट नहीं, समता-बुद्धि से बहती निरंतर शांति है।",
        "explanation_en": "True samadhi is not a brief pose, but steady evenness carried through every hour.",
    },
    {
        "uid": "saami_agyani_be_062",
        "sloka_num": 117,
        "orig_sloka_num": 62,
        "sub_section": "Agyani (Be)",
        "book_page": 144,
        "pdf_page": 159,
        "variants_note": "fn.3 अॻाधी = बेहद (unfathomable); paired with #61",
        "lines_dev": [
            "अंधा उपाधी, सचु सुञाणनि कीनकी,",
            "देही जाणी पाण खे, रोई खटिनि वाधी,",
            "सुजाॻा रहनि सामी चए, सदा समाधी,",
            "ऊन्हो अॻाधी, ॾिसनि अनीत आतमा।",
        ],
        "lines_roman": [
            "aṁdhā upādhī, sacu suñāṇani kīnakī,",
            "dehī jāṇī pāṇa khe, roī khaṭini vādhī,",
            "sujāɠā rahani sāmī cae, sadā samādhī,",
            "ūnho aɠādhī, ɗisani anīta ātamā.",
        ],
        "hi": [
            "उपाधि और बाहरी भेदों में उलझे अंधे सत्य को बिल्कुल नहीं पहचानते,",
            "स्वयं को केवल देह मानकर वे रो-रोकर दुख का हिसाब बढ़ाते जाते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जन सदा समाधि में टिके रहते हैं—",
            "और उस अथाह, असीम अखंड आत्मा के दर्शन करते हैं!",
        ],
        "en": [
            "Blind souls snagged in outer labels miss the Truth completely,",
            "Counting themselves mere bodies, weeping to expand their grief;",
            "Meanwhile awakened ones stay settled in calm samadhi, says Saami—",
            "Beholding the deep, boundless, undivided Self.",
        ],
        "poetic_hi": (
            "उपाधि में उलझे अंधे सच कभी न जान पाए,\n"
            "देह को खुद मान रो-रो दुख बढ़ाते ही जाएं;\n"
            "जागृत जन सामी सदा समाधि में रहते—\n"
            "अथाह असीम अखंड आतम प्रत्यक्ष देख लें!"
        ),
        "poetic_en": (
            "Tangled up in outer labels, blind eyes miss what's real,\n"
            "Mistaking flesh for home while weeping deeper sores to feel.\n"
            "Awake ones stay inside samadhi calm and unafraid—\n"
            "Beholding deep, unfathomed Being past all shade."
        ),
        "explanation_hi": "शरीर की उपाधि रोने-बढ़ने का चक्र चलाती है; अथाह आत्मा ('ऊन्हो अॻाधी') दिखते ही सारी सीमाएँ गल जाती हैं।",
        "explanation_en": "Body-labels enlarge sorrow; one glimpse of the unfathomable Self melts every border.",
    },
    {
        "uid": "saami_agyani_be_063",
        "sloka_num": 118,
        "orig_sloka_num": 63,
        "sub_section": "Agyani (Be)",
        "book_page": 144,
        "pdf_page": 159,
        "variants_note": "living freely with honest conduct ('रहत सचीअ सां') rather than mouthing secret jargon",
        "lines_dev": [
            "अंधा अनमानी, सचु सुञाणनि कीनकी,",
            "ॻालिहियूं कनि गुझ जूं, जोड़े ज़बानी,",
            "सामी सुजाॻनि ॾिठो, दिल में दिल जानी,",
            "सदा सैलानी, रहनि रहत सचीअ सां।",
        ],
        "lines_roman": [
            "aṁdhā anamānī, sacu suñāṇani kīnakī,",
            "ɠālihiyūṁ kani gujha jūṁ, joṛe zabānī,",
            "sāmī sujāɠani ɗiṭho, dila meṁ dila jānī,",
            "sadā sailānī, rahani rahata sacīa sāṁ.",
        ],
        "hi": [
            "अभिमानी और अटकलबाज़ अंधे सत्य को बिल्कुल नहीं पहचानते,",
            "ज़बान से बड़ी-बड़ी गूढ़ बातें जोड़कर सुनाते फिरते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों ने अपने दिल में ही दिल-जानी को देख लिया—",
            "और वे सदा मुक्त सैलानी होकर सच्चे आचरण में बसते हैं!",
        ],
        "en": [
            "Proud guessers miss the living Truth completely,",
            "Stitching clever tales of secret mysteries off the tongue;",
            "Yet awakened ones saw the Heart's Beloved right within, says Saami—",
            "Roving carefree forever inside honest, living conduct.",
        ],
        "poetic_hi": (
            "अटकलबाज़ अंधे सच को ज़रा न जान पाए,\n"
            "ज़बान से ही गूढ़ बातें जोड़-जोड़ सुनाए;\n"
            "जाग्रत जनों ने सामी दिल में दिल-जानी देखा—\n"
            "मुक्त सैलानी सच्ची रहत में सदा जीए!"
        ),
        "poetic_en": (
            "Blind guessers never meet the Truth standing at their door,\n"
            "Patching cryptic phrases off their tongue across the floor.\n"
            "Awake ones see the Beloved calm inside the beating heart—\n"
            "Walking free and spotless through true living's art."
        ),
        "explanation_hi": "'रहत सचीअ सां'—गूढ़ शब्दावली नहीं, सच्ची रहनी-करनी ही मुक्त सैलानी की असली पहचान है।",
        "explanation_en": "Honest conduct, never clever jargon, marks the truly free wanderer.",
    },
    {
        "uid": "saami_agyani_be_064",
        "sloka_num": 119,
        "orig_sloka_num": 64,
        "sub_section": "Agyani (Be)",
        "book_page": 145,
        "pdf_page": 160,
        "variants_note": "blind guess at the Undivided Sun vs effortless poise fixing love on the goal",
        "lines_dev": [
            "अंधा कनि अनुमानु, सुत सिध सरूप जो,",
            "ॾिसनि कीन अखिनि री, अॻियो अनीतु भानु,",
            "सामी सुजाॻनि खे, इसतामलु आसानु,",
            "जाॻी सभु जहानु, लिव ॾिनाईं लख में।",
        ],
        "lines_roman": [
            "aṁdhā kani anumānu, suta sidha sarūpa jo,",
            "ɗisani kīna akhini rī, aɠiyo anītu bhānu,",
            "sāmī sujāɠani khe, isatāmalu āsānu,",
            "jāɠī sabhu jahānu, liva ɗināīṁ lakha meṁ.",
        ],
        "hi": [
            "अंधे लोग शुद्ध सिद्ध स्वरूप का केवल अनुमान लगाते हैं,",
            "आँखों के बिना उन्हें सामने चमकता हुआ अखंड सूर्य नहीं दिखता,",
            "सामी कहते हैं, जबकि जाग्रत जनों के लिए यह पथ सहज और सरल है—",
            "उन्होंने पूरे जगत के प्रति जागकर अपनी लगन एकमात्र लक्ष्य में जोड़ दी है।",
        ],
        "en": [
            "Blind minds spin mere theories about pure, perfected Being,",
            "Lacking inner eyes, they miss the Undivided Sun shining right ahead;",
            "Yet for awakened souls, says Saami, it unfolds effortlessly—",
            "Waking past the world, they anchor love straight on the goal.",
        ],
        "poetic_hi": (
            "अंधे शुद्ध स्वरूप का बस अनुमान लगाते हैं,\n"
            "बिन आँखों के आगे चमकता अखंड सूरज न पाते;\n"
            "जाग्रत जनों के लिए सामी सहज-सरल है सब—\n"
            "जग से जाग अपनी लिव लक्ष्य में जोड़ते हैं!"
        ),
        "poetic_en": (
            "Blind minds sketch mere diagrams of pure perfected Being,\n"
            "Missing the Undivided Sun blazing past non-seeing.\n"
            "For wide-awake hearts, says Saami, every step turns light—\n"
            "Fixing steady longing on the goal shining bright."
        ),
        "explanation_hi": "सूरज को अनुमान से साबित करने के बजाय आँखें खोलकर देखना ही जाग्रत जनों का सहज उपाय है।",
        "explanation_en": "Skip guessing about daylight; open eyes and focus love straight on the Sun.",
    },
    {
        "uid": "saami_agyani_be_065",
        "sloka_num": 120,
        "orig_sloka_num": 65,
        "sub_section": "Agyani (Be)",
        "book_page": 145,
        "pdf_page": 160,
        "variants_note": "fn.2 लाॻो = दंडु/debt; fn.3 अनुराॻो = प्यार व मुहब्बत भरियो",
        "lines_dev": [
            "अंधो अभाॻो, सचु सुञाणनि कीनकी,",
            "भुली भरी सभु जो, तोपी थी लाॻो,",
            "माणी सुखु सरूप जो, को साधू सुजाॻो,",
            "सदा अनुराॻो, सामी रहे सिया में।",
        ],
        "lines_roman": [
            "aṁdho abhāɠo, sacu suñāṇani kīnakī,",
            "bhulī bharī sabhu jo, topī thī lāɠo,",
            "māṇī sukhu sarūpa jo, ko sādhū sujāɠo,",
            "sadā anurāɠo, sāmī rahe siyā meṁ.",
        ],
        "hi": [
            "अभागा अंधा सत्य को बिल्कुल नहीं पहचानता,",
            "भूल-भटककर वह सबका बोझ और झूठा दंड-टैक्स ही भरता रहता है,",
            "कोई जाग्रत साधु ही निज स्वरूप का सुख भोगता है—",
            "और, सामी कहते हैं, सदा प्रेम-अनुराग में भरकर शांति में रहता है।",
        ],
        "en": [
            "The hapless blind soul never recognizes living Truth,",
            "Paying false fines and debts heaped on from every side;",
            "Only some awakened saint savors the joy of true Being—",
            "Filled with quiet affection, says Saami, resting in serene calm.",
        ],
        "poetic_hi": (
            "अभागा अंधा सच को कभी न जान पाए,\n"
            "भूला हुआ सबकी लागी-दंड भरता ही जाए;\n"
            "कोई जागा साधु निज रूप का सुख भोगे—\n"
            "सदा अनुरागी सामी शांति में रह जाए!"
        ),
        "poetic_en": (
            "Poor sightless wanderers never spot the Truth in plain view,\n"
            "Paying every petty fine that errors claim is due.\n"
            "One waking saint enjoys the bliss of Being calm and bright—\n"
            "Brimming with affection inside quiet morning light."
        ),
        "explanation_hi": "'सदा अनुराॻो'—ज्ञानी रूखा नहीं होता; उसका अंतःकरण प्रेम और अनुराग से भरकर शांत रहता है।",
        "explanation_en": "Real wisdom stays tender and affectionate inside deep serenity.",
    },
    {
        "uid": "saami_agyani_be_066",
        "sloka_num": 121,
        "orig_sloka_num": 66,
        "sub_section": "Agyani (Be)",
        "book_page": 145,
        "pdf_page": 160,
        "variants_note": "fn.4 अनारी = मूरख; fn.5 तारी = तलब/craving; fn.6 वारी = वक़्त; fn.7 सपारी = जड़ से शुद्ध",
        "lines_dev": [
            "अंधा अनारी, सचु सुञाणनि कीनकी,",
            "लाई वहनि लोभ में, तमअ जी तारी,",
            "सामी सुजाॻनि जी, सभ सुजान वारी,",
            "सम थी सपारी, कती छॾियाईं कलपना।",
        ],
        "lines_roman": [
            "aṁdhā anārī, sacu suñāṇani kīnakī,",
            "lāī vahani lobha meṁ, tamaa jī tārī,",
            "sāmī sujāɠani jī, sabha sujāna vārī,",
            "sama thī sapārī, katī chaɗiyāīṁ kalapanā.",
        ],
        "hi": [
            "अंधे और नासमझ लोग सत्य को बिल्कुल नहीं पहचानते,",
            "लालच और तृष्णा की तेज़ तलब लगाए वे लोभ में बहते जाते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों की हर घड़ी विवेकपूर्ण होती है—",
            "समभाव से जड़ तक शोधकर उन्होंने सारी कल्पना काट फेंकी है!",
        ],
        "en": [
            "Blind, clumsy minds never recognize the Truth,",
            "Drifting down greed's current hooked on craving's tune;",
            "Yet awakened ones turn every hour to clarity, says Saami—",
            "Standing even-eyed, they sheared imagination cleanly at the root.",
        ],
        "poetic_hi": (
            "अंधे नासमझ सच को कभी न जान पाए,\n"
            "लालच की तलब लगा लोभ में बहते जाए;\n"
            "जागृत जनों का सामी हर पल सुजान रहे—\n"
            "समभाव से कल्पना जड़ तक काट गिराए!"
        ),
        "poetic_en": (
            "Blind, witless hearts drift off the trail and miss Truth clear,\n"
            "Hooked onto greed's insistent pull through every passing year.\n"
            "Awakened souls keep every hour wise, balanced, bright, and free—\n"
            "Slicing fancy cleanly off beneath the very root of the tree."
        ),
        "explanation_hi": "'कती छॾियाईं कलपना'—कल्पना की टहनियाँ छाँटने से कुछ नहीं होता; समता से उसे जड़ से काटना ही जाग्रत बुद्धि का काम है।",
        "explanation_en": "Trimming twigs keeps fantasy growing; clear equanimity cuts it cleanly at the root.",
    },
    {
        "uid": "saami_agyani_be_067",
        "sloka_num": 122,
        "orig_sloka_num": 67,
        "sub_section": "Agyani (Be)",
        "book_page": 146,
        "pdf_page": 161,
        "variants_note": "seeking outer devices vs witnessing the Lord inside one's own eyes ('नैंनन मंझि लखाउ')",
        "lines_dev": [
            "अंधा कनि उपाउ, पसण कारण प्रभु जी,",
            "आदी अनीत घर जो, रखिनि न सुधि समाउ,",
            "सामी सुजाॻनि खे, थियो नैंनन मंझि लखाउ,",
            "मेटी दुनिया भाउ, इसथित थिया अचल जान।",
        ],
        "lines_roman": [
            "aṁdhā kani upāu, pasaṇa kāraṇa prabhu jī,",
            "ādī anīta ghara jo, rakhini na sudhi samāu,",
            "sāmī sujāɠani khe, thiyo naiṁnana maṁjhi lakhāu,",
            "meṭī duniyā bhāu, isathita thiyā acala jāna.",
        ],
        "hi": [
            "प्रभु के दर्शन के लिए अंधे लोग तरह-तरह के बाहरी उपाय करते हैं,",
            "पर अपने आदि और अखंड घर की उन्हें कोई सुध-खबर नहीं रहती,",
            "सामी कहते हैं, जाग्रत जनों को तो अपनी ही आँखों में साक्षात्कार हो गया—",
            "और दुनियावी मोह मिटाकर वे अचल पर्वत की भाँति स्थिर हो गए!",
        ],
        "en": [
            "Blind seekers invent outward schemes trying to glimpse the Lord,",
            "Keeping zero memory of their primal, undivided home;",
            "Yet awakened ones received direct vision right inside their eyes, says Saami—",
            "Wiping out worldly clinging to stand steady like a mountain.",
        ],
        "poetic_hi": (
            "प्रभु-दर्शन हित अंधे सौ उपाय करते हैं,\n"
            "आदि अखंड घर की सुध तक न रखते हैं;\n"
            "जागृत जनों ने सामी आँखों भीतर लख लिया—\n"
            "दुनिया का मोह मिटा अचल हो ठहरते हैं!"
        ),
        "poetic_en": (
            "Blind seekers build a hundred tools hoping God will show,\n"
            "Forgetting their own timeless home waiting down below.\n"
            "Awake ones catch direct vision shining inside their sight—\n"
            "Erasing worldly craving to stand firm as mountain height."
        ),
        "explanation_hi": "'नैंनन मंझि लखाउ'—अनेक उपायों से थकने के बाद वही दर्शन सबसे निकट आँखों के भीतर उदित होता है।",
        "explanation_en": "Past a hundred clever techniques, the clearest vision waits right behind your own eyes.",
    },
    {
        "uid": "saami_agyani_be_068",
        "sloka_num": 123,
        "orig_sloka_num": 68,
        "sub_section": "Agyani (Be)",
        "book_page": 146,
        "pdf_page": 161,
        "variants_note": "denying the One for body/wealth/lineage vs saint savoring boundless bliss",
        "lines_dev": [
            "अंधा कनि इनकारु, काया माया कुल ले,",
            "सति जाणी संसार खे, कपी थीनि ख़ुआरु,",
            "रहे अलिपु अकास जान, को साधूजनु सचारु,",
            "माणी मौज अपारु, सामी मिली सरूप सां।",
        ],
        "lines_roman": [
            "aṁdhā kani inakāru, kāyā māyā kula le,",
            "sati jāṇī saṁsāra khe, kapī thīni khuāru,",
            "rahe alipu akāsa jāna, ko sādhūjanu sacāru,",
            "māṇī mauja apāru, sāmī milī sarūpa sāṁ.",
        ],
        "hi": [
            "काया, माया और कुल के अभिमान में अंधे लोग सत्य से इनकार करते हैं,",
            "संसार को सत्य मानकर वे कट-पिटकर बदहाल हो जाते हैं,",
            "जबकि कोई सत्यनिष्ठ साधुजन आकाश की भाँति अलिप्त रहता है—",
            "और स्वरूप से मिलकर, सामी कहते हैं, अपार आनंद-मौज भोगता है।",
        ],
        "en": [
            "For body, coin, and clan, blind minds deny the living Truth,",
            "Taking the world for solid, they end up torn and ruined;",
            "Only some truthful saint remains stainless like the sky—",
            "Enjoying boundless waves of bliss, says Saami, merged in true Being.",
        ],
        "poetic_hi": (
            "काया-माया-कुल कारण अंधे इनकार करें,\n"
            "जग को सच मान कट-घट ख्वार हो जाएं;\n"
            "सच्चा साधुजन तो गगन सा अलिप्त रहे—\n"
            "सामी! रूप से मिल अपार मौज मनाए!"
        ),
        "poetic_en": (
            "Clinging to flesh, coin, and clan, blind minds deny what's true,\n"
            "Torn down chasing shadows until nothing's left in view.\n"
            "One truthful saint stands stainless like clear air above the bay—\n"
            "Tasting boundless waves of joy in Being every day."
        ),
        "explanation_hi": "'अंधा कनि इनकारु'—सत्य से इनकार तर्क से नहीं, काया-माया-कुल के स्वार्थ से पैदा होता है।",
        "explanation_en": "Denial springs rarely from reason—far more often from clinging to body, purse, and clan.",
    },
    {
        "uid": "saami_agyani_be_069",
        "sloka_num": 124,
        "orig_sloka_num": 69,
        "sub_section": "Agyani (Be)",
        "book_page": 146,
        "pdf_page": 161,
        "variants_note": "paired with #68; culminates in beholding the primal timeless Friend ('आदी अनीत यारु')",
        "lines_dev": [
            "अंधा कनि इनकारु, काया माया कुल ले,",
            "सति जाणी संसार खे, कपी थीनि ख़ुआरु,",
            "रहे अलिपु अकास जान, को सुजाॻो सचारु,",
            "जंहिं आदी अनीत यारु, पुरलख ॾिठो पांहिंजो।",
        ],
        "lines_roman": [
            "aṁdhā kani inakāru, kāyā māyā kula le,",
            "sati jāṇī saṁsāra khe, kapī thīni khuāru,",
            "rahe alipu akāsa jāna, ko sujāɠo sacāru,",
            "jaṁhiṁ ādī anīta yāru, puralakha ɗiṭho pāṁhiṁjo.",
        ],
        "hi": [
            "काया, माया और कुल की ख़ातिर अंधे सत्य से मुकर जाते हैं,",
            "संसार को सत्य मानकर वे व्यर्थ छिलते-बर्बाद होते हैं,",
            "कोई जाग्रत सत्यनिष्ठ ही आकाश की भाँति अलिप्त बना रहता है—",
            "जिसने अपने उस आदि, अखंड और सर्वव्यापी मित्र के दर्शन कर लिए!",
        ],
        "en": [
            "For body, wealth, and lineage, blind minds refuse the Truth,",
            "Worn ragged leaning on a passing world;",
            "Only some waking, truthful soul stays clean like open sky—",
            "Having beheld his own primal, undivided, boundless Friend.",
        ],
        "poetic_hi": (
            "काया-माया-कुल कारण अंधे मुकर जाते,\n"
            "जग को सच मान कट-घट बर्बाद होते;\n"
            "कोई जागा सच्चा गगन सा अलिप्त रहता—\n"
            "जिसने अपना आदि अखंड यार देख लिया!"
        ),
        "poetic_en": (
            "Trading truth for body, purse, and pride of ancestry,\n"
            "Crowds wear raw while leaning hard on brief mortality.\n"
            "One waking honest soul stays clean like open morning air—\n"
            "Meeting his own boundless Friend shining everywhere."
        ),
        "explanation_hi": "'आदी अनीत यारु'—मनुष्य का सबसे पुराना साथी वही अखंड परमात्मा है जो हर युग में साथ रहा।",
        "explanation_en": "No friendship runs older or steadier than the primal, undivided Friend seen in stillness.",
    },
    {
        "uid": "saami_agyani_be_070",
        "sloka_num": 125,
        "orig_sloka_num": 70,
        "sub_section": "Agyani (Be)",
        "book_page": 147,
        "pdf_page": 162,
        "variants_note": "paired with #71; beholding the Indwelling Ram inside the heart ('दिल में कयो दीदारु')",
        "lines_dev": [
            "अंधनि खे इनकारु, अचे न आतम राम ते,",
            "आहे जंहिंजे आसरे, सामी सभु संसारु,",
            "कंहिं सुजाॻी सूरमे, दिल में कयो दीदारु,",
            "जंहिंखे सत सचारु, अची मिलियो अनीती।",
        ],
        "lines_roman": [
            "aṁdhani khe inakāru, ace na ātama rāma te,",
            "āhe jaṁhiṁje āsare, sāmī sabhu saṁsāru,",
            "kaṁhiṁ sujāɠī sūrame, dila meṁ kayo dīdāru,",
            "jaṁhiṁkhe sata sacāru, acī miliyo anītī.",
        ],
        "hi": [
            "अंधों को तो उस आत्म-राम पर विश्वास ही नहीं आता, वे इनकार कर बैठते हैं,",
            "सामी कहते हैं, जिनके सहारे यह समूचा संसार टिका हुआ है!",
            "किसी जाग्रत शूरवीर ने ही अपने दिल के भीतर उनका दीदार कर लिया—",
            "जिसे स्वयं उस अखंड सत्य-स्वरूप ने आकर दर्शन दिए।",
        ],
        "en": [
            "Blind minds refuse to trust the indwelling Self-Ram,",
            "The very One upon whose support this entire universe rests, says Saami!",
            "Only some waking hero beheld Him straight inside the heart—",
            "Met directly by the true, undivided Reality.",
        ],
        "poetic_hi": (
            "अंधों को आत्म-राम पर भरोसा ही नहीं आता,\n"
            "सामी! जिसके आसरे यह सारा जग टिका है;\n"
            "किसी जागे सूरमा ने दिल में दीदार पाया—\n"
            "जिसे खुद अखंड सत्य आ गले मिला!"
        ),
        "poetic_en": (
            "Blind crowds wave away the Ram who breathes inside each breast—\n"
            "The very Pillar holding up the world from east to west!\n"
            "One waking hero caught His sight right in the beating heart—\n"
            "Met firsthand by Undivided Truth, never to part."
        ),
        "explanation_hi": "'आहे जंहिंजे आसरे सभु संसारु'—जिस पर पूरी सृष्टि टिकी है उसी पर अंधा संदेह करता है; शूरवीर उसे सीधे दिल में देख लेता है।",
        "explanation_en": "Doubting the Self is doubting the very floor beneath the cosmos; brave eyes meet Him in the heart.",
    },
    {
        "uid": "saami_agyani_be_071",
        "sloka_num": 126,
        "orig_sloka_num": 71,
        "sub_section": "Agyani (Be)",
        "book_page": 147,
        "pdf_page": 162,
        "variants_note": "mirrors #70; resting peacefully on the bed of sovereign bliss ('सुखपत सेज ते')",
        "lines_dev": [
            "अंधनि खे इनकारु, अचे न आतम राम ते,",
            "ॿनी ॾेई पाण खे, कपी थीनि ख़ुआरु,",
            "सदा सुजाॻनि खे, दिल अंदर दीदारु,",
            "सामी करे क़रारु, सुम्हिया सुखपत सेज ते।",
        ],
        "lines_roman": [
            "aṁdhani khe inakāru, ace na ātama rāma te,",
            "ɓanī ɗeī pāṇa khe, kapī thīni khuāru,",
            "sadā sujāɠani khe, dila aṁdara dīdāru,",
            "sāmī kare qarāru, sumhiyā sukhapata seja te.",
        ],
        "hi": [
            "अंधे लोग आत्म-राम को मानने से इनकार करते रहते हैं,",
            "स्वयं को बाँधकर वे कट-पिटकर बर्बाद हो जाते हैं,",
            "जबकि जाग्रत जनों को सदा अपने दिल के भीतर ही दीदार प्राप्त रहता है—",
            "और, सामी कहते हैं, पूर्ण स्थिरता पाकर वे सुख-शांति की सेज पर विश्राम करते हैं।",
        ],
        "en": [
            "Blind souls keep denying the indwelling Self-Ram,",
            "Binding themselves up only to be cut down and ruined;",
            "Meanwhile awakened ones hold constant vision inside the heart—",
            "Finding steady calm, says Saami, sleeping on the bed of bliss.",
        ],
        "poetic_hi": (
            "अंधे आत्म-राम को मानने से मुकरते रहें,\n"
            "खुद को बाँधकर कट-घट बर्बाद होते रहें;\n"
            "जाग्रत जनों को सदा दिल भीतर दीदार मिले—\n"
            "क़रार पा सामी सुख-सेज पर चैन से सोते!"
        ),
        "poetic_en": (
            "Refusing to acknowledge Ram breathing right inside,\n"
            "Blind souls tie their own knots and wear raw against the tide.\n"
            "Awake ones carry steady sight deep inside the breast—\n"
            "Settled calmly on the couch of sovereign joy at rest."
        ),
        "explanation_hi": "'करे क़रारु, सुम्हिया सुखपत सेज ते'—बाहर की अशांति छोड़कर दिल के भीतर दीदार पाते ही नींद भी समाधि जैसी शांत हो जाती है।",
        "explanation_en": "Once the heart sees Him steadily, even sleep turns into deep, unthreatened rest.",
    },
    {
        "uid": "saami_agyani_be_072",
        "sloka_num": 127,
        "orig_sloka_num": 72,
        "sub_section": "Agyani (Be)",
        "book_page": 147,
        "pdf_page": 162,
        "variants_note": "triad of enlightened poise: 'सम सीतल सावधान' (even, cool, watchful)",
        "lines_dev": [
            "अंधा जीअ अजाण, सचु सुञाणनि कीनकी,",
            "माया मोह आसार में, सदा रहनि ग़लतानु,",
            "माणिनि सुखु सरूप जो, नीही निर ईमान,",
            "सम सीतल सावधान, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "aṁdhā jīa ajāṇa, sacu suñāṇani kīnakī,",
            "māyā moha āsāra meṁ, sadā rahani ġalatānu,",
            "māṇini sukhu sarūpa jo, nīhī nira īmāna,",
            "sama sītala sāvadhāna, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "अंधे और अनजान जीव सत्य को बिल्कुल नहीं पहचानते,",
            "माया और मोह के सहारों में वे सदा भ्रमित डूबे रहते हैं,",
            "अभिमान-रहित प्रेमी ही निज स्वरूप का सच्चा सुख भोगते हैं—",
            "और, सामी कहते हैं, सम, शीतल और सावधान होकर शांत समता में टिकते हैं!",
        ],
        "en": [
            "Blind, unknowing souls never recognize the Truth,",
            "Forever drifting lost inside props of wealth and clinging;",
            "Only humble, ego-free lovers savor the joy of true Being—",
            "Even, cool, and watchful, says Saami, abiding in calm peace.",
        ],
        "poetic_hi": (
            "अंधे अनजान सच को कभी न जान पाए,\n"
            "माया-मोह के आसरे सदा भूले रह जाएं;\n"
            "निर-अभिमान प्रेमी निज रूप का सुख पाते—\n"
            "सम, शीतल, सावधान सामी शांति में जीते!"
        ),
        "poetic_en": (
            "Blind and unlearned, crowds never spot the living Truth,\n"
            "Drifting astray on props of gold and fleeting youth.\n"
            "Humble lovers savor pure Being bright and free—\n"
            "Even, cool, and watchful in calm serenity."
        ),
        "explanation_hi": "'सम सीतल सावधान'—तीन ही शब्दों में सामी ने पूर्ण साधक का पूरा चित्र खींच दिया: दृष्टि में समता, हृदय में शीतलता और चेतना में सावधानी।",
        "explanation_en": "Three words sum up the awakened life: even in sight, cool in heart, watchful in awareness.",
    },
]
