#!/usr/bin/env python3
"""Batch 5.4i: Agyani (Be) #91-108 (san_0570.pdf pp.169-174, book pp.154-159).

Chapter sloka_num: 146..163 (orig_sloka_num: 91..108 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "पानी बिलोना, हार-जीत से परे और दिल में रब का दर्शन (भाग 1, अलिफ़ 1–55 व बे 1–108)",
    "theme_en": "Churning Water, Past Win and Loss, Seeing God in the Heart (Alif #1–55 & Be #1–108)",
    "source_ref": "san_0570 Part 1, book pp. 105–159 (PDF pp. 120–174), Agyani (Alif #1–55, Be #1–108)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_091",
        "sloka_num": 146,
        "orig_sloka_num": 91,
        "sub_section": "Agyani (Be)",
        "book_page": 154,
        "pdf_page": 169,
        "variants_note": "mirrors #89; veil of prideful ignorance vs awakened souls unharmed in freedom",
        "lines_dev": [
            "अविद्या ॾिनी ओत, अंधनि खे ईमान जी,",
            "पाई पवनि पाणहीं, कलपित जनम कोट,",
            "सामी सुजाॻनि ते, कंहिंजी चले न चोट,",
            "सती परिचनि पोत, माणिनि मौज मुकति जी।",
        ],
        "lines_roman": [
            "avidyā ɗinī ota, aṁdhani khe īmāna jī,",
            "pāī pavani pāṇahīṁ, kalapita janama koṭa,",
            "sāmī sujāɠani te, kaṁhiṁjī cale na coṭa,",
            "satī paricani pota, māṇini mauja mukati jī.",
        ],
        "hi": [
            "अविद्या ने अंधों के आगे अभिमान का गहरा परदा डाल दिया है,",
            "वे अपने ही हाथों करोड़ों काल्पनिक जन्म ओढ़कर गिर पड़ते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों पर किसी की कोई चोट नहीं चलती—",
            "सत्य को साध-परखकर वे सदा मुक्ति की आनंद-मौज भोगते हैं।",
        ],
        "en": [
            "Ignorance dropped a veil of stubborn pride across blind eyes,",
            "Putting on crores of fancied births to tumble down themselves;",
            "Yet no blow at all can reach awakened souls, says Saami—",
            "Confirming Truth directly, they revel in freedom's joy.",
        ],
        "poetic_hi": (
            "अविद्या ने अंधों आगे अहं की ओट डाल दी,\n"
            "खुद ही करोड़ों कल्पित जनम ओढ़ गिर पड़ी;\n"
            "जाग्रत जनों पर सामी कोई चोट न चले—\n"
            "सत्य की थाह पा वे मुक्ति-मौज में जी ली!"
        ),
        "poetic_en": (
            "Nescience hung a curtain of stiff pride before the blind,\n"
            "Wrapping crores of fancied lives across their tangled mind.\n"
            "No arrow touches waking souls, says Saami, calm and free—\n"
            "Grounded in Truth's core, riding waves of liberty."
        ),
        "explanation_hi": "'ओत ईमान जी'—अहंकार का परदा ही करोड़ों कल्पित जन्म खड़ा करता है; सत्य की थाह मिलते ही मुक्ति की मौज खिल जाती है।",
        "explanation_en": "Pride casts the veil that breeds imagined births; real clarity welcomes freedom effortlessly.",
    },
    {
        "uid": "saami_agyani_be_092",
        "sloka_num": 147,
        "orig_sloka_num": 92,
        "sub_section": "Agyani (Be)",
        "book_page": 154,
        "pdf_page": 169,
        "variants_note": "fn.1 परपक्क = पुख़्ता/कामिल (mature, ripe); dyed crimson through quiet absorption",
        "lines_dev": [
            "अहंकारी अहमक़ु, सचु सुञाणनि कीनकी,",
            "ॿुधी वाक वेदांत जा, दरि दरि बकनि बक,",
            "इसथित रहनि अकास जान, के प्रेमी परपक्क,",
            "लउ लउ सां लख, सामी लाई लालु थिया।",
        ],
        "lines_roman": [
            "ahaṁkārī ahamaqu, sacu suñāṇani kīnakī,",
            "ɓudhī vāka vedāṁta jā, dari dari bakani baka,",
            "isathita rahani akāsa jāna, ke premī parapakka,",
            "lau lau sāṁ lakha, sāmī lāī lālu thiyā.",
        ],
        "hi": [
            "अहंकारी और मूर्ख लोग सत्य को बिल्कुल नहीं पहचानते,",
            "वेदांत की सुनी हुई बातें वे दर-दर जाकर बकते फिरते हैं,",
            "जबकि कुछ पक्के और परिपक्व प्रेमी आकाश की भाँति अचल टिके रहते हैं—",
            "और शांत लगन-लय में लक्ष्य जोड़कर, सामी कहते हैं, वे प्रेम के लाल रंग में रँग गए!",
        ],
        "en": [
            "Proud fools never recognize the living Truth,",
            "Hearing Vedantic quotes, they go babbling door to door;",
            "Meanwhile mature lovers stay grounded like the open sky—",
            "Fixing quiet longing on the goal, says Saami, they glow deep crimson!",
        ],
        "poetic_hi": (
            "अहंकारी मूर्ख सच को ज़रा न जान पाए,\n"
            "वेदांत के बोल सुन दर-दर बकते फिर जाए;\n"
            "पक्के प्रेमी तो गगन सा अचल बने रहें—\n"
            "लय में लक्ष्य जोड़ सामी लाल-रंग हो जाएं!"
        ),
        "poetic_en": (
            "Haughty fools skip past the Truth while quoting overhead,\n"
            "Chattering Vedantic lines at every porch they tread.\n"
            "Yet seasoned lovers stay unmoved like open morning skies—\n"
            "Quietly absorbed until their hearts blush crimson dyes."
        ),
        "explanation_hi": "'प्रेमी परपक्क'—वेदांत के वाक्य सुनकर बकना कच्चापन है; आकाशवत् अचल लय में लाल हो जाना पक्के प्रेमी की पहचान है।",
        "explanation_en": "Repeating borrowed quotes stays shallow; ripe lovers glow crimson inside sky-like stillness.",
    },
    {
        "uid": "saami_agyani_be_093",
        "sloka_num": 148,
        "orig_sloka_num": 93,
        "sub_section": "Agyani (Be)",
        "book_page": 154,
        "pdf_page": 169,
        "variants_note": "vivid rafting contrast: wooden karma-raft vs waking soul crossing past doubt to see nothing second",
        "lines_dev": [
            "वही पाणु वियो, अंधो अविद्या सिंधु में,",
            "काठो करम तुरहो, सामी सवारु थियो,",
            "सुजाॻो संसो सती, लंघी पारि पियो,",
            "ॾिसी कीन बियो, सूरज सार सुॻियात री।",
        ],
        "lines_roman": [
            "vahī pāṇu viyo, aṁdho avidyā siṁdhu meṁ,",
            "kāṭho karama turaho, sāmī savāru thiyo,",
            "sujāɠo saṁso satī, laṁghī pāri piyo,",
            "ɗisī kīna biyo, sūraja sāra suɠiyāta rī.",
        ],
        "hi": [
            "अविद्या के सागर में अंधा स्वयं ही बहता चला गया,",
            "सामी कहते हैं, वह कर्म-काठ के कच्चे बेड़े पर सवार हो बैठा,",
            "जबकि जाग्रत जन ने सत्य से संदेह लाँघकर उस पार कदम रखा—",
            "और ज्ञान-सूर्य के सार को पहचानकर उसे दूसरा कुछ भी दिखाई न पड़ा!",
        ],
        "en": [
            "The blind soul swept right out across ignorance's sea,",
            "Climbing aboard a wooden raft of karmas, says Saami;",
            "Yet the waking soul leapt cleanly over doubt to the far shore—",
            "Seeing nothing second anywhere inside true knowing's sun!",
        ],
        "poetic_hi": (
            "अविद्या-सागर में अंधा खुद बह गया,\n"
            "काठ के कर्म-बेड़े पर सामी सवार हुआ;\n"
            "जागे जन ने संदेह लाँघ पार कदम रखा—\n"
            "ज्ञान-सूरज उगा तो दूजा न कुछ दिखा!"
        ),
        "poetic_en": (
            "Swept along ignorance's flood, the blind man floated wide,\n"
            "Boarding a creaky raft of deeds upon the tossing tide.\n"
            "One waking heart stepped past all doubt onto the farther shore—\n"
            "Where knowledge's bright sun leaves nothing second anymore."
        ),
        "explanation_hi": "'ॾिसी कीन बियो'—नाव पार लगने पर दूसरापन नहीं बचता; ज्ञान का सूर्य सब एक कर देता है।",
        "explanation_en": "Once across on true knowing's sun, nothing second stands left to fear.",
    },
    {
        "uid": "saami_agyani_be_094",
        "sloka_num": 149,
        "orig_sloka_num": 94,
        "sub_section": "Agyani (Be)",
        "book_page": 155,
        "pdf_page": 170,
        "variants_note": "household & clan charm everyone vs hero dyed in God's color finding the True Heir as shelter",
        "lines_dev": [
            "कुटुंब क़बीलो, मोही मुसाए सभु खे,",
            "कंहिंजो चले कीनकी, हथ हिमत हीलो,",
            "सामी बचियो को सूरमो, रंग में रंगीलो,",
            "वालिसु वसीलो, परची जंहिंजो पाण थियो।",
        ],
        "lines_roman": [
            "kuṭuṁba qabīlo, mohī musāe sabha khe,",
            "kaṁhiṁjo cale kīnakī, hatha himata hīlo,",
            "sāmī baciyo ko sūramo, raṁga meṁ raṁgīlo,",
            "vālisu vasīlo, paracī jaṁhiṁjo pāṇa thiyo.",
        ],
        "hi": [
            "कुटुंब और क़बीले का मोह सबको ठगकर लूट लेता है,",
            "उसके आगे किसी की हिम्मत या चतुर उपाय नहीं चलता,",
            "सामी कहते हैं, कोई प्रेम-रंग में रँगा शूरवीर ही बच सका—",
            "जिसका अपना ही सच्चा स्वामी-वारिस उसका एकमात्र सहारा बन गया!",
        ],
        "en": [
            "Kinship and clan bewitch and quietly rob everyone,",
            "No brave scheme or clever effort holds out against them;",
            "Only a hero steeped in His radiant color stayed free, says Saami—",
            "With the true Heir Himself becoming his own sole shelter.",
        ],
        "poetic_hi": (
            "कुटुंब-क़बीला मोह में सबको लूट जाए,\n"
            "किसी की हिम्मत या हीला वहाँ न चल पाए;\n"
            "रंग में रँगा कोई सूरमा ही सामी बचा—\n"
            "सच्चा वारिस खुद जिसका सहारा बन जाए!"
        ),
        "poetic_en": (
            "Family and clan enchant and softly rob the crowd,\n"
            "Outsmarting every tactic clever pride has vowed.\n"
            "One hero steeped in radiant love walked cleanly past the fray—\n"
            "Finding the true Owner Himself become his steady stay."
        ),
        "explanation_hi": "'वालिसु वसीलो'—सारे बाहरी सहारे कम पड़ जाते हैं, तब एकमात्र सच्चा वारिस स्वयं भीतर आश्रय बनकर खड़ा हो जाता है।",
        "explanation_en": "Past all clan-props stands the single steady refuge: the true Heir right inside.",
    },
    {
        "uid": "saami_agyani_be_095",
        "sloka_num": 150,
        "orig_sloka_num": 95,
        "sub_section": "Agyani (Be)",
        "book_page": 155,
        "pdf_page": 170,
        "variants_note": "fn.1 ॿूड़ो = गाह जो नंब / हती आसरो (firm anchor); pearl-diver climbing waking mind",
        "lines_dev": [
            "कोट जनम कूड़ो, पाणी मिले न पीअ सां,",
            "सदा रहे सामी चए, माया में मूड़ो,",
            "चढ़ियो चेतन चित ते, को गोहरु गूड़ो,",
            "ॿधी जंहिं ॿूड़ो, मनु मनायो पांहिंजो।",
        ],
        "lines_roman": [
            "koṭa janama kūṛo, pāṇī mile na pīa sāṁ,",
            "sadā rahe sāmī cae, māyā meṁ mūṛo,",
            "caṛhiyo cetana cita te, ko goharu gūṛo,",
            "ɓadhī jaṁhiṁ ɓūṛo, manu manāyo pāṁhiṁjo.",
        ],
        "hi": [
            "करोड़ों जन्मों के झूठ में उलझकर वह कभी प्रियतम से नहीं मिल पाता,",
            "सामी कहते हैं, वह सदा माया के भीतर मूढ़ बना पड़ा रहता है,",
            "कोई गहरा गोताखोर-रत्न ही चेतन चित्त पर चढ़ सका—",
            "जिसने अटूट आसरा बाँधकर अपने मन को मना-साध लिया!",
        ],
        "en": [
            "Caught in crores of hollow births, he never meets the Beloved,",
            "Staying dull inside illusion forever, says Saami;",
            "Only some rare pearl-diver climbed onto waking consciousness—",
            "Tying fast his anchor, he won over his own heart.",
        ],
        "poetic_hi": (
            "करोड़ों जनम झूठ में पिया से न मिल पाए,\n"
            "सामी! सदा माया में मूढ़ पड़ा रह जाए;\n"
            "कोई गहरा गोहर चेतन शिखर चढ़ गया—\n"
            "पक्का आसरा बाँध निज मन को मना पाए!"
        ),
        "poetic_en": (
            "Tangled in ten million false rounds, he misses the Beloved's door,\n"
            "Sitting dull in Maya's corner like a stone upon the floor.\n"
            "One deep diver climbed aloft to waking clarity—\n"
            "Anchoring firm trust until his own heart bent free."
        ),
        "explanation_hi": "'मनु मनायो पांहिंजो'—दूसरों को मनाने से कुछ नहीं होता; पक्के भरोसे से अपने मन को मना लेना ही सबसे बड़ी सिद्धि है।",
        "explanation_en": "Winning over the world matters little compared to winning over your own heart with solid trust.",
    },
    {
        "uid": "saami_agyani_be_096",
        "sloka_num": 151,
        "orig_sloka_num": 96,
        "sub_section": "Agyani (Be)",
        "book_page": 155,
        "pdf_page": 170,
        "variants_note": "dropping fear of gossip ('लोकनि लीक लजा') to savor pure clarity inside God's will",
        "lines_dev": [
            "लोकनि लीक लजा, कूड़ा छॾिनि कीनकी,",
            "सही माया मोह में, सहनि नितु सजा,",
            "आशिक़ चढ़िया अच ते, मञी रब रज़ा,",
            "करिनि नितु मज़ा, सामी सफ़ाईअ जा।",
        ],
        "lines_roman": [
            "lokani līka lajā, kūṛā chaɗini kīnakī,",
            "sahī māyā moha meṁ, sahani nitu sazā,",
            "āśiqa caṛhiyā aca te, mañī raba razā,",
            "karini nitu mazā, sāmī saphāīa jā.",
        ],
        "hi": [
            "झूठे लोग लोक-मर्यादा की लकीर और शर्म को कभी नहीं छोड़ पाते,",
            "माया और मोह में पड़कर वे सचमुच रोज़ सज़ा झेलते रहते हैं,",
            "जबकि सच्चे आशिक़ रब की रज़ा मानकर ऊँचे शिखर पर चढ़ गए—",
            "और, सामी कहते हैं, वे नित्य निर्मल सफ़ाई के आनंद लूटते हैं!",
        ],
        "en": [
            "Hollow folk can never drop social shame and custom's line,",
            "Trapped in wealth and clinging, taking daily punishment;",
            "True lovers honor God's will and scale the summit—",
            "Reveling daily, says Saami, in spotless clarity.",
        ],
        "poetic_hi": (
            "झूठे लोक-लकीर और लाज नहीं छोड़ पाते,\n"
            "माया-मोह में फँस सचमुच रोज़ सज़ा खाते;\n"
            "आशिक़ रब की रज़ा मान शिखर चढ़ गए—\n"
            "सामी! नित निर्मल सफ़ाई के मज़े पाते!"
        ),
        "poetic_en": (
            "Hollow souls stay pinned behind the line of social shame,\n"
            "Taking daily lashes for their clinging's heavy game.\n"
            "Lovers honor God's sweet will and climb the mountain bright—\n"
            "Celebrating spotless clarity each day in joy and light."
        ),
        "explanation_hi": "'मज़ा सफ़ाईअ जा'—जब मन में मैल और लोक-भय नहीं बचता तो निर्मलता स्वयं सबसे मधुर उत्सव बन जाती है।",
        "explanation_en": "Spotless clarity brings sweeter joy than anything bought inside fear of gossip.",
    },
    {
        "uid": "saami_agyani_be_097",
        "sloka_num": 152,
        "orig_sloka_num": 97,
        "sub_section": "Agyani (Be)",
        "book_page": 156,
        "pdf_page": 171,
        "variants_note": "seeing Self with inverted gaze ('अखिनि पाण खे ॾिनाईं उलटी') and keeping promise steady as sky",
        "lines_dev": [
            "कोट जनम कुमति, पाणी मिलिनि न पीअ सां,",
            "सामी सुजाॻनि जी, सहजे ममत मटी,",
            "पुंहिंजी अखिनि पाण खे, ॾिनाईं उलटी,",
            "करी क़ौलु क़ती, इसथित थिया अकास जान।",
        ],
        "lines_roman": [
            "koṭa janama kumati, pāṇī milini na pīa sāṁ,",
            "sāmī sujāɠani jī, sahaje mamata maṭī,",
            "puṁhiṁjī akhini pāṇa khe, ɗināīṁ ulaṭī,",
            "karī qaulu qatī, isathita thiyā akāsa jāna.",
        ],
        "hi": [
            "करोड़ों जन्मों की कुबुद्धि के कारण वे कभी प्रियतम से नहीं मिल पाए,",
            "सामी कहते हैं, जबकि जाग्रत जनों की ममता सहज ही मिट गई—",
            "अपनी आँखों की दिशा उलटकर उन्होंने भीतर स्वयं को देख लिया,",
            "और दृढ़ वचन निभाकर वे आकाश की भाँति अचल स्थिर हो गए।",
        ],
        "en": [
            "Crores of wrong-headed rounds kept them far from the Beloved,",
            "Yet in awakened souls possessiveness dropped off easily, says Saami;",
            "Turning their eyes inward, they beheld their own true Self—",
            "Keeping their word firm, steady forever like the sky.",
        ],
        "poetic_hi": (
            "करोड़ों जनम कुबुद्धि से पिया से मिल न सके,\n"
            "जाग्रत जनों की सामी ममता सहज मिटे;\n"
            "अपनी आँखें उलट उन्होंने खुद को देख लिया—\n"
            "पक्का वचन निभा गगन से अचल हो टिके!"
        ),
        "poetic_en": (
            "Ten million stubborn rounds blocked off the Beloved's face,\n"
            "While clinging dropped from waking hearts by gentle, natural grace.\n"
            "Turning their own eyes inward straight upon the Self—\n"
            "Keeping steady vow, unmoved as sky above the shelf."
        ),
        "explanation_hi": "'अखिनि उलटी'—दृष्टि बाहर के बजाय थोड़ी सी भीतर मोड़ते ही ममता गल जाती है और आकाश जैसी स्थिरता आ जाती है।",
        "explanation_en": "One inward pivot of the eyes softens clinging into sky-like stillness.",
    },
    {
        "uid": "saami_agyani_be_098",
        "sloka_num": 153,
        "orig_sloka_num": 98,
        "sub_section": "Agyani (Be)",
        "book_page": 156,
        "pdf_page": 171,
        "variants_note": "fn.1 ॾुबारी = बियो दफ़ो (again); fn.2 दुरिगति = ख़राब हालत; fn.3 सुमति = चंगी मति; fn.4 रति = प्रीति",
        "lines_dev": [
            "कूड़ा कूरु सिब, करी कलपिनि पाणहीं,",
            "मरी पाइनि मति री, ॾुबारी दुरिगति,",
            "संतनि सुजाॻनि जी, सची सार सुमति,",
            "रातियूं ॾींहन रति, सामी रखनि सरूप सां।",
        ],
        "lines_roman": [
            "kūṛā kūru siba, karī kalapini pāṇahīṁ,",
            "marī pāini mati rī, ɗubārī durigati,",
            "saṁtani sujāɠani jī, sacī sāra sumati,",
            "rātiyūṁ ɗīṁhana rati, sāmī rakhani sarūpa sāṁ.",
        ],
        "hi": [
            "झूठे लोग असत्य के सारे प्रपंच खुद ही कल्पना से रच लेते हैं,",
            "समझ के बिना मरकर वे दोबारा दुर्गति में जा गिरते हैं,",
            "जबकि जाग्रत संतों की बुद्धि सच्चे सार से युक्त सुमति होती है—",
            "और, सामी कहते हैं, वे रात-दिन अपने स्वरूप के संग प्रेम-लय रखते हैं।",
        ],
        "en": [
            "Hollow folk stitch up every false illusion themselves,",
            "Dying senseless, they step straight back into wretched plight;",
            "Meanwhile waking saints carry sound wisdom rooted in Truth—",
            "Keeping day-and-night love, says Saami, with their own true Being.",
        ],
        "poetic_hi": (
            "झूठे लोग असत्य के जाल खुद ही रचते रहें,\n"
            "बिन मति मर फिर से दुर्गति में गिर पड़ें;\n"
            "जागे संतों की सामी सच्ची सार सुमति रही—\n"
            "रात-दिन वे निज रूप से प्रीत लगाए रहें!"
        ),
        "poetic_en": (
            "False hearts weave illusion's cloth entirely on their own,\n"
            "Stumbling after death back onto misery's barren stone.\n"
            "Awake saints carry lucid wisdom rooted deep and true—\n"
            "Loving their own Being day and night all through."
        ),
        "explanation_hi": "संत की 'सुमति' कोई जटिल तर्क नहीं, दिन-रात अपने निज स्वरूप से जुड़ी हुई सरल प्रीति ('रति') है।",
        "explanation_en": "Sound wisdom ('sumati') stays wonderfully simple: constant affection toward true Being.",
    },
    {
        "uid": "saami_agyani_be_099",
        "sloka_num": 154,
        "orig_sloka_num": 99,
        "sub_section": "Agyani (Be)",
        "book_page": 156,
        "pdf_page": 171,
        "variants_note": "hoarding breaths anxiously vs erasing 'mine/yours' to become one with That ('तद रूप')",
        "lines_dev": [
            "कूड़ा कूड़ाई, सूघे रखनि साह कों,",
            "पाई पवनि पाणहीं, जल वल जी चाई,",
            "सामी सुजाॻनि खे, सची कमाई,",
            "पांहिंजी पराई, तात मेटी तद रूप थिया।",
        ],
        "lines_roman": [
            "kūṛā kūṛāī, sūghe rakhani sāha koṁ,",
            "pāī pavani pāṇahīṁ, jala vala jī cāī,",
            "sāmī sujāɠani khe, sacī kamāī,",
            "pāṁhiṁjī parāī, tāta meṭī tada rūpa thiyā.",
        ],
        "hi": [
            "झूठे लोग बड़े कृपण होकर अपनी साँस-पूँजी को भी सिकोड़े रखते हैं,",
            "और छल-फरेब की लालसा में अपने ही हाथों गिर पड़ते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों की सच्ची कमाई यही है—",
            "कि उन्होंने 'अपना-पराया' मिटाकर स्वयं को उस परम तत्त्व के रूप में बदल लिया!",
        ],
        "en": [
            "Hollow folk clutch even their breaths tightly like misers,",
            "Falling straight into traps built of shifting tricks;",
            "Yet awakened souls earn the single true profit, says Saami—",
            "Erasing 'mine and yours' to merge completely into That Form!",
        ],
        "poetic_hi": (
            "झूठे लोभी अपनी साँस भी दबाकर रखते हैं,\n"
            "छल-जाल की चाह में खुद ही गिर पड़ते हैं;\n"
            "जाग्रत जनों की सामी यही सच्ची कमाई रही—\n"
            "अपना-पराया मिटा उसी रूप में मिल जाते हैं!"
        ),
        "poetic_en": (
            "Hollow misers ration even breath inside tight fists,\n"
            "Tumbling down through twisted tricks inside deceptive mists.\n"
            "Awakened souls earn real wealth, says Saami, clear and pure—\n"
            "Wiping out all 'mine and thine' to shine as That secure."
        ),
        "explanation_hi": "'पांहिंजी पराई तात मेटी'—असली कमाई बैंक में नहीं, 'मेरा-तेरा' मिटाकर तद्रूप हो जाने में है।",
        "explanation_en": "True wealth piles zero coins: it simply drops 'mine and theirs' into That Form.",
    },
    {
        "uid": "saami_agyani_be_100",
        "sloka_num": 155,
        "orig_sloka_num": 100,
        "sub_section": "Agyani (Be)",
        "book_page": 157,
        "pdf_page": 172,
        "variants_note": "fn.1 चिना भंइ = ललाच व लोभ (greed); calm equality enjoying Being's bliss",
        "lines_dev": [
            "कूड़ा कूड़ाई, छॾिनि कीन चिना भंइ,",
            "पाई पवनि पाणहीं, चच भरी चाई,",
            "सामी सुजाॻनि खे, समुझी सफ़ाई,",
            "सम थी सदाईं, माणिनि सुखु सरूप जो।",
        ],
        "lines_roman": [
            "kūṛā kūṛāī, chaɗini kīna cinā bhaṁi,",
            "pāī pavani pāṇahīṁ, caca bharī cāī,",
            "sāmī sujāɠani khe, samujhī saphāī,",
            "sama thī sadāīṁ, māṇini sukhu sarūpa jo.",
        ],
        "hi": [
            "झूठे लोग लोभ और लालच की आदत कभी नहीं छोड़ पाते,",
            "तुच्छ लालसाओं से भरे वे अपने ही हाथों फँसकर गिर पड़ते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों के पास शुद्ध समझ और सफ़ाई है—",
            "और सदा समभाव में रहकर वे स्वरूप का सच्चा सुख भोगते हैं।",
        ],
        "en": [
            "False hearts can never let go of greedy craving,",
            "Crammed with petty hunger, they trip down by themselves;",
            "Yet awakened souls carry clear, spotless insight, says Saami—",
            "Staying ever balanced, savoring the bliss of true Being.",
        ],
        "poetic_hi": (
            "झूठे लोग लोभ-लालच कभी छोड़ न पाते,\n"
            "ओछी चाह भरी खुद ही फँस गिर जाते;\n"
            "जाग्रत जनों को सामी उजली समझ मिली—\n"
            "सदा समभाव में निज रूप का सुख पाते!"
        ),
        "poetic_en": (
            "False souls never tear themselves loose from greedy dust,\n"
            "Overstuffed with petty wants that tumble down in rust.\n"
            "Awake ones carry lucid poise, spotless and bright—\n"
            "Resting ever even in true Being's gentle light."
        ),
        "explanation_hi": "'समुझी सफ़ाई'—जितनी लालच की धूल घटती है, उतनी ही समता और स्वरूप-सुख की सफ़ाई बढ़ती है।",
        "explanation_en": "Less greed means less dust on the mirror—leaving steady peace clear and effortless.",
    },
    {
        "uid": "saami_agyani_be_101",
        "sloka_num": 156,
        "orig_sloka_num": 101,
        "sub_section": "Agyani (Be)",
        "book_page": 157,
        "pdf_page": 172,
        "variants_note": "dying without insight vs awakened minds steeped in the color of pure perfected Being",
        "lines_dev": [
            "कूड़ा कारि कहे, कूड़ी कनि कलपित जी,",
            "मरनि मति मरम री, पांहिंजो पाणु भहे,",
            "सामी सुजाॻनि जी, सदा मति सही,",
            "रहिया रंगि रची, सुत सिध सरूप जी।",
        ],
        "lines_roman": [
            "kūṛā kāri kahe, kūṛī kani kalapita jī,",
            "marani mati marama rī, pāṁhiṁjo pāṇu bhahe,",
            "sāmī sujāɠani jī, sadā mati sahī,",
            "rahiyā raṁgi racī, suta sidha sarūpa jī.",
        ],
        "hi": [
            "झूठे लोग कल्पना के कोरे कारनामों का बखान करते रहते हैं,",
            "बुद्धि और मर्म के बिना अपने आप को काट-गँवाते मर जाते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों की मति सदा सीधी और सही रहती है—",
            "वे शुद्ध सिद्ध स्वरूप के प्रेम-रंग में निरंतर रँगे रहते हैं।",
        ],
        "en": [
            "Hollow folk boast loudly of imagined exploits,",
            "Whittling themselves away until they die without insight;",
            "Yet awakened minds stay clear and upright, says Saami—",
            "Steeped forever in the hue of pure, perfected Being.",
        ],
        "poetic_hi": (
            "झूठे लोग कल्पना के किस्से बखानते रहें,\n"
            "बिन मति-मर्म खुद को काट मरते जाएं;\n"
            "जाग्रत जनों की सामी सदा मति सही रहे—\n"
            "शुद्ध सिद्ध रूप के रंग में रँगे ही जाएं!"
        ),
        "poetic_en": (
            "Hollow talkers brag aloud of feats spun from thin air,\n"
            "Wearing down without a clue inside empty glare.\n"
            "Awake minds stay lucid, straight, and grounded clean—\n"
            "Bathed forever in pure Being's radiant sheen."
        ),
        "explanation_hi": "'पांहिंजो पाणु भहे'—कल्पना की व्यर्थ बातों में समय काटकर मनुष्य बाहर नहीं, अपने आप को ही गँवा देता है।",
        "explanation_en": "Chasing imagined glory whittles down the very self it tries to praise.",
    },
    {
        "uid": "saami_agyani_be_102",
        "sloka_num": 157,
        "orig_sloka_num": 102,
        "sub_section": "Agyani (Be)",
        "book_page": 157,
        "pdf_page": 172,
        "variants_note": "vivid proverb: churning water ('वलोड़िनि पाणी') vs seeing the Lord's Flame in every heart",
        "lines_dev": [
            "कूड़ा कहाणी, कूड़ी कनि कलप जी,",
            "सति जाणी संसार खे, वलोड़िनि पाणी,",
            "सामी सुजाॻनि जी, सची बुध बाणी,",
            "सभ घटि समाणी, जोति ॾिसनि जॻदीस जी।",
        ],
        "lines_roman": [
            "kūṛā kahāṇī, kūṛī kani kalapa jī,",
            "sati jāṇī saṁsāra khe, valoṛini pāṇī,",
            "sāmī sujāɠani jī, sacī budha bāṇī,",
            "sabha ghaṭi samāṇī, joti ɗisani jaɠadīsa jī.",
        ],
        "hi": [
            "झूठे लोग कल्पना की खोखली कहानियाँ गढ़ते फिरते हैं,",
            "संसार को सत्य मानकर वे मानो मथानी से पानी बिलो रहे हैं!",
            "सामी कहते हैं, जबकि जाग्रत जनों की वाणी और बुद्धि सच्ची होती है—",
            "वे घट-घट में समाई हुई एक ही जगदीश की ज्योति देखते हैं!",
        ],
        "en": [
            "Hollow folk spin empty tales out of fantasy,",
            "Taking the world for solid, they stand churning plain water!",
            "Yet awakened souls speak truth from clear insight, says Saami—",
            "Seeing the Lord's single Flame filling every vessel!",
        ],
        "poetic_hi": (
            "झूठे लोग कल्पना की कहानी गढ़ते हैं,\n"
            "जग को सच मान व्यर्थ पानी बिलोते हैं;\n"
            "जाग्रत जनों की सामी सच्ची मति और वाणी—\n"
            "घट-घट समाई जगदीश-जोत देखते हैं!"
        ),
        "poetic_en": (
            "Hollow minds spin tales out of colored cloud and play,\n"
            "Churning plain water in the hope butter comes their way.\n"
            "Awake ones carry honest speech and lucid sight—\n"
            "Seeing the Lord's one Flame fill every vessel bright."
        ),
        "explanation_hi": "'वलोड़िनि पाणी'—संसार से स्थायी सुख निचोड़ने की कोशिश बिल्कुल पानी बिलोकर मक्खन निकालने जैसी है; एक ज्योति दिखते ही मथना रुकता है।",
        "explanation_en": "Trying to pull lasting butter from passing shadows is pure water-churning; one Flame satisfies all.",
    },
    {
        "uid": "saami_agyani_be_103",
        "sloka_num": 158,
        "orig_sloka_num": 103,
        "sub_section": "Agyani (Be)",
        "book_page": 158,
        "pdf_page": 173,
        "variants_note": "Beloved never stands distant from truthful ones drinking the pure cup of unfathomable love",
        "lines_dev": [
            "कूड़ा कूरु करे, फाहीअ फासनि पाणहीं,",
            "पवनि भव सागर में, नाना रूप धरे,",
            "सामी सचारनि कों, पीउ न रहे परे,",
            "पीअनि पाकु परी, पियालो प्रेम अॻम जो।",
        ],
        "lines_roman": [
            "kūṛā kūru kare, phāhīa phāsani pāṇahīṁ,",
            "pavani bhava sāgara meṁ, nānā rūpa dhare,",
            "sāmī sacārani koṁ, pīu na rahe pare,",
            "pīani pāku parī, piyālo prema aɠama jo.",
        ],
        "hi": [
            "झूठे लोग झूठ का आचरण कर अपने ही हाथों फंदे में फँस जाते हैं,",
            "नाना रूप धरकर वे भवसागर में गिरते रहते हैं,",
            "सामी कहते हैं, जबकि सत्यनिष्ठों से प्रियतम कभी दूर नहीं रहते—",
            "वे पवित्र भाव से अगम्य प्रेम का लबालब प्याला पीते हैं!",
        ],
        "en": [
            "False folk snare themselves by hand through their own deceit,",
            "Wearing mask after mask as they drop into the sea;",
            "Yet from truthful hearts the Beloved never stands far away, says Saami—",
            "Drinking pure and deep from the cup of boundless love.",
        ],
        "poetic_hi": (
            "झूठे लोग झूठ रच खुद फंदे में फँसें,\n"
            "नाना रूप धर भवसागर में गिरते रहें;\n"
            "सच्चों से सामी पिया कभी दूर न रहें—\n"
            "अगम प्रेम का पाक प्याला भरकर पिएँ!"
        ),
        "poetic_en": (
            "Deceivers drop straight into snares woven by their lies,\n"
            "Wearing changing masks beneath dark ocean skies.\n"
            "From honest hearts the Beloved keeps not one step away—\n"
            "Pouring pure cups from Boundless Love every single day."
        ),
        "explanation_hi": "'पीउ न रहे परे'—दूरी भौगोलिक नहीं, झूठ से बनती है; जहाँ सच्चाई है वहीं अगम्य प्रेम का प्याला तुरंत भर उठता है।",
        "explanation_en": "Distance comes from falsehood, never miles; honesty brings the Beloved within arm's reach.",
    },
    {
        "uid": "saami_agyani_be_104",
        "sloka_num": 159,
        "orig_sloka_num": 104,
        "sub_section": "Agyani (Be)",
        "book_page": 158,
        "pdf_page": 173,
        "variants_note": "reaching the realm beyond winning and losing ('जित जीति न हार')",
        "lines_dev": [
            "कूड़ा कूड़ीअ लार, लॻा माया मोह जी,",
            "कोही माणक देह खे, रुअनि ज़ारों ज़ार,",
            "माणिनि सुखु सरूप जो, सामी संत सचार,",
            "जित जीति न हार, लिव कियाईं लख में।",
        ],
        "lines_roman": [
            "kūṛā kūṛīa lāra, laɠā māyā moha jī,",
            "kohī māṇaka deha khe, ruani zāroṁ zāra,",
            "māṇini sukhu sarūpa jo, sāmī saṁta sacāra,",
            "jita jīti na hāra, liva kiyāīṁ lakha meṁ.",
        ],
        "hi": [
            "झूठे लोग माया और मोह की झूठी दौड़ के पीछे लग गए,",
            "इस माणक जैसी देह को नष्ट करके वे ज़ार-ज़ार रोते हैं,",
            "सामी कहते हैं, जबकि सच्चे संत निज स्वरूप का सुख भोगते हैं—",
            "जहाँ न कोई जीत है न हार, वहीं उन्होंने लक्ष्य में लगन जोड़ ली है!",
        ],
        "en": [
            "Hollow folk chase eagerly behind Maya's empty parade,",
            "Wrecking this ruby body and sobbing bitter tears;",
            "Yet truthful saints enjoy true Being's calm, says Saami—",
            "Fixing love upon the goal where neither win nor loss exists!",
        ],
        "poetic_hi": (
            "झूठे लोग माया-मोह की दौड़ में लग गए,\n"
            "माणक-देह काट ज़ार-ज़ार रोते रह गए;\n"
            "सच्चे संत सामी निज रूप का सुख पाए—\n"
            "जीत-हार के पार लक्ष्य से लिव जोड़ गए!"
        ),
        "poetic_en": (
            "False crowds sprint behind illusion's empty show,\n"
            "Ruining this ruby clay while bitter teardrops flow.\n"
            "Truthful saints taste quiet joy inside true Being bright—\n"
            "Anchored past both win and loss where peace holds steady light."
        ),
        "explanation_hi": "'जित जीति न हार'—संसार के खेल में जीत भी उतनी ही तनावपूर्ण है जितनी हार; आत्म-लक्ष्य दोनों से पार ले जाता है।",
        "explanation_en": "Winning and losing belong to the same tight game; steady devotion steps completely off the board.",
    },
    {
        "uid": "saami_agyani_be_105",
        "sloka_num": 160,
        "orig_sloka_num": 105,
        "sub_section": "Agyani (Be)",
        "book_page": 158,
        "pdf_page": 173,
        "variants_note": "fn.1 करतबु = होशियारी; fn.2 कसबु = धंधो; fn.3 तमअ; seeing God day & night inside one's heart",
        "lines_dev": [
            "कूड़ा करे करतबु, ॾेखारे सभु ॾींहन,",
            "अॻियों अजीबनि जी, छुपे कीन कसबु,",
            "सामी सचारनि खे, कोन्हे लालच सबबु,",
            "रातियूं ॾींहन रबु, ॾिसनि पांहिंजी दिल में।",
        ],
        "lines_roman": [
            "kūṛā kare karatabu, ɗekhāre sabhu ɗīṁhana,",
            "aɠiyoṁ ajībani jī, chupe kīna kasabu,",
            "sāmī sacārani khe, konhe lālaca sababu,",
            "rātiyūṁ ɗīṁhana rabu, ɗisani pāṁhiṁjī dila meṁ.",
        ],
        "hi": [
            "झूठे लोग दिन भर चालाकी और करतब दिखाते फिरते हैं,",
            "पर सच्चे सिद्धों के सामने कोई भी ढोंगी धंधा छिप नहीं पाता,",
            "सामी कहते हैं, सत्यनिष्ठों को किसी लालच या स्वार्थ का प्रयोजन नहीं—",
            "वे रात-दिन अपने ही दिल के भीतर रब के दर्शन करते हैं!",
        ],
        "en": [
            "Hollow players flaunt clever stunts throughout the day,",
            "Yet no slick trade stays hidden from the truly wise;",
            "Truthful hearts hold zero cause for greed, says Saami—",
            "Beholding God day and night right inside their own hearts.",
        ],
        "poetic_hi": (
            "झूठे दिन-रात चालाकी के करतब दिखाएं,\n"
            "पर सिद्धों के आगे कोई धंधा न छिप पाए;\n"
            "सच्चों को सामी किसी लालच की चाह नहीं—\n"
            "रात-दिन रब को वे निज दिल में लख जाएं!"
        ),
        "poetic_en": (
            "Showmen flash clever stunts across the sunlit square,\n"
            "Yet not one hidden trick fools saints with quiet stare.\n"
            "Truthful hearts keep zero hunger tied to greed—\n"
            "Seeing God right in the chest for every breath they need."
        ),
        "explanation_hi": "चालाकी भीड़ को बहका सकती है पर सच्चे ज्ञानी के आगे नहीं टिकती; निष्काम हृदय रात-दिन अपने भीतर ही रब को देखता है।",
        "explanation_en": "Clever stunts fool crowds but never clear eyes; selfless hearts watch God right inside day and night.",
    },
    {
        "uid": "saami_agyani_be_106",
        "sloka_num": 161,
        "orig_sloka_num": 106,
        "sub_section": "Agyani (Be)",
        "book_page": 159,
        "pdf_page": 174,
        "variants_note": "giving one's hand into the true Guru's palm ('जिनिखे ॾेई हथ, सामी रखियो सतिगुरूअ')",
        "lines_dev": [
            "कूड़ा कथी कथा, ॿुधाइनि ॿियनि खे,",
            "वहनि पाणु वह में, हारी सभु हिमत,",
            "पूरनु जाणिनि पीअ खे, सूरमा समरथ,",
            "जिनिखे ॾेई हथ, सामी रखियो सतिगुरूअ।",
        ],
        "lines_roman": [
            "kūṛā kathī kathā, ɓudhāini ɓiyani khe,",
            "vahani pāṇu vaha meṁ, hārī sabhu himata,",
            "pūranu jāṇini pīa khe, sūramā samaratha,",
            "jinikhe ɗeī hatha, sāmī rakhiyo satigurūa.",
        ],
        "hi": [
            "झूठे लोग कोरी कहानियाँ गढ़कर दूसरों को सुनाते रहते हैं,",
            "पर अपनी सारी हिम्मत हारकर स्वयं ही धारा में बहे चले जाते हैं,",
            "समर्थ शूरवीर तो पूर्ण प्रियतम को प्रत्यक्ष पहचानते हैं—",
            "जिन्हें, सामी कहते हैं, सतगुरु ने अपना हाथ देकर सुरक्षित रख लिया है!",
        ],
        "en": [
            "Hollow speakers weave fine tales for everyone else to hear,",
            "Losing all nerve themselves as the current sweeps them off;",
            "Yet capable heroes recognize the Complete Beloved directly—",
            "Held safe, says Saami, inside the palm of the true Guru.",
        ],
        "poetic_hi": (
            "झूठे कोरी कथा सुनाएं औरों को रोज़,\n"
            "खुद सारी हिम्मत हार धारा में बह जाएं;\n"
            "समर्थ सूरमा पूर्ण पिया को पहचान लें—\n"
            "जिन्हें सतगुरु ने सामी हाथ दे बचा लें!"
        ),
        "poetic_en": (
            "Empty speakers weave smooth stories for the passing throng,\n"
            "Losing heart themselves the moment current pushes strong.\n"
            "Steady heroes recognize the Beloved whole and true—\n"
            "Held securely by the Guru's palm the whole way through."
        ),
        "explanation_hi": "'जिनिखे ॾेई हथ रखियो सतिगुरूअ'—दूसरों को उपदेश देना आसान है, धारा में टिके रहने के लिए सतगुरु का हाथ ज़रूरी है।",
        "explanation_en": "Smooth tales never brace against the flood; holding the Guru's hand keeps the hero upright.",
    },
    {
        "uid": "saami_agyani_be_107",
        "sloka_num": 162,
        "orig_sloka_num": 107,
        "sub_section": "Agyani (Be)",
        "book_page": 159,
        "pdf_page": 174,
        "variants_note": "fn.1 रोज़ीनो = ॾिहाड़ी जी ख़ुराक (daily wage/bread); fn.2 परबीनो = चतुर/होशियार",
        "lines_dev": [
            "कूड़ो कमीनो, सचु सुञाणनि कीनकी,",
            "खाए नितु ख़ुआरी सां, रुली रोज़ीनो,",
            "सामी मिलियो सरूप सां, को परेमी परबीनो,",
            "कती कीरु कीनो, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "kūṛo kamīno, sacu suñāṇani kīnakī,",
            "khāe nitu khuārī sāṁ, rulī rozīno,",
            "sāmī miliyo sarūpa sāṁ, ko paremī parabīno,",
            "katī kīru kīno, māṇe mauja mukati jī.",
        ],
        "hi": [
            "झूठा और ओछा व्यक्ति सत्य को बिल्कुल नहीं पहचानता,",
            "भटक-रुलकर वह अपमान व बदहाली में रोज़ की रोटी खाता है,",
            "सामी कहते हैं, कोई कुशल प्रेमी ही निज स्वरूप से मिल पाता है—",
            "और सारे बंधन-कील काटकर मुक्ति की आनंद-मौज भोगता है!",
        ],
        "en": [
            "Base deceivers never recognize the living Truth,",
            "Scraping daily bread amid humiliation and straying;",
            "Only some skilled lover meets true Being, says Saami—",
            "Cutting every rusty nail loose to revel in release.",
        ],
        "poetic_hi": (
            "झूठा ओछा सच को ज़रा न जान पाए,\n"
            "ख्वारी में रुलकर रोज़ की रोटी खाए;\n"
            "कोई चतुर प्रेमी सामी निज रूप से मिल गया—\n"
            "सारी गाँठ-कील काट मुक्ति-मौज मनाए!"
        ),
        "poetic_en": (
            "Crooked minds walk past the Truth without a single glance,\n"
            "Eating daily bread in shame left wandering by chance.\n"
            "One skilled lover meets true Form cleanly face to face—\n"
            "Cutting off each spike of fear in freedom's open space."
        ),
        "explanation_hi": "'रुली रोज़ीनो'—जो लालच और छल में रुलकर खाता है उसकी रोटी भी कड़वी होती है; स्वरूप-मिलन सब बंधन काट देता है।",
        "explanation_en": "Bread won through cheating leaves a bitter taste; union with Being cuts every iron nail free.",
    },
    {
        "uid": "saami_agyani_be_108",
        "sloka_num": 163,
        "orig_sloka_num": 108,
        "sub_section": "Agyani (Be)",
        "book_page": 159,
        "pdf_page": 174,
        "variants_note": "paired with #101; truthful ones steeped in the hue of pure perfected Being",
        "lines_dev": [
            "कूड़नि ॻालह कही, मनिनि कूरु कलप जी,",
            "मरनि माया मोह में, पुंहिंजो पाणु बही,",
            "सचारनि सामी चए, समुझी ॻालह सची,",
            "रहिया रंगि रची, सुत सिध सरूप जी।",
        ],
        "lines_roman": [
            "kūṛani ɠālaha kahī, manini kūru kalapa jī,",
            "marani māyā moha meṁ, puṁhiṁjo pāṇu bahī,",
            "sacārani sāmī cae, samujhī ɠālaha sacī,",
            "rahiyā raṁgi racī, suta sidha sarūpa jī.",
        ],
        "hi": [
            "झूठे लोग कोरी कल्पना के असत्य वचनों को ही सच मान लेते हैं,",
            "माया और मोह में स्वयं को खोते-बहते वे मर जाते हैं,",
            "सामी कहते हैं, जबकि सत्यनिष्ठों ने असली बात को ठीक समझ लिया—",
            "और वे शुद्ध सिद्ध स्वरूप के रंग में सदा रँगे रहते हैं!",
        ],
        "en": [
            "False hearts accept hollow tales spun from fantasy,",
            "Swept away inside Maya and clinging until death;",
            "Yet truthful souls grasped the genuine word, says Saami—",
            "Remaining steeped forever in pure, perfected Being's hue!",
        ],
        "poetic_hi": (
            "झूठों ने कल्पना की झूठी बात मान ली,\n"
            "माया-मोह में बह खुद की सुध गँवा ली;\n"
            "सच्चों ने सामी असली बात ठीक बूझ ली—\n"
            "शुद्ध सिद्ध रूप के रंग में सदा रँग ली!"
        ),
        "poetic_en": (
            "Hollow folk take invented lies for living gospel true,\n"
            "Swept out down attachment's tide until their breath is through.\n"
            "Truthful hearts grasped honest words, luminous and whole—\n"
            "Dyed forever in the hue of pure perfected Soul."
        ),
        "explanation_hi": "'समुझी ॻालह सची'—कल्पना की बातें सुनकर बहने और एक सच्ची बात समझकर उसमें रँग जाने के बीच ही अज्ञानी और संत का अंतर है।",
        "explanation_en": "One single understood truth outweighs a library of fantasy—staining the heart permanently in Being's hue.",
    },
]
