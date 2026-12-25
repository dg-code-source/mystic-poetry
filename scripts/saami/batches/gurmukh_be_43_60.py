#!/usr/bin/env python3
"""Batch 5.7l: Gurmukh (Be) #43-60 (san_0570.pdf pp.412-417, book pp.192-197).

Closes Chapter 12 (Gurmukh) cleanly! 17 distinct slokas visually proofed at
high resolution (#50 logged as print doublet variant of #49 in variants_note).
Highlights: forehead-gem radiance (#43), humble club defeating inner foes
(#44-45), garland/staff of humility (#46-48), householder Gurmukh drunk in
Mihran (#49, #51), Raja-Yoga balance (#52), Anal-Haq witness (#59), and
tossing cleverness and foolishness into the river (#60).
"""
from __future__ import annotations

CHAPTER_ID = "gurmukh"
CHAPTER_UID = "saami_ang_12_gurmukh"

CHAPTER_META_OVERRIDE: dict = {
    "genre_label": "गुरमुख (अलिफ़/बे)",
    "title": "गुरमुख प्रकरण: गुरु-विवेक, बेगमपुरा, ऐन-अल-हक़ एवं सहज अद्वैत",
    "theme": "गुरु-ज्ञान, विकार-विजय, बेगमपुरा, राम-नगर, ऐन-अल-हक़ व जगत-जानी अभेद (भाग 1, अलिफ़ 206 + बे 59 — सम्पूर्ण)",
    "theme_en": "Guru-Wisdom, Begampura, Ram-Nagar, Ain-al-Haq & World-Beloved Non-Duality (Part 1, Alif 206 + Be 59 — Complete)",
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 105–197 (PDF pp. 325–417): Gurmukh Alif #1–217 (11 faded deferred) & Be #1–60 (#50 print doublet noted) — 265 verified slokas",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (गुरमुख अलिफ़ व बे — 265 प्रमाणित श्लोक, सम्पूर्ण)\n"
        "1. **गुरु-गम, अनहद व बेगमपुरा (अलिफ़ #1–217)**: पोथियों के वादों के पार गुरमुख भीतर गगन में आसन लगाता है, पाँचों दूतों को जीतकर 'बेहद बेगमपुरा' में बसता है (अलिफ़ #11, #121, #176), राग रामकली व दीपक सुनता है, अनलहक की साखी देता है (#55) और मन की लगाम सद्गुरु को सौंपता है (#217)।\n"
        "2. **अशरीक एकता, रज्जु-सर्प व एक अक्षर (बे #1–42)**: परमात्मा के कोई साझीदार न होने का तौहीद-अद्वैत सेतु (#6), राम-नगर व बेगमपुरा (#9, #16), रस्सी-साँप का दीपक-निरसन (#20), केवल एक अक्षर का बोध (#23), मोहन की बंसी (#24) तथा नमक की डली की तरह जल में घुलकर आत्म-बोध (#42)।\n"
        "3. **गृहस्थ गुरमुख, ऐन-अल-हक़ व समापन (बे #43–60)**: विनम्रता की गदा (#44–48), मेहराण में मस्त गृहस्थ (#49, #51), राज-जोग समता (#52), निर्भय 'ऐन-अल-हक़' उद्घोष (#59) और अंत में चालाकी व नादानी दोनों को सरिता में बहाकर जगत और जानी को एक ही देखने का अद्वैत शिखर (#60)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_gurmukh_be_043",
        "sloka_num": 260,
        "orig_sloka_num": 43,
        "sub_section": "Gurmukh (Be)",
        "book_page": 192,
        "pdf_page": 412,
        "variants_note": "clean high-res scan on san_0570.pdf p.412",
        "lines_dev": [
            "जंहिंखे पउरु पके, पारि लंघायो पाणीअ,",
            "पाए सुखु सरूप जो, बिआ तरकनि तके,",
            "मसतकि ते मणि मरम जी, जगमगाटि झलके,",
            "सामी सदा ॾिसे, उघाड़नि खे अनीत।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe pauru pake, pāri laṁghāyo pāṇīa,",
            "pāe sukhu sarūpa jo, biā tarakani take,",
            "masataki te maṇi marama jī, jagamagāṭi jhalake,",
            "sāmī sadā ɗise, ughāṛani khe anīta.",
        ],
        "hi": [
            "जिसकी तैरने की कला पक गई, पानी स्वयं उसे पार लगा देता है,",
            "वह स्वरूप का सुख पाता है जबकि दूसरे तर्क-कुतर्क करते ही रह जाते हैं;",
            "उसके मस्तक पर मर्म की मणि झलमलाती हुई चमकती रहती है—",
            "और, सामी कहते हैं, वह उन जागृत-अनावृत आँखों से सदा अखंड तत्व को देखता है!",
        ],
        "en": [
            "Once someone's swimming ripens well, the water carries them over;",
            "They taste the joy of pure Being while others argue on the shore;",
            "The jewel of insight flashes gleaming across their very brow—",
            "To naked, open eyes, the undivided shines forever, says Saami!",
        ],
        "poetic_hi": (
            "पक्की हुई जिसकी पैराई, जल पार लगावे आप,\n"
            "पाए सुख-सरूप को, दूजे तर्कें ताप;\n"
            "मस्तक मर्म-मणि चमके, जगमग झलक अनंत—\n"
            "खुली आँख सामी दिखे, अखंड-रूप सुदंत!"
        ),
        "poetic_en": (
            "When swimming ripens sure and true, the river lifts you clear;\n"
            "You taste your own true joy while critics keep debating here.\n"
            "Across the brow insight's bright gem flashes calm and stark—\n"
            "To open eyes the boundless shines, says Saami, past all dark."
        ),
        "explanation_hi": "जिसका अभ्यास परिपक्व है उसे प्रवाह स्वयं पार लगाता है और उसके मस्तक पर विवेक-मणि झलकती है।",
        "explanation_en": "Ripe practice lets the current carry you across while insight gleams plainly on the forehead.",
    },
    {
        "uid": "saami_gurmukh_be_044",
        "sloka_num": 261,
        "orig_sloka_num": 44,
        "sub_section": "Gurmukh (Be)",
        "book_page": 192,
        "pdf_page": 412,
        "variants_note": "clean scan on san_0570.pdf p.412; footnote 1 glosses मुदइनि = enemies",
        "lines_dev": [
            "कनियों जंहिं ढको, गुरगम गरीबीअ जो,",
            "मारे तंहिं मुदइनि खे, महा मसाणु मुको,",
            "सुमेहिओ सुखपति सेज ते, पाए चित चउको,",
            "सारो साधु ॾिसो, सामी ॾिसे सराय में।",
        ],
        "lines_roman": [
            "kaniyoṁ jaṁhiṁ ḍhako, guragama garībīa jo,",
            "māre taṁhiṁ mudaini khe, mahā masāṇu muko,",
            "sumehiyo sukhapati seja te, pāe cita cauko,",
            "sāro sādhu ɗiso, sāmī ɗise sarāya meṁ.",
        ],
        "hi": [
            "जिसने गुरुगम की दी हुई गरीबी (विनम्रता) का प्रहार धारण कर लिया,",
            "उसने अपने शत्रुओं (विकारों) को मारकर महा-शमशान में पहुँचा दिया;",
            "वह चित्त की चार-चौकड़ी शुद्धता पाकर आनंद-स्वामी की सेज पर सोता है—",
            "और सामी कहते हैं, इस जगत-सराय में ऐसे पूरे साधु को साफ़ देखा जा सकता है!",
        ],
        "en": [
            "Who lifts the sturdy blow of Guru-taught humility,",
            "Strikes down every inner foe and sends them to the burning ground;",
            "Winning four-square clarity, he sleeps on Joy's own bed—",
            "Behold that finished sage alive inside this worldly inn, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम वाली गरीबी का, जिसने धरा प्रहार,\n"
            "शत्रु मार मसान दिए, भीतर के विकार;\n"
            "चित्त चौका पा सुख-सेज पर, सोया सहज समाय—\n"
            "पूरा साधु सामी दिखे, जग की इस सराय!"
        ),
        "poetic_en": (
            "Who wields the quiet strike of deep Guru-taught humility,\n"
            "Flattens every inner foe and sets the courtyard free.\n"
            "Four-square in calm, he lays his head on joy's own quiet bed—\n"
            "See that whole saint in this brief inn, says Saami, live ahead."
        ),
        "explanation_hi": "विनम्रता ही सबसे बड़ा शस्त्र है जिससे काम-क्रोध रूपी शत्रु परास्त होकर चित्त निश्शंक विश्राम पाता है।",
        "explanation_en": "Humility acts as the fiercest weapon, clearing inner enemies for total peace in this fleeting inn.",
    },
    {
        "uid": "saami_gurmukh_be_045",
        "sloka_num": 262,
        "orig_sloka_num": 45,
        "sub_section": "Gurmukh (Be)",
        "book_page": 192,
        "pdf_page": 412,
        "variants_note": "clean high-res scan on san_0570.pdf p.412; pair with #44",
        "lines_dev": [
            "कनियों जंहिं ढको, गुरगम गरीबीअ जो,",
            "मारे तंहिं मुदइनि खे, महा मसाणु मुको,",
            "सामी वेनो साफु थी, पाए चित चउको,",
            "हथ में करे हठु, माणे मौज दरस जी।",
        ],
        "lines_roman": [
            "kaniyoṁ jaṁhiṁ ḍhako, guragama garībīa jo,",
            "māre taṁhiṁ mudaini khe, mahā masāṇu muko,",
            "sāmī veno sāphu thī, pāe cita cauko,",
            "hatha meṁ kare haṭhu, māṇe mauja darasa jī.",
        ],
        "hi": [
            "जिसने गुरुगम की विनम्रता का प्रहार अपने जीवन में अपना लिया,",
            "उसने विकार-शत्रुओं को मारकर महा-शमशान की राह दिखा दी;",
            "सामी कहते हैं, वह चित्त की चौपड़ साफ़ कर पूर्ण निर्मल हो गया—",
            "और हाथ में दृढ़ निश्चय थामे अब प्रियतम के दर्शन की मौज भोगता है!",
        ],
        "en": [
            "Who carries the sturdy stroke of Guru-taught humility,",
            "Sends every inner enemy straight to the cremation ground;",
            "Swept spotless, winning four-square poise, says Saami—",
            "Firm resolve in hand, he revels in the joy of direct Vision!",
        ],
        "poetic_hi": (
            "गुरगम की गरीबी-ढका, जिसने सिर पर धार,\n"
            "मुदई मार मसान पहुँचे, मिटा सकल अँधियार;\n"
            "साफ हुआ मन चौका पा, सामी रहे निसंग—\n"
            "हाथ में धरे दृढ़ हठ को, लूटे दरस-उमंग!"
        ),
        "poetic_en": (
            "Armed with humility's straight blow, taught by the Guru's hand,\n"
            "He sweeps each rival ghost away into the ash-strewn land.\n"
            "Scrubbed clean and squared in steady mind, says Saami, bright and free—\n"
            "With firm grip held, he drinks the joy of Vision endlessly."
        ),
        "explanation_hi": "शत्रुओं के अंत से शुद्ध हुआ चित्त दृढ़ संकल्प के बल पर दर्शन-आनंद में मग्न रहता है।",
        "explanation_en": "Spotless poise and quiet resolve let the disciple bask continuously in direct Vision.",
    },
    {
        "uid": "saami_gurmukh_be_046",
        "sloka_num": 263,
        "orig_sloka_num": 46,
        "sub_section": "Gurmukh (Be)",
        "book_page": 193,
        "pdf_page": 413,
        "variants_note": "clean high-res scan on san_0570.pdf p.413; triplet #46-48",
        "lines_dev": [
            "कंनि जंहिं गदा, गुरगम गरीबीअ जी,",
            "जेती तंहिं जतन री, वेरी सभु वदा,",
            "जाॻी कियाईं जम सां, अनीत अदा,",
            "सामी रहे सदा, पाणु वराई पाण में।",
        ],
        "lines_roman": [
            "kaṁni jaṁhiṁ gadā, guragama garībīa jī,",
            "jetī taṁhiṁ jatana rī, verī sabhu vadā,",
            "jāɠī kiyāīṁ jama sāṁ, anīta adā,",
            "sāmī rahe sadā, pāṇu varāī pāṇa meṁ.",
        ],
        "hi": [
            "जिसने गुरुगम की गरीबी (विनम्रता) की गदा अपने कंधे पर धारण कर ली,",
            "उसके सबल यत्न से सारे विरोधी और विकार परास्त हो गए;",
            "उसने जागकर यमराज से भी अखंड अभय का व्यवहार साध लिया—",
            "और, सामी कहते हैं, वह सदा अपने आपको अपने स्वरूप में ही लीन किए रहता है!",
        ],
        "en": [
            "Who shoulders the mace of Guru-taught humility,",
            "Wins through sure effort while every foe lies humbled;",
            "Awake, he answers Death itself with undivided grace—",
            "Turning the self back into Self forever, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम की गरीबी-गदा, कंधे जिसने धार,\n"
            "जतन-जीत सब शत्रु गए, हुई विजय अपार;\n"
            "जाग यमों के सामने, साध लिया अखंड—\n"
            "सामी अपने आप में, लीन रहा निस्पंद!"
        ),
        "poetic_en": (
            "Who shoulders humility's quiet mace from the Guru's steady store,\n"
            "Subdues each rival easily and wins the inner war.\n"
            "Awake, he meets even Death itself with calm unbroken style—\n"
            "Folded straight back into Self, says Saami, all the while."
        ),
        "explanation_hi": "विनम्रता की गदा अहंकार को जीतकर साधक को यम-भय से भी मुक्त कर आत्म-लीन बनाती है।",
        "explanation_en": "Humility vanquishes every foe, meeting even mortality with unbroken poise in the Self.",
    },
    {
        "uid": "saami_gurmukh_be_047",
        "sloka_num": 264,
        "orig_sloka_num": 47,
        "sub_section": "Gurmukh (Be)",
        "book_page": 193,
        "pdf_page": 413,
        "variants_note": "clean high-res scan on san_0570.pdf p.413; triplet #46-48",
        "lines_dev": [
            "कंनि जंहिं गदा, गुरगम गरीबीअ जी,",
            "जेती तंहिं जतन री, वेरी सभु वदा,",
            "परचिंता कों पाक थी, बोले प्रेम पदा,",
            "सामी रहे सदा, सुञ वसत जी विच में।",
        ],
        "lines_roman": [
            "kaṁni jaṁhiṁ gadā, guragama garībīa jī,",
            "jetī taṁhiṁ jatana rī, verī sabhu vadā,",
            "paraciṁtā koṁ pāka thī, bole prema padā,",
            "sāmī rahe sadā, suña vasata jī vica meṁ.",
        ],
        "hi": [
            "जिसने गुरुगम की विनम्रता की गदा कंधे पर धारण कर ली,",
            "उसने अपने साधना-यत्न से सारे विरोधियों को वश कर लिया;",
            "अब दूसरों की चिंता से बिल्कुल पाक होकर वह प्रेम के ही पद बोलता है—",
            "और, सामी कहते हैं, सदा शून्य-वस्तु (परम तत्व) के भीतर ही निवास करता है!",
        ],
        "en": [
            "Who shoulders the mace of Guru-taught humility,",
            "Conquers every adversary through disciplined care;",
            "Clean of worrying over others, he speaks only lines of love—",
            "Abiding forever inside that silent Real Substance, says Saami!",
        ],
        "poetic_hi": (
            "कंधे धरी गरीबी-गदा, गुरगम दीनी डोर,\n"
            "जतन-शक्ति सब शत्रु थमे, हुआ शमन घनघोर;\n"
            "परचिंता से पाक हो, गावे प्रेम के पात—\n"
            "शून्य-वस्तु में सामी रमे, आठों पहर प्रभात!"
        ),
        "poetic_en": (
            "Humility's firm mace on shoulder, Guru's steady grace,\n"
            "Every rival yields before his quiet, even pace.\n"
            "Free of brooding over others, he speaks sweet songs of love—\n"
            "Housed inside the silent Real, says Saami, clear above."
        ),
        "explanation_hi": "दूसरों की व्यर्थ चिंता से मुक्त विनम्र साधक केवल प्रेम-वाणी बोलता और शून्य-तत्व में रहता है।",
        "explanation_en": "Dropping anxious fixation on others opens the voice to love and steadies the heart in silence.",
    },
    {
        "uid": "saami_gurmukh_be_048",
        "sloka_num": 265,
        "orig_sloka_num": 48,
        "sub_section": "Gurmukh (Be)",
        "book_page": 193,
        "pdf_page": 413,
        "variants_note": "clean high-res scan on san_0570.pdf p.413; triplet #46-48",
        "lines_dev": [
            "कंनि जंहिं गदा, गुरगम गरीबीअ जी,",
            "जेती तंहिं जतन री, वेरी सभु वदा,",
            "गाईंदो वठे गोठ में, पुछे प्रेम पदा,",
            "सामी रसे सदा, पाणु वराई पाण में।",
        ],
        "lines_roman": [
            "kaṁni jaṁhiṁ gadā, guragama garībīa jī,",
            "jetī taṁhiṁ jatana rī, verī sabhu vadā,",
            "gāīṁdo vaṭhe goṭha meṁ, puche prema padā,",
            "sāmī rase sadā, pāṇu varāī pāṇa meṁ.",
        ],
        "hi": [
            "जिसने गुरुगम की विनम्रता की गदा अपने कंधे पर उठा रखी है,",
            "उसके यत्न से समस्त शत्रु और द्वंद्व शांत हो चुके हैं;",
            "वह अपने गाँव और बस्ती में प्रेम के पद गाता और पूछता फिरता है—",
            "और, सामी कहते हैं, अपने को अपने में समेटकर सदा आनंदित रहता है!",
        ],
        "en": [
            "Who carries the mace of Guru-taught humility,",
            "Sees every enemy bow down before steady effort;",
            "He sings and asks of love's own verses right across the village—",
            "Delighting forever, folded back inside the Self, says Saami!",
        ],
        "poetic_hi": (
            "गुरगम-गरीबी गदा धरे, साधे निश्चय-बान,\n"
            "शत्रु सारे जीत लिए, मिटा सभी अभिमान;\n"
            "गाँव-बस्ती गाए फिरे, पूछे प्रेम के गीत—\n"
            "अपने में सिमटा सामी, रसे सदा रसमतीत!"
        ),
        "poetic_en": (
            "Bearing the mace of humble grace, steady in every stride,\n"
            "All noisy rivals fall asleep beside the vanquished pride.\n"
            "Right through the village lane he sings and asks of love's own art—\n"
            "Richly pleased inside the Self, says Saami, whole at heart."
        ),
        "explanation_hi": "सच्चा विनम्र साधक जगत से भागने के बजाय गाँव-बस्ती में प्रेम बांटता हुआ भीतर से आत्म-लीन रहता है।",
        "explanation_en": "True humility neither flees nor boasts; it sings of love right inside the village while resting in Self.",
    },
    {
        "uid": "saami_gurmukh_be_049",
        "sloka_num": 266,
        "orig_sloka_num": 49,
        "sub_section": "Gurmukh (Be)",
        "book_page": 194,
        "pdf_page": 414,
        "variants_note": "clean scan on san_0570.pdf p.414; #50 on same page is a near-identical print doublet (चित ते / लाल जी vs चित में / लअल जी) and footnote 1 glosses आभा = झलक",
        "lines_dev": [
            "गुरमुख गरसती, मसति रहे महराण में,",
            "चढ़े जंहिंजे चित में, महबति जी मसती,",
            "सूखमु थियो सामी चए, मारे मन हसती,",
            "ॼाणी सुञ वसती, आभा अनीत लअल जी।",
        ],
        "lines_roman": [
            "guramukha garasatī, masati rahe maharāṇa meṁ,",
            "caṛhe jaṁhiṁje cita meṁ, mahabati jī masatī,",
            "sūkhamu thiyo sāmī cae, māre mana hasatī,",
            "ʝāṇī suña vasatī, ābhā anīta laala jī.",
        ],
        "hi": [
            "गृहस्थ होकर भी गुरमुख सदा मेहराण (अनंत सागर) में मस्त रहता है,",
            "जिसके चित्त पर सच्ची महब्बत की खुमारी चढ़ी रहती है;",
            "सामी कहते हैं, वह मन के अहंकारी हाथी को मारकर सूक्ष्म हो गया—",
            "और शून्य-बस्ती में उस अखंड लाल (माणिक्य) की झलक को पहचान लिया!",
        ],
        "en": [
            "Even as a householder, the Gurmukh stays drunk in Mihran's ocean,",
            "His heart lifted high on pure love's intoxication;",
            "Slaying the wild elephant of mind, he grows subtle, says Saami—",
            "Recognizing inside silent space the boundless ruby's flash!",
        ],
        "poetic_hi": (
            "गृहस्थ होकर गुरमुख मस्त, रहे महराण के नीर,\n"
            "चित्त चढ़ी महब्बत की, गहरी लहर गंभीर;\n"
            "मन-हाथी मारा सामी, सूक्ष्म हुई पहचान—\n"
            "शून्य-बस्ती में लख लिया, अखंड लाल की शान!"
        ),
        "poetic_en": (
            "Householder still, the Gurmukh swims the roaring Mihran tide,\n"
            "Lifted on love's pure rapture burning steadily inside.\n"
            "Down goes the roaring elephant of mind, and thin he grows—\n"
            "Where in the empty town the timeless ruby softly glows."
        ),
        "explanation_hi": "गृहस्थ-जीवन बाधक नहीं; मन-हाथी को वश में करने वाला साधक भीतर शून्य में अखंड माणिक्य की झलक पाता है।",
        "explanation_en": "Household life cannot confine the Gurmukh who tames mind's elephant and spots the ruby's gleam inside stillness.",
    },
    {
        "uid": "saami_gurmukh_be_051",
        "sloka_num": 267,
        "orig_sloka_num": 51,
        "sub_section": "Gurmukh (Be)",
        "book_page": 194,
        "pdf_page": 414,
        "variants_note": "clean scan on san_0570.pdf p.414; footnote || glosses अजगैबी = from the Unseen",
        "lines_dev": [
            "गुरमुख गरसती, पासे थी न बीअ कों,",
            "जंहिंखे अजगैबी चढ़े, महबति जी मसती,",
            "सूखमु थियो सामी चए, मारे मन हसती,",
            "ॼाणी सुञ वसती, आभा अनीत लअल जी।",
        ],
        "lines_roman": [
            "guramukha garasatī, pāse thī n bīa koṁ,",
            "jaṁhiṁkhe ajagaibī caṛhe, mahabati jī masatī,",
            "sūkhamu thiyo sāmī cae, māre mana hasatī,",
            "ʝāṇī suña vasatī, ābhā anīta laala jī.",
        ],
        "hi": [
            "सच्चा गृहस्थ गुरमुख कभी किसी दूसरे की तरफ़ नहीं मुड़ता,",
            "जिस पर अदृश्य (अज़ग़ैबी) लोक से महब्बत की मस्ती बरस पड़ी हो;",
            "सामी कहते हैं, वह मन के मतवाले हाथी को मारकर सूक्ष्म हो गया—",
            "और शून्य के नगर में अखंड रत्न की झलक का साक्षात्कार कर बैठा!",
        ],
        "en": [
            "The householder Gurmukh never drifts aside toward another,",
            "When intoxication of pure love pours down from the Unseen;",
            "Subduing mind's huge elephant, he turns subtle, says Saami—",
            "Spotting inside the empty town the timeless ruby's shine!",
        ],
        "poetic_hi": (
            "गृहस्थ गुरमुख नहीं मुड़े, कभी दूसरे द्वार,\n"
            "अज़ग़ैबी महब्बत चढ़ी, उस पर अनंत-धार;\n"
            "मन-हाथी को साध लिया, सूक्ष्म बना सुजान—\n"
            "शून्य-नगर झलके सदा, सामी लाल-निशान!"
        ),
        "poetic_en": (
            "No second idol turns the householder Gurmukh from his lane,\n"
            "Once love from the Unseen descends like wild unbroken rain.\n"
            "Mind's lumbering beast is tamed away; he passes clean and bright—\n"
            "To mark inside the empty town the timeless ruby's light."
        ),
        "explanation_hi": "अदृश्य सत्ता की कृपा से चढ़ा प्रेम-रंग गृहस्थ को एकाग्र रखकर सूक्ष्म आत्म-दर्शन कराता है।",
        "explanation_en": "Grace from the Unseen steadies the householder's gaze exclusively upon the inner jewel.",
    },
    {
        "uid": "saami_gurmukh_be_052",
        "sloka_num": 268,
        "orig_sloka_num": 52,
        "sub_section": "Gurmukh (Be)",
        "book_page": 195,
        "pdf_page": 415,
        "variants_note": "3-line triplet; clean high-res scan on san_0570.pdf p.415",
        "lines_dev": [
            "राज जोगु बिइ, गुरमुख ॼाणे सम सदा,",
            "जंहिंखे सार सरूप जी, सामी सधि पेई,",
            "संसा सिपेई, मेटी वेनो महल में।",
        ],
        "lines_roman": [
            "rāja jogu bii, guramukha ʝāṇe sama sadā,",
            "jaṁhiṁkhe sāra sarūpa jī, sāmī sadhi peī,",
            "saṁsā sipeī, meṭī veno mahala meṁ.",
        ],
        "hi": [
            "गुरमुख राज और योग — दोनों अवस्थाओं को सदा समान मानता है,",
            "जिसे, सामी कहते हैं, अपने सार-स्वरूप की सच्ची सुधि आ गई हो;",
            "वह अपने सारे संशय मिटाकर परम आत्म-महल में प्रवेश कर जाता है!",
        ],
        "en": [
            "Both kingship and yoga look exactly the same to a Gurmukh,",
            "Once memory of essential Being awakens inside, says Saami;",
            "Wiping away every single doubt, he walks straight into the Palace!",
        ],
        "poetic_hi": (
            "राज और जोग दोनों को, गुरमुख लखे समान,\n"
            "सामी जिसको आ गई, निज-सरूप पहचान;\n"
            "सारे संशय मिटाकर, पहुँचा महल मझार!"
        ),
        "poetic_en": (
            "A crown and monk's robe weigh the same in steady Gurmukh sight;\n"
            "Once Self-remembrance wakes, says Saami, calm and clear as light,\n"
            "All stubborn doubts dissolve away before the Palace door."
        ),
        "explanation_hi": "आत्म-सुधि जागने पर वैभव (राज) और वैराग्य (योग) दोनों में कोई ऊँच-नीच नहीं रहता।",
        "explanation_en": "Once essential Being is remembered, worldly rule and renunciation carry equal stillness.",
    },
    {
        "uid": "saami_gurmukh_be_053",
        "sloka_num": 269,
        "orig_sloka_num": 53,
        "sub_section": "Gurmukh (Be)",
        "book_page": 195,
        "pdf_page": 415,
        "variants_note": "clean high-res scan on san_0570.pdf p.415",
        "lines_dev": [
            "भटीअ ते हसवारु, सदा रहे को सूरमो,",
            "जंहिंखे ॾिनी सतिगुरूअ, अनीत मति अपारु,",
            "बिहे ॾिठाईं पाण में, दोसत जो दीदारु,",
            "ॼाणे सभु संसारु, सुपने जो सामी चए।",
        ],
        "lines_roman": [
            "bhaṭīa te hasavāru, sadā rahe ko sūramo,",
            "jaṁhiṁkhe ɗinī satigurūa, anīta mati apāru,",
            "bihe ɗiṭhāīṁ pāṇa meṁ, dosata jo dīdāru,",
            "ʝāṇe sabhu saṁsāru, supane jo sāmī cae.",
        ],
        "hi": [
            "ऊँचे टीले (भट्टी/रण-मंच) पर कोई शूरवीर सदा सवारी किए रहता है,",
            "जिसे सद्गुरु ने असीम और अखंड बुद्धि प्रदान कर दी हो;",
            "वह अपने भीतर ही बैठकर प्रियतम का प्रत्यक्ष दीदार करता है—",
            "और, सामी कहते हैं, इस पूरे संसार को केवल एक सपना मानता है!",
        ],
        "en": [
            "High upon the ridge, a fearless rider keeps his saddle,",
            "Given boundless, undivided vision by the True Guru;",
            "Sitting still inside himself, he gazes on the Friend—",
            "Knowing this whole bustling world is only a dream, says Saami!",
        ],
        "poetic_hi": (
            "ऊँचे टीले चढ़ सदा, रहे वीर असवार,\n"
            "सतिगुरु दीनी बुद्धि उसे, अखंड और अपार;\n"
            "बैठ निज-घट देख लिया, प्रियतम का दीदार—\n"
            "सपने जैसा जगत सब, सामी लखे विचार!"
        ),
        "poetic_en": (
            "High on the desert ridge a rider keeps his reins in hand,\n"
            "Blessed by the Guru with a mind no fence can ever span.\n"
            "Resting quietly inside, he greets the Lover's gleam—\n"
            "Seeing this whole spinning world, says Saami, as a dream."
        ),
        "explanation_hi": "गुरु-दत्त अखंड विवेक का योद्धा अपने भीतर प्रियतम को देखता है और संसार को स्वप्नवत् जानता है।",
        "explanation_en": "Elevated by Guru-wisdom, the hero sees the Beloved within and treats the world like a passing dream.",
    },
    {
        "uid": "saami_gurmukh_be_054",
        "sloka_num": 270,
        "orig_sloka_num": 54,
        "sub_section": "Gurmukh (Be)",
        "book_page": 195,
        "pdf_page": 415,
        "variants_note": "clean high-res scan on san_0570.pdf p.415",
        "lines_dev": [
            "तंहिंखे खबर करे, पेई पद अगम जी,",
            "जंहिं ॾिखिआ दाति गुरूअ जी, हिरदे मंझि धरे,",
            "कटी सटियाईं सर तों, सामी भरम भरे,",
            "सत सिदि तरी, सुमेहिओ सुखपति सेज ते।",
        ],
        "lines_roman": [
            "taṁhiṁkhe khabara kare, peī pada agama jī,",
            "jaṁhiṁ ɗikhiā dāti gurūa jī, hirade maṁjhi dhare,",
            "kaṭī saṭiyāīṁ sara toṁ, sāmī bharama bhare,",
            "sata sidi tarī, sumehiyo sukhapati seja te.",
        ],
        "hi": [
            "अगम्य परम पद की सीधी खबर उसी को प्राप्त होती है,",
            "जिसने गुरु की दीक्षा और दात को अपने हृदय में सँजोकर रख लिया;",
            "सामी कहते हैं, उसने भरम से भरे सारे बोझ सिर से काटकर फेंक दिए—",
            "और सत्य-सिद्धि पार उतरकर आनंद-स्वामी की सेज पर विश्राम किया!",
        ],
        "en": [
            "Tidings of the unreachable station arrive directly to one",
            "Who treasures the Guru's initiation-gift deep inside the heart;",
            "He slices off and pitches illusion's load right off his head, says Saami—",
            "Crossing cleanly into Truth to sleep on Joy's own bed!",
        ],
        "poetic_hi": (
            "अगम पद की खबर मिले, केवल उस ही जीव,\n"
            "गुरु-दीक्षा दिल में धरे, सींच सदा सद-नीव;\n"
            "भरम-भार सिर काटकर, सामी दिया उछाल—\n"
            "सत-सिदि तर सुख-सेज पर, सोया परम-निहाल!"
        ),
        "poetic_en": (
            "News of that far, unreachable home comes straight into the chest\n"
            "That guards the Guru's living gift as its one sacred guest.\n"
            "Slicing illusion off the crown, says Saami, bold and clear—\n"
            "He crosses into real repose with Joy forever near."
        ),
        "explanation_hi": "गुरु-दीक्षा को हृदय में धारण करने से भ्रम का बोझ हटता है और जीवन आनंद-शय्या पर विश्राम पाता है।",
        "explanation_en": "Guarding the Guru's gift inside the heart sheds delusion's burden and opens unbroken rest.",
    },
    {
        "uid": "saami_gurmukh_be_055",
        "sloka_num": 271,
        "orig_sloka_num": 55,
        "sub_section": "Gurmukh (Be)",
        "book_page": 196,
        "pdf_page": 416,
        "variants_note": "clean high-res scan on san_0570.pdf p.416",
        "lines_dev": [
            "ॼाणियो कीन चकी, दरि दरि दीवाननि जां,",
            "ॾिखिआ दाति गुरूअ जी, महकम मनि रखी,",
            "अंदर बाहर आतमा, सामी सम लखी,",
            "चेतन रसु चखी, लनू लनू लाल गुलाल थी।",
        ],
        "lines_roman": [
            "ʝāṇiyo kīna cakī, dari dari dīvānani jāṁ,",
            "ɗikhiā dāti gurūa jī, mahakama mani rakhī,",
            "aṁdara bāhara ātamā, sāmī sama lakhī,",
            "cetana rasu cakhī, lanū lanū lāla gulāla thī.",
        ],
        "hi": [
            "जिसने दर-दर राजाओं और दरबारियों की चक्की का धक्का बिल्कुल नहीं चखा,",
            "और गुरु की दीक्षा-दात को अपने मन में मज़बूती से थामे रखा;",
            "सामी कहते हैं, उसने भीतर और बाहर एक ही सम आत्मा को पहचान लिया—",
            "और चेतन-रस चखकर उसका रोम-रोम लाल-गुलाल के रंग में रँग गया!",
        ],
        "en": [
            "Never begging door-to-door beneath the grind of worldly courts,",
            "Holding the Guru's initiation-gift tightly in the mind;",
            "He saw the same Self shining inside and out, says Saami—",
            "Tasting pure awareness until every hair turned crimson red!",
        ],
        "poetic_hi": (
            "दर-दर की चक्की तजी, राज-दरबार की दौड़,\n"
            "गुरु-दीक्षा दृढ़ मन रखी, सामी निश्चय-छोर;\n"
            "भीतर-बाहर एक ही, आत्मा लखी समान—\n"
            "चेतन-रस चख रोम-रोम, रंग गया लाल गुलान!"
        ),
        "poetic_en": (
            "No begging round the lords' cold doors, no grinding courtly round;\n"
            "He kept the Guru's steady gift intact on inner ground.\n"
            "One single Self inside, without, shines evenly to view—\n"
            "Awareness tasted till each pore blazed deep vermilion hue."
        ),
        "explanation_hi": "संसार के दरबारों की जी-हुजूरी छोड़कर गुरु-दीक्षा संभालने वाले का रोम-रोम आत्म-रस में रँग जाता है।",
        "explanation_en": "Refusing flattery at worldly courts preserves the inner gift until every pore glows with consciousness.",
    },
    {
        "uid": "saami_gurmukh_be_056",
        "sloka_num": 272,
        "orig_sloka_num": 56,
        "sub_section": "Gurmukh (Be)",
        "book_page": 196,
        "pdf_page": 416,
        "variants_note": "clean high-res scan on san_0570.pdf p.416",
        "lines_dev": [
            "दउलति दरद वंदी, सतिगुरु ॾिनी सिक खे,",
            "सभु घटि ॾिसे सुपिरीन, छॾे खुद-पसंदी,",
            "कंहिंखे चवे कीनकी, मुंह सां चॻी मंदी,",
            "हरदम हथ बंधी, सेवा करे सामी चए।",
        ],
        "lines_roman": [
            "daulati darada vaṁdī, satiguru ɗinī sika khe,",
            "sabhu ghaṭi ɗise supirīna, chaɗe khuda-pasaṁdī,",
            "kaṁhiṁkhe cave kīnakī, muṁha sāṁ caɠī maṁdī,",
            "haradama hatha baṁdhī, sevā kare sāmī cae.",
        ],
        "hi": [
            "सद्गुरु ने प्रेम और लगन के बदले उसे करुणा-दर्द की सच्ची दौलत दे दी,",
            "अब वह आत्म-प्रशंसा त्यागकर हर घट में अपने प्रियतम को देखता है;",
            "वह अपने मुँह से किसी को भी अच्छी या बुरी कड़वी बात नहीं कहता—",
            "और, सामी कहते हैं, हरदम हाथ जोड़कर सबकी सेवा करता रहता है!",
        ],
        "en": [
            "To true longing, the Guru hands the wealth of tender compassion,",
            "Dropping self-conceit to spot the Beloved in every frame;",
            "He never lets a sharp or judgmental word cross his lips—",
            "Hands folded every single moment in quiet service, says Saami!",
        ],
        "poetic_hi": (
            "सतिगुरु ने सिक-लगन को, दी करुणा की धरोहर,\n"
            "ख़ुद-पसंदी छोड़ लखा, घट-घट पीतम-मोहर;\n"
            "भला-बुरा मुख से नहीं, बोले कड़वी बात—\n"
            "हरदम कर जोड़े खड़ा, सामी सेवा साथ!"
        ),
        "poetic_en": (
            "For faithful longing, the Guru pays a coin of tender ache;\n"
            "Pride drops away when every heart reveals the Lover's make.\n"
            "No lip lets slip a careless slight or verdict on a soul—\n"
            "With folded hands in constant care, says Saami, calm and whole."
        ),
        "explanation_hi": "सच्चा प्रेम अहंकार मिटाकर करुणा, मधुर वाणी और निरंतर निःस्वार्थ सेवा के रूप में प्रकट होता है।",
        "explanation_en": "Genuine spiritual wealth shows up as humility, guarded speech, and tireless folded-hand service.",
    },
    {
        "uid": "saami_gurmukh_be_057",
        "sloka_num": 273,
        "orig_sloka_num": 57,
        "sub_section": "Gurmukh (Be)",
        "book_page": 196,
        "pdf_page": 416,
        "variants_note": "clean high-res scan on san_0570.pdf p.416",
        "lines_dev": [
            "दरसियो दउलतिवंदु, रही उदारु अंदर में,",
            "समझे जंहिं सामी चए, ताणीअ पेंते तंदु,",
            "माणे नित मरम सां, अनंद जो आनंदु,",
            "जिअँ मिसरीअ जो कंदु, सभ जो मुंह मिठो करे।",
        ],
        "lines_roman": [
            "darasiyo daulativaṁdu, rahī udāru aṁdara meṁ,",
            "samajhe jaṁhiṁ sāmī cae, tāṇīa peṁte taṁdu,",
            "māṇe nita marama sāṁ, anaṁda jo anaṁdu,",
            "jiaṁ misarīa jo kaṁdu, sabha jo muṁha miṭho kare.",
        ],
        "hi": [
            "वह दर्शन-संपन्न साधक भीतर से उदार और निःस्पृह बना रहता है,",
            "जिसने, सामी कहते हैं, संसार के ताने-बाने के भीतर एक ही सूत्र को समझ लिया;",
            "वह विवेक-मर्म के साथ नित्य परम आनंद का आनंद भोगता है—",
            "जैसे मिश्री की डली सहज ही हर किसी का मुँह मीठा कर देती है!",
        ],
        "en": [
            "Rich with Vision, he stays wide-hearted and free inside,",
            "Understanding the single thread running through warp and weft, says Saami;",
            "With quiet insight he drinks forever the joy inside all joy—",
            "Just as rock-sugar sweetens the mouth of everyone it meets!",
        ],
        "poetic_hi": (
            "दरस-धनी रहता सदा, अंतर से उदार,\n"
            "ताना-बाना बीच में, समझा इक ही तार;\n"
            "मर्म-सहित नित भोगता, आनंद का आनंद—\n"
            "मिसरी की डली भाँति ही, मीठा करे सकल छंद!"
        ),
        "poetic_en": (
            "Wealthy with Vision, open-hearted, easy in his grace,\n"
            "He sees one thread run through the loom of time and shifting place.\n"
            "With quiet insight he drinks deep the bliss inside all bliss—\n"
            "Like crystal sugar sweetening every tongue without amiss."
        ),
        "explanation_hi": "जगत के ताने-बाने में एक सूत्र देखने वाला ज्ञानी मिश्री की तरह सबके जीवन में मधुरता घोलता है।",
        "explanation_en": "Knowing one thread weaves the entire cosmos turns a sage into rock-sugar sweetening every encounter.",
    },
    {
        "uid": "saami_gurmukh_be_058",
        "sloka_num": 274,
        "orig_sloka_num": 58,
        "sub_section": "Gurmukh (Be)",
        "book_page": 197,
        "pdf_page": 417,
        "variants_note": "clean scan on san_0570.pdf p.417; footnote 1 glosses काधो = tasty food",
        "lines_dev": [
            "सरंदीअ कों टालो, विरलो को गुरमुख करे,",
            "काधो जंहिं कमिआ सां, निजु निरभो निवालो,",
            "सती वधाए सरब गति, कलपित कसालो,",
            "सम सीतल सुकालो, सामी रहे शियाउ में।",
        ],
        "lines_roman": [
            "saraṁdīa koṁ ṭālo, viralo ko guramukha kare,",
            "kādho jaṁhiṁ kamiā sāṁ, niju nirabho nivālo,",
            "satī vadhāe saraba gati, kalapita kasālo,",
            "sama sītala sukālo, sāmī rahe śiyāu meṁ.",
        ],
        "hi": [
            "साधन-संपन्नता और वैभव को कोई विरला ही गुरमुख ठुकरा सकता है,",
            "जिसने शुद्ध कमाई से अपना निर्भय निवाला खाया है;",
            "सत्य-मार्ग से ही वह सर्व-गति बढ़ाता है और कल्पना के झंझटों से पार जाता है—",
            "और, सामी कहते हैं, सम, शीतल और सुकाल-भाव में परम तत्व के संग रहता है!",
        ],
        "en": [
            "Only a rare Gurmukh pushes aside abundance and ease,",
            "Eating only the fearless morsel earned by honest hands;",
            "Growing in truth beyond imagined struggle and strain—",
            "Cool, even, and abundant inside Real Substance, says Saami!",
        ],
        "poetic_hi": (
            "संपदा का लोभ भी, विरला गुरमुख टाल,\n"
            "नेक-कमाई निर्भय खाए, सादा निवाला थाल;\n"
            "सत्य चल बढ़ाए सरब गति, कलपित क्लेश मिटाय—\n"
            "सम-शीतल सुकाल में, सामी रहे समाय!"
        ),
        "poetic_en": (
            "Rare is the Gurmukh who waves wealth and easy pomp away,\n"
            "Dining on fearless bread earned straight by honest work each day.\n"
            "True living lifts him past the grind of phantom grief and strain—\n"
            "Cool, balanced, rich inside the Real, says Saami, clear as rain."
        ),
        "explanation_hi": "वैभव की अपेक्षा ईमानदारी का सादा निवाला और सम-शीतल चित्त ही साधक को सच्चा सुकाल देता है।",
        "explanation_en": "Refusing luxury for honest bread cools restlessness and grants true inward abundance.",
    },
    {
        "uid": "saami_gurmukh_be_059",
        "sloka_num": 275,
        "orig_sloka_num": 59,
        "sub_section": "Gurmukh (Be)",
        "book_page": 197,
        "pdf_page": 417,
        "variants_note": "clean high-res scan on san_0570.pdf p.417; invokes Ain-al-Haq",
        "lines_dev": [
            "पाड़े कियो परख, मुरशिद ख़ास मुरीद खे,",
            "रखे न राईअ जेतिरो, तमअ सां तअलुकु,",
            "पांहिंजी अखिअनि पाण खे, ॾिसे थियो लाशकु,",
            "हरदम ऐन-अल-हक़ु, बानीअ बोले बल सां।",
        ],
        "lines_roman": [
            "pāṛe kiyo parakha, murashida ḵẖāsa murīda khe,",
            "rakhe n rāīa jetiro, tamaa sāṁ taaluku,",
            "pāṁhiṁjī akhiani pāṇa khe, ɗise thiyo lāśaku,",
            "haradama aina-ala-haqu, bānīa bole bala sāṁ.",
        ],
        "hi": [
            "सच्चे मुर्शिद ने अपने ख़ास मुरीद को परखकर पूर्ण रूप से पक्का कर दिया,",
            "जिसने लालच से राई के दाने बराबर भी संबंध नहीं रखा;",
            "अपनी ही आँखों से स्वयं को देखकर वह पूर्णतः निःसंशय (ला-शक) हो गया—",
            "और अब हरदम पूरे बल के साथ 'ऐन-अल-हक़' (मैं वही सत्य हूँ) की वाणी बोलता है!",
        ],
        "en": [
            "The true Master tested his chosen disciple thoroughly,",
            "Keeping not even a mustard-seed tie to greed;",
            "Seeing himself with his own eyes, he grew free of every doubt—",
            "Speaking 'Ain-al-Haq' (the very Truth) with steady strength each breath!",
        ],
        "poetic_hi": (
            "मुर्शिद परखकर पक्का किया, अपने ख़ास मुरीद,\n"
            "राई जितना लोभ भी, रखा न मन की दीद;\n"
            "निज-आँखों निज को लखा, मिटा सभी संदेह—\n"
            "'ऐन-अल-हक़' हरदम बोले, निडर-निशंक-सनेह!"
        ),
        "poetic_en": (
            "The Master tried his chosen student straight down to the bone;\n"
            "No mustard-seed of clinging greed survived to call its own.\n"
            "Seeing himself with open eyes, all nagging doubts fell flat—\n"
            "He cries 'Very Truth!' each living breath, unafraid of what."
        ),
        "explanation_hi": "लोभ से राई भर भी नाता न रखकर आत्म-साक्षात्कार करने वाला साधक निर्भय 'ऐन-अल-हक़' का साक्षी बनता है।",
        "explanation_en": "Testing away the last grain of greed turns the seeker into a fearless witness of Truth itself.",
    },
    {
        "uid": "saami_gurmukh_be_060",
        "sloka_num": 276,
        "orig_sloka_num": 60,
        "sub_section": "Gurmukh (Be)",
        "book_page": 197,
        "pdf_page": 417,
        "variants_note": "closes Chapter 12 (Gurmukh)! clean high-res scan on san_0570.pdf p.417",
        "lines_dev": [
            "सो गुरमुख गियानी, सो जोॻेसरु जग में,",
            "जंहिं सामी ॻाल्ह सही कई, हिकड़ी हक़ानी,",
            "जगत ॾिसे जानीअ में, जगत में जानी,",
            "सिआणप नादानी, सटी वेनो सर ते।",
        ],
        "lines_roman": [
            "so guramukha giyānī, so joɠesaru jaga meṁ,",
            "jaṁhiṁ sāmī ɠālha sahī kaī, hikaṛī haqānī,",
            "jagata ɗise jānīa meṁ, jagata meṁ jānī,",
            "siyāṇapa nādānī, saṭī veno sara te.",
        ],
        "hi": [
            "वही सच्चा गुरमुख ज्ञानी है और वही जगत में सबसे बड़ा योगेश्वर है,",
            "जिसने, सामी कहते हैं, एक ही परम सत्य की बात ठीक-ठीक समझ ली;",
            "वह पूरे जगत को प्रियतम में देखता है और प्रियतम को पूरे जगत में—",
            "और अपनी चतुराई तथा नादानी दोनों को एक साथ सरोवर/दरिया में फेंक देता है!",
        ],
        "en": [
            "That one is the wise Gurmukh, the supreme yogi in the world,",
            "Who grasped the one single word of Truth cleanly, says Saami;",
            "Seeing the cosmos inside the Beloved and the Beloved in the cosmos—",
            "Tossing cleverness and foolishness together straight into the stream!",
        ],
        "poetic_hi": (
            "वही गुरमुख ज्ञानी बड़ा, वही योगेश्वर जान,\n"
            "जिसने इक हक़-बात की, सामी की पहचान;\n"
            "जग देखे जानी बीच में, जानी जगत मझार—\n"
            "चतुराई और मूर्खता, फेंकी सरिता-धार!"
        ),
        "poetic_en": (
            "Call that one sage and master yogi across the entire earth,\n"
            "Who caught the single word of Truth that proves all living worth.\n"
            "The world lives in the Lover's heart, the Lover in the world—\n"
            "Both wit and folly swept away, into the river hurled."
        ),
        "explanation_hi": "जगत और प्रियतम को परस्पर एक ही देख लेने पर चालाकी और मूर्खता दोनों के द्वंद्व नदी में बह जाते हैं।",
        "explanation_en": "Seeing world and Beloved inside one another releases both cleverness and folly into the river.",
    },
]
