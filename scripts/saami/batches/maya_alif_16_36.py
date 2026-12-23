#!/usr/bin/env python3
"""Batch 5.1a: Maya (Alif) #16-36 (san_0570.pdf pp.21-27, book pp.6-12).

Completes all 36 slokas of Maya (Alif). Visually proofed from high-resolution
san_0570.pdf scans. All Hindi/English translations, poetic stanzas, and
bilingual explanations are freshly authored.
"""
from __future__ import annotations

CHAPTER_ID = "maya"
CHAPTER_UID = "saami_ang_01_maya"

CHAPTER_META_OVERRIDE = {
    "title": "माया प्रकरण 1: अण हूंदी बाज़ी, तुंहिंजी करे सिधि थी",
    "theme": "माया, भ्रम और अद्वैत बोध (भाग 1, अलिफ़ श्लोक 1–36)",
    "theme_en": "Maya, Illusion and Non-Dual Awakening (Part 1, Alif Slokas 1–36)",
    "source_ref": "san_0570 Part 1, book pp. 1–12 (PDF pp. 16–27), Maya (Alif) #1–36",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (माया अलिफ़, श्लोक 1–36)\n"
        "1. **अण हूंदी बाज़ी और अद्वैत दृष्टांत (1–15)**: ग्रंथ का आरंभ अविद्यमान जगत की कल्पना-जनित सत्ता से होता है। रस्सी-सर्प, सीप-चाँदी, मृगतृष्णा, स्वप्न-पुत्र और करघे के ताने-बाने के रूपकों से सामी स्पष्ट करते हैं कि जीव अज्ञानवश स्वयं पर ही पर्दा डालता है।\n"
        "2. **माया का सर्वव्यापी जाल (16–25)**: युवा, वृद्ध और बालक—कोई भी माया के भ्रम-जाल से मुक्त नहीं। सामी इसे 'डाइन', 'अंधी खाई', 'बिना ढंग की छलना' और 'मृगतृष्णा का प्रवाह' कहते हैं, जो पाँचों विकारों से जीव को बांधती है; परंतु अचाह संत और सतगुरु के शरणार्थी अचल रहते हैं।\n"
        "3. **विरले गुरमुख और अवाच पद (26–36)**: करोड़ों में कोई एक ही वैरागी या प्रेमी साधु-संगत के द्वारा अवाच (अकथनीय) पद को पाता है, कल्पना के जंग-लगे चाकू को त्याग देता है, और अद्वैत की अखंड ज्योति में सूर्य की तरह साक्षी होकर टिकता है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_maya_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Maya (Alif)",
        "book_page": 6,
        "pdf_page": 21,
        "variants_note": "var. वर्ध (को); चतो (को, गिया), चती (गर) for छुटे",
        "lines_dev": [
            "सभोई संसारु, माया कियो वसि पांहिंजी,",
            "खाली छॾियाईं कोन को, जुवानु बिरुधा ऐं ॿारु,",
            "विझी ॼारु भरम जो, कियाईं खलक़ ख़ुआरु,",
            "को सामी पुरिखु सचारु, जाॻी छुटे जिन कोन।",
        ],
        "lines_roman": [
            "sabhoī saṁsāru, māyā kiyo vasi pāṁhiṁjī,",
            "khālī chaɗiyāīṁ kona ko, juvānu birudhā aiṁ ɓāru,",
            "vijhī ɉāru bharama jo, kiyāīṁ khalaqa khuāru,",
            "ko sāmī purikhu sacāru, jāɠī chuṭe jina kona.",
        ],
        "hi": [
            "संपूर्ण संसार को माया ने अपने वश में कर लिया है,",
            "युवा, वृद्ध और बालक—किसी को भी उसने खाली (मुक्त) नहीं छोड़ा,",
            "भ्रम का जाल फैलाकर उसने सारी सृष्टि को भटकाकर दुखी किया,",
            "ओ सामी! कोई विरला सत्यनिष्ठ पुरुष ही जागकर इन (फंदों) से छूट पाता है।",
        ],
        "en": [
            "Maya has brought the entire world under her sway,",
            "She has spared no one—neither youth, nor aged, nor child,",
            "Casting the net of illusion, she has driven creation to ruin,",
            "Only some rare truthful sage, O Saami, wakes and slips free of these snares.",
        ],
        "poetic_hi": (
            "सारा का सारा जग माया ने अपने ही वश में कर डाला,\n"
            "बच्चा, बूढ़ा या हो नौजवान—बचा न कोई एक भी मतवाला;\n"
            "भ्रम का गहरा जाल बिछाकर दुनिया को इसने यूँ बेकल किया,\n"
            "कोई सच्चा साधक ही जाग उठा, सामी! तब टूटा इसका ताला।"
        ),
        "poetic_en": (
            "All of the wide world Maya holds fast beneath her hand;\n"
            "Neither youth nor elder nor child goes free across the land.\n"
            "Casting the net of error, she leaves creation worn and frayed—\n"
            "Till some rare truthful soul awakes and breaks the snare she laid."
        ),
        "explanation_hi": "सामी दिखाते हैं कि माया आयु या अवस्था का भेद नहीं करती—बचपन से वृद्धावस्था तक हर मन भ्रम-जाल में उलझता है। मुक्ति केवल जागृति और सत्यनिष्ठ विवेक से मिलती है।",
        "explanation_en": "Maya spares no stage of life, trapping child, youth, and elder alike inside illusion's net. Only awakening and unwavering devotion to truth undo her hold.",
    },
    {
        "uid": "saami_maya_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Maya (Alif)",
        "book_page": 6,
        "pdf_page": 21,
        "variants_note": "var. वरध (को); चतो (को, गिया), चती (गर); वॾा ॿली (गर, गिया); ॾंडवत ॾूरों करे (गर, गिया)",
        "lines_dev": [
            "सभु संसारु छली, माया कियो वसि पांहिंजी,",
            "सामी सुपीरिन जी, विठी राह मली,",
            "ॿली ॿलु हारी रहिया, कंहिंजी कान चली,",
            "जंहिंके सचु पली, तंहिंके ॾूरों ॾंडवत करे।",
        ],
        "lines_roman": [
            "sabhu saṁsāru chalī, māyā kiyo vasi pāṁhiṁjī,",
            "sāmī supīrina jī, viṭhī rāha malī,",
            "ɓalī ɓalu hārī rahiyā, kaṁhiṁjī kāna calī,",
            "jaṁhiṁke sacu palī, taṁhiṁke ɗūroṁ ɗaṁḍavata kare.",
        ],
        "hi": [
            "समस्त संसार को मोहित व छलकर माया ने अपने वश में कर लिया,",
            "ओ सामी! उसने परम प्रियतम (प्रभु) का मार्ग तक घेरकर रोक लिया,",
            "बड़े-बड़े बलशाली अपना बल हार बैठे, किसी की एक न चली,",
            "परंतु जिसके पास सत्य की पूँजी (पल्ले) है, उसे वह दूर से ही दंडवत करती है।",
        ],
        "en": [
            "Deceiving the whole world, Maya brought it under her control,",
            "O Saami, she even occupied and blocked the Beloved's path,",
            "The mightiest champions lost their strength—none prevailed against her,",
            "Yet to the one who holds Truth in hand, she bows prostrate from afar.",
        ],
        "poetic_hi": (
            "जग भर को छल-मोह में बाँधे, माया ने अपना राज चलाया,\n"
            "सामी! प्रियतम तक जाने वाला सीधा रास्ता भी उसने छेंक दिखाया;\n"
            "बड़े-बड़े सूरमा बल हार बैठे, किसी की चाल न आगे चली—\n"
            "पर जिसने सत्य पल्ले बाँधा, उसे वह दूर से ही शीश झुकाया।"
        ),
        "poetic_en": (
            "Beguiling all the world, Maya has claimed it for her own;\n"
            "She stands across the Beloved's road where seekers walk alone.\n"
            "Great champions spend their vaunted might, yet none can win the fight—\n"
            "Still, from afar she bows her head to one who walks in Truth's clear light."
        ),
        "explanation_hi": "बल और हठ से माया को नहीं जीता जा सकता; वह प्रभु-मार्ग की सबसे बड़ी अड़चन है। पर सत्य-निष्ठ साधक के आगे वही प्रबल माया स्वयं नतमस्तक हो जाती है।",
        "explanation_en": "Brute willpower fails before Maya, who even blocks the road toward the Beloved. Yet the moment a seeker truly possesses Truth, Maya bows down from afar.",
    },
    {
        "uid": "saami_maya_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Maya (Alif)",
        "book_page": 6,
        "pdf_page": 21,
        "variants_note": "gl. संधो = हद/सीमा; अच = निर्मलता, अथाह इकाई/वदहत",
        "lines_dev": [
            "सारो जॻु अंधो, थियो माया जी मोह में,",
            "विझी वेठा पाण खे, बिना सुमझ संधो,",
            "को आशिक़ु चढ़ियो अच ते, जाणी दौड़ दंधो,",
            "वारी कपितु कंधो, सामी मिलियो सरूप सां।",
        ],
        "lines_roman": [
            "sāro jaɠu aṁdho, thiyo māyā jī moha meṁ,",
            "vijhī veṭhā pāṇa khe, binā sumajha saṁdho,",
            "ko āśiqu caṛhiyo aca te, jāṇī dauṛa daṁdho,",
            "vārī kapitu kaṁdho, sāmī miliyo sarūpa sāṁ.",
        ],
        "hi": [
            "सारा जगत माया के मोह में अंधा हो गया है,",
            "बिना समझ के ही जीव अपने ऊपर संकीर्ण सीमा (परदा) डालकर बैठ गया,",
            "कोई विरला प्रेमी (आशिक़) सांसारिक दौड़-धंधा जानकर उस अचल निर्मल एकता पर चढ़ गया,",
            "कपट का बोझ उतारकर, सामी कहते हैं, वह अपने निज स्वरूप से मिल गया।",
        ],
        "en": [
            "The entire world has gone blind in attachment to Maya,",
            "Unwittingly souls have fenced themselves inside a narrow limit,",
            "Some rare lover, seeing the worldly race as mere toil, climbed to pure Oneness,",
            "Casting off the burden of deceit, says Saami, he met his own true Form.",
        ],
        "poetic_hi": (
            "माया के मोह में सारा जग आँख मूँदकर अंधा बैठा,\n"
            "बिन समझे ही अपने चारों ओर हद की दीवार उठा बैठा;\n"
            "कोई आशिक़ सांसारिक दौड़ को व्यर्थ समझ अखंड पर जा चढ़ा,\n"
            "छल-कपट का बोझ उतार सामी अपने ही रूप से मिल बैठा।"
        ),
        "poetic_en": (
            "Blinded by attachment's mist, the world goes stumbling by,\n"
            "Shutting itself inside tight walls without once asking why.\n"
            "One lover sees the frantic chase as empty toil and strain—\n"
            "Throws off deceit and climbs to Oneness, finding Self again."
        ),
        "explanation_hi": "'अच' का अर्थ निर्मल, अखंड एकता (अद्वैत स्थिति) है। अधिकांश लोग अज्ञान से अपनी ही सीमाएँ रचकर अंधे हो जाते हैं; सच्चा प्रेमी दौड़-धूप छोड़कर कपट उतार देता है और स्वरूप में लीन हो जाता है।",
        "explanation_en": "'Aca' denotes stainless, undivided Oneness. Blinded souls build imaginary walls around themselves, while the rare lover dismisses worldly bustle, drops deceit, and merges into the true Self.",
    },
    {
        "uid": "saami_maya_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Maya (Alif)",
        "book_page": 7,
        "pdf_page": 22,
        "variants_note": "var. जेका (गिया), कान (गिया), करे (को); gl. सम = एक जैसा/समदर्शी",
        "lines_dev": [
            "सारो जॻु झुरे, तो माया कारणु मन में,",
            "जंहिंके ॾाइणि ॾींहं में, फकल सां फिरे,",
            "को नेही नाराइण कों, दरसन दानु घुरे,",
            "परची प्रेम पुरी, सामी वेठो सम थी।",
        ],
        "lines_roman": [
            "sāro jaɠu jhure, to māyā kāraṇu mana meṁ,",
            "jaṁhiṁke ɗāiṇi ɗīṁhaṁ meṁ, phakala sāṁ phire,",
            "ko nehī nārāiṇa koṁ, darasana dānu ghure,",
            "paracī prema purī, sāmī veṭho sama thī.",
        ],
        "hi": [
            "सारा जगत अपने मन में माया के कारण घुल-घुलकर दुखी हो रहा है,",
            "जिसकी यह डाइन दिन-दहाड़े छल-फ़रेब के साथ घेरे घूमती है,",
            "कोई विरला प्रेमी नारायण से केवल दर्शन के दान की याचना करता है,",
            "प्रेम में परिचित व लीन होकर, सामी कहते हैं, वह समदर्शी होकर स्थिर बैठ गया।",
        ],
        "en": [
            "The whole world pines in sorrow inside the mind on account of Maya,",
            "Whom that witch stalks in broad daylight with tricks and deceit,",
            "Some rare devoted lover begs Narayana for the gift of His vision alone,",
            "Attuned to love, says Saami, he abides seated in unbroken equipoise.",
        ],
        "poetic_hi": (
            "माया के पीछे सारा संसार मन ही मन में घुलता है,\n"
            "यह डाइन दिन के उजाले में छल-जाल बिछाती फिरती है;\n"
            "कोई सच्चा प्रेमी नारायण से बस दर्शन का वर माँगे—\n"
            "प्रेम की राह पर चलकर सामी समभाव में अटल टिकता है।"
        ),
        "poetic_en": (
            "Through Maya's pull the grieving world wastes quietly inside,\n"
            "As she—a witch in open day—stalks past with snares to hide.\n"
            "One faithful lover asks of God no boon except His sight,\n"
            "And steeped in love, says Saami, sits in poised and even light."
        ),
        "explanation_hi": "संसार के अधिकतर दुख बाह्य नहीं बल्कि मन में बैठी माया की कामना से उपजते हैं। प्रेमी साधक न धन माँगता है न यश—केवल प्रभु-दर्शन से उसे स्थायी समत्व मिल जाता है।",
        "explanation_en": "Most grief is bred inside the mind by Maya's day-long deceptions. Asking Narayana for nothing other than His vision brings the lover steadfast equanimity.",
    },
    {
        "uid": "saami_maya_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Maya (Alif)",
        "book_page": 7,
        "pdf_page": 22,
        "variants_note": "gl. दंगह = नमूना/ढंग; ॾथी = चोर जैसी चालबाज़; कथी = कथ्या/काट डाली",
        "lines_dev": [
            "सारी वसि लथी, माया मोह ममत सां,",
            "कंहिंके छॾे कीनकी, बिना दंगह ॾथी,",
            "को नेही वेस निकिरी, कीरी कलप कथी,",
            "सामी पियो छुटे, जनम मरण जे ॾुख कों।",
        ],
        "lines_roman": [
            "sārī vasi lathī, māyā moha mamata sāṁ,",
            "kaṁhiṁke chaɗe kīnakī, binā daṁgaha ɗathī,",
            "ko nehī vesa nikirī, kīrī kalapa kathī,",
            "sāmī piyo chuṭe, janama maraṇa je ɗukha koṁ.",
        ],
        "hi": [
            "समूची सृष्टि माया की मोह-ममता के वश में आ गई,",
            "चोर की तरह बिना किसी बंधे ढंग के वह किसी को भी नहीं छोड़ती,",
            "कोई प्रेमी इस वेष (भ्रम) से बाहर निकलकर कल्पित विचारों को काट देता है,",
            "ओ सामी! वही जन्म-मरण के दुख से मुक्त हो जाता है।",
        ],
        "en": [
            "All has fallen under the spell of Maya's infatuation and mineness,",
            "Cunning as a thief without fixed form, she leaves no one untouched,",
            "Some rare lover steps outside her guise and cuts through fancied schemes,",
            "And, says Saami, breaks free from the anguish of birth and death.",
        ],
        "poetic_hi": (
            "मोह और ममता के जाल में दुनिया सारी बंधी पड़ी,\n"
            "चोर सी बेढंगी माया किसी को न छोड़े एक घड़ी;\n"
            "कोई प्रेमी इस वेश से निकलकर झूठे विकल्प काट डाले,\n"
            "सामी! जन्म-मरण की पीड़ा से वही मुक्त हो जाए खड़ी।"
        ),
        "poetic_en": (
            "All fall beneath the heavy spell of fondness and 'my own';\n"
            "Like a shape-shifting thief, Maya lets no living soul alone.\n"
            "One lover walks outside her mask and cuts her fancies thin—\n"
            "Then frees himself from birth and death, and all the grief therein."
        ),
        "explanation_hi": "माया किसी एक निश्चित रूप में नहीं आती—वह हर व्यक्ति की कमज़ोरी के अनुसार नया वेश धरती है। कल्पित विचारों ('कलप') का त्याग ही आवागमन के दुख को काटता है।",
        "explanation_en": "Maya wears no single disguise; like a cunning thief she matches every heart's weakness. Stepping clear of imagined constructs ends the sorrow of rebirth.",
    },
    {
        "uid": "saami_maya_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Maya (Alif)",
        "book_page": 7,
        "pdf_page": 22,
        "variants_note": "gl. पंज = काम, क्रोध, लोभ, मोह, अहंकार",
        "lines_dev": [
            "कुठी खलक़ अंधी, माया मोह ममत सां,",
            "मिरग तिरसना जे जल में, वञी सभ वहंदी,",
            "विरले कंहिं गुरमुख लधी, करिपा साधु संदी,",
            "ॿानिआं जंहिं ॿधी, पंजई किया वसि पांहिंजी।",
        ],
        "lines_roman": [
            "kuṭhī khalaqa aṁdhī, māyā moha mamata sāṁ,",
            "miraga tirasanā je jala meṁ, vañī sabha vahaṁdī,",
            "virale kaṁhiṁ guramukha ladhī, karipā sādhu saṁdī,",
            "ɓāniāṁ jaṁhiṁ ɓadhī, paṁjaī kiyā vasi pāṁhiṁjī.",
        ],
        "hi": [
            "माया की मोह-ममता से अंधी सृष्टि मारी जा रही है,",
            "मृगतृष्णा के झूठे जल में सब बही जा रही है,",
            "किसी विरले गुरमुख ने साधु की कृपा पा ली,",
            "जिसने काम-क्रोधादि पाँचों विकारों को बंदी बनाकर अपने वश में कर लिया।",
        ],
        "en": [
            "Struck down and blinded by Maya's clinging attachment, humanity suffers,",
            "All drift away swept inside the mirage-water of craving,",
            "Only some rare Gurmukh receives the grace of a true saint,",
            "And binding them like captives, brings all five inner foes under control.",
        ],
        "poetic_hi": (
            "मोह-ममता में अंधी दुनिया रोज़ छली और मारी जाती है,\n"
            "मृगतृष्णा की झूठी धार में सबकी नाव बहाई जाती है;\n"
            "किसी विरले गुरमुख को संत की कृपा ऐसी मिल गई—\n"
            "पाँचों विकार बंदी बनाकर अपने वश में रख लेता है।"
        ),
        "poetic_en": (
            "Blinded by clinging fondness, the crowd is struck and slain,\n"
            "Swept off inside the shimmer of a desert's phantom rain.\n"
            "One rare disciple wins the grace a saintly soul imparts,\n"
            "And chains all five old enemies inside the captive heart."
        ),
        "explanation_hi": "संत-कृपा से मिला गुरमुख पाँचों आंतरिक शत्रुओं—काम, क्रोध, लोभ, मोह और अहंकार—को हराकर अपना दास बना लेता है, जिससे तृष्णा की बाढ़ उसे बहा नहीं पाती।",
        "explanation_en": "Through a saint's grace, the rare Gurmukh ceases drifting in mirage-desires and binds the five classic adversaries—lust, anger, greed, delusion, and pride—under disciplined mastery.",
    },
    {
        "uid": "saami_maya_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Maya (Alif)",
        "book_page": 8,
        "pdf_page": 23,
        "variants_note": "gl. क़रारु = आराम/शांति",
        "lines_dev": [
            "सारी खलक़ ख़ुआरु, रहे माया मोह में,",
            "उथंदी वहंदी निंड में, करे कीन क़रारु,",
            "विरलो को गुरमुखु बचियो, सामी चए सचारु,",
            "ॾिठो जंहिं दीदारु, पांहिंजी अखियन पांहिंजो।",
        ],
        "lines_roman": [
            "sārī khalaqa khuāru, rahe māyā moha meṁ,",
            "uthaṁdī vahaṁdī niṁḍa meṁ, kare kīna qarāru,",
            "viralo ko guramukhu baciyo, sāmī cae sacāru,",
            "ɗiṭho jaṁhiṁ dīdāru, pāṁhiṁjī akhiyana pāṁhiṁjo.",
        ],
        "hi": [
            "सारी सृष्टि माया के मोह में पड़कर दुखी व व्यथित रहती है,",
            "उठते-बैठते अज्ञान की नींद में उसे ज़रा भी चैन नहीं मिलता,",
            "सामी कहते हैं, कोई विरला सच्चा गुरमुख ही बच निकला,",
            "जिसने अपनी ही आँखों से अपना निज दर्शन (आत्म-साक्षात्कार) कर लिया।",
        ],
        "en": [
            "All creation remains distressed inside attachment to Maya,",
            "Rising and sitting in the sleep of ignorance, it finds no peace at all,",
            "Only some rare truthful Gurmukh escaped, says Saami,",
            "The one who beheld with his own eyes the vision of his own Self.",
        ],
        "poetic_hi": (
            "माया के मोह में पड़कर सारा जग बेचैन फिरे,\n"
            "उठते-बैठते बेसुधी नींद में पल भर सुख न मिले;\n"
            "कोई विरला सच्चा गुरमुख सामी इस बंधन से बचा—\n"
            "जिसने अपनी ही आँखों से अपना दीदार किया रे।"
        ),
        "poetic_en": (
            "Torn by attachment's fever, creation knows no ease;\n"
            "Rising or resting in its sleep, the restless heart can't cease.\n"
            "Some rare and truthful Gurmukh alone escaped the night—\n"
            "The one who saw his very Self before his own clear sight."
        ),
        "explanation_hi": "सच्ची शांति बाहर की चीज़ों में नहीं है; अज्ञान की नींद में दौड़ने वाला मन कभी चैन नहीं पाता। आत्म-दर्शन ('दीदारु पांहिंजो') ही परम विश्रांति का द्वार है।",
        "explanation_en": "Restlessness accompanies the sleep of ignorance everywhere we sit or stand. Real peace arrives only in the rare Gurmukh's direct, firsthand vision of the Self.",
    },
    {
        "uid": "saami_maya_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Maya (Alif)",
        "book_page": 8,
        "pdf_page": 23,
        "variants_note": "gl. टोई = गड्ढा/खाई; कसिन = गँवाना/विञाई; var. न (गिया, गर), पीर (गर)",
        "lines_dev": [
            "माया सभु मोही, जीअ किया वसि पांहिंजी,",
            "विधाइं वल छल सां, अंधा ॿधी टोई,",
            "पनी ॾिए पाण खे, कसिन होई होई,",
            "आतमु धनु खोई, मूरखु बिना मति री।",
        ],
        "lines_roman": [
            "māyā sabhu mohī, jīa kiyā vasi pāṁhiṁjī,",
            "vidhāiṁ vala chala sāṁ, aṁdhā ɓadhī ṭoī,",
            "panī ɗie pāṇa khe, kasina hoī hoī,",
            "ātamu dhanu khoī, mūrakhu binā mati rī.",
        ],
        "hi": [
            "माया ने सभी जीवों को मोहकर अपने वश में कर लिया,",
            "छल-कपट और पेचों से उसने उन्हें अंधी गहरी खाई में बाँधकर डाल दिया,",
            "जीव स्वयं को दोष देते हुए 'हाय-हाय' कहकर अपना समय व पूँजी गँवाते हैं,",
            "बिना बुद्धि का मूर्ख अपने आत्म-धन को खो बैठता है।",
        ],
        "en": [
            "Maya has charmed all beings and placed them under her rule,",
            "With twists and guile she bound them down inside a blind pit,",
            "Blaming themselves they cry 'alas, alas' and waste all away,",
            "Losing the wealth of the Self, like a fool bereft of wisdom.",
        ],
        "poetic_hi": (
            "सारे जीव मोहकर माया ने अपने ही बंधन में बाँधे,\n"
            "छल-पेचों के बल से उन्हें अंधी गहरी खाई में साधे;\n"
            "खुद को ही कोसते हाय-हाय कर सब कुछ लुटा देते,\n"
            "बिन मति का मूर्ख आत्म-धन खो बैठा रे भागे।"
        ),
        "poetic_en": (
            "Bewitching all, Maya reduces every soul to thrall,\n"
            "And ties them with deceitful knots inside a sightless pit to fall.\n"
            "Reproaching self with 'woe is me,' they squander every hour,\n"
            "And foolish, bereft of wit, lose the Self's immortal dower."
        ),
        "explanation_hi": "व्यर्थ का पश्चाताप ('होई-होई') और आत्म-दोष अज्ञान की खाई से नहीं निकालता। असली हानि धन-दौलत की नहीं बल्कि अपने भीतर के आत्म-धन के विस्मरण की है।",
        "explanation_en": "Helpless self-blame never lifts a soul out of delusion's dark pit. The real loss is not worldly misfortune, but squandering the priceless wealth of the Self.",
    },
    {
        "uid": "saami_maya_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Maya (Alif)",
        "book_page": 8,
        "pdf_page": 23,
        "variants_note": "gl. अचाह = चाहना-रहित; जोही = गिराना/हानि पहुँचाना; var. पर (गर)",
        "lines_dev": [
            "माया सभु मोही, जीअ किया वसि पांहिंजी,",
            "सामी संत अचाह खे, सघे कोन जोही,",
            "विधा जंहिं खोही, पंजेई पर पखीअ जा।",
        ],
        "lines_roman": [
            "māyā sabhu mohī, jīa kiyā vasi pāṁhiṁjī,",
            "sāmī saṁta acāha khe, saghe kona johī,",
            "vidhā jaṁhiṁ khohī, paṁjeī para pakhīa jā.",
        ],
        "hi": [
            "माया ने सभी जीवों को मोहित कर अपने वश में कर लिया,",
            "पर ओ सामी! निष्काम (अचाह) संत को वह कदापि हानि नहीं पहुँचा सकती,",
            "क्योंकि उसने तो मन रूपी पक्षी के पाँचों पंख (पाँच विकार) पहले ही उखाड़ डाले हैं।",
        ],
        "en": [
            "Maya has enchanted all beings and brought them under her sway,",
            "Yet, O Saami, she cannot harm or topple the desireless saint,",
            "Who has already plucked away all five wings of the restless bird.",
        ],
        "poetic_hi": (
            "सब जीवों को माया ने मोह के बंधन में जकड़ लिया,\n"
            "पर निष्काम संत को सामी वह कभी न गिरा सकी—\n"
            "उसने तो मन-पक्षी के पाँचों विकार-पंख पहले ही नोच लिए।"
        ),
        "poetic_en": (
            "Maya has charmed all living folk and brought them to her heel,\n"
            "Yet the desireless saint, says Saami, she cannot bend or steal—\n"
            "All five wings of the restless bird are plucked beyond appeal."
        ),
        "explanation_hi": "मन-पक्षी वासनाओं के पाँच पंखों (पाँच विकार या पाँच इंद्रिय-भोग) के सहारे संसार की ओर उड़ता है। जिस संत के भीतर कोई चाह ('अचाह') ही नहीं रही, माया उस पर वार नहीं कर सकती।",
        "explanation_en": "Desire is Maya's only handle. The bird of the restless mind flies away on five wings of craving and vice; once a saint strips them off, Maya loses all reach.",
    },
    {
        "uid": "saami_maya_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Maya (Alif)",
        "book_page": 9,
        "pdf_page": 24,
        "variants_note": "gl. ओॻा = बेवकूफ़; तरक चलाइनि = बहस करना",
        "lines_dev": [
            "माया किया मोॻा, सामी जीअ जहान जा,",
            "हणनि वात विचार री, उनिन जान ओॻा,",
            "जिनिन न जोॻा, तरक चलाइनि तिन ते।",
        ],
        "lines_roman": [
            "māyā kiyā moɠā, sāmī jīa jahāna jā,",
            "haṇani vāta vicāra rī, unina jāna oɠā,",
            "jinina na joɠā, taraka calāini tina te.",
        ],
        "hi": [
            "ओ सामी! माया ने जगत के जीवों को मूढ़ और अचेत बना दिया,",
            "वे नासमझों की भाँति बिना विचार के व्यर्थ की बातें हाँकते हैं,",
            "और जिनमें योग/पात्रता नहीं होती, उन्हीं संतों-ज्ञानियों पर वे कोरा तर्क चलाते हैं।",
        ],
        "en": [
            "Maya has dulled the minds of worldly beings, O Saami,",
            "Like fools they strike up empty talk devoid of reflection,",
            "And on matters where they hold no yogic grasp, they wage dry arguments.",
        ],
        "poetic_hi": (
            "माया ने जगत के जीवों की सारी बुद्धि मूढ़ बनाई,\n"
            "बिन सोचे-समझे बेवकूफ़ों सी गप्पें खूब उड़ाईं;\n"
            "योग-विवेक तो पास नहीं, पर कोरे तर्क चलाते फिरते हैं!"
        ),
        "poetic_en": (
            "Maya has numbed the minds of folk throughout the world, O friend;\n"
            "Like witless chatterers they talk without thought or quiet end,\n"
            "And spin sharp logic on high truths they have no grace to mend."
        ),
        "explanation_hi": "आध्यात्मिक अनुभव से शून्य अहंकारी मन अक्सर व्यर्थ के वाद-विवाद ('तरक') में उलझ जाता है। सामी चेतावनी देते हैं कि बिना आंतरिक योग और विवेक के केवल बहस से सत्य नहीं मिलता।",
        "explanation_en": "Devoid of lived spiritual insight, the Maya-dulled intellect takes refuge in sterile debate ('taraka'). Dry argument never substitutes for inward discipline and reflection.",
    },
    {
        "uid": "saami_maya_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Maya (Alif)",
        "book_page": 9,
        "pdf_page": 24,
        "variants_note": "gl. कोड़िन = करोड़ों; अती पद अवाच = अनिर्वचनीय अवस्था; सरॿॻु = सर्वज्ञ",
        "lines_dev": [
            "माया मोही जॻु, विधो सभु वहण में,",
            "कोड़िन में को हिकड़ो, बचियो पुरिखु अलॻु,",
            "जंहिं अती पद अवाच जो, लिव सां लधो दॻु,",
            "सामी थियो सरॿॻु, चाह मिटाई चित जी।",
        ],
        "lines_roman": [
            "māyā mohī jaɠu, vidho sabhu vahaṇa meṁ,",
            "koṛina meṁ ko hikaṛo, baciyo purikhu alaɠu,",
            "jaṁhiṁ atī pada avāca jo, liva sāṁ ladho daɠu,",
            "sāmī thiyo saraɓaɠu, cāha miṭāī cita jī.",
        ],
        "hi": [
            "माया ने जगत को मोहकर सबको (भव-)प्रवाह में डाल दिया,",
            "करोड़ों में कोई एक ही निर्लिप्त पुरुष बच पाया,",
            "जिसने तल्लीनता (लिव) से उस अकथनीय परम पद का मार्ग पा लिया,",
            "सामी कहते हैं, चित्त की सभी चाहनाएँ मिटाकर वह सर्वज्ञ हो गया।",
        ],
        "en": [
            "Maya charmed the world and threw all into the sweeping current,",
            "Among tens of millions one rare detached soul stayed safe,",
            "Who through absorbed devotion found the path to the unspeakable state,",
            "And erasing craving from the mind, says Saami, became all-knowing.",
        ],
        "poetic_hi": (
            "संसार को मोह माया ने भव की तेज धारा में डाल दिया,\n"
            "करोड़ों में कोई एक अलिप्त पुरुष अपने को बचा पाया;\n"
            "गहरी लिव से उस अकथनीय पद का सीधा मार्ग उसने खोजा—\n"
            "सामी! चित्त की चाह मिटाकर वही सर्वज्ञ कहलाया।"
        ),
        "poetic_en": (
            "Maya swept all the charmed world down her rushing tide,\n"
            "Yet one detached in millions stood safe upon the side;\n"
            "Through steady love he found the path past every word we speak—\n"
            "And wiping longing from the heart, knew all there is to seek."
        ),
        "explanation_hi": "'अती पद अवाच' वह आत्म-अवस्था है जिसे शब्दों में बाँधा नहीं जा सकता। जब चित्त की अंतिम कामना भी शांत हो जाती है, तब साधक द्वैत-अज्ञान से ऊपर उठकर सर्वज्ञ भाव को प्राप्त होता है।",
        "explanation_en": "The 'unspeakable transcendent state' lies beyond verbal concepts. When craving disappears from the mind, the rare detached soul discovers direct knowing.",
    },
    {
        "uid": "saami_maya_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Maya (Alif)",
        "book_page": 9,
        "pdf_page": 24,
        "variants_note": "var. मान (गर); वल छल (को), चल वल (गिया, गर)",
        "lines_dev": [
            "विधा सभ खपे, माया जीअ महल मों,",
            "छॾियाईं छल वल सां, हिरस मंझि हिपे,",
            "वेठा मुंहं फेरी, सामी चए सरूप कों।",
        ],
        "lines_roman": [
            "vidhā sabha khape, māyā jīa mahala moṁ,",
            "chaɗiyāīṁ chala vala sāṁ, hirasa maṁjhi hipe,",
            "veṭhā muṁhaṁ pherī, sāmī cae sarūpa koṁ.",
        ],
        "hi": [
            "माया ने सभी जीवों को (सुख के) महल से बाहर गिराकर खपा डाला,",
            "छल-कपट और पेचों से उसने उन्हें लोभ-लालच में डुबो दिया,",
            "सामी कहते हैं, इस तरह वे अपने असली स्वरूप से मुँह फेरकर बैठ गए।",
        ],
        "en": [
            "Maya cast all souls down from the inner palace to waste away,",
            "With craft and guile she left them steeped in grasping greed,",
            "So they sit, says Saami, with faces turned away from their own true Self.",
        ],
        "poetic_hi": (
            "भीतर के सच्चे महल से गिराकर माया ने जीव खपा डाले,\n"
            "छल-पेचों के बल से उन्हें लालच के दलदल में डाले;\n"
            "सामी कहते हैं—यूँ ही ये अपने स्वरूप से मुँह मोड़े बैठे रहे।"
        ),
        "poetic_en": (
            "Maya cast all beings out from the palace of the soul,\n"
            "And steeped them deep in clever greed to lose their rightful goal;\n"
            "Thus, says Saami, they sit turned back from their own shining whole."
        ),
        "explanation_hi": "लोभ ('हिरस') के कारण मनुष्य अपने वास्तविक आत्म-महल से भटककर बाहरी वस्तुओं के पीछे दुख झेलता है और स्वयं के मूल स्वरूप से विमुख हो जाता है।",
        "explanation_en": "Greed exiles the soul from its inner royal residence, turning its gaze away from the luminous Self toward external chasing.",
    },
    {
        "uid": "saami_maya_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Maya (Alif)",
        "book_page": 10,
        "pdf_page": 25,
        "variants_note": "var. भ्रम (गर), मरम (गिया, को); सूटनि (को), सुलनि (गिया), सूळनि (गर); जिनखे (गर)",
        "lines_dev": [
            "विधा जीअ लथी, माया सभ मरम री,",
            "ॿधाईं ॿिआईअ जी, नूड़ीअ साणु गुथी,",
            "संसे जे सूळनि सां, रातियूं ॾींहं कुथी,",
            "को विरलो जनु छुटी, जंहिंके सामी मिले सतिगुरू।",
        ],
        "lines_roman": [
            "vidhā jīa lathī, māyā sabha marama rī,",
            "ɓadhāīṁ ɓiāīa jī, nūṛīa sāṇu guthī,",
            "saṁse je sūḷani sāṁ, rātiyūṁ ɗīṁhaṁ kuthī,",
            "ko viralo janu chuṭī, jaṁhiṁke sāmī mile satigurū.",
        ],
        "hi": [
            "विवेक-रहित माया ने सभी जीवों को पछाड़कर गिरा दिया,",
            "द्वैत (दूसरेपन) की गाँठदार रस्सी से उसने सबको बाँध दिया,",
            "संशय के काँटों से दिन-रात वे बिंधते-तड़पते रहे,",
            "सामी कहते हैं, कोई विरला जन ही बचा जिसे सच्चे सतगुरु मिल गए।",
        ],
        "en": [
            "Devoid of discernment, Maya threw down all living souls,",
            "She bound them fast with the knotted cord of duality,",
            "Pierced day and night by the thorns of gnawing doubt,",
            "Only some rare soul escaped, O Saami, whom the true Guru met.",
        ],
        "poetic_hi": (
            "बिन मर्म की माया ने सारे जीव पछाड़ गिराए,\n"
            "द्वैत की गाँठदार रस्सी में जकड़-जकड़ कर बाँधे;\n"
            "संशय के नुकीले काँटे दिन-रात उन्हें चुभते रहे—\n"
            "सामी! कोई विरला ही छूटा जिसे सतगुरु मिले सच्चे।"
        ),
        "poetic_en": (
            "Blind Maya threw all living souls beneath her heavy weight,\n"
            "And bound them with duality's tight rope from gate to gate.\n"
            "Thorns of anxiety pierced their days and nights without relief—\n"
            "Till some rare soul met the true Guru and walked out free of grief."
        ),
        "explanation_hi": "'ॿिआई' (द्वैत-बुद्धि) ही सबसे बड़ी रस्सी है जो जीव को संशय के काँटों में दिन-रात छेदती है। सतगुरु का संग ही उस द्वैत की गाँठ को खोलता है।",
        "explanation_en": "The knotted rope of duality ('ɓiāī') exposes the mind to endless thorns of doubt. Only meeting the true Guru unties that knot and liberates the seeker.",
    },
    {
        "uid": "saami_maya_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Maya (Alif)",
        "book_page": 10,
        "pdf_page": 25,
        "variants_note": "var. विधा जीअ वंगी माया सभ ममत सां (को); gl. संगी = लज्जा करना/हिचकिचाना",
        "lines_dev": [
            "विधा सभ वंगी, माया जीअ ममत सां,",
            "ॾाढी ॾाइणि ॾंदरी, कंहिं कों कीन संगी,",
            "को नेही वेस निकिरी, अटकल साणु अॻी,",
            "ॿिई लोक लंघी, सामी वेठो सम थी।",
        ],
        "lines_roman": [
            "vidhā sabha vaṁgī, māyā jīa mamata sāṁ,",
            "ɗāḍhī ɗāiṇi ɗaṁdarī, kaṁhiṁ koṁ kīna saṁgī,",
            "ko nehī vesa nikirī, aṭakala sāṇu aɠī,",
            "ɓiī loka laṁghī, sāmī veṭho sama thī.",
        ],
        "hi": [
            "माया ने मोह-ममता से सभी जीवों को झुकाकर (बंदियों सा) बाँध लिया,",
            "यह दाँतों वाली प्रचंड डाइन किसी से भी तनिक लज्जा या संकोच नहीं करती,",
            "कोई प्रेमी इसके वेष से निकलकर विवेक-अटकल से आगे बढ़ गया,",
            "दोनों लोकों (इहलोक-परलोक) को लाँघकर, सामी कहते हैं, वह समदर्शी होकर बैठ गया।",
        ],
        "en": [
            "Through clinging mineness, Maya bent and enslaved all beings,",
            "This fierce, fanged witch hesitates or blushes before no one,",
            "Some rare lover stepped out of her guise and moved ahead with discernment,",
            "Crossing beyond both worlds, says Saami, he sat in serene equipoise.",
        ],
        "poetic_hi": (
            "ममता के बल से माया ने सारे जीव झुका डाले,\n"
            "यह प्रचंड डाइन किसी का भी मान-लिहाज़ न पाले;\n"
            "कोई प्रेमी विवेक से इसके जाल से आगे निकल गया—\n"
            "दोनों लोक लाँघ सामी समभाव के आसन पर जा बैठा।"
        ),
        "poetic_en": (
            "With fierce possession Maya bowed all creatures to her feet—\n"
            "A fanged and shameless sorceress sparing no soul she'd meet.\n"
            "One lover stepped beyond her mask with wisdom clear and true,\n"
            "Crossed over both the worlds, and sat in poise the whole way through."
        ),
        "explanation_hi": "संसार और परलोक—दोनों की आकांक्षाएँ माया के ही रूप हैं। जो विवेकशील प्रेमी दोनों लोकों के पार चला जाता है, वही अखंड समत्व में स्थिर होता है।",
        "explanation_en": "Attachment to both this world and the next belongs to Maya's realm. True poise arrives when the discerning lover steps past both shores.",
    },
    {
        "uid": "saami_maya_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Maya (Alif)",
        "book_page": 10,
        "pdf_page": 25,
        "variants_note": "var. कान (गर); gl. गुरमुखु = गुरु के वचन पर चलने वाला",
        "lines_dev": [
            "तियाॻी वैराॻी, माया सभ मस्तान किया,",
            "सामी को विरलो बचियो, गुरमुखु वॾभाॻी,",
            "ॾिठो जंहिं जाॻी, पंहिंजी अखियन पाण खे।",
        ],
        "lines_roman": [
            "tiyāɠī vairāɠī, māyā sabha mastāna kiyā,",
            "sāmī ko viralo baciyo, guramukhu vaɗabhāɠī,",
            "ɗiṭho jaṁhiṁ jāɠī, paṁhiṁjī akhiyana pāṇa khe.",
        ],
        "hi": [
            "बड़े-बड़े त्यागी और वैरागियों तक को माया ने अपने नशे में मदमस्त कर दिया,",
            "ओ सामी! कोई विरला बड़भागी गुरमुख ही इससे बच सका,",
            "जिसने अज्ञान से जागकर अपनी ही आँखों से स्वयं (आत्मस्वरूप) को देख लिया।",
        ],
        "en": [
            "Maya intoxicated even great renunciates and ascetics alike,",
            "Only some rare, greatly blessed Gurmukh escaped, O Saami,",
            "The one who woke and beheld his own Self with his very own eyes.",
        ],
        "poetic_hi": (
            "त्यागी हों या वैरागी—सबको माया ने मदहोश किया,\n"
            "सामी! कोई विरला बड़भागी गुरमुख ही इससे बच सका—\n"
            "जिसने जागकर अपनी आँखों से अपना आपा देख लिया।"
        ),
        "poetic_en": (
            "Even the bold renunciates drunk Maya's heavy wine;\n"
            "One blessed Gurmukh, rare indeed, escaped the snare benign—\n"
            "He woke and saw with his own eyes the Self within him shine."
        ),
        "explanation_hi": "बाहरी त्याग या वैराग्य भी यदि अहंकार बन जाए तो माया उसे अपने वश में कर लेती है। सच्ची रक्षा केवल गुरु-वचन से प्राप्त अपरोक्ष आत्म-साक्षात्कार में है।",
        "explanation_en": "Even outward renunciation can fall prey to Maya if tinged with ego. Safety lies solely in waking firsthand to the Self through the Guru's word.",
    },
    {
        "uid": "saami_maya_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Maya (Alif)",
        "book_page": 11,
        "pdf_page": 26,
        "variants_note": "gl. मातो = ख़ुमार में डूबा; रातो = रंग में रंगा",
        "lines_dev": [
            "माया मद मातो, सामी सभु संसारु थी,",
            "कोड़िन में को हिकड़ो, आतम रंगि रातो,",
            "मिली साधु संगत सां, जंहिं साहिबु सुञातो,",
            "वारी कतु कातो, कढियाईं कलपित जो।",
        ],
        "lines_roman": [
            "māyā mada māto, sāmī sabhu saṁsāru thī,",
            "koṛina meṁ ko hikaṛo, ātama raṁgi rāto,",
            "milī sādhu saṁgata sāṁ, jaṁhiṁ sāhibu suñāto,",
            "vārī katu kāto, kaḍhiyāīṁ kalapita jo.",
        ],
        "hi": [
            "ओ सामी! सारा संसार माया की मदिरा के नशे में मतवाला हो गया,",
            "करोड़ों में कोई एक ही आत्मा के रंग में रंगा मिला,",
            "साधु-संगत पाकर जिसने सर्वव्यापी साहब को पहचान लिया,",
            "और कल्पना का जंग-लगा चाकू (धोखे की धार) मोड़कर बाहर फेंक दिया।",
        ],
        "en": [
            "The whole world stands drunk on Maya's wine, O Saami,",
            "One rare soul among millions is dyed in the hue of the Self,",
            "Who, joining saintly company, recognized the Sovereign Lord,",
            "And turning aside the rusted knife of fancy, cast it away.",
        ],
        "poetic_hi": (
            "माया की मदिरा पीकर सारा जग मदहोश हुआ,\n"
            "करोड़ों में कोई एक ही आतम-रंग में रंगा हुआ;\n"
            "साधु-संगत से साहब को उसने साफ़ पहचान लिया—\n"
            "कल्पना का जंग-खाया चाकू मोड़कर दूर फेंक दिया।"
        ),
        "poetic_en": (
            "The whole wide world is drunken on Maya's heady wine;\n"
            "One soul in millions wears the dye where pure awareness shines.\n"
            "In saintly company he knew the Lord who dwells within—\n"
            "And tossed away the rusted blade of fancies he had been."
        ),
        "explanation_hi": "'कतु कातो' (ज़ंग लगा चाकू) द्वैत-कल्पना का प्रतीक है जो निरंतर आत्मा की अनुभूति को काटता है। सत्संग से परमात्मा को पहचानते ही वह झूठा हथियार त्याग दिया जाता है।",
        "explanation_en": "Imagination is compared to a rusted knife that wounds peace of mind. Recognition of the true Lord in holy company lets the seeker discard it completely.",
    },
    {
        "uid": "saami_maya_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Maya (Alif)",
        "book_page": 11,
        "pdf_page": 26,
        "variants_note": "var. वधी (को); कोड़िन (गर, को); gl. अपरति = त्यागी; लति = लिव/लगन",
        "lines_dev": [
            "माया कसी मति, सामी वरती सभ जी,",
            "सुपने जे संसार खे, मूरख जाणनि सति,",
            "कोड़िन में को हिकड़ो, आशिक़ु थियो अपरति,",
            "जाॻी जुड़ियो लति, जिते तूं मां नांहि का।",
        ],
        "lines_roman": [
            "māyā kasī mati, sāmī varatī sabha jī,",
            "supane je saṁsāra khe, mūrakha jāṇani sati,",
            "koṛina meṁ ko hikaṛo, āśiqu thiyo aparati,",
            "jāɠī juṛiyo lati, jite tūṁ māṁ nāṁhi kā.",
        ],
        "hi": [
            "ओ सामी! माया ने सबकी बुद्धि हरकर अपनी चाल चला ली,",
            "स्वप्न जैसे झूठे संसार को मूर्ख लोग सत्य मान बैठे,",
            "करोड़ों में कोई एक प्रेमी पूर्णतया विरक्त (अपरति) हुआ,",
            "जो जागकर उस परम लगन (लिव) में जुड़ गया जहाँ 'तू' और 'मैं' का कोई भेद नहीं।",
        ],
        "en": [
            "Maya has seized and dulled everyone's mind, O Saami,",
            "Fools take this dream-like world to be solid truth,",
            "Among millions, one rare lover turned completely detached,",
            "And waking, joined that deep absorption where no 'you' or 'I' remains.",
        ],
        "poetic_hi": (
            "माया ने सबकी बुद्धि हरकर अपना ही रंग जमाया,\n"
            "सपने जैसे इस जग को मूर्खों ने सच कर मान लिया;\n"
            "करोड़ों में कोई एक प्रेमी पूर्ण विरक्त हो जागा—\n"
            "जहाँ न 'तू' है और न 'मैं', उस लय में जा समाया।"
        ),
        "poetic_en": (
            "Maya has pulled each intellect beneath her subtle sway,\n"
            "And fools mistake a passing dream for stone that lasts alway.\n"
            "Yet one true lover in a host grows wholly free of tie—\n"
            "And wakes into that silent love without a 'you' or 'I'."
        ),
        "explanation_hi": "अद्वैत का चरम अनुभव वहीं है जहाँ कर्ता-भोक्ता का 'मैं' और 'तू' का द्वैत मिट जाए। जाग्रत प्रेमी संसार को स्वप्नवत् देखकर उसी अद्वैत लय में जुड़ जाता है।",
        "explanation_en": "Non-duality culminates where even the boundary of 'you' and 'I' dissolves. Seeing the world as a dream frees the rare lover to merge into undivided awareness.",
    },
    {
        "uid": "saami_maya_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Maya (Alif)",
        "book_page": 11,
        "pdf_page": 26,
        "variants_note": "gl. भौनन = दिलों/अंतःकरण; var. पंहिंजी (गर)",
        "lines_dev": [
            "माया भुलाया, भौनन जे भरम में,",
            "मनी वेठा पाण खे, कलपित जी काया,",
            "उलटी पांहिंजे घर में, के आशिक़ आया,",
            "जेके जाॻाया, सामी पूरे सतिगुरू।",
        ],
        "lines_roman": [
            "māyā bhulāyā, bhaunana je bharama meṁ,",
            "manī veṭhā pāṇa khe, kalapita jī kāyā,",
            "ulaṭī pāṁhiṁje ghara meṁ, ke āśiqa āyā,",
            "jeke jāɠāyā, sāmī pūre satigurū.",
        ],
        "hi": [
            "माया ने जीवों को मन-मंदिरों (दिलों) के भ्रम में भटका दिया,",
            "वे अपने आप को कल्पना से रची हुई इस देह मात्र मान बैठे,",
            "पर कुछ विरले प्रेमी उलटकर अपने असली निज घर लौट आए,",
            "जिन्हें, सामी कहते हैं, पूरे सतगुरु ने स्वयं जगा दिया।",
        ],
        "en": [
            "Maya has led souls astray inside the illusions of their minds,",
            "They sit believing themselves to be a merely imagined body,",
            "Yet some true lovers turned back inward to their own rightful home—",
            "Those whom, says Saami, the perfect Satguru has awakened.",
        ],
        "poetic_hi": (
            "दिल के भरम-भुलैये में माया ने सबको खूब भुलाया,\n"
            "कल्पित इस तन को ही जीवों ने अपना आप मान लिया;\n"
            "पर कुछ प्रेमी उलटे पाँव निज घर को लौट आए—\n"
            "सामी! जिन्हें पूरे सतगुरु ने भीतर से जगा दिया।"
        ),
        "poetic_en": (
            "Through shifting mazes of the heart Maya misled the crowd,\n"
            "Till souls took fancied frames of clay for all they were endowed.\n"
            "Yet certain lovers turned around and came back to their home—\n"
            "The ones the perfect Guru woke so they no more would roam."
        ),
        "explanation_hi": "'उलटी पांहिंजे घर में' हठयोग और संत काव्य का प्रसिद्ध अंतर्मुखी संकेत है—बाह्य देह-अभिमान से लौटकर अपने चैतन्य स्वरूप में स्थित होना, जो पूर्ण सतगुरु की जागृति से संभव होता है।",
        "explanation_en": "'Turning back into one's own home' marks the inward reversal taught across Sant poetry: withdrawing identification from the imagined body to rest in awakened awareness.",
    },
    {
        "uid": "saami_maya_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Maya (Alif)",
        "book_page": 12,
        "pdf_page": 27,
        "variants_note": "gl. निरविकलप = संशय रहित; निहकामु = निष्काम; अतीअ = आत्मिक; आदीअ = मूल; धामु = निवास; var. आदी अतीअ नामु (को)",
        "lines_dev": [
            "माया करे ग़ुलामु, सामी विधो सभ खे,",
            "को नेही वेस निकिरी, निरविकलप निहकामु,",
            "लधो जंहिं गुर गियान सां, अतीअ आदीअ धामु,",
            "जंहिं में रमता रामु, सूरज जान साखी रहे।",
        ],
        "lines_roman": [
            "māyā kare ġulāmu, sāmī vidho sabha khe,",
            "ko nehī vesa nikirī, niravikalapa nihakāmu,",
            "ladho jaṁhiṁ gura giyāna sāṁ, atīa ādīa dhāmu,",
            "jaṁhiṁ meṁ ramatā rāmu, sūraja jāna sākhī rahe.",
        ],
        "hi": [
            "ओ सामी! माया ने सबको ग़ुलाम बनाकर अपने बंधन में डाल दिया,",
            "कोई प्रेमी इस वेष से निकलकर निर्विकल्प और निष्काम बन गया,",
            "जिसने गुरु के ज्ञान से उस आदि और आत्मिक परम धाम को पा लिया,",
            "जहाँ सर्वव्यापी राम सूर्य की तरह निर्लिप्त साक्षी होकर सदा प्रकाशित रहता है।",
        ],
        "en": [
            "Maya has enslaved everyone inside her grip, O Saami,",
            "Some rare lover stepped outside her guise, free of thought-knots and desire,",
            "And by the Guru's wisdom found the primordial abode of the Self,",
            "Where all-pervading Ram abides like the sun, a silent witness.",
        ],
        "poetic_hi": (
            "माया ने सबको ग़ुलाम बना अपने घेरे में रखा,\n"
            "कोई प्रेमी निर्विकल्प और निष्काम बन बाहर निकला;\n"
            "गुरु-ज्ञान से उस आदि-धाम को उसने भीतर खोज लिया—\n"
            "जहाँ रमता राम सूरज सा अचल साक्षी बन चमका।"
        ),
        "poetic_en": (
            "Maya made captives of us all beneath her shifting skies;\n"
            "One lover rose desireless and spotless past her guise.\n"
            "Through Guru's light he reached the first immortal home of grace,\n"
            "Where Ram shines like the quiet sun, unmoved in time and place."
        ),
        "explanation_hi": "जैसे सूर्य सबको प्रकाशित करता है पर किसी से लिप्त नहीं होता, वैसे ही निर्विकल्प-निष्काम धाम में परमात्मा (रमता राम) नित्य साक्षी भाव से स्थित है।",
        "explanation_en": "Just as the sun illuminates every deed without being stained by any, all-pervading Ram shines as untouched witness inside the desireless, thought-free abode of the Self.",
    },
    {
        "uid": "saami_maya_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Maya (Alif)",
        "book_page": 12,
        "pdf_page": 27,
        "variants_note": "var. वधी (गिया, को); पांहिंजी (गिया, को); printed आहिरु = प्रकट/सर्वत्र स्थित",
        "lines_dev": [
            "कल सां मति कसी, माया वरती जीअ जी,",
            "दौड़ी पंहिंजो पाणही, फाहीअ मंझि फसी,",
            "तंहिंके ॾिसे कीनकी, जो आहिरु हर वसी,",
            "जे सतिगुरु राह ॾसी, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "kala sāṁ mati kasī, māyā varatī jīa jī,",
            "dauṛī paṁhiṁjo pāṇahī, phāhīa maṁjhi phasī,",
            "taṁhiṁke ɗise kīnakī, jo āhiru hara vasī,",
            "je satiguru rāha ɗasī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "अपनी चालाकी से माया ने जीव की बुद्धि हरकर उसे वश में कर लिया,",
            "जीव स्वयं दौड़कर अपने ही हाथों फंदे में जा फँसा,",
            "उसे वह प्रत्यक्ष प्रभु बिल्कुल दिखाई नहीं देता जो हर घट में बसता है,",
            "सामी कहते हैं, यदि सतगुरु राह दिखा दें तो वही जीव सुखी हो जाए।",
        ],
        "en": [
            "With cunning artifice Maya pulled and clouded the soul's mind,",
            "Running eagerly by itself, the soul walked straight into the noose,",
            "It cannot see at all the manifest Lord who dwells in every heart,",
            "Yet if the true Guru shows the path, says Saami, it becomes joyful.",
        ],
        "poetic_hi": (
            "चालाकी से माया ने जीव की मति फेर दी,\n"
            "दौड़कर अपने आप ही वह फंदे में फँस गई;\n"
            "जो प्रभु हर घट प्रकट बसे, वह कुछ न दिखे उसे—\n"
            "सतगुरु राह दिखा दें सामी, तब सुखी हो जी उठे।"
        ),
        "poetic_en": (
            "With clever craft Maya confused the wandering creature's wit,\n"
            "And running of its own accord, it walked into the pit.\n"
            "It overlooks the manifest Lord who fills each living frame—\n"
            "Till the true Guru points the way and joy returns again."
        ),
        "explanation_hi": "जीव किसी बाहरी बल से नहीं, बल्कि अपनी ही कामनाओं के पीछे दौड़ते हुए फंदे में फँसता है। सतगुरु केवल उस प्रत्यक्ष परमात्मा की ओर संकेत करते हैं जो पहले से हर हृदय में विद्यमान है।",
        "explanation_en": "Chasing its own impulses, the soul steps willingly into delusion's snare and overlooks the ever-present Lord within. The Guru's grace simply points out the path already open.",
    },
    {
        "uid": "saami_maya_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Maya (Alif)",
        "book_page": 12,
        "pdf_page": 27,
        "variants_note": "var. पाॻेही (को) for यार; बहर = सागर/प्रवाह/गौरव",
        "lines_dev": [
            "माया जगतु ठगी, सामी सारो वसि कियो,",
            "जिते सायो संत जो, तिनखे कीन लगी,",
            "हो लंघी वर सराप कों, पहुता यार अॻी,",
            "जिते जोति जॻे, अण ॿुझी बहर अतीअ जी।",
        ],
        "lines_roman": [
            "māyā jagatu ṭhagī, sāmī sāro vasi kiyo,",
            "jite sāyo saṁta jo, tinakhe kīna lagī,",
            "ho laṁghī vara sarāpa koṁ, pahutā yāra aɠī,",
            "jite joti jaɠe, aṇa ɓujhī bahara atīa jī.",
        ],
        "hi": [
            "ओ सामी! माया ने सारे जगत को ठगकर अपने वश में कर लिया,",
            "पर जहाँ संत की छाया (कृपा) है, वहाँ उसे तनिक भी असर नहीं लगा,",
            "वे मित्र वरदान और शाप—दोनों के पार लाँघकर आगे परम स्थान पर जा पहुँचे,",
            "जहाँ आत्मा के अनंत सागर की न बुझने वाली ज्योति सदा प्रज्वलित रहती है।",
        ],
        "en": [
            "Deceiving the entire world, Maya subdued it all, O Saami,",
            "Yet where a saint's sheltering shade rests, she cannot even touch,",
            "Stepping beyond both blessing and curse, those friends arrived ahead,",
            "Where the unextinguished light of the Self's boundless ocean blazes.",
        ],
        "poetic_hi": (
            "सारे जग को ठगकर माया ने अपने वश में कर लिया,\n"
            "पर जहाँ संत की शीतल छाया, वहाँ न छू सकी ज़रा;\n"
            "वर और शाप दोनों से पार वे मित्र वहाँ जा पहुँचे—\n"
            "जहाँ अखंड ज्योति जले सामी, न बुझे कभी आत्मा का दीया।"
        ),
        "poetic_en": (
            "Deceiving all the world, Maya holds it bound and fast,\n"
            "Yet where a saint casts cooling shade, her spell can never last.\n"
            "Past praise and curse those friends have stepped to reach the farther shore,\n"
            "Where the Self's undying ocean-flame burns brightly evermore."
        ),
        "explanation_hi": "संत की संगत का आश्रय वरदान और शाप—अर्थात् पुण्य-पाप और सुख-दुख के द्वंद्व—से पार ले जाता है, जहाँ आत्म-चेतना की अखंड ज्योति कभी नहीं बुझती।",
        "explanation_en": "Sheltered by a saint, seekers pass beyond the dualities of blessing and curse, praise and blame, arriving where the unextinguished lamp of Self-awareness forever shines.",
    },
]
