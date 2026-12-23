#!/usr/bin/env python3
"""Batch 5.3e: Murkha (Be) #25-51 (san_0570.pdf pp.111-119, book pp.96-104).

Closes the Murkha chapter (120 authenticated slokas: Alif #1-69 + Be #1-51).
Note: san_0570 p.111 (book p.96) prints '(25)' twice before '(26)' and then jumps
to '(28)' on p.112. All 27 distinct slokas are preserved sequentially with
chapter sloka_num 94..120 and exact printed orig_sloka_num ('25a', '25b', 26, 28..51).
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "murkha"
CHAPTER_UID = "saami_ang_07_murkha"

CHAPTER_META_OVERRIDE = {
    "title": "मूरख प्रकरण 1: अमोलकु आहे, माणकु देही दीप रतनु",
    "theme": "मूढ़ मन की चेतावनी, मानव-जन्म का मूल्य और विवेक (सम्पूर्ण: अलिफ़ 1–69 व बे 1–51)",
    "theme_en": "Warnings to the Deluded Mind and Value of Human Birth (Complete: Alif #1–69 & Be #1–51)",
    "source_ref": "san_0570 Part 1, book pp. 65–104 (PDF pp. 80–119), Murkha (Alif #1–69, Be #1–51)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (मूरख सम्पूर्ण: अलिफ़ 1–69 व बे 1–51)\n"
        "1. **अमोलक माणक और घर में राम (अलिफ़ 1–21)**: अमूल्य आत्म-मणि को छोड़कर बाहर खोजना और हठ में विष खाना मूढ़ मन की भूल है।\n"
        "2. **सत्य का एक अक्षर और शह-रग की निकटता (अलिफ़ 22–69)**: काग़ज़ों और कोरे पांडित्य से परे जो प्रभु कंठ की शह-रग से भी पास है, उसे भीतर के मेहराण में उतरकर जाना जाता है।\n"
        "3. **बेहद बेगम पुर और लैला-मजनूं की मस्ती (बे 1–24)**: राणा-राव-मज़दूर सबको मिट्टी करने वाले काल से जागने और 'बेहद बेगम पुर' का सम्राट बनने का आह्वान।\n"
        "4. **रस्सी-सर्प भ्रम, तुरीय तत्त्व और पक्की प्रीति (बे 25–51)**: अद्वैत का प्रसिद्ध रस्सी-सर्प उदाहरण, भय और वाद-विवाद की निरर्थकता, जीव-ब्रह्म की सीवन-रहित तुरीय अवस्था और अंततः सतगुरु प्रदत्त विश्राम-स्थल व पक्की प्रीति पर 'मूरख' प्रकरण की पूर्णता होती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_murkha_be_025a",
        "sloka_num": 94,
        "orig_sloka_num": "25a",
        "sub_section": "Murkha (Be)",
        "book_page": 96,
        "pdf_page": 111,
        "variants_note": "p.111 prints '(25)' twice (first of two); faint final glyph in line 1 read as 'देह' matching #24 and beast-rebirth contrast; fn.1 परबता = जबल",
        "lines_dev": [
            "मूरख करे ममत, कोह न माणक देह खे,",
            "मिली वठु महबूब सां, छॾी हठु हरकत,",
            "मतां अची ओचिति, कालु हणेई लत,",
            "पोइ पवीं परबता, पसूं थी सामी चए।",
        ],
        "lines_roman": [
            "mūrakha kare mamata, kohu na māṇaka deha khe,",
            "milī vaṭhu mahabūba sāṁ, chaɗī haṭhu harakata,",
            "matāṁ acī ociti, kālu haṇeī lata,",
            "poi pavīṁ parabatā, pasūṁ thī sāmī cae.",
        ],
        "hi": [
            "अरे मूर्ख! ममता करता रहता है, इस माणक जैसी देह का लाभ क्यों नहीं लेता?",
            "हठ और व्यर्थ की शरारत-उतावली छोड़कर प्रियतम से जाकर मिल ले,",
            "कहीं ऐसा न हो कि अचानक आकर काल तुझे एक ठोकर (लात) मार दे—",
            "फिर, सामी कहते हैं, पशु बनकर बीहड़ पहाड़ों में भटकना पड़ेगा!",
        ],
        "en": [
            "Fool caught in clinging, why not prize this ruby body?",
            "Drop stubborn mischief and go unite with the Beloved;",
            "Lest sudden Death swing round and deliver a sharp kick—",
            "Sending you wandering wild mountains, says Saami, born a beast.",
        ],
        "poetic_hi": (
            "ममता में भूले मूर्ख! माणक-देह को क्यों न जाने?\n"
            "हठ और ऊधम छोड़ अभी महबूब से मिल ले रे;\n"
            "कहीं अचानक काल आकर ठोकर एक न मार दे—\n"
            "फिर सामी पशु बन पहाड़ों में भटकना ही रह जाए!"
        ),
        "poetic_en": (
            "Fool lost in hoarding, why waste this ruby human frame?\n"
            "Drop stubborn folly—meet the Beloved without blame!\n"
            "Lest sudden Death step in and strike one fatal blow,\n"
            "Casting you through rocky hills as beasts wander low."
        ),
        "explanation_hi": "'पसूं थी परबता'—मानव-देह की दुर्लभता बताने के लिए सामी सीधे देशी मुहावरे का प्रयोग करते हैं: यदि आज अवसर चूके तो कल पशु-योनि के जंगल इंतजार कर रहे हैं।",
        "explanation_en": "Saami speaks bluntly in local idiom: miss the ruby window of human awareness, and wild hillsides await the next round.",
    },
    {
        "uid": "saami_murkha_be_025b",
        "sloka_num": 95,
        "orig_sloka_num": "25b",
        "sub_section": "Murkha (Be)",
        "book_page": 96,
        "pdf_page": 111,
        "variants_note": "second sloka printed '(25)' on p.111 (printer then numbers next as '(26)' and skips '(27)'); 'सरदिस' = supreme homeland",
        "lines_dev": [
            "मूरख घड़ी घात, कोह न माणक देह खे,",
            "मिली वठु महबूब सां, लाई लिव लिलाट,",
            "मतां अची ओचिति, हणेई कालु चमाट,",
            "पोइ न लहंदीं वाट, सामी चए सरदिस जी।",
        ],
        "lines_roman": [
            "mūrakha ghaṛī ghāta, kohu na māṇaka deha khe,",
            "milī vaṭhu mahabūba sāṁ, lāī liva lilāṭa,",
            "matāṁ acī ociti, haṇeī kālu camāṭa,",
            "poi na lahaṁdīṁ vāṭa, sāmī cae saradisī jī.",
        ],
        "hi": [
            "दांव-घात गढ़ने वाले मूर्ख! इस माणक जैसी देह से लाभ क्यों नहीं उठाता?",
            "अपने भाल-हृदय में ध्यान की लगन जोड़कर प्रियतम से मिल ले,",
            "कहीं अचानक आकर काल तुझे एक करारा तमाचा न जड़ दे—",
            "फिर, सामी कहते हैं, तुझे अपने असली देश (सरदेस) की राह तक न मिलेगी!",
        ],
        "en": [
            "Fool plotting traps and angles, why waste this ruby body?",
            "Fix steady devotion at your brow and meet the Beloved;",
            "Lest sudden Death swing out and deal a stinging slap—",
            "Leaving you unable to find, says Saami, the road back home.",
        ],
        "poetic_hi": (
            "घात-दांव गढ़ते मूर्ख! माणक-तन क्यों खोते?\n"
            "लिलाट पर लिव जोड़ महबूब से मिल लो रे;\n"
            "अचानक आकर काल कहीं तमाचा न जड़ दे—\n"
            "फिर सामी अपने असली देश की राह न पाओगे!"
        ),
        "poetic_en": (
            "Scheming every angle, fool, why spend this ruby clay?\n"
            "Steady longing at your brow—go meet the Beloved today!\n"
            "Lest sudden Death land one hard slap across your face,\n"
            "Blinding you forever to the road back to your place."
        ),
        "explanation_hi": "चालाकी और दाँव-पेंच केवल बाहर चलते हैं; काल के थप्पड़ से पहले भाल-केंद्र में लगन जोड़ लेना ही घर लौटने का एकमात्र नक्शा है।",
        "explanation_en": "Clever schemes never hold off Time's slap; steady inner devotion is the sole map back to the true homeland.",
    },
    {
        "uid": "saami_murkha_be_026",
        "sloka_num": 96,
        "orig_sloka_num": 26,
        "sub_section": "Murkha (Be)",
        "book_page": 96,
        "pdf_page": 111,
        "variants_note": "printer jumps from '(26)' directly to '(28)' on p.112; fn.2 वॻी = हल करे; fn.3 रतॻी = रत जा ॻोड़ा (tears of blood)",
        "lines_dev": [
            "करी नाह लगी, मूरख कोद न तनु रतनु,",
            "मिली वठु महबूब सां, साधूअ संगि लगी,",
            "अजुकल अची ओचिति, वलंदुइ कालु वॻी,",
            "रुअंदीं पोइ रतॻी, सजु लथी सामी चए।",
        ],
        "lines_roman": [
            "karī nāha lagī, mūrakha koda na tanu ratanu,",
            "milī vaṭhu mahabūba sāṁ, sādhūa saṁgi lagī,",
            "ajukala acī ociti, valaṁdui kālu vaɠī,",
            "ruaṁdīṁ poi rataɠī, saju lathī sāmī cae.",
        ],
        "hi": [
            "व्यर्थ के प्रपंच में फँसकर, मूर्ख इस रत्न-शरीर का सच्चा आनंद क्यों नहीं लेता?",
            "सच्चे साधु के संग जुड़कर आज ही प्रियतम से मिल ले,",
            "आज या कल अचानक काल झपटकर तुझ पर आ चढ़ेगा—",
            "सामी कहते हैं, सूरज ढलने के बाद तो केवल खून के आँसू रोना पड़ेगा!",
        ],
        "en": [
            "Caught up in empty nothings, why not relish this jewel-body?",
            "Join a true saint's company and meet the Beloved right now;",
            "Today or tomorrow, sudden Death will sweep upon you fast—",
            "Once the sun goes down, says Saami, you will weep tears of blood.",
        ],
        "poetic_hi": (
            "नाहक कामों में फँस मूर्ख रत्न-तन का सुख न जाने,\n"
            "साधु के संग जुड़ महबूब से मिल जा रे;\n"
            "आज-कल अचानक काल आकर टूट पड़ेगा—\n"
            "सूरज ढले सामी बस खून के आँसू रोएगा!"
        ),
        "poetic_en": (
            "Tangled up in hollow tasks, why waste this body's jewel?\n"
            "Keep company with a saint and meet the Beloved true!\n"
            "Today or tomorrow Death sweeps rapidly down the track—\n"
            "Past sunset, only tears of blood will ever answer back."
        ),
        "explanation_hi": "'सजु लथी' (सूर्यास्त के बाद)—जीवन का दिन ढलने से पहले की गई भेंट अमर है; सूर्यास्त के बाद केवल पश्चाताप बचता है।",
        "explanation_en": "Meeting the Beloved while daylight remains brings peace; tears of blood never call back a setting sun.",
    },
    {
        "uid": "saami_murkha_be_028",
        "sloka_num": 97,
        "orig_sloka_num": 28,
        "sub_section": "Murkha (Be)",
        "book_page": 97,
        "pdf_page": 112,
        "variants_note": "follows printed numbering directly from (26) to (28); fn.1 मखोलु = चर्चा; fn.2 फ़िकुर = ख़याल; fn.3 क़ौलु = ॿोल; fn.4 गुलोलु = कहर-धक्का",
        "lines_dev": [
            "मूरख छॾि मखोलु, कूड़ा माया मोह जा,",
            "मिली वठु महबूब सां, करी फ़िकुर क़ौलु,",
            "मतां अची ओचिति, हणेई कालु गुलोलु,",
            "थींदीं दानवान दोलु, सजु लथी सामी चए।",
        ],
        "lines_roman": [
            "mūrakha chaɗi makholu, kūṛā māyā moha jā,",
            "milī vaṭhu mahabūba sāṁ, karī phikura qaulu,",
            "matāṁ acī ociti, haṇeī kālu gulolu,",
            "thīṁdīṁ dānavāna dolu, saju lathī sāmī cae.",
        ],
        "hi": [
            "अरे मूर्ख! माया और मोह की झूठी हँसी-ठिठोली और कोरी गपशप छोड़ दे,",
            "सचेत विचार और पक्के वचन के साथ प्रियतम से मिल ले,",
            "कहीं अचानक आकर काल तुझे एक करारी गुलेल-चोट न मार दे—",
            "सामी कहते हैं, सूरज ढलने पर फिर बौराया हुआ मारा-मारा फिरेगा!",
        ],
        "en": [
            "Drop idle jest and chatter, fool, of false wealth and clinging,",
            "With honest thought and steady vow, go meet the Beloved;",
            "Lest sudden Death fire one fierce pellet from its sling—",
            "Leaving you reeling wild and lost, says Saami, after dusk.",
        ],
        "poetic_hi": (
            "मूरख! माया-मोह की झूठी ठिठोली छोड़ दे,\n"
            "गहरे विचार और वचन से महबूब से मिल ले;\n"
            "कहीं अचानक काल कहर की गोली न दाग दे—\n"
            "दिन ढले सामी पागल सा भटकता रह जाएगा!"
        ),
        "poetic_en": (
            "Drop all idle gossip, fool, of attachment's empty jest,\n"
            "With sober thought and faithful vow, come to the Beloved's breast.\n"
            "Lest sudden Death unleash a stone straight from its fierce sling,\n"
            "Casting you dizzy past sundown, clutching at nothing."
        ),
        "explanation_hi": "'फ़िकुर क़ौलु' (सच्चा चिंतन और दृढ़ संकल्प)—यह जोड़ा दिखाता है कि साधना कोरी भावुकता नहीं, शांत विचार और पक्के वचन की माँग करती है।",
        "explanation_en": "Real devotion pairs quiet reflection ('phikura') with a kept promise ('qaulu')—not empty banter.",
    },
    {
        "uid": "saami_murkha_be_029",
        "sloka_num": 98,
        "orig_sloka_num": 29,
        "sub_section": "Murkha (Be)",
        "book_page": 97,
        "pdf_page": 112,
        "variants_note": "fn.5/6: वञी = गुज़रे; 'यम जी दबी' = Yama's crushing dread",
        "lines_dev": [
            "मूरख मूढ़ मपिरि, मणी जाणनि मन में,",
            "पिरित कनि परतीति सां, परची पकेरी,",
            "कालु न ॾिसनि कंध ते, वञी तो विपरी,",
            "यम जी दबी, सामी कयो जंहिं सभ खे।",
        ],
        "lines_roman": [
            "mūrakha mūṛha mapiri, maṇī jāṇani mana meṁ,",
            "pirita kani paratīti sāṁ, paracī pakerī,",
            "kālu na ɗisani kaṁdha te, vañī to viparī,",
            "yama jī dabī, sāmī kayo jaṁhiṁ sabha khe.",
        ],
        "hi": [
            "ज़िद्दी और मूढ़ मूर्ख अपने मन में स्वयं को बड़ा ज्ञानी-अहंकारी मानते हैं,",
            "जबकि सच्चे प्रेमी विश्वासपूर्वक पक्की प्रीति निभाते रहते हैं,",
            "मूर्ख अपने कंधे पर बैठे काल को नहीं देखते जो पल-पल बीतता चला जा रहा है—",
            "और जिसकी, सामी कहते हैं, यम-दहशत ने सबको अपने दबाव में ले रखा है।",
        ],
        "en": [
            "Stubborn fools count themselves grand scholars in their heads,",
            "While true lovers keep steady love ripening in trust;",
            "Fools never spot Death at their shoulder slipping quickly by—",
            "Whose heavy awe, says Saami, bows every creature low.",
        ],
        "poetic_hi": (
            "ज़िद्दी मूर्ख मन में खुद को भारी ज्ञानी माने,\n"
            "पक्के प्रेमी विश्वास से सच्ची प्रीत सँभाले;\n"
            "कंधे का काल देख न पाएं पल-पल गुज़रता—\n"
            "सामी! यम के डर ने सबको दबा रखा है!"
        ),
        "poetic_en": (
            "Stubborn fools crown themselves great sages in their thought,\n"
            "While ripe lovers quietly tend faith deeply wrought.\n"
            "Blind to Death gliding past their shoulder hour on hour—\n"
            "Whose iron dread, says Saami, humbles every power."
        ),
        "explanation_hi": "जहाँ अहंकारी अपने ज्ञान का ढिंढोरा पीटता है, वहीं प्रेमी विश्वासपूर्वक पक्की प्रीति ('परची पकेरी') में चुपचाप परिपक्व हो जाता है।",
        "explanation_en": "Quiet, ripening trust outlasts both puffed-up self-opinion and the shadow of Yama.",
    },
    {
        "uid": "saami_murkha_be_030",
        "sloka_num": 99,
        "orig_sloka_num": 30,
        "sub_section": "Murkha (Be)",
        "book_page": 97,
        "pdf_page": 112,
        "variants_note": "vivid plunge into 'ग़ब' (abyss of gloom) vs hero tasting 'समता सफ़ाई'",
        "lines_dev": [
            "मूरख सूर खाई, करी पिया कलपित में,",
            "गोता खाअनि ग़ब जा, सामी सदाईं,",
            "सारु लधो कंहिं सूरमे, समता सफ़ाई,",
            "वाई वधाई, सती माणी सांति सुख।",
        ],
        "lines_roman": [
            "mūrakha sūra khāī, karī piyā kalapita meṁ,",
            "gotā khāani ġaba jā, sāmī sadāīṁ,",
            "sāru ladho kaṁhiṁ sūrame, samatā saphāī,",
            "vāī vadhāī, satī māṇī sāṁti sukha.",
        ],
        "hi": [
            "मूर्ख कल्पना के जाल में फँसकर सदा दुख-पीड़ा ही खाते रहते हैं,",
            "सामी कहते हैं, वे निरंतर अंधे कुएँ व भ्रम की गहराइयों में गोते लगाते हैं,",
            "किसी शूरवीर ने ही समता और निर्मलता का सच्चा सार पा लिया—",
            "और सत्य के आनंद-गान में मग्न होकर उसने परम शांत सुख भोगा।",
        ],
        "en": [
            "Swallowing grief, fools tumble deep into fantasy,",
            "Taking endless plunges inside gloom's dark well, says Saami;",
            "Only some brave hero found the core in clear evenness—",
            "Singing truth's praise while savoring quiet peace.",
        ],
        "poetic_hi": (
            "कल्पना में गिर मूर्ख नित दुख-शूल खाते हैं,\n"
            "सामी! सदा गहरे अंधेरे में गोते खाते हैं;\n"
            "किसी सूरमा ने समता-सफ़ाई का सार पा लिया—\n"
            "सत्य का गीत गा शांतमय सुख भोगते हैं!"
        ),
        "poetic_en": (
            "Trapped inside imagination, fools chew bitter pain,\n"
            "Plunging through dark hollows again and yet again.\n"
            "One hero grasped the essence in bright equanimity—\n"
            "Hymning living Truth in restful harmony."
        ),
        "explanation_hi": "'समता सफ़ाई'—जहाँ भीतर न पक्षपात रहता है न मैल, वहाँ गोते खाना रुक जाता है और शांत सुख स्वयं गीत बन जाता है।",
        "explanation_en": "Clear equanimity ends the constant drowning; serene joy becomes the seeker's natural song.",
    },
    {
        "uid": "saami_murkha_be_031",
        "sloka_num": 100,
        "orig_sloka_num": 31,
        "sub_section": "Murkha (Be)",
        "book_page": 98,
        "pdf_page": 113,
        "variants_note": "fn.1 सुतु = बामुराद/सफल; fn.2 सेपकु = बाक़ी/नित्य; fn.3 सुपत = ईमानदारी",
        "lines_dev": [
            "ॿाई धारिनि ॿेक, मूरख ॿेक असुल ते,",
            "उलटी ॾिसनि कीनकी, अंदर पुरखु अलिकु,",
            "जो सिधु करिंदो सभ खे, सुतु साकी सेपकु,",
            "जाणीज मीनु न मेकु, सुपत सां सामी चए।",
        ],
        "lines_roman": [
            "ɓāī dhārini ɓeka, mūrakha ɓeka asula te,",
            "ulaṭī ɗisani kīnakī, aṁdara purakhu aliku,",
            "jo sidhu kariṁdo sabha khe, sutu sākī sepaku,",
            "jāṇīja mīnu na meku, supata sāṁ sāmī cae.",
        ],
        "hi": [
            "मूर्ख लोग एक ही मूल सत्ता पर द्वैत (दूसरापन) और भेद की परत चढ़ा देते हैं,",
            "वे उलटी नज़र के कारण भीतर बैठे अलख पुरुष को बिल्कुल नहीं देख पाते,",
            "जो सबको सिद्धि देता है, वही साक्षी सर्वदा शेष और नित्य रहने वाला है—",
            "सामी कहते हैं, सच्ची ईमानदारी से देखो तो उसमें रत्ती भर भी खोट या दोष नहीं।",
        ],
        "en": [
            "Fools paint duality right over the One original Root,",
            "Looking backward, they never see the Unseen Being inside;",
            "The Witness who fulfills every life remains eternal and whole—",
            "Seen with honest eyes, says Saami, without one speck or flaw.",
        ],
        "poetic_hi": (
            "मूल एक पर मूर्ख द्वैत की परत चढ़ाते हैं,\n"
            "उलट न देख पाएं भीतर अलख पुरुष बसे हैं;\n"
            "सबको सिध करने वाला साक्षी सदा अटल रहे—\n"
            "ईमानदारी से देखो सामी, कोई खोट नहीं उसमें!"
        ),
        "poetic_en": (
            "Fools lay painted twoness right across the single Root,\n"
            "Missing the Unseen Witness dwelling calmly underfoot.\n"
            "He who brings each life to bloom stays endless, whole, and pure—\n"
            "Look with honest eyes: no flaw or blemish can endure."
        ),
        "explanation_hi": "'जाणीज मीनु न मेकु'—जब दृष्टि ईमानदार ('सुपत') हो जाती है तो सारा जगत निष्कलंक साक्षी-सत्ता से प्रकाशित दिखता है।",
        "explanation_en": "Honest seeing peels painted duality off the Root, revealing a spotless, enduring Witness.",
    },
    {
        "uid": "saami_murkha_be_032",
        "sloka_num": 101,
        "orig_sloka_num": 32,
        "sub_section": "Murkha (Be)",
        "book_page": 98,
        "pdf_page": 113,
        "variants_note": "classic Advaita rope-snake metaphor ('नांगु ॾिसी नोड़ीअ में')!",
        "lines_dev": [
            "सहसीं सौदाई, ॿक परी बेहालु थिया,",
            "नांगु ॾिसी नोड़ीअ में, पॻा पउ खाई,",
            "सामी समुझनि कीनकी, सुतु सफ़ाई,",
            "जाणी नितु जाई, पाइनि पुरिचिंता जी।",
        ],
        "lines_roman": [
            "sahasīṁ saudāī, ɓaka parī behālu thiyā,",
            "nāṁgu ɗisī noṛīa meṁ, paɠā pau khāī,",
            "sāmī samujhani kīnakī, sutu saphāī,",
            "jāṇī nitu jāī, pāini puriciṁtā jī.",
        ],
        "hi": [
            "हज़ारों बावले लोग द्वैत और कोरे प्रलाप में पड़कर बेहाल हो गए,",
            "रस्सी को ही साँप समझकर वे डर के मारे भागते और धक्के खाते रहे,",
            "सामी कहते हैं, वे उस उज्ज्वल निर्मल सार को ज़रा नहीं समझते—",
            "और व्यर्थ ही नित्य भारी चिंता के जाल में जाकर फँस जाते हैं।",
        ],
        "en": [
            "Thousands of frantic minds grew wrecked on chatter and twoness,",
            "Spotting a snake inside a rope, they flee and stumble in fright;",
            "Missing the spotless clarity right before them, says Saami—",
            "They march straight into anxious worry every single day.",
        ],
        "poetic_hi": (
            "हज़ारों बावले प्रलाप में पड़ बेहाल हुए,\n"
            "रस्सी में साँप देख डरकर भागते रहे;\n"
            "सामी! उस निर्मल सार को ज़रा न बूझ पाए—\n"
            "जानकर रोज़ ही चिंता की गाँठ में फँसे!"
        ),
        "poetic_en": (
            "Thousands wrecked themselves on frantic tales of 'me and you,'\n"
            "Running wild from coiled rope as though a viper grew.\n"
            "Missing clear simplicity shining bright and plain—\n"
            "Stepping straight back into worry's heavy chain."
        ),
        "explanation_hi": "रज्जु-सर्प न्याय! जिस साँप से हज़ारों भाग रहे हैं, वह कहीं बाहर नहीं—केवल अँधेरे में रस्सी को गलत देखने की भूल है।",
        "explanation_en": "Advaita's iconic rope-snake image: terror never needs a real viper—only dim light and a jumpy mind.",
    },
    {
        "uid": "saami_murkha_be_033",
        "sloka_num": 102,
        "orig_sloka_num": 33,
        "sub_section": "Murkha (Be)",
        "book_page": 98,
        "pdf_page": 113,
        "variants_note": "fn.4 सुजाॻा = सचाॻ/होशियार; greed turns lakhs downhill while awakened lovers glow crimson",
        "lines_dev": [
            "जेकी तमअ लक, लोड़ी लहवारा किया,",
            "से कॾी वहनि कीनकी, मान करी मूरख,",
            "इअं चवनि ता अनीती, सुजाॻा सालक,",
            "सामी जिनि जा सिक, लिव सां लालु गुलालु थिया।",
        ],
        "lines_roman": [
            "jekī tamaa laka, loṛī lahavārā kiyā,",
            "se kaɗī vahani kīnakī, māna karī mūrakha,",
            "iaṁ cavani tā anītī, sujāɠā sālaka,",
            "sāmī jini jā sika, liva sāṁ lālu gulālu thiyā.",
        ],
        "hi": [
            "जिन लाखों लोगों को लालच ने खोज-खोजकर नीचे की ढलान पर गिरा दिया,",
            "वे घमंडी मूर्ख कभी भी सीधे मुक्ति के मार्ग पर नहीं चल पाते,",
            "जाग्रत और होशियार पथिक सदा उस अद्वैत सत्य का ही गुणगान करते हैं—",
            "सामी कहते हैं, सच्ची लगन से रँगकर जो प्रेम के लाल-गुलाल हो चुके हैं।",
        ],
        "en": [
            "The lakhs whom greed sought out and dragged sharply downhill—",
            "Those proud fools never find their way forward at all;",
            "Yet wide-awake seekers speak only of the Timeless One—",
            "Whose longing heart, says Saami, glows crimson in devotion.",
        ],
        "poetic_hi": (
            "लालच ने लाखों को ढूंढ़-ढूंढ़ नीचे गिराया,\n"
            "घमंड में वे मूर्ख कभी सीधी राह न चल पाए;\n"
            "जागे पथिक तो सदा अद्वैत सत्य गाते हैं—\n"
            "सामी! सच्ची सिक से लिव में लाल-गुलाल हुए!"
        ),
        "poetic_en": (
            "All the lakhs whom greed hunted down and dragged downhill,\n"
            "Trapped by pride, never step ahead across the sill.\n"
            "Only waking travelers speak of the Undying One—\n"
            "Hearts dyed bright vermilion in longing deep and true."
        ),
        "explanation_hi": "जहाँ लालच मनुष्य को नीचे ('लहवारा') ले जाता है, वहीं निस्स्वार्थ लगन ('सिक') उसे भीतर से लाल-गुलाल की तरह खिला देती है।",
        "explanation_en": "Greed pulls downward; wide-awake yearning turns the traveler radiant crimson from within.",
    },
    {
        "uid": "saami_murkha_be_034",
        "sloka_num": 103,
        "orig_sloka_num": 34,
        "sub_section": "Murkha (Be)",
        "book_page": 99,
        "pdf_page": 114,
        "variants_note": "fn.1 वादी = बहस करने वाला; fn.2 वुकई = विषयी/ऐशी",
        "lines_dev": [
            "वादी अऊं वुकई, सचु सुञाणनि कीनकी,",
            "पवनि भव सागर में, पांहिंजो पाणु पसई,",
            "इअं विया ईमान री, सामी संत चए,",
            "अनीत अनुमती, हुई जिनि जी हर में।",
        ],
        "lines_roman": [
            "vādī aūṁ vukaī, sacu suñāṇani kīnakī,",
            "pavani bhava sāgara meṁ, pāṁhiṁjo pāṇu pasaī,",
            "iaṁ viyā īmāna rī, sāmī saṁta cae,",
            "anīta anumatī, huī jini jī hara meṁ.",
        ],
        "hi": [
            "कोरे बहसबाज़ और विषय-ऐशी लोग सत्य को ज़रा नहीं पहचानते,",
            "वे अपने ही हाथों स्वयं को बाँधकर भवसागर में जा गिरते हैं,",
            "सामी कहते हैं, बिना ईमान और श्रद्धा के ऐसे ही लोग व्यर्थ चले गए—",
            "जबकि सच्चे संतों की अखंड बुद्धि सदा हरि में एकरूप टिकी रही।",
        ],
        "en": [
            "Debaters and sensualists never recognize the Truth,",
            "They drop into the world-sea, tangled in their own self;",
            "Devoid of steady faith they slipped away empty, says Saami—",
            "While saints kept undivided minds anchored straight in God.",
        ],
        "poetic_hi": (
            "बहसबाज़ और ऐशी सच को ज़रा न पहचानें,\n"
            "खुद अपने ही फेरों में भवसागर गिर जाएं;\n"
            "बिन ईमान सामी कितने यूं ही खाली गए—\n"
            "पर संत की अखंड मति सदा हरि में ठहर जाए!"
        ),
        "poetic_en": (
            "Wranglers and pleasure-seekers miss Truth standing near,\n"
            "Dropping through the ocean bound in what they chase and fear.\n"
            "Faithless, they drift out empty—yet saints remain upright,\n"
            "With undivided consent resting steady in God's light."
        ),
        "explanation_hi": "'अनीत अनुमती'—बहस और भोग मन को बाँटते हैं; ईमान और सहज स्वीकार उसे हरि में एकरूप कर देते हैं।",
        "explanation_en": "Debate and indulgence splinter attention; single-minded faith gathers it silently into the Lord.",
    },
    {
        "uid": "saami_murkha_be_035",
        "sloka_num": 104,
        "orig_sloka_num": 35,
        "sub_section": "Murkha (Be)",
        "book_page": 99,
        "pdf_page": 114,
        "variants_note": "fn.3 सप = नांग (snake); cleverness & unguided practices churn poison like a restless snake",
        "lines_dev": [
            "सहसीं सियाणप, करी जीउ जुदा थिया,",
            "विना गुरुअ वाट सां, ॻियान, धियान, जप, तप,",
            "जाॻी पुंहिंजी जीअ मों, कॾिनि कीन कलप,",
            "सामी जीअं सप, विखु पिड़ही वियाकुलु किया।",
        ],
        "lines_roman": [
            "sahasīṁ siyāṇapa, karī jīu judā thiyā,",
            "vinā guruā vāṭa sāṁ, ɠiyāna, dhiyāna, japa, tapa,",
            "jāɠī puṁhiṁjī jīa moṁ, kaɗini kīna kalapa,",
            "sāmī jīaṁ sapa, vikhu piṛahī viyākulu kiyā.",
        ],
        "hi": [
            "हज़ारों लोग अपनी कोरी चतुराई के कारण एक आत्मा से कटकर अलग हो गए,",
            "बिना सतगुरु की राह के उनका ज्ञान, ध्यान, जप और तप सब व्यर्थ रहा,",
            "वे जागकर अपने ही मन से कल्पना का रोग कभी निकाल नहीं पाए—",
            "सामी कहते हैं, मानो साँपों की भाँति वे ज़हर पढ़-गुनकर और व्याकुल हो उठे!",
        ],
        "en": [
            "Thousands grew cut off from unity through clever pride,",
            "Lacking a Guru's trail, their knowledge, chant, and penance went dry;",
            "Never waking to clear fantasy out of their own heart—",
            "Like snakes reciting venom, says Saami, they only grew more wild.",
        ],
        "poetic_hi": (
            "हज़ारों अपनी चालाकी से एक से जुदा हुए,\n"
            "बिन गुरु ज्ञान-ध्यान-जप-तप सब बेकार हुए;\n"
            "जागकर दिल से कल्पना का रोग न निकाल सके—\n"
            "सामी! साँपों से ज़हर घोट-घोट बेचैन हुए!"
        ),
        "poetic_en": (
            "Thousands severed themselves from Being by clever schemes alone,\n"
            "Unguided wisdom, chant, and penance dried straight into bone.\n"
            "Never clearing fancy out of their awakened breast—\n"
            "Like vipers swallowing venom, they churned in deeper unrest."
        ),
        "explanation_hi": "बिना गुरु के जप-तप भी अहंकार का विष बन जाते हैं; केवल सतगुरु की दृष्टि ही कल्पना को भीतर से काटती है।",
        "explanation_en": "Unguided discipline easily feeds ego—turning sacred practice into venom instead of cure.",
    },
    {
        "uid": "saami_murkha_be_036",
        "sloka_num": 105,
        "orig_sloka_num": 36,
        "sub_section": "Murkha (Be)",
        "book_page": 99,
        "pdf_page": 114,
        "variants_note": "fn.4 नानइत = बियाई (duality); fn.5 निवारी = दफ़ा करी (drives away)",
        "lines_dev": [
            "चपको उतारी, अची अविद्या भूत खे,",
            "मोही तंहिं मूरख खे, मुंझाई मारी,",
            "सामी बचियो को सूरमो, सतिगुरु संवारी,",
            "नानइत निवारी, सुम्हियो सुखपत सेज ते।",
        ],
        "lines_roman": [
            "capako utārī, acī avidyā bhūta khe,",
            "mohī taṁhiṁ mūrakha khe, muṁjhāī mārī,",
            "sāmī baciyo ko sūramo, satiguru saṁvārī,",
            "nānaita nivārī, sumhiyo sukhapata seja te.",
        ],
        "hi": [
            "अविद्या का भूत अचानक आकर झपट पड़ता है,",
            "और उस मूर्ख को मोहित व भ्रमित करके भीतर ही भीतर मार देता है,",
            "सामी कहते हैं, कोई शूरवीर ही सतगुरु की सँभाल में बच सका—",
            "जिसने द्वैत को भगाकर परम आनंद की सेज पर सुख की नींद पाई!",
        ],
        "en": [
            "The ghost of ignorance strikes down in a sudden grip,",
            "Bewitching and tangling the fool until he falls;",
            "Only some hero guarded by the Guru escaped, says Saami—",
            "Driving duality out to rest on the bed of sovereign peace.",
        ],
        "poetic_hi": (
            "अविद्या का भूत अचानक झपट उतर आए,\n"
            "उस मूर्ख को भरमा-उलझाकर मार गिराए;\n"
            "कोई सूरमा सतगुरु की छांव में बचा सामी—\n"
            "द्वैत भगा सुख-सेज पर चैन से सो जाए!"
        ),
        "poetic_en": (
            "The ghost of ignorance swoops swiftly with a sudden blow,\n"
            "Bewildering the fool until his strength drops low.\n"
            "One hero safe beneath the Guru stood free of the snare—\n"
            "Banishing duality to sleep on bliss's couch right there."
        ),
        "explanation_hi": "'नानइत निवारी'—जहाँ दूसरापन का भूत भागता है, वहीं जीवन संघर्ष की जगह आनंद की सेज ('सुखपत सेज') बन जाता है।",
        "explanation_en": "Once the Guru drives out the ghost of 'otherness,' life settles onto a couch of quiet joy.",
    },
    {
        "uid": "saami_murkha_be_037",
        "sloka_num": 106,
        "orig_sloka_num": 37,
        "sub_section": "Murkha (Be)",
        "book_page": 100,
        "pdf_page": 115,
        "variants_note": "vivid burning-worry warning; wise see pure peace while fools invert longing",
        "lines_dev": [
            "पुरिचिंता पिताई, मारी मूरखनि खे,",
            "पाणु पुंहिंजो पाण में, बिना विञाई,",
            "सुत सिध सियाणनि ॾिनो, उलटी लिव लाई,",
            "पूरन पदु पाई, सामी माणिनि सांति सुख।",
        ],
        "lines_roman": [
            "puriciṁtā pitāī, mārī mūrakhani khe,",
            "pāṇu puṁhiṁjo pāṇa meṁ, binā viñāī,",
            "suta sidha siyāṇani ɗino, ulaṭī liva lāī,",
            "pūrana padu pāī, sāmī māṇini sāṁti sukha.",
        ],
        "hi": [
            "दहकती हुई गहरी चिंता मूर्खों को भीतर ही भीतर जलाकर मार देती है,",
            "उन्होंने बिना किसी कारण अपने ही हाथों स्वयं को गँवा दिया,",
            "समझदार साधकों ने विपरीत दिशा से ध्यान पलटकर सत्य की ओर लगा दिया—",
            "सामी कहते हैं, पूर्ण पद पाकर वे सदा शांत और निर्मल सुख भोगते हैं।",
        ],
        "en": [
            "Scorching worry burns fools down from inside,",
            "Needlessly squandering their own selves within themselves;",
            "Wise seekers turned their focus straight back from the wrong road—",
            "Reaching the complete state, says Saami, enjoying serene peace.",
        ],
        "poetic_hi": (
            "गहरी चिंता की आग मूर्खों को जला देती है,\n"
            "अपने ही हाथों खुद को यूं ही गँवा देती है;\n"
            "समझदारों ने उलटी लगन सीधी मोड़ दी—\n"
            "पूर्ण पद पा सामी परम शांति में जीती है!"
        ),
        "poetic_en": (
            "Burning worry eats fools hollow from deep inside,\n"
            "Throwing away their truest Self on shadows far and wide.\n"
            "Wise seekers flipped their longing straight back to its own source—\n"
            "Attaining whole perfection where quiet peace runs its course."
        ),
        "explanation_hi": "'उलटी लिव लाई'—जो लगन बाहर जलकर चिंता बन रही थी, उसी की दिशा भीतर मोड़ते ही वह पूर्ण पद और शांत सुख बन जाती है।",
        "explanation_en": "Turning the very same flame of devotion inward transforms burning worry into complete repose.",
    },
    {
        "uid": "saami_murkha_be_038",
        "sloka_num": 107,
        "orig_sloka_num": 38,
        "sub_section": "Murkha (Be)",
        "book_page": 100,
        "pdf_page": 115,
        "variants_note": "striking contrast: fools bowing as slaves of Maya vs lovers of Nirvana to whom Ram revealed Himself",
        "lines_dev": [
            "बिना ॻियात ग़ुलाम, मूरख माया जा थिया,",
            "हरिदमु हथ ॿधी करी, सामी कनि सलाम,",
            "रहनि अलिपु अकास जान, के नीही निरबाण,",
            "जिनि खे रमिता राम, पाणु लखायो पाण में।",
        ],
        "lines_roman": [
            "binā ɠiyāta ġulāma, mūrakha māyā jā thiyā,",
            "haridamu hatha ɓadhī karī, sāmī kani salāma,",
            "rahani alipu akāsa jāna, ke nīhī nirabāṇa,",
            "jini khe ramitā rāma, pāṇu lakhāyo pāṇa meṁ.",
        ],
        "hi": [
            "ज्ञान के बिना मूर्ख लोग माया के गुलाम बन बैठे हैं,",
            "सामी कहते हैं, वे हर साँस हाथ जोड़कर माया को ही सलाम करते रहते हैं,",
            "जबकि कुछ निर्वाण-प्रेमी आकाश की भाँति अलिप्त बने रहते हैं—",
            "जिन्हें सर्वव्यापी राम ने उनके अपने ही भीतर अपना स्वरूप दिखा दिया।",
        ],
        "en": [
            "Bereft of knowledge, fools became Maya's willing slaves,",
            "Folding hands at every breath to bow before her, says Saami;",
            "Meanwhile lovers of Nirvana stay spotless like the sky—",
            "To whom the all-pervading Ram revealed Himself within.",
        ],
        "poetic_hi": (
            "बिन ज्ञान मूर्ख माया के गुलाम बन गए,\n"
            "हर दम हाथ जोड़ सामी उसी को सलाम किए;\n"
            "निर्वाण-प्रेमी तो गगन से न्यारे बने रहते—\n"
            "जिन्हें रमता राम खुद उनके भीतर ही दिख गए!"
        ),
        "poetic_en": (
            "Without true knowing, fools enlist as Maya's trembling slaves,\n"
            "Bowing with folded hands to every shadow she waves.\n"
            "Yet lovers of Nirvana stay clean as open sky—\n"
            "Shown the indwelling Ram right where their own breaths lie."
        ),
        "explanation_hi": "'रमिता राम, पाणु लखायो पाण में'—सच्ची आज़ादी तब आती है जब माया को सलाम करने वाला मन अपने ही भीतर रमते राम से मिल जाए।",
        "explanation_en": "Slavery ends the hour the all-pervading Ram unveils Himself right inside the seeker's own heart.",
    },
    {
        "uid": "saami_murkha_be_039",
        "sloka_num": 108,
        "orig_sloka_num": 39,
        "sub_section": "Murkha (Be)",
        "book_page": 100,
        "pdf_page": 115,
        "variants_note": "fn.1 राखिया = रक्षा; fn.2 कड़ड़ो = कठोर; fn.3 हलाकी = तकलीफ़; fn.4 विध = पूरी रीति से",
        "lines_dev": [
            "रातियूं ॾींहन राखिया, मूरख कनि माया जी,",
            "कालु न ॾिसनि कंध ते, कड़ड़ो कठाकी,",
            "समुझी सती सिर लौनि, कंहिं हरिजन हलाकी,",
            "सामी थी साकी, वुरती विध विचार सां।",
        ],
        "lines_roman": [
            "rātiyūṁ ɗīṁhana rākhiyā, mūrakha kani māyā jī,",
            "kālu na ɗisani kaṁdha te, kaṛaṛo kaṭhākī,",
            "samujhī satī sira launi, kaṁhiṁ harijana halākī,",
            "sāmī thī sākī, vuratī vidha vicāra sāṁ.",
        ],
        "hi": [
            "मूर्ख लोग दिन-रात पहरेदारी कर-करके माया की रक्षा करते रहते हैं,",
            "पर अपने कंधे पर बैठे कठोर व निर्मम काल को नहीं देखते,",
            "कोई समझदार हरिजन ही सत्य को समझकर सारे कष्ट हँसते हुए सिर ले लेता है—",
            "और, सामी कहते हैं, साक्षी होकर पूरे विवेक-विचार से व्यवहार करता है।",
        ],
        "en": [
            "Night and day, fools stand guard over Maya's shifting wealth,",
            "Blind to harsh, relentless Death perched on their shoulder;",
            "Only some knowing devotee takes hardship quietly on his head—",
            "Moving as the Witness, says Saami, in disciplined reflection.",
        ],
        "poetic_hi": (
            "रात-दिन पहरा दे मूर्ख माया की रक्षा करे,\n"
            "कंधे पर बैठे निर्दयी काल को कभी न देखे;\n"
            "कोई हरिजन ही सब कष्ट समझ सिर पर झेले—\n"
            "साक्षी बन सामी पूरे विचार से जीवन चले!"
        ),
        "poetic_en": (
            "Night and day, fools guard their pile of silver and brief pride,\n"
            "Blind to grim, relentless Death sitting at their side.\n"
            "One devotee accepts each trial calmly on his crown—\n"
            "Walking as the Witness, grounded deep and never thrown."
        ),
        "explanation_hi": "'थी साकी, वुरती विध विचार सां'—सच्चा साधक संसार से भागता नहीं, बल्कि साक्षी-भाव से विवेकपूर्वक जीता है।",
        "explanation_en": "Wisdom does not lock itself away—it acts responsibly while standing steady as the silent Witness.",
    },
    {
        "uid": "saami_murkha_be_040",
        "sloka_num": 109,
        "orig_sloka_num": 40,
        "sub_section": "Murkha (Be)",
        "book_page": 101,
        "pdf_page": 116,
        "variants_note": "vivid cloak-discard image: casting off illusion like a rough shawl ('लोई शाल कतो')",
        "lines_dev": [
            "फाहीअ ॿधा फथो, सइको माया मोह में,",
            "सति जाणी संसार खे, मूरख हथिनि मथो,",
            "विरली कंहिं गुरमुख जो, सामी भरमु लथो,",
            "लोई शाल कतो, जाणी अनीत अन जो।",
        ],
        "lines_roman": [
            "phāhīa ɓadhā phatho, saiko māyā moha meṁ,",
            "sati jāṇī saṁsāra khe, mūrakha hathini matho,",
            "viralī kaṁhiṁ guramukha jo, sāmī bharamu latho,",
            "loī śāla kato, jāṇī anīta ana jo.",
        ],
        "hi": [
            "माया और मोह के फंदे में बँधकर सैकड़ों लोग फँस गए,",
            "संसार को सत्य मानकर मूर्ख अपना माथा पीटते रहते हैं,",
            "सामी कहते हैं, किसी विरले गुरमुख का ही भ्रम पूरी तरह उतरा—",
            "जिसने मोटी चादर की भाँति अहं को झाड़कर अद्वैत परम तत्त्व को जान लिया।",
        ],
        "en": [
            "Tied in the snare of clinging, hundreds remain trapped in Maya,",
            "Calling the world solid, fools beat their own foreheads in grief;",
            "Only some rare Gurmukh shed all illusion, says Saami—",
            "Casting off the rough cloak to know the undivided One.",
        ],
        "poetic_hi": (
            "माया-मोह के फंदे में सैकड़ों बँधकर फँसे,\n"
            "जग को सच मान मूर्ख अपना माथा पीटते;\n"
            "किसी विरले गुरमुख का ही भरम उतरा सामी—\n"
            "चादर सी झाड़ अद्वैत रस को जान लेते!"
        ),
        "poetic_en": (
            "Snared inside attachment's net, hundreds stay tied tight,\n"
            "Beating their brows because they took a shadow for true light.\n"
            "One rare Gurmukh dropped illusion right off his bare back—\n"
            "Knowing the Undivided where nothing shows a lack."
        ),
        "explanation_hi": "'भरमु लथो, लोई शाल कतो'—भ्रम कोई भारी पत्थर नहीं, ओढ़ी हुई मोटी चादर है जिसे जागते ही उतारा जा सकता है।",
        "explanation_en": "Illusion is never welded to the soul—it slips off like a coarse cloak the instant one wakes.",
    },
    {
        "uid": "saami_murkha_be_041",
        "sloka_num": 110,
        "orig_sloka_num": 41,
        "sub_section": "Murkha (Be)",
        "book_page": 101,
        "pdf_page": 116,
        "variants_note": "striking mirage simile ('मुरघ तिरिशना') & fearless joy of true Form",
        "lines_dev": [
            "बिना ॾर ॾरी, मूरख मरनि ममत में,",
            "मुरघ तिरिशना जी जल जी, सघनि न सिंधु तरी,",
            "सियाणनि खे सामी चए, पीती ख़बर करी,",
            "सती भरमु भरी, माणिनि सुखु सरूप जो।",
        ],
        "lines_roman": [
            "binā ɗara ɗarī, mūrakha marani mamata meṁ,",
            "muragha tiriśanā jī jala jī, saghani na siṁdhu tarī,",
            "siyāṇani khe sāmī cae, pītī khabara karī,",
            "satī bharamu bharī, māṇini sukhu sarūpa jo.",
        ],
        "hi": [
            "बिना किसी वास्तविक भय के ही मूर्ख डर-डरकर ममता में मरते रहते हैं,",
            "मृगतृष्णा के झूठे जल का सागर वे कभी पार नहीं कर पाते,",
            "सामी कहते हैं, समझदारों ने भीतर तक खोज-छानबीन कर सच्ची खबर पा ली—",
            "और सत्य के साथ भ्रम का परदा फाड़कर वे स्वरूप का सुख भोगते हैं।",
        ],
        "en": [
            "Trembling without real danger, fools die trapped in clinging,",
            "Unable to swim across a sea of desert mirage water;",
            "Yet wise ones searched deeply and learned the truth, says Saami—",
            "Tearing illusion apart to enjoy the bliss of true Being.",
        ],
        "poetic_hi": (
            "बिना डर के डरकर मूर्ख ममता में मर गए,\n"
            "मृगतृष्णा के झूठे सागर को कभी न तर पाए;\n"
            "समझदारों ने भीतर खोज पूरी खबर पा ली—\n"
            "भरम चीर सामी निज रूप का सुख पाते हैं!"
        ),
        "poetic_en": (
            "Fearing phantom shadows, fools expire inside their claim,\n"
            "Trying to ford a mirage sea that has no shore or name.\n"
            "Wise ones searched inside until the real news shone plain—\n"
            "Tearing illusion cleanly off to taste Being again."
        ),
        "explanation_hi": "मृगतृष्णा का सागर तैरकर नहीं, बल्कि यह जानकर पार होता है कि वहाँ वास्तव में पानी था ही नहीं!",
        "explanation_en": "You never cross a mirage ocean by swimming harder—you cross it by seeing the water was never there.",
    },
    {
        "uid": "saami_murkha_be_042",
        "sloka_num": 111,
        "orig_sloka_num": 42,
        "sub_section": "Murkha (Be)",
        "book_page": 101,
        "pdf_page": 116,
        "variants_note": "mirrors #22 final couplet; highlights forgetting Bhagavat vs standing steady like the sky",
        "lines_dev": [
            "भॻवतु भुलाई, मूरख मुआ कीतरा,",
            "पवनि भव सागर में, कोटि जनम पाई,",
            "सामी बचियो को सूरमो, साधूअ जी साई,",
            "ममता मिटाई, इसथित थियो अकास जान।",
        ],
        "lines_roman": [
            "bhaɠavatu bhulāī, mūrakha muā kītarā,",
            "pavani bhava sāgara meṁ, koṭi janama pāī,",
            "sāmī baciyo ko sūramo, sādhūa jī sāī,",
            "mamatā miṭāī, isathita thiyo akāsa jāna.",
        ],
        "hi": [
            "परमेश्वर (भगवत) को भुलाकर कितने ही मूर्ख मर-खप गए,",
            "करोड़ों जन्म लेकर वे बार-बार भवसागर में गिरते रहते हैं,",
            "सामी कहते हैं, कोई शूरवीर ही साधु की कृपा-छाया में बच पाया—",
            "जिसने ममता मिटाकर आकाश की भाँति अचल स्थिति प्राप्त की।",
        ],
        "en": [
            "Forgetting the Supreme Lord, countless fools slipped away,",
            "Taking crores of births across the surging world-ocean;",
            "Only some brave hero stayed safe under a saint's shade, says Saami—",
            "Wiping possessiveness away to stand steady like the sky.",
        ],
        "poetic_hi": (
            "भगवान को भुलाकर कितने मूर्ख मर गए,\n"
            "करोड़ों जन्म लेकर भवसागर में बह गए;\n"
            "साधु की छांव में कोई सूरमा ही बचा सामी—\n"
            "ममता मिटा गगन सा अचल ठहर गए!"
        ),
        "poetic_en": (
            "Forgetting God, how many fools vanished down the tide,\n"
            "Drifting through ten million births on seas immense and wide.\n"
            "One hero safe beneath a saint erased all 'mine' and 'me'—\n"
            "Steady as the open sky in pure serenity."
        ),
        "explanation_hi": "'ममता मिटाई'—जब 'मेरा-तेरा' मिटता है, तब भीतर आकाश जैसी विशाल और अचल शांति खुल जाती है।",
        "explanation_en": "Erasing 'mine' widens the heart to the stillness and reach of the clear sky.",
    },
    {
        "uid": "saami_murkha_be_043",
        "sloka_num": 112,
        "orig_sloka_num": 43,
        "sub_section": "Murkha (Be)",
        "book_page": 102,
        "pdf_page": 117,
        "variants_note": "fn.1 मुरादी = नकद/पूँजी; fn.2 माहिलु = मिला हुआ; fn.3 मुतादी = एक हुआ (united)",
        "lines_dev": [
            "वेद पढ़ि वादी, मूरख थिया मरम री,",
            "सामी संभारिनि कीनकी, मूड़ी मुरादी,",
            "परचियो रहे को पीअ सां, माहिलु मुतादी,",
            "अनीत आबादी, सुतु ॾिनी जंहिं सिज में।",
        ],
        "lines_roman": [
            "veda paṛhi vādī, mūrakha thiyā marama rī,",
            "sāmī saṁbhārini kīnakī, mūṛī murādī,",
            "paraciyo rahe ko pīa sāṁ, māhilu mutādī,",
            "anīta ābādī, sutu ɗinī jaṁhiṁ sija meṁ.",
        ],
        "hi": [
            "वेद पढ़कर भी केवल वाद-विवाद में लगे रहने वाले मूर्ख मर्म से वंचित रह गए,",
            "सामी कहते हैं, वे अपनी असली नकद पूँजी को ज़रा भी सँभाल नहीं पाए,",
            "कोई प्रेमी ही प्रियतम के साथ पूरी तरह मिलकर एकरूप रहता है—",
            "जिसे नित्य अखंड प्रकाश-धाम ने अपना अमिट निवास प्रदान कर दिया।",
        ],
        "en": [
            "Reading the Vedas only to argue, fools missed the hidden core,",
            "Never safeguarding their true ready capital, says Saami;",
            "Yet one soul stays joyfully merged and united with the Beloved—",
            "Given an eternal home inside that timeless radiance.",
        ],
        "poetic_hi": (
            "वेद पढ़ वादी बने मूर्ख मर्म से दूर रहे,\n"
            "सामी! अपनी नकद पूँजी ज़रा न सँभाल पाए;\n"
            "कोई प्रेमी ही पिया संग मिल एकरूप हुआ—\n"
            "अखंड घर में उसने अमिट प्रकाश पा लिया!"
        ),
        "poetic_en": (
            "Reading Vedas just to spar, fools miss the living marrow,\n"
            "Squandering their ready wealth on arguments dry and narrow.\n"
            "One lover stays completely fused beside the Beloved bright—\n"
            "Housed inside the timeless city radiant with light."
        ),
        "explanation_hi": "'माहिलु मुतादी'—सूफी एकत्व के शब्द 'मुत्तहिद' (एकरूप) का सुंदर प्रयोग! ग्रंथ-विवाद नहीं, प्रियतम से एक हो जाना ही असली पूँजी है।",
        "explanation_en": "Borrowing the Sufi word for union ('mutādī'), Saami declares real wealth is merging with the Beloved, not winning scriptural debates.",
    },
    {
        "uid": "saami_murkha_be_044",
        "sloka_num": 113,
        "orig_sloka_num": 44,
        "sub_section": "Murkha (Be)",
        "book_page": 102,
        "pdf_page": 117,
        "variants_note": "fn.4 काई = किंचित भी/कोई संदेह; clean contrast between gossiping fools and saints free of fancy",
        "lines_dev": [
            "वाई वधाई, मूरख कनि मरम री,",
            "सति जाणी संसार खे, चाटिनि नितु चाई,",
            "सियाणनि सची सामी चए, हरि सां लिव लाई,",
            "कलपना काई, रखिनि न रतीअ जेतरी।",
        ],
        "lines_roman": [
            "vāī vadhāī, mūrakha kani marama rī,",
            "sati jāṇī saṁsāra khe, cāṭini nitu cāī,",
            "siyāṇani sacī sāmī cae, hari sāṁ liva lāī,",
            "kalapanā kāī, rakhini na ratīa jetarī.",
        ],
        "hi": [
            "मर्म जाने बिना मूर्ख केवल कोरी बकवास और बातें बढ़ाते रहते हैं,",
            "संसार को सत्य मानकर वे लालसा से रोज़ उसी का स्वाद चाटते फिरते हैं,",
            "सामी कहते हैं, जबकि सच्चे समझदार हरि से अपनी लगन जोड़ लेते हैं—",
            "और मन में रत्ती भर भी व्यर्थ कल्पना नहीं रखते।",
        ],
        "en": [
            "Devoid of insight, fools only multiply idle talk,",
            "Calling the world real, they greedily lap up desire daily;",
            "Meanwhile the truly wise fix steady love in God, says Saami—",
            "Keeping not even a single speck of fantasy inside.",
        ],
        "poetic_hi": (
            "बिन मर्म मूर्ख व्यर्थ ही बातें बढ़ाते हैं,\n"
            "जग को सच मान नित वासना चाटते हैं;\n"
            "सच्चे समझदार सामी हरि से लिव जोड़ लें—\n"
            "रत्ती भर भी कल्पना मन में नहीं रखते हैं!"
        ),
        "poetic_en": (
            "Empty of real insight, fools stretch chatter out all day,\n"
            "Tasting shadows greedily as though they're meant to stay.\n"
            "Wise hearts anchor steady love straight inside the Lord—\n"
            "Leaving not a single grain of fantasy on board."
        ),
        "explanation_hi": "'न रतीअ जेतरी'—सच्चे ज्ञान में कल्पना की मात्रा शून्य हो जाती है; जहाँ सत्य से सीधी लगन हो, वहाँ बातों का विस्तार नहीं रहता।",
        "explanation_en": "Where direct love for God takes root, idle talk shrinks and fantasy drops to zero.",
    },
    {
        "uid": "saami_murkha_be_045",
        "sloka_num": 114,
        "orig_sloka_num": 45,
        "sub_section": "Murkha (Be)",
        "book_page": 102,
        "pdf_page": 117,
        "variants_note": "fn.5 हासी = खिलखिलाहट/हँसी; vivid wonder-and-laughter opening",
        "lines_dev": [
            "हैरत अऊं हासी, अची हिक अचरज थी,",
            "सामी रहनि सरीर में, मूरख मवासी,",
            "कालु न ॾिसनि कंध ते, जो कनियूं करि फासी,",
            "खिण में ख़लासी, मारी खे जंहिं मुख जी।",
        ],
        "lines_roman": [
            "hairata aūṁ hāsī, acī hika acaraja thī,",
            "sāmī rahani sarīra meṁ, mūrakha mavāsī,",
            "kālu na ɗisani kaṁdha te, jo kaniyūṁ kari phāsī,",
            "khiṇa meṁ khalāsī, mārī khe jaṁhiṁ mukha jī.",
        ],
        "hi": [
            "एक अनोखी हैरानी और हँसी दोनों एक साथ उमड़ पड़ती हैं—",
            "कि, सामी कहते हैं, ये उद्धत मूर्ख शरीर के भीतर ही अकड़कर बैठे रहते हैं,",
            "और कंधे पर फंदा लिए बैठे काल को नहीं देख पाते—",
            "जबकि कुछ ने पल भर में ही मृत्यु के मुख के प्रहार से मुक्ति पा ली!",
        ],
        "en": [
            "Wonder and laughter both rise up together in astonishment,",
            "Seeing haughty fools camp proudly inside the body, says Saami—",
            "Blind to Death perched on their shoulder holding a ready noose,",
            "While awakened souls won instant release from death's own mouth.",
        ],
        "poetic_hi": (
            "हैरानी और हँसी दोनों एक संग आ जाएँ—\n"
            "सामी! अकड़े मूर्ख यूँ ही तन में बैठे रह जाएँ;\n"
            "कंधे पर फंदा लिए काल को देख न सकें—\n"
            "और जागे पल भर में काल-मुख से मुक्ति पाएँ!"
        ),
        "poetic_en": (
            "Both wonder and bright laughter spark at such a curious sight:\n"
            "Proud fools squatting snug in flesh as if it lasts past night.\n"
            "Blind to Death perched overhead dangling the ready snare—\n"
            "While awake ones cut clean free inside an instant there!"
        ),
        "explanation_hi": "सामी का अंदाज़ उपहास नहीं, करुणामय विस्मय ('हैरत अऊं हासी') है—फंदे के नीचे बैठे लोग फिर भी घमंड में फूले हुए हैं!",
        "explanation_en": "Saami's mix of wonder and laughter holds pure compassion: how odd to strut right beneath the waiting noose.",
    },
    {
        "uid": "saami_murkha_be_046",
        "sloka_num": 115,
        "orig_sloka_num": 46,
        "sub_section": "Murkha (Be)",
        "book_page": 103,
        "pdf_page": 118,
        "variants_note": "vivid potter-wheel/mill-whirl image ('चकी चक'); grace via holy company",
        "lines_dev": [
            "मूरख चकी चक, फाहीअ फासनि पाणहीं,",
            "योॻिनि योॻिनि सां मिली, नाना यथ नरक,",
            "ॾिठो अनीत आतमा, उलटी कंहिं आशिक़,",
            "महर कई मालिक, सामी जंहिंते साध संगि।",
        ],
        "lines_roman": [
            "mūrakha cakī caka, phāhīa phāsani pāṇahīṁ,",
            "yoɠini yoɠini sāṁ milī, nānā yatha naraka,",
            "ɗiṭho anīta ātamā, ulaṭī kaṁhiṁ āśiqa,",
            "mahara kaī mālika, sāmī jaṁhiṁte sādha saṁgi.",
        ],
        "hi": [
            "चक्कर खाती चक्की की भाँति मूर्ख अपने ही हाथों फंदे में फँस जाते हैं,",
            "कर्म-बन्धनों से बार-बार जुड़ते हुए वे नाना नरक झेलते रहते हैं,",
            "पर किसी सच्चे प्रेमी ने अंतर्मुख होकर अखंड आत्मा के दर्शन कर लिए—",
            "जिस पर, सामी कहते हैं, साधु-संगत में मालिक ने अपनी दया-मेहर बरसा दी।",
        ],
        "en": [
            "Spinning dizzy like a wheel, fools snare themselves by hand,",
            "Tying knot on knot of karma into many kinds of hell;",
            "Yet one true lover turned inward and saw the undivided Self—",
            "Showered with the Master's mercy, says Saami, in holy company.",
        ],
        "poetic_hi": (
            "चक्की के चक्कर में मूर्ख खुद ही फँस गए,\n"
            "गाँठ पर गाँठ जोड़ नाना नरक सह गए;\n"
            "पर किसी आशिक़ ने पलट अखंड आतम देख लिया—\n"
            "सामी! साधु-संग में मालिक मेहरबान हो गए!"
        ),
        "poetic_en": (
            "Dizzy like a spinning stone, fools snare themselves inside,\n"
            "Weaving tie on karmic tie through hells both deep and wide.\n"
            "One lover turned right inward and beheld the Timeless Soul—\n"
            "Met by mercy in saints' company that makes the broken whole."
        ),
        "explanation_hi": "'उलटी कंहिं आशिक़'—जहाँ मूर्ख बाहर चक्की की तरह घूमता है, वहाँ प्रेमी दृष्टि पलटकर भीतर शांत मालिक की मेहर पा लेता है।",
        "explanation_en": "Turning attention inward halts the dizzy wheel and opens the door to mercy in holy company.",
    },
    {
        "uid": "saami_murkha_be_047",
        "sloka_num": 116,
        "orig_sloka_num": 47,
        "sub_section": "Murkha (Be)",
        "book_page": 103,
        "pdf_page": 118,
        "variants_note": "fn.1 तुरिया = वह एकत्व जहाँ जीव व ब्रह्म की सीवन नहीं रहती; fn.2 ततु = मूल/सार",
        "lines_dev": [
            "मूरख करी ममतु, पवनि भव सागर में,",
            "परिछिन जाणी पाण खे, रुअंदा वतनि रतु,",
            "उलटी कंहिं आशिक़ ॾिठो, तन में तुरिया ततु,",
            "वारी खातो खतु, सामी माणी सांति सुखु।",
        ],
        "lines_roman": [
            "mūrakha karī mamatu, pavani bhava sāgara meṁ,",
            "parichina jāṇī pāṇa khe, ruaṁdā vatani ratu,",
            "ulaṭī kaṁhiṁ āśiqa ɗiṭho, tana meṁ turiyā tatu,",
            "vārī khāto khatu, sāmī māṇī sāṁti sukhu.",
        ],
        "hi": [
            "ममता में फँसकर मूर्ख भवसागर में गिर पड़ते हैं,",
            "स्वयं को छोटा और सीमित मानकर वे खून के आँसू रोते घूमते हैं,",
            "पर किसी आशिक़ ने अंतर्मुख होकर अपने ही तन में तुरीय महातत्त्व देख लिया—",
            "और सारे लेखे-जोखे फाड़ फेंककर, सामी कहते हैं, उसने परम शांत सुख भोगा।",
        ],
        "en": [
            "Caught in possessiveness, fools drop into the world-sea,",
            "Thinking themselves small and cut off, they wander weeping blood;",
            "Yet one lover turned within and saw the Fourth State's essence—",
            "Clearing every ledger away, says Saami, tasting serene peace.",
        ],
        "poetic_hi": (
            "ममता में मूर्ख भवसागर के बीच गिरे,\n"
            "खुद को सीमित मान खून के आँसू रोते फिरे;\n"
            "किसी आशिक़ ने तन भीतर तुरीय तत्त्व पा लिया—\n"
            "लेखे-जोखे मिटा सामी शांत सुख में बस गए!"
        ),
        "poetic_en": (
            "Clinging fast, fools tumble down into the tossing sea,\n"
            "Weeping blood because they thought themselves cramped and tiny.\n"
            "One lover turned within and found the Fourth State shining whole—\n"
            "Burning every debt-book to rest in peaceful soul."
        ),
        "explanation_hi": "सामी की टिप्पणी अद्भुत है—'तुरीय' वह एकत्व है जहाँ जीव और ब्रह्म की कोई सिलाई या सीवन शेष नहीं रहती। यही परम सुख है।",
        "explanation_en": "Turiya—the Fourth State—dissolves every seam between individual self and Brahman, closing every old ledger.",
    },
    {
        "uid": "saami_murkha_be_048",
        "sloka_num": 117,
        "orig_sloka_num": 48,
        "sub_section": "Murkha (Be)",
        "book_page": 103,
        "pdf_page": 118,
        "variants_note": "paired with #49 opening; 'जाॻी हथु खणी' = wake up and take hands off the tangle",
        "lines_dev": [
            "हर हर हथु हणी, मूरख मन कीनहूंअ खे,",
            "भली लोक परलोक जूं, ॻालिहियूं नितु ॻणी,",
            "दानवरु जाणी पाण खे, ताणी मंझि तणी,",
            "जाॻी हथु खणी, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "hara hara hathu haṇī, mūrakha mana kīnahūṁa khe,",
            "bhalī loka paraloka jūṁ, ɠālihiyūṁ nitu ɠaṇī,",
            "dānavaru jāṇī pāṇa khe, tāṇī maṁjhi taṇī,",
            "jāɠī hathu khaṇī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "व्यर्थ की तुच्छ बातों के लिए मूर्ख बार-बार छाती पीटते हैं,",
            "इस लोक और परलोक की कोरी बातें नित्य गिनते-सुनाते रहते हैं,",
            "स्वयं को बड़ा विद्वान समझकर वे अपने ही झंझटों में उलझ जाते हैं—",
            "सामी कहते हैं, जागकर हाथ खींच लें तो तुरंत सुखी हो जाएं।",
        ],
        "en": [
            "Beating their breasts over empty trifles again and again,",
            "Fools tally endless chatter about this world and the next;",
            "Deeming themselves grand scholars, they snare themselves in strife—",
            "Wake up and pull your hands away, says Saami, and peace arrives.",
        ],
        "poetic_hi": (
            "छोटी-छोटी बातों पर मूर्ख हाथ पीटते हैं,\n"
            "लोक-परलोक के किस्से रोज़ गिनते फिरते हैं;\n"
            "खुद को विद्वान मान झगड़ों में फँस जाते—\n"
            "जाग हाथ खींच लो सामी, तुरंत सुखी हो जाते!"
        ),
        "poetic_en": (
            "Wringing hands over hollow dust again and yet again,\n"
            "Tallying tales of earth and sky among loud, restless men.\n"
            "Strutting grand, they tangle tight inside their noisy rope—\n"
            "Wake and pull your hands free, says Saami: peace and hope."
        ),
        "explanation_hi": "'जाॻी हथु खणी'—समस्या बाहर सुलझाने की नहीं, जागकर व्यर्थ बहस से हाथ खींच लेने की है।",
        "explanation_en": "Freedom is often as simple as waking up and taking your hands off the quarrel.",
    },
    {
        "uid": "saami_murkha_be_049",
        "sloka_num": 118,
        "orig_sloka_num": 49,
        "sub_section": "Murkha (Be)",
        "book_page": 104,
        "pdf_page": 119,
        "variants_note": "fn.1 अवटारी = ख़ौफ़नाक सपनो (frightening nightmare)",
        "lines_dev": [
            "हर हर हथ हणिनि, मूरख मनु कीनहूंअ खे,",
            "अवटारी अविद्या जी, भवण मंझि पवनि,",
            "समुझी खे जिनि सूरमा, सामी सुखि सुमहनि,",
            "जाॻी ॾिठो जिनि, पुंहिंजी अखिनि पाण खे।",
        ],
        "lines_roman": [
            "hara hara hatha haṇini, mūrakha manu kīnahūṁa khe,",
            "avaṭārī avidyā jī, bhavaṇa maṁjhi pavani,",
            "samujhī khe jini sūramā, sāmī sukhi sumahani,",
            "jāɠī ɗiṭho jini, puṁhiṁjī akhini pāṇa khe.",
        ],
        "hi": [
            "व्यर्थ के शून्य-प्रपंच के लिए मूर्ख बार-बार अपना सिर-हाथ पीटते रहते हैं,",
            "वे अविद्या के भयानक दुस्वप्न के भँवर में जा गिरते हैं,",
            "सामी कहते हैं, जो शूरवीर इस मर्म को समझ गए वे परम सुख से विश्राम करते हैं—",
            "जिन्होंने जागकर अपनी ही आँखों से अपने आत्म-स्वरूप को देख लिया।",
        ],
        "en": [
            "Wringing hands over nothing, fools beat their weary breasts,",
            "Swept straight into the whirlpool of ignorance's dark dream;",
            "Heroes who saw straight through it sleep in peace, says Saami—",
            "Beholding their own true Self with wide-open eyes.",
        ],
        "poetic_hi": (
            "व्यर्थ बातों पर मूर्ख हाथ-सिर पीटते रहे,\n"
            "अविद्या के डरावने सपने में डूबते गए;\n"
            "समझ गए जो सूरमा वे चैन से सोते सामी—\n"
            "जाग अपनी आँखों जिन्होंने खुद को देख लिया!"
        ),
        "poetic_en": (
            "Beating breasts for empty smoke, fools whirl round and round,\n"
            "Caught inside ignorance's dark dream without firm ground.\n"
            "Brave souls who see clean through sleep deeply free of sighs—\n"
            "Waking to behold the Self with their very own eyes."
        ),
        "explanation_hi": "अविद्या कोई ठोस दुश्मन नहीं, केवल एक डरावना सपना ('अवटारी') है—जागते ही आँखें स्वयं को देख लेती हैं और भय मिट जाता है।",
        "explanation_en": "Ignorance is just a frightening nightmare; opening your own eyes reveals the Self and brings calm sleep.",
    },
    {
        "uid": "saami_murkha_be_050",
        "sloka_num": 119,
        "orig_sloka_num": 50,
        "sub_section": "Murkha (Be)",
        "book_page": 104,
        "pdf_page": 119,
        "variants_note": "fn.2 पीत पची = पीछा करने वाली; fn.3 संतोख = संतोष; fn.4 सत रिची = उत्तम भोजन/भोज",
        "lines_dev": [
            "बेहद बुक बची, माया मूरखनि खे,",
            "सामी सघनि कीनकी, पुरी पीत पची,",
            "खाई सुख संतोख जी, को साधू सत रिची,",
            "अनीत लखु अची, जंहिंखे ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "behada buka bacī, māyā mūrakhani khe,",
            "sāmī saghani kīnakī, purī pīta pacī,",
            "khāī sukha saṁtokha jī, ko sādhū sata ricī,",
            "anīta lakhu acī, jaṁhiṁkhe ɗinī satigurūa.",
        ],
        "hi": [
            "माया की असीम भूख मूर्खों को भीतर ही भीतर भस्म करती रहती है,",
            "सामी कहते हैं, पीछा करती हुई इस तृष्णा से वे ज़रा भी पार नहीं पा सकते,",
            "कोई सच्चा साधु ही संतोष और शांति के उत्तम भोज का स्वाद चखता है—",
            "जिसे सतगुरु ने आकर अद्वैत परम लक्ष्य का सीधा दर्शन करा दिया।",
        ],
        "en": [
            "Boundless hunger keeps devouring fools trapped inside Maya,",
            "Unable ever to outrun the craving at their heels, says Saami;",
            "Only some saint feasts calmly on contentment's rich table—",
            "To whom the true Guru came and gave the undivided Vision.",
        ],
        "poetic_hi": (
            "असीम भूख ने मूर्खों को माया में जलाया,\n"
            "पीछा करती तृष्णा से कोई बच न पाया;\n"
            "कोई साधु ही संतोष का उत्तम भोजन पाए—\n"
            "जिसे सतगुरु ने अद्वैत लक्ष्य प्रत्यक्ष दिखाया!"
        ),
        "poetic_en": (
            "Endless hunger gnaws the fool inside illusion's hall,\n"
            "Chased by craving at his heels he never flees at all.\n"
            "One saint dines royally upon contentment's feast so sweet—\n"
            "Shown the Undivided Vision at the true Guru's feet."
        ),
        "explanation_hi": "'सुख संतोख जी सत रिची'—तृष्णा असीम भूख है, जबकि संतोष ऐसा दिव्य भोज है जिसे एक बार चख लेने पर फिर कमी नहीं लगती।",
        "explanation_en": "Greed chases you with bottomless hunger; contentment serves a royal banquet after which nothing is lacking.",
    },
    {
        "uid": "saami_murkha_be_051",
        "sloka_num": 120,
        "orig_sloka_num": 51,
        "sub_section": "Murkha (Be)",
        "book_page": 104,
        "pdf_page": 119,
        "variants_note": "closes Murkha chapter (120 slokas total); fn.5 बीहन = बहस; fn.6 चाह = इच्छा; fn.7 थांउ = आराम जो हंधु (resting place)",
        "lines_dev": [
            "वादि विवादि बकी, मूरख मरनि मरम री,",
            "छॾी सुखु सरूप जो, बीहन चाह चकी,",
            "कोड़िनि मों कंहिं हिकड़े, लधो थांउ तकी,",
            "जंहिंखे पिरीति पकी, सामी ॾिनी सतिगुरूअ।",
        ],
        "lines_roman": [
            "vādi vivādi bakī, mūrakha marani marama rī,",
            "chaɗī sukhu sarūpa jo, bīhana cāha cakī,",
            "koṛini moṁ kaṁhiṁ hikaṛe, ladho thāṁu takī,",
            "jaṁhiṁkhe pirīti pakī, sāmī ɗinī satigurūa.",
        ],
        "hi": [
            "वाद-विवाद की बकवास करते हुए मूर्ख बिना मर्म जाने ही मर जाते हैं,",
            "अपने स्वरूप का सहज सुख छोड़कर वे बहसबाज़ी का कड़वा स्वाद चखते रहते हैं,",
            "करोड़ों में किसी एक विरले ने ही साधकर सच्चा विश्राम-स्थल पा लिया—",
            "जिसे, सामी कहते हैं, सतगुरु ने अपनी पक्की और अचल प्रीति प्रदान की!",
        ],
        "en": [
            "Prattling in endless debates, fools die without knowing the core,",
            "Trading true Being's joy for the sharp itch to argue;",
            "Only one in millions reached the true resting place—",
            "The one to whom the Guru gave ripe, steadfast love, says Saami.",
        ],
        "poetic_hi": (
            "वाद-विवाद बक-बक मूर्ख बिन मर्म मर गए,\n"
            "निज रूप का सुख छोड़ बहस की चाह चख गए;\n"
            "करोड़ों में किसी एक ने सच्चा ठिकाना पा लिया—\n"
            "सामी! जिसे सतगुरु ने पक्की प्रीति दे दी!"
        ),
        "poetic_en": (
            "Arguing endlessly aloud, fools perish off the track,\n"
            "Trading Being's ease to taste the sting of talking back.\n"
            "One soul in millions reached the quiet home of rest—\n"
            "Blessed by the true Guru's love, ripened in the breast."
        ),
        "explanation_hi": "'मूरख' प्रकरण का परम सौम्य समापन! बहस की भूख छोड़कर जो करोड़ों में एक सतगुरु से पक्की प्रीति पाता है, वही सच्चे विश्राम-धाम ('थांउ तकी') तक पहुँचता है।",
        "explanation_en": "Closing the 120-sloka Murkha chapter gently: step past debating, find the quiet resting place, and receive ripe love from the Guru.",
    },
]
