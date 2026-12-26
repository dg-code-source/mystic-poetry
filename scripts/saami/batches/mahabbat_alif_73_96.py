#!/usr/bin/env python3
"""Batch 5.9n: Mahabbat (Alif) #73-96 (san_0570.pdf pp.672-679, book pp.163-170, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4).
24 visually proofed slokas; highlights include Koh-i-Noor diamond (#80),
no-bath-no-alms unity (#81), dry-land ocean crossing (#83), butter-churning
from the mind (#92, #94), and saints' cry of Haq (#95).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_alif_073",
        "sloka_num": 73,
        "orig_sloka_num": 73,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 163,
        "pdf_page": 672,
        "variants_note": "Part 2 Mahabbat (Alif) #73; 3-line sloka",
        "lines_dev": [
            "लोड़ी लधो जन, सामी सुपीरिनि खे,",
            "से छॾी दरदु दोसिन जो, हिक पलक न पासो कनि,",
            "सन्मुख सदा रहनि, कलफत कॾी जीअ मूं।",
        ],
        "lines_roman": [
            "loṛī ladho jana, sāmī supīrini khe,",
            "se chaɗī daradu dosini jo, hika palaka na pāso kani,",
            "sanmukha sadā rahani, kalaphata kaɗī jīa mūṁ.",
        ],
        "hi": [
            "जिन्होंने खोजकर अपने सुंदर प्रियतम को पा लिया, सामी कहते हैं,",
            "वे सखाओं-प्रियजन की पीड़ा भी एक पल को नहीं भूलते, न मुख मोड़ते हैं।",
            "चित्त से सारी चिंता निकालकर वे सदैव उसी के सन्मुख बने रहते हैं।",
        ],
        "en": [
            "Those who searched and won the lovely Beloved, says Saami,",
            "Never turn aside for a single blink from love's aching call.",
            "Clearing grief from the heart, they stay forever face to face.",
        ],
        "poetic_hi": (
            "खोज लिया जिन साधकों ने निज प्रियतम को आज,\n"
            "एक पलक न टालते प्रीतम के दर का काज;\n"
            "सामी सब संताप मेटकर बने सन्मुख धीर—\n"
            "मिली रहे मन-आँख सदा निज साजन के तीर।"
        ),
        "poetic_en": (
            "Seekers who have searched and won their dearest Friend at last,\n"
            "Never blink away from love or leave its threshold past.\n"
            "Emptying worry from the heart, says Saami, calm they stay—\n"
            "Forever facing straight ahead in love's unending day."
        ),
        "explanation_hi": "सच्ची खोज पूर्ण होने पर प्रेमी एक पल के लिए भी प्रियतम के सन्मुख भाव से नहीं डिगता।",
        "explanation_en": "Once found, the Beloved holds the lover's gaze steady without turning away for a blink.",
    },
    {
        "uid": "saami_mahabbat_alif_074",
        "sloka_num": 74,
        "orig_sloka_num": 74,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 163,
        "pdf_page": 672,
        "variants_note": "fn.1 ghurani (enter/linger), fn.2 pau (false duality); Part 2 Mahabbat (Alif) #74",
        "lines_dev": [
            "महबती मस्ताना, झूलनि झरोखन में,",
            "सामी सुपीरिनि री, बी सुधि रखनि कान,",
            "पल पल पीअनि प्रेम रसु, कॾी अविद्या आनु,",
            "वहनि मंझि जहान, सदा अलेपु कँवल जान।",
        ],
        "lines_roman": [
            "mahabatī mastānā, jhūlani jharokhana meṁ,",
            "sāmī supīrini rī, bī sudhi rakhani kāna,",
            "pala pala pīani prema rasu, kaɗī avidyā ānu,",
            "vahani maṁjhi jahāna, sadā alepu kaṁvala jāna.",
        ],
        "hi": [
            "मस्त प्रेमी आत्मा के झरोखों में आनंद से झूलते रहते हैं,",
            "सामी कहते हैं, सुंदर प्रियतम के सिवा उन्हें किसी दूसरी बात की सुध नहीं।",
            "अविद्या का भार निकालकर वे हर पल प्रेम-रस पीते हैं,",
            "और जगत में कमल की तरह सदैव निर्लेप होकर विचरते हैं।",
        ],
        "en": [
            "Intoxicated lovers sway inside high balcony windows,",
            "Holding, says Saami, no thought except the lovely Beloved.",
            "Shedding ignorance's weight, they sip love's nectar every instant—",
            "Drifting through the world unstained like a lotus on the pond.",
        ],
        "poetic_hi": (
            "मस्त प्रेमी झूलते रहें मन के झरोखे खोल,\n"
            "सामी प्रीतम बिन न जानें जग का दूजा बोल;\n"
            "अविद्या को दूर हटा पिएं प्रेम-रस नित्य—\n"
            "कमल-समान अलिप्त बहें भव-जल में अनित्य।"
        ),
        "poetic_en": (
            "Joyful lovers gently swing inside high casements bright,\n"
            "No other thought, says Saami, dims the Friend before their sight.\n"
            "Dropping blindness off, they drink fresh nectar every breath—\n"
            "Floating clean as lotus blooms above the mud of death."
        ),
        "explanation_hi": "कमल का रूपक बताता है कि प्रेमी संसार में सक्रिय रहते हुए भी अविद्या से अछूता रहता है।",
        "explanation_en": "Like a lotus rising cleanly through murky waters, the lover moves through earth unstained.",
    },
    {
        "uid": "saami_mahabbat_alif_075",
        "sloka_num": 75,
        "orig_sloka_num": 75,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 163,
        "pdf_page": 672,
        "variants_note": "Part 2 Mahabbat (Alif) #75; 3-line sloka",
        "lines_dev": [
            "महबती मस्ताना, रहनि पांहिंजे हाल में,",
            "बिना सिक सजन जी, बी सुधि रखनि कान,",
            "जीएं बालक नादान, सामी रहनि संसार में।",
        ],
        "lines_roman": [
            "mahabatī mastānā, rahani pāṁhiṁje hāla meṁ,",
            "binā sika sajana jī, bī sudhi rakhani kāna,",
            "jīeṁ bālaka nādāna, sāmī rahani saṁsāra meṁ.",
        ],
        "hi": [
            "मस्त प्रेमी अपने ही सहज हाल में रहते हैं,",
            "प्रियतम की चाहत के बिना उन्हें किसी और चीज़ की सुध नहीं रहती।",
            "सामी कहते हैं, वे अबोध शिशु की तरह सरल होकर संसार में रहते हैं।",
        ],
        "en": [
            "Rapt lovers quietly rest inside their own true state,",
            "Holding no memory alive besides longing for the Friend.",
            "Like innocent young children, says Saami, they walk the earth.",
        ],
        "poetic_hi": (
            "मस्त प्रेमी सदा टिके निज सहज सुहाने हाल,\n"
            "सजन-चाह बिन मन में न कोई दूजा ख्याल;\n"
            "भोले बालक-सा सरल सामी करे विहार—\n"
            "दुनिया के कपट-जाल से सदा रहे बाहर पार।"
        ),
        "poetic_en": (
            "Peaceful lovers simply keep their own unguarded grace,\n"
            "No longing lives beside the Friend inside that quiet space.\n"
            "Innocent as little children, says Saami, light they tread—\n"
            "Unburdened by the scheming masks the crowded markets spread."
        ),
        "explanation_hi": "चालाकी से रहित 'बालक नादान' जैसी निर्मलता सच्चे प्रेमी का सर्वोच्च लक्षण है।",
        "explanation_en": "Childlike innocence free of guile marks the soul completely steeped in love.",
    },
    {
        "uid": "saami_mahabbat_alif_076",
        "sloka_num": 76,
        "orig_sloka_num": 76,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 164,
        "pdf_page": 673,
        "variants_note": "Part 2 Mahabbat (Alif) #76; 3-line sloka",
        "lines_dev": [
            "महबती मस्ताना, रहनि पांहिंजे हाल में,",
            "सामी सुपीरिनि री, कलफत रखनि कान,",
            "जीएं बालक नादान, रहनि अलगु अचारी।",
        ],
        "lines_roman": [
            "mahabatī mastānā, rahani pāṁhiṁje hāla meṁ,",
            "sāmī supīrini rī, kalaphata rakhani kāna,",
            "jīeṁ bālaka nādāna, rahani alagu acārī.",
        ],
        "hi": [
            "मस्त प्रेमी अपने सहज भाव में लीन रहते हैं,",
            "सामी कहते हैं, सुंदर प्रियतम के बिना उन्हें किसी क्लेश की सुध नहीं।",
            "वे भोले बालक की भाँति सबसे निराले और निर्मल आचार वाले रहते हैं।",
        ],
        "en": [
            "Joyful lovers dwell serene inside their own true state,",
            "Caring not for worldly grief, says Saami, apart from the Friend.",
            "Like guileless children, they walk distinct in spotless ways.",
        ],
        "poetic_hi": (
            "मस्त प्रेमी मग्न रहें निज सहज अवस्था बीच,\n"
            "सुंदर प्रीतम बिन न जानें कोई कलेश या खीच;\n"
            "निष्पाप बालक की तरह आचार रखें निराल—\n"
            "सामी जग की धूल से रहें दूर सदा खुशहाल।"
        ),
        "poetic_en": (
            "Serene inside their natural state, those lovers go unstrained,\n"
            "No sorrow grips them, says Saami, except when love has waned.\n"
            "Guileless as a newborn child, their manners stay distinct—\n"
            "Untouched by market bitterness, in quiet beauty linked."
        ),
        "explanation_hi": "प्रियतम के सिवा कोई चिंता न रखने से साधक का आचरण बालक-सा निष्कलंक और निराला बन जाता है।",
        "explanation_en": "Caring only for the Beloved naturally shapes pure, uncorrupted conduct.",
    },
    {
        "uid": "saami_mahabbat_alif_077",
        "sloka_num": 77,
        "orig_sloka_num": 77,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 164,
        "pdf_page": 673,
        "variants_note": "fn.1 sabhini azana meṁ vyapaka (all-pervading), fn.2 aagi (beyond/before); Part 2 Mahabbat (Alif) #77",
        "lines_dev": [
            "महबती मखण, रहनि पांहिंजे हाल में,",
            "सामी जाणनि कोनको, सिक बिना साधन,",
            "कियाऊं वस विसाह सां, परची मनु पौणु,",
            "सभु अलगो सपुणां, ॾीओ ॾिनाऊं ॾेह में।",
        ],
        "lines_roman": [
            "mahabatī makhaṇa, rahani pāṁhiṁje hāla meṁ,",
            "sāmī jāṇani konako, sika binā sādhana,",
            "kiyāūṁ vasa visāha sāṁ, paracī manu pauṇu,",
            "sabhu alago sapuṇāṁ, ɗīo ɗināūṁ ɗeha meṁ.",
        ],
        "hi": [
            "मक्खन-से कोमल प्रेमी अपने सहज हाल में विराजते हैं,",
            "सामी कहते हैं, प्रेम की चाहत के सिवा वे कोई दूसरा साधन नहीं जानते।",
            "विश्वास के साथ उन्होंने अपने मन और प्राण-वायु को वश में कर लिया,",
            "सारे सपनों से न्यारा दीपक उन्होंने अपने ही देश में जगमगाता देख लिया।",
        ],
        "en": [
            "Butter-soft lovers quietly abide in their true state,",
            "Knowing no discipline, says Saami, besides love's longing.",
            "Through steady faith they tamed both restless mind and breath,",
            "Sighting a lamp distinct from dreams shining inside their home.",
        ],
        "poetic_hi": (
            "मक्खन-निर्मल प्रेमी रहें निज सहज अवस्था बीच,\n"
            "लगन बिना न साधना कोई मन के भीतर सींच;\n"
            "विश्वास संग वश किए मन और पवन-प्रवाह—\n"
            "स्वप्नों से न्यारा दीप देखा निज देश में आहा।"
        ),
        "poetic_en": (
            "Soft as butter, lovers hold their own unbroken calm,\n"
            "Longing alone replaces every rite or outward psalm.\n"
            "With steady trust they harmonized both breath and wandering mind—\n"
            "And saw a lamp beyond all dreams blaze brightly close behind."
        ),
        "explanation_hi": "गहरी चाहत ही मन और प्राण को साधकर भीतर के स्वप्नातीत दीपक का दर्शन कराती है।",
        "explanation_en": "Sincere longing alone harmonizes mind and breath, lighting the lamp beyond every dream.",
    },
    {
        "uid": "saami_mahabbat_alif_078",
        "sloka_num": 78,
        "orig_sloka_num": 78,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 164,
        "pdf_page": 673,
        "variants_note": "Part 2 Mahabbat (Alif) #78",
        "lines_dev": [
            "महबती मतलबु, कहिंसां रखनि कीनकी,",
            "रहे जंहिंजे रूह में, रातियां ॾीहां रब्बु,",
            "ॻाल्हयूं कनि अरश जूं, अजायबु अजबु,",
            "लोड़ी लाथे लोकु लक़बु, तां भी मस्त रहनि महराण में।",
        ],
        "lines_roman": [
            "mahabatī matalabu, kahiṁsāṁ rakhani kīnakī,",
            "rahe jaṁhiṁje rūha meṁ, rātiyāṁ ɗīhāṁ rabbu,",
            "ɠālhyūṁ kani araśa jūṁ, ajāyabu ajabu,",
            "loṛī lāthe loku laqabu, tāṁ bhī masta rahani maharāṇa meṁ.",
        ],
        "hi": [
            "सच्चे प्रेमी किसी से कोई स्वार्थ नहीं रखते,",
            "जिनकी आत्मा में रात-दिन स्वयं परमात्मा बसता है।",
            "वे परम आकाश (अर्श) की अद्भुत और विस्मयकारी बातें करते हैं,",
            "लोग भले ही उनके पीछे नाम या ताने चिपकाएँ, वे महासागर में मस्त रहते हैं।",
        ],
        "en": [
            "Lovers harbor no self-interest toward a single soul,",
            "Because the Lord lives in their spirit both night and day.",
            "They speak astonishing wonders drawn from the highest throne—",
            "Let crowds hunt titles to mock them, still they revel in the sea.",
        ],
        "poetic_hi": (
            "न रखें किसी से स्वार्थ वे जिनके मन में रब,\n"
            "रात-दिन भीतर बसे प्रभु तो किसका होय तलब;\n"
            "करें अर्श की अजब कथाएं विस्मय-भरी अपार—\n"
            "जग लगाए ताने कितने, मस्त रहें सागर-धार।"
        ),
        "poetic_en": (
            "No favor binds the lovers whose own soul houses the Lord,\n"
            "Day and night His presence leaves no room for earth's reward.\n"
            "They tell astonishing stories from the sky's most lofty floor—\n"
            "Let critics cast their mocking names, they drift far out from shore."
        ),
        "explanation_hi": "जिसके भीतर ईश्वरीय सान्निध्य है, उसकी वाणी उच्च लोक की होती है और लोक-अपवाद उसे छू नहीं पाता।",
        "explanation_en": "Filled with God, the lover speaks from the highest sky and shrugs off public slander.",
    },
    {
        "uid": "saami_mahabbat_alif_079",
        "sloka_num": 79,
        "orig_sloka_num": 79,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 165,
        "pdf_page": 674,
        "variants_note": "Note '*' in scan: line 3 absent in one manuscript (Giyani); Part 2 Mahabbat (Alif) #79",
        "lines_dev": [
            "महबती मौलाज, कहिंजा थियनि कीनकी,",
            "रखनि न रतीअ जेतरी, बिना दरसन हाज,",
            "परचे कियाउ पांहिंजा, सामी चए सभु काज,",
            "अलइती आवाजु, बिना कननि यार सां।",
        ],
        "lines_roman": [
            "mahabatī maulāja, kahiṁjā thiyani kīnakī,",
            "rakhani na ratīa jetarī, binā darasana hāja,",
            "parace kiyāu pāṁhiṁjā, sāmī cae sabhu kāja,",
            "alaītī āvāju, binā kanani yāra sāṁ.",
        ],
        "hi": [
            "आत्म-निर्भर प्रेमी किसी के मोहताज नहीं होते,",
            "दर्शन के सिवा उन्हें रत्ती भर भी कोई अन्य आवश्यकता नहीं।",
            "सामी कहते हैं, आत्म-बोध में उन्होंने अपने सारे कार्य सिद्ध कर लिए,",
            "और बिना कानों के प्रियतम की अनोखी आवाज़ सुनते हैं।",
        ],
        "en": [
            "Free-born lovers depend on no one beneath the sky,",
            "Holding not a grain of need beyond the Beloved's sight.",
            "Through direct knowing, says Saami, every task stands complete—",
            "Hearing the Friend's unearthly voice without physical ears.",
        ],
        "poetic_hi": (
            "प्रेमी किसी के मोहताज न बनें कभी संसार,\n"
            "दर्शन बिन रत्ती भर भी न रखें दूजी दरकार;\n"
            "आत्म-परख से सामी सध गए सारे मन के काज—\n"
            "बिना कान सुनते हैं वे प्रीतम की अद्भुत आवाज़।"
        ),
        "poetic_en": (
            "No lover begs reliance on a passing mortal king,\n"
            "Needing not a mustard-seed beyond what sight can bring.\n"
            "All duties end in knowing, says Saami, clear and whole—\n"
            "Hearing the Friend's soft melody without an ear in the soul."
        ),
        "explanation_hi": "'बिना कननि आवाज़'—अनाहत नाद और अंतर-श्रवण का संकेत है जो किसी बाहरी सहारे का मोहताज नहीं।",
        "explanation_en": "Hearing the Beloved without ears points to inner resonance independent of outer needs.",
    },
    {
        "uid": "saami_mahabbat_alif_080",
        "sloka_num": 80,
        "orig_sloka_num": 80,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 165,
        "pdf_page": 674,
        "variants_note": "Part 2 Mahabbat (Alif) #80; famous Koh-i-Noor diamond image",
        "lines_dev": [
            "महबतिनि मजकूरु, सामी सभु सही कियो,",
            "ॾिनाऊं ॾेह में, नीलमु ऐं कोहिनूरु,",
            "कहिं अखियूं कनी जेतरी, बधरो कनि न पूरु,",
            "सो कीएं सलि सूरु, जंहिं कारण जोगी थिया।",
        ],
        "lines_roman": [
            "mahabatini majakūru, sāmī sabhu sahī kiyo,",
            "ɗināūṁ ɗeha meṁ, nīlamu aiṁ kohinūru,",
            "kahiṁ akhiyūṁ kanī jetarī, badharo kani na pūru,",
            "so kīeṁ sali sūru, jaṁhiṁ kāraṇa jogī thiyā.",
        ],
        "hi": [
            "प्रेमियों ने, सामी कहते हैं, सारी सच्चाई को स्वयं जान-परख लिया,",
            "उन्होंने अपने ही अंतर्देश में नीलम और कोहिनूर जैसे रत्न देख लिए।",
            "आँखों से वे तनिक भी गर्व या दिखावा नहीं करते, न ही किसी से होड़ लगाते,",
            "वे उस गुप्त विरह-पीड़ा को कैसे प्रकट करें जिसके लिए उन्होंने योग धारण किया?",
        ],
        "en": [
            "Those noted lovers verified the whole truth firsthand,",
            "Sighting sapphire and Koh-i-Noor inside their very realm.",
            "Not even by an eye-blink do they boast or crowd the stage—",
            "How could they speak the hidden ache that turned them into yogis?",
        ],
        "poetic_hi": (
            "प्रेमियों ने स्वयं परख लिया सारा सच्चा भेद,\n"
            "भीतर ही देखा नीलम और कोहिनूर का तेज;\n"
            "न आँख से दिखावा करें न जग में शोर मचाएं—\n"
            "जिस पीड़ा से जोगी बने वह किसे सुनाने जाएं।"
        ),
        "poetic_en": (
            "True lovers proved the mystery within their living sight,\n"
            "Finding sapphire and Koh-i-Noor blazing clean and bright.\n"
            "Yet not a glance advertises the treasure deep inside—\n"
            "How could they name the quiet ache that sent them past all pride?"
        ),
        "explanation_hi": "सामी अठारहवीं सदी के प्रसिद्ध रत्न 'कोहिनूर' की उपमा देकर अंतःकरण की अनमोल आभा को दर्शाते हैं।",
        "explanation_en": "Invoking sapphire and the famed Koh-i-Noor captures the priceless inner jewel lovers guard in silence.",
    },
    {
        "uid": "saami_mahabbat_alif_081",
        "sloka_num": 81,
        "orig_sloka_num": 81,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 165,
        "pdf_page": 674,
        "variants_note": "Part 2 Mahabbat (Alif) #81",
        "lines_dev": [
            "महबतिनि परमाण, परची लधो पूरे बी,",
            "जिती लूण मान नाहि का, नको दानु इस्नानु,",
            "नको जीअ न ईशु को, नको गिआनु धियानु,",
            "सामी चए समानु, पूरणु वसे परमातमा।",
        ],
        "lines_roman": [
            "mahabatini paramāṇa, paracī ladho pūre bī,",
            "jitī lūṇa māna nāhi kā, nako dānu isnānu,",
            "nako jīa na īśu ko, nako giānu dhiyānu,",
            "sāmī cae samānu, pūraṇu vase paramātamā.",
        ],
        "hi": [
            "सच्चे प्रेमियों ने प्रमाणपूर्वक परखकर उस पूर्ण तत्व को पा लिया,",
            "जहाँ न मान-अपमान का भेद है, न दान और तीर्थ-स्नान का कर्मकांड।",
            "न वहाँ अलग जीव है, न अलग ईश्वर, न ज्ञान-ध्यान की द्वैत साधना—",
            "सामी कहते हैं, वहाँ एक समान पूर्ण परमात्मा ही सर्वत्र विराजता है।",
        ],
        "en": [
            "By direct proof the lovers gained the Whole completely,",
            "Where neither pride nor honor dwells, nor alms nor sacred baths.",
            "No separate soul or Lord stands there, no study or tranced pose—",
            "Only, says Saami, the equal, boundless Self pervades all.",
        ],
        "poetic_hi": (
            "प्रेमियों ने परख के पाया पूर्ण प्रमाण,\n"
            "जहाँ न मान-अभिमान है न दान न तीर्थ-स्नान;\n"
            "न कोई जीव न ईश पृथक, न ज्ञान-ध्यान की रीत—\n"
            "सामी एक समान बसे पूर्ण प्रभु असीम अतीत।"
        ),
        "poetic_en": (
            "By tested proof the lovers reached the realm complete and clear,\n"
            "Where pride and titles vanish, with alms and river pier.\n"
            "Neither separate soul nor God, nor doctrine marks the place—\n"
            "One boundless Presence evenly fills all unending space."
        ),
        "explanation_hi": "परम अद्वैत में दान, स्नान, यहाँ तक कि जीव-ईश्वर का द्वैत भी गलकर एक ही पूर्ण चेतना रह जाती है।",
        "explanation_en": "In full non-duality even the split between soul and Lord dissolves into one even Presence.",
    },
    {
        "uid": "saami_mahabbat_alif_082",
        "sloka_num": 82,
        "orig_sloka_num": 82,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 166,
        "pdf_page": 675,
        "variants_note": "fn.1 tamam polara (utterly empty), fn.2 tiyagi (renouncer); Part 2 Mahabbat (Alif) #82",
        "lines_dev": [
            "महबतिनि कों मेत, पलक पराहूं न लगे,",
            "लख लखाई सतगुरूअ, जन ते परम प्रीत,",
            "ॾेई कंधि कलिप खे, थिया सीतल सुचेत,",
            "ग्रसत मंझि अलेपु, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "mahabatini koṁ meta, palaka parāhūṁ na lage,",
            "lakha lakhāī satagurūa, jana te parama prīta,",
            "ɗeī kaṁdhi kalipa khe, thiyā sītala suceta,",
            "grasata maṁjhi alepu, sadā rahani sāmī cae.",
        ],
        "hi": [
            "प्रेमियों को प्रियतम का दर्शन एक पल को भी दूर नहीं लगता,",
            "सतगुरु ने जिस पर कृपा की, उसने उस अनंत प्रेम को प्रत्यक्ष देख लिया।",
            "कल्पना को पीठ दिखाकर वे शीतल और जाग्रत चेतन हो गए,",
            "और गृहस्थ जीवन में रहते हुए भी, सामी कहते हैं, सदा निर्लेप रहते हैं।",
        ],
        "en": [
            "To lovers the Beloved never feels a blink away,",
            "Once the true Guru lets them witness highest love firsthand.",
            "Turning from fantasy, they grow cool and fully awake—",
            "Living amid household life, says Saami, forever unstained.",
        ],
        "poetic_hi": (
            "प्रेमियों से प्रीतम कभी एक पल दूर न होय,\n"
            "सतगुरु परम प्रीत दिखाकर हरता सारा मोह;\n"
            "कल्पना त्याग शीतल हुए, सचेत नित्य निवास—\n"
            "सामी गृहस्थ बीच अलिप्त रहें ज्यों निर्मल आकाश।"
        ),
        "poetic_en": (
            "Not even by an eyelash does the Friend feel far from love,\n"
            "Once the Guru reveals directly the grace that shines above.\n"
            "They turn away from daydream webs and wake serene and cool—\n"
            "Untouched inside a household roof beside the busy pool."
        ),
        "explanation_hi": "सामी गृहस्थ जीवन के भीतर ही अलिप्त रहकर परम प्रेम के प्रत्यक्ष दर्शन की प्रशंसा करते हैं।",
        "explanation_en": "Saami celebrates living awake and unstained right inside ordinary household duties.",
    },
    {
        "uid": "saami_mahabbat_alif_083",
        "sloka_num": 83,
        "orig_sloka_num": 83,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 166,
        "pdf_page": 675,
        "variants_note": "Part 2 Mahabbat (Alif) #83; 3-line sloka",
        "lines_dev": [
            "मिठो लगो मारूं, महबतिनि जे मन खे,",
            "समझायाऊं सामी सची, दरसन जो दारूं,",
            "तार मंझूं तारूं, लंघिया लख अगम जी।",
        ],
        "lines_roman": [
            "miṭho lago mārūṁ, mahabatini je mana khe,",
            "samajhāyāūṁ sāmī sacī, darasana jo dārūṁ,",
            "tāra maṁjhūṁ tārūṁ, laṁghiyā lakha agama jī.",
        ],
        "hi": [
            "प्रेमियों के मन को अपने मरुवासी प्रियतम का नाम अत्यंत मीठा लगा,",
            "सामी कहते हैं, उन्होंने दर्शन की सच्ची औषधि को अच्छी तरह पहचान लिया।",
            "वे गहरे भंवर-सागर को तैरकर उस अगम्य देश की सीमा पार कर गए।",
        ],
        "en": [
            "Sweet felt the homeland Lord to lovers' eager hearts,",
            "They understood, says Saami, the true medicine of sight.",
            "Swimming through deep currents, they crossed the boundless shore.",
        ],
        "poetic_hi": (
            "मारू प्रीतम मीठा लगे प्रेमियों के चित्त बीच,\n"
            "दर्शन की सच्ची दवा वे पीते जी-भर सींच;\n"
            "सामी गहरे भंवर तैरकर लांघें अगम पयार—\n"
            "पहुंचे सीधे प्रीतम के अनंत सागर-पार।"
        ),
        "poetic_en": (
            "Sweet rings the desert Beloved inside a lover's chest,\n"
            "They know the healing medicine of seeing brings true rest.\n"
            "Swimming across the deepest whirl, says Saami, bold they pass—\n"
            "Straight to the shoreless country beyond time's fragile glass."
        ),
        "explanation_hi": "'मारूं' (सिंधी काव्य का प्रियतम प्रतीक) और 'दरसन जो दारूं'—दर्शन ही विरह-रोग की अचूक दवा है।",
        "explanation_en": "Invoking Sindhi poetry's Beloved 'Maru', Saami names vision itself as longing's healing medicine.",
    },
    {
        "uid": "saami_mahabbat_alif_084",
        "sloka_num": 84,
        "orig_sloka_num": 84,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 166,
        "pdf_page": 675,
        "variants_note": "Part 2 Mahabbat (Alif) #84; closely parallels #85",
        "lines_dev": [
            "वइरो कूड़ो कपटु, महबतीअ जे मन मूं,",
            "लाई लिव सचीअ सां, ओल्हियो अविद्या पटु,",
            "परची ॾिनाईं पाण में, पिरिनि खे परघटु,",
            "भजी ममत मस्तु, सामी मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "vairo kūṛo kapaṭu, mahabatīa je mana mūṁ,",
            "lāī liva sacīa sāṁ, olhiyo avidyā paṭu,",
            "paracī ɗināīṁ pāṇa meṁ, pirini khe paraghaṭu,",
            "bhajī mamata mastu, sāmī miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "प्रेमी के मन से सारा झूठ और कपट सदा के लिए निकल गया,",
            "सत्य में सच्ची लिव लगाने से अविद्या का परदा दूर हट गया।",
            "उसने अपने ही भीतर प्रियतम का साक्षात् प्रत्यक्ष दर्शन पा लिया,",
            "ममता के भागते ही, सामी कहते हैं, वह मस्त होकर निज-स्वरूप में मिल गया।",
        ],
        "en": [
            "All deceit and falsehood fled the lover's open heart,",
            "Devotion bound to truth rolled back the veil of ignorance.",
            "Inside himself he sighted the Beloved shining plain,",
            "As pride ran off, says Saami, he merged into his Form.",
        ],
        "poetic_hi": (
            "प्रेमी-मन से भाग गया सारा कपट और झूठ,\n"
            "सच्ची लगन के लगते ही अविद्या-पट गया टूट;\n"
            "अपने ही भीतर पा लिया प्रगट प्रियतम-रूप—\n"
            "ममता मिटी तो सामी मिला निज स्वरूप अनूप।"
        ),
        "poetic_en": (
            "Every shade of falsehood left the lover's quiet breast,\n"
            "Steady love for truth pulled back the veil that dimmed his rest.\n"
            "Within himself the shining Friend appeared in open sight—\n"
            "As clinging broke, says Saami, he blended into light."
        ),
        "explanation_hi": "सत्य में लिव लगाते ही अविद्या का आवरण और कपट दोनों गिर जाते हैं और आत्म-स्वरूप प्रत्यक्ष होता है।",
        "explanation_en": "Steady devotion to truth tears away illusion's veil, unveiling the Beloved inside.",
    },
    {
        "uid": "saami_mahabbat_alif_085",
        "sloka_num": 85,
        "orig_sloka_num": 85,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 167,
        "pdf_page": 676,
        "variants_note": "Part 2 Mahabbat (Alif) #85; companion variant to #84",
        "lines_dev": [
            "वइरो कूड़ो कपटु, महबतीअ जे मन मूं,",
            "लाथाईं गुर गिआन सां, सामी अविद्या पटु,",
            "परची ॾिनाईं पाण में, पिरिनि खे परघटु,",
            "कॾी वीनो हटु, सौदो सार अपार जो।",
        ],
        "lines_roman": [
            "vairo kūṛo kapaṭu, mahabatīa je mana mūṁ,",
            "lāthāīṁ gura giāna sāṁ, sāmī avidyā paṭu,",
            "paracī ɗināīṁ pāṇa meṁ, pirini khe paraghaṭu,",
            "kaɗī vīno haṭu, saudo sāra apāra jo.",
        ],
        "hi": [
            "प्रेमी के चित्त से सारा झूठ और कपट निकल गया,",
            "गुरु के ज्ञान से, सामी कहते हैं, उसने अविद्या का परदा उतार फेंका।",
            "अपने ही भीतर प्रियतम को साक्षात् देखकर,",
            "उसने असीम सार-तत्व का सौदा कर माया की दुकान समेट दी।",
        ],
        "en": [
            "All deceit and falsehood fled the lover's open heart,",
            "By Guru-wisdom, says Saami, he stripped illusion's veil.",
            "Beholding the Beloved manifested right inside himself,",
            "He closed the worldly shop to trade in boundless essence.",
        ],
        "poetic_hi": (
            "कपट-झूठ मन से गया गुरु-ज्ञान की चोट,\n"
            "सामी अविद्या-पट गिरा मिट गई सारी खोट;\n"
            "भीतर ही प्रत्यक्ष हुए प्रियतम कृपा-निधान—\n"
            "अपार सार का सौदा कर समेटा जगत-दुकान।"
        ),
        "poetic_en": (
            "Deceit fled cleanly from the heart at Guru-wisdom's touch,\n"
            "Stripping off illusion's veil that hid the light so much.\n"
            "Inside himself the shining Friend stood manifest and true—\n"
            "He shut the shop of fleeting trade for what is endlessly new."
        ),
        "explanation_hi": "'सौदो सार अपार जो'—सांसारिक व्यापार समेटकर असीम सत्य का सौदा करना ही जीवन की सच्ची कमाई है।",
        "explanation_en": "Trading in boundless essence makes closing the shop of illusions effortless.",
    },
    {
        "uid": "saami_mahabbat_alif_086",
        "sloka_num": 86,
        "orig_sloka_num": 86,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 167,
        "pdf_page": 676,
        "variants_note": "Part 2 Mahabbat (Alif) #86",
        "lines_dev": [
            "महबतिनि जो मनु, सीतलु रहे सुभाअ में,",
            "सामी कनि सरूप जो, बिना भेद भजनु,",
            "घट वधि वाईअ वाचु खे, कलपी ॾियनि न कनु,",
            "कॾी कालो पणु, ॾिसनि अलेहु अन खे।",
        ],
        "lines_roman": [
            "mahabatini jo manu, sītalu rahe subhāa meṁ,",
            "sāmī kani sarūpa jo, binā bheda bhajanu,",
            "ghaṭa vadhi vāīa vācu khe, kalapī ɗiyani na kanu,",
            "kaɗī kālo paṇu, ɗisani alehu ana khe.",
        ],
        "hi": [
            "सच्चे प्रेमियों का मन अपने सहज स्वभाव में शीतल रहता है,",
            "सामी कहते हैं, वे बिना किसी भेदभाव के परम स्वरूप का भजन करते हैं।",
            "कम या अधिक बोलने वाली निंदा-स्तुति की बातों पर वे कान नहीं धरते,",
            "मन का अंधेरा हटाकर वे उस निर्लिप्त असीम को देखते हैं।",
        ],
        "en": [
            "Lovers keep a heart grown cool inside its native poise,",
            "Singing praise, says Saami, without bias to the one true Form.",
            "They lend no ear to gossip's shifting words of more or less—",
            "Wiping dark pride clean, they see the boundless Unstained One.",
        ],
        "poetic_hi": (
            "प्रेमी का मन शीतल रहे सहज स्वभाव समाय,\n"
            "सामी बिना किसी भेद के निज स्वरूप को गाय;\n"
            "घट-बढ़ लोक-वचन पर कभी न धरता कान—\n"
            "अंधेरा मन से धोकर देखे अनंत अलिप्त महान।"
        ),
        "poetic_en": (
            "Cool rests the lover's quiet mind inside its natural home,\n"
            "Praising One unbroken Form wherever footsteps roam.\n"
            "No ear attends the rising noise of petty blame or praise—\n"
            "Clearing darkness out, he sees the spotless One always."
        ),
        "explanation_hi": "निंदा-स्तुति से कान मोड़ने और भेदभाव छोड़ने पर ही मन में स्थायी शीतलता आती है।",
        "explanation_en": "Ignoring fickle gossip and dropping bias leaves the mind naturally cool and clear.",
    },
    {
        "uid": "saami_mahabbat_alif_087",
        "sloka_num": 87,
        "orig_sloka_num": 87,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 167,
        "pdf_page": 676,
        "variants_note": "Part 2 Mahabbat (Alif) #87; 3-line sloka",
        "lines_dev": [
            "महबतिनि सभु मतु, लय किया तंहिं लख में,",
            "जंहिं लूण मान नाहिन का, लगी पंजई लत,",
            "हद परे बेहद, पातो पदु प्राण चए।",
        ],
        "lines_roman": [
            "mahabatini sabhu matu, laya kiyā taṁhiṁ lakha meṁ,",
            "jaṁhiṁ lūṇa māna nāhina kā, lagī paṁjaī lata,",
            "hada pare behada, pāto padu prāṇa cae.",
        ],
        "hi": [
            "प्रेमियों ने अपनी सारी बुद्धि उस अलक्ष्य अनंत में लीन कर दी,",
            "जहाँ मान-अपमान का कोई भेद नहीं और पाँचों इंद्रियाँ शांत हो गईं।",
            "सीमा के पार उस असीम पद को पाकर, सामी (प्राण) कहते हैं, वे कृतार्थ हुए।",
        ],
        "en": [
            "Lovers dissolved their entire mind inside the Unseen One,",
            "Where pride has gone and all five restless senses come to heel.",
            "Beyond all bounds they won the boundless seat, says Saami.",
        ],
        "poetic_hi": (
            "सारी बुद्धि लीन करी उसी अलक्ष्य के ध्यान,\n"
            "पाँचों इंद्रियाँ शांत हुईं मिटा सभी अभिमान;\n"
            "सीमा-पार असीम पद पा गए साधक धीर—\n"
            "सामी अब कोई भटकाव नहीं उस अमृत तीर।"
        ),
        "poetic_en": (
            "They melted every thought inside the Unseen endless sky,\n"
            "Where honor fades and all five senses gently lay down their cry.\n"
            "Past every border, says Saami, their spirits claimed the throne—\n"
            "The boundless state no fence of time could ever keep as own."
        ),
        "explanation_hi": "सीमित बुद्धि और पाँचों इंद्रियों को शांत करने पर ही हद के पार बेहद पद की प्राप्ति होती है।",
        "explanation_en": "Silencing intellect and the five senses unlocks the boundless seat beyond limits.",
    },
    {
        "uid": "saami_mahabbat_alif_088",
        "sloka_num": 88,
        "orig_sloka_num": 88,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 168,
        "pdf_page": 677,
        "variants_note": "Part 2 Mahabbat (Alif) #88; 3-line sloka",
        "lines_dev": [
            "महबतिनि मारी, टुभी दिल दरियाह में,",
            "लालु लधाऊं अमुल्हो, परम री यारी,",
            "सामी विसु सारी, जाणनि तेज तंहिं जो।",
        ],
        "lines_roman": [
            "mahabatini mārī, ṭubhī dila dariyāha meṁ,",
            "lālu ladhāūṁ amulho, parama rī yārī,",
            "sāmī visu sārī, jāṇani teja taṁhiṁ jo.",
        ],
        "hi": [
            "प्रेमियों ने अपने ही हृदय-सागर में गहरी डुबकी लगाई,",
            "और परम प्रीतम की मैत्री से अमूल्य लाल खोज निकाला।",
            "सामी कहते हैं, संसार के विष को भूलकर वे उसी के तेज को पहचानते हैं।",
        ],
        "en": [
            "Lovers took a daring plunge into the river of the heart,",
            "Hauling up a priceless ruby forged in highest friendship.",
            "Forgetting worldly poison, says Saami, they know only His glow.",
        ],
        "poetic_hi": (
            "दिल-दरिया में डुबकी मार लाए अमोलक लाल,\n"
            "परम यार की प्रीति से निखरा जीवन-हाल;\n"
            "संसार का विष भुला दिया सामी रहे अचेत—\n"
            "पहचानें केवल उसी का तेज निर्मल और स्वेत।"
        ),
        "poetic_en": (
            "They plunged straight down inside the river flowing through the chest,\n"
            "And brought up friendship's priceless ruby glowing bright and blessed.\n"
            "Forgetting worldly venom, says Saami, calm they stay—\n"
            "Knowing only the steady shine that turns the dark to day."
        ),
        "explanation_hi": "'दिल दरियाह'—हृदय-सागर में उतरने पर ही अमूल्य रत्न मिलता है और सांसारिक विष विस्मृत हो जाता है।",
        "explanation_en": "Diving deep into the heart's own ocean recovers the gem that makes worldly poison fade.",
    },
    {
        "uid": "saami_mahabbat_alif_089",
        "sloka_num": 89,
        "orig_sloka_num": 89,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 168,
        "pdf_page": 677,
        "variants_note": "Part 2 Mahabbat (Alif) #89",
        "lines_dev": [
            "लोभ लहर लोड़े, कोड़िनि थिया केतरा,",
            "सामी रखियो सुकान खे, कहिं महबती मोड़े,",
            "बंधन सभु बियाईअ जा, छॾियाईं छोड़े,",
            "वेहनो जंग जोड़े, लंघी पार पिरिनि सां।",
        ],
        "lines_roman": [
            "lobha lahara loṛe, koṛini thiyā ketarā,",
            "sāmī rakhiyo sukāna khe, kahiṁ mahabatī moṛe,",
            "baṁdhana sabhu biyāīa jā, chaɗiyāīṁ choṛe,",
            "vehano jaṁga joṛe, laṁghī pāra pirini sāṁ.",
        ],
        "hi": [
            "लोभ की लहर ने करोड़ों लोगों को बहाकर डुबो दिया,",
            "पर सामी कहते हैं, किसी बिरले प्रेमी ने दृढ़ता से पतवार थामकर नाव मोड़ ली।",
            "द्वैत के सारे बंधनों को झटककर उसने खोल दिया,",
            "और साधना की कमर कसकर प्रियतम संग उस पार उतर गया।",
        ],
        "en": [
            "Greed's fierce wave swept countless millions off their course,",
            "Rare is the lover, says Saami, who gripped the helm and steered.",
            "Casting loose every binding knot born of duality,",
            "He braced himself and crossed the tide beside the Beloved.",
        ],
        "poetic_hi": (
            "लोभ-लहर में बह गए करोड़ों जीव अनेक,\n"
            "सामी किसी प्रेमी ने ही थामा पतवार विवेक;\n"
            "द्वैत के बंधन काट सब किया मुक्त संसार—\n"
            "साधना-युद्ध जीतकर उतरा प्रीतम-पार।"
        ),
        "poetic_en": (
            "Greed's roaring crest swept millions off toward a rocky shore,\n"
            "Yet one true lover held the helm and steered past storm's roar.\n"
            "Cutting every knot that kept duality in place—\n"
            "He braced his boat and crossed the flood beside the Friend's embrace."
        ),
        "explanation_hi": "लोभ की धार में विवेक-प्रेम की पतवार थामने वाला ही द्वैत के बंधन तोड़कर पार उतरता है।",
        "explanation_en": "Steadying the helm against greed breaks duality's knots and carries the lover safely across.",
    },
    {
        "uid": "saami_mahabbat_alif_090",
        "sloka_num": 90,
        "orig_sloka_num": 90,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 168,
        "pdf_page": 677,
        "variants_note": "fn.1 luṛhī (drifted); Part 2 Mahabbat (Alif) #90",
        "lines_dev": [
            "लेखे मंझि लुड़ी, विया जीअ जहान जा,",
            "अंदर ॾिनो अलेख खे, कहिं महबती मुड़ी,",
            "सामी जंहिंजे साध संगि, अविद्या गंद जुड़ी,",
            "जाॻी रहियो जुड़ी, पाणु वराई पाण सां।",
        ],
        "lines_roman": [
            "lekhe maṁjhi luṛī, viyā jīa jahāna jā,",
            "aṁdara ɗino alekha khe, kahiṁ mahabatī muṛī,",
            "sāmī jaṁhiṁje sādha saṁgi, avidyā gaṁda juṛī,",
            "jāɠī rahiyo juṛī, pāṇu varāī pāṇa sāṁ.",
        ],
        "hi": [
            "संसार के सारे जीव लेन-देन और कर्म-लेखे में ही बह गए,",
            "पर किसी बिरले प्रेमी ने भीतर मुड़कर उस अलेख प्रभु को देख लिया।",
            "सामी कहते हैं, साधु-संग में उसकी अविद्या की गाँठ खुल गई,",
            "और जागकर वह स्वयं अपने ही आत्म-स्वरूप से जुड़ गया।",
        ],
        "en": [
            "Caught in ledgers, living souls drifted down the world,",
            "Only some rare lover turned within to see the Unwritten One.",
            "In saints' company, says Saami, ignorance's knot unlaced—",
            "Awake at last, he wedded Self directly unto Self.",
        ],
        "poetic_hi": (
            "कर्म-लेखे की धार में बहे सभी जन आज,\n"
            "बिरले प्रेमी मुड़ चले देख अलेख का ताज;\n"
            "संत-संग से खुल गई अविद्या की सब गांठ—\n"
            "सामी जागकर जुड़ गया निज आत्म-स्वरूप साठ।"
        ),
        "poetic_en": (
            "Worldly ledgers swept the crowd down time's relentless stream,\n"
            "Till one rare lover turned within and caught the Unwritten gleam.\n"
            "In saints' warm company the knot of blindness came undone—\n"
            "Awake, says Saami, Self embraced itself and stood as One."
        ),
        "explanation_hi": "'पाणु वराई पाण सां'—भीतर मुड़कर अविद्या की गाँठ खुलने पर आत्मा स्वयं से ही एकरूप हो जाती है।",
        "explanation_en": "Turning inward loosens ignorance's knot so the Self joins itself directly.",
    },
    {
        "uid": "saami_mahabbat_alif_091",
        "sloka_num": 91,
        "orig_sloka_num": 91,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 169,
        "pdf_page": 678,
        "variants_note": "Part 2 Mahabbat (Alif) #91",
        "lines_dev": [
            "विया सभु लोक लुड़ी, अविद्या जी आराह में,",
            "जंहिंमूं न लधी हिकड़ी, सामी जल फुरी,",
            "चड़हियो चेतन चित ते, को महबती मुड़ी,",
            "जंहिंजी गंड छुड़ी, पई साध संगत में।",
        ],
        "lines_roman": [
            "viyā sabhu loka luṛī, avidyā jī ārāha meṁ,",
            "jaṁhiṁmūṁ na ladhī hikaṛī, sāmī jala phurī,",
            "caṛhiyo cetana cita te, ko mahabatī muṛī,",
            "jaṁhiṁjī gaṁda chuṛī, paī sādha saṁgata meṁ.",
        ],
        "hi": [
            "सारे लोग अविद्या की भंवर-धारा में बह गए,",
            "जिसमें से उन्हें सत्य की एक बूँद भी नहीं मिली, सामी कहते हैं।",
            "कोई बिरला प्रेमी ही मुड़कर जाग्रत चेतना के शिखर पर चढ़ा,",
            "जिसकी मोह-गाँठ सच्ची साधु-संगत में जाकर छूट गई।",
        ],
        "en": [
            "All the world went sweeping down ignorance's roaring flood,",
            "Unable, says Saami, to gather one single spark of truth.",
            "Only a rare lover turned back to climb awareness' height,",
            "Whose tightest knot came loose inside the company of saints.",
        ],
        "poetic_hi": (
            "अविद्या की बाढ़ में बह गया सारा लोग,\n"
            "एक बूँद न पा सके सत्य-अमृत का भोग;\n"
            "सामी कोई प्रेमी ही मुड़ चढ़ा चेतना-द्वार—\n"
            "सत्संग पाकर छूट गई मोह-गाँठ भव-पार।"
        ),
        "poetic_en": (
            "Crowds were carried far away on blindness' heavy tide,\n"
            "Finding not a single drop of truth to hold beside.\n"
            "Only a rare lover turned and scaled awakening's height—\n"
            "Inside the saints' own fellowship his knot fell open bright."
        ),
        "explanation_hi": "अविद्या की बाढ़ में भी साधु-संगत साधक के बंधनों की गाँठ खोलकर चेतन-शिखर तक पहुँचाती है।",
        "explanation_en": "Fellowship with saints unties the deepest knot and lifts the seeker onto awakening's peak.",
    },
    {
        "uid": "saami_mahabbat_alif_092",
        "sloka_num": 92,
        "orig_sloka_num": 92,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 169,
        "pdf_page": 678,
        "variants_note": "fn.1 viloṛe (churning), fn.2 bāqī (remaining); Part 2 Mahabbat (Alif) #92",
        "lines_dev": [
            "कूड़ी कत कती, सामी सभु लुड़ी विया,",
            "रखनि सिक समझ री, काग़ज़ कोत सती,",
            "मखणु कॾियो मन मूं, कहिं महबती मथी,",
            "लेखे लथी पथी, शेषु ॾिनाईं सुपरी।",
        ],
        "lines_roman": [
            "kūṛī kata katī, sāmī sabhu luṛī viyā,",
            "rakhani sika samajha rī, kāgaja kota satī,",
            "makhaṇu kaɗiyo mana mūṁ, kahiṁ mahabatī mathī,",
            "lekhe lathī pathī, śeṣu ɗināīṁ suparī.",
        ],
        "hi": [
            "झूठे तर्क-जाल कातते हुए, सामी कहते हैं, सब लोग बह गए,",
            "बिना सच्ची चाहत और समझ के केवल कागज़ी किले ही रचते रहे।",
            "पर किसी बिरले प्रेमी ने मन को मथकर सार-रूप मक्खन निकाल लिया,",
            "जिससे कर्मों की गिनती समाप्त हुई और शेष सब प्रियतम को अर्पित कर दिया।",
        ],
        "en": [
            "Spinning false disputes, says Saami, crowds drifted out to sea,",
            "Building paper castles without true love or clarity.",
            "Yet one rare lover churned his mind to draw out pure butter—",
            "Ending his karmic ledger, giving the rest to the Beloved.",
        ],
        "poetic_hi": (
            "झूठा सूत कातते सामी सब गए बह,\n"
            "कागज़ी किला बांधे बिना प्रेम-विवेक रह;\n"
            "बिरले प्रेमी ने मथा मन, निकाला मक्खन-सार—\n"
            "लेखा-जोखा त्याग दिया, अर्पण किया सब यार।"
        ),
        "poetic_en": (
            "Spinning tangled falsehoods, crowds drifted far downstream,\n"
            "Stacking paper fortresses bereft of love's true gleam.\n"
            "One rare lover churned his mind and lifted butter clean—\n"
            "Closing every ledger, giving all to the Unseen."
        ),
        "explanation_hi": "'कागज़ी किले' और 'मन मथकर मक्खन निकालना'—कोरे शास्त्रार्थ और प्रत्यक्ष अनुभव का तीखा अंतर दर्शाता है।",
        "explanation_en": "Paper castles of barren debate contrast sharply with churning pure butter from one's own mind.",
    },
    {
        "uid": "saami_mahabbat_alif_093",
        "sloka_num": 93,
        "orig_sloka_num": 93,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 169,
        "pdf_page": 678,
        "variants_note": "Part 2 Mahabbat (Alif) #93",
        "lines_dev": [
            "विरलो को आहे, महबती मुशताकु जनु,",
            "जो मिली साध संगत सां, मुंहुं मड़हीअ पाए,",
            "जाण वञाई पांहिंजी, लूण लिव लाई,",
            "ममता मिटाई, सामी ॾिसी सरूप खे।",
        ],
        "lines_roman": [
            "viralo ko āhe, mahabatī muśatāku janu,",
            "jo milī sādha saṁgata sāṁ, muṁhuṁ maṛahīa pāe,",
            "jāṇa vañāī pāṁhiṁjī, lūṇa liva lāī,",
            "mamatā miṭāī, sāmī ɗisī sarūpa khe.",
        ],
        "hi": [
            "कोई विरला ही ऐसा उत्कट प्रेमी जन होता है,",
            "जो साधु-संगत में जाकर और देह-मढ़िया में भीतर झुककर बैठता है।",
            "अपनी चतुरई भुलाकर वह नमक की तरह प्रेम में घुल गया,",
            "सामी कहते हैं, आत्म-स्वरूप देखकर उसने सारी ममता मिटा दी।",
        ],
        "en": [
            "Rare is that eager lover yearning for the truth,",
            "Who joins the saints and bends inside his body's humble shrine.",
            "Losing self-conceit, he dissolved like salt in devotion—",
            "Erasing clinging, says Saami, upon seeing his true Form.",
        ],
        "poetic_hi": (
            "विरला कोई होवे प्रेमी चाहत से भरपूर,\n"
            "संत-संग और अंतर-मढ़ी में देखे दिव्य हजूर;\n"
            "चतुराई को खोय के नमक-सा घुल जाए—\n"
            "सामी ममता मिट गई जब निज स्वरूप दिखाए।"
        ),
        "poetic_en": (
            "Scarce is the eager lover burning bright with longing's fire,\n"
            "Who seeks the saints and enters quiet worship's inner choir.\n"
            "He sheds conceit and melts like salt within devotion's bay—\n"
            "All claiming fades, says Saami, when the Form stands plain as day."
        ),
        "explanation_hi": "चतुराई गलाकर नमक की तरह घुल जाना और आत्म-मढ़िया में झांकना ही ममता मिटाने की सीढ़ी है।",
        "explanation_en": "Melting like salt inside humble devotion erases pride and reveals the true Form.",
    },
    {
        "uid": "saami_mahabbat_alif_094",
        "sloka_num": 94,
        "orig_sloka_num": 94,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 170,
        "pdf_page": 679,
        "variants_note": "fn.1 mala-dhagai (threads tied round faqir's cap/rosary), fn.2 vartaiṁ (received); Part 2 Mahabbat (Alif) #94",
        "lines_dev": [
            "विरलो विलोड़े, को मखणु कॾे मन मूं,",
            "करे मालाधाई महब्बत जी, तृणा तपु कोड़े,",
            "सेली पाए सच जी, जुगति सां जोड़े,",
            "ॾिसी मुंहुं मोड़े, पांहिंजी अखिनि पाणखे।",
        ],
        "lines_roman": [
            "viralo viloṛe, ko makhaṇu kaɗe mana mūṁ,",
            "kare mālādhāī mahabbata jī, tṛṇā tapu koṛe,",
            "selī pāe saca jī, jugati sāṁ joṛe,",
            "ɗisī muṁhuṁ moṛe, pāṁhiṁjī akhini pāṇakhe.",
        ],
        "hi": [
            "कोई विरला ही मन को मथकर सार-मक्खन निकालता है,",
            "प्रेम की माला पहनकर वह बनावटी तप और तृष्णा को तिनके-सा त्याग देता है।",
            "विवेक के साथ सत्य की सेली (फ़कीरी डोरी) धारण कर,",
            "वह अपनी ही आँखों से अपने भीतर निहारता और संसार से मुख मोड़ लेता है।",
        ],
        "en": [
            "Rare is the one who churns his mind to lift pure butter out,",
            "Wearing love's rosary, discarding hollow penance like dry straw.",
            "Binding wisdom's cord of truth neatly in its place,",
            "He turns his gaze within his eyes to see his very Self.",
        ],
        "poetic_hi": (
            "विरला ही मन मथे निकाले मक्खन-तत्त्व अपार,\n"
            "प्रेम-माला गले डाल छोड़े झूठे तप-विचार;\n"
            "सत्य की सेली जुगति से साधकर बैठा धीर—\n"
            "निज नयनों से आप को देखे मोड़ जगत का तीर।"
        ),
        "poetic_en": (
            "Rare is the hand that churns the mind until pure butter rises,\n"
            "Stringing love's bright beads while scorning penance's disguises.\n"
            "Tying truth's quiet cord with skillful poise upon his brow—\n"
            "He turns his eyes inside himself to meet the timeless Now."
        ),
        "explanation_hi": "'प्रेम की माला' और 'सत्य की सेली'—बाहरी वेश के स्थान पर भीतरी साधना और आत्म-दर्शन ही असली फ़कीरी है।",
        "explanation_en": "True fakirhood swaps ostentatious penance for love's rosary, truth's cord, and inward vision.",
    },
    {
        "uid": "saami_mahabbat_alif_095",
        "sloka_num": 95,
        "orig_sloka_num": 95,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 170,
        "pdf_page": 679,
        "variants_note": "Part 2 Mahabbat (Alif) #95; 3-line sloka",
        "lines_dev": [
            "संतनि सापुरुसनि, होको ॾिनो हक़ जो,",
            "बुधो तंहिं बाहूं चए, महब्बत जंहिंजे मन,",
            "बिया सभु ॾेई बन, दरु वदाईं दोस जो।",
        ],
        "lines_roman": [
            "saṁtani sāpurusani, hoko ɗino haqa jo,",
            "budho taṁhiṁ bāhūṁ cae, mahabbata jaṁhiṁje mana,",
            "biyā sabhu ɗeī bana, daru vadāīṁ dosa jo.",
        ],
        "hi": [
            "संतों और महापुरुषों ने सत्य (हक़) का उद्घोष किया,",
            "उसे वही सुन सका, कहते हैं सामी (बाहूं पाठ), जिसके मन में सच्चा प्रेम था।",
            "अन्य सारे मार्ग छोड़कर उसने केवल प्रियतम के द्वार को ही ग्रहण किया।",
        ],
        "en": [
            "Saints and noble souls proclaimed the herald call of Truth,",
            "Heard only by the heart already filled with steady love.",
            "Shutting every other path, he embraced the Beloved's door.",
        ],
        "poetic_hi": (
            "संतों-सत्पुरुषों ने लगाई हक़ की पुकार,\n"
            "वही सुन पाया जिसके मन में प्रेम का उभार;\n"
            "बाकी सब द्वार छोड़ दिए निज मन के भीतर बंद—\n"
            "केवल प्रीतम का दर चुना मिला परम आनंद।"
        ),
        "poetic_en": (
            "Noble saints announced aloud the trumpet call of Right,\n"
            "Caught only by a loving heart prepared to hold its light.\n"
            "Closing every rival lane that wandered far and wide—\n"
            "He bowed before the Friend's own gate and quietly stepped inside."
        ),
        "explanation_hi": "सत्य की पुकार सबके लिए लगती है, पर ग्रहण वही करता है जिसका हृदय प्रेम से भीगा हो।",
        "explanation_en": "Truth's herald sounds for all, yet only a heart softened by love truly hears and answers.",
    },
    {
        "uid": "saami_mahabbat_alif_096",
        "sloka_num": 96,
        "orig_sloka_num": 96,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 170,
        "pdf_page": 679,
        "variants_note": "fn.1 kaḍe (extracts/draws); Part 2 Mahabbat (Alif) #96",
        "lines_dev": [
            "विरलो को आहे, महबती महमानु जनु,",
            "जो मिली साध संगत सां, ममता मिटाए,",
            "जाण वञाई पांहिंजी, रहियो रंगु लाई,",
            "मुंहुं मड़हीअ पाए, जुड़ियो रहे जगदीस सां।",
        ],
        "lines_roman": [
            "viralo ko āhe, mahabatī mahamānu janu,",
            "jo milī sādha saṁgata sāṁ, mamatā miṭāe,",
            "jāṇa vañāī pāṁhiṁjī, rahiyo raṁgu lāī,",
            "muṁhuṁ maṛahīa pāe, juṛiyo rahe jagadīsa sāṁ.",
        ],
        "hi": [
            "कोई विरला ही प्रेमी जन इस जगत में सच्चे अतिथि-सा होता है,",
            "जो साधु-संगत में मिलकर अपनी सारी ममता मिटा देता है।",
            "अपनी चतुरई को खोकर वह प्रेम-रंग में डूबा रहता है,",
            "और अंतर्मुख होकर सदैव जगदीश के साथ जुड़ा रहता है।",
        ],
        "en": [
            "Rare is that loving pilgrim passing like a guest,",
            "Who joins the saints to scrub away all claiming from his heart.",
            "Losing clever pride, he stays forever dyed in love,",
            "Bending into his inner shrine, joined straight to the Lord.",
        ],
        "poetic_hi": (
            "विरला कोई प्रेमी होवे जग में मेहमान,\n"
            "संत-संग में जा मिटाए ममता और अभिमान;\n"
            "चतुराई को खोयकर प्रेम-रंग में जाए भीज—\n"
            "अंतर्मुख हो जुड़ रहे जगदीश संग सब रीज।"
        ),
        "poetic_en": (
            "Rare is the loving traveler who walks as earth's brief guest,\n"
            "Erasing clinging with the saints inside a peaceful breast.\n"
            "Forgetting clever vanity, dyed deep in steady love—\n"
            "He bends inside his quiet shrine, linked to the Lord above."
        ),
        "explanation_hi": "संसार में मेहमान की तरह हल्का रहकर साधु-संग और अंतर्मुखता से ही जगदीश से अटूट योग सधता है।",
        "explanation_en": "Walking lightly as a guest joins the seeker steadily to the Lord within.",
    },
]
