#!/usr/bin/env python3
"""Batch 5.10k: Ashiq (Be) #22-32 (san_0570.pdf pp.773-776, book pp.264-267, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
Sequential sloka_num: 228..238 (preserving orig_sloka_num: 22..32).
11 visually proofed slokas; includes CHAPTER_META_OVERRIDE marking 'ishq_ashiq'
COMPLETE at 238 authenticated slokas (Ishq 87 + Ashiq 151; Alif #49-51 deferred)!
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

CHAPTER_META_OVERRIDE: dict = {
    "title": "इश्क़ / आशिक़ (Ishq & Ashiq — Love and the Lover)",
    "theme": "इश्क़-अक्ल अद्वैत, ससी, दीमक-काठ, तख़्त-ए-ताऊस, मल्हार देश, बेगमपुरा, 'अखिन मंझि अखियूं', ढोल या समाधि के 238 प्रमाणित श्लोक।",
    "theme_en": "238 authenticated slokas on Ishq & Ashiq: love-reason unity, Sasui, Peacock Throne, Begampura, 'eyes inside eyes', 'beat the drum or rest in samadhi', and fearless non-dual surrender.",
    "source_ref": "san_0570 Part 2 (book pp.186-267, PDF pp.695-776): Ishq (Alif #1-67, Be #1-20) & Ashiq (Alif #1-122 excl. faded #49-51, Be #1-32)",
    "commentary": (
        "Complete Ishq & Ashiq chapter from san_0570 Part 2 (pp.695-776): 87 Ishq slokas (67 Alif + 20 Be) "
        "and 151 proofed Ashiq slokas (119 Alif, #49-51 p.741 deferred for Phase 6.1 + 32 Be) = 238 total. "
        "Highlights include love/reason as sun/shadow (Ishq #3-4), Sasui (#16), Peacock Throne (#50), "
        "single letter of love (#61), goat/lion (Be #6), Raga Bilaval (Be #16), rain-land Malhar (Ashiq #30), "
        "Ganga-Gaya-Mecca (#35), Begampura (#39, #106), Gorakhnath (#57), Holi (#66, Be #19), Manmohan's letter (#77), "
        "eyes-within-eyes (#90, #95, #105), drum-or-samadhi (#92), and mute-jaggery (#103)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_ashiq_be_022",
        "sloka_num": 228,
        "orig_sloka_num": 22,
        "sub_section": "Ashiq (Be)",
        "book_page": 264,
        "pdf_page": 773,
        "variants_note": "Part 2 Ashiq (Be) #22",
        "lines_dev": [
            "आशिक़ अजायब, मौजां करनि ममत री,",
            "सामी कियो जन सुरति खे, गगन मंझि गायब,",
            "हरदमु ॾिसी हिकड़ो, सिद्ध सच्चो साहिब,",
            "जंहिंजो मनु नाइब, हाजुरु रहे हुकम में।",
        ],
        "lines_roman": [
            "āśiqa ajāyaba, maujāṁ karani mamata rī,",
            "sāmī kiyo jana surati khe, gagana maṁjhi gāyaba,",
            "haradamu ɗisī hikaṛo, siddha sacco sāhiba,",
            "jaṁhiṁjo manu nāiba, hājuru rahe hukama meṁ.",
        ],
        "hi": [
            "ये अद्भुत आशिक़ बिना किसी ममता के परमानंद की मौजें मनाते हैं,",
            "सामी कहते हैं, उन्होंने अपनी सुरति को आकाश-शांति में विलीन कर दिया।",
            "वे हर पल एक ही सिद्ध और सच्चे स्वामी का दर्शन करते हैं,",
            "जिनका मन विनम्र प्रतिनिधि (नाइब) बनकर सदा उसी के हुक्म में उपस्थित रहता है।",
        ],
        "en": [
            "Wondrous lovers revel freely without a trace of clinging,",
            "Dissolving awareness, says Saami, inside the open sky.",
            "Every breath beholding the one perfected, truthful Master—",
            "Their mind attends as humble deputy under His command.",
        ],
        "poetic_hi": (
            "अद्भुत आशिक़ मौज करें बिना मोह-ममता,\n"
            "सामी सुरति विलीन करी गगन बीच समता;\n"
            "हरदम एक ही सिद्ध-सच्चा साहिब निहार—\n"
            "मन नाइब बन हुक्म में हाज़िर रहे हर बार।"
        ),
        "poetic_en": (
            "Wondrous lovers revel light, stripped free of grasping ties,\n"
            "Dissolving steady consciousness inside the empty skies.\n"
            "Every breath sees one perfected Master standing plain—\n"
            "Their humble heart waits deputy beneath His quiet reign."
        ),
        "explanation_hi": "'मनु नाइब'—मन जब स्वामी बनने की ज़िद छोड़कर प्रभु-हुक्म का विनम्र नाइब बनता है, तब हर पल आनंद रहता है।",
        "explanation_en": "Once the mind steps down to serve as deputy under God's will, joy flows without clinging.",
    },
    {
        "uid": "saami_ashiq_be_023",
        "sloka_num": 229,
        "orig_sloka_num": 23,
        "sub_section": "Ashiq (Be)",
        "book_page": 264,
        "pdf_page": 773,
        "variants_note": "Part 2 Ashiq (Be) #23",
        "lines_dev": [
            "आशिक़ अजायब, वाक बोलिनि वेदांत जा,",
            "चेते अते कुंचर में, सम ॾिसनि साहिबु,",
            "समझे को सामी चए, थी नेही नाइबु,",
            "जो गैरत सभु गायब, करे गियानि गगन में।",
        ],
        "lines_roman": [
            "āśiqa ajāyaba, vāka bolini vedāṁta jā,",
            "cete ate kuṁcara meṁ, sama ɗisani sāhibu,",
            "samajhe ko sāmī cae, thī nehī nāibu,",
            "jo gairata sabhu gāyaba, kare giyāni gagana meṁ.",
        ],
        "hi": [
            "ये अद्भुत आशिक़ वेदांत की गहन वाणी बोलते हैं,",
            "चींटी से लेकर विशाल हाथी तक में वे एक समान स्वामी को देखते हैं।",
            "सामी कहते हैं, कोई विनम्र प्रेमी प्रतिनिधि बनकर ही इसे समझ पाता है—",
            "जो ज्ञान के आकाश में सारा परायापन विलीन कर देता है।",
        ],
        "en": [
            "Astonishing lovers speak the deep words of Vedanta,",
            "Seeing the exact same Master in both ant and elephant.",
            "Understood, says Saami, only by the loving humble deputy—",
            "Who dissolves all otherness inside the sky of wisdom.",
        ],
        "poetic_hi": (
            "अजब आशिक़ बोलें वेदांत के सब वचन,\n"
            "चींटी और हाथी में एक साहिब देखें नयन;\n"
            "सामी समझे कोई विनम्र नेही नाइब आज—\n"
            "ज्ञान-गगन में गैर सब गायब हुआ समाज।"
        ),
        "poetic_en": (
            "Rare lovers carry Vedanta's bright teaching on their tongue,\n"
            "Spotting one Lord evenly in ant and elephant young.\n"
            "Grasped only by a loving steward gentle to the core—\n"
            "All strangeness vanishes in sky where wisdom shuts the door."
        ),
        "explanation_hi": "'चेते अते कुंचर में'—चींटी और हाथी में समान ईश्वर-दर्शन ही वेदांत की व्यावहारिक कसौटी है।",
        "explanation_en": "Seeing one Master alike in ant and elephant proves Vedanta lived, not merely quoted.",
    },
    {
        "uid": "saami_ashiq_be_024",
        "sloka_num": 230,
        "orig_sloka_num": 24,
        "sub_section": "Ashiq (Be)",
        "book_page": 264,
        "pdf_page": 773,
        "variants_note": "fn.1 ghaṭṭī (pot/vessel); Part 2 Ashiq (Be) #24",
        "lines_dev": [
            "आशिक ऐनि असील, पासे थियनि न बीअ कों,",
            "जनखे ॾिनी सतगुरूअ, विझी रमज़ रंगील,",
            "पीयनि पियारनि ब्रह्म रसु, सामी साफ़ सबील,",
            "दिल जा सभु दलील, मिटाई माहिलु थिया।",
        ],
        "lines_roman": [
            "āśika aini asīla, pāse thiyani na bīa koṁ,",
            "janakhe ɗinī satagurūa, vijhī ramaja raṁgīla,",
            "pīyani piyārani brahma rasu, sāmī sāpha sabīla,",
            "dila jā sabhu dalīla, miṭāī māhilu thiyā.",
        ],
        "hi": [
            "ये सच्चे और खांटी आशिक़ कभी किसी दूसरे की ओर नहीं मुड़ते,",
            "जिन्हें सतगुरु ने रंगीली रहस्य-वाणी प्रदान कर दी है।",
            "सामी कहते हैं, निर्मल प्याऊ की तरह वे ब्रह्म-रस स्वयं पीते और दूसरों को पिलाते हैं,",
            "और दिल के सारे तर्क-दलील मिटाकर महासागर में बस जाते हैं।",
        ],
        "en": [
            "Well-bred, genuine lovers never turn aside to a rival,",
            "Given the vivid secret clue directly by their Guru.",
            "Like a clean wayside fountain, they drink and pour Brahma's nectar—",
            "Erasing every argument of mind to settle home inside.",
        ],
        "poetic_hi": (
            "सच्चे असील आशिक़ न मुड़ें दूजी किसी राह,\n"
            "सतगुरु दे गए उन्हें रंगीला रमज़-उजाह;\n"
            "निर्मल प्याऊ बन पिएं-पिलाएं ब्रह्म-रस धार—\n"
            "दिल के सब दलील मिटा बसे सामी पार।"
        ),
        "poetic_en": (
            "True-bred lovers keep their faces fixed past rival noise,\n"
            "Entrusted with the Guru's bright clue of joyful poise.\n"
            "Clear as a drinking fountain pouring Brahma's nectar sweet—\n"
            "Arguments dissolve away where heart and ocean meet."
        ),
        "explanation_hi": "'साफ़ सबील'—सच्चे प्रेमी प्याऊ की तरह ब्रह्म-रस बिना भेदभाव सबको बाँटते हैं।",
        "explanation_en": "Like a clean roadside water-station, lovers share Brahma-nectar freely with all.",
    },
    {
        "uid": "saami_ashiq_be_025",
        "sloka_num": 231,
        "orig_sloka_num": 25,
        "sub_section": "Ashiq (Be)",
        "book_page": 265,
        "pdf_page": 774,
        "variants_note": "fn.1 pūrī rīta jāṇaṇa vāro (fully versed); Part 2 Ashiq (Be) #25",
        "lines_dev": [
            "आशिक अस्तामल, लख लखाइनि अलइती,",
            "समझे को सामी चए, परितवानु प्रबल,",
            "ॾेई कंधि कलिप खे, लही मुक्ति महलु,",
            "करी जनमु सफ़लु, अस्थित थिया आकास जान।",
        ],
        "lines_roman": [
            "āśika astāmala, lakha lakhāini alaītī,",
            "samajhe ko sāmī cae, paritavānu prabala,",
            "ɗeī kaṁdhi kalipa khe, lahī mukti mahalu,",
            "karī janamu saphalu, asthita thiyā ākāsa jāna.",
        ],
        "hi": [
            "पूर्ण रूप से अनुभवी आशिक़ उस अलौकिक अलक्ष्य को साक्षात् दिखा देते हैं,",
            "सामी कहते हैं, कोई प्रबल विश्वासी और प्रेमी ही उसे समझ पाता है।",
            "कल्पना को पीठ दिखाकर और मुक्ति का महल पाकर,",
            "अपना जन्म सफल करके वे आकाश की तरह अडिग हो जाते हैं।",
        ],
        "en": [
            "Seasoned lovers point out the rare Unseen directly,",
            "Grasped only, says Saami, by souls strong in love and trust.",
            "Turning from fantasy to claim liberation's lofty hall—",
            "Fulfilling human birth, they stand unmoved like the sky.",
        ],
        "poetic_hi": (
            "पक्के अनुभवी आशिक़ अनोखा अलख दिखाएं,\n"
            "सामी प्रबल प्रेमी ही यह मर्म समझ पाएं;\n"
            "कल्पना त्यागकर पाया मुक्ति-महल अनूप—\n"
            "जनम सफल कर अटल रहे आकाश-स्वरूप।"
        ),
        "poetic_en": (
            "Tested lovers point straight out toward the rare Unseen,\n"
            "Understood by fearless faith keeping devotion clean.\n"
            "Turning from bright daydreams to step inside release's hall—\n"
            "Birth fulfilled, they stand as calm as open skies to all."
        ),
        "explanation_hi": "'जनमु सफ़लु'—कल्पना छोड़कर मुक्ति-महल में स्थिर हो जाना ही मानव-जन्म की सच्ची सार्थकता है।",
        "explanation_en": "Entering freedom's hall turns fragile human birth into sky-like success.",
    },
    {
        "uid": "saami_ashiq_be_026",
        "sloka_num": 232,
        "orig_sloka_num": 26,
        "sub_section": "Ashiq (Be)",
        "book_page": 265,
        "pdf_page": 774,
        "variants_note": "fn.2 pāṛa sodhī (uprooting); Part 2 Ashiq (Be) #26",
        "lines_dev": [
            "आशिक अघाड़े, ॻाल्हि न करनि गुझ जी,",
            "कटी जन कल्पना, सामी सयाड़े,",
            "पुकी वेना पद में, सुतह सिध वाड़े,",
            "ॾिसनि ॾिहाड़े, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "āśika aghāṛe, ɠālhi na karani gujha jī,",
            "kaṭī jana kalapanā, sāmī sayāṛe,",
            "pukī venā pada meṁ, sutaha sidha vāṛe,",
            "ɗisani ɗihāṛe, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "खुले विचार वाले आशिक़ गुप्त रहस्य की चर्चा बाहर नहीं करते,",
            "उन समझदार साधकों ने, सामी कहते हैं, कल्पना को जड़ से उखाड़ दिया।",
            "सहज सिद्ध पद में पहुँचकर वे निश्चिंत बैठ गए,",
            "और प्रतिदिन अपनी ही आँखों से अपने आत्म-स्वरूप को देखते हैं।",
        ],
        "en": [
            "Open-eyed lovers never spill their hidden mystery abroad,",
            "Wise inside, says Saami, they uprooted fantasy clean out.",
            "Settling naturally inside the effortless perfected seat—",
            "Daily they behold themselves directly with their own eyes.",
        ],
        "poetic_hi": (
            "निर्भय आशिक़ गुप्त भेद कभी न दें बखान,\n"
            "सामी सयानों ने काट दी कल्पना-जड़ जान;\n"
            "सहज सिद्ध पद पहुंच बैठ गए निज ठौर—\n"
            "रोज़ निज नैनों देखें अपना स्वरूप और।"
        ),
        "poetic_en": (
            "Candid lovers never toss their secret to the breeze,\n"
            "Wise enough to yank up fantasy's old twisted trees.\n"
            "Settled calmly inside the seat reached without pretense—\n"
            "Daily meeting their own Self past every borrowed lens."
        ),
        "explanation_hi": "'सयाड़े'—कल्पना की जड़ उखाड़कर प्रतिदिन स्वयं को अपनी आँखों से देखना ही असली समझदारी है।",
        "explanation_en": "Uprooting illusion yields daily firsthand vision of the Self.",
    },
    {
        "uid": "saami_ashiq_be_027",
        "sloka_num": 233,
        "orig_sloka_num": 27,
        "sub_section": "Ashiq (Be)",
        "book_page": 265,
        "pdf_page": 774,
        "variants_note": "Part 2 Ashiq (Be) #27; Turiya & Tari states",
        "lines_dev": [
            "आशिक अघाड़े, ॻाल्हि न करनि गुझ जी,",
            "कटी जन कल्पना, सामी सयाड़े,",
            "लाई वेना लालु थी, तुरीया में ताड़े,",
            "ॾिसनि ॾिहाड़े, पांहिंजी अखिन पाण खे।",
        ],
        "lines_roman": [
            "āśika aghāṛe, ɠālhi na karani gujha jī,",
            "kaṭī jana kalapanā, sāmī sayāṛe,",
            "lāī venā lālu thī, turīyā meṁ tāṛe,",
            "ɗisani ɗihāṛe, pāṁhiṁjī akhina pāṇa khe.",
        ],
        "hi": [
            "खुले दृष्टिवाले आशिक़ गुप्त रहस्य को उघाड़कर नहीं बोलते,",
            "उन समझदार साधकों ने, सामी कहते हैं, सारी कल्पना काट डाली।",
            "लाल गुलाल-रंग में रँगकर वे तुरीया और समाधि-लीनता में टिक गए,",
            "और प्रतिदिन अपनी ही आँखों से अपने आत्म-स्वरूप को देखते हैं।",
        ],
        "en": [
            "Clear-sighted lovers guard their secret in silence,",
            "Wise inside, says Saami, they clipped fantasy cleanly off.",
            "Dyed ruby-red, anchored steady in Turiya's trance—",
            "Daily they behold themselves directly with their own eyes.",
        ],
        "poetic_hi": (
            "गूढ़ भेद न खोलते आशिक़ जग के साथ,\n"
            "सामी सयानों ने कल्पना काट दिया हाथ;\n"
            "लाल रंग रँगकर बैठे तुरीया-ताड़ी लीन—\n"
            "रोज़ निज नैनों देखें आपा-रूप प्रवीन।"
        ),
        "poetic_en": (
            "Keeping quiet counsel safe beyond the noisy lane,\n"
            "Wise hearts pared bright daydream clean out of the brain.\n"
            "Glowing crimson inside Turiya's steady trance—\n"
            "Daily seeing themselves directly in a waking glance."
        ),
        "explanation_hi": "'तुरीया में ताड़े'—तुरीयावस्था की गहन समाधि में लीन रहकर भी आशिक़ मौन बना रहता है।",
        "explanation_en": "Absorbed in Turiya's fourth state, the lover guards insight silently.",
    },
    {
        "uid": "saami_ashiq_be_028",
        "sloka_num": 234,
        "orig_sloka_num": 28,
        "sub_section": "Ashiq (Be)",
        "book_page": 266,
        "pdf_page": 775,
        "variants_note": "Part 2 Ashiq (Be) #28; companion to #27",
        "lines_dev": [
            "आशिक अघाड़े, ॻाल्हि न करनि गुझ जी,",
            "ॾिसनि मुंहुं महबूब जो, पलक री ॾिहाड़े,",
            "लाई लालु गुलालु थिया, तुरीया में ताड़े,",
            "सामी सयाड़े, कॾी छॾियाऊं कल्पना।",
        ],
        "lines_roman": [
            "āśika aghāṛe, ɠālhi na karani gujha jī,",
            "ɗisani muṁhuṁ mahabūba jo, palaka rī ɗihāṛe,",
            "lāī lālu gulālu thiyā, turīyā meṁ tāṛe,",
            "sāmī sayāṛe, kaɗī chaɗiyāūṁ kalapanā.",
        ],
        "hi": [
            "वे खुले आशिक़ गुप्त प्रेम-रहस्य की डींग नहीं मारते,",
            "प्रतिदिन बिना पलक झपकाए वे प्रियतम का मुखड़ा निहारते हैं।",
            "तुरीया-समाधि में रँगकर वे लाल गुलाल-से खिल उठे,",
            "क्योंकि, सामी कहते हैं, उन समझदारों ने कल्पना को सदा के लिए निकाल फेंका।",
        ],
        "en": [
            "Steady lovers keep their deepest mystery unspoken,",
            "Gazing daily without a blink upon the Beloved's face.",
            "Dyed crimson-bright in Turiya's deep absorption—",
            "Those wise souls, says Saami, expelled fantasy for good.",
        ],
        "poetic_hi": (
            "गूढ़ बात न कहें आशिक़ किसी के पास,\n"
            "बिन पलक झपके रोज़ देखें प्रीतम-उजास;\n"
            "तुरीया बीच लाल गुलाल खिल उठे अभिराम—\n"
            "सामी सयानों ने कल्पना त्यागी सुबह-शाम।"
        ),
        "poetic_en": (
            "No boast escapes their quiet mouth about the hidden core,\n"
            "Watching the Beloved daily without blinking off the floor.\n"
            "Blooming bright as crimson dye inside Turiya's calm—\n"
            "Expelling fantasy forever brings enduring balm."
        ),
        "explanation_hi": "'पलक री ॾिहाड़े'—निरंतर अपलक दर्शन ही साधक के जीवन को लाल गुलाल रंग से भर देता है।",
        "explanation_en": "Daily unblinking vision dyes Turiya's stillness crimson bright.",
    },
    {
        "uid": "saami_ashiq_be_029",
        "sloka_num": 235,
        "orig_sloka_num": 29,
        "sub_section": "Ashiq (Be)",
        "book_page": 266,
        "pdf_page": 775,
        "variants_note": "Part 2 Ashiq (Be) #29",
        "lines_dev": [
            "लिखनि जीअ लगाअ, आशिक कुन केतरा,",
            "कूकनि कहिंजूं कीनकी, रहनि बेपरवाह,",
            "अठई पहर अजीब जी, सहजे कनि सलाह,",
            "छॾी चिंता चाह, सामी चड़हिया सीर ते।",
        ],
        "lines_roman": [
            "likhani jīa lagāa, āśika kuna ketarā,",
            "kūkani kahiṁjūṁ kīnakī, rahani beparavāha,",
            "aṭhaī pahara ajība jī, sahaje kani salāha,",
            "chaɗī ciṁtā cāha, sāmī caṛhiyā sīra te.",
        ],
        "hi": [
            "कितने ही आशिक़ों ने अपने प्राण-हृदय में वही लगन लिख ली है,",
            "वे किसी की निंदा-पुकार की परवाह नहीं करते, निश्चिंत रहते हैं।",
            "आठों पहर सहज रूप से उस अद्भुत प्रभु की ही सराहना करते हुए,",
            "चिंता और लालसा छोड़कर, सामी कहते हैं, वे गहरी धार के पार चढ़ गए।",
        ],
        "en": [
            "So many lovers engraved longing right upon their hearts,",
            "Carefree, deaf to gossip's shouting on every side.",
            "All eight watches effortlessly praising the Wondrous One—",
            "Dropping care and wish, says Saami, they rode the mid-stream crest.",
        ],
        "poetic_hi": (
            "प्राणों बीच आशिक़ों ने लिख ली लगन अडिग,\n"
            "किसी की पुकार न सुनें रहें बेपरवाह निशंक;\n"
            "आठों पहर अद्भुत की गाएं सहज सलाह—\n"
            "चिंता-चाह त्याग सामी चढ़ गए धार-प्रवाह।"
        ),
        "poetic_en": (
            "Writing steady longing right upon the living breast,\n"
            "Carefree past all rumor swirling round the noisy street.\n"
            "Praising the Wondrous One with ease across all eight watches—\n"
            "Dropping care and wish, they ride the river's deepest crest."
        ),
        "explanation_hi": "चिंता और लालसा छोड़कर आठों पहर प्रभु-गुणगान करना ही धारा पार करने की सहज नाव है।",
        "explanation_en": "Carefree praise across all eight watches rides cleanly past desire's current.",
    },
    {
        "uid": "saami_ashiq_be_030",
        "sloka_num": 236,
        "orig_sloka_num": 30,
        "sub_section": "Ashiq (Be)",
        "book_page": 266,
        "pdf_page": 775,
        "variants_note": "Part 2 Ashiq (Be) #30",
        "lines_dev": [
            "आशिक महा मलंग, काण न कॾिनि कहिंजी,",
            "पीती जन परतीति सां, सामी समता पंग,",
            "सुम्हिया सुखमत सेज ते, तंग ते रखी तंग,",
            "रातियां ॾीहां रंग, मिली कनि महबूब सां।",
        ],
        "lines_roman": [
            "āśika mahā malaṁga, kāṇa na kaɗini kahiṁjī,",
            "pītī jana paratīti sāṁ, sāmī samatā paṁga,",
            "sumhiyā sukhamata seja te, taṁga te rakhī taṁga,",
            "rātiyāṁ ɗīhāṁ raṁga, milī kani mahabūba sāṁ.",
        ],
        "hi": [
            "वे परम मस्त आशिक़ किसी की भी परवाह या अधीनता नहीं रखते,",
            "जिन्होंने विश्वास के साथ, सामी कहते हैं, समता का प्याला पी लिया।",
            "सुख की सेज पर पैर पर पैर रखकर वे निश्चिंत विश्राम करते हैं,",
            "और रात-दिन प्रियतम के संग मिलकर आनंद का उत्सव मनाते हैं।",
        ],
        "en": [
            "Those great ecstatic lovers owe no timid awe to anyone,",
            "Having drunk in trust, says Saami, the cup of equanimity.",
            "Lounging on deep peace's couch, one leg across the other—",
            "Day and night they celebrate united with the Beloved.",
        ],
        "poetic_hi": (
            "महा-मलंग आशिक़ न करें किसी की काण,\n"
            "श्रद्धा से पी ली सामी समता की पियाली छान;\n"
            "सुख-सेज पर टाँग पे टाँग धरे निश्चिंत विश्राम—\n"
            "रात-दिन प्रीतम संग मनाएं रंग अभिराम।"
        ),
        "poetic_en": (
            "Wild-hearted lovers bend before no petty mortal dread,\n"
            "Drinking even balance's cup with steady trust ahead.\n"
            "Stretching calmly on peace's couch, one knee above the other—\n"
            "Day and night they laugh together with no rival brother."
        ),
        "explanation_hi": "'समता पंग'—समता का प्याला पीने वाला महामलंग रात-दिन निश्चिंत मिलन में रहता है।",
        "explanation_en": "Drinking equanimity's cup brings royal ease day and night with the Friend.",
    },
    {
        "uid": "saami_ashiq_be_031",
        "sloka_num": 237,
        "orig_sloka_num": 31,
        "sub_section": "Ashiq (Be)",
        "book_page": 267,
        "pdf_page": 776,
        "variants_note": "Part 2 Ashiq (Be) #31; echo of Ishq Be #13",
        "lines_dev": [
            "आशिकनि असली, प्रियतमु लधो पांहिंजो,",
            "सीतलु थिया सामी चए, मेटी कलप कुली,",
            "माणिनि दौर दरस जे, खुशीअ सां खुली,",
            "परम मंझि पली, कॾी पवनि कीनकी।",
        ],
        "lines_roman": [
            "āśikani asalī, priyatamu ladho pāṁhiṁjo,",
            "sītalu thiyā sāmī cae, meṭī kalapa kulī,",
            "māṇini daura darasa je, khuśīa sāṁ khulī,",
            "parama maṁjhi palī, kaɗī pavani kīnakī.",
        ],
        "hi": [
            "सच्चे आशिक़ों ने अपने प्रियतम को पा लिया,",
            "सारी कल्पना मिटाकर, सामी कहते हैं, वे अत्यंत शीतल हो गए।",
            "खुशी में खिलकर वे दर्शन की अमर लहरें भोगते हैं,",
            "और परम-तत्व के भीतर ही बसकर कभी नीचे नहीं गिरते।",
        ],
        "en": [
            "Genuine lovers recovered the Beloved who was theirs,",
            "Erasing every daydream, says Saami, they grew cool.",
            "Blooming openly with gladness through endless rounds of sight—",
            "Resting inside the Supreme, they never fall again.",
        ],
        "poetic_hi": (
            "असली आशिक़ों ने पाया निज प्रीतम भरपूर,\n"
            "कल्पना मिटा सामी शीतल हुए अक्रूर;\n"
            "खुशी से खिल भोगते दरस-दौर अनंत—\n"
            "परम बीच बसे कभी न गिरें वे संत।"
        ),
        "poetic_en": (
            "True-bred lovers claimed the Friend forever close and clear,\n"
            "Sweeping fantasy aside to cool away all fear.\n"
            "Laughing in bright gladness through steady rounds of sight—\n"
            "Housed inside the Supreme, they never drop from height."
        ),
        "explanation_hi": "परम-तत्व में स्थायी वास मिल जाने के बाद फिर पतन या भ्रम की संभावना समाप्त हो जाती है।",
        "explanation_en": "Anchored inside the Supreme, genuine lovers never slip back into illusion.",
    },
    {
        "uid": "saami_ashiq_be_032",
        "sloka_num": 238,
        "orig_sloka_num": 32,
        "sub_section": "Ashiq (Be)",
        "book_page": 267,
        "pdf_page": 776,
        "variants_note": "Part 2 Ashiq (Be) #32; closes Ashiq & entire Ishq/Ashiq chapter!",
        "lines_dev": [
            "मुअनि जो मारगु, वञी पुछु मुअनि कों,",
            "जे जीअंदे तन ईमान कों, आशिक थिया अलॻु,",
            "सामी सुमरिनि कों, पोइ न विझनि पगु,",
            "लोड़ी चकी जगु, ठपि मस्तु रहनि महराण में।",
        ],
        "lines_roman": [
            "muani jo māragu, vañī puchu muani koṁ,",
            "je jīaṁde tana īmāna koṁ, āśika thiyā alaɠu,",
            "sāmī sumarini koṁ, poi na vijhani pagu,",
            "loṛī cakī jagu, ṭhapi mastu rahani maharāṇa meṁ.",
        ],
        "hi": [
            "अहं से मरने वालों का मार्ग जाकर उन्हीं मरे हुए मुक्त जनों से पूछो,",
            "जो जीते-जी देह और बाहरी विश्वास के बंधनों से अलग हो गए।",
            "सामी कहते हैं, प्रभु-स्मरण से वे कभी एक कदम भी पीछे नहीं हटाते—",
            "सारे जगत की व्यर्थ खोज समेटकर वे महासागर में मस्त रहते हैं।",
        ],
        "en": [
            "Go ask the ego-dead about the road of dying while alive—",
            "Those lovers who stepped clear of body and timid creeds.",
            "Never pulling a single step back from remembrance, says Saami—",
            "Rolling up the world's restless chase, they stay rapt in the sea.",
        ],
        "poetic_hi": (
            "मरने वालों का मार्ग पूछ उन्हीं से जा आज,\n"
            "जीते-जी देह-विश्वास से जो हो गए आज़ाद;\n"
            "सामी सिमरन से कदम कभी न हटें पीछे हार—\n"
            "जग-खोज समेट मस्त रहें सागर के उस पार।"
        ),
        "poetic_en": (
            "Ask the ego-dead the secret of their fearless lane,\n"
            "Lovers who stepped clear of flesh and timid creeds again.\n"
            "Never retreating one step back from remembrance' steady call—\n"
            "Shutting up earth's frantic chase, they float past ocean's wall."
        ),
        "explanation_hi": "'इश्क़ / आशिक़' के अंतिम श्लोक में सामी फिर पुष्टि करते हैं कि जीते-जी अहं-त्याग ही महासागर की सच्ची मस्ती है।",
        "explanation_en": "Closing Ishq & Ashiq, dying to self while alive seals lasting peace in the ocean.",
    },
]
