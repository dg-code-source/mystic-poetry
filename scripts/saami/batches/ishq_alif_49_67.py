#!/usr/bin/env python3
"""Batch 5.10c: Ishq (Alif) #49-67 (san_0570.pdf pp.711-717, book pp.202-208, Part 2).

Completes Ishq (Alif) #1-67!
19 visually proofed slokas; highlights include the Peacock Throne (#50),
love's hook & Nirvana-town (#53), swing hung at home (#56), single letter of love (#61),
fish-in-water devotion (#63), and Palace of Light finale (#67).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ishq_alif_049",
        "sloka_num": 49,
        "orig_sloka_num": 49,
        "sub_section": "Ishq (Alif)",
        "book_page": 202,
        "pdf_page": 711,
        "variants_note": "fn.1 muda'a/murad (purpose/desire); Part 2 Ishq (Alif) #49; 3-line sloka",
        "lines_dev": [
            "बानिया जंहिं बुधा, अलइह वाक इश्क जा,",
            "परची कई तंहिं पांहिंजी, महबती मुदा,",
            "जानीअ कों जुदा, कॾी थी कीनकी।",
        ],
        "lines_roman": [
            "bāniyā jaṁhiṁ budhā, alaiha vāka iśka jā,",
            "paracī kaī taṁhiṁ pāṁhiṁjī, mahabatī mudā,",
            "jānīa koṁ judā, kaɗī thī kīnakī.",
        ],
        "hi": [
            "जिसने प्रेमी संतों से इश्क़ के अलौकिक वचन सुन लिए,",
            "उसने परखकर अपने प्रेम के सच्चे उद्देश्य को पूर्ण कर लिया।",
            "अब वह अपने प्रियतम से ज़रा भी अलग नहीं होता।",
        ],
        "en": [
            "Whoever heard love's unearthly words from seasoned souls,",
            "Recognized his aim directly and fulfilled devotion's quest.",
            "No longer does he ever separate himself from the Beloved.",
        ],
        "poetic_hi": (
            "इश्क़ के अनोखे वचन जिसने लिए पहचान,\n"
            "पूरी करी प्रेम-मुराद पा गया निज निधान;\n"
            "जानी से कभी जुदा न रहे एक पलक दूर—\n"
            "सामी भीतर बस गया प्रीतम का साँचा नूर।"
        ),
        "poetic_en": (
            "Hearing love's astonishing speech from seasoned travelers bright,\n"
            "He tested truth firsthand and sealed devotion's aim upright.\n"
            "Never again does distance split his spirit from the Friend—\n"
            "Joined close inside unbroken sight without an outer end."
        ),
        "explanation_hi": "अलौकिक प्रेम-वाणी सुनकर प्रत्यक्ष अनुभव करते ही वियोग की भावना सदा के लिए समाप्त हो जाती है।",
        "explanation_en": "Hearing and realizing love's rare words ends the illusion of separation.",
    },
    {
        "uid": "saami_ishq_alif_050",
        "sloka_num": 50,
        "orig_sloka_num": 50,
        "sub_section": "Ishq (Alif)",
        "book_page": 202,
        "pdf_page": 711,
        "variants_note": "Part 2 Ishq (Alif) #50; Peacock Throne (takht tāūsī) image",
        "lines_dev": [
            "अजायबु आहे, तख्तु ताऊसी तन में,",
            "सामी तंहिं ते सुपिरी, थो अदलु चलाए,",
            "उती कहिं आशिक ॾिठो, मुंहुं मड़हीअ पाए,",
            "चिंता चुकाए, नितु करे दौर दरस जे।",
        ],
        "lines_roman": [
            "ajāyabu āhe, takhtu tāūsī tana meṁ,",
            "sāmī taṁhiṁ te supirī, tho adalu calāe,",
            "utī kahiṁ āśika ɗiṭho, muṁhuṁ maṛahīa pāe,",
            "ciṁtā cukāe, nitu kare daura darasa je.",
        ],
        "hi": [
            "इसी देह के भीतर एक अद्भुत मयूर-सिंहासन (तख़्त-ए-ताऊस) विद्यमान है,",
            "सामी कहते हैं, उसी पर विराजकर सुंदर प्रभु सबका सच्चा न्याय चलाता है।",
            "अंतर्मुख होकर किसी आशिक़ ने उसे भीतर झाँककर देख लिया—",
            "सारी चिंताएँ चुकता करके वह नित्य दर्शन की लहरें भोगता है।",
        ],
        "en": [
            "Inside this very body stands a wondrous Peacock Throne,",
            "Where, says Saami, the Lovely One rules with stainless justice.",
            "Turning into his inner hut, some lover beheld Him plain—",
            "Settling every worry to savor endless rounds of sight.",
        ],
        "poetic_hi": (
            "तन भीतर ही बिछा हुआ है तख़्त-ए-ताऊस महान,\n"
            "उस पर बैठ सुंदर प्रभू सामी करे न्याय-विधान;\n"
            "निज मढ़ी में झाँक आशिक़ ने देखा यह दरबार—\n"
            "सारी चिंता चुकता कर पीवे दरस-बहार।"
        ),
        "poetic_en": (
            "Inside this humble frame resides a dazzling Peacock Throne,\n"
            "Where the Lovely Lord sits ruling with justice all His own.\n"
            "Bending quietly inside, a lover caught that sight—\n"
            "Paying off his worries all to drink pure vision bright."
        ),
        "explanation_hi": "'तख़्तु ताऊसी तन में'—मुग़ल राज-वैभव का प्रतीक मयूर सिंहासन दिल्ली में नहीं, अपने भीतर है।",
        "explanation_en": "Relocating the fabled Peacock Throne inside the body turns inward gaze into royal audience.",
    },
    {
        "uid": "saami_ishq_alif_051",
        "sloka_num": 51,
        "orig_sloka_num": 51,
        "sub_section": "Ishq (Alif)",
        "book_page": 202,
        "pdf_page": 711,
        "variants_note": "fn.2 lakhāe (show/reveal); Part 2 Ishq (Alif) #51",
        "lines_dev": [
            "अलई ता सलनि, आशिक ॻाल्हि इश्क जी,",
            "सामी चए संसार में, हीर साणु हलनि,",
            "सुतह सिध सही कयो, उहो भेदु पलनि,",
            "जाॻी ॾिठो जन, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "alaī tā salani, āśika ɠālhi iśka jī,",
            "sāmī cae saṁsāra meṁ, hīra sāṇu halani,",
            "sutaha sidha sahī kiyo, uho bhedu palani,",
            "jāɠī ɗiṭho jana, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "केवल वे अनोखे आशिक़ ही इश्क़ की गूढ़ बात बताते हैं,",
            "सामी कहते हैं, जो संसार में रहकर भी शांत-निर्मल रीति से चलते हैं।",
            "वे उस सीधे स्वतः प्राप्त भेद को हृदय में संजोकर रखते हैं,",
            "क्योंकि उन्होंने जागकर अपनी ही आँखों से अपने आत्म-स्वरूप को देख लिया है।",
        ],
        "en": [
            "Only rare souls speak aloud the secret talk of love,",
            "Walking calmly through the world, says Saami, with steady poise.",
            "They guard the simple mystery revealed without a strain—",
            "Waking wide to see themselves directly with their own eyes.",
        ],
        "poetic_hi": (
            "अनोखे ही बताते हैं इश्क़ का गूढ़ भेद,\n"
            "सामी जग में चलते रहें बिना किसी खेद;\n"
            "सहज-सिद्ध वह राज़ सदा हृदय में लिए सहेज—\n"
            "जागकर निज नैनों देखा आप अपना तेज।"
        ),
        "poetic_en": (
            "Rare voices whisper softly of affection's secret grace,\n"
            "Moving smoothly through the world inside an even pace.\n"
            "They shelter plain discovery untouched by loud display—\n"
            "Awake at last to see themselves in open waking day."
        ),
        "explanation_hi": "'पांहिंजी अखिन पाण खे'—उधार का नहीं, स्वयं जागकर अपनी आँखों से आत्म-साक्षात्कार ही सच्चा भेद है।",
        "explanation_en": "True knowing sees the Self firsthand with one's own waking eyes.",
    },
    {
        "uid": "saami_ishq_alif_052",
        "sloka_num": 52,
        "orig_sloka_num": 52,
        "sub_section": "Ishq (Alif)",
        "book_page": 203,
        "pdf_page": 712,
        "variants_note": "Part 2 Ishq (Alif) #52",
        "lines_dev": [
            "को आशिकु जनु अचे, मिठनि जी मजलिस में,",
            "कॾियो खुलासो करे, जंहिंखे शौक़ु सचे,",
            "पतंग जान पाण खे, ॾिसी मचु मचे,",
            "सामी रंगि रचे, सुतह सुपीरिनि जे।",
        ],
        "lines_roman": [
            "ko āśiku janu ace, miṭhani jī majalisa meṁ,",
            "kaɗiyo khulāso kare, jaṁhiṁkhe śauqu sace,",
            "pataṁga jāna pāṇa khe, ɗisī macu mace,",
            "sāmī raṁgi race, sutaha supīrini je.",
        ],
        "hi": [
            "कोई सच्चा आशिक़ जन ही मधुर संतों की महफ़िल में आता है,",
            "जिसे सत्य की तीव्र लगन हो, वही वहाँ खुलकर आत्म-रहस्य पाता है।",
            "वह पतंगे की तरह धधकती लौ देखकर मस्ती में कूद पड़ता है,",
            "और, सामी कहते हैं, स्वतः सुंदर प्रियतम के रंग में रँग जाता है।",
        ],
        "en": [
            "Only a genuine lover enters the assembly of gentle saints,",
            "Where ardent thirst unfolds the quiet truth straight out.",
            "Like a moth sighting the bonfire, he leaps in gladly—",
            "Steeping spontaneously, says Saami, in the Beloved's dye.",
        ],
        "poetic_hi": (
            "कोई आशिक़ ही आता मधुर संतों की महफ़िल,\n"
            "सच्ची लगन से खुलता भीतर आत्म-रहस्य सरल;\n"
            "पतंगे-सा अलाव देख वह मस्त होकर धाए—\n"
            "सामी सहज ही प्रीतम-रंग में पूरा रँग जाए।"
        ),
        "poetic_en": (
            "Only a real lover steps inside the sweet saints' ring,\n"
            "Where honest hunger lays out truth clear as a crystal spring.\n"
            "Beholding love's high bonfire like a moth, he dives straight in—\n"
            "Dyed effortlessly by the Friend beneath his very skin."
        ),
        "explanation_hi": "मधुर संतों की महफ़िल में वही खुलता है जो पतंगे-सा निर्भीक होकर प्रेम-ज्योति में कूद सके।",
        "explanation_en": "In saints' gatherings, truth opens wide for hearts bold as moths before the flame.",
    },
    {
        "uid": "saami_ishq_alif_053",
        "sloka_num": 53,
        "orig_sloka_num": 53,
        "sub_section": "Ishq (Alif)",
        "book_page": 203,
        "pdf_page": 712,
        "variants_note": "variants: 'sika/āśika alai/satata/paṁdo/kaṭī' (Ko.); Part 2 Ishq (Alif) #53",
        "lines_dev": [
            "इश्क जी अलई, कुंठी अड़ी कलूब में,",
            "तंहिं सामी सुरति सचीअ जी, पीरों पाड़ पई,",
            "हुई अविद्या जल आसरी, सा कॾी सक सती,",
            "कलफत सभु कती, रहे निरबाण नगर में।",
        ],
        "lines_roman": [
            "iśka jī alaī, kuṁṭhī aṛī kalūba meṁ,",
            "taṁhiṁ sāmī surati sacīa jī, pīroṁ pāṛa paī,",
            "huī avidyā jala āsarī, sā kaɗī saka satī,",
            "kalaphata sabhu katī, rahe nirabāṇa nagara meṁ.",
        ],
        "hi": [
            "हृदय के भीतर उस अनोखे इश्क़ का काँटा (कुंठी) कसकर अटक गया,",
            "उससे, सामी कहते हैं, सच्ची सुरति के भीतर प्रेम की जड़ें गहरी जम गईं।",
            "अविद्या का सारा जल-आसरा उसने एक झटके में उखाड़ फेंका,",
            "सारे क्लेश काटकर वह अब निर्वाण-नगर में निश्चिंत वास करता है।",
        ],
        "en": [
            "Love's rare fish-hook lodged securely deep inside the heart,",
            "Planting the roots of true awareness, says Saami, firm within.",
            "Pulling out every clinging prop of ignorance's flood—",
            "Cutting all clutter clean, he dwells inside Nirvana-town.",
        ],
        "poetic_hi": (
            "इश्क़ का अनोखा कांटा दिल बीच अटक गया,\n"
            "सामी सच्ची सुरति का गहरा बिरवा लग गया;\n"
            "अविद्या का आसरा सब खींचकर फेंका दूर—\n"
            "कलफ़त काट निवास करे निर्वाण-नगर भरपूर।"
        ),
        "poetic_en": (
            "Love's sharp and wondrous hook snagged deep inside the quiet heart,\n"
            "Setting true awareness' root so deep it will not part.\n"
            "Tugging illusion's shaky props clean out from every side—\n"
            "Cutting clutter off, he lives where Nirvana's streets abide."
        ),
        "explanation_hi": "'इश्क जी कुंठी' और 'निर्बाण नगर'—प्रेम का काँटा संसार के आश्रय से निकालकर निर्वाण-नगर में बसा देता है।",
        "explanation_en": "Once love's hook catches the heart, illusion loses grip and Nirvana-town becomes home.",
    },
    {
        "uid": "saami_ishq_alif_054",
        "sloka_num": 54,
        "orig_sloka_num": 54,
        "sub_section": "Ishq (Alif)",
        "book_page": 203,
        "pdf_page": 712,
        "variants_note": "Part 2 Ishq (Alif) #54; 3-line sloka",
        "lines_dev": [
            "आशिकनि दढ़तो, ॾिनो दरि दोसनि जे,",
            "समझाए सामी चए, पोए अॻे मरटो,",
            "काया जो करटो, मिटी वेनो मन मूं।",
        ],
        "lines_roman": [
            "āśikani daṛhato, ɗino dari dosani je,",
            "samajhāe sāmī cae, poe aɠe maraṭo,",
            "kāyā jo karaṭo, miṭī veno mana mūṁ.",
        ],
        "hi": [
            "आशिक़ों ने प्रियतम के द्वार पर अडिग धूनी जमा दी,",
            "सामी कहते हैं, सब मर्म समझकर उन्होंने अपने ऊपर नम्रता की ओढ़नी डाल ली।",
            "ऐसा करते ही काया का सारा बंधन और मैल मन से पूरी तरह मिट गया।",
        ],
        "en": [
            "Lovers planted firm resolve right at the Beloved's door,",
            "Understanding deeply, says Saami, they bowed beneath devotion's cloth.",
            "Right then every knot of bodily pride dissolved out of the mind.",
        ],
        "poetic_hi": (
            "प्रीतम-द्वार पर आशिक़ों ने दी अडिग धूनी डाल,\n"
            "सामी मर्म समझकर ओढ़ा विनम्र भक्ति-साल;\n"
            "काया का सब बंधन-मैल मन से गया बिलकुल मिट—\n"
            "अविचल आसन टिक गया न डोले कोई चित।"
        ),
        "poetic_en": (
            "True lovers sat down steadfast at the threshold of the Friend,\n"
            "Draping quiet humility where stubborn notions bend.\n"
            "At once the heavy pride of flesh dissolved out of the mind—\n"
            "Leaving nothing tangled left to drag their steps behind."
        ),
        "explanation_hi": "प्रियतम के द्वार पर अडिग समर्पण से देह-भाव का बोझ अपने आप झड़ जाता है।",
        "explanation_en": "Steadfast bowing at the Friend's threshold washes bodily clinging cleanly away.",
    },
    {
        "uid": "saami_ishq_alif_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Ishq (Alif)",
        "book_page": 204,
        "pdf_page": 713,
        "variants_note": "fn.1 ciyo, fn.2 ujalu (bright), variants 'thiyo/ɗisu (Ko., Gi.)'; Part 2 Ishq (Alif) #55",
        "lines_dev": [
            "आशिकनि आतो, वचनु हिकु विसाह जो,",
            "मिठनि जी मजलिस में, अची थी अचतो,",
            "बुंधण सान बाणिया चए, हिरदे मंझि कतो,",
            "पाणु छॾी पतो, वञी खिलवत खास में।",
        ],
        "lines_roman": [
            "āśikani āto, vacanu hiku visāha jo,",
            "miṭhani jī majalisa meṁ, acī thī acato,",
            "buṁdhaṇa sāṇa bāṇiyā cae, hirade maṁjhi kato,",
            "pāṇu chaɗī pato, vañī khilavata khāsa meṁ.",
        ],
        "hi": [
            "आशिक़ों ने विश्वास से भरा एक सच्चा वचन हृदय में उतार लिया,",
            "मधुर संतों की महफ़िल में आते ही वह अचानक भीतर उजाला कर गया।",
            "सामी कहते हैं, सुनते ही उसने हृदय के अंदर ही अहं का पर्दा काट डाला,",
            "और स्वयं को त्यागकर वह प्रियतम के विशेष एकांत में जा पहुँचा।",
        ],
        "en": [
            "Lovers brought inside one single word of steady trust,",
            "Which flashed bright suddenly inside the sweet saints' gathering.",
            "Hearing it, says Saami, cut illusion right across the heart—",
            "Dropping self, he arrived inside God's intimate solitude.",
        ],
        "poetic_hi": (
            "एक ही विश्वास-वचन आशिक़ ले आए आज,\n"
            "मधुर संतों की सभा में अचानक उगा उजास;\n"
            "सुनते ही हृदय भीतर कट गया अहं-जाल—\n"
            "आप को छोड़ जा पहुंचे एकांत खास निहाल।"
        ),
        "poetic_en": (
            "Just one trusted syllable the lovers carried in,\n"
            "Flashing sudden daylight where the gentle saints convene.\n"
            "Hearing it cut cleanly through the knot inside the chest—\n"
            "Leaving self, he entered straight into God's private rest."
        ),
        "explanation_hi": "सच्चे सत्संग में विश्वास का एक ही वचन हृदय के बंधन काटकर अंतरंग एकांत में पहुँचा देता है।",
        "explanation_en": "One word of trust inside true fellowship cuts straight into divine intimacy.",
    },
    {
        "uid": "saami_ishq_alif_056",
        "sloka_num": 56,
        "orig_sloka_num": 56,
        "sub_section": "Ishq (Alif)",
        "book_page": 204,
        "pdf_page": 713,
        "variants_note": "Part 2 Ishq (Alif) #56; 3-line sloka; love's swing at home",
        "lines_dev": [
            "आशिकनि अॾियो, प्रेम पेंघूड़ो घर में,",
            "पसण काण पिरिनि जी, बियो सभु कमु छॾियो,",
            "अची गॾु गॾियो, सजणु सिक ॾिसी करे।",
        ],
        "lines_roman": [
            "āśikani aɗiyo, prema peṁghūṛo ghara meṁ,",
            "pasaṇa kāṇa pirini jī, biyo sabhu kamu chaɗiyo,",
            "acī gaɗu gaɗiyo, sajaṇu sika ɗisī kare.",
        ],
        "hi": [
            "आशिक़ों ने अपने ही घर के भीतर प्रेम का झूला (पेंघूड़ो) बाँध लिया,",
            "प्रियतम के दर्शन के लिए उन्होंने बाकी सारे व्यर्थ काम छोड़ दिए।",
            "उनकी सच्ची चाहत देखकर स्वयं सजन आकर उसी झूले में साथ झूलने लगे।",
        ],
        "en": [
            "Lovers rigged a wooden swing of love right in their house,",
            "Setting every other chore aside to catch the Beloved's sight.",
            "Seeing such fierce longing, the Friend came down to join them.",
        ],
        "poetic_hi": (
            "अपने ही घर आशिक़ों ने बांधा प्रेम-हिंडोल,\n"
            "प्रीतम-दरस खातिर छोड़े सब जग के झूठे झोल;\n"
            "सच्ची लगन देख स्वयं सजन आ मिले पास—\n"
            "सामी एक ही झूले पर झूला प्रेम-विलास।"
        ),
        "poetic_en": (
            "Inside their very house they slung a swing woven of love,\n"
            "Leaving scattered errands just to meet the Friend above.\n"
            "Seeing longing beat so true, the Friend walked through the door—\n"
            "Sitting close beside them on that swing forevermore."
        ),
        "explanation_hi": "'प्रेम पेंघूड़ो घर में'—संसार छोड़ने की नहीं, अपने भीतर प्रेम का झूला सजाने की ज़रूरत है।",
        "explanation_en": "Stringing love's swing inside one's own home invites the Beloved right in.",
    },
    {
        "uid": "saami_ishq_alif_057",
        "sloka_num": 57,
        "orig_sloka_num": 57,
        "sub_section": "Ishq (Alif)",
        "book_page": 204,
        "pdf_page": 713,
        "variants_note": "fn.3 masta, fn.4 sāgyo rūpu (same Form); Part 2 Ishq (Alif) #57",
        "lines_dev": [
            "आशिकनि इहो, साकी पुरुसु सिधु कियो,",
            "बारियो जंहिं बाणिया चए, ॾेहीअ मंझि ॾीओ,",
            "रहे पांहिंजे हाल में, सदाईं कियो,",
            "पाई लिव लियो, तंहिंखे ॾिसी तदरूपु थी।",
        ],
        "lines_roman": [
            "āśikani iho, sākī purusu sidhu kiyo,",
            "bāriyo jaṁhiṁ bāṇiyā cae, ɗehīa maṁjhi ɗīo,",
            "rahe pāṁhiṁje hāla meṁ, sadāīṁ kiyo,",
            "pāī liva liyo, taṁhiṁkhe ɗisī tadarūpu thī.",
        ],
        "hi": [
            "आशिक़ों ने अपने ही भीतर उस साक्षी पुरुष को सिद्ध और प्रत्यक्ष कर लिया,",
            "सामी (बाणिया) कहते हैं, उन्होंने इस देह-मन्दिर के भीतर ही दीपक जला लिया।",
            "अपने सहज हाल में वे सदा आनंद-मस्त होकर रहते हैं,",
            "और सच्ची लिव लगाकर उसी को देखते-देखते स्वयं तद्रूप हो गए।",
        ],
        "en": [
            "Lovers realized that watching Spirit right inside themselves,",
            "Lighting a quiet oil-lamp, says Saami, inside this body's house.",
            "Always rapt and grounded steadily inside their natural state—",
            "Gazing deep in longing, they turned into that very Form.",
        ],
        "poetic_hi": (
            "भीतर ही आशिक़ों ने साक्षी पुरुष किया सिद्ध,\n"
            "देह के अंदर जला दिया ज्ञान-दीप अविरुद्ध;\n"
            "निज हाल में मस्त रहें सदा सहज-सन्मान—\n"
            "लिव लगाते-लगाते हुए खुद तद्रूप समान।"
        ),
        "poetic_en": (
            "Inside themselves real lovers proved the quiet Witness true,\n"
            "Kindling a steady lantern inside this clay anew.\n"
            "Always rapt and level in the ease that does not move—\n"
            "Gazing close in trust, they grew the very Form they love."
        ),
        "explanation_hi": "देह के अंदर दीपक जलाते ही देखने वाला स्वयं साक्षी पुरुष के तद्रूप हो जाता है।",
        "explanation_en": "Lighting the lamp within merges the watcher straight into the Witnessing Form.",
    },
    {
        "uid": "saami_ishq_alif_058",
        "sloka_num": 58,
        "orig_sloka_num": 58,
        "sub_section": "Ishq (Alif)",
        "book_page": 205,
        "pdf_page": 714,
        "variants_note": "fn.1 fārighu/judā (free); Part 2 Ishq (Alif) #58",
        "lines_dev": [
            "अलइती आशिकु, कोड़िनि में को हिकड़ो,",
            "जंहिं अविद्या जो आलमो, लियो कॾी लोकु,",
            "सही कियाईं सुपिरी, अंदर बाहर हिकु,",
            "फुरनी कों फारिकु, सामी सदाईं रहे।",
        ],
        "lines_roman": [
            "alaītī āśiku, koṛini meṁ ko hikaṛo,",
            "jaṁhiṁ avidyā jo ālamo, liyo kaɗī loku,",
            "sahī kiyāīṁ supirī, aṁdara bāhara hiku,",
            "phuranī koṁ phāriku, sāmī sadāīṁ rahe.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही ऐसा अलौकिक आशिक़ होता है,",
            "जिसने अविद्या के पूरे भ्रम-संसार को भीतर से निकाल फेंका।",
            "उसने भीतर और बाहर एक ही सुंदर प्रभु को सत्य रूप में पहचान लिया,",
            "और, सामी कहते हैं, व्यर्थ की दौड़-धूप से सदा मुक्त रहता है।",
        ],
        "en": [
            "Among ten million souls, rare is that unearthly lover,",
            "Who cleared the whole imagined world of blindness clean away.",
            "Verifying one sole Beloved inside and out alike—",
            "He lives forever free of frenzy, says Saami.",
        ],
        "poetic_hi": (
            "करोड़ों में एक ही अनोखा आशिक़ होय,\n"
            "अविद्या का पूरा आलम भीतर से ले धोय;\n"
            "भीतर-बाहर एक ही सुपिरी जाना साँच—\n"
            "सामी सब दौड़-धूप से सदा मुक्त निष्पाँच।"
        ),
        "poetic_en": (
            "Out of ten million, scarce is one so luminous and spare,\n"
            "Sweeping ignorance's realm cleanly out like smoke in air.\n"
            "Knowing one sole Lovely Lord inside and all around—\n"
            "Free of restless hurry, says Saami, calm he's found."
        ),
        "explanation_hi": "'फुरनी कों फारिकु'—जब अंदर-बाहर एक ही प्रभु सिद्ध होता है तो मानसिक बेचैनी अपने आप शांत हो जाती है।",
        "explanation_en": "Knowing One within and without leaves the mind permanently free of hurry.",
    },
    {
        "uid": "saami_ishq_alif_059",
        "sloka_num": 59,
        "orig_sloka_num": 59,
        "sub_section": "Ishq (Alif)",
        "book_page": 205,
        "pdf_page": 714,
        "variants_note": "fn.2 roga/vikāra kāṁ chata (free of sickness); Part 2 Ishq (Alif) #59; 3-line sloka",
        "lines_dev": [
            "के भुली भोगिनि भोग, सतु जाणी संसार खे,",
            "के जाणी जूठु जगत खे, साधिनि जप तप जोग,",
            "आशिक रहनि अरोग, ॿिन्हिं कों बाणिया चए।",
        ],
        "lines_roman": [
            "ke bhulī bhogini bhoga, satu jāṇī saṁsāra khe,",
            "ke jāṇī jūṭhu jagata khe, sādhini japa tapa joga,",
            "āśika rahani aroga, ɓinhiṁ koṁ bāṇiyā cae.",
        ],
        "hi": [
            "कुछ लोग संसार को सत्य मानकर भोगों के पीछे भटकते हैं,",
            "कुछ जगत को झूठा मानकर जप, तप और कठोर योग साधते हैं।",
            "पर सच्चे आशिक़, सामी कहते हैं, इन दोनों अतियों से मुक्त और स्वस्थ रहते हैं।",
        ],
        "en": [
            "Some lose themselves chasing pleasures, mistaking earth for real,",
            "Others declare it hollow and grind at chants and yoga.",
            "True lovers, says Saami, stay healthy and free of both extremes.",
        ],
        "poetic_hi": (
            "कोई भूले भोगों में जग को समझे साँच,\n"
            "कोई झूठ मानकर साधे जप-तप की आँच;\n"
            "आशिक़ दोनों से परे स्वस्थ रहें असीम—\n"
            "सामी सहज संतुलन से पाएं प्रेम-अमृतम।"
        ),
        "poetic_en": (
            "Some dive headlong in craving, taking earth as solid ground,\n"
            "Others brand it false and pile hard penance round on round.\n"
            "True lovers, says Saami, stand healthy, whole, and free—\n"
            "Untouched by either fever inside serenity."
        ),
        "explanation_hi": "'अरोग'—अंध-भोग और अहंकारी वैराग्य, दोनों मानसिक रोग हैं; सच्चा आशिक़ सहज संतुलन में स्वस्थ रहता है।",
        "explanation_en": "Saami calls both indulgent craving and prideful austerity extremes; love heals both.",
    },
    {
        "uid": "saami_ishq_alif_060",
        "sloka_num": 60,
        "orig_sloka_num": 60,
        "sub_section": "Ishq (Alif)",
        "book_page": 205,
        "pdf_page": 714,
        "variants_note": "Part 2 Ishq (Alif) #60",
        "lines_dev": [
            "जा जानीअ जी जाति, सा आशिकनि जे अॻीहें,",
            "मिटी जंहिंजे मन मूं, सभ पराई ताति,",
            "सीतलु थिया सामी चए, दरसनु पाई दाति,",
            "जिती ॾींहुं न राति, तती तकियाउ लकियो।",
        ],
        "lines_roman": [
            "jā jānīa jī jāti, sā āśikani je aɠīheṁ,",
            "miṭī jaṁhiṁje mana mūṁ, sabha parāī tāti,",
            "sītalu thiyā sāmī cae, darasanu pāī dāti,",
            "jitī ɗīṁhuṁ na rāti, tatī takiyāu lakiyo.",
        ],
        "hi": [
            "जो प्रियतम की असली पहचान है, वही सच्चे आशिक़ों की निशानी है—",
            "उनके मन से सारी पराई जलन और भेद-भाव मिट चुका होता है।",
            "सामी कहते हैं, दर्शन का दान पाकर वे पूरी तरह शीतल हो गए,",
            "और जहाँ दिन-रात नहीं होते, उसी असीम धाम को उन्होंने देखा।",
        ],
        "en": [
            "The very nature of the Beloved shines before true lovers,",
            "From whose hearts every scorching sense of otherness has vanished.",
            "Cooled completely, says Saami, by receiving vision's gift—",
            "They gazed straight into that realm beyond both day and night.",
        ],
        "poetic_hi": (
            "जानी की ही जाति है आशिक़ों की पहचान,\n"
            "मिट गई मन से सब पराई जलन-गुमान;\n"
            "सामी दरस-दात पाकर हुए शीतल-शांत—\n"
            "जहाँ दिन-रात न कोई देखा वही नितांत।"
        ),
        "poetic_en": (
            "The Beloved's own nature crowns true lovers at the core,\n"
            "Where scorching thoughts of strangers can bother them no more.\n"
            "Cooled through vision's generous gift, says Saami, calm and bright—\n"
            "They looked straight past the clockwork rim of daylight and of night."
        ),
        "explanation_hi": "'पराई ताति' (पराएपन की जलन) मिटते ही आशिक़ स्वयं प्रियतम के स्वभाव में ढल जाता है।",
        "explanation_en": "Once the heat of otherness cools, the lover shares the Beloved's own nature.",
    },
    {
        "uid": "saami_ishq_alif_061",
        "sloka_num": 61,
        "orig_sloka_num": 61,
        "sub_section": "Ishq (Alif)",
        "book_page": 206,
        "pdf_page": 715,
        "variants_note": "fn.1 vajī/vacī, variant 'patiyūṁ (Ko.)'; Part 2 Ishq (Alif) #61",
        "lines_dev": [
            "पड़हिया पुरजहिं कीनकी, डाहा कीएं ॾिसनि,",
            "मंझिंहिं ख्वाब खयाल जे, कूड़ा किस्सा कनि,",
            "हिकड़ो अखरु प्रेम जो, सामी वकनि न मनि,",
            "पतिऊं पीतो जनि, से माहिल थिया महराण में।",
        ],
        "lines_roman": [
            "paṛhiyā purajahiṁ kīnakī, ḍāhā kīeṁ ɗisani,",
            "maṁjhiṁhiṁ khvāba khayāla je, kūṛā kissā kani,",
            "hikaṛo akharu prema jo, sāmī vakani na mani,",
            "patiyūṁ pīto jani, se māhila thiyā maharāṇa meṁ.",
        ],
        "hi": [
            "कोरे पढ़े-लिखे विद्वान सत्य की झलक नहीं देख पाते, भला चतुर कैसे दिखें?",
            "सपनों और विचारों में उलझे वे केवल झूठे किस्से ही सुनाते हैं।",
            "सामी कहते हैं, वे मन में प्रेम का एक अक्षर तक ग्रहण नहीं करते—",
            "पर जिन्होंने विश्वास से उसे पी लिया, वे महासागर में ही बस गए।",
        ],
        "en": [
            "Dry book-readers see nothing—how could they pass for wise?",
            "Caught in daydreams, they keep spinning tall, hollow tales.",
            "Not a single syllable of love, says Saami, enters their minds—",
            "While those who drink it in trust settle deep inside the sea.",
        ],
        "poetic_hi": (
            "कोरे पढ़े न देख सकें कैसे कहें सयान,\n"
            "ख्वाब-ख्यालों में बुनें झूठे किस्से-बखान;\n"
            "प्रेम का एक अक्षर तक मन में धरते नाहिं—\n"
            "सामी श्रद्धा से पीने वाले बसे सागर मांहि।"
        ),
        "poetic_en": (
            "Bookish pundits catch no glimpse—what use their clever poise,\n"
            "Trading dreamy fairy-tales wrapped up in heavy noise?\n"
            "Not one letter of pure love finds shelter in their mind—\n"
            "Yet drinkers full of trust reside deep where calm oceans wind."
        ),
        "explanation_hi": "'हिकड़ो अखरु प्रेम जो'—कबीर की ही तरह सामी भी कोरी पोथियों पर प्रेम के एक अक्षर को श्रेष्ठ बताते हैं।",
        "explanation_en": "Echoing Kabir, Saami lifts a single syllable of love far above dry bookish chatter.",
    },
    {
        "uid": "saami_ishq_alif_062",
        "sloka_num": 62,
        "orig_sloka_num": 62,
        "sub_section": "Ishq (Alif)",
        "book_page": 206,
        "pdf_page": 715,
        "variants_note": "fn.2 kāmil/pakā (perfected); Part 2 Ishq (Alif) #62",
        "lines_dev": [
            "पड़ही थिया परपक, आशिक अखरु प्रेम जो,",
            "चड़हिया अलइह अच ते, वेड़ही सभु वरक,",
            "पल पल ॾिसनि पूरिबी, झकमकी झलक,",
            "बानिया पाई बक, सुतह पिया सरूप खे।",
        ],
        "lines_roman": [
            "paṛhī thiyā parapaka, āśika akharu prema jo,",
            "caṛhiyā alaiha aca te, veṛhī sabhu varaka,",
            "pala pala ɗisani pūribī, jhakamakī jhalaka,",
            "bāṇiyā pāī baka, sutaha piyā sarūpa khe.",
        ],
        "hi": [
            "प्रेम का एक अक्षर पढ़कर आशिक़ पूर्ण रूप से परिपक्व हो गए,",
            "बाकी सारे पन्ने समेटकर वे उस अद्वितीय शिखर पर चढ़ गए।",
            "हर पल उन्हें उसी प्राचीन ज्योति की जगमगाती झलक दिखाई देती है,",
            "और, सामी कहते हैं, बिना विवाद के वे स्वतः अपने स्वरूप में मिल गए।",
        ],
        "en": [
            "Reading just love's single letter, lovers grew completely ripe,",
            "Rolling up all other pages to scale the rare high crest.",
            "Instant by instant they glimpse the shimmer of ancient Light—",
            "Dropping chatter, says Saami, they melted straight into Form.",
        ],
        "poetic_hi": (
            "प्रेम का एक अक्षर पढ़कर हुए आशिक़ पक्क,\n"
            "बाकी पन्ने लपेट चढ़े ऊँचे शिखर अलक्क;\n"
            "पल-पल देखें पुरातन ज्योति की झकमक झलक—\n"
            "सामी बिना बकवास सहज मिल गए स्वरूप तक।"
        ),
        "poetic_en": (
            "Mastering love's single letter made those lovers fully ripe,\n"
            "Shutting all the extra books to climb past paper strife.\n"
            "Every blink reflects the gleam of ancient golden light—\n"
            "Melting softly in their Form beyond debate or fight."
        ),
        "explanation_hi": "'वेड़ही सभु वरक'—प्रेम का एक अक्षर पक्का होते ही किताबों के पन्ने समेटने का समय आ जाता है।",
        "explanation_en": "Once love's one letter is fully learned, every other page can be rolled up cleanly.",
    },
    {
        "uid": "saami_ishq_alif_063",
        "sloka_num": 63,
        "orig_sloka_num": 63,
        "sub_section": "Ishq (Alif)",
        "book_page": 206,
        "pdf_page": 715,
        "variants_note": "fn.3 catura (wise), fn.4 machī (fish); Part 2 Ishq (Alif) #63",
        "lines_dev": [
            "पड़ही थिया परबीन, आशिक अखरु प्रेम जो,",
            "सामी सुखु अंदर जो, कहिंखे सलिनि कीन,",
            "सदा सुपीरिनि जी, लिव में रहनि लीन,",
            "जीएं जल कों मीनु, पलक पराहूं न थीए।",
        ],
        "lines_roman": [
            "paṛhī thiyā parabīna, āśika akharu prema jo,",
            "sāmī sukhu aṁdara jo, kahiṁkhe salini kīna,",
            "sadā supīrini jī, liva meṁ rahani līna,",
            "jīeṁ jala koṁ mīnu, palaka parāhūṁ na thīe.",
        ],
        "hi": [
            "प्रेम का अक्षर पढ़कर आशिक़ सच्चे चतुर और प्रवीण बन गए,",
            "सामी कहते हैं, अपने भीतर का वह परम सुख वे किसी से नहीं बखानते।",
            "सदैव अपने सुंदर प्रियतम की लिव में वे लीन बने रहते हैं—",
            "जैसे मछली पानी से एक पल को भी दूर नहीं रह सकती।",
        ],
        "en": [
            "Reading love's single letter turned lovers truly wise and skilled,",
            "They never spill their inner joy aloud, says Saami.",
            "Steeped forever inside longing for the Beloved's face—",
            "Like a fish never parting one single blink from water.",
        ],
        "poetic_hi": (
            "प्रेम-अक्षर पढ़ आशिक़ हो गए चतुर-प्रवीन,\n"
            "भीतर का वह शांत सुख किसी से कहें न कीन;\n"
            "सुंदर प्रीतम-लिव में सदा बने रहें वे लीन—\n"
            "ज्यों पल भर भी जल से दूर न हो सके मीन।"
        ),
        "poetic_en": (
            "Study of love's letter leaves them skilled and deeply wise,\n"
            "Guarding inward sweetness safe from curious crowds and eyes.\n"
            "Folded into steady longing without seam or break—\n"
            "Like a fish that never leaves the cool embrace of the lake."
        ),
        "explanation_hi": "मछली और जल का सनातन बिंब निरंतर प्रेम-सान्निध्य का सबसे सरल और जीवंत चित्र है।",
        "explanation_en": "Fish and water embody unbroken devotion that cannot survive even a blink apart.",
    },
    {
        "uid": "saami_ishq_alif_064",
        "sloka_num": 64,
        "orig_sloka_num": 64,
        "sub_section": "Ishq (Alif)",
        "book_page": 207,
        "pdf_page": 716,
        "variants_note": "fn.1 gujho (hidden), fn.2 chālake, fn.3 zāhira kare; Part 2 Ishq (Alif) #64",
        "lines_dev": [
            "पिरिनि बे-परवाह, फिमो कनि कीन खे,",
            "सामी सिरु सदके करे, आशिक कॾिनि न आह,",
            "पल पल पियनि प्रेम रसु, अंदर में असगाह,",
            "सलणु नाहि सलाह, मतां छली चोल चला करे।",
        ],
        "lines_roman": [
            "pirini be-paravāha, phimo kani kīna khe,",
            "sāmī siru sadake kare, āśika kaɗini na āha,",
            "pala pala piyani prema rasu, aṁdara meṁ asagāha,",
            "salaṇu nāhi salāha, matāṁ chalī cola calā kare.",
        ],
        "hi": [
            "वे बेपरवाह प्रियतम किसी की फ़िक्र या शिकायत नहीं करते,",
            "सामी कहते हैं, सिर न्यौछावर करके भी आशिक़ एक आह तक नहीं भरते।",
            "अपने अथाह अंतर्मन में वे हर पल प्रेम-रस पीते रहते हैं—",
            "इसे बाहर कहना ठीक नहीं, कहीं छलकर कोई इसका भेद न उड़ा ले जाए।",
        ],
        "en": [
            "Carefree before the Beloved, they waste no breath on worry,",
            "Even giving up their heads, lovers sigh not once, says Saami.",
            "Inside their fathomless core they sip love's juice beat by beat—",
            "Best not to speak it out lest pretenders spoil the secret.",
        ],
        "poetic_hi": (
            "बेपरवाह प्रीतम-धुन में न करें किसी की फिकर,\n"
            "सामी शीश चढ़ाकर भी आह न भरें ज़िकर;\n"
            "अथाह भीतर पल-पल पिएं अमिट प्रेम-रस धार—\n"
            "बाहर कहना ठीक न कहीं उठे छल का प्रचार।"
        ),
        "poetic_en": (
            "Carefree with the Beloved, no complaint escapes their lip,\n"
            "Handing over pride and head without a sigh or slip.\n"
            "Deep inside their fathomless heart they sip love's endless spring—\n"
            "Guard it quiet, lest shallow talk unravel everything."
        ),
        "explanation_hi": "'सलणु नाहि सलाह'—अंतरतम का गहरा रस सार्वजनिक प्रदर्शन की नहीं, मौन रक्षा की वस्तु है।",
        "explanation_en": "Intimate bliss is best protected in silence rather than displayed before idle ears.",
    },
    {
        "uid": "saami_ishq_alif_065",
        "sloka_num": 65,
        "orig_sloka_num": 65,
        "sub_section": "Ishq (Alif)",
        "book_page": 207,
        "pdf_page": 716,
        "variants_note": "fn.4 paṛivāṛā (five passions/neighbors), fn.5 kośiśa; Part 2 Ishq (Alif) #65",
        "lines_dev": [
            "चली पाड़ोसी, आशिक चड़हिया अच ते,",
            "कॾी पंजई कीनकी, बिदत ऐं जोशी,",
            "मुक रखियाऊं मन में, किया खामोशी,",
            "लधी ऐं कोसी, सामी सहनि सिर ते।",
        ],
        "lines_roman": [
            "calī pāṛosī, āśika caṛhiyā aca te,",
            "kaɗī paṁjaī kīnakī, bidata aiṁ jośī,",
            "muka rakhiyāūṁ mana meṁ, kiyā khāmośī,",
            "ladhī aiṁ kosī, sāmī sahani sira te.",
        ],
        "hi": [
            "पाँचों विकार-पड़ोसियों को विदा करके आशिक़ उच्च शिखर पर चढ़ गए,",
            "उन्होंने उन पाँचों को, मिथ्या उपद्रव और क्रोध-उफान सहित निकाल बाहर किया।",
            "मन में मौन और संतोष रखकर वे शांत हो गए—",
            "सामी कहते हैं, ठंडी और गरम हर परिस्थिति वे सिर पर समभाव से सहते हैं।",
        ],
        "en": [
            "Sending the five fierce neighbors packing, lovers scaled the crest,",
            "Casting out false commotion and wild frenzy with all five foes.",
            "Keeping hush inside their minds, settled in quiet calm—",
            "They take both cool and scorching days, says Saami, on their heads.",
        ],
        "poetic_hi": (
            "पाँचों पड़ोसी दूर हटा आशिक़ चढ़े अपार,\n"
            "बदअमल और जोश-उफान सब कर दिए किनार;\n"
            "मन में धारण मौन-शांति, रहे सदा गंभीर—\n"
            "ठंडे-गरम दिन सामी सहते सम हो धीर।"
        ),
        "poetic_en": (
            "Showing the five unruly neighbors smoothly out the gate,\n"
            "They cast off noisy fuss and climbed into the quiet state.\n"
            "Anchoring deep hush inside the chambers of the mind—\n"
            "They welcome frost and summer heat with poise of equal kind."
        ),
        "explanation_hi": "'पाड़ोसी'—सिंधी रूपक में काम, क्रोध आदि पाँच विकार भीतर बसे उपद्रवी पड़ोसी हैं जिन्हें शांत कर समता मिलती है।",
        "explanation_en": "Saami pictures the five inner passions as noisy neighbors cleared out for silence.",
    },
    {
        "uid": "saami_ishq_alif_066",
        "sloka_num": 66,
        "orig_sloka_num": 66,
        "sub_section": "Ishq (Alif)",
        "book_page": 207,
        "pdf_page": 716,
        "variants_note": "fn.6 mihanata (effort); Part 2 Ishq (Alif) #66; 3-line sloka",
        "lines_dev": [
            "करी जुहुद जफ़ा, आशिक चड़हिया अच ते,",
            "कतियाऊं कलफत जा, किया खयाल खफ़ा,",
            "सामी ॾिसनि सफ़ा, अंदर बाहर आतमा।",
        ],
        "lines_roman": [
            "karī juhuda japhā, āśika caṛhiyā aca te,",
            "katiyāūṁ kalaphata jā, kiyā khayāla khaphā,",
            "sāmī ɗisani saphā, aṁdara bāhara ātamā.",
        ],
        "hi": [
            "कठोर साधना और धीरज से जूझकर आशिक़ सर्वोच्च शिखर पर चढ़ गए,",
            "उन्होंने क्लेश उपजाने वाले सारे व्यर्थ विचारों को काटकर शांत कर दिया।",
            "सामी कहते हैं, अब वे भीतर और बाहर एक ही निर्मल आत्मा को देखते हैं।",
        ],
        "en": [
            "Through steady grit and hardship, lovers scaled the summit high,",
            "Slicing away every fretful thought that bred distress.",
            "Now, says Saami, they see one spotless Self within and out.",
        ],
        "poetic_hi": (
            "कठिन साधना-धैर्य से चढ़े आशिक़ उस पार,\n"
            "काट डाले सब क्लेश-विचार जो देते थे भार;\n"
            "अब सामी साफ़ दिखाई दे एक आत्म-उजास—\n"
            "भीतर-बाहर वही निखरे हर एक साँस के पास।"
        ),
        "poetic_en": (
            "Through steady toil and patience they gained the lofty peak,\n"
            "Trimming anxious fancies down until the heart grew meek.\n"
            "Now, says Saami, crystal plain within and all around—\n"
            "One single spotless Spirit shines wherever life is found."
        ),
        "explanation_hi": "अनवरत साधना से क्लेशकारी विचार कटते हैं और अंदर-बाहर निर्मल आत्मा प्रकट होती है।",
        "explanation_en": "Patient discipline prunes troubled thoughts until the spotless Self shines clear.",
    },
    {
        "uid": "saami_ishq_alif_067",
        "sloka_num": 67,
        "orig_sloka_num": 67,
        "sub_section": "Ishq (Alif)",
        "book_page": 208,
        "pdf_page": 717,
        "variants_note": "fn.1 jāa jī jaṛa/buniyāda (foundation), variant 'mūrakhan mazāqa (Ko.)'; Part 2 Ishq (Alif) #67; closes Ishq (Alif)!",
        "lines_dev": [
            "मूरख लाह मज़ाक़, लाइनि इश्कु अल्लाह सां,",
            "सामी सुपीरिनि जी, अती सूरीअ ते ओताक,",
            "सिर सती सौदो करे, के वञी पहुता पाक,",
            "खाकी थीड़ा खाक, नूर महल जी नीरा ते।",
        ],
        "lines_roman": [
            "mūrakha lāha majāqa, lāini iśku allāha sāṁ,",
            "sāmī supīrini jī, atī sūrīa te otāka,",
            "sira satī saudo kare, ke vañī pahutā pāka,",
            "khākī thīṛā khāka, nūra mahala jī nīrā te.",
        ],
        "hi": [
            "मूर्ख लोग हँसी-ठट्ठा समझते हैं कि कोई ईश्वर से इश्क़ कैसे करे!",
            "पर, सामी कहते हैं, सुंदर प्रियतम का डेरा तो शूली की नोक पर ही बना है।",
            "सिर की बाज़ी लगाकर ही कोई विरले पवित्र साधक वहाँ पहुँच सके,",
            "जो ज्योति-महल (नूर महल) की नींव पर स्वयं मिट्टी बनकर राख हो गए।",
        ],
        "en": [
            "Fools joke about loving God as though it were a game—",
            "Yet the Beloved's tent, says Saami, sits right atop the stake.",
            "Only pure souls who bet their heads ever reach that height,",
            "Turning humble dust to ash at the Palace of Light's foundation.",
        ],
        "poetic_hi": (
            "मूर्ख जानें दिल्लगी प्रभु संग इश्क़ की बात,\n"
            "सामी प्रीतम-डेरा तो सूली की नोक पर जात;\n"
            "शीश सौदे से पहुँच सके कुछ पाक सुजान—\n"
            "नूर-महल की नींव पे खुद मिट्टी बने महान।"
        ),
        "poetic_en": (
            "Fools mock the road of loving God as idle tavern jest—\n"
            "Yet on the gallows' narrow tip the Beloved sets His tent.\n"
            "Only the pure who stake their heads ever step inside that door,\n"
            "Turning clay to quiet ash on the Light Palace floor."
        ),
        "explanation_hi": "'इश्क़ (अलफ़)' के अंतिम श्लोक में सामी दर्शाते हैं कि ज्योति-महल की नींव सिर के सौदे पर ही टिकी है।",
        "explanation_en": "Closing Ishq (Alif), Saami reminds us the Palace of Light rests on total surrender.",
    },
]
