#!/usr/bin/env python3
"""Batch 5.10a: Ishq (Alif) #1-24 (san_0570.pdf pp.695-702, book pp.186-193, Part 2).

Launches Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18),
covering Ishq (Alif #1-67, Be #1-20) and Ashiq (Alif #1-122, Be #1-32).
24 visually proofed slokas; highlights include Love & Reason as sun/shadow &
moving/unmoving forms of One (#3-4), Love as envoy (#14), flint & Sage Agastya (#15),
Sasui in burning desert sand (#16), and woodworm + salt-pitcher dissolving (#22-23).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

CHAPTER_META: dict = {
    "uid": "saami_ang_18_ishq_ashiq",
    "genre": "ishq_ashiq",
    "genre_label": "इश्क़ / आशिक़ (Ishq / Ashiq)",
    "id": 18,
    "title": "इश्क़ / आशिक़ (Ishq & Ashiq — Love and the Lover)",
    "theme": "इश्क़ और अक्ल का अद्वैत, ससी का विरह, दीमक-काठ, अनल-मिलन और आशिक़ों के साहस के प्रमाणित श्लोक (प्रगतिशील)।",
    "theme_en": "Authenticated slokas on Ishq (ardent divine love) and Ashiq (the fearless lover), including love-and-reason unity, Sasui's desert longing, and inner dissolution (in progress).",
    "tags": ["ishq", "ashiq", "love", "lover", "advaita", "part-2"],
    "source_ref": "san_0570 Part 2 (book pp.186-267, PDF pp.695-776): Ishq (Alif) #1-24 (in progress)",
    "commentary": (
        "Part 2 Ishq & Ashiq chapter (san_0570 pp.695-776). Opening batch covers Ishq (Alif) #1-24: "
        "love and reason paired like sun and shadow (#3-4), the swing of wonder (#13), love as royal envoy (#14), "
        "flint-and-iron awakening with Sage Agastya (#15), Sasui crossing desert sands (#16), and timber hollowed by the woodworm (#22-23)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_ishq_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Ishq (Alif)",
        "book_page": 186,
        "pdf_page": 695,
        "variants_note": "fn.1 salaha, fn.2 rahan/vandara, fn.3 ashiqui/sati; Part 2 Ishq (Alif) #1",
        "lines_dev": [
            "परची ॾिनो पहो, मुरशिद खास मुरीद खे,",
            "अॻंदि वहंदी इश्क सां, और इनेअ में रहो,",
            "वठनी राह रिंदीअ जी, सिकी सिर ते सहो,",
            "त अचे पाण अल्लाह, मतलबा कंदो मन जा।",
        ],
        "lines_roman": [
            "paracī ɗino paho, muraśida khāsa murīda khe,",
            "aɠaṁdi vahaṁdī iśka sāṁ, aura inea meṁ raho,",
            "vaṭhanī rāha riṁdīa jī, sikī sira te saho,",
            "ta ace pāṇa allāha, matalabā kaṁdo mana jā.",
        ],
        "hi": [
            "सद्गुरु ने परखकर अपने प्रिय शिष्य को यह सच्चा उपदेश दिया—",
            "आगे बढ़ते हुए प्रेम के साथ चल और उसी में सदा लीन रह।",
            "मस्त आशिक़ की राह पकड़कर विरह का बोझ खुशी से सिर पर उठा,",
            "तब स्वयं परमात्मा आकर तेरे मन की सारी अभिलाषा पूरी कर देगा।",
        ],
        "en": [
            "Testing him first, the guide handed his chosen pupil this counsel:",
            "Walk onward steeped in love and abide inside that inward hush.",
            "Take the fearless lover's lane and bear longing lightly on your head—",
            "Then God Himself will step forward and fulfill your heart's wish.",
        ],
        "poetic_hi": (
            "मुरशिद ने निज खास मुरीद को दी यह सीधी राह,\n"
            "इश्क़ संग बढ़ता चल तू थाम उसी की बांह;\n"
            "रिंद-पथ धर शीश पर विरह-भार ले सह—\n"
            "तब अल्लाह खुद आ मिले, पूरी करे मन-कह।"
        ),
        "poetic_en": (
            "The master gave his chosen heir one rule to guide his tread:\n"
            "Move forward braided close to love and keep its hush ahead.\n"
            "Shoulder the bold lover's lane and carry longing's weight—\n"
            "God Himself will come to fill your heart before the gate."
        ),
        "explanation_hi": "'राह रिंदीअ जी'—सद्गुरु शिष्य को बाहरी कर्मकांड नहीं, प्रेम-निष्ठ मस्त आशिक़ी की राह सुझाते हैं।",
        "explanation_en": "Opening Ishq, the master points his pupil toward the bold lover's path of willing devotion.",
    },
    {
        "uid": "saami_ishq_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Ishq (Alif)",
        "book_page": 186,
        "pdf_page": 695,
        "variants_note": "Part 2 Ishq (Alif) #2; 5-line sloka",
        "lines_dev": [
            "हर हर हथु म पाअ, इश्क जे असरार में,",
            "सियाणप जी सामी चए, तती कान्ही जाअ,",
            "जे तोखे पियास पसण जी, त मकणि सीख पचाअ,",
            "भेद बिना लिव लाअ, त सहजि मिलनी सुपरी।",
        ],
        "lines_roman": [
            "hara hara hathu ma pāa, iśka je asarāra meṁ,",
            "siyāṇapa jī sāmī cae, tatī kānhī jāa,",
            "je tokhe piyāsa pasaṇa jī, ta makaṇi sīkha pacāa,",
            "bheda binā liva lāa, ta sahaji milanī suparī.",
        ],
        "hi": [
            "इश्क़ के गहरे रहस्य में हर-हर क्षण अड़ंगा या चालाकी मत डाल,",
            "वहाँ चतुरई के लिए, सामी कहते हैं, ज़रा भी जगह नहीं है।",
            "यदि तुझे सचमुच दर्शन की प्यास है तो इस सीख को हृदय में पचा ले—",
            "सारे भेद छोड़कर लिव लगा, तभी सहज ही सुंदर प्रियतम मिल जाएगा।",
        ],
        "en": [
            "Do not meddle restlessly inside love's secret mystery,",
            "For cleverness, says Saami, holds no room at all inside.",
            "If thirst to see really burns you, digest this single lesson—",
            "Drop divisions and fix your gaze; effortlessly the Friend appears.",
        ],
        "poetic_hi": (
            "इश्क़-रहस्य में बार-बार चालाकी मत डाल,\n"
            "सामी वहाँ सयानपन का नहीं कोई भी हाल;\n"
            "प्यास हो गर दर्शन की तो इतनी सीख पचा—\n"
            "भेद छोड़ लिव ला तू सहज मिलें प्रिय रा।"
        ),
        "poetic_en": (
            "Keep clumsy cleverness away from love's deep mystery,\n"
            "No room remains for shrewd debate inside that quiet sea.\n"
            "If thirst to see burns bright in you, absorb this counsel plain—\n"
            "Drop splitting thoughts and fix your love; the Friend arrives again."
        ),
        "explanation_hi": "'सियाणप जी कान्ही जाअ'—प्रेम के रहस्य में चतुरई बाधा है; भेद-रहित लिव से सहज मिलन होता है।",
        "explanation_en": "Shrewd calculation has no seat inside love; undivided attention brings effortless meeting.",
    },
    {
        "uid": "saami_ishq_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Ishq (Alif)",
        "book_page": 186,
        "pdf_page": 695,
        "variants_note": "fn.4 pācho (shadow), fn.5 jaṁga/joṭī (battle/match); Part 2 Ishq (Alif) #3",
        "lines_dev": [
            "इश्कु ॿिओ आबो, अक्लु बीही पाणही,",
            "सूरज साणु लॻो रहे, जीएं सूरज जो सायो,",
            "मिली इश्कु अक्ल सां, सामी समायो,",
            "मन मिरचो लायो, समझी पांहिंजो पाण सां।",
        ],
        "lines_roman": [
            "iśku ɓio ābo, aklu bīhī pāṇahī,",
            "sūraja sāṇu laɠo rahe, jīeṁ sūraja jo sāyo,",
            "milī iśku akla sāṁ, sāmī samāyo,",
            "mana miraco lāyo, samajhī pāṁhiṁjo pāṇa sāṁ.",
        ],
        "hi": [
            "इश्क़ स्वयं सूर्य जैसा प्रकाश है और अक्ल (बुद्धि) मानो दूसरी छाया,",
            "वह ठीक वैसे ही इश्क़ के संग लगी रहती है जैसे सूरज की परछाई।",
            "सामी कहते हैं, जब इश्क़ और अक्ल दोनों मिलकर एकरूप हो गए,",
            "तो मन का सारा भ्रम-जंग उतर गया और स्वयं को स्वयं से पहचान लिया।",
        ],
        "en": [
            "Love shines first like the radiant sun while reason stands beside,",
            "Trailing close behind its light just as the sun casts shade.",
            "When love and intellect merge as one, says Saami, calm descends—",
            "Casting off the mind's rust to know the Self directly.",
        ],
        "poetic_hi": (
            "इश्क़ तेजस्वी सूर्य है, अक्ल खड़ा उसकी छाँव,\n"
            "ज्यों सूरज संग परछाई रहे बांधे दोनों पाँव;\n"
            "इश्क़-अक्ल मिल एक हुए सामी मिटे विवाद—\n"
            "मन का जंक उतर गया पाया आत्म-संवाद।"
        ),
        "poetic_en": (
            "Love blazes as the morning sun with reason standing near,\n"
            "Trailing close beside its warmth like shadows crisp and clear.\n"
            "Once love and intellect agree, says Saami, strife is done—\n"
            "Mind's heavy rust dissolves away and Self knows Self as One."
        ),
        "explanation_hi": "इश्क़ और अक्ल को सूरज और छाया मानकर सामी दिखाते हैं कि सच्चा प्रेम बुद्धि का शत्रु नहीं, उसका स्रोत है।",
        "explanation_en": "Cast as sun and shadow, love is not reason's foe but the very radiance that shapes it.",
    },
    {
        "uid": "saami_ishq_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Ishq (Alif)",
        "book_page": 187,
        "pdf_page": 696,
        "variants_note": "Part 2 Ishq (Alif) #4; paired with #3",
        "lines_dev": [
            "इश्क साणु अक्लु, मिलियो रहे मुंड जो,",
            "जीएं सुन आकास सां, पाणीअ मिलियो जलु,",
            "जीएं तेज अगनि सां, मेघु मिलियो बादल,",
            "सामी चलु अचलु, ॿई रूप हिक जा।",
        ],
        "lines_roman": [
            "iśka sāṇu aklu, miliyo rahe muṁḍa jo,",
            "jīeṁ suna ākāsa sāṁ, pāṇīa miliyo jalu,",
            "jīeṁ teja agani sāṁ, meghu miliyo bādala,",
            "sāmī calu acalu, ɓaī rūpa hika jā.",
        ],
        "hi": [
            "इश्क़ के साथ अक्ल (बुद्धि) आरंभ से ही गुँथी हुई रहती है—",
            "जैसे शून्य आकाश से और जल पानी से अविच्छिन्न मिला रहता है,",
            "जैसे तेज़ आग से और वर्षा-मेघ बादल से जुड़े रहते हैं,",
            "सामी कहते हैं, वैसे ही चर और अचर दोनों एक ही परमतत्व के दो रूप हैं।",
        ],
        "en": [
            "From the very root, reason abides woven right into love—",
            "As emptiness stays joined to sky, and river runs in water,",
            "As brightness clings to flame, and raincloud rides inside the cloud:",
            "Both moving and still, says Saami, are two faces of the One.",
        ],
        "poetic_hi": (
            "इश्क़ संग अक्ल सदा मिली आदि से होय,\n"
            "ज्यों शून्य गगन में और जल पानी में सोय;\n"
            "तेज मिले ज्यों आग में मेघ बादलों संग—\n"
            "चल और अचल सामी एक ही प्रभु के अंग।"
        ),
        "poetic_en": (
            "From the beginning, intellect sits braided into love,\n"
            "Like silence woven in the sky or raincloud high above.\n"
            "As shimmer lives inside the fire and water keeps the tide—\n"
            "Moving and still, says Saami, are one single Lord inside."
        ),
        "explanation_hi": "शून्य-आकाश, तेज-अग्नि और मेघ-बादल के तीन युग्मों से इश्क़ और अक्ल तथा चर-अचर का अद्वैत स्पष्ट होता है।",
        "explanation_en": "Sky-void, flame-glow, and cloud-rain prove love/reason and moving/still share one root.",
    },
    {
        "uid": "saami_ishq_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Ishq (Alif)",
        "book_page": 187,
        "pdf_page": 696,
        "variants_note": "fn.1 varatī (seized), variant 'mana (Ko.)'; Part 2 Ishq (Alif) #5; 3-line sloka",
        "lines_dev": [
            "अची इश्क रखियो, जोर जंहिंजे जीअ में,",
            "तंहिं चिंता मिटाई चित्त जी, चेतन रसु चखियो,",
            "सुतह सिध लखियो, सामी चए सरूप खे।",
        ],
        "lines_roman": [
            "acī iśka rakhiyo, jora jaṁhiṁje jīa meṁ,",
            "taṁhiṁ ciṁtā miṭāī citta jī, cetana rasu cakhiyo,",
            "sutaha sidha lakhiyo, sāmī cae sarūpa khe.",
        ],
        "hi": [
            "जिसके हृदय में आकर इश्क़ ने अपना गहरा प्रभाव जमा लिया,",
            "उसने चित्त की सारी चिंताएँ मिटा दीं और चेतना का मधुर रस चख लिया।",
            "सामी कहते हैं, उसने स्वतः ही सीधे अपने परम स्वरूप का दर्शन कर लिया।",
        ],
        "en": [
            "Into whichever soul love stepped and planted its full strength,",
            "It scrubbed anxiety away and gave pure awareness to drink.",
            "Spontaneously and straight, says Saami, he saw his own true Form.",
        ],
        "poetic_hi": (
            "जिस हिय आ बैठा इश्क़ लेकर पूरा जोर,\n"
            "मिट गई चिंता चित्त की उगा चेतना-भोर;\n"
            "सामी सहज ही सिद्ध लखा निज स्वरूप साक्षात—\n"
            "बिन भटके खुल गई भीतर अमृत की प्रात।"
        ),
        "poetic_en": (
            "Wherever love arrives and sets its steady anchor deep,\n"
            "Worries melt out of the mind and waking flavors leap.\n"
            "Direct and uncontrived, says Saami, right before his sight—\n"
            "His very Form stands plain inside unbroken morning light."
        ),
        "explanation_hi": "सच्चे इश्क़ की शक्ति चिंता को जड़ से मिटाकर सीधे स्व-स्वरूप का अनुभव कराती है।",
        "explanation_en": "Love's arrival sweeps worry clear and reveals the true Form without strain.",
    },
    {
        "uid": "saami_ishq_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Ishq (Alif)",
        "book_page": 187,
        "pdf_page": 696,
        "variants_note": "Part 2 Ishq (Alif) #6",
        "lines_dev": [
            "आशिक कीन लिकनि, सूरज जान हिन लोक में,",
            "सदा अलबेलनि जा, रता नैण रहनि,",
            "काण न कॾनि कहिंजी, सूरीअ पर सहनि,",
            "अठई पहर वहनि, सामी सुपीरिनि सां।",
        ],
        "lines_roman": [
            "āśika kīna likani, sūraja jāna hina loka meṁ,",
            "sadā alabelani jā, ratā naiṇa rahani,",
            "kāṇa na kaɗani kahiṁjī, sūrīa para sahani,",
            "aṭhaī pahara vahani, sāmī supīrini sāṁ.",
        ],
        "hi": [
            "सच्चे आशिक़ इस संसार में सूर्य की तरह छिपकर नहीं रहते,",
            "उन मतवालों की आँखें सदैव प्रेम-रंग में लाल डूबी रहती हैं।",
            "वे किसी की अधीनता नहीं मानते, यहाँ तक कि शूली की पीड़ा भी हँसकर सहते हैं,",
            "और आठों पहर, सामी कहते हैं, अपने सुंदर प्रियतम के संग रहते हैं।",
        ],
        "en": [
            "True lovers never hide themselves, shining like the sun on earth,",
            "Their radiant eyes stay forever reddened deep with love.",
            "Bowing to no timid master, they even smile through the stake—",
            "Moving all eight watches, says Saami, with the Beloved.",
        ],
        "poetic_hi": (
            "आशिक छुपते नहीं कभी ज्यों सूरज खुले आकाश,\n"
            "अलबेलों की रतन आँखें प्रेम-रंग में खास;\n"
            "किसी की काण न करें, सह लें सूली के वार—\n"
            "आठों पहर सामी बहें प्रीतम संग निरधार।"
        ),
        "poetic_en": (
            "No lover ducks behind a veil, bright as the midday sun,\n"
            "Their carefree eyes stay glowing red where tears and rapture run.\n"
            "They bow to no proud tyrant, enduring even the stake—\n"
            "Walking all eight watches, says Saami, wide awake."
        ),
        "explanation_hi": "सूरज की तरह प्रकट, निर्भीक और शूली तक सहने वाले आशिक़ आठों पहर प्रियतम संग रहते हैं।",
        "explanation_en": "Fearless as the visible sun, true lovers endure even the stake without leaving the Friend.",
    },
    {
        "uid": "saami_ishq_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Ishq (Alif)",
        "book_page": 188,
        "pdf_page": 697,
        "variants_note": "fn.1 camani (eyelids/lashes); Part 2 Ishq (Alif) #7",
        "lines_dev": [
            "जे तोखे पियास पसण जी, त आशिक अलॻु थीअ,",
            "अखिन जी अलकनि में, जोड़ी रखिन जीअ,",
            "लिव लाई लूं लूं सां, प्रेम पियालो पीअ,",
            "त सामी चए सदीअ, हाजुरु ॾिसिन होतु खे।",
        ],
        "lines_roman": [
            "je tokhe piyāsa pasaṇa jī, ta āśika alaɠu thīa,",
            "akhina jī alakani meṁ, joṛī rakhina jīa,",
            "liva lāī lūṁ lūṁ sāṁ, prema piyālo pīa,",
            "ta sāmī cae sadīa, hājuru ɗisina hotu khe.",
        ],
        "hi": [
            "यदि तुझे प्रियतम के दर्शन की सच्ची प्यास है, तो सबसे निराला आशिक़ बन जा,",
            "अपनी पलकों के कोनों में सदैव उसी के प्राण जोड़े रख।",
            "रोम-रोम से सच्ची लिव लगाकर प्रेम का प्याला पी ले—",
            "तब, सामी कहते हैं, तू सदैव अपने प्रियतम को प्रत्यक्ष हाज़िर देखेगा।",
        ],
        "en": [
            "If thirst to see burns real in you, stand apart as a lover,",
            "Keeping your soul joined closely inside the corners of your eyes.",
            "Fix steady gaze with every pore and drink devotion's cup—",
            "Then forever, says Saami, you will see the Beloved right here.",
        ],
        "poetic_hi": (
            "प्यास हो गर दर्शन की तो सबसे न्यारा होय,\n"
            "पलकों के इन कोनों में प्राण वही रख सोय;\n"
            "रोम-रोम से लगन लगा पी प्रेम-प्याला आज—\n"
            "हाज़िर देखे सामी तब निज प्रीतम सिरताज।"
        ),
        "poetic_en": (
            "If thirst for sight grips truly, stand distinct in love's own dress,\n"
            "Anchoring your spirit right where quiet lashes press.\n"
            "Fasten every pore in trust and drink the brimming cup—\n"
            "Before you, says Saami, the Beloved will rise up."
        ),
        "explanation_hi": "'अखिन जी अलकनि में'—प्रतीक्षा जब पलकों और रोम-रोम में उतरती है, तभी प्रियतम प्रत्यक्ष हाज़िर दिखता है।",
        "explanation_en": "Keeping devotion poised at the corners of one's eyelids unveils constant Presence.",
    },
    {
        "uid": "saami_ishq_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Ishq (Alif)",
        "book_page": 188,
        "pdf_page": 697,
        "variants_note": "fn.2 usārī (laments); Part 2 Ishq (Alif) #8",
        "lines_dev": [
            "आशिकु कुरलाए, पसण काण पिरिनि जी,",
            "दरद भरीयूं दाल्हूं करे, सभ खे बुधाए,",
            "को करे महर मुन ते, सजणु मिलाए,",
            "अहड़ो को आहे, जो तपति मिटाए मन जी?",
        ],
        "lines_roman": [
            "āśiku kuralāe, pasaṇa kāṇa pirini jī,",
            "darada bharīyūṁ dālhūṁ kare, sabha khe budhāe,",
            "ko kare mahara muna te, sajaṇu milāe,",
            "ahaṛo ko āhe, jo tapati miṭāe mana jī?",
        ],
        "hi": [
            "आशिक़ अपने प्रियतम को देखने के लिए करुण विलाप कर रहा है,",
            "पीड़ा भरी ऊँची पुकारें करते हुए वह सबको सुनाकर पूछता है—",
            "क्या कोई मुझ दीन पर दया करके मेरे सजन से मिलन करवा देगा?",
            "क्या कोई ऐसा है जो मेरे मन की इस विरह-तपन को मिटा सके?",
        ],
        "en": [
            "The lover cries aloud, aching to behold the Beloved,",
            "Sending wounded calls across the crowd for all to hear:",
            "Will someone show mercy on this poor one and bring the Friend?",
            "Is there anyone at all who can cool this burning heart?",
        ],
        "poetic_hi": (
            "प्रीतम-दरस को आशिक करुण पुकार लगाए,\n"
            "दर्द-भरी सब चीखें रो-रो सबको सुनाए;\n"
            "कोई मेहर करे मुझ पर सजन मिला दे आज—\n"
            "है क्या कोई जो शीतल करे मन की तपती दाह?"
        ),
        "poetic_en": (
            "The lover wails in yearning just to catch the Beloved's face,\n"
            "Calling out through aching sighs in every market place:\n"
            "Will someone spare a kindness and bring the Friend inside?\n"
            "Who walks this earth able to cool the fever I can't hide?"
        ),
        "explanation_hi": "पक्षी जैसी करुण पुकार ('कुरलाए') सच्ची व्याकुलता को बिना संकोच संसार के आगे व्यक्त करती है।",
        "explanation_en": "Like a lonely bird calling, the yearning heart cries unashamedly for union.",
    },
    {
        "uid": "saami_ishq_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Ishq (Alif)",
        "book_page": 188,
        "pdf_page": 697,
        "variants_note": "fn.3 vichhoṛe jī darada jī māriyala (struck by separation's ache); Part 2 Ishq (Alif) #9",
        "lines_dev": [
            "बिरहनि कुरलाए, विछुड़ी वर अगम कों,",
            "रोए रतु अखिन मूं, दरि दरि वलझाए,",
            "सामी चए को सुपिरी, आणी मिलाए,",
            "अहड़ो को आहे, दरदवंदु दातारु जनु?",
        ],
        "lines_roman": [
            "birahani kuralāe, vichuṛī vara agama koṁ,",
            "roe ratu akhina mūṁ, dari dari valajhāe,",
            "sāmī cae ko supirī, āṇī milāe,",
            "ahaṛo ko āhe, daradavaṁdu dātāru janu?",
        ],
        "hi": [
            "अगम्य प्रियतम से बिछुड़ी हुई विरहिणी तड़प-तड़पकर पुकार रही है,",
            "आँखों से खून के आँसू बहाती हुई वह दर-दर भटकती है।",
            "सामी कहते हैं, वह पूछती है—क्या कोई मेरा सुंदर प्रियतम लाकर मिला दे,",
            "क्या कोई ऐसा दर्द-भरा दातार (सद्गुरु) है जो यह कृपा करे?",
        ],
        "en": [
            "Parted from the Unreachable Groom, the longing bride cries out,",
            "Weeping crimson tears while wandering restless door to door.",
            "Oh, says Saami, if someone could only lead the Beloved back—",
            "Is there any tender giver anywhere who feels this ache?",
        ],
        "poetic_hi": (
            "अगम वर से बिछुड़ी विरहिणी विलाप करे अपार,\n"
            "खून के आँसू रोए भटके दर-दर हर इक द्वार;\n"
            "सामी कोई मेरा सुपिरी लाकर मुझे मिलाए—\n"
            "क्या कोई दर्द-भरा दातार जो यह पीड़ा हर जाए?"
        ),
        "poetic_en": (
            "Torn from the Unseen Bridegroom, the weeping bride laments,\n"
            "Blood-red tears stain every lane where frantic hope relents.\n"
            "Oh, bring my Lovely Lord back home, she begs with breaking breath—\n"
            "Is there no tender healer here who saves a heart from death?"
        ),
        "explanation_hi": "'दरदवंदु दातारु'—केवल वही सद्गुरु विरहिणी का मिलन करा सकता है जिसने स्वयं विरह की पीड़ा जी हो।",
        "explanation_en": "Only a compassionate guide who knows love's ache can restore the parted bride.",
    },
    {
        "uid": "saami_ishq_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Ishq (Alif)",
        "book_page": 189,
        "pdf_page": 698,
        "variants_note": "Part 2 Ishq (Alif) #10; 3-line sloka",
        "lines_dev": [
            "वेलो ऐं वकतु, आशिक गणिनी कीनकी,",
            "मोड़े कियाऊं मन खे, अविद्या कों अबरतू,",
            "सुतह आतम ततु, सामी ॾिसनि सभ में।",
        ],
        "lines_roman": [
            "velo aiṁ vakatu, āśika gaṇinī kīnakī,",
            "moṛe kiyāūṁ mana khe, avidyā koṁ abaratū,",
            "sutaha ātama tatu, sāmī ɗisani sabha meṁ.",
        ],
        "hi": [
            "सच्चे आशिक़ शुभ घड़ी और मुहूर्त का हिसाब नहीं लगाते,",
            "उन्होंने अपने मन को अविद्या से मोड़कर विरक्त कर लिया है।",
            "सामी कहते हैं, वे स्वतः ही सबके भीतर एक आत्म-तत्व को देखते हैं।",
        ],
        "en": [
            "True lovers never count out clocks or lucky hours,",
            "Turning their hearts cleanly away from ignorance's grip.",
            "Spontaneously, says Saami, they see the single Self in all.",
        ],
        "poetic_hi": (
            "घड़ी-मुहूर्त आशिक कभी नहीं गिनते बैठकर,\n"
            "अविद्या से मन मोड़ लिया सब भ्रम-जाल हटकर;\n"
            "सामी सहज ही दिख रहा सब घट आत्म-तत्व एक—\n"
            "काल के बंधन से परे मिला अनंत विवेक।"
        ),
        "poetic_en": (
            "True lovers waste no tally counting hours good or bad,\n"
            "Steering the mind far from the fog that keeps the spirit sad.\n"
            "Of its own grace, says Saami, shining plain for all to see—\n"
            "One single Self moves softly inside every living tree."
        ),
        "explanation_hi": "अविद्या से मुड़ते ही समय का भय जाता है और हर घट में एक ही आत्म-तत्व स्वतः दिखता है।",
        "explanation_en": "Turning from illusion ends clock-watching and unveils the one Self spontaneously in all.",
    },
    {
        "uid": "saami_ishq_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Ishq (Alif)",
        "book_page": 189,
        "pdf_page": 698,
        "variants_note": "Part 2 Ishq (Alif) #11; 3-line sloka",
        "lines_dev": [
            "सीको कोठाए, मुंहुं सां आशिकु पाणखे,",
            "को विरलो पाणु पतंग जान, जीअंदे जलाए,",
            "जंहिंखे लखाए, सामी दरसनु सुपरी।",
        ],
        "lines_roman": [
            "sīko koṭhāe, muṁhuṁ sāṁ āśiku pāṇakhe,",
            "ko viralo pāṇu pataṁga jāna, jīaṁde jalāe,",
            "jaṁhiṁkhe lakhāe, sāmī darasanu suparī.",
        ],
        "hi": [
            "ज़बान से तो हर कोई अपने आपको आशिक़ कहलवाता है,",
            "पर कोई विरला ही पतंगे की भाँति जीते-जी अपने अहं को जला पाता है।",
            "सामी कहते हैं, उसी विरले को प्रियतम अपना प्रत्यक्ष दर्शन दिखाता है।",
        ],
        "en": [
            "Plenty call themselves lovers merely with boasting lips,",
            "Yet rare is the moth that burns itself alive in truth.",
            "Only to that rare one, says Saami, the Beloved shows His face.",
        ],
        "poetic_hi": (
            "कहलाएं सब मुँह से हम ही आशिक़ ख़ास,\n"
            "पर विरला पतंगा जले जीते-जी विश्वास;\n"
            "सामी वही देखता सुंदर प्रीतम-रूप—\n"
            "बाकी सब बातों के हैं झूठे-कोरे धूप।"
        ),
        "poetic_en": (
            "Everyone claims the lover's name with ready, boastful tongue,\n"
            "Few burn alive just like the moth when midnight lamps are hung.\n"
            "Only before that quiet ash, says Saami, waits the grace—\n"
            "Where the Beloved steps out clear and shows a living face."
        ),
        "explanation_hi": "जुबानी आशिक़ी आसान है; दर्शन केवल जीते-जी अहं जलाने वाले पतंगे-से विरले को मिलता है।",
        "explanation_en": "Lip-service is cheap; direct vision comes only to moth-like self-surrender.",
    },
    {
        "uid": "saami_ishq_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Ishq (Alif)",
        "book_page": 189,
        "pdf_page": 698,
        "variants_note": "fn.1 tiyāgī (renouncer), fn.2 ekāntī (solitary mystic); Part 2 Ishq (Alif) #12; 3-line sloka",
        "lines_dev": [
            "मगनु थिया मुशताक़, ॾिसी मुंहुं महबूब जो,",
            "दोसनि संदे दर जी, नितु मसतकि लाइनि खाक,",
            "पाण नवाजिया पाक, से खासा खिलवतदार थिया।",
        ],
        "lines_roman": [
            "maganu thiyā muśatāqa, ɗisī muṁhuṁ mahabūba jo,",
            "dosani saṁde dara jī, nitu masataki lāini khāka,",
            "pāṇa navājiyā pāka, se khāsā khilavatadāra thiyā.",
        ],
        "hi": [
            "प्रियतम का मुखड़ा देखकर उत्कट प्रेमी आनंद-मग्न हो गए,",
            "वे मित्र के द्वार की धूल नित्य अपने माथे पर लगाते हैं।",
            "उन पवित्र साधकों पर प्रभु ने स्वयं कृपा बरसाई और वे उसके खास एकांत-सहचर हो गए।",
        ],
        "en": [
            "Beholding the Beloved's face, ardent souls sank into bliss,",
            "Rubbing dust from the Friend's own threshold daily on their brows.",
            "Favored by grace, those clean hearts became His intimate companions.",
        ],
        "poetic_hi": (
            "प्रीतम-मुख देख हुए मग्न वे मुशताक़,\n"
            "दर की धूल नित्य लगाएं माथे पावन ख़ाक;\n"
            "खुद प्रभु ने किया निहाल उन निर्मल दास—\n"
            "पा गए एकांत-वास प्रीतम के बिल्कुल पास।"
        ),
        "poetic_en": (
            "One glimpse of the Beloved's face filled ardent hearts with calm,\n"
            "Dust from His doorway brushed their brows like morning's cooling balm.\n"
            "Honored by grace, those spotless souls grew intimate and dear—\n"
            "Granted a quiet inner room forever close and near."
        ),
        "explanation_hi": "'खिलवतदार'—जो प्रियतम के द्वार की धूल को विनम्रता से माथे पर लगाते हैं, वे उसके अंतरंग एकांत के साथी बनते हैं।",
        "explanation_en": "Humility at the Beloved's threshold earns intimate entry into inner solitude.",
    },
    {
        "uid": "saami_ishq_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Ishq (Alif)",
        "book_page": 190,
        "pdf_page": 699,
        "variants_note": "fn.1 fitī kaī/kurbāna kaī (sacrificed); Part 2 Ishq (Alif) #13",
        "lines_dev": [
            "चटिक पई चोली, अजायबु इश्क जी,",
            "दह दिस ॿीअनि दोस खे, फिकर सां फोली,",
            "अची चड़हिसि ओचती, हैरत हिंडोली,",
            "सामी सिरु ओली, सहजे मिलिया सुपरी।",
        ],
        "lines_roman": [
            "caṭika paī colī, ajāyabu iśka jī,",
            "daha disa ɓīani dosa khe, phikara sāṁ pholī,",
            "acī caṛhisi ocatī, hairata hiṁḍolī,",
            "sāmī siru olī, sahaje miliyā suparī.",
        ],
        "hi": [
            "इश्क़ के अद्भुत रंग में मानो उसके हृदय पर बिजली की चिंगारी आ गिरी,",
            "गहन चिंतन के साथ उसने दसों दिशाओं में प्रियतम को ढूँढना शुरू किया।",
            "अचानक विस्मय की झूला-पालकी (हिंडोली) उसके भीतर आकर चढ़ गई—",
            "सामी कहते हैं, सिर न्यौछावर करते ही सहज ही सुंदर प्रियतम मिल गया।",
        ],
        "en": [
            "Love's astonishing lightning spark struck straight across the heart,",
            "Searching ten directions closely with fierce attentive thought.",
            "Suddenly astonishment's high swing lifted him aloft—",
            "Offering his head, says Saami, he met the Friend with ease.",
        ],
        "poetic_hi": (
            "अनोखी इश्क़-चिंगारी आ गिरी दिल बीच,\n"
            "दसों दिशाओं खोजा सजन चिंतन संग सींच;\n"
            "अचानक हैरत की झूली आ चढ़ी अंतर-पार—\n"
            "सामी शीश वारते ही सहज मिला प्रिय यार।"
        ),
        "poetic_en": (
            "A startling spark of wonder lit straight across the breast,\n"
            "Scanning all ten corners round without a moment's rest.\n"
            "All at once amazement swung him soaring off the ground—\n"
            "Offering his pride, says Saami, the Lovely One was found."
        ),
        "explanation_hi": "'हैरत हिंडोली'—जब गहन खोज के बाद विस्मय की लहर उठती है तो अहं-त्याग से सहज मिलन होता है।",
        "explanation_en": "Sudden awe lifts the seeker onto wonder's swing until surrender brings effortless union.",
    },
    {
        "uid": "saami_ishq_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Ishq (Alif)",
        "book_page": 190,
        "pdf_page": 699,
        "variants_note": "Part 2 Ishq (Alif) #14",
        "lines_dev": [
            "पाण पिरिनि जी दाति, इश्क मुकाऊं एलची,",
            "रीझी वियो रहति सां, जिते ॾींहुं न राति,",
            "मिटी वई मन मूं, सामी चए सभ ताति,",
            "इश्क इलाही जाति, थी जाति सुञाती जाति खे।",
        ],
        "lines_roman": [
            "pāṇa pirini jī dāti, iśka mukāūṁ elacī,",
            "rījhī viyo rahati sāṁ, jite ɗīṁhuṁ na rāti,",
            "miṭī vaī mana mūṁ, sāmī cae sabha tāti,",
            "iśka ilāhī jāti, thī jāti suñātī jāti khe.",
        ],
        "hi": [
            "स्वयं प्रियतम की ओर से मिला उपहार—इश्क़—मानो उनका भेजा हुआ राजदूत है,",
            "वह प्रेम-सन्देश देकर उस देश ले गया जहाँ न दिन है न रात।",
            "सामी कहते हैं, मन की सारी जलन और व्याकुलता मिट गई,",
            "और ईश्वरीय प्रेम में स्वयं आत्म-सत्ता ने अपने मूल स्वरूप को पहचान लिया।",
        ],
        "en": [
            "Love comes as the Beloved's gift—an envoy sent from home,",
            "Drawing the glad soul onward past both day and night.",
            "Every fever left the mind, says Saami, wholly cool—",
            "Through divine love's essence, Being recognized itself.",
        ],
        "poetic_hi": (
            "प्रीतम का भेजा हुआ इश्क़ एक एलची ख़ास,\n"
            "ले गया उस देश जहाँ न दिन-रात का पास;\n"
            "मिट गई मन की तपन सब सामी हुआ शांत—\n"
            "इश्क़-जाति ने खुद अपनी जाति लखी नितांत।"
        ),
        "poetic_en": (
            "Sent straight from the Beloved as a royal envoy bright,\n"
            "Love leads the willing traveler past both day and night.\n"
            "All fever drains out of the mind into enduring peace—\n"
            "Pure Being recognizes Being, and wandering footsteps cease."
        ),
        "explanation_hi": "'इश्क़ मुकाऊं एलची'—प्रेम स्वयं ईश्वर का दूत है जो आत्मा को काल से परे उसके मूल स्वरूप से मिलाता है।",
        "explanation_en": "Love serves as God's own ambassador leading Being straight back to self-recognition.",
    },
    {
        "uid": "saami_ishq_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Ishq (Alif)",
        "book_page": 190,
        "pdf_page": 699,
        "variants_note": "Part 2 Ishq (Alif) #15; flint-steel & Sage Agastya image",
        "lines_dev": [
            "इश्क जॻायो, सामी सुम्ही जीअ खे,",
            "जीएं चकमक लोह खे, चित री चलायो,",
            "अगसतु जियां आचमनु करी, सागरु सुकायो,",
            "सूरजु सिर आयो, अविद्या उंधे न रहे।",
        ],
        "lines_roman": [
            "iśka jaɠāyo, sāmī sumhī jīa khe,",
            "jīeṁ cakamaka loha khe, cita rī calāyo,",
            "agasatu jiyāṁ ācamanu karī, sāgaru sukāyo,",
            "sūraju sira āyo, avidyā uṁdhe na rahe.",
        ],
        "hi": [
            "इश्क़ ने, सामी कहते हैं, सोई हुई आत्मा को झकझोर कर जगा दिया,",
            "जैसे चकमक पत्थर लोहे से टकराकर बिना सोच-विचार के चिंगारी जगा देता है।",
            "उसने ऋषि अगस्त्य की तरह एक ही आचमन में भव-सागर सुखा डाला—",
            "सूर्य सीधे सिर पर चमक उठा और अविद्या का अंधेरा टिक न सका।",
        ],
        "en": [
            "Love startled the sleeping soul awake, says Saami,",
            "Like flint striking hard iron with sparks beyond mere thought.",
            "Like Sage Agastya sipping dry the sea in one swift gulp—",
            "The sun rose straight overhead and blindness' dark dissolved.",
        ],
        "poetic_hi": (
            "सोए जीव को इश्क़ ने जगाया तुरंत प्रहार,\n"
            "ज्यों चकमक लोहा छुए उठे आग की धार;\n"
            "अगस्त्य-सा आचमन कर सुखा दिया भव-नीर—\n"
            "सूरज सिर पर चढ़ गया मिटा अविद्या-चीर।"
        ),
        "poetic_en": (
            "Love struck the drowsy spirit wide awake in one bright shock,\n"
            "Like iron answering sudden flint across a silent rock.\n"
            "Sipping the ocean dry at once as sage Agastya did—\n"
            "The midday sun cleared every dark illusion where it hid."
        ),
        "explanation_hi": "चकमक-लोहा की त्वरित चिंगारी और अगस्त्य के आचमन से सामी अविद्या पर ज्ञान-सूर्य की विजय बताते हैं।",
        "explanation_en": "Flint on steel and Agastya's sip show how swiftly love awakens noon-bright clarity.",
    },
    {
        "uid": "saami_ishq_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Ishq (Alif)",
        "book_page": 191,
        "pdf_page": 700,
        "variants_note": "fn.1 hadd (limit); Part 2 Ishq (Alif) #16; Sasui legend",
        "lines_dev": [
            "इश्कु इलाही दाति, सामी ससी री अॻी,",
            "वञी पुछु तिनि कों, जनि इहाई ताति,",
            "लॻा रहनि लख में, पुछनि ॾींहुं न राति,",
            "दरसनु घुरनि दाति, अठई पहर अजीब कों।",
        ],
        "lines_roman": [
            "iśku ilāhī dāti, sāmī sasī rī aɠī,",
            "vañī puchu tini koṁ, jani ihāī tāti,",
            "laɠā rahani lakha meṁ, puchani ɗīṁhuṁ na rāti,",
            "darasanu ghurani dāti, aṭhaī pahara ajība koṁ.",
        ],
        "hi": [
            "ईश्वरीय इश्क़ एक दिव्य देन है, सामी कहते हैं, ससी की तरह तपकर आगे बढ़ने से मिलता है,",
            "जाकर उन्हीं से पूछो जिनके हृदय में यही विरह की आग धधकती है।",
            "वे उस अनंत में ऐसे लगे रहते हैं कि दिन और रात की खबर ही नहीं पूछते,",
            "और आठों पहर उस अद्भुत प्रभु से केवल दर्शन का दान माँगते हैं।",
        ],
        "en": [
            "Divine love is God's own gift—walk forward brave as Sasui,",
            "Go ask those burning souls who carry that same fierce thirst.",
            "Locked on the Unseen, they check neither daylight nor nightfall—",
            "Asking that wondrous One all eight watches simply for sight.",
        ],
        "poetic_hi": (
            "इश्क़ इलाही दात है सामी ससी-समान,\n"
            "पूछो उन्हीं से जिनके मन में धधके तपन-प्रान;\n"
            "अनंत लगन में दिन-रात की गिनती गई भूल—\n"
            "आठों पहर अजीब से मांगें बस दरस का फूल।"
        ),
        "poetic_en": (
            "Divine love is a gift from God, earned fierce as Sasui trod,\n"
            "Go question those whose aching hearts burn purely for the Lord.\n"
            "Absorbed inside the Unseen, they check neither sun nor moon—\n"
            "Begging the wondrous Friend all day for sight's bright afternoon."
        ),
        "explanation_hi": "सिंधी लोक-नायिका ससी का मरुस्थल-तप ईश्वर-प्रेम की उस अडिग तड़प का प्रतीक है जो दिन-रात नहीं देखती।",
        "explanation_en": "Sindhi heroine Sasui's desert trek embodies tireless longing blind to clock or fatigue.",
    },
    {
        "uid": "saami_ishq_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Ishq (Alif)",
        "book_page": 191,
        "pdf_page": 700,
        "variants_note": "Part 2 Ishq (Alif) #17; 3-line sloka",
        "lines_dev": [
            "आशिकु कोठाए, त सर्फो छॾि सरीर जो,",
            "ॾेई सिरु सतगुर खे, पेरु अॻे पाए,",
            "तॾी लिव लाए, सामी सुपीरिनि सां।",
        ],
        "lines_roman": [
            "āśiku koṭhāe, ta sarpho chaɗi sarīra jo,",
            "ɗeī siru satagura khe, peru aɠe pāe,",
            "taɗī liva lāe, sāmī supīrini sāṁ.",
        ],
        "hi": [
            "यदि आशिक़ कहलाना चाहता है तो देह की चिंता और मोह त्याग दे,",
            "अपना सिर सतगुरु को सौंपकर ही इस पथ पर कदम आगे बढ़ा।",
            "सामी कहते हैं, तभी सुंदर प्रियतम के साथ सच्ची लिव लग सकेगी।",
        ],
        "en": [
            "If you wish to be named a lover, drop all fuss for the body,",
            "Offer your head to the true Guru before stepping ahead.",
            "Only then, says Saami, does devotion lock onto the Beloved.",
        ],
        "poetic_hi": (
            "आशिक़ बनना हो तो छोड़ देह-परवाह का मोह,\n"
            "शीश गुरु को सौंपकर धर तू आगे पांव;\n"
            "सामी तभी लग सके सच्ची प्रीतम-लोर—\n"
            "मिट जाए सब संशय खुले दर्शन की भोर।"
        ),
        "poetic_en": (
            "Claim the lover's title only when body-fear drops dead,\n"
            "Placing your head at the Guru's feet before you step ahead.\n"
            "Only then, says Saami, clean and steady runs the bond—\n"
            "Locking your devotion straight onto the Friend beyond."
        ),
        "explanation_hi": "'सिरु सतगुर खे ॾेई'—अहं का त्याग और गुरु-समर्पण ही आशिक़ी की पहली शर्त है।",
        "explanation_en": "Dropping concern for the body and surrendering ego to the Guru opens real love.",
    },
    {
        "uid": "saami_ishq_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Ishq (Alif)",
        "book_page": 191,
        "pdf_page": 700,
        "variants_note": "variant 'hūa (Ko.)'; Part 2 Ishq (Alif) #18",
        "lines_dev": [
            "अॻे कुअ परिया, पिरिनि जे प्यार जा,",
            "नाना वाक विसाल जा, लिकनि अण घड़िया,",
            "बुधी बिन कननि सां, थिया आशिक लोक चरिया,",
            "वञी सिर चड़हिया, सामी सधा सही करे।",
        ],
        "lines_roman": [
            "aɠe kua pariyā, pirini je pyāra jā,",
            "nānā vāka visāla jā, likani aṇa ghaṛiyā,",
            "budhī bina kanani sāṁ, thiyā āśika loka cariyā,",
            "vañī sira caṛhiyā, sāmī sadhā sahī kare.",
        ],
        "hi": [
            "प्रियतम के प्रेम के संदेश मानो शिखरों से गूँजती पुकार बनकर उतरे,",
            "मिलन के अनेक अद्भुत और अनगढ़े वचन मानो हवा में छिपे हैं।",
            "बिना कानों के उन्हें सुनकर आशिक़ संसार की दृष्टि में दीवाने हो गए,",
            "सामी कहते हैं, सब मर्म समझकर वे शिखर-सिर पर जा चढ़े।",
        ],
        "en": [
            "Echoes of the Beloved's love fell softly across distant peaks,",
            "Unshaped words of union lie hidden everywhere around.",
            "Hearing them without ears, lovers turned mad to worldly eyes—",
            "Reading the truth straight, says Saami, they climbed the summit.",
        ],
        "poetic_hi": (
            "प्रीतम-प्यार के झरने मानो गूँजें शिखर-पार,\n"
            "मिलन की अनगढ़ वाणी छिपी रहे निराकार;\n"
            "बिना कान सुन आशिक जग को लगें दीवान—\n"
            "सामी मर्म पहचान चढ़े चोटी पर सुजान।"
        ),
        "poetic_en": (
            "Calls of the Beloved's love echo across far crests,\n"
            "Unwritten words of union hide where silence lightly rests.\n"
            "Hearing them without an ear, lovers seem wild and mad—\n"
            "Yet knowing truth, says Saami, they climb the summit glad."
        ),
        "explanation_hi": "'बुधी बिन कननि सां'—अनाहत नाद सुनकर जो लोग जग को पगले लगते हैं, वे असल में सत्य के शिखर पर पहुँचते हैं।",
        "explanation_en": "Hearing unstruck union makes lovers look mad below while standing atop the crest.",
    },
    {
        "uid": "saami_ishq_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Ishq (Alif)",
        "book_page": 192,
        "pdf_page": 701,
        "variants_note": "Part 2 Ishq (Alif) #19",
        "lines_dev": [
            "इश्कु लायो जन, से दीवाना दोस जा,",
            "बिना सिक सजन जी, ॿी ॻाल्हि कान ॾिसनि,",
            "अगिआ साणु अजीब जी, आयो पूजनु कनि,",
            "सामी सदा रहनि, दीवाना दरबार में।",
        ],
        "lines_roman": [
            "iśku lāyo jana, se dīvānā dosa jā,",
            "binā sika sajana jī, ɓī ɠālhi kāna ɗisani,",
            "agiā sāṇu ajība jī, āyo pūjanu kani,",
            "sāmī sadā rahani, dīvānā darabāra meṁ.",
        ],
        "hi": [
            "जिन्होंने सच्चा इश्क़ लगा लिया, वे उस मित्र के दीवाने हो गए,",
            "प्रियतम की चाह के सिवा उन्हें कोई दूसरी बात नहीं दिखाई देती।",
            "उस अद्भुत प्रभु की आज्ञा के अनुसार वे सदा सेवा-पूजन करते हैं,",
            "और, सामी कहते हैं, नित्य उसी के दरबार में दीवाने बनकर रहते हैं।",
        ],
        "en": [
            "Those who caught real love turned fiercely mad for the Friend,",
            "Blind to every other tale besides longing for His face.",
            "Serving only by the wondrous Lord's quiet command—",
            "Forever, says Saami, they linger ecstatic at His court.",
        ],
        "poetic_hi": (
            "इश्क़ लगाया जिसने वह दीवाना दोस का,\n"
            "प्रीतम-चाह बिन सूझे न कोई भेद-खोस का;\n"
            "अजीब की आज्ञा में निज सेवा करे तमाम—\n"
            "सामी दरबार में मस्त रहे सुबह और शाम।"
        ),
        "poetic_en": (
            "Whoever catches love's bright spark turns mad for the Beloved,\n"
            "No other story steals his sight or moves his steadfast mood.\n"
            "Worshiping purely as the Wondrous One Himself decrees—\n"
            "He stays ecstatic in His court, says Saami, quite at ease."
        ),
        "explanation_hi": "'दीवाना दरबार में'—अन्य सब बातों से दृष्टि हटकर केवल प्रियतम के दरबार में सेवा-समर्पण ही सच्ची पूजा है।",
        "explanation_en": "True devotion drops rival errands to wait joyfully inside the Beloved's court.",
    },
    {
        "uid": "saami_ishq_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Ishq (Alif)",
        "book_page": 192,
        "pdf_page": 701,
        "variants_note": "fn.1 ābād/bharpūra (filled), fn.2 śakti/tāqat (strength); Part 2 Ishq (Alif) #20; 3-line sloka",
        "lines_dev": [
            "अची थियो मामूरु, इश्क अणांगो जीअ में,",
            "तंहिं सकति सभु कसी करे, कियाईं चकनाचूरु,",
            "कंहिंखे सलां सूरु, सामी सुपीरिनि जो।",
        ],
        "lines_roman": [
            "acī thiyo māmūru, iśka aṇāṁgo jīa meṁ,",
            "taṁhiṁ sakati sabhu kasī kare, kiyāīṁ cakanācūru,",
            "kaṁhiṁkhe salāṁ sūru, sāmī supīrini jo.",
        ],
        "hi": [
            "मेरे हृदय में आकर वह विकट और प्रचंड इश्क़ पूरी तरह छा गया,",
            "उसने मेरी सारी शक्ति और अभिमान को कसकर चकनाचूर कर दिया।",
            "सामी कहते हैं, मैं अपने सुंदर प्रियतम की यह अनकही पीड़ा किसे जाकर सुनाऊँ?",
        ],
        "en": [
            "A fierce, unyielding love moved in and filled my whole breast,",
            "Wringing out my stubborn strength and shattering it to dust.",
            "To whom, says Saami, could I tell this sweet ache of the Friend?",
        ],
        "poetic_hi": (
            "हृदय में आ छा गया कठिन इश्क़ भरपूर,\n"
            "मेरी सारी अकड़-बल कर दिया चकनाचूर;\n"
            "सामी सुंदर प्रीतम की यह मीठी पीड़ा गभीर—\n"
            "किसके आगे खोल कहूं नैनों के दुख-नीर।"
        ),
        "poetic_en": (
            "A steep, commanding love arrived and packed my heart inside,\n"
            "Squeezing out my boasted strength and crumbling all my pride.\n"
            "Who could grasp, says Saami, the sweet ache the Friend has sown?\n"
            "Better to guard it silent in the quiet breast alone."
        ),
        "explanation_hi": "'चकनाचूरु'—सच्चा प्रेम जब पूर्णतः भर जाता है तो अहं की सारी शक्ति टूटकर विनम्रता में बदल जाती है।",
        "explanation_en": "Overwhelming love shatters boasted strength into tender, silent longing.",
    },
    {
        "uid": "saami_ishq_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Ishq (Alif)",
        "book_page": 192,
        "pdf_page": 701,
        "variants_note": "fn.3 lagī (struck/blew), fn.4 kul-ī/samūrī (wholly); Part 2 Ishq (Alif) #21",
        "lines_dev": [
            "अची वाअ घुली, अज़गैबी इश्क जी,",
            "वई तंहिंजी लेज में, लूं मान सभु भुली,",
            "वसियो मेघु महर जो, पियो चेतन चंदु खुली,",
            "मिटी कलप कुली, सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "acī vāa ghulī, azagaibī iśka jī,",
            "vaī taṁhiṁjī leja meṁ, lūṁ māna sabhu bhulī,",
            "vasiyo meghu mahara jo, piyo cetana caṁdu khulī,",
            "miṭī kalapa kulī, sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "अदृश्य लोक से प्रेम की शीतल पवन आकर बह गई,",
            "उसी की उमंग में मान-अभिमान और लोक-लाज सब भुला दिए गए।",
            "कृपा का बादल बरस उठा और चेतन-चंद्र पूरी तरह खिल गया—",
            "सारी कल्पना मिट गई और, सामी कहते हैं, मन अत्यंत शीतल हो गया।",
        ],
        "en": [
            "A breeze blown from the unseen realm swept gently in with love,",
            "Sweeping away all clinging pride and fear of public scorn.",
            "Mercy's raincloud opened wide, unveiling awareness' moon—",
            "Every fantasy dissolved, says Saami, leaving cool delight.",
        ],
        "poetic_hi": (
            "अदृश्य इश्क़ की पवन आ डोली मन के द्वार,\n"
            "लोक-लाज और मान सब भुला दिए एक बार;\n"
            "मेहर-मेघ बरस गया खिल उठा चेतन-चंद—\n"
            "मिट गई सारी कल्पना, सामी शीतल आनंद।"
        ),
        "poetic_en": (
            "A wind drawn from the unseen sky blew softly in with love,\n"
            "Carrying pride and worry off like clouds that lift above.\n"
            "Mercy's shower fell below as awareness' moon shone bright—\n"
            "Fantasy dissolved, says Saami, into cool delight."
        ),
        "explanation_hi": "'मेघु महर जो' और 'चेतन चंदु'—दिव्य प्रेम की बयार कृपा और शीतल बोध को एक साथ बरसाती है।",
        "explanation_en": "Grace's unseen breeze brings both mercy's monsoon and the cool moon of clarity.",
    },
    {
        "uid": "saami_ishq_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Ishq (Alif)",
        "book_page": 193,
        "pdf_page": 702,
        "variants_note": "Part 2 Ishq (Alif) #22; woodworm & salt-pitcher dissolving into Sindhu",
        "lines_dev": [
            "काठीअ घुणु खाए, तीएं इश्कु लॻो अरवाह खे,",
            "सामी रिड़ही वियो सुन में, लिव लारी लाए,",
            "जीएं घाघर लूण जी, सिंधु में समाए,",
            "सागरु सुकाए, अॻा जोति अजीब जी।",
        ],
        "lines_roman": [
            "kāṭhīa ghuṇu khāe, tīeṁ iśku laɠo aravāha khe,",
            "sāmī riṛhī viyo suna meṁ, liva lārī lāe,",
            "jīeṁ ghāghara lūṇa jī, siṁdhu meṁ samāe,",
            "sāgaru sukāe, aɠā joti ajība jī.",
        ],
        "hi": [
            "जैसे लकड़ी को दीमक भीतर ही भीतर खा जाती है, वैसे ही इश्क़ आत्मा को लग गया,",
            "सामी कहते हैं, सच्ची लिव लगाकर वह शून्य-शांति में विलीन हो गया।",
            "जैसे नमक का घड़ा सिंधु नदी में उतरते ही गलकर समा जाता है,",
            "उस अद्भुत ज्योति ने उसके सामने भव-सागर को सुखा दिया।",
        ],
        "en": [
            "As woodworms hollow timber from inside, love took the soul,",
            "Sliding straight into the Void, says Saami, locked in longing.",
            "Like a pitcher made of salt melting deep into the Indus—",
            "The wondrous Light ahead dried up the whole surrounding sea.",
        ],
        "poetic_hi": (
            "ज्यों लकड़ी को घुण लगे भीतर से दे खोखलाय,\n"
            "त्यों इश्क़ लग अरवाह को शून्य बीच ले जाए;\n"
            "ज्यों सिंधु में घड़ा नमक का घुलकर हो एकसार—\n"
            "अद्भुत ज्योति सामने सूख गया भव-पार।"
        ),
        "poetic_en": (
            "Like woodworms eating silent grain until a beam grows light,\n"
            "Love hollowed out the soul and slipped inside the Void from sight.\n"
            "Just as a jar of molded salt melts cleanly in the tide—\n"
            "The wondrous Light dried up the sea and left no shore outside."
        ),
        "explanation_hi": "दीमक-काठ और नमक-घड़े के दो अचूक सिंधी बिंब—अहं भीतर से गलकर अनंत में समा जाता है।",
        "explanation_en": "Woodworm and salt-jar in the Indus show ego emptying quietly from within until it vanishes.",
    },
    {
        "uid": "saami_ishq_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Ishq (Alif)",
        "book_page": 193,
        "pdf_page": 702,
        "variants_note": "Part 2 Ishq (Alif) #23; 3-line companion to #22",
        "lines_dev": [
            "जीएं काठीअ घुणु खाए, तीएं इश्कु लॻो अरवाह खे,",
            "कॾियाईं कलपित खे, लिव लारी लाए,",
            "तनु मनु लुटाए, सामी ॾिनो सीकी।",
        ],
        "lines_roman": [
            "jīeṁ kāṭhīa ghuṇu khāe, tīeṁ iśku laɠo aravāha khe,",
            "kaɗiyāīṁ kalapita khe, liva lārī lāe,",
            "tanu manu luṭāe, sāmī ɗino sīkī.",
        ],
        "hi": [
            "जैसे काठ को घुण भीतर से खा जाता है, वैसे ही आत्मा को इश्क़ लग गया,",
            "सच्ची लिव लगाकर उसने सारी कल्पना को भीतर से निकाल फेंका।",
            "तन और मन दोनों न्यौछावर करके, सामी कहते हैं, उसने अपना सर्वस्व अर्पित कर दिया।",
        ],
        "en": [
            "As woodworms eat the heart of timber, love claimed his spirit,",
            "Locking steady gaze, he pulled every fantasy cleanly out.",
            "Spending both body and mind alike, says Saami, he gave all.",
        ],
        "poetic_hi": (
            "ज्यों काठ में घुण लगे त्यों इश्क़ बसा प्रान,\n"
            "लिव लगाकर काट दी कल्पना की पहचान;\n"
            "तन-मन सब लुटा दिया प्रीतम के निज द्वार—\n"
            "सामी पूरा दे गया न रखा कोई भार।"
        ),
        "poetic_en": (
            "Just as the woodworm claims a beam, love seized his inward breath,\n"
            "Tugging fantasies away that chained his heart to death.\n"
            "Pouring frame and mind alike right on the Friend's own floor—\n"
            "He offered up the whole, says Saami, holding nothing more."
        ),
        "explanation_hi": "जब प्रेम भीतर से कल्पना को खा जाता है तो तन-मन के समर्पण में ज़रा भी हिचक नहीं रहती।",
        "explanation_en": "Once love eats out illusion from within, offering body and mind follows naturally.",
    },
    {
        "uid": "saami_ishq_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Ishq (Alif)",
        "book_page": 193,
        "pdf_page": 702,
        "variants_note": "fn.1 āga/agni (fire), variants 'āśika kani' / 'jo' (Gi., Kr.); Part 2 Ishq (Alif) #24; 3-line sloka",
        "lines_dev": [
            "कुरनी जो फरियादु, आशिकनि खे अंदर में,",
            "जंखे आयो इश्क कोन, सामी चए सवादु,",
            "दरसनु पाए दादु, प्रीत न मटे पांहिंजी।",
        ],
        "lines_roman": [
            "kuranī jo phariyādu, āśikani khe aṁdara meṁ,",
            "jaṁkhe āyo iśka kona, sāmī cae savādu,",
            "darasanu pāe dādu, prīta na maṭe pāṁhiṁjī.",
        ],
        "hi": [
            "आशिक़ों के भीतर मानो विरह की आग और पुकार सदा धधकती रहती है,",
            "पर, सामी कहते हैं, जिन्हें इश्क़ का सच्चा स्वाद लग गया,",
            "वे दर्शन पाकर भी तृप्त होते हैं और अपनी प्रीति को कभी कम नहीं होने देते।",
        ],
        "en": [
            "Inside true lovers burns an aching cry of quiet flame,",
            "Yet those who caught the genuine flavor of devotion, says Saami,",
            "Gain the joy of vision and never trade away their love.",
        ],
        "poetic_hi": (
            "भीतर आशिक़ों के जले विरह-अग्नि-पुकार,\n"
            "जिसको चसका लग गया सच्चे प्रेम-विहार;\n"
            "दरस पाकर दाद मिले सामी मिटे न प्रीति—\n"
            "हरदम गाएं नेह की अमिट अनोखी गीति।"
        ),
        "poetic_en": (
            "Inside real lovers glows a steady cry of hidden fire,\n"
            "Yet tasting love's genuine savor stills each brief desire.\n"
            "Winning sight and joy, says Saami, keeps their faith intact—\n"
            "They never swap devotion for a lesser worldly pact."
        ),
        "explanation_hi": "सच्चा स्वाद चख लेने के बाद दर्शन से आनंद बढ़ता है, पर प्रेम की आग और निष्ठा कभी घटती नहीं।",
        "explanation_en": "Real taste deepens devotion: even after sight arrives, love never fades or swaps sides.",
    },
]
