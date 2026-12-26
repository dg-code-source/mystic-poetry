#!/usr/bin/env python3
"""Batch 5.10l: Suhagani (Alif) #1-9 (san_0570.pdf pp.777-779, book pp.268-270, Part 2).

Prepends opening slokas #1-9 to existing pilot chapter 'suhagani'
(UID 'saami_ang_05_suhagani', id=5), which already holds pilot slokas #10-18.
Highlights include Sita holding Ram's feet (#4), mother-in-law & bridal home (#3, #6),
and eternal Spring on the union couch (#9).
"""
from __future__ import annotations

CHAPTER_ID = "suhagani"
CHAPTER_UID = "saami_ang_05_suhagani"

SLOKAS: list[dict] = [
    {
        "uid": "saami_suhagani_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Suhagani (Alif)",
        "book_page": 268,
        "pdf_page": 777,
        "variants_note": "fn.1 putara (sons), fn.2 sāmbāho (preparation); variants 'bī (Ko.)', 'sakaṇī (Gi.)'; Part 2 Suhagani (Alif) #1",
        "lines_dev": [
            "सईका चके चकु, त आं सुहागणि शह जी,",
            "ममता मिटाई मन जी, का विरली मिली हिकु,",
            "जंहिं चड़ही सुखमति सेज ते, सामी लाई सिक,",
            "बियूं सभु चवनि चकु, समुझ वराई सखियूं।",
        ],
        "lines_roman": [
            "saīkā cake caku, ta āṁ suhāgaṇi śaha jī,",
            "mamatā miṭāī mana jī, kā viralī milī hiku,",
            "jaṁhiṁ caṛahī sukhamati seja te, sāmī lāī sika,",
            "biyūṁ sabhu cavani caku, samujha varāī sakhiyūṁ.",
        ],
        "hi": [
            "हर कोई दावा ठोंकती है कि मैं ही उस स्वामी की सच्ची सुहागिन हूँ,",
            "पर मन की ममता मिटाकर कोई बिरली ही उस एक में मिल पाती है,",
            "जिसने, सामी कहते हैं, सच्ची लगन लगाकर सुख की सेज पर चढ़ना साध लिया—",
            "बाकी सखियाँ तो केवल झूठी डींगें मारती हुई समझ की तैयारी भर करती हैं।",
        ],
        "en": [
            "Every rival boasts loudly: I am the Lord's true bride!",
            "Yet rare is the one who erases clinging and joins the One,",
            "Ascending peace's couch, says Saami, with steady longing—",
            "While the rest merely brag in circles about preparing.",
        ],
        "poetic_hi": (
            "सब कोई कहे मैं ही साईं की सुहागिन आज,\n"
            "ममता मिटा विरली ही मिली उस एक काज;\n"
            "सामी लगन लगाकर चढ़ी सुखद सेज पर—\n"
            "बाकी सखियाँ कोरे दावे भरें नगर-डगर।"
        ),
        "poetic_en": (
            "Every woman brags aloud: I hold the Bridegroom's ring!\n"
            "Yet rare is she who wipes all pride and merges with the King.\n"
            "Climbing peace's gentle couch with longing clean and true—\n"
            "While idle neighbors boast of plans they never carry through."
        ),
        "explanation_hi": "सुहागिन प्रकरण के आरंभ में सामी झूठे दावों और ममता मिटाकर प्राप्त होने वाले सच्चे सुहाग का अंतर बताते हैं।",
        "explanation_en": "Opening Suhagani, bragging yields to the rare bride who erases clinging.",
    },
    {
        "uid": "saami_suhagani_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Suhagani (Alif)",
        "book_page": 268,
        "pdf_page": 777,
        "variants_note": "Part 2 Suhagani (Alif) #2",
        "lines_dev": [
            "विरली का माणे, सुतह सुखु सुहाग जो,",
            "जा करे सुधा सनमत खे, अदब मंझि आणे,",
            "अंदर बाहर सुपिरी, साणु सदा जाणे,",
            "सुम्ही हस्त ताणे, सामी सुखमति सेज ते।",
        ],
        "lines_roman": [
            "viralī kā māṇe, sutaha sukhu suhāga jo,",
            "jā kare sudhā sanamata khe, adaba maṁjhi āṇe,",
            "aṁdara bāhara supirī, sāṇu sadā jāṇe,",
            "sumhī hasta tāṇe, sāmī sukhamati seja te.",
        ],
        "hi": [
            "कोई विरली ही सहज रूप से अखंड सुहाग का सुख भोग पाती है,",
            "जो सद्बुद्धि और विवेक को सदा आदर-अदब के साथ अपने भीतर रखती है।",
            "भीतर और बाहर सदैव सुंदर प्रियतम को अपने संग जानकर,",
            "सामी कहते हैं, वह सुख की सेज पर हाथ पसारकर निश्चिंत सोती है।",
        ],
        "en": [
            "Rare is the bride who savors unforced wedded joy,",
            "Welcoming clean wisdom inside with steady reverence.",
            "Knowing the Beloved close within and all around—",
            "She stretches her arms easy, says Saami, on peace's bed.",
        ],
        "poetic_hi": (
            "विरली कोई भोगे सहज सुहाग का आराम,\n"
            "सुध-बुध को अदब संग रखे भीतर आठों याम;\n"
            "भीतर-बाहर प्रीतम को सदा मान कर संग—\n"
            "सुख-सेज पर हाथ पसार सोवे निज रंग।"
        ),
        "poetic_en": (
            "Rare is she who tastes unforced the bliss of being wed,\n"
            "Greeting clear discernment humbly inside heart and head.\n"
            "Feeling the Beloved close indoors and out alike—\n"
            "She stretches peacefully asleep where quiet blessings strike."
        ),
        "explanation_hi": "सद्बुद्धि के आदर और सर्वव्यापक प्रियतम के बोध से जीवन निश्चिंत विश्राम बन जाता है।",
        "explanation_en": "Honoring discernment and constant Presence lets the bride rest completely at ease.",
    },
    {
        "uid": "saami_suhagani_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Suhagani (Alif)",
        "book_page": 268,
        "pdf_page": 777,
        "variants_note": "Part 2 Suhagani (Alif) #3; parental home & in-laws",
        "lines_dev": [
            "जंहिं मनु ॾेई, पोइ रिझायो पांहिंजो,",
            "सा सहजी सुहागणि थी, पिरिनि गलि पेई,",
            "मननि साणु मोम जी, सवलियूं सेई,",
            "तारियाईं बई, सामी पेका साहुरा।",
        ],
        "lines_roman": [
            "jaṁhiṁ manu ɗeī, poi rijhāyo pāṁhiṁjo,",
            "sā sahajī suhāgaṇi thī, pirini gali peī,",
            "manani sāṇu moma jī, savaliyūṁ seī,",
            "tāriyāīṁ baī, sāmī pekā sāhurā.",
        ],
        "hi": [
            "जिसने अपना पूरा मन सौंपकर प्रियतम को प्रसन्न कर लिया,",
            "वह सहज ही सच्ची सुहागिन होकर प्रियतम के गले लग गई।",
            "मोम की भाँति कोमल मन रखकर वह सब अनुकूल साध गई—",
            "सामी कहते हैं, उसने अपना मायका (यह लोक) और ससुराल (परलोक) दोनों तार दिए।",
        ],
        "en": [
            "Giving her whole heart first to delight the Beloved,",
            "She turned effortlessly His bride, embraced around His neck.",
            "Keeping her heart soft as wax, bending smoothly with grace—",
            "She saved both parents' home and in-laws' house, says Saami.",
        ],
        "poetic_hi": (
            "मन सौंपकर जिसने प्रीतम लिया रिझाय,\n"
            "सहज सुहागिन बन लगी पिरि के गले समाय;\n"
            "मोम-सा कोमल मन रखकर साध लिए सब काज—\n"
            "मायका-ससुराल दोनों तारे सामी आज।"
        ),
        "poetic_en": (
            "Offering her heart to charm the Friend first of all,\n"
            "Effortlessly His bride, she rested where His garlands fall.\n"
            "Gentle as warm wax, turning every corner sweet—\n"
            "She honored both parental house and in-laws' home complete."
        ),
        "explanation_hi": "'पेका साहुरा'—सद्गृहस्थ और आध्यात्मिक दोनों लोकों को तारने वाली कोमलता ही सच्चा सुहाग है।",
        "explanation_en": "A wax-soft heart graces both earthly birth-home and the eternal shore alike.",
    },
    {
        "uid": "saami_suhagani_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Suhagani (Alif)",
        "book_page": 269,
        "pdf_page": 778,
        "variants_note": "fn.1 gharu (home); variants 'ṭhābolī (Ko.)', 'sahaji (Ko.)'; Part 2 Suhagani (Alif) #4; Sita & Ram",
        "lines_dev": [
            "पारोली परे, मूरख थी न महेश कों,",
            "सीता सदाईं राम जा, हिरदे चरण धरी,",
            "नेणनि सुरति सरूप सां, जुड़ी जतन करी,",
            "लधी कारजु सरी, सेऊनी सामी चए।",
        ],
        "lines_roman": [
            "pārolī pare, mūrakha thī na maheśa koṁ,",
            "sītā sadāīṁ rāma jā, hirade caraṇa dharī,",
            "neṇani surati sarūpa sāṁ, juṛī jatana karī,",
            "ladhī kāraju sarī, seūnī sāmī cae.",
        ],
        "hi": [
            "जो व्यर्थ की पहेलियों से परे रहती है, वह कभी मूर्ख बनकर शिव-तत्व से विमुख नहीं होती,",
            "जैसे माता सीता ने सदैव श्रीराम के चरण अपने हृदय में धारण किए।",
            "नयनों और सुरति को यत्नपूर्वक प्रियतम के स्वरूप से जोड़कर—",
            "सामी कहते हैं, उसने अपना सारा कार्य सिद्ध कर लिया और वही धन्य हुई।",
        ],
        "en": [
            "Far beyond idle riddles, never straying foolishly from grace,",
            "Like Sita holding Ram's bright feet forever in her heart,",
            "Linking sight and awareness faithfully unto the Form—",
            "She brought every duty home complete, says Saami.",
        ],
        "poetic_hi": (
            "पहेलियों से परे रहे न भूले मूल-निधान,\n"
            "सीता-सम राम-चरण धरे हृदय सम्मान;\n"
            "नैन-सुरति यत्न संग स्वरूप से ले जोड़—\n"
            "सामी पूरा काज सधे न रहे कोई मोड़।"
        ),
        "poetic_en": (
            "Stepping clear of barren riddles, never losing sight,\n"
            "Like Sita cradling Ram's own feet inside her heart upright,\n"
            "Weaving eyes and steady focus smoothly with the Form—\n"
            "Her task arrives completely whole beyond the passing storm."
        ),
        "explanation_hi": "सीताजी की एकनिष्ठ राम-भक्ति का उल्लेख कर सामी सुहागिन-भाव की सर्वोच्च मर्यादा दिखाते हैं।",
        "explanation_en": "Invoking Sita's unwavering devotion to Ram seals the ideal of the faithful bride-soul.",
    },
    {
        "uid": "saami_suhagani_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Suhagani (Alif)",
        "book_page": 269,
        "pdf_page": 778,
        "variants_note": "Part 2 Suhagani (Alif) #5",
        "lines_dev": [
            "सामी साई जाण, सुहागणि सजन जी,",
            "जंहिं परचायो पिरिनि खे, अरपी पांहिंजो पाणु,",
            "संसै री सेवा करे, सिक सबूरीअ साणु,",
            "पूरे तंहिंजो पाणु, खाविन्दु खाली न करे।",
        ],
        "lines_roman": [
            "sāmī sāī jāṇa, suhāgaṇi sajana jī,",
            "jaṁhiṁ paracāyo pirini khe, arapī pāṁhiṁjo pāṇu,",
            "saṁsai rī sevā kare, sika sabūrīa sāṇu,",
            "pūre taṁhiṁjo pāṇu, khāviṁdu khālī na kare.",
        ],
        "hi": [
            "सामी कहते हैं, उसी को प्रियतम की सच्ची सुहागिन मानो,",
            "जिसने स्वयं को अर्पित करके अपने प्रीतम को मना लिया।",
            "बिना किसी संशय के जो लगन और धैर्य (सबूरी) के साथ सेवा करती है,",
            "उसका स्वामी कभी भी उसकी झोली खाली नहीं छोड़ता, सदैव पूर्ण कर देता है।",
        ],
        "en": [
            "Know her alone, says Saami, as the Beloved's real bride,",
            "Who won the Friend completely by offering up herself.",
            "Serving free of doubt, dressed in longing and patience—",
            "Her Lord fulfills her fully and never leaves her empty.",
        ],
        "poetic_hi": (
            "उसी को सामी मानो सच्ची सुहागिन यार,\n"
            "आप अर्पण कर प्रीतम को रिझाया एक बार;\n"
            "संशय बिन सेवा करे लगन-सबूरी साथ—\n"
            "ख़ाविंद कभी न खाली रखे भरे दोनों हाथ।"
        ),
        "poetic_en": (
            "Count her alone the true bride, says Saami, plain and clear,\n"
            "Who gave herself entirely to please the Beloved dear.\n"
            "Serving doubt-free with deep longing and patient steady grace—\n"
            "The Lord fills up her hands and never leaves an empty place."
        ),
        "explanation_hi": "'सिक सबूरीअ साणु'—लगन और धैर्य के साथ की गई निःसंशय सेवा कभी निष्फल नहीं जाती।",
        "explanation_en": "Doubt-free service paired with patience is never left empty-handed.",
    },
    {
        "uid": "saami_suhagani_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Suhagani (Alif)",
        "book_page": 269,
        "pdf_page": 778,
        "variants_note": "Part 2 Suhagani (Alif) #6",
        "lines_dev": [
            "बगवंत खे पाणे, आं सुहागणि सा चवां,",
            "रखे निरत नैणनि में, निरखी निमाणी,",
            "साहुरनि अते पेकनि में, सहजे सियाणी,",
            "सा राणिनि जी राणी, सामी माणे सेज सुखु।",
        ],
        "lines_roman": [
            "bagavaṁta khe pāṇe, āṁ suhāgaṇi sā cavāṁ,",
            "rakhe nirata naiṇani meṁ, nirakhī nimāṇī,",
            "sāhurani ate pekanī meṁ, sahaje siyāṇī,",
            "sā rāṇini jī rāṇī, sāmī māṇe seja sukhu.",
        ],
        "hi": [
            "जो केवल भगवान को ही अपना माने, मैं उसी को सच्ची सुहागिन कहता हूँ,",
            "विनम्र होकर जो अपनी आँखों में सदैव उसी का दर्शन टिकाए रखती है।",
            "ससुराल और मायके—दोनों घरों में जो सहज और समझदार व्यवहार रखती है,",
            "वह रानियों की भी रानी है और, सामी कहते हैं, सुख की सेज भोगती है।",
        ],
        "en": [
            "Call her the true bride who honors God alone,",
            "Keeping humble gaze fixed cleanly inside both eyes.",
            "Graceful and wise at both her parents' home and her Lord's—",
            "Queen of all queens, says Saami, she rests on bliss's couch.",
        ],
        "poetic_hi": (
            "भगवंत को जो माने मैं कहूं सुहागिन सोय,\n"
            "विनम्र नैनों बीच निहारती निरखत होय;\n"
            "ससुराल-मायके दोनों सहज सयानी जान—\n"
            "रानियों की रानी सामी सुख-सेज निधान।"
        ),
        "poetic_en": (
            "Call her true bride who sets the Lord above all else,\n"
            "Keeping humble watchful eyes anchored clean inside herself.\n"
            "Wise both in her birth-home and beside the Bridegroom's hall—\n"
            "Queen of queens, says Saami, resting blest past recall."
        ),
        "explanation_hi": "विनम्रता और लौकिक-आध्यात्मिक संतुलन साधने वाली आत्मा 'रानियों की रानी' बनती है।",
        "explanation_en": "Humility and balance between both homes crown the soul as queen of queens.",
    },
    {
        "uid": "saami_suhagani_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Suhagani (Alif)",
        "book_page": 270,
        "pdf_page": 779,
        "variants_note": "Part 2 Suhagani (Alif) #7",
        "lines_dev": [
            "बगवंत खे पाणे, तंहिंसां दावा नाहि का,",
            "सामी मिली तंहिंखे, सतु परदो लाही,",
            "पाणे सुखु सुहाग जो, कली ऐं काने,",
            "संसो मिटाई, झूले झरोखन में।",
        ],
        "lines_roman": [
            "bagavaṁta khe pāṇe, taṁhiṁsāṁ dāvā nāhi kā,",
            "sāmī milī taṁhiṁkhe, satu parado lāhī,",
            "pāṇe sukhu suhāga jo, kalī aiṁ kāne,",
            "saṁso miṭāī, jhūle jharokhana meṁ.",
        ],
        "hi": [
            "जो केवल भगवान को अपना पति मानती है, उससे किसी का कोई विवाद या दावा नहीं चलता,",
            "सामी कहते हैं, वह सत्य की राह पर पर्दा हटाकर प्रभु से जा मिली।",
            "अपने एकांत कोने में अखंड सुहाग का सुख पाकर,",
            "सारे संशय मिटाते हुए वह ऊँचे झरोखों में आनंद से झूलती है।",
        ],
        "en": [
            "No rival claim touches her who takes God as her own,",
            "Lifting the veil of truth, says Saami, she met Him straight.",
            "Finding wedded bliss inside her quiet corner nook—",
            "Clearing every doubt, she sways inside high balcony windows.",
        ],
        "poetic_hi": (
            "भगवंत को जो वरे उस पर न चले कोई दावा,\n"
            "सामी परदा उतार मिली उसे सच का बढ़ावा;\n"
            "एकांत कोने में पाया अखंड सुहाग-रंग—\n"
            "संशय मिटा झरोखों झूले प्रीतम के संग।"
        ),
        "poetic_en": (
            "No rival lays a claim on her who chooses God alone,\n"
            "Dropping the veil, she meets Him straight upon His quiet throne.\n"
            "Savoring wedded peace inside her private sunlit room—\n"
            "Doubts swept clear, she gently swings high past earthly gloom."
        ),
        "explanation_hi": "संसार के सारे दावे समाप्त होने पर साधिका ऊँचे झरोखों में निर्भय झूलती है।",
        "explanation_en": "Choosing God alone ends rival claims and lifts the soul to high serene windows.",
    },
    {
        "uid": "saami_suhagani_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Suhagani (Alif)",
        "book_page": 270,
        "pdf_page": 779,
        "variants_note": "fn.2 pati (husband/Lord); Part 2 Suhagani (Alif) #8",
        "lines_dev": [
            "जा शह खे रिझाए, मां सुहागणि सा चवां,",
            "अथे वेही आज्ञा में, आज्ञा में काल्हि,",
            "कॾी पाणु अदब सां, रहे लिव लाई,",
            "सहजी सा पाए, सामी सुखु सुहाग जो।",
        ],
        "lines_roman": [
            "jā śaha khe rijhāe, māṁ suhāgaṇi sā cavāṁ,",
            "athe vehī ājñā meṁ, ājñā meṁ kālhi,",
            "kaɗī pāṇu adaba sāṁ, rahe liva lāī,",
            "sahajī sā pāe, sāmī sukhu suhāga jo.",
        ],
        "hi": [
            "जो अपने स्वामी को प्रसन्न कर ले, मैं उसी को सच्ची सुहागिन कहता हूँ,",
            "आज भी वह प्रभु की आज्ञा में रहती है और कल भी उसी आज्ञा में बैठी थी।",
            "विनम्रता से अपने अहं को निकालकर वह सदा लिव लगाए रखती है—",
            "सामी कहते हैं, उसे सहज ही अखंड सुहाग का सुख मिल जाता है।",
        ],
        "en": [
            "Call her true bride who charms her sovereign Lord,",
            "Dwelling under His will today just as yesterday.",
            "Pulling ego out with reverence, holding longing straight—",
            "Effortlessly, says Saami, she wins lasting wedded joy.",
        ],
        "poetic_hi": (
            "जो शह को रिझाए वही सुहागिन कहलाए,\n"
            "आज और कल सदा प्रभु की आज्ञा निभाए;\n"
            "अदब संग अहं निकाल जोड़े रहे लिव-धार—\n"
            "सामी सहज ही पा जाए सुख सुहाग अपार।"
        ),
        "poetic_en": (
            "Count her true bride whose heart delights the sovereign King,\n"
            "Abiding gently in His will through everything.\n"
            "Removing pride in reverence to keep devotion true—\n"
            "Effortless wedded happiness dawns fresh and ever new."
        ),
        "explanation_hi": "हर दिन (कल और आज) अहं हटाकर प्रभु-आज्ञा में रहना ही सहज सुहाग की कुंजी है।",
        "explanation_en": "Steady humility under divine will across yesterday and today wins effortless joy.",
    },
    {
        "uid": "saami_suhagani_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Suhagani (Alif)",
        "book_page": 270,
        "pdf_page": 779,
        "variants_note": "Part 2 Suhagani (Alif) #9; eternal spring",
        "lines_dev": [
            "जंहिं रिझायो कंतु, आं सुहागणि सा चवां,",
            "चड़ही सुखमति सेज ते, खेले नितु बसंतु,",
            "पाए सुखु बे-अंतु, सामी सले कीनकी।",
        ],
        "lines_roman": [
            "jaṁhiṁ rijhāyo kaṁtu, āṁ suhāgaṇi sā cavāṁ,",
            "caṛahī sukhamati seja te, khele nitu basaṁtu,",
            "pāe sukhu be-aṁtu, sāmī sale kīnakī.",
        ],
        "hi": [
            "जिसने अपने प्रियतम पति को प्रसन्न कर लिया, मैं उसी को सच्ची सुहागिन मानता हूँ,",
            "सुख की सेज पर चढ़कर वह मानो नित्य वसंत का उत्सव खेलती है।",
            "सामी कहते हैं, वह अनंत सुख पाती है और उसका भेद किसी को नहीं सुनाती।",
        ],
        "en": [
            "Call her the true bride who won her Lord's glad heart,",
            "Climbing onto peace's bed, she plays eternal spring.",
            "Receiving endless joy, says Saami, she whispers not a word.",
        ],
        "poetic_hi": (
            "जिसने रिझा लिया कंत को वही सुहागिन संत,\n"
            "सुख-सेज पर चढ़कर खेले नित नूतन बसंत;\n"
            "सामी पाए बेअंत सुख कहे न किसी के पास—\n"
            "भीतर ही महकता रहे सदा सुहाग-विलास।"
        ),
        "poetic_en": (
            "Call her true bride who gladdened the Husband's willing heart,\n"
            "Resting on peace's couch where spring will never part.\n"
            "Receiving boundless joy, says Saami, silent as a rose—\n"
            "She keeps the garden's fragrance where no gossip blows."
        ),
        "explanation_hi": "'खेले नितु बसंतु'—सच्चे सुहाग में जीवन की हर ऋतु नित्य वसंत बन जाती है।",
        "explanation_en": "True union turns every season of life into an unbroken, quiet spring.",
    },
]
