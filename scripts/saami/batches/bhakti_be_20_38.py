#!/usr/bin/env python3
"""Batch 5.8c: Bhakti (Be) #20-38 (san_0570.pdf pp.526-532, book pp.17-23, Part 2).

Note: print #39 (p.532) is a near-identical doublet of #38 (swapping 'सामी'/'रीझी'
in L1-L2), logged in #38's variants_note rather than duplicated.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "bhakti"
CHAPTER_UID = "saami_ang_03_bhakti"

SLOKAS: list[dict] = [
    {
        "uid": "saami_bhakti_be_020",
        "sloka_num": 50,
        "orig_sloka_num": 20,
        "sub_section": "Bhakti (Be)",
        "book_page": 17,
        "pdf_page": 526,
        "variants_note": "Part 2 Bhakti (Be) #20; Gorakh, Narada, Dattatreya witness",
        "lines_dev": [
            "भाॻोती भगत, पासी थीनि न बीअ खों,",
            "सहजे जन जी सतगुरूअ, कटी सभ कलिपत,",
            "सदा रहनि सामी चए, जाग्रत में सुखपति,",
            "गोरख नारद दत्त, साख ॾेनि सुख देव जी।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, pāsī thīni na bīa khoṁ,",
            "sahaje jana jī satagurūa, kaṭī sabha kalipata,",
            "sadā rahani sāmī cae, jāgrata meṁ sukhapati,",
            "gorakha nārada datta, sākha ɗeni sukha deva jī.",
        ],
        "hi": [
            "भाग्यशाली भक्त कभी किसी दूसरे रास्ते की ओर नहीं जाते,",
            "सतगुरु ने सहज ही जिनकी सभी कल्पनाएँ काट दी हैं।",
            "सामी कहते हैं, वे जागते हुए भी सदा सुख के स्वामी बनकर रहते हैं—",
            "गोरखनाथ, नारद और दत्तात्रेय स्वयं सुखदेव के इस पद की साक्षी देते हैं।",
        ],
        "en": [
            "Blessed devotees never turn aside toward a second path,",
            "Whose every fantasy the true Guru effortlessly sliced away.",
            "Even wide awake they stay sovereigns of peace, says Saami—",
            "Gorakh, Narada, and Dattatreya all bear witness alongside Shukadeva.",
        ],
        "poetic_hi": (
            "धन्य भगत दूजी डगर कतई न मोड़ें पाँव,\n"
            "सतगुरु ने सहज काट दिए सब कल्पना के घाव;\n"
            "जागृत में सुखपति रहें, सामी अटल प्रमाण—\n"
            "गोरख, नारद, दत्त संग सुखदेव दें साखी-ज्ञान।"
        ),
        "poetic_en": (
            "The blessed keep their footsteps off each secondary trail,\n"
            "The Guru trimmed illusion cleanly down without a veil.\n"
            "Awake right here as kings of calm, says Saami, clear and grand—\n"
            "Gorakh, Narada, Dattatreya, and Shukadeva witness stand."
        ),
        "explanation_hi": "नाथ (गोरख), भक्ति (नारद), अवधूत (दत्तात्रेय) और वेदांत (शुकदेव)—चारों धाराएँ एक ही सहज सुख की साक्षी हैं।",
        "explanation_en": "Nath yoga, Narada bhakti, Avadhut freedom, and Vedanta all sign the same witness statement.",
    },
    {
        "uid": "saami_bhakti_be_021",
        "sloka_num": 51,
        "orig_sloka_num": 21,
        "sub_section": "Bhakti (Be)",
        "book_page": 17,
        "pdf_page": 526,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "सांईंअ जो पियारो, सांईंअ सां मिली रहे,",
            "सही कियाईं सुख जो, चेतन चौबारो,",
            "परची पसारे, सभु कढियाईं जीअ मां।",
        ],
        "lines_roman": [
            "sāṁīṁa jo piyāro, sāṁīṁa sāṁ milī rahe,",
            "sahī kiyāīṁ sukha jo, cetana caubāro,",
            "paracī pasāre, sabhu kaḍhiyāīṁ jīa māṁ.",
        ],
        "hi": [
            "स्वामी का प्यारा भक्त सदा अपने स्वामी से मिलकर रहता है;",
            "उसने अपने भीतर सुख और चेतना के ऊँचे चौबारे को पहचान लिया है,",
            "और प्रभु से रीझकर अपने जी का सारा बोझ-विकार बाहर निकाल दिया है।",
        ],
        "en": [
            "The Master's darling stays forever united with the Master;",
            "They recognized the sunlit upper room of conscious joy within,",
            "And spreading glad trust wide, cleared every knot out of the heart.",
        ],
        "poetic_hi": (
            "साँईं का प्यारा सदा साँईं के संग ही रहे,\n"
            "चेतन के चौबारे वाला सुख उसने पहचाना है;\n"
            "रीझ के फैलाई ख़ुशी, सामी मन का मैल हटा—\n"
            "भीतर का सारा बोझ अब एक पल में ठिकाना है।"
        ),
        "poetic_en": (
            "The Master's favorite never strays outside the Master's view,\n"
            "They found the upper terrace built of bliss, awake and true.\n"
            "Glad ease unfurled across the mind, every knot swept clear—\n"
            "Nothing heavy lingers once the sunny loft is near."
        ),
        "explanation_hi": "'चेतन चौबारो'—सामान्य भूतल की चिंताओं से ऊपर उठकर चेतना के हवादार अटारी-कक्ष में बसना।",
        "explanation_en": "Climbing past ground-floor anxiety into the breezy rooftop room of awareness.",
    },
    {
        "uid": "saami_bhakti_be_022",
        "sloka_num": 52,
        "orig_sloka_num": 22,
        "sub_section": "Bhakti (Be)",
        "book_page": 18,
        "pdf_page": 527,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "कठी भगति भलनि, ममत विञाई मन जी,",
            "अनीं सुखु अंदर जो, कंहिंखे कीन सलनि,",
            "बिना चाह चलनि, जग में जॻ जेहड़ा थी।",
        ],
        "lines_roman": [
            "kaṭhī bhagati bhalani, mamata viñāī mana jī,",
            "anīṁ sukhu aṁdara jo, kaṁhiṁkhe kīna salani,",
            "binā cāha calani, jaga meṁ jaɠa jehaṛā thī.",
        ],
        "hi": [
            "भले साधकों ने भक्ति की कठिन साधना करके मन की ममता गँवा दी;",
            "अपने भीतर के अपार सुख की वे किसी से डींग या चर्चा नहीं करते।",
            "संसार में वे बिना किसी चाह के सामान्य लोगों जैसे ही सहज होकर चलते हैं।",
        ],
        "en": [
            "Good souls practiced quiet devotion and shed possessiveness from the mind;",
            "They never brag about or broadcast the inner joy they hold.",
            "Free of craving, they walk through the world just like ordinary folk.",
        ],
        "poetic_hi": (
            "सच्ची भक्ति साध भले, ममता मन की गँवाई,\n"
            "भीतर के अनोखे सुख की किसे खबर न सुनाई;\n"
            "बिना चाह जग में चलें आम लोगों के समान—\n"
            "दिखावा नहीं, शांत चाल में छिपा सच्चा ज्ञान।"
        ),
        "poetic_en": (
            "Good seekers worked devotion deep until all clinging fled,\n"
            "Yet never dropped a boast about the joy inside their head.\n"
            "Without a wish they walk the street in ordinary grace—\n"
            "No halo worn for show, just ease across an honest face."
        ),
        "explanation_hi": "सच्ची उपलब्धि शोर नहीं मचाती—आध्यात्मिक प्रौढ़ता की सबसे सुंदर कसौटी सहज साधारणता है।",
        "explanation_en": "Real attainment hates publicity; quiet ordinariness is its surest signature.",
    },
    {
        "uid": "saami_bhakti_be_023",
        "sloka_num": 53,
        "orig_sloka_num": 23,
        "sub_section": "Bhakti (Be)",
        "book_page": 18,
        "pdf_page": 527,
        "variants_note": "Part 2 Bhakti (Be) #23",
        "lines_dev": [
            "भगतु भाॻोती, करोड़न में को हिकड़ो,",
            "जंहिंखे ॾिनी सतगुरूअ, गहिरी गिआन गती,",
            "सुखी थियो सामी चए, पाए पुराण पती,",
            "जीअं लोई रंग रती, तीअं रतो रहे रंग में।",
        ],
        "lines_roman": [
            "bhagatu bhāɠotī, karoṛana meṁ ko hikaṛo,",
            "jaṁhiṁkhe ɗinī satagurūa, gahirī giāna gatī,",
            "sukhī thiyo sāmī cae, pāe purāṇa patī,",
            "jīaṁ loī raṁga ratī, tīaṁ rato rahe raṁga meṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही ऐसा भाग्यशाली भक्त होता है,",
            "जिसे सतगुरु ने ज्ञान की गहरी गति प्रदान की हो।",
            "सामी कहते हैं, वह सनातन प्रभु को पाकर परम सुखी हो गया—",
            "और रंग में रँगी ऊनी लोई की तरह सदा उसी प्रेम-रंग में डूबा रहता है।",
        ],
        "en": [
            "Scarcely one blessed devotee appears among ten million,",
            "Granted deep movement in wisdom by the true Guru.",
            "Finding the ancient Lord, says Saami, that heart grew wholly glad—",
            "Soaked in joy just as a wool shawl drinks its lasting dye.",
        ],
        "poetic_hi": (
            "करोड़ों में इक भाॻोती भगत ऐसा कोई होय,\n"
            "जिसको दीनी सतगुरु ने ज्ञान की गहरी सोय;\n"
            "पुरातन पती पा सुखी हुआ सामी सब संग—\n"
            "रँगी लोई ज्यों सदा रचा उसी गहरे रंग।"
        ),
        "poetic_en": (
            "One blessed lover stands alone among a million more,\n"
            "Shown wisdom's deep velocity straight through the Guru's door.\n"
            "Meeting the timeless Lord brought peace, says Saami, pure and strong—\n"
            "Like wool steeped fast in crimson dye that lasts its whole life long."
        ),
        "explanation_hi": "लाखों में एक विरला भक्त ही गहराई से उतरकर सनातन रंग को स्थायी बना पाता है।",
        "explanation_en": "Depth is rare: once wisdom dyes the fibers, the color outlasts weather and time.",
    },
    {
        "uid": "saami_bhakti_be_024",
        "sloka_num": 54,
        "orig_sloka_num": 24,
        "sub_section": "Bhakti (Be)",
        "book_page": 18,
        "pdf_page": 527,
        "variants_note": "Part 2 Bhakti (Be) #24",
        "lines_dev": [
            "भगतु भाॻोती, करोड़न में को हिकड़ो,",
            "ॾिठो जंहिं अखिन सां, परलकु पुराण पती,",
            "जाची कीन जहान जा, सामी साध सती,",
            "जीअं लोई रंग रती, तीअं रतो रहे रंग में।",
        ],
        "lines_roman": [
            "bhagatu bhāɠotī, karoṛana meṁ ko hikaṛo,",
            "ɗiṭho jaṁhiṁ akhina sāṁ, paralaku purāṇa patī,",
            "jācī kīna jahāna jā, sāmī sādha satī,",
            "jīaṁ loī raṁga ratī, tīaṁ rato rahe raṁga meṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक भाग्यशाली भक्त होता है,",
            "जिसने अपनी आँखों से उस अलक्ष्य सनातन स्वामी के दर्शन कर लिए।",
            "सामी कहते हैं, वह सत्यनिष्ठ साधु फिर जगत से कुछ भी नहीं माँगता—",
            "और रँगी लोई की भाँति सदा प्रेम-रंग में रँगा रहता है।",
        ],
        "en": [
            "Only one blessed devotee stands out among ten million,",
            "Who beheld with open eyes the unseen, timeless Lord.",
            "That truthful saint begs nothing more from the world, says Saami—",
            "Steeped forever in bliss like a wool shawl dyed deep.",
        ],
        "poetic_hi": (
            "करोड़ों में इक धन्य भगत, जो अपनी आँखों देख ले,\n"
            "उस अलख पुरातन साँईं को मन के भीतर टेक ले;\n"
            "जगत से फिर कुछ भी न माँगे सामी साध सती—\n"
            "रँगी लोई ज्यों रता रहे उसी इक रंग की मती।"
        ),
        "poetic_en": (
            "One blessed lover shines amid ten million passersby,\n"
            "Who saw the unseen Ancient One right with an open eye.\n"
            "No beggar's hand stays held toward crowds, says Saami, proud and free—\n"
            "Dyed deep like crimson woolen cloth in lasting ecstasy."
        ),
        "explanation_hi": "'जाची कीन जहान जा'—प्रत्यक्ष अनुभव के बाद जगत के सामने हाथ फैलाने की सारी लालसा मिट जाती है।",
        "explanation_en": "Once your own eyes see the Source, you stop begging the marketplace for scraps.",
    },
    {
        "uid": "saami_bhakti_be_025",
        "sloka_num": 55,
        "orig_sloka_num": 25,
        "sub_section": "Bhakti (Be)",
        "book_page": 19,
        "pdf_page": 528,
        "variants_note": "Part 2 Bhakti (Be) #25",
        "lines_dev": [
            "भगतु भाॻोती, करोड़न में को हिकड़ो,",
            "साधी जंहिं सुध कढी, सामी सुरति सती,",
            "ॾिनाईं अमीद थी, परलकु पुराण पती,",
            "जीअं लोई रंग रती, तीअं रतो रहे रंग में।",
        ],
        "lines_roman": [
            "bhagatu bhāɠotī, karoṛana meṁ ko hikaṛo,",
            "sādhī jaṁhiṁ sudha kaḍhī, sāmī surati satī,",
            "ɗināīṁ amīda thī, paralaku purāṇa patī,",
            "jīaṁ loī raṁga ratī, tīaṁ rato rahe raṁga meṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक भाग्यशाली भक्त होता है,",
            "जिसने, सामी कहते हैं, अपनी सुरति को साधकर सत्य में एकाग्र कर लिया।",
            "निराश संसार में भी वही सनातन-अलक्ष्य स्वामी उसके लिए आशा का प्रकाश बने,",
            "और वह रँगी हुई लोई की तरह सदा उसी के रंग में रँगा रहता है।",
        ],
        "en": [
            "One blessed devotee appears among ten million,",
            "Who tuned attention upward and drew back worldly memory, says Saami.",
            "The unseen Ancient Lord appeared as living hope within—",
            "Steeped steadily like wool dyed crimson through every fiber.",
        ],
        "poetic_hi": (
            "करोड़ों में इक धन्य भगत, जो सुरति अपनी साध ले,\n"
            "बाहर की सब सुध मिटा, भीतर सच आराध ले;\n"
            "सामी अलख पुरातन पती ही बनें सच्ची आस—\n"
            "लोई ज्यों रचा रंग में रहे सदा उन्हीं के पास।"
        ),
        "poetic_en": (
            "One rare devotee rises from ten million wandering feet,\n"
            "Who gathered scattered focus back to silence, pure and sweet.\n"
            "The timeless Unseen dawned as hope right in the inward breast—\n"
            "Dyed fast like scarlet wool that holds its hue through every test."
        ),
        "explanation_hi": "'सुध कढी'—बाहर की बिखरी स्मृतियाँ समेटकर सुरति को सत्य में स्थिर करना ही आशा का द्वार खोलता है।",
        "explanation_en": "Gathering stray attention inward invites hope that external luck could never promise.",
    },
    {
        "uid": "saami_bhakti_be_026",
        "sloka_num": 56,
        "orig_sloka_num": 26,
        "sub_section": "Bhakti (Be)",
        "book_page": 19,
        "pdf_page": 528,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "भगतु भाॻोती, करोड़न में को हिकड़ो,",
            "जंहिं परची ॾिठो प्रेम सां, सामी पुराण पती,",
            "जीअं लोई रंग रती, तीअं रतो रहे रंग में।",
        ],
        "lines_roman": [
            "bhagatu bhāɠotī, karoṛana meṁ ko hikaṛo,",
            "jaṁhiṁ paracī ɗiṭho prema sāṁ, sāmī purāṇa patī,",
            "jīaṁ loī raṁga ratī, tīaṁ rato rahe raṁga meṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही धन्य भक्त होता है,",
            "जिसने, सामी कहते हैं, रीझकर प्रेम से उस सनातन स्वामी को देखा,",
            "और ऊनी लोई में पक्के रंग की तरह वह सदा उसी प्रेम-रंग में रँगा रहता है।",
        ],
        "en": [
            "Only one blessed devotee is found among ten million,",
            "Who gazed with joyful love upon the ancient Lord, says Saami—",
            "Remaining saturated in bliss like a wool shawl dyed fast.",
        ],
        "poetic_hi": (
            "करोड़ों में इक धन्य भगत, जो रीझ देखे प्रेम से,\n"
            "सामी उस पुरातन पती को पहचाने अचल नेम से;\n"
            "लोई ज्यों पक्का रंग पकड़े, कभी न उतरत जो—\n"
            "वैसे सदा ही मगन रहे, छूटे न दूजा मोह।"
        ),
        "poetic_en": (
            "Scarcely one blessed soul stands out across ten million faces,\n"
            "Who looked in glad affection where the ancient Lord embraces.\n"
            "Like scarlet boiled through woolen thread so washing leaves no fade—\n"
            "They dwell inside that glowing hue unhurried and unafraid."
        ),
        "explanation_hi": "छोटा सा तीन पंक्तियों का सार: प्रेम की प्रसन्न दृष्टि से देखा गया सत्य फिर कभी फीका नहीं पड़ता।",
        "explanation_en": "Three tight lines: once affection catches sight of the Timeless, the dye never washes out.",
    },
    {
        "uid": "saami_bhakti_be_027",
        "sloka_num": 57,
        "orig_sloka_num": 27,
        "sub_section": "Bhakti (Be)",
        "book_page": 19,
        "pdf_page": 528,
        "variants_note": "Part 2 Bhakti (Be) #27",
        "lines_dev": [
            "भाॻोती भगतु, करोड़न में को हिकड़ो,",
            "मिटियो जंहिंजे मन मां, सामी ममता मतु,",
            "अंदर बाहर नभ जां, ॾिसी साखी सतु,",
            "वारी वीनो कतु, जीअंदे पांहिंजो जम सां।",
        ],
        "lines_roman": [
            "bhāɠotī bhagatu, karoṛana meṁ ko hikaṛo,",
            "miṭiyo jaṁhiṁje mana māṁ, sāmī mamatā matu,",
            "aṁdara bāhara nabha jāṁ, ɗisī sākhī satu,",
            "vārī vīno katu, jīaṁde pāṁhiṁjo jama sāṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक भाग्यशाली भक्त होता है,",
            "जिसके मन से, सामी कहते हैं, ममता और मद मिट गए।",
            "वह आकाश के समान अंदर-बाहर सत्य-साक्षी को ही देखता है,",
            "और जीते-जी ही मृत्यु-यम से अपना नाता-हिसाब काट फेंकता है।",
        ],
        "en": [
            "Scarcely one blessed devotee is found among ten million,",
            "Whose mind erased possessiveness and intoxication of ego, says Saami.",
            "Seeing the true Witness inside and out like boundless sky,",
            "They cut off all debt to Death while still alive.",
        ],
        "poetic_hi": (
            "करोड़ों में इक धन्य भगत, ममता-मद मेट दे,\n"
            "अंदर-बाहर आकाश ज्यों साखी-सच समेट ले;\n"
            "सामी जीते-जी उसने काट दिया यम का पाश—\n"
            "बँधता न काया-जाल में, बसता सदा प्रकाश।"
        ),
        "poetic_en": (
            "One blessed lover out of millions washes pride away,\n"
            "And sees one Witness filling sky inside and out all day.\n"
            "While still alive they severed every tether tied to Death—\n"
            "Walking free of Yama's book at every easy breath."
        ),
        "explanation_hi": "'जीअंदे पांहिंजो जम सां वारी वीनो कतु'—अहं की मृत्यु होते ही शारीरिक मृत्यु का भय स्वयं समाप्त हो जाता है।",
        "explanation_en": "Settle accounts with ego while breathing, and Death loses every claim on your peace.",
    },
    {
        "uid": "saami_bhakti_be_028",
        "sloka_num": 58,
        "orig_sloka_num": 28,
        "sub_section": "Bhakti (Be)",
        "book_page": 20,
        "pdf_page": 529,
        "variants_note": "Part 2 Bhakti (Be) #28; Gorakh, Narada, Dattatreya",
        "lines_dev": [
            "भाॻोती भगतु, करोड़न में को हिकड़ो,",
            "जागी जंहिं जगत जो, वारियो कालो कतु,",
            "सामी मिलियो सरूप सां, मेटी सभ ममत,",
            "गोरख नारद दत्त, साख ॾेनि सभ सुख जी।",
        ],
        "lines_roman": [
            "bhāɠotī bhagatu, karoṛana meṁ ko hikaṛo,",
            "jāgī jaṁhiṁ jagata jo, vāriyo kālo katu,",
            "sāmī miliyo sarūpa sāṁ, meṭī sabha mamata,",
            "gorakha nārada datta, sākha ɗeni sabha sukha jī.",
        ],
        "hi": [
            "करोड़ों में कोई एक भाग्यशाली भक्त होता है,",
            "जिसने जागकर संसार के काले बंधन-लेखे को उलट-काट दिया।",
            "सामी कहते हैं, समस्त ममता मिटाकर वह निज-स्वरूप से मिल गया—",
            "इस परम सुख की साक्षी स्वयं गोरख, नारद और दत्तात्रेय देते हैं।",
        ],
        "en": [
            "One blessed devotee rises among ten million,",
            "Who woke and struck off the dark worldly ledger line.",
            "Erasing all clinging, says Saami, they united with true Form—",
            "Gorakh, Narada, and Dattatreya vouch for this complete joy.",
        ],
        "poetic_hi": (
            "करोड़ों में इक धन्य भगत, जाग के काला लेख काटा,\n"
            "सामी सब ममता मिटा, निज-रूप से किया नाता;\n"
            "इस अटल महासुख की साखी कौन बतावे आज—\n"
            "गोरख, नारद, दत्त खड़े बन संतन सिरताज।"
        ),
        "poetic_en": (
            "One rare devotee woke in time and wiped the black ink clean,\n"
            "Released all clinging, met the Form, and grew serene.\n"
            "If you ask who certifies this bliss beyond all lack—\n"
            "Gorakh, Narada, Dattatreya echo right back."
        ),
        "explanation_hi": "फिर से वही त्रिमुनि-साक्षी (गोरख, नारद, दत्त): सच्ची जागृति हर परंपरा में एक ही सुख पर पहुँचती है।",
        "explanation_en": "Again Gorakh, Narada, and Dattatreya confirm: awakening lands on one shared bliss.",
    },
    {
        "uid": "saami_bhakti_be_029",
        "sloka_num": 59,
        "orig_sloka_num": 29,
        "sub_section": "Bhakti (Be)",
        "book_page": 20,
        "pdf_page": 529,
        "variants_note": "Part 2 Bhakti (Be) #29",
        "lines_dev": [
            "भाॻोती भगत, कई जंहिं गुर गिआन सां,",
            "मिटियो तंहिंजे मन मां, सहजे ममत मति,",
            "वरती वेद विचार सां, रंगीली रहति,",
            "जाग्रत में सुखपति, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, kaī jaṁhiṁ gura giāna sāṁ,",
            "miṭiyo taṁhiṁje mana māṁ, sahaje mamata mati,",
            "varatī veda vicāra sāṁ, raṁgīlī rahati,",
            "jāgrata meṁ sukhapati, sadā rahe sāmī cae.",
        ],
        "hi": [
            "जिन भाग्यशाली भक्तों ने गुरु-ज्ञान के साथ भक्ति की,",
            "उनके मन से 'मेरे-तेरे' की ममता-मति सहज ही मिट गई।",
            "वेद-विचार के संग वे बड़े ही उल्लासमय ढंग से जीवन बिताते हैं,",
            "और सामी कहते हैं, जागृत अवस्था में भी सदा सुख के राजा बने रहते हैं।",
        ],
        "en": [
            "Blessed devotees who walked devotion beside Guru's wisdom,",
            "Watched possessive thinking fade smoothly from the mind.",
            "Living cheerfully alongside Vedic inquiry—",
            "They rule waking life as sovereigns of peace, says Saami.",
        ],
        "poetic_hi": (
            "धन्य भगत जिन गुरु-ज्ञान संग भक्ति अपनाई,\n"
            "सहज ही उनके मन से गई ममता की चतुराई;\n"
            "वेद-विचार संग मस्त रहे, रंगीली हो गई चाल—\n"
            "सामी जागते सुखपति हैं, छुए न काल-जंजाल।"
        ),
        "poetic_en": (
            "The blessed wed devotion tight to Guru's steady sight,\n"
            "And watch possessive schemes evaporate before the light.\n"
            "With bright inquiry day by day, a vivid life unfolds—\n"
            "Awake as kings of quiet joy, says Saami, free of holds."
        ),
        "explanation_hi": "'रंगीली रहति'—सामी की भक्ति नीरस वैराग्य नहीं, बल्कि ज्ञान के साथ उल्लासपूर्ण जीवन-शैली है।",
        "explanation_en": "Not grim asceticism—'rangili rahati' describes a vibrant, joyful lifestyle lit by insight.",
    },
    {
        "uid": "saami_bhakti_be_030",
        "sloka_num": 60,
        "orig_sloka_num": 30,
        "sub_section": "Bhakti (Be)",
        "book_page": 20,
        "pdf_page": 529,
        "variants_note": "Part 2 Bhakti (Be) #30",
        "lines_dev": [
            "भाॻोती भगत, विरलो को गुरमुखु करे,",
            "कढी जंहिं अंदर मां, सामी ममता मति,",
            "चींतीअ अऊं कुंजर में, साखी ॾिसी सति,",
            "रातियूं ॾीहां रति, रहे पुरख अगम सां।",
        ],
        "lines_roman": [
            "bhāɠotī bhagata, viralo ko guramukhu kare,",
            "kaḍhī jaṁhiṁ aṁdara māṁ, sāmī mamatā mati,",
            "cīṁtīa aūṁ kuṁjara meṁ, sākhī ɗisī sati,",
            "rātiyūṁ ɗīhāṁ rati, rahe purakha agama sāṁ.",
        ],
        "hi": [
            "ऐसी धन्य भक्ति कोई विरला गुरुमुख ही कर पाता है,",
            "जिसने भीतर से, सामी कहते हैं, ममता की बुद्धि निकाल दी हो।",
            "चींटी और हाथी—सबमें एक ही सत्य-साक्षी को देखकर,",
            "वह रात-दिन उस अगम्य परम पुरुष के प्रेम में रमा रहता है।",
        ],
        "en": [
            "Only a rare Guru-guided seeker performs such blessed devotion,",
            "Pulling possessive thinking out from deep inside, says Saami.",
            "Seeing the true Witness equally inside ant and elephant,",
            "Night and day they stay absorbed in the Unfathomable One.",
        ],
        "poetic_hi": (
            "धन्य भक्ति कोई विरला ही गुरुमुख करे महान,\n"
            "जिसने अंदर से मिटा दिया ममता-अभिमान;\n"
            "चींटी औ हाथी में देखे एक ही साखी साँच—\n"
            "रात-दिन अगम पुरुष संग रता रहे बिन आँच।"
        ),
        "poetic_en": (
            "Only a rare Guru-turned soul achieves such glowing grace,\n"
            "Extracting clinging from the root inside the secret place.\n"
            "One Witness seen in ant and beast keeps vision whole and true—\n"
            "Day and night steeped deep in the Unfathomable view."
        ),
        "explanation_hi": "ममता बाहर और चींटी-हाथी में समता भीतर—यही गुरुमुख की रात-दिन चलने वाली अखंड भक्ति है।",
        "explanation_en": "Empty out 'mine,' honor ant and elephant alike, and day-and-night union follows naturally.",
    },
    {
        "uid": "saami_bhakti_be_031",
        "sloka_num": 61,
        "orig_sloka_num": 31,
        "sub_section": "Bhakti (Be)",
        "book_page": 21,
        "pdf_page": 530,
        "variants_note": "fn.1 अजरु पदु जरे = अटक वंस मंजिल में दाखिल थी, आतम पद हासिल करे",
        "lines_dev": [
            "करोड़न मंझि करे, को निरमल भगति सरूप जी,",
            "कलिपत सभ अंदर जी, कढी धियानु धरे,",
            "साखी सम सही करे, अजरु पदु जरे,",
            "पलक न थीए परे, सामी सुमिरिन खों।",
        ],
        "lines_roman": [
            "karoṛana maṁjhi kare, ko niramala bhagati sarūpa jī,",
            "kalipata sabha aṁdara jī, kaḍhī dhiyānu dhare,",
            "sākhī sama sahī kare, ajaru padu jare,",
            "palaka na thīe pare, sāmī sumirina khoṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही निज-स्वरूप की निर्मल भक्ति करता है;",
            "वह भीतर की सभी कल्पनाएँ निकालकर शुद्ध ध्यान लगाता है।",
            "समदर्शी साक्षी को पहचानकर वह अजर-अमर पद में प्रवेश पाता है,",
            "और सामी कहते हैं, एक पलक के लिए भी सुमिरन से अलग नहीं होता।",
        ],
        "en": [
            "One among millions practices pure devotion to true Form;",
            "Clearing every inner fantasy, they fix steady meditation.",
            "Knowing the equal Witness, they attain the undecaying state—",
            "Never stepping a blink away from remembrance, says Saami.",
        ],
        "poetic_hi": (
            "करोड़ों में कोइ एक करे निर्मल भगति स्वरूप,\n"
            "कलिप निकाले भीतर से, धरे ध्यान अनूप;\n"
            "साखी सम पहचान के पा ले अजर निवास—\n"
            "पलक न छूटे सुमिरन सामी, हर दम उन्हीं के पास।"
        ),
        "poetic_en": (
            "One in ten million keeps devotion spotless, pure, and bare,\n"
            "Clearing all inner fantasies to hold attention there.\n"
            "The equal Witness grasped at last unlocks the ageless seat—\n"
            "Not for a blink does memory drop, says Saami, calm and sweet."
        ),
        "explanation_hi": "'अजरु पदु'—वह आत्म-स्थिति जिसे न बुढ़ापा लगता है, न समय की धूल छू सकती है।",
        "explanation_en": "'Ajaru padu' is the ageless inner stance untouched by wear, calendar, or decay.",
    },
    {
        "uid": "saami_bhakti_be_032",
        "sloka_num": 62,
        "orig_sloka_num": 32,
        "sub_section": "Bhakti (Be)",
        "book_page": 21,
        "pdf_page": 530,
        "variants_note": "Part 2 Bhakti (Be) #32",
        "lines_dev": [
            "विरलो जनु करे, को भगति अभेद भरम रे,",
            "जंहिंते पूरो सतगुरू, परची हथु धरे,",
            "सामी ॾिसी ठरे, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "viralo janu kare, ko bhagati abheda bharama re,",
            "jaṁhiṁte pūro satagurū, paracī hathu dhare,",
            "sāmī ɗisī ṭhare, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "कोई विरला ही भरम से रहित अभेद भक्ति कर पाता है;",
            "उसी पर प्रसन्न होकर पूर्ण सतगुरु अपना वरदहस्त रख देते हैं।",
            "सामी कहते हैं, तब वह अपनी ही आँखों से स्वयं को देखकर शीतल हो जाता है!",
        ],
        "en": [
            "Only a rare soul practices undivided devotion free of doubt;",
            "Pleased with them, the perfect Guru lays a blessing hand upon their head.",
            "Beholding their own true Self with their own eyes, says Saami, they grow wholly cool!",
        ],
        "poetic_hi": (
            "विरला कोइ करे भगति अभेद और भरम से पार,\n"
            "जिस पर पूरा सतगुरु रीझ धर दे हाथ अपार;\n"
            "सामी अपनी आँख से आपे निज-रूप निहार—\n"
            "शीतल हो जाए मन-हृदय, छूट जाए संसार।"
        ),
        "poetic_en": (
            "Only a rare soul walks devotion free of rift and fright,\n"
            "On whom the perfect Guru lays a warm hand full of light.\n"
            "With their own eyes they see themselves, says Saami, plain and clear—\n"
            "And cool contentment floods the breast with nothing left to fear."
        ),
        "explanation_hi": "गुरु का स्पर्श कोई बाहर का चमत्कार नहीं दिखाता—वह हमें अपनी ही आँखों से अपना स्वरूप देखना सिखाता है।",
        "explanation_en": "The Guru's hand never performs stage tricks—it opens your own eyes to your true Self.",
    },
    {
        "uid": "saami_bhakti_be_033",
        "sloka_num": 63,
        "orig_sloka_num": 33,
        "sub_section": "Bhakti (Be)",
        "book_page": 21,
        "pdf_page": 530,
        "variants_note": "Part 2 Bhakti (Be) #33; merchant allegory",
        "lines_dev": [
            "विरलो वापारी, सौदो करे सच जो,",
            "भरे खेप खिम्या सां, भगति जी यारी,",
            "सामी लोक परलोक जी, सुध रखी सारी,",
            "करे तिजारी, सन्मुख थिये शाहन जे।",
        ],
        "lines_roman": [
            "viralo vāpārī, saudo kare saca jo,",
            "bhare khepa khimyā sāṁ, bhagati jī yārī,",
            "sāmī loka paraloka jī, sudha rakhī sārī,",
            "kare tijārī, sanmukha thiye śāhana je.",
        ],
        "hi": [
            "कोई विरला व्यापारी ही सत्य का सौदा करता है;",
            "वह क्षमा और भक्ति की मित्रता से अपना जहाज़-माल लादता है।",
            "सामी कहते हैं, लोक और परलोक दोनों की पूरी समझ रखते हुए,",
            "वह सच्चा व्यापार करता है और शाहों के शाह के सामने जाकर खड़ा होता है।",
        ],
        "en": [
            "Only a rare merchant strikes a genuine deal in truth;",
            "Loading cargo with patience and friendship toward devotion.",
            "Keeping clear sense of both this world and the next, says Saami,",
            "They trade honorably and stand proud before the King of merchants.",
        ],
        "poetic_hi": (
            "विरला कोई वापारी करे सच का सच्चा मोल,\n"
            "खेप भरे क्षमा-भगति की, प्रेम के मीठे बोल;\n"
            "लोक और परलोक की सामी सुध रख सारी—\n"
            "शाहों के सन्मुख खड़ा रहे निर्भय यह व्यापारी।"
        ),
        "poetic_en": (
            "One rare trader in the bazaar deals purely in true stock,\n"
            "Packing patience and devotion tight before leaving dock.\n"
            "Clear about both worlds, says Saami, honest through and through—\n"
            "They stand upright before the King with ledgers shining true."
        ),
        "explanation_hi": "व्यापार के रूपक में अध्यात्म: क्षमा और भक्ति की खेप लेकर चलोगे तो किसी अदालत में झुकना नहीं पड़ेगा।",
        "explanation_en": "Trading in patience and love leaves your ledger spotless before every court.",
    },
    {
        "uid": "saami_bhakti_be_034",
        "sloka_num": 64,
        "orig_sloka_num": 34,
        "sub_section": "Bhakti (Be)",
        "book_page": 22,
        "pdf_page": 531,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "विरलो जनु करे, को भगति अभेद अलख जी,",
            "जंहिं ते पूरो सतगुरू, परची हथु धरे,",
            "पलक न थीए परे, सामी तंहिंखों सुपिरिन।",
        ],
        "lines_roman": [
            "viralo janu kare, ko bhagati abheda alakha jī,",
            "jaṁhiṁ te pūro satagurū, paracī hathu dhare,",
            "palaka na thīe pare, sāmī taṁhiṁkhoṁ supirina.",
        ],
        "hi": [
            "कोई विरला ही उस अलक्ष्य की अभेद भक्ति कर पाता है;",
            "जिस पर पूर्ण सतगुरु रीझकर अपना हाथ रख देते हैं,",
            "सामी कहते हैं, प्रियतम फिर एक पलक के लिए भी उससे दूर नहीं होते।",
        ],
        "en": [
            "Only a rare soul practices undivided devotion to the Unseen;",
            "On whom the perfect Guru gladly places a blessing hand—",
            "Not for a single blink, says Saami, does the Beloved ever part from them.",
        ],
        "poetic_hi": (
            "विरला कोइ करे अभेद भगति अलख पियार,\n"
            "जिस पर पूरा सतगुरु धर दे हाथ उदार;\n"
            "सामी फिर तो पलक भर न दूर होवें साँईं—\n"
            "हिय में बसें सुपिरिन, छोड़ें नहीं कदाहीं।"
        ),
        "poetic_en": (
            "Rare is the heart that loves the Unseen free of seam or split,\n"
            "On whom the perfect Guru rests a warm hand brightly lit.\n"
            "Not for one blink, says Saami, does the Beloved drift away—\n"
            "Abiding inside every breath to stay and stay and stay."
        ),
        "explanation_hi": "तीन पंक्तियों का आश्वासन: अभेद भक्ति और गुरु-कृपा जुड़ने पर प्रियतम आँख से ओझल होना ही भूल जाते हैं।",
        "explanation_en": "Undivided devotion plus the Guru's grace turns separation into an impossibility.",
    },
    {
        "uid": "saami_bhakti_be_035",
        "sloka_num": 65,
        "orig_sloka_num": 35,
        "sub_section": "Bhakti (Be)",
        "book_page": 22,
        "pdf_page": 531,
        "variants_note": "fn.1 पतणु = पार लंघण जो महसूलु (ferry toll); app. 'जन लंघे को विरलो (को)'",
        "lines_dev": [
            "विरलो जनु वियो, को लंघी पारि समुंड खों,",
            "जंहिंखे मरद मलाह जो, सामी संगु थियो,",
            "तनु मनु सिक सचीअ सां, पतणु पिरित कियो,",
            "छॾी ॼाण भमो, चटी भगति जहाज में।",
        ],
        "lines_roman": [
            "viralo janu viyo, ko laṁghī pāri samuṁḍa khoṁ,",
            "jaṁhiṁkhe marada malāha jo, sāmī saṁgu thiyo,",
            "tanu manu sika sacīa sāṁ, pataṇu pirita kiyom,",
            "chaɗī ñāṇa bhamo, caṭī bhagati jahāja meṁ.",
        ],
        "hi": [
            "कोई विरला ही इस भव-सागर को लाँघकर उस पार पहुँच पाता है;",
            "जिसे, सामी कहते हैं, एक निर्भीक मल्लाह (सद्गुरु) का संग मिल गया।",
            "सच्ची तड़प से तन और मन को ही प्रेम-घाट का शुल्क (कर) चुका दिया—",
            "और कोरे ज्ञान का भ्रम छोड़कर वह भक्ति के जहाज़ पर चढ़ बैठा।",
        ],
        "en": [
            "Only a rare soul crossed all the way past the vast sea;",
            "The one granted company of the fearless boatman, says Saami.",
            "With honest longing they paid the ferry toll in body and mind of love—",
            "Dropping proud book-learning's illusion to board the ship of devotion.",
        ],
        "poetic_hi": (
            "विरला कोई उतर गया भव-सागर के पार,\n"
            "जिसे मिला सामी उस मरद मल्लाह का साथ;\n"
            "सच्ची सिक संग तन-मन दिया पत्तण कर चुका—\n"
            "जानी का भ्रम छोड़ चढ़ा भक्ति-जहाज़ चला।"
        ),
        "poetic_en": (
            "Few ever clear the roaring sea and touch the further shore—\n"
            "Only who rode beside the bold sea-captain through the roar.\n"
            "They paid the toll with heart and flesh in love's sincere currency,\n"
            "Ditched clever doubts, and stepped aboard devotion's argosy."
        ),
        "explanation_hi": "संसार पार करने के लिए कोरी पांडित्य-चतुराई ('ॼाण भमो') बोझ है; सच्ची कीमत तन-मन का समर्पण है।",
        "explanation_en": "Clever theories sink at the dock; sincere surrender pays the fare onto the ship of bhakti.",
    },
    {
        "uid": "saami_bhakti_be_036",
        "sloka_num": 66,
        "orig_sloka_num": 36,
        "sub_section": "Bhakti (Be)",
        "book_page": 22,
        "pdf_page": 531,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "भगति अभेद करे, जेको सिक सचीअ सां,",
            "सामी तंहिंखों सुपिरिन, पलक न थीए परे,",
            "अठई पहर बरे, महान मशाल अंदर में।",
        ],
        "lines_roman": [
            "bhagati abheda kare, jeko sika sacīa sāṁ,",
            "sāmī taṁhiṁkhoṁ supirina, palaka na thīe pare,",
            "aṭhaī pahara bare, mahāna maśāla aṁdara meṁ.",
        ],
        "hi": [
            "जो कोई सच्ची तड़प के साथ अभेद भक्ति करता है,",
            "सामी कहते हैं, प्रियतम एक पलक के लिए भी उससे अलग नहीं होते—",
            "और उसके अंतर में आठों पहर एक विशाल मशाल जगमगाती रहती है।",
        ],
        "en": [
            "Whoever practices undivided devotion with sincere longing,",
            "Finds the Beloved not a blink away, says Saami—",
            "While inside, across all eight watches, a great torch blazes bright.",
        ],
        "poetic_hi": (
            "जो भी करे अभेद भगति सच्ची सिक के संग,\n"
            "सामी पलक न दूर हों प्रीतम अपने रंग;\n"
            "भीतर आठों पहर जले ज्ञान-प्रेम मशाल—\n"
            "कभी न छाए रात फिर, मिट जाए सब काल।"
        ),
        "poetic_en": (
            "Who offers undivided love with longing sharp and bright,\n"
            "Keeps the Beloved closer than a single blink of sight.\n"
            "Across all eight watches indoors a mighty torch stays lit—\n"
            "No shadow finds a corner left where gloom could ever sit."
        ),
        "explanation_hi": "'महान मशाल'—अखंड प्रेम कोई छोटा टिमटिमाता दिया नहीं, आठों पहर जलने वाली प्रचंड अंतर-ज्योति है।",
        "explanation_en": "Not a flickering match—true longing lights a blazing inner torch that burns all twenty-four hours.",
    },
    {
        "uid": "saami_bhakti_be_037",
        "sloka_num": 67,
        "orig_sloka_num": 37,
        "sub_section": "Bhakti (Be)",
        "book_page": 23,
        "pdf_page": 532,
        "variants_note": "3-line sloka",
        "lines_dev": [
            "अना भगति करे, अठई पहर अजीब जी,",
            "साखी सम ॼाणी करे, सभ सां भाउ धरे,",
            "सामी अजरु जरे, त सन्मुख ॾिसे सुपिरिन।",
        ],
        "lines_roman": [
            "anā bhagati kare, aṭhaī pahara ajība jī,",
            "sākhī sama ñāṇī kare, sabha sāṁ bhāu dhare,",
            "sāmī ajaru jare, ta sanmukha ɗise supirina.",
        ],
        "hi": [
            "जो आठों पहर उस अद्भुत प्रभु की अन्य-शून्य (अनन्य) भक्ति करता है,",
            "और साक्षी को सर्वत्र समान जानकर सबसे प्रेमभाव रखता है,",
            "सामी कहते हैं, वह अजर पद को पाकर प्रियतम का प्रत्यक्ष साक्षात्कार करता है।",
        ],
        "en": [
            "Who practices ceaseless, undivided devotion to the Wondrous One,",
            "Holding love for all while seeing the equal Witness everywhere—",
            "Attaining the ageless state, says Saami, sees the Beloved face to face.",
        ],
        "poetic_hi": (
            "आठों पहर अनन्य भगति जो उस अद्भुत की धरे,\n"
            "साखी सम सबको जान के सब संग प्यार करे;\n"
            "सामी पा ले अजर पद, टूटे सब तन-पाश—\n"
            "सन्मुख दीखे सुपिरिन, खुले परम प्रकाश।"
        ),
        "poetic_en": (
            "Who serves the Wondrous One alone through every turning hour,\n"
            "And greets each soul with open warmth inside one Witness' power,\n"
            "Enters the ageless state, says Saami, stripped of fear and trace—\n"
            "And meets the smiling Beloved directly face to face."
        ),
        "explanation_hi": "'अना' (अनन्य) भक्ति और सर्वत्र समभाव एक साथ चलते हैं: एक ही प्रभु सबसे प्रेम करने की आँख देता है।",
        "explanation_en": "Exclusive love for the One paradoxically widens affection to include everyone alike.",
    },
    {
        "uid": "saami_bhakti_be_038",
        "sloka_num": 68,
        "orig_sloka_num": 38,
        "sub_section": "Bhakti (Be)",
        "book_page": 23,
        "pdf_page": 532,
        "variants_note": "fn.1 अखंड; fn.2 छटियो (spread/sown); fn.3 धरती; fn.4 न्यारो; print #39 is a near-identical doublet swapping 'सामी'/'रीझी' in L1-L2 (omitted to avoid duplication)",
        "lines_dev": [
            "सामी जंहिं राधो, भगति बीजु भुइं में,",
            "रीझी तंहिं तदरूप थी, अमरित फलु खाधो,",
            "रहे विदेही देह में, अभा जां अलाधो,",
            "घाटो ऐं वाधो, कूड़ो ॼाणे कलिपत जो।",
        ],
        "lines_roman": [
            "sāmī jaṁhiṁ rādho, bhagati bīju bhuiṁ meṁ,",
            "rījhī taṁhiṁ tadarūpa thī, amarita phalu khādho,",
            "rahe videhī deha meṁ, abhā jāṁ alādho,",
            "ghāṭo eṁ vādho, kūṛo ñāṇe kalipata jo.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने हृदय की धरती में भक्ति का बीज बोया,",
            "उसने प्रसन्न होकर उसी स्वरूप में एक हो अमृत-फल चख लिया।",
            "वह देह में रहते हुए भी विदेही होकर आकाश की तरह न्यारा रहता है,",
            "और संसार के लाभ-हानि को कल्पना का झूठा खेल जानता है।",
        ],
        "en": [
            "Whoever planted devotion's seed in the soil of the heart, says Saami,",
            "Delighted and merged into that very Form, tasting immortal fruit.",
            "Living bodiless right inside a body, detached like the sky—",
            "They recognize worldly gain and loss as hollow imaginary play.",
        ],
        "poetic_hi": (
            "सामी जिन हृदय-धरती में भक्ति-बीज बो दिया,\n"
            "रीझ के तदरूप हो, अमृत फल चख लिया;\n"
            "देह में विदेही रहे ज्यों नभ से न्यारा ताज—\n"
            "घाटा-बढ़ा सब झूठ जाने, कलिपत का साज।"
        ),
        "poetic_en": (
            "Who tucked devotion's living seed deep in the heart's dark bed,\n"
            "Merged joyfully with Form itself and ate immortal bread.\n"
            "Unbound inside the flesh, detached as sky above the lane—\n"
            "They laugh at phantom ledgers counting worldly loss and gain."
        ),
        "explanation_hi": "'घाटो ऐं वाधो कूड़ो'—अमृत फल चख लेने के बाद सांसारिक नफ़ा-नुक़सान महज़ स्वप्न का उतार-चढ़ाव लगता है।",
        "explanation_en": "Once immortal fruit hits your tongue, market booms and slumps look like cardboard theater.",
    },
]
