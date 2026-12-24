#!/usr/bin/env python3
"""Batch 5.6h: Satsang Mahima (Alif) #25-36 (san_0570.pdf pp.251-254, book pp.31-34).

Includes Tenth Door (#25), pearl/gold/lotus-seed offering (#26), six darshanas
/ four Vedas / eighteen Puranas (#29), and ant-and-elephant Advaita (#33)!
Visually proofed straight from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "satsang_mahima"
CHAPTER_UID = "saami_ang_11_satsang_mahima"

SLOKAS: list[dict] = [
    {
        "uid": "saami_satsang_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 31,
        "pdf_page": 251,
        "variants_note": "apparatus: 'तॾहीं (को)', 'जी (को)'; Tenth Door (दसवों दरु) motif",
        "lines_dev": [
            "भाॻनि ॾिनो भरु, लधी जाॻी समुझ अंदर में,",
            "कियो साध संगति जो, अदब सां आदरु,",
            "तंहिं पियारी राम रसु, खोलियो दसवों दरु,",
            "मिटी ॾुखु डमरु, सामी मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "bhāg̱ani ɗino bharu, ladhī jāg̱ī samujha aṁdara meṁ,",
            "kiyo sādha saṁgati jo, adaba sāṁ ādaru,",
            "taṁhiṁ piyārī rāma rasu, kholiyo dasavoṁ daru,",
            "miṭī ɗukhu ḍamaru, sāmī miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "सौभाग्य ने भरपूर साथ दिया और मेरे भीतर जागृत समझ उदित हो गई,",
            "मैंने पूरे अदब और श्रद्धा से साधु-संगति का आदर किया,",
            "उसी संगति ने राम-रस पिलाकर मेरे भीतर का दसवाँ द्वार खोल दिया—",
            "दुख और हलचल मिट गए और, सामी कहते हैं, अपने स्वरूप से मिलन हो गया!",
        ],
        "en": [
            "Good fortune poured in brimming, waking clear awareness inside,",
            "With reverence and grace I honored the company of true saints;",
            "Pouring Ram's sweet nectar, they unlocked the Tenth Door—",
            "Grief and uproar vanished, and union with pure Being dawned, says Saami!",
        ],
        "poetic_hi": (
            "भाग ने भरकर साथ दिया, भीतर जागी सूझ,\n"
            "अदब-आदर से साधु-संग को, सिर नवाया बूझ;\n"
            "राम-रस पिला खोल दिया, दसवों दर एक बार—\n"
            "दुख-हलचल मिटे सामी, सरूप मिला साकार!"
        ),
        "poetic_en": (
            "Fortune tipped the bucket full and woke clear wit inside,\n"
            "With quiet awe I honored saints who walked the honest tide.\n"
            "Pouring Ram's bright nectar in, they swung the Tenth Door wide—\n"
            "Noise and sorrow dropped, says Saami, as Being stood beside."
        ),
        "explanation_hi": "विनम्र आदर से किया गया सत्संग राम-रस पिलाकर भीतर का दसवाँ द्वार स्वतः खोल देता है।",
        "explanation_en": "Respectful presence in saintly company pours Ram's nectar and springs open the hidden Tenth Door.",
    },
    {
        "uid": "saami_satsang_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 31,
        "pdf_page": 251,
        "variants_note": "5-line sloka! fn.1 कंचन = सोनो; fn.2 पाबूंण = पबूंण (lotus-seed pods); fn.3 तोषा = धरी; var 'तंहिं (गियानी में कोनेही)'",
        "lines_dev": [
            "कहड़ी भेट धरियाँ, सामी साध संगति खे,",
            "हीरा माणिक मोती, कंचन थाल भरियां,",
            "पत पटंबर, पाबूंण, तोषा ढेर धरियाँ,",
            "तोणी सदक़े सिरु करियां, ताणीअ पुजी,",
            "त प्रिम रलीअ सां।",
        ],
        "lines_roman": [
            "kahaṛī bheṭa dhariyāṁ, sāmī sādha saṁgati khe,",
            "hīrā māṇika motī, kaṁcana thāla bhariyāṁ,",
            "pata paṭaṁbara, pābūṁṇa, toṣā ḍhera dhariyāṁ,",
            "toṇī sadaqe siru kariyāṁ, tāṇīa pujī,",
            "ta prima ralīa sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, भला मैं साधु-संगति के आगे कौन-सी भेंट रखूँ?",
            "चाहे हीरे, माणिक और मोतियों से सोने के थाल भरकर रख दूँ,",
            "चाहे रेशमी वस्त्र, पबूंण (कमल-बीज) और उपहारों के ढेर लगा दूँ,",
            "यहाँ तक कि यदि अपना सिर भी न्योछावर कर दूँ, तो भी क्या बराबरी हो पाएगी—",
            "उनके प्रेम-मिलन के एक क्षण से भी किसी धन की तुलना नहीं!",
        ],
        "en": [
            "What gift could I ever lay before the company of saints, says Saami?",
            "Even filling golden trays with diamonds, rubies, and pearls,",
            "Piling up fine silk robes, lotus-seeds, and heaps of treasure,",
            "Even laying down my very head in sacrifice—still how could it match",
            "One single moment of joyful union inside their love?",
        ],
        "poetic_hi": (
            "क्या भेट चढ़ाऊँ सामी मैं, साधु-संग के आगे?\n"
            "हीरा-माणिक-मोती के, सोने के थाल सजा के;\n"
            "रेशम, पबूंण, उपहार के ढेर लगा दूँ हजार—\n"
            "चाहे सिर भी सदक़े कर दूँ, तौ भी न तौले यार—\n"
            "उस प्रेम-रली के एक पल से!"
        ),
        "poetic_en": (
            "What offering could I set down before the saints' warm room?\n"
            "Gold platters heaped with pearls and gems shining through the gloom,\n"
            "Fine silks, sweet lotus-seeds, piled treasures bright and high—\n"
            "Even gifting my own head could barely come near by\n"
            "One breath of love's embrace."
        ),
        "explanation_hi": "सोने के थाल और रेशमी भेंटें सांसारिक हैं; सच्चे सत्संग के एक प्रेम-क्षण का कोई मोल नहीं लग सकता।",
        "explanation_en": "No heap of silk, gold, or pearls can pay for even one breath spent inside loving fellowship.",
    },
    {
        "uid": "saami_satsang_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 31,
        "pdf_page": 251,
        "variants_note": "fn.4 ओराटा = माता में वरितल बार अगियां देवीअ जी सराह जो गीतु (mother's blessing song); fn.5 घटि = दिल",
        "lines_dev": [
            "ओराटा आहिनि, ॻाल्हियूं सापुरसनि जूं,",
            "ममता मैलु अंदर जी, धोई सभु लाहिनि,",
            "निरमलु करे मन खे, पद में पहुंचाअनि,",
            "सभु घटि लखाइनि, सामी सुपिरिनि खे।",
        ],
        "lines_roman": [
            "orāṭā āhini, g̱ālhiyūṁ sāpurasani jūṁ,",
            "mamatā mailu aṁdara jī, dhoī sabha lāhini,",
            "niramalu kare mana khe, pada meṁ pahuṁcāani,",
            "sabhu ghaṭi lakhāini, sāmī supirini khe.",
        ],
        "hi": [
            "संत महापुरुषों के वचन माँ की लोरी और आशीष-गीत जैसे पावन होते हैं,",
            "वे भीतर जमी ममता की सारी मैल को धोकर उतार देते हैं,",
            "मन को निर्मल बनाकर साधक को सीधे परम पद पर पहुँचा देते हैं,",
            "और सामी कहते हैं, हर एक हृदय के भीतर प्रियतम के दर्शन करा देते हैं!",
        ],
        "en": [
            "The words of noble saints ring sweet like a mother's blessing lullaby,",
            "Scrubbing every stain of inner clinging cleanly off;",
            "Making the mind spotless, they carry you straight to the highest state—",
            "And show the Beloved glowing inside every heart, says Saami!",
        ],
        "poetic_hi": (
            "माँ की लोरी-आशीष जैसी, वाणी संत-महापुरस की,\n"
            "भीतर की ममता-मैल धो, मिटा दे धूल बरस की;\n"
            "मन निर्मल कर पहुँचा दें सीधे परम पद-द्वार—\n"
            "हर घट में दिखा दें सामी, प्रीतम का दीदार!"
        ),
        "poetic_en": (
            "Saints' sayings hum like mothers' hymns sung over resting cribs,\n"
            "Washing clinging grime right off the weary spirit's ribs.\n"
            "Making the heart spotless bright to stand on highest ground—\n"
            "In every chest, says Saami, the Beloved glows around."
        ),
        "explanation_hi": "संतों की वाणी डाँट नहीं, माँ की लोरी जैसी है—वह प्यार से मैल धोकर हर दिल में प्रभु दिखा देती है।",
        "explanation_en": "Saintly counsel sounds less like a scolding lecture than a mother's hymn washing the heart clean.",
    },
    {
        "uid": "saami_satsang_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 32,
        "pdf_page": 252,
        "variants_note": "fn.1 कोरियूं = करड़ी (hard crust/layers of grime)",
        "lines_dev": [
            "ॻाल्हिनि मंझि आहिनि, मिठियूं ॻाल्हियूं गोत जूं,",
            "ॾेई ॾस सजण जा, तिअं सजणु मिलाइनि,",
            "कोरियूं सी लाहिनि, सामी कसु अंदर जी।",
        ],
        "lines_roman": [
            "g̱ālhini maṁjhi āhini, miṭhiyūṁ g̱ālhiyūṁ gota jūṁ,",
            "ɗeī ɗasa sajaṇa jā, tiaṁ sajaṇu milāini,",
            "koriyūṁ sī lāhini, sāmī kasu aṁdara jī.",
        ],
        "hi": [
            "सामान्य बातों में भी संतों के यहाँ प्रियतम के कुल-गोत्र की मीठी बातें होती हैं,",
            "उस मित्र का पता-ठिकाना बताकर वे सीधे उसी मित्र से मिला देते हैं,",
            "और सामी कहते हैं, भीतर जमी कठोर परत और मैल को सहज ही खुरचकर उतार देते हैं!",
        ],
        "en": [
            "Even inside everyday chat, saints weave sweet tales of the Beloved's kin,",
            "Giving exact directions to the Friend, they bring you face to face;",
            "Scraping away hard crusts of inner rust cleanly, says Saami!",
        ],
        "poetic_hi": (
            "संतों की बातों में बहें, प्रीतम-गोत की मिठास,\n"
            "पता बता सज्जन का, सीधे करा दें मुलाक़ात;\n"
            "भीतर की कड़ी परत-मैल—\n"
            "सामी! छिन में खुरच के, कर दें दिल को साफ़!"
        ),
        "poetic_en": (
            "Even plain talk with saints flows sweet with tidings of the Friend,\n"
            "Handing clear directions so the search hits its right end.\n"
            "Hard crusts of old tarnish indoors—\n"
            "Scraped off clean, says Saami, till the gleaming mirror shines."
        ),
        "explanation_hi": "सत्संग की मीठी चर्चा केवल समय-यापन नहीं; वह पता बताकर भीतर जमी पुरानी पपड़ी खुरच देती है।",
        "explanation_en": "Warm conversation about the Beloved works quietly like a scraper removing years of inner crust.",
    },
    {
        "uid": "saami_satsang_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 32,
        "pdf_page": 252,
        "variants_note": "fn.2 छे = इशारो दरशन ॾांहं (6 darshanas); fn.3 चार = चार वेद; fn.4 अठारह = अठारहन पुराण; fn.5 वहिवाह = दरियाह; var 'सभ (को)', 'छे (गर)'",
        "lines_dev": [
            "लोड़ी नितु चई, छे चार अठारह मुख सां,",
            "तप तीरथ साधन करे, गुफ़ा मंझि रहे,",
            "बिना साध संगति जी, वहिवाह मंझि वहे,",
            "सामी कीअं लही, पुनी ॾेई पाण खे।",
        ],
        "lines_roman": [
            "loṛī nitu caī, che cāra aṭhāraha mukha sāṁ,",
            "tapa tīratha sādhana kare, gufā maṁjhi rahe,",
            "binā sādha saṁgati jī, vahivāha maṁjhi vahe,",
            "sāmī kīaṁ lahī, punī ɗeī pāṇa khe.",
        ],
        "hi": [
            "चाहे कोई रोज़ छह दर्शन, चार वेद और अठारह पुराण मुँह से रटकर खोजे,",
            "तप, तीर्थ और साधना करता हुआ अंधेरी गुफा में भी बैठा रहे,",
            "फिर भी साधु-संगति के बिना वह संसार के तेज़ दरिया में बहता ही रहता है,",
            "सामी कहते हैं, बिना स्वयं को सौंपे वह परम सत्य को कैसे पा सकेगा?",
        ],
        "en": [
            "Though you search reciting six philosophies, four Vedas, and eighteen Puranas,",
            "Practicing penance and pilgrimage, sitting even inside a dark cave;",
            "Without saintly company you still sweep down life's fierce river—",
            "How could you ever find It, says Saami, without offering yourself up?",
        ],
        "poetic_hi": (
            "छह दरशन, चार वेद, अठारह पुराण रट ले मुख से,\n"
            "तप-तीरथ कर गुफा जा बैठे, दूर जग के सुख से;\n"
            "बिन साधु-संग सामी, वह दरिया-धार में बहता जाय—\n"
            "आपा दिए बिना भला, कैसे वह सच्चा घर पाय?"
        ),
        "poetic_en": (
            "Recite six schools, four Vedas, and eighteen ancient books,\n"
            "Try caves and holy rivers tucked inside forgotten nooks;\n"
            "Without true company you still drift downstream with the tide—\n"
            "How win the Goal, says Saami, without giving up your pride?"
        ),
        "explanation_hi": "छह दर्शन, चार वेद और अठारह पुराणों का पाठ भी तब तक सूखा है जब तक सत्संग और समर्पण न जुड़ें।",
        "explanation_en": "Memorizing twenty-eight classic texts cannot anchor you in a swift river without good company and surrender.",
    },
    {
        "uid": "saami_satsang_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 32,
        "pdf_page": 252,
        "variants_note": "fn.6 परवाण = बहालु (accepted); fn.7 जग = यॻ्य; fn.8 अलाभ = नुक़्सानु; fn.9 ताबूलीअ = महकमता (steadfastness)",
        "lines_dev": [
            "तंहिंजा सभ परवाण, गियान धियान जप जोग जग,",
            "जंहिं मिली साध संगति सां, ॾिनो पांहिंजो पाणु,",
            "ॾुख सुख लाभ अलाभ में, रही ताबूलीअ साणु,",
            "जाणी सभु कलियाणु, सदाईं सामी चए।",
        ],
        "lines_roman": [
            "taṁhiṁjā sabha paravāṇa, giyāna dhiyāna japa joga jaga,",
            "jaṁhiṁ milī sādha saṁgati sāṁ, ɗino pāṁhiṁjo pāṇu,",
            "ɗukha sukha lābha alābha meṁ, rahī tābūlīa sāṇu,",
            "jāṇī sabhu kaliyāṇu, sadāīṁ sāmī cae.",
        ],
        "hi": [
            "ज्ञान, ध्यान, जप, योग और यज्ञ—उसके ये सारे कर्म सहज ही स्वीकृत हो जाते हैं,",
            "जिसने साधु-संगति में जुड़कर अपने आप को समर्पित कर दिया,",
            "दुख-सुख और लाभ-हानि के बीच वह अटल धीरज और संतोष में रहता है,",
            "सामी कहते हैं, और हर घटना को परमात्मा का कल्याण मानकर सदा शांत रहता है!",
        ],
        "en": [
            "Wisdom, stillness, mantra, yoga, and ritual—all count as accepted for him,",
            "Who joined the saints' company and offered up his very self;",
            "Steady and unshaken amid pain, pleasure, profit, and loss—",
            "He treats everything alike as pure blessing, says Saami!",
        ],
        "poetic_hi": (
            "ग्यान-ध्यान, जप-जोग-यज्ञ, सब उसके परवाण हुए,\n"
            "साधु-संग मिल जिसने, आपे को कुर्बान किए;\n"
            "दुख-सुख, लाभ-अलाभ में रहे अटल-धीर के साथ—\n"
            "सामी! सब कल्याण जानकर, सदा प्रसन्न रहे नाथ!"
        ),
        "poetic_en": (
            "Study, mantra, yoga, fire—each rite is stamped complete\n"
            "For one who laid his small self down beside the saints' calm feet.\n"
            "Unmoved amid gain and loss, in comfort or in pain—\n"
            "Everything reads pure blessing, says Saami, sun or rain."
        ),
        "explanation_hi": "जिसने सत्संग में समर्पण कर दिया, उसे सुख-दुख और लाभ-हानि दोनों एक ही कल्याण के दो पहलू दिखते हैं।",
        "explanation_en": "Real surrender passes every exam at once: profit and loss land softly as equal shades of grace.",
    },
    {
        "uid": "saami_satsang_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 33,
        "pdf_page": 253,
        "variants_note": "fn.1 मूढ़ा = मंझेलु (tangled/confused)",
        "lines_dev": [
            "बिया सभि कम कूड़ा, साध संगति हरि भगति री,",
            "सामी समुझनि कीनकी, मूरख मति मूढ़ा,",
            "के गुरुमुख गूढ़ा, परुचा पाणु कढी करे।",
        ],
        "lines_roman": [
            "biyā sabhi kama kūṛā, sādha saṁgati hari bhagati rī,",
            "sāmī samujhani kīnakī, mūrakha mati mūṛhā,",
            "ke gurumukha gūṛhā, parucā pāṇu kaḍhī kare.",
        ],
        "hi": [
            "साधु-संगति और हरि-भक्ति के बिना बाक़ी सारे काम झूठे और खोखले हैं,",
            "सामी कहते हैं, मतिमंद और उलझे हुए मूर्ख यह सच्चाई कभी नहीं समझते,",
            "कोई गहरे गुरुमुख साधक ही अपने आपे को बाहर निकालकर परमात्मा में तृप्त होते हैं!",
        ],
        "en": [
            "Without saintly company and love for God, every other errand rings hollow,",
            "Confused, dull-witted fools never grasp this simple truth, says Saami;",
            "Only deep Gurmukhs step clear of ego and rest completely fulfilled!",
        ],
        "poetic_hi": (
            "साधु-संग और हरि-भक्ति बिन, बाक़ी सब काम झूठे,\n"
            "सामी समझते नहीं इसे, मूरख मति के रूठे;\n"
            "कोई गहरे गुरुमुख साधक ही—\n"
            "आपा बाहर निकालकर, सच में परुच के छूटे!"
        ),
        "poetic_en": (
            "Short of fellowship and love for God, all errands chase thin air,\n"
            "Tangled fools miss what stands plain, says Saami, sitting there.\n"
            "Only rare deep Gurmukhs dare—\n"
            "Step clean outside of ego to rest fulfilled past care."
        ),
        "explanation_hi": "साधु-संग और भक्ति ही जीवन की धुरी हैं; इनके बिना बाहरी उपलब्धियाँ खोखले खिलौने जैसी हैं।",
        "explanation_en": "Without love and honest fellowship, even busy achievements ring hollow like tin coins.",
    },
    {
        "uid": "saami_satsang_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 33,
        "pdf_page": 253,
        "variants_note": "apparatus: 'में (को)', 'साधू नगर सागर में (को)'",
        "lines_dev": [
            "ॿी सभ अथी सूञ, बिना साध संगति जी,",
            "मिरगह तरिश्ना जी जल मूं, सामी लही न अञ,",
            "जाॻिनि पूरन पुंन, त साधू सुख सागरु मिली।",
        ],
        "lines_roman": [
            "ḇī sabha athī sūña, binā sādha saṁgati jī,",
            "miragaha tariśnā jī jala mūṁ, sāmī lahī na aña,",
            "jāg̱ini pūrana puṁna, ta sādhū sukha sāgaru milī.",
        ],
        "hi": [
            "साधु-संगति के बिना बाक़ी सारी दुनिया सूनी और खाली है,",
            "सामी कहते हैं, मृगतृष्णा के झूठे पानी से कभी किसी की प्यास नहीं बुझती,",
            "जब पूर्व के परिपूर्ण पुण्य जागते हैं, तभी संत-रूपी सुख का महासागर मिलता है!",
        ],
        "en": [
            "Everything else stands bleak and hollow devoid of saintly company,",
            "Mirage water never once relieved real thirst, says Saami;",
            "Only when full merit wakes does the saint's ocean of joy appear!",
        ],
        "poetic_hi": (
            "साधु-संग बिन सामी, सारा जग सूना-खाली,\n"
            "मृगजल से कब प्यास बुझी, चाहे दौड़ो वनमाली;\n"
            "पूरन पुण्य जब जागे मन में—\n"
            "तभी साधु-सुख सागर मिले, मिटे तृष्णा की लाली!"
        ),
        "poetic_en": (
            "Strip out saintly fellowship and earth looks stark and dry,\n"
            "Desert mirages never wet a parched throat slipping by.\n"
            "Once ripened merit wakes inside—\n"
            "The saint's vast ocean rolls right in, says Saami, calm and wide."
        ),
        "explanation_hi": "रेगिस्तान का आभासी जल तृष्णा बढ़ाता है; सच्ची शीतलता केवल पुण्य जागने पर सत्संग के सागर से मिलती है।",
        "explanation_en": "Chasing shiny mirages deepens thirst; only saintly presence brings real ocean water to drink.",
    },
    {
        "uid": "saami_satsang_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 33,
        "pdf_page": 253,
        "variants_note": "fn.2 चीटीअ = किड़ी (ant); fn.3 कुंजर = हाथी (elephant); var 'करीं (गिया)'",
        "lines_dev": [
            "बिना साध संगति, सामी सुधरियो को न को,",
            "जाॻी कढु अंदर मूं, ॿी सभ ममता मति,",
            "पाई गिआत गुरूअ जी, करि अभेद भगति,",
            "त साखी ॾिसीं सति, चीटीअ अऊं कुंजर में।",
        ],
        "lines_roman": [
            "binā sādha saṁgati, sāmī sudhariyo ko na ko,",
            "jāg̱ī kaḍhu aṁdara mūṁ, ḇī sabha mamatā mati,",
            "pāī giāta gurūa jī, kari abheda bhagati,",
            "ta sākhī ɗisīṁ sati, cīṭīa aūṁ kuṁjara meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सच्ची साधु-संगति के बिना आज तक कोई नहीं सुधरा,",
            "जागकर अपने भीतर से बाक़ी सारी ममता और दुविधा निकाल फेंको,",
            "गुरु का ज्ञान पाकर भेद-रहित अद्वैत भक्ति करो—",
            "तब तुम्हें छोटी-सी चींटी और विशाल हाथी दोनों में वही एक सत्य साक्षी दिखेगा!",
        ],
        "en": [
            "Without saintly company, no one ever turned his life around, says Saami,",
            "Wake up and clear clinging and dualistic thinking out of the heart;",
            "Receiving the Guru's wisdom, practice undivided devotion—",
            "And behold the exact same true Witness inside both ant and elephant!",
        ],
        "poetic_hi": (
            "बिन साधु-संग सामी, आज तक कोई न सुधरा,\n"
            "जाग निकाल भीतर से, ममता का सब कचरा;\n"
            "गुरु-ग्यान पाकर कर, अभेद भक्ति एकतार—\n"
            "चींटी और हाथी दोनों में दिखे, एक सत्य साकार!"
        ),
        "poetic_en": (
            "Short of true fellowship, says Saami, none set their house straight,\n"
            "Wake up and clear possessive thought straight past the garden gate.\n"
            "With Guru-wisdom practice love past every fence or wall—\n"
            "Ant and giant elephant hold one same Witness through it all."
        ),
        "explanation_hi": "अभेद भक्ति की सबसे सरल कसौटी—क्या तुम्हें छोटी चींटी और बड़े हाथी में एक ही चेतना दिखाई देती है?",
        "explanation_en": "Non-dual love passes one plain test: seeing the exact same Witness peer out from ant and elephant alike.",
    },
    {
        "uid": "saami_satsang_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 34,
        "pdf_page": 254,
        "variants_note": "fn.1 बारी = घर; fn.2 निवासु = वासो; fn.3 चिदाकासु = बैठक; var 'अभियासु मूरख (को)', 'चेतन चिद (को)'",
        "lines_dev": [
            "कोह करीं अभियासु, तूं मूरख माया मोह जो?",
            "सामी सभेई किया, जंहिं रण में रोली नासु,",
            "मिली साध संगति सां, करि बारीअ मंझि निवासु,",
            "त चेतन चिदाकासु, ॾिसीं पांहिंजे घर में।",
        ],
        "lines_roman": [
            "koha karīṁ abhiyāsu, tūṁ mūrakha māyā moha jo?",
            "sāmī sabheī kiyā, jaṁhiṁ raṇa meṁ rolī nāsu,",
            "milī sādha saṁgati sāṁ, kari bārīa maṁjhi nivāsu,",
            "ta cetana cidākāsu, ɗisīṁ pāṁhiṁje ghara meṁ.",
        ],
        "hi": [
            "अरे मूर्ख मन! तू माया और मोह का अभ्यास भला क्यों करता रहता है?",
            "सामी कहते हैं, ऐसे सब लोग सूने बियाबान में भटककर नष्ट हो गए,",
            "साधु-संगति में जुड़कर अपने भीतर के घर में शांति से निवास कर,",
            "तब तुझे अपने ही घर के अंदर शुद्ध चैतन्य आकाश चमकता दिखाई देगा!",
        ],
        "en": [
            "Why keep rehearsing Maya and clinging, O foolish mind?",
            "All who did so wandered to ruin across a bare wilderness, says Saami;",
            "Meet good saints and settle quietly inside your own home—",
            "And see the luminous sky of Consciousness shining right indoors!",
        ],
        "poetic_hi": (
            "क्यों करता है अभ्यास मूरख, माया और मोह का?\n"
            "सामी! सब भटक मिट गए, रन में खोय सुध का;\n"
            "साधु-संग मिल भीतर के घर में कर ले वास—\n"
            "निज-आँगन में दिखे तुझे, शुद्ध चेतन चिदाकाश!"
        ),
        "poetic_en": (
            "Why drill yourself each morning on chasing wealth and dust?\n"
            "Everyone who tried got lost where desert thorns turn crust.\n"
            "Join good saints and settle gently underneath your roof—\n"
            "Consciousness shines wide as sky indoors, plain living proof."
        ),
        "explanation_hi": "हम जिस चीज़ का अभ्यास करते हैं वही आदत बनती है; मोह की जगह सत्संग चुनो तो घर में ही चिदाकाश खिल उठता है।",
        "explanation_en": "Whatever you rehearse grows fluent—swap rehearsing craving for stillness and watch sky open inside your house.",
    },
    {
        "uid": "saami_satsang_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 34,
        "pdf_page": 254,
        "variants_note": "fn.4 सरब = समोरो (all, entire)",
        "lines_dev": [
            "मूरख कोह मरीं, तूं अविद्या जी अहंकार में?",
            "मिली साध संगति सां, सरब तियाॻु करीं,",
            "सामी अजरु जरीं, त सनमुखु ॾिसीं सुपिरिनि।",
        ],
        "lines_roman": [
            "mūrakha koha marīṁ, tūṁ avidyā jī ahaṁkāra meṁ?",
            "milī sādha saṁgati sāṁ, saraba tiyāg̱u karīṁ,",
            "sāmī ajaru jarīṁ, ta sanamukhu ɗisīṁ supirini.",
        ],
        "hi": [
            "अरे मूर्ख! तू अविद्या के अहंकार में पड़कर व्यर्थ क्यों मरता है?",
            "साधु-संगति में जुड़कर भीतर के समूचे मोह का त्याग कर दे,",
            "सामी कहते हैं, अविनाशी भाव धारण कर ले तो सामने ही प्रियतम के दर्शन करेगा!",
        ],
        "en": [
            "Why die piecemeal inside ignorance's stubborn pride, O fool?",
            "Join the saints' company and release every last piece of clinging;",
            "Abiding agelessly in stillness, says Saami, you will see the Beloved face to face!",
        ],
        "poetic_hi": (
            "मूरख क्यों मरता रहे, अविद्या के अहंकार?\n"
            "साधु-संग मिल त्याग दे, सब जंजाल-विकार;\n"
            "अजर-भाव में टिक जा सामी—\n"
            "सीधा सन्मुख पाएगा, प्रीतम का दीदार!"
        ),
        "poetic_en": (
            "Why waste your breath dying slow inside proud ignorance?\n"
            "Step beside good saints and drop every false defense.\n"
            "Settle ageless and unshaken—\n"
            "Face to face, says Saami, shines the Beloved right at hand."
        ),
        "explanation_hi": "अहंकार हमें पल-पल मारता है; सत्संग में सब छोड़ते ही प्रियतम ठीक सामने प्रकट दिखते हैं।",
        "explanation_en": "Ego drains you inch by inch; drop all baggage beside true saints and meet the Beloved head-on.",
    },
    {
        "uid": "saami_satsang_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Satsang Mahima (Alif)",
        "book_page": 34,
        "pdf_page": 254,
        "variants_note": "clean high-res scan on san_0570.pdf p.254",
        "lines_dev": [
            "मूरख कोह पचीं, तूं अविद्या जी अहंकार में?",
            "मिली साध संगति सां, रंग में चोन वचीं,",
            "अहड़ो दाउ अची, मोटी पुणदअ कीनकी।",
        ],
        "lines_roman": [
            "mūrakha koha pacīṁ, tūṁ avidyā jī ahaṁkāra meṁ?",
            "milī sādha saṁgati sāṁ, raṁga meṁ cona vacīṁ,",
            "ahaṛo dāu acī, moṭī puṇadaa kīnakī.",
        ],
        "hi": [
            "अरे मूर्ख! तू अविद्या के अहंकार की आग में क्यों भुनता-जलता है?",
            "साधु-संगति में मिलकर प्रेम के रंग में भला क्यों नहीं रँग जाता?",
            "ऐसा सुनहरा दाँव और अवसर फिर लौटकर मिलने वाला नहीं है!",
        ],
        "en": [
            "O fool, why keep roasting yourself inside ignorance's ego-fire?",
            "Meet the saints' company—why refuse to step into their bright dye?",
            "Such a rare golden chance will never circle back your way!",
        ],
        "poetic_hi": (
            "मूरख क्यों भुनता रहे, अविद्या की इस आग?\n"
            "साधु-संग मिल रंग में, क्यों न रँगावे भाग?\n"
            "ऐसा सुनहरा दाँव फिर—\n"
            "सामी लौट न आवेगा, समय रहते अब जाग!"
        ),
        "poetic_en": (
            "Why roast yourself slowly over pride's dry fire, fool?\n"
            "Step beside the saints and dip inside their glowing pool.\n"
            "Chances rich as this one—\n"
            "Never roll back round again once today slips cool."
        ),
        "explanation_hi": "मनुष्य जन्म और सत्संग का संयोग एक दुर्लभ अवसर है—इसे अहंकार की आग में झोंकने के बजाय रंग में रँग जाना चाहिए।",
        "explanation_en": "Don't roast in ego when the dye-vat sits right beside you—opportunities like today don't offer reruns.",
    },
]
