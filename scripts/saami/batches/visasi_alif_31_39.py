#!/usr/bin/env python3
"""Batch 5.5b: Visasi (Alif) #31-39 (san_0570.pdf pp.202-204, book pp.187-189).

Extends existing pilot chapter 'visasi' (UID 'saami_ang_02_visasi', id=2),
which already holds pilot slokas #25-30.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "visasi"
CHAPTER_UID = "saami_ang_02_visasi"

SLOKAS: list[dict] = [
    {
        "uid": "saami_visasi_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Visasi (Alif)",
        "book_page": 187,
        "pdf_page": 202,
        "variants_note": "apparatus variants: 'जंहिं (को)', 'तंहिं (को)', 'सदा (को)', 'सुम्हियो (को)'",
        "lines_dev": [
            "भरम री भाणो, मनियो जिन महबूब जो,",
            "तिन जो मनु मोज में, सहजे समाणो,",
            "ॾेई वहाणो, हो सामी सुम्हिया सेज ते।",
        ],
        "lines_roman": [
            "bharama rī bhāṇo, maniyo jina mahabūba jo,",
            "tina jo manu moja meṁ, sahaje samāṇo,",
            "ɗeī vahāṇo, ho sāmī sumhiyā seja te.",
        ],
        "hi": [
            "जिन्होंने संदेह के बिना प्रियतम की इच्छा और आज्ञा को मान लिया,",
            "उनका मन सहज ही आनंद की तरंग में समा गया,",
            "सामी कहते हैं, वे तकिया लगाकर निश्चिंत भाव से सुख की सेज पर सो गए!",
        ],
        "en": [
            "Those who accepted the Beloved's will cleanly free of doubt,",
            "Found their hearts melting effortlessly into waves of joy;",
            "Resting heads on the pillow, says Saami, they slept carefree on the couch!",
        ],
        "poetic_hi": (
            "बिन भरम जिन्होंने महबूब का भाणा मान लिया,\n"
            "उनका मन सहज ही मस्ती-मौज में समा गया;\n"
            "सामी! तकिया लगा—\n"
            "वे निश्चिंत भाव से सुख की सेज पर सो गए!"
        ),
        "poetic_en": (
            "Whoever trusted the Beloved's wish with zero doubt inside,\n"
            "Felt the heart slip smoothly down joy's quiet tide.\n"
            "Resting easy on a pillow, says Saami, light and free—\n"
            "They sleep in deep serenity."
        ),
        "explanation_hi": "'भाणो मनियो महबूब जो'—चिंता तब घटती है जब हम अपनी ज़िद छोड़कर प्रियतम की रज़ा पर सिर रख देते हैं।",
        "explanation_en": "Surrendering personal stubbornness to the Beloved's will works like the softest pillow on earth.",
    },
    {
        "uid": "saami_visasi_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Visasi (Alif)",
        "book_page": 187,
        "pdf_page": 202,
        "variants_note": "ICONIC inner pilgrimage + Begampura sloka! fn.1 बेगमपुर = अहो शहर जंहिंमें ख़ुदीअ जी जाण न हुजे (ego-free city)",
        "lines_dev": [
            "मन मथुरा, दिल द्वारका, काया मंझि काशी,",
            "चेतनु वसे चित में, अलखु अबिनाशी,",
            "बिही ॾिसी पाण में, को विरलो विसासी,",
            "वञी थिये वासी, बेहद बेगम पुर जो।",
        ],
        "lines_roman": [
            "mana mathurā, dila dvārakā, kāyā maṁjhi kāśī,",
            "cetanu vase cita meṁ, alakhu abināśī,",
            "bihī ɗisī pāṇa meṁ, ko viralo visāsī,",
            "vañī thiye vāsī, behada begama pura jo.",
        ],
        "hi": [
            "मन ही मथुरा है, दिल ही द्वारका है और इस काया के भीतर ही काशी बसी है!",
            "अलख और अविनाशी चेतन प्रभु इसी चित्त के अंदर निवास करते हैं,",
            "कोई विरला विश्वासी ही शांत ठहरकर अपने भीतर दर्शन कर पाता है—",
            "और वह सदा के लिए उस असीम शोक-रहित 'बेगमपुरा' का निवासी बन जाता है!",
        ],
        "en": [
            "The mind is Mathura, the heart Dwaraka, and Kashi rests inside this body!",
            "Right inside consciousness dwells the Unseen, Undying One;",
            "Only one rare trusting seeker pauses calmly to look within—",
            "Becoming a resident forever of boundless Begampura, the City Without Sorrow!",
        ],
        "poetic_hi": (
            "मन ही मथुरा, दिल द्वारका, काया में ही काशी है,\n"
            "चित भीतर बसता वह अलख अविनाशी है;\n"
            "कोई विरला विश्वासी ठहर खुद को देख ले—\n"
            "सदा वासी हो जाए उस बेहद बेगमपुर जो!"
        ),
        "poetic_en": (
            "Mathura sits inside the mind, Dwaraka fills the breast,\n"
            "And Kashi gleams inside this frame where the Undying rests.\n"
            "One rare trusting heart stops still to look right in its hall—\n"
            "Dwelling inside Begampura, past ego, grief, and wall!"
        ),
        "explanation_hi": "संत सामी के अमरतम श्लोकों में एक! सामी की टिप्पणी कहती है—'बेगमपुर' वह शहर है जहाँ अहंकार ('ख़ुदी') की ज़रा भी गंध नहीं होती।",
        "explanation_en": "One of Saami's most celebrated verses: Mathura, Dwaraka, Kashi, and Ravidas's ego-free Begampura all open right indoors.",
    },
    {
        "uid": "saami_visasi_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Visasi (Alif)",
        "book_page": 187,
        "pdf_page": 202,
        "variants_note": "fn.2 परसाद = कृपा; fn.3 आदि जुगादि = अवाइल कां (since beginning of ages)",
        "lines_dev": [
            "जनकी जानी याद, आन याद करियां नितु तनखे,",
            "सामी मिलिया सुपिरिनि, पूची तिन परसाद,",
            "तनु मनु अरपियान भाउ सां, छॾी वादि विवादि,",
            "इहा आदि जुगादि, वात बणी विसाह जी।",
        ],
        "lines_roman": [
            "janakī jānī yāda, āna yāda kariyāṁ nitu tanakhe,",
            "sāmī miliyā supirini, pūcī tina parasāda,",
            "tanu manu arapiyāna bhāu sāṁ, chaɗī vādi vivādi,",
            "ihā ādi jugādi, vāta baṇī visāha jī.",
        ],
        "hi": [
            "जिनके हृदय में प्रियतम की याद बसी है, मैं भी नित्य उन्हीं की याद करता हूँ,",
            "सामी कहते हैं, उनकी कृपा और प्रसाद पाकर वे अपने प्रियतम से मिल गए—",
            "वाद-विवाद छोड़कर उन्होंने प्रेम-भाव से तन और मन अर्पित कर दिया,",
            "युगों के आदि से ही सच्चे विश्वास की यही सनातन रीत रही है!",
        ],
        "en": [
            "I keep constant memory of those who remember the Beloved,",
            "Receiving His grace, says Saami, they met the Beloved directly;",
            "Dropping all debate, they offered body and mind in tender love—",
            "Since the dawn of ages, this has been the steady way of trust.",
        ],
        "poetic_hi": (
            "जिनके मन में पिया की याद, मैं नित उन्हें सुमरूँ,\n"
            "सामी! उनकी कृपा-प्रसाद से प्रियतम मिल गए;\n"
            "वाद-विवाद छोड़ तन-मन प्रेम से अर्प दिया—\n"
            "आदि-जुगादि से भरोसे की यही रीत रही!"
        ),
        "poetic_en": (
            "I recall daily all who hold the Beloved inside their thought;\n"
            "Receiving grace, says Saami, His living presence is wrought.\n"
            "Laying down debate to offer body, mind, and love—\n"
            "Trust has walked this timeless road since ages dawned above."
        ),
        "explanation_hi": "वाद-विवाद छोड़कर प्रेम से तन-मन अर्पित करना ही आदि-जुगादि से चली आ रही विश्वास की सनातन राह है।",
        "explanation_en": "Dropping argument for wholehearted offering has remained trust's timeless rule from the start.",
    },
    {
        "uid": "saami_visasi_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Visasi (Alif)",
        "book_page": 188,
        "pdf_page": 203,
        "variants_note": "fn.1 हसती = हाथी (slaying the wild elephant of ego-mind!)",
        "lines_dev": [
            "विसासीअ वसती, सुध लधी सचु मों,",
            "चढ़ी जंहिंजे चित ते, महबत जी मसती,",
            "मारी मुं हसती, सौकु थियो सामी चए।",
        ],
        "lines_roman": [
            "visāsīa vasatī, sudha ladhī sacu moṁ,",
            "caṛhī jaṁhiṁje cita te, mahabata jī masatī,",
            "mārī muṁ hasatī, sauku thiyo sāmī cae.",
        ],
        "hi": [
            "विश्वासी के नगर में उसने सत्य के भीतर सच्ची सुध पा ली,",
            "जिसके चित्त पर दिव्य प्रेम की गहरी मस्ती चढ़ गई—",
            "मन के मदमस्त हाथी को मार गिराकर, सामी कहते हैं, वह परम आनंदित हो उठा!",
        ],
        "en": [
            "Inside the house of trust, he discovered clear truth,",
            "His heart swept upward by the intoxication of divine love;",
            "Felling the wild elephant of ego, says Saami, effortless bliss dawned!",
        ],
        "poetic_hi": (
            "विश्वासी की बस्ती में सच्ची सुध मिल गई,\n"
            "जिसके चित्त पर दिव्य महब्बत की मस्ती चढ़ी;\n"
            "मन-हाथी को मारकर सामी—\n"
            "सहज आनंद की ज्योति जल गई!"
        ),
        "poetic_en": (
            "Inside the village of true trust, he woke to living fact,\n"
            "Heart intoxicated high where love holds full impact.\n"
            "Taming the wild elephant of pride, says Saami, clean—\n"
            "Joy settles quiet and serene."
        ),
        "explanation_hi": "'मारी मुं हसती'—मदमस्त हाथी जैसा चंचल मन भी प्रेम की मस्ती के आगे सहज वश में आ जाता है।",
        "explanation_en": "Divine intoxication tames the wild elephant of ego-mind into serene ease.",
    },
    {
        "uid": "saami_visasi_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Visasi (Alif)",
        "book_page": 188,
        "pdf_page": 203,
        "variants_note": "fn.2 ऊंघ = निंद (sleep); fn.3 थालिसु = बे-वासितादार (neutral witness)",
        "lines_dev": [
            "विसासीअ आलमु, लधो सारीअ विस जो,",
            "परची ॾिनाईं पाण में, छॾी ऊंघ आलसु,",
            "रही माया मोह कों, ख़ुलासो ख़ालिसु,",
            "सामी थी थालिसु, वरती विध विचार सां।",
        ],
        "lines_roman": [
            "visāsīa ālamu, ladho sārīa visa jo,",
            "paracī ɗināīṁ pāṇa meṁ, chaɗī ūṁgha ālasu,",
            "rahī māyā moha koṁ, khulāso khālisu,",
            "sāmī thī thālisu, varatī vidha vicāra sāṁ.",
        ],
        "hi": [
            "विश्वासी ने समूची सृष्टि के सच्चे मर्म-लोक को पा लिया,",
            "नींद और आलस छोड़कर उसने स्वयं के भीतर ही स्वयं को सौंप दिया,",
            "माया और मोह से बिल्कुल मुक्त और निष्कपट होकर—",
            "सामी कहते हैं, वह निष्पक्ष साक्षी ('थालिस') बनकर पूरे विवेक से व्यवहार करता है।",
        ],
        "en": [
            "The trusting seeker realized the secret of the entire cosmos,",
            "Shaking off sleep and sloth, he settled straight inside himself;",
            "Standing free and pure past Maya and clinging—",
            "Acting as an impartial witness, says Saami, in clear reflection.",
        ],
        "poetic_hi": (
            "विश्वासी ने सारी सृष्टि का सार पा लिया,\n"
            "नींद-आलस छोड़ खुद के भीतर समा लिया;\n"
            "माया-मोह से खालिस-मुक्त हो रहा सामी—\n"
            "निष्पक्ष साक्षी बन विवेक से जीता रहा!"
        ),
        "poetic_en": (
            "The trusting heart grasped the whole world's quiet secret,\n"
            "Shedding drowsiness and sloth to settle deep inside it.\n"
            "Pure and unentangled past wealth's clinging grip—\n"
            "Moving as a fair witness with clear stewardship."
        ),
        "explanation_hi": "'छॾी ऊंघ आलसु'—विश्वास का मतलब आँख बंद कर सो जाना नहीं, बल्कि जागकर निष्पक्ष साक्षी बनकर जीना है।",
        "explanation_en": "True trust shakes off sloth and walks through daily life as an unbiased witness.",
    },
    {
        "uid": "saami_visasi_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Visasi (Alif)",
        "book_page": 188,
        "pdf_page": 203,
        "variants_note": "fn.4 निरासो = आस बिना इच्छा रहत (desireless); watching world-drama as Witness",
        "lines_dev": [
            "विसासीअ वासो, कयो अनीत पद में,",
            "पाई ॻियात गुरुअ जी, थियो निरमलु निरासो,",
            "सामी रखे न मन में, ममता जो मासो,",
            "ॾिसी तमाशो, साकी थी संसार जो।",
        ],
        "lines_roman": [
            "visāsīa vāso, kayo anīta pada meṁ,",
            "pāī ɠiyāta guruā jī, thiyo niramalu nirāso,",
            "sāmī rakhe na mana meṁ, mamatā jo māso,",
            "ɗisī tamāśo, sākī thī saṁsāra jo.",
        ],
        "hi": [
            "विश्वासी ने अखंड परम पद में ही अपना घर बना लिया,",
            "सतगुरु का ज्ञान पाकर वह निर्मल और आशा-रहित (निष्काम) हो गया,",
            "सामी कहते हैं, वह मन में रत्ती भर भी ममता नहीं रखता—",
            "और केवल साक्षी बनकर संसार के पूरे तमाशे को निहारता रहता है!",
        ],
        "en": [
            "The trusting seeker made his dwelling in the undivided state,",
            "Receiving the Guru's wisdom, he grew spotless and desireless;",
            "Holding not a grain of clinging in the mind, says Saami—",
            "He watches the world's theater quietly as Witness.",
        ],
        "poetic_hi": (
            "विश्वासी ने अखंड पद में अपना डेरा जमाया,\n"
            "गुरु-ज्ञान पा निर्मल और निष्काम हो गया;\n"
            "मन में रत्ती भर भी ममता न रखे सामी—\n"
            "साक्षी बन संसार का तमाशा देखता रहा!"
        ),
        "poetic_en": (
            "The trusting heart built house inside the Undivided state,\n"
            "Made clean and wish-free at the Guru's open gate.\n"
            "Holding not a single ounce of clinging in the breast—\n"
            "Watching the whole play calmly like a quiet guest."
        ),
        "explanation_hi": "'ॾिसी तमाशो, साकी थी'—रत्ती भर ममता न रहे तो संसार बोझ नहीं, एक रोचक नाटक बन जाता है।",
        "explanation_en": "Drop even one ounce of clinging, and the world softens from burden into passing theater.",
    },
    {
        "uid": "saami_visasi_alif_037",
        "sloka_num": 37,
        "orig_sloka_num": 37,
        "sub_section": "Visasi (Alif)",
        "book_page": 189,
        "pdf_page": 204,
        "variants_note": "dwelling in hidden wisdom & beholding the radiance of Supreme Self",
        "lines_dev": [
            "विसासीअ जो वासु, सदाईं गुझ ॻियात में,",
            "जिअं रहे मन में, अलिपु अचो आकासु,",
            "माया काया कुल में, सामी रहे निरासु,",
            "पाताईं परकासु, परची परमातम जो।",
        ],
        "lines_roman": [
            "visāsīa jo vāsu, sadāīṁ gujha ɠiyāta meṁ,",
            "jiaṁ rahe mana meṁ, alipu aco akāsu,",
            "māyā kāyā kula meṁ, sāmī rahe nirāsu,",
            "pātāīṁ parakāsu, paracī paramātama jo.",
        ],
        "hi": [
            "विश्वासी का वास सदा गूढ़ आत्म-ज्ञान के भीतर रहता है,",
            "जैसे मन के बीच भी निर्मल व अलिप्त आकाश सदा खुला रहता है,",
            "माया, काया और कुल में रहकर भी, सामी कहते हैं, वह निरासक्त रहता है—",
            "और परमात्मा से एकाकार होकर उसने परम प्रकाश पा लिया!",
        ],
        "en": [
            "The trusting soul abides always inside hidden Self-knowledge,",
            "Like spotless, untouched sky remaining wide inside the mind;",
            "Even amid wealth, body, and kin he stays free of craving, says Saami—",
            "Attaining the full radiance of the Supreme Self.",
        ],
        "poetic_hi": (
            "विश्वासी सदा गूढ़ ज्ञान के भीतर बसा है,\n"
            "मन में भी अलिप्त-उजला आकाश सा खुला है;\n"
            "माया-काया-कुल में रह निरासक्त सामी—\n"
            "परमातम से जुड़ परम प्रकाश पा लिया है!"
        ),
        "poetic_en": (
            "Trusting hearts reside inside deep knowing silently,\n"
            "Like untouched bright sky glowing even in the mind's sea.\n"
            "Amid kin, body, and wealth remaining light and unensnared—\n"
            "Flooded with the Supreme Self's own radiance laid bare."
        ),
        "explanation_hi": "आकाश मन के भीतर रहते हुए भी कभी मैला नहीं होता; वैसे ही विश्वासी गृहस्थी में रहकर भी प्रकाशमय रहता है।",
        "explanation_en": "Sky sits cleanly through cloud and storm; so does trust move unstained through family life.",
    },
    {
        "uid": "saami_visasi_alif_038",
        "sloka_num": 38,
        "orig_sloka_num": 38,
        "sub_section": "Visasi (Alif)",
        "book_page": 189,
        "pdf_page": 204,
        "variants_note": "fn.1 अबिनासी = नास न थियण वारो; fn.2 अनल = लालो आकासी पखीअ जो (legendary sky-bird living aloft!)",
        "lines_dev": [
            "अजबु अबिनासी, पदु ॾिठोस पाण में,",
            "समुझे को सामी चए, विरलो विसासी,",
            "पाणु कढी जो पाण मों, थियो आलम अबिनासी,",
            "वञी थियो वासी, अनल जान आकास में।",
        ],
        "lines_roman": [
            "ajabu abināsī, padu ɗiṭhos pāṇa meṁ,",
            "samujhe ko sāmī cae, viralo visāsī,",
            "pāṇu kaḍhī jo pāṇa moṁ, thiyo ālama abināsī,",
            "vañī thiyo vāsī, anala jāna akāsa meṁ.",
        ],
        "hi": [
            "उस अद्भुत और अविनाशी पद का दर्शन उसने अपने ही भीतर कर लिया,",
            "सामी कहते हैं, कोई विरला विश्वासी ही इस मर्म को समझ पाता है—",
            "अपने ही अहं से स्वयं को निकालकर वह अविनाशी लोक बन गया,",
            "और आकाश में रहने वाले अनल-पक्षी की भाँति ऊँचे गगन का वासी हो गया!",
        ],
        "en": [
            "He beheld that wondrous, undying state right inside himself,",
            "Only one rare trusting seeker grasps this, says Saami;",
            "Pulling himself cleanly out of ego, he grew imperishable—",
            "Living aloft in open sky like the mythical Anal bird!",
        ],
        "poetic_hi": (
            "अनोखा अविनाशी पद खुद भीतर देख लिया,\n"
            "कोई विरला विश्वासी सामी यह समझ सका;\n"
            "अहं से खुद को निकाल अविनाशी बन गया—\n"
            "अनल-पक्षी सा ऊँचे गगन में बस गया!"
        ),
        "poetic_en": (
            "Inside himself he saw the wondrous state beyond decay,\n"
            "Grasped only by some rare trusting heart along the way.\n"
            "Pulling self out of small self, he turned undying whole—\n"
            "Dwelling aloft like the sky-bird past earth's heavy bowl."
        ),
        "explanation_hi": "'अनल जान आकास में'—लोककथा का 'अनल' पक्षी कभी धरती पर नहीं उतरता; वैसा ही विश्वासी का मुक्त जीवन है।",
        "explanation_en": "Like the mythical sky-bird never landing on mud, the awakened seeker lives anchored in open awareness.",
    },
    {
        "uid": "saami_visasi_alif_039",
        "sloka_num": 39,
        "orig_sloka_num": 39,
        "sub_section": "Visasi (Alif)",
        "book_page": 189,
        "pdf_page": 204,
        "variants_note": "CLOSES Visasi (Alif)! fn.3 किरानित = तेज/जोति; unseen flower radiating sun, moon & lamp inside Wahdat (Oneness)",
        "lines_dev": [
            "विसासी वासिलु, वञी थियो वहदत में,",
            "जिते तूं मान ताह का, नको हैबत हलु,",
            "रूप रंग बिन पाड़ री, खुलियो ग़ैबी गुलु,",
            "किरानित जंहिंमें कुलु, सूरज चंदर चिराग़ जी।",
        ],
        "lines_roman": [
            "visāsī vāsilu, vañī thiyo vahadata meṁ,",
            "jite tūṁ māna tāha kā, nako haibata halu,",
            "rūpa raṁga bina pāṛa rī, khuliyo ġaibī gulu,",
            "kirānita jaṁhiṁmeṁ kulu, sūraja caṁdara cirāġa jī.",
        ],
        "hi": [
            "परम मिलन को प्राप्त विश्वासी उस अद्वैत एकता ('वहदत') में समा गया,",
            "जहाँ न तो 'तू' है, न अहंकार-मान है और न कोई भय या कोलाहल,",
            "जड़ और रूप-रंग से परे एक अनोखा अदृश्य पुष्प वहाँ खिल उठा—",
            "जिसकी एक किरण में सूर्य, चंद्रमा और सारे दीपकों का समग्र तेज समाया है!",
        ],
        "en": [
            "United at last, the trusting seeker merged straight into Oneness ('Wahdat'),",
            "Where neither 'you,' nor pride, nor dread, nor clamor enters;",
            "Rootless and beyond shape or color, an unseen flower blossomed—",
            "Containing inside one gleam the full glow of sun, moon, and every lamp!",
        ],
        "poetic_hi": (
            "मिलाप पाया विश्वासी वहदत में समा गया,\n"
            "न तू रहे न मान रहे, न डर न शोर रहा;\n"
            "बिन जड़ और रूप-रंग अनदेखा फूल खिला—\n"
            "सूरज-चाँद-दीयों का सारा तेज उसी में जगा!"
        ),
        "poetic_en": (
            "United past parting, trust melted straight into One,\n"
            "No 'you,' no pride, no tremor, no clamor under the sun.\n"
            "Rootless, past shape or dye, an unseen blossom broke—\n"
            "Holding sun, moon, and lamp-glow inside one radiant stroke!"
        ),
        "explanation_hi": "'विसासी (अलिफ़)' का शिखर समापन! 'वहदत' (एकता) में एक ऐसा जड़-रहित दिव्य फूल खिलता है जिसमें सूरज, चाँद और चिराग़ सबकी रोशनी सिमट जाती है।",
        "explanation_en": "An unforgettable close to Visasi (Alif): inside Wahdat blooms a rootless unseen flower holding sun, moon, and lamp alike.",
    },
]
