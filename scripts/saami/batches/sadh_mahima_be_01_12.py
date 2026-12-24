#!/usr/bin/env python3
"""Batch 5.6c: Sadh Mahima (Be) #1-12 (san_0570.pdf pp.233-236, book pp.13-16).

Includes Harjana shop/tin-smith (#3-4), eternal Holi (#6), Heer-Ranjha (#8),
and Kabir-Ravidas-Dhanna witness (#12)! Visually proofed from high-res scans.
"""
from __future__ import annotations

CHAPTER_ID = "sadh_mahima"
CHAPTER_UID = "saami_ang_10_sadh_mahima"

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_be_001",
        "sloka_num": 36,
        "orig_sloka_num": 1,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 13,
        "pdf_page": 233,
        "variants_note": "opens Sadh Mahima (Be); fn.1 समानु = जेहड़ो (like)",
        "lines_dev": [
            "जाची सभु जहानु, ॾिठुम बुधि विवेक सां,",
            "सामी आहे कोन को, साधू जन समानु,",
            "जंहिं सहजे मनु सीतलु कियो, ॾेई आतम गिआनु,",
            "सदाईं क़ुरबानु, वञां तंहिंजे नांउ कों।",
        ],
        "lines_roman": [
            "jācī sabhu jahānu, ɗiṭhuma budhi viveka sāṁ,",
            "sāmī āhe kona ko, sādhū jana samānu,",
            "jaṁhiṁ sahaje manu sītalu kiyo, ɗeī ātama giānu,",
            "sadāīṁ qurbānu, vañāṁ taṁhiṁje nāṁu koṁ.",
        ],
        "hi": [
            "मैंने पूरे संसार को बुद्धि और विवेक से जाँच-परखकर देख लिया,",
            "सामी कहते हैं, सच्चे साधु के बराबर दुनिया में कोई नहीं है,",
            "जिसने आत्म-ज्ञान देकर सहज ही मेरे मन को शीतल कर दिया,",
            "मैं सदा ही उसके पावन नाम पर न्योछावर होता हूँ!",
        ],
        "en": [
            "Testing the entire world with clear reason and discernment,",
            "None exists to rival a genuine saint, says Saami;",
            "Giving Self-knowledge, he cooled my restless mind effortlessly—",
            "Forever do I offer myself in gratitude to his very name!",
        ],
        "poetic_hi": (
            "जाँचा मैंने सारा जगत, बुधि-विवेक लगाकर,\n"
            "साधु-जन सम कोई नहीं, देखा खूब परखकर;\n"
            "आतम-ग्यान दे सहज ही, मन किया शीतल-ठार—\n"
            "सामी! जाऊँ कुर्बान सदा, उनके नाम पे वार!"
        ),
        "poetic_en": (
            "I weighed the wide world carefully with steady, sober eye—\n"
            "No rival matches a true saint beneath the open sky.\n"
            "Handing me Self-knowledge bright, he cooled my blazing mind—\n"
            "Forever sacrificed, says Saami, to his name so kind."
        ),
        "explanation_hi": "पूरे संसार की कसौटी पर केवल संत खरे उतरते हैं जो बिना शोर के मन की जलन शीतल कर देते हैं।",
        "explanation_en": "Tested against the whole market of the world, only the saint cools a burning heart effortlessly.",
    },
    {
        "uid": "saami_sadh_be_002",
        "sloka_num": 37,
        "orig_sloka_num": 2,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 13,
        "pdf_page": 233,
        "variants_note": "fn.2 पुकरे = पुकारे, वॾो आवाज़ु करे; fn.3 नरे = हिकजेहड़ी (uniformly/directly)",
        "lines_dev": [
            "पंडित पुकरे, सार लखाइनि सभ खे,",
            "सामी समुझे को सूरमो, हिरदे मंझि धरे,",
            "लाही छॾी सिर कों, भरम बंद परे,",
            "सामी ॾिसे नरे, परतकि पूरनु आतमा।",
        ],
        "lines_roman": [
            "paṁḍita pukare, sāra lakhāini sabha khe,",
            "sāmī samujhe ko sūramo, hirade maṁjhi dhare,",
            "lāhī chaɗī sira koṁ, bharama baṁda pare,",
            "sāmī ɗise nare, paratakhi pūranu ātamā.",
        ],
        "hi": [
            "ज्ञानी संत पुकार-पुकारकर सबको परम सार दिखाते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही समझकर उसे अपने हृदय में धारण करता है,",
            "सिर से भ्रम के बंधन दूर उतार फेंकते ही,",
            "वह साक्षात् एकरस परिपूर्ण आत्मा के दर्शन करने लगता है!",
        ],
        "en": [
            "The wise proclaim aloud, showing the Essence to everyone,",
            "Yet only a brave hero grasps and keeps it inside the heart, says Saami;",
            "Tossing doubt's heavy chains cleanly off his head—",
            "He beholds uniformly and directly the Complete Self!",
        ],
        "poetic_hi": (
            "पंडित-संत पुकार सुनाएँ, सार दिखाएँ सबको,\n"
            "कोई शूरमा समझ उसे, हिरदे बसावे अपने को;\n"
            "सिर से उतार भरम के बंधन, दूर करे सब ताप—\n"
            "सामी! देखे प्रत्यक्ष पूरन आतम आप!"
        ),
        "poetic_en": (
            "Teachers shout in open streets, holding the Essence high,\n"
            "Only a warrior takes it home beneath the quiet sky.\n"
            "Lifting illusion's iron bands squarely off his head—\n"
            "He sees the one Complete Self live, says Saami, plain instead."
        ),
        "explanation_hi": "सत्य की पुकार आम है, पर उसे सिर पर से भ्रम उतारकर हृदय में उतारने का साहस किसी शूरवीर में होता है।",
        "explanation_en": "Truth is announced publicly; taking it into your chest instead of just nodding takes real courage.",
    },
    {
        "uid": "saami_sadh_be_003",
        "sloka_num": 38,
        "orig_sloka_num": 3,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 13,
        "pdf_page": 233,
        "variants_note": "fn.4 निहकपटु = छल बिना (without deceit)",
        "lines_dev": [
            "हरजन कढी हटु, वेठा सौदी सार जो,",
            "सम रखियाऊं साहमी, सम रखियाऊं वटु,",
            "वठी को विसाह सां, निही निहकपटु,",
            "परमेसरु परघटु, सुतह ॾिसे सामी चए।",
        ],
        "lines_roman": [
            "harajana kaḍhī haṭu, veṭhā saudī sāra jo,",
            "sama rakhiyāūṁ sāhamī, sama rakhiyāūṁ vaṭu,",
            "vaṭhī ko visāha sāṁ, nihī nihakapaṭu,",
            "paramesaru parghaṭu, sutaha ɗise sāmī cae.",
        ],
        "hi": [
            "प्रभु के संतों ने सार-सत्य के सौदे की अपनी दुकान खोल रखी है,",
            "उन्होंने तराज़ू भी सम रखा है और तौलने के बाट भी एकदम सम रखे हैं!",
            "जो निष्कपट साधक भरोसे से वह सौदा खरीद लेता है,",
            "सामी कहते हैं, वह अपने आप प्रत्यक्ष परमेश्वर के दर्शन पाता है!",
        ],
        "en": [
            "God's saints have opened a shop dealing strictly in the Essence,",
            "Keeping the balance-beam level and every measuring weight exact;",
            "Whoever buys in guileless trust without deceit—",
            "Beholds God manifest all by himself, says Saami!",
        ],
        "poetic_hi": (
            "हरिजनों ने हाट लगायो, सच्चे सौदे-सार का,\n"
            "सम रखी तराज़ू-साहमी, बाट भी सम विचार का;\n"
            "निष्कपट जो भरोसे से, सौदा लेय खरीद—\n"
            "परमेसर परगट दिखे सामी, सहज-सुधी की दीद!"
        ),
        "poetic_en": (
            "God's saints keep a humble stall stocked with pure Essence rare,\n"
            "With honest scales and level weights balanced clean and fair.\n"
            "Step up free of craft or guile, trusting as you buy—\n"
            "God shines manifest right here, says Saami, to your eye."
        ),
        "explanation_hi": "हरिजन की दुकान में कोई मिलावट नहीं; बाट-तराज़ू सम हैं और निष्कपट ग्राहक सीधे ईश्वर को पाता है।",
        "explanation_en": "No rigged scales at the saints' counter—buy with guileless trust and walk out carrying God directly.",
    },
    {
        "uid": "saami_sadh_be_004",
        "sloka_num": 39,
        "orig_sloka_num": 4,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 14,
        "pdf_page": 234,
        "variants_note": "fn.1 मुसकिलो = साफ़ करण जो औज़ारु (burnisher/scouring tool); fn.2 मतु = समानु (like)",
        "lines_dev": [
            "हरजन कढी हटु, वेठा क़लईगर जो,",
            "मन खे ॾेई मुसकिलो, लाहिनि कलिपित कटु,",
            "सामी ॾेखारिनि दिल में, परमेसरु परघटु,",
            "तिनजी मिहनत मतु, अची कीन अक़्ल में।",
        ],
        "lines_roman": [
            "harajana kaḍhī haṭu, veṭhā qalaīgara jo,",
            "mana khe ɗeī musakilo, lāhini kalipita kaṭu,",
            "sāmī ɗekhārini dila meṁ, paramesaru parghaṭu,",
            "tinajī mihanata matu, acī kīna aqla meṁ.",
        ],
        "hi": [
            "प्रभु के संतों ने मानो कलईगर (बर्तन चमकाने वाले) की दुकान खोल रखी है,",
            "मन को चमकाने के औज़ार से वे सारी काल्पनिक ज़ंग और मैल उतार देते हैं,",
            "सामी कहते हैं, दिल के भीतर ही वे प्रत्यक्ष परमेश्वर दिखा देते हैं,",
            "उनकी इस अद्भुत कारीगरी का मोल कोरी अक्ल की समझ से भी बाहर है!",
        ],
        "en": [
            "God's saints have opened the workshop of a master tin-polisher,",
            "Scouring the mind with their burnisher to scrape off imagined rust;",
            "Inside the very heart they reveal God standing manifest, says Saami—",
            "And mere intellect can never measure the worth of such labor!",
        ],
        "poetic_hi": (
            "हरिजनों ने हाट लगायो, साँचे कलईगर का,\n"
            "घिस-माँज मन की काट दें, ज़ंग सब भरम-अहंकार का;\n"
            "दिल भीतर सामी दिखला दें, परगट परमेसर आप—\n"
            "उनकी इस मेहनत का मोल, अक्ल न पावे नाप!"
        ),
        "poetic_en": (
            "God's saints run a tin-smith's bench, burnishing dull brass,\n"
            "Scraping imagined coats of rust cleanly off the glass.\n"
            "Inside your very chest they shine the living Lord—\n"
            "Clever brains can never price, says Saami, their reward."
        ),
        "explanation_hi": "जिस तरह कलईगर पीतल से काला ज़ंग छुड़ाकर चमका देता है, संत भी मन की ज़ंग उतारकर ईश्वर को चमका देते हैं।",
        "explanation_en": "Like a tinsmith scouring dark soot off a vessel, saints polish rust off the heart until God gleams.",
    },
    {
        "uid": "saami_sadh_be_005",
        "sloka_num": 40,
        "orig_sloka_num": 5,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 14,
        "pdf_page": 234,
        "variants_note": "clean high-res scan on san_0570.pdf p.234",
        "lines_dev": [
            "हरजन हटु पती, वेठा सौदी सार जो,",
            "वठी को विसाह सां, सामी सुरु सती,",
            "पाणु वराई पाण खे, ॾिसी खेप कती,",
            "कलिपित सभ कती, इसथितु थी आकाश जान।",
        ],
        "lines_roman": [
            "harajana haṭu patī, veṭhā saudī sāra jo,",
            "vaṭhī ko visāha sāṁ, sāmī suru satī,",
            "pāṇu varāī pāṇa khe, ɗisī khepa katī,",
            "kalipita sabha katī, isathitu thī ākāśa jāna.",
        ],
        "hi": [
            "हरिजनों ने सत्य के सौदे की अपनी दुकान फिर फैला रखी है,",
            "सामी कहते हैं, कोई भरोसे से इस सच्चे स्वर और सिद्धांत को थाम ले,",
            "संसार की झूठी खेप तौल-परखकर वह अपना मुख अपने भीतर मोड़ लेता है,",
            "और सारी कल्पनाएँ काटकर आकाश जैसा निश्चल-स्थिर हो जाता है!",
        ],
        "en": [
            "God's saints sit with their shop of true Essence spread wide,",
            "Whoever accepts that truthful tune in steady trust, says Saami;",
            "Weighing illusion's shipment carefully, he turns back to himself—",
            "Slicing every fantasy away, he stands steady like the open sky!",
        ],
        "poetic_hi": (
            "हरिजनों ने हाट पसारा, सच्चे सौदे-सार का,\n"
            "लेय भरोसे सामी कोई, सुर सती-आधार का;\n"
            "खेप परख अपना आप मोड़े, कल्पना काटे तमाम—\n"
            "अचल आकाश-सा थिर रहे, नित्य अपने धाम!"
        ),
        "poetic_en": (
            "God's saints lay their stall wide out, selling Essence pure,\n"
            "One trusting customer buys the tune honest, clear, and sure.\n"
            "Turning from false cargo home, cutting dreams right through—\n"
            "Steady as the sky, says Saami, calm in open blue."
        ),
        "explanation_hi": "हरिजन की वाणी से सौदा करते ही साधक अपनी ही कल्पना काटकर आकाश जैसा स्थिर हो जाता है।",
        "explanation_en": "Buying truth at the saints' counter turns you back inside until you sit as still as the sky.",
    },
    {
        "uid": "saami_sadh_be_006",
        "sloka_num": 41,
        "orig_sloka_num": 6,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 14,
        "pdf_page": 234,
        "variants_note": "fn.3 कवोल = रगो (only/sheer); fn.4 कलोलि = मौजी (joyful reveler); fn.5 अमोली = अमूल्य",
        "lines_dev": [
            "कवोल कलोलि, साधू जन संसार में,",
            "जिनिखे ॾिनी सतिगुरूअ, अनीत अमोली,",
            "सती वधाईं सिर कों, परिचनि पंध पोली,",
            "हमेशह होली, सामी कनि सरूप सां।",
        ],
        "lines_roman": [
            "kavola kaloli, sādhū jana saṁsāra meṁ,",
            "jinikhe ɗinī satigurūa, anīta amolī,",
            "satī vadhāīṁ sira koṁ, paricani paṁdha polī,",
            "hameśaha holī, sāmī kani sarūpa sāṁ.",
        ],
        "hi": [
            "इस संसार में सच्चे साधु केवल आनंद में क्रीड़ा करने वाले मौजी होते हैं,",
            "जिन्हें सद्गुरु ने अखंड और अमूल्य आत्म-निधि प्रदान की है,",
            "सिर से बंधन उतारकर वे दुनिया की खोखली राहों को लाँघ जाते हैं,",
            "सामी कहते हैं, वे तो अपने ही स्वरूप के साथ सदा होली खेलते रहते हैं!",
        ],
        "en": [
            "Genuine saints in this world live purely as joyful revelers,",
            "Gifted by the true Guru with boundless, priceless wisdom;",
            "Lifting burdens off their heads, they step past hollow worldly trails—",
            "And play eternal Holi with pure Being, says Saami!",
        ],
        "poetic_hi": (
            "सदा मौज-कलोल में रहते, साधु इस संसार,\n"
            "सद्गुरु से जिन्हें मिल गई, अखंड निधि अपार;\n"
            "सिर से उतार भरम का फंदा, सामी हुए निहाल—\n"
            "अपने ही सरूप संग, नित्य खेलें होली-गुलाल!"
        ),
        "poetic_en": (
            "Pure joyful revelers walk earth inside the saints' plain grace,\n"
            "Rich with the Guru's priceless gift past every time or place.\n"
            "Flicking illusion's hollow loops cleanly from the brow—\n"
            "Eternal Holi with Being, says Saami, colors every now."
        ),
        "explanation_hi": "संतों का जीवन उदासी का तप नहीं, बल्कि भ्रम टूटने के बाद स्वरूप के साथ नित्य आनंद की होली है।",
        "explanation_en": "Liberation is not grim gloom; once doubt's hollow noose drops, every day turns into Holi with Being.",
    },
    {
        "uid": "saami_sadh_be_007",
        "sloka_num": 42,
        "orig_sloka_num": 7,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 15,
        "pdf_page": 235,
        "variants_note": "fn.1 शरधा = विश्वासु (faith)",
        "lines_dev": [
            "आणी के आदरु, शरधा सां साधू करे,",
            "मिटियो जंहिंजे मन मूं, ममता मोह मकरु,",
            "ॾिसी ऐन आकाश जान, पूरनु परमेसरु,",
            "सदा अजरु अमरु, सामी रहे सियार में।",
        ],
        "lines_roman": [
            "āṇī ke ādaru, śaradhā sāṁ sādhū kare,",
            "miṭiyo jaṁhiṁje mana mūṁ, mamatā moha makaru,",
            "ɗisī aina ākāśa jāna, pūranu paramesaru,",
            "sadā ajaru amaru, sāmī rahe siyāra meṁ.",
        ],
        "hi": [
            "जो श्रद्धा और आदर के साथ सच्चे साधु की सेवा-सत्कार करता है,",
            "उसके मन से ममता, मोह और छल-कपट सब मिट जाते हैं,",
            "आकाश के समान सर्वत्र पूर्ण परमेश्वर के प्रत्यक्ष दर्शन करके,",
            "सामी कहते हैं, वह सदा अजर-अमर होकर जाग्रत होश में रहता है!",
        ],
        "en": [
            "Whoever honors a genuine saint with faith and heartfelt respect,",
            "Watches clinging, infatuation, and deceit vanish from his mind;",
            "Seeing the Complete Lord plain as the open sky—",
            "Ageless and undying, says Saami, he abides in steady poise!",
        ],
        "poetic_hi": (
            "श्रद्धा और आदर से जो, साधु-सेवा करे,\n"
            "ममता-मोह और मकर मन का, पल भर में सब झरे;\n"
            "देखे अंबर-सा पूरन, हर घट परमेसर आप—\n"
            "सामी! अजर-अमर बन, रहे सजग बिन ताप!"
        ),
        "poetic_en": (
            "Serve a true saint lovingly with faith and quiet grace,\n"
            "Clinging, fog, and craftiness fade without a trace.\n"
            "Beholding God as full and clear as heaven overhead—\n"
            "Ageless, deathless, calm, says Saami, waking where you tread."
        ),
        "explanation_hi": "श्रद्धा सहित साधु-सेवा से मन के छल-कपट धुल जाते हैं और परमात्मा खुले आकाश की तरह स्पष्ट दिखता है।",
        "explanation_en": "Honest devotion toward a saint strips away deceit until God stands clear as open sky.",
    },
    {
        "uid": "saami_sadh_be_008",
        "sloka_num": 43,
        "orig_sloka_num": 8,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 15,
        "pdf_page": 235,
        "variants_note": "fn.2 सांझो = सुमाचारु/सहज; fn.3 लांझो = लाॻापो (worldly entanglement); Heer-Ranjha motif!",
        "lines_dev": [
            "साधू जन सांझो, कनि उपदेशु अनीत,",
            "समुझे को सामी चए, महबती मांझो,",
            "कतियो जंहिं किरपा सां, लोकाई लांझो,",
            "रोम रोम रांझो, हरदम ॾिसे हीर जान।",
        ],
        "lines_roman": [
            "sādhū jana sāṁjho, kani upadeśu anīta,",
            "samujhe ko sāmī cae, mahabatī māṁjho,",
            "katiyo jaṁhiṁ kirapā sāṁ, lokāī lāṁjho,",
            "roma roma rāṁjho, hardama ɗise hīra jāna.",
        ],
        "hi": [
            "साधु जन उस अखंड सत्य का मधुर और सबके लिए साझा उपदेश देते हैं,",
            "सामी कहते हैं, कोई प्रेम का वीर-दीवाना ही इसका मर्म समझ पाता है,",
            "जिसने कृपा से दुनियादारी की सारी उलझनें काट फेंकी हैं,",
            "वह हीर की भाँति हर पल अपने रोम-रोम में प्रियतम रांझा को ही देखता है!",
        ],
        "en": [
            "True saints deliver a shared, clear teaching of the Undivided,",
            "Yet only a brave lover grasps its secret core, says Saami;",
            "Slicing off worldly entanglements through quiet grace—",
            "Just like Heer, he beholds Ranjha glowing in every pore every breath!",
        ],
        "poetic_hi": (
            "साधु जन साझा उपदेश दें, अखंड का संदेश,\n"
            "समझे कोई प्रेम का सूरमा, छोड़े जग का वेश;\n"
            "कृपा से काट लोक-लाग, ऐसा होय तन्मय—\n"
            "हीन-हीर की तरह रोम-रोम, रांझा दिखे हर पल-समय!"
        ),
        "poetic_en": (
            "Saints teach the Undivided truth for anyone to hear,\n"
            "Yet only a daring lover catches every syllable clear.\n"
            "Grace shears the world's old tangles off—\n"
            "Like Heer, says Saami, every pore sees Ranjha breathe and laugh!"
        ),
        "explanation_hi": "सिंधी वेदांत और पंजाबी सूफ़ी प्रेम का अद्भुत संगम—साधु-कृपा से साधक हर रोम में 'रांझा' (ईश्वर) देखने लगता है।",
        "explanation_en": "Sindhi Vedanta greets Sufi romance: cut free of social noise, every pore beholds Ranjha just like Heer.",
    },
    {
        "uid": "saami_sadh_be_009",
        "sloka_num": 44,
        "orig_sloka_num": 9,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 15,
        "pdf_page": 235,
        "variants_note": "clean high-res scan on san_0570.pdf p.235",
        "lines_dev": [
            "जिअं कँवलु खुली, कनि ख़ुशबूइ ख़ुशीअ जी,",
            "तिअं साधू ॾेनि सभ खे, अनीत अण मुल्ही,",
            "वटनि वदि विसाह सां, के आशिक़ आला,",
            "मिटी कलिप खली, सामी अचनि संतोख में।",
        ],
        "lines_roman": [
            "jiaṁ kaṁvalu khulī, kani khuśabūi khuśīa jī,",
            "tiaṁ sādhū ɗeni sabha khe, anīta aṇa mulhī,",
            "vaṭani vadi visāha sāṁ, ke āśiqa ālā,",
            "miṭī kalipa khalī, sāmī acani saṁtokha meṁ.",
        ],
        "hi": [
            "जैसे कमल खिलकर बिना भेद के आनंद की सुगंध बिखेरता है,",
            "वैसे ही साधु सबको अखंड और अमूल्य प्रेम-ज्ञान बाँटते हैं,",
            "कोई श्रेष्ठ प्रेमी ही पूरे विश्वास से उसे समेट पाता है,",
            "सामी कहते हैं, उसकी झूठी कल्पना मिटती है और वह सच्चे संतोष में उतर जाता है!",
        ],
        "en": [
            "Just as a lotus opens wide, pouring out joyful fragrance,",
            "Saints freely gift the priceless Undivided to everyone;",
            "Only exalted lovers gather it up in steady trust—",
            "Erasing idle fantasy, says Saami, they enter deep contentment!",
        ],
        "poetic_hi": (
            "जैसे कमल खिलकर बाँटे, खुशियाँ और सुगंध,\n"
            "साधु दें सबको अमोल, अखंड-रस निर्बंध;\n"
            "ऊँचे आशिक़ विश्वास से उसे झोली भर पायँ—\n"
            "कल्पना-भटकन मिटे, सामी संतोष में ठहरायँ!"
        ),
        "poetic_en": (
            "Just as a blossom spreads its scent free to the morning air,\n"
            "Saints pour the priceless Undivided without price or snare.\n"
            "Only bold lovers scoop it up in trusting hands—\n"
            "Dropping fantasy, says Saami, they settle on peaceful lands."
        ),
        "explanation_hi": "कमल से सुगंध माँगनी नहीं पड़ती; वैसे ही साधु का ज्ञान निःशुल्क बहता है—बस विश्वास की झोली चाहिए।",
        "explanation_en": "A lotus never bills the breeze for perfume; saints pour truth freely to anyone bringing trust.",
    },
    {
        "uid": "saami_sadh_be_010",
        "sloka_num": 45,
        "orig_sloka_num": 10,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 16,
        "pdf_page": 236,
        "variants_note": "clean high-res scan on san_0570.pdf p.236",
        "lines_dev": [
            "जेको ॾुखी जीअ, सरनि पए साधूअ जी,",
            "मिटी तंहिंजे मन मूं, सहजे संसो सीअ,",
            "सामी लखाई लख सां, परतकि पूरन पीअ,",
            "चोवी जीअ न थीअ, पुनी ॾेई पाण खे।",
        ],
        "lines_roman": [
            "jeko ɗukhī jīa, sarani pae sādhūa jī,",
            "miṭī taṁhiṁje mana mūṁ, sahaje saṁso sīa,",
            "sāmī lakhāī lakha sāṁ, paratakhi pūrana pīa,",
            "covī jīa na thīa, punī ɗeī pāṇa khe.",
        ],
        "hi": [
            "जो कोई दुखी प्राणी सच्चे साधु की शरण में गिर पड़ता है,",
            "उसके मन से सहज ही संशय की ठिठुरन और पीड़ा मिट जाती है,",
            "सामी कहते हैं, साधु उसे प्रत्यक्ष परिपूर्ण प्रियतम के दर्शन करा देते हैं,",
            "और स्वयं को समर्पित करते ही वह 'जीव' की सीमित गाँठ से बाहर आ जाता है!",
        ],
        "en": [
            "Whatever grieving soul falls humbly at a saint's shelter,",
            "Watches doubt's chill shiver melt effortlessly from his mind;",
            "Revealing the Complete Beloved directly in sight, says Saami—",
            "He offers himself whole and steps past cramped 'mortal' identity!",
        ],
        "poetic_hi": (
            "जो दुखी जीअ जा गिरे, साधु के पावन द्वार,\n"
            "मन से सहज ही मिट जावे, संसो-ठिठुरन भार;\n"
            "सामी! प्रत्यक्ष दिखावें वे, पूरन पीतम आप—\n"
            "सौंप आपा खो दे वह, छोटे 'जीव' का ताप!"
        ),
        "poetic_en": (
            "Let any bruised heart stumble to a true saint's door,\n"
            "Doubt's cold shiver melts right out onto the quiet floor.\n"
            "Showing the Complete Beloved plainly face to face—\n"
            "Giving himself up, says Saami, he drops the tiny mortal trace."
        ),
        "explanation_hi": "शरण में आते ही दुख की ठंडक उतर जाती है और 'मैं छोटा जीव हूँ' का भ्रम समाप्त हो जाता है।",
        "explanation_en": "Refuge thaws the chill of doubt and releases the cramped story of being a small, wounded self.",
    },
    {
        "uid": "saami_sadh_be_011",
        "sloka_num": 46,
        "orig_sloka_num": 11,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 16,
        "pdf_page": 236,
        "variants_note": "clean high-res scan on san_0570.pdf p.236",
        "lines_dev": [
            "साधूअ सरनि पियो, जेको हारी हिम्मत सां,",
            "सहजे तंहिंजो सतिगुरूअ, कारजु सिध कियो,",
            "ॾेई कंधि कलिपित खे, सामी सुखी थियो,",
            "बिना बोध बियो, ॾिसे कीन अखिनि सां।",
        ],
        "lines_roman": [
            "sādhūa sarani piyo, jeko hārī himmata sāṁ,",
            "sahaje taṁhiṁjo satigurūa, kāraju sidha kiyo,",
            "ɗeī kaṁdhi kalipita khe, sāmī sukhī thiyo,",
            "binā bodha biyo, ɗise kīna akhini sāṁ.",
        ],
        "hi": [
            "जो अपनी थकी हुई कोशिशों को हारकर साधु की शरण में गिर पड़ा,",
            "सद्गुरु ने सहज ही उसका सारा आध्यात्मिक कार्य सिद्ध कर दिया!",
            "कल्पना की तरफ़ पीठ मोड़कर, सामी कहते हैं, वह सदा के लिए सुखी हो गया,",
            "अब उसे अपनी आँखों से एक बोध के सिवाय दूसरा कुछ दिखाई ही नहीं देता!",
        ],
        "en": [
            "Whoever dropped exhausted striving and knelt at a saint's feet,",
            "Found the true Guru bringing his whole quest to easy fulfillment;",
            "Turning his back on fantasy, he grew serene, says Saami—",
            "Seeing nothing anywhere now except pure Knowing!",
        ],
        "poetic_hi": (
            "अपनी कोशिश हारकर, जो साधु-शरण पड़ जाय,\n"
            "सहज ही उसका काज सारा, सद्गुरु सिद्ध कराय;\n"
            "कल्पना की ओर पीठ मोड़, सामी हुआ निहाल—\n"
            "अब एक बोध बिन न दिखे, कोई और जंजाल!"
        ),
        "poetic_en": (
            "Quit exhausted wrestling, drop quietly at the feet,\n"
            "At once the living Guru makes your lifelong quest complete.\n"
            "Turning your back on daydream fog, gladness fills the sky—\n"
            "Nothing stands but pure Awareness, says Saami, before your eye."
        ),
        "explanation_hi": "जब अपनी सीमित कोशिश थककर समर्पण में बदलती है, तभी असली काम सहज पूरा होता है।",
        "explanation_en": "Effort finishes when stubborn struggle surrenders—then illusion drops behind your back.",
    },
    {
        "uid": "saami_sadh_be_012",
        "sloka_num": 47,
        "orig_sloka_num": 12,
        "sub_section": "Sadh Mahima (Be)",
        "book_page": 16,
        "pdf_page": 236,
        "variants_note": "fn.1 कबीरु, रविदासु, धनी = नाला भगतनि जा (names of Bhakti saints Kabir, Ravidas, Dhanna!)",
        "lines_dev": [
            "साधूअ जी सरनी, लखिनि लोक तरी विया,",
            "सुखी थिया सामी चए, वचनु साफ़ु मनी,",
            "परतकि ॾिसनि पांहिंजा, बेड़ा लॻा बनी,",
            "कबीरु, रविदासु, धनी, साक ॾिनी सींधी सची।",
        ],
        "lines_roman": [
            "sādhūa jī saranī, lakhini loka tarī viyā,",
            "sukhī thiyā sāmī cae, vacanu sāfu manī,",
            "paratakhi ɗisani pāṁhiṁjā, beṛā lag̱ā banī,",
            "kabīru, ravidāsu, dhanī, sāka ɗinī sīṁdhī sacī.",
        ],
        "hi": [
            "सच्चे साधु की शरण लेकर लाखों लोग भवसागर पार कर गए,",
            "सामी कहते हैं, उनका स्पष्ट वचन मानकर वे सदा के लिए सुखी हो गए,",
            "वे अपनी आँखों से अपने बेड़े को किनारे लगते हुए प्रत्यक्ष देख लेते हैं—",
            "कबीर, रविदास और धन्ना जैसे भक्तों ने इसकी सीधी और सच्ची गवाही दी है!",
        ],
        "en": [
            "Taking shelter with true saints, hundreds of thousands crossed over,",
            "Accepting the clear Word, they turned deeply peaceful, says Saami;",
            "Watching directly as their own boats bump safe against the shore—",
            "Kabir, Ravidas, and Dhanna themselves gave straight, true witness!",
        ],
        "poetic_hi": (
            "साधु-शरण से लाखों प्राणी, सहज उतर गए पार,\n"
            "साफ़ वचन मान सुखी हुए, छूटा जग का भार;\n"
            "प्रत्यक्ष देखें अपना बेड़ा, लग गया सुरक्षित तीर—\n"
            "कबीर, रविदास, धन्ना ने सामी, दी साखी सच्ची-सीधी धीर!"
        ),
        "poetic_en": (
            "Hundreds of thousands crossed the flood safe in saintly care,\n"
            "Trusting the straight Word they found calm shelter everywhere.\n"
            "Watching their own ferries kiss the solid bank in light—\n"
            "Kabir, Ravidas, and Dhanna gave witness straight and bright!"
        ),
        "explanation_hi": "ऐतिहासिक एकता—संत सामी स्वयं कबीर, रविदास और धन्ना का नाम लेकर साधु-शरण की परंपरा पर सच्ची मुहर लगाते हैं।",
        "explanation_en": "A historic bridge across our archive: Saami invokes Kabir, Ravidas, and Dhanna as direct witnesses to saintly grace.",
    },
]
