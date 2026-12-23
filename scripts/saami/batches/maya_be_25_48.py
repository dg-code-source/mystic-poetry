#!/usr/bin/env python3
"""Batch 5.1c: Maya (Be) #25-48 (san_0570.pdf pp.36-43, book pp.21-28).

Chapter sloka_num: 61..84 (orig_sloka_num: 25..48 under sub_section 'Maya (Be)').
Visually proofed from high-resolution san_0570.pdf scans (left-margin fades on
PDF p.39 cross-checked against OCR & parallel refrains).
"""
from __future__ import annotations

CHAPTER_ID = "maya"
CHAPTER_UID = "saami_ang_01_maya"

CHAPTER_META_OVERRIDE = {
    "title": "माया प्रकरण 1: अण हूंदी बाज़ी, तुंहिंजी करे सिधि थी",
    "theme": "माया, भ्रम और अद्वैत बोध (भाग 1, अलिफ़ 1–36 व बे 1–48)",
    "theme_en": "Maya, Illusion and Non-Dual Awakening (Part 1, Alif 1–36 & Be 1–48)",
    "source_ref": "san_0570 Part 1, book pp. 1–28 (PDF pp. 16–43), Maya (Alif #1–36, Be #1–48)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (माया अलिफ़ 1–36 व बे 1–48)\n"
        "1. **अण हूंदी बाज़ी और अद्वैत दृष्टांत (अलिफ़ 1–36)**: ग्रंथ के पहले अध्याय में रस्सी-सर्प, सीप-चाँदी, मृगतृष्णा और करघे के रूपकों से सामी दिखाते हैं कि जगत की सत्ता कल्पना-जनित है।\n"
        "2. **छद्म रूप और भँवर (बे 1–24)**: माया को मित्र, माता, चबाने वाली शक्ति और चौरासी के फंदे के रूप में चित्रित कर गुरु-ज्ञान व 'घर में घर' का पथ सुझाया गया है।\n"
        "3. **नागिन, डाइन और आकाशवत् अलिप्तता (बे 25–48)**: यहाँ सामी माया को दूर से डँसने वाली काली नागिन, कंगाल बनाने वाली डाइन और मदारी के बंदर जैसा नचाने वाली बताते हैं—जबकि अलिप्त साधक आकाश, शेर और सूफियों की मस्ती की तरह अडिग रहकर 'है भी नहीं, नहीं भी नहीं' के पार स्थित परम सत्य को देखता है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_maya_be_025",
        "sloka_num": 61,
        "orig_sloka_num": 25,
        "sub_section": "Maya (Be)",
        "book_page": 21,
        "pdf_page": 36,
        "variants_note": "gl. महतारी = माता; अलेपु = सब से न्यारा जिस पर असर न हो",
        "lines_dev": [
            "माया महतारी, मोही मारे सभु खे,",
            "कंहिंके छॾे कीनकी, ॾेही छिन धारी,",
            "रहे अलेपु आकास जान, को विरलो विचारी,",
            "सामी संभारी, जंहिं आदी अतीअ पांहिंजी।",
        ],
        "lines_roman": [
            "māyā mahatārī, mohī māre sabhu khe,",
            "kaṁhiṁke chaɗe kīnakī, ɗehī china dhārī,",
            "rahe alepu ākāsa jāna, ko viralo vicārī,",
            "sāmī saṁbhārī, jaṁhiṁ ādī atīa pāṁhiṁjī.",
        ],
        "hi": [
            "माता स्वरूपा माया सबको मोहकर मार डालती है,",
            "किसी को भी नहीं छोड़ती—पल भर में देह-बुद्धि धरा देती है,",
            "कोई विरला विचारशील साधक आकाश की भाँति निर्लिप्त रहता है,",
            "सामी कहते हैं, जिसने अपने आदि और आत्मिक स्वरूप को सँभाल लिया।",
        ],
        "en": [
            "Posing as a mother, Maya charms and strikes down everyone,",
            "She spares none, fastening body-sense upon them in an instant,",
            "Only some rare contemplative abides untouched like the sky,",
            "Guarding, says Saami, his own primordial Self-nature.",
        ],
        "poetic_hi": (
            "माता बनी माया सबको मोहकर मार गिराए,\n"
            "एक पल में देह-बुद्धि का बोझ सिर पर धरवाए;\n"
            "कोई विरला विवेकी गगन सा अलिप्त रह पाया—\n"
            "सामी! जिसने अपना आदि आत्म-रूप सँभाल लिया।"
        ),
        "poetic_en": (
            "Like a doting mother Maya charms and brings each soul to dust,\n"
            "Binding body-pride upon them in a blink of shifting trust.\n"
            "One rare thinker stands untouched as the wide unclouded sky—\n"
            "Guarding, Saami, his First Self where illusions never lie."
        ),
        "explanation_hi": "यदि साधक हर पल 'आदी अतीअ' (अपने मूल आत्म-तत्त्व) की स्मृति सँभालकर रखे, तो संसार के बीच रहकर भी आकाश की भाँति अलिप्त बना रहता है।",
        "explanation_en": "Remembering one's primordial Self-nature ('ādī atīa') lets the thoughtful seeker move through the world as untouched as the open sky.",
    },
    {
        "uid": "saami_maya_be_026",
        "sloka_num": 62,
        "orig_sloka_num": 26,
        "sub_section": "Maya (Be)",
        "book_page": 21,
        "pdf_page": 36,
        "variants_note": "gl. धीर = धीरज; बारो = जलाकर/प्रकाशित कर",
        "lines_dev": [
            "माया मोही मारे, सभिनी खे सामी चए,",
            "पवनि भव सागर में, ॿली ॿलु हारे,",
            "को परेमी लंघी पारि पियो, धीर सची धारे,",
            "बेहद ॾिठो बारे, ॾीओ जंहिं ॾेह में।",
        ],
        "lines_roman": [
            "māyā mohī māre, sabhinī khe sāmī cae,",
            "pavani bhava sāgara meṁ, ɓalī ɓalu hāre,",
            "ko paremī laṁghī pāri piyo, dhīra sacī dhāre,",
            "behadu ɗiṭho bāre, ɗīo jaṁhiṁ ɗeha meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, माया मोहकर सभी को मार गिराती है,",
            "बड़े-बड़े बलशाली अपना बल हारकर भवसागर में जा गिरते हैं,",
            "कोई प्रेमी सच्चा धैर्य धारण करके इसके पार उतर गया,",
            "जिसने इसी देह के भीतर ज्ञान का दीपक जलाकर असीम को देख लिया।",
        ],
        "en": [
            "Maya enchants and strikes down every soul, says Saami,",
            "Even the mighty lose their strength and plunge into the world-sea,",
            "Only some lover holding true patience crossed safely beyond,",
            "Lighting the lamp within this body to behold the Boundless One.",
        ],
        "poetic_hi": (
            "माया मोहकर सबको मार गिराती है सामी,\n"
            "बड़े बलवान भी बल हार भवसागर जा गिरते;\n"
            "कोई प्रेमी सच्चा धीरज धर पार किनारे पहुँचा—\n"
            "इसी देह में दीप जला उसने असीम को देख लिया।"
        ),
        "poetic_en": (
            "Maya charms and beats down all, says Saami, far and wide;\n"
            "Mighty heroes lose their strength and tumble in the tide.\n"
            "One lover kept true steadiness and crossed the raging sea—\n"
            "Lighting a lamp within this frame to see Infinity."
        ),
        "explanation_hi": "बल से नहीं बल्कि सच्चे धैर्य ('धीर सची') और आंतरिक ज्ञान-दीपक से ही इसी शरीर में 'बेहद' (असीम परमात्मा) के दर्शन संभव होते हैं।",
        "explanation_en": "Not brute force, but steady patience lights the lamp inside the body by which the Boundless One becomes plainly visible.",
    },
    {
        "uid": "saami_maya_be_027",
        "sloka_num": 63,
        "orig_sloka_num": 27,
        "sub_section": "Maya (Be)",
        "book_page": 21,
        "pdf_page": 36,
        "variants_note": "gl. ॻारो = फंदा/जाल; नभु = आकाश",
        "lines_dev": [
            "माया मुंहं कारी, मोही कियो माड़हुनि खे,",
            "पाणही पवनि पांहिंजे, पची में ॻारो,",
            "सामी रहे को सूरमो, नभु जान नियारो,",
            "जाॻी जॻु सारो, लख ॾिठो जंहिं लख में।",
        ],
        "lines_roman": [
            "māyā muṁhaṁ kārī, mohī kiyo māṛahuni khe,",
            "pāṇahī pavani pāṁhiṁje, pacī meṁ ɠāro,",
            "sāmī rahe ko sūramo, nabhu jāna niyāro,",
            "jāɠī jaɠu sāro, lakha ɗiṭho jaṁhiṁ lakha meṁ.",
        ],
        "hi": [
            "कलंकित माया ने लोगों को मोहकर वश में कर लिया,",
            "वे आप ही उलझकर अपने फंदे में फँस जाते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही आकाश की तरह अलग (न्यारा) रहता है,",
            "जिसने जागकर सारे जगत को समझ लिया और अलख में उस लक्ष्य को देख लिया।",
        ],
        "en": [
            "Disgraced Maya bewitched humanity and bent them down,",
            "By themselves they tumble straight into their own tangled noose,",
            "Only some hero stays aloof like the open sky, says Saami—",
            "Waking to see the whole world clearly inside the Unseen Goal.",
        ],
        "poetic_hi": (
            "मुँहकाली माया ने सबको मोह-जाल में फँसाया,\n"
            "लोग खुद ही पचकर अपने फंदे में जा उलझे;\n"
            "सामी! कोई सूरमा ही नभ सा सबसे न्यारा रहा—\n"
            "जागकर सारे जग के भीतर अलख लक्ष्य देख लिया।"
        ),
        "poetic_en": (
            "Disgraced Maya charmed the crowd and made their senses spin,\n"
            "Till by themselves they tumbled into traps they wove within.\n"
            "One hero stays as aloof and wide as the unclouded sky—\n"
            "Waking to see the entire world inside the Unseen Eye."
        ),
        "explanation_hi": "'नभु जान नियारो' अर्थात् आकाश जैसा निर्लिप्त भाव! जब साधक जाग जाता है तो पूरा जगत उसे उसी एक अलख तत्त्व के भीतर भासता है।",
        "explanation_en": "Like sky untouched by passing weather, the waking hero sees the whole universe resting inside one imperceptible reality.",
    },
    {
        "uid": "saami_maya_be_028",
        "sloka_num": 64,
        "orig_sloka_num": 28,
        "sub_section": "Maya (Be)",
        "book_page": 22,
        "pdf_page": 37,
        "variants_note": "vivid universal vision: 'सूरत सभनी जाअ, ॾिसी कुल आलम में'",
        "lines_dev": [
            "माया बुरी बला, कंहिंके छॾे कीनकी,",
            "सभ लूटे सभ खे, ॾई हिरस हवा,",
            "तंहिंजो लिखो नांहि को, जंहिंके सचु सहाया,",
            "सूरत सभनी जाअ, ॾिसी कुल आलम में।",
        ],
        "lines_roman": [
            "māyā burī balā, kaṁhiṁke chaɗe kīnakī,",
            "sabha lūṭe sabha khe, ɗaī hirasa havā,",
            "taṁhiṁjo likho nāṁhi ko, jaṁhiṁke sacu sahāyā,",
            "sūrata sabhanī jāa, ɗisī kula ālama meṁ.",
        ],
        "hi": [
            "माया बड़ी बुरी बला है, किसी को भी नहीं छोड़ती,",
            "लालच और वासना की हवा देकर वह सबको लूट लेती है,",
            "पर उसकी कोई गिनती-बाधा नहीं जिसे सत्य का सहारा मिल गया,",
            "वह संपूर्ण जगत में हर स्थान पर एक ही प्रियतम का मुखड़ा देखता है।",
        ],
        "en": [
            "Maya is a fierce plague that spares no one at all,",
            "Blowing the wind of greed and lust, she plunders everyone,",
            "Yet no ledger binds the soul whom Truth itself aids,",
            "Seeing that single radiant Face across the entire universe.",
        ],
        "poetic_hi": (
            "माया बुरी बला है, किसी को न छोड़े कहीं,\n"
            "लालच-वासना की हवा से सबको लूटे यही;\n"
            "पर उसे कोई बंधन नहीं जिसे सच का साथ मिला—\n"
            "सारे आलम में हर जगह उसी की सूरत दिखी सही।"
        ),
        "poetic_en": (
            "Maya's a ruthless plague that never spares a living soul,\n"
            "Fanning winds of greed and want to plunder every goal.\n"
            "No ledger claims the blessed one whom Truth itself attends—\n"
            "Who sees one Face in every place across the world's wide ends."
        ),
        "explanation_hi": "जहाँ सत्य की सहायता ('सचु सहाया') होती है, वहाँ माया की कोई गिनती नहीं चलती—साधक को संपूर्ण आलम में एक ही परमात्म-सूरत प्रकाशित दिखाई देती है।",
        "explanation_en": "Backed by Truth, the seeker slips past Maya's ledger entirely, beholding one divine countenance shining everywhere across creation.",
    },
    {
        "uid": "saami_maya_be_029",
        "sloka_num": 65,
        "orig_sloka_num": 29,
        "sub_section": "Maya (Be)",
        "book_page": 22,
        "pdf_page": 37,
        "variants_note": "gl. मलंगु = मस्त; तरंगु = लहर; iconic 'जल में जल तरंगु' Advaita simile",
        "lines_dev": [
            "ॾूरों हणे ॾंगु, नारी कारी नांगणी,",
            "मूरख मुआ कीतरा, सामी करे संगु,",
            "नियारो रहे नभ जान, को महबती मलंगु,",
            "जल में जल तरंगु, लख ॾिठो जंहिं लख सां।",
        ],
        "lines_roman": [
            "ɗūroṁ haṇe ɗaṁgu, nārī kārī nāṁgaṇī,",
            "mūrakha muā kītarā, sāmī kare saṁgu,",
            "niyāro rahe nabha jāna, ko mahabatī malaṁgu,",
            "jala meṁ jala taraṁgu, lakha ɗiṭho jaṁhiṁ lakha sāṁ.",
        ],
        "hi": [
            "यह काली नागिन जैसी नारी (माया) दूर से ही डँस मारती है,",
            "सामी कहते हैं, इसका संग करके न जाने कितने मूर्ख मर गए,",
            "कोई प्रेम-मस्त फ़क़ीर (मलंग) ही आकाश की तरह अलग रहता है,",
            "जिसने पानी में पानी की तरंग की भाँति उसी अलख को सर्वत्र देख लिया।",
        ],
        "en": [
            "This black serpent-woman strikes her venom from afar,",
            "How many fools perished keeping company with her, says Saami!",
            "Only some love-drunk mystic stays aloof like the wide sky,",
            "Seeing the wave in water as water itself within the Unseen.",
        ],
        "poetic_hi": (
            "दूर से ही डँस मारती यह काली नागिन नारी,\n"
            "संग इसके कितने मूर्ख मर गए बिन बिचारी;\n"
            "कोई प्रेमी मस्त मलंग गगन सा न्यारा रह गया—\n"
            "जल में जल की लहर जान अलख की छवि निहारी।"
        ),
        "poetic_en": (
            "From far away this serpent-woman strikes a deadly bite;\n"
            "How many fools died keeping close inside her shadow's night.\n"
            "One love-drunk wanderer stays untouched as the open sky—\n"
            "Knowing each wave is water still before the Unseen Eye."
        ),
        "explanation_hi": "'जल में जल तरंगु' अद्वैत का सुंदरतम दृष्टांत है: जैसे लहर जल से भिन्न नहीं है, वैसे ही सारा जगत उसी एक परमात्म-चैतन्य में उठने वाली तरंग मात्र है।",
        "explanation_en": "Like a wave that is nothing apart from water, all apparent forms arise inside one undivided reality—disarming the serpent-bite of duality.",
    },
    {
        "uid": "saami_maya_be_030",
        "sloka_num": 66,
        "orig_sloka_num": 30,
        "sub_section": "Maya (Be)",
        "book_page": 22,
        "pdf_page": 37,
        "variants_note": "gl. मुनिरिख = मुनि/ऋषि; निहंगु = अकेला, निःसंगी; अपर = बेरंगी/निर्गुण",
        "lines_dev": [
            "ॾूरों हणे ॾंगु, नारी कारी नांगणी,",
            "मुनि रिख मुआ कीतरा, सामी करे संगु,",
            "विरलो को गुरमुखु बचियो, निराधारु निहंगु,",
            "बेरंगी जो रंगु, ॾिठो जंहिं अभेदु थी।",
        ],
        "lines_roman": [
            "ɗūroṁ haṇe ɗaṁgu, nārī kārī nāṁgaṇī,",
            "muni rikha muā kītarā, sāmī kare saṁgu,",
            "viralo ko guramukhu baciyo, nirādhāru nihaṁgu,",
            "beraṁgī jo raṁgu, ɗiṭho jaṁhiṁ abhedu thī.",
        ],
        "hi": [
            "यह काली नागिन दूर से ही डँस मारती है,",
            "सामी कहते हैं, इसके संग में कितने ही मुनि और ऋषि भी हार गए,",
            "कोई विरला निराश्रित और निःसंगी गुरमुख ही बचा,",
            "जिसने अभेद होकर उस रंग-रहित (निर्गुण) प्रभु का अनुपम रंग देख लिया।",
        ],
        "en": [
            "From afar this black serpent-woman strikes her deadly fang,",
            "How many sages and seers fell keeping her company, says Saami!",
            "Only some rare detached Gurmukh, leaning on none, escaped—",
            "And becoming undivided, beheld the hue of the Colorless One.",
        ],
        "poetic_hi": (
            "दूर से ही डँस मारती यह नागिन है भयंकर,\n"
            "बड़े-बड़े मुनि-ऋषि हारे इसके संग रहकर;\n"
            "कोई विरला निस्संग गुरमुख ही बचा सामी—\n"
            "अभेद होकर उसने निर्गुण का निराला रंग देखा।"
        ),
        "poetic_en": (
            "Even from far away this dark serpent casts her sting,\n"
            "Where sages and old seers went down beneath her binding ring.\n"
            "One lone Gurmukh, leaning on nothing, slipped past every lure—\n"
            "And undivided, saw the dye of the Colorless and Pure."
        ),
        "explanation_hi": "'बेरंगी जो रंगु' अर्थात् जो सब रंगों से परे है, उसी निर्गुण परमात्मा के रंग में रंग जाना ही अभेद ज्ञान है।",
        "explanation_en": "'The hue of the Colorless One' points to the nirguna Absolute beyond all qualities—seen only when one grows undivided and free of earthly props.",
    },
    {
        "uid": "saami_maya_be_031",
        "sloka_num": 67,
        "orig_sloka_num": 31,
        "sub_section": "Maya (Be)",
        "book_page": 23,
        "pdf_page": 38,
        "variants_note": "gl. दूणी = मस्त/ताक़तवर; कलकल = घबराहट/हलचल",
        "lines_dev": [
            "दुखी करे दूणी, माया मोही सभु खे,",
            "कंहिंके छॾे कीनकी, कलकल जी कूटणी,",
            "सामी हणीसु सम जी, कंहिं साधूजन सोती,",
            "मुंहं मोड़ी मोटी, तके न तंहिं तदरूपु थी।",
        ],
        "lines_roman": [
            "dukhī kare dūṇī, māyā mohī sabhu khe,",
            "kaṁhiṁke chaɗe kīnakī, kalakala jī kūṭaṇī,",
            "sāmī haṇīsu sama jī, kaṁhiṁ sādhūjana sotī,",
            "muṁhaṁ moṛī moṭī, take na taṁhiṁ tadarūpu thī.",
        ],
        "hi": [
            "उन्माद से भरी दुष्ट माया सबको मोहकर दुखी करती है,",
            "यह घबराहट व झगड़ा कराने वाली कुटनी किसी को भी नहीं छोड़ती,",
            "सामी कहते हैं, किसी साधुजन ने इस पर समता का सोटा जड़ दिया,",
            "तब वह मुँह मोड़कर लौट गई और उस एकरूप ज्ञानी की ओर फिर देखा तक नहीं।",
        ],
        "en": [
            "Bold and intoxicating, Maya charms and distresses everyone,",
            "This mischief-maker breeding panic leaves no one in peace,",
            "Yet some saint struck her with the staff of equanimity, says Saami,",
            "And turning her face back, she dared not glance at one merged in Truth.",
        ],
        "poetic_hi": (
            "मदमस्त माया सबको मोहकर दुख में डालती है,\n"
            "कलह-घबराहट की कुटनी किसी को न टालती है;\n"
            "किसी साधु ने समता का सोटा जो कसकर मारा—\n"
            "मुँह मोड़ लौट गई, एकरूप की ओर न ताकती है।"
        ),
        "poetic_en": (
            "Wild Maya charms each living soul and fills the heart with ache—\n"
            "A peddler of unrest who lets no sleeper stay awake.\n"
            "One saint met her with poise's staff and drove her from his side;\n"
            "Turning away, she never glanced where One-in-Truth abides."
        ),
        "explanation_hi": "जहाँ 'कलकल' (अशांति और घबराहट) है, वहाँ माया सक्रिय है। साधुजन के समत्व के सामने वही माया अपना मुँह फेरकर चुपचाप लौट जाती है।",
        "explanation_en": "Restless agitation is Maya's signature tool. Struck by a saint's calm equanimity, she turns her face away and leaves the unified knower untouched.",
    },
    {
        "uid": "saami_maya_be_032",
        "sloka_num": 68,
        "orig_sloka_num": 32,
        "sub_section": "Maya (Be)",
        "book_page": 23,
        "pdf_page": 38,
        "variants_note": "gl. ॾंदरी = बड़े दाँत वाली फाड़ने वाली; बक = कंजूस; कंगाल = दरिद्र",
        "lines_dev": [
            "ॾाढी ॾिवाली, माया ॾाइणि ॾंदरी,",
            "सामी कियो जंहिं सभु खे, कसि बक कंगाली,",
            "विरलो को गुरमुखु रहे, कलकल कों खाली,",
            "अंदर अतुअ लाली, परटखु ॾिठी जंहिं पीअ जी।",
        ],
        "lines_roman": [
            "ɗāḍhī ɗivālī, māyā ɗāiṇi ɗaṁdarī,",
            "sāmī kiyo jaṁhiṁ sabhu khe, kasi baka kaṁgālī,",
            "viralo ko guramukhu rahe, kalakala koṁ khālī,",
            "aṁdara atua lālī, paraṭakhu ɗiṭhī jaṁhiṁ pīa jī.",
        ],
        "hi": [
            "यह बड़े दाँतों वाली डाइन माया बड़ी विकराल और दिवाला निकालने वाली है,",
            "सामी कहते हैं, इसने सबको लूटकर कृपण और कंगाल बना दिया,",
            "कोई विरला गुरमुख ही इस घबराहट व हलचल से खाली (मुक्त) रहता है,",
            "जिसने भीतर-ही-भीतर प्रियतम की प्रत्यक्ष लाली (तेज) को देख लिया है।",
        ],
        "en": [
            "A ferocious, bankrupting witch is fanged Maya,",
            "Who stripped everyone down to miserly poverty, says Saami,",
            "Only some rare Gurmukh stays empty of all turmoil—",
            "Having beheld inside the unmistakable radiance of the Beloved.",
        ],
        "poetic_hi": (
            "विकराल डाइन माया सबका दिवाला निकालती है,\n"
            "सामी! सबको लोभी और कंगाल बना डालती है;\n"
            "कोई विरला गुरमुख ही इस हलचल से खाली रहा—\n"
            "जिसने भीतर प्रियतम की साक्षात लाली निहारी है।"
        ),
        "poetic_en": (
            "Maya, a fanged and ruthless witch, brings every house to ruin,\n"
            "Reducing all to grasping need beneath her hollow tune.\n"
            "One rare Gurmukh stays free of storm and all its restless tide—\n"
            "Seeing the Beloved's rosy glow shine plainly deep inside."
        ),
        "explanation_hi": "भौतिक संग्रह के बाद भी जो मन सदा असंतुष्ट रहता है, वही असल 'कंगाल' है। जिसके भीतर प्रियतम की लाली चमक उठी, वह हर हलचल से मुक्त हो जाता है।",
        "explanation_en": "Chasing more leaves the greedy mind impoverished. Free of inner turmoil, the Gurmukh is rich in the direct inner glow of the Beloved.",
    },
    {
        "uid": "saami_maya_be_033",
        "sloka_num": 69,
        "orig_sloka_num": 33,
        "sub_section": "Maya (Be)",
        "book_page": 23,
        "pdf_page": 38,
        "variants_note": "gl. अबदाली = संत/फ़क़ीर (abdal)",
        "lines_dev": [
            "ॾाढी ॾिवाली, माया ठगी मोहणी,",
            "लुटी कियाईं लोक जो, ख़ज़ानो खाली,",
            "सामी को सूर बचियो, आशिक़ु अबदाली,",
            "पूरी गुरपाली, दया जंहिंते दरस जी।",
        ],
        "lines_roman": [
            "ɗāḍhī ɗivālī, māyā ṭhagī mohaṇī,",
            "luṭī kiyāīṁ loka jo, khazāno khālī,",
            "sāmī ko sūra baciyo, āśiqu abadālī,",
            "pūrī gurapālī, dayā jaṁhiṁte darasa jī.",
        ],
        "hi": [
            "यह ठगिनी मोहिनी माया बड़ी विकराल और दिवालिया बनाने वाली है,",
            "इसने लोगों का (आत्म-ज्ञान का) सारा ख़ज़ाना लूटकर खाली कर दिया,",
            "सामी कहते हैं, कोई शूरवीर और संत-प्रकृति प्रेमी ही इससे बच सका,",
            "जिस पर गुरु-पालना पूरी हुई और दर्शन की दया बरसी।",
        ],
        "en": [
            "A harsh, bankrupting cheat is enchanting Maya,",
            "Who plundered people's inner treasury and left it bare,",
            "Only some brave saintly lover escaped her raid, says Saami—",
            "One nourished by full Guru-care and graced with Divine vision.",
        ],
        "poetic_hi": (
            "विकराल ठगिनी माया ने सब कुछ उजाड़ दिया,\n"
            "लोगों का सच्चा ख़ज़ाना लूटकर खाली किया;\n"
            "कोई शूरवीर प्रेमी संत ही बचा सामी इससे—\n"
            "जिस पर पूरे गुरु की दया ने दर्शन बरसा दिया।"
        ),
        "poetic_en": (
            "A ruthless swindler, Maya drained each mortal's secret store,\n"
            "And left the heart's own treasury stripped empty to the core.\n"
            "One valiant saintly lover escaped her greedy raid—\n"
            "Kept safe by full Guru-grace and vision clearly made."
        ),
        "explanation_hi": "'अबदाली' सूफी परंपरा में ईश्वर-रक्षित महान संतों का विशेषण है। गुरु-कृपा की छत्रछाया ही साधक का आंतरिक ख़ज़ाना लुटने से बचाती है।",
        "explanation_en": "'Abadālī' evokes a Sufi saint guarded directly by God. Sheltered by full Guru-grace, such a lover keeps the heart's treasury unplundered.",
    },
    {
        "uid": "saami_maya_be_034",
        "sloka_num": 70,
        "orig_sloka_num": 34,
        "sub_section": "Maya (Be)",
        "book_page": 24,
        "pdf_page": 39,
        "variants_note": "gl. सुपिर = साफ़/निर्मल",
        "lines_dev": [
            "माया करे मकरु, मोही मारे सभु खे,",
            "बनाई बोलवा करे, घुमाई घरु घरु,",
            "इसथिति रहे आकास जान, को साधूजन सुपिर,",
            "पूरनु परमेसरु, सामी ॾिठो जंहिं सम थी।",
        ],
        "lines_roman": [
            "māyā kare makaru, mohī māre sabhu khe,",
            "banāī bolavā kare, ghumāī gharu gharu,",
            "isathiti rahe ākāsa jāna, ko sādhūjana supira,",
            "pūranu paramesaru, sāmī ɗiṭho jaṁhiṁ sama thī.",
        ],
        "hi": [
            "माया छल-कपट रचकर सबको मोहती और मारती है,",
            "तरह-तरह के झमेले खड़ा कर वह जीव को घर-घर भटकाती रहती है,",
            "कोई निर्मल साधुजन ही आकाश की भाँति स्थिर रहता है,",
            "सामी कहते हैं, समभाव में टिककर उसने पूर्ण परमेश्वर के दर्शन कर लिए।",
        ],
        "en": [
            "Weaving guile, Maya bewitches and strikes down everyone,",
            "Stirring clamor and show, she drags souls from door to door,",
            "Only some pure saint abides steadfast as the wide sky,",
            "Seeing the complete Lord, says Saami, in unshaken equanimity.",
        ],
        "poetic_hi": (
            "कपट रचाकर माया सबको मोह-मारती है,\n"
            "शोर-झमेला खड़ा कर घर-घर भटकाती है;\n"
            "कोई निर्मल साधु ही आकाश सा अचल रहता—\n"
            "समभाव में टिक सामी पूर्ण प्रभु को पाता है।"
        ),
        "poetic_en": (
            "Spinning deceit, Maya bewitches all across the floor,\n"
            "And drags them round with noisy show from door to shifting door.\n"
            "One spotless saint stays steadfast like the unclouded sky—\n"
            "And sees the complete Lord in calm and even eye."
        ),
        "explanation_hi": "संसार के अंतहीन झमेले जीव को दर-दर भटकाते हैं; पर निर्मल चित्त वाला साधु आकाशवत् शांत होकर हर जगह पूर्ण परमेश्वर को देखता है।",
        "explanation_en": "Maya's noisy spectacle keeps restless minds moving door to door. Pure and sky-still, the saint recognizes the complete Lord in equipoise.",
    },
    {
        "uid": "saami_maya_be_035",
        "sloka_num": 71,
        "orig_sloka_num": 35,
        "sub_section": "Maya (Be)",
        "book_page": 24,
        "pdf_page": 39,
        "variants_note": "gl. दुतरु = पार से परे/उत्कृष्ट विवेकी; faded left edge on p.39 verified via OCR & refrain",
        "lines_dev": [
            "माया करे मकरु, मूरख मोहिया मोह सां,",
            "पनी ॾई पाण खे, पवनि भव सागरु,",
            "सामी तरियो साध संगि, को दानाहु दुतरु,",
            "पूरनु परमेसरु, ॾिठो जंहिं आकास जान।",
        ],
        "lines_roman": [
            "māyā kare makaru, mūrakha mohiyā moha sāṁ,",
            "panī ɗaī pāṇa khe, pavani bhava sāgaru,",
            "sāmī tariyo sādha saṁgi, ko dānāhu dutaru,",
            "pūranu paramesaru, ɗiṭho jaṁhiṁ ākāsa jāna.",
        ],
        "hi": [
            "माया छल-कपट करके मूर्खों को मोह से भरमाती है,",
            "स्वयं को कोसते हुए वे भवसागर में आ गिरते हैं,",
            "सामी कहते हैं, कोई विवेकी और उच्च बुद्धि साधक साधु-संग से तर गया,",
            "जिसने आकाश की भाँति सर्वव्यापी पूर्ण परमेश्वर का दर्शन किया।",
        ],
        "en": [
            "Maya plays her tricks and bewitches fools with attachment,",
            "Blaming themselves, they tumble into the ocean of becoming,",
            "Yet some rare wise soul crossed over in saintly company, says Saami—",
            "Beholding the complete Lord vast and clear as the sky.",
        ],
        "poetic_hi": (
            "कपट से माया ने मूर्खों को मोह में बांधा,\n"
            "खुद को दोष देते वे भवसागर जा गिरे;\n"
            "कोई ज्ञानी विवेकी ही साधु-संग से तर गया—\n"
            "सामी! पूर्ण परमेश्वर को आकाश सम देख लिया।"
        ),
        "poetic_en": (
            "With craft Maya entraps the fools in nets of yearning blind,\n"
            "So blaming self, they plunge inside the sea of mortal mind.\n"
            "One wise soul in a saint's retreat crossed over clear and free—\n"
            "Seeing the complete Lord vast as sky and boundary-free."
        ),
        "explanation_hi": "आत्म-दोष से दुख नहीं मिटता; साधु-संगत ही भवसागर से पार ले जाती है जहाँ पूर्ण परमेश्वर आकाशवत् सर्वत्र व्याप्त दिखता है।",
        "explanation_en": "Self-reproach sinks the mind deeper into the world-sea; saintly fellowship lifts the wise seeker to sky-wide sight of the complete Lord.",
    },
    {
        "uid": "saami_maya_be_036",
        "sloka_num": 72,
        "orig_sloka_num": 36,
        "sub_section": "Maya (Be)",
        "book_page": 24,
        "pdf_page": 39,
        "variants_note": "faded left edge on p.39 restored via standard refrain & visible script",
        "lines_dev": [
            "माया करे मकरु, मोही मारे सभु खे,",
            "नाही रतीअ जेतिरो, ॾाइणि कंहिंजो डरु,",
            "सामी बचियो को सूरमो, सुजाॻो सेरु,",
            "पूरनु परमेसरु, ॾिठो जंहिं आकास जान।",
        ],
        "lines_roman": [
            "māyā kare makaru, mohī māre sabhu khe,",
            "nāhī ratīa jetiro, ɗāiṇi kaṁhiṁjo ḍaru,",
            "sāmī baciyo ko sūramo, sujāɠo seru,",
            "pūranu paramesaru, ɗiṭho jaṁhiṁ ākāsa jāna.",
        ],
        "hi": [
            "माया छल-कपट करके सबको मोहती और मारती है,",
            "इस डाइन को किसी का रत्ती भर भी डर नहीं लगता,",
            "सामी कहते हैं, कोई शूरवीर और जागा हुआ शेर ही इससे बच सका,",
            "जिसने आकाश के समान सर्वव्यापी पूर्ण परमेश्वर को देखा।",
        ],
        "en": [
            "Maya plies her tricks and strikes down everyone she charms,",
            "This witch feels not a grain of fear of any mortal soul,",
            "Only some brave, awakened lion escaped, says Saami—",
            "Beholding the complete Lord wide and pure as the sky.",
        ],
        "poetic_hi": (
            "कपट से माया सबको मोहकर मारती है,\n"
            "रत्ती भर भी किसी से यह डाइन न डरती है;\n"
            "सामी! कोई सूरमा जागा शेर ही बच पाया—\n"
            "जिसने पूर्ण परमेश्वर को आकाश सम देखा है।"
        ),
        "poetic_en": (
            "By guile Maya enchants and strikes all creatures far and near;\n"
            "Not a speck of awe or shame can make this sorceress fear.\n"
            "One valiant, wide-awake lion stood unharmed and passed her by—\n"
            "Gazing upon the complete Lord open as the sky."
        ),
        "explanation_hi": "जिस माया को किसी का रत्ती भर भी भय नहीं, उसका सामना केवल जागा हुआ निर्भीक साधक ('सुजाॻो सेरु') ही कर पाता है।",
        "explanation_en": "Fearless toward worldly power, Maya yields only to the awake, lion-hearted seeker rooted in sky-wide realization.",
    },
    {
        "uid": "saami_maya_be_037",
        "sloka_num": 73,
        "orig_sloka_num": 37,
        "sub_section": "Maya (Be)",
        "book_page": 25,
        "pdf_page": 40,
        "variants_note": "gl. अचर = न हिलने/नष्ट होने वाला (eternal); निदरा = तंद्रा/आलस्य",
        "lines_dev": [
            "माया करे मकरु, मोही मारे सभु खे,",
            "रहे अलेपु आकास जान, को निरासु निदरा,",
            "परची लधो पांहिंजो, अतीअ आदी घरु,",
            "सामी जुरी अचर, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "māyā kare makaru, mohī māre sabhu khe,",
            "rahe alepu ākāsa jāna, ko nirāsu nidarā,",
            "paracī ladho pāṁhiṁjo, atīa ādī gharu,",
            "sāmī jurī acara, māṇe mauja mukati jī.",
        ],
        "hi": [
            "माया छल-कपट रचकर सबको मोहती और मारती है,",
            "पर आशान्वित कामनाओं व आलस्य से मुक्त कोई साधक आकाश सा निर्लिप्त रहता है,",
            "परिचित होकर उसने अपना आदि आत्म-घर प्राप्त कर लिया,",
            "सामी कहते हैं, अविनाशी अचल से जुड़कर वह मुक्ति की मौज भोगता है।",
        ],
        "en": [
            "Maya works her guile and strikes down all she charms,",
            "Yet some soul free of craving and drowsiness stays pure as the sky,",
            "Coming home, he recovered his primordial abode of the Self,",
            "And joined to the Imperishable, says Saami, revels in freedom's bliss.",
        ],
        "poetic_hi": (
            "कपट से माया सबको मोहकर मारती फिरती,\n"
            "कोई आशा-निद्रा से मुक्त गगन सा अलिप्त रहता;\n"
            "पहचानकर उसने अपना आदि आत्म-घर पाया—\n"
            "सामी! अविनाशी से जुड़ मुक्ति की मौज लूटता।"
        ),
        "poetic_en": (
            "Maya casts her wiles and beats all mortals to the ground;\n"
            "One soul past hope and slumber stays unsoiled as sky around.\n"
            "Coming home, he recognized his first immortal place—\n"
            "And joined to the Unchanging, tastes liberation's grace."
        ),
        "explanation_hi": "आशा (तृष्णा) और निद्रा (आलस्य/प्रमाद)—इन दोनों के छूटने पर ही साधक आकाशवत् अलिप्त होकर मुक्ति की मौज का अनुभव करता है।",
        "explanation_en": "Free from both anxious expectation and spiritual slumber, the seeker rests untouched like the sky and enjoys liberation right now.",
    },
    {
        "uid": "saami_maya_be_038",
        "sloka_num": 74,
        "orig_sloka_num": 38,
        "sub_section": "Maya (Be)",
        "book_page": 25,
        "pdf_page": 40,
        "variants_note": "gl. परतीति = विश्वास/वीसाह",
        "lines_dev": [
            "माया मकरु करे, मोही मारे सभु खे,",
            "सामी रहे को सूरमो, पापिन कों परे,",
            "पीतो जंहिं परतीति सां, पियालो पाक भरे,",
            "सभ में ॾिसी तरे, पांहिंजी अखियन पाण खे।",
        ],
        "lines_roman": [
            "māyā makaru kare, mohī māre sabhu khe,",
            "sāmī rahe ko sūramo, pāpina koṁ pare,",
            "pīto jaṁhiṁ paratīti sāṁ, piyālo pāka bhare,",
            "sabha meṁ ɗisī tare, pāṁhiṁjī akhiyana pāṇa khe.",
        ],
        "hi": [
            "माया छल-कपट रचकर सबको मोहती और मारती है,",
            "सामी कहते हैं, कोई शूरवीर ही पाप-प्रवृत्तियों से दूर रहता है,",
            "जिसने अटूट विश्वास से प्रेम का पवित्र प्याला भरकर पी लिया,",
            "वह सब में अपनी ही आँखों से अपने आप को देखकर तर जाता है।",
        ],
        "en": [
            "Maya spins deceit and strikes down every charmed soul,",
            "Yet some brave hero stands far beyond all sin, says Saami,",
            "Having drunk with steadfast trust a brimming cup of purity,",
            "He crosses over, seeing his own Self everywhere with his own eyes.",
        ],
        "poetic_hi": (
            "कपट से माया सबको मोह-मारती है,\n"
            "कोई शूरवीर ही पापों से परे ठहरता है;\n"
            "अटूट विश्वास का पावन प्याला जिसने भर पी लिया—\n"
            "सामी! सब में अपना आपा देख पार उतरता है।"
        ),
        "poetic_en": (
            "With craft Maya enchants and beats down every crowd;\n"
            "One hero stays far past all fault, humble and unbowed.\n"
            "Drinking deep with steady trust the pure and brimming cup,\n"
            "He sees his Self in all, and crosses safely up."
        ),
        "explanation_hi": "'परतीति का पाक प्याला'—अर्थात् निर्मल श्रद्धा और निष्काम प्रेम—पीने के बाद साधक को हर प्राणी में अपना ही आत्म-स्वरूप दिखता है।",
        "explanation_en": "Drinking the pure cup of trust ('paratīti') frees the seeker from error and reveals the same Self shining inside every being.",
    },
    {
        "uid": "saami_maya_be_039",
        "sloka_num": 75,
        "orig_sloka_num": 39,
        "sub_section": "Maya (Be)",
        "book_page": 25,
        "pdf_page": 40,
        "variants_note": "Sufi-Vedantic blend: दिलासे (false hopes) vs अतीअ आतमा",
        "lines_dev": [
            "सभु खे दिलासे, लाती माया मोहणी,",
            "फिरणी फाहीअ में विझी, पलक न थी पासे,",
            "कइसु गुमु गियान सां, कंहिं नेही निरासे,",
            "सामी सम पासे, जंहिंके अतीअ आतमा।",
        ],
        "lines_roman": [
            "sabhu khe dilāse, lātī māyā mohaṇī,",
            "phiraṇī phāhīa meṁ vijhī, palaka na thī pāse,",
            "kaisu gumu giyāna sāṁ, kaṁhiṁ nehī nirāse,",
            "sāmī sama pāse, jaṁhiṁke atīa ātamā.",
        ],
        "hi": [
            "मोहिनी माया सबको झूठे दिलासों में उलझा लेती है,",
            "भ्रमण के फंदे में डालकर वह पल भर को भी पीछे नहीं हटती,",
            "किसी आशा-रहित प्रेमी ने ज्ञान से उसे विलीन कर दिया,",
            "सामी कहते हैं, जिसके निकट परम आत्मा सदा समभाव में उपस्थित है।",
        ],
        "en": [
            "Enchanting Maya keeps everyone strung along on false hopes,",
            "Caught inside the noose of roaming, she never steps aside a blink,",
            "Only some desireless lover dissolved her through wisdom, says Saami—",
            "He beside whom the supreme Self forever stands in equipoise.",
        ],
        "poetic_hi": (
            "झूठे दिलासे देकर माया सबको बहकाती है,\n"
            "भव-फंदे में डाल पल भर भी दूर न जाती है;\n"
            "किसी निरास प्रेमी ने ज्ञान से उसे मिटा दिया—\n"
            "सामी! परम आत्मा समभाव में जिसके संग बसी है।"
        ),
        "poetic_en": (
            "Maya hooks each wandering heart on promises of gold,\n"
            "Tightening the wheel of birth and never letting hold.\n"
            "One lover free of idle hope dissolved her through clear light—\n"
            "And keeps the supreme Self beside in calm and even sight."
        ),
        "explanation_hi": "माया का सबसे मीठा जाल 'झूठा दिलासा' (कल सुख मिलेगा!) है। जो प्रेमी उस झूठी आशा को छोड़ देता है, वह पाता है कि परम आत्मा अभी और यहीं उसके पास है।",
        "explanation_en": "Maya's sweetest hook is deferred promise—'tomorrow will satisfy you.' Dropping false expectation unveils the supreme Self already standing near.",
    },
    {
        "uid": "saami_maya_be_040",
        "sloka_num": 76,
        "orig_sloka_num": 40,
        "sub_section": "Maya (Be)",
        "book_page": 26,
        "pdf_page": 41,
        "variants_note": "gl. भव सिंधु = संसार सागर",
        "lines_dev": [
            "सभु खे रुआरे, मोही माया मोहणी,",
            "पवाई भव सिंधु में, नाना रूप धारे,",
            "सामी बचियो को सूरमो, सतिगुर संभारे,",
            "बेहद ॾिठो बारे, पूरनु जंहिं पीअ खे।",
        ],
        "lines_roman": [
            "sabhu khe ruāre, mohī māyā mohaṇī,",
            "pavāī bhava siṁdhu meṁ, nānā rūpa dhāre,",
            "sāmī baciyo ko sūramo, satigura saṁbhāre,",
            "behadu ɗiṭho bāre, pūranu jaṁhiṁ pīa khe.",
        ],
        "hi": [
            "मोहिनी माया सबको मोहकर अंततः रुलाती है,",
            "नाना रूप धरकर वह जीवों को भव-सिंधु में गिराती रहती है,",
            "सामी कहते हैं, कोई शूरवीर ही सतगुरु का स्मरण कर बच सका,",
            "जिसने ज्ञान-ज्योति जलाकर पूर्ण असीम प्रियतम का दर्शन किया।",
        ],
        "en": [
            "Maya the charmer lures everyone only to make them weep,",
            "Taking countless shapes, she drops souls into the ocean of becoming,",
            "Only some brave hero saved himself remembering the true Guru, says Saami—",
            "Kindling the lamp to behold the boundless, complete Beloved.",
        ],
        "poetic_hi": (
            "पहले रिझाती, फिर सबको यह माया रुलाती है,\n"
            "नाना रूप धर भवसागर में गिराती जाती है;\n"
            "सामी! कोई सूरमा सतगुरु सुमिर बच पाया—\n"
            "जिसने दीप जला पूर्ण असीम प्रिय को पाया है।"
        ),
        "poetic_en": (
            "Maya lures each trusting heart only to leave it weeping,\n"
            "Changing masks to cast them down where ocean tides are sweeping.\n"
            "One hero stayed safe holding fast remembrance of the Guru—\n"
            "Kindling a flame to see the Beloved complete and true."
        ),
        "explanation_hi": "हर आसक्ति का आरंभ हँसी से पर अंत आँसुओं में होता है। सतगुरु का स्मरण ही वह नौका है जो भव-सिंधु से निकालकर असीम प्रियतम से मिलाती है।",
        "explanation_en": "Worldly infatuation begins with sparkle and ends in tears. Remembering the true Guru carries the seeker beyond shifting masks to the boundless Beloved.",
    },
    {
        "uid": "saami_maya_be_041",
        "sloka_num": 77,
        "orig_sloka_num": 41,
        "sub_section": "Maya (Be)",
        "book_page": 26,
        "pdf_page": 41,
        "variants_note": "gl. फकल = फंदे; माउ = माता/प्रेम",
        "lines_dev": [
            "करे फकल साणु, सभु खे माया मोहणी,",
            "लधूं खाराई लोभ जा, करे महबति माउ,",
            "रहे अलेपु आकास जान, को साधूजन सुजाणु,",
            "तली रखियाईं पाणु, सामी भेद भरम कों।",
        ],
        "lines_roman": [
            "kare phakala sāṇu, sabhu khe māyā mohaṇī,",
            "ladhūṁ khārāī lobha jā, kare mahabati māu,",
            "rahe alepu ākāsa jāna, ko sādhūjana sujāṇu,",
            "talī rakhiyāīṁ pāṇu, sāmī bheda bharama koṁ.",
        ],
        "hi": [
            "मोहिनी माया सबको छल-फंदों के साथ बाँध लेती है,",
            "माता जैसा प्रेम दिखाकर वह सबको लोभ के लड्डू खिलाती है,",
            "कोई समझदार साधुजन आकाश की तरह अलिप्त रहता है,",
            "सामी कहते हैं, उसने भेद और भ्रम को त्यागकर स्वयं को स्थिर रखा।",
        ],
        "en": [
            "Enchanting Maya ensnares everyone with artful tricks,",
            "Playing a mother's love, she feeds them the sweet-balls of greed,",
            "Only some wise saint remains untouched like the open sky,",
            "Setting himself cleanly above division and doubt, says Saami.",
        ],
        "poetic_hi": (
            "छल-फंदों से माया सबको अपने जाल फँसाती,\n"
            "माँ का प्यार जताकर लोभ के लड्डू खिलाती;\n"
            "कोई ज्ञानी साधु ही आकाश सा अलिप्त रहता—\n"
            "सामी! भेद-भ्रम तजकर निज पद में टिक जाता।"
        ),
        "poetic_en": (
            "Maya ties up everyone with sleek and artful snares,\n"
            "Feeding sweets of greed beneath a mother's tender airs.\n"
            "One discerning saint stays clear as sky above the cloud—\n"
            "Lifting himself past error's reach, unshaken by the crowd."
        ),
        "explanation_hi": "'लोभ के लड्डू' क्षणिक मधुरता देते हैं पर भीतर बंधन गहरा करते हैं। विवेकी साधु उन्हें चखने के बजाय भेद-भ्रम से ऊपर स्थित रहता है।",
        "explanation_en": "Greed tastes sweet at first—like a sugar ball offered by a doting mother—yet tightens illusion's noose. Wise detachment keeps the saint sky-free.",
    },
    {
        "uid": "saami_maya_be_042",
        "sloka_num": 78,
        "orig_sloka_num": 42,
        "sub_section": "Maya (Be)",
        "book_page": 26,
        "pdf_page": 41,
        "variants_note": "gl. मरकट = बंदर; बुत = काया/फाही; सुमत = सद्बुद्धि/सियाणप",
        "lines_dev": [
            "माया किया मरकट, मोही जीअ जहान जा,",
            "पवनि भव सागर में, बुजी पाई गंत,",
            "कठी सभ कामना, समुझी कंहिं सुमत,",
            "पाई खमिया खत, सामी सुते सराए में।",
        ],
        "lines_roman": [
            "māyā kiyā marakaṭa, mohī jīa jahāna jā,",
            "pavani bhava sāgara meṁ, bujī pāī gaṁta,",
            "kaṭhī sabha kāmanā, samujhī kaṁhiṁ sumata,",
            "pāī khamiyā khata, sāmī sute sarāe meṁ.",
        ],
        "hi": [
            "माया ने जगत के जीवों को मोहकर मदारी के बंदर जैसा बना दिया,",
            "वे बंधन की डोरी पहनकर भवसागर में गिरते रहते हैं,",
            "किसी सुबुद्धि साधक ने विवेक से सारी कामनाएँ काट डालीं,",
            "सामी कहते हैं, क्षमा-संतोष की चिट्ठी पाकर वह इस सराय में निश्चिंत सोता है।",
        ],
        "en": [
            "Maya turned all creatures of the world into dancing monkeys,",
            "Bound in knotted cords, they tumble inside the world-sea,",
            "Yet some wise soul understood and severed every craving,",
            "Holding a charter of forbearance, says Saami, he sleeps easy in this inn.",
        ],
        "poetic_hi": (
            "जग के जीवों को माया ने बंदर बना नचाया,\n"
            "गले फंदा डाल सबको भवसागर में गिराया;\n"
            "किसी सुबुद्धि ने समझकर सब कामना काट डाली—\n"
            "क्षमा की पाती पा सामी सराय में सुख से सोया।"
        ),
        "poetic_en": (
            "Maya turned all mortal folk to monkeys on a string,\n"
            "Knotted round and tumbled where the roaring waters swing.\n"
            "One wise heart saw the trap and cut all craving clean away—\n"
            "And sleeps in peace inside this inn, signed off with grace to stay."
        ),
        "explanation_hi": "संसार एक अस्थायी 'सराय' (धर्मशाला) है। मदारी के बंदर की तरह नाचना छोड़कर जब साधक कामनाएँ काट देता है, तब क्षमा और संतोष ही उसका सच्चा विश्राम बन जाते हैं।",
        "explanation_en": "This body and world are only a roadside inn. Cutting craving breaks the trainer's string, turning life into peaceful rest grounded in forbearance.",
    },
    {
        "uid": "saami_maya_be_043",
        "sloka_num": 79,
        "orig_sloka_num": 43,
        "sub_section": "Maya (Be)",
        "book_page": 27,
        "pdf_page": 42,
        "variants_note": "vivid imagery of 'ज़ोरून ज़ार' weeping & 'सुरति सनिवार'",
        "lines_dev": [
            "ॾिए नितु माया मार, करे ज़ेर जीअनि खे,",
            "पवनि भव सागर में, रुअनि ज़ारोन ज़ार,",
            "कइसु गुमु गियान सां, कंहिं हरिजन होशियार,",
            "जंहिंके सुरति सनिवार, सामी ॾिनी सतिगुरू।",
        ],
        "lines_roman": [
            "ɗie nitu māyā māra, kare zera jīani khe,",
            "pavani bhava sāgara meṁ, ruani zārona zāra,",
            "kaisu gumu giyāna sāṁ, kaṁhiṁ harijana hośiyāra,",
            "jaṁhiṁke surati sanivāra, sāmī ɗinī satigurū.",
        ],
        "hi": [
            "माया जीवों को पराजित करके रोज़ मार देती रहती है,",
            "भवसागर में गिरकर वे फूट-फूटकर रोते रहते हैं,",
            "पर किसी सावधान हरिजन ने ज्ञान से उसे मिटा दिया,",
            "सामी कहते हैं, जिसे सतगुरु ने स्थिर सुरति (ध्यान-सम्पत्ति) प्रदान की है।",
        ],
        "en": [
            "Maya deals daily blows and brings all souls under her heel,",
            "Plunged in the ocean of becoming, they weep bitter tears,",
            "Only some alert servant of Hari dissolved her with wisdom—",
            "Endowed, says Saami, with steady awareness bestowed by the true Guru.",
        ],
        "poetic_hi": (
            "नित मार दे माया जीवों को लाचार बनाती है,\n"
            "भवसागर में वे फूट-फूटकर रोते रह जाते हैं;\n"
            "पर किसी सचेत हरिजन ने ज्ञान से उसे मिटाया—\n"
            "सामी! सतगुरु की दी हुई सुरति ने राह दिखाई है।"
        ),
        "poetic_en": (
            "Day by day Maya beats the crowd and bends them to her knee,\n"
            "Where drowning in the ocean-waves they weep relentlessly.\n"
            "One watchful servant of the Lord dissolved her by clear light—\n"
            "With steady mindfulness bestowed by the true Guru bright."
        ),
        "explanation_hi": "माया के प्रहारों से बचने की ढाल 'सुरति' (सतगुरु की दी हुई अखंड आत्म-स्मृति) है, जो साधक को हर क्षण सावधान ('होशियार') रखती है।",
        "explanation_en": "Steady, Guru-given mindfulness ('surati') keeps the alert devotee impervious to the daily blows that leave unawakened hearts weeping.",
    },
    {
        "uid": "saami_maya_be_044",
        "sloka_num": 80,
        "orig_sloka_num": 44,
        "sub_section": "Maya (Be)",
        "book_page": 27,
        "pdf_page": 42,
        "variants_note": "gl. परहेजु = बचाव/संयम; करनीजो = हाथ का भाला/सच्चाई का नेज़ा",
        "lines_dev": [
            "कढी कलेजो माया, ॾाइणि सभु जो,",
            "कंहिंके करे कीनकी, पापण परहेजु,",
            "सामी हणीसु सच जो, कंहिं नेही करनीजो,",
            "वरे जंहिं विज्हो, ॾिठो अतीअ आतमा।",
        ],
        "lines_roman": [
            "kaḍhī kalejo māyā, ɗāiṇi sabhu jo,",
            "kaṁhiṁke kare kīnakī, pāpaṇa paraheju,",
            "sāmī haṇīsu saca jo, kaṁhiṁ nehī karanījo,",
            "vare jaṁhiṁ vijho, ɗiṭho atīa ātamā.",
        ],
        "hi": [
            "यह डाइन माया सबका कलेजा निकाल लेती है,",
            "यह पापिन किसी के भी साथ कोई लिहाज़ या परहेज़ नहीं करती,",
            "सामी कहते हैं, किसी प्रेमी ने इस पर सत्य का भाला चला दिया,",
            "और पलटकर भीतर ही उस परम आत्मा का दर्शन कर लिया।",
        ],
        "en": [
            "This witch Maya plucks out the very heart of everyone,",
            "Sinful and ruthless, she spares no one out of restraint,",
            "Yet some lover hurled the spear of Truth straight through her, says Saami,",
            "And turning close inward, beheld the supreme transcendent Self.",
        ],
        "poetic_hi": (
            "सबका कलेजा निकाल ले यह डाइन माया,\n"
            "पापिन किसी पर ज़रा भी न तरस खाया;\n"
            "पर किसी प्रेमी ने सत्य का नेज़ा कसकर मारा—\n"
            "सामी! लौटकर भीतर ही परम आत्मा को पाया।"
        ),
        "poetic_en": (
            "Maya the witch plucks out the heart of every soul alive,\n"
            "Showing no mercy, no restraint, wherever they arrive.\n"
            "One lover drove the spear of Truth straight through her bold disguise—\n"
            "And turning close within, beheld the Self before his eyes."
        ),
        "explanation_hi": "सत्य का अचूक भाला ('सच जो करनीजो') मोह-भ्रम के आवरण को तुरंत चीर देता है और साधक को समीपस्थ परम आत्मा का प्रत्यक्ष दर्शन कराता है।",
        "explanation_en": "Ruthless Maya respects no plea for mercy; only the bold spear of Truth pierces her spell and reveals the nearness of the Self.",
    },
    {
        "uid": "saami_maya_be_045",
        "sloka_num": 81,
        "orig_sloka_num": 45,
        "sub_section": "Maya (Be)",
        "book_page": 27,
        "pdf_page": 42,
        "variants_note": "gl. अपरति = त्यागी; हसती = अस्तित्व; नीसती = न होना/अभाव",
        "lines_dev": [
            "माया कसी मति, मोॻो कियो माड़हुनि खे,",
            "पवनि भव भरम जा, सामी जाणे सभ,",
            "को सुजाॻो सूरमो, उलटी थियो अपरति,",
            "तकियो कियाईं तत, जिते हसती न नीसती का।",
        ],
        "lines_roman": [
            "māyā kasī mati, moɠo kiyo māṛahuni khe,",
            "pavani bhava bharama jā, sāmī jāṇe sabha,",
            "ko sujāɠo sūramo, ulaṭī thiyo aparati,",
            "takiyo kiyāīṁ tata, jite hasatī na nīsatī kā.",
        ],
        "hi": [
            "माया ने बुद्धि हरकर लोगों को मूढ़ बना दिया,",
            "सामी कहते हैं, सब जानते हुए भी लोग भव-भ्रम में गिरते हैं,",
            "कोई जागा हुआ शूरवीर ही उलटकर पूर्ण विरक्त हुआ,",
            "और उसने उस तत्त्व पर ध्यान टिकाया जहाँ न 'होना' है और न 'न होना'।",
        ],
        "en": [
            "Pulling away their wit, Maya dulled the minds of folk,",
            "Even knowing well, says Saami, all fall in worldly illusion,",
            "Only some awakened hero turned around completely detached,",
            "Fixing his gaze on that Essence where neither being nor non-being sits.",
        ],
        "poetic_hi": (
            "बुद्धि हरकर माया ने लोगों को मूढ़ बनाया,\n"
            "सब जानते हुए भी दुनिया भव-भ्रम में आया;\n"
            "कोई जागा सूरमा उलटकर विरक्त हो गया—\n"
            "जहाँ न हस्ती न नीस्ती, उसी तत्त्व में मन लगाया।"
        ),
        "poetic_en": (
            "Drawing away their wits, Maya left folk dazed and numb;\n"
            "Though knowing better, into doubt they let their footsteps come.\n"
            "One waking hero turned around completely free of tie—\n"
            "Fixed on that Truth where neither 'is' nor 'is-not' can apply."
        ),
        "explanation_hi": "'जिते हसती न नीसती का' वेदांत और निर्गुण संत काव्य का सर्वोच्च सूत्र है—परम तत्त्व अस्तित्व ('हसती') और अभाव ('नीसती') के मानसिक द्वंद्व से भी परे है।",
        "explanation_en": "'Neither being nor non-being' echoes the deepest Upanishadic negation: ultimate Truth sits above every conceptual frame of existence and absence.",
    },
    {
        "uid": "saami_maya_be_046",
        "sloka_num": 82,
        "orig_sloka_num": 46,
        "sub_section": "Maya (Be)",
        "book_page": 28,
        "pdf_page": 43,
        "variants_note": "gl. सिवा शकति = ईश्वर और माया/शक्ति; iconic Advaita balance",
        "lines_dev": [
            "माया मोही मति, मोॻो कियो माड़हुनि खे,",
            "भुली पवनि पाणही, खटे साणु खमत,",
            "सामी रहे सम सदा, को आशिक़ु इसथित,",
            "जाॻी शिवा शकति, ॾिठो पाण जहान में।",
        ],
        "lines_roman": [
            "māyā mohī mati, moɠo kiyo māṛahuni khe,",
            "bhulī pavani pāṇahī, khaṭe sāṇu khamata,",
            "sāmī rahe sama sadā, ko āśiqu isathita,",
            "jāɠī śivā śakati, ɗiṭho pāṇa jahāna meṁ.",
        ],
        "hi": [
            "माया ने बुद्धि मोहकर लोगों को अचेत बना दिया,",
            "वे अपने को भुलाकर व्यर्थ के कामों में उलझे गिरते हैं,",
            "सामी कहते हैं, कोई स्थिर प्रेमी ही सदा समभाव में रहता है,",
            "जिसने जागकर शिव और शक्ति (ईश्वर और माया) को अपने ही रूप में पूरे जगत में देखा।",
        ],
        "en": [
            "Bewitching minds, Maya turned people dull and dazed,",
            "Forgetting themselves, they slip while chasing futile toil,",
            "Only some steady lover stays forever poised, says Saami—",
            "Waking to see Shiva and Shakti as his own Self throughout the world.",
        ],
        "poetic_hi": (
            "मति मोहकर माया ने लोगों को अचेत किया,\n"
            "खुद को भूल व्यर्थ की कमाई में मन लगा दिया;\n"
            "कोई अडिग आशिक़ सदा समभाव में रहा सामी—\n"
            "जागकर शिव-शक्ति को जग में निज रूप जान लिया।"
        ),
        "poetic_en": (
            "Enchanting intellects, Maya numbs folk far and wide,\n"
            "Forgetting self to chase dry gains and toss upon the tide.\n"
            "One steady lover stays unmoved in equal poise and grace—\n"
            "Waking to see Shiva and Shakti shine in every face."
        ),
        "explanation_hi": "पूर्ण अद्वैत में शिव (चैतन्य) और शक्ति (माया) दो विरोधी शत्रु नहीं रह जाते—जाग्रत प्रेमी दोनों को अपने ही स्वरूप की लीला के रूप में देखता है।",
        "explanation_en": "At the crest of non-dual realization, Shiva (pure consciousness) and Shakti (manifesting power) stop colliding—both appear as one's own radiant Self.",
    },
    {
        "uid": "saami_maya_be_047",
        "sloka_num": 83,
        "orig_sloka_num": 47,
        "sub_section": "Maya (Be)",
        "book_page": 28,
        "pdf_page": 43,
        "variants_note": "gl. आरजा = उम्र/आयु",
        "lines_dev": [
            "माया मति मारे, लोभाई लोकनि जी,",
            "कठियून वतनि ख़ुश थी, ख़ुआरीअ जी कारी,",
            "सदा कनि समुझ री, जतन अऊं जारी,",
            "सामी चए सादी, विया विञाई आरजा।",
        ],
        "lines_roman": [
            "māyā mati māre, lobhāī lokani jī,",
            "kaṭhiyūna vatani khuśa thī, khuārīa jī kārī,",
            "sadā kani samujha rī, jatana aūṁ jārī,",
            "sāmī cae sādī, viyā viñāī ārajā.",
        ],
        "hi": [
            "माया लोभ देकर लोगों की बुद्धि मार देती है,",
            "वे दुर्गति के काले काम करते हुए भी ख़ुश होते फिरते हैं,",
            "बिना समझ के वे निरंतर व्यर्थ यत्न और चतुराई करते हैं,",
            "सामी कहते हैं, सीधे-सरल अर्थ में वे अपनी सारी उम्र गँवा कर चले गए।",
        ],
        "en": [
            "Maya destroys people's wits by dangling greed before them,",
            "Doing dark deeds of ruin, they still strut about delighted,",
            "Devoid of insight, they keep spinning endless schemes and toil—",
            "And plainly put, says Saami, they depart having wasted their lifespan.",
        ],
        "poetic_hi": (
            "लोभ दिखाकर माया लोगों की बुद्धि हर लेती है,\n"
            "बर्बादी के काम करते भी वे ख़ुशी मना लेते हैं;\n"
            "बिन समझे रोज़ व्यर्थ यत्न और उपाय करते रहे—\n"
            "सीधी बात कहें सामी—उम्र यों ही गँवा देते हैं।"
        ),
        "poetic_en": (
            "Dangling greed, Maya strikes down ordinary wit,\n"
            "So folk celebrate dark chores that lead into the pit.\n"
            "Senseless, they toil and plot away through every fleeting breath—\n"
            "And waste the gift of life, says Saami, straight into death."
        ),
        "explanation_hi": "कितने ही लोग अपनी ही बर्बादी के कामों में गर्व और प्रसन्नता खोजते रहते हैं। सामी बिना घुमाव के सीधी चेतावनी देते हैं कि विवेकहीन श्रम जीवन-आयु की शुद्ध हानि है।",
        "explanation_en": "Nothing blinds more quietly than enjoying the very pursuits that diminish us. Plainly put, Saami warns that senseless busyness squanders one's whole lifespan.",
    },
    {
        "uid": "saami_maya_be_048",
        "sloka_num": 84,
        "orig_sloka_num": 48,
        "sub_section": "Maya (Be)",
        "book_page": 28,
        "pdf_page": 43,
        "variants_note": "gl. वल = छल/पेच; turns attention from outward Maya back to smiling self-recognition",
        "lines_dev": [
            "माया मति कसी, सभ जी वरती वल सां,",
            "सामी अतीअ आतमा, ॾेहों ॾूरि ॾसी,",
            "कुठो कासाइनि खे, कंहिं दरदवंद ॾसी,",
            "हरदम ॾिसी हसे, पाणु वराई पाण खे।",
        ],
        "lines_roman": [
            "māyā mati kasī, sabha jī varatī vala sāṁ,",
            "sāmī atīa ātamā, ɗehoṁ ɗūri ɗasī,",
            "kuṭho kāsāini khe, kaṁhiṁ daradavaṁda ɗasī,",
            "haradama ɗisī hase, pāṇu varāī pāṇa khe.",
        ],
        "hi": [
            "माया ने छल-पेचों से सबकी बुद्धि हरकर अपना प्रभाव जमा लिया,",
            "सामी कहते हैं, कोई दर्दवंद साधक परम आत्मा को देह से दूर/परे देख लेता है,",
            "और इस हत्यारे (माया-पाश) को पहचानकर वह उसे समाप्त कर देता है,",
            "फिर स्वयं को स्वयं की ओर लौटाकर वह हर क्षण सत्य को देखकर मुस्कराता है।",
        ],
        "en": [
            "Pulling away every mind with cunning twists, Maya prevailed,",
            "Yet some yearning seeker sees the supreme Self beyond the body, says Saami,",
            "Spotting this ruthless butcher, he strikes her down at once,",
            "And turning himself back to himself, smiles every breath at Truth.",
        ],
        "poetic_hi": (
            "छल-पेचों से माया ने सबकी बुद्धि हर ली,\n"
            "पर किसी दर्दवंद ने आत्मा देह से परे देख ली;\n"
            "हत्यारी माया को पहचानकर उसने मार गिराया—\n"
            "सामी! निज को निज में मोड़ हरदम देख हँस ली।"
        ),
        "poetic_en": (
            "With winding craft Maya drew down every mind in sight,\n"
            "Yet one yearning heart perceived the Self past flesh and night.\n"
            "Exposing that fierce butcher, he laid her neatly down—\n"
            "And returning self to self, smiles through every hour's round."
        ),
        "explanation_hi": "'पाणु वराई पाण खे' आत्म-साक्षात्कार का परम आनंद है—जब साधक देह-भ्रम छोड़कर स्वयं में लौट आता है, तो संसार का भय एक सहज मुस्कान में बदल जाता है।",
        "explanation_en": "'Turning oneself back to oneself' resolves the cosmic drama into laughter: seeing the Self clearly beyond the body transforms terror into smiling ease.",
    },
]
