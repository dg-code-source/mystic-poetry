#!/usr/bin/env python3
"""Batch 5.7u: Upadesh (Be) #19-29 (san_0570.pdf pp.473-476, book pp.253-256).

CLOSES ALL OF Upadesh Part 1 (`Alif #1-73` + `Be #1-29` = 101 proofed slokas,
#70 absent in print)! Highlights: four marks of a sage (#19, #23), returning
evil with goodness (#21), beyond sect-disputes (#25), Qazi reciting Quran vs
meeting the Beloved (#26), and planting one's own inner crop (#28).
"""
from __future__ import annotations

CHAPTER_ID = "upadesh"
CHAPTER_UID = "saami_ang_14_upadesh"

CHAPTER_META_OVERRIDE: dict = {
    "theme": "वेद-पुराण-क़ुरआन एकता, इश्क़-अक़्ल के दो पंख, भक्ति-ज्ञान अभेद व निर्मल आचरण (भाग 1 अलिफ़/बे पूर्ण: 101 श्लोक; भाग 2 प्रगति पर)",
    "theme_en": "One Thread in Scriptures, Twin Wings of Love & Reason, Bhakti-Gyan Oneness & Honest Practice (Part 1 Alif/Be Complete: 101 slokas; Part 2 in progress)",
    "source_ref": "san_0570 Part 1 (Vol. 2), book pp. 223–256 (PDF pp. 443–476): Upadesh Part 1 Alif #1–73 (#70 absent in print) & Be #1–29 — 101 verified slokas",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (उपदेश भाग 1, अलिफ़/बे — 101 प्रमाणित श्लोक)\n"
        "1. **एक सूत्र और दो पंख (अलिफ़ #1–18)**: वेद, पुराण और क़ुरआन में एक ही सूत पिरोया है (#2); इश्क़ और अक़्ल पक्षी के दो समान पंख हैं (#5, #10); झूठे भेष व चालाक सराफ़ी छोड़ सरल-निष्काम आचरण ही मार्ग है (#14)।\n"
        "2. **पाखंड-त्याग, ससुई-केच व एक अक्षर (अलिफ़ #19–73)**: जड़ पत्थर से ऊपर जीवंत चेतन की उपासना (#42), दही-जामण रूपक (#43), ससुई-पुन्नू की केच-यात्रा (#52), एक अक्षर बनाम बावन वर्ण (#54, #59), अगस्त्य मुनि द्वारा अविद्या-सागर सोखना (#65) और जीवन की चारों अवस्थाएँ (#69)।\n"
        "3. **भक्ति-ज्ञान अभेद व आत्म-खेती (बे #1–29)**: पीर-फ़क़ीर-पंडित सबकी सहमति (#1), पाखंडी विद्वानों पर कड़ा प्रहार (#14–15), सामी का युगांतकारी उद्घोष—'भक्ति ज्ञान में भेद कोन्हीं कतर जेतिरो' (#17), क़ाज़ी-क़ुरआन से परे प्रेम-मिलन (#26) और विश्वास-बाड़ से आत्म-खेती की रक्षा (#28)।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_upadesh_be_019",
        "sloka_num": 91,
        "orig_sloka_num": 19,
        "sub_section": "Upadesh (Be)",
        "book_page": 253,
        "pdf_page": 473,
        "variants_note": "clean scan on san_0570.pdf p.473; footnotes 1-3 gloss longing/liberation/direct",
        "lines_dev": [
            "सिक, समुझ, हरकु, चउथो संगु साधूअ जो,",
            "कटे काल कलपना, करे निरमलु दुकु,",
            "साख ॾिए सामी चए, महबती मुमुकु,",
            "आतमा अपरोकु, ॾिठो जंहिं ॾेहीअ में।",
        ],
        "lines_roman": [
            "sika, samujha, haraku, cautho saṁgu sādhūa jo,",
            "kaṭe kāla kalapanā, kare niramalu duku,",
            "sākha ɗie sāmī cae, mahabatī mumuku,",
            "ātamā aparoku, ɗiṭho jaṁhiṁ ɗehīa meṁ.",
        ],
        "hi": [
            "सच्ची लगन, विवेक-समझ, उत्साह (हर्ष) और चौथा साधु-संग—",
            "ये चारों काल और कल्पना को काटकर भीतर के दुख-दोष को निर्मल कर देते हैं;",
            "सामी कहते हैं, वह प्रेमी मुमुक्षु स्वयं इस बात की साखी देता है—",
            "जिसने इसी देह के भीतर साक्षात अपरोक्ष आत्मा को देख लिया है!",
        ],
        "en": [
            "Longing, discernment, joy, and fourth, the company of saints—",
            "Together they cut Time and fancy down and scrub grief clean;",
            "That loving seeker of freedom testifies directly, says Saami—",
            "Having beheld the immediate Self right inside this very frame!",
        ],
        "poetic_hi": (
            "सिक, समझ, हरख और, चौथो साधु-संग,\n"
            "काटे काल-कल्पना सब, निर्मल करे तरंग;\n"
            "प्रेमी मुमुक्षु साख दे, सामी प्रत्यक्ष ज्ञान—\n"
            "देह बीच अपरोक्ष लखा, आतम रूप महान!"
        ),
        "poetic_en": (
            "Longing, clear wit, gladness, and fourth, true saintly friends:\n"
            "These four slice down Time's anxious script where heavy sorrow bends.\n"
            "That loving pilgrim signs his name as witness on the spot—\n"
            "Having met the Self directly inside this body's lot."
        ),
        "explanation_hi": "सिक, समझ, हरख और सत्संग—ये चार साधन काल-कल्पना काटकर देह में अपरोक्ष आत्म-दर्शन कराते हैं।",
        "explanation_en": "Longing, wit, joy, and good company team up to reveal the Self directly inside the body.",
    },
    {
        "uid": "saami_upadesh_be_020",
        "sloka_num": 92,
        "orig_sloka_num": 20,
        "sub_section": "Upadesh (Be)",
        "book_page": 253,
        "pdf_page": 473,
        "variants_note": "clean high-res scan on san_0570.pdf p.473",
        "lines_dev": [
            "सता वराई सारु, लोभे न लोक परलोक में,",
            "साख ॾिए साखी थी, साधूजनु सचारु,",
            "मिटियो जंहिंजे मन मूं, अविद्या जो अहंकारु,",
            "भटीअ ते हसवारु, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "satā varāī sāru, lobhe n loka paraloka meṁ,",
            "sākha ɗie sākhī thī, sādhūjanu sacāru,",
            "miṭiyo jaṁhiṁje mana mūṁ, avidiyā jo ahaṁkāru,",
            "bhaṭīa te hasavāru, sadā rahe sāmī cae.",
        ],
        "hi": [
            "सच्चे सार-तत्व को अपना लेने पर न इस लोक का लोभ रहता है न परलोक का,",
            "वह सदाचारी साधुजन स्वयं साक्षी बनकर इस बात की गवाही देता है;",
            "जिसके मन से अविद्या से उत्पन्न सारा अहंकार मिट गया है—",
            "सामी कहते हैं, वह सदा ऊँचे रण-टीले पर सचेत सवार बना रहता है!",
        ],
        "en": [
            "Holding the true core, greed drops for both this world and the next;",
            "The upright saint stands calmly as witness to that exact fact;",
            "With pride born of ignorance erased cleanly from the mind—",
            "He keeps riding high on the ridge forever, says Saami!",
        ],
        "poetic_hi": (
            "सार सँभाले तब नहीं, लोक-परलोक का लोभ,\n"
            "साधु साखी गवाही दे, मिटा सभी संक्षोभ;\n"
            "मन से अविद्या-अहं मिटा, सामी अडिग-सवार—\n"
            "ऊँचे टीले बैठा सदा, निर्भय वीर अपार!"
        ),
        "poetic_en": (
            "Claim the true core and neither earth nor heaven tempts with greed;\n"
            "The upright saint stands witness clear to that authentic deed.\n"
            "Once pride born out of ignorance fades cleanly from the chest—\n"
            "High on the ridge he keeps his seat, says Saami, calm and blest."
        ),
        "explanation_hi": "जिसने सार-तत्व पा लिया, वह लोक-परलोक के लोभ से ऊपर उठ अडिग सवार की तरह जीता है।",
        "explanation_en": "Knowing the essence cures greed for both worlds and steadies the rider on high ground.",
    },
    {
        "uid": "saami_upadesh_be_021",
        "sloka_num": 93,
        "orig_sloka_num": 21,
        "sub_section": "Upadesh (Be)",
        "book_page": 253,
        "pdf_page": 473,
        "variants_note": "clean high-res scan on san_0570.pdf p.473; return evil with good ethic",
        "lines_dev": [
            "भलो भलाईअ, बुरो बुराईअ खे लहे,",
            "इहा रीति नियाइ जी, आदि तुरी आई,",
            "सामी समझी कंहिं सूरमे, ममता मिटाई,",
            "समता सफ़ाई, मन रखी मौजां करे।",
        ],
        "lines_roman": [
            "bhalo bhalāīa, buro burāīa khe lahe,",
            "ihā rīti niyāi jī, ādi turī āī,",
            "sāmī samujhī kaṁhiṁ sūrame, mamatā miṭāī,",
            "samatā safāī, mana rakhī maujāṁ kare.",
        ],
        "hi": [
            "भला इंसान अपनी भलाई को पाता है और बुरा इंसान अपनी बुराई का फल भोगता है,",
            "न्याय की यही अटल रीति आदि काल से चली आ रही है;",
            "सामी कहते हैं, किसी शूरवीर ने इसे समझकर मन से ममता मिटा दी—",
            "और समता की सफ़ाई हृदय में रखकर सदा निश्चिंत मौज करता है!",
        ],
        "en": [
            "Good meets goodness and harm reaps its own harm—",
            "That steady law of justice has rolled on since the dawn of time;",
            "Grasping it, some brave soul wipes clinging clean out, says Saami—",
            "Keeping crisp evenness inside to live in joyful ease!",
        ],
        "poetic_hi": (
            "भला भलाई पाता है, बुरे को मिले बुराई,\n"
            "न्याय की यह रीत सदा, आदि से चली आई;\n"
            "शूरमा समझ ममता मिटा, सामी धरे विवेक—\n"
            "समता सफ़ाई मन रख, मौज करे हर एक!"
        ),
        "poetic_en": (
            "Goodness collects its own reward, and spite reaps bitter fruit;\n"
            "That plain old law of justice holds unshaken to the root.\n"
            "A bold heart sees it, clears out pride, keeps crystal evenness—\n"
            "And moves in easy gladness through each day without distress."
        ),
        "explanation_hi": "कर्म-न्याय पर अटूट विश्वास रखकर ममता त्यागने से हृदय सम और आनंदमय रहता है।",
        "explanation_en": "Trusting karma's even law frees the brave heart to dwell clean and joyful.",
    },
    {
        "uid": "saami_upadesh_be_022",
        "sloka_num": 94,
        "orig_sloka_num": 22,
        "sub_section": "Upadesh (Be)",
        "book_page": 254,
        "pdf_page": 474,
        "variants_note": "clean high-res scan on san_0570.pdf p.474",
        "lines_dev": [
            "राम मिलण जी रीति, कामिलु ॾसे किरपा सां,",
            "जंहिंजो रूपु न रंगु को, नको नाउ न नीति,",
            "सामी सुरति निरति खे, जग कों जाॻी जीत,",
            "रखी ब्रह्म परतीति, अथे ॾिसु आकास में।",
        ],
        "lines_roman": [
            "rāma milaṇa jī rīti, kāmilu ɗase kirapā sāṁ,",
            "jaṁhiṁjo rūpu n raṁgu ko, nako nāu n nīti,",
            "sāmī surati nirati khe, jaga koṁ jāɠī jīta,",
            "rakhī brahma paratīti, athe ɗisu ākāsa meṁ.",
        ],
        "hi": [
            "राम से मिलने की सच्ची रीति कोई पूर्ण गुरु ही अपनी कृपा से दिखलाता है,",
            "उसका न कोई रूप है न रंग, न कोई नाम है न कोई बँधी हुई रीत;",
            "सामी कहते हैं, अपनी सुरति और निरति को जगत से जगाकर विजयी बना—",
            "और ब्रह्म पर दृढ़ प्रतीति रखकर उसे खुले आकाश की तरह सर्वत्र देख!",
        ],
        "en": [
            "A perfected guide shows by grace the real knack of meeting Ram,",
            "Who bears no form, no color, no narrow name or custom;",
            "Wake attention and focus clear past the world to win, says Saami—",
            "Holding steady trust in Brahman, see Him wide as open sky!",
        ],
        "poetic_hi": (
            "राम-मिलन की रीति वह, कामिल कृपा दिखाय,\n"
            "रूप-रंग-नाम न नीति कोई, न सीमा बाँध जाय;\n"
            "सुरति-निरति जग से जगा, सामी जीते बाट—\n"
            "ब्रह्म-प्रतीति धार ले, लख आकाश विशाल!"
        ),
        "poetic_en": (
            "Only a finished master shows by grace the road to Ram,\n"
            "Unboxed by shade or outline, unpinned by code or psalm.\n"
            "Wake focus past the crowded world to claim the quiet prize—\n"
            "Trust Brahman whole and greet Him spread like wide untroubled skies."
        ),
        "explanation_hi": "अरूप, अनामी राम से मिलन गुरु-कृपा से सुरति-निरति को अंतर्मुखी करने पर सहज आकाशवत् अनुभव होता है।",
        "explanation_en": "Grace turns focus past forms and rules toward Ram, spotless and vast as sky.",
    },
    {
        "uid": "saami_upadesh_be_023",
        "sloka_num": 95,
        "orig_sloka_num": 23,
        "sub_section": "Upadesh (Be)",
        "book_page": 254,
        "pdf_page": 474,
        "variants_note": "clean high-res scan on san_0570.pdf p.474; four virtues of a saint",
        "lines_dev": [
            "समु, संतोखु, विचारु, चउथो संगु साधूअ जो,",
            "कटे सभु कलपना, लखाई सुखु सारु,",
            "इअं चवनि अनीत मति, पाणी पदु अपारु,",
            "भटीअ ते हसवारु, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "samu, saṁtokhu, vicāru, cautho saṁgu sādhūa jo,",
            "kaṭe sabhu kalapanā, lakhāī sukhu sāru,",
            "iaṁ cavani anīta mati, pāṇī padu apāru,",
            "bhaṭīa te hasavāru, sadā rahe sāmī cae.",
        ],
        "hi": [
            "समता, संतोष, विवेक-विचार और चौथा साधुजनों का संग—",
            "ये चारों सारी कल्पनाएँ काटकर सच्चा सार-सुख दिखला देते हैं;",
            "अखंड मति वाले ज्ञानी यही कहते हैं कि इस असीम पद को पाकर—",
            "साधक सदा ऊँचे रण-टीले पर अडिग सवार बना रहता है, सामी कहते हैं!",
        ],
        "en": [
            "Equanimity, contentment, reflection, and fourth, saintly company—",
            "These four trim every fantasy down and bare essential peace;",
            "Undivided sages proclaim that winning that boundless station—",
            "Keeps the seeker riding steady on the high ridge forever, says Saami!",
        ],
        "poetic_hi": (
            "सम, संतोष, विचार और, चौथो साधु-संग,\n"
            "कलप काट सार सुख दिखा, मेटे मन-भंग;\n"
            "अखंड-मति यों ही कहें, पावे पद अपार—\n"
            "ऊँचे टीले अडिग रहे, सामी सदा सवार!"
        ),
        "poetic_en": (
            "Calm balance, quiet plenty, clear thought, and saintly friends:\n"
            "Those four cut fantasy away where hollow striving ends.\n"
            "Undivided sages witness straight to winning boundless space—\n"
            "Keeping the rider high and firm inside eternal grace."
        ),
        "explanation_hi": "सम, संतोष, विचार और सत्संग वे चार आधार स्तंभ हैं जो कल्पित दुखों से ऊपर उठाकर स्थिरता देते हैं।",
        "explanation_en": "Evenness, contentment, inquiry, and saints are the four pillars that steady the rider above illusion.",
    },
    {
        "uid": "saami_upadesh_be_024",
        "sloka_num": 96,
        "orig_sloka_num": 24,
        "sub_section": "Upadesh (Be)",
        "book_page": 254,
        "pdf_page": 474,
        "variants_note": "clean high-res scan on san_0570.pdf p.474",
        "lines_dev": [
            "दोसत जो डेरो, सुञ रसणि जी विच में,",
            "पहुचणु ब्रह्म प्रतीति रे, आहे औखेरो,",
            "परचे पिरांदिन सां, लहु पको पेरो,",
            "भगवानु भेरो, सफलो करे सामी चए।",
        ],
        "lines_roman": [
            "dosata jo ḍero, suña rasaṇi jī vica meṁ,",
            "pahucaṇu brahma pratīti re, āhe aukhero,",
            "parace pirāṁdina sāṁ, lahu pako pero,",
            "bhagavānu bhero, saphalo kare sāmī cae.",
        ],
        "hi": [
            "प्रियतम का सच्चा डेरा उस शून्य-रस के भीतर स्थित है,",
            "ब्रह्म-प्रतीति के बिना वहाँ पहुँचना अत्यंत कठिन है;",
            "आत्मविश्वास से उस परमात्म-साक्षी का परिचय पाकर पक्का पग जमा ले—",
            "तो, सामी कहते हैं, भगवान स्वयं मिलन-बेला को सफल कर देंगे!",
        ],
        "en": [
            "The Beloved pitches His camp inside that silent savor;",
            "Without deep trust in Brahman, reaching there proves steep;",
            "Make friends with the inner witnesses and plant one steady footprint—",
            "And God Himself crowns the crossing with success, says Saami!",
        ],
        "poetic_hi": (
            "दोस्त का डेरा बसा, शून्य-रस के माहिं,\n"
            "ब्रह्म-प्रतीति बिना वहाँ, पहुँचना सहज नाहिं;\n"
            "परिचय से पक्का पग धर, संभले भीतर-द्वार—\n"
            "भगवान आप सफल करे, सामी खेवनहार!"
        ),
        "poetic_en": (
            "The Friend sets up His quiet tent inside that empty taste;\n"
            "Without firm trust in Brahman, efforts slip away in haste.\n"
            "Plant one sure footprint side-by-side with those who truly know—\n"
            "And God Himself brings fruit to every seed you chose to sow."
        ),
        "explanation_hi": "शून्य-रस में बसे प्रियतम तक ब्रह्म-प्रतीति और पक्के चरणों से ही पहुँचा जाता है; ईश्वर स्वयं सफल करता है।",
        "explanation_en": "Steady footing and trust in Brahman make God Himself bring the journey home.",
    },
    {
        "uid": "saami_upadesh_be_025",
        "sloka_num": 97,
        "orig_sloka_num": 25,
        "sub_section": "Upadesh (Be)",
        "book_page": 255,
        "pdf_page": 475,
        "variants_note": "clean scan on san_0570.pdf p.475; footnote 1 glosses त्यागी/विरक्त",
        "lines_dev": [
            "नकी थीअ विरकतु, नकी खपु गिरसति में,",
            "मिली वञु महबूब सां, सामी चए मुतकतु,",
            "मोटी ईंदअ कीनकी, अहड़ो हथ वक़तु,",
            "पोए रोअंदी रतु, अखिन मूं आजिज़ थी।",
        ],
        "lines_roman": [
            "nakī thīa virakatu, nakī khapu girasati meṁ,",
            "milī vañu mahabūba sāṁ, sāmī cae mutakatu,",
            "moṭī īṁdaa kīnakī, ahaṛo hatha vaqatu,",
            "poe roaṁdī ratu, akhina mūṁ ājiza thī.",
        ],
        "hi": [
            "न तो कोरा वैरागी बन और न ही गृहस्थी में खपकर नष्ट हो जा,",
            "सामी कहते हैं, दोनों से मुक्त होकर सीधे अपने प्रियतम से मिल जा;",
            "यह जो हाथ आया सुंदर समय है वह फिर लौटकर नहीं आने वाला—",
            "वरना बाद में बेबस होकर आँखों से ख़ून के आँसू रोते रहोगे!",
        ],
        "en": [
            "Neither pose as a monk nor burn yourself out in household grind;",
            "Step clear of both extremes and go meet the Beloved, says Saami!",
            "This golden moment resting in your palm will never swing back—",
            "Or helpless later, your eyes will shed plain tears of blood!",
        ],
        "poetic_hi": (
            "न वैरागी बन कोरा, न गृहस्थ में खप जाय,\n"
            "सामी मुक्त हो मिल जा, महबूब पास सुभाय;\n"
            "हाथ लगा यह वक़्त फिर, लौट न आवे आन—\n"
            "पीछे आजिज़ रोओगे, रत्त-अश्रु अजान!"
        ),
        "poetic_en": (
            "Skip stiff monk-postures, skip burning dry inside household chores;\n"
            "Walk clear and meet the Beloved right outside both narrow doors.\n"
            "This rare hour resting in your grip won't ever knock again—\n"
            "Before you weep red tears too late, wake up right now and mend."
        ),
        "explanation_hi": "त्याग या गृहस्थ के बाहरी चौखटों से ऊपर उठ इस वर्तमान अवसर में मुक्त मिलन साधना ही सार है।",
        "explanation_en": "Skip both monastic pride and domestic burnout; seize this hour to meet the Beloved.",
    },
    {
        "uid": "saami_upadesh_be_026",
        "sloka_num": 98,
        "orig_sloka_num": 26,
        "sub_section": "Upadesh (Be)",
        "book_page": 255,
        "pdf_page": 475,
        "variants_note": "clean high-res scan on san_0570.pdf p.475; Qazi reciting Quran vs meeting Beloved",
        "lines_dev": [
            "पढ़े क़ुरानु किताबु, क़ाज़ी कोह क़िस्सा करें,",
            "मिली वञु महबूब सां, छॾी ज़ोरु जवाबु,",
            "मतां अची औचती, करेई कालु कबाबु,",
            "थींदु पोए ख़राबु, सिजु लथे सामी चए।",
        ],
        "lines_roman": [
            "paṛhe qurānu kitābu, qāzī koha qissā kareṁ,",
            "milī vañu mahabūba sāṁ, chaɗī zoru javābu,",
            "matāṁ acī aucatī, kareī kālu kabābu,",
            "thīṁdu poe ḵẖarābu, siju lathe sāmī cae.",
        ],
        "hi": [
            "हे क़ाज़ी! क़ुरआन और किताबें पढ़-पढ़कर तू कोरे क़िस्से क्यों सुनाता फिरता है?",
            "सारे ज़बरदस्त तर्क और जवाब छोड़ और अभी प्रियतम से मिल जा;",
            "ऐसा न हो कि काल अचानक आ टपके और तुझे कबाब की तरह भून डाले—",
            "सामी कहते हैं, सूरज ढलने के बाद फिर सिर्फ़ पछतावा और ख़राबी ही हाथ लगती है!",
        ],
        "en": [
            "O Qazi, reading Quran and texts, why keep spinning long stories?",
            "Drop sharp retorts and clever answers—go meet the Beloved!",
            "Before Death drops in suddenly and roasts you like a skewer—",
            "Once the sun sinks low, only ruin waits behind, says Saami!",
        ],
        "poetic_hi": (
            "पढ़ क़ुरआन किताब सब, क़ाज़ी क़िस्से छोड़,\n"
            "ज़ोर-जवाब तज मिल अभी, महबूब नाता जोड़;\n"
            "काल अचानक आयके, भून न दे कबाब—\n"
            "सामी सूरज ढल गए, सब हो जाएगा ख़राब!"
        ),
        "poetic_en": (
            "Qazi, quit reading thick books just to spin debating tales;\n"
            "Drop slick comebacks and meet the Friend before daylight pales.\n"
            "Lest Death drop in unannounced and roast your plans on spit—\n"
            "Once the bright sun tumbles down, regret is all that's lit."
        ),
        "explanation_hi": "ग्रंथों की बहसबाज़ी छोड़कर सूर्यास्त (अंतकाल) से पहले प्रियतम से मिल लेना ही सच्ची समझ है।",
        "explanation_en": "Trading sharp courtroom answers for direct love beats Death to sunset.",
    },
    {
        "uid": "saami_upadesh_be_027",
        "sloka_num": 99,
        "orig_sloka_num": 27,
        "sub_section": "Upadesh (Be)",
        "book_page": 255,
        "pdf_page": 475,
        "variants_note": "clean high-res scan on san_0570.pdf p.475",
        "lines_dev": [
            "परे कों परे, महिमा माणुक देहि जी,",
            "साख ॾिनी सामी चए, संतनि सही करे,",
            "जिनि पीतो पियालो प्रेम जो, पूरणु पाकु भरे,",
            "वेना धियानु धरे, निरमलु नाराइण जो।",
        ],
        "lines_roman": [
            "pare koṁ pare, mahimā māṇuka dehi jī,",
            "sākha ɗinī sāmī cae, saṁtani sahī kare,",
            "jini pīto piyālo prema jo, pūraṇu pāku bhare,",
            "venā dhiyānu dhare, niramalu nārāiṇa jo.",
        ],
        "hi": [
            "इस अमूल्य मनुष्य-देह की महिमा सबसे ऊँची और परे से भी परे है,",
            "सामी कहते हैं, सच्चे संतों ने छानबीन कर ठीक यही साखी दी है;",
            "जिन्होंने पवित्र और लबालब भरा प्रेम का प्याला पी लिया—",
            "वे निर्मल नारायण के ध्यान में लीन होकर परम धाम चले गए!",
        ],
        "en": [
            "Higher than the highest stands the dignity of this human frame;",
            "Saints tested that truth cleanly and bore witness, says Saami;",
            "Those who drank the pure, brimful goblet of love—",
            "Walked away absorbed in spotless meditation on Narayan!",
        ],
        "poetic_hi": (
            "परे से भी परे बड़ी, मानुक देह की शान,\n"
            "सामी संत सही कहें, साखी परम-प्रमाण;\n"
            "प्रेम-प्याला पी चुके, पाक पूरण भरपूर—\n"
            "नारायण निर्मल ध्यान में, चले अमर सुख-सूर!"
        ),
        "poetic_en": (
            "Past every lofty height stands this bright human body's worth;\n"
            "True saints checked deep and testified across the breathing earth.\n"
            "Drinking the spotless, brimming cup poured out from living love—\n"
            "They drifted home in clean Narayan-stillness clear above."
        ),
        "explanation_hi": "मनुष्य देह की महिमा अपार है; इसी में प्रेम-अमृत पीकर निर्मल नारायण-ध्यान सिद्ध होता है।",
        "explanation_en": "This rare human form earns its crown by drinking love's full cup in Narayan-awareness.",
    },
    {
        "uid": "saami_upadesh_be_028",
        "sloka_num": 100,
        "orig_sloka_num": 28,
        "sub_section": "Upadesh (Be)",
        "book_page": 256,
        "pdf_page": 476,
        "variants_note": "clean scan on san_0570.pdf p.476; footnotes 1-2 gloss fence & flock of birds",
        "lines_dev": [
            "पांहिंजी पोख संभारि, बड़ाई बिहे ते चढ़ी,",
            "ॾेई वाड़ो विसाह जी, पाणी प्रेम पियार,",
            "किमिआ कानियाठीअ सां, कॾी कलपित झार,",
            "खटंदीन बेहद बार, सामी अनीत अन जी।",
        ],
        "lines_roman": [
            "pāṁhiṁjī pokha saṁbhāri, baṛāī bihe te caṛhī,",
            "ɗeī vāṛo visāha jī, pāṇī prema piyāra,",
            "kimiā kāniyāṭhīa sāṁ, kaɗī kalapita jhāra,",
            "khaṭaṁdīna behada bāra, sāmī anīta ana jī.",
        ],
        "hi": [
            "ऊँचे मचान पर चढ़कर अब अपनी आत्म-खेती की रखवाली कर,",
            "विश्वास की मजबूत बाड़ लगा और प्रेम-प्यार का स्वच्छ पानी सींच;",
            "साधना की छड़ी (गोफन) से कल्पना के पक्षियों का झुंड उड़ा भगा—",
            "सामी कहते हैं, तभी तू अखंड अमृत-अन्न की असीम फ़सल काट सकेगा!",
        ],
        "en": [
            "Climb the lookout scaffold and tend your own inner crop!",
            "Weave a strong hedge of trust and water rows with living love;",
            "Chase off flocks of fantasy with steady vigilance's stick—",
            "And you will reap a boundless harvest of unbroken grain, says Saami!",
        ],
        "poetic_hi": (
            "अपणी खेती सँभाल रे, मचान ऊँचे चढ़,\n"
            "विश्वास-बाड़ लगा ले, प्रेम-नीर सींच बढ़;\n"
            "कलपित पंछी उड़ा दे, ध्यान-डंडी थाम—\n"
            "बेहद अन्न काटे सामी, अखंड परम-आराम!"
        ),
        "poetic_en": (
            "Climb up the watch-tower now and guard the harvest of your chest;\n"
            "Fence tight with trust, water the beds with love's pure steady rest.\n"
            "Shoo flocks of daydream birds away with one sharp waking stick—\n"
            "And gather endless undivided grain, says Saami, ripe and thick."
        ),
        "explanation_hi": "आत्म-खेती रूपक: विश्वास की बाड़, प्रेम का पानी और कल्पना-पक्षियों को उड़ाने पर ही अखंड फ़सल मिलती है।",
        "explanation_en": "Fence with trust, irrigate with love, scare off daydream birds, and reap boundless grain.",
    },
    {
        "uid": "saami_upadesh_be_029",
        "sloka_num": 101,
        "orig_sloka_num": 29,
        "sub_section": "Upadesh (Be)",
        "book_page": 256,
        "pdf_page": 476,
        "variants_note": "CLOSES Upadesh Part 1 (`Alif #1-73` + `Be #1-29` = 101 slokas)! clean scan on p.476; footnote 3 glosses thorny sticks",
        "lines_dev": [
            "बोलणु औं बुझणु, समझ वराई सकणो,",
            "पंडितु ॼाणी पाणखे, सामी सिल न करणो,",
            "अथे ॾिसु अखिनि सां, परमेसरु पूरणु,",
            "अचणु औं वञणु, अथे कोन आकास में।",
        ],
        "lines_roman": [
            "bolaṇu auṁ bujhaṇu, samajha varāī sakaṇo,",
            "paṁḍitu ʝāṇī pāṇakhe, sāmī sila n karaṇo,",
            "athe ɗisu akhini sāṁ, paramesaru pūraṇu,",
            "acaṇu auṁ vañaṇu, athe kona ākāsa meṁ.",
        ],
        "hi": [
            "समझ के बिना केवल बोलना और समझना व्यर्थ और सूखा है,",
            "सामी कहते हैं, ख़ुद को पंडित मानकर अहंकार के काँटे मत बिछा;",
            "अपनी ही आँखों से यहीं पूर्ण परमेश्वर के प्रत्यक्ष दर्शन कर ले—",
            "क्योंकि आकाश में कभी कोई आना या जाना होता ही नहीं!",
        ],
        "en": [
            "Without insight, all talking and explaining ring dry and thin;",
            "Do not call yourself a pundit scattering thorny pride, says Saami;",
            "See the complete Supreme Lord right here with your own eyes—",
            "For open sky knows neither coming in nor going out!",
        ],
        "poetic_hi": (
            "बोलण-बुझण सब सूखा, समझ बिना निरास,\n"
            "पंडित मान काँटे न बुन, सामी तज बकवास;\n"
            "अपनी आँखन देख ले, पूरण प्रभु-प्रकाश—\n"
            "आना-जाना कुछ नहीं, निर्मल गगन-आकाश!"
        ),
        "poetic_en": (
            "Talk and nod ring hollow till real seeing strikes inside;\n"
            "Quit claiming pundit crowns that scatter thorns of noisy pride.\n"
            "Open your eyes and greet the whole Lord gleaming right in view—\n"
            "Sky knows no coming, going, birth, or fading out of you."
        ),
        "explanation_hi": "पांडित्य का घमंड छोड़कर प्रत्यक्ष दर्शन करने पर आकाशवत् निर्मल स्थिति प्राप्त होती है।",
        "explanation_en": "Drop scholarly thorns and see the whole Lord right here, untouched like sky.",
    },
]
