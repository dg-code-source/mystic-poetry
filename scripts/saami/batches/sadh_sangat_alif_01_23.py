#!/usr/bin/env python3
"""Batch 5.6s: Sadh Sangat Mahima (Alif) #1-23 (san_0570.pdf pp.296-303, book pp.76-83).

Appends Sadh Sangat Mahima inside saami_ang_11_satsang_mahima (sub_section:
"Sadh Sangat Mahima (Alif)", sequential sloka_num 160..182). #24 (p.303) has a
faded/uncertain glyph in L2 and is cleanly deferred for Phase 6.1 witness check.
"""
from __future__ import annotations

CHAPTER_ID = "satsang_mahima"
CHAPTER_UID = "saami_ang_11_satsang_mahima"

SLOKAS: list[dict] = [
    {
        "uid": "saami_sadh_sangat_alif_001",
        "sloka_num": 160,
        "orig_sloka_num": 1,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 76,
        "pdf_page": 296,
        "variants_note": "opens Sadh Sangat Mahima (Alif); clean high-res scan on san_0570.pdf p.296",
        "lines_dev": [
            "अविदिया कपड़ू अंधु, पतला ॾेही जीअ खे,",
            "अची थिसि कंहिं पुंनि ते, संतनि सां संबंधु,",
            "ॾिई तनि आनंदु, सामी जीउ सचो कियो।",
        ],
        "lines_roman": [
            "avidiyā kapaṛū aṁdhu, patalā ɗehī jīa khe,",
            "acī thisi kaṁhiṁ puṁni te, saṁtani sāṁ saṁbaṁdhu,",
            "ɗiī tani ānaṁdu, sāmī jīu saco kiyo.",
        ],
        "hi": [
            "अविद्या का अंधा परदा इस देहधारी जीव पर पड़ा हुआ था,",
            "किसी पूर्व पुण्य से जब इसे संतों से संबंध मिल गया,",
            "तब संतों ने आनंद देकर, सामी कहते हैं, इस जीव को सच्चा और सार्थक बना दिया!",
        ],
        "en": [
            "A blind cloth of ignorance veiled this body-bound soul,",
            "Till by some stored merit it formed a bond with true saints—",
            "Who gave it joy and made the living soul ring true, says Saami!",
        ],
        "poetic_hi": (
            "अविद्या का अंधा परदा था, तनधारी जीव के शीश,\n"
            "कहीं किसी पुण्य-योग से, मिला संतों का साथ अधीश;\n"
            "आनंद देकर सामी कहें, कर दिया जीवन खरा—\n"
            "संत-संबंध ने सारा अंधेरा पल में हर लिया!"
        ),
        "poetic_en": (
            "A blind cloth of ignorance hung over this caged heart,\n"
            "Some quiet good deed brought true saints to take my part.\n"
            "Handing me pure joy, says Saami, they set my soul upright—\n"
            "One tie with noble company turned cloudy gloom to light."
        ),
        "explanation_hi": "अज्ञान का परदा संतों से संबंध जुड़ते ही हटता है और जीवन को सच्चा आधार मिल जाता है।",
        "explanation_en": "Keeping ties with true saints lifts the blind veil of ignorance and restores authenticity.",
    },
    {
        "uid": "saami_sadh_sangat_alif_002",
        "sloka_num": 161,
        "orig_sloka_num": 2,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 76,
        "pdf_page": 296,
        "variants_note": "clean high-res scan on san_0570.pdf p.296",
        "lines_dev": [
            "मानुख जनमु अमोलु, कंहिं पुठि पूरन पुंनि ते,",
            "सो पियो सागर जी पेर में, रिड़ही करम रोलु,",
            "सामी संतनि सां मिली, लहु आतम सुखु अॾोलु,",
            "हर हर हिहड़ो तोलु, हथ में ईंदुइ कीनकी।",
        ],
        "lines_roman": [
            "mānukha janamu amolu, kaṁhiṁ puṭhi pūrana puṁni te,",
            "so piyo sāgara jī pera meṁ, riṛahī karama rolu,",
            "sāmī saṁtani sāṁ milī, lahu ātama sukhu aɗolu,",
            "hara hara hihaṛo tolu, hatha meṁ īṁdui kīnakī.",
        ],
        "hi": [
            "अमूल्य मनुष्य-जन्म किसी परिपूर्ण पुण्य के फलस्वरूप मिला था,",
            "पर वह कर्मों के चक्कर में पड़कर संसार-सागर के तल में ही घिसटता रह गया,",
            "सामी कहते हैं, संतों से मिलकर अचल आत्म-सुख प्राप्त कर लो,",
            "क्योंकि ऐसा सुनहरा अवसर बार-बार हाथ में नहीं आने वाला!",
        ],
        "en": [
            "This priceless human birth came after long, complete merit,",
            "Yet fell to the sea-floor, tumbling through karma's rough roll;",
            "Meet the saints and claim unshakable Self-joy, says Saami—",
            "A chance of this weight will not drop into your hands again!",
        ],
        "poetic_hi": (
            "पूरन पुण्य से पाया था, अमोल मानुष-जनम,\n"
            "भवसागर की तल में गिर, रुलता रहा धरम-करम;\n"
            "संत-मिलन से सामी कहें, ले सुख अटल-अडोल—\n"
            "बार-बार हाथ न आएगा, ऐसा सुनहरा तोल!"
        ),
        "poetic_en": (
            "Full merit once delivered this priceless human frame,\n"
            "Yet karma tossed it seafloor-deep in a dizzy rolling game.\n"
            "Meet saints and win unshaken joy, says Saami, while you can—\n"
            "No scale this rare keeps landing in the palm of mortal man."
        ),
        "explanation_hi": "मनुष्य-जन्म का दुर्लभ अवसर कर्मों में भटकने के लिए नहीं, बल्कि संतों के संग अचल सुख पाने के लिए है।",
        "explanation_en": "A rare human life is meant for steady Self-joy beside saints, not endless tumbling in karma.",
    },
    {
        "uid": "saami_sadh_sangat_alif_003",
        "sloka_num": 162,
        "orig_sloka_num": 3,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 76,
        "pdf_page": 296,
        "variants_note": "clean high-res scan on san_0570.pdf p.296",
        "lines_dev": [
            "लखियो जंहिं अलखु, सामी संतनि सां मिली,",
            "तंहिं जीअंदी मिली जम सां, छिनो कलिपति कखु,",
            "सदाईं निरपखु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "lakhiyo jaṁhiṁ alakhu, sāmī saṁtani sāṁ milī,",
            "taṁhiṁ jīaṁdī milī jama sāṁ, chino kalipati kakhu,",
            "sadāīṁ nirapakhu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने संतों से मिलकर उस अलख प्रभु को पहचान लिया,",
            "उसने जीते-जी ही मृत्यु-भय से सामना कर कल्पना का तिनका तोड़ डाला,",
            "और अब वह सदा निष्पक्ष होकर अपने सहज आत्म-भाव में रहता है!",
        ],
        "en": [
            "Whoever met the saints and spotted the Unseen, says Saami,",
            "Faced Death while still alive and snapped illusion's dry straw;",
            "Forever impartial, he now abides calmly in his own state!",
        ],
        "poetic_hi": (
            "संतों संग मिल जिसने, लखा अलख बेनाम,\n"
            "जीते-जी जम देख लिया, तोड़ा भरम का घास-तमाम;\n"
            "निष्पक्ष होकर सामी कहें, अब अपने हाल रहे—\n"
            "न डर सताए काल का, न कोई द्वैत बहे!"
        ),
        "poetic_en": (
            "Who met true saints and recognized the Unseen face to face,\n"
            "Snapped false imagining's dry straw before Death claimed its place.\n"
            "Taking no sides, says Saami, he dwells at peace within—\n"
            "Right in his own plain nature, untouched by grief or din."
        ),
        "explanation_hi": "अलख के बोध से कल्पना का तिनका टूट जाता है और साधक निष्पक्ष समभाव में जीने लगता है।",
        "explanation_en": "Knowing the Unseen snaps illusion's fragile straw and leaves one calm and unattached.",
    },
    {
        "uid": "saami_sadh_sangat_alif_004",
        "sloka_num": 163,
        "orig_sloka_num": 4,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 77,
        "pdf_page": 297,
        "variants_note": "clean high-res scan on san_0570.pdf p.297",
        "lines_dev": [
            "जंहिं जंहिं पदु पातो, तंहिं सामी संतनि सां मिली,",
            "संतनि री कंहिं पाणही, सारु न सुञातो,",
            "रहे जीउ जंजाल में, अविदिया रंगि रातो,",
            "गुरमुखु सो गियातो, जो समुझाई असमुझ खे।",
        ],
        "lines_roman": [
            "jaṁhiṁ jaṁhiṁ padu pāto, taṁhiṁ sāmī saṁtani sāṁ milī,",
            "saṁtani rī kaṁhiṁ pāṇahī, sāru n suñāto,",
            "rahe jīu jaṁjāla meṁ, avidiyā raṁgi rāto,",
            "guramukhu so giyāto, jo samujhāī asamujha khe.",
        ],
        "hi": [
            "सामी कहते हैं, जिस-जिसने परम पद पाया, संतों से मिलकर ही पाया,",
            "संतों के बिना किसी ने भी अपने बूते जीवन का सच्चा सार नहीं जाना;",
            "वरना जीव अविद्या के रंग में रँगकर सांसारिक जंजाल में ही पड़ा रहता है—",
            "सच्चा ज्ञानी गुरमुख वही है जो नासमझ को भी सच्चा बोध समझा दे!",
        ],
        "en": [
            "Every soul who won the highest state did so among saints, says Saami,",
            "Nobody on earth ever cracked the core essence strictly alone;",
            "Left to itself, the soul stays dyed by ignorance inside worldly snares—",
            "That Guru-turned knower alone is wise who wakes the uncomprehending!",
        ],
        "poetic_hi": (
            "जिस-जिसने पाया पद परम, संतों संग ही पाया,\n"
            "बिन संतों के निज बूते, किसी ने सार न जाना;\n"
            "अविद्या-रंग में डूब जीव, फँसता रहा जंजाल—\n"
            "ज्ञानी गुरमुख वही सामी, जो समझाए अबोध हाल!"
        ),
        "poetic_en": (
            "All who reached the summit walked there beside true saints,\n"
            "Nobody cracked the core alone without a guide's restraints.\n"
            "Left dry, the soul stays dyed in fog inside the tangling net—\n"
            "True Guru-wise is he, says Saami, who clears a dull mind's debt."
        ),
        "explanation_hi": "बिना संत-कृपा के मन अपनी ही धुंध में फँसा रहता है; सच्चे गुरमुख वही हैं जो नासमझ को भी जगा दें।",
        "explanation_en": "Self-reliance alone stalls in ignorance; true Guru-centered wisdom awakens even the confused.",
    },
    {
        "uid": "saami_sadh_sangat_alif_005",
        "sloka_num": 164,
        "orig_sloka_num": 5,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 77,
        "pdf_page": 297,
        "variants_note": "clean high-res scan on san_0570.pdf p.297; footnote glosses mujro=salam, hujro=nandi kothi",
        "lines_dev": [
            "भरियो जंहिं मुजरो, सामी साध संगति जो,",
            "सहजी तंहिं शिरक जो, अंदरु थियो उजरो,",
            "लधाइनि हुजरो, परुची पाक पिरिनि जो।",
        ],
        "lines_roman": [
            "bhariyo jaṁhiṁ mujaro, sāmī sādha saṁgati jo,",
            "sahajī taṁhiṁ śiraka jo, aṁdaru thiyo ujaro,",
            "ladhāini hujaro, parucī pāka pirini jo.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने सच्चे भाव से साधु-संगति को प्रणाम (सलाम) किया,",
            "सहज ही उसके भीतर से द्वैत और संशय का मैल धुलकर मन उजला हो गया,",
            "और प्रसन्न होकर उसने पवित्र प्रियतम का एकांत अंतःकक्ष पा लिया!",
        ],
        "en": [
            "Whoever paid respectful greeting to saintly company, says Saami,",
            "Saw dualistic darkness clear effortlessly, leaving his heart bright;",
            "Gladly reconciled, he found the pure Beloved's quiet inner chamber!",
        ],
        "poetic_hi": (
            "साध-संगति को जिसने, किया विनम्र प्रणाम,\n"
            "मिट गया द्वैत का मैल सहज, उजला हुआ निज धाम;\n"
            "पाया पाक पिया का, सुंदर एकांत हुजरा—\n"
            "परुची अंतर सामी कहें, सारा तम ही बिखरा!"
        ),
        "poetic_en": (
            "Whoever bowed in courtesy before a saintly band,\n"
            "Watched double-minded fog dissolve till heart stood clear and grand.\n"
            "Gladly settled, says Saami, he found the spotless cell—\n"
            "A private inner chamber where the pure Beloved dwells."
        ),
        "explanation_hi": "सत्संग के प्रति विनम्र समर्पण भीतर के द्वैत को धोकर प्रभु का एकांत निवास खोल देता है।",
        "explanation_en": "Humble reverence toward good company clears duality and opens the Beloved's private inner room.",
    },
    {
        "uid": "saami_sadh_sangat_alif_006",
        "sloka_num": 165,
        "orig_sloka_num": 6,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 77,
        "pdf_page": 297,
        "variants_note": "clean high-res scan on san_0570.pdf p.297; footnote 6 confirms line 3 wording",
        "lines_dev": [
            "बुणती करि फनी, अंदरु ॾिसु अगणत खे,",
            "सामी संतनि सां मिली, समुझु ॻाल्हि चती,",
            "मन जी ममत मटी, सी राजा राउल देस जा।",
        ],
        "lines_roman": [
            "buṇatī kari fanī, aṁdaru ɗisu agaṇata khe,",
            "sāmī saṁtani sāṁ milī, samujhu g̱ālhi catī,",
            "mana jī mamata maṭī, sī rājā rāula desa jā.",
        ],
        "hi": [
            "मन की सारी उधेड़बुन और चतुराई मिटाकर अपने भीतर उस असीम को देखो,",
            "सामी कहते हैं, संतों से मिलकर इस सीधी और स्पष्ट बात को समझ लो—",
            "जिनके मन से ममता और मोह मिट गया, वही इस दिव्य राज्य के सच्चे राजा-महाराजा हैं!",
        ],
        "en": [
            "Unravel every mental plot and gaze upon the Countless within,",
            "Meet the saints and grasp this crystal-clear truth, says Saami:",
            "Those whose clinging melted away are sovereign kings of the Realm!",
        ],
        "poetic_hi": (
            "छोड़ मन की बुनावट, देख भीतर अगणत को,\n"
            "संतों संग मिल बूझ ले, साफ़-स्पष्ट इस मत को;\n"
            "ममता जिसकी मिट गई, सामी वही असली शाह—\n"
            "राजा रावल देश का, बेफ़िक्र और बेपरवाह!"
        ),
        "poetic_en": (
            "Unstitch your mental scheming; look at the Boundless deep inside,\n"
            "Sit by saints and grasp one truth plain as a mountain guide.\n"
            "Once clinging turns to dust, says Saami, no palace holds you small—\n"
            "You walk a crowned sovereign king across the Land of All."
        ),
        "explanation_hi": "चतुराई और ममता का त्याग करते ही साधारण साधक भी आत्म-साम्राज्य का सम्राट् बन जाता है।",
        "explanation_en": "Dropping mental plotting and possessive clinging crowns a seeker sovereign over inner space.",
    },
    {
        "uid": "saami_sadh_sangat_alif_007",
        "sloka_num": 166,
        "orig_sloka_num": 7,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 78,
        "pdf_page": 298,
        "variants_note": "clean high-res scan on san_0570.pdf p.298",
        "lines_dev": [
            "विरलो जनु वञे, को लंघे पारि समुंद कों,",
            "जो संतनि सापुरसनि जी, सामी ॻाल्हि मञे,",
            "जाॻी सिरु भञे, पंजनि जो परतीति सां।",
        ],
        "lines_roman": [
            "viralo janu vañe, ko laṁghe pāri samuṁda koṁ,",
            "jo saṁtani sāpurusani jī, sāmī g̱ālhi mañe,",
            "jāg̱ī siru bhañe, paṁjani jo paratīti sāṁ.",
        ],
        "hi": [
            "कोई विरला ही जन भवसागर को पार कर उस पार जा पाता है,",
            "वही जो संतों और महापुरुषों की बात पर श्रद्धा रखता है, सामी कहते हैं,",
            "और होश में जागकर पूरे विश्वास के साथ पाँचों विकारों का सिर कुचल देता है!",
        ],
        "en": [
            "Only a rare soul ever sails clear past the ocean's rim—",
            "One who honors the counsel of noble saints, says Saami,",
            "Waking alert to crush the heads of the five passions through trust!",
        ],
        "poetic_hi": (
            "विरला कोई उतरता है, भव-समुंद के पार,\n"
            "जो माने सामी संत-वचन, रखकर हृदय उदार;\n"
            "जागकर विश्वास से, पाँचों का सिर फोड़ दे—\n"
            "काम-क्रोध सब हार जाएँ, ऐसी लगन जोड़ दे!"
        ),
        "poetic_en": (
            "Rare is the traveler who crosses past the ocean's roar,\n"
            "Heeding noble saints' plain speech, says Saami, to the core.\n"
            "He wakes alert in steady trust and cracks the Five foes' crown—\n"
            "Lust, anger, greed, pride, and attachment bow completely down."
        ),
        "explanation_hi": "संतों की बात पर अडिग विश्वास और सजगता ही पाँचों विकारों पर विजय की कुंजी है।",
        "explanation_en": "Alert trust in saintly counsel defeats the five inner passions and carries one across.",
    },
    {
        "uid": "saami_sadh_sangat_alif_008",
        "sloka_num": 167,
        "orig_sloka_num": 8,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 78,
        "pdf_page": 298,
        "variants_note": "clean high-res scan on san_0570.pdf p.298",
        "lines_dev": [
            "विरलो को परुची, रहियो पांहिंजे घर में,",
            "जंहिं सामी सारु सही कियो, संतनि सां सरिची,",
            "किमान जी खरिची, ॿधी वेठो गंढि में।",
        ],
        "lines_roman": [
            "viralo ko parucī, rahiyo pāṁhiṁje ghara meṁ,",
            "jaṁhiṁ sāmī sāru sahī kiyo, saṁtani sāṁ saricī,",
            "kimāna jī kharicī, ɓadhī veṭho gaṁḍhi meṁ.",
        ],
        "hi": [
            "कोई विरला ही संतुष्ट होकर अपने असली आत्म-घर में टिक कर रहता है,",
            "जिसने संतों से घुल-मिलकर जीवन का सच्चा सार जान लिया, सामी कहते हैं,",
            "और उस सच्ची कमाई का पाथेय कसकर गाँठ में बाँध बैठा!",
        ],
        "en": [
            "Rare is the soul who stays contented inside her true Home,",
            "Reconciled with saints to nail down the real essence, says Saami—",
            "Tying up earned spiritual provisions snug in her travel-knot!",
        ],
        "poetic_hi": (
            "विरला कोई परुच रहा, अपने असली घर माँहि,\n"
            "संतों संग मिल सार समझा, कहीं भटका फिर नाहिं;\n"
            "सच्ची कमाई की खर्ची, गाँठ में बाँधी सामी ने—\n"
            "निश्चिंत बैठा मौज करे, सुख पाया सब नामी ने!"
        ),
        "poetic_en": (
            "Rare is the contented soul who rests at home inside,\n"
            "Befriending saints to seize the gist, says Saami, verified.\n"
            "Provisions earned in quiet truth stay knotted close and tight—\n"
            "No fear of running short when sunset turns the road to night."
        ),
        "explanation_hi": "संत-संग से प्राप्त आत्मबोध ऐसी सुरक्षित पूँजी है जो हर यात्रा में साथ रहती है।",
        "explanation_en": "Essence learned beside saints is reliable travel-food tied safely within.",
    },
    {
        "uid": "saami_sadh_sangat_alif_009",
        "sloka_num": 168,
        "orig_sloka_num": 9,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 78,
        "pdf_page": 298,
        "variants_note": "clean high-res scan on san_0570.pdf p.298",
        "lines_dev": [
            "जाॻी जंहिं कियो, सामी संगु साधूअ जो,",
            "तंहिंजो पिरंगीअ कीमत जान, काया पलटु थियो,",
            "सहजी अविदिया सिंधु कों, लंघे पारि पियो,",
            "ॾिसे कीन ॿियो, सुतह सिधा सरूप रे।",
        ],
        "lines_roman": [
            "jāg̱ī jaṁhiṁ kiyo, sāmī saṁgu sādhūa jo,",
            "taṁhiṁjo piraṁgīa kīmata jāna, kāyā palaṭu thiyo,",
            "sahajī avidiyā siṁdhu koṁ, laṁghe pāri piyo,",
            "ɗise kīna ɓiyo, sutaha sidhā sarūpa re.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने जागकर सच्चे साधु का संग कर लिया,",
            "उसका मानो पारखी कीमियागर की रसायन-क्रिया जैसा कायापलट हो गया,",
            "वह सहज ही अविद्या के सागर को पार कर उस पार जा पहुँचा,",
            "और अब उसे उस सिद्ध अद्वैत स्वरूप के सिवा कुछ भी दूसरा नहीं दिखता!",
        ],
        "en": [
            "Whoever woke and kept a true saint's company, says Saami,",
            "Underwent a full overhaul like an alchemist's bright craft;",
            "Easily crossing past ignorance's ocean onto solid shore,",
            "He sees nothing else apart from that pure, perfected Being!",
        ],
        "poetic_hi": (
            "जागकर जिसने किया, साधु का सच्चा संग,\n"
            "कीमियागर के रसायन सा, बदल गया सब अंग;\n"
            "अविद्या-सागर सहज तरा, सामी पहुँचा उस पार—\n"
            "सिद्ध सरूप के बिना, दिखे न कुछ संसार!"
        ),
        "poetic_en": (
            "The hour someone wakes to keep a genuine saint's embrace,\n"
            "An alchemist's bright transformation turns iron gold with grace.\n"
            "Crossing ignorance's tide with ease, says Saami, free of fuss—\n"
            "He sees no second thing outside that Formless Luminous."
        ),
        "explanation_hi": "सत्संग कीमीयागरी की तरह पुराने स्वभाव को पूरी तरह बदलकर अद्वैत दृष्टि दे देता है।",
        "explanation_en": "True company acts like quiet alchemy, transforming the seeker until only the One appears.",
    },
    {
        "uid": "saami_sadh_sangat_alif_010",
        "sloka_num": 169,
        "orig_sloka_num": 10,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 79,
        "pdf_page": 299,
        "variants_note": "clean high-res scan on san_0570.pdf p.299; footnote 1 glosses khata-makhati=valor (commotion)",
        "lines_dev": [
            "कूड़ी खट मखटि, दरि दरि दीवाननि जान,",
            "सामी संगि साधूअ जी, मन पांहिंजे खे मटि,",
            "अहिड़ो वेलो हति, मोटी ईंदुइ कीनकी।",
        ],
        "lines_roman": [
            "kūṛī khaṭa makhaṭi, dari dari dīvānani jāna,",
            "sāmī saṁgi sādhūa jī, mana pāṁhiṁje khe maṭi,",
            "ahiṛo velo hati, moṭī īṁdui kīnakī.",
        ],
        "hi": [
            "बाहर की सारी भागदौड़ और कोलाहल तो दीवानों जैसा द्वार-द्वार भटकना भर है,",
            "सामी कहते हैं, साधु के संग में जुड़कर अपने मन को बदल डालो,",
            "क्योंकि ऐसा अमूल्य अवसर यहाँ लौटकर फिर कभी नहीं मिलने वाला!",
        ],
        "en": [
            "Empty hustle and bustle is just madmen chasing door to door;",
            "Inside a saint's company transform your mind, says Saami—",
            "An hour like this will never circle back your way again!",
        ],
        "poetic_hi": (
            "झूठी खट-पट दुनिया की, द्वार-द्वार दीवानी दौड़,\n"
            "साधु-संग में सामी कहें, मन की आदत को मोड़;\n"
            "ऐसा वेलो यहाँ मिला, फिर न आएगा लौट—\n"
            "आज ही सँभाल ले बात, छोड़ सब कोरी ओट!"
        ),
        "poetic_en": (
            "False racket sends the frantic crowd knocking from door to door;\n"
            "Beside a saint transform your mind, says Saami, at its core.\n"
            "An opening like this right here will never roll back round—\n"
            "Trade noisy chasing now for peace while steady ears are found."
        ),
        "explanation_hi": "संसार के व्यर्थ कोलाहल को छोड़कर यही दुर्लभ क्षण मन को रूपांतरित करने के काम लाओ।",
        "explanation_en": "Skip frantic door-to-door noise; use this fleeting hour in good company to change the mind.",
    },
    {
        "uid": "saami_sadh_sangat_alif_011",
        "sloka_num": 170,
        "orig_sloka_num": 11,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 79,
        "pdf_page": 299,
        "variants_note": "clean high-res scan on san_0570.pdf p.299",
        "lines_dev": [
            "कढ़ी पाणु करे, संगति साधू जन जी,",
            "वचन अमोल ॿुधी करे, हिरदे मंझि धरे,",
            "अविद्या सिंधु तरी, सामी सम विसाह सां।",
        ],
        "lines_roman": [
            "kaḍhī pāṇu kare, saṁgati sādhū jana jī,",
            "vacana amola ɓudhī kare, hirade maṁjhi dhare,",
            "avidiyā siṁdhu tarī, sāmī sama visāha sāṁ.",
        ],
        "hi": [
            "स्वयं को सांसारिक उलझनों से बाहर निकालकर जो साधु-जनों की संगति करता है,",
            "उनके अमूल्य वचन सुनकर उन्हें गहराई से अपने हृदय में धारण करता है,",
            "वह, सामी कहते हैं, समता और विश्वास के साथ अविद्या-सागर पार कर जाता है!",
        ],
        "en": [
            "Stepping clear of tangles to join the company of noble saints,",
            "Listening to priceless words and tucking them deep inside the heart—",
            "He sails past ignorance's ocean in even trust, says Saami!",
        ],
        "poetic_hi": (
            "भीड़ से खुद को खींचकर, कर ले साधू-संग,\n"
            "अमोल वचन सुन उर धर, चढ़े प्रेम का रंग;\n"
            "समता और विश्वास से, सामी अविद्या-सिंधु तर—\n"
            "सहज किनारे जा लगे, बिना किसी भी डर!"
        ),
        "poetic_en": (
            "Pulling yourself out of the crowd to sit beside true saints,\n"
            "Hearing rare words and holding them indoors without complaints—\n"
            "With balanced trust, says Saami, you clear ignorance's sea,\n"
            "Landing clean on quiet shore, untroubled, whole, and free."
        ),
        "explanation_hi": "संत-वचनों को केवल सुनकर नहीं, हृदय में सहेजने से ही अविद्या का सागर पार होता है।",
        "explanation_en": "Listening matters most when priceless words are treasured inside with steady trust.",
    },
    {
        "uid": "saami_sadh_sangat_alif_012",
        "sloka_num": 171,
        "orig_sloka_num": 12,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 79,
        "pdf_page": 299,
        "variants_note": "clean high-res scan on san_0570.pdf p.299; footnotes gloss heetu=pyar, advaitu=wahdat",
        "lines_dev": [
            "हरि भगतनि सां हीतु, कियो जंहिं कलिपत रे,",
            "सो जाॻी अविद्या निंद मूं, सहजी थियो सुचेतु,",
            "पाई पदु अद्वेतु, सामी चढ़ियो सीर ते।",
        ],
        "lines_roman": [
            "hari bhagatani sāṁ hītu, kiyo jaṁhiṁ kalipata re,",
            "so jāg̱ī avidiyā niṁda mūṁ, sahajī thiyo sucetu,",
            "pāī padu advetu, sāmī caṛhiyo sīra te.",
        ],
        "hi": [
            "जिसने किसी कल्पना या स्वार्थ के बिना हरि-भक्तों से सच्चा प्रेम किया,",
            "वह अविद्या की गहरी नींद से जागकर सहज ही सचेत और सावधान हो गया,",
            "और, सामी कहते हैं, अद्वैत का पद पाकर जीवन की मुख्य धारा पर आरूढ़ हो गया!",
        ],
        "en": [
            "Whoever loved God's devotees without a single ulterior motive,",
            "Woke from ignorance's deep sleep into effortless alertness;",
            "Winning the non-dual state, he rode the main midstream, says Saami!",
        ],
        "poetic_hi": (
            "हरि-भक्तों से प्रेम किया, बिन किसी कपट-आश,\n"
            "अविद्या-निंद से जागकर, पाया सहज प्रकाश;\n"
            "अद्वैत का पद पा लिया, सामी चढ़ा सिरमौर—\n"
            "गहरी धारा जीत ली, मिटा द्वैत का दौर!"
        ),
        "poetic_en": (
            "Who loved God's friends with zero twist or hidden side-agenda,\n"
            "Shook off ignorance's sleep in effortless wakeful splendor.\n"
            "Winning the undivided place, says Saami, calm and bright—\n"
            "He rides the river's deepest current straight into the Light."
        ),
        "explanation_hi": "निष्काम भक्ति और भक्तों का प्रेम अविद्या की नींद तोड़कर अद्वैत की ऊँचाई तक पहुँचाता है।",
        "explanation_en": "Agenda-free love for devotees breaks ignorance's sleep and opens non-dual clarity.",
    },
    {
        "uid": "saami_sadh_sangat_alif_013",
        "sloka_num": 172,
        "orig_sloka_num": 13,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 80,
        "pdf_page": 300,
        "variants_note": "clean high-res scan on san_0570.pdf p.300; footnote 1 notes variant matayaini mana ton",
        "lines_dev": [
            "कियो जंहिं सतसंगु, पाणु कढ़ी परतीति सां,",
            "सामी सो सीतलु थियो, लुअनि लुअनि लाई रंगु,",
            "मीटियाइनि मस्तक तों, वरधाता जो अंगु,",
            "पाई प्रिम पलंगु, सुम्हियो सुखपति सेज ते।",
        ],
        "lines_roman": [
            "kiyo jaṁhiṁ satasaṁgu, pāṇu kaḍhī paratīti sāṁ,",
            "sāmī so sītalu thiyo, luani luani lāī raṁgu,",
            "mīṭiyāini mastaka toṁ, varadhātā jo aṁgu,",
            "pāī prima palaṁgu, sumhiyo sukhapati seja te.",
        ],
        "hi": [
            "जिसने अपने आपको भरोसा करके सत्संग से जोड़ लिया,",
            "सामी कहते हैं, उसके रोम-रोम में प्रेम-रंग चढ़ गया और वह परम शीतल हो गया;",
            "उसने अपने माथे से विधाता की पुरानी लकीर तक मिटा दी,",
            "और प्रेम का पलंग बिछाकर आनंद-स्वामी की सेज पर सुख से विश्राम किया!",
        ],
        "en": [
            "Whoever stepped forward in trust and joined good company,",
            "Grew cool as that bright dye soaked every pore, says Saami;",
            "Erasing Destiny's old mark straight off his forehead—",
            "He spread love's couch and rested easy on the Lord of Joy's bed!",
        ],
        "poetic_hi": (
            "पाण समेट विश्वास से, किया जिसने सतसंग,\n"
            "रोम-रोम में रँग गया, शीतल पावन रंग;\n"
            "मिटा विधाता का लिखा, सामी माथे से लेख—\n"
            "प्रेम-पलंग पर सो गया, सुखपति के संग देख!"
        ),
        "poetic_en": (
            "Stepping forward in quiet trust into true company,\n"
            "Each pore soaked in a cooling dye, says Saami, utterly free.\n"
            "He scrubbed Fate's old handwriting completely off his brow—\n"
            "Sleeping sound on Love's own bed beside the Blissful now."
        ),
        "explanation_hi": "सत्संग के गहरे रंग में रोम-रोम भीगने पर प्रारब्ध का भय मिटता है और सहज विश्राम मिलता है।",
        "explanation_en": "Deeply soaked in holy company, even destiny's old stamp fades into peaceful rest.",
    },
    {
        "uid": "saami_sadh_sangat_alif_014",
        "sloka_num": 173,
        "orig_sloka_num": 14,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 80,
        "pdf_page": 300,
        "variants_note": "clean high-res scan on san_0570.pdf p.300",
        "lines_dev": [
            "साधूअ संगि सफलु, जनमु थियो तंहिं जन जो,",
            "जाॻी कढियो जंहिं जीअ मूं, सामी ममता मलु,",
            "कंहिं सां करे कीनकी, कूड़ु कपटु वलु छलु,",
            "सदाईं सीतलु, रहे पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "sādhūa saṁgi safalu, janamu thiyo taṁhiṁ jana jo,",
            "jāg̱ī kaḍhiyo jaṁhiṁ jīa mūṁ, sāmī mamatā malu,",
            "kaṁhiṁ sāṁ kare kīnakī, kūṛu kapaṭu valu chalu,",
            "sadāīṁ sītalu, rahe pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "साधु के संग में उस मनुष्य का जीवन सचमुच सफल हो गया,",
            "जिसने जागकर अपने जी से ममता का मैल बाहर निकाल दिया, सामी कहते हैं;",
            "अब वह किसी के साथ भी झूठ, कपट, टेढ़ापन या छल नहीं करता,",
            "और सदा शांत-शीतल होकर अपने सहज हाल में रहता है!",
        ],
        "en": [
            "Beside a saint that person's birth truly bore its fruit,",
            "Waking to scrub clinging's dirt straight out of the heart, says Saami;",
            "He plays no falsehood, guile, twist, or trick with anyone—",
            "Forever cool and calm inside his own natural state!",
        ],
        "poetic_hi": (
            "साधु-संग से हो गया, सफल जनम भरपूर,\n"
            "जागकर जिसने किया, ममता-मैल को दूर;\n"
            "छल-कपट न करे किसी से, रहे सदा ही शीतल—\n"
            "सामी अपने हाल में, जैसे निर्मल जल!"
        ),
        "poetic_en": (
            "Beside a saint that human birth ripened completely true,\n"
            "Scrubbing possessive soot away, says Saami, fresh as dew.\n"
            "No crooked play, deceit, or guile marks how he treats his kin—\n"
            "Forever cool and steady-eyed, he rests right where he's been."
        ),
        "explanation_hi": "सफल साधना की सबसे सीधी पहचान छल-कपट से मुक्ति और सदा शांत, सरल आचरण है।",
        "explanation_en": "True fulfillment shows plainly in honest conduct, zero guile, and steady inner coolness.",
    },
    {
        "uid": "saami_sadh_sangat_alif_015",
        "sloka_num": 174,
        "orig_sloka_num": 15,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 80,
        "pdf_page": 300,
        "variants_note": "clean high-res scan on san_0570.pdf p.300; footnotes gloss sarabangu & abhangu",
        "lines_dev": [
            "कियो जंहिं सति संगु, प्रिम प्रीति परतीति सां,",
            "तंहिं सामी लधो घर मूं, बिना अखर अंगु,",
            "जो करे कपे कीनकी, सीतलु अऊं सरबंगु,",
            "अहिड़ो रंगु अभंगु, पाई परुचो पाण में।",
        ],
        "lines_roman": [
            "kiyo jaṁhiṁ sati saṁgu, prima prīti paratīti sāṁ,",
            "taṁhiṁ sāmī ladho ghara mūṁ, binā akhara aṁgu,",
            "jo kare kape kīnakī, sītalu aūṁ sarabaṁgu,",
            "ahiṛo raṁgu abhaṁgu, pāī paruco pāṇa meṁ.",
        ],
        "hi": [
            "जिसने प्रेम, प्रीति और विश्वास से सच्चा सत्संग किया,",
            "उसने अपने ही भीतर, सामी कहते हैं, अक्षर-रहित अखंड स्वरूप को पा लिया—",
            "जो कभी कटता-टूटता नहीं, परम शीतल और सर्वांगीण है;",
            "ऐसा अटूट रंग पाकर वह अपने आप में ही तृप्त हो गया!",
        ],
        "en": [
            "Whoever kept true company with love, fondness, and trust,",
            "Found the wordless, letterless Presence right at home, says Saami—",
            "Uncuttable, cool, and filling every limb alike;",
            "Soaked in that unbroken dye, he rests fulfilled within himself!",
        ],
        "poetic_hi": (
            "प्रीत-भरोसे जिसने किया, सच्चा सतसंग मेल,\n"
            "अक्षर-बिन अखंड लखा, निज घर ही में खेल;\n"
            "शीतल और सर्वांग है, टूटता न वह रंग—\n"
            "सामी परुचो पाण में, एकरस और अभंग!"
        ),
        "poetic_en": (
            "Who joined true saints with fondness, trust, and steady heart,\n"
            "Discovered at home the wordless mark no blade could split apart.\n"
            "Cool through every single limb, unbroken stays that dye—\n"
            "Fulfilled inside himself, says Saami, calm beneath the sky."
        ),
        "explanation_hi": "प्रेम और विश्वास से किया गया सत्संग भीतर ही अक्षर-रहित और अटूट शांति खोल देता है।",
        "explanation_en": "Trusting company reveals an unbroken, wordless coolness right inside one's own house.",
    },
    {
        "uid": "saami_sadh_sangat_alif_016",
        "sloka_num": 175,
        "orig_sloka_num": 16,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 81,
        "pdf_page": 301,
        "variants_note": "clean high-res scan on san_0570.pdf p.301",
        "lines_dev": [
            "कियो जंहिं सति संगु, पाणु कढ़ी परतीति सां,",
            "सहजी तंहिं सा पुरस खे, लॻो आतम रंगु,",
            "मीटियाइनि मस्तक तों, वरधाता जो अंगु,",
            "सामी थियो सरबंगु, ॾिसी सार सरूप खे।",
        ],
        "lines_roman": [
            "kiyo jaṁhiṁ sati saṁgu, pāṇu kaḍhī paratīti sāṁ,",
            "sahajī taṁhiṁ sā purasa khe, lag̱o ātama raṁgu,",
            "mīṭiyāini mastaka toṁ, varadhātā jo aṁgu,",
            "sāmī thiyo sarabaṁgu, ɗisī sāra sarūpa khe.",
        ],
        "hi": [
            "जिसने अपने आपको साधकर विश्वास से सत्संग किया,",
            "उस महापुरुष को सहज ही आत्मिक आनंद का रंग चढ़ गया,",
            "उसने माथे से विधाता के लिखे को भी मिटा डाला,",
            "और, सामी कहते हैं, सार-स्वरूप के दर्शन कर वह सर्वव्यापी समदृष्टा बन गया!",
        ],
        "en": [
            "Whoever stepped into true company with quiet trust,",
            "Effortlessly caught the Self's bright tint—a noble soul indeed;",
            "Wiping Destiny's old script clean off his forehead,",
            "He grew whole and all-pervading, beholding the Essential Form, says Saami!",
        ],
        "poetic_hi": (
            "पाण निकाल विश्वास से, सत्संग कीन्हो आय,\n"
            "सहज चढ़ा उस पुरुष को, आतम-रंग सवाय;\n"
            "मिटा दिया मस्तक लिखा, सामी देखा सार-सरूप—\n"
            "सर्वांगीण एक हो गया, छाया आनंद अनूप!"
        ),
        "poetic_en": (
            "Stepping up in faithful trust to share the saints' embrace,\n"
            "The color of the Self soaked through his soul with easy grace.\n"
            "Wiping Fate's old signature clean across his brow—\n"
            "Beholding Essence, says Saami, he fills all limbs right now."
        ),
        "explanation_hi": "आत्म-स्वरूप के साक्षात्कार से प्रारब्ध का भय मिटता है और चेतना सर्वांगीण समता पा लेती है।",
        "explanation_en": "Seeing the Essential Form frees one from destiny's script into all-embracing poise.",
    },
    {
        "uid": "saami_sadh_sangat_alif_017",
        "sloka_num": 176,
        "orig_sloka_num": 17,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 81,
        "pdf_page": 301,
        "variants_note": "clean high-res scan on san_0570.pdf p.301; footnote 1 glosses chinta=fikr",
        "lines_dev": [
            "जनिनि कियो क़ुरबानु, तनु मनु धनु सतसंग तों,",
            "चितु तनिनि जो चिंता कों, सहजी थियो निरबानु,",
            "चीटीअ अऊं कुंजर में, ॾिसनि पांहिंजो पाणु,",
            "सामी तनिनि साणु, मिली मुकति थिया केतिरा।",
        ],
        "lines_roman": [
            "janini kiyo qurbānu, tanu manu dhanu satasaṁga toṁ,",
            "citu tanini jo ciṁtā koṁ, sahajī thiyo nirabānu,",
            "cīṭīa aūṁ kuṁjara meṁ, ɗisani pāṁhiṁjo pāṇu,",
            "sāmī tanini sāṇu, milī mukati thiyā ketirā.",
        ],
        "hi": [
            "जिन्होंने सत्संग पर अपना तन, मन और धन सब न्योछावर कर दिया,",
            "उनका चित्त सब चिंताओं से मुक्त होकर सहज ही निर्वाण-शांत हो गया;",
            "वे चींटी और हाथी दोनों में अपना ही स्वरूप देखते हैं,",
            "और, सामी कहते हैं, उनके साथ मिलकर न जाने कितने लोग मुक्त हो गए!",
        ],
        "en": [
            "Those who offered body, mind, and wealth to good company,",
            "Saw their minds slip effortlessly free from worry into calm;",
            "They spot their very own Self in ant and elephant alike—",
            "And countless souls won freedom walking beside them, says Saami!",
        ],
        "poetic_hi": (
            "तन-मन-धन न्योछावर किया, सत्संग के द्वार,\n"
            "चिंता से चित्त मुक्त हो, पाया सहज निस्तार;\n"
            "चींटी और गजराज में, देखें एक ही आप—\n"
            "सामी उनके संग से, तर गए जीव अपार!"
        ),
        "poetic_en": (
            "Those who laid down body, mind, and wealth before true saints,\n"
            "Felt anxious thought evaporate in stillness past constraints.\n"
            "They glimpse their own reflection inside ant and elephant—\n"
            "And countless seekers broke free, says Saami, in their tent."
        ),
        "explanation_hi": "सर्वस्व समर्पण से चिंता शांत होती है और समदृष्टि का प्रकाश दूसरों को भी मुक्त कर देता है।",
        "explanation_en": "Wholehearted offering quiets worry and radiates even vision that liberates many.",
    },
    {
        "uid": "saami_sadh_sangat_alif_018",
        "sloka_num": 177,
        "orig_sloka_num": 18,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 81,
        "pdf_page": 301,
        "variants_note": "clean high-res scan on san_0570.pdf p.301",
        "lines_dev": [
            "जंहीं जन कियो, समुझी संगु साधूअ जो,",
            "तंहिंखे रहियो कोनको, करणो करमु ॿियो,",
            "सामी संसे भरम कों, लंघे पारि पियो,",
            "सुतह सिधि थियो, कारजु लोक परिलोक जो।",
        ],
        "lines_roman": [
            "jaṁhīṁ jana kiyo, samujhī saṁgu sādhūa jo,",
            "taṁhiṁkhe rahiyo konako, karaṇo karamu ɓiyo,",
            "sāmī saṁse bharama koṁ, laṁghe pāri piyo,",
            "sutaha sidhi thiyo, kāraju loka pariloka jo.",
        ],
        "hi": [
            "जिस समझदार व्यक्ति ने पूरी सूझ के साथ साधु का संग कर लिया,",
            "उसके लिए अब कोई दूसरा कर्म या भटकाव बाक़ी नहीं रह जाता,",
            "सामी कहते हैं, वह संशय और भ्रम को पार कर उस पार पहुँच जाता है,",
            "और इस लोक तथा परलोक के उसके सारे काम सहज ही सिद्ध हो जाते हैं!",
        ],
        "en": [
            "Whoever thoughtfully chose the company of a true saint,",
            "Has zero leftover duties or frantic chores left to chase;",
            "Crossing cleanly past doubt and illusion, says Saami,",
            "Both this world's work and the next fall smoothly into place!",
        ],
        "poetic_hi": (
            "समझ-बूझकर जिसने किया, साधूअ का सच्चा संग,\n"
            "कोई करम न बाक़ी रहा, मिटा संशय का जंग;\n"
            "भ्रम के पार निकल गया, सामी सहज सुजान—\n"
            "लोक और परलोक के, सधे सभी सामान!"
        ),
        "poetic_en": (
            "Whoever knowingly stepped in beside a saint of worth,\n"
            "Left behind no extra chores to scramble through on earth.\n"
            "Past every doubt and phantom fog, says Saami, safe and free—\n"
            "Tasks of this world and the next succeed effortlessly."
        ),
        "explanation_hi": "सच्चे सत्संग से संशय का मूल कट जाता है और लौकिक-पारलौकिक जीवन सहज संवर जाता है।",
        "explanation_en": "Knowing saintly company ends anxious striving and harmonizes both worldly and inner life.",
    },
    {
        "uid": "saami_sadh_sangat_alif_019",
        "sloka_num": 178,
        "orig_sloka_num": 19,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 82,
        "pdf_page": 302,
        "variants_note": "clean high-res scan on san_0570.pdf p.302",
        "lines_dev": [
            "परुची जंहिं पियासी, साधूअ जो संगु कियो,",
            "सहजी थियो सामी चए, तंहिंजो पटु पासी,",
            "अंदर बाहर नभ जान, साखी सम पासी,",
            "फिरी ना फासी, अविद्या जी अहंकार में।",
        ],
        "lines_roman": [
            "parucī jaṁhiṁ piyāsī, sādhūa jo saṁgu kiyo,",
            "sahajī thiyo sāmī cae, taṁhiṁjo paṭu pāsī,",
            "aṁdara bāhara nabha jāna, sākhī sama pāsī,",
            "firī nā fāsī, avidiyā jī ahaṁkāra meṁ.",
        ],
        "hi": [
            "जिस सच्चे प्यासे ने प्रसन्न होकर साधु का संग किया,",
            "सामी कहते हैं, उसके आगे पड़ा भ्रम का परदा सहज ही एक ओर हट गया;",
            "आकाश की तरह भीतर और बाहर उसे एक ही समदर्शी साक्षी दिखता है,",
            "और अब वह फिर कभी अविद्या के अहंकार में नहीं फँसता!",
        ],
        "en": [
            "Whoever thirsted sincerely and happily kept a saint's company,",
            "Saw the veil slide effortlessly aside, says Saami;",
            "Like the sky, one Witness fills inside and outside alike—",
            "He never wanders back to get trapped in ignorance's ego!",
        ],
        "poetic_hi": (
            "सच्ची प्यास से जिसने, किया साधु का संग,\n"
            "परदा सहज ही हट गया, खुला ज्ञान-उमंग;\n"
            "नभ-सा बाहर-भीतर साखी, देखे सम सब ओर—\n"
            "फिर न फँसे अविद्या में, सामी अहंकार-डोर!"
        ),
        "poetic_en": (
            "Thirsting deeply, gladly stepping by a saintly guide,\n"
            "He watched the heavy curtain pull itself clean to the side.\n"
            "Like sky, one Witness spreads indoors and out on every rim—\n"
            "Ignorance's pride, says Saami, never snags hold of him."
        ),
        "explanation_hi": "सच्ची प्यास और सत्संग से भीतर-बाहर आकाश जैसा अभेद दिखने लगता है और अहंकार का जाल नहीं लौटता।",
        "explanation_en": "Sincere thirst in good company opens sky-like oneness and keeps ego's net from closing again.",
    },
    {
        "uid": "saami_sadh_sangat_alif_020",
        "sloka_num": 179,
        "orig_sloka_num": 20,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 82,
        "pdf_page": 302,
        "variants_note": "clean high-res scan on san_0570.pdf p.302",
        "lines_dev": [
            "न की खटी आईं, लखी नींदें साणु,",
            "नाहक़ु माया मोह में, चो पाणु पचाईं,",
            "मिली साध संगति सां, मुंहु मढ़ीअ पाईं,",
            "मतां पछताईं, अंत समे सामी चए।",
        ],
        "lines_roman": [
            "na kī khaṭī āīṁ, lakhī nīṁdeṁ sāṇu,",
            "nāhaqu māyā moha meṁ, co pāṇu pacāīṁ,",
            "milī sādha saṁgati sāṁ, muṁhu maṛhīa pāīṁ,",
            "matāṁ pachatāīṁ, aṁta same sāmī cae.",
        ],
        "hi": [
            "न तो तू कुछ कमाकर आया था और न लाखों की दौलत साथ ले जाएगा,",
            "फिर व्यर्थ ही माया के मोह में पड़कर अपने आपको क्यों जला रहा है?",
            "साधु-संगति में मिलकर संत की कुटिया की ओर अपना मुख मोड़ ले—",
            "सामी कहते हैं, कहीं अंत समय में पछताना न पड़े!",
        ],
        "en": [
            "You earned nothing on the way in, nor will you pack a fortune out;",
            "Why burn yourself to ash chasing maya's attachment in vain?",
            "Join good saints and turn your face toward their quiet hut—",
            "Lest you end up regretting it at the final hour, says Saami!",
        ],
        "poetic_hi": (
            "न कुछ कमाकर आया था, न लाखों संग ले जाए,\n"
            "नाहक माया-मोह में, क्यों अपना जी जलाए?\n"
            "साधु-संग में चल मिलो, कुटिया ओर मुँह मोड़—\n"
            "सामी अंत न पछताना, व्यर्थ भरोसा छोड़!"
        ),
        "poetic_en": (
            "Empty-handed you walked in, no lakhs ride out with you;\n"
            "Why roast yourself for maya's charm, chasing what won't come true?\n"
            "Seek out saints and turn your face toward their quiet lane—\n"
            "Lest your final hour, says Saami, arrive in bitter pain."
        ),
        "explanation_hi": "न कुछ साथ आया था न जाएगा—इसलिए समय रहते संतों की शरण पकड़ना ही समझदारी है।",
        "explanation_en": "Nothing comes or leaves with us; turning early toward wise company spares final regret.",
    },
    {
        "uid": "saami_sadh_sangat_alif_021",
        "sloka_num": 180,
        "orig_sloka_num": 21,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 82,
        "pdf_page": 302,
        "variants_note": "clean 3-line variant of #20 on san_0570.pdf p.302",
        "lines_dev": [
            "नाहक़ु माया मोह में, पचाईं चो पाणु,",
            "मुंहु मढ़ीअ पाई करे, मिली साधनि साणु,",
            "मतां पछताईं पाणु, अंत समे सामी चए।",
        ],
        "lines_roman": [
            "nāhaqu māyā moha meṁ, pacāīṁ co pāṇu,",
            "muṁhu maṛhīa pāī kare, milī sādhani sāṇu,",
            "matāṁ pachatāīṁ pāṇu, aṁta same sāmī cae.",
        ],
        "hi": [
            "माया के झूठे मोह में पड़कर तू व्यर्थ ही अपने आपको क्यों झुलसा रहा है?",
            "संतों की कुटिया की ओर अपना मुख करके सच्चे साधुओं से मिल जा,",
            "ताकि, सामी कहते हैं, अंतिम घड़ी में तुझे ख़ुद ही पछताना न पड़े!",
        ],
        "en": [
            "Why scorch yourself pointlessly inside maya's grasping love?",
            "Turn your face straight toward the hermitage and meet true saints,",
            "So you do not grieve over yourself when the end arrives, says Saami!",
        ],
        "poetic_hi": (
            "क्यों झुलसे व्यर्थ ही, माया के झूठे जाल?\n"
            "साधु-कुटिया की ओर चल, सुधार अभी निज हाल;\n"
            "संतों से मिल बैठ ले, छोड़ जगत का राग—\n"
            "सामी अंत न पछताए, समय रहते ही जाग!"
        ),
        "poetic_en": (
            "Why roast inside the futile grip of maya's grasping dream?\n"
            "Face the humble hermitage and join the saintly stream.\n"
            "Wake up now before you grieve over time you threw away—\n"
            "One hour beside a saint, says Saami, rescues the final day."
        ),
        "explanation_hi": "#20 का यह संक्षिप्त रूप सीधे चेतावनी देता है: मोह में जलने के बजाय अभी संतों की ओर मुड़ो।",
        "explanation_en": "This tight three-line call urges turning away from attachment toward saints before time runs out.",
    },
    {
        "uid": "saami_sadh_sangat_alif_022",
        "sloka_num": 181,
        "orig_sloka_num": 22,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 83,
        "pdf_page": 303,
        "variants_note": "clean high-res scan on san_0570.pdf p.303",
        "lines_dev": [
            "न की खटीं आईं, लखी नींदें साणु,",
            "नाहक़ु माया मोह में, पचाईं चो पाणु,",
            "मिली साध संगति सां, सहजी पाणु सिञाणु,",
            "मन जो भञी माणु, सामी ॾिसु सरूप खे।",
        ],
        "lines_roman": [
            "na kī khaṭīṁ āīṁ, lakhī nīṁdeṁ sāṇu,",
            "nāhaqu māyā moha meṁ, pacāīṁ co pāṇu,",
            "milī sādha saṁgati sāṁ, sahajī pāṇu siñāṇu,",
            "mana jo bhañī māṇu, sāmī ɗisu sarūpa khe.",
        ],
        "hi": [
            "न तू कुछ कमाकर आया और न लाखों साथ ले जाएगा,",
            "फिर व्यर्थ ही माया के मोह में ख़ुद को क्यों जलाता है?",
            "साधु-संगति में जुड़कर सहज ही अपने असली आप को पहचान ले,",
            "और मन का घमंड तोड़कर, सामी कहते हैं, सच्चे स्वरूप का दर्शन कर!",
        ],
        "en": [
            "You earned nothing coming in and pack no lakhs on the way out;",
            "Why keep roasting yourself in maya's clinging for no gain?",
            "Meet saintly company and recognize your true Self easily—",
            "Shattering the mind's pride, behold the real Form, says Saami!",
        ],
        "poetic_hi": (
            "न कुछ लेकर आया था, न लाखों जाएँ संग,\n"
            "नाहक माया-मोह में, जला रहा क्यों अंग?\n"
            "साधु-संग मिल बूझ ले, अपना असली आप—\n"
            "मन का मान मिटा के सामी, देख सरूप अमाप!"
        ),
        "poetic_en": (
            "You brought no bag of coins inside, and carry none away;\n"
            "Why burn inside desire's fire chasing what cannot stay?\n"
            "Step beside good saints and meet your own plain face with ease—\n"
            "Break mental pride, says Saami, and behold what truly is."
        ),
        "explanation_hi": "आत्म-पहचान का सीधा रास्ता है: धन-मोह की जलन छोड़कर सत्संग में मन का अभिमान तोड़ देना।",
        "explanation_en": "Knowing oneself starts by dropping vain striving, meeting saints, and breaking the mind's pride.",
    },
    {
        "uid": "saami_sadh_sangat_alif_023",
        "sloka_num": 182,
        "orig_sloka_num": 23,
        "sub_section": "Sadh Sangat Mahima (Alif)",
        "book_page": 83,
        "pdf_page": 303,
        "variants_note": "clean high-res scan on san_0570.pdf p.303; footnotes gloss bhasa=jana, asar=asta",
        "lines_dev": [
            "प्रीति अची पई, सामी सापुरसनि सां,",
            "ख़ासु ख़ज़ानो गियाति जो, छॾियो तनि ॾिई,",
            "वैरी रहियो कोनको, थिया सजण सबेई,",
            "भास पली विई, अविद्या भरम असार जी।",
        ],
        "lines_roman": [
            "prīti acī paī, sāmī sāpurusani sāṁ,",
            "khāsu khazāno giyāti jo, chaɗiyo tani ɗiī,",
            "vairī rahiyo konako, thiyā sajaṇa sabeī,",
            "bhāsa palī viī, avidiyā bharama asāra jī.",
        ],
        "hi": [
            "सामी कहते हैं, जब सच्चे महापुरुषों से प्रेम जुड़ गया,",
            "तब उन्होंने ज्ञान का अपना ख़ास ख़ज़ाना खुलकर दे दिया;",
            "अब कोई भी दुश्मन न रहा—सबके सब अपने मित्र बन गए,",
            "और अविद्या व असार भ्रम की सारी झूठी झलक मिट गई!",
        ],
        "en": [
            "Once warm love sparked beside those noble souls, says Saami,",
            "They handed over wisdom's private treasure chest wide open;",
            "Not a single enemy stayed behind—all turned into close friends—",
            "And every false impression of ignorance and illusion dissolved!",
        ],
        "poetic_hi": (
            "प्रीत हुई सापुरुष से, सामी भई निहाल,\n"
            "ख़ास ख़ज़ाना ज्ञान का, सौंप दिया तत्काल;\n"
            "शत्रु कोई रहा नहीं, सब बन गए हैं मीत—\n"
            "अविद्या-भ्रम की छाया मिटी, साँची आई प्रीत!"
        ),
        "poetic_en": (
            "The moment love sparked warm beside the noble ones of truth,\n"
            "They gave away their treasure chest of wisdom, raw and smooth.\n"
            "No enemy remained on earth; all turned to friends on sight—\n"
            "Ignorance's hollow fog dissolved completely in the light."
        ),
        "explanation_hi": "संतों से प्रेम जुड़ते ही ज्ञान का ख़ज़ाना मिलता है, शत्रुता मिटती है और असार भ्रम ढह जाता है।",
        "explanation_en": "Love for noble souls opens wisdom's treasure, turns foes into friends, and clears illusion.",
    },
]
