#!/usr/bin/env python3
"""Phase 4.7: Original Kabir-style poetic Hindi & English verse translations
for all 50 verified pilot slokas of Sant Saami (san_0570).

Authorship & copyright rules:
  - 100% freshly authored lyrical Hindi (गेय भावार्थ) & cadenced English verse.
  - Zero copied modern prose from Nagrani (1978), Mulchand (1953), or Hardwani (2015).
  - Zero Perso-Arabic codepoints anywhere; zero Devanagari in English.
  - Every sloka carries a distinct rendering (no duplicate/template stanzas).
"""
from __future__ import annotations

POETIC_TRANSLATIONS = {
    # ------------------------------------------------------------------
    # Chapter 1: Maya (Alif) #1–15
    # ------------------------------------------------------------------
    "saami_maya_alif_001": {
        "poetic_hi": (
            "जो था ही नहीं कभी, तेरी कल्पना से वही खेल सच हो गया,\n"
            "सामी! अज्ञान के दाग़ से तूने खुद ही यह जाल सजाया है;\n"
            "अपना आश्रय भूलकर खुद से ही लाचारी की भीख माँगता है,\n"
            "खुद पर पर्दा डालकर रेंगते रहने में ही संतोष पाया है।"
        ),
        "poetic_en": (
            "A play that never truly was has turned real at your own hand;\n"
            "With fancy's blemish, Saami, you dressed the shifting sand.\n"
            "You beg for mercy from yourself in self-made poverty,\n"
            "And crawl beneath your own drawn veil, content with captivity."
        ),
    },
    "saami_maya_alif_002": {
        "poetic_hi": (
            "हे सामी! माया के मोह से भला तूने क्यों नेह लगाया है?\n"
            "अज्ञान से उपजा यह रहस्य असल में कभी अस्तित्व में नहीं आया है;\n"
            "जैसे रस्सी में सर्प भासे और सीप में चाँदी का संसार दिखे—\n"
            "मृगतृष्णा के झूठे जल में मत भटक, सब भ्रम की छाया है।"
        ),
        "poetic_en": (
            "O Saami, why bind your heart to Maya's fleeting lure?\n"
            "Born of sheer nescience, its secret web can never long endure.\n"
            "A snake within the twisted rope, a silver sheen inside the shell—\n"
            "Distress no more your weary soul chasing a mirage in the dell."
        ),
    },
    "saami_maya_alif_003": {
        "poetic_hi": (
            "माया ने भटकाकर जीवात्मा को गहरे भ्रम में डाल दिया,\n"
            "जिस सागर का वजूद नहीं, उसी में नित गोते खिलवा दिया;\n"
            "मिट्टी की मड़ही में मुँह छिपाए सामी को कुछ सूझता नहीं—\n"
            "सतगुरु जगाएँ जब भीतर से, तभी निज स्वरूप मिलवा दिया।"
        ),
        "poetic_en": (
            "Maya has lured the wandering soul deep into illusion's sway,\n"
            "Where it dives inside a phantom sea, drowning day by day.\n"
            "Hiding its face in a hut of clay, it sees no truth around—\n"
            "Till the true Guru wakes it up, and in the Self it's found."
        ),
    },
    "saami_maya_alif_004": {
        "poetic_hi": (
            "माया की भूल-भुलैया में पड़कर जीव स्वयं को खो बैठा,\n"
            "अपने ही भीतर छिपे खज़ाने को बेख़बर हो रो बैठा;\n"
            "सपने में ही करोड़ों जन्मों का मेला वह भरता रहा,\n"
            "पर अज्ञान का पर्दा हटते ही जागकर सब सूना हो बैठा।"
        ),
        "poetic_en": (
            "Trapped by Maya's subtle spell, the soul forgets its name,\n"
            "Losing itself inside itself, it plays a shadowed game.\n"
            "Across a dream, says Saami, it counts a million births go by;\n"
            "Yet strip the veil of ignorance—nothing stays beneath the sky."
        ),
    },
    "saami_maya_alif_005": {
        "poetic_hi": (
            "माया के भरम में फँसकर जीव अपना आपा भुला बैठा,\n"
            "भीतर की दौलत अनदेखी कर बाहर आँख बिछा बैठा;\n"
            "अस्तित्वहीन इस दरिया में हर पल गोते खाता रहा,\n"
            "तन की झोपड़ी में सिमटकर सामी सत्य को गँवा बैठा।"
        ),
        "poetic_en": (
            "Caught inside the net of dream, the soul mislays its grace,\n"
            "Seated within its own abode, it flees its true embrace.\n"
            "Swallowing wave on phantom wave of an unreal tide,\n"
            "Tucked in a narrow earthen hut, truth slips out of sight."
        ),
    },
    "saami_maya_alif_006": {
        "poetic_hi": (
            "माया के जादू ने जीवों को गहरे संशय में घेर लिया,\n"
            "देह की कुटिया में मुँह ढककर सत्य से मुख फेर लिया;\n"
            "पर जिस भाग्यशाली को सतगुरु ने अज्ञान-निद्रा से जगा दिया—\n"
            "उसने अचल आसन धरकर निर्वाण का डंका बजा दिया।"
        ),
        "poetic_en": (
            "Maya binds the multitude in clouds of false belief;\n"
            "Caged in the clay hut of the self, none sees beyond their grief.\n"
            "Yet whom the Guru rouses from that heavy sleep of night,\n"
            "Sits steady on the throne of peace and sounds liberation's might."
        ),
    },
    "saami_maya_alif_007": {
        "poetic_hi": (
            "माया ने जग के सारे जीवों को नाना रूपों में उलझाया,\n"
            "बिना किसी असली सूत के ही कल्पना का वस्त्र सजाया;\n"
            "खाली ताने-बाने में बुद्धि को झूठे सुख की आस बँधाई,\n"
            "अज्ञानी घेरे में फँसे मन को सामी ने सार न दिख पाया।"
        ),
        "poetic_en": (
            "Across the world Maya weaves her forms without a thread,\n"
            "Unwinding warp and weft of dreams inside a restless head.\n"
            "She puffs the mind with empty ease, multiplying show—\n"
            "Yet trapped inside the narrow hut, truth remains below."
        ),
    },
    "saami_maya_alif_008": {
        "poetic_hi": (
            "माया ने जीव को गढ़कर अजब भुलावे में डाल दिया,\n"
            "रस्सी को ही साँप समझकर डर का बवाल बना लिया;\n"
            "दुख की चिंता और हिसाबों में संशय घना बढ़ता गया,\n"
            "सतगुरु के एक इशारे से सब गाँठें भीतर सुलझ गया।"
        ),
        "poetic_en": (
            "Bound in Maya's tangled snare, the soul took fright and ran,\n"
            "Mistaking a quiet rope for snake, as anxious thoughts began.\n"
            "In fevered reckoning of loss, doubt deepened in the chest—\n"
            "One word from the true Guru spoke, and all lay still at rest."
        ),
    },
    "saami_maya_alif_009": {
        "poetic_hi": (
            "माया ने जीव को अपने अमर स्वरूप से दूर भुला दिया,\n"
            "दीन-हीन सहमा मानकर उसे संशय के वन में सुला दिया;\n"
            "जैसे कोई माँ सोते-सोते अपना लाल खोया जान रोए—\n"
            "आँख खुलते ही वह कल्पना का दुख पल भर में कट गया।"
        ),
        "poetic_en": (
            "Maya clouds the living soul until it feels so small,\n"
            "Shrinking in imagined dread, forgetting it is all.\n"
            "Just as a mother dreams in sleep her cherished child is gone,\n"
            "Then wakes to find the fancied grief erased at break of dawn."
        ),
    },
    "saami_maya_alif_010": {
        "poetic_hi": (
            "बड़ी बलवती माया है, अपने बल कोई जीत न पाता,\n"
            "अस्तित्वहीन भय फैलाकर सबको अशांत बना जाता;\n"
            "उठते-बैठते, सोते-जागते भी इसका छल कभी न छूटे—\n"
            "बस जागृत गुरमुख अचल रहे, जो निज स्वरूप को पहचाने।"
        ),
        "poetic_en": (
            "Fierce is Maya's sovereign sway; none conquers her by might;\n"
            "She scatters groundless dread and storms by day and through the night.\n"
            "Rising, sitting, even asleep, she never drops her snare—\n"
            "Only the Guru-anchored soul wakes free and unshaken there."
        ),
    },
    "saami_maya_alif_011": {
        "poetic_hi": (
            "प्रियतम प्रभु की यह माया कैसी छलभरी और प्रचंड है,\n"
            "जिसने जग में नाना रंगों का उत्पात रचा अखंड है;\n"
            "सामी कहते हैं सबको एक अद्भुत नशा चढ़ा हुआ है—\n"
            "निज आत्मा को छोड़कर ही झूठी पहचान गढ़े हुए है।"
        ),
        "poetic_en": (
            "Mighty and wily is the play the Beloved's Maya stages;\n"
            "She stirs a hundred restless moods across the turning ages.\n"
            "An unreal stupor mounts the mind of everyone alive,\n"
            "Forgetting what they truly are while chasing shades that thrive."
        ),
    },
    "saami_maya_alif_012": {
        "poetic_hi": (
            "प्रभु की यह माया अजेय है, छल इसका बड़ा विशाल है,\n"
            "असत्य दृश्य रचकर फैलाती नाना भ्रम का जाल है;\n"
            "अज्ञान के इस नशे से जग भर का मन डगमगा गया—\n"
            "गुरु-ज्ञान में टिका विरला ही अडिग रहा बेमिसाल है।"
        ),
        "poetic_en": (
            "Formidable the Beloved's veil, conjuring worlds from air,\n"
            "Sowing turmoil everywhere within her shifting glare.\n"
            "Drunk upon nescience, every heart sways blindly to and fro;\n"
            "Rare is the soul who stands unmoved in wisdom's quiet glow."
        ),
    },
    "saami_maya_alif_013": {
        "poetic_hi": (
            "माया अति प्रबल है, इसे कोई सरलता से तर नहीं सकता,\n"
            "साधक, योगी, ब्रह्मचारी, कामजित भी इससे बच नहीं सकता;\n"
            "सच्चा स्वरूप भूल सब काल्पनिक देह को अपना मान बैठे—\n"
            "सामी! सतगुरु जिसे छुड़ाएँ, वही दुख-सागर से पार उतर सकता।"
        ),
        "poetic_en": (
            "No strength of arm can ford the stream of Maya's heavy tide;\n"
            "Sages, yogis, vowed ascetics have wandered far and wide.\n"
            "Taking a fancied mortal frame for all they truly are—\n"
            "Whom the true Guru frees alone escapes grief's bitter scar."
        ),
    },
    "saami_maya_alif_014": {
        "poetic_hi": (
            "प्रियतम प्रभु की माया की शक्ति को बहुत प्रबल जान,\n"
            "सामी! जिसने हर प्राणी को भुला दी अपनी पहचान;\n"
            "जो चेतन साक्षी सदा साथ है, वह आँख को दिखता नहीं—\n"
            "भ्रम-आवरण के पार वही एक अखंड सत्ता पहचान।"
        ),
        "poetic_en": (
            "Measure well how potent stands the Maya of the Lord,\n"
            "Who dims the memory of Self in every heart abroad.\n"
            "Though the silent Witness dwells forever close beside,\n"
            "No restless eye beholds the One whom swirling shadows hide."
        ),
    },
    "saami_maya_alif_015": {
        "poetic_hi": (
            "बड़ी छलमयी और प्रबल है प्रभु की माया की धार,\n"
            "अनदेखे-अनसुने प्रवाहों में बहा लेती सारा संसार;\n"
            "भ्रम का जाल बिछाकर भले-भले साधकों को भटकाती—\n"
            "उसकी अद्भुत चाल के आगे चल न सके किसी का वार।"
        ),
        "poetic_en": (
            "Unseen, unheard the currents sweep where Maya's wiles prevail,\n"
            "Casting the net of fantasy till noble seekers fail.\n"
            "Against the schemes she quietly spins throughout the shifting night,\n"
            "No mortal craft can hold its ground or stand against her might."
        ),
    },

    # ------------------------------------------------------------------
    # Chapter 2: Visasi (Alif) #25–30
    # ------------------------------------------------------------------
    "saami_visasi_alif_025": {
        "poetic_hi": (
            "सच्चे विश्वासी ने, सामी, सत्य का कठोर व्रत निभाया,\n"
            "भ्रम-रहित परम पद देख नित्य नारायण को ध्याया;\n"
            "उनके चरण-कमलों से एक क्षण भी चित्त डिगा न पाया—\n"
            "इसी अविचल निष्ठा से साधक ने अमृत धाम पाया।"
        ),
        "poetic_en": (
            "The faithful seeker keeps the vow of Truth, untouched by fear;\n"
            "Gazing beyond illusion's mist, the Lord shines ever near.\n"
            "Not for a single passing breath does the devoted heart\n"
            "Turn from the quiet lotus feet or drift from them apart."
        ),
    },
    "saami_visasi_alif_026": {
        "poetic_hi": (
            "विश्वासी हर घड़ी प्रियतम को प्रत्यक्ष सामने देखता है,\n"
            "सतगुरु की कृपा से वह अनंत आत्मज्ञान समेटता है;\n"
            "सारे जगत को स्वप्नवत् जान निर्वाण पद को पाता—\n"
            "सामी! उसकी सच्ची साधना कभी सूखी नहीं जाती है।"
        ),
        "poetic_en": (
            "To trusting eyes the Beloved stands forever clear in view,\n"
            "Lit by the Guru's boundless lamp of wisdom pure and true.\n"
            "Knowing the passing world a dream, they reach nirvana's shore,\n"
            "Where yearning never withers dry, fulfilled for evermore."
        ),
    },
    "saami_visasi_alif_027": {
        "poetic_hi": (
            "सच्चा विश्वासी इस जग में किसी को बैरी नहीं जानता,\n"
            "गुरु-ज्ञान पाकर भटकाव से मुँह मोड़ लेता पहचानता;\n"
            "प्रेम की अखंड धारा से मन के अहंकार को मारकर—\n"
            "सामी! सारे दोष मिटा समभाव पर आसन तानता।"
        ),
        "poetic_en": (
            "The trusting heart sees not a foe across the widest earth;\n"
            "Taught by the Guru, it turns back from wandering and rebirth.\n"
            "Subduing the restless mind beneath a flood of tender love,\n"
            "It wipes out grudge and sits serene, calm as the skies above."
        ),
    },
    "saami_visasi_alif_028": {
        "poetic_hi": (
            "संयम की जड़ी-बूटियाँ विश्वासियों ने सहेजकर रखीं,\n"
            "सार-तत्त्व और गूढ़ मर्म की सच्ची समझ परखीं;\n"
            "पाँचों विषयों को वश में कर अनंत शिखर पर जा पहुँचे,\n"
            "आत्म-राम के सम्मुख सारे बाह्य शृंगार त्याग रखे।"
        ),
        "poetic_en": (
            "Herbs of restraint the faithful gather, keeping inner calm;\n"
            "They know the essence and the root, the subtle healing balm.\n"
            "Curbing the five unruly drives, they climb the boundless peak,\n"
            "And cast off pride before the Self—the only One they seek."
        ),
    },
    "saami_visasi_alif_029": {
        "poetic_hi": (
            "सामी! जिसने मनमोहन की मधुर मुरली भीतर सुन ली,\n"
            "रात-दिन उसकी सुरति उसी एक स्वामी में रम ली;\n"
            "गगन-मण्डल में अटल विश्वास का खूँटा गाड़कर—\n"
            "फिर उसे संसार के किसी झंझावात की चिंता न रही।"
        ),
        "poetic_en": (
            "Once you have heard the Enchanter's flute, says Saami, softly play,\n"
            "Your mind clings only to the Lord through every night and day.\n"
            "Within the spacious inner sky your tether holds so tight,\n"
            "Anchored by quiet certainty, beyond all fear or flight."
        ),
    },
    "saami_visasi_alif_030": {
        "poetic_hi": (
            "गहरे भव-जल में जिसने तवक्कुल का बेड़ा बाँध लिया,\n"
            "सहज भाव से खोजते हुए प्रियतम को भीतर पा लिया;\n"
            "कच्चे और अधूरे सहारों के भरोसे जो चले मुसाफ़िर—\n"
            "बीच धार में थक-हारकर वे अपना अवसर गँवा दिया।"
        ),
        "poetic_en": (
            "Bind on the flood the raft of trust, steadfast and cleanly tied,\n"
            "And effortlessly you find the One who waits right there inside.\n"
            "While travelers trusting shaky floats, half-lashed in hurried fear,\n"
            "Grow weary in the swirling stream and vanish far from near."
        ),
    },

    # ------------------------------------------------------------------
    # Chapter 3: Bhakti #1–10
    # ------------------------------------------------------------------
    "saami_bhakti_001": {
        "poetic_hi": (
            "सामी! भक्ति का परम पद सबसे ऊँचा और महान है,\n"
            "जिसने ममता-अहं को मारा, उस पर कृपा सुजान है;\n"
            "गुरु-ज्ञान पाकर वे प्रभु-दरबार के प्रिय सखा बने,\n"
            "ख़ुदी और दीनता की मैल धो निर्मल-अमल प्रमाण है।"
        ),
        "poetic_en": (
            "Above all heights stands pure devotion, Saami sings it clear;\n"
            "Where selfish pride is laid to rest, no doubt can linger near.\n"
            "Lit by the Guru's living word, they join the royal grace,\n"
            "Having swept ego from the heart and left no bitter trace."
        ),
    },
    "saami_bhakti_002": {
        "poetic_hi": (
            "सच्चे विश्वास से जिसने भक्ति का पावन पद पाया,\n"
            "उसने मन से ख़ुदी और क्लेश का सारा बोझ हटाया;\n"
            "सामी कहते हैं—वह सबसे झुककर विनम्रता से मिलता,\n"
            "सकल जगत को एक चैतन्य का अद्भुत चमत्कार बताया।"
        ),
        "poetic_en": (
            "The heart that claims devotion's prize with quiet trust within,\n"
            "Beholds the fog of ego lift, leaving the soul akin.\n"
            "Bowing before each breathing form, it walks in lowliness,\n"
            "And sees the cosmos sparkle bright as pure Consciousness."
        ),
    },
    "saami_bhakti_003": {
        "poetic_hi": (
            "प्रतीति से जिसने भक्ति का अद्वितीय पद हासिल किया,\n"
            "अज्ञान का घोर अंधेरा उसके अंतस से मिट गया;\n"
            "सामी! पल भर में उसने समग्र विश्व को जान लिया—\n"
            "देह में रहते हुए भी गगन-सा अलिप्त विदेही रहा।"
        ),
        "poetic_en": (
            "Through steady faith the lofty seat of bhakti is attained;\n"
            "The ancient night of ignorance dissolves, no shadow drained.\n"
            "One radiant glimpse reveals the world, says Saami, clear and whole—\n"
            "Yet like the wide untainted sky, untouched abides the soul."
        ),
    },
    "saami_bhakti_004": {
        "poetic_hi": (
            "सामी! भक्ति की महिमा अपार है, यह सच हृदय में धर,\n"
            "सच्ची साधना की कमाई से छोटे माने जन पहुँचे शिखर;\n"
            "चमार, जुलाहा, पिंजारा, नाई—संतों ने प्रेम-लगन लगाई,\n"
            "जाति-पाँति सब पीछे छूटी, सभी तर गए भव-सागर पर।"
        ),
        "poetic_en": (
            "How vast devotion's power shines! Oh mark it deep inside:\n"
            "Through honest work and humble love, the lowly rose in pride.\n"
            "Cobbler, weaver, carder, barber—all whom the world passed by—\n"
            "Set steadfast love upon the One and climbed beyond the sky."
        ),
    },
    "saami_bhakti_005": {
        "poetic_hi": (
            "भगवान की भक्ति बिना सब चर्चा कोरी और झूठी है,\n"
            "वेद-पुराण, सिद्ध, देव, गुरु-संतों की यही साखी सच्ची है;\n"
            "जैसे पति के साथ बिना गृहस्थी का कल्याण अधूरा—\n"
            "सामी! प्रियतम में लीन हृदय की दशा सदा निश्चिंत अच्छी है।"
        ),
        "poetic_en": (
            "Without devotion's living flame, all speech is hollow wind;\n"
            "Ask Vedas, sages, gods, and saints—one truth alone you'll find.\n"
            "As grace alone completes the home, so love completes the soul;\n"
            "Absorbed inside the Beloved's peace, the heart stays calm and whole."
        ),
    },
    "saami_bhakti_006": {
        "poetic_hi": (
            "भक्ति बिना किसी ने भी आज तक प्रभु को पाया नहीं,\n"
            "चाहे वेद-पुराण पढ़े या गीता पाठ कराया सही;\n"
            "सामी कहते हैं—पराएपन का गुमान दिल से निकाल दे,\n"
            "विश्वासी ही प्रत्यक्ष प्रियतम के प्रेम में रमता वही।"
        ),
        "poetic_en": (
            "No scholar wins the Lord by words where quiet love is gone,\n"
            "Though Vedas, myths, and Gita lines keep echoing on and on.\n"
            "Cast out the pride of otherness, says Saami—look within;\n"
            "The trusting heart walks hand in hand where only One has been."
        ),
    },
    "saami_bhakti_007": {
        "poetic_hi": (
            "भक्ति के बिना भगवान का साक्षात्कार संभव कहाँ?\n"
            "धन्य है वह सुलक्षणी नारी, रिझा लिया स्वामी जहाँ;\n"
            "सामी कहते हैं—वही सच्चा संत, वही महान महंत है,\n"
            "जो सदा प्रभु के प्रेम में एकरस व संतुष्ट रहा।"
        ),
        "poetic_en": (
            "Without devotion none can claim the presence of the Lord;\n"
            "Blessed is the faithful bride who wakes His glad accord.\n"
            "True saint and master, Saami says, needs neither throne nor art—\n"
            "Content forever with the One, at peace inside the heart."
        ),
    },
    "saami_bhakti_008": {
        "poetic_hi": (
            "भक्ति बिना न प्रभु मिलें, यही संतों की परखी साखी है,\n"
            "ज्ञानी साधुजन देते यही सच्ची और निर्मल गवाही है;\n"
            "जिसने जागकर एक ज्योति में पूरा जहान देख लिया—\n"
            "वेद-विचार के सार से वह सदा निरभिमानी राही है।"
        ),
        "poetic_en": (
            "Without devotion none arrives—so tested sages swear,\n"
            "Giving clear witness from a life stripped clean of pride and care.\n"
            "Who wakes to see the cosmos glow inside a single Light,\n"
            "Walks humbly in the truth of Veda, serene in open sight."
        ),
    },
    "saami_bhakti_009": {
        "poetic_hi": (
            "भक्ति बिना भगवान नहीं मिलते—यह गूढ़ मर्म अनमोल है,\n"
            "कोई विनम्र और निरभिमानी ही इसे भीतर से खोल है;\n"
            "जिसे सतगुरु ने दीक्षा व दर्शन का पावन दान दिया—\n"
            "अमृत पीकर वह आकाश-सा अचल, निश्छल, अडोल है।"
        ),
        "poetic_en": (
            "Without devotion none finds God—a secret softly kept,\n"
            "Unfolded only in the soul where humble faith has stepped.\n"
            "Given the Guru's sacred glance, they sip the deathless wine,\n"
            "And rest unshaken like the sky, serene in calm divine."
        ),
    },
    "saami_bhakti_010": {
        "poetic_hi": (
            "भक्ति का नन्हा-सा बीज भी जिसने विश्वास से पाया,\n"
            "बिन दिखे बीज के वट-वृक्ष-सा वह भीतर छितराया;\n"
            "अंतस्तल में प्रेम की ऐसी अखंड ज्योति जल उठी—\n"
            "सामी! यमराज का झटका फिर उसके पास न आया।"
        ),
        "poetic_en": (
            "Even a speck of bhakti sown inside a trusting breast\n"
            "Spreads like a mighty banyan tree, unseen in root yet blessed.\n"
            "A ceaseless lamp of longing lights the chambers deep within,\n"
            "Where Death's dark sudden blow can strike no more, nor enter in."
        ),
    },

    # ------------------------------------------------------------------
    # Chapter 4: Mahabbat #7–16
    # ------------------------------------------------------------------
    "saami_mahabbat_007": {
        "poetic_hi": (
            "प्रेम की पावन मजलिस में वे अपने आप से मिल गए,\n"
            "विश्वास और आनंद के मधुर बोल हृदय से खिल गए;\n"
            "प्रभु-द्वार के दर्शन रस में डूबते हुए, सामी,\n"
            "गगन-मण्डल की भाँति अचल, शांत, निश्चल रह गए।"
        ),
        "poetic_en": (
            "Within the fellowship of Love, they met their own true core,\n"
            "And spoke warm words of quiet trust and joy for evermore.\n"
            "Tasting the vision at the gate, says Saami, calm and free,\n"
            "They grew as steady as the sky, unmoved eternally."
        ),
    },
    "saami_mahabbat_008": {
        "poetic_hi": (
            "प्रेम-मतवाले साधक सहज निज स्वरूप में समा गए,\n"
            "प्रियतम की तड़प के सिवा सारे संसार भुला गए;\n"
            "उस अद्भुत स्वामी पर तन, मन, धन, मान, प्राण वारे—\n"
            "सामी! वे आठों पहर प्रेम-स्मरण में ग़लतान रह गए।"
        ),
        "poetic_en": (
            "Drunk with pure Love, they settle down inside their natural state,\n"
            "Holding no memory on earth save longing for the Great.\n"
            "Body and mind, wealth, name, and breath—all laid before the One;\n"
            "Forever lost in remembrance, where night and day are one."
        ),
    },
    "saami_mahabbat_009": {
        "poetic_hi": (
            "प्रेम में मस्त वे साधक अपने ही भीतर रमे रहते,\n"
            "सजन की लगन छोड़ किसी अन्य की सुध न धरते;\n"
            "उस मौन परम आकाश में आठों पहर निवास उनका—\n"
            "सकल जगत को अबोध देख सामी साक्षी बने रहते।"
        ),
        "poetic_en": (
            "Steeped in affection, lovers dwell serene inside the Self;\n"
            "Beyond the Beloved's gentle pull, all else lies on the shelf.\n"
            "They keep their watch inside the sky where tongue and word fall mute,\n"
            "Witnessing the hurried world, rooted in stillness absolute."
        ),
    },
    "saami_mahabbat_010": {
        "poetic_hi": (
            "प्रेमियों ने अगम्य तत्त्व का अमूल्य खज़ाना खोज लिया,\n"
            "लोभ-लालच छोड़कर अनोखा लाल-रत्न पा लिया;\n"
            "उस गहरे गुप्त रहस्य को वे जग में उघड़ते नहीं, सामी—\n"
            "नित्य अपनी ही आँखों से निज स्वरूप निहार लिया।"
        ),
        "poetic_en": (
            "True lovers found the hidden wealth no mortal hand can weigh,\n"
            "Claiming the ruby free of greed, beyond the market's sway.\n"
            "They never hawk that secret pearl out loud along the street;\n"
            "Day after day their quiet eyes behold the Self complete."
        ),
    },
    "saami_mahabbat_011": {
        "poetic_hi": (
            "हृदय की पवित्रता बिना परम पवित्र को कौन पा सका?\n"
            "कोई प्रेमी-अनुरागी ही इस गूढ़ मर्म को गा सका;\n"
            "ऊँचे अर्श पर चढ़ जिसने वहदत का एक शब्द सुना—\n"
            "सारे संशय व नाते छोड़ जगत के पार जा सका।"
        ),
        "poetic_en": (
            "Without a heart washed pure and clean, none greets the Stainless One;\n"
            "An ardent lover knows the path beneath the rising sun.\n"
            "Ascending high to hear the sole command of Oneness ring,\n"
            "They shed all doubt and worldly ties to soar on steady wing."
        ),
    },
    "saami_mahabbat_012": {
        "poetic_hi": (
            "जिसने बैठकर ध्यान से वेदांत की वाणियाँ सुनीं,\n"
            "उसने अपने ही भीतर प्रेम की परम सिद्धि गुनी;\n"
            "प्रेम का प्याला पीकर वह सबके प्रति समदर्शी बना—\n"
            "प्रियतम से अलग फिर उसे कोई वस्तु न दिखी सुनी।"
        ),
        "poetic_en": (
            "Who sits in quietness to hear Vedanta's sacred word,\n"
            "Discovers Love's own highest aim inside the breast is stirred.\n"
            "Drinking the cup, they look on all with equal, gentle eye—\n"
            "Seeing no soul apart from Him beneath the turning sky."
        ),
    },
    "saami_mahabbat_013": {
        "poetic_hi": (
            "सच्चे वेदांती असीम बोध के वचन उच्चारते हैं,\n"
            "सामी! गहराई से समझकर वे प्रेमी बन संवारते हैं;\n"
            "सारी व्यर्थ कल्पनाओं को राख बना चेतन में चढ़े—\n"
            "अपने ही साथ मन मिलाकर निर्मल जीवन गुजारते हैं।"
        ),
        "poetic_en": (
            "Knowers of Vedanta speak of wisdom without bound,\n"
            "And through deep insight, Saami says, are ardent lovers found.\n"
            "Burning each fleeting thought to ash, they rise to cloudless grace,\n"
            "Turning the Self back to the Self in pure and calm embrace."
        ),
    },
    "saami_mahabbat_014": {
        "poetic_hi": (
            "जिसने जागकर और विधि से गुरु के वचन सुने,\n"
            "सामी! उसने प्रेम के सच्चे रहस्य मन में बुने;\n"
            "प्रियतम से फिर वह पल भर को भी जुदा न हुआ—\n"
            "बाक़ी विषय-रसों में फँसकर दीदार से दूर रहे गुने।"
        ),
        "poetic_en": (
            "Who wakes and listens carefully to what the Guru speaks,\n"
            "Grasps the true intent of Love and finds the One he seeks.\n"
            "Never again he stands apart from that beloved grace,\n"
            "While others lost in fleeting sweets stay far from the embrace."
        ),
    },
    "saami_mahabbat_015": {
        "poetic_hi": (
            "जिन्होंने जागकर उस अद्भुत दिव्य झलक को देख लिया,\n"
            "पलक झपकने भर को भी वे मुख न फेर सके, प्रिय;\n"
            "सारी चतुराई छोड़ रोम-रोम से तड़पते रहते—\n"
            "सामी! सदा प्रियतम के गाढ़े रंग में रँग लिया।"
        ),
        "poetic_en": (
            "Those who awaken to behold the wondrous sacred light,\n"
            "Cannot divert a single blink from that entrancing sight.\n"
            "Shedding all cleverness of self, they ache in every vein,\n"
            "Steeped deeply in the Beloved's hue, where only Love will reign."
        ),
    },
    "saami_mahabbat_016": {
        "poetic_hi": (
            "प्रेम की यह मिठास अनमोल मोल चुकाए मिलती है,\n"
            "जाकर उनसे पूछो जिन्हें यह भीतर से चख मिलती है;\n"
            "कोरी वाणी त्यागकर वे अनंत शिखर पर चढ़ गए—\n"
            "सामी! अब नित्य प्रियतम की सन्मुख छवि खिलती है।"
        ),
        "poetic_en": (
            "The sweetness of true Love is bought with price beyond all gold;\n"
            "Ask those who tasted it within—no rumor leaves it told.\n"
            "Leaving all chatter far behind, they climb the endless height,\n"
            "And gaze forever face to face upon the Beloved's light."
        ),
    },

    # ------------------------------------------------------------------
    # Chapter 5: Suhagani #10–18
    # ------------------------------------------------------------------
    "saami_suhagani_010": {
        "poetic_hi": (
            "सच्ची सुहागणि वही है जिसके उर में कांधु बसा रहे,\n"
            "जिसने ममता की राई-भर भी मैल न भीतर धरी रहे;\n"
            "सामी कहते हैं—वह आठों पहर प्रेम-रस के जल में,\n"
            "निर्मल, शांत, प्रफुल्लित और संपूर्ण भीगी रहे।"
        ),
        "poetic_en": (
            "She alone is the blessed bride whose Lord rests in her heart,\n"
            "Keeping no mustard-seed of self or selfish stain apart.\n"
            "Forever steeped in waters pure of union calm and deep,\n"
            "She rests, says Saami, safely held where quiet blessings keep."
        ),
    },
    "saami_suhagani_011": {
        "poetic_hi": (
            "धन्य सुहागणि वही, जिसके संग प्रियतम सदा रहते,\n"
            "प्रेम से हर श्वास को संजोकर ध्यान-डोर में पिरोते;\n"
            "उठती उमंग की धार उसके मन से कभी न थमती—\n"
            "जैसे सावन के उफ़ान में, वैसे ही माघ-अगहन शांत बहते।"
        ),
        "poetic_en": (
            "Blessed is the bride who guards each breath in love's soft care,\n"
            "Holding the Beloved close within her inner prayer.\n"
            "The tide of longing swells unchanged through every shifting sky—\n"
            "Full as the monsoon Sawan floods, calm as the winter's sigh."
        ),
    },
    "saami_suhagani_012": {
        "poetic_hi": (
            "वही सुहागणि धन्य है जो अपने घर-मन में पहुँच गई,\n"
            "बिना हार-शृंगार के ही जिसने स्वामी की कृपा लई;\n"
            "भला मुख से उसकी महिमा मैं कैसे बखान करूँ, सामी—\n"
            "वह सदा महबूब से मिली अखंड एकरूप हो गई।"
        ),
        "poetic_en": (
            "Fortunate she who finds the way back to her inner home,\n"
            "Winning her Lord without a gem or gilded golden comb.\n"
            "How could these lips recount her praise or measure out her grace?\n"
            "Forever bound to the Beloved in quiet, close embrace."
        ),
    },
    "saami_suhagani_013": {
        "poetic_hi": (
            "जो सखी अपने अंतःकरण में प्रियतम को मना लेती है,\n"
            "अचल चित्त से सुहाग का अनुपम सुख पा लेती है;\n"
            "मुँह से किसी के आगे वह गूढ़ रहस्य न कहती—\n"
            "सखियों में शोभा पाकर अपना समग्र कुल तरा देती है।"
        ),
        "poetic_en": (
            "She who invites her Lord inside and finds her peace within,\n"
            "Rejoices in true wedded bliss, untroubled by the din.\n"
            "Never she boasts the hidden truth to ears along the street,\n"
            "Yet shines among her friends and lifts her lineage complete."
        ),
    },
    "saami_suhagani_014": {
        "poetic_hi": (
            "धन्य सुहागणि वही जिसे प्रियतम ने स्वयं चुन लिया,\n"
            "संशय-भ्रम सब छोड़कर विनय और अदब में मन बुन लिया;\n"
            "सारी चतुराई त्याग उसने केवल प्रेम को ही स्वीकारा—\n"
            "सामी! सदा सन्मुख प्रियतम का पावन दर्शन सुन लिया।"
        ),
        "poetic_en": (
            "Blessed is the bride the Lord Himself has softly claimed as own;\n"
            "Doubt and illusion slip away where quiet trust has grown.\n"
            "Letting all clever wiles fall off, she honors Love alone,\n"
            "And looks forever face to face upon the Beloved's throne."
        ),
    },
    "saami_suhagani_015": {
        "poetic_hi": (
            "वही सुहागणि धन्य है जिसके भीतर सच्ची तड़प रहे,\n"
            "जीते-जी जागकर जो संसार-मोह से अलग रहे;\n"
            "मन से द्वैत और पराएपन की सारी जड़ काटकर—\n"
            "सामी! वह सदा महबूब से मिलकर अद्वैत में रहे।"
        ),
        "poetic_en": (
            "Fortunate the heart that holds a deep, unquenched desire,\n"
            "Awakening in this very life above the worldly mire.\n"
            "Casting out every root of two from thought and memory,\n"
            "Forever joined with the Beloved, she lives in unity."
        ),
    },
    "saami_suhagani_016": {
        "poetic_hi": (
            "हजारों सखियाँ बाहरी शृंगार करतीं, सुहागणि विरली एक,\n"
            "सामी! जिसके हृदय में प्रियतम की सच्ची लगन अनेक;\n"
            "भीतर खोजकर उसी ने असीम आत्मसुख को पाया—\n"
            "बाक़ी सब दिखावे के बोलों में भ्रमित रहीं बेसुध देख।"
        ),
        "poetic_en": (
            "A thousand deck themselves in silk; the true bride is but one—\n"
            "She whose deep yearning seeks the Lord until the goal is won.\n"
            "Asking within, she tastes the bliss of the unbounded Self,\n"
            "While vain companions chatter on, bound back on maya's shelf."
        ),
    },
    "saami_suhagani_017": {
        "poetic_hi": (
            "हजारों साज-सज्जा करें, पर सच्ची सुहागणि एक अकेली,\n"
            "जिसने विश्वास संग विनम्रता की पावन माला पहन ले ली;\n"
            "सुख-शय्या पर नित्य स्वामी संग प्रेम-मिलन करती वह—\n"
            "अन्य सखियाँ लगन गँवाकर व्यर्थ ही भटक रहीं अकेली।"
        ),
        "poetic_en": (
            "Though thousands dress in outward pride, one rare bride wears the sign—\n"
            "A garland of humility strung strong on faith divine.\n"
            "Upon the couch of quiet peace she greets her Lord each day,\n"
            "While others drift distressed and lost, having turned their love away."
        ),
    },
    "saami_suhagani_018": {
        "poetic_hi": (
            "अपने स्वामी को पाकर वह रानियों की भी महारानी बनी,\n"
            "सामी! उसके सिर पर अपार महिमा की छत्र-छानी तनी;\n"
            "समस्त ऋद्धियाँ और सिद्धियाँ दासी बनकर सेवा करतीं—\n"
            "प्रियतम स्वयं करुणा-भरी दृष्टि से निहारते प्रेम-धनी।"
        ),
        "poetic_en": (
            "Winning her Lord, she stands supreme—the queen above all queens;\n"
            "Splendor and honor crown her path in quiet, boundless scenes.\n"
            "Powers and treasures attend her steps like handmaids in her hall,\n"
            "And the Beloved's tender gaze rests on her over all."
        ),
    },
}
