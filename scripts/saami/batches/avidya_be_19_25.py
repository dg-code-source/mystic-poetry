#!/usr/bin/env python3
"""Batch 5.2d: Avidya (Be) #19-25 (final 7 slokas of Chapter 2 'avidya').

Source: san_0570.pdf pp.77-79 (book pp.62-64).
Completes Avidya: Alif #1-57 (excl. faded #31/#40) + Be #1-25 = 80 slokas!
"""
from __future__ import annotations

CHAPTER_ID = "avidya"
CHAPTER_UID = "saami_ang_06_avidya"

CHAPTER_META_OVERRIDE = {
    "title": "अविदिया प्रकरण 1: हीअ कंहिं लाई आहे, अविदिया ॾाइणि जीअ खे",
    "theme": "अविद्या, अज्ञान-भ्रम और विवेक-जागृति (भाग 1, अलिफ़ 1–57 व बे 1–25 — सम्पूर्ण)",
    "theme_en": "Avidya, Nescience and Awakening of Discernment (Part 1, Alif #1–57 & Be #1–25 — Complete)",
    "source_ref": "san_0570 Part 1, book pp. 37–64 (PDF pp. 52–79), Avidya (Alif #1–57 excl. faded #31/#40, Be #1–25)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अविदिया प्रकरण — सम्पूर्ण 80 प्रमाणित श्लोक)\n"
        "1. **अविद्या का भ्रम-जाल (अलिफ़ 1–48)**: रस्सी में साँप, धतूरे का नशा, मदारी का बंदर, घुन-लगी लकड़ी और मृगतृष्णा के रूपकों से सामी दिखाते हैं कि अविद्या कोई बाहरी शक्ति नहीं, मन की अपनी ही कल्पना है। (श्लोक #31 व #40 मूल स्कैन में धूमिल स्याही के कारण द्वितीय साक्ष्य हेतु स्थगित हैं।)\n"
        "2. **विद्या का सूर्योदय और सत्संगत (अलिफ़ 49–57)**: जैसे वर्षा आग बुझाती है और सूर्य अँधेरा मिटाता है, वैसे ही आत्म-विद्या अविद्या-दुख को शांत करती है और बूँद को अनंत धारा में लीन कर देती है।\n"
        "3. **औषधि, महा-सूर्य और अनहद पद (बे 1–25)**: अंतिम श्लोकों में सामी अविद्या को ऐसी रात बताते हैं जो बाह्य सूर्य से नहीं कटती, और ऐसी आग जिसे विद्या के जल से बार-बार बुझाना होता है—तभी मन की ममता मिटकर जीव आदि अनहद पद में विश्राम पाता है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_avidya_be_019",
        "sloka_num": 74,
        "orig_sloka_num": 19,
        "sub_section": "Avidya (Be)",
        "book_page": 62,
        "pdf_page": 77,
        "variants_note": "mirrors Maya (Be) #33; 'साबितु' = steadfast; 'गुरपाली' = Guru's care",
        "lines_dev": [
            "ॾाढी ॾिवाली, अविदिया ॾाइणि ॾंदरी,",
            "जंहिं फुरी सभ फ़क़ीर किया, कलकल सां खाली,",
            "सामी को साबितु रहे, आशिक़ु अबदाली,",
            "पूरी गुरपाली, दया जंहिंते दरस जी।",
        ],
        "lines_roman": [
            "ɗāḍhī ɗivālī, avidiyā ɗāiṇi ɗaṁdarī,",
            "jaṁhiṁ phurī sabha faqīra kiyā, kalakala sāṁ khālī,",
            "sāmī ko sābitu rahe, āśiqu abadālī,",
            "pūrī gurapālī, dayā jaṁhiṁte darasa jī.",
        ],
        "hi": [
            "यह बड़े दाँतों वाली अविद्या डाइन बड़ी विकराल और दिवालिया बनाने वाली है,",
            "जिसने सबको लूटकर कंगाल फ़क़ीर बना दिया और कलह-घबराहट से भरकर खोखला कर दिया,",
            "सामी कहते हैं, कोई संत-हृदय प्रेमी ही इसमें अडिग रह पाता है,",
            "जिस पर पूरी गुरु-पालना और प्रभु-दर्शन की दया होती है।",
        ],
        "en": [
            "A ferocious, bankrupting witch is fanged ignorance,",
            "Plundering all to penniless beggary and restless commotion;",
            "Only some saintly lover stands unshaken, says Saami—",
            "Sustained by full Guru-care and the mercy of Divine sight.",
        ],
        "poetic_hi": (
            "विकराल डाइन अविद्या सबका दिवाला निकालती है,\n"
            "लूटकर सबको कंगाल और खोखला कर डालती है;\n"
            "कोई संत आशिक़ ही इसमें अडिग रहे सामी—\n"
            "जिस पर पूरी गुरु-पालना व दर्शन की दया बरसती है!"
        ),
        "poetic_en": (
            "Fanged ignorance drains every house down to bare poverty,\n"
            "Leaving the crowd torn hollow with unrest relentlessly.\n"
            "One saintly lover stands unmoved where storms can never land—\n"
            "Kept safe by full Guru-care and the Beloved's merciful hand."
        ),
        "explanation_hi": "जहाँ गुरु-पालना ('गुरपाली') पूरी होती है, वहाँ अविद्या की लूट और आंतरिक कलकल प्रवेश नहीं कर सकती।",
        "explanation_en": "Full Guru-care shields the steadfast lover from ignorance's plunder and inner agitation.",
    },
    {
        "uid": "saami_avidya_be_020",
        "sloka_num": 75,
        "orig_sloka_num": 20,
        "sub_section": "Avidya (Be)",
        "book_page": 62,
        "pdf_page": 77,
        "variants_note": "gl. चांदियो = रतौंधी/अंधता; बद्ध = पत्थर/लाल; सोझरो = प्रकाश",
        "lines_dev": [
            "अविदिया चांदियो, अक़ुलु बलु अंधनि जो,",
            "ॾिसनि कीन अखिन सां, पधरि लालु पियो,",
            "कंहिं सुजाॻी सूरमे, कारजु सिध कियो,",
            "साधूअ संगि थियो, सामी जंहिंके सोझरो।",
        ],
        "lines_roman": [
            "avidiyā cāṁdiyo, aqulu balu aṁdhani jo,",
            "ɗisani kīna akhina sāṁ, padhari lālu piyo,",
            "kaṁhiṁ sujāɠī sūrame, kāraju sidha kiyo,",
            "sādhūa saṁgi thiyo, sāmī jaṁhiṁke sojharo.",
        ],
        "hi": [
            "अविद्या ने अंधे जीवों की अक़्ल और बल पर धुँधलापन (अंधापन) डाल दिया,",
            "वे खुली आँखों से भी सामने रखे अमूल्य लाल (रत्न) को नहीं देख पाते,",
            "किसी जाग्रत शूरवीर ने ही अपना जीवन-कार्य सिद्ध कर लिया—",
            "सामी कहते हैं, साधु-संगत के कारण जिसके भीतर उजाला (सोज़रो) हो गया।",
        ],
        "en": [
            "Ignorance clouded the wits and strength of the blind,",
            "So even with open eyes they miss the ruby lying plain before them;",
            "Only some awakened hero fulfilled his life's true purpose—",
            "Kindled with inner light, says Saami, inside a saint's company.",
        ],
        "poetic_hi": (
            "अविद्या ने अंधों की अक़्ल-बल पर धुँधलापन डाला,\n"
            "खुली आँख भी न दिखा सामने पड़ा अमूल्य लाला;\n"
            "किसी जागे सूरमा ने अपना काज सिद्ध कर लिया—\n"
            "सामी! साधु-संग मिलते ही भीतर हुआ उजाला!"
        ),
        "poetic_en": (
            "Ignorance blinded wit and strength with mist before the eye,\n"
            "Missing the ruby lying plain where open pathways lie.\n"
            "One wide-awake brave hero brought his errand home complete—\n"
            "Lit by the dawn of holy light found at a saint's own feet."
        ),
        "explanation_hi": "'पधरि लालु पियो'—सबसे अमूल्य रत्न सामने ही खुला रखा है, बस अविद्या का मोतियाबिंद हटते ही साधु-संग के उजाले में साफ चमक उठता है।",
        "explanation_en": "The priceless ruby sits in plain daylight; holy company simply clears the cataract of ignorance.",
    },
    {
        "uid": "saami_avidya_be_021",
        "sloka_num": 76,
        "orig_sloka_num": 21,
        "sub_section": "Avidya (Be)",
        "book_page": 62,
        "pdf_page": 77,
        "variants_note": "gl. वरियामु = सयाना/विवेकी; echoes 'बिना बोध' blindness",
        "lines_dev": [
            "यारी भरमु पियो, जुदाईअ जो जॻ में,",
            "मारी तिन माड़हुनि जो, अक़ुलु गुमु कियो,",
            "सामी बझी साध संगि, को वरियामु वियो,",
            "बिना बोध पियो, ॾिसे कीन अखियन सां।",
        ],
        "lines_roman": [
            "yārī bharamu piyo, judāīa jo jaɠa meṁ,",
            "mārī tina māṛahuni jo, aqulu gumu kiyo,",
            "sāmī bajhī sādha saṁgi, ko variyāmu viyo,",
            "binā bodha piyo, ɗise kīna akhiyana sāṁ.",
        ],
        "hi": [
            "हे मित्र! जगत में वियोग (द्वैत) का भारी भ्रम पड़ गया है,",
            "जिसने मार-पीटकर लोगों की अक़्ल ही गुम कर दी,",
            "सामी कहते हैं, कोई विवेकी शूरवीर ही साधु-संग से बँधकर पार चला गया—",
            "बिना आत्म-बोध के तो व्यक्ति अपनी आँखों से भी कुछ सही नहीं देख पाता।",
        ],
        "en": [
            "O friend, the delusion of separation has fallen over the world,",
            "Bewildering people till their clear reason vanished away;",
            "Only some wise hero bound to saintly company passed safely on—",
            "Without inner awakening, even open eyes see nothing straight.",
        ],
        "poetic_hi": (
            "हे मित्र! जग में जुदाई का गहरा भ्रम पड़ा है,\n"
            "जिसने सब लोगों की अक़्ल को गुम कर दिया है;\n"
            "साधु-संग से बँध कोई विवेकी पार चला गया—\n"
            "बिन बोध के सामी आँखें भी अंधी रह गई हैं!"
        ),
        "poetic_en": (
            "O friend, division's heavy mist hangs thick across the land,\n"
            "Blunting the wit of folk until none sees what lies at hand.\n"
            "One wise soul bound to saintly grace passed cleanly to the shore—\n"
            "Without awakening, open eyes see nothing at the core."
        ),
        "explanation_hi": "केवल चर्म-चक्षु पर्याप्त नहीं; बिना आंतरिक बोध के सब ओर वियोग ही दिखता है। सत्संग से ही ज्ञान-चक्षु खुलता है।",
        "explanation_en": "Physical sight alone perceives only separation; insight born of holy fellowship opens the eye of unity.",
    },
    {
        "uid": "saami_avidya_be_022",
        "sloka_num": 77,
        "orig_sloka_num": 22,
        "sub_section": "Avidya (Be)",
        "book_page": 63,
        "pdf_page": 78,
        "variants_note": "gl. औखदु = औषधि/दवा; मदु = शराब/रस; iconic spiritual medicine pair #22-23",
        "lines_dev": [
            "अविदिया जो औखदु, सतिगुर ॾसियो सिख खे,",
            "पीताईं परतीति सां, सामी महबति मदु,",
            "घरी लधाईं घर मों, आदी अलैह पदु,",
            "मिटे ॾुख दरदु, इसथित रहे अकास जान।",
        ],
        "lines_roman": [
            "avidiyā jo aukhadu, satigura ɗasiyo sikha khe,",
            "pītāīṁ paratīti sāṁ, sāmī mahabati madu,",
            "gharī ladhāīṁ ghara moṁ, ādī alaiha padu,",
            "miṭe ɗukha daradu, isathita rahe akāsa jāna.",
        ],
        "hi": [
            "सतगुरु ने शिष्य को अविद्या मिटाने की अचूक औषधि बता दी,",
            "सामी कहते हैं, उसने पूरे विश्वास के साथ प्रेम की मदिरा पी ली,",
            "फिर क्षण भर में उसने अपने ही घर में आदि अलख पद को पा लिया—",
            "सारे दुख-दर्द मिट गए और वह आकाश की भाँति अचल स्थित हो गया।",
        ],
        "en": [
            "The true Guru prescribed for His disciple the medicine for ignorance,",
            "With unwavering trust, says Saami, he drank the wine of Love,",
            "And found within his very own house the primal, boundless state—",
            "All pain dissolved, and he abides unmoved like the open sky.",
        ],
        "poetic_hi": (
            "अविद्या की सच्ची दवा सतगुरु ने शिष्य को बताई,\n"
            "श्रद्धा संग उसने प्रेम की पावन मदिरा पी ली;\n"
            "क्षण भर में भीतर घर में आदि अलख पद पा लिया—\n"
            "दुख-दर्द मिटे सामी, गगन सा अडिग टिक रहा!"
        ),
        "poetic_en": (
            "The Guru handed His disciple the cure for ignorance old;\n"
            "With quiet trust he drank the wine of Love more pure than gold.\n"
            "Inside his own house in an hour he found the Primal State—\n"
            "All sorrow vanished, calm as sky above the turning gate."
        ),
        "explanation_hi": "प्रेम और विश्वास ('परतीति सां महबति मदु') ही अविद्या की सबसे मीठी औषधि है, जो बिना कड़वाहट के सारे दुख-दर्द शांत कर देती है।",
        "explanation_en": "The sweetest cure for ignorance is trust-filled Love: one draught heals every ache and settles the heart like sky.",
    },
    {
        "uid": "saami_avidya_be_023",
        "sloka_num": 78,
        "orig_sloka_num": 23,
        "sub_section": "Avidya (Be)",
        "book_page": 63,
        "pdf_page": 78,
        "variants_note": "paired with #22; 'हद परे अनहदु' & 'मुशकी कुशकी'",
        "lines_dev": [
            "अविदिया जो औखदु, सतिगुर ॾसियो सिख खे,",
            "सामी सम सीतलु थियो, मिटे ॾुख दरदु,",
            "ॿुधाईं ॿिआईअ री, हद परे अनहदु,",
            "पाई पूरनु पदु, मुशकी कुशकी कीनकी।",
        ],
        "lines_roman": [
            "avidiyā jo aukhadu, satigura ɗasiyo sikha khe,",
            "sāmī sama sītalu thiyo, miṭe ɗukha daradu,",
            "ɓudhāīṁ ɓiāīa rī, hada pare anahadu,",
            "pāī pūranu padu, muśakī kuśakī kīnakī.",
        ],
        "hi": [
            "सतगुरु ने शिष्य को अविद्या की अचूक औषधि बता दी,",
            "सामी कहते हैं, उसके सारे दुख-दर्द मिट गए और वह समभाव से शीतल हो गया,",
            "द्वैत छोड़कर उसने सीमा के पार गूँजने वाला अनहद नाद सुन लिया—",
            "और पूर्ण पद को पाकर फिर उसे सूखे-रूखे (बाह्य स्वाद) की कोई भूख न रही।",
        ],
        "en": [
            "The true Guru gave His disciple the sure cure for ignorance,",
            "Pain and grief vanished, says Saami, leaving him cool in equipoise;",
            "Free of duality, he heard the Unstruck Sound beyond all borders—",
            "Attaining the complete state, he craves dry husks no more.",
        ],
        "poetic_hi": (
            "अविद्या की दवा सतगुरु ने शिष्य को दे दी,\n"
            "सामी! दुख-दर्द मिटे, समभाव की शीतलता छा गई;\n"
            "द्वैत छोड़ सीमा के पार अनहद नाद सुन लिया—\n"
            "पूर्ण पद पाकर अब सूखी छाल की चाह मिट गई!"
        ),
        "poetic_en": (
            "The Guru poured out for His student the balm for nescience old;\n"
            "Every sorrow melted off, calm poise took gentle hold.\n"
            "Beyond all walls and twoness he heard the Unstruck Song—\n"
            "Full in the Whole, no hollow husks can tempt him now for long."
        ),
        "explanation_hi": "'हद परे अनहदु'—जब भीतर पूर्णता और अनहद शांति गूँजती है, तो बाहरी तुच्छ स्वाद अपने आप छूट जाते हैं।",
        "explanation_en": "Once the Unstruck Sound echoes beyond every mental border, brittle external cravings drop off on their own.",
    },
    {
        "uid": "saami_avidya_be_024",
        "sloka_num": 79,
        "orig_sloka_num": 24,
        "sub_section": "Avidya (Be)",
        "book_page": 63,
        "pdf_page": 78,
        "variants_note": "gl. जतन = कोशिश; darkness not cleared by physical sun",
        "lines_dev": [
            "अविदिया अंधारी, मिटे न सूरज सम री,",
            "लोड़ी सभु सियाणा मड़ी, कनि जतन जारी,",
            "समझे को सामी चए, भाॻुवानु यारी,",
            "बेहद जी बारी, पटी ॾिनो जंहिं पीअ खे।",
        ],
        "lines_roman": [
            "avidiyā aṁdhārī, miṭe na sūraja sama rī,",
            "loṛī sabhu siyāṇā maṛī, kani jatana jārī,",
            "samajhe ko sāmī cae, bhāɠuvānu yārī,",
            "behada jī bārī, paṭī ɗino jaṁhiṁ pīa khe.",
        ],
        "hi": [
            "अविद्या की यह गहरी अँधेरी रात साधारण सूर्य से नहीं मिटती,",
            "सभी चतुर-सयाने मिलकर अनेक प्रयास करते-करते हार गए,",
            "सामी कहते हैं, कोई भाग्यशाली मित्र ही इस रहस्य को समझ पाता है—",
            "जिसने भीतर असीम की खिड़की खोलकर प्रियतम का दर्शन पा लिया।",
        ],
        "en": [
            "This midnight of ignorance is not dispelled by the ordinary sun,",
            "All the clever gathered round and spent their tricks in vain;",
            "Only some richly blessed friend understands, says Saami—",
            "Throwing open the window of the Boundless to behold the Beloved.",
        ],
        "poetic_hi": (
            "अविद्या की यह रात साधारण सूरज से नहीं मिटती,\n"
            "सारे सयाने मिल यत्न कर-कर हार बैठे;\n"
            "कोई बड़भागी यार ही यह भेद समझता सामी—\n"
            "असीम की खिड़की खोल प्रियतम को देख बैठा!"
        ),
        "poetic_en": (
            "No common morning sun dissolves dark nescience's midnight thick,\n"
            "Though every clever mind combines to ply its sharpest trick.\n"
            "One blessed friend alone understands, says Saami, calm and free—\n"
            "Throwing wide the boundless window where the Dear waits visibly."
        ),
        "explanation_hi": "'बेहद जी बारी' (असीम की खिड़की)! अज्ञान के भीतर सूर्य की बाहरी किरण नहीं पहुँचती—जब विवेक की खिड़की खुलती है तो स्वयं प्रकाश भर जाता है।",
        "explanation_en": "Opening 'the window of the Boundless' floods the room with light no outer sun can reach.",
    },
    {
        "uid": "saami_avidya_be_025",
        "sloka_num": 80,
        "orig_sloka_num": 25,
        "sub_section": "Avidya (Be)",
        "book_page": 64,
        "pdf_page": 79,
        "variants_note": "gl. वारोंवारा = घड़ी-घड़ी/बार-बार; final sloka of Chapter 2 (Avidya)",
        "lines_dev": [
            "बाह अविदिया आ, साड़े सभु संसार खे,",
            "तंहिंके विदिया जल सां, वारोंवारा बुझाए,",
            "साफ़ु करे सामी चए, मन जी ममत मिटाए,",
            "नकी कछु न भाए, आदी अनहद पद में।",
        ],
        "lines_roman": [
            "bāha avidiyā ā, sāṛe sabhu saṁsāra khe,",
            "taṁhiṁke vidiyā jala sāṁ, vāroṁvārā bujhāe,",
            "sāphu kare sāmī cae, mana jī mamata miṭāe,",
            "nakī kachu na bhāe, ādī anahada pada meṁ.",
        ],
        "hi": [
            "अविद्या एक धधकती आग है जो सारे संसार को जला रही है,",
            "इसे आत्म-विद्या के शीतल जल से बार-बार बुझाते रहना चाहिए,",
            "सामी कहते हैं, मन की सारी ममता मिटाकर अंतःकरण को निर्मल कर लो—",
            "फिर उस आदि अनहद पद में किसी भी बाह्य वस्तु की इच्छा शेष नहीं रहती।",
        ],
        "en": [
            "Ignorance is a blazing fire scorching the entire world,",
            "Quench it again and again with the cool water of wisdom;",
            "Wiping possessiveness from the mind, cleanse it pure, says Saami—",
            "Then nothing else tempts the heart in the primal Unstruck State.",
        ],
        "poetic_hi": (
            "अविद्या आग है जो जग को निरंतर जला रही है,\n"
            "विद्या के जल से इसे बार-बार बुझाते रहो;\n"
            "मन की ममता मिटा सामी इसे निर्मल कर लो—\n"
            "आदि अनहद पद में फिर कुछ और न भाएगा!"
        ),
        "poetic_en": (
            "Ignorance burns like a wildfire across the restless earth—\n"
            "Pour wisdom's water on the sparks again with steady worth.\n"
            "Wash clean the mind of 'mine' and 'all,' says Saami, calm and free—\n"
            "And nothing else pulls at the heart inside Eternity."
        ),
        "explanation_hi": "अविदिया प्रकरण का समापन एक व्यावहारिक साधना-सूत्र से होता है—'वारोंवारा बुझाए'! ज्ञान केवल एक दिन का अनुभव नहीं, मन की ममता पर हर घड़ी विवेक का जल छिड़कने की जागरूक कला है।",
        "explanation_en": "Closing the entire Avidya chapter, Saami turns profound metaphysics into daily practice: keep pouring wisdom's cool water on every spark of possessiveness until the heart rests effortless in the Unstruck State.",
    },
]
