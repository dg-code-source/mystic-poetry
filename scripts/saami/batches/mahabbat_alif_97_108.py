#!/usr/bin/env python3
"""Batch 5.9o: Mahabbat (Alif) #97-108 (san_0570.pdf pp.680-683, book pp.171-174, Part 2).

Completes Mahabbat (Alif) #1-108!
12 visually proofed slokas; highlights include finding the Footless One's footprint
(#101-102), the triple 'Aniha lakha aparoksha' suite (#103-105),
sacrificing body like the devoted crane/sati (#106-107), and sugar melting in water (#108).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_alif_097",
        "sloka_num": 97,
        "orig_sloka_num": 97,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 171,
        "pdf_page": 680,
        "variants_note": "Part 2 Mahabbat (Alif) #97",
        "lines_dev": [
            "कारजु कीएं सरे, सामी सिक समझ री,",
            "ईएं चवनि था अलइती, सेखे साख परे,",
            "सदा जंहिंजे जीअ में, महब्बत मचु बरे,",
            "पलक न थियनि परे, सुध शुध सरूप कों।",
        ],
        "lines_roman": [
            "kāraju kīeṁ sare, sāmī sika samajha rī,",
            "īeṁ cavani thā alaītī, sekhe sākha pare,",
            "sadā jaṁhiṁje jīa meṁ, mahabbata macu bare,",
            "palaka na thiyani pare, sudha śudha sarūpa koṁ.",
        ],
        "hi": [
            "चाहत और समझ के बिना, सामी कहते हैं, कोई कार्य कैसे सिद्ध हो?",
            "ऐसा अद्वैत साक्षी-भाव वाले अनोखे संत कहते हैं।",
            "जिसके हृदय में सदा प्रेम की अलाव जलती रहती है,",
            "वह शुद्ध आत्म-स्वरूप से एक पल के लिए भी दूर नहीं होता।",
        ],
        "en": [
            "How can the task succeed, says Saami, without longing and insight?",
            "So testify the rare seers standing far beyond all bounds.",
            "Whose heart forever tends a roaring bonfire of devotion,",
            "Never drifts a single blink away from the spotless Self.",
        ],
        "poetic_hi": (
            "चाहत-समझ बिन काज कैसे होवे पूर्ण आज,\n"
            "साक्षी-परे वे संत कहते यही गूढ़ राज़;\n"
            "जिसके भीतर नित्य जले प्रेम का पावन दाव—\n"
            "एक पलक न छूटे शुद्ध आत्म-स्वरूप स्वभाव।"
        ),
        "poetic_en": (
            "Without clear longing and good sense, how can the work conclude?\n"
            "So testify the rare awake beyond all multitude.\n"
            "Whose heart maintains love's roaring blaze through shadow and through shine—\n"
            "Never blinks a moment off the spotless Form divine."
        ),
        "explanation_hi": "'सिक समझ' (प्रेम और विवेक) के मेल से ही शुद्ध स्वरूप की निरंतर स्मृति बनी रहती है।",
        "explanation_en": "Longing wedded to clear understanding keeps the heart anchored in the pure Self.",
    },
    {
        "uid": "saami_mahabbat_alif_098",
        "sloka_num": 98,
        "orig_sloka_num": 98,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 171,
        "pdf_page": 680,
        "variants_note": "Part 2 Mahabbat (Alif) #98",
        "lines_dev": [
            "सफाईअ री सुखु, कहिं पातो कीनकी,",
            "समझे को सामी चए, महबती मालकु,",
            "कटियो जंहिं कलपित जो, दानाईअ सां दुखु,",
            "सफाईअ सन्मुखु, रहे सार सरूप जी।",
        ],
        "lines_roman": [
            "saphāīa rī sukhu, kahiṁ pāto kīnakī,",
            "samajhe ko sāmī cae, mahabatī mālaku,",
            "kaṭiyo jaṁhiṁ kalapita jo, dānāīa sāṁ dukhu,",
            "saphāīa sanmukhu, rahe sāra sarūpa jī.",
        ],
        "hi": [
            "चित्त की निर्मलता (सफ़ाई) के बिना किसी को सच्चा सुख नहीं मिला,",
            "सामी कहते हैं, इसे कोई बिरला स्वामी-प्रेमी ही समझ पाता है।",
            "जिसने बुद्धि-विवेक से कल्पना का दुःख काट डाला,",
            "वह निर्मल होकर सदा सार-स्वरूप के सन्मुख विराजता है।",
        ],
        "en": [
            "Without a spotless heart, nobody ever tasted real peace,",
            "Understood, says Saami, only by the sovereign lover.",
            "Who sliced away imagined grief with wisdom's steady blade,",
            "Remains forever clean before the essence of the Self.",
        ],
        "poetic_hi": (
            "निर्मल मन के बिना सुख किसी को मिला न कोई,\n"
            "सामी समझे बिरला स्वामी-प्रेमी जाग्रत होई;\n"
            "काटा जिसने विवेक से कल्पना-रचित कलेश—\n"
            "रहे सन्मुख सार-रूप के लिए स्वच्छ प्रवेश।"
        ),
        "poetic_en": (
            "Without a washed and candid heart, no soul has tasted ease,\n"
            "A truth the lordly lover holds in steady quiet peace.\n"
            "With wisdom's edge he pared away the pain that dreams create—\n"
            "Standing clean and face to face before the Essence gate."
        ),
        "explanation_hi": "'सफ़ाई' (मन की स्वच्छता) का अर्थ कल्पना के मैल को हटाकर सार-स्वरूप के प्रत्यक्ष सामने रहना है।",
        "explanation_en": "True cleanliness means cutting imagined distress and facing essence without clutter.",
    },
    {
        "uid": "saami_mahabbat_alif_099",
        "sloka_num": 99,
        "orig_sloka_num": 99,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 171,
        "pdf_page": 680,
        "variants_note": "fn.1 ramaza (mystery), fn.2 ghuraju (desire/need); Part 2 Mahabbat (Alif) #99",
        "lines_dev": [
            "महबूबनि जी मौजा, समझी जंहिं सामी चए,",
            "मिटी तंहिंजे मन मूं, सहजी सोझ सघोड़ा,",
            "बंधन सभु बियाईअ जा, छोड़ी छॾियाईं छोड़ा,",
            "लियो वराई लोड़ा, रखे न रतीअ जेतरी।",
        ],
        "lines_roman": [
            "mahabūbani jī maujā, samajhī jaṁhiṁ sāmī cae,",
            "miṭī taṁhiṁje mana mūṁ, sahajī sojha saghoṛā,",
            "baṁdhana sabhu biyāīa jā, choṛī chaɗiyāīṁ choṛā,",
            "liyo varāī loṛā, rakhe na ratīa jetarī.",
        ],
        "hi": [
            "जिन्होंने प्रियतम की मौज-रहस्य को समझ लिया, सामी कहते हैं,",
            "उनके मन से सहज ही सारी चिंता और व्यर्थ उधेड़बुन मिट गई।",
            "द्वैत के सारे बंधनों को उन्होंने एक झटके में छोड़ दिया,",
            "और अब उन्हें रत्ती भर भी कोई तृष्णा या कामना नहीं रही।",
        ],
        "en": [
            "Whoever grasped the Beloved's secret wave, says Saami,",
            "Saw every restless calculation dissolve effortlessly away.",
            "He snapped apart each knot that bound him to duality,",
            "Leaving not a single grain of craving inside his breast.",
        ],
        "poetic_hi": (
            "समझ लिया जिसने प्रीतम की मौज-रहस्य अपार,\n"
            "मिट गए मन से सहज ही चिंता के सब भार;\n"
            "द्वैत की सारी बेड़ियाँ तोड़ फेंकी सब दूर—\n"
            "रत्ती भर भी चाह न रही, हुआ आनंद भरपूर।"
        ),
        "poetic_en": (
            "Who understands the Beloved's deep, mysterious wave of grace,\n"
            "Watches anxious plans dissolve without a lingering trace.\n"
            "He snaps the fetters duality had woven round his soul—\n"
            "Not a speck of greed remains inside a heart made whole."
        ),
        "explanation_hi": "प्रियतम की मौज समझते ही द्वैत के बंधन टूटते हैं और रत्ती भर भी कामना शेष नहीं रहती।",
        "explanation_en": "Knowing the Friend's secret grace breaks duality's shackles and ends craving down to the last grain.",
    },
    {
        "uid": "saami_mahabbat_alif_100",
        "sloka_num": 100,
        "orig_sloka_num": 100,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 172,
        "pdf_page": 681,
        "variants_note": "Part 2 Mahabbat (Alif) #100",
        "lines_dev": [
            "रहे हूअ हजूर, सामी सिख कहिं जी,",
            "परम मंझि पली करे, मूरख जाणनि दूरि,",
            "रातियां ॾीहां मरम री, मरनि सँसे सूरि,",
            "चड़ही पखे पूर, थिया मुकाबिल महबती।",
        ],
        "lines_roman": [
            "rahe hūa hajūra, sāmī sikha kahiṁ jī,",
            "parama maṁjhi palī kare, mūrakha jāṇani dūri,",
            "rātiyāṁ ɗīhāṁ marama rī, marani saṁse sūri,",
            "caṛhī pakhe pūra, thiyā mukābila mahabatī.",
        ],
        "hi": [
            "वह तो सदैव प्रत्यक्ष उपस्थित है, सामी कहते हैं, किसी बिरले को ही यह ललक मिलती है,",
            "अज्ञानी जन उस परम-तत्व को भ्रमवश अपने से बहुत दूर मान बैठते हैं।",
            "मर्म बिना वे रात-दिन संशय के काँटों से मरते रहते हैं,",
            "जबकि सच्चे प्रेमी पक्षी की तरह उड़कर सीधे प्रियतम के सन्मुख पहुँच गए।",
        ],
        "en": [
            "That Presence stands right face to face for any longing heart,",
            "Yet foolish minds imagine the Supreme lies far away.",
            "Without the secret they die each night and day on doubt's sharp thorn—",
            "While lovers mount the soaring breeze straight to meet the Friend.",
        ],
        "poetic_hi": (
            "सन्मुख ही हाज़िर रहे किसी की सच्ची चाह,\n"
            "मूरख दूर मानकर भटकें व्यर्थ अपार;\n"
            "मर्म बिन संशय-शूल में रात-दिन मरते जाएं—\n"
            "प्रेमी उड़ पंख लगा सीधे प्रीतम से मिल आएं।"
        ),
        "poetic_en": (
            "Right here the Presence watches close for any eager soul,\n"
            "While foolish minds suppose the Lord lives on a distant knoll.\n"
            "Pierced by doubt both day and night, they waste without the key—\n"
            "But lovers ride the rising wing straight face to face and free."
        ),
        "explanation_hi": "अज्ञानी संशय में भगवान को दूर मानता है, जबकि प्रेमी उसे यहीं प्रत्यक्ष सन्मुख पा लेता है।",
        "explanation_en": "Doubt imagines God distant; ardent love flies straight to the Presence already here.",
    },
    {
        "uid": "saami_mahabbat_alif_101",
        "sloka_num": 101,
        "orig_sloka_num": 101,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 172,
        "pdf_page": 681,
        "variants_note": "fn.1 pero kaḍhandaṛu (footprint tracker); Part 2 Mahabbat (Alif) #101; paired with #102",
        "lines_dev": [
            "अपेरीअ जो पेरु, पिरालीं परची लधो,",
            "ॾीओ बारी दिल में, कॾियो जन अंधेरु,",
            "वेना अनिही तखत ते, थी निरिभै निरिबेरु,",
            "राई ऐं सुमेरु, सम जाणनि सामी चए।",
        ],
        "lines_roman": [
            "aperīa jo peru, pirālīṁ paracī ladho,",
            "ɗīo bārī dila meṁ, kaɗiyo jana aṁdheru,",
            "venā anihī takhata te, thī niribhai niriberu,",
            "rāī aiṁ sumeru, sama jāṇani sāmī cae.",
        ],
        "hi": [
            "उस बिना पैरों वाले (अपेरी) के पदचिह्न को सच्चे खोजियों ने परखकर खोज लिया,",
            "हृदय में ज्ञान का दीपक जलाकर उन्होंने सारा अंधेरा भगा दिया।",
            "निर्भय और निर्वैर होकर वे उस अद्वितीय तख़्त पर जा बैठे,",
            "और, सामी कहते हैं, राई और सुमेरु पर्वत को एक समान जानते हैं।",
        ],
        "en": [
            "Trackers found the footprint of the Footless One directly,",
            "Lighting a lamp inside the heart to drive the darkness out.",
            "Fearless and free of enmity, they sit upon that throne—",
            "Knowing, says Saami, mustard-seed and Mount Sumeru equal.",
        ],
        "poetic_hi": (
            "पैर-रहित के पग-चिह्न खोजे सच्चे खोजी धीर,\n"
            "दिल में दीप जलाकर काटा अज्ञान-अंधेरा तीर;\n"
            "निर्भय-निर्वैर बैठ गए उस अटल तख़्त के ऊपर—\n"
            "सामी राई और सुमेरु दोनों जानें एक बराबर।"
        ),
        "poetic_en": (
            "True trackers traced the footprint left by One who has no feet,\n"
            "Kindling a steady heart-lamp where dark and dawn retreat.\n"
            "Fearless, without a single foe, they claim that quiet throne—\n"
            "Mustard-seed and golden peak weigh equal in the One."
        ),
        "explanation_hi": "'अपेरीअ जो पेरु' (बिना पैरों वाले का पदचिह्न) सिंधी रहस्यवाद की अनोखी उक्ति है जो समदर्शी ज्ञान दर्शाती है।",
        "explanation_en": "Finding the Footless One's track awakens equal vision where grain and mountain weigh the same.",
    },
    {
        "uid": "saami_mahabbat_alif_102",
        "sloka_num": 102,
        "orig_sloka_num": 102,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 172,
        "pdf_page": 681,
        "variants_note": "Part 2 Mahabbat (Alif) #102; companion to #101",
        "lines_dev": [
            "अपेरीअ जो पेरु, बुझी कहिं प्रेमीअ लधो,",
            "आहे जंहिंजे आसरे, सागरु सरु सुमेरु,",
            "सामी सभु सोखते, थियो निरिभै निरिबेरु,",
            "सूर्य मंझि अंधेरु, ॾिसे न आदि जुगादि जो।",
        ],
        "lines_roman": [
            "aperīa jo peru, bujhī kahiṁ premīa ladho,",
            "āhe jaṁhiṁje āsare, sāgaru saru sumeru,",
            "sāmī sabhu sokhate, thiyo niribhai niriberu,",
            "sūrya maṁjhi aṁdheru, ɗise na ādi jugādi jo.",
        ],
        "hi": [
            "किसी बिरले प्रेमी ने समझकर उस बिना पैरों वाले के पदचिह्न पा लिए,",
            "जिसके सहारे समुद्र, सरोवर और विशाल सुमेरु पर्वत टिके हुए हैं।",
            "सामी कहते हैं, वह निर्भय और निर्वैर होकर सहज सुख में स्थित हो गया,",
            "आदि से अनादि तक उस प्रकाश-सूर्य में उसे कभी अंधेरा नहीं दिखता।",
        ],
        "en": [
            "A rare discerning lover traced the Footless One's bright track,",
            "On whom the oceans, quiet lakes, and Mount Sumeru lean.",
            "Settled in ease, says Saami, fearless and free of hate—",
            "Inside that ageless sun he sees no shadow anywhere.",
        ],
        "poetic_hi": (
            "किसी प्रेमी ने बूझ लिया पैर-रहित का पग-द्वार,\n"
            "जिसके आसरे सागर-सरवर और सुमेरु का भार;\n"
            "सामी निर्भय-निर्वैर होकर पाया सहज सुख-वास—\n"
            "आदि-युगादि के सूर्य में न दिखे तम-आभास।"
        ),
        "poetic_en": (
            "One clear-eyed lover caught the track of Him who bears no feet,\n"
            "Whose shoulder props the ocean, lake, and Mount Sumeru's seat.\n"
            "Fearless, unstained by enmity, serene he dwells in grace—\n"
            "No shadow stains the timeless sun across unending space."
        ),
        "explanation_hi": "जिसके आधार पर समस्त ब्रह्मांड टिका है, उस आत्म-सूर्य के दर्शन से अंधकार सदा के लिए मिट जाता है।",
        "explanation_en": "Inside the timeless sun upholding ocean and mountain, darkness simply cannot appear.",
    },
    {
        "uid": "saami_mahabbat_alif_103",
        "sloka_num": 103,
        "orig_sloka_num": 103,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 173,
        "pdf_page": 682,
        "variants_note": "fn.1 zahira (manifest), fn.2 mumukshu/azad (free); Part 2 Mahabbat (Alif) #103; trio #103-105",
        "lines_dev": [
            "अनिह लख अपरोक्ष, संत लखाईं सभु खे,",
            "समझे को सामी चए, महबती ममुखु,",
            "परची ॾिनो पाण खे, नितु निरमलु निरदुखु,",
            "सचारी संतोखु, मुक रखी मौजां करे।",
        ],
        "lines_roman": [
            "aniha lakha aparokṣa, saṁta lakhāīṁ sabhu khe,",
            "samajhe ko sāmī cae, mahabatī mamukhu,",
            "paracī ɗino pāṇa khe, nitu niramalu niradukhu,",
            "sacārī saṁtokhu, muka rakhī maujāṁ kare.",
        ],
        "hi": [
            "अनिर्वचनीय, अलक्ष्य और प्रत्यक्ष सत्य को संत सबको समझाते हैं,",
            "पर, सामी कहते हैं, कोई मुमुक्षु प्रेमी ही उसे सचमुच समझता है।",
            "अपने ही भीतर नित्य निर्मल और दुःखरहित आत्मा को परखकर,",
            "संतोष धारण किए वह मुक्त होकर परमानंद में विचरण करता है।",
        ],
        "en": [
            "Saints point everyone toward the unseen, direct, boundless Truth,",
            "Yet only the liberation-seeking lover truly understands.",
            "Knowing himself forever spotless and untouched by sorrow,",
            "Filled with quiet contentment, he wanders free in joy.",
        ],
        "poetic_hi": (
            "अनिर्वचनीय-अपरोक्ष तत्व संत बताते सब को नित्य,\n"
            "सामी समझे बिरला प्रेमी मुक्ति का जो मित्त;\n"
            "निर्मल-निरदुख आप को भीतर परख लिया—\n"
            "संतोष संग मुक्त हो मौज में जी लिया।"
        ),
        "poetic_en": (
            "Saints gesture plain to everyone toward Truth direct and near,\n"
            "Yet only seekers bent on freedom catch the message clear.\n"
            "Discovering the spotless Self untouched by any grief—\n"
            "Contented, free, they sail in bliss beyond all brief relief."
        ),
        "explanation_hi": "'अपरोक्ष' (प्रत्यक्ष अनुभूति) का पाठ संत सबको देते हैं, पर समझता वही है जिसमें मुक्ति और प्रेम की प्यास हो।",
        "explanation_en": "Direct truth is taught to all, yet grasped only by hearts burning for love and release.",
    },
    {
        "uid": "saami_mahabbat_alif_104",
        "sloka_num": 104,
        "orig_sloka_num": 104,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 173,
        "pdf_page": 682,
        "variants_note": "Part 2 Mahabbat (Alif) #104; companion to #103 & #105",
        "lines_dev": [
            "अनिह लख अपरोक्ष, संत लखाईं सभे खे,",
            "समझे को सामी चए, महबती ममुखु,",
            "कटी काल कलपना, थियो निरमलु निरदुखु,",
            "सचारे संतोखु, मुक रखी मौजां करे।",
        ],
        "lines_roman": [
            "aniha lakha aparokṣa, saṁta lakhāīṁ sabhe khe,",
            "samajhe ko sāmī cae, mahabatī mamukhu,",
            "kaṭī kāla kalapanā, thiyo niramalu niradukhu,",
            "sacāre saṁtokhu, muka rakhī maujāṁ kare.",
        ],
        "hi": [
            "प्रत्यक्ष और अनंत तत्व का परिचय संत सभी को देते हैं,",
            "सामी कहते हैं, इसे कोई मुक्ति-प्रेमी ही ग्रहण कर पाता है।",
            "समय और कल्पना का जाल काटकर वह निर्मल और दुःखरहित हो गया,",
            "सत्य संतोष में टिककर वह सदा मुक्त-भाव से आनंद करता है।",
        ],
        "en": [
            "Saints show the direct, limitless One to all who gather near,",
            "Grasped only, says Saami, by the freedom-seeking lover.",
            "Slicing off time and fantasy, spotless and sorrow-free,",
            "Anchored in contentment, he moves unbound in joy.",
        ],
        "poetic_hi": (
            "अपरोक्ष-अनंत सत्य संत सबको दर्शाएं,\n"
            "सामी कोई प्रेमी-मुमुक्षु ही यह मर्म पाएं;\n"
            "काल और कल्पना को काटकर निर्मल होय निशंक—\n"
            "संतोष की छाया में मौज करे निज अंक।"
        ),
        "poetic_en": (
            "Saints open wide the direct One for every waiting eye,\n"
            "Yet only seekers keen for freedom see the reason why.\n"
            "Cutting time and daydream loose, stainless and free of pain—\n"
            "In quiet peace they relish bliss no boundary can chain."
        ),
        "explanation_hi": "'काल कलपना' के कटते ही साधक समय के भय से मुक्त होकर निर्दुख संतोष प्राप्त करता है।",
        "explanation_en": "Severing time-bound imagining clears sorrow and leaves enduring, free contentment.",
    },
    {
        "uid": "saami_mahabbat_alif_105",
        "sloka_num": 105,
        "orig_sloka_num": 105,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 173,
        "pdf_page": 682,
        "variants_note": "fn.3 khushi ain ghamu (joy and sorrow); Part 2 Mahabbat (Alif) #105; third of trio",
        "lines_dev": [
            "अनिह लख अपरोक्ष, संत लखाईं सभु खे,",
            "समझे को सामी चए, महबती ममुखु,",
            "जो जीअ में कण जेतरी, रखे न रागु दुखु,",
            "सफाईअ संतोखु, मुक रखी मौजां करे।",
        ],
        "lines_roman": [
            "aniha lakha aparokṣa, saṁta lakhāīṁ sabhu khe,",
            "samajhe ko sāmī cae, mahabatī mamukhu,",
            "jo jīa meṁ kaṇa jetarī, rakhe na rāgu dukhu,",
            "saphāīa saṁtokhu, muka rakhī maujāṁ kare.",
        ],
        "hi": [
            "अप्रकट किंतु प्रत्यक्ष सत्य को संत सबको बताते हैं,",
            "सामी कहते हैं, कोई प्रेमी मुमुक्षु ही उसे जानता है।",
            "जो अपने हृदय में कण मात्र भी राग या शोक नहीं रखता,",
            "वह निर्मल संतोष के साथ मुक्त होकर परमानंद में रहता है।",
        ],
        "en": [
            "Saints declare the boundless, direct Truth before all ears,",
            "Known truly, says Saami, by the freedom-seeking lover.",
            "Holding not a speck of attachment or grief inside his heart,",
            "In spotless contentment he roams free in quiet bliss.",
        ],
        "poetic_hi": (
            "अपरोक्ष अनंत तत्व को संत सबको लखाएं,\n"
            "सामी प्रेमी मुमुक्षु ही उसका सार कमाएं;\n"
            "जिसके मन में कण भर भी न राग और न दुख—\n"
            "निर्मल संतोष संग मुक्त हो भोगे परम सुख।"
        ),
        "poetic_en": (
            "Direct, unbounded Truth is sung by saints across the land,\n"
            "Only lovers set on freedom truly understand.\n"
            "Not a grain of clinging lingers, not a trace of smart—\n"
            "Clean contentment sets them free inside a joyful heart."
        ),
        "explanation_hi": "'कण जेतरी न रागु दुखु'—सुख-दुःख और राग-द्वेष के सम्यक त्याग पर ही सच्चा संतोष टिकता है।",
        "explanation_en": "True contentment stands free of even a speck of attachment or sorrow.",
    },
    {
        "uid": "saami_mahabbat_alif_106",
        "sloka_num": 106,
        "orig_sloka_num": 106,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 174,
        "pdf_page": 683,
        "variants_note": "fn.1 ghamu (grief), fn.2 gharazu (self-interest); Part 2 Mahabbat (Alif) #106",
        "lines_dev": [
            "जीएं चंदी चचु, कॾी कनि कूंडीअ मूं,",
            "तीएं कॾायो प्राण मूं, महबतिनि मगमजु,",
            "रखनि न रतीअ जेतरी, कहिंजो गमु गरजु,",
            "सामी हरदमु हजु, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "jīeṁ caṁdī cacu, kaɗī kani kūṁḍīa mūṁ,",
            "tīeṁ kaɗāyo prāṇa mūṁ, mahabatini magamaju,",
            "rakhani na ratīa jetarī, kahiṁjo gamu garaju,",
            "sāmī haradamu haju, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "जैसे सुनार चिमटी से कुंडी में से शुद्ध चाँदी बाहर निकाल लेता है,",
            "वैसे ही प्रेमियों ने अपने प्राणों से अहं-बुद्धि का मैल निकाल फेंका।",
            "उन्हें किसी से रत्ती भर भी ग़म या स्वार्थ नहीं रहा,",
            "सामी कहते हैं, प्रियतम से मिलकर वे हर पल सच्चा हज करते हैं।",
        ],
        "en": [
            "As a smith lifts silver clean out of the melting pot with tongs,",
            "So lovers pulled self-centered scheming clean out of their breath.",
            "Carrying not a grain of grief or agenda toward anyone,",
            "Each moment, says Saami, is pilgrimage inside the Beloved's embrace.",
        ],
        "poetic_hi": (
            "जैसे कुंडी से चिमटी धरे चाँदी लेय निकाल,\n"
            "प्रेमियों ने प्राणों से खींच फेंका अहं का जाल;\n"
            "रत्ती भर न ग़म रहा न किसी की गरज कोई—\n"
            "सामी हरदम हज करें प्रीतम में लीन होई।"
        ),
        "poetic_en": (
            "As silversmiths pluck shining ore clean from the crucible bowl,\n"
            "So lovers tugged self-interest out from the center of the soul.\n"
            "No speck of grief or bargain left to cloud their open way—\n"
            "Each breath becomes a pilgrimage inside the Friend's own day."
        ),
        "explanation_hi": "'हरदमु हजु'—अहं और स्वार्थ का मैल निकलते ही प्रियतम के संग हर साँस तीर्थयात्रा बन जाती है।",
        "explanation_en": "Refined free of self-interest, every breath in union turns into a continuous pilgrimage.",
    },
    {
        "uid": "saami_mahabbat_alif_107",
        "sloka_num": 107,
        "orig_sloka_num": 107,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 174,
        "pdf_page": 683,
        "variants_note": "fn.3 suro (hero), fn.4 sati (devoted wife); Part 2 Mahabbat (Alif) #107",
        "lines_dev": [
            "जीएं सूरो सती, सांगो न रखनि सिर जो,",
            "तीएं मिलिया महबूब सां, मरी महबती,",
            "जिनखे ॾिनी सतगुरूअ, सची रहति रती,",
            "पाणी परम गति, सामी माणनि सेज सुखु।",
        ],
        "lines_roman": [
            "jīeṁ sūro satī, sāṁgo na rakhani sira jo,",
            "tīeṁ miliyā mahabūba sāṁ, marī mahabatī,",
            "jinakhe ɗinī satagurūa, sacī rahati ratī,",
            "pāṇī parama gati, sāmī māṇani seja sukhu.",
        ],
        "hi": [
            "जैसे रण-शूरवीर और सती अपने सिर की रत्ती भर परवाह नहीं करते,",
            "वैसे ही सच्चे प्रेमी अहं से मरकर प्रियतम में मिल गए।",
            "जिन्हें सतगुरु ने सत्य-आचरण की सच्ची रीति प्रदान की,",
            "वे परम गति को पाकर, सामी कहते हैं, आनंद की सेज पर सुख भोगते हैं।",
        ],
        "en": [
            "As warrior and devoted bride care nothing for their heads,",
            "So lovers died to ego straight into the Beloved's arms.",
            "Granted steady conduct's way by their true Guru,",
            "Winning the highest state, says Saami, they rest on bliss's bed.",
        ],
        "poetic_hi": (
            "ज्यों शूरवीर और सती न रखें शीश की आस,\n"
            "त्यों प्रेमी मर-मिट गए मिले प्रीतम के पास;\n"
            "सद्गुरु से जिनको मिली सच्ची रहत-रीत—\n"
            "परम गति पा सामी सुख-सेज पर रहें अजीत।"
        ),
        "poetic_en": (
            "Like fearless knight or faithful bride who counts the head as naught,\n"
            "So lovers dropped their stubborn self to win the Friend they sought.\n"
            "Led steady by the Guru's rule along devotion's way—\n"
            "They claim the highest state and rest on joy's bright couch to stay."
        ),
        "explanation_hi": "शूरवीर और सती का साहस सिखाता है कि अहंकार का पूर्ण समर्पण ही परम गति की सेज तक ले जाता है।",
        "explanation_en": "Fearless surrender of the head-ego unlocks the highest state of restful union.",
    },
    {
        "uid": "saami_mahabbat_alif_108",
        "sloka_num": 108,
        "orig_sloka_num": 108,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 174,
        "pdf_page": 683,
        "variants_note": "fn.1 jo (variant reading in Ko.); Part 2 Mahabbat (Alif) #108; 3-line sloka closing Alif",
        "lines_dev": [
            "तंहिं सभु ॾिठो, जंहिं ॾिठो मनु महबूब खे,",
            "अविद्या पूरु अंदर मूं, सभु चके सां छिटो,",
            "पाणीअ मंझि पियो, जीएं केवड़ो खंडु जो।",
        ],
        "lines_roman": [
            "taṁhiṁ sabhu ɗiṭho, jaṁhiṁ ɗiṭho manu mahabūba khe,",
            "avidyā pūru aṁdara mūṁ, sabhu cake sāṁ chiṭo,",
            "pāṇīa maṁjhi piyo, jīeṁ kevaṛo khaṁḍu jo.",
        ],
        "hi": [
            "उसी ने सचमुच सब कुछ देख लिया, जिसने मन में अपने प्रियतम को देख लिया,",
            "भीतर से अविद्या का सारा पूर (आवरण) एक झटके में छूट गया।",
            "वह ठीक वैसे ही उसमें घुल गया जैसे मिश्री की डली पानी में घुल जाती है।",
        ],
        "en": [
            "He has seen everything who beheld the Beloved inside his mind,",
            "Ignorance's heavy bundle dropped cleanly off at once.",
            "He dissolved into water just like a lump of sweet rock-sugar.",
        ],
        "poetic_hi": (
            "सब कुछ देखा उसी ने मन में देखा यार,\n"
            "भीतर से अविद्या-भार झटक गया सब पार;\n"
            "पानी बीच जा घुल गया ज्यों मिश्री-खंड का ढेर—\n"
            "सामी कोई भेद न रहा, न हुई तनिक भी देर।"
        ),
        "poetic_en": (
            "He sees the whole expanse who sees the Friend inside the mind,\n"
            "The packed illusion deep within slips effortlessly behind.\n"
            "Like crystal sugar dipped in water, vanishing from sight—\n"
            "He melts without a seam left into sweetness and pure light."
        ),
        "explanation_hi": "'मिश्री की डली पानी में घुलना'—महाभारत-प्रेम (अलफ़) के समापन पर पूर्ण अद्वैत विलय का मधुर चित्र है।",
        "explanation_en": "Closing the Alif sequence, sugar dissolving in water seals non-dual union cleanly.",
    },
]
