#!/usr/bin/env python3
"""Batch 5.5b: Visasi (Alif) clear proofed slokas (#2,4,9,11,12,14,15,17-21,24).

Completes chapter 'visasi' (UID 'saami_ang_02_visasi', id=2, 59 verified slokas:
28 from Alif + 31/31 from Be). Slokas with faded/ambiguous scan ink on pp.192-199
(#1, #3, #5, #6, #7, #8, #10, #13, #16, #22, #23) are deferred cleanly to Phase 6.1
for secondary-witness verification rather than guessed.
"""
from __future__ import annotations

CHAPTER_ID = "visasi"
CHAPTER_UID = "saami_ang_02_visasi"

CHAPTER_META_OVERRIDE: dict = {
    "genre_label": "विसासी (अलिफ़/बे)",
    "title": "विसासी प्रकरण: अडिग विश्वास, भीतर का तीर्थ एवं सहज अद्वैत",
    "theme": "अडिग विश्वास, गुरु-वचन में निष्ठा, भीतर का तीर्थ और अहं-मुक्त शांति (भाग 1, 59 प्रमाणित श्लोक)",
    "theme_en": "Steady Trust, Inner Pilgrimage and Effortless Non-duality (Part 1, 59 verified slokas)",
    "source_ref": "san_0570 PDF pp.192–215 (book pp.177–200): Alif #1–39 (28 proofed, 11 faded deferred) & Be #1–31 (31/31 complete)",
    "commentary": (
        "विसासी (विश्वास और गुरु-वचन में अडिग निष्ठा) प्रकरण में संत सामी बताते हैं कि सच्चा भरोसा तर्क या किताबों "
        "का बोझ नहीं बल्कि भीतर की शांत स्थिरता है। यहाँ 'मन मथुरा, दिल द्वारका, काया मंझि काशी' और 'जिअं पाणी हिकु, सामी लहर तरंग में' "
        "जैसे कालजयी श्लोक मिलते हैं।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_visasi_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Visasi (Alif)",
        "book_page": 177,
        "pdf_page": 192,
        "variants_note": "fn.2 वियापकु = प्रवेश करंदड़ (all-pervading)",
        "lines_dev": [
            "वसि मंझि विसाह, वियापकु सारीअ विसु जो,",
            "सहजी सुपिरिनि जी, तूं सामी करि सलाह,",
            "जुड़ी जोति सरूप सां, करे चितु आचाह,",
            "अथी इहा राह, संतनि सा पुरसनि जी।",
        ],
        "lines_roman": [
            "vasi maṁjhi visāha, viyāpaku sārīa visu jo,",
            "sahajī supirini jī, tūṁ sāmī kari salāha,",
            "juṛī joti sarūpa sāṁ, kare citu ācāha,",
            "athī ihā rāha, saṁtani sā purasani jī.",
        ],
        "hi": [
            "संपूर्ण विश्व में व्याप्त उस प्रभु के प्रति अटूट विश्वास में बस जाओ,",
            "सामी कहते हैं, सहज भाव से प्रियतम की राह का परामर्श अपनाओ,",
            "ज्योति-स्वरूप से जुड़कर चित्त को निष्काम और निर्मल बनाओ—",
            "संतों और महापुरुषों का यही सच्चा मार्ग है।",
        ],
        "en": [
            "Dwell deep in trust toward the One pervading the entire cosmos,",
            "Take effortless counsel from the Beloved, says Saami;",
            "Joining with the Form of Light, make the heart wholly desireless—",
            "This alone is the path of true saints and noble souls.",
        ],
        "poetic_hi": (
            "सारे जग में जो रमा है, उसी भरोसे में बस जा,\n"
            "सहज प्रीतम की सलाह ले, मन की तपन मिटा;\n"
            "ज्योति-सरूप से चित जोड़, चाहत सारी धो—\n"
            "सामी! यही साधु-संतों की सीधी राह हो!"
        ),
        "poetic_en": (
            "Settle deep in steady trust toward Him who fills the whole,\n"
            "Take quiet counsel from the Beloved, easy in your soul.\n"
            "Join your heart to pure Light, wash every wish away—\n"
            "That, says Saami, is the straight road where real saints stay."
        ),
        "explanation_hi": "संपूर्ण ब्रह्मांड में व्याप्त सत्ता को मानकर मन को कामना-रहित कर लेना ही संतों का सीधा मार्ग है।",
        "explanation_en": "Living inside steady trust in the All-Pervading naturally empties the heart of restless craving.",
    },
    {
        "uid": "saami_visasi_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Visasi (Alif)",
        "book_page": 178,
        "pdf_page": 193,
        "variants_note": "apparatus variants: 'ले (को)', 'साह (को)'",
        "lines_dev": [
            "जंहिं रिझायो, सामी वरु विसाह सां,",
            "तंहिंखे खावंद खुश थी, ॻलि ॻिचीअ लायो,",
            "चाढ़े सुखपत सेज ते, संसो मिटायो,",
            "अहड़ो रसु आयो, जो मुशकी कुशकी कीनकी।",
        ],
        "lines_roman": [
            "jaṁhiṁ rijhāyo, sāmī varu visāha sāṁ,",
            "taṁhiṁkhe khāvaṁda khuśa thī, g̱ali g̱icīa lāyo,",
            "cāṛhe sukhapata seja te, saṁso miṭāyo,",
            "ahaṛo rasu āyo, jo muśakī kuśakī kīnakī.",
        ],
        "hi": [
            "सामी कहते हैं, जिसने सच्चे विश्वास से अपने स्वामी को रिझा लिया,",
            "उसे मालिक ने प्रसन्न होकर गले से लगाकर अपना बना लिया,",
            "सुख-संपत्ति की सेज पर चढ़ाकर उसका हर संशय मिटा दिया,",
            "ऐसा अद्भुत रस आया कि किसी कष्ट या शुष्कता का नाम न रहा!",
        ],
        "en": [
            "Whoever pleased the divine Lord through steady trust, says Saami,",
            "The Master gladly clasped him warm around the neck;",
            "Lifting him onto the couch of sovereign joy, He erased all doubt—",
            "Such sweet savor flowed that not a speck of strain or dryness stayed!",
        ],
        "poetic_hi": (
            "जिसने पक्के विश्वास से अपने साईं को रिझाया,\n"
            "खुश हो मालिक ने उसे झट गले से लगाया;\n"
            "सुख की सेज चढ़ाकर सारा संसो धो दिया—\n"
            "सामी! ऐसा रस बरसा, दुख-रूखापन कहीं न रहा!"
        ),
        "poetic_en": (
            "Whoever won the Master over through steady, simple trust,\n"
            "Found Him wrapping loving arms around the pilgrim's dust.\n"
            "Set high upon the couch of peace with every doubt undone—\n"
            "Such nectar poured, says Saami, that strain and thirst were gone."
        ),
        "explanation_hi": "जब साधक शंका छोड़कर भरोसा करता है, तब कृपा स्वयं आगे बढ़कर सारा बोझ और संशय उतार देती है।",
        "explanation_en": "Steady trust turns spiritual labor into embrace, wiping away doubt and dryness at once.",
    },
    {
        "uid": "saami_visasi_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Visasi (Alif)",
        "book_page": 179,
        "pdf_page": 194,
        "variants_note": "fn.4 बिरछ = वण (tree); apparatus: 'तन जी (गर)', 'पाइनि (को)'",
        "lines_dev": [
            "सदाईं सीतलु, छाया बूध बिरछ जी,",
            "वीना जी विसाह सां, से नर थिया निरमलु,",
            "लहति मिटी लन मन जी, खाइनि आतमु फलु,",
            "पाई पदु अचलु, पूरचा रहनि पाण में।",
        ],
        "lines_roman": [
            "sadāīṁ sītalu, chāyā būdha biracha jī,",
            "vīnā jī visāha sāṁ, se nara thiyā niramalu,",
            "lahati miṭī lana mana jī, khāini ātamu phalu,",
            "pāī padu acalu, pūracā rahani pāṇa meṁ.",
        ],
        "hi": [
            "बोध-वृक्ष की छाया सदा शीतल और सुखदायी रहती है,",
            "विवेक के विश्वास से वे साधक पूर्णतः निर्मल हो गए,",
            "उनके मन की दौड़ और तड़प मिट गई, वे आत्म-फल का रस चखते हैं,",
            "अटल पद पाकर वे संतुष्ट और शांत अपने भीतर ही बसे रहते हैं।",
        ],
        "en": [
            "Forever cool is the shade beneath the tree of Wisdom,",
            "Through trust in clear discernment those seekers turned pure;",
            "Craving's fever vanished from their minds as they tasted Self-fruit—",
            "Reaching the unshakable state, they rest fulfilled inside themselves.",
        ],
        "poetic_hi": (
            "बोध-वृक्ष की छाँव तो सदा ही शीतल होय,\n"
            "ग्यान-भरोसे साधु मन, निर्मल झलके सोय;\n"
            "तृष्णा की जलन मिटी, आतम-फल नित खाय—\n"
            "अचल पद में सामी, वे अपने आप समाय!"
        ),
        "poetic_en": (
            "Cool forever stays the shade beneath awareness' tree,\n"
            "Where trusting seekers wash the mind spotless, calm, and free.\n"
            "Restless craving fades away while Self-fruit feeds the soul—\n"
            "Settled on the unmoving peak, says Saami, they live whole."
        ),
        "explanation_hi": "ज्ञान की शीतल छाया में बैठते ही मन की भागदौड़ ठहर जाती है और आत्मा अपने स्वाभाविक फल का आनंद लेती है।",
        "explanation_en": "Sitting under wisdom's shade cools feverish desire so the soul simply savors its own natural fruit.",
    },
    {
        "uid": "saami_visasi_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Visasi (Alif)",
        "book_page": 180,
        "pdf_page": 195,
        "variants_note": "apparatus variants: 'पत्तीअ (गर)', 'करीं (को)', 'कीन (को)'",
        "lines_dev": [
            "वचन ते विसाहु, रखनि सिक सचीअ सां,",
            "परुची करिअई पांहिंजो, सामी मरुदु मल्लाहु,",
            "लहज़े मंझि लंघी पवनि, अतका जो दरियाहु,",
            "हहड़ो दाबु दागु, मोटी ईंदअ कीनकी।",
        ],
        "lines_roman": [
            "vacana te visāhu, rakhani sika sacīa sāṁ,",
            "parucī kariaī pāṁhiṁjo, sāmī marudu mallāhu,",
            "lahaze maṁjhi laṁghī pavani, atakā jo dariyāhu,",
            "hahaṛo dābu dāgu, moṭī īṁdaa kīnakī.",
        ],
        "hi": [
            "जो सच्ची लगन से गुरु के वचन पर विश्वास रखते हैं,",
            "सामी कहते हैं, वे उस साहसी केवट (प्रभु) को अपना साथी बना लेते हैं,",
            "पल भर में वे अटक जैसी भयानक नदी को पार कर जाते हैं,",
            "ऐसा अवसर और दाँव बार-बार लौटकर नहीं आता!",
        ],
        "en": [
            "Those who hold faith in the Word with genuine longing,",
            "Win that valiant Boatman as their own close guide, says Saami;",
            "In a single instant they cross the roaring river Atak—",
            "Such a rare fear-free crossing will never turn back again!",
        ],
        "poetic_hi": (
            "जो सच्ची लगन से गुरु-वचन पर विश्वास धरे,\n"
            "उस मर्द-मल्लाह को अपना साथी सहज करे;\n"
            "पल भर में पार करे अटक का गहन दरियाव—\n"
            "सामी! ऐसा दाग़-डर फिर न लौटकर आव!"
        ),
        "poetic_en": (
            "Those who anchor earnest longing firmly on the Word,\n"
            "Take the fearless Boatman as their pilot and their Lord.\n"
            "In a single flash they cross wild Atak's rushing tide—\n"
            "Such a scar or dread, says Saami, never turns inside."
        ),
        "explanation_hi": "सद्गुरु के शब्द पर भरोसा रखने वाला साधक पलक झपकते भवसागर की दुर्गम नदी पार कर लेता है।",
        "explanation_en": "Trust in the Guru's Word recruits the true Boatman, turning a terrifying river into a single-blink crossing.",
    },
    {
        "uid": "saami_visasi_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Visasi (Alif)",
        "book_page": 180,
        "pdf_page": 195,
        "variants_note": "fn.1 पंधु = दौड़ (run/journey); apparatus: 'चाह सामी (गया)'",
        "lines_dev": [
            "महा सूगमु राह, आथी पद अगम जी,",
            "पुहतो कौन पंधु करे, बिना सिक विसाह,",
            "छॾि चिंता चाह, तूं सामी घरु सही करीं।",
        ],
        "lines_roman": [
            "mahā sūgamu rāha, āthī pada agama jī,",
            "puhato kauna paṁdhu kare, binā sika visāha,",
            "chaɗi ciṁtā cāha, tūṁ sāmī gharu sahī karīṁ.",
        ],
        "hi": [
            "उस अगम पद तक पहुँचने की राह असल में बड़ी सरल और सुगम है,",
            "पर बिना लगन और विश्वास के दौड़कर भला कौन वहाँ पहुँचा है?",
            "सामी कहते हैं, चिंता और कामना छोड़कर तुम अपने सच्चे घर को पहचानो!",
        ],
        "en": [
            "The road toward the Unfathomable state is actually wonderfully smooth,",
            "Yet who ever arrived merely by running, devoid of love and trust?",
            "Letting go of worry and craving, says Saami, recognize your true Home!",
        ],
        "poetic_hi": (
            "अगम पद की डगर तो बेहद सुगम और साफ़,\n"
            "बिन लगन-भरोसे पर, पहुँचे कौन सफर नाप?\n"
            "चिंता और चाहत छोड़, सामी सुनो पुकार—\n"
            "अपने सच्चे घर की बस सुधि ले एक बार!"
        ),
        "poetic_en": (
            "Simple lies the open road leading past the known,\n"
            "Yet who arrives by racing hard without warm trust alone?\n"
            "Drop your fret and chasing wishes, listen, Saami cries—\n"
            "Know the quiet home that waits before your very eyes."
        ),
        "explanation_hi": "आध्यात्मिक पथ कठिन नहीं, बस बिना विश्वास और प्रेम के केवल भागदौड़ करने से हाथ कुछ नहीं लगता।",
        "explanation_en": "The path to the infinite is surprisingly simple—yet running hard without faith and love gets nowhere.",
    },
    {
        "uid": "saami_visasi_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Visasi (Alif)",
        "book_page": 181,
        "pdf_page": 196,
        "variants_note": "fn.1 विदिमानु = हाज़िरु (present/manifest); apparatus: 'ॾई समुझी (गया)'",
        "lines_dev": [
            "जंहिंखे दरसनु दानु, सामी ॾिनो सतिगुरूअ,",
            "सो ॾिसी ॾियो अगम खे, विसासी विदिमानु,",
            "परुची थियो परतीत सां, नाना कों निरबाणु,",
            "ॼाणे सभु जहानु, सत लहर समुंड जी।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe darasanu dānu, sāmī ɗino satigurūa,",
            "so ɗisī ɗiyo agama khe, visāsī vidimānu,",
            "parucī thiyo paratīta sāṁ, nānā koṁ nirabāṇu,",
            "j̱āṇe sabhu jahānu, sata lahara samuṁḍa jī.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सद्गुरु ने दर्शन का पावन दान दिया,",
            "वह विश्वासी उस अगम प्रभु को सदा सामने प्रत्यक्ष उपस्थित देखता है,",
            "अटल प्रतीति से संतुष्ट होकर वह अनेकता से मुक्त हो निर्वाण पा गया,",
            "अब वह पूरे संसार को एक महासागर की सत्य लहर जैसा जानता है।",
        ],
        "en": [
            "To whom the true Guru gifted the boon of direct Vision, says Saami,",
            "That trusting seeker sees the Unfathomable standing manifest right here;",
            "Settled in firm conviction, he attained Nirvana free of multiplicity—",
            "Knowing the whole cosmos simply as a true wave of the Ocean.",
        ],
        "poetic_hi": (
            "सद्गुरु ने जिसे सामी, दरसन-दान दिया,\n"
            "अगम को प्रत्यक्ष हाज़िर उसी ने देख लिया;\n"
            "नानापन मिटा, प्रतीति में निर्वाण हुआ आज—\n"
            "जग सारा मानो सिंधु की एक लहर का राज!"
        ),
        "poetic_en": (
            "One blessed by the living Guru with direct sight to see,\n"
            "Finds the Hidden standing clear right where he happens to be.\n"
            "Settled past all manyness, in nirvana calm and wide—\n"
            "Every creature glows as waves upon one ocean tide."
        ),
        "explanation_hi": "गुरु की दृष्टि मिलते ही जगत के अनेक रूप एक ही समुद्र की लहरों की तरह सरल और सत्य दिखते हैं।",
        "explanation_en": "Once the Guru opens inner sight, multiplicity softens into waves dancing across one single ocean.",
    },
    {
        "uid": "saami_visasi_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Visasi (Alif)",
        "book_page": 181,
        "pdf_page": 196,
        "variants_note": "fn.2 लख = ईश्वर जी जाण; fn.3 अरिधि उरिधि = हेठाहीं मथाहीं (low and high)",
        "lines_dev": [
            "सामी सभेई, लिखा ओरे लख कों,",
            "कंहिं वरली विसासीअ खे, गुरुगमु सुधि पई,",
            "जो अरिधि उरिधि ॿीई, मिटी वियो मन मूं।",
        ],
        "lines_roman": [
            "sāmī sabheī, likhā ore lakha koṁ,",
            "kaṁhiṁ varalī visāsīa khe, gurugamu sudhi paī,",
            "jo aridhi uridhi ḇīī, miṭī viyo mana mūṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सारे लेखे-जोखे उस परम लक्ष्य के पहले ही रह जाते हैं,",
            "किसी विरले विश्वासी को ही गुरुगम ज्ञान की सच्ची सुध मिलती है,",
            "जिससे ऊँच-नीच और दोपन का सारा भेद उसके मन से मिट जाता है!",
        ],
        "en": [
            "All reckonings stop short before that supreme Goal, says Saami,",
            "Only one rare trusting seeker receives the Guru's secret clue;",
            "So the entire duality of high and low vanishes cleanly from the mind!",
        ],
        "poetic_hi": (
            "सारे लेखे-जोखे सामी, उस लख के इस पार,\n"
            "विरले विश्वासी को मिली गुरुगम की सुधि-सार;\n"
            "ऊँच-नीच की द्वैत तब—\n"
            "मन से गई समूल ही, एक रहो निरधार!"
        ),
        "poetic_en": (
            "Every ledger falls behind before the highest Aim,\n"
            "Only one rare trusting soul wakes to the Guru's flame.\n"
            "High and low, all twoness then—\n"
            "Melts straight out of heart and mind, leaving One unbroken Name."
        ),
        "explanation_hi": "गुरुगम बोध मिलते ही ऊपर-नीचे और छोटे-बड़े के सारे हिसाब-किताब मन से पुँछ जाते हैं।",
        "explanation_en": "True Guru-given awareness dissolves mental ledgers, erasing every trace of high-versus-low duality.",
    },
    {
        "uid": "saami_visasi_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Visasi (Alif)",
        "book_page": 182,
        "pdf_page": 197,
        "variants_note": "fn.1 मुकितु = आज़ाद (free); apparatus: 'सुरत (को)', 'मुकतो (को, गया)'",
        "lines_dev": [
            "संतनि सबदु ॾिसी, सूगमु सार सरूप जी,",
            "कंहिं वरली विसासीअ जी, वञी सुरति रसी,",
            "जंहिं इंद्रियुन जी उलती करे, सामी शकति खसी,",
            "पांहिंजो पाणु पसी, मुकितु थियो मेहराण में।",
        ],
        "lines_roman": [
            "saṁtani sabadu ɗisī, sūgamu sāra sarūpa jī,",
            "kaṁhiṁ varalī visāsīa jī, vañī surati rasī,",
            "jaṁhiṁ iṁdriyuna jī ulatī kare, sāmī śakati khasī,",
            "pāṁhiṁjo pāṇu pasī, mukitu thiyo meharāṇa meṁ.",
        ],
        "hi": [
            "संतों ने सरल शब्द बताकर परम स्वरूप का सार दिखा दिया,",
            "किसी विरले विश्वासी की सुरति वहाँ तक पहुँचकर रस में डूबी,",
            "जिसने इंद्रियों को उलटा मोड़कर उनकी बाहरी शक्ति खींच ली, सामी कहते हैं,",
            "उसने अपने असली आप को पहचानकर महासागर में मुक्ति पा ली!",
        ],
        "en": [
            "Pointing out the Word, saints showed the smooth essence of Being,",
            "Yet only one rare trusting soul's awareness reached that savor;",
            "Reversing the senses to draw their stray power back, says Saami—",
            "Seeing his own true Self, he grew liberated in the vast Ocean!",
        ],
        "poetic_hi": (
            "संतों ने सहज शब्द में सार-सरूप दिखाया,\n"
            "विरले विश्वासी ने सुरति को वहाँ रमाया;\n"
            "इंद्रियों को उलटा मोड़, बाहर की दौड़ खींची—\n"
            "अपना आप देख सामी, वह मुक्त हुआ सागर-बीच!"
        ),
        "poetic_en": (
            "Saints offered the clear Word pointing straight to Being's core,\n"
            "One rare trusting heart swam home beyond the shifting shore.\n"
            "Turning straying senses back and reclaiming scattered might—\n"
            "Seeing his own Self, says Saami, he floated free in infinite light."
        ),
        "explanation_hi": "जब बाहर भागती इंद्रियों की ऊर्जा भीतर मुड़ती है, तब आत्मा स्वयं अपने ही महासागर में मुक्त हो जाती है।",
        "explanation_en": "Turning sensory energy inward reveals the Self already swimming free in an unbounded ocean.",
    },
    {
        "uid": "saami_visasi_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Visasi (Alif)",
        "book_page": 182,
        "pdf_page": 197,
        "variants_note": "gūdaṛiī = patched-robe mystic; 'चढ़ियो सैर ते' mirrors Sadh Mahima p.221 #3",
        "lines_dev": [
            "सूगमु सबदु सही, कई गुरुमुखि गूदड़ई,",
            "विई सभ विसाह में, अविद्या मैलु वही,",
            "आतमु लअलु लही, सामी चढ़ियो सैर ते।",
        ],
        "lines_roman": [
            "sūgamu sabadu sahī, kaī gurumukhi gūdaṛaī,",
            "viī sabha visāha meṁ, avidyā mailu vahī,",
            "ātamu laalu lahī, sāmī caṛhiyo saira te.",
        ],
        "hi": [
            "उस सरल शब्द को पहचानकर गूदड़ी पहने गुरुमुख साधक चल पड़े,",
            "विश्वास की धारा में उनके भीतर की अविद्या का सारा मैल बह गया,",
            "सामी कहते हैं, आत्म-रूपी लाल रत्न पाकर वे आनंद की ऊँची सैर पर चढ़ गए!",
        ],
        "en": [
            "Recognizing that smooth Word, the patched-robe Gurmukh walked straight,",
            "Inside steady trust, every speck of ignorance's grime washed away;",
            "Finding the ruby of the Self, says Saami, he rose onto the joyful journey!",
        ],
        "poetic_hi": (
            "सरल शब्द को पहचान, गुदड़ीवाला गुरुमुख चला,\n"
            "विश्वास की धार में अविद्या का मैल सब धुला;\n"
            "आतम-लाल पाकर—\n"
            "सामी! वह ऊँची मस्ती-सैर पर चढ़ा!"
        ),
        "poetic_en": (
            "Spotting that simple Word, the humble Gurmukh rose,\n"
            "Trust washed ignorance's grime clean as a river flows.\n"
            "Clutching the Self's bright ruby rare—\n"
            "He soared, says Saami, free into boundless open air."
        ),
        "explanation_hi": "सीधा शब्द और सच्चा भरोसा मिल जाए तो वेश की सादगी के भीतर ही आत्म-रत्न चमक उठता है।",
        "explanation_en": "Honest faith washes old ignorance clean away, letting a humble patched-robe seeker claim the Self's ruby.",
    },
    {
        "uid": "saami_visasi_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Visasi (Alif)",
        "book_page": 183,
        "pdf_page": 198,
        "variants_note": "fn.1 असगाहु = बेहद (boundless)",
        "lines_dev": [
            "जंहिंखे सम विसाहु, सामी ॾिनो सतिगुरूअ,",
            "सो लहज़े मंझि लंघी पियो, अतका जो दरियाहु,",
            "पाताईं परुची करे, आतम सुखु असगाहु,",
            "सदा बेपरवाह, रहे पांहिंजी हाल में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe sama visāhu, sāmī ɗino satigurūa,",
            "so lahaze maṁjhi laṁghī piyo, atakā jo dariyāhu,",
            "pātāīṁ parucī kare, ātama sukhu asagāhu,",
            "sadā beparavāha, rahe pāṁhiṁjī hāla meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सद्गुरु ने समदृष्टि वाला विश्वास दे दिया,",
            "वह एक ही पल में अटक जैसी विकट नदी को पार कर गया,",
            "संतुष्ट होकर उसने असीम आत्मिक सुख पा लिया,",
            "और अब वह सदा बेपरवाह अपनी मस्त अवस्था में रहता है!",
        ],
        "en": [
            "To whom the true Guru gave even-eyed trust, says Saami,",
            "In one single moment he crossed the fierce river Atak;",
            "Content, he won the boundless bliss of the Self—",
            "Dwelling forever carefree inside his own true state!",
        ],
        "poetic_hi": (
            "सद्गुरु ने जिसे समता-भरोसा दे दिया,\n"
            "एक पल में उसने अटक दरिया लाँघ लिया;\n"
            "पा गया असीम आतम-सुख और परम हाल—\n"
            "सामी! रहे बेपरवाह, निडर, हर हाल!"
        ),
        "poetic_en": (
            "Given even-hearted trust straight from the living guide,\n"
            "In a single heartbeat he crossed wild Atak's tide.\n"
            "Resting full in Self-bliss, fathomless and bright—\n"
            "Carefree, says Saami, he lives in his own inner light."
        ),
        "explanation_hi": "समभाव वाला भरोसा भय की नदी को एक झटके में पार कराकर साधक को स्वाभाविक बेपरवाही में स्थापित कर देता है।",
        "explanation_en": "Even-eyed trust carries you past fierce waters instantly into carefree poise within your own true state.",
    },
    {
        "uid": "saami_visasi_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Visasi (Alif)",
        "book_page": 183,
        "pdf_page": 198,
        "variants_note": "fn.2 अतूं = ख़ज़ानो (treasure); apparatus: 'धनु (को)', 'बर (गर)'",
        "lines_dev": [
            "विदिया अतूं विसाहु, जंहिंखे ॾिनो सतिगुरूअ,",
            "तंहिं परुची बरहम नगर जो, लधो अनही राह,",
            "बूंद मिली पाणीअ सां, सामी थी असगाहु,",
            "सदा बेपरवाह, रहे पांहिंजी हाल में।",
        ],
        "lines_roman": [
            "vidiyā atūṁ visāhu, jaṁhiṁkhe ɗino satigurūa,",
            "taṁhiṁ parucī barahama nagara jo, ladho anahī rāha,",
            "būṁda milī pāṇīa sāṁ, sāmī thī asagāhu,",
            "sadā beparavāha, rahe pāṁhiṁjī hāla meṁ.",
        ],
        "hi": [
            "जिसे सद्गुरु ने ज्ञान और विश्वास का अक्षय ख़ज़ाना दे दिया,",
            "उसने संतुष्ट होकर ब्रह्म-नगर की वह अनूठी राह खोज ली,",
            "सामी कहते हैं, मानो बूंद पानी में मिलकर स्वयं असीम सागर बन गई—",
            "वह सदा बेपरवाह अपनी दिव्य अवस्था में रहता है!",
        ],
        "en": [
            "To whom the true Guru gifted the boundless treasure of wisdom and trust,",
            "Content, he discovered that unique road to the City of Brahman;",
            "Like a raindrop merging into water, says Saami, he grew fathomless—",
            "Forever carefree, abiding in his own natural state!",
        ],
        "poetic_hi": (
            "ग्यान-भरोसे का ख़ज़ाना गुरु से जिसने पाया,\n"
            "ब्रह्म-नगर का अनूठा रस्ता सहज ही नज़र आया;\n"
            "बूँद मिली पानी में, हो गई अथाह—\n"
            "सामी! रहे मस्त वह, सदा बेपरवाह!"
        ),
        "poetic_en": (
            "Blessed with wisdom's treasure and trust's unshaken key,\n"
            "He found the secret road into Brahman's city free.\n"
            "One small drop meets water, turns fathomless and whole—\n"
            "Carefree, says Saami, rests that awakened soul."
        ),
        "explanation_hi": "ज्ञान और विश्वास का ख़ज़ाना मिलते ही सीमित 'मैं' की बूँद विराट चेतना के पानी में घुलकर अथाह हो जाती है।",
        "explanation_en": "Like a drop vanishing into the sea, the trusting soul widens into Brahman's boundless, carefree poise.",
    },
    {
        "uid": "saami_visasi_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Visasi (Alif)",
        "book_page": 183,
        "pdf_page": 198,
        "variants_note": "fn.3 निधि = ख़ज़ानो (treasure; printed marker 2 in line)",
        "lines_dev": [
            "विसासीअ खे विध, सुध ॾिनी सतिगुरूअ,",
            "परुची लधाईं पांहिंजी, आदि निरमलु निधि,",
            "करे कारजु सिध, सीतलु थियो सामी चए।",
        ],
        "lines_roman": [
            "visāsīa khe vidha, sudha ɗinī satigurūa,",
            "parucī ladhāīṁ pāṁhiṁjī, ādi niramalu nidhi,",
            "kare kāraju sidha, sītalu thiyo sāmī cae.",
        ],
        "hi": [
            "सद्गुरु ने विश्वासी साधक को सही विधि और स्पष्ट सुध दे दी,",
            "संतुष्ट होकर उसने अपनी ही आदि और निर्मल निधि खोज निकाली,",
            "सामी कहते हैं, जीवन का असली काम पूरा करके वह सदा के लिए शीतल हो गया!",
        ],
        "en": [
            "The true Guru handed the trusting seeker clear method and memory,",
            "Content, he uncovered his own primordial, spotless treasure;",
            "Bringing his real task to completion, says Saami, he grew deeply cool!",
        ],
        "poetic_hi": (
            "सद्गुरु ने विश्वासी को सुध और रीति बताई,\n"
            "भीतर से ही अपनी आदि निर्मल निधि पाई;\n"
            "करके जीवन-काज पूरा—\n"
            "सामी! शीतल हुआ, तृष्णा मिटी सवाई!"
        ),
        "poetic_en": (
            "The living Guru showed the way and woke clear memory bright,\n"
            "Inside himself he claimed his ancient hoard of spotless light.\n"
            "Finishing his one true task—\n"
            "Cool and quiet, says Saami, he rests past every fight."
        ),
        "explanation_hi": "गुरु कुछ नया नहीं थमाते; वे बस भीतर रखी आदि निर्मल निधि तक पहुँचने की विधि याद दिलाते हैं।",
        "explanation_en": "The Guru hands over nothing foreign—only the simple knack for noticing the spotless treasure already indoors.",
    },
    {
        "uid": "saami_visasi_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Visasi (Alif)",
        "book_page": 184,
        "pdf_page": 199,
        "variants_note": "fn.2 अवघट = ॾुखई (difficult); fn.3 बजर कपाट = तमाम सख़्त दरवाज़ा (diamond-hard doors); apparatus: 'जंहिंखे (को)'",
        "lines_dev": [
            "विसासिनि जी वात, नियारी वेद विचार कों,",
            "चेत विञाई चित जी, चढ़िया अवघट घाट,",
            "सामी वीना सम थी, लधो सां मंझि ललाट,",
            "खोली बजर कपाट, सनमुखु ॾिसनि सुपिरिनि।",
        ],
        "lines_roman": [
            "visāsini jī vāta, niyārī veda vicāra koṁ,",
            "ceta viñāī cita jī, caṛhiyā avaghaṭa ghāṭa,",
            "sāmī vīnā sama thī, ladho sāṁ maṁjhi lalāṭa,",
            "kholī bajara kapāṭa, sanamukhu ɗisani supirini.",
        ],
        "hi": [
            "विश्वासी साधकों की बात शास्त्रीय वेद-विचार से भी निराली होती है,",
            "चित्त की पुरानी सुध-बुध विसर्जित कर वे कठिन दुर्गम घाट चढ़ गए,",
            "सामी कहते हैं, विवेक से समभाव साधकर उन्होंने मस्तक-द्वार (ललाट) में सत्य पाया,",
            "वज्र जैसे कठोर कपाट खोलकर वे सामने ही प्रियतम के दर्शन करते हैं!",
        ],
        "en": [
            "The way of trusting seekers runs stranger than bookish Vedic debate,",
            "Letting go of the mind's chatter, they scaled the steep, hard pass;",
            "Turning even-eyed through inner sight, says Saami, they found it within the brow—",
            "Unlocking the diamond-hard doors, they behold the Beloved face to face!",
        ],
        "poetic_hi": (
            "विश्वासियों की डगर तो वेद-विचार से न्यारी,\n"
            "चित-चंचलता खो चढ़े वे दुर्गम घाटी भारी;\n"
            "सम हो ललाट में खोजा, खोले वज्र कपाट—\n"
            "सामी! सन्मुख देखें प्रीतम, मिट गया सब बाट!"
        ),
        "poetic_en": (
            "Trusting lovers take a trail stranger than scripture lore,\n"
            "Dropping mind's old fuss they climb the steep pass to the core.\n"
            "Calm inside the brow they swing the diamond doors apart—\n"
            "Face to face, says Saami, they meet the Beloved heart to heart."
        ),
        "explanation_hi": "शास्त्रीय बहस से आगे बढ़कर जब चित्त समभाव में ठहरता है, तब भीतर के कठोर कपाट स्वयं खुल जाते हैं।",
        "explanation_en": "Beyond scholastic argument, stillness opens the diamond-hard doors right behind the brow to direct sight.",
    },
]
