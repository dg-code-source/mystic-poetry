#!/usr/bin/env python3
"""Batch 5.4j: Agyani (Be) #109-126 (san_0570.pdf pp.175-180, book pp.160-165).

Chapter sloka_num: 164..181 (orig_sloka_num: 109..126 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "सौ सुनार की एक लोहार की, खिला कमल और सर्व-दिश दर्शन (भाग 1, अलिफ़ 1–55 व बे 1–126)",
    "theme_en": "Goldsmith and Blacksmith, Blooming Lotus and All-Directional Sight (Alif #1–55 & Be #1–126)",
    "source_ref": "san_0570 Part 1, book pp. 105–165 (PDF pp. 120–180), Agyani (Alif #1–55, Be #1–126)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_109",
        "sloka_num": 164,
        "orig_sloka_num": 109,
        "sub_section": "Agyani (Be)",
        "book_page": 160,
        "pdf_page": 175,
        "variants_note": "reaching carefree poise ('फ़िकुर मों लाफ़िकरु') past non-dual essence",
        "lines_dev": [
            "कूड़नि खे क़दर, कोन्हे माणक देह जो,",
            "पवनि भव सागर में, थी आधीनि अलरु,",
            "सचारनि सोधी लधो, फ़िकुर मों लाफ़िकरु,",
            "ऐन अभेद अफ़रु, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "kūṛani khe qadara, konhe māṇaka deha jo,",
            "pavani bhava sāgara meṁ, thī ādhīna alaru,",
            "sacārani sodhī ladho, phikura moṁ lāphikaru,",
            "aina abheda apharu, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "झूठे लोगों को इस माणक जैसी अमूल्य देह की कोई क़दर नहीं होती,",
            "परवश और स्तब्ध होकर वे भवसागर में गिर पड़ते हैं,",
            "जबकि सत्यनिष्ठ साधकों ने खोजकर चिंता के बीच ही निश्चिंतता पा ली—",
            "और उस अखंड अभेद तत्त्व में, सामी कहते हैं, वे शांत समता में टिकते हैं।",
        ],
        "en": [
            "Hollow folk hold zero value for this priceless ruby body,",
            "Helpless and bewildered, they tumble into the world-sea;",
            "Yet truthful seekers searched inside worry itself and found carefreeness—",
            "Abiding steady in indivisible Being, says Saami, inside calm poise.",
        ],
        "poetic_hi": (
            "झूठों को इस माणक-देह की कोई क़दर नहीं,\n"
            "परवश हैरान हो भवसागर में गिरें यहीं;\n"
            "सच्चों ने खोज फ़िक्र भीतर बे-फ़िक्री पाई—\n"
            "अभेद अखंड हो सामी शांति में रहें वहीं!"
        ),
        "poetic_en": (
            "False souls keep no reverence for this ruby human clay,\n"
            "Helpless and stunned, they tumble straight into the ocean spray.\n"
            "Truthful seekers searched through care and pulled up carefreeness—\n"
            "Resting calm inside unsplit Being, peaceful and blest."
        ),
        "explanation_hi": "'फ़िकुर मों लाफ़िकरु'—विचार ही जब गहरा हो जाता है तो सारी फ़िक्रें झड़ जाती हैं और परम निश्चिंतता हाथ लगती है।",
        "explanation_en": "Deep, honest reflection turns worry straight inside out into effortless carefreeness.",
    },
    {
        "uid": "saami_agyani_be_110",
        "sloka_num": 165,
        "orig_sloka_num": 110,
        "sub_section": "Agyani (Be)",
        "book_page": 160,
        "pdf_page": 175,
        "variants_note": "paired with #113; Beloved stays close by truthful ones enjoying distant clear vision",
        "lines_dev": [
            "कूड़नि जो कलिआणु, थिए न समता सचु री,",
            "लोड़े सभि साधन करनि, मारिनि पुंहिंजो पाणु,",
            "सामी सचारनि सां, सदा साजनु साणु,",
            "पाई पदु निरबाणु, माणिनि दूर दरस जी।",
        ],
        "lines_roman": [
            "kūṛani jo kaliāṇu, thie na samatā sacu rī,",
            "loṛe sabhi sādhana karani, mārini puṁhiṁjo pāṇu,",
            "sāmī sacārani sāṁ, sadā sājanu sāṇu,",
            "pāī padu nirabāṇu, māṇini dūra darasa jī.",
        ],
        "hi": [
            "समता और सत्य के बिना झूठे लोगों का कल्याण कभी नहीं होता,",
            "चाहे खोज-खोजकर सारे साधन कर लें, वे केवल अपने आप को थका-मार लेते हैं,",
            "सामी कहते हैं, जबकि सत्यनिष्ठों के संग प्रियतम सदा ही मौजूद रहते हैं—",
            "निर्वाण-पद पाकर वे निर्मल दूर-दर्शन का आनंद भोगते हैं।",
        ],
        "en": [
            "Without evenness and Truth, false folk never find well-being,",
            "Trying every drill around, they only wear themselves down;",
            "Meanwhile the Beloved stays ever beside truthful hearts, says Saami—",
            "Reaching Nirvana's state to enjoy clear, boundless vision.",
        ],
        "poetic_hi": (
            "समता और सच बिना झूठों का भला न होए,\n"
            "खोज-खोज सौ साधन करें, बस खुद को खोए;\n"
            "सच्चों के संग सामी सदा साजन रहे—\n"
            "निर्वाण पद पा दूर-दर्शन में आनंद पाए!"
        ),
        "poetic_en": (
            "Lacking evenness and Truth, false paths stay bare of peace,\n"
            "Straining through a hundred drills that only bruise and crease.\n"
            "Right beside the truthful, the Beloved always stands—\n"
            "Nirvana won, clear vision unfolds across wide lands."
        ),
        "explanation_hi": "'सदा साजनु साणु'—कठोर साधना से स्वयं को पीड़ा देना व्यर्थ है जब सत्य और समता के साथ प्रियतम पहले से साथ खड़े हैं।",
        "explanation_en": "Self-torment misses what honesty receives effortlessly: the Beloved right at your side.",
    },
    {
        "uid": "saami_agyani_be_111",
        "sloka_num": 166,
        "orig_sloka_num": 111,
        "sub_section": "Agyani (Be)",
        "book_page": 160,
        "pdf_page": 175,
        "variants_note": "ICONIC proverb! 'सोनारको सउ, लोहर जो धकु हिकड़ो' (100 goldsmith taps vs 1 blacksmith blow); fn.1 करतवा = फ़र्ज़",
        "lines_dev": [
            "कूड़नि खे करतवा, वेदन चयो विध सां,",
            "सामी सचारनि जो, सुत पाकु पदवा,",
            "पूरनु ॾिसनि पीअ खे, मेटी भोलो भवा,",
            "सोनारको सउ, लोहर जो धकु हिकड़ो।",
        ],
        "lines_roman": [
            "kūṛani khe karatavā, vedana cayo vidha sāṁ,",
            "sāmī sacārani jo, suta pāku padavā,",
            "pūranu ɗisani pīa khe, meṭī bholo bhavā,",
            "sonārako sau, lohara jo dhaku hikaṛo.",
        ],
        "hi": [
            "झूठों के लिए वेदों ने विधिपूर्वक अनेक कर्तव्य और नियम बताए,",
            "सामी कहते हैं, जबकि सत्यनिष्ठों का पद स्वयं ही शुद्ध और पवित्र है,",
            "भ्रम-भुलावा मिटाकर वे पूर्ण प्रियतम का सीधा दर्शन करते हैं—",
            "ठीक जैसे सौ सुनार की हल्की चोटों के बराबर एक ही लोहार का घन होता है!",
        ],
        "en": [
            "For straying minds, the Vedas laid out detailed rules and chores,",
            "Yet truthful hearts hold a spotless, direct station, says Saami;",
            "Clearing away confusion, they behold the Complete Beloved—",
            "Like one single blacksmith's strike matching a hundred goldsmith taps!",
        ],
        "poetic_hi": (
            "झूठों हित वेदों ने सौ नियम-फ़र्ज़ बताए,\n"
            "सच्चों का पद सामी सदा शुद्ध-पाक रहे;\n"
            "भ्रम मिटाकर वे पूर्ण पिया को देख लें—\n"
            "सौ सुनार की चोट, बस एक लोहार की होए!"
        ),
        "poetic_en": (
            "For crooked minds, scriptures stack rule upon neat rule,\n"
            "While truthful hearts hold spotless grace direct and cool.\n"
            "Clearing doubt, they see the Complete Beloved stand—\n"
            "A hundred goldsmith taps undone by one strong blacksmith hand!"
        ),
        "explanation_hi": "'सोनारको सउ, लोहर जो धकु हिकड़ो'—जन-जीवन की कालजयी कहावत! सौ छोटे अनुष्ठानों पर एक सच्ची, प्रत्यक्ष चोट भारी पड़ती है।",
        "explanation_en": "A famous folk proverb turned spiritual maxim: one honest decisive blow outperforms a hundred tiny ritual taps.",
    },
    {
        "uid": "saami_agyani_be_112",
        "sloka_num": 167,
        "orig_sloka_num": 112,
        "sub_section": "Agyani (Be)",
        "book_page": 161,
        "pdf_page": 176,
        "variants_note": "fn.1 पोशा पोश = हलचल/आबादी/शाहुकारी; faultless lovers rising past worldly bustle",
        "lines_dev": [
            "कूड़ी पोशा पोश, मूरख कनि मरम री,",
            "रहनि माया मद में, सदाईं बेहोश,",
            "सामी माणिनि सांति सुख, के नीही निरदोष,",
            "लंघी भॻी कोश, चढ़िया चेतन चित ले।",
        ],
        "lines_roman": [
            "kūṛī pośā pośa, mūrakha kani marama rī,",
            "rahani māyā mada meṁ, sadāīṁ behośa,",
            "sāmī māṇini sāṁti sukha, ke nīhī niradoṣa,",
            "laṁghī bhaɠī kośa, caṛhiyā cetana cita le.",
        ],
        "hi": [
            "मर्म के बिना मूर्ख झूठी चहल-पहल और तड़क-भड़क में लगे रहते हैं,",
            "माया के नशे में वे सदा बेहोश पड़े रहते हैं,",
            "सामी कहते हैं, जबकि कुछ निर्दोष प्रेमी शांत सुख का आनंद भोगते हैं—",
            "वे कोसों के बंधन लाँघकर चेतन चित्त के शिखर पर जा चढ़े हैं!",
        ],
        "en": [
            "Insight-less fools chase hollow pomp and glittering bustle,",
            "Staying forever drugged inside illusion's stupor;",
            "Meanwhile faultless lovers savor serene peace, says Saami—",
            "Breaking miles of barriers to climb waking awareness.",
        ],
        "poetic_hi": (
            "बिन मर्म मूर्ख झूठी तड़क-भड़क में पड़े,\n"
            "माया के नशे में सदा बेसुध-बेहोश रहे;\n"
            "निर्दोष प्रेमी सामी शांत सुख भोगते हैं—\n"
            "कोसों के घेरे तोड़ चेतन शिखर चढ़े!"
        ),
        "poetic_en": (
            "Clueless fools chase gilded glitter and loud parade,\n"
            "Stumbling drowsy inside Maya's dizzying shade.\n"
            "Faultless lovers drink calm peace, unhurried, whole, and free—\n"
            "Leaping miles of barriers to waking clarity."
        ),
        "explanation_hi": "'सदाईं बेहोश'—तड़क-भड़क की भीड़ जगाती नहीं, और गहरा नशा पिलाती है; निर्दोष प्रेम उसे लाँघकर चेतन में स्थिर हो जाता है।",
        "explanation_en": "Glitter keeps minds drugged; faultless love climbs straight past the noise into clear waking.",
    },
    {
        "uid": "saami_agyani_be_113",
        "sloka_num": 168,
        "orig_sloka_num": 113,
        "sub_section": "Agyani (Be)",
        "book_page": 161,
        "pdf_page": 176,
        "variants_note": "paired with #110; culminates in effortless bliss ('सहजु सुखु')",
        "lines_dev": [
            "कूड़नि जो कलिआणु, थिए न समता सचु री,",
            "लोड़े सभि साधन करनि, मारिनि पुंहिंजो पाणु,",
            "सदा सचारनि जी, सजनु रहे साणु,",
            "पाई पदु निरबाणु, सामी माणिनि सहजु सुखु।",
        ],
        "lines_roman": [
            "kūṛani jo kaliāṇu, thie na samatā sacu rī,",
            "loṛe sabhi sādhana karani, mārini puṁhiṁjo pāṇu,",
            "sadā sacārani jī, sajanu rahe sāṇu,",
            "pāī padu nirabāṇu, sāmī māṇini sahaju sukhu.",
        ],
        "hi": [
            "समता और सत्य के बिना झूठे लोगों का कभी भला नहीं होता,",
            "सारे उपाय और साधना खोजते हुए वे स्वयं को ही कष्ट दे डालते हैं,",
            "जबकि सत्यनिष्ठों के साथ उनका प्रियतम सदा ही टिका रहता है—",
            "निर्वाण-पद पाकर, सामी कहते हैं, वे सहज आनंद भोगते हैं।",
        ],
        "en": [
            "Hollow folk never find good apart from evenness and Truth,",
            "Searching through every exercise, they only bruise themselves;",
            "Meanwhile the Beloved abides always beside honest souls—",
            "Attaining Nirvana's state, says Saami, they savor effortless bliss.",
        ],
        "poetic_hi": (
            "समता-सच बिना झूठों का कल्याण नहीं,\n"
            "खोज सौ साधन करें बस खुद को दुखाएं वहीं;\n"
            "सच्चों के संग सदा साजन टिका रहे—\n"
            "निर्वाण पा सामी सहज सुख भोगें वहीं!"
        ),
        "poetic_en": (
            "Peace never visits falsehood lacking poise and honesty,\n"
            "Striving down a hundred roads only bruises body and knee.\n"
            "Beside the truthful, the Beloved dwells constant and near—\n"
            "Nirvana reached, spontaneous bliss blooms right here."
        ),
        "explanation_hi": "'माणिनि सहजु सुखु'—असली मुक्ति में तनाव नहीं; वह सत्य और समता के साथ उगने वाला सहज सुख है।",
        "explanation_en": "Effortless joy ('sahaju sukhu') stays far gentler and deeper than tense spiritual straining.",
    },
    {
        "uid": "saami_agyani_be_114",
        "sloka_num": 169,
        "orig_sloka_num": 114,
        "sub_section": "Agyani (Be)",
        "book_page": 161,
        "pdf_page": 176,
        "variants_note": "vivid tearful longing of separation melting into boundless window of the Self",
        "lines_dev": [
            "भोलो पियो भारी, जुदाईअ जो जॻ में,",
            "तपी तंहिंजी ताव सां, नैंणन नीर सारी,",
            "सामी विधो सम थी, को विरलो विचारी,",
            "बेहद जी बारी, पती ॾिनो पाण खे।",
        ],
        "lines_roman": [
            "bholo piyo bhārī, judāīa jo jaɠa meṁ,",
            "tapī taṁhiṁjī tāva sāṁ, naiṁnana nīra sārī,",
            "sāmī vidho sama thī, ko viralo vicārī,",
            "behada jī bārī, patī ɗino pāṇa khe.",
        ],
        "hi": [
            "जगत में वियोग और जुदाई का बड़ा भारी भुलावा पड़ा हुआ है,",
            "उसकी आँच में तपकर लोग आँखों से आँसू बहाते रहते हैं,",
            "सामी कहते हैं, कोई विरला विचारवान ही समभाव में स्थित हो पाता है—",
            "और उसने असीम की खिड़की खोलकर स्वयं को उसी के हवाले कर दिया!",
        ],
        "en": [
            "A heavy misunderstanding of separation gripped the world,",
            "Scorched by its heat, eyes pour down streams of tears;",
            "Only one rare thinker grew steady and even, says Saami—",
            "Opening the boundless window to recognize his own Self!",
        ],
        "poetic_hi": (
            "जुदाई का भारी भुलावा जग पर पड़ गया,\n"
            "उसकी आँच में तप नैनों से नीर बह गया;\n"
            "कोई विरला विचारी सामी सम हो ठहर सका—\n"
            "बेहद की खिड़की खोल आपे को पा गया!"
        ),
        "poetic_en": (
            "A heavy cloud of parting cast its shadow on the earth,\n"
            "Scorching eyes to shed hot tears through every passing birth.\n"
            "One quiet thinker steadied poise beyond the shifting haze—\n"
            "Opening the boundless window onto his own Self's gaze."
        ),
        "explanation_hi": "'जुदाईअ जो भोलो'—वियोग की पीड़ा भी एक भ्रम से पैदा होती है; समता की खिड़की खुलते ही असीम आपा सामने होता है।",
        "explanation_en": "Even the pang of parting softens once the window on the Boundless opens inside poise.",
    },
    {
        "uid": "saami_agyani_be_115",
        "sloka_num": 170,
        "orig_sloka_num": 115,
        "sub_section": "Agyani (Be)",
        "book_page": 162,
        "pdf_page": 177,
        "variants_note": "fn.1 भवजॻुआ = भजंदड़; fn.2 बंद सतुआ = परी क़ती कंदड़; fn.3 पतूअ = एक क़िस्म का ऊनी कपड़ा (coarse wool)",
        "lines_dev": [
            "भुली भवजॻुआ, पवनि भव सागर में,",
            "कनियूं नितु कपट जो, सामी साणु ततुआ,",
            "खेप खटी घरि आइयो, को परेमी बंद सतुआ,",
            "लोई शाल पतूअ, जाणी अनीत अन जी।",
        ],
        "lines_roman": [
            "bhulī bhavajaɠuā, pavani bhava sāgara meṁ,",
            "kaniyūṁ nitu kapaṭa jo, sāmī sāṇu tatuā,",
            "khepa khaṭī ghari āiyo, ko paremī baṁda satuā,",
            "loī śāla patūa, jāṇī anīta ana jī.",
        ],
        "hi": [
            "भ्रम में भटकते संसारी जन भवसागर में जा गिरते हैं,",
            "सामी कहते हैं, वे रोज़ कपट और छल का बोझ अपने कंधों पर ढोते हैं,",
            "कोई सच्चा और दृढ़ प्रेमी ही जीवन की सच्ची कमाई करके घर लौटता है—",
            "और उस अद्वैत परम तत्त्व को पहचानकर ऊनी चादर की भाँति अहं को झाड़ देता है!",
        ],
        "en": [
            "Straying worldly runners drop straight into the world-sea,",
            "Hauling deceit's daily bundle on their shoulders, says Saami;",
            "Only one truthful lover brings home real cargo to the door—",
            "Recognizing the undivided One like shedding a coarse wool wrap!",
        ],
        "poetic_hi": (
            "भूले संसारी भवसागर के बीच गिरे,\n"
            "सामी! रोज़ कपट का बोझ कंधे ढोते फिरे;\n"
            "कोई सच्चा प्रेमी ही असल खेप घर लाया—\n"
            "लोई-शाल झाड़ अद्वैत तत्त्व को जान फिरे!"
        ),
        "poetic_en": (
            "Fleeing blindly, worldlings drop beneath the ocean swell,\n"
            "Carrying deceit's pack each day down every street they tread.\n"
            "One true lover brings real cargo safely home to rest—\n"
            "Slipping off coarse wool to know the Undivided blest."
        ),
        "explanation_hi": "'खेप खटी घरि आइयो'—मनुष्य-जन्म एक व्यापारिक फेरी है; कपट का बोझ छोड़कर सच्चा सौदा घर लाना ही असली सफलता है।",
        "explanation_en": "Life is one trading voyage: drop deceit's load and carry home the undivided cargo.",
    },
    {
        "uid": "saami_agyani_be_116",
        "sloka_num": 171,
        "orig_sloka_num": 116,
        "sub_section": "Agyani (Be)",
        "book_page": 162,
        "pdf_page": 177,
        "variants_note": "wall of ignorance vs direct boundless vision inside waking consciousness",
        "lines_dev": [
            "भारी लॻी भित, अविद्या जी अंधनि खे,",
            "ॿनी ॾेई पाण खे, करिनि कोटि कशत,",
            "सामी सुजाॻनि जी, चित में चेतन चित,",
            "ऐन अभेद अमित, माणिनि दूर दरस जी।",
        ],
        "lines_roman": [
            "bhārī laɠī bhita, avidyā jī aṁdhani khe,",
            "ɓanī ɗeī pāṇa khe, karini koṭi kaśata,",
            "sāmī sujāɠani jī, cita meṁ cetana cita,",
            "aina abheda amita, māṇini dūra darasa jī.",
        ],
        "hi": [
            "अंधों के सामने अविद्या की बड़ी भारी दीवार खड़ी हो गई है,",
            "स्वयं को बाँधकर वे करोड़ों कष्ट और यातनाएँ सहते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों के चित्त में शुद्ध चेतन की ही चेतना रहती है—",
            "और उस असीम अभेद सत्य में वे प्रत्यक्ष दूर-दर्शन का आनंद लेते हैं।",
        ],
        "en": [
            "A towering wall of ignorance blocks off sightless eyes,",
            "Tying themselves up, they endure crores of hardships;",
            "Yet awakened minds shine pure waking consciousness, says Saami—",
            "Enjoying clear far-reaching vision of the boundless Undivided.",
        ],
        "poetic_hi": (
            "अविद्या की भारी दीवार अंधों आगे खड़ी,\n"
            "खुद को बाँध करोड़ों कष्ट सहते पड़ी;\n"
            "जाग्रत जनों के सामी चित्त में चेतन जगा—\n"
            "असीम अभेद रूप का दर्शन पाती रही!"
        ),
        "poetic_en": (
            "A thick wall of unknowing stands tall before blind eyes,\n"
            "Tying wrists to suffer crores of bitter cries.\n"
            "Awake ones carry pure awareness bright inside the breast—\n"
            "Seeing boundless unsplit Truth clear from east to west."
        ),
        "explanation_hi": "'चित में चेतन चित'—अविद्या की दीवार किसी ईंट से नहीं बनी; चेतन को चेतन में देखते ही वह ढह जाती है।",
        "explanation_en": "No brick built ignorance's wall; pure awareness seeing itself clears the view completely.",
    },
    {
        "uid": "saami_agyani_be_117",
        "sloka_num": 172,
        "orig_sloka_num": 117,
        "sub_section": "Agyani (Be)",
        "book_page": 162,
        "pdf_page": 177,
        "variants_note": "shedding false greed & gossip ('लालच लवारी') upon union with true Being",
        "lines_dev": [
            "भरमु मथियो भारी, जुदाईअ जो जॻ में,",
            "जनमन मरण जीअ सभि, बझी देह धारी,",
            "सामी मिलियो सरूप सां, को आतम अधिकारी,",
            "लालच लवारी, जाॻी जंहिं अंदर जी।",
        ],
        "lines_roman": [
            "bharamu mathiyo bhārī, judāīa jo jaɠa meṁ,",
            "janamana maraṇa jīa sabhi, bajhī deha dhārī,",
            "sāmī miliyo sarūpa sāṁ, ko ātama adhikārī,",
            "lālaca lavārī, jāɠī jaṁhiṁ aṁdara jī.",
        ],
        "hi": [
            "जगत में जुदाई का बड़ा भारी भ्रम मथा-फैला हुआ है,",
            "देह धारण करके सब जीव जन्म-मरण में बँध जाते हैं,",
            "सामी कहते हैं, कोई आत्म-अधिकारी ही अपने निज स्वरूप से मिल सका—",
            "जिसके जागते ही भीतर के सारे लालच और झूठी बकवास शांत हो गए।",
        ],
        "en": [
            "Heavy illusion of parting keeps churning across the world,",
            "Tying embodied creatures down in birth and death;",
            "Only one fit heir of the Self met true Being, says Saami—",
            "Quieting every trace of greed and idle chatter at awakening.",
        ],
        "poetic_hi": (
            "जग में जुदाई का भारी भ्रम फैला है,\n"
            "देह धर सब जीव जनम-मरण बंधा है;\n"
            "कोई आतम-अधिकारी सामी रूप से मिल गया—\n"
            "भीतर का लालच-लवारी जागकर मिटा है!"
        ),
        "poetic_en": (
            "Heavy mist of separation swirls across the globe,\n"
            "Binding every creature wearing flesh's robe.\n"
            "One true heir of Being came home inside the heart—\n"
            "Dropping greed and hollow talk as morning tore apart."
        ),
        "explanation_hi": "'लालच लवारी'—सच्चे आत्म-साक्षात्कार का व्यावहारिक प्रमाण यही है कि भीतर का लोभ और व्यर्थ बकबक दोनों शांत हो जाते हैं।",
        "explanation_en": "Real awakening shows up plainly indoors: greed and empty gossip quietly stop.",
    },
    {
        "uid": "saami_agyani_be_118",
        "sloka_num": 173,
        "orig_sloka_num": 118,
        "sub_section": "Agyani (Be)",
        "book_page": 163,
        "pdf_page": 178,
        "variants_note": "fn.1 लतकी = जोश खाई (joyful fervor); shattering the clay pot of clinging",
        "lines_dev": [
            "भरम मंझि भटकी, मूरख मुआ कीतरा,",
            "सति जाणी संसार खे, अंधा पिया अटकी,",
            "परखी भॻी कंहिं पाॻवान, ममता जी मटकी,",
            "लतकी मंझि लतकी, सामी रहियो सरूप जी।",
        ],
        "lines_roman": [
            "bharama maṁjhi bhaṭakī, mūrakha muā kītarā,",
            "sati jāṇī saṁsāra khe, aṁdhā piyā aṭakī,",
            "parakhī bhaɠī kaṁhiṁ pāɠavāna, mamatā jī maṭakī,",
            "latakī maṁjhi latakī, sāmī rahiyo sarūpa jī.",
        ],
        "hi": [
            "भ्रम के भीतर भटक-भटककर कितने ही मूर्ख मर गए,",
            "संसार को सत्य मानकर अंधे लोग यहीं अटककर रह गए,",
            "किसी भाग्यवान ने परखकर ममता की मटकी को फोड़ डाला—",
            "और, सामी कहते हैं, वह अपने स्वरूप की मस्ती-तरंग में सदा निमग्न रहा!",
        ],
        "en": [
            "Wandering inside error, countless fools slipped to death,",
            "Calling the world real, blind hearts stalled right here;",
            "One blessed seeker tested truth and smashed clinging's clay pot—",
            "Brimming with joyful fervor, says Saami, steeped inside true Being.",
        ],
        "poetic_hi": (
            "भरम में भटक-भटक कितने मूर्ख मर गए,\n"
            "जग को सच मान अंधे यहीं अटक रह गए;\n"
            "किसी बड़भागी ने ममता की मटकी फोड़ दी—\n"
            "सामी! निज रूप के जोश में मस्त रह गए!"
        ),
        "poetic_en": (
            "Lost inside error, how many fools drifted down,\n"
            "Stuck on a passing world like anchors in a town.\n"
            "One blessed soul tested cleanly and cracked clinging's jar—\n"
            "Brimming with Being's joy past every narrow bar."
        ),
        "explanation_hi": "'ममता जी मटकी'—ममता एक कच्चे घड़े जैसी है; फूटते ही बाहर-भीतर सब स्वरूप की आनंद-लहर में भर जाता है।",
        "explanation_en": "Break clinging's fragile jar once, and inner joy overflows freely.",
    },
    {
        "uid": "saami_agyani_be_119",
        "sloka_num": 174,
        "orig_sloka_num": 119,
        "sub_section": "Agyani (Be)",
        "book_page": 163,
        "pdf_page": 178,
        "variants_note": "vivid lotus-blooming image ('कँवलु खुली पियो संगि साध जी')",
        "lines_dev": [
            "भरम मंझि भुली, पिया सभि जीअ जहान जा,",
            "परची ॾिसनि न पांहिंजो, अनीत घरु असली,",
            "को आशिक़ चढ़ियो अच ते, मेटी कलप कुली,",
            "जंहिंजो कँवलु खुली, सामी पियो संगि साध जी।",
        ],
        "lines_roman": [
            "bharama maṁjhi bhulī, piyā sabhi jīa jahāna jā,",
            "paracī ɗisani na pāṁhiṁjo, anīta gharu asalī,",
            "ko āśiqa caṛhiyo aca te, meṭī kalapa kulī,",
            "jaṁhiṁjo kaṁvalu khulī, sāmī piyo saṁgi sādha jī.",
        ],
        "hi": [
            "भ्रम के भीतर भटककर जगत के सारे जीव जा गिरे,",
            "वे अपने अखंड असली घर को पहचानकर देख नहीं पाते,",
            "कोई सच्चा आशिक़ ही सारी कल्पना मिटाकर शिखर पर चढ़ गया—",
            "जिसके हृदय का कमल, सामी कहते हैं, साधु-संगत में खिल उठा!",
        ],
        "en": [
            "Lost in error, every worldly soul tumbled down,",
            "Failing to notice his own primal, undivided true home;",
            "One bold lover cleared every fancy and climbed to the peak—",
            "Whose inner lotus blossomed wide, says Saami, among saints.",
        ],
        "poetic_hi": (
            "भरम में भूल सब जीव जग में गिर पड़े,\n"
            "अपना अखंड असली घर कभी देख न सके;\n"
            "कल्पना मिटा कोई आशिक़ शिखर चढ़ गया—\n"
            "सामी! साधु-संग में जिसका कमल खिल गए!"
        ),
        "poetic_en": (
            "Blindly lost in error, all fell down across the floor,\n"
            "Missing their own timeless house behind the open door.\n"
            "One lover swept all fancy out and climbed onto the peak—\n"
            "His inner lotus blooming wide where humble seekers speak."
        ),
        "explanation_hi": "'कँवलु खुली पियो संगि साध जी'—संतों का साथ कोई उपदेश-कक्षा नहीं, वह सुबह की धूप है जिसमें हृदय-कमल अपने आप खिलता है।",
        "explanation_en": "Holy company works like morning sun: the heart-lotus opens quietly without being pried.",
    },
    {
        "uid": "saami_agyani_be_120",
        "sloka_num": 175,
        "orig_sloka_num": 120,
        "sub_section": "Agyani (Be)",
        "book_page": 163,
        "pdf_page": 178,
        "variants_note": "paired with #119; steady as open sky after erasing imagination",
        "lines_dev": [
            "भरम मंझि भुली, पिया सभेई संसार में,",
            "जनमन मरनि मति री, दसनि काण रुली,",
            "सामी लधो कंहिं सूरमे, अनीत घरु असली,",
            "मेटी कलप कुली, इसथित थियो अकास जान।",
        ],
        "lines_roman": [
            "bharama maṁjhi bhulī, piyā sabheī saṁsāra meṁ,",
            "janamana marani mati rī, dasani kāṇa rulī,",
            "sāmī ladho kaṁhiṁ sūrame, anīta gharu asalī,",
            "meṭī kalapa kulī, isathita thiyo akāsa jāna.",
        ],
        "hi": [
            "भ्रम के बीच भटककर सब लोग संसार में जा गिरे,",
            "समझ के बिना दसों दिशाओं में रुलते हुए जन्मते-मरते रहते हैं,",
            "सामी कहते हैं, किसी शूरवीर ने ही वह अखंड असली घर पा लिया—",
            "और सारी कल्पना मिटाकर वह आकाश की भाँति अचल हो गया!",
        ],
        "en": [
            "Lost in error, everyone fell straight into the world,",
            "Wandering senseless through birth and death across ten directions;",
            "Only one brave hero found the primal undivided home, says Saami—",
            "Erasing every fancy to stand steady like the sky.",
        ],
        "poetic_hi": (
            "भरम में भूल सब संसार के बीच गिरे,\n"
            "बिन मति दसों दिशा रुल जनमते-मरते फिरे;\n"
            "किसी सूरमा ने सामी अखंड असली घर पाया—\n"
            "कल्पना मिटा गगन सा अचल ठहर गए!"
        ),
        "poetic_en": (
            "Swept astray in error, crowds dropped down across the land,\n"
            "Circling birth and death bewildered toward no steady strand.\n"
            "One hero found the timeless house, says Saami, calm and bright—\n"
            "Wiping fancy out to stand unmoved like sky in light."
        ),
        "explanation_hi": "सारी कल्पना मिटते ही अपना असली घर मिल जाता है—न किसी दूरी पर, न किसी कल के इंतज़ार में।",
        "explanation_en": "Erase mental clutter once, and the true home stands right where you are.",
    },
    {
        "uid": "saami_agyani_be_121",
        "sloka_num": 176,
        "orig_sloka_num": 121,
        "sub_section": "Agyani (Be)",
        "book_page": 164,
        "pdf_page": 179,
        "variants_note": "fn.1 गिराही = पकड़ी; fn.2 गिरासे = खाई; imagined Time swallows dualistic minds",
        "lines_dev": [
            "भेद भरमु भासे, जंहिंखे जीअ बिरहम में,",
            "तिंहिंखे कालु कलपित जो, गिराही गिरासे,",
            "साख ॾिनी सामी चए, नीहीअ निरासे,",
            "जंहिंजो पटु पासे, समुझाई कयो सतिगुरूअ।",
        ],
        "lines_roman": [
            "bheda bharamu bhāse, jaṁhiṁkhe jīa birahama meṁ,",
            "tiṁhiṁkhe kālu kalapita jo, girāhī girāse,",
            "sākha ɗinī sāmī cae, nīhīa nirāse,",
            "jaṁhiṁjo paṭu pāse, samujhāī kayo satigurūa.",
        ],
        "hi": [
            "जिसको जीव और ब्रह्म में भेद का भ्रम दिखाई देता रहता है,",
            "उसे कल्पना से रचा हुआ काल पकड़कर निगल जाता है,",
            "सामी कहते हैं, निरालंब प्रेमियों ने यही गवाही दी है—",
            "जिनके आगे का परदा सतगुरु ने समझाकर हटा दिया!",
        ],
        "en": [
            "Whoever still sees division splitting soul from Brahman,",
            "Gets seized and swallowed straight by imagined Time;",
            "Unattached lovers bear clear witness, says Saami—",
            "Whose curtain the true Guru gently explained and lifted away.",
        ],
        "poetic_hi": (
            "जिसे जीव और ब्रह्म में भेद-भरम दिख जाए,\n"
            "उसे कल्पित काल पकड़ तुरंत निगल जाए;\n"
            "निष्काम प्रेमियों ने सामी यही साखी दी—\n"
            "जिसका परदा सतगुरु ने समझा हटा दिया!"
        ),
        "poetic_en": (
            "Whoever still sees cracks dividing self from Brahman whole,\n"
            "Gets caught and swallowed whole by Time imagined in the soul.\n"
            "Detached lovers testify with vision crystal clear—\n"
            "The Guru drew their curtain off by speaking straight and near."
        ),
        "explanation_hi": "'कालु कलपित जो गिरासे'—जीव और ब्रह्म के बीच दिखने वाली दरार ही काल को जन्म देती है; परदा हटते ही दोनों एक हैं।",
        "explanation_en": "Time feeds strictly on the imagined seam between soul and Brahman; lift the veil and it starves.",
    },
    {
        "uid": "saami_agyani_be_122",
        "sloka_num": 177,
        "orig_sloka_num": 122,
        "sub_section": "Agyani (Be)",
        "book_page": 164,
        "pdf_page": 179,
        "variants_note": "ghost of illusion making man and woman dance ('नची नरु नारी')",
        "lines_dev": [
            "भूत लॻो भारी, अण हूंदो अंधनि खे,",
            "देही जाणी पाण खे, नची नरु नारी,",
            "रहनि अलिपु अकास जान, को विरलो विचारी,",
            "सती पदु सारी, सामी मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "bhūta laɠo bhārī, aṇa hūṁdo aṁdhani khe,",
            "dehī jāṇī pāṇa khe, nacī naru nārī,",
            "rahani alipu akāsa jāna, ko viralo vicārī,",
            "satī padu sārī, sāmī miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "अंधों को न होने वाला एक भारी भूत आ लगा है,",
            "स्वयं को केवल देह समझकर स्त्री और पुरुष दोनों नाचते फिरते हैं,",
            "कोई विरला विचारवान ही आकाश की भाँति अलिप्त रहता है—",
            "और सत्य-पद को साधकर, सामी कहते हैं, वह अपने स्वरूप से मिल जाता है।",
        ],
        "en": [
            "A phantom ghost that never existed gripped blind minds hard,",
            "Mistaking flesh for self, both men and women dance about;",
            "Only one rare thinker stands spotless like the sky—",
            "Perfecting the true state, says Saami, united with true Being.",
        ],
        "poetic_hi": (
            "न होने वाला भूत अंधों को खूब लग गया,\n"
            "तन को खुद मान नर-नारी सब नाच गया;\n"
            "कोई विरला विचारी गगन सा अलिप्त रहा—\n"
            "सत्य-पद साध सामी रूप से मिल गया!"
        ),
        "poetic_en": (
            "A heavy ghost that isn't there sits riding blind minds tight,\n"
            "Making men and women dance mistaking flesh for light.\n"
            "One rare thinker stays unstained like open sky above—\n"
            "Resting inside Being whole, united past all shove."
        ),
        "explanation_hi": "देह-अध्यास ही वह काल्पनिक भूत है जो संसार के हर नर-नारी को कठपुतली की तरह नचा रहा है।",
        "explanation_en": "Body-identification is the phantom ghost directing every anxious dance on earth.",
    },
    {
        "uid": "saami_agyani_be_123",
        "sloka_num": 178,
        "orig_sloka_num": 123,
        "sub_section": "Agyani (Be)",
        "book_page": 164,
        "pdf_page": 179,
        "variants_note": "fn.3 ॻारो = रोज़ राड़ो (thorny snare around neck); waking across the whole world",
        "lines_dev": [
            "भूत लॻो भारो, सभ खे भेद भरम जो,",
            "पाई पवनि पाणहीं, ॻिचीअ में ॻारो,",
            "सामी रहे को सूरमो, नभ जान नियारो,",
            "जाॻी जॻु सारो, लिव ॾिनो जंहिं लख में।",
        ],
        "lines_roman": [
            "bhūta laɠo bhāro, sabha khe bheda bharama jo,",
            "pāī pavani pāṇahīṁ, ɠicīa meṁ ɠāro,",
            "sāmī rahe ko sūramo, nabha jāna niyāro,",
            "jāɠī jaɠu sāro, liva ɗino jaṁhiṁ lakha meṁ.",
        ],
        "hi": [
            "भेद और भ्रम का भारी भूत सबको आ लगा है,",
            "वे अपने ही हाथों गले में काँटों का फंदा डालकर गिर पड़ते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही आकाश की भाँति अलग और निर्लिप्त रहता है—",
            "जिसने पूरे जगत के प्रति जागकर अपनी लगन एकमात्र लक्ष्य में जोड़ दी है।",
        ],
        "en": [
            "The heavy ghost of splitting doubt seized everybody around,",
            "Looping thorny snares by hand right round their own necks;",
            "Only one brave hero stays free and wide like sky, says Saami—",
            "Waking past the whole world to fix longing on the goal.",
        ],
        "poetic_hi": (
            "भेद-भरम का भारी भूत सबको लग गया,\n"
            "खुद अपने गले काँटों का फंदा डाल गया;\n"
            "कोई सूरमा सामी नभ सा न्यारा रह गया—\n"
            "सारे जग से जाग लक्ष्य में लिव लगा गया!"
        ),
        "poetic_en": (
            "The heavy phantom of division settled on each chest,\n"
            "Spinning thorny loops by hand across the neck for rest.\n"
            "One hero stays as wide and free as open morning sky—\n"
            "Waking past the crowd to lock his love on target high."
        ),
        "explanation_hi": "'नभ जान नियारो'—जहाँ आकाशवत् आज़ादी है वहाँ भेद का भूत टिक ही नहीं पाता।",
        "explanation_en": "Sky-like spaciousness leaves zero wall for division's phantom to lean against.",
    },
    {
        "uid": "saami_agyani_be_124",
        "sloka_num": 179,
        "orig_sloka_num": 124,
        "sub_section": "Agyani (Be)",
        "book_page": 165,
        "pdf_page": 180,
        "variants_note": "mirrors #24; culminates in erasing clinging & knowing the Complete Beloved",
        "lines_dev": [
            "भोॻिनि भुलाई, विधा जीअ वहण में,",
            "गोता खाअनि ग़ैब जा, कोटि जनम पाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "ममता मिटाई, पूरनु जाणी पीअ खे।",
        ],
        "lines_roman": [
            "bhoɠini bhulāī, vidhā jīa vahaṇa meṁ,",
            "gotā khāani ġaiba jā, koṭi janama pāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "mamatā miṭāī, pūranu jāṇī pīa khe.",
        ],
        "hi": [
            "भोगों ने जीवों को भुलाकर तेज़ धारा में डाल दिया,",
            "करोड़ों जन्म लेकर वे अनदेखे गर्त में गोते खाते रहते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की कृपा-छाया में बच पाया—",
            "जिसने ममता मिटाकर पूर्ण प्रियतम को प्रत्यक्ष जान लिया।",
        ],
        "en": [
            "Pleasures blinded living souls and dropped them in the current,",
            "Taking crores of births to gulp dark plunges again;",
            "Only one brave hero stood safe under a saint's shade, says Saami—",
            "Wiping clinging out to know the Complete Beloved.",
        ],
        "poetic_hi": (
            "भोगों ने भुला जीव धारा में डाल दिए,\n"
            "करोड़ों जनम गोते गहरे खाते ही गए;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "ममता मिटा पूर्ण पिया को पहचान गए!"
        ),
        "poetic_en": (
            "Indulgence steered souls blind right down the swirling river,\n"
            "Gulping plunges through ten million births without a lever.\n"
            "One hero sheltered by a saint erased all clinging's trace—\n"
            "Knowing the Complete Beloved shining face to face."
        ),
        "explanation_hi": "साधु की कृपा-छाया और ममता का मिटना—बस यही दो कदम करोड़ों जन्मों का गोता रोक देते हैं।",
        "explanation_en": "Two steps halt ten million plunges: a saint's shelter and dropping 'mine.'",
    },
    {
        "uid": "saami_agyani_be_125",
        "sloka_num": 180,
        "orig_sloka_num": 125,
        "sub_section": "Agyani (Be)",
        "book_page": 165,
        "pdf_page": 180,
        "variants_note": "dropping possessiveness ('ममतो छॾाई') opens entry into the undivided state",
        "lines_dev": [
            "भोॻिनि भुलाई, विधा जीअ जहान जा,",
            "पाणु पुंहिंजो पाण में, बिना विञाई,",
            "सामी समुझनि कीनकी, कोटि जनम पाई,",
            "ममतो छॾाई, त अचिनि अनीत पद में।",
        ],
        "lines_roman": [
            "bhoɠini bhulāī, vidhā jīa jahāna jā,",
            "pāṇu puṁhiṁjo pāṇa meṁ, binā viñāī,",
            "sāmī samujhani kīnakī, koṭi janama pāī,",
            "mamato chaɗāī, ta acini anīta pada meṁ.",
        ],
        "hi": [
            "भोगों ने जगत के जीवों को भुलाकर भटका दिया,",
            "उन्होंने बिना किसी कारण अपने ही हाथों स्वयं को गँवा दिया,",
            "सामी कहते हैं, करोड़ों जन्म पाकर भी वे ज़रा नहीं समझ पाते—",
            "यदि एक बार ममता छोड़ दें तो तुरंत अद्वैत परम पद में पहुँच जाएं!",
        ],
        "en": [
            "Pleasures blinded the world's souls and knocked them off course,",
            "Needlessly losing themselves right inside themselves;",
            "Even after crores of births they miss the point, says Saami—",
            "Drop possessiveness once, and step straight into the undivided state!",
        ],
        "poetic_hi": (
            "भोगों ने जग के जीवों को भटका डाला,\n"
            "बिन बात खुद को ही इन्होंने गँवा डाला;\n"
            "करोड़ों जनम पाकर भी सामी न समझ पाए—\n"
            "ममता छोड़ दें तो अद्वैत पद मिल पाए!"
        ),
        "poetic_en": (
            "Indulgence drifted every heart off course across the land,\n"
            "Misplacing their own truest Self right in their own hand.\n"
            "Through crores of rounds they barely glimpse how simple it can be:\n"
            "Drop clinging once, and walk right into Unity!"
        ),
        "explanation_hi": "अद्वैत पद कोई दूरस्थ हिमालय नहीं; ममता का एक बार छूटना ही वहाँ प्रवेश है।",
        "explanation_en": "Undivided Being requires no distant trek—just releasing 'mine' once.",
    },
    {
        "uid": "saami_agyani_be_126",
        "sloka_num": 181,
        "orig_sloka_num": 126,
        "sub_section": "Agyani (Be)",
        "book_page": 165,
        "pdf_page": 180,
        "variants_note": "fn.1 मंशा = इच्छा; fn.2 सरव दिसा = सभनी पासनि कां (in every direction)",
        "lines_dev": [
            "बिना विसाह विसा, भुली पिया भरम में,",
            "ॿनी ॾेई पाण खे, कूड़ा कनि क़िसा,",
            "को आशिक़ चढ़ियो अच ते, मेटी मन मंशा,",
            "सामी सरव दिसा, पूरनु ॾिसे पीअ खे।",
        ],
        "lines_roman": [
            "binā visāha visā, bhulī piyā bharama meṁ,",
            "ɓanī ɗeī pāṇa khe, kūṛā kani qisā,",
            "ko āśiqa caṛhiyo aca te, meṭī mana maṁśā,",
            "sāmī sarava disā, pūranu ɗise pīa khe.",
        ],
        "hi": [
            "सच्चे विश्वास और भरोसे के बिना सब भ्रम में भटककर गिर पड़े,",
            "स्वयं को बाँधकर वे झूठे क़िस्से सुनाते रहते हैं,",
            "कोई सच्चा आशिक़ ही मन की इच्छाएँ मिटाकर शिखर पर चढ़ गया—",
            "और, सामी कहते हैं, वह चारों दिशाओं में सर्वत्र पूर्ण प्रियतम को देखता है!",
        ],
        "en": [
            "Devoid of steady trust, they drifted blind into illusion,",
            "Tying themselves up while spinning hollow stories;",
            "Only one true lover erased heart-desires and climbed high—",
            "Seeing the Complete Beloved, says Saami, in every direction!",
        ],
        "poetic_hi": (
            "बिन भरोसे सब भरम में भटक गिर गए,\n"
            "खुद को बाँधकर झूठे क़िस्से सुनाते गए;\n"
            "इच्छा मिटा कोई आशिक़ शिखर चढ़ गया—\n"
            "सामी! हर दिशा में पूर्ण पिया देख गया!"
        ),
        "poetic_en": (
            "Empty of quiet trust, they tumbled blind down shifting floors,\n"
            "Knotting tight chains while spinning tall tales behind closed doors.\n"
            "One lover swept out craving's dust and climbed into clear light—\n"
            "Meeting the Complete Beloved north, south, east, and west in sight!"
        ),
        "explanation_hi": "'सरव दिसा पूरनु ॾिसे पीअ खे'—मन की इच्छाएँ शांत होते ही चारों दिशाएँ प्रियतम के ही मुखमंडल में बदल जाती हैं।",
        "explanation_en": "Clear out mental wishes once, and every compass point shows the Complete Beloved.",
    },
]
