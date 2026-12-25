#!/usr/bin/env python3
"""Batch 5.8e: Sika (Alif) #1-24 (san_0570.pdf pp.539-546, book pp.30-37, Part 2).

Launches Chapter 15 'sika' (UID 'saami_ang_15_sika', id=15).
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "sika"
CHAPTER_UID = "saami_ang_15_sika"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "सिक (अलिफ़/बे)",
    "id": 15,
    "title": "सिक (Sika — Spiritual Longing)",
    "theme": "प्रियतम की सच्ची तड़प, विरह की प्यास, लोक-लाज त्याग, गुरु-कृपा और अद्वैत मिलन के 89 प्रमाणित श्लोक।",
    "theme_en": "89 authenticated slokas on spiritual longing, yearning's ache, dropping social shame, Guru's grace, and non-dual union.",
    "tags": ["सिक", "विरह", "तड़प", "प्रेम", "सद्गुरु", "part-2"],
    "source_ref": "san_0570 Part 2 (book pp.30-59, PDF pp.539-568): Sika (Alif) #1-65 & Sika (Be) #1-24",
    "commentary": (
        "Complete Sika (spiritual longing) ang from san_0570 Part 2 (pp.539-568): 66 proofed Alif slokas "
        "(including dual #33a/#33b) and 23 distinct Be slokas (Be #22 noted as exact doublet of Alif #57)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_sika_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Sika (Alif)",
        "book_page": 30,
        "pdf_page": 539,
        "variants_note": "Part 2 Sika (Alif) #1 opening",
        "lines_dev": [
            "वेदन पुरातन में, चरचा हीअ चली,",
            "सुपिरियान जी सिक जी, तूं गोलाई लहु गली,",
            "सामी सा मिली, जंहिं दह दिस ॾिनो दस की।",
        ],
        "lines_roman": [
            "vedana purātana meṁ, caracā hīa calī,",
            "supiriyāna jī sika jī, tūṁ golāī lahu galī,",
            "sāmī sā milī, jaṁhiṁ daha disa ɗino dasa kī.",
        ],
        "hi": [
            "प्राचीन वेदों में यही चर्चा सदियों से चली आई है:",
            "तू अपने प्रियतम की सच्ची तड़प वाली गली खोज निकाल—",
            "सामी कहते हैं, वही गली मिल जाने पर दसों दिशाओं में प्रियतम का दर्शन हो जाता है!",
        ],
        "en": [
            "Through the ancient Vedas this single theme has passed down:",
            "Seek out and find the narrow lane of longing for the Beloved—",
            "Once that lane is found, says Saami, vision fills all ten directions!",
        ],
        "poetic_hi": (
            "पुरातन वेदों में सदा यही चर्चा आई चली,\n"
            "खोज निकाल तू प्रीतम की सच्ची सिक वाली गली;\n"
            "सामी वह राह मिले तो मिटे सारा ही भरम—\n"
            "दसों दिशाओं में दीखे उस दिलबर का दरस परम।"
        ),
        "poetic_en": (
            "The ancient Vedas carry down one steady conversation:\n"
            "Search out the narrow lane of love and aching aspiration.\n"
            "Find that street, says Saami, and the hiding game is through—\n"
            "All ten directions open out in unobstructed view."
        ),
        "explanation_hi": "'सिक जी गली'—वेदों का सार किसी भारी ग्रंथ में नहीं, बल्कि प्रियतम से मिलने की तड़प वाली छोटी सी गली खोजने में है।",
        "explanation_en": "All Vedic scholarship boils down to locating one quiet lane called sincere longing.",
    },
    {
        "uid": "saami_sika_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Sika (Alif)",
        "book_page": 30,
        "pdf_page": 539,
        "variants_note": "fn.1 ऊणा (less); fn.2 अधिक (more); app. 'बारक (को)', 'कल कल (को)'",
        "lines_dev": [
            "हज़ारन जी हिक, ॻाल्ह बुधाई सतगुरूअ,",
            "मिलिया से महबूब सां, जनकी सची सिक,",
            "कॾहीं थीनि कीनकी, ऊणा ऐं अधिक,",
            "बिया बानीउं चई बालक, भुली बिया भरम में।",
        ],
        "lines_roman": [
            "hazārana jī hika, ɠālha budhāī satagurūa,",
            "miliyā se mahabūba sāṁ, janakī sacī sika,",
            "kaɗhīṁ thīni kīnakī, ūṇā eṁ adhika,",
            "biyā bānīuṁ caī bālaka, bhulī biyā bharama meṁ.",
        ],
        "hi": [
            "हज़ारों बातों की एक ही सार-बात सतगुरु ने सुनाई:",
            "वे ही प्रियतम से मिल पाए जिनके भीतर सच्ची तड़प थी।",
            "वे कभी भी कम या अधिक के उतार-चढ़ाव में नहीं फँसते—",
            "बाक़ी सब लोग भोले बालकों की तरह तरह-तरह के भरम में ही भटक जाते हैं।",
        ],
        "en": [
            "One single truth among a thousand the true Guru told:",
            "Only those with genuine longing ever met the Beloved.",
            "They never swing between too little and too much—",
            "All others wander lost in doubt like chatter-prone children.",
        ],
        "poetic_hi": (
            "हज़ारों की इक ही बात सतगुरु ने सुनाई,\n"
            "मिले वही महबूब से जिन सच्ची सिक लगाई;\n"
            "वे कम-ज्यादा कभी न डोलें, अचल रहे सदा चित—\n"
            "बाक़ी बालक बन भटक गए भरम के भीतर नित।"
        ),
        "poetic_en": (
            "Out of a thousand lessons, one the Guru underscored:\n"
            "Only the hearts that truly ache sit down beside the Lord.\n"
            "They never wobble high or low, steady, calm, and deep—\n"
            "While others roam like puzzled kids where tangled shadows creep."
        ),
        "explanation_hi": "'ऊणा ऐं अधिक'—सच्चा प्रेम लाभ-हानि और कम-ज़्यादा की तराज़ू पर नहीं तौला जाता; वही स्थिरता देता है।",
        "explanation_en": "True longing skips the seesaw of 'too little, too much' and lands in steady poise.",
    },
    {
        "uid": "saami_sika_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Sika (Alif)",
        "book_page": 30,
        "pdf_page": 539,
        "variants_note": "3-line sloka; fn.3 खलल, ख़राबी (disturbance/flaw)",
        "lines_dev": [
            "जेको हिन वेले, अची सिक सचीअ सां,",
            "तंहिंखे ॾियां ततकाल में, मन मोहन मिले,",
            "खलल री खेले, पियो सामी चए संसार में।",
        ],
        "lines_roman": [
            "jeko hina vele, acī sika sacīa sāṁ,",
            "taṁhiṁkhe ɗiyāṁ tatakāla meṁ, mana mohana mile,",
            "khalala rī khele, piyo sāmī cae saṁsāra meṁ.",
        ],
        "hi": [
            "जो कोई इसी घड़ी सच्ची तड़प के साथ यहाँ आ जाए,",
            "उसी क्षण उसे मनमोहन प्रियतम की झलक मिल जाती है,",
            "और सामी कहते हैं, वह संसार में बिना किसी खलल या विघ्न के मुक्त होकर जीता है।",
        ],
        "en": [
            "Whoever comes at this very hour with genuine longing,",
            "Meets the heart-charming Beloved right on the spot—",
            "And plays carefree through the world, says Saami, without a single glitch.",
        ],
        "poetic_hi": (
            "जो भी आवे इसी घड़ी सच्ची सिक के संग,\n"
            "उसी पल मिल जाएँ मनमोहन, चढ़े अनोखा रंग;\n"
            "बिन खलल खेलता फिरता सामी इस संसार—\n"
            "भीतर शांति, बाहर हँसी, न कोई डर न भार।"
        ),
        "poetic_en": (
            "Whoever steps right up today with honest, burning trust,\n"
            "Receives the Charming One at once, not after ages' dust.\n"
            "Free of static and complaint, they walk the market square—\n"
            "Playing easily through life, says Saami, light as air."
        ),
        "explanation_hi": "'ततकाल में'—सच्ची तड़प को अगले जन्म तक टालना नहीं पड़ता; मिलन इसी पल संभव है।",
        "explanation_en": "Real longing refuses postponements—Saami promises meeting right here, 'tatkal,' immediately.",
    },
    {
        "uid": "saami_sika_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Sika (Alif)",
        "book_page": 31,
        "pdf_page": 540,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सहसिन रखनि सध, सामी सुपिरिन जी,",
            "पेरु न पाइनि हिकड़ो, मोहिया माया मद,",
            "हद छॾी बे-हद, को पहतो पूरो प्रीति वानु।",
        ],
        "lines_roman": [
            "sahasina rakhani sadha, sāmī supirina jī,",
            "peru na pāini hikaṛo, mohiyā māyā mada,",
            "hada chaɗī be-hada, ko pahato pūro prīti vānu.",
        ],
        "hi": [
            "हज़ारों लोग प्रियतम से मिलने की इच्छा तो मन में रखते हैं, सामी कहते हैं,",
            "पर माया के नशे में मोहित होकर उस ओर एक क़दम भी नहीं बढ़ाते।",
            "कोई एक ही पूरा प्रेमी अपनी सीमित हदों को छोड़कर असीम में पहुँच पाता है।",
        ],
        "en": [
            "Thousands cherish a wish to meet the Beloved, says Saami,",
            "Yet intoxicated by illusion, they never take a single step.",
            "Only one wholehearted lover drops all borders and reaches the Boundless.",
        ],
        "poetic_hi": (
            "हज़ारों रखते सामी मिलने की केवल चाह,\n"
            "माया के मद में पड़ पग भी न धरते राह;\n"
            "सीमा छोड़ असीम में पहुँचे कोई इक प्रीतवान—\n"
            "बाक़ी बातें ही बनाते, खाली हाथ अजान।"
        ),
        "poetic_en": (
            "A thousand brag they crave the Friend and long to touch His feet,\n"
            "Yet drunk on dazzle, never step outside their own back street.\n"
            "Only one true lover breaks the fence into the Boundless sea—\n"
            "The rest stay chatting in the porch about eternity."
        ),
        "explanation_hi": "कोरी इच्छा ('सध') और सक्रिय क़दम ('पेरु') में ज़मीन-आसमान का अंतर है।",
        "explanation_en": "Wishing costs nothing; stepping past comfort zones into the Boundless takes real love.",
    },
    {
        "uid": "saami_sika_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Sika (Alif)",
        "book_page": 31,
        "pdf_page": 540,
        "variants_note": "fn.1 मस्ती, आनंद; fn.2 वधिक (excessive/abundant)",
        "lines_dev": [
            "कंहिं विरले ॾिठो हिकु, पांहिंजी अखिन पाण खे,",
            "जंहिंखे ॾिनी सतगुरूअ, सामी सची सिक,",
            "चढ़ियो रंग महल में, माणे मौज अधिक,",
            "बिया सभ चिनि चक, ता समुझ वराए सिखणा।",
        ],
        "lines_roman": [
            "kaṁhiṁ virale ɗiṭho hiku, pāṁhiṁjī akhina pāṇa khe,",
            "jaṁhiṁkhe ɗinī satagurūa, sāmī sacī sika,",
            "caṛhiyo raṁga mahala meṁ, māṇe mauja adhika,",
            "biyā sabha cini caka, tā samujha varāe sikhaṇā.",
        ],
        "hi": [
            "किसी विरले ने ही अपनी आँखों से अपने भीतर के उस एक को देखा है,",
            "जिसे सतगुरु ने, सामी कहते हैं, सच्ची तड़प दे दी हो।",
            "वह भीतर के रंग-महल में चढ़कर अपार आनंद भोगता है—",
            "बाक़ी सब लोग बिना समझ के रूखे-सूखे, मानो कीचड़ में कीड़े से उलझे रहते हैं।",
        ],
        "en": [
            "Only a rare soul saw the One with their own eyes inside themselves—",
            "The one whom the Guru gifted, says Saami, with true longing.",
            "Climbing into the vivid inner palace, they enjoy abundant bliss,",
            "While all others grope dry and muddled, starved of real insight.",
        ],
        "poetic_hi": (
            "विरले कोइ निज आँख से देखे वह इक अनमोल,\n"
            "जिसे सतगुरु से मिल गई सच्ची सिक अमोल;\n"
            "चढ़ रंग-महल में माणता वह मौज अनगिनत—\n"
            "बाक़ी बिन समझे सूखे ही, भटकें जगत-अंत।"
        ),
        "poetic_en": (
            "One rare eye catches sight of Self right in its own clear mirror—\n"
            "The heart the Guru struck awake with longing sharp and purer.\n"
            "High in the painted palace hall they ride a boundless tide,\n"
            "While joyless crowds poke in the mud, unlit and dry inside."
        ),
        "explanation_hi": "भीतर की सच्ची तड़प रंग-महल के झरोखे खोल देती है; उसके बिना सब प्रयास सूखे ही रह जाते हैं।",
        "explanation_en": "True longing unlocks the inner palace; without it, even spiritual chores stay dry.",
    },
    {
        "uid": "saami_sika_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Sika (Alif)",
        "book_page": 31,
        "pdf_page": 540,
        "variants_note": "3-line sloka; app. 'करोड़न (को)'",
        "lines_dev": [
            "दरसन जो पियासी, कोड़न में को हिकड़ो,",
            "सामी कते जंहिं सिक सां, जीअंदे जम फासी,",
            "अलखु अबिनासी, ॾिसी नितु निरबाणु थिए।",
        ],
        "lines_roman": [
            "darasana jo piyāsī, koṛana meṁ ko hikaṛo,",
            "sāmī kate jaṁhiṁ sika sāṁ, jīaṁde jama phāsī,",
            "alakhu abināśī, ɗisī nitu nirabāṇu thie.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही सच्चे दर्शन का प्यासा होता है,",
            "जो, सामी कहते हैं, अपनी तड़प से जीते-जी ही यम का फंदा काट देता है;",
            "और उस अलख, अविनाशी को नित्य देखकर सदा मुक्त (निर्वाण) बना रहता है।",
        ],
        "en": [
            "Scarcely one in millions genuinely thirsts for vision;",
            "Through such longing, says Saami, they snap Death's noose while still alive—",
            "Beholding the Unseen, Undying One daily, living forever free.",
        ],
        "poetic_hi": (
            "करोड़ों में इक विरला ही दरस का प्यासा होय,\n"
            "सिक से जीते-जी काट दे यम की फाँसी सोय;\n"
            "अलख और अविनाशी को सामी निहारत नित—\n"
            "निरबान हुआ यहीं पे, डोलता नहीं चित।"
        ),
        "poetic_en": (
            "One thirster among millions craves real sight without pretense,\n"
            "Snapping Yama's noose alive through longing's fierce defense.\n"
            "Daily they see the Undying Light, says Saami, calm and bright—\n"
            "Already stepping free right here past shadow into light."
        ),
        "explanation_hi": "'जीअंदे जम फासी'—मृत्यु के बाद मुक्ति की प्रतीक्षा नहीं, सच्ची प्यास अभी से यमपाश काट देती है।",
        "explanation_en": "No waiting for the funeral to meet freedom—thirst for Truth cuts the noose while breathing.",
    },
    {
        "uid": "saami_sika_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Sika (Alif)",
        "book_page": 32,
        "pdf_page": 541,
        "variants_note": "Part 2 Sika (Alif) #7",
        "lines_dev": [
            "प्रीति बिना प्रीतम, कंहिं पातो कीनकी,",
            "समुझी ॾिसु सामी चए, तूं रखी मन मरमु,",
            "कठी पेरु पिरिन ॾे, लाही गोंदर गमु,",
            "जे को अथेई कमु, त पसं मंझि पिरिन जी।",
        ],
        "lines_roman": [
            "prīti binā prītama, kaṁhiṁ pāto kīnakī,",
            "samujhī ɗisu sāmī cae, tūṁ rakhī mana maramu,",
            "kaṭhī peru pirina ɗe, lāhī goṁdara gamu,",
            "je ko atheī kamu, ta pasaṁ maṁjhi pirina jī.",
        ],
        "hi": [
            "प्रीति के बिना किसी ने कभी प्रियतम को नहीं पाया।",
            "सामी कहते हैं, मन का यह मर्म भली-भाँति समझकर देख:",
            "सारे शोक और चिंताएँ उतार फेंककर अपने क़दम प्रियतम की ओर बढ़ा—",
            "यदि तेरा कोई सच्चा काम है तो वह प्रियतम के भीतर ही निहारना है।",
        ],
        "en": [
            "Nobody ever won the Beloved without love.",
            "Look with understanding, says Saami, holding this secret deep inside:",
            "Drop grief and gloomy fretfulness and step straight toward the Friend—",
            "If you have any real errand at all, it is to behold within the Beloved.",
        ],
        "poetic_hi": (
            "प्रीति बिना प्रीतम किसी ने न पाया आज,\n"
            "सामी समझ ले ध्यान से इस मन का गहरा राज़;\n"
            "शोक-चिंता उतार के धर पग प्रीतम की ओर—\n"
            "असली काम तेरा यही, देख उसी में भोर।"
        ),
        "poetic_en": (
            "Without affection nobody has ever met the Friend,\n"
            "Keep this sharp riddle close inside and watch it slowly mend.\n"
            "Drop gloomy fret and march your foot directly toward the hall—\n"
            "Your only genuine business is to see the One in all."
        ),
        "explanation_hi": "'लाही गोंदर गमु'—चिंता की भारी गठरी उतारकर केवल प्रियतम की ओर एक क़दम बढ़ाओ।",
        "explanation_en": "Drop the luggage of gloom first; one clean step toward love beats a hundred anxious plans.",
    },
    {
        "uid": "saami_sika_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Sika (Alif)",
        "book_page": 32,
        "pdf_page": 541,
        "variants_note": "3-line sloka; churned buttermilk & butter metaphor",
        "lines_dev": [
            "बिना सिक सज्जणु, कंहिं पातो कीनकी,",
            "निकरे कीअं दहीअ री, मंझूं खीर मखणु,",
            "फलु वराए वणु, सामी सजो सिखणो।",
        ],
        "lines_roman": [
            "binā sika sajjaṇu, kaṁhiṁ pāto kīnakī,",
            "nikare kīaṁ dahīa rī, maṁjhūṁ khīra makhaṇu,",
            "phalu varāe vaṇu, sāmī sajo sikhaṇo.",
        ],
        "hi": [
            "सच्ची तड़प के बिना किसी ने भी सज्जन-प्रियतम को नहीं पाया;",
            "भला दही जमाए और मथे बिना दूध में से मक्खन कैसे निकल सकता है?",
            "सामी कहते हैं, फल के बिना हरा वृक्ष भी अधूरा और सूना है।",
        ],
        "en": [
            "Without longing no one ever reached the Beloved;",
            "How could butter rise from milk without starter curds?",
            "Even a lush tree without fruit, says Saami, stays utterly barren.",
        ],
        "poetic_hi": (
            "बिन सिक साजन कभी किसी ने पाया नाहीं,\n"
            "दही बिना कैसे निकले दूध में से माखन भला?\n"
            "फल बिन जैसे सूना लगे पूरा ही बाग-वन—\n"
            "सिक बिन सामी सूखा है सारा जीवन-मन।"
        ),
        "poetic_en": (
            "Nobody wins the Friend without that sharp and tender ache,\n"
            "Can butter rise from uncurdled milk by staring at the lake?\n"
            "A tall green tree with zero fruit leaves travelers unfed—\n"
            "So life without real longing leaves the deepest hunger dead."
        ),
        "explanation_hi": "दूध से मक्खन और वृक्ष से फल—दो लोक-उपमाओं से सामी बताते हैं कि तड़प ही साधना का जामन है।",
        "explanation_en": "Longing is the curd-starter that turns plain milk into rich butter, and blossoms into fruit.",
    },
    {
        "uid": "saami_sika_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Sika (Alif)",
        "book_page": 32,
        "pdf_page": 541,
        "variants_note": "fn.1 पियास, तरप (thirst/longing)",
        "lines_dev": [
            "सज्जणु वराए सिक, कंहिं पातो कीनकी,",
            "समुझी ॾिसु सामी चए, हिनड़ी रखी हिक,",
            "त मिटे विचे मन मूं, कोट जनम जी चिक,",
            "नाहक चित में चक, भुली मन जी भाउ तूं।",
        ],
        "lines_roman": [
            "sajjaṇu varāe sika, kaṁhiṁ pāto kīnakī,",
            "samujhī ɗisu sāmī cae, hinaṛī rakhī hika,",
            "ta miṭe vice mana mūṁ, koṭa janama jī cika,",
            "nāhaka cita meṁ caka, bhulī mana jī bhāu tūṁ.",
        ],
        "hi": [
            "तड़प के बिना किसी ने भी प्रियतम को कभी नहीं पाया।",
            "सामी कहते हैं, इस हृदय में एक ही प्यास रखकर समझ से देख—",
            "तभी तेरे मन के भीतर से करोड़ों जन्मों की कीचड़ धुल जाएगी;",
            "वरना तू व्यर्थ ही चित्त में उलझी रहकर अपने सच्चे भाव को भूलती रहेगी।",
        ],
        "en": [
            "Nobody ever met the Friend without yearning.",
            "Keep one steady longing inside this heart and look clearly, says Saami—",
            "Then the mud of millions of births washes clean out of the mind;",
            "Otherwise, caught in needless mental tangles, you forget your truest aim.",
        ],
        "poetic_hi": (
            "बिन सिक साजन कभी किसी को मिला नाहीं,\n"
            "एक ही लगन हृदय रख समझे तू सामी;\n"
            "तभी धुलेंगी कोटि जनम के मन की सब कीच—\n"
            "वरना नाहक भरम में भटके बीच ही बीच।"
        ),
        "poetic_en": (
            "No one greets the Friend unless real longing lights the way,\n"
            "Hold one clear ache inside the breast, watch confusion fray.\n"
            "The silt of countless births scrubs clean before that quiet tide—\n"
            "Else needless tangles steal the heart and leave you blank inside."
        ),
        "explanation_hi": "'कोट जनम जी चिक'—करोड़ों जन्मों की जमा कीचड़ को केवल एकनिष्ठ प्यास की धार ही धो सकती है।",
        "explanation_en": "One clean stream of steady longing rinses mud accumulated across lifetimes.",
    },
    {
        "uid": "saami_sika_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Sika (Alif)",
        "book_page": 33,
        "pdf_page": 542,
        "variants_note": "Part 2 Sika (Alif) #10",
        "lines_dev": [
            "सिक वराए सुध, थिये न पूरण पद जी,",
            "ईअं चवनि था अनीथ, केवल किरपा निध,",
            "जंहिंखे ॾिनी सतगुरूअ, सामी बेहद बुध,",
            "मेटे वादि विवोध, स्थित थिया आकाश जां।",
        ],
        "lines_roman": [
            "sika varāe sudha, thiye na pūraṇa pada jī,",
            "īaṁ cavani thā anītha, kevala kirapā nidha,",
            "jaṁhiṁkhe ɗinī satagurūa, sāmī behada budha,",
            "meṭe vādi vivodha, sthita thiyā ākāśa jāṁ.",
        ],
        "hi": [
            "तड़प के बिना पूर्ण आत्म-पद की सुध-बुध नहीं आती—",
            "कृपा-निधान अद्वैत संत ऐसा ही कहते हैं।",
            "जिसे सतगुरु ने, सामी कहते हैं, असीम प्रज्ञा प्रदान की,",
            "वह सारे वाद-विवाद मिटाकर आकाश की भाँति अचल-स्थित हो गया।",
        ],
        "en": [
            "Without longing, awareness of the complete state never dawns—",
            "So declare the boundless saints, oceans of pure grace.",
            "Whom the true Guru granted limitless wisdom, says Saami,",
            "Erased all quibbling and stood still as the open sky.",
        ],
        "poetic_hi": (
            "बिन सिक कभी सुध न होवे पूरण पद की पास,\n"
            "कहते यही कृपा-निधान अनीथ संत प्रकास;\n"
            "जिन्हें सतगुरु ने सामी दी बेहद वाली बुध—\n"
            "मिटे वाद-विवाद सब, आकाश ज्यों रहे शुद्ध।"
        ),
        "poetic_en": (
            "Without sincere desire, the Whole stays muffled out of ear,\n"
            "So boundless saints—true treasure-chests of grace—keep saying clear.\n"
            "Whom Guru gifted endless wit, says Saami, drops debate—\n"
            "And stands unshaken as the sky inside the peaceful state."
        ),
        "explanation_hi": "जब असीम समझ मिल जाए तो शास्त्रों की नोकझोंक ('वादि विवोध') शांत होकर आकाश जैसी स्थिरता देती है।",
        "explanation_en": "Infinite understanding silences petty arguments and stabilizes the mind like sky.",
    },
    {
        "uid": "saami_sika_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Sika (Alif)",
        "book_page": 33,
        "pdf_page": 542,
        "variants_note": "fn.1 महरबान; fn.2 ॼाणी; fn.3 नेस्ती (dissolution/non-being)",
        "lines_dev": [
            "बिना सिक समाअ, थिये न पूरण पद जो,",
            "ईअं चवनि था अनीथ, जन खे आयो साअ,",
            "जागी कियाऊं जगत जो, आशनाई आबाअ,",
            "ॼाणी दिलबर दाअ, पासी थीनि न बीअ खों।",
        ],
        "lines_roman": [
            "binā sika samāa, thiye na pūraṇa pada jo,",
            "īaṁ cavani thā anītha, jana khe āyo sāa,",
            "jāgī kiyāūṁ jagata jo, āśanāī ābāa,",
            "ñāṇī dilabara dāa, pāsī thīni na bīa khoṁ.",
        ],
        "hi": [
            "तड़प के बिना पूर्ण पद में समाना संभव नहीं—",
            "ऐसा वे असीम संत कहते हैं जिन्हें ईश्वर का कृपा-आनंद मिल चुका है।",
            "जागकर उन्होंने संसार की झूठी पहचान को शून्य (नेस्ती) कर दिया,",
            "और दिलबर के सच्चे रहस्य को जानकर फिर किसी दूसरे की ओर नहीं मुड़े।",
        ],
        "en": [
            "Without longing there is no merging into the Full state—",
            "So speak the boundless saints upon whom gracious breath has fallen.",
            "Awake, they reduced worldly familiarity to sheer emptiness—",
            "Knowing the Beloved's secret move, they never swerve aside.",
        ],
        "poetic_hi": (
            "बिन सिक समाना ना होवे पूरण पद के पास,\n"
            "कहें अनीथ संत जिन्हें मिली कृपा-उजास;\n"
            "जाग के जग की पहचान कर दी सारी शून्य—\n"
            "दिलबर का दाँव जान सामी न भटके पुण्य।"
        ),
        "poetic_en": (
            "No soul melts into Wholeness till real longing opens space,\n"
            "So testify the boundless ones touched by refreshing grace.\n"
            "Awake, they saw the world's loud network vanish into air—\n"
            "Once tuned to the Beloved's art, they wander nowhere."
        ),
        "explanation_hi": "'नेस्ती' (शून्य) और 'दिलबर दाअ'—बाहर की झूठी जान-पहचान विलीन होती है तो भीतर के स्वामी की कला समझ आती है।",
        "explanation_en": "Dropping noisy worldly networking leaves clarity for the Beloved's subtle touch.",
    },
    {
        "uid": "saami_sika_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Sika (Alif)",
        "book_page": 33,
        "pdf_page": 542,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सज्जणु रंगीलो, अची मिलियो सिक सां,",
            "सामी सभु भुली वियो, कुटंबु कबीलो,",
            "इहड़ो थियो हीलो, तां भी सुझे कीन सज्जण री।",
        ],
        "lines_roman": [
            "sajjaṇu raṁgīlo, acī miliyo sika sāṁ,",
            "sāmī sabhu bhulī viyo, kuṭaṁbu kabīlo,",
            "ihaṛo thiyo hīlo, tāṁ bhī sujhe kīna sajjaṇa rī.",
        ],
        "hi": [
            "वह रंगीला प्रियतम जब तड़प के साथ आकर मुझसे मिल गया,",
            "तब सामी कहते हैं, मैं अपना सारा कुटंब और कबीला भूल गया।",
            "ऐसा अद्भुत संयोग हुआ कि अब प्रियतम के सिवा कुछ और दिखाई ही नहीं देता!",
        ],
        "en": [
            "When that vibrant Beloved stepped forward with longing to meet me,",
            "I forgot my entire family and clan, says Saami.",
            "Such a wondrous turn unfolded that nothing appears save the Beloved!",
        ],
        "poetic_hi": (
            "रंगीला साजन आ मिला जब सच्ची सिक के संग,\n"
            "भूल गया सामी सारा कुटंब-कबीला दंग;\n"
            "ऐसा अनोखा खेल हुआ नैनों में मेरे आज—\n"
            "साजन बिन अब कुछ न सूझे, छूटा जग का साज।"
        ),
        "poetic_en": (
            "When the bright Beloved came smiling through love's open gate,\n"
            "I forgot the tribe, the lineage, the surname, and the date.\n"
            "A dazzling shift rewired sight across this quiet room—\n"
            "Nothing shows up now except the Friend in radiant bloom."
        ),
        "explanation_hi": "'सज्जणु रंगीलो'—मिलन की एक झलक के सामने सामाजिक पहचान और कुटंब-कबीले के दायरे हल्के पड़ जाते हैं।",
        "explanation_en": "One vibrant encounter makes family pride and tribal labels fade completely into backdrop.",
    },
    {
        "uid": "saami_sika_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Sika (Alif)",
        "book_page": 34,
        "pdf_page": 543,
        "variants_note": "Part 2 Sika (Alif) #13",
        "lines_dev": [
            "मूरख मन जी भाउ, कोह करें थो कलिपना,",
            "कंहिं पदु पातो कीनकी, सचीअ सिक सिवाए,",
            "समुझी तूं सामी चए, अंतरमुख लिव लाए,",
            "त लूं लूं मंझि लखाए, मूरत महबूबनि जी।",
        ],
        "lines_roman": [
            "mūrakha mana jī bhāu, koha kareṁ tho kalipanā,",
            "kaṁhiṁ padu pāto kīnakī, sacīa sika sivāe,",
            "samujhī tūṁ sāmī cae, aṁtaramukha liva lāe,",
            "ta lūṁ lūṁ maṁjhi lakhāe, mūrata mahabūbani jī.",
        ],
        "hi": [
            "अरे मूर्ख मन के भरोसे तू व्यर्थ ही कल्पनाएँ क्यों रच रहा है?",
            "सच्ची तड़प के बिना किसी ने भी आज तक वह परम पद नहीं पाया।",
            "सामी कहते हैं, समझ के साथ भीतर मुड़कर लौ लगा—",
            "तभी तेरे रोम-रोम में प्रियतम की मधुर मूरत झलक उठेगी!",
        ],
        "en": [
            "Why weave empty fantasies driven by the foolish mind?",
            "Nobody ever reached that state apart from genuine longing.",
            "Turn inward with understanding and fix your focus, says Saami—",
            "And through every single pore the Beloved's image will shine!",
        ],
        "poetic_hi": (
            "मूरख मन पीछे पड़ क्यों कल्पना तू रचावे?\n"
            "बिन सच्ची सिक के वह पद कोई भी न पावे;\n"
            "समझ जगा, अंतरमुख हो सच्ची लौ तू लाए—\n"
            "रोम-रोम भीतर सामी मूरत महबूब लखाए।"
        ),
        "poetic_en": (
            "Why chase wild daydreams scripted by a restless, foolish mind?\n"
            "Without true longing, nobody has left the dust behind.\n"
            "Turn cleanly inward, steady now, let deep affection glow—\n"
            "Through every pore the Beloved's face begins at last to show."
        ),
        "explanation_hi": "'अंतरमुख लिव लाए'—कल्पनाएँ बाहर भागती हैं, जबकि सच्ची लौ हमें भीतर के रोम-रोम से जोड़ देती है।",
        "explanation_en": "Fantasy sprints outward; quiet longing turns inward until every pore reflects the Friend.",
    },
    {
        "uid": "saami_sika_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Sika (Alif)",
        "book_page": 34,
        "pdf_page": 543,
        "variants_note": "3-line sloka; fn.1 गुरु जी कृपा सां",
        "lines_dev": [
            "लखीअ लधो लोकु, सुपिरियान जी सिक मूं,",
            "मिटियो वेड़ो मन मूं, सामी संसो सोकु,",
            "मंझी लोक अलोकु, ॾिठो पदु पिरिन जो।",
        ],
        "lines_roman": [
            "lakhīa ladho loku, supiriyāna jī sika mūṁ,",
            "miṭiyo veṛo mana mūṁ, sāmī saṁso soku,",
            "maṁjhī loka aloku, ɗiṭho padu pirina jo.",
        ],
        "hi": [
            "इस विनम्र आत्मा ने प्रियतम की तड़प से ही परम लोक पा लिया;",
            "सामी कहते हैं, मन से सारा झगड़ा, संदेह और शोक मिट गया—",
            "और इसी लोक के भीतर अलौकिक प्रियतम का पद प्रत्यक्ष दिखाई दे गया!",
        ],
        "en": [
            "Through longing for the Beloved this humble soul found its true home;",
            "Strife, doubt, and sorrow vanished cleanly from the mind, says Saami—",
            "Right inside this world the unworldly realm of the Beloved appeared!",
        ],
        "poetic_hi": (
            "सुपिरिन की सिक से इस दीन ने पाया लोक,\n"
            "मिट गया मन का झगड़ा, सामी संसो-शोक;\n"
            "इसी लोक भीतर दीख गया अलोक का द्वार—\n"
            "प्रत्यक्ष निहारा पिरिन का वह रूप अपार।"
        ),
        "poetic_en": (
            "Through tender longing this small heart discovered heaven's address,\n"
            "Old quarrels, doubts, and heavy grief dissolved in quietness.\n"
            "Right inside this busy earth the unseen world broke clear—\n"
            "No distant sky required when the Beloved waits right here."
        ),
        "explanation_hi": "अलोक कहीं मरने के बाद का आसमान नहीं—शोक और द्वंद्व मिटते ही वह इसी जगत में झलकता है।",
        "explanation_en": "The unseen realm isn't postponed to after death—it shines right through this world once doubt clears.",
    },
    {
        "uid": "saami_sika_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Sika (Alif)",
        "book_page": 34,
        "pdf_page": 543,
        "variants_note": "3-line sloka; app. 'जो (को)', 'गुरमुख परसाद हिन गोदड़ी (को)'",
        "lines_dev": [
            "सिक मूं लधो सचु, गुर परसाद हिन गोदड़ी,",
            "कढियाईं अंदर मूं, सभु कलिपत कचु,",
            "बारी महबति मचु, सामी कियाईं सोजहिरो।",
        ],
        "lines_roman": [
            "sika mūṁ ladho sacu, gura parasāda hina godaṛī,",
            "kaḍhiyāīṁ aṁdara mūṁ, sabhu kalipata kacu,",
            "bārī mahabati macu, sāmī kiyāīṁ sojahiro.",
        ],
        "hi": [
            "गुरु की कृपा से इस गुदड़ी-धारी (साधक) ने तड़प के द्वारा सत्य को पा लिया;",
            "गुरु ने भीतर से कल्पनाओं का सारा कूड़ा-कचरा निकाल बाहर किया,",
            "और प्रेम की अलाव जलाकर, सामी कहते हैं, अंदर भरपूर उजाला कर दिया!",
        ],
        "en": [
            "By the Guru's grace this patchwork-clad seeker found truth through longing;",
            "The Guru swept every scrap of imaginary clutter out of the heart—",
            "And lighting the bonfire of love, says Saami, filled the room with daylight!",
        ],
        "poetic_hi": (
            "गुरु-कृपा से गोदड़ी ने सिक द्वारा सच पाया,\n"
            "भीतर से सब कल्पना का कूड़ा बाहर निकाला;\n"
            "प्रेम की अलाव जला सामी कर दिया उजियार—\n"
            "अँधियारा सारा उड़ गया, चमका हृदय-द्वार।"
        ),
        "poetic_en": (
            "Through grace this patched-cloak wanderer struck truth by longing deep,\n"
            "The Guru swept out phantom junk piled in a dusty heap.\n"
            "A bonfire built of honest love blazed up, says Saami, bright—\n"
            "Flooding every quiet wall with roaring golden light."
        ),
        "explanation_hi": "'बारी महबति मचु'—प्रेम कोई ठंडी उदासी नहीं, मन के कूड़े को जलाकर उजाला करने वाली धधकती अलाव है।",
        "explanation_en": "Love lights a warm bonfire that burns up mental junk and brightens the entire house.",
    },
    {
        "uid": "saami_sika_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Sika (Alif)",
        "book_page": 35,
        "pdf_page": 544,
        "variants_note": "Part 2 Sika (Alif) #16",
        "lines_dev": [
            "सिक री सफाई, अचे कीन अंदर की,",
            "तोड़े सभ साधन करे, बाणी सिरजाली,",
            "इहा ॻाल्ह समुझ में, कंहिं विरले खे आई,",
            "गुर गम जंहिं लाई, सामी थियो सरूप सां।",
        ],
        "lines_roman": [
            "sika rī saphāī, ace kīna aṁdara kī,",
            "toṛe sabha sādhana kare, bāṇī sirajālī,",
            "ihā ɠālha samujha meṁ, kaṁhiṁ virale khe āī,",
            "gura gama jaṁhiṁ lāī, sāmī thiyo sarūpa sāṁ.",
        ],
        "hi": [
            "तड़प के बिना हृदय के भीतर की सच्ची सफ़ाई कभी नहीं आती;",
            "चाहे कोई सारे बाह्य साधन करे या मीठी वाणियाँ रचकर सुनाए।",
            "यह गूढ़ बात किसी विरले की ही समझ में आती है—",
            "और जिसने गुरु-गम (आत्म-विद्या) को धारण किया, सामी कहते हैं, वही निज-स्वरूप से एक हो गया।",
        ],
        "en": [
            "Without longing, inner cleanliness never arrives—",
            "Even if someone exhausts every discipline and crafts fluent verses.",
            "This plain secret enters only a rare soul's understanding:",
            "Who applied the Guru's key, says Saami, merged into true Form.",
        ],
        "poetic_hi": (
            "सिक बिन कभी न आवेगी भीतर की सफ़ाई,\n"
            "चाहे लाख साधन करो, गाओ वाणी रचाई;\n"
            "किसी विरले की समझ में यह गहरी बात समाई—\n"
            "गुरु-गम जिसने धार ली, सामी सरूप मिलाई।"
        ),
        "poetic_en": (
            "Without real ache, no inner room gets swept completely clean,\n"
            "Not through a pile of disciplines or poems sharply keen.\n"
            "Only a rare mind catches hold of this disarming clue:\n"
            "Apply the Guru's secret, and true Form becomes plain you."
        ),
        "explanation_hi": "सारे बाह्य साधन और कविताएँ भी हृदय के कोनों को तब तक नहीं धोतीं जब तक सच्ची तड़प झाड़ू न बने।",
        "explanation_en": "Fluent piety and clever practices leave dust in the corners unless longing sweeps first.",
    },
    {
        "uid": "saami_sika_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Sika (Alif)",
        "book_page": 35,
        "pdf_page": 544,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सिक साकियातु कियो, जाॻाई हिन जीअ खे,",
            "सूरजु आयो सिर ते, अविदिया भरमु वियो,",
            "पाणीअ चए पियो, नजरि न अचे बीअ री।",
        ],
        "lines_roman": [
            "sika sākiyātu kiyo, jāɠāī hina jīa khe,",
            "sūraju āyo sira te, avidiyā bharamu viyo,",
            "pāṇīa cae piyo, najari na ace bīa rī.",
        ],
        "hi": [
            "सच्ची तड़प ने ही इस सोए हुए जी को जगाकर साक्षात्कार कराया;",
            "मानो सिर के ठीक ऊपर सूर्य उदय हो गया और अविद्या का भरम भाग गया।",
            "अब तो पानी में घुलकर पानी हो जाने जैसी एकाकारता है—दूसरे की कोई छाया ही नहीं दिखती!",
        ],
        "en": [
            "Longing brought direct awakening and roused this sleeping soul;",
            "Sun climbed straight overhead and ignorance's fog fled away.",
            "Nothing else appears anywhere—only plain unity, water inside water!",
        ],
        "poetic_hi": (
            "सिक ने ही साकियात करा, सोया जीव जगाया,\n"
            "सूरज चढ़ा जब सिर पे, अविद्या-भरम भगाया;\n"
            "अब तो सामी पानी में पानी जैसी एक ही रीति—\n"
            "दूजा कहीं न दीखे, अद्वैत सच्ची प्रीति।"
        ),
        "poetic_en": (
            "Longing shook this sleeping soul to open sight at last,\n"
            "Noon climbed straight overhead and ignorance's mist swept past.\n"
            "No rival shadow shows up now across the open sky—\n"
            "Just water meeting water in a calm, unbroken tie."
        ),
        "explanation_hi": "'सूरजु आयो सिर ते'—दोपहर के सूर्य की तरह जागृति आते ही अविद्या की लंबी परछाइयाँ गायब हो जाती हैं।",
        "explanation_en": "High noon erases shadows; direct awakening leaves zero room for second-guessing.",
    },
    {
        "uid": "saami_sika_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Sika (Alif)",
        "book_page": 35,
        "pdf_page": 544,
        "variants_note": "app. 'लहनि (को)'",
        "lines_dev": [
            "सची सिक आणे, तॾी सागरु तरणु सुगमु थियो,",
            "मिली महद जननि सां, अनीअ लिव लाई,",
            "अविदिया दुख अंदर में, रहियो न राई,",
            "सहजे समाई, माया महबूबनि जी।",
        ],
        "lines_roman": [
            "sacī sika āṇe, taɗī sāgaru taraṇu sugamu thiyo,",
            "milī mahada janani sāṁ, anīa liva lāī,",
            "avidiyā dukha aṁdara meṁ, rahiyo na rāī,",
            "sahaje samāī, māyā mahabūbani jī.",
        ],
        "hi": [
            "जब भीतर सच्ची तड़प आ गई, तभी भव-सागर तैरना एकदम आसान हो गया;",
            "महापुरुषों का संग पाकर मैंने उस अद्वितीय प्रभु से लौ लगाई।",
            "अंतर में अविद्या और दुख का राई भर भी निशान न रहा—",
            "और माया भी सहज ही प्रियतम के स्वरूप में समा गई!",
        ],
        "en": [
            "Once true longing arrived, crossing the ocean turned effortless;",
            "Joining great souls, I fixed undivided focus on the Matchless One.",
            "Not a mustard seed of ignorance or grief lingered inside—",
            "Even maya effortlessly folded back into the Beloved!",
        ],
        "poetic_hi": (
            "सच्ची सिक आई जब, सागर तरना सहज हुआ,\n"
            "महद जनों संग मिल, अनीत में मन लगा;\n"
            "अविद्या-दुख का राई भर दाग न बाकी रहा—\n"
            "माया भी महबूब में सहज ही जा समा।"
        ),
        "poetic_en": (
            "The moment genuine longing stepped aboard, the sea grew light,\n"
            "With noble souls I tied my focus straight upon the Height.\n"
            "Not one red grain of ignorance or grief remained behind—\n"
            "Even maya melted home inside the Beloved's mind."
        ),
        "explanation_hi": "'सहजे समाई माया महबूबनि जी'—माया से लड़कर नहीं, सच्ची तड़प से देखोगे तो वह भी प्रियतम का ही खेल दिखती है।",
        "explanation_en": "Instead of wrestling maya like an enemy, longing dissolves her straight back into the Beloved.",
    },
    {
        "uid": "saami_sika_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Sika (Alif)",
        "book_page": 36,
        "pdf_page": 545,
        "variants_note": "Part 2 Sika (Alif) #19",
        "lines_dev": [
            "सची सिक आणे, तॾी सागरु तरणु सुगमु थियो,",
            "मिली महद जननि सां, ममता मिटाई,",
            "सद सियालु सम जी, सीतलु सुखदाई,",
            "सामी समाई, तॾी लहरि समुंद में।",
        ],
        "lines_roman": [
            "sacī sika āṇe, taɗī sāgaru taraṇu sugamu thiyo,",
            "milī mahada janani sāṁ, mamatā miṭāī,",
            "sada siyālu sama jī, sītalu sukhadāī,",
            "sāmī samāī, taɗī lahari samuṁda meṁ.",
        ],
        "hi": [
            "सच्ची तड़प आने पर ही यह सागर पार करना सरल हुआ;",
            "महान संतों से मिलकर मन की सारी ममता मिट गई।",
            "समता की शीतल और सुखदायी छाया सदा के लिए प्राप्त हो गई—",
            "सामी कहते हैं, तभी यह छोटी लहर महासागर में जाकर समा गई!",
        ],
        "en": [
            "True longing turned the crossing of the sea into sheer ease;",
            "In great company every trace of 'mine' dissolved away.",
            "Equanimity's cool, soothing shade settled forever—",
            "And then, says Saami, the wave melted right into the ocean!",
        ],
        "poetic_hi": (
            "सच्ची सिक आई जब, सागर तरना आसान,\n"
            "महद जनों संग मिल गई ममता-अभिमान;\n"
            "समता की शीतल छाँव सदा सुखदायी मिली—\n"
            "सामी लहर समुंद में तब ही जा के घुली।"
        ),
        "poetic_en": (
            "True longing made the tossing ocean easy to traverse,\n"
            "Among wise friends, possessiveness dropped every petty curse.\n"
            "Cool shade of equanimity stayed steady overhead—\n"
            "And then, says Saami, wave and sea became one single bed."
        ),
        "explanation_hi": "जब तक लहर खुद को अलग मानती है तब तक भयभीत रहती है; ममता मिटते ही वह सागर में शांत हो जाती है।",
        "explanation_en": "A wave fears drowning until longing dissolves 'mine' and reminds it of the ocean.",
    },
    {
        "uid": "saami_sika_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Sika (Alif)",
        "book_page": 36,
        "pdf_page": 545,
        "variants_note": "Part 2 Sika (Alif) #20",
        "lines_dev": [
            "सची सिक आणे, तॾी मड़िई मतलबु थिया,",
            "मिली साध संगति सां, ममता मिटाई,",
            "ॾिठो अलिही आत्मा, सथ सुखदाई,",
            "सामी समाई, तॾी लहरि समुंद में।",
        ],
        "lines_roman": [
            "sacī sika āṇe, taɗī maṛiī matlabu thiyā,",
            "milī sādha saṁgati sāṁ, mamatā miṭāī,",
            "ɗiṭho alihī ātamā, satha sukhadāī,",
            "sāmī samāī, taɗī lahari samuṁda meṁ.",
        ],
        "hi": [
            "सच्ची तड़प आ जाने पर ही जीवन के सभी लक्ष्य पूरे हो गए;",
            "साधु-संगत पाकर मैंने सारी ममता मिटा दी।",
            "उस सुखदायी दिव्य आत्मा का साक्षात्कार हो गया—",
            "सामी कहते हैं, तभी यह लहर महासागर में विलीन हो गई!",
        ],
        "en": [
            "Once genuine longing arrived, every purpose came to fulfillment;",
            "Meeting saints, I wiped away possessiveness completely.",
            "I beheld the soothing, divine Self directly—",
            "And then, says Saami, the wave merged into the ocean!",
        ],
        "poetic_hi": (
            "सच्ची सिक आई जब, सब मतलब पूरे हुए,\n"
            "साधु-संगति में मिल ममता के पाश कटे;\n"
            "देख लिया अलही आतम, सुखदायी अविनाश—\n"
            "लहर समुंद में मिल गई, सामी खुला प्रकाश।"
        ),
        "poetic_en": (
            "Once genuine longing entered in, all goals fell cleanly straight,\n"
            "Good company wiped clinging out beyond the garden gate.\n"
            "The radiant, soothing Self shone plain, no shadow left behind—\n"
            "And wave sank back inside the sea, says Saami, peace refined."
        ),
        "explanation_hi": "'मड़िई मतलबु थिया'—अनगिनत अलग इच्छाएँ पूरी करने की दौड़ खत्म होती है, बस एक तड़प सबको सिद्ध कर देती है।",
        "explanation_en": "Stop chasing fifty separate errands—one genuine longing settles every life goal at once.",
    },
    {
        "uid": "saami_sika_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Sika (Alif)",
        "book_page": 36,
        "pdf_page": 545,
        "variants_note": "3-line sloka; fn.1 पिरियिल/परेल (stream/flood); app. 'से सिर सेर में...'",
        "lines_dev": [
            "वञी सिक सही, कियो दरु दोस्तन जो,",
            "संसो सीर सिराह में, वेड़ो सभु वही,",
            "आतम लालु लही, सुखी थियो सामी चए।",
        ],
        "lines_roman": [
            "vañī sika sahī, kiyo daru dostana jo,",
            "saṁso sīra sirāha meṁ, veṛo sabhu vahī,",
            "ātama lālu lahī, sukhī thiyo sāmī cae.",
        ],
        "hi": [
            "सच्ची तड़प का सहारा लेकर जो प्रियतम के द्वार पर जा पहुँचा,",
            "उसका सारा संदेह और झगड़ा तेज़ धारा में बह गया;",
            "आत्मा रूपी अनमोल लाल (रत्न) पाकर, सामी कहते हैं, वह सदा सुखी हो गया!",
        ],
        "en": [
            "Guided straight by longing to the Beloved's door,",
            "Every doubt and tangle got swept away in the rushing current;",
            "Finding the ruby of the Self, says Saami, they grew wholly happy!",
        ],
        "poetic_hi": (
            "सच्ची सिक ले जो गया दोस्तन के द्वार,\n"
            "संसो-झगड़ा बह गया तेज़ धार के पार;\n"
            "आतम-लाल पा करके सामी हुआ निहाल—\n"
            "सदा सुखी निश्चिंत रहा, टल गया सब काल।"
        ),
        "poetic_en": (
            "Who walked straight up by longing to the open door of friends,\n"
            "Watched every quarrel, knot, and doubt swept out around the bends.\n"
            "Pocketing the ruby Self, says Saami, rich and glad—\n"
            "No shadowed corner stayed behind to make the spirit sad."
        ),
        "explanation_hi": "'आतम लालु'—संदेह की धारा बह जाए तो सबसे बड़ा रत्न अपनी ही आत्मा के भीतर चमकता है।",
        "explanation_en": "Let the current wash away worry; right beneath sits the priceless ruby of the Self.",
    },
    {
        "uid": "saami_sika_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Sika (Alif)",
        "book_page": 37,
        "pdf_page": 546,
        "variants_note": "Part 2 Sika (Alif) #22",
        "lines_dev": [
            "वञी सिक सही, कियो दरु दोस्तन जो,",
            "संसी सीर समुंद में, वेड़ो सभु वही,",
            "बाकी रहियो कोनको, करण कच चई,",
            "आतम लालु लही, सुखी थियो सामी चए।",
        ],
        "lines_roman": [
            "vañī sika sahī, kiyo daru dostana jo,",
            "saṁsī sīra samuṁda meṁ, veṛo sabhu vahī,",
            "bākī rahiyo konako, karaṇa kaca caī,",
            "ātama lālu lahī, sukhī thiyo sāmī cae.",
        ],
        "hi": [
            "सच्ची तड़प पहचानकर जिसने प्रियतम का द्वार पकड़ लिया,",
            "उसका सारा संदेह और कलह समुद्र की तेज़ धार में बह गया।",
            "फिर करने-धरने या कहने-सुनने का कोई कच्चापन बाकी न रहा—",
            "सामी कहते हैं, आत्म-रत्न पाकर वह पूर्ण सुखी हो गया!",
        ],
        "en": [
            "Who trusted genuine longing and clung to the Beloved's door,",
            "Watched every doubt and quarrel drift out on ocean tides.",
            "No hollow boast of doing or speaking lingered anymore—",
            "Claiming the ruby Self, says Saami, they entered lasting joy!",
        ],
        "poetic_hi": (
            "सच्ची सिक ले जा लगा दोस्तन के द्वार,\n"
            "संसो-वेड़ो बह गया समुंद-सीर के पार;\n"
            "करनी-कथनी का कच कुछ न रहा शेष—\n"
            "आतम-लाल पा सामी सुखी हुए निदेश।"
        ),
        "poetic_en": (
            "Who recognized true longing and arrived before the gate,\n"
            "Saw doubt and quarrels wash away beneath the ocean's weight.\n"
            "All hollow chatter about deeds dissolved without a trace—\n"
            "Holding the ruby Self, says Saami, calm inside peace's space."
        ),
        "explanation_hi": "'करण कच चई'—अब न कोई अहंकारी कर्म-गर्व बचता है, न खाली वाक्-चतुराई।",
        "explanation_en": "Real discovery drops both bragging about rituals and hollow philosophical chatter.",
    },
    {
        "uid": "saami_sika_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Sika (Alif)",
        "book_page": 37,
        "pdf_page": 546,
        "variants_note": "Part 2 Sika (Alif) #23",
        "lines_dev": [
            "पलि पलि किर पुकारि, दरि दरि दीवाननि जां,",
            "सामी सिक सचीअ सां, हरि जसु हिरदे धारि,",
            "जनम मरण दुख सुख जो, संसो भरमु निवारि,",
            "त लंघी पवें पारि, सहजे अविदिया सिंधु खों।",
        ],
        "lines_roman": [
            "pali pali kira pukāri, dari dari dīvānani jāṁ,",
            "sāmī sika sacīa sāṁ, hari jasu hirade dhāri,",
            "janama maraṇa dukha sukha jo, saṁso bharamu nivāri,",
            "ta laṁghī paveṁ pāri, sahaje avidiyā siṁdhu khoṁ.",
        ],
        "hi": [
            "प्रेम-दीवानों की तरह पल-पल हर द्वार पर नाम की पुकार लगा!",
            "सामी कहते हैं, सच्ची तड़प के साथ हृदय में हरि-यश धारण कर,",
            "और जन्म-मरण तथा दुख-सुख का सारा संदेह-भरम दूर कर—",
            "तब तू सहज ही अविद्या के महासागर को लाँघकर उस पार पहुँच जाएगा!",
        ],
        "en": [
            "Cry out at every moment like love-crazed beggars at every door!",
            "Hold God's praise deep in the heart with genuine longing, says Saami,",
            "And clear away every doubt about birth, death, pleasure, and grief—",
            "Then effortlessly you will cross the vast ocean of ignorance!",
        ],
        "poetic_hi": (
            "पल-पल कर पुकार तू प्रेम-दीवानों संग,\n"
            "सामी सच्ची सिक से हरि-यश धर ले रंग;\n"
            "जनम-मरण औ दुख-सुख का भरम मिटा दे पार—\n"
            "अविद्या-सिंधु सहज ही उतर जाएगा यार।"
        ),
        "poetic_en": (
            "Call out through every pulse like lovers knocking door to door,\n"
            "Keep God's bright praise inside the breast and ache toward the core.\n"
            "Sweep doubt of birth, death, joy, and sorrow clean out of the mind—\n"
            "And ignorance's roaring sea slips effortlessly behind."
        ),
        "explanation_hi": "'दीवाननि जां'—थोड़ा पागलपन चाहिए! हिसाब-किताब करने वाला नहीं, दीवाना ही अविद्या-सिंधु लाँघता है।",
        "explanation_en": "Cautious shoppers linger on shore; love-struck wanderers cross the sea in one leap.",
    },
    {
        "uid": "saami_sika_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Sika (Alif)",
        "book_page": 37,
        "pdf_page": 546,
        "variants_note": "Part 2 Sika (Alif) #24; Sufi-Sant bridge (sabitu sidqu, mahar, malik, godariya)",
        "lines_dev": [
            "सामी चवेई सिकु, सदा सिक सचीअ सां,",
            "रखी पांहिंजे रूह में, साबितु हिकु सिदकु,",
            "करे न कतर जेतरी, भुली गैर फरकु,",
            "महरि करी मालिक़ु, गॾु गॾीई गोदड़िया।",
        ],
        "lines_roman": [
            "sāmī caveī siku, sadā sika sacīa sāṁ,",
            "rakhī pāṁhiṁje rūha meṁ, sābitu hiku sidaku,",
            "kare na katara jetarī, bhulī gaira pharaku,",
            "mahari karī māliqu, gaɗu gaɗīī godaṛiyā.",
        ],
        "hi": [
            "सामी कहते हैं: हे प्यासे, सदा सच्ची तड़प के साथ चाह रख,",
            "अपनी रूह में एक अडिग सत्यनिष्ठा (सिदक़) को जमाए रख।",
            "भूलकर भी रत्ती भर पराएपन या भेद की लकीर मत खींच—",
            "तब मालिक स्वयं मेहर करके, हे गुदड़ी-धारी, तुझे अपने संग मिला लेगा!",
        ],
        "en": [
            "Saami tells you: long forever with a longing pure and true,",
            "Keep one unshaken honesty anchored in your soul.",
            "Never make even a drop's distinction between self and 'other'—",
            "Then the Sovereign shows mercy and unites with you, O patched-cloak seeker!",
        ],
        "poetic_hi": (
            "सामी कहे सच्ची सिक सदा मन बीच बसा,\n"
            "अपनी रूह में रख अडिग सिदक की जोत जगा;\n"
            "भूल के भी न कर कतर भर गैर-फ़रक की बात—\n"
            "मेहर करे मालिक स्वयं, मिले गोदड़ी के साथ।"
        ),
        "poetic_en": (
            "Keep genuine longing lit inside, says Saami, pure and whole,\n"
            "One steady rock of honesty deep anchored in your soul.\n"
            "Don't draw even a single drop of 'other' on the floor—\n"
            "Then Mercy folds the patched-cloak seeker tight inside the door."
        ),
        "explanation_hi": "रूह, सिदक़, मेहर, मालिक और गुदड़ी-धारी फ़क़ीर—सिंध की साझा सूफ़ी-वेदांत परंपरा का सुंदर संगम।",
        "explanation_en": "Ruh, sidq, mehr, malik, and the patched-cloak fakir—Sindh's shared Sufi-Vedanta voice at its clearest.",
    },
]
