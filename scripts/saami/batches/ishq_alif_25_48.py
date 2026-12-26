#!/usr/bin/env python3
"""Batch 5.10b: Ishq (Alif) #25-48 (san_0570.pdf pp.703-710, book pp.194-201, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
24 visually proofed slokas; highlights include God in every person (#30),
ten doors & Ain-al-Haq (#34), four states of awareness (#39), papiha cry (#44),
realm-in-Master unity (#45), and transcending the five elements (#46-48).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ishq_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Ishq (Alif)",
        "book_page": 194,
        "pdf_page": 703,
        "variants_note": "fn.1 ghorī (intense), fn.2 āśā (hope); Part 2 Ishq (Alif) #25",
        "lines_dev": [
            "अठई पहर उदास, आशिक रहनि अंदर में,",
            "पसण काण पिरिनि जी, लूं लूं मरनि पियास,",
            "सामी चए संसार जी, पोरी रखनि न पास,",
            "थी खिलवती खास, मिलिया महबूबनि सां।",
        ],
        "lines_roman": [
            "aṭhaī pahara udāsa, āśika rahani aṁdara meṁ,",
            "pasaṇa kāṇa pirini jī, lūṁ lūṁ marani piyāsa,",
            "sāmī cae saṁsāra jī, porī rakhani na pāsa,",
            "thī khilavatī khāsa, miliyā mahabūbani sāṁ.",
        ],
        "hi": [
            "आठों पहर आशिक़ भीतर ही भीतर संसार से उदासीन रहते हैं,",
            "प्रियतम को देखने की प्यास में उनका रोम-रोम तड़पकर मिटता रहता है।",
            "सामी कहते हैं, वे जगत की कोई आशा या अपेक्षा अपने पास नहीं रखते,",
            "और विशेष एकांत-सहचर बनकर प्रियतम से मिल गए हैं।",
        ],
        "en": [
            "All eight watches lovers sit quietly withdrawn inside,",
            "Every pore dying of thirst just to glimpse the Beloved.",
            "Keeping not a crumb of worldly expectation near, says Saami—",
            "As intimate companions they merged straight with the Friend.",
        ],
        "poetic_hi": (
            "आठों पहर उदास रहें आशिक़ अंतर-धाम,\n"
            "रोम-रोम प्यासा मरे देखने को निज श्याम;\n"
            "सामी जग की आस कोई न पास धरें वे संत—\n"
            "खास एकांत-सखी बन मिल गए प्रिय अनंत।"
        ),
        "poetic_en": (
            "Through all eight watches lovers hold a quiet inward seat,\n"
            "Every pore dying of thirst just for one vision sweet.\n"
            "Holding not a shred of worldly wish beside the door—\n"
            "In rare companionship they joined the Friend forevermore."
        ),
        "explanation_hi": "संसार की आशा छोड़ते ही साधक प्रियतम का विशेष एकांत-सहचर ('खिलवती खास') बन जाता है।",
        "explanation_en": "Emptying worldly expectation welcomes the lover into God's intimate solitude.",
    },
    {
        "uid": "saami_ishq_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Ishq (Alif)",
        "book_page": 194,
        "pdf_page": 703,
        "variants_note": "Part 2 Ishq (Alif) #26",
        "lines_dev": [
            "रातियूं ॾींह रुअनि, आशिक काण अजीब जी,",
            "ॻाल्हि न सलिनि कहिंखे, पांहिंजो पाणु कुहनि,",
            "धारियो सिक सचीअ सां, अहड़ो हालु मथनि,",
            "अची मन ॾितनि, सामी चए मुंहुं सुपिरी।",
        ],
        "lines_roman": [
            "rātiyūṁ ɗīṁha ruani, āśika kāṇa ajība jī,",
            "ɠālhi na salini kahiṁkhe, pāṁhiṁjo pāṇu kuhani,",
            "dhāriyo sika sacīa sāṁ, ahaṛo hālu mathani,",
            "acī mana ɗitani, sāmī cae muṁhuṁ supirī.",
        ],
        "hi": [
            "उस अद्भुत प्रभु के लिए आशिक़ रात-दिन रोते रहते हैं,",
            "वे अपना भेद किसी को नहीं बताते, चुपचाप अपने अहं को काटते रहते हैं।",
            "सच्ची चाहत के साथ उन्होंने ऐसी दशा धारण की है—",
            "सामी कहते हैं, अब स्वयं सुंदर प्रियतम उनके मन में आकर मुखड़ा दिखा देते हैं।",
        ],
        "en": [
            "Day and night true lovers weep for the wondrous One,",
            "Telling nobody their secret while silently slaying ego.",
            "Carrying steady longing through this tender inward trial—",
            "The Lovely One Himself, says Saami, steps into their view.",
        ],
        "poetic_hi": (
            "रात-दिन रोएं आशिक़ अद्भुत प्रभु के लिए,\n"
            "कहें न भेद किसी से खुद अपने आप को हिए;\n"
            "सच्ची चाहत संग सहें मौन विरह की बात—\n"
            "सामी मन आ सुपिरी दे जाएं दरस साक्षात।"
        ),
        "poetic_en": (
            "Nights and days real lovers weep for the Wondrous One unseen,\n"
            "Hushing their secret softly while paring pride down clean.\n"
            "Bearing longing faithfully beneath that quiet weight—\n"
            "The Lovely Friend Himself steps up right inside the gate."
        ),
        "explanation_hi": "मौन समर्पण और गुप्त विरह से प्रसन्न होकर स्वयं प्रियतम मन में दर्शन दे देते हैं।",
        "explanation_en": "Guarding longing silently while slaying ego draws the Beloved straight to view.",
    },
    {
        "uid": "saami_ishq_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Ishq (Alif)",
        "book_page": 194,
        "pdf_page": 703,
        "variants_note": "Part 2 Ishq (Alif) #27; 3-line sloka",
        "lines_dev": [
            "आशिक अॾ मुआ, सदा तोड़नि तन में,",
            "जिन खे सिक सचीअ जा, अहड़ा फत हुआ,",
            "दरसन जी दुआ, सामी घुरनि सभु कोन।",
        ],
        "lines_roman": [
            "āśika aɗa muā, sadā toṛani tana meṁ,",
            "jina khe sika sacīa jā, ahaṛā phata huā,",
            "darasana jī duā, sāmī ghurani sabhu kona.",
        ],
        "hi": [
            "विरह में अधमरे आशिक़ अपने ही तन में सदा तड़पते रहते हैं,",
            "सच्ची चाहत ने उन्हें भीतर से ऐसा गहरा घायल कर दिया है।",
            "सामी कहते हैं, वे सब ओर से बस एक ही प्रार्थना माँगते हैं—प्रियतम का दर्शन!",
        ],
        "en": [
            "Half-dead from yearning, lovers ache steadily inside their frames,",
            "So deep are the wounds carved by sincere longing.",
            "Their sole prayer everywhere, says Saami, is simply to behold Him.",
        ],
        "poetic_hi": (
            "अधमरे आशिक़ सदा तन में तड़पते जाएं,\n"
            "सच्ची चाहत के लगे घाव जो न मिट पाएं;\n"
            "सामी सबसे बस एक ही मांगें नित्य दुआ—\n"
            "मिल जाए दरस प्रीतम का जीवन धन्य हुआ।"
        ),
        "poetic_en": (
            "Half-spent from longing, lovers throb steadily within,\n"
            "Bearing tender wounds where sincere desire has been.\n"
            "One single prayer rises plain from every corner round—\n"
            "Only grant the vision where the Beloved's face is found."
        ),
        "explanation_hi": "आशिक़ की केवल एक ही दुआ होती है—स्वर्ग या धन नहीं, बस प्रियतम का प्रत्यक्ष दर्शन।",
        "explanation_en": "True longing asks neither wealth nor paradise—only the single grace of sight.",
    },
    {
        "uid": "saami_ishq_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Ishq (Alif)",
        "book_page": 195,
        "pdf_page": 704,
        "variants_note": "Part 2 Ishq (Alif) #28",
        "lines_dev": [
            "आशिक कनि अरजु, सदा सिक सचीअ सां,",
            "दरसनु दरदवंदनि खे, ॾे नारायण निजु,",
            "अविद्या उंधे न रहे, ॾिसी साकी सिजु,",
            "सड़ी वञे बीजु, सामी चए संसार जो।",
        ],
        "lines_roman": [
            "āśika kani araju, sadā sika sacīa sāṁ,",
            "darasanu daradavaṁdani khe, ɗe nārāyaṇa niju,",
            "avidyā uṁdhe na rahe, ɗisī sākī siju,",
            "saṛī vañe bīju, sāmī cae saṁsāra jo.",
        ],
        "hi": [
            "आशिक़ सच्ची चाहत के साथ सदा यही विनती करते हैं—",
            "हे नारायण, अपने दर्दभरे भक्तों को अपना निज दर्शन दे दो!",
            "साक्षी ज्ञान-सूर्य के दिखते ही अविद्या का अंधेरा टिक न पाए,",
            "और, सामी कहते हैं, संसार-चक्र का बीज ही जलकर भस्म हो जाए।",
        ],
        "en": [
            "Lovers offer one constant plea filled with sincere longing:",
            "Lord Narayana, grant Your aching devotees Your own direct sight!",
            "Seeing the witness-sun, ignorance's darkness can no longer stay—",
            "Burning up, says Saami, the very seed of worldly rebirth.",
        ],
        "poetic_hi": (
            "सच्ची लगन संग आशिक़ करें यही अरज़ आज,\n"
            "नारायण दरस दो इन दर्दभरे दास काज;\n"
            "साक्षी-सूरज देख मिटे अविद्या-अंधेरा घोर—\n"
            "संसार-बीज जल जाए सामी खुले अमर भोर।"
        ),
        "poetic_en": (
            "With honest longing lovers lift one simple constant prayer:\n"
            "Narayana, show Yourself to hurting hearts waiting right there!\n"
            "One glance at the witness-sun sends darkness running wide—\n"
            "Turning worldly rebirth's seed cleanly to ash inside."
        ),
        "explanation_hi": "'नारायण निज दरसन' और 'संसार जो बीजु'—दर्शन होते ही अज्ञान का बीज जलकर मोक्ष प्राप्त होता है।",
        "explanation_en": "Beholding the witness-sun scorches ignorance's seed beyond regrowth.",
    },
    {
        "uid": "saami_ishq_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Ishq (Alif)",
        "book_page": 195,
        "pdf_page": 704,
        "variants_note": "fn.1 aṁdara (within), variant 'saba (Gi.)' & 'jāṇī adana jāa (Ko.)'; Part 2 Ishq (Alif) #29",
        "lines_dev": [
            "ठकी पेई ताअ, अची दरि दोसनि जे,",
            "अखिन में आजिज़ खे, जानीअ ॾिनी जाअ,",
            "करे अरदास अदब सां, सामी बोली बाअ,",
            "पूरी प्रीत निभाअ, पासे थी न हिकु पलु।",
        ],
        "lines_roman": [
            "ṭhakī peī tāa, acī dari dosani je,",
            "akhina meṁ ājiza khe, jānīa ɗinī jāa,",
            "kare aradāsa adaba sāṁ, sāmī bolī bāa,",
            "pūrī prīta nibhāa, pāse thī na hiku palu.",
        ],
        "hi": [
            "थकी-हारी विरहिणी आकर मित्र के द्वार पर दंडवत गिर पड़ी,",
            "उस दीन सेवक को प्रियतम ने अपनी आँखों के भीतर स्थान दे दिया।",
            "विनम्रता से, सामी कहते हैं, वह वचन बोलकर अरदास करती है—",
            "अब पूरी प्रीति निभाना, एक पल के लिए भी दूर मत होना।",
        ],
        "en": [
            "Exhausted, she collapsed before the threshold of the Friend,",
            "And the Beloved sheltered that humble soul right inside His eyes.",
            "Speaking softly in reverence, says Saami, she whispers her plea:",
            "Keep this love unbroken—never step away a single blink.",
        ],
        "poetic_hi": (
            "थक-हारकर आ गिरी प्रीतम के निज द्वार,\n"
            "दीन जान जानी ने आँखों में दी ठौर अपार;\n"
            "अदब संग अरदास करे सामी सुनियो वैन—\n"
            "निभाना पूरी प्रीत को दूर न होना एक छन।"
        ),
        "poetic_en": (
            "Weary with searching, she fell quiet at the Friend's doorway,\n"
            "And inside His very eyes He let the humble one stay.\n"
            "Whispering softly in reverence, she begs one tender grace—\n"
            "Keep this love unbroken; never turn away Your face."
        ),
        "explanation_hi": "थककर समर्पित होते ही प्रियतम आँखों में स्थान देते हैं—यह भक्त की कोमलतम आर्त-पुकार है।",
        "explanation_en": "Total surrender at the door earns a home right inside the Beloved's own gaze.",
    },
    {
        "uid": "saami_ishq_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Ishq (Alif)",
        "book_page": 195,
        "pdf_page": 704,
        "variants_note": "Part 2 Ishq (Alif) #30; 3-line sloka",
        "lines_dev": [
            "ठकी पेई ताअ, ममत रही न मन में,",
            "जगतु ॾिनो जगदीस में, जगदीसु ॾिनो जग माहिं,",
            "ॻाल्हि चवण जी नाहिं, चवां कीएं ज़बान सां।",
        ],
        "lines_roman": [
            "ṭhakī peī tāa, mamata rahī na mana meṁ,",
            "jagatu ɗino jagadīsa meṁ, jagadīsu ɗino jaga māhiṁ,",
            "ɠālhi cavaṇa jī nāhiṁ, cavāṁ kīeṁ jabāna sāṁ.",
        ],
        "hi": [
            "दौड़-धूप से थककर गिरते ही मन में कोई ममता शेष न रही—",
            "उसने सारा जगत जगदीश में और जगदीश को पूरे जगत के कण-कण में देख लिया।",
            "यह बात शब्दों में कहने की नहीं है, भला ज़बान से इसे कैसे कहूँ?",
        ],
        "en": [
            "Exhausted into stillness, not a shred of clinging remained:",
            "She saw the world inside God, and God inside the world.",
            "This is beyond telling—how could a tongue possibly phrase it?",
        ],
        "poetic_hi": (
            "थक-कर शांत पड़ी तो मन की ममता गई समा,\n"
            "जग को देखा जगदीश में, जगदीश को जग मां;\n"
            "कहने की न रही बात अब कैसी बोलूं बैन—\n"
            "ज़बान से कैसे वर्णन हो जब मिल गया निज चैन।"
        ),
        "poetic_en": (
            "Collapsed into quiet surrender, clinging drained clean away:\n"
            "World shone inside the Lord, and Lord inside the world's clay.\n"
            "No tongue can map that sight or frame it neatly into prose—\n"
            "Words stop short at the silence where unbroken vision glows."
        ),
        "explanation_hi": "'जगतु जगदीस में, जगदीसु जग माहिं'—अद्वैत की यह परम अनुभूति वाणी से परे है।",
        "explanation_en": "World-in-God and God-in-world leaves human speech standing speechless in awe.",
    },
    {
        "uid": "saami_ishq_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Ishq (Alif)",
        "book_page": 196,
        "pdf_page": 705,
        "variants_note": "fn.1 vecārā/tiyāgī, fn.2 garami (heat), fn.3 sardi (cold); Part 2 Ishq (Alif) #31",
        "lines_dev": [
            "आशिक थिया अनीता, पसण काण पिरिनि जी,",
            "सहनि सदाईं सिर ते, दुख सुख उसन सीत,",
            "फटिया दरद फिराक जा, गावनि गैबी गीत,",
            "जीती पंज अजीत, सामी मिलिया सरूप सां।",
        ],
        "lines_roman": [
            "āśika thiyā anītā, pasaṇa kāṇa pirini jī,",
            "sahani sadāīṁ sira te, dukha sukha usana sīta,",
            "phaṭiyā darada phirāka jā, gāvani gaibī gīta,",
            "jītī paṁja ajīta, sāmī miliyā sarūpa sāṁ.",
        ],
        "hi": [
            "प्रियतम के दर्शन के लिए आशिक़ सबसे विरक्त और निष्काम हो गए,",
            "वे सदैव सिर पर दुःख-सुख, धूप और शीत को समभाव से सहते हैं।",
            "विरह-पीड़ा से बिंधे वे अलौकिक और अदृश्य गीत गाते हैं,",
            "और पाँचों अजेय विकारों को जीतकर, सामी कहते हैं, आत्म-स्वरूप से मिल गए।",
        ],
        "en": [
            "To see the Beloved, lovers grew fiercely detached and plain,",
            "Taking pain and ease, heat and winter alike upon their heads.",
            "Pierced by longing's ache, they sing songs from the unseen sky—",
            "Conquering the five unconquered foes, says Saami, they met the Form.",
        ],
        "poetic_hi": (
            "प्रीतम-दरस खातिर आशिक़ त्यागी हो गए धीर,\n"
            "दुख-सुख गरमी-सर्दी सहते सम हो एक गंभीर;\n"
            "विरह-दर्द में गाएं वे गैबी लोक के गीत—\n"
            "पाँचों अजेय विकार जीत सामी बने स्वरूपी मित्त।"
        ),
        "poetic_en": (
            "For sight of the Beloved, lovers shed all earthly claim,\n"
            "Bearing heat and frost, ease and ache, with spirits much the same.\n"
            "Wounded by longing, they hum quiet ballads from unseen skies—\n"
            "Mastering the five fierce foes, they greet the Form before their eyes."
        ),
        "explanation_hi": "शीत-उष्ण और सुख-दुःख सहने का धैर्य ही पाँचों अजेय विकारों को जीतकर स्व-स्वरूप तक ले जाता है।",
        "explanation_en": "Enduring heat and cold evenly masters the five fierce passions on the road to union.",
    },
    {
        "uid": "saami_ishq_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Ishq (Alif)",
        "book_page": 196,
        "pdf_page": 705,
        "variants_note": "Part 2 Ishq (Alif) #32; variant 'śoka (Ko.)'",
        "lines_dev": [
            "आशिक से चवनि, जे सूरी सहनि सिर ते,",
            "पांहिंजी हथिन पांहिंजी, लाहे खल ॾियनि,",
            "जीअण अचण मरण जो, संसो सोचु न कनि,",
            "सदा ग़र्क रहनि, सामी सार सरूप में।",
        ],
        "lines_roman": [
            "āśika se cavani, je sūrī sahani sira te,",
            "pāṁhiṁjī hathina pāṁhiṁjī, lāhe khala ɗiyani,",
            "jīaṇa acaṇa maraṇa jo, saṁso socu na kani,",
            "sadā garqa rahani, sāmī sāra sarūpa meṁ.",
        ],
        "hi": [
            "वे ही सच्चे आशिक़ कहलाते हैं जो शूली को भी सहर्ष सिर पर सहते हैं,",
            "अपने ही हाथों अपनी खाल (अहंकार की परत) उतारकर अर्पित कर देते हैं।",
            "आने-जाने और जीने-मरने का कोई संशय या शोक वे नहीं करते,",
            "सामी कहते हैं, वे सदैव सार-स्वरूप में डूबे रहते हैं।",
        ],
        "en": [
            "Only those are called lovers who take the gallows on their heads,",
            "Peeling off their own skin of pride with their own hands.",
            "Harboring no fret over coming, living, or dying—",
            "Forever, says Saami, they rest submerged in essential Being.",
        ],
        "poetic_hi": (
            "वही सच्चे आशिक़ कहलाएं जो सूली सिर पर सहें,\n"
            "निज हाथों निज खाल उतारकर अहं की भेंट करें;\n"
            "आना-जाना जीना-मरना कोई संशय न रख—\n"
            "सामी सार-स्वरूप में सदा डूबे रहें निशंक।"
        ),
        "poetic_en": (
            "Call only those true lovers who bear the gallows light,\n"
            "Peeling ego's skin away with willing hands in sight.\n"
            "Unbothered by arrival, life, or death's approaching tide—\n"
            "Forever drenched inside pure Being, says Saami, they abide."
        ),
        "explanation_hi": "'पांहिंजी हथिन खल लाहे ॾियनि'—अहं का आवरण किसी और से नहीं, अपने ही हाथों स्वेच्छा से उतारना पड़ता है।",
        "explanation_en": "Self-chosen shedding of ego's skin dissolves all fear of birth and death.",
    },
    {
        "uid": "saami_ishq_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Ishq (Alif)",
        "book_page": 196,
        "pdf_page": 705,
        "variants_note": "Part 2 Ishq (Alif) #33; 3-line sloka",
        "lines_dev": [
            "आशिकु सभु मञे, आज्ञा अजीबनि जी,",
            "सामी रहे सिक में, वचन कीन भजे,",
            "लोड़े सिरु वञे, त भी पेरु न वजे पोइते।",
        ],
        "lines_roman": [
            "āśiku sabhu mañe, ājñā ajībani jī,",
            "sāmī rahe sika meṁ, vacana kīna bhaje,",
            "loṛe siru vañe, ta bhī peru na vaje poite.",
        ],
        "hi": [
            "सच्चा आशिक़ उस अद्भुत प्रियतम की हर आज्ञा को सिर-माथे स्वीकार करता है,",
            "सामी कहते हैं, वह चाहत में टिका रहता है और दिए वचन से कभी नहीं भागता।",
            "चाहे खोज में सिर भी चला जाए, तो भी उसका कदम पीछे नहीं हटता।",
        ],
        "en": [
            "The lover bows willingly to every command of the Wondrous One,",
            "Staying constant in longing, says Saami, never breaking his word.",
            "Even if his head falls on the search, his foot never steps back.",
        ],
        "poetic_hi": (
            "आशिक़ माने सिर-माथे आज्ञा अद्भुत यार,\n"
            "सामी रहे लगन में वचन न तोड़े एक बार;\n"
            "खोज में चाहे शीश गिरे पीछे हटे न पांव—\n"
            "वही सच्चा प्रेमी पावे निज प्रीतम की छांव।"
        ),
        "poetic_en": (
            "Whatever the Wondrous One decrees, the lover calmly heeds,\n"
            "Keeping his promise firm in love through bitter turns and needs.\n"
            "Though searching cost him his own head, his heel won't turn around—\n"
            "Only such steady steps reach where the Beloved's peace is found."
        ),
        "explanation_hi": "'पेरु न वजे पोइते'—सच्चे आशिक़ का संकल्प प्राणों से भी बढ़कर अडिग होता है।",
        "explanation_en": "True resolve holds steady even if devotion costs the seeker's very head.",
    },
    {
        "uid": "saami_ishq_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Ishq (Alif)",
        "book_page": 197,
        "pdf_page": 706,
        "variants_note": "fn.1 fārighu/āzāda, fn.2 'māṁ uho haq āhiyāṁ', fn.3 Ten Doors (5 karma + 5 jnana indriyas), fn.4 sujāgu giyānī; Part 2 Ishq (Alif) #34",
        "lines_dev": [
            "आशिक जाणनि अकु, सामी सुख जहान जा,",
            "मिली थिया महबूब सां, फुरती कों फारिकु,",
            "बोलिनि बोलीअ बाहिरूं, लूं लूं ऐन अल-हकु,",
            "ॾहनि दरनि खे ढकु, ॾेई वेना हिकड़ो।",
        ],
        "lines_roman": [
            "āśika jāṇani aku, sāmī sukha jahāna jā,",
            "milī thiyā mahabūba sāṁ, phuratī koṁ phāriku,",
            "bolini bolīa bāhirūṁ, lūṁ lūṁ aina al-haqu,",
            "ɗahani darani khe ḍhaku, ɗeī venā hikaṛo.",
        ],
        "hi": [
            "आशिक़ संसार के सुखों को आक के कड़वे दूध जैसा समझते हैं, सामी कहते हैं,",
            "प्रियतम से मिलकर वे सब दौड़-धूप से पूरी तरह मुक्त हो गए।",
            "वे साधारण भाषा से बाहर रहकर रोम-रोम से 'मैं ही सत्य हूँ' (ऐन अल-हक़) बोलते हैं,",
            "और दसों इंद्रिय-द्वारों को ढँककर अद्वैत एकता में लीन होकर बैठ जाते हैं।",
        ],
        "en": [
            "Lovers know earthly thrills as bitter milkweed sap, says Saami,",
            "Merged with the Beloved, they rest free from frantic haste.",
            "Beyond ordinary words, every pore cries 'I am the Truth'—",
            "Closing all ten sense-doors, they settle into Oneness.",
        ],
        "poetic_hi": (
            "आशिक़ जानें जग-सुख सब आक-दूध समान,\n"
            "प्रीतम मिल सब दौड़-धूप से हो गए मुक्त महान;\n"
            "बोलें वाणी-परे रोम-रोम से 'ऐन अल-हक़' आज—\n"
            "दसों द्वार पर ढकना देकर बने अद्वैत-राज।"
        ),
        "poetic_en": (
            "Earthly pleasures taste like bitter milkweed to true love,\n"
            "Merged with the Friend, they drop all rush and claim the calm above.\n"
            "Past grammar's reach, their very pores proclaim 'I am the Truth'—\n"
            "Shutting the body's ten doors tight in solitary youth."
        ),
        "explanation_hi": "'ऐन अल-हकु' और 'दह दर' (पाँच कर्मेंद्रियाँ व पाँच ज्ञानेंद्रियाँ)—इंद्रियों को शांत करने पर ही अद्वैत ध्वनि गूँजती है।",
        "explanation_en": "Closing the ten sensory doors leaves every pore echoing the non-dual cry of Truth.",
    },
    {
        "uid": "saami_ishq_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Ishq (Alif)",
        "book_page": 197,
        "pdf_page": 706,
        "variants_note": "Part 2 Ishq (Alif) #35",
        "lines_dev": [
            "आशिक इश्क भरिया, मस्तु रहनि महराण में,",
            "सामी सुहाणिनि कीनकी, तन खे लोक चरिया,",
            "सियाणिनि सुजाणिनि जा, ॾिसी लूं तरिया,",
            "सुतह काज सरिया, सहीअ सिक वारनि जा।",
        ],
        "lines_roman": [
            "āśika iśka bhariyā, mastu rahani maharāṇa meṁ,",
            "sāmī suhāṇini kīnakī, tana khe loka cariyā,",
            "siyāṇini sujāṇini jā, ɗisī lūṁ tariyā,",
            "sutaha kāja sariyā, sahīa sika vārani jā.",
        ],
        "hi": [
            "प्रेम से भरे हुए आशिक़ महासागर में सदा मस्त रहते हैं,",
            "सामी कहते हैं, वे लोगों को नहीं भाते और जगत उन्हें पागल कहता है।",
            "उनके प्रेम-रंग को देखकर बड़े-बड़े चतुर और ज्ञानी भी दंग रह जाते हैं,",
            "सच्ची चाहत रखने वालों के सारे कार्य स्वतः ही सिद्ध हो जाते हैं।",
        ],
        "en": [
            "Brimming with love, lovers stay ecstatic in the boundless sea,",
            "Unpleasing to crowds, says Saami, who brand them fools and mad.",
            "Even the clever and learned pause stunned watching their grace—",
            "For all tasks ripen of themselves when longing rings sincere.",
        ],
        "poetic_hi": (
            "इश्क़-भरे आशिक़ सदा मस्त रहें महराण,\n"
            "जग को भले न भाएं, कहलाएं पागल-नादान;\n"
            "देख उनकी चाल सयाने-ज्ञानी सब रह गए दंग—\n"
            "सच्ची लगन वालों के काज खुद सधे निज रंग।"
        ),
        "poetic_en": (
            "Filled to the rim with love, they ride the ocean glad and free,\n"
            "Scorned by proper crowds as cracked and odd for all to see.\n"
            "Even shrewd scholars stall amazed watching their quiet poise—\n"
            "Tasks finish of themselves for hearts untouched by lesser noise."
        ),
        "explanation_hi": "संसार के लिए जो 'पगला' है, उसकी सच्ची लगन से सारे आध्यात्मिक कार्य स्वतः पूर्ण हो जाते हैं।",
        "explanation_en": "Called mad by crowds, sincerely yearning hearts watch every task resolve effortlessly.",
    },
    {
        "uid": "saami_ishq_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Ishq (Alif)",
        "book_page": 197,
        "pdf_page": 706,
        "variants_note": "Part 2 Ishq (Alif) #36",
        "lines_dev": [
            "आशिक अघाड़ो, कहिंखे कनि कीनकी,",
            "सामी ढकनि सभु खे, रखी लूं लाड़ो,",
            "मेटे वेना मन मूं, संसो ऐं साड़ो,",
            "जाणनि ॾिहाड़ो, मथे अते मौत जो।",
        ],
        "lines_roman": [
            "āśika aghāṛo, kahiṁkhe kani kīnakī,",
            "sāmī ḍhakani sabhu khe, rakhī lūṁ lāṛo,",
            "meṭe venā mana mūṁ, saṁso aiṁ sāṛo,",
            "jāṇani ɗihāṛo, mathe ate mauta jo.",
        ],
        "hi": [
            "सच्चे आशिक़ किसी के दोष उघाड़कर नहीं दिखाते,",
            "सामी कहते हैं, स्नेह और मर्यादा रखकर वे सबके अवगुण ढँक देते हैं।",
            "मन से संशय और ईर्ष्या-जलन को पूरी तरह मिटाकर बैठ जाते हैं,",
            "क्योंकि वे जानते हैं कि मृत्यु का दिन सदा सिर पर मँडरा रहा है।",
        ],
        "en": [
            "True lovers never expose another soul's flaws to the street,",
            "Gently veiling everyone's slips in tenderness, says Saami.",
            "Clearing doubt and burning envy cleanly from their minds—",
            "They stay aware that death's bright day hangs right above their heads.",
        ],
        "poetic_hi": (
            "आशिक़ कभी न उघाड़ें किसी के मन का दोष,\n"
            "सामी स्नेह रख ढंक देते सबका दुख-अफ़सोस;\n"
            "संशय-ईर्ष्या मन से मिटा बैठे सदा संभाल—\n"
            "जानें सिर पर खड़ा हुआ है मृत्यु का अटल काल।"
        ),
        "poetic_en": (
            "No lover drags a neighbor's faults out to the public glare,\n"
            "Quietly covering everyone's slips with tender care.\n"
            "Clearing doubt and bitter envy cleanly from the breast—\n"
            "They keep in mind how close death waits above the evening crest."
        ),
        "explanation_hi": "सिर पर काल की सजग स्मृति व्यक्ति को निंदा और ईर्ष्या से बचाकर क्षमाशील बनाती है।",
        "explanation_en": "Remembering mortality replaces fault-finding and envy with generous mercy.",
    },
    {
        "uid": "saami_ishq_alif_037",
        "sloka_num": 37,
        "orig_sloka_num": 37,
        "sub_section": "Ishq (Alif)",
        "book_page": 198,
        "pdf_page": 707,
        "variants_note": "Part 2 Ishq (Alif) #37; 3-line sloka",
        "lines_dev": [
            "आशिक थियनि न दूरि, पलक हिक पिरिनि कों,",
            "जाण वञाई पांहिंजी, हरदमु रहनि हजूरु,",
            "लाई वेना धूड़ि, मसतकि ते महबूब जी।",
        ],
        "lines_roman": [
            "āśika thiyani na dūri, palaka hika pirini koṁ,",
            "jāṇa vañāī pāṁhiṁjī, haradamu rahani hajūru,",
            "lāī venā dhūṛi, masataki te mahabūba jī.",
        ],
        "hi": [
            "सच्चे आशिक़ एक पल के लिए भी अपने प्रियतम से दूर नहीं होते,",
            "अपनी चतुरई भुलाकर वे हर साँस उसी के सन्मुख उपस्थित रहते हैं।",
            "अपने माथे पर प्रियतम के चरणों की धूल लगाकर वे निश्चिंत बैठे रहते हैं।",
        ],
        "en": [
            "Lovers never step away a single blink from the Beloved,",
            "Forgetting self-conceit, they stay present every breath.",
            "Settled in peace, rubbing dust of the Friend upon their brows.",
        ],
        "poetic_hi": (
            "एक पल भी दूर न हों आशिक़ प्रीतम-द्वार,\n"
            "चतुराई भुला हरदम रहें हजूर विचार;\n"
            "माथे पर धूल लगाकर निज प्रीतम के पाँव—\n"
            "सामी सदा विश्राम करें निज साजन की छाँव।"
        ),
        "poetic_en": (
            "Not for a blink do lovers stray away from the Beloved,\n"
            "Leaving clever claims behind, anchored in steady mood.\n"
            "With dust of the Friend's own pathway resting on their brows—\n"
            "They dwell in quiet constancy beneath His open boughs."
        ),
        "explanation_hi": "चतुरई त्यागकर चरण-धूलि माथे पर लगाने में अहंकारहीन निरंतर सान्निध्य का सौंदर्य है।",
        "explanation_en": "Wearing dust of the Beloved's path signals humble, uninterrupted presence.",
    },
    {
        "uid": "saami_ishq_alif_038",
        "sloka_num": 38,
        "orig_sloka_num": 38,
        "sub_section": "Ishq (Alif)",
        "book_page": 198,
        "pdf_page": 707,
        "variants_note": "Part 2 Ishq (Alif) #38; 3-line sloka",
        "lines_dev": [
            "आशिक रूप अनेक, धारिनि बाज़ीगर जान,",
            "मन में महबूबनि जी, हिक टिक रखनि टेक,",
            "वरतनि साणु विवेक, साक्षी थी सामी चए।",
        ],
        "lines_roman": [
            "āśika rūpa aneka, dhārini bājīgara jāna,",
            "mana meṁ mahabūbani jī, hika ṭika rakhani ṭeka,",
            "varatani sāṇu viveka, sākṣī thī sāmī cae.",
        ],
        "hi": [
            "आशिक़ एक कुशल बाज़ीगर की तरह संसार में अनेक रूप धारण कर विचरते हैं,",
            "पर मन के भीतर केवल प्रियतम की एकनिष्ठ टेक बनाए रखते हैं।",
            "सामी कहते हैं, वे साक्षी बनकर पूर्ण विवेक के साथ सबसे व्यवहार करते हैं।",
        ],
        "en": [
            "Like skilled jugglers, lovers wear many guises across the world,",
            "Yet keep one unwavering anchor fixed inside for the Beloved.",
            "Moving as witnesses, says Saami, they act with clean discernment.",
        ],
        "poetic_hi": (
            "बाज़ीगर-से रूप अनेक धरें आशिक़ संसार,\n"
            "पर भीतर एक ही टेक रखें प्रीतम का आधार;\n"
            "साक्षी बन विवेक संग करें सकल व्यवहार—\n"
            "सामी ऊपर खेल दिखे, भीतर एक ही सार।"
        ),
        "poetic_en": (
            "Like nimble stage-players, lovers shift across a hundred roles,\n"
            "While keeping one unbending pole inside their quiet souls.\n"
            "Walking as witnesses, says Saami, poised in crisp clear sight—\n"
            "Whatever mask the moment wears, the core stays single bright."
        ),
        "explanation_hi": "'बाज़ीगर जान'—बाहर विविध भूमिकाएँ निभाते हुए भीतर एकनिष्ठ साक्षी भाव ही सच्चा योग है।",
        "explanation_en": "Playing outer roles lightly while anchored in witness-awareness marks mature love.",
    },
    {
        "uid": "saami_ishq_alif_039",
        "sloka_num": 39,
        "orig_sloka_num": 39,
        "sub_section": "Ishq (Alif)",
        "book_page": 198,
        "pdf_page": 707,
        "variants_note": "fn.1 four states: jagrata, svapna, sushupti, turiya (sushupti/sukhmat); Part 2 Ishq (Alif) #39; 3-line sloka",
        "lines_dev": [
            "जंहिंखे इश्कु लॻो, अची अजीबनि जो,",
            "तंहिं मिली साध संगत सां, सामी पोलु पॻो,",
            "विकटी दूरि डगो, सुम्हियो सुखमत सेज ते।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe iśku laɠo, acī ajībani jo,",
            "taṁhiṁ milī sādha saṁgata sāṁ, sāmī polu paɠo,",
            "vikaṭī dūri ḍago, sumhiyo sukhamata seja te.",
        ],
        "hi": [
            "जिसे आकर उस अद्भुत प्रियतम का सच्चा इश्क़ लग गया,",
            "उसने साधु-संगत में जाकर, सामी कहते हैं, झूठा बाह्य पसारा खोलकर देख लिया।",
            "दुर्गम भय और छल को दूर हटाकर वह गहरी सुखद शांति-शय्या (सुषुप्ति-विश्राम) पर सो गया।",
        ],
        "en": [
            "Whoever caught the Wondrous One's arriving flame of love,",
            "Discovered with the saints, says Saami, how hollow appearances are.",
            "Tossing steep deceit aside, he slept on deep peace's couch.",
        ],
        "poetic_hi": (
            "जिसको लग गया इश्क़ अद्भुत प्रियतम का आज,\n"
            "संत-संग में खोल लिया सब खाली भ्रम का राज़;\n"
            "कठिन डर-छल दूर भगाए सामी शांति-अखेल—\n"
            "सुषुप्ति जैसी सुखद सेज पर पाया गहरा मेल।"
        ),
        "poetic_en": (
            "Once struck by love descending from the Wondrous One above,\n"
            "He saw through hollow show beside the saints' warm grove.\n"
            "Tossing jagged fear and guile far out beyond the door—\n"
            "He sank to sleep on peace's couch in stillness to the core."
        ),
        "explanation_hi": "'सुखमत सेज'—संपादकीय टिप्पणी के अनुसार सामी चार अवस्थाओं में से गहरी सुषुप्ति-तुल्य विश्रांति का संकेत करते हैं।",
        "explanation_en": "Editorial note highlights Saami's image of dreamless deep-sleep calm beyond worldly deceit.",
    },
    {
        "uid": "saami_ishq_alif_040",
        "sloka_num": 40,
        "orig_sloka_num": 40,
        "sub_section": "Ishq (Alif)",
        "book_page": 199,
        "pdf_page": 708,
        "variants_note": "Part 2 Ishq (Alif) #40",
        "lines_dev": [
            "जंहिंखे चड़हियो अमलु, अची इश्क अबेद जो,",
            "मिटियो तंहिंजे मन मूं, सामी सभु खललु,",
            "सुतह सिध सरूप कों, पासे थी न पलु,",
            "अठई पहर अचलु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe caṛhiyo amalu, acī iśka abeda jo,",
            "miṭiyo taṁhiṁje mana mūṁ, sāmī sabhu khalalu,",
            "sutaha sidha sarūpa koṁ, pāse thī na palu,",
            "aṭhaī pahara acalu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "जिस पर आकर अद्वैत इश्क़ का गहरा नशा (अमल) चढ़ गया,",
            "उसके मन से, सामी कहते हैं, सारी व्याकुलता और खलल मिट गए।",
            "अपने सीधे आत्म-स्वरूप से वह एक पल को भी इधर-उधर नहीं हटता,",
            "और आठों पहर अडिग रहकर अपने सहज हाल में स्थित रहता है।",
        ],
        "en": [
            "Over whom non-dual love's intoxication smoothly rose,",
            "Saw every glitch and disturbance vanish clean, says Saami.",
            "Never shifting one blink away from his direct true Form—",
            "All eight watches immovable, he rests inside his state.",
        ],
        "poetic_hi": (
            "चढ़ गया जिस पर अद्वैत इश्क़ का सच्चा अमल,\n"
            "मिट गए मन से सामी सभी संशय और खलल;\n"
            "सीधे निज स्वरूप से एक पल न होता दूर—\n"
            "आठों पहर अचल रहे निज हाल में भरपूर।"
        ),
        "poetic_en": (
            "When non-dual love ascends inside with steady, quiet power,\n"
            "Every wrinkle clears away inside that waking hour.\n"
            "Not a single blink apart from his direct true Form—\n"
            "Through all eight watches immovable, untouched by passing storm."
        ),
        "explanation_hi": "'खललु' (मन की अशांति) मिटते ही व्यक्ति आठों पहर स्व-स्वरूप में अचल टिक जाता है।",
        "explanation_en": "Once love clears inner static, awareness stays rock-steady all eight watches.",
    },
    {
        "uid": "saami_ishq_alif_041",
        "sloka_num": 41,
        "orig_sloka_num": 41,
        "sub_section": "Ishq (Alif)",
        "book_page": 199,
        "pdf_page": 708,
        "variants_note": "fn.1 vichoṭī (separation), variant 'sama (Ko.)'; Part 2 Ishq (Alif) #41; 3-line sloka",
        "lines_dev": [
            "जंहिंखे चड़हियो खुमारु, अची इश्क अबेद जो,",
            "सो सामी सुपीरिनि में, विथु न पाए वारु,",
            "सदाईं गुलज़ारु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe caṛhiyo khumāru, acī iśka abeda jo,",
            "so sāmī supīrini meṁ, vithu na pāe vāru,",
            "sadāīṁ gulajāru, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "जिस पर अद्वैत इश्क़ का मधुर खुमार चढ़ गया,",
            "सामी कहते हैं, वह अपने और प्रियतम के बीच बाल भर भी दूरी नहीं रखता।",
            "वह अपने सहज हाल में सदैव खिले हुए उद्यान (गुलज़ार) की तरह प्रसन्न रहता है।",
        ],
        "en": [
            "Whom non-dual love's sweet rapture has taken gently over,",
            "Leaves not a hair's-breadth gap, says Saami, with the Beloved.",
            "Forever blooming like a garden, calm inside his state.",
        ],
        "poetic_hi": (
            "जिस पर चढ़ गया खुमार अद्वैत इश्क़ अनूप,\n"
            "बाल भर भी दूरी न रखे संग प्रीतम-रूप;\n"
            "सदा गुलज़ार खिले रहे निज सहज हाल के संग—\n"
            "सामी कभी न मुरझाए वह प्रेम-बगिया रंग।"
        ),
        "poetic_en": (
            "Over whom non-dual love spreads its sweet and quiet glow,\n"
            "Leaves not a hair's space between himself and the One to know.\n"
            "Always fresh as a blooming garden anchored in his seat—\n"
            "No dry frost, says Saami, can touch that joy complete."
        ),
        "explanation_hi": "'गुलज़ारु'—अद्वैत प्रेम वियोग की दरार भरकर जीवन को सदैव खिले उपवन-सा बना देता है।",
        "explanation_en": "Closing separation's hair-line gap turns the lover's heart into a perpetual garden.",
    },
    {
        "uid": "saami_ishq_alif_042",
        "sloka_num": 42,
        "orig_sloka_num": 42,
        "sub_section": "Ishq (Alif)",
        "book_page": 199,
        "pdf_page": 708,
        "variants_note": "Part 2 Ishq (Alif) #42",
        "lines_dev": [
            "जंहिं कनी ॾिनी कनु, बुधी ॻाल्हि इश्क जी,",
            "सो सामी रिम झिम मेघ में, पसी थियो परसनु,",
            "दह दिस ॾिसी दोस जो, ॾिठो बिना दरसनु,",
            "मेटे सभु मनणु, चड़ही वेनो चोड़ोल में।",
        ],
        "lines_roman": [
            "jaṁhiṁ kanī ɗinī kanu, budhī ɠālhi iśka jī,",
            "so sāmī rima jhima megha meṁ, pasī thiyo parasanu,",
            "daha disa ɗisī dosa jo, ɗiṭho binā darasanu,",
            "meṭe sabhu manaṇu, caṛhī veno coṛola meṁ.",
        ],
        "hi": [
            "जिसने सचमुच कान लगाकर इश्क़ की बात सुन ली,",
            "वह, सामी कहते हैं, रिमझिम बरसते मेघ को देखकर अत्यंत प्रसन्न हो गया।",
            "दसों दिशाओं में प्रियतम का ही बिना प्रयास प्रत्यक्ष दर्शन करके,",
            "सारे अभिमान मिटाते हुए वह आनंद की शाही पालकी (चोड़ोल) में सवार हो गया।",
        ],
        "en": [
            "Whoever truly lent an ear and heard love's subtle word,",
            "Grew jubilant, says Saami, under gently falling rain.",
            "Sighting the Friend effortlessly through all ten directions—",
            "Wiping pride away, he mounted bliss's lofty palanquin.",
        ],
        "poetic_hi": (
            "कान लगाकर सुन लिया जिसने इश्क़-संदेश,\n"
            "रिमझिम मेघ निहारकर हुआ प्रसन्न विशेष;\n"
            "दसों दिशाओं सहज मिला प्रियतम-दरस अनूप—\n"
            "अहं मिटा चोड़ोल चढ़ा पाया अमर स्वरूप।"
        ),
        "poetic_en": (
            "Whoever truly tuned an ear to hear love's whispered call,\n"
            "Smiled bright beneath the gentle clouds where silver raindrops fall.\n"
            "Beholding the Beloved spread through every wind that blew—\n"
            "He dropped his pride to ride aloft on joy's high chair anew."
        ),
        "explanation_hi": "'रिम झिम मेघ' और 'दह दिस दरसनु'—प्रेम-श्रवण प्रकृति और दिशाओं को प्रियतम के दर्शन से भर देता है।",
        "explanation_en": "Really hearing love turns soft rain and all ten directions into open vision.",
    },
    {
        "uid": "saami_ishq_alif_043",
        "sloka_num": 43,
        "orig_sloka_num": 43,
        "sub_section": "Ishq (Alif)",
        "book_page": 200,
        "pdf_page": 709,
        "variants_note": "Part 2 Ishq (Alif) #43",
        "lines_dev": [
            "जंहिंखे ॾिसकारे, आशिक लत इश्क जी,",
            "तंहिं सामी सटी सिर तों, खुदी खुआरी,",
            "उतरी अखिन मूं, जा होश खुमारी,",
            "फिरे न भिखारी, थी दरि दरि कारण दोस जी।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe ɗisakāre, āśika lata iśka jī,",
            "taṁhiṁ sāmī saṭī sira toṁ, khudī khuārī,",
            "utarī akhina mūṁ, jā hośa khumārī,",
            "phire na bhikhārī, thī dari dari kāraṇa dosa jī.",
        ],
        "hi": [
            "जिस आशिक़ को प्रेम की लगन और झलक लग गई,",
            "उसने, सामी कहते हैं, अपने सिर से अहंकार की ज़िल्लत उतार फेंकी।",
            "आँखों से दुनियादारी के होश और दिखावे का नशा उतर गया—",
            "अब वह प्रियतम के कारण दर-दर भिखारी की तरह नहीं भटकता।",
        ],
        "en": [
            "Once love's bright flash and habit take hold inside a lover,",
            "He throws self-pride's humiliation cleanly off his head.",
            "Worldly calculation drains away right from his open eyes—",
            "No longer begging door to door, kept rich beside the Friend.",
        ],
        "poetic_hi": (
            "जिस आशिक़ को लग गई सच्ची इश्क़ की बान,\n"
            "सिर से फेंकी उतारकर खुद की झूठी शान;\n"
            "नैनों से उतरा जगत का नशा और गुमान—\n"
            "अब दर-दर भिखारी न फिरे पाए प्रीतम-मान।"
        ),
        "poetic_en": (
            "Once love's steady glimpse takes root inside an eager heart,\n"
            "The shame of stubborn self-conceit falls cleanly right apart.\n"
            "Earth's dizzy soberness dissolves behind his quiet eyes—\n"
            "No beggar wanders door to door beneath such royal skies."
        ),
        "explanation_hi": "सच्चा प्रेम व्यक्ति से अहंकार की दुर्दशा और दर-दर की याचना—दोनों समाप्त कर देता है।",
        "explanation_en": "Ditching ego's burden frees the lover from ever begging door to door again.",
    },
    {
        "uid": "saami_ishq_alif_044",
        "sloka_num": 44,
        "orig_sloka_num": 44,
        "sub_section": "Ishq (Alif)",
        "book_page": 200,
        "pdf_page": 709,
        "variants_note": "fn.1 loṛa (search/longing), variant 'jāṇa (Ko.)'; Part 2 Ishq (Alif) #44; 3-line sloka",
        "lines_dev": [
            "जंहिंखे पेई बाण, अची इश्क अबेद जी,",
            "मिटी तंहिंजे मन मूं, सामी चए सभ जाण,",
            "पीउ परची थियो पाण, त भी पीउ पीउ करे पपीह जान।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe peī bāṇa, acī iśka abeda jī,",
            "miṭī taṁhiṁje mana mūṁ, sāmī cae sabha jāṇa,",
            "pīu paracī thiyo pāṇa, ta bhī pīu pīu kare papīha jāna.",
        ],
        "hi": [
            "जिसे आकर अद्वैत इश्क़ की गहरी आदत (बाण) पड़ गई,",
            "उसके मन से, सामी कहते हैं, अपनी चतुरई और कोरी समझ मिट गई।",
            "चाहे प्रियतम स्वयं उसी के भीतर एकरूप हो गए, फिर भी वह पपीहे की तरह 'पीउ-पीउ' पुकारता रहता है।",
        ],
        "en": [
            "Whoever caught the steady habit of non-dual love,",
            "Erased all clever self-knowing cleanly from his mind.",
            "Even merged as the Beloved, he still cries 'Beloved!' like the rain-bird.",
        ],
        "poetic_hi": (
            "अद्वैत इश्क़ की जिसको लग गई साँची बान,\n"
            "मिट गई मन से सामी सारी कोरी जान;\n"
            "प्रीतम खुद ही बन गए फिर भी प्रीति अटूट—\n"
            "पपीहे-सा पीउ-पीउ रटे भाव न होता छूट।"
        ),
        "poetic_en": (
            "Once non-dual love becomes the quiet habit of the soul,\n"
            "Boasted smartness washes out to leave the mirror whole.\n"
            "Even fused inside the Friend, delight won't let it rest—\n"
            "Still calling 'Friend! Beloved!' like the rain-bird in the west."
        ),
        "explanation_hi": "'पपीह जान पीउ-पीउ'—अद्वैत मिलन के बाद भी प्रेम-रस के कारण प्रियतम का मधुर नाम स्वतः गूँजता रहता है।",
        "explanation_en": "Even after union, sweet habit keeps the rain-bird's call ringing playfully on the lips.",
    },
    {
        "uid": "saami_ishq_alif_045",
        "sloka_num": 45,
        "orig_sloka_num": 45,
        "sub_section": "Ishq (Alif)",
        "book_page": 200,
        "pdf_page": 709,
        "variants_note": "Part 2 Ishq (Alif) #45",
        "lines_dev": [
            "अबेदी आशिक, भेद छॾी परिपूरु थिया,",
            "परचे किया जन पांहिंजा, खिलवती खालिक,",
            "मुल्कु ॾिसनि मालिक में, मालकु मंझि मुल्का,",
            "तां भी रखनि सिक, सामी साध संगत जी।",
        ],
        "lines_roman": [
            "abedī āśika, bheda chaɗī paripūra thiyā,",
            "parace kiyā jana pāṁhiṁjā, khilavatī khālika,",
            "mulku ɗisani mālika meṁ, mālaku maṁjhi mulkā,",
            "tāṁ bhī rakhani sika, sāmī sādha saṁgata jī.",
        ],
        "hi": [
            "अद्वैत आशिक़ सारे भेदभाव छोड़कर पूर्णता को प्राप्त हो गए,",
            "प्रत्यक्ष अनुभव से वे स्वयं सृष्टिकर्ता के एकांत-सहचर बन गए।",
            "वे पूरे साम्राज्य को मालिक के भीतर और मालिक को पूरे साम्राज्य में व्याप्त देखते हैं,",
            "फिर भी, सामी कहते हैं, संतों की संगत की चाहत वे कभी नहीं छोड़ते।",
        ],
        "en": [
            "Non-dual lovers dropped all rifts and grew completely whole,",
            "Direct knowing turned them into intimates of the Maker.",
            "Seeing the kingdom inside the King and the King inside the kingdom—",
            "Still, says Saami, they keep their thirst for saints' good company.",
        ],
        "poetic_hi": (
            "अभेद आशिक़ भेद मिटा हो गए पूर्ण आज,\n"
            "खालिक के एकांत-सखी बन पाए सब राज;\n"
            "मुल्क दिखे मालिक बीच, मालिक मुल्क मंझार—\n"
            "फिर भी रखें संत-संग चाह सामी बारंबार।"
        ),
        "poetic_en": (
            "Seamless lovers dropped divisions and stood clean and whole,\n"
            "Called inside the Maker's own quiet chamber of the soul.\n"
            "Kingdom shines inside the King, King inside the land—\n"
            "Yet still they prize the fellowship where humble saints may stand."
        ),
        "explanation_hi": "'मुल्कु मालिक में, मालकु मुल्का में'—पूर्ण अद्वैत दर्शन के बाद भी संतों के संग से प्रेम निरंतर बढ़ता रहता है।",
        "explanation_en": "Even in full non-dual vision, wise lovers still treasure gathering with saints.",
    },
    {
        "uid": "saami_ishq_alif_046",
        "sloka_num": 46,
        "orig_sloka_num": 46,
        "sub_section": "Ishq (Alif)",
        "book_page": 201,
        "pdf_page": 710,
        "variants_note": "Part 2 Ishq (Alif) #46",
        "lines_dev": [
            "छॾी हठु हैबत, आशिक चड़हिया अच ते,",
            "जिते कालु न करमु को, नकी ममता मति,",
            "नको ॾींहुं न राति का, नको पंजई तत,",
            "कलफत री कुदरत, सामी ॾिसी सम थिया।",
        ],
        "lines_roman": [
            "chaɗī haṭhu haibata, āśika caṛhiyā aca te,",
            "jite kālu na karamu ko, nakī mamatā mati,",
            "nako ɗīṁhuṁ na rāti kā, nako paṁjaī tata,",
            "kalaphata rī kudarata, sāmī ɗisī sama thiyā.",
        ],
        "hi": [
            "हठ और भय छोड़कर आशिक़ उस अचल शिखर पर जा चढ़े,",
            "जहाँ न समय (काल) है, न कर्म का जाल और न ममता से भरी बुद्धि।",
            "न वहाँ दिन है, न रात और न पाँचों तत्वों का बंधन—",
            "क्लेश से रहित उस परम सत्ता को देखकर, सामी कहते हैं, वे समभाव हो गए।",
        ],
        "en": [
            "Dropping stubbornness and dread, lovers climbed the lofty peak,",
            "Where neither time nor karma acts, nor grasping mine-and-thine.",
            "No daylight marks it, no dark night, not even the five elements—",
            "Seeing effortless creation, says Saami, they grew calm and even.",
        ],
        "poetic_hi": (
            "हठ और भय त्याग चढ़े आशिक़ अचल शिखर,\n"
            "जहाँ न काल न कर्म कोई न ममता का डगर;\n"
            "न दिन न रात न पाँच तत्वों का कहीं प्रसार—\n"
            "क्लेश-रहित कुदरत देख सामी हुए समधार।"
        ),
        "poetic_en": (
            "Leaving fear and stubborn will, they scaled the quiet height,\n"
            "Where karma drops its tally and time turns out of sight.\n"
            "Beyond both daylight and dark night, past earth, air, fire, and tide—\n"
            "Beholding effortless truth, says Saami, poise settled inside."
        ),
        "explanation_hi": "काल, कर्म, दिन-रात और पंचतत्वों से पार की अवस्था ही परम समता का शिखर है।",
        "explanation_en": "Past clock, karma, and the five elements waits effortless poise.",
    },
    {
        "uid": "saami_ishq_alif_047",
        "sloka_num": 47,
        "orig_sloka_num": 47,
        "sub_section": "Ishq (Alif)",
        "book_page": 201,
        "pdf_page": 710,
        "variants_note": "Part 2 Ishq (Alif) #47; 3-line sloka",
        "lines_dev": [
            "कॾी सभु कलफत, आशिक चड़हिया अच ते,",
            "कहिंसां रखनि कीनकी, सामी मोह ममत,",
            "लंघी पंज ई तत, अस्थित थिया आराम में।",
        ],
        "lines_roman": [
            "kaɗī sabhu kalaphata, āśika caṛhiyā aca te,",
            "kahiṁsāṁ rakhani kīnakī, sāmī moha mamata,",
            "laṁghī paṁja ī tata, asthita thiyā ārāma meṁ.",
        ],
        "hi": [
            "सारी चिंता-कलफ़त निकालकर आशिक़ उच्च अवस्था पर चढ़ गए,",
            "सामी कहते हैं, किसी के प्रति वे अब कोई मोह या ममता नहीं रखते।",
            "पाँचों तत्वों के परे जाकर वे अडिग आराम और शांति में स्थित हो गए।",
        ],
        "en": [
            "Tossing every bother out, lovers mounted the upper crest,",
            "Keeping not a trace of clinging, says Saami, toward anyone.",
            "Crossing all five elements, they settled into steady rest.",
        ],
        "poetic_hi": (
            "सब कलफ़त को काट चढ़े आशिक़ ऊँचे धाम,\n"
            "मोह-ममता किसी से न रहे तनिक तमाम;\n"
            "पाँचों तत्व पार कर सामी टिके निशंक—\n"
            "अटल विश्राम पाकर मिटे सभी कलंक।"
        ),
        "poetic_en": (
            "Clearing every clutter out, they climbed the highest stair,\n"
            "Free of clinging, says Saami, toward anyone out there.\n"
            "Passing past the five bright elements that weave this passing dress—\n"
            "They anchored in unbroken ease and quiet steadiness."
        ),
        "explanation_hi": "'पंज तत लंघी'—भौतिक देह की सीमाएँ लाँघकर आत्मिक विश्रांति ही असली आराम है।",
        "explanation_en": "Stepping beyond the five elements brings the soul home into steady rest.",
    },
    {
        "uid": "saami_ishq_alif_048",
        "sloka_num": 48,
        "orig_sloka_num": 48,
        "sub_section": "Ishq (Alif)",
        "book_page": 201,
        "pdf_page": 710,
        "variants_note": "variant 'lopa bhrāma (Gi., Kr.)'; Part 2 Ishq (Alif) #48",
        "lines_dev": [
            "दम ते रखी कदमु, आशिक चड़हिया अच ते,",
            "जिती ॾींहुं न राति का, नको कालु करमु,",
            "नको जीअ न ब्रहमु को, नको भुलु भरमु,",
            "अलेह पदु अगमु, सुतह रहे सामी चए।",
        ],
        "lines_roman": [
            "dama te rakhī kadamu, āśika caṛhiyā aca te,",
            "jitī ɗīṁhuṁ na rāti kā, nako kālu karamu,",
            "nako jīa na brahamu ko, nako bhulu bharamu,",
            "aleha padu agamu, sutaha rahe sāmī cae.",
        ],
        "hi": [
            "अपनी हर साँस पर सजग कदम रखकर आशिक़ उस सर्वोच्च शिखर पर चढ़ गए,",
            "जहाँ न दिन है, न रात और न काल व कर्म का कोई बंधन।",
            "वहाँ न अलग जीव है, न अलग ब्रह्म, न कोई भूल और न भ्रम—",
            "सामी कहते हैं, वह निर्लिप्त और अगम्य पद स्वतः ही प्राप्त रहता है।",
        ],
        "en": [
            "Placing each step on the breath, lovers climbed the lofty peak,",
            "Where neither day nor night turns round, nor time nor karma binds.",
            "No split remains between soul and God, no slip and no illusion—",
            "Spontaneously, says Saami, that boundless state abides.",
        ],
        "poetic_hi": (
            "हर साँस पे कदम धरे आशिक़ चढ़े अपार,\n"
            "जहाँ न दिन-रात कोई न काल-कर्म का वार;\n"
            "न अलग जीव न ब्रह्म कोई, न भूल और न भ्रम—\n"
            "सामी अलिप्त-अगम पद सहज बसे हरदम।"
        ),
        "poetic_en": (
            "Stepping squarely on each breath, they gained the highest place,\n"
            "Where day and night and karma leave not a single trace.\n"
            "Neither split of soul and God, nor error clouds the sky—\n"
            "Unstained and effortless, says Saami, peace stays open high."
        ),
        "explanation_hi": "'दम ते रखी कदमु'—प्रत्येक श्वास की सजगता ही जीव-ब्रह्म के द्वैत से पार अगम्य पद तक ले जाती है।",
        "explanation_en": "Stepping mindfully on every breath lifts awareness past soul-and-God duality.",
    },
]
