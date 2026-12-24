#!/usr/bin/env python3
"""Batch 5.7f: Gurmukh (Alif) #121-144 (san_0570.pdf pp.365-372, book pp.145-152).

23 crystal-clear slokas (#130 p.368 has an unclear phrase in L3 and is cleanly
deferred for Phase 6.1 witness check). Highlights: Begampura window (#121),
beyond wedding-joy & grief (#122), Raga Deepak (#124), seven planes (#125),
rare mother (#134), Chataka & bumblebee (#136), mute eating jaggery (#142),
and Shiva-Shakti within (#144).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_alif_121",
        "sloka_num": 121,
        "orig_sloka_num": 121,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 145,
        "pdf_page": 365,
        "variants_note": "clean high-res scan on san_0570.pdf p.365; Begampura echo! footnotes gloss sal=secret, aloni=flavorless",
        "lines_dev": [
            "गुरगम जंहिं चती, सल अलोणी सर जी,",
            "तंहिं बारी बेगमपुर जी, परुची साणु पती,",
            "ॾिसी सार सरूप खे, कलिपत सभ कती,",
            "विन्यो रांद खटी, सामी सभि संसार कों।",
        ],
        "lines_roman": [
            "guragama jaṁhiṁ catī, sala aloṇī sara jī,",
            "taṁhiṁ bārī begamapura jī, parucī sāṇu patī,",
            "ɗisī sāra sarūpa khe, kalipata sabha katī,",
            "vinyo rāṁda khaṭī, sāmī sabhi saṁsāra koṁ.",
        ],
        "hi": [
            "जिसने गुरु-गम के माध्यम से उस अस्वाद-निःस्पृह सत्य के रहस्य को साफ़ देख लिया,",
            "उसने संतोष और विश्वास के साथ 'बेगमपुरा' (शोक-रहित धाम) की खिड़की खोल ली;",
            "सार-स्वरूप को देखकर उसने सारी कल्पना काट डाली—",
            "और, सामी कहते हैं, पूरे संसार की यह बाज़ी जीतकर पार निकल गया!",
        ],
        "en": [
            "Whoever spotted clearly through Guru-insight the plain, unsalted secret,",
            "Opened the window onto Begampura with quiet trust;",
            "Beholding the Essential Form, he sheared all fantasy clean—",
            "Walking off winning the match over the whole world, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम से जिसने लखा, अलोणी सल का भेद,\n"
            "बेगमपुर-बारी खोल ली, मिटा जगत का खेद;\n"
            "सार-सरूप निहारके, कल्पना सारी काट—\n"
            "सामी बाज़ी जीत गया, सब संसार के हाट!"
        ),
        "poetic_en": (
            "Spot the plain, unsalted clue through clear Guru-insight,\n"
            "And Begampura's window swings wide into griefless light.\n"
            "Seeing the Essence, slicing fantasy right off its thread—\n"
            "He wins the match over the whole town, says Saami, ahead."
        ),
        "explanation_hi": "निर्दोष अद्वैत का मर्म खुलते ही बेगमपुरा की खिड़की खुलती है और साधक जग-बाज़ी जीत जाता है।",
        "explanation_en": "Catching the plain essence opens Begampura's window and wins the whole game cleanly.",
    },
    {
        "uid": "saami_gurmukh_alif_122",
        "sloka_num": 122,
        "orig_sloka_num": 122,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 145,
        "pdf_page": 365,
        "variants_note": "clean high-res scan on san_0570.pdf p.365",
        "lines_dev": [
            "ॾिनी जंहिं चती, सल अलोणी सम जी,",
            "तंहिं अविद्या वॾाईअ जी, वधी बंद सती,",
            "नकी शादीअ वधी, नकी ग़मीअ मंझि घती,",
            "कलिपत सभ कती, सामी चढ़ियो सीर ते।",
        ],
        "lines_roman": [
            "ɗinī jaṁhiṁ catī, sala aloṇī sama jī,",
            "taṁhiṁ avidiyā vaɗāīa jī, vadhī baṁda satī,",
            "nakī śādīa vadhī, nakī g̱amīa maṁjhi ghatī,",
            "kalipata sabha katī, sāmī caṛhiyo sīra te.",
        ],
        "hi": [
            "जिसे समभाव के उस निःस्पृह, अस्वाद मर्म की स्पष्ट सीख मिल गई,",
            "उसने अविद्या और झूठे बड़प्पन की सारी बेड़ियाँ तोड़ फेंकीं;",
            "अब वह न तो शादी-ख़ुशी में फूलता है और न ग़मी-शोक में डूबता है—",
            "और सारी कल्पना काटकर, सामी कहते हैं, जीवन की मुख्य धारा पर चढ़ जाता है!",
        ],
        "en": [
            "Whoever received the plain secret of unsalted evenness,",
            "Smote away ignorance's vain pride and tight fetters;",
            "He neither puffs up at weddings nor collapses in mourning—",
            "Cutting all fantasy away, he rides the deep midstream, says Saami!",
        ],
        "poetic_hi": (
            "समता की अलोणी सल, जिसने पा ली साफ़,\n"
            "अविद्या-बड़प्पन की बेड़ी, तोड़ फेंकी निष्पाप;\n"
            "न तो शादी में फूले, न ग़मी में घबराए—\n"
            "कल्पना काट सामी चढ़ा, सीर-धार सुख पाए!"
        ),
        "poetic_en": (
            "Once plain, unsalted evenness lands inside your grasp,\n"
            "Ignorance's bragging chains snap clean out of their clasp.\n"
            "No loud cheer swells at weddings, no mourning knocks you low—\n"
            "Cutting fantasy, says Saami, ride where deep currents flow."
        ),
        "explanation_hi": "शादी की उमंग और ग़मी के दुख—दोनों में समान रह पाना ही समभाव के ज्ञान की परीक्षा है।",
        "explanation_en": "Staying steady through both weddings and funerals proves genuine even-eyed wisdom.",
    },
    {
        "uid": "saami_gurmukh_alif_123",
        "sloka_num": 123,
        "orig_sloka_num": 123,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 145,
        "pdf_page": 365,
        "variants_note": "clean high-res scan on san_0570.pdf p.365",
        "lines_dev": [
            "गुरगम जंहिं पातो, अलिथी मुंहु मढ़ीअ में,",
            "तंहिं सामी सुपिरिनि खे, सहजी सुञातो,",
            "वाती ना वातो, परुची पीती परम रसु।",
        ],
        "lines_roman": [
            "guragama jaṁhiṁ pāto, alithī muṁhu maṛhīa meṁ,",
            "taṁhiṁ sāmī supirini khe, sahajī suñāto,",
            "vātī nā vāto, parucī pītī parama rasu.",
        ],
        "hi": [
            "जिसने निर्लेप भाव से गुरु-कुटिया की ओर मुख मोड़कर गुरु-गम पाया,",
            "सामी कहते हैं, उसने सहज ही अपने प्रियतम को पहचान लिया—",
            "और अब मुँह से व्यर्थ बखान छोड़कर संतुष्ट मन से परम रस पीता है!",
        ],
        "en": [
            "Whoever unstainedly faced the Guru's hut and received the way,",
            "Recognized his Beloved effortlessly, says Saami—",
            "Dropping empty lip-talk to drink the supreme nectar in glad peace!",
        ],
        "poetic_hi": (
            "निर्लेप हो कुटिया मुड़ा, पाया गुरगम सार,\n"
            "सामी सहज ही प्रिय मिला, खुला हृदय-द्वार;\n"
            "मुँह की डींग छोड़ दी, पीए परम रस शांत—\n"
            "भीतर की मधुरता में, मिटे जगत के भ्रांत!"
        ),
        "poetic_en": (
            "Face the humble hermitage free of agenda and claim the clue,\n"
            "And recognize the Beloved right beside you, plain and true.\n"
            "No loud boast wastes the breath while sweet nectar fills the bowl—\n"
            "Quiet peace, says Saami, satisfies the entire soul."
        ),
        "explanation_hi": "परम रस पीते ही मुँह के बोल शांत हो जाते हैं और अनुभव मौन तृप्ति बन जाता है।",
        "explanation_en": "Drinking the supreme nectar quiets bragging lips into serene contentment.",
    },
    {
        "uid": "saami_gurmukh_alif_124",
        "sloka_num": 124,
        "orig_sloka_num": 124,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 146,
        "pdf_page": 366,
        "variants_note": "clean high-res scan on san_0570.pdf p.366; footnote explains Raga Deepak lighting lamps",
        "lines_dev": [
            "गुरगम दीपकु राॻु, ॿुधो जंहिं बाणीअ चती,",
            "मिटियो तंहिंजी मन मूं, ग्रहण अऊं तियाॻु,",
            "जाॻी अविद्या निंद मूं, सुतह थियो सुजाॻु,",
            "फुरनि बिना फाॻु, पल पल खेले पीअ सां।",
        ],
        "lines_roman": [
            "guragama dīpaku rāg̱u, ɓudho jaṁhiṁ bāṇīa catī,",
            "miṭiyo taṁhiṁjī mana mūṁ, grahaṇa aūṁ tiyāg̱u,",
            "jāg̱ī avidiyā niṁda mūṁ, sutaha thiyo sujāg̱u,",
            "furani binā fāg̱u, pala pala khele pīa sāṁ.",
        ],
        "hi": [
            "जिसने गुरु-गम रूपी दीपक राग (जिससे स्वयं दीपक जल उठता है) को स्पष्ट सुना,",
            "उसके मन से 'यह ग्रहण करूँ, यह त्यागूँ' का सारा द्वंद्व मिट गया;",
            "अविद्या की नींद से जागकर वह सहज ही सजग और प्रबुद्ध हो गया—",
            "और बिना फागुन की प्रतीक्षा के ही हर पल प्रियतम संग होली खेलता रहता है!",
        ],
        "en": [
            "Whoever clearly heard the Guru's Raga Deepak (song that lights lamps),",
            "Watched grabbing and rejecting both wipe clean out of the mind;",
            "Waking effortlessly out of ignorance's sleep, clear and alert—",
            "Without waiting for spring's Phagun, he plays Holi every breath with the Beloved!",
        ],
        "poetic_hi": (
            "गुरगम दीपक-राग सुना, जिसने स्पष्ट आज,\n"
            "मिटा ग्रहण और त्याग सब, मन का द्वंद्व-मिजाज;\n"
            "अविद्या-निंद से जागकर, सहज हुआ सुजाग—\n"
            "बिन फागुन हर पल प्रिय संग, खेले पावन फाग!"
        ),
        "poetic_en": (
            "Hear the Guru's Raga Deepak—the song that strikes a flame—\n"
            "And watch both grabbing and rejecting forget to play their game.\n"
            "Waking out of ignorance's heavy nap, bright-eyed and free—\n"
            "No need to wait for spring to play sweet Holi endlessly."
        ),
        "explanation_hi": "गुरु-वचन दीपक राग जैसा है—सुनते ही ग्रहण-त्याग का झंझट मिटता है और हर पल प्रिय संग फाग खिल उठता है।",
        "explanation_en": "Like lamp-lighting Raga Deepak, Guru-wisdom ends push-and-pull and sparks year-round spring.",
    },
    {
        "uid": "saami_gurmukh_alif_125",
        "sloka_num": 125,
        "orig_sloka_num": 125,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 146,
        "pdf_page": 366,
        "variants_note": "clean high-res scan on san_0570.pdf p.366; footnote 4 glosses sattai loka=all seven planes",
        "lines_dev": [
            "गुरगम उडाणी, गॾी सहज आकाश में,",
            "सतई लोक लंघे करे, सुंन में समाणी,",
            "बोली प्रिम भौन सां, बेहद जी बाणी,",
            "मन वाणी, जुड़ी जोगीसर जी।",
        ],
        "lines_roman": [
            "guragama uḍāṇī, gaɗī sahaja ākāśa meṁ,",
            "sataī loka laṁghe kare, suṁna meṁ samāṇī,",
            "bolī prima bhauna sāṁ, behada jī bāṇī,",
            "mana vāṇī, juṛī jogīsara jī.",
        ],
        "hi": [
            "गुरु-गम के पंख पाकर चेतना सहज आकाश की ओर उड़ चली,",
            "सातों लोकों को पार करके वह महाशून्य में समा गई;",
            "प्रेम-भवन से वह असीम अनहद वाणी बोलने लगी—",
            "और उस महायोगी का मन व वाणी दोनों परम में एकाकार हो गए!",
        ],
        "en": [
            "On Guru-wisdom's wings she soared into the effortless sky,",
            "Crossing all seven worlds to melt into pure stillness (Sunya);",
            "From love's chamber she spoke the boundless inner Word—",
            "Both mind and speech locking into the Master Yogi's poise!",
        ],
        "poetic_hi": (
            "गुरगम उड़ान भर मिली, सहज आकाश के माँहि,\n"
            "सातों लोक लाँघ गई, शून्य-समाधि छाँहि;\n"
            "प्रेम-भवन से गूँज उठी, बेहद-अनहद बानी—\n"
            "मन और वाणी जुड़ गई, योगीश्वर की निशानी!"
        ),
        "poetic_en": (
            "Taking wing on Guru-sense into the open sky,\n"
            "She cleared all seven upper worlds where silent waters lie.\n"
            "Out of love's own palace rang the boundless inner note—\n"
            "Mind and tongue both steadied calm where Master Yogis float."
        ),
        "explanation_hi": "गुरु-गम के सहारे चेतना सातों स्तर पार कर शून्य में स्थित असीम वाणी बन जाती है।",
        "explanation_en": "Guru-insight carries awareness past all seven planes into boundless silence and song.",
    },
    {
        "uid": "saami_gurmukh_alif_126",
        "sloka_num": 126,
        "orig_sloka_num": 126,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 146,
        "pdf_page": 366,
        "variants_note": "clean high-res scan on san_0570.pdf p.366; footnote 6 glosses sur=sun",
        "lines_dev": [
            "गुरगम चढ़ियो सूरु, अलिप आकाश में,",
            "अविद्या अउंध न रही, मिटियो संसो सूरु,",
            "हाज़रां हुज़ूरु, सामी ॾिना सुपिरिनि।",
        ],
        "lines_roman": [
            "guragama caṛhiyo sūru, alipa ākāśa meṁ,",
            "avidiyā auṁdha n rahī, miṭiyo saṁso sūru,",
            "hāzirāṁ huzūru, sāmī ɗinā supirini.",
        ],
        "hi": [
            "निर्लेप आकाश के भीतर गुरु-गम रूपी सूर्य चमकता हुआ चढ़ आया,",
            "जिससे अविद्या का अंधेरा तनिक भी न बचा और संशय का काँटा मिट गया—",
            "सामी कहते हैं, और ठीक सामने प्रत्यक्ष (हाज़िर-हुज़ूर) प्रियतम के दर्शन हो गए!",
        ],
        "en": [
            "The sun of Guru-insight climbed bright into the stainless sky;",
            "Zero ignorance-dark stayed behind, doubt's thorn wiped clean—",
            "Showing the Beloved manifestly present right here, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम सूरज चढ़ गया, निर्लेप आकाश आज,\n"
            "अविद्या-अँधेरा मिट गया, टूटा संशय-राज;\n"
            "हाज़िर-हुज़ूर सामने, सामी दिखे हैं पीय—\n"
            "प्रकाश फैला चारों ओर, निर्मल हुआ है जीय!"
        ),
        "poetic_en": (
            "The sun of Guru-insight climbed across the spotless blue,\n"
            "Ignorance's dark and doubt's sharp thorn both broke cleanly in two.\n"
            "Present right here, face to face, the Beloved shines bright—\n"
            "Never distant, says Saami, blazing open in the light."
        ),
        "explanation_hi": "गुरु-ज्ञान का सूर्य चढ़ते ही अविद्या-अंधेरा कटता है और प्रियतम सदा प्रत्यक्ष दिखते हैं।",
        "explanation_en": "Once Guru-light rises, darkness disappears and the Beloved stands plainly present.",
    },
    {
        "uid": "saami_gurmukh_alif_127",
        "sloka_num": 127,
        "orig_sloka_num": 127,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 147,
        "pdf_page": 367,
        "variants_note": "clean high-res scan on san_0570.pdf p.367",
        "lines_dev": [
            "बेड़ी सीर चढ़ी, सौदागर सापुरस जी,",
            "सौदे सार अपार सां, पूरन प्रेम भरी,",
            "कुन कपड़ लट लहर में, सामी कीन अड़ी,",
            "बना घाट घड़ी, गुणकारी गुर गियाति सां।",
        ],
        "lines_roman": [
            "beṛī sīra caṛhī, saudāgara sāpurasa jī,",
            "saude sāra apāra sāṁ, pūrana prema bharī,",
            "kuna kapaṛa laṭa lahara meṁ, sāmī kīna aṛī,",
            "banā ghāṭa ghaṛī, guṇakārī gura giyāti sāṁ.",
        ],
        "hi": [
            "महापुरुष-सौदागर की नाव सीधी मुख्य धारा पर सवार हो चल पड़ी,",
            "वह अपार सार-सौदे और परिपूर्ण प्रेम से लबालब भरी हुई थी;",
            "सामी कहते हैं, भँवर, कठिन दर्रे और ऊँची लहरों में भी वह कहीं न अटकी—",
            "और गुणकारी गुरु-ज्ञान के सहारे बिना डगमगाए सीधे सुरक्षित घाट जा लगी!",
        ],
        "en": [
            "The noble merchant-saint's boat launched squarely onto midstream,",
            "Packed full to the gunwales with boundless essence and pure love;",
            "Never snagging in whirlpool, jagged pass, or leaping wave, says Saami—",
            "With healing Guru-wisdom it glided straight home to the dock!",
        ],
        "poetic_hi": (
            "संत-सौदागर नाव चढ़ी, सीर-धार भरपूर,\n"
            "अपार सार और प्रेम से, लदी हुई अचूर;\n"
            "भँवर-लहर में न अटकी, सामी कहीं निशंक—\n"
            "गुरु-ज्ञान से घाट लगी, सहज अटल निष्कंक!"
        ),
        "poetic_en": (
            "The noble trader's sturdy boat rides midstream crisp and true,\n"
            "Loaded deep with priceless essence and love through and through.\n"
            "No whirlpool, reef, or crashing wave snagged her hull, says Saami—\n"
            "Guided by healing Guru-sense, she docked right on the quay."
        ),
        "explanation_hi": "प्रेम और सार-ज्ञान से लदी साधक-नौका भँवरों में अटके बिना सुरक्षित किनारे पहुँच जाती है।",
        "explanation_en": "Laden with love and Guru-wisdom, the boat rides straight past whirlpools to port.",
    },
    {
        "uid": "saami_gurmukh_alif_128",
        "sloka_num": 128,
        "orig_sloka_num": 128,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 147,
        "pdf_page": 367,
        "variants_note": "clean high-res scan on san_0570.pdf p.367",
        "lines_dev": [
            "ॻाल्हियूं सभेई, ॻाल्हि ॾिसनि थियूं हिकड़ी,",
            "गुरमुख मथी गियाति सां, ॾिनो घरि पेही,",
            "तनु मनु धनु ॾिई, सामी मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "g̱ālhiyūṁ sabheī, g̱ālhi ɗisani thiyūṁ hikaṛī,",
            "guramukha mathī giyāti sāṁ, ɗino ghari pehī,",
            "tanu manu dhanu ɗiī, sāmī miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "बाहर की सारी अलग-अलग बातें अंत में एक ही बात दिखाई देने लगती हैं,",
            "गुरमुख ने विवेक-ज्ञान से मथकर अपने ही घर में प्रवेश कर लिया,",
            "और तन-मन-धन अर्पित कर, सामी कहते हैं, अपने असली स्वरूप से मिल बैठा!",
        ],
        "en": [
            "Every scattered topic narrows down at last to one single point;",
            "Churning cleanly with wisdom, the Gurmukh stepped inside his home—",
            "Offering body, mind, and wealth, he met pure Being, says Saami!",
        ],
        "poetic_hi": (
            "बातें सब अनेक दिखें, पर हैं एक ही मूल,\n"
            "गुरमुख ज्ञान से मथ घुसा, निज घर ही अनुकूल;\n"
            "तन-मन-धन सब सौंपके, सामी मिला सरूप—\n"
            "सारे भेद विलीन हुए, चमकी अटल वह धूप!"
        ),
        "poetic_en": (
            "All varied talk reduces cleanly down to one plain thread;\n"
            "Churning with wisdom, the Gurmukh stepped right indoors ahead.\n"
            "Handing over body, mind, and coin, says Saami, calm and free—\n"
            "He met his own true Being whole where endless oceans agree."
        ),
        "explanation_hi": "सारी आध्यात्मिक चर्चाओं का एक ही केंद्र है—स्वयं को सौंपकर अपने ही घर में स्वरूप से मिलना।",
        "explanation_en": "Every spiritual conversation converges on one act: enter home, surrender all, meet Being.",
    },
    {
        "uid": "saami_gurmukh_alif_129",
        "sloka_num": 129,
        "orig_sloka_num": 129,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 147,
        "pdf_page": 367,
        "variants_note": "clean high-res scan on san_0570.pdf p.367; footnote 2 explains outer ease & inner solitude",
        "lines_dev": [
            "सो चेतनु चेलो, जो समुझे गिआनु गुरुअ जो,",
            "जग में जग जहड़ो थी, वते अकेलो,",
            "सामी घुटे कीनकी, वक़्तु अऊं वेलो,",
            "ममता रे मेलो, पल पल करे पिरिनि सां।",
        ],
        "lines_roman": [
            "so cetanu celo, jo samujhe giyānu gurua jo,",
            "jaga meṁ jaga jahaṛo thī, vate akelo,",
            "sāmī ghuṭe kīnakī, vaqtu aūṁ velo,",
            "mamatā re melo, pala pala kare pirini sāṁ.",
        ],
        "hi": [
            "वही शिष्य सचमुच चेतन और जाग्रत है जो सद्गुरु के ज्ञान को समझता है—",
            "संसार में रहते हुए वह संसार जैसा सहज दिखता है, पर भीतर से बिल्कुल अकेला-मुक्त रहता है;",
            "सामी कहते हैं, वह समय और अवसर की किसी उलझन में नहीं घुटता,",
            "और ममता के बिना हर पल अपने प्रियतम के साथ प्रेम-मिलन मनाता है!",
        ],
        "en": [
            "Call that disciple truly awake who grasps the Guru's wisdom—",
            "Blending easily like the world outside while walking free alone within;",
            "Never choking over fleeting hours or deadlines, says Saami—",
            "Free of clinging, he meets the Beloved fresh every single moment!",
        ],
        "poetic_hi": (
            "चेतन चेला वही जो, गुरु-ज्ञान को बूझे,\n"
            "जग में जग-सा चले पर, भीतर एकाकी सूझे;\n"
            "वक़्त-वेले में न घुटे, सामी रहे निहाल—\n"
            "बिन ममता हर पल करे, प्रियतम संग विसाल!"
        ),
        "poetic_en": (
            "Call that student truly awake who reads the Guru right:\n"
            "Easy among crowds outdoors, alone inside in light.\n"
            "Never choked by ticking clocks or passing fuss, says Saami—\n"
            "Free of clinging, every breath meets the Beloved calmly."
        ),
        "explanation_hi": "बाहर से सबके साथ सहज, भीतर से एकांत-मुक्त और हर पल प्रियतम से जुड़ा रहना—यही जाग्रत शिष्य है।",
        "explanation_en": "Social ease outside, crisp solitude within, zero clinging—that marks an alert disciple.",
    },
    {
        "uid": "saami_gurmukh_alif_131",
        "sloka_num": 131,
        "orig_sloka_num": 131,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 148,
        "pdf_page": 368,
        "variants_note": "clean high-res scan on san_0570.pdf p.368; #130 deferred for unclear L3 phrase",
        "lines_dev": [
            "मन मुखु मुंहु फेरे, गुरमुखु सदा सनमुखु रहे,",
            "मन मुखु समुझे कीनकी, अविद्या घुण घेरियो,",
            "सामी नबेरे, गुरमुखु संसो जीअ जो।",
        ],
        "lines_roman": [
            "mana mukhu muṁhu phere, guramukhu sadā sanamukhu rahe,",
            "mana mukhu samujhe kīnakī, avidiyā ghuṇa gheriyo,",
            "sāmī nabere, guramukhu saṁso jīa jo.",
        ],
        "hi": [
            "मनमुख व्यक्ति सदा सत्य से मुँह फेर लेता है, पर गुरमुख हमेशा प्रभु के सम्मुख खड़ा रहता है;",
            "मनमुख समझता नहीं क्योंकि वह अविद्या के घने अंधकार से घिरा रहता है—",
            "जबकि, सामी कहते हैं, गुरमुख अपने जीव का सारा संशय जड़ से निपटा देता है!",
        ],
        "en": [
            "The self-willed turns his face away, while the Gurmukh stands squarely facing Truth;",
            "Clouded inside ignorance's thick ring, the self-willed misses the cue—",
            "While the Gurmukh clears every doubt out of his soul, says Saami!",
        ],
        "poetic_hi": (
            "मनमुख तो मुँह मोड़ ले, गुरमुख सम्मुख आय,\n"
            "मनमुख अविद्या में घिरा, कुछ न समझ पाय;\n"
            "गुरमुख निबटा दे सदा, सामी संशय-जाल—\n"
            "स्वच्छ सरल जीवन जिए, निश्चल और निहाल!"
        ),
        "poetic_en": (
            "The ego-driven turns his cheek while Gurmukhs face the glow;\n"
            "Wrapped deep in ignorance's haze, the stubborn never know.\n"
            "The Gurmukh settles every doubt once and for all, says Saami—\n"
            "Stepping cleanly out of smoke into simplicity."
        ),
        "explanation_hi": "मनमुख सत्य से मुँह मोड़कर भटकता है; गुरमुख सामने खड़ा होकर संशय समाप्त कर लेता है।",
        "explanation_en": "Facing away feeds confusion; standing open before Truth ends doubt completely.",
    },
    {
        "uid": "saami_gurmukh_alif_132",
        "sloka_num": 132,
        "orig_sloka_num": 132,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 148,
        "pdf_page": 368,
        "variants_note": "clean high-res scan on san_0570.pdf p.368",
        "lines_dev": [
            "गुरमुखु सो आहे, जो रहे गुर गियाति में,",
            "बी ॻाल्हि जाणे कानका, सतिगुर जी साही,",
            "जाण वञाई पांहिंजी, लिनु लिनु लिनु लाई,",
            "तंहिं ते वसाई, सतिगुर मींह महिर जो।",
        ],
        "lines_roman": [
            "guramukhu so āhe, jo rahe gura giyāti meṁ,",
            "bī g̱ālhi jāṇe kānakā, satigura jī sāhī,",
            "jāṇa vañāī pāṁhiṁjī, linu linu linu lāī,",
            "taṁhiṁ te vasāī, satigura mīṁha mahira jo.",
        ],
        "hi": [
            "सच्चा गुरमुख वही है जो सदा सद्गुरु के ज्ञान में ही बसता है,",
            "सद्गुरु के आश्रय के सिवा वह किसी दूसरी बात को नहीं जानता;",
            "अपनी चतुराई भुलाकर उसने बस एक ही लगन-पर-लगन जोड़ रखी है—",
            "और उसी पर सद्गुरु अपनी कृपा की मूसलाधार बारिश बरसाते हैं!",
        ],
        "en": [
            "That one alone is a Gurmukh who abides inside Guru-wisdom,",
            "Knowing zero second shelter outside the true Guru's wing;",
            "Dropping self-cleverness to pile love upon love nonstop—",
            "Over him the true Guru pours rainshowers of steady grace!",
        ],
        "poetic_hi": (
            "गुरमुख वही जो टिक रहा, गुरु-ज्ञान के माँहि,\n"
            "दूजी कोई बात न जाने, सद्गुरु-छाँहि;\n"
            "निज चतुराई छोड़के, जोड़े लिन पर लिन—\n"
            "उस पर बरसे मेहर-मेह, सद्गुरु रात-दिन!"
        ),
        "poetic_en": (
            "A real Gurmukh makes his home inside the Guru's sense,\n"
            "Claiming zero other roof, no secondary fence.\n"
            "Dropping smartness just to lay pure love on love again—\n"
            "The Guru sends soft mercy down like generous monsoon rain."
        ),
        "explanation_hi": "अपनी चतुराई छोड़कर केवल गुरु की छांह पकड़ने वाले पर कृपा मेघ की तरह बरसती है।",
        "explanation_en": "Dropping self-cleverness for single devotion brings grace like warm monsoon rain.",
    },
    {
        "uid": "saami_gurmukh_alif_133",
        "sloka_num": 133,
        "orig_sloka_num": 133,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 149,
        "pdf_page": 369,
        "variants_note": "clean high-res scan on san_0570.pdf p.369; footnote 1 glosses dikhia=gur-mantar",
        "lines_dev": [
            "गुरमुखु कीन मरे, मन जी भाअ मनन में,",
            "देखिया दाति गुरुअ जी, हिरदे मंझि धरे,",
            "सामी सदा करे, भगति अभेद अलख जी।",
        ],
        "lines_roman": [
            "guramukhu kīna mare, mana jī bhāa manana meṁ,",
            "dekhiyā dāti gurua jī, hirade maṁjhi dhare,",
            "sāmī sadā kare, bhagati abheda alakha jī.",
        ],
        "hi": [
            "सच्चा गुरमुख मन के विचारों और चिंताओं में घुटकर कभी नहीं मरता,",
            "वह सद्गुरु की दीक्षा और वरदान को गहराई से अपने हृदय में सहेजे रहता है—",
            "और, सामी कहते हैं, सदा उस अभेद और अलख प्रभु की अनन्य भक्ति करता है!",
        ],
        "en": [
            "The true Gurmukh never wilts inside the mind's anxious churning—",
            "Treasuring the Guru's initiation-gift deep inside the chest,",
            "He keeps undivided devotion to the Unseen forever, says Saami!",
        ],
        "poetic_hi": (
            "मन की उलझी सोच में, गुरमुख कभी न मरे,\n"
            "गुरु की दीक्षा-दात को, उर के भीतर धरे;\n"
            "सामी सदा निभा रहा, पावन अखंड प्रीत—\n"
            "अभेद अलख की भक्ति में, अटल अमर यह जीत!"
        ),
        "poetic_en": (
            "Never drowning inside fretful chewing of the brain,\n"
            "He tucks the Guru's quiet gift past every passing strain.\n"
            "Steadfast in undivided love for the Unseen, says Saami—\n"
            "He lives uncrushed through storm and noon, simple and free."
        ),
        "explanation_hi": "हृदय में सहेजी गुरु-दीक्षा मन के भीतर की ऊहापोह से बचाकर अखंड भक्ति में टिकाती है।",
        "explanation_en": "Keeping the Guru's pointer indoors shields the heart from anxious mental grinding.",
    },
    {
        "uid": "saami_gurmukh_alif_134",
        "sloka_num": 134,
        "orig_sloka_num": 134,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 149,
        "pdf_page": 369,
        "variants_note": "clean high-res scan on san_0570.pdf p.369",
        "lines_dev": [
            "गुरमुखु गुणु खटे, सामी सभकंहिं जो,",
            "अविद्या जी अहंकार जा, लेखा कीन गणे,",
            "आतम लख सही करे, सभि जो दासु बणे,",
            "विरली माउ जणे, का इहड़ा पुत अलिथी।",
        ],
        "lines_roman": [
            "guramukhu guṇu khaṭe, sāmī sabhakaṁhiṁ jo,",
            "avidiyā jī ahaṁkāra jā, lekhā kīna gaṇe,",
            "ātama lakha sahī kare, sabhi jo dāsu baṇe,",
            "virali māu jaṇe, kā ihaṛā puta alithī.",
        ],
        "hi": [
            "सामी कहते हैं, सच्चा गुरमुख हर किसी के गुणों को देखता और कमाता है,",
            "वह अविद्या और अहंकार के छोटे लेखे-जोखे नहीं गिनता;",
            "आत्म-बोध को पक्का करके वह विनम्रता से सबका दास बन जाता है—",
            "ऐसा निर्लेप और उज्ज्वल सपूत तो कोई विरली ही माँ जन्म देती है!",
        ],
        "en": [
            "The true Gurmukh earns goodwill from everyone around, says Saami,",
            "Refusing to keep petty tabs of ignorance or pride;",
            "Locking Self-knowledge clear, he walks as humble servant to all—",
            "Rare is the mother who ever bears so stainless a child!",
        ],
        "poetic_hi": (
            "गुरमुख सबके गुण ग्रहे, सामी रहे विनीत,\n"
            "अविद्या-अहंकार का, गिने न कोई गीत;\n"
            "आतम-लख पक्का किया, सबका बने जो दास—\n"
            "विरली माँ जने ऐसा, निर्लेप लाल-प्रकाश!"
        ),
        "poetic_en": (
            "A real Gurmukh gathers goodness out of every street,\n"
            "Refusing tiny ledger-books of pride and bitter heat.\n"
            "Clear in the Self, he bows down low as servant to all men—\n"
            "Rare is the mother bearing sons this stainless now and then."
        ),
        "explanation_hi": "गुण-ग्राहकता और सबके प्रति विनम्रता ही असली ब्रह्मज्ञान का सौंदर्य है—ऐसी संतान विरली होती है।",
        "explanation_en": "Appreciating good in all while dropping scorekeeping marks the rarest, cleanest soul.",
    },
    {
        "uid": "saami_gurmukh_alif_135",
        "sloka_num": 135,
        "orig_sloka_num": 135,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 149,
        "pdf_page": 369,
        "variants_note": "clean high-res scan on san_0570.pdf p.369; footnote 1 notes variant kholyo, 2 jani",
        "lines_dev": [
            "गुरमुखु कूड़ु कपटु, कंहिं सां करे कीनकी,",
            "सामी जंहिंजो सतिगुरुअ, परुची लाथो पटु,",
            "परमेसरु परघटु, वियापकु ॾिसी विस में।",
        ],
        "lines_roman": [
            "guramukhu kūṛu kapaṭu, kaṁhiṁ sāṁ kare kīnakī,",
            "sāmī jaṁhiṁjo satigurua, parucī lātho paṭu,",
            "parameśaru paraghaṭu, viyāpaku ɗisī visa meṁ.",
        ],
        "hi": [
            "सच्चा गुरमुख कभी किसी के साथ झूठ या कपट नहीं करता,",
            "सामी कहते हैं, उसके ऊपर से सद्गुरु ने प्रसन्न होकर भ्रम का परदा उठा दिया है—",
            "और अब वह पूरे विश्व के भीतर परम ईश्वर को प्रत्यक्ष व्याप्त देखता है!",
        ],
        "en": [
            "The true Gurmukh plays zero deceit or falsehood with anyone—",
            "Pleased, the true Guru lifted off his blind veil, says Saami,",
            "Leaving the supreme Lord visibly woven through the whole wide world!",
        ],
        "poetic_hi": (
            "गुरमुख झूठ-कपट न करे, किसी के संग में आज,\n"
            "ख़ुश हो सद्गुरु ने हटा, दिया परदा-ताज;\n"
            "परमेसर प्रत्यक्ष दिखे, सामी सकल जहान—\n"
            "कण-कण में व्यापा हुआ, अखंड ज्योति-विधान!"
        ),
        "poetic_en": (
            "No trickery or sideways lie slips past a Gurmukh's lips;\n"
            "Pleased, the true Guru drew away the curtain's heavy eclipse.\n"
            "Now God shines plain and visible across the entire earth—\n"
            "Pervading every single shape, says Saami, from its birth."
        ),
        "explanation_hi": "जब हर प्राणी में ईश्वर साक्षात् दिखे, तो छल-कपट करने की गुंजाइश अपने आप समाप्त हो जाती है।",
        "explanation_en": "Once God shines plainly through everyone, deceit naturally stops making sense.",
    },
    {
        "uid": "saami_gurmukh_alif_136",
        "sloka_num": 136,
        "orig_sloka_num": 136,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 150,
        "pdf_page": 370,
        "variants_note": "clean high-res scan on san_0570.pdf p.370; footnotes explain Chataka bird & bumblebee",
        "lines_dev": [
            "गुरमुखु कीन घंटे, ब्रह्म प्रीत परतीति कों,",
            "चातिक जान चित में, सदा सामी रामु रटे,",
            "भँवर जान वेधियो रहे, संसो सभु सटे,",
            "बेहद बोलिद चती, अलिप जी आकाश जी।",
        ],
        "lines_roman": [
            "guramukhu kīna ghaṭe, brahma prīti paratīti koṁ,",
            "cātika jāna cita meṁ, sadā sāmī rāmu raṭe,",
            "bhaṁvara jāna vedhiyo rahe, saṁso sabhu saṭe,",
            "behada bolida catī, alipa jī ākāśa jī.",
        ],
        "hi": [
            "सच्चा गुरमुख ब्रह्म-प्रेम और विश्वास से कभी पीछे नहीं हटता,",
            "सामी कहते हैं, चातक पक्षी की तरह मन ही मन सदा राम को पुकारता रहता है;",
            "सारा संशय फेंककर वह भँवरे की तरह आनंद-सुगंध में रमा रहता है—",
            "और निर्लेप आकाश के उस असीम संदेश को स्पष्ट देख लेता है!",
        ],
        "en": [
            "The true Gurmukh never shrinks from God-love or steady trust;",
            "Like the rain-bird Chataka he calls Ram nonstop inside, says Saami;",
            "Tossing all doubt away, entranced like a bumblebee in nectar—",
            "He hears clearly the boundless speech of the spotless sky!",
        ],
        "poetic_hi": (
            "ब्रह्म-प्रीति से कभी नहीं, गुरमुख घटे तनिक,\n"
            "चातक ज्यों चित राम रटे, सामी अटल रसिक;\n"
            "भँवरे-सा रमा सुगंध में, संशय दिया विदा—\n"
            "अलिप आकाश की वाणी, बूझे असीम सदा!"
        ),
        "poetic_en": (
            "No true Gurmukh ever retreats from God-love or firm trust;\n"
            "Like the rain-bird calling clouds, Ram rings inside his dust.\n"
            "Lost like a bee in nectar-scent, throwing doubt wide by—\n"
            "He reads the boundless open note inside the spotless sky."
        ),
        "explanation_hi": "चातक की एकनिष्ठ प्यास और भँवरे की तल्लीनता—दोनों मिलकर असीम आकाश का अनुभव कराती हैं।",
        "explanation_en": "Chataka's one-pointed thirst paired with the bee's immersion opens the boundless sky.",
    },
    {
        "uid": "saami_gurmukh_alif_137",
        "sloka_num": 137,
        "orig_sloka_num": 137,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 150,
        "pdf_page": 370,
        "variants_note": "clean high-res scan on san_0570.pdf p.370",
        "lines_dev": [
            "गुरमुखु गुरिआणी, कोड़नि में को हिकड़ो,",
            "जंहिं मिली साध संगति सां, अलिप लिनु लाई,",
            "ॾिसी मुंहु महबूब जो, ममता मिटाई,",
            "वञाई वाई, वञी सामी चढ़ियो सीर ते।",
        ],
        "lines_roman": [
            "guramukhu guriāṇī, koṛani meṁ ko hikaṛo,",
            "jaṁhiṁ milī sādha saṁgati sāṁ, alipa linu lāī,",
            "ɗisī muṁhu mahabūba jo, mamatā miṭāī,",
            "vañāī vāī, vañī sāmī caṛhiyo sīra te.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही सच्चा गुरु-अनुरागी गुरमुख निकलता है,",
            "जिसने साधु-संगति में जुड़कर निर्लेप प्रभु से लगन लगा ली;",
            "प्रियतम का मुख देखकर उसने अपनी सारी ममता मिटा डाली—",
            "और व्यर्थ बोल-चर्चा त्यागकर, सामी कहते हैं, मुख्य धारा पर जा बैठा!",
        ],
        "en": [
            "Only one true Guru-steeped soul emerges out of ten million—",
            "Who joined good saints and fastened spotless love within;",
            "Gazing on the Beloved's face, he wiped all clinging away—",
            "Dropping idle noise to ride the deep midstream, says Saami!",
        ],
        "poetic_hi": (
            "गुर-रँगा कोई एक ही, करोड़ों में आज,\n"
            "साध-संग मिल जोड़ ली, निर्लेप लगन जहाज़;\n"
            "प्रियतम-मुख देख मिटा दी, ममता मन-तमाम—\n"
            "कोरी वाणी त्याग चढ़ा, सामी सीर-धाम!"
        ),
        "poetic_en": (
            "One Guru-soaked traveler rises out of ten million wide,\n"
            "Fastening spotless longing where true saints abide.\n"
            "One glimpse of the Beloved wipes clinging completely past—\n"
            "Dropping loud chatter, says Saami, he rides midstream fast."
        ),
        "explanation_hi": "प्रियतम के एक दर्शन से ममता और वाक्-प्रपंच दोनों शांत होकर चेतना मुख्य धारा में टिकती है।",
        "explanation_en": "Seeing the Beloved erases clinging and idle chatter, steadying life in midstream.",
    },
    {
        "uid": "saami_gurmukh_alif_138",
        "sloka_num": 138,
        "orig_sloka_num": 138,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 150,
        "pdf_page": 370,
        "variants_note": "clean high-res scan on san_0570.pdf p.370",
        "lines_dev": [
            "गुरमुखु जाणे छलु, काया माया कुल जो,",
            "कियो जंहिं गुर गियाति सां, अंदर मंझि अदलु,",
            "जाॻी कढियाइनि जीअ मूं, सामी सभु ख़ललु,",
            "करे राजु अचलु, साखी थी संसार में।",
        ],
        "lines_roman": [
            "guramukhu jāṇe chalu, kāyā māyā kula jo,",
            "kiyo jaṁhiṁ gura giyāti sāṁ, aṁdara maṁjhi adalu,",
            "jāg̱ī kaḍhiyāini jīa mūṁ, sāmī sabhu khalalu,",
            "kare rāju acalu, sākhī thī saṁsāra meṁ.",
        ],
        "hi": [
            "सच्चा गुरमुख देह, माया और कुल-वंश के सारे छल को पहचान लेता है,",
            "गुरु-ज्ञान के सहारे उसने अपने भीतर न्याय और विवेक (अदल) स्थापित कर लिया;",
            "जागकर उसने अपने जी से सारी बाधा-हलचल निकाल फेंकी, सामी कहते हैं—",
            "और अब संसार का शांत साक्षी बनकर अचल राज करता है!",
        ],
        "en": [
            "The Gurmukh sees right through body, wealth, and clan deceit,",
            "Setting clear justice indoors by Guru-wisdom;",
            "Waking to sweep all disturbance cleanly out, says Saami—",
            "He rules unshakably as calm Witness over the world!",
        ],
        "poetic_hi": (
            "काया-माया-कुल का छल, गुरमुख जान लिया,\n"
            "गुर-ज्ञान से भीतर अपने, सच्चा न्याय किया;\n"
            "जंजाल-ख़लल निकाल दिया, जागकर सामी आज—\n"
            "साक्षी बन संसार का, करे अचल स्वराज!"
        ),
        "poetic_en": (
            "Seeing straight through the games of flesh, wealth, and proud name,\n"
            "He sets clean justice indoors lit by Guru's steady flame.\n"
            "Sweeping static out while wide awake, says Saami, bold—\n"
            "He reigns unshaken Witness over everything we hold."
        ),
        "explanation_hi": "अपने ही भीतर न्याय और विवेक स्थापित करते ही साधक बिना भागे संसार पर अचल राज करता है।",
        "explanation_en": "Setting fair discernment inside makes one an unshaken Witness right in worldly life.",
    },
    {
        "uid": "saami_gurmukh_alif_139",
        "sloka_num": 139,
        "orig_sloka_num": 139,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 151,
        "pdf_page": 371,
        "variants_note": "clean high-res scan on san_0570.pdf p.371",
        "lines_dev": [
            "गुरमुखु जो गुज़रानु, सदा साध संगति में,",
            "जंहिंखे ॾिनो सतिगुरुअ, सिक समुझ जो दानु,",
            "रखे न रतीअ जेत्रो, अंदर में अभिमानु,",
            "सम ॾिसे भगवानु, चीटीअ अऊं कुंजर में।",
        ],
        "lines_roman": [
            "guramukhu jo guzarānu, sadā sādha saṁgati meṁ,",
            "jaṁhiṁkhe ɗino satigurua, sika samujha jo dānu,",
            "rakhe n ratīa jetro, aṁdara meṁ abhimānu,",
            "sama ɗise bhagavānu, cīṭīa aūṁ kuṁjara meṁ.",
        ],
        "hi": [
            "सच्चे गुरमुख का समय सदा साधु-संगति में ही बीतता है,",
            "जिसे सद्गुरु ने प्रेम और समझ दोनों का अनमोल दान दे दिया;",
            "वह अपने भीतर रत्ती-भर भी अभिमान नहीं रखता—",
            "और चींटी तथा हाथी दोनों में एक ही भगवान को समान देखता है!",
        ],
        "en": [
            "The true Gurmukh spends his days forever in saintly company,",
            "Gifted both longing and clear sense by the true Guru;",
            "Holding not even a tiny seed of pride indoors—",
            "He sees the very same God inside both ant and elephant!",
        ],
        "poetic_hi": (
            "गुरमुख का जीवन बीते, साधू-संगति माँहि,\n"
            "सिक और समझ का दान दिया, सद्गुरु ने सुख-छाँहि;\n"
            "रत्ती-भर अभिमान न रखे, भीतर निर्मल ज्ञान—\n"
            "चींटी और गजराज में, देखे एक भगवान!"
        ),
        "poetic_en": (
            "A Gurmukh spends his earthly hours where honest saints abide,\n"
            "Handed both thirst and clear good sense straight from his steady guide.\n"
            "Not a red seed's speck of pride stays tucked inside his heart—\n"
            "Seeing the exact same God in ant and elephant alike."
        ),
        "explanation_hi": "प्रेम और समझ साथ हों तो रत्ती-भर भी घमंड नहीं बचता और सब जीवों में भगवान दिखते हैं।",
        "explanation_en": "Longing paired with sense erases even a tiny seed of pride and reveals God equally.",
    },
    {
        "uid": "saami_gurmukh_alif_140",
        "sloka_num": 140,
        "orig_sloka_num": 140,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 151,
        "pdf_page": 371,
        "variants_note": "clean high-res scan on san_0570.pdf p.371",
        "lines_dev": [
            "गुरमुखु दूरि भजे, मनमुखु मूढ़ अजाण कों,",
            "घाटो जाणे पांहिंजो, हथ में कीन हजे,",
            "करे उदासु गुरुअ खे, वञे पाण कजे,",
            "मतां नांउ लजे, सामी तुंहिंजो जग में।",
        ],
        "lines_roman": [
            "guramukhu dūri bhaje, manamukhu mūṛha ajāṇa koṁ,",
            "ghāṭo jāṇe pāṁhiṁjo, hatha meṁ kīna haje,",
            "kare udāsu gurua khe, vañe pāṇa kaje,",
            "matāṁ nāṁu laje, sāmī tuṁhiṁjo jaga meṁ.",
        ],
        "hi": [
            "सच्चा गुरमुख मूर्ख और अज्ञानी मनमुख से दूर ही रहता है,",
            "जो केवल अपना घाटा करता है और कुछ भी ठीक से सँभाल नहीं पाता;",
            "वह गुरु को भी उदास-निराश कर अपना ही नुकसान कर बैठता है—",
            "सामी कहते हैं, संभलो, कहीं जग में तुम्हारा नाम लज्जित न हो जाए!",
        ],
        "en": [
            "The Gurmukh steers far clear of stubborn, clueless fools,",
            "Who bring loss upon themselves and never hold good steady;",
            "Disappointing even the Guru, they end up spoiling their own case—",
            "Take care lest your good name face shame in the world, says Saami!",
        ],
        "poetic_hi": (
            "गुरमुख दूर रहे सदा, मूढ़-अजान के साथ,\n"
            "अपना ही घाटा करे, सधता न कोई हाथ;\n"
            "गुरु को उदास कर ख़ुद बिगड़े, सामी करो विवेक—\n"
            "कहीं न लाज उड़े जग में, बचाओ नाम अनेक!"
        ),
        "poetic_en": (
            "The Gurmukh steps wide past the loud, self-blinded fool,\n"
            "Who piles up loss and fumbles every quiet golden tool.\n"
            "Saddening his own teacher just to wound himself at last—\n"
            "Guard your honest name from shame, says Saami, standing fast."
        ),
        "explanation_hi": "मूर्ख कुसंग से बचना और गुरु का मान रखना ही स्वयं को अपयश व घाटे से बचाना है।",
        "explanation_en": "Skipping foolish company and honoring one's guide protects both heart and name.",
    },
    {
        "uid": "saami_gurmukh_alif_141",
        "sloka_num": 141,
        "orig_sloka_num": 141,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 151,
        "pdf_page": 371,
        "variants_note": "clean high-res scan on san_0570.pdf p.371",
        "lines_dev": [
            "गुरमुखु गहर गंभीर, रता रहनि रंग में,",
            "ममत वञाई मन जी, थिया सामी निरमल नीर,",
            "गॾिया गहारिनि सभि सां, बिनि कंढियूं अऊं कमर,",
            "वञी चढ़िया सीर, लहरियूं कुन लंघे करे।",
        ],
        "lines_roman": [
            "guramukhu gahara gaṁbhīra, ratā rahani raṁga meṁ,",
            "mamata vañāī mana jī, thiyā sāmī niramala nīra,",
            "gaɗiyā gahārini sabhi sāṁ, bini kaṁḍhiyūṁ aūṁ kamara,",
            "vañī caṛhiyā sīra, lahariyūṁ kuna laṁghe kare.",
        ],
        "hi": [
            "सच्चे गुरमुख गहरे और गंभीर होकर सदा प्रेम-रंग में रँगे रहते हैं,",
            "मन की ममता मिटाकर वे, सामी कहते हैं, निर्मल जल जैसे स्वच्छ हो जाते हैं;",
            "सबके बीच घुल-मिलकर रहते हुए भी दोनों किनारों और संकटों से ऊपर उठ जाते हैं—",
            "और लहरों व भँवरों को लाँघकर सीधी मुख्य धारा पर चढ़ चलते हैं!",
        ],
        "en": [
            "Deep and serene, true Gurmukhs stay dyed in Love's warm shade;",
            "Dropping clinging, they turn pure as clear water, says Saami;",
            "Mixing kindly with everyone past both steep banks and narrows—",
            "Crossing waves and whirlpools, they ride the strong midstream!",
        ],
        "poetic_hi": (
            "गहरे गंभीर गुरमुख सदा, रँगे प्रेम के रंग,\n"
            "ममता त्याग हुए निर्मल जल, सामी अचल अभंग;\n"
            "सब संग घुल पर सबसे ऊपर, ऊँचे तीर-कगार—\n"
            "लहर-भँवर लाँघ चढ़ गए, गहरी सीर के पार!"
        ),
        "poetic_en": (
            "Deep and steady stand Gurmukhs dyed warm inside the hue,\n"
            "Clear as running spring water when clinging clears right through.\n"
            "Kind with everyone yet past steep cliffs and rocky seams—\n"
            "Clearing waves and whirlpools, they ride the deepest streams."
        ),
        "explanation_hi": "गहरी गंभीरता और निर्मलता से साधक सबमें रहकर भी भँवर-लहरें सहज पार कर लेता है।",
        "explanation_en": "Depth and cleanliness let a seeker move among all yet cruise safely past whirlpools.",
    },
    {
        "uid": "saami_gurmukh_alif_142",
        "sloka_num": 142,
        "orig_sloka_num": 142,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 152,
        "pdf_page": 372,
        "variants_note": "clean high-res scan on san_0570.pdf p.372; classic mute-eating-jaggery proverb!",
        "lines_dev": [
            "गुरमुखु पदु पाई, कंहिंखे सले कीनकी,",
            "अलिथी पहर अंदर में, पियो सामी सलाहें,",
            "जिअं गुंगो गुड़ु खाई, मुशकी कुछे कीनकी।",
        ],
        "lines_roman": [
            "guramukhu padu pāī, kaṁhiṁkhe sale kīnakī,",
            "alithī pahara aṁdara meṁ, piyo sāmī salāheṁ,",
            "jiaṁ guṁgo guṛu khāī, muśakī kuche kīnakī.",
        ],
        "hi": [
            "सच्चा गुरमुख परम पद पाकर भी किसी से उसका शोर या प्रचार नहीं करता,",
            "वह निर्लेप होकर हर पहर भीतर ही, सामी कहते हैं, प्रभु का गुणगान पीता रहता है—",
            "जैसे कोई गूँगा व्यक्ति गुड़ खाकर केवल भीतर-ही-भीतर मुस्कुराता है, पर बोलकर नहीं बताता!",
        ],
        "en": [
            "Even after winning the peak, the Gurmukh tells nobody aloud;",
            "Unstained through every watch, he praises quietly within, says Saami—",
            "Just like a mute who tastes sweet jaggery and only smiles without a word!",
        ],
        "poetic_hi": (
            "परम पद पाकर गुरमुख, कहे न किसी से बोल,\n"
            "भीतर हर पहर सामी पिए, अखंड प्रेम अनमोल;\n"
            "जैसे गूँगा गुड़ खाकर, बस मन ही मुस्काए—\n"
            "स्वाद वही जो चखे जान, वाणी कह न पाए!"
        ),
        "poetic_en": (
            "Winning the summit, the Gurmukh hangs out zero neon sign;\n"
            "Unstained each watch, he sips sweet praise quietly where thoughts shine.\n"
            "Like a mute man tasting jaggery—eyes twinkling wide and bright—\n"
            "Smiling deep inside, says Saami, unable to recite."
        ),
        "explanation_hi": "संत-परंपरा का प्रसिद्ध दृष्टांत: परम अनुभव का स्वाद गूँगे के गुड़ जैसा मौन मुस्कान है।",
        "explanation_en": "Classic Sant image: peak realization tastes like jaggery on a mute tongue—all smile, zero speech.",
    },
    {
        "uid": "saami_gurmukh_alif_143",
        "sloka_num": 143,
        "orig_sloka_num": 143,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 152,
        "pdf_page": 372,
        "variants_note": "clean high-res scan on san_0570.pdf p.372; footnote notes L3 absent in Koirimal/Chapi",
        "lines_dev": [
            "गुरमुखु वधाई, प्रिम देहाड़ी पांहिंजी,",
            "मिली साध संगति सां, नित हरि गुण गाई,",
            "समुझे सारु लनिनि जो, मुंहु मढ़ीअ पाई,",
            "अविद्या पटु लाही, सामी ॾिसी सरूप खे।",
        ],
        "lines_roman": [
            "guramukhu vadhāī, prima dehāṛī pāṁhiṁjī,",
            "milī sādha saṁgati sāṁ, nita hari guṇa gāī,",
            "samujhe sāru lanini jo, muṁhu maṛhīa pāī,",
            "avidiyā paṭu lāhī, sāmī ɗisī sarūpa khe.",
        ],
        "hi": [
            "सच्चा गुरमुख अपना हर दिन प्रेम और भक्ति में ही बिताता और बढ़ाता है,",
            "साधु-संगति में जुड़कर वह नित्य हरि के गुण गाता रहता है;",
            "संत-कुटिया की ओर मुख मोड़कर वह शब्दों के सार को ठीक से समझता है—",
            "और अविद्या का परदा उतारकर, सामी कहते हैं, अपने स्वरूप का दर्शन करता है!",
        ],
        "en": [
            "The true Gurmukh grows his days rich inside quiet love,",
            "Singing God's praise daily inside saintly company;",
            "Turning toward the hermitage to nail the inner meaning—",
            "He lifts ignorance's veil to behold pure Being, says Saami!",
        ],
        "poetic_hi": (
            "प्रेम में अपना हर दिन, गुरमुख जाए बढ़ाय,\n"
            "साध-संग मिल हर घड़ी, हरि के गुण को गाय;\n"
            "कुटिया ओर मुँह मोड़के, सार समझे अनूप—\n"
            "अविद्या पट हटा सामी, निहारे निज सरूप!"
        ),
        "poetic_en": (
            "Day by day the Gurmukh builds his hours thick with love,\n"
            "Humming God's good qualities with saints beneath sky above.\n"
            "Facing the humble hermitage to grasp the marrow clean—\n"
            "Pulling ignorance's blindfold off, says Saami, Being's seen."
        ),
        "explanation_hi": "हर दिन सत्संग और गुणगान से संवरता है—जब तक अविद्या का परदा स्वयं हट न जाए।",
        "explanation_en": "Steady love and praise lift ignorance's veil until your own true Form appears.",
    },
    {
        "uid": "saami_gurmukh_alif_144",
        "sloka_num": 144,
        "orig_sloka_num": 144,
        "sub_section": "Gurmukh (Alif)",
        "book_page": 152,
        "pdf_page": 372,
        "variants_note": "clean high-res scan on san_0570.pdf p.372; footnote 1 glosses niuwan=humility",
        "lines_dev": [
            "गुरमुखु शिवु शकति, बिई ॾिसे पाण में,",
            "सदाईं निउवां रहे, पाई उची मति,",
            "सामी कलिपत रे करे, सभि जी भाअ भगति,",
            "साखी जाणे सति, चीटीअ अऊं कुंजर में।",
        ],
        "lines_roman": [
            "guramukhu śivu śakati, biī ɗise pāṇa meṁ,",
            "sadāīṁ niuvāṁ rahe, pāī ucī mati,",
            "sāmī kalipata re kare, sabhi jī bhāa bhagati,",
            "sākhī jāṇe sati, cīṭīa aūṁ kuṁjara meṁ.",
        ],
        "hi": [
            "सच्चा गुरमुख शिव और शक्ति—दोनों को अपने ही भीतर विद्यमान देखता है,",
            "ऊँची से ऊँची बुद्धि पाकर भी वह सदा झुककर विनम्र बना रहता है;",
            "सामी कहते हैं, बिना किसी कल्पना के वह सबके प्रति प्रेम-भक्ति रखता है,",
            "और चींटी तथा हाथी दोनों में उसी एक सत्य साक्षी को जानता है!",
        ],
        "en": [
            "The Gurmukh spots both Shiva and Shakti alive inside himself;",
            "Even holding the highest wisdom, he walks humble and bowed;",
            "Offering love and respect to all without bias, says Saami—",
            "Knowing one True Witness in ant and elephant alike!",
        ],
        "poetic_hi": (
            "शिव और शक्ति दोनों को, गुरमुख देखे माँहि,\n"
            "ऊँची मति पाकर भी, झुक के चले सदाँहि;\n"
            "बिन कल्पना सबका करे, सामी भाव-सत्कार—\n"
            "चींटी-गज में एक साखी, सत्य अखंड आधार!"
        ),
        "poetic_en": (
            "He sees both Shiva and Shakti awake inside his own chest,\n"
            "Staying bent low in humbleness though blessed above the rest.\n"
            "Unbiased love honors everyone, says Saami, large and small—\n"
            "One True Witness living inside ant and elephant all."
        ),
        "explanation_hi": "शिव-शक्ति का भीतर मिलन, सर्वोच्च मति के साथ विनम्रता और सर्वभूत समदृष्टि—यही पूर्ण गुरमुख है।",
        "explanation_en": "Shiva-Shakti seen within, humility alongside high wisdom, equal honor for all—a true Gurmukh.",
    },
]
