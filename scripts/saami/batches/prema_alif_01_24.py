#!/usr/bin/env python3
"""Batch 5.9a: Prema (Alif) #1-24 (san_0570.pdf pp.569-576, book pp.60-67, Part 2).

Launches Chapter 16 'prema' (UID 'saami_ang_16_prema', id=16) — standalone
45-page chapter in san_0570 (pp.569-613) between Sika and Nehu.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "prema"
CHAPTER_UID = "saami_ang_16_prema"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "प्रेम (अलिफ़/बे)",
    "id": 16,
    "title": "प्रेम (Prema — Divine Love)",
    "theme": "ईश्वरीय प्रेम, कृष्ण-मुरली, पतंगा-अग्नि, विरह-मिलन और अद्वैत समर्पण के प्रमाणित श्लोक।",
    "theme_en": "Authenticated slokas on divine love, Krishna's inner flute, moth-and-flame surrender, and non-dual union.",
    "tags": ["प्रेम", "मुरली", "विरह", "समर्पण", "अद्वैत", "part-2"],
    "source_ref": "san_0570 Part 2 (book pp.60-104, PDF pp.569-613): Prema (Alif) & Prema (Be)",
    "commentary": (
        "Standalone Prema chapter from san_0570 Part 2 (pp.569-613), placed between Sika and Nehu in the 1978 edition. "
        "Visually proofed from high-resolution scans with fresh original Hindi/English literal lines, Kabir-style poetic stanzas, and bilingual explanations."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_prema_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Prema (Alif)",
        "book_page": 60,
        "pdf_page": 569,
        "variants_note": "fn.1 अवसरा = वक़्त, मौक़ा (right moment/opportunity)",
        "lines_dev": [
            "आउ त पियारियां, भरी पियालो प्रेम जो,",
            "सामी हिन अवसरा में, तनु मनु सभु तारियां,",
            "दह दिस ॾेखारियां, अनीथ पुरखु अखिन सां।",
        ],
        "lines_roman": [
            "āu ta piyāriyāṁ, bharī piyālo prema jo,",
            "sāmī hina avasarā meṁ, tanu manu sabhu tāriyāṁ,",
            "daha disa ɗekhāriyāṁ, anītha purakhu akhina sāṁ.",
        ],
        "hi": [
            "आ, मैं तुझे प्रेम का भरा हुआ प्याला पिला दूँ!",
            "सामी कहते हैं, इसी सुअवसर पर तेरा तन और मन दोनों पार लगा दूँ—",
            "और इन्हीं आँखों से तुझे दसों दिशाओं में वह असीम पुरुष दिखा दूँ!",
        ],
        "en": [
            "Come, let me pour you a brimming cup of love!",
            "At this very hour, says Saami, I will carry body and mind across—",
            "And let these very eyes behold the Boundless One in all ten directions!",
        ],
        "poetic_hi": (
            "आ, पिला दूँ तुझे प्रेम का भरा प्याला आज,\n"
            "इसी अवसर पर सामी तारूँ तन-मन-काज;\n"
            "दसों दिशाओं में अनीत पुरुष दूँ दिखाय—\n"
            "अपनी आँखों से देख तू, भरम सब मिट जाए।"
        ),
        "poetic_en": (
            "Come over—let me pour you out love's brimming cup today,\n"
            "This very hour I'll ferry flesh and restless mind away.\n"
            "Right with your own two eyes I'll point across the open span—\n"
            "Showing all ten quarters bright with the Unbounded One."
        ),
        "explanation_hi": "प्रेम अध्याय का निमंत्रण: देर मत करो, अभी इसी घड़ी प्याला पियो और दसों दिशाओं में असीम को देखो।",
        "explanation_en": "Opening invitation to Prema: drink now instead of waiting, and watch all ten horizons brighten.",
    },
    {
        "uid": "saami_prema_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Prema (Alif)",
        "book_page": 60,
        "pdf_page": 569,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सभ जी घरि आहे, प्रेम पदारथु राम धनु,",
            "सामी ॾिसी कोड़ को, मुंहु मोड़ि पाए,",
            "सतिगुरु लखाए, त ॾिसी पदु अखिन सां।",
        ],
        "lines_roman": [
            "sabha jī ghari āhe, prema padārathu rāma dhanu,",
            "sāmī ɗisī koṛa ko, muṁhu moṛi pāe,",
            "satiguru lakhāe, ta ɗisī padu akhina sāṁ.",
        ],
        "hi": [
            "प्रेम का अनमोल पदार्थ और राम-धन तो हर किसी के अपने घर में मौजूद है;",
            "पर सामी कहते हैं, कोई विरला ही बाहर से मुँह मोड़कर उसे भीतर खोज पाता है।",
            "जब सतगुरु वह राह दिखा देते हैं तो वह परम पद अपनी आँखों से प्रत्यक्ष दिख जाता है!",
        ],
        "en": [
            "The treasure of love and wealth of Ram sit inside everyone's home;",
            "Only a rare soul among millions turns the face around to claim it, says Saami.",
            "When the true Guru points it out, these very eyes behold that state directly!",
        ],
        "poetic_hi": (
            "सबके घर में ही पड़ा प्रेम-राम का धन,\n"
            "सामी करोड़ों में विरला मोड़ देखे निज मन;\n"
            "सतगुरु ज्यों राह दिखा देवें अपार—\n"
            "अपनी आँखों से दिखे वह सच्चा पद-द्वार।"
        ),
        "poetic_en": (
            "Love's heirloom and Ram's treasury sit safe in every hall,\n"
            "Yet scarcely one in millions turns away from noise to call.\n"
            "The moment the true Guru tips the curtain slightly back—\n"
            "Your own eyes spot the luminous prize right on the native track."
        ),
        "explanation_hi": "'सभ जी घरि आहे'—खज़ाना किसी पड़ोसी या दूर देश में नहीं, सबके अपने घर में पड़ा है; बस मुड़कर देखने भर की देर है।",
        "explanation_en": "No treasure hunt abroad—love's gold sits inside every house; turn around once and look.",
    },
    {
        "uid": "saami_prema_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Prema (Alif)",
        "book_page": 60,
        "pdf_page": 569,
        "variants_note": "Part 2 Prema (Alif) #3",
        "lines_dev": [
            "पीतो जंहिं पिनी, पाक पियालो प्रेम जो,",
            "सटिया तंहिं संसार जा, चका सभ चिनी,",
            "सदा रहे सामी चए, पाणी मंझि मिनी,",
            "वेनो मल्ह मठी, दिल ॾेई दिलबर खे।",
        ],
        "lines_roman": [
            "pīto jaṁhiṁ pinī, pāka piyālo prema jo,",
            "saṭiyā taṁhiṁ saṁsāra jā, cakā sabha cinī,",
            "sadā rahe sāmī cae, pāṇī maṁjhi minī,",
            "veno malha maṭhī, dila ɗeī dilabara khe.",
        ],
        "hi": [
            "जिसने प्रेम का पवित्र प्याला भर-भरकर पी लिया,",
            "उसने संसार के सारे कीचड़ और चक्रवाती उलझनें तोड़कर फेंक दीं।",
            "सामी कहते हैं, वह सदा पानी में मछली की तरह आनंद में रहता है—",
            "और अपना दिल दिलबर को सौंपकर निश्चिंत अखाड़ा जमाए बैठा रहता है!",
        ],
        "en": [
            "Who drained the pure goblet of love right down to the lees,",
            "Tossed away every wheel and mud-puddle of the world.",
            "Like a fish inside water, says Saami, they dwell serene forever—",
            "Handing over the whole heart to the Beloved and resting triumphant!",
        ],
        "poetic_hi": (
            "जिसने पी लिया प्रेम का पाक पियाला भर,\n"
            "संसार के कीच-चक्कर सब दिए उसने तर;\n"
            "जल में मछली ज्यों सामी सदा रहे निहाल—\n"
            "दिलबर को दिल दे बैठा, छूटा सब जंजाल।"
        ),
        "poetic_en": (
            "Who drank love's spotless goblet cleanly to the final drop,\n"
            "Kicked mud and spinning circles out past the backyard stop.\n"
            "At home like fish in water, says Saami, calm and free—\n"
            "Handing the heart to the Beloved in quiet victory."
        ),
        "explanation_hi": "'पाणी मंझि मिनी'—मछली को पानी छोड़ना नहीं पड़ता; प्रेमी का मन भी हर क्षण प्रेम के भीतर ही तैरता है।",
        "explanation_en": "Just as a fish never commutes to the ocean, a loving heart swims inside grace non-stop.",
    },
    {
        "uid": "saami_prema_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Prema (Alif)",
        "book_page": 61,
        "pdf_page": 570,
        "variants_note": "Part 2 Prema (Alif) #4; drum-beat proclamation of love",
        "lines_dev": [
            "प्रेमनि पुकारे, पड़ो घुमायो प्रेम जो,",
            "बुधी को बालिण छॾे, धीरु सची धारे,",
            "पाणु वञाई पाण खे, ॾिसी ॾियो बारे,",
            "नारद निवारे, माणे दौर दरस जा।",
        ],
        "lines_roman": [
            "premani pukāre, paṛo ghumāyo prema jo,",
            "budhī ko bāliṇa chaɗe, dhīru sacī dhāre,",
            "pāṇu vañāī pāṇa khe, ɗisī ɗiyo bāre,",
            "nārada nivāre, māṇe daura darasa jā.",
        ],
        "hi": [
            "प्रेमियों ने ऊँची पुकार लगाकर पूरे नगर में प्रेम का ढिंढोरा (नगाड़ा) घुमा दिया!",
            "इसे सुनकर कोई विरला ही बचपना छोड़कर सच्चा धैर्य धारण करता है।",
            "अपने अहं को खोकर जब वह भीतर का दीपक जलाकर देखता है—",
            "तो नारद जैसी भक्ति-मस्ती में दर्शन का उत्सव मनाता है!",
        ],
        "en": [
            "Lovers cried out and marched the drumbeat of love round the town!",
            "Hearing it, a rare soul drops childishness and holds steady courage.",
            "Losing the small self, lighting the lamp right indoors—",
            "They celebrate vision's banquet with Narada's joyful zeal!",
        ],
        "poetic_hi": (
            "प्रेमियों ने घुमा दिया प्रेम का नगाड़ा आज,\n"
            "बचपना छोड़ कोई धरे धीर सच्चा काज;\n"
            "आपा खो के दीप जला देख ले भीतर ही—\n"
            "नारद ज्यों सामी माणे दौर दरस की।"
        ),
        "poetic_en": (
            "Lovers paraded love's loud drumbeat through the marketplace,\n"
            "Hearing it, one rare soul drops silliness for steady grace.\n"
            "Losing little 'me,' lighting a lamp behind the chest—\n"
            "They feast on vision's banquet like Narada, wholly blessed."
        ),
        "explanation_hi": "'पड़ो घुमायो प्रेम जो'—जैसे राजा के ऐलान पर डंका बजता है, वैसे ही संतों ने प्रेम का खुला डंका बजाया है।",
        "explanation_en": "Like a royal herald beating drums down Main Street, saints announce love loud and free.",
    },
    {
        "uid": "saami_prema_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Prema (Alif)",
        "book_page": 61,
        "pdf_page": 570,
        "variants_note": "Part 2 Prema (Alif) #5",
        "lines_dev": [
            "प्रेमी पसारो, करे न कतर जेतरी,",
            "मिटियो जंहिंजे मन मूं, अविद्या अंधारो,",
            "परतखु पूरण आत्मा, ॾिसी ॾेहारो,",
            "मिलियो नियारो, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "premī pasāro, kare na katara jetarī,",
            "miṭiyo jaṁhiṁje mana mūṁ, avidyā aṁdhāro,",
            "paratakhu pūraṇa ātamā, ɗisī ɗehāro,",
            "miliyo niyāro, sadā rahe sāmī cae.",
        ],
        "hi": [
            "सच्चा प्रेमी रत्ती भर भी दिखावटी फैलाव या आडंबर नहीं करता;",
            "उसके मन से अविद्या का सारा अँधेरा मिट चुका होता है।",
            "वह दिन के उजाले में ही प्रत्यक्ष पूर्ण आत्मा के दर्शन कर लेता है—",
            "और सामी कहते हैं, सबसे मिलकर भी सदा न्यारा-अलिप्त बना रहता है!",
        ],
        "en": [
            "A true lover puts on not a single drop of theatrical spread;",
            "Ignorance's darkness has vanished entirely from the mind.",
            "Right in open daylight they see the full, vivid Self—",
            "United yet forever detached, says Saami!",
        ],
        "poetic_hi": (
            "सच्चा प्रेमी रत्ती भर न करे दिखावा-पसार,\n"
            "मिट चुका मन से अविद्या का घोर अंधकार;\n"
            "दिन-उजाले प्रत्यक्ष देखे पूरण आत्माराम—\n"
            "सबसे मिलकर भी सामी रहे न्यारा तमाम।"
        ),
        "poetic_en": (
            "True love never puffs itself in showy carnival glare,\n"
            "Darkness of ignorance cleared off inside the quiet air.\n"
            "In plain midday they see the Whole shining warm and clear—\n"
            "Joined to everyone yet free of clinging anywhere."
        ),
        "explanation_hi": "'करे न कतर जेतरी'—सच्चा प्रेमी कोई तमाशा या बड़ा मंच नहीं सजाता; उजाले में उसका होना ही काफ़ी है।",
        "explanation_en": "Real love skips big stage props—clear daylight makes display unnecessary.",
    },
    {
        "uid": "saami_prema_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Prema (Alif)",
        "book_page": 61,
        "pdf_page": 570,
        "variants_note": "Part 2 Prema (Alif) #6; moth leaping into the flame",
        "lines_dev": [
            "प्रेमी पाणु अची, मुननि जी मजालिस में,",
            "कियो खुलासो करी, जंहिंखे शौक़ु सची,",
            "पतंग जां पाणु छॾी, ॾिसी मचु मची,",
            "सामी रंगि रची, सथ सुपिरिन जी।",
        ],
        "lines_roman": [
            "premī pāṇu acī, munani jī majālisa meṁ,",
            "kiyo khulāso karī, jaṁhiṁkhe śauqu sacī,",
            "pataṁga jāṁ pāṇu chaɗī, ɗisī macu macī,",
            "sāmī raṁgi racī, satha supirina jī.",
        ],
        "hi": [
            "सच्चा प्रेमी स्वयं चलकर मुनियों और संतों की महफ़िल में आया;",
            "जिसके भीतर सच्चा शौक़ था, उसने खुलकर अपना रहस्य पा लिया।",
            "धधकती आग देख पतंगे की तरह उसने अपना आपा त्याग दिया—",
            "और सामी कहते हैं, प्रियतम की संगत के रंग में सदा के लिए रच गया!",
        ],
        "en": [
            "The lover walked right into the assembly of silent sages;",
            "Carrying real ardor, they unlocked the open secret.",
            "Spotting the roaring flame, like a moth they flung self away—",
            "Dyed forever in the Beloved's company, says Saami!",
        ],
        "poetic_hi": (
            "प्रेमी चल के आ गए मुनियों की महफ़िल में,\n"
            "खुल गया राज़ जिन्हें सच्चा शौक़ है दिल में;\n"
            "मच देख पतंगे ज्यों खुद को दिया जला—\n"
            "सामी सुपिरिन रंग में सदा रहा मिल-रचा।"
        ),
        "poetic_en": (
            "The lover stepped directly into the quiet sages' ring,\n"
            "True ardor flipped the latch open on every hidden thing.\n"
            "Like a moth diving at the blaze, small self flew off in flame—\n"
            "Dyed fast inside the Beloved's hue past praise and past blame."
        ),
        "explanation_hi": "'पतंग जां पाणु छॾी'—प्रेम कोई सुरक्षित किनारा नहीं; पतंगे की तरह लौ में कूदना ही मिलन की शर्त है।",
        "explanation_en": "Like a moth hitting the lamp: love refuses to stand outside measuring flame temperature.",
    },
    {
        "uid": "saami_prema_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Prema (Alif)",
        "book_page": 62,
        "pdf_page": 571,
        "variants_note": "Part 2 Prema (Alif) #7",
        "lines_dev": [
            "प्रेमी पियासो, पियास रखी पूरण पिव,",
            "कॾी करे कीनकी, प्रीतम खों पासो,",
            "सामी रहे संसार में, नभ जां निरासो,",
            "कंकरु कोरुवा, कासो, ॼाणे मोलु मिटीअ जो।",
        ],
        "lines_roman": [
            "premī piyāso, piyāsa rakhī pūraṇa piva,",
            "kaɗī kare kīnakī, prītama khoṁ pāso,",
            "sāmī rahe saṁsāra meṁ, nabha jāṁ nirāso,",
            "kaṁkaru koruvā, kāso, ñāṇe molu miṭīa jo.",
        ],
        "hi": [
            "सच्चा प्यासा प्रेमी केवल पूर्ण प्रियतम की ही प्यास रखता है;",
            "वह कभी भी अपने प्रीतम से मुँह नहीं मोड़ता।",
            "सामी कहते हैं, वह आकाश की भाँति निस्पृह होकर संसार में रहता है—",
            "और कंकड़, कौड़ियों तथा काँसे को मिट्टी के मोल समान तुच्छ जानता है!",
        ],
        "en": [
            "The thirsty lover keeps longing purely for the Full Beloved,",
            "Never stepping sideways or turning away from the Friend.",
            "Living through the world desireless as the open sky, says Saami—",
            "They value pebbles, cowries, and brass coins merely at the price of dirt!",
        ],
        "poetic_hi": (
            "प्यासा प्रेमी सदा रखे पूरण पिव की प्यास,\n"
            "कभी न फेरे मुँह कभी अपने प्रीतम पास;\n"
            "सामी नभ ज्यों रहे निरास इस जग बीच—\n"
            "कंकड़-कौड़ी-काँसे सब मिट्टी के सम नीच।"
        ),
        "poetic_en": (
            "The thirsty lover holds one ache: the Full Beloved alone,\n"
            "Never glancing off the path beside the sovereign throne.\n"
            "Free as sky amidst the crowd, untouched by bargain schemes—\n"
            "Cowries, brass, and shiny stones weigh mere dirt in their dreams."
        ),
        "explanation_hi": "जब प्यास पूर्ण प्रियतम की हो तो बाज़ार के सिक्के-कौड़ी खुद-ब-खुद मिट्टी के मोल लगते हैं।",
        "explanation_en": "Thirst for the Infinite puts a realistic dust-price tag on flashy bronze and shells.",
    },
    {
        "uid": "saami_prema_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Prema (Alif)",
        "book_page": 62,
        "pdf_page": 571,
        "variants_note": "fn.1 हिकड़ो हथियो कुजो (jug/ewer used for ablutions)",
        "lines_dev": [
            "जंहिंजी प्रेम पली, सन्मुख तंहिंजे सुपिरिन,",
            "सामी सुखु सरूप जो, कंहिंखे कीन सले,",
            "परचो रहे पद में, पंजेई दूत दली,",
            "अली अऊं चली, ॼाण वञाई पांहिंजी।",
        ],
        "lines_roman": [
            "jaṁhiṁjī prema palī, sanmukha taṁhiṁje supirina,",
            "sāmī sukhu sarūpa jo, kaṁhiṁkhe kīna sale,",
            "paraco rahe pada meṁ, paṁjeī dūta dalī,",
            "alī aūṁ calī, ñāṇa vañāī pāṁhiṁjī.",
        ],
        "hi": [
            "जिसकी प्रेम-प्यास परिपक्व हो गई, प्रियतम उसके ठीक सन्मुख खड़े रहते हैं;",
            "सामी कहते हैं, वह अपने निज-स्वरूप के सुख का किसी से बखान नहीं करता।",
            "पाँचों विकारों को कुचलकर वह अपने शांत पद में मग्न रहता है,",
            "और ऊँचे-नीचे दिखावे तथा अपनी चालाक समझ को मिटा देता है!",
        ],
        "en": [
            "Whose love ripened fully finds the Beloved standing face to face;",
            "They never brag aloud about their inner bliss, says Saami.",
            "Crushing the five unruly messengers, they rest content in the Goal—",
            "Shedding stiff pride and clever knowing completely!",
        ],
        "poetic_hi": (
            "जिसकी प्रेम-लगन पली, सन्मुख रहें दिलदार,\n"
            "सामी निज-रूप के सुख की करें न डींग प्रचार;\n"
            "पाँचों दूत कुचल रहे शांत पद में लीन—\n"
            "अपनी चतुरता गँवा के हुए परम स्वाधीन।"
        ),
        "poetic_en": (
            "Where love matures, the Friend stands waiting right across the floor,\n"
            "Yet never do they shout a boast out from the open door.\n"
            "Taming the five unruly guides, serene inside the core—\n"
            "They traded clever arrogance for quiet evermore."
        ),
        "explanation_hi": "'कंहिंखे कीन सले'—पक्का प्रेमी पाँचों विकारों को जीतकर चुप रहता है; असली आनंद ढिंढोरा नहीं चाहता।",
        "explanation_en": "Ripe love tames the five inner troublemakers and keeps quiet about its joy.",
    },
    {
        "uid": "saami_prema_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Prema (Alif)",
        "book_page": 62,
        "pdf_page": 571,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "पियाली मां प्रेम जी, वलीआई रहमत,",
            "पीती जन परतीति सां, से थिया मतारा मस्त,",
            "से कचिनि कीन अखत, वेना रहनि हाल में।",
        ],
        "lines_roman": [
            "piyālī māṁ prema jī, valīāī rahamata,",
            "pītī jana paratīti sāṁ, se thiyā matārā masta,",
            "se kacini kīna akhata, venā rahani hāla meṁ.",
        ],
        "hi": [
            "प्रेम के प्याले से ही ईश्वर की भरपूर रहमत बरसती है;",
            "जिन्होंने विश्वास के साथ इसे पी लिया, वे मतवाले और मस्त हो गए।",
            "वे फिर दुनिया के झगड़ों-मुक़दमों में नहीं पड़ते, बस आत्मिक मस्ती (हाल) में बैठे रहते हैं!",
        ],
        "en": [
            "Straight from the goblet of love pours boundless mercy;",
            "Those who drank it in firm faith grew happily intoxicated.",
            "Stepping clear of petty wrangles, they stay seated inside ecstatic calm!",
        ],
        "poetic_hi": (
            "प्रेम के प्याले बीच ही रहमत भरी अपार,\n"
            "पीती जिन परतीति संग हुए मस्त मतवार;\n"
            "जग के झंझटों में सामी पड़े नहीं बे-हाल—\n"
            "बैठे शांत आनंद में, हर दम मधुर हाल।"
        ),
        "poetic_en": (
            "Inside love's modest goblet mercy bubbles to the rim,\n"
            "Who drank in steady confidence grew radiant and dim to whim.\n"
            "All petty lawsuits fade away before that quiet trance—\n"
            "Seated still inside pure grace beyond the world's advance."
        ),
        "explanation_hi": "तीन पंक्तियों का सूत्र: विश्वास से भरा प्रेम-प्याला ही असली रहमत और बेफ़िक्री देता है।",
        "explanation_en": "Three crisp lines: trust turns love's modest cup into mercy without side effects.",
    },
    {
        "uid": "saami_prema_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Prema (Alif)",
        "book_page": 63,
        "pdf_page": 572,
        "variants_note": "fn.1 दाम = जाल (net/snare); playful 'thug' / love-snare metaphor",
        "lines_dev": [
            "सामीअ ठग लधो, जंहिं ठग ठगियो सभ खे,",
            "मुहकम मन तनीअ सां, प्रेम जी दाम बधो,",
            "वलु छल छॾी पांहिंजो, तेहड़ो लगु लधो,",
            "सहजे सागु बधो, सो खाए नितु खुशीअ सां।",
        ],
        "lines_roman": [
            "sāmīa ṭhaga ladho, jaṁhiṁ ṭhaga ṭhagiyo sabha khe,",
            "muhakama mana tanīa sāṁ, prema jī dāma badho,",
            "valu chala chaɗī pāṁhiṁjo, tehaṛo lagu ladho,",
            "sahaje sāgu badho, so khāe nitu khuśīa sāṁ.",
        ],
        "hi": [
            "सामी ने उस महान ठग को पकड़ लिया जिसने सारी दुनिया को ठग रखा था!",
            "दृढ़ मन के तारों से उसे प्रेम के जाल (दाम) में कसकर बाँध लिया।",
            "अपने सब छल-बल छोड़कर जब उसने ऐसा अचूक दाँव पा लिया—",
            "तो सहज ही जीवन का हर स्वाद अब वह रोज़ खुशी से भोग रहा है!",
        ],
        "en": [
            "Saami caught the great Trickster who had fooled the entire world!",
            "Binding Him tight with firm heart-strings inside a snare of love.",
            "Dropping all sly schemes of his own to land that sure grip—",
            "Effortlessly he now enjoys every simple meal in joy!",
        ],
        "poetic_hi": (
            "सामी उस ठग को पकड़ा, जिसने जग ठगा तमाम,\n"
            "दृढ़ मन से बाँध दिया प्रेम के जाल-दाम;\n"
            "छोड़ अपने छल-बल, पा लिया सच्चा दाँव—\n"
            "सहज ही सुख की साग खाए ख़ुशी से हर ठाँव।"
        ),
        "poetic_en": (
            "Saami caught the master Trickster who bamboozled every town,\n"
            "Tying firm inside love's lasso till the rascal settled down.\n"
            "Ditching petty tricks at last to grab that honest art—\n"
            "Even humble greens taste festive to a joyful, settled heart."
        ),
        "explanation_hi": "सामी का चुटीला हास्य: जो माया-स्वामी पूरे जग को ठगता था, उसे प्रेम के जाल से ही बाँधा जा सकता है!",
        "explanation_en": "Saami's playful wink: you can't outsmart the cosmic Trickster—catch Him cleanly with love's net.",
    },
    {
        "uid": "saami_prema_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Prema (Alif)",
        "book_page": 63,
        "pdf_page": 572,
        "variants_note": "Part 2 Prema (Alif) #11",
        "lines_dev": [
            "बिना लक लंघे, वञे न अविद्या सिंधु मूं,",
            "लहिरूं मारनि लोभ जूं, नाना रंग रंगी,",
            "को प्रेमी लंघी पारि पियो, सामी सथ संगी,",
            "साहिब सरबंगी, ॾिठो जंहिं देहीअ में।",
        ],
        "lines_roman": [
            "binā laka laṁghe, vañe na avidyā siṁdhu mūṁ,",
            "lahirūṁ mārani lobha jūṁ, nānā raṁga raṁgī,",
            "ko premī laṁghī pāri piyo, sāmī satha saṁgī,",
            "sāhiba sarabaṁgī, ɗiṭho jaṁhiṁ dehīa meṁ.",
        ],
        "hi": [
            "प्रेम की अटूट धुन के बिना कोई अविद्या के महासागर से पार नहीं जा सकता;",
            "यहाँ लोभ की रंग-बिरंगी लहरें लगातार थपेड़े मारती रहती हैं।",
            "सामी कहते हैं, कोई विरला प्रेमी ही संतों के संग उस पार जा पाया—",
            "जिसने सर्वव्यापी साहिब को अपनी ही देह के भीतर देख लिया!",
        ],
        "en": [
            "Nobody clears ignorance's ocean without unwavering focus;",
            "Painted waves of greed keep slamming in from every side.",
            "Only a rare lover crosses safely beside good company, says Saami—",
            "The one who saw the all-filling Lord right inside this body!",
        ],
        "poetic_hi": (
            "बिन लगन के तर न जाए अविद्या-सिंधु पार,\n"
            "नाना रंग की लोभ-लहरें मारतीं फटकार;\n"
            "कोई प्रेमी पार पहुँचा सामी सतसंग संग—\n"
            "देख लिया देही में साहिब पूरा सरबंग।"
        ),
        "poetic_en": (
            "Without true lock-on, nobody clears ignorance's tide,\n"
            "Waves of greed in flashy colors pound from every side.\n"
            "One rare lover reaches shore beside wise friends, says Saami—\n"
            "Spotting the All-Filling Master right inside this clay body."
        ),
        "explanation_hi": "'लहिरूं मारनि लोभ जूं नाना रंग रंगी'—लोभ एक रंग का नहीं होता; वह नित नए रूप बदलकर थपेड़े मारता है।",
        "explanation_en": "Greed paints itself in fresh disguises every wave; only steady inner love keeps footing.",
    },
    {
        "uid": "saami_prema_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Prema (Alif)",
        "book_page": 63,
        "pdf_page": 572,
        "variants_note": "fn.1 कोले = एक प्रकार की बड़ी झाड़ी/जाल (tangle/thicket)",
        "lines_dev": [
            "बाणियां को बुझे, बेहद बोली बिरह जी,",
            "तोड़े सियाणो सूरमो, पढ़ियल चोले हुजे,",
            "को जनु प्रेमी प्रीतिवानु, समुझियो समुझे,",
            "मोटी कीन मुझे, अविद्या जी उलझ में।",
        ],
        "lines_roman": [
            "bāṇiyāṁ ko bujhe, behada bolī biraha jī,",
            "toṛe siyāṇo sūramo, paṛhiyala cole huje,",
            "ko janu premī prītivānu, samujhiyo samujhe,",
            "moṭī kīna mujhe, avidiyā jī ulajha meṁ.",
        ],
        "hi": [
            "विरह की इस असीम बोली को भला दुनियादार क्या समझ पाएगा?",
            "चाहे कोई कितना ही चतुर शूरवीर हो या पढ़ा-लिखा विद्वान वेषधारी हो।",
            "कोई सच्चा प्रेमी ही इस गूढ़ संकेत को समझ पाता है—",
            "और वह फिर अविद्या की उलझन भरी झाड़ी में लौटकर नहीं फँसता!",
        ],
        "en": [
            "Who in the busy world understands the boundless speech of longing?",
            "Even if someone is clever, brave, or dressed in scholar's robes.",
            "Only a genuine lover decodes the subtle meaning—",
            "Never turning back to snag inside ignorance's briar!",
        ],
        "poetic_hi": (
            "कहाँ समझेगा कोई बेहद बिरह की बोली,\n"
            "चाहे हो चतुर सूरमा, पढ़े पंडित की टोली;\n"
            "कोइ सच्चा प्रेमी ही बूझे इस गूढ़ ज्ञान—\n"
            "लौट न उलझे अविद्या की झाड़ी में सुजान।"
        ),
        "poetic_en": (
            "How could the crowd decode the boundless dialect of ache,\n"
            "Even dressed in learned silk or armored for the stake?\n"
            "Only a steady lover hears the subtle note ring plain—\n"
            "Refusing ever to wade back in ignorance's lane."
        ),
        "explanation_hi": "विरह की भाषा डिग्रियों से नहीं पढ़ी जाती; उसे केवल धड़कते हृदय का शब्दकोश ही समझता है।",
        "explanation_en": "No diploma translates longing's language—only a tender heart owns that dictionary.",
    },
    {
        "uid": "saami_prema_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Prema (Alif)",
        "book_page": 64,
        "pdf_page": 573,
        "variants_note": "Part 2 Prema (Alif) #13",
        "lines_dev": [
            "पुंनी पूज करे, भोगे भोग सुरग जा,",
            "पापी घोर नरक में, रोअनि रतु परे,",
            "सामी रहनि सभ खों, प्रेमी पाक परे,",
            "ॾिसनि धियानु धरे, परलकु पूरण आत्मा।",
        ],
        "lines_roman": [
            "punnī pūja kare, bhoge bhoga suraga jā,",
            "pāpī ghora naraka meṁ, roani ratu pare,",
            "sāmī rahani sabha khoṁ, premī pāka pare,",
            "ɗisani dhiyānu dhare, paralaku pūraṇa ātamā.",
        ],
        "hi": [
            "पुण्यात्मा पूजा-पाठ करके स्वर्ग के भोग भोगता है,",
            "और पापी घोर नरक में पड़कर खून के आँसू रोता रहता है।",
            "सामी कहते हैं, पवित्र प्रेमी तो इन दोनों (स्वर्ग और नरक) से ही परे रहते हैं—",
            "ध्यान लगाकर वे बस उस अलक्ष्य, पूर्ण आत्मा के दर्शन करते हैं!",
        ],
        "en": [
            "The virtuous perform rituals to enjoy heavenly pleasures,",
            "While sinners weep bloody tears deep in fierce hell.",
            "Pure lovers dwell far beyond both, says Saami—",
            "Fixed in meditation, beholding the unseen, Full Self!",
        ],
        "poetic_hi": (
            "पुण्यात्मा पूजा करें स्वर्ग-भोग की आस,\n"
            "पापी रोएँ नरक में खून-आँसू उदास;\n"
            "सामी पाक प्रेमी दोनों से ही हैं पार—\n"
            "ध्यान धरे देखें अलख पूरण निराकार।"
        ),
        "poetic_en": (
            "Good ritualists earn paradise to savor sweet reward,\n"
            "While reckless sinners groan in hell under a bitter sword.\n"
            "Pure lovers stroll clear past both camps, says Saami, calm and free—\n"
            "Beholding purely the Unseen, Full Reality."
        ),
        "explanation_hi": "स्वर्ग और नरक दोनों ही कर्म के दो पलड़े हैं; सच्चा प्रेमी तराज़ू ही नीचे रखकर आत्मा में टिकता है।",
        "explanation_en": "Heaven and hell sit on opposite ends of the same scale; lovers step cleanly off the balance.",
    },
    {
        "uid": "saami_prema_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Prema (Alif)",
        "book_page": 64,
        "pdf_page": 573,
        "variants_note": "Part 2 Prema (Alif) #14; iconic 'premu paramaatmaa' declaration",
        "lines_dev": [
            "प्रेमु प्रेमु सभु कनि, प्रेमु पुरखु परमातमा,",
            "मन बुध वाणीअ खों परे, लखाया लहनि,",
            "बिया सभु बाद बकनि, समुझ रे सामी चए।",
        ],
        "lines_roman": [
            "premu premu sabhu kani, premu purakhu paramātamā,",
            "mana budha vāṇīa khoṁ pare, lakhāyā lahani,",
            "biyā sabhu bāda bakani, samujha re sāmī cae.",
        ],
        "hi": [
            "सब लोग 'प्रेम-प्रेम' पुकारते हैं, पर असल में प्रेम स्वयं परम पुरुष परमात्मा ही है!",
            "मन, बुद्धि और वाणी से परे जाकर अनुभव करने वाले ही उसे पा पाते हैं।",
            "सामी कहते हैं, समझ ले—बाक़ी सब तो केवल कोरे वाद-विवाद की बकवास है!",
        ],
        "en": [
            "Everyone chatters 'love, love'—yet Love itself is the Supreme Being!",
            "Only those stepping past mind, intellect, and speech ever discover it.",
            "Understand clearly, says Saami: all the rest is mere noisy debate!",
        ],
        "poetic_hi": (
            "प्रेम-प्रेम सब ही कहें, प्रेम ही परमातमा,\n"
            "मन-बुध-वाणी पार जा जाने वही जो आतमा;\n"
            "बाक़ी सब वाद-बकवास है, सामी समझ तू सार—\n"
            "प्रेम बिना सूना पड़ा सारा ग्रंथ-पसार।"
        ),
        "poetic_en": (
            "All preach 'love, love,' yet Love itself IS God beyond disguise,\n"
            "Past intellect and moving tongues, open to quiet eyes.\n"
            "Understand well, says Saami—the rest is empty brawl,\n"
            "Mere chatter spinning in the air where truth won't sit at all."
        ),
        "explanation_hi": "सामी की अमरतम घोषणाओं में एक: प्रेम ईश्वर तक पहुँचने का केवल रास्ता नहीं—वह स्वयं परमात्मा है!",
        "explanation_en": "Love isn't merely a bridge leading toward God; Saami declares Love IS the Supreme Being.",
    },
    {
        "uid": "saami_prema_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Prema (Alif)",
        "book_page": 64,
        "pdf_page": 573,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सामी जंहिं चखियो, गुर गम पियालो प्रेम जो,",
            "अखियूं तंहिं अजीब जी, लाही सिरु रखियो,",
            "सभ में सारु लखियो, ॼाण वञाई पांहिंजी।",
        ],
        "lines_roman": [
            "sāmī jaṁhiṁ cakhiyo, gura gama piyālo prema jo,",
            "akhiyūṁ taṁhiṁ ajība jī, lāhī siru rakhiyo,",
            "sabha meṁ sāru lakhiyo, ñāṇa vañāī pāṁhiṁjī.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने गुरु-गम से प्रेम का प्याला चख लिया,",
            "उसने अपना सिर उतारकर उस अद्भुत प्रभु की आँखों (चरणों) पर रख दिया;",
            "अपनी चालाक चतुराई खोकर उसने हर किसी में एक ही सार को देख लिया!",
        ],
        "en": [
            "Whoever tasted love's cup through the Guru's secret, says Saami,",
            "Lifted their own head off and laid it before the Wondrous One's gaze;",
            "Losing private cleverness, they saw the single Essence in everyone!",
        ],
        "poetic_hi": (
            "जिसने चखा गुरु-गम संग प्रेम का प्याला सामी,\n"
            "अपना सिर उतार रखा आगे अजीब के नमी;\n"
            "अपनी चतुराई खो के सब में सार निहारा—\n"
            "छूटा भेद-अहंकार, हुआ जगत उजियारा।"
        ),
        "poetic_en": (
            "Who sipped love's chalice by the Guru's quiet clue, says Saami,\n"
            "Set down the ego-laden head before Astonishing eyes.\n"
            "Dropping clever self-conceit, one Core shone everywhere—\n"
            "Nothing left to separate the guest from open air."
        ),
        "explanation_hi": "चतुराई ('ॼाण') खोकर सिर झुकाना ही हर चेहरे में एक ही सार देखने की कीमत है।",
        "explanation_en": "Trading away smug cleverness lets you spot the same bright Core inside every face.",
    },
    {
        "uid": "saami_prema_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Prema (Alif)",
        "book_page": 65,
        "pdf_page": 574,
        "variants_note": "Part 2 Prema (Alif) #16",
        "lines_dev": [
            "सामी संभारे, प्रेमीअ खे प्रीतम सदा,",
            "भगति ॾेई पांहिंजी, लूं लूं सभु ठारे,",
            "अविद्या पडु परे करे, दरसनु ॾेखारे,",
            "वेनो निहारे, सन्मुख सदा सुपिरिन।",
        ],
        "lines_roman": [
            "sāmī saṁbhāre, premīa khe prītama sadā,",
            "bhagati ɗeī pāṁhiṁjī, lūṁ lūṁ sabhu ṭhāre,",
            "avidiyā paḍu pare kare, darasanu ɗekhāre,",
            "veno nihāre, sanmukha sadā supirina.",
        ],
        "hi": [
            "सामी कहते हैं, प्रियतम सदा अपने प्रेमी की स्वयं सँभाल रखते हैं;",
            "अपनी भक्ति प्रदान कर वे उसका रोम-रोम शीतल कर देते हैं।",
            "अविद्या का परदा दूर हटाकर वे अपना दर्शन दिखाते हैं,",
            "और सदा ठीक सन्मुख बैठकर उसे प्रेम से निहारते रहते हैं!",
        ],
        "en": [
            "The Beloved watches over every true lover constantly, says Saami;",
            "Bestowing devotion to cool every single pore within.",
            "Pulling ignorance's curtain back to reveal bright vision,",
            "The Friend sits face to face gazing steadily in love!",
        ],
        "poetic_hi": (
            "प्रीतम सदा सँभाले प्रेमी को सामी आप,\n"
            "भगति दे के रोम-रोम ठारे, मिटे ताप;\n"
            "अविद्या का परदा हटा दिखाए दरस निहाल—\n"
            "सन्मुख बैठ निहारता सदा ही दीनदयाल।"
        ),
        "poetic_en": (
            "The Beloved guards the loving heart without a single pause,\n"
            "Cooling every burning pore through bhakti's gentle laws.\n"
            "Sweeping ignorance's drape aside to show the sunlit face—\n"
            "Seated right across the room, watching in quiet grace."
        ),
        "explanation_hi": "केवल प्रेमी ही प्रभु को नहीं निहारता—प्रभु भी सन्मुख बैठकर अपने प्रेमी को निहारते रहते हैं।",
        "explanation_en": "Look again: the Beloved isn't just being watched—He sits right opposite watching you.",
    },
    {
        "uid": "saami_prema_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Prema (Alif)",
        "book_page": 65,
        "pdf_page": 574,
        "variants_note": "fn.1 वेदांत; fn.2 नालस = बदनामी (scandal/disrepute); app. 'वेदन (को)'",
        "lines_dev": [
            "लखिन हज़ारि, ॻाल्हियूं कनि वेदांत जूं,",
            "सामी सौदो प्रेम जो, विरलो को धारे,",
            "जो वहे अनीह हथ में, लानत निवारे,",
            "परची पियारे, सभ खे बेहद प्रेम रस।",
        ],
        "lines_roman": [
            "lakhina hazāri, ɠālhiyūṁ kani vedāṁta jūṁ,",
            "sāmī saudo prema jo, viralo ko dhāre,",
            "jo vahe anīha hatha meṁ, lānata nivāre,",
            "paracī piyāre, sabha khe behada prema rasu.",
        ],
        "hi": [
            "लाखों-हज़ारों लोग वेदांत की ऊँची बातें करते रहते हैं,",
            "पर सामी कहते हैं, प्रेम का सच्चा सौदा कोई विरला ही निभाता है—",
            "जो असीम प्रभु के हाथ बिककर दुनिया की बदनामी-निंदा की परवाह छोड़ देता है,",
            "और प्रसन्न होकर सबको असीम प्रेम-रस बाँटता-पिलाता है!",
        ],
        "en": [
            "Hundreds of thousands chatter loudly about Vedanta,",
            "Yet scarcely one strikes the genuine bargain of love, says Saami—",
            "Handing themselves to the Boundless and shrugging off slander,",
            "Gladly pouring boundless love-nectar out for everyone!",
        ],
        "poetic_hi": (
            "लाखों-हज़ारों करें बातें वेदांत की बड़ी,\n"
            "सामी प्रेम-सौदा कोई विरला लेवे खरी;\n"
            "अनीह हाथ बिक, लाँछन-बदनामी दे टाल—\n"
            "रीझ के सबको पिलाए बेहद प्रेम-रस लाल।"
        ),
        "poetic_en": (
            "A hundred thousand lecture well on Vedanta every week,\n"
            "Yet one rare heart strikes love's real deal, unhurried, bold, and meek.\n"
            "Sold straight to the Unbounded, shrugging off loud public blame—\n"
            "They pour the boundless nectar out to all in glad acclaim."
        ),
        "explanation_hi": "वेदांत पर बहस करना सस्ता है; बदनामी की परवाह छोड़ सबको प्रेम बाँटना ही असली परीक्षा है।",
        "explanation_en": "Talks on non-duality pack halls; shrugging off gossip to share love empties them down to one.",
    },
    {
        "uid": "saami_prema_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Prema (Alif)",
        "book_page": 65,
        "pdf_page": 574,
        "variants_note": "fn.3 कंधि मथे ते (onto the shoulder/biers); vivid love-burning plea",
        "lines_dev": [
            "पोहनि खे परखे, लगी बाहि विरह जी,",
            "रोए रतु अखिन मूं, सद करे सुदके,",
            "अची मिलु मठीअ सां, लालन पउ न लिके,",
            "वेदो साहु सुके, कॾी कंधिन ममल मथे ते।",
        ],
        "lines_roman": [
            "pohani khe parakhe, lagī bāhi viraha jī,",
            "roe ratu akhina mūṁ, sada kare sudake,",
            "acī milu maṭhīa sāṁ, lālana pau na like,",
            "vedo sāhu suke, kaɗī kaṁdhina mamala mathe te.",
        ],
        "hi": [
            "जिसने भीतर परख लिया, उसे विरह की तेज आग लग गई;",
            "सिसक-सिसककर पुकारते हुए आँखों से खून के आँसू बह निकले।",
            "हे लालन! अब छिपकर मत बैठो—आकर इस दीन से मिल लो;",
            "कहीं यह साँस सूखकर उड़ न जाए और लोग देह को कंधे पर रख न ले जाएँ!",
        ],
        "en": [
            "Once tested to the bone, separation's fierce fire blazed up;",
            "Sobbing aloud, the eyes wept red tears down the face.",
            "Come meet this simple heart, Beloved—do not stay hiding!",
            "Before breath dries out and pallbearers lift the clay off on shoulders!",
        ],
        "poetic_hi": (
            "परखते ही लगी आग विरह की तेज़ अपार,\n"
            "सिसक-सिसक रत रोईं अखियाँ बारंबार;\n"
            "लालन छिप के मत बैठो, मिल आओ अब दीन से—\n"
            "साँस सूखे कंधे न चढ़ जाए देह ज़मीन से!"
        ),
        "poetic_en": (
            "Once love caught hold, fierce exile blazed straight through the marrow deep,\n"
            "With choking sobs the weary eyes had scarlet tears to weep.\n"
            "Don't linger hiding, Darling—meet this humble heart today,\n"
            "Before breath dries and shoulders carry quiet clay away."
        ),
        "explanation_hi": "मृत्यु-बोध और प्रेम की तीव्रता एक साथ: कंधे पर अर्थी उठने से पहले मिल जाओ!",
        "explanation_en": "Urgency sharpened by mortality: greet me before shoulders lift this frame out the gate.",
    },
    {
        "uid": "saami_prema_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Prema (Alif)",
        "book_page": 66,
        "pdf_page": 575,
        "variants_note": "Part 2 Prema (Alif) #19",
        "lines_dev": [
            "रोए रतु, अठई पहर अखिन मूं,",
            "सज्जण तुंहींजी सिक कियो, मनु मुंहींजो मोहत,",
            "थी बेहद बानूरी, भुली सभु जगतु,",
            "सामी चए सतगुरू, अची मिलु मठीअ सां।",
        ],
        "lines_roman": [
            "roe ratu, aṭhaī pahara akhina mūṁ,",
            "sajjaṇa tuṁhīṁjī sika kiyo, manu muṁhīṁjo mohata,",
            "thī behada bānūrī, bhulī sabhu jagatu,",
            "sāmī cae satagurū, acī milu maṭhīa sāṁ.",
        ],
        "hi": [
            "आठों पहर इन आँखों से रक्त के आँसू बहते रहते हैं;",
            "हे साजन! तेरी तड़प ने मेरे मन को पूरी तरह मोह लिया है।",
            "उस असीम ज्योतिर्मय रूप में लीन होकर मैं सारा संसार भूल गई—",
            "सामी कहते हैं, हे सतगुरु-प्रियतम, अब आकर इस विनम्र से मिल लो!",
        ],
        "en": [
            "Across all eight watches red tears stream down from these eyes;",
            "Longing for You, Beloved, has captivated this heart entirely.",
            "Dazzled by boundless radiance, I forgot the entire world—",
            "Come meet this humble seeker now, O true Guru, says Saami!",
        ],
        "poetic_hi": (
            "आठों पहर इन नैनों से बरसे रत की धार,\n"
            "तेरी सिक ने मन मोह लिया साजन मेरे यार;\n"
            "बेहद नूर में डूब के भूल गई संसार—\n"
            "सामी कहे सतगुरु अब मिल आ इस द्वार।"
        ),
        "poetic_en": (
            "All eight watches crimson tears run down these sleepless eyes,\n"
            "Your longing swept my willing heart away past mortal ties.\n"
            "Absorbed inside Your boundless sheen, the whole world drifted blank—\n"
            "Come greet this modest soul right now along the waiting bank."
        ),
        "explanation_hi": "'भुली सभु जगतु'—जब असीम प्रकाश मन को मोह लेता है तो दुनिया की सुध अपने आप उतर जाती है।",
        "explanation_en": "Once boundless radiance steals the gaze, remembering the neighborhood news becomes impossible.",
    },
    {
        "uid": "saami_prema_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Prema (Alif)",
        "book_page": 66,
        "pdf_page": 575,
        "variants_note": "Part 2 Prema (Alif) #20",
        "lines_dev": [
            "बिरह नैण भरी, रोए रतु अखिन मूं,",
            "पुछे पांधिड़िन खों, सुदकी सद करे,",
            "सामी चए सुपिरी, पेरु न थिए परे,",
            "कॾी जीअ लोए, जॾी मेलो करे मठीअ सां।",
        ],
        "lines_roman": [
            "biraha naiṇa bharī, roe ratu akhina mūṁ,",
            "puche pāṁdhiṛina khoṁ, sudakī sada kare,",
            "sāmī cae supirī, peru na thie pare,",
            "kaɗī jīa loe, jaɗī melo kare maṭhīa sāṁ.",
        ],
        "hi": [
            "विरह से भरी आँखें लगातार खून के आँसू रो रही हैं;",
            "सिसक-सिसककर पुकारती हुई यह राहगीरों से तेरा पता पूछती है।",
            "सामी कहते हैं, हे प्रियतम, मुझसे एक क़दम भी दूर मत हटना—",
            "यह जी तभी ठंडा-तृप्त होगा जब तू इस दीन से मिलन करेगा!",
        ],
        "en": [
            "Eyes brimming with separation weep red tears endlessly,",
            "Asking every passing traveler with sobbing cries.",
            "Do not move a single foot away, Beloved, says Saami—",
            "This aching heart calms only when You greet this humble one!",
        ],
        "poetic_hi": (
            "विरह भरे नैनों से बरस रही रत-धार,\n"
            "राहियों से पूछती सिसक-सिसक के पुकार;\n"
            "पग भर दूर न होइयो सुपिरिन मेरे यार—\n"
            "जी तभी ठरे सामी जब मिले इस बार।"
        ),
        "poetic_en": (
            "Eyes brimming deep with exile spill their crimson overflow,\n"
            "Calling out to travelers along the road below.\n"
            "Never pull a single step away, Beloved Friend—\n"
            "Only meeting heals this ache and brings the road to end."
        ),
        "explanation_hi": "हर राहगीर से प्रियतम का पता पूछना—यही सच्चे विरह की निश्छल व्याकुलता है।",
        "explanation_en": "Stopping every stranger on the highway for news of the Friend—viraha at its rawest.",
    },
    {
        "uid": "saami_prema_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Prema (Alif)",
        "book_page": 66,
        "pdf_page": 575,
        "variants_note": "Part 2 Prema (Alif) #21; Krishna's flute inside the temple of the mind!",
        "lines_dev": [
            "बंसि वाग वजी, मुरली मन मंदिर में,",
            "बुधण सां बाणियां चए, वियो भरमु भजि भजी,",
            "कंधि ब्रह्मांड खियाल जी, पई सध सजी,",
            "लोड़ी रहे रजी, तायी करे बीक बकनि जां।",
        ],
        "lines_roman": [
            "baṁsi vāga vajī, muralī mana maṁdira meṁ,",
            "budhaṇa sāṁ bāṇiyāṁ cae, viyo bharamu bhaji bhajī,",
            "kaṁdhi brahmāṁḍa khiyāla jī, paī sadha sajī,",
            "loṛī rahe rajī, tāyī kare bīka bakani jāṁ.",
        ],
        "hi": [
            "मन के मंदिर के भीतर बाँसुरी और मुरली की मधुर तान बज उठी!",
            "सामी कहते हैं, उसे सुनते ही सारा भरम दौड़-भाग कर गायब हो गया।",
            "सारे ब्रह्मांड और ख़्यालों की दीवार ढह गई और सच्ची चाह पूरी हो गई—",
            "वह तृप्त होकर प्रेम में मग्न डोलने लगी, जैसे कोई दीवाना तान में खो जाता है!",
        ],
        "en": [
            "Inside the temple of the mind the flute began to play!",
            "At the very first note, says Saami, delusion fled away running.",
            "The wall of cosmic worries collapsed and every longing came full—",
            "Drenched in satisfaction, the soul drifted light and carefree!",
        ],
        "poetic_hi": (
            "मन-मंदिर भीतर बजी मुरली की मीठी तान,\n"
            "सुनते ही भरम भाग गया, सामी खुला ज्ञान;\n"
            "ढह गई ब्रह्मांड-दीवार, चाह हुई भरपूर—\n"
            "तृप्त हो झूमे मस्त ज्यों बज उठी अनहद सूर।"
        ),
        "poetic_en": (
            "Inside the temple of the mind a sudden flute broke clear,\n"
            "At its very opening note, illusion fled in fear.\n"
            "Cosmic walls collapsed to dust and every wish came full—\n"
            "Soaked in quiet ecstasy, buoyant, light, and cool."
        ),
        "explanation_hi": "'मुरली मन मंदिर में'—कृष्ण की बाँसुरी वृंदावन में ही नहीं, आज भी शांत मन के मंदिर में बजती है।",
        "explanation_en": "Krishna's flute isn't trapped in ancient Vrindavan; listen quietly and it echoes indoors.",
    },
    {
        "uid": "saami_prema_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Prema (Alif)",
        "book_page": 67,
        "pdf_page": 576,
        "variants_note": "fn.1 खतु आणींदड़ (letter-bearer); beloved love-letter from Manmohan!",
        "lines_dev": [
            "कोली खतु कानी, आयो मन मोहन जो,",
            "तंहिंमें लिखी लिव जी, कटिया खे कानी,",
            "बुधण सां बाणियां चए, कढी सभ चालें,",
            "झुकी में झोली, पांहीं मनु मग्नु थियो।",
        ],
        "lines_roman": [
            "kolī khatu kānī, āyo mana mohana jo,",
            "taṁhiṁmeṁ likhī liva jī, kaṭiyā khe kānī,",
            "budhaṇa sāṁ bāṇiyāṁ cae, kaḍhī sabha cāleṁ,",
            "jhukī meṁ jholī, pāṁhī manu magnu thiyo.",
        ],
        "hi": [
            "मनमोहन का भेजा हुआ प्रेम-पत्र संदेशवाहक लेकर आ पहुँचा!",
            "उसमें शुद्ध लौ और प्रेम की पाती लिखी थी, जो सब पीड़ाओं को काट देती है।",
            "सामी कहते हैं, उसे सुनते ही संसार की सारी चालाकियाँ निकल गईं—",
            "और विनम्र झोली फैलाकर मन स्वयं आनंद में मग्न हो गया!",
        ],
        "en": [
            "The messenger arrived carrying a letter from the Heart-Charmer!",
            "Written inside was pure longing, slicing every sharp pain clean.",
            "Hearing it, says Saami, every worldly dodge dropped away—",
            "Bowing humbly with open apron, the mind melted into joy!",
        ],
        "poetic_hi": (
            "मनमोहन का प्रेम-ख़त आया लेकर संदेश,\n"
            "लिखी उसमें सच्ची लगन, मिटे सारे क्लेश;\n"
            "सुनते ही दुनिया की सब चालें गई निकल—\n"
            "झुक के झोली फैला सामी मन हुआ अविचल।"
        ),
        "poetic_en": (
            "A courier knocked carrying a note from Mohan's hand,\n"
            "Inscribed with quiet longing that slices every band.\n"
            "Hearing it, all clever schemes dissolved into thin air—\n"
            "Bowing low with open hem, joy filled the quiet chair."
        ),
        "explanation_hi": "'खतु मन मोहन जो'—सच्चा प्रेम-संदेश पढ़ते ही सारी सांसारिक चालबाज़ी धुल जाती है और विनम्रता की झोली भर उठती है।",
        "explanation_en": "One genuine letter from the Heart-Charmer cancels every clever game and fills the apron with peace.",
    },
    {
        "uid": "saami_prema_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Prema (Alif)",
        "book_page": 67,
        "pdf_page": 576,
        "variants_note": "fn.2 कदली बन = केलनि जो बनु (banana grove); Gopis & cowherds in Vrindavan",
        "lines_dev": [
            "मोहन वजाई, मुरली कदली बन में,",
            "वकी धुनि धीरज सां, तान लखी लाई,",
            "गोपिन ऐं ग्वालन जी, सुध बुध भुलाई,",
            "सामी सदाई, रहनि सुख संतोष में।",
        ],
        "lines_roman": [
            "mohana vajāī, muralī kadalī bana meṁ,",
            "vakī dhuni dhīraja sāṁ, tāna lakhī lāī,",
            "gopina eṁ gvālana jī, sudha budha bhulāī,",
            "sāmī sadāī, rahani sukha saṁtoṣa meṁ.",
        ],
        "hi": [
            "मोहन ने कदली-वन (केले के कुंज) में अपनी मुरली बजाई;",
            "धीरज के साथ छेड़ी उस मनमोहक तान ने सबकी लौ जोड़ दी।",
            "गोपियाँ और ग्वाले दोनों अपनी सुध-बुध भूल गए—",
            "और सामी कहते हैं, वे सदा सुख और संतोष में मग्न रहने लगे!",
        ],
        "en": [
            "Mohan played His flute deep in the banana grove;",
            "Patiently poured notes locked every heart into one sweet tune.",
            "Gopis and cowherds alike forgot themselves completely—",
            "Dwelling forever in serene joy and contentment, says Saami!",
        ],
        "poetic_hi": (
            "मोहन ने जब मुरली बजाई कदली-बन में आज,\n"
            "धीरज भरी मधुर धुन ने बाँधा प्रेम का साज;\n"
            "गोपिन औ ग्वालों की गई सुध-बुध सब बिसराय—\n"
            "सामी सुख-संतोष में रहे सदा मुस्काय।"
        ),
        "poetic_en": (
            "Mohan raised His bamboo flute beneath the plantain trees,\n"
            "Steady, aching notes drifted gently across the breeze.\n"
            "Cowherd boys and milkmaids forgot name and errand both—\n"
            "Resting calm in quiet peace, says Saami, keeping troth."
        ),
        "explanation_hi": "वेदांती सामी जब कृष्ण के कदली-वन की मुरली सुनाते हैं तो गोकुल और सिंध एकाकार हो उठते हैं।",
        "explanation_en": "When Sindhi Vedanta picks up Krishna's flute in the banana grove, Gokul and Sindh sing as one.",
    },
    {
        "uid": "saami_prema_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Prema (Alif)",
        "book_page": 67,
        "pdf_page": 576,
        "variants_note": "Part 2 Prema (Alif) #24; flute enchanting the dense grove",
        "lines_dev": [
            "मुरली मध भरी, कान्ह वजाई कुंज में,",
            "महा मीठी मोहणी, धुनि अपार धरी,",
            "बुधी बन कंधि सां, लूं लूं सभु तरी,",
            "सुध बुध सभु विसरी, सामी चए संसार जी।",
        ],
        "lines_roman": [
            "muralī madha bharī, kānha vajāī kuṁja meṁ,",
            "mahā mīṭhī mohaṇī, dhuni apāra dharī,",
            "budhī bana kaṁdhi sāṁ, lūṁ lūṁ sabhu tarī,",
            "sudha budha sabhu visarī, sāmī cae saṁsāra jī.",
        ],
        "hi": [
            "कान्हा ने कुंजवन में शहद-सी मिठास भरी मुरली बजाई;",
            "उस अति मधुर मनमोहनी धुन का कोई पार नहीं था।",
            "वन के भीतर उसे सुनकर रोम-रोम तृप्त होकर तर गया—",
            "और सामी कहते हैं, संसार की सारी सुध-बुध विसर गई!",
        ],
        "en": [
            "Kanha played His honey-filled flute deep in the green grove,",
            "Unfurling a boundlessly sweet, enchanting melody.",
            "Hearing it within the woods, every single pore floated free—",
            "And memory of the entire world vanished away, says Saami!",
        ],
        "poetic_hi": (
            "कान्हा ने कुंज-वन में मधुरी मुरली बजाई,\n"
            "महा मीठी मोहनी धुन अपार छाई;\n"
            "सुनते ही रोम-रोम तर गया आनंद में—\n"
            "सामी सुध-बुध बिसरी इस जगत-बंद में।"
        ),
        "poetic_en": (
            "Kanha blew His honeyed flute inside the leafy bower,\n"
            "Spilling out a boundless tune of soft, disarming power.\n"
            "Every single pore drank deep and floated light and free—\n"
            "While news of all the outside world slipped clean out of memory."
        ),
        "explanation_hi": "'सुध बुध सभु विसरी संसार जी'—सच्चे संगीत की एक तान दुनिया भर की व्यस्तताओं को शांत कर देती है।",
        "explanation_en": "One note from Kanha's flute quiets an entire city's rush inside the chest.",
    },
]
