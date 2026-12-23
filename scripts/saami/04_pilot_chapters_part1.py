#!/usr/bin/env python3
"""Verified Part 1 pilot chapters for Saami Ja Sloka (Maya #1-15 + Visasi #25-30).

All Hindi and English line translations, poetic translations, and commentaries
are newly authored against visually proofed san_0570.pdf scans (no copied modern prose).
Zero Perso-Arabic codepoints anywhere; zero Devanagari in English/Roman fields.
"""
from __future__ import annotations

MAYA_CHAPTER_META = {
    "uid": "saami_ang_01_maya",
    "genre": "maya",
    "genre_label": "माया (अलिफ़/बे)",
    "id": 1,
    "title": "माया प्रकरण 1: अण हूंदी बाज़ी, तुंहिंजी करे सिधि थी",
    "theme": "माया, भ्रम और अद्वैत बोध (भाग 1, श्लोक 1–15)",
    "theme_en": "Maya, Illusion and Non-Dual Awakening (Part 1, Slokas 1–15)",
    "tags": ["maya", "advaita", "avidya", "vedanta", "satguru", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 1–5 (PDF pp. 16–20), Maya (Alif) #1–15",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (माया प्रकरण, श्लोक 1–15)\n"
        "1. **अण हूंदी बाज़ी (अविद्यमान का खेल)**: सामी अपने ग्रंथ का आरंभ ही अद्वैत वेदांत के मूल सूत्र से करते हैं—जो वास्तव में नहीं है, वही कल्पना के दाग़ से सच्चा जान पड़ता है। जीव स्वयं ही पर्दा डालकर अपनी ही मोताजी में रेंगता है।\n"
        "2. **शास्त्रीय वेदांत दृष्टांत**: श्लोक 2, 8 और 9 में रस्सी में साँप, सीप में चाँदी और मृगतृष्णा के जल जैसे क्लासिक अद्वैत दृष्टांत अत्यंत सहज सिंधी मुहावरों में आए हैं।\n"
        "3. **ताने-बाने और निद्रा का रूपक**: श्लोक 3–7 में माया को ऐसी निद्रा और बिना सूत के ताने-बाने जैसा बताया गया है, जहाँ सतगुरु के जगाते ही जीव स्वप्न के करोड़ों जन्मों से मुक्त होकर अपने निज स्वरूप में जुड़ जाता है।\n"
        "4. **सतगुरु और गुरमुख की अचलता**: श्लोक 10–15 में स्पष्ट किया गया है कि माया अत्यंत प्रबल है—साधक, योगी, जती और कामजित भी इसकी चपेट में आ जाते हैं—केवल सतगुरु के ज्ञान और साक्षी भाव से ही मुक्ति संभव है।"
    ),
}

# Line-by-line translations indexed by sloka_num (1..15) for verified_slokas_raw.json Maya slokas.
MAYA_LINE_TRANSLATIONS = {
    1: {
        "hi": [
            "जो वास्तव में अस्तित्व में नहीं, वह खेल तेरे कारण ही सिद्ध (सच्चा-सा) हो गया,",
            "ओ सामी! कल्पना के कलंक (दोष) से तूने इसे सजाया है,",
            "स्वयं अपने हाथों से तू लाचारी की विनती निकालता फिरता है,",
            "तू अपने ही ऊपर पर्दा डालकर रेंगते हुए भी राज़ी हो जाता है।",
        ],
        "en": [
            "An un-existent play has been rendered real by your own doing,",
            "O Saami, with the blemish of imagination you have fashioned it,",
            "By yourself you draw forth cries of helpless pleading,",
            "And crawling low, you stay content, throwing a veil over your own Self.",
        ],
    },
    2: {
        "hi": [
            "ओ सामी! तू माया के मोह से इतना प्रेम क्यों रखता है?",
            "यह सब अज्ञान का ही रचा हुआ है, अस्तित्वहीन रहस्यमय जाल है,",
            "जैसे रस्सी में साँप और सीप में (चाँदी-सा) संसार दिखता है,",
            "मृगतृष्णा के मिथ्या जल में तू अपनी आत्मा को यूँ व्याकुल मत कर।",
        ],
        "en": [
            "Why do you harbor love, O Saami, for the snare of Maya?",
            "All of it belongs to ignorance—a phantom mystery without real being,",
            "Like a snake imagined in a rope, or the world like silver in a shell,",
            "Do not distress your soul chasing the waters of a desert mirage.",
        ],
    },
    3: {
        "hi": [
            "माया ने भटकाकर जीव को भ्रम में डाल दिया है,",
            "अस्तित्वहीन दरिया में वह नित्य डुबकियाँ खाता रहता है,",
            "मिट्टी की झोपड़ी (देहाभिमान) में मुँह ढककर सामी को कुछ भी नहीं सूझता,",
            "जब सतगुरु जगाते हैं, तभी जागकर वह अपने निज स्वरूप से जुड़ता है।",
        ],
        "en": [
            "Maya has misled the soul and cast it into delusion,",
            "In a river that does not exist, it keeps plunging day after day,",
            "Face buried inside a narrow earthen shell, Saami sees nothing at all,",
            "Only when the true Guru awakens it does it wake and unite with the Self.",
        ],
    },
    4: {
        "hi": [
            "माया ने भटकाकर जीव को भ्रम में डाल दिया है,",
            "वह अपने ही भीतर अपने आप को खो बैठा है,",
            "स्वप्न में सामी कहते हैं कि वह करोड़ों जन्म धारण कर लेता है,",
            "पर जब अज्ञान का पर्दा उतारकर जागता है, तब उसे कुछ भी (संसार) नहीं दिखता।",
        ],
        "en": [
            "Maya has misled the soul and cast it into delusion,",
            "Within itself it sits losing its very own Self,",
            "In a dream, says Saami, it passes through millions of births,",
            "Yet stripping off the veil of ignorance, it wakes and sees none of it.",
        ],
    },
    5: {
        "hi": [
            "माया ने भटकाकर जीव को भ्रम में डाल दिया है,",
            "वह अपने ही भीतर अपने असली स्वरूप को गँवा बैठा है,",
            "अस्तित्वहीन दरिया में वह निरंतर गोते खाता रहता है,",
            "अज्ञानी घेरे में मुँह छिपाए सामी को कुछ भी दिखाई नहीं देता।",
        ],
        "en": [
            "Maya has misled the soul and cast it into delusion,",
            "Seated within itself, it forfeits its own true Self,",
            "In a non-existent ocean it keeps swallowing wave after wave,",
            "Face buried in the earthen hut, Saami beholds nothing beyond.",
        ],
    },
    6: {
        "hi": [
            "माया ने भटकाकर जीवों को भ्रम में डाल दिया है,",
            "देहाभिमान की झोपड़ी में मुँह ढाँपकर सामी को कोई (सत्य) नहीं दिखता,",
            "जिसको सतगुरु अज्ञान की नींद से जगा देते हैं,",
            "वही स्थिर होकर निर्वाण की विजय-दुंदुभी (नगाड़ा) बजाता है।",
        ],
        "en": [
            "Maya has misled souls and thrown them into illusion,",
            "Face hidden in the earthen shell, Saami sees no one at all,",
            "The one whom the true Guru rouses from the sleep of ignorance,",
            "Takes a steadfast seat and sounds the victory drum of liberation.",
        ],
    },
    7: {
        "hi": [
            "माया ने भटकाकर जगत के समस्त जीवों को भरमा दिया है,",
            "अनेक रूप रचती है, पर असल में बिना ताने-बाने के कोई वस्त्र नहीं,",
            "बुद्धि के सामने खाली सूत के ताने-बाने (और मिथ्या सुख) को बढ़ाकर,",
            "अज्ञानी आवरण में मुँह ढककर सामी को कुछ भी सत्य नहीं दिखेगा।",
        ],
        "en": [
            "Maya has deluded all living beings across the world,",
            "Fashioning countless forms, though without a real thread nothing exists,",
            "Spinning out warp and weft of empty comfort before the mind,",
            "With face tucked inside the hut of ego, nothing true will be seen.",
        ],
    },
    8: {
        "hi": [
            "माया ने जीव को गढ़कर (बँधकर) सामी भटका दिया है,",
            "रस्सी में साँप देखकर उसने घबराहट व दौड़-धूप से डरा दिया,",
            "दुखों की चिंता और हिसाब-किताब में वह संशय में पड़ गया,",
            "जब सतगुरु ने समझाया, तब समझकर वह अपने भीतर ही सुलझ गया।",
        ],
        "en": [
            "Maya has misled the soul, binding it with fancied ties,",
            "Seeing a snake in a rope, panic terrified it into flight,",
            "Through anxious reckoning of sorrow it fell into doubt,",
            "When the true Guru explained, it understood and grew untangled within.",
        ],
    },
    9: {
        "hi": [
            "माया ने सामी जीव को उसके निज स्वरूप से भुला दिया,",
            "स्वयं को सहमा-दीन मानकर वह संशय में पड़ गया,",
            "जैसे कोई माँ नींद में (स्वप्न देखकर) अपना बालक खो बैठी हो,",
            "पर जागकर जब चेती, तब उसकी कल्पना का दुःख वहीं कट गया।",
        ],
        "en": [
            "Maya made the soul forget its own true nature, O Saami,",
            "Believing itself cowed and small, it sank into doubt,",
            "Like a mother dreaming in sleep that she had lost her child,",
            "Upon waking to awareness, that imagined grief was cut away at once.",
        ],
    },
    10: {
        "hi": [
            "माया अत्यंत प्रबल है; इसे जीव अपने बल से जीत नहीं सकता,",
            "जिसने इस जगत में अस्तित्वहीन भय और अशांति फैला दी है,",
            "उठते-बैठते और नींद में भी, सामी, वह अपना छल नहीं छोड़ती,",
            "कोई गुरमुख ही अडिग रहता है, जिसने जागकर स्वयं को पहचान लिया हो।",
        ],
        "en": [
            "Maya is fiercely powerful; no soul easily conquers her alone,",
            "In this world she has sown groundless fear and turmoil,",
            "Rising, sitting, even sleeping, O Saami, she never drops her wile,",
            "Only a rare Guru-centered seeker stands unshaken, waking to the Self.",
        ],
    },
    11: {
        "hi": [
            "प्रियतम प्रभु की यह माया बड़ी प्रबल और छलमयी है,",
            "जिसने जगत में भाँति-भाँति के विकार और अशांति डाल दी है,",
            "सामी कहते हैं कि सबको एक अस्तित्वहीन नशा-सा चढ़ा है,",
            "अपने आप को छोड़कर ही जीव ने अपनी पहचान मान रखी है।",
        ],
        "en": [
            "Mighty and full of wiles is the Maya of the Beloved Lord,",
            "She has cast manifold moods of unrest across the world,",
            "Says Saami, an un-existent intoxication has mounted over all,",
            "Making each one claim a guise far apart from the true Self.",
        ],
    },
    12: {
        "hi": [
            "प्रियतम प्रभु की माया बड़ी छलपूर्ण और बलवती है,",
            "जिसने अस्तित्वहीन जग रचकर नाना प्रकार के उपद्रव खड़े किए हैं,",
            "सामी कहते हैं कि सभी पर अज्ञान का नशा चढ़ा हुआ है,",
            "कोई विरला ही जन अडिग रहता है, जो गुरु-ज्ञान के संग टिका हो।",
        ],
        "en": [
            "Formidable and deceptive is the Maya of the Beloved Lord,",
            "Conjuring unreal forms, she has stirred manifold unrest,",
            "Says Saami, the spell of ignorance has seized everyone,",
            "Only a rare soul stays unshaken, abiding in the Guru's wisdom.",
        ],
    },
    13: {
        "hi": [
            "माया अत्यंत प्रबल है; इसे कोई अपने बल से पार नहीं कर सकता,",
            "जिसने सदा साधकों, योगियों, ब्रह्मचारियों और कामजित तपस्वियों को भी भुला दिया,",
            "अपने वास्तविक स्वरूप को छोड़कर इस काल्पनिक काया को अपना मान बैठी,",
            "सामी कहते हैं—जिन्हें सतगुरु ने छुड़ाया, वे ही दुख से मुक्त हुए।",
        ],
        "en": [
            "Maya is fiercely strong; no one can cross over by sheer force,",
            "She has ever led astray seekers, yogis, celibates, and conquerors of desire,",
            "Making them take an imagined body for reality beyond the Self,",
            "Only those freed by the true Guru escape sorrow, says Saami.",
        ],
    },
    14: {
        "hi": [
            "प्रियतम प्रभु की माया को अत्यंत प्रबल समझो,",
            "ओ सामी! जिसने हर एक को अपने निज स्वरूप से भुला दिया है,",
            "जो साक्षी (चेतन द्रष्टा) सबके संग रहता है, वह किसी को दिखता नहीं।",
        ],
        "en": [
            "Know well how mighty is the Maya of the Beloved Lord,",
            "O Saami, she has made every being forget its true Self,",
            "Though the silent Witness abides with all, no eye beholds It.",
        ],
    },
    15: {
        "hi": [
            "प्रियतम प्रभु की माया बड़ी छलपूर्ण और प्रबल है,",
            "न देखी, न सुनी—ऐसी विचित्र धाराएँ वह बहा देती है,",
            "भ्रम का जाल बिछाकर भले-भले साधकों को भटका देती है,",
            "अपनी चतुर चालों के आगे किसी की कोई युक्ति नहीं चलती।",
        ],
        "en": [
            "Wily and overpowering is the Maya of the Beloved Lord,",
            "Unseen, unheard currents she sweeps swiftly across the world,",
            "Casting the net of illusion, she leads even the noble astray,",
            "Against her schemes, no device of anyone can prevail.",
        ],
    },
}

# Visasi (Alif) #25-30 — visually proofed from san_0570.pdf pp. 200-201 (book pp. 185-186).
# Pure NFC Devanagari + Roman + newly authored Hindi/English line translations.
VISASI_CHAPTER_META = {
    "uid": "saami_ang_02_visasi",
    "genre": "visasi",
    "genre_label": "विसासी (अलिफ़/बे)",
    "id": 2,
    "title": "विसासी प्रकरण 1: विसासीअ वरतु, सामी रखियो सच जो",
    "theme": "अविचल विश्वास, आत्म-ज्ञान और समर्पण (भाग 1, श्लोक 25–30)",
    "theme_en": "Steadfast Faith, Self-Knowledge and Trust (Part 1, Slokas 25–30)",
    "tags": ["visasi", "faith", "satguru", "advaita", "surrender", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 185–186 (PDF pp. 200–201), Visasi (Alif) #25–30",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (विसासी प्रकरण, श्लोक 25–30)\n"
        "1. **विसास (सच्चा विश्वास) का व्रत**: श्लोक 25 में सामी बताते हैं कि सच्चा विश्वासी सत्य का व्रत धारण करता है और अपने चित्त को नारायण के चरण-कमलों से एक पल भी अलग नहीं होने देता।\n"
        "2. **अंतर्दृष्टि और निर्वाण**: श्लोक 26–27 में वे दिखाते हैं कि सतगुरु के आत्मज्ञान से विश्वासी को सर्वत्र प्रियतम विद्यमान दिखता है; वह मन को मारकर समता में स्थित रहता है।\n"
        "3. **आंतरिक अनुभव की अनुभूति**: श्लोक 28–30 में जड़ी-बूटी/औषधि, मोहन की मुरली और विश्वास (तवक्कुल) के बेड़े के सुंदर रूपक आते हैं—संसार के कच्चे सहारों पर टिके लोग डूब जाते हैं, पर विश्वास और सहज से साधक प्रियतम को पा लेता है।"
    ),
}

VISASI_SLOKAS = [
    {
        "sloka_num": 25,
        "book_page": 185,
        "pdf_page": 200,
        "variants_note": "san_0570 fn*: Giya & Gr read line 2 as 'parchi disi prem san narain khe nitu'",
        "lines_dev": [
            "विसासीअ वरतु, सामी रखियो सच जो,",
            "ॾिसी पिद भरम री, नाराइण खे नितु,",
            "चरण कंवल खों चितु, पासे करे न हिकु पलु।",
        ],
        "lines_roman": [
            "visāsīa varatu, sāmī rakhiyo saca jo,",
            "ɗisī pida bharama rī, nārāiṇa khe nitu,",
            "caraṇa kaṁvala khoṁ citu, pāse kare na hiku palu.",
        ],
        "hi": [
            "विश्वासी साधक ने, ओ सामी, सत्य का व्रत धारण किया है,",
            "भ्रम से रहित पद को देखते हुए, वह नित्य नारायण का ध्यान करता है,",
            "और उनके चरण-कमलों से अपने चित्त को एक पल भी दूर नहीं करता।",
        ],
        "en": [
            "The faithful seeker, O Saami, keeps the vow of Truth,",
            "Beholding the state free from delusion, remembering Narayana continually,",
            "Not for a single instant turning the mind away from His lotus feet.",
        ],
    },
    {
        "sloka_num": 26,
        "book_page": 185,
        "pdf_page": 200,
        "variants_note": "san_0570 p.185 fn.1 glosses 'vidamanu' as present/ever-near; line 2 token provisionally read 'anita'",
        "lines_dev": [
            "विसासी विद्यमानु, सुठो ॾिसे सुप्रिनि,",
            "जंहिंखे ॾिनो सतिगुरूअ, अनित आतम गियानु,",
            "सामी चई सुपिधी जो, ॼाणी सभु जहानु,",
            "पाए पदु निरबाणु, मुशकी खुश्की कीनकी।",
        ],
        "lines_roman": [
            "visāsī vidyamānu, suṭho ɗise suprini,",
            "jaṁhiṁkhe ɗino satigurūa, anita ātama giyānu,",
            "sāmī caī supidhī jo, ʄāṇī sabhu jahānu,",
            "pāe padu nirbāṇu, muśakī khuśakī kīnakī.",
        ],
        "hi": [
            "विश्वासी साधक प्रियतम को सर्वत्र विद्यमान और भली-भाँति प्रत्यक्ष देखता है,",
            "जिसे सतगुरु ने अनंत (अविनाशी) आत्मज्ञान प्रदान किया है,",
            "सामी कहते हैं कि वह संपूर्ण जगत को स्वप्नवत् जानकर,",
            "निर्वाण पद प्राप्त करता है और उसकी कोई भी साधना सूखी या निष्फल नहीं जाती।",
        ],
        "en": [
            "The faithful seeker beholds the Beloved ever-present and clear,",
            "To whom the true Guru has granted infinite Self-knowledge,",
            "Says Saami, knowing the entire world to be like a dream,",
            "They attain nirvana, and no part of their longing goes barren.",
        ],
    },
    {
        "sloka_num": 27,
        "book_page": 185,
        "pdf_page": 200,
        "variants_note": "san_0570 p.185 clean witness text",
        "lines_dev": [
            "विसासी वेरी, ॼाणे कोन जगत में,",
            "खाधी जंहिं गुर गियानि सां, क़ुरनी खों फ़ेरी,",
            "मारी कियाईं मन खे, प्रेम जी ढेरी,",
            "मेटे मेण मेही, सामी वीठो सम ते।",
        ],
        "lines_roman": [
            "visāsī verī, ʄāṇe kona jagata meṁ,",
            "khādhī jaṁhiṁ gura giyāni sāṁ, quranī khoṁ pherī,",
            "mārī kiyāīṁ mana khe, prema jī ḍherī,",
            "meṭe meṇa mehī, sāmī vīṭho sama te.",
        ],
        "hi": [
            "विश्वासी साधक इस जगत में किसी को भी शत्रु नहीं समझता,",
            "जिसने गुरु-ज्ञान के साथ संपूर्ण भटकाव से मुँह फेर लिया है,",
            "उसने प्रेम की अखंड धारा से अपने मन (अहंकार) को जीत लिया है,",
            "और सारे दोष व भेद मिटाकर, सामी, समभाव पर आसन जमा लिया है।",
        ],
        "en": [
            "The faithful seeker knows no enemy anywhere in the world,",
            "Having turned back from wandering through the Guru's wisdom,",
            "Conquering the restless mind with an abundance of love,",
            "Erasing faults and grievances, Saami sits poised in equanimity.",
        ],
    },
    {
        "sloka_num": 28,
        "book_page": 186,
        "pdf_page": 201,
        "variants_note": "san_0570 p.186 clean witness text; line 3 'anita' cross-checked with #26",
        "lines_dev": [
            "बूटियूं ऐं पना, विसासिनि विरही रखिया,",
            "समझाऊं सामी चई, सारी ऐं कुना,",
            "चढ़िया अनित अप ते, पली पंज रना,",
            "विधा जन पसाह, अॻियों आतम राम जी।",
        ],
        "lines_roman": [
            "būṭiyūṁ aiṁ panā, visāsini virahī rakhiyā,",
            "samajhāūṁ sāmī caī, sārī aiṁ kunā,",
            "caṛhiyā anita apa te, palī paṁja ranā,",
            "vidhā jana pasāha, aɠiyoṁ ātama rāma jī.",
        ],
        "hi": [
            "औषधीय जड़ी-बूटियाँ और पत्ते (अर्थात् संयम के साधन) विश्वासियों ने संभाल कर रखे,",
            "सामी कहते हैं कि वे सार-तत्त्व और गूढ़ भेद भली-भाँति समझते हैं,",
            "पाँचों विषयों (रसना आदि) को वश में कर वे अनंत पद पर चढ़ गए,",
            "और आत्मा-राम के सम्मुख अपने समस्त अहंकार का त्याग कर दिया।",
        ],
        "en": [
            "Herbs and healing leaves of restraint the faithful kept close,",
            "Understanding, says Saami, both the essence and subtle vow,",
            "Taming the five senses, they rose to the boundless state,",
            "Casting off their adornments before the indwelling Self, Rama.",
        ],
    },
    {
        "sloka_num": 29,
        "book_page": 186,
        "pdf_page": 201,
        "variants_note": "san_0570 fn.1: 'janhin' (Ko); fn.2: 'vanga' (Gr, Giya)",
        "lines_dev": [
            "सामी जंहिं ॿुधी, मुरली मन मोहन जी,",
            "सुरति तंहिं सांईअ जी, रातियूं ॾींहं रुधी,",
            "ॻॻनी डिनु ॾधी, विजे वंगु विसाह जो।",
        ],
        "lines_roman": [
            "sāmī jaṁhiṁ ɓudhī, muralī mana mohana jī,",
            "surati taṁhiṁ sāṁīa jī, rātiyūṁ ɗīṁhaṁ rudhī,",
            "ɠaɠanī ḍinu ɗadhī, vije vaṁgu visāha jo.",
        ],
        "hi": [
            "ओ सामी! जिसने मनमोहन की दिव्य मुरली सुन ली है,",
            "उसकी सुरति रात-दिन उस एक स्वामी में ही रमी रहती है,",
            "गगन-मण्डल में अचल विश्वास का अंकुश (आसरा) बाँधकर वह स्थिर हो जाता है।",
        ],
        "en": [
            "O Saami, the one who has heard the flute of the Enchanter,",
            "Has consciousness absorbed in that Lord through night and day,",
            "And anchors steadfastly in the inner sky with the tether of faith.",
        ],
    },
    {
        "sloka_num": 30,
        "book_page": 186,
        "pdf_page": 201,
        "variants_note": "san_0570 p.186 clean witness text",
        "lines_dev": [
            "बानियुं जंहिं बधो, तवकुल तरहो तार में,",
            "सहजे सुप्रिनि खे, लोड़ी तंहिं लधो,",
            "कोसो ऐं गधो, ॿुॾंदड़ थकी पिया।",
        ],
        "lines_roman": [
            "bāniyuṁ jaṁhiṁ badho, tavakula taraho tāra meṁ,",
            "sahaje suprini khe, loṛī taṁhiṁ ladho,",
            "koso aiṁ gadho, ɓuɗaṁdaṛa thakī piyā.",
        ],
        "hi": [
            "जिसने गहरे जल में ईश्वर पर भरोसे (तवक्कुल) का बेड़ा बाँध लिया,",
            "उसने सहज ही खोजकर अपने प्रियतम को पा लिया,",
            "जबकि कच्चे व अधूरे सहारों वाले यात्री थक-हार कर डूब गए।",
        ],
        "en": [
            "Whoever lashed the raft of total trust upon the deep waters,",
            "Sought and effortlessly found the Beloved right within,",
            "While those clinging to faulty, half-bound floats grew weary and sank.",
        ],
    },
]
