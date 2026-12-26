#!/usr/bin/env python3
"""Batch 5.9l: Mahabbat (Alif) #1-6 (san_0570.pdf pp.648-649, book pp.139-140, Part 2).

Prepends opening slokas #1-6 to existing pilot chapter 'mahabbat'
(UID 'saami_ang_04_mahabbat', id=4), which holds pilot #7-16.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 139,
        "pdf_page": 648,
        "variants_note": "fn.1 bahādur (hero), fn.2 sacāī/itibāra (truth/trust); Part 2 Mahabbat (Alif) #1",
        "lines_dev": [
            "बुझी पांज पमरु, महब्बत जे मैदान में,",
            "गहे थो अज़गैब जो, सदा सूरियो शेरु,",
            "चंभो हणी चित्त खे, ढाहे कंधु पेरु,",
            "अते क़ंद न फेरु, सैमि कियो सामी चए।",
        ],
        "lines_roman": [
            "bujhī pāṁja pamaru, mahabbata je maidāna meṁ,",
            "gahe tho azagaiba jo, sadā sūriyo śeru,",
            "caṁbho haṇī citta khe, ḍhāhe kaṁdhu peru,",
            "ate qaṁda na pheru, saimi kiyo sāmī cae.",
        ],
        "hi": [
            "प्रेम के मैदान में अपनी शक्ति समझकर उतर,",
            "वहाँ वह वीर सिंह सदैव अदृश्य जगत की ओर झपटता है।",
            "चित्त पर पंजा मारकर वह देह के किले और पैरों को ढहा देता है—",
            "सामी कहते हैं, उसने फिर पीछे न हटने की सच्ची शपथ ले ली है।",
        ],
        "en": [
            "Step knowingly onto love's open battleground,",
            "Where the brave lion forever leaps toward the unseen realm.",
            "Striking the mind with his paw, he topples pride's wall and footing—",
            "Taking, says Saami, an honest vow never to turn back.",
        ],
        "poetic_hi": (
            "पैर बूझकर धर तू इस प्रेम के मैदान,\n"
            "शूर-सिंह झपटे सदा अदृश्य की ओर महान;\n"
            "चित्त पर पंजा मारकर ढहाए अहं की भीत—\n"
            "सामी पक्की शपथ से न पीछे मोड़े जीत।"
        ),
        "poetic_en": (
            "Measure your strength before you walk out on affection's field,\n"
            "Where the bold lion leaps unseen and never turns to yield.\n"
            "One swipe strikes ego's fortress down and clears its stubborn wall—\n"
            "He swears an honest vow, says Saami, never to recall."
        ),
        "explanation_hi": "प्रेम के पहले श्लोक में ही सामी साधक को निर्भीक सिंह की उपमा देकर अहं-दुर्ग ढहाने को कहते हैं।",
        "explanation_en": "Opening Mahabbat, Saami casts the lover as a fearless lion toppling the ego's fortress.",
    },
    {
        "uid": "saami_mahabbat_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 139,
        "pdf_page": 648,
        "variants_note": "Part 2 Mahabbat (Alif) #2; variant notes in Ko.",
        "lines_dev": [
            "पेरु बुझे पाअ, महब्बत जे मैदान में,",
            "कुठा पिया थी केतरा, जाली लगि तंहिं जाअ,",
            "ॾिसी ॾुखियनि कीन खे, सामी सिक वधाअ,",
            "जीअंदे पाणु जलाअ, त पसणु थिए पिरि जो।",
        ],
        "lines_roman": [
            "peru bujhe pāa, mahabbata je maidāna meṁ,",
            "kuṭhā piyā thī ketarā, jālī lagi taṁhiṁ jāa,",
            "ɗisī ɗukhiyani kīna khe, sāmī sika vadhāa,",
            "jīaṁde pāṇu jalāa, ta pasaṇu thie piri jo.",
        ],
        "hi": [
            "प्रेम के मैदान में अपना पैर अच्छी तरह समझकर रखना,",
            "कितने ही लोग इस राह के कष्ट झेलकर उसी जगह घायल पड़े रह गए।",
            "दुखियों को देखकर घबराना नहीं, सामी कहते हैं, अपनी चाहत को और बढ़ा,",
            "और जीते-जी अपने अहं को जला दे, तभी प्रियतम का दर्शन होगा।",
        ],
        "en": [
            "Place your foot carefully inside the field of love,",
            "How many fell wounded right there enduring its fierce trials!",
            "Seeing suffering souls, do not recoil—grow your longing stronger,",
            "Burn up the self while still alive to catch the Beloved's sight.",
        ],
        "poetic_hi": (
            "कदम जरा बूझकर धर तू प्रेम के मैदान,\n"
            "कितने घायल हो गिरे सहकर चोट महान;\n"
            "दुखिया देख न डर कभी, चाहत को दे बढ़ा—\n"
            "जीते-जी खुद को जला तभी प्रीतम-दरस दिखा।"
        ),
        "poetic_en": (
            "Test every step you take across affection's burning lane,\n"
            "So many stumbled right on course beneath its testing pain.\n"
            "Seeing the hurt, keep longing fierce instead of turning gray—\n"
            "Burn ego up while breathing still to glimpse the Friend's bright day."
        ),
        "explanation_hi": "'जीअंदे पाणु जलाअ'—कठिनाइयों से डरे बिना अहं की आहुति देने पर ही प्रियतम का दर्शन संभव है।",
        "explanation_en": "Fearless longing burns ego alive, opening the path to behold the Beloved.",
    },
    {
        "uid": "saami_mahabbat_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 139,
        "pdf_page": 648,
        "variants_note": "fn.3 hiṣṣo (share/portion); Part 2 Mahabbat (Alif) #3; variant 'lahrī' in Ko.",
        "lines_dev": [
            "महब्बत जे मैदान में, आशिक रंगि रचनि,",
            "पवनि परवाननि जान, अखियूं अजबेनि,",
            "सांगु न वारिनि सिर जो, लोड़े मचु मथनि,",
            "मिठो मासु न तन, बिरहु जंहिंजी बकरी।",
        ],
        "lines_roman": [
            "mahabbata je maidāna meṁ, āśika raṁgi racani,",
            "pavani paravānani jāna, akhiyūṁ ajabeni,",
            "sāṁgu na vārini sira jo, loṛe macu mathani,",
            "miṭho māsu na tana, birahu jaṁhiṁjī bakarī.",
        ],
        "hi": [
            "प्रेम के मैदान में सच्चे आशिक उसी के रंग में रँग जाते हैं,",
            "उनकी आँखें पतंगों की तरह अद्भुत ज्योति पर टूट पड़ती हैं।",
            "सिर की तनिक भी परवाह किए बिना वे प्रेम की अलाव के बीच में कूद पड़ते हैं—",
            "जिसके हिस्से में विरह आ गया, उसके लिए देह का कोई मोह मीठा नहीं रहता।",
        ],
        "en": [
            "On the battlefield of love true lovers take the deepest dye,",
            "Their eyes dive like eager moths toward that wondrous flame.",
            "Caring nothing for their heads, they search right into the bonfire—",
            "Once longing claims its share, sweet flesh holds no more charm.",
        ],
        "poetic_hi": (
            "प्रेम-मैदान में आशिक रँग जाते निज रंग,\n"
            "अद्भुत लौ पर आ पड़ें मानो चंचल पतंग;\n"
            "शीश की परवाह बिन धधकते मच में धाएं—\n"
            "विरह जिसको मिल गया उसे देह-सुख न भाएं।"
        ),
        "poetic_en": (
            "True lovers wear the vivid dye across affection's square,\n"
            "Diving like astonished moths into the lantern's glare.\n"
            "Ignoring safety for the head, they seek the bonfire's core—\n"
            "Once longing claims its destined share, soft flesh appeals no more."
        ),
        "explanation_hi": "पतंगे के समर्पण से सामी बताते हैं कि विरह की लगन लगते ही शारीरिक सुख-मोह फीका पड़ जाता है।",
        "explanation_en": "Once longing becomes one's portion, bodily comfort pales beside the lover's flame.",
    },
    {
        "uid": "saami_mahabbat_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 140,
        "pdf_page": 649,
        "variants_note": "fn.1 caśko (taste), fn.2 ānandu (joy); Part 2 Mahabbat (Alif) #4",
        "lines_dev": [
            "महब्बत जे मैदान में, मिठनि कई मजलिस,",
            "माहिल थिया महराण में, चकी चाणी चस,",
            "मोटे मोटिया कीनकी, रिझिया मंझि रहस,",
            "सामी पियारे पोस, महबती मस्तानु किया।",
        ],
        "lines_roman": [
            "mahabbata je maidāna meṁ, miṭhani kaī majalisa,",
            "māhila thiyā maharāṇa meṁ, cakī cāṇī casa,",
            "moṭe moṭiyā kīnakī, rijhiyā maṁjhi rahasa,",
            "sāmī piyāre posa, mahabatī mastānu kiyā.",
        ],
        "hi": [
            "प्रेम के मैदान में मधुर संतों ने अपनी पावन महफ़िल सजाई,",
            "प्रशंसनीय स्वाद चखकर वे महासागर के भीतर ही बस गए।",
            "वे फिर लौटकर संसार की ओर नहीं मुड़े, बल्कि आनंद में रीझ गए,",
            "सामी कहते हैं, प्रियतम की सेवा-चाह ने उन प्रेमियों को मस्त बना दिया।",
        ],
        "en": [
            "On love's open ground the gentle ones held assembly,",
            "Tasting its rare delight, they settled deep inside the sea.",
            "None ever turned back home, charmed wholly by that bliss—",
            "Waiting on the Beloved, says Saami, turned them rapt with joy.",
        ],
        "poetic_hi": (
            "प्रेम-मैदान में मधुर संतों ने सजाई महफ़िल,\n"
            "अमृत का चसका चखकर बसे सागर की दिल;\n"
            "लौटे नहीं पीछे कभी आनंद-रंग में रीज—\n"
            "सामी प्रीतम-पोस से मस्त हुए सब चीज।"
        ),
        "poetic_en": (
            "Sweet-hearted souls convened a feast upon affection's lawn,\n"
            "And tasting that rare flavor stayed where boundless oceans yawn.\n"
            "Not one looked back toward lesser streets, enchanted by that cheer—\n"
            "The Beloved's cup, says Saami, made them rapt and crystal clear."
        ),
        "explanation_hi": "संतों की महफ़िल ('मजलिस') से प्रेम का स्वाद चखने वाला साधक कभी लौटकर संसार-मोह में नहीं फँसता।",
        "explanation_en": "Once tasted inside the saints' gathering, love's ocean leaves no wish to turn back.",
    },
    {
        "uid": "saami_mahabbat_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 140,
        "pdf_page": 649,
        "variants_note": "fn.3 vejho (near); Part 2 Mahabbat (Alif) #5",
        "lines_dev": [
            "महबतिनि मेड़ी, संस्या सटिया सीर में,",
            "चड़हिया इश्क अबेद जी, बाणिया चए बेड़ी,",
            "लंघिया पार समुँद कों, वांका सभु वेड़ी,",
            "नैननि कों नेड़ी, सुतह गॾिया सुपरी।",
        ],
        "lines_roman": [
            "mahabatini meṛī, saṁsyā saṭiyā sīra meṁ,",
            "caṛhiyā iśka abeda jī, bāṇiyā cae beṛī,",
            "laṁghiyā pāra samuṁda koṁ, vāṁkā sabhu veṛī,",
            "nainani koṁ neṛī, sutaha gaɗiyā suparī.",
        ],
        "hi": [
            "प्रेमियों ने अपने सारे संशय उठकर गहरी धारा में फेंक दिए,",
            "और अद्वैत इश्क़ की नाव पर चढ़ गए, जिसे मानो सच्चे वणिक-संत ने सँवारा हो।",
            "समुद्र के सारे टेढ़े भंवरों को पार करके वे उस किनारे पहुँच गए,",
            "जहाँ आँखों के बिल्कुल पास ही, स्वतः सुंदर प्रियतम से मिलन हो गया।",
        ],
        "en": [
            "Lovers tossed every clinging doubt straight into the deep current,",
            "Boarding the boat of non-dual love built for brave voyagers.",
            "Crossing all crooked swirls of sea to reach the distant shore,",
            "Spontaneously they met the Beloved right before their eyes.",
        ],
        "poetic_hi": (
            "प्रेमियों ने सब संशय फेंक दिए जल-धार,\n"
            "अभेद इश्क़ की नाव चढ़ निकले उस भव-पार;\n"
            "सागर के टेढ़े भंवर लांघ उतरे निज तीर—\n"
            "आँखों से भी पास मिले सहज सुंदर सुधीर।"
        ),
        "poetic_en": (
            "Tossing all clinging doubts away straight in the river's roll,\n"
            "They climbed aboard non-duality's boat and sailed for harbor whole.\n"
            "Past every twisting whirlpool, straight across the surging bay—\n"
            "Closer than their own blinking eyes, the Lovely Friend held sway."
        ),
        "explanation_hi": "'नैननि कों नेड़ी'—अद्वैत प्रेम की नाव में संशय बहाते ही प्रियतम अपनी आँखों से भी समीप मिलता है।",
        "explanation_en": "Dropping doubt into the current reveals the Beloved closer than one's very eyes.",
    },
    {
        "uid": "saami_mahabbat_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 140,
        "pdf_page": 649,
        "variants_note": "fn.4 sāgyo rūpu (the very same Form); Part 2 Mahabbat (Alif) #6",
        "lines_dev": [
            "महबतिनि मड़ी, मजलिस कई पाण में,",
            "पीअनि पियारनि रामु रसु, वाकनि साणु वड़े,",
            "सुतह पियो सामी चए, चेतन चंदु करे,",
            "रहति वाणु रड़े, तंहिं में तद रूपु थिया।",
        ],
        "lines_roman": [
            "mahabatini maṛī, majalisa kaī pāṇa meṁ,",
            "pīani piyārani rāmu rasu, vākani sāṇu vaṛe,",
            "sutaha piyo sāmī cae, cetana caṁdu kare,",
            "rahati vāṇu raṛe, taṁhiṁ meṁ tada rūpu thiyā.",
        ],
        "hi": [
            "प्रेमियों ने मिलकर आपस में आनंद की महफ़िल जमाई,",
            "ज्ञानपूर्ण वचनों के संग वे राम-रस स्वयं पीते और दूसरों को पिलाते हैं।",
            "सामी कहते हैं, चेतन-चंद्र के स्वतः उदित होते ही,",
            "सच्चे आचरण की ज्योति में वे स्वयं तद्रूप (परमात्म-स्वरूप) हो गए।",
        ],
        "en": [
            "Gathering close, true lovers opened fellowship among themselves,",
            "Drinking and sharing Ram's nectar spiced with lofty speech.",
            "Spontaneously, says Saami, awareness' moon shone bright—",
            "Moving in steady conduct, they became the very Form itself.",
        ],
        "poetic_hi": (
            "प्रेमियों ने मिल बैठकर रची पावन महफ़िल,\n"
            "राम-रस पिएं-पिलाएं ज्ञान-वाक्यों संग मिल;\n"
            "चेतन-चंद स्वतः उगा सामी मिटे सभी ताप—\n"
            "सच्ची रहत में चलते-चलते हुए तद्रूप आप।"
        ),
        "poetic_en": (
            "True lovers sat together and convened a quiet ring,\n"
            "Passing Ram's sweet nectar round while noble verses ring.\n"
            "Awareness' moon rose of itself, says Saami, clean and cool—\n"
            "Walking plain in steady truth, they fused inside the Whole."
        ),
        "explanation_hi": "'चेतन चंदु'—राम-रस के सत्संग से भीतर शीतल चेतना-चंद्र उगता है और साधक तद्रूप बन जाता है।",
        "explanation_en": "Shared nectar raises the cool moon of awareness until seeker and Form become one.",
    },
]
