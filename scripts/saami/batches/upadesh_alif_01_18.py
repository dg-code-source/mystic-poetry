#!/usr/bin/env python3
"""Batch 5.7p: Upadesh (Alif) #1-18 (san_0570.pdf pp.443-448, book pp.223-228).

Launches Chapter 14 (saami_ang_14_upadesh, id=14)! 18 crystal-clear slokas!
Highlights: one thread through Vedas, Puranas & Quran (#2), Love & Reason as
twin wings of the bird (#5, #10), Guru as fearless boatman (#7), stop wearing
fake masks to seek the Beloved (#14), and weeping blood before the Just Court
(#18).
"""
from __future__ import annotations

CHAPTER_ID = "upadesh"
CHAPTER_UID = "saami_ang_14_upadesh"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "उपदेश (अलिफ़/बे)",
    "id": 14,
    "title": "उपदेश प्रकरण: एक सूत्र वेद-क़ुरआन, इश्क़-अक़्ल के दो पंख एवं सत्य-साधना",
    "theme": "वेद-पुराण-क़ुरआन एकता, प्रेम और विवेक का संतुलन, गुरु-नाविक और निर्मल आचरण (भाग 1, अलिफ़ #1–18 प्रगति पर)",
    "theme_en": "One Thread in Vedas-Puranas-Quran, Twin Wings of Love & Reason, Guru as Boatman & Sincere Practice (Part 1, Alif #1–18 in progress)",
    "tags": ["उपदेश", "विवेक", "इश्क़", "अक़्ल", "एकता", "सद्गुरु", "part-1"],
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 223–228 (PDF pp. 443–448): Upadesh Alif #1–18",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (उपदेश अलिफ़ #1–18, प्रगति पर)\n"
        "1. **एक सूत्र और नूर-महल (#1–4)**: सद्गुरु का अद्भुत उपदेश नूर-महल में प्रवेश कराकर सब कलह मिटा देता है (#1); वेद, पुराण और क़ुरआन में एक ही सूत पिरोया है—आकाश की तरह सर्वत्र वही साक्षी चेतन है (#2)।\n"
        "2. **इश्क़ और अक़्ल के दो पंख (#5–12)**: प्रेम और विवेक पक्षी के दो समान पंख हैं जो अनंत आकाश में पहुँचाते हैं (#5, #10); अविद्या की गहरी नदी को बाहरी कर्मों के तिनके नहीं, सद्गुरु जैसा निडर मल्लाह पार लगाता है (#7)।\n"
        "3. **पाखंड-त्याग और न्याय-दरबार (#13–18)**: प्रियतम को देखने के लिए झूठे भेष व चालाक सराफ़ी छोड़ सरल-निष्काम भाव से सत्संग में जुड़ना आवश्यक है (#14), क्योंकि अंततः प्रभु के न्याय-दरबार में छल नहीं चलता (#18)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_upadesh_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Upadesh (Alif)",
        "book_page": 223,
        "pdf_page": 443,
        "variants_note": "opens Chapter 14 (Upadesh)! clean scan on san_0570.pdf p.443; footnote 1 glosses झगड़ो/अशांति",
        "lines_dev": [
            "अजाइब उपदेसु, सामी ॾिनो सतिगुरुअ,",
            "नूर महल निरबाण में, परचे कियो परवेसु,",
            "मिटियो कलहु क्लेसु, सभु घटि ॾिठा सुपिरीन।",
        ],
        "lines_roman": [
            "ajāiba upadesu, sāmī ɗino satigurua,",
            "nūra mahala nirabāṇa meṁ, parace kiyo paravesu,",
            "miṭiyo kalahu klesu, sabhu ghaṭi ɗiṭhā supirīna.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने बड़ा अद्भुत और विस्मयकारी उपदेश दिया,",
            "जिसने निर्वाण के नूर-महल में प्रत्यक्ष प्रवेश करवा दिया;",
            "सारा कलह और क्लेश मिट गया और हर घट में प्रियतम ही दिखाई दिया!",
        ],
        "en": [
            "The True Guru offered a wondrous teaching, says Saami,",
            "Opening a direct door straight into Nirvana's Palace of Light;",
            "Every quarrel and ache vanished—every heart revealed the Beloved!",
        ],
        "poetic_hi": (
            "अचरज दिया उपदेश वह, सतगुरु सामी जान,\n"
            "नूर-महल निरबाण में, पैठे सहज-सुजान;\n"
            "कलह-क्लेश सब मिट गए, घट-घट लखा सुपीर!"
        ),
        "poetic_en": (
            "A startling word the Guru spoke, straight home inside the ear,\n"
            "Opening Nirvana's glowing hall with not a padlock near.\n"
            "All friction melted into quiet—every chest showed the Friend."
        ),
        "explanation_hi": "सद्गुरु के एक अचूक उपदेश से भीतरी कलह समाप्त होकर हर प्राणी में प्रियतम के दर्शन होते हैं।",
        "explanation_en": "One piercing lesson from the Guru ushers you into light and shows the Beloved in all.",
    },
    {
        "uid": "saami_upadesh_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Upadesh (Alif)",
        "book_page": 223,
        "pdf_page": 443,
        "variants_note": "famous Vedas-Puranas-Quran one-thread sloka on san_0570.pdf p.443; clean scan w/ footnotes 2-4",
        "lines_dev": [
            "वेद पुरान क़ुरान को, सभिनी में हिकु सूतु,",
            "समुझे ॾिसु सामी चए, लाई मनु मज़बूतु,",
            "जिअं आकासु घटनि में, तिअं सभु में साखी पूतु,",
            "को आतम रत अवधूतु, समुझे हिन सुखन खे।",
        ],
        "lines_roman": [
            "veda purāṇa qurāna ko, sabhinī meṁ hiku sūtu,",
            "samujhe ɗisu sāmī cae, lāī manu mazabūtu,",
            "jiaṁ ākāsu ghaṭani meṁ, tiaṁ sabhu meṁ sākhī pūtu,",
            "ko ātama rata avadhūtu, samujhe hina sukhana khe.",
        ],
        "hi": [
            "वेद, पुराण और क़ुरआन — इन सभी धर्मग्रंथों में एक ही धागा पिरोया हुआ है,",
            "सामी कहते हैं, मन को मज़बूती से टिकाकर ज़रा समझपूर्वक तो देख;",
            "जैसे अलग-अलग घड़ों में एक ही आकाश समाया है, वैसे ही सबमें एक शुद्ध साक्षी चेतन है—",
            "कोई आत्म-रत अवधूत ही इस गहरे वचन का सच्चा मर्म समझ पाता है!",
        ],
        "en": [
            "Vedas, Puranas, and the Quran all share a single thread,",
            "Steady your mind and examine it yourself, says Saami;",
            "Just as one open sky fills every clay jar, one pure Witness fills all—",
            "Only a Self-steeped mystic catches the truth inside this line!",
        ],
        "poetic_hi": (
            "वेद-पुराण-क़ुरआन में, सब में इक ही सूत,\n"
            "सामी समझ लगाय मन, कर भीतर मज़बूत;\n"
            "ज्यों आकाश घट बीच है, त्यों साखी सब माहिं—\n"
            "आतम-रत अवधूत ही, समझे यह सुखनाहिं!"
        ),
        "poetic_en": (
            "Veda, Purana, and Quran stitch down one single seam;\n"
            "Steady the mind and look right through, says Saami, past the dream.\n"
            "As one wide sky fills every pot, one Witness fills us all—\n"
            "Only a soul steeped deep in Self answers this simple call."
        ),
        "explanation_hi": "सभी पवित्र ग्रंथ एक ही अद्वैत सूत्र में गुँथे हैं—जैसे अलग-अलग घड़ों के भीतर आकाश एक ही है।",
        "explanation_en": "Scriptures wear different bindings but weave one thread: a single sky inside every vessel.",
    },
    {
        "uid": "saami_upadesh_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Upadesh (Alif)",
        "book_page": 223,
        "pdf_page": 443,
        "variants_note": "clean scan on san_0570.pdf p.443; footnotes gloss आभास/परमात्मा",
        "lines_dev": [
            "अथे सभु आभासु, जगतु हे जगदीस जो,",
            "जिअं सूरजु चंदर में, सामी सदा परकासु,",
            "करे ॾिसु कलिपत री, नैननि मंझि निवासु,",
            "त चेतन चिदाकासु, हाज़िर ॾिसीन हथि ते।",
        ],
        "lines_roman": [
            "athe sabhu ābhāsu, jagatu he jagadīsa jo,",
            "jiaṁ sūraju caṁdara meṁ, sāmī sadā parakāsu,",
            "kare ɗisu kalipata rī, nainani maṁjhi nivāsu,",
            "ta cetana cidākāsu, hāzira ɗisīna hathi te.",
        ],
        "hi": [
            "यह पूरा जगत वास्तव में जगदीश का एक अस्थायी आभास मात्र है,",
            "सामी कहते हैं, जैसे चाँद में सूरज का उजाला सदा प्रतिबिंबित रहता है;",
            "ज़रा कल्पना छोड़कर अपनी आँखों के भीतर के निवास को देख—",
            "तो चेतन चिदाकाश तुझे हथेली पर रखे रत्न-सा प्रत्यक्ष दिखाई देगा!",
        ],
        "en": [
            "This whole cosmos is merely a shimmer of the World-Lord,",
            "Like the sun's own light shining forever on the moon, says Saami;",
            "Peel away fantasy and glance straight inside the seeing eye—",
            "Pure conscious sky sits visible right upon your palm!",
        ],
        "poetic_hi": (
            "जगत-आभास सब जान ले, उस जगदीश-प्रकाश,\n"
            "ज्यों सूरज का नूर है, चाँद बीच आवास;\n"
            "कल्पना छोड़ नैनन में लख, सामी सत्य-सुवास—\n"
            "हाज़िर दिखे हथेली पर, चेतन चिदाकाश!"
        ),
        "poetic_en": (
            "This bustling earth is just a gleam thrown from the Lord of All,\n"
            "The way the sun's own brilliance lets the moonlight gently fall.\n"
            "Drop make-believe and check the lamp parked right inside the eye—\n"
            "Bright on your palm sits conscious sky, says Saami, clear and nigh."
        ),
        "explanation_hi": "चंद्रमा में सूर्य-प्रकाश की भाँति यह जगत चेतन के आभास से चमकता है; कल्पना हटते ही सत्य प्रत्यक्ष दिखता है।",
        "explanation_en": "World reflects Awareness as moon reflects sun; drop fantasy and pure sky gleams on your hand.",
    },
    {
        "uid": "saami_upadesh_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Upadesh (Alif)",
        "book_page": 224,
        "pdf_page": 444,
        "variants_note": "clean scan on san_0570.pdf p.444; waking-from-dream analogy",
        "lines_dev": [
            "अविद्या रोगु असारु, गियान वराइ न लहे,",
            "जिअं जाॻणे बिना न ठले, सुपने जो वहवारु,",
            "समुझे ॾिसु सामी चए, तूं करे सुदु विचारु,",
            "अहो साधन सारु, संत ॾसींदा सिक सां।",
        ],
        "lines_roman": [
            "avidiyā rogu asāru, giyāna varāi n lahe,",
            "jiaṁ jāɠaṇe binā n ṭhale, supane jo vahavāru,",
            "samujhe ɗisu sāmī cae, tūṁ kare sudu vicāru,",
            "aho sādhana sāru, saṁta ɗasīṁdā sika sāṁ.",
        ],
        "hi": [
            "अविद्या का यह असार रोग सच्चे ज्ञान को अपनाए बिना दूर नहीं होता,",
            "जैसे नींद से जागे बिना सपने का कारोबार कभी समाप्त नहीं होता;",
            "सामी कहते हैं, तू शुद्ध विचार के साथ इस बात को भली-भाँति समझकर देख—",
            "संतजन बड़े प्रेम से यही सरल और सर्वोपरि उपाय समझाते हैं!",
        ],
        "en": [
            "The hollow sickness of ignorance never fades without wisdom,",
            "Just as dream-business refuses to stop until you actually wake up;",
            "Think it through with clean clarity and see yourself, says Saami—",
            "That is the core remedy saints share warmly out of love!",
        ],
        "poetic_hi": (
            "अविद्या रोग असार है, ज्ञान बिना न जाए,\n"
            "ज्यों जागे बिन सपने का, धंधा न थम पाए;\n"
            "शुद्ध विचार कर देख ले, सामी साँच-निबाह—\n"
            "संत यही साधन कहें, प्रेम-सहित मन चाह!"
        ),
        "poetic_en": (
            "Ignorance lingers like an ache until real insight breaks,\n"
            "Just as dream-ledgers keep their spin until the dreamer wakes.\n"
            "Apply clean thought and check the cure, says Saami, plain and mild—\n"
            "The loving remedy saints offer every wandering child."
        ),
        "explanation_hi": "स्वप्न जैसे जागने पर ही टूटता है, वैसे ही अविद्या का रोग कोरी बातों से नहीं, शुद्ध ज्ञान-विचार से जाता है।",
        "explanation_en": "Dreams stop only upon waking; pure discerning insight is the only cure for ignorance.",
    },
    {
        "uid": "saami_upadesh_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Upadesh (Alif)",
        "book_page": 224,
        "pdf_page": 444,
        "variants_note": "famous Love-and-Reason twin-wings sloka on san_0570.pdf p.444; clean scan",
        "lines_dev": [
            "इश्क़ु अक़लु आहिनि, बिई पर पखीअ जा,",
            "अनीत जे आकास में, गुरगम पहुंचाईनि,",
            "दरसनु सार सरूप जो, लिनु सां लखाईनि,",
            "ममत मिटाईनि, सामी सभु अंदर जी।",
        ],
        "lines_roman": [
            "iśqu aqalu āhini, biī para pakhīa jā,",
            "anīta je ākāsa meṁ, guragama pahuṁcāīni,",
            "darasanu sāra sarūpa jo, linu sāṁ lakhāīni,",
            "mamata miṭāīni, sāmī sabhu aṁdara jī.",
        ],
        "hi": [
            "प्रेम (इश्क़) और विवेक (अक़्ल) — ये दोनों ही पक्षी के दो समान पंख हैं,",
            "जो गुरुगम के सहारे साधक को अखंड सत्य के ऊँचे आकाश में पहुँचाते हैं;",
            "वे गहरी लगन के साथ उसे सार-स्वरूप का प्रत्यक्ष दर्शन करवा देते हैं—",
            "और, सामी कहते हैं, भीतर की सारी ममता और आसक्ति को मिटा डालते हैं!",
        ],
        "en": [
            "Love and Reason are the two matching wings of a single bird,",
            "Lifting the seeker under Guru-wisdom into the undivided sky;",
            "Through steady longing, they unveil the vision of pure Being—",
            "And wipe every shred of clinging right out of the heart, says Saami!",
        ],
        "poetic_hi": (
            "इश्क़ और अक़्ल हैं दोनों, पंछी के दो पंख,\n"
            "गुरगम अखंड गगन चढ़ाएँ, उड़ते सहज निशंक;\n"
            "लगन-सहित दरशन दिखाएँ, निज-सरूप-अधार—\n"
            "ममता सारी मिटा दें, सामी हृदय-मझार!"
        ),
        "poetic_en": (
            "Love and Reason form two wings upon one flying breast,\n"
            "Riding Guru-wisdom high into the boundless crest.\n"
            "Steady longing bares the view of what is truly real—\n"
            "Brushing clinging clean away, says Saami, light to feel."
        ),
        "explanation_hi": "भक्ति (इश्क़) और ज्ञान (अक़्ल) परस्पर विरोधी नहीं, बल्कि अखंड आकाश में उड़ने के दो पूरक पंख हैं।",
        "explanation_en": "Heart and intellect never fight on the mystic path; together they lift the soul like two wings.",
    },
    {
        "uid": "saami_upadesh_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Upadesh (Alif)",
        "book_page": 224,
        "pdf_page": 444,
        "variants_note": "clean scan on san_0570.pdf p.444; footnote 1 glosses बिआ/अन्य",
        "lines_dev": [
            "हिया छॾु हिरसु, कूड़ो माया मोह जो,",
            "ग़ली वेंदु गार में, अहो खियालु किरसु,",
            "सुतह सुदु सरूप खे, गुरगम जाॻी ॾिसु,",
            "जंहिंमें सारी विसु, उपजी निपजी लीन थी।",
        ],
        "lines_roman": [
            "hiyā chaɗu hirasu, kūṛo māyā moha jo,",
            "ġalī veṁdu gāra meṁ, aho khiyālu kirasu,",
            "sutaha sudu sarūpa khe, guragama jāɠī ɗisu,",
            "jaṁhiṁmeṁ sārī visu, upajī nipajī līna thī.",
        ],
        "hi": [
            "अरे! माया और मोह का यह झूठा लालच और हवस छोड़ दे,",
            "वरना यह ओछा ख़्याल तुझे संसार के कीचड़ में घसीट ले जाएगा;",
            "गुरुगम से जागकर अपने स्वयं-सिद्ध शुद्ध स्वरूप को देख—",
            "जिसमें यह पूरा विश्व पैदा होता, पलता और फिर लीन हो जाता है!",
        ],
        "en": [
            "Drop this hollow craving tied to maya and clinging!",
            "That petty chasing will drag you straight into the mud;",
            "Wake up through Guru-wisdom and behold your own clean Being—",
            "Inside which this whole cosmos sprouts, grows, and folds away!",
        ],
        "poetic_hi": (
            "छोड़ हवस यह झूठी, माया-मोह की डोर,\n"
            "कीचड़ बीच गिराएगी, मन की ओछी भोर;\n"
            "गुरगम जाग सरूप लख, शुद्ध स्वतः उजास—\n"
            "जिसमें उपजे-निपजे विश्व, लीन होय निज-पास!"
        ),
        "poetic_en": (
            "Let go that shiny appetite tied fast to worldly mud,\n"
            "Before small chasing pulls you down beneath the murky flood.\n"
            "Wake up in Guru-light and see your spotless native ground—\n"
            "Where worlds burst out, endure awhile, and melt back home unbound."
        ),
        "explanation_hi": "मायावी लोभ कीचड़ में फँसाता है; गुरुगम से शुद्ध स्वरूप को पहचानते ही सारा विश्व उसमें लीन दिखता है।",
        "explanation_en": "Greed sinks the mind into mud; awakening shows the whole universe rising and folding in Being.",
    },
    {
        "uid": "saami_upadesh_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Upadesh (Alif)",
        "book_page": 225,
        "pdf_page": 445,
        "variants_note": "clean scan on san_0570.pdf p.445; footnotes gloss अथाह/चप्पू",
        "lines_dev": [
            "अविदिया जो दरियाहु, कख करम लंघाईनि कीनकी,",
            "तार वहे लख तार सां, अथ हूंदो असगाहु,",
            "सामी बेड़ी सच जी, चपू करे विसाहु,",
            "त सतिगुरु मरदु मलाहु, पारि लंघाए पल में।",
        ],
        "lines_roman": [
            "avidiyā jo dariyāhu, kakha karama laṁghāīni kīnakī,",
            "tāra vahe lakha tāra sāṁ, atha hūṁdo asagāhu,",
            "sāmī beṛī saca jī, capū kare visāhu,",
            "ta satiguru maradu malāhu, pāri laṁghāe pala meṁ.",
        ],
        "hi": [
            "अविद्या का यह दरिया बड़ा विशाल है—तिनके जैसे कोरे कर्म इसे पार नहीं करा सकते,",
            "इसकी धार लाखों प्रचंड लहरों से भरी और बिल्कुल अथाह है;",
            "सामी कहते हैं, सच्चाई की नाव और विश्वास का चप्पू बना ले—",
            "तो सद्गुरु जैसा निडर मल्लाह तुझे एक ही पल में पार उतार देगा!",
        ],
        "en": [
            "Ignorance's river runs wide—straw-thin rituals never carry you across;",
            "Its furious current rushes deep, fathomless, and untamed;",
            "Build truth as your hull and trust as your sturdy oar, says Saami—",
            "And the fearless Guru-boatman ferries you over in one breath!",
        ],
        "poetic_hi": (
            "अविद्या दरिया गहरा, करम-तिनके न पार,\n"
            "लाख लहर संग बह रही, अति अथाह यह धार;\n"
            "सत्य-बेड़ी विश्वास-चप्पू, सामी रख सँभाल—\n"
            "सतगुरु मरद मल्लाह बन, पार करें तत्काल!"
        ),
        "poetic_en": (
            "Straw-thin rituals never cross dark ignorance's tide,\n"
            "A roaring, bottomless current sweeping far and wide.\n"
            "Carve your boat from truth and trust for oar, says Saami, clear—\n"
            "The Guru-captain shoots you past in half a blink right here."
        ),
        "explanation_hi": "अविद्या का भवसागर बाहरी कर्मकांड से नहीं, सत्य-विश्वास की नाव और सद्गुरु-नाविक से पल में पार होता है।",
        "explanation_en": "Empty rituals snap in deep current; truth, trust, and a brave Guru-pilot land you across instantly.",
    },
    {
        "uid": "saami_upadesh_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Upadesh (Alif)",
        "book_page": 225,
        "pdf_page": 445,
        "variants_note": "clean high-res scan on san_0570.pdf p.445",
        "lines_dev": [
            "लखो लहिर वहे, अथे अविद्या सिंधु जो,",
            "पुठी ॾेई पाण खे, सामी सूरु न सह,",
            "पुछु तनिनि कों प्रेम सां, पारि लंघण जो भउ,",
            "अथ ते पहर अलहु, रहे जिनि जी रूह में।",
        ],
        "lines_roman": [
            "lakho lahira vahe, athe avidiyā siṁdhu jo,",
            "puṭhī ɗeī pāṇa khe, sāmī sūru n saha,",
            "puchu tanini koṁ prema sāṁ, pāri laṁghaṇa jo bhau,",
            "atha te pahara alahu, rahe jini jī rūha meṁ.",
        ],
        "hi": [
            "अविद्या के इस सागर में लाखों भयानक लहरें लगातार उठती-बहती हैं,",
            "सामी कहते हैं, अपने-आप से पीठ फेरकर अब व्यर्थ के दुख मत सह;",
            "जाकर प्रेमपूर्वक उन संतों से पार उतरने का भेद पूछ ले—",
            "जिनकी आत्मा में आठों पहर स्वयं अल्लाह (प्रभु) का निवास रहता है!",
        ],
        "en": [
            "A hundred thousand billows surge across ignorance's sea;",
            "Stop turning your back on yourself to swallow needless pain, says Saami;",
            "Go ask lovingly of those who know the way to cross—",
            "The ones inside whose spirit God abides every watch of day!",
        ],
        "poetic_hi": (
            "अविद्या सिंधु में बह रही, लाख लहर घनघोर,\n"
            "पीठ न दे निज-आप खे, सामी सह म झकोर;\n"
            "पूछ प्रेम से पार-भेद, जिन में रब-निवास—\n"
            "आठों पहर अलह बसे, उनकी रूह के पास!"
        ),
        "poetic_en": (
            "A lakh of crashing breakers roll down ignorance's shore;\n"
            "Don't turn your back upon yourself and swallow sorrow more.\n"
            "Ask lovingly how crossed-over travelers steer the bay—\n"
            "The ones whose souls house God Himself through every watch of day."
        ),
        "explanation_hi": "अविद्या के कष्टों का उत्तर आत्म-विमुख होने में नहीं, बल्कि ईश्वर-मय संतों के सत्संग में मिलता है।",
        "explanation_en": "Stop fleeing yourself; consult saints whose spirits stay lit with God round the clock.",
    },
    {
        "uid": "saami_upadesh_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Upadesh (Alif)",
        "book_page": 225,
        "pdf_page": 445,
        "variants_note": "clean high-res scan on san_0570.pdf p.445",
        "lines_dev": [
            "अविद्या जलु अपारु, करमु कटाए कीनकी,",
            "मनी पांहिंजो पाल्हमी, तो बुडे सभु संसारु,",
            "समुझे लहु सामी चए, तोनि साखी सिरजणहारु,",
            "माणुक जनमु अवतारु, मोटी ईंदु कीनकी।",
        ],
        "lines_roman": [
            "avidiyā jalu apāru, karamu kaṭāe kīnakī,",
            "manī pāṁhiṁjo pālahamī, to buḍe sabhu saṁsāru,",
            "samujhe lahu sāmī cae, toni sākhī sirajaṇahāru,",
            "māṇuka janamu avatāru, moṭī īṁdu kīnakī.",
        ],
        "hi": [
            "अविद्या का जल असीम है और बाहरी कर्म इसे कभी काट नहीं सकते,",
            "मैं-मैं की ज़िद और अहं में फँसकर सारा संसार डूबता जा रहा है;",
            "सामी कहते हैं, समझकर उस साक्षी सृजनहार को पहचान ले—",
            "क्योंकि यह अमूल्य मनुष्य-जन्म बार-बार लौटकर नहीं आने वाला!",
        ],
        "en": [
            "Ignorance's water runs endless—surface deeds won't trim it back;",
            "Caught inside stubborn 'mine and me,' the whole crowd sinks;",
            "Wake up and know the Witness-Maker right now, says Saami—",
            "This rare human birth will never come circling back again!",
        ],
        "poetic_hi": (
            "अविद्या-जल अपार है, करम न काटे पाय,\n"
            "'मैं-मैं' हठ में पड़ जगत, सारा डूबा जाय;\n"
            "सामी समझ सृजनहार खे, साखी ले पहचान—\n"
            "माणुक जन्म अमोल है, लौट न आवे आन!"
        ),
        "poetic_en": (
            "Wide lies ignorance's sea—mere busywork won't part it;\n"
            "Clinging to stubborn 'me and mine,' whole towns dive right to start it.\n"
            "Know the Witness-Maker clearly while the lamp stays bright—\n"
            "This human birth won't knock again once faded out of sight."
        ),
        "explanation_hi": "मनुष्य जन्म अमूल्य और दुर्लभ है; अहंकार छोड़कर साक्षी स्रष्टा की पहचान कर लेना ही जीवन की सार्थकता है।",
        "explanation_en": "Do not gamble this one rare human life on ego; awaken to the Witness-Creator now.",
    },
    {
        "uid": "saami_upadesh_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Upadesh (Alif)",
        "book_page": 226,
        "pdf_page": 446,
        "variants_note": "clean scan on san_0570.pdf p.446; echoes #5 on Love & Reason",
        "lines_dev": [
            "इश्क़ु ऐं अक़लु, बिई साधन सम जा,",
            "साधी लहु सामी चए, आतम पदु अमलु,",
            "नाहक़ु रोह म रुलु, मूरख मन जे भाउ तूं।",
        ],
        "lines_roman": [
            "iśqu aiṁ aqalu, biī sādhana sama jā,",
            "sādhī lahu sāmī cae, ātama padu amalu,",
            "nāhaqu roha ma rulu, mūrakha mana je bhāu tūṁ.",
        ],
        "hi": [
            "प्रेम (इश्क़) और विवेक (अक़्ल) — ये दोनों ही समान स्तर के सच्चे साधन हैं,",
            "सामी कहते हैं, इन्हें साधकर तू उस अमल आत्म-पद को प्राप्त कर ले;",
            "अरे मूर्ख! अपने मन की तरंगों में फँसकर व्यर्थ ही भटकना बंद कर!",
        ],
        "en": [
            "Love and Reason stand as twin equal means upon the path;",
            "Master them both and claim the spotless station of the Self, says Saami;",
            "Stop wandering lost for nothing inside the foolish mind's whims!",
        ],
        "poetic_hi": (
            "इश्क़ और अक़्ल हैं दोनों, इक-से साधन जान,\n"
            "साध उसे सामी कहे, पा आतम-पद मान;\n"
            "नाहक राह न रुल कभी, मूरख मन की चाल!"
        ),
        "poetic_en": (
            "Love and clear intelligence weigh equal as two tools;\n"
            "Master both to claim pure Self, says Saami—leave the fools\n"
            "Who roam astray through desert sands obeying shifting moods."
        ),
        "explanation_hi": "प्रेम और तर्क का संतुलन ही आत्म-साक्षात्कार का सीधा मार्ग है; केवल मनमानी से भटकाव होता है।",
        "explanation_en": "Keep heart and reason evenly paired; whimsical thinking only strands you in the wilderness.",
    },
    {
        "uid": "saami_upadesh_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Upadesh (Alif)",
        "book_page": 226,
        "pdf_page": 446,
        "variants_note": "clean scan on san_0570.pdf p.446; footnotes note variant readings",
        "lines_dev": [
            "आहे सदेही आहे, नाहि कॾहीं न चवान,",
            "ऐनु पसी थी ऐन खे, पसु झती मुंहं पाए,",
            "मूरत महबूबन जी, लनू लनू मंझि लकाए,",
            "त सामी कल संदाए, सघे करेई सुपिरियान।",
        ],
        "lines_roman": [
            "āhe sadehī āhe, nāhi kaɗhīṁ n cavāna,",
            "ainu pasī thī aina khe, pasu jhatī muṁha pāe,",
            "mūrata mahabūbani jī, lanū lanū maṁjhi lakāe,",
            "ta sāmī kala saṁdāe, saghe kareī supiriyāna.",
        ],
        "hi": [
            "वह परमात्मा सदा मौजूद ही है — मैं कभी यह न कहूँ कि वह नहीं है,",
            "उस साक्षात तत्व को प्रत्यक्ष देखते हुए भीतर की ओर झुककर झाँक देख;",
            "प्रियतम की मूरत तेरे एक-एक रोम के भीतर छिपी हुई है—",
            "सामी कहते हैं, तभी तुझे प्रियतम की कला और पूरा परिचय हो सकेगा!",
        ],
        "en": [
            "He is forever present—never let me mutter that He is absent!",
            "Peep straight inside and see the Real directly as the Real;",
            "The Beloved's portrait hides woven through every single hair—",
            "Then you can truly catch His secret art, says Saami!",
        ],
        "poetic_hi": (
            "सदैव हाज़िर है वही, 'नाहिं' कभी न बोल,\n"
            "ऐन देख ऐन में, भीतर झाँकी खोल;\n"
            "मूरत महबूब की बसी, रोम-रोम के माहिं—\n"
            "सामी तब कल संदी, पीतम लखे निजाहिं!"
        ),
        "poetic_en": (
            "He stays right here continuously—never call Him gone;\n"
            "Lean inside to see the Real where Real has always shone.\n"
            "The Lover's portrait hides tucked through every living pore—\n"
            "Catch that quiet craft, says Saami, home forevermore."
        ),
        "explanation_hi": "ईश्वर कहीं अनुपस्थित नहीं; वह प्रत्येक रोम में विद्यमान है—अभाव-दृष्टि छोड़ भीतर झाँकने की देरी है।",
        "explanation_en": "Never doubt Presence; peek inside your own pores where the Beloved's likeness waits.",
    },
    {
        "uid": "saami_upadesh_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Upadesh (Alif)",
        "book_page": 226,
        "pdf_page": 446,
        "variants_note": "clean high-res scan on san_0570.pdf p.446",
        "lines_dev": [
            "कूड़ा करम न करि, मूरख मन जे भाउ तूं,",
            "अथे अविद्या सिंधु जी, डाढी लोभ लहरि,",
            "वचनु सापुरसनि जो, जाॻी हिरदे धरि,",
            "त हाज़िरु ॾिसीन हरि, सामी चए सभु में।",
        ],
        "lines_roman": [
            "kūṛā karama n kari, mūrakha mana je bhāu tūṁ,",
            "athe avidiyā siṁdhu jī, ḍāḍhī lobha lahari,",
            "vacanu sāpurasani jo, jāɠī hirade dhari,",
            "ta hāziru ɗisīna hari, sāmī cae sabhu meṁ.",
        ],
        "hi": [
            "अरे मूर्ख! अपने मन की उमंगों में पड़कर झूठे और पाखंडी कर्म मत कर,",
            "अविद्या के इस सागर में लोभ की लहर बड़ी प्रबल और ख़तरनाक है;",
            "जागकर सत्पुरुषों का सच्चा वचन अपने हृदय में धारण कर ले—",
            "तो, सामी कहते हैं, तुझे हर एक प्राणी में हरि साक्षात उपस्थित दिखाई देंगे!",
        ],
        "en": [
            "Stop staging hollow deeds to please a foolish mind!",
            "Greed whips up fierce, treacherous waves on ignorance's sea;",
            "Wake up and hold true sages' counsel firm inside the heart—",
            "And you will see Hari standing visibly in everyone, says Saami!",
        ],
        "poetic_hi": (
            "कूड़े करम न कर कभी, मूरख मन की चाह,\n"
            "लोभ-लहर अति कठिन है, अविद्या-सिंधु प्रवाह;\n"
            "सत्पुरुषों के वचन को, जाग हृदय धर लेय—\n"
            "सामी हाज़िर दिखे हरि, सकल घटों में गेय!"
        ),
        "poetic_en": (
            "Quit piling fake routines just to humor restless whim;\n"
            "Greed's tall breakers pound the shore where ignorant waters brim.\n"
            "Wake up and tuck the sages' word straight in your waiting chest—\n"
            "And Hari gleams out visibly, says Saami, every guest."
        ),
        "explanation_hi": "लोभ से प्रेरित झूठे कर्म छोड़कर सत्पुरुषों की वाणी हृदय में धारण करने से सर्वत्र हरि दिखते हैं।",
        "explanation_en": "Refuse greedy performances; take sage counsel to heart and Hari gleams in every face.",
    },
    {
        "uid": "saami_upadesh_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Upadesh (Alif)",
        "book_page": 227,
        "pdf_page": 447,
        "variants_note": "clean scan on san_0570.pdf p.447; strong warning against wasting human life",
        "lines_dev": [
            "मूरख कोह फसीन, तूं भुली माया मोह में,",
            "बाणीअ चई ॿुधु तुंहिंजी, वदे कंहिं कसी,",
            "जाॻी ॾिसु तंहिं ॾीए खे, जो विदिमानु वसे,",
            "मतां काल्ह ॾसे, पियो कंहिं को परे।",
        ],
        "lines_roman": [
            "mūrakha koha phasīna, tūṁ bhulī māyā moha meṁ,",
            "bāṇīa caī ɓudhu tuṁhiṁjī, vade kaṁhiṁ kasī,",
            "jāɠī ɗisu taṁhiṁ ɗīe khe, jo vidimānu vase,",
            "matāṁ kālha ɗase, piyo kaṁhiṁ ko pare.",
        ],
        "hi": [
            "अरे मूर्ख! तू माया और मोह में भूलकर व्यर्थ क्यों फँसा जा रहा है?",
            "तेरे भले की यह वाणी सुन ले, कोई बड़ा साधक ही इसे कसौटी पर कसता है;",
            "जागकर उस भीतर जलते दीपक को देख जो सदा विद्यमान रहता है—",
            "ऐसा न हो कि कल कोई देखे तो कहे वह तो कहीं दूर छूट गया!",
        ],
        "en": [
            "Fool, why stay tangled up forgetting yourself in maya's web?",
            "Hear this plain advice—only a brave soul tests it straight;",
            "Wake up and behold that living lamp forever glowing inside—",
            "Lest tomorrow finds you cast aside far from home!",
        ],
        "poetic_hi": (
            "मूरख क्यों फँसता रहा, माया-मोह भुलाय,\n"
            "वाणी सुन परख ज़रा, बड़ा वही अपनाय;\n"
            "जाग देख उस दीये को, जो सदा ही पास—\n"
            "कल को कोई न कह उठे, दूर पड़ा निराश!"
        ),
        "poetic_en": (
            "Why stay snared inside illusion's web, distracted and asleep?\n"
            "Listen sharp—the noble heart puts this clean test deep.\n"
            "Wake up and greet the inner lamp burning steady right inside,\n"
            "Before tomorrow finds your chance drifted far and wide."
        ),
        "explanation_hi": "समय रहते भीतर के अविनाशी दीपक को पहचान लेना चाहिए, वरना अवसर हाथ से फिसल जाता है।",
        "explanation_en": "Spot the living lamp inside today before carelessness turns opportunity into regret.",
    },
    {
        "uid": "saami_upadesh_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Upadesh (Alif)",
        "book_page": 227,
        "pdf_page": 447,
        "variants_note": "clean scan on san_0570.pdf p.447; warns against fake religious disguise & cleverness",
        "lines_dev": [
            "कूड़ा भेख म पा, पसण कारण पिरीअ जे,",
            "अखियूं पाक सराफ़ थी, तूं हुनरु कीम हला,",
            "मिली साध संगति सां, सामी चाह चका,",
            "अची भोलो भाउ, त सहजे मिलनी सुपिरियान।",
        ],
        "lines_roman": [
            "kūṛā bhekha ma pā, pasaṇa kāraṇa pirīa je,",
            "akhiyūṁ pāka sarāfa thī, tūṁ hunaru kīma halā,",
            "milī sādha saṁgati sāṁ, sāmī cāha cakā,",
            "acī bholo bhāu, ta sahaje milanī supiriyāna.",
        ],
        "hi": [
            "प्रियतम का दर्शन पाने के लिए तू झूठे धार्मिक भेष मत धारण कर,",
            "अपनी आँखों को पाक सराफ़ की तरह शुद्ध रख, चालाकी के हुनर मत चला;",
            "सामी कहते हैं, साधु-संगत में मिलकर प्रेम की प्यास जगा—",
            "और निष्कपट भोले भाव से आ, तभी प्रियतम सहज ही मिल जाएँगे!",
        ],
        "en": [
            "Do not dress up in fake costumes hoping to spot the Beloved;",
            "Keep your eyes clean like an honest jeweler—skip clever tricks;",
            "Join good company and taste pure longing, says Saami—",
            "Come with childlike innocence and the Beloved meets you easily!",
        ],
        "poetic_hi": (
            "कूड़े भेख न धार तू, पीतम-दरस के काज,\n"
            "पाक सराफ़ आँख रख, छोड़ हुनर की लाज;\n"
            "साधु-संग मिल सामी कहे, प्यास-स्वाद ले जान—\n"
            "भोला भाव लगावते, सहज मिलें भगवान!"
        ),
        "poetic_en": (
            "Skip fake robes and painted marks to hunt the Beloved's door;\n"
            "Keep clean eyes like an honest jeweler—leave slick tricks on the floor.\n"
            "Sit among true saints to sip warm longing's honest cup—\n"
            "Come simple-hearted and the Friend rises easily up."
        ),
        "explanation_hi": "दिखावा और चालाकी नहीं, निष्कपट सरल भाव और सत्संग ही प्रियतम से सहज मिलन कराते हैं।",
        "explanation_en": "Drop costumes and cunning; simple honesty in good company meets the Beloved effortlessly.",
    },
    {
        "uid": "saami_upadesh_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Upadesh (Alif)",
        "book_page": 227,
        "pdf_page": 447,
        "variants_note": "clean scan on san_0570.pdf p.447; footnotes gloss हाज़िर/प्यार",
        "lines_dev": [
            "कूड़ो मोहु म करि, मतां लहरि मंझि लुरही वञीन,",
            "नाना खियाल फना करे, हिकु खियालु ख़सम जो धरि,",
            "बिना भजन हरि, अथे बिआ सभु बंधन जीअ जा।",
        ],
        "lines_roman": [
            "kūṛo mohu ma kari, matāṁ lahara maṁjhi lurahī vañīna,",
            "nānā khiyāla phanā kare, hiku khiyālu ḵẖasama jo dhari,",
            "binā bhajana hari, athe biā sabhu baṁdhana jīa jā.",
        ],
        "hi": [
            "झूठे मोह-ममता के बंधन मत बाँध, कहीं भव-लहर में बह न जाए,",
            "सारे इधर-उधर के विचार मिटाकर केवल एक स्वामी का ध्यान धारण कर;",
            "हरि-भजन के सिवाय बाक़ी सब कुछ जीव के लिए केवल बेड़ियाँ हैं!",
        ],
        "en": [
            "Avoid fake attachments lest the current sweep you downstream;",
            "Melt countless stray thoughts down and hold one thought of the Lord;",
            "Without remembering Hari, everything else is just chains for the soul!",
        ],
        "poetic_hi": (
            "झूठा मोह न पाल रे, लहर बहा न ले जाय,\n"
            "नाना ख़्याल मिटाकर, एक ख़सम ध्यान लगाय;\n"
            "हरि-भजन बिन सब कुछ, केवल बंधन-फाँस!"
        ),
        "poetic_en": (
            "Don't court false ties before the rushing current sweeps you free;\n"
            "Let scattered thoughts dissolve into one steady Lord-decree.\n"
            "Without Hari's remembrance, every extra tie turns chain."
        ),
        "explanation_hi": "अनेक विचारों को समेटकर एक ईश्वर-स्मरण में लगाना ही बंधन से छूटने का एकमात्र उपाय है।",
        "explanation_en": "Trading scattered cravings for one steady remembrance snaps every extra chain.",
    },
    {
        "uid": "saami_upadesh_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Upadesh (Alif)",
        "book_page": 228,
        "pdf_page": 448,
        "variants_note": "clean scan on san_0570.pdf p.448; footnote 1 glosses दुख/अज्ञान",
        "lines_dev": [
            "कूड़ा लेखा म लिखु, मूरख मन जे भाउ तूं,",
            "अविद्या जे आज़ार जो, अथे लिखण लिखु,",
            "जाॻी कॾु अंदर मूं, सभु विचारी विखु,",
            "थी गुरुअ जो सिखु, त सीतलु थिएं सामी चए।",
        ],
        "lines_roman": [
            "kūṛā lekhā ma likhu, mūrakha mana je bhāu tūṁ,",
            "avidiyā je āzāra jo, athe likhaṇa likhu,",
            "jāɠī kaɗu aṁdara mūṁ, sabhu vicārī vikhu,",
            "thī gurua jo sikhu, ta sītalu thieṁ sāmī cae.",
        ],
        "hi": [
            "अरे मूर्ख! मन के झूठे हिसाब-किताब अब लिखना बंद कर,",
            "क्योंकि वह तो मानो अविद्या के रोग को ही पक्का लिखना है;",
            "जागकर विवेक के साथ अंदर से सारा ज़हर निकाल फेंक—",
            "और सद्गुरु का सच्चा शिष्य बन जा, तभी तू शीतल-शांत होगा, सामी कहते हैं!",
        ],
        "en": [
            "Quit keeping fake ledgers just to humor a foolish mind;",
            "Writing them only records the sickness of ignorance deeper;",
            "Wake up, think clearly, and purge every poison from within—",
            "Become a true student of the Guru and grow cool and calm, says Saami!",
        ],
        "poetic_hi": (
            "झूठे लेखे मत लिखो, मूरख मन के छंद,\n"
            "अविद्या रोग बढ़ाने का, यह उलटा अनुबंध;\n"
            "विवेक जाग विष काढ़ दे, अंतर से तत्काल—\n"
            "गुरु-शिष्य बन शीतल हो, सामी सहज-निहाल!"
        ),
        "poetic_en": (
            "Toss out those phony ledgers kept for restless ego's score—\n"
            "Each entry only scribes ignorance deeper to the core.\n"
            "Wake up and flush the poison out with calm discerning wit;\n"
            "Turn Guru-student, cool and clear, says Saami, glad to sit."
        ),
        "explanation_hi": "व्यर्थ के लाभ-हानि के विचार अविद्या बढ़ाते हैं; गुरु-शिष्य बनकर विष निकालने पर ही मन शीतल होता है।",
        "explanation_en": "Ego's bookkeeping poisons the mind; discipleship flushes it out for true coolness.",
    },
    {
        "uid": "saami_upadesh_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Upadesh (Alif)",
        "book_page": 228,
        "pdf_page": 448,
        "variants_note": "clean scan on san_0570.pdf p.448; warns against arrogant dispute with genuine mystics",
        "lines_dev": [
            "करि न कोह किनी, दावो दरदवंदनि सां,",
            "जिनिखे लख अलख जी, पूरण पुरख ॾिनी,",
            "चढ़ी वेना चउडोल में, चका सभु चिनी,",
            "तनिनि कों भीख बनी, सामी चए रतु सार जी।",
        ],
        "lines_roman": [
            "kari n koha kinī, dāvo daradavaṁdani sāṁ,",
            "jinikhe lakha alakha jī, pūraṇa purakha ɗinī,",
            "caṛhī venā cauḍola meṁ, cakā sabhu cinī,",
            "tanini koṁ bhīkha banī, sāmī cae ratu sāra jī.",
        ],
        "hi": [
            "हृदय में प्रेम-दर्द रखने वाले सच्चे संतों से कभी अहंकारपूर्ण दावा या विवाद मत कर,",
            "जिन्हें पूर्ण पुरुष ने स्वयं अलख की सच्ची पहचान दे दी है;",
            "वे तो सब व्यर्थ चक्कर चुन-काटकर ज्ञान की पालकी पर चढ़ चुके हैं—",
            "सामी कहते हैं, उनसे केवल सार-सत्य की भीख माँगना ही कल्याणकारी है!",
        ],
        "en": [
            "Never stage proud arguments against tender-hearted mystics,",
            "To whom the Complete One directly unveiled the Imperceptible;",
            "Sorting through every snag, they already climbed freedom's palanquin—",
            "Beg humbly from them for the red essence of Truth, says Saami!",
        ],
        "poetic_hi": (
            "दरदवंद संतों से कभी, रख न दावा-क्रोध,\n"
            "पूरण पुरख जिन्हें दिया, अलख-सत्य का बोध;\n"
            "सब चक्कर चुन पालकी, चढ़े गगन के पार—\n"
            "उनसे भीख माँग सामी, प्रेम-रत्त की सार!"
        ),
        "poetic_en": (
            "Never trade proud verdicts against lovers steeped in grace,\n"
            "Whom the Complete One blessed to glimpse the Unseen face-to-face.\n"
            "They cleared the snags and rode right up in freedom's royal chair—\n"
            "Hold out your bowl and beg from them the crimson essence there."
        ),
        "explanation_hi": "सच्चे अनुभवी संतों से तर्क-वितर्क नहीं, बल्कि विनम्र होकर सत्य-सार की याचना करनी चाहिए।",
        "explanation_en": "Skip proud debate with realized souls; ask humbly for a scrap of their living truth.",
    },
    {
        "uid": "saami_upadesh_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Upadesh (Alif)",
        "book_page": 228,
        "pdf_page": 448,
        "variants_note": "clean scan on san_0570.pdf p.448; tears-of-blood accountability motif",
        "lines_dev": [
            "कोह करें वलु छलु, तूं मूरख मन जे भाउ तूं,",
            "दोसाणी दरबार में, थींदु सभु अदलु,",
            "रुंदनि रतु अखिन मूं, पातो पांहिंजो फलु,",
            "सामी समुझे हलु, ॾिखिआ वनी गुर जी।",
        ],
        "lines_roman": [
            "koha kareṁ valu chalu, tūṁ mūrakha mana je bhāu tūṁ,",
            "dosāṇī darabāra meṁ, thīṁdu sabhu adalu,",
            "ruṁdani ratu akhina mūṁ, pāto pāṁhiṁjo phalu,",
            "sāmī samujhe halu, ɗikhiā vanī gura jī.",
        ],
        "hi": [
            "अरे मूर्ख! अपने मन की उमंगों में पड़कर क्यों टेढ़ापन और छल करता है?",
            "उस स्वामी के सच्चे दरबार में एक दिन पूर्ण न्याय होकर रहेगा;",
            "वहाँ अपने कर्मों का फल पाते हुए लोग आँखों से ख़ून के आँसू रोते हैं—",
            "सामी कहते हैं, समझदारी से चल और सद्गुरु की दीक्षा को जीवन में बसा ले!",
        ],
        "en": [
            "Fool, why keep weaving crooked tricks to please your mind?",
            "Inside the Beloved's court, full exact justice will be served;",
            "Reaping their own harvest, deceivers weep tears of blood—",
            "Walk wisely and carry the Guru's teaching close, says Saami!",
        ],
        "poetic_hi": (
            "क्यों करता वल-छल सदा, मूरख मन की चाल,\n"
            "साहिब के दरबार में, अदल होय तत्काल;\n"
            "रक्त-आँसू रोएँ नयन, पाकर अपना काम—\n"
            "सामी समझ चल गुरु-दीक्षा, धर हृदय अभिराम!"
        ),
        "poetic_en": (
            "Why practice crooked turns just to amuse a stubborn whim?\n"
            "Inside the Beloved's court, true justice cuts down trim.\n"
            "Deceivers reap their own reward and cry straight tears of red—\n"
            "Walk wisely with the Guru's vow, says Saami, clear ahead."
        ),
        "explanation_hi": "छल-कपट का अंत न्याय-दरबार में पछतावा है; सच्ची समझदारी गुरु-दीक्षा के अनुसार सरल आचरण में है।",
        "explanation_en": "Deception ends in tears before honest justice; live cleanly under the Guru's teaching.",
    },
]
