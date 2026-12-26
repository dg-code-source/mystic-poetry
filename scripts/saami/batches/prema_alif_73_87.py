#!/usr/bin/env python3
"""Batch 5.9d: Prema (Alif) #73-87 (san_0570.pdf pp.593-597, book pp.84-88, Part 2).

Includes Heer-Ranjha #74, lion's roar #77, rare mother #79, deer-bee-moth #82,
and closes Prema (Alif) cleanly at #87 before Prema (Be) on p.598.
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "prema"
CHAPTER_UID = "saami_ang_16_prema"

SLOKAS: list[dict] = [
    {
        "uid": "saami_prema_alif_073",
        "sloka_num": 73,
        "orig_sloka_num": 73,
        "sub_section": "Prema (Alif)",
        "book_page": 84,
        "pdf_page": 593,
        "variants_note": "fn.1 ख़ुश थियो (gladdened); fn.2 गुम कियो (dissolved/vanished)",
        "lines_dev": [
            "जेको जनु पीए, पियालो प्रेम अगम जो,",
            "पूरणु ॼाणी बीअ खे, जुग जुग सो जीए,",
            "साख ॾिनी सामी चए, खुलासी कीए,",
            "जीअं ॼाणु ॾेई, अंधेरो आउं कियो।",
        ],
        "lines_roman": [
            "jeko janu pīe, piyālo prema agama jo,",
            "pūraṇu ñāṇī bīa khe, juga juga so jīe,",
            "sākha ɗinī sāmī cae, khulāsī kīe,",
            "jīaṁ ñāṇu ɗeī, aṁdhero āuṁ kiyo.",
        ],
        "hi": [
            "जो कोई भी अगम्य प्रेम का प्याला पी लेता है,",
            "वह सबको पूर्ण मानकर युगों-युगों तक अमर जीता है।",
            "सामी कहते हैं, संतों ने यही साक्षी देकर मन को मुक्त कर दिया—",
            "जैसे ज्ञान आते ही सारा अँधेरा अपने आप गायब हो जाता है!",
        ],
        "en": [
            "Whoever drinks the goblet of unfathomable love,",
            "Sees everyone as Whole and lives eternal age after age.",
            "Bearing witness, says Saami, they set the mind wholly free—",
            "Just as true insight wipes all darkness completely away!",
        ],
        "poetic_hi": (
            "जो भी पी ले प्याला उस अगम प्रेम का यार,\n"
            "पूरण जान जग को, जीए युग-युग अपार;\n"
            "सामी साखी दे संतों ने किया मुक्त संसार—\n"
            "ज्ञान आते ही अंधियारा मिटा एक ही बार।"
        ),
        "poetic_en": (
            "Whoever sips the goblet of unfathomable love,\n"
            "Knows everyone as Whole and walks past clocks that tick above.\n"
            "Witnesses stand confirming freedom's clean, unclouded day—\n"
            "Just as clear knowing sends the night evaporating away."
        ),
        "explanation_hi": "'जुग जुग सो जीए'—अमरता का अर्थ शरीर का न मरना नहीं, प्रेम के उजाले में अँधेरे से मुक्ति पाना है।",
        "explanation_en": "Immortality means outliving darkness inside love's steady daylight.",
    },
    {
        "uid": "saami_prema_alif_074",
        "sloka_num": 74,
        "orig_sloka_num": 74,
        "sub_section": "Prema (Alif)",
        "book_page": 84,
        "pdf_page": 593,
        "variants_note": "ICONIC HEER-RANJHA SLOKA! Sindhi-Punjabi Sufi-Vedanta bridge!",
        "lines_dev": [
            "जीअं हरखे हीर, रांझे सां हिक रस थी,",
            "तीअं मिली महबूब सां, लंघे लख लकीर,",
            "ॼाणे सभु सुपनी जा, सामी चए सरीर,",
            "गिआनवान गुर पीर, लख लखाइनि अनीथ।",
        ],
        "lines_roman": [
            "jīaṁ harakhe hīra, rāṁjhe sāṁ hika rasa thī,",
            "tīaṁ milī mahabūba sāṁ, laṁghe lakha lakīra,",
            "ñāṇe sabhu supanī jā, sāmī cae sarīra,",
            "giānavāna gura pīra, lakha lakhāini anītha.",
        ],
        "hi": [
            "जैसे हीर अपने रांझे के साथ एकाकार होकर निहाल हो गई,",
            "वैसे ही प्रियतम से मिलकर साधक लाखों सीमा-रेखाएँ लाँघ जाता है!",
            "सामी कहते हैं, वह इन सारे शरीरों को स्वप्न के खेल जैसा जानता है—",
            "और ज्ञानी गुरु-पीर लाखों लोगों को उस असीम का प्रत्यक्ष दर्शन करा देते हैं!",
        ],
        "en": [
            "Just as Heer rejoiced melting into one essence with Ranjha,",
            "So lovers cross a hundred thousand borders joining the Beloved!",
            "Knowing all bodies to be dream-stuff, says Saami—",
            "Wise gurus and pirs point countless eyes straight to the Boundless!",
        ],
        "poetic_hi": (
            "हीर ज्यों हरखी रांझे संग हो गई इक ही धार,\n"
            "यों महबूब संग मिल लाँघी लाखों लकीर पार;\n"
            "सपने जैसे तन को जाने सामी जग तमाम—\n"
            "ज्ञानी गुरु-पीर दिखाएँ वह अनीथ मुक़ाम।"
        ),
        "poetic_en": (
            "Just as Heer lit up dissolving whole inside Ranjha's grace,\n"
            "So lovers cross a hundred thousand lines to one embrace.\n"
            "Reading mortal shapes as dreams spun light upon the loom—\n"
            "Wise gurus and pirs point millions past the border's gloom."
        ),
        "explanation_hi": "बुल्ले शाह के हीर-रांझा की सामी-ध्वनि! जब प्रेम सीमाएँ लाँघता है तो गुरु और पीर दोनों एक ही असीम को दिखाते हैं।",
        "explanation_en": "Echoing Bulleh Shah's Heer and Ranjha: real love erases lines and bridges Hindu guru with Sufi pir.",
    },
    {
        "uid": "saami_prema_alif_075",
        "sloka_num": 75,
        "orig_sloka_num": 75,
        "sub_section": "Prema (Alif)",
        "book_page": 84,
        "pdf_page": 593,
        "variants_note": "Part 2 Prema (Alif) #75",
        "lines_dev": [
            "जंहिं प्रेमीअ बुधी, ऊंहीं ॻाल्ह इश्क़ जी,",
            "गहर मूं काह खुशीअ जी, लोड़ी तंहिं लधी,",
            "सामी सिक सचीअ सां, चकी गंडि बधी,",
            "घटी ऐं वधी, वञी कीन वहनिवार में।",
        ],
        "lines_roman": [
            "jaṁhiṁ premīa budhī, ūṁhīṁ ɠālha iśqa jī,",
            "gahara mūṁ kāha khuśīa jī, loṛī taṁhiṁ ladhī,",
            "sāmī sika sacīa sāṁ, cakī gaṁḍi badhī,",
            "ghaṭī eṁ vadhī, vañī kīna vahanivāra meṁ.",
        ],
        "hi": [
            "जिस प्रेमी ने इश्क़ की यह गहरी बात ध्यान से सुन ली,",
            "उसने मानो गहरे सागर से खोजकर सच्ची खुशी का मोती निकाल लिया।",
            "सामी कहते हैं, सच्ची तड़प से उसने इसकी पक्की गाँठ बाँध ली—",
            "और फिर कभी घट-बढ़ के सांसारिक व्यापार में नहीं भटका!",
        ],
        "en": [
            "The lover who truly listened to this deep word of love,",
            "Dived down and hauled up genuine joy from the depths.",
            "Knotting it firmly inside with steady longing, says Saami—",
            "They never slipped back into bargaining over profit and loss!",
        ],
        "poetic_hi": (
            "जिस प्रेमी ने सुन ली इश्क़ की गहरी बात,\n"
            "गहरे से खोज निकाली उसने सच्ची ख़ुशी सौगात;\n"
            "सच्ची सिक से गाँठ बाँध ली सामी पक्की डोर—\n"
            "घाटा-बढ़ा बिसार गया, छूटा जग का शोर।"
        ),
        "poetic_en": (
            "Who listened deep enough to catch love's quiet under-word,\n"
            "Pulled gladness from the ocean floor no surface wave has stirred.\n"
            "Knotting it securely in with longing, says Saami, bold—\n"
            "They never drift back checking worldly rises, dips, or gold."
        ),
        "explanation_hi": "'घटी ऐं वधी वहनिवार'—खुशी की असली गाँठ लग जाए तो जीवन के छोटे नफ़ा-नुक़सान मन नहीं हिला पाते।",
        "explanation_en": "Tie the real knot once, and daily market ups and downs stop steering your mood.",
    },
    {
        "uid": "saami_prema_alif_076",
        "sloka_num": 76,
        "orig_sloka_num": 76,
        "sub_section": "Prema (Alif)",
        "book_page": 85,
        "pdf_page": 594,
        "variants_note": "Part 2 Prema (Alif) #76",
        "lines_dev": [
            "जंहिंखे प्रेम पटी, सामी पढ़ाई सतिगुरूअ,",
            "पांहिंजी अखिन पाण खे, ॾिठो तंहिं अलटी,",
            "अविद्या निंद मथे तों, सामी कटी सटी,",
            "वेनो खेप खटी, सुच वसनु जी विच में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe prema paṭī, sāmī paṛhāī satigurūa,",
            "pāṁhiṁjī akhina pāṇa khe, ɗiṭho taṁhiṁ alaṭī,",
            "avidiyā niṁda mathe toṁ, sāmī kaṭī saṭī,",
            "veno khepa khaṭī, suca vasanu jī vica meṁ.",
        ],
        "hi": [
            "जिसे, सामी कहते हैं, सतगुरु ने प्रेम की पाटी पढ़ा दी,",
            "उसने उलटकर (भीतर मुड़कर) अपनी ही आँखों से स्वयं को देख लिया!",
            "सिर से अविद्या की गहरी नींद काटकर फेंक दी,",
            "और पवित्र धाम के भीतर पहुँचकर जीवन की पूरी खेप (कमाई) जीत ली!",
        ],
        "en": [
            "Whom the true Guru taught upon love's slate, says Saami,",
            "Turned gaze around and beheld the Self with their own eyes!",
            "Slicing ignorance's heavy sleep cleanly off the brow—",
            "They carried the full cargo home into the spotless abode!",
        ],
        "poetic_hi": (
            "जिसको सामी सतगुरु पढ़ाई प्रेम की पाटी,\n"
            "पलट अपनी आँखों देखा भीतर आतम-थाती;\n"
            "अविद्या-नींद सिर से काट दी झट से फेंक—\n"
            "पावन धाम बीच बैठे पूरी खेप समेट।"
        ),
        "poetic_en": (
            "Shown love's bright alphabet across the Guru's chalkboard slate,\n"
            "They reversed their sight and saw themselves behind the gate.\n"
            "Shaking ignorance's heavy nap off from the brow—\n"
            "They docked the whole bright cargo in the clean abode right now."
        ),
        "explanation_hi": "भीतर की ओर दृष्टि उलटना ('अलटी') ही वह पढ़ाई है जो अविद्या की नींद तुरंत तोड़ देती है।",
        "explanation_en": "Flip the binoculars inward once, and ignorance's long nap ends instantly.",
    },
    {
        "uid": "saami_prema_alif_077",
        "sloka_num": 77,
        "orig_sloka_num": 77,
        "sub_section": "Prema (Alif)",
        "book_page": 85,
        "pdf_page": 594,
        "variants_note": "fn.1 अथी ताक़त; fn.2 गर्जना (roar); fn.3 शींह (lion); fn.4 जगह; fn.5 छॾी",
        "lines_dev": [
            "विथु भरम भजी, ॾिसी प्रेम प्रताउ खे,",
            "बुधी गाज सारदूल जी, जीअं मृगनि जोअ तजी,",
            "तिनड़ा चोर लजी, सामी राज दरबार में।",
        ],
        "lines_roman": [
            "vithu bharama bhajī, ɗisī prema pratāu khe,",
            "budhī gāja sāradūla jī, jīaṁ mṛgani joa tajī,",
            "tinaṛā cora lajī, sāmī rāja darabāra meṁ.",
        ],
        "hi": [
            "प्रेम का तेज-प्रताप देखते ही दूरियाँ और भरम दुम दबाकर भाग गए—",
            "जैसे सिंह की गर्जना सुनते ही हिरण अपनी जगह छोड़कर भाग खड़े होते हैं!",
            "सामी कहते हैं, वैसे ही मन के सारे चोर राज-दरबार से लज्जित होकर गायब हो गए!",
        ],
        "en": [
            "Seeing the power of love, distance and doubt fled in panic—",
            "Just as deer abandon the clearing at the lion's roar!",
            "In the Sovereign court, says Saami, every inner thief slunk off ashamed!",
        ],
        "poetic_hi": (
            "प्रेम-प्रताप देख के भरम गया तत्काल भाग,\n"
            "सिंह-गर्जना सुन ज्यों हिरण छोड़ दें बाग;\n"
            "सामी राज-दरबार में लज्जित हुए सब चोर—\n"
            "दुबक गए अंधेरे कोने, हुई उजाली भोर।"
        ),
        "poetic_en": (
            "The moment love shone out, illusion bolted out the door—\n"
            "As skittish deer clear out the field behind the lion's roar.\n"
            "Every sneaky thief slunk off ashamed from royalty's hall—\n"
            "Leaving daylight clean across the palace wall."
        ),
        "explanation_hi": "'गाज सारदूल जी'—प्रेम केवल कोमल बाँसुरी नहीं, कभी-कभी भरम भगाने वाली सिंह-गर्जना भी है।",
        "explanation_en": "Not only soft flute notes—sometimes love sounds like a lion clearing thieves from the courtyard.",
    },
    {
        "uid": "saami_prema_alif_078",
        "sloka_num": 78,
        "orig_sloka_num": 78,
        "sub_section": "Prema (Alif)",
        "book_page": 85,
        "pdf_page": 594,
        "variants_note": "3-line sloka; Purab desh (Land of the East / inner dawn)",
        "lines_dev": [
            "विरलो जनु ॾिसे, को ॾिसण वारे ॾियो खे,",
            "जंहिंजो प्रेम परतीति खों, पेरु न पोइ खसे,",
            "अची सथ हिस्से, सामी पूरब देस जो।",
        ],
        "lines_roman": [
            "viralo janu ɗise, ko ɗisaṇa vāre ɗiyo khe,",
            "jaṁhiṁjo prema paratīti khoṁ, peru na poi khase,",
            "acī satha hisse, sāmī pūraba desa jo.",
        ],
        "hi": [
            "कोई विरला ही उस देखने वाले (साक्षी) के भीतर के दीपक को देख पाता है,",
            "जिसका क़दम प्रेम और विश्वास के मार्ग से कभी पीछे नहीं खिसकता।",
            "सामी कहते हैं, वही आकर पूरब-देश (आत्म-प्रभात) की पावन संगत में हिस्सा पाता है!",
        ],
        "en": [
            "Only a rare eye spots the lamp shining inside the Seer itself—",
            "The one whose foot never slips backward from love and trust.",
            "Stepping up, says Saami, they claim their share in the Land of the East!",
        ],
        "poetic_hi": (
            "विरला कोइ देख ले देखने वाले का दीप,\n"
            "जिसका पग प्रेम-परतीति से कभी न खिसके नीच;\n"
            "वही आए पूरब देस की पावन संगत में—\n"
            "सामी हिस्सा पा ले प्रातः की उस उजली रंगत में।"
        ),
        "poetic_en": (
            "Few ever spot the lantern lit inside the watcher's eye,\n"
            "Whose sturdy foot stays glued to love and trust though winds blow high.\n"
            "They step right into dawn's own club, says Saami, bright and bold—\n"
            "Claiming their bright share inside the East of gold."
        ),
        "explanation_hi": "'पूरब देस'—संत-साहित्य में पूरब भौगोलिक दिशा नहीं, आत्मा के भीतर सूर्योदय का देश है।",
        "explanation_en": "In mystic poetry, 'East' isn't on a compass—it's where your own inner sunrise starts.",
    },
    {
        "uid": "saami_prema_alif_079",
        "sloka_num": 79,
        "orig_sloka_num": 79,
        "sub_section": "Prema (Alif)",
        "book_page": 86,
        "pdf_page": 595,
        "variants_note": "app. 'पांहिंजो (को)', 'लेखो (को)'; rare mother blessing!",
        "lines_dev": [
            "विरली माउ जणी, का प्रेमी पुतु गरभ मूं,",
            "सामी सुपिरिन जी, जंहिंखे पकी वणी,",
            "ॼाण विञाई पांहिंजी, सभ जो दासु बणी,",
            "लेखा कीन गणी, ॾिसी अलेखु अखिन सां।",
        ],
        "lines_roman": [
            "viralī māu jaṇī, kā premī putu garabha mūṁ,",
            "sāmī supirina jī, jaṁhiṁkhe pakī vaṇī,",
            "ñāṇa viñāī pāṁhiṁjī, sabha jo dāsu baṇī,",
            "lekhā kīna gaṇī, ɗisī alekhu akhina sāṁ.",
        ],
        "hi": [
            "कोई विरली माँ ही अपनी कोख से ऐसे सच्चे प्रेमी पुत्र को जन्म देती है,",
            "जिसे, सामी कहते हैं, प्रियतम की पक्की लगन लग गई हो।",
            "अपनी चालाक समझ खोकर वह सबका विनम्र दास बन जाता है,",
            "और कोई हिसाब-किताब गिने बिना अपनी आँखों से उस अलेख प्रभु को देखता है!",
        ],
        "en": [
            "Rare is the mother who brings forth such a loving child from her womb—",
            "One caught firm in ripened devotion to the Beloved, says Saami.",
            "Shedding proud cleverness, they grow servant to everyone—",
            "Keeping zero ledgers, beholding the Unwritten One with open eyes!",
        ],
        "poetic_hi": (
            "विरली माँ जने कोख से प्रेमी पूत ऐसा,\n"
            "सामी जिसे सुपिरिन का रंग पका हो जैसा;\n"
            "निज चतुराई खो सब का दास बने महान—\n"
            "लेखा-जोखा छोड़ निहारे अलेख भगवान।"
        ),
        "poetic_en": (
            "Rare is the mother whose womb gives a genuine lover birth,\n"
            "Already ripe with love's firm dye before touching the earth.\n"
            "Dropping smug smarts to serve each guest without a trace of pride—\n"
            "Ledgers tossed aside, they see the Unwritten open-eyed."
        ),
        "explanation_hi": "'लेखा कीन गणी'—सच्चा प्रेमी अहंकारी बहीखाता बंद कर देता है और सबका सेवक बन जाता है।",
        "explanation_en": "Serve everyone, shut the scorecard, and look directly at the Unwritten.",
    },
    {
        "uid": "saami_prema_alif_080",
        "sloka_num": 80,
        "orig_sloka_num": 80,
        "sub_section": "Prema (Alif)",
        "book_page": 86,
        "pdf_page": 595,
        "variants_note": "Part 2 Prema (Alif) #80",
        "lines_dev": [
            "सोई पियारो, प्रेमी परमेसर खे,",
            "जो करे न कतर जेतरी, दंभ आउं ॾेखारो,",
            "सामी रहे सरीर में, नभ जां नियारो,",
            "ॼाणे जगु सारो, चमत्कारु चेतन जो।",
        ],
        "lines_roman": [
            "soī piyāro, premī paramesara khe,",
            "jo kare na katara jetarī, daṁbha āuṁ ɗekhāro,",
            "sāmī rahe sarīra meṁ, nabha jāṁ niyāro,",
            "ñāṇe jagu sāro, camatakāru cetana jo.",
        ],
        "hi": [
            "वही प्रेमी परमेश्वर को सबसे प्यारा है,",
            "जो रत्ती भर भी दंभ या झूठा दिखावा नहीं करता।",
            "सामी कहते हैं, वह शरीर में रहकर भी आकाश की तरह न्यारा रहता है,",
            "और पूरे जगत को शुद्ध चेतना का ही चमत्कार जानता है!",
        ],
        "en": [
            "Only that lover stands dearest to the Supreme Lord,",
            "Who harbors not a drop of hypocrisy or showmanship.",
            "Living in this body detached as open sky, says Saami—",
            "They know the entire cosmos as pure awareness' wonder!",
        ],
        "poetic_hi": (
            "वही प्यारा प्रेमी है परमेसर को यार,\n"
            "कतर भर जो न करे दंभ औ आडंबर-भार;\n"
            "नभ ज्यों न्यारा रहे तन में सामी शांत-निशंक—\n"
            "सारा जग जाने चेतन का चमत्कार अकल्क।"
        ),
        "poetic_en": (
            "That lover wins the Sovereign's warmest smile above the rest,\n"
            "Who keeps zero fake display pinned anywhere on chest.\n"
            "Aloof inside the flesh like clear unclouded sky—\n"
            "Reading this entire stage as awareness passing by."
        ),
        "explanation_hi": "'चमत्कारु चेतन जो'—संसार डरावनी जेल नहीं, चेतना का अद्भुत चमत्कार है!",
        "explanation_en": "Drop suspicion and see creation not as a trap, but consciousness doing magic.",
    },
    {
        "uid": "saami_prema_alif_081",
        "sloka_num": 81,
        "orig_sloka_num": 81,
        "sub_section": "Prema (Alif)",
        "book_page": 86,
        "pdf_page": 595,
        "variants_note": "Part 2 Prema (Alif) #81",
        "lines_dev": [
            "सोई पियारो, प्रेमी परमेसर खे,",
            "समुझियो जंहिं सामी चए, अनीथ इशारो,",
            "जागी कढियाईं जीअ मूं, अविद्या अंधारो,",
            "नभ जां नियारो, सदा रहे संसार में।",
        ],
        "lines_roman": [
            "soī piyāro, premī paramesara khe,",
            "samujhiyo jaṁhiṁ sāmī cae, anītha iśāro,",
            "jāgī kaḍhiyāīṁ jīa mūṁ, avidyā aṁdhāro,",
            "nabha jāṁ niyāro, sadā rahe saṁsāra meṁ.",
        ],
        "hi": [
            "वही प्रेमी परमेश्वर का सच्चा प्यारा है,",
            "जिसने, सामी कहते हैं, असीम प्रभु के सूक्ष्म इशारे को समझ लिया।",
            "जागकर उसने अपने जी से अविद्या का सारा अँधेरा बाहर निकाल दिया,",
            "और अब संसार में रहते हुए भी वह आकाश की तरह सदा न्यारा बना रहता है!",
        ],
        "en": [
            "That lover is dearest to the Lord Supreme,",
            "Who grasped the boundless hint, says Saami.",
            "Waking up and sweeping ignorance's dark cleanly from the heart—",
            "They live inside the world untouched forever as open sky!",
        ],
        "poetic_hi": (
            "वही प्यारा परमेसर का सच्चा प्रेमी जान,\n"
            "जिसने सामी समझा वह अनीथ इशारा आन;\n"
            "जाग जी से बाहर निकाला अविद्या-अंधियार—\n"
            "सदा नभ ज्यों न्यारा रहे बीच इस संसार।"
        ),
        "poetic_en": (
            "God holds that lover closest to the royal hearth,\n"
            "Who decoded the boundless hint echoing down to earth.\n"
            "Awake, they swept dark fog cleanly outside the room—\n"
            "Standing clear as sky amid the market's rush and boom."
        ),
        "explanation_hi": "ईश्वर को खुश करने के सौ उपाय नहीं—बस जागकर भीतर के अंधकार को बाहर करना ही काफ़ी है।",
        "explanation_en": "No complex rituals needed—just catch the hint and turn the lights on.",
    },
    {
        "uid": "saami_prema_alif_082",
        "sloka_num": 82,
        "orig_sloka_num": 82,
        "sub_section": "Prema (Alif)",
        "book_page": 87,
        "pdf_page": 596,
        "variants_note": "CLASSIC TRIPLE EMBLEM: deer-to-nada, bee-to-lotus, moth-to-lamp! (Running header misprinted 'सिक' in 1978 scan)",
        "lines_dev": [
            "सभ खे बौरायो, प्रेम पसाज लगी करे,",
            "बुधी नादु कननि सां, मिरगु दोड़ी आयो,",
            "वनी वासु कंवल जां, भंवरु लपतायो,",
            "सामी समायो, पतंगु जोति ॾिसी करे।",
        ],
        "lines_roman": [
            "sabha khe baurāyo, prema pasāja lagī kare,",
            "budhī nādu kanani sāṁ, miragu doṛī āyo,",
            "vanī vāsu kaṁvala jāṁ, bhaṁvaru lapatāyo,",
            "sāmī samāyo, pataṁgu joti ɗisī kare.",
        ],
        "hi": [
            "प्रेम के एक जादुई स्पर्श ने सबको ही मतवाला-बावला बना दिया!",
            "नाद सुनते ही कान लगाए हिरण दौड़ता हुआ चला आया;",
            "कमल की सुगंध पाकर भौंरा उसी में लिपटकर बँध गया;",
            "और सामी कहते हैं, दीपक की लौ देखते ही पतंगा उसी में समा गया!",
        ],
        "en": [
            "One luminous touch of love drove every creature wild!",
            "Hearing the melody, the deer came sprinting straight toward the sound;",
            "Catching the lotus's perfume, the bumblebee wrapped tight inside;",
            "And spotting the bright flame, says Saami, the moth vanished right into light!",
        ],
        "poetic_hi": (
            "सबको बावला कर दिया प्रेम के इक संयोग,\n"
            "नाद सुनते ही हिरण भागा छोड़ के भोग;\n"
            "कंवल-सुगंध में भँवरा लिपट गया तमाम—\n"
            "सामी जोत देख पतंगा हुआ उसी में राम।"
        ),
        "poetic_en": (
            "One touch of love struck wonder wild across the open land:\n"
            "Hearing the tune, the deer raced straight beneath the hunter's hand;\n"
            "Caught by lotus scent, the bee clung smiling through the night;\n"
            "And moth, says Saami, dove right home inside the blazing light."
        ),
        "explanation_hi": "हिरण (नाद), भौंरा (सुगंध), पतंगा (ज्योति)—तीनों ही समर्पण में प्राणों की भी परवाह नहीं करते।",
        "explanation_en": "Deer to music, bee to perfume, moth to fire—three icons of fearless self-forgetting love.",
    },
    {
        "uid": "saami_prema_alif_083",
        "sloka_num": 83,
        "orig_sloka_num": 83,
        "sub_section": "Prema (Alif)",
        "book_page": 87,
        "pdf_page": 596,
        "variants_note": "fn.1 फिकर या ध्यान जी बगड़ियल सूरत (distorted worry)",
        "lines_dev": [
            "परची को पढ़े, पंडितु पटी प्रेम जी,",
            "मन खे महबूबनि ॾे, लिव लाई लाड़े,",
            "सामी भगति जहाज में, चकी टकी चाढ़े,",
            "किकिल सां फाड़े, परदो भेद भरम जो।",
        ],
        "lines_roman": [
            "paracī ko paṛhe, paṁḍitu paṭī prema jī,",
            "mana khe mahabūbani ɗe, liva lāī lāṛe,",
            "sāmī bhagati jahāja meṁ, cakī ṭakī cāṛhe,",
            "kikila sāṁ phāṛe, parado bheda bharama jo.",
        ],
        "hi": [
            "कोई सच्चा पंडित ही प्रसन्न होकर प्रेम की पाटी पढ़ पाता है,",
            "जो अपना मन प्रियतम को सौंपकर अटूट लौ लगाता है।",
            "सामी कहते हैं, वह भक्ति के जहाज़ पर दृढ़ता से चढ़कर,",
            "एक ही झटके में भेद और भरम का पुराना परदा फाड़ फेंकता है!",
        ],
        "en": [
            "Only a true scholar joyfully reads love's chalkboard slate,",
            "Handing the heart over to the Beloved in steady focus.",
            "Boarding devotion's ship with firm grip, says Saami—",
            "They tear the curtain of division and doubt cleanly in two!",
        ],
        "poetic_hi": (
            "रीझ के पंडित कोई पढ़े प्रेम की पाटी आज,\n"
            "मन महबूब को सौंप दे, लौ का बाँधे साज;\n"
            "भक्ति-जहाज़ चढ़ सामी करे निश्चिंत काम—\n"
            "भेद-भरम का परदा फाड़े इक झटके तमाम।"
        ),
        "poetic_en": (
            "True scholars gladly read the chalk inscription labeled love,\n"
            "Giving the heart to the Beloved, locked cleanly from above.\n"
            "Boarding devotion's sturdy deck, says Saami, bold and true—\n"
            "They rip the old curtain of doubt right down the seam in two."
        ),
        "explanation_hi": "पोथियाँ रटने से नहीं, प्रेम की स्लेट पढ़कर ही भरम का परदा फटता है।",
        "explanation_en": "Degree walls hold the curtain shut; love's slate slices it wide open.",
    },
    {
        "uid": "saami_prema_alif_084",
        "sloka_num": 84,
        "orig_sloka_num": 84,
        "sub_section": "Prema (Alif)",
        "book_page": 87,
        "pdf_page": 596,
        "variants_note": "3-line sloka; fn.2 देह, बदन (body)",
        "lines_dev": [
            "परची जंहिं पढ़ियो, पूरो अखरु प्रेम जो,",
            "सो ममत मिटाई मन जी, अनीथ अज चढ़ियो,",
            "सामी आ घड़ियो, ॾियो ॾिनाईं देह में।",
        ],
        "lines_roman": [
            "paracī jaṁhiṁ paṛhiyo, pūro akharu prema jo,",
            "so mamata miṭāī mana jī, anītha aja caṛhiyo,",
            "sāmī ā ghaṛiyo, ɗiyo ɗināīṁ deha meṁ.",
        ],
        "hi": [
            "जिसने रीझकर प्रेम का एक पूरा अक्षर पढ़ लिया,",
            "उसने मन की ममता मिटाकर आज ही उस असीम शिखर पर चढ़ाई कर दी;",
            "और सामी कहते हैं, उसी पल उसके तन के भीतर आत्म-दीपक जल उठा!",
        ],
        "en": [
            "Who gladly read the single full letter of love,",
            "Erased 'mine' from the mind and climbed the Boundless today—",
            "Lighting a living lamp right inside the body, says Saami!",
        ],
        "poetic_hi": (
            "रीझ के जिसने पढ़ लिया पूरा अक्षर प्रेम,\n"
            "ममता मिटा के आज चढ़ा अनीथ के नेम;\n"
            "सामी ऐसी शुभ घड़ी में घटा अनोखा काम—\n"
            "देह के अंदर दीप जला, मिटे अंधियारे तमाम।"
        ),
        "poetic_en": (
            "Who smiled and read the single full letter of affection,\n"
            "Wiped clinging clean and climbed the Boundless peak past all dejection.\n"
            "In that bright hour, says Saami, grace did what books could not—\n"
            "Lighting a living lamp right inside the earthen pot."
        ),
        "explanation_hi": "'अज चढ़ियो'—कल की प्रतीक्षा छोड़ो; ममता मिटे तो आत्म-दीपक आज ही देह में जलता है।",
        "explanation_en": "Skip tomorrow's resolutions—clear out clinging and watch the body-lamp ignite today.",
    },
    {
        "uid": "saami_prema_alif_085",
        "sloka_num": 85,
        "orig_sloka_num": 85,
        "sub_section": "Prema (Alif)",
        "book_page": 88,
        "pdf_page": 597,
        "variants_note": "3-line sloka; app. 'अंधेरो (को)'",
        "lines_dev": [
            "पढ़ियो जंहिं पूरो, गुर गम अखरु प्रेम जो,",
            "मिटियो तंहिंजे मन मूं, अविद्या अंधेरो,",
            "सामी सो सूरो, जीती वेनो जग खे।",
        ],
        "lines_roman": [
            "paṛhiyo jaṁhiṁ pūro, gura gama akharu prema jo,",
            "miṭiyo taṁhiṁje mana mūṁ, avidyā aṁdhero,",
            "sāmī so sūro, jītī veno jaga khe.",
        ],
        "hi": [
            "जिसने गुरु-गम के द्वारा प्रेम का पूरा अक्षर पढ़ लिया,",
            "उसके मन से अविद्या का सारा अँधेरा छँट गया।",
            "सामी कहते हैं, वही सच्चा शूरवीर है जो पूरे जगत की माया को जीतकर बैठ गया!",
        ],
        "en": [
            "Who read love's full syllable through the Guru's secret,",
            "Watched ignorance's darkness drain cleanly off the mind.",
            "That brave warrior, says Saami, conquered the entire world right where they sit!",
        ],
        "poetic_hi": (
            "पढ़ा जिसने पूरा गुरु-गम प्रेम-अक्षर सार,\n"
            "मन से मिटा पल भर में अविद्या-अंधियार;\n"
            "वही सच्चा सूरमा है, सामी साफ़ बयान—\n"
            "जीत बैठा जग को, न कोई छूता अभिमान।"
        ),
        "poetic_en": (
            "Who read the Guru's full letter labeled love right through,\n"
            "Saw ignorance's darkness melt beneath the morning blue.\n"
            "Now that's a real warrior, says Saami, quiet and tall—\n"
            "Winning the whole wide world without a sword at all."
        ),
        "explanation_hi": "बिना तलवार की विजय: एक अक्षर पढ़ने वाला शूरवीर पूरे संसार के मोह को जीत लेता है।",
        "explanation_en": "No blade needed—read one syllable truly and watch the world yield quietly.",
    },
    {
        "uid": "saami_prema_alif_086",
        "sloka_num": 86,
        "orig_sloka_num": 86,
        "sub_section": "Prema (Alif)",
        "book_page": 88,
        "pdf_page": 597,
        "variants_note": "fn.1 आज़ाद (free); fn.2 पूरण; app. 'मुशकी कशकी (को)'",
        "lines_dev": [
            "मिली ख़लासी, बाणिया थिया बंधन खों,",
            "परची कियो जन प्रेम सां, अंतरमुख अभियासु,",
            "सही कियाऊं सम थी, चेतन चिद आकाशु,",
            "दई पदु निरासु, मुशकिल कशकनि कीनकी।",
        ],
        "lines_roman": [
            "milī khalāsī, bāṇiyā thiyā baṁdhana khoṁ,",
            "paracī kiyo jana prema sāṁ, aṁtaramukha abhiyāsu,",
            "sahī kiyāūṁ sama thī, cetana cida ākāśu,",
            "daī padu nirāsu, muśakila kaśakani kīnakī.",
        ],
        "hi": [
            "सारे बंधनों से उन्हें मुक्ति और आज़ादी मिल गई,",
            "जिन्होंने प्रेम सहित प्रसन्न मन से अंतरमुख अभ्यास किया।",
            "समभाव में स्थित होकर उन्होंने शुद्ध चिदाकाश को पहचान लिया—",
            "अब निस्पृह पद पा लेने पर कोई भी कठिन कशमकश उन्हें नहीं सताती!",
        ],
        "en": [
            "Complete release arrived—breaking free from every bond—",
            "For those who practiced turning inward gladly with love.",
            "Poised in equality, they recognized the luminous sky of awareness—",
            "Settled in desireless peace, no tangled strain touches them again!",
        ],
        "poetic_hi": (
            "पा गए आज़ादी-मुक्ति सब बंधन से पार,\n"
            "प्रेम संग अंतरमुख किया जिन अभ्यास अपार;\n"
            "सम हो जाना चेतन चिद-आकाश विशाल—\n"
            "निरास पद पा सामी छूटा हर जंजाल।"
        ),
        "poetic_en": (
            "Freedom broke every chain and flung the shutters wide,\n"
            "For those who turned attention warmly deep inside.\n"
            "Even-eyed, they woke as awareness' open sky—\n"
            "No tug-of-war can snag them once desires pass by."
        ),
        "explanation_hi": "'पदु निरासु'—आशा-निराशा के पार जाते ही जीवन की सारी कठिन रस्साकशी समाप्त हो जाती है।",
        "explanation_en": "Step into desireless calm and watch life's exhausting tug-of-war drop the rope.",
    },
    {
        "uid": "saami_prema_alif_087",
        "sloka_num": 87,
        "orig_sloka_num": 87,
        "sub_section": "Prema (Alif)",
        "book_page": 88,
        "pdf_page": 597,
        "variants_note": "3-line finale of Prema (Alif) before Prema (Be) on p.598; fn.1-2 आज़ाद / पूरण",
        "lines_dev": [
            "अनीथ अतक, रखनि कान अंदर में,",
            "पूरो अखरु प्रेम जो, पढ़ी थिया परपक,",
            "वेढ़ी सभ वरक, सामी चढ़िया सीर ते।",
        ],
        "lines_roman": [
            "anītha ataka, rakhani kāna aṁdara meṁ,",
            "pūro akharu prema jo, paṛhī thiyā parapaka,",
            "veṛhī sabha varaka, sāmī caṛhiyā sīra te.",
        ],
        "hi": [
            "वे भीतर किसी प्रकार की अटक या बाधा नहीं रखते;",
            "प्रेम का पूरा अक्षर पढ़कर वे पूरी तरह परिपक्व हो गए।",
            "किताबों के सभी पन्ने लपेटकर, सामी कहते हैं, वे अब सीधी धारा पर सवार हो गए!",
        ],
        "en": [
            "They keep not a single snag or barrier inside;",
            "Reading love's full syllable turned them thoroughly ripe.",
            "Rolling up every dusty page, says Saami, they climbed straight onto the flowing tide!",
        ],
        "poetic_hi": (
            "अंदर न रखें कोई अटक या रोक अनीथ,\n"
            "प्रेम-अक्षर पढ़ हो गए परिपक्व-पुनीत;\n"
            "सारे वरक लपेट सामी चढ़ बैठे धार—\n"
            "सहज बहे नदिया चले अपने घर पार।"
        ),
        "poetic_en": (
            "Not a single snag stays stuck inside a boundless chest,\n"
            "One full syllable of love ripened all the rest.\n"
            "Rolling up the stack of pages, says Saami, light and clear—\n"
            "They ride straight down the living river pulling harbor near."
        ),
        "explanation_hi": "प्रेम (अलिफ़) का समापन: पन्ने बंद करो और भीतर से बिना अटक धारा पर बह जाओ!",
        "explanation_en": "Closing Prema (Alif): fold the paper notes and ride the living current obstacle-free.",
    },
]
