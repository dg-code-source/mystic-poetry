#!/usr/bin/env python3
"""Batch 5.7j: Gurmukh (Be) #1-24 (san_0570.pdf pp.398-405, book pp.178-185).

Opens Gurmukh (Be)! 24 crystal-clear slokas! Highlights: true assayer (#3),
God without partner & divine Throne (#6), Ram-Nagar (#9), Begampura (#16),
rope-snake illusion (#20), saddling the horse (#22), reading ONE single letter
(#23), and flute of Manmohan (#24).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_be_001",
        "sloka_num": 218,
        "orig_sloka_num": 1,
        "sub_section": "Gurmukh (Be)",
        "book_page": 178,
        "pdf_page": 398,
        "variants_note": "opens Gurmukh (Be)! clean high-res scan on san_0570.pdf p.398",
        "lines_dev": [
            "गुर सिखीअ जी गति, चई वञे न मुंह सां,",
            "पुछी ॾिसु तनिनि कों, रखी जन रहति,",
            "माणिनि मौज मुकति जी, मेटी ममता मति,",
            "जागरत में सुखपति, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "gura sikhīa jī gati, caī vañe n muṁha sāṁ,",
            "puchī ɗisu tanini koṁ, rakhī jana rahati,",
            "māṇini mauja mukati jī, meṭī mamatā mati,",
            "jāgarata meṁ sukhapati, sadā rahani sāmī cae.",
        ],
        "hi": [
            "गुरु-शिष्य परंपरा की सच्ची स्थिति केवल मुँह से नहीं कही जा सकती,",
            "जाकर उन संतों से पूछ देखो जिन्होंने उसे अपने आचरण और रहनी में सँभाला है;",
            "ममता की बुद्धि मिटाकर वे मुक्ति की सहज मौज भोगते रहते हैं—",
            "और, सामी कहते हैं, जाग्रत अवस्था में सदा आनंद-स्वामी के संग रहते हैं!",
        ],
        "en": [
            "The true state of Guru-learning can never be summed up by mouth;",
            "Go ask those who actually live it out inside daily conduct—",
            "Wiping clinging away, they revel in freedom's easy gladness,",
            "Abiding forever awake in the Lord of Joy, says Saami!",
        ],
        "poetic_hi": (
            "गुर-सिखिया की गति कभी, मुँह से कही न जाए,\n"
            "पूछो उन संतों से जो, रहनी बीच निभाएँ;\n"
            "ममता मिटाकर मौज करें, मुक्ति की अचल धार—\n"
            "जाग्रत सुखपति संग सामी, रहें सदा उदार!"
        ),
        "poetic_en": (
            "No tongue finishes spelling out the Guru-student's art;\n"
            "Go ask the quiet ones who live it squarely in the heart.\n"
            "Clinging cleared away, they taste easy freedom's grace—\n"
            "Wide awake in joy's own Lord, says Saami, face to face."
        ),
        "explanation_hi": "गुरु-शिष्य की रहनी व्याख्या से नहीं, बल्कि मुक्ति-मग्न साधु के प्रत्यक्ष जीवन से समझी जाती है।",
        "explanation_en": "True discipleship refuses lip-service; verify it in lives free of clinging and awake in joy.",
    },
    {
        "uid": "saami_gurmukh_be_002",
        "sloka_num": 219,
        "orig_sloka_num": 2,
        "sub_section": "Gurmukh (Be)",
        "book_page": 178,
        "pdf_page": 398,
        "variants_note": "clean high-res scan on san_0570.pdf p.398",
        "lines_dev": [
            "गुर सिखीअ जी संधा, लखी वञे न लिनु री,",
            "पुछी ॾिसु तनिनि कों, जे पुहता उंहिं हंध,",
            "लंघिया पारि समुंद कों, बिना बेड़ीअ बंध,",
            "कपरी कलिपति कंध, सामी मिलिया सरूप सां।",
        ],
        "lines_roman": [
            "gura sikhīa jī saṁdhā, lakhī vañe n linu rī,",
            "puchī ɗisu tanini koṁ, je puhatā uṁhiṁ haṁdha,",
            "laṁghiyā pāri samuṁda koṁ, binā beṛīa baṁdha,",
            "kaparī kalipati kaṁdha, sāmī miliyā sarūpa sāṁ.",
        ],
        "hi": [
            "गहरी लगन के बिना गुरु-शिक्षा का सूक्ष्म रहस्य समझ में नहीं आता,",
            "जाकर उनसे पूछो जो सचमुच उस परम ठौर तक पहुँच चुके हैं;",
            "बिना किसी नाव या रस्सी के ही वे भवसागर के पार उतर गए—",
            "और कल्पना की दीवार गिराकर, सामी कहते हैं, सीधे अपने स्वरूप से मिल गए!",
        ],
        "en": [
            "Without deep love nobody spots the subtle hinge of Guru-learning;",
            "Ask those travelers who truly reached that final landing—",
            "Crossing the wide ocean without boat or mooring rope,",
            "They knocked down illusion's wall to meet pure Being, says Saami!",
        ],
        "poetic_hi": (
            "गुर-सिखिया का भेद न दिखे, बिन सच्ची लगन-आग,\n"
            "पूछो उनसे जो पहुँचे, उस ठौर महाभाग;\n"
            "बिन बेड़ी-रस्सी उतर गए, भवसागर के पार—\n"
            "कल्पना की दीवार ढहा, सामी मिले सरूप-द्वार!"
        ),
        "poetic_en": (
            "Without fierce longing nobody sees the Guru's subtle seam;\n"
            "Ask the pilgrims who arrived straight past the roaring stream—\n"
            "Crossing wide sea waters without boat or knotted rope,\n"
            "Toppling illusion's wall, says Saami, inside pure Being's scope."
        ),
        "explanation_hi": "सच्ची लगन हो तो बिना बाहरी नाव-रस्सी के भी कल्पना की दीवार गिरते ही स्वरूप मिल जाता है।",
        "explanation_en": "Steady love crosses wide waters boat-free, knocking illusion's wall cleanly aside.",
    },
    {
        "uid": "saami_gurmukh_be_003",
        "sloka_num": 220,
        "orig_sloka_num": 3,
        "sub_section": "Gurmukh (Be)",
        "book_page": 178,
        "pdf_page": 398,
        "variants_note": "clean high-res scan on san_0570.pdf p.398; footnotes gloss mel, lalich, badlo",
        "lines_dev": [
            "सची सराफ़ी, सतिगुर ॾिनी सिक खे,",
            "पेही ॾिनाइनि पाण में, सामी सम साफ़ी,",
            "कटी सभ कलिपना, मिलकु काई माफ़ी,",
            "तमअ तलाफ़ी, कंहिं सां करे कीनकी।",
        ],
        "lines_roman": [
            "sacī sarāfī, satigura ɗinī sika khe,",
            "pehī ɗināini pāṇa meṁ, sāmī sama sāfī,",
            "kaṭī sabha kalipanā, milaku kāī māfī,",
            "tamaa talāfī, kaṁhiṁ sāṁ kare kīnakī.",
        ],
        "hi": [
            "सद्गुरु ने सच्चे प्रेमी को सोने की असली परख (सच्ची सराफ़ी) सिखा दी,",
            "सामी कहते हैं, उसके भीतर ही समदर्शी निर्मलता भर दी;",
            "सारी कल्पना काटकर स्वामित्व की काई और अहंकार से मुक्त कर दिया—",
            "और अब वह किसी के साथ भी लालच या सौदेबाज़ी-बदले की चाह नहीं रखता!",
        ],
        "en": [
            "The true Guru taught eager longing the craft of honest gold-assaying,",
            "Pouring clear, even cleanliness right inside the heart, says Saami;",
            "Slicing illusion clean and pardoning possession's mossy pride—",
            "He plays zero greedy bargaining or payback with anyone!",
        ],
        "poetic_hi": (
            "सच्ची सराफ़ी दे दी गुरु ने, प्रेमी को आज,\n"
            "भीतर भर दी समता-साफ़ी, सामी सुख का राज;\n"
            "कल्पना काटी मिली माफ़ी, छूटा माल-अभिमान—\n"
            "लालच-बदला न रखे किसी से, निर्मल एक समान!"
        ),
        "poetic_en": (
            "Honest gold-testing came straight from the Guru's steady hand,\n"
            "Flooding even clarity inside, says Saami, calm and grand.\n"
            "Fantasy cut, pride's mossy claim washed off completely clean—\n"
            "No greedy payback games survive anywhere he's seen."
        ),
        "explanation_hi": "गुरु की सराफ़ी खरा-खोटा परखना सिखाकर बदले या लालच की सारी गणना मिटा देती है।",
        "explanation_en": "True spiritual assaying washes away pride and ends greedy quid-pro-quo.",
    },
    {
        "uid": "saami_gurmukh_be_004",
        "sloka_num": 221,
        "orig_sloka_num": 4,
        "sub_section": "Gurmukh (Be)",
        "book_page": 179,
        "pdf_page": 399,
        "variants_note": "clean high-res scan on san_0570.pdf p.399; footnotes gloss farikh=free, balak=innocent child",
        "lines_dev": [
            "अंधो जीउ अहमक़ु, सचु सुञाणे कीनकी,",
            "ॾेही जाणी पाण खे, भोगे नितु नरकु,",
            "विरलो को गुरमुखु रहे, क़ुरनी कों फ़ारक़ु,",
            "बाणिया थी बालकु, वरते सभि वहवार में।",
        ],
        "lines_roman": [
            "aṁdho jīu ahamaqu, sacu suñāṇe kīnakī,",
            "ɗehī jāṇī pāṇa khe, bhoge nitu naraku,",
            "viralo ko guramukhu rahe, quranī koṁ fāraqu,",
            "bāṇiyā thī bālaku, varate sabhi vahavāra meṁ.",
        ],
        "hi": [
            "अंधा और मूर्ख जीव सच्चे तत्व को नहीं पहचान पाता,",
            "अपने आपको केवल देह मानकर वह रोज़ाना दुखों का नर्क भोगता रहता है;",
            "कोई विरला गुरमुख ही चिंता-झंझट से आज़ाद (फ़ारिग़) रह पाता है—",
            "और अबोध बालक जैसा निष्कपट बनकर संसार के सारे व्यवहार करता है!",
        ],
        "en": [
            "The blind, foolish soul fails to recognize plain Truth,",
            "Taking itself for mere flesh and roasting in daily hell;",
            "Only a rare Gurmukh walks untangled and free of anxious strain—",
            "Moving through everyday dealings innocent as a small child!",
        ],
        "poetic_hi": (
            "अंधा-अहमक़ जीव कभी, सच न सके पहचान,\n"
            "देह मानकर खुद को, भोगे नर्क-निदान;\n"
            "विरला गुरमुख मुक्त रहे, झंझट से बेफ़िक्र—\n"
            "सरल बालक बन चले, जग-व्यवहार सुशीर!"
        ),
        "poetic_en": (
            "Blind foolishness misses the plainest Truth in view,\n"
            "Mistaking flesh for Self to cook in daily hell anew.\n"
            "One rare Gurmukh walks unbothered, free of every net—\n"
            "Playing daily business plain like a child without a debt."
        ),
        "explanation_hi": "देह-अभिमान ही नित्य नर्क है; सच्चा ज्ञानी बालक जैसी सरलता से हर कामकाज निभाता है।",
        "explanation_en": "Body-pride breeds daily hell; the Gurmukh moves through errands simple as a child.",
    },
    {
        "uid": "saami_gurmukh_be_005",
        "sloka_num": 222,
        "orig_sloka_num": 5,
        "sub_section": "Gurmukh (Be)",
        "book_page": 179,
        "pdf_page": 399,
        "variants_note": "clean high-res scan on san_0570.pdf p.399",
        "lines_dev": [
            "अलखु अदालती, करे अदालत अलिथी,",
            "समुझे को सामी चए, माहिलु महब्बती,",
            "जंहिंखे ॾिनी सतिगुरुअ, सच जी रहति रती,",
            "मेटी मन मती, वरती वेद विचार सां।",
        ],
        "lines_roman": [
            "alakhu adālatī, kare adālata alithī,",
            "samujhe ko sāmī cae, māhilu mahabbatī,",
            "jaṁhiṁkhe ɗinī satigurua, saca jī rahati ratī,",
            "meṭī mana matī, varatī veda vicāra sāṁ.",
        ],
        "hi": [
            "वह अलख प्रभु स्वयं सबसे निष्पक्ष न्यायाधीश है और निर्लेप न्याय करता है,",
            "सामी कहते हैं, कोई प्रेम में रँगा हुआ साधक ही इसे समझ पाता है—",
            "जिसे सद्गुरु ने सत्य की रहनी और रंग दे दिया हो,",
            "और जिसने मनमानी मति मिटाकर वेद-विचार से जीवन जिया हो!",
        ],
        "en": [
            "The Unseen Judge Himself runs an utterly impartial court;",
            "Only a lover immersed deep in love grasps it, says Saami—",
            "One gifted Truth's dyed conduct by the true Guru,",
            "Wiping self-willed habits away to live by clear inquiry!",
        ],
        "poetic_hi": (
            "अलख अदालती न्याय करे, निर्लेप अचल विचार,\n"
            "सामी कोई आशिक़ बूझे, प्रेम में जो हर बार;\n"
            "सद्गुरु ने दी सत्य-रहनी, रंग में दिया भिगोय—\n"
            "मनमानी मति त्याग चला, वेद-विवेक संजोय!"
        ),
        "poetic_en": (
            "The Unseen Magistrate judges straight without a hidden fee,\n"
            "Read only by the lover steeped deep in constancy.\n"
            "Given Truth's bright dyed conduct straight from a Guru's grace—\n"
            "Dropping self-will to walk clear, says Saami, in every place."
        ),
        "explanation_hi": "अलख का न्याय पूर्णतः निर्लेप है; उसे वही समझता है जो मनमानी छोड़ विवेक से चले।",
        "explanation_en": "God's spotless justice reveals itself to those who drop self-will for clear inquiry.",
    },
    {
        "uid": "saami_gurmukh_be_006",
        "sloka_num": 223,
        "orig_sloka_num": 6,
        "sub_section": "Gurmukh (Be)",
        "book_page": 179,
        "pdf_page": 399,
        "variants_note": "clean high-res scan on san_0570.pdf p.399; Tawhid/Advaita bridge!",
        "lines_dev": [
            "सामी चए शरीकु, आहे कोन अल्लाह जो,",
            "कियो सिक सचीअ सां, तालिबनि तहक़ीक़ु,",
            "चढ़िया ऐन अर्श ते, थी बेहद बारीकु,",
            "नैननि कों नज़ीकु, सुतह ॾिसनि सुपिरिनि।",
        ],
        "lines_roman": [
            "sāmī cae śarīku, āhe kona allāha jo,",
            "kiyo sika sacīa sāṁ, tālibani tahaqīqu,",
            "caṛhiyā aina arśa te, thī behada bārīku,",
            "nainani koṁ nazīku, sutaha ɗisani supirini.",
        ],
        "hi": [
            "सामी कहते हैं, उस एक अल्लाह-परमात्मा का कोई दूसरा साझीदार (शरीक) नहीं है,",
            "सच्चे खोजियों ने पूरी तड़प के साथ इस सत्य की गहरी जाँच-पड़ताल की है;",
            "अत्यंत सूक्ष्म होकर वे सीधे परम सिंहासन (अर्श) पर जा चढ़े—",
            "और अब अपनी आँखों से भी अधिक निकट सहज ही प्रियतम को निहारते हैं!",
        ],
        "en": [
            "Allah has zero partner or second anywhere, says Saami—",
            "Earnest seekers tested and verified this with honest longing;",
            "Growing infinitely subtle, they ascended to the very Throne—",
            "Beholding the Beloved effortlessly nearer than their own eyes!",
        ],
        "poetic_hi": (
            "सामी कहें शरीक नहीं, अल्लाह के संग कोय,\n"
            "तालिब सच्ची सिक से, तहक़ीक़ करें सुजोय;\n"
            "बेहद सूक्ष्म हो चढ़ गए, अर्श-शिखर उस पार—\n"
            "नैनों से भी पास लखें, सहज प्रिय-दीदार!"
        ),
        "poetic_en": (
            "Zero partner shares the throne with Allah, says Saami plain;\n"
            "Honest seekers checked it deep through longing's quiet flame.\n"
            "Finer than a ray, they climbed straight to the highest Seat—\n"
            "Closer than their own two eyes the Friend shines sweet."
        ),
        "explanation_hi": "सामी का अद्वैत-तौहीद संगम: जब कोई साझीदार नहीं बचता, तभी अर्श पर आँखों से भी पास दर्शन होता है।",
        "explanation_en": "Saami unites Tawhid and Advaita: with zero 'second', the Beloved shines closer than your eyes.",
    },
    {
        "uid": "saami_gurmukh_be_007",
        "sloka_num": 224,
        "orig_sloka_num": 7,
        "sub_section": "Gurmukh (Be)",
        "book_page": 180,
        "pdf_page": 400,
        "variants_note": "clean high-res scan on san_0570.pdf p.400",
        "lines_dev": [
            "सामी सभेई, संत लकाइनि समता,",
            "विरले कंहिं गुरमुख खे, सची सुध पेई,",
            "पाण ॾिनो जंहिं पाण में, टिका टपी ॾेई,",
            "लोक परलोक बिई, लंघे लाल गुलाल थिया।",
        ],
        "lines_roman": [
            "sāmī sabheī, saṁta lakāini samatā,",
            "virale kaṁhiṁ guramukha khe, sacī sudha peī,",
            "pāṇa ɗino jaṁhiṁ pāṇa meṁ, ṭikā ṭapī ɗeī,",
            "loka pariloka biī, laṁghe lāla gulāla thiyā.",
        ],
        "hi": [
            "सामी कहते हैं, सभी सच्चे संत समान रूप से समता की ही राह दिखाते हैं,",
            "पर किसी विरले गुरमुख को ही इसकी सच्ची समझ लग पाती है;",
            "सब छोटे पड़ाव लाँघकर जिसने अपने आप को अपने ही आप में सौंप दिया—",
            "वह इस लोक और परलोक दोनों को पार कर लाल-गुलाल सा आनंदमय चमक उठा!",
        ],
        "en": [
            "Every true saint teaches pure evenness to all, says Saami,",
            "Yet only a rare Gurmukh catches the genuine news;",
            "Leaping past small halts to surrender himself into himself—",
            "Crossing both this world and the next, he glows radiant crimson!",
        ],
        "poetic_hi": (
            "सभी संत दिखाते सामी, समता की ही राह,\n"
            "विरले गुरमुख को मिली, सच्ची सुध-अथाह;\n"
            "पड़ाव लाँघ निज आप में, आप दिया जो वार—\n"
            "लोक-परलोक पार हो, चमका लाल गुलाल अपार!"
        ),
        "poetic_en": (
            "All real saints point equally to one calm level plane;\n"
            "One rare Gurmukh hears the signal ring clear past brain.\n"
            "Hopping minor stops to fold himself straight in himself—\n"
            "Past earth and heaven both, he blooms bright crimson on the shelf."
        ),
        "explanation_hi": "छोटे पड़ाव लाँघकर अपने आप में समाने से लोक-परलोक दोनों पार हो जाते हैं।",
        "explanation_en": "Skipping minor detours to fold into oneself crosses both worlds glowing bright.",
    },
    {
        "uid": "saami_gurmukh_be_008",
        "sloka_num": 225,
        "orig_sloka_num": 8,
        "sub_section": "Gurmukh (Be)",
        "book_page": 180,
        "pdf_page": 400,
        "variants_note": "clean high-res scan on san_0570.pdf p.400",
        "lines_dev": [
            "सुपिरियान जो पेरु, संत लकाइनि सभि खे,",
            "घरी पांहिंजे घर मूं, कंहिं गुरमुख लधो घेहुरु,",
            "विन्यो अलिप लख ते, थी निरपखु निरवेरु,",
            "सामी जिअं सुमेरु, करे कान कल्पना।",
        ],
        "lines_roman": [
            "supiriyāna jo peru, saṁta lakāini sabhi khe,",
            "gharī pāṁhiṁje ghara mūṁ, kaṁhiṁ guramukha ladho ghehuru,",
            "vinyo alipa lakha te, thī nirapakhu niraveru,",
            "sāmī jiaṁ sumeru, kare kāna kalapanā.",
        ],
        "hi": [
            "संत सबको प्रियतम के चरण-चिह्न और मार्ग दिखाते रहते हैं,",
            "पर किसी विरले गुरमुख ने ही अपने घर के भीतर वह गहरा भेद खोजा;",
            "निष्पक्ष और वैर-रहित होकर वह निर्लेप अलख के शिखर तक पहुँच गया—",
            "और, सामी कहते हैं, सुमेरु पर्वत की तरह अचल होकर अब कोई कल्पना नहीं करता!",
        ],
        "en": [
            "Saints mark out the Beloved's footprints open for everyone;",
            "Yet one rare Gurmukh traced that deep secret right inside his home—",
            "Turning impartial and free of grudge atop the stainless peak,",
            "Unmoved as Mount Meru, spinning zero fantasy, says Saami!",
        ],
        "poetic_hi": (
            "प्रियतम के चरण-चिह्न सब, संत दिखाएँ साफ़,\n"
            "विरले गुरमुख घर खोजा, गहरा भेद निष्पाप;\n"
            "निष्पक्ष और निर्वैर हो, पहुँचा अलिप-विचार—\n"
            "सुमेरु-सा अचल सामी, कल्पना न एक बार!"
        ),
        "poetic_en": (
            "Saints map the Beloved's track right past your garden gate;\n"
            "One rare Gurmukh hunts it deep indoors before it's late.\n"
            "Unbiased and free of grudges on the spotless crest—\n"
            "Rock-still like Mount Meru, says Saami, unimpressed."
        ),
        "explanation_hi": "निष्पक्ष और वैर-मुक्त होकर घर-भीतर मिला आत्म-ज्ञान सुमेरु पर्वत जैसा अडिग बनाता है।",
        "explanation_en": "Finding the Beloved indoors leaves you grudge-free and steady as Mount Meru.",
    },
    {
        "uid": "saami_gurmukh_be_009",
        "sloka_num": 226,
        "orig_sloka_num": 9,
        "sub_section": "Gurmukh (Be)",
        "book_page": 180,
        "pdf_page": 400,
        "variants_note": "clean high-res scan on san_0570.pdf p.400; footnote 1 notes variant thuri",
        "lines_dev": [
            "राम नगर जो राहु, संत लकाइनि सभि खे,",
            "पुहतो को बिरह सती, दरदवंदु दानाहु,",
            "रखियो जंहिं रहसि सां, वचन ते विसाहु,",
            "ऐन अलिप अचाहु, सामी रहे सियार में।",
        ],
        "lines_roman": [
            "rāma nagara jo rāhu, saṁta lakāini sabhi khe,",
            "puhato ko biraha satī, daradavaṁdu dānāhu,",
            "rakhiyo jaṁhiṁ rahasi sāṁ, vacana te visāhu,",
            "aina alipa acāhu, sāmī rahe siyāra meṁ.",
        ],
        "hi": [
            "संत सबको 'राम-नगर' की सीधी राह दिखाते हैं,",
            "पर पहुँचता वही है जिसके भीतर सच्चा विरह, सहानुभूति और विवेक हो;",
            "जिसने गहरी ललक के साथ गुरु-वचन पर पूरा भरोसा रखा—",
            "सामी कहते हैं, वह निर्लेप और चाहत-रहित होकर सदा जाग्रत होश में जीता है!",
        ],
        "en": [
            "Saints draw the plain map leading straight to Ram's own City (Ram-Nagar);",
            "Yet only the tender, wise, longing soul truly arrives—",
            "Holding loving trust in every word the teacher spoke,",
            "Utterly spotless, desireless, and wide awake, says Saami!",
        ],
        "poetic_hi": (
            "राम-नगर का सीधा पथ, संत दिखाएँ नित्य,\n"
            "पहुँचे वही जो विरह-सती, दर्दवंद और चित्त;\n"
            "प्रेम-भरोसे वचन माना, सामी अलिप अचाह—\n"
            "सदा जाग्रत होश रहे, निर्भय और बेपरवाह!"
        ),
        "poetic_en": (
            "Saints draw the open highway straight to Ram's bright town;\n"
            "Only tender longing hearts walk it all the way down.\n"
            "Keeping warm trust inside the Word without a selfish want—\n"
            "Stainless, awake, says Saami, calm inside the haunt."
        ),
        "explanation_hi": "राम-नगर केवल नक़्शे से नहीं, करुणा, विरह और वचन-विश्वास से पाया जाता है।",
        "explanation_en": "Ram's City opens to compassion, honest longing, and steady trust in the Word.",
    },
    {
        "uid": "saami_gurmukh_be_010",
        "sloka_num": 227,
        "orig_sloka_num": 10,
        "sub_section": "Gurmukh (Be)",
        "book_page": 181,
        "pdf_page": 401,
        "variants_note": "clean high-res scan on san_0570.pdf p.401; footnote 1 glosses patu=wastu",
        "lines_dev": [
            "हरिजन ॾसी हटु, दारूं ॾिअनि दरद जो,",
            "समुझी करे को सूरमो, प्रीत सचीअ सां पटु,",
            "कटी सभ कलिपना, सामी थियो समरथु,",
            "कथे कीन अकथु, इस्थिति रहे अनंद में।",
        ],
        "lines_roman": [
            "harijana ɗasī haṭu, dārūṁ ɗiani darada jo,",
            "samujhī kare ko sūramo, prīta sacīa sāṁ paṭu,",
            "kaṭī sabha kalipanā, sāmī thiyo samarathu,",
            "kathe kīna akathu, isthiti rahe anaṁda meṁ.",
        ],
        "hi": [
            "हरि-भक्त अपनी औषधि-दुकान (हाट) खोलकर भव-पीड़ा की सच्ची दवा बाँटते हैं,",
            "कोई शूरवीर ही समझदारी और सच्ची प्रीति से वह अनमोल सौदा लेता है;",
            "सारी कल्पना काटकर, सामी कहते हैं, वह पूरी तरह समर्थ हो जाता है—",
            "और अकथनीय को मुँह से बके बिना सदा आनंद में स्थिर टिका रहता है!",
        ],
        "en": [
            "God's devotees point out the apothecary dispensing real medicine for pain;",
            "Only a bold hero buys that remedy with honest love;",
            "Slicing illusion clean, he stands wholly capable, says Saami—",
            "Never babbling the Unspeakable, anchored calmly in joy!",
        ],
        "poetic_hi": (
            "हरिजन हाट दिखाते हैं, दर्द की सच्ची दवा,\n"
            "शूरवीर समझ प्रीत से, लेवे वह अचल नशा;\n"
            "कल्पना काट समर्थ बने, सामी न कहे अकथ—\n"
            "सदा आनंद स्थिर रहे, सहज सरल यह पथ!"
        ),
        "poetic_en": (
            "God's friends keep open a clean shop curing inner ache;\n"
            "One bold soul steps up in love to grab the dose it takes.\n"
            "Cutting fantasy, standing whole, leaving silence unbroken—\n"
            "Anchored calm in steady bliss, says Saami, unspoken."
        ),
        "explanation_hi": "हरिजनों की दवा लेते ही कल्पना कटती है और अकथ अनुभव आनंदमय मौन बन जाता है।",
        "explanation_en": "Real medicine from devotees cuts illusion and leaves joy quietly unspoken.",
    },
    {
        "uid": "saami_gurmukh_be_011",
        "sloka_num": 228,
        "orig_sloka_num": 11,
        "sub_section": "Gurmukh (Be)",
        "book_page": 181,
        "pdf_page": 401,
        "variants_note": "clean high-res scan on san_0570.pdf p.401; footnote notes variant wisari",
        "lines_dev": [
            "अॻोती बारी, लख लकाइनि अलिथी,",
            "समुझे को सामी चए, आतम अधिकारी,",
            "जाॻी जंहिं जगत जी, पती विसारी,",
            "बेहद जी बारी, पती विन्यो पाकु थी।",
        ],
        "lines_roman": [
            "ag̱otī bārī, lakha lakāini alithī,",
            "samujhe ko sāmī cae, ātama adhikārī,",
            "jāg̱ī jaṁhiṁ jagata jī, patī visārī,",
            "behada jī bārī, patī vinyo pāku thī.",
        ],
        "hi": [
            "निर्लेप संत सबसे आगे खुलने वाली अंतःकरण की खिड़की की झलक दिखाते हैं,",
            "सामी कहते हैं, कोई योग्य आत्म-अधिकारी ही इसे समझ पाता है;",
            "जिसने जागकर संसार की सारी नकली प्रतिष्ठा और आस भुला दी—",
            "वह शुद्ध और निर्मल होकर सीधे उस असीम धाम की खिड़की से जा लगा!",
        ],
        "en": [
            "Unstained sages point straight to the forward inner window;",
            "Only a fit seeker of the Self truly grasps it, says Saami—",
            "Waking to forget the world's petty credit and clinging,",
            "He steps out spotless straight through the casement of the Boundless!",
        ],
        "poetic_hi": (
            "आगे वाली बारी का, संत दें अलिप इशारा,\n"
            "सामी बूझे अधिकारी, आतम-खोजी प्यारा;\n"
            "जागकर जग की प्रतिष्ठा, जिसने दी है बिसार—\n"
            "शुद्ध हो पहुँचा बेहद द्वारे, खुला अनंत संसार!"
        ),
        "poetic_en": (
            "Spotless sages point ahead to the bright front inner pane;\n"
            "Only a ready Self-seeker sees past worldly gain.\n"
            "Forgetting town-built honors once eyes click wide awake—\n"
            "Clean and light, says Saami, boundless casements open break."
        ),
        "explanation_hi": "संसार की प्रतिष्ठा भुलाने पर ही असीम आनंद की अगली खिड़की खुलती है।",
        "explanation_en": "Forgetting worldly honors clears the spotless window opening into the Boundless.",
    },
    {
        "uid": "saami_gurmukh_be_012",
        "sloka_num": 229,
        "orig_sloka_num": 12,
        "sub_section": "Gurmukh (Be)",
        "book_page": 181,
        "pdf_page": 401,
        "variants_note": "clean high-res scan on san_0570.pdf p.401; footnotes gloss wastu, dhirajwan",
        "lines_dev": [
            "जेको भिक करे, दरदवंदनि जी दर ते,",
            "तंहिंखे सिक समुझ सां, ॾिअनि भंडार भरी,",
            "वही अलिप तख़त ते, धीर सुधो धरी,",
            "सामी ॾिसी ठरी, अंदर बाहर आतमा।",
        ],
        "lines_roman": [
            "jeko bhika kare, daradavaṁdani jī dara te,",
            "taṁhiṁkhe sika samujha sāṁ, ɗiani bhaṁḍāra bharī,",
            "vahī alipa takhata te, dhīra sudho dharī,",
            "sāmī ɗisī ṭharī, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "जो कोई करुणावान संतों के द्वार पर विनम्रता से याचना करता है,",
            "उसे वे प्रेम और समझ के साथ आनंद के पूरे भंडार भरकर दे देते हैं;",
            "अटल धैर्य धारण करके वह निर्लेप राजसिंहासन पर बैठ जाता है—",
            "और, सामी कहते हैं, भीतर-बाहर एक ही आत्मा देखकर परम शीतल हो जाता है!",
        ],
        "en": [
            "Whoever stands humbly begging at the door of compassionate saints,",
            "Receives overflowing storerooms packed with love and clear sense;",
            "Holding steady patience, he sits upon the stainless throne—",
            "Cooling completely as one Self shines indoors and out, says Saami!",
        ],
        "poetic_hi": (
            "दर्दवंद संतों के द्वार, विनम्र हो माँगे जोय,\n"
            "सिक-समझ से भर भंडार, दें निर्मल मन धोय;\n"
            "अटल धीरज से निर्लेप तख़्त, जा बैठा सुजान—\n"
            "सामी शीतल बाहर-भीतर, आतम एक समान!"
        ),
        "poetic_en": (
            "Wait humble at the threshold where tender sages dwell,\n"
            "And they fill whole barns with love and clarity as well.\n"
            "Poised on the stainless throne with unshakeable patience calm—\n"
            "One Self outdoors and in cools all, says Saami, like balm."
        ),
        "explanation_hi": "करुणावान संतों की देहली पर विनम्रता से जाने वाले को प्रेम-समझ के अक्षय भंडार मिलते हैं।",
        "explanation_en": "Humility at compassionate doors fills whole storehouses of love and calm vision.",
    },
    {
        "uid": "saami_gurmukh_be_013",
        "sloka_num": 230,
        "orig_sloka_num": 13,
        "sub_section": "Gurmukh (Be)",
        "book_page": 182,
        "pdf_page": 402,
        "variants_note": "clean high-res scan on san_0570.pdf p.402; footnotes gloss ukati=speaker, saroto=listener",
        "lines_dev": [
            "उकतीअ खे सरोतो, सियाणे सिञाको मिलियो,",
            "तिन्ही बेहद बुध सां, प्रिम हारु पोतो,",
            "पाई चढ़िया चित ते, चुसतु बधी चोलो,",
            "काइनि न गोतो, सामी चए संसार में।",
        ],
        "lines_roman": [
            "ukatīa khe saroto, siyāṇe siñāko miliyo,",
            "tinhī behada budha sāṁ, prima hāru poto,",
            "pāī caṛhiyā cita te, cusatu badhī colo,",
            "kāini n goto, sāmī cae saṁsāra meṁ.",
        ],
        "hi": [
            "जब सच्चे वक्ता को समझदार श्रोता और सच्चा पारखी मिल जाता है,",
            "तो वे दोनों असीम विवेक से प्रेम का सुंदर हार गूँथ देते हैं;",
            "आत्म-संयम का चुस्त चोला पहनकर वे चित्त की ऊँचाई पर चढ़ जाते हैं—",
            "और, सामी कहते हैं, संसार के सागर में कभी गोता खाकर नहीं डूबते!",
        ],
        "en": [
            "When an honest speaker finds a sharp, perceptive listener,",
            "Together with boundless wit they string love's bright garland;",
            "Cinched snug in a clean tunic, climbing steady above the mind—",
            "They never swallow water or drown in this world, says Saami!",
        ],
        "poetic_hi": (
            "सच्चे वक्ता को मिल गया, चतुर सुजान श्रोता,\n"
            "असीम बुद्धि से प्रेम-हार, दोनों ने मिल पोता;\n"
            "चुस्त चोला बाँध चित्त चढ़े, संयम के ही साथ—\n"
            "सामी कभी न गोता खाएँ, जग-समुंद के माथ!"
        ),
        "poetic_en": (
            "Match an honest speaker to an ear that listens right,\n"
            "And boundless wisdom strings a wreath of glowing love and light.\n"
            "Buckled snug in steady dress atop the mind's calm ridge—\n"
            "They never sink inside this town, says Saami, off the bridge."
        ),
        "explanation_hi": "जहाँ सच्चे गुरु और जाग्रत शिष्य का मेल हो, वहाँ प्रेम का हार बनता है और डूबने का भय मिटता है।",
        "explanation_en": "Speaker and listener in harmony weave love's garland and rise clean past drowning.",
    },
    {
        "uid": "saami_gurmukh_be_014",
        "sloka_num": 231,
        "orig_sloka_num": 14,
        "sub_section": "Gurmukh (Be)",
        "book_page": 182,
        "pdf_page": 402,
        "variants_note": "clean high-res scan on san_0570.pdf p.402",
        "lines_dev": [
            "पियो सागरु पारी, लहरियूं मारे लोभ जूं,",
            "सामी तंहिं में समुझ री, वही वस सारी,",
            "लंघे चढ़ियो लख ते, को आतम अधिकारी,",
            "ममता संहारी, पहुंचाई थी पद में।",
        ],
        "lines_roman": [
            "piyo sāgaru pārī, lahariyūṁ māre lobha jūṁ,",
            "sāmī taṁhiṁ meṁ samujha rī, vahī vasa sārī,",
            "laṁghe caṛhiyo lakha te, ko ātama adhikārī,",
            "mamatā saṁhārī, pahuṁcāī thī pada meṁ.",
        ],
        "hi": [
            "यह गहरा संसार-सागर लोभ की भयानक लहरें मारता फैला है,",
            "सामी कहते हैं, बिना समझ के सारी बस्ती उसी में बहती चली जाती है;",
            "कोई योग्य आत्म-अधिकारी ही उसे लाँघकर अलख पर चढ़ पाता है—",
            "और ममता को नष्ट कर सीधे परम पद पर पहुँच जाता है!",
        ],
        "en": [
            "The wide ocean slaps ferocious waves of greed against the shore;",
            "Without insight the whole neighborhood floats downstream, says Saami;",
            "Only a fit friend of the Self crosses onto the Unseen—",
            "Slaying clinging cleanly to land in the highest state!",
        ],
        "poetic_hi": (
            "लोभ की लहरें उछालता, यह गहरा संसार,\n"
            "बिन समझ सारी बस्ती बहे, सामी बारंबार;\n"
            "आतम-अधिकारी चढ़ गया, अलख शिखर उस पार—\n"
            "ममता मार पहुँच गया, पूरन पद-दरबार!"
        ),
        "poetic_en": (
            "Greed kicks wild whitecaps straight across this restless bay;\n"
            "Without clear sight the entire crowd drifts helplessly away.\n"
            "One ready Self-seeker scales the ridge past foam and roar—\n"
            "Cutting clinging clean, says Saami, home on the high shore."
        ),
        "explanation_hi": "लोभ की लहरों से बचने का एक ही उपाय है: समझदारी से ममता का संहार।",
        "explanation_en": "Insight slays clinging and carries a fit seeker dry above greed's towering waves.",
    },
    {
        "uid": "saami_gurmukh_be_015",
        "sloka_num": 232,
        "orig_sloka_num": 15,
        "sub_section": "Gurmukh (Be)",
        "book_page": 182,
        "pdf_page": 402,
        "variants_note": "clean high-res scan on san_0570.pdf p.402",
        "lines_dev": [
            "रची सभ रहंदी, ख़लक़ ख़ाम ख़ियाल में,",
            "सति जाणे सुपने जी, बिना नीर नदी,",
            "विरले कंहिं गुरमुख लधी, किरपा साणु कंधी,",
            "मेटी चंॻी मंदी, सामी जुड़ियो सरूप सां।",
        ],
        "lines_roman": [
            "racī sabha rahaṁdī, khalaqa khāma khiyāla meṁ,",
            "sati jāṇe supane jī, binā nīra nadī,",
            "virale kaṁhiṁ guramukha ladhī, kirapā sāṇu kaṁdhī,",
            "meṭī caṁg̱ī maṁdī, sāmī juṛiyo sarūpa sāṁ.",
        ],
        "hi": [
            "सारी सृष्टि कच्चे ख़यालों और अटकलों में ही उलझी रहती है,",
            "सपने में बहती बिना पानी की नदी को भी सच मान बैठती है;",
            "किसी विरले गुरमुख ने ही कृपा से सुरक्षित किनारा पा लिया—",
            "और अच्छे-बुरे का भेद मिटाकर, सामी कहते हैं, अपने स्वरूप से जुड़ गया!",
        ],
        "en": [
            "Nearly everyone lingers stuck inside half-baked daydreams,",
            "Treating a dry dream-river as rushing water;",
            "One rare Gurmukh grabbed safe bank by gentle grace—",
            "Wiping 'good' and 'bad' labels off to join pure Being, says Saami!",
        ],
        "poetic_hi": (
            "कच्चे ख़यालों में उलझी, सारी सृष्टि आज,\n"
            "बिन पानी सपना-नदी को, माने सच्चा राज;\n"
            "विरले गुरमुख कृपा से, पाया सुरक्षित तीर—\n"
            "भला-बुरा मिटा सामी जुड़ा, निज सरूप गंभीर!"
        ),
        "poetic_en": (
            "Crowds stay tangled deep inside half-baked daydream haze,\n"
            "Swearing a waterless dream-creek floods past their own gaze.\n"
            "One rare Gurmukh caught solid shore by steady grace alone—\n"
            "Dropping 'good' and 'bad', says Saami, back in Being's zone."
        ),
        "explanation_hi": "बिना पानी की स्वप्न-नदी को सच मानने से निकलकर अच्छे-बुरे का भेद मिटना ही मुक्ति है।",
        "explanation_en": "Stepping past the dry dream-river dissolves judgment into calm oneness.",
    },
    {
        "uid": "saami_gurmukh_be_016",
        "sloka_num": 233,
        "orig_sloka_num": 16,
        "sub_section": "Gurmukh (Be)",
        "book_page": 183,
        "pdf_page": 403,
        "variants_note": "clean high-res scan on san_0570.pdf p.403; 6th Begampura echo!",
        "lines_dev": [
            "रची सभ रही, थी ख़लक़ पांहिंजे ख़ियाल में,",
            "विरले कंहिं गुरमुख कथी, सामी ॻाल्हि सही,",
            "चढ़ियो अलिप अच ते, पंज ई दूत दही,",
            "करे राजु रहे, सदा बेगमपुर जो।",
        ],
        "lines_roman": [
            "racī sabha rahī, thī khalaqa pāṁhiṁje khiyāla meṁ,",
            "virale kaṁhiṁ guramukha kathī, sāmī g̱ālhi sahī,",
            "caṛhiyo alipa aca te, paṁja ī dūta dahī,",
            "kare rāju rahe, sadā begamapura jo.",
        ],
        "hi": [
            "सारी ख़लक़त अपने ही ख़यालों के ताने-बाने में फँसी रहती है,",
            "सामी कहते हैं, किसी विरले गुरमुख ने ही सच्ची बात कही और समझी;",
            "पाँचों दूतों को कुचलकर वह निर्लेप ऊँचे शिखर पर चढ़ बैठा—",
            "और अब सदा 'बेगमपुरा' (शोक-रहित धाम) का निर्भय राज करता है!",
        ],
        "en": [
            "All creation stays woven deep inside its own passing notions;",
            "Only a rare Gurmukh spoke and locked the true word, says Saami—",
            "Crushing all five foes to climb the spotless summit,",
            "Ruling forever inside griefless Begampura!",
        ],
        "poetic_hi": (
            "अपने ही ख़यालों में फँसा, सारा जन-समुदाय,\n"
            "सामी विरले गुरमुख ने, सच्ची बात सुनाय;\n"
            "पाँचों दूत मिटा चढ़ा, निर्लेप अचल शिखर—\n"
            "सदा बेगमपुर राज करे, शोक-रहित निडर!"
        ),
        "poetic_en": (
            "Everyone sits tangled tight inside private daydreams;\n"
            "One rare Gurmukh spoke straight truth past the fog, it seems.\n"
            "Routing all five foes to stand atop the stainless crest—\n"
            "Forever king in Begampura, says Saami, calm and blessed."
        ),
        "explanation_hi": "कामादि पाँच दूत हारते ही साधक अपने ही मन में शोक-रहित बेगमपुरा बसा लेता है।",
        "explanation_en": "Routing the five inner foes builds griefless Begampura right where you live.",
    },
    {
        "uid": "saami_gurmukh_be_017",
        "sloka_num": 234,
        "orig_sloka_num": 17,
        "sub_section": "Gurmukh (Be)",
        "book_page": 183,
        "pdf_page": 403,
        "variants_note": "clean high-res scan on san_0570.pdf p.403",
        "lines_dev": [
            "संसे जगु सारो, मुंझाई मोगो कियो,",
            "कंहिंजो हली कीनकी, चतुराई चारो,",
            "विरलो को गुरमुखु रहे, निरपखु नियारो,",
            "अलिप उजारो, सामी ॾिनो जंहिं सम ते।",
        ],
        "lines_roman": [
            "saṁse jagu sāro, muṁjhāī mogo kiyo,",
            "kaṁhiṁjo halī kīnakī, caturāī cāro,",
            "viralo ko guramukhu rahe, nirapakhu niyāro,",
            "alipa ujāro, sāmī ɗino jaṁhiṁ sama te.",
        ],
        "hi": [
            "संशय ने सारे संसार को उलझाकर एकदम भ्रमित और सुन्न कर दिया है,",
            "उसके आगे किसी की कोई चतुराई या जुगत नहीं चल सकी;",
            "कोई विरला गुरमुख ही निष्पक्ष और सबसे अलग-न्यारा रह पाता है—",
            "सामी कहते हैं, जिसे समता में ही निर्लेप उजाला प्राप्त हो गया हो!",
        ],
        "en": [
            "Doubt has tangled and bewildered the entire planet numb;",
            "Nobody's slick cleverness or tactic ever worked against it;",
            "Only a rare Gurmukh walks unaligned and clean apart—",
            "Gifted spotless daylight right inside even poise, says Saami!",
        ],
        "poetic_hi": (
            "संशय ने सब जगत को, उलझा कर दिया मूढ़,\n"
            "किसी की चतुराई न चली, गहरा यह मर्म गूढ़;\n"
            "विरला गुरमुख निष्पक्ष रहे, सबसे न्यारा-साफ़—\n"
            "समता में उजाला पाया, सामी अलिप निष्पाप!"
        ),
        "poetic_en": (
            "Doubt leaves the whole busy town dizzy, numb, and stuck;\n"
            "Clever plans and slick tricks run flat straight out of luck.\n"
            "One rare Gurmukh stays unaligned, spotless in the sun—\n"
            "Daylight shines inside even poise, says Saami, calm and one."
        ),
        "explanation_hi": "चतुराई से संशय नहीं सुलझता; केवल समता का निर्लेप प्रकाश ही निष्पक्ष जीवन देता है।",
        "explanation_en": "Smart tactics never undo doubt; spotless light inside evenness sets you free.",
    },
    {
        "uid": "saami_gurmukh_be_018",
        "sloka_num": 235,
        "orig_sloka_num": 18,
        "sub_section": "Gurmukh (Be)",
        "book_page": 183,
        "pdf_page": 403,
        "variants_note": "clean high-res scan on san_0570.pdf p.403",
        "lines_dev": [
            "माया मोही मनु, मोगो कियो माण्हुनि जो,",
            "पवनि पउ सागर में, धारी नाना तनु,",
            "विरले कंहिं गुरमुख लधो, अलिथी आतम धनु,",
            "सदाईं परसनु, सामी रहे सियार में।",
        ],
        "lines_roman": [
            "māyā mohī manu, mogo kiyo māṇhuni jo,",
            "pavani pau sāgara meṁ, dhārī nānā tanu,",
            "virale kaṁhiṁ guramukha ladho, alithī ātama dhanu,",
            "sadāīṁ parasanu, sāmī rahe siyāra meṁ.",
        ],
        "hi": [
            "माया ने लोगों के मन को मोहकर एकदम बेसुध और भ्रमित कर डाला है,",
            "अनेक शरीर धारण करते हुए वे इस भवसागर में बार-बार गिरते रहते हैं;",
            "किसी विरले गुरमुख ने ही वह निर्लेप आत्म-धन खोज पाया—",
            "और अब सदा प्रसन्न होकर, सामी कहते हैं, जाग्रत होश में जीता है!",
        ],
        "en": [
            "Maya dazzled human minds right into foggy sleep—",
            "Wearing body after body, falling back inside the sea;",
            "Yet one rare Gurmukh struck stainless wealth of the Self—",
            "Walking forever cheerful and wide awake, says Saami!",
        ],
        "poetic_hi": (
            "माया ने मन मोहकर, किया जनों को मूढ़,\n"
            "नाना तन धर गिर रहे, भव-सागर के गूढ़;\n"
            "विरले गुरमुख पा लिया, अलिप आतम-धन आज—\n"
            "सदा प्रसन्न सियार में, सामी सुख का राज!"
        ),
        "poetic_en": (
            "Maya charmed human minds right past their own front door,\n"
            "Swapping body after body across the turning shore.\n"
            "One rare Gurmukh uncovered stainless wealth deep inside—\n"
            "Forever bright and wide awake, says Saami, satisfied."
        ),
        "explanation_hi": "माया के मोह में उलझे बिना आत्म-धन पाने वाला ही हर हाल में प्रसन्न और जाग्रत रहता है।",
        "explanation_en": "Past maya's fog, stainless Self-wealth keeps one perpetually glad and awake.",
    },
    {
        "uid": "saami_gurmukh_be_019",
        "sloka_num": 236,
        "orig_sloka_num": 19,
        "sub_section": "Gurmukh (Be)",
        "book_page": 184,
        "pdf_page": 404,
        "variants_note": "clean high-res scan on san_0570.pdf p.404",
        "lines_dev": [
            "माया मचाई, कूड़ी रांद कलिपत जी,",
            "विरले कंहिं गुरमुख खे, अलिप में आई,",
            "सामी मिली सरूप सां, ममता मिटाई,",
            "सम थी सदाईं, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "māyā macāī, kūṛī rāṁda kalipata jī,",
            "virale kaṁhiṁ guramukha khe, alipa meṁ āī,",
            "sāmī milī sarūpa sāṁ, mamatā miṭāī,",
            "sama thī sadāīṁ, māṇe mauja mukati jī.",
        ],
        "hi": [
            "माया ने कल्पना का यह पूरा झूठा खेल और बाज़ी रचा रखी है,",
            "पर किसी विरले गुरमुख के भीतर निर्लेप सत्य की समझ आ गई;",
            "सामी कहते हैं, ममता मिटाकर वह अपने असली स्वरूप से मिल बैठा—",
            "और समभाव में स्थित होकर सदा मुक्ति की मौज भोगता है!",
        ],
        "en": [
            "Maya whipped up this whole hollow puppet-game of make-believe;",
            "Only a rare Gurmukh saw straight inside the Spotless;",
            "Erasing clinging to reunite with pure Being, says Saami—",
            "Even-eyed forever, he revels in freedom's effortless joy!",
        ],
        "poetic_hi": (
            "माया ने फैला दिया, झूठा कल्पित खेल,\n"
            "विरले गुरमुख को मिला, निर्लेप का मेल;\n"
            "ममता मिटा सरूप से, सामी जुड़ा सुजाण—\n"
            "समरस हो सदा भोगे, मुक्ति-मौज महान!"
        ),
        "poetic_en": (
            "Maya staged a dizzy game of hollow make-believe;\n"
            "One rare Gurmukh saw through the trick and pulled back up his sleeve.\n"
            "Dropping clinging to meet real Being, says Saami, calm and free—\n"
            "Even-eyed, he savors liberty eternally."
        ),
        "explanation_hi": "जब दुनिया का तमाशा कल्पना समझ में आ जाए, तो समभाव की मुक्ति स्वतः मिल जाती है।",
        "explanation_en": "Seeing maya's make-believe through opens even-eyed liberty automatically.",
    },
    {
        "uid": "saami_gurmukh_be_020",
        "sloka_num": 237,
        "orig_sloka_num": 20,
        "sub_section": "Gurmukh (Be)",
        "book_page": 184,
        "pdf_page": 404,
        "variants_note": "clean high-res scan on san_0570.pdf p.404; classic rope-snake Advaita simile!",
        "lines_dev": [
            "ॾूरूं ॾेखाई, सइकी नांग लोड़ीअ जो,",
            "सामी सघे कोनको, पेरु अॻे पाई,",
            "विरले कंहिं गुरमुख ॾिठो, ॾियो जॻाई,",
            "संसो मिटाई, सुम्हियो सुखपति सेज ते।",
        ],
        "lines_roman": [
            "ɗūrūṁ ɗekhāī, saikī nāṁga loṛīa jo,",
            "sāmī saghe konako, peru ag̱e pāī,",
            "virale kaṁhiṁ guramukha ɗiṭho, ɗiyo jag̱āī,",
            "saṁso miṭāī, sumhiyo sukhapati seja te.",
        ],
        "hi": [
            "जैसे दूर से कोई रस्सी साँप जैसी दिखकर भारी भय पैदा कर देती है,",
            "सामी कहते हैं, उसके डर से कोई आगे क़दम ही नहीं रख पाता;",
            "पर किसी विरले गुरमुख ने विवेक का दीपक जलाकर उसे पास से देख लिया—",
            "और सारा संशय मिटाकर आनंद-स्वामी की सेज पर सुख से सो गया!",
        ],
        "en": [
            "From afar, the fake rope-snake puts a scare in everybody's chest—",
            "So nobody dares take even one step forward, says Saami;",
            "Yet one rare Gurmukh struck a bright lamp and took a close look—",
            "Wiping doubt away to rest calm on the Lord of Joy's bed!",
        ],
        "poetic_hi": (
            "दूर से रस्सी साँप दिखा, डरा सब संसार,\n"
            "सामी कोई आगे न रखे, डर से अपना पाँव;\n"
            "विरले गुरमुख दीप जला, पास देखा जब हाल—\n"
            "संशय मिटाकर सो गया, सुखपति-सेज निहाल!"
        ),
        "poetic_en": (
            "A rope coiled like a cobra freezes crowds far down the road;\n"
            "Nobody dares step closer to check the phantom load.\n"
            "One rare Gurmukh lit a lamp and walked right up to see—\n"
            "Doubt dead, says Saami, sleeping easy on joy's bed totally free."
        ),
        "explanation_hi": "वेदांत का अमर रज्जु-सर्प दृष्टांत: संसार के भय से लड़ने नहीं, विवेक का दीया जलाने की ज़रूरत है।",
        "explanation_en": "Classic rope-snake image: you never fight illusion—just strike a lamp and take a close look.",
    },
    {
        "uid": "saami_gurmukh_be_021",
        "sloka_num": 238,
        "orig_sloka_num": 21,
        "sub_section": "Gurmukh (Be)",
        "book_page": 184,
        "pdf_page": 404,
        "variants_note": "clean high-res scan on san_0570.pdf p.404; footnote 1 glosses asat=behad",
        "lines_dev": [
            "माया मंझि मुकति, विरलो को गुरमुखु रहे,",
            "जंहिंखे ॾसी सतिगुरुअ, जुड़नी जी जुगति,",
            "ॾिई कढी कलिप खे, चेतनु कियाइनि चित,",
            "अलिप सुख असत, सामी पाई सम थियो।",
        ],
        "lines_roman": [
            "māyā maṁjhi mukati, viralo ko guramukhu rahe,",
            "jaṁhiṁkhe ɗasī satigurua, juṛanī jī jugati,",
            "ɗiī kaḍhī kalipa khe, cetanu kiyāini cita,",
            "alipa sukha asata, sāmī pāī sama thiyo.",
        ],
        "hi": [
            "माया के बीच रहते हुए भी कोई विरला गुरमुख ही मुक्त रह पाता है,",
            "जिसे सद्गुरु ने अपने आप से जुड़ने की सच्ची युक्ति दिखा दी हो;",
            "कल्पना को निकालकर उसने अपने चित्त को पूर्ण चेतन बना लिया—",
            "और असीम निर्लेप सुख पाकर, सामी कहते हैं, वह समभाव में एकरस हो गया!",
        ],
        "en": [
            "Free right inside maya's market stands only a rare Gurmukh—",
            "Shown the real knack of union by the true Guru;",
            "Evicting fantasy to wake the whole mind alert—",
            "Claiming boundless stainless joy, he turned even-eyed, says Saami!",
        ],
        "poetic_hi": (
            "माया बीच भी मुक्त रहे, विरला गुरमुख कोय,\n"
            "सद्गुरु ने दी युक्ति जोड़, निर्मल चेतन होय;\n"
            "कल्पना हटा जाग गया, भीतर असीम सुख-सागर—\n"
            "सामी समरस एक हुआ, मिटे सभी आडंबर!"
        ),
        "poetic_en": (
            "Free right inside maya's noise stands one rare Gurmukh calm,\n"
            "Shown union's simplest knack inside the Guru's steady palm.\n"
            "Sweeping fantasy clear out to wake full Consciousness—\n"
            "Claiming boundless joy, says Saami, balanced and unblessed by less."
        ),
        "explanation_hi": "सच्ची मुक्ति दुनिया से भागने में नहीं, गुरु की युक्ति से चित्त को चेतन बनाने में है।",
        "explanation_en": "Real freedom arrives right inside daily life when fantasy clears out of awakened mind.",
    },
    {
        "uid": "saami_gurmukh_be_022",
        "sloka_num": 239,
        "orig_sloka_num": 22,
        "sub_section": "Gurmukh (Be)",
        "book_page": 185,
        "pdf_page": 405,
        "variants_note": "clean high-res scan on san_0570.pdf p.405",
        "lines_dev": [
            "घोड़ो पलाणी, सभुको दौड़े दह दिसा,",
            "सति जाणे संसार खे, चाईं नितु चाणी,",
            "सामी बधो साध संगि, गुरमुखि घरि आणी,",
            "मौज मिली माणी, पाण वराई पाण में।",
        ],
        "lines_roman": [
            "ghoṛo palāṇī, sabhuko dauṛe daha disā,",
            "sati jāṇe saṁsāra khe, cāīṁ nitu cāṇī,",
            "sāmī badho sādha saṁgi, guramukhi ghari āṇī,",
            "mauja milī māṇī, pāṇa varāī pāṇa meṁ.",
        ],
        "hi": [
            "मन का घोड़ा कसकर हर कोई दसों दिशाओं में दौड़ता फिरता है,",
            "संसार को सच मानकर रोज़ाना लालसा के पीछे भागता रहता है;",
            "सामी कहते हैं, गुरमुख ने साधु-संगति में उसे लाकर अपने घर में बाँध लिया—",
            "और अपने ही आप में लौटकर सदा आनंद की मौज भोगता है!",
        ],
        "en": [
            "Saddling up the mind's horse, everyone gallops down ten roads—",
            "Treating the world as solid fact and chasing fresh desires daily;",
            "Yet the Gurmukh led it home to hitch beside good saints, says Saami—",
            "Enjoying easy gladness folded squarely back inside himself!",
        ],
        "poetic_hi": (
            "घोड़ा मन का कस सभी, दौड़ें दसों दिश आज,\n"
            "संसार को सच मान लें, चाहत की ही बाज़;\n"
            "गुरमुख साधू-संग में, घर ला बाँधे सामी—\n"
            "अपने आप समाय के, मौज करे सुख-धामी!"
        ),
        "poetic_en": (
            "Everyone saddles up the mind and gallops east and west,\n"
            "Chasing solid-looking dreams that never stop to rest.\n"
            "The Gurmukh walked that horse straight home beside good saints to tie—\n"
            "Drinking calm joy in himself, says Saami, under open sky."
        ),
        "explanation_hi": "मन का घोड़ा दसों दिशाओं में दौड़ाने के बजाय घर लाकर सत्संग में बाँध देना ही शांति है।",
        "explanation_en": "Instead of racing the mind across ten directions, hitch it calmly at home beside saints.",
    },
    {
        "uid": "saami_gurmukh_be_023",
        "sloka_num": 240,
        "orig_sloka_num": 23,
        "sub_section": "Gurmukh (Be)",
        "book_page": 185,
        "pdf_page": 405,
        "variants_note": "clean high-res scan on san_0570.pdf p.405; classic single-letter insight!",
        "lines_dev": [
            "पनि मूं पढ़ी, हरफ़ु लधो जंहिं हिकड़ो,",
            "सूमरि कीन मुंझनि जान, रातियूं ॾींहां रड़ी,",
            "पजी परम घड़ी, सैलु करे सामी चए।",
        ],
        "lines_roman": [
            "pani mūṁ paṛhī, harafu ladho jaṁhiṁ hikaṛo,",
            "sūmari kīna muṁjhani jāna, rātiyūṁ ɗīṁhāṁ raṛī,",
            "pajī parama ghaṛī, sailu kare sāmī cae.",
        ],
        "hi": [
            "अनेक पन्ने पलटकर जिसने अंततः केवल एक ही सच्चा अक्षर खोज निकाला,",
            "वह भ्रमित मूर्खों की तरह रात-दिन रोता-झींखता नहीं फिरता—",
            "और, सामी कहते हैं, परम घड़ी आते ही निश्चिंत होकर सहज आनंद की सैर करता है!",
        ],
        "en": [
            "Whoever flipped through pages just to catch that single real letter,",
            "No longer cries day and night like lost, tangled folk—",
            "Arriving at the supreme hour, he strolls completely free, says Saami!",
        ],
        "poetic_hi": (
            "पन्नों बीच पढ़ा वही, एक अक्षर अनमोल,\n"
            "रात-दिन रोए न उलझकर, भ्रमित-मूढ़ की पोल;\n"
            "परम घड़ी आई सामी, निर्भय सैल अपार—\n"
            "किताबों के भार बिन, खुला अखंड द्वार!"
        ),
        "poetic_en": (
            "Flip past a hundred heavy books to catch one living letter,\n"
            "And stop wailing night and day as if more ink made better.\n"
            "Reaching the supreme bright hour, says Saami, calm and free—\n"
            "You take a quiet open stroll in sheer simplicity."
        ),
        "explanation_hi": "पोथियों के ढेर से एक ही जीता-जागता अक्षर पकड़ लेना सारे रोने-भटकने का अंत है।",
        "explanation_en": "Catching one living letter from all those pages ends restless crying in an easy stroll.",
    },
    {
        "uid": "saami_gurmukh_be_024",
        "sloka_num": 241,
        "orig_sloka_num": 24,
        "sub_section": "Gurmukh (Be)",
        "book_page": 185,
        "pdf_page": 405,
        "variants_note": "clean high-res scan on san_0570.pdf p.405",
        "lines_dev": [
            "ॿुधी सो बुदवानु, मुरली मन मोहन जी,",
            "मिटियो जंहिंजी मन मूं, सामी सभु अभिमानु,",
            "रहे पांहिंजे हाल में, सदाईं ग़लतानु,",
            "करे अम्रित पानु, माणे दर दरस जो।",
        ],
        "lines_roman": [
            "ɓudhī so budavānu, muralī mana mohana jī,",
            "miṭiyo jaṁhiṁjī mana mūṁ, sāmī sabhu abhimānu,",
            "rahe pāṁhiṁje hāla meṁ, sadāīṁ g̱alatānu,",
            "kare amrita pānu, māṇe dara darasa jo.",
        ],
        "hi": [
            "वह बुद्धिमान साधक मनमोहन की मधुर मुरली सुनकर धन्य हो जाता है,",
            "सामी कहते हैं, जिसके मन से सारा अभिमान हमेशा के लिए मिट चुका हो;",
            "वह सदा अपने सहज हाल में आनंद-विभोर होकर डूबा रहता है—",
            "और अमृतपान करता हुआ प्रियतम के द्वार के दर्शन भोगता रहता है!",
        ],
        "en": [
            "That wise seeker hears the sweet flute of Manmohan (Mind-Enchanter)—",
            "Every speck of pride wiped cleanly out of the heart, says Saami;",
            "Forever immersed deep inside his own calm state,",
            "Drinking nectar, he savors direct sight right at the doorway!",
        ],
        "poetic_hi": (
            "बुद्धिमान ने सुन ली, मुरली मनमोहन तान,\n"
            "मिट गया मन से सामी, सारा ही अभिमान;\n"
            "अपने हाल में मस्त रहे, ग़लतान सदा अपार—\n"
            "अमृत पिए और दर्शन ले, खुला प्रेम का द्वार!"
        ),
        "poetic_en": (
            "The wise ear catches the soft flute the Mind-Enchanter plays,\n"
            "Once every grain of pride drains off into the sunlit haze.\n"
            "Steeped completely inside home, says Saami, light and clear—\n"
            "He sips sweet nectar gazing straight upon the doorway near."
        ),
        "explanation_hi": "अभिमान मिटते ही भीतर मनमोहन की मुरली गूँजती है और हर साँस अमृत बन जाती है।",
        "explanation_en": "Once pride drops off, Manmohan's flute turns every moment into nectar at the door.",
    },
]
