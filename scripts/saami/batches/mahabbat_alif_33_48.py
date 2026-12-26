#!/usr/bin/env python3
"""Batch 5.9m1: Mahabbat (Alif) #33-48 (san_0570.pdf pp.658-663, book pp.149-154, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4).
15 visually proofed slokas; #42 (p.661) deferred cleanly for Phase 6.1 secondary-witness check
due to washed-out opening words on L1 & L2 (also marked absent in Kauromal).
Highlights include the upper palace of love (#33), yearning's flagon (#34),
mixed-grain 'missi' bread (#40), and Light's palace (#45).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 149,
        "pdf_page": 658,
        "variants_note": "Part 2 Mahabbat (Alif) #33; 3-line sloka",
        "lines_dev": [
            "महब्बत जी माड़ी, लधी जंहिं लोड़े करे,",
            "लॻी तंहिंखे इश्क जी, तमा री लाड़ी,",
            "ॾिसी ॾिहाड़ी, सामी सुपीरिनि खे।",
        ],
        "lines_roman": [
            "mahabbata jī māṛī, ladhī jaṁhiṁ loṛe kare,",
            "laɠī taṁhiṁkhe iśka jī, tamā rī lāṛī,",
            "ɗisī ɗihāṛī, sāmī supīrini khe.",
        ],
        "hi": [
            "जिसने सच्ची खोज करके प्रेम की ऊँची अट्टालिका (माड़ी) पा ली,",
            "उसे बिना किसी लोभ या लालच के इश्क़ की सच्ची लगन लग गई।",
            "सामी कहते हैं, वह प्रतिदिन अपने सुंदर प्रियतम का दर्शन पाता है।",
        ],
        "en": [
            "Whoever searched and found the upper loft of love,",
            "Felt longing's bright bride-cord without a trace of greed.",
            "Day after day, says Saami, he beholds the lovely Beloved.",
        ],
        "poetic_hi": (
            "खोज लिया जिसने ऊँची प्रेम की वह अट्टार,\n"
            "बिना लोभ के लग गई इश्क़ की साँची तार;\n"
            "सामी नित दिन-रात अब देखत रूप अनूप—\n"
            "प्रीतम का दर्शन हुआ मिट गए दुख-विद्रूप।"
        ),
        "poetic_en": (
            "Whoever sought and climbed the lofty upper room of love,\n"
            "Received devotion's pull untouched by greed for gain above.\n"
            "Morning after morning, says Saami, clear and bright—\n"
            "He greets the lovely Friend standing manifest in sight."
        ),
        "explanation_hi": "'तमा री लाड़ी'—लालच-रहित लगन ही साधक को प्रेम के ऊँचे महल तक पहुँचाती है।",
        "explanation_en": "Longing free of greed lifts the seeker to love's loft and daily vision.",
    },
    {
        "uid": "saami_mahabbat_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 150,
        "pdf_page": 659,
        "variants_note": "fn.1 gaḍa-gaḍa thī (mixing/merging), fn.2 samūrī (entire); Part 2 Mahabbat (Alif) #34",
        "lines_dev": [
            "महबूबनि मुकी, शीशी शौक़ शराब जी,",
            "सामी पीतो साध संगि, कहिं पियासे भलकी,",
            "कटी सटियाईं सिर तों, अविद्या बंद अखी,",
            "झुकी मंझि झुकी, माणे दौर दरस जा।",
        ],
        "lines_roman": [
            "mahabūbani mukī, śīśī śauqa śarāba jī,",
            "sāmī pīto sādha saṁgi, kahiṁ piyāse bhalakī,",
            "kaṭī saṭiyāīṁ sira toṁ, avidyā baṁda akhī,",
            "jhukī maṁjhi jhukī, māṇe daura darasa jā.",
        ],
        "hi": [
            "प्रियतम ने स्वयं अनुराग की मदिरा की बोतल भेज दी,",
            "सामी कहते हैं, किसी प्यासे साधक ने साधु-संग में मिलकर उसे पी लिया।",
            "उसने अपने सिर से अविद्या की सारी बँधी गाँठें काट फेंकीं,",
            "और अंतरंग झुकाव में लीन होकर दर्शन की लहरें भोगता है।",
        ],
        "en": [
            "The Beloved sent out a crystal flagon of yearning's wine,",
            "Drunk in saints' good company, says Saami, by a thirsty soul.",
            "Slicing ignorance's knot completely off his head—",
            "Bowing ever deeper inward, he savors rounds of sight.",
        ],
        "poetic_hi": (
            "प्रीतम ने भेजी शीशी शौक़-शराब भरी,\n"
            "सामी किसी प्यासे ने साधू-संग पान करी;\n"
            "काट डाली सिर से अविद्या की सब गाँठ—\n"
            "झुक-झुक भीतर भोगे दरस-दौर की बाट।"
        ),
        "poetic_en": (
            "The Beloved sent a flask brimming full with yearning's wine,\n"
            "Drunk deeply by a thirsty guest inside the saints' warm shrine.\n"
            "He sliced illusion's tight-wound cord cleanly from his brow—\n"
            "Bowing deeper into grace, drinking vision now."
        ),
        "explanation_hi": "'शीशी शौक़ शराब जी'—प्यास और सत्संग मिलते ही अविद्या की गाँठ कट जाती है और दर्शन प्राप्त होता है।",
        "explanation_en": "Thirst in saints' company drinks grace's wine and cuts illusion's knot clean.",
    },
    {
        "uid": "saami_mahabbat_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 150,
        "pdf_page": 659,
        "variants_note": "Part 2 Mahabbat (Alif) #35; 5-line sloka",
        "lines_dev": [
            "महबती मुमताजु, सच्चो रखनि सचु सां,",
            "कूड़ो कूड़ो मुंहुं मूं, कॾनि कीन आवाजु,",
            "पूरणु जाणी बीअ खे, माणनि अलइह राजु,",
            "सदा बे-मुहताजु, सामी रहनि सुहाग में।",
        ],
        "lines_roman": [
            "mahabatī mumutāju, sacco rakhani sacu sāṁ,",
            "kūṛo kūṛo muṁhuṁ mūṁ, kaɗani kīna āvāju,",
            "pūraṇu jāṇī bīa khe, māṇani alaiha rāju,",
            "sadā be-muhatāju, sāmī rahani suhāga meṁ.",
        ],
        "hi": [
            "श्रेष्ठ प्रेमी जन सत्य के साथ सदा सच्चाई का व्यवहार रखते हैं,",
            "अपने मुँह से वे कभी भी झूठा शब्द या बनावट नहीं निकालते।",
            "अन्य सबके भीतर भी पूर्ण प्रभु को जानकर वे अलौकिक राज्य भोगते हैं,",
            "और किसी के मोहताज न रहकर, सामी कहते हैं, अखंड सुहाग में बसते हैं।",
        ],
        "en": [
            "Noble lovers keep straight honesty pledged unto the Truth,",
            "Never letting false pretense escape their truthful lips.",
            "Knowing every other as the Whole, they rule an unearthly realm—",
            "Indebted to no one, says Saami, safe in blessed grace.",
        ],
        "poetic_hi": (
            "श्रेष्ठ प्रेमी रखते हैं सच के साथ ही सच-रीत,\n"
            "मुँह से कभी न बोलें झूठी वाणी विपरीत;\n"
            "सबमें पूर्ण जानकर भोगें अनोखा राज—\n"
            "सामी बे-मुहताज रहें पहने सुहाग-ताज।"
        ),
        "poetic_en": (
            "Chosen lovers keep their pledge square with living Truth,\n"
            "Never letting hollow claims slip from a candid mouth.\n"
            "Seeing all as Whole, they reign without a mortal crown—\n"
            "Owing nothing anywhere, says Saami, blessed down."
        ),
        "explanation_hi": "'सदा बे-मुहताजु'—झूठ त्यागकर सबमें पूर्ण प्रभु देखने से सच्ची आत्म-निर्भरता और सुहाग मिलता है।",
        "explanation_en": "Truthfulness and equal sight grant sovereign freedom beyond any dependence.",
    },
    {
        "uid": "saami_mahabbat_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 150,
        "pdf_page": 659,
        "variants_note": "fn.3 sūrākhu/ṭuṁgu (piercing hole); Part 2 Mahabbat (Alif) #36",
        "lines_dev": [
            "महबती मुशताक़, रोअनि रतु अखिन मूं,",
            "दाल्हूं कनि दरद सां, फटिया इश्क फिराक,",
            "सजण तुंहिंजी सिक किया, लूं लूं मंझि सूराख,",
            "विहु न थिए वाक, सुतह मिली सामी चए।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, roani ratu akhina mūṁ,",
            "dālhūṁ kani darada sāṁ, phaṭiyā iśka phirāka,",
            "sajaṇa tuṁhiṁjī sika kiyā, lūṁ lūṁ maṁjhi sūrākha,",
            "vihu na thie vāka, sutaha milī sāmī cae.",
        ],
        "hi": [
            "उत्कट प्रेमी अपनी आँखों से खून के आँसू बहाते हैं,",
            "प्रेम-विरह से घायल होकर वे पीड़ा भरी पुकारें करते हैं।",
            "हे सजन, तेरी चाहत ने मेरे रोम-रोम में छेद कर दिए हैं—",
            "सामी कहते हैं, कोई जहर या बाधा न रहे, बस स्वतः ही तुझसे मिलन हो जाए।",
        ],
        "en": [
            "Eager lovers shed hot crimson tears straight from their eyes,",
            "Crying out in tenderness, pierced by longing's wound.",
            "Friend, desire for You has bored a hole through every pore—",
            "Let no venom linger, says Saami, grant spontaneous union.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी रोएं रत-अश्रु नयन-द्वार,\n"
            "विरह-दर्द की दाह में लगाएं करुण पुकार;\n"
            "सजन तेरी लगन ने छेदा हर एक रोम—\n"
            "सामी विष दूर हटे मिले सहज निज ठौर।"
        ),
        "poetic_en": (
            "Longing lovers drop hot crimson tears along the cheek,\n"
            "Calling out through separation's ache too keen to speak.\n"
            "Friend, Your pull has pierced a hole clean through my every pore—\n"
            "Clear away all bitterness and open straight the door."
        ),
        "explanation_hi": "'लूं लूं मंझि सूराख'—गहन विरह से पूरा अस्तित्व पारदर्शी होकर स्वतः मिलन के लिए खुल जाता है।",
        "explanation_en": "Being pierced in every pore hollows out ego to invite effortless union.",
    },
    {
        "uid": "saami_mahabbat_alif_037",
        "sloka_num": 37,
        "orig_sloka_num": 37,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 151,
        "pdf_page": 660,
        "variants_note": "Part 2 Mahabbat (Alif) #37; direct prayer to Beloved",
        "lines_dev": [
            "महब्बत मुहिंजो मनु, तुंहिंजी सिक सोग्हो कियो,",
            "लूंअ लूंअ मंझि लगो रहियो, तकि तुंहिंजो तनु,",
            "पुछी पुकारी सदु करे, बुधी सभु वचनु,",
            "दुखीय खे दरसनु, सुतह ॾे सामी चए।",
        ],
        "lines_roman": [
            "mahabbata muhiṁjo manu, tuṁhiṁjī sika sogho kiyo,",
            "lūṁa lūṁa maṁjhi lago rahiyo, taki tuṁhiṁjo tanu,",
            "puchī pukārī sadu kare, budhī sabhu vacanu,",
            "dukhīya khe darasanu, sutaha ɗe sāmī cae.",
        ],
        "hi": [
            "हे प्रिय, तेरी चाहत ने प्रेम में मेरे मन को मज़बूती से बाँध लिया है,",
            "मेरा रोम-रोम तेरे ही दर्शन की टकटकी लगाए बैठा है।",
            "मैं पुकार-पुकार कर तेरा ही वचन सुनने को व्याकुल हूँ—",
            "सामी कहते हैं, इस दुखी विरहिणी को स्वतः आकर अपना दर्शन दे दो।",
        ],
        "en": [
            "Beloved, longing for You has gripped my heart tightly in love,",
            "Every pore stays fastened gazing toward Your radiant form.",
            "Calling out aloud, waiting only to hear Your word—",
            "Grant this aching soul Your sight freely, pleads Saami.",
        ],
        "poetic_hi": (
            "तेरी लगन ने मेरा मन बांध लिया भरपूर,\n"
            "रोम-रोम में बसा तेरा दर्शन-रूपी नूर;\n"
            "पुकार सुन ले आर्त की, बोल मीठे वैन—\n"
            "दुखी हिया को सामी सहज दर्शन देकर चैन।"
        ),
        "poetic_en": (
            "Your pull has bound my restless heart securely in its grace,\n"
            "Every pore stays watching steadily for Your shining face.\n"
            "Hear this pleading cry and speak a word to lift the pain—\n"
            "Grant the aching soul Your sight freely as summer rain."
        ),
        "explanation_hi": "यह सीधी विनती है जिसमें सामी भक्त की व्याकुलता और निःशर्त कृपा की प्रतीक्षा को स्वर देते हैं।",
        "explanation_en": "A rare direct prayer voicing pure longing awaiting unforced grace.",
    },
    {
        "uid": "saami_mahabbat_alif_038",
        "sloka_num": 38,
        "orig_sloka_num": 38,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 151,
        "pdf_page": 660,
        "variants_note": "Part 2 Mahabbat (Alif) #38; companion to #39 & Be #16",
        "lines_dev": [
            "महबती मुशताक़, पासे थियनि न बीअ कों,",
            "कियाऊं कलप कॾी करे, अखिन में ओताक,",
            "सामी सिक सचीअ सां, परचिया रहनि पाकु,",
            "बोलिनि बेहद वाक, ऐनि अबेदु अलइती।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, pāse thiyani na bīa koṁ,",
            "kiyāūṁ kalapa kaɗī kare, akhina meṁ otāka,",
            "sāmī sika sacīa sāṁ, paraciyā rahani pāku,",
            "bolini behada vāka, aini abedu alaitī.",
        ],
        "hi": [
            "उत्कट प्रेमी कभी किसी दूसरे की ओर नहीं मुड़ते,",
            "कल्पना को निकाल फेंककर उन्होंने अपनी ही आँखों में प्रभु का डेरा बना लिया।",
            "सामी कहते हैं, सच्ची लगन से वे निर्मल और संतुष्ट रहते हैं,",
            "और प्रत्यक्ष अद्वैत एवं असीम वाणी बोलते हैं।",
        ],
        "en": [
            "Ardent lovers never step aside toward another,",
            "Clearing fantasy out, they pitched His tent right in their eyes.",
            "Clean and reconciled through honest longing, says Saami—",
            "They utter boundless words of direct non-duality.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी जाएं न दूजी किसी ठौर,\n"
            "कल्पना त्याग आँखों में बनाया प्रीतम-मौर;\n"
            "सच्ची लगन से पाक रहें सामी हरदम धीर—\n"
            "बोलें बेहद-अबेद वाणी अनोखी और गंभीर।"
        ),
        "poetic_en": (
            "Ardent lovers never turn away to chase another face,\n"
            "Clearing daydream clutter, they pitched camp in eye's own space.\n"
            "Pure and steady through true longing, says Saami, they shine—\n"
            "Speaking rare unbounded speech of oneness clean and fine."
        ),
        "explanation_hi": "'अखिन में ओताक'—प्रियतम को दूर नहीं, अपनी ही दृष्टि के भीतर बसाने का अनूठा चित्र।",
        "explanation_en": "Pitching the Beloved's tent right inside one's eyes turns sight itself into sanctuary.",
    },
    {
        "uid": "saami_mahabbat_alif_039",
        "sloka_num": 39,
        "orig_sloka_num": 39,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 151,
        "pdf_page": 660,
        "variants_note": "Part 2 Mahabbat (Alif) #39; companion to #38",
        "lines_dev": [
            "महबती मुशताक़, लिखिनि चुमिनि कीनकी,",
            "पाणी वेहना प्रेम सां, अखिन मंझि ओताक,",
            "सदा सुपीरिनि सां, परचिया रहनि पाकु,",
            "बाणिया बोलिनि वाक, दरद भरिया दीदार जा।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, likhini cumini kīnakī,",
            "pāṇī vehanā prema sāṁ, akhina maṁjhi otāka,",
            "sadā supīrini sāṁ, paraciyā rahani pāku,",
            "bāṇiyā bolini vāka, darada bhariyā dīdāra jā.",
        ],
        "hi": [
            "उत्कट प्रेमी दुनियादारी की बातें लिखते-चूमते नहीं फिरते,",
            "प्रेम सहित बैठकर वे अपनी आँखों के भीतर ही डेरा डाल देते हैं।",
            "सदैव सुंदर प्रियतम से जुड़कर वे निर्मल और शांत रहते हैं,",
            "और केवल दर्शन के दर्द से भरे हुए वचन बोलते हैं।",
        ],
        "en": [
            "Yearning lovers chase no letters or empty worldly praise,",
            "Settling in love, they pitch His chamber right inside their eyes.",
            "Always joined to the Lovely One, pure and reconciled—",
            "They speak only aching words brimming with desire to see.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी न रखें जग-पत्रों की आस,\n"
            "प्रेम सहित आँखों में सजाएं प्रीतम-आवास;\n"
            "पाक और प्रफुल्ल रहें सामी सदा हजूर—\n"
            "दर्द-भरे दीदार की वाणी बोलें भरपूर।"
        ),
        "poetic_en": (
            "Ardent lovers chase no worldly notes or empty kiss,\n"
            "Pitching camp inside their eyes in quiet loving bliss.\n"
            "Reconciled and spotless with the Friend through night and day—\n"
            "Every word they breathe aches softly for His open ray."
        ),
        "explanation_hi": "प्रेम के वचन कोरे शास्त्र नहीं, बल्कि प्रत्यक्ष दर्शन की तड़प से भीगी हुई वाणी होते हैं।",
        "explanation_en": "Real mystical speech carries the tender ache of sight rather than dry ink.",
    },
    {
        "uid": "saami_mahabbat_alif_040",
        "sloka_num": 40,
        "orig_sloka_num": 40,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 152,
        "pdf_page": 661,
        "variants_note": "fn.1 palaga, fn.2 harasaje (frightened), fn.3 missi roṭī (mixed bread holding every flavor); Part 2 Mahabbat (Alif) #40",
        "lines_dev": [
            "निर्मलु नीतु ॾिसी, धीरजु आयो दिल खे,",
            "जाॻी अविद्या नींद मूं, वइनी हियअ वसी,",
            "पासो करे वियो पांहिंजो, सामी हठु हरसी,",
            "महब्बत साणु मिस्सी, खाई रही खयाल में।",
        ],
        "lines_roman": [
            "niramalu nītu ɗisī, dhīraju āyo dila khe,",
            "jāɠī avidyā nīṁda mūṁ, vainī hiyaa vasī,",
            "pāso kare viyo pāṁhiṁjo, sāmī haṭhu harasī,",
            "mahabbata sāṇu missī, khāī rahī khayāla meṁ.",
        ],
        "hi": [
            "निर्मल आचरण और सत्य-पथ देखकर हृदय में गहरा धैर्य आ गया,",
            "अविद्या की नींद से जागकर अंतर्मन में वही बस गया।",
            "सामी कहते हैं, घबराकर पुराना हठ अपने आप किनारा कर गया,",
            "और अब आत्मा ध्यान में प्रेम के साथ हर स्वाद से भरी मिस्सी रोटी खाती है।",
        ],
        "en": [
            "Seeing spotless conduct, quiet steadiness filled the heart,",
            "Waking from illusion's sleep to settle deep inside.",
            "Stubborn pride, says Saami, took fright and stepped aside—",
            "Feeding thought on love's mixed bread containing every taste.",
        ],
        "poetic_hi": (
            "निर्मल नीत निहारते धीरज आया चित्त बीच,\n"
            "अविद्या-नींद से जागकर बसा हिया में सींच;\n"
            "सामी डर कर हठ गया हट अपने आप किनार—\n"
            "प्रेम-मिस्सी रोटी खा रही सब स्वादों का सार।"
        ),
        "poetic_en": (
            "Beholding spotless manners, courage calmed the trembling heart,\n"
            "Waking out of sleepy blindness, settling at its core.\n"
            "Stubbornness took fright, says Saami, slipping quietly off—\n"
            "Feasting now in thought on spiced bread holding every joy."
        ),
        "explanation_hi": "'मिस्सी रोटी' (सिंधी रसोई की सर्व-स्वादिष्ट रोटी)—प्रेम एक ऐसा भोजन है जिसमें ज्ञान, शांति और आनंद सब स्वाद हैं।",
        "explanation_en": "Sindhi 'missi' flatbread symbolizes love as one meal containing every spiritual flavor.",
    },
    {
        "uid": "saami_mahabbat_alif_041",
        "sloka_num": 41,
        "orig_sloka_num": 41,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 152,
        "pdf_page": 661,
        "variants_note": "fn.4 bahaṣa/mubāhaṣa (disputation); Part 2 Mahabbat (Alif) #41; 3-line sloka",
        "lines_dev": [
            "हली हठु छॾी, महबती मरम में,",
            "वाद वधाई लोप कनि, रखी पाणु झली,",
            "कहिंखे कीन सली, सामी सिक पिरिनि जी।",
        ],
        "lines_roman": [
            "halī haṭhu chaɗī, mahabatī marama meṁ,",
            "vāda vadhāī lopa kani, rakhī pāṇu jhalī,",
            "kahiṁkhe kīna salī, sāmī sika pirini jī.",
        ],
        "hi": [
            "हठ छोड़कर सच्चा प्रेमी गहरे मर्म की राह पर चलता है,",
            "स्वयं को संयमित रखकर वह वाद-विवाद और बहस को मिटा देता है।",
            "सामी कहते हैं, वह अपने प्रियतम की चाहत का भेद किसी पर जाहिर नहीं करता।",
        ],
        "en": [
            "Dropping stubborn pride, the lover walks love's hidden path,",
            "Restraining himself, he lets all noisy wrangling disappear.",
            "Never spilling aloud, says Saami, his longing for the Friend.",
        ],
        "poetic_hi": (
            "हठ छोड़कर मर्म-पथ चले प्रेमी गंभीर,\n"
            "आप को साध विवाद सब लोप किए अति धीर;\n"
            "सामी किसी से न कहे प्रीतम-लगन का भेद—\n"
            "भीतर ही संजोए रखे अमिट-मीठा खेद।"
        ),
        "poetic_en": (
            "Dropping stubbornness, the lover treads the secret lane,\n"
            "Holding back his tongue to let all wrangling slip away.\n"
            "Never boasting out aloud, says Saami, of his flame—\n"
            "Guarding quietly inside the Beloved's tender name."
        ),
        "explanation_hi": "सच्चा प्रेमी तर्क-वितर्क बढ़ाने के बजाय मौन संयम में अपनी चाहत को गुप्त रखता है।",
        "explanation_en": "True devotion shuns noisy debate and guards longing silently within.",
    },
    {
        "uid": "saami_mahabbat_alif_043",
        "sloka_num": 43,
        "orig_sloka_num": 43,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 153,
        "pdf_page": 662,
        "variants_note": "Part 2 Mahabbat (Alif) #43; #42 (p.661) deferred due to faded ink",
        "lines_dev": [
            "महबती मेहमानु, सदा जाणे पाण खे,",
            "ॾिसी कालु कुलहनि ते, रातियां ॾीहां साणु,",
            "रखे न रतीअ जेतरी, मन में ममता माणु,",
            "पाई पदु निरबाणु, सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "mahabatī mehamānu, sadā jāṇe pāṇa khe,",
            "ɗisī kālu kulahani te, rātiyāṁ ɗīhāṁ sāṇu,",
            "rakhe na ratīa jetarī, mana meṁ mamatā māṇu,",
            "pāī padu nirabāṇu, sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "सच्चा प्रेमी इस संसार में स्वयं को सदैव एक मेहमान ही जानता है,",
            "रात-दिन मृत्यु को अपने कंधे पर बैठा हुआ देखकर सजग रहता है।",
            "मन में वह रत्ती भर भी ममता या अभिमान नहीं रखता,",
            "और निर्वाण पद पाकर, सामी कहते हैं, सदैव शीतल रहता है।",
        ],
        "en": [
            "The lover always knows himself a passing guest on earth,",
            "Seeing Death perched on his shoulder every night and day.",
            "Harboring not a grain of pride or clinging in his heart—",
            "Reaching the cool nirvana seat, says Saami, calm he stays.",
        ],
        "poetic_hi": (
            "सदा मेहमान समझे आप को प्रेमी संसार,\n"
            "कंधे पर रात-दिन देखे काल का प्रहार;\n"
            "रत्ती भर भी मन में न रखे ममता-अभिमान—\n"
            "शीतल होकर सामी पा ले निर्वाण-निधान।"
        ),
        "poetic_en": (
            "He knows himself a brief wayfarer passing through the land,\n"
            "Seeing Death upon his shoulder ready close at hand.\n"
            "Not a speck of claiming swells inside his humble breast—\n"
            "Winning cool nirvana, says Saami, he sinks to rest."
        ),
        "explanation_hi": "कंधे पर काल की सजग स्मृति अभिमान गलाकर व्यक्ति को निर्वाण जैसी शीतलता देती है।",
        "explanation_en": "Keeping Death lightly in view melts pride into nirvana's calm coolness.",
    },
    {
        "uid": "saami_mahabbat_alif_044",
        "sloka_num": 44,
        "orig_sloka_num": 44,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 153,
        "pdf_page": 662,
        "variants_note": "Part 2 Mahabbat (Alif) #44; 3-line sloka",
        "lines_dev": [
            "महब्बत मुल्कु, जेतियो सभु जुगति सां,",
            "दुइअत कॾियाऊं दिल मूं, रखी सम सिदकु,",
            "अंदर बाहर हिकु, सामी ॾिसी सुपरी।",
        ],
        "lines_roman": [
            "mahabbata mulku, jetiyo sabhu jugati sāṁ,",
            "duiatu kaɗiyāūṁ dila mūṁ, rakhī sama sidaku,",
            "aṁdara bāhara hiku, sāmī ɗisī suparī.",
        ],
        "hi": [
            "प्रेमी ने विवेकपूर्ण युक्ति से संपूर्ण प्रेम-साम्राज्य जीत लिया,",
            "समता और सच्ची निष्ठा रखकर उसने दिल से द्वैत निकाल फेंका।",
            "सामी कहते हैं, अब वह भीतर और बाहर एक ही सुंदर प्रभु को देखता है।",
        ],
        "en": [
            "With skillful poise the lover won the entire realm of love,",
            "Clearing twoness from his heart through even honesty.",
            "Inside and out, says Saami, he sees the single Lovely One.",
        ],
        "poetic_hi": (
            "युगति से जीता जिसने सारा प्रेम-साम्राज्य,\n"
            "सम-निष्ठा रख दिल से निकाला द्वैत का राज;\n"
            "भीतर-बाहर एक ही सामी देखे सुंदर रूप—\n"
            "मिट गए सब भेदभाव हुआ आनंद अनूप।"
        ),
        "poetic_en": (
            "With steady tact the lover claimed the kingdom of pure love,\n"
            "Clearing twoness from the heart with even trust above.\n"
            "Inside and out alike, says Saami, clear before his sight—\n"
            "One single Lovely Presence shines uninterrupted bright."
        ),
        "explanation_hi": "सच्ची निष्ठा और समभाव से द्वैत हटता है और भीतर-बाहर एक ही रूप दिखने लगता है।",
        "explanation_en": "Even trust clears duality so One shines equally within and without.",
    },
    {
        "uid": "saami_mahabbat_alif_045",
        "sloka_num": 45,
        "orig_sloka_num": 45,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 153,
        "pdf_page": 662,
        "variants_note": "Part 2 Mahabbat (Alif) #45; 3-line sloka",
        "lines_dev": [
            "महब्बत मुल्कु, सामी सभु कियो पांहिंजो,",
            "रखियाईं गुर गिआन में, संसे री सिदकु,",
            "होमु ॾिनाईं हिकु, चढ़ही नूर महल ते।",
        ],
        "lines_roman": [
            "mahabbata mulku, sāmī sabhu kiyo pāṁhiṁjo,",
            "rakhiyāīṁ gura giāna meṁ, saṁse rī sidaku,",
            "homu ɗināīṁ hiku, caṛhī nūra mahala te.",
        ],
        "hi": [
            "प्रेमी ने, सामी कहते हैं, पूरे प्रेम-राज्य को अपना बना लिया,",
            "संशय छोड़कर उसने गुरु-ज्ञान में अडिग श्रद्धा रखी।",
            "अपने अहं की एक ही आहुति देकर वह ज्योति के महल पर चढ़ गया।",
        ],
        "en": [
            "The lover made the entire realm of love his own, says Saami,",
            "Holding doubt-free faith inside the wisdom of his Guru.",
            "Offering one pure sacrifice, he climbed the Palace of Light.",
        ],
        "poetic_hi": (
            "प्रेम-राज्य को सामी उसने अपना बना लिया,\n"
            "संशय छोड़ गुरु-ज्ञान में अचल विश्वास किया;\n"
            "एक ही आहुति दे चढ़ बैठा नूर-महल—\n"
            "मिट गया सब अंधेरा हुआ जीवन अति उज्ज्वल।"
        ),
        "poetic_en": (
            "He claimed love's country wholly as his native ground,\n"
            "Keeping doubt-free faith in Guru-lore serene and sound.\n"
            "Casting one true offering straight into the glowing fire—\n"
            "He climbed the Palace of Pure Light beyond all brief desire."
        ),
        "explanation_hi": "'नूर महल' (ज्योति-महल)—गुरु-ज्ञान पर अटूट विश्वास की आहुति से ही प्रकाश-लोक मिलता है।",
        "explanation_en": "Doubt-free faith in the Guru lifts the seeker straight into the Palace of Light.",
    },
    {
        "uid": "saami_mahabbat_alif_046",
        "sloka_num": 46,
        "orig_sloka_num": 46,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 154,
        "pdf_page": 663,
        "variants_note": "fn.1 saṁso (doubt); Part 2 Mahabbat (Alif) #46; 3-line sloka",
        "lines_dev": [
            "महबती मालदो, कॾे थी कीनकी,",
            "जंहिं जोड़े जीअ जुगति सां, अंतरि मुखि आन्दो,",
            "वस विस कों वांधो, सामी सदा रहे।",
        ],
        "lines_roman": [
            "mahabatī mālado, kaɗe thī kīnakī,",
            "jaṁhiṁ joṛe jīa jugati sāṁ, aṁtari mukhi āndo,",
            "vasa visa koṁ vāṁdho, sāmī sadā rahe.",
        ],
        "hi": [
            "प्रेम-धन से समृद्ध साधक बाहर से कुछ नहीं माँगता-निकालता,",
            "उसने विवेक की युक्ति से चित्त को भीतर की ओर मोड़ लिया है।",
            "सामी कहते हैं, वह सदा संशय और दुविधा से कोसों दूर रहता है।",
        ],
        "en": [
            "Rich in love, the lover asks no handouts from outside,",
            "Steadily steering his heart inward through skillful poise.",
            "Forever free of nagging doubt, says Saami, calm he dwells.",
        ],
        "poetic_hi": (
            "प्रेम-धनी किसी से कुछ भी माँगता नहीं बाहर,\n"
            "जुगति से मोड़ा मन अंतरमुख अपने भीतर;\n"
            "संशय-वसवसे से रहे सामी सदा ही दूर—\n"
            "निज संपदा में तृप्त हो भोगे सुख भरपूर।"
        ),
        "poetic_en": (
            "Wealthy in love, he gathers nothing vain from outer streets,\n"
            "Turning his spirit cleanly inward where quiet truth meets.\n"
            "Far beyond all nagging worry, says Saami, calm he rests—\n"
            "Free inside his own wealth where doubt never nests."
        ),
        "explanation_hi": "'महबती मालदो'—मन के अंतर्मुख होने से संशय समाप्त हो जाता है और सच्ची समृद्धि मिल जाती है।",
        "explanation_en": "Turning inward yields love's real wealth, placing the soul well beyond doubt.",
    },
    {
        "uid": "saami_mahabbat_alif_047",
        "sloka_num": 47,
        "orig_sloka_num": 47,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 154,
        "pdf_page": 663,
        "variants_note": "fn.1 variant 'vasvasa kāṁ' (Gi., Kr.); Part 2 Mahabbat (Alif) #47",
        "lines_dev": [
            "महबती मालदो, कॾे थी कीनकी,",
            "जंहिं मोड़े मन पौण खे, अंतरि मुखि आन्दो,",
            "सुतह लधाऊं सुन में, हरि धनु हेकलो,",
            "वेनो थी वालिदो, सामी चए संसार कों।",
        ],
        "lines_roman": [
            "mahabatī mālado, kaɗe thī kīnakī,",
            "jaṁhiṁ moṛe mana pauṇa khe, aṁtari mukhi āndo,",
            "sutaha ladhāūṁ suna meṁ, hari dhanu hekalo,",
            "veno thī vālido, sāmī cae saṁsāra koṁ.",
        ],
        "hi": [
            "प्रेम-धन से धनी साधक बाहर से कोई अपेक्षा नहीं रखता,",
            "जिसने अपने मन और प्राण-वायु को मोड़कर अंतर्मुख कर लिया।",
            "शून्य-समाधि में उसने स्वतः ही अद्वितीय हरि-धन पा लिया,",
            "और, सामी कहते हैं, वह संसार से निश्चिंत होकर विरक्त हो गया।",
        ],
        "en": [
            "Rich in love, the seeker craves no favors from outside,",
            "Turning both wandering mind and breath back inward to the source.",
            "Inside the silent Void he found God's single treasure waiting—",
            "Stepping lightly free, says Saami, from the busy world.",
        ],
        "poetic_hi": (
            "प्रेम-धनी न खोजे बाहर कोई झूठी आस,\n"
            "मन-पवन मोड़ अंतरमुख पाया निज निवास;\n"
            "शून्य में स्वतः मिल गया हरि-धन एक अनूप—\n"
            "सामी जग से मुक्त हो जीए शांत स्वरूप।"
        ),
        "poetic_en": (
            "Rich in love, he asks no favor from the passing mart,\n"
            "Guiding breath and wandering thought back home into the heart.\n"
            "Inside the quiet Void he found God's solitary gold—\n"
            "Stepping gently clear of noise, says Saami, free and bold."
        ),
        "explanation_hi": "'सुन में हरि धनु'—मन-प्राण को अंतर्मुख करते ही शून्य-शांति में सबसे बड़ा धन स्वतः प्राप्त होता है।",
        "explanation_en": "Turning mind and breath inward uncovers God's sole treasure inside silent stillness.",
    },
    {
        "uid": "saami_mahabbat_alif_048",
        "sloka_num": 48,
        "orig_sloka_num": 48,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 154,
        "pdf_page": 663,
        "variants_note": "fn.2 āzādu (free), fn.2 variant 'sāṁ' (Ko.); Part 2 Mahabbat (Alif) #48",
        "lines_dev": [
            "महबती मुकतो, कोड़िनि में को हिकड़ो,",
            "जंहिंखे ॾिनो सतगुरूअ, परची प्रेम पतो,",
            "बियो सामी जाणे कोनको, मन में मतिर मतो,",
            "रहे रंगि रतो, सदा सुपीरिनि जे।",
        ],
        "lines_roman": [
            "mahabatī mukato, koṛini meṁ ko hikaṛo,",
            "jaṁhiṁkhe ɗino satagurūa, paracī prema pato,",
            "biyo sāmī jāṇe konako, mana meṁ matira mato,",
            "rahe raṁgi rato, sadā supīrini je.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही मुक्त प्रेमी होता है,",
            "जिसे सतगुरु ने परखकर प्रेम का सच्चा पता थमा दिया।",
            "सामी कहते हैं, वह मन में किसी दूसरे का मत या पंथ नहीं जानता,",
            "बल्कि सदैव अपने सुंदर प्रियतम के रंग में रँगा रहता है।",
        ],
        "en": [
            "Out of ten million souls, scarcely one lover walks free,",
            "Handed love's true address directly by his Guru.",
            "Knowing no rival creed or scheme, says Saami, in his mind—",
            "Dyed forever rich and deep in the Beloved's hue.",
        ],
        "poetic_hi": (
            "करोड़ों में एक ही मुक्त प्रेमी मिल जाए,\n"
            "जिसे सतगुरु परख प्रेम का साँचा पता बताए;\n"
            "दूजा कोई मत न रखे मन के भीतर आज—\n"
            "सामी रँगा रहे सदा प्रीतम के रंग-राज।"
        ),
        "poetic_en": (
            "Out of ten million, rare is one who walks unbound and light,\n"
            "Given love's true dwelling place straight in the Guru's sight.\n"
            "No rival creed distracts his mind from what he holds so dear—\n"
            "Steeped forever in the hue of the Beloved near."
        ),
        "explanation_hi": "सतगुरु से प्रेम का सच्चा पता मिलने के बाद फिर किसी संकीर्ण मत-मतांतर की आवश्यकता नहीं रहती।",
        "explanation_en": "Once the Guru gives love's real address, sectarian rivalries fall silent.",
    },
]
