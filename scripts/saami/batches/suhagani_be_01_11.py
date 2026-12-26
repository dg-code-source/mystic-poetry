#!/usr/bin/env python3
"""Batch 5.10n: Suhagani (Be) #1-11 (san_0570.pdf pp.788-791, book pp.279-282, Part 2).

Extends existing pilot chapter 'suhagani' (UID 'saami_ang_05_suhagani', id=5).
Sequential sloka_num: 33..43 (preserving orig_sloka_num: 1..11).
11 visually proofed slokas; includes CHAPTER_META_OVERRIDE marking 'suhagani'
COMPLETE at 43 authenticated slokas (Alif #1-32 incl. 9 pilot + Be #1-11)!
"""
from __future__ import annotations

CHAPTER_ID = "suhagani"
CHAPTER_UID = "saami_ang_05_suhagani"

CHAPTER_META_OVERRIDE: dict = {
    "title": "सुहागणि (Suhagani — The Blessed Bride-Soul)",
    "theme": "अखंड सुहाग, सीता-राम निष्ठा, सात द्वारों वाली माड़ी, गंगा-गया-मक्का से परे गोद, संतोष-शृंगार और नित्य वसंत के 43 प्रमाणित श्लोक।",
    "theme_en": "43 authenticated slokas on the blessed bride-soul: Sita's devotion to Ram, the seven-doored inner loft, henna of love, contentment's adornment, and endless spring in union.",
    "source_ref": "san_0570 Part 2 (book pp.268-282, PDF pp.777-791): Suhagani (Alif) #1-32 (incl. 9 pilot #10-18) & Suhagani (Be) #1-11",
    "commentary": (
        "Complete Suhagani chapter from san_0570 Part 2 (pp.777-791): 32 proofed Alif slokas (incl. 9 pilot #10-18) "
        "plus 11 proofed Be slokas = 43 total. Highlights include Sita holding Ram's feet (Alif #4), eternal spring (#9), "
        "cooling the threefold fever (#24), Ganga-Gaya-Mecca behind (#29), the seven-doored chest-loft (#30), "
        "love's henna & bed of contentment (Be #9), and swinging forever with the Beloved (Be #11)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_suhagani_be_001",
        "sloka_num": 33,
        "orig_sloka_num": 1,
        "sub_section": "Suhagani (Be)",
        "book_page": 279,
        "pdf_page": 788,
        "variants_note": "Part 2 Suhagani (Be) #1",
        "lines_dev": [
            "परणी कोन कुंवारी, पुछे सुखु सुहाग जो,",
            "हून मुशकी ॾिनो मरम सां, बेहद ॾसु यारी,",
            "परणी पवंदी पाणहीं, सामी सुधि सारी,",
            "खिलवत जी खुआरी, बणंदी नाहि बाज़ार में।",
        ],
        "lines_roman": [
            "paraṇī kona kuṁvārī, puche sukhu suhāga jo,",
            "hūna muśakī ɗino marama sāṁ, behada ɗasu yārī,",
            "paraṇī pavaṁdī pāṇahīṁ, sāmī sudhi sārī,",
            "khilavata jī khuārī, baṇaṁdī nāhi bājāra meṁ.",
        ],
        "hi": [
            "एक कुँवारी सखी ने विवाहिता सुहागिन से सुहाग का सुख पूछा,",
            "उसने मुस्कुराते हुए मर्म से उस असीम मिलन का हल्का संकेत दे दिया।",
            "सामी कहते हैं, जब स्वयं विवाह होगा तो सारी सुध अपने आप मिल जाएगी—",
            "एकांत कक्ष के मधुर अनुभव का बखान खुले बाज़ार में नहीं हो सकता।",
        ],
        "en": [
            "An unwed maiden asked a married bride about wedded bliss;",
            "Smiling softly, she dropped a gentle hint of boundless love.",
            "Once wed yourself, says Saami, you will know the whole outright—",
            "Private chamber secrets never belong shouted in the bazaar.",
        ],
        "poetic_hi": (
            "कुँवारी ने विवाहिता से पूछा सुहाग का सार,\n"
            "मुस्कराकर मर्म संग दिया अनंत इशार;\n"
            "सामी जब खुद ब्याही तो पूरी सुध हो जाय—\n"
            "एकांत का आनंद कभी बाजार में न कहाय।"
        ),
        "poetic_en": (
            "A maiden asked a married friend to paint the joy of grace;\n"
            "One quiet smile gave half a hint across her shining face.\n"
            "You'll know the whole once wed yourself, says Saami, plain and true—\n"
            "Private joys aren't hawked aloud where noisy markets queue."
        ),
        "explanation_hi": "आत्मानुभव को बाज़ार में शब्दों से नहीं बेचा जा सकता; वह तो स्वयं जीने पर ही जाना जाता है।",
        "explanation_en": "Just as private joy evades market talk, spiritual union is known only firsthand.",
    },
    {
        "uid": "saami_suhagani_be_002",
        "sloka_num": 34,
        "orig_sloka_num": 2,
        "sub_section": "Suhagani (Be)",
        "book_page": 279,
        "pdf_page": 788,
        "variants_note": "Part 2 Suhagani (Be) #2",
        "lines_dev": [
            "सुहागणि सींगारु, कियो सम संतोख जो,",
            "चड़ही सुखमति सेज ते, पीती नितु पियारु,",
            "कहिंखे सले कीनकी, सामी चए सुखु सारु,",
            "रखी लोकां चारु, वरते विधि विचार सां।",
        ],
        "lines_roman": [
            "suhāgaṇi sīṁgāru, kiyo sama saṁtokha jo,",
            "caṛahī sukhamati seja te, pītī nitu piyāru,",
            "kahiṁkhe sale kīnakī, sāmī cae sukhu sāru,",
            "rakhī lokāṁ cāru, varate vidhi vicāra sāṁ.",
        ],
        "hi": [
            "सच्ची सुहागिन ने समता और संतोष का शृंगार धारण कर लिया,",
            "सुख की सेज पर चढ़कर वह नित्य प्रेम-रस का पान करती है।",
            "सामी कहते हैं, अपने इस सार-सुख का भेद वह किसी से नहीं कहती,",
            "और लोक-मर्यादा का सम्मान रखते हुए विवेक व विचार से व्यवहार करती है।",
        ],
        "en": [
            "The true bride adorned herself in balance and contentment,",
            "Climbing peace's bed, she drinks love's sweetness every day.",
            "Keeping this essential joy unspoken, says Saami—",
            "Respecting plain decency, she acts with calm discernment.",
        ],
        "poetic_hi": (
            "सुहागिन ने पहन लिया सम-संतोष सिंगार,\n"
            "सुख-सेज पर चढ़ पिए नित्य प्रेम की धार;\n"
            "सार-सुख का भेद कभी कहे न किसी के पास—\n"
            "लोक-रीत भी साध चले विवेक-विचार ख़ास।"
        ),
        "poetic_en": (
            "She dressed herself in even poise and quiet contentment's gold,\n"
            "Sipping love's bright honey daily where calm pillows fold.\n"
            "Never broadcasting aloud the essence she has known—\n"
            "Honoring plain manners with clear wisdom of her own."
        ),
        "explanation_hi": "'सम संतोख' का शृंगार और विवेकयुक्त लोक-व्यवहार—अंदर से मुक्त और बाहर से मर्यादित जीवन।",
        "explanation_en": "Adorned in contentment, the bride lives freely inside and thoughtfully outdoors.",
    },
    {
        "uid": "saami_suhagani_be_003",
        "sloka_num": 35,
        "orig_sloka_num": 3,
        "sub_section": "Suhagani (Be)",
        "book_page": 279,
        "pdf_page": 788,
        "variants_note": "fn.1 loka maryādā (social propriety); Part 2 Suhagani (Be) #3",
        "lines_dev": [
            "सुहागणि सची, पासे थिए न बीअ कों,",
            "सुम्ही सुखमति सेज ते, छॾी कलप कची,",
            "वरती सम संतोख सां, सामी रंगि रची,",
            "अलिख मंझि अची, आदरु पाए अण खटियो।",
        ],
        "lines_roman": [
            "suhāgaṇi sacī, pāse thie na bīa koṁ,",
            "sumhī sukhamati seja te, chaɗī kalapa kacī,",
            "varatī sama saṁtokha sāṁ, sāmī raṁgi racī,",
            "alikha maṁjhi acī, ādaru pāe aṇa khaṭiyo.",
        ],
        "hi": [
            "सच्ची सुहागिन कभी भी किसी दूसरे की ओर नहीं मुड़ती,",
            "कच्ची कल्पना छोड़कर वह सुख-शांति की सेज पर विश्राम करती है।",
            "सामी कहते हैं, समता और संतोष में रँगकर आचरण करते हुए,",
            "अगम्य अनंत में पहुँचकर वह बिना माँगे अक्षय सम्मान पाती है।",
        ],
        "en": [
            "The faithful bride never steps aside toward another,",
            "Leaving raw daydream behind to sleep on peace's couch.",
            "Steeped in love, moving in balance and contentment, says Saami—",
            "Inside the Unwritten One she receives unearned honor.",
        ],
        "poetic_hi": (
            "सच्ची सुहागिन कभी न जाए दूजी किसी राह,\n"
            "कच्ची कल्पना त्याग सोवे सुख-सेज की छांह;\n"
            "सम-संतोष में रँगी सामी साधे सहज चाल—\n"
            "अलख बीच आ मिले उसे अनखटा आदर-माल।"
        ),
        "poetic_en": (
            "No true bride drifts off chasing any rival face,\n"
            "Dropping raw imagining to rest inside His grace.\n"
            "Dyed in even poise and quiet peace, says Saami, light—\n"
            "Stepping into the Unwritten earns honor bright."
        ),
        "explanation_hi": "'आदरु अण खटियो'—समता और संतोष से जीने वाले को बिना प्रयास अनंत सम्मान मिलता है।",
        "explanation_en": "Entering the Unwritten with contentment brings quiet, unstrained honor.",
    },
    {
        "uid": "saami_suhagani_be_004",
        "sloka_num": 36,
        "orig_sloka_num": 4,
        "sub_section": "Suhagani (Be)",
        "book_page": 280,
        "pdf_page": 789,
        "variants_note": "Part 2 Suhagani (Be) #4",
        "lines_dev": [
            "सुहागणि सची, पासे थिए न बीअ कों,",
            "सुम्ही सुखमति सेज ते, मेटी कलप कची,",
            "सुतह सिध सामी चए, वही वंगि वची,",
            "अति फलु पची, सुगंधु सवादी सउणी।",
        ],
        "lines_roman": [
            "suhāgaṇi sacī, pāse thie na bīa koṁ,",
            "sumhī sukhamati seja te, meṭī kalapa kacī,",
            "sutaha sidha sāmī cae, vahī vaṁgi vacī,",
            "ati phalu pacī, sugaṁdhu savādī sauṇī.",
        ],
        "hi": [
            "सच्ची सुहागिन किसी अन्य की ओर मुँह नहीं मोड़ती,",
            "कच्ची कल्पना को मिटाकर वह सुख की सेज पर विश्राम करती है।",
            "सामी कहते हैं, स्वतः सिद्ध मार्ग में निष्कंटक बहते हुए,",
            "उसका प्रेम-फल पककर अत्यंत सुगंधित, मधुर और सैकड़ों गुना रसमय हो जाता है।",
        ],
        "en": [
            "The faithful bride never turns away toward another,",
            "Clearing half-baked fantasies to sleep on peace's couch.",
            "Flowing effortlessly down the straight road, says Saami—",
            "Her fruit ripens fragrant, honey-sweet, a hundredfold rich.",
        ],
        "poetic_hi": (
            "सच्ची सुहागिन कभी न भटके दूजी ओर,\n"
            "कच्ची कल्पना मिट सोवे शांति-सेज की भोर;\n"
            "सहज-सिद्ध धार में सामी बहकर जाए पार—\n"
            "फल पके सुगंधित मीठा सौ-गुना रसदार।"
        ),
        "poetic_en": (
            "No genuine bride ever glances toward a rival lane,\n"
            "Wiping raw daydreams out to sleep past every strain.\n"
            "Gliding smoothly on the effortless stream, says Saami—\n"
            "Her fruit matures fragrant and sweet a hundredfold."
        ),
        "explanation_hi": "कच्ची कल्पना मिटते ही साधना का फल सुगंधित और सौ-गुना मीठा होकर पकता है।",
        "explanation_en": "Erasing shallow daydreams ripens devotion's fruit into hundredfold fragrance.",
    },
    {
        "uid": "saami_suhagani_be_005",
        "sloka_num": 37,
        "orig_sloka_num": 5,
        "sub_section": "Suhagani (Be)",
        "book_page": 280,
        "pdf_page": 789,
        "variants_note": "Part 2 Suhagani (Be) #5",
        "lines_dev": [
            "लाड़ी पीअ पियारी, पासे थिए न बीअ कों,",
            "जंहिंखे सिक सुहाग जी, पेई सुधि सारी,",
            "कहिंखे सले कीनकी, बेहद सुखु यारी,",
            "लब जान नियारी, वरे सभु वहिवार में।",
        ],
        "lines_roman": [
            "lāṛī pīa piyārī, pāse thie na bīa koṁ,",
            "jaṁhiṁkhe sika suhāga jī, peī sudhi sārī,",
            "kahiṁkhe sale kīnakī, behada sukhu yārī,",
            "laba jāna niyārī, vare sabhu vahivāra meṁ.",
        ],
        "hi": [
            "प्रियतम की दुलारी नववधू किसी दूसरे की ओर नहीं देखती,",
            "जिसे सुहाग की चाहत लगी उसने सारा सत्य जान लिया।",
            "उस असीम सुख और मैत्री का भेद वह किसी पर प्रकट नहीं करती,",
            "और सब व्यवहारों के बीच भी जीभ-स्वाद की तरह सबसे निराली व निर्लिप्त रहती है।",
        ],
        "en": [
            "The Beloved's cherished bride never glances toward a rival,",
            "Longing for wedded grace awakened all she needed to know.",
            "She keeps that boundless friendship hushed from passing ears—",
            "Distinct and light like a honeyed drop amid all daily chores.",
        ],
        "poetic_hi": (
            "प्रिय की दुलारी लाड़ी न मुड़े किसी और द्वार,\n"
            "सुहाग-चाह से पा गई पूरी सुध का सार;\n"
            "बेहद सुख-यारी कभी कहे न किसी से खोल—\n"
            "सकल व्यवहार बीच निराली रहे अमोल।"
        ),
        "poetic_en": (
            "His cherished bride refuses every rival calling near,\n"
            "Longing for union woke full knowing crisp and clear.\n"
            "Guarding boundless friendship silently inside her breast—\n"
            "She moves distinctly light amid each daily worldly test."
        ),
        "explanation_hi": "संसार के सारे व्यवहार निभाते हुए भी सुहागिन आत्मा सबसे निराली और शांत बनी रहती है।",
        "explanation_en": "Amid ordinary duties, the bride stays inwardly distinct and unstained.",
    },
    {
        "uid": "saami_suhagani_be_006",
        "sloka_num": 38,
        "orig_sloka_num": 6,
        "sub_section": "Suhagani (Be)",
        "book_page": 280,
        "pdf_page": 789,
        "variants_note": "fn.1 ḍaṁbha/pākhaṁḍa (hypocrisy); Part 2 Suhagani (Be) #6",
        "lines_dev": [
            "सामी प्यारी, निरमल नारि भतार खे,",
            "हाजुरु रहे हुकम में, सच साणु सींगारी,",
            "करे न कतर जेतरी, दंभ सां ॾेखारी,",
            "सामी सुखु सारी, माणे सेज भतार जो।",
        ],
        "lines_roman": [
            "sāmī pyārī, niramala nāri bhatāra khe,",
            "hājuru rahe hukama meṁ, saca sāṇu sīṁgārī,",
            "kare na katara jetarī, daṁbha sāṁ ɗekhārī,",
            "sāmī sukhu sārī, māṇe seja bhatāra jo.",
        ],
        "hi": [
            "सामी कहते हैं, निर्मल नारी अपने पति की अत्यंत प्यारी होती है,",
            "सत्य से शृंगार करके वह सदैव उसी के हुक्म में उपस्थित रहती है।",
            "दिखावे और पाखंड का वह रत्ती भर भी आडंबर नहीं करती—",
            "और पति की सुखद सेज पर संपूर्ण आनंद का भोग करती है।",
        ],
        "en": [
            "Spotless and dear to her Lord, says Saami, walks the true bride,",
            "Adorned in honesty, standing ready under His command.",
            "Not a single speck of hypocrisy or show marks her walk—",
            "Resting wholly blest upon her Husband's quiet bed.",
        ],
        "poetic_hi": (
            "निर्मल नारी भतार की होती सबसे प्यारी,\n"
            "सच के गहने पहन हुकम में हाज़िर न्यारी;\n"
            "रत्ती भर भी दंभ-दिखावा करे न कभी कोई—\n"
            "सामी सुख-सेज पर निश्चिंत सदा ही सोई।"
        ),
        "poetic_en": (
            "Spotless and precious to her Lord, the true bride stands in grace,\n"
            "Dressed in honesty beneath the guidance of His face.\n"
            "Not a grain of hollow show or posing mars her stride—\n"
            "Savoring calm contentment closely at her Husband's side."
        ),
        "explanation_hi": "'सच साणु सींगारी'—सच्चाई का शृंगार और पाखंड-रहित सादगी ही पति को सबसे प्रिय है।",
        "explanation_en": "Honesty without hypocrisy is the only ornament the Bridegroom loves.",
    },
    {
        "uid": "saami_suhagani_be_007",
        "sloka_num": 39,
        "orig_sloka_num": 7,
        "sub_section": "Suhagani (Be)",
        "book_page": 281,
        "pdf_page": 790,
        "variants_note": "Part 2 Suhagani (Be) #7",
        "lines_dev": [
            "साई सुहागणि जाणु, जंहिंखे भउ भतार जो,",
            "रखे न राईअ जेतरी, मन में ममता माणु,",
            "सुम्ही सुखमति सेज ते, अरपी पांहिंजो पाणु,",
            "सिदकु सबूरीअ साणु, सामी सभु सेवा करे।",
        ],
        "lines_roman": [
            "sāī suhāgaṇi jāṇu, jaṁhiṁkhe bhau bhatāra jo,",
            "rakhe na rāīa jetarī, mana meṁ mamatā māṇu,",
            "sumhī sukhamati seja te, arapī pāṁhiṁjo pāṇu,",
            "sidaku sabūrīa sāṇu, sāmī sabhu sevā kare.",
        ],
        "hi": [
            "उसी को सच्ची सुहागिन जानो जिसके मन में अपने स्वामी का प्रेममय आदर-भय हो,",
            "जो मन में राई बराबर भी ममता या अभिमान नहीं रखती।",
            "अपना सब कुछ अर्पित करके वह सुख की सेज पर विश्राम करती है,",
            "और, सामी कहते हैं, निष्ठा व धैर्य (सबूरी) के साथ सभी सेवा करती है।",
        ],
        "en": [
            "Know her the true bride who carries reverence for her Lord,",
            "Keeping not a mustard-seed of pride or clinging in her heart.",
            "Offering herself outright, she rests on peace's couch—",
            "Serving everything, says Saami, with faith and patience.",
        ],
        "poetic_hi": (
            "उसी को सुहागिन जानो जिसमें भतार-अदब होय,\n"
            "राई बराबर ममता-मान न मन में धर सोय;\n"
            "खुद को अर्पण कर सोवे सुख-सेज आराम—\n"
            "सामी सिदक-सबूरी संग करे सब सेवा-काम।"
        ),
        "poetic_en": (
            "Count her true bride who holds her Lord in tender awe,\n"
            "Zero mustard-seeds of pride inside her quiet law.\n"
            "Giving herself cleanly up to rest upon peace's floor—\n"
            "Serving with honest trust and patience behind every door."
        ),
        "explanation_hi": "निष्ठा ('सिदकु') और धैर्य ('सबूरी') सहित की गई निरभिमानी सेवा सुहागिन का मूल धर्म है।",
        "explanation_en": "Honest devotion and patience sustain egoless service day after day.",
    },
    {
        "uid": "saami_suhagani_be_008",
        "sloka_num": 40,
        "orig_sloka_num": 8,
        "sub_section": "Suhagani (Be)",
        "book_page": 281,
        "pdf_page": 790,
        "variants_note": "Part 2 Suhagani (Be) #8",
        "lines_dev": [
            "सुहागणि साई, माणे सुखु सुहाग जो,",
            "सामी जंहिं सेजा चड़ही, लिव सची लाई,",
            "रखी सम संतोख सां, सन्मुख सदाईं,",
            "वाई वधाई, करे न कतर जेतरी।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, māṇe sukhu suhāga jo,",
            "sāmī jaṁhiṁ sejā caṛahī, liva sacī lāī,",
            "rakhī sama saṁtokha sāṁ, sanmukha sadāīṁ,",
            "vāī vadhāī, kare na katara jetarī.",
        ],
        "hi": [
            "वही सच्ची सुहागिन अखंड सुहाग का सुख भोगती है,",
            "जिसने, सामी कहते हैं, सच्ची लिव लगाकर मिलन की सेज पर कदम रखा।",
            "समता और संतोष रखकर वह सदैव प्रियतम के सन्मुख रहती है—",
            "और ज़रा भी व्यर्थ बड़बड़ या डींग नहीं मारती।",
        ],
        "en": [
            "Only she savors true wedded joy, says Saami,",
            "Who climbed the couch with honest, unwavering longing.",
            "Anchored evenly in contentment right before His face—",
            "She lets not a single speck of boasting slip her lips.",
        ],
        "poetic_hi": (
            "वही सुहागिन पाए सच्चे सुहाग का मान,\n"
            "लिव लगाकर सेज चढ़ी सामी सहज-समान;\n"
            "सम-संतोष धर हरदम सन्मुख रहे विनीत—\n"
            "बढ़-चढ़कर न बोले कभी रत्ती भर विपरीत।"
        ),
        "poetic_en": (
            "She alone enjoys the peace that true devotion brings,\n"
            "Mounting the couch with steady love past all fleeting things.\n"
            "Poised evenly right face to face in calm serenity—\n"
            "Zero bragging ever breaks that quiet dignity."
        ),
        "explanation_hi": "प्रियतम के सन्मुख स्थित संतुष्ट आत्मा में आत्म-प्रशंसा की कोई इच्छा शेष नहीं रहती।",
        "explanation_en": "Quiet poise before the Beloved leaves no appetite for boasting.",
    },
    {
        "uid": "saami_suhagani_be_009",
        "sloka_num": 41,
        "orig_sloka_num": 9,
        "sub_section": "Suhagani (Be)",
        "book_page": 281,
        "pdf_page": 790,
        "variants_note": "Part 2 Suhagani (Be) #9; henna of love & bed of contentment",
        "lines_dev": [
            "सुहागणि साई, माणे सुखु सुहाग जो,",
            "मेहंदी बंहिन महब्बत जी, लगनि खे लाई,",
            "सेजा सील संतोख जी, विधि सां विछाई,",
            "सा सामी सदाईं, खाविन्दु विहारे कछ में।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, māṇe sukhu suhāga jo,",
            "mehaṁdī baṁhina mahabbata jī, lagani khe lāī,",
            "sejā sīla saṁtokha jī, vidhi sāṁ vichāī,",
            "sā sāmī sadāīṁ, khāviṁdu vihāre kacha meṁ.",
        ],
        "hi": [
            "वही सच्ची सुहागिन अखंड सुहाग का सुख भोगती है,",
            "जिसने अपने हाथों-बाहों पर प्रेम की मेहंदी रचा ली।",
            "शील और संतोष की शय्या जिसने विधिपूर्वक सजाकर बिछाई—",
            "सामी कहते हैं, वह सदा अपने स्वामी को अपने आलिंगन में बसाए रहती है।",
        ],
        "en": [
            "She truly savors lasting wedded bliss,",
            "Who painted love's bright henna across both arms and palms,",
            "Spreading the bed neatly with virtue and contentment—",
            "Keeping the Lord, says Saami, forever inside her embrace.",
        ],
        "poetic_hi": (
            "वही सुहागिन भोगे अखंड सुहाग का सुख,\n"
            "प्रेम-मेहंदी बांहों रचा मिटाए जग के दुख;\n"
            "शील और संतोष की सेज बिछाई विधि के साथ—\n"
            "सामी हरदम गले लगाए बैठी स्वामी-नाथ।"
        ),
        "poetic_en": (
            "She tastes the gentle happiness of marriage without end,\n"
            "Henna of love across her palms waiting for the Friend.\n"
            "Smoothing the bed with modesty and quiet contentment neat—\n"
            "She holds her Lord forever close in rest complete."
        ),
        "explanation_hi": "प्रेम की मेहंदी और शील-संतोष की सेज—अंदरूनी गुण ही सबसे सुंदर आध्यात्मिक सज्जा हैं।",
        "explanation_en": "Love's henna and a bed spread with virtue invite unending closeness.",
    },
    {
        "uid": "saami_suhagani_be_010",
        "sloka_num": 42,
        "orig_sloka_num": 10,
        "sub_section": "Suhagani (Be)",
        "book_page": 282,
        "pdf_page": 791,
        "variants_note": "Part 2 Suhagani (Be) #10",
        "lines_dev": [
            "सुहागणि सियाणी, सेवा करे सच जी,",
            "तोड़े भेद भरम खे, पूरणु खे पाणे,",
            "चड़ही सुखमति सेज ते, थी राणिनि जी राणी,",
            "सामी सामाणी, रहे समता सुख में।",
        ],
        "lines_roman": [
            "suhāgaṇi siyāṇī, sevā kare saca jī,",
            "toṛe bheda bharama khe, pūraṇu khe pāṇe,",
            "caṛahī sukhamati seja te, thī rāṇini jī rāṇī,",
            "sāmī sāmāṇī, rahe samatā sukha meṁ.",
        ],
        "hi": [
            "समझदार सुहागिन सदैव सत्य की ही सेवा करती है,",
            "भेद और भ्रम को तोड़कर वह केवल पूर्ण प्रभु को अपना मानती है।",
            "सुख की सेज पर चढ़कर वह रानियों की भी रानी बन जाती है,",
            "और, सामी कहते हैं, समता के सुख में सदा समाई रहती है।",
        ],
        "en": [
            "The wise bride bends all service toward living Truth,",
            "Breaking splits and doubts apart to honor the Whole alone.",
            "Climbing peace's bed, she rises queen of queens—",
            "Dissolved forever, says Saami, inside equanimity's calm.",
        ],
        "poetic_hi": (
            "सयानी सुहागिन सदा सच की सेवा करे,\n"
            "भेद-भरम सब तोड़ एक पूर्ण को ही वरे;\n"
            "सुख-सेज चढ़कर बनी रानियों की भी राणी—\n"
            "सामी समता-सुख में सदा रही समाणी।"
        ),
        "poetic_en": (
            "The wise bride turns her service straight to Truth alone,\n"
            "Cracking splits and doubts to greet the Whole upon His throne.\n"
            "Rising onto peace's couch, queen above every queen—\n"
            "Dissolved inside an even joy steady and serene."
        ),
        "explanation_hi": "भेद-भ्रम तोड़ने वाली सत्य-सेवा ही समता के सर्वोच्च सुख में विलीन कराती है।",
        "explanation_en": "Serving Truth past illusion crowns the bride inside equanimity's calm.",
    },
    {
        "uid": "saami_suhagani_be_011",
        "sloka_num": 43,
        "orig_sloka_num": 11,
        "sub_section": "Suhagani (Be)",
        "book_page": 282,
        "pdf_page": 791,
        "variants_note": "Part 2 Suhagani (Be) #11; closes Suhagani chapter!",
        "lines_dev": [
            "काकी कोहु कुदे, करे सींगारु सुहाग री,",
            "छॾी सील संतोख खे, बियाईअ मंझि बुडे,",
            "ॾिसी सा तदरूप खे, जंहिं घुमेर कॾी गुदे,",
            "सामी सदा लॾे, प्रेम हिंदोरी पीअ सां।",
        ],
        "lines_roman": [
            "kākī kohu kude, kare sīṁgāru suhāga rī,",
            "chaɗī sīla saṁtokha khe, biyāīa maṁjhi buḍe,",
            "ɗisī sā tadarūpa khe, jaṁhiṁ ghumera kaɗī gude,",
            "sāmī sadā laɗe, prema hiṁdorī pīa sāṁ.",
        ],
        "hi": [
            "अरे काकी, भला सच्चे सुहाग के बिना व्यर्थ शृंगार करके क्यों उछल-कूद रही है?",
            "शील और संतोष छोड़कर कोई द्वैत के गहरे पानी में क्यों डूबती है?",
            "जिसने भीतर का अभिमान-चक्कर निकालकर उस तद्रूप प्रभु को देख लिया,",
            "सामी कहते हैं, वह सदा अपने प्रियतम संग प्रेम के झूले में झूलती है।",
        ],
        "en": [
            "Why leap about dressing up without real wedded grace,",
            "Dropping virtue and contentment to sink in twoness' pool?",
            "Once she shakes dizzy pride loose and beholds the very Form—",
            "Forever, says Saami, she swings on love's swing with the Friend.",
        ],
        "poetic_hi": (
            "क्यों कूदे बिना सुहाग तू करके झूठा शृंगार,\n"
            "शील-संतोष त्याग डूब रही द्वैत-धार;\n"
            "जिसने घुमेर निकाल देखा वही तद्रूप राय—\n"
            "सामी प्रेम-हिंडोले झूले प्रीतम संग सदा।"
        ),
        "poetic_en": (
            "Why prance in bright attire stripped of marriage's true grace,\n"
            "Tossing peace away to drown in twoness' muddy place?\n"
            "Once pride's dizzy whirl stops spinning, Form stands plain—\n"
            "Swinging on love's gentle swing beside Him once again."
        ),
        "explanation_hi": "'सुहागणि' के समापन पर सामी बाहरी शृंगार पर तद्रूप-दर्शन और प्रेम-हिंडोले की झूलन को विजयी घोषित करते हैं।",
        "explanation_en": "Closing Suhagani, swinging forever with the Beloved outshines hollow outer finery.",
    },
]
