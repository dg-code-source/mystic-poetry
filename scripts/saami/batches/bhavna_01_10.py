#!/usr/bin/env python3
"""Batch 5.5c: Bhavna (Alif #1-2 & Be #1-8 — complete chapter, 10/10 slokas).

Launches 9th live chapter 'bhavna' (UID 'saami_ang_09_bhavna', id=9) from
san_0570.pdf pp.216-219 (book pp.201-204).
"""
from __future__ import annotations

CHAPTER_ID = "bhavna"
CHAPTER_UID = "saami_ang_09_bhavna"

CHAPTER_META: dict = {
    "uid": "saami_ang_09_bhavna",
    "genre": "bhavna",
    "genre_label": "भावना (अलिफ़/बे)",
    "id": 9,
    "title": "भावना प्रकरण: सभ खे ॾई फलु, सामी पांहिंजी भावना",
    "theme": "मन की धारणा, समदर्शी भावना, भाव-जगत से मुक्ति और आत्म-साक्षात्कार (भाग 1, 10/10 सम्पूर्ण)",
    "theme_en": "Attitude, Mental Framing, Equanimity and Self-Realization (Part 1, Complete 10/10)",
    "tags": ["bhavna", "attitude", "equanimity", "advaita", "vedanta", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 201–204 (PDF pp. 216–219), Bhavna (Alif #1–2 & Be #1–8, 10/10 complete)",
    "commentary": (
        "भावना (दृष्टिकोण और मानसिक धारणा) प्रकरण के दसों श्लोकों में संत सामी दिखाते हैं कि मनुष्य की समूची दुनिया—"
        "सुख-दुख, अमीर-मज़दूर, पाप-पुण्य, गुरु-चेला और यहाँ तक कि स्वर्ग-नरक—उसकी अपनी ही 'भावना' (मानसिक कल्पना) "
        "से बनती और मिटती है। निर्मल साधु-संग में यह धारणा शुद्ध होकर पूर्ण आत्मा का दर्पण बन जाती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_bhavna_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Bhavna (Alif)",
        "book_page": 201,
        "pdf_page": 216,
        "variants_note": "fn.1 भावना = नीयति (intention); apparatus: 'नियाउ करे निरमल हाज़िर शीशो हथ ले (को)'",
        "lines_dev": [
            "सभ खे ॾई फलु, सामी पांहिंजी भावना,",
            "चवनि वेद पुराण ता, इहा ॻाल्हि असुलु,",
            "ॾिनाऊं करे निरमलु, हाज़िरु शीशो हथ में।",
        ],
        "lines_roman": [
            "sabha khe ɗaī phalu, sāmī pāṁhiṁjī bhāvanā,",
            "cavani veda purāṇa tā, ihā g̱ālhi asulu,",
            "ɗināūṁ kare niramalu, hāziru śīśo hatha meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, हर किसी को अपनी ही भावना के अनुसार फल मिलता है,",
            "वेद और पुराण भी यही मूल सच्चाई कहकर सुनाते हैं,",
            "उन्होंने तो इसे साफ़-निर्मल करके मानो तैयार दर्पण हाथ में सौंप दिया है!",
        ],
        "en": [
            "To everyone, says Saami, his own inner attitude bears its matching fruit,",
            "This fundamental truth the Vedas and Puranas declare aloud;",
            "Polishing it spotless, they handed the clear mirror right into your hand!",
        ],
        "poetic_hi": (
            "सबको फल देती है सामी, अपनी ही भावना,\n"
            "वेद-पुराण भी कह गए, यही मूल बात सुनो ना;\n"
            "साफ़-चमकता दर्पण मानो—\n"
            "संतों ने सीधा लाकर, तेरे हाथ में रखा!"
        ),
        "poetic_en": (
            "Every soul reaps fruit shaped straight by its own thought,\n"
            "This root truth the Vedas and Puranas long have taught.\n"
            "Polished bright and crystal clean—\n"
            "A ready mirror sits right in your hand to be seen."
        ),
        "explanation_hi": "संसार के व्यवहार में हमें अक्सर बाहरी दुनिया नहीं, बल्कि अपनी ही भावना का दर्पण दिखाई देता है।",
        "explanation_en": "Scriptures do not mystify life; they hand you a clean mirror showing your own mindset returning as fruit.",
    },
    {
        "uid": "saami_bhavna_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Bhavna (Alif)",
        "book_page": 201,
        "pdf_page": 216,
        "variants_note": "fn.2 खीपाड़ो = खोट (deceit/blemish); apparatus: 'पांहिंजी (गया)', 'तूं कढि खीपाड़ो (को)'",
        "lines_dev": [
            "भावना ॾई भाड़ो, सभकंहिं खे पांहिंजो,",
            "समुझि ॾिसु सामी चए, कढि खीपाड़ो,",
            "साझरु सुपिरिनि ॾी, करि लिउ सचीअ लाड़ो,",
            "अहड़ो ॾिहाड़ो, मोटी ईंदअ कीनकी।",
        ],
        "lines_roman": [
            "bhāvanā ɗaī bhāṛo, sabhakaṁhiṁ khe pāṁhiṁjo,",
            "samujhi ɗisu sāmī cae, kaḍhi khīpāṛo,",
            "sājharu supirini ɗī, kari liu sacīa lāṛo,",
            "ahaṛo ɗihāṛo, moṭī īṁdaa kīnakī.",
        ],
        "hi": [
            "भावना हर प्राणी को उसका उचित प्रतिफल (भाड़ा) स्वयं चुकाती है,",
            "सामी कहते हैं, समझकर अपने मन की सारी खोट बाहर निकाल दो,",
            "सवेरे ही प्रियतम की ओर सच्ची लगन और स्नेह का रुख मोड़ो—",
            "ऐसा अनमोल दिन फिर लौटकर आने वाला नहीं है!",
        ],
        "en": [
            "Inner attitude pays every person his own matching wage,",
            "Look carefully, says Saami, and root out every hidden blemish;",
            "At dawn turn genuine longing warmly toward the Beloved—",
            "Such a precious day will never circle back again!",
        ],
        "poetic_hi": (
            "भावना सबको सामी, अपना भाड़ा देय,\n"
            "समझ-बूझ मन की खोट सारी बाहर लेय;\n"
            "भोर होते ही प्रीतम की ओर मोड़ सच्ची डोर—\n"
            "ऐसा अनमोल दिन फिर कभी न आवे और!"
        ),
        "poetic_en": (
            "Attitude pays every heart the exact wage it earned,\n"
            "Scour deceit out cleanly once the lesson has been learned.\n"
            "Early in the morning bend true longing toward the Lord—\n"
            "Such a golden day, says Saami, never rolls forward once more."
        ),
        "explanation_hi": "समय रहते मन की खोट निकालकर प्रभु की ओर मुड़ जाना ही आज के दिन का सच्चा सदुपयोग है।",
        "explanation_en": "Clear out deceit today and bend your morning toward the Beloved—lost days never pay a refund.",
    },
    {
        "uid": "saami_bhavna_be_001",
        "sloka_num": 3,
        "orig_sloka_num": 1,
        "sub_section": "Bhavna (Be)",
        "book_page": 202,
        "pdf_page": 217,
        "variants_note": "fn.1 आचारजु = उस्तादु; fn.2 भरता = मड़सु; fn.3 पूतु = पुटु; fn.4 कपूतु = कुपुटु; fn.5 सूतु = ततु; fn.6 भाॻवतनि = भगवान खे ॼाणंदड़नि",
        "lines_dev": [
            "भावना करे भूतु, राकसु, मानुखु, देवता,",
            "भावना भगतु गिआनी, आचारजु अवधूतु,",
            "भावना भरता इसतिरी, गुरू चेलो, पूतु कपूतु,",
            "सामी सभ जो सूतु, भाॻवतनि भावना चए।",
        ],
        "lines_roman": [
            "bhāvanā kare bhūtu, rākasu, mānukhu, devatā,",
            "bhāvanā bhagatu giānī, ācāraju avadhūtu,",
            "bhāvanā bharatā isatirī, gurū celo, pūtu kapūtu,",
            "sāmī sabha jo sūtu, bhāg̱avatani bhāvanā cae.",
        ],
        "hi": [
            "भावना ही किसी को भूत, राक्षस, मनुष्य या देवता बनाती है,",
            "भावना ही भक्त, ज्ञानी, आचार्य और अवधूत के रूप गढ़ती है,",
            "भावना से ही पति-पत्नी, गुरु-चेला, सुपुत्र और कुपुत्र के रिश्ते बनते हैं,",
            "सामी कहते हैं, ईश्वर-ज्ञानी जनों ने इसी भावना को सबका मूल सूत्र कहा है!",
        ],
        "en": [
            "Attitude crafts ghost, demon, human, and shining god alike,",
            "Attitude shapes devotee, sage, teacher, and free ascetic;",
            "Attitude casts husband, wife, guru, pupil, worthy son, and wayward child—",
            "Knowers of God, says Saami, call attitude the hidden thread behind all!",
        ],
        "poetic_hi": (
            "भावना से भूत-राक्षस, मानव और देवता होय,\n"
            "भावना से भक्त-ग्यानी, गुरु-अवधूत सोय;\n"
            "पति-पत्नी, गुरु-चेला, पूत-कपूत यही गढ़े—\n"
            "सामी! भागवतों ने इसी को सबका मूल सूत्र पढ़े!"
        ),
        "poetic_en": (
            "Mindset shapes the ghost, the demon, mortal, and the god,\n"
            "Mindset draws the mystic, sage, and wanderer on the road.\n"
            "Spouse and guru, loyal child or rebel on the floor—\n"
            "God-knowers name this single thread, says Saami, as the core."
        ),
        "explanation_hi": "हर पद, रिश्ता और भूमिका मन की अपनी रचना है; इस मूल धागे को देख लेना ही विवेक है।",
        "explanation_en": "Every role—saint or demon, teacher or pupil—hangs on the single thread of mental framing.",
    },
    {
        "uid": "saami_bhavna_be_002",
        "sloka_num": 4,
        "orig_sloka_num": 2,
        "sub_section": "Bhavna (Be)",
        "book_page": 202,
        "pdf_page": 217,
        "variants_note": "fn.7 रोसु राड़ो = झगड़णु ऐं रड़णु (quarrel and shouting)",
        "lines_dev": [
            "भावना ॾई भाड़ो, सभकंहिं खे पांहिंजो,",
            "समुझि ॾिसु सामी चए, छॾी रोसु राड़ो,",
            "साझरु करि साईंअ ॾी, लिव सचीअ लाड़ो,",
            "अहड़ो ॾिहाड़ो, मोटी ईंदअ कीनकी।",
        ],
        "lines_roman": [
            "bhāvanā ɗaī bhāṛo, sabhakaṁhiṁ khe pāṁhiṁjo,",
            "samujhi ɗisu sāmī cae, chaɗī rosu rāṛo,",
            "sājharu kari sāīṁa ɗī, liva sacīa lāṛo,",
            "ahaṛo ɗihāṛo, moṭī īṁdaa kīnakī.",
        ],
        "hi": [
            "भावना सबको अपने-अपने किए का ठीक भाड़ा चुका देती है,",
            "सामी कहते हैं, समझकर क्रोध और झगड़े-टंटे को छोड़ दो,",
            "सवेरे ही साईं की ओर सच्ची प्रीति और लगन लगाओ—",
            "ऐसा सुअवसर वाला दिन फिर लौटकर नहीं आता!",
        ],
        "en": [
            "Inner attitude settles every person's exact wage,",
            "Watch wisely, says Saami, dropping anger and noisy quarrels;",
            "Early in the day lean steady love toward the Lord—",
            "Such a bright day of opportunity will never come again!",
        ],
        "poetic_hi": (
            "भावना सबको देती अपना-अपना हिसाब-भाड़ा,\n"
            "सामी समझ—अब छोड़ दे यह रोष और झगड़ा-राड़ा;\n"
            "भोर सवेरे साईं की ओर सच्ची लिव लगा ले—\n"
            "ऐसा दिन फिर लौट न आवे, समय रहते संभाल ले!"
        ),
        "poetic_en": (
            "Your own stance settles fairly every penny you are owed,\n"
            "Drop your wrath and shouting fights along the dusty road.\n"
            "Lean true affection toward the Lord before the noon grows hot—\n"
            "Days like this, says Saami, return to no one's lot."
        ),
        "explanation_hi": "क्रोध और कलह समय गँवाते हैं; सुबह-सुबह प्रभु की ओर मुड़ना जीवन को सार्थक कर देता है।",
        "explanation_en": "Dropping petty quarrels frees the day for wholehearted devotion before life's chance slips away.",
    },
    {
        "uid": "saami_bhavna_be_003",
        "sloka_num": 5,
        "orig_sloka_num": 3,
        "sub_section": "Bhavna (Be)",
        "book_page": 203,
        "pdf_page": 218,
        "variants_note": "clean scan on san_0570.pdf p.218",
        "lines_dev": [
            "भावना करे भगतु, मिलाए महबूब सां,",
            "भावना वझे भरम में, नितु रुलाए रतु,",
            "समुझि ॾिसु सामी चए, छॾी मोह ममतु,",
            "गिरहसती अऊं विरकतु, भावना री पासे रहे।",
        ],
        "lines_roman": [
            "bhāvanā kare bhagatu, milāe mahabūba sāṁ,",
            "bhāvanā vajhe bharama meṁ, nitu rulāe ratu,",
            "samujhi ɗisu sāmī cae, chaɗī moha mamatu,",
            "girahasatī aūṁ virakatu, bhāvanā rī pāse rahe.",
        ],
        "hi": [
            "भावना ही भक्त को प्रेम के रंग में रँगकर प्रियतम से मिला देती है,",
            "और वही भावना भ्रम में फँसाकर नित्य खून के आँसू रुलाती है,",
            "सामी कहते हैं, मोह और ममता छोड़कर इसे ध्यान से समझो—",
            "चाहे गृहस्थ हो या विरक्त, भावना से मुक्त हुए बिना कोई पार नहीं पाता!",
        ],
        "en": [
            "Attitude makes a devotee and brings him to the Beloved,",
            "Yet the same attitude traps souls in doubt to weep tears of blood;",
            "Drop clinging and possessiveness and see clearly, says Saami—",
            "Householder or renunciant alike stays free only once past framing!",
        ],
        "poetic_hi": (
            "भावना ही भक्त को ले जाकर महबूब मिलावे,\n"
            "भावना ही भरम में डाले, लहू के आँसू रुलावे;\n"
            "मोह-ममता छोड़ समझ ले, सामी यही बखान—\n"
            "गृहस्थी हो या विरक्त, भावना बिन हो निदान!"
        ),
        "poetic_en": (
            "Attitude can build a lover and introduce the Friend,\n"
            "Or toss the soul in blinding doubt where bloody tears won't end.\n"
            "Drop possessiveness and watch—householder or recluse—\n"
            "Both sit free, says Saami, once the mind's own knot is loose."
        ),
        "explanation_hi": "मन की यही शक्ति बाँधती भी है और मिलाती भी है; गृहस्थ और साधु दोनों के लिए मुक्ति मोह-त्याग में है।",
        "explanation_en": "The very faculty that unites you with love can drown you in illusion—freedom rests in dropping clinging.",
    },
    {
        "uid": "saami_bhavna_be_004",
        "sloka_num": 6,
        "orig_sloka_num": 4,
        "sub_section": "Bhavna (Be)",
        "book_page": 203,
        "pdf_page": 218,
        "variants_note": "clean scan on san_0570.pdf p.218",
        "lines_dev": [
            "करे करम करोड़, भावना पोवनि दह दिसा,",
            "भावना में अमीरु थी, भावना मंझि मजूरु,",
            "सामी भावना साध संगि, मिटी संसो सूरु,",
            "भावना ॾिसी भरपूरु, अंदर बाहर आतमा।",
        ],
        "lines_roman": [
            "kare karama karoṛa, bhāvanā povani daha disā,",
            "bhāvanā meṁ amīru thī, bhāvanā maṁjhi majūru,",
            "sāmī bhāvanā sādha saṁgi, miṭī saṁso sūru,",
            "bhāvanā ɗisī bharapūru, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "करोड़ों कर्म करने पर भी भावना दसों दिशाओं में भटकती फिरती है,",
            "अपनी ही भावना में कोई धनी सेठ बनता है और कोई मज़दूर,",
            "सामी कहते हैं, साधु-संग में आकर संशय और पीड़ा सब मिट गए,",
            "अब यही भावना भीतर और बाहर एक परिपूर्ण आत्मा को देखती है!",
        ],
        "en": [
            "Even across ten million deeds, attitude scatters in all ten directions,",
            "Inside one mindset you play a rich lord, inside another a laborer;",
            "In holy company, says Saami, every ache and doubt melted away—",
            "And vision beholds the single Self filling both within and without!",
        ],
        "poetic_hi": (
            "करम करोड़ करे पर, भावना दसों दिशा भटके,\n"
            "कहीं बने अमीर-राजा, कहीं मज़दूर-सी अटके;\n"
            "सामी! साधु-संग मिलते ही संसो-शूल मिटे—\n"
            "अंदर-बाहर एक ही आतम भरपूर दिखे!"
        ),
        "poetic_en": (
            "Run ten million busy deeds, yet thought drifts far and wide,\n"
            "Playing rich man in one mood, poor worker deep inside.\n"
            "Among true saints, says Saami, all ache and doubt depart—\n"
            "One full Self shines everywhere, outside and in the heart."
        ),
        "explanation_hi": "अमीर और मज़दूर का भेद मन की भूमिका है; सत्संग में दृष्टि बदलते ही भीतर-बाहर एक ही आत्मा झलकती है।",
        "explanation_en": "Rags and riches live inside perspective; saintly company heals the ache and reveals one Self everywhere.",
    },
    {
        "uid": "saami_bhavna_be_005",
        "sloka_num": 7,
        "orig_sloka_num": 5,
        "sub_section": "Bhavna (Be)",
        "book_page": 203,
        "pdf_page": 218,
        "variants_note": "fn.1 नी = तयागी (renouncing); fn.2 सुमेरु = चङीअ तरह, खूब (thoroughly, full)",
        "lines_dev": [
            "भावना भरमु करे, भावना कते भरमु सभु,",
            "भावना सुञो सखणो, भावना सुमेरु भरे,",
            "समुझि ॾिसु सामी चए, निरमलु धियानु धरे,",
            "भावना नी सूई, भावना अखिन ओॾड़ो।",
        ],
        "lines_roman": [
            "bhāvanā bharamu kare, bhāvanā kate bharamu sabhu,",
            "bhāvanā suño sakhaṇo, bhāvanā sumeru bhare,",
            "samujhi ɗisu sāmī cae, niramalu dhiyānu dhare,",
            "bhāvanā nī sūī, bhāvanā akhina oḍ̱aṛo.",
        ],
        "hi": [
            "भावना ही भ्रम पैदा करती है और भावना ही हर भ्रम को काट देती है,",
            "भावना ही सब सूना-खाली कर देती है और भावना ही भरकर सुमेरु बना देती है,",
            "सामी कहते हैं, निर्मल ध्यान धरकर इस खेल को ध्यान से देखो—",
            "त्यागने पर यही शांत सो जाती है, वरना आँखों के आगे परदा डाल देती है!",
        ],
        "en": [
            "Attitude spins illusion, and attitude slices illusion clean away,",
            "Attitude hollows life bare, and attitude fills it brimming like Mount Meru;",
            "Look sharply with pure attention, says Saami—",
            "Released, it grows wholly calm; clung to, it throws a veil across the eyes!",
        ],
        "poetic_hi": (
            "भावना ही भरम गढ़े, भावना ही भरम काटे,\n"
            "भावना सूना-ख़ाली करे, या सुमेरु भरकर बाँटे;\n"
            "निर्मल ध्यान धर देख ले, सामी कहे पुकार—\n"
            "छोड़ो तो शांत सो जाए, पकड़ो तो आँख की दीवार!"
        ),
        "poetic_en": (
            "Mindset weaves illusion's web, mindset cuts the cord,\n"
            "Empties out a hollow shell or brims a golden hoard.\n"
            "Watch in spotless stillness, listen, Saami cries—\n"
            "Let go and it sleeps quiet; cling, it veils your very eyes."
        ),
        "explanation_hi": "मन की धारणा दुधारी तलवार है—वही भ्रम खड़ा करती है और समझ आते ही उसे काटकर शांत हो जाती है।",
        "explanation_en": "Perspective cuts both ways: it builds illusions and slices them down, blinding you only while you grip it.",
    },
    {
        "uid": "saami_bhavna_be_006",
        "sloka_num": 8,
        "orig_sloka_num": 6,
        "sub_section": "Bhavna (Be)",
        "book_page": 204,
        "pdf_page": 219,
        "variants_note": "clean scan on san_0570.pdf p.219",
        "lines_dev": [
            "भावना ॻियानु, धियानु, भावना मूरखु मसखरो,",
            "भावना पापी, पाखंडी, भावना, दानु, सिनानु,",
            "समुझि ॾिसु सामी चए, छॾी सभु ईमानु,",
            "भावना कौन भगवानु, पलक पराहों न थी।",
        ],
        "lines_roman": [
            "bhāvanā g̱iyānu, dhiyānu, bhāvanā mūrakhu masakharo,",
            "bhāvanā pāpī, pākhaṁḍī, bhāvanā, dānu, sinānu,",
            "samujhi ɗisu sāmī cae, chaɗī sabhu īmānu,",
            "bhāvanā kauna bhagavānu, palaka parāhoṁ na thī.",
        ],
        "hi": [
            "भावना ही ज्ञान और ध्यान है, और भावना ही मूर्ख और मसखरा भी,",
            "भावना ही पापी और पाखंडी है, और वही दान और तीर्थ-स्नान भी,",
            "सामी कहते हैं, हर संकीर्ण धारणा छोड़कर ध्यान से देखो—",
            "भगवान तो अपनी ही सच्ची दृष्टि से एक पल भी दूर नहीं है!",
        ],
        "en": [
            "Attitude makes wisdom and stillness, attitude makes the fool and clown,",
            "Attitude shapes sinner and hypocrite, charity and sacred bath alike;",
            "Look clearly, says Saami, setting aside every narrow creed—",
            "God never stepped a single blink away from your true inner eye!",
        ],
        "poetic_hi": (
            "भावना ही ग्यान-ध्यान, यही मूरख-मसखरा होय,\n"
            "पापी-पाखंडी भी यही, दान-स्नान भी सोय;\n"
            "सब ईमान-ज़िद छोड़ देख, सामी कहे बखान—\n"
            "एक पल भी दूर नहीं बैठा तेरा भगवान!"
        ),
        "poetic_en": (
            "Thought designs the sage, the clown, the sinner in the street,\n"
            "Paints the hypocrite, the gift, and holy river-seat.\n"
            "Drop every stiff belief and look, as Saami softly says—\n"
            "God is never even one blink away from where you gaze."
        ),
        "explanation_hi": "पाप-पुण्य और मूर्ख-ज्ञानी के लेबल मन के चश्मे हैं; ज़िद हटते ही ईश्वर पलक झपके बिना पास दिखता है।",
        "explanation_en": "Good, bad, sage, and clown are labels painted by thought; drop rigid dogma and God stands right here.",
    },
    {
        "uid": "saami_bhavna_be_007",
        "sloka_num": 9,
        "orig_sloka_num": 7,
        "sub_section": "Bhavna (Be)",
        "book_page": 204,
        "pdf_page": 219,
        "variants_note": "fn.1 भवाए = रलाए (causes to wander); fn.2 निहचलु = असथिरु/महकम (steady, firm)",
        "lines_dev": [
            "भावना भवाए, चौरासी लख जूनि में,",
            "भावना मनु निहचलु करे, लिव सची लाए,",
            "समुझि ॾिसु सामी चए, मुंहु मड़हीअ पाए,",
            "भावना लखाए, परतखि पूरनु आतमा।",
        ],
        "lines_roman": [
            "bhāvanā bhavāe, caurāsī lakha jūni meṁ,",
            "bhāvanā manu nihacalu kare, liva sacī lāe,",
            "samujhi ɗisu sāmī cae, muṁhu maṛahīa pāe,",
            "bhāvanā lakhāe, paratakhi pūranu ātamā.",
        ],
        "hi": [
            "भटकी भावना चौरासी लाख योनियों में चक्कर कटवाती है,",
            "और शुद्ध भावना मन को अटल कर सच्ची लगन जोड़ देती है,",
            "सामी कहते हैं, अपनी इस देह-कुटिया के भीतर मुँह मोड़कर देखो—",
            "यही भावना प्रत्यक्ष परिपूर्ण आत्मा का साक्षात्कार करा देगी!",
        ],
        "en": [
            "Wayward attitude whirls you through eighty-four lakh rounds of birth,",
            "Yet steady attitude stills the mind and lights true longing;",
            "Turn your face inward toward this temple-hut, says Saami—",
            "And vision shows the Complete Self standing plain before your eyes!",
        ],
        "poetic_hi": (
            "भावना ही भटकावे चौरासी लाख जून में,\n"
            "भावना ही मन अचल करे, सच्ची धुन-लगन में;\n"
            "भीतर की मड़ही में मुँह मोड़, सामी देखो निज-धाम—\n"
            "यही लखावे प्रत्यक्ष, पूरन आतम-राम!"
        ),
        "poetic_en": (
            "Restless outlook spins us through eight million fleeting lives,\n"
            "Steady outlook anchors mind where true affection thrives.\n"
            "Turn your face inside this shrine, says Saami, clear and whole—\n"
            "Direct sight shows the Complete Self shining as your soul."
        ),
        "explanation_hi": "जिस मन की धारणा बाहर भटकाती है, उसी का मुख भीतर मोड़ते ही वह पूर्ण आत्मा का प्रत्यक्ष दर्पण बन जाती है।",
        "explanation_en": "The same mind that chases endless rounds turns into direct vision the moment you face inward.",
    },
    {
        "uid": "saami_bhavna_be_008",
        "sloka_num": 10,
        "orig_sloka_num": 8,
        "sub_section": "Bhavna (Be)",
        "book_page": 204,
        "pdf_page": 219,
        "variants_note": "clean scan on san_0570.pdf p.219; closes Bhavna chapter",
        "lines_dev": [
            "भावना भवाए, चौरासी लख जूनि में,",
            "भावना गोता ॻैब जा, खपी नितु खाए,",
            "भावना मिली साधूअ सां, साधन कमाए,",
            "पद में पहुंचाए, शुधि भावना सामी चए।",
        ],
        "lines_roman": [
            "bhāvanā bhavāe, caurāsī lakha jūni meṁ,",
            "bhāvanā gotā g̱aiba jā, khapī nitu khāe,",
            "bhāvanā milī sādhūa sāṁ, sādhana kamāe,",
            "pada meṁ pahuṁcāe, śudhi bhāvanā sāmī cae.",
        ],
        "hi": [
            "भावना चौरासी लाख योनियों में भटकाती रहती है,",
            "और अंधेरी अनजानी गहराइयों में नित्य गोते खिलाती है,",
            "पर जब यही भावना साधु से मिलकर सच्ची साधना कमाती है,",
            "सामी कहते हैं, वही शुद्ध भावना साधक को परम पद पर पहुँचा देती है!",
        ],
        "en": [
            "Attitude spins souls around eighty-four lakh rounds of birth,",
            "Toiling endlessly, it plunges deep into unseen dark waters;",
            "Yet joined with a true saint, it earns genuine spiritual practice—",
            "And pure attitude, says Saami, delivers you straight to the highest state!",
        ],
        "poetic_hi": (
            "भावना चौरासी के चक्कर में रोज़ भटकाती है,\n"
            "ग़ैब के अंधेरे में खप-खपकर गोते खिलाती है;\n"
            "पर साधु-संग मिल, साधना की कमाई करे जो—\n"
            "सामी! वही शुद्ध भावना, परम पद पहुँचा दे हो!"
        ),
        "poetic_en": (
            "Mindset drives us round the wheel of countless passing births,\n"
            "Diving blind in hidden deeps across uneasy earths.\n"
            "Yet partnered with a living saint to practice calm and true—\n"
            "Pure mindset, says Saami, carries straight to home with you."
        ),
        "explanation_hi": "जब भटकी हुई धारणा साधु-संग से शुद्ध होती है, तब बंधन की वही जंजीर मुक्ति की सीढ़ी बन जाती है।",
        "explanation_en": "Refined in saintly company, the very attitude that kept plunging you under becomes the ladder home.",
    },
]
