#!/usr/bin/env python3
"""Batch 5.2c: Avidya (Alif) #49-57 + Avidya (Be) #1-18 (27 slokas).

Source: san_0570.pdf pp.68-76 (book pp.53-61).
Visually proofed from high-resolution scans; #49-57 complete Avidya (Alif)
(excl. deferred faded #31 & #40).
"""
from __future__ import annotations

CHAPTER_ID = "avidya"
CHAPTER_UID = "saami_ang_06_avidya"

CHAPTER_META_OVERRIDE = {
    "title": "अविदिया प्रकरण 1: हीअ कंहिं लाई आहे, अविदिया ॾाइणि जीअ खे",
    "theme": "अविद्या, अज्ञान-भ्रम और विवेक-जागृति (भाग 1, अलिफ़ 1–57 व बे 1–18)",
    "theme_en": "Avidya, Nescience and Awakening of Discernment (Part 1, Alif #1–57 & Be #1–18)",
    "source_ref": "san_0570 Part 1, book pp. 37–61 (PDF pp. 52–76), Avidya (Alif #1–57 excl. #31/#40, Be #1–18)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अविदिया अलिफ़ 1–57 व बे 1–18)\n"
        "1. **विद्या और अविद्या का द्वंद्व (अलिफ़ 49–57)**: जैसे पानी आग को बुझाता है और सूर्य अंधेरे को दूर करता है, वैसे ही आत्म-विद्या अविद्या के ताप को तुरंत शांत कर देती है। कुसंगत गड्ढे में डुबोती है, जबकि सत्संगत जीव को निज स्वरूप के रंग में रंग देती है।\n"
        "2. **अविदिया (बे 1–18)**: लोभ के लड्डू, चौरासी योनियों के भ्रमण और कल्पना की कटखनी कुतिया के रूपकों द्वारा सामी चेतावनी देते हैं कि बिना वैराग्य-विवेक के अविद्या का अंत नहीं मिलता—किंतु सतगुरु से मिले 'सिरोपाव' और 'एक-अद्वैत' बोध से हर भय मिट जाता है।"
    ),
}

SLOKAS: list[dict] = [
    # ---- Avidya (Alif) #49-57 (sloka_num 47..55) ----
    {
        "uid": "saami_avidya_alif_049",
        "sloka_num": 47,
        "orig_sloka_num": 49,
        "sub_section": "Avidya (Alif)",
        "book_page": 53,
        "pdf_page": 68,
        "variants_note": "gl. 1=ईश्वर, 2=सेवा/दिलबर; var. असीरु (को), जीव (गिया)",
        "lines_dev": [
            "अविदिया जो उपाउ, कोनही आतम गियान री,",
            "रिझी करि परतीति सां, सामी सुध समाउ,",
            "बझी ईशरा जीअ जो, कढु दिल मों दुइआ भाउ,",
            "अहिड़ो दिलबर दाउ, मोटी ईंदो कीनकी।",
        ],
        "lines_roman": [
            "avidiyā jo upāu, konahī ātama giyāna rī,",
            "rijhī kari paratīti sāṁ, sāmī sudha samāu,",
            "bajhī īśarā jīa jo, kaḍhu dila moṁ duiā bhāu,",
            "ahiṛo dilabara dāu, moṭī īṁdo kīnakī.",
        ],
        "hi": [
            "आत्म-ज्ञान के बिना अविद्या को दूर करने का कोई दूसरा उपाय नहीं है,",
            "सामी कहते हैं, श्रद्धा-विश्वास से प्रसन्न होकर शुद्ध समत्व में समा जाओ,",
            "जीव पर ईश्वर की कृपा समझकर हृदय से द्वैत-भाव बाहर निकाल दो—",
            "प्रियतम से मिलन का ऐसा अवसर फिर लौटकर नहीं आएगा।",
        ],
        "en": [
            "There is no cure for ignorance other than Self-knowledge,",
            "Gladly enter pure poise with steadfast trust, says Saami,",
            "Recognize God's hand in the soul and cast duality out of the heart—",
            "Such a chance to meet the Beloved never comes circling back.",
        ],
        "poetic_hi": (
            "आतम-ज्ञान बिना अविद्या का कोई उपाय नहीं,\n"
            "श्रद्धा से रीझ सामी शुद्ध समभाव में समा जा;\n"
            "ईश्वर की मर्ज़ी समझ दिल से द्वैत निकाल फेंक—\n"
            "दिलबर से मिलन का यह अवसर फिर न हाथ आएगा।"
        ),
        "poetic_en": (
            "No cure for nescience stands outside the knowing of the Self;\n"
            "Enter clean poise with willing trust, put reckoning on the shelf.\n"
            "Cast out division from the heart and feel God's presence near—\n"
            "So sweet a chance to meet the Dear will not return next year."
        ),
        "explanation_hi": "अविद्या का एकमात्र उपचार आत्म-ज्ञान है। मनुष्य-जन्म में मिला यह अवसर अनमोल है—द्वैत-भाव छोड़कर अभी समत्व में प्रवेश कर लो।",
        "explanation_en": "Self-knowledge is the sole remedy for ignorance. Seize this rare chance before it slips away without returning.",
    },
    {
        "uid": "saami_avidya_alif_050",
        "sloka_num": 48,
        "orig_sloka_num": 50,
        "sub_section": "Avidya (Alif)",
        "book_page": 53,
        "pdf_page": 68,
        "variants_note": "classic Vidya-vs-Avidya simile: water puts out fire, sun reveals all things",
        "lines_dev": [
            "विदिया विञाई, अविदिया ॾुख अंदर जो,",
            "जीअं पाणी बाह खे, बारिख बुझाई,",
            "सूरजु लकाई, सभ पदारथ पधरा।",
        ],
        "lines_roman": [
            "vidiyā viñāī, avidiyā ɗukha aṁdara jo,",
            "jīaṁ pāṇī bāha khe, bārikha bujhāī,",
            "sūraju lakāī, sabha padāratha padharā.",
        ],
        "hi": [
            "आत्म-विद्या भीतर के अविद्या-जनित दुख को उसी क्षण मिटा देती है,",
            "जैसे वर्षा का पानी धधकती आग को तुरंत बुझा देता है,",
            "और सूर्य के उगते ही (अंधेरा छिप जाता है और) सब पदार्थ स्पष्ट दिखने लगते हैं।",
        ],
        "en": [
            "Wisdom extinguishes the inner sorrow born of ignorance,",
            "Just as falling rain swiftly quenches a raging fire,",
            "And as the rising sun reveals every object plainly in the light.",
        ],
        "poetic_hi": (
            "विद्या भीतर के अविद्या-दुख को पल में मिटा दे,\n"
            "जैसे बारिश का पानी जलती आग बुझा दे;\n"
            "सूरज उगते ही सब वस्तुएँ साफ़ चमक उठती हैं!"
        ),
        "poetic_en": (
            "True wisdom ends the inner ache that ignorance had bred,\n"
            "Just as cool rain puts out a fire wherever sparks had spread—\n"
            "And sunrise lays the whole wide world clear-lit before our tread."
        ),
        "explanation_hi": "विद्या से अविद्या को युद्ध नहीं करना पड़ता—जैसे बारिश से आग बुझती है और सूर्योदय से अँधेरा मिटता है, वैसे ही ज्ञान प्रकट होते ही अज्ञान समाप्त हो जाता है।",
        "explanation_en": "Wisdom never wrestles with ignorance—it dispels it as effortlessly as rain douses flame and sunrise unveils a dark room.",
    },
    {
        "uid": "saami_avidya_alif_051",
        "sloka_num": 49,
        "orig_sloka_num": 51,
        "sub_section": "Avidya (Alif)",
        "book_page": 53,
        "pdf_page": 68,
        "variants_note": "gl. सफ़ाई = पाण मुरादो/स्वच्छता; राई = ज़र्रा; सरह सीर = गहरी धारा; var. रही (को)",
        "lines_dev": [
            "विदिया विञाई, अविदिया सभ अंदर जी,",
            "सूरजु आबो सर थी, थी सुत सफ़ाई,",
            "जाॻी जॻ सुपने जो, रहियो न राई,",
            "सामी समाई, बूंद वञी सरह सीर में।",
        ],
        "lines_roman": [
            "vidiyā viñāī, avidiyā sabha aṁdara jī,",
            "sūraju ābo sara thī, thī suta saphāī,",
            "jāɠī jaɠa supane jo, rahiyo na rāī,",
            "sāmī samāī, būṁda vañī saraha sīra meṁ.",
        ],
        "hi": [
            "आत्म-विद्या भीतर की समूची अविद्या को दूर कर देती है,",
            "जब ज्ञान-सूर्य का तेज उगा तो स्वतः ही परम निर्मलता छा गई,",
            "जागने पर स्वप्न-जगत की एक राई (कण) भी शेष न रही,",
            "सामी कहते हैं, जैसे बूँद गहरी विशाल धारा में समा जाए, जीव एक हो गया।",
        ],
        "en": [
            "Wisdom dissolves every trace of inner ignorance,",
            "When the sun's brilliance broke through, effortless purity shone,",
            "Waking, not a mustard-seed of the dream-world remained—",
            "And like a drop merging into the deep river, says Saami, it vanished in One.",
        ],
        "poetic_hi": (
            "विद्या ने भीतर की सारी अविद्या मिटा दी,\n"
            "ज्ञान-सूरज उगते ही सहज सफ़ाई छा गई;\n"
            "जागने पर सपने का जग राई भर न रहा—\n"
            "सामी! बूँद गहरी धारा में जाकर समा गई!"
        ),
        "poetic_en": (
            "Wisdom cleared out every shred of darkness from the breast;\n"
            "When sunrise glowed across the sky, pure stillness came to rest.\n"
            "Not a grain of the dream-world stayed behind before the dawn—\n"
            "The drop slipped down the roaring stream, completely merged and gone."
        ),
        "explanation_hi": "'बूंद वञी सरह सीर में'—अद्वैत का मधुरतम समापन! जागृति के बाद अहं रूपी बूँद अलग नहीं रहती बल्कि अनंत धारा में लीन हो जाती है।",
        "explanation_en": "Not even a speck of the dream survives sunrise; the separate drop dissolves gladly into the deep stream of infinite Being.",
    },
    {
        "uid": "saami_avidya_alif_052",
        "sloka_num": 50,
        "orig_sloka_num": 52,
        "sub_section": "Avidya (Alif)",
        "book_page": 54,
        "pdf_page": 69,
        "variants_note": "gl. चुकाई = ख़त्म की; सियाई = अंधेरा/कालिमा; boatman metaphor for the Satguru",
        "lines_dev": [
            "अविदिया सां आई, बेड़ी कपर मुंहं में,",
            "अची मरदु मलाह थियो, सामी सहाई,",
            "तंहिं ॾिनी वंझ वीसाह जा, लड़ मों लंघाई,",
            "चिंता चुकाई, सियाई अंदर जी।",
        ],
        "lines_roman": [
            "avidiyā sāṁ āī, beṛī kapara muṁhaṁ meṁ,",
            "acī maradu malāha thiyo, sāmī sahāī,",
            "taṁhiṁ ɗinī vaṁjha vīsāha jā, laṛa moṁ laṁghāī,",
            "ciṁtā cukāī, siyāī aṁdara jī.",
        ],
        "hi": [
            "अविद्या के कारण मेरी जीवन-नौका भँवर व खतरनाक चट्टानों के मुँह में आ फँसी,",
            "तब सामी के सहायक होकर वे वीर नाविक (सतगुरु) स्वयं आ पहुँचे,",
            "विश्वास का बाँस-चप्पू थमाकर उन्होंने कठिन धारा से पार लगा दिया,",
            "और मेरे अंतर्मन की सारी चिंता व अंधकार (कालिमा) मिटा दिया।",
        ],
        "en": [
            "Through ignorance my boat drifted straight toward jagged cliffs,",
            "Then a fearless Boatman arrived as Saami's faithful helper,",
            "Putting the pole of trust in my hand, He steered me past the storm,",
            "Ending every worry and clearing the darkness inside.",
        ],
        "poetic_hi": (
            "अविद्या में नाव मेरी भँवर-कगार जा फँसी थी,\n"
            "तब वीर मल्लाह बन सामी के गुरुदेव आ गए;\n"
            "विश्वास का चप्पू दे धार से पार उतार दिया—\n"
            "भीतर की सारी चिंता और कालिमा मिटा गए!"
        ),
        "poetic_en": (
            "Ignorance drove my drifting boat straight to the cliff's sharp jaw,\n"
            "When a bold Boatman stepped aboard to guide against the flaw.\n"
            "Placing the oar of steady trust, He ferried me safe past—\n"
            "Wiping worry and dark shadows cleanly out at last."
        ),
        "explanation_hi": "'वंझ वीसाह जा' (विश्वास का चप्पू)! जीवन-नौका जब संकट में घिरी हो तब सतगुरु केवल उपदेश नहीं देते, स्वयं मल्लाह बनकर पार उतारते हैं।",
        "explanation_en": "When ignorance drives the craft toward sharp rocks, the Satguru boards as Boatman, handing over the sturdy oar of trust.",
    },
    {
        "uid": "saami_avidya_alif_053",
        "sloka_num": 51,
        "orig_sloka_num": 53,
        "sub_section": "Avidya (Alif)",
        "book_page": 54,
        "pdf_page": 69,
        "variants_note": "vivid imagery of eating sugar-cane ('गुड़ गंडो') vs husk ('मुशकी कुशकी')",
        "lines_dev": [
            "हदियूं गुर चंदो, भॻो भूत भरम जो,",
            "रहियो न रतीअ जेतिरो, सामी कलप कंदो,",
            "पाई सुखु सरूप जो, थीड़ो मनु मंदो,",
            "खाई गुड़ गंडो, मुशकी कुशकी कीनकी।",
        ],
        "lines_roman": [
            "hadiyūṁ gura caṁdo, bhaɠo bhūta bharama jo,",
            "rahiyo na ratīa jetiro, sāmī kalapa kaṁdo,",
            "pāī sukhu sarūpa jo, thīṛo manu maṁdo,",
            "khāī guṛa gaṁḍo, muśakī kuśakī kīnakī.",
        ],
        "hi": [
            "जब गुरु-चंद्र का हृदय में उदय हुआ तो भ्रम का भूत भाग खड़ा हुआ,",
            "सामी कहते हैं, कल्पना का काँटा रत्ती भर भी शेष न रहा,",
            "निज स्वरूप का सुख पाकर चंचल मन शांत-शीतल हो गया—",
            "अब मीठा गन्ना (आत्म-रस) पाकर वह सूखी-रूखी छाल (विषय) नहीं खाता।",
        ],
        "en": [
            "When the moon of the Guru shone, the ghost of error fled,",
            "Not a speck of fantasy's thorn stayed behind, says Saami,",
            "Tasting the bliss of true Being, the restless mind grew calm—",
            "Feasting on sweet sugarcane, it touches dry husk no more.",
        ],
        "poetic_hi": (
            "गुरु-चाँद के उगते ही भ्रम का भूत भाग गया,\n"
            "सामी! कल्पना का काँटा रत्ती भर न रह गया;\n"
            "स्वरूप-सुख पाकर चंचल मन शांत-धीर हुआ—\n"
            "मीठा गन्ना चखकर अब सूखे छिलके कौन चबाए?"
        ),
        "poetic_en": (
            "As the Guru's cool moon rose, error's ghost took flight;\n"
            "Not a splinter of dark fancy stayed before the light.\n"
            "Steeped in the bliss of true Being, the hurried mind grew still—\n"
            "Tasting sweet sugarcane, who craves dry husks upon the hill?"
        ),
        "explanation_hi": "जब तक असली मीठा रस नहीं मिला, मन सूखे विषयों के छिलके चबाता है। गुरु-चंद्र के उदय पर वैराग्य ज़बरदस्ती नहीं, सहज स्वाद-परिवर्तन बन जाता है।",
        "explanation_en": "Renunciation is effortless once a higher sweetness is tasted: nobody chews dry husks after finding fresh sugarcane.",
    },
    {
        "uid": "saami_avidya_alif_054",
        "sloka_num": 52,
        "orig_sloka_num": 54,
        "sub_section": "Avidya (Alif)",
        "book_page": 54,
        "pdf_page": 69,
        "variants_note": "gl. सोउतु = आत्मा; var. बारी (को); 'ॾिओ बारियो घर में' = lamp lit inside",
        "lines_dev": [
            "सुपने में हिक सोउतु, गुरुअ लखायो गियान सां,",
            "ॾिओ बारियो घर में, भॻो अविदिया भूत,",
            "परची में परची रहियो, महबती मज़बूत,",
            "सिरु ॾिनी ताबूत, संसे री सामी चए।",
        ],
        "lines_roman": [
            "supane meṁ hika soutu, gurua lakhāyo giyāna sāṁ,",
            "ɗiyo bāriyo ghara meṁ, bhaɠo avidiyā bhūta,",
            "paracī meṁ paracī rahiyo, mahabatī mazabūta,",
            "siru ɗinī tābūta, saṁse rī sāmī cae.",
        ],
        "hi": [
            "स्वप्न के बीच भी गुरु ने ज्ञान से एकमात्र आत्मा को पहचानने योग्य दिखा दिया,",
            "घर (हृदय) के भीतर दीपक जलाया तो अविद्या का भूत भाग गया,",
            "दृढ़ प्रेमी अपने ही आत्मानुभव में रच-बसकर स्थिर हो गया,",
            "सामी कहते हैं, बिना किसी संशय के उसने अहं को ताबूत में सौंप (मिटा) दिया।",
        ],
        "en": [
            "Even inside the dream, the Guru revealed the one living Self,",
            "Lighting a lamp within the house, the ghost of ignorance fled;",
            "Steady in love, the devotee stayed deeply attuned within—",
            "And laid ego in its coffin without a trace of doubt, says Saami.",
        ],
        "poetic_hi": (
            "सपने में ही गुरु ने एक आत्मा साफ़ लखा दी,\n"
            "भीतर घर में दीया जलाते ही अविद्या-भूत भागी;\n"
            "दृढ़ प्रेमी निज अनुभव में पक्का जम बैठा—\n"
            "बिन संशय अहं को ताबूत सौंप सामी जाग उठा!"
        ),
        "poetic_en": (
            "Even inside the dream, the Guru unveiled the one pure Soul;\n"
            "Lighting the lamp inside the house made phantom shadows roll.\n"
            "Steadfast in love, the faithful heart stayed rooted deep within—\n"
            "Burying ego without a doubt where all false tales begin."
        ),
        "explanation_hi": "'ॾिओ बारियो घर में'—भीतर ज्ञान का एक छोटा दीया जलाना ही सदियों के अविद्या-भूत को भगाने और अहंकार को विदा करने के लिए पर्याप्त है।",
        "explanation_en": "Kindling one small lamp within the house drives out the ghost of ignorance and lays ego quietly to rest.",
    },
    {
        "uid": "saami_avidya_alif_055",
        "sloka_num": 53,
        "orig_sloka_num": 55,
        "sub_section": "Avidya (Alif)",
        "book_page": 55,
        "pdf_page": 70,
        "variants_note": "gl. दोसु = दोस्त/प्रियतम; लीन = विलीन; मुंझाइ = मन की उलझन/कल्पना",
        "lines_dev": [
            "हिमत सां हरिजन, दरसु ॾेखारियो दोस जो,",
            "ॾिसी मुंहं महबूब जो, खुल्या सभु बंधन,",
            "पलक मंझि पूरा थिया, सभिनी साधन,",
            "अविदिया रची मन, सा मन मंझाइं लीन थी।",
        ],
        "lines_roman": [
            "himata sāṁ harijana, darasu ɗekhāriyo dosa jo,",
            "ɗisī muṁhaṁ mahabūba jo, khulyā sabhu baṁdhana,",
            "palaka maṁjhi pūrā thiyā, sabhinī sādhana,",
            "avidiyā racī mana, sā mana maṁjhāiṁ līna thī.",
        ],
        "hi": [
            "सच्चे साहस से हरिजन (गुरु) ने प्रियतम मित्र का दर्शन करा दिया,",
            "महबूब का मुखड़ा देखते ही सारे बंधन एक साथ खुल गए,",
            "पल भर में सभी साधनाएँ पूर्णता को प्राप्त हो गईं,",
            "और मन से रची हुई अविद्या अपने ही उलझे मन में विलीन हो गई।",
        ],
        "en": [
            "With fearless grace the servant of Hari showed the Friend's face,",
            "At the sight of the Beloved, every single bond fell open,",
            "In a heartbeat all spiritual practices reached fulfillment—",
            "And mind-made ignorance dissolved straight back into the mind.",
        ],
        "poetic_hi": (
            "हिम्मत से हरिजन ने उस परम मित्र का दरस दिखाया,\n"
            "महबूब का मुख देखते ही हर बंधन खुल गया;\n"
            "पल भर में सभी साधनाएँ पूरी हुईं सामी—\n"
            "मन की रची अविद्या मन ही में लीन हो गई!"
        ),
        "poetic_en": (
            "Boldly the Lord's true servant opened the Beloved's sight,\n"
            "And at one glimpse of that dear Face, every knot turned light.\n"
            "All striving reached completion inside a single blink—\n"
            "As mind-made nescience slipped away back into quiet peace."
        ),
        "explanation_hi": "जब प्रियतम का प्रत्यक्ष दर्शन होता है, तो सारी अपूर्ण साधनाएँ एक पल में पूरी हो जाती हैं और अविद्या बिना किसी संघर्ष के उसी मन में लीन हो जाती है जहाँ से उठी थी।",
        "explanation_en": "One glimpse of the Beloved completes every practice instantaneously and folds mind-made ignorance back into quietness.",
    },
    {
        "uid": "saami_avidya_alif_056",
        "sloka_num": 54,
        "orig_sloka_num": 56,
        "sub_section": "Avidya (Alif)",
        "book_page": 55,
        "pdf_page": 70,
        "variants_note": "gl. दर (गिया, को); मोन (गियानी); कुसंगति vs सतसंगति",
        "lines_dev": [
            "अविदिया मंझि अड़ियो, सो विदिया लायो वात सां,",
            "कुसंगत वधो भउ में, सतसंगत करे चढ़ियो,",
            "मन अतीओ मन कों, सो मंझेई मन वड़ियो,",
            "सामी अण घड़ियो, अहिड़ो घाटु अजीब जो।",
        ],
        "lines_roman": [
            "avidiyā maṁjhi aṛiyo, so vidiyā lāyo vāta sāṁ,",
            "kusaṁgata vadho bhau meṁ, satasaṁgata kare caṛhiyo,",
            "mana atīo mana koṁ, so maṁjheī mana vaṛiyo,",
            "sāmī aṇa ghaṛiyo, ahiṛo ghāṭu ajība jo.",
        ],
        "hi": [
            "जो अविद्या में फँस गया था, वह सच्ची बात के द्वारा विद्या से जुड़ गया,",
            "कुसंगति में उसका भय बढ़ता गया, पर सत्संगति के सहारे वह ऊपर चढ़ गया,",
            "मन को पार करके वह उसी शांत मन (आत्म-चेतना) के भीतर उतर गया—",
            "सामी कहते हैं, उस अद्भुत स्वामी की बनावट ऐसी निराली व अगम्य है!",
        ],
        "en": [
            "He who stood trapped in ignorance turned to wisdom through true words,",
            "In bad company his fear grew heavy; in saintly company he climbed above,",
            "Passing beyond the mind, he entered deep inside pure Awareness—",
            "So wondrous and un-carved, says Saami, is the Beloved's design!",
        ],
        "poetic_hi": (
            "जो अविद्या में अटका था वह विद्या के संग आ गया,\n"
            "कुसंग में भय बढ़ा, पर सत्संग से शिखर चढ़ गया;\n"
            "मन को लाँघकर वह अपने अंतर ही समा गया—\n"
            "सामी! अद्भुत स्वामी का ऐसा अनगढ़ ढंग रहा!"
        ),
        "poetic_en": (
            "Snared in nescience, he found wisdom through one honest word;\n"
            "Ill company bred dread, yet saints lifted him like a bird.\n"
            "Stepping beyond the busy mind, he entered quiet grace—\n"
            "So wondrous is the Beloved's un-fashioned dwelling place!"
        ),
        "explanation_hi": "कुसंग और सत्संग का सीधा प्रभाव हमारे भीतर दिखता है—कुसंग भय बढ़ाता है, सत्संग मन को शांत कर अद्वैत तक ऊपर उठाता है।",
        "explanation_en": "Company shapes destiny: bad company magnifies fear, while holy company lifts attention straight beyond the restless mind.",
    },
    {
        "uid": "saami_avidya_alif_057",
        "sloka_num": 55,
        "orig_sloka_num": 57,
        "sub_section": "Avidya (Alif)",
        "book_page": 55,
        "pdf_page": 70,
        "variants_note": "completes Avidya (Alif) #1-57; iconic cloth-dye simile ('लोई रची रंग में')",
        "lines_dev": [
            "अविदिया गप गतो, सो विदिया लायो दॻ सां,",
            "कुसंगत ॿोड़ियो खूह में, सतसंगत सां निकतो,",
            "दुइकु वियो मन मों, थियो मनु अचतो,",
            "सामी अें रतो, जीअं लोई रची रंग में।",
        ],
        "lines_roman": [
            "avidiyā gapa gato, so vidiyā lāyo daɠa sāṁ,",
            "kusaṁgata ɓoṛiyo khūha meṁ, satasaṁgata sāṁ nikato,",
            "duiku viyo mana moṁ, thiyo manu acato,",
            "sāmī aiṁ rato, jīaṁ loī racī raṁga meṁ.",
        ],
        "hi": [
            "जो अविद्या की गहरी दलदल में धँस गया था, वह मार्ग पाकर विद्या से जुड़ गया,",
            "कुसंगत ने उसे कुएँ में डुबोया था, पर सत्संगत के सहारे वह बाहर निकल आया,",
            "उसके मन से द्वैत मिट गया और मन पूर्णतः स्वच्छ-निर्मल (अचित) हो गया—",
            "सामी कहते हैं, वह यूँ रंग गया जैसे सफ़ेद कंबल गहरे रंग में रच-बस जाए।",
        ],
        "en": [
            "He who sank in ignorance's bog found the road to wisdom,",
            "Bad company drowned him in a well; holy company drew him out,",
            "Duality vanished from his heart, turning the mind bright and pure—",
            "Dyed through and through, says Saami, like a blanket soaked in deep color.",
        ],
        "poetic_hi": (
            "अविद्या की दलदल से निकल वह विद्या-पथ पर आया,\n"
            "कुसंग ने कुएँ में डुबोया, सत्संग ने बाहर लाया;\n"
            "द्वैत मन से गया और मन बिल्कुल निर्मल हुआ—\n"
            "सामी! यूँ रंगा जैसे लोई ने पक्का रंग पाया!"
        ),
        "poetic_en": (
            "Pulled from ignorance's mire, he joined true wisdom's way;\n"
            "Bad company drowned him deep—saints lifted him to day.\n"
            "Duality slipped out and left the mind clean, clear, and bright—\n"
            "Steeped deep, says Saami, like wool drinking crimson dye at night."
        ),
        "explanation_hi": "अविदिया (अलिफ़) के अंतिम श्लोक में लोई (कंबल) का रूपक अद्भुत है—सच्चे रंग में एक बार रंगे जाने के बाद द्वैत का दाग़ फिर नहीं चढ़ता।",
        "explanation_en": "Closing Avidya (Alif), Saami chooses a weaver's image: once soaked in true wisdom like wool in dye, duality never stains the mind again.",
    },
    # ---- Avidya (Be) #1-18 (sloka_num 56..73) ----
    {
        "uid": "saami_avidya_be_001",
        "sloka_num": 56,
        "orig_sloka_num": 1,
        "sub_section": "Avidya (Be)",
        "book_page": 56,
        "pdf_page": 71,
        "variants_note": "opens Avidya (Be); echoes 'लालच के लड्डू'",
        "lines_dev": [
            "अविदिया भुलायो, सामी सभ जीअनि खे,",
            "लालच जी लधूंअ ते, आतमु भुलायो,",
            "सही करे को सूरमो, जो घुमी घरि आयो,",
            "पंहिंजो परायो, ख़ियालु सते ख़ामोश थियो।",
        ],
        "lines_roman": [
            "avidiyā bhulāyo, sāmī sabha jīani khe,",
            "lālaca jī ladhūṁa te, ātamu bhulāyo,",
            "sahī kare ko sūramo, jo ghumī ghari āyo,",
            "paṁhiṁjo parāyo, khiyālu sate khāmośa thiyo.",
        ],
        "hi": [
            "सामी कहते हैं, अविद्या ने सभी जीवों को भुला दिया,",
            "लालच के लड्डू पर रीझकर उन्होंने अपनी आत्मा ही भुला दी,",
            "कोई शूरवीर ही सही पहचान करके घूमते हुए अपने घर लौट आया,",
            "और 'अपना-पराया' के ख़याल को सदा के लिए शांत व ख़ामोश कर दिया।",
        ],
        "en": [
            "Ignorance led every single soul astray, says Saami,",
            "Tempted by sweet-balls of greed, they forgot the Self inside,",
            "Only some brave hero saw clearly and wandered back home—",
            "Quieting forever the thought of 'mine' and 'someone else's'.",
        ],
        "poetic_hi": (
            "अविद्या ने सब जीवों को सामी खूब भुलाया,\n"
            "लालच के लड्डू पर रीझ आतम-धन बिसराया;\n"
            "कोई सूरमा सही जान लौट अपने घर आया—\n"
            "'मेरा-तेरा' ख़याल सदा को शांत कर पाया!"
        ),
        "poetic_en": (
            "Ignorance swept every soul down roads where none belong;\n"
            "Sold for a sweet-ball of greed, they lost the Self's bright song.\n"
            "One hero spotted truth at last and came back through the door—\n"
            "Silencing thoughts of 'mine' and 'theirs' forevermore."
        ),
        "explanation_hi": "'पंहिंजो परायो ख़ियालु ख़ामोश थियो'—घर लौटने का प्रमाण यह है कि भीतर से अपना-पराया का शोर समाप्त होकर सहज मौन उतर आता है।",
        "explanation_en": "The clearest sign of arriving home is silence—the loud divide between 'mine' and 'other' simply stops speaking.",
    },
    {
        "uid": "saami_avidya_be_002",
        "sloka_num": 57,
        "orig_sloka_num": 2,
        "sub_section": "Avidya (Be)",
        "book_page": 56,
        "pdf_page": 71,
        "variants_note": "gl. अनीत = समूचे/समस्त; उलिरेख = दलील; एकैक = एक ही एक",
        "lines_dev": [
            "अविदिया जीअ अनेक, विधा वाच वहण में,",
            "गोता खाइनि कुटंब जा, बिन वैराग विवेक,",
            "सामी जाणी सभ में, करे अनीत उलिरेक,",
            "हिरदे रखी एकैक, मोजां करे मुकतियूं।",
        ],
        "lines_roman": [
            "avidiyā jīa aneka, vidhā vāca vahaṇa meṁ,",
            "gotā khāini kuṭaṁba jā, bina vairāga viveka,",
            "sāmī jāṇī sabha meṁ, kare anīta ulireka,",
            "hirade rakhī ekaika, mojāṁ kare mukatiyūṁ.",
        ],
        "hi": [
            "अविद्या ने अनेक जीवों को शब्दों और प्रपंच के प्रवाह में डाल दिया,",
            "वैराग्य और विवेक के बिना वे परिवार-मोह के गोते खाते रहते हैं,",
            "सामी कहते हैं, सबमें एक ही सत्य जानकर विवेकी दलीलें शांत करता है,",
            "और हृदय में अद्वैत ('एकैक') बसाकर मुक्ति की सच्ची मौज भोगता है।",
        ],
        "en": [
            "Ignorance plunged countless souls into streams of empty talk,",
            "Without detachment or discernment they drown in family cares,",
            "Seeing all clearly, says Saami, the wise settle every doubt—",
            "Holding One Alone inside the heart, reveling in freedom.",
        ],
        "poetic_hi": (
            "अनेक जीव अविद्या ने बातों की धार में बहाए,\n"
            "बिन वैराग्य-विवेक परिवार के गोते खाए;\n"
            "सामी! सब में समझकर दलीलें शांत कर लो—\n"
            "हृदय में एक अद्वैत रख मुक्ति की मौज पाओ।"
        ),
        "poetic_en": (
            "Ignorance swept a host of souls through noise of hollow speech,\n"
            "Drowning in kin without restraint or clear discernment's reach.\n"
            "Yet seeing whole, the wise let every tangled argument cease—\n"
            "Keeping the One inside the heart in liberated peace."
        ),
        "explanation_hi": "'हिरदे रखी एकैक'—बाहरी जिम्मेदारियों से भागने की नहीं, बल्कि भीतर वैराग्य और विवेक के साथ एक ही परमात्मा को बसाने की शिक्षा सामी देते हैं।",
        "explanation_en": "Detachment paired with insight keeps the seeker buoyant amid family waves, anchored steadily in One Alone.",
    },
    {
        "uid": "saami_avidya_be_003",
        "sloka_num": 58,
        "orig_sloka_num": 3,
        "sub_section": "Avidya (Be)",
        "book_page": 56,
        "pdf_page": 71,
        "variants_note": "vivid imagery: eternal spring ('सदा बाग़ बहार')",
        "lines_dev": [
            "अविदिया जीअ अपार, लोड़े लहरा किया,",
            "नाना जूणि जनम में, मुकती खाइनि मार,",
            "लंघी चढ़िया लख ते, साधूजन सचार,",
            "सदा बाग़ बहार, सामी रहनि सियाउ में।",
        ],
        "lines_roman": [
            "avidiyā jīa apāra, loṛe laharā kiyā,",
            "nānā jūṇi janama meṁ, mukatī khāini māra,",
            "laṁghī caṛhiyā lakha te, sādhūjana sacāra,",
            "sadā bāġa bahāra, sāmī rahani siyāu meṁ.",
        ],
        "hi": [
            "अविद्या ने अनगिनत जीवों को लहरों में उछाल-गिराकर दुखी किया,",
            "नाना योनियों के जन्मों में वे मुक्ति से वंचित होकर मार खाते हैं,",
            "सत्यनिष्ठ साधुजन इस सागर को पार कर अलख लक्ष्य पर जा चढ़े,",
            "सामी कहते हैं, वे अपने सहज स्वभाव में सदा वसंत-बहार में रहते हैं।",
        ],
        "en": [
            "Ignorance tossed countless souls across relentless waves,",
            "Through varied births they take hard blows, cut off from release,",
            "Yet truthful saints crossed over to ascend the Unseen Goal—",
            "Dwelling forever, says Saami, in the spring-garden of quiet poise.",
        ],
        "poetic_hi": (
            "अनगिनत जीव अविद्या की लहरों में उछले,\n"
            "नाना योनियों में मुक्ति बिन ठोकर खाते चले;\n"
            "सच्चे साधु पार निकल अलख शिखर चढ़ गए—\n"
            "सामी! सहज स्वभाव के सदा बहार बाग़ रहे।"
        ),
        "poetic_en": (
            "Ignorance flung uncounted lives across the churning tide,\n"
            "Bruised through birth on birth with freedom nowhere near beside.\n"
            "True saints crossed cleanly over to the Unseen peak serene—\n"
            "Where spring abides forever in the garden's quiet green."
        ),
        "explanation_hi": "'सदा बाग़ बहार' कोई बाहरी स्वर्ग नहीं बल्कि सहज आत्म-स्वभाव में टिक जाने का बारहमासी आनंद है।",
        "explanation_en": "'Perpetual spring' blossoms right inside the saint's natural poise, untouched by the ups and downs of worldly seasons.",
    },
    {
        "uid": "saami_avidya_be_004",
        "sloka_num": 59,
        "orig_sloka_num": 4,
        "sub_section": "Avidya (Be)",
        "book_page": 57,
        "pdf_page": 72,
        "variants_note": "gl. बणी = रज़ा/भाणा (willing surrender)",
        "lines_dev": [
            "अविदिया जीअ अपार, मुंझाई मोॻा किया,",
            "जाणी जुदा पाण खे, मुकती खाइनि मार,",
            "माणिनि सुखु सरूप जो, साधूजन सचार,",
            "बणी ते हसवार, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "avidiyā jīa apāra, muṁjhāī moɠā kiyā,",
            "jāṇī judā pāṇa khe, mukatī khāini māra,",
            "māṇini sukhu sarūpa jo, sādhūjana sacāra,",
            "baṇī te hasavāra, sadā rahani sāmī cae.",
        ],
        "hi": [
            "अविद्या ने अनगिनत जीवों को उलझाकर मूढ़ बना दिया,",
            "स्वयं को परमात्मा से अलग जानकर वे मुक्ति खोकर मार खाते हैं,",
            "पर सत्यनिष्ठ साधुजन निज स्वरूप का सच्चा सुख भोगते हैं,",
            "सामी कहते हैं, ईश्वर की रज़ा पर सवार होकर वे सदा आनंद में रहते हैं।",
        ],
        "en": [
            "Tangling countless souls, ignorance left them dulled and dazed,",
            "Deeming themselves separate, they lose release and suffer blows,",
            "Yet truthful saints enjoy the happiness of their true Form,",
            "Riding calmly, says Saami, upon the Divine Will forever.",
        ],
        "poetic_hi": (
            "अनगिनत जीव अविद्या ने उलझा मूढ़ बनाए,\n"
            "खुद को जुदा समझ मुक्ति खो चोटें खाए;\n"
            "सच्चे साधु स्वरूप-सुख सदा भोगते सामी—\n"
            "ईश्वर की रज़ा पर सवार मस्त चले जाएँ!"
        ),
        "poetic_en": (
            "Tangled by nescience, countless souls go wandering dull and blind,\n"
            "Bruised by imagining themselves cut off from Truth behind.\n"
            "True saints taste steady happiness inside their own pure Form—\n"
            "Riding calmly on God's will through every passing storm."
        ),
        "explanation_hi": "'बणी ते हसवार' (रज़ा/भाणा पर सवार रहना) सिख-सूफी-वेदांत की साझा उच्चतम अवस्था है—जो घटता है उसे सहज स्वीकारते हुए निज सुख में अचल रहना।",
        "explanation_en": "'Riding on the Divine Will' unites surrender with knowledge: ceasing to argue against the moment restores unbroken inner ease.",
    },
    {
        "uid": "saami_avidya_be_005",
        "sloka_num": 60,
        "orig_sloka_num": 5,
        "sub_section": "Avidya (Be)",
        "book_page": 57,
        "pdf_page": 72,
        "variants_note": "vivid imagery: planting the seed of understanding ('बोधीअ सारियो बिजु')",
        "lines_dev": [
            "अविदिया सभ आजिज, किया जीअ जहान जा,",
            "कसी ख़ाम ख़ियाल सां, दानाही धीरजु,",
            "कोड़िन में कंहिं हिकड़े, बोधीअ सारियो बिजु,",
            "सामी समता सिजु, ॾिठो जंहिं अभेदु थी।",
        ],
        "lines_roman": [
            "avidiyā sabha ājija, kiyā jīa jahāna jā,",
            "kasī khāma khiyāla sāṁ, dānāhī dhīraju,",
            "koṛina meṁ kaṁhiṁ hikaṛe, bodhīa sārio biju,",
            "sāmī samatā siju, ɗiṭho jaṁhiṁ abhedu thī.",
        ],
        "hi": [
            "अविद्या ने जगत के सभी जीवों को असहाय व लाचार बना दिया,",
            "कच्चे ख़यालों से उसने उनकी बुद्धिमानी और धैर्य हर लिया,",
            "करोड़ों में किसी एक ने ही विवेक-बोध का सच्चा बीज बोया—",
            "और अभेद होकर, सामी कहते हैं, उसने समता के सूर्य का दर्शन किया।",
        ],
        "en": [
            "Ignorance left every creature in the world helpless and frail,",
            "Stealing wisdom and patience with raw, unsteady thoughts,",
            "Yet one in millions tended well the living seed of insight,",
            "And growing undivided, says Saami, beheld the sun of equipoise.",
        ],
        "poetic_hi": (
            "अविद्या ने सारे जग को लाचार बना दिया,\n"
            "कच्चे ख़यालों से विवेक और धीरज हर लिया;\n"
            "करोड़ों में किसी एक ने ही बोध का बीज सँभाला—\n"
            "अभेद होकर सामी समता-सूरज देख लिया!"
        ),
        "poetic_en": (
            "Ignorance made all creatures weak beneath its restless sway,\n"
            "Robbing both wisdom and calm poise with raw thoughts every day.\n"
            "One soul in millions kept alive the quiet seed of light—\n"
            "And undivided, saw the sun of evenness shine bright."
        ),
        "explanation_hi": "'समता सिजु' (समता का सूर्य) तभी उगता है जब कच्चे ख़यालों के बीच हम बोध का एक छोटा बीज सँभालकर सींचते हैं।",
        "explanation_en": "Protecting even one small seed of clarity amid raw chatter ripens into the undivided sunlight of equanimity.",
    },
    {
        "uid": "saami_avidya_be_006",
        "sloka_num": 61,
        "orig_sloka_num": 6,
        "sub_section": "Avidya (Be)",
        "book_page": 57,
        "pdf_page": 72,
        "variants_note": "gl. उचामी = ढकी हुई; पिरलाउ = पुकार/खोज; दूर = मौज",
        "lines_dev": [
            "अविदिया करे अंधेरु, आछामी आतम कला,",
            "लधो लिव सचीअ सां, कंहिं पिरलाई पीरु,",
            "जंहिंके ॾिनी सतिगुरूअ, सामी समुझ सवेरु,",
            "ती निरप निरोपेरु, माणी दौर दरस जी।",
        ],
        "lines_roman": [
            "avidiyā kare aṁdheru, āchāmī ātama kalā,",
            "ladho liva sacīa sāṁ, kaṁhiṁ piralāī pīru,",
            "jaṁhiṁke ɗinī satigurūa, sāmī samujha saveru,",
            "tī nirapa niroperu, māṇī daura darasa jī.",
        ],
        "hi": [
            "अविद्या घोर अंधेरा करके आत्मा की कला (तेज) को ढक देती है,",
            "सच्ची लिव के साथ किसी खोजी ने सच्चे मार्गदर्शक को पा लिया,",
            "जिसे, सामी कहते हैं, सतगुरु ने समझ की सुनहरी सुबह (सवेरा) दे दी—",
            "वह निडर और अबाध राजा बनकर प्रभु-दर्शन के आनंद-उत्सव भोगता है।",
        ],
        "en": [
            "Spreading deep darkness, ignorance hides the glory of the Self,",
            "Only some seeker with true longing traced out the Master's step,",
            "Given by the true Guru, says Saami, the bright dawn of understanding—",
            "Unobstructed as a sovereign, he tastes the rapture of Divine sight.",
        ],
        "poetic_hi": (
            "घना अँधेरा फैला अविद्या आतम-कला ढकती है,\n"
            "सच्ची लिव से कोई खोजी गुरु के पद चुनता है;\n"
            "सतगुरु ने जिसे समझ का उजाला सवेरा दिया—\n"
            "सामी! बेख़ौफ़ राजा बन दरस की मौज लूटता है!"
        ),
        "poetic_en": (
            "Spreading heavy night, dark nescience hides the soul's bright art;\n"
            "One yearning tracker traced the Guide with steady, honest heart.\n"
            "Blessed with the morning dawn of wit from the true Guru's grace—\n"
            "He reigns unhindered in the joy of the Beloved's face."
        ),
        "explanation_hi": "'समुझ सवेरु'—अविद्या की रात कितनी भी गहरी हो, सतगुरु से मिली समझ की एक किरण आते ही भीतर अबाध सवेरा हो जाता है।",
        "explanation_en": "However thick ignorance's midnight, one ray of Guru-given dawn ('samujha saveru') restores complete inner freedom.",
    },
    {
        "uid": "saami_avidya_be_007",
        "sloka_num": 62,
        "orig_sloka_num": 7,
        "sub_section": "Avidya (Be)",
        "book_page": 58,
        "pdf_page": 73,
        "variants_note": "vivid image of cracking the pot of illusion ('भॻी भरम घड़ी')",
        "lines_dev": [
            "अविदिया मंझि अड़ी, पिया सभ जीअ जहान जा,",
            "मरनि मति मरम रे, रातियूं ॾींहं रड़ी,",
            "कंहिं सुजाॻी सूरमे, भॻी भरम घड़ी,",
            "चेतन चिता चढ़ी, सुख समियो सामी चए।",
        ],
        "lines_roman": [
            "avidiyā maṁjhi aṛī, piyā sabha jīa jahāna jā,",
            "marani mati marama re, rātiyūṁ ɗīṁhaṁ raṛī,",
            "kaṁhiṁ sujāɠī sūrame, bhaɠī bharama ghaṛī,",
            "cetana citā caṛhī, sukha samiyo sāmī cae.",
        ],
        "hi": [
            "जगत के सभी जीव अविद्या में अटककर गिर पड़े,",
            "मर्म-बुद्धि के बिना वे दिन-रात रोते-चिल्लाते मर जाते हैं,",
            "किसी जागे हुए शूरवीर ने भ्रम का वह मिट्टी का घड़ा फोड़ डाला,",
            "और, सामी कहते हैं, चेतन-आकाश पर चढ़कर परम सुख में समा गया।",
        ],
        "en": [
            "Snagged in ignorance, all creatures of the world fell low,",
            "Without discernment they cry aloud day and night until death,",
            "Yet some awakened hero shattered the earthen pot of illusion—",
            "And ascending to pure awareness, says Saami, merged in peace.",
        ],
        "poetic_hi": (
            "अविद्या में अटककर सब जीव गिरते रहे,\n"
            "बिन मर्म रात-दिन चिल्लाते मरते रहे;\n"
            "किसी जागे शूरवीर ने भरम का घड़ा फोड़ डाला—\n"
            "चेतन नभ पर चढ़ सामी परम सुख में समाया रे!"
        ),
        "poetic_en": (
            "Caught fast inside dark ignorance, all creatures stumbled down,\n"
            "Crying aloud both night and day without a clue to drown.\n"
            "One waking hero broke the clay jar where the shadows hid—\n"
            "Rising to pure awareness, safe inside peace amid."
        ),
        "explanation_hi": "भ्रम का घड़ा ('भरम घड़ी') फूटते ही जैसे भीतर-बाहर का आकाश एक हो जाता है, वैसे ही शूरवीर साधक चेतन सुख में समा जाता है।",
        "explanation_en": "Break the brittle pot of illusion and trapped sky immediately rejoins the boundless sky.",
    },
    {
        "uid": "saami_avidya_be_008",
        "sloka_num": 63,
        "orig_sloka_num": 8,
        "sub_section": "Avidya (Be)",
        "book_page": 58,
        "pdf_page": 73,
        "variants_note": "gl. आकाश/आस्थान; लतकी = नटखट/निःप्रपंच; अटकी = उलझी; shattering 'ममता जी मटकी'",
        "lines_dev": [
            "अविदिया मंझि अटकी, पिया जीअ जहान जा,",
            "मरनि मति मरम रे, भोंदूअ जान भटकी,",
            "सामी भॻी कंहिं सूरमे, ममता जी मटकी,",
            "लतकी मंझि लटकी, सहजी रहियो सरूप जी।",
        ],
        "lines_roman": [
            "avidiyā maṁjhi aṭakī, piyā jīa jahāna jā,",
            "marani mati marama re, bhoṁdūa jāna bhaṭakī,",
            "sāmī bhaɠī kaṁhiṁ sūrame, mamatā jī maṭakī,",
            "latakī maṁjhi laṭakī, sahajī rahiyo sarūpa jī.",
        ],
        "hi": [
            "जगत के जीव अविद्या में अटककर फँस गए,",
            "विवेक-मर्म के बिना वे भोले-भोंदू की तरह भटक-भटककर मर जाते हैं,",
            "सामी कहते हैं, किसी शूरवीर ने 'ममता' की मटकी ही फोड़ दी—",
            "और सब झंझटों से मुक्त होकर सहज ही अपने स्वरूप के आस्थान में टिक गया।",
        ],
        "en": [
            "Stuck inside ignorance, the souls of the world fell low,",
            "Wandering witlessly like dupes, they perish without insight,",
            "Yet some brave hero smashed the clay pot of 'my own', says Saami—",
            "Resting freely inside the effortless seat of true Being.",
        ],
        "poetic_hi": (
            "अविद्या में अटक सब जीव भटकते रहे,\n"
            "बिन मर्म भोंदू से राह खोज मरते रहे;\n"
            "सामी! किसी शूरवीर ने ममता की मटकी फोड़ दी—\n"
            "सब झंझट मिटे, सहज अपने रूप में टिक गया!"
        ),
        "poetic_en": (
            "Stuck deep inside dark ignorance, the world went turning blind,\n"
            "Wandering like bewildered fools with nothing clear to find.\n"
            "One valiant hero smashed the jar of clinging and 'my own'—\n"
            "Resting with easy grace upon the Self's immortal throne."
        ),
        "explanation_hi": "'ममता जी मटकी' (मेरापन की मटकी) जब तक साबूत रहती है, जीवन उसी में क़ैद रहता है; उसे तोड़ते ही सहज आत्म-स्थिति प्रकट हो जाती है।",
        "explanation_en": "Shattering the clay jar of possessiveness ('mamatā') frees the soul to settle effortlessly inside its natural home.",
    },
    {
        "uid": "saami_avidya_be_009",
        "sloka_num": 64,
        "orig_sloka_num": 9,
        "sub_section": "Avidya (Be)",
        "book_page": 58,
        "pdf_page": 73,
        "variants_note": "gl. ओड़ी = प्यासी; सति नहीं = नहीं है; echoes rope-snake & desert mirage",
        "lines_dev": [
            "करे ओड़ी ओड़ी, अविदिया नित अंधनि खे,",
            "मिरग तिरसना जे जल में, बेड़ी जिन ॿोड़ी,",
            "सामी ॾिनी कंहिं साध संगि, नांगु नांहिं लूड़ी,",
            "सती जंहिं जोड़ी, इसथित रहे आकास जान।",
        ],
        "lines_roman": [
            "kare oṛī oṛī, avidiyā nita aṁdhani khe,",
            "miraga tirasanā je jala meṁ, beṛī jina ɓoṛī,",
            "sāmī ɗinī kaṁhiṁ sādha saṁgi, nāṁgu nāṁhiṁ lūṛī,",
            "satī jaṁhiṁ joṛī, isathita rahe ākāsa jāna.",
        ],
        "hi": [
            "अविद्या अंधे जीवों को नित्य प्यासा-प्यासा कहकर भटकाती रहती है,",
            "जिन्होंने मृगतृष्णा के झूठे जल में ही अपनी जीवन-नौका डुबो दी,",
            "सामी कहते हैं, साधु-संग ने जिसे दिखा दिया कि 'साँप नहीं, रस्सी है'—",
            "वह सत्य में जुड़कर आकाश की भाँति सदा अडिग और निर्लिप्त रहता है।",
        ],
        "en": [
            "Ignorance keeps the blind crying 'thirst, thirst!' every day,",
            "Those who sank their very boat inside mirage-water,",
            "Yet saintly fellowship showed one soul: 'it's no snake—just a rope!'",
            "Anchored in Truth, says Saami, he stays unshaken like the sky.",
        ],
        "poetic_hi": (
            "अंधों को अविद्या नित 'प्यासा-प्यासा' चिल्लाए,\n"
            "मृगतृष्णा के जल में वे अपनी नाव डुबो जाएँ;\n"
            "साधु-संग ने जिसे बता दिया—'साँप नहीं, रस्सी है!'—\n"
            "सत्य से जुड़ सामी आकाश सा अचल टिक जाए।"
        ),
        "poetic_en": (
            "Ignorance keeps the sightless crying 'parched!' through every mile,\n"
            "Sinking their own vessel deep in mirage all the while.\n"
            "Yet holy company showed one: 'no snake—just twisted twine!'—\n"
            "Anchored in Truth, he stands as calm as skies forever fine."
        ),
        "explanation_hi": "जिस पल साधु-संग स्पष्ट कर देता है कि 'नांगु नांहिं लूड़ी' (साँप नहीं, केवल रस्सी है), उसी पल सारी प्यास और नाव डूबने का डर शांत हो जाता है।",
        "explanation_en": "'No snake—just a rope!' One sentence in saintly company cures both mirage-thirst and the dread of sinking.",
    },
    {
        "uid": "saami_avidya_be_010",
        "sloka_num": 65,
        "orig_sloka_num": 10,
        "sub_section": "Avidya (Be)",
        "book_page": 59,
        "pdf_page": 74,
        "variants_note": "note: faint end of line 4 on p.74 read via rhythm & parallel #11/#12: जाॻी ॾिसे न अनहद",
        "lines_dev": [
            "अविदिया सभु आलमु, मुंझाई मोॻो कियो,",
            "मरी खाइनि मति रे, नाना जूणि जनमु,",
            "कॾी आतम जाणी पाण खे, कॾी महा मधमु,",
            "जाॻी ॾिसनि अनहद, सुहबति जो सामी चए।",
        ],
        "lines_roman": [
            "avidiyā sabhu ālamu, muṁjhāī moɠo kiyo,",
            "marī khāini mati re, nānā jūṇi janamu,",
            "kaɗī ātama jāṇī pāṇa khe, kaɗī mahā madhamu,",
            "jāɠī ɗisani anahada, suhabati jo sāmī cae.",
        ],
        "hi": [
            "अविद्या ने सारे आलम को उलझाकर मूढ़ और बेसुध बना दिया,",
            "मतिहीन होकर लोग मर-मरकर नाना योनियों के जन्म झेलते हैं,",
            "कभी स्वयं को महान आत्मा मान लेते हैं, कभी घोर अधम समझ बैठते हैं—",
            "सामी कहते हैं, संत-सत्संग से जागकर ही उन्हें अनहद सत्य दिखाई देता है।",
        ],
        "en": [
            "Confusing the whole world, ignorance left everyone dull and dazed,",
            "Bereft of wit, they die and take countless varied births;",
            "One moment boasting as the supreme Self, the next sunk low in shame—",
            "Only waking in holy company, says Saami, shows the unstruck Truth.",
        ],
        "poetic_hi": (
            "सारे आलम को अविद्या ने उलझा मूढ़ बनाया,\n"
            "बिन मति नाना योनियों में जीने-मरने आया;\n"
            "कभी खुद को बड़ा ज्ञानी, कभी अधम मान बैठता—\n"
            "सत्संग से जाग सामी अनहद सत्य देख पाया।"
        ),
        "poetic_en": (
            "Tangling the world, dark nescience left folk dazzled in its shade,\n"
            "Cycling through countless shapes of birth with no true peace remade.\n"
            "One hour puffed high with pride, the next collapsed in quiet despair—\n"
            "Till waking in saintly company unveils the Unstruck there."
        ),
        "explanation_hi": "मन कभी अति-अभिमान ('आतम') और कभी हीनता ('अधम') के झूले में झूलता रहता है। संत-संग से जागकर ही इस द्वंद्व के पार अखंड अनहद सत्य दिखता है।",
        "explanation_en": "Oscillating between grandiosity and self-loathing keeps ego alive. Holy company awakens steady awareness beyond both extremes.",
    },
    {
        "uid": "saami_avidya_be_011",
        "sloka_num": 66,
        "orig_sloka_num": 11,
        "sub_section": "Avidya (Be)",
        "book_page": 59,
        "pdf_page": 74,
        "variants_note": "mirrors #10; celebrates Satguru clearing 'भेद भरमु'",
        "lines_dev": [
            "अविदिया सभु आलमु, मुंझाई मोॻो कियो,",
            "पाई पवनि पाणहीं, नाना जूणि जनमु,",
            "विरले कंहिं गुरमुख जो, मिटियो भेदु भरमु,",
            "जंहिंके राह रसु, सामी ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "avidiyā sabhu ālamu, muṁjhāī moɠo kiyo,",
            "pāī pavani pāṇahī, nānā jūṇi janamu,",
            "virale kaṁhiṁ guramukha jo, miṭiyo bhedu bharamu,",
            "jaṁhiṁke rāha rasu, sāmī ɗinī satigurūa.",
        ],
        "hi": [
            "अविद्या ने सारे संसार को उलझाकर मूढ़ बना दिया,",
            "जीव स्वयं ही नाना योनियों के जन्म-चक्कर में जा गिरते हैं,",
            "किसी विरले गुरमुख का ही भेद और भ्रम मिट पाया,",
            "जिसे, सामी कहते हैं, सतगुरु ने सच्चे मार्ग का अमृत-रस प्रदान किया।",
        ],
        "en": [
            "Tangling the whole world, ignorance dulled every mind,",
            "By themselves souls tumble into varied rounds of birth;",
            "Only some rare Gurmukh saw division and doubt vanish—",
            "Given the sweet nectar of the path, says Saami, by the true Guru.",
        ],
        "poetic_hi": (
            "सारे जग को अविद्या ने उलझा मूढ़ किया,\n"
            "आप ही नाना योनियों का बंधन मोल लिया;\n"
            "किसी विरले गुरमुख का ही भेद-भरम मिटा सामी—\n"
            "जिसे सतगुरु ने अपनी राह का अमृत-रस दिया।"
        ),
        "poetic_en": (
            "Bewildering the world, dark nescience turned each wit to stone,\n"
            "So souls dropped into myriad births by choices all their own.\n"
            "One rare Gurmukh watched error and division melt away—\n"
            "Fed the sweet nectar of the path where Guru-light holds sway."
        ),
        "explanation_hi": "मार्ग केवल कठिन त्याग नहीं बल्कि 'राह रसु' (सच्चे पथ की मधुरता) है, जिसे सतगुरु की कृपा होते ही भेद-भ्रम विदा हो जाते हैं।",
        "explanation_en": "The Guru's path is not dry burden—it carries its own sweet taste ('rāha rasu') that dissolves doubt effortlessly.",
    },
    {
        "uid": "saami_avidya_be_012",
        "sloka_num": 67,
        "orig_sloka_num": 12,
        "sub_section": "Avidya (Be)",
        "book_page": 59,
        "pdf_page": 74,
        "variants_note": "gl. तमाम/पूर्ण; संजम = परहेज़/संयम",
        "lines_dev": [
            "अविदिया सभु आलमु, मुंझाई मोॻो कियो,",
            "कंहिं विरले वीसासीअ जो, मिटियो ग़ैरत ग़मु,",
            "जंहिंके ॾसियो सतिगुरूअ, सामी सार संजमु,",
            "दोसत बाझों दमु, खाली कठी कोन को।",
        ],
        "lines_roman": [
            "avidiyā sabhu ālamu, muṁjhāī moɠo kiyo,",
            "kaṁhiṁ virale vīsāsīa jo, miṭiyo ġairata ġamu,",
            "jaṁhiṁke ɗasiyo satigurūa, sāmī sāra saṁjamu,",
            "dosata bājhoṁ damu, khālī kaṭhī kona ko.",
        ],
        "hi": [
            "अविद्या ने सारे संसार को उलझाकर मूढ़ बना दिया,",
            "किसी विरले विश्वासी साधक का ही परायेपन व संकोच का शोक मिटा,",
            "जिसे, सामी कहते हैं, सतगुरु ने संयम और सार-तत्त्व का मार्ग दिखाया—",
            "वह अपने प्रियतम मित्र के बिना एक श्वास भी खाली नहीं गँवाता।",
        ],
        "en": [
            "Bewildering the whole world, ignorance dulled every heart,",
            "Only some rare faithful soul shook off shame and sorrow,",
            "Shown the essence of restraint by the true Guru, says Saami—",
            "He wastes not a single breath empty of the Beloved Friend.",
        ],
        "poetic_hi": (
            "सारे आलम को अविद्या ने उलझा मूढ़ किया,\n"
            "किसी विरले विश्वासी का ही ग़म-संकोच गया;\n"
            "सतगुरु ने जिसे सार-संयम का मार्ग दिखाया—\n"
            "मित्र बिन एक श्वास भी सामी खाली न गँवाया!"
        ),
        "poetic_en": (
            "Tangling the wide world, nescience dulled each waking sight,\n"
            "Yet one rare trusting seeker shed all sorrow and all fright.\n"
            "Taught by the true Guru the discipline of what lasts—\n"
            "He lets no single breath slip empty of the Friend steadfast."
        ),
        "explanation_hi": "सच्चा संयम ('सार संजमु') बाहरी नियम नहीं, बल्कि हर श्वास को प्रियतम की स्मृति से भरा रखना है—एक भी पल व्यर्थ न जाने देना।",
        "explanation_en": "Real self-restraint means spending not one single breath empty of remembrance of the Beloved Friend.",
    },
    {
        "uid": "saami_avidya_be_013",
        "sloka_num": 68,
        "orig_sloka_num": 13,
        "sub_section": "Avidya (Be)",
        "book_page": 60,
        "pdf_page": 75,
        "variants_note": "gl. निरकरम = कर्म-अहं रहित; पूरब पच्छिम = दिशाओं का भेद",
        "lines_dev": [
            "अविदिया सभु आलमु, मुंझाई मोॻो कियो,",
            "पाई पवनि पाणहीं, नाना जूणि जनमु,",
            "सामी बचियो को साध संगि, नेही निर करमु,",
            "पूरबु अऊं पछमु, ॾिसे कोन अकास में।",
        ],
        "lines_roman": [
            "avidiyā sabhu ālamu, muṁjhāī moɠo kiyo,",
            "pāī pavani pāṇahī, nānā jūṇi janamu,",
            "sāmī baciyo ko sādha saṁgi, nehī nira karamu,",
            "pūrabu aūṁ pachamu, ɗise kona akāsa meṁ.",
        ],
        "hi": [
            "अविद्या ने सारे संसार को उलझाकर मूढ़ बना दिया,",
            "जीव स्वयं ही नाना योनियों के जन्म में गिरते रहते हैं,",
            "सामी कहते हैं, साधु-संग में कोई निष्कर्म प्रेमी ही बच निकला—",
            "जिसके लिए खुले आकाश में न पूर्व है और न पश्चिम का कोई भेद! ",
        ],
        "en": [
            "Bewildering the whole world, ignorance dulled every soul,",
            "By themselves creatures tumble through varied forms of birth;",
            "Only some work-free lover saved himself with saints, says Saami—",
            "Seeing neither east nor west anywhere in the open sky.",
        ],
        "poetic_hi": (
            "सारे जग को अविद्या ने उलझा मूढ़ किया,\n"
            "आप ही जीवों ने नाना जन्मों का बोझ लिया;\n"
            "साधु-संग से कोई निष्कर्म प्रेमी ही बचा सामी—\n"
            "खुले गगन में पूर्व-पश्चिम का भेद न उसे दिखा!"
        ),
        "poetic_en": (
            "Tangled in nescience, all the world walks heavy, dim, and slow,\n"
            "Falling through birth on varied birth wherever choices go.\n"
            "One lover free of anxious works stands safe beside the saints—\n"
            "Where neither east nor west divides the sky without constraints."
        ),
        "explanation_hi": "'पूरबु अऊं पछमु ॾिसे कोन अकास में'—सीमाएँ और दिशाएँ मन में हैं; शुद्ध चेतन-आकाश में न कोई पूर्व है न पश्चिम, न संप्रदाय न दीवार।",
        "explanation_en": "East and west belong only to small horizons; inside open sky-awareness, every sectarian boundary evaporates.",
    },
    {
        "uid": "saami_avidya_be_014",
        "sloka_num": 69,
        "orig_sloka_num": 14,
        "sub_section": "Avidya (Be)",
        "book_page": 60,
        "pdf_page": 75,
        "variants_note": "gl. निरगमु = गमन/लक्ष्य से परे; ख़समु = पति/स्वामी",
        "lines_dev": [
            "अविदिया सभु आलमु, मुंझाई मोॻो कियो,",
            "पाई पवनि पाणहीं, नाना जूणि जनमु,",
            "सामी माणे सांति सुखु, को नेही निरगमु,",
            "सदा साणु ख़समु, पूरनु ॾिसे परमातमा।",
        ],
        "lines_roman": [
            "avidiyā sabhu ālamu, muṁjhāī moɠo kiyo,",
            "pāī pavani pāṇahī, nānā jūṇi janamu,",
            "sāmī māṇe sāṁti sukhu, ko nehī niragamu,",
            "sadā sāṇu khasamu, pūranu ɗise paramātamā.",
        ],
        "hi": [
            "अविद्या ने सारे संसार को उलझाकर मूढ़ बना दिया,",
            "जीव स्वयं ही नाना योनियों के जन्म-चक्कर में जा गिरते हैं,",
            "सामी कहते हैं, कोई स्थिर व निर्विकार प्रेमी ही शांति-सुख भोगता है,",
            "जो सदा अपने स्वामी (ख़सम) के संग पूर्ण परमात्मा को प्रत्यक्ष देखता है।",
        ],
        "en": [
            "Confusing the whole world, ignorance dulled every mind,",
            "By themselves beings drop through varied rounds of birth;",
            "Only some still, desireless lover tastes serene joy, says Saami—",
            "Forever beholding the complete Lord right beside him as Husband.",
        ],
        "poetic_hi": (
            "सारे जग को अविद्या ने उलझा मूढ़ किया,\n"
            "नाना जन्मों का बोझ जीवों ने खुद ही लिया;\n"
            "कोई शांत-स्थिर प्रेमी ही सुख लूटे सामी—\n"
            "स्वामी संग सदा पूर्ण परमात्मा को देख लिया!"
        ),
        "poetic_en": (
            "Confusing the whole world, dark nescience left minds dazed and numb,\n"
            "Falling of their own accord through lives that go and come.\n"
            "One unruffled lover tastes calm happiness serene—\n"
            "Always beholding the complete Lord beside him plainly seen."
        ),
        "explanation_hi": "'ख़सम' (स्वामी/पति) का सूफी-भक्ति प्रतीक आत्मा और परमात्मा की अद्वैत निकटता को दिखाता है—वे कहीं दूर नहीं, सदा साथ विद्यमान हैं।",
        "explanation_en": "Seeing the complete Lord forever present as the soul's own Husband turns distant seeking into quiet companionship.",
    },
    {
        "uid": "saami_avidya_be_015",
        "sloka_num": 70,
        "orig_sloka_num": 15,
        "sub_section": "Avidya (Be)",
        "book_page": 60,
        "pdf_page": 75,
        "variants_note": "vivid image of the mind's stubborn donkey ('बिना दर दकी') vs 'प्रीति पकी'",
        "lines_dev": [
            "अविदिया अहमक़ी, मोही छॾी माड़हुनि खे,",
            "जनमनि मरनि पाणहीं, बिना दर दकी,",
            "सामी सती कंहिं सूरमे, परचे पंद थकी,",
            "लाई परीति पकी, माणी सुखु सरूप जो।",
        ],
        "lines_roman": [
            "avidiyā ahamaqī, mohī chaɗī māṛahuni khe,",
            "janamani marani pāṇahī, binā dara dakī,",
            "sāmī satī kaṁhiṁ sūrame, parace paṁda thakī,",
            "lāī parīti pakī, māṇī sukhu sarūpa jo.",
        ],
        "hi": [
            "इस मूर्ख अविद्या ने लोगों को मोहकर छोड़ दिया,",
            "वे बिना किसी धक्के के ही स्वयं जन्म-मरण में धकेले जाते हैं,",
            "सामी कहते हैं, किसी शूरवीर ने भटकते-थकते राह की परीक्षा छोड़ दी,",
            "और पक्की प्रीति लगाकर अपने निज स्वरूप का सच्चा सुख भोगा।",
        ],
        "en": [
            "Foolish ignorance charmed humanity and left them stranded,",
            "Without a single push, they tumble through birth and death;",
            "Yet some brave hero grew weary of wandering trails, says Saami—",
            "And kindling ripened love, savored the bliss of true Being.",
        ],
        "poetic_hi": (
            "मूर्ख अविद्या ने लोगों को मोहकर छोड़ दिया,\n"
            "बिन धक्के ही वे जनम-मरण की राह चल दिए;\n"
            "सामी! किसी शूरवीर ने थककर भटकाव छोड़ा—\n"
            "पक्की प्रीति जोड़ निज स्वरूप का सुख पा लिया!"
        ),
        "poetic_en": (
            "Witless ignorance charmed folk and left them stranded wide,\n"
            "Tumbling through birth and dying with nobody pushing beside.\n"
            "One hero grew tired of long trails and dropped the weary chase—\n"
            "And steeped in ripened love, tasted the Self's eternal grace."
        ),
        "explanation_hi": "थकावट भी कभी-कभी गुरु बन जाती है—जब भटकने का श्रम थक जाता है, तब पक्की प्रीति ('परीति पकी') सीधे स्वरूप-सुख की ओर ले जाती है।",
        "explanation_en": "Even fatigue turns into grace once it ends fruitless wandering and turns the heart toward mature love for the Self.",
    },
    {
        "uid": "saami_avidya_be_016",
        "sloka_num": 71,
        "orig_sloka_num": 16,
        "sub_section": "Avidya (Be)",
        "book_page": 61,
        "pdf_page": 76,
        "variants_note": "bold Sindhi metaphor: 'कलपित कुती चती' (mad biting dog of fantasy!)",
        "lines_dev": [
            "कलपित कुती चती, ॾाढ़ी फाड़े ॾंदरी,",
            "सामी छॾियाईं चन में, खलक़ करे ख़फ़ती,",
            "साबितु रहे सियाउ में, को जोगीसर जुॻती,",
            "गुर जी गमु कती, फती कठी जंहिं फहम सां।",
        ],
        "lines_roman": [
            "kalapita kutī catī, ɗāḍhī phāṛe ɗaṁdarī,",
            "sāmī chaɗiyāīṁ cana meṁ, khalaqa kare khaphatī,",
            "sābitu rahe siyāu meṁ, ko jogīsara juɠatī,",
            "gura jī gamu katī, phatī kaṭhī jaṁhiṁ phahama sāṁ.",
        ],
        "hi": [
            "कल्पना एक बावली, दाँत फाड़ने वाली कटखनी कुतिया जैसी है,",
            "सामी कहते हैं, इसने सृष्टि को विक्षिप्त (ख़फ़ती) करके जंगल में छोड़ दिया,",
            "कोई युक्तिवान महायोगी ही अपने सहज स्वभाव में अटल टिका रहता है,",
            "जिसने गुरु-ज्ञान की धार से और विवेक से उस फंदे-पागलपन को काट डाला।",
        ],
        "en": [
            "Imagination is a rabid, fanged hound that tears and bites,",
            "Driving creation half-mad out in the wild, says Saami;",
            "Only some skillful master yogi stands firm in natural poise—",
            "Cutting away that wild frenzy with Guru-wisdom's edge and wit.",
        ],
        "poetic_hi": (
            "कल्पना बावली कुतिया है, दाँत दिखा काटती,\n"
            "दुनिया को दीवाना कर सामी जंगल में छोड़ती;\n"
            "कोई योगीश्वर ही सहज भाव में अडिग रहा—\n"
            "गुरु-ज्ञान की धार से विवेक संग उस पाश को काटती!"
        ),
        "poetic_en": (
            "Fancy is a rabid hound with snapping teeth and foam,\n"
            "Driving the world distracted far from peace and home.\n"
            "One skilled yogi stays steadfast in calm and natural grace—\n"
            "Cutting that frenzy cleanly with the Guru's blade of wit."
        ),
        "explanation_hi": "'कलपित कुती चती'—सामी का निर्भीक व्यंग्य! बिना लगाम की कल्पना बावली कुतिया की तरह सबको काटकर अशांत करती है; केवल गुरु-विवेक उसे रोक सकता है।",
        "explanation_en": "Comparing unchecked imagination to a rabid dog captures how relentlessly thought-loops tear at human calm until Guru-wisdom intervenes.",
    },
    {
        "uid": "saami_avidya_be_017",
        "sloka_num": 72,
        "orig_sloka_num": 17,
        "sub_section": "Avidya (Be)",
        "book_page": 61,
        "pdf_page": 76,
        "variants_note": "paired with #16; sky-steadfast yogi in holy company",
        "lines_dev": [
            "कलपित कुती चती, कंहिंके छॾे कीनकी,",
            "सामी कियाईं सभ खे, खपाई ख़फ़ती,",
            "इसथिति रहे अकास जान, को जोगीसर जुॻती,",
            "गुर जी गुटती, सती वधी जंहिं साध संगि।",
        ],
        "lines_roman": [
            "kalapita kutī catī, kaṁhiṁke chaɗe kīnakī,",
            "sāmī kiyāīṁ sabha khe, khapāī khaphatī,",
            "isathiti rahe akāsa jāna, ko jogīsara juɠatī,",
            "gura jī guṭatī, satī vadhī jaṁhiṁ sādha saṁgi.",
        ],
        "hi": [
            "कल्पना की यह बावली कुतिया किसी को भी नहीं छोड़ती,",
            "सामी कहते हैं, इसने सबको विक्षिप्त करके खपा डाला,",
            "कोई युक्तिवान महायोगी आकाश की भाँति अचल रहता है,",
            "जिसकी गुरु-प्रदत्त समझ और सत्य-निष्ठा साधु-संग में बढ़ती रहती है।",
        ],
        "en": [
            "This rabid hound of imagination spares no one at all,",
            "Driving all mad until they wear away, says Saami;",
            "Only some skilled master yogi stays still like the open sky—",
            "His Guru-given grasp of Truth growing deeper among saints.",
        ],
        "poetic_hi": (
            "कल्पना की बावली कुतिया किसी को न छोड़े,\n"
            "सामी! सबको पगलाकर दुखों में खपा डाले;\n"
            "कोई योगीश्वर ही गगन सा अडिग रह पाया—\n"
            "सत्संग में जिसकी गुरु-समझ और सच बढ़ता जाए।"
        ),
        "poetic_en": (
            "This rabid hound of fancy spares not a soul in sight,\n"
            "Wearing them down in frantic loops of day and sleepless night.\n"
            "One skilled yogi stays unshaken as the quiet open sky—\n"
            "His Guru-seed of Truth growing stronger where the saints sit by."
        ),
        "explanation_hi": "संत-संगत ('साध संगि') वह सुरक्षित आश्रय है जहाँ कल्पना का पागलपन शांत होता है और गुरु-दी गई समझ लगातार बढ़ती जाती है।",
        "explanation_en": "Fellowship with saints steadily nurtures Guru-given understanding until frantic thought-loops lose all power.",
    },
    {
        "uid": "saami_avidya_be_018",
        "sloka_num": 73,
        "orig_sloka_num": 18,
        "sub_section": "Avidya (Be)",
        "book_page": 61,
        "pdf_page": 76,
        "variants_note": "gl. सरबगति = सर्वव्यापक; echoes Maya (Be) #1",
        "lines_dev": [
            "अविदिया सिंधु जो अंतु, कंहिं पातो कीनकी,",
            "लुड़हिया लोभ लहर में, पीर अमीर महंतु,",
            "लंघी चढ़ियो लख ते, को सुजाॻो संतु,",
            "भेदु बिना भगवंत, सामी ॾिठो जंहिं सरब गति।",
        ],
        "lines_roman": [
            "avidiyā siṁdhu jo aṁtu, kaṁhiṁ pāto kīnakī,",
            "luṛahiyā lobha lahara meṁ, pīra amīra mahaṁtu,",
            "laṁghī caṛhiyo lakha te, ko sujāɠo saṁtu,",
            "bhedu binā bhagavaṁta, sāmī ɗiṭho jaṁhiṁ saraba gati.",
        ],
        "hi": [
            "अविद्या के इस सागर का अंत कोई भी नहीं पा सका,",
            "लोभ की लहर में बड़े-बड़े पीर, अमीर और महंत तक बह गए,",
            "कोई जागा हुआ संत ही पार करके अलख शिखर पर जा चढ़ा,",
            "जिसने, सामी कहते हैं, भेद-रहित होकर सर्वव्यापी भगवान के दर्शन किए।",
        ],
        "en": [
            "No one has ever found the shore of ignorance's sea,",
            "Clerics, nobles, and abbots alike washed off in waves of greed;",
            "Only some awakened saint crossed up to the Unseen Goal—",
            "Beholding, says Saami, God undivided and pervading everything.",
        ],
        "poetic_hi": (
            "अविद्या-सागर का अंत कोई न पा सका,\n"
            "लोभ-लहर में पीर, अमीर, महंत सब बह गया;\n"
            "कोई जागा संत ही पार कर अलख शिखर चढ़ा—\n"
            "सामी! बिन भेद सर्वव्यापक भगवान देख लिया!"
        ),
        "poetic_en": (
            "No traveler has mapped the edge of nescience's deep sea;\n"
            "Clerics, lords, and abbots swept off in greed's fierce glee.\n"
            "One waking saint crossed cleanly up to reach the Unseen height—\n"
            "Seeing God undivided shining through every mortal sight."
        ),
        "explanation_hi": "पदवी (पीर, अमीर, महंत) लोभ की लहर से रक्षा नहीं करती; केवल जागृति ही सर्वव्यापी, भेद-रहित भगवान का साक्षात्कार कराती है।",
        "explanation_en": "Titles—spiritual or royal—give zero immunity against greed. Awake vision alone sees the undivided Divine pervading all.",
    },
]
