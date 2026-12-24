#!/usr/bin/env python3
"""Batch 5.4c: Agyani (Alif) #40-55 (san_0570.pdf pp.133-138, book pp.118-123).

Closes Agyani (Alif) at 55 authenticated slokas!
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "अज्ञान की नींद, बगुला-हंस विवेक और वेदांत-सार (भाग 1, अलिफ़ 1–55 सम्पूर्ण)",
    "theme_en": "Sleep of Ignorance, Crane-and-Swan Discernment and Vedantic Essence (Alif #1–55 Complete)",
    "source_ref": "san_0570 Part 1, book pp. 105–123 (PDF pp. 120–138), Agyani (Alif) #1–55",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_alif_040",
        "sloka_num": 40,
        "orig_sloka_num": 40,
        "sub_section": "Agyani (Alif)",
        "book_page": 118,
        "pdf_page": 133,
        "variants_note": "fn.1 परवरतना = असलियत छोड़ दूसरा रूप लेना; fn.2 भौरु = विचार; variant 'परवरता (को)'",
        "lines_dev": [
            "परवरतना जो भौरु, खाऔनि पियो हिन जीअ खे,",
            "मोटी कीअं मटी वञे, सामी संसो सौरु,",
            "ॿनी ॾेई पाण खे, मालकु बनियो मजूरु,",
            "ॾिसी निरमलु नूरु, नाना कों निरबाणु थियो।",
        ],
        "lines_roman": [
            "paravaratanā jo bhauru, khāoni piyo hina jīa khe,",
            "moṭī kīaṁ maṭī vañe, sāmī saṁso saurū,",
            "ɓanī ɗeī pāṇa khe, mālaku baniyo majūru,",
            "ɗisī niramalu nūru, nānā koṁ nirabāṇu thiyo.",
        ],
        "hi": [
            "अपना असली स्वरूप छोड़कर बदल जाने के भ्रम ने इस जीव को खा लिया,",
            "सामी कहते हैं, वह शंका और तपन फिर भला कैसे लौटकर मिटे?",
            "अपने आप को बाँधकर यह स्वामी स्वयं ही मज़दूर बन बैठा—",
            "पर निर्मल नूर को देखते ही यह नानात्व से पार निर्वाण हो गया!",
        ],
        "en": [
            "The delusion of trading reality for shifting disguises swallowed this soul,",
            "How then can anxious doubt and sorrow turn back and fade, says Saami?",
            "Tying himself fast, the Sovereign turned into a hired laborer—",
            "Yet seeing the spotless Light, he rose past twoness into Nirvana.",
        ],
        "poetic_hi": (
            "असली रूप भुलाने के भ्रम ने जीव खा लिया,\n"
            "सामी! वह शंका-तपन फिर भला कैसे मिटा?\n"
            "खुद को बाँधकर स्वामी मज़दूर बन बैठा—\n"
            "निर्मल नूर देख द्वैत से पार निर्वाण हुआ!"
        ),
        "poetic_en": (
            "Mistaking shifting masks for home swallowed this living soul,\n"
            "Leaving doubt and burning ache far past self-control.\n"
            "Tying his own wrists, the King became a servant poor—\n"
            "Then one clear flash of spotless Light unlocked Nirvana's door."
        ),
        "explanation_hi": "'मालकु बनियो मजूरु'—जीव कोई पराधीन प्राणी नहीं, स्वयं को बंधा हुआ मान बैठा स्वामी है; निर्मल नूर दिखते ही मज़दूरी छूट जाती है।",
        "explanation_en": "Bondage is the King pretending to be a day-laborer; one glimpse of spotless Light ends the disguise.",
    },
    {
        "uid": "saami_agyani_alif_041",
        "sloka_num": 41,
        "orig_sloka_num": 41,
        "sub_section": "Agyani (Alif)",
        "book_page": 118,
        "pdf_page": 133,
        "variants_note": "fn.3 बझनि = बंधनि; stone worship vs lamp inside the body",
        "lines_dev": [
            "पथर पूजा कनि, दियो न ॾिसनि देह में,",
            "पंडितु जाणी पाण खे, करमिनि मंझि बझनि,",
            "साखां संतन जूं ॿुधी, मरमु न रखनि मनि,",
            "से कीअं रंगि रचनि, सामी सुपिरिनि जी।",
        ],
        "lines_roman": [
            "pathara pūjā kani, diyo na ɗisani deha meṁ,",
            "paṁḍitu jāṇī pāṇa khe, karamini maṁjhi bajhani,",
            "sākhāṁ saṁtana jūṁ ɓudhī, maramu na rakhani mani,",
            "se kīaṁ raṁgi racani, sāmī supirini jī.",
        ],
        "hi": [
            "वे पत्थरों की पूजा करते हैं, पर अपनी ही देह में जलते दीपक को नहीं देखते,",
            "स्वयं को पंडित समझकर वे कर्मकांड के बंधनों में फँस जाते हैं,",
            "संतों की साखियाँ सुनकर भी मन में उसका सच्चा मर्म नहीं रखते—",
            "सामी कहते हैं, फिर भला वे प्रियतम के प्रेम-रंग में कैसे रँगेंगे?",
        ],
        "en": [
            "They worship stone slabs while missing the lamp lit inside the body,",
            "Calling themselves pandits, they stay tied inside ritual deeds;",
            "Hearing the saints' sayings yet keeping zero essence in mind—",
            "How will they ever absorb, says Saami, the Beloved's own hue?",
        ],
        "poetic_hi": (
            "पत्थर पूजे फिरें, पर देह का दीया न देखें,\n"
            "पंडित बन अपने को कर्मों में बाँध बैठें;\n"
            "संतों की साखी सुन मर्म मन में न रखें—\n"
            "सामी! प्रियतम के रंग में वे भला कैसे रँगें?"
        ),
        "poetic_en": (
            "Bowing down to carved rock, blind to the flame inside,\n"
            "Calling themselves scholars while rituals keep them tied.\n"
            "Hearing saints speak living truth yet missing what it means—\n"
            "How can their hearts drink deep the Beloved's radiant sheen?"
        ),
        "explanation_hi": "'पथर पूजा कनि, दियो न ॾिसनि देह में'—कबीर-सदृश दो-टूक वाणी! जब तक भीतर के दीपक से आँख नहीं जुड़ती, बाहरी पूजा केवल कर्म-बंधन है।",
        "explanation_en": "Echoing Kabir's blunt clarity: without seeing the flame lit indoors, outward stone-worship cannot dye the heart.",
    },
    {
        "uid": "saami_agyani_alif_042",
        "sloka_num": 42,
        "orig_sloka_num": 42,
        "sub_section": "Agyani (Alif)",
        "book_page": 118,
        "pdf_page": 133,
        "variants_note": "fn.4 पोथर = धर्म-किताब वाले; fn.5 पिलाली = भूसा कूटने वाले; fn.6 ख़लवत = एकांत",
        "lines_dev": [
            "पोथर पिलाली, कोड़िनि घुमिनि कीतरा,",
            "ॻालिहियूं कनि ज़बान सां, ख़लवत जूं ख़ाली,",
            "जाॻी ॾिसनि कीनकी, ख़ावंदु ख़ियाली,",
            "लउ लउ मंझि लाली, सामी लहनि सरूप जी।",
        ],
        "lines_roman": [
            "pothara pilālī, koṛini ghumini kītarā,",
            "ɠālihiyūṁ kani zabāna sāṁ, khalavata jūṁ khālī,",
            "jāɠī ɗisani kīnakī, khāvaṁdu khiyālī,",
            "lau lau maṁjhi lālī, sāmī lahani sarūpa jī.",
        ],
        "hi": [
            "करोड़ों किताब-ढोते और भूसा कूटते लोग घूमते फिरते हैं,",
            "वे ज़बान से एकांत-साधना की कोरी-खाली बातें बघारते हैं,",
            "पर जागकर विचार-कल्पना से परे के स्वामी को बिल्कुल नहीं देखते—",
            "सामी कहते हैं, निरंतर शांत लय-लगन में ही स्वरूप की दिव्य लाली मिलती है!",
        ],
        "en": [
            "Millions tramp around thumping books and threshing dry straw,",
            "Spinning hollow speeches about solitude off the tip of the tongue;",
            "Never waking to behold the Master behind every thought—",
            "Only quiet absorption, says Saami, reaches the crimson glow of Being.",
        ],
        "poetic_hi": (
            "पोथी ढोते भूसा कूटते करोड़ों घूमे फिरें,\n"
            "ज़बान से बस एकांत की खाली बातें करें;\n"
            "जागकर ख़याल के स्वामी को देख न पाएं—\n"
            "शांत लय में सामी रूप की लाली मिल जाए!"
        ),
        "poetic_en": (
            "Millions strut with heavy tomes threshing empty chaff,\n"
            "Spinning smooth talks on solitude worth half a hollow laugh.\n"
            "Never waking to behold the Master past all thought—\n"
            "Only quiet stillness catches the crimson glow of what is sought."
        ),
        "explanation_hi": "'लउ लउ मंझि लाली'—ज़बान से एकांत का बखान भूसा कूटना है; शांत लगन की निरंतरता में ही स्वरूप की असली चमक उतरती है।",
        "explanation_en": "Chattering about solitude only threshes straw; quiet absorption reveals the warm glow of true Being.",
    },
    {
        "uid": "saami_agyani_alif_043",
        "sloka_num": 43,
        "orig_sloka_num": 43,
        "sub_section": "Agyani (Alif)",
        "book_page": 119,
        "pdf_page": 134,
        "variants_note": "fn.1 दिरिशटांत = मिसाल; variant 'बक बक कनि (गर)'",
        "lines_dev": [
            "चरिया से चइजनि, जे मरमु न रखनि मन में,",
            "ॻालिहियूं वेदन जूं ॿुधी, दरि दरि बक बकनि,",
            "नाना जुगितिनि सां करे, ॾिबि दिरिशटांत ॾिनि,",
            "सामी कीन ॾिसनि, जाॻी जोति सरूप खे।",
        ],
        "lines_roman": [
            "cariyā se caijani, je maramu na rakhani mana meṁ,",
            "ɠālihiyūṁ vedana jūṁ ɓudhī, dari dari baka bakani,",
            "nānā jugitini sāṁ kare, ɗibi dirisaṭāṁta ɗini,",
            "sāmī kīna ɗisani, jāɠī joti sarūpa khe.",
        ],
        "hi": [
            "वे लोग बावले कहे जाते हैं जो मन में सच्चा मर्म नहीं रखते,",
            "वेदों की सुनी-सुनाई बातें दर-दर बकते फिरते हैं,",
            "नाना युक्तियों से बड़े-बड़े सुंदर दृष्टांत और मिसालें देते हैं—",
            "पर, सामी कहते हैं, जागकर कभी निज स्वरूप की ज्योति नहीं देखते!",
        ],
        "en": [
            "Call them truly mad who keep zero insight in the heart,",
            "Babbling secondhand Vedic talk from door to door;",
            "Stringing clever arguments and glittering parables together—",
            "Yet never waking, says Saami, to see the light of true Being.",
        ],
        "poetic_hi": (
            "वे बावले ही जानो जो मर्म मन में न रखें,\n"
            "वेदों की सुन-सुनाकर दर-दर बकबक करें;\n"
            "बड़ी-बड़ी युक्तियों से दिव्य मिसालें दें—\n"
            "पर जागकर सामी रूप की जोत न देख सकें!"
        ),
        "poetic_en": (
            "Count them truly cracked who keep no marrow in their chest,\n"
            "Chattering Vedic quotes at every porch without a rest.\n"
            "Stacking clever logic and bright parables in a row—\n"
            "Yet never waking to behold their own Being's living glow."
        ),
        "explanation_hi": "कितने ही सुंदर दृष्टांत दे लें, बिना जागे वे केवल दरवाज़े-दरवाज़े दोहराई जाने वाली बकवास हैं।",
        "explanation_en": "Even sparkling parables stay hollow noise unless backed by waking sight of the inner flame.",
    },
    {
        "uid": "saami_agyani_alif_044",
        "sloka_num": 44,
        "orig_sloka_num": 44,
        "sub_section": "Agyani (Alif)",
        "book_page": 119,
        "pdf_page": 134,
        "variants_note": "fn.2 मुतसदी = हाजी/मुंशी; fn.3 ॿूड़ा = घास का ढेर; fn.4 दोहनि = ठगनि; fn.5 विसूड़ा = रसी",
        "lines_dev": [
            "कलजुॻ जा कूड़ा, मीर मुतसदी चौधरी,",
            "रातियूं ॾींहान लोभ जा, घर ॿंधनि ॿूड़ा,",
            "विसाही विसाह सां, दोहनि विसूड़ा,",
            "सामी मति मूड़ा, मरणु न जाणनि मन में।",
        ],
        "lines_roman": [
            "kalajuɠa jā kūṛā, mīra mutasadī caudharī,",
            "rātiyūṁ ɗīṁhāna lobha jā, ghara ɓaṁdhani ɓūṛā,",
            "visāhī visāha sāṁ, dohani visūṛā,",
            "sāmī mati mūṛā, maraṇu na jāṇani mana meṁ.",
        ],
        "hi": [
            "कलियुग के झूठे मीर, मुंशी और चौधरी लोग,",
            "रात-दिन लोभ में फँसकर घास-फूस जैसे कच्चे घर बाँधते रहते हैं,",
            "झूठे भरोसे में पड़कर वे छल-कपट की रस्सियाँ खरीदते फिरते हैं—",
            "सामी कहते हैं, वे मूढ़-मति अपने मन में मृत्यु को ज़रा याद नहीं रखते!",
        ],
        "en": [
            "Kaliyuga's hollow chiefs, clerks, and village headmen,",
            "Building flimsy straw houses of greed day and night;",
            "Trading trust to buy up ropes of deceit and trickery—",
            "Dull-witted, says Saami, never remembering death at all.",
        ],
        "poetic_hi": (
            "कलियुग के झूठे मीर-मुंशी-चौधरी लोग,\n"
            "दिन-रात लोभ के फूस के घर बाँधते रहे;\n"
            "भरोसे में ठगी की रस्सियाँ खरीदते गए—\n"
            "सामी! मूढ़ मति मौत को मन से भुला गए!"
        ),
        "poetic_en": (
            "This dark age's hollow lords, accountants, and proud squires,\n"
            "Weaving straw huts out of greed as daylight climbs and tires.\n"
            "Spending trust to purchase twisted ropes of sly deceit—\n"
            "Too dull to see death standing silently across the street."
        ),
        "explanation_hi": "सामी की सामाजिक निर्भीकता! मीर, मुंशी और चौधरी—सत्ता व धन के तीनों स्तंभ—लोभ के घास-फूस वाले कच्चे घर बना रहे हैं और मौत को भूल चुके हैं।",
        "explanation_en": "Fearless social satire: chiefs, clerks, and headmen alike build flimsy straw empires of greed while ignoring mortality.",
    },
    {
        "uid": "saami_agyani_alif_045",
        "sloka_num": 45,
        "orig_sloka_num": 45,
        "sub_section": "Agyani (Alif)",
        "book_page": 119,
        "pdf_page": 134,
        "variants_note": "apparatus variants: 'सुञाणनि (गिया)', 'वेदन (को)'; tying one's own noose vs peeking indoors",
        "lines_dev": [
            "चरिया से चइजनि, जे पाणु सुञाणनि कीनकी,",
            "ॻालिहियूं वेदन जूं ॿुधी, मरमु न रखनि मनि,",
            "पांहिंजी ॻिचीअ पाणहीं, जोड़े सिलह विझनि,",
            "सामी कीन ॾिसनि, झाती पाई घर में।",
        ],
        "lines_roman": [
            "cariyā se caijani, je pāṇu suñāṇani kīnakī,",
            "ɠālihiyūṁ vedana jūṁ ɓudhī, maramu na rakhani mani,",
            "pāṁhiṁjī ɠicīa pāṇahīṁ, joṛe silaha vijhani,",
            "sāmī kīna ɗisani, jhātī pāī ghara meṁ.",
        ],
        "hi": [
            "वे ही वास्तव में बावले हैं जो स्वयं को बिल्कुल नहीं पहचानते,",
            "वेदों की बातें सुनकर भी मन में उसका मर्म नहीं धारते,",
            "अपने ही हाथों अपनी गर्दन में वे फंदा जोड़कर डाल लेते हैं—",
            "और, सामी कहते हैं, एक बार भी अपने घर के भीतर झाँककर नहीं देखते!",
        ],
        "en": [
            "They alone are truly mad who never know themselves,",
            "Hearing Vedic talks while holding zero essence inside;",
            "Fastening their own noose snugly round their own necks—",
            "Never once peeking, says Saami, inside their very own house!",
        ],
        "poetic_hi": (
            "वे ही सच्चे बावले जो खुद को न पहचानें,\n"
            "वेद-चर्चा सुनकर भी मर्म मन में न जानें;\n"
            "अपने हाथों अपने गले फंदा जोड़ डालें—\n"
            "सामी! एक बार घर भीतर झाँक न पाएं!"
        ),
        "poetic_en": (
            "Count those mad who never once discover who they are,\n"
            "Hearing scriptures read aloud yet drifting off afar.\n"
            "Knotting tight the noose by hand around their own bare throat—\n"
            "Never glancing indoors where the quiet truth stays afloat."
        ),
        "explanation_hi": "'झाती पाई घर में'—सारी वेदांत-साधना एक ही झलक से आरंभ होती है: बाहर बोलना रोककर बस एक बार अपने घर के भीतर झाँक लेना।",
        "explanation_en": "All inquiry starts with one simple peek indoors rather than another knot tightened round the throat.",
    },
    {
        "uid": "saami_agyani_alif_046",
        "sloka_num": 46,
        "orig_sloka_num": 46,
        "sub_section": "Agyani (Alif)",
        "book_page": 120,
        "pdf_page": 135,
        "variants_note": "fn.1 दुइत = बियाई (duality); sharp contrast between preaching equality and harboring twoness",
        "lines_dev": [
            "पंडितु पुकारे, सारु ॿुधाई सभु खे,",
            "सामी पांहिंजी मन जी, ममता न मारे,",
            "रखी दुइत अंदर में, समता ॾेखारे,",
            "हैलियो सो हारे, माणक देह अमोल खे।",
        ],
        "lines_roman": [
            "paṁḍitu pukāre, sāru ɓudhāī sabha khe,",
            "sāmī pāṁhiṁjī mana jī, mamatā na māre,",
            "rakhī duita aṁdara meṁ, samatā ɗekhāre,",
            "hailiyo so hāre, māṇaka deha amola khe.",
        ],
        "hi": [
            "पंडित जोर-शोर से सबको सार-तत्त्व सुनाता फिरता है,",
            "पर, सामी कहते हैं, अपने ही मन की ममता को नहीं मारता,",
            "भीतर द्वैत व भेदभाव छिपाकर बाहर समता का दिखावा करता है—",
            "वह व्यर्थ ही इस अमूल्य माणक-देह की बाज़ी हार बैठता है!",
        ],
        "en": [
            "The pandit shouts out the essence for everyone to hear,",
            "Yet never strikes down clinging in his own heart, says Saami;",
            "Hiding duality indoors while staging sameness outside—",
            "Wrecked, he loses the wager of this priceless ruby body!",
        ],
        "poetic_hi": (
            "पंडित चिल्लाकर सबको सार-ज्ञान सुनाता है,\n"
            "पर सामी निज मन की ममता नहीं मिटाता है;\n"
            "भीतर द्वैत छिपा बाहर समता दिखलाता—\n"
            "बेचारा अमोल माणक-देह हार बैठता है!"
        ),
        "poetic_en": (
            "The scholar broadcasts ultimate Truth loud across the hall,\n"
            "Yet never trims possessiveness inside himself at all.\n"
            "Masking inner twoness behind a show of even grace—\n"
            "He squanders this rare ruby body running nowhere's race."
        ),
        "explanation_hi": "कथनी और करनी के बीच की दरार—भीतर 'दुइत' (द्वैत) और बाहर समता का मंच—मनुष्य से यह अनमोल देह छीन लेती है।",
        "explanation_en": "Preaching oneness while nursing division indoors empties this priceless human opportunity.",
    },
    {
        "uid": "saami_agyani_alif_047",
        "sloka_num": 47,
        "orig_sloka_num": 47,
        "sub_section": "Agyani (Alif)",
        "book_page": 120,
        "pdf_page": 135,
        "variants_note": "fn.2 बंध ॻियानी = बँधे/क़ातिल ज्ञानी; fn.3 रस खस = खुशी-दुख; fn.4 अरुझा = उलझे",
        "lines_dev": [
            "पांहिंजे बंध ॻियानी, कूड़ा घुमिनि कीतरा,",
            "ॻालिहियूं कनि ज़बान सां, अनीतु आसानी,",
            "रहनि रस खस लोभ में, अरुझा ईमानी,",
            "जाणनि न फ़ानी, पुतलो पंजनि ततनि जो।",
        ],
        "lines_roman": [
            "pāṁhiṁje baṁdha ɠiyānī, kūṛā ghumini kītarā,",
            "ɠālihiyūṁ kani zabāna sāṁ, anītu āsānī,",
            "rahani rasa khasa lobha meṁ, arujhā īmānī,",
            "jāṇani na phānī, putalo paṁjani tatani jo.",
        ],
        "hi": [
            "अपने ही बंधनों में जकड़े कितने ही झूठे ज्ञानी घूमते फिरते हैं,",
            "ज़बान से बड़े सहज भाव से वे अद्वैत की बातें करते हैं,",
            "पर भीतर से सुख-दुख, लोभ और अहंकार में उलझे पड़े रहते हैं—",
            "और यह तक नहीं जानते कि यह पाँच तत्त्वों का पुतला नश्वर है!",
        ],
        "en": [
            "How many false 'knowers' roam trapped inside their own knots,",
            "Tossing off smooth chatter about the Timeless with ease;",
            "Caught inside pleasure, pain, greed, and stubborn ego—",
            "Forgetting this puppet of five elements quickly fades away.",
        ],
        "poetic_hi": (
            "अपने ही बंधे कितने झूठे ज्ञानी घूमे फिरें,\n"
            "ज़बान से अद्वैत की बातें सहज ही किया करें;\n"
            "सुख-दुख-लोभ-अहं में भीतर उलझे रह जाएं—\n"
            "पाँच तत्त्व का पुतला फ़ानी यह न जान पाएं!"
        ),
        "poetic_en": (
            "Trapped by their own fetters, false sages cruise the street,\n"
            "Rolling talk of Unity smoothly off tongues sweet.\n"
            "Tangled up in cravings, mood, and pride from head to toe—\n"
            "Blind that this five-element puppet turns back into dust below."
        ),
        "explanation_hi": "'पुतलो पंजनि ततनि जो'—जब तक अद्वैत केवल ज़बान पर आसान लगे और देह की नश्वरता का बोध न उतरे, ज्ञानी स्वयं बँधा रहता है।",
        "explanation_en": "Fluent non-dual speech means little while the heart forgets how quickly the five-element body dissolves.",
    },
    {
        "uid": "saami_agyani_alif_048",
        "sloka_num": 48,
        "orig_sloka_num": 48,
        "sub_section": "Agyani (Alif)",
        "book_page": 120,
        "pdf_page": 135,
        "variants_note": "fn.5 कलिकाईं = तेज़ करना; fn.6 पाड़ = हराम का पैसा; fn.7 पाड़ी = हराम पर जीने वाला",
        "lines_dev": [
            "लखिनि लॿाड़ी, ॻालिहियूं कनि अॻम जूं,",
            "सामी कूड़ाई साध थिया, मथो ऐं ॾाढ़ी,",
            "कलिकाईं कपट जी, काती कुहाड़ी,",
            "पाड़ खाई पाड़ी, वाहिया वञनि वह में।",
        ],
        "lines_roman": [
            "lakhini laɓāṛī, ɠālihiyūṁ kani aɠama jūṁ,",
            "sāmī kūṛāī sādha thiyā, matho aiṁ ɗāṛhī,",
            "kalikāīṁ kapaṭa jī, kātī kuhāṛī,",
            "pāṛa khāī pāṛī, vāhiyā vañani vaha meṁ.",
        ],
        "hi": [
            "लाखों लबाड़ी और ढोंगी लोग अगम्य की बड़ी-बड़ी बातें करते हैं,",
            "सामी कहते हैं, सिर मुँड़ाकर और दाढ़ी रखकर झूठे साधु बन बैठते हैं,",
            "भीतर छल-कपट की छुरी और कुल्हाड़ी पर धार तेज़ करते हैं—",
            "और बेईमानी की कमाई खाकर धारा में बहते चले जाते हैं!",
        ],
        "en": [
            "Lakhs of smooth frauds lecture loudly about the Unfathomable,",
            "Shaved pates and long beards playing false saints, says Saami;",
            "Sharpening knives and axes of deceit behind closed doors—",
            "Feeding on dishonest loot, swept straight down the flood.",
        ],
        "poetic_hi": (
            "लाखों लबाड़ी अगम की ऊँची बातें करते,\n"
            "सामी! मूँड़-दाढ़ी बढ़ा झूठे साधु बन जाते;\n"
            "भीतर कपट की छुरी-कुल्हाड़ी धार चढ़ाएं—\n"
            "हराम की कमाई खा धारा में बह जाते!"
        ),
        "poetic_en": (
            "Lakhs of liars spin grand speeches of the Boundless Way,\n"
            "Posing as saints with shaved heads and beards on display.\n"
            "Grinding sharp the knives and axes of deceit out of sight—\n"
            "Gorging tainted wages as the flood sweeps them to night."
        ),
        "explanation_hi": "भक्तिकाल की प्रखरतम फटकारों में एक—दाढ़ी और मुँड़े सिर से नहीं, भीतर छल की कुल्हाड़ी और बेईमानी की कमाई से असली चरित्र परखा जाता है।",
        "explanation_en": "One of Saami's sharpest exposures: beards and shaved scalps hide nothing from dishonest wages and sharpened deceit.",
    },
    {
        "uid": "saami_agyani_alif_049",
        "sloka_num": 49,
        "orig_sloka_num": 49,
        "sub_section": "Agyani (Alif)",
        "book_page": 121,
        "pdf_page": 136,
        "variants_note": "fn.1 बादि बकनि = अजायो बकनि; crisp three-line contrast between accountants & Gurmukhs merged in the Unseen",
        "lines_dev": [
            "लखिनि लेखा कनि, बचाणो को हिकड़ो,",
            "लेखो छॾे अलख में, के गुरमुख ग़रक़ु रहनि,",
            "ॿिया सभि बादि बकनि, सुपने में सामी चए।",
        ],
        "lines_roman": [
            "lakhini lekhā kani, bacāṇo ko hikaṛo,",
            "lekho chaɗe alakha meṁ, ke guramukha ġaraqu rahani,",
            "ɓiyā sabhi bādi bakani, supane meṁ sāmī cae.",
        ],
        "hi": [
            "लाखों लोग जीवन भर लेखे-जोखे बनाते रहते हैं, उनमें कोई एक ही बचता है,",
            "कुछ गुरमुख तो सारा हिसाब छोड़कर अलख में ही लीन-ग़र्क़ रहते हैं—",
            "सामी कहते हैं, बाकी सब तो सपने के बीच ही व्यर्थ बकवास करते रह जाते हैं!",
        ],
        "en": [
            "Lakhs keep tallying accounts; barely one soul comes through safe;",
            "Dropping ledgers altogether, rare Gurmukhs stay drowned in the Unseen—",
            "All the rest, says Saami, keep prattling idly inside a dream.",
        ],
        "poetic_hi": (
            "लाखों लेखा-जोखा गिनें, बचे कोई एक ही,\n"
            "लेखा छोड़ अलख में गुरमुख ग़र्क़ रहें वहीं;\n"
            "बाकी सब तो सामी इस सपने के भीतर—\n"
            "व्यर्थ ही बकबक करते रह जाएं यहीं!"
        ),
        "poetic_en": (
            "Lakhs tally ledgers ceaselessly; scarcely one comes free,\n"
            "While Gurmukhs toss the ledger down to drown in mystery.\n"
            "Every other voice, says Saami, murmurs on in sleep—\n"
            "Babbling empty figures while the night stays dark and deep."
        ),
        "explanation_hi": "'लेखो छॾे अलख में'—जहाँ हिसाब रुकता है, वहीं अलख में डूबना शुरू होता है।",
        "explanation_en": "Putting down the ledger is the very gesture that lets the Gurmukh merge into the Unseen.",
    },
    {
        "uid": "saami_agyani_alif_050",
        "sloka_num": 50,
        "orig_sloka_num": 50,
        "sub_section": "Agyani (Alif)",
        "book_page": 121,
        "pdf_page": 136,
        "variants_note": "vivid royal-palanquin ('चौडोल') culmination upon catching one lover's glance",
        "lines_dev": [
            "सामी कनि सलाह, कूड़ा मिड़ी कीतरा,",
            "लहनि न इश्क़ अमीद री, राम नगर जी राह,",
            "वञी पिए पाण ले, कंहिं नीहीअ जी निगाह,",
            "मेटी चिंता चाह, सो चढ़ियो वञे चौडोल में।",
        ],
        "lines_roman": [
            "sāmī kani salāha, kūṛā miṛī kītarā,",
            "lahani na iśqa amīda rī, rāma nagara jī rāha,",
            "vañī pie pāṇa le, kaṁhiṁ nīhīa jī nigāha,",
            "meṭī ciṁtā cāha, so caṛhiyo vañe cauḍola meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, कितने ही झूठे मिलकर सलाह और योजनाएँ बनाते हैं,",
            "पर सच्चे प्रेम और आस के बिना उन्हें राम-नगर की राह नहीं मिलती,",
            "अंततः जब किसी सच्चे प्रेमी की कृपा-नज़र पड़ जाती है—",
            "तो चिंता और चाह मिटाकर वह आनंद की चौडोल-पालकी में जा चढ़ता है!",
        ],
        "en": [
            "Scores of hollow seekers huddle crafting schemes, says Saami,",
            "Yet miss the road to Ram's city lacking love and longing;",
            "Once some true lover's glance settles gently upon a soul—",
            "Erasing worry and desire, he rides aloft in the royal palanquin!",
        ],
        "poetic_hi": (
            "कितने झूठे मिलकर सामी मंत्रणा किया करें,\n"
            "बिन इश्क़-आस राम-नगर की राह न पा सकें;\n"
            "जब किसी प्रेमी की नज़र उस पर जा पड़ती है—\n"
            "चिंता-चाह मिटा वह चौडोल पर चढ़ चलता है!"
        ),
        "poetic_en": (
            "Hollow planners huddle tightly plotting paths aloud,\n"
            "Missing Ram's own city through their longing-empty cloud.\n"
            "Let one true lover's quiet glance come resting on the heart—\n"
            "Worry vanishes, and joy rides high in its royal cart."
        ),
        "explanation_hi": "'कंहिं नीहीअ जी निगाह'—सारी योजनाएँ धरी रह जाती हैं; एक सच्चे प्रेमी की कृपा-नज़र व्यक्ति को चिंता से सीधे आनंद की पालकी पर बिठा देती है।",
        "explanation_en": "No committee finds Ram's city; one loving glance lifts the seeker straight into the palanquin of peace.",
    },
    {
        "uid": "saami_agyani_alif_051",
        "sloka_num": 51,
        "orig_sloka_num": 51,
        "sub_section": "Agyani (Alif)",
        "book_page": 121,
        "pdf_page": 136,
        "variants_note": "apparatus variants: 'सुक (गिया, गर)', 'अखर भरमिन (को)'; desert of witch Trishna",
        "lines_dev": [
            "मुना सभि मनि, ॻियानी, पंडित, पुस्तकी,",
            "बिना समुझ सरूप जी, कनि अखर अनून परशन,",
            "पाए बिना कमु, तिरिशना ॾाइणि रण,",
            "विरले कंहिं हरजन, सामी सारु सही कियो।",
        ],
        "lines_roman": [
            "munā sabhi mani, ɠiyānī, paṁḍita, pustakī,",
            "binā samujha sarūpa jī, kani akhara anūna paraśana,",
            "pāe binā kamu, tiriśanā ɗāiṇi raṇa,",
            "virale kaṁhiṁ harajana, sāmī sāru sahī kiyo.",
        ],
        "hi": [
            "किताबी ज्ञानी और पंडित सब अपने मन में ही उलझ-थक गए,",
            "स्वरूप की समझ के बिना वे शब्दों के टेढ़े-मेढ़े प्रश्न उठाते रहते हैं,",
            "बिना सार पाए वे तृष्णा रूपी डाइन के सूने रेगिस्तान में भटकते हैं—",
            "सामी कहते हैं, किसी विरले हरिजन ने ही सच्चे सार को ठीक पहचान लिया।",
        ],
        "en": [
            "Bookish sages and pandits all wore down inside their minds,",
            "Throwing tangled word-questions without grasping true Being;",
            "Achieving nothing, they roam the desert of witch Craving—",
            "Only some rare devotee, says Saami, verified the real essence.",
        ],
        "poetic_hi": (
            "किताबी ज्ञानी पंडित सब मन ही में थक गए,\n"
            "बिन समझे रूप, शब्दों के उल्टे प्रश्न किए;\n"
            "बिन सार तृष्णा-डाइन के रेगिस्तान में भटके—\n"
            "किसी विरले हरिजन ने सामी सार जान लिया!"
        ),
        "poetic_en": (
            "Book-bound scholars wore themselves out inside the buzzing head,\n"
            "Quibbling twisted syllables while missing Being's thread.\n"
            "Drifting dry across the wasteland of witch Craving's floor—\n"
            "One rare devotee confirms, says Saami, the living core."
        ),
        "explanation_hi": "'तिरिश्ना ॾाइणि रण'—किताबी प्रश्नों की भूख कभी शांत नहीं होती; वह तृष्णा की डाइन का रेगिस्तान है।",
        "explanation_en": "Empty hair-splitting never quenches thirst—it only stretches Craving's wasteland farther.",
    },
    {
        "uid": "saami_agyani_alif_052",
        "sloka_num": 52,
        "orig_sloka_num": 52,
        "sub_section": "Agyani (Alif)",
        "book_page": 122,
        "pdf_page": 137,
        "variants_note": "fn.1 भानु = सिजु (sun); blind without eyes to the timeless Sun",
        "lines_dev": [
            "बिना ॻियात ॻियानु, कूड़ा कथनि कीतरा,",
            "ॻालिहियूं वेदन जूं ॿुधी, कनि अंदर में अनुमानु,",
            "ॾिसनि कीन अखिनि री, अंधा अनीतु भानु,",
            "सदा रहनि ग़लतानु, सामी माया मोह में।",
        ],
        "lines_roman": [
            "binā ɠiyāta ɠiyānu, kūṛā kathani kītarā,",
            "ɠālihiyūṁ vedana jūṁ ɓudhī, kani aṁdara meṁ anumānu,",
            "ɗisani kīna akhini rī, aṁdhā anītu bhānu,",
            "sadā rahani ġalatānu, sāmī māyā moha meṁ.",
        ],
        "hi": [
            "सच्चे अनुभव-बोध के बिना कितने ही झूठे लोग ज्ञान बघारते हैं,",
            "वेदों की सुनी बातों से वे भीतर केवल अटकलें-अनुमान लगाते हैं,",
            "आँखों के बिना अंधे लोग उस अखंड सूर्य को देख नहीं पाते—",
            "और, सामी कहते हैं, सदा माया और मोह के भ्रम में डूबे रहते हैं।",
        ],
        "en": [
            "Without firsthand knowing, countless frauds preach knowledge,",
            "Hearing Vedic phrases, they spin guesswork indoors;",
            "Sightless, the blind miss the undivided Sun right overhead—",
            "Staying lost forever, says Saami, in Maya and clinging.",
        ],
        "poetic_hi": (
            "बिन अनुभव कितने झूठे ज्ञान बघारते रहते,\n"
            "वेद-बातें सुन अंदर बस अटकलें लगाया करते;\n"
            "बिन आँखों के अंधे अखंड सूरज न देखें—\n"
            "सामी! सदा माया-मोह की भूल में डूबे रहते!"
        ),
        "poetic_en": (
            "Empty of real insight, countless preachers praise the light,\n"
            "Guessing at Vedic verses in private rooms at night.\n"
            "Blind without clear eyes, they miss the Undivided Sun—\n"
            "Lost inside illusion's fog until their days are done."
        ),
        "explanation_hi": "'अनीतु भानु'—अखंड सूर्य आकाश में पूरे तेज से चमक रहा है; केवल अनुमान से नहीं, आँखें खोलकर ही वह दिखाई देगा।",
        "explanation_en": "The Undivided Sun shines at full noon; guesswork never replaces opening your eyes.",
    },
    {
        "uid": "saami_agyani_alif_053",
        "sloka_num": 53,
        "orig_sloka_num": 53,
        "sub_section": "Agyani (Alif)",
        "book_page": 122,
        "pdf_page": 137,
        "variants_note": "fn.2 वड़े = दाख़िल थिए (enter deep); variant 'थिया (को)', 'ॻियात (को)'",
        "lines_dev": [
            "वेद पुरान पढ़े, पंडित थीड़ा कीतरा,",
            "बिना ॻियान गुरुअ जी, विया अविद्या मंझि अड़े,",
            "विरले कंहिं गुरमुख ॾिठो, वचन मंझि वड़े,",
            "तिंहिंखे हति चढ़े, सामी लखु सरूप जी।",
        ],
        "lines_roman": [
            "veda purāna paṛhe, paṁḍita thīṛā kītarā,",
            "binā ɠiyāna guruā jī, viyā avidyā maṁjhi aṛe,",
            "virale kaṁhiṁ guramukha ɗiṭho, vacana maṁjhi vaṛe,",
            "tiṁhiṁkhe hati caṛhe, sāmī lakhu sarūpa jī.",
        ],
        "hi": [
            "वेद और पुराण पढ़कर कितने ही लोग पंडित बन बैठे,",
            "पर गुरु के ज्ञान के बिना वे अविद्या में ही अटक-फँस गए,",
            "किसी विरले गुरमुख ने ही गुरु-वचन के भीतर प्रवेश कर सत्य देखा—",
            "सामी कहते हैं, उसी को सीधे निज स्वरूप का परम लक्ष्य मिल सका!",
        ],
        "en": [
            "Reading Vedas and Puranas, crowds turned into pandits,",
            "Yet lacking a Guru's wisdom, stayed jammed inside ignorance;",
            "Only one rare Gurmukh stepped deep inside the living Word—",
            "And directly reached, says Saami, the vision of true Being.",
        ],
        "poetic_hi": (
            "वेद-पुराण पढ़-पढ़ कितने पंडित बन गए,\n"
            "बिन गुरु-ज्ञान पर वे अविद्या में अड़ गए;\n"
            "किसी विरले गुरमुख ने वचन भीतर उतर देखा—\n"
            "सामी! उसी के हाथ रूप का लक्ष्य लग गए!"
        ),
        "poetic_en": (
            "Studying Vedas and Puranas, crowds earned scholarly pride,\n"
            "Yet without a Guru's light stayed jammed in doubt inside.\n"
            "One rare Gurmukh walked straight deep inside the living Word—\n"
            "Grasping clear Being's goal, no longer dimly heard."
        ),
        "explanation_hi": "'वचन मंझि वड़े'—शब्द को केवल रटना नहीं, बल्कि उसके भीतर दाख़िल हो जाना ही गुरु-कृपा का वास्तविक अर्थ है।",
        "explanation_en": "Entering inside the living Word ('vacana maṁjhi vaṛe') succeeds where endless study stalls.",
    },
    {
        "uid": "saami_agyani_alif_054",
        "sloka_num": 54,
        "orig_sloka_num": 54,
        "sub_section": "Agyani (Alif)",
        "book_page": 122,
        "pdf_page": 137,
        "variants_note": "seeing the Beloved inside every vessel ('सभु घटि ॾिसे सुपिरिनि')",
        "lines_dev": [
            "लखिनि हज़ारिनि, वाद करनि वेदांत जी,",
            "विरलो को विचार सां, बिही विचारे,",
            "सामी सारु सही करे, हिरदे मंझि धारे,",
            "नानत निवारे, सभु घटि ॾिसे सुपिरिनि।",
        ],
        "lines_roman": [
            "lakhini hazārini, vāda karani vedāṁta jī,",
            "viralo ko vicāra sāṁ, bihī vicāre,",
            "sāmī sāru sahī kare, hirade maṁjhi dhāre,",
            "nānata nivāre, sabhu ghaṭi ɗise supirini.",
        ],
        "hi": [
            "लाखों और हज़ारों लोग वेदांत का वाद-विवाद करते फिरते हैं,",
            "कोई विरला ही ठहरकर शांत विवेक से विचार करता है—",
            "सामी कहते हैं, वह सार को निश्चित कर अपने हृदय में धारण करता है,",
            "और अनेकता को मिटाकर घट-घट में एक ही प्रियतम का दर्शन करता है!",
        ],
        "en": [
            "Hundreds of thousands argue endlessly over Vedanta,",
            "Yet one rare soul sits calmly still and reflects deeply;",
            "Confirming the essence and holding it fast in the heart, says Saami—",
            "Clearing multiplicity away, he sees the Beloved in every vessel.",
        ],
        "poetic_hi": (
            "लाखों-हज़ारों वेदांत पर बहस करते फिरें,\n"
            "कोई विरला ही बैठकर शांत विचार करे;\n"
            "सामी! सार को हृदय भीतर धारण कर—\n"
            "अनेकता मिटा घट-घट में प्रियतम लख ले!"
        ),
        "poetic_en": (
            "Lakhs and thousands spar aloud across Vedantic texts,\n"
            "While one quiet thinker sits still past what perplex.\n"
            "Verifying the living core deep inside the breast—\n"
            "Dispelling twoness, seeing the Beloved in every vessel blest."
        ),
        "explanation_hi": "वेदांत का असली फल वाद-विवाद में जीतना नहीं, बल्कि अनेकता मिटाकर 'सभु घटि ॾिसे सुपिरिनि' (हर घट में प्रियतम) देख पाना है।",
        "explanation_en": "Vedanta bears real fruit never in debate victory, but when multiplicity fades and every heart shows the Beloved.",
    },
    {
        "uid": "saami_agyani_alif_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Agyani (Alif)",
        "book_page": 123,
        "pdf_page": 138,
        "variants_note": "closes Agyani (Alif) (55 slokas); variants 'जॾहीं (गिया)', 'सां (को)'",
        "lines_dev": [
            "अथाह पाण कियो, फुरणो नाना रूप जो,",
            "अण हूंदो कलपित करे, सामी सिधु थियो,",
            "जनम मरण ॾुख सुख मनी, संसे मंझि पियो,",
            "भुली भरमु वियो, जॾीं जाॻी जुड़ियो पाण में।",
        ],
        "lines_roman": [
            "athāha pāṇa kiyo, phuraṇo nānā rūpa jo,",
            "aṇa hūṁdo kalapita kare, sāmī sidhu thiyo,",
            "janama maraṇa ɗukha sukha manī, saṁse maṁjhi piyo,",
            "bhulī bharamu viyo, jaɗīṁ jāɠī juṛiyo pāṇa meṁ.",
        ],
        "hi": [
            "अथाह आत्म-सत्ता से नाना रूपों का एक स्फुरण मात्र उदित हुआ,",
            "असत् को ही कल्पना से गढ़कर, सामी कहते हैं, वह वास्तविक जैसा सिद्ध हो गया,",
            "जन्म-मरण और सुख-दुख को सच मानकर जीव संदेह में आ गिरा—",
            "पर जैसे ही वह जागकर अपने आपे से जुड़ा, सारा भ्रम भूलकर सदा के लिए विदा हो गया!",
        ],
        "en": [
            "From the unfathomable Self arose a mere ripple of myriad forms,",
            "Imagined out of nothing, says Saami, it passed for solid fact;",
            "Counting birth, death, pain, and joy real, the soul fell into doubt—",
            "Yet illusion vanished the hour he woke and reunited with himself!",
        ],
        "poetic_hi": (
            "अथाह आपे से नाना रूपों की लहर उठी,\n"
            "अनहोनी कल्पना सामी सच जैसी सिद्ध हुई;\n"
            "जनम-मरण दुख-सुख मान संदेह में गिर गया—\n"
            "जाग खुद से जुड़े तभी सारा भरम विदा हुआ!"
        ),
        "poetic_en": (
            "From boundless Being flashed one ripple wearing countless masks,\n"
            "Imagined out of nothing, yet treated like real tasks.\n"
            "Believing birth, death, pain, and joy, the soul fell deep in doubt—\n"
            "One waking step back home to Self puts all illusion out."
        ),
        "explanation_hi": "'अज्ञानी (अलिफ़)' के 55 श्लोकों का अद्भुत चक्र-समापन! #1 में जो जीव अपने आपे को भूल गया था, #55 में जागकर स्वयं से जुड़ते ही उसका भ्रम विदा हो जाता है।",
        "explanation_en": "Closing the 55-sloka Agyani (Alif) arc full-circle: the soul who forgot himself in #1 wakes and rejoins himself in #55.",
    },
]
