#!/usr/bin/env python3
"""Batch 5.10j: Ashiq (Alif) #121-122 + Ashiq (Be) #1-21 (san_0570.pdf pp.765-772, book pp.256-263, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
Sequential sloka_num: 205..227 (preserving orig_sloka_num: 121-122 Alif, 1-21 Be).
23 visually proofed slokas; highlights include God-given lover (Alif #122),
bangle on the wrist (Be #4), Creator in Creation (Be #10), kingship without an army (Be #11),
water in water (Be #15), and perpetual Holi (Be #19).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ashiq_alif_121",
        "sloka_num": 205,
        "orig_sloka_num": 121,
        "sub_section": "Ashiq (Alif)",
        "book_page": 256,
        "pdf_page": 765,
        "variants_note": "fn.1 rījhāī/rāzī karī (pleasing); Part 2 Ashiq (Alif) #121; 3-line sloka",
        "lines_dev": [
            "आशिकु कोठाए, ऐं सांगो रखे सिर जो,",
            "अजायबी अगि में, पाणु न पचाए,",
            "रीझी बिनाराई, तोखे पिरी कंदा कीएं पांहिंजो?",
        ],
        "lines_roman": [
            "āśiku koṭhāe, aiṁ sāṁgo rakhe sira jo,",
            "ajāyabī agi meṁ, pāṇu na pacāe,",
            "rījhī binārāī, tokhe pirī kaṁdā kīeṁ pāṁhiṁjo?",
        ],
        "hi": [
            "अपने आपको आशिक़ भी कहलाए और सिर की परवाह भी रखे—",
            "यदि प्रेम की इस अद्भुत अग्नि में अपने आपको पका न सके,",
            "तो भला प्रसन्न होकर प्रियतम तुझे अपना कैसे बनाएँगे?",
        ],
        "en": [
            "You call yourself a lover yet still fret over saving your head—",
            "Unwilling to roast yourself inside love's wondrous fire,",
            "How could the Beloved ever draw you close and call you His?",
        ],
        "poetic_hi": (
            "आशिक़ भी कहलाए और शीश की भी परवाह,\n"
            "अजब अगनि में आप को पका न सके आहा;\n"
            "ऐसे में रीझ के प्रीतम कैसे तुझे अपनाएं—\n"
            "बिन आहुति दिए भला कौन मिलन को पाएं।"
        ),
        "poetic_en": (
            "Calling yourself a lover while clinging tight to your head—\n"
            "Refusing to ripen inside love's strange red flame instead—\n"
            "How could the Beloved smile and claim you as His own?\n"
            "Whole love answers only what is wholly overthrown."
        ),
        "explanation_hi": "बिना अहं-समर्पण के आशिक़ कहलाने का दावा खोखला है; अग्नि में तपकर ही स्वीकृति मिलती है।",
        "explanation_en": "Claiming the lover's name without surrendering the head rings hollow before love's fire.",
    },
    {
        "uid": "saami_ashiq_alif_122",
        "sloka_num": 206,
        "orig_sloka_num": 122,
        "sub_section": "Ashiq (Alif)",
        "book_page": 256,
        "pdf_page": 765,
        "variants_note": "fn.2 ruju'āta/lāṛo (leaning/bending); Part 2 Ashiq (Alif) #122; closes Ashiq (Alif)!",
        "lines_dev": [
            "आशिकु अताई, कोड़िनि में को हिकड़ो,",
            "जंहिंखे लख अलख जी, अनिह में आई,",
            "करे न कतरु जेतरी, वरी वड़ाई,",
            "सामी सियाणी, रखी रजाअत हर सां।",
        ],
        "lines_roman": [
            "āśiku atāī, koṛini meṁ ko hikaṛo,",
            "jaṁhiṁkhe lakha alakha jī, aniha meṁ āī,",
            "kare na kataru jetarī, varī vaṛāī,",
            "sāmī siyāṇī, rakhī rajāata hara sāṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही ईश्वर-प्रदत्त (अताई) सच्चा आशिक़ होता है,",
            "जिसे उस असीम धाम में अलक्ष्य का प्रत्यक्ष बोध प्राप्त हो गया।",
            "वह ज़रा भी अहंकार या बड़प्पन का प्रदर्शन नहीं करता—",
            "सामी कहते हैं, वह समझदार सबसे स्नेह और विनम्र झुकाव रखता है।",
        ],
        "en": [
            "Out of ten million, rare is the God-taught lover,",
            "To whom insight of the Unseen came down out of the Boundless.",
            "Claiming not a shred of swagger or boasted stature—",
            "Wise inside, says Saami, he leans gently toward everyone.",
        ],
        "poetic_hi": (
            "करोड़ों में एक ही अताई आशिक़ होय,\n"
            "जिसे अनिह बीच अलख की परख मिल सोय;\n"
            "कण भर भी न करे अपनी झूठी बड़ाई—\n"
            "सामी सयाना सबसे रखे नेह-झुकाई।"
        ),
        "poetic_en": (
            "One among ten million stands gifted from the blue,\n"
            "Taught directly by the Unseen in insight clean and true.\n"
            "Not a crumb of arrogance inflates his modest walk—\n"
            "Leaning softly toward all beings, gentle in his talk."
        ),
        "explanation_hi": "'आशिकु अताई'—अलफ़ खंड का समापन नम्रता और सर्वजन-स्नेह को सच्चे ईश्वरीय वरदान की कसौटी बनाता है।",
        "explanation_en": "Closing Ashiq (Alif), true divine gifting shows up as zero boasting and warmth toward all.",
    },
    {
        "uid": "saami_ashiq_be_001",
        "sloka_num": 207,
        "orig_sloka_num": 1,
        "sub_section": "Ashiq (Be)",
        "book_page": 257,
        "pdf_page": 766,
        "variants_note": "Part 2 Ashiq (Be) #1; drums beating inside ecstasy",
        "lines_dev": [
            "अची अचानक, इश्कु जागाए जंहिंखे,",
            "तंहिंखे पहुंचाए पद में, लथी सां लत,",
            "सामी लथे न सरूप कों, पासे हिक पलक,",
            "वजनि ढोल दमक, तां भी मस्तु रहनि महराण में।",
        ],
        "lines_roman": [
            "acī acānaka, iśku jāgāe jaṁhiṁkhe,",
            "taṁhiṁkhe pahucāe pada meṁ, lathī sāṁ lata,",
            "sāmī lathe na sarūpa koṁ, pāse hika palaka,",
            "vajani ḍhola damaka, tāṁ bhī mastu rahani maharāṇa meṁ.",
        ],
        "hi": [
            "अचानक आकर प्रेम जिसे भीतर से जगा देता है,",
            "उसे वह झट से उस परम पद तक पहुँचा देता है जहाँ से लौटना नहीं होता।",
            "सामी कहते हैं, वह एक पल को भी अपने स्वरूप से इधर-उधर नहीं हटता—",
            "भले ही चारों ओर ढोल और दमामे बजें, फिर भी वह महासागर में मस्त रहता है।",
        ],
        "en": [
            "Whomever arriving love suddenly startles awake,",
            "It carries swiftly straight into the unmoving seat.",
            "Shifting not a blink away from Form, says Saami—",
            "Even while war-drums pound around, he stays rapt in the sea.",
        ],
        "poetic_hi": (
            "अचानक आ इश्क़ जिसे भीतर से दे जगाय,\n"
            "एक झटके में उसे परम पद तक दे पहुंचाय;\n"
            "सामी स्वरूप से एक पलक न होवे दूर—\n"
            "बजें ढोल-दमामे लाख, मस्त सागर भरपूर।"
        ),
        "poetic_en": (
            "Whoever love awakens in one sudden flashing spark,\n"
            "Is carried straight onto the seat past shifting storm and dark.\n"
            "Not a blink drifts off the Form wherever footsteps roam—\n"
            "Though loud drums thunder outside, the ocean stays his home."
        ),
        "explanation_hi": "'वजनि ढोल दमक'—बाहरी कोलाहल या उत्सव भी स्थिर प्रेमी की अंतरंग मस्ती को भंग नहीं कर पाते।",
        "explanation_en": "Not even thundering drums shake a soul securely awake inside the sea.",
    },
    {
        "uid": "saami_ashiq_be_002",
        "sloka_num": 208,
        "orig_sloka_num": 2,
        "sub_section": "Ashiq (Be)",
        "book_page": 257,
        "pdf_page": 766,
        "variants_note": "fn.1 gālhi (word), fn.2 sāthī (companion), fn.3 nazdīka/vejho (near); Part 2 Ashiq (Be) #2",
        "lines_dev": [
            "बेहद गाल्हि बारीक, आही इश्क अगम जी,",
            "कोड़िनि मूं कहिं हिकड़ी, तालिब कई तहकीक़,",
            "सहजी थियो सामी चए, जंहिंसां रूह रफ़ीक़,",
            "नैणनि कों नज़दीक, सुतह ॾिसी सुपरी।",
        ],
        "lines_roman": [
            "behada gālhi bārīka, āhī iśka agama jī,",
            "koṛini mūṁ kahiṁ hikaṛī, tāliba kaī tahakīqa,",
            "sahajī thiyo sāmī cae, jaṁhiṁsāṁ rūha raphīqa,",
            "naiṇani koṁ najadīka, sutaha ɗisī suparī.",
        ],
        "hi": [
            "अगम्य इश्क़ की बात अत्यंत सूक्ष्म और असीम है,",
            "करोड़ों में किसी एक सच्चे खोजी ने ही इसकी गहराई से जाँच-परख की है।",
            "सामी कहते हैं, वह सहज हो गया जिसकी आत्मा स्वयं प्रियतम की संगिनी बनी—",
            "और अपनी आँखों से भी समीप वह स्वतः ही सुंदर प्रियतम को देखता है।",
        ],
        "en": [
            "Fathomless and fine runs the secret of unreachable love,",
            "Probed thoroughly by scarce one seeker among ten million.",
            "Ease arrives, says Saami, when the spirit makes God its friend—",
            "Seeing the Beloved closer than the eyes themselves.",
        ],
        "poetic_hi": (
            "बेहद बात बारीक है अगम इश्क़ का भेद,\n"
            "करोड़ों में एक तालिब करे जांच अछेद;\n"
            "रूह जब रफ़ीक़ बनी सामी सहज सुभाय—\n"
            "नैनों से भी पास खुद सुंदर सुपिरी दिखाय।"
        ),
        "poetic_en": (
            "Subtle as a silken thread runs unreachable love's art,\n"
            "Tested thoroughly by scarce one in ten million hearts.\n"
            "When spirit names the Friend companion, calm arrives outright—\n"
            "Closer than the blinking eyes shines His unforced sight."
        ),
        "explanation_hi": "'रूह रफ़ीक़'—आत्मा जब स्वयं परमात्मा की सखा बन जाती है तो वह आँखों से भी निकट दिखता है।",
        "explanation_en": "Befriending the Beloved directly in spirit brings Him nearer than one's eyes.",
    },
    {
        "uid": "saami_ashiq_be_003",
        "sloka_num": 209,
        "orig_sloka_num": 3,
        "sub_section": "Ashiq (Be)",
        "book_page": 257,
        "pdf_page": 766,
        "variants_note": "Part 2 Ashiq (Be) #3",
        "lines_dev": [
            "आशिक अटक छॾी, हरदम रहनि हजूर में,",
            "वेना दरि दरवेश थी, अनिह कुटी अॾी,",
            "सामी किया सुपिरीन, सन्मुख पाण सॾी,",
            "चारई नैण गॾी, पीअनि पियारनि प्रेम रसु।",
        ],
        "lines_roman": [
            "āśika aṭaka chaɗī, haradama rahani hajūra meṁ,",
            "venā dari daraveśa thī, aniha kuṭī aɗī,",
            "sāmī kiyā supirīna, sanmukha pāṇa saɗī,",
            "cāraī naiṇa gaɗī, pīani piyārani prema rasu.",
        ],
        "hi": [
            "सारी बाधाएँ और संकोच छोड़कर आशिक़ हर पल प्रभु के सन्मुख रहते हैं,",
            "असीम प्रेम की कुटिया बनाकर वे दरवेश बनकर उसी के द्वार पर जा बैठे।",
            "सामी कहते हैं, सुंदर प्रियतम ने स्वयं उन्हें सामने बुला लिया—",
            "आँखें चार करके वे स्वयं प्रेम-रस पीते और दूसरों को भी पिलाते हैं।",
        ],
        "en": [
            "Dropping every hesitation, lovers stay in Presence always,",
            "Pitching a humble hut as dervishes right beside His door.",
            "The Lovely One Himself called them straight before His face—",
            "Locking eyes four ways, they drink and pass love's nectar round.",
        ],
        "poetic_hi": (
            "सब अटक छोड़ आशिक़ हरदम रहें हजूर,\n"
            "दरवेश बन द्वार पै अनिह कुटी भरपूर;\n"
            "सुपिरी ने खुद सन्मुख बुला लिया पास—\n"
            "नैन चार कर पिएं-पिलाएं प्रेम-रस ख़ास।"
        ),
        "poetic_en": (
            "Shedding hesitation, lovers linger right inside the hall,\n"
            "Setting up a dervish hut where boundless mercies fall.\n"
            "The Beloved called them straight in front of His own seat—\n"
            "Meeting eye to eye, they drink and share the nectar sweet."
        ),
        "explanation_hi": "'अनिह कुटी अॾी'—प्रभु के द्वार पर विनम्र कुटिया डालते ही वह स्वयं सामने बुलाकर प्रेम-रस पिलाता है।",
        "explanation_en": "Pitching a humble hut at His door invites the Beloved to call one right inside.",
    },
    {
        "uid": "saami_ashiq_be_004",
        "sloka_num": 210,
        "orig_sloka_num": 4,
        "sub_section": "Ashiq (Be)",
        "book_page": 258,
        "pdf_page": 767,
        "variants_note": "Part 2 Ashiq (Be) #4; bangle-on-wrist image",
        "lines_dev": [
            "अज़गैबी आयो, इश्कु रंगीलो इलाही,",
            "हणी चमाटो हिकड़ो, अखियूं तंहिं लायो,",
            "मिलाई महबूब सां, सामी समायो,",
            "अॾु वियो आयो, जीएं कंगणु कर जो।",
        ],
        "lines_roman": [
            "azagaibī āyo, iśku raṁgīlo ilāhī,",
            "haṇī camāṭo hikaṛo, akhiyūṁ taṁhiṁ lāyo,",
            "milāī mahabūba sāṁ, sāmī samāyo,",
            "aɗu viyo āyo, jīeṁ kaṁgaṇu kara jo.",
        ],
        "hi": [
            "अदृश्य लोक से वह रंगीला और ईश्वरीय इश्क़ अचानक चला आया,",
            "एक ही ज़ोरदार थप्पड़ मारकर उसने मेरी आँखें उसी पर लगा दीं।",
            "सामी कहते हैं, प्रियतम से मिलाकर उसने मुझे उसी में लीन कर दिया—",
            "सारी दूरी ऐसे मिट गई जैसे कलाई में पहना हुआ कंगन हाथ से ही जुड़ा रहता है।",
        ],
        "en": [
            "Out of the unseen arrived God's vivid, joyful love,",
            "Landing one swift slap that turned my eyes straight onto Him.",
            "Blending me into the Beloved, says Saami, seamlessly—",
            "As close and plain as a silver bangle resting on the wrist.",
        ],
        "poetic_hi": (
            "अदृश्य से आ गया रंगीला प्रभु का प्यार,\n"
            "एक ही थप्पड़ मारकर दी दृष्टि निज द्वार;\n"
            "मिलाकर महबूब संग सामी हुआ एकरूप—\n"
            "अंतर मिटा ज्यों कंगन हाथ संग अनूप।"
        ),
        "poetic_en": (
            "From the unseen poured divine love bright with vivid hue,\n"
            "One crisp slap spun both my eyes straight toward what stands true.\n"
            "Fusing neatly with the Friend, no stray space stayed behind—\n"
            "Plain as the bangle clasped upon the wrist it binds."
        ),
        "explanation_hi": "'जीएं कंगणु कर जो'—कलाई और कंगन की तरह ईश्वर की निकटता स्पष्ट और प्रत्यक्ष होती है।",
        "explanation_en": "Like a bangle on the wrist, divine nearness is plain, tangible, and never far.",
    },
    {
        "uid": "saami_ashiq_be_005",
        "sloka_num": 211,
        "orig_sloka_num": 5,
        "sub_section": "Ashiq (Be)",
        "book_page": 258,
        "pdf_page": 767,
        "variants_note": "Part 2 Ashiq (Be) #5",
        "lines_dev": [
            "कनी जो केतो, सामी बानीन ता सही,",
            "को आशिकु चड़हियो अच ते, मोड़ी मन रेतो,",
            "पियालो प्रेम अगम जो, परची जंहिं पीतो,",
            "जाॻी जगु जितो, ॾिसी अनिह आत्मा।",
        ],
        "lines_roman": [
            "kanī jo keto, sāmī bānīna tā sahī,",
            "ko āśiku caṛhiyo aca te, moṛī mana reto,",
            "piyālo prema agama jo, paracī jaṁhiṁ pīto,",
            "jāɠī jagu jito, ɗisī aniha ātamā.",
        ],
        "hi": [
            "सामी कहते हैं, संतों की सुनी हुई बातों का मर्म तो हर कोई बता देता है,",
            "पर कोई बिरला आशिक़ ही मन की दिशा मोड़कर उच्च शिखर पर चढ़ा।",
            "जिसने परखकर अगम्य प्रेम का प्याला पी लिया,",
            "उसने असीम आत्मा को देखकर जागते हुए पूरे जगत को जीत लिया।",
        ],
        "en": [
            "Plenty repeat what their ears once heard, says Saami,",
            "Yet rare is the lover turning the mind back up the peak.",
            "Whoever tasted the cup of unreachable love firsthand—",
            "Woke to behold the boundless Self and conquered all the world.",
        ],
        "poetic_hi": (
            "सुनी हुई बात सब कोई कहें बखान,\n"
            "बिरला आशिक़ मन मोड़ चढ़ा शिखर महान;\n"
            "अगम प्रेम-प्याला परखकर जिसने लिया पी—\n"
            "जागकर देखा अनिह आत्म जग जीता सभी।"
        ),
        "poetic_en": (
            "Crowds echo back whatever bright phrases brush the ear,\n"
            "Few steer the stubborn mind straight up the summit clear.\n"
            "Once tasting unreachable love's deep cup firsthand—\n"
            "Waking inside the boundless Self outlasts the whole wide land."
        ),
        "explanation_hi": "सुनी बातों के विपरीत प्रत्यक्ष प्रेम-पान ही मन को मोड़कर जगत पर सच्ची विजय दिलाता है।",
        "explanation_en": "Direct tasting outweighs hearsay, conquering the world from inside.",
    },
    {
        "uid": "saami_ashiq_be_006",
        "sloka_num": 212,
        "orig_sloka_num": 6,
        "sub_section": "Ashiq (Be)",
        "book_page": 258,
        "pdf_page": 767,
        "variants_note": "Part 2 Ashiq (Be) #6",
        "lines_dev": [
            "करे मुंहुं झको, आशिकु चड़हियो चित्त ते,",
            "जंहिंखे ॾिनो सतगुरूअ, वसी राज़ टिको,",
            "सूरज जान संसार में, रहे कीन लिको,",
            "सुंदरु सालु सिको, सामी चए सभु ग़लहीन।",
        ],
        "lines_roman": [
            "kare muṁhuṁ jhako, āśiku caṛhiyo citta te,",
            "jaṁhiṁkhe ɗino satagurūa, vasī rāja ṭiko,",
            "sūraja jāna saṁsāra meṁ, rahe kīna liko,",
            "suṁdaru sālu siko, sāmī cae sabhu galhīna.",
        ],
        "hi": [
            "मन की संकोच-झिझक उतारकर आशिक़ चित्त के शिखर पर जा चढ़ा,",
            "जिसे सतगुरु ने अपने भीतर बसे गुप्त राज्य का राजतिलक दे दिया।",
            "संसार में वह सूर्य की भाँति कभी छिपकर नहीं रहता—",
            "सामी कहते हैं, हर बात में उसका प्रेम-मार्ग सुंदर और उज्ज्वल रहता है।",
        ],
        "en": [
            "Shedding hesitation from his face, the lover scaled the mind,",
            "Marked with the royal crown of the secret realm by his Guru.",
            "Like the sun across the earth, he never stays concealed—",
            "Every word and turn, says Saami, shines graceful with love.",
        ],
        "poetic_hi": (
            "झिझक उतार आशिक़ चढ़ा ऊँचे चित्त-पार,\n"
            "सतगुरु दे गए राज़-तिलक भीतर का अधिकार;\n"
            "सूरज-सा जग में न छुप सके किसी आड़—\n"
            "सामी हर बात में प्रेम की सुंदर छवि बाड़।"
        ),
        "poetic_en": (
            "Brushing timid shyness aside, he climbed past ordinary thought,\n"
            "Crowned by the Guru's secret mark inside what grace had brought.\n"
            "Bright as the midday sun, impossible to hide away—\n"
            "Every deed and breath shines lovely down the living day."
        ),
        "explanation_hi": "सतगुरु के राजतिलक के बाद प्रेमी का आचरण सूर्य की भाँति स्वतः प्रकाशित हो उठता है।",
        "explanation_en": "Once crowned by the Guru's secret mark, a lover's grace shines unmistakable as sun.",
    },
    {
        "uid": "saami_ashiq_be_007",
        "sloka_num": 213,
        "orig_sloka_num": 7,
        "sub_section": "Ashiq (Be)",
        "book_page": 259,
        "pdf_page": 768,
        "variants_note": "Part 2 Ashiq (Be) #7",
        "lines_dev": [
            "कातीअ घुटी काती, तीएं इश्कु अल्लाह जो,",
            "विरही वियो रमज़ सां, भाकोड़ा पाती,",
            "सोधी कियाईं सुध मनु, छल वल छॾाई,",
            "पद में पहुचाई, समाणो सामी चए।",
        ],
        "lines_roman": [
            "kātīa ghuṭī kātī, tīeṁ iśku allāha jo,",
            "virahī viyo ramaja sāṁ, bhākoṛā pātī,",
            "sodhī kiyāīṁ sudha manu, chala vala chaɗāī,",
            "pada meṁ pahucāī, samāṇo sāmī cae.",
        ],
        "hi": [
            "जैसे छुरी से बार-बार काटकर गलाया जाए, वैसा ही ईश्वर का इश्क़ है,",
            "रहस्यपूर्वक आकर उसने विरही को अपनी गोद में भर लिया।",
            "सारे छल-बल छुड़ाकर उसने मन को शुद्ध और निर्मल कर दिया—",
            "और परम पद में पहुँचाकर, सामी कहते हैं, अपने में समा लिया।",
        ],
        "en": [
            "Sharp as a carving blade works God's consuming love,",
            "Stepping in mysteriously to fold the lover in His arms.",
            "Clearing every trick and scheme, it scrubbed the mind clean—",
            "Lifting him to the highest seat to blend inside, says Saami.",
        ],
        "poetic_hi": (
            "छुरी की मार-सा कठिन अल्लाह का इश्क़ होय,\n"
            "रमज़ संग भर बाहों में विरही को ले गोय;\n"
            "छल-बल सब छुड़ाकर किया शुद्ध निज मन—\n"
            "परम पद पहुंचाकर सामी समा गया तन-मन।"
        ),
        "poetic_en": (
            "God's love carves deep like steady steel across the stubborn heart,\n"
            "Then pulls the longing traveler close where separation parts.\n"
            "Stripping every twisted trick until the mind runs clean—\n"
            "It settles him inside the seat, merged into the Unseen."
        ),
        "explanation_hi": "छुरी की चोट बाहर से कठोर लगती है, पर वास्तव में वह छल मिटाकर प्रभु की गोद में पहुँचाने की कृपा है।",
        "explanation_en": "Love's sharp blade trims away deceit to gather the seeker straight into God's arms.",
    },
    {
        "uid": "saami_ashiq_be_008",
        "sloka_num": 214,
        "orig_sloka_num": 8,
        "sub_section": "Ashiq (Be)",
        "book_page": 259,
        "pdf_page": 768,
        "variants_note": "Part 2 Ashiq (Be) #8",
        "lines_dev": [
            "करी ऐनि एतबारु, आशिक चड़हिया अच ते,",
            "कटी सभु कलहट जो, भेदु भरमु अहंकारु,",
            "पची पोचिंता री, पीअनि पियालो सारु,",
            "अंदर बाहर यारु, सुतह ॾिसनि सामी चए।",
        ],
        "lines_roman": [
            "karī aini etabāru, āśika caṛhiyā aca te,",
            "kaṭī sabhu kalahaṭa jo, bhedu bharamu ahaṁkāru,",
            "pacī pociṁtā rī, pīani piyālo sāru,",
            "aṁdara bāhara yāru, sutaha ɗisani sāmī cae.",
        ],
        "hi": [
            "प्रत्यक्ष विश्वास रखकर आशिक़ सर्वोच्च शिखर पर चढ़ गए,",
            "कलह और क्लेश की जड़—भेद, भ्रम और अहंकार—सब काट डाले।",
            "व्यर्थ चिंता के बिना पचकर वे सार-तत्व का प्याला पीते हैं—",
            "सामी कहते हैं, भीतर और बाहर उन्हें स्वतः अपना यार दिखता है।",
        ],
        "en": [
            "Holding direct trust, lovers scaled the summit high,",
            "Slicing off the tangled root of split, doubt, and pride.",
            "Ripened free of nagging care, they sip essence's cup—",
            "Inside and out, says Saami, the Friend shines unforced.",
        ],
        "poetic_hi": (
            "सच्चा विश्वास धर आशिक़ चढ़े अचल-द्वार,\n"
            "काटे सब कलह-जड़ भेद-भ्रम-अहंकार;\n"
            "चिंता बिन पचकर पिएं सार-प्याला भरपूर—\n"
            "भीतर-बाहर यार दिखे सहज सामी नूर।"
        ),
        "poetic_en": (
            "Grounded firm in direct trust, they claimed the upper height,\n"
            "Cutting roots of split, illusion, and proud vanity from sight.\n"
            "Mellow past anxiety, they drink the cup of core—\n"
            "Seeing the Friend both in and out, says Saami, evermore."
        ),
        "explanation_hi": "भेद, भ्रम और अहंकार कटते ही बिना प्रयास के भीतर-बाहर यार ही यार दिखता है।",
        "explanation_en": "Pruning split, doubt, and pride unveils the Friend spontaneously everywhere.",
    },
    {
        "uid": "saami_ashiq_be_009",
        "sloka_num": 215,
        "orig_sloka_num": 9,
        "sub_section": "Ashiq (Be)",
        "book_page": 259,
        "pdf_page": 768,
        "variants_note": "fn.1 chala-vala (māyā kāṁ ājā = free of Maya); Part 2 Ashiq (Be) #9",
        "lines_dev": [
            "करी इश्कु अगुवा, आशिक चाड़हिया अच ते,",
            "सटियाऊं समरथ थी, परचिंता जी पंद,",
            "पवनि कीन पलिन जान, ॾेही बाछी दंद,",
            "सदा अबेदु अखंड, सामी रहनि सुभाव में।",
        ],
        "lines_roman": [
            "karī iśku aguvā, āśika cāṛhiyā aca te,",
            "saṭiyāūṁ samaratha thī, paraciṁtā jī paṁda,",
            "pavani kīna palina jāna, ɗehī bāchī daṁda,",
            "sadā abedu akhaṁḍa, sāmī rahani subhāva meṁ.",
        ],
        "hi": [
            "इश्क़ को अपना अगुआ बनाकर आशिक़ ऊँचे शिखर पर पहुँच गए,",
            "समर्थ होकर उन्होंने पराई चिंता की भारी गठरी फेंक दी।",
            "मायावी प्रपंच के बंधन में वे पल भर को भी नहीं फँसते—",
            "सामी कहते हैं, सदैव अद्वैत और अखंड होकर अपने सहज स्वभाव में रहते हैं।",
        ],
        "en": [
            "Putting love ahead as guide, lovers climbed the lofty crest,",
            "Strong enough to cast aside the heavy bundle of worry.",
            "Never tumbling even a blink into Maya's cunning traps—",
            "Forever seamless and whole, says Saami, in their native poise.",
        ],
        "poetic_hi": (
            "इश्क़ अगुआ बनाकर चढ़े आशिक़ उस पार,\n"
            "समर्थ बन फेंक दिया पर-चिंता का भार;\n"
            "माया-छल में पल भर न गिरें कभी निराश—\n"
            "सामी अखंड-अबेद रहें निज सहज प्रकाश।"
        ),
        "poetic_en": (
            "Setting love out front to lead, they scaled the quiet height,\n"
            "Tossing heavy worry off with steady inward might.\n"
            "Never tripping in Maya's tricks or fleeting shadow-play—\n"
            "Seamless and whole inside their poise, they walk the simple way."
        ),
        "explanation_hi": "'अबेदु अखंड सुभाव'—पराई चिंता छोड़ते ही अद्वैत स्वभाव बिना किसी बनावट के सहज टिक जाता है।",
        "explanation_en": "Dropping anxious clutter leaves the seamless nature effortlessly intact.",
    },
    {
        "uid": "saami_ashiq_be_010",
        "sloka_num": 216,
        "orig_sloka_num": 10,
        "sub_section": "Ashiq (Be)",
        "book_page": 260,
        "pdf_page": 769,
        "variants_note": "Part 2 Ashiq (Be) #10; Creator in Creation",
        "lines_dev": [
            "खलक में खालिकु, खालिक वसे खलक में,",
            "साख ॾेई सामी चए, अनिइती आशिकु,",
            "ॾिनो जंहिं आकास जान, हिरदे सोधी हिकु,",
            "मेटी गैर फरकु, माणे मौज महत जी।",
        ],
        "lines_roman": [
            "khalaka meṁ khāliku, khālika vase khalaka meṁ,",
            "sākha ɗeī sāmī cae, aniitī āśiku,",
            "ɗino jaṁhiṁ ākāsa jāna, hirade sodhī hiku,",
            "meṭī gaira pharaku, māṇe mauja mahata jī.",
        ],
        "hi": [
            "सृष्टि में सृष्टिकर्ता है और सृष्टिकर्ता ही पूरी सृष्टि में बसा हुआ है—",
            "सामी कहते हैं, कोई अनोखा आशिक़ ही इसकी साक्षी देता है।",
            "हृदय को शुद्ध करके जिसने आकाश की भाँति एक ही तत्व देख लिया,",
            "वह पराएपन का भेद मिटाकर परम गरिमा की लहरें भोगता है।",
        ],
        "en": [
            "The Creator dwells inside creation, and creation inside the Creator—",
            "So testifies, says Saami, the rare and boundless lover.",
            "Cleansing his heart to see One wide and plain as open sky—",
            "Erasing strangeness, he rides the great wave of majesty.",
        ],
        "poetic_hi": (
            "ख़ल्क़ में ख़ालिक़ रहे, ख़ालिक़ बसे ख़ल्क़ मांह,\n"
            "सामी अनोखे आशिक़ की यही सच्ची साख जहां;\n"
            "शुद्ध हृदय आकाश-सम एक ही देखा आज—\n"
            "गैर-भेद सब मिट गया भोगा अमित समाज।"
        ),
        "poetic_en": (
            "Creator shines inside creation, creation lives in Him—\n"
            "A witness rare lovers hold bright along life's rim.\n"
            "Scrubbing the heart until One spans wide as open sky—\n"
            "Strangeness fades inside the wave of majesty on high."
        ),
        "explanation_hi": "'खलक में खालिकु'—समस्त भेदभाव मिटाने वाला यह अद्वैत मंत्र सामी की आस्था का हृदय है।",
        "explanation_en": "Seeing Creator and creation interwoven erases the very notion of a stranger.",
    },
    {
        "uid": "saami_ashiq_be_011",
        "sloka_num": 217,
        "orig_sloka_num": 11,
        "sub_section": "Ashiq (Be)",
        "book_page": 260,
        "pdf_page": 769,
        "variants_note": "Part 2 Ashiq (Be) #11; kingship without an army",
        "lines_dev": [
            "ठाकर ठग नाहि, बेहद बाज़ी रंग भरी,",
            "सामी मोही विसु सभु, फाही मंझि फाही,",
            "रही अलेपु आकास जान, को आशिकु आचाही,",
            "पूरणु पातिशाही, करे फुरनी फौज री।",
        ],
        "lines_roman": [
            "ṭhākara ṭhaga nāhi, behada bājī raṁga bharī,",
            "sāmī mohī visu sabhu, phāhī maṁjhi phāhī,",
            "rahī alepu ākāsa jāna, ko āśiku ācāhī,",
            "pūraṇu pātiśāhī, kare phuranī phauja rī.",
        ],
        "hi": [
            "भगवान कोई ठग नहीं है, उसकी यह रंग-बिरंगी असीम बाज़ी तो एक लीला है,",
            "सामी कहते हैं, मोह का विष ही संसार को फंदे पर फंदे में जकड़ता है।",
            "कोई निष्काम आशिक़ ही आकाश की भाँति निर्लेप रहकर,",
            "बिना किसी सेना या व्यर्थ फुरना के पूर्ण बादशाही भोगता है।",
        ],
        "en": [
            "The Lord is no swindler—only a vivid, boundless play,",
            "It is clinging's venom, says Saami, that coils snare on snare.",
            "Only a desireless lover stays unstained like open sky—",
            "Ruling a whole kingdom without an army or restless noise.",
        ],
        "poetic_hi": (
            "ठाकर ठग नहीं कोई यह तो असीम खेल-रंग,\n"
            "सामी मोह-विष फँसाए फंदे के ऊपर फंद;\n"
            "निष्काम आशिक़ अलिप्त रहे निर्मल आकाश समान—\n"
            "बिन फौज-फुरना भोगा पूरा बादशाही मान।"
        ),
        "poetic_en": (
            "God is no trickster—just a bright and shoreless theater show,\n"
            "Clinging's poison stacks up snares wherever passions blow.\n"
            "Only desireless love stays clean like cloudless summer air—\n"
            "Holding a kingdom whole without a spear or soldier there."
        ),
        "explanation_hi": "'पातिशाही फुरनी फौज री'—सच्ची बादशाही सेना की नहीं, निष्काम निर्लेप मन की होती है।",
        "explanation_en": "Desireless clarity reigns over an entire kingdom without a single soldier.",
    },
    {
        "uid": "saami_ashiq_be_012",
        "sloka_num": 218,
        "orig_sloka_num": 12,
        "sub_section": "Ashiq (Be)",
        "book_page": 260,
        "pdf_page": 769,
        "variants_note": "Part 2 Ashiq (Be) #12",
        "lines_dev": [
            "सूर वीर बली, सिठिया विया संसार मूं,",
            "जनी पांहिंजे ज़ोर सां, धरती सभु मली,",
            "सामी ॻाल्हि सही कई, आशिकनि असली,",
            "मेटी बुरी भली, मिलिया सार सरूप सां।",
        ],
        "lines_roman": [
            "sūra vīra balī, siṭhiyā viyā saṁsāra mūṁ,",
            "janī pāṁhiṁje jora sāṁ, dharatī sabhu malī,",
            "sāmī ɠālhi sahī kaī, āśikani asalī,",
            "meṭī burī bhalī, miliyā sāra sarūpa sāṁ.",
        ],
        "hi": [
            "बड़े-बड़े शूरवीर और बलवान इस संसार से खाली हाथ थककर चल दिए,",
            "जिन्होंने अपने बल से पूरी धरती को जीतकर घेर लिया था।",
            "सामी कहते हैं, सच्चे आशिक़ों ने ही असली बात समझकर,",
            "अच्छे और बुरे का भेद मिटाकर सार-स्वरूप से मिलन पा लिया।",
        ],
        "en": [
            "Mighty champions walked worn out from this earth,",
            "Even those who seized whole continents by sheer force.",
            "Only true-bred lovers grasped the real point, says Saami—",
            "Wiping good-and-bad aside to blend into essential Form.",
        ],
        "poetic_hi": (
            "बड़े शूरवीर बलवान जग से गए खाली हाथ,\n"
            "ज़ोर से धरती जीती न टिक सका कुछ साथ;\n"
            "असली आशिक़ों ने सामी सही बात पहचानी—\n"
            "बुरी-भली मिटा मिली निज स्वरूप की बानी।"
        ),
        "poetic_en": (
            "Fierce conquerors left the world drained empty at the close,\n"
            "Even empires built by muscle vanished like melting snows.\n"
            "Only genuine lovers caught the secret, says Saami—\n"
            "Erasing praise and blame to fuse in Being quietly."
        ),
        "explanation_hi": "धरती जीतने वाले बलवान भी खाली चले जाते हैं; भला-बुरा मिटाकर स्वरूप से मिलना ही सच्ची जीत है।",
        "explanation_en": "Conquerors depart empty-handed; rising past good-and-bad wins true essence.",
    },
    {
        "uid": "saami_ashiq_be_013",
        "sloka_num": 219,
        "orig_sloka_num": 13,
        "sub_section": "Ashiq (Be)",
        "book_page": 261,
        "pdf_page": 770,
        "variants_note": "fn.1 rasīlī ramaza (sweet clue); Part 2 Ashiq (Be) #13",
        "lines_dev": [
            "पड़ही थिया परपक, आशिक अखरु प्रेम जो,",
            "रखियाऊं रहति सां, वेड़ही सभु वरक,",
            "चड़हिया चेतन चित ते, लंघी ओत अटक,",
            "पाई रमज रसिका, सामाणा सामी चए।",
        ],
        "lines_roman": [
            "paṛahī thiyā parapaka, āśika akharu prema jo,",
            "rakhiyāūṁ rahati sāṁ, veṛahī sabhu varaka,",
            "caṛhiyā cetana cita te, laṁghī ota aṭaka,",
            "pāī ramaja rasikā, sāmāṇā sāmī cae.",
        ],
        "hi": [
            "प्रेम का एक अक्षर पढ़कर आशिक़ पूर्ण परिपक्व हो गए,",
            "सारे काग़ज़-पन्ने समेटकर उन्होंने शुद्ध आचरण को अपनाया।",
            "सारी रुकावटें लाँघकर वे जाग्रत चित्त के शिखर पर चढ़ गए,",
            "और रसमय रहस्य पाकर, सामी कहते हैं, उसी में समा गए।",
        ],
        "en": [
            "Reading just love's single letter, lovers grew completely ripe,",
            "Folding up all extra sheets to live by steady conduct.",
            "Clearing every hurdle to climb onto awakened thought—",
            "Catching the sweet secret, says Saami, they melted right in.",
        ],
        "poetic_hi": (
            "प्रेम का एक अक्षर पढ़ आशिक़ हुए पक्के आज,\n"
            "सब पन्ने लपेटकर रखी सच्ची रहत काज;\n"
            "सब अटक लांघ चढ़े चेतन-चित्त के पार—\n"
            "रसीला भेद पा सामी समा गए एकसार।"
        ),
        "poetic_en": (
            "One letter of pure love matured them cleanly inside out,\n"
            "Tying up the paper scrolls to drop all heavy doubt.\n"
            "Vaulting past each obstacle to waking thought's bright crest—\n"
            "Catching that juicy clue, they sank quietly to rest."
        ),
        "explanation_hi": "प्रेम का एक अक्षर आचरण में उतरते ही किताबों के पन्ने समेट लिए जाते हैं।",
        "explanation_en": "Living love's one letter closes the books and clears every inner obstacle.",
    },
    {
        "uid": "saami_ashiq_be_014",
        "sloka_num": 220,
        "orig_sloka_num": 14,
        "sub_section": "Ashiq (Be)",
        "book_page": 261,
        "pdf_page": 770,
        "variants_note": "fn.2 osero (longing/sigh); Part 2 Ashiq (Be) #14",
        "lines_dev": [
            "पड़ही थिया परपक, आशिक अखरु प्रेम जो,",
            "सामी मिलिया सरूप सां, वेड़ही सभु वरक,",
            "माणिनि सुखु समता जो, लाई लिव लत,",
            "अंदर अून अलख, कहिंखे जाणनि कीनकी।",
        ],
        "lines_roman": [
            "paṛahī thiyā parapaka, āśika akharu prema jo,",
            "sāmī miliyā sarūpa sāṁ, veṛahī sabhu varaka,",
            "māṇini sukhu samatā jo, lāī liva lata,",
            "aṁdara ūna alakha, kahiṁkhe jāṇani kīnakī.",
        ],
        "hi": [
            "प्रेम का एक अक्षर पढ़कर आशिक़ परिपक्व हो गए,",
            "सारे पन्ने समेटकर, सामी कहते हैं, वे आत्म-स्वरूप से मिल गए।",
            "सच्ची लिव की लगन से वे समता का आनंद भोगते हैं—",
            "भीतर उसी अलक्ष्य की प्यास के सिवा किसी अन्य को कुछ नहीं मानते।",
        ],
        "en": [
            "Reading love's one letter, lovers ripened to the core,",
            "Rolling up the other sheets to meet the Form, says Saami.",
            "Steeped in longing, they relish evenness' gentle peace—",
            "Aching inside for the Unseen, caring for none besides.",
        ],
        "poetic_hi": (
            "एक अक्षर प्रेम का पढ़कर हुए पक्के संत,\n"
            "सब पन्ने समेट सामी मिले स्वरूप अनंत;\n"
            "लिव लगाकर भोगते समता का सुख-सार—\n"
            "भीतर बस अलख-ओसेरा न दूजा कोई विचार।"
        ),
        "poetic_en": (
            "Mastering love's single letter ripened them clear through,\n"
            "Shutting every extra page to meet the Form anew.\n"
            "Anchored in devotion, sipping equanimity's calm—\n"
            "Nothing else matters beside the Unseen's tender balm."
        ),
        "explanation_hi": "'अंदर अून अलख'—समता का सुख पाने के बाद भी भीतर केवल अलक्ष्य प्रभु की ही कोमल लगन रहती है।",
        "explanation_en": "Past all rolled-up books, only gentle thirst for the Unseen fills the heart.",
    },
    {
        "uid": "saami_ashiq_be_015",
        "sloka_num": 221,
        "orig_sloka_num": 15,
        "sub_section": "Ashiq (Be)",
        "book_page": 261,
        "pdf_page": 770,
        "variants_note": "Part 2 Ashiq (Be) #15; water dissolving in water",
        "lines_dev": [
            "जंहिं आशिक लायो, सच्चो इश्कु अल्लाह सां,",
            "जीअंदे तंहिं जहान जो, सभु ममतु मिटायो,",
            "जाणी कोन अंदर में, पांहिंजो परायो,",
            "सामी समायो, जलु पियो जल में।",
        ],
        "lines_roman": [
            "jaṁhiṁ āśika lāyo, sacco iśku allāha sāṁ,",
            "jīaṁde taṁhiṁ jahāna jo, sabhu mamatu miṭāyo,",
            "jāṇī kona aṁdara meṁ, pāṁhiṁjo parāyo,",
            "sāmī samāyo, jalu piyo jala meṁ.",
        ],
        "hi": [
            "जिस आशिक़ ने ईश्वर से सच्चा इश्क़ लगा लिया,",
            "उसने जीते-जी इस संसार की सारी ममता मिटा दी।",
            "भीतर वह अब 'अपना' और 'पराया' जैसा कोई भेद नहीं जानता—",
            "सामी कहते हैं, वह ठीक वैसे ही समा गया जैसे पानी पानी में मिल जाता है।",
        ],
        "en": [
            "The lover who fastened honest love onto God Himself,",
            "Wiped away all clinging to the world while still alive.",
            "Keeping inside no division between 'mine' and 'someone else's'—",
            "He blended cleanly, says Saami, like water poured in water.",
        ],
        "poetic_hi": (
            "जिस आशिक़ ने सच्चा इश्क़ अल्लाह से लगाया,\n"
            "जीते-जी इस जगत का सारा ममत्व मिटाया;\n"
            "भीतर न रहा अपना कोई न रहा कोई पराया—\n"
            "सामी यों समाया ज्यों जल में जल मिल जाया।"
        ),
        "poetic_en": (
            "Once a lover fastens honest trust upon the Lord,\n"
            "Earthly clinging wipes clean off without a single sword.\n"
            "No inner wall marks 'mine' apart from any neighbor's share—\n"
            "Melted cleanly, says Saami, like water in water there."
        ),
        "explanation_hi": "'जलु पियो जल में'—अपना-पराया मिटते ही आत्मा पानी में पानी की भाँति अखंड मिल जाती है।",
        "explanation_en": "Once 'mine' and 'other' dissolve, reunion leaves no seam—just water in water.",
    },
    {
        "uid": "saami_ashiq_be_016",
        "sloka_num": 222,
        "orig_sloka_num": 16,
        "sub_section": "Ashiq (Be)",
        "book_page": 262,
        "pdf_page": 771,
        "variants_note": "fn.1 viyākula (anxious), fn.2 gūṁgā (mute); Part 2 Ashiq (Be) #16",
        "lines_dev": [
            "दाना दीवाना, आशिक सभु अल्लाह जा,",
            "मिटी जन जे मन मूं, नाना आना,",
            "सदा रहनि सामी चए, अनमन अलसाना,",
            "जीएं परवाना, जली जोति सरूपु थिया।",
        ],
        "lines_roman": [
            "dānā dīvānā, āśika sabhu allāha jā,",
            "miṭī jana je mana mūṁ, nānā ānā,",
            "sadā rahani sāmī cae, anamana alasānā,",
            "jīeṁ paravānā, jalī joti sarūpu thiyā.",
        ],
        "hi": [
            "ईश्वर के सभी आशिक़ मानो समझदार दीवाने हैं,",
            "जिनके मन से अनेकता और अहंकार के सारे भ्रम मिट गए।",
            "सामी कहते हैं, वे सदैव संसार से विरक्त और शांत आनंद में रहते हैं,",
            "जैसे दीपक की लौ में जलकर पतंगे स्वयं ज्योति-स्वरूप हो गए।",
        ],
        "en": [
            "Every lover of God walks as a wise madman,",
            "Having cleared multiplicity and pride clean from the mind.",
            "Always serenely withdrawn and rested, says Saami—",
            "Like moths that burn bright inside flame and turn to light.",
        ],
        "poetic_hi": (
            "समझदार दीवाने आशिक़ अल्लाह के सब दास,\n"
            "मिट गया मन से नानापन और झूठा अभिमान-पास;\n"
            "सामी सदा शांत रहें जग से अलग अलिप्त—\n"
            "ज्यों पतंगे जलकर जोत में हुए स्वरूप-दीप्त।"
        ),
        "poetic_en": (
            "All God's lovers stroll through town as wise madmen unbound,\n"
            "Scrubbing pride and manyness off their inward ground.\n"
            "Quietly detached and resting easy in their grace—\n"
            "Like moths that dive into the flame and wear light on their face."
        ),
        "explanation_hi": "'परवाना जली जोति सरूपु'—अहं के गलते ही प्रेमी उसी ज्योति का रूप बन जाता है जिससे वह प्रेम करता है।",
        "explanation_en": "Melting ego inside love's lamp turns the moth itself into living light.",
    },
    {
        "uid": "saami_ashiq_be_017",
        "sloka_num": 223,
        "orig_sloka_num": 17,
        "sub_section": "Ashiq (Be)",
        "book_page": 262,
        "pdf_page": 771,
        "variants_note": "fn.3 śāhidī/khabara (witness); Part 2 Ashiq (Be) #17",
        "lines_dev": [
            "आशिक इलाही, हरदमु रहनि हजूर में,",
            "कटी जन किरपा सां, फुरनी जी फाही,",
            "सामी ॾियनि सच जी, अगम ओगाही,",
            "मस्ती दानाई, आहे जंहिंजी आसरे।",
        ],
        "lines_roman": [
            "āśika ilāhī, haradamu rahani hajūra meṁ,",
            "kaṭī jana kirapā sāṁ, phuranī jī phāhī,",
            "sāmī ɗiyani saca jī, agama ogāhī,",
            "mastī dānāī, āhe jaṁhiṁjī āsare.",
        ],
        "hi": [
            "ईश्वरीय आशिक़ हर साँस उसी के सन्मुख उपस्थित रहते हैं,",
            "कृपा के बल पर उन्होंने चंचल फुरना का फंदा काट डाला।",
            "सामी कहते हैं, वे उस अगम्य सत्य की सच्ची गवाही देते हैं,",
            "जिसके सहारे सच्ची मस्ती और उच्चतम विवेक दोनों टिके रहते हैं।",
        ],
        "en": [
            "God's lovers stand present on every single breath,",
            "Snipping through thought's noose by grace alone.",
            "They offer clear testimony, says Saami, of the unreachable Truth—",
            "Upon which both sweet rapture and deep wisdom lean.",
        ],
        "poetic_hi": (
            "इलाही आशिक़ हरदम रहें प्रभु के सन्मुख धाम,\n"
            "कृपा से काट दी फुरना की फाँसी तमाम;\n"
            "अगम सत्य की गवाही सामी देते वे सुजान—\n"
            "मस्ती और दानाई दोनों टिके उसी के थाम।"
        ),
        "poetic_en": (
            "God's lovers wait in Presence on every breath they draw,\n"
            "Grace cleanly slicing open mind's distracting law.\n"
            "They bear true witness plain to what lies past all speech—\n"
            "Where joy and wisdom stand as one within their quiet reach."
        ),
        "explanation_hi": "'मस्ती दानाई'—सच्चा प्रेम केवल भावना नहीं, बल्कि उच्च मस्ती और विवेक का दुर्लभ संगम है।",
        "explanation_en": "Grace marries rapture and clear wisdom on one sturdy foundation.",
    },
    {
        "uid": "saami_ashiq_be_018",
        "sloka_num": 224,
        "orig_sloka_num": 18,
        "sub_section": "Ashiq (Be)",
        "book_page": 262,
        "pdf_page": 771,
        "variants_note": "Part 2 Ashiq (Be) #18; companion to #17",
        "lines_dev": [
            "आशिक इलाही, अस्थित रहनि आकास जान,",
            "समझे को सामी चए, विरलो विसाही,",
            "कटी जन किरपा सां, फुरनी जी फाही,",
            "मस्ती दानाई, जाणे मौज दरियाह जी।",
        ],
        "lines_roman": [
            "āśika ilāhī, asthita rahani ākāsa jāna,",
            "samajhe ko sāmī cae, viralo visāhī,",
            "kaṭī jana kirapā sāṁ, phuranī jī phāhī,",
            "mastī dānāī, jāṇe mauja dariyāha jī.",
        ],
        "hi": [
            "ईश्वरीय आशिक़ आकाश की तरह सदा अडिग और निर्लेप रहते हैं,",
            "सामी कहते हैं, कोई विरला विश्वासी साधक ही इसे समझ पाता है।",
            "कृपा से उन्होंने मन की फुरना का फंदा काट डाला,",
            "और विवेकपूर्ण मस्ती में वे आत्म-सागर की हर लहर को पहचानते हैं।",
        ],
        "en": [
            "God's lovers stand unshaken and spotless like the sky,",
            "Understood, says Saami, only by the rare trusting heart.",
            "Grace cut away the snare of buzzing thoughts—",
            "In wise ecstasy they know each wave across the great river.",
        ],
        "poetic_hi": (
            "इलाही आशिक़ अचल रहें निर्मल आकाश समान,\n"
            "सामी समझे बिरला कोई श्रद्धावान सुजान;\n"
            "कृपा से फुरना-फाँसी कटते मिली राहत-छांह—\n"
            "मस्ती-दानाई जानें दरिया-मौज की बांह।"
        ),
        "poetic_en": (
            "Unmoved as open sky remain those lovers of the Lord,\n"
            "Known solely to a rare soul trusting past the spoken word.\n"
            "When grace snips thought's confining cord cleanly away—\n"
            "Wise joy moves fluid as the tide across a sunlit bay."
        ),
        "explanation_hi": "आकाश जैसी अचलता और नदी जैसी लहर-चेतना—दोनों विवेकयुक्त मस्ती में साथ बसती हैं।",
        "explanation_en": "Sky-like stillness and river-like responsiveness coexist in awakened love.",
    },
    {
        "uid": "saami_ashiq_be_019",
        "sloka_num": 225,
        "orig_sloka_num": 19,
        "sub_section": "Ashiq (Be)",
        "book_page": 263,
        "pdf_page": 772,
        "variants_note": "Part 2 Ashiq (Be) #19; perpetual Holi",
        "lines_dev": [
            "आशिक अघोरी, पल पल पीअनि प्रेम रसु,",
            "जंहिंखे अज़गैबी लॻी, लूं लूं लिव लोरी,",
            "सामी लधी साध संगि, महब्बत जी मोरी,",
            "हमेशा होरी, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "āśika aghorī, pala pala pīani prema rasu,",
            "jaṁhiṁkhe azagaibī laɠī, lūṁ lūṁ liva lorī,",
            "sāmī ladhī sādha saṁgi, mahabbata jī morī,",
            "hameśā horī, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "निर्भय अघोरी आशिक़ हर पल प्रेम-रस का पान करते रहते हैं,",
            "अदृश्य लोक से उनके रोम-रोम में लिव की मधुर लोरी लग चुकी है।",
            "सामी कहते हैं, साधु-संगत में उन्होंने प्रेम की अनोखी जड़ी (मोरी) पा ली—",
            "अब वे प्रियतम के संग मिलकर सदैव नित्य होली मनाते हैं।",
        ],
        "en": [
            "Fearless lovers sip love's nectar every beating pulse,",
            "An unseen lullaby of longing humming pore by pore.",
            "In saints' company, says Saami, they found love's rare root—",
            "Keeping eternal Holi together with the Beloved.",
        ],
        "poetic_hi": (
            "निर्भय आशिक़ पल-पल पिएं प्रेम-रस धार,\n"
            "अदृश्य लोरी रोम-रोम में करे मधुर झंकार;\n"
            "संत-संग में सामी पा ली महब्बत की मोरी—\n"
            "प्रीतम संग मिल खेलें सदा हमेशा होरी।"
        ),
        "poetic_en": (
            "Fearless hearts drink love's bright sweetness pulse by beating pulse,\n"
            "While unseen lullabies drift gently pore by waking pore.\n"
            "With saints they found affection's healing, precious root—\n"
            "Celebrating endless Holi with the Friend forevermore."
        ),
        "explanation_hi": "'हमेशा होरी'—सत्संग से प्रेम की जड़ी मिलते ही साल के बारहों महीने मिलन-होली बन जाते हैं।",
        "explanation_en": "Finding love's rare root among saints turns every day into Holi.",
    },
    {
        "uid": "saami_ashiq_be_020",
        "sloka_num": 226,
        "orig_sloka_num": 20,
        "sub_section": "Ashiq (Be)",
        "book_page": 263,
        "pdf_page": 772,
        "variants_note": "fn.1 alagī/anirālī (distinct/unique); Part 2 Ashiq (Be) #20",
        "lines_dev": [
            "आशिक अलबेला, काण न कॾिनि कहिंजी,",
            "महब्बत जे मैदान में, मुकता कनि मेला,",
            "ॾेई ॾेह ईमान री, अनिह अनेला,",
            "गुरु ऐं चेला, सामी थिअनि सच जा।",
        ],
        "lines_roman": [
            "āśika alabelā, kāṇa na kaɗini kahiṁjī,",
            "mahabbata je maidāna meṁ, mukatā kani melā,",
            "ɗeī ɗeha īmāna rī, aniha anelā,",
            "guru aiṁ celā, sāmī thiani saca jā.",
        ],
        "hi": [
            "वे अलबेले आशिक़ किसी की भी अधीनता नहीं स्वीकारते,",
            "प्रेम के खुले मैदान में वे मुक्त होकर अपना पावन मेला लगाते हैं।",
            "देह और बाहरी पहचान के आग्रह को त्यागकर वे सबसे न्यारे हो जाते हैं—",
            "सामी कहते हैं, ऐसे ही जन सत्य के सच्चे गुरु और सच्चे शिष्य बनते हैं।",
        ],
        "en": [
            "Carefree lovers owe no timid awe to anyone,",
            "Gathering free in festival across love's open plain.",
            "Setting body and sect-badge down, uniquely boundless—",
            "True Guru and disciple alike in Truth, says Saami.",
        ],
        "poetic_hi": (
            "अलबेले आशिक़ न मानें किसी का भी दबाव,\n"
            "प्रेम-मैदान में मुक्त मनाएं मेला बिना तनाव;\n"
            "देह-विश्वास के घेरे छोड़ सबसे न्यारे आज—\n"
            "सामी गुरु और चेला बनें सच का सच्चा ताज।"
        ),
        "poetic_en": (
            "Carefree lovers bend before no petty mortal threat,\n"
            "Throwing open festival where love's wide lawns are set.\n"
            "Dropping clay and badge alike, distinct and shoreless free—\n"
            "Guru and disciple join in living Truth directly."
        ),
        "explanation_hi": "देह और पंथ के बंधन से पार प्रेम-मैदान में ही सच्चे गुरु-शिष्य का मिलन-मेला लगता है।",
        "explanation_en": "Free of body-pride and badges, Guru and pupil meet on love's open ground.",
    },
    {
        "uid": "saami_ashiq_be_021",
        "sloka_num": 227,
        "orig_sloka_num": 21,
        "sub_section": "Ashiq (Be)",
        "book_page": 263,
        "pdf_page": 772,
        "variants_note": "fn.2 aṁdara (within); Part 2 Ashiq (Be) #21",
        "lines_dev": [
            "आशिक अलबेला, काण न कॾिनि कहिंजी,",
            "लंघी चड़हिया लख ते, सागरु सुहेला,",
            "बाहर अून मान में रहनि, अंतर अकेला,",
            "गुरु ऐं चेला, सामी लीन सच जा।",
        ],
        "lines_roman": [
            "āśika alabelā, kāṇa na kaɗini kahiṁjī,",
            "laṁghī caṛhiyā lakha te, sāgaru suhelā,",
            "bāhara ūna māna meṁ rahani, aṁtara akelā,",
            "guru aiṁ celā, sāmī līna saca jā.",
        ],
        "hi": [
            "अलबेले आशिक़ किसी की परवाह या अधीनता नहीं करते,",
            "सरलता से भव-सागर लाँघकर वे उस अलक्ष्य शिखर पर जा चढ़े।",
            "बाहर मान-सम्मान के बीच भी वे भीतर से सदा एकाकी और निर्लिप्त रहते हैं—",
            "सामी कहते हैं, वे गुरु और शिष्य दोनों रूपों में सत्य में ही लीन हैं।",
        ],
        "en": [
            "Carefree lovers owe no servile bow to any crowd,",
            "Crossing the sea lightly to ascend onto the Unseen peak.",
            "Outwardly respected, yet inwardly solitary and free—",
            "Both Guru and pupil absorbed inside Truth, says Saami.",
        ],
        "poetic_hi": (
            "अलबेले आशिक़ न झुकें किसी की झूठी शान,\n"
            "भव-सागर सहज पार कर चढ़े अलख-निधान;\n"
            "बाहर मान-संसार में भी भीतर रहें अकेल—\n"
            "गुरु और चेला सामी लीन सच के निर्मल मेल।"
        ),
        "poetic_en": (
            "Carefree lovers never stoop to flatter proud display,\n"
            "Gliding past the ocean straight toward the Unseen day.\n"
            "Honored in the market yet completely lone inside—\n"
            "Guru and disciple merged where steady truth abides."
        ),
        "explanation_hi": "'बाहर मान में, अंतर अकेला'—बाहरी सम्मान से अलिप्त रहकर भीतर एकाकी रहना ही सत्य में लीनता है।",
        "explanation_en": "Honored outdoors yet solitary within keeps Guru and pupil merged in Truth.",
    },
]
