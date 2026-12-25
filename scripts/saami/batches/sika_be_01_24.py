#!/usr/bin/env python3
"""Batch 5.8h: Sika (Be) #1-24 (san_0570.pdf pp.561-568, book pp.52-59, Part 2).

Note: print #22 (p.568) is an exact doublet of Sika (Alif) #57 (p.558),
omitted here and logged in Alif #57's variants_note.
Closes Chapter 15 'sika' COMPLETE at 89 verified slokas!
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "sika"
CHAPTER_UID = "saami_ang_15_sika"

CHAPTER_META_OVERRIDE: dict = {
    "title": "सिक (Sika — Spiritual Longing)",
    "theme": "प्रियतम की सच्ची तड़प, विरह की प्यास, लोक-लाज त्याग, गुरु-कृपा और अद्वैत मिलन के 89 प्रमाणित श्लोक।",
    "theme_en": "89 authenticated slokas on spiritual longing, yearning's ache, dropping social shame, Guru's grace, and non-dual union.",
    "source_ref": "san_0570 Part 2 (book pp.30-59, PDF pp.539-568): Sika (Alif) #1-65 (incl. dual #33a/#33b) & Sika (Be) #1-24 (#22 doublet omitted)",
    "commentary": (
        "Complete Sika ang from san_0570 Part 2 (pp.539-568): 66 proofed Alif slokas (two distinct slokas numbered 33) "
        "and 23 distinct Be slokas (print Be #22 noted as an exact doublet of Alif #57). Visually proofed from high-resolution "
        "scans with fresh original Hindi/English literal lines, Kabir-style poetic stanzas, and bilingual explanations."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_sika_be_001",
        "sloka_num": 67,
        "orig_sloka_num": 1,
        "sub_section": "Sika (Be)",
        "book_page": 52,
        "pdf_page": 561,
        "variants_note": "fn.1 होशियार (alert/aware); fn.2 भटकण (wandering)",
        "lines_dev": [
            "बिना सिक सज्जणु, कंहिं पातो कीनकी,",
            "साख ॾिनी सोधी सही, बिही पुरख बिहा,",
            "मिटियो जंहिंजे मन मूं, भुलाणो भवा,",
            "सदा पाकु पुरखु, सामी रहे सियाउ में।",
        ],
        "lines_roman": [
            "binā sika sajjaṇu, kaṁhiṁ pāto kīnakī,",
            "sākha ɗinī sodhī sahī, bihī purakha bihā,",
            "miṭiyo jaṁhiṁje mana mūṁ, bhulāṇo bhavā,",
            "sadā pāku purakhu, sāmī rahe siyāu meṁ.",
        ],
        "hi": [
            "तड़प के बिना किसी ने भी सज्जन-प्रियतम को नहीं पाया—",
            "सतगुरु और जाग्रत पुरुषों ने यही जाँची-परखी साक्षी दी है।",
            "जिसके मन से भटकन और भव का भ्रम मिट गया,",
            "वह पवित्र आत्मा, सामी कहते हैं, सदा शीतल शांति में निवास करती है!",
        ],
        "en": [
            "Nobody ever found the Beloved without true longing—",
            "Wise, awakened souls gave this tested, steady witness.",
            "From whose mind dizzy wandering has washed cleanly out,",
            "That pure spirit dwells forever in cool peace, says Saami!",
        ],
        "poetic_hi": (
            "बिन सिक साजन कभी किसी को मिला नाहीं,\n"
            "साखी दीनी जागे पुरुषों ने साँची ताहीं;\n"
            "जिसके मन से भटकन सारी धुलकर गई—\n"
            "सामी सदा पाक वह शीतल छाँव में रही।"
        ),
        "poetic_en": (
            "Without true longing no one meets the smiling Friend,\n"
            "Alert, awakened elders vouch this cleanly to the end.\n"
            "Whose mind has emptied wandering and foggy doubt away—\n"
            "Lives pure and cool inside calm shade, says Saami, day by day."
        ),
        "explanation_hi": "'सोधी सही साख'—अंदाज़े से नहीं, बल्कि जागृत संतों के अनुभव से तपा-परखा सत्य।",
        "explanation_en": "Not guesswork—a witness statement tested and stamped by wide-awake lives.",
    },
    {
        "uid": "saami_sika_be_002",
        "sloka_num": 68,
        "orig_sloka_num": 2,
        "sub_section": "Sika (Be)",
        "book_page": 52,
        "pdf_page": 561,
        "variants_note": "Part 2 Sika (Be) #2",
        "lines_dev": [
            "बिना समुझ सिदक, पदु परापति न थिए,",
            "वञी पउ तनिन खों, जन खे सची सिक,",
            "मूरत महबूबनि जी, हरदम ॾिसनि हिक,",
            "बिया सभ चिनि चक, मूरख जी भरम री।",
        ],
        "lines_roman": [
            "binā samujha sidaka, padu parāpati na thie,",
            "vañī pau tanina khoṁ, jana khe sacī sika,",
            "mūrata mahabūbani jī, haradama ɗisani hika,",
            "biyā sabha cini caka, mūrakha jī bharama rī.",
        ],
        "hi": [
            "समझ और सच्ची निष्ठा (सिदक़) के बिना परम पद की प्राप्ति नहीं होती;",
            "जाकर उन्हीं की शरण में गिर जिनके भीतर सच्ची तड़प है।",
            "वे हर पल केवल एक ही प्रियतम की मूरत देखते हैं—",
            "बाक़ी सब तो मूर्खों के भरम के कीचड़ में उलझे रह जाते हैं!",
        ],
        "en": [
            "Without understanding and honesty, the Goal is never won;",
            "Go bow before those souls who hold genuine longing.",
            "Every breath they behold the Beloved's single Image—",
            "While all others grope lost in the mud of foolish doubt!",
        ],
        "poetic_hi": (
            "समझ और सिदक़ बिना वह पद मिले नाहीं,\n"
            "जाकर शरण पड़ उनकी जिन सच्ची सिक पाहीं;\n"
            "हर दम इक महबूब की मूरत देखें साफ़—\n"
            "बाक़ी मूरख भरम-कीच में उलझें बे-साफ़।"
        ),
        "poetic_en": (
            "Without clear wit and honesty, no crown drops in your lap,\n"
            "Go kneel beside the yearning hearts who threw away the map.\n"
            "Every pulse reveals one Face, unwavering and bright—\n"
            "While foolish crowds splash through the mud of doubt without a light."
        ),
        "explanation_hi": "'समुझ सिदक'—अंधी भावुकता नहीं, समझ और ईमानदारी मिलकर ही सच्ची तड़प को पक्का बनाते हैं।",
        "explanation_en": "Add clear judgment and honesty to longing, and the feet stay firmly out of the mud.",
    },
    {
        "uid": "saami_sika_be_003",
        "sloka_num": 69,
        "orig_sloka_num": 3,
        "sub_section": "Sika (Be)",
        "book_page": 52,
        "pdf_page": 561,
        "variants_note": "fn.3 दरपणु = आरसी (mirror)",
        "lines_dev": [
            "सिक री सफाई, अचे न दिल दरपण खे,",
            "पुछी ॾिसु प्रेमिन खों, जनी लिव लाई,",
            "मूरत महबूबनि जी, अनीथ में आई,",
            "सामी सदाई, माणिन दुर दरस जा।",
        ],
        "lines_roman": [
            "sika rī saphāī, ace na dila darapaṇa khe,",
            "puchī ɗisu premina khoṁ, janī liva lāī,",
            "mūrata mahabūbani jī, anītha meṁ āī,",
            "sāmī sadāī, māṇina dura darasa jā.",
        ],
        "hi": [
            "तड़प के बिना हृदय के दर्पण पर कभी स्वच्छता नहीं आती;",
            "ज़रा उन प्रेमियों से पूछकर देख जिन्होंने सच्ची लौ लगाई है।",
            "उनके असीम अंतःकरण में प्रियतम की मूरत उतर आई है—",
            "और सामी कहते हैं, वे सदा दर्शन के अमूल्य मोती भोगते हैं!",
        ],
        "en": [
            "Without longing, the mirror of the heart never grows spotless;",
            "Go ask the lovers who fixed steady focus within.",
            "Into their boundless interior stepped the Beloved's Image—",
            "And forever, says Saami, they relish the pearls of vision!",
        ],
        "poetic_hi": (
            "सिक बिन साफ़ न होवे दिल का यह दरपण,\n"
            "पूछो प्रेमियों से जिनने लिव से किया अरपण;\n"
            "अनीथ में उतरी मूरत महबूबन की ख़ास—\n"
            "माणें मोती दरस के सामी सदा ही पास।"
        ),
        "poetic_en": (
            "Without real ache, no rag wipes clean the mirror of the breast,\n"
            "Just ask the lovers whose wild focus settled into rest.\n"
            "Into their open vastness stepped the Beloved's smiling grace—\n"
            "Harvesting pearls of vision, says Saami, in every place."
        ),
        "explanation_hi": "'दिल दरपण'—तड़प ही वह साफ़ मलमल है जिससे हृदय का दर्पण चमकता है।",
        "explanation_en": "Longing acts as polishing cloth for the mirror of the heart.",
    },
    {
        "uid": "saami_sika_be_004",
        "sloka_num": 70,
        "orig_sloka_num": 4,
        "sub_section": "Sika (Be)",
        "book_page": 53,
        "pdf_page": 562,
        "variants_note": "fn.1 आसान (easy)",
        "lines_dev": [
            "सची सिक आणे, तॾी सागरु तरणु सुगमु थियो,",
            "कियाईं कलिपत कूड़ जी, सारी सफाई,",
            "चिंता रही न चित में, पांहिंजी पराई,",
            "बाणिया चई बियाई, मेटियाईं मन मूं।",
        ],
        "lines_roman": [
            "sacī sika āṇe, taɗī sāgaru taraṇu sugamu thiyo,",
            "kiyāīṁ kalipata kūṛa jī, sārī saphāī,",
            "ciṁtā rahī na cita meṁ, pāṁhiṁjī parāī,",
            "bāṇiyā caī biyāī, meṭiyāīṁ mana mūṁ.",
        ],
        "hi": [
            "जब भीतर सच्ची तड़प आ गई, तभी भव-सागर पार करना सरल हो गया;",
            "उसने झूठी कल्पनाओं की पूरी तरह सफ़ाई कर दी।",
            "चित्त में न अपने की चिंता रही न पराए की—",
            "और मन के भीतर से द्वैत की सारी भावना हमेशा के लिए मिटा दी!",
        ],
        "en": [
            "Once genuine longing entered, crossing the ocean turned effortless;",
            "It swept away every false fantasy completely clean.",
            "No fret stayed left about 'my own' or 'someone else's'—",
            "Erasing all duality right out of the mind!",
        ],
        "poetic_hi": (
            "सच्ची सिक आई जब, सागर तरना आसान,\n"
            "कलिपत कूड़ की पूरी कर दी सफ़ाई जान;\n"
            "अपने-पराए की चिंता चित्त से गई छूट—\n"
            "मन से द्वैत मिटा सामी, बँधन गए टूट।"
        ),
        "poetic_en": (
            "Once genuine longing came indoors, the ocean lost its roar,\n"
            "Every fake daydream swept cleanly out across the floor.\n"
            "No panic left for 'mine' or 'theirs' inside the open mind—\n"
            "All splitting walls dissolved away and peace stayed close behind."
        ),
        "explanation_hi": "'पराई' और 'पांहिंजी'—अपने-पराए की चिंता मिटे बिना मन की सफ़ाई अधूरी रहती है।",
        "explanation_en": "Real housecleaning sweeps away anxiety over both 'mine' and 'everyone else's.'",
    },
    {
        "uid": "saami_sika_be_005",
        "sloka_num": 71,
        "orig_sloka_num": 5,
        "sub_section": "Sika (Be)",
        "book_page": 53,
        "pdf_page": 562,
        "variants_note": "Part 2 Sika (Be) #5",
        "lines_dev": [
            "सची सिक आणे, तॾी सागरु तरणु सुगमु थियो,",
            "ईअं चवनि था अनीथ, साधू सदाई,",
            "पाणु वराए पाण सां, जनी लिव लाई,",
            "बालिण सभु बियाई, मेटी वेना मन मूं।",
        ],
        "lines_roman": [
            "sacī sika āṇe, taɗī sāgaru taraṇu sugamu thiyo,",
            "īaṁ cavani thā anītha, sādhū sadāī,",
            "pāṇu varāe pāṇa sāṁ, janī liva lāī,",
            "bāliṇa sabhu biyāī, meṭī venā mana mūṁ.",
        ],
        "hi": [
            "सच्ची तड़प आने पर ही संसार-सागर तैरना सहज हो गया—",
            "असीम साधुजन सदा से यही बात कहते आए हैं।",
            "जिन्होंने अपने आपको अपने ही मूल स्वरूप से जोड़कर लौ लगाई,",
            "उन्होंने बचपन जैसी सब द्वैत-भावनाएँ मन से मिटा डालीं!",
        ],
        "en": [
            "Only when true longing arrived did the ocean grow easy to cross—",
            "So boundless saints have spoken steadily forever.",
            "Uniting self cleanly with Self through quiet focus,",
            "They wiped all childish duality straight out of the mind!",
        ],
        "poetic_hi": (
            "सच्ची सिक आई जब, सागर तरना सहज हुआ,\n"
            "कहें अनीथ साधु सदा यही सत्य बड़ा;\n"
            "आपे संग आप जोड़ के जिन्होंने लौ लगाई—\n"
            "मन से सारी दुबिधा की धूल मिटाई।"
        ),
        "poetic_en": (
            "True longing turns the roaring sea into a shallow ford,\n"
            "So boundless saints repeat the fact across the ages poured.\n"
            "Uniting self right back to Self through steady inner sight—\n"
            "All childish splits dissolve inside unbroken quiet light."
        ),
        "explanation_hi": "'पाणु वराए पाण सां'—अपना मिलन किसी दूर के व्यक्ति से नहीं, स्वयं अपने ही स्वरूप से है।",
        "explanation_en": "The ultimate wedding matches you with your own deepest Self.",
    },
    {
        "uid": "saami_sika_be_006",
        "sloka_num": 72,
        "orig_sloka_num": 6,
        "sub_section": "Sika (Be)",
        "book_page": 53,
        "pdf_page": 562,
        "variants_note": "Part 2 Sika (Be) #6",
        "lines_dev": [
            "जन खे सिक सची, से पाणहीं पधिरा,",
            "काया, माया, कुल में, मरनि कीन बची,",
            "सटी विधाऊं सिर तों, कलिपत पंड कची,",
            "रहिया रंगि रची, सामी सुपिरिन जे।",
        ],
        "lines_roman": [
            "jana khe sika sacī, se pāṇahīṁ padhirā,",
            "kāyā, māyā, kula meṁ, marani kīna bacī,",
            "saṭī vidhāūṁ sira toṁ, kalipata paṁḍa kacī,",
            "rahiyā raṁgi racī, sāmī supirina je.",
        ],
        "hi": [
            "सच्ची तड़प वाले साधक स्वयं ही उजले होकर प्रकट हो जाते हैं;",
            "वे काया, माया और कुल के चक्कर में फँसकर अधूरे नहीं मरते।",
            "उन्होंने कल्पनाओं की कच्ची भारी गठरी अपने सिर से उतार फेंकी,",
            "और सामी कहते हैं, सदा प्रियतम के आनंद-रंग में रचे-बसे रहते हैं!",
        ],
        "en": [
            "Hearts lit with real longing shine brightly on their own;",
            "Refusing to waste away trapped inside body, wealth, or lineage.",
            "Tossing the shabby sack of illusions right off their heads,",
            "They dwell dyed fast in the Beloved's color, says Saami!",
        ],
        "poetic_hi": (
            "सच्ची सिक वाले आपे उजागर होवें,\n"
            "काया-माया-कुल में न व्यर्थ ही सोवें;\n"
            "सिर से फेंकी उतार कच्ची कलिप की पंड—\n"
            "सामी रचे रंग में प्रियतम के अखंड।"
        ),
        "poetic_en": (
            "True longing brings a brightness no veil can long subdue,\n"
            "Refusing death inside the cage of cash, clan, or review.\n"
            "Hurling the shoddy sack of dreams straight off a tired crown—\n"
            "Steeped deep in the Beloved's hue, says Saami, settled down."
        ),
        "explanation_hi": "'कलिपत पंड कची'—हमारी अधिकांश चिंताओं की गठरी कच्चे काग़ज़ जैसी हल्की है, उसे बस सिर से उतारकर फेंकना है।",
        "explanation_en": "Most worries weigh nothing real—dump the soggy sack of fantasy and stand tall.",
    },
    {
        "uid": "saami_sika_be_007",
        "sloka_num": 73,
        "orig_sloka_num": 7,
        "sub_section": "Sika (Be)",
        "book_page": 54,
        "pdf_page": 563,
        "variants_note": "Part 2 Sika (Be) #7",
        "lines_dev": [
            "सिक वारो कीन लिके, सूरज जां संसार में,",
            "जंहिं सिखिया दाति गुरूअ जी, बधी गंडि चकी,",
            "वेनो अनीथ तखत ते, दुशमन सभ धकी,",
            "सामी सिक सिके, पूरण ॼाणी पिउ जी।",
        ],
        "lines_roman": [
            "sika vāro kīna like, sūraja jāṁ saṁsāra meṁ,",
            "jaṁhiṁ sikhiyā dāti gurūa jī, badhī gaṁḍi cakī,",
            "veno anītha takhata te, duśamana sabha dhakī,",
            "sāmī sika sike, pūraṇa ñāṇī piu jī.",
        ],
        "hi": [
            "सच्ची तड़प वाला सूर्य की तरह संसार में छिप नहीं सकता,",
            "जिसने गुरु-कृपा की शिक्षा को कसकर गाँठ में बाँध लिया हो।",
            "सभी भीतरी दुश्मनों को बाहर धकेल वह असीम तख़्त पर विराजता है,",
            "और सामी कहते हैं, पूर्ण प्रियतम को पहचान सदा उसी की तड़प में रहता है!",
        ],
        "en": [
            "A longing seeker shines unmistakable as sun across the world,",
            "Having knotted the Guru's generous teaching securely inside.",
            "Shoving every inner foe outside, they sit upon the Boundless throne—",
            "Longing happily, says Saami, knowing the Beloved Whole!",
        ],
        "poetic_hi": (
            "सूरज ज्यों सिक वाला छिपे न संसार,\n"
            "गुरु की दात बाँधी गाँठ सँभाली बार-बार;\n"
            "दुश्मन सारे धकेल बैठा अनीथ के तख़्त—\n"
            "सामी पूरण पिव जान सिक में रहे मस्त।"
        ),
        "poetic_en": (
            "You cannot dim a longing heart—it burns like midday sun,\n"
            "Knotting fast the Guru's gift till every doubt is done.\n"
            "Pushing inner foes outside, it claims the Boundless chair—\n"
            "Still yearning sweetly, says Saami, knowing Whole is there."
        ),
        "explanation_hi": "सभी आंतरिक शत्रु बाहर होते ही आत्मा का असीम सिंहासन स्वयं खाली मिल जाता है।",
        "explanation_en": "Clear inner saboteurs off the floor and discover the boundless throne was always yours.",
    },
    {
        "uid": "saami_sika_be_008",
        "sloka_num": 74,
        "orig_sloka_num": 8,
        "sub_section": "Sika (Be)",
        "book_page": 54,
        "pdf_page": 563,
        "variants_note": "fn.1 लिव, ध्यान (gaze/focus); dancing like Narada",
        "lines_dev": [
            "जन खे सिक सची, से पाणहीं पधिरा,",
            "काया, माया, कुल में, मरनि कीन बची,",
            "लिव करनि नारद जां, नाना भाउ नची,",
            "रहिया रंगि रची, सामी सुपिरिन जे।",
        ],
        "lines_roman": [
            "jana khe sika sacī, se pāṇahīṁ padhirā,",
            "kāyā, māyā, kula meṁ, marani kīna bacī,",
            "liva karani nārada jāṁ, nānā bhāu nacī,",
            "rahiyā raṁgi racī, sāmī supirina je.",
        ],
        "hi": [
            "सच्ची तड़प वाले जन स्वयं ही जगत में प्रकाशमान हो जाते हैं;",
            "वे काया, माया और कुल के बंधनों में फँसकर नहीं रहते।",
            "वे नारद मुनि की तरह विविध प्रेम-भावों में नाचते हुए लौ लगाते हैं,",
            "और सामी कहते हैं, सदा प्रियतम के रंग में रचे रहते हैं!",
        ],
        "en": [
            "True lovers stand bright and unmistakable by themselves;",
            "Untrapped in dying over body, wealth, or family pride.",
            "Like Narada dancing through varied moods of love in deep absorption—",
            "They live dyed wholly in the Beloved's joy, says Saami!",
        ],
        "poetic_hi": (
            "सच्ची सिक वाले आपे उजागर होवें,\n"
            "काया-माया-कुल में न मर के खोवें;\n"
            "नारद ज्यों नाना भाव नाच के लगावें लौ—\n"
            "सामी रचे रंग में प्रियतम के सब ठौ।"
        ),
        "poetic_en": (
            "Real lovers radiate their glow without a painted sign,\n"
            "Too wide awake to wilt inside cash, flesh, or family line.\n"
            "Dancing like ecstatic Narada through every joyful mood—\n"
            "They wear the Beloved's vivid hue in endless gratitude."
        ),
        "explanation_hi": "'नारद जां नाना भाउ नची'—अद्वैत और प्रेम में कोई विरोध नहीं; ज्ञान भी कभी-कभी नारद की तरह नाच उठता है!",
        "explanation_en": "Non-duality doesn't forbid dancing—even wisdom occasionally spins like Narada in love.",
    },
    {
        "uid": "saami_sika_be_009",
        "sloka_num": 75,
        "orig_sloka_num": 9,
        "sub_section": "Sika (Be)",
        "book_page": 54,
        "pdf_page": 563,
        "variants_note": "Part 2 Sika (Be) #9",
        "lines_dev": [
            "जन खे सिक सची, से पाणहीं पधिरा,",
            "काया, माया, कुल में, मरनि कीन बची,",
            "सुपने जे संसार जी, ॼाणी कलिप कची,",
            "रहिया रंगि रची, सामी सुपिरिन जे।",
        ],
        "lines_roman": [
            "jana khe sika sacī, se pāṇahīṁ padhirā,",
            "kāyā, māyā, kula meṁ, marani kīna bacī,",
            "supane je saṁsāra jī, ñāṇī kalipa kacī,",
            "rahiyā raṁgi racī, sāmī supirina je.",
        ],
        "hi": [
            "सच्ची तड़प वाले साधक स्वयं ही उजागर हो जाते हैं;",
            "वे काया, माया और कुल के चक्करों में उलझकर नहीं मरते।",
            "वे इस स्वप्न-संसार की सारी कल्पनाओं को कच्चा-पोला जान लेते हैं,",
            "और सामी कहते हैं, सदा प्रियतम के रंग में रचे रहते हैं!",
        ],
        "en": [
            "Those filled with real longing shine brightly on their own;",
            "Never trapped in dying over flesh, property, or clan.",
            "Knowing every dream-world scheme to be hollow and brittle—",
            "They dwell dyed fast in the Beloved's color, says Saami!",
        ],
        "poetic_hi": (
            "सच्ची सिक वाले आपे चमकत रहें,\n"
            "काया-माया-कुल बीच कभी न मरें;\n"
            "सुपने के संसार को कच्चा जान तज दिया—\n"
            "सामी सुपिरिन रंग में सदा रच के जिया।"
        ),
        "poetic_en": (
            "Genuine longing needs no stage—it lights itself awake,\n"
            "Free of body, bankbook, clan, and every brittle stake.\n"
            "Seeing this dream bazaar as cardboard taped up thin—\n"
            "Steeped deep in the Beloved's hue, says Saami, calm within."
        ),
        "explanation_hi": "'सुपने जे संसार जी कलिप कची'—स्वप्न के महल को कच्चा मान लेते ही उसका सारा भय उतर जाता है।",
        "explanation_en": "Spot the cardboard seams on a dream palace, and its threats stop looking serious.",
    },
    {
        "uid": "saami_sika_be_010",
        "sloka_num": 76,
        "orig_sloka_num": 10,
        "sub_section": "Sika (Be)",
        "book_page": 55,
        "pdf_page": 564,
        "variants_note": "Part 2 Sika (Be) #10; bold climbing the gallows / unveiling the curtain",
        "lines_dev": [
            "तोखे जे आहे, सची सिक पिरिन जी,",
            "त छॾी लोक लाजा खे, पउ पधिर काहे,",
            "सामी चढ़ु सूरीअ ते, फुरनी री फाहे,",
            "पटु परदो लाहे, परतखु ॾिसु पूरण खे।",
        ],
        "lines_roman": [
            "tokhe je āhe, sacī sika pirina jī,",
            "ta chaɗī loka lājā khe, pau padhira kāhe,",
            "sāmī caṛhu sūrīa te, phuranī rī phāhe,",
            "paṭu parado lāhe, paratakhu ɗisu pūraṇa khe.",
        ],
        "hi": [
            "यदि तुझे सचमुच अपने प्रियतम की सच्ची तड़प है,",
            "तो लोक-लाज छोड़कर खुलकर सीधे मैदान में उतर आ!",
            "सामी कहते हैं, संकोच की चिंता त्यागकर प्रेम के सूली-मंच पर निडर चढ़ जा—",
            "और परदा-घूँघट उतारकर पूर्ण प्रभु के प्रत्यक्ष दर्शन कर ले!",
        ],
        "en": [
            "If genuine longing for the Beloved burns inside you,",
            "Drop social shame and step cleanly out onto open ground!",
            "Climb the gallows fearlessly without hesitation, says Saami—",
            "Lift off the veil and look the Full One straight in the face!",
        ],
        "poetic_hi": (
            "जो तुझे है साँची सिक अपने प्रीतम यार,\n"
            "छोड़ लोक-लाजा उतर आ खुले मैदान पार;\n"
            "बिन झिझक चढ़ सूली पे सामी रख के दम—\n"
            "परदा उतार देख ले प्रत्यक्ष पूरण परम।"
        ),
        "poetic_en": (
            "If honest longing for the Friend really lights your breast,\n"
            "Drop public shame and walk right out where bold hearts pass the test.\n"
            "Climb up the stake without a blink, says Saami, fierce and free—\n"
            "Rip off the veil and face the Whole in plain reality."
        ),
        "explanation_hi": "'चढ़ु सूरीअ ते, पटु परदो लाहे'—मंसूर और मीरा जैसा निर्भीक प्रेम: जब परदा गिरेगा तो सूली भी सिंहासन बन जाती है।",
        "explanation_en": "Echoing Mansur and Mirabai: toss shame aside, peel back the veil, and look truth in the eye.",
    },
    {
        "uid": "saami_sika_be_011",
        "sloka_num": 77,
        "orig_sloka_num": 11,
        "sub_section": "Sika (Be)",
        "book_page": 55,
        "pdf_page": 564,
        "variants_note": "Part 2 Sika (Be) #11",
        "lines_dev": [
            "सिक करे सोंहें, आशिक हलिया अजीब ॾे,",
            "सामी ॾिनाईं साध संग, अनीथ अगोहें,",
            "पाई वेना पद में, दरसन जी दोहें,",
            "तनि में तोहें तोहें, सथ कनि सामी चए।",
        ],
        "lines_roman": [
            "sika kare soṁheṁ, āśika haliyā ajība ɗe,",
            "sāmī ɗināīṁ sādha saṁga, anītha agoheṁ,",
            "pāī venā pada meṁ, darasana jī doheṁ,",
            "tani meṁ toheṁ toheṁ, satha kani sāmī cae.",
        ],
        "hi": [
            "सच्ची तड़प को मार्गदर्शक बनाकर प्रेमी-आशिक़ उस अद्भुत प्रभु की ओर चल पड़े;",
            "सामी कहते हैं, संतों की संगत ने उन्हें वह असीम अगुवाई दे दी।",
            "वे दर्शन के सुख-पद में आसीन होकर,",
            "अपने तन-मन में केवल 'तू ही तू' की अखंड संगत मनाते हैं!",
        ],
        "en": [
            "With longing as their guide, the lovers marched toward the Wondrous One;",
            "Good company lent them boundless direction, says Saami.",
            "Settling safely in the seat of joyful vision,",
            "They celebrate 'You alone, You alone' right inside their being!",
        ],
        "poetic_hi": (
            "सिक को अगुआ कर आशिक चले अजीब की ओर,\n"
            "सामी साध-संगति ने दी अनीथ राह की डोर;\n"
            "दरस के पद में आ बैठकर, हर दम यही पुकार—\n"
            "तन में 'तू ही तू' की सथ, छूटा सब संसार।"
        ),
        "poetic_en": (
            "With longing walking out ahead, lovers march toward the Height,\n"
            "Good company lends boundless maps to navigate the night.\n"
            "Seated at last where vision greets each breath without a cue—\n"
            "Every cell keeps chorus chanting, 'Only You, just You.'"
        ),
        "explanation_hi": "'तोहें तोहें'—यात्रा 'मैं' से शुरू होती है और 'तू ही तू' के आनंद में पूर्ण होती है।",
        "explanation_en": "Every pilgrimage begins saying 'I' and finishes singing 'Only You.'",
    },
    {
        "uid": "saami_sika_be_012",
        "sloka_num": 78,
        "orig_sloka_num": 12,
        "sub_section": "Sika (Be)",
        "book_page": 55,
        "pdf_page": 564,
        "variants_note": "fn.1 निर्मल, साफ़ (pure); fn.2 धीरज (patience)",
        "lines_dev": [
            "सुकी सदु करे, नारि निमाणी विरहणी,",
            "तुंहींजी सिक अलग कियो, भरी थिअ न भरे,",
            "पुछे पांधिड़िन खों, रुआं रत भरे,",
            "सघां न धीरु धरे, सथ मिलु सामी चए।",
        ],
        "lines_roman": [
            "sukī sadu kare, nāri nimāṇī virahaṇī,",
            "tuṁhīṁjī sika alaga kiyo, bharī thia na bhare,",
            "puche pāṁdhiṛina khoṁ, ruāṁ rata bhare,",
            "saghāṁ na dhīru dhare, satha milu sāmī cae.",
        ],
        "hi": [
            "विरह में सूखती हुई यह विनम्र स्त्री पुकार लगा रही है:",
            "तेरी तड़प ने मुझे सबसे अलग कर दिया है—भरी महफ़िल भी अब मुझे नहीं भाती।",
            "राहगीरों से पूछ-पूछकर मेरी आँखें आँसुओं-रक्त से भर आई हैं;",
            "अब मैं धैर्य नहीं धर सकती—सामी कहते हैं, जल्दी आकर मिल लो!",
        ],
        "en": [
            "Wasted thin in separation, this humble bride cries out:",
            "Your longing parted me from all; even full crowds feel empty now.",
            "Asking every traveler along the road, I weep tears heavy as blood—",
            "I can hold patience no longer; come meet me swiftly, says Saami!",
        ],
        "poetic_hi": (
            "सूख के सद करे दीन विरहणी नार,\n"
            "तेरी सिक ने किया अलग, न भावे संसार;\n"
            "राहियों से पूछ-पूछ रोऊँ आँसू रत भरे—\n"
            "धीर अब धरा न जाए, सामी मिल आ परे!"
        ),
        "poetic_en": (
            "Grown thin with waiting, this small bride sends up a pleading cry:\n"
            "Your longing cut me off from crowds; full rooms feel bleak and dry.\n"
            "I stop each passing traveler and weep till sight grows red—\n"
            "Patience broke its tether now; come swiftly home instead."
        ),
        "explanation_hi": "भरी महफ़िल में भी विरहणी का अकेलापन—जहाँ प्रियतम नहीं, वहाँ सारी भीड़ सूनी लगती है।",
        "explanation_en": "Packed rooms turn desolate when the one face you ache for is missing.",
    },
    {
        "uid": "saami_sika_be_013",
        "sloka_num": 79,
        "orig_sloka_num": 13,
        "sub_section": "Sika (Be)",
        "book_page": 56,
        "pdf_page": 565,
        "variants_note": "Part 2 Sika (Be) #13",
        "lines_dev": [
            "मोहणा मुंहींजो मनु, तुंहींजी सिक सोघो कियो,",
            "लिव अनू मंझि लगी रहे, तके तड़फे तनु,",
            "अची पधारि सदु करे, सही सभु वचनु,",
            "दुखीय खे दरसनु, सथ ॾे सामी चए।",
        ],
        "lines_roman": [
            "mohaṇā muṁhīṁjo manu, tuṁhīṁjī sika sogho kiyo,",
            "liva anū maṁjhi lagī rahe, take taṛaphe tanu,",
            "acī padhāri sadu kare, sahī sabhu vacanu,",
            "dukhīya khe darasanu, satha ɗe sāmī cae.",
        ],
        "hi": [
            "हे मनमोहन! तेरी तड़प ने मेरे मन को पूरी तरह जकड़कर बाँध लिया है;",
            "भीतर उसी एक की लौ लगी है और यह तन उसी प्यास में तड़पता रहता है।",
            "अपने सत्य वचन निभाकर पधारो और मेरी पुकार सुनो—",
            "सामी कहते हैं, इस दुखियारी को अब अपना प्रत्यक्ष दर्शन प्रदान करो!",
        ],
        "en": [
            "O Charming One, longing for You has captured my mind completely;",
            "An inward focus stays lit while this body aches and trembles.",
            "Honor Your truthful word, step forward at my call—",
            "And grant vision's refuge to this aching heart, says Saami!",
        ],
        "poetic_hi": (
            "मनमोहन मेरा मन तेरी सिक ने बाँध लिया,\n"
            "भीतर लगी है लौ, तन-प्राण तड़प जिया;\n"
            "सच्चा वचन निभा के आओ सुन मेरी पुकार—\n"
            "दुखिया को दरस दो सामी, मिटे दुख अपार।"
        ),
        "poetic_en": (
            "O Charming Friend, Your longing caught and tied my wandering mind,\n"
            "A steady flame stays humming while the body aches behind.\n"
            "Keep Your true promise, step inside and answer this soft plea—\n"
            "Show Your face to sorrow now, says Saami, set me free."
        ),
        "explanation_hi": "प्रियतम को उसी के वचन की याद दिलाती सीधी, आर्त भक्ति-पुकार।",
        "explanation_en": "A gentle reminder straight to the Beloved: honor Your word and walk through the door.",
    },
    {
        "uid": "saami_sika_be_014",
        "sloka_num": 80,
        "orig_sloka_num": 14,
        "sub_section": "Sika (Be)",
        "book_page": 56,
        "pdf_page": 565,
        "variants_note": "fn.1 तंग (restless/longing); chakor-moon longing image",
        "lines_dev": [
            "सज्जण सूर छिया, वञु न विछोड़ी जां,",
            "तुंहींजी सिक अंदर में, चीका अनेक किया,",
            "सामी चए चकोर जां, सुकी नैण रहिया,",
            "कॾी करे दया, दरसनु ॾिंदे दास खे।",
        ],
        "lines_roman": [
            "sajjaṇa sūra chiyā, vañu na vichoṛī jāṁ,",
            "tuṁhīṁjī sika aṁdara meṁ, cīkā aneka kiyā,",
            "sāmī cae cakora jāṁ, sukī naiṇa rahiyā,",
            "kaɗī kare dayā, darasanu ɗiṁde dāsa khe.",
        ],
        "hi": [
            "हे प्रियतम! विरह की पीड़ाएँ सिर पर छा गई हैं—मुझे छोड़कर मत जाओ!",
            "तुम्हारी तड़प ने मेरे भीतर अनेक करूण पुकारें जगा दी हैं।",
            "सामी कहते हैं, चकोर पक्षी की तरह मेरी आँखें निहारते-निहारते सूख गई हैं—",
            "आख़िर कब दया करके अपने इस दास को दर्शन दोगे?",
        ],
        "en": [
            "Heavy pangs have gathered, Beloved—do not leave me in separation!",
            "Longing for You raises countless silent cries inside my breast.",
            "Like the chakor bird gazing at the moon, my eyes have dried out, says Saami—",
            "When will mercy bend to grant Your servant vision?",
        ],
        "poetic_hi": (
            "साजन विरह के शूल छा गए, छोड़ के मत जाओ,\n"
            "भीतर उठीं पुकारें अनगिनत, अब तो दया दिखाओ;\n"
            "चकोर ज्यों सूख गए नैन निहारत आस—\n"
            "सामी दरस दोगे कब इस तरसते दास?"
        ),
        "poetic_en": (
            "Sharp thorns of exile crowd around—Beloved, please don't part,\n"
            "A hundred silent cries rise up inside this burning heart.\n"
            "Like the chakor watching moons, these eyes ran dry and sore—\n"
            "When will kindness open up Your servant's long-shut door?"
        ),
        "explanation_hi": "चकोर और चंद्रमा की क्लासिक उपमा—जहाँ आँखें पलक झपकाना भूलकर सूखने लगती हैं।",
        "explanation_en": "Like the moon-struck chakor bird, longing stares upward until its eyes turn dry.",
    },
    {
        "uid": "saami_sika_be_015",
        "sloka_num": 81,
        "orig_sloka_num": 15,
        "sub_section": "Sika (Be)",
        "book_page": 56,
        "pdf_page": 565,
        "variants_note": "Part 2 Sika (Be) #15",
        "lines_dev": [
            "वेनी वंझि कूड़ी, सज्जण सिक अंदर में,",
            "ॾेई दिलासो दिलबरे, नियाईं निहोड़ि,",
            "अची ॾिसु दुखीय खे, महरूं मुंहु मोड़ी,",
            "छॾिजां न छोड़ी, सामी चए भव भीड़ में।",
        ],
        "lines_roman": [
            "venī vaṁjhi kūṛī, sajjaṇa sika aṁdara meṁ,",
            "ɗeī dilāso dilabare, niyāīṁ nihoṛi,",
            "acī ɗisu dukhīya khe, maharūṁ muṁhu moṛī,",
            "chaɗijāṁ na choṛī, sāmī cae bhava bhīṛa meṁ.",
        ],
        "hi": [
            "तेरी तड़प के बीच यह बाहरी दुनिया तो बिल्कुल झूठी और फीकी पड़ गई, हे साजन;",
            "दिलबर ने मीठा दिलासा देकर मानो मेरे मन को चुरा लिया।",
            "अब कृपा करके मुँह मोड़े बिना इस दुखिया को आकर देख लो—",
            "सामी कहते हैं, भवसागर की इस भारी भीड़ में मुझे अकेला मत छोड़ो!",
        ],
        "en": [
            "Against longing for You inside, the outer world feels false and pale;",
            "With gentle comfort You won this heart completely, Beloved.",
            "Come look on this aching soul kindly without turning away—",
            "Do not leave me stranded in this world's crush, says Saami!",
        ],
        "poetic_hi": (
            "झूठी लगती दुनिया सारी, भीतर साजन तेरी सिक,\n"
            "दिलबर ने दिलासा दे जीत लिया मन इक;\n"
            "आकर देखो दुखिया को, महर से मुँह न मोड़—\n"
            "भव की भीड़ बीच सामी मत जाइयो छोड़।"
        ),
        "poetic_en": (
            "This outer town rings hollow next to longing for You here,\n"
            "Your gentle promise won this heart and drew it fiercely near.\n"
            "Turn back with mercy toward the bruised—don't look the other way,\n"
            "Don't abandon me amid the traffic of the day."
        ),
        "explanation_hi": "भक्त का कोमल भरोसा: जब तूने पहले दिलासा देकर अपनाया है तो भीड़ में अकेला कैसे छोड़ सकता है?",
        "explanation_en": "Tender reasoning with God: once You promised kindness, You can't leave me in the rush.",
    },
    {
        "uid": "saami_sika_be_016",
        "sloka_num": 82,
        "orig_sloka_num": 16,
        "sub_section": "Sika (Be)",
        "book_page": 57,
        "pdf_page": 566,
        "variants_note": "Part 2 Sika (Be) #16; 'cit-cor' (heart-thief)",
        "lines_dev": [
            "ॾाढी लाईए लोर, जानी मुंहींजे जीअ खे,",
            "सटियिमि सुख संसार जा, तो तों घोरी घोर,",
            "अठई वहिंदी निंद में, ओरियां तुंहींजी ओर,",
            "अची मिलु चितु चोर, सथ थी सामी चए।",
        ],
        "lines_roman": [
            "ɗāḍhī lāīe lora, jānī muṁhīṁje jīa khe,",
            "saṭiyimi sukha saṁsāra jā, to toṁ ghorī ghora,",
            "aṭhaī vahiṁdī niṁda meṁ, oriyāṁ tuṁhīṁjī ora,",
            "acī milu citu cora, satha thī sāmī cae.",
        ],
        "hi": [
            "हे प्रियतम! तूने मेरे जी में बड़ी गहरी तड़प और नशा भर दिया है;",
            "तुझ पर न्यौछावर होकर मैंने संसार के सारे सुख छोड़ फेंके हैं।",
            "आठों पहर, जागते-सोते मैं बस तेरी ही ओर ताकती रहती हूँ—",
            "हे चित्तचोर! सामी कहते हैं, अब आकर सच्चा मिलन कर ले!",
        ],
        "en": [
            "You poured deep longing and sweet daze right through my soul, Beloved;",
            "Giving all away for You, I tossed worldly pleasures out.",
            "All eight watches, even in sleep, my thoughts keep leaning Your way—",
            "Come meet me, Thief of hearts, says Saami, wholly true!",
        ],
        "poetic_hi": (
            "गहरी मस्ती-लोर लगाई जानी मेरे जिया,\n"
            "तुझ पर वार सुख संसार का सारा छोड़ दिया;\n"
            "आठों पहर नींद में भी तेरी ही इक ओर—\n"
            "आ मिल सामी सथ कर, मेरे हे चित्त-चोर।"
        ),
        "poetic_en": (
            "You spilled deep longing's dizzy wine straight through this beating breast,\n"
            "Tossing all earthly luxuries away, I left the rest.\n"
            "Even half-asleep across the night I lean toward Your face—\n"
            "Come step inside, Heart-Thief, says Saami, grant Your warm embrace."
        ),
        "explanation_hi": "'चितु चोर'—सोने में भी जब उसी की ओर झुकाव बना रहे, तभी समझो दिल सचमुच चुराया जा चुका है।",
        "explanation_en": "You know the Heart-Thief struck when even dreams lean toward His side of the room.",
    },
    {
        "uid": "saami_sika_be_017",
        "sloka_num": 83,
        "orig_sloka_num": 17,
        "sub_section": "Sika (Be)",
        "book_page": 57,
        "pdf_page": 566,
        "variants_note": "Part 2 Sika (Be) #17; Sufi arrow of wonder (hairat)",
        "lines_dev": [
            "दबी दीवानी, सज्जण तुंहींजे इश्क़ कियो,",
            "हनियाईं हैरत जी, कहर भरी कानी,",
            "सामी सको भलो, ॾिसी जगु फानी,",
            "जीअंदे मिलु जानी, मारे मिलिंदें कन सां।",
        ],
        "lines_roman": [
            "dabī dīvānī, sajjaṇa tuṁhīṁje iśqa kiyo,",
            "haniyāīṁ hairata jī, kahara bharī kānī,",
            "sāmī sako bhalo, ɗisī jagu phānī,",
            "jīaṁde milu jānī, māre miliṁdeṁ kana sāṁ.",
        ],
        "hi": [
            "हे साजन! तेरे इश्क़ ने मुझे दीन-दीवानी बना डाला है,",
            "तूने विस्मय (हैरत) का ऐसा तीखा और गजब बाण मार दिया!",
            "सामी कहते हैं, इस नश्वर जगत को देख मेरी तड़प और भी गहरी हो गई—",
            "हे प्रियतम, जीते-जी ही मिल जाओ; मर जाने के बाद किससे मिलोगे?",
        ],
        "en": [
            "Your love has driven this humble soul wild, Beloved;",
            "You struck deep with a devastating arrow of sheer wonder!",
            "Seeing this world fade fast, says Saami, my longing grew fierce—",
            "Meet me while I still breathe! After death, whom will You meet?",
        ],
        "poetic_hi": (
            "साजन तेरे इश्क़ ने दीवानी कर दिया मुझे,\n"
            "हैरत का तीखा तीर मारा, बिसरी सुध मुझे;\n"
            "जग फ़ानी देख सामी सिक हुई और बलवान—\n"
            "जीते-जी मिल जा जानी, मरे मिले कौन जान?"
        ),
        "poetic_en": (
            "Your passion drove me wild and quiet underneath the sky,\n"
            "One sharp arrow of pure wonder struck before a blink went by.\n"
            "Watching this brief market vanish makes the ache grow grand—\n"
            "Meet me now while breathing! Who'll shake hands in shadow-land?"
        ),
        "explanation_hi": "'जीअंदे मिलु जानी'—मृत्यु के बाद का स्वर्ग नहीं, अभी इसी साँस के भीतर मिलन की जीवंत माँग।",
        "explanation_en": "No patience for posthumous promises—Saami demands union right here while breathing.",
    },
    {
        "uid": "saami_sika_be_018",
        "sloka_num": 84,
        "orig_sloka_num": 18,
        "sub_section": "Sika (Be)",
        "book_page": 57,
        "pdf_page": 566,
        "variants_note": "Part 2 Sika (Be) #18",
        "lines_dev": [
            "पलक न थिए परे, सिक त तुंहींजी सुपिरिन,",
            "हणे नितु अंदर में, बेहद बाण भरे,",
            "सथ मिलु सामी चए, कनीअ खे करम करे,",
            "तॾी जीउ ठरे, जॾी ॾिसां हिन अखिन सां।",
        ],
        "lines_roman": [
            "palaka na thie pare, sika ta tuṁhīṁjī supirina,",
            "haṇe nitu aṁdara meṁ, behada bāṇa bhare,",
            "satha milu sāmī cae, kanīa khe karama kare,",
            "taɗī jīu ṭhare, jaɗī ɗisāṁ hina akhina sāṁ.",
        ],
        "hi": [
            "हे प्रियतम! तेरी तड़प एक पलक भर के लिए भी दूर नहीं होती;",
            "नित्य भीतर असीम प्रेम के बाण आकर लगते रहते हैं।",
            "सामी कहते हैं, इस सेविका पर कृपा करके शीघ्र आ मिलो—",
            "मेरा जी तभी ठंडा होगा जब इन्हीं आँखों से तुझे प्रत्यक्ष देखूँगी!",
        ],
        "en": [
            "Longing for You never steps a single blink away, Beloved;",
            "Daily endless arrows pierce deep inside this breast.",
            "Show grace and meet this humble maid right now, says Saami—",
            "Peace returns only when these very eyes behold You!",
        ],
        "poetic_hi": (
            "पलक भर न दूर होवे तेरी सिक सुपिरिन,\n"
            "भीतर नित्य लगें बेहद बाण तेरे गिन;\n"
            "सामी करम कर मिलो इस सेविका को आज—\n"
            "आँखों से देखूँ तब ही ठरे हृदय का काज।"
        ),
        "poetic_en": (
            "Not a single eyelash blink leaves longing far outside,\n"
            "Every day sharp boundless arrows pierce right down inside.\n"
            "Turn mercifully and meet this servant now, says Saami—\n"
            "Peace arrives only when these eyes behold You openly."
        ),
        "explanation_hi": "'जॾी ॾिसां हिन अखिन सां'—सुनने या पढ़ने से तृप्ति नहीं, इन्हीं आँखों के सामने प्रत्यक्ष दर्शन चाहिए।",
        "explanation_en": "Hearsay never cools the burn—nothing satisfies except seeing with these own two eyes.",
    },
    {
        "uid": "saami_sika_be_019",
        "sloka_num": 85,
        "orig_sloka_num": 19,
        "sub_section": "Sika (Be)",
        "book_page": 58,
        "pdf_page": 567,
        "variants_note": "Part 2 Sika (Be) #19",
        "lines_dev": [
            "पलक न थिए परे, सिक त तुंहींजी सुपिरिन,",
            "हरदम हणे हियाएं में, बेहद बाण भरे,",
            "सामी रोए रतु नितु, सघे न धीरु धरे,",
            "मिलिंदें महर करे, कीं मारिंदें मुए खे।",
        ],
        "lines_roman": [
            "palaka na thie pare, sika ta tuṁhīṁjī supirina,",
            "haradama haṇe hiyāeṁ meṁ, behada bāṇa bhare,",
            "sāmī roe ratu nitu, saghe na dhīru dhare,",
            "miliṁdeṁ mahara kare, kīṁ māriṁdeṁ mue khe.",
        ],
        "hi": [
            "हे प्रियतम! तेरी तड़प एक पलक भर के लिए भी अलग नहीं होती,",
            "हर घड़ी मेरे हृदय में असीम प्रेम के बाण लगते हैं।",
            "सामी कहते हैं, यह मन नित्य खून के आँसू रोता है और धैर्य नहीं धर पाता—",
            "कृपा करके आ मिलोगे या पहले से मरे हुए को और मारोगे?",
        ],
        "en": [
            "Longing for You never retreats a single blink, Beloved,",
            "Every moment endless arrows pierce inside my chest.",
            "Weeping red tears daily without patience left, says Saami—",
            "Will You show mercy and meet me, or slay one already dead?",
        ],
        "poetic_hi": (
            "पलक न दूर होवे तेरी सिक मेरे यार,\n"
            "हरदम हृदय लगते बेहद बाण अपार;\n"
            "नित रत रोवे सामी, धीर अब रही न पास—\n"
            "मेहर कर मिलोगे या मारोगे मुए को आज?"
        ),
        "poetic_en": (
            "Not a blink slips free of longing burning deep and fierce,\n"
            "Every heartbeat feels the tip of boundless arrows pierce.\n"
            "Weeping scarlet tears with zero patience left, says Saami—\n"
            "Will mercy heal me now, or strike a ghost already free?"
        ),
        "explanation_hi": "विरह-काव्य का चरम भाव: जो प्रेम में पहले ही मिट चुका हो उसे भला और देर लगाकर क्या मारना?",
        "explanation_en": "Peak viraha wit: how can You keep delaying against someone who already died for love?",
    },
    {
        "uid": "saami_sika_be_020",
        "sloka_num": 86,
        "orig_sloka_num": 20,
        "sub_section": "Sika (Be)",
        "book_page": 58,
        "pdf_page": 567,
        "variants_note": "fn.1 समझ/ध्यान; fn.2-3 Sindhi wedding rite (oil/tika anointing); fn.4 लानां = bride-groom forehead touching rite; fn.5 मिलणु",
        "lines_dev": [
            "सज्जण सिक मुखी, सामी सुरति सखीअ ॾे,",
            "सा अची वेनी ओचती, झुरकी मंझि झुकी,",
            "लेटी सीर महल में, कियाईं टिक बुकी,",
            "चिंता सभु चुकी, लानां लधियुं घोट सां।",
        ],
        "lines_roman": [
            "sajjaṇa sika mukhī, sāmī surati sakhīa ɗe,",
            "sā acī venī ocatī, jhurakī maṁjhi jhukī,",
            "leṭī sīra mahala meṁ, kiyāīṁ ṭika bukī,",
            "ciṁtā sabhu cukī, lānāṁ ladhiyuṁ ghoṭa sāṁ.",
        ],
        "hi": [
            "प्रियतम ने अपनी तड़प सखी (साधक की सुरति) की ओर भेज दी;",
            "वह अचानक झरोखे में विनम्रता से झुककर आ बैठी।",
            "आनंद-महल में लेटकर उसने विवाह की मंगल-रस्में (टिक-बुकी) निभाईं—",
            "सारी चिंता समाप्त हो गई और दूल्हे-प्रियतम के संग पावन मिलन-फेरे पूरे हुए!",
        ],
        "en": [
            "The Beloved sent longing straight toward the bride-soul's awareness;",
            "Suddenly she arrived, bowing softly through the lattice window.",
            "Inside the serene palace she celebrated the wedding rites (tik and buki)—",
            "Every worry ended, and sacred vows joined her to the Bridegroom!",
        ],
        "poetic_hi": (
            "साजन ने सिक भेजी सामी सुरति सखी के पास,\n"
            "वह झरोखे झुक अचानक आई छोड़ के त्रास;\n"
            "महल भीतर रची उसने मंगल टिक-बुकी रीत—\n"
            "सारी चिंता मिट गई, लानां लगी घोट प्रीत।"
        ),
        "poetic_en": (
            "The Beloved aimed His longing toward the waiting bride's bright eye,\n"
            "Quietly she entered, bowing past the lattice high.\n"
            "Inside the royal chamber sweet wedding rites began—\n"
            "Every anxious thought dissolved in union with the One."
        ),
        "explanation_hi": "सिंधी विवाह रस्मों ('टिक बुकी' और 'लानां') द्वारा आत्मा और परमात्मा के मधुर मिलन का लोक-चित्रण!",
        "explanation_en": "Saami celebrates mystic union using beloved Sindhi wedding rites—anointing (tik-buki) and forehead-touching vows (lanan).",
    },
    {
        "uid": "saami_sika_be_021",
        "sloka_num": 87,
        "orig_sloka_num": 21,
        "sub_section": "Sika (Be)",
        "book_page": 58,
        "pdf_page": 567,
        "variants_note": "fn.6 चाल (gait/conduct); Part 2 Sika (Be) #21",
        "lines_dev": [
            "सज्जण सिक सिरकी, गोलाई लधो जंहिं गोठ में,",
            "सामी माणे सार सुखु, सो प्रेमी पलके,",
            "वञी कीन विसनि जां, तमा में तिरके,",
            "ॼाणे सो लतके, हेनूं मतूं हिकड़ी।",
        ],
        "lines_roman": [
            "sajjaṇa sika sirakī, golāī ladho jaṁhiṁ goṭha meṁ,",
            "sāmī māṇe sāra sukhu, so premī palake,",
            "vañī kīna visani jāṁ, tamā meṁ tirake,",
            "ñāṇe so latake, henūṁ matūṁ hikaṛī.",
        ],
        "hi": [
            "जिसने अपने ही घर-गाँव में खोजकर प्रियतम की तड़प का घूँट भर लिया,",
            "सामी कहते हैं, वह प्रेमी हर पल सार-सुख का आनंद भोगता है।",
            "वह विषयों की चमक और लालच में फिसलकर कहीं नहीं भटकता—",
            "क्योंकि वह अपनी सीधी चाल में सबको एक ही मति से समान जानता है!",
        ],
        "en": [
            "Who searched their own village and sipped longing's draught,",
            "Savors the essence of bliss at every blink, says Saami.",
            "Never slipping into greed toward passing baits—",
            "They walk steadily knowing gold and grit as one single measure!",
        ],
        "poetic_hi": (
            "अपने ही गाँव खोज जिनने पी सिक की धार,\n"
            "सामी माणें पलक-पलक सुख-सार अपार;\n"
            "लालच में कभी न फिसलें विषयों की चाल—\n"
            "इक-सी मति से चलें वे निर्भय सदा निहाल।"
        ),
        "poetic_en": (
            "Who searched their own home town and sipped longing's quiet draft,\n"
            "Enjoys pure joy through every blink without deceit or craft.\n"
            "Immune to slippery lures of greed and gaudy marketplace flair—\n"
            "They step along one steady stride treating all things fair."
        ),
        "explanation_hi": "कहीं दूर भटकने से नहीं, अपने ही 'गोठ' (भीतरी गाँव) में खोजने से सच्ची प्यास मिलती है।",
        "explanation_en": "Look right in your own neighborhood—the sweetest draught waits inside your own village.",
    },
    {
        "uid": "saami_sika_be_023",
        "sloka_num": 88,
        "orig_sloka_num": 23,
        "sub_section": "Sika (Be)",
        "book_page": 59,
        "pdf_page": 568,
        "variants_note": "fn.1 मीठी वाणी, गुण; fn.2 वाक़िफ़ियत; fn.3 जलती है; fn.4 एक देश वाला; Be #22 skipped (doublet of Alif #57)",
        "lines_dev": [
            "खुलकीअ खे खुलकी, मिलियो मनु ॾेई करे,",
            "परचियो कियाऊं पाण में, पिरिन जो पलके,",
            "लगी बाहि विरह जी, संध संध में सुलके,",
            "मरी थिया मुलकी, बियाईअ री बाणिया चए।",
        ],
        "lines_roman": [
            "khulakīa khe khulakī, miliyo manu ɗeī kare,",
            "paraciyo kiyāūṁ pāṇa meṁ, pirina jo palake,",
            "lagī bāhi viraha jī, saṁdha saṁdha meṁ sulake,",
            "marī thiyā mulakī, biyāīa rī bāṇiyā cae.",
        ],
        "hi": [
            "सच्चे सद्गुण और मीठे स्वभाव ने सद्गुण से अपना मन देकर मिलन किया;",
            "एक पलक में ही उन्होंने भीतर प्रियतम से अद्भुत परिचय कर लिया।",
            "विरह की आग हर जोड़-जोड़ में धीरे-धीरे सुलगने लगी—",
            "और अहंकार को मारकर वे द्वैत-रहित होकर एक ही देश के निवासी बन गए!",
        ],
        "en": [
            "Sweetness met sweetness, yielding the whole heart freely;",
            "In a single blink they grew deeply acquainted with the Beloved.",
            "Separation's ember smoldered quietly through every joint—",
            "Dying to ego, they became citizens of one undivided realm!",
        ],
        "poetic_hi": (
            "ख़ुलकी ने ख़ुलकी संग मन दे किया मिलाप,\n"
            "इक पलक में पिरिन संग मिलन हुआ आप;\n"
            "विरह की आग जोड़-जोड़ में लगी सुलगने—\n"
            "मर कर द्वैत बिन एक ही मुल्क में बसने।"
        ),
        "poetic_en": (
            "Kindness greeted kindness and handed over every key,\n"
            "One blink introduced the soul to boundless intimacy.\n"
            "Love's slow ember glowed inside each bone and quiet seam—\n"
            "Dying to 'two,' they woke inside one single homeland's dream."
        ),
        "explanation_hi": "'एक देश वाला'—जब विरह हर जोड़ में सुलगता है तो परदेश का बोध मिटता है और सारा संसार अपना मुल्क बन जाता है।",
        "explanation_en": "Smolder cleanly through separation and wake up as a citizen of one borderless homeland.",
    },
    {
        "uid": "saami_sika_be_024",
        "sloka_num": 89,
        "orig_sloka_num": 24,
        "sub_section": "Sika (Be)",
        "book_page": 59,
        "pdf_page": 568,
        "variants_note": "fn.5 शोक बिना, बे-ग़म; fn.6 संतोष-सब्र; finale of Sika chapter before Prema p.569!",
        "lines_dev": [
            "सिकणु सकरु लोकु, लिखणु तंहिंखों अगिरो,",
            "समुझ सिक साधु जी, कोलीही न सूखु,",
            "मन रखियो जंहिं मन में, सामी सम संतोखु,",
            "लखे सघे न लोकु, मोजां करे ममता री।",
        ],
        "lines_roman": [
            "sikaṇu sakaru loku, likhaṇu taṁhiṁkhoṁ agiro,",
            "samujha sika sādhu jī, kolīhī na sūkhu,",
            "mana rakhiyo jaṁhiṁ mana meṁ, sāmī sama saṁtokhu,",
            "lakhe saghe na loku, mojāṁ kare mamatā rī.",
        ],
        "hi": [
            "संसार में शक्कर भी मीठी है, पर सच्ची तड़प उससे भी कहीं बढ़कर मीठी है—उसे लिख पाना असंभव है;",
            "साधु की उस शोक-रहित तड़प को हर कोई आसानी से नहीं समझ सकता।",
            "जिसने अपने मन में, सामी कहते हैं, समता और संतोष धारण कर लिया,",
            "उसे यह दुनिया पहचान नहीं पाती—वह ममता से मुक्त होकर सदा आनंद-मौज मनाता है!",
        ],
        "en": [
            "Sugar tastes sweet to the world, yet longing outstrips it past writing;",
            "Not everyone easily grasps the griefless ache of a true saint.",
            "Who keeps equanimity and contentment anchored in the mind, says Saami,",
            "Stays past the crowd's comprehension—reveling carefree without clinging!",
        ],
        "poetic_hi": (
            "सकर तो मीठी लोक में, सिक उससे आगे जाए,\n"
            "लिखना उसे अगिरो, कौन उसे कह पाए?\n"
            "सामी सम-संतोष जिन मन में लिया बसाय—\n"
            "जग उसे समझे ना, ममता बिन मौज उड़ाए।"
        ),
        "poetic_en": (
            "Sugar wins the market's praise, yet longing tastes still higher,\n"
            "Too sweet for pen and alphabet to catch its quiet fire.\n"
            "Who houses calm contentment and equality inside—\n"
            "Walks right past gossip's ruler, surfing free on clinging's tide."
        ),
        "explanation_hi": "सिक अंग का मधुर समापन: तड़प शक्कर से भी मीठी है, पर संतोष और समता से जुड़ी होने पर उसे दुनिया समझ नहीं पाती!",
        "explanation_en": "Closing Sika: sweeter than sugar and invisible to crowds—longing wrapped in calm contentment.",
    },
]
