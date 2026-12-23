#!/usr/bin/env python3
"""Concise, original bilingual explanations (Hindi + English) for all 50 pilot slokas.

Authorship rules:
  - 100% freshly authored; zero copied prose from modern editions.
  - Zero Perso-Arabic codepoints anywhere; zero Devanagari in explanation_en.
  - Explains the concrete metaphor, Vedantic/Bhakti/Sufi concept, and spiritual takeaway.
"""
from __future__ import annotations

SLOKA_EXPLANATIONS = {
    # ---------------- Chapter 1: Maya (Alif) #1–15 ----------------
    "saami_maya_alif_001": {
        "hi": "यह 'सामी जा श्लोक' का आरंभिक श्लोक है। अद्वैत वेदांत के अनुसार जगत का कोई स्वतंत्र अस्तित्व नहीं ('अण हूंदी बाज़ी')—जीव अपनी ही कल्पना ('कलंक') से इसे सत्य मान लेता है और फिर स्वयं के ऊपर अज्ञान का पर्दा ('पटु') डालकर असहाय याचक जैसा दुख उठाता है।",
        "en": "This opening sloka establishes Saami's non-dual thesis: the world is an 'un-existent play' that seems real only through our own imagination. Having thrown a veil over its true Self, the soul begs for help in a helplessness of its own making.",
    },
    "saami_maya_alif_002": {
        "hi": "यहाँ तीन प्रसिद्ध वेदांत दृष्टांत एक साथ आए हैं—अँधेरे में रस्सी को साँप समझना, सीप की चमक को चाँदी समझना और रेगिस्तान में मृगतृष्णा के झूठे जल के पीछे भागना। संसार का आकर्षण भी इसी अज्ञानजनित भ्रम ('अविदिया') का खेल है।",
        "en": "Three classic Vedantic similes appear together: mistaking a rope for a snake, a gleaming shell for silver, and desert shimmer for water. Attachment to Maya is chasing an illusion that dissolves the instant it is seen clearly.",
    },
    "saami_maya_alif_003": {
        "hi": "'मड़ही' (मिट्टी की झोपड़ी) देहाभिमान और सीमित अहंकार का प्रतीक है। जीव उसमें मुँह छिपाकर एक अस्तित्वहीन दरिया में डूबता-उतराता है; केवल सतगुरु का ज्ञान उसे जगाकर उसके निज स्वरूप से फिर एक कर देता है।",
        "en": "The narrow 'earthen hut' symbolizes body-identification and ego. Hiding inside it, the soul plunges into an unreal river of anxiety until the true Guru awakens it and reunites it with its own true Self.",
    },
    "saami_maya_alif_004": {
        "hi": "जैसे स्वप्न में व्यक्ति अनेक जन्मों और घटनाओं का अनुभव करता है पर आँख खुलते ही कुछ भी शेष नहीं रहता, वैसे ही अज्ञान का पर्दा हटने पर संसार का संपूर्ण जन्म-मरण चक्र मिट जाता है।",
        "en": "In a dream, countless lifetimes seem vivid and urgent, yet waking erases them without a trace. Stripping off the veil of ignorance reveals that the whole cycle of imagined births never touched the Self.",
    },
    "saami_maya_alif_005": {
        "hi": "मनुष्य अपने भीतर ही स्थित पूर्ण सुख और सत्य को खोजे बिना बाहर की माया-लहरों में डूबता रहता है। सामी चेतावनी देते हैं कि संकीर्ण देह-दृष्टि छोड़े बिना वास्तविक बोध संभव नहीं।",
        "en": "Although complete fulfillment rests inside, the soul sits forfeiting itself while chasing wave after unreal wave outside. Narrow body-bound vision blocks realization until inward awakening occurs.",
    },
    "saami_maya_alif_006": {
        "hi": "अज्ञान की गहरी नींद से सतगुरु जिसे जगा देते हैं, वह निर्वाण (परम मुक्ति) का विजय-नगाड़ा ('नगारो') बजाता है—अर्थात् मोह और जन्म-भय पर स्थिर आत्म-विजय प्राप्त कर लेता है।",
        "en": "The seeker awakened by the Guru from ignorance's heavy sleep beats the victory drum of nirvana, signifying unshaken triumph over delusion and the dread of rebirth.",
    },
    "saami_maya_alif_007": {
        "hi": "करघे के रूपक ('पाणो-वाणो' = ताना-बाना) से सामी दिखाते हैं कि बिना किसी वास्तविक धागे ('तंतु') के ही माया नाना रूप बुन देती है। जब बुद्धि इन झूठे सुखों के विस्तार में उलझी रहती है, तब परम सत्य दिखाई नहीं देता।",
        "en": "Using a loom metaphor of warp and weft, Saami points out that Maya weaves countless worldly shapes without any real underlying thread. Caught in that phantom fabric of comfort, the intellect misses reality.",
    },
    "saami_maya_alif_008": {
        "hi": "जैसे रस्सी को साँप मानकर मन घबराकर भागता है और दुख की गिनती करता रहता है, वैसे ही जीव व्यर्थ के भय और संशय में फँसता है। सतगुरु केवल इतना दिखाते हैं कि वहाँ साँप नहीं, रस्सी है—और मन तुरंत शांत हो जाता है।",
        "en": "Panic arises only because the rope is misread as a snake, breeding endless calculation of sorrow. The Guru does not fight the snake—only shows what is truly there, untangling every knot inside.",
    },
    "saami_maya_alif_009": {
        "hi": "एक माँ स्वप्न में अपना बालक खो जाने के दुख से तड़पती है, पर जागते ही वह शोक तुरंत समाप्त हो जाता है क्योंकि बच्चा सुरक्षित पास ही है। इसी प्रकार जीव की हीनता और वियोग की पीड़ा केवल आत्म-विस्मृति का सपना है।",
        "en": "Like a mother weeping in a dream over a lost child who is actually safe beside her, the soul's sense of poverty and loss vanishes the moment awakening breaks the spell of forgetfulness.",
    },
    "saami_maya_alif_010": {
        "hi": "माया का प्रभाव केवल जागृत अवस्था तक नहीं, बल्कि उठते-बैठते और नींद तक में व्याप्त रहता है। इसलिए केवल आत्म-ज्ञान में स्थित 'गुरमुख' ही अचल रह पाता है, जो अपनी पहचान देह से नहीं बल्कि चेतना से करता है।",
        "en": "Maya operates relentlessly—rising, sitting, even asleep. Only a 'Gurmukh' (one anchored in the Guru's teaching and awake to the Self) stands unshaken amid her constant restlessness.",
    },
    "saami_maya_alif_011": {
        "hi": "यहाँ माया को प्रियतम प्रभु की ही शक्ति ('माया महबूबनि जी') कहकर सामी सूफी-वेदांत दृष्टि जोड़ते हैं—जिसने सारे जगत पर एक ऐसा नशा चढ़ा दिया है जिससे जीव अपने असली स्वरूप के अतिरिक्त अन्य रूप मान बैठता है।",
        "en": "Calling Maya the power of the Beloved Lord unites Sufi and Vedantic thought: her intoxicating spell makes every being assume a borrowed identity apart from the real Self.",
    },
    "saami_maya_alif_012": {
        "hi": "संसार के नाना प्रकार के उपद्रव और विकार उसी अज्ञान के नशे की उपज हैं। बाह्य साधनों से नहीं, केवल गुरु-ज्ञान के साथ टिकने वाला विरला साधक ही इस प्रचंड आवेग में स्थिर रह पाता है।",
        "en": "All worldly turmoil flows from the intoxication of nescience. Neither willpower nor noise quiets it; only the rare seeker steadied in the Guru's wisdom stays unmoved.",
    },
    "saami_maya_alif_013": {
        "hi": "साधक, योगी, ब्रह्मचारी और कामजित ('यूमि') तपस्वी तक अपनी अहं-बुद्धि के कारण माया से भ्रमित हो सकते हैं। सामी ज़ोर देते हैं कि अहंकार को देह न मानकर केवल सतगुरु की कृपा से ही दुखों से वास्तविक मुक्ति मिलती है।",
        "en": "Even practiced yogis, celibates, and self-disciplined ascetics ('yumi') can fall into identifying with the imagined body. True liberation from suffering comes not through austere pride, but through the Guru's grace.",
    },
    "saami_maya_alif_014": {
        "hi": "प्रत्येक प्राणी के भीतर 'साक्षी' (चैतन्य द्रष्टा) सदा उपस्थित रहता है, परंतु माया की शक्ति से लोग स्वयं को ही भूल जाते हैं और उस निकटतम दृष्टा को देख नहीं पाते।",
        "en": "The silent Witness ('sakhi') abides eternally with every being, yet Maya makes the mind forget its own nature so completely that it overlooks what is closest of all.",
    },
    "saami_maya_alif_015": {
        "hi": "माया ऐसी अनदेखी-अनसुनी धाराएँ बहाती है जिनसे भले-भले विवेकशील लोग भी भ्रमित हो जाते हैं। मानवीय चतुराई से उसे जीतना संभव नहीं; केवल आत्म-बोध और विनम्र समर्पण ही सुरक्षित मार्ग है।",
        "en": "Maya drives subtle, unseen currents capable of sweeping away even noble minds. Cleverness cannot outmaneuver her; only awakening and humble surrender carry a seeker past her net.",
    },

    # ---------------- Chapter 2: Visasi (Alif) #25–30 ----------------
    "saami_visasi_alif_025": {
        "hi": "'विसासी' (अटूट विश्वास वाला साधक) के लिए सत्य का व्रत केवल कर्मकांड नहीं, बल्कि मन को भ्रम से मुक्त रखकर हर क्षण नारायण के चरण-कमलों में अविचल टिकाना है।",
        "en": "For the faithful seeker ('visasi'), the vow of Truth means more than ritual—it is keeping the mind free from illusion and continuously anchored in Narayana's lotus feet.",
    },
    "saami_visasi_alif_026": {
        "hi": "सतगुरु के आत्मज्ञान से विश्वासी को प्रियतम दूर नहीं, बल्कि सर्वत्र प्रत्यक्ष ('विद्यमानु') दिखाई देते हैं। जगत को स्वप्नवत् समझकर वह निर्वाण पाता है और उसका श्रम कभी निष्फल नहीं होता।",
        "en": "Through the Guru's Self-knowledge, the Beloved is not distant but unmistakably present everywhere. Recognizing the world as dream-like, the faithful soul attains nirvana with zero wasted effort.",
    },
    "saami_visasi_alif_027": {
        "hi": "जिसने गुरु-ज्ञान से भटकाव त्यागकर प्रेम से मन को जीत लिया हो, उसके लिए जगत में कोई शत्रु शेष नहीं रहता। सारे दोष और शिकायतें मिटने पर वह पूर्ण समभाव में स्थिर बैठता है।",
        "en": "Once love conquers the restless mind and turns it from distraction, enmity vanishes entirely. With faults and grudges erased, the seeker abides calmly in equanimity toward all.",
    },
    "saami_visasi_alif_028": {
        "hi": "जड़ी-बूटियों और पत्तों के रूपक से संयम व साधना को दर्शाया गया है—पाँचों इन्द्रियों ('पंज रना') को वश में कर और आडंबर छोड़कर साधक अंतर्मन के आतम-राम के सम्मुख स्थित होता है।",
        "en": "Herbs and leaves symbolize inner remedies of self-discipline. Restraining the five senses and discarding outward show, the faithful ascend to rest before the indwelling Self, Rama.",
    },
    "saami_visasi_alif_029": {
        "hi": "मनमोहन की मुरली सुनने का अर्थ है भीतर की दिव्य अनहद-ध्वनि और प्रेम-चेतना में लीन होना। तब सुरति रात-दिन प्रभु में बँधी रहती है और विश्वास का खूँटा अंतराकाश ('गगन') में अडिग गड़ जाता है।",
        "en": "Hearing the Enchanter's flute evokes absorption in inner divine melody. Day and night, awareness stays tethered inside the quiet sky of consciousness by unshakable faith.",
    },
    "saami_visasi_alif_030": {
        "hi": "'तवक्कुल' (ईश्वर पर पूर्ण भरोसा) को सामी मज़बूत बेड़े की उपमा देते हैं—सच्चे भरोसे से सहज ही प्रियतम मिल जाते हैं, जबकि कच्चे व अधूरे सांसारिक सहारों वाले यात्री बीच धारा में थककर डूब जाते हैं।",
        "en": "Total trust in the Divine ('tawakkul') is compared to a well-lashed raft crossing deep waters effortlessly, whereas flimsy, half-bound worldly supports tire travelers out and sink.",
    },

    # ---------------- Chapter 3: Bhakti #1–10 ----------------
    "saami_bhakti_001": {
        "hi": "सामी के अनुसार भक्ति सर्वोच्च अवस्था है क्योंकि वह अहंकार ('ख़ुदी') और मेरापन ('ममता') को जड़ से नष्ट करती है। गुरु-ज्ञान से समृद्ध भक्त मानो प्रभु-दरबार का अंतरंग मित्र बन जाता है।",
        "en": "Devotion ranks highest because it uproots possessiveness ('mamata') and ego ('khudi'). Guided by the Guru's insight, the devotee enters the royal court of the Divine as an intimate friend.",
    },
    "saami_bhakti_002": {
        "hi": "सच्ची प्रतीति से प्राप्त भक्ति मनुष्य को विनम्र बनाती है—वह सबके आगे झुकता है और संपूर्ण विश्व को उसी एक चेतन परमात्मा की जीवंत लीला ('चमतकारु') के रूप में देखता है।",
        "en": "Trust-born devotion dissolves self-conceit into humility. Bowing gently before all beings, the devotee perceives the entire universe as the radiant expression of one pure Consciousness.",
    },
    "saami_bhakti_003": {
        "hi": "भक्ति से अज्ञान का अंधकार मिटते ही जीव 'विदेही' दशा में पहुँचता है—अर्थात् शरीर में रहते हुए भी आकाश की तरह अलिप्त, निर्लिप्त और शांत।",
        "en": "When devotion clears the darkness of ignorance, the seeker enters the 'bodiless' state—still walking in a physical frame, yet as untouched and spacious as the open sky.",
    },
    "saami_bhakti_004": {
        "hi": "ऐतिहासिक दृष्टि से यह अत्यंत प्रेरक श्लोक है: सामी रविदास (चमार), कबीर (जुलाहा), दादू दयाल (पिंजारा) और सैण (नाई) जैसे निर्गुण संतों का उदाहरण देकर घोषित करते हैं कि भक्ति जाति-पाँति से परे सबको तारती है।",
        "en": "A landmark egalitarian verse: citing Sant Ravidas (cobbler), Sant Kabir (weaver), Sant Dadu (cotton-carder), and Sant Sain (barber), Saami affirms that sincere devotion redeems regardless of caste or social rank.",
    },
    "saami_bhakti_005": {
        "hi": "बिना हृदय की भक्ति के शास्त्र-चर्चा केवल खोखला वाग्विलास है। जैसे परिवार में प्रेम-सहयोग के बिना पूर्णता नहीं, वैसे ही प्रियतम की कृपा-भक्ति के बिना आत्मा को सच्ची निश्चिंतता नहीं मिलती।",
        "en": "Learning without heartfelt devotion rings empty. Just as household life stays incomplete without loving partnership, the soul reaches carefree peace only through intimate union with the Beloved.",
    },
    "saami_bhakti_006": {
        "hi": "वेद, पुराण या गीता का केवल बाह्य पाठ तब तक अधूरा है जब तक 'ग़ैर गुमानु' (दूसरों से श्रेष्ठता और द्वैत का घमंड) दूर न हो। अहंकार मिटते ही प्रियतम प्रत्यक्ष अनुभव में आ जाते हैं।",
        "en": "Reciting the Vedas, Puranas, or Gita cannot substitute for love if the pride of 'otherness' remains. Drop that conceit, and the ever-present Beloved is known directly.",
    },
    "saami_bhakti_007": {
        "hi": "यहाँ समर्पित भक्त की उपमा सुलक्षणी वधू से दी गई है जो अपने आचरण और प्रेम से पति (ईश्वर) को रिझाती है—ऐसी प्रसन्न और एकरस आत्मा ही सच्चे संत और महंत की पदवी पाती है।",
        "en": "The devoted seeker is likened to a virtuous bride who delights her Lord through pure love. That serene harmony, not outward rank, marks a true saint or master.",
    },
    "saami_bhakti_008": {
        "hi": "सच्चे साधुजन अपनी अनुभूति की साखी देते हैं कि जिसने एक ही दिव्य ज्योति में पूरे संसार को देख लिया, वेद-विचार उसे अहंकारी नहीं बल्कि और अधिक विनम्र तथा शांत बना देता है।",
        "en": "Experienced sages testify that seeing the whole cosmos shine inside one Light produces deep humility—not intellectual pride—grounded in lived Vedic contemplation.",
    },
    "saami_bhakti_009": {
        "hi": "अभिमान-रहित हृदय ही सतगुरु से दीक्षा और दिव्य दर्शन का अधिकारी बनता है। वह ज्ञान-अमृत पीकर आकाश के समान विशाल, निर्मल और अडोल हो जाता है।",
        "en": "Only an egoless heart receives the Guru's living initiation and vision. Drinking that nectar of immortality, it grows as calm, vast, and unshaken as the sky.",
    },
    "saami_bhakti_010": {
        "hi": "सामी अद्भुत उपमा देते हैं—जैसे बिना किसी दिखते बीज से विशाल वट-वृक्ष उग आता है, वैसे ही भक्ति का नन्हा-सा कण भीतर बढ़ते-बढ़ते संपूर्ण चेतना को छा लेता है और साधक मृत्यु-भय से मुक्त हो जाता है।",
        "en": "Like a great banyan expanding seemingly without a visible seed, even a tiny spark of devotion fills the inner life with fearless awareness where the shock of Death loses its hold.",
    },

    # ---------------- Chapter 4: Mahabbat #7–16 ----------------
    "saami_mahabbat_007": {
        "hi": "सच्ची 'महब्बत की मजलिस' (प्रेमियों का सत्संग) बाह्य भीड़ नहीं, बल्कि अपने निज स्वरूप से मिलन की सभा है। वहाँ विश्वास और आनंद के वचन गूँजते हैं और मन आकाश-सा स्थिर हो जाता है।",
        "en": "The true 'assembly of Love' is inward reconciliation with the Self. Filled with words of trust and joy, those who gather at the threshold grow as poised as the open sky.",
    },
    "saami_mahabbat_008": {
        "hi": "सूफी मस्ती और सहज-वेदांत यहाँ एक रूप हैं—सच्चा प्रेमी तन, मन, धन, मान और प्राण सब कुछ उस अद्भुत स्वामी पर न्योछावर कर सदा उसके स्मरण में डूबा ('ग़लतान') रहता है।",
        "en": "Sufi intoxication meets natural Vedanta: offering body, mind, wealth, honor, and breath to the Wonder, lovers remain wholly immersed in joyful remembrance.",
    },
    "saami_mahabbat_009": {
        "hi": "'अर्श' (परम आकाश) उस मौन अनुभूति का स्थान है जहाँ वाणी समाप्त हो जाती है। वहाँ निवास करते हुए प्रेमी संसार की बालवत् भाग-दौड़ को साक्षी भाव से देखते हैं।",
        "en": "The wordless 'highest heaven' stands for silent realization beyond speech. Anchored there at every watch, lovers observe the busy world compassionately like a silent witness.",
    },
    "saami_mahabbat_010": {
        "hi": "सच्चा प्रेमी बिना किसी लालच ('तमा') के अगम्य आत्म-रत्न पा लेता है, पर वह उसका प्रचार या दिखावा नहीं करता—वह मौन रहकर प्रतिदिन अपनी ही अंतर्दृष्टि से निज स्वरूप निहारता है।",
        "en": "Free from greed, true lovers uncover the priceless ruby of the Self, yet never boast of it in public—quietly beholding it with their own inner eyes every day.",
    },
    "saami_mahabbat_011": {
        "hi": "अंतःकरण की शुद्धता ('पाकी') के बिना परम पवित्र से मिलन संभव नहीं। जो प्रेमी उच्चतम चेतना में पहुँचकर 'वहदत' (अद्वैत एकता) की वाणी सुन लेता है, उसके सारे संशय और बंधन कट जाते हैं।",
        "en": "Purity of heart is the doorway to the Pure One. Rising to hear the solitary call of Oneness ('wahdat'), the ardent seeker drops every doubt and worldly entanglement.",
    },
    "saami_mahabbat_012": {
        "hi": "वेदांत-श्रवण का फल कोरा तर्क नहीं बल्कि प्रेम की सिद्धि और समदर्शिता है। प्रेम-रस पीने वाला व्यक्ति संसार में किसी को भी प्रियतम से भिन्न नहीं मानता।",
        "en": "True listening to Vedanta culminates not in dry debate but in fulfilled Love and equal vision—recognizing no creature anywhere as separate from the Beloved.",
    },
    "saami_mahabbat_013": {
        "hi": "वेदांत और प्रेम-भक्ति परस्पर विरोधी नहीं हैं: जब साधक व्यर्थ कल्पनाओं को राख कर देता है, तब वही ज्ञानी सच्चा प्रेमी बनकर अपने ही निज स्वरूप में रमा रहता है।",
        "en": "Vedanta and ardent love are not rivals: once fleeting thoughts are burned to ash, the knower becomes the purest lover, resting reconciled within the Self.",
    },
    "saami_mahabbat_014": {
        "hi": "जो जागकर और पूर्ण ध्यान ('विध') से गुरु-वचन सुनता है, वह कभी प्रियतम से विमुख नहीं होता; जबकि विषय-वासनाओं में उलझे लोग दीदार (साक्षात्कार) से वंचित रह जाते हैं।",
        "en": "Attentive listening to the awakened Guru anchors the heart permanently in Love, whereas chasing scattered sensory pleasures keeps one distant from direct vision.",
    },
    "saami_mahabbat_015": {
        "hi": "अद्वैत दिव्य झलक मिलने पर अहं की चतुराई ('ॼाणु') स्वयं गिर जाती है। प्रेमी पल भर को भी मुख नहीं फेरते और रोम-रोम से प्रियतम के रंग में रँगे रहते हैं।",
        "en": "Once the radiant vision is glimpsed, calculating cleverness drops away. Lovers cannot avert their gaze for even a blink, remaining deeply dyed in the hue of the Beloved.",
    },
    "saami_mahabbat_016": {
        "hi": "दिव्य प्रेम का अनुभव चर्चा या किताबों से नहीं, बल्कि पूर्ण समर्पण का अनमोल मूल्य चुकाने से मिलता है। जब व्यर्थ की वाणी मौन हो जाती है, तब प्रियतम नित्य सन्मुख दिखाई देते हैं।",
        "en": "Love's sweetness is known only by direct tasting at a priceless cost of surrender. When restless chatter yields to silence, the Beloved stands ever face to face.",
    },

    # ---------------- Chapter 5: Suhagani #10–18 ----------------
    "saami_suhagani_010": {
        "hi": "सुहागणि का रूपक भक्त आत्मा को दर्शाता है—बाह्य प्रतीकों से नहीं, बल्कि मन के भीतर 'ममता' की राई-भर भी मैल न रहने से ही आत्मा को प्रभु-मिलन का सदा-भीगा आनंद मिलता है।",
        "en": "In the bride-soul metaphor, true wedded blessing does not lie in outward signs; only clearing even a speck of possessiveness keeps the heart soaked in lasting union.",
    },
    "saami_suhagani_011": {
        "hi": "सिंधी लोक-ऋतुओं (सावन का उफ़ान, मांग्ह और मंघर का शांत जल) की सुंदर उपमा से सामी बताते हैं कि सच्चे प्रेमी की लगन परिस्थिति या मौसम की भाँति घटती-बढ़ती नहीं, बल्कि हर श्वास में एक-सी बनी रहती है।",
        "en": "Drawing on Sindhi seasons—flooding monsoon Sawan versus calm winter Mangh and Manghar—Saami shows that sincere longing stays steady in every breath and circumstance.",
    },
    "saami_suhagani_012": {
        "hi": "सच्ची सुहागणि को बाहर से हार-शृंगार जुटाने की आवश्यकता नहीं होती; अपने ही अंतर्मन के घर में पहुँचते ही उसे स्वामी सहज ही प्राप्त हो जाते हैं और उसकी महिमा अवर्णनीय हो जाती है।",
        "en": "Outward jewels and cosmetics cannot buy the Lord. Stepping quietly into her own inner sanctuary, the bride-soul wins the Beloved effortlessly—a glory beyond words.",
    },
    "saami_suhagani_013": {
        "hi": "जो आत्मा भीतर ही स्वामी से जुड़कर संतुष्ट होती है, वह अपने आध्यात्मिक अनुभव का शोर नहीं मचाती। उसकी शांत गरिमा स्वयं ही उसे सब सखियों के बीच सुशोभित करती है और कुल को तार देती है।",
        "en": "Quiet fulfillment guards its secret instead of boasting. Such steady humility radiates naturally among companions and uplifts everyone connected to her path.",
    },
    "saami_suhagani_014": {
        "hi": "जब संशय और भ्रम समाप्त हो जाते हैं और साधक 'अदब' (सच्चे आदर व विनम्रता) में ठहरता है, तब मानो प्रियतम स्वयं उसे चुनकर अपने सन्मुख दर्शन देते हैं।",
        "en": "When doubt dissolves into quiet reverence ('adab'), all clever games cease—it feels as though the Beloved Himself has chosen the soul to gaze upon Him face to face.",
    },
    "saami_suhagani_015": {
        "hi": "'जीते-जी जुदाई' अर्थात् जीवन्मुक्ति का भाव: शरीर रहते हुए ही सांसारिक मोह और द्वैत ('बियाई') की जड़ काट देने से साधक सदैव महबूब के साथ एकरस रहता है।",
        "en": "Rising above the world 'while still alive' describes liberation in this very life: uprooting every sense of duality ('biyai') leaves the heart continuously one with the Beloved.",
    },
    "saami_suhagani_016": {
        "hi": "बाह्य आडंबर और दिखावे की भीड़ ('सहसिनि') के बीच सच्ची सुहागणि कोई विरली एक होती है, जिसने भीतर खोजकर असीम आत्मसुख पा लिया है—जबकि बाकी केवल बातों के भ्रम में भटक जाती हैं।",
        "en": "Amid a crowd obsessed with outward display, the genuine seeker is as rare as one in a thousand: looking inward brings bliss of the Self, while empty boasting loops back into illusion.",
    },
    "saami_suhagani_017": {
        "hi": "'हलीमी' (विनम्रता और कोमलता) का हार ही सबसे मूल्यवान आभूषण है। इसी को पहनकर साधक आत्मा शांति की शय्या पर प्रभु से नित्य मिलन करती है, जबकि अभिमानिनी सखियाँ भटकती रह जाती हैं।",
        "en": "Humility ('halimi') is the true garland that adorns the blessed bride. Wearing it leads to daily communion in quiet peace, while proud outward longing wanders lost.",
    },
    "saami_suhagani_018": {
        "hi": "जो आत्मा केवल स्वामी को पा लेती है, उसे किसी छोटी सिद्धि या शक्ति की याचना नहीं करनी पड़ती—सारी ऋद्धियाँ और सिद्धियाँ स्वयं दासी बनकर उसके पीछे चलती हैं और प्रियतम कृपा-दृष्टि से उसे निहारते हैं।",
        "en": "When the soul attains the Lord alone, nothing lesser needs chasing: spiritual powers and treasures attend like handmaids, while the Beloved watches over her with tender grace.",
    },
}
