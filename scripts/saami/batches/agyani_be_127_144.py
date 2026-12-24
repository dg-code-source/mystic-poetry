#!/usr/bin/env python3
"""Batch 5.4k: Agyani (Be) #127-144 (san_0570.pdf pp.181-186, book pp.166-171).

Chapter sloka_num: 182..199 (orig_sloka_num: 127..144 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "काशी-केदार से पार समता, निरबाण नगाड़ा और अंतर्दृष्टि (भाग 1, अलिफ़ 1–55 व बे 1–144)",
    "theme_en": "Past Sacred Towns to Evenness, Nirvana's Drum and Inner Sight (Alif #1–55 & Be #1–144)",
    "source_ref": "san_0570 Part 1, book pp. 105–171 (PDF pp. 120–186), Agyani (Alif #1–55, Be #1–144)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_127",
        "sloka_num": 182,
        "orig_sloka_num": 127,
        "sub_section": "Agyani (Be)",
        "book_page": 166,
        "pdf_page": 181,
        "variants_note": "bound in duality like a blind moth vs crossing home straight with steady fullness",
        "lines_dev": [
            "बेहद बक बकी, ॿधो जीअ बियाईअ में,",
            "सामी चए सरॻ जान, तमअ नितु लकी,",
            "अनीत घरु अॻम में, पालो तांउ तकी,",
            "जंहिंखे पूर पकी, पार लंघायो पाणहीं।",
        ],
        "lines_roman": [
            "behada baka bakī, ɓadho jīa biyāīa meṁ,",
            "sāmī cae saraɠa jāna, tamaa nitu lakī,",
            "anīta gharu aɠama meṁ, pālo tāṁu takī,",
            "jaṁhiṁkhe pūra pakī, pāra laṁghāyo pāṇahīṁ.",
        ],
        "hi": [
            "बेहद बकवास करते हुए जीव द्वैत के बंधन में बँध गया,",
            "सामी कहते हैं, वह नित्य लालच में पड़ा स्वर्ग की ही आस जोहता रहता है,",
            "अगम्य के उस अखंड घर का ठिकाना तो कोई साधकर ही पाता है—",
            "और जिसकी लगन-पूर्ति पक्की हो जाए, वह स्वयं ही पार उतर जाता है!",
        ],
        "en": [
            "Babbling endlessly, the soul stayed chained inside duality,",
            "Chasing daily greed while dreaming of heaven, says Saami;",
            "Only steady aim reaches that undivided home in the Unfathomable—",
            "And ripe inner wholeness lifts him cleanly to the far shore.",
        ],
        "poetic_hi": (
            "बेहद बकबक करते जीव द्वैत में बँध गया,\n"
            "सामी! लालच में पड़ नित स्वर्ग तकता रहा;\n"
            "अगम अखंड घर का ठौर कोई साध कर पाए—\n"
            "जिसकी पूर पकी वह खुद ही पार उतर गया!"
        ),
        "poetic_en": (
            "Chattering nonstop, the soul stayed lashed in twoness tight,\n"
            "Chasing daily greed while picturing heaven bright.\n"
            "Steady focus finds the undivided boundless shore—\n"
            "Where ripe fullness ferries the heart across forevermore."
        ),
        "explanation_hi": "'जंहिंखे पूर पकी'—जब भीतर की पात्रता पक जाती है तो किसी बाहरी नाव की प्रतीक्षा नहीं रह जाती; वह स्वयं पार उतर जाता है।",
        "explanation_en": "Ripe wholeness carries the seeker effortlessly across where endless chatter stalls.",
    },
    {
        "uid": "saami_agyani_be_128",
        "sloka_num": 183,
        "orig_sloka_num": 128,
        "sub_section": "Agyani (Be)",
        "book_page": 166,
        "pdf_page": 181,
        "variants_note": "fear without cause vs perfect Guru laying His hand upon a faithful lover's head",
        "lines_dev": [
            "बिना ॾर ॾरी, जॻतु सियोई जीअ में,",
            "परिछिन जाणी पाण खे, जनमे नितु मरे,",
            "पूरनु ॾिसे पीअ खे, को नीही नेण भरी,",
            "जंहिंते हथु धरी, सामी पूरो सतिगुरू।",
        ],
        "lines_roman": [
            "binā ɗara ɗarī, jaɠatu siyoī jīa meṁ,",
            "parichina jāṇī pāṇa khe, janame nitu mare,",
            "pūranu ɗise pīa khe, ko nīhī neṇa bharī,",
            "jaṁhiṁte hathu dharī, sāmī pūro satigurū.",
        ],
        "hi": [
            "बिना किसी वास्तविक भय के ही सारा जगत भीतर से डर-काँप रहा है,",
            "स्वयं को छोटा और सीमित मानकर यह रोज़ जन्मता और मरता रहता है,",
            "कोई प्रेमी ही आँखें भरकर उस पूर्ण प्रियतम के दर्शन कर पाता है—",
            "जिसके सिर पर, सामी कहते हैं, पूर्ण सतगुरु अपना हाथ रख दें।",
        ],
        "en": [
            "Shaking with no true danger, the whole world frets indoors,",
            "Deeming itself tiny, cycling through daily birth and death;",
            "Only some lover drinks in the Complete Beloved with brimming eyes—",
            "The one on whose head, says Saami, the perfect Guru lays His hand.",
        ],
        "poetic_hi": (
            "बिना डर के डरता जग मन में काँप रहा,\n"
            "खुद को अल्प मान रोज़ जनमता-मरता रहा;\n"
            "कोई प्रेमी ही नैन भर पूर्ण पिया देख सके—\n"
            "जिसके सिर सामी पूर्ण सतगुरु हाथ रखे!"
        ),
        "poetic_en": (
            "Trembling without cause, the crowd stays cramped inside its mind,\n"
            "Dying and being born again believing itself confined.\n"
            "One lover fills both eyes with the Complete Beloved's face—\n"
            "Blessed beneath the perfect Guru's steady hand of grace."
        ),
        "explanation_hi": "'नेण भरी'—आँख भरकर देखने के लिए सतगुरु का हाथ सिर पर चाहिए, वरना संसार अपनी ही परछाई से काँपता रहता है।",
        "explanation_en": "One touch of the Guru's palm trades phantom dread for eyes brimming with the Beloved.",
    },
    {
        "uid": "saami_agyani_be_129",
        "sloka_num": 184,
        "orig_sloka_num": 129,
        "sub_section": "Agyani (Be)",
        "book_page": 166,
        "pdf_page": 181,
        "variants_note": "paired with #130; awakened hero slicing through imagination to behold the Undivided goal",
        "lines_dev": [
            "बिना ॻप ॻपी, पिया सभि जीअ जहान जा,",
            "मरनि मति मरम री, कपट मंझि कपी,",
            "कंहिं सुजाॻी सूरमे, सामी कलपित कपी,",
            "जंहिंखे चती चपी, लख लखाई अनीती।",
        ],
        "lines_roman": [
            "binā ɠapa ɠapī, piyā sabhi jīa jahāna jā,",
            "marani mati marama rī, kapaṭa maṁjhi kapī,",
            "kaṁhiṁ sujāɠī sūrame, sāmī kalapita kapī,",
            "jaṁhiṁkhe catī capī, lakha lakhāī anītī.",
        ],
        "hi": [
            "बिना सार की कोरी गपशप में ही जगत के सभी जीव फँस गए,",
            "समझ और मर्म के बिना वे कपट में कटकर मर जाते हैं,",
            "सामी कहते हैं, किसी जागृत शूरवीर ने ही कल्पना को जड़ से काट डाला—",
            "जिसे एकांत में चित्त टिकते ही अखंड परम लक्ष्य दिखाई दे गया!",
        ],
        "en": [
            "Trapped in hollow chatter, every soul in the world stumbled down,",
            "Cut to pieces in deceit, dying empty of insight;",
            "Only some waking hero sheared imagination clean off, says Saami—",
            "Shown the undivided goal once the quiet heart grew still.",
        ],
        "poetic_hi": (
            "कोरी गप में पड़ सब जीव जग के गिर गए,\n"
            "बिन मति-मर्म कपट भीतर कट मर गए;\n"
            "किसी जागे सूरमा ने सामी कल्पना काट दी—\n"
            "चित्त शांत होते ही अखंड लक्ष्य दिख गए!"
        ),
        "poetic_en": (
            "Lost in idle chatter, crowds went down without a trace,\n"
            "Sliced apart inside deceit while staring empty space.\n"
            "One waking hero cut fantasy off at the stem—\n"
            "Seeing the Undivided shine once silence settled in him."
        ),
        "explanation_hi": "जहाँ दुनिया गप में डूबी रहती है, वहाँ शूरवीर कल्पना को काटकर शांत चित्त में अखंड लक्ष्य पा लेता है।",
        "explanation_en": "Chatter feeds deceit; slicing fantasy away lets stillness unveil the Undivided goal.",
    },
    {
        "uid": "saami_agyani_be_130",
        "sloka_num": 185,
        "orig_sloka_num": 130,
        "sub_section": "Agyani (Be)",
        "book_page": 167,
        "pdf_page": 182,
        "variants_note": "paired with #129; Guru whispers the secret once the knot of fancy is severed",
        "lines_dev": [
            "बिना ॻप ॻपी, पिया सभि जीअ जहान जा,",
            "मरनि मति मरम री, कपट मंझि कपी,",
            "कंहिं सुजाॻी सूरमे, कलपित ॻंढि कपी,",
            "जंहिंखे ॻालह चपी, सामी ॿुधाई सतिगुरूअ।",
        ],
        "lines_roman": [
            "binā ɠapa ɠapī, piyā sabhi jīa jahāna jā,",
            "marani mati marama rī, kapaṭa maṁjhi kapī,",
            "kaṁhiṁ sujāɠī sūrame, kalapita ɠaṁḍhi kapī,",
            "jaṁhiṁkhe ɠālaha capī, sāmī ɓudhāī satigurūa.",
        ],
        "hi": [
            "व्यर्थ की गप में ही जगत के सभी जीव जा गिरे,",
            "मर्म के बिना वे कपट में कटकर समाप्त हो जाते हैं,",
            "किसी जागृत शूरवीर ने ही कल्पना की गाँठ काट डाली—",
            "जिसे, सामी कहते हैं, सतगुरु ने धीरे से सच्ची गुप्त बात समझा दी!",
        ],
        "en": [
            "Sunk in empty talk, all the world's souls tumbled down,",
            "Dying sliced by deceit without real understanding;",
            "Only some waking hero cut the knot of imagination—",
            "The one to whom the Guru whispered truth, says Saami.",
        ],
        "poetic_hi": (
            "बिन सार गप में सब जीव जग के गिर गए,\n"
            "बिन समझ कपट के बीच कट मर गए;\n"
            "किसी जागे सूरमा ने कल्पना की गाँठ काटी—\n"
            "सामी! जिसे सतगुरु ने सच्ची बात बता दी!"
        ),
        "poetic_en": (
            "Empty gossip drowned the crowd without a single clue,\n"
            "Torn inside their own deceit with nothing left of true.\n"
            "One waking hero sliced clean through illusion's knotted rope—\n"
            "Heard the Guru's quiet word, and stood alive in hope."
        ),
        "explanation_hi": "'कलपित ॻंढि कपी'—जब साधक अपनी कल्पना की गाँठ काटने को तैयार होता है, तभी सतगुरु की बात भीतर उतरती है।",
        "explanation_en": "Slice the knot of daydreaming, and the Guru's quiet word lands straight home.",
    },
    {
        "uid": "saami_agyani_be_131",
        "sloka_num": 186,
        "orig_sloka_num": 131,
        "sub_section": "Agyani (Be)",
        "book_page": 167,
        "pdf_page": 182,
        "variants_note": "vivid plea: deaf crowds miss the cries of yearning hearts ('दांहां दरदवंदन जूं')",
        "lines_dev": [
            "बोड़ा कीन ॿुधनि, दांहां दरदवंदन जूं,",
            "मिरघ तिरिशना जी जल में, वहिया नितु वञनि,",
            "समुझी के सामी चए, परेमी पार पवनि,",
            "जाॻी ॾिठो जिनि, अंदर बाहिर आतमा।",
        ],
        "lines_roman": [
            "boṛā kīna ɓudhani, dāṁhāṁ daradavaṁdana jūṁ,",
            "miragha tiriśanā jī jala meṁ, vahiyā nitu vañani,",
            "samujhī ke sāmī cae, paremī pāra pavani,",
            "jāɠī ɗiṭho jini, aṁdara bāhira ātamā.",
        ],
        "hi": [
            "बहरे लोग प्रेम-दर्द से भरे जनों की पुकार बिल्कुल नहीं सुनते,",
            "मृगतृष्णा के झूठे जल में वे रोज़ बहे चले जाते हैं,",
            "सामी कहते हैं, जबकि कुछ समझदार प्रेमी पार उतर जाते हैं—",
            "जिन्होंने जागकर भीतर और बाहर सर्वत्र एक ही आत्मा देख लिया।",
        ],
        "en": [
            "Deaf ears never hear the pleading cries of aching hearts,",
            "Swept daily down the shimmering flood of mirage thirst;",
            "Yet discerning lovers cross cleanly over, says Saami—",
            "Waking to behold one Self indoors and out.",
        ],
        "poetic_hi": (
            "बहरे लोग दर्दवंदों की पुकार न सुन पाते,\n"
            "मृगतृष्णा के झूठे जल में रोज़ बहते जाते;\n"
            "समझदार प्रेमी सामी पार उतर जाते—\n"
            "जाग भीतर-बाहर एक ही आतम देख पाते!"
        ),
        "poetic_en": (
            "Deaf ears let the yearning cry pass unheard on the street,\n"
            "Carried off down mirage waves swirling at their feet.\n"
            "Knowing lovers step across safe on quiet ground—\n"
            "Waking to the single Self shining all around."
        ),
        "explanation_hi": "'दांहां दरदवंदन जूं'—सच्चे साधक की पुकार को केवल वही सुन सकता है जो मृगतृष्णा का शोर छोड़ दे।",
        "explanation_en": "Only ears turned away from mirage noise catch the honest call of yearning hearts.",
    },
    {
        "uid": "saami_agyani_be_132",
        "sloka_num": 187,
        "orig_sloka_num": 132,
        "sub_section": "Agyani (Be)",
        "book_page": 167,
        "pdf_page": 182,
        "variants_note": "fn.1 लपवा = लख कान थेंदड़ तप / ecstasy; free from raw fancy's noose",
        "lines_dev": [
            "फाहीअ री फासी, ख़लक़ ख़ाम ख़ियाल में,",
            "सामी मारी सभ खे, सपने जो हासी,",
            "जाॻी कंहिं जतन री, लिव लपवा लाई,",
            "सदा संगि साली, ॾिसे अनीत आतमा।",
        ],
        "lines_roman": [
            "phāhīa rī phāsī, khalaqa khāma khiyāla meṁ,",
            "sāmī mārī sabha khe, sapane jo hāsī,",
            "jāɠī kaṁhiṁ jatana rī, liva lapavā lāī,",
            "sadā saṁgi sālī, ɗise anīta ātamā.",
        ],
        "hi": [
            "बिना सच्चे फंदे के ही दुनिया कच्चे ख़यालों में फँस गई है,",
            "सामी कहते हैं, सपने की झूठी हँसी-मोह ने सबको मार डाला,",
            "किसी एक ने जागकर बिना प्रयास के ही उस लगन की ज्योति जोड़ ली—",
            "और शांत सहवास में वह सदा अखंड आत्मा को देखता है।",
        ],
        "en": [
            "Snared with zero real rope inside raw, half-baked thought,",
            "Everyone fell victim to a dream's mocking laugh, says Saami;",
            "One waking soul lit effortless longing without straining—",
            "Seeing the undivided Self always close in calm peace.",
        ],
        "poetic_hi": (
            "बिन फंदे दुनिया कच्चे ख़यालों में फँस गई,\n"
            "सामी! सपने की हँसी ने सबको मार दी;\n"
            "किसी एक ने जाग सहज लिव जोड़ ली—\n"
            "सदा शांत संग अखंड आतम देख ली!"
        ),
        "poetic_en": (
            "No real noose binds the crowd caught in raw daydreaming,\n"
            "Felled by laughter from a dream glittering and gleaming.\n"
            "One waking soul lit effortless longing bright and still—\n"
            "Watching the Undivided walk beside him on every hill."
        ),
        "explanation_hi": "'फाहीअ री फासी'—जहाँ रस्सी है ही नहीं वहाँ फँसकर दुनिया रो रही है; जागते ही सहज लिव अखंड आत्मा दिखा देती है।",
        "explanation_en": "There is no actual rope—just raw imagining that dissolves at effortless waking.",
    },
    {
        "uid": "saami_agyani_be_133",
        "sloka_num": 188,
        "orig_sloka_num": 133,
        "sub_section": "Agyani (Be)",
        "book_page": 168,
        "pdf_page": 183,
        "variants_note": "mirrors #126; seeing the Friend openly in all ten directions ('दोस्तु दह दिसा पूरनु')",
        "lines_dev": [
            "बिना विसाह विसा, भुली पिया भरम में,",
            "ॿनी ॾेई पाण खे, कूड़ा कनि क़िसा,",
            "सामी सोधी सुध कनी, महबतिन मंशा,",
            "दोस्तु दह दिसा, पूरनु ॾिसनि पधरो।",
        ],
        "lines_roman": [
            "binā visāha visā, bhulī piyā bharama meṁ,",
            "ɓanī ɗeī pāṇa khe, kūṛā kani qisā,",
            "sāmī sodhī sudha kanī, mahabatina maṁśā,",
            "dostu daha disā, pūranu ɗisani padharo.",
        ],
        "hi": [
            "सच्चे विश्वास के बिना सब भ्रम में भटक गए,",
            "स्वयं को बाँधकर वे झूठे क़िस्से गढ़ते फिरते हैं,",
            "सामी कहते हैं, जबकि प्रेमियों ने अपनी सुध-कामना को शुद्ध कर लिया—",
            "और वे दसों दिशाओं में पूर्ण मित्र को खुले तौर पर प्रत्यक्ष देखते हैं!",
        ],
        "en": [
            "Lacking true trust, crowds wandered straight into illusion,",
            "Binding themselves up while spinning hollow tales;",
            "Yet lovers purified awareness and desire, says Saami—",
            "Seeing the Complete Friend standing plainly in all ten directions!",
        ],
        "poetic_hi": (
            "बिन भरोसे सब भरम में भटक गए,\n"
            "खुद को बाँधकर झूठे क़िस्से गढ़ गए;\n"
            "प्रेमियों ने सामी सुध-मंशा साफ की—\n"
            "दसों दिशा पूर्ण दोस्त प्रत्यक्ष देख गए!"
        ),
        "poetic_en": (
            "Empty of quiet trust, they tumbled blind in doubt,\n"
            "Spinning fables from tight chains winding all about.\n"
            "Lovers washed attention clean of every private whim—\n"
            "Seeing the Complete Friend shine wide from rim to rim."
        ),
        "explanation_hi": "'दोस्तु दह दिसा पूरनु'—जहाँ कामना निर्मल हुई, वहाँ दसों दिशाएँ खुले रूप से मित्र से भरी दिखती हैं।",
        "explanation_en": "Purify longing once, and all ten directions open straight onto the Friend.",
    },
    {
        "uid": "saami_agyani_be_134",
        "sloka_num": 189,
        "orig_sloka_num": 134,
        "sub_section": "Agyani (Be)",
        "book_page": 168,
        "pdf_page": 183,
        "variants_note": "ICONIC sacred-geography verse! Ganga, Gaya, Kedarnath & Kashi need no chase once All-Knowing poise dawns",
        "lines_dev": [
            "फ़ुरनी मंझि फासी, पिया सभि जीअ जहान जा,",
            "रहे अलिपु अकास जान, को नीही निरासी,",
            "सामी जंहिंखे सरबॻ, सम सता पासी,",
            "गंगा, गया, केदार, काशी, पोइ कीन भुलनि जान।",
        ],
        "lines_roman": [
            "phuranī maṁjhi phāsī, piyā sabhi jīa jahāna jā,",
            "rahe alipu akāsa jāna, ko nīhī nirāsī,",
            "sāmī jaṁhiṁkhe sarabaɠa, sama satā pāsī,",
            "gaṁgā, gayā, kedāra, kāśī, poi kīna bhulani jāna.",
        ],
        "hi": [
            "विचार-तरंगों के जाल में जगत के सभी जीव फँसकर गिर पड़े,",
            "कोई निस्पृह प्रेमी ही आकाश की भाँति अलिप्त रहता है—",
            "जिसे, सामी कहते हैं, सर्वज्ञ सम-सत्ता प्राप्त हो गई हो,",
            "फिर वह गंगा, गया, केदारनाथ और काशी में भटककर भूल नहीं करता!",
        ],
        "en": [
            "Tangled inside restless thought-ripples, all worldly souls fell,",
            "Only some unattached lover stays spotless like open sky—",
            "The one, says Saami, who dwells inside all-knowing evenness;",
            "No longer straying after Ganga, Gaya, Kedarnath, or Kashi!",
        ],
        "poetic_hi": (
            "विचार-लहर में जग के सब जीव फँस गए,\n"
            "कोई निष्काम प्रेमी आकाश सा अलिप्त रहे;\n"
            "जिसे सामी सर्वज्ञ सम-सत्ता मिल गई—\n"
            "गंगा, गया, केदार, काशी फिर भटके नहीं!"
        ),
        "poetic_en": (
            "Snared inside restless ripples of thought, crowds stumbled low,\n"
            "One unattached lover walks stainless as sky's wide glow.\n"
            "Grounded inside all-knowing poise where peace flows steady—\n"
            "No longer straying round Ganga, Gaya, Kedarnath, or Kashi."
        ),
        "explanation_hi": "कबीर-रविदास परंपरा का अद्वितीय संवाद! भीतर सर्वज्ञ सम-सत्ता मिल जाने पर गंगा, गया, केदार और काशी की बाहरी दौड़ शांत हो जाती है।",
        "explanation_en": "Echoing Kabir and Ravidas: once evenness blooms indoors, frantic trekking between Ganga, Gaya, Kedarnath, and Kashi rests.",
    },
    {
        "uid": "saami_agyani_be_135",
        "sloka_num": 190,
        "orig_sloka_num": 135,
        "sub_section": "Agyani (Be)",
        "book_page": 168,
        "pdf_page": 183,
        "variants_note": "fn.1 राह ली = wandering road; neither worn out walking nor bitter in loss",
        "lines_dev": [
            "फ़ुरनी सभि फाही, छॾिया जीअ जहान जा,",
            "भुली पवनि पाणहीं, रूप रंग ठाही,",
            "सामी सती कंहिं सूरमे, परिचन पंधु लाही,",
            "नकी रुली राही, नकी कठी ख़ुआरु थी।",
        ],
        "lines_roman": [
            "phuranī sabhi phāhī, chaɗiyā jīa jahāna jā,",
            "bhulī pavani pāṇahīṁ, rūpa raṁga ṭhāhī,",
            "sāmī satī kaṁhiṁ sūrame, paricana paṁdhu lāhī,",
            "nakī rulī rāhī, nakī kaṭhī khuāru thī.",
        ],
        "hi": [
            "विचार-कल्पना के फंदे ने जगत के सारे जीवों को जकड़ रखा है,",
            "रंग और रूप सजाकर वे भूल से अपने आप गिर पड़ते हैं,",
            "सामी कहते हैं, किसी सत्यनिष्ठ शूरवीर ने पराये पथ का बोझ उतार फेंका—",
            "न वह राहों में रुलता है और न ही किसी हानि से बर्बाद होता है।",
        ],
        "en": [
            "The noose of restless thoughts ensnares every soul in the world,",
            "Dressing up colors and shapes, they stumble down themselves;",
            "Yet one truthful hero dropped the heavy road-pack, says Saami—",
            "Neither wandering lost nor torn apart in wretched ruin.",
        ],
        "poetic_hi": (
            "विचार-फंदे ने जग के सब जीव बाँध दिए,\n"
            "रूप-रंग सजाकर खुद ही नीचे गिर गए;\n"
            "किसी सच्चे सूरमा ने सामी सफ़र-बोझ उतार दिया—\n"
            "न राहों में रुले, न कटकर ख्वार हुए!"
        ),
        "poetic_en": (
            "Restless ripples strung a noose round every creature's throat,\n"
            "Painting masks and tripping down beneath their own bright coat.\n"
            "One true hero laid the dusty road-pack gently down—\n"
            "Neither drifting lost nor crushed inside a noisy town."
        ),
        "explanation_hi": "'परिचन पंधु लाही'—लंबा सफ़र नहीं, मन की अनावश्यक विचार-गठरी उतार देना ही असली विश्राम है।",
        "explanation_en": "Setting down the pack of restless thought cures both drifting and weariness.",
    },
    {
        "uid": "saami_agyani_be_136",
        "sloka_num": 191,
        "orig_sloka_num": 136,
        "sub_section": "Agyani (Be)",
        "book_page": 169,
        "pdf_page": 184,
        "variants_note": "fn.1 फोकु = ख़ाली; fn.2 तौक़ु = गले की ज़ंजीर; fn.3 असोकु = बिना चिंता (avadhut free of grief)",
        "lines_dev": [
            "फ़ुरनी करी फोकु, किया सभि जीअ जहान जा,",
            "पवनि भव सागर में, पाई तमअ तौक़ु,",
            "इसथित रहे अकास जान, को अवधूत असोकु,",
            "जाॻी लोकु परलोकु, लखु ॾिठो जंहिं लख में।",
        ],
        "lines_roman": [
            "phuranī karī phoku, kiyā sabhi jīa jahāna jā,",
            "pavani bhava sāgara meṁ, pāī tamaa tauqu,",
            "isathita rahe akāsa jāna, ko avadhūta asoku,",
            "jāɠī loku paraloku, lakhu ɗiṭho jaṁhiṁ lakha meṁ.",
        ],
        "hi": [
            "कल्पना की तरंग ने जगत के सभी जीवों को खोखला बना दिया है,",
            "लालच का तौक़-ज़ंजीर गले में पहनकर वे भवसागर में गिर पड़ते हैं,",
            "जबकि कोई शोक-रहित अवधूत आकाश की भाँति अचल रहता है—",
            "लोक और परलोक के प्रति जागकर जिसने एकमात्र परम लक्ष्य देख लिया।",
        ],
        "en": [
            "Idle thought-impulses emptied every soul in the world,",
            "Wearing greed's iron collar, they drop into the sea;",
            "Meanwhile a sorrowless avadhut stands steady like the sky—",
            "Waking past both worlds to see the One goal right in focus.",
        ],
        "poetic_hi": (
            "कल्पना की तरंग ने सबको खोखला बना दिया,\n"
            "लालच की ज़ंजीर पहन भवसागर गिरा दिया;\n"
            "असोक अवधूत तो गगन सा अचल रहा—\n"
            "लोक-परलोक से जाग एक लक्ष्य देख लिया!"
        ),
        "poetic_en": (
            "Restless ripples left crowds hollow, drained of steady fire,\n"
            "Clamped in iron collars forged of greedy dark desire.\n"
            "One sorrowless avadhut stands clear as open air—\n"
            "Waking past both earth and heaven to see the single aim right there."
        ),
        "explanation_hi": "'तमअ तौक़ु'—लालच गले में पड़ी भारी ज़ंजीर है; शोक-रहित अवधूत दोनों लोकों से जागकर निश्चिंत रहता है।",
        "explanation_en": "Greed hangs round the throat like iron; the griefless avadhut stands free past both worlds.",
    },
    {
        "uid": "saami_agyani_be_137",
        "sloka_num": 192,
        "orig_sloka_num": 137,
        "sub_section": "Agyani (Be)",
        "book_page": 169,
        "pdf_page": 184,
        "variants_note": "mirrors #8; deep calm saints revealed the Complete One within",
        "lines_dev": [
            "क़ुरली क़ुरी फ़क़ीर, किया जीअ जहान जा,",
            "पिनन कारण पेट जी, धरी सघनि न धीर,",
            "सामी के साधू बची, ॻियानवान ग़ंभीर,",
            "पाणु लखायो पीर, जंहिंखे पूरनु पाण में।",
        ],
        "lines_roman": [
            "quralī qurī faqīra, kiyā jīa jahāna jā,",
            "pinana kāraṇa peṭa jī, dharī saghani na dhīra,",
            "sāmī ke sādhū bacī, ɠiyānavāna ġaṁbhīra,",
            "pāṇu lakhāyo pīra, jaṁhiṁkhe pūranu pāṇa meṁ.",
        ],
        "hi": [
            "पेट की भूख के लिए भीख माँगते हुए सब जीव कंगाल फ़कीर जैसे भटक गए,",
            "वे अपने भीतर ज़रा भी धीरज धारण नहीं कर पाते,",
            "सामी कहते हैं, केवल कुछ गंभीर और ज्ञानवान साधु ही बच पाए—",
            "जिन्हें पीर-सतगुरु ने उनके ही भीतर पूर्ण स्वरूप दिखा दिया!",
        ],
        "en": [
            "Begging to fill the belly, worldly souls grew stranded beggars,",
            "Unable to keep one ounce of quiet patience inside;",
            "Only a few calm, knowing saints stayed whole, says Saami—",
            "Shown the Complete One right inside themselves by the Guide.",
        ],
        "poetic_hi": (
            "पेट की भूख खातिर सब कंगाल फ़कीर बने,\n"
            "ज़रा धीरज न धर सकें भटकते फिरें;\n"
            "कुछ गंभीर ज्ञानी साधु सामी बच गए—\n"
            "जिन्हें पीर ने भीतर ही पूर्ण रूप दिखा दिए!"
        ),
        "poetic_en": (
            "Scrambling to feed the belly, crowds turn ragged beggars all,\n"
            "Unable to hold patience upright along the windy wall.\n"
            "Calm, knowing saints stand unshaken, says Saami, clear and whole—\n"
            "Shown the Complete One shining right inside their own soul."
        ),
        "explanation_hi": "पेट की चिंता धीरज छीन लेती है; गंभीर ज्ञानवान अपने ही भीतर पूर्णता पाकर निश्चिंत रहते हैं।",
        "explanation_en": "Deep wisdom restores patience by uncovering fullness right indoors.",
    },
    {
        "uid": "saami_agyani_be_138",
        "sloka_num": 193,
        "orig_sloka_num": 138,
        "sub_section": "Agyani (Be)",
        "book_page": 169,
        "pdf_page": 184,
        "variants_note": "mirrors #124; culminates in spontaneous bliss ('सदा माणे सहजु सुखु')",
        "lines_dev": [
            "फ़ुरनी फासाई, छॾिया जीअ जहान जा,",
            "भुली पवनि पाणहीं, कोटि जनम पाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "ममता मिटाई, सदा माणे सहजु सुखु।",
        ],
        "lines_roman": [
            "phuranī phāsāī, chaɗiyā jīa jahāna jā,",
            "bhulī pavani pāṇahīṁ, koṭi janama pāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "mamatā miṭāī, sadā māṇe sahaju sukhu.",
        ],
        "hi": [
            "विचार-तरंग ने जगत के सभी जीवों को फंदे में जकड़कर छोड़ दिया,",
            "करोड़ों जन्म लेकर वे भूल से अपने ही हाथों गिर पड़ते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की कृपा-छाया में बच पाया—",
            "जिसने ममता मिटाकर सदा सहज सुख का आनंद भोगा।",
        ],
        "en": [
            "Thought-ripples snared and abandoned every soul in the world,",
            "Through crores of births they trip themselves up again;",
            "Only one hero stood safe beneath a saint's shade, says Saami—",
            "Wiping clinging out to savor effortless joy forever.",
        ],
        "poetic_hi": (
            "विचार-लहर ने जग के जीव फँसा दिए,\n"
            "करोड़ों जनम भूले खुद ही गिरते गए;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "ममता मिटा सदा सहज सुख लूटते रहे!"
        ),
        "poetic_en": (
            "Restless ripples left each heart tangled in its snare,\n"
            "Falling through ten million births without a clue out there.\n"
            "One hero safe beneath a saint let clinging fade away—\n"
            "Savoring spontaneous ease every single day."
        ),
        "explanation_hi": "'फ़ुरनी' से थकान बढ़ती है; साधु-संग और ममता-त्याग से सहज सुख बिना प्रयास के मिलता है।",
        "explanation_en": "Drop mental churning under a saint's shade, and joy stops costing strain.",
    },
    {
        "uid": "saami_agyani_be_139",
        "sloka_num": 194,
        "orig_sloka_num": 139,
        "sub_section": "Agyani (Be)",
        "book_page": 170,
        "pdf_page": 185,
        "variants_note": "finding the Unseen Imperishable inside one's own home in a single hour ('घड़ी लधो जंहिं घर में')",
        "lines_dev": [
            "फ़ुरनी मंझि फासी, पिया सभि जीअ जहान जा,",
            "भुली पवनि पाणहीं, चरिया चौरासी,",
            "सामी बचियो को साध संगि, विरलो विसासी,",
            "अलखु अबिनासी, घड़ी लधो जंहिं घर में।",
        ],
        "lines_roman": [
            "phuranī maṁjhi phāsī, piyā sabhi jīa jahāna jā,",
            "bhulī pavani pāṇahīṁ, cariyā caurāsī,",
            "sāmī baciyo ko sādha saṁgi, viralo visāsī,",
            "alakhu abināsī, ghaṛī ladho jaṁhiṁ ghara meṁ.",
        ],
        "hi": [
            "विचारों के जाल में जगत के सभी जीव फँसकर गिर पड़े,",
            "भूलकर वे स्वयं ही चौरासी लाख योनियों की बावलेपन में पड़ जाते हैं,",
            "सामी कहते हैं, साधु-संगत में कोई विरला विश्वासी ही बच सका—",
            "जिसने घड़ी भर में ही अपने घर के भीतर उस अलख अविनाशी को पा लिया!",
        ],
        "en": [
            "Snared inside rippling thoughts, every worldly soul tumbled down,",
            "Wandering madly through eighty-four rounds all by themselves;",
            "Only one rare trusting seeker survived among saints, says Saami—",
            "Finding the Unseen Undying One right indoors inside an hour!",
        ],
        "poetic_hi": (
            "विचार-जाल में जग के जीव फँस गिरे,\n"
            "खुद ही बावले चौरासी में भटकते फिरे;\n"
            "साधु-संग में कोई विरला विश्वासी बचा सामी—\n"
            "पल भर में घर भीतर अलख को पा गए!"
        ),
        "poetic_en": (
            "Tangled up in busy thought, the crowd dropped down the track,\n"
            "Spinning wild through eighty-four with no road leading back.\n"
            "One rare trusting heart stood safe where humble saints reside—\n"
            "Finding the Undying Unseen inside an hour indoors!"
        ),
        "explanation_hi": "'अलखु अबिनासी, घड़ी लधो घर में'—जिसे चौरासी लाख चक्कर न दिला पाए, उसे विश्वास ने घर के भीतर घड़ी भर में खोज लिया।",
        "explanation_en": "Eighty-four rounds miss what quiet trust spots inside one hour at home.",
    },
    {
        "uid": "saami_agyani_be_140",
        "sloka_num": 195,
        "orig_sloka_num": 140,
        "sub_section": "Agyani (Be)",
        "book_page": 170,
        "pdf_page": 185,
        "variants_note": "mirrors #17; heroic devotion sounds flute and drum of Nirvana",
        "lines_dev": [
            "फ़ुरनी फासाई, विधा जीअ वहण में,",
            "गोता खाअनि ग़ैब जा, कोटि जनम पाई,",
            "सामी बचियो को सूरमो, हरि सां लिव लाई,",
            "वेणु वजाई, नगारो निरबाण जो।",
        ],
        "lines_roman": [
            "phuranī phāsāī, vidhā jīa vahaṇa meṁ,",
            "gotā khāani ġaiba jā, koṭi janama pāī,",
            "sāmī baciyo ko sūramo, hari sāṁ liva lāī,",
            "veṇu vajāī, nagāro nirabāṇa jo.",
        ],
        "hi": [
            "विचार-तरंग ने फँसाकर जीवों को तेज़ धारा में झोंक दिया,",
            "करोड़ों जन्म पाकर वे अनदेखे गर्त में गोते खाते रहते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही हरि से सच्ची लगन लगाकर बच सका—",
            "और मुरली बजाते हुए उसने निर्वाण का विजयी नगाड़ा बजा दिया!",
        ],
        "en": [
            "Thought-ripples caught and cast living souls into the swift stream,",
            "Plunging blindly through crores of births again;",
            "Only one brave hero fixed love in God and survived, says Saami—",
            "Sounding the flute and beating the kettle-drum of Nirvana!",
        ],
        "poetic_hi": (
            "विचार-लहर ने जीव तेज़ धार में झोंक दिए,\n"
            "करोड़ों जनम गोते गहरे खाते रह गए;\n"
            "हरि से लिव लगा कोई सूरमा ही बचा सामी—\n"
            "मुरली संग निर्वाण का नगाड़ा बजा गए!"
        ),
        "poetic_en": (
            "Restless ripples threw live souls straight down the roaring tide,\n"
            "Gulping plunges through ten million births with nowhere dry.\n"
            "One hero fixed his heart in God and stepped cleanly to shore—\n"
            "Sounding flutes and victory drums across Nirvana's floor!"
        ),
        "explanation_hi": "'हरि सां लिव लाई'—मन की धारा पर हरि से जुड़ी लगन बजते ही जीवन निर्वाण का उत्सव बन जाता है।",
        "explanation_en": "Linking longing straight to Hari silences the flood and rings Nirvana's celebration.",
    },
    {
        "uid": "saami_agyani_be_141",
        "sloka_num": 196,
        "orig_sloka_num": 141,
        "sub_section": "Agyani (Be)",
        "book_page": 170,
        "pdf_page": 185,
        "variants_note": "paired with #140; no ledger left once utterly set free ('तिंहिंजो लेखो कोन को')",
        "lines_dev": [
            "फ़ुरनी फासाई, छॾिया जीअ जहान जा,",
            "पवनि भव सागर में, कोटि जनम पाई,",
            "तिंहिंजो लेखो कोन को, जंहिंखे छुटो छॾाई,",
            "विही वजाई, नगारो निरबाण जो।",
        ],
        "lines_roman": [
            "phuranī phāsāī, chaɗiyā jīa jahāna jā,",
            "pavani bhava sāgara meṁ, koṭi janama pāī,",
            "tiṁhiṁjo lekho kona ko, jaṁhiṁkhe chuṭo chaɗāī,",
            "vihī vajāī, nagāro nirabāṇa jo.",
        ],
        "hi": [
            "विचारों के फंदे ने जगत के सभी जीवों को जकड़ रखा है,",
            "करोड़ों जन्म पाकर वे भवसागर में गिरते रहते हैं,",
            "पर जिसे पूरी तरह मुक्त कर दिया गया हो उसका कोई लेखा-जोखा नहीं बचता—",
            "वह निश्चिंत बैठकर निर्वाण का विजयी नगाड़ा बजाता है!",
        ],
        "en": [
            "Rippling thoughts snared and left every worldly soul bound,",
            "Tumbling through crores of births across the ocean;",
            "Yet no ledger at all remains for the one set wholly free—",
            "Sitting calm, he beats the kettle-drum of Nirvana!",
        ],
        "poetic_hi": (
            "विचार-फंदे ने जग के जीव बाँध रखे,\n"
            "करोड़ों जनम भवसागर में गिरते रहे;\n"
            "जिसे मुक्त कर दिया उसका कोई लेखा नहीं—\n"
            "बैठ निश्चिंत वह निर्वाण का नगाड़ा बजाए!"
        ),
        "poetic_en": (
            "Restless thoughts kept every mortal wrapped in heavy cord,\n"
            "Dropping through ten million births beneath the ocean roar.\n"
            "Zero ledger waits for one completely released—\n"
            "Seated calm, beating the victory drum of peace."
        ),
        "explanation_hi": "'लेखो कोन को'—जहाँ मुक्ति पूर्ण है, वहाँ न कोई उधार बचता है न कोई पुरानी बही; बस निर्भय आनंद बजता है।",
        "explanation_en": "Total release burns the last ledger sheet and plays only peaceful joy.",
    },
    {
        "uid": "saami_agyani_be_142",
        "sloka_num": 197,
        "orig_sloka_num": 142,
        "sub_section": "Agyani (Be)",
        "book_page": 171,
        "pdf_page": 186,
        "variants_note": "mirrors Murkha (Be) #43; true lover discovers the Unseen mark inside eternal samadhi",
        "lines_dev": [
            "वेद पढ़ि वादी, मूरख थिया मरम री,",
            "जाॻी जाचनि कीनकी, मूड़ी मुरादी,",
            "लधी लख अलख जी, कंहिं आशिक़ आलादी,",
            "सदा समाधी, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "veda paṛhi vādī, mūrakha thiyā marama rī,",
            "jāɠī jācani kīnakī, mūṛī murādī,",
            "ladhī lakha alakha jī, kaṁhiṁ āśiqa ālādī,",
            "sadā samādhī, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "वेद पढ़कर भी कोरे बहसबाज़ बनकर मूर्ख मर्म से वंचित रह गए,",
            "जागकर उन्होंने अपनी सच्ची नकद पूँजी को ज़रा भी नहीं परखा,",
            "किसी आनंद-विभोर आशिक़ ने ही अलख का लक्ष्य पा लिया—",
            "और, सामी कहते हैं, वह सदा समाधि में रहकर शांति-समता में बसता है!",
        ],
        "en": [
            "Reading Vedas only to argue, fools stayed blind to the core,",
            "Never waking to check their own real ready capital;",
            "Only one joyful lover found the mark of the Unseen—",
            "Forever in calm samadhi, says Saami, resting in quiet poise.",
        ],
        "poetic_hi": (
            "वेद पढ़ वादी बने मूर्ख मर्म खो बैठे,\n"
            "जाग अपनी नकद पूँजी भी न परख सके;\n"
            "किसी मगन आशिक़ ने अलख-लक्ष्य पा लिया—\n"
            "सदा समाधि में सामी शांति में टिके!"
        ),
        "poetic_en": (
            "Reading Vedas just to spar, fools miss the living marrow,\n"
            "Leaving ready wealth unchecked in debates dry and narrow.\n"
            "One glad lover caught the mark where the Unseen gleams bright—\n"
            "Ever in samadhi, bathed in quiet morning light."
        ),
        "explanation_hi": "आनंदित प्रेमी ('आशिक़ आलादी') को अलख का लक्ष्य विवाद से नहीं, जागकर अपनी पूँजी परखने से मिलता है।",
        "explanation_en": "Glad lovers claim what dry wranglers overlook: true capital inside quiet poise.",
    },
    {
        "uid": "saami_agyani_be_143",
        "sloka_num": 198,
        "orig_sloka_num": 143,
        "sub_section": "Agyani (Be)",
        "book_page": 171,
        "pdf_page": 186,
        "variants_note": "fn.1-2 चाअनि = समझनि; lover comes home, opens eyes, and sees the Beloved manifest",
        "lines_dev": [
            "वेदन बिगाड़े, कोड़िनि छॾिया कीतरा,",
            "पुहत चाअनि पद में, करी ॻंढि पाड़े,",
            "को आशिक़ आइयो घर में, लिव सां मनु लाड़े,",
            "अखियूं अघारे, परतख ॾिसे पीअ खे।",
        ],
        "lines_roman": [
            "vedana bigāṛe, koṛini chaɗiyā kītarā,",
            "puhata cāani pada meṁ, karī ɠaṁḍhi pāṛe,",
            "ko āśiqa āiyo ghara meṁ, liva sāṁ manu lāṛe,",
            "akhiyūṁ aghāre, paratakha ɗise pīa khe.",
        ],
        "hi": [
            "कोरे शास्त्र-पाठ और बहस में उलझकर करोड़ों लोगों ने अपना रास्ता बिगाड़ लिया,",
            "वे भेद-गाँठ डालकर ऊँचे पद को केवल अनुमान से समझना चाहते हैं,",
            "पर कोई आशिक़ लगन से मन को दुलराकर अपने ही घर में लौट आया—",
            "और आँखें खोलकर उसने प्रत्यक्ष प्रियतम के दर्शन कर लिए!",
        ],
        "en": [
            "Twisting scriptures out of shape, crores lost their footing,",
            "Trying to guess the high state while knotting divisions tighter;",
            "One lover coaxed his heart homeward with tender longing—",
            "Opening his eyes wide to behold the Beloved right in front of him!",
        ],
        "poetic_hi": (
            "शास्त्र-अर्थ बिगाड़ करोड़ों भटक रह गए,\n"
            "गाँठ डाल अनुमान से ऊँचा पद चाहे रहे;\n"
            "कोई आशिक़ लिव से मन मना घर लौट आया—\n"
            "आँखें खोल प्रत्यक्ष प्रियतम देख गए!"
        ),
        "poetic_en": (
            "Wrenching words apart, millions wrecked their own clean trail,\n"
            "Tying knots while guessing highs behind a heavy veil.\n"
            "One lover led his heart straight home on longing's gentle thread—\n"
            "Opening his eyes wide to see the Beloved bright and red!"
        ),
        "explanation_hi": "'अखियूं अघारे, परतख ॾिसे पीअ खे'—वेदों को उलझाकर बहस करने के बजाय घर लौटकर आँख खोलना ही सीधा दर्शन है।",
        "explanation_en": "Skip twisting texts—bring the heart home and open your eyes onto the Beloved.",
    },
    {
        "uid": "saami_agyani_be_144",
        "sloka_num": 199,
        "orig_sloka_num": 144,
        "sub_section": "Agyani (Be)",
        "book_page": 171,
        "pdf_page": 186,
        "variants_note": "learning makes one 'clever' to others while racing ten directions & missing one's own hut",
        "lines_dev": [
            "पढ़ी परझाई, सियाणो बणी सभु खे,",
            "माया कारण मन खे, दह दिस दौड़ाई,",
            "विही ॾिसे न पाण खे, मुंहं मड़हीअ पाई,",
            "जाॻियो जाॻाई, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "paṛhī parajhāī, siyāṇo baṇī sabha khe,",
            "māyā kāraṇa mana khe, daha disa dauṛāī,",
            "vihī ɗise na pāṇa khe, muṁhaṁ maṛahīa pāī,",
            "jāɠiyo jāɠāī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "पढ़-लिखकर और औरों को समझाकर वह सबकी नज़र में सयाना बन गया,",
            "पर माया की ख़ातिर अपने मन को दसों दिशाओं में दौड़ाता फिरता है,",
            "देह-कुटिया के भीतर मुँह मोड़कर ठहरकर स्वयं को नहीं देखता—",
            "सामी कहते हैं, जब वह जागकर स्वयं को जगा ले तभी सुखी हो सकता है!",
        ],
        "en": [
            "Reading and lecturing, he plays the clever sage for everyone,",
            "Yet sprints his mind across ten directions chasing wealth;",
            "Never pausing inside this body-hut to look at himself—",
            "Wake up and rouse yourself, says Saami, and peace arrives!",
        ],
        "poetic_hi": (
            "पढ़-पढ़ाकर सबके आगे सयाना बन गया,\n"
            "माया खातिर मन दसों दिशा दौड़ाता रहा;\n"
            "कुटिया भीतर ठहर ज़रा खुद को न देखे—\n"
            "जागकर खुद को जगा सामी सुखी हो जा!"
        ),
        "poetic_en": (
            "Reading and explaining, he looks clever to the town,\n"
            "Sending his wild mind ten ways chasing silver down.\n"
            "Never pausing indoors to catch one quiet look—\n"
            "Wake yourself awake, says Saami, past every book!"
        ),
        "explanation_hi": "'जाॻियो जाॻाई'—बाहर सबको उपदेश देने वाले को सबसे पहले अपने भीतर की नींद से जागना होगा।",
        "explanation_en": "Lecturing the town never wakes the lecturer; rouse yourself right inside your own hut.",
    },
]
