#!/usr/bin/env python3
"""Batch 5.9f: Prema (Be) #25-46 (san_0570.pdf pp.606-613, book pp.97-104, Part 2).

Note: print Be #44 (p.612) is an exact doublet of Prema (Alif) #3 (p.569),
omitted here and logged below. Closes Chapter 16 'prema' COMPLETE at 132 slokas!
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "prema"
CHAPTER_UID = "saami_ang_16_prema"

CHAPTER_META_OVERRIDE: dict = {
    "title": "प्रेम (Prema — Divine Love)",
    "theme": "ईश्वरीय प्रेम, कृष्ण-मुरली, नामदेव-कबीर-रविदास साक्षी, हीर-रांझा, बेगमपुरा और अद्वैत समर्पण के 132 प्रमाणित श्लोक।",
    "theme_en": "132 authenticated slokas on divine love, Krishna's flute, Namdev-Kabir-Ravidas witness, Heer-Ranjha, Begampura, and union.",
    "source_ref": "san_0570 Part 2 (book pp.60-104, PDF pp.569-613): Prema (Alif) #1-87 & Prema (Be) #1-46 (Be #44 doublet omitted)",
    "commentary": (
        "Complete standalone Prema chapter from san_0570 Part 2 (pp.569-613): 87 proofed Alif slokas and 45 distinct "
        "Be slokas (print Be #44 is an exact doublet of Alif #3). Highlights include Namdev-Kabir-Ravidas (#57), "
        "Sage Agastya (#60), Begampura (#65), Heer-Ranjha (#74), Krishna's flute (#21-24, #67), and deer-bee-moth (#82)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_prema_be_025",
        "sloka_num": 112,
        "orig_sloka_num": 25,
        "sub_section": "Prema (Be)",
        "book_page": 97,
        "pdf_page": 606,
        "variants_note": "Part 2 Prema (Be) #25; Ganga & Mecca within",
        "lines_dev": [
            "परची जंहिं पको, लधो परु पिरिन जो,",
            "सो सामी सदाई रहे, तिरता मंझि तको,",
            "सदके कियाईं सिक तों, तनु मनु सभु तरको,",
            "गंगा गया मको, पोइ कीन पलनि जां।",
        ],
        "lines_roman": [
            "paracī jaṁhiṁ pako, ladho paru pirina jo,",
            "so sāmī sadāī rahe, tiratā maṁjhi tako,",
            "sadake kiyāīṁ sika toṁ, tanu manu sabhu tarako,",
            "gaṁgā gayā mako, poi kīna palani jāṁ.",
        ],
        "hi": [
            "जिसने रीझकर पक्का होकर प्रियतम का पता-ठिकाना पा लिया,",
            "वह सामी कहते हैं, सदा एकाग्रता में अडिग बना रहता है।",
            "तड़प के लिए तन, मन और सब कुछ न्यौछावर कर देने के बाद,",
            "उसे गंगा, गया और मक्का तक पैदल भटकने की कोई ज़रूरत नहीं रहती!",
        ],
        "en": [
            "Who gladly grew firm and discovered the Beloved's true address,",
            "Stays steadily anchored right where they sit, says Saami.",
            "Sacrificing body, mind, and all else for longing—",
            "They no longer trek out toward Ganga, Gaya, or Mecca!",
        ],
        "poetic_hi": (
            "रीझ के जिसने पक्का पा लिया पिरिन का ठाम,\n"
            "सामी सदा स्थिर रहे वह भीतर ही आराम;\n"
            "सिक पर वार दिए जब तन-मन-काया-तरक—\n"
            "गंगा, गया, मक्का न फिरता, मिट गया सब फ़रक़।"
        ),
        "poetic_en": (
            "Once someone gladly locates the Beloved's permanent home,\n"
            "Steady repose takes over right beneath their own roof dome.\n"
            "With body, mind, and baggage traded cleanly for pure ache—\n"
            "Ganga, Gaya, and Mecca wait right inside, awake."
        ),
        "explanation_hi": "गंगा, गया और मक्का—तीर्थयात्रा की थकान वहीं समाप्त होती है जहाँ भीतर प्रियतम का ठिकाना मिल जाता है।",
        "explanation_en": "Ganga, Gaya, and Mecca converge peacefully indoors once the Beloved's address clicks.",
    },
    {
        "uid": "saami_prema_be_026",
        "sloka_num": 113,
        "orig_sloka_num": 26,
        "sub_section": "Prema (Be)",
        "book_page": 97,
        "pdf_page": 606,
        "variants_note": "Part 2 Prema (Be) #26",
        "lines_dev": [
            "परची जंहिं पीतो, पाक पियालो प्रेम जो,",
            "मिली तंहिं महबूब सां, अमलु जनमु जीतो,",
            "सामी सुक अॻतों, सिरु सदके कीतो,",
            "संसारो तंहिं जीतो, जुगति सां जहान खों।",
        ],
        "lines_roman": [
            "paracī jaṁhiṁ pīto, pāka piyālo prema jo,",
            "milī taṁhiṁ mahabūba sāṁ, amalu janamu jīto,",
            "sāmī suka aɠatoṁ, siru sadake kīto,",
            "saṁsāro taṁhiṁ jīto, jugati sāṁ jahāna khoṁ.",
        ],
        "hi": [
            "जिसने रीझकर प्रेम का पवित्र प्याला पी लिया,",
            "उसने प्रियतम से मिलकर यह अनमोल मानव-जन्म जीत लिया।",
            "सामी कहते हैं, सच्चे सुख के आगे उसने अपना सिर न्यौछावर कर दिया—",
            "और विवेक-युक्ति से इस पूरे संसार पर विजय पा ली!",
        ],
        "en": [
            "Who smiled and drank the spotless chalice of love,",
            "Joined the Beloved and won this priceless lifetime outright.",
            "Laying their proud head down for true peace, says Saami—",
            "They conquered the entire world with quiet skill!",
        ],
        "poetic_hi": (
            "रीझ के जिसने पीया पाक प्रेम का जाम,\n"
            "मिल महबूब संग अमोल जनम जीता तमाम;\n"
            "सामी सुख खातिर जिसने सिर किया क़ुरबान—\n"
            "जुगत से जीत लिया उसने पूरा ही जहान।"
        ),
        "poetic_en": (
            "Who gladly drank love's spotless cup right down to the rim,\n"
            "Claimed the priceless human birth beside the smile of Him.\n"
            "Offering pride upon the block for calm, says Saami, bold—\n"
            "With deft skill they outlasted all the world has ever sold."
        ),
        "explanation_hi": "सिर सौंपकर जीतना—यह अहिंसक विजय किसी युद्ध से नहीं, विवेकपूर्ण प्रेम से मिलती है।",
        "explanation_en": "Trading pride wins a lifetime without raising a single fist.",
    },
    {
        "uid": "saami_prema_be_027",
        "sloka_num": 114,
        "orig_sloka_num": 27,
        "sub_section": "Prema (Be)",
        "book_page": 97,
        "pdf_page": 606,
        "variants_note": "Part 2 Prema (Be) #27; lover & Beloved merge into equal peace",
        "lines_dev": [
            "परची प्रीति घणी, कामिल करियां कंहिंसां,",
            "जेको तुंहींजे जीअ खे, वञी पारि वणी,",
            "बाणिया लेती बल सां, गहिरो घरु कठी,",
            "आशिकु माशूक़ु बनी, सभु ॾिती सम सुखु।",
        ],
        "lines_roman": [
            "paracī prīti ghaṇī, kāmil kariyāṁ kaṁhiṁsāṁ,",
            "jeko tuṁhīṁje jīa khe, vañī pāri vaṇī,",
            "bāṇiyā letī bala sāṁ, gahiro gharu kaṭhī,",
            "āśiku māśūqu banī, sabhu ɗitī sama sukhu.",
        ],
        "hi": [
            "पूर्ण गुरु के साथ मैं प्रसन्नता से गहरी प्रीति क्यों न जोड़ूँ,",
            "जो तेरे जी को सीधे उस पार के आनंद से बाँध देती है?",
            "दृढ़ साहस से अपने भीतर के गहरे घर में प्रवेश करके,",
            "आशिक़ स्वयं माशूक़ बन जाता है और चारों ओर समता का सुख पाता है!",
        ],
        "en": [
            "Why not strike deep, joyful love with the complete Guide,",
            "Who carries your heart straight across to the far shore?",
            "Stepping bravely down inside the quiet inner house—",
            "Lover becomes Beloved and reaps equal peace everywhere!",
        ],
        "poetic_hi": (
            "रीझ के प्रीति गहरी क्यों न करूँ कामिल संग,\n"
            "जो मेरे जी को सीधा पार लगावे उमंग;\n"
            "बल संग गहरा घर पाकर सामी आज—\n"
            "आशिक़-माशूक़ एक हुए, मिला सम सुख-राज।"
        ),
        "poetic_en": (
            "Why hold back deep affection from the complete Guide,\n"
            "Who ferries aching hearts straight to the brighter side?\n"
            "Stepping firmly down inside the deep home of the soul—\n"
            "Lover merges with Beloved, peaceful, equal, whole."
        ),
        "explanation_hi": "'आशिकु माशूक़ु बनी'—सच्चे प्रेम की चरम सीमा जहाँ चाहने वाला और चाहा गया दोनों एक ही हो जाते हैं।",
        "explanation_en": "Peak mystic symmetry: seeker and Sought quietly collapse into one equal calm.",
    },
    {
        "uid": "saami_prema_be_028",
        "sloka_num": 115,
        "orig_sloka_num": 28,
        "sub_section": "Prema (Be)",
        "book_page": 98,
        "pdf_page": 607,
        "variants_note": "fn.1 सिखिया/सुझाव; Part 2 Prema (Be) #28",
        "lines_dev": [
            "सच्चो शौक़ु थियो, जंहिंखे पिउ पसण जो,",
            "सामी तंहिं संसार जो, सभु तिआगु कियो,",
            "मिली मर जां जीअन सां, पांहिंजे मंझि पियो,",
            "विही लेट वियो, जित बेहद जो ॾियो बरे।",
        ],
        "lines_roman": [
            "sacco śauqu thiyo, jaṁhiṁkhe piu pasaṇa jo,",
            "sāmī taṁhiṁ saṁsāra jo, sabhu tiāgu kiyo,",
            "milī mara jāṁ jīana sāṁ, pāṁhiṁje maṁjhi piyo,",
            "vihī leṭa viyo, jita behada jo ɗiyo bare.",
        ],
        "hi": [
            "जिसे प्रियतम के दर्शन का सच्चा शौक़ जाग गया,",
            "सामी कहते हैं, उसने संसार की झूठी आसक्ति का पूरा त्याग कर दिया।",
            "मरण और जीवन दोनों के पार अपने ही भीतर उतरकर,",
            "वह वहाँ आराम से बस गया जहाँ असीम का दीपक सदा जलता है!",
        ],
        "en": [
            "Once true eagerness to see the Beloved lit inside,",
            "They gave up worldly clinging completely, says Saami.",
            "Stepping into their own core past fear of life or death—",
            "They settled calmly right where the lamp of the Boundless burns!",
        ],
        "poetic_hi": (
            "सच्चा शौक़ जागा जिसे पिव-दरस की आस,\n"
            "सामी संसार-मोह सब छोड़ आया पास;\n"
            "मरण-जीवन पार जा उतरा निज-घर में—\n"
            "जहाँ बेहद का दीया जले शांत-अमर में।"
        ),
        "poetic_en": (
            "Once keen hunger woke inside to meet the Friend's clear face,\n"
            "They set down worldly grasping cleanly without a trace.\n"
            "Diving inside their own core past life and death's alarm—\n"
            "Resting where the Boundless lamp burns steady, bright, and warm."
        ),
        "explanation_hi": "'जित बेहद जो ॾियो बरे'—ऐसा कमरा जहाँ न बिजली जाती है, न तेल चुकता है; वह असीम का दीपक भीतर ही जलता है।",
        "explanation_en": "That inner lamp never runs out of oil or bows to power cuts.",
    },
    {
        "uid": "saami_prema_be_029",
        "sloka_num": 116,
        "orig_sloka_num": 29,
        "sub_section": "Prema (Be)",
        "book_page": 98,
        "pdf_page": 607,
        "variants_note": "fn.2 जंहिंखे कटी न सघजे; fn.3 न्यारो/अलग; fn.4 घरबार वारो (householder)",
        "lines_dev": [
            "प्रीति लगी पियारी, जंहिंखे पिउ पसण जी,",
            "तंहिंखे पेई साध संग, सामी सुध सारी,",
            "थई अखुट कला सां, अलेप घरबारी,",
            "सभु में संसार में, मुकरु की मोजां करे।",
        ],
        "lines_roman": [
            "prīti lagī piyārī, jaṁhiṁkhe piu pasaṇa jī,",
            "taṁhiṁkhe peī sādha saṁga, sāmī sudha sārī,",
            "thaī akhuṭa kalā sāṁ, alepa gharabārī,",
            "sabhu meṁ saṁsāra meṁ, mukaru kī mojāṁ kare.",
        ],
        "hi": [
            "जिसे प्रियतम को देखने की प्यारी प्रीति लग गई,",
            "सामी कहते हैं, साधु-संग में उसे पूरी सुध-बुध मिल गई।",
            "अक्षय कला से वह अलिप्त गृहस्थ बन गया—",
            "सारे संसार में रहते हुए भी मस्त और निश्चिंत आनंद मनाता है!",
        ],
        "en": [
            "Who caught sweet longing to behold the Beloved,",
            "Gained complete clarity inside good company, says Saami.",
            "Equipped with inexhaustible poise, an unattached householder—",
            "They live joyfully through the entire world completely carefree!",
        ],
        "poetic_hi": (
            "प्यारी प्रीत लगी जिसे पिव-दरस की आज,\n"
            "साधु-संगति में सामी मिला पूरा ही राज;\n"
            "अखुट कला संग हो गया अलेप घरबारी—\n"
            "संसार में रहते हुए मौज मनाए भारी।"
        ),
        "poetic_en": (
            "Who caught affectionate thirst to catch the Beloved's smile,\n"
            "Woke sharp in kindly company beyond each passing wile.\n"
            "A spotless householder lit with unending grace—\n"
            "Living light and cheerful right inside this crowded place."
        ),
        "explanation_hi": "'अलेप घरबारी'—सामी का प्रिय आदर्श: संसार से भागकर नहीं, गृहस्थ रहकर ही निर्लेप आनंद में जीना।",
        "explanation_en": "'Alepa gharabari'—no cave required; live unattached right inside a normal family home.",
    },
    {
        "uid": "saami_prema_be_030",
        "sloka_num": 117,
        "orig_sloka_num": 30,
        "sub_section": "Prema (Be)",
        "book_page": 98,
        "pdf_page": 607,
        "variants_note": "Part 2 Prema (Be) #30; invisible dart (azagaib)",
        "lines_dev": [
            "प्रीति कियो परकसु, सामी तुंहींजे सुपिरिन,",
            "अची अज़ग़ैब लगी, अंदर खे आलसु,",
            "अठई पहर अखिन मूं, बूंदन करिन न बस,",
            "या ॾेहु पांहिंजो ॾस, या अची मिलु मुंहीं सां।",
        ],
        "lines_roman": [
            "prīti kiyo parakasu, sāmī tuṁhīṁje supirina,",
            "acī azaġaiba lagī, aṁdara khe ālasu,",
            "aṭhaī pahara akhina mūṁ, būṁdana karina na basa,",
            "yā ɗehu pāṁhiṁjo ɗasa, yā acī milu muṁhīṁ sāṁ.",
        ],
        "hi": [
            "हे प्रियतम! तेरी प्रीति ने, सामी कहते हैं, मेरे भीतर उजाला भर दिया,",
            "अदृश्य लोक से एक ऐसी चोट लगी कि सब तंद्रा-आलस दूर हो गया।",
            "आठों पहर इन आँखों से आँसुओं की बूँदें रुकती नहीं—",
            "या तो अपने देश का पता बता दे, या खुद आकर मुझसे मिल ले!",
        ],
        "en": [
            "Your love flashed bright light right through me, Beloved, says Saami;",
            "Struck cleanly from the Unseen, all lazy stupor broke.",
            "All eight watches tears keep falling without stopping—",
            "Either send Your home address, or come meet me face to face!",
        ],
        "poetic_hi": (
            "तेरी प्रीत ने किया परकाश सामी दिलदार,\n"
            "अज़ग़ैब से लगी चोट, टूटा आलस-भार;\n"
            "आठों पहर नैनों से बरसें बूँद अपार—\n"
            "या पता बता दे अपना, या मिल आ इस बार।"
        ),
        "poetic_en": (
            "Your love poured bright illumination straight inside, Beloved,\n"
            "One bolt out of the Unseen cracked the sleepy shell I coveted.\n"
            "All eight watches streaming tears refuse to take a pause—\n"
            "Send me Your street number, or walk straight through the doors!"
        ),
        "explanation_hi": "कितनी आत्मीय और सजीव पुकार: 'या ॾेहु पांहिंजो ॾस, या अची मिलु मुंहीं सां'!",
        "explanation_en": "Charmingly direct prayer: send Your exact address—or just drop by right now.",
    },
    {
        "uid": "saami_prema_be_031",
        "sloka_num": 118,
        "orig_sloka_num": 31,
        "sub_section": "Prema (Be)",
        "book_page": 99,
        "pdf_page": 608,
        "variants_note": "Part 2 Prema (Be) #31",
        "lines_dev": [
            "महबूबनि मुकी, पत्री प्रेम भगति जी,",
            "पढ़ी मनु प्रसनु थियो, चिंता चाह चुकी,",
            "लंघी चढ़ियो लख ते, अविद्या सिंधु सुकी,",
            "सामी सभु ढुकी, खेप खटी सा घर में।",
        ],
        "lines_roman": [
            "mahabūbani mukī, patrī prema bhagati jī,",
            "paṛhī manu prasanu thiyo, ciṁtā cāha cukī,",
            "laṁghī caṛhiyo lakha te, avidiyā siṁdhu sukī,",
            "sāmī sabhu ḍhukī, khepa khaṭī sā ghara meṁ.",
        ],
        "hi": [
            "प्रियतम ने स्वयं प्रेम और भक्ति की पाती भेज दी;",
            "उसे पढ़ते ही मन प्रसन्न हो गया और चिंता-चाह समाप्त हो गई।",
            "अविद्या का महासागर सूख गया और वह लाखों से ऊपर चढ़ गया—",
            "सामी कहते हैं, सब संवारकर वह पूरी कमाई के साथ अपने घर लौट आया!",
        ],
        "en": [
            "The Beloved sent a crisp letter stamped with love and devotion;",
            "Reading it cheered the heart and ended worry and craving.",
            "Ignorance's sea dried up as they rose past a hundred thousand—",
            "Bringing the whole rich cargo safely home, says Saami!",
        ],
        "poetic_hi": (
            "महबूब ने भेजी पाती प्रेम-भगति की ख़ास,\n"
            "पढ़ते ही मन प्रसन्न हुआ, छूटी चिंता-प्यास;\n"
            "अविद्या-सिंधु सूख गया, लाखों पार चढ़े—\n"
            "सामी खेप खटी सब घर अपने आ गए।"
        ),
        "poetic_en": (
            "The Beloved mailed a bright note sealed with tender grace,\n"
            "Reading it wiped care and wish completely off the face.\n"
            "Ignorance's sea ran dry beneath the climbing stride—\n"
            "Bringing home the full gold cargo safely stacked inside."
        ),
        "explanation_hi": "प्रियतम का एक पत्र मिलते ही अविद्या का पूरा सागर सूखकर ज़मीन बन जाता है।",
        "explanation_en": "One postcard from the Beloved drains ignorance's entire ocean dry.",
    },
    {
        "uid": "saami_prema_be_032",
        "sloka_num": 119,
        "orig_sloka_num": 32,
        "sub_section": "Prema (Be)",
        "book_page": 99,
        "pdf_page": 608,
        "variants_note": "Part 2 Prema (Be) #32",
        "lines_dev": [
            "प्रीतिवानु पियासो, पासी थिए न हिकु पलु,",
            "परची कियाईं पद में, वेदि सचीअ वासो,",
            "सामी वरी सरबगति, ख़ालिसु ख़ुलासो,",
            "ॾिसी तमाशो, साखी थी संसार जो।",
        ],
        "lines_roman": [
            "prītivānu piyāso, pāsī thie na hiku palu,",
            "paracī kiyāīṁ pada meṁ, vedi sacīa vāso,",
            "sāmī varī sarabagati, khālisu khulāso,",
            "ɗisī tamāśo, sākhī thī saṁsāra jo.",
        ],
        "hi": [
            "प्यासा प्रेमी एक पल के लिए भी लक्ष्य से इधर-उधर नहीं भटकता;",
            "रीझकर उसने सच्चे वेद-पद में अपना स्थायी निवास बना लिया।",
            "सामी कहते हैं, वह शुद्ध-विशद सर्वव्यापी अवस्था को पाकर—",
            "संसार के इस खेल का साक्षी बनकर केवल तमाशा देखता रहता है!",
        ],
        "en": [
            "The thirsty lover never drifts a single instant off course;",
            "Settling gladly inside the truthful Vedic seat.",
            "Claiming pure, spotless breadth across all space, says Saami—",
            "They stand as calm Witness watching the world's passing show!",
        ],
        "poetic_hi": (
            "प्रीतिवान प्यासा न हटे इक पल भी इधर-उधर,\n"
            "वेद सच्चे के पद में बसा लिया अपना घर;\n"
            "सामी सरबगति पाकर ख़ालिस बना निशंक—\n"
            "साखी हो तमाशा देखे इस जग का रंग-ढंग।"
        ),
        "poetic_en": (
            "The thirsty lover refuses to drift a single beat,\n"
            "Nestling glad inside inquiry's clear, enduring seat.\n"
            "Stepping into spotless width, says Saami, light and slow—\n"
            "Calmly watching as the Witness of this vivid show."
        ),
        "explanation_hi": "'साखी थी संसार जो'—तमाशे में डूबकर रोने के बजाय साक्षी बनकर देखो तो जीवन सरल हो जाता है।",
        "explanation_en": "Sit up in the Witness row instead of panicking on stage—the show turns surprisingly light.",
    },
    {
        "uid": "saami_prema_be_033",
        "sloka_num": 120,
        "orig_sloka_num": 33,
        "sub_section": "Prema (Be)",
        "book_page": 99,
        "pdf_page": 608,
        "variants_note": "fn.1 शाबाश (praise); fn.2 जोश, कावड़ (anger/fury)",
        "lines_dev": [
            "प्रीतिवान परोस, कॾी थियनि कीनकी,",
            "भावें को निंदिया करे, भावें को साबस,",
            "माणिन सुखु सरूप जो, छॾी तमअ तामस,",
            "हमेशह हिक रस, सामी रहनि सियाउ में।",
        ],
        "lines_roman": [
            "prītivāna parosa, kaɗī thiyani kīnakī,",
            "bhāveṁ ko niṁdiyā kare, bhāveṁ ko sābasa,",
            "māṇina sukhu sarūpa jo, chaɗī tamaa tāmasa,",
            "hameśaha hika rasa, sāmī rahani siyāu meṁ.",
        ],
        "hi": [
            "सच्चे प्रेमी कभी भी विचलित या पराए नहीं होते—",
            "चाहे कोई उनकी निंदा करे, चाहे कोई शाबाशी दे।",
            "लालच और क्रोध त्यागकर वे अपने निज-स्वरूप का सुख भोगते हैं,",
            "और सामी कहते हैं, सदा एकरस होकर शीतल शांति में बसते हैं!",
        ],
        "en": [
            "Genuine lovers never rattle or pull away—",
            "Whether someone slanders them or showers applause.",
            "Dropping greed and hot anger, they relish native joy—",
            "Staying forever one smooth flavor in cool peace, says Saami!",
        ],
        "poetic_hi": (
            "प्रीतिवान कभी न डोलें निंदा-स्तुति के साथ,\n"
            "चाहे कोई बुराई करे या शाबाश दे हाथ;\n"
            "लालच-क्रोध छोड़ माणें सुख निज-रूप तमाम—\n"
            "सदा एकरस सामी रहें शीतल विश्राम।"
        ),
        "poetic_en": (
            "Seasoned lovers stay unbothered by both sneer and cheer,\n"
            "Whether critics sling cold mud or crowds applaud them near.\n"
            "Greed and anger swept aside for peace inside their breast—\n"
            "One steady flavor always, says Saami, cool at rest."
        ),
        "explanation_hi": "'निंदिया' और 'साबस'—निंदा और तारीफ़ के झूले से उतरकर एकरस रहना ही सच्चे प्रेमी की पहचान है।",
        "explanation_en": "Step off the seesaw of praise and slander; steady warmth outlasts both.",
    },
    {
        "uid": "saami_prema_be_034",
        "sloka_num": 121,
        "orig_sloka_num": 34,
        "sub_section": "Prema (Be)",
        "book_page": 100,
        "pdf_page": 609,
        "variants_note": "fn.1 ख़ातिर जमअ (heart-ease/satisfaction)",
        "lines_dev": [
            "प्रेमीअ खों प्रीतम, पलक पराहों न थिए,",
            "जंहिंजी कई सतिगुरूअ, खोली ख़ातिर जमअ,",
            "वकीआईं विसाह सां, जागी सभु जोखमु,",
            "जीती हलियो जनमु, सामी चए संसार मूं।",
        ],
        "lines_roman": [
            "premīa khoṁ prītama, palaka parāhoṁ na thie,",
            "jaṁhiṁjī kaī satigurūa, kholī khātira jamaa,",
            "vakīāīṁ visāha sāṁ, jāgī sabhu jokhamu,",
            "jītī haliyo janamu, sāmī cae saṁsāra mūṁ.",
        ],
        "hi": [
            "प्रेमी से प्रियतम एक पलक भर के लिए भी दूर नहीं होता,",
            "जिसका हृदय सतगुरु ने पूर्ण आश्वस्त कर खोल दिया हो।",
            "भरोसे से जागकर उसने अपना हर जोखिम बेच-निपटा दिया—",
            "और सामी कहते हैं, इस संसार से वह अपना जन्म जीतकर चला गया!",
        ],
        "en": [
            "Not a blink separates lover from Beloved,",
            "Once the true Guru opens serene reassurance indoors.",
            "Awake in trust, they settled every single risk cleanly—",
            "Marching out of this world victorious in life, says Saami!",
        ],
        "poetic_hi": (
            "प्रेमी से प्रीतम पलक भी दूर न होवे सामी,\n"
            "सतगुरु ने खोल दी जिसकी ख़ातिर-जमअ नामी;\n"
            "जाग विसाह संग सब जोखिम किया तमाम—\n"
            "जनम जीत के संसार से निकला निश्चिंत काम।"
        ),
        "poetic_en": (
            "Never a single blink parts lover from the Friend,\n"
            "Once Guru opens quiet calm that needs no fuss to mend.\n"
            "Awake in trust, settling risk cleanly along the way—\n"
            "They leave this world having clearly won the day."
        ),
        "explanation_hi": "'ख़ातिर जमअ'—भीतर की पक्की निश्चिंतता मिल जाए तो कोई सांसारिक जोखिम डरा नहीं सकता।",
        "explanation_en": "Inner reassurance turns every scary gamble of life into a calm stroll.",
    },
    {
        "uid": "saami_prema_be_035",
        "sloka_num": 122,
        "orig_sloka_num": 35,
        "sub_section": "Prema (Be)",
        "book_page": 100,
        "pdf_page": 609,
        "variants_note": "Part 2 Prema (Be) #35",
        "lines_dev": [
            "प्रेमीअ खों प्रीतम, पलक पराहों न थिए,",
            "वारियो जंहिं वजूद में, दीवानी जां दमु,",
            "कंहिंखे सले कीनकी, सामी सुखु अगमु,",
            "लोड़ी करे कमु, त भी अस्थित रहे आकाश जां।",
        ],
        "lines_roman": [
            "premīa khoṁ prītama, palaka parāhoṁ na thie,",
            "vāriyo jaṁhiṁ vajūda meṁ, dīvānī jāṁ damu,",
            "kaṁhiṁkhe sale kīnakī, sāmī sukhu agamu,",
            "loṛī kare kamu, ta bhī asthita rahe ākāśa jāṁ.",
        ],
        "hi": [
            "प्रेमी से प्रियतम एक पलक के लिए भी अलग नहीं होता,",
            "जिसने दीवानों की तरह अपने अस्तित्व की हर साँस न्यौछावर कर दी हो।",
            "सामी कहते हैं, वह उस अगम्य सुख का किसी से ढिंढोरा नहीं पीटता—",
            "संसार के सारे काम करते हुए भी आकाश की तरह अचल बना रहता है!",
        ],
        "en": [
            "Not for a blink is the Beloved absent from the lover,",
            "Who offered every breath of being like one swept wild in love.",
            "Keeping quiet about that fathomless joy, says Saami—",
            "Even busy at daily work, they stay unmoving as open sky!",
        ],
        "poetic_hi": (
            "प्रेमी से प्रीतम पलक भी दूर न होत कोय,\n"
            "दीवानी ज्यों साँस-साँस वजूद वारा सोय;\n"
            "अगम सुख न कहे किसी को सामी शांत रहे—\n"
            "सब काम करता फिर भी आकाश ज्यों अचल रहे।"
        ),
        "poetic_en": (
            "Never an eyelash blink divides the lover from the King,\n"
            "Wildly offering every breath without holding back a thing.\n"
            "Hushing news of fathomless joy right under simple skies—\n"
            "Doing daily chores yet still as heaven to the eyes."
        ),
        "explanation_hi": "काम करते हुए भी आकाश जैसा अचल रहना—सच्ची साधना दफ़्तर और रसोई में भी साथ चलती है।",
        "explanation_en": "Real poise stays as calm running errands as sitting still on a cushion.",
    },
    {
        "uid": "saami_prema_be_036",
        "sloka_num": 123,
        "orig_sloka_num": 36,
        "sub_section": "Prema (Be)",
        "book_page": 100,
        "pdf_page": 609,
        "variants_note": "fn.2 गॾु; Part 2 Prema (Be) #36 — lovers past blessing & curse",
        "lines_dev": [
            "प्रेमिन जो प्रतापु, लखे न लोक परलोक में,",
            "मिटियो जंहिंजे मन मूं, अविद्या जो पुंन पापु,",
            "भगति कनि अभेद थी, गिणतीअ खों अमापु,",
            "सामी वरु सरापु, लंघी लाल गुलाल थिया।",
        ],
        "lines_roman": [
            "premina jo pratāpu, lakhe na loka paraloka meṁ,",
            "miṭiyo jaṁhiṁje mana mūṁ, avidiyā jo puṁna pāpu,",
            "bhagati kani abheda thī, giṇatīa khoṁ amāpu,",
            "sāmī varu sarāpu, laṁghī lāla gulāla thiyā.",
        ],
        "hi": [
            "प्रेमियों का तेज-प्रताप इस लोक और परलोक की समझ से बाहर है;",
            "उनके मन से अविद्या वाले पुण्य और पाप का हिसाब मिट चुका होता है।",
            "वे गिनती से बाहर असीम होकर अभेद भक्ति करते हैं—",
            "और सामी कहते हैं, वरदान और श्राप दोनों को लाँघकर लाल-गुलाल (रत्न) बन जाते हैं!",
        ],
        "en": [
            "The splendor of lovers baffles both this world and the next;",
            "Ignorance's tally of sin and merit vanished from their minds.",
            "Practicing boundless, undivided devotion beyond arithmetic—",
            "Crossing past blessing and curse, says Saami, they glow as rubies!",
        ],
        "poetic_hi": (
            "प्रेमियों का प्रताप न आवे लोक-परलोक माप,\n"
            "मन से मिट गए अविद्या के सब पुण्य और पाप;\n"
            "अभेद भगति अनगिनत करें वे भाव निहाल—\n"
            "वर और श्राप लाँघ सामी बने लाल-गुलाल।"
        ),
        "poetic_en": (
            "No scale on earth or paradise tracks a lover's glow,\n"
            "Merit and sin scorecards faded cleanly long ago.\n"
            "Offering undivided grace beyond all tallying pens—\n"
            "Past blessing and past curse alike, they shine as crimson gems."
        ),
        "explanation_hi": "'वरु सरापु लंघी'—जो किसी वरदान पर फूलता नहीं और किसी श्राप से डरता नहीं, वही सचमुच आज़ाद है।",
        "explanation_en": "Past applause and past curses alike—that is where ruby clarity lives.",
    },
    {
        "uid": "saami_prema_be_037",
        "sloka_num": 124,
        "orig_sloka_num": 37,
        "sub_section": "Prema (Be)",
        "book_page": 101,
        "pdf_page": 610,
        "variants_note": "Part 2 Prema (Be) #37",
        "lines_dev": [
            "प्रेमिन जो प्रतापु, लखे न लोक परलोक में,",
            "मिटियो जंहिंजे मन मूं, पर चिंता पुंन पापु,",
            "भगति कनि भगवान जी, ऐनु अभेदु अमापु,",
            "सामी वरु सरापु, लंघी लाल गुलाल थिया।",
        ],
        "lines_roman": [
            "premina jo pratāpu, lakhe na loka paraloka meṁ,",
            "miṭiyo jaṁhiṁje mana mūṁ, para ciṁtā puṁna pāpu,",
            "bhagati kani bhagavāna jī, ainu abhedu amāpu,",
            "sāmī varu sarāpu, laṁghī lāla gulāla thiyā.",
        ],
        "hi": [
            "प्रेमियों का तेज किसी भी लोक या परलोक के दायरे में नहीं समाता;",
            "उनके मन से पराई चिंता तथा पुण्य-पाप का डर मिट चुका है।",
            "वे भगवान की असीम, अभेद और अनमापी भक्ति करते हैं—",
            "और सामी कहते हैं, वरदान तथा श्राप से पार निकलकर माणिक बन जाते हैं!",
        ],
        "en": [
            "No worldly or heavenly yardstick captures lovers' radiance;",
            "Anxiety over others plus merit-and-sin fret washed right off.",
            "Worshipping God in boundless, undivided unity—",
            "Clearing blessing and curse, says Saami, they turn radiant rubies!",
        ],
        "poetic_hi": (
            "प्रेमियों का प्रताप न समझे लोक-परलोक कोय,\n"
            "मिट गई मन से पर-चिंता पुण्य-पाप की सोय;\n"
            "ऐन अभेद भगति करें वे अमाप भगवान—\n"
            "वर-श्राप लाँघ लाल हुए सामी सदा महान।"
        ),
        "poetic_en": (
            "Neither heaven nor street clocks can clock a lover's power,\n"
            "Worrying what neighbors whisper wilted in an hour.\n"
            "Boundless undivided love fills every open view—\n"
            "Past blessing and past curse alike, bright rubies glowing through."
        ),
        "explanation_hi": "'पर चिंता' का विसर्जन होते ही पुण्य-पाप के डर का आधा बोझ अपने आप झड़ जाता है।",
        "explanation_en": "Drop worry over neighbors' verdicts, and half of guilt packs up and leaves.",
    },
    {
        "uid": "saami_prema_be_038",
        "sloka_num": 125,
        "orig_sloka_num": 38,
        "sub_section": "Prema (Be)",
        "book_page": 101,
        "pdf_page": 610,
        "variants_note": "Part 2 Prema (Be) #38",
        "lines_dev": [
            "प्रेमिन जो प्रतापु, प्रगटु लोक परलोक में,",
            "मिटियो जंहिंजे मन मूं, सामी पुंन पापु,",
            "भगति करिनि भगवान जी, ऐनु अभेदु अमापु,",
            "वेरी वरु सरापु, कंहिंखे ॾिनि कीनकी।",
        ],
        "lines_roman": [
            "premina jo pratāpu, pragaṭu loka paraloka meṁ,",
            "miṭiyo jaṁhiṁje mana mūṁ, sāmī puṁna pāpu,",
            "bhagati karini bhagavāna jī, ainu abhedu amāpu,",
            "verī varu sarāpu, kaṁhiṁkhe ɗini kīnakī.",
        ],
        "hi": [
            "प्रेमियों का तेज इस लोक और परलोक दोनों में प्रकट होकर दमकता है;",
            "उनके मन से, सामी कहते हैं, पुण्य और पाप की संकीर्ण गिनती मिट गई।",
            "वे भगवान की अद्वैत और असीम भक्ति में लीन रहते हैं—",
            "और क्रोध में आकर किसी को कभी वरदान या श्राप नहीं बाँटते!",
        ],
        "en": [
            "The majesty of lovers gleams visibly across both worlds;",
            "Narrow merit-and-sin tallies wiped cleanly away, says Saami.",
            "Steeped in undivided, immeasurable worship of God—",
            "Never out of temper do they throw blessings or curses at anyone!",
        ],
        "poetic_hi": (
            "प्रेमियों का प्रताप है प्रगट लोक-परलोक,\n"
            "सामी मन से मिट गया पुण्य-पाप का शोक;\n"
            "अभेद अमाप भगति करें वे अटल विश्वास—\n"
            "कभी न दें वर-श्राप वे, रखें समता पास।"
        ),
        "poetic_en": (
            "Lovers shine unmistakably across both worlds wide,\n"
            "Petty merit-and-sin columns vanished cleanly inside.\n"
            "Steeped in undivided worship past arithmetic's grasp—\n"
            "They never hurl wild curses or hold favors in a clasp."
        ),
        "explanation_hi": "सच्चा संत वर-श्राप के खेल में नहीं पड़ता; वह सबके प्रति एक सी करुणा बनाए रखता है।",
        "explanation_en": "True saints refuse the blessing-and-curse business—steady goodwill handles everyone alike.",
    },
    {
        "uid": "saami_prema_be_039",
        "sloka_num": 126,
        "orig_sloka_num": 39,
        "sub_section": "Prema (Be)",
        "book_page": 101,
        "pdf_page": 610,
        "variants_note": "fn.1 सुंदरता (beauty); bold crossing of dry-river without water!",
        "lines_dev": [
            "बिना नीर नंदी, सामी लोड़ी संसी मथे,",
            "को प्रेमी लंघी पारि पियो, काबू कमर बधी,",
            "रखी न रतीअ जेतरी, चित में चंगी मंदी,",
            "ॼाणी सभु संदी, आवा अनीथ लअल जी।",
        ],
        "lines_roman": [
            "binā nīra naṁdī, sāmī loṛī saṁsī mathe,",
            "ko premī laṁghī pāri piyo, kābū kamara badhī,",
            "rakhī na ratīa jetarī, cita meṁ caṁgī maṁdī,",
            "ñāṇī sabhu saṁdī, āvā anītha laala jī.",
        ],
        "hi": [
            "संदेह और कल्पना की इस बिना पानी की नदी को पार करना बड़ा कठिन था;",
            "पर कोई हिम्मतवाला प्रेमी कमर कसकर उस पार निकल ही गया।",
            "उसने अपने चित्त में रत्ती भर भी अच्छा-बुरा का भेद नहीं रखा—",
            "सब कुछ उस असीम लाल (प्रभु) की ही सुंदर रचना जानकर!",
        ],
        "en": [
            "Across the waterless river of imagined doubt, says Saami,",
            "One steady lover cinched their belt and walked cleanly across.",
            "Keeping not a single grain of 'good' vs 'bad' inside the mind—",
            "Knowing all things as the radiance of the boundless Ruby!",
        ],
        "poetic_hi": (
            "बिन पानी की नंदी बीच संसो की है धार,\n"
            "कमर कस कोइ प्रेमी ही लाँघ उतरा पार;\n"
            "रत्ती भर न रखा चित में अच्छा-बुरा विचार—\n"
            "अनीथ लाल की सुंदरता देखी सब संसार।"
        ),
        "poetic_en": (
            "Across the dry illusion-river filled with imaginary roar,\n"
            "One belted lover strode right over to the other shore.\n"
            "Zero grain of 'good-and-bad' tucked tight behind the brow—\n"
            "Reading all as beauty from the Boundless Ruby now."
        ),
        "explanation_hi": "'बिना नीर नंदी'—जो नदी हमारे डर से बनी है उसमें असल में पानी है ही नहीं; कमर कसो और चल पड़ो!",
        "explanation_en": "That scary river blocking your road is dry dust—cinch your belt and walk right over.",
    },
    {
        "uid": "saami_prema_be_040",
        "sloka_num": 127,
        "orig_sloka_num": 40,
        "sub_section": "Prema (Be)",
        "book_page": 102,
        "pdf_page": 611,
        "variants_note": "Part 2 Prema (Be) #40",
        "lines_dev": [
            "परची जंहिं पीतो, पाक पियालो प्रेम जो,",
            "मिली तंहिं महबूब सां, जनमु अमोलु जीतो,",
            "सामी सिक अगम जो, सिरु सदके कीतो,",
            "कोही कलिपत, वेही न विच बाजार में।",
        ],
        "lines_roman": [
            "paracī jaṁhiṁ pīto, pāka piyālo prema jo,",
            "milī taṁhiṁ mahabūba sāṁ, janamu amolu jīto,",
            "sāmī sika agama jo, siru sadake kīto,",
            "kohī kalipata, vehī na vica bāzāra meṁ.",
        ],
        "hi": [
            "जिसने रीझकर प्रेम का निर्मल प्याला पी लिया,",
            "उसने प्रियतम से मिलकर यह अनमोल जीवन जीत लिया।",
            "अगम की तड़प में अपना सिर न्यौछावर कर देने वाला, सामी कहते हैं,",
            "कल्पना के झूठे बाज़ार के बीच दोबारा भटकने क्यों बैठेगा?",
        ],
        "en": [
            "Who joyfully drank the spotless goblet of love,",
            "Joined the Beloved and won this priceless birth.",
            "Having offered pride for the Unfathomable, says Saami—",
            "Why would they ever sit haggling in illusion's bazaar?",
        ],
        "poetic_hi": (
            "रीझ के जिसने पीया पाक प्रेम का प्याला,\n"
            "मिल महबूब से अमोल जनम जीत निकाला;\n"
            "अगम सिक पे वार के सिर सामी निर्विकार—\n"
            "कलिपत बीच भटकने क्यों बैठे बाजार?"
        ),
        "poetic_en": (
            "Who smiled and drank love's spotless goblet to the base,\n"
            "Won this priceless lifetime inside the Beloved's grace.\n"
            "Trading pride for Unseen longing, settled calm and clear—\n"
            "Why go haggle back inside illusion's marketplace here?"
        ),
        "explanation_hi": "जिसने असली खज़ाना पा लिया हो वह फिर कंकड़ों के बाज़ार में सौदेबाज़ी नहीं करता।",
        "explanation_en": "Once the real pearl sits in your pocket, haggling over beads loses its thrill.",
    },
    {
        "uid": "saami_prema_be_041",
        "sloka_num": 128,
        "orig_sloka_num": 41,
        "sub_section": "Prema (Be)",
        "book_page": 102,
        "pdf_page": 611,
        "variants_note": "Part 2 Prema (Be) #41",
        "lines_dev": [
            "प्रेमी मुंहु भनियो, लिकी छिपी कीनकी,",
            "खज़ानो खुशीअ जो, लधो जंहिं तनियो,",
            "संसो आतम जीअ जो, सामी कटी सटियो,",
            "कानी ख़ास कटियो, सथ साध संगति जो।",
        ],
        "lines_roman": [
            "premī muṁhu bhaniyo, likī chipī kīnakī,",
            "khazāno khuśīa jo, ladho jaṁhiṁ taniyo,",
            "saṁso ātama jīa jo, sāmī kaṭī saṭiyo,",
            "kānī khāsa kaṭiyo, satha sādha saṁgati jo.",
        ],
        "hi": [
            "प्रेमी खुलकर सामने आ गया—वह कुछ छिपाकर या दुबककर नहीं चलता;",
            "उसने तन के भीतर ही आनंद का असली ख़ज़ाना खोज लिया है।",
            "सामी कहते हैं, उसने आत्मा और जीव से जुड़ा सारा संदेह काट फेंका—",
            "और साधु-संगत के साथ रहकर अपना जीवन-दायित्व उत्तम रीति से पूरा किया!",
        ],
        "en": [
            "The lover stepped out plainly, hiding nothing in the dark;",
            "Unearthing the whole treasury of joy inside themselves.",
            "Slicing doubt about Self and soul cleanly off, says Saami—",
            "They finished their earthly task briskly inside saints' company!",
        ],
        "poetic_hi": (
            "प्रेमी खुल के सामने आया, न छिपा कोई भाव,\n"
            "पा लिया ख़ुशी-खज़ाना तन में सहज स्वभाव;\n"
            "आतम-जीव का संसो सामी काट दिया तमाम—\n"
            "साध-संगति संग पूरा किया जीवन-काम।"
        ),
        "poetic_en": (
            "True love walks in plain view, hiding zero secrets tight,\n"
            "Finding joy's deep treasury inside its own daylight.\n"
            "Slicing every riddle clean, says Saami, light and glad—\n"
            "Finishing the errand smoothly with the friends they had."
        ),
        "explanation_hi": "'खज़ानो खुशीअ जो'—सच्चा ख़ज़ाना बाहर तहखाने में नहीं, भीतर छिपे संदेह को काटने पर खुलता है।",
        "explanation_en": "Cut the single knot of doubt, and the vault of gladness springs open on its own.",
    },
    {
        "uid": "saami_prema_be_042",
        "sloka_num": 129,
        "orig_sloka_num": 42,
        "sub_section": "Prema (Be)",
        "book_page": 102,
        "pdf_page": 611,
        "variants_note": "fn.1 चमड़े जी टीलही; fn.2 कंकड़/कील (pebble/nail)",
        "lines_dev": [
            "सामी सज्जणु सिकी, गोलाई लधो जंहिं गोठ में,",
            "सदा माणे सार सुखु, सो प्रेमी पलके,",
            "वञी कीन विसनि जां, तमअ में तिरके,",
            "ॼाणे सो तिक के, अंदर बाहर आत्मा।",
        ],
        "lines_roman": [
            "sāmī sajjaṇu sikī, golāī ladho jaṁhiṁ goṭha meṁ,",
            "sadā māṇe sāra sukhu, so premī palake,",
            "vañī kīna visani jāṁ, tamaa meṁ tirake,",
            "ñāṇe so tika ke, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने तड़पकर अपने ही गाँव में प्रियतम को खोज लिया,",
            "वह प्रेमी हर पल सार-सुख का आनंद भोगता है।",
            "वह लालच और वासनाओं की फिसलन में कभी नहीं गिरता—",
            "क्योंकि वह जानता है कि अंदर-बाहर एक ही आत्मा विराजमान है!",
        ],
        "en": [
            "Who yearned and found the Beloved right inside their own village, says Saami,",
            "Savors the marrow of bliss at every passing blink.",
            "Never slipping into greed's oily trap—",
            "Knowing one single Self fills both inside and out!",
        ],
        "poetic_hi": (
            "सामी सिक से जिनने खोजा साजन निज ही गाँव,\n"
            "हर पलक माणे सार-सुख, ठंडी अटल छाँव;\n"
            "लालच में कभी न फिसले विषयों के साथ—\n"
            "भीतर-बाहर इक आतम जाने सदा निवास।"
        ),
        "poetic_en": (
            "Who longed and found the Friend right down their native lane,\n"
            "Tastes joy's essential honey through sunshine and rain.\n"
            "Unbothered by the slick incline of greed or flashy pride—\n"
            "Seeing one Self filling outside equally with inside."
        ),
        "explanation_hi": "'अंदर बाहर आत्मा'—जहाँ अंदर-बाहर एक दिखते हैं, वहाँ लालच करने को कुछ बचता ही नहीं।",
        "explanation_en": "Greed shrinks to zero once inside and outside turn out to be the same room.",
    },
    {
        "uid": "saami_prema_be_043",
        "sloka_num": 130,
        "orig_sloka_num": 43,
        "sub_section": "Prema (Be)",
        "book_page": 103,
        "pdf_page": 612,
        "variants_note": "fn.1 ख़ालिस/निर्मल (pure/unmixed); Prem-Nagar! (Be #44 exact doublet of Alif #3 skipped)",
        "lines_dev": [
            "माहिल मर जीतो, सामी मोटी न मरे,",
            "पातो प्रेम नगर में, लखी जंहिं लियो,",
            "ॾिसी ॾिसण हार खे, थियो ख़ालिस कीमिया,",
            "ॾेई तद लकीओ, सुम्हियो सुखपति सेज ते।",
        ],
        "lines_roman": [
            "māhila mara jīto, sāmī moṭī na mare,",
            "pāto prema nagara meṁ, lakhī jaṁhiṁ liyo,",
            "ɗisī ɗisaṇa hāra khe, thiyo khālisa kīmiyā,",
            "ɗeī tada lakīo, sumhiyo sukhapati seja te.",
        ],
        "hi": [
            "जो मिलन में जीते-जी मर चुका है, सामी कहते हैं, वह दोबारा नहीं मरता;",
            "प्रेम-नगर में उसने अपना असली घर और सौभाग्य पा लिया।",
            "देखने वाले साक्षी को देखकर वह शुद्ध रसायन (सोना) बन गया—",
            "और सब चिंताएँ हटाकर सुख-सम्राट की सेज पर निश्चिंत सो गया!",
        ],
        "en": [
            "Who died alive inside union never dies again, says Saami;",
            "Right inside Love-Town they claimed their permanent share.",
            "Gazing upon the Seer turned them pure alchemical gold—",
            "Dropping all cares, they sleep easy on royalty's couch!",
        ],
        "poetic_hi": (
            "मिलन में जो जीते-जी मरा, न मरे दोबारा सामी,\n"
            "प्रेम-नगर में पाया अपना घर अनमोल नामी;\n"
            "देखनहार को देख हुआ ख़ालिस सोना-सार—\n"
            "सुखपति की सेज सोया चिंता छोड़ अपार।"
        ),
        "poetic_en": (
            "Die alive inside union, and death runs out of tricks,\n"
            "Inside Love-Town every roof stands firm without loose bricks.\n"
            "One look at the true Seer turns iron gold overnight—\n"
            "Stretching out on sovereign peace beneath a steady light."
        ),
        "explanation_hi": "'प्रेम नगर' और 'ख़ालिस कीमिया'—जहाँ देखने वाला दिख जाए, वहाँ मृत्यु का भय सदा को मिट जाता है।",
        "explanation_en": "Meet the Watcher inside Love-Town and watch fear of death evaporate into gold.",
    },
    {
        "uid": "saami_prema_be_045",
        "sloka_num": 131,
        "orig_sloka_num": 45,
        "sub_section": "Prema (Be)",
        "book_page": 103,
        "pdf_page": 612,
        "variants_note": "fn.2 समुझियो; print Be #44 skipped (exact doublet of Prema Alif #3)",
        "lines_dev": [
            "जंहिं प्रेमीअ बुझो, ऐन इशारो अनीथी,",
            "सामी ख़ामु ख़ियालु तंहिं, सटी सभु विधो,",
            "जग में जग जेहड़ो थी, हली हलीम सिधो,",
            "मरी मिलु गिॾो, परमेसर खे प्रीति सां।",
        ],
        "lines_roman": [
            "jaṁhiṁ premīa bujho, aina iśāro anīthī,",
            "sāmī khāmu khiyālu taṁhiṁ, saṭī sabhu vidho,",
            "jaga meṁ jaga jehaṛo thī, halī halīma sidho,",
            "marī milu giɗo, paramesara khe prīti sāṁ.",
        ],
        "hi": [
            "जिस प्रेमी ने उस असीम प्रभु का स्पष्ट इशारा बूझ लिया,",
            "सामी कहते हैं, उसने सारे कच्चे ख़्याल निकालकर बाहर फेंक दिए।",
            "संसार में आम लोगों जैसा विनम्र और सीधा बनकर चलते हुए,",
            "वह अहं को मारकर प्रीति के साथ परमेश्वर से एकाकार हो गया!",
        ],
        "en": [
            "The lover who read the Boundless One's plain signal,",
            "Tossed every half-baked notion cleanly out, says Saami.",
            "Walking meekly through the world just like ordinary folk—",
            "Dying to ego, they merged tenderly into the Supreme!",
        ],
        "poetic_hi": (
            "जिस प्रेमी ने बूझ लिया अनीथ इशारा साफ़,\n"
            "कच्चे ख़याल सामी सब किए दिल से माफ़;\n"
            "जग में आम सा बन चला नम्र और सीधा—\n"
            "आपा मार प्रीत संग मिला परमेसर गीता।"
        ),
        "poetic_en": (
            "Once the clear boundless hint landed home inside,\n"
            "All half-baked theories got swept neatly outside.\n"
            "Strolling humbly through the crowd plain as everyday bread—\n"
            "Ego laid down softly, love merged where the Lord led."
        ),
        "explanation_hi": "'हलीम सिधो'—सच्चा ज्ञानी ऊँचे आसन पर अकड़ता नहीं; वह सबसे मीठा और सीधा बनकर चलता है।",
        "explanation_en": "Skip lofty airs; real understanding walks the street gently, plain as ordinary neighbors.",
    },
    {
        "uid": "saami_prema_be_046",
        "sloka_num": 132,
        "orig_sloka_num": 46,
        "sub_section": "Prema (Be)",
        "book_page": 104,
        "pdf_page": 613,
        "variants_note": "Part 2 Prema (Be) #46 grand finale! Closes Prema chapter before Nehu p.614!",
        "lines_dev": [
            "सामी संत सिधो, वचनु चवनि विसाह जो,",
            "कोड़न में कंहिं हिकड़ी, पके प्रेमीअ बुधो,",
            "सुखु दुखु जंहिं संसार जो, सटी सभु विधो,",
            "मरी मिलु गिॾो, परमेसर खे प्रीति सां।",
        ],
        "lines_roman": [
            "sāmī saṁta sidho, vacanu cavani visāha jo,",
            "koṛana meṁ kaṁhiṁ hikaṛī, pake premīa budho,",
            "sukhu dukhu jaṁhiṁ saṁsāra jo, saṭī sabhu vidho,",
            "marī milu giɗo, paramesara khe prīti sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सच्चे और सिद्ध संत भरोसे का सीधा वचन सुनाते हैं,",
            "पर करोड़ों में किसी एक पक्के प्रेमी ने ही उसे ठीक से सुना।",
            "संसार के सुख और दुख दोनों को उसने उतारकर फेंक दिया—",
            "और अहंकार को मिटाकर प्रीति के साथ सीधे परमेश्वर में समा गया!",
        ],
        "en": [
            "Realized saints deliver a straight, trustworthy word, says Saami—",
            "Yet scarcely one seasoned lover in millions truly hears it.",
            "Tossing both worldly comfort and worldly grief aside,",
            "Dying to ego, they merge lovingly into the Lord Supreme!",
        ],
        "poetic_hi": (
            "सच्चे संत सीधा कहें विसाह वाला वचन,\n"
            "करोड़ों में कोइ पका प्रेमी ही सुनता मन;\n"
            "सुख-दुख जग के दोनों जिसने फेंके उतार—\n"
            "सामी आपा मार मिला परमेसर के द्वार।"
        ),
        "poetic_en": (
            "Steady saints speak plain truth built on solid ground,\n"
            "Yet scarcely one ripe ear among ten million hears the sound.\n"
            "Tossing both applause and bruise equally behind—\n"
            "Dying to pride, they melt in love inside the Sovereign mind."
        ),
        "explanation_hi": "प्रेम अध्याय का अंतिम श्लोक (132वाँ!): संतों का सीधा वचन सुन, सुख-दुख त्याग और प्रीति से एक हो जा!",
        "explanation_en": "Closing Prema (#132): hear straight truth, drop gain and grief alike, and merge in love.",
    },
]
