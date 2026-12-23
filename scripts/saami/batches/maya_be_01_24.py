#!/usr/bin/env python3
"""Batch 5.1b: Maya (Be) #1-24 (san_0570.pdf pp.28-35, book pp.13-20).

Chapter sloka_num: 37..60 (orig_sloka_num: 1..24 under sub_section 'Maya (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
All Hindi/English translations, poetic stanzas, and explanations are freshly authored.
"""
from __future__ import annotations

CHAPTER_ID = "maya"
CHAPTER_UID = "saami_ang_01_maya"

CHAPTER_META_OVERRIDE = {
    "title": "माया प्रकरण 1: अण हूंदी बाज़ी, तुंहिंजी करे सिधि थी",
    "theme": "माया, भ्रम और अद्वैत बोध (भाग 1, अलिफ़ 1–36 व बे 1–24)",
    "theme_en": "Maya, Illusion and Non-Dual Awakening (Part 1, Alif 1–36 & Be 1–24)",
    "source_ref": "san_0570 Part 1, book pp. 1–20 (PDF pp. 16–35), Maya (Alif #1–36, Be #1–24)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (माया अलिफ़ 1–36 व बे 1–24)\n"
        "1. **अण हूंदी बाज़ी और अद्वैत दृष्टांत (अलिफ़ 1–15)**: ग्रंथ का आरंभ अविद्यमान जगत की कल्पना-जनित सत्ता से होता है—रस्सी-सर्प, सीप-चाँदी, मृगतृष्णा और करघे के रूपकों से सामी दिखाते हैं कि जीव स्वयं पर पर्दा डालकर दुख पाता है।\n"
        "2. **माया का सर्वव्यापी जाल (अलिफ़ 16–36)**: कोई आयु या तपस्वी इस छल-जाल से अछूता नहीं; केवल निष्काम संत और सतगुरु के शरणार्थी अवाच पद और अखंड ज्योति तक पहुँचते हैं।\n"
        "3. **मित्र व माता के छद्म रूप (बे 1–24)**: 'माया (बे)' के आरंभिक 24 श्लोकों में सामी माया को प्रियतम की शक्ति, भँवर-सागर, चौदह लोक चबाने वाली, मित्र और माता का रूप धरकर लूटने वाली बताते हैं—जिसे केवल गुरु-ज्ञान, जल-बुदबुदे का बोध और 'घर में घर' का दर्शन ही परास्त कर सकता है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_maya_be_001",
        "sloka_num": 37,
        "orig_sloka_num": 1,
        "sub_section": "Maya (Be)",
        "book_page": 13,
        "pdf_page": 28,
        "variants_note": "gl. उतानु = कोशिश/प्रयत्न; गहिरे = गंभीर/गहरे",
        "lines_dev": [
            "परे कों परे, माया महबूबनि जी,",
            "कंहिं पातो कीनकी, अंतु उतानु करे,",
            "कइसु गुमु गियान सां, कंहिं गियानवान गहिरे,",
            "सामी ॾिसी तरे, पांहिंजी अखियन पाण खे।",
        ],
        "lines_roman": [
            "pare koṁ pare, māyā mahabūbani jī,",
            "kaṁhiṁ pāto kīnakī, aṁtu utānu kare,",
            "kaisu gumu giyāna sāṁ, kaṁhiṁ giyānavāna gahire,",
            "sāmī ɗisī tare, pāṁhiṁjī akhiyana pāṇa khe.",
        ],
        "hi": [
            "प्रियतम प्रभु की माया दूर से भी कहीं अधिक दूर (अगम) है,",
            "अनेक प्रयास करके भी कोई उसका अंत नहीं पा सका,",
            "किसी गंभीर ज्ञानवान ने ज्ञान से उसे मिटा दिया,",
            "सामी कहते हैं, अपनी ही आँखों से स्वयं को देखकर वह तर गया।",
        ],
        "en": [
            "Far beyond the farthest reaches lies the Maya of the Beloved,",
            "No one has ever found her end, strive however hard they may,",
            "Only some deep sage dissolved her through direct wisdom,",
            "Beholding the Self with his own eyes, says Saami, he crossed over.",
        ],
        "poetic_hi": (
            "परे से भी परे फैली यह माया महबूब की है,\n"
            "खूब कोशिश करके भी किसी ने न इसका पार पाया;\n"
            "किसी गहरे ज्ञानी ने ज्ञान से इसको लीन कर दिया—\n"
            "सामी! निज आँखों से अपना आपा देख पार उतर गया।"
        ),
        "poetic_en": (
            "Beyond the farthest reach extends the Beloved's Maya vast;\n"
            "No striving ever found her edge from first horizon to last.\n"
            "One fathom-deep knower dissolved her spell through wisdom clear and true,\n"
            "Saw his own Self with open eyes, and safely crossed right through."
        ),
        "explanation_hi": "केवल बौद्धिक प्रयत्न से माया की थाह नहीं मिलती। वह प्रियतम की अनंत शक्ति है, जो गंभीर आत्म-ज्ञान से ही विलीन होती है और साधक को भवसागर पार कराती है।",
        "explanation_en": "Effort alone cannot chart the borders of Maya, the Beloved's unfathomable power. Only deep self-knowledge dissolves her spell and reveals the Self directly.",
    },
    {
        "uid": "saami_maya_be_002",
        "sloka_num": 38,
        "orig_sloka_num": 2,
        "sub_section": "Maya (Be)",
        "book_page": 13,
        "pdf_page": 28,
        "variants_note": "gl. दुइआ = ॿिआई/द्वैत",
        "lines_dev": [
            "छलु परबलु आहे, माया महबूबनि जी,",
            "सामी छॾियो जंहिं सभ खे, फाहीअ मंझि फाही,",
            "को आशिक़ु चढ़ियो अच ते, दुइआ गंवाई,",
            "नकी की नाही, नकी बचे भेद भरम सां।",
        ],
        "lines_roman": [
            "chalu parabalu āhe, māyā mahabūbani jī,",
            "sāmī chaɗiyo jaṁhiṁ sabha khe, phāhīa maṁjhi phāhī,",
            "ko āśiqu caṛhiyo aca te, duiā gaṁvāī,",
            "nakī kī nāhī, nakī bace bheda bharama sāṁ.",
        ],
        "hi": [
            "प्रियतम की माया का छल अत्यंत प्रबल है,",
            "ओ सामी! जिसने सबको एक के बाद एक फंदे में डाल छोड़ा है,",
            "कोई प्रेमी द्वैत को मिटाकर उस अचल एकता पर चढ़ गया,",
            "फिर न वहाँ कुछ 'नहीं' रहता है और न कोई भेद-भ्रम शेष बचता है।",
        ],
        "en": [
            "Mighty is the craft of Maya, the Beloved's wondrous veil,",
            "O Saami, she has left every soul snared inside snare on snare,",
            "Some rare lover shed duality and climbed to pure Oneness,",
            "Where neither void remains, nor any trace of division or doubt.",
        ],
        "poetic_hi": (
            "प्रबल बड़ा छल है इसका—माया उस प्रियतम की,\n"
            "जिसने सबको फंदे के भीतर फंदे में बांध दिया;\n"
            "कोई आशिक़ द्वैत गंवाकर अखंड पद पर जा चढ़ा—\n"
            "जहाँ न कुछ सूना बचा, न कोई भेद-भ्रम रह गया।"
        ),
        "poetic_en": (
            "Formidable is Maya's craft, veiled power of the Dear,\n"
            "Leaving all souls inside a snare within a snare right here.\n"
            "One lover shed duality and climbed the spotless height,\n"
            "Where neither emptiness nor doubt survives before the light."
        ),
        "explanation_hi": "सच्ची अद्वैत स्थिति कोरा शून्य ('नाही') नहीं है, बल्कि ऐसी पूर्णता है जहाँ द्वैत और भेद-भ्रम दोनों मिट जाते हैं।",
        "explanation_en": "Real non-duality is neither sheer nothingness nor divided existence; when duality falls away, neither emptiness nor error remains.",
    },
    {
        "uid": "saami_maya_be_003",
        "sloka_num": 39,
        "orig_sloka_num": 3,
        "sub_section": "Maya (Be)",
        "book_page": 13,
        "pdf_page": 28,
        "variants_note": "gl. कपड़ु = ऊँचा कगार/भँवर-किनारा",
        "lines_dev": [
            "यारी भव सागरु, लहरूं मारे लोभ जूं,",
            "लोड़े ॿोड़े लोकनि खे, विझी कुन कपड़ु,",
            "को परेमी लंघी पारि पियो, छॾी मोह मकरु,",
            "पूरनु परमेसरु, सामी ॾिसी सीतलु थियो।",
        ],
        "lines_roman": [
            "yārī bhava sāgaru, laharūṁ māre lobha jūṁ,",
            "loṛe ɓoṛe lokani khe, vijhī kuna kapaṛu,",
            "ko paremī laṁghī pāri piyo, chaɗī moha makaru,",
            "pūranu paramesaru, sāmī ɗisī sītalu thiyo.",
        ],
        "hi": [
            "हे मित्र! यह भवसागर लोभ की प्रचंड लहरें मारता है,",
            "भँवर और ऊँचे कगारों में डालकर यह लोगों को डुबोता रहता है,",
            "कोई प्रेमी मोह और कपट को त्यागकर इसके पार उतर गया,",
            "सामी कहते हैं, पूर्ण परमेश्वर को देखकर वह परम शीतल (शांत) हो गया।",
        ],
        "en": [
            "O friend, this ocean of becoming lashes with waves of greed,",
            "Hurling people into whirlpools and steep banks, it drags them under,",
            "Some rare lover abandoned infatuation and guile and crossed over,",
            "Beholding the complete Lord, says Saami, he grew deeply cool and serene.",
        ],
        "poetic_hi": (
            "ओ मित्र! इस भवसागर में लोभ की लहरें उठती हैं,\n"
            "गहरे भँवर-कगारों में जगत के जीव डूबते हैं;\n"
            "कोई प्रेमी मोह-कपट छोड़ पार किनारे जा उतरा—\n"
            "पूर्ण परमेश्वर देख सामी भीतर तक शीतल हो गया।"
        ),
        "poetic_en": (
            "O friend, this ocean of the world throws towering waves of greed,\n"
            "Dragging the crowd through whirlpools deep where steep cliffs bend and bleed.\n"
            "One lover shed attachment's fraud and reached the farther shore—\n"
            "And seeing God complete, grew cool and quiet evermore."
        ),
        "explanation_hi": "लोभ की लहरें और मोह का भँवर अंतःकरण को संतप्त रखते हैं। पूर्ण परमेश्वर का दर्शन मिलते ही वह सारा ताप शीतल शांति में बदल जाता है।",
        "explanation_en": "Greed and infatuation keep the heart fevered inside whirlpools. One glimpse of the complete Supreme cools every storm into lasting calm.",
    },
    {
        "uid": "saami_maya_be_004",
        "sloka_num": 40,
        "orig_sloka_num": 4,
        "sub_section": "Maya (Be)",
        "book_page": 14,
        "pdf_page": 29,
        "variants_note": "gl. इत = यहाँ से वहाँ; दिक़त = तकलीफ़/कष्ट",
        "lines_dev": [
            "कई अण हूंदी हरकत, माया ख़ुआब ख़ियाल जी,",
            "जंहिं में मुआ कीतरा, मूरख करे ममत,",
            "जनमनि मरनि मति रे, पवनि इती कोन अत,",
            "सामी सहनि दिक़त, जाॻी ॾिसनि न जोति खे।",
        ],
        "lines_roman": [
            "kaī aṇa hūṁdī harakata, māyā khuāba khiyāla jī,",
            "jaṁhiṁ meṁ muā kītarā, mūrakha kare mamata,",
            "janamani marani mati re, pavani itī kona ata,",
            "sāmī sahani diqata, jāɠī ɗisani na joti khe.",
        ],
        "hi": [
            "स्वप्न और कल्पना की इस माया ने एक अस्तित्वहीन हलचल मचा रखी है,",
            "जिसमें ममता करते हुए न जाने कितने मूर्ख मर-खप गए,",
            "मतिहीन होकर वे जन्म-मरण में यहाँ से वहाँ गिरते रहते हैं,",
            "सामी कहते हैं, वे कष्ट सहते हैं क्योंकि जागकर परम ज्योति को नहीं देखते।",
        ],
        "en": [
            "This Maya of dream and fancy stirs up an un-existent commotion,",
            "In which countless fools perish clinging to 'my own',",
            "Bereft of wisdom, they tumble hither and thither through birth and death,",
            "Enduring anguish, says Saami, because they do not wake and see the Light.",
        ],
        "poetic_hi": (
            "ख़्वाब-ख़याल की माया ने झूठी हलचल खूब मचाई,\n"
            "मेरा-मेरा करते मूर्खों की पीढ़ी की पीढ़ी मर आई;\n"
            "बिन मति जनम-मरण में यूँ ही इधर-उधर गिरते रहते—\n"
            "कष्ट सहे सामी पर जागकर न वह अखंड ज्योति पाई।"
        ),
        "poetic_en": (
            "A Maya spun of dream and thought whips up a phantom stir,\n"
            "Where countless fools die clinging tight to things that never were.\n"
            "Witless, they tumble back and forth through birth and dying's pain,\n"
            "Refusing still to wake and see the steady Light remain."
        ),
        "explanation_hi": "जो हलचल वास्तव में है ही नहीं, उसमें 'मेरापन' जोड़कर ही जीव जन्म-मरण की पीड़ा भोगता है। जागकर आत्म-ज्योति को देख लेना ही इस व्यर्थ कष्ट का अंत है।",
        "explanation_en": "Misplaced possessiveness gives unreal motion the power to wound us across countless cycles. Awakening to the inner Light ends the needless hardship.",
    },
    {
        "uid": "saami_maya_be_005",
        "sloka_num": 41,
        "orig_sloka_num": 5,
        "sub_section": "Maya (Be)",
        "book_page": 14,
        "pdf_page": 29,
        "variants_note": "gl. वन = रूप/नमूने",
        "lines_dev": [
            "रोलो विधो रन, जुदाईअ जो जॻ में,",
            "मारे मुंझाइ सभु खे, धारी नाना वन,",
            "सोतो हणीसु सम जो, कंहिं जाॻी साधू जन,",
            "समुझी वेद वचन, सामी चढ़ियो चत ते।",
        ],
        "lines_roman": [
            "rolo vidho rana, judāīa jo jaɠa meṁ,",
            "māre muṁjhāi sabhu khe, dhārī nānā vana,",
            "soto haṇīsu sama jo, kaṁhiṁ jāɠī sādhū jana,",
            "samujhī veda vacana, sāmī caṛhiyo cata te.",
        ],
        "hi": [
            "इस छद्म स्त्री (माया) ने जगत में वियोग (द्वैत) का भारी उपद्रव मचा दिया,",
            "नाना रूप धरकर वह सबको भटकाती और मारती रहती है,",
            "किसी जाग्रत साधु-जन ने समता का सोटा मारकर उसे पछाड़ दिया,",
            "वेद-वचनों का मर्म समझकर, सामी कहते हैं, वह शुद्ध चित्त पर जा चढ़ा।",
        ],
        "en": [
            "This temptress stirred a vast uproar of separation in the world,",
            "Wearing countless guises, she strikes and bewilders every soul,",
            "Some awakened saint dealt her a blow with the staff of equanimity,",
            "And grasping the Vedic truth, says Saami, ascended into pure consciousness.",
        ],
        "poetic_hi": (
            "इस माया ने जगत भर में जुदाई का झगड़ा छेड़ दिया,\n"
            "तरह-तरह के वेश धरकर सबको उलझा मार दिया;\n"
            "किसी जागे साधु ने समता का सोटा कसकर जमाया—\n"
            "वेद-वचन समझ सामी शुद्ध चेतन पद पर जा चढ़ा।"
        ),
        "poetic_en": (
            "This sorceress threw the clamor of division round the earth,\n"
            "Shifting through myriad shapes to strike and tangle every birth.\n"
            "One waking saint swung down the staff of equipoise and might—\n"
            "And reading Vedant's word aright, soared to pure awareness bright."
        ),
        "explanation_hi": "'जुदाई का रोलो' अर्थात् परमात्मा से अलगाव का भ्रम ही सबसे बड़ा उपद्रव है। समता का डंडा ('सोतो सम जो') और वेद-विवेक उस द्वैत को तुरंत शांत कर देता है।",
        "explanation_en": "Maya's loudest riot is the illusion of separation from the Divine. One stroke of equanimity guided by Vedantic insight restores pure awareness.",
    },
    {
        "uid": "saami_maya_be_006",
        "sloka_num": 42,
        "orig_sloka_num": 6,
        "sub_section": "Maya (Be)",
        "book_page": 14,
        "pdf_page": 29,
        "variants_note": "gl. लख = ईश्वरी ज्ञान/अलख",
        "lines_dev": [
            "माया मिड़ियई रचिया, नाट ठॻीअ जा,",
            "मारे मूरखनि खे, ॾाइणि ॾुख ॾई,",
            "विरले कंहिं गुरमुख खे, सामी सुधि पई,",
            "लोक परलोक ॿिई, लंघी चढ़ियो लख ते।",
        ],
        "lines_roman": [
            "māyā miṛiyaī raciyā, nāṭa ṭhaɠīa jā,",
            "māre mūrakhani khe, ɗāiṇi ɗukha ɗaī,",
            "virale kaṁhiṁ guramukha khe, sāmī sudhi paī,",
            "loka paraloka ɓiī, laṁghī caṛhiyo lakha te.",
        ],
        "hi": [
            "माया ने ठगी के ये सारे नाटक ही रचे हैं,",
            "यह डाइन दुख दे-देकर मूर्खों को मार डालती है,",
            "सामी कहते हैं, किसी विरले गुरमुख को ही इसकी सुध (पहचान) पड़ी,",
            "जो इहलोक और परलोक दोनों को लाँघकर परम ईश्वरीय ज्ञान पर जा चढ़ा।",
        ],
        "en": [
            "All these dramas of deceit are staged by Maya alone,",
            "Like a witch she inflicts sorrow and destroys the foolish,",
            "Only some rare Gurmukh, says Saami, caught sight of her game,",
            "And crossing both this world and the next, rose to divine realization.",
        ],
        "poetic_hi": (
            "ठगी के सारे नाटक माया ने ही तो रचाए हैं,\n"
            "दुख दे-देकर यह डाइन मूर्खों को खूब नचाए है;\n"
            "कोई विरला गुरमुख ही इस चाल की सुध पा गया—\n"
            "दोनों लोक लाँघ सामी परम ज्ञान-शिखर पर जा गया।"
        ),
        "poetic_en": (
            "Maya staged this whole parade of cunning masquerade;\n"
            "A witch who feeds the fool on grief beneath the shows she made.\n"
            "Some rare Gurmukh alone caught on and saw the hidden art,\n"
            "Stepped past both worlds, and climbed to know the Lord within the heart."
        ),
        "explanation_hi": "माया का पूरा संसार-प्रपंच एक नाटक ('नाट') मात्र है। जिस क्षण गुरमुख इसे पहचान लेता है, वह लौकिक व पारलौकिक कामनाओं के पार परम बोध तक पहुँच जाता है।",
        "explanation_en": "Once a Gurmukh sees through the theater of Maya's fraud, neither earthly lures nor hopes of paradise can hold him below supreme knowing.",
    },
    {
        "uid": "saami_maya_be_007",
        "sloka_num": 43,
        "orig_sloka_num": 7,
        "sub_section": "Maya (Be)",
        "book_page": 15,
        "pdf_page": 30,
        "variants_note": "gl. सुरुकी = चुस्की/घूँट",
        "lines_dev": [
            "माया मुंहं कारी, कंहिं सां नीभहु कीनकी,",
            "सभु खे मारे मूचड़ा, ॾीई ॾीखारी,",
            "सामी बचियो बला कों, को भाॻुवानु भारी,",
            "जंहिंके पियारी, सतिगुरु सुरुकी सच जी।",
        ],
        "lines_roman": [
            "māyā muṁhaṁ kārī, kaṁhiṁ sāṁ nībhahu kīnakī,",
            "sabhu khe māre mūcaṛā, ɗīī ɗīkhārī,",
            "sāmī baciyo balā koṁ, ko bhāɠuvānu bhārī,",
            "jaṁhiṁke piyārī, satiguru surukī saca jī.",
        ],
        "hi": [
            "मुँहकाली (कलंकित) माया किसी के भी साथ अंत तक नहीं निभती,",
            "लुभावना दिखावा कर-करके यह सबको जूते मारती रहती है,",
            "सामी कहते हैं, इस बला से कोई बड़ा भाग्यशाली ही बच पाया,",
            "जिसे सतगुरु ने स्वयं सत्य की एक अमृत-चुस्की पिला दी।",
        ],
        "en": [
            "Disgraced Maya keeps lasting faith with no one at all,",
            "Flaunting her glamour, she beats everyone down with blows,",
            "Only some deeply fortunate soul escaped this plague, says Saami—",
            "The one to whom the true Guru offered a sip of Truth.",
        ],
        "poetic_hi": (
            "कलंकित माया भला किसके संग सदा निभी है?\n"
            "दिखावे में रिझाकर सबको इसने मार सही है;\n"
            "सामी! इस बला से कोई बड़ा बड़भागी ही बचा—\n"
            "जिसे सतगुरु ने सत्य की एक पावन चुस्की दी है।"
        ),
        "poetic_en": (
            "Shamed Maya never stayed faithful to a single soul alive;\n"
            "She dazzles bright, then strikes them low wherever they arrive.\n"
            "One greatly blessed soul alone escaped that bitter scourge—\n"
            "The one the true Guru gave a sip where Truth's sweet waters surge."
        ),
        "explanation_hi": "सांसारिक सुख और संबंध किसी के साथ स्थायी नहीं रहते; माया पहले लोभ दिखाती है फिर ठोकर देती है। सतगुरु से मिला सत्य-रस का एक घूँट ही अमर रक्षा देता है।",
        "explanation_en": "Maya's glamour always betrays those who trust it. A single sip of Truth administered by the true Guru delivers lasting freedom from her blows.",
    },
    {
        "uid": "saami_maya_be_008",
        "sloka_num": 44,
        "orig_sloka_num": 8,
        "sub_section": "Maya (Be)",
        "book_page": 15,
        "pdf_page": 30,
        "variants_note": "gl. फोक = खाली/खोखला; मातामी = दुखी; var. महतामी शादी कनि गुर गियान सां (गर)",
        "lines_dev": [
            "आंदनि ॾी आई, माया बणी मोहणी,",
            "करे कियाईं फोक सभ, ॾीई वधाई,",
            "सामी सुजाॻनि कों, भॻी भउ खाई,",
            "कनि शादी सदाई, मातामी गुर गियान सां।",
        ],
        "lines_roman": [
            "āṁdani ɗī āī, māyā baṇī mohaṇī,",
            "kare kiyāīṁ phoka sabha, ɗīī vadhāī,",
            "sāmī sujāɠani koṁ, bhaɠī bhau khāī,",
            "kani śādī sadāī, mātāmī gura giyāna sāṁ.",
        ],
        "hi": [
            "अज्ञान का अंधेरा लेकर माया मोहिनी बनकर आई,",
            "खोखला बढ़ा-चढ़ाकर उसने सबको निस्सार बना डाला,",
            "पर ओ सामी! जागे हुए ज्ञानियों के डर से वह स्वयं भाग खड़ी हुई,",
            "तब दुखी जीव भी गुरु-ज्ञान पाकर सदा आनंद-उत्सव मनाने लगे।",
        ],
        "en": [
            "Bringing blindness, Maya arrived disguised as an enchantress,",
            "Puffing up illusions, she turned everyone hollow within,",
            "Yet struck with dread before the awakened, says Saami, she fled away,",
            "And even grieving hearts celebrate eternal joy through Guru-wisdom.",
        ],
        "poetic_hi": (
            "अँधेरा साथ लिए माया मोहिनी बनकर आई,\n"
            "खोखली शान बढ़ाकर उसने सबकी पूँजी लुटाई;\n"
            "पर जागे हुए संतों से डरकर वह खुद ही भाग गई—\n"
            "गुरु-ज्ञान मिलते ही शोक मिटा, सदा आनंद की शहनाई।"
        ),
        "poetic_en": (
            "Bringing blindness in her wake, Maya came dressed to charm,\n"
            "Inflating hollow dreams until each soul fell void of calm.\n"
            "Yet terrified before the awake, she turned her heels and ran—\n"
            "While sorrow turned to endless feast through wisdom's open plan."
        ),
        "explanation_hi": "जहाँ विवेक की जागृति होती है, वहाँ माया ठहर नहीं पाती। गुरु-ज्ञान शोक ('मातम') को सदा के आध्यात्मिक आनंद ('शादी') में बदल देता है।",
        "explanation_en": "Before awake discernment, Maya herself takes fright and flees. The Guru's wisdom turns chronic mourning into perpetual inner celebration.",
    },
    {
        "uid": "saami_maya_be_009",
        "sloka_num": 45,
        "orig_sloka_num": 9,
        "sub_section": "Maya (Be)",
        "book_page": 15,
        "pdf_page": 30,
        "variants_note": "gl. जाई = स्थान/चेतना; iconic Sindhi metaphor of Maya fleeing",
        "lines_dev": [
            "सभ सां साणु लगी, रहे माया मोहणी,",
            "सामी सदाई करे, बधी नाह ठॻी,",
            "सोती हणीसु सम जो, कंहिं जोगीसर जुॻी,",
            "पंध कों उथी भॻी, कान कान कंदी कुती जान।",
        ],
        "lines_roman": [
            "sabha sāṁ sāṇu lagī, rahe māyā mohaṇī,",
            "sāmī sadāī kare, badhī nāha ṭhaɠī,",
            "sotī haṇīsu sama jo, kaṁhiṁ jogīsara juɠī,",
            "paṁdha koṁ uthī bhaɠī, kāna kāna kaṁdī kutī jāna.",
        ],
        "hi": [
            "मोहिनी माया हमेशा हर किसी के साथ ही चिपकी रहती है,",
            "ओ सामी! वह अकारण ही निरंतर बंधन-ठगी करती रहती है,",
            "किसी योगीश्वर ने उस पर समता का सोटा जड़ दिया,",
            "तो वह कुतिया की तरह 'काँ-काँ' करती रास्ता छोड़कर भाग खड़ी हुई।",
        ],
        "en": [
            "Enchanting Maya keeps clinging close beside every living being,",
            "O Saami, she ceaselessly weaves binding deceit without cause,",
            "Yet some master yogi struck her with the rod of equanimity,",
            "And yelping like a frightened hound, she bolted from the path.",
        ],
        "poetic_hi": (
            "हर किसी के पीछे-पीछे माया मोहिनी डोलती है,\n"
            "सामी! बेवजह ही ठगी के बंधन सदा खोलती है;\n"
            "किसी योगीश्वर ने जो समता का डंडा जड़ दिया—\n"
            "कुतिया सी 'काँ-काँ' करती वह राह छोड़ भाग गई रे।"
        ),
        "poetic_en": (
            "Maya the charmer tags along at every mortal's heel,\n"
            "Spinning her endless binding tricks with no true ground or seal.\n"
            "One master yogi met her glare with poise's sturdy rod—\n"
            "And yelping like a chased hound, she fled the road of God."
        ),
        "explanation_hi": "सामी का यह निर्भीक लोक-रूपक बताता है कि जब तक साधक डरता है, माया पीछे पड़ी रहती है; पर समत्व का दृढ़ बोध होते ही वह भयभीत होकर रास्ता छोड़ देती है।",
        "explanation_en": "Fear keeps Maya clinging close. The bold village simile assures seekers that once steady equanimity strikes, illusion flees noisily off the road.",
    },
    {
        "uid": "saami_maya_be_010",
        "sloka_num": 46,
        "orig_sloka_num": 10,
        "sub_section": "Maya (Be)",
        "book_page": 16,
        "pdf_page": 31,
        "variants_note": "gl. तदरूपु = एकरूप; पपोटो = बुलबुला",
        "lines_dev": [
            "माया मचायो कूड़ो खेलु कलप जो,",
            "तंहिं में करि तदरूपु थी, मूरख मन पायो,",
            "विरले कंहिं गुरमुख खे, अलख में आयो,",
            "सामी समायो, जल पपोटो जल में।",
        ],
        "lines_roman": [
            "māyā macāyo kūṛo khelu kalapa jo,",
            "taṁhiṁ meṁ kari tadarūpu thī, mūrakha mana pāyo,",
            "virale kaṁhiṁ guramukha khe, alakha meṁ āyo,",
            "sāmī samāyo, jala papoṭo jala meṁ.",
        ],
        "hi": [
            "माया ने कल्पना का एक झूठा खेल रचाया है,",
            "उसी में एकरूप होकर मूर्ख मन रम गया,",
            "पर किसी विरले गुरमुख को अलख (अगोचर) का अनुभव हुआ,",
            "और सामी कहते हैं, जैसे पानी का बुलबुला पानी में समा जाता है, वह उसी में लीन हो गया।",
        ],
        "en": [
            "Maya staged a false drama of mental fancies,",
            "Identifying completely with it, the foolish mind settled in,",
            "Yet some rare Gurmukh entered awareness of the Imperceptible,",
            "And, says Saami, dissolved like a water-bubble back into water.",
        ],
        "poetic_hi": (
            "कल्पना का झूठा खेल माया ने यह रचाया,\n"
            "उसी के रंग में रंगकर मूर्ख मन भरमाया;\n"
            "पर किसी विरले गुरमुख ने अलख को पहचान लिया—\n"
            "सामी! पानी का बुलबुला फिर पानी में जा समाया।"
        ),
        "poetic_en": (
            "Maya set up a hollow stage of shifting fancy's play;\n"
            "Mistaking it for solid truth, the foolish mind gave way.\n"
            "One rare Gurmukh turned inward to the Unseen mystery—\n"
            "And merged like a bubble on the water back into the sea."
        ),
        "explanation_hi": "बुलबुला कभी जल से अलग नहीं होता, केवल ऊपर से अलग दिखता है। वैसे ही गुरमुख जान लेता है कि उसका पृथक अहंकार केवल आभास है और वह परम चैतन्य में विलीन हो जाता है।",
        "explanation_en": "A bubble never truly leaves the water it rose from. Recognizing the Unseen, the rare Gurmukh watches the illusion of separate ego dissolve cleanly back into its source.",
    },
    {
        "uid": "saami_maya_be_011",
        "sloka_num": 47,
        "orig_sloka_num": 11,
        "sub_section": "Maya (Be)",
        "book_page": 16,
        "pdf_page": 31,
        "variants_note": "gl. इसथिति = अडिग/स्थिर",
        "lines_dev": [
            "माया मचाई, कूड़ी रांदि कलप जी,",
            "सची ॼाणी सभु को, चाटी नितु चाई,",
            "विरले कंहिं गुरमुख खे, अलख में आई,",
            "सामी सदाई, इसथिति रहे आकास जान।",
        ],
        "lines_roman": [
            "māyā macāī, kūṛī rāṁdi kalapa jī,",
            "sacī ɉāṇī sabhu ko, cāṭī nitu cāī,",
            "virale kaṁhiṁ guramukha khe, alakha meṁ āī,",
            "sāmī sadāī, isathiti rahe ākāsa jāna.",
        ],
        "hi": [
            "माया ने कल्पना का झूठा खेल सजाया है,",
            "हर कोई उसे सच्चा जानकर रोज़ बड़े चाव से चखता है,",
            "पर किसी विरले गुरमुख को अलख (सत्य) का बोध आया,",
            "जो, सामी कहते हैं, आकाश की तरह सदा अडिग और निर्लिप्त रहता है।",
        ],
        "en": [
            "Maya has set up a false sport of imagined forms,",
            "Thinking it real, everyone eagerly savors it day after day,",
            "Only to some rare Gurmukh came insight into the Imperceptible,",
            "Who, says Saami, abides forever unshaken like the open sky.",
        ],
        "poetic_hi": (
            "कल्पना की झूठी बाज़ी माया ने सजाई है,\n"
            "सच समझकर दुनिया इसे चाव से चख आई है;\n"
            "किसी विरले गुरमुख को अलख की सुध जब मिल गई—\n"
            "सामी! वह आकाश सा सदा अटल, निर्लिप्त रहा भाई रे।"
        ),
        "poetic_en": (
            "Maya devised a make-believe of shapes that drift and gleam;\n"
            "Each day the world tastes hungrily what's nothing but a dream.\n"
            "One rare Gurmukh awoke into the Unseen without a sigh—\n"
            "And stays untouched and steadfast like the wide unclouded sky."
        ),
        "explanation_hi": "आकाश में बादल बनते-बिगड़ते हैं पर आकाश अछूता रहता है। अलख में स्थित गुरमुख भी संसार के सुख-दुख के बीच पूर्णतः निर्लिप्त रहता है।",
        "explanation_en": "Clouds drift and storm without ever staining the sky. Grounded in the Imperceptible, the Gurmukh watches worldly games pass with sky-like stillness.",
    },
    {
        "uid": "saami_maya_be_012",
        "sloka_num": 48,
        "orig_sloka_num": 12,
        "sub_section": "Maya (Be)",
        "book_page": 16,
        "pdf_page": 31,
        "variants_note": "gl. मवासी = अहंकारी/नशे में मत्त; चौरासी = 84 लाख योनियाँ; अबिनासी = अविनाशी",
        "lines_dev": [
            "माया मवासी, कुठा जीअ जहान जा,",
            "भुली पवनि पाणही, चित में चौरासी,",
            "सामी कठी कंहिं सूरमे, फिरणी जी फासी,",
            "अलख अबिनासी, जाॻी ॾिठो जंहिं जोति में।",
        ],
        "lines_roman": [
            "māyā mavāsī, kuṭhā jīa jahāna jā,",
            "bhulī pavani pāṇahī, cita meṁ caurāsī,",
            "sāmī kaṭhī kaṁhiṁ sūrame, phiraṇī jī phāsī,",
            "alakha abināsī, jāɠī ɗiṭho jaṁhiṁ joti meṁ.",
        ],
        "hi": [
            "नशे में मदमस्त और उद्धत माया ने जगत के जीवों को मार डाला,",
            "वे अपने आप ही भटककर मन में चौरासी लाख योनियों के चक्कर में पड़ गए,",
            "सामी कहते हैं, किसी शूरवीर ने आवागमन का वह फंदा काट दिया,",
            "जिसने जागकर अपनी ज्योति में उस अलख अविनाशी को देख लिया।",
        ],
        "en": [
            "Arrogant, intoxicating Maya has slain the souls of the world,",
            "Forgetting themselves, they fall by choice into eighty-four lakh rounds in mind,",
            "Yet some brave hero cut through the noose of endless wandering, says Saami—",
            "Waking to behold the Imperceptible, Imperishable One inside the Light.",
        ],
        "poetic_hi": (
            "मदमस्त माया ने जगत के सारे जीव सताए,\n"
            "खुद ही भूले, मन में चौरासी के फेरे खाए;\n"
            "किसी शूरवीर ने आवागमन का फंदा काट गिराया—\n"
            "सामी! जागकर ज्योति में अलख अविनाशी को पाया।"
        ),
        "poetic_en": (
            "Wild, haughty Maya struck the souls across the mortal plain,\n"
            "And wandering blind, they fell inside the mind's long turning chain.\n"
            "One valiant hero snapped the noose of drifting birth and flight—\n"
            "And woke to see the Undying One blaze cleanly in the Light."
        ),
        "explanation_hi": "चौरासी का चक्र बाहर से थोपा नहीं गया—मन की विस्मृति ('चित में चौरासी') से उपजता है। अविनाशी ज्योति का साक्षात्कार होते ही वह फंदा कट जाता है।",
        "explanation_en": "The wheel of rebirth takes root right inside forgetfulness of mind. Waking to the imperishable inner Light cuts the noose of wandering at its root.",
    },
    {
        "uid": "saami_maya_be_013",
        "sloka_num": 49,
        "orig_sloka_num": 13,
        "sub_section": "Maya (Be)",
        "book_page": 17,
        "pdf_page": 32,
        "variants_note": "paraphrase variant of #12 emphasizing आत्म-अभ्यास & समत्व",
        "lines_dev": [
            "माया मवासी, किया सभु जीअ जहान जा,",
            "ॿाई पवनि पाणही, फिरणी जी फासी,",
            "विरलो को गुरमुखु बचियो, आतमु अभियासी,",
            "अलख अबिनासी, सामी ॾिठो जंहिं सम थी।",
        ],
        "lines_roman": [
            "māyā mavāsī, kiyā sabhu jīa jahāna jā,",
            "ɓāī pavani pāṇahī, phiraṇī jī phāsī,",
            "viralo ko guramukhu baciyo, ātamu abhiyāsī,",
            "alakha abināsī, sāmī ɗiṭho jaṁhiṁ sama thī.",
        ],
        "hi": [
            "उद्धत माया ने जगत के समस्त जीवों को अपने रंग में कर लिया,",
            "वे बँधकर स्वयं ही भ्रमण के फंदे में आ गिरते हैं,",
            "कोई विरला आत्म-अभ्यासी गुरमुख ही बच सका,",
            "जिसने, सामी कहते हैं, समभाव में स्थित होकर अलख अविनाशी के दर्शन किए।",
        ],
        "en": [
            "Rebellious Maya subdued all creatures of the world,",
            "Caught fast, they drop of themselves into the snare of roaming,",
            "Only some rare Gurmukh practiced in the Self stayed safe,",
            "And, says Saami, beheld the Imperishable One in unruffled equanimity.",
        ],
        "poetic_hi": (
            "उद्धत माया ने सब जीवों को अपना दास बनाया,\n"
            "आप ही बँधकर वे भटकाव के फंदे में आए;\n"
            "कोई आत्म-अभ्यासी गुरमुख विरला ही पार हुआ—\n"
            "समभाव में बैठ सामी अविनाशी को देख पाया।"
        ),
        "poetic_en": (
            "Headstrong Maya mastered every soul upon the earth,\n"
            "So captive hearts drop on their own inside the snare of birth.\n"
            "One rare Gurmukh trained in the Self stood wholly unafraid—\n"
            "And saw the Undying Unseen One with calm and even gaze."
        ),
        "explanation_hi": "निरंतर आत्म-अभ्यास ('आतमु अभियासी') और समभाव साधक को भटकाव के फंदे से ऊपर उठा देते हैं, जहाँ अविनाशी सत्य सहज प्रत्यक्ष हो जाता है।",
        "explanation_en": "Steady inward practice ('ātamu abhiyāsī') paired with equipoise rescues the Gurmukh from self-made snares and opens clear sight of the Imperishable.",
    },
    {
        "uid": "saami_maya_be_014",
        "sloka_num": 50,
        "orig_sloka_num": 14,
        "sub_section": "Maya (Be)",
        "book_page": 17,
        "pdf_page": 32,
        "variants_note": "vivid imagery of Death holding drawn bow at the shoulder",
        "lines_dev": [
            "माया मंझि मस्तानु, मूरख रहनि कीतरा,",
            "कालु न ॾिसनि कंध ते, कशियो वेठो कानु,",
            "वरतनि वेद विचार सां, नेही निर ईमान,",
            "भगति ॾिनी भॻवान, जिनखे परची पांहिंजी।",
        ],
        "lines_roman": [
            "māyā maṁjhi mastānu, mūrakha rahani kītarā,",
            "kālu na ɗisani kaṁdha te, kaśiyo veṭho kānu,",
            "varatani veda vicāra sāṁ, nehī nira īmāna,",
            "bhagati ɗinī bhaɠavāna, jinakhe paracī pāṁhiṁjī.",
        ],
        "hi": [
            "माया के नशे में कितने ही मूर्ख मतवाले बने पड़े हैं,",
            "वे यह नहीं देखते कि काल उनके कंधे पर ही बाण ताने बैठा है,",
            "सच्चे निष्कपट प्रेमी तो वेद-विचार के अनुसार आचरण करते हैं,",
            "भगवान ने प्रसन्न होकर उन्हीं को अपनी सच्ची भक्ति प्रदान की है।",
        ],
        "en": [
            "How many fools remain drunk in the spell of Maya,",
            "Blind to Death perched on their very shoulder with arrow drawn!",
            "True lovers of pure faith conduct themselves by Vedic reflection,",
            "And God, pleased with them, has bestowed His very own devotion.",
        ],
        "poetic_hi": (
            "माया के मद में कितने मूर्ख बेसुध डोलते हैं,\n"
            "कंधे पर बाण ताने बैठे काल को नहीं देखते हैं;\n"
            "पर निर्मल विश्वास वाले प्रेमी वेद-विवेक से चलते—\n"
            "भगवान ने रीझकर उन्हीं को अपनी भक्ति सौंपी है।"
        ),
        "poetic_en": (
            "How many fools stay drunk inside illusions of the hour,\n"
            "Unseeing Death sits on their shoulder with arrow drawn in power!\n"
            "Yet faithful lovers walk with Vedant's steady inward view—\n"
            "And pleased with them, the Lord bestows His own devotion true."
        ),
        "explanation_hi": "मृत्यु कहीं दूर नहीं—सदा कंधे पर धनुष-बाण लिए तैयार बैठी है। इस नश्वरता की समझ से जो विवेकशील प्रेमी भक्ति में लगते हैं, उन पर भगवत्कृपा स्वयं बरसती है।",
        "explanation_en": "Forgetfulness hides how near mortality waits—literally perched on the shoulder with bow drawn. Wise devotees live alertly and receive devotion as God's own gift.",
    },
    {
        "uid": "saami_maya_be_015",
        "sloka_num": 51,
        "orig_sloka_num": 15,
        "sub_section": "Maya (Be)",
        "book_page": 17,
        "pdf_page": 32,
        "variants_note": "gl. पतन = चलना/भ्रमण; वरियाम = बुद्धिमान/शूरवीर; निरविकलप = संशयरहित; निहकाम = निष्काम",
        "lines_dev": [
            "माया सभु ग़ुलामु, किया जीअ जहान जा,",
            "पतन कारणु पेत जी, वॾा वीर वरियाम,",
            "सामी बचिया के सूरमा, निरविकलप निहकाम,",
            "जिनखे रमता रामु, ॾिनो दरसनु देह में।",
        ],
        "lines_roman": [
            "māyā sabhu ġulāmu, kiyā jīa jahāna jā,",
            "patana kāraṇu peta jī, vaɗā vīra variyāma,",
            "sāmī baciyā ke sūramā, niravikalapa nihakāma,",
            "jinakhe ramatā rāmu, ɗino darasanu deha meṁ.",
        ],
        "hi": [
            "माया ने जगत के सभी जीवों को ग़ुलाम बना लिया,",
            "बड़े-बड़े वीर और बुद्धिमान भी पेट व प्रतिष्ठा के पीछे भटकते रहे,",
            "सामी कहते हैं, कुछ ही निर्विकल्प और निष्काम शूरवीर बच पाए,",
            "जिन्हें सर्वव्यापी राम ने इसी देह के भीतर अपना दर्शन दिया।",
        ],
        "en": [
            "Maya made slaves of all living beings across the world,",
            "Even great warriors and wise folk hustle for belly and pride,",
            "Only a few heroes escaped, free of doubt and desire, says Saami—",
            "To whom all-pervading Ram granted His sight right within this body.",
        ],
        "poetic_hi": (
            "माया ने जगत के सभी जीवों को दास बना डाला,\n"
            "बड़े-बड़े वीर भी उदर और मान की राह जा डाला;\n"
            "कोई निष्काम, निर्विकल्प शूरवीर ही बचे सामी—\n"
            "रमते राम ने इसी तन में जिन्हें निज दर्शन दिया निराला।"
        ),
        "poetic_en": (
            "Maya brought all the living world to serve her under chains;\n"
            "Even bold heroes rush around for belly, name, and gains.\n"
            "A few brave hearts stayed free of doubt and craving's every tie—\n"
            "And inside this very body, Ram stood plain before their eye."
        ),
        "explanation_hi": "परमात्मा को देखने के लिए शरीर छोड़ने की प्रतीक्षा नहीं करनी पड़ती—निर्विकल्प और निष्काम साधक को 'रमता राम' इसी देह के भीतर प्रत्यक्ष हो जाते हैं।",
        "explanation_en": "God-realization is not postponed to the afterlife. To the rare warrior free of thought-knots and selfish desire, all-pervading Ram appears within this very body.",
    },
    {
        "uid": "saami_maya_be_016",
        "sloka_num": 52,
        "orig_sloka_num": 16,
        "sub_section": "Maya (Be)",
        "book_page": 18,
        "pdf_page": 33,
        "variants_note": "gl. पीअ = प्रियतम",
        "lines_dev": [
            "चौॾहनि लोक चॿी, माया खाधा मोह सां,",
            "ज़ोरु तंहिं ते जीव जो, फाती कीन फॿी,",
            "मारियो तंहिं मनहूस खे, कंहिं दरदवंद दॿी,",
            "सामी सची कॿी, पूरनु ॾिसी पीअ खे।",
        ],
        "lines_roman": [
            "cauɗahani loka caɓī, māyā khādhā moha sāṁ,",
            "zoru taṁhiṁ te jīva jo, phātī kīna phaɓī,",
            "māriyo taṁhiṁ manahūsa khe, kaṁhiṁ daradavaṁda daɓī,",
            "sāmī sacī kaɓī, pūranu ɗisī pīa khe.",
        ],
        "hi": [
            "माया ने मोह से चौदहों लोक चबाकर निगल लिए,",
            "उस पर किसी जीव का कोई ज़ोर या युक्ति नहीं चली,",
            "पर किसी प्रेम-पीड़ित (दर्दवंद) साधक ने उस अभागी को दबाकर मार डाला,",
            "सामी कहते हैं, उसने पूर्ण प्रियतम का दर्शन पाकर सच्चा सौभाग्य प्राप्त किया।",
        ],
        "en": [
            "Chewing up all fourteen worlds, Maya devoured them with desire,",
            "No living creature's force or scheme ever availed against her,",
            "Yet some heart-stricken lover pinned and defeated that wretched foe,",
            "And beholding the complete Beloved, says Saami, won the true prize.",
        ],
        "poetic_hi": (
            "चौदहों लोक चबा डाले इस माया ने मोह से,\n"
            "किसी जीव का बल न चला, न कोई युक्ति फबी;\n"
            "पर किसी दर्दवंद आशिक़ ने उसे कसकर पछाड़ दिया—\n"
            "सामी! पूर्ण प्रियतम के दर्शन से सच्ची बाज़ी जीती।"
        ),
        "poetic_en": (
            "Chewing through fourteen cosmic worlds, Maya swallowed them whole;\n"
            "No clever scheme or mortal force could hold her in control.\n"
            "One yearning heart pressed down the curse and broke her ancient spell,\n"
            "To look on the Beloved complete—and know that all is well."
        ),
        "explanation_hi": "जहाँ सांसारिक शक्ति और बुद्धि हार जाती है, वहाँ ईश्वरीय विरह का सच्चा दर्द ('दरदवंद') चौदह लोकों को निगलने वाली माया को भी पछाड़ देता है।",
        "explanation_en": "Where pride and power collapse before cosmic illusion, sincere spiritual longing ('daradavaṁda') conquers Maya and opens sight of the complete Beloved.",
    },
    {
        "uid": "saami_maya_be_017",
        "sloka_num": 53,
        "orig_sloka_num": 17,
        "sub_section": "Maya (Be)",
        "book_page": 18,
        "pdf_page": 33,
        "variants_note": "gl. माड़हुनि = लोगों; गउं = चक्कर/फेरे; वीसासी = विश्वासी; आकास = नथ/Ether",
        "lines_dev": [
            "माया मोही मनु, मोॻो कियो माड़हुनि खे,",
            "सदा कनि सामी चए, बिना गियान गउं,",
            "परची लधो पांहिंजो, कंहिं वीसासीअ वतनु,",
            "मेटी जनमु मरणु, इसथितु थियो आकास जान।",
        ],
        "lines_roman": [
            "māyā mohī manu, moɠo kiyo māṛahuni khe,",
            "sadā kani sāmī cae, binā giyāna gauṁ,",
            "paracī ladho pāṁhiṁjo, kaṁhiṁ vīsāsīa vatanu,",
            "meṭī janamu maraṇu, isathitu thiyo ākāsa jāna.",
        ],
        "hi": [
            "माया ने मन को मोहकर लोगों को अचेत-मूढ़ बना दिया,",
            "सामी कहते हैं, बिना ज्ञान के वे सदा व्यर्थ के चक्कर काटते रहते हैं,",
            "पर किसी विश्वासी साधक ने परिचय पाकर अपना असली वतन (निज धाम) पा लिया,",
            "जन्म-मरण मिटाकर वह आकाश की तरह अचल और शांत हो गया।",
        ],
        "en": [
            "Maya charmed the mind and dulled the wits of humankind,",
            "Without wisdom, says Saami, they forever walk in aimless circles,",
            "Yet some trusting seeker came home and found his native country,",
            "Erasing birth and death to stay unmoved like boundless ether.",
        ],
        "poetic_hi": (
            "माया ने मन मोहकर लोगों को नासमझ कर दिया,\n"
            "बिन ज्ञान वे सदा ही व्यर्थ के चक्कर काटते रहे;\n"
            "पर किसी विश्वासी ने पहचानकर अपना वतन पाया—\n"
            "जनम-मरण मिटा सामी गगन सा अडिग टिक रहा रे।"
        ),
        "poetic_en": (
            "Enchanting minds, Maya left people dull and wandering wide,\n"
            "Turning forever round the wheel without a lamp to guide.\n"
            "One trusting seeker recognized his true ancestral shore,\n"
            "Erased both birth and death, and stands like sky forevermore."
        ),
        "explanation_hi": "आत्मा का असली 'वतन' (घर) जन्म-मरण के परे है। जब विश्वासी साधक ज्ञान द्वारा वहाँ पहुँचता है, तो वह आकाशवत् निर्विकार और स्थिर हो जाता है।",
        "explanation_en": "Without insight, life turns into endless circling. Trust and awakening lead the faithful seeker back to the soul's native sky-like homeland beyond rebirth.",
    },
    {
        "uid": "saami_maya_be_018",
        "sloka_num": 54,
        "orig_sloka_num": 18,
        "sub_section": "Maya (Be)",
        "book_page": 18,
        "pdf_page": 33,
        "variants_note": "gl. अॾोही = निष्पाप/दोषरहित; ॿोधु = ज्ञान; बोही = समझता/चेतता",
        "lines_dev": [
            "माया सभ मोही, खलक़ पांहिंजी ख़ियाल सां,",
            "भुलाई भगवंत कों, दोहु करे दोही,",
            "सामी बचियो को साध संगि, आशिक़ु अॾोही,",
            "ॿोधु रूपु बोही, खपती जंहिं ख़ामोश मौन।",
        ],
        "lines_roman": [
            "māyā sabha mohī, khalaqa pāṁhiṁjī khiyāla sāṁ,",
            "bhulāī bhagavaṁta koṁ, dohu kare dohī,",
            "sāmī baciyo ko sādha saṁgi, āśiqu aɗohī,",
            "ɓodhu rūpu bohī, khapatī jaṁhiṁ khāmośa mauna.",
        ],
        "hi": [
            "माया ने अपने कल्पना-जाल से सारी सृष्टि को मोहित कर लिया,",
            "भगवान से भुलाकर वह दोषयुक्त जीवों से अनर्थ कराती है,",
            "सामी कहते हैं, साधु-संग से कोई निर्दोष प्रेमी ही बच पाया,",
            "जिसने ज्ञान-स्वरूप को पहचानकर ख़ामोश मौन में अहंकार को मिटा दिया।",
        ],
        "en": [
            "With her imagined web Maya bewitched all of creation,",
            "Diverting souls from God, she leads the erring into blame,",
            "Only some blameless lover in saintly company escaped, says Saami,",
            "Awakening to pure Wisdom where clamor melts in silent stillness.",
        ],
        "poetic_hi": (
            "अपने ख़यालों से माया ने सारी सृष्टि मोह ली,\n"
            "भगवान भुलाकर दोषी मन से अनर्थ कराती गई;\n"
            "साधु-संग से कोई निर्दोष आशिक़ ही बचा सामी—\n"
            "ज्ञान-रूप बूझकर गहरे मौन में अहं गँवा गई।"
        ),
        "poetic_en": (
            "With nets of thought Maya bewitched each creature on the earth,\n"
            "Turning the straying heart from God to fault and shadowed worth.\n"
            "One spotless lover in saintly grace escaped the restless din—\n"
            "Awake to wisdom's quiet form, dissolved in peace within."
        ),
        "explanation_hi": "सबसे बड़ा 'दोष' ईश्वर को भूल जाना है। संत-संगत में मिला निष्कलंक प्रेमी वाद-विवाद के बजाय 'ख़ामोश मौन' में आत्म-बोध का अनुभव करता है।",
        "explanation_en": "Forgetfulness of the Divine is the root error. In holy company, the guileless lover discovers living awareness inside deep, unshaken silence.",
    },
    {
        "uid": "saami_maya_be_019",
        "sloka_num": 55,
        "orig_sloka_num": 19,
        "sub_section": "Maya (Be)",
        "book_page": 19,
        "pdf_page": 34,
        "variants_note": "vivid image of unseen plunges ('ग़ैब जा गोता') & vision of the Eternal ('अनेती')",
        "lines_dev": [
            "माया मुंझाई, विधा जीअ वहण में,",
            "सामी सभु खे ग़ैब जा, गोता खाराई,",
            "को परेमी लंघी पारि पियो, मन खे मनाई,",
            "ॾिनो जाॻाई, ॾिठो जंहिं अनेती।",
        ],
        "lines_roman": [
            "māyā muṁjhāī, vidhā jīa vahaṇa meṁ,",
            "sāmī sabhu khe ġaiba jā, gotā khārāī,",
            "ko paremī laṁghī pāri piyo, mana khe manāī,",
            "ɗino jāɠāī, ɗiṭho jaṁhiṁ anetī.",
        ],
        "hi": [
            "माया ने जीवों को उलझाकर भव-प्रवाह में डाल दिया,",
            "सामी कहते हैं, वह सबको अदृश्य अनिश्चितताओं के गोते खिलाती है,",
            "कोई प्रेमी अपने मन को समझा-मनाकर पार उतर गया,",
            "सतगुरु ने उसे जगा दिया और उसने उस अविनाशी अनंत को देख लिया।",
        ],
        "en": [
            "Bewildering souls, Maya cast them into the rushing stream,",
            "Making everyone swallow sudden plunges into the unseen, says Saami,",
            "Yet some lover coaxed his own mind across to the farther shore,",
            "Awakened by grace to gaze upon the Eternal One.",
        ],
        "poetic_hi": (
            "जीवों को उलझाकर माया ने धारा में बहा दिया,\n"
            "सामी! अँधेरे भँवरों के गोते सबको खिलवा दिया;\n"
            "पर किसी प्रेमी ने मन को मनाकर पार छलांग लगाई—\n"
            "जाग उठा वह और उस अखंड अनंत का दर्शन पाया।"
        ),
        "poetic_en": (
            "Tangling the crowd, Maya hurled them into the roaring tide,\n"
            "Where unseen currents pull them down with nothing clear beside.\n"
            "One lover tamed his willful mind and reached the distant bank—\n"
            "Roused from the dark to see the Eternal where no shadow sank."
        ),
        "explanation_hi": "मन से लड़ाई नहीं, बल्कि विवेक से उसे 'मनाना' और शांत करना ही पार उतरने की कला है। जाग्रत दृष्टि में जीवन की अस्थिरता के भीतर ही सनातन सत्य दिखता है।",
        "explanation_en": "Mastery comes less from fighting the mind than winning it over to truth. Awakened gently, the seeker beholds the Eternal behind life's unpredictable plunges.",
    },
    {
        "uid": "saami_maya_be_020",
        "sloka_num": 56,
        "orig_sloka_num": 20,
        "sub_section": "Maya (Be)",
        "book_page": 19,
        "pdf_page": 34,
        "variants_note": "paired with #21 on restoring primordial Self-heritage",
        "lines_dev": [
            "माया मुंझाई, मोॻो कियो माड़हुनि खे,",
            "पाणु पांहिंजो पाण में, वेठा विञाई,",
            "सामी लधो कंहिं सूरमे, साधूअ जी साई,",
            "वतो सो पाई, जो असलु हो आदि जो।",
        ],
        "lines_roman": [
            "māyā muṁjhāī, moɠo kiyo māṛahuni khe,",
            "pāṇu pāṁhiṁjo pāṇa meṁ, veṭhā viñāī,",
            "sāmī ladho kaṁhiṁ sūrame, sādhūa jī sāī,",
            "vato so pāī, jo asalu ho ādi jo.",
        ],
        "hi": [
            "माया ने लोगों को उलझाकर मूढ़ और बेसुध बना दिया,",
            "वे अपने ही भीतर अपने आप को खोए बैठे हैं,",
            "सामी कहते हैं, किसी शूरवीर ने साधु की छत्रछाया (कृपा) पा ली,",
            "और फिर से वही प्राप्त कर लिया जो आदि से उसका वास्तविक स्वरूप था।",
        ],
        "en": [
            "Confusing them, Maya dulled the minds of folk everywhere,",
            "Seated inside themselves, they lose their very own Self,",
            "Yet some brave hero found the shelter of a saint, says Saami,",
            "And regained what had always been his true primordial nature.",
        ],
        "poetic_hi": (
            "माया ने लोगों की बुद्धि उलझा मूढ़ बनाई,\n"
            "अपने ही भीतर आपा खोकर दुनिया बैठी अघाई;\n"
            "किसी शूरवीर ने साधु का पावन साया पा लिया—\n"
            "आदि से जो अपना असल था, वही पुनः पा लिया भाई।"
        ),
        "poetic_en": (
            "Maya tangled people's wits and turned them dull and blind,\n"
            "Losing themselves inside themselves, leaving their truth behind.\n"
            "One valiant hero found the shade a true saint gladly lends—\n"
            "And claimed again his primal home where wandering always ends."
        ),
        "explanation_hi": "आत्म-ज्ञान किसी नई वस्तु का निर्माण नहीं है, बल्कि जो 'आदि से असल' अपना स्वभाव है, संत की कृपा से उसे पुनः प्राप्त कर लेना है।",
        "explanation_en": "Realization does not create something foreign—it recovers the original heritage that belonged to the soul from the very beginning.",
    },
    {
        "uid": "saami_maya_be_021",
        "sloka_num": 57,
        "orig_sloka_num": 21,
        "sub_section": "Maya (Be)",
        "book_page": 19,
        "pdf_page": 34,
        "variants_note": "gl. उजलाई = चमकाकर/स्वच्छ करके",
        "lines_dev": [
            "माया मुंझाई, मोॻो कियो माड़हुनि खे,",
            "पाणु पांहिंजो पाण में, वेठा विञाई,",
            "सामी लधो कंहिं सूरमे, साधूअ जी साई,",
            "अंदरु उजलाई, माणी सुखु सरूप जो।",
        ],
        "lines_roman": [
            "māyā muṁjhāī, moɠo kiyo māṛahuni khe,",
            "pāṇu pāṁhiṁjo pāṇa meṁ, veṭhā viñāī,",
            "sāmī ladho kaṁhiṁ sūrame, sādhūa jī sāī,",
            "aṁdaru ujalāī, māṇī sukhu sarūpa jo.",
        ],
        "hi": [
            "माया ने लोगों को उलझाकर मूढ़ बना दिया,",
            "वे अपने ही भीतर स्वयं को गँवाए बैठे हैं,",
            "सामी कहते हैं, किसी शूरवीर ने साधु की शरण पा ली,",
            "और अपना अंतःकरण चमकाकर निज स्वरूप का सच्चा सुख भोगा।",
        ],
        "en": [
            "Bewildering them, Maya dulled the minds of folk everywhere,",
            "Seated inside themselves, they forfeit their own true Self,",
            "Yet some brave hero found a saint's protection, says Saami,",
            "And brightening his inner heart, tasted the bliss of true Being.",
        ],
        "poetic_hi": (
            "माया के फेर में लोग हुए बेसुध और अचेत,\n"
            "भीतर का आपा भूलकर सूना छोड़ दिया खेत;\n"
            "किसी शूरवीर को साधु की जो छांव मिली—\n"
            "अंतर उजला कर सामी स्वरूप-सुख से जुड़ा नेह।"
        ),
        "poetic_en": (
            "Bewitched by illusion's maze, folk lose their inner spark,\n"
            "Forfeiting their rightful Self while dwelling in the dark.\n"
            "One hero gained a saint's retreat and polished clean his heart—\n"
            "To savor joy of the true Self that never can depart."
        ),
        "explanation_hi": "ज्यों-ज्यों संत-संग में अंतःकरण का मैल साफ होता है ('अंदरु उजलाई'), त्यों-त्यों बाहरी सुखों की निर्भरता समाप्त होती है और सहज आत्म-सुख प्रकट होता है।",
        "explanation_en": "As saintly grace polishes the inner mirror clean, borrowed pleasures lose their pull and the quiet bliss of one's true nature shines freely.",
    },
    {
        "uid": "saami_maya_be_022",
        "sloka_num": 58,
        "orig_sloka_num": 22,
        "sub_section": "Maya (Be)",
        "book_page": 20,
        "pdf_page": 35,
        "variants_note": "subtle metaphor of extinguishing the fever of 'mine' vs 'other'",
        "lines_dev": [
            "माया मनाली, काई जीअ ख़ुआरु थिया,",
            "पवनि भव सागर में, सामी सदाई,",
            "विरले कंहिं गुरमुख खे, अलख में आई,",
            "पांहिंजी पराई, ताप मेटी तदरूपु थियो।",
        ],
        "lines_roman": [
            "māyā manālī, kāī jīa khuāru thiyā,",
            "pavani bhava sāgara meṁ, sāmī sadāī,",
            "virale kaṁhiṁ guramukha khe, alakha meṁ āī,",
            "pāṁhiṁjī parāī, tāpa meṭī tadarūpu thiyo.",
        ],
        "hi": [
            "मोहिनी-मनभावनी माया के वश में कितने ही जीव दुखी व व्यथित हुए,",
            "सामी कहते हैं, वे निरंतर भवसागर में गिरते रहते हैं,",
            "पर किसी विरले गुरमुख को अलख (अगोचर) में स्थिति मिल गई,",
            "और 'अपना-पराया' का ताप मिटाकर वह परम के साथ एकरूप हो गया।",
        ],
        "en": [
            "Seduced by Maya's charm, countless souls came to ruin,",
            "Falling forever inside the ocean of becoming, says Saami,",
            "Yet some rare Gurmukh entered into the Imperceptible,",
            "And erasing the fever of 'mine' and 'other', became One with Truth.",
        ],
        "poetic_hi": (
            "मन लुभाती माया में पड़कर जीव बड़े बेहाल हुए,\n"
            "सामी! सदा भवसागर की लहरों में डाल दिए;\n"
            "कोई विरला गुरमुख ही अलख में जा ठहरा—\n"
            "'अपना-पराया' ताप मिटाकर प्रभु-एकरूप हुआ रे।"
        ),
        "poetic_en": (
            "Charmed by enticing Maya, souls stumble worn and spent,\n"
            "Forever plunged in churning seas where shifting waves are sent.\n"
            "One rare Gurmukh came to rest inside the Unseen grace—\n"
            "And cooled the fever of 'mine' and 'theirs' in One timeless embrace."
        ),
        "explanation_hi": "'अपना' और 'पराया' का भेद ही सबसे बड़ा मानसिक ताप है। अलख का अनुभव होते ही वह द्वंद्व शांत हो जाता है और जीव एकरूपता पाता है।",
        "explanation_en": "Dividing the world into 'mine' and 'other' keeps the mind feverish. In awareness of the Imperceptible, that fever cools into undivided union.",
    },
    {
        "uid": "saami_maya_be_023",
        "sloka_num": 59,
        "orig_sloka_num": 23,
        "sub_section": "Maya (Be)",
        "book_page": 20,
        "pdf_page": 35,
        "variants_note": "gl. घर में घरु = देह रूपी घर में आदि आत्म-धाम",
        "lines_dev": [
            "माया मित्रु बणी, मोही मारे सभु खे,",
            "रोले पांहिंजे राज में, सदा साणु खणी,",
            "सामी बचियो को सूरमो, साधूअ जी सरणी,",
            "घर में घरु ॾसी, अचलु ॾिठो जंहिं आदि जो।",
        ],
        "lines_roman": [
            "māyā mitru baṇī, mohī māre sabhu khe,",
            "role pāṁhiṁje rāja meṁ, sadā sāṇu khaṇī,",
            "sāmī baciyo ko sūramo, sādhūa jī saraṇī,",
            "ghara meṁ gharu ɗasī, acalu ɗiṭho jaṁhiṁ ādi jo.",
        ],
        "hi": [
            "माया मित्र बनकर सबको मोहती और मारती है,",
            "वह सबको सदा साथ लिए अपने राज में भटकाती रहती है,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की शरण में बच पाया,",
            "जिसने इस घर (देह) के भीतर ही उस अचल आदि घर (आत्म-धाम) को देख लिया।",
        ],
        "en": [
            "Posing as a friend, Maya charms and slays every soul,",
            "Leading all with her, she keeps them roaming inside her realm,",
            "Only some brave hero escaped in a saint's refuge, says Saami—",
            "Discovering inside this house the unmoving primordial Home.",
        ],
        "poetic_hi": (
            "दोस्त का वेश धरकर माया सबको मोह-मारती है,\n"
            "अपने राज में साथ लिए दर-दर भटकाती है;\n"
            "कोई शूरवीर ही बचा सामी साधु की शरण पाकर—\n"
            "इस तन-घर के भीतर ही उसने अचल आदि-धाम पाया।"
        ),
        "poetic_en": (
            "Wearing the smile of a close friend, Maya strikes all who cling,\n"
            "Keeping them wandering round the court where she is crowned as king.\n"
            "One hero fled inside the peace a saint's shelter provides—\n"
            "And found inside this house of clay where the First Home abides."
        ),
        "explanation_hi": "माया शत्रु बनकर नहीं बल्कि 'मित्र' के वेश में आती है—इसलिए पहचान पाना कठिन होता है। 'घर में घरु' अर्थात् इसी देह के भीतर अचल आत्म-निवास को देखना ही वास्तविक मुक्ति है।",
        "explanation_en": "Maya's sharpest disguise is friendship. Safe in a saint's refuge, the rare hero sees past her charm and finds the unmoving primordial Home inside this very house.",
    },
    {
        "uid": "saami_maya_be_024",
        "sloka_num": 60,
        "orig_sloka_num": 24,
        "sub_section": "Maya (Be)",
        "book_page": 20,
        "pdf_page": 35,
        "variants_note": "gl. सारु = सच्चा; अनेती = द्वैत/भेद रहित (अभेद)",
        "lines_dev": [
            "माया माउ बणी, मोही मुसाई सभु खे,",
            "सामी खसी सारु धनु, खूह में विझी खणी,",
            "कइसु गुमु गियान सां, कंहिं हरिजन हठु हणी,",
            "घर में घरु ॾसी, ॾिठो जंहिं अनेती।",
        ],
        "lines_roman": [
            "māyā māu baṇī, mohī musāī sabhu khe,",
            "sāmī khasī sāru dhanu, khūha meṁ vijhī khaṇī,",
            "kaisu gumu giyāna sāṁ, kaṁhiṁ harijana haṭhu haṇī,",
            "ghara meṁ gharu ɗasī, ɗiṭho jaṁhiṁ anetī.",
        ],
        "hi": [
            "माता का रूप धरकर माया ने सबको मोहा और ठगकर लूट लिया,",
            "सामी कहते हैं, सच्चा आत्म-धन छीनकर उसने सबको कुएँ में गिरा दिया,",
            "किसी हरिजन ने हठ छोड़कर ज्ञान से उसे मिटा दिया,",
            "और इस घर के भीतर ही घर देखकर उस अभेद अनंत का दर्शन किया।",
        ],
        "en": [
            "Posing as a tender mother, Maya charmed and robbed everyone,",
            "Snatching away the true wealth, says Saami, she threw all down a well,",
            "Yet some servant of Hari struck down ego and dissolved her by wisdom,",
            "Seeing the Home within the house and beholding undivided Truth.",
        ],
        "poetic_hi": (
            "माँ का रूप धर माया ने सबको मोह और लूटा,\n"
            "सच्चा धन छीन सामी गहरे कुएँ में जा डाला;\n"
            "किसी हरिजन ने हठ त्याग ज्ञान से उसे मिटाया—\n"
            "घर के भीतर घर देख उसने अभेद सत्य पाया।"
        ),
        "poetic_en": (
            "Wearing a mother's gentle face, Maya robbed every soul,\n"
            "Stole the true wealth and threw them down into a darkened hole.\n"
            "One servant of the Lord struck pride and broke her by clear light,\n"
            "To find the Home within the house and undivided sight."
        ),
        "explanation_hi": "पिछले श्लोक में 'मित्र' और यहाँ 'माता'—सामी दिखाते हैं कि ममता कितनी कोमल दिखकर भी सच्चे आत्म-धन को लूट लेती है। निर्मल ज्ञान से ही 'अनेती' (अभेद सत्य) प्रकट होता है।",
        "explanation_en": "After posing as a friend, Maya appears as a doting mother—proof that even tender attachment can rob the soul of its real treasure. Wisdom unveils undivided truth inside.",
    },
]
