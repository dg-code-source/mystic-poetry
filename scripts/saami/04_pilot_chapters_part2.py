#!/usr/bin/env python3
"""Verified Part 2 pilot chapters for Saami Ja Sloka:
  - Bhakti (#1-10, san_0570.pdf pp.510-513, book pp.1-4)
  - Mahabbat (#7-16, san_0570.pdf pp.650-653, book pp.141-144)
  - Suhagani (#10-18, san_0570.pdf pp.780-782, book pp.271-273)

All Hindi and English translations and commentaries are newly authored.
Zero Perso-Arabic codepoints anywhere; zero Devanagari in English/Roman fields.
"""
from __future__ import annotations

BHAKTI_CHAPTER_META = {
    "uid": "saami_ang_03_bhakti",
    "genre": "bhakti",
    "genre_label": "भगती",
    "id": 3,
    "title": "भगती प्रकरण 1: भगति पदु पारिया, सामी अथेई सभु खों",
    "theme": "निष्काम भक्ति, समता और आत्म-समर्पण (भाग 2, श्लोक 1–10)",
    "theme_en": "Selfless Devotion, Equality and Surrender (Part 2, Slokas 1–10)",
    "tags": ["bhakti", "devotion", "equality", "surrender", "satguru", "part-2"],
    "source_ref": "san_0570 Part 2, book pp. 1–4 (PDF pp. 510–513), Bhakti #1–10",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (भगती प्रकरण, श्लोक 1–10)\n"
        "1. **अहं-नाश और भक्ति की श्रेष्ठता**: श्लोक 1–3 स्पष्ट करते हैं कि भक्ति सबसे ऊँचा पद है, क्योंकि इसमें 'ममता' और 'ख़ुदी' (अहंकार) मिटकर अज्ञान का अंधेरा दूर होता है और जीव संसार में रहकर भी कमल के पत्ते की भाँति निर्लिप्त रहता है।\n"
        "2. **जाति-निरपेक्ष संत-परंपरा**: श्लोक 4 ऐतिहासिक दृष्टि से अत्यंत महत्त्वपूर्ण है—सामी ने रविदास (चमार), कबीर (जुलाहा), दादू (पिंजारा) और सैण (नाई) का सम्मानपूर्वक स्मरण कर सिद्ध किया है कि सच्ची भक्ति से ऊँच-नीच सभी तर गए।\n"
        "3. **शास्त्र-ज्ञान बनाम अनुभव-भक्ति**: श्लोक 5–9 वेदों, पुराणों और गीता के शुष्क पाठ की अपेक्षा हृदय की प्रेममयी भक्ति को सर्वोच्च मानते हैं। श्लोक 10 में भक्ति को बिना बीज उगने वाले वट-वृक्ष (कड़वक/वट) की तरह अखंड बताया गया है।"
    ),
}

BHAKTI_SLOKAS = [
    {
        "sloka_num": 1,
        "book_page": 1,
        "pdf_page": 510,
        "variants_note": "san_0570 Part 2 p.1 fn.1 glosses 'pariya' as supreme/great; fn.2 'vado' (great)",
        "lines_dev": [
            "भगति पदु पारिया, सामी अथेई सभु खों,",
            "छॾी पुछ तन्हिं खों, ममता जनि मारी,",
            "पाई गियानि गुरूअ जी, थिया दोसत दरबारी,",
            "ख़ुदी ख़ुवारी, कढी ॾनाऊं पाणखे।",
        ],
        "lines_roman": [
            "bhagati padu pāriyā, sāmī atheī sabhu khoṁ,",
            "chaɗī pucha tanhiṁ khoṁ, mamatā jani mārī,",
            "pāī giyāni gurūa jī, thiyā dosata darabārī,",
            "ḵhudī ḵhuvārī, kaḍhī ɗanāūṁ pāṇakhe.",
        ],
        "hi": [
            "ओ सामी! भक्ति का पद सबसे ऊँचा और महान है,",
            "जिन्होंने ममता (अहं-भाव) को मार डाला, उन पर यह कृपा बरसी,",
            "गुरु का ज्ञान पाकर वे प्रभु-दरबार के प्रिय मित्र बन गए,",
            "और उन्होंने अपने भीतर से ख़ुदी और दीनता की मैल निकाल फेंकी।",
        ],
        "en": [
            "Supreme above all is the station of devotion, O Saami,",
            "All inquiry drops away for those who have slain possessiveness,",
            "Receiving the Guru's wisdom, they become friends in the royal court,",
            "Having swept ego and wretchedness utterly out of themselves.",
        ],
    },
    {
        "sloka_num": 2,
        "book_page": 1,
        "pdf_page": 510,
        "variants_note": "san_0570 fn.3 'visaha' (faith), fn.4 'vishva/jahan' (world)",
        "lines_dev": [
            "भगति पदु पारिया, पातो जंहिं परतीति सां,",
            "मिटी तंहिं जी मन मों, ख़ुदी ख़ुवारी,",
            "सामी करे सभ खे, निहुरे निज़ारी,",
            "ॼाणी विसु सारी, चमतकारु चेतन जो।",
        ],
        "lines_roman": [
            "bhagati padu pāriyā, pāto jaṁhiṁ paratīti sāṁ,",
            "miṭī taṁhiṁ jī mana moṁ, ḵhudī ḵhuvārī,",
            "sāmī kare sabha khe, nihure nizārī,",
            "ʄāṇī visu sārī, camatakāru cetana jo.",
        ],
        "hi": [
            "जिसने सच्चे विश्वास से भक्ति का यह परम पद पा लिया,",
            "उसके मन से अहंकार और क्लेश पूरी तरह मिट गए,",
            "सामी कहते हैं कि वह विनम्रता से सबके आगे झुककर सबको देखता है,",
            "और संपूर्ण विश्व को एक चेतन सत्ता का चमत्कार जान लेता है।",
        ],
        "en": [
            "Whoever attained the lofty state of devotion with true trust,",
            "Saw ego and distress vanish completely from the mind,",
            "Says Saami, bowing in humility before all creation,",
            "They recognize the entire cosmos as the wonder of pure Consciousness.",
        ],
    },
    {
        "sloka_num": 3,
        "book_page": 1,
        "pdf_page": 510,
        "variants_note": "san_0570 fn.5 'akas' (sky), fn.6 'deha kansiva' (apart from body)",
        "lines_dev": [
            "भगति पदु पारो, पातो जंहिं परतीति सां,",
            "मिटियो तंहिंजे मन मों, अविदिया अंधारो,",
            "लहे ॾनाईं लख में, सामी जगु सारो,",
            "नभ जान नियारो, रहे बिदेही देह में।",
        ],
        "lines_roman": [
            "bhagati padu pāro, pāto jaṁhiṁ paratīti sāṁ,",
            "miṭiyo taṁhiṁje mana moṁ, avidiyā aṁdhāro,",
            "lahe ɗanāīṁ lakha meṁ, sāmī jagu sāro,",
            "nabha jāna niyāro, rahe bidehī deha meṁ.",
        ],
        "hi": [
            "जिसने विश्वास से भक्ति का ऊँचा पद प्राप्त किया,",
            "उसके मन से अज्ञान का घोर अंधकार मिट गया,",
            "सामी कहते हैं कि उसने आकाश की भाँति सारे जगत को देख लिया,",
            "और देह में रहते हुए भी वह आकाश की तरह निर्लिप्त और विदेही रहता है।",
        ],
        "en": [
            "Whoever gained the transcendent state of devotion through trust,",
            "Had the darkness of ignorance erased from the heart,",
            "Says Saami, in a single flash they beheld the entire world,",
            "Abiding inside the body yet untouched and bodiless like the sky.",
        ],
    },
    {
        "sloka_num": 4,
        "book_page": 2,
        "pdf_page": 511,
        "variants_note": "san_0570 p.2 fn.1-5: identifies Ravidas (chamar), Kabir (julaha), Dadu (pinjara), Sain (nai)",
        "lines_dev": [
            "वॾी वॾाई, सामी ॼाणु भगति जी,",
            "नीच ऊच थिया केतरा, करे कमाई,",
            "धना चमार जुलाहा, पींजारा नाई,",
            "जंहिनि लियो लाई, से सभेई सुधिरिया।",
        ],
        "lines_roman": [
            "vaɗī vaɗāī, sāmī ʄāṇu bhagati jī,",
            "nīca ūca thiyā ketarā, kare kamāī,",
            "dhanā camāra julāhā, pīṁjārā nāī,",
            "jaṁhini liyo lāī, se sabheī sudhiriyā.",
        ],
        "hi": [
            "ओ सामी! भक्ति की महिमा को बहुत बड़ी जानो,",
            "सच्ची साधना की कमाई से कितने ही (समाज में) छोटे माने गए जन ऊँचे हो गए,",
            "चमार (रविदास), जुलाहा (कबीर), पिंजारा (दादू), और नाई (सैण) आदि,",
            "जिन्होंने सच्ची लगन लगाई, वे सभी उद्धार को प्राप्त हो गए।",
        ],
        "en": [
            "Know how vast is the glory of devotion, O Saami,",
            "Through sincere inner practice, how many deemed lowly rose supreme,",
            "Cobbler, weaver, cotton-carder, barber, and blessed seekers,",
            "All who fixed true longing on the Divine were wholly redeemed.",
        ],
    },
    {
        "sloka_num": 5,
        "book_page": 2,
        "pdf_page": 511,
        "variants_note": "san_0570 p.2 fn.6-10: 4 Vedas, 18 Puranas, Siddhas, bhartar (husband), niścint (carefree)",
        "lines_dev": [
            "बिना भगति भगवंत, ॻालहियूं सभ कूड़ियूं अथेई,",
            "वेद पुराण सिध देवता, पुछी ॾिसु गुर संत,",
            "नारी बालक न छुटे, बिना क्रिया कंत,",
            "सामी सदा अचिंत, परचे थियो प्रिनि सां।",
        ],
        "lines_roman": [
            "binā bhagati bhagavaṁta, ɠālahiyūṁ sabha kūṛiyūṁ atheī,",
            "veda purāṇa sidha devatā, puchī ɗisu gura saṁta,",
            "nārī bālaka na chuṭe, binā kriyā kaṁta,",
            "sāmī sadā aciṁta, parace thiyo prini sāṁ.",
        ],
        "hi": [
            "भगवान की भक्ति के बिना सारी बातें झूठी और खोखली हैं,",
            "वेद, पुराण, सिद्ध और देवताओं—चाहे गुरु-संतों से पूछ देख लो,",
            "जैसे पति की कृपा बिना नारी का कल्याण अधूरा है,",
            "वैसे ही सामी कहते हैं कि प्रियतम में लीन साधक सदा निश्चिंत रहता है।",
        ],
        "en": [
            "Without devotion to the Lord, all talk rings hollow and false,",
            "Ask the Vedas, Puranas, sages, gods, gurus, and saints alike,",
            "As a household finds no fulfillment without the Lord's own grace,",
            "Says Saami, one absorbed in the Beloved abides forever carefree.",
        ],
    },
    {
        "sloka_num": 6,
        "book_page": 3,
        "pdf_page": 512,
        "variants_note": "san_0570 p.3 fn.1-2: 'visahi' (faithful), 'hazir samhu' (present before)",
        "lines_dev": [
            "भगति रे भगवानु, कंहिं पातो कीनकी,",
            "तोड़े वेद पुराण पढ़े करे, किनि गीता जो गियानु,",
            "समझी ॾिसु सामी चई, तूं कढी ग़ैर गुमानु,",
            "विसासी विदमानु, परचे लग़ा वञे पिरीअ जी।",
        ],
        "lines_roman": [
            "bhagati re bhagavānu, kaṁhiṁ pāto kīnakī,",
            "toṛe veda purāṇa paṛhe kare, kini gītā jo giyānu,",
            "samajhī ɗisu sāmī caī, tūṁ kaḍhī ġhaira gumānu,",
            "visāsī vidamānu, parace laġā vañe pirīa jī.",
        ],
        "hi": [
            "भक्ति के बिना किसी ने भी भगवान को नहीं पाया,",
            "भले ही कोई वेद-पुराण पढ़े या गीता का ज्ञान बखानता रहे,",
            "सामी कहते हैं—पर-भाव का घमंड निकालकर समझ देख,",
            "विश्वासी ही प्रत्यक्ष प्रियतम के साथ प्रेम में रमता जाता है।",
        ],
        "en": [
            "Without devotion, no one has ever attained the Lord,",
            "Though one recite Vedas, Puranas, or discourse on the Gita,",
            "Understand this, says Saami: cast out the pride of otherness,",
            "Only the trusting seeker walks intimately with the ever-present Beloved.",
        ],
    },
    {
        "sloka_num": 7,
        "book_page": 3,
        "pdf_page": 512,
        "variants_note": "san_0570 p.3 fn.3 'bhartar' (husband); 3-line sloka",
        "lines_dev": [
            "भगति रे भगवंतु, कंहिं पातो कीनकी,",
            "साती नारि सुलखणी, जंहिं रिझायो कंतु,",
            "सामी संतु महंतु, परचे ऐं परचो रहे।",
        ],
        "lines_roman": [
            "bhagati re bhagavaṁtu, kaṁhiṁ pāto kīnakī,",
            "sātī nāri sulakhaṇī, jaṁhiṁ rijhāyo kaṁtu,",
            "sāmī saṁtu mahaṁtu, parace aiṁ paraco rahe.",
        ],
        "hi": [
            "भक्ति के बिना किसी ने भी भगवान को नहीं पाया,",
            "धन्य है वह सुलक्षणी सती नारी जिसने अपने पति को रिझा लिया,",
            "सामी कहते हैं—वही संत और महंत है जो सदा प्रभु से परिचित और प्रसन्न रहता है।",
        ],
        "en": [
            "Without devotion, no one has ever reached the Supreme Lord,",
            "Blessed is the virtuous bride-soul who wins her Beloved's delight,",
            "Says Saami, true saint and master is one ever reconciled in Him.",
        ],
    },
    {
        "sloka_num": 8,
        "book_page": 3,
        "pdf_page": 512,
        "variants_note": "san_0570 p.3 clean witness text",
        "lines_dev": [
            "भगति बिना भगवानु, कंहिं पातो कीनकी,",
            "साख ॾेई सोधी सची, साधूजनु सुॼाणु,",
            "जाॻी ॾिनो जंहिं जोति में, सामी सभु जहानु,",
            "सदा निर अभिमानु, विरले वेद विचार सां।",
        ],
        "lines_roman": [
            "bhagati binā bhagavānu, kaṁhiṁ pāto kīnakī,",
            "sākha ɗeī sodhī sacī, sādhūjanu suʄāṇu,",
            "jāɠī ɗino jaṁhiṁ joti meṁ, sāmī sabhu jahānu,",
            "sadā nira abhimānu, virale veda vicāra sāṁ.",
        ],
        "hi": [
            "भक्ति के बिना किसी ने भगवान को नहीं पाया,",
            "सच्चे ज्ञानी साधुजन यह प्रमाण और गवाही देते हैं,",
            "कि जिसने जागकर उस एक ज्योति में संपूर्ण जगत को देख लिया,",
            "वह सामी वेदों के सार-विचार से सदा निरभिमानी बना रहता है।",
        ],
        "en": [
            "Without devotion, no one has ever found the Lord,",
            "So testify the wise saints with pure, tested witness,",
            "One who awakens to behold the whole world in that single Light,",
            "Remains ever humble, says Saami, grounded in rare Vedic contemplation.",
        ],
    },
    {
        "sloka_num": 9,
        "book_page": 3,
        "pdf_page": 512,
        "variants_note": "san_0570 p.3 clean witness text",
        "lines_dev": [
            "भगति बिना भगवानु, कंहिं पातो कीनकी,",
            "समझे को सामी चई, निहे निर अभिमानु,",
            "जंहिंखे ॾिनो सतिगुरूअ, दिखिया दरसनु दानु,",
            "करे अमरतु पानु, अस्थित थियो आकास जान।",
        ],
        "lines_roman": [
            "bhagati binā bhagavānu, kaṁhiṁ pāto kīnakī,",
            "samajhe ko sāmī caī, nihe nira abhimānu,",
            "jaṁhiṁkhe ɗino satigurūa, dikhiyā darasanu dānu,",
            "kare amaratu pānu, asthita thiyo ākāsa jāna.",
        ],
        "hi": [
            "भक्ति के बिना किसी ने भगवान को नहीं पाया,",
            "सामी कहते हैं कि यह भेद कोई निरभिमानी साधक ही समझता है,",
            "जिसे सतगुरु ने दीक्षा और दर्शन का दान दिया है,",
            "वह अमृतपान कर आकाश की भाँति अचल और स्थिर हो जाता है।",
        ],
        "en": [
            "Without devotion, no one has ever found the Lord,",
            "Only a humble heart understands this, says Saami,",
            "The one bestowed initiation and vision by the true Guru,",
            "Drinks the nectar of immortality and grows vast and still like the sky.",
        ],
    },
    {
        "sloka_num": 10,
        "book_page": 4,
        "pdf_page": 513,
        "variants_note": "san_0570 p.4 fn.1-2: 'bad jo vanu' (banyan growing without visible seed); 'janhin' (Ko); 'dhako' (Ko)",
        "lines_dev": [
            "भगति जो कड़को, पातो जनि परतीति सां,",
            "वधी तन जो वणु थियो, जीअं बटु बीजु न को,",
            "अलथी पहर अंदरि में, लायो लनि लको,",
            "मोटे जम झटको, से सामी काइनि कीन की।",
        ],
        "lines_roman": [
            "bhagati jo kaṛako, pāto jani paratīti sāṁ,",
            "vadhī tana jo vaṇu thiyo, jīaṁ baṭu bīju na ko,",
            "alathī pahara aṁdari meṁ, lāyo lani lako,",
            "moṭe jama jhaṭako, se sāmī kāini kīna kī.",
        ],
        "hi": [
            "जिन्होंने विश्वास से भक्ति का छोटा-सा कण भी पा लिया,",
            "वह बढ़कर वट-वृक्ष बन गया—मानो बिना किसी दिखते बीज के विशाल वृक्ष उगा हो,",
            "अंतःकरण के भीतर ही प्रेम का अखंड ध्यान लग गया,",
            "सामी कहते हैं—उनके निकट फिर काल (यमराज) का झटका कभी नहीं आता।",
        ],
        "en": [
            "Those who received even a tiny seed of devotion in faith,",
            "Saw it grow vast like a banyan needing no visible seed,",
            "Within the inner sanctum a ceaseless flame of longing caught hold,",
            "Says Saami, the sudden strike of Death can touch them no more.",
        ],
    },
]

MAHABBAT_CHAPTER_META = {
    "uid": "saami_ang_04_mahabbat",
    "genre": "mahabbat",
    "genre_label": "महब्बत",
    "id": 4,
    "title": "महब्बत प्रकरण 1: महब्बति मजलिस, परचे कई पाण में",
    "theme": "दिव्य प्रेम, सहज समाधि और वेदांत-सूफी समन्वय (भाग 2, श्लोक 7–16)",
    "theme_en": "Divine Love, Spontaneous Union and Sufi-Vedanta Synthesis (Part 2, Slokas 7–16)",
    "tags": ["mahabbat", "love", "sufi", "vedanta", "sahaj", "part-2"],
    "source_ref": "san_0570 Part 2, book pp. 141–144 (PDF pp. 650–653), Mahabbat #7–16",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (महब्बत प्रकरण, श्लोक 7–16)\n"
        "1. **प्रेम की मजलिस और सहज स्वरूप**: श्लोक 7–9 में सामी सूफी और वेदांत शब्दावली का अद्भुत संगम करते हैं—'अद्वैत', 'सहज सरूप', 'अर्श', 'ग़लतान' और 'साखी' एक साथ प्रवाहित हैं।\n"
        "2. **लोभ-रहित अंतर्दर्शन**: श्लोक 10–11 में बताया गया है कि प्रेम के गोताखोर बिना किसी लालच के अगम्य रत्न पाते हैं और वहदत (अद्वैत) की पुकार सुनकर संसार के संशय छोड़ देते हैं।\n"
        "3. **वेदांत वचन और अद्वैत दर्शन**: श्लोक 12–16 में गुरु से वेदांत-वचन सुनकर साधक स्वयं को संसार से अलग नहीं बल्कि सर्वत्र प्रियतम के सम्मुख (सन्मुख) देखता है।"
    ),
}

MAHABBAT_SLOKAS = [
    {
        "sloka_num": 7,
        "book_page": 141,
        "pdf_page": 650,
        "variants_note": "san_0570 p.141 clean witness text; 3-line sloka",
        "lines_dev": [
            "महब्बति मजलिस, परचे कई पाण में,",
            "बोलिनि वाक विसाह जा, सामी साणु रहस,",
            "माणे दर दरस, अस्थित थिया आकास जान।",
        ],
        "lines_roman": [
            "mahabbati majalisa, parace kaī pāṇa meṁ,",
            "bolini vāka visāha jā, sāmī sāṇu rahasa,",
            "māṇe dara darasa, asthita thiyā ākāsa jāna.",
        ],
        "hi": [
            "दिव्य प्रेम की सभा में वे अपने निज स्वरूप से परिचित होकर जुड़ गए,",
            "सामी कहते हैं—वे विश्वास और आनंद के वचन बोलते हैं,",
            "द्वार-दर्शन का रस भोगते हुए वे आकाश की भाँति अचल हो गए।",
        ],
        "en": [
            "In the assembly of divine Love, they grew reconciled within the Self,",
            "Speaking words of trust and joy, says Saami,",
            "Relishing the vision at the threshold, they grew steady as the sky.",
        ],
    },
    {
        "sloka_num": 8,
        "book_page": 141,
        "pdf_page": 650,
        "variants_note": "san_0570 p.141 fn.1 'mauji/bujha', fn.2 'svabhavika', fn.3 'izzat'; alt line 3 in Ko",
        "lines_dev": [
            "महब्बती मस्तानु, लथड़ा सहज सरूप में,",
            "बिना सिक सॼण जी, ॿी सुधि रखिनि कान,",
            "अरपिया अजीब खे, तनु मनु धनु पति परान,",
            "सदा रहनि ग़लतान, सामी सुमरिनि सां।",
        ],
        "lines_roman": [
            "mahabbatī mastānu, lathaṛā sahaja sarūpa meṁ,",
            "binā sika saʄaṇa jī, ɓī sudhi rakhini kāna,",
            "arapiyā ajība khe, tanu manu dhanu pati parāna,",
            "sadā rahani ġalatāna, sāmī sumarini sāṁ.",
        ],
        "hi": [
            "प्रेम में मतवाले साधक अपने सहज स्वरूप में उतर चुके हैं,",
            "प्रियतम की तड़प के बिना उन्हें किसी अन्य की सुध नहीं रहती,",
            "उन्होंने उस अद्भुत स्वामी को तन, मन, धन, मान और प्राण अर्पित कर दिए,",
            "और सामी कहते हैं—सदा प्रेम-स्मरण में डूबे रहते हैं।",
        ],
        "en": [
            "Intoxicated with Love, they descend into their natural Self,",
            "Beyond longing for the Beloved, they keep no other thought,",
            "To the Wonder they offered body, mind, wealth, honor, and breath,",
            "Forever immersed, says Saami, in tender remembrance.",
        ],
    },
    {
        "sloka_num": 9,
        "book_page": 141,
        "pdf_page": 650,
        "variants_note": "san_0570 p.141 clean witness text",
        "lines_dev": [
            "महब्बती मस्ताना, परचा रहनि पाण में,",
            "बिना सिक सॼण जी, ॿी सुधि रखिनि कान,",
            "अथेई पहर अर्श में, जंहिं रे ज़बान,",
            "जगु ॼाणी नादान, सामी साखी सभु जा।",
        ],
        "lines_roman": [
            "mahabbatī mastānā, paracā rahani pāṇa meṁ,",
            "binā sika saʄaṇa jī, ɓī sudhi rakhini kāna,",
            "atheī pahara arśa meṁ, jaṁhiṁ re zabāna,",
            "jagu ʄāṇī nādāna, sāmī sākhī sabhu jā.",
        ],
        "hi": [
            "प्रेम के मतवाले अपने निज स्वरूप में ही रमे रहते हैं,",
            "प्रियतम की लगन के सिवा वे और किसी की सुध नहीं रखते,",
            "वे आठों पहर उस परम आकाश (अर्श) में बसते हैं जहाँ वाणी मौन है,",
            "और सारे जगत को नादान समझकर, सामी, सबके साक्षी बने रहते हैं।",
        ],
        "en": [
            "The lovers of the Divine abide content within the Self,",
            "Holding no awareness apart from yearning for the Beloved,",
            "Every watch of the day they dwell in the wordless highest heaven,",
            "Seeing the restless world as naive, Saami stands witness to all.",
        ],
    },
    {
        "sloka_num": 10,
        "book_page": 142,
        "pdf_page": 651,
        "variants_note": "san_0570 p.142 fn.1 'muṛi' (again/bundle)",
        "lines_dev": [
            "महब्बतिनि मारड़ी, लधी लख अगम जी,",
            "तिंहिं लाई लालु लिया, तमा रे तारी,",
            "ॻालह न करिनि गुझ जी, सामी उघारी,",
            "ॾिसनि ॾिहाड़ी, पंहिंजी अखिनि पाण खे।",
        ],
        "lines_roman": [
            "mahabbatini māraṛī, ladhī lakha agama jī,",
            "tiṁhiṁ lāī lālu liyā, tamā re tārī,",
            "ɠālaha na karini gujha jī, sāmī ughārī,",
            "ɗisani ɗihāṛī, paṁhiṁjī akhini pāṇa khe.",
        ],
        "hi": [
            "प्रेमियों ने अगम्य तत्त्व की अनमोल संपदा पा ली है,",
            "बिना किसी लालच के वे भीतर से मानो लाल-रत्न पा लेते हैं,",
            "सामी कहते हैं—वे उस गहरे रहस्य की बात खोलकर नहीं कहते,",
            "बस अपनी ही आँखों से प्रतिदिन निज स्वरूप को निहारते हैं।",
        ],
        "en": [
            "The true lovers found the priceless secret of the Unfathomable,",
            "Claiming the ruby of Love wholly free of greed,",
            "They never flaunt that hidden mystery openly, says Saami,",
            "Simply beholding the Self with their own eyes day by day.",
        ],
    },
    {
        "sloka_num": 11,
        "book_page": 142,
        "pdf_page": 651,
        "variants_note": "san_0570 p.142 fn.1-3: 'pavitra' (pure), 'ishwar' (God)",
        "lines_dev": [
            "बिना पाकीअ पाक, कंहिं पातो कीनकी,",
            "समझे को सामी चई, महब्बती मुश्ताक़ु,",
            "चढ़े जंहिं अर्श ते, ॿुधो वहदत वाकु,",
            "छॾे संसो साकु, जुदा थियो जहान खों।",
        ],
        "lines_roman": [
            "binā pākīa pāka, kaṁhiṁ pāto kīnakī,",
            "samajhe ko sāmī caī, mahabbatī muśtāqu,",
            "caṛhe jaṁhiṁ arśa te, ɓudho vahadata vāku,",
            "chaɗe saṁso sāku, judā thiyo jahāna khoṁ.",
        ],
        "hi": [
            "अंतःकरण की पवित्रता बिना किसी ने भी परम पवित्र को नहीं पाया,",
            "सामी कहते हैं—इसे कोई प्रेमी-अनुरागी साधक ही समझता है,",
            "जो उच्चतम स्तर पर चढ़कर अद्वैत (वहदत) का वचन सुन लेता है,",
            "वह सारे संशय और सांसारिक संबंध छोड़कर जगत से अलग हो जाता है।",
        ],
        "en": [
            "Without purity of heart, none has reached the Pure One,",
            "Only an ardent lover understands this, says Saami,",
            "Rising to the height to hear the single word of Oneness,",
            "Casting off doubt and ties, standing apart from the fleeting world.",
        ],
    },
    {
        "sloka_num": 12,
        "book_page": 142,
        "pdf_page": 651,
        "variants_note": "san_0570 p.142 fn.4 'mudda' (aim/desire), fn.5 'suddha giyan'",
        "lines_dev": [
            "बानियूं जंहिं ॿुधा, विही वाक वेदांत जा,",
            "परचे कई तंहिं पांहिंजी, महब्बती मुद्दा,",
            "पीती पियारी पुरी करे, सभ खे सम सदा,",
            "जानीअ खों जुदा, कंहिंखे ॼाणी कीनकी।",
        ],
        "lines_roman": [
            "bāniyūṁ jaṁhiṁ ɓudhā, vihī vāka vedāṁta jā,",
            "parace kaī taṁhiṁ pāṁhiṁjī, mahabbatī muddā,",
            "pītī piyārī purī kare, sabha khe sama sadā,",
            "jānīa khoṁ judā, kaṁhiṁkhe ʄāṇī kīnakī.",
        ],
        "hi": [
            "जिसने बैठकर वेदांत की पावन वाणियाँ सुनीं,",
            "उसने अपने भीतर ही प्रेम का परम लक्ष्य साध लिया,",
            "प्रेम-प्याला पीकर वह सदा सबके प्रति समदर्शी बना रहता है,",
            "और अपने प्रियतम से अलग किसी को भी नहीं जानता।",
        ],
        "en": [
            "Whoever sat and heard the sacred words of Vedanta,",
            "Fulfilled their very heart's aim in love within,",
            "Drinking the cup, they remain forever equal toward all,",
            "Knowing no one at all as separate from the Beloved.",
        ],
    },
    {
        "sloka_num": 13,
        "book_page": 143,
        "pdf_page": 652,
        "variants_note": "san_0570 p.143 clean witness text",
        "lines_dev": [
            "वेदांती सभि वाक, बोलिनि बेहद बोध जा,",
            "समझे थिया सामी चई, महब्बती मुश्ताक़,",
            "चढ़िया चिंत चित ते, ख़ियालु करे सभ ख़ाक,",
            "परचा रहनि पाक, पाण वराई पाण सां।",
        ],
        "lines_roman": [
            "vedāṁtī sabhi vāka, bolini behada bodha jā,",
            "samajhe thiyā sāmī caī, mahabbatī muśtāqa,",
            "caṛhiyā ciṁta cita te, ḵhiyālu kare sabha ḵhāka,",
            "paracā rahani pāka, pāṇa varāī pāṇa sāṁ.",
        ],
        "hi": [
            "सभी वेदांती असीम बोध के वचन बोलते हैं,",
            "सामी कहते हैं—वे समझकर सच्चे प्रेमी अनुरागी बन गए,",
            "सभी व्यर्थ कल्पनाओं को राख करके वे परम चेतन अवस्था पर चढ़ गए,",
            "और अपने ही साथ अपना मन मिलाकर पवित्र तथा प्रसन्न रहते हैं।",
        ],
        "en": [
            "All knowers of Vedanta speak words of boundless awakening,",
            "Understanding deeply, says Saami, they become ardent lovers,",
            "Reducing every fleeting fancy to dust, they rise in pure thought,",
            "Abiding spotless and reconciled, turning the Self back to the Self.",
        ],
    },
    {
        "sloka_num": 14,
        "book_page": 143,
        "pdf_page": 652,
        "variants_note": "san_0570 p.143 fn.1 'matlab/ma'na' (meaning)",
        "lines_dev": [
            "जाॻी जंहिं ॿुधा, विध सां वाक गुरूअ जा,",
            "समझे तंहिं सामी चई, की महब्बतीअ मुद्दा,",
            "कढी लथी कीनकी, जानीअ खों जुदा,",
            "बिया रसनि मंझि रुधा, दूरि रहिया दीदार खों।",
        ],
        "lines_roman": [
            "jāɠī jaṁhiṁ ɓudhā, vidha sāṁ vāka gurūa jā,",
            "samajhe taṁhiṁ sāmī caī, kī mahabbatīa muddā,",
            "kaḍhī lathī kīnakī, jānīa khoṁ judā,",
            "biyā rasani maṁjhi rudhā, dūri rahiyā dīdāra khoṁ.",
        ],
        "hi": [
            "जिसने जागकर और विधिपूर्वक गुरु के वचन सुने,",
            "सामी कहते हैं—उसने प्रेम के असली अभिप्राय को समझ लिया,",
            "वह फिर कभी प्रियतम से अलग नहीं ठहरता,",
            "जबकि अन्य लोग विषयों के रसों में उलझकर दर्शन से दूर रह जाते हैं।",
        ],
        "en": [
            "Whoever awakened and listened closely to the Guru's words,",
            "Grasped, says Saami, the true meaning of divine Love,",
            "Never again standing apart from the Beloved,",
            "While others, caught in lesser pleasures, stay far from the vision.",
        ],
    },
    {
        "sloka_num": 15,
        "book_page": 143,
        "pdf_page": 652,
        "variants_note": "san_0570 p.143 clean witness text",
        "lines_dev": [
            "जाॻी ॾिनो जनि, दरसनु दिब अजीब जो,",
            "से महब्बती मुश्ताक़ जन, पलक न पासो कनि,",
            "ॼाणु विञाई पांहिंजी, तनु तनु सिक सिकनि,",
            "रता रंगि रहनि, सामी सुप्रिनि जी।",
        ],
        "lines_roman": [
            "jāɠī ɗino jani, darasanu diba ajība jo,",
            "se mahabbatī muśtāqa jana, palaka na pāso kani,",
            "ʄāṇu viñāī pāṁhiṁjī, tanu tanu sika sikani,",
            "ratā raṁgi rahani, sāmī suprini jī.",
        ],
        "hi": [
            "जिन्होंने जागकर उस अद्भुत दिव्य सत्ता का दर्शन पा लिया,",
            "वे अनुरागी प्रेमी पलक झपकते भर को भी मुँह नहीं मोड़ते,",
            "अपनी चतुरई व अहं गँवाकर रोम-रोम से तड़पते रहते हैं,",
            "और सामी कहते हैं—सदा प्रियतम के रंग में रँगे रहते हैं।",
        ],
        "en": [
            "Those who awakened to behold that wondrous divine Vision,",
            "As ardent lovers do not turn away for a single blink,",
            "Losing all cleverness of self, longing through every fiber,",
            "They stay steeped, says Saami, in the color of the Beloved.",
        ],
    },
    {
        "sloka_num": 16,
        "book_page": 144,
        "pdf_page": 653,
        "variants_note": "san_0570 p.144 clean witness text",
        "lines_dev": [
            "महब्बति मठाई, मिली मुलह अपार सां,",
            "वञी पुछो तनि खों, ॾिनी जनि खाई,",
            "चढ़िया अनित अच ते, विञाई वाई,",
            "सामी सदाई, सन्मुख ॾिसनि सुप्रिनि।",
        ],
        "lines_roman": [
            "mahabbati maṭhāī, milī mulaha apāra sāṁ,",
            "vañī pucho tani khoṁ, ɗinī jani khāī,",
            "caṛhiyā anita aca te, viñāī vāī,",
            "sāmī sadāī, sanmukha ɗisani suprini.",
        ],
        "hi": [
            "प्रेम की यह मिठास अनमोल मूल्य चुकाने पर ही मिली है,",
            "जाकर उनसे पूछो जिन्होंने इसे भीतर से चखा है,",
            "वाणी को मौन कर वे असीम अवस्था पर चढ़ गए हैं,",
            "और सामी कहते हैं—वे सदैव प्रियतम को अपने सन्मुख देखते हैं।",
        ],
        "en": [
            "The sweetness of Love is won only at a boundless price,",
            "Go ask those who have tasted it within,",
            "Leaving chatter behind, they rose to the infinite state,",
            "And forever, says Saami, behold the Beloved face to face.",
        ],
    },
]

SUHAGANI_CHAPTER_META = {
    "uid": "saami_ang_05_suhagani",
    "genre": "suhagani",
    "genre_label": "सुहागणि",
    "id": 5,
    "title": "सुहागणि प्रकरण 1: सुहागणि साई, कांधु जंहिंजी कंझ में",
    "theme": "सुहागणि जीवात्मा, विनम्रता और प्रभु-मिलन (भाग 2, श्लोक 10–18)",
    "theme_en": "The Blessed Bride-Soul, Humility and Divine Union (Part 2, Slokas 10–18)",
    "tags": ["suhagani", "bride-soul", "viraha", "humility", "union", "part-2"],
    "source_ref": "san_0570 Part 2, book pp. 271–273 (PDF pp. 780–782), Suhagani #10–18",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (सुहागणि प्रकरण, श्लोक 10–18)\n"
        "1. **अंतःकरण का सुहाग**: सामी जीवात्मा को 'सुहागणि' (सौभाग्यवती वधू) और परमात्मा को 'कांधु / कंतु / भरतार' (पति) के मधुर रूपक में चित्रित करते हैं। बाह्य शृंगार नहीं, बल्कि 'ममता की मैल' धोकर अंतर्मुखी नम्रता ही सच्चा शृंगार है।\n"
        "2. **सिंधी ऋतु-बिंब (सावण, मांग्ह, मंघर)**: श्लोक 11 में सिंध के ऋतु-चक्र (जल चढ़ने और उतरने के मास) का लोक-काव्य सौंदर्य आध्यात्मिक प्रेम की निरंतरता को व्यक्त करने के लिए पिरोया गया है।\n"
        "3. **हलीमी (विनम्रता) का हार**: श्लोक 16–18 में हजारों स्त्रियों के बाह्य शृंगार के विपरीत उस एक सुहागणि की महिमा है जिसने नम्रता का हार पहना—उसकी सेवा में ऋद्धियाँ-सिद्धियाँ दासियाँ बनकर खड़ी रहती हैं।"
    ),
}

SUHAGANI_SLOKAS = [
    {
        "sloka_num": 10,
        "book_page": 271,
        "pdf_page": 780,
        "variants_note": "san_0570 p.271 clean witness text; 3-line sloka",
        "lines_dev": [
            "सुहागणि साई, कांधु जंहिंजी कंझ में,",
            "ममता मैल अंदरि में, रखी न राई,",
            "सामी सदाई, पाणी मंझि बिनी रही।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, kāṁdhu jaṁhiṁjī kaṁjha meṁ,",
            "mamatā maila aṁdari meṁ, rakhī na rāī,",
            "sāmī sadāī, pāṇī maṁjhi binī rahī.",
        ],
        "hi": [
            "सच्ची सुहागणि वही है जिसके हृदय-आँगन में प्रियतम पति वास करते हैं,",
            "जिसने अपने भीतर ममता और अहंकार की राई-भर भी मैल नहीं रखी,",
            "सामी कहते हैं—वह सदैव प्रेम-रस में भीगी और लीन रहती है।",
        ],
        "en": [
            "She alone is the blessed bride whose Lord dwells in her embrace,",
            "Who kept not even a mustard-seed's stain of possessiveness within,",
            "Forever, says Saami, remaining steeped in the waters of union.",
        ],
    },
    {
        "sloka_num": 11,
        "book_page": 271,
        "pdf_page": 780,
        "variants_note": "san_0570 p.271 fn.1-3: Sindhi lunar months Sawan (5th), Mangh (11th), Manghar (9th)",
        "lines_dev": [
            "साई सुहागणि, कांधु जंहिंजी कंझ में,",
            "सोघे रखे साह खों, सामी महब्बत मां,",
            "उरे और अंहिंअ जी, अचे नितु आंति,",
            "जेहड़ी सम सावण, तेहड़ी मांग्ह मंघर में।",
        ],
        "lines_roman": [
            "sāī suhāgaṇi, kāṁdhu jaṁhiṁjī kaṁjha meṁ,",
            "soghe rakhe sāha khoṁ, sāmī mahabbata māṁ,",
            "ure aura aṁhiṁa jī, ace nitu āṁti,",
            "jehaṛī sama sāvaṇa, tehaṛī māṁgha maṁghara meṁ.",
        ],
        "hi": [
            "सच्ची सुहागणि वही है जिसके साथ प्रियतम सर्वदा बसते हैं,",
            "वह प्रेमपूर्वक अपने हर श्वास को संभाल कर (स्मरण में) रखती है,",
            "उसकी अंतरंग लगन का वेग सदा एक-सा उमड़ता रहता है,",
            "जैसा सावन के उफान में, वैसा ही माघ और अगहन के शांत जल में।",
        ],
        "en": [
            "Truly blessed is the bride whose Beloved stays inside her arms,",
            "Guarding every breath with tender devotion, says Saami,",
            "The tide of her longing rises constantly from within,",
            "Unchanging through flood-time Sawan and the calm of winter months.",
        ],
    },
    {
        "sloka_num": 12,
        "book_page": 271,
        "pdf_page": 780,
        "variants_note": "san_0570 p.271 fn.4 'pati' (husband)",
        "lines_dev": [
            "सुहागणि साई, जा पर पुचे खे पांहिंजी,",
            "बिना हार सींगार जी, कसम खे पाई,",
            "केहड़ी कढियां मुख सां, तंहिंजी वॾाई?",
            "सामी सदाई, मिली रहे महबूब सां।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, jā para puce khe pāṁhiṁjī,",
            "binā hāra sīṁgāra jī, kasama khe pāī,",
            "kehaṛī kaḍhiyāṁ mukha sāṁ, taṁhiṁjī vaɗāī?",
            "sāmī sadāī, milī rahe mahabūba sāṁ.",
        ],
        "hi": [
            "वही सुहागणि धन्य है जो अपने घर (अंतर्मन) में ही प्रियतम को पा लेती है,",
            "बिना किसी बाह्य हार और शृंगार के ही वह अपने स्वामी को प्राप्त करती है,",
            "उसकी महिमा मैं मुख से भला क्या बखान करूँ?",
            "सामी कहते हैं—वह सदैव प्रियतम से मिली रहती है।",
        ],
        "en": [
            "Blessed is the bride who reaches her own inner sanctuary,",
            "Winning her Lord without necklace or outward ornament,",
            "How could my lips ever tell the measure of her greatness?",
            "Forever, says Saami, she abides united with the Beloved.",
        ],
    },
    {
        "sloka_num": 13,
        "book_page": 272,
        "pdf_page": 781,
        "variants_note": "san_0570 p.272 clean witness text",
        "lines_dev": [
            "जेका कांधु कनी, परचे पांहिंजी कंझ में,",
            "सा माणे सुखु सुहाग जो, सदा मति मनी,",
            "कंहिंखे सले कीनकी, मुंहं सां ॻालह भनी,",
            "तारे कुल बणी, सोंहिनि सहेलिनि विच में।",
        ],
        "lines_roman": [
            "jekā kāṁdhu kanī, parace pāṁhiṁjī kaṁjha meṁ,",
            "sā māṇe sukhu suhāga jo, sadā mati manī,",
            "kaṁhiṁkhe sale kīnakī, muṁhaṁ sāṁ ɠālaha bhanī,",
            "tāre kula baṇī, soṁhini sahelini vica meṁ.",
        ],
        "hi": [
            "जो सखी अपने भीतर ही प्रियतम का ध्यान कर उनसे जुड़ जाती है,",
            "वह सदा स्थिर मन से सुहाग का परम सुख भोगती है,",
            "वह अपने मुख से किसी के आगे उस रहस्य का दिखावा नहीं करती,",
            "और सब सखियों के बीच सुशोभित होकर अपने कुल को तार देती है।",
        ],
        "en": [
            "The bride who welcomes her Lord and finds peace in His embrace,",
            "Enjoys the bliss of true union with a steadfast mind,",
            "She tells that secret to no one with bragging lips,",
            "And shines among her companions, redeeming her entire lineage.",
        ],
    },
    {
        "sloka_num": 14,
        "book_page": 272,
        "pdf_page": 781,
        "variants_note": "san_0570 p.272 clean witness text",
        "lines_dev": [
            "सुहागणि साई, जंहिंखे पिर पांहिंजो कियो,",
            "संसो भरमु छॾी करे, अदब में आई,",
            "काई कराई सभ खे, महब्बति मनाई,",
            "सामी सदाई, सन्मुख ॾिसे सुप्रिनि।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, jaṁhiṁkhe pira pāṁhiṁjo kiyo,",
            "saṁso bharamu chaɗī kare, adaba meṁ āī,",
            "kāī karāī sabha khe, mahabbati manāī,",
            "sāmī sadāī, sanmukha ɗise suprini.",
        ],
        "hi": [
            "वही सुहागणि धन्य है जिसे प्रियतम ने स्वयं अपना बना लिया,",
            "वह संशय और भ्रम त्यागकर सच्चे आदर (अदब) में स्थित हो गई,",
            "सब बाह्य चतुराई छोड़कर उसने केवल प्रेम को स्वीकार किया,",
            "सामी कहते हैं—वह सदैव प्रियतम को अपने सम्मुख देखती है।",
        ],
        "en": [
            "Blessed is the bride whom the Beloved has claimed as His own,",
            "Casting aside doubt and illusion, she stands in quiet reverence,",
            "Letting go of all cleverness, she honors only Love,",
            "And forever, says Saami, gazes straight upon the Beloved.",
        ],
    },
    {
        "sloka_num": 15,
        "book_page": 272,
        "pdf_page": 781,
        "variants_note": "san_0570 p.272 clean witness text",
        "lines_dev": [
            "सुहागणि साई, जंहिंखे सिक अंदर में,",
            "जाॻी करे जग सां, जीअंदे जुदाई,",
            "मारी कढी मन मों, ॿी सभ बियाई,",
            "सामी सदाई, मिली रहे महबूब सां।",
        ],
        "lines_roman": [
            "suhāgaṇi sāī, jaṁhiṁkhe sika aṁdara meṁ,",
            "jāɠī kare jaga sāṁ, jīaṁde judāī,",
            "mārī kaḍhī mana moṁ, ɓī sabha biyāī,",
            "sāmī sadāī, milī rahe mahabūba sāṁ.",
        ],
        "hi": [
            "वही सुहागणि धन्य है जिसके भीतर सच्ची तड़प और लगन है,",
            "वह जीते-जी ही जागकर सांसारिक मोह से अलग हो गई,",
            "उसने मन से द्वैत और पर-भाव की सारी भावना निकाल फेंकी,",
            "सामी कहते हैं—वह सदैव प्रियतम से मिलकर एक रहती है।",
        ],
        "en": [
            "Blessed is the bride who bears deep longing within her heart,",
            "Awakening in this very life to stand free from the world,",
            "Slaying and casting out every trace of duality from the mind,",
            "Forever, says Saami, she stays united with the Beloved.",
        ],
    },
    {
        "sloka_num": 16,
        "book_page": 273,
        "pdf_page": 782,
        "variants_note": "san_0570 p.273 clean witness text",
        "lines_dev": [
            "सुहागणि का हिक, ॿियूं सहसिनि कनि सींगारु थियूं,",
            "सामी सुप्रिनि जी, जंहिंखे सची सिक,",
            "पाताईं पुछी करे, आतम सुखु अधिक,",
            "ॿियूं सभि चईं चिक, थियूं भरम वराई मन मुखियूं।",
        ],
        "lines_roman": [
            "suhāgaṇi kā hika, ɓiyūṁ sahasini kani sīṁgāru thiyūṁ,",
            "sāmī suprini jī, jaṁhiṁkhe sacī sika,",
            "pātāīṁ puchī kare, ātama sukhu adhika,",
            "ɓiyūṁ sabhi caīṁ cika, thiyūṁ bharama varāī mana mukhiyūṁ.",
        ],
        "hi": [
            "हजारों सखियाँ बाहरी शृंगार करती हैं, पर सच्ची सुहागणि कोई एक ही होती है,",
            "ओ सामी! जिसके हृदय में प्रियतम के प्रति सच्ची लगन है,",
            "उसी ने भीतर पूछ-खोजकर असीम आत्मसुख पाया,",
            "शेष सब तो केवल दिखावा करती हुई भ्रम में ही मुँह मोड़े रह गईं।",
        ],
        "en": [
            "Thousands deck themselves out, yet true brides are rare as one,",
            "O Saami, the one who holds sincere yearning for the Beloved,",
            "Discovered within herself the highest bliss of the Self,",
            "While the rest merely talk in vanity, lost back in illusion.",
        ],
    },
    {
        "sloka_num": 17,
        "book_page": 273,
        "pdf_page": 782,
        "variants_note": "san_0570 p.273 clean witness text",
        "lines_dev": [
            "सहसिनि कनि सींगारु, सुहागणि का हिकड़ी,",
            "पातो जंहिं परतीति सां, हलीमीअ जो हारु,",
            "चढ़े सुकिति सेज ते, पीती नितु भरतारु,",
            "ॿियूं सभि थियिनि ख़ुवारु, सिक वराई सखियूं।",
        ],
        "lines_roman": [
            "sahasini kani sīṁgāru, suhāgaṇi kā hikaṛī,",
            "pāto jaṁhiṁ paratīti sāṁ, halīmīa jo hāru,",
            "caṛhe sukita seja te, pītī nitu bharatāru,",
            "ɓiyūṁ sabhi thiyini ḵhuvāru, sika varāī sakhiyūṁ.",
        ],
        "hi": [
            "हजारों सखियाँ साज-शृंगार करती हैं, पर सच्ची सुहागणि विरली एक है,",
            "जिसने विश्वास के साथ विनम्रता (हलीमी) का हार पहन लिया,",
            "सुख-शय्या पर चढ़कर वह नित्य अपने स्वामी से प्रेम-मिलन करती है,",
            "बाक़ी सखियाँ सच्ची लगन गँवाकर व्यर्थ व्याकुल भटकती हैं।",
        ],
        "en": [
            "Thousands dress in finery, yet the true bride is a rare one,",
            "Who put on the necklace of humility in trusting faith,",
            "Ascending the couch of peace, she rejoices daily with her Lord,",
            "While the others wander distressed, having turned back from longing.",
        ],
    },
    {
        "sloka_num": 18,
        "book_page": 273,
        "pdf_page": 782,
        "variants_note": "san_0570 p.273 clean witness text",
        "lines_dev": [
            "भरतार खे पाई, सा राणिनि जी राणी थी,",
            "सामी मिली तंहिं खे, वॾी वॾाई,",
            "रिधियूं सिधियूं बांहियूं, सभ करिनि कमाई,",
            "सॼणु सदाई, निहारे निंढ भरी।",
        ],
        "lines_roman": [
            "bharatāra khe pāī, sā rāṇini jī rāṇī thī,",
            "sāmī milī taṁhiṁ khe, vaɗī vaɗāī,",
            "ridhiyūṁ sidhiyūṁ bāṁhiyūṁ, sabha karini kamāī,",
            "saʄaṇu sadāī, nihāre niṁḍha bharī.",
        ],
        "hi": [
            "स्वामी को पाकर वह रानियों की भी महारानी बन गई,",
            "ओ सामी! उसे अत्यंत महान प्रतिष्ठा और गौरव मिला,",
            "समस्त ऋद्धियाँ और सिद्धियाँ दासियाँ बनकर उसकी सेवा करती हैं,",
            "और प्रियतम स्वयं सदैव करुणा-भरी दृष्टि से उसे निहारते हैं।",
        ],
        "en": [
            "Attaining her Lord, she became the queen of all queens,",
            "Great honor and splendor, says Saami, were bestowed upon her,",
            "Powers and spiritual treasures serve like handmaidens at her side,",
            "And the Beloved gazes upon her forever with tender grace.",
        ],
    },
]
