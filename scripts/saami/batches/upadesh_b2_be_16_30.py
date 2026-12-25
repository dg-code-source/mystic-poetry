#!/usr/bin/env python3
"""Batch 5.7z: Upadesh Part 2 (Be) #16-30 (san_0570.pdf pp.504-508, book pp.284-288).

CLOSES Chapter 14 (Upadesh — 193 verified slokas!) AND COMPLETES ALL OF
STEP 5.7 (Part 1 of san_0570, pp.16-508)! Highlights: dry bread of the Lord
(#16), dying while living (#17, #27), inner house of Lord (#22), shravana /
manana / nididhyasana (#23), four pillars of Guru (#26), and the stunning
caste-dissolving Advaita climax across waking/dream/sleep (#30)!
"""
from __future__ import annotations

CHAPTER_ID = "upadesh"
CHAPTER_UID = "saami_ang_14_upadesh"

CHAPTER_META_OVERRIDE: dict = {
    "genre_label": "उपदेश (अलिफ़/बे)",
    "title": "उपदेश प्रकरण: एक सूत्र वेद-क़ुरआन, भक्ति-ज्ञान अभेद एवं वर्ण-अतीत अद्वैत",
    "theme": "वेद-पुराण-क़ुरआन एकता, इश्क़-अक़्ल के दो पंख, मंदिर-मस्जिद अभेद, तुरीया व वर्ण-अतीत आत्म-बोध (भाग 1 व 2 सम्पूर्ण — 193 श्लोक)",
    "theme_en": "One Thread in Scriptures, Love & Reason, Bhakti-Gyan Oneness, Temple-Mosque Unity, Turiya & Beyond-Caste Selfhood (Parts 1 & 2 Complete — 193 slokas)",
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 223–288 (PDF pp. 443–508): Upadesh Part 1 Alif/Be (101 slokas) & Part 2 Alif/Be (92 slokas; #24 deferred, #46 & Be #11 print doublets) — 193 verified slokas",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (उपदेश भाग 1 व 2 — 193 प्रमाणित श्लोक, सम्पूर्ण)\n"
        "1. **एक सूत्र और दो पंख (भाग 1 अलिफ़/बे, 101 श्लोक)**: वेद, पुराण और क़ुरआन एक ही सूत में गुँथे हैं (#2); इश्क़ और अक़्ल पक्षी के दो समान पंख हैं (#5, #10); ससुई-केच यात्रा (#52), एक अक्षर बनाम बावन वर्ण (#54, #59), अगस्त्य मुनि (#65), और सामी का युगांतकारी उद्घोष—'भक्ति ज्ञान में भेद कोन्हीं कतर जेतिरो' (बे #17)।\n"
        "2. **मल्हार-देश, दिल की चाह व चार अवस्थाएँ (भाग 2 अलिफ़, 63 श्लोक)**: पूरब का मल्हार-देश (#9), दिलबर केवल दिल चाहता है (#10), मलीदा हो या सूखा टुकड़ा सदा शुक्र (#19), बेगमपुरा (#47), चौपड़ की जोड़ी (#51), घर में घर (#54), और मांडूक्य की चारों अवस्थाएँ—जाग्रत, स्वप्न, सुषुप्ति, तुरीया (#63)।\n"
        "3. **मंदिर-मस्जिद अभेद, श्रवण-मनन व वर्ण-अतीत शिखर (भाग 2 बे, 29 श्लोक)**: मंदिर और मस्जिद दोनों तेरे सहारे टिके हैं (#4), ख़ालिक़-ख़लक़ एकता (#9–10), पाखंडी साधुओं पर व्यंग्य (#14), श्रवण-मनन-निदिध्यासन (#23), और अंतिम श्लोक (#30) में चारों वर्णों से ऊपर उठकर 'जाग्रत-स्वप्न-सुषुप्ति में मैं वही एक हूँ' का उद्घोष।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_upadesh_b2_be_016",
        "sloka_num": 179,
        "orig_sloka_num": 16,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 284,
        "pdf_page": 504,
        "variants_note": "clean high-res scan on san_0570.pdf p.504",
        "lines_dev": [
            "चरिया नितु चवली, कोह पताईं काल कों,",
            "हूंदी बलु निरबलु थिएं, ख़्वाहिश रखी कोनी,",
            "खाई थीअ ख़ाविंद जो, रुखी सुकी रोटी,",
            "ईंदअ न मोटी, समो ही सामी चए।",
        ],
        "lines_roman": [
            "cariyā nitu cavalī, koha patāīṁ kāla koṁ,",
            "hūṁdī balu nirabalu thieṁ, ḵẖvāhiśa rakhī konī,",
            "khāī thīa ḵẖāviṁda jo, rukhī sukī roṭī,",
            "īṁdaa n moṭī, samo hī sāmī cae.",
        ],
        "hi": [
            "अरे बावले! रोज़ाना व्यर्थ बातें कर तू काल का इंतज़ार क्यों बिगाड़ता है?",
            "ताक़त रहते हुए भी बिना किसी लालसा के कमज़ोर जैसा शांत-विनम्र बन जा;",
            "अपने स्वामी की दी हुई रूखी-सूखी रोटी खाकर संतुष्ट रह—",
            "सामी कहते हैं, यह अनमोल समय फिर लौटकर नहीं आने वाला!",
        ],
        "en": [
            "Wild heart, why waste every hour chattering right up to Death's gate?",
            "Even while holding strength, stay gentle and free of extra wants;",
            "Eat whatever plain dry bread the Master hands you with peace—",
            "This precious season will never circle back again, says Saami!",
        ],
        "poetic_hi": (
            "पगले बक-झक नित्य करे, क्यों काल को बिगाड़,\n"
            "बल रहते निर्बल रहे, ख़्वाहिश दे सब झाड़;\n"
            "खा ले ख़ाविंद-हाथ से, रूखी-सूखी टूक—\n"
            "लौट न आवे समय सामी, अब न कर तू चूक!"
        ),
        "poetic_en": (
            "Why chatter every day away while Death ticks down the lane?\n"
            "Stay mild and empty-handed even when your muscles strain.\n"
            "Chew gladly on the dry plain loaf the Master lays in sight—\n"
            "This passing season never swings back round a second night."
        ),
        "explanation_hi": "बल रहते भी निष्काम बन, स्वामी की दी हुई रूखी-सूखी रोटी में संतुष्ट रहना समय का सदुपयोग है।",
        "explanation_en": "Stay desireless even while strong, grateful for plain dry bread while this season lasts.",
    },
    {
        "uid": "saami_upadesh_b2_be_017",
        "sloka_num": 180,
        "orig_sloka_num": 17,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 284,
        "pdf_page": 504,
        "variants_note": "clean high-res scan on san_0570.pdf p.504; die-while-living motif",
        "lines_dev": [
            "जीअंदी जगि मरणु, औखो ॼाणिनि आदमी,",
            "सामी चियो सतिगुरुअ, फ़तो करि हंकरु,",
            "उलटी ॾिसु अखिनि सां, परमेसरु पूरणु,",
            "अचणु अऔं वञणु, थींदअ कोन आकास जान।",
        ],
        "lines_roman": [
            "jīaṁdī jagi maraṇu, aukho ʝāṇini ādamī,",
            "sāmī ciyo satigurua, fato kari haṁkaru,",
            "ulaṭī ɗisu akhini sāṁ, paramesaru pūraṇu,",
            "acaṇu aauṁ vañaṇu, thīṁdaa kona ākāsa jāna.",
        ],
        "hi": [
            "साधारण लोग जीते-जी संसार की वासनाओं में मरना बड़ा कठिन समझते हैं,",
            "सामी कहते हैं, सद्गुरु ने समझाया है कि पहले अहंकार पर विजय पा ले;",
            "फिर आँखों को भीतर उलटकर उस पूर्ण परमेश्वर को देख—",
            "आकाश की भाँति तुझे भी कोई आना-जाना नहीं रहेगा!",
        ],
        "en": [
            "Ordinary folk think dying to ego while alive is too steep;",
            "The True Guru says: conquer arrogance first, says Saami!",
            "Then invert your gaze to behold the complete Supreme—",
            "And like open sky, coming and going vanish from you forever!",
        ],
        "poetic_hi": (
            "जीते-जी जग-मरण को, औखो मानें लोग,\n"
            "सामी सतिगुरु ने कहा, जीत ले अहं-रोग;\n"
            "उलट नयन देख ले, पूरण प्रभु-प्रकाश—\n"
            "आना-जाना कुछ नहीं, ज्यों निर्मल आकाश!"
        ),
        "poetic_en": (
            "Crowds call dying-while-alive a mountain far too tall;\n"
            "First beat your stubborn pride, the Guru counsels one and all.\n"
            "Turn eyes back in and greet the whole Lord gleaming calm and clear—\n"
            "Like spotless sky, no coming or departure stays left here."
        ),
        "explanation_hi": "अहंकार जीतकर अंतर्मुखी होते ही जीते-जी मुक्त होकर साधक आकाशवत् अचल बन जाता है।",
        "explanation_en": "Defeat pride and turn inward; dying while alive leaves you untouched like sky.",
    },
    {
        "uid": "saami_upadesh_b2_be_018",
        "sloka_num": 181,
        "orig_sloka_num": 18,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 284,
        "pdf_page": 504,
        "variants_note": "clean scan on san_0570.pdf p.504; footnote * glosses सहरी/शहरी variant",
        "lines_dev": [
            "गुरनि ॾसी घरी, प्रीत न करि पलाल सां,",
            "अची सतींदअ औचती, कालु तोखे क़हरी,",
            "इहा ॻाल्ह अनीती, समझी ॾिसु ठहरी,",
            "सामी सभु सहरी, साख ॾियन था संत सभु।",
        ],
        "lines_roman": [
            "gurani ɗasī gharī, prīta n kari palāla sāṁ,",
            "acī satīṁdaa aucatī, kālu tokhe qaharī,",
            "ihā ɠālha anītī, samujhī ɗisu ṭhaharī,",
            "sāmī sabhu saharī, sākha ɗiyana thā saṁta sabhu.",
        ],
        "hi": [
            "गुरुओं ने एक ही घड़ी की बात बताई है — भूसे जैसी नश्वर माया से प्रीत मत जोड़,",
            "वरना क्रूर काल अचानक आ टपकेगा और तुझे दबोच लेगा;",
            "ज़रा ठहरकर इस अखंड बात को अच्छी तरह समझ ले—",
            "सामी कहते हैं, सभी संत और आत्मज्ञानी यही सच्ची साखी देते हैं!",
        ],
        "en": [
            "The Guru pointed out the hour: stop loving hollow chaff!",
            "Crushing Death will spring upon you without warning;",
            "Pause still and grasp this undivided truth squarely—",
            "All awakened saints sign the exact same witness, says Saami!",
        ],
        "poetic_hi": (
            "गुरु ने दिखलाई घड़ी, भूसे न जोड़ो प्रीत,\n"
            "काल अचानक झपट लेगा, छोड़ सकल यह रीत;\n"
            "ठहर अखंड बात समझ, सामी ध्यान लगाय—\n"
            "संत सभी देत साख यही, निर्मल सहज-सुभाय!"
        ),
        "poetic_en": (
            "The Guru named the moment: quit giving your heart to straw;\n"
            "Death leaps straight out unannounced with sharp impartial claw.\n"
            "Hold still and take this undivided teaching in to stay—\n"
            "Every honest saint signs off the very same clear way."
        ),
        "explanation_hi": "नश्वर भूसे जैसी माया से मोह छोड़ना ही सभी संतों की एकमत सीख है।",
        "explanation_en": "Every saint agrees: let go of straw before unannounced Death grabs the bundle.",
    },
    {
        "uid": "saami_upadesh_b2_be_019",
        "sloka_num": 182,
        "orig_sloka_num": 19,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 285,
        "pdf_page": 505,
        "variants_note": "clean high-res scan on san_0570.pdf p.505",
        "lines_dev": [
            "विरलो को ॼाणे, मरमु मानुक देहि जो,",
            "जंहिंखे समझाई सतिगुरुअ, अंतरमुख आणी,",
            "सुतह सिदि सरूप सां, मौज मिली माणे,",
            "सांति पतु ताणे, सामी सुमेहिओ सेज ते।",
        ],
        "lines_roman": [
            "viralo ko ʝāṇe, maramu mānuka dehi jo,",
            "jaṁhiṁkhe samujhāī satigurua, aṁtaramukha āṇī,",
            "sutaha sidi sarūpa sāṁ, mauja milī māṇe,",
            "sāṁti patu tāṇe, sāmī sumehiyo seja te.",
        ],
        "hi": [
            "कोई विरला ही इस अमूल्य मनुष्य-देह का सच्चा मर्म जान पाता है,",
            "जिसे सद्गुरु ने अंतर्मुखी बनाकर भली-भाँति समझा दिया;",
            "वह स्वयं-सिद्ध स्वरूप से मिलकर सहज आनंद की मौज भोगता है—",
            "और, सामी कहते हैं, शांति की चादर तानकर निश्चिंत सेज पर सोता है!",
        ],
        "en": [
            "Only a rare soul knows the real secret of this human frame—",
            "Turned gently inward and coached clear by the True Guru;",
            "Meeting self-proven Being, he revels in quiet gladness,",
            "Pulling peace like a warm quilt across the bed, says Saami!",
        ],
        "poetic_hi": (
            "विरला कोई जान सके, मानुक देह का मर्म,\n"
            "सतगुरु अंतर मोड़ दे, समझाए शुद्ध धर्म;\n"
            "स्वतः सिद्ध सरूप मिल, मौजें सदा मनाय—\n"
            "शांति-चादर तान सामी, सोया सुख-सराय!"
        ),
        "poetic_en": (
            "Rare is the traveler who learns what human clay conceals—\n"
            "Turned inward by the Guru till the quiet truth reveals.\n"
            "He revels calm inside his own self-proven native grace—\n"
            "Drawing peace up like a blanket in his resting place."
        ),
        "explanation_hi": "मनुष्य-देह का सच्चा मर्म केवल अंतर्मुखी होकर शांति की सेज पर विश्राम पाने में है।",
        "explanation_en": "Turning inward unlocks the real point of human birth: restful peace in Being.",
    },
    {
        "uid": "saami_upadesh_b2_be_020",
        "sloka_num": 183,
        "orig_sloka_num": 20,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 285,
        "pdf_page": 505,
        "variants_note": "clean scan on san_0570.pdf p.505; footnote 1 glosses Meru/crown",
        "lines_dev": [
            "पुरकारत जो पेरु, सामी ॾसियो सतिगुरुअ,",
            "सही करि सुपने जो, करता आहे केरु,",
            "जाॻी कॾु अंदर मूं, अविद्या रूपु अंधेरु,",
            "सभु जो ॼाणी मेरु, पाणु वराई पीअ खे।",
        ],
        "lines_roman": [
            "purakārata jo peru, sāmī ɗasiyo satigurua,",
            "sahī kari supane jo, karatā āhe keru,",
            "jāɠī kaɗu aṁdara mūṁ, avidiyā rūpu aṁdheru,",
            "sabhu jo ʝāṇī meru, pāṇu varāī pīa khe.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने उस परम-कारण का सीधा रास्ता दिखा दिया:",
            "ठीक से परखकर देख — तेरे सपने को रचने वाला असली कर्ता कौन है?",
            "जागकर भीतर से अविद्या रूपी अँधेरे को निकाल बाहर फेंक—",
            "और सबके सिरमौर उस प्रियतम को जानकर अपने-आपको उसी में लीन कर दे!",
        ],
        "en": [
            "The True Guru showed the direct footstep to the First Cause, says Saami:",
            "Examine cleanly who actually directs the dream you watch!",
            "Wake up and sweep ignorance's darkness straight indoors away—",
            "Know the Crown of all things and fold yourself into the Beloved!",
        ],
        "poetic_hi": (
            "सतिगुरु दिखलाया पग वह, सामी परम-आधार,\n"
            "परख सही इस सपने का, कौन है रचनाहार;\n"
            "जाग अविद्या-तम काढ़ दे, अंतर से तत्काल—\n"
            "सबके सिरमौर जान पीउ, मिल जा परम-निहाल!"
        ),
        "poetic_en": (
            "The Guru marked the footprint straight back to the primal Cause:\n"
            "Check squarely who invents the dream behind your waking laws.\n"
            "Wake up and clear dark ignorance out of the inner room—\n"
            "Spot the Crown of all and fold back home past every gloom."
        ),
        "explanation_hi": "स्वप्न के असली कर्ता को पहचानकर अविद्या का तम दूर करने से प्रियतम में सहज लीनता हो जाती है।",
        "explanation_en": "Spot the Author behind the dream, clear out dark haze, and return home to the Beloved.",
    },
    {
        "uid": "saami_upadesh_b2_be_021",
        "sloka_num": 184,
        "orig_sloka_num": 21,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 285,
        "pdf_page": 505,
        "variants_note": "clean high-res scan on san_0570.pdf p.505",
        "lines_dev": [
            "लिनु लकायो ॻुझु, अंधनि खे अज़ग़ैब जो,",
            "सूखम संद साखी थी, ॿुधु बियाईअ री बुझु,",
            "पनी ॾिठी पाणखे, कूड़ी लुझ म लुझु,",
            "रमिज़ सचीअ में रुझु, त सीतलु थिएं सामी चए।",
        ],
        "lines_roman": [
            "linu lakāyo ɠujhu, aṁdhani khe azagaiba jo,",
            "sūkhama saṁda sākhī thī, ɓudhu biyāīa rī bujhu,",
            "panī ɗiṭhī pāṇakhe, kūṛī lujha ma lujhu,",
            "ramiza sacīa meṁ rujhu, ta sītalu thieṁ sāmī cae.",
        ],
        "hi": [
            "अदृश्य सत्ता ने अपनी गहरी लगन को अंधे लोगों से गुप्त ही छिपा रखा है,",
            "साक्षी बनकर बिना किसी द्वैत के उस अति सूक्ष्म मर्म को सुन और समझ;",
            "स्वयं को परखकर इस झूठी लड़ाई-झगड़े में बिल्कुल मत उलझ—",
            "सच्चे संकेत में मग्न हो जा, तभी तू शीतल-शांत होगा, सामी कहते हैं!",
        ],
        "en": [
            "The Unseen keeps its secret thread tucked away from blind eyes;",
            "Listen as pure Witness and grasp that fine point past duality;",
            "Check yourself straight—refuse to wrestle hollow quarrels!",
            "Steep inside the true hint and turn cool and peaceful, says Saami!",
        ],
        "poetic_hi": (
            "गुपत रखी है लगन वह, अंधों से अज़ग़ैब,\n"
            "साखी सुन अद्वैत में, समझ सूक्ष्म निज-भेद;\n"
            "झूठे झगड़े न उलझ रे, देख स्वयं को आप—\n"
            "सच्ची रमिज़ में रमा सामी, शांत होवे सब ताप!"
        ),
        "poetic_en": (
            "The Unseen keeps its deep spark hid from crowds with eyes clamped shut;\n"
            "Listen as Witness past all split where quiet truths take root.\n"
            "Skip picking phony street-fights just to prove yourself upright—\n"
            "Steep in the real hint and turn cool, says Saami, clear and light."
        ),
        "explanation_hi": "झूठे झगड़ों से बचकर अद्वैत साक्षी-भाव और सच्चे गुरु-संकेत में रमे रहने से चित्त शीतल होता है।",
        "explanation_en": "Skip fake fights; stay rooted in the true subtle hint for effortless coolness.",
    },
    {
        "uid": "saami_upadesh_b2_be_022",
        "sloka_num": 185,
        "orig_sloka_num": 22,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 286,
        "pdf_page": 506,
        "variants_note": "clean high-res scan on san_0570.pdf p.506",
        "lines_dev": [
            "प्रशनु परम सुंदरु, सिक कियो शंका धरी,",
            "कीअं मिली काई रही, अण ॾिठो दिलबरु,",
            "सामी ॾिनो सतिगुरुअ, ऐनु अभेदु उतरु,",
            "घर धणीअ जो घरु, घर में वसे घर धणी।",
        ],
        "lines_roman": [
            "praśanu parama suṁdaru, sika kiyo śaṁkā dharī,",
            "kīaṁ milī kāī rahī, aṇa ɗiṭho dilabaru,",
            "sāmī ɗino satigurua, ainu abhedu utaru,",
            "ghara dhaṇīa jo gharu, ghara meṁ vase ghara dhaṇī.",
        ],
        "hi": [
            "प्रेम-लगन में जिज्ञासा धरकर शिष्य ने बड़ा ही सुंदर प्रश्न पूछा:",
            "उस अदृश्य दिलबर से भेंट कैसे हो और वह सदा साथ कैसे रहे?",
            "सामी कहते हैं, सद्गुरु ने एक ही अभेद और सीधा उत्तर दे दिया—",
            "यह घर उसी घर-स्वामी का घर है, और घर-स्वामी स्वयं इसी घर के भीतर बसा है!",
        ],
        "en": [
            "Longing asked a supremely lovely question carrying honest doubt:",
            "'How do I meet the unseen Beloved and stay close forever?'",
            "The True Guru offered one seamless, direct reply, says Saami—",
            "'This house belongs to the House-Owner, and He dwells right inside it!'",
        ],
        "poetic_hi": (
            "प्रश्न बड़ा सुंदर किया, लगन-शंका के संग,\n"
            "कैसे मिले अनदेखा पिया, रहे सदा इक-रंग;\n"
            "सतगुरु दीना सामी तब, अभेद उत्तर धार—\n"
            "घर धणी का यह घर है, घर में बसे करतार!"
        ),
        "poetic_en": (
            "Love framed a lovely question in an earnest student's voice:\n"
            "'How shall I meet the Unseen Friend and keep Him as my choice?'\n"
            "One seamless answer settled all, says Saami, crisp and bright:\n"
            "'The house is the Owner's house, and He stays inside tonight.'"
        ),
        "explanation_hi": "शिष्य की जिज्ञासा पर गुरु का अद्वैत सूत्र: शरीर ही स्वामी का घर है और वही इसमें निवास करता है।",
        "explanation_en": "No search across cities is needed: the Owner occupies His own house right here.",
    },
    {
        "uid": "saami_upadesh_b2_be_023",
        "sloka_num": 186,
        "orig_sloka_num": 23,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 286,
        "pdf_page": 506,
        "variants_note": "clean scan on san_0570.pdf p.506; footnotes 1-3 gloss Vedantic shravana/manana/nididhyasana!",
        "lines_dev": [
            "श्रवणु, मननु, निदियासु, आहे जंहिंजी आसरे,",
            "तंहिंखे ॾिसी तदरूपु थी, को नेही पुरखु निरासु,",
            "थाई गुरगम गियान खे, करे अनन अभियासु,",
            "सुख सरूप में वासु, सामी सो समझे करे।",
        ],
        "lines_roman": [
            "śravaṇu, mananu, nidiyāsu, āhe jaṁhiṁjī āsare,",
            "taṁhiṁkhe ɗisī tadarūpu thī, ko nehī purakhu nirāsu,",
            "thāī guragama giyāna khe, kare anana abhiyāsu,",
            "sukha sarūpa meṁ vāsu, sāmī so samujhe kare.",
        ],
        "hi": [
            "जिसके सहारे वेदांत के श्रवण, मनन और निदिध्यासन (गहन ध्यान) सधते हैं,",
            "कोई निष्काम प्रेमी पुरुष उसी को देखकर उसके अनुरूप हो जाता है;",
            "गुरुगम-ज्ञान में स्थित होकर वह एकनिष्ठ अभ्यास करता रहता है—",
            "और, सामी कहते हैं, समझपूर्वक आनंद-स्वरूप में ही अपना निवास बना लेता है!",
        ],
        "en": [
            "On whose support rest hearing, reflection, and deep steady meditation,",
            "A selfless loving soul gazes on Him and grows into that very likeness;",
            "Grounded in Guru-wisdom, practicing single-pointed focus—",
            "He makes his lasting home right inside Joy's own Being, says Saami!",
        ],
        "poetic_hi": (
            "श्रवण, मनन, निदियास सब, जिसके आसरे होय,\n"
            "नेही पुरुष निरास हो, तदरूप बने सोय;\n"
            "गुरगम-ज्ञान अनन्य रख, करे अटल अभ्यास—\n"
            "सुख-सरूप में सामी बस, पावे सहज निवास!"
        ),
        "poetic_en": (
            "Hearing, weighing, settling deep—all rest upon one Ground;\n"
            "A selfless lover turns into the very Light he found.\n"
            "Steeped in Guru-wisdom with unbroken steady care—\n"
            "He builds his home in Being's joy, says Saami, anchored there."
        ),
        "explanation_hi": "वेदांत के तीन सोपान—श्रवण, मनन, निदिध्यासन—अनन्य अभ्यास से आनंद-स्वरूप में निवास कराते हैं।",
        "explanation_en": "Hearing, reflection, and steady meditation flower into permanent abode in joy.",
    },
    {
        "uid": "saami_upadesh_b2_be_024",
        "sloka_num": 187,
        "orig_sloka_num": 24,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 286,
        "pdf_page": 506,
        "variants_note": "clean high-res scan on san_0570.pdf p.506",
        "lines_dev": [
            "रखी जन रज़ा, परची पांहिंजे सिर ते,",
            "सी क़ुरनी कों फ़ारक़ु थिआ, छॾी लोक लजा,",
            "कंहिंजी कान्हि कीनकी, सामी चए सज़ा,",
            "मिली कन मज़ा, परचिंता री पीअ सां।",
        ],
        "lines_roman": [
            "rakhī jana razā, paracī pāṁhiṁje sira te,",
            "sī quranī koṁ fāraqu thiā, chaɗī loka lajā,",
            "kaṁhiṁjī kānhi kīnakī, sāmī cae sazā,",
            "milī kana mazā, paraciṁtā rī pīa sāṁ.",
        ],
        "hi": [
            "जिन भक्तों ने ईश्वरीय रज़ा को प्रेम से अपने सिर-माथे पर रख लिया,",
            "वे लोक-लाज छोड़कर सारी चिंताओं और उलझनों से आज़ाद हो गए;",
            "सामी कहते हैं, फिर उन पर किसी प्रकार का दंड या डर लागू नहीं होता—",
            "और दूसरों की फ़िक्र से मुक्त होकर वे प्रियतम के संग आनंद मनाते हैं!",
        ],
        "en": [
            "Those who gladly place Divine Will upon their own brow,",
            "Drop fear of public gossip and walk free of heavy worry;",
            "Zero penalty or dread can touch them anymore, says Saami—",
            "Clean of fretting over others, they relish sweet joy with the Friend!",
        ],
        "poetic_hi": (
            "रज़ा रखी जिन शीश पर, प्रेम-प्रतीति धार,\n"
            "लोक-लाज छोड़ फ़ारिग़, टूटा चिंता-भार;\n"
            "न कोई सज़ा न डर सामी, रहा किसी का पास—\n"
            "परचिंता बिन पीअ संग, लूटे मौज-हुलास!"
        ),
        "poetic_en": (
            "Place Divine Will gladly on the forehead with full trust,\n"
            "And fear of neighborhood gossip blows off like harmless dust.\n"
            "Zero dread or sentence reaches souls made clean of fret—\n"
            "Drinking carefree gladness beside the Friend they met."
        ),
        "explanation_hi": "ईश्वर की रज़ा को सहर्ष स्वीकारने वाले लोक-लाज और परचिंता से मुक्त हो आनंद में रहते हैं।",
        "explanation_en": "Resting in Divine Will shakes off public fear and frees the heart for glad union.",
    },
    {
        "uid": "saami_upadesh_b2_be_025",
        "sloka_num": 188,
        "orig_sloka_num": 25,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 287,
        "pdf_page": 507,
        "variants_note": "clean scan on san_0570.pdf p.507; footnotes 1-2 gloss sun & soaring wish",
        "lines_dev": [
            "जाॻी बिना जहांनु, पुले कीन परम जो,",
            "समझी को सामी चए, नेही निर अभिमानु,",
            "ॾिठो जंहिं अखिनि सां, उलटी अनीत भानु,",
            "छॾी आस उतानु, इसथित थियो आकास जान।",
        ],
        "lines_roman": [
            "jāɠī binā jahānu, pule kīna parama jo,",
            "samujhī ko sāmī cae, nehī nira abhimānu,",
            "ɗiṭho jaṁhiṁ akhini sāṁ, ulaṭī anīta bhānu,",
            "chaɗī āsa utānu, isathita thiyo ākāsa jāna.",
        ],
        "hi": [
            "भीतर से जागे बिना यह सारा संसार परम सत्ता की सुधि नहीं पा सकता,",
            "सामी कहते हैं, कोई निरभिमानी प्रेमी ही इस सत्य को समझ पाता है;",
            "जिसने अपनी आँखें उलटकर उस अखंड ज्ञान-सूर्य को देख लिया—",
            "वह सारी उतावली आशाएँ छोड़ आकाश की भाँति अडिग स्थिर हो गया!",
        ],
        "en": [
            "Without waking up, the whole world misses the pulse of the Supreme;",
            "Only an egoless lover truly gets the point, says Saami—",
            "Inverting sight to behold the undivided Sun directly,",
            "Dropping feverish wishes to rest unmoved like the sky!",
        ],
        "poetic_hi": (
            "बिन जागे यह जगत न, पावे परम-निशान,\n"
            "सामी समझे सोइ जो, नेही निर-अभिमान;\n"
            "उलट नयन देखा जिसने, अखंड सूरज-धार—\n"
            "आस-उमंगें छोड़ हुआ, थिर आकाश अपार!"
        ),
        "poetic_en": (
            "Half-asleep, the crowd sails straight past the Supreme unseen;\n"
            "Only humble love grasps plainly what the signs all mean.\n"
            "Eyes flipped inward catch the undivided morning sun—\n"
            "Feverish wishes dropped away, rock-still like sky undone."
        ),
        "explanation_hi": "अभिमान-रहित जागृति से ज्ञान-सूर्य दिखता है और साधक आकाशवत् अडिग हो जाता है।",
        "explanation_en": "Egoless waking catches the inner Sun and steadies the heart like open sky.",
    },
    {
        "uid": "saami_upadesh_b2_be_026",
        "sloka_num": 189,
        "orig_sloka_num": 26,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 287,
        "pdf_page": 507,
        "variants_note": "clean high-res scan on san_0570.pdf p.507; four means taught by Guru",
        "lines_dev": [
            "सतिगुरु साधन चारु, चिया सुख सरूप जा,",
            "सिक, समुझ, विसाहु, सचु, हरजसु हिरदे धार,",
            "पहुंचांदअ पाणेहीं, दोसाणी दरबारि,",
            "निथरी लिनु निहारि, त सीतलु थिएं सामी चए।",
        ],
        "lines_roman": [
            "satiguru sādhana cāru, ciyā sukha sarūpa jā,",
            "sika, samujha, visāhu, sacu, harajasu hirade dhāra,",
            "pahuṁcāṁdaa pāṇehīṁ, dosāṇī darabāri,",
            "nitharī linu nihāri, ta sītalu thieṁ sāmī cae.",
        ],
        "hi": [
            "सद्गुरु ने आनंद-स्वरूप प्राप्ति के ये चार मुख्य साधन बताए हैं:",
            "लगन, विवेक-समझ, अटूट विश्वास और सच्चाई — तथा हृदय में हरि-यश धारण कर;",
            "ये अपने-आप तुझे प्रियतम के दरबार तक पहुँचा देंगे—",
            "निर्मल लगन से भीतर निहार, तभी तू शीतल-शांत होगा, सामी कहते हैं!",
        ],
        "en": [
            "The True Guru named four plain doors into joyful Being:",
            "Longing, discernment, trust, and truth—holding God's praise in the heart;",
            "Together they carry you straight to the Beloved's court unasked—",
            "Gaze cleanly in with settled love and turn cool and calm, says Saami!",
        ],
        "poetic_hi": (
            "सतगुरु साधन चार कहे, सुख-सरूप की राह,\n"
            "सिक, समझ, विश्वास, सच, हरजस हृदय-चाह;\n"
            "आप पहुँचा देंगे ये, पीतम के दरबार—\n"
            "निथरी लगन निहार सामी, शीतल परम-विचार!"
        ),
        "poetic_en": (
            "Four straight means the Guru gave to open Being's joy:\n"
            "Longing, wit, firm trust, and truth with praise inside to buoy.\n"
            "They carry you right up the steps inside the Lover's court—\n"
            "Look clean in steady peace, says Saami, safe in quiet port."
        ),
        "explanation_hi": "सिक, समझ, विश्वास, सच और हरि-यश—ये चारों साधन स्वतः प्रियतम के दरबार पहुँचाते हैं।",
        "explanation_en": "Longing, wit, trust, and honesty carry the seeker straight to the Beloved's court.",
    },
    {
        "uid": "saami_upadesh_b2_be_027",
        "sloka_num": 190,
        "orig_sloka_num": 27,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 287,
        "pdf_page": 507,
        "variants_note": "clean high-res scan on san_0570.pdf p.507; pair with #17",
        "lines_dev": [
            "जीअंदी जगि मरणु, औखो ॼाणिनि आदमी,",
            "सामी चियो सतिगुरुअ, तूं बोजु पंडु न खणु,",
            "उलटी ॾिसु अखिनि सां, परमेसरु पूरणु,",
            "अचणु अऔं वञणु, आहे जंहिंजे कोनको।",
        ],
        "lines_roman": [
            "jīaṁdī jagi maraṇu, aukho ʝāṇini ādamī,",
            "sāmī ciyo satigurua, tūṁ boju paṁḍu n khaṇu,",
            "ulaṭī ɗisu akhini sāṁ, paramesaru pūraṇu,",
            "acaṇu aauṁ vañaṇu, āhe jaṁhiṁje konako.",
        ],
        "hi": [
            "दुनिया के लोग जीते-जी अहं-मरण को बड़ा कठिन मानते हैं,",
            "सामी कहते हैं, सद्गुरु ने समझाया है कि तू व्यर्थ की चिंता का बोझ मत उठा;",
            "आँखें उलटकर भीतर उस पूर्ण परमेश्वर को देख ले—",
            "जिसके भीतर न कोई आना है और न कोई जाना!",
        ],
        "en": [
            "Folks call dying-while-living a climb far too hard to manage;",
            "The True Guru says: stop hauling needless bundles, says Saami!",
            "Turn your eyes inward to behold the whole Supreme—",
            "Inside whom neither coming nor going exists at all!",
        ],
        "poetic_hi": (
            "जीते-जी मरना कठिन, जग जाने अंजान,\n"
            "सामी सतगुरु ने कहा, बोझ न ढो नादान;\n"
            "उलट नयन देख ले, पूरण प्रभु-प्रकाश—\n"
            "आना-जाना कुछ नहीं, अखंड निज-आवास!"
        ),
        "poetic_en": (
            "People tremble at ego-death as though the road were sheer;\n"
            "Just set the heavy pack back down, the Guru speaks so clear.\n"
            "Flip sight indoors to meet the whole Supreme before your face—\n"
            "No entrance door, no exit gate sits inside His embrace."
        ),
        "explanation_hi": "व्यर्थ का बोझ छोड़कर अंतर्मुखी होते ही आवागमन-रहित पूर्ण परमेश्वर दिखता है।",
        "explanation_en": "Drop the useless pack and look within to meet the Whole beyond birth and exit.",
    },
    {
        "uid": "saami_upadesh_b2_be_028",
        "sloka_num": 191,
        "orig_sloka_num": 28,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 288,
        "pdf_page": 508,
        "variants_note": "clean high-res scan on san_0570.pdf p.508; weaver's loom/shuttle imagery",
        "lines_dev": [
            "छॾि बाहरि जी बाण, सामी चियो सतिगुरुअ,",
            "डाडर जियानि पाणखे, ताणी मंझि न ताण,",
            "उलटी लहु अंदर मूं, किमिआ ख़ुशीअ जी खाण,",
            "मिली मौजां माण, सुतह सिदि सरूप सां।",
        ],
        "lines_roman": [
            "chaɗi bāhari jī bāṇa, sāmī ciyo satigurua,",
            "ḍāḍara jiyāni pāṇakhe, tāṇī maṁjhi n tāṇa,",
            "ulaṭī lahu aṁdara mūṁ, kimiā ḵẖuśīa jī khāṇa,",
            "milī maujāṁ māṇa, sutaha sidi sarūpa sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सद्गुरु ने समझाया है कि अब बाहर भटकने की आदत छोड़ दे,",
            "नासमझ की तरह अपने-आपको व्यर्थ के ताने-बाने में खींचकर मत बाँध;",
            "उलटकर भीतर से उस ख़ुशी की असली खान और रसायन खोज ले—",
            "और स्वयं-सिद्ध स्वरूप से मिलकर सहज आनंद की मौज भोग!",
        ],
        "en": [
            "Quit your habit of hunting outdoors, the Guru warned, says Saami;",
            "Stop stretching yourself blindly across the loom of useless worry;",
            "Turn back indoors to mine the rich alchemy of pure joy—",
            "And revel free inside self-proven Being!",
        ],
        "poetic_hi": (
            "बाहर भटकन आदतें, सामी सतगुरु बोल,\n"
            "जंजाल ताने में अपने, आप न खींच अड़ोल;\n"
            "उलट भीतर पा ले तू, ख़ुशी-किमिया खान—\n"
            "स्वतः सिद्ध सरूप मिल, मौजें सदा बखान!"
        ),
        "poetic_en": (
            "Break the old habit of running outside, the Guru said aloud;\n"
            "Quit stretching yourself across the loom of anxious worldly crowd.\n"
            "Turn back inside to strike the gold-mine of effortless delight—\n"
            "Reveling free with self-proven Being in calm open light."
        ),
        "explanation_hi": "बाहर दौड़ने की आदत छोड़ भीतर देखने पर ख़ुशी की अक्षय खान और स्वरूप-आनंद मिलता है।",
        "explanation_en": "Turn back from outward habit to mine joy's boundless alchemy right inside.",
    },
    {
        "uid": "saami_upadesh_b2_be_029",
        "sloka_num": 192,
        "orig_sloka_num": 29,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 288,
        "pdf_page": 508,
        "variants_note": "clean scan on san_0570.pdf p.508; footnotes 1-2 gloss talk & foulness",
        "lines_dev": [
            "हर हर हथु न पा, गंद छूहंदी न छुटे,",
            "सामी चियो सतिगुरुअ, वेंदी खे मोटा,",
            "उलटी ॾिठो अखिनि सां, अचरजु बोली पा,",
            "कितरो ख़ैरु ख़ुदा, लथी काणि कुचीर जी।",
        ],
        "lines_roman": [
            "hara hara hathu n pā, gaṁda chūhaṁdī n chuṭe,",
            "sāmī ciyo satigurua, veṁdī khe moṭā,",
            "ulaṭī ɗiṭho akhini sāṁ, acaraju bolī pā,",
            "kitaro ḵẖairu ḵẖudā, lathī kāṇi kucīra jī.",
        ],
        "hi": [
            "बार-बार इस गंदगी (मोह) में हाथ मत डाल, एक बार लग गई तो आसानी से नहीं छूटती,",
            "सामी कहते हैं, सद्गुरु ने चेतावनी दी कि बीतते समय से मुड़कर संभल जा;",
            "आँखें भीतर उलटते ही उस अचरज-वाणी का साक्षात्कार हो गया—",
            "और ख़ुदा की बड़ी कृपा से सारी मलिनता की कड़वाहट और पीड़ा उतर गई!",
        ],
        "en": [
            "Keep your hand out of that sticky muck—once smeared, it clings hard;",
            "Turn back from wasted wandering, the Guru urged, says Saami;",
            "One inward look unveiled that astonishing silent voice—",
            "And by God's wide grace, every trace of filth dropped off!",
        ],
        "poetic_hi": (
            "बार-बार न हाथ डाल, छूते गंद न छूट,\n"
            "सामी सतगुरु कह गए, लौट संभल अटूट;\n"
            "उलट नयन अचरज लखा, बोली अगम-समान—\n"
            "ख़ुदा ख़ैर से उतर गई, सब मैल-कुचीर आन!"
        ),
        "poetic_en": (
            "Stop dipping fingers in sticky pitch—once coated, it holds tight;\n"
            "Turn back before more daylight slides away into the night.\n"
            "One inward glance caught the wonder-voice ringing crystal clear—\n"
            "And grace washed every bitter stain right off the heart right here."
        ),
        "explanation_hi": "माया-मोह की गंदगी से मुड़कर भीतर देखने से ईश्वर की कृपा समस्त मलिनता धो देती है।",
        "explanation_en": "One inward turn drops grime away under God's gentle mercy.",
    },
    {
        "uid": "saami_upadesh_b2_be_030",
        "sloka_num": 193,
        "orig_sloka_num": 30,
        "sub_section": "Upadesh Part 2 (Be)",
        "book_page": 288,
        "pdf_page": 508,
        "variants_note": "GRAND FINALE of Upadesh & ALL OF Step 5.7 (Part 1, p.508; p.509 = Part 3 divider)! Castes erased across waking/dream/sleep!",
        "lines_dev": [
            "आहियां ओहोई, जागरत, सुपन, सुषुप्ति में,",
            "ब्राह्मण, क्षत्री, शूद्र, वैश्य, सामी सॾी कोन,",
            "कॾी मतीस कीनकी, ॾुलम खाई रोई,",
            "लउकार कती लोई, अजी न अनीथ अन री।",
        ],
        "lines_roman": [
            "āhiyāṁ ohoī, jāgarata, supana, suṣupti meṁ,",
            "brāhmaṇa, kṣatrī, śūdra, vaiśya, sāmī saɗī kona,",
            "kaɗī matīsa kīnakī, ɗulama khāī roī,",
            "laukāra katī loī, ajī n anītha ana rī.",
        ],
        "hi": [
            "जाग्रत, स्वप्न और सुषुप्ति — तीनों अवस्थाओं में मैं वही एक शुद्ध चेतन हूँ,",
            "सामी कहते हैं, मुझे कोई ब्राह्मण, क्षत्रिय, शूद्र या वैश्य कहकर न पुकारे;",
            "अपने मन से ये सारे भेद और रोने-धोने के जुल्म निकाल बाहर कर—",
            "वरना मालवी कंबल (माया) बुनते-बुनते तू उस अखंड सत्य को नहीं पा सकेगा!",
        ],
        "en": [
            "I am that very One across waking, dreaming, and deep sleep!",
            "Call me neither Brahmin, warrior, trader, nor laborer, says Saami;",
            "Toss out those rigid labels and stop weeping beneath their yoke—",
            "Otherwise weaving coarse cloth forever, you miss the undivided whole!",
        ],
        "poetic_hi": (
            "मैं वही इक जाग्रत-स्वप्न, सुषुप्ति बीच समान,\n"
            "ब्राह्मण-क्षत्री-वैश्य-शूद्र, सामी न कोई नाम;\n"
            "काढ़ मिटा दे द्वेष-रोदन, मन का कठिन विकार—\n"
            "माया-कंबल बुनता रहे, पावे न अनीत-पार!"
        ),
        "poetic_en": (
            "I am that very One through waking, dream, and dreamless sleep;\n"
            "Skip Brahmin, warrior, merchant, laborer—zero tags to keep.\n"
            "Clear cruel divisions from your chest and drop the grieving moan,\n"
            "Before coarse blankets weave you shut outside the Undivided Throne."
        ),
        "explanation_hi": "उपदेश का चरम शिखर: चारों वर्णों से परे जाग्रत-स्वप्न-सुषुप्ति में एक ही अद्वैत आत्म-चेतना विद्यमान है।",
        "explanation_en": "Saami's finale to Part 1 erases all four castes: one unchanged Self shines across waking, dream, and sleep.",
    },
]
