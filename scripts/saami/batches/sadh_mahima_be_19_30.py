#!/usr/bin/env python3
"""Batch 5.6e: Sadh Mahima (Be) #19-30 (san_0570.pdf pp.239-242, book pp.19-22).

Completes Chapter 10 'sadh_mahima' (65/65 verified slokas)! Includes wool-garment
Advaita (#25), saintly soldier (#24), 'madwoman' crossing greed (#27), and the
boundless garden of eternal Phag/Holi (#30). Visually proofed straight from scans.
"""
from __future__ import annotations

CHAPTER_ID = "sadh_mahima"
CHAPTER_UID = "saami_ang_10_sadh_mahima"

CHAPTER_META_OVERRIDE: dict = {
    "title": "साध महिमा (अलिफ़/बे) — Glory of the True Saint",
    "theme": "संत की पारस-कृपा, हरिजन का हाट, कबीर-रविदास-धन्ना की साखी और बेहद बाग़ (भाग 1, 65/65 सम्पूर्ण)",
    "theme_en": "Grace of the Saint, Honest Trade, Kabir-Ravidas-Dhanna Witness & Boundless Garden (Part 1, 65/65)",
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 1–22 (PDF pp. 221–242): Alif #1–35 & Be #1–30 (65/65 complete)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (साध महिमा अलिफ़/बे, 65/65 श्लोक सम्पूर्ण)\n"
        "1. **निस्वार्थ पारस, सुनार और कलईगर (अलिफ़ 1–35, बे 1–6)**: संत किसी स्वार्थ के बिना तराज़ू-बाट सम रखकर 'सार-सौदा' बाँटते हैं और मन का ज़ंग उतारकर बिना चाबी दिल के ताले खोल देते हैं।\n"
        "2. **हीर-रांझा और भक्ति त्रयी (बे 8, 12)**: #8 में हर रोम में रांझा देखने का सूफ़ी बिंब है और #12 में स्वयं संत सामी कबीर, रविदास व धन्ना का नाम लेकर साधु-शरण की सच्ची साखी देते हैं।\n"
        "3. **ऊनी वस्त्र का अद्वैत व बेहद बाग़ (बे 25, 30)**: #25 में कंबल-लोई-वस्त्र सबको एक ही ऊन जानने का अद्वैत है और #30 में भक्ति, योग व वैराग्य के सभी रंगों वाले 'बेहद बाग़' में नित्य फाग खेलने का आह्वान है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_be_019",
        "sloka_num": 54,
        "orig_sloka_num": 19,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 19,
        "pdf_page": 239,
        "variants_note": "fn.1 निगहदारी = नितांत, कनिताइंतो (utterly watchful/humble)",
        "lines_dev": [
            "साधू जनु सचारु, पासी थी न बीअ कों,",
            "समुझियो जंहिं सामी चए, सुपनी जो संसारु,",
            "रखे न रतीअ जेतिरो, अंदर में अहंकारु,",
            "जिअं बेहद भारु, वरती विध निगहदारी।",
        ],
        "lines_roman": [
            "sādhū janu sacāru, pāsī thī na bīa koṁ,",
            "samujhiyo jaṁhiṁ sāmī cae, supanī jo saṁsāru,",
            "rakhe na ratīa jetiro, aṁdara meṁ ahaṁkāru,",
            "jiaṁ behada bhāru, varatī vidha nigahadārī.",
        ],
        "hi": [
            "सच्चा साधु कभी किसी अन्य से अलग-थलग या पराया नहीं होता,",
            "सामी कहते हैं, जिसने पूरे संसार को सपने जैसा समझ लिया,",
            "वह अपने भीतर रत्ती भर भी अहंकार नहीं रखता,",
            "और मानो असीम ज़िम्मेदारी थामे अत्यंत सतर्क और विनम्र व्यवहार करता है!",
        ],
        "en": [
            "A truthful saint never holds himself aloof from another soul,",
            "Having understood the entire world to be a fleeting dream, says Saami;",
            "Not keeping even a grain of ego indoors—",
            "He moves with watchful humility, carrying boundless quiet poise!",
        ],
        "poetic_hi": (
            "सच्चा साधु किसी दूसरे से अलग कभी न होय,\n"
            "जिसने सपने-सा संसार समझ, छोड़ा सब मोह;\n"
            "रत्ती भर अहंकार न रखे भीतर सामी यार—\n"
            "गहरी सजगता से निभावे, बेहद का सब भार!"
        ),
        "poetic_en": (
            "An honest saint never sets himself apart from other souls,\n"
            "Knowing the shifting world spins like a dream as time unfolds.\n"
            "Zero trace of ego left inside his chest—\n"
            "Alert and humble, says Saami, he bears the endless test."
        ),
        "explanation_hi": "संसार को स्वप्न मानने वाला साधु उदासीन नहीं होता, बल्कि अहं-मुक्त होकर और अधिक सजग व्यवहार करता है।",
        "explanation_en": "Seeing life as a dream creates gentleness, not arrogance—zero ego paired with calm watchfulness.",
    },
    {
        "uid": "saami_sadh_be_020",
        "sloka_num": 55,
        "orig_sloka_num": 20,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 19,
        "pdf_page": 239,
        "variants_note": "fn.2 सुचकु = पारखू (discerning tester); fn.3 पकु = तरफ़ु (side/bias)",
        "lines_dev": [
            "साधू जनु सुचकु, कोड़िनि में को हिकड़ो,",
            "मिटियो जंहिंजे मन मूं, सामी परचनु पकु,",
            "ख़ाली ॾिसे कोन को, करता बाझों कखु,",
            "थी पूरनु पारखु, वरती विध विचार सां।",
        ],
        "lines_roman": [
            "sādhū janu sucaku, koṛini meṁ ko hikaṛo,",
            "miṭiyo jaṁhiṁje mana mūṁ, sāmī paracanu paku,",
            "khālī ɗise kona ko, karatā bājhoṁ kakhu,",
            "thī pūranu pārakhu, varatī vidha vicāra sāṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक विरला साधु ही सच्चा पारखी होता है,",
            "सामी कहते हैं, जिसके मन से पक्षपात और तरफ़दारी मिट गई है,",
            "उसे कर्ता-प्रभु के बिना एक तिनका भी ख़ाली दिखाई नहीं देता,",
            "ऐसा पूर्ण पारखी सदा शुद्ध विवेक और विचार के साथ व्यवहार करता है!",
        ],
        "en": [
            "One rare saint in tens of millions proves a true appraiser,",
            "From whose mind every leaning and bias has vanished, says Saami;",
            "Not a single blade of straw looks empty of the Creator to him—",
            "Acting as a complete judge, he walks in crystal clarity!",
        ],
        "poetic_hi": (
            "कोड़िन में कोई एक साधु, असली पारखी होय,\n"
            "मन से जिसके पक्षपात सब, गए जड़ से खोय;\n"
            "बिना रचनहार न दिखे सामी, तिनका एक भी सूना—\n"
            "पूरन पारखी विचार से, रहे न कोई दूना!"
        ),
        "poetic_en": (
            "One rare saint among ten million knows true weight and grain,\n"
            "Every partisan slant long scrubbed cleanly from the brain.\n"
            "Not one single stray of straw looks bare of God to him—\n"
            "Walking straight in clear reflection, says Saami, never dim."
        ),
        "explanation_hi": "सच्चा पारखी वह है जिसे किसी एक तिनके में भी ईश्वर की अनुपस्थिति नहीं दिखती—पक्षपात स्वयं गिर जाता है।",
        "explanation_en": "When not even a speck of straw feels empty of God, taking biased sides becomes impossible.",
    },
    {
        "uid": "saami_sadh_be_021",
        "sloka_num": 56,
        "orig_sloka_num": 21,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 19,
        "pdf_page": 239,
        "variants_note": "clean high-res scan on san_0570.pdf p.239",
        "lines_dev": [
            "साधू जनु सचो, करे उपदेशु अनीत,",
            "सामी चए सीखे, उलटी घरि अचो,",
            "कॾी न थी कीनकी, कलिपित मंझि कचो,",
            "रहे रंगु रचो, सुतह सुध सरूप जी।",
        ],
        "lines_roman": [
            "sādhū janu saco, kare upadeśu anīta,",
            "sāmī cae sīkhe, ulaṭī ghari aco,",
            "kaɗī na thī kīnakī, kalipita maṁjhi kaco,",
            "rahe raṁgu raco, sutaha sudha sarūpa jī.",
        ],
        "hi": [
            "सच्चा साधु उस अखंड और असीम सत्य का उपदेश देता है,",
            "सामी कहते हैं, वह सीख देता है कि बाहर भटकना छोड़कर उलटकर घर लौट आओ!",
            "कल्पना के कच्चे खेल में वह कभी कच्चा या भ्रमित नहीं पड़ता,",
            "बल्कि अपने ही स्वरूप की शुद्ध स्मृति के रंग में सहज रँगा रहता है!",
        ],
        "en": [
            "A truthful saint delivers the teaching of the Undivided,",
            "Calling out, says Saami: turn around and come straight home!",
            "Never once caught unripe inside imagined schemes—",
            "He stays dyed effortlessly in clear memory of pure Being!",
        ],
        "poetic_hi": (
            "सच्चा साधु दे उपदेश, अखंड की सीधी बात,\n"
            "सामी सीखे—उलट घर आ, छोड़ भटकन-रात;\n"
            "कल्पना के खेल में कच्चा कभी न होय—\n"
            "सहज सरूप की सुधि में, रंग रचा रहे सोय!"
        ),
        "poetic_en": (
            "An honest saint teaches one thing, seamless, straight, and true:\n"
            "Turn back home, says Saami—quit the chase that wears out you!\n"
            "Never raw or gullible in daydream's dizzy trade—\n"
            "Bright inside true Being's dye, never to fade."
        ),
        "explanation_hi": "संत की पूरी शिक्षा एक वाक्य में सिमट जाती है—'उलटी घरि अचो', यानी बाहर की दौड़ मोड़कर भीतर लौट आओ।",
        "explanation_en": "Every sermon boils down to one line: spin around and walk straight back inside your own house.",
    },
    {
        "uid": "saami_sadh_be_022",
        "sloka_num": 57,
        "orig_sloka_num": 22,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 20,
        "pdf_page": 240,
        "variants_note": "clean high-res scan on san_0570.pdf p.240",
        "lines_dev": [
            "साधू जनु सुजाणु, मिलियो पूरन पुंन ते,",
            "तंहिं लखायो रमज़ सां, चितो चेतन पाणु,",
            "ख़ाली जंहिंकां नांहि को, करण वेद वकाणु,",
            "अंदर मूं ईमानु, छॾी ॾिसे को सूरमो।",
        ],
        "lines_roman": [
            "sādhū janu sujāṇu, miliyo pūrana puṁna te,",
            "taṁhiṁ lakhāyo ramaza sāṁ, cito cetana pāṇu,",
            "khālī jaṁhiṁkāṁ nāṁhi ko, karaṇa veda vakāṇu,",
            "aṁdara mūṁ īmānu, chaɗī ɗise ko sūramo.",
        ],
        "hi": [
            "पूर्ण पुण्य के फल से एक सुजान-ज्ञानी साधु मिल गया,",
            "उसने गूढ़ इशारे से मुझे उस शुद्ध चैतन्य आत्म-स्वरूप का दर्शन करा दिया,",
            "जिससे कुछ भी खाली नहीं है—वेद भी उसी का गुणगान करते रहते हैं,",
            "कोई शूरवीर ही भीतर के पुराने अंधे मत को छोड़कर उसे प्रत्यक्ष देख पाता है!",
        ],
        "en": [
            "Out of full merit arrived a deeply wise, knowing saint,",
            "Showing with one subtle wink the pure, awakened Self;",
            "From which nothing stands empty—as the Vedas ever proclaim—",
            "Only a hero drops stiff inner belief to behold it directly!",
        ],
        "poetic_hi": (
            "पूरे पुण्य से मिल गया, साधु एक सुजान,\n"
            "गूढ़ इशारे लखा दिया, चैतन्य निज-पहचान;\n"
            "जिससे कुछ खाली नहीं, वेद करें बखान—\n"
            "कोई शूरमा ही देख पाए, छोड़ मन का अभिमान!"
        ),
        "poetic_en": (
            "Full merit brought a wise saint standing quietly in view,\n"
            "Winking once to point straight at the conscious Self in you.\n"
            "Nothing stands outside its light, as Vedas sing aloud—\n"
            "Only the brave drop old beliefs to look past every cloud."
        ),
        "explanation_hi": "जब तक भीतर पुरानी धारणाओं का किला बंद है, वेद की गवाही भी अधूरी रहती है; शूरवीर ही उसे उतारकर देखता है।",
        "explanation_en": "Scriptures stay second-hand until you gather enough nerve to set down stiff inner convictions and look.",
    },
    {
        "uid": "saami_sadh_be_023",
        "sloka_num": 58,
        "orig_sloka_num": 23,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 20,
        "pdf_page": 240,
        "variants_note": "clean high-res scan on san_0570.pdf p.240",
        "lines_dev": [
            "साधू जनु सुजाणु, करे कान कलपना,",
            "ॾिठो जंहिं अखिनि सां, चढ़ियो चेतन पाणु,",
            "आहे जंहिंजे आसरे, सामी समाधि अथाणु,",
            "मिटी सभु अनुमानु, माणे मौज मुकित जी।",
        ],
        "lines_roman": [
            "sādhū janu sujāṇu, kare kāna kalapanā,",
            "ɗiṭho jaṁhiṁ akhini sāṁ, caṛhiyo cetana pāṇu,",
            "āhe jaṁhiṁje āsare, sāmī samādhi athāṇu,",
            "miṭī sabhu anumānu, māṇe moja mukita jī.",
        ],
        "hi": [
            "सुजान साधु व्यर्थ की कल्पना और अटकल कभी नहीं करता,",
            "उसने तो अपनी आँखों से उस जाग्रत चैतन्य को उभरता हुआ प्रत्यक्ष देख लिया है,",
            "सामी कहते हैं, उसी के आश्रय में वह अटल समाधि में लीन रहता है,",
            "और सारे अनुमान मिटाकर वह मुक्ति की आनंद-तरंग भोगता है!",
        ],
        "en": [
            "A wise saint spins zero idle speculation,",
            "Having beheld with his own eyes the risen conscious Self;",
            "Resting on that sure support in fathomless stillness, says Saami—",
            "Every guess dissolved, he rides the waves of pure freedom!",
        ],
        "poetic_hi": (
            "सुजान साधु मन में कोई, कल्पना करे न यार,\n"
            "अपनी आँखों देख चुका, चैतन्य का उजियार;\n"
            "उसी सहारे अथाह समाधि, सामी टिका रहे—\n"
            "सारे अनुमान मिट गए, मुक्ति की मौज बहे!"
        ),
        "poetic_en": (
            "A knowing saint invents no castles out of maybe-dust,\n"
            "His eyes have seen pure Consciousness rising bright and just.\n"
            "Anchored deep in steady peace, says Saami, calm and free—\n"
            "Guesswork gone, he floats upon liberation's open sea."
        ),
        "explanation_hi": "अनुमान की ज़रूरत तब तक है जब तक देखा न हो; प्रत्यक्ष दर्शन के बाद समाधि और मुक्ति एक ही लहर बन जाती हैं।",
        "explanation_en": "Guessing lasts only until direct sight arrives; afterward, stillness and freedom merge into one wave.",
    },
    {
        "uid": "saami_sadh_be_024",
        "sloka_num": 59,
        "orig_sloka_num": 24,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 20,
        "pdf_page": 240,
        "variants_note": "fn.1 बदी = बे ॾंगा, ॾीक वीक वारा (crooked/evil foes)",
        "lines_dev": [
            "साधू जन सिपाही, मारी मन मवास खे,",
            "जोधा पंजेई ज़ोर सां, करी बदी जा घाही,",
            "सामी चलाई सरब ग़ति, अदुलु इलाही,",
            "दह दिसि दुहाई, फेरी फुरनी फौज बिन।",
        ],
        "lines_roman": [
            "sādhū jana sipāhī, mārī mana mavāsa khe,",
            "jodhā paṁjeī zora sāṁ, karī badī jā ghāhī,",
            "sāmī calāī saraba ġati, adulu ilāhī,",
            "daha disi duhāī, pherī phuranī phauja bina.",
        ],
        "hi": [
            "सच्चे साधु ऐसे वीर सिपाही हैं जिन्होंने विद्रोही मन के गढ़ को जीत लिया!",
            "ये योद्धा पूरे वेग से काम-क्रोध आदि पाँचों दुष्ट विकारों को काट गिराते हैं,",
            "सामी कहते हैं, वे हर स्थिति में ईश्वर के समदर्शी न्याय का शासन चलाते हैं,",
            "और बिना किसी चंचल विचारों की फ़ौज के ही दसों दिशाओं में अपनी दुहाई फेर देते हैं!",
        ],
        "en": [
            "Saints are bold soldiers who conquered the rebel citadel of the mind!",
            "Mighty warriors cutting down all five unruly vices with sheer resolve;",
            "Ruling every state with divine impartial justice, says Saami—",
            "They proclaim peace across all ten directions without any army of thoughts!",
        ],
        "poetic_hi": (
            "साधु ऐसे वीर सिपाही, जीतें मन का गढ़-मवास,\n"
            "पाँचों दुष्ट विकार काटें, ज़ोर-ताक़त से कर नाश;\n"
            "हर हाल चलाएँ सामी, ईश्वरीय समता-इंसाफ़—\n"
            "बिन फ़ौज-ख़याल दसों दिशा, करें दुहाई साफ़!"
        ),
        "poetic_en": (
            "Saints are soldiers storming down the mind's rebellious fort,\n"
            "Cutting all five crooked foes before they can retort.\n"
            "Dealing God's fair justice evenly across the floor—\n"
            "Without one troop of thoughts, says Saami, peace rings shore to shore."
        ),
        "explanation_hi": "सबसे बड़ी विजय बाहरी युद्ध नहीं, बल्कि मन के पाँचों विकारों को जीतकर शांत विचारों में जीना है।",
        "explanation_en": "True conquest requires zero spears outside: tame the five inner rebels and peace governs ten directions.",
    },
    {
        "uid": "saami_sadh_be_025",
        "sloka_num": 60,
        "orig_sloka_num": 25,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 21,
        "pdf_page": 241,
        "variants_note": "wool-garment Advaita metaphor: katho (blanket), loī (shawl), raw wool (una)!",
        "lines_dev": [
            "साधू जनु सूरो, सदा रसे संग्राम में,",
            "मारी काठी मन खे, अनीत अजूरो,",
            "सामी ॾिसे सभ में, परमेसरु पूरो,",
            "कथो, लोई, पूरो, जाणे असली उन जो।",
        ],
        "lines_roman": [
            "sādhū janu sūro, sadā rase saṁgrāma meṁ,",
            "mārī kāṭhī mana khe, anīta ajūro,",
            "sāmī ɗise sabha meṁ, paramesaru pūro,",
            "katho, loī, pūro, jāṇe asalī una jo.",
        ],
        "hi": [
            "सच्चा साधु वह शूरवीर है जो सदा भीतर के संग्राम में विजय पाता है,",
            "कठोर मन की गाँठ जीतकर वह अखंड आनंद की मज़दूरी अर्जित करता है,",
            "सामी कहते हैं, वह सबके भीतर पूर्ण परमेश्वर को प्रत्यक्ष देखता है—",
            "जैसे कोई कंबल, लोई और हर वस्त्र को असल में एक ही ऊन का बना जान लेता है!",
        ],
        "en": [
            "A saint is a warrior forever victorious on the inner battlefield,",
            "Conquering the knotted mind to earn boundless, endless pay;",
            "Seeing the Complete Lord inside every creature, says Saami—",
            "He knows blanket, shawl, and cloth are all one genuine wool!",
        ],
        "poetic_hi": (
            "साधु वही शूरवीर है, जीते अंतर-संग्राम,\n"
            "कठोर मन को साध पावे, अखंड का इनाम;\n"
            "सब में देखे परमेसर पूरन, सामी करे बखान—\n"
            "कंबल, लोई, वस्त्र सबको, एक ही ऊन पहिचान!"
        ),
        "poetic_en": (
            "A saint stands like a hero winning quiet inward fights,\n"
            "Subduing knotted ego to collect unbounded lights.\n"
            "Beholding God complete inside each being large and small—\n"
            "Blanket, shawl, and cloak, says Saami, are simply wool through all!"
        ),
        "explanation_hi": "कितना सहज अद्वैत—कंबल, लोई और शॉल के नाम अलग हैं, पर धागा एक ही ऊन है; वैसे ही हर जीव में एक ईश्वर है।",
        "explanation_en": "Blanket, shawl, and coat carry separate price tags—yet pull one thread and it is all the very same wool.",
    },
    {
        "uid": "saami_sadh_be_026",
        "sloka_num": 61,
        "orig_sloka_num": 26,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 21,
        "pdf_page": 241,
        "variants_note": "clean high-res scan on san_0570.pdf p.241",
        "lines_dev": [
            "राति ॾींह जो फेरु, ॾिसणु अञोन बुझ में,",
            "समुझे को सामी चए, साधू जनु सुमेरु,",
            "परुची लधो जंहिं पद जो, परचिंता जो पेरु,",
            "थी निरैसु निरोरु, करे अदालत अनीत।",
        ],
        "lines_roman": [
            "rāti ɗīṁha jo pheru, ɗisaṇu añona bujha meṁ,",
            "samujhe ko sāmī cae, sādhū janu sumeru,",
            "parucī ladho jaṁhiṁ pada jo, paraciṁtā jo peru,",
            "thī niraisu niroru, kare adālata anīta.",
        ],
        "hi": [
            "रात और दिन के इस आने-जाने के चक्र को समझ-बूझकर देखने वाला,",
            "सामी कहते हैं, कोई सुमेरु जैसा अडिग साधु ही इस मर्म को समझ पाता है,",
            "संतुष्ट होकर जिसने उस निश्चिंत परम पद की पदचाप पहचान ली है,",
            "वह निर्द्वंद्व और निर्भय होकर अखंड सत्य के दरबार में न्याय करता है!",
        ],
        "en": [
            "Watching the turning wheel of night and day with clear awareness,",
            "Only a saint steady as Mount Meru grasps the secret, says Saami;",
            "Content, having spotted the footprints of the carefree state—",
            "Free of fear or craving, he holds court in the Undivided!",
        ],
        "poetic_hi": (
            "रात-दिन के फेर को जो, गहरी बूझ से देखे,\n"
            "सुमेरु-सा अडिग साधु ही, सामी असली मर्म लेखे;\n"
            "निश्चिंत पद के पग-चिह्न पा, रहे तृप्त-निर्भय—\n"
            "अखंड अदालत में सदा, करे सत्य का न्याय!"
        ),
        "poetic_en": (
            "Watching day and night trade places with awake, clear gaze,\n"
            "Only a saint firm as Meru reads the shifting maze.\n"
            "Tracing footprints straight toward the carefree resting place—\n"
            "Fearless and desireless, says Saami, he rules in undivided grace."
        ),
        "explanation_hi": "दिन-रात की धूप-छाँव के बीच जो सुमेरु की तरह अटल रहे, वही सच्चे न्याय और शांति की गद्दी पर बैठता है।",
        "explanation_en": "Steady as a mountain while day and night spin past, the saint judges calmly from undivided poise.",
    },
    {
        "uid": "saami_sadh_be_027",
        "sloka_num": 62,
        "orig_sloka_num": 27,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 21,
        "pdf_page": 241,
        "variants_note": "clean high-res scan on san_0570.pdf p.241",
        "lines_dev": [
            "तंहिंखे चवनि चरी, चरिया जीअ जहान जा,",
            "जा लंघी चढ़ी लख ते, तमअ तार तरी,",
            "पीअ ॾिनाईं पधरो, पती दरस दरी,",
            "सामी अजरु जरी, मुशकी कुशकी कीनकी।",
        ],
        "lines_roman": [
            "taṁhiṁkhe cavani carī, cariyā jīa jahāna jā,",
            "jā laṁghī caṛhī lakha te, tamaa tāra tarī,",
            "pīa ɗināīṁ padharo, patī darasa darī,",
            "sāmī ajaru jarī, muśakī kuśakī kīnakī.",
        ],
        "hi": [
            "इस संसार के पागल जीव उस जागी हुई आत्मा को ही 'पगली' कहकर पुकारते हैं!",
            "जो लोभ के गहरे बहाव को पार करके सीधे परम लक्ष्य पर चढ़ गई,",
            "प्रियतम ने स्वयं उसे साफ़-खुलकर दर्शन की खिड़की (दरी) थमा दी,",
            "सामी कहते हैं, अब वह अजर-अमर हो चुकी है—न कोई तंगी बची न कोई शुष्कता!",
        ],
        "en": [
            "This world's truly crazy crowd calls that awakened soul 'mad'!",
            "Having swum greed's deep torrent to climb onto the single Goal;",
            "The Beloved swung open a plain window straight to His sight—",
            "Ageless and bright, says Saami, free of every strain or dryness!",
        ],
        "poetic_hi": (
            "संसार के पगले उसी को, पगली कहकर हँसें,\n"
            "जो लोभ-दरिया तैरकर, सीधे लख पे जा बसें;\n"
            "प्रीतम ने साफ़ खोल दी, अपने दरस की दरी—\n"
            "सामी! अजर हुई वह, न दुख-रूखापन कहीं धरी!"
        ),
        "poetic_en": (
            "The world's frantic sleepers laugh and call her mad,\n"
            "Who swam greed's fierce flood to reach the summit glad.\n"
            "The Beloved swung His window wide for open sight—\n"
            "Ageless, says Saami, past every strain and blight."
        ),
        "explanation_hi": "जब दुनिया की दौड़ से कोई बाहर निकल आए, तो अक्सर उसे पागल कहा जाता है—मगर दर्शन की खिड़की उसी के लिए खुलती है।",
        "explanation_en": "Sleepers always tease the one who wakes up early—yet only her window opens straight onto the Beloved.",
    },
    {
        "uid": "saami_sadh_be_028",
        "sloka_num": 63,
        "orig_sloka_num": 28,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 22,
        "pdf_page": 242,
        "variants_note": "clean high-res scan on san_0570.pdf p.242",
        "lines_dev": [
            "सदा पाकु बुज़ुर्ग, वरती वेद विचार सां,",
            "दया धारी दिल में, सभ जो मेटे ॾुखु,",
            "पीअे पियारी प्रेम रसु, माणे समता सुखु,",
            "सदाईं सनमुखु, सामी रहे सरूप जी।",
        ],
        "lines_roman": [
            "sadā pāku buzurg, varatī veda vicāra sāṁ,",
            "dayā dhārī dila meṁ, sabha jo meṭe ɗukhu,",
            "pīae piyārī prema rasu, māṇe samatā sukhu,",
            "sadāīṁ sanamukhu, sāmī rahe sarūpa jī.",
        ],
        "hi": [
            "सदा पवित्र और श्रेष्ठ संत ज्ञान-विचार के अनुसार जीवन जीते हैं,",
            "दिल में करुणा रखकर वे सबके दुख और ताप को मिटाते रहते हैं,",
            "स्वयं भी प्रेम-रस पीकर सबको पिलाते और समता का सुख भोगते हैं,",
            "सामी कहते हैं, और वे सदा परम स्वरूप के सन्मुख ही निवास करते हैं!",
        ],
        "en": [
            "Forever pure and dignified, the wise elder lives by clear inquiry,",
            "Holding compassion in the heart to lift everyone's grief;",
            "Sipping and sharing love's sweet juice in equanimity's calm joy—",
            "He abides always face to face with pure Being, says Saami!",
        ],
        "poetic_hi": (
            "पावन-श्रेष्ठ संत सदा, वेद-विचार से जीएं,\n"
            "दया रखकर दिल में, सबका दुख हर लीएं;\n"
            "पीएं-पिलाएं प्रेम-रस, भोगें समता-सुख यार—\n"
            "सामी! सदा सन्मुख रहें, निज-सरूप दरबार!"
        ),
        "poetic_en": (
            "Pure and grounded, wise elders move by lucid thought,\n"
            "Mercy warming every heart to ease the ache life brought.\n"
            "Sipping love and sharing cups in even-tempered grace—\n"
            "Forever, says Saami, they stand before Being face to face."
        ),
        "explanation_hi": "ज्ञान, करुणा, प्रेम-रस और समता—ये चारों गुण जब एक साथ खिलें, वही सच्चा संत जीवन है।",
        "explanation_en": "Clear wisdom, mercy, shared love, and equanimity blend together to form one spotless life.",
    },
    {
        "uid": "saami_sadh_be_029",
        "sloka_num": 64,
        "orig_sloka_num": 29,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 22,
        "pdf_page": 242,
        "variants_note": "clean high-res scan on san_0570.pdf p.242",
        "lines_dev": [
            "दोस जो दुठारो, सुच कसद जी विच में,",
            "सामी पुहचे को साधू जनु, भाॻवानु पारो,",
            "मिटियो जंहिंजे मन मूं, अविद्या अंधारो,",
            "लखी लख वारो, माणे मौज मुकित जी।",
        ],
        "lines_roman": [
            "dosa jo duṭhāro, suca kasada jī vica meṁ,",
            "sāmī puhace ko sādhū janu, bhāg̱avānu pāro,",
            "miṭiyo jaṁhiṁje mana mūṁ, avidyā aṁdhāro,",
            "lakhī lakha vāro, māṇe moja mukita jī.",
        ],
        "hi": [
            "सच्चे और शुद्ध संकल्प के बीच उस मित्र-प्रभु का दुलारा संदेशवाहक,",
            "सामी कहते हैं, कोई भाग्यवान साधु ही उस परम पार तक पहुँच पाता है,",
            "जिसके मन से अविद्या का सारा घना अंधकार मिट चुका हो,",
            "और लक्ष्य के स्वामी को पहचानकर वह मुक्ति की मौज भोगता है!",
        ],
        "en": [
            "Beloved companion of the Friend upon the straight, pure aim,",
            "Only a blessed saint arrives safely across to the far shore, says Saami;",
            "Ignorance's thick darkness wholly vanished from his mind—",
            "Knowing the Lord of the Goal, he savors freedom's open wave!",
        ],
        "poetic_hi": (
            "मित्र का दुलारा वही, शुद्ध लगन के बीच,\n"
            "पहुँचे कोई भाग्यवान साधु, पार सभी दुख खींच;\n"
            "मन से मिटे अविद्या-अंधेरा, सामी होय उजियार—\n"
            "लखवाले को पहचानकर, मौज-मुक्ति रसधार!"
        ),
        "poetic_en": (
            "Cherished friend of the Beloved along the earnest trail,\n"
            "Only a blessed saint docks safe past every blinding gale.\n"
            "Ignorance's midnight gone, clear noon inside the soul—\n"
            "Riding freedom's joyful wave, says Saami, in the Goal."
        ),
        "explanation_hi": "सच्चा संकल्प ही अविद्या का अंधेरा चीरकर साधक को उस पार मुक्ति की मौज तक पहुँचाता है।",
        "explanation_en": "Honest aspiration splits open the dark of ignorance until freedom's wave carries you home.",
    },
    {
        "uid": "saami_sadh_be_030",
        "sloka_num": 65,
        "orig_sloka_num": 30,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 22,
        "pdf_page": 242,
        "variants_note": "closes Sadh Mahima chapter (65/65); boundless garden of devotion, yoga & renunciation!",
        "lines_dev": [
            "खुलियो बेहद बाग़ु, अनीत जी आकास में,",
            "सामी गुल सभ रंग जा, भगति, जोगु, वैरागु,",
            "सैल करे साखी थी, को साधू जनु सुजाॻु,",
            "फुरनी बिना फ़ागु, पल पल खेले पाक सां।",
        ],
        "lines_roman": [
            "khuliyo behada bāġu, anīta jī ākāśa meṁ,",
            "sāmī gula sabha raṁga jā, bhagati, jogu, vairāgu,",
            "saila kare sākhī thī, ko sādhū janu sujāg̱u,",
            "phuranī binā fāgu, pala pala khele pāka sāṁ.",
        ],
        "hi": [
            "अखंड चेतना के आकाश में एक असीम उद्यान (बेहद बाग़) खिल उठा है!",
            "सामी कहते हैं, वहाँ भक्ति, योग और वैराग्य—हर रंग के फूल खिले हैं,",
            "कोई जागा हुआ साधु ही साक्षी भाव से उसमें आनंद-विहार करता है,",
            "और चंचल विचारों के बिना हर पल उस पवित्र प्रभु संग फाग-होली खेलता है!",
        ],
        "en": [
            "A boundless garden has opened across the sky of the Undivided!",
            "Flowers of every hue bloom there—devotion, yoga, and renunciation, says Saami;",
            "An awakened saint strolls through it as calm, clear witness—",
            "Playing Holi every breath with the Pure One, free of restless thoughts!",
        ],
        "poetic_hi": (
            "अखंड के आकाश में, खिल उठा बेहद बाग़!\n"
            "सामी वहाँ सब रंग के फूल—भक्ति, जोग, वैराग;\n"
            "साक्षी बन कोई जागा साधु, सैर करे भरपूर—\n"
            "बिन ख़याल हर पल-छिन, पाक संग खेले फाग-हुज़ूर!"
        ),
        "poetic_en": (
            "Across the Undivided sky a boundless garden bloomed!\n"
            "Devotion, yoga, detachment—each color brightly loomed.\n"
            "One wide-awake saint strolls inside as witness calm and free—\n"
            "Playing thought-free Holi, says Saami, breath by breath with Thee!"
        ),
        "explanation_hi": "साध महिमा का चरम शिखर—भक्ति, योग और वैराग्य आपस में विरोधी नहीं, एक ही असीम उपवन के अलग-अलग रंग हैं।",
        "explanation_en": "A triumphant chapter finale: devotion, yoga, and renunciation are not rivals, only colors in one boundless garden.",
    },
]
