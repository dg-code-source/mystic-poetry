#!/usr/bin/env python3
"""Batch 5.7a: Gurmukh (Alif) #1-24 (san_0570.pdf pp.325-332, book pp.105-112).

Launches Chapter 12 (saami_ang_12_gurmukh, id=12). Highlights: throne in the
inner sky (#2), palace window (#8), Begampura echo (#11), kettledrum of Nirvana
(#20), and not even a needle's eye of separation (#23).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "गुरमुख (Gurmukh)",
    "id": 12,
    "title": "गुरमुख (अलिफ़) — The Guru-Centered Seeker",
    "theme": "गुरु-ज्ञान, पांच विकार-विजय, बेगमपुरा, निर्वाण-नगाड़ा व सुई-पाहू अभेद (भाग 1, 24 प्रमाणित श्लोक)",
    "theme_en": "Guru-Wisdom, Victory over the Five Foes, Begampura, Nirvana's Drum & Needle-Eye Oneness (Part 1, 24 verified slokas)",
    "tags": ["गुरमुख", "गुरु", "विवेक", "बेगमपुरा", "निर्वाण", "अद्वैत"],
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 105–112 (PDF pp. 325–332): Gurmukh Alif #1–24",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (गुरमुख अलिफ़, 24 प्रमाणित श्लोक)\n"
        "1. **गुरु-गम और आत्म-सिंहासन (#1–9)**: वेदांती वादों और कोरी विद्वत्ता के पार गुरमुख भीतर गगन में आसन लगाता है (#2), महल की खिड़की से प्रिय को झाँकता है (#8), और शब्दाडंबर छोड़कर सुरति को स्वरूप में लीन कर लेता है (#9)।\n"
        "2. **पाँचों दूतों पर विजय और बेगमपुरा (#10–19)**: कामादि पाँच दूतों को जीतकर गुरमुख 'बेहद बेगमपुरा' का राज करता है (#11), दावानल-सी जलती दुनिया से शीतल निकल आता है (#16, #19), और निर्लेप खिड़की खोल देता है (#18)।\n"
        "3. **निर्वाण-नगाड़ा और सुई-पाहू अभेद (#20–24)**: पंडिताई का ढोंग छोड़ गुरमुख निर्वाण का नगाड़ा बजाता है (#20) और गुरु-प्रेम में ऐसी लाली पाता है कि बीच में सुई के नाके जितना अंतर भी नहीं बचता (#23)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 105,
        "pdf_page": 325,
        "variants_note": "opens Gurmukh (Alif) chapter; clean high-res scan on san_0570.pdf p.325",
        "lines_dev": [
            "वेदांतनि वखाणु, कियो सुतह सरूप जो,",
            "समुझे को सामी चए, गुरगम सिख सिञाणु,",
            "जिअं ॾिसजे सजु चंदु तेजु, तंहिंजे साणु,",
            "तिअं पांहिंजो पाणु, अलख ॾिसी अभेद थी।",
        ],
        "lines_roman": [
            "vedāṁtani vakhāṇu, kiyo sutaha sarūpa jo,",
            "samujhe ko sāmī cae, guragama sikha siñāṇu,",
            "jiaṁ ɗisaje saju caṁdu teju, taṁhiṁje sāṇu,",
            "tiaṁ pāṁhiṁjo pāṇu, alakha ɗisī abheda thī.",
        ],
        "hi": [
            "वेदांती विद्वानों ने शुद्ध आत्म-स्वरूप की सुंदर व्याख्या की है,",
            "सामी कहते हैं, कोई ही गुरु-गम सीख की पहचान से उसे भीतर समझ पाता है—",
            "जैसे सूर्य और चंद्रमा का तेज उसी की अपनी आभा से दिखता है,",
            "वैसे ही अलख को देखकर वह अपने ही आप को उससे अभेद जान लेता है!",
        ],
        "en": [
            "Vedanta teachers expound the glory of true self-shining Being,",
            "Yet only a rare soul grasps it by the Guru's wisdom-clue, says Saami—",
            "Just as sun and moon display brilliance by that very same light,",
            "Seeing the Unseen, he knows his very own Self as completely undivided!",
        ],
        "poetic_hi": (
            "वेदांत ने बखाना रूप, निर्मल सहज सरूप,\n"
            "सामी बूझे गुरु-गम से, कोई विरला अनूप;\n"
            "ज्यों सूरज-चाँद का तेज दिखे, अपने ही प्रकाश—\n"
            "त्यों अलख निहार अभेद बने, मिटे भेद-आभास!"
        ),
        "poetic_en": (
            "Vedanta spells the spotless shape of Being plain and bright;\n"
            "One rare heart reads it by the Guru's quiet lamp of light.\n"
            "As sun and moon shine forward by the very glow they wear—\n"
            "Seeing the Unseen, says Saami, no second stands out there."
        ),
        "explanation_hi": "वेदांत का सार केवल सुनने से नहीं, गुरु-गम के अनुभव से मिलता है—जैसे प्रकाश को प्रकाश से ही देखा जाता है।",
        "explanation_en": "Vedanta becomes lived fact through Guru-guided clarity: light recognized by its own glow.",
    },
    {
        "uid": "saami_gurmukh_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 105,
        "pdf_page": 325,
        "variants_note": "clean high-res scan on san_0570.pdf p.325",
        "lines_dev": [
            "वेदनि जा वादी, कूड़िनि घुमनि केतिरा,",
            "ॻाल्हाइनि ॻाल्हियूं ॿुधी, सियाणप उसतादी,",
            "विरले कंहिं गुरमुख लधो, अलिप सुखु आदी,",
            "सो गगन में गादी, पाई वेठो प्रिम सां।",
        ],
        "lines_roman": [
            "vedani jā vādī, kūṛini ghumani ketirā,",
            "g̱ālhāini g̱ālhiyūṁ ɓudhī, siyāṇapa usatādī,",
            "virale kaṁhiṁ guramukha ladho, alipa sukhu ādī,",
            "so gagana meṁ gādī, pāī veṭho prima sāṁ.",
        ],
        "hi": [
            "वेदों पर वाद-विवाद करने वाले करोड़ों लोग यूँ ही घूमते रहते हैं,",
            "सुनी-सुनाई बातें बोलकर वे अपनी चतुराई और उस्तादी झाड़ते हैं;",
            "पर किसी विरले गुरमुख ने ही उस आदि, निर्लेप सुख को पाया है—",
            "और अब वह प्रेम के साथ भीतरी आकाश में अपना राजसिंहासन बिछा बैठा!",
        ],
        "en": [
            "Millions of Vedic debaters keep wandering round in endless circles,",
            "Parroting secondhand lines to show off cleverness and master-airs;",
            "Only a rare Guru-turned seeker claimed that primal, spotless joy—",
            "Setting his royal throne calmly inside the inner sky with love!",
        ],
        "poetic_hi": (
            "वेदों के वाद विवाद में, घूमें करोड़ों आज,\n"
            "सुनी-सुनाई बात में, झाड़ें उस्ताद मिजाज;\n"
            "विरले गुरमुख ने पाया है, आदि सुख निर्लेप—\n"
            "गगन-मं‍डल में गादी बिछी, प्रेम से अडिग अछेप!"
        ),
        "poetic_en": (
            "Millions of scriptural arguers spin endlessly in place,\n"
            "Trading rehearsed lines for applause with clever professor face.\n"
            "One rare Gurmukh claimed original joy, spotless and vast—\n"
            "Enthroned in love across the inner sky, quiet and steadfast."
        ),
        "explanation_hi": "शास्त्रीय बहस और पांडित्य के बजाय विरला गुरमुख प्रेम से अंतराकाश के सिंहासन पर बैठता है।",
        "explanation_en": "Skipping loud scriptural debate, the rare Gurmukh sits lovingly enthroned in inner space.",
    },
    {
        "uid": "saami_gurmukh_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 105,
        "pdf_page": 325,
        "variants_note": "clean high-res scan on san_0570.pdf p.325",
        "lines_dev": [
            "सभुको रामु चए, मरम वराई मुंह सां,",
            "कोड़नि में को हिकड़ो, गुरमुखु रहत रहे,",
            "साधी मन पवन खे, सामी सारु लहे,",
            "कधी कीन वहे, संसे जी सागर में।",
        ],
        "lines_roman": [
            "sabhuko rāmu cae, marama varāī muṁha sāṁ,",
            "koṛani meṁ ko hikaṛo, guramukhu rahata rahe,",
            "sādhī mana pavana khe, sāmī sāru lahe,",
            "kadhī kīna vahe, saṁse jī sāgara meṁ.",
        ],
        "hi": [
            "हर कोई अपने मुँह से 'राम-राम' का नाम घुमाता और जपता रहता है,",
            "पर करोड़ों में कोई एक ही सच्चा गुरमुख उसकी रहनी में जीता है;",
            "सामी कहते हैं, मन और प्राण को साधकर वह असली सार पा लेता है,",
            "और फिर कभी संशय के सागर में नहीं बहता!",
        ],
        "en": [
            "Everyone says 'Ram!' aloud, rolling the mystery across their lips,",
            "Yet among ten million, just one Gurmukh actually lives that way;",
            "Steadying mind and breath, he claims the true essence, says Saami—",
            "And never gets swept again down the ocean of doubt!",
        ],
        "poetic_hi": (
            "सब कोई मुँह से राम कहे, घुमाए शब्द-कहानी,\n"
            "करोड़ों में को एक गुरमुख, साधे सच्ची रहनी;\n"
            "मन और पवन साध सामी, पावे निज का सार—\n"
            "फिर न बहे संशय-समुंद, उतरे सुरक्षित पार!"
        ),
        "poetic_en": (
            "Everyone rolls the name of Ram casually off the tongue,\n"
            "One Gurmukh in ten million walks that quiet path among.\n"
            "Calming mind and breath, says Saami, he grips the solid core—\n"
            "Never drifting back inside doubt's tossing ocean roar."
        ),
        "explanation_hi": "मुख से राम रटना आसान है; करोड़ों में एक गुरमुख ही मन-प्राण साधकर संशय-मुक्त रहनी जीता है।",
        "explanation_en": "Chanting aloud is easy; one in millions lives it by steadying mind and breath past doubt.",
    },
    {
        "uid": "saami_gurmukh_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 106,
        "pdf_page": 326,
        "variants_note": "clean high-res scan on san_0570.pdf p.326; footnotes gloss gati=dhang, sipati=sijani",
        "lines_dev": [
            "गुर सिखीअ जी गति, समझे जंहिं सामी चए,",
            "मिटी तंहिंजी मन मूं, बी सभ ममता मति,",
            "अंदर बाहर नभ जान, ॾिसे साखी सति,",
            "करे संत सिपति, साक ॾिअनि ता सच जी।",
        ],
        "lines_roman": [
            "gura sikhīa jī gati, samujhe jaṁhiṁ sāmī cae,",
            "miṭī taṁhiṁjī mana mūṁ, bī sabha mamatā mati,",
            "aṁdara bāhara nabha jāna, ɗise sākhī sati,",
            "kare saṁta sipati, sāka ɗiani tā saca jī.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने गुरु-शिष्य परंपरा की सच्ची राह समझ ली,",
            "उसके मन से दूसरी सारी ममता और मोह-बुद्धि मिट गई;",
            "आकाश की तरह वह भीतर और बाहर एक ही सत्य साक्षी को देखता है,",
            "और सच्चे संत इसकी पहचान कर स्वयं सत्य की गवाही देते हैं!",
        ],
        "en": [
            "Whoever understood the true way of Guru-learning, says Saami,",
            "Watched every other clinging habit melt out of the mind;",
            "Like the sky, he sees one True Witness indoors and out—",
            "And discerning saints verify it, bearing witness to Truth!",
        ],
        "poetic_hi": (
            "गुर-सिखिया की रीति-गति, सामी बूझे जोय,\n"
            "मिट जाए मन से ममता-मति, रही न दूजी सोय;\n"
            "नभ-सा बाहर-भीतर साखी, देखे सत्य समान—\n"
            "संत परख कर साख भरें, यही असली पहचान!"
        ),
        "poetic_en": (
            "Who grasps the honest rhythm of the Guru's way, says Saami,\n"
            "Watches every clutching thought dissolve cleanly and calmly.\n"
            "Like open sky, one Witness shines indoors and out alike—\n"
            "True saints confirm the hallmark bright as any lantern-strike."
        ),
        "explanation_hi": "गुरु-शिक्षा का सच्चा परिणाम आकाश जैसा अभेद साक्षी-बोध है, जिस पर संतों की भी मुहर होती है।",
        "explanation_en": "Real discipleship drops clinging into sky-like Witness-sight affirmed by awakened saints.",
    },
    {
        "uid": "saami_gurmukh_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 106,
        "pdf_page": 326,
        "variants_note": "clean high-res scan on san_0570.pdf p.326; footnotes gloss sar=tat, vihae=saudo kare, khuti=chiyo",
        "lines_dev": [
            "हटु कढियो आहे, संतनि सौदे सार जो,",
            "को गुरमुखु पूरो सिक सां, रची विहाए,",
            "तनु मनु ॾिई तनि खे, सचु पलइ पाए,",
            "जुगि जुगि तो खाए, सामी खुटे कीनकी।",
        ],
        "lines_roman": [
            "haṭu kaḍhiyo āhe, saṁtani saude sāra jo,",
            "ko guramukhu pūro sika sāṁ, racī vihāe,",
            "tanu manu ɗiī tani khe, sacu palai pāe,",
            "jugi jugi to khāe, sāmī khuṭe kīnakī.",
        ],
        "hi": [
            "संतों ने जीवन के सच्चे सार-सौदे की एक अद्भुत दुकान खोल रखी है,",
            "कोई परिपूर्ण गुरमुख ही पूरी ललक से उसमें रँगकर यह सौदा ख़रीदता है;",
            "वह तन और मन उन्हें अर्पित कर सत्य को अपने आँचल में बाँध लेता है—",
            "और, सामी कहते हैं, युगों-युगों तक वह धन खाता है पर कभी चुकता नहीं!",
        ],
        "en": [
            "The saints keep open a grand shop dealing in real essence;",
            "Only a mature Gurmukh walks in eagerly and strikes the deal—",
            "Trading body and mind to tie pure Truth inside his hem;",
            "Age after age he lives off that wealth, yet it never runs dry, says Saami!",
        ],
        "poetic_hi": (
            "संतों ने हाट लगाई, सौदा सत्य अनूप,\n"
            "गुरमुख पूरा प्रेम से, ख़रीदे सार-सरूप;\n"
            "तन-मन सौंपे पल्ले बाँधे, सच्चा अमिट ख़ज़ान—\n"
            "जुग-जुग खाए सामी कहें, घटे न एक समान!"
        ),
        "poetic_en": (
            "The saints run a bright market stall selling pure essential grain;\n"
            "One mature Gurmukh buys in deep, giving body, heart, and brain.\n"
            "Tying raw Truth inside his hem—a purse that never thins—\n"
            "Age after age he spends, says Saami, and still the surplus wins."
        ),
        "explanation_hi": "संतों की हाट में तन-मन देकर लिया गया सत्य ऐसा अक्षय धन है जो युगों तक कभी कम नहीं होता।",
        "explanation_en": "Truth bought with body and mind at the saints' stall is capital that never depletes.",
    },
    {
        "uid": "saami_gurmukh_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 106,
        "pdf_page": 326,
        "variants_note": "clean high-res scan on san_0570.pdf p.326",
        "lines_dev": [
            "वचनु अभेदु अतोह, सामी सतिगुर सिख खे,",
            "विरले कंहिं गुरमुख खे, हिरदे मंझि घुतो,",
            "जाण विहाई पांहिंजी, वञी पदु पुहतो,",
            "ताणी पटु सुतो, सहजी सुखपति सेज ते।",
        ],
        "lines_roman": [
            "vacanu abhedu atoha, sāmī satigura sikha khe,",
            "virale kaṁhiṁ guramukha khe, hirade maṁjhi ghuto,",
            "jāṇa vihāī pāṁhiṁjī, vañī padu puhato,",
            "tāṇī paṭu suto, sahajī sukhapati seja te.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु अपने शिष्य को अद्वैत और अथाह वचन सुनाते हैं,",
            "पर किसी विरले गुरमुख के हृदय में ही वह गहराई से उतरता है;",
            "अपनी छोटी अक्ल-चतुराई बेचकर वह सीधे परम पद तक पहुँच जाता है,",
            "और शांति की चादर तानकर सहज ही आनंद-स्वामी की सेज पर सो जाता है!",
        ],
        "en": [
            "The true Guru whispers a boundless, undivided word to his student, says Saami,",
            "Yet it sinks inside the heart of only a rare Gurmukh;",
            "Selling off his tiny cleverness, he reaches the supreme state—",
            "Pulling a sheet up snug to rest on the Lord of Joy's bed!",
        ],
        "poetic_hi": (
            "अभेद अथाह सद्गुरु-वचन, सब शिष्य सुनते आज,\n"
            "विरले गुरमुख हृदय घुल, खोले सारा राज;\n"
            "अपनी अक्ल विदा कर, पहुँचा पूरन देश—\n"
            "चादर तान सोया सहज, सुखपति-सेज निवेश!"
        ),
        "poetic_en": (
            "The Guru drops one boundless word into each student's ear;\n"
            "Only one rare Gurmukh absorbs it deep and crystal clear.\n"
            "Dropping his own small know-it-all, he stepped into the peak—\n"
            "Pulling peace overhead like silk, calm on joy's bed to sleep."
        ),
        "explanation_hi": "गुरु का वचन सुनते सब हैं, पर अहंकार-बुद्धि छोड़ने वाले विरले हृदय में ही वह असीम विश्राम देता है।",
        "explanation_en": "Many hear the Guru's word; only who drops small cleverness rests deep on joy's bed.",
    },
    {
        "uid": "saami_gurmukh_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 107,
        "pdf_page": 327,
        "variants_note": "clean high-res scan on san_0570.pdf p.327",
        "lines_dev": [
            "सभ खे संत चवनि, ता ठाकुरु अथे घर में,",
            "अंधा ॾिसनि कीनकी, कूड़ा क़िसा कनि,",
            "अण हूंदी दरियाह जी, वह में नित वहनि,",
            "के गुरमुख लअलु लहनि, सामी जुड़ी सरूप सां।",
        ],
        "lines_roman": [
            "sabha khe saṁta cavani, tā ṭhākuru athe ghara meṁ,",
            "aṁdhā ɗisani kīnakī, kūṛā qisā kani,",
            "aṇa hūṁdī dariyāha jī, vaha meṁ nita vahani,",
            "ke guramukha laalu lahani, sāmī juṛī sarūpa sāṁ.",
        ],
        "hi": [
            "संत सबको पुकारकर यही बताते हैं कि ठाकुर तुम्हारे अपने घर में ही है,",
            "पर अंधे लोग देख नहीं पाते और झूठे क़िस्से गढ़ते रहते हैं;",
            "एक अस्तित्वहीन नदी की धार में वे रोज़ाना यूँ ही बहते रहते हैं—",
            "और, सामी कहते हैं, कुछ विरले गुरमुख ही स्वरूप से जुड़कर वह अमूल्य लाल रत्न पा लेते हैं!",
        ],
        "en": [
            "Saints tell everyone plainly: the Lord sits inside your own house!",
            "Yet blind eyes fail to look and spin hollow tales instead,",
            "Drifting daily in the current of a river that isn't even there—",
            "While rare Gurmukhs unite with true Being and find the ruby, says Saami!",
        ],
        "poetic_hi": (
            "संत कहें हर एक से, ठाकुर अपने गेह,\n"
            "अंधे देखें कुछ नहीं, गढ़ें कहानी स्नेह;\n"
            "झूठी नदी की धार में, बहते हैं दिन-रात—\n"
            "सामी गुरमुख लाल लें, मिल सरूप के साथ!"
        ),
        "poetic_en": (
            "Saints shout plain to every porch: the Lord dwells in your wall!\n"
            "Blind folk swap tall fairy tales and never look at all,\n"
            "Swept down a river forged of fog that never wet the sand—\n"
            "Only rare Gurmukhs claim the ruby, says Saami, right at hand."
        ),
        "explanation_hi": "ठाकुर घर में ही हैं—पर बिना विवेक हम कल्पित नदी में बहते हैं और गुरमुख वही रत्न उठा लेता है।",
        "explanation_en": "God lives indoors; crowds drift down imaginary rivers while Gurmukhs pocket the ruby.",
    },
    {
        "uid": "saami_gurmukh_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 107,
        "pdf_page": 327,
        "variants_note": "clean high-res scan on san_0570.pdf p.327; footnotes gloss bari=window, baran=doors, jharoka=lattice",
        "lines_dev": [
            "महल मंझि आहेनि, बारीअ बसु पिरिनि खे,",
            "बोली बारनि बाहिरिनि, गुझी ॻाल्हाइनि,",
            "लखनि झरोखे नाह खे, विना वाझाइनि,",
            "झाती सी पाइनि, जे गुरुअ जी कस पिया।",
        ],
        "lines_roman": [
            "mahala maṁjhi āheni, bārīa basu pirini khe,",
            "bolī bārani bāhirini, gujhī g̱ālhāini,",
            "lakhani jharokhe nāha khe, vinā vājhāini,",
            "jhātī sī pāini, je gurua jī kasa piyā.",
        ],
        "hi": [
            "प्रियतम इसी देह-महल के भीतर बसे हुए हैं—बस खिड़की खोलकर निहारो,",
            "बाहर के द्वारों से दूर वे भीतर ही गूढ़ रहस्य की भाषा बोलते हैं;",
            "हृदय के झरोखे से साधक बिना किसी शोर के स्वामी को एकटक देखते हैं—",
            "और केवल वही झाँक पाते हैं, जिन्हें सद्गुरु की कसौटी और राह मिल गई!",
        ],
        "en": [
            "The Beloved dwells inside this palace—just glimpse Him at the window!",
            "Outside all outer doors He murmurs secrets in a quiet tongue;",
            "At the inner lattice window seekers watch the Lord without a sound—",
            "Only those touched by the Guru's test ever get to peek inside!",
        ],
        "poetic_hi": (
            "महल के भीतर प्रिय बसा, बस बारी से निहार,\n"
            "बाहरी द्वार से परे है, गुपचुप बोल अपार;\n"
            "झरोखे से जो ताकते, बिना शोर-अलाप—\n"
            "झाँकी वही पा सकते, गुरु की कस पर आप!"
        ),
        "poetic_en": (
            "The Friend resides inside this house—peek gently through the pane!\n"
            "Past outer gates He speaks a clue no public ears obtain.\n"
            "At quiet lattice windows lovers wait and gaze within—\n"
            "Only who meets the Guru's spark slips past the curtain thin."
        ),
        "explanation_hi": "प्रियतम इसी शरीर-महल में हैं; गुरु-कृपा की कुंजी मिलते ही झरोखे से उनका प्रत्यक्ष दीदार होता है।",
        "explanation_en": "God lives inside this palace; Guru-guidance opens the inner lattice window to peek straight in.",
    },
    {
        "uid": "saami_gurmukh_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 107,
        "pdf_page": 327,
        "variants_note": "clean high-res scan on san_0570.pdf p.327",
        "lines_dev": [
            "बिना मुख खाई, सँसो वियो संसार खे,",
            "कंहिंजी चली कान का, सियाणप चतुराई,",
            "इहा ॻाल्हि समुझ में, कंहिं गुरमुख खे आई,",
            "तंहिंजी समाई, सामी सुरति सरूप में।",
        ],
        "lines_roman": [
            "binā mukha khāī, saṁso viyo saṁsāra khe,",
            "kaṁhiṁjī calī kāna kā, siyāṇapa caturāī,",
            "ihā g̱ālhi samujha meṁ, kaṁhiṁ guramukha khe āī,",
            "taṁhiṁjī samāī, sāmī surati sarūpa meṁ.",
        ],
        "hi": [
            "बिना मुँह खोले ही संशय-भ्रम सारे संसार को निगल गया,",
            "वहाँ किसी की कोई अक्लमंदी या चतुराई बिल्कुल न चल सकी;",
            "यह गूढ़ बात केवल किसी विरले गुरमुख की समझ में आई,",
            "और, सामी कहते हैं, उसकी सुरति सीधे आत्म-स्वरूप में समा गई!",
        ],
        "en": [
            "Without even having a mouth, illusion swallowed the entire world—",
            "Nobody's clever tactics or smarts stood a chance before it;",
            "That sharp truth dawned inside only a rare Gurmukh's mind—",
            "Whose attention folded effortlessly into pure Being, says Saami!",
        ],
        "poetic_hi": (
            "बिना मुख के ही खा गया, संशय सब संसार,\n"
            "किसी की न चली चतुराई, हारे ज्ञानी-हज़ार;\n"
            "विरले गुरमुख समझ गए, गहरा यह व्यवहार—\n"
            "सामी सुरति समा गई, निज सरूप के पार!"
        ),
        "poetic_en": (
            "Mouthless illusion gulped the whole wide planet down at once,\n"
            "Turning smart wits and clever plans into a stumbling dunce.\n"
            "Just one Gurmukh saw straight through the quiet sleight of hand—\n"
            "Attention melted into Being, says Saami, calm and grand."
        ),
        "explanation_hi": "भ्रम चतुराई से नहीं कटता; गुरमुख की सहज समझ ही सुरति को स्वरूप में लीन कराती है।",
        "explanation_en": "Illusion defeats cleverness; only the Gurmukh's plain insight melts attention back into Being.",
    },
    {
        "uid": "saami_gurmukh_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 108,
        "pdf_page": 328,
        "variants_note": "clean high-res scan on san_0570.pdf p.328; footnote 2 explains the five foes (kama/krodha/lobha/moha/ahankara)",
        "lines_dev": [
            "वञे वस वहंदी, थी संसे जी सागर में,",
            "कठी लोभ लहर सां, अविद्या सभ अंधी,",
            "विरले कंहिं गुरमुख लधी, किरपा साणु कंधी,",
            "बाणीअ जंहिं बंधी, पंज ई किया वस पांहिंजे।",
        ],
        "lines_roman": [
            "vañe vasa vahaṁdī, thī saṁse jī sāgara meṁ,",
            "kaṭhī lobha lahara sāṁ, avidiyā sabha aṁdhī,",
            "virale kaṁhiṁ guramukha ladhī, kirapā sāṇu kaṁdhī,",
            "bāṇīa jaṁhiṁ baṁdhī, paṁja ī kiyā vasa pāṁhiṁje.",
        ],
        "hi": [
            "यह सारी सृष्टि अंधी अविद्या और लोभ की लहर में बहकर संशय-सागर में डूबती जाती है,",
            "किसी विरले गुरमुख ने ही कृपा के सहारे सुरक्षित किनारा पाया—",
            "जिसने विवेक-शील की वाणी को बाँधकर साध लिया,",
            "और काम-क्रोध आदि पाँचों विकारों को पूरी तरह अपने वश में कर लिया!",
        ],
        "en": [
            "The whole world drifts swept along on doubt's rolling ocean,",
            "Pulled by waves of greed inside blind ignorance;",
            "Yet one rare Gurmukh caught dry bank by steady grace—",
            "Binding his resolve tight, he mastered all five inner foes!",
        ],
        "poetic_hi": (
            "संसार बहे संशय-समुंद, लोभ-लहर के साथ,\n"
            "अविद्या में अंधी हुई, सूझी न कोई बात;\n"
            "विरले गुरमुख कृपा से, पाया सुरक्षित तीर—\n"
            "पाँचों विकार वश किए, बाँध विवेक की पीर!"
        ),
        "poetic_en": (
            "Swept down doubt's heavy rolling tide by greed and blinded sight,\n"
            "The helpless crowd floats drifting on without a harbor light.\n"
            "One rare Gurmukh grabbed solid shore by quiet grace alone—\n"
            "And tamed all five wild inner foes beneath his rightful throne."
        ),
        "explanation_hi": "लोभ और अविद्या की बाढ़ से बचकर केवल गुरमुख ही पाँचों विकारों को वश में कर पाता है।",
        "explanation_en": "Grace helps the rare Gurmukh land past greed's flood and bring the five foes under rein.",
    },
    {
        "uid": "saami_gurmukh_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 108,
        "pdf_page": 328,
        "variants_note": "clean high-res scan on san_0570.pdf p.328; Begampura echo! footnote 5 glosses begampura=gham bina",
        "lines_dev": [
            "रची सभ रही, थी ख़लक़त पांहिंजे ख़ियाल में,",
            "विरले कंहिं गुरमुख कथी, सामी ॻाल्हि सही,",
            "चढ़ियो अलिप अच ते, पंज ई दूत दही,",
            "करे राजु रहे, बेहद बेगमपुर जो।",
        ],
        "lines_roman": [
            "racī sabha rahī, thī khalaqata pāṁhiṁje khiyāla meṁ,",
            "virale kaṁhiṁ guramukha kathī, sāmī g̱ālhi sahī,",
            "caṛhiyo alipa aca te, paṁja ī dūta dahī,",
            "kare rāju rahe, behada begamapura jo.",
        ],
        "hi": [
            "सारी सृष्टि अपने ही ख़यालों और अटकलों में उलझी रह जाती है,",
            "सामी कहते हैं, किसी विरले गुरमुख ने ही सच्ची बात कही और समझी—",
            "पाँचों दूतों (काम-क्रोधादि) को कुचलकर वह निर्लेप ऊँचे शिखर पर जा चढ़ा,",
            "और अब असीम बेगमपुरा (शोक-रहित धाम) का निर्भय राज करता है!",
        ],
        "en": [
            "All creation stays tangled inside its own stray imaginings;",
            "Only a rare Gurmukh spoke and nailed the honest truth, says Saami—",
            "Crushing the five rogue foes, he climbed the stainless summit",
            "And rules effortlessly over boundless Begampura, city free of grief!",
        ],
        "poetic_hi": (
            "दुनिया उलझी ख़याल में, सामी रहे तमाम,\n"
            "विरले गुरमुख बूझकर, साधे सच्चा काम;\n"
            "पाँचों दूत मिटा चढ़ा, निर्लेप ऊँचे शिखर—\n"
            "बेहद बेगमपुर राज करे, निर्भय और निडर!"
        ),
        "poetic_en": (
            "Crowds stay knotted tight inside the stories in their head;\n"
            "One rare Gurmukh spoke straight truth, says Saami, verified.\n"
            "Crushing all five rebel foes to scale the stainless height—\n"
            "He rules boundless Begampura in griefless morning light."
        ),
        "explanation_hi": "कामादि पाँचों दूतों को जीतकर गुरमुख 'बेगमपुरा' के शोक-रहित राज्य का स्वामी बन जाता है।",
        "explanation_en": "Conquering the five inner foes crowns the Gurmukh sovereign of griefless Begampura.",
    },
    {
        "uid": "saami_gurmukh_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 108,
        "pdf_page": 328,
        "variants_note": "clean high-res scan on san_0570.pdf p.328",
        "lines_dev": [
            "लेखे मंझि आहेनि, सभेई जीअ जहान जा,",
            "गुरमुखु लेखे खे छॾी, पेरु अॻे पाएनि,",
            "सामी लिनु लाएनि, वञी अलिप जी आकाश में।",
        ],
        "lines_roman": [
            "lekhe maṁjhi āheni, sabheī jīa jahāna jā,",
            "guramukhu lekhe khe chaɗī, peru ag̱e pāeni,",
            "sāmī linu lāeni, vañī alipa jī ākāśa meṁ.",
        ],
        "hi": [
            "संसार के सारे जीव हिसाब-किताब और गिनती के बंधन में फँसे हुए हैं,",
            "पर गुरमुख उस लेखे-जोखे को पीछे छोड़कर आगे क़दम बढ़ा देता है,",
            "और, सामी कहते हैं, निर्लेप प्रभु के अनंत आकाश में अपनी लौ लगा लेता है!",
        ],
        "en": [
            "Every living soul in the world stays trapped in tallies and scorekeeping;",
            "The Gurmukh drops the ledger clean behind and steps straight forward,",
            "Riveting his love across the stainless sky of the Unstained, says Saami!",
        ],
        "poetic_hi": (
            "लेखे-जोखे में फँसे, दुनिया के सब जीव,\n"
            "गुरमुख गिनती छोड़के, रखे आगे सींव;\n"
            "सामी निर्लेप आकाश में, जोड़े अखंड ध्यान—\n"
            "मुक्त गगन में उड़ चला, मिटा हिसाब-जहान!"
        ),
        "poetic_en": (
            "Tally-books hold every soul counting loss and gain;\n"
            "The Gurmukh drops the ledger sheet and steps beyond the lane.\n"
            "Tying love across the stainless expanse of open sky—\n"
            "Past arithmetic, says Saami, he watches scores blow by."
        ),
        "explanation_hi": "जब लाभ-हानि की गिनती छूटती है, तभी साधक निर्लेप आकाश की असीमता में उड़ पाता है।",
        "explanation_en": "Stepping past constant scorekeeping lets the Gurmukh settle into spotless, open sky.",
    },
    {
        "uid": "saami_gurmukh_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 109,
        "pdf_page": 329,
        "variants_note": "clean high-res scan on san_0570.pdf p.329; footnote 1 glosses dali=marani",
        "lines_dev": [
            "सारो जगु जले, थो बिना बाहि अंदर में,",
            "विरलो को गुरमुखु बचियो, जंहिंखे सचु पले,",
            "सामी मिलियो सरूप सां, पंज ई दूत दले,",
            "कंहिंखे कीन सले, अलिप सुखु अंदर जो।",
        ],
        "lines_roman": [
            "sāro jagu jale, tho binā bāhi aṁdara meṁ,",
            "viralo ko guramukhu baciyo, jaṁhiṁkhe sacu pale,",
            "sāmī miliyo sarūpa sāṁ, paṁja ī dūta dale,",
            "kaṁhiṁkhe kīna sale, alipa sukhu aṁdara jo.",
        ],
        "hi": [
            "यह सारा संसार बिना दिखती आग के ही भीतर-ही-भीतर जल रहा है,",
            "कोई विरला गुरमुख ही बचा जिसे सत्य का पल्ला मिल गया;",
            "सामी कहते हैं, पाँचों दूतों को कुचलकर वह अपने स्वरूप से मिल बैठा,",
            "और उस भीतर के निर्लेप सुख को किसी के आगे शोर मचाकर नहीं बताता!",
        ],
        "en": [
            "The whole world burns slowly indoors without a single visible flame;",
            "Only a rare Gurmukh slipped out safely, clinging tight to Truth—",
            "Crushing all five rogue foes to meet pure Being, says Saami,",
            "Never advertising that unstained inner joy to passing crowds!",
        ],
        "poetic_hi": (
            "सारा जग भीतर जले, बिना दिखती आग,\n"
            "गुरमुख विरला बच गया, जिसके सच्चे भाग;\n"
            "पाँचों दूत दले सामी, मिला निज सरूप—\n"
            "कहे न किसी से सुख अपना, शांत चुप अनूप!"
        ),
        "poetic_en": (
            "The whole town burns quietly without a visible spark;\n"
            "One rare Gurmukh stayed cool by keeping Truth inside the dark.\n"
            "Crushing five rogue foes to meet his real face, says Saami—\n"
            "He keeps that stainless bliss untold, utterly calm and free."
        ),
        "explanation_hi": "दिखाई न देने वाली वासना-आग से बचकर गुरमुख भीतर के शांत सुख को मौन में संजोए रहता है।",
        "explanation_en": "Escaping invisible inward burning, the Gurmukh guards spotless peace without boasting.",
    },
    {
        "uid": "saami_gurmukh_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 109,
        "pdf_page": 329,
        "variants_note": "clean high-res scan on san_0570.pdf p.329; footnotes gloss nana=varied, tata=five elements",
        "lines_dev": [
            "हिरस अऊं हिरफ़त, जोड़ी ॿधा जीअ सभि,",
            "मनि वेठा मन में, सामी नाना मति,",
            "विरले कंहिं गुरमुख कढी, अण हूंदी कलिमत,",
            "लंघे पंज ई तत, चढ़ियो अलिप अच ते।",
        ],
        "lines_roman": [
            "hirasa aūṁ hirafata, joṛī ɓadhā jīa sabhi,",
            "mani veṭhā mana meṁ, sāmī nānā mati,",
            "virale kaṁhiṁ guramukha kaḍhī, aṇa hūṁdī kalimata,",
            "laṁghe paṁja ī tata, caṛhiyo alipa aca te.",
        ],
        "hi": [
            "लोभ और चालाकी की गाँठ में सभी जीव बँधे हुए हैं,",
            "सामी कहते हैं, अपने मन में वे भाँति-भाँति की मतियाँ सजाए बैठे रहते हैं;",
            "किसी विरले गुरमुख ने ही उस अस्तित्वहीन कल्पना-जाल को बाहर निकाल फेंका,",
            "और पाँचों तत्वों को लाँघकर निर्लेप ऊँचे शिखर पर जा बैठा!",
        ],
        "en": [
            "Greed and clever plotting keep nearly every living soul tied up,",
            "Nursing dozens of conflicting notions indoors, says Saami;",
            "Yet one rare Gurmukh tossed out that unreal chatter—",
            "Stepping past all five elements onto the stainless summit!",
        ],
        "poetic_hi": (
            "लोभ और चालाकी ने, बाँधा सारा लोग,\n"
            "मन में तरह-तरह की मति, पाल रहे संयोग;\n"
            "विरले गुरमुख कलिमत हटा, सामी तन-सुध छोड़—\n"
            "पाँच तत्व लाँघ चढ़ गया, निर्लेप शिखर की ओर!"
        ),
        "poetic_en": (
            "Greed and slick scheming keep every common heart bound tight,\n"
            "Brewing twenty shifting theories indoors through the night.\n"
            "One rare Gurmukh swept phantom chatter out, says Saami, clear—\n"
            "Stepping past all five elements onto the stainless sphere."
        ),
        "explanation_hi": "चालाकी और बहु-मति छोड़कर गुरमुख पाँचों भौतिक तत्वों से ऊपर चेतना के शिखर पर पहुँचता है।",
        "explanation_en": "Dropping schemes and shifting notions lifts the Gurmukh past the five physical elements.",
    },
    {
        "uid": "saami_gurmukh_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 109,
        "pdf_page": 329,
        "variants_note": "clean high-res scan on san_0570.pdf p.329; footnotes gloss astiti=qayam, dhiraj",
        "lines_dev": [
            "सारो जगु वहे, थो अण हूंदी दरियाह में,",
            "समुझे रे सामी चए, अस्थिति कोन रहे,",
            "को गुरमुखु पारि पए, साध संगति जी धीरज सां।",
        ],
        "lines_roman": [
            "sāro jagu vahe, tho aṇa hūṁdī dariyāha meṁ,",
            "samujhe re sāmī cae, astithi kona rahe,",
            "ko guramukhu pāri pae, sādha saṁgati jī dhīraja sāṁ.",
        ],
        "hi": [
            "सारा संसार एक अस्तित्वहीन नदी की धार में बहा जा रहा है,",
            "सामी कहते हैं, बिना समझ-बूझ के कोई स्थिर और अचल नहीं रह पाता;",
            "कोई विरला गुरमुख ही साधु-संगति के धैर्य के सहारे उस पार उतर जाता है!",
        ],
        "en": [
            "The whole crowd keeps drifting down a river that doesn't exist;",
            "Without insight nobody holds steady ground, says Saami—",
            "Only a rare Gurmukh reaches far shore by the calm patience of good company!",
        ],
        "poetic_hi": (
            "सारा जग बहता रहे, झूठी नदी प्रवाह,\n"
            "बिन समझ न ठहरे कहीं, मिले न कोई राह;\n"
            "सामी गुरमुख उतर जाए, साध-संग धीरज से—\n"
            "अचल किनारा पा लिया, शांत सहज रीति से!"
        ),
        "poetic_en": (
            "The whole crowd floats away inside a river made of mist;\n"
            "Without clear sight no standing anchor lasts, says Saami, kissed\n"
            "Only by a rare Gurmukh landing on solid bank at last—\n"
            "Carried across by steady patience where true saints hold fast."
        ),
        "explanation_hi": "सत्संग से प्राप्त धैर्य ही हमें कल्पित संसार-प्रवाह में बहने से रोककर पार उतारता है।",
        "explanation_en": "Patience learned beside saints steadies a seeker to cross the imaginary current.",
    },
    {
        "uid": "saami_gurmukh_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 110,
        "pdf_page": 330,
        "variants_note": "clean high-res scan on san_0570.pdf p.330; footnotes gloss dawa-agni=wildfire, dagadh=bhasm",
        "lines_dev": [
            "सारो जगु साड़े, दावा अगनि दगध कियो,",
            "विरलो को गुरमुखु बचियो, लिनु सां मनु लाड़े,",
            "सामी चढ़ियो सीर ते, सभि लिक लताड़े,",
            "परदो उघाड़े, ॻाल्हि न करे गुझ जी।",
        ],
        "lines_roman": [
            "sāro jagu sāṛe, dāvā agani dagadha kiyo,",
            "viralo ko guramukhu baciyo, linu sāṁ manu lāṛe,",
            "sāmī caṛhiyo sīra te, sabhi lika latāṛe,",
            "parado ughāṛe, g̱ālhi n kare gujha jī.",
        ],
        "hi": [
            "दावानल जैसी तीव्र आग ने सारे संसार को जलाकर भस्म कर दिया है,",
            "कोई विरला गुरमुख ही मन को लगन से जोड़कर बच निकला;",
            "सामी कहते हैं, सारी लकीरें-सीमाएँ लाँघकर वह मुख्य धारा पर चढ़ गया,",
            "और परदा खोलकर भी उस गूढ़ रहस्य का बाज़ार में बखान नहीं करता!",
        ],
        "en": [
            "Wildfire blazed through the whole wide world and scorched it dry to ash;",
            "Only a rare Gurmukh stepped out intact by fastening love tight;",
            "Trampling old ruts, he rode the main midstream, says Saami—",
            "Even after pulling back the veil, he keeps the secret unspoken!",
        ],
        "poetic_hi": (
            "जंगल-अग्नि सी जल उठी, झुलसा सब संसार,\n"
            "विरला गुरमुख बच गया, लगन लगा उस पार;\n"
            "सीमा सारी लाँघ सामी, चढ़ गया गहरी धार—\n"
            "परदा खोल के चुप रहे, कहे न गुप्त विचार!"
        ),
        "poetic_en": (
            "A wildfire swept the crowded earth and turned it ash-gray hot;\n"
            "One rare Gurmukh walked out cool by tying longing taut.\n"
            "Stepping over every rut onto the deepest current—\n"
            "With curtains open, says Saami, his lips stay quiet and reverent."
        ),
        "explanation_hi": "दावानल-सी जलती दुनिया से बचकर गुरमुख पुरानी लकीरें तोड़ता है और गूढ़ सत्य को मौन में रखता है।",
        "explanation_en": "Escaping worldly wildfire, the Gurmukh breaks old ruts and honors the opened secret in silence.",
    },
    {
        "uid": "saami_gurmukh_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 110,
        "pdf_page": 330,
        "variants_note": "clean high-res scan on san_0570.pdf p.330",
        "lines_dev": [
            "सारी वस चली, माया मोह ममत सां,",
            "विरलो को गुरमुखु बचियो, बाणीअ चए बली,",
            "जंहिंखे सुतह सरूप जी, सतिगुर ॻाल्हि सली,",
            "जाणपी सभ भली, कथी करता पुरख जी।",
        ],
        "lines_roman": [
            "sārī vasa calī, māyā moha mamata sāṁ,",
            "viralo ko guramukhu baciyo, bāṇīa cae balī,",
            "jaṁhiṁkhe sutaha sarūpa jī, satigura g̱ālhi salī,",
            "jāṇapī sabha bhalī, kathī karatā purakha jī.",
        ],
        "hi": [
            "सारी दुनिया माया, मोह और ममता के पीछे ही खिंची चली गई,",
            "वाणी कहती है, कोई शूरवीर गुरमुख ही इससे सुरक्षित बच सका—",
            "जिसे सद्गुरु ने स्वयं आत्म-स्वरूप की सच्ची बात बता दी,",
            "तो उसकी बाक़ी सारी चतुराई भूलकर उसे केवल कर्ता-पुरुष ही याद रहा!",
        ],
        "en": [
            "The whole planet marched away behind maya, clinging, and greed;",
            "Only a bold Gurmukh broke free, says the Word—",
            "The one to whom the true Guru whispered the secret of real Being,",
            "Leaving all smart theories behind to speak only of the Creator!",
        ],
        "poetic_hi": (
            "सारी बस्ती चल पड़ी, माया-मोह की चाल,\n"
            "बली गुरमुख बच गया, टूटा ममता-जाल;\n"
            "सद्गुरु ने जब कह दिया, निज सरूप का मर्म—\n"
            "सारी चतुराई भूल गई, कर्ता-पुरुष ही धर्म!"
        ),
        "poetic_en": (
            "Every neighborhood marched off trailing clinging and display;\n"
            "One sturdy Gurmukh stayed unhooked and slipped another way.\n"
            "Once the true Guru whispered plain the core of Being near—\n"
            "Clever chatter slipped aside; only the Maker stayed clear."
        ),
        "explanation_hi": "सद्गुरु का सच्चा संकेत मिलते ही अपनी चतुराई विलीन होती है और बस कर्ता-पुरुष बचता है।",
        "explanation_en": "One genuine whisper from the Guru dissolves smartness until only the Maker remains.",
    },
    {
        "uid": "saami_gurmukh_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 110,
        "pdf_page": 330,
        "variants_note": "clean high-res scan on san_0570.pdf p.330",
        "lines_dev": [
            "भुली वस सारी, सामी अविद्या भरम में,",
            "कोड़नि में को हिकड़ो, गुरमुखु विचारी,",
            "जंहिं मिली साध संगति सां, ममता सभ मारी,",
            "अलिप जी बारी, खोली वेठो ख़ुश थी।",
        ],
        "lines_roman": [
            "bhulī vasa sārī, sāmī avidiyā bharama meṁ,",
            "koṛani meṁ ko hikaṛo, guramukhu vicārī,",
            "jaṁhiṁ milī sādha saṁgati sāṁ, mamatā sabha mārī,",
            "alipa jī bārī, kholī veṭho khush thī.",
        ],
        "hi": [
            "सामी कहते हैं, सारी दुनिया अविद्या और भ्रम में भटककर राह भूल गई,",
            "करोड़ों में कोई एक ही विचारशील गुरमुख निकला—",
            "जिसने साधु-संगति में लगकर सारी ममता मार गिराई,",
            "और अब प्रसन्न होकर निर्लेप प्रभु की खिड़की खोल बैठा है!",
        ],
        "en": [
            "The whole settlement lost its way inside ignorance's fog, says Saami;",
            "Just one thoughtful Gurmukh rose out of ten million—",
            "Who joined saintly company, slew clinging outright,",
            "And now sits beaming wide beside the Stainless One's open window!",
        ],
        "poetic_hi": (
            "सारी बस्ती भूल गई, अविद्या-भ्रम के बीच,\n"
            "करोड़ों में कोई एक गुरमुख, विवेकी और अमीच;\n"
            "साध-संग मिल मार दी, ममता की सब चाल—\n"
            "ख़ुश हो खोली खिड़की उसने, निर्लेप का हाल!"
        ),
        "poetic_en": (
            "The entire village wandered lost in ignorance's haze;\n"
            "One thoughtful Gurmukh in ten million broke clean from the maze.\n"
            "With saints he knocked out clinging flat and swung the casement wide—\n"
            "Sitting happy, says Saami, where stainless breezes glide."
        ),
        "explanation_hi": "ममता समाप्त होते ही साधक निर्लेप चेतना की खिड़की खोलकर प्रसन्नता से जीता है।",
        "explanation_en": "Ending clinging beside saints swings open the cheerful window of spotless awareness.",
    },
    {
        "uid": "saami_gurmukh_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 111,
        "pdf_page": 331,
        "variants_note": "clean high-res scan on san_0570.pdf p.331; footnote 2 glosses nirabanu=spotless",
        "lines_dev": [
            "सभेई उमरां, रुलिना माया मोह में,",
            "विरलो को गुरमुखु रहे, सदा सीतलु निरबाणु,",
            "जंहिंखे आतम गियानु, सामी ॾिनो सतिगुरुअ।",
        ],
        "lines_roman": [
            "sabheī umarāṁ, rulinā māyā moha meṁ,",
            "viralo ko guramukhu rahe, sadā sītalu nirabāṇu,",
            "jaṁhiṁkhe ātama giyānu, sāmī ɗino satigurua.",
        ],
        "hi": [
            "लोग अपनी सारी उम्र माया और मोह में भटकते-रुलते बिता देते हैं,",
            "कोई विरला गुरमुख ही सदा शीतल और निष्कलंक रहता है—",
            "वही जिसे, सामी कहते हैं, सद्गुरु ने स्वयं आत्म-ज्ञान का दान दे दिया!",
        ],
        "en": [
            "Nearly everyone spends a whole lifetime tumbling inside maya's grip;",
            "Only a rare Gurmukh stays forever cool and spotless—",
            "The one whom the true Guru gifted Self-knowledge, says Saami!",
        ],
        "poetic_hi": (
            "सारी उम्र ही रुल गई, माया-मोह के संग,\n"
            "विरला गुरमुख शीतल रहे, निर्मल और अभंग;\n"
            "आतम-ज्ञान का दान जिसे, सामी सद्गुरु दें—\n"
            "हर मौसम शांत-निर्मल, कभी न कोई क्षें!"
        ),
        "poetic_en": (
            "Whole lifetimes roll away bruised inside attachment's net;\n"
            "One rare Gurmukh stays cool and spotless, free of sweat.\n"
            "Handed the gift of Self-knowledge straight from a Guru's palm—\n"
            "Every season finds him, says Saami, utterly clear and calm."
        ),
        "explanation_hi": "सद्गुरु द्वारा दिया आत्म-ज्ञान जीवन भर की भटकन रोककर साधक को सदा शीतल रखता है।",
        "explanation_en": "Self-knowledge from a true Guru ends lifelong tumbling in quiet, spotless coolness.",
    },
    {
        "uid": "saami_gurmukh_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 111,
        "pdf_page": 331,
        "variants_note": "clean high-res scan on san_0570.pdf p.331",
        "lines_dev": [
            "सभुको सदाए, गियानी पंडितु पाण खे,",
            "सामी ॾिसी कूड़को, मुंहु मढ़ीअ पाए,",
            "पाणु कढी को पाण सां, गुरमुखु लिनु लाए,",
            "वेही वजाए, नगारो निरबाण जो।",
        ],
        "lines_roman": [
            "sabhuko sadāe, giyānī paṁḍitu pāṇa khe,",
            "sāmī ɗisī kūṛako, muṁhu maṛhīa pāe,",
            "pāṇu kaḍhī ko pāṇa sāṁ, guramukhu linu lāe,",
            "vehī vajāe, nagāro nirabāṇa jo.",
        ],
        "hi": [
            "हर कोई अपने आपको बड़ा ज्ञानी और पंडित कहलवाता फिरता है,",
            "पर, सामी कहते हैं, इसे खोखला ढोंग देखकर सच्चा साधक कुटिया की ओर मुँह मोड़ लेता है;",
            "अहंकार से स्वयं को निकालकर कोई गुरमुख ही अपने आप में लौ लगाता है,",
            "और शांत बैठकर निर्वाण का विजय-नगाड़ा बजाता है!",
        ],
        "en": [
            "Everyone calls himself a great scholar and pundit these days;",
            "Spotting the hollow show, the wise face the hermitage instead, says Saami—",
            "Pulling ego aside, the rare Gurmukh fixes love upon his true Self,",
            "And sits beating the victorious kettledrum of Nirvana!",
        ],
        "poetic_hi": (
            "सब खुद को कहें पंडित-ज्ञानी, करते कोरी बात,\n"
            "खोखला देख सामी चल दिए, कुटिया की ही बाट;\n"
            "पाण हटा निज पाण से, गुरमुख जोड़े लौ—\n"
            "शांत बैठ बजाता नगाड़ा, निर्वाण की नयी रौ!"
        ),
        "poetic_en": (
            "Every mouth crowns itself scholar and learned sage today;\n"
            "Seeing the sham, one wise soul faces the quiet hut away.\n"
            "Stepping clear of ego to lock love on his own core—\n"
            "He beats Nirvana's kettledrum, says Saami, calm and sure."
        ),
        "explanation_hi": "कोरा पांडित्य छोड़कर भीतर की साधना करना ही निर्वाण का सच्चा नगाड़ा बजाना है।",
        "explanation_en": "Skipping pundit titles to rest inside the Self beats the true kettledrum of Nirvana.",
    },
    {
        "uid": "saami_gurmukh_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 111,
        "pdf_page": 331,
        "variants_note": "clean high-res scan on san_0570.pdf p.331",
        "lines_dev": [
            "वञी गल पियो, सामी सुमुखु गुर जी,",
            "ॾिसी छल माया जो, पारे पथु थियो,",
            "सहजी रमज़ सही करे, कामिल करमु कियो,",
            "वञी तित वियो, जित भरमु भुलाओ नाहिं को।",
        ],
        "lines_roman": [
            "vañī gala piyo, sāmī sumukha gura jī,",
            "ɗisī chala māyā jo, pāre pathu thiyo,",
            "sahajī ramaza sahī kare, kāmila karamu kiyo,",
            "vañī tita viyo, jita bharamu bhulāo nāhiṁ ko.",
        ],
        "hi": [
            "सामी कहते हैं, वह जाकर सीधे गुरु के सम्मुख उनके चरणों में लग गया,",
            "और माया का सारा छल पहचानकर सुरक्षित दूसरी राह पर निकल गया;",
            "सहज ही गूढ़ संकेत को ठीक से पकड़कर उसने पूर्ण कार्य सिद्ध किया,",
            "और वहाँ जा पहुँचा जहाँ किसी प्रकार का भ्रम या भटकाव शेष नहीं रहता!",
        ],
        "en": [
            "He went straight before the Guru and threw himself in surrender, says Saami;",
            "Spotting maya's trick, he stepped cleanly across to the far road;",
            "Nailing the quiet hint effortlessly, he finished the whole task—",
            "Arriving where zero illusion or stray mistake ever shows up!",
        ],
        "poetic_hi": (
            "जाकर गुरु के सम्मुख सामी, लिपट गया निज हाल,\n"
            "माया का छल पहचान कर, छोड़ चला सब जाल;\n"
            "गूढ़ इशारा समझ सहज, साधा काम महान—\n"
            "पहुँचा वहाँ जहाँ भ्रम नहीं, अचल सुस्थिर स्थान!"
        ),
        "poetic_en": (
            "Walking straight up to the Guru, he offered heart and head,\n"
            "Seeing maya's trickery, he took the far road ahead.\n"
            "Catching the clue with easy skill to finish the complete deed—\n"
            "He landed where no fog or slip survives, says Saami, freed."
        ),
        "explanation_hi": "गुरु के संकेत से माया का छल समझ आते ही साधक भ्रम-रहित अंतिम धाम पहुँच जाता है।",
        "explanation_en": "Seeing maya's trick through the Guru's wink lands one past all confusion and slip.",
    },
    {
        "uid": "saami_gurmukh_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 112,
        "pdf_page": 332,
        "variants_note": "clean high-res scan on san_0570.pdf p.332; footnotes gloss shudhu=pavitra, sogu=dukha",
        "lines_dev": [
            "शुधु सेवकु पतीतियो, पूरो गुरु परतीति सां,",
            "तंहिं संसो सोगु अंदर मूं, सामी सभु मिटियो,",
            "सुखी थी लिटियो, वञी सुखपति सेज ते।",
        ],
        "lines_roman": [
            "śudhu sevaku patītiyo, pūro gura paratīti sāṁ,",
            "taṁhiṁ saṁso sogu aṁdara mūṁ, sāmī sabhu miṭiyo,",
            "sukhī thī liṭiyo, vañī sukhapati seja te.",
        ],
        "hi": [
            "निर्मल सेवक ने पूर्ण विश्वास के साथ परिपूर्ण गुरु पर भरोसा कर लिया,",
            "सामी कहते हैं, उसके भीतर से सारा संशय और शोक हमेशा के लिए मिट गया,",
            "और अब वह सुखी होकर आनंद-स्वामी की सेज पर चैन से लेट विश्राम करता है!",
        ],
        "en": [
            "The pure servant placed quiet trust inside a complete Guru,",
            "And watched every doubt and sorrow vanish out of his heart, says Saami—",
            "Stretching out utterly at ease on the Lord of Joy's own bed!",
        ],
        "poetic_hi": (
            "निर्मल सेवक विश्वास से, गुरु से जोड़ा तार,\n"
            "मिट गया भीतर संशय-शोक, सामी दुख अपार;\n"
            "निश्चिंत होकर लेट गया, सुखपति-सेज सुहाय—\n"
            "चैन-शांति में रम रहा, कोई चिंता न सताय!"
        ),
        "poetic_en": (
            "A spotless servant laid full trust upon a rounded guide,\n"
            "And watched each doubt and aching grief melt smoothly from inside.\n"
            "Stretched out happy on joy's own bed, says Saami, light and clear—\n"
            "Not a single restless sigh disturbs him resting here."
        ),
        "explanation_hi": "पूर्ण गुरु पर निश्छल विश्वास रखते ही शोक और संशय मिटकर गहरा आत्मिक विश्राम आ जाता है।",
        "explanation_en": "Honest trust in a true Guru wipes grief clean and brings deep rest.",
    },
    {
        "uid": "saami_gurmukh_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 112,
        "pdf_page": 332,
        "variants_note": "clean high-res scan on san_0570.pdf p.332; footnote 4 glosses suia-pahu=needle's eye",
        "lines_dev": [
            "सामी सुआली, आयो सरनि गुरुअ जी,",
            "बिरदु सुञाणी पांहिंजो, प्रीति गुरुअ पाली,",
            "चढ़ी चेतन रंग जी, लुअं लुअं में लाली,",
            "हाणु न रही ख़ाली, सुईअ पाहू न ॾिसां।",
        ],
        "lines_roman": [
            "sāmī suālī, āyo sarani gurua jī,",
            "biradu suñāṇī pāṁhiṁjo, prīti gurua pālī,",
            "caṛhī cetana raṁga jī, luaṁ luaṁ meṁ lālī,",
            "hāṇu n rahī khālī, suīa pāhū n ɗisāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, एक विनम्र याचक बनकर मैं सद्गुरु की शरण में आया,",
            "गुरु ने अपनी कृपा-मर्यादा पहचानकर मेरी प्रीति का पूरा मान रखा;",
            "अब मेरे रोम-रोम में चैतन्य के रंग की दिव्य लाली चढ़ गई है—",
            "और अब बीच में सुई के नाके जितनी भी ख़ाली जगह मुझे नहीं दिखती!",
        ],
        "en": [
            "I came as a humble beggar to the Guru's refuge, says Saami;",
            "Honoring his own gracious promise, the Guru kept faith with my love;",
            "Now Awareness's bright crimson glow tints every single pore—",
            "Not even the gap of a needle's eye stands empty between us anymore!",
        ],
        "poetic_hi": (
            "याचक बनकर सामी आया, सद्गुरु की ही शरण,\n"
            "बिरद निभाया गुरु ने, किया प्रीति का वरण;\n"
            "चैतन्य-रंग की लाली चढ़ी, रोम-रोम के मांहि—\n"
            "सुई के नाके जितनी भी, दूरी अब कहीं नाहिं!"
        ),
        "poetic_en": (
            "I arrived a humble seeker at the Guru's open door,\n"
            "He kept his gracious vow and nurtured love down to the core.\n"
            "Now crimson Consciousness glows warm in every single pore—\n"
            "Not even a needle's eye of space divides us anymore!"
        ),
        "explanation_hi": "गुरु की कृपा से चैतन्य का रंग इतना गहरा चढ़ता है कि द्वैत का सुई-नाके जितना अंतर भी नहीं बचता।",
        "explanation_en": "Guru-grace tints every pore in Awareness until not even a needle's-eye gap remains.",
    },
    {
        "uid": "saami_gurmukh_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 112,
        "pdf_page": 332,
        "variants_note": "clean high-res scan on san_0570.pdf p.332",
        "lines_dev": [
            "सामी कीन छॾे, सतिगुरू पूरो सिक खे,",
            "जिअं तिअं पाण सां, जोड़े जीअ गॾे,",
            "रातियूं ॾींहां सॾे, रखे लिनु नेणनि में।",
        ],
        "lines_roman": [
            "sāmī kīna chaɗe, satigurū pūro sika khe,",
            "jiaṁ tiaṁ pāṇa sāṁ, joṛe jīa gaɗe,",
            "rātiyūṁ ɗīṁhāṁ saɗe, rakhe linu neṇani meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, पूर्ण सद्गुरु अपने शिष्य के सच्चे प्रेम को कभी नहीं छोड़ते,",
            "वे किसी-न-किसी तरह उसे अपने आप से मिलाकर एक कर ही लेते हैं,",
            "और रात-दिन पुकारते हुए अपनी आँखों की लगन में सदा बसाए रखते हैं!",
        ],
        "en": [
            "A complete Guru never lets go of sincere longing, says Saami—",
            "Somehow or other He draws that heart completely into Himself,",
            "Calling night and day, holding love steady right inside His gaze!",
        ],
        "poetic_hi": (
            "सच्ची सिक न छोड़ते, पूरन सद्गुरु देव,\n"
            "जिस-तिस भाँति जोड़ ही दें, सामी अपनी टेव;\n"
            "रात-दिन पुकार करें, रखें नयन के पास—\n"
            "प्रेमी को पल भर भी न, रहने दें निराश!"
        ),
        "poetic_en": (
            "A complete Guru never drops an honest seeker's thirst,\n"
            "One way or another He reels her home—no soul stays cursed.\n"
            "Calling gently night and day, holding her close in sight—\n"
            "Never leaving yearning hearts, says Saami, lost in night."
        ),
        "explanation_hi": "सद्गुरु सच्ची तड़प का हाथ कभी नहीं छोड़ते; किसी भी बहाने शिष्य को अपने स्वरूप से जोड़ ही लेते हैं।",
        "explanation_en": "True longing is never abandoned; one way or another the Guru gathers the seeker home.",
    },
]
