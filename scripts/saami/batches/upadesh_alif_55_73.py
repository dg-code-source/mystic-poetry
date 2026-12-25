#!/usr/bin/env python3
"""Batch 5.7s: Upadesh (Alif) #55-73 (san_0570.pdf pp.461-466, book pp.241-246).

18 crystal-clear slokas visually proofed at high resolution (#70 absent in
print between #69 and #71!). Highlights: angels of death approaching (#55),
boatman of love (#57-58), beyond 52 letters (#59), reading Vedas only to win
applause (#61), Sage Agastya drinking ignorance's sea (#65), heroes slaying
five foes (#67), and four life stages (#69).
"""
from __future__ import annotations

CHAPTER_ID = "upadesh"
CHAPTER_UID = "saami_ang_14_upadesh"

SLOKAS: list[dict] = [
    {
        "uid": "saami_upadesh_alif_055",
        "sloka_num": 55,
        "orig_sloka_num": 55,
        "sub_section": "Upadesh (Alif)",
        "book_page": 241,
        "pdf_page": 461,
        "variants_note": "clean scan on san_0570.pdf p.461; footnotes 1-3 gloss Death's officers & grief",
        "lines_dev": [
            "तॾी पोंदअ कल, जॾीं ज़ाबित ईंदअ औड़ जा,",
            "सुखाईंदअ साह खे, सामी साणु हकल,",
            "जे हूंदा साणु अमल, त तोखे रंदु न पोंदो राहु रो।",
        ],
        "lines_roman": [
            "taɗī poṁdaa kala, jaɗīṁ zābita īṁdaa auṛa jā,",
            "sukhāīṁdaa sāha khe, sāmī sāṇu hakala,",
            "je hūṁdā sāṇu amala, ta tokhe raṁdu n poṁdo rāhu ro.",
        ],
        "hi": [
            "तुझे असली समझ तब पड़ेगी जब यम के कठोर दूत अचानक आ धमकेंगे,",
            "सामी कहते हैं, उनकी गरजती पुकार सुनते ही तेरी साँसें सूख जाएँगी;",
            "परंतु यदि तेरे साथ सच्ची करनी और अमल होंगे तो तुझे मार्ग में कोई कष्ट या अवरोध नहीं मिलेगा!",
        ],
        "en": [
            "You will wake up once Death's stern officers step through your door,",
            "Their loud summons drying the breath right inside your chest, says Saami;",
            "Yet if honest practice rides beside you, the road will carry zero snag!",
        ],
        "poetic_hi": (
            "कल तब तेरे खुलेंगे, जब आएँ दूत कराल,\n"
            "साँस सुखाएँ सामी कहे, कर भारी हकाल;\n"
            "सच्चे अमल हों संग तो, राह न होवे शोक!"
        ),
        "poetic_en": (
            "You'll catch the point once Death's stern bailiffs thunder at your gate,\n"
            "Drying breath inside the ribs with summons sharp and late.\n"
            "Pack truthful practice by your side and no roadblock remains."
        ),
        "explanation_hi": "यम-दूतों के आने पर केवल सच्ची करनी और आध्यात्मिक अमल ही राह को निष्कंटक बनाते हैं।",
        "explanation_en": "Only lived integrity keeps the road clear when Death's stern summons arrives.",
    },
    {
        "uid": "saami_upadesh_alif_056",
        "sloka_num": 56,
        "orig_sloka_num": 56,
        "sub_section": "Upadesh (Alif)",
        "book_page": 241,
        "pdf_page": 461,
        "variants_note": "clean scan on san_0570.pdf p.461; footnotes note variants",
        "lines_dev": [
            "मूरख कोह खणी, तूं सतें कूड़ा जीअ में,",
            "इहा पंड ख़लल जी, सामी कीन खटी,",
            "जुड़इ रे जगदीस खे, बी ॻाल्ह कान वठी,",
            "कटी पोंअ हठी, मिटी मेल ममता जी।",
        ],
        "lines_roman": [
            "mūrakha koha khaṇī, tūṁ sateṁ kūṛā jīa meṁ,",
            "ihā paṁḍa ḵẖalala jī, sāmī kīna khaṭī,",
            "juṛai re jagadīsa khe, bī ɠālha kāna vaṭhī,",
            "kaṭī poṁa haṭhī, miṭī mela mamatā jī.",
        ],
        "hi": [
            "अरे मूर्ख! तू व्यर्थ की झूठी बातों का बोझ अपने मन में क्यों लादे बैठा है?",
            "सामी कहते हैं, यह उलझन की गठरी उठाकर तुझे कुछ भी लाभ नहीं मिला;",
            "सारी दूसरी बातों पर कान देना छोड़ दे और एक जगदीश से जुड़ जा—",
            "ज़िद और हठ काटकर अलग कर दे, ताकि मन से ममता की मैल धुल जाए!",
        ],
        "en": [
            "Fool, why haul a bundle of lies stacked inside your mind?",
            "That sack of trouble never earned you a penny, says Saami;",
            "Shut your ears to gossip and tie straight to the World-Lord—",
            "Chop stubbornness off and wash clinging's dirt clean away!",
        ],
        "poetic_hi": (
            "मूरख क्यों लादे फिरे, झूठा बोझ मन माहिं,\n"
            "ख़लल-पंड सामी कहे, लाभ न कुछु पाहिं;\n"
            "दूजी बात न कान धर, जुड़ जगदीश के संग—\n"
            "हठ काट मिटा दे आज, ममता मैल-कुरंग!"
        ),
        "poetic_en": (
            "Why haul a bundle stuffed with lies inside a tired chest?\n"
            "That load of static never bought a single hour's rest.\n"
            "Close ears to every second tale and join the World-Lord whole—\n"
            "Slice stubborn pride and rinse away the clinging from your soul."
        ),
        "explanation_hi": "व्यर्थ विचारों की गठरी उतार, एक ईश्वर में जुड़ने पर ही ममता का मैल धुलता है।",
        "explanation_en": "Drop the useless bundle of noise; devotion to the One scrubs clinging cleanly out.",
    },
    {
        "uid": "saami_upadesh_alif_057",
        "sloka_num": 57,
        "orig_sloka_num": 57,
        "sub_section": "Upadesh (Alif)",
        "book_page": 241,
        "pdf_page": 461,
        "variants_note": "clean scan on san_0570.pdf p.461; footnotes 2-5 gloss laziness/crossing",
        "lines_dev": [
            "महा तीखणु नाउ, अथे अविद्या सिंधु जो,",
            "छॾी आलसु उलघ खे, अथे करि उपाउ,",
            "लोड़ी लहु हिमथ सां, सामी मरदु मलाहु,",
            "अहड़ो दिलबर दाउ, मोटी ईंदअ कीनकी।",
        ],
        "lines_roman": [
            "mahā tīkhaṇu nāu, athe avidiyā siṁdhu jo,",
            "chaɗī ālasu ulagha khe, athe kari upāu,",
            "loṛī lahu himatha sāṁ, sāmī maradu malāhu,",
            "ahaṛo dilabaru dāu, moṭī īṁdaa kīnakī.",
        ],
        "hi": [
            "अविद्या के इस सागर की धार बड़ी तेज़ और भयावह है,",
            "इसलिए आलस और भारी नींद छोड़कर अब कोई सच्चा उपाय कर;",
            "सामी कहते हैं, हिम्मत के साथ उस निडर मल्लाह (सद्गुरु) को खोज निकाल—",
            "क्योंकि प्रियतम से मिलने का ऐसा सुंदर दाँव बार-बार लौटकर नहीं आता!",
        ],
        "en": [
            "Ignorance's sea runs sharp and furious past the bank;",
            "Shake off drowsiness and sluggishness—act right now!",
            "Search boldly for the fearless Guru-boatman, says Saami—",
            "A golden turn like this to reach the Beloved never circles back!",
        ],
        "poetic_hi": (
            "तीखी धार अविद्या-सिंधु, कठिन पार यह नाउ,\n"
            "आलस तंद्रा छोड़कर, तुरंत करौ उपाउ;\n"
            "हिम्मत से खोज ले सामी, मरद मल्लाह सुजान—\n"
            "ऐसा दाँव दिलबर का, लौट न आवे आन!"
        ),
        "poetic_en": (
            "Razor-sharp runs ignorance's deep and roaring sea;\n"
            "Kick sluggish sleep aside and seize the chance while eyes can see.\n"
            "Hunt bravely for the fearless captain who commands the oar—\n"
            "A turn like this to meet the Friend won't knock a second door."
        ),
        "explanation_hi": "आलस त्यागकर हिम्मत से सद्गुरु-नाविक खोजना ही मानव-अवसर का सर्वोत्तम उपयोग है।",
        "explanation_en": "Shake off drowsiness and find the brave pilot now; golden chances never repeat.",
    },
    {
        "uid": "saami_upadesh_alif_058",
        "sloka_num": 58,
        "orig_sloka_num": 58,
        "sub_section": "Upadesh (Alif)",
        "book_page": 242,
        "pdf_page": 462,
        "variants_note": "clean scan on san_0570.pdf p.462; pair with #57",
        "lines_dev": [
            "महा तीखणु वहु, अथे अविद्या सिंधु जो,",
            "रखी चाह अंदर में, सामी सूरु न सह,",
            "महबती मलाहु खे, लिनु सां लोड़ी लहु,",
            "त पारि लंघण जो भउ, परचे ॾिएई पल में।",
        ],
        "lines_roman": [
            "mahā tīkhaṇu vahu, athe avidiyā siṁdhu jo,",
            "rakhī cāha aṁdara meṁ, sāmī sūru n saha,",
            "mahabatī malāhu khe, linu sāṁ loṛī lahu,",
            "ta pāri laṁghaṇa jo bhau, parace ɗieī pala meṁ.",
        ],
        "hi": [
            "अविद्या के सागर का बहाव बहुत ही प्रचंड और तेज़ है,",
            "सामी कहते हैं, दिल में सच्ची प्यास जगा, अब व्यर्थ की पीड़ा मत सह;",
            "गहरी लगन के साथ उस प्रेममय मल्लाह (सद्गुरु) को खोज ले—",
            "वह एक ही पल में पार उतरने का सारा भय मिटाकर तुझे साक्षात्कार करा देगा!",
        ],
        "en": [
            "The rush of ignorance's river cuts sharp and steep;",
            "Keep honest longing alive inside and stop suffering in vain, says Saami;",
            "Seek out the loving Captain with wholehearted devotion—",
            "And in a single blink He clears the dread of crossing for good!",
        ],
        "poetic_hi": (
            "प्रचंड धार अविद्या-सिंधु, कठिन बहता नीर,\n"
            "भीतर चाह जगा सामी, अब न सह तू पीर;\n"
            "प्रेमी मल्लाह खोज ले, लगन डोर धराय—\n"
            "पार-भय पल में मिटा, दरस देवे दिखाय!"
        ),
        "poetic_en": (
            "Fierce pours the current down the bed of ignorance's stream;\n"
            "Keep longing lit inside instead of suffering through the dream.\n"
            "Track down the loving Boatman with steady heart and eye—\n"
            "He sweeps away the fear to cross in half a blink rolled by."
        ),
        "explanation_hi": "तीव्र आध्यात्मिक प्यास और लगन से मिला प्रेममय सद्गुरु पल भर में पार होने का भय समाप्त कर देता है।",
        "explanation_en": "Sincere longing finds the loving Pilot who dissolves the terror of crossing in one instant.",
    },
    {
        "uid": "saami_upadesh_alif_059",
        "sloka_num": 59,
        "orig_sloka_num": 59,
        "sub_section": "Upadesh (Alif)",
        "book_page": 242,
        "pdf_page": 462,
        "variants_note": "clean scan on san_0570.pdf p.462; footnotes 1-4 gloss 52 letters & precious cargo",
        "lines_dev": [
            "रे मुख अंग अखर, अकंडु पढ़े सो औलिया,",
            "रे बावन बावन में, सूखम सहज सेरु,",
            "करे कीन कीनकी, अनीत रूपु अमरु,",
            "वणजारा ही वरु, करोड़नि मंझों को लहे।",
        ],
        "lines_roman": [
            "re mukha aṁga akhara, akaṁḍu paṛhe so auliyā,",
            "re bāvana bāvana meṁ, sūkhama sahaja seru,",
            "kare kīna kīnakī, anīta rūpu amaru,",
            "vaṇajārā hī varu, karoṛani maṁjhoṁ ko lahe.",
        ],
        "hi": [
            "मुख, शरीर और अक्षरों से परे उस अखंड सत्य को जो पढ़ता है वही सच्चा औलिया (संत) है,",
            "बावन वर्णों की पोथियों से अलग वह सूक्ष्म और सहज तत्व को जानता है;",
            "वह कोई दिखावा किए बिना ही अखंड अमर रूप में स्थित रहता है—",
            "ऐसा अनमोल सौदा करोड़ों में से कोई विरला व्यापारी ही प्राप्त कर पाता है!",
        ],
        "en": [
            "He who reads the unbroken truth past mouth, limb, and written letter is a true saint,",
            "Tasting subtle, effortless light clear of all fifty-two alphabet signs;",
            "Doing nothing flashy, he abides undivided and deathless—",
            "Only one merchant in ten million claims that priceless gem!",
        ],
        "poetic_hi": (
            "मुख-अंग-अक्षर से परे, अखंड पढ़े सो संत,\n"
            "बावन वर्ण विहीन ही, सूक्ष्म-सहज अनंत;\n"
            "बिन आडंबर अमर रहा, अनीत-रूप अमोल—\n"
            "करोड़ों में इक बणजारा, लखे यह सामी मोल!"
        ),
        "poetic_en": (
            "A saint reads the unbroken script past mouth, limb, and ink,\n"
            "Free of all fifty-two letters where subtle stillness sinks.\n"
            "Performing zero fuss, he holds deathless unbroken light—\n"
            "One trader in ten million claims a gem this rare and bright."
        ),
        "explanation_hi": "बावन अक्षरों की शास्त्रीय पढ़ाई से परे अखंड अनुभूति को पढ़ने वाला संत करोड़ों में एक होता है।",
        "explanation_en": "Only one merchant in crores bypasses the 52 letters to read the unbroken truth directly.",
    },
    {
        "uid": "saami_upadesh_alif_060",
        "sloka_num": 60,
        "orig_sloka_num": 60,
        "sub_section": "Upadesh (Alif)",
        "book_page": 242,
        "pdf_page": 462,
        "variants_note": "clean scan on san_0570.pdf p.462; footnotes note L2 variant",
        "lines_dev": [
            "लेखा सभु विसारि, अंदर ॾिसु अलख खे,",
            "देही डबु पाई करे, हरफ़त साणु न हारि,",
            "जाणु विहाणी पांहिंजी, सामी सारु संभारि,",
            "निरमल नैन निहारि, त पसणु थिएं पिरीन जो।",
        ],
        "lines_roman": [
            "lekhā sabhu visāri, aṁdara ɗisu alakha khe,",
            "dehī ḍabu pāī kare, harafata sāṇu n hāri,",
            "jāṇu vihāṇī pāṁhiṁjī, sāmī sāru saṁbhāri,",
            "niramala naina nihāri, ta pasaṇu thieṁ pirīna jo.",
        ],
        "hi": [
            "सारे सांसारिक हिसाब-किताब भुला दे और अपने भीतर ही उस अलख को देख,",
            "इस देह की धूल-धक्कड़ और सांसारिक चालाकियों में पड़कर जीवन मत हार;",
            "सामी कहते हैं, अपनी असली रात-दिन की पूँजी और सार को पहचान कर सँभाल ले—",
            "निर्मल आँखों से भीतर झाँक, तभी तुझे प्रियतम का प्रत्यक्ष दर्शन प्राप्त होगा!",
        ],
        "en": [
            "Forget every worldly tally and look indoors for the Unseen;",
            "Stop losing the game trapped in body-dust and petty tricks;",
            "Guard the true core of your passing dawn and night, says Saami—",
            "Look out through washed eyes and behold the Beloved face-to-face!",
        ],
        "poetic_hi": (
            "लेखे सारे भूल दे, अंदर देख अलख,\n"
            "देही-हुनर-चालाकियों, जीवन न कर विरख;\n"
            "निज-पूँजी पहचान ले, सामी सार संवार—\n"
            "निर्मल नैन निहारते, होवे प्रीत-दीदार!"
        ),
        "poetic_en": (
            "Let every ledger gather dust; spot the Unseen indoors,\n"
            "Quit losing out to clay-frame pride and clever market chores.\n"
            "Protect the core of this brief dawn before the stars grow dim—\n"
            "Look out through spotless eyes and greet the living face of Him."
        ),
        "explanation_hi": "सांसारिक हिसाब और देहाभिमान भुलाकर निर्मल आँखों से भीतर देखने पर प्रियतम प्रत्यक्ष मिलते हैं।",
        "explanation_en": "Drop clever bookkeeping and body-pride; spotless eyes see the Beloved directly within.",
    },
    {
        "uid": "saami_upadesh_alif_061",
        "sloka_num": 61,
        "orig_sloka_num": 61,
        "sub_section": "Upadesh (Alif)",
        "book_page": 243,
        "pdf_page": 463,
        "variants_note": "clean high-res scan on san_0570.pdf p.463; sharp critique of scholarly vanity",
        "lines_dev": [
            "वेद पुरान पढ़ी करे, तो लोकनि रीझाईं,",
            "सुपिरियान जी सिक में, झती न पाईं,",
            "चाहु न चकाईं, तूं पसीं किअं पिरीन खे।",
        ],
        "lines_roman": [
            "veda purāṇa paṛhī kare, to lokani rījhāīṁ,",
            "supiriyāna jī sika meṁ, jhatī n pāīṁ,",
            "cāhu n cakāīṁ, tūṁ pasīṁ kiaṁ pirīna khe.",
        ],
        "hi": [
            "वेद और पुराण पढ़-पढ़कर तू केवल लोगों को रिझाने और वाहवाही लूटने में लगा है,",
            "पर प्रियतम की सच्ची लगन में तूने कभी एक पल भीतर झाँका तक नहीं;",
            "जब तक हृदय में प्रेम की प्यास नहीं जगेगी, भला तू प्रियतम को कैसे देख पाएगा?",
        ],
        "en": [
            "Reading Vedas and Puranas, you only entertain the crowd for praise;",
            "Never once did you peek inward out of longing for the Beloved!",
            "Without tasting genuine thirst, how could you ever see Him?",
        ],
        "poetic_hi": (
            "वेद-पुराण पढ़-पढ़ के, लोकन रहे रिझाय,\n"
            "पीतम वाली सिक में, झाँका न कभी समाय;\n"
            "प्यास बिना मन में नहीं, दरस मिले किअं हाय!"
        ),
        "poetic_en": (
            "You recite Vedas and Puranas to impress the clapping hall,\n"
            "Yet never leaned inside from aching love for Him at all.\n"
            "Without real thirst, how do you expect to catch the Friend?"
        ),
        "explanation_hi": "लोगों से प्रशंसा पाने के लिए शास्त्र पढ़ना व्यर्थ है; दर्शन के लिए हृदय में सच्ची प्यास चाहिए।",
        "explanation_en": "Chanting for applause misses the point entirely; genuine longing is what sees the Friend.",
    },
    {
        "uid": "saami_upadesh_alif_062",
        "sloka_num": 62,
        "orig_sloka_num": 62,
        "sub_section": "Upadesh (Alif)",
        "book_page": 243,
        "pdf_page": 463,
        "variants_note": "clean high-res scan on san_0570.pdf p.463",
        "lines_dev": [
            "वेद वचन विचार, प्रेम प्रतीति परतीति सां,",
            "कन अखियूं ॾिठि करे, सामी मन खे मारि,",
            "कॾी सारु वचन मूं, बाकी सिक संभारि,",
            "त साखी ॾिसीन पारि, वाटीअ औं विचार कों।",
        ],
        "lines_roman": [
            "veda vacana vicāra, prema pratīti paratīti sāṁ,",
            "kana akhiyūṁ ɗiṭhi kare, sāmī mana khe māri,",
            "kaɗī sāru vacana mūṁ, bākī sika saṁbhāri,",
            "ta sākhī ɗisīna pāri, vāṭīa auṁ vicāra koṁ.",
        ],
        "hi": [
            "वेद-वचनों पर गहरे प्रेम और अटूट विश्वास के साथ विचार कर,",
            "सामी कहते हैं, कान और आँख की बाहरी दौड़ रोककर पहले मन को साध ले;",
            "शब्दों में से केवल सच्चा सार निकाल ले और बाक़ी सब छोड़कर प्रेम-लगन सँभाल—",
            "तो रास्ते और विचार के पार जाकर तुझे साक्षात साक्षी के दर्शन होंगे!",
        ],
        "en": [
            "Reflect upon sacred words with steady love and deep trust;",
            "Still both wandering ear and eye and tame the mind, says Saami;",
            "Lift the pure essence out of speech and tend true longing alone—",
            "And past all paths and theories, the Witness shines clear ahead!",
        ],
        "poetic_hi": (
            "वेद-वचन विचार ले, प्रेम-प्रतीति लगाय,\n"
            "कान-नयन थाम मन मार, सामी सत्य-उपाय;\n"
            "सार वचन से काढ़ ले, धर केवल सिक-ध्यान—\n"
            "राह-विचार से पार लखे, साखी रूप महान!"
        ),
        "poetic_en": (
            "Weigh sacred verses gently with sincere love and firm trust;\n"
            "Hush roving eyes and ears and bend the stubborn mind to dust.\n"
            "Skim only living marrow from the books, tend longing whole—\n"
            "And past all roadmaps, clear ahead, the Witness greets the soul."
        ),
        "explanation_hi": "शास्त्रों का कोरा रटना नहीं, बल्कि प्रेम-प्रतीति से सार निकालकर मन साधने से साक्षी दिखता है।",
        "explanation_en": "Distill living marrow from texts with love and steadied senses to meet the Witness directly.",
    },
    {
        "uid": "saami_upadesh_alif_063",
        "sloka_num": 63,
        "orig_sloka_num": 63,
        "sub_section": "Upadesh (Alif)",
        "book_page": 243,
        "pdf_page": 463,
        "variants_note": "clean high-res scan on san_0570.pdf p.463; tree-from-seed Advaita metaphor",
        "lines_dev": [
            "सोई थियो असथूलु, जो सूखम साखी सदा,",
            "बीज वराइ न थिअ, दरखत पन फल फूल,",
            "अथे आतम मूलु, तूं समझी ॾिसु सामी चए।",
        ],
        "lines_roman": [
            "soī thiyo asathūlu, jo sūkhama sākhī sadā,",
            "bīja varāi n thia, darakhata pana phala phūla,",
            "athe ātama mūlu, tūṁ samujhī ɗisu sāmī cae.",
        ],
        "lines_roman_note": "see lines_roman",
        "hi": [
            "वही सदा रहने वाला सूक्ष्म साक्षी ही प्रकट होकर यह स्थूल जगत बना है,",
            "पेड़ के पत्ते, फल और फूल कभी अपने बीज से अलग नहीं होते;",
            "सामी कहते हैं, ज़रा समझकर देख ले — सबकी असली जड़ वह आत्मा ही है!",
        ],
        "en": [
            "That very subtle Witness forever intact became this solid world;",
            "Leaves, fruit, and blossoms of a tree never stand apart from their seed;",
            "Look with clear understanding, says Saami—the root of all is Self!",
        ],
        "poetic_hi": (
            "वही स्थूल बना सदा, जो सूक्ष्म साखी-रूप,\n"
            "बीज बिना न होते हैं, पन-फल-फूल अनूप;\n"
            "सबका मूल आत्मा जान, सामी समझ-सरूप!"
        ),
        "poetic_en": (
            "The very subtle Witness turned into this solid earth;\n"
            "No leaf, bloom, or fruit survives outside the seed of birth.\n"
            "Trace everything back down, says Saami: Self is the single root."
        ),
        "explanation_hi": "जैसे पत्ते-फल बीज से अभिन्न हैं, वैसे ही स्थूल जगत का मूल आधार वही सूक्ष्म साक्षी आत्मा है।",
        "explanation_en": "Just as fruit never splits from its seed, solid worlds sprout inside the subtle Self.",
    },
    {
        "uid": "saami_upadesh_alif_064",
        "sloka_num": 64,
        "orig_sloka_num": 64,
        "sub_section": "Upadesh (Alif)",
        "book_page": 244,
        "pdf_page": 464,
        "variants_note": "clean high-res scan on san_0570.pdf p.464",
        "lines_dev": [
            "साधु न सॾाईज, हीअ तिरकड़ी तकी अथे,",
            "हिन भरम भुलाया केतिरा, सा बध सिरूं लाहीज,",
            "समझी तूं सामी चए, मुंहुं मरेहीअ पाईज,",
            "लोकु न लखाईज, त वाक़िफ़ थीएं वरोहन जो।",
        ],
        "lines_roman": [
            "sādhu n saɗāīja, hīa tirakaṛī takī athe,",
            "hina bharama bhulāyā ketirā, sā badha sirūṁ lāhīja,",
            "samujhī tūṁ sāmī cae, muṁhuṁ marehīa pāīja,",
            "loku n lakhāīja, ta vāqifa thīeṁ varohana jo.",
        ],
        "hi": [
            "अपने-आपको साधु मत कहलवा, यह तो केवल अहंकार की तिकड़ी और झूठी ठसक है,",
            "इस भ्रम ने न जाने कितनों को भुला दिया — वह बंधन सिर से उतार फेंक;",
            "सामी कहते हैं, समझकर अपना मुँह भीतर की ओर मोड़ ले—",
            "और लोगों को दिखावा मत कर, तभी तू अनंत रहस्यों का जानकार बनेगा!",
        ],
        "en": [
            "Stop letting people call you 'saint'—that title is just a sharp trap!",
            "That illusion fooled countless crowds; lift its burden off your head;",
            "Turn your face wisely inward, says Saami—",
            "Quit performing for spectators and you will learn true wonders!",
        ],
        "poetic_hi": (
            "साधु न कहला रे कभी, यह तीखी तिकड़ी जान,\n"
            "कितने भरमे इस भुलावे, उतार सिर का मान;\n"
            "सामी समझ भीतर मुड़, छोड़ लोक-दिखाव—\n"
            "तब वाक़िफ़ तू हो सके, अनंत-भेद-बहाव!"
        ),
        "poetic_en": (
            "Don't wear the badge of 'saint'—that title springs a sneaky snare,\n"
            "Tricking crowds while heavy chains pile high upon their hair.\n"
            "Turn wisely inward, skip performing for the gaping town—\n"
            "And secrets past all rumor quietly settle down."
        ),
        "explanation_hi": "'साधु' कहलाने की चाह सूक्ष्म अहंकार है; लोक-प्रशंसा छोड़ अंतर्मुखी होने पर ही सत्य खुलता है।",
        "explanation_en": "Chasing the label 'saint' feeds subtle ego; drop audiences to uncover real depth.",
    },
    {
        "uid": "saami_upadesh_alif_065",
        "sloka_num": 65,
        "orig_sloka_num": 65,
        "sub_section": "Upadesh (Alif)",
        "book_page": 244,
        "pdf_page": 464,
        "variants_note": "clean scan on san_0570.pdf p.464; Sage Agastya drinking the ocean simile",
        "lines_dev": [
            "सामी कीम सॾा, गियानी पंडित पाणखे,",
            "उंहिं ममता मुआ केतिरा, तूं समझी पाणु बचा,",
            "आगिआ मुनि अगसत जां, अविद्या सिंधु सुका,",
            "झती झरोखे पा, त सनमुख ॾिसीन सुपिरियान।",
        ],
        "lines_roman": [
            "sāmī kīma saɗā, giyānī paṁḍita pāṇakhe,",
            "uṁhiṁ mamatā muā ketirā, tūṁ samujhī pāṇu bacā,",
            "āgiā muni agasata jāṁ, avidiyā siṁdhu sukā,",
            "jhatī jharokhe pā, ta sanamukha ɗisīna supiriyāna.",
        ],
        "hi": [
            "सामी कहते हैं, अपने-आपको ज्ञानी या पंडित बिल्कुल मत कहलवा,",
            "उस अहंकार-ममता में न जाने कितने डूबकर मर गए — तू समझकर ख़ुद को बचा;",
            "अगस्त्य मुनि की तरह एक ही घूँट में अविद्या का सारा समुद्र सुखा दे—",
            "और झरोखे से भीतर झाँक, तुझे प्रियतम ठीक सामने दिखाई देंगे!",
        ],
        "en": [
            "Never call yourself a sage or learned scholar, says Saami!",
            "Countless folk died trapped inside that conceit—be smart and save yourself;",
            "Like Sage Agastya, drink the whole sea of ignorance bone-dry—",
            "Peep through your window and greet the Beloved face-to-face!",
        ],
        "poetic_hi": (
            "ज्ञानी-पंडित मत कहला, सामी कहे पुकार,\n"
            "उस ममता में मुए अनेक, तू समझ आप उबार;\n"
            "मुनि अगस्त्य ज्यों पी सुखा, अविद्या-सिंधु अथाह—\n"
            "झाँकी झरोखा डाल देख, पीतम सन्मुख राह!"
        ),
        "poetic_en": (
            "Never crown yourself as pundit or the wisest one around;\n"
            "Crowds drowned inside that smug conceit—step back to safer ground.\n"
            "Like bold Agastya, drink dark ignorance's ocean dry—\n"
            "Peek through your lattice window, greet the Friend right by!"
        ),
        "explanation_hi": "पंडिताई का अभिमान त्याग, अगस्त्य मुनि की तरह अविद्या-सागर को सुखा देने पर प्रियतम सामने मिलते हैं।",
        "explanation_en": "Refuse scholarly pride; like Agastya swallowing the sea, drain ignorance dry and see the Friend.",
    },
    {
        "uid": "saami_upadesh_alif_066",
        "sloka_num": 66,
        "orig_sloka_num": 66,
        "sub_section": "Upadesh (Alif)",
        "book_page": 244,
        "pdf_page": 464,
        "variants_note": "clean high-res scan on san_0570.pdf p.464",
        "lines_dev": [
            "सामी कोह मनणु, करे तो कलपित जो,",
            "दुखी ॼाणी पाण खे, घुमे घर दर वणु,",
            "अविद्या अंदर रखु, सदि करे सादणु,",
            "जिअं अलिपु गगनु, थिएं तूं साखी सदा।",
        ],
        "lines_roman": [
            "sāmī koha manaṇu, kare to kalapita jo,",
            "dukhī ʝāṇī pāṇa khe, ghume ghara dara vaṇu,",
            "avidiyā aṁdara rakhu, sadi kare sādaṇu,",
            "jiaṁ alipu gaganu, thieṁ tūṁ sākhī sadā.",
        ],
        "hi": [
            "सामी कहते हैं, तू इस मनगढ़ंत कल्पना को सच क्यों मानता है?",
            "स्वयं को दुखी समझकर कभी घर, कभी द्वार और कभी जंगल में भटकता फिरता है;",
            "अविद्या के बीच से जाग्रत होकर साक्षी की साधना को भीतर स्थिर रख—",
            "ताकि निर्लेप आकाश की भाँति तू सदा अलिप्त साक्षी बना रहे!",
        ],
        "en": [
            "Why keep believing invented fantasies? asks Saami;",
            "Calling yourself miserable, you wander house, street, and jungle;",
            "Steady your practice right past ignorance inside—",
            "So spotless like the open sky, you stand as Witness forever!",
        ],
        "poetic_hi": (
            "क्यों माने मन-कलपना, सामी सत्य विचार,\n"
            "दुखी मान भटके फिरै, घर-द्वार-वन अपार;\n"
            "अविद्या को साध अंतर, साखी रख सुजाग—\n"
            "अलिप गगन ज्यों तू रहे, सामी निर्मल भाग!"
        ),
        "poetic_en": (
            "Quit giving solid credit to the fictions thoughts invent,\n"
            "Tramping from house to woods convinced your whole life's spent.\n"
            "Wake through ignorance indoors and keep true seeing clear—\n"
            "Unstained as open sky, you stay the Witness sitting here."
        ),
        "explanation_hi": "स्वयं को दुखी मानना ही मन की कल्पना है; साधना से जागते ही साधक आकाशवत् निर्लेप साक्षी हो जाता है।",
        "explanation_en": "Misery is a mental script; awaken past it and stay spotless as open sky.",
    },
    {
        "uid": "saami_upadesh_alif_067",
        "sloka_num": 67,
        "orig_sloka_num": 67,
        "sub_section": "Upadesh (Alif)",
        "book_page": 245,
        "pdf_page": 465,
        "variants_note": "clean scan on san_0570.pdf p.465; footnotes 1-3 gloss brave/fight/steady",
        "lines_dev": [
            "सूरा से चइजन, जे झुंझनि था मैदान में,",
            "जीअण मरण जो, सामी सोचु न कनि,",
            "अवलो भरमु कॾी करे, सनमुख थिर रहन,",
            "मारे पंज कठन, मन सौदा मैदान में।",
        ],
        "lines_roman": [
            "sūrā se caijana, je jhuṁjhani thā maidāna meṁ,",
            "jīaṇa maraṇa jo, sāmī socu n kani,",
            "avalo bharamu kaɗī kare, sanamukha thira rahana,",
            "māre paṁja kaṭhana, mana saudā maidāna meṁ.",
        ],
        "hi": [
            "असली शूरवीर वही कहलाते हैं जो रण-मैदान में डटकर जूझते हैं,",
            "सामी कहते हैं, वे जीने और मरने की ज़रा भी परवाह या चिंता नहीं करते;",
            "पहला भ्रम निकाल बाहर कर वे सामने अडिग खड़े रहते हैं—",
            "और मन के सौदागर-मैदान में पाँचों कठोर विकारों को मार गिराते हैं!",
        ],
        "en": [
            "Call them true heroes who stand and wrestle right in the arena,",
            "Never brooding once over living or dying, says Saami;",
            "Clearing away primal error, they hold their ground face-to-face—",
            "Striking down the five tough passions across the battlefield of mind!",
        ],
        "poetic_hi": (
            "सूरमा वे जो रण में, डट जूझें मैदान,\n"
            "जीने-मरने की नहीं, सामी चिंता आन;\n"
            "आदि-भ्रम काढ़ अडिग, सन्मुख टिके रहें—\n"
            "पाँच कठिन रिपु मारें, मन-समर सहें!"
        ),
        "poetic_en": (
            "Real champions hold the field and fight the inner bout straight on,\n"
            "Refusing to waste thought on whether breath stays on or gone.\n"
            "Sweeping old illusion out, unshaken face-to-face—\n"
            "They fell the five fierce bandits inside mind's own open space."
        ),
        "explanation_hi": "सच्ची वीरता युद्ध में नहीं, बल्कि जीवन-मरण का भय छोड़ पाँचों विकारों पर विजय पाने में है।",
        "explanation_en": "True heroism drops survival fear and vanquishes the five passions on the mind's arena.",
    },
    {
        "uid": "saami_upadesh_alif_068",
        "sloka_num": 68,
        "orig_sloka_num": 68,
        "sub_section": "Upadesh (Alif)",
        "book_page": 245,
        "pdf_page": 465,
        "variants_note": "clean high-res scan on san_0570.pdf p.465",
        "lines_dev": [
            "सामी समझी थीअ, अंतरमुखी अदब सां,",
            "वठी गियानु गुरुअ कों, तंहिं सां जोड़े जीअ,",
            "कॾी सभु कलपित जो, अण हूंदो संसो सीअ,",
            "त परघटु ॾिसीन पीउ, अंदर बाहर दह दिसा।",
        ],
        "lines_roman": [
            "sāmī samujhī thīa, aṁtaramukhī adaba sāṁ,",
            "vaṭhī giyānu gurua koṁ, taṁhiṁ sāṁ joṛe jīa,",
            "kaɗī sabhu kalapita jo, aṇa hūṁdo saṁso sīa,",
            "ta paraghaṭu ɗisīna pīu, aṁdara bāhara daha disā.",
        ],
        "hi": [
            "सामी कहते हैं, पूरे आदर और विनम्रता के साथ समझकर अंतर्मुखी हो जा,",
            "सद्गुरु से ज्ञान लेकर अपने जीव को उसी एक के साथ जोड़ दे;",
            "कल्पना से उपजा सारा अवास्तविक संशय-शीत निकाल बाहर कर—",
            "तो भीतर, बाहर और दसों दिशाओं में तुझे प्रियतम साक्षात दिखाई देंगे!",
        ],
        "en": [
            "Grow wisely inward with quiet reverence, says Saami;",
            "Receive knowledge from the Guru and link your heart straight to Him;",
            "Flush out every imaginary chill of unfounded doubt—",
            "And the Beloved shines visible inside, outside, in all ten directions!",
        ],
        "poetic_hi": (
            "सामी समझ अंतरमुखी, हो जा अदब-समान,\n"
            "गुरु से ले सच्चा ज्ञान, जोड़ जीव-सुजान;\n"
            "असत् संशय-शीत काढ़, कलपित सकल बिलाय—\n"
            "अंतर-बाहर दस दिसों, पीतम प्रगट लखाय!"
        ),
        "poetic_en": (
            "Turn wisely inward with soft grace and honest reverence;\n"
            "Take wisdom from the Guru's hand and mend the heart's defense.\n"
            "Clear every phantom frost of doubt spun out by restless thought—\n"
            "Ten ways around, inside and out, the Friend gleams clear uncaught."
        ),
        "explanation_hi": "अदब के साथ अंतर्मुखी हो गुरु-ज्ञान से संशय मिटाते ही दसों दिशाओं में प्रियतम प्रकट हो जाते हैं।",
        "explanation_en": "Reverent inward turning clears doubt and unveils the Beloved across all ten directions.",
    },
    {
        "uid": "saami_upadesh_alif_069",
        "sloka_num": 69,
        "orig_sloka_num": 69,
        "sub_section": "Upadesh (Alif)",
        "book_page": 245,
        "pdf_page": 465,
        "variants_note": "clean scan on san_0570.pdf p.465; footnote 4 explains 4 stages (childhood, youth, middle age, old age); #70 absent in print",
        "lines_dev": [
            "हीरो जनमु न हारि, मूरख जीअ मरम री,",
            "तो चारि विहाइनि नींद में, कूड़ कपट में चारि,",
            "ॾिसी काल क़हार खे, रुंदनि ज़ारोन ज़ारि,",
            "साझर सारु संभारि, सामी चए साध संगि।",
        ],
        "lines_roman": [
            "hīro janamu n hāri, mūrakha jīa marama rī,",
            "to cāri vihāini nīṁda meṁ, kūṛa kapaṭa meṁ cāri,",
            "ɗisī kāla qahāra khe, ruṁdani zārona zāri,",
            "sājhara sāru saṁbhāri, sāmī cae sādha saṁgi.",
        ],
        "hi": [
            "अरे मूर्ख! बिना विवेक-मर्म के तू यह हीरे जैसा मानव-जन्म मत गँवा,",
            "जीवन की चारों अवस्थाएँ तूने नींद, झूठ और कपट में ही बिता दीं;",
            "फिर जब भयंकर काल सामने आ खड़ा होता है तब लोग फूट-फूटकर रोते हैं—",
            "सामी कहते हैं, सुबह होते ही (समय रहते) साधु-संग में सार-तत्व सँभाल ले!",
        ],
        "en": [
            "Do not lose this diamond birth for lack of insight, fool!",
            "You spent all four stages of life asleep inside lies and deceit;",
            "Once crushing Death appears, crowds weep hard and bitterly—",
            "Wake early in good company and guard the core, says Saami!",
        ],
        "poetic_hi": (
            "हीरा जन्म न हार रे, मूरख मर्म विहीन,\n"
            "चारों वय नींद-कपट में, बीते दीन-मलीन;\n"
            "काल क़हार देख रोएँ, ज़ारोन-ज़ार अपार—\n"
            "साझर साधु-संग सामी, सार सँभाल सवार!"
        ),
        "poetic_en": (
            "Don't blow this diamond life away without one spark of wit;\n"
            "You slept all four broad seasons through in lies and counterfeit.\n"
            "Once ruthless Death knocks on the frame, folks break down sobbing sore—\n"
            "Rise sharp at dawn among the saints and guard the living core."
        ),
        "explanation_hi": "बचपन, जवानी, प्रौढ़ावस्था और बुढ़ापा—चारों अवस्थाएँ नींद-कपट में खोने से पहले साधु-संग में जागना चाहिए।",
        "explanation_en": "Do not sleep through childhood, youth, midlife, and old age; awaken early with the saints.",
    },
    {
        "uid": "saami_upadesh_alif_071",
        "sloka_num": 70,
        "orig_sloka_num": 71,
        "sub_section": "Upadesh (Alif)",
        "book_page": 246,
        "pdf_page": 466,
        "variants_note": "clean scan on san_0570.pdf p.466; #70 absent in print; footnotes note variants",
        "lines_dev": [
            "हिरस हलाक किआ, भेख गरसती लोक सभु,",
            "भुली सार सरूप कों, संसे मंझि पिया,",
            "सुपने में सामी चए, नाना रूप थिआ,",
            "जाॻणी दुक विआ, अण हूंदा अविद्या जा।",
        ],
        "lines_roman": [
            "hirasa halāka kiā, bhekha garasatī loka sabhu,",
            "bhulī sāra sarūpa koṁ, saṁse maṁjhi piyā,",
            "supane meṁ sāmī cae, nānā rūpa thiā,",
            "jāɠaṇī duka viā, aṇa hūṁdā avidiyā jā.",
        ],
        "hi": [
            "अतृप्त लालसा (हवस) ने संन्यासी भेषधारियों और गृहस्थों — सबको तबाह कर दिया,",
            "अपने सार-स्वरूप को भूलकर वे सब संशय के गड्ढे में जा गिरे;",
            "सामी कहते हैं, सपने की तरह अनेक रूप धारण कर उलझे रहे—",
            "पर जागते ही अविद्या के वे सारे अवास्तविक दुख तुरंत छूमंतर हो गए!",
        ],
        "en": [
            "Greedy craving wrecked robed monks and householders alike;",
            "Forgetting pure Being, everyone tumbled headlong into doubt;",
            "Playing countless dream-shapes inside sleep, says Saami—",
            "Yet the blink they woke, ignorance's phantom griefs vanished!",
        ],
        "poetic_hi": (
            "हवस हलाक किए सब, भेख-गृहस्थ समान,\n"
            "सार-सरूप भुला के, संशय पड़े अजान;\n"
            "सपने बीच सामी कहे, नाना रूप बनाय—\n"
            "जागते ही दुख विदा हुए, अविद्या-छाया जाय!"
        ),
        "poetic_en": (
            "Restless greed undid both monks and householders the same;\n"
            "Forgetting true Being, all fell straight into doubt's cold frame.\n"
            "Countless dream-shapes buzzed around while heavy sleep stayed deep—\n"
            "The instant eyes popped wide awake, those aches blew off like sleep."
        ),
        "explanation_hi": "गृहस्थ हो या भेषधारी — लालसा सबको उलझाती है, पर आत्म-जागृति से सब अवास्तविक दुख मिट जाते हैं।",
        "explanation_en": "Greed ruins monk and householder alike; waking clears every dream-born sorrow at once.",
    },
    {
        "uid": "saami_upadesh_alif_072",
        "sloka_num": 71,
        "orig_sloka_num": 72,
        "sub_section": "Upadesh (Alif)",
        "book_page": 246,
        "pdf_page": 466,
        "variants_note": "clean high-res scan on san_0570.pdf p.466",
        "lines_dev": [
            "हर हर हथु न पा, हीअ गंद छूहंदी न छुटे,",
            "शेवा हिन सुमराण जी, कंहिंजी चली न का,",
            "सियाणप जा सामी चए, हुनर कीम हला,",
            "हिन भर मंझाइ मा, कोड़िनि वधा केतिरा।",
        ],
        "lines_roman": [
            "hara hara hathu n pā, hīa gaṁda chūhaṁdī n chuṭe,",
            "śevā hina sumarāṇa jī, kaṁhiṁjī calī n kā,",
            "siyāṇapa jā sāmī cae, hunara kīma halā,",
            "hina bhara maṁjhāi mā, koṛini vadhā ketirā.",
        ],
        "hi": [
            "हर समय इस गंदगी (माया-मोह) में हाथ मत डाल, एक बार छूने पर यह छूटती नहीं,",
            "सच्चे सुमिरन की सेवा के बिना किसी की भी दाल कभी नहीं गली;",
            "सामी कहते हैं, अपनी चतुराई और चालाकी के हुनर यहाँ मत चला—",
            "इस भुलावे में पड़कर करोड़ों लोग पहले ही फँस चुके हैं!",
        ],
        "en": [
            "Stop poking your hand into that muck—once touched, it refuses to wash off!",
            "Without loyal remembrance, nobody's clever scheme ever held up;",
            "Quit deploying sharp tricks of worldly wit, says Saami—",
            "Crores of smart folk already got tangled inside that very snare!",
        ],
        "poetic_hi": (
            "हर-हर हाथ न डाल रे, छूते गंद न छूट,\n"
            "सुमिरन-सेवा बिना कभी, चली न कोई लूट;\n"
            "सियाणप के हुनर अब, सामी छोड़ सुजान—\n"
            "इस भरम में करोड़ों फँसे, गंवा बैठ पहचान!"
        ),
        "poetic_en": (
            "Keep your hand out of that tar—one touch sticks tight for good;\n"
            "Without honest remembrance, zero schemes have ever stood.\n"
            "Drop sharp tricks of cleverness, says Saami, quit the bet—\n"
            "Ten million geniuses already tangled in this net."
        ),
        "explanation_hi": "चालाकी और मोह के कीचड़ में करोड़ों उलझे हैं; सरल सुमिरन-सेवा ही एकमात्र सुरक्षित राह है।",
        "explanation_en": "Cleverness catches crores in sticky mire; simple remembrance keeps the hands clean.",
    },
    {
        "uid": "saami_upadesh_alif_073",
        "sloka_num": 72,
        "orig_sloka_num": 73,
        "sub_section": "Upadesh (Alif)",
        "book_page": 246,
        "pdf_page": 466,
        "variants_note": "clean high-res scan on san_0570.pdf p.466",
        "lines_dev": [
            "हई हई कोह करें, मूरख मन जे भाउ तूं,",
            "अण हूंदी संसार जी, ममता मंझि मरें,",
            "ॾिसी सार सरूप खे, धीरजु चो न धरें,",
            "सो सामी पीरु परे, कंहिं कोन आहे कीनकी।",
        ],
        "lines_roman": [
            "haī haī koha kareṁ, mūrakha mana je bhāu tūṁ,",
            "aṇa hūṁdī saṁsāra jī, mamatā maṁjhi mareṁ,",
            "ɗisī sāra sarūpa khe, dhīraju co n dhareṁ,",
            "so sāmī pīru pare, kaṁhiṁ kona āhe kīnakī.",
        ],
        "hi": [
            "अरे मूर्ख! मन की उमंगों में पड़कर क्यों हाय-हाय करता फिरता है?",
            "इस अवास्तविक संसार की ममता में घुल-घुलकर व्यर्थ ही मर रहा है;",
            "अपने सार-स्वरूप को देखकर धीरज क्यों नहीं धारण करता?—",
            "सामी कहते हैं, वह परम पीर (स्वामी) कहीं दूर नहीं, और उसके सिवाय कोई दूसरा है ही नहीं!",
        ],
        "en": [
            "Fool, why keep crying alas chasing the mind's impulses?",
            "Why waste away dying in clinging to an unreal shadow-show?",
            "Beholding essential Being, why not settle in steady patience?—",
            "That Supreme Guide is never far away—none else exists, says Saami!",
        ],
        "poetic_hi": (
            "हाय-हाय क्यों करत है, मूरख मन के छंद,\n"
            "असत् जगत ममता मरे, बन अपने ही फंद;\n"
            "सार-सरूप देखके, धर ले धीरज-धीर—\n"
            "कहीं दूर न सामी बसा, वही एकलौ पीर!"
        ),
        "poetic_en": (
            "Why shout alas for every bump the restless mind creates,\n"
            "Withering inside clinging to a show that evaporates?\n"
            "Look right at your own true core and steady up with cheer—\n"
            "That Supreme Guide is never far; none else lives anywhere."
        ),
        "explanation_hi": "अवास्तविक जगत की ममता छोड़ अपने सार-स्वरूप में धीरज धरते ही अनुभव होता है कि परम पीर कहीं दूर नहीं।",
        "explanation_en": "Steady patience in pure Being ends panic; the true Guide stands nowhere far away.",
    },
]
