#!/usr/bin/env python3
"""Batch 5.1d: Maya (Be) #49-71 (san_0570.pdf pp.44-51, book pp.29-36).

Chapter sloka_num: 85..107 (orig_sloka_num: 49..71 under sub_section 'Maya (Be)').
Completes all 107 slokas of Chapter 1 ('maya': Alif #1-36 + Be #1-71)!
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "maya"
CHAPTER_UID = "saami_ang_01_maya"

CHAPTER_META_OVERRIDE = {
    "title": "माया प्रकरण 1: अण हूंदी बाज़ी, तुंहिंजी करे सिधि थी",
    "theme": "माया, भ्रम और अद्वैत बोध (भाग 1, अलिफ़ 1–36 व बे 1–71 — सम्पूर्ण)",
    "theme_en": "Maya, Illusion and Non-Dual Awakening (Part 1, Alif 1–36 & Be 1–71 — Complete)",
    "source_ref": "san_0570 Part 1, book pp. 1–36 (PDF pp. 16–51), Maya (Alif #1–36, Be #1–71)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (माया प्रकरण — सम्पूर्ण 107 श्लोक)\n"
        "1. **अण हूंदी बाज़ी और अद्वैत दृष्टांत (अलिफ़ 1–36)**: ग्रंथ के आरंभिक खंड में रस्सी-सर्प, सीप-चाँदी, मृगतृष्णा, स्वप्न-पुत्र और करघे के ताने-बाने से सामी दिखाते हैं कि जगत की स्वतंत्र सत्ता नहीं—केवल कल्पना से यह सत्य भासता है।\n"
        "2. **छद्म वेश और साधना का समत्व (बे 1–48)**: मित्र, माता, काली नागिन और मदारी के बंदर के तीखे लोक-रूपकों द्वारा सामी माया के छल उजागर करते हैं और आकाश, शेर व सूफी मस्ती की भाँति अलिप्त रहने की राह बताते हैं।\n"
        "3. **राग रामकली और 'हैरत अऊं हासी' की पराकाष्ठा (बे 49–71)**: अध्याय का समापन दो अद्भुत शिखरों पर होता है—(क) सतगुरु से भेद पाकर निष्काम प्रेमी 'रामकली' राग गाते हुए बेहद के बाग़ में विचरते हैं, और (ख) अंतिम चार श्लोकों ('हैरत अऊं हासी') में सामी हँसकर आश्चर्य प्रकट करते हैं कि अविनाशी आत्मा स्वयं को नाशवान मानकर पानी के बुलबुले की तरह पानी में ही प्यासा मर रहा है!"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_maya_be_049",
        "sloka_num": 85,
        "orig_sloka_num": 49,
        "sub_section": "Maya (Be)",
        "book_page": 29,
        "pdf_page": 44,
        "variants_note": "opens final arc culminating in Ramkali & 'hairat aūṁ hāsī'",
        "lines_dev": [
            "सभ जी मति कसी, माया वरती मोह सां,",
            "सामी रमता रामु जो, देरो ॾूरि ॾसी,",
            "कइसु सोधो सति सां, कंहिं दानाह ॾसी,",
            "हरदम ॾिसी हसे, पाणु वराई पाण खे।",
        ],
        "lines_roman": [
            "sabha jī mati kasī, māyā varatī moha sāṁ,",
            "sāmī ramatā rāmu jo, dero ɗūri ɗasī,",
            "kaisu sodho sati sāṁ, kaṁhiṁ dānāha ɗasī,",
            "haradama ɗisī hase, pāṇu varāī pāṇa khe.",
        ],
        "hi": [
            "माया ने मोह के साथ सबकी बुद्धि हरकर अपना प्रभाव जमा लिया,",
            "सामी कहते हैं, वह सर्वव्यापी राम का डेरा बहुत दूर दिखाती है,",
            "किसी बुद्धिमान साधक ने सत्य के साथ उसे परखकर साफ़ कर दिया,",
            "और स्वयं को स्वयं में लौटाकर वह हर क्षण सत्य देखकर मुस्कराता है।",
        ],
        "en": [
            "Stealing everyone's wit through attachment, Maya took hold,",
            "Making the dwelling of all-pervading Ram seem far away, says Saami,",
            "Yet some wise seeker sorted her out by clear Truth,",
            "And turning self back to self, smiles every moment seeing Him.",
        ],
        "poetic_hi": (
            "मोह से सबकी मति हरकर माया ने जाल फैलाया,\n"
            "रमते राम का डेरा दूर बहुत दूर बताया;\n"
            "किसी विवेकी ने सत्य की कसौटी पर उसे जाँच लिया—\n"
            "सामी! खुद में खुद लौटकर हरदम देख हँसा पाया।"
        ),
        "poetic_en": (
            "Drawing away each mind with love, Maya took the floor,\n"
            "Painting the home of nearby Ram off on a distant shore.\n"
            "One wise soul weighed her claim with Truth and cleared the mist away—\n"
            "Returning self to self, he smiles through every passing day."
        ),
        "explanation_hi": "परमात्मा कहीं दूर नहीं है—माया का सबसे बड़ा छल यही दिखाना है कि प्रभु का डेरा दूर है। सत्य-शोध करते ही वह भ्रम हँसी में विलीन हो जाता है।",
        "explanation_en": "Maya's sneakiest illusion is convincing the mind that God lives far away. Investigating by Truth clears the illusion and turns seeking into quiet laughter.",
    },
    {
        "uid": "saami_maya_be_050",
        "sloka_num": 86,
        "orig_sloka_num": 50,
        "sub_section": "Maya (Be)",
        "book_page": 29,
        "pdf_page": 44,
        "variants_note": "gl. परिछना = सीमित/जुदा; सोॻी = शोकयुक्त; अरोॻी = द्वैत-रहित/स्वस्थ",
        "lines_dev": [
            "माया मति मोॻी, मोही कुठी माड़हुनि जी,",
            "परिछना जाणी पाण खे, सदा फिरनि सोॻी,",
            "माणे सुखु सरूप जो, को जाॻियो जोॻी,",
            "अलख अरोॻी, सामी रहे सियाउ में।",
        ],
        "lines_roman": [
            "māyā mati moɠī, mohī kuṭhī māṛahuni jī,",
            "parichanā jāṇī pāṇa khe, sadā phirani soɠī,",
            "māṇe sukhu sarūpa jo, ko jāɠiyo joɠī,",
            "alakha aroɠī, sāmī rahe siyāu meṁ.",
        ],
        "hi": [
            "माया ने लोगों की बुद्धि को मूढ़ बनाकर मोह से आहत कर दिया,",
            "अपने आप को सीमित व अलग जानकर वे सदा शोक में घूमते रहते हैं,",
            "कोई जागा हुआ योगी ही अपने स्वरूप का सुख भोगता है,",
            "सामी कहते हैं, वह द्वैत-रोग से मुक्त होकर अलख के सहज भाव (स्वभाव) में रहता है।",
        ],
        "en": [
            "Maya dulled and wounded the minds of people with illusion,",
            "Taking themselves for bounded and separate, they wander forever sad,",
            "Only some awakened yogi tastes the bliss of his true Form,",
            "Free of duality's ailment, says Saami, resting in Unseen stillness.",
        ],
        "poetic_hi": (
            "लोगों की बुद्धि मूढ़ बनाकर माया ने मार दिया,\n"
            "खुद को सीमित-अलग समझकर जग ने शोक पिया;\n"
            "कोई जागा योगी निज स्वरूप का सच्चा सुख लूटे—\n"
            "सामी! द्वैत-रोग मिटाकर सहज अलख में जी लिया।"
        ),
        "poetic_en": (
            "Bewitching minds, Maya struck folk dull across the town,\n"
            "So counting self as small and lone, they wander shadowed down.\n"
            "One waking yogi tastes the joy of Being pure and bright—\n"
            "Cured of duality, he rests inside the Unseen Light."
        ),
        "explanation_hi": "शोक ('सोॻी') की जड़ स्वयं को सीमित और अलग ('परिछना') मानना है। जैसे ही योगी अद्वैत में जागता है, वह द्वैत के रोग से मुक्त ('अरोॻी') हो जाता है।",
        "explanation_en": "Grief grows from imagining oneself small and cut off. Waking from duality heals the mind completely ('aroɠī') and restores effortless rest.",
    },
    {
        "uid": "saami_maya_be_051",
        "sloka_num": 87,
        "orig_sloka_num": 51,
        "sub_section": "Maya (Be)",
        "book_page": 29,
        "pdf_page": 44,
        "variants_note": "paired with #50; emphasizes finding the unmoving Home inside",
        "lines_dev": [
            "माया मति मोॻी, मोही कुठी माड़हुनि जी,",
            "भुली भव सागर में, पवनि थी भोॻी,",
            "सामी मिलियो सरूप सां, को जाॻियो जोॻी,",
            "अतीअ अरोॻी, ठहरी लधो जंहिं घरु मों।",
        ],
        "lines_roman": [
            "māyā mati moɠī, mohī kuṭhī māṛahuni jī,",
            "bhulī bhava sāgara meṁ, pavani thī bhoɠī,",
            "sāmī miliyo sarūpa sāṁ, ko jāɠiyo joɠī,",
            "atīa aroɠī, ṭhaharī ladho jaṁhiṁ gharu moṁ.",
        ],
        "hi": [
            "माया ने लोगों की बुद्धि मूढ़ बनाकर मोह से मार दिया,",
            "भोगी बनकर और स्वयं को भूलकर वे भवसागर में जा गिरते हैं,",
            "सामी कहते हैं, कोई जागा हुआ योगी अपने स्वरूप से मिल गया,",
            "और रोग-मुक्त आत्म-धाम को उसने स्थिर होकर अपने भीतर (घर में) पा लिया।",
        ],
        "en": [
            "Maya dulled and struck down human wits with charm,",
            "Forgetful and pleasure-bound, they plunge into the world-sea,",
            "Only some awakened yogi met his own true Form, says Saami—",
            "Steadying within his own house to find the healthy, pure Self.",
        ],
        "poetic_hi": (
            "माया ने लोगों की बुद्धि मूढ़ व घायल कर डाली,\n"
            "भोगी बन भवसागर में खुद ही नाव डुबो डाली;\n"
            "कोई जागा योगी ही स्वरूप से मिल बैठा सामी—\n"
            "ठहरकर भीतर घर में निरोग आत्मा पहचान डाली।"
        ),
        "poetic_en": (
            "Maya numbed the wit of folk and laid them low in sleep,\n"
            "As pleasure-bound, forgetting self, they tumbled in the deep.\n"
            "One waking yogi met his own true Form and ceased to roam—\n"
            "And settled still inside his house to find the healthy Home."
        ),
        "explanation_hi": "भोग-लिप्सा और विस्मृति भवसागर में डुबोती है; पर भीतर ठहरकर ('ठहरी') देखने वाला योगी अपना निरोग आत्म-घर वहीं पा लेता है।",
        "explanation_en": "Chasing sensation sends the forgetful soul into rough seas; pausing quietly inside the house reveals the unstained Self already waiting there.",
    },
    {
        "uid": "saami_maya_be_052",
        "sloka_num": 88,
        "orig_sloka_num": 52,
        "sub_section": "Maya (Be)",
        "book_page": 30,
        "pdf_page": 45,
        "variants_note": "gl. चेतन = आत्मा/परमात्मा; चित = आकाश, विस्मयकारी दृश्य",
        "lines_dev": [
            "माया मद भरी, मोही मुंझाई मति कसी,",
            "सामी मोही सभ खे, खपत करे कहरी,",
            "अहिड़े कंहिं गुरमुख खे, ॿिई ख़बर करी,",
            "तम तड़ लरी, चढ़ियो चेतन चित ते।",
        ],
        "lines_roman": [
            "māyā mada bharī, mohī muṁjhāī mati kasī,",
            "sāmī mohī sabha khe, khapata kare kaharī,",
            "ahiṛe kaṁhiṁ guramukha khe, ɓiī khabara karī,",
            "tama taṛa larī, caṛhiyo cetana cita te.",
        ],
        "hi": [
            "माया नशे से भरी हुई सबकी बुद्धि मोहकर, उलझाकर हर लेती है,",
            "सामी कहते हैं, सबको रिझाकर वह क्रूर संहार व बर्बादी करती है,",
            "किसी विरले गुरमुख को ही इसकी सच्ची ख़बर पड़ी,",
            "जो तमोगुण व तृष्णा की लहर से लड़कर शुद्ध चेतन-आकाश पर जा चढ़ा।",
        ],
        "en": [
            "Brimming with wine, Maya charms, tangles, and steals the mind,",
            "Luring everyone, says Saami, she wreaks ruthless ruin,",
            "Yet some rare Gurmukh gained clear news of her ways,",
            "And crossing darkness and greed, rose into pure radiant Awareness.",
        ],
        "poetic_hi": (
            "नशे में भरी माया ने सबकी मति उलझाई,\n"
            "रिझा-रिझाकर सामी इसने क्रूर तबाही मचाई;\n"
            "किसी विरले गुरमुख ने भीतर की ख़बर जान ली—\n"
            "लोभ-अंधेरे से लड़कर वह चेतन नभ चढ़ जाई।"
        ),
        "poetic_en": (
            "Filled with heady wine, Maya bewitched and stole each wit,\n"
            "Smiling soft while wreaking havoc down inside the pit.\n"
            "One rare Gurmukh alone caught word of all her secret game—\n"
            "Out-fighting gloom and greed to climb to Consciousness aflame."
        ),
        "explanation_hi": "'चेतन चित ते चढ़ियो' अर्थात् अंधकार और लालसा ('तम तड़') से ऊपर उठकर उस विस्मयकारी, शुद्ध चैतन्य आकाश में स्थित हो जाना जहाँ माया नहीं पहुँचती।",
        "explanation_en": "Rising above grasping greed and gloom lands the Gurmukh in 'cetana cita'—bright, boundless awareness far past illusion's reach.",
    },
    {
        "uid": "saami_maya_be_053",
        "sloka_num": 89,
        "orig_sloka_num": 53,
        "sub_section": "Maya (Be)",
        "book_page": 30,
        "pdf_page": 45,
        "variants_note": "celebrates perpetual bliss ('नितु मौजां करे') with the Beloved",
        "lines_dev": [
            "माया सभु मंदानु, अण हूंदो आयो कियो,",
            "मूरख तंहिं में मति रे, हणनि पांहिंजो पाणु,",
            "रहे अलेपु अकास जान, को नेही निरबाणु,",
            "सामी सॼण साणु, मिली नितु मौजां करे।",
        ],
        "lines_roman": [
            "māyā sabhu maṁdānu, aṇa hūṁdo āyo kiyo,",
            "mūrakha taṁhiṁ meṁ mati re, haṇani pāṁhiṁjo pāṇu,",
            "rahe alepu akāsa jāna, ko nehī nirabāṇu,",
            "sāmī saɉaṇa sāṇu, milī nitu maujāṁ kare.",
        ],
        "hi": [
            "माया का पूरा मैदान (प्रपंच) अस्तित्वहीन होकर भी आया हुआ-सा दिखता है,",
            "मतिहीन मूर्ख उसी में उलझकर अपने आप को मारते हैं,",
            "कोई निष्काम व मुक्त (निर्वाण) प्रेमी आकाश की भाँति अलिप्त रहता है,",
            "सामी कहते हैं, अपने सज्जन प्रियतम से मिलकर वह नित्य आनंद-मौज मनाता है।",
        ],
        "en": [
            "All of Maya's wide field is non-existent, yet appears to come,",
            "Reckless fools strike and destroy their very own selves inside it,",
            "Only some liberated lover stays untouched like the sky,",
            "United with the Beloved friend, says Saami, forever reveling in bliss.",
        ],
        "poetic_hi": (
            "माया का सारा मैदान बिन हुए ही सच्चा सा छाया,\n"
            "बिन मति मूर्खों ने इसी में अपना आपा गँवाया;\n"
            "कोई मुक्त प्रेमी आकाश सा सबसे अलिप्त रहा—\n"
            "सामी! सजन से मिल नित्य आनंद की मौज उड़ाया।"
        ),
        "poetic_en": (
            "Maya's wide arena shines as though it truly stood,\n"
            "Where foolish minds undo themselves mistaking shadow for good.\n"
            "One liberated lover stays as untouched as the sky—\n"
            "Joined to the Dear Companion in bliss that does not die."
        ),
        "explanation_hi": "जिस 'मैदान' में अहंकार दौड़ रहा है, वह अस्तित्वहीन है। उसे छोड़ते ही आकाशवत् अलिप्तता और प्रियतम-मिलन का नित्य आनंद प्राप्त हो जाता है।",
        "explanation_en": "The arena where ego struggles does not even exist. Seeing its unreality frees the lover to enjoy perpetual companionship with the Beloved.",
    },
    {
        "uid": "saami_maya_be_054",
        "sloka_num": 90,
        "orig_sloka_num": 54,
        "sub_section": "Maya (Be)",
        "book_page": 30,
        "pdf_page": 45,
        "variants_note": "shows Avidya vanishing in a single word from the Satguru",
        "lines_dev": [
            "माया मंझि मुंझी, पिया सभु जीअ जहान जा,",
            "मरनि मति मरम रे, रातियूं ॾींहं रुझी,",
            "सामी कंहिं साधूअ जी, अविदिया आब बुझी,",
            "जंहिंके ॻाल्ह ॻुझी, सतिगुर ॾसी सरूप जी।",
        ],
        "lines_roman": [
            "māyā maṁjhi muṁjhī, piyā sabhu jīa jahāna jā,",
            "marani mati marama re, rātiyūṁ ɗīṁhaṁ rujhī,",
            "sāmī kaṁhiṁ sādhūa jī, avidiyā āba bujhī,",
            "jaṁhiṁke ɠālha ɠujhī, satigura ɗasī sarūpa jī.",
        ],
        "hi": [
            "जगत के सभी जीव माया के भीतर उलझकर फँस गए,",
            "बिना मर्म-बुद्धि के दिन-रात लिप्त होकर वे मरते-खपते रहते हैं,",
            "सामी कहते हैं, किसी साधु की अविद्या-आग/प्यास शांत हो गई,",
            "जिसे सतगुरु ने निज स्वरूप की वह गहरी गुप्त बात बता दी।",
        ],
        "en": [
            "Tangled inside Maya, all living souls fell confused,",
            "Busy day and night without discernment, they waste into death,",
            "Yet in some saint, says Saami, the glare of ignorance went out—",
            "To whom the true Guru disclosed the secret word of the Self.",
        ],
        "poetic_hi": (
            "माया के भीतर उलझकर सब जीव भटक पड़े,\n"
            "बिन मर्म रात-दिन झमेलों में ही मर पड़े;\n"
            "सामी! किसी साधु की अविद्या की आग बुझ गई—\n"
            "जब सतगुरु ने स्वरूप की गुप्त बात कह दी।"
        ),
        "poetic_en": (
            "Caught deep inside Maya's knot, all creatures lose their way,\n"
            "Dying inside busy toil through every night and day.\n"
            "Yet in one saint, says Saami, dark nescience died away—\n"
            "The moment his Guru spoke the secret of the Self's clear ray."
        ),
        "explanation_hi": "यह श्लोक अगले अध्याय 'अविदिया' का सेतु भी है—दिन-रात की व्यर्थ व्यस्तता अविद्या की उपज है, जिसे सतगुरु की एक गुप्त बात ('ॻाल्ह ॻुझी') तुरंत बुझा देती है।",
        "explanation_en": "Bridging directly into the coming chapter on Avidya, Saami shows that frantic day-and-night distraction ends the instant the Guru reveals the quiet secret of the Self.",
    },
    {
        "uid": "saami_maya_be_055",
        "sloka_num": 91,
        "orig_sloka_num": 55,
        "sub_section": "Maya (Be)",
        "book_page": 31,
        "pdf_page": 46,
        "variants_note": "classic image: beating the drum ('नगारो') of nirvana",
        "lines_dev": [
            "भोली भुलाई, सभु खे माया मोहणी,",
            "मति कसी मोॻो करे, वह में वहाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "वेठो वजाई, नगारो निरबाण जो।",
        ],
        "lines_roman": [
            "bholī bhulāī, sabhu khe māyā mohaṇī,",
            "mati kasī moɠo kare, vaha meṁ vahāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "veṭho vajāī, nagāro nirabāṇa jo.",
        ],
        "hi": [
            "भोली-सी दिखने वाली मोहिनी माया ने सबको भुला दिया,",
            "बुद्धि हरकर व मूढ़ बनाकर उसने सबको धारा में बहा दिया,",
            "सामी कहते हैं, साधु की छत्रछाया में कोई शूरवीर ही बच पाया,",
            "और अब वह स्थिर बैठकर निर्वाण का विजय-नगाड़ा बजा रहा है।",
        ],
        "en": [
            "Innocent-looking Maya led everyone astray by her charm,",
            "Dulling their minds, she swept them all down the current,",
            "Only some brave hero stayed safe under a saint's shade, says Saami—",
            "Seated calmly, beating the victory drum of nirvana.",
        ],
        "poetic_hi": (
            "भोली बनकर मोहिनी माया ने सबको भुला दिया,\n"
            "बुद्धि हर मूढ़ बनाकर धारा में बहा दिया;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "निर्वाण का विजय-नगाड़ा निश्चिंत हो बजा दिया।"
        ),
        "poetic_en": (
            "Wearing a harmless face, Maya led every soul astray,\n"
            "Numbed every wit and swept them down her rushing stream away.\n"
            "One hero found a saint's cool shade and won the final drum—\n"
            "Sounding nirvana's victory where storms no longer come."
        ),
        "explanation_hi": "सबसे खतरनाक छल भोला दिखने वाला मोह है। संत-शरण में बचा शूरवीर चुपचाप हार नहीं मानता, बल्कि निर्वाण की विजय-दुंदुभी बजाता है।",
        "explanation_en": "Illusion rarely looks fierce; it enters wearing an innocent smile. Sheltered by a saint, the hero beats nirvana's joyful kettle-drum in steadfast peace.",
    },
    {
        "uid": "saami_maya_be_056",
        "sloka_num": 92,
        "orig_sloka_num": 56,
        "sub_section": "Maya (Be)",
        "book_page": 31,
        "pdf_page": 46,
        "variants_note": "gl. परटखु = ज़ाहिर/प्रत्यक्ष",
        "lines_dev": [
            "ॾाढी ॾिवाली, माया ॾाइणि ॾंदरी,",
            "सामी कियो जंहिं सभु खे, समुझ कसी सवाली,",
            "को गुरमुखु गियानी रहे, कलकल कों खाली,",
            "अंदर अतुअ लाली, परटखु ॾिठी जंहिं पीअ जी।",
        ],
        "lines_roman": [
            "ɗāḍhī ɗivālī, māyā ɗāiṇi ɗaṁdarī,",
            "sāmī kiyo jaṁhiṁ sabhu khe, samujha kasī savālī,",
            "ko guramukhu giyānī rahe, kalakala koṁ khālī,",
            "aṁdara atua lālī, paraṭakhu ɗiṭhī jaṁhiṁ pīa jī.",
        ],
        "hi": [
            "यह बड़े दाँतों वाली डाइन माया बड़ी विकराल और दिवाला निकालने वाली है,",
            "सामी कहते हैं, इसने सबकी समझ हरकर उन्हें लाचार याचक (सवाली) बना दिया,",
            "कोई ज्ञानी गुरमुख ही इस घबराहट-हलचल से खाली (मुक्त) रहता है,",
            "जिसने अपने अंतःकरण में प्रियतम की प्रत्यक्ष लाली का दर्शन किया है।",
        ],
        "en": [
            "A ferocious, bankrupting witch is fanged Maya,",
            "Who stole everyone's discernment and turned them into beggars, says Saami,",
            "Only some wise Gurmukh remains free of turmoil and noise—",
            "Having beheld inside the unmistakable radiance of the Beloved.",
        ],
        "poetic_hi": (
            "विकराल डाइन माया सबका दिवाला निकालती है,\n"
            "समझ हरकर सामी सबको याचक बना डालती है;\n"
            "कोई ज्ञानी गुरमुख ही इस झंझट से मुक्त रहे—\n"
            "भीतर जिसने प्रिय की प्रत्यक्ष लाली निहारी है।"
        ),
        "poetic_en": (
            "Fanged Maya drains each treasury until the house lies bare,\n"
            "Stealing clear wit to turn proud folk to beggars everywhere.\n"
            "One wise Gurmukh stays wholly clear of agitation's sting—\n"
            "Seeing the Beloved's living glow shine plainly deep within."
        ),
        "explanation_hi": "जिसके भीतर कामना की भूख बची है वह सब कुछ पाकर भी 'सवाली' (भिखारी) है। प्रत्यक्ष आत्म-प्रकाश मिलते ही माँगने की वृत्ति मिट जाती है।",
        "explanation_en": "Anyone still ruled by lack stays a beggar ('savālī'). One direct glimpse of the Beloved's inner radiance ends every restless plea.",
    },
    {
        "uid": "saami_maya_be_057",
        "sloka_num": 93,
        "orig_sloka_num": 57,
        "sub_section": "Maya (Be)",
        "book_page": 31,
        "pdf_page": 46,
        "variants_note": "vivid closing image: entering the primordial Home ('आदी अतीअ घर में')",
        "lines_dev": [
            "ॿिआईअ मंझि ॿोड़ी, माया छॾियो माड़हुनि खे,",
            "मरनि मति मरम रे, सदा रव कूड़ी,",
            "को परेमी लंघी पारि पियो, सामी मुंहं मोड़ी,",
            "वेठो वनझ कोड़ी, आदी अतीअ घर में।",
        ],
        "lines_roman": [
            "ɓiāīa maṁjhi ɓoṛī, māyā chaɗiyo māṛahuni khe,",
            "marani mati marama re, sadā rava kūṛī,",
            "ko paremī laṁghī pāri piyo, sāmī muṁhaṁ moṛī,",
            "veṭho vanajha koṛī, ādī atīa ghara meṁ.",
        ],
        "hi": [
            "माया ने लोगों को द्वैत-भाव में डुबोकर छोड़ दिया है,",
            "वे मर्म-बुद्धि के बिना सदा झूठे कोलाहल (रव) में ही मरते हैं,",
            "कोई प्रेमी इस संसार से मुँह मोड़कर पार उतर गया,",
            "सामी कहते हैं, वह आत्म-धाम में स्थिर होकर करोड़ों का सच्चा सौदा (लाभ) कमा बैठा।",
        ],
        "en": [
            "Drowning people inside duality, Maya has abandoned them there,",
            "Without insight, they die amid endless false clamor,",
            "Yet some lover turned his face away and crossed to the farther shore,",
            "Seated inside the primordial Self-home, says Saami, reaping priceless wealth.",
        ],
        "poetic_hi": (
            "द्वैत के सागर में डुबोकर माया ने लोग छोड़ दिए,\n"
            "बिन मर्म झूठे शोर में सब जीवन बिता दिए;\n"
            "कोई प्रेमी मुँह मोड़कर उस पार उतर आया—\n"
            "सामी! आदि आत्म-घर में बैठ अनमोल सौदा पा लिया।"
        ),
        "poetic_en": (
            "Plunging people in duality, Maya left them on their own,\n"
            "To perish in false clamor with the secret never known.\n"
            "One lover turned his face away and crossed the farther line—\n"
            "Trading inside the First Home for wealth that does not pine."
        ),
        "explanation_hi": "'वनझ कोड़ी' व्यापारिक रूपक है—झूठे शोर का घाटा छोड़कर आदि आत्म-धाम में ठहर जाना ही जीवन का सबसे लाभकारी सौदा है।",
        "explanation_en": "Trading away false clamor for silent dwelling inside the primordial Home is, in Saami's mercantile metaphor, the soul's one true bargain.",
    },
    {
        "uid": "saami_maya_be_058",
        "sloka_num": 94,
        "orig_sloka_num": 58,
        "sub_section": "Maya (Be)",
        "book_page": 32,
        "pdf_page": 47,
        "variants_note": "gl. दब = फंदा/पाश; कठी = काट डाली",
        "lines_dev": [
            "सारी वसि लथी, माया मोह ममत सां,",
            "कंहिंके छॾे कीनकी, बिना दब दथी,",
            "को नेही वेस निकिरी, कीरी कलप कथी,",
            "जंहिंजी गंढि छुटी, सामी वेठो साध संगि।",
        ],
        "lines_roman": [
            "sārī vasi lathī, māyā moha mamata sāṁ,",
            "kaṁhiṁke chaɗe kīnakī, binā daba dathī,",
            "ko nehī vesa nikirī, kīrī kalapa kathī,",
            "jaṁhiṁjī gaṁḍhi chuṭī, sāmī veṭho sādha saṁgi.",
        ],
        "hi": [
            "समूची सृष्टि माया की मोह-ममता के वश में आ गई,",
            "बिना किसी एक नियम-फंदे के वह चालाकी से किसी को नहीं छोड़ती,",
            "कोई प्रेमी इस वेष से निकलकर कल्पना-कथाओं को काट देता है,",
            "जिसकी अज्ञान-गाँठ खुल गई, सामी कहते हैं, वह साधु-संगत में स्थिर बैठ गया।",
        ],
        "en": [
            "All has fallen under the spell of Maya's infatuation and mineness,",
            "Sly and unsparing, she traps everyone without warning,",
            "Yet some lover steps out of her guise and cuts through imagined tales,",
            "Whose inner knot lies untied, says Saami, seated in saintly fellowship.",
        ],
        "poetic_hi": (
            "मोह-ममता के वश में सारी सृष्टि उतर आई,\n"
            "बिन बंधन भी छल से इसने न कोई छोड़ा भाई;\n"
            "कोई प्रेमी वेश से निकल कल्पना काट गिराए—\n"
            "गाँठ खुल गई सामी, साधु-संगत में जा समाई।"
        ),
        "poetic_en": (
            "All came beneath the heavy spell of clinging and 'my own';\n"
            "Sly as a trap without a sign, she lets no soul alone.\n"
            "One lover stepped beyond her mask and cut her tales in two—\n"
            "And with his knot untied, sits safe among the saints and true."
        ),
        "explanation_hi": "जब तक हृदय की अज्ञान-गाँठ ('गंढि') बँधी है, मन कल्पनाओं में फँसा रहता है; साधु-संग मिलते ही वह गाँठ सहज खुल जाती है।",
        "explanation_en": "Once the knot of imagined stories is untied, the seeker leaves behind Maya's masquerade to rest easily in the fellowship of saints.",
    },
    {
        "uid": "saami_maya_be_059",
        "sloka_num": 95,
        "orig_sloka_num": 59,
        "sub_section": "Maya (Be)",
        "book_page": 32,
        "pdf_page": 47,
        "variants_note": "vivid finale: 'मति करे ग़रक़ु गियान में'",
        "lines_dev": [
            "सारी वसि लगी, माया मोह ममत सां,",
            "कंहिंके छॾे कीनकी, वनी साणु लगी,",
            "सामी कंहिं सही कई, जोगीसर जुॻी,",
            "तंहिंकों अती लॻी, मति करे ग़रक़ु गियान में।",
        ],
        "lines_roman": [
            "sārī vasi lagī, māyā moha mamata sāṁ,",
            "kaṁhiṁke chaɗe kīnakī, vanī sāṇu lagī,",
            "sāmī kaṁhiṁ sahī kaī, jogīsara juɠī,",
            "taṁhiṁkoṁ atī laɠī, mati kare ġaraqu giyāna meṁ.",
        ],
        "hi": [
            "समूची सृष्टि माया की मोह-ममता के वश में लग गई,",
            "किसी को भी नहीं छोड़ती, वन-जंगल तक साथ चिपकी रहती है,",
            "सामी कहते हैं, किसी महायोगी ने उसकी असलियत सही पहचान ली,",
            "और अपनी बुद्धि को ज्ञान में पूर्णतः डुबोकर (ग़रक़ कर) उसने परम को पा लिया।",
        ],
        "en": [
            "All creation got caught inside Maya's clinging attachment,",
            "She spares none, tagging right along even into the forest,",
            "Yet some master yogi recognized her true face, says Saami,",
            "And plunging his intellect deep in wisdom, crossed straight to the Self.",
        ],
        "poetic_hi": (
            "मोह-ममता के वश में दुनिया सारी लग गई,\n"
            "जंगल में भी पीछा न छोड़ा, संग ही डोल गई;\n"
            "किसी योगीश्वर ने उसकी असलियत जान ली सामी—\n"
            "मति ज्ञान में डुबोकर उसने परम पद पा लिया।"
        ),
        "poetic_en": (
            "All fell beneath Maya's charm of fondness and 'my own';\n"
            "Even inside the forest wild she leaves no monk alone.\n"
            "One master yogi saw right through the mask she chose to wear—\n"
            "And steeped his mind in wisdom deep to meet the Self right there."
        ),
        "explanation_hi": "केवल घर छोड़कर जंगल ('वन') जाने से माया नहीं छूटती, वह वहीं साथ लग जाती है। मुक्ति स्थान बदलने से नहीं, बल्कि बुद्धि को ज्ञान में डुबो देने से होती है।",
        "explanation_en": "Fleeing to the forest does not shake off Maya; she walks right beside the runner. Freedom comes from immersing the mind completely in direct wisdom.",
    },
    {
        "uid": "saami_maya_be_060",
        "sloka_num": 96,
        "orig_sloka_num": 60,
        "sub_section": "Maya (Be)",
        "book_page": 32,
        "pdf_page": 47,
        "variants_note": "gl. रमे = घूमता है; रामकली = रागिनी का नाम; ॻावंदो = गाता है",
        "lines_dev": [
            "सारी वसि चली, माया मोह ममत सां,",
            "को विरलो वीसासी बचियो, बाणिअ चई बली,",
            "जंहिंके ॾिनी सतिगुरू, बेहद मति भली,",
            "रमे रामकली, ॻावंदो वने भौन में।",
        ],
        "lines_roman": [
            "sārī vasi calī, māyā moha mamata sāṁ,",
            "ko viralo vīsāsī baciyo, bāṇia caī balī,",
            "jaṁhiṁke ɗinī satigurū, behada mati bhalī,",
            "rame rāmakalī, ɠāvaṁdo vane bhauna meṁ.",
        ],
        "hi": [
            "समूची सृष्टि माया की मोह-ममता के वश में चलती रही,",
            "सद्बुद्धि के बल से कोई विरला विश्वासी साधक ही बच पाया,",
            "जिसे सतगुरु ने असीम और कल्याणकारी विवेक प्रदान किया,",
            "वह अपने अंतर्मन के उपवन में 'रामकली' राग गाता हुआ आनंद से विचरता है।",
        ],
        "en": [
            "All walked captive under Maya's infatuation and mineness,",
            "Only some rare faithful seeker escaped by strength of pure word,",
            "To whom the true Guru granted boundless, auspicious wisdom—",
            "He wanders through the inner garden singing the melody of Ramkali.",
        ],
        "poetic_hi": (
            "मोह-ममता के वश में जग सारा चला गया,\n"
            "कोई विरला विश्वासी ही सद्वाणी के बल बचा;\n"
            "सतगुरु ने जिसे असीम उत्तम बुद्धि दी सामी—\n"
            "रामकली राग गाता वह मन-उपवन में विचर रहा।"
        ),
        "poetic_en": (
            "All walked beneath the sweeping pull of fondness and 'my own';\n"
            "One faithful soul escaped by strength of the Guru's word alone.\n"
            "Blessed with a boundless, radiant wit that never turns astray—\n"
            "He roams the garden of the heart singing Ramkali all day."
        ),
        "explanation_hi": "'रामकली' भारतीय शास्त्रीय संगीत का प्रातःकालीन भक्ति-राग है। अज्ञान की रात समाप्त होते ही विश्वासी साधक अंतर्मन के उपवन में जागृति का मधुर राग गाता है।",
        "explanation_en": "'Ramkali' is a radiant dawn raga of devotion. When illusion's night lifts, the faithful soul strolls the inner garden singing the music of awakening.",
    },
    {
        "uid": "saami_maya_be_061",
        "sloka_num": 97,
        "orig_sloka_num": 61,
        "sub_section": "Maya (Be)",
        "book_page": 33,
        "pdf_page": 48,
        "variants_note": "paired with #60; 'बेहद बाग़' = infinite inner garden",
        "lines_dev": [
            "सारी वसि चली, माया मोह ममत सां,",
            "कोड़िन में को हिकड़ो, बाणिअ बचियो बली,",
            "जंहिंके सतिगुर समुझ जी, ॻुझी ॻाल्ह सली,",
            "सो रमे रामकली, ॻावे बेहद बाग़ में।",
        ],
        "lines_roman": [
            "sārī vasi calī, māyā moha mamata sāṁ,",
            "koṛina meṁ ko hikaṛo, bāṇia baciyo balī,",
            "jaṁhiṁke satigura samujha jī, ɠujhī ɠālha salī,",
            "so rame rāmakalī, ɠāve behada bāġa meṁ.",
        ],
        "hi": [
            "समूची सृष्टि माया की मोह-ममता के वश में चलती रही,",
            "करोड़ों में कोई एक ही सद्वाणी की शक्ति से बच सका,",
            "जिसे सतगुरु ने सच्चे विवेक की गुप्त बात सुना दी,",
            "वह असीम बाग़ (अनंत चैतन्य) में 'रामकली' गाता हुआ विचरता है।",
        ],
        "en": [
            "All walked under the sway of Maya's clinging fondness,",
            "One among millions stayed safe through the might of the pure Word,",
            "To whom the true Guru whispered the secret of real insight—",
            "Now he strolls and sings Ramkali inside the boundless garden.",
        ],
        "poetic_hi": (
            "मोह-ममता के वश में सारी दुनिया चल रही,\n"
            "करोड़ों में कोई एक ही वाणी के बल बच रही;\n"
            "सतगुरु ने जिसे समझ की गुप्त बात कह दी—\n"
            "अनंत बाग़ में रामकली गाता वह झूम रहा वही।"
        ),
        "poetic_en": (
            "All marched along in attachment's grip under Maya's sway;\n"
            "One soul in millions held the Word and safely stepped away.\n"
            "Told by the Guru that secret truth no idle ears attend—\n"
            "He sings Ramkali inside a garden without fence or end."
        ),
        "explanation_hi": "'बेहद बाग़' उस अनंत आत्म-विस्तार का प्रतीक है जहाँ न कोई दीवार है न कोई भय—केवल सतगुरु के दिए विवेक का मधुर संगीत गूँजता है।",
        "explanation_en": "The 'boundless garden' images limitless inner freedom: touched by the Guru's secret word, the rare seeker sings Ramkali beyond every fence.",
    },
    {
        "uid": "saami_maya_be_062",
        "sloka_num": 98,
        "orig_sloka_num": 62,
        "sub_section": "Maya (Be)",
        "book_page": 33,
        "pdf_page": 48,
        "variants_note": "vivid image of the whole world dancing to Maya's tune",
        "lines_dev": [
            "रंगु अपारु रचियो, माया मोह ममत जो,",
            "तंहिं में जगु तदरूपु थी, नाना भाअ नचियो,",
            "को साधूजन सूरमो, बला कों बचियो,",
            "आतम सुखु सचो, सामी माणे सरब गति।",
        ],
        "lines_roman": [
            "raṁgu apāru raciyo, māyā moha mamata jo,",
            "taṁhiṁ meṁ jagu tadarūpu thī, nānā bhāa naciyo,",
            "ko sādhūjana sūramo, balā koṁ baciyo,",
            "ātama sukhu saco, sāmī māṇe saraba gati.",
        ],
        "hi": [
            "माया ने मोह-ममता का एक अपार रंगमंच रचा दिया,",
            "उसी में एकरूप होकर जगत नाना प्रकार के नाच नाचता रहा,",
            "कोई शूरवीर साधुजन ही इस बला से बच सका,",
            "सामी कहते हैं, वह सर्वत्र समाकर सच्चे आत्म-सुख का आनंद भोगता है।",
        ],
        "en": [
            "Maya staged a boundless spectacle of longing and 'my own',",
            "Identifying completely, the world danced a hundred different roles,",
            "Only some valiant saint escaped this calamity, says Saami—",
            "Tasting true joy of the Self as the all-pervading goal.",
        ],
        "poetic_hi": (
            "मोह-ममता का अपार रंगमंच माया ने सजाया,\n"
            "एकरूप होकर जगत अनेक भावों में नाच आया;\n"
            "कोई सूरमा साधु ही इस बला से बच सका—\n"
            "सामी! सर्वत्र समाकर सच्चा आत्म-सुख पाया।"
        ),
        "poetic_en": (
            "Maya painted a vast stage of fondness and desire,\n"
            "Where the whole world lost itself and danced in varied attire.\n"
            "One valiant saint stood clear and safe beyond her binding art—\n"
            "Tasting the Self's true bliss in every quarter of the heart."
        ),
        "explanation_hi": "जो दर्शक बनना छोड़कर नाटक में ही 'तदरूप' हो जाए, वह नाचता-भटकता है। सच्चा साधु साक्षी रहता है और आत्म-सुख में सर्वत्र तृप्त रहता है।",
        "explanation_en": "Forgetting oneself inside the show turns life into frantic dancing. Safe from the plague, the saint rests in the true joy of the Self everywhere.",
    },
    {
        "uid": "saami_maya_be_063",
        "sloka_num": 99,
        "orig_sloka_num": 63,
        "sub_section": "Maya (Be)",
        "book_page": 33,
        "pdf_page": 48,
        "variants_note": "paired with #62; 'कौतु कचो' = hollow show/promise",
        "lines_dev": [
            "माया रंगु रचियो, यारी भेद भरम जो,",
            "मोही मारे सभु खे, करे कौतु कचो,",
            "को सुजाॻो सूरमो, बला कों बचियो,",
            "सामी सुखु सचो, ॻोली लधाईं साध संगि।",
        ],
        "lines_roman": [
            "māyā raṁgu raciyo, yārī bheda bharama jo,",
            "mohī māre sabhu khe, kare kautu kaco,",
            "ko sujāɠo sūramo, balā koṁ baciyo,",
            "sāmī sukhu saco, ɠolī ladhāīṁ sādha saṁgi.",
        ],
        "hi": [
            "हे मित्र! माया ने भेद और भ्रम का अनूठा रंग रचा दिया,",
            "कच्चे-झूठे वादे व प्रपंच कर वह सबको मोहकर मारती है,",
            "कोई जागा हुआ शूरवीर ही इस बला से बच सका,",
            "सामी कहते हैं, साधु-संगत में खोजकर उसने सच्चा सुख पा लिया।",
        ],
        "en": [
            "O friend, Maya painted a dazzling show of division and doubt,",
            "Spinning brittle promises, she charms and slays every soul,",
            "Only some awakened hero escaped this calamity—",
            "And searching in saintly company, says Saami, found true happiness.",
        ],
        "poetic_hi": (
            "हे मित्र! माया ने भेद-भ्रम का अजब खेल रचाया,\n"
            "कच्चे झूठे वादों से सबको मोहकर मार गिराया;\n"
            "कोई जागा हुआ शूरवीर ही बचा सामी इससे—\n"
            "साधु-संग में खोजकर उसने सच्चा सुख पाया।"
        ),
        "poetic_en": (
            "O friend, Maya staged a show of error and division wide,\n"
            "Striking all with fragile vows that shatter when they're tried.\n"
            "One wide-awake brave hero escaped her glittering snare—\n"
            "Seeking in saintly fellowship the joy that waits right there."
        ),
        "explanation_hi": "माया के सारे आकर्षण 'कच्चे' होते हैं—आते हैं और टूट जाते हैं। स्थायी सच्चा सुख केवल जाग्रत संगति ('साध संगि') में खोजने से मिलता है।",
        "explanation_en": "Every worldly pledge Maya offers is brittle ('kaco'). Lasting happiness is discovered not in the spectacle, but through seeking in saintly fellowship.",
    },
    {
        "uid": "saami_maya_be_064",
        "sloka_num": 100,
        "orig_sloka_num": 64,
        "sub_section": "Maya (Be)",
        "book_page": 34,
        "pdf_page": 49,
        "variants_note": "100th sloka of Chapter 1 (Maya)!",
        "lines_dev": [
            "माया मोह मठी, कंहिंके छॾे कीनकी,",
            "विझी ॼारु भरम जो, सभ वसि वसि कुठी,",
            "सामी बचियो को सूरमो, साधूअ सरनि पठी,",
            "लोक परलोक ॿिई, लंघी चढ़ियो लख ते।",
        ],
        "lines_roman": [
            "māyā moha maṭhī, kaṁhiṁke chaɗe kīnakī,",
            "vijhī ɉāru bharama jo, sabha vasi vasi kuṭhī,",
            "sāmī baciyo ko sūramo, sādhūa sarani paṭhī,",
            "loka paraloka ɓiī, laṁghī caṛhiyo lakha te.",
        ],
        "hi": [
            "मोह-भरी इस प्रचंड माया ने किसी को भी नहीं छोड़ा,",
            "भ्रम का जाल डालकर सबको अपने वश में करके आहत किया,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की शरण पाकर बच सका,",
            "जो इहलोक और परलोक दोनों को लाँघकर परम लक्ष्य पर जा चढ़ा।",
        ],
        "en": [
            "Steeped in infatuation, Maya leaves no soul untouched,",
            "Casting illusion's net, she brings all captive and wounds them,",
            "Only some brave hero escaped entering a saint's refuge, says Saami,",
            "Crossing both this world and the next to mount the Unseen Goal.",
        ],
        "poetic_hi": (
            "मोह से भरी माया ने किसी को भी न छोड़ा,\n"
            "भ्रम का जाल बिछा सबको वश में कर मोड़ा;\n"
            "साधु की शरण में कोई सूरमा ही बचा सामी—\n"
            "दोनों लोक लाँघकर अलख शिखर से नाता जोड़ा।"
        ),
        "poetic_en": (
            "Drunk on infatuation, Maya lets not one go free,\n"
            "Throwing the net of error till all bend at her knee.\n"
            "One hero sought a saint's retreat and left the snare behind—\n"
            "Crossing both worlds to climb where the Unseen Goal shines."
        ),
        "explanation_hi": "संत की शरण ही वह सुरक्षित द्वार है जो इहलोक के लोभ और परलोक की अपेक्षा—दोनों से ऊपर उठाकर परम लक्ष्य से जोड़ देता है।",
        "explanation_en": "Entering a saint's sanctuary lifts the hero clean past both earthly clinging and afterlife ambition, straight into the Unseen Goal.",
    },
    {
        "uid": "saami_maya_be_065",
        "sloka_num": 101,
        "orig_sloka_num": 65,
        "sub_section": "Maya (Be)",
        "book_page": 34,
        "pdf_page": 49,
        "variants_note": "gl. छेरा = पैरों में बजने वाले घुँघरू; सुमेरु = महान पर्वत",
        "lines_dev": [
            "जीअ किया सभ ज़ेर, माया मोही मति सां,",
            "नचाई नाचूअ जान, पाई पैरनि छेरा,",
            "कोड़िन में को हिकड़ो, साधू चढ़ियो सुमेरु,",
            "बिना दिक़त देर, सामी ॾिसी सरूप खे।",
        ],
        "lines_roman": [
            "jīa kiyā sabha zera, māyā mohī mati sāṁ,",
            "nacāī nācūa jāna, pāī pairani cherā,",
            "koṛina meṁ ko hikaṛo, sādhū caṛhiyo sumeru,",
            "binā diqata dera, sāmī ɗisī sarūpa khe.",
        ],
        "hi": [
            "माया ने बुद्धि मोहकर सभी जीवों को अपने अधीन (ज़ेर) कर लिया,",
            "पैरों में घुँघरू बाँधकर वह उन्हें नर्तक की तरह नचाती रहती है,",
            "करोड़ों में कोई एक ही साधु (अध्यात्म के) सुमेरु पर्वत पर जा चढ़ा,",
            "सामी कहते हैं, बिना किसी कष्ट व विलंब के उसने निज स्वरूप को देख लिया।",
        ],
        "en": [
            "Charming their wits, Maya brought all beings beneath her heel,",
            "Tying ankle-bells upon them, she makes them dance like performers,",
            "Among millions, one rare saint climbed mount Sumeru,",
            "And without toil or delay, says Saami, beheld his own true Form.",
        ],
        "poetic_hi": (
            "बुद्धि मोहकर माया ने सबको अधीन कर लिया,\n"
            "पाँव में घुँघरू बाँध नाचने वाला बना दिया;\n"
            "करोड़ों में कोई एक साधु सुमेरु शिखर चढ़ा—\n"
            "बिन देर और दुख के सामी निज रूप देख लिया।"
        ),
        "poetic_en": (
            "Enchanting minds, Maya bent all beneath her sway,\n"
            "Strapping bells upon their feet to dance her tune all day.\n"
            "One saint among ten million scaled Sumeru's golden height—\n"
            "Without delay or hardship, finding Self in clearest light."
        ),
        "explanation_hi": "'पैरनि छेरा' (घुँघरू) बहुत सटीक रूपक है—माया के इशारे पर हर वासना हमें नचाती है। पर ऊँची चेतना (सुमेरु) पर चढ़ते ही बिना विलंब स्वरूप-दर्शन सुलभ है।",
        "explanation_en": "Like dancers jingling bells at a director's snap, unawakened minds jump to every craving. Rising to Sumeru's height brings effortless sight of the Self.",
    },
    {
        "uid": "saami_maya_be_066",
        "sloka_num": 102,
        "orig_sloka_num": 66,
        "sub_section": "Maya (Be)",
        "book_page": 34,
        "pdf_page": 49,
        "variants_note": "mirrors #7; closes Maya's warnings before the final 'dream & wonder' finale (#67-71)",
        "lines_dev": [
            "ॾई ॾीखारी, माया मोही माड़हुनि खे,",
            "समुझ कसी सामी चए, करे दिल कारी,",
            "रहे अलेपु अकास जान, को भाॻुवानु भारी,",
            "जंहिंके पियारी, सतिगुर सुरुकी सार जी।",
        ],
        "lines_roman": [
            "ɗaī ɗīkhārī, māyā mohī māṛahuni khe,",
            "samujha kasī sāmī cae, kare dila kārī,",
            "rahe alepu akāsa jāna, ko bhāɠuvānu bhārī,",
            "jaṁhiṁke piyārī, satigura surukī sāra jī.",
        ],
        "hi": [
            "झूठा दिखावा कर-करके माया ने लोगों को मोह लिया,",
            "सामी कहते हैं, वह दिल को मलिन करके उनकी समझ हर लेती है,",
            "कोई बड़ा भाग्यशाली ही आकाश की तरह अलिप्त रहता है,",
            "जिसे सतगुरु ने सार-तत्त्व (सत्य) की पावन चुस्की पिला दी है।",
        ],
        "en": [
            "Flaunting dazzling lures, Maya bewitches ordinary folk,",
            "Darkening the heart, says Saami, she steals away discernment,",
            "Only some richly blessed soul stays unstained like the sky—",
            "Given by the true Guru a sip of the living Essence.",
        ],
        "poetic_hi": (
            "झूठी चमक दिखा माया ने लोगों को मोह लिया,\n"
            "दिल काला कर सामी सबकी समझ को हर लिया;\n"
            "कोई बड़ा बड़भागी ही आकाश सा अलिप्त रहा—\n"
            "जिसे सतगुरु ने सार-रस की पावन चुस्की दी।"
        ),
        "poetic_en": (
            "Flashing painted wonders, Maya sweeps the crowd away,\n"
            "Clouding every heart until discernment fades to gray.\n"
            "One blessed soul stays stainless like the open morning sky—\n"
            "Fed one sweet sip of Essence by the Guru standing nigh."
        ),
        "explanation_hi": "चमक-दमक जब दिल को मलिन करती है, तब विवेक खो जाता है। सतगुरु का दिया एक घूँट सार-ज्ञान ही आकाश जैसी निर्मलता वापस देता है।",
        "explanation_en": "Painted glitter stains the heart and dulls discrimination. One sip of living Essence from the Guru restores sky-clear serenity.",
    },
    {
        "uid": "saami_maya_be_067",
        "sloka_num": 103,
        "orig_sloka_num": 67,
        "sub_section": "Maya (Be)",
        "book_page": 35,
        "pdf_page": 50,
        "variants_note": "gl. राई = सरसों का दाना (अत्यंत सूक्ष्म); iconic dream dissolution",
        "lines_dev": [
            "सुपने सौदाई, सुपने में दानाहु थियो,",
            "सुपने में सुमेरु थिए, सुपने में राई,",
            "सुपने जी सामी चए, सभ रचना रचाई,",
            "जाॻी जुदाई, सुपने सूदे न रहे।",
        ],
        "lines_roman": [
            "supane saudāī, supane meṁ dānāhu thiyo,",
            "supane meṁ sumeru thie, supane meṁ rāī,",
            "supane jī sāmī cae, sabha racanā racāī,",
            "jāɠī judāī, supane sūde na rahe.",
        ],
        "hi": [
            "स्वप्न में ही कोई पागल बन जाता है और स्वप्न में ही ज्ञानी,",
            "स्वप्न में ही विशाल सुमेरु पर्वत बनता है और स्वप्न में ही राई का दाना,",
            "सामी कहते हैं, यह संपूर्ण रचना स्वप्न की ही बनाई हुई है,",
            "जब जीव जाग जाता है, तो वियोग और स्वप्न का यह सारा सौदा कहीं नहीं रहता।",
        ],
        "en": [
            "In a dream one turns mad, in a dream turns wise,",
            "In a dream towers mount Sumeru, in a dream sits a mustard seed,",
            "All of creation, says Saami, is painted inside a dream—",
            "On waking, neither separation nor the dream-bargain remains.",
        ],
        "poetic_hi": (
            "सपने में ही पागल बना, सपने में ज्ञानी हुआ,\n"
            "सपने में सुमेरु पहाड़, सपने में राई हुआ;\n"
            "सामी! यह सारी रचना बस सपने का खेल है—\n"
            "आँख खुलते ही जुदाई मिटी, न सौदा शेष हुआ।"
        ),
        "poetic_en": (
            "In dream one walks a madman, in dream one turns a sage;\n"
            "In dream Sumeru rises high, a mustard seed fills the page.\n"
            "This whole creation, Saami says, is fashioned in a dream—\n"
            "And waking wipes away all parting, bargain, and scheme."
        ),
        "explanation_hi": "पागलपन और विद्वत्ता, सुमेरु और राई—सारे विरोधाभास स्वप्न के भीतर ही होते हैं। जागृति के एक क्षण में जुदाई का समूचा सौदा शांत हो जाता है।",
        "explanation_en": "Madness and wisdom, mountain and mustard seed—every contrast exists only within the dream. Awakening erases separation and dream-reckoning together.",
    },
    {
        "uid": "saami_maya_be_068",
        "sloka_num": 104,
        "orig_sloka_num": 68,
        "sub_section": "Maya (Be)",
        "book_page": 35,
        "pdf_page": 50,
        "variants_note": "gl. हासो = हँसी; कासो = मिट्टी का प्याला; नीर = पानी; famous paradox quartet #68-71",
        "lines_dev": [
            "हैरत अऊं हासो, अची हिकु अचरजु थी,",
            "साईं कोनही आतमा, कंधे की पतासो,",
            "गहणो ॿोड़ी सोन खे, मटीअ खे कासो,",
            "पाणी पियासो, सामी रहे नितु नीर जो।",
        ],
        "lines_roman": [
            "hairata aūṁ hāso, acī hiku acaraju thī,",
            "sāīṁ konahī ātamā, kaṁdhe kī patāso,",
            "gahaṇo ɓoṛī sona khe, maṭīa khe kāso,",
            "pāṇī piyāso, sāmī rahe nitu nīra jo.",
        ],
        "hi": [
            "यह देखकर बड़ा आश्चर्य और हँसी आती है, एक अजब तमाशा हुआ है,",
            "स्वामी आत्मा तो सब कहीं पूर्ण है, फिर यह मिट्टी के बताशे जैसा क्षुद्र खेल कैसा?",
            "सोने को गलाकर गहना बना दिया, मिट्टी को घड़कर प्याला कह दिया,",
            "सामी कहते हैं, जैसे पानी स्वयं ही पानी के लिए प्यासा बना रहे!",
        ],
        "en": [
            "What wonder and laughter! A marvel has come to pass—",
            "Nothing exists apart from the Self, yet it fashions a fragile sugar-drop!",
            "Melting gold into ornaments, calling clay an earthen cup,",
            "As though water itself, says Saami, stayed forever thirsty for water!",
        ],
        "poetic_hi": (
            "हैरत है और हँसी भी, अजब अचरज हुआ रे!\n"
            "साईं! केवल आत्मा है, फिर कैसा यह बताशे सा खेल रे?\n"
            "सोने को गला गहना कहा, मिट्टी को प्याला गढ़ा—\n"
            "पानी ही पानी को प्यासा रहे, सामी यह कैसी भूल रे!"
        ),
        "poetic_en": (
            "What wonder and what laughter! A riddle meets the eye—\n"
            "Naught lives outside the Self, yet sugar-toys go passing by.\n"
            "Gold gets called an ornament, and clay becomes a bowl—\n"
            "While water itself stays parched for water, Saami, soul for soul!"
        ),
        "explanation_hi": "'हैरत अऊं हासो' सामी की सबसे प्रसिद्ध चतुष्टयी (#68–71) है। सोने-गहने और मिट्टी-प्याले से दिखाते हैं कि ब्रह्म स्वयं पूर्ण होते हुए भी स्वयं के लिए प्यासा बनकर हँसी का खेल रचता है।",
        "explanation_en": "Opening the celebrated four-sloka finale ('wonder and laughter'), Saami smiles at the supreme paradox: gold forgetting it is gold, water begging for a drink of water.",
    },
    {
        "uid": "saami_maya_be_069",
        "sloka_num": 105,
        "orig_sloka_num": 69,
        "sub_section": "Maya (Be)",
        "book_page": 35,
        "pdf_page": 50,
        "variants_note": "gl. ख़लासी = आज़ादी/छुटकारा",
        "lines_dev": [
            "हैरत अऊं हासी, अची हिकु अचरजु थी,",
            "मनी वेठो पाण खे, अबिनासी नासी,",
            "सदा पवे सामी चए, चित में चौरासी,",
            "ख़ुदि री ख़लासी, करे केर करतार जी।",
        ],
        "lines_roman": [
            "hairata aūṁ hāso, acī hiku acaraju thī,",
            "manī veṭho pāṇa khe, abināsī nāsī,",
            "sadā pave sāmī cae, cita meṁ caurāsī,",
            "khudi rī khalāsī, kare kera karatāra jī.",
        ],
        "hi": [
            "बड़ा आश्चर्य और हँसी आती है, यह कैसा अद्भुत खेल हो गया!",
            "स्वयं अविनाशी होते हुए भी जीव अपने आप को नाशवान मान बैठा,",
            "सामी कहते हैं, इसी भ्रम से वह मन में सदा चौरासी के चक्र में पड़ता रहता है—",
            "अहंकार ('ख़ुदि') छोड़े बिना भला कौन कर्तार के खेल से मुक्त हो सकता है?",
        ],
        "en": [
            "What wonder and laughter! A strange marvel has arrived—",
            "Imperishable by nature, it sits believing itself to be perishable,",
            "And so tumbles forever, says Saami, inside eighty-four rounds in mind—",
            "Without dropping ego, who wins release from the Creator's play?",
        ],
        "poetic_hi": (
            "हैरत है और हँसी भी, अचरज यह निराला है,\n"
            "अविनाशी होकर जीव खुद को नाशवान मान बैठा है;\n"
            "इसी भरम से मन में सदा चौरासी झेलता सामी—\n"
            "अहंकार छोड़े बिना भला किसने मुक्ति पाई है?"
        ),
        "poetic_en": (
            "What wonder and what laughter! How strange a twist appears—\n"
            "The Undying thinks itself a thing that breaks and disappears.\n"
            "Trapped in mind by eighty-four, it turns round and round again—\n"
            "Without dropping ego, who slips free of the Maker's chain?"
        ),
        "explanation_hi": "जब तक 'मैं' (ख़ुदि) का छोटा अहंकार सुरक्षित रखा जाता है, तब तक अविनाशी आत्मा स्वयं को मरणशील मानकर भटकता रहता है। अहंकार का त्याग ही सच्ची ख़लासी है।",
        "explanation_en": "So long as ego ('khudi') survives, the immortal Self imagines itself mortal and stays trapped in mind-made rebirth. Dropping self-importance opens freedom.",
    },
    {
        "uid": "saami_maya_be_070",
        "sloka_num": 106,
        "orig_sloka_num": 70,
        "sub_section": "Maya (Be)",
        "book_page": 36,
        "pdf_page": 51,
        "variants_note": "celebrated final paradox: bubble dying of thirst inside water",
        "lines_dev": [
            "हैरत अऊं हासी, अची हिकु अचरजु थी,",
            "सामी जाणे पाण खे, अबिनासी नासी,",
            "खपड़ीअ में आकासु पियो, फाहीअ री फासी,",
            "पाणीअ में पियासी, मरे पपोटो मति री।",
        ],
        "lines_roman": [
            "hairata aūṁ hāso, acī hiku acaraju thī,",
            "sāmī jāṇe pāṇa khe, abināsī nāsī,",
            "khapaṛīa meṁ ākāsu piyo, phāhīa rī phāsī,",
            "pāṇīa meṁ piyāsī, mare papoṭo mati rī.",
        ],
        "hi": [
            "बड़ा आश्चर्य और हँसी आती है, यह कैसा अचरज हुआ!",
            "अविनाशी होकर भी, सामी कहते हैं, वह स्वयं को नाशवान मान बैठा,",
            "जैसे मिट्टी के टूटे ठीकरे (देह) में आकाश बिना फंदे के ही बँध गया हो,",
            "और जैसे पानी में रहता हुआ बुलबुला बुद्धि के बिना प्यास से मर जाए!",
        ],
        "en": [
            "What wonder and laughter! A marvel has taken place—",
            "Immortal in truth, says Saami, it counts itself as mortal;",
            "Like the sky trapped inside a clay shard without any noose at all,",
            "Like a water-bubble dying of thirst right inside the water, bereft of wit!",
        ],
        "poetic_hi": (
            "हैरत है और हँसी भी, अजब अचरज हुआ आज,\n"
            "अविनाशी होकर जीव खुद को नाशवान समझा आज;\n"
            "बिन फंदे टूटी खपड़ी में जैसे आकाश बंध जाए—\n"
            "पानी में रहकर बुलबुला प्यास से मरे बिना मति आज!"
        ),
        "poetic_en": (
            "What wonder and what laughter! How bright the riddle gleams—\n"
            "The Undying thinks itself a passing mortal made of dreams.\n"
            "Like sky boxed in a shard of clay without a single tether—\n"
            "A bubble dying of thirst in water, witless altogether!"
        ),
        "explanation_hi": "'पाणीअ में पियासी, मरे पपोटो मति री' सामी के संपूर्ण वेदांत का निचोड़ है—आनंद और सत्य हमारे चारों ओर और भीतर पानी की तरह भरा है, फिर भी अज्ञानवश हम प्यासे जीते और मरते हैं।",
        "explanation_en": "A bubble dying of thirst inside the sea encapsulates Saami's entire Vedantic teaching: infinite wholeness surrounds and composes us, yet ignorance imagines scarcity.",
    },
    {
        "uid": "saami_maya_be_071",
        "sloka_num": 107,
        "orig_sloka_num": 71,
        "sub_section": "Maya (Be)",
        "book_page": 36,
        "pdf_page": 51,
        "variants_note": "final sloka of Chapter 1 (Maya), completing 107 slokas (Alif 36 + Be 71)",
        "lines_dev": [
            "हैरत अऊं हासी, अची हिकु अचरजु थी,",
            "ख़ावंदु पंहिंजे ख़ियाल में, पियो फाहीअ री फासी,",
            "पवे नितु भुलनि जान, गंगा गिया काशी,",
            "ख़ुदि री ख़लासी, कहरु करे करतार जी।",
        ],
        "lines_roman": [
            "hairata aūṁ hāso, acī hiku acaraju thī,",
            "khāvaṁdu paṁhiṁje khiyāla meṁ, piyo phāhīa rī phāsī,",
            "pave nitu bhulani jāna, gaṁgā giyā kāśī,",
            "khudi rī khalāsī, kaharu kare karatāra jī.",
        ],
        "hi": [
            "बड़ा आश्चर्य और हँसी आती है, यह कैसा अद्भुत तमाशा हुआ!",
            "स्वयं स्वामी (परमात्मा) अपने ही ख़याल में बिना फंदे के ही फँस गया,",
            "और भटके हुए की तरह रोज़ गंगा, गया और काशी की तीर्थ-यात्रा करता फिरता है—",
            "अहंकार ('ख़ुदि') त्यागे बिना मुक्ति कहाँ? वह केवल कर्तार के प्रकोप (कष्ट) को ही न्योता देता है।",
        ],
        "en": [
            "What wonder and laughter! A dazzling marvel came to pass—",
            "The Master Himself snared Himself in thought without a noose,",
            "And wanders daily like the lost to Ganga, Gaya, and Kashi—",
            "Without shedding ego, no release comes; it only calls down the Maker's wrath.",
        ],
        "poetic_hi": (
            "हैरत है और हँसी भी, अचरज यह भारी रे,\n"
            "ख़ावंद अपने ही ख़याल में बिन फंदे बंधा रे;\n"
            "भटके सा रोज़ गंगा, गया और काशी घूमता फिरे—\n"
            "बिन ख़ुदि छोड़े मुक्ति नहीं, दुख में पड़ जाए रे!"
        ),
        "poetic_en": (
            "What wonder and what laughter! The joke is deep and wide—\n"
            "The Lord caught His own Self in thought without a knot tied!\n"
            "Like one bewildered, daily He walks Ganga, Gaya, and Kashi—\n"
            "Without shedding ego, no grace arrives—only the weight of His own law."
        ),
        "explanation_hi": "माया प्रकरण के अंतिम श्लोक में सामी दिखाते हैं कि तीर्थ-यात्राएँ भी तब तक अधूरी हैं जब तक अहंकार ('ख़ुदि') समाप्त न हो। असली मुक्ति स्वयं की कल्पना से जागने में है।",
        "explanation_en": "Closing the entire Maya chapter, Saami playfully notes that even sacred pilgrimages to Ganga, Gaya, and Kashi cannot free the mind until ego itself dissolves.",
    },
]
