#!/usr/bin/env python3
"""Batch 5.9m: Mahabbat (Alif) #49-72 (san_0570.pdf pp.664-671, book pp.155-162, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4).
23 visually proofed slokas; #54 (p.665) deferred cleanly for secondary-witness check
due to ambiguous glyph/footnote print on L1 ('gahurmaraha') and L4 ('lakhidari').
Highlights include Sage Agastya sipping the ocean (#68), ruby found at home (#70),
and the mystic arrow of love (#71).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_alif_049",
        "sloka_num": 49,
        "orig_sloka_num": 49,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 155,
        "pdf_page": 664,
        "variants_note": "fn.1 azada (free), fn.2 hathi (elephant); Part 2 Mahabbat (Alif) #49",
        "lines_dev": [
            "ममुखु महबती, मस्तु रहे महराण में,",
            "चड़हे जंहिंजे चित में, महब्बत जी मस्ती,",
            "सोकमु थियो सामी चए, मारी मनु हसती,",
            "जाणे सुञ वसती, रहे अलेपु आकास जान।",
        ],
        "lines_roman": [
            "mamukhu mahabatī, mastu rahe maharāṇa meṁ,",
            "caṛhe jaṁhiṁje cita meṁ, mahabbata jī mastī,",
            "sokamu thiyo sāmī cae, mārī manu hasatī,",
            "jāṇe suña vasatī, rahe alepu ākāsa jāna.",
        ],
        "hi": [
            "मुक्ति का इच्छुक प्रेमी महासागर में सदैव मस्त रहता है,",
            "जिसके चित्त में प्रेम की सच्ची मस्ती चढ़ जाती है।",
            "सामी कहते हैं, उसने मन-रूपी हाथी को मारकर बड़ा सहज सुख पा लिया,",
            "वह सूने और बसे संसार को समान जानकर आकाश-सा निर्लेप रहता है।",
        ],
        "en": [
            "The liberation-seeking lover stays rapt inside the boundless ocean,",
            "Whose mind has climbed into love's intoxicating bliss.",
            "Slaying the elephant of mind, says Saami, he wins quiet ease,",
            "Knowing solitude and crowd alike, untouched as the open sky.",
        ],
        "poetic_hi": (
            "मुक्ति-अभिलाषी प्रेमी मस्त रहे सागर-धार,\n"
            "जिसके चित पर चढ़ गया सच्चे प्रेम का खुमार;\n"
            "मन-हाथी को मारकर सहज हुआ सुख-वास—\n"
            "सूने-बसे में निर्लेप रहे ज्यों निर्मल आकाश।"
        ),
        "poetic_en": (
            "The seeker longing for release drifts drunk inside the sea,\n"
            "His heart ascends the buoyant tide of love's serenity.\n"
            "He tames the elephant of mind and wins effortless grace—\n"
            "Unstained through crowd or emptiness like sky in open space."
        ),
        "explanation_hi": "मन-हाथी को वश में करने वाला मुमुक्षु प्रेमी शून्य और संसार दोनों में आकाश जैसा अलिप्त रहता है।",
        "explanation_en": "Taming the elephant-mind leaves the lover untainted in solitude or society, like the sky.",
    },
    {
        "uid": "saami_mahabbat_alif_050",
        "sloka_num": 50,
        "orig_sloka_num": 50,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 155,
        "pdf_page": 664,
        "variants_note": "Part 2 Mahabbat (Alif) #50",
        "lines_dev": [
            "महबती मुरीद, पासे थियनि न बीअ कों,",
            "जिनखे मिली महमानगिड़ी, ॾिब दरसन जी दीद,",
            "मरी थिया मजलिस में, सामी चए शहीद,",
            "अठई पहर ईद, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "mahabatī murīda, pāse thiyani na bīa koṁ,",
            "jinakhe milī mahamānagiṛī, ɗiba darasana jī dīda,",
            "marī thiyā majalisa meṁ, sāmī cae śahīda,",
            "aṭhaī pahara īda, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "सच्चे प्रेमी शिष्य किसी दूसरे की ओर नहीं मुड़ते,",
            "जिन्हें अतिथि-रूप में दिव्य दर्शन का अनुपम दीदार मिल गया।",
            "वे प्रेम की महफ़िल में अहं को मिटाकर शहीद हो गए, सामी कहते हैं,",
            "और आठों पहर प्रियतम से मिलकर नित्य ईद का उत्सव मनाते हैं।",
        ],
        "en": [
            "Devoted disciples never turn aside toward another,",
            "Once welcomed as guests to the vision of divine light.",
            "Dying to ego inside that gathering, Saami calls them martyrs—",
            "Keeping Eid all eight watches, united with the Beloved.",
        ],
        "poetic_hi": (
            "सच्चे प्रेमी मुरीद न जाएं किसी और के द्वार,\n"
            "पाकर दिव्य मेहमानी झलक हो गए वे निहाल;\n"
            "महफ़िल में मरकर जी उठे सामी कहें शहीद—\n"
            "आठों पहर प्रीतम-मिलन में मनाएं नित नई ईद।"
        ),
        "poetic_en": (
            "No true disciple turns away toward a rival shore,\n"
            "Once welcomed as a guest to catch that shining open door.\n"
            "They die within the gathering and rise as witnesses bright—\n"
            "All eight watches turn to festival inside the Friend's delight."
        ),
        "explanation_hi": "'अठई पहर ईद' से सामी दर्शाते हैं कि अहं-मृत्यु के बाद प्रियतम का हर पल मिलन-उत्सव बन जाता है।",
        "explanation_en": "Once ego falls in love's assembly, every watch of the day becomes an unbroken festival of union.",
    },
    {
        "uid": "saami_mahabbat_alif_051",
        "sloka_num": 51,
        "orig_sloka_num": 51,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 155,
        "pdf_page": 664,
        "variants_note": "fn.3 dimagha (brain/clever pride); Part 2 Mahabbat (Alif) #51",
        "lines_dev": [
            "जे फटिया दरद फिराक, से महबती मस्तान थिया,",
            "रोअनि रतु अखिन मूं, छॾी दौर दिमाग,",
            "सामी लाई सांत थिया, खामोशीअ जी खाक,",
            "अल्लाह मंझि ओताक, बिही ॾिनाऊं पाण हीं।",
        ],
        "lines_roman": [
            "je phaṭiyā darada phirāka, se mahabatī mastāna thiyā,",
            "roani ratu akhina mūṁ, chaɗī daura dimāga,",
            "sāmī lāī sāṁta thiyā, khāmośīa jī khāka,",
            "allāha maṁjhi otāka, bihī ɗināūṁ pāṇa hīṁ.",
        ],
        "hi": [
            "जो विरह की पीड़ा से घायल हुए, वे ही मस्त प्रेमी बने,",
            "वे तर्क-बुद्धि की दौड़ छोड़कर आँखों से रक्त के आँसू रोते हैं।",
            "सामी कहते हैं, मौन की भस्म लगाकर वे शांत हो गए,",
            "और परमात्मा के डेरे में स्वयं खड़े होकर सत्य का दर्शन पाया।",
        ],
        "en": [
            "Those wounded by longing's ache grew rapt in love,",
            "Weeping crimson tears, leaving mental cleverness behind.",
            "Smeared with silence's ash, says Saami, they grew still—",
            "Standing inside God's chamber to witness truth firsthand.",
        ],
        "poetic_hi": (
            "विरह-दर्द से बिंध गए जो वही हुए मस्तान,\n"
            "तर्क-दिमागी छोड़कर बहाएं नयन रक्त-बान;\n"
            "मौन-भस्म लपेटकर सामी बने अति शांत—\n"
            "हरि-ओताक में जा खड़े, मिट गया सारा भ्रांत।"
        ),
        "poetic_en": (
            "Pierced by separation's ache, those lovers rose entranced,\n"
            "Crimson tears fell freely while clever notions danced away.\n"
            "Dusted with silence's ash, says Saami, peace returned at last—\n"
            "They stood inside the chamber of God where shadows never cast."
        ),
        "explanation_hi": "मौन की विभूति ('खामोशीअ जी खाक') तर्क की दौड़ को रोककर भीतर परमात्मा के डेरे में ले जाती है।",
        "explanation_en": "Wearing the ash of silence stills restless intellect and opens the inner chamber of the Divine.",
    },
    {
        "uid": "saami_mahabbat_alif_052",
        "sloka_num": 52,
        "orig_sloka_num": 52,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 156,
        "pdf_page": 665,
        "variants_note": "fn.1 modo/ghulam (slave), fn.2 jaryalu/melap-varo (united); Part 2 Mahabbat (Alif) #52",
        "lines_dev": [
            "माया करे मजूरा, छॾिया जीअ जहान जा,",
            "वञनि मिटि मरम री, विशेनि खां विहदूर,",
            "रहे पांहिंजे हाल में, को महबती मामूर,",
            "जंहिंखे निरमलु नूरु, सामी ॾिनो सतगुरूअ।",
        ],
        "lines_roman": [
            "māyā kare majūrā, chaɗiyā jīa jahāna jā,",
            "vañani miṭi marama rī, viśeni khāṁ vihadūra,",
            "rahe pāṁhiṁje hāla meṁ, ko mahabatī māmūra,",
            "jaṁhiṁkhe niramalu nūru, sāmī ɗino satagurūa.",
        ],
        "hi": [
            "माया जीवों को अपना गुलाम बनाकर संसार में भटकाती रहती है,",
            "पर विषय-वासनाओं से दूर रहकर मर्म को जानने वाले इससे पार हो जाते हैं।",
            "कोई बिरला प्रेमी ही अपने भीतर भरा-पूरा होकर निज-हाल में रहता है,",
            "जिसे सामी कहते हैं, सतगुरु ने निर्मल ज्योति प्रदान की है।",
        ],
        "en": [
            "Maya turns living beings into slaves across the world,",
            "Only those far from cravings escape without dying in delusion.",
            "Rare is the brimming lover resting in his own true state,",
            "To whom, says Saami, the true Guru granted spotless light.",
        ],
        "poetic_hi": (
            "माया ने संसार के जीव किए सब दास,\n"
            "विषय-भोग से दूर जन गए मिटा भ्रम-पाश;\n"
            "निज-हाल में भरा रहे बिरला प्रेमी धीर—\n"
            "जिसे सतगुरु दे गए निर्मल ज्योति गभीर।"
        ),
        "poetic_en": (
            "Maya binds the wandering world as servants to her whim,\n"
            "Those keeping far from craving walk free beyond her brim.\n"
            "Rare is the brimming lover grounded deep inside his state—\n"
            "Blessed with spotless Guru-light before the inner gate."
        ),
        "explanation_hi": "सच्चे प्रेमी को सतगुरु की निर्मल ज्योति माया की गुलामी से मुक्त कर आत्म-तृप्ति देती है।",
        "explanation_en": "Spotless light from the Guru frees the lover from Maya's servitude into quiet self-sufficiency.",
    },
    {
        "uid": "saami_mahabbat_alif_053",
        "sloka_num": 53,
        "orig_sloka_num": 53,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 156,
        "pdf_page": 665,
        "variants_note": "fn.3 biyai (duality), fn.4 suraja (sun); Part 2 Mahabbat (Alif) #53",
        "lines_dev": [
            "महबती मस्तानु, कोड़िनि में को हिकड़ो,",
            "जो कही चड़हियो कलूब ते, धरती ऐं आसमानु,",
            "पिरलकि परचिंतारी, ॾिसे अलेहु भानु,",
            "जाॻी सभु जहानु, सामी जाणे सुपनो।",
        ],
        "lines_roman": [
            "mahabatī mastānu, koṛini meṁ ko hikaṛo,",
            "jo kahī caṛhiyo kalūba te, dharatī aiṁ āsamānu,",
            "piralaki paraciṁtārī, ɗise alehu bhānu,",
            "jāɠī sabhu jahānu, sāmī jāṇe supano.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही ऐसा मस्त प्रेमी होता है,",
            "जो धरती और आकाश को लांघकर हृदय-मंडल के शिखर पर चढ़ गया।",
            "चिंताओं और द्वैत से परे वह असीम प्रकाश-सूर्य को देखता है,",
            "और जागकर, सामी कहते हैं, सारे जगत को एक सपना जान लेता है।",
        ],
        "en": [
            "Among ten million souls, only one lover walks entranced,",
            "Ascending the heart's summit above both earth and sky.",
            "Beyond anxiety and duality he beholds the boundless sun,",
            "And waking, says Saami, knows the whole world as a dream.",
        ],
        "poetic_hi": (
            "करोड़ों में एक ही मस्त प्रेमी जागता,\n"
            "धरती-गगन लांघकर हृदय-शिखर तक साधता;\n"
            "चिंता-द्वैत के पार देखे अनंत सूर्य-प्रकाश—\n"
            "सामी जग को जानता केवल स्वप्न-विलास।"
        ),
        "poetic_en": (
            "Among ten million seekers, scarcely one wakes free and bright,\n"
            "Climbing past earth and heavens to the heart's commanding height.\n"
            "Beyond all care and twoness glows a sun without a seam—\n"
            "Awake at last, says Saami, he sees the world is dream."
        ),
        "explanation_hi": "हृदय की उच्च अवस्था में परमात्म-सूर्य उगता है और संपूर्ण दृश्य जगत स्वप्नवत प्रतीत होने लगता है।",
        "explanation_en": "From the heart's highest perch, the inner sun reveals all fleeting appearances as dream.",
    },
    {
        "uid": "saami_mahabbat_alif_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 157,
        "pdf_page": 666,
        "variants_note": "Part 2 Mahabbat (Alif) #55; closely parallels Be #13",
        "lines_dev": [
            "महब्बत मस्ताना, पासे थियनि न बीअ कों,",
            "छत्र सिंहासन राज सुख, तियाॻी जन ॾिना,",
            "जाणनि सभु सुहिणे जी, नाना रूप रचना,",
            "पाणी मंझि बिना, सदा रहनि सामी चए।",
        ],
        "lines_roman": [
            "mahabbata mastānā, pāse thiyani na bīa koṁ,",
            "chatra siṁhāsana rāja sukha, tiyāɠī jana ɗinā,",
            "jāṇani sabhu suhiṇe jī, nānā rūpa racanā,",
            "pāṇī maṁjhi binā, sadā rahani sāmī cae.",
        ],
        "hi": [
            "प्रेम में मस्त भक्त किसी अन्य की ओर मुँह नहीं मोड़ते,",
            "त्यागी जनों ने छत्र, सिंहासन और राज-सुख तक दान कर छोड़ दिए।",
            "वे जगत के नाना रूपों को केवल स्वप्न की रचना जानते हैं,",
            "सामी कहते हैं, जल में बुलबुले की तरह सदा अनासक्त रहते हैं।",
        ],
        "en": [
            "Lovers intoxicated with love never turn aside to another,",
            "Those renouncers gave up royal umbrellas, thrones, and comforts.",
            "They recognize the countless forms of earth as dreamlike craft,",
            "Remaining, says Saami, forever separate like oil on water.",
        ],
        "poetic_hi": (
            "प्रेम-मस्त जन जाएं नहीं दूजे किसी द्वार,\n"
            "छत्र-सिंहासन राज-सुख त्यागे निज विचार;\n"
            "नाना रूप जगत के जानें स्वप्न की ही चाल—\n"
            "सामी जल में भिन्न रहें ज्यों बूँद का हो हाल।"
        ),
        "poetic_en": (
            "Drunk on pure affection, lovers never drift astray,\n"
            "Even canopies and thrones they calmly give away.\n"
            "Earth's shifting shapes they read as dream across a sleeping sea—\n"
            "Living amid the waters, says Saami, wholly free."
        ),
        "explanation_hi": "राजसी वैभव भी त्यागी प्रेमी को बाँध नहीं सकता; वह जल में कमल या तेल की तरह अलिप्त रहता है।",
        "explanation_en": "Not even crowns can tether a true renouncer; he lives amid the world yet untouched by it.",
    },
    {
        "uid": "saami_mahabbat_alif_056",
        "sloka_num": 56,
        "orig_sloka_num": 56,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 157,
        "pdf_page": 666,
        "variants_note": "Part 2 Mahabbat (Alif) #56; closely parallels Be #11",
        "lines_dev": [
            "महबती मलंगु, कोड़िनि में को हिकड़ो,",
            "ॾेई कंधि कलिप खे, कियो जंहिं सतसंगु,",
            "अंदर बाहर आतमा, ॾिसी ऐन अभंगु,",
            "लूं लूं लाई रंगु, सामी लालु गुलालु थियो।",
        ],
        "lines_roman": [
            "mahabatī malaṁgu, koṛini meṁ ko hikaṛo,",
            "ɗeī kaṁdhi kalipa khe, kiyo jaṁhiṁ satasaṁgu,",
            "aṁdara bāhara ātamā, ɗisī aina abhaṁgu,",
            "lūṁ lūṁ lāī raṁgu, sāmī lālu gulālu thiyo.",
        ],
        "hi": [
            "करोड़ों में कोई विरला ही प्रेमी फ़कीर होता है,",
            "जिसने कल्पना को पीठ दिखाकर सच्चा सत्संग किया।",
            "भीतर और बाहर एक अखंड आत्मा को साक्षात् देखकर,",
            "रोम-रोम पर रंग चढ़ा और, सामी कहते हैं, वह लाल गुलाल हो गया।",
        ],
        "en": [
            "Among ten million souls, rare is the ecstatic lover,",
            "Who turned his back on fantasy and kept true fellowship.",
            "Beholding one unbroken Self within and all around,",
            "Every pore took color till, says Saami, he glowed crimson-red.",
        ],
        "poetic_hi": (
            "करोड़ों में कोई एक ही प्रेमी फ़कीर होय,\n"
            "कल्पना को पीठ देकर सत्संग संग सोय;\n"
            "भीतर-बाहर एक अखण्ड आत्म-रूप निहार—\n"
            "सामी रोम-रोम रँगकर हुआ लाल गुलाल अपार।"
        ),
        "poetic_en": (
            "One ecstatic wanderer rises out of millions vast,\n"
            "Turning from imagination, holding fellowship fast.\n"
            "Within, without, one seamless Self shines plain before his sight—\n"
            "Every pore takes crimson dye in celebration's light."
        ),
        "explanation_hi": "सत्संग से भीतर-बाहर अखंड आत्मा का बोध होने पर साधक का रोम-रोम प्रेम-रंग में लाल गुलाल बन जाता है।",
        "explanation_en": "True company dissolves fantasy until every pore radiates the unbroken Self's crimson hue.",
    },
    {
        "uid": "saami_mahabbat_alif_057",
        "sloka_num": 57,
        "orig_sloka_num": 57,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 157,
        "pdf_page": 666,
        "variants_note": "Part 2 Mahabbat (Alif) #57",
        "lines_dev": [
            "महरुनि कनि महब्बत, मुरशिद खास मुरीद सां,",
            "लाई लालु गुलालु थियो, रहमत जी राहत,",
            "सभु घट ॾिसी सुमिरे, बिना हीर हुज्जत,",
            "वहदत ऐं कसरत, ओरी जाणे ऐन कों।",
        ],
        "lines_roman": [
            "maharuni kani mahabbata, muraśida khāsa murīda sāṁ,",
            "lāī lālu gulālu thiyo, rahamata jī rāhata,",
            "sabhu ghaṭa ɗisī sumire, binā hīra hujjata,",
            "vahadata aiṁ kasarata, orī jāṇe aina koṁ.",
        ],
        "hi": [
            "सद्गुरु अपने प्रिय शिष्य पर विशेष कृपा और प्रेम बरसाते हैं,",
            "उसी अनुग्रह के सुख से शिष्य लाल गुलाल-सा खिल उठता है।",
            "बिना किसी बहाने या विवाद के वह हर घट में उसी का स्मरण करता है,",
            "एकता और अनेकता—दोनों में एक ही मूल तत्व को साक्षात् पहचानता है।",
        ],
        "en": [
            "The guide pours mercy and affection on his faithful pupil,",
            "Whose heart turns rosy-red in comfort born of grace.",
            "Without excuse or argument he remembers God in every vessel,",
            "Recognizing the single Essence across both One and many.",
        ],
        "poetic_hi": (
            "मुरशिद कृपा-प्रेम लुटाएं खास मुरीद के संग,\n"
            "रहमत की शीतल छाया में चढ़े लाल गुलाल रंग;\n"
            "हर घट सिमरे एक को, बिना किसी तकरार—\n"
            "वहदत और कसरत में देखे एक ही सार।"
        ),
        "poetic_en": (
            "A faithful master showers love upon his chosen heir,\n"
            "Whose soul glows crimson-bright beneath mercy's gentle care.\n"
            "He honors every earthen pot without debate or doubt—\n"
            "Seeing One within the many, inside and all about."
        ),
        "explanation_hi": "गुरु-कृपा का शिष्य वहदत (एकत्व) और कसरत (अनेकत्व) का झगड़ा छोड़कर हर घट में एक ही परम तत्व देखता है।",
        "explanation_en": "Grace heals the quarrel between unity and multiplicity, letting the disciple see One in all.",
    },
    {
        "uid": "saami_mahabbat_alif_058",
        "sloka_num": 58,
        "orig_sloka_num": 58,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 158,
        "pdf_page": 667,
        "variants_note": "Part 2 Mahabbat (Alif) #58; closely parallels Be #22/#23",
        "lines_dev": [
            "महबती मखण, रहनि पांहिंजे हाल में,",
            "पातो जिन परतीति सां, गहरो गिआन अंजनु,",
            "सामी ॾिसनि सरब गति, परमेशरु पूरणु,",
            "मेटे सभु मनणु, मुशिकनि कुशिकनि कीनकी।",
        ],
        "lines_roman": [
            "mahabatī makhaṇa, rahani pāṁhiṁje hāla meṁ,",
            "pāto jina paratīti sāṁ, gaharo giāna aṁjanu,",
            "sāmī ɗisani saraba gati, parameśaru pūraṇu,",
            "meṭe sabhu manaṇu, muśikani kuśikani kīnakī.",
        ],
        "hi": [
            "मक्खन-से कोमल और सार-स्वरूप प्रेमी अपने सहज हाल में रहते हैं,",
            "जिन्होंने विश्वास के साथ गहरे ज्ञान का काजल आँखों में लगा लिया।",
            "सामी कहते हैं, वे सर्वव्यापक पूर्ण परमेश्वर को हर गति में देखते हैं,",
            "और सारे अहं-संकल्प मिटाकर किसी से शिकवा-शिकायत नहीं करते।",
        ],
        "en": [
            "Butter-pure lovers dwell calmly in their own true state,",
            "Having lined their eyes in trust with wisdom's deep kohl.",
            "Everywhere, says Saami, they witness the complete Lord moving—",
            "Erasing petty pride, complaining not at all.",
        ],
        "poetic_hi": (
            "मक्खन-से निर्मल प्रेमी रहें अपने सहज हाल,\n"
            "श्रद्धा से लगाएं आँखों में गहरे ज्ञान का कजल;\n"
            "सर्वगत पूर्ण प्रभू को सामी देखें हर एक ठौर—\n"
            "मिटा अभिमान-शिकवा सब, न रखें दूजा गौर।"
        ),
        "poetic_en": (
            "Pure as churned butter, lovers keep their peaceful inward seat,\n"
            "Their eyes anointed deep with trust and wisdom's collyrium sweet.\n"
            "In every move, says Saami, shines the Lord complete and whole—\n"
            "No gripe or stubborn vanity remains inside their soul."
        ),
        "explanation_hi": "ज्ञान-अंजन लगी दृष्टि को हर घटना में पूर्ण परमेश्वर दिखता है, इसलिए कोई शिकायत शेष नहीं रहती।",
        "explanation_en": "Eyes lined with wisdom see the whole Lord in every event, dissolving every grievance.",
    },
    {
        "uid": "saami_mahabbat_alif_059",
        "sloka_num": 59,
        "orig_sloka_num": 59,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 158,
        "pdf_page": 667,
        "variants_note": "Part 2 Mahabbat (Alif) #59; closely parallels Be #32",
        "lines_dev": [
            "महबती मलंग, मिलिया रहनि महबूब सां,",
            "जीएं जली जोति सरूपु थिया, ॾीआ ॾिसी पतंग,",
            "सामाणा सामी चए, जल में जल तरंग,",
            "सदा अलेपु असंग, रहनि विदेही देह में।",
        ],
        "lines_roman": [
            "mahabatī malaṁga, miliyā rahani mahabūba sāṁ,",
            "jīeṁ jalī joti sarūpu thiyā, ɗīā ɗisī pataṁga,",
            "sāmāṇā sāmī cae, jala meṁ jala taraṁga,",
            "sadā alepu asaṁga, rahani videhī deha meṁ.",
        ],
        "hi": [
            "मस्त प्रेमी सदैव अपने प्रियतम में लीन होकर रहते हैं,",
            "जैसे दीपक की लौ देखकर पतंगा जलकर स्वयं ज्योति-स्वरूप हो जाता है।",
            "सामी कहते हैं, जैसे जल में तरंगें घुलकर जल बन जाती हैं,",
            "वे देह में रहते हुए भी सदा निर्लेप, असंग और विदेह रहते हैं।",
        ],
        "en": [
            "Ecstatic lovers abide forever blended with the Beloved,",
            "Like moths that sight the lamp, burn bright, and turn to flame.",
            "Merged, says Saami, just as ripples melt back into water—",
            "Forever spotless, unattached, and bodiless in the body.",
        ],
        "poetic_hi": (
            "मस्त प्रेमी सदा प्रीतम-रंग में रहें समाय,\n"
            "ज्यों दीपक को देख पतंगा जलकर ज्योति बन जाय;\n"
            "सामी जल में जल-तरंग-से मिल एकरूप हो जाएं—\n"
            "देह में होकर भी अलिप्त-विदेह जीवन वे पाएं।"
        ),
        "poetic_en": (
            "Wild-hearted lovers stay forever braided with the Friend,\n"
            "Like moths that dive into the lamp and turn to flame in the end.\n"
            "As ripples sink into the tide, says Saami, they dissolve—\n"
            "Unstained and bodiless within the body they evolve."
        ),
        "explanation_hi": "पतंगे की अग्नि-लीनता और जल-तरंग के उदाहरण से सामी विदेह-मुक्ति का सार बताते हैं।",
        "explanation_en": "Through moth-and-flame and wave-in-water, Saami portrays liberation while still living in a body.",
    },
    {
        "uid": "saami_mahabbat_alif_060",
        "sloka_num": 60,
        "orig_sloka_num": 60,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 158,
        "pdf_page": 667,
        "variants_note": "Part 2 Mahabbat (Alif) #60",
        "lines_dev": [
            "महबती मलंग, काण न कॾनि कहिंजी,",
            "पीती जिन परतीति सां, ऐन अनिह पंग,",
            "सुम्हिया सुख सेज ते, तंग ते रखी तंग,",
            "रातियां ॾीहां रंग, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "mahabatī malaṁga, kāṇa na kaɗani kahiṁjī,",
            "pītī jina paratīti sāṁ, aina aniha paṁga,",
            "sumhiyā sukha seja te, taṁga te rakhī taṁga,",
            "rātiyāṁ ɗīhāṁ raṁga, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "प्रेमी फ़कीर किसी भी मनुष्य की अधीनता या परवाह नहीं करते,",
            "जिन्होंने पूरे विश्वास के साथ असीम प्रेम का प्याला पी लिया।",
            "वे सुख की सेज पर पैर पर पैर रखकर निश्चिंत सोते हैं,",
            "और रात-दिन प्रियतम से मिलकर आनंद का उत्सव मनाते हैं।",
        ],
        "en": [
            "Ecstatic lovers owe no timid homage to anyone,",
            "Having drunk in trust the cup of boundless bliss.",
            "They lounge at ease on comfort's bed, one leg across the other,",
            "Rejoicing night and day in union with the Beloved.",
        ],
        "poetic_hi": (
            "प्रेमी मलंग न करें कभी किसी की अधीन-परवाह,\n"
            "पीकर प्रेम-असीम प्याला मिट गई सारी चाह;\n"
            "सुख की सेज पर टाँग पे टाँग धरे निश्चिंत सोएं—\n"
            "रात-दिन प्रीतम-संग मिल आनंद-रंग भिगोएं।"
        ),
        "poetic_en": (
            "No lover bends in servile awe before a mortal throne,\n"
            "Who drank the cup of endless love with trust all of his own.\n"
            "At ease upon contentment's couch, leg resting on his knee—\n"
            "Both day and night he joins the Friend in quiet revelry."
        ),
        "explanation_hi": "'काण न कॾनि कहिंजी'—निःस्वार्थ प्रेम साधक को हर सांसारिक भय और चाटुकारिता से मुक्त करता है।",
        "explanation_en": "Selfless devotion liberates the lover from sycophancy, lending royal poise day and night.",
    },
    {
        "uid": "saami_mahabbat_alif_061",
        "sloka_num": 61,
        "orig_sloka_num": 61,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 159,
        "pdf_page": 668,
        "variants_note": "Part 2 Mahabbat (Alif) #61; 3-line sloka",
        "lines_dev": [
            "महबती मसला, गणे कीन अंदर में,",
            "चड़ही ओर महल ते, कियाईं सभु तसली,",
            "छॾी गैर गला, वासलु थियो वहदत में।",
        ],
        "lines_roman": [
            "mahabatī masalā, gaṇe kīna aṁdara meṁ,",
            "caṛhī ora mahala te, kiyāīṁ sabhu tasalī,",
            "chaɗī gaira galā, vāsalu thiyo vahadata meṁ.",
        ],
        "hi": [
            "सच्चा प्रेमी अपने भीतर वाद-विवाद के मसले नहीं गिनता,",
            "भीतरी उच्च महल पर चढ़कर उसने हर बात से संतोष पा लिया।",
            "सारे पराए तर्क छोड़कर वह अद्वैत एकता में मिल गया।",
        ],
        "en": [
            "The lover keeps no ledger of disputes inside his mind,",
            "Climbing the upper palace, he settled every doubt in peace.",
            "Dropping all alien talk, he merged directly into Oneness.",
        ],
        "poetic_hi": (
            "प्रेमी कभी न गिने भीतर मजहब-तर्क सवाल,\n"
            "ऊँचे महल चढ़ मन का मिटाया सब जंजाल;\n"
            "छोड़ पराई बहसें सारी हुआ निज-संतोष—\n"
            "पाकर वहदत-मिलन को खोया दूजा होश।"
        ),
        "poetic_en": (
            "He counts no tangled arguments inside his quiet breast,\n"
            "Ascending to the upper hall, he laid all strife to rest.\n"
            "Casting off distracting talk about the things apart—\n"
            "He stepped directly into One with whole unbroken heart."
        ),
        "explanation_hi": "वाद-विवाद ('मसला') छोड़ने और पराई चर्चा त्यागने पर ही वहदत (एकत्व) से सीधा मिलन होता है।",
        "explanation_en": "Dropping inner wrangling and alien chatter brings direct union with the One.",
    },
    {
        "uid": "saami_mahabbat_alif_062",
        "sloka_num": 62,
        "orig_sloka_num": 62,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 159,
        "pdf_page": 668,
        "variants_note": "Part 2 Mahabbat (Alif) #62",
        "lines_dev": [
            "महबती मस्तानु, कोड़िनि में को हिकड़ो,",
            "जो रहे पांहिंजे हाल में, सदाईं गलतानु,",
            "चड़ही वीनो चोड़ोल में, कॾी गैर गुमानु,",
            "कियाईं सिरु कुरबानु, मैखाने जी मौज तों।",
        ],
        "lines_roman": [
            "mahabatī mastānu, koṛini meṁ ko hikaṛo,",
            "jo rahe pāṁhiṁje hāla meṁ, sadāīṁ galatānu,",
            "caṛhī vīno coṛola meṁ, kaɗī gaira gumānu,",
            "kiyāīṁ siru kurabānu, maikhāne jī mauja toṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही मस्त प्रेमी होता है,",
            "जो सदैव अपने आत्मिक हाल में पूरी तरह डूबा रहता है।",
            "पराए अभिमान को निकालकर वह ज्ञान की ऊँची पालकी में सवार हो गया,",
            "और प्रेम-मदिरालय की लहर पर अपना सिर न्यौछावर कर दिया।",
        ],
        "en": [
            "Out of ten million, rare is the intoxicated lover,",
            "Forever absorbed inside his own awakened state.",
            "Casting out false pride, he rides the lofty palanquin,",
            "Offering his head in joy to the tavern's surging wave.",
        ],
        "poetic_hi": (
            "करोड़ों में एक ही मस्त प्रेमी निकल आवे,\n"
            "जो हर घड़ी निज-हाल में पूरी तरह डूब जावे;\n"
            "छोड़ गुमान पराया चढ़ा ऊँचे चोड़ोल सवार—\n"
            "मैखाने की मौज पर दिया शीश भी वार।"
        ),
        "poetic_en": (
            "Out of ten million, scarce is one so steeped in inward grace,\n"
            "Forever melted in his truth, beyond time's shifting trace.\n"
            "He sheds all pride to mount aloft upon the swinging chair—\n"
            "And lays his head in ecstasy upon the tavern's wave."
        ),
        "explanation_hi": "'चोड़ोल' (शाही पालकी) और 'मैखाने की मौज'—दोनों अहंकार त्यागकर परमानंद में समर्पण के प्रतीक हैं।",
        "explanation_en": "The lofty palanquin and mystic tavern both stand for surrendering ego to boundless joy.",
    },
    {
        "uid": "saami_mahabbat_alif_063",
        "sloka_num": 63,
        "orig_sloka_num": 63,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 159,
        "pdf_page": 668,
        "variants_note": "fn.1 jaryalu (joined/absorbed); Part 2 Mahabbat (Alif) #63; 3-line sloka",
        "lines_dev": [
            "महबती मामूरा, रहनि पांहिंजे हाल में,",
            "मुरशिद जी महर सां, चेतु कियाऊं चूरु,",
            "सो कीएं सलि सूरु, जंहिं कारण जोगी थिया।",
        ],
        "lines_roman": [
            "mahabatī māmūrā, rahani pāṁhiṁje hāla meṁ,",
            "muraśida jī mahara sāṁ, cetu kiyāūṁ cūru,",
            "so kīeṁ sali sūru, jaṁhiṁ kāraṇa jogī thiyā.",
        ],
        "hi": [
            "पूर्णता से भरे-पूरे प्रेमी अपने सहज हाल में विराजते हैं,",
            "गुरु की कृपा से उन्होंने अपनी चेतना को उसी में एकरूप कर दिया।",
            "वे उस विरह-पीड़ा का रहस्य कैसे प्रकट करें जिसके कारण वे योगी बने?",
        ],
        "en": [
            "Full-hearted lovers dwell inside their own true state,",
            "By their guide's grace they fused awareness straight into the One.",
            "How could they spill the secret ache that made them yogis?",
        ],
        "poetic_hi": (
            "पूर्ण-भरे प्रेमी सदा रहें अपने ही हाल,\n"
            "मुरशिद की मेहर से चेतना हुई एक-रसाल;\n"
            "कैसे कहें वे दर्द वह जो गूढ़ बना अनकहा—\n"
            "जिसके बल पर त्यागी जोगी बनकर सब कुछ सहा।"
        ),
        "poetic_en": (
            "Brimming lovers quietly abide inside their state,\n"
            "Merged into awareness through the master's open gate.\n"
            "How could they ever tell aloud that hidden aching art—\n"
            "Which shaped them into yogis at the center of the heart?"
        ),
        "explanation_hi": "जिस अंतरंग विरह-व्यथा से योगी-जीवन उपजा, उसे प्रेमी जगत के आगे शब्दों में नहीं बिखेरते।",
        "explanation_en": "True lovers keep silent about the inner longing that forged their renunciation.",
    },
    {
        "uid": "saami_mahabbat_alif_064",
        "sloka_num": 64,
        "orig_sloka_num": 64,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 160,
        "pdf_page": 669,
        "variants_note": "Part 2 Mahabbat (Alif) #64",
        "lines_dev": [
            "महबती मामूरु, वहनि पांहिंजे हाल में,",
            "काया माया कुल में, वञनि न वहलूरु,",
            "जाणनि सभु संसार खे, जीएं बेड़ीअ जो पूरु,",
            "हाजिरां हजूरु, सामी ॾिसनि सुहिणे।",
        ],
        "lines_roman": [
            "mahabatī māmūru, vahani pāṁhiṁje hāla meṁ,",
            "kāyā māyā kula meṁ, vañani na vahalūru,",
            "jāṇani sabhu saṁsāra khe, jīeṁ beṛīa jo pūru,",
            "hājirāṁ hajūru, sāmī ɗisani suhiṇe.",
        ],
        "hi": [
            "भरे-पूरे प्रेमी अपने सहज हाल में प्रवाहमान रहते हैं,",
            "देह और माया के पूरे विस्तार में वे कभी भटकते नहीं।",
            "सारे संसार को वे नाव पर मिले यात्रियों के मेले जैसा जानते हैं,",
            "सामी कहते हैं, वे सर्वत्र प्रत्यक्ष उपस्थित सुंदर प्रभु को देखते हैं।",
        ],
        "en": [
            "Brimming lovers flow serenely in their natural state,",
            "Never straying far across the realm of body and illusion.",
            "They treat the whole wide world as passengers sharing a ferry,",
            "Seeing, says Saami, the handsome Lord present face to face.",
        ],
        "poetic_hi": (
            "पूर्ण-भरे प्रेमी चलें निज सहज चाल में,\n"
            "काया-माया के कुल में न फँसें किसी जाल में;\n"
            "नौका-यात्री मेल-सम समझें यह संसार—\n"
            "हाज़िर-नाज़िर सुंदर प्रभु को सामी देखें हर बार।"
        ),
        "poetic_en": (
            "Brimming lovers glide in ease along their inward stream,\n"
            "Unlost inside the crowded web of body and of dream.\n"
            "All earth feels like a boatload bound to cross and then disperse—\n"
            "While face to face the Lovely Lord fills every living verse."
        ),
        "explanation_hi": "'बेड़ीअ जो पूरु' (नाव की सवारी)—क्षणभंगुर जगत को यात्री-समूह जानकर प्रेमी हर पल प्रभु-उपस्थिति देखते हैं।",
        "explanation_en": "Knowing the world as a passing ferry load lets lovers perceive the Divine directly everywhere.",
    },
    {
        "uid": "saami_mahabbat_alif_065",
        "sloka_num": 65,
        "orig_sloka_num": 65,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 160,
        "pdf_page": 669,
        "variants_note": "Part 2 Mahabbat (Alif) #65",
        "lines_dev": [
            "महबती मरे, जीअंदे बिया सभु जग में,",
            "सामी जनखे सतगुरूअ, गिआन ॾिनी घरी,",
            "ॾिनाऊं अबेद ले, बेहद जोति बरे,",
            "सती परम परे, माणनि दौर दरस जा।",
        ],
        "lines_roman": [
            "mahabatī mare, jīaṁde biyā sabhu jaga meṁ,",
            "sāmī janakhe satagurūa, giāna ɗinī gharī,",
            "ɗināūṁ abeda le, behada joti bare,",
            "satī parama pare, māṇani daura darasa jā.",
        ],
        "hi": [
            "सच्चा प्रेमी अहं से मर जाता है जबकि शेष जगत जीते-जी भटकता रहता है,",
            "जिन्हें, सामी कहते हैं, सतगुरु ने ज्ञान की घड़ी सौंप दी।",
            "उनमें अखंड अबेद-दृष्टि में असीम ज्योति जलती है,",
            "और परम सत्य से परे पहुँचकर वे दर्शन की अमर लहरें भोगते हैं।",
        ],
        "en": [
            "The lover dies to ego while the rest stay trapped in life,",
            "To whom, says Saami, the true Guru gifted wisdom's hour.",
            "In unbroken oneness the boundless flame burns clear,",
            "Past even highest peaks they savor endless rounds of sight.",
        ],
        "poetic_hi": (
            "प्रेमी मरे अहंकार से, बाकी जग भटके जीव,\n"
            "जिसे सामी सतगुरु ने दी ज्ञान की शुभ घड़ीव;\n"
            "अभेद-लय में असीम जोत निरंतर जले अपार—\n"
            "परम-परे से परे बैठ पाएं दरस-मदिर फुहार।"
        ),
        "poetic_en": (
            "The lover dies to self while crowded millions cling to breath,\n"
            "Blessed by a true Guru's hour that outlasts birth and death.\n"
            "In seamless oneness burns a lamp no wind could ever trim—\n"
            "Beyond the farthest peak they taste fresh vision's flowing brim."
        ),
        "explanation_hi": "'जीअंदे' (जीवित रहकर) और 'मरे' (अहं-मृत्यु) के विरोधाभास में सामी आध्यात्मिक पुनर्जन्म का मर्म कहते हैं।",
        "explanation_en": "Dying to self while breathing opens the boundless flame of non-dual awareness.",
    },
    {
        "uid": "saami_mahabbat_alif_066",
        "sloka_num": 66,
        "orig_sloka_num": 66,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 160,
        "pdf_page": 669,
        "variants_note": "Part 2 Mahabbat (Alif) #66",
        "lines_dev": [
            "महबती मतलबु, कहिंसां रखनि कीनकी,",
            "रहे जंहिंजे रूह में, रातियां ॾीहां रब्बु,",
            "सामी वेहना साफु थी, छॾी कूड़ो कलबु,",
            "लाई लोकु लक़बु, तां भी मस्त रहनि महराण में।",
        ],
        "lines_roman": [
            "mahabatī matalabu, kahiṁsāṁ rakhani kīnakī,",
            "rahe jaṁhiṁje rūha meṁ, rātiyāṁ ɗīhāṁ rabbu,",
            "sāmī vehanā sāphu thī, chaɗī kūṛo kalabu,",
            "lāī loku laqabu, tāṁ bhī masta rahani maharāṇa meṁ.",
        ],
        "hi": [
            "सच्चे प्रेमी किसी से कोई स्वार्थ या अपेक्षा नहीं रखते,",
            "उनकी आत्मा में तो रात-दिन स्वयं परमात्मा ही बसता है।",
            "सामी कहते हैं, वे झूठी मलिनता छोड़कर निर्मल चित्त से रहते हैं,",
            "संसार भले ही ताने या उपाधियाँ दे, वे महासागर में मस्त रहते हैं।",
        ],
        "en": [
            "True lovers seek no selfish favor from a single soul,",
            "Because the Lord abides inside their spirit night and day.",
            "Shedding false clay, says Saami, they sit serene and pure—",
            "Let crowds throw labels at them, still they revel in the sea.",
        ],
        "poetic_hi": (
            "सच्चे प्रेमी न रखें किसी से मतलब की आस,\n"
            "जिनके रूह में रात-दिन स्वयं रब का वास;\n"
            "झूठे काया-भ्रम को छोड़ बैठें निर्मल हाल—\n"
            "दुनिया दे ताने लाख, फिर भी मस्त सागर-चाल।"
        ),
        "poetic_en": (
            "They ask no selfish errand of the rich or of the great,\n"
            "Whose spirit houses God Himself both early dawn and late.\n"
            "Leaving hollow clay behind, says Saami, clean they stay—\n"
            "Though gossips pin their titles on, they float inside the bay."
        ),
        "explanation_hi": "निःस्वार्थ प्रेमी लोक-निंदा या उपाधि ('लक़बु') से विचलित हुए बिना अनंत सागर में निश्चल रहता है।",
        "explanation_en": "Unbound by favors or public labels, the lover keeps inner peace inside the boundless sea.",
    },
    {
        "uid": "saami_mahabbat_alif_067",
        "sloka_num": 67,
        "orig_sloka_num": 67,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 161,
        "pdf_page": 670,
        "variants_note": "Part 2 Mahabbat (Alif) #67; 3-line sloka",
        "lines_dev": [
            "महबतीअ मेलो, कियो कलफत री यार सां,",
            "रहे पांहिंजे हाल में, सहजे सुहेलों,",
            "वकत ऐं वेलो, सामी साधे कोनको।",
        ],
        "lines_roman": [
            "mahabatīa melo, kiyo kalaphata rī yāra sāṁ,",
            "rahe pāṁhiṁje hāla meṁ, sahaje suheloṁ,",
            "vakata aiṁ velo, sāmī sādhe konako.",
        ],
        "hi": [
            "प्रेमी ने बिना किसी क्लेश या झंझट के अपने प्रियतम से मेल कर लिया,",
            "वह अपने सहज हाल में अत्यंत सुखी और निश्चिंत रहता है।",
            "सामी कहते हैं, अब वह शुभ घड़ी और मुहूर्त नहीं गिनता।",
        ],
        "en": [
            "Effortlessly, without trouble, the lover met the Friend,",
            "Dwelling peacefully and light inside his natural state.",
            "No longer, says Saami, does he calculate clocks or omens.",
        ],
        "poetic_hi": (
            "बिना कलेश प्रेमी ने किया प्रीतम संग मेल,\n"
            "अपने सहज हाल में रहे हँस-खेल सुहेल;\n"
            "घड़ी-मुहूर्त नापे नहीं, छोड़े समय के दांव—\n"
            "सामी अब हर पल बसे निज प्रीतम की छांव।"
        ),
        "poetic_en": (
            "Without a trace of strain or grief, he joined the Beloved Friend,\n"
            "At ease inside his natural grace where restless troubles end.\n"
            "No astrologic hour or date restricts his quiet stay—\n"
            "Every moment, says Saami, shines as timeless day."
        ),
        "explanation_hi": "सहज मिलन के बाद साधक समय, मुहूर्त और बाहरी कर्मकांड के बंधन से पार हो जाता है।",
        "explanation_en": "Effortless union lifts the seeker past auspicious hours and rigid timing.",
    },
    {
        "uid": "saami_mahabbat_alif_068",
        "sloka_num": 68,
        "orig_sloka_num": 68,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 161,
        "pdf_page": 670,
        "variants_note": "fn.1 morcho (battle-front), fn.2 Sage Agastya sipping the ocean via achaman; Part 2 Mahabbat (Alif) #68",
        "lines_dev": [
            "महबतीअ लायो, मोरचो पांहिंजे मन सां,",
            "करी आचमनु अगसतु जान, सागरु सुकायो,",
            "सामी सम सीतलु थी, मद में मतु चाइयो,",
            "खाई अघायो, सत अमृतु अलेती।",
        ],
        "lines_roman": [
            "mahabatīa lāyo, moraco pāṁhiṁje mana sāṁ,",
            "karī ācamanu agasatu jāna, sāgaru sukāyo,",
            "sāmī sama sītalu thī, mada meṁ matu cāiyo,",
            "khāī aghāyo, sata amṛtu aletī.",
        ],
        "hi": [
            "सच्चे प्रेमी ने अपने ही मन से कड़ा मोर्चा बाँध लिया,",
            "और ऋषि अगस्त्य की तरह आचमन करके वासना का समुद्र सुखा डाला।",
            "सामी कहते हैं, समता और शीतलता पाकर वह प्रेम-मद में तृप्त हो गया,",
            "और अनंत सत्य का अमृत छककर सदा के लिए अघा गया।",
        ],
        "en": [
            "The lover pitched his battle-front against his very mind,",
            "Like Sage Agastya sipping dry the ocean in one gulp.",
            "Cool and steady, says Saami, he raised his mind in bliss—",
            "Dining until fully sated on boundless nectar of truth.",
        ],
        "poetic_hi": (
            "प्रेमी ने अपने मन से ही ठाना कठिन संग्राम,\n"
            "अगस्त्य-सा आचमन कर सोख लिया भव-सिंधु तमाम;\n"
            "समता-शीतल हो उठा, मद में लिया निज चित्त—\n"
            "सत्य-अमृत छक तृप्त हुआ अनंत काल तक नित्य।"
        ),
        "poetic_en": (
            "He drew his battle-line straight across his restless mind,\n"
            "Like sage Agastya drinking dry the ocean left behind.\n"
            "Cool in steady poise, says Saami, blissful grew his thought—\n"
            "Feasting full on endless nectar truth itself had brought."
        ),
        "explanation_hi": "ऋषि अगस्त्य द्वारा समुद्र को आचमन में सोखने का रूपक बताता है कि सच्चा प्रेमी मन-सिंधु को वश में कर लेता है।",
        "explanation_en": "Sage Agastya's legendary sip illustrates mastering the vast ocean of the restless mind.",
    },
    {
        "uid": "saami_mahabbat_alif_069",
        "sloka_num": 69,
        "orig_sloka_num": 69,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 161,
        "pdf_page": 670,
        "variants_note": "fn.3 ganḍapo/melo (tie/union); Part 2 Mahabbat (Alif) #69; 3-line sloka",
        "lines_dev": [
            "महबतीअ मोलो, कियो पांहिंजे यार सां,",
            "जंहिंमें आहे कोनको, सामी पश पलो,",
            "कॾी सभु रोलो, माणे दौर दरस जा।",
        ],
        "lines_roman": [
            "mahabatīa molo, kiyo pāṁhiṁje yāra sāṁ,",
            "jaṁhiṁmeṁ āhe konako, sāmī paśa palo,",
            "kaɗī sabhu rolo, māṇe daura darasa jā.",
        ],
        "hi": [
            "प्रेमी ने अपने प्रियतम के साथ अटूट गाँठ बाँध ली है,",
            "जिसमें किसी प्रकार की बाधा या तराजू-तोल नहीं है, सामी कहते हैं।",
            "सारे व्यर्थ भटकाव छोड़कर वह नित्य दर्शन का आनंद भोगता है।",
        ],
        "en": [
            "The lover tied a lasting knot directly with his Friend,",
            "Where neither bargain nor obstacle, says Saami, ever intrudes.",
            "Casting off all noisy wandering, he drinks endless rounds of sight.",
        ],
        "poetic_hi": (
            "प्रेमी ने निज यार संग बांधी पक्की गांठ,\n"
            "जहाँ न कोई तोल-मोल न सांसारिक आड़;\n"
            "छोड़ सभी भटकाव-झमेले सामी करे विलास—\n"
            "पीवे दरस-मदिर के प्याले पा प्रीतम का पास।"
        ),
        "poetic_en": (
            "He tied a knot of fellowship straight with his dearest Friend,\n"
            "Where neither trade nor rival bar can step to make it bend.\n"
            "Tossing all commotion out, says Saami, now he stays—\n"
            "Sipping quiet rounds of vision through unending days."
        ),
        "explanation_hi": "बिना सौदेबाजी के बंधा प्रेम-बंधन साधक को भटकाव से मुक्त कर अखंड दर्शन देता है।",
        "explanation_en": "A bond free of bargaining lifts the seeker out of distraction into steady vision.",
    },
    {
        "uid": "saami_mahabbat_alif_070",
        "sloka_num": 70,
        "orig_sloka_num": 70,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 162,
        "pdf_page": 671,
        "variants_note": "Part 2 Mahabbat (Alif) #70; closely parallels Be #12",
        "lines_dev": [
            "महबतीअ माणिकु, लधो पांहिंजे घर में,",
            "अंदर बाहर आतमा, हर हंधि ॾिसी हिकु,",
            "सहजी थियो सामी चए, फूली कोन फारिका,",
            "लियो सां कॾी लिखु, पल पल पीए प्रेम रसु।",
        ],
        "lines_roman": [
            "mahabatīa māṇiku, ladho pāṁhiṁje ghara meṁ,",
            "aṁdara bāhara ātamā, hara haṁdhi ɗisī hiku,",
            "sahajī thiyo sāmī cae, phūlī kono phārikā,",
            "liyo sāṁ kaɗī likhu, pala pala pīe prema rasu.",
        ],
        "hi": [
            "प्रेमी ने अपने ही घर में अनमोल मणि खोज ली,",
            "भीतर और बाहर हर जगह वह एक ही आत्मा को देखता है।",
            "सामी कहते हैं, वह सहज हो गया, व्यर्थ अभिमान में फूलता नहीं,",
            "चिंता-लेख मिटाकर हर पल प्रेम-रस का पान करता है।",
        ],
        "en": [
            "Inside his very home the lover found the priceless ruby,",
            "Beholding one sole Self within, without, and everywhere.",
            "Calm and simple, says Saami, he never swells with pride—",
            "Erasing karmic ledgers, sipping love's juice beat by beat.",
        ],
        "poetic_hi": (
            "अपने ही घर पा गया प्रेमी अमोलक लाल,\n"
            "भीतर-बाहर एक ही आत्मा देखे सर्वकाल;\n"
            "सामी सहज होय रहा, फूले न किसी गुमान—\n"
            "लेखा सब मिटाकर पिए पल-पल प्रेम-पियाला पान।"
        ),
        "poetic_en": (
            "Right inside his humble house he found the ruby bright,\n"
            "Seeing one sole Self within, outside, in every sight.\n"
            "Grown plain and calm, says Saami, no pride inflates his chest—\n"
            "Every pulse he drinks sweet nectar in unbroken rest."
        ),
        "explanation_hi": "रत्न बाहर नहीं, अपने भीतर है; उसके मिलते ही गर्व और चिंता दोनों गलकर प्रेम-रस में बदल जाते हैं।",
        "explanation_en": "Finding the gem at home dissolves pride and ledgers into moment-by-moment joy.",
    },
    {
        "uid": "saami_mahabbat_alif_071",
        "sloka_num": 71,
        "orig_sloka_num": 71,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 162,
        "pdf_page": 671,
        "variants_note": "fn.1 ghau (wound), fn.2 chatai nihari (gazing sharply); Part 2 Mahabbat (Alif) #71; 3-line sloka",
        "lines_dev": [
            "महबति मारियो, गैबी गोलो घर में,",
            "अलइती लालु लही करे, जीउ जुस्सो तारियो,",
            "लोकी निवारियो, सामी ॾिसणु ॾेह जो।",
        ],
        "lines_roman": [
            "mahabati māriyo, gaibī golo ghara meṁ,",
            "alaītī lālu lahī kare, jīu jusso tāriyo,",
            "lokī nivāriyo, sāmī ɗisaṇu ɗeha jo.",
        ],
        "hi": [
            "प्रेम ने भीतर ही भीतर गुप्त बाण का प्रहार कर दिया,",
            "उस अनोखे लाल को पाकर उसने आत्मा और देह दोनों को तार दिया।",
            "सामी कहते हैं, उसने संसार की झूठी दृष्टि को झाड़कर दूर कर दिया।",
        ],
        "en": [
            "Love struck home inside the house with an unseen arrow,",
            "Gaining that rare ruby, it saved both soul and frame.",
            "Sweeping away, says Saami, all worldly ways of seeing.",
        ],
        "poetic_hi": (
            "घर के भीतर प्रेम ने मारा गैबी बाण,\n"
            "पाकर अलौकिक लाल को तारे देह-प्राण;\n"
            "दुनिया वाली रीति-दृष्टि सब दी दूर बहाय—\n"
            "सामी अब निज देश का निर्मल रूप दिखाय।"
        ),
        "poetic_en": (
            "Love fired a hidden arrow straight inside the quiet breast,\n"
            "Winning that rare ruby, body and soul found blessed rest.\n"
            "Wiping clean, says Saami, the world's blinkered glance—\n"
            "Nothing lingers now to dim the native realm's expanse."
        ),
        "explanation_hi": "'गैबी गोलो' (गुप्त बाण) से आशय उस आकस्मिक अंतर्दृष्टि से है जो सांसारिक दृष्टि हटाकर आत्मा को तार देती है।",
        "explanation_en": "Love's unseen shot saves soul and body by clearing away worldly perception.",
    },
    {
        "uid": "saami_mahabbat_alif_072",
        "sloka_num": 72,
        "orig_sloka_num": 72,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 162,
        "pdf_page": 671,
        "variants_note": "Part 2 Mahabbat (Alif) #72",
        "lines_dev": [
            "जिनखे मति महब्बत, सामी ॾिनी सतगुरूअ,",
            "परची लधी तनि पूरिबी, को मन ॾिब दौलत,",
            "माणनि मौज मुक्ति जी, मेटी सभु ममत,",
            "रहनि मंझि जगत, सदा अलेपु आकास जान।",
        ],
        "lines_roman": [
            "jinakhe mati mahabbata, sāmī ɗinī satagurūa,",
            "paracī ladhī tani pūribī, ko mana ɗiba daulata,",
            "māṇani mauja mukti jī, meṭī sabhu mamata,",
            "rahani maṁjhi jagata, sadā alepu ākāsa jāna.",
        ],
        "hi": [
            "जिन्हें, सामी कहते हैं, सतगुरु ने प्रेम की शुद्ध बुद्धि दे दी,",
            "उन्होंने भीतर परखकर दिव्य धन का अक्षय खज़ाना पा लिया।",
            "सारी ममता मिटाकर वे मुक्ति की उमंग भोगते हैं,",
            "और जगत में रहते हुए भी आकाश की तरह सदा निर्लेप रहते हैं।",
        ],
        "en": [
            "Those blessed by the true Guru, says Saami, with loving mind,",
            "Discovered inside their hearts an ancient wealth divine.",
            "Erasing every claim of mine, they ride liberation's wave,",
            "Living amid the world forever untouched like the sky.",
        ],
        "poetic_hi": (
            "सद्गुरु से जिनको मिली प्रेम-बुद्धि की दात,\n"
            "पाया भीतर परख के दिव्य धन दिन-रात;\n"
            "सारी ममता मेटकर भोगें मुक्ति-तरंग—\n"
            "जग में रहें अलिप्त सदा, ज्यों निर्मल आकाश रंग।"
        ),
        "poetic_en": (
            "Whom the Guru graced with wisdom dipped in steady love,\n"
            "Found within their breast an ancient fortune from above.\n"
            "Wiping every trace of mine, they float in freedom's tide—\n"
            "Moving through the world unstained like skies open and wide."
        ),
        "explanation_hi": "प्रेम-मति ही सच्ची दिव्य दौलत है, जो ममता मिटाकर व्यक्ति को जगत में रहते हुए मुक्त रखती है।",
        "explanation_en": "Loving wisdom is the true fortune, freeing a soul to live in the world like spotless sky.",
    },
]
