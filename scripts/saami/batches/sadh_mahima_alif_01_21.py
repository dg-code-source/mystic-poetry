#!/usr/bin/env python3
"""Batch 5.6a: Sadh Mahima (Alif) #1-21 (san_0570.pdf pp.221-227, book pp.1-7).

Launches 10th live chapter 'sadh_mahima' (UID 'saami_ang_10_sadh_mahima', id=10).
Visually proofed from high-resolution san_0570.pdf scans (Vol. 1 Part 2 opening).
"""
from __future__ import annotations

CHAPTER_ID = "sadh_mahima"
CHAPTER_UID = "saami_ang_10_sadh_mahima"

CHAPTER_META = {
    "uid": "saami_ang_10_sadh_mahima",
    "genre": "sadh_mahima",
    "genre_label": "साध महिमा (अलिफ़/बे)",
    "id": 10,
    "title": "साध महिमा प्रकरण: ॾोखी वञाई, ॾुना जीअ जहान जा",
    "theme": "संत की पारस-कृपा, निस्वार्थ उपकार, हृदय के ताले खुलना और सहज अद्वैत (भाग 1, अलिफ़ श्लोक 1–21)",
    "theme_en": "Grace of the Saint, Philosopher's Stone, Unlocking Hearts and Advaita (Part 1, Alif Slokas 1–21)",
    "tags": ["sadh_mahima", "saint", "grace", "advaita", "vedanta", "part-1"],
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 1–7 (PDF pp. 221–227), Sadh Mahima (Alif) #1–21",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (साध महिमा अलिफ़, श्लोक 1–21)\n"
        "1. **निस्वार्थ महापुरुष और शब्द का दीपक (1–6)**: सच्चे साधु बिना किसी स्वार्थ के जगत के दुख हरते हैं और भीतर की अविद्या का अहंकार काटकर प्रत्यक्ष सृष्टिकर्ता को हाथ में सौंप देते हैं।\n"
        "2. **बिना चाबी हृदय के ताले खुलना (7–12)**: साधु न तो विवाद करते हैं न किसी को रोकते हैं; वे भीतर के दर्पण को चमकाकर बिना किसी कुंजी के बंद हृदयों के ताले खोल देते हैं।\n"
        "3. **पारस-स्पर्श, सोनार और प्रेम का मीठा ठग (13–21)**: साधु लोहे को कंचन बना देते हैं, सुनार की तरह जीव को शुद्ध कर जगदीश से जोड़ते हैं, और 'मीठे ठग' बनकर मेरे-तेरे का सारा माल घर से समेट ले जाते हैं।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 1,
        "pdf_page": 221,
        "variants_note": "opens Sadh Mahima (Alif); fn.1 महदि = महा पुरशु (great soul); apparatus: 'पांहिंजो (को, गया)'",
        "lines_dev": [
            "ॾोखी वञाई, ॾुना जीअ जहान जा,",
            "सिको मतलबु पांहिंजी, ॿुधी ॻाल्हाई,",
            "मतलब री को महदि जनु, सामी समुझाई,",
            "ममता मिटाई, निरमलु करे नभ जान।",
        ],
        "lines_roman": [
            "ɗokhī vañāī, ɗunā jīa jahāna jā,",
            "siko matlabu pāṁhiṁjī, ḇudhī g̱ālhāī,",
            "matalaba rī ko mahadi janu, sāmī samujhāī,",
            "mamatā miṭāī, niramalu kare nabha jāna.",
        ],
        "hi": [
            "इस संसार के सारे प्राणी दुख और चिंता से दुखी होकर दिन गँवाते हैं,",
            "हर कोई बस अपने ही स्वार्थ की बात सुनता और बोलता है,",
            "सामी कहते हैं, कोई विरला महापुरुष ही बिना स्वार्थ के सही बात समझाता है,",
            "और ममता मिटाकर हृदय को आकाश जैसा निर्मल कर देता है!",
        ],
        "en": [
            "All creatures of this world wander hurting, wasting days in grief,",
            "Each person speaks and listens strictly for his own private gain;",
            "Only one rare great soul teaches selflessly, says Saami—",
            "Erasing clinging until the heart shines spotless like the open sky!",
        ],
        "poetic_hi": (
            "दुखियारे इस जगत में, सब अपने स्वार्थ में खोय,\n"
            "हर कोई अपनी गरज की ही बात सुने और रोय;\n"
            "बिना गरज कोई महापुरुष, सामी राह दिखाय—\n"
            "ममता मिटा के मन-आँगन, नभ सा निर्मल बनाय!"
        ),
        "poetic_en": (
            "Bruised and grieving through the world, each soul plays its scheme,\n"
            "Listening strictly to its own self-interested dream.\n"
            "One rare saint speaks free of gain, as Saami gently tells—\n"
            "Wiping clinging out until the heart like clear sky swells."
        ),
        "explanation_hi": "संसार में हर रिश्ता गरज से बँधा है; केवल साधु बिना किसी अपेक्षा के मन को आकाश-सा निर्मल करते हैं।",
        "explanation_en": "Worldly chatter chases bargains; only a genuine saint counsels with zero agenda, clearing the sky of the mind.",
    },
    {
        "uid": "saami_sadh_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 1,
        "pdf_page": 221,
        "variants_note": "fn.2 वाच = पढ़हटी, अंधोकारु; apparatus: 'निशान करे सामी समुझे सार (को)', 'कियाऊं पर उपकारु (को)'",
        "lines_dev": [
            "अथी बेशुमारु, साखान सा पुरसनि जूं,",
            "नाना जुगितिनि सां करे, कियाऊं पर उपकारु,",
            "वचनु वाच कढी करे, सामी समुझे सारु,",
            "त अविद्या जो अहंकारु, मिटी वञई मन मूं।",
        ],
        "lines_roman": [
            "athī beśumāru, sākhāna sā purasani jūṁ,",
            "nānā jugitini sāṁ kare, kiyāūṁ para upakāru,",
            "vacanu vāca kaḍhī kare, sāmī samujhe sāru,",
            "ta avidyā jo ahaṁkāru, miṭī vañaī mana mūṁ.",
        ],
        "hi": [
            "संत महापुरुषों की कीर्ति और महिमा अनगिनत है,",
            "अनेक युक्तियों और उपायों से वे दूसरों का निरंतर उपकार करते हैं,",
            "सामी कहते हैं, कोरे शब्दों का अंधेरा हटाकर यदि कोई सार समझ ले,",
            "तो अविद्या का सारा अहंकार उसके मन से पल भर में मिट जाए!",
        ],
        "en": [
            "Countless are the stories and praises of true noble saints,",
            "By varied skillful means they tirelessly serve and uplift others;",
            "Drop hollow book-talk and grasp the essence, says Saami—",
            "And ignorance's pride dissolves straight out of your mind!",
        ],
        "poetic_hi": (
            "संत महापुरुषों की साख तो अगणित, बेशुमार,\n"
            "भाँति-भाँति युक्ति रचकर, करें परोपकार;\n"
            "कोरा पढ़ना-वाचना छोड़, सामी पकड़ो सार—\n"
            "मन से झट मिट जावे, अविद्या का अहंकार!"
        ),
        "poetic_en": (
            "Beyond all counting ring the deeds of noble saints of grace,\n"
            "Using countless quiet ways to mend the human race.\n"
            "Drop loud bookish talk and hold the core, as Saami guides—\n"
            "Ignorance's pride melts straight from where your heart abides."
        ),
        "explanation_hi": "संत अपनी भाषा बदलकर हर साधक को उसी की समझ से जगाते हैं ताकि कोरा अहंकार समाप्त हो जाए।",
        "explanation_en": "Great souls adapt their medicine to every seeker until hollow intellectual pride vanishes.",
    },
    {
        "uid": "saami_sadh_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 1,
        "pdf_page": 221,
        "variants_note": "fn.3 ॻस = रस्तो (path); fn.4 नानत = ॿियाई (duality); apparatus: 'अक़ार (को)'",
        "lines_dev": [
            "जेको हठु हारे, सरनि पए साधूअ जी,",
            "तंहिंखे पियालो प्रिम जो, परची पियारी,",
            "आणी ग़रक़ीअ ॻस में, अचरजु ॾेखारी,",
            "नानत निवारी, सामी चढ़ियो सैर ते।",
        ],
        "lines_roman": [
            "jeko haṭhu hāre, sarani pae sādhūa jī,",
            "taṁhiṁkhe piyālo prima jo, paracī piyārī,",
            "āṇī ġaraqīa g̱asa meṁ, acaraju ɗekhārī,",
            "nānata nivārī, sāmī caṛhiyo saira te.",
        ],
        "hi": [
            "जो कोई अपनी ज़िद छोड़कर सच्चे साधु की शरण में गिर पड़ता है,",
            "उसे साधु प्रसन्न होकर प्रेम का अमर प्याला पिलाते हैं,",
            "गहरे समर्पण के मार्ग में लाकर वे दिव्य अचरज दिखा देते हैं,",
            "और द्वैत-अनेकता मिटाकर, सामी कहते हैं, वह आनंद की ऊँची सैर पर चढ़ जाता है!",
        ],
        "en": [
            "Whoever drops stubbornness and takes shelter at a saint's feet,",
            "Receives gladly from him the brimming cup of divine love;",
            "Led deep onto the path of immersion, he witnesses the wonder—",
            "Cleared of duality, says Saami, he climbs onto the joyful journey!",
        ],
        "poetic_hi": (
            "जो हठ-ज़िद छोड़, साधु की शरण में आ गिरे,\n"
            "प्याला दिव्य प्रेम का, उसे ख़ुश हो साधु पिला दे;\n"
            "गहरी डूब की राह में अचरज दे दिखाय—\n"
            "द्वैत मिटाकर सामी, ऊँची सैर चढ़ जाय!"
        ),
        "poetic_en": (
            "Drop your stubborn fight and kneel before a genuine guide,\n"
            "Gladly will he pour love's cup to warm you deep inside.\n"
            "Down the plunging road of grace he shows a wondrous sight—\n"
            "Past all twoness, says Saami, you ride the open height."
        ),
        "explanation_hi": "हठ छोड़कर शरण में आते ही प्रेम का रस, एकात्म बोध और निश्चिंत विहार एक साथ प्राप्त होते हैं।",
        "explanation_en": "Surrendering stubbornness opens the cup of love, sweeps away duality, and launches carefree inner flight.",
    },
    {
        "uid": "saami_sadh_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 2,
        "pdf_page": 222,
        "variants_note": "clean high-res scan on san_0570.pdf p.222",
        "lines_dev": [
            "साधूअ जो उपकारु, कहड़ो बखियां मुख सां,",
            "फेरी हथु मथे ते, कियाईं सीतलु सारा,",
            "सामी सभु मिटी वियो, अविद्या जो अहंकारु,",
            "साखी सिरजणहारु, वली ॾिनाईं हथ सां।",
        ],
        "lines_roman": [
            "sādhūa jo upakāru, kahaṛo bakhiyāṁ mukha sāṁ,",
            "pherī hathu mathe te, kiyāīṁ sītalu sārā,",
            "sāmī sabhu miṭī viyo, avidyā jo ahaṁkāru,",
            "sākhī sirajaṇahāru, valī ɗināīṁ hatha sāṁ.",
        ],
        "hi": [
            "साधु के उपकार का वर्णन मैं अपने मुख से भला कितना करूँ?",
            "सिर पर स्नेह से हाथ फेरकर उन्होंने मेरा रोम-रोम शीतल कर दिया,",
            "सामी कहते हैं, अविद्या का सारा अहंकार तुरंत मिट गया,",
            "और उन्होंने साक्षात् सृष्टिकर्ता को मानो मेरे हाथ में थमा दिया!",
        ],
        "en": [
            "How could my tongue ever recount the kindness of the saint?",
            "Brushing one gentle hand across my brow, he cooled me wholly;",
            "Every speck of ignorance's pride vanished at once, says Saami—",
            "And he placed the living Creator right into my very hand!",
        ],
        "poetic_hi": (
            "साधु का उपकार मैं किस मुख से गाऊँ आज?\n"
            "माथे पर हाथ फेरकर, शीतल किया समाज;\n"
            "मिटा अविद्या-अहंकार सारा—\n"
            "सामी! रचनहार को हाथ में ला दिया प्यारा!"
        ),
        "poetic_en": (
            "How could words declare the grace a humble saint bestows?\n"
            "One hand upon the forehead cools every burning throe.\n"
            "Ignorance's pride melts down to nothing overnight—\n"
            "The Maker Himself, says Saami, rests right inside your palm in light."
        ),
        "explanation_hi": "गुरु का एक कृपा-स्पर्श जन्मों के ताप को शीतल कर अदृश्य को प्रत्यक्ष अनुभव बना देता है।",
        "explanation_en": "A saint's quiet blessing cools lifetimes of heat and turns the distant Creator into direct presence.",
    },
    {
        "uid": "saami_sadh_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 2,
        "pdf_page": 222,
        "variants_note": "fn.1 आहिनि = सचु (var 'आहि' को); fn.2 सोॻु = ॾुखु; fn.3 अयोॻु = न माणण झेड़ो (unequaled)",
        "lines_dev": [
            "आहिनि पूजण जोॻ, साधू जन संसार में,",
            "कढियो जिनि अंदर मूं, समुझी संसो सोॻु,",
            "साखी सार सरूप थी, भोगिनि भोॻु अयोॻु,",
            "अविद्या कलिपत रोॻु, सामी कतिनि सभ जो।",
        ],
        "lines_roman": [
            "āhini pūjaṇa jog̱a, sādhū jana saṁsāra meṁ,",
            "kaḍhiyo jini aṁdara mūṁ, samujhī saṁso sog̱u,",
            "sākhī sāra sarūpa thī, bhogini bhog̱u ayog̱u,",
            "avidyā kalipata rog̱u, sāmī katinī sabha jo.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु जन वास्तव में पूजने योग्य हैं,",
            "जिन्होंने विवेक से अपने भीतर का सारा संशय और शोक बाहर निकाल दिया,",
            "सार-स्वरूप के प्रत्यक्ष साक्षी होकर वे अद्भुत अखंड आनंद भोगते हैं,",
            "और सामी कहते हैं, सबका कल्पित अविद्या-रोग जड़ से काट देते हैं!",
        ],
        "en": [
            "True saints alone deserve genuine reverence in this world,",
            "Having pulled doubt and sorrow clean out from deep within;",
            "Direct witnesses of pure Being, they savor unmatched bliss—",
            "And slice away, says Saami, everyone's imagined disease of ignorance!",
        ],
        "poetic_hi": (
            "जग में पूजने योग्य हैं सामी, सच्चे साधु-जन,\n"
            "समझ-बूझ निकाला भीतर से, शोक और संसो-पन;\n"
            "सार-सरूप के साक्षी हो, अतुल रस को पाय—\n"
            "अविद्या का कल्पित रोग, सबका काट बहाय!"
        ),
        "poetic_en": (
            "If reverence belongs on earth, it goes to saints alone,\n"
            "Who cleared the grief and tangled doubt deep inside their bone.\n"
            "Witnesses of pure Being, they taste unrivaled joy—\n"
            "And cure, says Saami, the dream-illness that fools deploy."
        ),
        "explanation_hi": "सच्चा संत स्वयं संशय-मुक्त होकर दूसरों की काल्पनिक अविद्या का रोग भी शांत कर देता है।",
        "explanation_en": "Free of doubt inside, genuine saints heal the imagined illness of ignorance wherever they walk.",
    },
    {
        "uid": "saami_sadh_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 2,
        "pdf_page": 222,
        "variants_note": "fn.4 अनिनि = लातानी, अखंड़ (peerless, boundless); fn.5 धीरह = दिलासो (comfort/courage)",
        "lines_dev": [
            "अनिनि उपकारी, साधू जन संसार में,",
            "ॾेई धीरह धरम जी, ममता जिन मारी,",
            "सारी विसु तारी, जोड़ी जहाज़ु भगति जो।",
        ],
        "lines_roman": [
            "anini upakārī, sādhū jana saṁsāra meṁ,",
            "ɗeī dhīraha dharama jī, mamatā jina mārī,",
            "sārī visu tārī, joṛī jahāzu bhagati jo.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु जन अनुपम और असीम उपकारी होते हैं,",
            "धर्म का धैर्य और संबल देकर उन्होंने भीतर की ममता को मार डाला,",
            "भक्ति का सुदृढ़ जहाज़ बनाकर वे समूचे विश्व को भवसागर से पार उतार देते हैं!",
        ],
        "en": [
            "Peerless benefactors are true saints in this world,",
            "Offering steady dharma and comfort, they slew selfish clinging;",
            "Building the sturdy ship of devotion, they ferry the whole world across!",
        ],
        "poetic_hi": (
            "अनुपम परोपकारी हैं सामी, साधु इस संसार,\n"
            "धर्म-धीर दे ममता मारी, रखा न कोई भार;\n"
            "भक्ति का जहाज़ जोड़कर—\n"
            "सारी सृष्टि तार ले गए, भवसागर के पार!"
        ),
        "poetic_en": (
            "Matchless helpers walk this world in saints of quiet grace,\n"
            "Killing clinging with calm strength and courage in its place.\n"
            "Crafting the strong ship of love—\n"
            "They carry sinking souls across the tides to shore above."
        ),
        "explanation_hi": "भक्ति केवल निजी साधना नहीं; संतों की ममता-मुक्त करुणा पूरे संसार को पार लगाने वाला जहाज़ है।",
        "explanation_en": "A saint's unselfish courage turns devotion into a seaworthy vessel big enough for the whole world.",
    },
    {
        "uid": "saami_sadh_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 3,
        "pdf_page": 223,
        "variants_note": "fn.1 वझी = लाहींनि; fn.2 नथिनि = नथ बंधन; apparatus: 'नाम (गया, गर)', 'कथीनि (को)', 'सतीन (को)'",
        "lines_dev": [
            "अकथु था कथिनि, साधू जन संसार में,",
            "जिते न मारगु मन जो, तिते साउ सथिनि,",
            "दया धारी दिल में, सामी सारु ॾसिनि,",
            "वझी नथ नथिनि, ता जिगियासीअ जी जीअ खे।",
        ],
        "lines_roman": [
            "akathu thā kathini, sādhū jana saṁsāra meṁ,",
            "jite na māragu mana jo, tite sāu sathini,",
            "dayā dhārī dila meṁ, sāmī sāru ɗasini,",
            "vajhī natha nathini, tā jigiyāsīa jī jīa khe.",
        ],
        "hi": [
            "इस जगत में साधु जन उस अकथनीय सत्य का भी बखान कर देते हैं,",
            "जहाँ मन की पहुँच भी नहीं, वहाँ की भी सीधी राह दिखाते हैं,",
            "सामी कहते हैं, दिल में करुणा रखकर वे परम सार समझाते हैं,",
            "और जिज्ञासु के उछलते मन को साधकर सही नकेल से थाम देते हैं!",
        ],
        "en": [
            "True saints in this world tell even what lies beyond speech,",
            "Pointing straight where ordinary thinking can never step;",
            "Holding mercy in their hearts, they reveal the essence, says Saami—",
            "Slipping a gentle rein upon the seeker's wild, restless soul!",
        ],
        "poetic_hi": (
            "अकथ कथा भी कह सुनाएं, साधु इस संसार,\n"
            "जहाँ मन की राह रुके, वहाँ दिखा दें पार;\n"
            "दया धरके दिल में सामी, सार देते बताय—\n"
            "जिज्ञासु के मन को नथ डाल, सीधी चाल चलाय!"
        ),
        "poetic_en": (
            "Saints speak cleanly of the Truth past every reaching word,\n"
            "Pointing where the restless mind has neither walked nor heard.\n"
            "Mercy warm inside their chests, they hand the core straight out—\n"
            "Reining in the seeker's mind that used to bolt about."
        ),
        "explanation_hi": "जहाँ तर्क और भाषा थक जाते हैं, वहाँ संत अपनी करुणा से जिज्ञासु के मन को सहज दिशा देते हैं।",
        "explanation_en": "Where thought stops short, saints lend steady reins and compass so restless longing finds home.",
    },
    {
        "uid": "saami_sadh_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 3,
        "pdf_page": 223,
        "variants_note": "apparatus: 'बुझाइनि (गया, को)', 'लखाइनि (को, गया)', 'पाइनि (को, गया)'",
        "lines_dev": [
            "चई बुझाइनि, था साधू हरफ़ु हिसाब जो,",
            "जुगितिनि सां जोड़ी करे, अलखु लखाइनि,",
            "झाती से पाइनि, जे गुरूअ जी ॻस पिया।",
        ],
        "lines_roman": [
            "caī bujhāini, thā sādhū harafu hisāba jo,",
            "jugitini sāṁ joṛī kare, alakhu lakhāini,",
            "jhātī se pāini, je gurūa jī g̱asa piyā.",
        ],
        "hi": [
            "साधु जन जीवन के हिसाब का असली अक्षर बोलकर समझा देते हैं,",
            "सही युक्तियों से जोड़कर वे अलख प्रभु की झलक दिखा देते हैं,",
            "पर भीतर झाँक वही पाते हैं जो सद्गुरु की सच्ची राह पर चल पड़े हैं!",
        ],
        "en": [
            "Saints spell out aloud the exact syllable of life's account,",
            "Joining skillful means together, they show the Unseen directly;",
            "Yet only those walking the Guru's trail catch that inner glimpse!",
        ],
        "poetic_hi": (
            "जीवन के हिसाब का हरफ़, साधु देते समझाय,\n"
            "सही जुगत से जोड़कर, अलख देते दिखलाय;\n"
            "भीतर की झलक पर वही पाय—\n"
            "जो सद्गुरु की सच्ची गली, कदम बढ़ाकर जाय!"
        ),
        "poetic_en": (
            "Saints read out the single letter solving life's account,\n"
            "Pointing with clear craft straight toward the Unseen fount.\n"
            "Yet who peeks through that glowing door?\n"
            "Only those who follow down the Guru's honest floor."
        ),
        "explanation_hi": "संत रास्ता और रहस्य दोनों समझा देते हैं, पर प्रत्यक्ष झलक उसी को मिलती है जो चलकर देखे।",
        "explanation_en": "Saints hand out the password plainly—yet only the pilgrim who steps onto their path gets the peek.",
    },
    {
        "uid": "saami_sadh_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 3,
        "pdf_page": 223,
        "variants_note": "fn.3 मोज़ = चोटी; fn.4 तुड़ = ऊन्हो पाणी; apparatus: 'लहिनि (को, गया)'",
        "lines_dev": [
            "अजाइब आहिनि, आकिल अक़्ल जा धणी,",
            "मोड़ी मोज सुखान जी, ता तुड़ मूं लंघाइनि,",
            "जिते देरो दोस जो, तिते पहुंचाअनि,",
            "री कुंजीअ लाहिनि, कुल्फ़ सभ क़ुलूब जा।",
        ],
        "lines_roman": [
            "ajāiba āhini, ākila aqla jā dhaṇī,",
            "moṛī moja sukhāna jī, tā tuṛa mūṁ laṁghāini,",
            "jite dero dosa jo, tite pahuṁcāani,",
            "rī kuṁjīa lāhini, kulfa sabha qulūba jā.",
        ],
        "hi": [
            "वे बड़े अद्भुत हैं—विवेक और सच्ची बुद्धि के असली मालिक!",
            "सुखों की लहर मोड़कर वे गहरे घाट से पार उतार देते हैं,",
            "जहाँ प्रियतम का डेरा है, ठीक वहीं तक ले जाकर पहुँचा देते हैं,",
            "और बिना किसी चाबी के ही वे सबके दिलों पर पड़े ताले खोल देते हैं!",
        ],
        "en": [
            "Wondrous beyond measure are those true masters of clear wisdom,",
            "Turning aside passing comfort's wave, they ferry souls across the deep ford;",
            "Straight to the Beloved's very camp they bring their pilgrims home—",
            "Opening every lock upon the heart without a single key!",
        ],
        "poetic_hi": (
            "अजब-निराले हैं सामी, सच्ची अक्ल के धणी,\n"
            "सुख की लहर मोड़ गहरे घाट पार उतारें घणी;\n"
            "पहुँचाएं सीधे वहीं जहाँ प्रीतम-डेरा होय—\n"
            "बिन चाबी के सब दिलों के ताले खोलें सोय!"
        ),
        "poetic_en": (
            "Astonishing are those bright souls who own true clarity,\n"
            "Turning pleasant waves aside to guide you through the sea.\n"
            "Straight into the Friend's own camp they bring the weary fleet—\n"
            "Undoing every rusted heart-lock keyless, swift, and sweet."
        ),
        "explanation_hi": "बिना चाबी हृदय का ताला खुल जाना ही सत्संग का असली चमत्कार है—भीतर की गाँठें सहज ढीली पड़ती हैं।",
        "explanation_en": "True wisdom needs no brass key; in saintly presence, rusted locks around the heart pop open on their own.",
    },
    {
        "uid": "saami_sadh_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 4,
        "pdf_page": 224,
        "variants_note": "fn.1 सभु = सुनी (good); fn.2 बाफिनि = वझ गोल्हणु, जोश खाईणि (boil over/boast)",
        "lines_dev": [
            "कंहिं खे कीन झलिनि, साधू सभ करम कों,",
            "सामी वादि विवाद कों, पांहिंजो पाणु पलिनि,",
            "शीशो दिल अंदर जो, महबत सां मलिनि,",
            "अंदर वल वलिनि, बाहर बाफिनि कीनकी।",
        ],
        "lines_roman": [
            "kaṁhiṁ khe kīna jhalini, sādhū sabha karama koṁ,",
            "sāmī vādi vivāda koṁ, pāṁhiṁjo pāṇu palini,",
            "śīśo dila aṁdara jo, mahabata sāṁ malini,",
            "aṁdara vala valini, bāhara bāphini kīnakī.",
        ],
        "hi": [
            "साधु किसी को भी अच्छे-सत्कर्म करने से कभी नहीं रोकते,",
            "सामी कहते हैं, वे तो बस व्यर्थ वाद-विवाद से अपने आप को बचाए रखते हैं,",
            "प्रेम से वे अपने भीतर के हृदय-दर्पण को लगातार चमकाते हैं,",
            "अंदर गहराई में रमे रहते हैं पर बाहर जरा भी भाप या दिखावा नहीं उड़ाते!",
        ],
        "en": [
            "Saints never block anyone from doing wholesome deeds,",
            "They simply keep themselves clear of pointless argument, says Saami;",
            "With gentle love they polish the mirror deep inside the heart—",
            "Churning quietly within, never hissing or boasting outside!",
        ],
        "poetic_hi": (
            "किसी को रोकते नहीं साधु शुभ-करम करने से,\n"
            "बस अपने आप को बचाएँ व्यर्थ बहस-लड़ने से;\n"
            "प्रेम से माँजते रहें भीतर का आईना—\n"
            "अंदर डूबे, बाहर तनिक भाप-दंभ उड़ाएं ना!"
        ),
        "poetic_en": (
            "Saints never halt a fellow soul from doing kindly good,\n"
            "They simply duck out of debates and let pride be withstood.\n"
            "With steady love they rub the mirror gleaming deep inside—\n"
            "Quiet below, zero steam or bragging on the outside."
        ),
        "explanation_hi": "सच्ची साधना शोर नहीं करती—जैसे गहरा पानी शांत बहता है, साधु भीतर चमकते हैं पर बाहर दिखावा नहीं करते।",
        "explanation_en": "Deep water never boils loud; true saints polish the heart silently with zero outward boasting.",
    },
    {
        "uid": "saami_sadh_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 4,
        "pdf_page": 224,
        "variants_note": "clean high-res scan on san_0570.pdf p.224",
        "lines_dev": [
            "अनीत रूप अपार, भगत भारी भगवंत जा,",
            "बुधी भरमु तन जो, भुली सुरति सनियार,",
            "सामी मिलिया सरूप सां, करे मनु निरधार,",
            "तिनड़ा जग जैकार, संतनि सा पुरसनि जा।",
        ],
        "lines_roman": [
            "anīta rūpa apāra, bhagata bhārī bhagavaṁta jā,",
            "budhī bharamu tana jo, bhulī surati saniyāra,",
            "sāmī miliyā sarūpa sāṁ, kare manu niradhāra,",
            "tinaṛā jaga jaikāra, saṁtani sā purasani jā.",
        ],
        "hi": [
            "उस असीम और अविनाशी प्रभु के वे महाभक्त अपार महिमा वाले हैं,",
            "देह का भ्रम समझकर उनकी चेतना सीधे एक ध्येय में जुड़ गई,",
            "सामी कहते हैं, मन को निर्मल-निराधार कर वे परम स्वरूप से मिल गए,",
            "ऐसे संतों और महापुरुषों की सारा जगत जय-जयकार करता है!",
        ],
        "en": [
            "Mighty devotees of the boundless, undivided Lord,",
            "Seeing through the body's myth, their awareness merged straight;",
            "Freeing the mind of every prop, they united with true Being, says Saami—",
            "And the entire world rings with victory praises for those noble saints!",
        ],
        "poetic_hi": (
            "अविनाशी-अपार प्रभु के भारी भगत महान,\n"
            "देह-भरम समझ सुरति जोड़ी सीधी-एकतान;\n"
            "मन निरधार कर मिल गए सामी अपने सरूप—\n"
            "जग करे जयकार उनकी, संत-सापुरस अनूप!"
        ),
        "poetic_en": (
            "Mighty lovers of the Lord past every fence or bound,\n"
            "Seeing past the body's dream, they struck the single sound.\n"
            "Resting propless in pure Being, as Saami sings their fame—\n"
            "All creation raises praise for those noble saints by name."
        ),
        "explanation_hi": "जो मन के सारे बाहरी सहारे छोड़कर एक स्वरूप में टिक जाते हैं, उनकी महक स्वतः संसार में फैल जाती है।",
        "explanation_en": "Dropping every borrowed prop to rest in pure Being wins effortless honor across the world.",
    },
    {
        "uid": "saami_sadh_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 4,
        "pdf_page": 224,
        "variants_note": "apparatus: 'पुरखन पाड़ो (को)', 'थियो (गर, गया)', 'कियो (को)', 'मगन थियो मन में (को)'",
        "lines_dev": [
            "पुरखन जो पाड़ो, अची मिलियो कंहिं पुन ते,",
            "तन कजो पांहिंजे पांद सां, ॾिसी उघाड़ो,",
            "मिटियो सभु अंदर मूं, सामी चई साड़ो,",
            "लोकनि कों लाड़ो, करे मनु मुगनु थियो।",
        ],
        "lines_roman": [
            "purakhana jo pāṛo, acī miliyo kaṁhiṁ puna te,",
            "tana kajo pāṁhiṁje pāṁda sāṁ, ɗisī ughāṛo,",
            "miṭiyo sabhu aṁdara mūṁ, sāmī caī sāṛo,",
            "lokani koṁ lāṛo, kare manu muganu thiyo.",
        ],
        "hi": [
            "किसी पूर्व पुण्य के फल से संतों-महापुरुषों का पड़ोस मिल गया,",
            "मुझे उघड़ा-असहाय देखकर उन्होंने अपने ही आँचल से ढक लिया,",
            "सामी कहते हैं, मेरे भीतर की सारी ईर्ष्या और जलन मिट गई,",
            "संसार की ओर का खिंचाव छोड़कर मेरा मन प्रभु में मगन हो गया!",
        ],
        "en": [
            "By some rare merit I landed in the neighborhood of noble saints,",
            "Seeing me exposed and bare, they covered me with their own cloak;",
            "Every spark of inner envy and burning vanished, says Saami—",
            "Turning away from worldly pull, my heart grew wholly absorbed!",
        ],
        "poetic_hi": (
            "किसी पुण्य-फल से मुझे, संतों का पड़ोस मिला,\n"
            "उघड़ा देख उन्होंने झट, निज-पल्लू से ढक लिया;\n"
            "भीतर की सारी जलन मिटी, सामी हुआ निहाल—\n"
            "दुनिया से मुँह मोड़, मन मगन हुआ हर हाल!"
        ),
        "poetic_en": (
            "By some quiet stroke of grace I moved onto the saints' own street,\n"
            "Seeing me bare, they drew their cloak warm around my feet.\n"
            "Every ember of resentment died out inside my chest—\n"
            "Drifting free of worldly tug, says Saami, my heart found rest."
        ),
        "explanation_hi": "संतों का पड़ोस दोष उजागर कर अपमानित नहीं करता, बल्कि अपने आँचल से ढककर भीतर की जलन शांत कर देता है।",
        "explanation_en": "Real saints never shame your nakedness—they drape their own robe over it until old envy cools.",
    },
    {
        "uid": "saami_sadh_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 5,
        "pdf_page": 225,
        "variants_note": "fn.1 सुकाला = सुखी; fn.2 बाला = बार (children)",
        "lines_dev": [
            "निरमल निराला, साधू जन संसार में,",
            "काणि न कढिनि कंहिं जी, सदा सुकाला,",
            "रता रहनि रंग में, मघनु मतवाला,",
            "बुद्धा अऊं बाला, सामी थिअनि कीनकी।",
        ],
        "lines_roman": [
            "niramala nirālā, sādhū jana saṁsāra meṁ,",
            "kāṇi na kaḍhini kaṁhiṁ jī, sadā sukālā,",
            "ratā rahani raṁga meṁ, maghanu matavālā,",
            "buddhā aūṁ bālā, sāmī thiani kīnakī.",
        ],
        "hi": [
            "इस संसार में साधु जन परम निर्मल और सबसे निराले हैं,",
            "वे किसी का लिहाज़ या डर नहीं करते, सदा आनंद और सुख में रहते हैं,",
            "ईश्वर के प्रेम-रंग में रँगे वे नित्य मगन और मतवाले रहते हैं,",
            "सामी कहते हैं, न वे बूढ़े होते हैं और न बच्चे—वे काल-चक्र से परे हैं!",
        ],
        "en": [
            "Spotless and wonderfully distinct are true saints in this world,",
            "Indebted and fearful toward none, they stay always peaceful and glad;",
            "Steeped deep in divine dye, they walk absorbed and joyfully drunk—",
            "Neither aging old nor childish young, says Saami, ever touches them!",
        ],
        "poetic_hi": (
            "निर्मल और निराले हैं सामी, साधु इस संसार,\n"
            "किसी की काण-डर नहीं रखते, सदा सुखी-आनंदार;\n"
            "रंग में रँगे मतवाले घूमें, न कोई चिंता-भार—\n"
            "बुढ़ापा या बचपना इन्हें, कभी न छूवे एक बार!"
        ),
        "poetic_en": (
            "Spotless and unmistakable, true saints walk through the crowd,\n"
            "Bowing to no anxious fear, serene, unbought, unbowed.\n"
            "Soaked in crimson love they stroll, delighted and complete—\n"
            "Neither gray age nor childhood tug, says Saami, marks their feet."
        ),
        "explanation_hi": "भय-मुक्त मस्ती को न उम्र बाँधती है न दुनिया के नियम; सच्चे संत हर काल में एकरस रहते हैं।",
        "explanation_en": "Fearless joy refuses to age; saints move beyond social pressure and shifting years alike.",
    },
    {
        "uid": "saami_sadh_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 5,
        "pdf_page": 225,
        "variants_note": "apparatus: 'सो साधू सो सतगुरू (को)'",
        "lines_dev": [
            "कुसंगु छॾाई, सोई साधू सतिगुरू,",
            "ॾेई गुण हर भगति जा, अवगुण मिटाई,",
            "अंतरमुखि जोड़ी करे, अविद्या पटु लाही,",
            "सामी लखाई, आतम पदु अखिनि सां।",
        ],
        "lines_roman": [
            "kusaṁgu chaɗāī, soī sādhū satigurū,",
            "ɗeī guṇa hara bhagati jā, avaguṇa miṭāī,",
            "aṁtaramukhi joṛī kare, avidyā paṭu lāhī,",
            "sāmī lakhāī, ātama padu akhini sāṁ.",
        ],
        "hi": [
            "जो बुरी संगत छुड़वा दे, वही सच्चा साधु और सद्गुरु है,",
            "हरि-भक्ति के सद्गुण देकर वह सारे अवगुण मिटा देता है,",
            "चेतना को भीतर जोड़कर वह अविद्या का परदा हटा देता है,",
            "और सामी कहते हैं, आत्म-पद के दर्शन साक्षात् इन्हीं आँखों से करा देता है!",
        ],
        "en": [
            "Whoever breaks you free of bad company is the true saint and Guru,",
            "Giving devotion's noble virtues, he wipes every flaw away;",
            "Turning awareness inward to lift ignorance's heavy veil—",
            "He shows the Self's high state, says Saami, before your very eyes!",
        ],
        "poetic_hi": (
            "जो कुसंग छुड़वा दे, वही सच्चा साधु-सद्गुरु होय,\n"
            "हरि-भक्ति के गुण भरकर, अवगुण सारे धोय;\n"
            "अंतरमुखी जोड़ हटावे अविद्या का परदा घना—\n"
            "आतम-पद प्रत्यक्ष लखावे, सामी आँखें खुलें मना!"
        ),
        "poetic_en": (
            "One who pulls you out of toxic crowds—he is the Guru true,\n"
            "Planting love's clear virtues while scrubbing every flaw in you.\n"
            "Turning gaze indoors to lift the curtain thick and blind—\n"
            "Right before your eyes, says Saami, the Self shines unconfined."
        ),
        "explanation_hi": "सच्चे गुरु की पहली पहचान यही है कि उनकी संगत से बुरी आदतें छूटें और भीतर की आँख खुले।",
        "explanation_en": "Real guidance proves itself fast: old habits drop, virtues grow, and direct awareness replaces blindfolds.",
    },
    {
        "uid": "saami_sadh_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 5,
        "pdf_page": 225,
        "variants_note": "fn.3 नाना = जुदा जुदा (separate); note: line 2 absent in printed witness 'वड़िमल'",
        "lines_dev": [
            "केॾी वॾाई, बखियां संत दयाल जी,",
            "मिली जंहिं मरुद सां, अनीत मति आई,",
            "सामी समाई, नाना सभु निरबाण में।",
        ],
        "lines_roman": [
            "keɗī vaɗāī, bakhiyāṁ saṁta dayāla jī,",
            "milī jaṁhiṁ maruda sāṁ, anīta mati āī,",
            "sāmī samāī, nānā sabhu nirabāṇa meṁ.",
        ],
        "hi": [
            "उन दयालु संतों की महिमा भला मैं कितनी बखान करूँ?",
            "जिन समर्थ महापुरुषों से मिलकर अखंड और असीम बुद्धि जाग उठती है,",
            "सामी कहते हैं, और संसार की सारी अनेकता निर्वाण में विलीन हो जाती है!",
        ],
        "en": [
            "How vast a greatness can I sing of the compassionate saints?",
            "Meeting those valiant souls awakens unbounded, undivided wisdom—",
            "And all worldly multiplicity, says Saami, melts straight into Nirvana!",
        ],
        "poetic_hi": (
            "दयालु संत की महिमा, कहो कितनी करूँ बखान?\n"
            "जिस वीर-पुरुष से मिलते ही जागे अखंड ज्ञान;\n"
            "सामी! तब सारी अनेकता—\n"
            "घुलकर एक निर्वाण में, पावे परम निधान!"
        ),
        "poetic_en": (
            "How high can praise ascend for compassionate, gentle saints?\n"
            "One hour beside those fearless souls wakes sight beyond constraints.\n"
            "Then every split and fragment—\n"
            "Dissolves, says Saami, quiet into nirvana's pure embrace."
        ),
        "explanation_hi": "दयालु संत की संगति से बिखरी हुई दृष्टि सिमटकर एक अखंड निर्वाण में शांत हो जाती है।",
        "explanation_en": "Compassion meets courage in the true saint, gathering fragmented minds into seamless nirvana.",
    },
    {
        "uid": "saami_sadh_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 6,
        "pdf_page": 226,
        "variants_note": "fn.1 कंचनु = सोन (gold); apparatus: 'वियो (को)'",
        "lines_dev": [
            "मिलियो साधू जनु, अंदर अविद्या न रहे,",
            "लोहो पारस सां लगी, सहजे थियो कंचनु,",
            "मिटी वियो मन मूं, सामी सभु मननु,",
            "आतम पदु अननु, पाई परुचो पाण में।",
        ],
        "lines_roman": [
            "miliyo sādhū janu, aṁdara avidyā na rahe,",
            "loho pārasa sāṁ lagī, sahaje thiyo kaṁcanu,",
            "miṭī viyo mana mūṁ, sāmī sabhu mananu,",
            "ātama padu ananu, pāī paruco pāṇa meṁ.",
        ],
        "hi": [
            "जब सच्चा साधु मिल जाता है, तो भीतर अविद्या का नामोनिशान नहीं रहता,",
            "जैसे लोहा पारस पत्थर को छूते ही सहज ही खरा सोना बन जाता है!",
            "सामी कहते हैं, मन से सारी व्यर्थ कल्पनाएँ और मान्यताएँ मिट जाती हैं,",
            "और अद्वितीय आत्म-पद पाकर साधक अपने ही भीतर संतुष्ट हो जाता है!",
        ],
        "en": [
            "Once you meet a genuine saint, zero ignorance can survive indoors,",
            "Just like iron touching the philosopher's stone turns effortlessly into gold;",
            "All restless mental imagining vanishes cleanly, says Saami—",
            "Attaining the matchless Self, he rests wholly content inside himself!",
        ],
        "poetic_hi": (
            "सच्चा साधु मिल जावे, अविद्या कहीं न ठहरे,\n"
            "लोहा पारस छूते ही, सहज कंचन बन निखरे;\n"
            "मन की सारी कल्पना मिटी, सामी हुआ निहाल—\n"
            "अनूठा आतम-पद पाकर, अपने आप खुशहाल!"
        ),
        "poetic_en": (
            "Meet one real saint and darkness loses every hold inside,\n"
            "Like iron brushed by touchstone turns pure gold without a stride.\n"
            "All anxious guessing empties out, as Saami sings at peace—\n"
            "Finding the peerless Self within, all outside chases cease."
        ),
        "explanation_hi": "पारस लोहे को अपनी चमक देता है; साधु-संग बिना झगड़े या जबरदस्ती के ही जीवन को स्वर्ण बना देता है।",
        "explanation_en": "Just as the touchstone converts iron silently, genuine company transforms the heart without harsh force.",
    },
    {
        "uid": "saami_sadh_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 6,
        "pdf_page": 226,
        "variants_note": "fn.2 जड़िआईनि = मिलाईनि (joined/soldered); apparatus: 'जोड़िआईनि (को)'",
        "lines_dev": [
            "साधूअ सोनारी, बगो जेअं सचो कियो,",
            "जड़िआईनि जगदीस सां, नानत निवारी,",
            "तनु तनु सभु तारी, सामी छॾिआईनि छिन में।",
        ],
        "lines_roman": [
            "sādhūa sonārī, bago jeaṁ saco kiyo,",
            "jaṛiāīni jagadīsa sāṁ, nānata nivārī,",
            "tanu tanu sabhu tārī, sāmī chaɗiāīni china meṁ.",
        ],
        "hi": [
            "सुनार की भाँति साधु ने मुझे धो-परखकर सच्चा और उजला बना दिया,",
            "अनेकता का खोट हटाकर सीधे जगत के स्वामी से जोड़ दिया,",
            "सामी कहते हैं, एक-एक दाग और मैल को उन्होंने पल भर में तारकर छुड़ा दिया!",
        ],
        "en": [
            "Like a master goldsmith, the saint refined me bright and genuine,",
            "Clearing out multiplicity, he soldered me straight to the Lord of the world;",
            "Stripping away flaw after flaw, says Saami, he set me gleaming in a blink!",
        ],
        "poetic_hi": (
            "साधु-सुनार ने परखकर, उजला-खरा बनाया,\n"
            "नानापन सब छाँट के, जगदीश संग जड़ाय;\n"
            "एक-एक दाग़-खोट तार—\n"
            "सामी! छिन में सब मैल छुड़ा दिया यार!"
        ),
        "poetic_en": (
            "Like a skilled goldsmith, the saint burned all the slag away,\n"
            "Soldering my pure metal to the Lord without delay.\n"
            "Stripping tarnish thread by thread—\n"
            "In one single flash, says Saami, pure gleam shone instead."
        ),
        "explanation_hi": "संत उस निपुण सुनार की तरह हैं जो ताप देकर कचरा अलग करते हैं और जीव को ईश्वर से जड़ देते हैं।",
        "explanation_en": "A wise teacher refines character like fine gold so the soul fuses seamlessly back with its Source.",
    },
    {
        "uid": "saami_sadh_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 6,
        "pdf_page": 226,
        "variants_note": "fn.3 दिरगु = वॾो (mighty/grand); fn.4 अमलु = नशो अफीम (intoxicating elixir); apparatus: 'घर में (गर)'",
        "lines_dev": [
            "ठगु दिरगु आयो, साधू थी संसार में,",
            "तंहिं सामी जोड़ी जीअ खे, तनु जादू लायो,",
            "अमलु पियारी अनीत, तनु मनु भुलायो,",
            "पांहिंजो परायो, मालु मिड़ी वियो घर मूं।",
        ],
        "lines_roman": [
            "ṭhagu diragu āyo, sādhū thī saṁsāra meṁ,",
            "taṁhiṁ sāmī joṛī jīa khe, tanu jādū lāyo,",
            "amalu piyārī anīta, tanu manu bhulāyo,",
            "pāṁhiṁjo parāyo, mālu miṛī viyo ghara mūṁ.",
        ],
        "hi": [
            "संसार में साधु के वेश में एक बड़ा ही निराला महा-ठग चला आया!",
            "सामी कहते हैं, उसने जीव के प्राणों पर ऐसा जादू चलाया,",
            "अखंड प्रेम का ऐसा नशा पिलाया कि तन-मन की सुध ही भुला दी,",
            "और मेरे-तेरे का सारा माल घर से समेटकर साफ़ कर दिया!",
        ],
        "en": [
            "A grand mystic trickster stepped into the world disguised as a saint!",
            "Casting an uncanny spell straight on the living soul, says Saami,",
            "He poured the endless elixir until body and mind were forgotten—",
            "And swept both 'mine' and 'yours' cleanly out of the house!",
        ],
        "poetic_hi": (
            "जग में साधु बन आया, एक अजब भारी ठग यार!\n"
            "जीअ पे ऐसा जादू डाला, खींच लिया सब भार;\n"
            "अखंड नशा पिलाकर सुध-बुध दी बिसराय—\n"
            "अपना-पराया माल सारा, घर से लूट ले जाय!"
        ),
        "poetic_en": (
            "A master thief walked in disguise, wearing a saintly gown!\n"
            "He spun a spell across my breath and flipped my pride upside down.\n"
            "One sip of endless potion left body and mind erased—\n"
            "Both 'mine' and 'yours,' says Saami, got swept cleanly from the place!"
        ),
        "explanation_hi": "कितना मधुर विनोद है—संत वह 'दिव्य ठग' है जो हमें हमारा ही अहं-भरा सामान लूटकर हल्का कर देता है।",
        "explanation_en": "Playful Sufi-Vedantic irony: the saint is the kindest burglar alive, stealing 'mine' and 'yours' until your house is light.",
    },
    {
        "uid": "saami_sadh_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 7,
        "pdf_page": 227,
        "variants_note": "fn.1 दुरलभु = अनलभु (rare/hard to win); fn.2 कंचनु = सोनो (gold)",
        "lines_dev": [
            "महान दुरलभु दरसनु, साधू जन सापुरस जो,",
            "सामी मिली तंहिंखे, जंहिंते पिरी थी परसनु,",
            "तनु मनु सभु कंचनु, करे कलिप कढी करे।",
        ],
        "lines_roman": [
            "mahāna duralabhu darasanu, sādhū jana sāpurasa jo,",
            "sāmī milī taṁhiṁkhe, jaṁhiṁte pirī thī parasanu,",
            "tanu manu sabhu kaṁcanu, kare kalipa kaḍhī kare.",
        ],
        "hi": [
            "संत महापुरुषों के दर्शन वास्तव में अत्यंत दुर्लभ हैं,",
            "सामी कहते हैं, यह सौभाग्य उसी को मिलता है जिस पर प्रियतम प्रसन्न हों,",
            "वे भीतर की सारी कल्पना निकालकर तन-मन को खरा सोना बना देते हैं!",
        ],
        "en": [
            "Exceedingly rare is the living sight of a noble saint,",
            "Given only to the one whom the Beloved favors gladly, says Saami;",
            "Pulling out every false imagining, he turns body and mind pure gold!",
        ],
        "poetic_hi": (
            "अति दुर्लभ है दरसन सामी, संत-महापुरस का,\n"
            "मिलता उसी को जिस पर होय मेहर प्रीतम का;\n"
            "मन की कल्पना बाहर काट—\n"
            "तन-मन सारा कंचन कर दें, क्षण भर में बदल बाट!"
        ),
        "poetic_en": (
            "Scarce beyond gems on earth stands meeting a noble soul,\n"
            "Reserved for those the Beloved smiles on and makes whole.\n"
            "Plucking illusions cleanly out—\n"
            "They turn body and mind pure gold past every doubt."
        ),
        "explanation_hi": "संत के दर्शन कृपा से ही मिलते हैं और वे कल्पना का कचरा साफ कर जीवन को शुद्ध स्वर्ण बना देते हैं।",
        "explanation_en": "Meeting a real saint is pure grace; they strip away fantasy until body and mind shine like gold.",
    },
    {
        "uid": "saami_sadh_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 7,
        "pdf_page": 227,
        "variants_note": "apparatus: 'तॾहीं (गया, को)', 'इश्क़ (को, गया)', 'मंझों ख़्वाब (गर)', 'लाई मन (को)', 'जॾहीं (को, गया)'",
        "lines_dev": [
            "साधूअ कियो सइयो, लधी आशिकु मुकाईनि एलची,",
            "मंझहीं ख्वाब ख़ियाल जी, तंहिं जोड़ी जॻायो,",
            "मिलाई महबूब सां, सभु संसो चुकायो,",
            "जॾी सूरजु सिर आयो, तॾी अंधारो अठी वियो।",
        ],
        "lines_roman": [
            "sādhūa kiyo saiyo, ladhī āśiku mukāīni elacī,",
            "maṁjhahīṁ khvāba khiyāla jī, taṁhiṁ joṛī jag̱āyo,",
            "milāī mahabūba sāṁ, sabhu saṁso cukāyo,",
            "jaɗī sūraju sira āyo, taɗī aṁdhāro aṭhī viyo.",
        ],
        "hi": [
            "साधु ने करुणा कर प्रयास किया और सच्चा आशिक मानो दूत बनकर आ पहुँचा,",
            "कल्पना और स्वप्न के बीच से उसने झकझोरकर जगा दिया,",
            "प्रियतम से मिलाकर उसने सारा संशय हमेशा के लिए चुका दिया—",
            "जब ज्ञान का सूरज सिर पर आया तो अंधेरा स्वयं ही उठकर भाग गया!",
        ],
        "en": [
            "The saint stepped in as a loving messenger dispatched to the seeker,",
            "Shaking him sharply awake right out of daydream and slumber;",
            "Joining him to the Beloved, he settled every debt of doubt—",
            "Once the sun stood overhead, darkness packed up and fled!",
        ],
        "poetic_hi": (
            "साधु ने कृपा-प्रयास किया, दूत बनकर आ जगाया,\n"
            "ख़्वाब-ख़ियाल की नींद तोड़, सही राह पे लाया;\n"
            "महबूब मिला सारा संसो चुकाया, सामी देखा भोर—\n"
            "सिर पर सूरज चमका जब, अंधियारा भागा छोड़!"
        ),
        "poetic_en": (
            "Grace sent the saint as courier to knock upon my door,\n"
            "Shaking me straight from wandering dreams onto the waking floor.\n"
            "Joining me to the Beloved, every debt of doubt was paid—\n"
            "When noon stood overhead, says Saami, night ran off afraid."
        ),
        "explanation_hi": "अज्ञान से लड़ना नहीं पड़ता; जैसे सूरज चढ़ते ही अंधेरा भाग जाता है, गुरु-कृपा स्वतः संशय मिटा देती है।",
        "explanation_en": "You never fight shadows with sticks; when the saint lifts the sun overhead, darkness simply packs its bags.",
    },
    {
        "uid": "saami_sadh_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Sadh Mahima (Alif)",
        "book_page": 7,
        "pdf_page": 227,
        "variants_note": "clean high-res scan on san_0570.pdf p.227",
        "lines_dev": [
            "रूह ॾिनो रेलो, लगी सिक सरूप जी,",
            "मिली महद जननि सां, थिएड़ो मनु चेलो,",
            "तन ॾेखारियो डेल में, मिलियो अकेलो,",
            "मिली रि मेलो, सामी थियो सरूप सां।",
        ],
        "lines_roman": [
            "rūha ɗino relo, lagī sika sarūpa jī,",
            "milī mahada janani sāṁ, thieṛo manu celo,",
            "tana ɗekhāriyo ḍela meṁ, miliyo akelo,",
            "milī ri melo, sāmī thiyo sarūpa sāṁ.",
        ],
        "hi": [
            "आत्मा ने ऐसी उमंग की बाढ़ दी कि स्वरूप से मिलने की तीव्र लगन जाग उठी,",
            "महापुरुषों से मिलते ही यह चंचल मन विनम्र शिष्य बन गया,",
            "इसी देह के भीतर उन्होंने उस एक अद्वितीय सत्ता के दर्शन करा दिए,",
            "सामी कहते हैं, बिना किसी बाहरी भीड़ या मेले के ही स्वरूप से मिलन हो गया!",
        ],
        "en": [
            "Spirit sent a rushing tide, igniting deep longing for true Being,",
            "Meeting those noble souls, the wild mind grew a quiet disciple;",
            "Right inside this body they showed the Alone One shining—",
            "With zero outward crowd or fair, says Saami, union was complete!",
        ],
        "poetic_hi": (
            "रूह में ऐसा रेला उठा, लगी लगन सरूप की,\n"
            "संतों के संग मिल, मन बना चेला अनूप ही;\n"
            "इसी काया के भीतर उन्होंने दिखाया एक अकेला—\n"
            "सामी! बिन बाहर के मेले, हो गया पूरा मेला!"
        ),
        "poetic_en": (
            "A rushing tide broke in the soul, longing to see the True,\n"
            "Beside the saints my restless mind bowed like a pupil new.\n"
            "Right inside this mortal frame they showed the One alone—\n"
            "With zero fair or crowd, says Saami, union was my own."
        ),
        "explanation_hi": "भीड़भाड़ और बाहरी मेलों की आवश्यकता नहीं; मन के शिष्य बनते ही देह के भीतर ही अकेले प्रभु से मिलन हो जाता है।",
        "explanation_en": "No festival crowd is needed—the moment mind sits still like a pupil, the Lone One meets you indoors.",
    },
]
