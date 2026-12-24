#!/usr/bin/env python3
"""Batch 5.5d: Visasi (Be) #19-31 (san_0570.pdf pp.211-215, book pp.196-200).

CLOSES Chapter 2 ('visasi', UID 'saami_ang_02_visasi', id=2) at 68 authenticated slokas!
  - Visasi (Alif): #1-9, #11-12, #14-39 (37 slokas; #10/#13 deferred once transcribed)
  - Visasi (Be):   #1-31 (31 slokas, PDF pp.205-215)
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "visasi"
CHAPTER_UID = "saami_ang_02_visasi"

SLOKAS: list[dict] = [
    {
        "uid": "saami_visasi_be_019",
        "sloka_num": 58,
        "orig_sloka_num": 19,
        "sub_section": "Visasi (Be)",
        "book_page": 196,
        "pdf_page": 211,
        "variants_note": "paired with #18; vow of evenness ('सम जो') & grasping the Undivided hint",
        "lines_dev": [
            "विसासीअ वरतु, सामी रखियो सम जो,",
            "इशारो अनीत जो, समुझियो जंहिं साबितु,",
            "ॾिसी पांहिंजी दिल में, नाराइण खे नितु,",
            "चरण कँवल कों चितु, पासे करे न हिक पलु।",
        ],
        "lines_roman": [
            "visāsīa varatu, sāmī rakhiyo sama jo,",
            "iśāro anīta jo, samujhiyo jaṁhiṁ sābitu,",
            "ɗisī pāṁhiṁjī dila meṁ, nārāiṇa khe nitu,",
            "caraṇa kaṁvala koṁ citu, pāse kare na hika palu.",
        ],
        "hi": [
            "सामी कहते हैं, विश्वासी ने समता का पावन व्रत धारण कर लिया,",
            "जिसने अखंड सत्य के सूक्ष्म संकेत को भली-भाँति समझ लिया,",
            "अपने दिल के भीतर सदा नारायण का दर्शन करते हुए—",
            "वह उनके चरण-कमलों से एक पल के लिए भी चित्त नहीं हटाता!",
        ],
        "en": [
            "The trusting seeker kept the sacred vow of evenness, says Saami,",
            "Fully grasping the quiet hint of the undivided One;",
            "Beholding Narayana ceaselessly right inside his heart—",
            "Never turning his mind off the lotus-feet for a single blink!",
        ],
        "poetic_hi": (
            "विश्वासी ने सामी समता का व्रत निभाया,\n"
            "अखंड इशारे को पक्का समझ हृदय बसाया;\n"
            "दिल में सदा नारायण के दर्शन करते हुए—\n"
            "चरण-कमल से चित पल भर भी न हटाया!"
        ),
        "poetic_en": (
            "Steadied in the vow of poise, faithful hearts stay clear,\n"
            "Reading the Undivided's gentle signal sounding near.\n"
            "Seeing Narayana shine inside the breast all day—\n"
            "Not for one fleeting blink does the heart look away."
        ),
        "explanation_hi": "#18 में 'सच जो वरतु' और #19 में 'सम जो वरतु'—सत्य और समता एक ही साधना के दो पंख हैं।",
        "explanation_en": "Slokas #18 and #19 pair truth and evenness as twin wings keeping the heart at the lotus-feet.",
    },
    {
        "uid": "saami_visasi_be_020",
        "sloka_num": 59,
        "orig_sloka_num": 20,
        "sub_section": "Visasi (Be)",
        "book_page": 196,
        "pdf_page": 211,
        "variants_note": "fn.1 सबीलु = समता; mercy slicing every legal doubt & turning the heart into a spring garden ('बाग़ु बहारु')",
        "lines_dev": [
            "विसासी वकील, सिक सां कियो सनम खे,",
            "कतियो तंहिं किरपा सां, दिल जो सभु दलीलु,",
            "पहुंचायाईं पद में, ॾिई समता सबीलु,",
            "ॾिसी पांहिंजो दिलु, सामी बाग़ु बहारु थियो।",
        ],
        "lines_roman": [
            "visāsī vakīla, sika sāṁ kiyo sanama khe,",
            "katiyo taṁhiṁ kirapā sāṁ, dila jo sabhu dalīlu,",
            "pahuṁcāyāīṁ pada meṁ, ɗiī samatā sabīlu,",
            "ɗisī pāṁhiṁjo dilu, sāmī bāġu bahāru thiyo.",
        ],
        "hi": [
            "विश्वासी ने सच्ची लगन से स्वयं प्रियतम को ही अपना वकील बना लिया,",
            "प्रभु ने कृपा करके उसके दिल की सारी बहस-दलील काट डाली,",
            "समता का सहज मार्ग देकर उसे परम पद तक पहुँचा दिया—",
            "और अपना ही दिल देखकर, सामी कहते हैं, वह वसंत के बाग़ जैसा खिल उठा!",
        ],
        "en": [
            "With longing love, the trusting soul made the Beloved his own advocate,",
            "Grace sliced cleanly away every restless argument of the heart;",
            "Handing him the straight road of evenness, He brought him home—",
            "Beholding his own heart, says Saami, it blossomed into a spring garden!",
        ],
        "poetic_hi": (
            "विश्वासी ने लगन से सनम को वकील बना लिया,\n"
            "उसने कृपा कर दिल का सारा दलील काट दिया;\n"
            "समता की राह दे परम पद तक पहुँचा दिया—\n"
            "अपना दिल देख सामी बाग़-बहार खिल गया!"
        ),
        "poetic_en": (
            "With longing love, he hired the Beloved as his own counsel,\n"
            "Grace trimmed away each anxious debate within his soul.\n"
            "Handing him poise's road to bring him safe inside the door—\n"
            "He glanced at his own heart and saw spring gardens bloom once more!"
        ),
        "explanation_hi": "'बाग़ु बहारु थियो'—जब प्रियतम स्वयं वकील बन जाएँ तो भीतर के तर्क शांत होकर हृदय को वसंत का उद्यान बना देते हैं।",
        "explanation_en": "Make the Beloved your advocate, and legal doubts bloom overnight into a spring garden.",
    },
    {
        "uid": "saami_visasi_be_021",
        "sloka_num": 60,
        "orig_sloka_num": 21,
        "sub_section": "Visasi (Be)",
        "book_page": 196,
        "pdf_page": 211,
        "variants_note": "fn.2 दसती = हथों-हथ (cash-in-hand deal); striking direct bargain of Vision with true Being",
        "lines_dev": [
            "विसासीअ वसती, सुध ॾिनी सचु में,",
            "जंहिंखे अज़ग़ैबी चढ़ी, महबत जी मसती,",
            "सौकु थियो सामी चए, मारी मुं हसती,",
            "दरसन जो दसती, सौदो करे सरूप सां।",
        ],
        "lines_roman": [
            "visāsīa vasatī, sudha ɗinī sacu meṁ,",
            "jaṁhiṁkhe azaġaibī caṛhī, mahabata jī masatī,",
            "sauku thiyo sāmī cae, mārī muṁ hasatī,",
            "darasana jo dastī, saudo kare sarūpa sāṁ.",
        ],
        "hi": [
            "विश्वासी के नगर ने सत्य के भीतर स्पष्ट सुध प्रदान कर दी,",
            "जिस पर अदृश्य लोक से प्रेम की गहरी मस्ती चढ़ गई—",
            "मन-हाथी को मारकर, सामी कहते हैं, वह आनंदित हो उठा,",
            "और अब स्वरूप के साथ वह हाथों-हाथ सीधे दर्शन का सौदा करता है!",
        ],
        "en": [
            "The town of trust delivered clear memory straight in Truth,",
            "Swept by unseen intoxication poured from divine love;",
            "Felling the wild elephant of mind, says Saami, joy dawned—",
            "Trading cash-in-hand directly with Being for clear Vision!",
        ],
        "poetic_hi": (
            "विश्वासी-बस्ती ने सच भीतर सुध दिला दी,\n"
            "जिस पर ग़ैब से महब्बत की मस्ती चढ़ गई;\n"
            "मन-हाथी मार सामी आनंदमय हो गया—\n"
            "अब रूप संग हाथों-हाथ दर्शन का सौदा किया!"
        ),
        "poetic_en": (
            "Trust's bright quarter woke clear sense squarely in Truth,\n"
            "Swept by love's unseen flood in timeless glowing youth.\n"
            "Taming pride's wild elephant, joy fills the open hall—\n"
            "Striking a direct deal with Being past every wall."
        ),
        "explanation_hi": "'दरसन जो दसती सौदो'—उधार का स्वर्ग नहीं, विश्वासी अभी और यहीं हाथों-हाथ दर्शन का सौदा करता है।",
        "explanation_en": "No credit-slip promises for tomorrow—trust deals cash-in-hand for direct Vision today.",
    },
    {
        "uid": "saami_visasi_be_022",
        "sloka_num": 61,
        "orig_sloka_num": 22,
        "sub_section": "Visasi (Be)",
        "book_page": 197,
        "pdf_page": 212,
        "variants_note": "paired with #21 & #23; priceless deal struck effortlessly right in Being",
        "lines_dev": [
            "विसासीअ वसती, सुध लधी सचु मों,",
            "चढ़ी जंहिंजे चित में, महबत जी मसती,",
            "सौकु थियो सामी चए, मारी मुं हसती,",
            "दुलभ बिना दसती, सौदो करे सरूप जो।",
        ],
        "lines_roman": [
            "visāsīa vasatī, sudha ladhī sacu moṁ,",
            "caṛhī jaṁhiṁje cita meṁ, mahabata jī masatī,",
            "sauku thiyo sāmī cae, mārī muṁ hasatī,",
            "dulabha binā dastī, saudo kare sarūpa jo.",
        ],
        "hi": [
            "विश्वासी के नगर में सत्य से सीधी सुध प्राप्त हो गई,",
            "जिसके चित्त पर प्रेम की दिव्य मस्ती चढ़ आई—",
            "मन-हाथी को मारकर, सामी कहते हैं, वह परम आनंद में भर गया,",
            "और बिना किसी कठिनाई के वह दुर्लभ स्वरूप-सौदा हाथों-हाथ साध लेता है!",
        ],
        "en": [
            "Inside the village of trust, clear memory shone straight from Truth,",
            "Love's gentle intoxication rising high inside the heart;",
            "Felling pride's wild elephant, says Saami, joy blossomed—",
            "Clinching directly that rare bargain of true Being!",
        ],
        "poetic_hi": (
            "विश्वासी-बस्ती में सच से सुध उजियार हुई,\n"
            "चित्त पर दिव्य महब्बत की मस्ती सवार हुई;\n"
            "मन-हाथी मार सामी आनंदमय हो गया—\n"
            "दुर्लभ रूप का सौदा सहज हाथों-हाथ हुआ!"
        ),
        "poetic_en": (
            "Inside trust's village memory shone cleanly out of Truth,\n"
            "Steeping the quiet heart in love's radiant youth.\n"
            "Felling the wild elephant, bliss opened wide and near—\n"
            "Making the rarest bargain effortless and clear."
        ),
        "explanation_hi": "जिस सौदे को पाने में युग लग जाते हैं, प्रेम की मस्ती में वह बिना उलझन हाथों-हाथ सध जाता है।",
        "explanation_en": "Love clinches in an instant the rare bargain dry effort chases for lifetimes.",
    },
    {
        "uid": "saami_visasi_be_023",
        "sloka_num": 62,
        "orig_sloka_num": 23,
        "sub_section": "Visasi (Be)",
        "book_page": 197,
        "pdf_page": 212,
        "variants_note": "both renunciant ('तियागी') and householder ('गिरसती') climb alike to the goal!",
        "lines_dev": [
            "विसासीअ वसती, सुध ॾिनी सचु में,",
            "जंहिंखे अज़ग़ैबी चढ़ी, महबत जी मसती,",
            "सौकु थियो सामी चए, मारी मुं हसती,",
            "तियागी अऊं गिरसती, लंघी चढ़ियो लख ले।",
        ],
        "lines_roman": [
            "visāsīa vasatī, sudha ɗinī sacu meṁ,",
            "jaṁhiṁkhe azaġaibī caṛhī, mahabata jī masatī,",
            "sauku thiyo sāmī cae, mārī muṁ hasatī,",
            "tiyāgī aūṁ girasatī, laṁghī caṛhiyo lakha le.",
        ],
        "hi": [
            "विश्वासी की बस्ती ने सत्य के भीतर सुध जगा दी,",
            "जिस पर अदृश्य से दिव्य प्रेम की मस्ती चढ़ आई—",
            "मन-हाथी को मारकर, सामी कहते हैं, वह आनंदमय हो उठा,",
            "और चाहे त्यागी हो या गृहस्थ, सबको लाँघकर वह परम लक्ष्य पर जा चढ़ा!",
        ],
        "en": [
            "Trust's dwelling woke clear memory straight inside Truth,",
            "Swept high by unseen intoxication of divine love;",
            "Taming the mind's wild elephant, says Saami, joy dawned—",
            "Whether renunciant or householder, climbing straight onto the goal!",
        ],
        "poetic_hi": (
            "विश्वासी-बस्ती ने सच भीतर सुध जगा दी,\n"
            "ग़ैब से महब्बत की मस्ती चित चढ़ा दी;\n"
            "मन-हाथी मार सामी आनंदमय हो गया—\n"
            "त्यागी हो या गृहस्थ, लाँघ लक्ष्य पर चढ़ गया!"
        ),
        "poetic_en": (
            "Trust's house woke steady memory clearly in the breast,\n"
            "Lifted on love's unseen tide where joyful spirits rest.\n"
            "Taming the elephant of pride past robe or home-line—\n"
            "Renunciant and householder alike climb to the shrine!"
        ),
        "explanation_hi": "'तियागी अऊं गिरसती'—प्रेम की मस्ती के आगे त्यागी और गृहस्थ दोनों की दीवार गिर जाती है; दोनों समान रूप से शिखर चढ़ते हैं।",
        "explanation_en": "Robes and homes alike fall away once love lifts the seeker onto the goal.",
    },
    {
        "uid": "saami_visasi_be_024",
        "sloka_num": 63,
        "orig_sloka_num": 24,
        "sub_section": "Visasi (Be)",
        "book_page": 197,
        "pdf_page": 212,
        "variants_note": "ICONIC Sufi-Vedanta transcendence! Crossing past both mosque ('मसीति') and temple-hut ('मड़ही')!",
        "lines_dev": [
            "बिना सभु पढ़े, पूरा किया तंहिं पलक में,",
            "अखरु लधो जंहिं ऐन जो, विसासीअ वरे,",
            "सामी चढ़ियो सुमेर ते, लंघी मसीति मड़ही,",
            "लाई धियान धरे, लिव लिव लालु गुलालु थियो।",
        ],
        "lines_roman": [
            "binā sabhu paṛhe, pūrā kiyā taṁhiṁ palaka meṁ,",
            "akharu ladho jaṁhiṁ aina jo, visāsīa vare,",
            "sāmī caṛhiyo sumera te, laṁghī masīti maṛahī,",
            "lāī dhiyāna dhare, liva liva lālu gulālu thiyo.",
        ],
        "hi": [
            "सारी पोथियाँ पढ़े बिना ही उसने पल भर में सब पूर्ण कर लिया,",
            "जिस विश्वासी ने परम सत्य ('ऐन') का एक ही सच्चा अक्षर पा लिया—",
            "सामी कहते हैं, वह मस्जिद और मढ़ी-मंदिर दोनों लाँघकर सुमेरु शिखर चढ़ गया,",
            "और ध्यान की निरंतर लिव में रँगकर वह लाल-गुलाल हो गया!",
        ],
        "en": [
            "Without reading a pile of books, he completed all in a single blink,",
            "Finding the one true syllable of Reality ('Ain'), the trusting seeker;",
            "Crossing past both mosque and temple-hut, says Saami, he climbed Mount Meru—",
            "Dyed crimson through steady focus until his heart blushed vermilion!",
        ],
        "poetic_hi": (
            "सब पढ़े बिना ही पल भर में पूरा कर गया,\n"
            "जिस विश्वासी को सच का एक अक्षर मिल गया;\n"
            "मस्जिद और मढ़ी लाँघ सामी सुमेरु चढ़ गया—\n"
            "लिव-ध्यान में रँग वह लाल-गुलाल हो गया!"
        ),
        "poetic_en": (
            "Skipping libraries entirely, he finished in a blink,\n"
            "Finding the single living letter of Reality to drink.\n"
            "Past mosque and temple-hut alike, he scaled Mount Meru's peak—\n"
            "Dyed bright vermilion in absorption far past what tongues speak!"
        ),
        "explanation_hi": "'लंघी मसीति मड़ही'—सिंध की त्रिवेणी (वेदांत, भक्ति, सूफी) का अद्वितीय शिखर! मस्जिद और मढ़ी दोनों की सीमा लाँघकर सच्चा विश्वासी लाल-गुलाल हो जाता है।",
        "explanation_en": "Sindh's signature transcendence: stepping past both mosque and temple-hut into the single crimson syllable of Truth.",
    },
    {
        "uid": "saami_visasi_be_025",
        "sloka_num": 64,
        "orig_sloka_num": 25,
        "sub_section": "Visasi (Be)",
        "book_page": 198,
        "pdf_page": 213,
        "variants_note": "perfume of the Undivided ('अनीती अतरु') & seeing the Lord right inside the city ('नगर में ठाकुरु')",
        "lines_dev": [
            "फ़ुरनी मंझि अफ़रु, विरलो विसासी रहे,",
            "पीतियो जंहिं भरम री, ॻियान परकाशी गुरु,",
            "लाई लालु गुलालु थियो, अनीती अतरु,",
            "नगर में ठाकुरु, सुध ॾिसे सामी चए।",
        ],
        "lines_roman": [
            "phuranī maṁjhi apharu, viralo visāsī rahe,",
            "pītiyo jaṁhiṁ bharama rī, ɠiyāna parakāśī guru,",
            "lāī lālu gulālu thiyo, anītī ataru,",
            "nagara meṁ ṭhākuru, sudha ɗise sāmī cae.",
        ],
        "hi": [
            "विचार-तरंगों के बीच भी कोई विरला विश्वासी ही अखंड बना रहता है,",
            "जिसने भ्रम से रहित होकर गुरु-प्रदत्त ज्ञान-प्रकाश को भीतर पी लिया,",
            "अद्वैत प्रेम का इत्र लगाकर वह लाल-गुलाल हो उठा—",
            "और, सामी कहते हैं, इसी नगर के भीतर उसे प्रत्यक्ष ठाकुर की सुध दिखाई पड़ती है!",
        ],
        "en": [
            "Even amid rippling thoughts, one rare trusting soul stays unbroken,",
            "Drinking the light of wisdom poured free of doubt by the Guru;",
            "Anointed with the perfume of the Undivided, he glows crimson—",
            "Seeing the Lord right inside this very city, says Saami!",
        ],
        "poetic_hi": (
            "विचार-लहर में भी विरला विश्वासी अखंड रहा,\n"
            "बिन भरम जिसने गुरु का ज्ञान-प्रकाश पिया;\n"
            "अद्वैत का इत्र लगा वह लाल-गुलाल हुआ—\n"
            "सामी! इसी नगर भीतर उसे ठाकुर दिख गया!"
        ),
        "poetic_en": (
            "Right amid shifting thoughts, one faithful heart stands whole,\n"
            "Drinking doubt-free light poured from the Guru's bowl.\n"
            "Perfumed in Undivided musk, flushing crimson bright—\n"
            "He spots the Lord right inside this town plain in sight!"
        ),
        "explanation_hi": "'अनीती अतरु'—अद्वैत कोई रूखा सिद्धांत नहीं, वह सुगंधित इत्र है जो इसी नगर के बीच ठाकुर के दर्शन कराता है।",
        "explanation_en": "Non-duality wears fragrance ('ataru')—letting the Lord shine right inside ordinary town streets.",
    },
    {
        "uid": "saami_visasi_be_026",
        "sloka_num": 65,
        "orig_sloka_num": 26,
        "sub_section": "Visasi (Be)",
        "book_page": 198,
        "pdf_page": 213,
        "variants_note": "snared in restless thoughts vs sky-like trusting soul graced in holy company",
        "lines_dev": [
            "फ़ुरनी मंझि फासी, पिया सभि जीअ जहान जा,",
            "सदा पवनि सामी चए, मूरख मवासी,",
            "रहे अलिपु अकास जान, को विरलो विसासी,",
            "अलखु अबिनासी, तस ॾिनो जंहिं साध संगि।",
        ],
        "lines_roman": [
            "phuranī maṁjhi phāsī, piyā sabhi jīa jahāna jā,",
            "sadā pavani sāmī cae, mūrakha mavāsī,",
            "rahe alipu akāsa jāna, ko viralo visāsī,",
            "alakhu abināsī, tasa ɗino jaṁhiṁ sādha saṁgi.",
        ],
        "hi": [
            "विचार-तरंगों के जाल में जगत के सभी जीव फँसकर गिर पड़े,",
            "सामी कहते हैं, वे उद्धत मूर्ख सदा भव में गिरते रहते हैं,",
            "कोई विरला विश्वासी ही आकाश की भाँति अलिप्त रहता है—",
            "जिसे साधु-संगत में उस अलख अविनाशी ने स्वयं अपना दर्शन दिया!",
        ],
        "en": [
            "Tangled inside restless thought, every worldly soul stumbled down,",
            "Stubborn fools keep falling endlessly, says Saami;",
            "Only one rare trusting seeker stays spotless like the sky—",
            "Given direct sight of the Unseen Undying One in holy company!",
        ],
        "poetic_hi": (
            "विचार-जाल में जग के जीव फँस गिरे,\n"
            "सामी! अकड़े मूर्ख सदा भव में पड़ते रहे;\n"
            "कोई विरला विश्वासी गगन सा अलिप्त रहा—\n"
            "साधु-संग में जिसे अलख खुद दिख गए!"
        ),
        "poetic_en": (
            "Snared by buzzing thoughts, crowds tumbled down the hill,\n"
            "Headstrong fools keep falling through illusion still.\n"
            "One rare trusting heart stays clean like open morning skies—\n"
            "Graced with the Unseen Undying where humble saints advise."
        ),
        "explanation_hi": "साधु-संगत का प्रसाद पाकर ही विरला विश्वासी विचार-तरंगों से ऊपर आकाशवत् अलिप्त खड़ा रहता है।",
        "explanation_en": "In holy company, the Unseen reveals Himself right above thought's tangle.",
    },
    {
        "uid": "saami_visasi_be_027",
        "sloka_num": 66,
        "orig_sloka_num": 27,
        "sub_section": "Visasi (Be)",
        "book_page": 198,
        "pdf_page": 213,
        "variants_note": "accepting God's will frees seekers from thought & gossip ('फ़ारिग़ु थिया')",
        "lines_dev": [
            "रखी जिन रजा, परची पांहिंजी सिर ते,",
            "से फ़ुरनी कों फ़ारिग़ु थिया, छॾी लोक लजा,",
            "कंहिंजी कानि कीनकी, सामी चए सजा,",
            "मिली कनि मजा, परचिता री पीअ सां।",
        ],
        "lines_roman": [
            "rakhī jina razā, paracī pāṁhiṁjī sira te,",
            "se phuranī koṁ phāriġu thiyā, chaɗī loka lajā,",
            "kaṁhiṁjī kāni kīnakī, sāmī cae sazā,",
            "milī kani majā, paracitā rī pīa sāṁ.",
        ],
        "hi": [
            "जिन्होंने प्रसन्न मन से प्रभु की रज़ा को अपने सिर पर स्वीकार कर लिया,",
            "वे लोक-लाज छोड़कर सारी विचार-उधेड़बुन से बिल्कुल निश्चिंत ('फ़ारिग़') हो गए,",
            "सामी कहते हैं, फिर किसी की कोई सज़ा या भय उन पर नहीं रहता—",
            "और वे पूर्ण तृप्त होकर प्रियतम संग सहज आनंद लूटते हैं!",
        ],
        "en": [
            "Those who gladly took the Divine Will upon their own heads,",
            "Dropped social shame and stood wholly free of restless thought;",
            "No fear or penalty from anyone reaches them, says Saami—",
            "United happily, reveling with the Beloved in carefree joy.",
        ],
        "poetic_hi": (
            "प्रभु की रज़ा जिन्होंने हँसकर सिर पर ली,\n"
            "लोक-लाज छोड़ वे सब सोच से फ़ारिग़ हो ली;\n"
            "सामी! किसी की कोई सज़ा अब न लगे—\n"
            "प्रियतम से मिल निश्चिंत मज़े में जी ली!"
        ),
        "poetic_en": (
            "Those who welcomed God's own Will gladly on their crown,\n"
            "Dropped gossip and walked utterly free of mental frown.\n"
            "No court or fine from anywhere touches them, says Saami—\n"
            "Enjoying effortless delight beside the Beloved freely."
        ),
        "explanation_hi": "'फ़ुरनी कों फ़ारिग़ु थिया'—प्रभु की रज़ा स्वीकारते ही मन को चौबीस घंटे का अवकाश मिल जाता है।",
        "explanation_en": "Saying yes to the Divine Will dismisses anxious planning for good.",
    },
    {
        "uid": "saami_visasi_be_028",
        "sloka_num": 67,
        "orig_sloka_num": 28,
        "sub_section": "Visasi (Be)",
        "book_page": 199,
        "pdf_page": 214,
        "variants_note": "fn.1 वासिलु = मिलाप वारो; fn.2 क़हक़ह = ख़ुशी/मस्ती (soaring into radiant laughter!)",
        "lines_dev": [
            "मसती दानाई, बिठी बियाईअ बुधि में,",
            "समुझे को सामी चए, वासिलु विसासी,",
            "ॾिठो जंहिं अखिनि सां, अचरजु इलाही,",
            "फ़ुरनी जी फाही, कती चढ़ियो क़हक़ह ते।",
        ],
        "lines_roman": [
            "masatī dānāī, biṭhī biyāīa budhi meṁ,",
            "samujhe ko sāmī cae, vāsilu visāsī,",
            "ɗiṭho jaṁhiṁ akhini sāṁ, acaraju ilāhī,",
            "phuranī jī phāhī, katī caṛhiyo qahaqaha te.",
        ],
        "hi": [
            "सांसारिक नशा और कोरी चतुराई दोनों ही द्वैत की बुद्धि में उलझकर मिट जाते हैं,",
            "सामी कहते हैं, कोई मिलन-प्राप्त विश्वासी ही यह भेद समझ पाता है—",
            "जिसने अपनी ही आँखों से उस दिव्य ईश्वरीय अचरज का दर्शन कर लिया,",
            "और विचारों का फंदा काटकर वह परम आनंद की खिलखिलाहट पर जा चढ़ा!",
        ],
        "en": [
            "Both proud cleverness and stupor sink inside dualistic wit,",
            "Only a united, trusting soul grasps the secret, says Saami—",
            "Seeing the divine marvel straight before his own eyes;",
            "Slicing thought's noose away, he soared into radiant laughter!",
        ],
        "poetic_hi": (
            "नशा और चालाकी दोनों द्वैत में ही खो गए,\n"
            "कोई मिला विश्वासी सामी यह राज़ समझ गए;\n"
            "अपनी आँखों जिसने इलाही अचरज देख लिया—\n"
            "विचार-फंदा काट परम ख़ुशी में चढ़ गए!"
        ),
        "poetic_en": (
            "Both dull stupor and smart conceit sink deep in divided wit,\n"
            "Only one united heart reads straight across the split.\n"
            "Beholding God's pure wonder shining in plain view—\n"
            "Snipping thought's noose off, he climbs into joy bright and new!"
        ),
        "explanation_hi": "'चढ़ियो क़हक़ह ते'—विवेक की चरम स्थिति रोना नहीं, ईश्वरीय अचरज देखकर निर्मल हँसी से खिल उठना है।",
        "explanation_en": "Peak awakening is never solemn gloom—it rings with free, wonder-struck laughter.",
    },
    {
        "uid": "saami_visasi_be_029",
        "sloka_num": 68,
        "orig_sloka_num": 29,
        "sub_section": "Visasi (Be)",
        "book_page": 199,
        "pdf_page": 214,
        "variants_note": "fn.3 दावा अगिनि = बन जी आग / तलब जी आग; fn.4 दाही = जलाई; divine even justice ('अदुलु इलाही')",
        "lines_dev": [
            "दावा अगिनि दाही, ख़लक़ सभि ख़ियाल सां,",
            "रहे निरदावा नभ जान, को विरलो विसासी,",
            "जो लंघी चढ़ियो लख ते, फ़ुरनी जी फाही,",
            "अदुलु इलाही, सामी करे सम थी।",
        ],
        "lines_roman": [
            "dāvā agini dāhī, khalaqa sabhi khiyāla sāṁ,",
            "rahe niradāvā nabha jāna, ko viralo visāsī,",
            "jo laṁghī caṛhiyo lakha te, phuranī jī phāhī,",
            "adulu ilāhī, sāmī kare sama thī.",
        ],
        "hi": [
            "कामना और विचार की दावाग्नि (जंगल की आग) ने सारी दुनिया को जला डाला,",
            "कोई विरला विश्वासी ही आकाश की भाँति दावा-अग्नि से मुक्त रहता है—",
            "जो विचारों का फंदा लाँघकर परम लक्ष्य पर जा चढ़ा,",
            "सामी कहते हैं, वह समभाव से ईश्वरीय न्याय की तरह सबके संग एक सा बरतता है!",
        ],
        "en": [
            "The forest-fire of claiming and thought scorched the entire world,",
            "Only one rare trusting soul stays claim-free like the open sky—",
            "Vaulting past thought's noose to scale the highest goal;",
            "Even-eyed, says Saami, he deals divine justice equally to all!",
        ],
        "poetic_hi": (
            "चाह-विचार की दावानल ने सब जग जला दिया,\n"
            "कोई विरला विश्वासी नभ सा दाग-मुक्त रहा;\n"
            "विचार-फंदा लाँघ जो परम लक्ष्य चढ़ गया—\n"
            "सामी! सम हो इलाही न्याय सबके संग किया!"
        ),
        "poetic_en": (
            "The wildfire of claiming scorched the whole world dry,\n"
            "One rare trusting heart stays claim-free as the sky.\n"
            "Vaulting cleanly past thought's snare atop the goal bright—\n"
            "Serving God's even justice balanced pure and right!"
        ),
        "explanation_hi": "'अदुलु इलाही सम थी'—जब अपना कोई दावा ('दावा अगिनि') नहीं रहता, तभी मनुष्य सबके प्रति ईश्वरीय समभाव से न्याय कर सकता है।",
        "explanation_en": "Only a heart cooled past personal claiming ('niradāvā') can deal God's even justice.",
    },
    {
        "uid": "saami_visasi_be_030",
        "sloka_num": 69,
        "orig_sloka_num": 30,
        "sub_section": "Visasi (Be)",
        "book_page": 199,
        "pdf_page": 214,
        "variants_note": "AUTHENTIC san_0570 WATER-AND-WAVE SLOKA! (Authentic counterpart to rejected pasted snippet #1!)",
        "lines_dev": [
            "रखियो जंहिं सिदक़ु, साबितु पुंहिंजी पीर ते,",
            "सो चढ़ियो चेतन चित ते, लिव सां कढी लकु,",
            "ॾिसी नियारो नभ जान, मुलक में मालकु,",
            "जिअं पाणी हिकु, सामी लहर तरंग में।",
        ],
        "lines_roman": [
            "rakhiyo jaṁhiṁ sidaqu, sābitu puṁhiṁjī pīra te,",
            "so caṛhiyo cetana cita te, liva sāṁ kaḍhī laku,",
            "ɗisī niyāro nabha jāna, mulaka meṁ mālaku,",
            "jiaṁ pāṇī hiku, sāmī lahara taraṁga meṁ.",
        ],
        "hi": [
            "जिसने अपने पीर-सतगुरु पर अटल और सच्ची निष्ठा ('सिदक़') रखी,",
            "वह लगन से कमर कसकर चेतन चित्त के शिखर पर चढ़ गया,",
            "उसने सारे मुल्क में आकाश की भाँति अलिप्त मालिक को देख लिया—",
            "ठीक जैसे, सामी कहते हैं, हर लहर और तरंग में वही एक ही पानी होता है!",
        ],
        "en": [
            "Whoever kept steady, proven faith ('sidaqu') in his Guide,",
            "Girded his heart in longing and scaled waking consciousness;",
            "Seeing the Master stand sky-clear across the whole kingdom—",
            "Just as one single water, says Saami, runs through every wave and ripple!",
        ],
        "poetic_hi": (
            "जिसने अपने पीर पर अडिग सिदक़ धर लिया,\n"
            "लिव से कमर कस चेतन शिखर चढ़ गया;\n"
            "सारे मुल्क में नभ सा न्यारा मालिक देखा—\n"
            "सामी! हर लहर-तरंग में बस एक ही जल रहा!"
        ),
        "poetic_en": (
            "Whoever kept unshaken trust inside his living Guide,\n"
            "Climbed straight up waking consciousness with love taut at his side.\n"
            "Seeing the Sovereign clear as sky across the kingdom wide—\n"
            "As one sole water fills every wave and ripple of the tide!"
        ),
        "explanation_hi": "*san_0570* का प्रामाणिक लहर-जल अद्वैत श्लोक! (शुरुआत में अस्वीकृत मिश्रित-लिपि उद्धरण से अलग प्रमाणित मूल पाठ।) लहरें बदलती हैं, पर जल सदा एक ही है।",
        "explanation_en": "An authentic san_0570 wave-and-water sloka (replacing the rejected mixed-script snippet #1): ripples shift, yet one water fills every wave.",
    },
    {
        "uid": "saami_visasi_be_031",
        "sloka_num": 70,
        "orig_sloka_num": 31,
        "sub_section": "Visasi (Be)",
        "book_page": 200,
        "pdf_page": 215,
        "variants_note": "CLOSES Visasi chapter! Only rare trusting soul in holy company sees the Undying inside the Flame",
        "lines_dev": [
            "माया मवासी, मोही कियो माणुनि खे,",
            "भुली पवनि पाणहीं, चित में चौरासी,",
            "सामी बचियो को साध संगि, विरलो विसासी,",
            "अलखु अबिनासी, जाॻी ॾिठो जंहिं जोति में।",
        ],
        "lines_roman": [
            "māyā mavāsī, mohī kiyo māṇuni khe,",
            "bhulī pavani pāṇahīṁ, cita meṁ caurāsī,",
            "sāmī baciyo ko sādha saṁgi, viralo visāsī,",
            "alakhu abināsī, jāɠī ɗiṭho jaṁhiṁ joti meṁ.",
        ],
        "hi": [
            "मदमस्त माया ने सभी मनुष्यों को मोहित कर लिया,",
            "भूलकर वे अपने ही चित्त के चौरासी चक्करों में गिर पड़ते हैं,",
            "सामी कहते हैं, साधु-संगत में कोई विरला विश्वासी ही बच सका—",
            "जिसने जागकर एक ही ज्योति में उस अलख अविनाशी के दर्शन कर लिए!",
        ],
        "en": [
            "Headstrong Maya cast her spell over humankind,",
            "Forgetting themselves, they spin through eighty-four rounds in the mind;",
            "Only one rare trusting soul stood safe among saints, says Saami—",
            "Waking to behold the Unseen Undying One right inside the Flame!",
        ],
        "poetic_hi": (
            "मदमस्त माया ने सब इंसानों को मोह लिया,\n"
            "भूलकर अपने चित्त की चौरासी में गिर गया;\n"
            "साधु-संग में कोई विरला विश्वासी बचा सामी—\n"
            "जाग एक जोत में अलख अविनाशी देख लिया!"
        ),
        "poetic_en": (
            "Wild Maya cast her glittering spell across all humankind,\n"
            "Looping careless travelers through eighty-four in mind.\n"
            "One rare trusting heart stood safe where humble saints reside—\n"
            "Waking to behold the Unseen Undying Flame inside!"
        ),
        "explanation_hi": "'विसासी' प्रकरण का तेजस्वी समापन! चौरासी के चक्कर कहीं बाहर नहीं, 'चित में चौरासी' हैं—विश्वास जागते ही एक ही ज्योति में अलख अविनाशी दिखता है।",
        "explanation_en": "Closing Visasi with clarity: eighty-four circles turn right inside the mind until waking trust sees the Undying Flame.",
    },
]
