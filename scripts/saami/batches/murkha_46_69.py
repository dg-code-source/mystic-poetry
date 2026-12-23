#!/usr/bin/env python3
"""Batch 5.3c: Murkha (Alif) #46-69 (completes all 69 slokas of Murkha Alif!).

Source: san_0570.pdf pp.95-102 (book pp.80-87).
Visually proofed from high-resolution scans.
"""
from __future__ import annotations

CHAPTER_ID = "murkha"
CHAPTER_UID = "saami_ang_07_murkha"

CHAPTER_META_OVERRIDE = {
    "title": "मूरख प्रकरण 1: अमोलकु आहे, माणकु देही दीप रतनु",
    "theme": "मूढ़ मन की चेतावनी, मानव-जन्म का मूल्य और विवेक (भाग 1, अलिफ़ 1–69 सम्पूर्ण)",
    "theme_en": "Warnings to the Deluded Mind and Value of Human Birth (Part 1, Alif #1–69 Complete)",
    "source_ref": "san_0570 Part 1, book pp. 65–87 (PDF pp. 80–102), Murkha (Alif) #1–69",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (मूरख अलिफ़ — सम्पूर्ण 69 श्लोक)\n"
        "1. **अमोलक माणक और घर में राम (1–21)**: इस देह में अमूल्य आत्म-मणि छिपा है; बाहर खारे कल्लर में कौड़ियाँ बटोरना और दसों दिशाओं में खोजना व्यर्थ है।\n"
        "2. **थोहर, पांडित्य और सत्य का एक अक्षर (22–45)**: आम छोड़कर थूहर लगाना और कोरे वेद-वाद में उलझना—सामी कहते हैं कि 'हक़ीक़त' का केवल एक अक्षर है जिसे भीतर के मेहराण में उतरकर जाना जाता है।\n"
        "3. **शह-रग से समीप और अंतिम समय की चेतावनी (46–69)**: जो प्रभु कंठ की शह-रग से भी पास है उसे काग़ज़ों में खोजना भूल है। सामी अंतिम श्लोकों में निर्भीक चेतावनी देते हैं—जब मृत्यु की सवारी का समय आ जाएगा, तब मल्लाह के कोड़े सुनकर लौटना असंभव होगा; इसलिए अभी जागकर अपने निज स्वरूप से जुड़ जाओ।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_murkha_046",
        "sloka_num": 46,
        "orig_sloka_num": 46,
        "sub_section": "Murkha",
        "book_page": 80,
        "pdf_page": 95,
        "variants_note": "gl. अलिखु = अलख; शकु = संदेह; आदि जुॻादि = युगों-युगों से मूल",
        "lines_dev": [
            "भुली दरनि ॿिअ, मूरख ॿिअ असलु री,",
            "जाॻी ॾिसनि कीनकी, अंदरु पुरिखु अलिखु,",
            "जंहिंमें मीनु न मेखु, सामी आदि जुॻादि जो।",
        ],
        "lines_roman": [
            "bhulī darani ɓia, mūrakha ɓia asalu rī,",
            "jāɠī ɗisani kīnakī, aṁdaru purikhu alikhu,",
            "jaṁhiṁmeṁ mīnu na mekhu, sāmī ādi juɠādi jo.",
        ],
        "hi": [
            "असली मूल को छोड़कर मूर्ख लोग दूसरे दरवाज़ों पर भटकते फिरते हैं,",
            "वे जागकर अपने भीतर बसे अलख पुरुष को बिल्कुल नहीं देखते,",
            "जिसमें, सामी कहते हैं, आदि-युगों से न कोई शंका है न कोई संदेह-दोष।",
        ],
        "en": [
            "Leaving the true source, fools wander knocking at foreign doors,",
            "Never waking to behold the Imperceptible Person within—",
            "In whom, says Saami, from the dawn of ages stands zero flaw or doubt.",
        ],
        "poetic_hi": (
            "असल छोड़ मूर्ख दूजे द्वारों पर भटके,\n"
            "जागकर भीतर बसे अलख को न देखे;\n"
            "सामी! आदि-जुगादि से जिसमें शंका न ज़रा!"
        ),
        "poetic_en": (
            "Straying from the Source, fools knock at every stranger's gate,\n"
            "Never waking once to see the Unseen standing straight—\n"
            "Stainless from the dawn of time, untouched by flaw or wait."
        ),
        "explanation_hi": "'मीन मेख' (त्रुटि-संदेह) से सर्वथा मुक्त आदि-पुरुष भीतर ही स्थित है; बाहर दूसरे द्वारों की भटकन केवल मूल की विस्मृति है।",
        "explanation_en": "Free of speck or flaw since the dawn of ages, the Unseen dwells indoors—no foreign doorstep can replace it.",
    },
    {
        "uid": "saami_murkha_047",
        "sloka_num": 47,
        "orig_sloka_num": 47,
        "sub_section": "Murkha",
        "book_page": 80,
        "pdf_page": 95,
        "variants_note": "gl. पिरिन = तिनका/परदा; var. पहिरिन (को), ॻोली (को), सद (को)",
        "lines_dev": [
            "तिरिन ओली भॻवानु, मूरखु ॻोले दह दिसा,",
            "समुझ न रखे जीअ में, जीअं बालकु नादानु,",
            "सामी सुर ते पाणु, अंधो ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "tirina olī bhaɠavānu, mūrakhu ɠole daha disā,",
            "samujha na rakhe jīa meṁ, jīaṁ bālaku nādānu,",
            "sāmī sura te pāṇu, aṁdho ɗise kīnakī.",
        ],
        "hi": [
            "भगवान तो एक तिनके की ओट में ही छिपा है, पर मूर्ख उसे दसों दिशाओं में ढूँढ़ता है,",
            "किसी नादान बालक की भाँति उसके हृदय में तनिक विवेक नहीं होता,",
            "सामी कहते हैं, अपनी ही लय में रहते हुए अंधा कुछ भी नहीं देख पाता।",
        ],
        "en": [
            "God hides behind a single blade of straw, yet the fool scans ten directions,",
            "Holding no discernment in his heart, like a naive child—",
            "Even seated right in God's radiance, says Saami, the blind sees nothing.",
        ],
        "poetic_hi": (
            "एक तिनके की ओट भगवान है, मूर्ख दसों दिशाएँ छानता,\n"
            "नादान बालक सा भीतर ज़रा भी न समझता;\n"
            "सामी! खुद प्रकाश पर बैठकर अंधा कुछ न देखता!"
        ),
        "poetic_en": (
            "God hides behind a single straw while fools search east and west,\n"
            "Artless as an infant with no insight in the breast—\n"
            "Seated right inside the glow, yet missing all that's blest."
        ),
        "explanation_hi": "'तिरिन ओली भॻवानु'—दूरी मीलों की नहीं, केवल एक तिनके (अहंकार के पतले पर्दे) की है।",
        "explanation_en": "Only a single straw's breadth separates us from the Divine—never ten distant horizons.",
    },
    {
        "uid": "saami_murkha_048",
        "sloka_num": 48,
        "orig_sloka_num": 48,
        "sub_section": "Murkha",
        "book_page": 80,
        "pdf_page": 95,
        "variants_note": "gl. धीरजु = धैर्य; सतगुरु/सूर्य",
        "lines_dev": [
            "जंहिं संगि करे, दांहां नितु दरद री,",
            "सामी सुख सागर कों, जाणे पाणु परे,",
            "तंहिं मूरख मति रे, ममता मंझि मरे,",
            "ॾिसे न धीर धरे, सुत सिध सरूप खे।",
        ],
        "lines_roman": [
            "jaṁhiṁ saṁgi kare, dāṁhāṁ nitu darada rī,",
            "sāmī sukha sāgara koṁ, jāṇe pāṇu pare,",
            "taṁhiṁ mūrakha mati re, mamatā maṁjhi mare,",
            "ɗise na dhīra dhare, suta sidha sarūpa khe.",
        ],
        "hi": [
            "जो सुख-सागर नित्य साथ है, उसी को दूर समझकर लोग व्यर्थ पुकारते हैं,",
            "सामी कहते हैं, अज्ञानवश जीव स्वयं को उस आनंद-समुद्र से परे मान लेता है,",
            "वह विवेकहीन मूर्ख ममता के भीतर ही घुटकर मर जाता है—",
            "धैर्य धारण करके उस स्वतः सिद्ध निज स्वरूप को देख ही नहीं पाता।",
        ],
        "en": [
            "Crying in pain while standing right inside the Friend's embrace,",
            "Fools deem themselves far from the ocean of bliss, says Saami;",
            "Witless, they waste to death inside possessiveness—",
            "Never holding patience enough to see the self-lit Form.",
        ],
        "poetic_hi": (
            "जिसके संग है उसी को दूर जान रोज़ पुकारे,\n"
            "सुख-सागर से खुद को परे समझे सामी बेचारे;\n"
            "बिन मति मूर्ख ममता के भीतर ही मर जाता—\n"
            "धीरज धर स्वतः सिद्ध रूप कभी न निहारे!"
        ),
        "poetic_en": (
            "Crying out in sorrow right beside the One they seek,\n"
            "Calling themselves far from joy's own ocean wide and meek.\n"
            "Witless, they perish trapped inside 'my own' without once seeing—\n"
            "Too impatient to behold their own self-shining Being."
        ),
        "explanation_hi": "धैर्य ('धीर धरे') से भीतर रुकने पर ही दिखता है कि सुख-सागर कहीं बाहर नहीं, बल्कि ठीक अपने पास ही स्वतः सिद्ध है।",
        "explanation_en": "Steady patience reveals the ocean of happiness already present, never distant from the seeker.",
    },
    {
        "uid": "saami_murkha_049",
        "sloka_num": 49,
        "orig_sloka_num": 49,
        "sub_section": "Murkha",
        "book_page": 81,
        "pdf_page": 96,
        "variants_note": "gl. सत्त = सदा/तैयारी; असतति = प्रशंसा; स्रभ = एक जैसा; var. लिंदा (गिया), पिया (को)",
        "lines_dev": [
            "मूरख बिना मति, भुली पिया भरम में,",
            "सति जाणी संसार खे, कमान मंझि कमति,",
            "आशिक़ चढ़िया अच ते, करे सुध संगति,",
            "निंदा अऊं असतति, सामी जाणनि सरब सम।",
        ],
        "lines_roman": [
            "mūrakha binā mati, bhulī piyā bharama meṁ,",
            "sati jāṇī saṁsāra khe, kamāna maṁjhi kamati,",
            "āśiqa caṛhiyo aca te, kare sudha saṁgati,",
            "niṁdā aūṁ asatati, sāmī jāṇani saraba sama.",
        ],
        "hi": [
            "विवेकहीन मूर्ख भ्रम में पड़कर स्वयं को भुला बैठे,",
            "संसार को सत्य मानकर वे कुबुद्धि से कर्मों में उलझे रहे,",
            "पर सच्चे प्रेमी शुद्ध सत्संग करके निर्मल एकता पर चढ़ गए—",
            "सामी कहते हैं, वे निंदा और प्रशंसा दोनों को एक समान जानते हैं।",
        ],
        "en": [
            "Witless fools went astray and dropped into illusion,",
            "Calling the world real, tangled in flawed schemes;",
            "Yet lovers in pure fellowship climbed straight to spotless Oneness—",
            "Holding blame and praise alike, says Saami, in unbroken poise.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख भरम में पड़कर भूल गए,\n"
            "जग को सच मान कुबुद्धि कर्मों में उलझ गए;\n"
            "आशिक़ शुद्ध संगति से अखंड पद पर चढ़ गए—\n"
            "निंदा और प्रशंसा दोनों सामी एक समान गए!"
        ),
        "poetic_en": (
            "Senseless, fools went drifting off in shadows thick and wide,\n"
            "Calling the world stone-solid through short-sighted schemes and pride.\n"
            "Yet lovers rose through clean fellowship to spotless Oneness bright—\n"
            "Weighing blame and praise alike in steady, equal light."
        ),
        "explanation_hi": "'निंदा अऊं असतति जाणनि सरब सम'—आध्यात्मिक परिपक्वता की सच्ची कसौटी यही है कि यश और अपयश दोनों में हृदय समान बना रहे।",
        "explanation_en": "True poise leaves both slander and flattery sounding completely alike to the lover anchored in Oneness.",
    },
    {
        "uid": "saami_murkha_050",
        "sloka_num": 50,
        "orig_sloka_num": 50,
        "sub_section": "Murkha",
        "book_page": 81,
        "pdf_page": 96,
        "variants_note": "gl. शह रग = कंठ की बड़ी नस (Quranic motif of Divine nearness!); निपड़ी = निकट",
        "lines_dev": [
            "मूरखनि मेड़ी, काग़र कूंन कना किया,",
            "सामी लोभ लहर में, रहत बिना रेहड़ी,",
            "आशिक़ चढ़िया अच ते, वरक़ सभु वेड़ही,",
            "शह रग कों नेड़ी, सुत ॾिसनि सुपीरिन।",
        ],
        "lines_roman": [
            "mūrakhani meṛī, kāġara kūṁna kanā kiyā,",
            "sāmī lobha lahara meṁ, rahata binā rehaṛī,",
            "āśiqa caṛhiyo aca te, varaqa sabhu veṛahī,",
            "śaha raga koṁ neṛī, suta ɗisani supīrina.",
        ],
        "hi": [
            "मूर्खों ने मिलकर काग़ज़ों के ढेर पर बेहिसाब लिखाई-पढ़ाई इकट्ठी कर ली,",
            "सामी कहते हैं, पर लोभ की लहर में बिना आचरण के वे यूँ ही भटकते रहे,",
            "दूसरी ओर सच्चे प्रेमी सारे पन्ने समेटकर उस निर्मल एकता पर चढ़ गए—",
            "और कंठ की शह-रग से भी निकट उन्होंने प्रियतम को प्रत्यक्ष देख लिया।",
        ],
        "en": [
            "Fools gathered mountains of inked paper in endless piles,",
            "Drifting without conduct, says Saami, inside waves of greed;",
            "True lovers rolled up every page and rose to spotless Oneness—",
            "Beholding the Beloved closer than their very jugular vein!",
        ],
        "poetic_hi": (
            "मूर्खों ने काग़ज़ों के ढेर खूब जमा किए,\n"
            "लोभ-लहर में बिन आचरण सामी भटकते रहे;\n"
            "आशिक़ सारे पन्ने समेट अखंड पद पर जा चढ़े—\n"
            "शह-रग से भी पास उन्होंने प्रियतम देख लिए!"
        ),
        "poetic_en": (
            "Fools piled mountains of blank ink from ledger unto scroll,\n"
            "Adrift in greed's fierce waves without a rudder for the soul.\n"
            "True lovers shut each paper page and climbed to spotless height—\n"
            "Seeing the Beloved closer than the jugular vein in sight."
        ),
        "explanation_hi": "सूफी-वेदांत का अमर संगम: 'शह रग कों नेड़ी' (कंठ की बड़ी नस से भी निकट)। पन्ने समेटकर भीतर देखते ही प्रियतम स्वतः प्रत्यक्ष होते हैं।",
        "explanation_en": "Rolling up scholarly papers reveals the Sufi-Vedantic secret: the Beloved sits closer than the pulse at one's own throat.",
    },
    {
        "uid": "saami_murkha_051",
        "sloka_num": 51,
        "orig_sloka_num": 51,
        "sub_section": "Murkha",
        "book_page": 81,
        "pdf_page": 96,
        "variants_note": "gl. ख़्वाबु = आराम/नींद; शौक़ शराबु = प्रेम की मदिरा",
        "lines_dev": [
            "मूरख जीअ ख़राबु, किया कलपित पांहिंजीअ,",
            "जनमी मरी जग खे, हर हर ॾिनि हिसाबु,",
            "कोड़िन में को हिकड़ो, करे ख़ुशीअ सां ख़्वाबु,",
            "जंहिंके शौक़ शराबु, सामी ॾिनो सतिगुरूअ।",
        ],
        "lines_roman": [
            "mūrakha jīa kharābu, kiyā kalapita pāṁhiṁjīa,",
            "janamī marī jaga khe, hara hara ɗini hisābu,",
            "koṛina meṁ ko hikaṛo, kare khuśīa sāṁ khvābu,",
            "jaṁhiṁke śauqa śarābu, sāmī ɗino satigurūa.",
        ],
        "hi": [
            "मूर्खों ने अपनी ही कल्पना से अपना जीवन ख़राब कर लिया,",
            "जन्म और मरण के बीच हर घड़ी वे जगत का हिसाब चुकाते रहे,",
            "करोड़ों में कोई एक ही सच्चे आनंद की नींद सोता है,",
            "जिसे, सामी कहते हैं, सतगुरु ने ईश्वरीय प्रेम का प्याला पिला दिया।",
        ],
        "en": [
            "Fools ruined their very lives through their own fancies,",
            "Born and dying, paying ceaseless reckoning to the world;",
            "Among millions only one sleeps easily in joy—",
            "Given the wine of longing love, says Saami, by the true Guru.",
        ],
        "poetic_hi": (
            "अपनी ही कल्पना से मूर्ख जीवन ख़राब किए,\n"
            "जनम-मरण में पल-पल जग का हिसाब दिए;\n"
            "करोड़ों में कोई एक ही सुख से विश्राम करे—\n"
            "सामी! जिसे सतगुरु ने प्रेम की शराब पिला दी!"
        ),
        "poetic_en": (
            "Fools spoil their own bright days with fancies they invent,\n"
            "Paying the world's tight bill through every breath that's spent.\n"
            "One soul in millions rests in deep untroubled ease—\n"
            "Drunk on the wine of longing love the Guru poured to please."
        ),
        "explanation_hi": "सारा जीवन दूसरों का लेखा-जोखा चुकाने में बीत जाता है; सतगुरु का दिया प्रेम-रस ही निश्चिंत विश्रांति देता है।",
        "explanation_en": "Worldly reckoning never closes its ledger; only Guru-given love grants carefree rest.",
    },
    {
        "uid": "saami_murkha_052",
        "sloka_num": 52,
        "orig_sloka_num": 52,
        "sub_section": "Murkha",
        "book_page": 82,
        "pdf_page": 97,
        "variants_note": "gl. ताप = गर्मी/आँच; क़हारु = प्रकोप/प्रलय; var. मुहिजी (को), झलनि (को)",
        "lines_dev": [
            "ख़ुदिअ मंझि ख़राबु, मूरख लोक अपारा थिया,",
            "मणी बिना सति सभु, जगत जो इसबाबु,",
            "अॻियों काल क़हार जी, सामी झलनि न ताबु,",
            "हर हर ॾिनि हिसाबु, समुझ वराई सखणा।",
        ],
        "lines_roman": [
            "khudia maṁjhi kharābu, mūrakha loka apārā thiyā,",
            "maṇī binā sati sabhu, jagata jo isabābu,",
            "aɠiyoṁ kāla qahāra jī, sāmī jhalani na tābu,",
            "hara hara ɗini hisābu, samujha varāī sakhaṇā.",
        ],
        "hi": [
            "अहंकार ('ख़ुदि') में डूबकर अनगिनत मूर्ख लोग बर्बाद हो गए,",
            "उन्होंने जगत की झूठी सामग्री को ही सत्य मान लिया,",
            "सामी कहते हैं, महाकाल के प्रकोप के आगे वे तनिक भी ताप नहीं झेल पाते—",
            "और समझ से खाली हाथ होकर हर घड़ी हिसाब देते रहते हैं।",
        ],
        "en": [
            "Countless fools ruined themselves inside swollen ego,",
            "Counting every worldly prop and trapping to be solid truth;",
            "Before fierce Time's onslaught, says Saami, they cannot bear the heat—",
            "Paying empty-handed reckoning at every turn without insight.",
        ],
        "poetic_hi": (
            "अहंकार में पड़ अनगिनत मूर्ख बर्बाद हुए,\n"
            "जगत की झूठी चीज़ों पर वे बेसुध फिदा हुए;\n"
            "महाकाल की आँच आगे पल न ठहर पाए सामी—\n"
            "समझ से खाली हाथ हर घड़ी हिसाब चुकाते रहे!"
        ),
        "poetic_en": (
            "Sunk in ego, countless fools brought ruin to their door,\n"
            "Swearing the world's brief furnishings would last forevermore.\n"
            "Before fierce Time they wilt beneath the scorching blaze—\n"
            "Left empty-handed counting bills through all their closing days."
        ),
        "explanation_hi": "'ख़ुदि' और सांसारिक सामग्री दोनों काल की पहली आँच में बिखर जाते हैं—समझदार वही है जो समय रहते सार-तत्त्व सँभाल ले।",
        "explanation_en": "Ego and borrowed props melt instantly under Time's glare; wisdom invests in what cannot burn.",
    },
    {
        "uid": "saami_murkha_053",
        "sloka_num": 53,
        "orig_sloka_num": 53,
        "sub_section": "Murkha",
        "book_page": 82,
        "pdf_page": 97,
        "variants_note": "gl. बेहद = अनंत; निकेधु = निषेध/ख़राब; चाणु/चालू = चतुर",
        "lines_dev": [
            "ख़ुदिअ मंझि ख़ुआरु, थिया नेक गिरहसती लोक सभु,",
            "मणी बिना मन में, वध निकेधु वहंवारु,",
            "जाॻी ॾिसनि कीनकी, साखी सिरजणहारु,",
            "सामी पाइनि चारु, ता समुझ वराई सखणा।",
        ],
        "lines_roman": [
            "khudia maṁjhi khuāru, thiyā neka girahasatī loka sabhu,",
            "maṇī binā mana meṁ, vadha nikedhu vahaṁvāru,",
            "jāɠī ɗisani kīnakī, sākhī sirajaṇahāru,",
            "sāmī pāini cāru, tā samujha varāī sakhaṇā.",
        ],
        "hi": [
            "अहंकार में पड़कर अच्छे-भले गृहस्थ लोग भी दुखी और बर्बाद हो गए,",
            "अंतर्मन में सार न रखकर उन्होंने व्यर्थ-अनिष्टकारी व्यवहार बढ़ा लिए,",
            "वे जागकर अपने साक्षी सृष्टिकर्ता को कभी नहीं देखते—",
            "सामी कहते हैं, चालाकी के दांव चलकर भी वे विवेक से खाली रह जाते हैं।",
        ],
        "en": [
            "Even honest householders fell ruined inside ego's grip,",
            "Multiplying fruitless chores without wisdom in the heart;",
            "Never waking to behold the witnessing Creator—",
            "They play clever tricks, says Saami, yet turn out empty of wit.",
        ],
        "poetic_hi": (
            "ख़ुदि में भले गृहस्थ भी बेहाल हो गए,\n"
            "बिन सार व्यर्थ व्यवहारों में उलझ गए;\n"
            "जागकर साक्षी सिरजनहार को न देखा सामी—\n"
            "चालाकी खूब की, पर समझ से खाली रह गए!"
        ),
        "poetic_en": (
            "Even upright folk got tangled down in ego's silent net,\n"
            "Piling empty chores on chores with zero peace to get.\n"
            "Never waking once to see the Maker watching nigh—\n"
            "Playing sharp maneuvers while true wisdom passed them by."
        ),
        "explanation_hi": "केवल बाहरी सामाजिक भलमनसाहत तब तक अधूरी है जब तक हृदय में साक्षी परमात्मा की जागृति न आए।",
        "explanation_en": "Outward respectability without inward awareness leaves the cleverest household quietly hollow.",
    },
    {
        "uid": "saami_murkha_054",
        "sloka_num": 54,
        "orig_sloka_num": 54,
        "sub_section": "Murkha",
        "book_page": 82,
        "pdf_page": 97,
        "variants_note": "gl. घांघो = फंदा/जाल; पोंदुओ = पक्षी",
        "lines_dev": [
            "केड़ो जिन कपतु, साध संगति गुर पीर सां,",
            "लसी ॾिनो पाण खे, अॻियों अविदिया पतु,",
            "चढ़ी तिन जे चित्त ते, सामी कलपित कतु,",
            "कुजीअ पाई गतु, हो पौंदूअ जान सदा।",
        ],
        "lines_roman": [
            "keṛo jina kapatu, sādha saṁgati gura pīra sāṁ,",
            "lasī ɗino pāṇa khe, aɠiyoṁ avidiyā patu,",
            "caṛhī tina je citta te, sāmī kalapita katu,",
            "kujīa pāī gatu, ho pauṁdūa jāna sadā.",
        ],
        "hi": [
            "जिन लोगों ने साधु-संगत और गुरु-पीर के साथ भी छल-कपट किया,",
            "उन्होंने स्वयं ही अपने आगे अविद्या का पर्दा तान लिया,",
            "सामी कहते हैं, उनके चित्त पर कल्पना का मैला ज़ंग चढ़ जाता है—",
            "और किसी फँसे हुए पक्षी की तरह वे सदा बंधन के जाल में तड़पते रहते हैं।",
        ],
        "en": [
            "Those who brought deceit even before saints and the Guru,",
            "Pulled the curtain of ignorance straight across their own eyes;",
            "The rust of fantasy coated their hearts, says Saami—",
            "Left trapped forever like a snared bird thrashing in a net.",
        ],
        "poetic_hi": (
            "जिन्होंने साधु-संग व गुरु से भी कपट किया,\n"
            "आप ही आगे अविद्या का पर्दा डाल लिया;\n"
            "चित्त पर कल्पना का ज़ंग चढ़ गया सामी—\n"
            "फँसे पंछी सा सदा जाल में फड़फड़ाते रहा!"
        ),
        "poetic_en": (
            "Bringing fraud even beside the Guru and the saints,\n"
            "They drew nescience's curtain tight behind their own complaints.\n"
            "Rust of fancy coated heart and silenced every song—\n"
            "Like a snared bird fluttering inside a net all life long."
        ),
        "explanation_hi": "संसार से की गई चालाकी कभी छिप जाती है, पर गुरु और सत्संग के प्रति कपट स्वयं की आँख पर ही भारी पर्दा बन जाता है।",
        "explanation_en": "Deceit inside holy company hurts no Guru—it simply thickens the rust coating the deceiver's own sight.",
    },
    {
        "uid": "saami_murkha_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Murkha",
        "book_page": 83,
        "pdf_page": 98,
        "variants_note": "gl. सौदा/सुमरिन; सहताइ/समाइनि; 'महल मंझेईं आहीं' = you are right inside the palace!",
        "lines_dev": [
            "महल मंझेईं आहीं, सामी सौदा सुपिरीन,",
            "हेॾी हूॾी हथड़ा, मूरख ता पाइनि,",
            "पाणु भुलाई पांहिंजो, दर दर लिलाइनि,",
            "समुझी समाइनि, विरला के विसराम में।",
        ],
        "lines_roman": [
            "mahala maṁjheīṁ āhīṁ, sāmī saudā supirīna,",
            "heɗī hūɗī hathaṛā, mūrakha tā pāini,",
            "pāṇu bhulāī pāṁhiṁjo, dara dara lilāini,",
            "samujhī samāini, viralā ke visarāma meṁ.",
        ],
        "hi": [
            "ओ सामी! तू स्वयं प्रियतम के भव्य महल के भीतर ही स्थित है,",
            "फिर भी मूर्ख लोग इधर-उधर हाथ मारकर भटकते हैं,",
            "अपने आप को भुलाकर वे द्वार-द्वार गिड़गिड़ाते फिरते हैं—",
            "कोई विरले ही समझकर परम विश्राम में समा पाते हैं।",
        ],
        "en": [
            "You sit right inside the Beloved's palace, O Saami,",
            "Yet fools keep stretching restless hands hither and thither;",
            "Forgetting themselves, they beg and plead from door to door—",
            "Only a rare few understand and melt into quiet rest.",
        ],
        "poetic_hi": (
            "प्रियतम के महल में ही तू बैठा है सामी,\n"
            "फिर भी मूर्ख इधर-उधर हाथ मार रहा है;\n"
            "खुद को भूल दर-दर गिड़गिड़ाता फिरता—\n"
            "कोई विरला ही समझकर विश्राम पा रहा है!"
        ),
        "poetic_en": (
            "Right inside the Beloved's hall you stand this very hour,\n"
            "Yet fools wave frantic hands around hunting an outside power.\n"
            "Forgetting self, they plead from gate to gate without a trace—\n"
            "Only a rare few understand and rest in quiet grace."
        ),
        "explanation_hi": "'महल मंझेईं आहीं'—जो जीव स्वयं महल के भीतर है उसका दर-दर माँगना कितनी करुण विडंबना है! समझ आते ही विश्राम मिल जाता है।",
        "explanation_en": "Begging outside while standing inside the palace itself ends the instant understanding turns to rest.",
    },
    {
        "uid": "saami_murkha_056",
        "sloka_num": 56,
        "orig_sloka_num": 56,
        "sub_section": "Murkha",
        "book_page": 83,
        "pdf_page": 98,
        "variants_note": "gl. हेबत = ख़ौफ़/भय; हंडोरी = झूला; 'पिरीम हंडोरी झुलु' = swing in the cradle of Love!",
        "lines_dev": [
            "मूरख लॻिनि न मुलि, पोची मंझि पिरियन जी,",
            "समुझी ॾिसु सामी चए, छॾी हेबत हुलु,",
            "रखी सिक अंदर में, पिरीम हंडोरी झुलु,",
            "नाहक़ु भरमु न भुलु, पनी ॾई पाण खे।",
        ],
        "lines_roman": [
            "mūrakha laɠini na muli, pocī maṁjhi piriyana jī,",
            "samujhī ɗisu sāmī cae, chaɗī hebata hulu,",
            "rakhī sika aṁdara meṁ, pirīma haṁḍorī jhulu,",
            "nāhaqu bharamu na bhulu, panī ɗaī pāṇa khe.",
        ],
        "hi": [
            "मूर्ख लोग अपने प्रियतम के ठीक समीप ही हैं पर उस तक पहुँचते नहीं,",
            "सामी कहते हैं, भय और घबराहट छोड़कर ज़रा समझकर देख—",
            "भीतर सच्ची लगन रखकर प्रेम के झूले में निश्चिंत झूल!",
            "स्वयं को दोष देकर व्यर्थ के भ्रम में मत भटक।",
        ],
        "en": [
            "Fools never touch the Beloved though standing right beside Him,",
            "Look with understanding, says Saami—drop terror and tumult!",
            "Keep tender longing in your heart and swing in the cradle of Love—",
            "Do not stray in needless doubt blaming yourself in vain.",
        ],
        "poetic_hi": (
            "मूर्ख प्रिय के पास होकर भी मूल तक न जा पाए,\n"
            "सामी! डर-हलचल छोड़ ज़रा समझकर देख रे;\n"
            "भीतर सच्ची सिक रख प्रेम-हिंडोले झूल जा—\n"
            "खुद को दोष दे व्यर्थ भरम में मत उलझ रे!"
        ),
        "poetic_en": (
            "Right beside the Beloved, fools still miss His very face;\n"
            "Drop your fright and clamor, says Saami, look inside with grace.\n"
            "Keep sweet longing deep within and swing on Love's own swing—\n"
            "Quit blaming self in empty doubt for no existing thing."
        ),
        "explanation_hi": "'पिरीम हंडोरी झुलु' (प्रेम के हिंडोले में झूलना)! सामी केवल चेतावनी नहीं देते—वे प्रेम और निर्भयता से जीने का मधुर निमंत्रण भी देते हैं।",
        "explanation_en": "Amid Murkha's stern warnings blooms pure joy: drop dread and swing carefree in the cradle of Love.",
    },
    {
        "uid": "saami_murkha_057",
        "sloka_num": 57,
        "orig_sloka_num": 57,
        "sub_section": "Murkha",
        "book_page": 83,
        "pdf_page": 98,
        "variants_note": "gl. दह दिसा = दस दिशाएँ (4 cardinal, 4 corners, up, down); var. सामी चए करे (को)",
        "lines_dev": [
            "साखी सिरजणहारु, रहे सदाई घर में,",
            "मूरखु ॻोले दह दिसा, करे न दमु क़रारु,",
            "पांहिंजो पाणु ख़ुआरु, थियो सामी चए समुझ रे।",
        ],
        "lines_roman": [
            "sākhī sirajaṇahāru, rahe sadāī ghara meṁ,",
            "mūrakhu ɠole daha disā, kare na damu qarāru,",
            "pāṁhiṁjo pāṇu khuāru, thiyo sāmī cae samujha re.",
        ],
        "hi": [
            "साक्षी सृष्टिकर्ता सदा अपने ही घर (हृदय) में विराजमान रहता है,",
            "पर मूर्ख दसों दिशाओं में ढूँढ़ता है और एक पल भी चैन से नहीं बैठता,",
            "सामी कहते हैं, बिना समझ के वह स्वयं ही अपने आप को बर्बाद करता है।",
        ],
        "en": [
            "The witnessing Creator forever dwells inside your house,",
            "Yet the fool hunts all ten quarters with not a breath of rest—",
            "Ruining himself, says Saami, solely for lack of insight.",
        ],
        "poetic_hi": (
            "साक्षी सिरजनहार सदा घर में ही बसता है,\n"
            "मूर्ख दसों दिशाएँ छान पल भर न ठहरता है;\n"
            "सामी! बिन समझ वह आप ही बेहाल होता है!"
        ),
        "poetic_en": (
            "The witnessing Creator lives indoors forevermore,\n"
            "While the fool scans ten horizons without pausing once at door—\n"
            "Wrecking himself, says Saami, lacking insight at the core."
        ),
        "explanation_hi": "चैन से एक श्वास ('दमु क़रारु') लेना भी संभव है यदि हम दसों दिशाओं की भागदौड़ रोककर घर में ही देख लें।",
        "explanation_en": "Just one calm breath indoors spares a lifetime of frantic searching across ten horizons.",
    },
    {
        "uid": "saami_murkha_058",
        "sloka_num": 58,
        "orig_sloka_num": 58,
        "sub_section": "Murkha",
        "book_page": 84,
        "pdf_page": 99,
        "variants_note": "gl. अलिखु = अलख; मीणु न मेखु = शक-शुबहा नहीं; bold non-dual unity",
        "lines_dev": [
            "मूरख धार न पेख, हहिड़ी हिक असल ते,",
            "तिन में वसे पाण तो, पूरनु पुरिखु अलिखु,",
            "अथेई मीणु न मेखु, समुझी ॾिसु सामी चए।",
        ],
        "lines_roman": [
            "mūrakha dhāra na pekha, hahiṛī hika asala te,",
            "tina meṁ vase pāṇa to, pūranu purikhu alikhu,",
            "atheī mīṇu na mekhu, samujhī ɗisu sāmī cae.",
        ],
        "hi": [
            "ओ मूर्ख! तू अलग-अलग भेद मत देख—सब एक ही मूल सत्य पर स्थित है,",
            "इन सबके भीतर स्वयं वही पूर्ण और अलख पुरुष निवास करता है,",
            "सामी कहते हैं, समझकर देख—इसमें तनिक भी संदेह या दोष नहीं है।",
        ],
        "en": [
            "Fool, see no separation—all rests on one single Source!",
            "Inside them all dwells the complete, Imperceptible Lord Himself—",
            "Look with understanding, says Saami: not a shadow of doubt sits here.",
        ],
        "poetic_hi": (
            "हे मूर्ख! भेद न देख, सब एक ही मूल से है,\n"
            "इन सबमें स्वयं पूर्ण अलख पुरुष बसा है;\n"
            "समझकर देख सामी—इसमें रत्ती भर भी शक न है!"
        ),
        "poetic_en": (
            "Look past division, fool—all stands on one single ground!\n"
            "Inside each frame the Unseen Whole Himself is living found—\n"
            "Look clearly, Saami says: zero doubt waits all around."
        ),
        "explanation_hi": "हर भेद केवल दृष्टि की सतह पर है; गहराई में वही एक पूर्ण अलख पुरुष सबमें विराजमान है।",
        "explanation_en": "Look beneath surface variety and only one flawless, undivided Presence greets every eye.",
    },
    {
        "uid": "saami_murkha_059",
        "sloka_num": 59,
        "orig_sloka_num": 59,
        "sub_section": "Murkha",
        "book_page": 84,
        "pdf_page": 99,
        "variants_note": "urgent call to wake and cut away imagination right now",
        "lines_dev": [
            "मूरख कोह रतियूं, रातियूं ॾींहं लोभ खे,",
            "वधी आतम पद जी, इन्हि राह लथे,",
            "जीअ कियाईं ॿिए कसी, मस्तीअ साणु मथे,",
            "जाॻी चो न कते, सामी कलपित पांहिंजी।",
        ],
        "lines_roman": [
            "mūrakha kohu ratiyūṁ, rātiyūṁ ɗīṁhaṁ lobha khe,",
            "vadhī ātama pada jī, inhi rāha lathe,",
            "jīa kiyāīṁ ɓie kasī, mastīa sāṇu mathe,",
            "jāɠī co na kate, sāmī kalapita pāṁhiṁjī.",
        ],
        "hi": [
            "ओ मूर्ख! तू दिन-रात लोभ के पीछे क्यों रोता-मरता रहता है?",
            "इसी रास्ते चलकर तो आत्म-पद से दूरी और बढ़ जाती है,",
            "नशे में मदमस्त होकर तूने अपना जीवन दूसरे (मिथ्या) की ख़ातिर गँवा दिया—",
            "सामी कहते हैं, तू जागकर अपनी ही कल्पना को क्यों नहीं काट डालता?",
        ],
        "en": [
            "Why cry night and day over greed, O fool?",
            "Walking that road only widens the distance from the Self;",
            "Drunk on distraction, you mortgaged your life to passing things—",
            "Why not wake up, asks Saami, and shear off your own fancy?",
        ],
        "poetic_hi": (
            "हे मूर्ख! रात-दिन लोभ के पीछे क्यों रोता है?\n"
            "इसी राह से आतम-पद और दूर होता है;\n"
            "मद में झूम जीवन औरों के हाथ बेच दिया—\n"
            "जागकर सामी अपनी कल्पना क्यों न काटता है?"
        ),
        "poetic_en": (
            "Why weep both night and day over greed, O foolish heart?\n"
            "That very trail pushes the Self's high peak further apart.\n"
            "Tipsy with bustle, you sold life cheap for fleeting cheer—\n"
            "Wake up, says Saami, cut your fancy cleanly right here!"
        ),
        "explanation_hi": "हर नई लालसा आत्मा से एक कदम और दूर ले जाती है। जागकर कल्पना का तार काटना ही वापस लौटने का सीधा उपाय है।",
        "explanation_en": "Every craving buys distance from peace; waking up snips the cord right where you stand.",
    },
    {
        "uid": "saami_murkha_060",
        "sloka_num": 60,
        "orig_sloka_num": 60,
        "sub_section": "Murkha",
        "book_page": 84,
        "pdf_page": 99,
        "variants_note": "gl. ग़ीबत = निंदा/परचर्चा; गंदमु = गेहूँ; परगटु = प्रत्यक्ष",
        "lines_dev": [
            "ग़ीबत गंदमु विझु, मूरख मेड़ी घर में,",
            "जनमनि जी जंजाल जो, इहो ॿिआई अथेई बिजु,",
            "समुझी करि सामी चए, तूं दौड़ण कों धीरजु,",
            "त सर ते साखी सिजु, परगटु थिये पाणहीं।",
        ],
        "lines_roman": [
            "ġībata gaṁdamu vijhu, mūrakha meṛī ghara meṁ,",
            "janamani jī jaṁjāla jo, iho ɓiāī atheī biju,",
            "samujhī kari sāmī cae, tūṁ dauṛaṇa koṁ dhīraju,",
            "ta sara te sākhī siju, paragaṭu thiye pāṇahīṁ.",
        ],
        "hi": [
            "मूर्ख अपने घर में पर-निंदा और संदेह का गेहूँ (बीज) इकट्ठा करके डालता है,",
            "जन्म-जन्मांतर के जंजाल का यही द्वैत-भाव असली बीज है,",
            "सामी कहते हैं, समझकर अपनी भाग-दौड़ छोड़कर धैर्य धारण कर—",
            "तो तेरे सिर के ठीक ऊपर साक्षी ज्ञान-सूर्य स्वयं ही प्रकट हो जाएगा।",
        ],
        "en": [
            "The fool gathers slander and discord like grain inside his home,",
            "Yet that very duality is the seed of ages of turmoil;",
            "Slow your frantic racing with patience, says Saami—",
            "And the witnessing sun will blaze straight overhead on its own.",
        ],
        "poetic_hi": (
            "निंदा-द्वेष का अनाज मूर्ख घर में बटोरता,\n"
            "जन्मों के जंजाल का यही द्वैत-बीज बोता;\n"
            "समझकर भागदौड़ छोड़ धीरज धर ले सामी—\n"
            "सिर पर साक्षी सूरज खुद ही प्रकट होता!"
        ),
        "poetic_en": (
            "Fools store slander like sacks of wheat indoors to keep,\n"
            "Sowing the exact seed of twoness they must later reap.\n"
            "Ease your breathless hurry with patience calm and wide—\n"
            "And overhead the Witness-sun breaks clear from inside."
        ),
        "explanation_hi": "'ग़ीबत गंदमु' (निंदा का अनाज)—हम जो आलोचना और भेद घर में पालते हैं, वही अगले दुख का बीज है। धीरज धरते ही साक्षी सूर्य स्वयं चमक उठता है।",
        "explanation_en": "Storing resentment sows tomorrow's bondage. Slowing down with patience lets the Witness-sun rise effortlessly.",
    },
    {
        "uid": "saami_murkha_061",
        "sloka_num": 61,
        "orig_sloka_num": 61,
        "sub_section": "Murkha",
        "book_page": 85,
        "pdf_page": 100,
        "variants_note": "gl. पल = क्षण/बंधन; var. हतान (गर), सुख (गिया), तान (गर)",
        "lines_dev": [
            "मूरख कोह मरनि, तो लॻी कूड़े लोभ सां,",
            "साणु खटिनि कीनकी, हथून भारु भरिनि,",
            "समुझी ॾिसु सामी चए, शुधु विचारु करे,",
            "लाही चो न धरिनि, अविदिया पंड मथे तों।",
        ],
        "lines_roman": [
            "mūrakha kohu marani, to laɠī kūṛe lobha sāṁ,",
            "sāṇu khaṭini kīnakī, hathūṁ bhāru bharini,",
            "samujhī ɗisu sāmī cae, śudhu vicāru kare,",
            "lāhī co na dharini, avidiyā paṁḍa mathe toṁ.",
        ],
        "hi": [
            "झूठे लोभ के पीछे लगकर मूर्ख भला क्यों मरते-खपते हैं?",
            "साथ ले जाने को वे कुछ कमाते नहीं, बस हाथों में व्यर्थ भार भर लेते हैं,",
            "सामी कहते हैं, शुद्ध विचार करके ज़रा समझकर देखो—",
            "वे अपने सिर से अविद्या की इस गठरी को उतारकर क्यों नहीं रख देते?",
        ],
        "en": [
            "Why do fools waste to death chasing hollow greed?",
            "Nothing travels with them—they only fill bare hands with weight;",
            "Pause and examine with pure reflection, says Saami—",
            "Why not lift ignorance's heavy bundle right off their heads?",
        ],
        "poetic_hi": (
            "झूठे लोभ में मूर्ख भला क्यों मरते रहते?\n"
            "साथ ले जाने को कुछ नहीं, बस बोझ ढोते रहते;\n"
            "शुद्ध विचार कर सामी एक बार देख तो सही—\n"
            "सिर से अविद्या की गठरी क्यों न उतार रखते?"
        ),
        "poetic_en": (
            "Why wear life out pursuing greed that vanishes to air,\n"
            "Loading both arms with heavy baggage nothing lets you bear?\n"
            "Look with honest thinking, says Saami, clear and mild—\n"
            "Lift the bundle of ignorance down and rest like a child."
        ),
        "explanation_hi": "जिस गठरी ('अविदिया पंड') का कोई मोल नहीं, उसे सिर पर ढोना मजबूरी नहीं बल्कि हमारी आदत है—शुद्ध विचार करते ही वह उतर सकती है।",
        "explanation_en": "Putting down ignorance's bundle needs no magic—just clean reflection showing how heavy and useless it truly is.",
    },
    {
        "uid": "saami_murkha_062",
        "sloka_num": 62,
        "orig_sloka_num": 62,
        "sub_section": "Murkha",
        "book_page": 85,
        "pdf_page": 100,
        "variants_note": "gl. द्रोही/दूह = विश्वासघात; var. जु (गर), द्रोह (गिया)",
        "lines_dev": [
            "मूरख करि म मोहु, काया माया कुल सां,",
            "छॾी वेंदो चन में, दोही करे दोहु,",
            "अथेई तेंदा दोह, सामी चए सुर ते।",
        ],
        "lines_roman": [
            "mūrakha kari ma mohu, kāyā māyā kula sāṁ,",
            "chaɗī veṁdo cana meṁ, dohī kare dohu,",
            "atheī teṁdā doha, sāmī cae sura te.",
        ],
        "hi": [
            "ओ मूर्ख! काया, माया और कुल से इतना मोह मत कर,",
            "ये विश्वासघाती दगा देकर तुझे एक दिन बियाबान (श्मशान) में छोड़ जाएँगे—",
            "सामी कहते हैं, अंतिम क्षण में तुझे सिर्फ अपने ही भ्रम का दोष साथ मिलेगा!",
        ],
        "en": [
            "Fool, do not cling in infatuation to body, wealth, and clan!",
            "Traitors all, they will desert you out in the silent wild—",
            "Leaving nothing in your lap, says Saami, but your own regret.",
        ],
        "poetic_hi": (
            "हे मूर्ख! काया-माया और कुल से मोह न कर,\n"
            "ये दगा दे तुझे जंगल-मरघट छोड़ जाएँगे;\n"
            "अंत में सामी सिर्फ खुद का ही दोष हाथ लगेगा!"
        ),
        "poetic_en": (
            "Cling not too fierce, O fool, to body, gold, or family name—\n"
            "They leave you in the quiet wild when Time concludes the game,\n"
            "With nothing left beside you but the fault you chose to claim."
        ),
        "explanation_hi": "जिस देह और संसार पर हम सब दाँव लगाते हैं, वे अंतिम क्षण में अकेला छोड़ देते हैं—इसलिए सच्चे आत्म-संबल से जुड़ना अनिवार्य है।",
        "explanation_en": "Everything transient steps away at the final gate; place trust only in what walks through with you.",
    },
    {
        "uid": "saami_murkha_063",
        "sloka_num": 63,
        "orig_sloka_num": 63,
        "sub_section": "Murkha",
        "book_page": 85,
        "pdf_page": 100,
        "variants_note": "crisp 3-line doha warning against losing human life in cleverness",
        "lines_dev": [
            "नामु न निहारिनि, पाई मुंहं मड़हीअ में,",
            "जनम पाण जग में, सो हिरफ़त कियूं हारिनि,",
            "मूरख तो मारिनि, तूं पंहिंजी हथिन पाण खे।",
        ],
        "lines_roman": [
            "nāmu na nihārini, pāī muṁhaṁ maṛahīa meṁ,",
            "janama pāṇa jaga meṁ, so hiraphata kiyūṁ hārini,",
            "mūrakha to mārini, tūṁ paṁhiṁjī hathina pāṇa khe.",
        ],
        "hi": [
            "मिट्टी की झोपड़ी (देह) में मुँह छिपाकर वे प्रभु-नाम का ध्यान नहीं करते,",
            "जगत में जन्म पाकर वे चालाकी-दिखावे में ही सब कुछ हार बैठते हैं—",
            "ओ मूर्ख! तू इस तरह अपने ही हाथों से अपना सर्वनाश कर रहा है!",
        ],
        "en": [
            "Face buried in a hut of clay, they never gaze on the Name,",
            "Losing the entire boon of birth through worldly cleverness—",
            "O fool, you strike yourself down with your very own hands!",
        ],
        "poetic_hi": (
            "तन-मड़ही में मुँह छिपा हरि-नाम न निहारें,\n"
            "जग में जनम पा चालाकी में सब हारें;\n"
            "हे मूर्ख! अपने हाथों ही खुद को क्यों मारे?"
        ),
        "poetic_en": (
            "Head tucked inside a hut of clay, they miss the living Name,\n"
            "Spending the miracle of birth on clever little games—\n"
            "Striking yourself down by your own hands without other blame."
        ),
        "explanation_hi": "आत्मा का नाश कोई बाहर का शत्रु नहीं करता; प्रभु-नाम छोड़कर चालाकी में उलझना स्वयं के हाथों आत्म-हानि है।",
        "explanation_en": "Forgetting the Name turns cleverness into self-inflicted ruin.",
    },
    {
        "uid": "saami_murkha_064",
        "sloka_num": 64,
        "orig_sloka_num": 64,
        "sub_section": "Murkha",
        "book_page": 86,
        "pdf_page": 101,
        "variants_note": "vivid warning: sudden Death ('ओचितो कालु') turns the whole world to dust",
        "lines_dev": [
            "मूरख छॾु गुमानु, काया माया कुल जो,",
            "जपी वठु जाॻी करे, पद बिना भगवानु,",
            "अची हणंदो ओचितो, कालु क़हारी कानु,",
            "सामी सभु जहानु, मारी जंहिं मती कियो।",
        ],
        "lines_roman": [
            "mūrakha chaɗu gumānu, kāyā māyā kula jo,",
            "japī vaṭhu jāɠī kare, pada binā bhagavānu,",
            "acī haṇaṁdo ocito, kālu qahārī kānu,",
            "sāmī sabhu jahānu, mārī jaṁhiṁ matī kiyo.",
        ],
        "hi": [
            "ओ मूर्ख! काया, माया और कुल का व्यर्थ घमंड छोड़ दे,",
            "जागकर, आडंबर छोड़कर, सच्चे मन से भगवान का स्मरण कर ले,",
            "अचानक आकर विकराल काल अपना बाण चला देगा—",
            "सामी कहते हैं, जिसने पूरे के पूरे जगत को मारकर मिट्टी में मिला दिया।",
        ],
        "en": [
            "Fool, drop your pride in body, wealth, and family line!",
            "Wake up and remember God without hollow show,",
            "For sudden, relentless Death will draw and loose his arrow—",
            "Reducing the entire world to dust, says Saami.",
        ],
        "poetic_hi": (
            "हे मूर्ख! काया, माया, कुल का गुमान छोड़ दे,\n"
            "जागकर आडंबर तज भगवान से नाता जोड़ ले;\n"
            "अचानक काल आकर विकराल तीर चलाएगा—\n"
            "जिसने सारे जग को मार मिट्टी में मिला दिया!"
        ),
        "poetic_en": (
            "Drop pride in body, gold, and clan, O foolish soul today;\n"
            "Wake up and hold God's memory without a showy display.\n"
            "For suddenly fierce Death arrives to loose his certain dart—\n"
            "Turning the entire boasting world to dust in every part."
        ),
        "explanation_hi": "'अची हणंदो ओचितो' (अचानक आकर मारेगा)—मृत्यु कभी तारीख़ बताकर नहीं आती, इसलिए अहंकार आज ही छोड़ना श्रेयस्कर है।",
        "explanation_en": "Death sends no advance notice; waking to remember God belongs to this very breath.",
    },
    {
        "uid": "saami_murkha_065",
        "sloka_num": 65,
        "orig_sloka_num": 65,
        "sub_section": "Murkha",
        "book_page": 86,
        "pdf_page": 101,
        "variants_note": "gl. मिलण/मैल; वणी = अच्छी लगे; var. संतान (गिया), पंहिंजी (को)",
        "lines_dev": [
            "मूरख कोह हणे, तो संचा कूड़ा जीअ में,",
            "इहा पंड खलल जी, सामी कीअं कठे?",
            "जुरणा री जगदीस जी, ॿी सभ ॻाल्ह वणे,",
            "कठी न पौंए हटे, मती मैल ममत जी?",
        ],
        "lines_roman": [
            "mūrakha kohu haṇe, to saṁcā kūṛā jīa meṁ,",
            "ihā paṁḍa khalala jī, sāmī kīaṁ kaṭhe?",
            "juraṇā rī jagadīsa jī, ɓī sabha ɠālha vaṇe,",
            "kaṭhī na pauṁe haṭe, matī maila mamata jī?",
        ],
        "hi": [
            "मूर्ख अपने मन में झूठे संचय-विचार भला क्यों करता है?",
            "सामी कहते हैं, वह अशांति की इतनी भारी गठरी कैसे ढोकर चल रहा है?",
            "जगदीश्वर से जुड़े बिना उसे बाकी हर दूसरी बात मीठी लगती है—",
            "क्या वह धरती पर झुककर ममता की मैल को कभी धोकर हटा नहीं पाएगा?",
        ],
        "en": [
            "Why does the fool pile hollow notions inside his mind?",
            "How does he haul this heavy bale of turmoil, asks Saami?",
            "Apart from union with God, every idle rumor delights him—",
            "Will he never scrape away the clinging crust of 'my own'?",
        ],
        "poetic_hi": (
            "मन में झूठी गठरी मूर्ख भला क्यों जोड़ता?\n"
            "अशांति का इतना बोझ सामी कैसे ढोता?\n"
            "जगदीश से जुड़े बिन बाकी सब बातें भाती हैं—\n"
            "ममता की मैली परत कब दूर हटा पाता?"
        ),
        "poetic_en": (
            "Why keep piling hollow notions high inside the head?\n"
            "How carry such a bale of tumult all the way to bed?\n"
            "Apart from joining God, every idle tale tastes sweet—\n"
            "When will you drop the dust of 'mine' right down beneath your feet?"
        ),
        "explanation_hi": "जब तक मन को जगदीश्वर से जुड़ने का स्वाद नहीं आता, उसे हर बेकार चर्चा और ममता का मैल स्वादिष्ट लगता रहता है।",
        "explanation_en": "Without tasting union with God, every noisy distraction feels sweeter than freedom.",
    },
    {
        "uid": "saami_murkha_066",
        "sloka_num": 66,
        "orig_sloka_num": 66,
        "sub_section": "Murkha",
        "book_page": 86,
        "pdf_page": 101,
        "variants_note": "gl. लिव = लगन; बुक भरी लाइनि मती = मुट्ठी भर मिट्टी मुँह पर डालना",
        "lines_dev": [
            "नाहक़ु विञाईं, तो मूरख माणकु देह खे,",
            "सामी संतनि सां मिली, लिखी न लाईं,",
            "जाणी सति संसार खे, रोईं अऊं खाईं,",
            "बुक भरी लाईं, तो मती पांहिंजी मुंहं खे।",
        ],
        "lines_roman": [
            "nāhaqu viñāīṁ, to mūrakha māṇaku deha khe,",
            "sāmī saṁtani sāṁ milī, likhī na lāīṁ,",
            "jāṇī sati saṁsāra khe, roīṁ aūṁ khāīṁ,",
            "buka bharī lāīṁ, to matī pāṁhiṁjī muṁhaṁ khe.",
        ],
        "hi": [
            "ओ मूर्ख! तू अकारण ही इस माणक जैसी अमूल्य देह को गँवा रहा है,",
            "सामी कहते हैं, संतों से मिलकर भी तूने अपनी ध्यान-लग्न नहीं लगाई,",
            "संसार को सत्य मानकर तू बस रोने और खाने में लगा रहा,",
            "और इस तरह तू अपने ही मुँह पर मुट्ठी भर धूल मलता रहा!",
        ],
        "en": [
            "Needlessly you squander this ruby body, O fool,",
            "Even meeting saints, says Saami, you never fixed your heart;",
            "Taking the world for truth, you spent life eating and weeping—",
            "Scooping handfuls of dust straight onto your own face!",
        ],
        "poetic_hi": (
            "व्यर्थ गँवाता मूर्ख इस माणक-देह को,\n"
            "संतों संग मिल सामी ध्यान न लगाया है;\n"
            "जग को सच मान बस रोता-खाता रहा—\n"
            "अपने ही मुँह मुट्ठी भर धूल लगाया है!"
        ),
        "poetic_en": (
            "Needlessly you throw away this ruby body rare,\n"
            "Unmoved even when the saints invite you home to share.\n"
            "Weeping and feeding over shadows taken as your own—\n"
            "Throwing handfuls of gray dust upon your face alone."
        ),
        "explanation_hi": "'रोईं अऊं खाईं'—जीवन यदि केवल खाने और रोने में बीत जाए और संतों की संगत का लाभ न उठाया जाए, तो यह अमूल्य देह व्यर्थ चली जाती है।",
        "explanation_en": "Spending a ruby life merely eating and worrying throws away the rarest gift granted to a soul.",
    },
    {
        "uid": "saami_murkha_067",
        "sloka_num": 67,
        "orig_sloka_num": 67,
        "sub_section": "Murkha",
        "book_page": 87,
        "pdf_page": 102,
        "variants_note": "crisp 3-line doha: striking an axe on one's own neck ('कुहाड़ो कंध ते')",
        "lines_dev": [
            "मूरख मन अजाण, तूं पाणु न पसिं पाण में,",
            "पाई मुंहं मड़हीअ में, जीइनि तान न अजाण,",
            "पंहिंजी हथिन पाण, तो हणिं कुहाड़ो कंध ते।",
        ],
        "lines_roman": [
            "mūrakha mana ajāṇa, tūṁ pāṇu na pasiṁ pāṇa meṁ,",
            "pāī muṁhaṁ maṛahīa meṁ, jīini tāna na ajāṇa,",
            "paṁhiṁjī hathina pāṇa, to haṇiṁ kuhāṛo kaṁdha te.",
        ],
        "hi": [
            "ओ अनजान मन वाले मूर्ख! तू अपने ही भीतर स्वयं को क्यों नहीं देखता?",
            "मिट्टी की झोपड़ी (देह) में मुँह डाले हुए तुझे जीवन के सच्चे आनंद का भी होश नहीं,",
            "तू तो अपने ही हाथों से अपनी ही गर्दन पर कुल्हाड़ी चला रहा है!",
        ],
        "en": [
            "Ignorant fool, why fail to behold yourself inside yourself?",
            "Face stuck inside a clay hut, you never know life's joy—",
            "Bringing the axe down straight across your own neck by your own hands!",
        ],
        "poetic_hi": (
            "हे अनजान मूर्ख! भीतर अपना आपा क्यों न देखे?\n"
            "देह-झोपड़ी में मुँह छिपा सच्चा रस न चखे;\n"
            "अपने ही हाथों अपनी गर्दन कुल्हाड़ी मारे!"
        ),
        "poetic_en": (
            "Unwise fool, why miss the Self sitting plain inside?\n"
            "Buried in a hut of clay with quiet joy denied—\n"
            "Swinging the axe straight down on your own neck with pride."
        ),
        "explanation_hi": "अपना सबसे बड़ा अनिष्ट अज्ञानवश हम खुद करते हैं—कुल्हाड़ी किसी और के हाथ में नहीं, अपने ही हाथों में है।",
        "explanation_en": "No stranger swings the axe—unawareness puts the blade right in our own hands.",
    },
    {
        "uid": "saami_murkha_068",
        "sloka_num": 68,
        "orig_sloka_num": 68,
        "sub_section": "Murkha",
        "book_page": 87,
        "pdf_page": 102,
        "variants_note": "gl. मरगु = मौत; आळस = आलस्य/निद्रा; var. अंधो अतासी (गिया), गुरमुखी में कोनही (गिया)",
        "lines_dev": [
            "विड़हा सभ लधी, मूरख सुमहियो निंड में,",
            "सामी मरग मथन कों, रातियूं ॾींहं सधी,",
            "अंधी अण सही खे, कॾी कीन छधी,",
            "जे पिरिन पाण गॾी, त जाॻी मिली संत सां।",
        ],
        "lines_roman": [
            "viṛahā sabha ladhī, mūrakha sumahiyo niṁḍa meṁ,",
            "sāmī maraga mathana koṁ, rātiyūṁ ɗīṁhaṁ sadhī,",
            "aṁdhī aṇa sahī khe, kaɗī kīna chadhī,",
            "je pirina pāṇa gaɗī, ta jāɠī milī saṁta sāṁ.",
        ],
        "hi": [
            "सारे व्यर्थ झगड़े-प्रपंच पाकर मूर्ख अज्ञान की नींद में सोया रहा,",
            "सामी कहते हैं, जबकि मृत्यु दिन-रात सिर के ऊपर खड़ी पुकार रही है,",
            "उसने अंधे आलस्य और असत्य को कभी भी छोड़ा नहीं—",
            "यदि वह प्रियतम के संग लगना चाहे तो जागकर सच्चे संतों से मिल जाए।",
        ],
        "en": [
            "Loaded with tangled quarrels, the fool sleeps on in ignorance,",
            "While Death stands calling right overhead, says Saami, night and day;",
            "Refusing ever to release blind sloth and hollow habit—",
            "Yet if he longs for the Beloved, let him wake and join the saints.",
        ],
        "poetic_hi": (
            "झमेले जोड़कर मूर्ख गहरी नींद में सोया रहा,\n"
            "सामी! मौत रात-दिन सिर पर खड़ी पुकार रही;\n"
            "अंधा आलस्य और झूठ उसने कभी न छोड़ा—\n"
            "प्रिय से मिलना हो तो जागकर संतों संग मिल जा!"
        ),
        "poetic_en": (
            "Hugging stale quarrels, the fool sleeps deep while moments slip away,\n"
            "Though Death calls plainly overhead through every night and day.\n"
            "Clinging to sloth and shadows without stepping back from pride—\n"
            "Wake up and join the saints if you would walk the Beloved's side."
        ),
        "explanation_hi": "नींद में पड़े व्यक्ति को केवल एक चीज़ जगाती है—मृत्यु की निकटता की समझ और सच्चे संतों की पुकार।",
        "explanation_en": "Time calls overhead day and night; waking up to walk beside the saints answers it immediately.",
    },
    {
        "uid": "saami_murkha_069",
        "sloka_num": 69,
        "orig_sloka_num": 69,
        "sub_section": "Murkha",
        "book_page": 87,
        "pdf_page": 102,
        "variants_note": "gl. चारि = पानी का झाग/उफ़ान; महमेजां = कोड़े/सख़्तियाँ; completes Murkha (Alif) #1-69!",
        "lines_dev": [
            "जॾी वहियो थे वौ, तॾी मुड़ मुड़हीं कीनकी,",
            "चर चनक चाकी करिनि, पोइ मोटण जो भउ,",
            "हाणे सुर मथे तूं सुणु, महमेजां मलाह जूं।",
        ],
        "lines_roman": [
            "jaɗī vahiyo the vau, taɗī muṛa muṛahīṁ kīnakī,",
            "cara canaka cākī karini, poi moṭaṇa jo bhau,",
            "hāṇe sura mathe tūṁ suṇu, mahamejāṁ malāha jūṁ.",
        ],
        "hi": [
            "जब जीवन-वायु (मृत्यु की आँधी) बह जाएगी, तब लौटकर आना संभव न होगा,",
            "जब चक्की के पाट घूमने लगेंगे और भँवर में नाव फँस जाएगी, तब लौटने का भय सताएगा—",
            "इसलिए अभी सचेत होकर सुन ले, वरना उस नाविक (काल) के कठोर कोड़े सहने पड़ेंगे!",
        ],
        "en": [
            "Once the final wind sweeps out, there is no turning back,",
            "When eddies foam and the wheel grinds round, dread strikes too late—",
            "Heed the warning right now, before the Helmsman's stern whips fall!",
        ],
        "poetic_hi": (
            "जब अंतिम आँधी बह चली, फिर मुड़ना कठिन होगा,\n"
            "भँवर-उफ़ान में फँस जाने पर लौटने का डर होगा;\n"
            "अभी चेतकर सुन ले सामी—वरना मल्लाह के कोड़े सहना होगा!"
        ),
        "poetic_en": (
            "Once the final wind blows out, no boat turns back to bay,\n"
            "And when the grinding whirlpool foams, dread arrives too late to pray—\n"
            "Wake up and listen now before the Helmsman's whips hold sway."
        ),
        "explanation_hi": "मूरख (अलिफ़) का अंतिम श्लोक एक तीव्र चेतावनी है—लौटने का समय अभी है, अंतिम आँधी बहने के बाद केवल पछतावा बचता है।",
        "explanation_en": "Closing all 69 slokas of Murkha (Alif), Saami leaves one stark wakeup call: turn back while the tide still lets you steer.",
    },
]
