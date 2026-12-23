#!/usr/bin/env python3
"""Batch 5.3b: Murkha (Alif) #22-45 (san_0570.pdf pp.87-94, book pp.72-79).

Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "murkha"
CHAPTER_UID = "saami_ang_07_murkha"

CHAPTER_META_OVERRIDE = {
    "title": "मूरख प्रकरण 1: अमोलकु आहे, माणकु देही दीप रतनु",
    "theme": "मूढ़ मन की चेतावनी, मानव-जन्म का मूल्य और विवेक (भाग 1, अलिफ़ श्लोक 1–45)",
    "theme_en": "Warnings to the Deluded Mind and Value of Human Birth (Part 1, Alif Slokas 1–45)",
    "source_ref": "san_0570 Part 1, book pp. 65–79 (PDF pp. 80–94), Murkha (Alif) #1–45",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (मूरख अलिफ़, श्लोक 1–45)\n"
        "1. **अमोलक माणक और घर में राम (1–21)**: इस देह में अमूल्य आत्म-मणि छिपा है; उसे छोड़कर बाहर दसों दिशाओं में ढूँढ़ना और हठ में विष खाना मूढ़ मन की भूल है।\n"
        "2. **थोहर और पंडितों का कोरा वाद (22–34)**: कुछ लोग अमूल्य हीरा समुद्र में फेंककर काँच और काँटेदार थूहर घर ले आते हैं; कुछ पंडित बिना अनुभव के केवल वेदों की बाह्य बहस से अहंकार पालते हैं।\n"
        "3. **सत्य का एक अक्षर (35–45)**: पन्ने पलटने की बजाय भीतर के महासागर (मेहराण) में डुबकी लगाना ही मुक्ति है—जहाँ 'हक़ीक़त' केवल एक अक्षर के अनुभव में सिमट आती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_murkha_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Murkha",
        "book_page": 72,
        "pdf_page": 87,
        "variants_note": "gl. लारी = चिपकने वाला रस/मधु; गारे = गलाता/खोता है; var. मारिनि (को), पांहिंजी (गिया)",
        "lines_dev": [
            "मूरखु तो मारे, पंहिंजी हथिन पाण खे,",
            "लॻी माया मोह जी, कूड़ी लितु लारी,",
            "ॾिसे न सार सरूप खे, सामी संयारे,",
            "कुपण मंझि गारे, तो हीरा लाल अणमुलहा।",
        ],
        "lines_roman": [
            "mūrakhu to māre, paṁhiṁjī hathina pāṇa khe,",
            "laɠī māyā moha jī, kūṛī litu lārī,",
            "ɗise na sāra sarūpa khe, sāmī saṁyāre,",
            "kupaṇa maṁjhi gāre, to hīrā lāla aṇamulahā.",
        ],
        "hi": [
            "मूर्ख अपने ही हाथों से अपने आप को मारता रहता है,",
            "उसे माया के मोह की झूठी चिपकने वाली लत लग गई है,",
            "सामी कहते हैं, वह सँभलकर अपने सार-स्वरूप को नहीं देखता,",
            "और कंजूसी-कीचड़ (कुपण) में अनमोल हीरे और लाल गला देता है।",
        ],
        "en": [
            "The fool strikes down his own life with his very own hands,",
            "Stuck in the sticky, false honey-syrup of Maya's lure;",
            "Never turning carefully to behold his essential Form, says Saami—",
            "He wastes priceless diamonds and rubies inside clinging mire.",
        ],
        "poetic_hi": (
            "अपने ही हाथों मूर्ख अपना घात करे,\n"
            "माया-मोह की झूठी चिपचिप लत में पड़े;\n"
            "सँभलकर सार-स्वरूप सामी ज़रा न देखे—\n"
            "अनमोल हीरे-लाल यूँ ही गँवा डाले!"
        ),
        "poetic_en": (
            "With his own hands the fool brings ruin on his head,\n"
            "Caught in the sticky syrup Maya spreads instead.\n"
            "Never glancing steadily toward his essential Form—\n"
            "He melts down priceless rubies inside hoarding's storm."
        ),
        "explanation_hi": "माया का मोह मीठी चिपचिप लार ('लितु लारी') जैसा है—आकर्षक लगता है पर हाथ चिपकते ही अमूल्य आत्म-हीरा वहीं गल जाता है।",
        "explanation_en": "Like sticky syrup, clinging promises sweetness while dissolving the priceless diamonds of life right in our palms.",
    },
    {
        "uid": "saami_murkha_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Murkha",
        "book_page": 72,
        "pdf_page": 87,
        "variants_note": "gl. साकां = प्रशंसा/वचन; var. पाण (गर), वनि (को), ॾइ (को)",
        "lines_dev": [
            "पंहिंजो पाणु पते, तो मूरखु पाड़ मरम रे,",
            "साकां संतनि जूं ॿुधी, हथ कोन कीन हते,",
            "माणकु देह अमोल खे, थो सागर मंझि सटे,",
            "वठी कचु मथे, तो ॾई लाल अणमुलहा।",
        ],
        "lines_roman": [
            "paṁhiṁjo pāṇu pate, to mūrakhu pāṛa marama re,",
            "sākāṁ saṁtani jūṁ ɓudhī, hatha kona kīna hate,",
            "māṇaku deha amola khe, tho sāgara maṁjhi saṭe,",
            "vaṭhī kacu mathe, to ɗaī lāla aṇamulahā.",
        ],
        "hi": [
            "बिना मर्म के मूर्ख अपने ही आप को जड़ से गँवाता-पिसता रहता है,",
            "संतों के अमूल्य वचन सुनकर भी वह काम के लिए हाथ नहीं बढ़ाता,",
            "इस अमूल्य माणक जैसी देह को वह संसार-सागर में फेंक देता है,",
            "और अनमोल लाल देकर बदले में तुच्छ काँच उठा लेता है।",
        ],
        "en": [
            "Bereft of discernment, the fool ruins himself down to the root,",
            "Hearing saints' praises and wisdom, he never lifts a hand to act;",
            "He hurls this priceless ruby body straight into the ocean—",
            "Handing away priceless gems just to clutch cheap glass.",
        ],
        "poetic_hi": (
            "बिन मर्म मूर्ख खुद को जड़ से खोता रहे,\n"
            "संतों के वचन सुनकर भी हाथ न बढ़ाए;\n"
            "अमोल माणक देह को सागर में फेंक देता—\n"
            "अनमोल लाल देकर काँच उठा ले आता है!"
        ),
        "poetic_en": (
            "Senseless, the fool undoes himself right to the very root,\n"
            "Hearing the saints' clear speech without lifting a foot.\n"
            "He throws this priceless ruby body straight out to the tide—\n"
            "Trading immortal gems for glass and clutching it with pride."
        ),
        "explanation_hi": "संत-वचन सुनना तभी सार्थक है जब 'हथ हते' (आचरण में हाथ आगे बढ़े), वरना अमूल्य जन्म काँच के बदले यूँ ही बिक जाता है।",
        "explanation_en": "Listening to saints bears fruit only when we act; otherwise the priceless body goes overboard for trinkets of glass.",
    },
    {
        "uid": "saami_murkha_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Murkha",
        "book_page": 72,
        "pdf_page": 87,
        "variants_note": "gl. गरबु = अहंकार; var. मन (गिया), के नाना (को)",
        "lines_dev": [
            "अंधो थी पहर मरे, तो मूरखु जीअ मन में,",
            "जाणी सति संसार खे, तो नाना आस धरे,",
            "काया माया कुल जो, गरबु गुमानु करे,",
            "सामी ॾिसी तरे, मिरग तिरसना जे जल खे।",
        ],
        "lines_roman": [
            "aṁdho thī pahara mare, to mūrakhu jīa mana meṁ,",
            "jāṇī sati saṁsāra khe, to nānā āsa dhare,",
            "kāyā māyā kula jo, garabu gumānu kare,",
            "sāmī ɗisī tare, miraga tirasanā je jala khe.",
        ],
        "hi": [
            "मूर्ख अपने मन में अंधा होकर हर घड़ी घुट-घुटकर मरता है,",
            "संसार को सत्य मानकर वह अनेक प्रकार की आशाएँ पालता है,",
            "काया, माया और कुल का व्यर्थ घमंड व गुमान करता है—",
            "सामी कहते हैं, वह केवल मृगतृष्णा के जल को देखकर दौड़ता और तैरता रहता है।",
        ],
        "en": [
            "Blind inside his mind, the fool dies every watch of the day,",
            "Taking the world for truth, he nurses a hundred hopes;",
            "Boasting proudly of body, wealth, and family lineage—",
            "Attempting, says Saami, to swim in the waters of a mirage.",
        ],
        "poetic_hi": (
            "मन में अंधा मूर्ख हर घड़ी मरता रहता है,\n"
            "जग को सच मान अनेक आशाएँ धरता है;\n"
            "काया, माया, कुल का झूठा गुमान रखे—\n"
            "मृगतृष्णा देख सामी उसे पार तैरता है!"
        ),
        "poetic_en": (
            "Blind inside his mind, the fool dies hour after hour,\n"
            "Calling the shifting world true, hugging hopes that sour.\n"
            "Puffed up with body, wealth, and clan before the empty sky—\n"
            "Trying to swim a desert mirage shimmering bone-dry."
        ),
        "explanation_hi": "काया, धन और कुल—इन तीनों पर किया गया गर्व मृगतृष्णा में तैरने जैसा ही व्यर्थ है; ये किसी भी पल साथ छोड़ सकते हैं।",
        "explanation_en": "Pride in body, possessions, or lineage tries to swim across desert shimmer—impressive in dream, dry upon touch.",
    },
    {
        "uid": "saami_murkha_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Murkha",
        "book_page": 73,
        "pdf_page": 88,
        "variants_note": "straightforward contrast between dream-world & witnessing Creator",
        "lines_dev": [
            "सुपने जो संसारु, मूरख जाणनि सभु सति,",
            "काया माया कुल सां, परची कनि पियारु,",
            "सामी ॾिसनि न सुरति, साखी सिरजणहारु,",
            "नाहक़ु थिनि ख़ुआरु, ता भुली पाणु भरम में।",
        ],
        "lines_roman": [
            "supane jo saṁsāru, mūrakha jāṇani sabhu sati,",
            "kāyā māyā kula sāṁ, paracī kani piyāru,",
            "sāmī ɗisani na surati, sākhī sirajaṇahāru,",
            "nāhaqu thini khuāru, tā bhulī pāṇu bharama meṁ.",
        ],
        "hi": [
            "स्वप्न जैसे संसार को मूर्ख लोग पूरी तरह सत्य मान बैठते हैं,",
            "काया, माया और कुल के साथ रच-बसकर उन्हीं से प्रेम करते हैं,",
            "सामी कहते हैं, वे सुरति से उस साक्षी सृष्टिकर्ता को कभी नहीं देखते,",
            "और भ्रम में स्वयं को भुलाकर अकारण ही दुर्गति व दुख पाते हैं।",
        ],
        "en": [
            "Fools deem this entire dream-world to be solid truth,",
            "Clinging warmly to body, riches, and family clan,",
            "Never turning mindfulness, says Saami, to the witnessing Creator—",
            "And straying inside error, they bring ruin on themselves for nothing.",
        ],
        "poetic_hi": (
            "सपने के संसार को मूर्ख सच मान बैठते हैं,\n"
            "काया, माया और कुल से ही नेह जोड़ते हैं;\n"
            "साक्षी सिरजनहार को सुरति से न देखें सामी—\n"
            "भरम में खुद को भूल व्यर्थ दुर्गति पाते हैं!"
        ),
        "poetic_en": (
            "Fools swear this painted dream-world stands solid, sure, and fast,\n"
            "Pouring their love on body, purse, and kin that cannot last.\n"
            "Never turning watchful sight toward the Maker near—\n"
            "They wreck themselves for nothing inside a cloud of fear."
        ),
        "explanation_hi": "'नाहक़ु थिनि ख़ुआरु'—अधिकांश दुख अनिवार्य नहीं होते; वे बस स्वप्न-जगत से अति प्रेम और साक्षी प्रभु की विस्मृति से उपजते हैं।",
        "explanation_en": "Most misery is entirely needless ('nāhaqu'): born from mistaking a passing dream for truth and overlooking the Witness.",
    },
    {
        "uid": "saami_murkha_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Murkha",
        "book_page": 73,
        "pdf_page": 88,
        "variants_note": "gl. मूढ़ु = मूर्ख; जरे = जलती है; संसे; वरतु = पत्ता/आवरण; var. काया माया (को), तॾहीं (को), जॾहीं (को)",
        "lines_dev": [
            "वेठो मूढ़ु करे, माया काया पांहिंजी,",
            "पीती थिनि न कंहिंजूं, नाहक़ु जीअ जरे,",
            "करे ॾिसी कीनकी, अविदिया पतु परे,",
            "तॾी वरतु वरे, जॾी सामी मिले सतिगुरू।",
        ],
        "lines_roman": [
            "veṭho mūṛhu kare, māyā kāyā pāṁhiṁjī,",
            "pītī thini na kaṁhiṁjūṁ, nāhaqu jīa jare,",
            "kare ɗisī kīnakī, avidiyā patu pare,",
            "taɗī varatu vare, jaɗī sāmī mile satigurū.",
        ],
        "hi": [
            "मूढ़ व्यक्ति बैठा हुआ काया और माया को अपना मानता रहता है,",
            "कोई भी वस्तु किसी की होकर नहीं ठहरती, फिर भी जीव अकारण जलता रहता है,",
            "वह अविद्या का पर्दा परे हटाकर तनिक भी नहीं देखता—",
            "सामी कहते हैं, वह आवरण तभी हटता है जब सच्चे सतगुरु मिल जाते हैं।",
        ],
        "en": [
            "The dullard sits claiming body and Maya as his own,",
            "Yet nothing belongs to anyone—still his soul burns in vain;",
            "He will not push aside the curtain of ignorance to look—",
            "That veil turns back, says Saami, only when the true Guru meets him.",
        ],
        "poetic_hi": (
            "मूढ़ बैठा काया-माया को अपनी मान रहा,\n"
            "कुछ नहीं किसी का, फिर भी जीव व्यर्थ जल रहा;\n"
            "अविद्या का पर्दा परे हटाकर न देखे—\n"
            "सामी! वह घूँघट तभी हटा जब सतगुरु मिल गया!"
        ),
        "poetic_en": (
            "The dullard sits insisting flesh and wealth are his to own,\n"
            "Though nothing stays with anyone—yet burns in grief alone.\n"
            "He never slides the veil back to test what hides inside—\n"
            "That cover lifts, says Saami, once the true Guru stands beside."
        ),
        "explanation_hi": "'पीती थिनि न कंहिंजूं'—जब कुछ स्थायी रूप से किसी का होता ही नहीं, तो उसे खोने के डर में जलना केवल अविद्या का पर्दा है।",
        "explanation_en": "Nothing stays permanently owned by anyone; burning to hold passing shapes ends the instant the Guru lifts the veil.",
    },
    {
        "uid": "saami_murkha_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Murkha",
        "book_page": 73,
        "pdf_page": 88,
        "variants_note": "gl. अपरंपारु = जिसका रूप-रंग न जाना जा सके; पुजनि = पूजते हैं; संत (को)",
        "lines_dev": [
            "देवि अऊं देवा, मूरख पूजिनि मति रे,",
            "लाइनि भोगु पिरानित जो, केर कंधे मेवा,",
            "विरलो को साधु करे, सामी सुध सेवा,",
            "अलख अपेवा, पूरनु ॾिसी परेम सां।",
        ],
        "lines_roman": [
            "devi aūṁ devā, mūrakha pūjini mati re,",
            "lāini bhogu pirānita jo, kera kaṁdhe mevā,",
            "viralo ko sādhu kare, sāmī sudha sevā,",
            "alakha apevā, pūranu ɗisī parema sāṁ.",
        ],
        "hi": [
            "विवेकहीन मूर्ख बाहर देवी-देवताओं की पूजा करते रहते हैं,",
            "वे संदेह से भरे भोग-प्रसाद और मेवे चढ़ाते हैं—भला यह सब किसके काम आए?",
            "सामी कहते हैं, कोई विरला साधु ही सच्ची-शुद्ध सेवा करता है—",
            "वह प्रेम के साथ उस अलख और अपरंपार पूर्ण प्रभु के दर्शन करता है।",
        ],
        "en": [
            "Without insight, fools worship outer gods and goddesses,",
            "Offering heaps of sweets and fruits wrapped in doubting habit;",
            "Only some rare saint performs true, pure service, says Saami—",
            "Beholding with love the Unseen, Complete, Beyond-all-measure.",
        ],
        "poetic_hi": (
            "बिन मति मूर्ख देवी-देवताओं की पूजा करते,\n"
            "मेवे-मिठाई का भोग धर संशय में ही रहते;\n"
            "कोई विरला साधु ही सच्ची सेवा करता सामी—\n"
            "प्रेम संग अलख अपार पूर्ण को देखता है!"
        ),
        "poetic_en": (
            "Unthinking crowds bow down to statues made of stone and clay,\n"
            "Piling fruits and sweetmeats up while doubt eats peace away.\n"
            "One rare saint renders spotless service, Saami, calm and free—\n"
            "Beholding with pure love the Unseen Whole beyond degree."
        ),
        "explanation_hi": "'सुध सेवा' (शुद्ध सेवा) बाहरी भोग-चढ़ावे से आगे बढ़कर सर्वव्यापी, अलख और पूर्ण परमात्मा को प्रेम से देखने की साधना है।",
        "explanation_en": "True service goes past outer offerings to pure, loving sight of the Unseen, complete Divine.",
    },
    {
        "uid": "saami_murkha_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Murkha",
        "book_page": 74,
        "pdf_page": 89,
        "variants_note": "gl. घड़ि = बनावट/रूप; पांधीअड़ो = यात्री; echoes Maya (Be) #14 (Death on shoulder)",
        "lines_dev": [
            "समुझे कीन सिड़ियो, न को आ पांधीअड़ो पंध जो,",
            "रातियूं ॾींहं कंध ते, वेहिसि कालु चढ़ियो,",
            "ॻाल्ह न मने कंहिंजी, अविदिया मंझि अड़ियो,",
            "सामी अण घड़ियो, घड़े घाटु अंदर में।",
        ],
        "lines_roman": [
            "samujhe kīna siṛiyo, na ko ā pāṁdhīaṛo paṁdha jo,",
            "rātiyūṁ ɗīṁhaṁ kaṁdha te, vehisi kālu caṛhiyo,",
            "ɠālha na mane kaṁhiṁjī, avidiyā maṁjhi aṛiyo,",
            "sāmī aṇa ghaṛiyo, ghaṛe ghāṭu aṁdara meṁ.",
        ],
        "hi": [
            "यह ज़िद्दी मूर्ख कुछ नहीं समझता, न ही वह सच्चे मार्ग का यात्री है,",
            "दिन-रात काल उसके कंधे पर सवार होकर बैठा है,",
            "फिर भी अविद्या में अटका हुआ वह किसी की सही बात नहीं मानता—",
            "सामी कहते हैं, वह अपने मन के भीतर अनगढ़े हवाई किले (बनावट) गढ़ता रहता है!",
        ],
        "en": [
            "Stubbornly dull, he grasps nothing and walks no true road,",
            "Though Death sits perched upon his shoulder night and day;",
            "Caught in ignorance, he heeds no wise word from anyone—",
            "Carving phantom designs inside his head, says Saami!",
        ],
        "poetic_hi": (
            "हठी मूर्ख कुछ न समझे, न सच्चे पथ का राही है,\n"
            "रात-दिन कंधे पर काल चढ़ा बैठा है;\n"
            "किसी की बात न माने, अविद्या में अड़ा है—\n"
            "सामी! मन के भीतर झूठे महल गढ़ रहा है!"
        ),
        "poetic_en": (
            "Stiff-necked, he understands nothing, no traveler on the Way,\n"
            "Though Death sits riding on his shoulder every night and day.\n"
            "Trapped inside ignorance, he shuts his ears to sound advice—\n"
            "Sketching airy blueprints deep inside his head of ice."
        ),
        "explanation_hi": "जब मृत्यु कंधे पर सवार हो तब भी यदि हम किसी की भली बात सुनने को तैयार न हों और हवाई किले बनाते रहें—यही मूर्खता की पराकाष्ठा है।",
        "explanation_en": "Refusing good counsel while sketching airy plans with Death sitting on one's shoulder is Saami's blunt portrait of self-deception.",
    },
    {
        "uid": "saami_murkha_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Murkha",
        "book_page": 74,
        "pdf_page": 89,
        "variants_note": "gl. थोहर = काँटेदार कैक्टस; अंब = आम का फल; करोड़ = रत्न/हीरा; vivid agricultural contrast",
        "lines_dev": [
            "मूरखु कीन हते, कूड़ कपट परपंच कों,",
            "माणकु देह अमोल खे, थो सागर मंझि सटे,",
            "थोहर लाई घर में, सामी अंब पते,",
            "मोतियनि सां मते, थो वठे कचु करोड़ जो।",
        ],
        "lines_roman": [
            "mūrakhu kīna hate, kūṛa kapata parapaṁca koṁ,",
            "māṇaku deha amola khe, tho sāgara maṁjhi saṭe,",
            "thohara lāī ghara meṁ, sāmī aṁba pate,",
            "motiyani sāṁ mate, tho vaṭhe kacu kroṛa jo.",
        ],
        "hi": [
            "मूर्ख झूठ, कपट और प्रपंच को छोड़ने के लिए हाथ तक नहीं हिलाता,",
            "वह इस अमूल्य माणक-देह को संसार-सागर में फेंक देता है,",
            "मीठे आम के पेड़ उखाड़कर घर में काँटेदार थूहर लगा लेता है—",
            "सामी कहते हैं, करोड़ों के मोतियों को बदलकर वह काँच के टुकड़े खरीद लेता है!",
        ],
        "en": [
            "The fool lifts not a finger against deceit, fraud, and show,",
            "Tossing this priceless ruby body straight into the sea;",
            "Uprooting mango trees, he plants thorny cactus in his yard—",
            "Trading pearls, says Saami, for heaps of worthless glass!",
        ],
        "poetic_hi": (
            "झूठ-कपट-प्रपंच को मूर्ख ज़रा न हटाए,\n"
            "अमोल माणक-देह को सागर में बहाए;\n"
            "आम उखाड़कर घर में काँटों का थूहर लगाए—\n"
            "सामी! मोती बेच करोड़ों का काँच ले आए!"
        ),
        "poetic_en": (
            "He lifts no hand against deceit or hollow worldly show,\n"
            "Hurling this priceless ruby body down the tide below.\n"
            "Pulling out ripe mango trees to plant sharp thorns at home—\n"
            "Trading pearls for sparkling glass across the world to roam."
        ),
        "explanation_hi": "'थोहर लाई घर में, अंब पते' (आम उखाड़कर थूहर लगाना) सिंधी-राजस्थानी लोकजीवन की अद्भुत उपमा है—मधुर प्रेम छोड़कर हम कड़वी ईर्ष्या-चिंता घर में रोप लेते हैं।",
        "explanation_en": "Uprooting sweet mango trees to plant thorny cactus in one's courtyard paints how fools replace joy with bitter resentment.",
    },
    {
        "uid": "saami_murkha_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Murkha",
        "book_page": 74,
        "pdf_page": 89,
        "variants_note": "gl. सुगम = अज्ञानी/भोंदू जो हवास से न समझे; तॾहीं (को, गिया), जॾहीं (को, गिया)",
        "lines_dev": [
            "दौलत बिना दमु, कूड़ा हणनि कीतरा,",
            "ॻाल्हियूं पद अगम जूं, सामी कनि सुगमु,",
            "रखनि न रतीअ जेतिरो, मूरख मन मरमु,",
            "जॾी पवनि कमु, तॾी रोई वहनि राह ते।",
        ],
        "lines_roman": [
            "daulata binā damu, kūṛā haṇani kītarā,",
            "ɠālhiyūṁ pada agama jūṁ, sāmī kani sugamu,",
            "rakhani na ratīa jetiro, mūrakha mana maramu,",
            "jaɗī pavani kamu, taɗī roī vahani rāha te.",
        ],
        "hi": [
            "असली आत्म-दौलत के बिना कितने ही झूठे लोग डींगें मारते हैं,",
            "सामी कहते हैं, वे अज्ञानी अगम पद की बड़ी-बड़ी बातें करते फिरते हैं,",
            "पर मूर्ख अपने मन में रत्ती भर भी वास्तविक मर्म-विवेक नहीं रखते—",
            "और जब कठिन समय आन पड़ता है, तो रास्ते में बैठकर रोने लगते हैं।",
        ],
        "en": [
            "Empty of real wealth, how many braggarts boast out loud,",
            "Talking breezily, says Saami, about the unreachable state;",
            "Yet lacking even a grain of living insight in their heart—",
            "When true trial arrives, they sit weeping by the roadside.",
        ],
        "poetic_hi": (
            "सच्ची दौलत बिना कितने झूठे डींगें हाँकते,\n"
            "अगम पद की बड़ी बातें बिन अनुभव ही बाँचते;\n"
            "मन में रत्ती भर भी सामी मर्म न रखते—\n"
            "जब काम आन पड़े, तब राह में रोते फिरते!"
        ),
        "poetic_en": (
            "Broke of true treasure, how many talk grand and bold,\n"
            "Describing the Unreachable like tales cheaply sold!\n"
            "Keeping not a single grain of insight in the breast—\n"
            "They break down weeping on the road when life puts them to test."
        ),
        "explanation_hi": "बड़ी आध्यात्मिक बातें करना आसान है, पर असली कसौटी तब आती है जब संकट आन पड़ता है—अनुभवहीन वक्ता तभी राह पर रो बैठता है।",
        "explanation_en": "Borrowed talk about high states sounds effortless until hardship arrives and reveals whether insight truly lives inside.",
    },
    {
        "uid": "saami_murkha_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Murkha",
        "book_page": 75,
        "pdf_page": 90,
        "variants_note": "vivid finale: departing weeping blood ('वुठंदा रतु अखिन मों')",
        "lines_dev": [
            "मूरख हीअ हीअ कनि, माया कारणु मन में,",
            "सति जाणी संसार खे, नाना ॾुख सहनि,",
            "कालु पंहिंजे कंध ते, अंधा कीन ॾिसनि,",
            "सामी हलिया वञनि, वुठंदा रतु अखिन मों।",
        ],
        "lines_roman": [
            "mūrakha hīa hīa kani, māyā kāraṇu mana meṁ,",
            "sati jāṇī saṁsāra khe, nānā ɗukha sahani,",
            "kālu paṁhiṁje kaṁdha te, aṁdhā kīna ɗisani,",
            "sāmī haliā vañani, vuṭhaṁdā ratu akhina moṁ.",
        ],
        "hi": [
            "मूर्ख अपने मन में माया के लिए 'हाय-हाय' करते रहते हैं,",
            "संसार को सत्य जानकर वे नाना प्रकार के दुख सहते हैं,",
            "अंधे बनकर वे अपने ही कंधे पर बैठे काल को नहीं देखते,",
            "और, सामी कहते हैं, अंत में आँखों से लहू बहाते हुए खाली हाथ विदा हो जाते हैं।",
        ],
        "en": [
            "Fools sigh 'alas, alas' inside their minds over Maya,",
            "Taking the world for truth, they bear a hundred pains;",
            "Blind, they fail to see Death perched upon their shoulder—",
            "And depart, says Saami, shedding tears of blood.",
        ],
        "poetic_hi": (
            "माया के लिए मूर्ख मन में हाय-हाय करते,\n"
            "जग को सच मान अनेक दुख सिर पर धरते;\n"
            "अपने कंधे पर बैठा काल अंधों को न दिखे—\n"
            "सामी! आँखों से ख़ून रोते खाली हाथ विदा होते!"
        ),
        "poetic_en": (
            "Over Maya fools lament with endless sighs within,\n"
            "Mistaking dreams for stone and swallowing woe and din.\n"
            "Blind to Death riding on their shoulder night and day—\n"
            "They leave this world, says Saami, weeping blood along the way."
        ),
        "explanation_hi": "'वुठंदा रतु अखिन मों'—अंत समय का पश्चाताप बहुत भारी होता है यदि पूरा जीवन केवल माया के संचय में बीत जाए।",
        "explanation_en": "Hardest of all tears are late regrets shed at the very exit door after spending a whole life on Maya alone.",
    },
    {
        "uid": "saami_murkha_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Murkha",
        "book_page": 75,
        "pdf_page": 90,
        "variants_note": "gl. अगाह = बेहद/अगाध; समाधि = ध्यान; सामी critique of hollow pandits (#32-34)",
        "lines_dev": [
            "मूरख करिनि वादा, बिना समुझ सरूप जी,",
            "ॻाल्हियूं वेदन जूं ॿुधी, सामी रखनि न यादि,",
            "परची लहनि कीनकी, आतम पदु अगाध,",
            "बिना सुख समाधि, पंडित जाणनि पाण खे।",
        ],
        "lines_roman": [
            "mūrakha karini vādā, binā samujha sarūpa jī,",
            "ɠālhiyūṁ vedana jūṁ ɓudhī, sāmī rakhani na yādi,",
            "paracī lahani kīnakī, ātama padu agādha,",
            "binā sukha samādhi, paṁḍita jāṇani pāṇa khe.",
        ],
        "hi": [
            "निज स्वरूप की समझ के बिना मूर्ख लोग कोरे वाद-विवाद करते हैं,",
            "वेदों की बातें सुनकर भी, सामी कहते हैं, वे उनका सार याद नहीं रखते,",
            "वे अथाह आत्म-पद का कोई जीवंत परिचय नहीं पा सकते,",
            "फिर भी बिना सुख और समाधि के वे स्वयं को बड़े पंडित समझ बैठते हैं।",
        ],
        "en": [
            "Without knowing the true Self, fools spin hollow arguments,",
            "Hearing Vedic sayings, says Saami, they hold none in heart;",
            "Never coming close to the fathomless state of the Self—",
            "Without peace or stillness, they still fancy themselves pandits!",
        ],
        "poetic_hi": (
            "स्वरूप की समझ बिन मूर्ख बहसें किया करते,\n"
            "वेदों की बातें सुनकर भी याद न धरा करते;\n"
            "अथाह आत्म-पद से ज़रा भी न परिचित हुए—\n"
            "बिन सुख-समाधि खुद को बड़ा पंडित समझा करते!"
        ),
        "poetic_en": (
            "Clueless about the Self, fools wage loud debates all day,\n"
            "Hearing ancient Vedic truth only to throw it away.\n"
            "Strangers to the boundless ground of peace and quiet grace—\n"
            "Still calling themselves pandits with a proud and solemn face!"
        ),
        "explanation_hi": "#32–34 में सामी पाखंडी पांडित्य पर सटीक प्रहार करते हैं—यदि वेदों के अध्ययन से जीवन में शांति और समाधि नहीं आई, तो वह केवल अहंकार का बोझ है।",
        "explanation_en": "Opening a crisp trio on empty scholarship, Saami notes that learning without stillness merely crowns ego with a title.",
    },
    {
        "uid": "saami_murkha_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Murkha",
        "book_page": 75,
        "pdf_page": 90,
        "variants_note": "gl. वुद = रीति/युक्ति; बारे = बुझाता/भटकाता है; var. मान (को)",
        "lines_dev": [
            "पंडितु पुकारे, वेद ॿुधाई वुद सां,",
            "साकां ॾिए सम जूं, सभ जो मनु तारे,",
            "रखी चाह अंदर में, पाणु न संभारे,",
            "वेंदो सो हारे, हीरो जनमु हथन मों।",
        ],
        "lines_roman": [
            "paṁḍitu pukāre, veda ɓudhāī vuda sāṁ,",
            "sākāṁ ɗie sama jūṁ, sabha jo manu tāre,",
            "rakhī cāha aṁdara meṁ, pāṇu na saṁbhāre,",
            "veṁdo so hāre, hīro janamu hathana moṁ.",
        ],
        "hi": [
            "पंडित बड़े विधि-विधान के साथ ऊँचे स्वर में वेद सुनाता फिरता है,",
            "समता के वचन कहकर वह सब लोगों के मन को प्रसन्न करता है,",
            "पर भीतर कामना-वासना रखकर वह स्वयं को नहीं सँभालता—",
            "और अंततः हाथों से मानव-जन्म का अमूल्य हीरा हारकर चला जाता है।",
        ],
        "en": [
            "The pandit booms forth Vedic texts with polished skill,",
            "Singing praises of equipoise to win every listener's heart;",
            "Yet nursing secret cravings inside, he never minds himself—",
            "And departs having lost the diamond of birth right from his hands.",
        ],
        "poetic_hi": (
            "पंडित ढंग से ऊँचे स्वर में वेद सुनाता है,\n"
            "समता की साखियाँ कह सबका मन रिझाता है;\n"
            "पर भीतर चाह छिपाए खुद को नहीं सँभाले—\n"
            "हाथों से हीरा-जनम हारकर विदा हो जाता है!"
        ),
        "poetic_en": (
            "The scholar chants high Vedic verse with polished voice and art,\n"
            "Praising even-mindedness to charm each listening heart.\n"
            "Yet nursing cravings deep inside, unguarded at the core—\n"
            "He lets the diamond of his life slip straight down to the floor."
        ),
        "explanation_hi": "दूसरों को समता का उपदेश देना सरल है, पर भीतर बैठी चाह को सँभाले बिना उपदेशक स्वयं हार जाता है।",
        "explanation_en": "Eloquent sermons about peace win applause, yet unexamined craving quietly steals the preacher's own jewel.",
    },
    {
        "uid": "saami_murkha_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Murkha",
        "book_page": 76,
        "pdf_page": 91,
        "variants_note": "vivid metaphor of handing the rope of one's mind over to others",
        "lines_dev": [
            "मूरखु वादि कथे, पंडितु जाणे पाण खे,",
            "ॿुधायाईं सभ खे, चारही वेद चए,",
            "सामी सार सरूप खे, कियाईं कीन सही,",
            "वेड़ो पाणु वही, ॾई हथ बियन खे।",
        ],
        "lines_roman": [
            "mūrakhu vādi kathe, paṁḍitu jāṇe pāṇa khe,",
            "ɓudhāyāīṁ sabha khe, cārahī veda cae,",
            "sāmī sāra sarūpa khe, kiyāīṁ kīna sahī,",
            "veṛo pāṇu vahī, ɗaī hatha biyana khe.",
        ],
        "hi": [
            "मूर्ख कोरा वाद-विवाद करता है और स्वयं को बड़ा पंडित समझता है,",
            "चारों वेदों का पाठ बोल-बोलकर उसने सबको सुना दिया,",
            "पर सामी कहते हैं, अपने सार-स्वरूप को उसने ठीक से नहीं पहचाना,",
            "और दूसरों के हाथों अपनी डोर सौंपकर वह स्वयं बहा जा रहा है।",
        ],
        "en": [
            "The fool preaches debates and thinks himself a learned pandit,",
            "Reciting all four Vedas aloud to everyone around;",
            "Yet never truly recognized his own essential Form, says Saami—",
            "Handing his oars to others while drifting away himself.",
        ],
        "poetic_hi": (
            "वाद-विवाद रच मूर्ख खुद को पंडित माने,\n"
            "चारों वेद सुना सबको ज्ञान बखाने;\n"
            "पर अपना सार-स्वरूप सामी ज़रा न जाना—\n"
            "औरों को हाथ सौंप खुद भव-धार में बह जाने!"
        ),
        "poetic_en": (
            "The fool spins speeches proudly, calling himself a sage,\n"
            "Reciting all four Vedas out from page to shining page.\n"
            "Yet missing his essential Form, says Saami—watch him drift,\n"
            "Putting his hand in strangers' fists while waters swell and lift."
        ),
        "explanation_hi": "दूसरों की प्रशंसा के हाथ अपनी जीवन-डोर थमाने से चार वेदों का ज्ञान भी हमें बहने से नहीं रोक सकता।",
        "explanation_en": "Memorizing all four Vedas still drifts away if you let other people's praise steer your own boat.",
    },
    {
        "uid": "saami_murkha_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Murkha",
        "book_page": 76,
        "pdf_page": 91,
        "variants_note": "gl. ॻुल = गुलामी/गला; echoes Maya (Be) #12",
        "lines_dev": [
            "मूरखु चौरासी, भुली पवे तो पाणहीं,",
            "अविदिया जी अहंकार जी, पाई ॻुल फासी,",
            "सामी सदाई रहे, मद में मवासी,",
            "अती अबिनासी, ॾिओ न ॾिसे देह में।",
        ],
        "lines_roman": [
            "mūrakhu caurāsī, bhulī pave to pāṇahīṁ,",
            "avidiyā jī ahaṁkāra jī, pāī ɠula phāsī,",
            "sāmī sadāī rahe, mada meṁ mavāsī,",
            "atī abināsī, ɗio na ɗise deha meṁ.",
        ],
        "hi": [
            "मूर्ख स्वयं भूलकर चौरासी लाख योनियों के चक्र में जा पड़ता है,",
            "अविद्या के अहंकार का फंदा उसने अपने ही गले डाल लिया है,",
            "सामी कहते हैं, मद में उद्धत-मस्त रहकर वह",
            "इसी देह के भीतर चमकते अविनाशी आत्म-दीपक को नहीं देखता।",
        ],
        "en": [
            "All by himself the fool drops into eighty-four rounds,",
            "Slipping ignorance's proud noose around his own neck;",
            "Forever swaggering drunk in pride, says Saami—",
            "He never sees the undying lamp shining inside this body.",
        ],
        "poetic_hi": (
            "चौरासी के फेर में मूर्ख आप ही पड़ता,\n"
            "अविद्या-अहं का फंदा खुद गले धरता;\n"
            "सामी! मद में सदा उद्धत बना रहकर—\n"
            "देह भीतर अविनाशी दीप न देख सकता!"
        ),
        "poetic_en": (
            "By his own hand the fool drops down the eighty-four long wheel,\n"
            "Knotting pride's noose round his neck with tight relentless zeal.\n"
            "Swaggering drunk upon himself, says Saami, blind to grace—\n"
            "Missing the deathless lamp that glows right inside this place."
        ),
        "explanation_hi": "गले का फंदा भी अपना डाला हुआ है और भीतर का अविनाशी दीप भी अपने ही घर में जल रहा है—बस मद का नशा उतरने की देर है।",
        "explanation_en": "Ego knots the noose right around the throat while the undying lamp quietly shines indoors.",
    },
    {
        "uid": "saami_murkha_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Murkha",
        "book_page": 76,
        "pdf_page": 91,
        "variants_note": "gl. जमु = लश्कर/सेना; हासी = हँसी; mirrors Maya finale paradox",
        "lines_dev": [
            "मूरखु चौरासी, भुली पवे तो पाणहीं,",
            "न को जमु कण धरम कण, न को कैदु फासी,",
            "ॾिसी इन्हि ॻाल्ह खे, अचे मन हासी,",
            "सामी अबिनासी, नासु मञे थी निंड में।",
        ],
        "lines_roman": [
            "mūrakhu caurāsī, bhulī pave to pāṇahīṁ,",
            "na ko jamu kaṇa dharama kaṇa, na ko kaidu phāsī,",
            "ɗisī inhi ɠālha khe, ace mana hāsī,",
            "sāmī abināsī, nāsu mañe thī niṁḍa meṁ.",
        ],
        "hi": [
            "मूर्ख स्वयं भूलकर चौरासी के चक्र में पड़ जाता है,",
            "वास्तव में न कोई यम-सेना है, न धर्मराज का बंधन और न कोई क़ैद-फाँसी!",
            "इस बात को देखकर मन में हँसी आ जाती है—",
            "सामी कहते हैं, अविनाशी आत्मा नींद में पड़ा हुआ स्वयं को नश्वर मान बैठा है!",
        ],
        "en": [
            "All by himself the fool drops into eighty-four rounds,",
            "Though no army of Death, no court, no jail or noose exists!",
            "Seeing this plainly brings laughter straight to the heart—",
            "The Immortal One, says Saami, dreams itself mortal in sleep!",
        ],
        "poetic_hi": (
            "चौरासी के फेर में मूर्ख आप ही पड़ा,\n"
            "न कोई यम-दूत है न क़ैद-फाँसी खड़ी!\n"
            "यह बात सोचकर मन में हँसी आ जाती सामी—\n"
            "अविनाशी खुद नींद में नश्वर मान बैठा है!"
        ),
        "poetic_en": (
            "By his own hand the fool steps down the eighty-four long track,\n"
            "Though no grim army waits in chains and no dark jail holds back!\n"
            "Seeing that clearly fills the heart with quiet mirth and cheer—\n"
            "The Deathless dreams it's going to die right inside slumber here!"
        ),
        "explanation_hi": "यमराज की सेना या फाँसी बाहर नहीं—अविनाशी आत्मा नींद में जो 'मैं मर जाऊँगा' का सपना देखता है, वही सारी हँसी का कारण है।",
        "explanation_en": "No grim army or prison waits outside; laughter breaks out the moment the Immortal notices it has been dreaming of dying.",
    },
    {
        "uid": "saami_murkha_037",
        "sloka_num": 37,
        "orig_sloka_num": 37,
        "sub_section": "Murkha",
        "book_page": 77,
        "pdf_page": 92,
        "variants_note": "gl. सहसन = हज़ारों; नूर खूही = अंधा कुआँ; ॿिआइ = द्वैत; var. अची (को)",
        "lines_dev": [
            "घर में कीअं अचे, मूरखु साध संगत रे,",
            "अविदिया नूर खूही में, पाणही नितु नचे,",
            "सहसन मों सामी चए, को विरलो रंगि रचे,",
            "जंहिंके गुरु सचे, ॿिआइ पाण हटी करे।",
        ],
        "lines_roman": [
            "ghara meṁ kīaṁ ace, mūrakhu sādha saṁgata re,",
            "avidiyā nūra khūhī meṁ, pāṇahī nitu nace,",
            "sahasana moṁ sāmī cae, ko viralo raṁgi race,",
            "jaṁhiṁke guru sace, ɓiāi pāṇa haṭī kare.",
        ],
        "hi": [
            "साधु-संगत के बिना मूर्ख भला अपने निज घर में कैसे आए?",
            "वह तो अविद्या के अंधे कुएँ में स्वयं ही रोज़ नाचता रहता है,",
            "सामी कहते हैं, हज़ारों में कोई विरला ही सच्चे रंग में रँगता है,",
            "जिसके सच्चे गुरु स्वयं ही उसके भीतर से द्वैत को दूर हटा देते हैं।",
        ],
        "en": [
            "Without saintly fellowship, how can the fool come home?",
            "Every day he dances happily down ignorance's dark well;",
            "One among thousands, says Saami, takes the true dye—",
            "Whose genuine Guru sweeps duality cleanly away.",
        ],
        "poetic_hi": (
            "साधु-संग बिन मूर्ख कैसे निज घर आए?\n"
            "अविद्या के कुएँ में रोज़ आप ही नाच खाए;\n"
            "हज़ारों में कोई विरला सामी सच्चे रंग में रँगे—\n"
            "सच्चे गुरु जिसका द्वैत सहज हटा जाएँ!"
        ),
        "poetic_en": (
            "Without the company of saints, how can the fool come home?\n"
            "He dances happily inside dark nescience's hollow dome.\n"
            "One soul in thousands takes the true enduring crimson dye—\n"
            "His genuine Guru driving twoness cleanly from the eye."
        ),
        "explanation_hi": "सत्संग के बिना बाहर निकलने का द्वार भी नहीं सूझता—हज़ारों में कोई एक ही सच्चे गुरु से मिलकर द्वैत मिटाता है।",
        "explanation_en": "Without holy company, even the dark well looks like a dance floor; genuine Guru-grace alone removes duality.",
    },
    {
        "uid": "saami_murkha_038",
        "sloka_num": 38,
        "orig_sloka_num": 38,
        "sub_section": "Murkha",
        "book_page": 77,
        "pdf_page": 92,
        "variants_note": "var. रे (गर, गिया), ममत (गिया), तॾहीं (को), जॾहीं (को); echoes Murkha #10",
        "lines_dev": [
            "रातियूं ॾींहं पचे, तो मूरखु जीअ मरम रे,",
            "मिली चाह चमार सां, पांहिंजो पाणु पते,",
            "बिना साध संगत जे, ममता कीन मटे,",
            "सामी तॾी छुटे, जॾी जाॻी जुड़ी पाण में।",
        ],
        "lines_roman": [
            "rātiyūṁ ɗīṁhaṁ pace, to mūrakhu jīa marama re,",
            "milī cāha camāra sāṁ, pāṁhiṁjo pāṇu pate,",
            "binā sādha saṁgata je, mamatā kīna maṭe,",
            "sāmī taɗī chuṭe, jaɗī jāɠī juṛī pāṇa meṁ.",
        ],
        "hi": [
            "विवेक-मर्म के बिना मूर्ख दिन-रात झुलसता-पचता रहता है,",
            "मैली वासना के साथ मिलकर वह अपने आप को ही गँवा देता है,",
            "साधु-संगत के बिना मन की ममता कभी नहीं मिटती,",
            "सामी कहते हैं, वह तभी छूटता है जब जागकर स्वयं अपने आप में जुड़ जाए।",
        ],
        "en": [
            "Without discernment the fool burns away night and day,",
            "Joining stained cravings, he wastes his very own self;",
            "Without saintly fellowship, possessiveness never fades—",
            "He walks free, says Saami, only when waking inside himself.",
        ],
        "poetic_hi": (
            "बिन मर्म रात-दिन मूर्ख झुलसता रहता,\n"
            "मैली चाह संग मिल अपना आपा खोता;\n"
            "साधु-संग बिन ममता कभी नहीं मिटती—\n"
            "सामी! तभी छूटा जब जाग खुद में जुड़ गया!"
        ),
        "poetic_en": (
            "Senseless, the fool smolders away through every night and day,\n"
            "Losing himself in dusty wants that eat his peace away.\n"
            "Without saintly company, clinging never stops—\n"
            "He breaks free the breath he wakes and inside himself drops."
        ),
        "explanation_hi": "'ममता' की पकड़ तर्क से नहीं बल्कि साधु-संगत और आत्म-जागृति से ही ढीली पड़ती है।",
        "explanation_en": "Only saintly fellowship and waking inward melt possessiveness away.",
    },
    {
        "uid": "saami_murkha_039",
        "sloka_num": 39,
        "orig_sloka_num": 39,
        "sub_section": "Murkha",
        "book_page": 77,
        "pdf_page": 92,
        "variants_note": "gl. वली = ओर/तरफ़; पल = आँचल/पल्ला; var. हली समुझ (को)",
        "lines_dev": [
            "पांहिंजो पाणु मले, तो मूरखु मती मुंहं खे,",
            "छॾी साध संगत खे, कुसंग साणु वले,",
            "ॾई लाल अणमुलहा, बंधे कचु पले,",
            "कॾी कोन हले, तो समुझ वराई सखणो।",
        ],
        "lines_roman": [
            "pāṁhiṁjo pāṇu male, to mūrakhu matī muṁhaṁ khe,",
            "chaɗī sādha saṁgata khe, kusaṁga sāṇu vale,",
            "ɗaī lāla aṇamulahā, baṁdhe kacu pale,",
            "kaɗī kona hale, to samujha varāī sakhaṇo.",
        ],
        "hi": [
            "मूर्ख अपने ही मुँह पर धूल-कालिख मलता रहता है,",
            "साधु-संगत छोड़कर वह कुसंगति की ओर मुड़ जाता है,",
            "अनमोल लाल देकर बदले में काँच अपने पल्ले बाँध लेता है—",
            "और समझदारी से खाली रहकर वह एक कदम भी सच्चे पथ पर नहीं चलता।",
        ],
        "en": [
            "The fool rubs dust right across his own face,",
            "Abandoning saints to turn gladly toward bad company;",
            "Handing away priceless rubies, he ties glass in his hem—",
            "And turns away empty-handed, missing every grain of wit.",
        ],
        "poetic_hi": (
            "अपने ही मुँह मूर्ख धूल मलता रहता,\n"
            "साधु-संग छोड़ कुसंग की राह चलता;\n"
            "अनमोल लाल दे पल्ले में काँच बाँध लेता—\n"
            "बिन समझ सामी खाली हाथ भटकता!"
        ),
        "poetic_en": (
            "Rubbing dust on his own face, the fool steps off the road,\n"
            "Trading the saints for company that doubles every load.\n"
            "Giving rubies just to knot cheap glass inside his hem—\n"
            "Returning hollow-handed from the garden without gem."
        ),
        "explanation_hi": "सत्संग छोड़कर कुसंग की ओर जाना वैसा ही है जैसे हाथ का लाल देकर पल्ले में काँच बाँध लेना।",
        "explanation_en": "Trading holy fellowship for shallow company swaps rubies for glass inside one's own pocket.",
    },
    {
        "uid": "saami_murkha_040",
        "sloka_num": 40,
        "orig_sloka_num": 40,
        "sub_section": "Murkha",
        "book_page": 78,
        "pdf_page": 93,
        "variants_note": "crisp 3-line doha warning against empty penance without Self-knowledge",
        "lines_dev": [
            "वेठो पाणु मने, मूरखु माया मन में,",
            "तप तीरथ साधन करे, भोलो कीन भजे,",
            "सामी कीन वञे, बिना समुझ सरूप जी।",
        ],
        "lines_roman": [
            "veṭho pāṇu mane, mūrakhu māyā mana meṁ,",
            "tapa tīratha sādhana kare, bholo kīna bhaje,",
            "sāmī kīna vañe, binā samujha sarūpa jī.",
        ],
        "hi": [
            "मूर्ख अपने मन में बैठा माया को ही सब कुछ मानता रहता है,",
            "वह तप, तीर्थ और साधन तो खूब करता है पर भोला प्रभु को सच्चे दिल से नहीं भजता—",
            "सामी कहते हैं, निज स्वरूप की समझ के बिना भ्रम कभी नहीं जाता।",
        ],
        "en": [
            "Seated with Maya in mind, the fool counts it all true,",
            "He keeps vows, tours shrines, and labors—yet never truly loves;",
            "Without knowing the true Form, says Saami, error never departs.",
        ],
        "poetic_hi": (
            "मन में माया को बैठा मूर्ख सच मान रहा,\n"
            "तप-तीरथ करे पर भोला सच से न भज रहा;\n"
            "बिन स्वरूप-समझ सामी भरम कभी न गया!"
        ),
        "poetic_en": (
            "With Maya seated in his mind, he calls the shadow real,\n"
            "Fasting and touring holy shrines without a heart to kneel—\n"
            "No error leaves, says Saami, till true Being sets the seal."
        ),
        "explanation_hi": "जब तक मन में माया का सम्मान बैठा है, तब तक तप-तीर्थ केवल ऊपरी व्यायाम हैं; केवल स्वरूप की समझ ही मुक्ति देती है।",
        "explanation_en": "Shrines and vows stay mere motion so long as Maya still commands the throne inside the mind.",
    },
    {
        "uid": "saami_murkha_041",
        "sloka_num": 41,
        "orig_sloka_num": 41,
        "sub_section": "Murkha",
        "book_page": 78,
        "pdf_page": 93,
        "variants_note": "gl. ओज़रो = बोझ/तमाशा; मोड़ो = लाज/प्यार; var. मुहब्बत (गर, गिया)",
        "lines_dev": [
            "विधो विचोड़ो, मूरख पाणु पिरियन कों,",
            "ॾई वेठो घर खे, अविदिया जो ओजरो,",
            "सामी रखे कीनकी, मोह ॾी मोड़ो,",
            "ॿुधे न बोड़ो, दांहां दरदवंदनि जूं।",
        ],
        "lines_roman": [
            "vidho vicoṛo, mūrakhu pāṇu piriyana koṁ,",
            "ɗaī veṭho ghara khe, avidiyā jo ojaro,",
            "sāmī rakhe kīnakī, moha ɗī moṛo,",
            "ɓudhe na boṛo, dāṁhāṁ daradavaṁdani jūṁ.",
        ],
        "hi": [
            "मूर्ख ने स्वयं ही अपने और प्रियतम के बीच वियोग (विचोड़ो) डाल लिया है,",
            "अपने घर को उसने अविद्या के उजाले-बोझ से भर दिया,",
            "सामी कहते हैं, वह मोह को मुँह देकर अपने पास कुछ भी सच्चा नहीं रखता,",
            "और बहरा बनकर विरह-पीड़ित संतों की पुकार भी नहीं सुनता।",
        ],
        "en": [
            "The fool himself drove a wedge between himself and the Beloved,",
            "Handing his own house over to ignorance's heavy clutter;",
            "Turning his face toward attachment, says Saami, he keeps nothing true—",
            "Grown deaf even to the pleading cries of longing saints.",
        ],
        "poetic_hi": (
            "मूर्ख ने खुद ही प्रिय से वियोग डाल लिया,\n"
            "घर अपना अविद्या के बोझ से भर लिया;\n"
            "मोह को मुँह देकर सामी सच्चा सब खो बैठा—\n"
            "बहरा बन दर्दवंदों की पुकार भी न सुन लिया!"
        ),
        "poetic_en": (
            "All by himself he drove the wedge between soul and Beloved,\n"
            "Filling the house with nescience's heavy clutter unremoved.\n"
            "Facing attachment, keeping naught that shines true through the night—\n"
            "Deaf even to the cries of yearning lovers calling bright."
        ),
        "explanation_hi": "प्रियतम ने हमें नहीं छोड़ा—वियोग ('विचोड़ो') हमने खुद डाला है, और बहरा बनकर संतों की पुकार भी अनसुनी करते रहते हैं।",
        "explanation_en": "God never created distance; we built the wall ourselves and stopped listening to the yearning saints.",
    },
    {
        "uid": "saami_murkha_042",
        "sloka_num": 42,
        "orig_sloka_num": 42,
        "sub_section": "Murkha",
        "book_page": 78,
        "pdf_page": 93,
        "variants_note": "gl. बंड = सीमा; रहत = रीति; var. पन (को)",
        "lines_dev": [
            "पांहिंजो पाणु पते, तो मूरखु अविदिया फास में,",
            "कठी बंड मन जी, नाहक़ु ॾुख सहे,",
            "मिरग तिरसना जे जल मों, अजु भुख कीन लहे,",
            "गुर गम रहत रहे, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "pāṁhiṁjo pāṇu pate, to mūrakhu avidiyā phāsa meṁ,",
            "kaṭhī baṁḍa mana jī, nāhaqu ɗukha sahe,",
            "miraga tirasanā je jala moṁ, aju bhukha kīna lahe,",
            "gura gama rahata rahe, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "मूर्ख अविद्या के फंदे में स्वयं को ही गँवाता-फँसाता रहता है,",
            "मन की संकीर्ण सीमा में बँधकर वह अकारण ही दुख सहता है,",
            "मृगतृष्णा के जल से उसकी प्यास व भूख आज भी कभी नहीं मिटती—",
            "सामी कहते हैं, यदि वह गुरु-ज्ञान की रीति से रहे तो अभी सुखी हो जाए।",
        ],
        "en": [
            "The fool throws himself straight into ignorance's snare,",
            "Shut inside the mind's narrow fence, enduring needless grief;",
            "Mirage-water never quenches his hunger or thirst even today—",
            "Walk by the Guru's wisdom, says Saami, and joy arrives at once.",
        ],
        "poetic_hi": (
            "अविद्या-फंदे में मूर्ख आप ही खोता रहे,\n"
            "मन की सीमा में बँध व्यर्थ दुख सहता रहे;\n"
            "मृगतृष्णा से भला कब भूख-प्यास मिटी है?—\n"
            "गुरु-समझ की रीति चलो सामी, अभी सुखी हो जाए!"
        ),
        "poetic_en": (
            "Snared in nescience, the fool throws away his rightful ground,\n"
            "Suffering needless ache inside the cage his mind has bound.\n"
            "Mirage-water has never quenched a single hungry day—\n"
            "Live by Guru-wisdom's rule and joy stands right this way."
        ),
        "explanation_hi": "'गुर गम रहत रहे'—गुरु की समझ को केवल सुनने नहीं, जीने की पद्धति ('रहत') बना लेने पर ही प्यास शांत होती है।",
        "explanation_en": "Turn Guru-wisdom from a lecture into a daily way of living ('rahata') and mirage-hunger fades away.",
    },
    {
        "uid": "saami_murkha_043",
        "sloka_num": 43,
        "orig_sloka_num": 43,
        "sub_section": "Murkha",
        "book_page": 79,
        "pdf_page": 94,
        "variants_note": "gl. प्रीत पाल = प्रेम निभाने वाला मालिक; echoes 'घर में राम' intimacy",
        "lines_dev": [
            "पांहिंजो पाणु हवाले, मूरख जीअ मंदवा कियो,",
            "रखी चाह अंदर में, दर दर करे सवालु,",
            "साणु रहे प्रीत पालु, तंहिंके ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "pāṁhiṁjo pāṇu havāle, mūrakhu jīa maṁdavā kiyo,",
            "rakhī cāha aṁdara meṁ, dara dara kare savālu,",
            "sāṇu rahe prīta pālu, taṁhiṁke ɗise kīnakī.",
        ],
        "hi": [
            "अपने आप को (अहंकार के) हवाले करके मूर्ख ने अपना मन मलिन-दुर्बल कर लिया,",
            "भीतर कामना रखकर वह दर-दर भीख माँगता फिरता है—",
            "जबकि प्रेम निभाने वाला मालिक ठीक साथ ही रहता है, पर उसे बिल्कुल नहीं दिखता!",
        ],
        "en": [
            "Handing himself over to ego, the fool weakened his own soul,",
            "Holding desire inside, he begs from door to door—",
            "Blind to the loving Keeper standing right beside him!",
        ],
        "poetic_hi": (
            "अहं के हवाले कर मूर्ख ने मन कमज़ोर किया,\n"
            "भीतर चाह रख दर-दर भीख माँगता फिर लिया;\n"
            "प्रीत निभाने वाला मालिक संग है—फिर भी न दिखा!"
        ),
        "poetic_en": (
            "Yielded to ego, the fool drained his spirit weak and pale,\n"
            "Nursing craving while begging door to door without avail—\n"
            "Missing the loving Keeper right beside him without fail."
        ),
        "explanation_hi": "'साणु रहे प्रीत पालु'—परमात्मा दूर बैठा निर्णायक नहीं, संग-साथ रहने वाला प्रेम-पालक है।",
        "explanation_en": "God is not a distant judge—He is the loving Keeper ('prīta pālu') walking right at our side.",
    },
    {
        "uid": "saami_murkha_044",
        "sloka_num": 44,
        "orig_sloka_num": 44,
        "sub_section": "Murkha",
        "book_page": 79,
        "pdf_page": 94,
        "variants_note": "gl. अटलु = महकम/स्थिर; भजन = भक्ति; var. मून (को)",
        "lines_dev": [
            "मूढ़ ॾिनि अतरु, पांहिंजी अखियूं पाणहीं,",
            "अटलु राजु छॾी करे, भीख करिनि दर दर,",
            "मिली साध संगत सां, तूं सामी सही करि,",
            "बिना भजन हर, मुआ जीअ मनन में।",
        ],
        "lines_roman": [
            "mūṛha ɗini ataru, pāṁhiṁjī akhiyūṁ pāṇahīṁ,",
            "aṭalu rāju chaɗī kare, bhīkha karini dara dara,",
            "milī sādha saṁgata sāṁ, tūṁ sāmī sahī kari,",
            "binā bhajana hara, muā jīa manana meṁ.",
        ],
        "hi": [
            "मूर्ख लोग अपनी ही आँखों पर आप ही पर्दा (अंतर) डाल लेते हैं,",
            "अटल आत्म-साम्राज्य छोड़कर वे द्वार-द्वार भीख माँगते फिरते हैं,",
            "सामी कहते हैं, साधु-संगत से मिलकर तू इसे ठीक से समझ ले—",
            "हरि-भजन के बिना जीव अपने ही मन-ख़यालों में मर-खप जाते हैं।",
        ],
        "en": [
            "Dullards hang the curtain across their own eyes by themselves,",
            "Leaving an unshaken kingdom to beg from door to door;",
            "Learn this straight in saintly fellowship, says Saami—",
            "Without devotion to Hari, souls die inside their own thoughts.",
        ],
        "poetic_hi": (
            "मूढ़ खुद ही अपनी आँखों पर पर्दा डालते,\n"
            "अटल राज छोड़कर द्वार-द्वार भीख माँगते;\n"
            "साधु-संग मिलकर सामी इस सत्य को समझ ले—\n"
            "हरि-भजन बिन जीव मन ही मन मर जाते!"
        ),
        "poetic_en": (
            "Fools drape the curtain straight across their own clear sight,\n"
            "Trading an unshaken kingdom to beg in morning light.\n"
            "See this plainly with the saints, says Saami, before you part:\n"
            "Without devotion to the Lord, souls die inside the heart."
        ),
        "explanation_hi": "मनुष्य कोई भिखारी नहीं बल्कि अटल राज्य का अधिकारी है—हरि-भजन के बिना वह केवल मन के अंधेरे में स्वयं को छोटा समझकर समाप्त हो जाता है।",
        "explanation_en": "Trading an unshaken throne for street-corner begging—that is what happens whenever Hari's remembrance goes quiet.",
    },
    {
        "uid": "saami_murkha_045",
        "sloka_num": 45,
        "orig_sloka_num": 45,
        "sub_section": "Murkha",
        "book_page": 79,
        "pdf_page": 94,
        "variants_note": "famous Sufi-Vedantic gem: 'हर्फ़ु हक़ीक़त हिकड़ो' (Truth is a single letter!)",
        "lines_dev": [
            "पना कोह पढ़हीं, अथेई हर्फ़ु हक़ीक़त हिकड़ो?",
            "पाई मुंहं मेहराण में, अंदरु चो न अड़हीं?",
            "कलपित कढी जीअ मों, सामी सीर चढ़हीं,",
            "नाहक़ु कोह घड़हीं, अण हूंदा घाट अंदर में?",
        ],
        "lines_roman": [
            "panā kohu paṛahīṁ, atheī harphu haqīqata hikaṛo?",
            "pāī muṁhaṁ meharāṇa meṁ, aṁdaru co na aṛahīṁ?",
            "kalapita kaḍhī jīa moṁ, sāmī sīra caṛahīṁ,",
            "nāhaqu kohu ghaṛahīṁ, aṇa hūṁdā ghāṭa aṁdara meṁ?",
        ],
        "hi": [
            "जब सत्य का अक्षर एक ही है, तो तू इतने पन्ने क्यों पढ़ता है?",
            "अंतर्मन के महासागर (मेहराण) में मुँह डालकर भीतर क्यों नहीं गोता लगाता?",
            "मन से कल्पना निकालकर, सामी कहते हैं, सच्ची धारा पर चढ़ जा—",
            "भला अकारण ही भीतर अस्तित्वहीन नक़्शे-महल क्यों गढ़ता रहता है?",
        ],
        "en": [
            "Why read endless pages when Truth is a single letter?",
            "Why not dip your face inside the inner ocean and plunge in?",
            "Casting fancy from the soul, climb the true stream, says Saami—",
            "Why needlessly carve unreal blueprints inside your mind?",
        ],
        "poetic_hi": (
            "इतने पन्ने क्यों पढ़े? सच का तो एक ही अक्षर है!\n"
            "भीतर के मेहराण में गोता क्यों न लगाया है?\n"
            "कल्पना निकाल सामी सच्ची धार पर चढ़ जा—\n"
            "बेकार में भीतर अनहोने किले क्यों गढ़ता है?"
        ),
        "poetic_en": (
            "Why turn a thousand pages? Truth fits one letter small!\n"
            "Why not dip inside the inner sea and dive beneath the wall?\n"
            "Sweep fancy from the breast, says Saami, ride the living stream—\n"
            "Why build unreal blueprints inside an idle dream?"
        ),
        "explanation_hi": "कबीर के 'ढाई आखर प्रेम का' की ही भाँति सामी पूछते हैं—जब सत्य का अक्षर एक ही है, तो अनंत पन्नों और मानसिक नक़्शों में क्यों उलझना?",
        "explanation_en": "Echoing Kabir's single word of Love, Saami distills every shelf of scripture into one living dive inside the heart's own ocean.",
    },
]
