#!/usr/bin/env python3
"""Batch 5.10g: Ashiq (Alif) #52-72 (san_0570.pdf pp.742-748, book pp.233-239, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
Sequential sloka_num: 136..156 (preserving orig_sloka_num: 52..72).
Note: #49, #50, #51 (p.741) are deferred cleanly for Phase 6.1 secondary-witness check
due to washed-out right margins on the scan.
21 visually proofed slokas; highlights include head on palm (#53), Gorakhnath (#57),
dot of love (#59), lion's paw (#60), Holi with wisdom-gulal (#66), crossing without a boat (#70),
and the perfect touchstone (#71).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ashiq_alif_052",
        "sloka_num": 136,
        "orig_sloka_num": 52,
        "sub_section": "Ashiq (Alif)",
        "book_page": 233,
        "pdf_page": 742,
        "variants_note": "fn.1 ghaṭī nīṁda (deep sleep); Part 2 Ashiq (Alif) #52",
        "lines_dev": [
            "आशिकनि अलखु, लधो अनिह ऊँघ मूं,",
            "जाणनि कोन अंदर में, पुरशारथु ऐं पखु,",
            "जीअंदे चनी जम सां, वेना कलपित कखु,",
            "बानिया पाई बखु, सुतह पिया सरूप खे।",
        ],
        "lines_roman": [
            "āśikani alakhu, ladho aniha ūṁgha mūṁ,",
            "jāṇani kona aṁdara meṁ, puruśārathu aiṁ pakhu,",
            "jīaṁde canī jama sāṁ, venā kalapita kakhu,",
            "bāṇiyā pāī bakhu, sutaha piyā sarūpa khe.",
        ],
        "hi": [
            "आशिक़ों ने उस अनंत गहरी नींद-समाधि के भीतर से ही अलक्ष्य प्रभु को पा लिया,",
            "वे अपने भीतर किसी कोरे पुरुषार्थ या अहं-पक्ष का अभिमान नहीं रखते।",
            "जीते-जी मृत्यु-भय से निबटकर उन्होंने कल्पना का तिनका अलग रख दिया,",
            "और, सामी कहते हैं, बिना विवाद के स्वतः ही अपने स्वरूप में समा गए।",
        ],
        "en": [
            "Lovers uncovered the Unseen inside boundless deep calm,",
            "Claiming no prideful effort or partisan camp inside.",
            "Settling Death while alive, they set fantasy's straw aside—",
            "Dropping chatter, says Saami, they melted straight into Form.",
        ],
        "poetic_hi": (
            "गहरी अनंत नींद से आशिक़ों ने अलख लिया,\n"
            "भीतर किसी पुरुषार्थ-पक्ष का दावा न किया;\n"
            "जीते-जी जम निबटा कल्पना-तिनका रखा दूर—\n"
            "सामी सहज ही पिए स्वरूप-रस भरपूर।"
        ),
        "poetic_en": (
            "From boundless quiet rest they drew the Unseen out to sight,\n"
            "Holding no boast of striving or partisan camp upright.\n"
            "Settling Death while breathing still, dropping daydream's straw—\n"
            "They melted softly into Form beyond all noisy law."
        ),
        "explanation_hi": "'अनिह ऊँघ'—संकल्प-विकल्प रहित गहरी समाधि में ही अलक्ष्य आत्म-स्वरूप सहज प्रकट होता है।",
        "explanation_en": "Past boasting effort and partisan pride, deep stillness reveals the Unseen.",
    },
    {
        "uid": "saami_ashiq_alif_053",
        "sloka_num": 137,
        "orig_sloka_num": 53,
        "sub_section": "Ashiq (Alif)",
        "book_page": 233,
        "pdf_page": 742,
        "variants_note": "fn.2 āgāha/khabara ḍiaṇa (awake/alert), fn.3 behada (boundless); Part 2 Ashiq (Alif) #53; head on palm",
        "lines_dev": [
            "आशिकनि ओगाह, कहिंखे कियो कीनकी,",
            "रखी सिरु तरीअ ते, हलिया अलतो राह,",
            "सामी सूरीअ ते वञी, सम किन्याउ साह,",
            "अजायबु असगाह, पदु ॾिनाऊं प्रेम सां।",
        ],
        "lines_roman": [
            "āśikani ogāha, kahiṁkhe kiyo kīnakī,",
            "rakhī siru tarīa te, haliyo alato rāha,",
            "sāmī sūrīa te vañī, sama kinyāu sāha,",
            "ajāyabu asagāha, padu ɗināūṁ prema sāṁ.",
        ],
        "hi": [
            "आशिक़ों ने अपने अनुभव का ढिंढोरा किसी के आगे नहीं पीटा,",
            "हथेली पर अपना सिर रखकर वे अनोखे और उलटे प्रेम-पथ पर चल पड़े।",
            "सामी कहते हैं, शूली पर पहुँचकर भी उन्होंने समभाव में अपनी साँसें संभालीं,",
            "और प्रेम से उस अद्भुत, अथाह परम पद का साक्षात्कार किया।",
        ],
        "en": [
            "Lovers announced their hidden state to not a single ear,",
            "Laying their heads on open palms, they walked love's reverse lane.",
            "Even climbing onto the stake, says Saami, their breath stayed even—",
            "Sighting with love that marvelous, fathomless estate.",
        ],
        "poetic_hi": (
            "ढिंढोरा न पीटा आशिक़ों ने किसी भी द्वार,\n"
            "शीश हथेली धर चले उलटी राह अपार;\n"
            "सूली चढ़कर भी सामी सम रखी सब साँस—\n"
            "प्रेम सहित देखा अजब अथाह परम आवास।"
        ),
        "poetic_en": (
            "Not a herald blew aloud about the road they chose,\n"
            "Carrying their heads on palms where love's reverse wind blows.\n"
            "Even atop the stake their breath ran level, calm, and deep—\n"
            "Beholding love's unbounded seat where secret marvels sleep."
        ),
        "explanation_hi": "'रखी सिरु तरीअ ते'—हथेली पर सिर रखकर चलना संत-परंपरा में पूर्ण निर्भीकता का सर्वोच्च प्रतीक है।",
        "explanation_en": "Carrying one's head on the palm embodies fearless surrender without public display.",
    },
    {
        "uid": "saami_ashiq_alif_054",
        "sloka_num": 138,
        "orig_sloka_num": 54,
        "sub_section": "Ashiq (Alif)",
        "book_page": 233,
        "pdf_page": 742,
        "variants_note": "Part 2 Ashiq (Alif) #54",
        "lines_dev": [
            "आशिक़ होशयारी, कई जंहिं कलपत री,",
            "सो सामी गणे कीनकी, पुरुखु ऐं नारी,",
            "ॾिसी सभु मूरत में, मूरत मोचारी,",
            "पाई पदु यारी, मस्तु रहे महराण में।",
        ],
        "lines_roman": [
            "āśiqa hośayārī, kaī jaṁhiṁ kalapata rī,",
            "so sāmī gaṇe kīnakī, purukhu aiṁ nārī,",
            "ɗisī sabhu mūrata meṁ, mūrata mocārī,",
            "pāī padu yārī, mastu rahe maharāṇa meṁ.",
        ],
        "hi": [
            "जिस आशिक़ ने कल्पना छोड़कर सच्ची आत्म-सजगता (होशियारी) साध ली,",
            "वह, सामी कहते हैं, स्त्री और पुरुष के बाहरी भेद नहीं गिनता।",
            "हर रूप के भीतर वह उसी एक सुंदर मूल-स्वरूप को देखता है,",
            "और मैत्री का परम पद पाकर महासागर में मस्त रहता है।",
        ],
        "en": [
            "The lover who kept clear alertness free of fantasy,",
            "Counts neither man nor woman apart, says Saami.",
            "Inside every visible shape he spots the single lovely Form—",
            "Winning friendship's highest seat, ecstatic in the sea.",
        ],
        "poetic_hi": (
            "कल्पना छोड़ होशियारी जिसने साध ली आज,\n"
            "स्त्री-पुरुष का भेद न गिने सामी सम समाज;\n"
            "हर मूरत के बीच देखे एक सुंदर मूरत-सार—\n"
            "पाकर यारी का परम पद मस्त सागर-धार।"
        ),
        "poetic_en": (
            "Keeping crisp awareness clean of daydream's colored paint,\n"
            "He counts no wall between man or woman, king or saint.\n"
            "Inside each passing shape shines forth the lovely single Form—\n"
            "Sailing drunk in friendship's sea beyond all shifting storm."
        ),
        "explanation_hi": "'पुरुखु ऐं नारी' से ऊपर उठकर हर मूर्ति में एक ही सुंदर स्वरूप देखना सच्ची आध्यात्मिक सजगता है।",
        "explanation_en": "Real awareness sees beyond gender labels to one lovely Form inside every being.",
    },
    {
        "uid": "saami_ashiq_alif_055",
        "sloka_num": 139,
        "orig_sloka_num": 55,
        "sub_section": "Ashiq (Alif)",
        "book_page": 234,
        "pdf_page": 743,
        "variants_note": "Part 2 Ashiq (Alif) #55",
        "lines_dev": [
            "सीकी मन करी, वधो गत गुझीअ में,",
            "पवनि नितु पलिन जान, जाणी पीउ परे,",
            "कहिं आशिक हणिस अलइती, बेहद बाणु भरी,",
            "सामी ॾिसी तरी, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "sīkī mana karī, vadho gata gujhīa meṁ,",
            "pavani nitu palina jāna, jāṇī pīu pare,",
            "kahiṁ āśika haṇisa alaītī, behada bāṇu bharī,",
            "sāmī ɗisī tarī, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "मन में चाहत रखकर वह गुप्त अंतः-यात्रा में आगे बढ़ा,",
            "जो प्रियतम को दूर मानते हैं वे नित्य क्षण-क्षण भ्रम में गिरते हैं।",
            "किसी अनोखे आशिक़ ने तानकर असीम ज्ञान-बाण चला दिया—",
            "और, सामी कहते हैं, अपनी ही आँखों से अपने आत्म-स्वरूप को देखकर पार उतर गया।",
        ],
        "en": [
            "With longing set inside the mind, he moved into the hidden path,",
            "While those who deem God distant fall through fleeting moments.",
            "Some rare lover drew and fired the boundless arrow straight—",
            "Crossing free, says Saami, seeing himself with his own eyes.",
        ],
        "poetic_hi": (
            "चाहत मन में धर बढ़ा गुप्त अंतः-डगर,\n"
            "प्रीतम को दूर जान जो गिरते हैं पल-पल;\n"
            "अनोखे आशिक़ ने चला दिया बेहद बाण तान—\n"
            "निज नैनों देख पार हुआ सामी आत्म-निधान।"
        ),
        "poetic_en": (
            "Longing tucked inside his heart, he walked the secret trail,\n"
            "While folks imagining God afar keep stumbling off the rail.\n"
            "One bold lover loosed the boundless arrow clean and straight—\n"
            "Seeing himself with waking eyes, he cleared the harbor gate."
        ),
        "explanation_hi": "'बेहद बाणु'—अंतःकरण में ज्ञान का असीम बाण लगते ही दूरी का भ्रम मिटता है और पार उतरना सहज होता है।",
        "explanation_en": "Loosing the boundless arrow of insight shatters distance and opens direct self-vision.",
    },
    {
        "uid": "saami_ashiq_alif_056",
        "sloka_num": 140,
        "orig_sloka_num": 56,
        "sub_section": "Ashiq (Alif)",
        "book_page": 234,
        "pdf_page": 743,
        "variants_note": "fn.1 mana jī bīmārī (sickness of mind); Part 2 Ashiq (Alif) #56",
        "lines_dev": [
            "वियाधी पूस छॾी, साधू जन संसार में,",
            "मिटे हीन कोड़िनि केतरा, आशिक वधा अॻी,",
            "जीअंदे हलियूं जहान मूं, तकी सां लधी,",
            "ॾिसनि गिआन गॾी, अंदर बाहर आतमा।",
        ],
        "lines_roman": [
            "viyādhī pūsa chaɗī, sādhū jana saṁsāra meṁ,",
            "miṭe hīna koṛini ketarā, āśika vadhā aɠī,",
            "jīaṁde haliyūṁ jahāna mūṁ, takī sāṁ ladhī,",
            "ɗisani giāna gaɗī, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "संसार में सच्चे साधु जनों ने मन के रोग और मोह को छोड़ दिया,",
            "करोड़ों हीन भाव में मिट गए पर आशिक़ आगे बढ़ निकले।",
            "इस जगत में जीते-जी चलते हुए उन्होंने अपनी स्थिर टकटकी से सत्य पा लिया,",
            "और ज्ञान से जुड़कर भीतर और बाहर एक ही आत्मा को देखते हैं।",
        ],
        "en": [
            "True saints in the world put away the mind's nagging illness,",
            "While millions melted small, bold lovers strode ahead.",
            "Walking alive through earth, they caught truth by steady gaze—",
            "Seeing through wisdom's lens one Self within and all around.",
        ],
        "poetic_hi": (
            "मन की बीमारी छोड़ चले साधू जन संसार,\n"
            "करोड़ों हीन मिट गए आशिक़ बढ़े उस पार;\n"
            "जीते-जी जग चलते हुए पक्का ठौर लिया—\n"
            "ज्ञान जुड़ भीतर-बाहर एक आत्म-तेज जिया।"
        ),
        "poetic_en": (
            "Saints laid aside the mind's old fever walking through the lane,\n"
            "While timid millions shrank away, bold lovers cleared the plain.\n"
            "Alive on earth, with steady focus, truth dropped in their hand—\n"
            "Wisdom joins one Self alike across both heart and land."
        ),
        "explanation_hi": "'वियाधी पूस' (मानसिक रोग व चिंता) छोड़ने से ही जीवित अवस्था में भीतर-बाहर अद्वैत दर्शन मिलता है।",
        "explanation_en": "Dropping mental illness uncovers one unbroken Self while still living in the world.",
    },
    {
        "uid": "saami_ashiq_alif_057",
        "sloka_num": 141,
        "orig_sloka_num": 57,
        "sub_section": "Ashiq (Alif)",
        "book_page": 234,
        "pdf_page": 743,
        "variants_note": "Part 2 Ashiq (Alif) #57; Gorakhnath mention",
        "lines_dev": [
            "वञी लोक लॻो, सिठियो हिन संसार मूं,",
            "ताक़त रही न तंहिंखे, जंहिंखे कालु सॾियो,",
            "भली जाणी बाणिया चए, को आशिकु चूड़ छॾियो,",
            "जंहिंखे गुरु गॾियो, गोरख जेहड़ो गिआनवानु।",
        ],
        "lines_roman": [
            "vañī loka laɠo, siṭhiyo hina saṁsāra mūṁ,",
            "tāqata rahī na taṁhiṁkhe, jaṁhiṁkhe kālu saɗiyo,",
            "bhalī jāṇī bāṇiyā cae, ko āśiku cūṛa chaɗiyo,",
            "jaṁhiṁkhe guru gaɗiyo, gorakha jehaṛo giānavānu.",
        ],
        "hi": [
            "सारा संसार भ्रम में पड़कर यहाँ से थक-हारकर चल दिया,",
            "जब मृत्यु ने पुकारा तो किसी में ज़रा भी शक्ति शेष न रही।",
            "सामी (बाणिया) कहते हैं, कोई समझदार आशिक़ ही इस संसार की बाज़ी को जीतकर छूटा,",
            "जिसे गोरखनाथ जैसा ज्ञानी और समर्थ सतगुरु मिल गया।",
        ],
        "en": [
            "Crowds drifted off exhausted from this passing world,",
            "Left powerless the instant Death leaned down to call their name.",
            "Only a wise lover, says Saami, stepped clean free of the pile—",
            "Blessed to meet a teacher sage and bright as Gorakhnath.",
        ],
        "poetic_hi": (
            "थक-हार चल दिया जग सारा इस संसार मूं,\n"
            "काल के पुकारते ही न बल बचा तन मूं;\n"
            "बिरला आशिक़ समझदार सामी छूट गया आज—\n"
            "गोरख-समान ज्ञानी गुरु मिल गए सिरताज।"
        ),
        "poetic_en": (
            "Weary crowds walked out empty from this crowded market square,\n"
            "All boasted strength dissolved the moment Death called in the air.\n"
            "Only a rare clear lover slipped unburdened through the gate—\n"
            "Met by a teacher wise as Gorakhnath before too late."
        ),
        "explanation_hi": "'गोरख जेहड़ो गिआनवानु'—नाथ-योगी गोरखनाथ के आदरपूर्ण उल्लेख से सामी समर्थ गुरु के महत्व को रेखांकित करते हैं।",
        "explanation_en": "Honoring Gorakhnath underscores how decisive an awakened Guru is before Death calls.",
    },
    {
        "uid": "saami_ashiq_alif_058",
        "sloka_num": 142,
        "orig_sloka_num": 58,
        "sub_section": "Ashiq (Alif)",
        "book_page": 235,
        "pdf_page": 744,
        "variants_note": "Part 2 Ashiq (Alif) #58",
        "lines_dev": [
            "लोड़ी लधो जन, पको पेरु पिरिनि जो,",
            "से सदा रिमझिम हूलद में, सामी पाणु पसनि,",
            "फुरनी कों फारिकु थी, मिली मौजां कनि,",
            "रता रंगि रहनि, अठई पहर अंदर में।",
        ],
        "lines_roman": [
            "loṛī ladho jana, pako peru pirini jo,",
            "se sadā rimajhima hūlada meṁ, sāmī pāṇu pasani,",
            "phuranī koṁ phāriku thī, milī maujāṁ kani,",
            "ratā raṁgi rahani, aṭhaī pahara aṁdara meṁ.",
        ],
        "hi": [
            "जिन्होंने खोजकर प्रियतम का पक्का पदचिह्न पा लिया,",
            "सामी कहते हैं, वे सदैव आनंद की रिमझिम फुहार में अपना ही स्वरूप देखते हैं।",
            "मन की चंचल फुरना से मुक्त होकर वे मिलन की मौजें भोगते हैं,",
            "और आठों पहर भीतर ही प्रेम-रंग में लाल डूबे रहते हैं।",
        ],
        "en": [
            "Those who searched and found the Beloved's steady track,",
            "Behold themselves, says Saami, inside a gentle joyful drizzle.",
            "Freed from buzzing thoughts, they revel in union's bliss—",
            "Dyed deep crimson within across all eight watches.",
        ],
        "poetic_hi": (
            "खोज लिया जिन साधकों ने प्रीतम-पग निशान,\n"
            "रिमझिम सुख-वर्षा बीच सामी देखें निज जान;\n"
            "फुरना से आज़ाद होकर मिलें मौज अपार—\n"
            "आठों पहर भीतर रँगें लाल प्रेम के धार।"
        ),
        "poetic_en": (
            "Tracking down with patience the Beloved's certain mark,\n"
            "They see themselves inside soft rain beyond all passing dark.\n"
            "Free of mind's incessant chatter, reveling calm inside—\n"
            "All eight watches dyed deep crimson in love's quiet tide."
        ),
        "explanation_hi": "'रिमझिम हूलद'—भीतर रिमझिम वर्षा जैसी शीतल आनंद-ध्वनि आठों पहर प्रेमी को घेरे रहती है।",
        "explanation_en": "Soft celebratory rain images uninterrupted joy inside all eight watches.",
    },
    {
        "uid": "saami_ashiq_alif_059",
        "sloka_num": 143,
        "orig_sloka_num": 59,
        "sub_section": "Ashiq (Alif)",
        "book_page": 235,
        "pdf_page": 744,
        "variants_note": "Part 2 Ashiq (Alif) #59; 3-line sloka; dot/point of love",
        "lines_dev": [
            "इश्क जो नुकतो, समझियो जंहिं सामी चए,",
            "जीअंदे तंहिं जहान सां, लेखो कियो चुकतो,",
            "करे मनु मुकतो, सुम्हियो सुखमत सेज ते।",
        ],
        "lines_roman": [
            "iśka jo nukato, samajhiyo jaṁhiṁ sāmī cae,",
            "jīaṁde taṁhiṁ jahāna sāṁ, lekho kiyo cukato,",
            "kare manu mukato, sumhiyo sukhamata seja te.",
        ],
        "hi": [
            "जिसने प्रेम के सूक्ष्म बिंदु (नुक्ते) को समझ लिया, सामी कहते हैं,",
            "उसने जीते-जी ही इस संसार के साथ अपना सारा हिसाब चुकता कर दिया।",
            "मन को पूरी तरह मुक्त करके वह गहरी सुखद शांति की सेज पर सो गया।",
        ],
        "en": [
            "Whoever caught the single subtle point of love, says Saami,",
            "Settled his entire account with the world while still alive.",
            "Setting the mind completely free, he slept on deep peace's couch.",
        ],
        "poetic_hi": (
            "समझ लिया जिसने प्रेम का एक सूक्ष्म नुक़्ता आज,\n"
            "जीते-जी निपटा लिया सामी सब जग का काज;\n"
            "मन को पूरा मुक्त कर सोया सुख की सेज—\n"
            "न बाकी कोई कर्ज रहा न कोई दुनिया-तेज।"
        ),
        "poetic_en": (
            "Catching just the single subtle dot that centers love,\n"
            "He paid his worldly ledger off beneath the sky above.\n"
            "Loosing the mind completely clean from every lingering tie—\n"
            "He stretched asleep on deep calm's bed beneath a quiet sky."
        ),
        "explanation_hi": "'इश्क जो नुकतो'—हज़ार किताबों की जगह प्रेम का एक सूक्ष्म बिंदु ही जीवन का हिसाब चुकता कर देता है।",
        "explanation_en": "Understanding love's single point settles every earthly debt while breathing.",
    },
    {
        "uid": "saami_ashiq_alif_060",
        "sloka_num": 144,
        "orig_sloka_num": 60,
        "sub_section": "Ashiq (Alif)",
        "book_page": 235,
        "pdf_page": 744,
        "variants_note": "fn.1 mūn (Ko.); Part 2 Ashiq (Alif) #60; lion-paw image",
        "lines_dev": [
            "इश्कु कमायो जन, पुछु तिनि कों हैरान,",
            "त जुगिति सां जोड़ी करे, लोकी ॾस ॾियनि,",
            "चंभो हणी शेर जान, मारी मति कनि,",
            "तंहिंकों पोइ पुजनि, सामी सुध सरूप खे।",
        ],
        "lines_roman": [
            "iśku kamāyo jana, puchu tini koṁ hairāna,",
            "ta jugiti sāṁ joṛī kare, lokī ɗasa ɗiyani,",
            "caṁbho haṇī śera jāna, mārī mati kani,",
            "taṁhiṁkoṁ poi pujani, sāmī sudha sarūpa khe.",
        ],
        "hi": [
            "जिन साधकों ने प्रेम की सच्ची कमाई की है, हे विस्मित साधक, जाकर उन्हीं से पूछो,",
            "तभी वे युक्तिपूर्वक अनुभव जोड़कर तुझे सही पता बताएँगे।",
            "सिंह की भाँति पंजा मारकर पहले वे अहंकारी बुद्धि को मार गिराते हैं—",
            "सामी कहते हैं, उसके बाद ही वे शुद्ध आत्म-स्वरूप तक पहुँचते हैं।",
        ],
        "en": [
            "Ask those astonished ones who earned the wealth of love—",
            "With skillful grace they will piece the living clue together.",
            "Swiping like a lion, first they strike down arrogant intellect—",
            "Only then, says Saami, do they arrive at the spotless Form.",
        ],
        "poetic_hi": (
            "इश्क़ की जिसने की कमाई उन्हीं से पूछ ले राह,\n"
            "युक्ति संग वे जोड़कर देंगे सच्चा पता-उजाह;\n"
            "शेर-सा पंजा मारकर मति-अहं को दें मार—\n"
            "तब सामी पहुंचे शुद्ध स्वरूप के अमर द्वार।"
        ),
        "poetic_en": (
            "Go ask astonished travelers who labored hard at love,\n"
            "They piece the living clues together smoothly from above.\n"
            "One lion's swipe flattens shrewd pride down upon the floor—\n"
            "Only then, says Saami, they cross the spotless door."
        ),
        "explanation_hi": "'चंभो हणी शेर जान'—शुद्ध स्वरूप की प्राप्ति से पहले अहंकारी तर्क-बुद्धि को शांत करना आवश्यक है।",
        "explanation_en": "Lion-hearted courage silences puffed-up intellect so pure Being can appear.",
    },
    {
        "uid": "saami_ashiq_alif_061",
        "sloka_num": 145,
        "orig_sloka_num": 61,
        "sub_section": "Ashiq (Alif)",
        "book_page": 236,
        "pdf_page": 745,
        "variants_note": "Part 2 Ashiq (Alif) #61; 3-line sloka",
        "lines_dev": [
            "इश्क होशियारी जन, तिनि खे अठई पहर मुशाहिदो,",
            "दिल संदी दरियाह में, टुभी मारी तन,",
            "हू नितु लका पसिनि, लोकु न लखे तनि खे।",
        ],
        "lines_roman": [
            "iśka hośayārī jana, tini khe aṭhaī pahara muśāhido,",
            "dila saṁdī dariyāha meṁ, ṭubhī mārī tana,",
            "hū nitu lakā pasini, loku na lakhe tani khe.",
        ],
        "hi": [
            "जिन प्रेमियों ने इश्क़ की सच्ची सजगता पा ली, उन्हें आठों पहर दिव्य साक्षात्कार रहता है,",
            "अपने ही हृदय की गहरी नदी में उन्होंने डुबकी लगा ली है।",
            "वे नित्य उस परम मिलन का दर्शन करते हैं, पर संसार उन्हें पहचान नहीं पाता।",
        ],
        "en": [
            "Those keeping sharp alertness in love enjoy unbroken witness,",
            "Having plunged deep into the river flowing through their hearts.",
            "Every moment they see His face, unrecognized by the crowd.",
        ],
        "poetic_hi": (
            "इश्क़-होशियारी वालों को आठों पहर साक्षात,\n"
            "दिल-दरिया में डुबकी मार बुझाई सारी तात;\n"
            "नित दिन-रात दरस पाएं छिपे लोक की आँख—\n"
            "सामी जग पहचाने नाहिं उनकी निर्मल साख।"
        ),
        "poetic_en": (
            "Alert in love, all eight watches open clear to witness sight,\n"
            "Diving inside the heart's own river running deep and bright.\n"
            "Forever beholding the Friend face to face in secret grace—\n"
            "While passing crowds walk right beside and never read their face."
        ),
        "explanation_hi": "'मुशाहिदो' (अखंड साक्षात्कार)—बाहरी दुनिया के अनजान रहते हुए प्रेमी भीतर आठों पहर दर्शन में डूबा रहता है।",
        "explanation_en": "Continuous inner witnessing unfolds quietly unseen by bustling crowds.",
    },
    {
        "uid": "saami_ashiq_alif_062",
        "sloka_num": 146,
        "orig_sloka_num": 62,
        "sub_section": "Ashiq (Alif)",
        "book_page": 236,
        "pdf_page": 745,
        "variants_note": "fn.1 dīdāru, fn.2 vaṭan/karī (taking/buying); Part 2 Ashiq (Alif) #62",
        "lines_dev": [
            "लिव जादू लाई, जानीअ जॾियो जीअ खे,",
            "सो अथंदी वहंदी घुटे जान, चेत चुटी खाई,",
            "कहिंखे हालु अंदर जो, बाणिया न बुधाई,",
            "वेनो विहाई, सौदो इश्क अबेद जो।",
        ],
        "lines_roman": [
            "liva jādū lāī, jānīa jaɗiyo jīa khe,",
            "so athaṁdī vahaṁdī ghuṭe jāna, ceta cuṭī khāī,",
            "kahiṁkhe hālu aṁdara jo, bāṇiyā na budhāī,",
            "veno vihāī, saudo iśka abeda jo.",
        ],
        "hi": [
            "प्रियतम ने अपनी लिव का जादू डालकर मेरी आत्मा को जकड़ लिया,",
            "उठते-बैठते, चलते-फिरते चेतना मानो उसी डोर की चोट से खिंचती रहती है।",
            "सामी (बाणिया) अपने भीतर का हाल किसी से भी नहीं कहता—",
            "चुपचाप उसने अद्वैत इश्क़ का अनमोल सौदा खरीद लिया है।",
        ],
        "en": [
            "Casting longing's spell, the Beloved fastened my soul tight,",
            "Waking, walking, awareness tugs like a bird caught on a string.",
            "Saami tells nobody outside his hidden inward state—",
            "Quietly buying the priceless trade of non-dual love.",
        ],
        "poetic_hi": (
            "लिव का जादू डाल जानी ने मन लिया बांध,\n"
            "चलते-फिरते चेतना खिंचती जैसे पावन काँध;\n"
            "भीतर का यह हाल सामी किसी से कहे न खोल—\n"
            "चुपके खरीद लिया सौदा अभेद इश्क़ अमोल।"
        ),
        "poetic_en": (
            "Weaving longing's gentle spell, the Friend captured the soul,\n"
            "Walking, sitting, awareness tugs steadily toward the goal.\n"
            "Never broadcasting inward news across a curious street—\n"
            "Quietly buying non-dual love where trade is clean and sweet."
        ),
        "explanation_hi": "'सौदो इश्क अबेद जो'—मौन रहकर अद्वैत प्रेम का सौदा कर लेना ही सच्चे वणिक-संत की चतुराई है।",
        "explanation_en": "Buying non-dual love in silence keeps the rarest bargain safely guarded.",
    },
    {
        "uid": "saami_ashiq_alif_063",
        "sloka_num": 147,
        "orig_sloka_num": 63,
        "sub_section": "Ashiq (Alif)",
        "book_page": 236,
        "pdf_page": 745,
        "variants_note": "Part 2 Ashiq (Alif) #63",
        "lines_dev": [
            "हद बेहद भरपूर, सत लखाइनि सुपिरी,",
            "अती को आशिकु ॾिसी, हाजिरां हजूरु,",
            "जंहिंखे ॾिनो सतगुरूअ, सामी निरमलु नूरु,",
            "छॾी कलपित कूड़ु, अस्थित थी आकास जान।",
        ],
        "lines_roman": [
            "hada behada bharapūra, sata lakhāini suparī,",
            "atī ko āśiku ɗisī, hājirāṁ hajūru,",
            "jaṁhiṁkhe ɗino satagurūa, sāmī niramalu nūru,",
            "chaɗī kalapita kūṛu, asthita thī ākāsa jāna.",
        ],
        "hi": [
            "सीमा और असीम दोनों में परिपूर्ण सत्य सुंदर प्रियतम को दर्शाता है,",
            "वहाँ कोई बिरला आशिक़ ही उसे प्रत्यक्ष हाज़िर देख पाता है—",
            "जिसे, सामी कहते हैं, सतगुरु ने निर्मल ज्योति प्रदान की हो,",
            "जो कल्पना के झूठ को छोड़कर आकाश की तरह अडिग हो गया।",
        ],
        "en": [
            "Brimming through bounded and boundless alike, truth shows the Friend,",
            "Sighted face to face by some rare lover standing near—",
            "To whom, says Saami, the true Guru gifted spotless light,",
            "Dropping imagined falsehood to hold steady like the sky.",
        ],
        "poetic_hi": (
            "हद-बेहद भरपूर सत्य सुपिरी झलके साफ,\n"
            "बिरला आशिक़ देखता हाज़िर-नाज़िर आप;\n"
            "जिसे सतगुरु दे गए निर्मल ज्योति-प्रकाश—\n"
            "कल्पना-झूठ उतार अचल रहा ज्यों आकाश।"
        ),
        "poetic_en": (
            "Filling limits and infinity, truth holds the Lovely One,\n"
            "Seen face to face by one rare eye bright as the morning sun.\n"
            "Given spotless Guru-light to clear imagined lies—\n"
            "He stands unshakable and clean like open summer skies."
        ),
        "explanation_hi": "सीमा में भी वही है और असीम में भी वही—सतगुरु की ज्योति झूठी कल्पना मिटाकर इसे प्रत्यक्ष दिखाती है।",
        "explanation_en": "Spotless Guru-light unveils the Beloved filling both bounded and boundless realms.",
    },
    {
        "uid": "saami_ashiq_alif_064",
        "sloka_num": 148,
        "orig_sloka_num": 64,
        "sub_section": "Ashiq (Alif)",
        "book_page": 237,
        "pdf_page": 746,
        "variants_note": "fn.1 tarāra (sword/lightning); Part 2 Ashiq (Alif) #64",
        "lines_dev": [
            "सामी वसि वही, अविद्या जी आराह में,",
            "पूरणु जाणी पीअ खे, को आशिकु अचलु रहे,",
            "जो कटी खड़ग खमिया जो, पंज ई दुस दहे,",
            "जेका अची ठहे, सामी रखी सिर ते।",
        ],
        "lines_roman": [
            "sāmī vasi vahī, avidyā jī ārāha meṁ,",
            "pūraṇu jāṇī pīa khe, ko āśiku acalu rahe,",
            "jo kaṭī khaṛaga khamiyā jo, paṁja ī dusa dahe,",
            "jekā acī ṭhahe, sāmī rakhī sira te.",
        ],
        "hi": [
            "सामी कहते हैं, अविद्या की तेज़ धार में भले सब बह जाएं,",
            "प्रियतम को पूर्ण जानकर कोई बिरला आशिक़ ही अडिग रहता है।",
            "वह क्षमा की तलवार से पाँचों दुष्ट विकारों को काटकर जला देता है,",
            "और जो भी परिस्थिति सामने आए उसे सिर-माथे स्वीकार करता है।",
        ],
        "en": [
            "Even while crowds sweep down ignorance's swift current,",
            "Knowing the Beloved whole, a rare lover holds rock-firm.",
            "With forgiveness' sword he slashes and burns the five inner foes—",
            "Accepting cleanly on his head whatever life delivers.",
        ],
        "poetic_hi": (
            "अविद्या की बाढ़ में भले सब जाएं बह,\n"
            "पूर्ण प्रभू को जान आशिक़ अचल खड़ा रह;\n"
            "क्षमा-खड़ग से काट जलाए पाँचों दुष्ट विकार—\n"
            "जो आ पड़े सो सामी सिर पर ले स्वीकार।"
        ),
        "poetic_en": (
            "Though rushing ignorance sweep every careless boat away,\n"
            "Knowing the Beloved whole, the lover holds his stay.\n"
            "Wielding forgiveness' blade to burn the five fierce foes—\n"
            "He bows and takes upon his head whatever moment blows."
        ),
        "explanation_hi": "'खड़ग खमिया जो'—क्षमा की तलवार से पाँच विकार कटते हैं और प्रारब्ध को सहर्ष स्वीकारने की शक्ति मिलती है।",
        "explanation_en": "Forgiveness' blade cuts the five foes and welcomes every moment with grace.",
    },
    {
        "uid": "saami_ashiq_alif_065",
        "sloka_num": 149,
        "orig_sloka_num": 65,
        "sub_section": "Ashiq (Alif)",
        "book_page": 237,
        "pdf_page": 746,
        "variants_note": "variant 'mūrakha mata (Gi.)'; Part 2 Ashiq (Alif) #65",
        "lines_dev": [
            "अण हूँदी हरकत, माया रचे रास कई,",
            "तंहिंमें लोक लुड़ी विया, मूरख मन जी मत,",
            "आशिक चड़हिया अच ते, लख सां हणी लत,",
            "कटी सभु कलपित, सीतलु थिया सामी चए।",
        ],
        "lines_roman": [
            "aṇa hūṁdī harakata, māyā race rāsa kaī,",
            "taṁhiṁmeṁ loka luṛī viyā, mūrakha mana jī mata,",
            "āśika caṛhiyā aca te, lakha sāṁ haṇī lata,",
            "kaṭī sabhu kalapita, sītalu thiyā sāmī cae.",
        ],
        "hi": [
            "असत् होते हुए भी माया नाना प्रकार के खेल और रास रचती है,",
            "मूर्ख मन की मति में फँसकर सारे लोग उसी में बह जाते हैं।",
            "पर आशिक़ उस अनंत को पहचान कर माया को लात मारकर शिखर पर चढ़ गए—",
            "सारी कल्पना काटकर, सामी कहते हैं, वे शीतल हो गए।",
        ],
        "en": [
            "Spinning unreal motion, Maya stages endless dances,",
            "Sweeping crowds away through the foolish mind's own scheme.",
            "Yet lovers kicked her aside to climb the peak with steady sight—",
            "Slicing illusion clean, says Saami, into cool stillness.",
        ],
        "poetic_hi": (
            "न होती हुई माया रचती नाना खेल-रास,\n"
            "मूर्ख मन-मति संग लोग बहते जाएं निराश;\n"
            "आशिक़ लात जमा चढ़ गए ऊँचे शिखर पार—\n"
            "सामी सब कल्पना काट शीतल हुए एकसार।"
        ),
        "poetic_en": (
            "Spinning empty stunts, Maya dances wild across the hall,\n"
            "Sweeping foolish minds away inside her shifting thrall.\n"
            "Yet lovers kicked past show to scale awakening's height—\n"
            "Cutting every daydream loose into cool, quiet light."
        ),
        "explanation_hi": "माया का पूरा नृत्य 'अण हूँदी' (असत्) है; विवेकी आशिक़ उसे ठुकराकर शीतल शांति में टिक जाता है।",
        "explanation_en": "Seeing Maya's dance as unreality lets lovers step cleanly into cool poise.",
    },
    {
        "uid": "saami_ashiq_alif_066",
        "sloka_num": 150,
        "orig_sloka_num": 66,
        "sub_section": "Ashiq (Alif)",
        "book_page": 237,
        "pdf_page": 746,
        "variants_note": "Part 2 Ashiq (Alif) #66; Holi with wisdom-gulal",
        "lines_dev": [
            "छॾी जग जंजालु, आशिक चड़हिया अच ते,",
            "होरी खेलनि पीअ सां, लाई गिआन गुलालु,",
            "बुंदनि लिव नितु बियाईअ री, सामी सदु रसालु,",
            "कहिंखे चवनि न हालु, अज़गैबी इसरार जो।",
        ],
        "lines_roman": [
            "chaɗī jaga jaṁjālu, āśika caṛhiyā aca te,",
            "horī khelani pīa sāṁ, lāī giāna gulālu,",
            "buṁdani liva nitu biyāīa rī, sāmī sadu rasālu,",
            "kahiṁkhe cavani na hālu, azagaibī isarāra jo.",
        ],
        "hi": [
            "जगत का सारा जंजाल छोड़कर आशिक़ उच्च शिखर पर जा चढ़े,",
            "ज्ञान का गुलाल उड़ाते हुए वे अपने प्रियतम संग नित्य होली खेलते हैं।",
            "द्वैत से रहित वे नित्य रसमयी वाणी में उसकी लिव की वर्षा करते हैं,",
            "और उस अदृश्य रहस्य का हाल किसी के सामने प्रकट नहीं करते।",
        ],
        "en": [
            "Dropping the world's tangled fuss, lovers climbed the peak,",
            "Playing Holi with the Beloved, flinging wisdom's crimson powder.",
            "Singing sweet melody free of twoness in steady longing—",
            "They never spill out secrets drawn from the unseen realm.",
        ],
        "poetic_hi": (
            "जग-जंजाल छोड़ चढ़े आशिक़ ऊँचे धाम,\n"
            "ज्ञान-गुलाल उड़ा खेलें होली संग निज श्याम;\n"
            "द्वैत-रहित रस-तान बहे हरदम भीतर मौज—\n"
            "कहें न किसी से अदृश्य रहस्य की वह खोज।"
        ),
        "poetic_en": (
            "Dropping earth's stiff tangle, they climbed the highest stair,\n"
            "Playing Holi with the Friend, tossing wisdom's crimson air.\n"
            "Free of twoness, juicy songs pour gently through their gaze—\n"
            "Never spilling unseen secrets down the public maze."
        ),
        "explanation_hi": "'होरी खेलनि पीअ सां, लाई गिआन गुलालु'—संत-साहित्य की प्रिय होली यहाँ अद्वैत ज्ञान-उत्सव बन जाती है।",
        "explanation_en": "Playing Holi with wisdom's crimson powder turns non-dual realization into joyful festival.",
    },
    {
        "uid": "saami_ashiq_alif_067",
        "sloka_num": 151,
        "orig_sloka_num": 67,
        "sub_section": "Ashiq (Alif)",
        "book_page": 238,
        "pdf_page": 747,
        "variants_note": "fn.1 rāzo/razā (will), fn.2 khāmośī, fn.3 jhaṁḍo (banner), fn.4 mazā (joy); Part 2 Ashiq (Alif) #67",
        "lines_dev": [
            "छॾी लोक लजा, आशिक चड़हिया अच ते,",
            "मन्याऊं महबूब जी, सामी सभु रज़ा,",
            "तोड़ी खामोशीअ में, वेना धियान धजा,",
            "मिली कनि मज़ा, सुतह सद सरूप सां।",
        ],
        "lines_roman": [
            "chaɗī loka lajā, āśika caṛhiyā aca te,",
            "manyāūṁ mahabūba jī, sāmī sabhu rajā,",
            "toṛī khāmośīa meṁ, venā dhiyāna dhajā,",
            "milī kani majā, sutaha sada sarūpa sāṁ.",
        ],
        "hi": [
            "लोक-लाज छोड़कर आशिक़ सर्वोच्च शिखर पर चढ़ गए,",
            "सामी कहते हैं, उन्होंने प्रियतम की हर रज़ा को सहर्ष स्वीकार कर लिया।",
            "मौन की गहराई में ध्यान का ध्वज फहराकर वे शांत बैठ गए,",
            "और स्वतः ही सच्चे स्वरूप में मिलकर परमानंद भोगते हैं।",
        ],
        "en": [
            "Leaving public shame behind, lovers climbed the lofty crest,",
            "Accepting gladly, says Saami, every wish of the Beloved.",
            "Planting meditation's banner right inside unbroken silence—",
            "They savor effortless delight joined straight to the true Form.",
        ],
        "poetic_hi": (
            "लोक-लाज सब त्याग चढ़े आशिक़ शिखर महान,\n"
            "प्रीतम की हर रज़ा मानी सामी सहित सम्मान;\n"
            "मौन-साधना बीच गाड़ा ध्यान-विजय का ध्वज—\n"
            "सहज सत्य स्वरूप संग भोगे आनंद सहज।"
        ),
        "poetic_en": (
            "Shrugging off public shame, they climbed above the noisy lane,\n"
            "Welcoming whatever the Beloved might ordain.\n"
            "Raising contemplation's banner high in quiet hush—\n"
            "They feast on effortless delight in union's morning flush."
        ),
        "explanation_hi": "'धियान धजा' और 'मज़ा'—लोक-लाज और अपनी मर्ज़ी त्यागते ही मौन में आनंद का ध्वज लहरा उठता है।",
        "explanation_en": "Dropping shame and self-will plants meditation's bright banner inside joyful hush.",
    },
    {
        "uid": "saami_ashiq_alif_068",
        "sloka_num": 152,
        "orig_sloka_num": 68,
        "sub_section": "Ashiq (Alif)",
        "book_page": 238,
        "pdf_page": 747,
        "variants_note": "Part 2 Ashiq (Alif) #68; 3-line sloka",
        "lines_dev": [
            "छॾी लोक लजा, आशिक चड़हिया अच ते,",
            "सामी सदा रहनि, राज़ी मंझि रज़ा,",
            "मिली कनि मज़ा, सुतह सुपीरिनि सां।",
        ],
        "lines_roman": [
            "chaɗī loka lajā, āśika caṛhiyā aca te,",
            "sāmī sadā rahani, rājī maṁjhi rajā,",
            "milī kani majā, sutaha supīrini sāṁ.",
        ],
        "hi": [
            "लोक-लाज छोड़कर आशिक़ उच्च शिखर पर चढ़ गए,",
            "सामी कहते हैं, वे सदैव प्रियतम की इच्छा (रज़ा) में प्रसन्न रहते हैं,",
            "और स्वतः ही सुंदर प्रियतम में मिलकर आनंद का उपभोग करते हैं।",
        ],
        "en": [
            "Setting public shame aside, lovers climbed the lofty crest,",
            "Staying forever pleased, says Saami, inside divine will.",
            "Savoring effortless joy united straight with the Beloved.",
        ],
        "poetic_hi": (
            "लोक-लाज छोड़ आशिक़ चढ़े अचल-निवास,\n"
            "सामी हरदम राज़ी रहें प्रभु-इच्छा विश्वास;\n"
            "सहज ही मिलकर सुपिरी संग पाएं मज़ा अपार—\n"
            "शिकवा कुछ न शेष रहे उस निर्मल दरबार।"
        ),
        "poetic_en": (
            "Past public shame, real lovers claim the crest serene and still,\n"
            "Staying forever glad, says Saami, inside God's own will.\n"
            "Tasting unforced delight beside the Friend forever near—\n"
            "No muttered gripe survives inside that crystal atmosphere."
        ),
        "explanation_hi": "'राज़ी मंझि रज़ा'—प्रभु की रज़ा में राज़ी रहना ही सबसे सरल और ऊँची आध्यात्मिक शांति है।",
        "explanation_en": "Finding gladness inside divine will is the simplest secret of lasting joy.",
    },
    {
        "uid": "saami_ashiq_alif_069",
        "sloka_num": 153,
        "orig_sloka_num": 69,
        "sub_section": "Ashiq (Alif)",
        "book_page": 238,
        "pdf_page": 747,
        "variants_note": "fn.5 sazā (penalty), fn.6 mazā (taste/thrill), fn.7 raciyā (absorbed); Part 2 Ashiq (Alif) #69",
        "lines_dev": [
            "रखी लोक लजा, कूड़ा जीअ जहान जा,",
            "अस्थिरु जाणी पाण खे, सहनि नितु सज़ा,",
            "के आशिक जाणी अकु सभु, संसारी मज़ा,",
            "रहनि सदा रज़ा, आतम सुख अपार में।",
        ],
        "lines_roman": [
            "rakhī loka lajā, kūṛā jīa jahāna jā,",
            "asthiru jāṇī pāṇa khe, sahani nitu sajā,",
            "ke āśika jāṇī aku sabhu, saṁsārī majā,",
            "rahani sadā rajā, ātama sukha apāra meṁ.",
        ],
        "hi": [
            "झूठे संसारी लोग लोक-लाज और मान को पकड़े रखते हैं,",
            "स्वयं को अस्थिर देह मानकर वे नित्य दुःख और सज़ा भोगते रहते हैं।",
            "पर कुछ आशिक़ संसार के सारे मज़ों को आक के कड़वे रस-सा जानकर,",
            "सदा प्रसन्नचित्त रहते हैं और अपार आत्म-सुख में रचे रहते हैं।",
        ],
        "en": [
            "Hollow worldly minds cling fiercely to public reputation,",
            "Taking themselves for fragile clay, they bear daily punishment.",
            "Yet lovers know all earthly thrills as bitter milkweed sap—",
            "Staying glad forever inside boundless joy of the Self.",
        ],
        "poetic_hi": (
            "झूठे लोग पकड़े रहें लोक-लाज का भार,\n"
            "देह को अस्थिर मान सहें दुख-सज़ा बारंबार;\n"
            "आशिक़ जग के सब मज़े जानें आक-कड़वाह—\n"
            "अपार आत्म-सुख में रचे रहें सामी बेपरवाह।"
        ),
        "poetic_en": (
            "Hollow minds keep hugging tight to reputation's load,\n"
            "Mistaking flesh for self, they pay stiff tolls along the road.\n"
            "Yet lovers read each worldly thrill as bitter milkweed sap—\n"
            "Resting glad forever in the Self's unbounded lap."
        ),
        "explanation_hi": "लोक-लाज का बंधन सज़ा है; सांसारिक मज़ों की निस्सारता देखते ही अपार आत्म-सुख खुल जाता है।",
        "explanation_en": "Dropping reputation's prison trades daily punishment for boundless joy of the Self.",
    },
    {
        "uid": "saami_ashiq_alif_070",
        "sloka_num": 154,
        "orig_sloka_num": 70,
        "sub_section": "Ashiq (Alif)",
        "book_page": 239,
        "pdf_page": 748,
        "variants_note": "Part 2 Ashiq (Alif) #70; crossing without a boat",
        "lines_dev": [
            "परची पराहूं पंधु, आशिक सिक सचीअ सां,",
            "लंघिया पार समुँद कों, बिना बेड़ीअ बंद,",
            "वञी सोकम देस में, सामी हणिया संद,",
            "केरे कलपित कंधु, सन्मुख थिया सरूप जे।",
        ],
        "lines_roman": [
            "paracī parāhūṁ paṁdhu, āśika sika sacīa sāṁ,",
            "laṁghiyā pāra samuṁda koṁ, binā beṛīa baṁda,",
            "vañī sokama desa meṁ, sāmī haṇiyā saṁda,",
            "kere kalapita kaṁdhu, sanmukha thiyā sarūpa je.",
        ],
        "hi": [
            "सच्ची चाहत से परखकर आशिक़ों ने उस दूर के मार्ग को अपना लिया,",
            "बिना किसी नाव या बंधन के वे गहरा समुद्र पार कर गए।",
            "सामी कहते हैं, सुख के देश में जाकर उन्होंने अपना डेरा जमा लिया,",
            "और कल्पना की दीवार गिराकर अपने परम स्वरूप के सन्मुख हो गए।",
        ],
        "en": [
            "Testing the distant trail with honest longing, lovers walked ahead,",
            "Crossing cleanly over the sea without a single boat or rope.",
            "Reaching the land of quiet ease, says Saami, they pitched camp—",
            "Toppling imagination's wall to face the Form directly.",
        ],
        "poetic_hi": (
            "सच्ची लगन से परख आशिक़ चले दूर का पंथ,\n"
            "बिना नाव-बंधन उतर गए सागर पार निशंक;\n"
            "सुख के देश में सामी जा जमाया अपना ध्यान—\n"
            "कल्पना-भीत गिराकर सन्मुख स्वरूप महान।"
        ),
        "poetic_en": (
            "Proving the distant trail through trust, they strode straight ahead,\n"
            "Crossing the entire ocean with no ferry, oar, or thread.\n"
            "Inside the country of true ease they anchored calm and free—\n"
            "Knocking daydream's wall away so Form stands plain to see."
        ),
        "explanation_hi": "'बिना बेड़ीअ बंद'—सच्ची लगन को बाहरी नौका नहीं चाहिए; कल्पना की दीवार गिरते ही पार उतरना हो जाता है।",
        "explanation_en": "Sincere longing needs no wooden boat; dropping imagination's wall crosses the sea.",
    },
    {
        "uid": "saami_ashiq_alif_071",
        "sloka_num": 155,
        "orig_sloka_num": 71,
        "sub_section": "Ashiq (Alif)",
        "book_page": 239,
        "pdf_page": 748,
        "variants_note": "Part 2 Ashiq (Alif) #71; touchstone of perfection",
        "lines_dev": [
            "सामी सहारी, जंहिं कसौटी कामिल जी,",
            "बेठी पांहिंजे घर में, तंहिंखे सुधि सारी,",
            "लंघी चड़हियो लख ते, भव सागरु तारी,",
            "समता संचारी, मुक रखी मौजां करे।",
        ],
        "lines_roman": [
            "sāmī sahārī, jaṁhiṁ kasauṭī kāmila jī,",
            "beṭhī pāṁhiṁje ghara meṁ, taṁhiṁkhe sudhi sārī,",
            "laṁghī caṛhiyo lakha te, bhava sāgaru tārī,",
            "samatā saṁcārī, muka rakhī maujāṁ kare.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने पूर्ण गुरु की कसौटी को धैर्य से सह लिया,",
            "उसे अपने ही घर में बैठे-बैठे सारा आत्म-बोध प्राप्त हो गया।",
            "भव-सागर तैरकर वह उस अलक्ष्य शिखर पर चढ़ गया,",
            "और समता धारण कर मुक्त-भाव से आनंद में विचरता है।",
        ],
        "en": [
            "Whoever patiently endured the perfect Guru's touchstone, says Saami,",
            "Gained full awakening sitting quietly right at home.",
            "Swimming the ocean of rebirth, he climbed onto the Unseen—",
            "Carrying steady balance, free inside continuous joy.",
        ],
        "poetic_hi": (
            "पूर्ण गुरु की कसौटी को जिसने सामी लिया सह,\n"
            "बैठे-बैठे निज घर में पा गया सारी सुध-कह;\n"
            "भव-सागर तैरकर चढ़ा अलक्ष्य शिखर अनूप—\n"
            "समता रखकर मुक्त हो भोगे आनंद-रूप।"
        ),
        "poetic_en": (
            "Who stands the test when a true Guru lays the touchstone down,\n"
            "Wins full clarity right at home inside a humble town.\n"
            "Swimming rebirth's heavy sea straight up to the Unseen—\n"
            "Anchored in even balance, moving joyfully and clean."
        ),
        "explanation_hi": "गुरु की कसौटी पर खरा उतरने के बाद तीर्थयात्रा की नहीं, घर बैठे ही समता-मुक्ति की अनुभूति होती है।",
        "explanation_en": "Passing the Guru's touchstone brings liberation's poise right inside one's own home.",
    },
    {
        "uid": "saami_ashiq_alif_072",
        "sloka_num": 156,
        "orig_sloka_num": 72,
        "sub_section": "Ashiq (Alif)",
        "book_page": 239,
        "pdf_page": 748,
        "variants_note": "Part 2 Ashiq (Alif) #72; echo of Ishq Alif #40",
        "lines_dev": [
            "सामी चड़हियो अमलु, अची इश्क अबेद जो,",
            "मिटियो तंहिंजे मन मूं, संसो खयालु खललु,",
            "सुतह सिध सरूप कों, पासे थी न पलु,",
            "अठई पहर अचलु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "sāmī caṛhiyo amalu, acī iśka abeda jo,",
            "miṭiyo taṁhiṁje mana mūṁ, saṁso khayālu khalalu,",
            "sutaha sidha sarūpa koṁ, pāse thī na palu,",
            "aṭhaī pahara acalu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिस पर अद्वैत इश्क़ की सच्ची मस्ती चढ़ गई,",
            "उसके मन से संशय, व्यर्थ विचार और सारी बेचैनी मिट गई।",
            "सीधे प्राप्त निज स्वरूप से वह एक पल को भी दूर नहीं हटता,",
            "और आठों पहर अडिग रहकर अपने सहज हाल में स्थित रहता है।",
        ],
        "en": [
            "Over whom non-dual love's intoxication climbed, says Saami,",
            "Cleared doubt, stray thought, and disturbance cleanly from the mind.",
            "Shifting not a blink away from the direct true Form—",
            "All eight watches rock-steady, he rests inside his state.",
        ],
        "poetic_hi": (
            "चढ़ गया जिस पर अद्वैत इश्क़ का साँचा अमल,\n"
            "मिट गया मन से संशय-ख्याल और सारा खलल;\n"
            "सीधे निज स्वरूप से पलक न हटे कभी दूर—\n"
            "आठों पहर अचल रहे निज हाल में भरपूर।"
        ),
        "poetic_en": (
            "Once non-dual love's quiet nectar climbs throughout the breast,\n"
            "Doubt and noise evaporate, leaving unbroken rest.\n"
            "Never moving one short blink away from his true Form—\n"
            "All eight watches steady like a mountain past the storm."
        ),
        "explanation_hi": "अद्वैत प्रेम की मस्ती से मन का हर खलल शांत होकर आठों पहर की अचल स्थिति बन जाता है।",
        "explanation_en": "Non-dual love's calm nectar settles all mental static into eight-watch poise.",
    },
]
