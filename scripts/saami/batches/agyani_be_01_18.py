#!/usr/bin/env python3
"""Batch 5.4d: Agyani (Be) #1-18 (san_0570.pdf pp.139-144, book pp.124-129).

Chapter sloka_num: 56..73 (orig_sloka_num: 1..18 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "अज्ञान की नींद, बगुला-हंस विवेक और निरबाण का नगाड़ा (भाग 1, अलिफ़ 1–55 व बे 1–18)",
    "theme_en": "Sleep of Ignorance, Crane-and-Swan Discernment and Nirvana's Drum (Alif #1–55 & Be #1–18)",
    "source_ref": "san_0570 Part 1, book pp. 105–129 (PDF pp. 120–144), Agyani (Alif #1–55, Be #1–18)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_001",
        "sloka_num": 56,
        "orig_sloka_num": 1,
        "sub_section": "Agyani (Be)",
        "book_page": 124,
        "pdf_page": 139,
        "variants_note": "opens Agyani (Be); fn.1 सचारी = सचाई (truthfulness)",
        "lines_dev": [
            "लखिनि लेखाड़ी, लेखे मंझि लुड़ही विया,",
            "लंघी चढ़ियो लख ते, को आतम अधिकारी,",
            "जंहिंखे ॾिनो सतिगुरूअ, भरोसो भारी,",
            "सामी सचारी, सुख रखी मोजां करे।",
        ],
        "lines_roman": [
            "lakhini lekhāṛī, lekhe maṁjhi luṛahī viyā,",
            "laṁghī caṛhiyo lakha te, ko ātama adhikārī,",
            "jaṁhiṁkhe ɗino satigurūa, bharoso bhārī,",
            "sāmī sacārī, sukha rakhī mojāṁ kare.",
        ],
        "hi": [
            "लाखों हिसाब-किताब वाले अपने ही लेखे-जोखे में बह गए,",
            "कोई आत्म-अधिकारी ही उसे लाँघकर परम लक्ष्य पर चढ़ सका—",
            "जिसे सतगुरु ने गहरा भरोसा और दृढ़ आश्रय प्रदान किया,",
            "सामी कहते हैं, वह सत्यनिष्ठ सुखपूर्वक सहज आनंद की मौज मनाता है।",
        ],
        "en": [
            "Lakhs of ledger-keepers were swept away inside their own counts,",
            "Only one fit heir of the Self climbed past it to the goal—",
            "The one handed deep trust and shelter by the true Guru;",
            "Living in truthfulness, says Saami, he revels in quiet ease.",
        ],
        "poetic_hi": (
            "लाखों हिसाब-वाले अपने लेखे में बह गए,\n"
            "कोई आतम-अधिकारी ही लाँघ शिखर चढ़ गए;\n"
            "जिसे सतगुरु ने भारी भरोसा दे दिया—\n"
            "सामी! वह सच्चा सुख से मौज में रह गए!"
        ),
        "poetic_en": (
            "Lakhs of counters washed away inside their ink-stained rows,\n"
            "While one true heir of Being climbed cleanly past the blows.\n"
            "Blessed with deep unshakable trust at the true Guru's side—\n"
            "Living true, says Saami, joy moves softly as the tide."
        ),
        "explanation_hi": "'अज्ञानी (बे)' का आरंभ ही हिसाब बनाम भरोसे से होता है—लेखा-जोखा डुबोता है, सतगुरु का भरोसा सीधे लक्ष्य पर पहुँचाता है।",
        "explanation_en": "Opening Agyani (Be): endless counting sweeps seekers under; solid trust from the Guru lifts them straight to the peak.",
    },
    {
        "uid": "saami_agyani_be_002",
        "sloka_num": 57,
        "orig_sloka_num": 2,
        "sub_section": "Agyani (Be)",
        "book_page": 124,
        "pdf_page": 139,
        "variants_note": "fn.2 विस = सिरश्टी (creation/universe); waking inside the pure Flame",
        "lines_dev": [
            "लखिनि लेखाड़ी, लेखे मंझि लुड़ही विया,",
            "गोता खाअनि ग़ैब जा, भरमु करी भारी,",
            "चढ़ियो चेतन चित ते, को विरलो विचारी,",
            "सामी विस सारी, जाॻी ॾिठी जंहिं जोति में।",
        ],
        "lines_roman": [
            "lakhini lekhāṛī, lekhe maṁjhi luṛahī viyā,",
            "gotā khāani ġaiba jā, bharamu karī bhārī,",
            "caṛhiyo cetana cita te, ko viralo vicārī,",
            "sāmī visa sārī, jāɠī ɗiṭhī jaṁhiṁ joti meṁ.",
        ],
        "hi": [
            "लाखों हिसाब-किताब करने वाले अपने ही लेखे में डूब-बह गए,",
            "भारी भ्रम पालकर वे अनदेखे गर्त में गोते खाते रहते हैं,",
            "कोई विरला विचारवान ही जागृत चेतना की ऊँचाई पर चढ़ सका—",
            "जिसने जागकर, सामी कहते हैं, सारी सृष्टि को एक ही ज्योति में देख लिया।",
        ],
        "en": [
            "Lakhs of bookkeepers drifted off inside their own tallies,",
            "Swallowing plunges inside doubt's dark unseen hollow;",
            "Only one rare thinker climbed onto waking consciousness—",
            "Seeing all creation, says Saami, shining inside one single Flame.",
        ],
        "poetic_hi": (
            "लाखों लेखे वाले अपने हिसाब में बह गए,\n"
            "भारी भरम धर गहरे गर्त गोते खा गए;\n"
            "कोई विरला विचारी चेतन शिखर चढ़ गया—\n"
            "सामी! सारी सृष्टि एक जोत में देख लिया!"
        ),
        "poetic_en": (
            "Lakhs of scribes swept helplessly beneath their ledger flood,\n"
            "Plunging blindly through thick doubt amid unseen mud.\n"
            "One rare thinker scaled the height of clear awareness bright—\n"
            "Waking to behold the cosmos glowing in one Light."
        ),
        "explanation_hi": "'विस सारी, जाॻी ॾिठी जंहिं जोति में'—सारी सृष्टि किसी बाहरी आकाश में नहीं, बल्कि एक ही जाग्रत आत्म-ज्योति के भीतर दिखाई देती है।",
        "explanation_en": "Awakening does not leave the universe behind—it sees the whole universe resting inside one living Flame.",
    },
    {
        "uid": "saami_agyani_be_003",
        "sloka_num": 58,
        "orig_sloka_num": 3,
        "sub_section": "Agyani (Be)",
        "book_page": 124,
        "pdf_page": 139,
        "variants_note": "vivid oil-press bullock simile ('पसूं घुमिनि घाणीअ में')",
        "lines_dev": [
            "लखिनि लेखाड़ी, लेखे मंझि लुड़ही विया,",
            "जीअं पसूं घुमिनि घाणीअ में, पाती पांचारी,",
            "सामी माणी सारु सुखु, को विरलो विचारी,",
            "भव सागरु पारी, लंघी चढ़ियो लख ते।",
        ],
        "lines_roman": [
            "lakhini lekhāṛī, lekhe maṁjhi luṛahī viyā,",
            "jīaṁ pasūṁ ghumini ghāṇīa meṁ, pātī pāṁcārī,",
            "sāmī māṇī sāru sukhu, ko viralo vicārī,",
            "bhava sāgaru pārī, laṁghī caṛhiyo lakha te.",
        ],
        "hi": [
            "लाखों हिसाब-किताब वाले अपने ही लेखे में बह गए,",
            "जैसे कोल्हू में जुते बैल आँखों पर पट्टी और गले में जुआ बांधे घूमते हैं,",
            "सामी कहते हैं, कोई विरला विचारवान ही सार-सुख भोगता है—",
            "और भवसागर के पार निकलकर परम लक्ष्य पर जा चढ़ता है।",
        ],
        "en": [
            "Lakhs of ledger-keepers washed away inside their own counts,",
            "Circling like blindfolded oxen harnessed to an oil-press yoke;",
            "Only one rare thinker savors essential bliss, says Saami—",
            "Crossing the world-ocean to ascend straight to the goal.",
        ],
        "poetic_hi": (
            "लाखों लेखे वाले अपने हिसाब में बह गए,\n"
            "कोल्हू के बैल से पट्टी-जुए में घूमते रहे;\n"
            "कोई विरला विचारी सामी सार सुख पाए—\n"
            "भवसागर पार कर सीधा लक्ष्य चढ़ जाए!"
        ),
        "poetic_en": (
            "Lakhs of counters floated off inside their tally book,\n"
            "Trudging oil-press circles blind beneath the wooden crook.\n"
            "One clear thinker tastes real peace, says Saami, calm and free—\n"
            "Stepping off the ring to scale the goal across the sea."
        ),
        "explanation_hi": "'घुमिनि घाणीअ में'—हमारी भागदौड़ अक्सर आगे बढ़ना नहीं, बल्कि कोल्हू के बैल की तरह एक ही गोल घेरे में चक्कर काटना है।",
        "explanation_en": "Busyness feels like progress until you realize it is just an oil-press circle with a wooden yoke.",
    },
    {
        "uid": "saami_agyani_be_004",
        "sloka_num": 59,
        "orig_sloka_num": 4,
        "sub_section": "Agyani (Be)",
        "book_page": 125,
        "pdf_page": 140,
        "variants_note": "vivid contrast: gossiping without a speck of clarity vs Gurmukh savoring liberation in poise",
        "lines_dev": [
            "वाई वधाई, कूड़ा भुली कनि कीतरा,",
            "रखिनि न रतीअ जेतरी, समुझ सफ़ाई,",
            "विरले कंहिं गुरमुख खे, सामी सांति आई,",
            "सम ते सदाईं, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "vāī vadhāī, kūṛā bhulī kani kītarā,",
            "rakhini na ratīa jetarī, samujha saphāī,",
            "virale kaṁhiṁ guramukha khe, sāmī sāṁti āī,",
            "sama te sadāīṁ, māṇe mauja mukati jī.",
        ],
        "hi": [
            "भ्रम में पड़े कितने ही झूठे लोग कोरी बकवास बढ़ाते रहते हैं,",
            "वे मन में रत्ती भर भी समझ और निर्मलता नहीं रखते,",
            "सामी कहते हैं, किसी विरले गुरमुख के जीवन में ही सच्ची शांति उतरती है—",
            "और वह सदा समता में टिककर मुक्ति की आनंद-मौज भोगता है।",
        ],
        "en": [
            "Astray, how many hollow speakers stretch out empty talk,",
            "Holding not one grain of clear understanding indoors;",
            "Peace arrives only in some rare Gurmukh, says Saami—",
            "Resting ever in evenness, enjoying the wave of release.",
        ],
        "poetic_hi": (
            "झूठे भटककर कितनी ही बातें बढ़ाते रहें,\n"
            "रत्ती भर भी समझ-सफ़ाई मन में न रखें;\n"
            "किसी विरले गुरमुख को सामी शांति मिल गई—\n"
            "सदा समता में टिक मुक्ति-मौज भोगते रहें!"
        ),
        "poetic_en": (
            "Hollow talkers stretch thin rumors farther down the lane,\n"
            "Lacking even half a speck of clarity to gain.\n"
            "Peace alights inside one rare Gurmukh, cool and bright—\n"
            "Resting ever even where release shines plain in sight."
        ),
        "explanation_hi": "'सम ते सदाईं'—शांति बातों के विस्तार से नहीं, केवल एक रत्ती सच्ची समझ-सफ़ाई और समता से आती है।",
        "explanation_en": "Chatter multiplies noise; one speck of clean discernment opens the steady joy of release.",
    },
    {
        "uid": "saami_agyani_be_005",
        "sloka_num": 60,
        "orig_sloka_num": 5,
        "sub_section": "Agyani (Be)",
        "book_page": 125,
        "pdf_page": 140,
        "variants_note": "sinking downward under heavy worry vs faithful saint witnessing the Complete Beloved",
        "lines_dev": [
            "संसे सभु संसारु, लोड़ही लहवारो कियो,",
            "लही सघनि न लख री, पुरिचिंता जो भारु,",
            "साख ॾिनी सामी चए, साधूजन सचारु,",
            "करे जंहिं क़रारु, पूरनु ॾिठो पीअ खे।",
        ],
        "lines_roman": [
            "saṁse sabhu saṁsāru, loṛahī lahavāro kiyo,",
            "lahī saghani na lakha rī, puriciṁtā jo bhāru,",
            "sākha ɗinī sāmī cae, sādhūjana sacāru,",
            "kare jaṁhiṁ qarāru, pūranu ɗiṭho pīa khe.",
        ],
        "hi": [
            "संदेह ने सारे संसार को बहाकर नीचे की ढलान पर पटक दिया है,",
            "सच्चे लक्ष्य के बिना कोई भारी चिंता का बोझ उतार नहीं सकता,",
            "सामी कहते हैं, सत्यनिष्ठ साधुजन ने यह पक्की गवाही दी है—",
            "जिसने भीतर शांत-स्थिरता पा ली, उसी ने पूर्ण प्रियतम के दर्शन किए।",
        ],
        "en": [
            "Doubt swept this whole world rushing sharply downhill,",
            "Without the true mark, no one lifts heavy worry's weight;",
            "Truthful saints bear solid witness, says Saami—",
            "Whoever wins stillness within beholds the Complete Beloved.",
        ],
        "poetic_hi": (
            "संदेह ने सारे जग को नीचे गिरा दिया,\n"
            "बिन लक्ष्य चिंता का बोझ कोई न उठा सका;\n"
            "सच्चे साधुजन ने सामी यह साखी दी—\n"
            "जिसने क़रार पाया, पूर्ण पिया देख लिया!"
        ),
        "poetic_en": (
            "Doubt washed the whole wide world spinning down the hill,\n"
            "No strength lifts heavy worry lacking a true aim to fill.\n"
            "Honest saints give faithful witness, steady and clear—\n"
            "Whoever finds quiet repose beholds the Complete Beloved near."
        ),
        "explanation_hi": "'करे जंहिं क़रारु'—संदेह से भरा मन कभी हल्का नहीं होता; भीतर स्थिरता ('क़रारु') आते ही पूर्ण प्रियतम दिख जाता है।",
        "explanation_en": "Doubt drags downward; inner composure ('qarāru') drops the load and reveals the whole Beloved.",
    },
    {
        "uid": "saami_agyani_be_006",
        "sloka_num": 61,
        "orig_sloka_num": 6,
        "sub_section": "Agyani (Be)",
        "book_page": 125,
        "pdf_page": 140,
        "variants_note": "fn.1 संगी = डरजी (fearless); doubt-snake biting the whole country",
        "lines_dev": [
            "संसे सरप ॾंगी, सारो ॾेहु ॾुखी कियो,",
            "सामी वियो को सूरमो, परख पार लंघी,",
            "जंहिंखे चडियो सतिगुरूअ, आतम रंगि रंगी,",
            "कंहिंको कीन संगी, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "saṁse sarapa ɗaṁgī, sāro ɗehu ɗukhī kiyo,",
            "sāmī viyo ko sūramo, parakha pāra laṁghī,",
            "jaṁhiṁkhe caḍiyo satigurūa, ātama raṁgi raṁgī,",
            "kaṁhiṁko kīna saṁgī, māṇe mauja mukati jī.",
        ],
        "hi": [
            "संदेह रूपी साँप ने डँसकर सारे देश-संसार को दुखी कर डाला है,",
            "सामी कहते हैं, कोई शूरवीर ही परख-विवेक से इसके पार उतर गया—",
            "जिसे सतगुरु ने आत्म-रंग में रँगकर अपने ऊपर उठा लिया,",
            "अब वह किसी से नहीं डरता और मुक्ति की मौज भोगता है।",
        ],
        "en": [
            "The viper of doubt bit deep and pained the entire land,",
            "Only some brave hero tested truth and crossed out, says Saami—",
            "Lifted and steeped by the true Guru in the Self's own hue;",
            "Fearing nobody at all, he revels in the wave of freedom.",
        ],
        "poetic_hi": (
            "संदेह के साँप ने डँस सारा देश दुखी किया,\n"
            "कोई सूरमा सामी परखकर पार निकल गया;\n"
            "सतगुरु ने आतम-रंग में जिसे रँग दिया—\n"
            "किसी से न डरते वह मुक्ति-मौज लूटा!"
        ),
        "poetic_en": (
            "The viper of doubt struck deep and filled the land with pain,\n"
            "One hero tested truth cleanly and crossed past every chain.\n"
            "Dyed by the true Guru's hand in Being's timeless glow—\n"
            "Afraid of nothing under heaven, riding freedom's flow."
        ),
        "explanation_hi": "'संसे सरप'—सबसे विषैला साँप जंगल में नहीं, हमारे संदेह में बसता है; आत्म-रंग चढ़ते ही हर भय उतर जाता है।",
        "explanation_en": "Doubt carries venom far stronger than any forest snake; the Guru's hue removes fear completely.",
    },
    {
        "uid": "saami_agyani_be_007",
        "sloka_num": 62,
        "orig_sloka_num": 7,
        "sub_section": "Agyani (Be)",
        "book_page": 126,
        "pdf_page": 141,
        "variants_note": "fn.1 संगी = डरजी; 'लोकां लीक लंघी' = stepping beyond worldly custom/line",
        "lines_dev": [
            "संसे सरप ॾंगी, मोघो कियो माणुनि खे,",
            "अठई पहर अंदर में, सहको पियो संगी,",
            "को आशिक़ चढ़ियो अच ते, लोकां लीक लंघी,",
            "जंहिंखे रंगि रंगी, सामी चडियो सतिगुरूअ।",
        ],
        "lines_roman": [
            "saṁse sarapa ɗaṁgī, mogho kiyo māṇuni khe,",
            "aṭhaī pahara aṁdara meṁ, sahako piyo saṁgī,",
            "ko āśiqa caṛhiyo aca te, lokāṁ līka laṁghī,",
            "jaṁhiṁkhe raṁgi raṁgī, sāmī caḍiyo satigurūa.",
        ],
        "hi": [
            "संदेह रूपी साँप ने डँसकर लोगों को बेसुध और अचेत कर दिया,",
            "आठों पहर वे अपने ही भीतर डर-सहमकर जीते रहते हैं,",
            "कोई सच्चा आशिक़ ही लोक-लकीर को लाँघकर शिखर पर चढ़ गया—",
            "जिसे, सामी कहते हैं, सतगुरु ने अपने प्रेम-रंग में रँगकर उठा लिया।",
        ],
        "en": [
            "The snake of doubt bit men numb and dizzy,",
            "Keeping every heart cowering in fear all eight watches;",
            "Only some true lover stepped past custom's line to climb high—",
            "Dyed and lifted up, says Saami, by the true Guru's grace.",
        ],
        "poetic_hi": (
            "संदेह के साँप ने सबको बेसुध कर डाला,\n"
            "आठों पहर अंदर हर कोई डर से हारा;\n"
            "लोक-लीक लाँघ कोई आशिक़ शिखर चढ़ गया—\n"
            "सामी! सतगुरु ने अपने रंग में उसे रँग डाला!"
        ),
        "poetic_en": (
            "Doubt's sharp fang knocked crowds senseless all along the street,\n"
            "Cowering indoors all eight watches trembling in retreat.\n"
            "One bold lover crossed convention straight onto the peak—\n"
            "Dyed in the true Guru's color past all timid speak."
        ),
        "explanation_hi": "'लोकां लीक लंघी'—जहाँ भीड़ डर के मारे पुरानी लकीर पीटती है, वहाँ आशिक़ उसे लाँघकर सतगुरु के रंग में रंग जाता है।",
        "explanation_en": "Fear guards convention's line; love steps cleanly past it toward the peak.",
    },
    {
        "uid": "saami_agyani_be_008",
        "sloka_num": 63,
        "orig_sloka_num": 8,
        "sub_section": "Agyani (Be)",
        "book_page": 126,
        "pdf_page": 141,
        "variants_note": "vivid imagery of climbing against the current ('चढ़ियो सीर') to reach the undivided goal",
        "lines_dev": [
            "क़ुरली क़ुरी फ़क़ीर, किया सभु जीअ जहान जा,",
            "पवनि भव सागर में, धरी सघनि न धीर,",
            "को सुजाॻो सूरमो, सामी चढ़ियो सीर,",
            "जंहिंखे पूरी पीर, लख लखाई अनीती।",
        ],
        "lines_roman": [
            "quralī qurī faqīra, kiyā sabhu jīa jahāna jā,",
            "pavani bhava sāgara meṁ, dharī saghani na dhīra,",
            "ko sujāɠo sūramo, sāmī caṛhiyo sīra,",
            "jaṁhiṁkhe pūrī pīra, lakha lakhāī anītī.",
        ],
        "hi": [
            "जगत के सारे जीव विपदाग्रस्त और कंगाल फ़कीर जैसे भटकते रहते हैं,",
            "भवसागर में गिरकर वे ज़रा भी धीरज नहीं रख पाते,",
            "सामी कहते हैं, कोई जागृत शूरवीर ही तेज़ धारा के विरुद्ध चढ़ सका—",
            "जिसे पूर्ण पीर-गुरु ने उस अद्वैत परम लक्ष्य का साक्षात् दर्शन करा दिया।",
        ],
        "en": [
            "Souls of the world wander stranded like beggars in distress,",
            "Tumbling into the world-sea unable to hold steady;",
            "Only some waking hero swims up against the current, says Saami—",
            "Shown the undivided goal by a complete spiritual guide.",
        ],
        "poetic_hi": (
            "जग के सब जीव विपदा के फ़कीर बन घूमते,\n"
            "भवसागर में गिरकर ज़रा धीरज न धरते;\n"
            "कोई जागा सूरमा ही धारा के ऊपर चढ़ गया—\n"
            "पूरे पीर ने सामी अद्वैत लक्ष्य दिखा दिया!"
        ),
        "poetic_en": (
            "All beings roam the lanes like beggars worn and bare,\n"
            "Plunging in the tossing sea without steady patience there.\n"
            "One waking hero surged upstream against the rushing flood—\n"
            "Shown the Undivided mark where a complete Master stood."
        ),
        "explanation_hi": "'चढ़ियो सीर'—भीड़ के साथ नीचे बहना आसान है; पूर्ण पीर की कृपा से कोई विरला ही धारा के उलट परम लक्ष्य की ओर चढ़ता है।",
        "explanation_en": "Any driftwood floats downstream; one awakened hero climbs against the tide guided by a true Master.",
    },
    {
        "uid": "saami_agyani_be_009",
        "sloka_num": 64,
        "orig_sloka_num": 9,
        "sub_section": "Agyani (Be)",
        "book_page": 126,
        "pdf_page": 141,
        "variants_note": "fn.2 मॻ = बेवकूफ़ अहंकारी; fn.3 सरबॻ = सभ जाणंदड़ (all-knowing)",
        "lines_dev": [
            "जॻ में वसनि ठॻ, यारी बंध भर्म जा,",
            "मोही मारे मति कसी, सभु खे कनि ॾुख मॻ,",
            "के सुजाॻा सूरमा, रहनि अजेन अलॻ,",
            "सामी थी सरबॻ, माणिनि मौज मुकति जी।",
        ],
        "lines_roman": [
            "jaɠa meṁ vasani ṭhaɠa, yārī baṁdha bharma jā,",
            "mohī māre mati kasī, sabha khe kani ɗukha maɠa,",
            "ke sujāɠā sūramā, rahani ajena alaɠa,",
            "sāmī thī sarabaɠa, māṇini mauja mukati jī.",
        ],
        "hi": [
            "जगत में ठग लोग भ्रम की दोस्ती बाँधे बसे हुए हैं,",
            "सबको मोहित कर उनकी मति हरकर वे अहंकारी मूर्ख सबको दुख देते हैं,",
            "जबकि कुछ जागृत शूरवीर इन सबसे अलग और अलिप्त रहते हैं—",
            "और, सामी कहते हैं, सर्वज्ञ बनकर मुक्ति की सहज मौज भोगते हैं।",
        ],
        "en": [
            "Swindlers dwell in the world sealing friendships with illusion,",
            "Bewitching minds, those proud fools deal sorrow to everyone;",
            "Meanwhile waking heroes keep themselves completely untouched—",
            "Living all-knowing, says Saami, savoring the joy of release.",
        ],
        "poetic_hi": (
            "जग में ठग बसते भ्रम की दोस्ती निभाए,\n"
            "मती हर अहंकारी सबको दुख पहुँचाए;\n"
            "जागे सूरमा इन सबसे सदा अलग रहते—\n"
            "सामी! सर्वज्ञ हो मुक्ति-मौज मनाते!"
        ),
        "poetic_en": (
            "Con-men camp across the earth befriending shiny doubt,\n"
            "Stealing wits and spreading sorrow all around about.\n"
            "Yet waking heroes stand untouched beyond the noisy ring—\n"
            "All-knowing, says Saami, tasting bliss that freedom brings."
        ),
        "explanation_hi": "जहाँ संसार में ठगी और अहंकार दुख बाँटता है, वहीं अलिप्तता और ज्ञान ('सरबॻ') मुक्ति की शांत मौज जगाते हैं।",
        "explanation_en": "Illusion-swindlers deal out sorrow; detached awareness stands clear in serene freedom.",
    },
    {
        "uid": "saami_agyani_be_010",
        "sloka_num": 65,
        "orig_sloka_num": 10,
        "sub_section": "Agyani (Be)",
        "book_page": 127,
        "pdf_page": 142,
        "variants_note": "vivid image of the five senses as disguised swindlers vs saints spotless as sky leaving zero trace",
        "lines_dev": [
            "सभु खे लॻिनि ठॻ, पंज पांहिंजा परिहम बणी,",
            "सामी समुझनि कीनकी, अंधा जीअ अलॻ,",
            "रहनि अलिपु अकास जान, के साधू सरबॻ,",
            "जिनि खे लोपी पॻ, नज़र न अचे नाम री।",
        ],
        "lines_roman": [
            "sabha khe laɠini ṭhaɠa, paṁja pāṁhiṁjā parihama baṇī,",
            "sāmī samujhani kīnakī, aṁdhā jīa alaɠa,",
            "rahani alipu akāsa jāna, ke sādhū sarabaɠa,",
            "jini khe lopī paɠa, nazara na ace nāma rī.",
        ],
        "hi": [
            "अपने ही भीतर के पाँचों विकार मित्र का वेष धरकर सबको ठगते हैं,",
            "सामी कहते हैं, ये अंधे जीव ज़रा भी अपना अलग स्वरूप नहीं समझते,",
            "जबकि कुछ सर्वज्ञ साधु आकाश की भाँति अलिप्त रहते हैं—",
            "जिनके पदचिह्न तक मिट गए, नाम-निशान भी नज़र नहीं आता!",
        ],
        "en": [
            "One's own five foes dress up as friends and swindle everyone,",
            "Blind souls never grasp their distinct true Self, says Saami;",
            "Meanwhile all-knowing saints stay spotless like the sky—",
            "Leaving not one footprint or trace of name behind.",
        ],
        "poetic_hi": (
            "अपने ही पाँच ठग मित्र बन सबको लूटते,\n"
            "सामी! अंधे जीव खुद को अलग न समझते;\n"
            "सर्वज्ञ साधु तो गगन से न्यारे बने रहते—\n"
            "पगचिह्न मिट गए, नाम-निशान न दिखते!"
        ),
        "poetic_en": (
            "Five household thieves put on friendly smiles and rob the crowd,\n"
            "While blind souls miss their separate spark inside the dusty cloud.\n"
            "All-knowing saints stay unstained as the wide open sky—\n"
            "No footprint left upon the road, no trace to catch the eye."
        ),
        "explanation_hi": "'पंज पांहिंजा परिहम बणी'—काम, क्रोध, लोभ, मोह और अहंकार दोस्त बनकर लूटते हैं; आकाशवत् संत कोई पदचिह्न नहीं छोड़ते।",
        "explanation_en": "The five inner foes wear friendly masks; spotless saints walk like birds across sky leaving no footprint.",
    },
    {
        "uid": "saami_agyani_be_011",
        "sloka_num": 66,
        "orig_sloka_num": 11,
        "sub_section": "Agyani (Be)",
        "book_page": 127,
        "pdf_page": 142,
        "variants_note": "fn.1 विदेही = बिना देह (videha-mukta — living free of body-identity)",
        "lines_dev": [
            "विया सभु विकामी, विरण हति विहार री,",
            "कोड़िनि में को हिकड़ो, संतु बचियो सामी,",
            "जंहिंखे कयो सतिगुरूअ, अनन आरामी,",
            "निरमलु निहकामी, रहे विदेही देह में।",
        ],
        "lines_roman": [
            "viyā sabhu vikāmī, viraṇa hati vihāra rī,",
            "koṛini meṁ ko hikaṛo, saṁtu baciyo sāmī,",
            "jaṁhiṁkhe kayo satigurūa, anana ārāmī,",
            "niramalu nihakāmī, rahe videhī deha meṁ.",
        ],
        "hi": [
            "बिना सच्चे व्यवहार के सब लोग व्यर्थ और काम-वासना में बह गए,",
            "करोड़ों में कोई एक ही संत बच सका, सामी कहते हैं—",
            "जिसे सतगुरु ने अनन्य शांति और विश्राम में स्थिर कर दिया,",
            "वह निष्काम और निर्मल होकर देह में रहते हुए भी विदेही रहता है।",
        ],
        "en": [
            "Devoid of steady grace, crowds grew hollow and restless,",
            "Only one saint in millions stayed safe, says Saami—",
            "Settled by the true Guru inside undivided repose;",
            "Spotless and desireless, living bodiless right inside the body.",
        ],
        "poetic_hi": (
            "बिन सच्चे व्यवहार सब व्यर्थ काम में बह गए,\n"
            "करोड़ों में कोई एक संत ही सामी बच गए;\n"
            "जिसे सतगुरु ने अद्वैत आराम दे दिया—\n"
            "निर्मल निष्काम तन में रह विदेही हो गए!"
        ),
        "poetic_en": (
            "Empty of true conduct, crowds slid restless down the drain,\n"
            "One saint in millions stood untouched, says Saami, free of stain.\n"
            "Anchored by the true Guru in undivided rest—\n"
            "Spotless and desireless, bodiless inside his chest."
        ),
        "explanation_hi": "'रहे विदेही देह में'—यही भारतीय दर्शन का 'जीवनमुक्त' आदर्श है: शरीर चलता रहता है पर भीतर कोई देह-बंधन नहीं रहता।",
        "explanation_en": "'Bodiless while inside the body' ('videhī deha meṁ') is the classic emblem of liberation alive right here.",
    },
    {
        "uid": "saami_agyani_be_012",
        "sloka_num": 67,
        "orig_sloka_num": 12,
        "sub_section": "Agyani (Be)",
        "book_page": 127,
        "pdf_page": 142,
        "variants_note": "vivid weeping-in-error vs sky-like lovers linked to the Beloved by the thread of longing",
        "lines_dev": [
            "वहे बिना विचार, ख़लक़ ख़ाम ख़ियाल में,",
            "परिछिन जाणी पाण खे, रोए ज़ारों ज़ार,",
            "रहनि अलिपु अकास जान, नीही निराधार,",
            "लाई जंहिं लिव तार, सामी सुपिरिनि सां।",
        ],
        "lines_roman": [
            "vahe binā vicāra, khalaqa khāma khiyāla meṁ,",
            "parichina jāṇī pāṇa khe, roe zāroṁ zāra,",
            "rahani alipu akāsa jāna, nīhī nirādhāra,",
            "lāī jaṁhiṁ liva tāra, sāmī supirini sāṁ.",
        ],
        "hi": [
            "दुनिया बिना विचार के कच्चे ख़यालों में बही जा रही है,",
            "स्वयं को छोटा और सीमित मानकर यह ज़ार-ज़ार रोती रहती है,",
            "जबकि निरालंब प्रेमी आकाश की भाँति अलिप्त रहते हैं—",
            "जिन्होंने, सामी कहते हैं, प्रियतम के संग लगन का अटूट तार जोड़ लिया है।",
        ],
        "en": [
            "The world drifts blindly along inside raw, half-baked thoughts,",
            "Weeping bitterly because it counts itself small and cut off;",
            "Yet supportless lovers stand unstained like open sky—",
            "Having linked their thread of love, says Saami, to the Beloved.",
        ],
        "poetic_hi": (
            "दुनिया बिन विचार कच्चे ख़याल में बही जाए,\n"
            "खुद को सीमित मान ज़ार-ज़ार रोती जाए;\n"
            "निरालंब प्रेमी आकाश सा अलिप्त रहते—\n"
            "सामी! जिन्होंने पिया से लिव का तार जोड़ा है!"
        ),
        "poetic_en": (
            "Thoughtlessly the crowd drifts on in half-cooked fantasy,\n"
            "Sobbing loudly while believing itself cramped and tiny.\n"
            "Supportless lovers stand immaculate as open air—\n"
            "Stretching one unbroken thread straight to the Beloved there."
        ),
        "explanation_hi": "'लाई जंहिं लिव तार'—भीतर की एक सीधी तार प्रियतम से जुड़ते ही छोटापन और सारा रुदन थम जाता है।",
        "explanation_en": "Linking one quiet wire of longing to the Beloved dries every tear born of imagined smallness.",
    },
    {
        "uid": "saami_agyani_be_013",
        "sloka_num": 68,
        "orig_sloka_num": 13,
        "sub_section": "Agyani (Be)",
        "book_page": 128,
        "pdf_page": 143,
        "variants_note": "reaching the spotless original home ('अलिपु घरु असली')",
        "lines_dev": [
            "भरम मंझि भुली, ॿिया सभु जीअ जहान जा,",
            "जनमनि मरनि समुझ री, रसनि काण रुली,",
            "सामी लधो कंहिं सूरमे, अलिपु घरु असली,",
            "मेटी कलप खुली, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "bharama maṁjhi bhulī, ɓiyā sabhu jīa jahāna jā,",
            "janamani marani samujha rī, rasani kāṇa rulī,",
            "sāmī ladho kaṁhiṁ sūrame, alipu gharu asalī,",
            "meṭī kalapa khulī, māṇe mauja mukati jī.",
        ],
        "hi": [
            "जगत के अन्य सभी जीव भ्रम के भीतर भटक गए हैं,",
            "बिना समझ के वे विषय-रसों के कारण जन्मते-मरते और रुलते रहते हैं,",
            "सामी कहते हैं, किसी शूरवीर ने ही वह अलिप्त असली घर खोज लिया—",
            "जिसने कल्पना मिटाकर खुलकर मुक्ति की मौज भोगी।",
        ],
        "en": [
            "All other beings in the world strayed deep inside illusion,",
            "Tumbling blindly through birth and death chasing fleeting tastes;",
            "Yet one brave hero found the spotless real home, says Saami—",
            "Clearing fantasy away to revel openly in release.",
        ],
        "poetic_hi": (
            "जग के और सब जीव भरम में भटक गए,\n"
            "बिन समझ रसों खातिर जनम-मरण रुल गए;\n"
            "किसी सूरमा ने सामी अलिप्त असली घर पाया—\n"
            "कल्पना मिटा खुलकर मुक्ति-मौज में जी गए!"
        ),
        "poetic_en": (
            "All the rest strayed off the trail in thick illusion lost,\n"
            "Born and dying carelessly to chase a passing taste.\n"
            "One hero found the spotless primal house, says Saami, clear—\n"
            "Erasing fancy cleanly out to ride release right here."
        ),
        "explanation_hi": "'अलिपु घरु असली'—चंद क्षण के स्वाद के लिए रुलने के बजाय अपने असली निष्कलंक घर को पाना ही जीवन की पूर्णता है।",
        "explanation_en": "Trading fleeting flavors for the spotless original home unlocks wide-open liberation.",
    },
    {
        "uid": "saami_agyani_be_014",
        "sloka_num": 69,
        "orig_sloka_num": 14,
        "sub_section": "Agyani (Be)",
        "book_page": 128,
        "pdf_page": 143,
        "variants_note": "fn.1 सभी = समूरी (all); fn.2 अलरु = हैरान (bewildered); seeing Hari ever-present ('हाज़रु नाज़रु')",
        "lines_dev": [
            "सभी थी अलरु, भितनि कारण भित जी,",
            "पाणी पवनि पाणहीं, भरम खे पाकरु,",
            "सामी सुजाॻनि ॾिठो, हरि हाज़रु नाज़रु,",
            "करे मनु अथरु, माणिनि मौज मुकति जी।",
        ],
        "lines_roman": [
            "sabhī thī alaru, bhitani kāraṇa bhita jī,",
            "pāṇī pavani pāṇahīṁ, bharama khe pākaru,",
            "sāmī sujāɠani ɗiṭho, hari hāzaru nāzaru,",
            "kare manu atharu, māṇini mauja mukati jī.",
        ],
        "hi": [
            "दीवारों और भेद की आड़ के कारण सब लोग हैरान-परेशान हैं,",
            "भ्रम को थामे वे अपने ही हाथों संसार के पानी-भव में गिरते रहते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जन ने हरि को हर जगह प्रत्यक्ष-उपस्थित देख लिया—",
            "और मन को अचल स्थिर कर वे मुक्ति की मौज भोगते हैं।",
        ],
        "en": [
            "Everyone stands stunned by imagined walls and borders,",
            "Gripping illusion, they fall straight into the flood themselves;",
            "Yet awakened ones behold God ever present and watching, says Saami—",
            "Steadying the mind in peace, reveling in freedom.",
        ],
        "poetic_hi": (
            "दीवारों और भेद के कारण सब हैरान हुए,\n"
            "भरम थाम खुद ही पानी में गिरते चले गए;\n"
            "जागृत जनों ने सामी हरि को हाज़िर-नाज़िर देखा—\n"
            "मन अचल कर मुक्ति की मौज में बस गए!"
        ),
        "poetic_en": (
            "Everyone stands stunned behind imagined walls of stone,\n"
            "Clutching doubt, they dive straight down into the flood alone.\n"
            "Awake ones see God present right before each watchful eye—\n"
            "Anchoring the mind in calm where freedom never dies."
        ),
        "explanation_hi": "'हरि हाज़रु नाज़रु'—भक्ति व सूफी शब्दावली का सहज संगम: जब प्रभु को हर जगह प्रत्यक्ष देख लेते हैं तो मन स्वयं अचल ('अथरु') हो जाता है।",
        "explanation_en": "'Hāzaru nāzaru' (present and witnessing): knowing God stands right here quiets the restless mind effortlessly.",
    },
    {
        "uid": "saami_agyani_be_015",
        "sloka_num": 70,
        "orig_sloka_num": 15,
        "sub_section": "Agyani (Be)",
        "book_page": 128,
        "pdf_page": 143,
        "variants_note": "seeing the single solitary Atman ('हिकु हिकलो आतमा') upon awakening",
        "lines_dev": [
            "पुंहिंजो पाणु भवण, भुली जमो भरम में,",
            "सति जाणी संसार खे, जनमनि नितु मरनि,",
            "साधूजन समुझी सही, सामी साख ॾिनि,",
            "जाॻी ॾिठो जिनि, हिकु हिकलो आतमा।",
        ],
        "lines_roman": [
            "puṁhiṁjo pāṇu bhavaṇa, bhulī jamo bharama meṁ,",
            "sati jāṇī saṁsāra khe, janamani nitu marani,",
            "sādhūjana samujhī sahī, sāmī sākha ɗini,",
            "jāɠī ɗiṭho jini, hiku hikalo ātamā.",
        ],
        "hi": [
            "भ्रम के भँवर में पड़कर लोग अपना असली स्वरूप भूल गए,",
            "संसार को सत्य मानकर वे नित्य जन्मते और मरते रहते हैं,",
            "सच्चे साधुजन ने ठीक समझकर, सामी कहते हैं, यह गवाही दी है—",
            "जिन्होंने जागकर देख लिया, वहाँ बस एक ही अकेला आत्मा है!",
        ],
        "en": [
            "Whirling in error, souls forgot their very own home,",
            "Calling the world solid, they circle birth and death nonstop;",
            "Understanding clearly, saints testify aloud, says Saami—",
            "Whoever wakes sees nothing but the One solitary Self.",
        ],
        "poetic_hi": (
            "भरम के भँवर में खुद का असली घर भूल गए,\n"
            "जग को सच मान नित जनमते-मरते रह गए;\n"
            "साधुजनों ने सामी ठीक समझ साखी दी—\n"
            "जागकर देखा तो बस एक अकेला आतम था!"
        ),
        "poetic_en": (
            "Caught inside the spinning whirl, they lost their own true ground,\n"
            "Calling passing shadows real through endless dying's round.\n"
            "Knowing saints bear honest witness, steady, clear, and whole:\n"
            "Once awake, there shines alone the single sovereign Soul."
        ),
        "explanation_hi": "'हिकु हिकलो आतमा'—पूरे वेदांत का एक ही पंक्ति में निचोड़: अँधेरे में भीड़ दिखती है, जागने पर एक ही अकेला आत्मा।",
        "explanation_en": "All of Vedanta in three words: crowds vanish at waking into the One solitary Self.",
    },
    {
        "uid": "saami_agyani_be_016",
        "sloka_num": 71,
        "orig_sloka_num": 16,
        "sub_section": "Agyani (Be)",
        "book_page": 129,
        "pdf_page": 144,
        "variants_note": "paying the penalty of the house of sorrow ('ग़मगाह') vs pure lover beholding the Complete One",
        "lines_dev": [
            "सइको ॾंडु भरे, जनमे मरे ग़मगाह जो,",
            "जेहड़ा जेहड़ा जॻ में, कलपी कम करे,",
            "सामी रहे को सूरमो, परेमी पाक परे,",
            "निरमलु धियानु धरे, पूरनु ॾिठो जंहिं पीअ खे।",
        ],
        "lines_roman": [
            "saiko ɗaṁḍu bhare, janame mare ġamagāha jo,",
            "jehaṛā jehaṛā jaɠa meṁ, kalapī kama kare,",
            "sāmī rahe ko sūramo, paremī pāka pare,",
            "niramalu dhiyānu dhare, pūranu ɗiṭho jaṁhiṁ pīa khe.",
        ],
        "hi": [
            "इस शोक-घर (ग़मगाह) में जन्म-मरण का दंड सैकड़ों लोग भुगतते हैं,",
            "जगत में जिसकी जैसी कल्पना होती है, वह वैसे ही कर्म करता रहता है,",
            "सामी कहते हैं, कोई शूरवीर और पवित्र प्रेमी ही इन सबसे दूर अलिप्त रहता है—",
            "और निर्मल ध्यान धरकर पूर्ण प्रियतम के दर्शन पा लेता है।",
        ],
        "en": [
            "Hundreds pay the harsh tax of this house of sorrow,",
            "Acting out whatever fantasies fill their minds in the world;",
            "Only some brave, pure-hearted lover stands beyond it, says Saami—",
            "Holding spotless meditation until he sees the Complete Beloved.",
        ],
        "poetic_hi": (
            "इस ग़मगाह के जनम-मरण का दंड सैकड़ों भरते,\n"
            "जग में जैसी कल्पना हो वैसे कर्म करते रहते;\n"
            "कोई सूरमा पाक प्रेमी सबसे दूर रह गया—\n"
            "निर्मल ध्यान धर सामी पूर्ण पिया देख लिया!"
        ),
        "poetic_en": (
            "Hundreds pay the bitter fine of sorrow's busy hall,\n"
            "Acting out each daydream that echoes down the wall.\n"
            "One pure, fearless lover keeps himself beyond the fray—\n"
            "Resting in clear focus till the Complete Beloved meets his gaze."
        ),
        "explanation_hi": "'ग़मगाह'—संसार को शोक-स्थल मानकर दंड भरने के बजाय पवित्र प्रेम और निर्मल ध्यान ही पूर्ण प्रियतम से मिलाता है।",
        "explanation_en": "Clear focus lifts a pure lover out of the tax-house of sorrow straight before the whole Beloved.",
    },
    {
        "uid": "saami_agyani_be_017",
        "sloka_num": 72,
        "orig_sloka_num": 17,
        "sub_section": "Agyani (Be)",
        "book_page": 129,
        "pdf_page": 144,
        "variants_note": "vivid diamond-birth loss vs playing flute and kettle-drum of Nirvana ('नगारो निरबाण जो')",
        "lines_dev": [
            "हणी हाराई, हीरो जनमु विया हथिनि मों,",
            "सामी मोह ममत जी, फाही ॻल पाई,",
            "नीही नारायण सां, मिलिया मनु लाई,",
            "वेणु वजाई, नगारो निरबाण जो।",
        ],
        "lines_roman": [
            "haṇī hārāī, hīro janamu viyā hathini moṁ,",
            "sāmī moha mamata jī, phāhī ɠala pāī,",
            "nīhī nārāyaṇa sāṁ, miliyā manu lāī,",
            "veṇu vajāī, nagāro nirabāṇa jo.",
        ],
        "hi": [
            "अपने ही हाथों हारकर वे यह हीरा जैसा मानव-जन्म खो बैठे,",
            "सामी कहते हैं, उन्होंने खुद अपने गले में मोह और ममता का फंदा डाल लिया,",
            "जबकि सच्चे प्रेमियों ने नारायण से मन लगाकर मिलन पा लिया—",
            "और मुरली बजाते हुए निर्वाण का विजयी नगाड़ा बजा दिया!",
        ],
        "en": [
            "Defeated by their own hand, they dropped this diamond birth right out of their grasp,",
            "Slipping attachment's noose round their own necks, says Saami;",
            "Meanwhile lovers fixed their minds on God and met Him close—",
            "Sounding the flute and beating the kettle-drum of Nirvana!",
        ],
        "poetic_hi": (
            "अपने हाथों हार हीरा-जनम खो बैठे,\n"
            "सामी! मोह-ममता का फंदा गले डाल बैठे;\n"
            "प्रेमियों ने नारायण से मन जोड़ मिलन पाया—\n"
            "बाँसुरी संग निर्वाण का नगाड़ा बजा दिया!"
        ),
        "poetic_en": (
            "Beaten by their own hand, this diamond life slipped free,\n"
            "With attachment's tight noose tied around their necks to see.\n"
            "Lovers fixed their hearts in God and met Him face to face—\n"
            "Sounding flutes and victory drums across Nirvana's space!"
        ),
        "explanation_hi": "'नगारो निरबाण जो'—सामी की मुक्ति नीरस नहीं, उत्सव है! जब हीरा-जन्म नारायण से जुड़ता है तो मुरली और नगाड़ा दोनों साथ गूँजते हैं।",
        "explanation_en": "Liberation in Saami sounds like celebration: once the diamond birth unites with God, flute and drum ring together.",
    },
    {
        "uid": "saami_agyani_be_018",
        "sloka_num": 73,
        "orig_sloka_num": 18,
        "sub_section": "Agyani (Be)",
        "book_page": 129,
        "pdf_page": 144,
        "variants_note": "fn.1-2 नानत मिटि नणी = कल्पना करी नास थी (duality dissolved); walking humbly",
        "lines_dev": [
            "हारी जनमु हणी, सकुटा विया संसार मों,",
            "कठी कूड़ कपट सां, कौड़ी जिनि खणी,",
            "विरले कंहिं गुरमुख जी, नानत मिटि नणी,",
            "जो विध सां वाट वञे, सामी हलियो हलीमु थी।",
        ],
        "lines_roman": [
            "hārī janamu haṇī, sakuṭā viyā saṁsāra moṁ,",
            "kaṭhī kūṛa kapaṭa sāṁ, kauṛī jini khaṇī,",
            "virale kaṁhiṁ guramukha jī, nānata miṭi naṇī,",
            "jo vidha sāṁ vāṭa vañe, sāmī haliyo halīmu thī.",
        ],
        "hi": [
            "अपना जन्म गँवाकर और हारकर वे संसार से खाली-सूखे चले गए,",
            "जिन्होंने छल और कपट से केवल कौड़ियाँ ही बटोरीं,",
            "किसी विरले गुरमुख के भीतर ही अनेकता और कल्पना का नाश हो गया—",
            "जो, सामी कहते हैं, सही रीति से राह पर विनम्र बनकर चलता रहा।",
        ],
        "en": [
            "Losing the match of life, they left the world dried out and bare,",
            "Gathering mere cowrie shells through trickery and fraud;",
            "Only in some rare Gurmukh did multiplicity dissolve completely—",
            "The one walking the straight road, says Saami, in gentle humility.",
        ],
        "poetic_hi": (
            "जनम हार खाली-सूखे जग से चले गए,\n"
            "छल-कपट से जिन्होंने कौड़ियाँ बस जोड़े;\n"
            "किसी विरले गुरमुख की द्वैत मिटकर नास हुई—\n"
            "सामी! विनम्र बन सीधी राह चलते रहे!"
        ),
        "poetic_en": (
            "Dropping the wager of life, they left the world stripped bare,\n"
            "Hoarding painted cowrie shells through crooked tricks right there.\n"
            "Inside one rare Gurmukh, multiplicity faded clean away—\n"
            "Walking the straight road gently through humility each day."
        ),
        "explanation_hi": "'हलियो हलीमु थी'—धूर्तता कौड़ियाँ दिलाती है; विनम्रता और सच्ची राह अनेकता को जड़ से मिटा देती है।",
        "explanation_en": "Deceit piles cowrie shells; humble walking wipes out duality completely.",
    },
]
