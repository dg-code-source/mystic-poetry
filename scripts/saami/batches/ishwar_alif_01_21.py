#!/usr/bin/env python3
"""Batch 5.7m: Ishwar Mahima (Alif) #1-21 (san_0570.pdf pp.418-425, book pp.198-205).

Launches Chapter 13 (saami_ang_13_ishwar_mahima, id=13)! Highlights: cosmic
mystery beyond speech (#1), Adi Shakti & the three gunas/deities (#3),
star rising from the East (#5), grand 8-line Bazigar play (#6), Sultan &
beggar (#7), 8-line Nagar Nat cosmic market/potter hymn (#11), clay puppets
(#12), closer than the jugular vein (#13), Creator-inside-creation (#19),
and Nirguna & Saguna as two outlines of one Imperceptible (#20).
"""
from __future__ import annotations

CHAPTER_ID = "ishwar_mahima"
CHAPTER_UID = "saami_ang_13_ishwar_mahima"

CHAPTER_META: dict = {
    "uid": CHAPTER_UID,
    "genre": CHAPTER_ID,
    "genre_label": "ईश्वर महिमा (अलिफ़/बे)",
    "id": 13,
    "title": "ईश्वर महिमा प्रकरण: बाज़ीगर की लीला, शह-रग सामीप्य एवं सर्वव्यापी अद्वैत",
    "theme": "ईश्वर की अनंत महिमा, नागर नट लीला, ख़ालिक़-ख़लक़ अभेद, निर्गुण-सगुण एकता और नूर-महल (भाग 1, अलिफ़/बे — सम्पूर्ण)",
    "theme_en": "Glory of the Divine, the Cosmic Player's Market, Creator-Creation Oneness, Nirguna-Saguna Unity & the Palace of Light (Part 1, Alif/Be — Complete)",
    "tags": ["ईश्वर", "महिमा", "बाज़ीगर", "नागर-नट", "अद्वैत", "सर्वव्यापी", "part-1"],
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 198–222 (PDF pp. 418–442): Ishwar Mahima Alif #1–36 (#29 faded deferred, #30 print gap) & Be #1–34 — 68 verified slokas",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (ईश्वर महिमा अलिफ़ व बे — 68 प्रमाणित श्लोक, सम्पूर्ण)\n"
        "1. **बाज़ीगर और नागर नट (अलिफ़ #1–12)**: निराकार परमात्मा अनेक रूप धारण कर अद्भुत बाज़ी रचता है—कहीं पीर-क़ाज़ी, कहीं राजा-रंक (#6–7); स्वयं बनिया, तराज़ू, कुम्हार, चाक, बीज और वटवृक्ष बनकर दस दिशाओं में गुप्त-प्रकट खेलता है (#11) तथा बालक की तरह मिट्टी के पुतले नचाता है (#12)।\n"
        "2. **शह-रग सामीप्य व ख़ालिक़-ख़लक़ अभेद (अलिफ़ #13–36)**: प्रियतम कंठ की मुख्य धमनी (शह-रग) से भी पास है (#13), नेत्रों के नूर की तरह हाज़िर है (#15–16), सृष्टि और स्रष्टा परस्पर ओतप्रोत हैं (#19), निर्गुण-सगुण उसी अलख के दो रूप हैं (#20) और नूर-महल में बिना बादल अमृत बरसता है (#26)।\n"
        "3. **चुंबक-लौह, अनल पंछी व राग-गान (बे #1–34)**: अविनाशी ईश के सहारे धरती-आकाश टिके हैं (#8), चुंबक जैसे लोहे को हिलाता है वैसे ही चेतन जगत चलाता है (#24), अनल पंछी आकाश में उड़ता है (#27), बिलावल-बसंत में भक्त गाते हैं (#32) और अंततः सामी सर्वपालक अल्लाह पर अटूट सिदक़ रखने का उद्घोष करते हैं (#34)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_ishwar_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 198,
        "pdf_page": 418,
        "variants_note": "opens Chapter 13 (Ishwar Mahima); clean high-res scan on san_0570.pdf p.418",
        "lines_dev": [
            "अचारे इसरारु, थियो खियालीअ जे खियाल में,",
            "जंहिंजो आदि न अंतु को, नको पारु ओरारु,",
            "मन बुध वाणीअ कों परे, केरु करे तकरारु,",
            "सामी समुझे सारु, संतन हिकु सोघो कियो।",
        ],
        "lines_roman": [
            "acāre isarāru, thiyo khiyālīa je khiyāla meṁ,",
            "jaṁhiṁjo ādi n aṁtu ko, nako pāru orāru,",
            "mana budha vāṇīa koṁ pare, keru kare takarāru,",
            "sāmī samujhe sāru, saṁtana hiku sogho kiyo.",
        ],
        "hi": [
            "उस कल्पक परमेश्वर के संकल्प में यह अनोखा और अपार रहस्य प्रकट हुआ,",
            "जिसका न कोई आदि है न अंत, न इस पार का छोर है न उस पार का;",
            "वह मन, बुद्धि और वाणी से परे है—भला उस पर कौन बहस कर सकता है?",
            "सामी कहते हैं, संतों ने उस मूल सार को समझकर बस उस एक को ही दृढ़ता से थाम लिया!",
        ],
        "en": [
            "A boundless mystery arose inside the Dreamer's own thought,",
            "With neither start nor finish, neither near bank nor far shore;",
            "Past mind, past intellect, past tongue—who dares pick a debate?",
            "Grasping the core, the saints held tight to that One alone, says Saami!",
        ],
        "poetic_hi": (
            "अपरंपार अद्भुत रहस, उपजा खियाल मझार,\n"
            "आदि-अंत कोऊ नहीं, न कोई ओरार-पार;\n"
            "मन-बुद्धि-वाणी से परे, कौन करे तकरार—\n"
            "संतों ने पकड़ा वही, सामी पक इक सार!"
        ),
        "poetic_en": (
            "Inside the cosmic Dreamer's thought a wonder came to light,\n"
            "No opening edge, no closing bank, no far shore left in sight.\n"
            "Beyond all wit, all speech, all debate, no wrangler makes a case—\n"
            "The saints just gripped the single core, says Saami, in its grace."
        ),
        "explanation_hi": "परमात्मा तर्क और सीमा से परे है; इसलिए ज्ञानी संत बहस छोड़ केवल उस एक सार को कसकर पकड़ते हैं।",
        "explanation_en": "Reality outruns every boundary and debate; saints skip arguments and hold straight onto the One.",
    },
    {
        "uid": "saami_ishwar_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 198,
        "pdf_page": 418,
        "variants_note": "clean scan on san_0570.pdf p.418; footnote 1 glosses पासे/तरफ़",
        "lines_dev": [
            "अजाइब इसरारु, गुरगम ॾिनो गैब जो,",
            "धारी आयो जग में, निराकारु आकारु,",
            "खेले नाना भाउ थी, रहे अलिपु अपारु,",
            "वञी बलि बलिहारु, सामी लखी तूं सदा।",
        ],
        "lines_roman": [
            "ajāiba isarāru, guragama ɗino gaiba jo,",
            "dhārī āyo jaga meṁ, nirākāru ākāru,",
            "khele nānā bhāu thī, rahe alipu apāru,",
            "vañī bali balihāru, sāmī lakhī tūṁ sadā.",
        ],
        "hi": [
            "गुरुगम ने अदृश्य सत्ता का यह विस्मयकारी रहस्य समझा दिया,",
            "कि वही निराकार परमात्मा रूप धारण कर इस जगत में आया है;",
            "वह अनेक भाव-वेशों में खेलता है फिर भी असीम व निर्लेप बना रहता है—",
            "सामी कहते हैं, तू उस पर न्योछावर होकर सदा उसी एक को देखता रह!",
        ],
        "en": [
            "Guru-wisdom unveiled the astonishing secret of the Unseen:",
            "The Formless itself stepped right into this world wearing form;",
            "Playing through countless guises, yet staying untouched and vast—",
            "Surrender everything in love and recognize Him always, says Saami!",
        ],
        "poetic_hi": (
            "अचरज भेद अदृश्य का, गुरगम दिया बताय,\n"
            "निराकार आकार धर, आया जगत मझाय;\n"
            "नाना भाँति रमा करे, फिर भी रहे अलिप—\n"
            "बलिहारी जाऊँ सदा, सामी लख इक-छिप!"
        ),
        "poetic_en": (
            "The Guru cracked the Unseen's secret wide before the eyes:\n"
            "The Formless entered into shape beneath these earthly skies.\n"
            "He plays through countless vivid roles yet stays completely clean—\n"
            "Offer your whole heart up, says Saami, watching the Unseen."
        ),
        "explanation_hi": "निराकार ब्रह्म ही अनेक रूपों में लीला करते हुए पूर्णतः असंग और निर्लेप रहता है।",
        "explanation_en": "Formless Being wears every worldly mask while remaining utterly untouched by the play.",
    },
    {
        "uid": "saami_ishwar_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 198,
        "pdf_page": 418,
        "variants_note": "5-line sloka; clean scan on san_0570.pdf p.418; footnotes explain Adi Shakti & Brahma-Vishnu-Mahesh",
        "lines_dev": [
            "अजाइब कुदरत, करता रचे कल सां,",
            "आदि सकति कों देउ तीनि, तिनि कों थिआ पंज तत,",
            "ततनि कों विसतारु थियो, सभु नियारी नांत,",
            "सैलु करे सभि कंहिंजो, सामी बिना ममत,",
            "लड़ की हणी लत, मोती सुमेहिओ सेज ते।",
        ],
        "lines_roman": [
            "ajāiba kudrata, karatā race kala sāṁ,",
            "ādi sakati koṁ deu tīni, tini koṁ thiā paṁja tata,",
            "tatani koṁ visatāru thiyo, sabhu niyārī nāṁta,",
            "sailu kare sabhi kaṁhiṁjo, sāmī binā mamata,",
            "laṛa kī haṇī lata, motī sumehiyo seja te.",
        ],
        "hi": [
            "कर्ता की कुदरत बड़ी अद्भुत है जिसे वह अपनी कला-शक्ति से रचता है,",
            "आदि-शक्ति से तीन देव (ब्रह्मा, विष्णु, महेश) और उनसे पाँच महाभूत प्रकट हुए;",
            "उन्हीं तत्वों से अलग-अलग नाम-रूप वाला यह सारा विस्तार फैला;",
            "सामी कहते हैं, वह बिना किसी ममता के सब कुछ की सैर करता है—",
            "और सारे झगड़े को लात मारकर फिर मोती की भाँति अपनी निज-शय्या पर लौट सोता है!",
        ],
        "en": [
            "How astonishing the Maker's craft, spun out by subtle skill:",
            "From primal Shakti rose the Three Gods, from them the five elements;",
            "From those elements branched every distinct lineage and name;",
            "He tours through everything without one drop of clinging, says Saami—",
            "Then kicks away the whole commotion to rest like a pearl on His bed!",
        ],
        "poetic_hi": (
            "अचरज कुदरत रच रहा, करता अपणी कल,\n"
            "आदि-सक्ति त्रय देव रचे, पंच तत्व सब थल;\n"
            "तत्वों से विस्तार सब, नाम-रूप की जात—\n"
            "निर्मम सैल करे सामी, रखे न कोई मात,\n"
            "लात मार झगड़े सकल, सोया मोती-प्रभात!"
        ),
        "poetic_en": (
            "What wondrous craft the Maker spins with effortless design:\n"
            "Primal Shakti births three gods, five elements combine.\n"
            "From them unfurls this vast parade of shifting kin and name,\n"
            "While free of clinging, through it all, He strolls without a claim—\n"
            "Then kicks the fuss aside to sleep like pearl on pillow's frame."
        ),
        "explanation_hi": "सृष्टि-विस्तार के पीछे एक ही कर्ता की कला है; वह निर्मम रहकर इस लीला को रचता और समेटता है।",
        "explanation_en": "From primal power to elements to cosmos, the Creator strolls free of attachment and returns to stillness.",
    },
    {
        "uid": "saami_ishwar_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 199,
        "pdf_page": 419,
        "variants_note": "clean scan on san_0570.pdf p.419; footnote 1 glosses निगह/लगन",
        "lines_dev": [
            "जंहिं निगह लॻी, कटी कुल जहान सां,",
            "सामीअ जे तंहिं नॻ सां, पूरण प्रीति लॻी,",
            "गुरगम गियान अगम जी, जगमग जोति जॻी,",
            "सहजे भ्रांति भॻी, जाॻी ईसर जीअ जी।",
        ],
        "lines_roman": [
            "jaṁhiṁ nigaha laɠī, kaṭī kula jahāna sāṁ,",
            "sāmīa je taṁhiṁ naɠa sāṁ, pūraṇa prīti laɠī,",
            "guragama giyāna agama jī, jagamaga joti jaɠī,",
            "sahaje bhrāṁti bhaɠī, jāɠī īsara jīa jī.",
        ],
        "hi": [
            "जिसकी नज़र उस एक पर जम गई उसने पूरे संसार से नाता काट लिया,",
            "और सामी कहते हैं, उस अनमोल नगीने (प्रभु) से उसकी पूर्ण प्रीति जुड़ गई;",
            "गुरुगम के अगम ज्ञान की झिलमिलाती ज्योति भीतर जल उठी—",
            "जिससे भ्रांति सहज ही भाग गई और जीव के भीतर ईश्वर-भाव जाग उठा!",
        ],
        "en": [
            "Whoever locked their gaze there severed ties with the whole crowd,",
            "Joining in total love with that precious jewel of Saami;",
            "The shimmering lamp of Guru-wisdom blazed bright within—",
            "Chasing error away as the God-life woke inside the soul!",
        ],
        "poetic_hi": (
            "नज़र लगी जब एक से, छूटा सकल जहान,\n"
            "उस सामी के लाल से, जुड़ी प्रीत परवान;\n"
            "गुरगम-ज्ञान अगम दिया, जगमग ज्योति जगाय—\n"
            "भ्रम भागा सहज ही तब, ईश्वर जागा हाय!"
        ),
        "poetic_en": (
            "One steady glance upon the One snaps every worldly cord,\n"
            "Binding the heart in flawless love to Saami's jewel-Lord.\n"
            "The Guru's boundless lamp ignites and gleams across the breast—\n"
            "Illusion flees as God awakes inside the living guest."
        ),
        "explanation_hi": "प्रभु पर दृष्टि स्थिर होते ही भ्रम समाप्त होकर जीव में अपने ईश्वर-स्वरूप की जागृति हो जाती है।",
        "explanation_en": "Fixing sight on the One lights inner wisdom and awakens the soul to its own divine nature.",
    },
    {
        "uid": "saami_ishwar_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 199,
        "pdf_page": 419,
        "variants_note": "clean scan on san_0570.pdf p.419; footnote 1 glosses चमकंदर, 2 पकड़ियो",
        "lines_dev": [
            "अजगैबी तारो, पूरब चढ़ियो पाणेही,",
            "पूरनु पसरियो तंहिंजो, दह दिस उजारो,",
            "वियापकु ॾिनो विसु में, मिलियो नियारो,",
            "सामी सुखु पारो, पातो जीअ पसी करे।",
        ],
        "lines_roman": [
            "ajagaibī tāro, pūraba caṛhiyo pāṇehī,",
            "pūranu pasariyo taṁhiṁjo, daha disa ujāro,",
            "viyāpaku ɗino visu meṁ, miliyo niyāro,",
            "sāmī sukhu pāro, pāto jīa pasī kare.",
        ],
        "hi": [
            "अदृश्य लोक का दिव्य तारा पूर्व दिशा में अपने-आप उदित हो गया,",
            "और उसका परिपूर्ण उजाला दसों दिशाओं में चारों ओर फैल गया;",
            "वही सर्वव्यापी तत्व जगत में दिखाई दिया और फिर भी सबसे निराला मिला—",
            "सामी कहते हैं, जीव ने उसे देखकर असीम आनंद का पार पा लिया!",
        ],
        "en": [
            "A star from the Unseen rose in the East all on its own,",
            "Spreading its total radiance across all ten directions;",
            "Seen filling every corner of the world, yet standing wholly unique—",
            "Gazing upon it, the soul found boundless peace, says Saami!",
        ],
        "poetic_hi": (
            "अज़ग़ैबी तारा उगा, पूरब में अपने-आप,\n"
            "दस दिस फैला नूर जब, मिटे अंधेरे-ताप;\n"
            "विश्व-व्यापक होकर भी, मिला सबसे न्यारा—\n"
            "देख उसे जी पाया तब, सामी सुख अपारा!"
        ),
        "poetic_en": (
            "A star out of the Unseen climbed the eastern sky alone,\n"
            "Flooding all ten directions with a light no lamp has known.\n"
            "Pervading every earthly speck, yet standing wholly free—\n"
            "One look at it brings endless joy, says Saami, endlessly."
        ),
        "explanation_hi": "आत्म-बोध रूपी अदृश्य तारा जब स्वतः उदय होता है तो दसों दिशाएँ ज्ञान के प्रकाश से भर जाती हैं।",
        "explanation_en": "Self-awareness rises like an unseen dawn star, filling every direction with quiet bliss.",
    },
    {
        "uid": "saami_ishwar_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 199,
        "pdf_page": 419,
        "variants_note": "8-line famous Bazigar sloka spanning san_0570.pdf pp.419-420; clean high-res scan",
        "lines_dev": [
            "हिक हुंदी बाज़ी, बाज़ीगर बहु हाल की,",
            "काथे पीरु फ़क़ीरु अमीरु थियो, काथे शेख़ मुल्लां क़ाज़ी,",
            "काथे गुरु गोसाईं गियानवानु, काथे हजु करे हाजी,",
            "काथे राजा परजा चौधरी, काथे महतो मियांजी,",
            "काथे सूरबीर दातारु थियो, काथे मिनत मोहताजी,",
            "काथे चोरु चुग़लु ठगु मसख़रो, काथे पिंड कटी पाजी,",
            "काथे गणतीअ लखे दुख में, काथे रज़ा में राज़ी,",
            "सामी जंहिं साञी, सो साखी पत पार थी।",
        ],
        "lines_roman": [
            "hika huṁdī bāzī, bāzīgara bahu hāla kī,",
            "kāthe pīru faqīru amīru thiyo, kāthe śeḵẖa mullāṁ qāzī,",
            "kāthe guru gosāīṁ giyānavānu, kāthe haju kare hājī,",
            "kāthe rājā parajā caudharī, kāthe mahato miyāṁjī,",
            "kāthe sūrabīra dātāru thiyo, kāthe minata mohatājī,",
            "kāthe coru cuġalu ṭhagu masaḵẖaro, kāthe piṁḍa kaṭī pājī,",
            "kāthe gaṇatīa lakhe dukha meṁ, kāthe razā meṁ rāzī,",
            "sāmī jaṁhiṁ sāñī, so sākhī pata pāra thī.",
        ],
        "hi": [
            "उस एक बाज़ीगर का यह बहुत रूपों वाला अद्भुत तमाशा चल रहा है:",
            "कहीं वह पीर, फ़क़ीर या अमीर बना है, तो कहीं शेख़, मुल्ला और क़ाज़ी;",
            "कहीं गुरु, गोसाईं या ज्ञानी है, तो कहीं हज करने वाला हाजी;",
            "कहीं राजा, प्रजा या चौधरी है, तो कहीं मुखिया महतो और मियाँजी;",
            "कहीं शूरवीर दानी बनता है, तो कहीं याचना करने वाला मोहताज;",
            "कहीं चोर, चुगलखोर, ठग या मसख़रा है, तो कहीं पाजी और बदमाश;",
            "कहीं चिंता के हिसाब में दुखी है, तो कहीं ईश्वरीय रज़ा में राज़ी—",
            "सामी कहते हैं, जिसने इस एक को जान लिया वह साक्षी बनकर सब पर्दों के पार निकल गया!",
        ],
        "en": [
            "The Master Juggler stages one vast play with countless scenes:",
            "Here a pir, a beggar, or a prince; there a sheikh, mulla, or judge;",
            "Here a guru, monk, or sage; there a pilgrim bound for Hajj;",
            "Here a king, a peasant, or a headman; there a clerk or schoolmaster;",
            "Here a generous hero stands; there a needy supplicant begs;",
            "Here a thief, gossip, cheat, or jester; there a rogue at large;",
            "Here a worrier mourns his tally; there one smiles content in Will—",
            "Who recognizes the Player sees past every veil, says Saami!",
        ],
        "poetic_hi": (
            "एकै बाज़ीगर रचे, बहु-रंगी संसार,\n"
            "कहीं पीर-अमीर-फ़क़ीर है, कहीं क़ाज़ी दरबार;\n"
            "कहीं गोसाईं ज्ञानी बने, कहीं हाजी हज जाय,\n"
            "राजा-परजा-चौधरी, कहीं मियाँ कहलाय;\n"
            "सूरबीर-दानी कहीं, कहीं मोहताज-गरीब,\n"
            "चोर-ठग-मसख़रा कहीं, कहीं बदमाश नसीब;\n"
            "कहीं दुख में गिनती गिने, कहीं रज़ा में मस्त—\n"
            "सामी साक्षी हो लखे, पर्दे हुए सब अस्त!"
        ),
        "poetic_en": (
            "One Magician spins a show with faces without end:\n"
            "Pir and beggar, prince and judge, clerk and reverend friend;\n"
            "Sage and pilgrim on the road, monarch, chief, and clown,\n"
            "Generous hero standing tall, needy head bowed down;\n"
            "Thief and trickster, gossip, rogue, scoundrel in the street,\n"
            "One soul counting bitter loss, one bowing calm and sweet—\n"
            "Recognize the Player here, says Saami, clear of doubt,\n"
            "And witness past the painted curtain every mask thrown out."
        ),
        "explanation_hi": "सभी सामाजिक, धार्मिक और नैतिक भूमिकाएँ एक ही बाज़ीगर का अभिनय हैं; साक्षी बनने पर सारे पर्दे हट जाते हैं।",
        "explanation_en": "Every saint, judge, beggar, and rogue wears a mask in one cosmic play; knowing the Player drops the curtain.",
    },
    {
        "uid": "saami_ishwar_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 200,
        "pdf_page": 420,
        "variants_note": "8-line hymn on san_0570.pdf p.420; clean high-res scan",
        "lines_dev": [
            "कुदरत तुंहिंजी कादिरा, ॾिसी मनि ठरे,",
            "काथे सुलताननि सुलतानु थीन, काथे दरि दरि भीख करेन,",
            "काथे लख लुटाईन ॾींहन में, काथे कौड़ीअ कारण मरेन,",
            "काथे सूरत जो सरदारु थीन, काथे मोहन ज़ौक़ धरे,",
            "काथे ज़ोरावर ज़ालिम थीन, काथे ॾिसी रूप डरेन,",
            "काथे अलबेलो अवधूत थीन, काथे गणतीअ मंझि ग्रेन,",
            "काथे गियान करीन गुलज़ार थी, काथे सुदकी साह भरेन,",
            "मन वाणीअ कों परे, आहे सिफत तुंहिंजी साहिबा।",
        ],
        "lines_roman": [
            "kudrata tuṁhiṁjī kādirā, ɗisī mani ṭhare,",
            "kāthe sulatānani sulatānu thīna, kāthe dari dari bhīkha karena,",
            "kāthe lakha luṭāīna ɗīṁhana meṁ, kāthe kauṛīa kāraṇa marena,",
            "kāthe sūrata jo saradāru thīna, kāthe mohana zauqa dhare,",
            "kāthe zorāvara zālima thīna, kāthe ɗisī rūpa ḍarena,",
            "kāthe alabelo avadhūta thīna, kāthe gaṇatīa maṁjhi grena,",
            "kāthe giyāna karīna gulazāra thī, kāthe sudakī sāha bharena,",
            "mana vāṇīa koṁ pare, āhe siphata tuṁhiṁjī sāhibā.",
        ],
        "hi": [
            "हे समर्थ प्रभु! तेरी कुदरत देखकर मन शांत व स्तब्ध हो जाता है:",
            "कहीं वे सुल्तानों के सुल्तान बनते हैं, कहीं दर-दर भीख माँगते फिरते हैं;",
            "कहीं दिन भर में लाखों लुटा देते हैं, तो कहीं एक कौड़ी के लिए मरते हैं;",
            "कहीं रूप के सरदार बनते हैं, तो कहीं मोहक आनंद का स्वाद लेते हैं;",
            "कहीं शक्तिशाली ज़ालिम हैं, तो कहीं एक झलक देखकर ही डर काँपते हैं;",
            "कहीं अलमस्त अवधूत हैं, तो कहीं चिंताओं के भँवर में गलते हैं;",
            "कहीं ज्ञान से बाग़-बाग़ खिले हैं, तो कहीं सिसकियाँ भर-भर साँस लेते हैं—",
            "हे साहिब! तेरी महिमा मन और वाणी से बिल्कुल परे है!",
        ],
        "en": [
            "O Mighty One, beholding Your craft makes the mind grow calm:",
            "Here emperors rule emperors; there beggars knock door to door;",
            "Here lakhs are tossed away by noon; there men die over one shell;",
            "Here lords of beauty shine; there hearts glow rich with wonder;",
            "Here harsh tyrants stalk; there timid souls shiver at a shadow;",
            "Here carefree renunciants roam; there worriers melt inside worry;",
            "Here wisdom blooms like a garden; there quiet sobs draw heavy breath—",
            "Your praise soars clean past mind and speech, O Master!",
        ],
        "poetic_hi": (
            "तेरी कुदरत क़ादिरा, देख ठरे मन-चैन,\n"
            "कहीं शाहों के शाह हैं, कहीं भीख में रैन;\n"
            "लाख लुटावें एक दिन, कहीं कौड़ी मर जायँ,\n"
            "कहीं रूप-सरदार हैं, कहीं ज़ौक़ समायँ;\n"
            "कहीं ज़ोरवर ज़ालिम, कहीं रूप से डर जाँय,\n"
            "अलबेले अवधूत कहीं, कहीं गिनती गलाँय;\n"
            "ज्ञान-गुलज़ारी कहीं खिली, कहीं सिसकें साँस—\n"
            "मन-वाणी से परे प्रभु, तेरी अनंत उजास!"
        ),
        "poetic_en": (
            "Your wonder calms the gazing mind, Almighty Architect:\n"
            "One crowns the kings of earth, one begs where shadows collect.\n"
            "One scatters fortunes in a day, one dies for one small coin;\n"
            "Beauty commands while terror shrinks where harsh extremes rejoin.\n"
            "Bold mystic roams carefree and wild while anxious ledgers groan;\n"
            "A garden blooms in wisdom's chest while deep sighs break alone—\n"
            "Beyond all words and thoughts, O Lord, Your vast designs remain."
        ),
        "explanation_hi": "वैभव-दारिद्र्य, साहस-भय और ज्ञान-शोक के सभी विरोधाभास उसी एक समर्थ प्रभु की अचिंत्य महिमा के रूप हैं।",
        "explanation_en": "Every sharp human contrast—crown and bowl, garden and sob—belongs inside one unfathomable Majesty.",
    },
    {
        "uid": "saami_ishwar_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 201,
        "pdf_page": 421,
        "variants_note": "clean high-res scan on san_0570.pdf p.421",
        "lines_dev": [
            "ग्यानी आयो आहे, भेखु धरी बाज़ार में,",
            "पाण लुकाई पाण कों, थो खेले नाना भाउ,",
            "गुरु शिष्य पाण थी, लख अलख लखाए,",
            "सामी सहज शियाउ, रांदि रचाईन ख़ुश थी।",
        ],
        "lines_roman": [
            "gyānī āyo āhe, bhekhu dharī bāzāra meṁ,",
            "pāṇa lukāī pāṇa koṁ, tho khele nānā bhāu,",
            "guru śiṣya pāṇa thī, lakha alakha lakhāe,",
            "sāmī sahaja śiyāu, rāṁdi racāīna ḵẖuśa thī.",
        ],
        "hi": [
            "वह परम ज्ञानी स्वयं भेष बदलकर इस संसार के बाज़ार में उतरा है,",
            "अपने-आप से अपने-आपको छिपाकर वह अनेक प्रकार से लीला खेल रहा है;",
            "स्वयं गुरु और स्वयं शिष्य बनकर वह उस अलख का बोध कराता है—",
            "और, सामी कहते हैं, वह परम सहज तत्व ख़ुशी-ख़ुशी यह खेल रच रहा है!",
        ],
        "en": [
            "The All-Wise has stepped right into the market wearing a costume,",
            "Hiding Himself from Himself to play out countless moods;",
            "Becoming both Guru and student, He points to the Unseen—",
            "And happily stages this whole bright game, pure Being itself, says Saami!",
        ],
        "poetic_hi": (
            "ज्ञानी आया भेष धर, इस दुनिया के हाट,\n"
            "आप छिपा आपे थकी, खेले नाना बाट;\n"
            "गुरु-चेला खुद ही बना, लख अलख लखाय—\n"
            "सहज सत्य सामी रचे, रांदि ख़ुशी-मनाय!"
        ),
        "poetic_en": (
            "The Wise One walked straight into town disguised in market wear,\n"
            "Hiding Himself from Himself through every shifting pair.\n"
            "Himself both teacher and the taught, unveiling what is real—\n"
            "He plays the joyful game with ease, says Saami, calm and whole."
        ),
        "explanation_hi": "गुरु, शिष्य और बाज़ार के सभी रूप स्वयं को छुपाकर खेलने वाले एक ही ज्ञानी-स्वरूप की लीला हैं।",
        "explanation_en": "Teacher, student, and marketplace are all one Wise Being playing hide-and-seek with itself.",
    },
    {
        "uid": "saami_ishwar_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 201,
        "pdf_page": 421,
        "variants_note": "clean high-res scan on san_0570.pdf p.421",
        "lines_dev": [
            "भेखु धरी आयो, ख़ाविंदु पाण ख़लक़ में,",
            "चाह वराई चित सां, नाना रंग लायो,",
            "गणतीअ लेखे कों परे, अचरजु मचायो,",
            "सामी समायो, नियारो रहे तपि ज्ञान।",
        ],
        "lines_roman": [
            "bhekhu dharī āyo, ḵẖāviṁdu pāṇa ḵẖalaqa meṁ,",
            "cāha varāī cita sāṁ, nānā raṁga lāyo,",
            "gaṇatīa lekhe koṁ pare, acaraju macāyo,",
            "sāmī samāyo, niyāro rahe tapi giyāna.",
        ],
        "hi": [
            "स्वयं स्वामी ही भेष धारण करके इस सृष्टि के भीतर उतर आया है,",
            "उसने इच्छा-संकल्प के बल से मन में भाँति-भाँति के रंग जमा दिए हैं;",
            "सभी गिनती और हिसाब से परे यह अद्भुत तमाशा खड़ा कर दिया—",
            "सामी कहते हैं, वह सबमें समाया रहकर भी तप-ज्ञान में सबसे न्यारा बना रहता है!",
        ],
        "en": [
            "The Lord Himself walked into creation wearing varied costumes,",
            "Spinning out vivid colors by sheer joyful intent;",
            "Raising a wonder far past every tally and count—",
            "Woven inside all, yet glowing clean apart in wisdom, says Saami!",
        ],
        "poetic_hi": (
            "भेख धरे ख़ाविंद आया, अपनी ख़लक़ मझार,\n"
            "चाह-रंग चित्त से रचे, नाना खेल अपार;\n"
            "गिनती-लेखे से परे, अचरज दिया रचाय—\n"
            "सबमें रमा सामी रहे, न्यारा ज्ञान-समाय!"
        ),
        "poetic_en": (
            "The Master entered His own world disguised in many a shade,\n"
            "Spilling bright colors from His heart across the scene He made.\n"
            "Past ledger, count, and clever guess, the marvel stands unfurled—\n"
            "Inside all things yet set apart in light, beyond the world."
        ),
        "explanation_hi": "सृष्टि में पूरी तरह व्याप्त रहकर भी ईश्वर अपनी अद्वैत शुद्धता और निरालेपन को कभी नहीं खोता।",
        "explanation_en": "Total immanence never reduces divine transcendence; He fills the world while staying spotless.",
    },
    {
        "uid": "saami_ishwar_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 201,
        "pdf_page": 421,
        "variants_note": "clean scan on san_0570.pdf p.421; footnote 1 glosses निहुरो/लचक",
        "lines_dev": [
            "वॾी दिलि कसी, साखीअ सुहणी मोड़िअ सां,",
            "अखियूं अखिन में रखी, सनमुख सदा हंसी,",
            "आदि ॻाल्ह अनीत, पलकन सां ॾसी,",
            "रातियूं ॾींहन वसी, सामी मेंह मिहर जो।",
        ],
        "lines_roman": [
            "vaɗī dili kasī, sākhīa suhaṇī moṛia sāṁ,",
            "akhiyūṁ akhina meṁ rakhī, sanamukha sadā haṁsī,",
            "ādi ɠālha anīta, palakana sāṁ ɗasī,",
            "rātiyūṁ ɗīṁhana vasī, sāmī meṁha mihara jo.",
        ],
        "hi": [
            "उस बड़े दिलदार ने प्यारी सी लचक-अदा से सबका मन मोह लिया,",
            "आँखों में आँखें डाले वह सदा ठीक सामने मुस्कुराता रहता है;",
            "उसने पलकों के संकेत से ही अनादि अखंड बात समझा दी—",
            "और, सामी कहते हैं, उसकी कृपा की बारिश रात-दिन बरसती ही रहती है!",
        ],
        "en": [
            "With huge-hearted grace and a tender sway, He captures the heart,",
            "Gazing eye-to-eye right in front, smiling forever;",
            "With a flick of eyelids He reveals the primal boundless truth—",
            "And the rain of His mercy keeps pouring day and night, says Saami!",
        ],
        "poetic_hi": (
            "दिल मोहा सुहणी अदा से, उस साखी गुणवान,\n"
            "नैन-नैन सामने खड़ा, हँसता सदा सुजान;\n"
            "पलकों के इशारे में, कही अनादि बात—\n"
            "सामी कृपा-मेह की, झड़ी लगे दिन-रात!"
        ),
        "poetic_en": (
            "With open heart and easy sway He steals the watching eye,\n"
            "Standing face-to-face in smile beneath the quiet sky.\n"
            "One blink unveils the primal word before the oldest dawn—\n"
            "And mercy's rain keeps falling sweet, says Saami, on and on."
        ),
        "explanation_hi": "प्रियतम का संकेत शब्दों में नहीं, बल्कि पलकों की मौन मुस्कान और निरंतर बरसती कृपा में मिलता है।",
        "explanation_en": "Grace needs no speech; it speaks through eye-to-eye stillness and unbroken rain of mercy.",
    },
    {
        "uid": "saami_ishwar_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 202,
        "pdf_page": 422,
        "variants_note": "famous 8-line Nagar Nat cosmic-market hymn on san_0570.pdf p.422; clean scan w/ 4 footnotes",
        "lines_dev": [
            "आयो नागर नटु, भेखु धरी बाज़ार में,",
            "वाणीयो चवे बियाईअ री, कॾी वेनो हटु,",
            "पाण वपारी वणिजु थियो, पाण तराज़ी वटु,",
            "रइयत राजा पाण थियो, कायरु सूरु सुभटु,",
            "पाण कुंभारु आवी बणियो, चकु मिटी घटु मटु,",
            "पाण फूलु फलु पतरु थियो, पाण डारु बीजु बटु,",
            "अंदर बाहर दह दिसा, खेले गुपतु परघटु,",
            "पोची खोली पटु, पाण लुकाई पाण खे।",
        ],
        "lines_roman": [
            "āyo nāgara naṭu, bhekhu dharī bāzāra meṁ,",
            "vāṇīyo cave biyāīa rī, kaɗī veno haṭu,",
            "pāṇa vapārī vaṇiju thiyo, pāṇa tarāzī vaṭu,",
            "raiyata rājā pāṇa thiyo, kāyaru sūru subhaṭu,",
            "pāṇa kuṁbhāru āvī baṇiyo, caku miṭī ghaṭu maṭu,",
            "pāṇa phūlu phalu pataru thiyo, pāṇa ḍāru bīju baṭu,",
            "aṁdara bāhara daha disā, khele gupatu paraghaṭu,",
            "pocī kholī paṭu, pāṇa lukāī pāṇa khe.",
        ],
        "hi": [
            "वह चतुर नट (परमात्मा) भेष बदलकर जगत के बाज़ार में उतर आया है,",
            "उसने बिना किसी दूसरे के बनिया बनकर अपनी ही दुकान खोल ली है;",
            "वही स्वयं व्यापारी और व्यापार है, वही तराज़ू और तौलने का बाट है;",
            "वही स्वयं प्रजा और राजा है, वही कायर, शूरवीर और निपुण योद्धा है;",
            "वही स्वयं कुम्हार और भट्टी है, वही चाक, मिट्टी, घड़ा और मटका है;",
            "वही स्वयं फूल, फल और पत्ता है, वही डाल, बीज और वटवृक्ष है;",
            "भीतर, बाहर और दसों दिशाओं में वही गुप्त व प्रकट होकर खेल रहा है—",
            "और अंत में परदा खोलकर ख़ुद को ख़ुद से ही छिपाता-मिलाता है!",
        ],
        "en": [
            "The clever Master-Actor stepped into the market in disguise,",
            "Without a partner, playing merchant, He threw His shop wide open;",
            "Himself the trader and the goods, Himself the scale and weights;",
            "Himself the subject and the king, the coward, hero, knight;",
            "Himself the potter and the kiln, the wheel, clay, jar, and jug;",
            "Himself the blossom, fruit, and leaf, the branch, seed, banyan tree;",
            "Inside, outside, all ten directions, He plays unseen and seen—",
            "Drawing back the curtain once more, hiding Self from Self!",
        ],
        "poetic_hi": (
            "नागर नट आया जगत, भेख धरे बाज़ार,\n"
            "बिन दूजे बनिया बना, खोली हाट-कतार;\n"
            "आप वपारी वणिज खुद, आप तराज़ू-बाट,\n"
            "रैयत-राजा, सूर-कायर, सब उसका ही ठाट;\n"
            "खुद कुम्हार, आवी, चक, मिटी-घट-मट-धार,\n"
            "फूल-फल-पात, डार-बीज, खुद वटवृक्ष अपार;\n"
            "भीतर-बाहर दस दिस खेले, गुप्त-प्रकट अनंत—\n"
            "पट खोल आपे आप छिपाए, लीला अगम-सुदंत!"
        ),
        "poetic_en": (
            "The clever Actor hit the square in bright bazaar array,\n"
            "Opening shop alone with none to bargain or to pay.\n"
            "Himself the merchant and the silk, the balance and the weight,\n"
            "Both king and peasant, coward, knight inside a single state;\n"
            "Himself the potter and the kiln, the wheel, clay, pot, and cup,\n"
            "Flower, leaf, fruit, bough, and banyan seed rising cleanly up.\n"
            "In every corner seen and hid, ten ways He plays the part—\n"
            "Then pulls the veil to hide Himself inside His own bright heart."
        ),
        "explanation_hi": "संपूर्ण बाज़ार, कुम्हार की मिट्टी और वटवृक्ष की शाखाएँ—सब एक ही नागर नट के अद्वैत विस्तार हैं।",
        "explanation_en": "Commerce, pottery, kingship, and the banyan tree all collapse into one Actor performing every role.",
    },
    {
        "uid": "saami_ishwar_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 202,
        "pdf_page": 422,
        "variants_note": "clean high-res scan on san_0570.pdf p.422",
        "lines_dev": [
            "नाना रूप धरे, खियाली खेले पाण सां,",
            "जोड़े बुत मिटीअ जा, जिअं बालकु रांदि करे,",
            "रहे पाण परे, नतु नचाए पुतलियूं।",
        ],
        "lines_roman": [
            "nānā rūpa dhare, khiyālī khele pāṇa sāṁ,",
            "joṛe buta miṭīa jā, jiaṁ bālaku rāṁdi kare,",
            "rahe pāṇa pare, natu nacāe putaliyūṁ.",
        ],
        "hi": [
            "वह कल्पक परमात्मा भाँति-भाँति के रूप धरकर स्वयं अपने से खेलता है,",
            "जैसे कोई बच्चा खेलते हुए मिट्टी की मूरतें गढ़ता और मिटाता रहता है;",
            "वह स्वयं इन सबसे अलग रहकर भी पुतलियों की भाँति सबको नचाता रहता है!",
        ],
        "en": [
            "Assuming countless forms, the Dreamer plays with Himself alone,",
            "Shaping little clay figurines just as a child plays games;",
            "Standing completely clear above, yet making every puppet dance!",
        ],
        "poetic_hi": (
            "नाना रूप धर आप से, खेले खियाल मझार,\n"
            "मिट्टी-बुत बालक रचे, खेलें खेल अपार;\n"
            "रहे दूर खुद निरलेप, पुतलियाँ सदा नचाय!"
        ),
        "poetic_en": (
            "The Dreamer tries a hundred masks to entertain Himself,\n"
            "Molding clay dolls like happy kids lining a dusty shelf.\n"
            "Unbound above the busy floor, He makes each puppet dance."
        ),
        "explanation_hi": "जीव मिट्टी की पुतलियों समान हैं और परमात्मा निष्पक्ष बालक-सा निर्लेप रहकर यह रचना-खेल चलाता है।",
        "explanation_en": "Beings are clay puppets moved effortlessly by a playful Creator who stands untouched above the floor.",
    },
    {
        "uid": "saami_ishwar_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 203,
        "pdf_page": 423,
        "variants_note": "clean scan on san_0570.pdf p.423; Quranic jugular-vein (shahrag) bridge; footnote 1 glosses main artery of neck",
        "lines_dev": [
            "शह-रग कों नज़दीक, सजणु अथे ओॾिड़ो,",
            "कॾी ग़ैरु अंदर मूं, करे ॾिसु तहक़ीक़ु,",
            "नाहक़ु करमु कियो, सामी चए समुझु रे।",
        ],
        "lines_roman": [
            "śaha-raga koṁ nazadīka, sajaṇu athe oɗiṛo,",
            "kaɗī ġairu aṁdara mūṁ, kare ɗisu tahaqīqu,",
            "nāhaqu karamu kiyo, sāmī cae samujhu re.",
        ],
        "hi": [
            "वह प्यारा साजन तो तेरे कंठ की मुख्य धमनी (शह-रग) से भी ज़्यादा नज़दीक है,",
            "ज़रा अपने भीतर से पराएपन की भावना निकालकर सच्ची तहक़ीक़ तो कर;",
            "सामी कहते हैं, ओ समझदार! तूने व्यर्थ ही बाहरी कर्मकांड का बोझ लाद लिया!",
        ],
        "en": [
            "The Beloved stands closer to you than your own jugular vein,",
            "Clear the sense of 'other' from inside and verify it yourself;",
            "Wake up and realize you wasted effort on needless fuss, says Saami!",
        ],
        "poetic_hi": (
            "शह-रग से भी पास है, तेरा सजन समीप,\n"
            "ग़ैर मिटा अंतर परख, जला तहक़ीक़-दीप;\n"
            "नाहक करम बढ़ा लिया, सामी समझ सुजान!"
        ),
        "poetic_en": (
            "Closer than the throat's main vein, the Friend waits right inside;\n"
            "Sweep 'other' out and check yourself before you turn to hide.\n"
            "Why heap up needless fuss, says Saami, when the truth is plain?"
        ),
        "explanation_hi": "क़ुरआन की 'शह-रग' छवि द्वारा सामी बताते हैं कि परमात्मा को बाहर नहीं, द्वैत मिटाकर भीतर ही परखना चाहिए।",
        "explanation_en": "Echoing the jugular-vein teaching, Saami invites direct inward verification past needless ritual.",
    },
    {
        "uid": "saami_ishwar_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 203,
        "pdf_page": 423,
        "variants_note": "clean high-res scan on san_0570.pdf p.423",
        "lines_dev": [
            "बारी में पाणी, तिअं वियापकु वसे सभु में,",
            "सूखम संदि पिरीअ जी, कंहिं जाणाई जाणी,",
            "सामी समाणी, तंहिंजी सुरति सरूप में।",
        ],
        "lines_roman": [
            "bārī meṁ pāṇī, tiaṁ viyāpaku vase sabhu meṁ,",
            "sūkhama saṁdi pirīa jī, kaṁhiṁ jāṇāī jāṇī,",
            "sāmī samāṇī, taṁhiṁjī surati sarūpa meṁ.",
        ],
        "hi": [
            "जैसे घड़े या बावली में जल भरा होता है, वैसे ही वह सर्वव्यापी सबके भीतर बसा है,",
            "प्रियतम की उस अति सूक्ष्म उपस्थिति को किसी विरले ज्ञाता ने ही पहचाना है;",
            "सामी कहते हैं, जिसने जान लिया उसकी सुरति सीधे अपने स्वरूप में समा गई!",
        ],
        "en": [
            "Like water brimming inside a vessel, the All-Pervading fills everything,",
            "A subtle trace of the Beloved known only to a rare awakened soul;",
            "Whose attention melts completely into pure Being, says Saami!",
        ],
        "poetic_hi": (
            "जैसे बारी बीच जल, व्यापक बसे घट-माहिं,\n"
            "सूक्ष्म गति पीतम तणी, विरले जान सकें नाहिं;\n"
            "जिसने जाना सामी कहे, सुरति सरूप समाय!"
        ),
        "poetic_en": (
            "Like water resting in a jar, the Whole dwells in each chest;\n"
            "Rare is the keen explorer who discerns that quiet guest.\n"
            "Whoever spots it merges focus cleanly back in Being."
        ),
        "explanation_hi": "घट में जल की तरह व्याप्त सूक्ष्म ब्रह्म को पहचानते ही जीव की सुरति अपने मूल स्वरूप में लीन हो जाती है।",
        "explanation_en": "Perceiving the subtle presence filling every vessel absorbs attention directly into Being.",
    },
    {
        "uid": "saami_ishwar_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 203,
        "pdf_page": 423,
        "variants_note": "clean scan on san_0570.pdf p.423; pair with #16",
        "lines_dev": [
            "हाज़िरान हुज़ूर, साईं सेवक जे रहे,",
            "पलक पराहों न थिअ, जिअं नैननि में नूरु,",
            "कॾी संसो सूरु, सामी रहे शियाउ में।",
        ],
        "lines_roman": [
            "hāzirāna huzūra, sāīṁ sevaka je rahe,",
            "palaka parāhoṁ n thia, jiaṁ nainani meṁ nūru,",
            "kaɗī saṁso sūru, sāmī rahe śiyāu meṁ.",
        ],
        "hi": [
            "वह स्वामी अपने सेवक के सामने सदा साक्षात उपस्थित रहता है,",
            "एक पलक भर भी दूर नहीं होता—जैसे आँखों के भीतर स्वयं ज्योति बसी रहती है;",
            "इसलिए सारा संशय और शोक निकालकर, सामी कहते हैं, उसी परम तत्व में स्थिर रह!",
        ],
        "en": [
            "The Lord stands visibly present before His devoted servant,",
            "Never a blink away—just like the seeing light inside your eyes;",
            "Drop every doubt and sorrow and rest in Real Substance, says Saami!",
        ],
        "poetic_hi": (
            "हाज़िर-हुज़ूर खड़ा रहे, साईं सेवक पास,\n"
            "पल भर अलग न हो कभी, ज्यों नैनन में उजास;\n"
            "संशय-शोक निकालकर, सामी सत्य-निवास!"
        ),
        "poetic_en": (
            "Right out in front the Master stays beside the faithful heart,\n"
            "Never a blink away—as light and sight don't split apart.\n"
            "So clear out fear and grief, says Saami, grounded in the Real."
        ),
        "explanation_hi": "आँख और उसके प्रकाश का जैसा अभेद संबंध है, वैसा ही ईश्वर और भक्त का नित्य सामीप्य है।",
        "explanation_en": "Like eyesight inseparable from light, the Divine never stands a blink away from the heart.",
    },
    {
        "uid": "saami_ishwar_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 204,
        "pdf_page": 424,
        "variants_note": "clean high-res scan on san_0570.pdf p.424; pair with #15",
        "lines_dev": [
            "हाज़िरान हुज़ूर, सामी ॼाणु सरूप खे,",
            "अंदर बाहर दह दिसां, सदाईं भरपूरु,",
            "जिअं नैननि में नूरु, तिअं सनमुख ॾिसे सुपिरियान।",
        ],
        "lines_roman": [
            "hāzirāna huzūra, sāmī ʝāṇu sarūpa khe,",
            "aṁdara bāhara daha disāṁ, sadāīṁ bharapūru,",
            "jiaṁ nainani meṁ nūru, tiaṁ sanamukha ɗise supiriyāna.",
        ],
        "hi": [
            "सामी कहते हैं, उस निज-स्वरूप को सदा सामने साक्षात उपस्थित जान,",
            "वह भीतर, बाहर और दसों दिशाओं में सदा परिपूर्ण भरा हुआ है;",
            "जैसे नेत्रों में रोशनी रहती है, वैसे ही प्रियतम ठीक सामने दिखलाई पड़ता है!",
        ],
        "en": [
            "Know that true Being as visibly present here and now, says Saami,",
            "Brimming completely full inside, outside, in all ten directions;",
            "Just as radiance lives in the eye, the Beloved shines straight ahead!",
        ],
        "poetic_hi": (
            "हाज़िर-हुज़ूर सरूप को, सामी ले पहचान,\n"
            "अंतर-बाहर दस दिसों, पूरण भरा समान;\n"
            "ज्यों आँखन में नूर है, सन्मुख दिखे सुजान!"
        ),
        "poetic_en": (
            "Recognize Being present now, says Saami, plain to view,\n"
            "Filling inside and out alike, all ten horizons through.\n"
            "Just as brightness warms the eye, the Beloved gleams in front."
        ),
        "explanation_hi": "जब दसों दिशाएँ ईश्वर से भरी दिखती हैं तब प्रियतम को अलग खोजने की ज़रूरत नहीं रहती।",
        "explanation_en": "When all ten directions brim with Presence, the Beloved appears as naturally as light in the eye.",
    },
    {
        "uid": "saami_ishwar_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 204,
        "pdf_page": 424,
        "variants_note": "clean scan on san_0570.pdf p.424; footnote 1 glosses वेर/द्वैत",
        "lines_dev": [
            "अंतरजामी ॼाणु, सामी सुपिरिनि खे,",
            "दुइ न रखे कंहिं सां, सम रहे सभु साणु,",
            "कॾी पांहिंजो पाणु, तूं सेवा करि सरूप जी।",
        ],
        "lines_roman": [
            "aṁtarajāmī ʝāṇu, sāmī supirini khe,",
            "dui n rakhe kaṁhiṁ sāṁ, sama rahe sabhu sāṇu,",
            "kaɗī pāṁhiṁjo pāṇu, tūṁ sevā kari sarūpa jī.",
        ],
        "hi": [
            "सामी कहते हैं, अपने प्रियतम को सबके मन की बात जानने वाला अंतर्यामी समझ,",
            "किसी से भी द्वैत या बैर न रख और सबके साथ समभाव से व्यवहार कर;",
            "अपना 'मैंपन' निकाल बाहर कर और निज-स्वरूप की सच्ची सेवा में लग जा!",
        ],
        "en": [
            "Know the Beloved as the Inner Knower of every heart, says Saami;",
            "Harbor zero division or grudge; stay even with everyone;",
            "Set your own little ego aside and serve pure Being instead!",
        ],
        "poetic_hi": (
            "अंतरयामी जान तू, सामी प्रीत-सरूप,\n"
            "दुइ न रख कोई संग भी, सम चल छाँव न धूप;\n"
            "अपना आपा काढ़ कर, सेवा कर अनूप!"
        ),
        "poetic_en": (
            "Know the Friend sees every heart from deep beneath the skin;\n"
            "Hold no split or secret grudge against your fellow kin.\n"
            "Step clear out of petty self and serve true Being whole."
        ),
        "explanation_hi": "अंतर्यामी परमात्मा में सच्ची आस्था समभाव, निर्वैरता और अहंकार-त्याग से प्रमाणित होती है।",
        "explanation_en": "Belief in an Inner Knower becomes real only through evenness, zero grudge, and ego-free service.",
    },
    {
        "uid": "saami_ishwar_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 204,
        "pdf_page": 424,
        "variants_note": "clean scan on san_0570.pdf p.424; variant couplet noted at foot of page",
        "lines_dev": [
            "सूखम कों सूखमु, अथे राउ अजीब जी,",
            "कटी सारु किमिआ जी, सामी दम क़दम,",
            "जेको अथे कमु, पसण मंझि पिरीअ जे।",
        ],
        "lines_roman": [
            "sūkhama koṁ sūkhamu, athe rāu ajība jī,",
            "kaṭī sāru kimiā jī, sāmī dama qadama,",
            "jeko athe kamu, pasaṇa maṁjhi pirīa je.",
        ],
        "hi": [
            "उस अद्भुत स्वामी की लीला और गति सूक्ष्म से भी अति सूक्ष्म है,",
            "सामी कहते हैं, तू हर साँस और हर क़दम पर इस रसायन-विद्या का सार जान ले;",
            "जो भी काम करने योग्य है वह बस प्रियतम के दर्शन में रमे रहना है!",
        ],
        "en": [
            "Subtler than the subtlest runs that wondrous One's decree;",
            "Trace the secret of this alchemy at every breath and step, says Saami;",
            "The only real work left is staying bathed in the Beloved's sight!",
        ],
        "poetic_hi": (
            "सूक्ष्म से भी सूक्ष्म है, उस अजीब की चाल,\n"
            "हर दम-क़दम रसायन का, सामी साध सँभाल;\n"
            "एक ही काम संसार में, पीतम-दरस निहाल!"
        ),
        "poetic_en": (
            "Finer than the finest thread moves that amazing art;\n"
            "Trace its alchemy each breath and step inside the heart.\n"
            "Only one true work remains: keep gazing on the Friend."
        ),
        "explanation_hi": "हर श्वास में प्रियतम के दर्शन की साधना ही जीवन का सबसे श्रेष्ठ रसायन है।",
        "explanation_en": "Every breath spent noticing the Beloved works the quietest and deepest alchemy.",
    },
    {
        "uid": "saami_ishwar_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 205,
        "pdf_page": 425,
        "variants_note": "clean scan on san_0570.pdf p.425; classic Creator-Creation unity bridge",
        "lines_dev": [
            "ख़लक़ मंझि ख़ालिक़ु, ख़लक़ सभु ख़ालिक़ में,",
            "समुझे को सामी चए, विरलो हरिजनु हिकु,",
            "मिहर करे मालिकु, जंहिं ते परचे पाणेही।",
        ],
        "lines_roman": [
            "ḵẖalaqa maṁjhi ḵẖāliqu, ḵẖalaqa sabhu ḵẖāliqa meṁ,",
            "samujhe ko sāmī cae, viralo harijanu hiku,",
            "mihara kare mālika, jaṁhiṁ te parace pāṇehī.",
        ],
        "hi": [
            "सृष्टि के भीतर स्रष्टा बसा है और सारी सृष्टि स्रष्टा के भीतर समाई है,",
            "सामी कहते हैं, इस रहस्य को कोई एक-आध विरला हरिजन ही समझता है—",
            "जिस पर स्वामी स्वयं कृपा करके अपने-आप प्रकट हो जाता है!",
        ],
        "en": [
            "The Creator dwells inside creation, and all creation rests in the Creator;",
            "Only one rare servant of God truly understands this, says Saami—",
            "The one to whom the Master lovingly reveals Himself unasked!",
        ],
        "poetic_hi": (
            "ख़लक़ बीच ख़ालिक़ रमा, ख़ालिक़ बीच ख़लक़,\n"
            "विरला हरिजन लख सके, सामी यह झलक;\n"
            "जिस पर मालिक महर करे, परचे आपै आप!"
        ),
        "poetic_en": (
            "Maker hides inside the made, the made inside the Maker;\n"
            "Rare is the true servant blessed to be that secret's taker—\n"
            "Only where the Lord bends down to bare Himself in grace."
        ),
        "explanation_hi": "ख़ालिक़ और ख़लक़ की पारस्परिक अद्वैत एकता केवल ईश्वर की कृपा से ही अनुभूत होती है।",
        "explanation_en": "Mutual indwelling of Maker and cosmos is a grace unveiled directly by the Lord.",
    },
    {
        "uid": "saami_ishwar_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 205,
        "pdf_page": 425,
        "variants_note": "clean scan on san_0570.pdf p.425; footnote 1 glosses आकार = रूप",
        "lines_dev": [
            "निरगुणु ऐं सरगुणु, बिई आकार अलख जा,",
            "जंहिंखे प्रेम परतीति सां, मञे तुंहिंजो मनु,",
            "तुंहिंजो करु तदरूपु थी, बिआ भेद भजनि,",
            "प्रीत अथे पूरणु, सामी थींदु सुपिरियान।",
        ],
        "lines_roman": [
            "niraguṇu aiṁ saraguṇu, biī ākāra alakha jā,",
            "jaṁhiṁkhe prema paratīti sāṁ, mañe tuṁhiṁjo manu,",
            "tuṁhiṁjo karu tadarūpu thī, biā bheda bhajani,",
            "prīta athe pūraṇu, sāmī thīṁdu supiriyāna.",
        ],
        "hi": [
            "निर्गुण और सगुण — ये दोनों ही उस एक अलख परमात्मा के रूप हैं,",
            "तू जिसे भी प्रेम और पक्के विश्वास से अपने मन में स्वीकार कर ले;",
            "तेरा अंतर उसी के अनुरूप हो जाएगा और बाक़ी सारे भेदभाग भाग जाएँगे—",
            "और, सामी कहते हैं, जब प्रीति परिपूर्ण होगी तब प्रियतम स्वयं प्रकट हो जाएगा!",
        ],
        "en": [
            "Formless and With-Form are both outlines of the one Unseen;",
            "Whichever way your heart embraces with real love and trust,",
            "Your inner dwelling turns into that shape and all splits flee—",
            "Once love fills to the brim, the Beloved stands revealed, says Saami!",
        ],
        "poetic_hi": (
            "निर्गुण-सगुण दोनों ही हैं, अलख रूप-आकार,\n"
            "प्रेम-प्रतीति से मान ले, मन जिसको इक बार;\n"
            "तदरूप हो तेरा भवन, भागे सब ही भेद—\n"
            "प्रीत पूर्ण हो सामी तब, पीतम मिले अखेद!"
        ),
        "poetic_en": (
            "Unformed and formed are both mere frames around one boundless Name;\n"
            "Whichever shape you love and trust, your heart becomes the same.\n"
            "Then petty walls and quarrels flee without a backward glance—\n"
            "And brimful love unveils the Friend, says Saami, in one trance."
        ),
        "explanation_hi": "निर्गुण-सगुण विवाद व्यर्थ है; निष्कपट प्रेम और प्रतीति से साधक स्वयं ब्रह्म-रूप बन जाता है।",
        "explanation_en": "Skip the Nirguna-vs-Saguna quarrel; sincere trust transforms the heart into what it loves.",
    },
    {
        "uid": "saami_ishwar_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Ishwar Mahima (Alif)",
        "book_page": 205,
        "pdf_page": 425,
        "variants_note": "clean high-res scan on san_0570.pdf p.425",
        "lines_dev": [
            "जंहिं मूं अथे वसु, सो वियापकु थी विसु में,",
            "पाई मुंहुं मेहराण में, तूं ॾियो बारी ॾिसु,",
            "सामी छॾु आलसु, जाॻु त लहीं सुपिरियान।",
        ],
        "lines_roman": [
            "jaṁhiṁ mūṁ athe vasu, so viyāpaku thī visu meṁ,",
            "pāī muṁhuṁ meharāṇa meṁ, tūṁ ɗiyo bārī ɗisu,",
            "sāmī chaɗu ālasu, jāɠu ta lahīṁ supiriyāna.",
        ],
        "hi": [
            "जिसके भीतर तू स्वयं बसता है वही सर्वव्यापी पूरे विश्व में समाया हुआ है,",
            "अरे! इस अनंत मेहराण (सागर) में मुँह डुबोकर और अपनी खिड़की से तो झाँककर देख;",
            "सामी कहते हैं, आलस छोड़ और जाग जा—तभी तू अपने प्रियतम को पा सकेगा!",
        ],
        "en": [
            "The One who holds you in Himself fills the whole wide world;",
            "Dip your face in the Mihran sea and peep through your inner window—",
            "Shake off sleepiness and wake up to claim your Beloved, says Saami!",
        ],
        "poetic_hi": (
            "जिसमें तेरा वास है, सो व्यापक जग-माहिं,\n"
            "मेहराण में मुँह डाल देख, खिड़की खोल निजाहिं;\n"
            "आलस तज कर जाग जा, सामी पिया मिल जाहिं!"
        ),
        "poetic_en": (
            "The One inside whom you reside spreads wide across the earth;\n"
            "Plunge face-first in the Mihran sea and check your window's girth.\n"
            "Shake laziness away, wake up, says Saami—meet the Friend."
        ),
        "explanation_hi": "आलस और प्रमाद त्यागकर अंतर्मुखी झरोखे से देखते ही सर्वव्यापी प्रियतम मिल जाता है।",
        "explanation_en": "Ditch drowsiness and look out the inner window to greet the One already holding the universe.",
    },
]
