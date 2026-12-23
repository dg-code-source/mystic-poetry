#!/usr/bin/env python3
"""Batch 5.3d: Murkha (Be) #1-24 (san_0570.pdf pp.103-110, book pp.88-95).

Chapter sloka_num: 70..93 (orig_sloka_num: 1..24 under sub_section 'Murkha (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "murkha"
CHAPTER_UID = "saami_ang_07_murkha"

CHAPTER_META_OVERRIDE = {
    "title": "मूरख प्रकरण 1: अमोलकु आहे, माणकु देही दीप रतनु",
    "theme": "मूढ़ मन की चेतावनी, मानव-जन्म का मूल्य और विवेक (भाग 1, अलिफ़ 1–69 व बे 1–24)",
    "theme_en": "Warnings to the Deluded Mind and Value of Human Birth (Part 1, Alif #1–69 & Be #1–24)",
    "source_ref": "san_0570 Part 1, book pp. 65–95 (PDF pp. 80–110), Murkha (Alif #1–69, Be #1–24)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (मूरख अलिफ़ 1–69 व बे 1–24)\n"
        "1. **अमोलक माणक और घर में राम (अलिफ़ 1–21)**: अमूल्य आत्म-मणि को छोड़कर बाहर खोजना और हठ में विष खाना मूढ़ मन की भूल है।\n"
        "2. **सत्य का एक अक्षर और शह-रग की निकटता (अलिफ़ 22–69)**: काग़ज़ों और कोरे पांडित्य से परे जो प्रभु कंठ की शह-रग से भी पास है, उसे भीतर के मेहराण में उतरकर जाना जाता है।\n"
        "3. **बेहद बेगम पुर और लैला-मजनूं की मस्ती (बे 1–24)**: 'मूरख (बे)' में सामी एक ओर राणा-राव-मज़दूर सबको मिटाने वाले काल की चेतावनी देते हैं, तो दूसरी ओर मजनूं जैसी एकाग्र प्रीति और रविदास-सदृश 'बेहद बेगम पुर' (शोक-रहित असीम नगर) के शासन का उद्घोष करते हैं!"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_murkha_be_001",
        "sloka_num": 70,
        "orig_sloka_num": 1,
        "sub_section": "Murkha (Be)",
        "book_page": 88,
        "pdf_page": 103,
        "variants_note": "opens Murkha (Be); 'अनीतु आतम अनु' = undivided Self-bliss",
        "lines_dev": [
            "माया मंझि मॻनु, मूरख रहनि मति रे,",
            "जुदा जाणी पाण खे, धारिनि नाना तनु,",
            "सामी सिक वारनि खे, मिलियो आतमु धनु,",
            "अनीतु आतम अनु, सफ़ा कियाईं सुरति सां।",
        ],
        "lines_roman": [
            "māyā maṁjhi maɠanu, mūrakha rahani mati re,",
            "judā jāṇī pāṇa khe, dhārini nānā tanu,",
            "sāmī sika vārani khe, miliyo ātamu dhanu,",
            "anītu ātama anu, saphā kiyāīṁ surati sāṁ.",
        ],
        "hi": [
            "विवेकहीन मूर्ख लोग माया के भीतर ही मग्न रहते हैं,",
            "स्वयं को अलग (जुदा) जानकर वे नाना शरीर धारण करते फिरते हैं,",
            "सामी कहते हैं, जबकि सच्ची लगन वालों को आत्म-धन प्राप्त हो गया—",
            "और उन्होंने निर्मल सुरति से उस अद्वैत आत्म-अन्न (रस) को स्वच्छ-प्रकट कर लिया।",
        ],
        "en": [
            "Mindless fools stay deeply absorbed inside Maya,",
            "Deeming themselves separate, they put on body after body;",
            "Yet to yearning lovers, says Saami, came the wealth of the Self—",
            "Clearing pure Self-sustenance through steady mindfulness.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख माया में ही मगन रहते हैं,\n"
            "खुद को जुदा जान नाना तन धरते रहते हैं;\n"
            "सच्ची सिक वालों को सामी आतम-धन मिला—\n"
            "सुरति से उन्होंने अद्वैत रस उजला कर लिया!"
        ),
        "poetic_en": (
            "Unthinking fools sit wholly drowned in Maya's painted scene,\n"
            "Assuming themselves cut apart, wearing body after screen.\n"
            "Yet yearning lovers claim the wealth of Being deep inside—\n"
            "Refining pure Self-nectar where quiet attention glides."
        ),
        "explanation_hi": "'मूरख (बे)' का आरंभ ही सुंदर विरोधाभास से होता है—एक ओर मूर्ख माया में मग्न होकर अनेक जन्म धरता है, दूसरी ओर सच्ची 'सिक' (तड़प) वाला साधक सुरति से आत्म-धन पा लेता है।",
        "explanation_en": "Opening Murkha (Be), longing for Truth ('sika') contrasts sharply with immersion in Maya, lifting the seeker out of endless rebirth.",
    },
    {
        "uid": "saami_murkha_be_002",
        "sloka_num": 71,
        "orig_sloka_num": 2,
        "sub_section": "Murkha (Be)",
        "book_page": 88,
        "pdf_page": 103,
        "variants_note": "paired with #1; 'सहज सुखु' & finding Self-wealth right inside the house",
        "lines_dev": [
            "माया मंझि मॻनु, मूरख रहनि मति रे,",
            "जुदा जाणी पाण खे, धारिनि नाना तनु,",
            "सामी माणी सहजु सुखु, को परेमी पूरनु,",
            "अनीतु आतम धनु, घरी लधो जंहिं घर मों।",
        ],
        "lines_roman": [
            "māyā maṁjhi maɠanu, mūrakha rahani mati re,",
            "judā jāṇī pāṇa khe, dhārini nānā tanu,",
            "sāmī māṇī sahaju sukhu, ko paremī pūranu,",
            "anītu ātama dhanu, gharī ladho jaṁhiṁ ghara moṁ.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया के भीतर ही डूबे रहते हैं,",
            "स्वयं को अलग जानकर वे नाना शरीर धारण करते रहते हैं,",
            "सामी कहते हैं, कोई पूर्ण प्रेमी ही सहज सुख का आनंद लेता है,",
            "जिसने घड़ी भर में ही अपने घर के भीतर उस अद्वैत आत्म-धन को पा लिया।",
        ],
        "en": [
            "Senseless fools remain steeped deep inside Maya,",
            "Thinking themselves separate, they assume form after form;",
            "Only some complete lover savors effortless joy, says Saami—",
            "Discovering right inside his house the undivided wealth of the Self.",
        ],
        "poetic_hi": (
            "माया में डूबे मूर्ख बिन मति भटकते हैं,\n"
            "खुद को जुदा जान नाना तन धारते हैं;\n"
            "कोई पूरा प्रेमी सहज सुख पाता सामी—\n"
            "पल भर में घर भीतर अद्वैत धन लूटा है!"
        ),
        "poetic_en": (
            "Sunk deep in Maya, witless fools wander lost and blind,\n"
            "Taking on body after body with separateness in mind.\n"
            "One complete lover tastes spontaneous joy without a roam—\n"
            "Finding the Self's immortal wealth right inside his home."
        ),
        "explanation_hi": "'घरी लधो जंहिं घर मों'—आत्म-धन किसी लंबी यात्रा के अंत में नहीं, बल्कि क्षण भर में अपने ही घर के भीतर मिल जाता है।",
        "explanation_en": "Undivided wealth is never miles away; one honest turn indoors finds it inside a single hour.",
    },
    {
        "uid": "saami_murkha_be_003",
        "sloka_num": 72,
        "orig_sloka_num": 3,
        "sub_section": "Murkha (Be)",
        "book_page": 88,
        "pdf_page": 103,
        "variants_note": "vivid ruby-body metaphor: 'कोहिनि माणकु तनु'",
        "lines_dev": [
            "माया मंझि मॻनु, मूरख रहनि मति रे,",
            "भोॻी भोॻ भरम जा, कोहिनि माणकु तनु,",
            "जाणी सुखु सरूप जो, जाॻियो साधूजनु,",
            "मेटी सभु मदनु, सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "māyā maṁjhi maɠanu, mūrakha rahani mati re,",
            "bhoɠī bhoɠa bharama jā, kohini māṇaku tanu,",
            "jāṇī sukhu sarūpa jo, jāɠiyo sādhūjanu,",
            "meṭī sabhu madanu, sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया के भीतर मग्न रहते हैं,",
            "भ्रम के भोग भोगते हुए वे इस माणक जैसे शरीर को व्यर्थ काट-गँवा देते हैं,",
            "पर जागा हुआ साधुजन अपने स्वरूप का सच्चा सुख जान लेता है—",
            "और सारी कामना-वासना मिटाकर, सामी कहते हैं, वह परम शीतल हो जाता है।",
        ],
        "en": [
            "Senseless fools stay absorbed inside Maya,",
            "Chasing illusory pleasures, they squander this ruby body;",
            "Yet the awakened saint knows the bliss of his true Form—",
            "Erasing every fever of passion, says Saami, he grows deeply cool.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख माया में मगन रहते हैं,\n"
            "भरम के भोगों में माणक-तन काट देते हैं;\n"
            "जागे साधु ने निज स्वरूप का सुख जान लिया—\n"
            "सामी! वासना मिटा भीतर तक शीतल हो गया!"
        ),
        "poetic_en": (
            "Unthinking fools drown wholly in Maya's shining flood,\n"
            "Spending this ruby body on desires of flesh and blood.\n"
            "The waking saint discovers the bliss of true Being alone—\n"
            "Quenching every passion's fire to grow cool as stone."
        ),
        "explanation_hi": "भोग शरीर को गर्म और क्षीण करते हैं; आत्म-सुख संपूर्ण वासना मिटाकर अंतःकरण को शीतल कर देता है।",
        "explanation_en": "Chasing cravings spends the ruby body for heat; true Self-bliss cools passion into calm.",
    },
    {
        "uid": "saami_murkha_be_004",
        "sloka_num": 73,
        "orig_sloka_num": 4,
        "sub_section": "Murkha (Be)",
        "book_page": 89,
        "pdf_page": 104,
        "variants_note": "mirrors #3; emphasizes tasting 'सुखु सरूप जो'",
        "lines_dev": [
            "माया मंझि परसनु, मूरख रहनि मति रे,",
            "भोॻी भोॻ भरम जा, कोहिनि माणकु तनु,",
            "माणी सुखु सरूप जो, को जाॻियो साधूजनु,",
            "मेटी सभु मदनु, सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "māyā maṁjhi parasanu, mūrakha rahani mati re,",
            "bhoɠī bhoɠa bharama jā, kohini māṇaku tanu,",
            "māṇī sukhu sarūpa jo, ko jāɠiyo sādhūjanu,",
            "meṭī sabhu madanu, sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया के बीच ही प्रसन्न बने रहते हैं,",
            "भ्रम के भोग भोगते हुए वे इस माणक-देह को नष्ट कर लेते हैं,",
            "कोई जागा हुआ साधुजन ही निज स्वरूप का सच्चा सुख भोगता है,",
            "सामी कहते हैं, समस्त वासना-मद मिटाकर वह परम शीतल हो जाता है।",
        ],
        "en": [
            "Mindless fools stay delighted right inside Maya,",
            "Wasting this ruby body on imagined pleasures;",
            "Only some awakened saint savors the joy of true Being—",
            "Clearing every passion away, says Saami, he cools in serene peace.",
        ],
        "poetic_hi": (
            "माया में ही मूर्ख बड़े प्रसन्न डोलते हैं,\n"
            "भरम के भोगों में माणक-तन घोलते हैं;\n"
            "कोई जागा साधु निज रूप का सुख चखता सामी—\n"
            "सारा मद मिटाकर शीतल शांति में बसता है!"
        ),
        "poetic_en": (
            "Delighted inside illusion, fools spend their days in play,\n"
            "Grinding this ruby body down on dreams that melt away.\n"
            "One waking saint tastes steady joy inside his own pure Form—\n"
            "Wiping passion clean away to stay cool past the storm."
        ),
        "explanation_hi": "जब तक केवल माया में ही प्रसन्नता ('परसनु') दिखती है, तब तक स्वरूप-सुख के स्वाद का अवसर नहीं मिलता।",
        "explanation_en": "Finding pleasure only in illusion hides the far cooler joy of tasting one's true Form.",
    },
    {
        "uid": "saami_murkha_be_005",
        "sloka_num": 74,
        "orig_sloka_num": 5,
        "sub_section": "Murkha (Be)",
        "book_page": 89,
        "pdf_page": 104,
        "variants_note": "gl. निर ईमान = अहंकार बिना; echoes Maya (Be) #14 (Death with drawn bow)",
        "lines_dev": [
            "माया मंझि मस्तान, मूरख रहनि मति रे,",
            "कालु न ॾिसनि कंध ते, कसियो वेठो कान,",
            "वरतनि वेद विचार सां, नेही निर ईमान,",
            "भगति ॾिनी भगवान, जंहिंके परची पांहिंजी।",
        ],
        "lines_roman": [
            "māyā maṁjhi mastāna, mūrakha rahani mati re,",
            "kālu na ɗisani kaṁdha te, kasiyo veṭho kāna,",
            "varatani veda vicāra sāṁ, nehī nira īmāna,",
            "bhagati ɗinī bhagavāna, jaṁhiṁke paracī pāṁhiṁjī.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया के भीतर मदमस्त बने पड़े हैं,",
            "वे अपने कंधे पर ही बाण ताने बैठे काल को नहीं देखते,",
            "अहंकार-रहित सच्चे प्रेमी वेद-विचार से जीवन चलाते हैं,",
            "प्रसन्न होकर भगवान ने उन्हीं को अपनी पावन भक्ति प्रदान की है।",
        ],
        "en": [
            "Mindless fools linger intoxicated inside Maya,",
            "Blind to Death perched on their shoulder with arrow drawn;",
            "Humble lovers live faithfully by Vedantic reflection—",
            "And God, delighted with them, bestows His own devotion.",
        ],
        "poetic_hi": (
            "माया में मदमस्त मूर्ख बेसुध सोते हैं,\n"
            "कंधे पर तीर ताने काल को न देखते हैं;\n"
            "निष्काम प्रेमी वेद-विचार संग चलते—\n"
            "भगवान रीझकर उन्हें अपनी भक्ति देते हैं!"
        ),
        "poetic_en": (
            "Drunken in illusion, fools laugh through fleeting hours,\n"
            "Blind to Death perched on their shoulder with drawn bow of power.\n"
            "Ego-free lovers steer their days by Vedant's quiet light—\n"
            "And pleased, God gives them His own love shining pure and bright."
        ),
        "explanation_hi": "भक्ति अर्जित व्यापार नहीं—निराभिमान होकर सत्य-विचार से चलने वाले प्रेमी को भगवान स्वयं अपना उपहार देते हैं।",
        "explanation_en": "True devotion arrives as grace to the humble seeker who lives awake beside mortality.",
    },
    {
        "uid": "saami_murkha_be_006",
        "sloka_num": 75,
        "orig_sloka_num": 6,
        "sub_section": "Murkha (Be)",
        "book_page": 89,
        "pdf_page": 104,
        "variants_note": "vivid social equalizer: 'राणा राउ मज़ूर' all turned to dust by Time!",
        "lines_dev": [
            "माया मंझि मग़रूर, मूरख रहनि मति रे,",
            "सति जाणी संसार खे, सामी सहनि सूर,",
            "कालु न ॾिसनि कंध ते, तो करे नितु कलूर,",
            "राणा राउ मज़ूर, मारी जंहिं मती किया।",
        ],
        "lines_roman": [
            "māyā maṁjhi maġarūra, mūrakha rahani mati re,",
            "sati jāṇī saṁsāra khe, sāmī sahani sūra,",
            "kālu na ɗisani kaṁdha te, to kare nitu kalūra,",
            "rāṇā rāu mazūra, mārī jaṁhiṁ matī kiyā.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया में घमंडी (मग़रूर) बने रहते हैं,",
            "संसार को सत्य मानकर, सामी कहते हैं, वे दुख-शूल सहते रहते हैं,",
            "वे अपने कंधे पर बैठे काल को नहीं देखते जो नित्य प्रहार करता रहता है—",
            "जिसने राजा, सरदार और मज़दूर—सबको मारकर मिट्टी में मिला दिया।",
        ],
        "en": [
            "Senseless fools strut proudly inside Maya,",
            "Calling the world real, says Saami, they swallow endless pain;",
            "Blind to Death sitting on their shoulder striking every hour—",
            "Turning kings, chieftains, and laborers alike straight into dust!",
        ],
        "poetic_hi": (
            "माया में घमंडी मूर्ख अकड़े रहते हैं,\n"
            "जग को सच मान सामी दुख-दर्द सहते हैं;\n"
            "कंधे पर बैठे काल को कभी न देख पाए—\n"
            "राणा, राव और मज़दूर सब मिट्टी किए आए!"
        ),
        "poetic_en": (
            "Puffed with pride in Maya, fools strut the busy street,\n"
            "Calling shadows solid while pain stays at their feet.\n"
            "Blind to Death perched on their shoulder striking hour on hour—\n"
            "Turning kings, lords, and workers alike to dust without power."
        ),
        "explanation_hi": "मृत्यु सबसे बड़ी समतावादी शक्ति है—राणा, राव और मज़दूर सबको एक ही मिट्टी बना देती है; फिर किस बात का घमंड?",
        "explanation_en": "Time treats monarch, noble, and laborer identically—leaving vanity zero ground to stand on.",
    },
    {
        "uid": "saami_murkha_be_007",
        "sloka_num": 76,
        "orig_sloka_num": 7,
        "sub_section": "Murkha (Be)",
        "book_page": 90,
        "pdf_page": 105,
        "variants_note": "gl. तमाउ = घमंड; तुर्की ताज़ी = घोड़े की नस्लें; तौर = रीति",
        "lines_dev": [
            "माया मंझि मग़रूर, मूरख रहनि मति रे,",
            "कालु न ॾिसनि कंध ते, कंदो चकनाचूर,",
            "सामी हलनि हलीमा थी, पाॻुवान भरपूर,",
            "तुर्की ताज़ी तौर, कूड़ा जाणनि कलप जा।",
        ],
        "lines_roman": [
            "māyā maṁjhi maġarūra, mūrakha rahani mati re,",
            "kālu na ɗisani kaṁdha te, kaṁdo cakanācūra,",
            "sāmī halani halīmā thī, pāɠuvāna bharapūra,",
            "turkī tāzī taura, kūṛā jāṇani kalapa jā.",
        ],
        "hi": [
            "विवेकहीन मूर्ख माया के नशे में घमंडी बने रहते हैं,",
            "वे अपने कंधे पर बैठे काल को नहीं देखते जो एक दिन चकनाचूर कर देगा,",
            "सामी कहते हैं, जबकि परम सौभाग्यशाली संत अत्यंत विनम्र होकर चलते हैं—",
            "और तुर्की-अरबी घोड़ों जैसे राजसी ठाट-बाट को कल्पना का झूठा दिखावा जानते हैं।",
        ],
        "en": [
            "Senseless fools stay puffed up inside Maya,",
            "Blind to Death ready to shatter all at a stroke;",
            "Yet truly blessed souls walk softly in humility, says Saami—",
            "Knowing royal horses and pomp as mere fantasy's false show.",
        ],
        "poetic_hi": (
            "माया में अकड़े मूर्ख घमंड में डोलते हैं,\n"
            "कंधे पर बैठा काल चकनाचूर करे यह न देखते;\n"
            "बड़भागी तो सामी विनम्र हो चला करते—\n"
            "तुर्की-ताज़ी ठाट को झूठी कल्पना समझते!"
        ),
        "poetic_en": (
            "Haughty fools parade in Maya, swollen tall with pride,\n"
            "Blind to Death perched waiting to smash them in one stride.\n"
            "Yet blessed ones walk gently in sweet humility—\n"
            "Knowing royal steeds and grandeur are hollow pageantry."
        ),
        "explanation_hi": "'हलनि हलीमा थी' (नम्रता के साथ चलना)—असली ऐश्वर्य रेशम और तुर्की घोड़ों में नहीं, विनम्र और जागरूक चाल में होता है।",
        "explanation_en": "True wealth walks humbly, recognizing pomp and display as brief theater before Time.",
    },
    {
        "uid": "saami_murkha_be_008",
        "sloka_num": 77,
        "orig_sloka_num": 8,
        "sub_section": "Murkha (Be)",
        "book_page": 90,
        "pdf_page": 105,
        "variants_note": "gl. गुरमुखी = गुरु के मुख से निकला वाक्य; trio #8-10",
        "lines_dev": [
            "जॻ में जीअ झुकी, मूरख मरनि मति रे,",
            "चाल चलनि अॻियान जी, बिना वस रुखी,",
            "मिली थियो महबूब सां, को सामी संतु सुखी,",
            "ठहरी गुरमुखी, मुख रखी मोजां करे।",
        ],
        "lines_roman": [
            "jaɠa meṁ jīa jhukī, mūrakha marani mati re,",
            "cāla calani aɠiyāna jī, binā vasa rukhī,",
            "milī thiyo mahabūba sāṁ, ko sāmī saṁtu sukhī,",
            "ṭhaharī guramukhī, mukha rakhī mojāṁ kare.",
        ],
        "hi": [
            "जगत में घुट-घुटकर विवेकहीन मूर्ख मरते रहते हैं,",
            "अज्ञान की चाल चलकर वे बिना किसी सुख-रस के रूखे जीते हैं,",
            "सामी कहते हैं, कोई संत ही प्रियतम से मिलकर सच्चा सुखी होता है—",
            "और गुरु-वचन को हृदय-मुख में स्थिर रखकर आनंद की मौज भोगता है।",
        ],
        "en": [
            "Crushed inside the world, mindless fools waste to death,",
            "Walking the dry, cheerless road of ignorance;",
            "Only some saint unites with the Beloved in joy, says Saami—",
            "Holding the Guru's living word close, reveling in bliss.",
        ],
        "poetic_hi": (
            "जग में घुट-घुट बिन मति मूर्ख मरते हैं,\n"
            "अज्ञान की रूखी चाल बिन रस चलते हैं;\n"
            "सामी! कोई संत महबूब से मिल सुखी हुआ—\n"
            "गुरु-वचन धर मुख में सहज मौज लूटता है!"
        ),
        "poetic_en": (
            "Bowed under worldly weight, fools wear down to the bone,\n"
            "Trudging ignorance's barren trail dry as dusty stone.\n"
            "One saint unites in joy beside the Beloved true—\n"
            "Treasuring the Guru's word where waves of bliss run through."
        ),
        "explanation_hi": "#8–10 की तिकड़ी में 'गुरमुखी' (गुरु के मुख से निकला जीवंत वचन) अज्ञान की रूखी चाल का मधुर विकल्प बनकर सामने आता है।",
        "explanation_en": "Treasuring the Guru's spoken word turns a dry, exhausted walk into quiet rejoicing.",
    },
    {
        "uid": "saami_murkha_be_009",
        "sloka_num": 78,
        "orig_sloka_num": 9,
        "sub_section": "Murkha (Be)",
        "book_page": 90,
        "pdf_page": 105,
        "variants_note": "gl. झुकी = हलाक/नष्ट; echoes #8",
        "lines_dev": [
            "बिना ॾुख दुखी, मूरख रहनि मति रे,",
            "परिछिन जाणी पाण खे, जनमनि मरनि झुकी,",
            "मिली थियो महबूब सां, को सामी संतु सुखी,",
            "ठहरी गुरमुखी, मुख रखी मोजां करे।",
        ],
        "lines_roman": [
            "binā ɗukha dukhī, mūrakha rahani mati re,",
            "parichina jāṇī pāṇa khe, janamani marani jhukī,",
            "milī thiyo mahabūba sāṁ, ko sāmī saṁtu sukhī,",
            "ṭhaharī guramukhī, mukha rakhī mojāṁ kare.",
        ],
        "hi": [
            "बिना किसी वास्तविक दुख के ही विवेकहीन मूर्ख दुखी बने रहते हैं,",
            "स्वयं को सीमित-अल्प मानकर वे जन्म-मरण में घुल-घुलकर मरते हैं,",
            "सामी कहते हैं, कोई संत ही प्रियतम से मिलकर सच्चा सुखी होता है—",
            "और गुरु-वचन को थामकर सहज मौज मनाता है।",
        ],
        "en": [
            "Suffering with no real sorrow, mindless fools stay miserable,",
            "Counting themselves small and cut off, they wear down in rebirth;",
            "Yet some saint meets the Beloved in joy, says Saami—",
            "Resting on the Guru's word, reveling in boundless ease.",
        ],
        "poetic_hi": (
            "बिना दुख के भी मूर्ख यूँ ही दुखी रहते हैं,\n"
            "खुद को सीमित मान जनम-मरण सहते हैं;\n"
            "कोई संत ही महबूब से मिल सुखी हुआ सामी—\n"
            "गुरु-वचन में ठहरकर सहज मौज मनाता है!"
        ),
        "poetic_en": (
            "Grieving with no true wound, fools stay anxious day and night,\n"
            "Counting themselves cramped and small in endless rebirth's plight.\n"
            "One saint unites in joy beside the Beloved dear—\n"
            "Anchored on the Guru's word in boundless peace and cheer."
        ),
        "explanation_hi": "'बिना ॾुख दुखी'—हमारा सबसे गहरा दुख अक्सर किसी वास्तविक अभाव से नहीं, बल्कि स्वयं को 'परिछिन' (छोटा-सीमित) मानने के भ्रम से जन्मता है।",
        "explanation_en": "'Miserable without real grief' captures how shrinking ourselves in thought invents sorrow out of thin air.",
    },
    {
        "uid": "saami_murkha_be_010",
        "sloka_num": 79,
        "orig_sloka_num": 10,
        "sub_section": "Murkha (Be)",
        "book_page": 91,
        "pdf_page": 106,
        "variants_note": "completes trio #8-10",
        "lines_dev": [
            "सामी सभि दुखी, मूरख रहनि मति रे,",
            "चाल चलनि अॻियान जी, बिना रस रुखी,",
            "मिली थियो महबूब सां, को साधूजनु सुखी,",
            "ठहरी गुरमुखी, मुख रखी मोजां करे।",
        ],
        "lines_roman": [
            "sāmī sabhi dukhī, mūrakha rahani mati re,",
            "cāla calani aɠiyāna jī, binā rasa rukhī,",
            "milī thiyo mahabūba sāṁ, ko sādhūjanu sukhī,",
            "ṭhaharī guramukhī, mukha rakhī mojāṁ kare.",
        ],
        "hi": [
            "सामी कहते हैं, विवेकहीन सभी मूर्ख सदा दुखी रहते हैं,",
            "अज्ञान की चाल चलकर वे बिना प्रेम-रस के रूखे जीते हैं,",
            "कोई साधुजन ही प्रियतम से मिलकर सच्चा सुखी बनता है—",
            "जो गुरु-वचन को स्थिर रखकर नित्य आनंद-मौज भोगता है।",
        ],
        "en": [
            "All mindless fools stay sorrowful, says Saami,",
            "Walking ignorance's dry road barren of living nectar;",
            "Only some saint finds happiness united with the Beloved—",
            "Steadied by the Guru's word, rejoicing endlessly.",
        ],
        "poetic_hi": (
            "सामी! बिन मति सभी मूर्ख दुखी बने रहते,\n"
            "अज्ञान की रूखी राह बिन रस चले जाते;\n"
            "कोई साधुजन ही महबूब संग सुखी हुआ—\n"
            "गुरु-वचन धर हृदय में नित मौज मनाते!"
        ),
        "poetic_en": (
            "All witless fools stay downcast, says Saami, night and morn,\n"
            "Walking ignorance's dry track tasteless, spent, and worn.\n"
            "One saint finds happiness complete beside the Beloved sweet—\n"
            "Steadied in the Guru's word where bliss and stillness meet."
        ),
        "explanation_hi": "बिना प्रेम-रस की साधना भी रूखी हो जाती है। गुरु-वचन उसे जीवन के आनंद-उत्सव में बदल देता है।",
        "explanation_en": "Closing the trio, Saami celebrates how the Guru's word fills dry routine with living sweetness.",
    },
    {
        "uid": "saami_murkha_be_011",
        "sloka_num": 80,
        "orig_sloka_num": 11,
        "sub_section": "Murkha (Be)",
        "book_page": 91,
        "pdf_page": 106,
        "variants_note": "gl. अजरु = न जलने/नष्ट होने वाला (अविनाशी)",
        "lines_dev": [
            "परमेसरु परे, मूरख जाणनि मति रे,",
            "तंहिंके ॾिसनि कीनकी, जो सभ खे सिध करे,",
            "कोड़िन में को हिकड़ो, समुझे अजरु जरे,",
            "जंहिं ते हथु धरे, सामी पूरो सतिगुरू।",
        ],
        "lines_roman": [
            "paramesaru pare, mūrakha jāṇani mati re,",
            "taṁhiṁke ɗisani kīnakī, jo sabha khe sidha kare,",
            "koṛina meṁ ko hikaṛo, samujhe ajaru jare,",
            "jaṁhiṁ te hathu dhare, sāmī pūro satigurū.",
        ],
        "hi": [
            "विवेकहीन मूर्ख परमेश्वर को कहीं बहुत दूर मानते रहते हैं,",
            "वे उसे बिल्कुल नहीं देख पाते जो सबको अस्तित्व व सिद्धि देता है,",
            "करोड़ों में कोई एक ही समझकर उस अविनाशी को धारण करता है—",
            "जिसके सिर पर, सामी कहते हैं, पूर्ण सतगुरु अपना हाथ धर देते हैं।",
        ],
        "en": [
            "Mindless fools imagine the Supreme Lord stands far away,",
            "Missing the One who makes all things flourish right here;",
            "Only one in millions understands and holds the Imperishable—",
            "The one upon whose head, says Saami, the perfect Guru lays His hand.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख परमेश्वर को दूर ही समझे,\n"
            "जो सबको सिध करे उसे ज़रा न देखे;\n"
            "करोड़ों में कोई एक अविनाशी को बूझे सामी—\n"
            "जिसके सिर पर पूर्ण सतगुरु हाथ रखे!"
        ),
        "poetic_en": (
            "Fools place the Lord beyond the clouds, impossibly away,\n"
            "Missing the One who makes each breath bloom real here today.\n"
            "One soul in millions grasps and holds the Undying close at hand—\n"
            "Blessed by the perfect Guru's palm where fear can never stand."
        ),
        "explanation_hi": "'जंहिं ते हथु धरे पूरो सतिगुरू'—सतगुरु का हाथ सिर पर आते ही दूर समझा जाने वाला परमेश्वर बिल्कुल समीप दिखने लगता है।",
        "explanation_en": "One touch of the Guru's hand pulls the seemingly distant Lord straight into immediate presence.",
    },
    {
        "uid": "saami_murkha_be_012",
        "sloka_num": 81,
        "orig_sloka_num": 12,
        "sub_section": "Murkha (Be)",
        "book_page": 91,
        "pdf_page": 106,
        "variants_note": "gl. क़सबु = धंधा; रब = परमात्मा; देवाल = मिलन की रीत",
        "lines_dev": [
            "पछम खे पूरबु, मूरख जाणनि मति रे,",
            "बिना पीर फ़क़ीर थी, करे कूड़ु क़सबु,",
            "समझे को सामी चए, महबती मतलबु,",
            "दिओ मिलण जो रबु, जंहिंके ॾसियो सतिगुरूअ।",
        ],
        "lines_roman": [
            "pachama khe pūrabu, mūrakha jāṇani mati re,",
            "binā pīra faqīra thī, kare kūṛu qasabu,",
            "samajhe ko sāmī cae, mahabatī matlabu,",
            "dio milaṇa jo rabu, jaṁhiṁke ɗasiyo satigurūa.",
        ],
        "hi": [
            "विवेकहीन मूर्ख उलटा ही समझते हैं—पश्चिम को पूर्व मान बैठते हैं,",
            "बिना सच्चे पीर-गुरु के फ़क़ीर बनकर झूठा धंधा करते फिरते हैं,",
            "सामी कहते हैं, कोई प्रेमी ही इस सच्चे मर्म (मतलब) को समझता है,",
            "जिसे सतगुरु ने रब से मिलन की असली रीत बता दी हो।",
        ],
        "en": [
            "Mindless fools read everything backward—mistaking west for east,",
            "Playing fakirs without a guide, they trade in hollow craft;",
            "Only some true lover grasps the real point, says Saami—",
            "Shown the straight way to meet God by the true Guru.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख पश्चिम को पूरब मान बैठते,\n"
            "बिन पीर फ़क़ीर बन झूठा धंधा करते;\n"
            "कोई प्रेमी ही सच्चा मतलब समझता सामी—\n"
            "जिसे सतगुरु ने रब से मिलन की राह बताई!"
        ),
        "poetic_en": (
            "Fools flip the compass upside down, calling west the east,\n"
            "Playing saints without a guide to turn faith into feast.\n"
            "Only a lover reads the hidden meaning right—\n"
            "Shown by the true Guru how to meet God in plain sight."
        ),
        "explanation_hi": "बिना सच्चे गुरु के आध्यात्मिकता केवल उलटी दिशा ('पछम खे पूरबु') और झूठे धंधे में बदल जाती है।",
        "explanation_en": "Without an authentic guide, spiritual ambition easily confuses west with east and turns devotion into trade.",
    },
    {
        "uid": "saami_murkha_be_013",
        "sloka_num": 82,
        "orig_sloka_num": 13,
        "sub_section": "Murkha (Be)",
        "book_page": 92,
        "pdf_page": 107,
        "variants_note": "vivid ferry-boat simile: temporary companions ('बेड़ीअ जो पूरु')",
        "lines_dev": [
            "जीअं बेड़ीअ जो पूरु, तीअं संगु संसार जो,",
            "तंहिं में मरनि मति रे, मूरख थी मग़रूर,",
            "विरले कंहिं सही कियो, महबतीअ मधु कूरु,",
            "जंहिंके निरमलु नूरु, सामी ॾिनो सतिगुरूअ।",
        ],
        "lines_roman": [
            "jīaṁ beṛīa jo pūru, tīaṁ saṁgu saṁsāra jo,",
            "taṁhiṁ meṁ marani mati re, mūrakha thī maġarūra,",
            "virale kaṁhiṁ sahī kiyo, mahabatīa madhu kūru,",
            "jaṁhiṁke niramalu nūru, sāmī ɗino satigurūa.",
        ],
        "hi": [
            "जैसे नाव में कुछ देर बैठे यात्रियों का साथ होता है, वैसा ही संसार का संग है,",
            "फिर भी विवेकहीन मूर्ख उसी में घमंडी होकर मरते रहते हैं,",
            "किसी विरले प्रेमी ने ही प्रेम-मधु के साथ झूठ को अलग पहचान लिया,",
            "जिसे, सामी कहते हैं, सतगुरु ने अपना निर्मल प्रकाश प्रदान किया।",
        ],
        "en": [
            "Worldly company is brief as passengers sharing one ferry ride,",
            "Yet witless fools puff up with pride and die right on board;",
            "Only some rare lover clearly weighed truth from illusion—",
            "Given the spotless light, says Saami, by the true Guru.",
        ],
        "poetic_hi": (
            "नौका की सवारी जैसा बस जग का साथ है,\n"
            "फिर भी मूर्ख घमंड में यहीं मरते जाते;\n"
            "कोई विरला प्रेमी ही सच-झूठ परख पाया—\n"
            "सामी! जिसे सतगुरु ने निर्मल नूर दिखा दिया!"
        ),
        "poetic_en": (
            "This world's companions meet like riders on a ferry boat,\n"
            "Yet foolish hearts swell tall with pride before they reach the moat.\n"
            "One rare lover sorted truth cleanly from false glitter—\n"
            "Blessed with spotless light by the Guru shining clearer."
        ),
        "explanation_hi": "'बेड़ीअ जो पूरु'—नदी पार उतरते ही सब यात्री अपनी-अपनी राह चले जाते हैं; इसलिए क्षणिक संग पर घमंड करना व्यर्थ है।",
        "explanation_en": "Passengers step off the ferry when the shore arrives; pride built on temporary company evaporates just as quickly.",
    },
    {
        "uid": "saami_murkha_be_014",
        "sloka_num": 83,
        "orig_sloka_num": 14,
        "sub_section": "Murkha (Be)",
        "book_page": 92,
        "pdf_page": 107,
        "variants_note": "gl. फाही = जाल/हालात; वहे = घूमे; नभ = आकाश; सैलु = विचरण; iconic Majnun-Layla metaphor!",
        "lines_dev": [
            "करे मति मैली, मूरख मुआ कीतरा,",
            "सामी पिया संसार जी, फाहीअ मंझि फैली,",
            "रहे नियारो नभ जान, को साधूजनु सैली,",
            "जीअं मजनून लैली, लिव सां लालु गुलालु थियो।",
        ],
        "lines_roman": [
            "kare mati mailī, mūrakha muā kītarā,",
            "sāmī piyā saṁsāra jī, phāhīa maṁjhi phailī,",
            "rahe niyāro nabha jāna, ko sādhūjanu sailī,",
            "jīaṁ majanūna lailī, liva sāṁ lālu gulālu thiyo.",
        ],
        "hi": [
            "अपनी बुद्धि मैली करके कितने ही मूर्ख मर-खप गए,",
            "सामी कहते हैं, वे संसार के फैले हुए फंदे में जा गिरे,",
            "कोई विरला साधुजन ही आकाश की भाँति अलग और मुक्त विचरता है—",
            "जैसे मजनूँ लैला की लगन में रँगकर लाल-गुलाल हो गया था!",
        ],
        "en": [
            "Soiling their own wits, countless fools passed into death,",
            "Caught inside the wide-spread snare of the world, says Saami;",
            "Only some roving saint stays free and aloof as the open sky—",
            "Dyed crimson in absorption, like Majnun lost in Layla!",
        ],
        "poetic_hi": (
            "अपनी मति मैली कर कितने मूर्ख मर गए,\n"
            "सामी! जग के फैले फंदे में सब गिर गए;\n"
            "कोई साधुजन ही गगन सा न्यारा विचर रहा—\n"
            "लैला-मजनूं सी लिव में लाल-गुलाल हो गया!"
        ),
        "poetic_en": (
            "Staining their own minds, how many fools sank out of sight,\n"
            "Snared inside the spreading net of worldly noise and fright.\n"
            "One roving saint stays free and wide as open morning sky—\n"
            "Flushed crimson like Majnun steeped in Layla's endless cry."
        ),
        "explanation_hi": "सामी अद्वैत वेदांत को मजनूँ-लैला के सूफी प्रेम से जोड़ देते हैं—सच्ची अनासक्ति केवल रूखा त्याग नहीं, बल्कि प्रियतम के रंग में लाल-गुलाल हो जाना है।",
        "explanation_en": "Pairing sky-like detachment with Majnun's crimson devotion reveals Saami's hallmark fusion of Vedanta and Sufi love.",
    },
    {
        "uid": "saami_murkha_be_015",
        "sloka_num": 84,
        "orig_sloka_num": 15,
        "sub_section": "Murkha (Be)",
        "book_page": 92,
        "pdf_page": 107,
        "variants_note": "gl. पुरुचिंता = चिंता/पाप; seeing Self with own eyes crosses the ocean",
        "lines_dev": [
            "कूड़ी कलप करे, मूरख मुआ मति रे,",
            "पवनि भव सागर में, नाना रूप धरे,",
            "पुरिचिंता पाप कों, को परेमी रहे परे,",
            "सामी ॾिसी तरे, पांहिंजी अखियन पाण खे।",
        ],
        "lines_roman": [
            "kūṛī kalapa kare, mūrakha muā mati re,",
            "pavani bhava sāgara meṁ, nānā rūpa dhare,",
            "puriciṁtā pāpa koṁ, ko paremī rahe pare,",
            "sāmī ɗisī tare, pāṁhiṁjī akhiyana pāṇa khe.",
        ],
        "hi": [
            "विवेकहीन मूर्ख झूठी कल्पनाएँ करते-करते मर गए,",
            "नाना रूप धरकर वे भवसागर में जा गिरते हैं,",
            "कोई सच्चा प्रेमी ही चिंता और पाप के पार अलिप्त रहता है—",
            "सामी कहते हैं, अपनी ही आँखों से स्वयं को देखकर वह तर जाता है।",
        ],
        "en": [
            "Spinning false fancies, mindless fools perished,",
            "Taking countless shapes, they plunge into the world-sea;",
            "Only some true lover stands far beyond worry and sin—",
            "Crossing over, says Saami, seeing his Self with his own eyes.",
        ],
        "poetic_hi": (
            "झूठी कल्पना में बिन मति मूर्ख मर गए,\n"
            "नाना रूप धर भवसागर में उतर गए;\n"
            "कोई प्रेमी ही चिंता-पाप से दूर रहता सामी—\n"
            "निज आँखों से अपना आपा देख पार उतर गए!"
        ),
        "poetic_en": (
            "Chasing phantom fancies, fools dropped down into the tide,\n"
            "Wearing mask on mask across the surging sea so wide.\n"
            "One lover stays far out beyond all anxious thought and stain—\n"
            "Crossing over safe once his own eyes behold the Self again."
        ),
        "explanation_hi": "पाप और चिंता से बचने की सबसे सीधी युक्ति आत्म-दर्शन है—अपनी आँखों से निज स्वरूप दिखते ही दोनों दूर रह जाते हैं।",
        "explanation_en": "Firsthand vision of the Self carries the lover cleanly past both anxious worry and fault.",
    },
    {
        "uid": "saami_murkha_be_016",
        "sloka_num": 85,
        "orig_sloka_num": 16,
        "sub_section": "Murkha (Be)",
        "book_page": 93,
        "pdf_page": 108,
        "variants_note": "paradox: neither desiring anything nor lamenting anything leaves the fool free",
        "lines_dev": [
            "कलपित में काहे, मूरख पिया मरम रे,",
            "चढ़नि चौरासीअ जी, फिरि फिरि फाही,",
            "सामी सती कंहिं सूरमे, परचो पंडु लाही,",
            "नकी की चाहे, नकी कठी ख़ुआरु थी।",
        ],
        "lines_roman": [
            "kalapita meṁ kāhe, mūrakha piyā marama re,",
            "caṛhani caurāsīa jī, phiri phiri phāhī,",
            "sāmī satī kaṁhiṁ sūrame, paraco paṁḍu lāhī,",
            "nakī kī cāhe, nakī kaṭhī khuāru thī.",
        ],
        "hi": [
            "विवेक-मर्म के बिना मूर्ख कल्पना में क्यों पड़े हुए हैं?",
            "बार-बार चौरासी लाख योनियों के फंदे में वे चढ़ते-फँसते रहते हैं,",
            "सामी कहते हैं, किसी सत्यनिष्ठ शूरवीर ने परायेपन का बोझ उतार फेंका—",
            "न वह कुछ चाहता है और न ही कुछ पाने-खोने से व्यथित होता है।",
        ],
        "en": [
            "Why do senseless fools plunge headlong into imagination?",
            "Climbing again and again into the snare of eighty-four rounds;",
            "Yet some truthful hero threw off that heavy bundle, says Saami—",
            "Neither craving anything, nor worn out by any loss.",
        ],
        "poetic_hi": (
            "बिन मर्म मूर्ख कल्पना में भला क्यों पड़े?\n"
            "बार-बार चौरासी के फंदे में उलझ चढ़े;\n"
            "किसी सच्चे सूरमा ने गठरी उतार दी सामी—\n"
            "न कोई चाह रहे, न खोने का दुख सहे!"
        ),
        "poetic_en": (
            "Senseless, why go charging straight through fancy's empty haze,\n"
            "Climbing again and again the snare of eighty-four long ways?\n"
            "One true hero dropped the bale straight down upon the floor—\n"
            "Craving nothing, torn by nothing evermore."
        ),
        "explanation_hi": "'नकी की चाहे, नकी कठी ख़ुआरु थी'—पूर्ण संतोष में न नई लालसा होती है और न पुरानी हानि की व्यथा।",
        "explanation_en": "Putting down the bundle brings freedom on both sides: no fresh craving, no bitter loss.",
    },
    {
        "uid": "saami_murkha_be_017",
        "sloka_num": 86,
        "orig_sloka_num": 17,
        "sub_section": "Murkha (Be)",
        "book_page": 93,
        "pdf_page": 108,
        "variants_note": "vivid image of the fool calling himself wise while sunk in sorrow",
        "lines_dev": [
            "ॿिया सभु मूढ़ु मठी, मठण वारो न मठी,",
            "बची पुकारे सधु करे, हर हर हथु कठी,",
            "दानवर जान पाण खे, ताणी मंझि तठी,",
            "जाणायो छठी, तॾी सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "ɓiyā sabhu mūṛhu maṭhī, maṭhaṇa vāro na maṭhī,",
            "bacī pukāre sadhu kare, hara hara hathu kaṭhī,",
            "dānavara jāna pāṇa khe, tāṇī maṁjhi taṭhī,",
            "jāṇāyo chaṭhī, taɗī sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "अन्य सब मूढ़ लोग मदान्ध हैं—केवल एक अहंकारी नहीं, पूरी भीड़ भ्रम में पड़ी है,",
            "हर कोई अपना हाथ उठाकर चिल्लाता और दावा करता फिरता है,",
            "स्वयं को भारी विद्वान-दानव समझकर वे व्यर्थ झंझटों में उलझ जाते हैं,",
            "सामी कहते हैं, जब वह यह 'जानने का घमंड' छोड़ता है तभी शीतल होता है।",
        ],
        "en": [
            "All the rest sit dull and wild—none cures the other's pride,",
            "Each throws up his hands and shouts aloud in restless boast;",
            "Thinking himself mighty wise, he snares himself in strife—",
            "Only dropping the boast of knowing, says Saami, brings cool calm.",
        ],
        "poetic_hi": (
            "भीड़ सारी मत्त पड़ी, हर कोई शोर मचाए,\n"
            "हाथ उठाकर अपना-अपना दावा खूब जताए;\n"
            "खुद को बड़ा समझकर आप ही झगड़े फँसाए—\n"
            "सामी! जब 'जानकार' होने का घमंड छोड़ा, तभी शीतलता आए!"
        ),
        "poetic_en": (
            "Wild crowd shouting claims aloud, each convinced he's right,\n"
            "Waving hands and puffing chest across the noisy fight.\n"
            "Deeming himself grand, he tangles up his peace—\n"
            "Dropping the boast of knowing lets cool serenity release."
        ),
        "explanation_hi": "'जाणायो छठी, तॾी सीतलु थियो'—कभी-कभी सबसे बड़ी बाधा अज्ञान नहीं, 'मुझे सब पता है' का अभिमान होता है।",
        "explanation_en": "Letting go of 'I already know' often cools the heart faster than learning another shelf of facts.",
    },
    {
        "uid": "saami_murkha_be_018",
        "sloka_num": 87,
        "orig_sloka_num": 18,
        "sub_section": "Murkha (Be)",
        "book_page": 93,
        "pdf_page": 108,
        "variants_note": "extraordinary Sant resonance! 'बेहद बेगम पुर' = boundless Begampura (cf. Ravidas!)",
        "lines_dev": [
            "कनि मूरख मला जुआ, काया माया कुल जो,",
            "विरलो को गुरमुखु रहे, अटक कों अजो,",
            "सारियो जंहिं सामी चए, ॾाइणि जो ॾाजो,",
            "रमे थियो राजो, बेहद बेगम पुर जो।",
        ],
        "lines_roman": [
            "kani mūrakha malā juā, kāyā māyā kula jo,",
            "viralo ko guramukhu rahe, aṭaka koṁ ajo,",
            "sāriyo jaṁhiṁ sāmī cae, ɗāiṇi jo ɗājo,",
            "rame thiyo rājo, behada begama pura jo.",
        ],
        "hi": [
            "मूर्ख लोग काया, माया और कुल का व्यर्थ जुआ खेलते रहते हैं,",
            "कोई विरला गुरमुख ही इन अड़चनों-रुकावटों से आज़ाद रहता है,",
            "सामी कहते हैं, जिसने इस अविद्या-डाइन के प्रपंच को मिटा दिया—",
            "वह असीम 'बेगमपुरा' (शोक-रहित नगर) का सम्राट बनकर आनंद से विचरता है!",
        ],
        "en": [
            "Fools gamble endlessly on body, wealth, and family line,",
            "Only some rare Gurmukh stays free of every knot and snag;",
            "Having wiped out that witch's turmoil, says Saami—",
            "He roams as sovereign king of the boundless City Without Sorrow!",
        ],
        "poetic_hi": (
            "काया, माया, कुल का मूर्ख जुआ खेलते रहते,\n"
            "कोई विरला गुरमुख ही बाधाओं से मुक्त रहते;\n"
            "सामी! जिसने इस डाइन का जंजाल मिटा दिया—\n"
            "वह बेहद बेगमपुरा का राजा बन मस्त विचरते!"
        ),
        "poetic_en": (
            "Fools gamble all on body, purse, and pride of ancestry,\n"
            "While one rare Gurmukh walks unbowed past every snag and tie.\n"
            "Clearing that witch's noisy grip, says Saami, calm and whole—\n"
            "He reigns inside Begampura, the city free of dole."
        ),
        "explanation_hi": "संत रविदास के 'बेगमपुरा' की अद्भुत प्रतिध्वनि! जब सामी लिखते हैं 'बेहद बेगम पुर जो राजो', तो वे वेदांत, भक्ति और समता-परंपरा के अद्वितीय सेतु बन जाते हैं।",
        "explanation_en": "A thrilling echo of Sant Ravidas's Begampura ('City Without Sorrow'): Saami crowns the free Gurmukh sovereign of that boundless, griefless realm.",
    },
    {
        "uid": "saami_murkha_be_019",
        "sloka_num": 88,
        "orig_sloka_num": 19,
        "sub_section": "Murkha (Be)",
        "book_page": 94,
        "pdf_page": 109,
        "variants_note": "vivid image of the fool drowning in ignorance's current while staring empty-handed",
        "lines_dev": [
            "मूरखु पियो पाणी, पाकरु पाण भरम खे,",
            "अविदिया संदी सीर में, गोता नितु खाई,",
            "पना नितु परतीति रे, वेठो वाझाई,",
            "जॾी चतो छॾाई, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "mūrakhu piyo pāṇī, pākaru pāṇa bharama khe,",
            "avidiyā saṁdī sīra meṁ, gotā nitu khāī,",
            "panā nitu paratīti re, veṭho vājhāī,",
            "jaɗī cato chaɗāī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "भ्रम को ही पकड़कर मूर्ख पानी में उतर गया,",
            "अविद्या की तेज़ धारा में वह नित्य डुबकियाँ खाता रहता है,",
            "विश्वास के बिना वह रोज़ पन्ने पलट-पलटकर इंतज़ार करता रहता है—",
            "सामी कहते हैं, जब वह इस कोरी चालाकी-दुविधा को छोड़ेगा तभी सुखी होगा।",
        ],
        "en": [
            "Clinging to illusion, the fool stepped straight into the flood,",
            "Swallowing plunge after plunge down ignorance's swift stream;",
            "Devoid of trust, he sits shuffling pages and watching the clock—",
            "The moment he drops this anxious tangle, says Saami, peace arrives.",
        ],
        "poetic_hi": (
            "भरम को थाम मूर्ख धारा में उतर गया,\n"
            "अविद्या की नदी में नित गोते खाता रहा;\n"
            "बिन श्रद्धा रोज़ पन्ने पलट राह तकता है—\n"
            "दुविधा छोड़े सामी, तभी सुख आ पाएगा!"
        ),
        "poetic_en": (
            "Gripping illusion, the fool wades straight into the flood,\n"
            "Gulping waves of nescience amid the churning mud.\n"
            "Shuffling pages without trust, watching horizons wait—\n"
            "Drop that anxious knot, says Saami, and peace opens the gate."
        ),
        "explanation_hi": "बिना सच्चे विश्वास ('परतीति') के पन्ने पलटना और धारा में गोते खाना साथ-साथ चलता है; अहं छोड़ते ही शांति मिल जाती है।",
        "explanation_en": "Shuffling pages without living trust leaves the mind bobbing helplessly inside ignorance's current.",
    },
    {
        "uid": "saami_murkha_be_020",
        "sloka_num": 89,
        "orig_sloka_num": 20,
        "sub_section": "Murkha (Be)",
        "book_page": 94,
        "pdf_page": 109,
        "variants_note": "gl. अनीत = एकरूप/सदा; समता = एकता/वदहत; सौख = सुख",
        "lines_dev": [
            "मूरख मलु ॻाठो, भुली पिरत भरम जो,",
            "जनम मरण जी ॾुख में, ॿधी पाणु विधो,",
            "इहो इशारो अनीती, कंहिं परेमीअ परोथो,",
            "समता मंझि सधो, सौखु थिए सामी चए।",
        ],
        "lines_roman": [
            "mūrakha malu ɠāṭho, bhulī pirata bharama jo,",
            "janama maraṇa jī ɗukha meṁ, ɓadhī pāṇu vidho,",
            "iho iśāro anītī, kaṁhiṁ paremīa parotho,",
            "samatā maṁjhi sadho, saukhu thie sāmī cae.",
        ],
        "hi": [
            "मूर्ख ने भ्रम में फँसकर दुख की गाँठ स्वयं कस ली,",
            "जन्म-मरण के दुख में उसने स्वयं को ही बाँधकर डाल लिया,",
            "किसी सच्चे प्रेमी ने इस अद्वैत इशारे को भीतर तक समझ लिया—",
            "सामी कहते हैं, समता के बीच सहज ठहरते ही परम सुख प्राप्त हो गया।",
        ],
        "en": [
            "Knotted tight in error, the fool forgot true Love,",
            "Tying himself fast inside the grief of birth and death;",
            "Yet one true lover caught the timeless hint within—",
            "Settled in evenness, says Saami, happiness is effortless.",
        ],
        "poetic_hi": (
            "भरम में मूर्ख ने दुख की गाँठ कस ली,\n"
            "जनम-मरण में खुद को बाँध डाला रे;\n"
            "किसी प्रेमी ने अद्वैत इशारा सही बूझ लिया—\n"
            "समता में सधते ही सामी परम सुख मिला रे!"
        ),
        "poetic_en": (
            "Blind to Love, the fool knotted sorrow's rope so tight,\n"
            "Binding himself inside rebirth through dark and sleepless night.\n"
            "One lover caught the quiet hint beyond all shifting pain—\n"
            "Settled in equanimity, where peace and joy remain."
        ),
        "explanation_hi": "'इहो इशारो अनीती'—परमात्मा का संकेत शोर में नहीं, बल्कि शांत समता में सुनाई देता है।",
        "explanation_en": "Catching one quiet hint of unity unknots birth-and-death anxiety into steady poise.",
    },
    {
        "uid": "saami_murkha_be_021",
        "sloka_num": 90,
        "orig_sloka_num": 21,
        "sub_section": "Murkha (Be)",
        "book_page": 94,
        "pdf_page": 109,
        "variants_note": "gl. अलेपु = निष्कलंक/दाग़-रहित; असोगु = ग़म-रहित; सिद्ध किया = सफल किए",
        "lines_dev": [
            "मूरख भूॻी भोॻ, रचनि न रतीअ जेतिरो,",
            "तोड़े पाइनि तन में, सामी नाना रोॻ,",
            "रहनि अलेपु अकास जान, के अवधूत असोॻ,",
            "जप तप साधन जोॻ, साधी जिन सिध किया।",
        ],
        "lines_roman": [
            "mūrakha bhūɠī bhoɠa, racani na ratīa jetiro,",
            "toṛe pāini tana meṁ, sāmī nānā roɠa,",
            "rahani alepu akāsa jāna, ke avadhūta asoɠa,",
            "japa tapa sādhana joɠa, sādhī jina sidha kiyā.",
        ],
        "hi": [
            "भोगी मूर्ख लोग रत्ती भर भी सच्चे आत्म-योग में नहीं रँगते,",
            "सामी कहते हैं, चाहे वे विषयों से अपने तन में नाना रोग पाल लें,",
            "वहीं शोक-रहित अवधूत संत आकाश की भाँति अलिप्त रहते हैं—",
            "जिन्होंने जप, तप, साधन और योग को साधकर जीवन सफल कर लिया।",
        ],
        "en": [
            "Pleasure-bound fools never absorb even a grain of truth,",
            "Though they rack their bodies with a hundred ailments, says Saami;",
            "Meanwhile sorrow-free avadhuts stand spotless like the sky—",
            "Perfecting chant, discipline, and yoga into living realization.",
        ],
        "poetic_hi": (
            "भोगी मूर्ख रत्ती भर भी सत्य में न रँगते,\n"
            "तन में सामी विषयों के सौ रोग पाल लेते;\n"
            "असोग अवधूत आकाश सा अलिप्त रहते हैं—\n"
            "जप-तप-साधन-योग साध जीवन सिद्ध किए हैं!"
        ),
        "poetic_en": (
            "Pleasure-chasers never drink a grain of living grace,\n"
            "Though worldly feasts leave twenty aches across their weary face.\n"
            "Sorrowless avadhuts stand stainless as the sky—\n"
            "Bringing practice, chant, and yoga to fruition bright and high."
        ),
        "explanation_hi": "'अवधूत असोगु'—सच्चे साधक का योग बाहर से कठोर दिखकर भी भीतर शोक-रहित और आकाशवत् निर्मल होता है।",
        "explanation_en": "True discipline bears spotless, griefless fruit—leaving the avadhut untouched as morning sky.",
    },
    {
        "uid": "saami_murkha_be_022",
        "sloka_num": 91,
        "orig_sloka_num": 22,
        "sub_section": "Murkha (Be)",
        "book_page": 95,
        "pdf_page": 110,
        "variants_note": "vivid imagery of 'चितु चौको' (clean/awakened mind) steady like the sky",
        "lines_dev": [
            "मूरख मति लाई, भोॻिनि भोॻ भरम जा,",
            "कालु न ॾिसनि कंध ते, जो ख़रचु तो खाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "चितु चौको पाई, इसथित थियो अकास जान।",
        ],
        "lines_roman": [
            "mūrakha mati lāī, bhoɠini bhoɠa bharama jā,",
            "kālu na ɗisani kaṁdha te, jo kharacu to khāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "citu cauko pāī, isathita thiyo akāsa jāna.",
        ],
        "hi": [
            "मूर्खों ने भ्रम के भोगों में अपनी सारी बुद्धि लगा रखी है,",
            "वे कंधे पर बैठे काल को नहीं देखते जो उनके जीवन की पूँजी खाता जा रहा है,",
            "सामी कहते हैं, साधु की कृपा-छाया में कोई शूरवीर ही बच सका—",
            "जिसने चित्त को शुद्ध-जाग्रत कर आकाश की भाँति अचल स्थिति पा ली।",
        ],
        "en": [
            "Fools pour their entire intellect into chasing illusory treats,",
            "Blind to Death on their shoulder consuming their store of days;",
            "Only some brave hero stayed safe under a saint's shade, says Saami—",
            "Waking a clean, steady mind unmoved like the open sky.",
        ],
        "poetic_hi": (
            "भरम के भोगों में मूर्ख सारी मति लगाए,\n"
            "कंधे का काल जीवन-पूँजी खाए जा रहा है;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "चित्त शुद्ध कर आकाश सा अचल हो गया!"
        ),
        "poetic_en": (
            "Pouring every ounce of wit on pleasures made of mist,\n"
            "Blind to Death consuming each day's allowance from their fist.\n"
            "One hero safe beneath a saint wakes clean and watchful-eyed—\n"
            "Steady as the open sky where passing storms subside."
        ),
        "explanation_hi": "'जो ख़रचु तो खाई'—समय हमारी सबसे सीमित पूँजी है। सतगुरु-संत के संग चित्त को शुद्ध-चौकन्ना ('चौको') रखना ही असली समझदारी है।",
        "explanation_en": "Every unmindful day spends irreplaceable capital; waking in holy company steadies the heart like clear sky.",
    },
    {
        "uid": "saami_murkha_be_023",
        "sloka_num": 92,
        "orig_sloka_num": 23,
        "sub_section": "Murkha (Be)",
        "book_page": 95,
        "pdf_page": 110,
        "variants_note": "gl. खिण में = पल भर में/तुरंत; mirrors Maya (Be) #12",
        "lines_dev": [
            "मूरख मवासी, सचु सुञाणनि कीनकी,",
            "सामी पिया संसार जी, फिरणी में फासी,",
            "जाॻी कंहिं जोॻीअ कठी, खिण में ख़लासी,",
            "अलख अबिनासी, ॾिठो जंहिं अखिन सां।",
        ],
        "lines_roman": [
            "mūrakha mavāsī, sacu suñāṇani kīnakī,",
            "sāmī piyā saṁsāra jī, phiraṇī meṁ phāsī,",
            "jāɠī kaṁhiṁ joɠīa kaṭhī, khiṇa meṁ khalāsī,",
            "alakha abināsī, ɗiṭho jaṁhiṁ akhina sāṁ.",
        ],
        "hi": [
            "अहंकारी-उद्धत मूर्ख सत्य को बिल्कुल नहीं पहचानते,",
            "सामी कहते हैं, वे संसार के आवागमन के फंदे में जा फँसते हैं,",
            "पर किसी जागे हुए योगी ने क्षण भर में ही मुक्ति काट निकाली—",
            "जिसने अपनी आँखों से उस अलख अविनाशी के दर्शन कर लिए।",
        ],
        "en": [
            "Haughty, reckless fools never recognize the Truth,",
            "Dropping straight into the noose of worldly roaming, says Saami;",
            "Yet some awakened yogi won release in a single instant—",
            "Beholding the Unseen, Undying One with his very own eyes.",
        ],
        "poetic_hi": (
            "मदमस्त मूर्ख सच को ज़रा न पहचानें,\n"
            "सामी! जग-फिराक के फंदे में फँस जाएँ;\n"
            "किसी जागे योगी ने पल भर में मुक्ति पाई—\n"
            "अलख अविनाशी को अपनी आँखों देख लिया!"
        ),
        "poetic_en": (
            "Stubborn fools stroll blindly by and miss the Truth in sight,\n"
            "Caught inside the turning snare of day and passing night.\n"
            "One waking yogi won release inside a single breath—\n"
            "Seeing with his own eyes the Unseen past all death."
        ),
        "explanation_hi": "'खिण में ख़लासी'—जन्मों की बंधन-गाँठ एक ही जागरूक क्षण में कट सकती है जब अलख प्रत्यक्ष हो जाए।",
        "explanation_en": "Liberation does not wait for distant decades—one awake moment cuts the snare clean.",
    },
    {
        "uid": "saami_murkha_be_024",
        "sloka_num": 93,
        "orig_sloka_num": 24,
        "sub_section": "Murkha (Be)",
        "book_page": 95,
        "pdf_page": 110,
        "variants_note": "gl. हठु हासी = व्यर्थ हँसी-ठट्ठा/दिल्लगी; urgent call to stop mocking and turn to the Beloved",
        "lines_dev": [
            "मूरख मवासी, कोह न माणक देह खे,",
            "मिली वठु महबूब सां, छॾी हठु हासी,",
            "मतां अची ओचितो, कालु विझेई फासी,",
            "पौंदें चौरासी, सामी चोईं सांति रे।",
        ],
        "lines_roman": [
            "mūrakha mavāsī, kohu na māṇaka deha khe,",
            "milī vaṭhu mahabūba sāṁ, chaɗī haṭhu hāsī,",
            "matāṁ acī ocito, kālu vijheī phāsī,",
            "pauṁdeṁ caurāsī, sāmī coīṁ sāṁti re.",
        ],
        "hi": [
            "अरे उद्धत मूर्ख! इस माणक जैसी अमूल्य देह से लाभ क्यों नहीं उठाता?",
            "हठ और व्यर्थ की हँसी-ठिठोली छोड़कर प्रियतम से जाकर मिल ले,",
            "कहीं ऐसा न हो कि अचानक आकर काल तेरे गले फंदा डाल दे—",
            "सामी कहते हैं, वरना शांति के बिना तुझे फिर चौरासी में गिरना पड़ेगा!",
        ],
        "en": [
            "Reckless fool, why not prize this priceless ruby body?",
            "Drop pride and idle jesting—go unite with the Beloved!",
            "Lest sudden Death slip the noose straight round your neck—",
            "Dropping you back in eighty-four, says Saami, empty of peace.",
        ],
        "poetic_hi": (
            "अरे मदमस्त मूर्ख! इस माणक-देह को क्यों गँवाए?\n"
            "हठ और दिल्लगी छोड़ महबूब से मिल जा रे;\n"
            "कहीं अचानक काल आकर गले फंदा न डाले—\n"
            "बिन शांति सामी फिर चौरासी में गिरना पड़ेगा!"
        ),
        "poetic_en": (
            "Reckless fool, why waste the ruby of this human clay?\n"
            "Drop stubborn jesting—meet the Beloved right today!\n"
            "Lest sudden Death sneak up and cast the noose about your neck,\n"
            "Sending you through eighty-four devoid of peace—awake!"
        ),
        "explanation_hi": "'मिली वठु महबूब सां'—सामी की यह आत्मीय फटकार प्रेम से भरी है: अभी समय है, व्यर्थ की हँसी-ठिठोली छोड़कर अपने प्रियतम से मिल लो।",
        "explanation_en": "Saami's blunt scolding carries pure tenderness: stop wasting hours on idle mockery and meet the Beloved while time still offers its hand.",
    },
]
