#!/usr/bin/env python3
"""Batch 5.4l: Agyani (Be) #145-158 (san_0570.pdf pp.187-191, book pp.172-176).

CLOSES Chapter 8 ('agyani', UID 'saami_ang_08_agyani') at 212 authenticated slokas!
  - Agyani (Alif): #1-55 (55 slokas, PDF pp.120-138)
  - Agyani (Be):   #1-153, #155-158 (157 slokas, PDF pp.139-191)
    Note: #154 (PDF p.190, book p.175) is explicitly deferred due to faded ink on
    the opening word of line 2 (cannot be cleanly confirmed in OCR witness either).
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "अज्ञान की नींद, बगुला-हंस विवेक, काशी-केदार के पार समता और जल में प्यासी मछली (सम्पूर्ण: 212 श्लोक; #154 स्थगित)",
    "theme_en": "Sleep of Ignorance, Crane-and-Swan Discernment and Thirsty Fish in Water (Complete: 212 Slokas; #154 Deferred)",
    "source_ref": "san_0570 Part 1, book pp. 105–176 (PDF pp. 120–191), Agyani (Alif #1–55, Be #1–153 & #155–158; Be #154 deferred)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अज्ञानी सम्पूर्ण: अलिफ़ 1–55 व बे 1–158; #154 स्थगित)\n"
        "1. **पांडित्य का अचरज और कस्तूरी-मृग (अलिफ़ 1–21)**: *san_0570* का प्रामाणिक सिंधी कस्तूरी-मृग श्लोक (#8), कुंभी नरक की चेतावनी और निष्पक्ष साक्षी ('थालिसु')।\n"
        "2. **बगुला-हंस, शीशमहल का कुत्ता और स्वप्न-राजा (अलिफ़ 22–55)**: बाह्य पूजा-अर्चना और कोरे विवाद से परे हृदय में प्रियतम को देखने का आह्वान।\n"
        "3. **घट-आकाश, तवक्कल, सूखे में बेड़ा और सर्व-दिश दर्शन (बे 1–144)**: कोल्हू का बैल, निर्वाण का नगाड़ा, सौ सुनार की एक लोहार की, और गंगा-गया-केदार-काशी से पार सम-सत्ता की अनुभूति।\n"
        "4. **जल समाया जल में और प्यासी मछली (बे 145–158)**: आदि-व्याधि-उपाधि के बीच घर के मालिक को पहचानकर अंततः जल में प्यासी मछली की कबीर-सदृश चेतावनी पर 'अज्ञानी' महाप्रकरण पूर्ण होता है। *(नोट: बे #154, PDF पृ. 190 की दूसरी पंक्ति का प्रारंभ स्याही मिटने के कारण अनुमान से न भरकर द्वितीय पांडुलिपि सत्यापन हेतु स्थगित है।)*"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_145",
        "sloka_num": 200,
        "orig_sloka_num": 145,
        "sub_section": "Agyani (Be)",
        "book_page": 172,
        "pdf_page": 187,
        "variants_note": "forgetting the undivided Self drops the diamond-birth downhill; awakened lover climbs the upper pavilion",
        "lines_dev": [
            "विसनि विसारी, ॾिनो अनीत आतमा,",
            "लुड़ही लहवारा थिया, हीरो जनमु बाजी,",
            "अलती कंहिं आशिक़ ॾिठो, सामी संवारी,",
            "चढ़ी चौबारे, सैल करे संसार जा।",
        ],
        "lines_roman": [
            "visani visārī, ɗino anīta ātamā,",
            "luṛahī lahavārā thiyā, hīro janamu bājī,",
            "alatī kaṁhiṁ āśiqa ɗiṭho, sāmī saṁvārī,",
            "caṛhī caubāre, saila kare saṁsāra jā.",
        ],
        "hi": [
            "भूल-विस्मृति में उन्होंने उस अखंड आत्मा को ही भुला दिया,",
            "बहकर नीचे गिरते हुए उन्होंने हीरा-जन्म की बाज़ी हार दी,",
            "किसी प्रेमी ने ही, सामी कहते हैं, संभलकर उसे भीतर देख लिया—",
            "और ऊँचे चौबारे पर चढ़कर वह जगत के खेल को निर्लिप्त निहारता है!",
        ],
        "en": [
            "Slipping into forgetfulness, they mislaid the undivided Self,",
            "Sliding sharply downhill, losing the wager of this diamond birth;",
            "Only some careful lover beheld Him inside, says Saami—",
            "Climbing to the upper terrace, watching the world's play free.",
        ],
        "poetic_hi": (
            "विस्मृति में भूल उन्होंने अखंड आतम गँवा दिया,\n"
            "लुढ़क नीचे गिर हीरा-जनम की बाज़ी हार दिया;\n"
            "किसी आशिक़ ने सामी सँभल भीतर देख लिया—\n"
            "चौबारे चढ़ वह सहज जगत की सैर किया!"
        ),
        "poetic_en": (
            "Forgetting all, they mislaid the Undivided standing near,\n"
            "Rolling downhill as this diamond life grew dim and sere.\n"
            "One attentive lover caught the vision right indoors—\n"
            "Stepping up the terrace high to watch the world's floors."
        ),
        "explanation_hi": "'चढ़ी चौबारे'—संसार से भागना नहीं, चेतना के ऊँचे चौबारे पर चढ़कर पूरे नाटक को हल्के मन से देख लेना ही मुक्ति है।",
        "explanation_en": "Liberation climbs to the upper balcony and watches the worldly street with light eyes.",
    },
    {
        "uid": "saami_agyani_be_146",
        "sloka_num": 201,
        "orig_sloka_num": 146,
        "sub_section": "Agyani (Be)",
        "book_page": 172,
        "pdf_page": 187,
        "variants_note": "losing the Master inside His own house; 'mine & yours' grows silent inside the Undivided",
        "lines_dev": [
            "विसनि विञायो, घर जो धणी घर में,",
            "अलती ॾिसनि कीनकी, जंहिं जॻु उपायो,",
            "सामी सुजाॻनि खे, अनीत में आयो,",
            "पुंहिंजो परायो, ख़ियालु सती ख़ामोश थिया।",
        ],
        "lines_roman": [
            "visani viñāyo, ghara jo dhaṇī ghara meṁ,",
            "alatī ɗisani kīnakī, jaṁhiṁ jaɠu upāyo,",
            "sāmī sujāɠani khe, anīta meṁ āyo,",
            "puṁhiṁjo parāyo, khiyālu satī khāmośa thiyā.",
        ],
        "hi": [
            "भूलकर उन्होंने घर के स्वामी को अपने ही घर में खो दिया,",
            "जिसने यह समूचा जगत रचा, वे उसे भीतर से बिल्कुल नहीं देखते,",
            "सामी कहते हैं, जबकि जाग्रत जनों के जीवन में वह अखंड सत्य उतर आया—",
            "और 'मेरा-तेरा' का हर विचार सदा के लिए शांत व ख़ामोश हो गया!",
        ],
        "en": [
            "Through forgetfulness, they lost the House's Owner inside the house itself,",
            "Never seeing indoors the very One who brought the cosmos forth;",
            "Yet in awakened souls, says Saami, the undivided One dawned—",
            "Hushing every thought of 'mine and theirs' into silence!",
        ],
        "poetic_hi": (
            "भूलकर उन्होंने घर का मालिक घर में ही खो दिया,\n"
            "जिसने सारा जग रचा उसे भीतर देख न लिया;\n"
            "जाग्रत जनों के जीवन में सामी अखंड आ गया—\n"
            "अपना-पराया हर ख़याल चुपचाप ख़ामोश हो गया!"
        ),
        "poetic_en": (
            "Forgetting all, they lost the House's Master in the hall,\n"
            "Missing Him who raised this cosmos standing close at call.\n"
            "Into awake hearts, says Saami, the Undivided stepped—\n"
            "Quieting each thought of 'mine and yours' till silence slept."
        ),
        "explanation_hi": "'ख़ियालु सती ख़ामोश थिया'—घर के मालिक से भेंट का सबसे मधुर चिह्न यही है कि अपने-पराये का शोर अपने आप चुप हो जाता है।",
        "explanation_en": "Meeting the Owner inside your own hall silences every argument over 'mine and theirs.'",
    },
    {
        "uid": "saami_agyani_be_147",
        "sloka_num": 202,
        "orig_sloka_num": 147,
        "sub_section": "Agyani (Be)",
        "book_page": 172,
        "pdf_page": 187,
        "variants_note": "dispelling multiplicity ('नानत निवारी') through careful inquiry to taste serene peace",
        "lines_dev": [
            "विसनि विसारी, छॾियो अनीत आतमा,",
            "पवनि भव सागर में, नाना रूप धारी,",
            "विरले कंहिं गुरमुख लधो, विध सां विचारी,",
            "नानत निवारी, सामी माणे सांति सुखु।",
        ],
        "lines_roman": [
            "visani visārī, chaɗiyo anīta ātamā,",
            "pavani bhava sāgara meṁ, nānā rūpa dhārī,",
            "virale kaṁhiṁ guramukha ladho, vidha sāṁ vicārī,",
            "nānata nivārī, sāmī māṇe sāṁti sukhu.",
        ],
        "hi": [
            "भूल-विस्मृति में उन्होंने अखंड आत्मा को ही छोड़ दिया,",
            "नाना रूप धरकर वे भवसागर में गिरते रहते हैं,",
            "किसी विरले गुरमुख ने ही पूरी विधि से विचारकर उसे पा लिया—",
            "और अनेकता को मिटाकर, सामी कहते हैं, वह शांत सुख भोगता है।",
        ],
        "en": [
            "Forgetting completely, they abandoned the undivided Self,",
            "Taking shape after shape as they drop in the world-sea;",
            "Only one rare Gurmukh found Him through honest reflection—",
            "Dispelling multiplicity, says Saami, enjoying quiet peace.",
        ],
        "poetic_hi": (
            "विस्मृति में भूल उन्होंने अखंड आतम छोड़ दिया,\n"
            "नाना रूप धर भवसागर में गिरते रह गया;\n"
            "किसी विरले गुरमुख ने विधि से विचार पा लिया—\n"
            "अनेकता मिटा सामी शांत सुख में बस गया!"
        ),
        "poetic_en": (
            "Careless forgetfulness left the Undivided behind,\n"
            "Masking in form after form down oceans wild and blind.\n"
            "One rare Gurmukh pondered deeply till the core shone plain—\n"
            "Clearing twoness out to live in peaceful ease again."
        ),
        "explanation_hi": "'विध सां विचारी'—विवेकपूर्वक एक ही बार ठीक विचार हो जाए तो अनेकता का कोहरा छँट जाता है।",
        "explanation_en": "Clear, steady reflection lifts the mist of multiplicity right into calm joy.",
    },
    {
        "uid": "saami_agyani_be_148",
        "sloka_num": 203,
        "orig_sloka_num": 148,
        "sub_section": "Agyani (Be)",
        "book_page": 173,
        "pdf_page": 188,
        "variants_note": "calling door-to-door like madmen while missing the manifest Self right at hand",
        "lines_dev": [
            "विसनि विसारी, ॾिनो अनीत आतमा,",
            "दरि दरि दीवाननि जान, पुछनि पुकारी,",
            "परतख ॾिसनि न पाण खे, सामी संवारी,",
            "दुलो ॾेखारी, त इसथित थिनि राम में।",
        ],
        "lines_roman": [
            "visani visārī, ɗino anīta ātamā,",
            "dari dari dīvānani jāna, puchani pukārī,",
            "paratakha ɗisani na pāṇa khe, sāmī saṁvārī,",
            "dulo ɗekhārī, ta isathita thini rāma meṁ.",
        ],
        "hi": [
            "भूलकर उन्होंने अखंड आत्मा को दूर कर दिया,",
            "दीवानों की भाँति दर-दर पुकारते और पूछते फिरते हैं,",
            "सामी कहते हैं, पर संभलकर अपने भीतर प्रत्यक्ष स्वयं को नहीं देखते—",
            "यदि एक बार अंदर झलक दिखा दी जाए तो वे तुरंत राम में अचल टिक जाएं!",
        ],
        "en": [
            "Forgetting all, they set aside the undivided Self,",
            "Calling out and asking door to door like frantic madmen;",
            "Never looking cleanly right at themselves, says Saami—",
            "Once shown the open heart within, they settle steady in Ram!",
        ],
        "poetic_hi": (
            "विस्मृति में अखंड आतम इन्होंने भुला दिया,\n"
            "दीवानों सा दर-दर पुकार पूछते रह गया;\n"
            "सामी! खुद को भीतर प्रत्यक्ष कभी न देखा—\n"
            "एक बार हृदय खुल जाए तो राम में टिक गया!"
        ),
        "poetic_en": (
            "Careless forgetfulness misplaced the Unsplit Soul,\n"
            "Crying at every door like madmen asking for the goal.\n"
            "Never once glancing plainly right inside themselves—\n"
            "Show one glimpse of the open heart, and Ram becomes their home."
        ),
        "explanation_hi": "'दरि दरि दीवाननि जान'—दर-दर चिल्लाने वाले को कहीं दूर नहीं, बस भीतर के खुले द्वार पर टिकना सीखना है।",
        "explanation_en": "Shouting down the street stops the moment one glimpse settles the heart in Ram.",
    },
    {
        "uid": "saami_agyani_be_149",
        "sloka_num": 204,
        "orig_sloka_num": 149,
        "sub_section": "Agyani (Be)",
        "book_page": 173,
        "pdf_page": 188,
        "variants_note": "shedding 'mine & yours' and doubt as the Undivided enters the Gurmukh",
        "lines_dev": [
            "विसनि विञायो, परतख पूरनु आतमा,",
            "जंहिंसां सीखी सिधु थए, पुंहिंजो परायो,",
            "विरले कंहिं गुरमुख खे, अनीत में आयो,",
            "रमी रंगु लायो, सामी संसे भरम री।",
        ],
        "lines_roman": [
            "visani viñāyo, paratakha pūranu ātamā,",
            "jaṁhiṁsāṁ sīkhī sidhu thae, puṁhiṁjo parāyo,",
            "virale kaṁhiṁ guramukha khe, anīta meṁ āyo,",
            "ramī raṁgu lāyo, sāmī saṁse bharama rī.",
        ],
        "hi": [
            "भूलकर उन्होंने प्रत्यक्ष पूर्ण आत्मा को गँवा दिया,",
            "जिससे सीखकर 'अपने-पराये' का भेद सिद्ध-समाप्त हो सकता था,",
            "किसी विरले गुरमुख के जीवन में ही वह अखंड सत्य उदित हुआ—",
            "सामी कहते हैं, जिसने संदेह-भ्रम से मुक्त होकर भीतर प्रेम-रंग जमा लिया।",
        ],
        "en": [
            "Through forgetfulness, they lost the manifest Complete Self—",
            "The very wisdom that resolves 'mine and theirs' completely;",
            "Only inside some rare Gurmukh did the Undivided dawn—",
            "Steeping him in radiant hue, says Saami, clear of doubt and error.",
        ],
        "poetic_hi": (
            "विस्मृति में प्रत्यक्ष पूर्ण आतम गँवा दिया,\n"
            "जिससे सीख अपना-पराया सारा मिट गया;\n"
            "किसी विरले गुरमुख में सामी अखंड उग गया—\n"
            "संदेह-भरम छोड़ भीतर रंग जमा गया!"
        ),
        "poetic_en": (
            "Forgetting lost the manifest whole Self right overhead,\n"
            "Whose teaching heals all 'mine and thine' until division's dead.\n"
            "Inside one rare Gurmukh, the Undivided shone—\n"
            "Saturating the heart with joy past every doubt alone."
        ),
        "explanation_hi": "'रमी रंगु लायो संसे भरम री'—सच्चा रंग संदेह मिटने के बाद चढ़ता है और फिर उतरता नहीं।",
        "explanation_en": "True spiritual dye takes hold deepest once doubt and illusion step out of the way.",
    },
    {
        "uid": "saami_agyani_be_150",
        "sloka_num": 205,
        "orig_sloka_num": 150,
        "sub_section": "Agyani (Be)",
        "book_page": 173,
        "pdf_page": 188,
        "variants_note": "ICONIC Advaita merger simile: 'जलु भोंनो जल में' (water melted back into water!)",
        "lines_dev": [
            "विसनि विञायो, परतख पूरनु आतमा,",
            "देही जाणी पाण खे, फाहीअ फासायो,",
            "विरले कंहिं गुरमुख खे, अनीत में आयो,",
            "सामी समायो, जलु भोंनो जल में।",
        ],
        "lines_roman": [
            "visani viñāyo, paratakha pūranu ātamā,",
            "dehī jāṇī pāṇa khe, phāhīa phāsāyo,",
            "virale kaṁhiṁ guramukha khe, anīta meṁ āyo,",
            "sāmī samāyo, jalu bhoṁno jala meṁ.",
        ],
        "hi": [
            "भूलकर उन्होंने प्रत्यक्ष पूर्ण आत्मा को खो दिया,",
            "स्वयं को केवल देह मानकर अपने ही फंदे में फँस गए,",
            "किसी विरले गुरमुख के भीतर ही वह अखंड सत्य प्रकट हुआ—",
            "और, सामी कहते हैं, वह ऐसे समा गया जैसे पानी पुनः पानी में मिल जाए!",
        ],
        "en": [
            "Forgetting all, they lost sight of the manifest Complete Self,",
            "Mistaking flesh for home, they snared themselves in the noose;",
            "Yet in one rare Gurmukh, the Undivided dawned—",
            "Merging cleanly, says Saami, like water poured back into water!",
        ],
        "poetic_hi": (
            "विस्मृति में प्रत्यक्ष पूर्ण आतम खो गया,\n"
            "तन को खुद मान फंदे में खुद फँस गया;\n"
            "किसी विरले गुरमुख में अखंड सत्य आ गया—\n"
            "सामी! ऐसे समाया जैसे जल जल में मिल गया!"
        ),
        "poetic_en": (
            "Forgetting misplaced the Complete Self plain before the face,\n"
            "Mistaking clay for self to tighten bondage's embrace.\n"
            "Into one rare Gurmukh, the Undivided broke—\n"
            "Merging smooth as water poured back in water's cloak."
        ),
        "explanation_hi": "'जलु भोंनो जल में'—इस अद्वैत पंक्ति में कोई दरार नहीं बचती; मुक्त हुआ साधक जल में पानी की तरह बिना चिह्न छोड़े समा जाता है।",
        "explanation_en": "Water returning to water leaves zero seam—Advaita's cleanest image of final merger.",
    },
    {
        "uid": "saami_agyani_be_151",
        "sloka_num": 206,
        "orig_sloka_num": 151,
        "sub_section": "Agyani (Be)",
        "book_page": 174,
        "pdf_page": 189,
        "variants_note": "unbroken single-wire poise ('सदा रहनि हिक तार') for supportless lovers",
        "lines_dev": [
            "विसा बिना विचार, पवनि भव सागर में,",
            "गोता खाअनि ग़ैब जा, रुअनि ज़ारों ज़ार,",
            "माणिनि सुख सरूप जा, के नीही निराधार,",
            "सदा रहनि हिक तार, सामी सम सिया में।",
        ],
        "lines_roman": [
            "visā binā vicāra, pavani bhava sāgara meṁ,",
            "gotā khāani ġaiba jā, ruani zāroṁ zāra,",
            "māṇini sukha sarūpa jā, ke nīhī nirādhāra,",
            "sadā rahani hika tāra, sāmī sama siyā meṁ.",
        ],
        "hi": [
            "भरोसे और विचार के बिना वे भवसागर में गिर पड़ते हैं,",
            "अनदेखे गर्त में गोते खाते हुए ज़ार-ज़ार रोते रहते हैं,",
            "जबकि कुछ निरालंब प्रेमी निज स्वरूप के सुख भोगते हैं—",
            "और, सामी कहते हैं, सदा एक-तार होकर समता-शांति में रहते हैं।",
        ],
        "en": [
            "Devoid of trust and reflection, they fall straight in the world-sea,",
            "Gulping waves in the dark and sobbing bitter tears;",
            "Meanwhile supportless lovers enjoy the bliss of true Being—",
            "Held forever on one unbroken wire, says Saami, in cool poise.",
        ],
        "poetic_hi": (
            "बिन भरोसे-विचार भवसागर में गिर गए,\n"
            "गहरे गोते खाते ज़ार-ज़ार रोते रह गए;\n"
            "निरालंब प्रेमी निज रूप का सुख पाते—\n"
            "सदा एक-तार सामी समता में जी गए!"
        ),
        "poetic_en": (
            "Lacking trust and inquiry, crowds sink beneath the waves,\n"
            "Sobbing loudly while dark currents carve their watery graves.\n"
            "Supportless lovers taste true Being bright and whole—\n"
            "Tuned forever to one steady wire inside a peaceful soul."
        ),
        "explanation_hi": "'सदा रहनि हिक तार'—न ऊपर-नीचे डोलना, न रोना-धोना; बस एक शांत तार में समता के साथ टिके रहना।",
        "explanation_en": "Tuned to one calm string, life drops all wild highs and bitter plunges.",
    },
    {
        "uid": "saami_agyani_be_152",
        "sloka_num": 207,
        "orig_sloka_num": 152,
        "sub_section": "Agyani (Be)",
        "book_page": 174,
        "pdf_page": 189,
        "variants_note": "chasing worldly relish vs wise saint abiding forever in Nirvana",
        "lines_dev": [
            "विसा विसारी पाणु, पवनि भव सागर में,",
            "सति जाणी संसार खे, चाटिनि चाटियो चाणु,",
            "माणे सुख सरूप जो, को साधूजनु सुजाणु,",
            "सदाईं निरबाणु, सामी रहे सिया में।",
        ],
        "lines_roman": [
            "visā visārī pāṇu, pavani bhava sāgara meṁ,",
            "sati jāṇī saṁsāra khe, cāṭini cāṭiyo cāṇu,",
            "māṇe sukha sarūpa jo, ko sādhūjanu sujāṇu,",
            "sadāīṁ nirabāṇu, sāmī rahe siyā meṁ.",
        ],
        "hi": [
            "विश्वास और स्वयं को भुलाकर वे भवसागर में गिर पड़ते हैं,",
            "संसार को सत्य मानकर वे तृष्णा के स्वाद को ही चाटते रहते हैं,",
            "कोई समझदार साधुजन ही निज स्वरूप का सच्चा सुख भोगता है—",
            "और, सामी कहते हैं, सदा निर्वाणमय शांत समता में टिकता है।",
        ],
        "en": [
            "Forgetting trust and themselves, they drop straight in the sea,",
            "Calling the world real, lapping greedily at passing flavors;",
            "Only some knowing saint savors the joy of true Being—",
            "Forever in Nirvana, says Saami, resting in serene calm.",
        ],
        "poetic_hi": (
            "भरोसा और आपा भूल भवसागर में गिरे,\n"
            "जग को सच मान लालसा का स्वाद चाटते फिरे;\n"
            "कोई सुजान साधु ही निज रूप का सुख पाए—\n"
            "सदा निर्वाणमय सामी शांति में रह जाए!"
        ),
        "poetic_en": (
            "Forgetting faith and Self, they drop down in the sea,\n"
            "Lapping passing tastes as though they last eternally.\n"
            "One wise saint drinks calmly from true Being's gentle stream—\n"
            "Ever in Nirvana past the shifting dream."
        ),
        "explanation_hi": "क्षणिक स्वाद के पीछे भागने से अधिक स्थिर और मीठा वह शांत निर्वाण है जो स्वयं के भीतर ही बहता है।",
        "explanation_en": "Chasing tastes drains energy; Nirvana flows steadily indoors with no aftertaste.",
    },
    {
        "uid": "saami_agyani_be_153",
        "sloka_num": 208,
        "orig_sloka_num": 153,
        "sub_section": "Agyani (Be)",
        "book_page": 174,
        "pdf_page": 189,
        "variants_note": "weeping blood in regret vs turning indoors inside the clay-hut to drop clinging",
        "lines_dev": [
            "विसा विञाई, विधा अनीत आतमा,",
            "रुअनि रतु अखिनि मों, पुछनि पछताई,",
            "सामी सुजाॻनि ॾिनो, मुंहं मड़हीअ पाई,",
            "ममता मिटाई, सदा माणिनि सहजु सुखु।",
        ],
        "lines_roman": [
            "visā viñāī, vidhā anīta ātamā,",
            "ruani ratu akhini moṁ, puchani pachataī,",
            "sāmī sujāɠani ɗino, muṁhaṁ maṛahīa pāī,",
            "mamatā miṭāī, sadā māṇini sahaju sukhu.",
        ],
        "hi": [
            "भरोसा खोकर उन्होंने उस अखंड आत्मा को ही दूर फेंक दिया,",
            "बाद में पछता-पछताकर वे आँखों से खून के आँसू रोते और पूछते फिरते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों ने अपनी देह-कुटिया के भीतर मुँह मोड़ लिया—",
            "और ममता मिटाकर वे सदा सहज सुख का आनंद भोगते हैं।",
        ],
        "en": [
            "Losing trust, they pushed the undivided Self far out of reach,",
            "Weeping tears of blood afterward, asking in bitter regret;",
            "Yet awakened ones turned their gaze inward inside this clay-hut, says Saami—",
            "Erasing clinging to enjoy effortless joy forever.",
        ],
        "poetic_hi": (
            "भरोसा खो अखंड आतम दूर कर दिया,\n"
            "खून के आँसू रो-रो पछता पूछते रहा;\n"
            "जाग्रत जनों ने सामी कुटी भीतर मुँह मोड़ा—\n"
            "ममता मिटा सदा सहज सुख लूट लिया!"
        ),
        "poetic_en": (
            "Squandering trust, they shoved the Undivided far away,\n"
            "Weeping tears of blood too late in sorrow and dismay.\n"
            "Awake ones simply turned indoors inside their hut of clay—\n"
            "Erasing clinging out to savor peace each day."
        ),
        "explanation_hi": "'पुछनि पछताई'—खोने के बाद पूछना और खून के आँसू रोना केवल थकान है; समय रहते कुटिया में भीतर मुड़ना ही सच्चा सुख है।",
        "explanation_en": "Regret asks too late; turning inside the clay-hut now wins effortless calm.",
    },
    {
        "uid": "saami_agyani_be_155",
        "sloka_num": 209,
        "orig_sloka_num": 155,
        "sub_section": "Agyani (Be)",
        "book_page": 175,
        "pdf_page": 190,
        "variants_note": "follows deferred faded #154; fn.1 आदि = मन जा दुख; fn.2 वियादि = सरीर जा दुख; fn.3 अपादि = बाहरी दुख; fn.4 ताप = दुख",
        "lines_dev": [
            "आदि वियादि अपादि, तिई ताप लॻा हिन जीअ खे,",
            "वही तिंहिंजी वह में, सो जनमु विञाई बादि,",
            "जाॻी करे न याद, सामी सुपिरिनि खे।",
        ],
        "lines_roman": [
            "ādi viyādi apādi, tiī tāpa laɠā hina jīa khe,",
            "vahī tiṁhiṁjī vaha meṁ, so janamu viñāī bādi,",
            "jāɠī kare na yāda, sāmī supirini khe.",
        ],
        "hi": [
            "आधि (मन का दुख), व्याधि (तन का दुख) और उपाधि (बाहरी दुख)—ये तीनों ताप इस जीव को आ लगे हैं,",
            "इन्हीं की धारा में बहकर वह अपना पूरा जन्म व्यर्थ गँवा देता है—",
            "और, सामी कहते हैं, जागकर अपने प्रियतम को ज़रा भी याद नहीं करता!",
        ],
        "en": [
            "Mental ache, bodily pain, and outer blows—all three fevers struck this soul;",
            "Swept along inside their rush, he wastes his whole birth for nothing—",
            "Never waking, says Saami, to remember his Beloved even once!",
        ],
        "poetic_hi": (
            "आधि, व्याधि, उपाधि—तीनों ताप जीव को लगे,\n"
            "इनकी धार में बह व्यर्थ ही जनम खो गए;\n"
            "सामी! जागकर एक बार भी—\n"
            "अपने प्रियतम को याद नहीं किए!"
        ),
        "poetic_en": (
            "Three fevers strike each life: mind's ache, body's hurt, and world's blow,\n"
            "Sweeping precious years away inside their noisy flow.\n"
            "Yet never waking once to pause and call the Beloved dear—\n"
            "What a waste of breathing while He stands right here!"
        ),
        "explanation_hi": "भारतीय दर्शन के प्रसिद्ध 'तापत्रय' (आध्यात्मिक, आधिदैविक, आधिभौतिक) की सरल सिंधी अभिव्यक्ति! तीनों दुखों के बीच भी एक ही याद उबार लेती है।",
        "explanation_en": "Saami names the classic threefold suffering (mind, body, world)—all eased by one waking remembrance.",
    },
    {
        "uid": "saami_agyani_be_156",
        "sloka_num": 210,
        "orig_sloka_num": 156,
        "sub_section": "Agyani (Be)",
        "book_page": 175,
        "pdf_page": 190,
        "variants_note": "sannyasis, gurus & naked ascetics alike find peace only by pulling themselves out of themselves",
        "lines_dev": [
            "सहसीं संन्यासी, गुरु गुसाईं ॻियानवान,",
            "कोड़िनि घुमिनि कीतरा, नानगा निहकामी,",
            "सुखी से सामी, पाणु कढियो जिनि पाण मों।",
        ],
        "lines_roman": [
            "sahasīṁ sanyāsī, guru gusāīṁ ɠiyānavāna,",
            "koṛini ghumini kītarā, nānagā nihakāmī,",
            "sukhī se sāmī, pāṇu kaḍhiyo jini pāṇa moṁ.",
        ],
        "hi": [
            "हज़ारों संन्यासी, गुरु, गोसाईं और बड़े ज्ञानी घूमते हैं,",
            "करोड़ों नागा साधु और निष्काम वेशधारी विचरते हैं,",
            "पर, सामी कहते हैं, सच्चे सुखी केवल वही हैं जिन्होंने अपने आप को अपने ही भीतर के अहं से बाहर निकाल लिया!",
        ],
        "en": [
            "Thousands of renunciants, gurus, masters, and learned sages roam,",
            "Crores of naked ascetics claiming to be desireless;",
            "Yet only those are happy, says Saami, who pulled themselves out of their own ego!",
        ],
        "poetic_hi": (
            "हज़ारों संन्यासी, गुरु-गोसाईं और ज्ञानी घूमते,\n"
            "करोड़ों नागा-निष्काम भी जग में फिरते;\n"
            "सच्चे सुखी वही सामी जानो—\n"
            "जिन्होंने खुद को अपने ही अहं से बाहर निकाले!"
        ),
        "poetic_en": (
            "Thousands of monks, gurus, and learned heads pass by,\n"
            "Millions of bare ascetics vowed beneath the open sky.\n"
            "Yet only they know real peace, says Saami, calm and free—\n"
            "Who pulled their truest Self right out of ego's custody."
        ),
        "explanation_hi": "'पाणु कढियो जिनि पाण मों'—गजब की सूत्र-पंक्ति! संन्यास की असली परिभाषा वस्त्र त्याग नहीं, अपने ही अहं से स्वयं को निकाल लेना है।",
        "explanation_en": "Not robes or titles, but pulling yourself clean out of your own ego earns lasting peace.",
    },
    {
        "uid": "saami_agyani_be_157",
        "sloka_num": 211,
        "orig_sloka_num": 157,
        "sub_section": "Agyani (Be)",
        "book_page": 176,
        "pdf_page": 191,
        "variants_note": "boasting pandits miss the Lord living inside their own house ('ठाकुरु वसे घर में')",
        "lines_dev": [
            "लाफ़ां लख हणिनि, पंडित चाई पाण खे,",
            "ॻालिहियूं वेदन जूं ॿुधी, मरमु न रखनि मनि,",
            "ठाकुरु वसे घर में, सो अंधा कीन ॾिसनि,",
            "लखाया लहनि, सामी सुपिरिनि खे।",
        ],
        "lines_roman": [
            "lāphāṁ lakha haṇini, paṁḍita cāī pāṇa khe,",
            "ɠālihiyūṁ vedana jūṁ ɓudhī, maramu na rakhani mani,",
            "ṭhākuru vase ghara meṁ, so aṁdhā kīna ɗisani,",
            "lakhāyā lahani, sāmī supirini khe.",
        ],
        "hi": [
            "पंडित लोग अपने आप को बड़ा बताकर लाखों डींगें मारते हैं,",
            "वेदों की बातें सुनकर भी मन में उसका मर्म नहीं धारते,",
            "ठाकुर तो अपने ही घर के भीतर बसते हैं, पर वे अंधे उन्हें बिल्कुल नहीं देखते—",
            "सामी कहते हैं, जिन्हें दर्शन करा दिया जाए, वही अपने प्रियतम को पा लेते हैं!",
        ],
        "en": [
            "Pandits fire off a lakh of boasts calling themselves great,",
            "Hearing Vedic talks while holding zero essence indoors;",
            "The Lord dwells right inside the house, yet those blind eyes miss Him—",
            "Only those shown clearly, says Saami, find the Beloved.",
        ],
        "poetic_hi": (
            "पंडित अपने को बड़ा कह लाखों डींग मारते,\n"
            "वेद-बातें सुनकर भी मर्म मन में न धरते;\n"
            "ठाकुर घर भीतर बसें पर अंधे न देख पाते—\n"
            "सामी! जिन पर नज़र खुले वही पिया पाते!"
        ),
        "poetic_en": (
            "Scholars boast a hundred thousand times of what they know,\n"
            "Quoting Vedic sentences without the marrow's glow.\n"
            "The Lord lives right indoors—still blind eyes miss the door;\n"
            "Only awakened vision meets the Beloved evermore."
        ),
        "explanation_hi": "'ठाकुरु वसे घर में'—जो लाखों डींग मारते हैं उनके घर में भी ठाकुर चुपचाप बैठा है; बस देखने की आँख चाहिए।",
        "explanation_en": "Boasting fills the hall with noise while the Lord quietly keeps house right inside.",
    },
    {
        "uid": "saami_agyani_be_158",
        "sloka_num": 212,
        "orig_sloka_num": 158,
        "sub_section": "Agyani (Be)",
        "book_page": 176,
        "pdf_page": 191,
        "variants_note": "CLOSES Agyani chapter (212 verified slokas; #154 deferred)! Iconic thirsty-fish-in-water finale (cf. Kabir); fn.1 मीना = मच्छी; fn.2 गोन = चक्कर",
        "lines_dev": [
            "पाणी मंझि मरी, मीना पियासी पाणहीं,",
            "भरम मंझि भुली करी, दह दिस गोन करे,",
            "बिना प्रेम परी, सामी जाणी सीर खे।",
        ],
        "lines_roman": [
            "pāṇī maṁjhi marī, mīnā piyāsī pāṇahīṁ,",
            "bharama maṁjhi bhulī karī, daha disa gona kare,",
            "binā prema parī, sāmī jāṇī sīra khe.",
        ],
        "hi": [
            "मछली पानी के भीतर रहकर भी प्यासी ही तड़पकर मर जाती है,",
            "भ्रम में भटककर वह दसों दिशाओं में व्यर्थ चक्कर लगाती फिरती है,",
            "सामी कहते हैं, सच्चे प्रेम के बिना जीवन-धारा की सच्ची थाह कोई नहीं जान पाता!",
        ],
        "en": [
            "Right inside the water, the fish dies gasping of thirst,",
            "Bewildered in error, spinning futile circles all ten ways;",
            "Without love, says Saami, no one ever knows the living current!",
        ],
        "poetic_hi": (
            "पानी भीतर रहकर भी मछली प्यासी मर गई,\n"
            "भरम में भटक दसों दिशा चक्कर लगाती रही;\n"
            "सामी! सच्चे प्रेम बिना—\n"
            "जीवन की इस धारा की थाह न मिल सकी!"
        ),
        "poetic_en": (
            "Swimming deep in water, the fish still dies of thirst,\n"
            "Circling all ten compass points where doubt holds out its curse.\n"
            "Without living love, says Saami, clear as morning light—\n"
            "No soul ever grasps the living stream in sight."
        ),
        "explanation_hi": "'अज्ञानी' महाप्रकरण (212 श्लोक) का अमर समापन! कबीर की 'पानी बिच मीन पियासी' की तरह सामी अंतिम श्लोक में सब कुछ कह देते हैं—ज्ञान बिना प्रेम के अधूरा है; मछली को पानी में रहकर भी प्रेम के बिना प्यास ही मार देती है।",
        "explanation_en": "An unforgettable finale to all 212 verified Agyani slokas, resonating with Kabir's thirsty fish: even immersed in the ocean, love alone quenches the thirst.",
    },
]
