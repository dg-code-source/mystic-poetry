#!/usr/bin/env python3
"""Batch 5.4f: Agyani (Be) #37-54 (san_0570.pdf pp.151-156, book pp.136-141).

Chapter sloka_num: 92..109 (orig_sloka_num: 37..54 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "स्वप्न-बादशाह, जल-मीन प्रीति और अखंड आत्म-दृष्टि (भाग 1, अलिफ़ 1–55 व बे 1–54)",
    "theme_en": "Dream-Emperor, Fish-and-Water Love and Seamless Self-Vision (Alif #1–55 & Be #1–54)",
    "source_ref": "san_0570 Part 1, book pp. 105–141 (PDF pp. 120–156), Agyani (Alif #1–55, Be #1–54)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_037",
        "sloka_num": 92,
        "orig_sloka_num": 37,
        "sub_section": "Agyani (Be)",
        "book_page": 136,
        "pdf_page": 151,
        "variants_note": "fn.1 फ़ाज़िलु = होशियारी वारो; fn.2 रंदु = ज़ख्म/घाउ; outer whitewash hiding inner filth",
        "lines_dev": [
            "अंदर गंदु ब गंदु, बाहरों अचो उजरो,",
            "पीरु सदाईं पाण खे, करे फ़ाज़िलु फंदु,",
            "सामी ॾिसे न सिर ते, ख़ुदीअ को ख़ावंदु,",
            "जॾीं रहि पौंदो रंदु, लधी रुंदो रतु अखिनि मों।",
        ],
        "lines_roman": [
            "aṁdara gaṁdu ba gaṁdu, bāharoṁ aco ujaro,",
            "pīru sadāīṁ pāṇa khe, kare phāzilu phaṁdu,",
            "sāmī ɗise na sira te, khudīa ko khāvaṁdu,",
            "jaɗīṁ rahi pauṁdo raṁdu, ladhī ruṁdo ratu akhini moṁ.",
        ],
        "hi": [
            "भीतर तो मैल ही मैल भरा है, पर बाहर से सफ़ेद और उजला बना घूमता है,",
            "होशियार बनकर चालाकी से अपने आप को पीर कहलाता है,",
            "सामी कहते हैं, वह अहंकार के चलते सिर पर खड़े मालिक को नहीं देखता—",
            "जब अचानक गहरा घाव लगेगा, तब आँखों से खून के आँसू रोएगा!",
        ],
        "en": [
            "Filth piled on filth indoors, yet gleaming spotless white outside,",
            "Playing clever tricks to get himself called a spiritual pir;",
            "Blinded by ego, he misses the Lord standing overhead, says Saami—",
            "When the final wound lands, he will weep blood from both eyes.",
        ],
        "poetic_hi": (
            "अंदर गंद भरा, बाहर से उजला-सफ़ेद बना,\n"
            "चालाकी कर खुद को बड़ा पीर कहलवाता;\n"
            "अहं में सामी सिर पर खड़े स्वामी को न देखे—\n"
            "जब घाव लगेगा तो खून के आँसू रोएगा!"
        ),
        "poetic_en": (
            "Filth heaped indoors while wearing snow-white robes across the street,\n"
            "Spinning clever tricks to earn a holy master's seat.\n"
            "Too proud to spot the Owner standing silently overhead—\n"
            "When that wound finally opens, both eyes weep tears of red."
        ),
        "explanation_hi": "'अंदर गंदु, बाहरों अचो उजरो'—सामी का सीधा प्रहार पाखंडी गुरुडम पर है: बाहरी सफ़ेद वेश भीतर के मैल को ढक नहीं सकता।",
        "explanation_en": "Spotless outer robes cannot mask inner rot once the reckoning arrives.",
    },
    {
        "uid": "saami_agyani_be_038",
        "sloka_num": 93,
        "orig_sloka_num": 38,
        "sub_section": "Agyani (Be)",
        "book_page": 136,
        "pdf_page": 151,
        "variants_note": "fn.3 दिरिढ़ता = मज़बूती; fn.4 साली = शांत वारा; book-threshers preaching empty oneness",
        "lines_dev": [
            "पढ़ियल पिलाली, जॻ में घुमनि कीतरा,",
            "कथनि वतनि एकता, दिरिढ़ता कों ख़ाली,",
            "लधी लख अलख जी, निपहनि निराली,",
            "सदा सांति साली, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "paṛhiyala pilālī, jaɠa meṁ ghumini kītarā,",
            "kathani vatani ekatā, diriṛhatā koṁ khālī,",
            "ladhī lakha alakha jī, nipahani nirālī,",
            "sadā sāṁti sālī, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "कितने ही पढ़े-लिखे भूसा-कूट लोग जगत में घूमते फिरते हैं,",
            "वे दृढ़ता और अनुभव से खाली होकर एकता की बातें कहते घूमते हैं,",
            "पर जिन्होंने अलख का परम लक्ष्य पा लिया, वे निराले ही खिलते हैं—",
            "और, सामी कहते हैं, सदा शांत रहकर शीतल समता में बसते हैं।",
        ],
        "en": [
            "How many lettered chaff-threshers wander across the world,",
            "Preaching oneness everywhere while empty of lived firmness;",
            "Yet those who found the Unseen mark bloom rare and distinct—",
            "Ever quiet and composed, says Saami, inside calm stillness.",
        ],
        "poetic_hi": (
            "पढ़े-लिखे भूसा-कूट जग में कितने घूमे फिरें,\n"
            "बिन दृढ़ता एकता की कोरी बातें किया करें;\n"
            "अलख का लक्ष्य पा चुके वे निराले ही खिलें—\n"
            "सदा शांत सामी शीतल समता में रहें!"
        ),
        "poetic_en": (
            "Scores of lettered threshers wander preaching down the road,\n"
            "Talking loud of unity while light on steady load.\n"
            "Those who caught the Unseen vision shine apart and rare—\n"
            "Always calm and grounded, resting in still morning air."
        ),
        "explanation_hi": "'दिरिढ़ता कों ख़ाली'—निष्ठा के बिना एकता का भाषण भूसा कूटना है; सच्चा अनुभव शांत निजता देता है।",
        "explanation_en": "Talk of oneness lacks weight without steadiness; real sight blooms in calm quiet.",
    },
    {
        "uid": "saami_agyani_be_039",
        "sloka_num": 94,
        "orig_sloka_num": 39,
        "sub_section": "Agyani (Be)",
        "book_page": 136,
        "pdf_page": 151,
        "variants_note": "loveless Vedic debaters slandering all vs ego-free saints drinking Brahma-rasa",
        "lines_dev": [
            "नेह बिना नादान, वेद पढ़ि वादी थिया,",
            "पाणु पछाणनि कीनकी, सभु जी कनि ॻिला,",
            "पीअनि पियारिनि ब्रह्म रसु, के साधूजन सुजान,",
            "सदा निर ईमान, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "neha binā nādāna, veda paṛhi vādī thiyā,",
            "pāṇu pachāṇani kīnakī, sabha jī kani ɠilā,",
            "pīani piyārini brahma rasu, ke sādhūjana sujāna,",
            "sadā nira īmāna, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "प्रेम के बिना नादान लोग वेद पढ़कर भी केवल बहसबाज़ बन गए,",
            "स्वयं को तो पहचानते नहीं, बस सबकी निंदा-शिकायत करते रहते हैं,",
            "जबकि कुछ सुजान साधुजन स्वयं भी ब्रह्म-रस पीते और औरों को भी पिलाते हैं—",
            "और, सामी कहते हैं, सदा अभिमान-रहित होकर शांत समता में रहते हैं।",
        ],
        "en": [
            "Loveless dupes read the Vedas only to turn into debaters,",
            "Never knowing themselves, yet criticizing everyone around;",
            "Meanwhile wise saints drink and share the nectar of Brahman—",
            "Forever free of ego, says Saami, resting in serene calm.",
        ],
        "poetic_hi": (
            "बिन प्रेम नादान वेद पढ़ वादी हो गए,\n"
            "खुद को न पहचाना, सबकी निंदा करते रहे;\n"
            "सुजान साधु ब्रह्म-रस पिएं और पिलाएं—\n"
            "सदा निर-अभिमान सामी समता में रहें!"
        ),
        "poetic_en": (
            "Empty of affection, dupes read scripture just to spar,\n"
            "Blind to themselves yet faulting everyone near and far.\n"
            "Wise saints drink the nectar of the Absolute and pour—\n"
            "Always humble, resting calm inside peace's door."
        ),
        "explanation_hi": "'पीअनि पियारिनि ब्रह्म रसु'—जहाँ वादी सबको कोसता है, वहाँ प्रेमी साधु ब्रह्म-रस पीता और बाँटता है।",
        "explanation_en": "Debaters scatter blame; humble saints drink and share living nectar.",
    },
    {
        "uid": "saami_agyani_be_040",
        "sloka_num": 95,
        "orig_sloka_num": 40,
        "sub_section": "Agyani (Be)",
        "book_page": 137,
        "pdf_page": 152,
        "variants_note": "fn.1 पाजी = ज़लील/कमीणो; fn.2 मोहताजी = ग़रज़; joyful surrender to Ram's will ('रज़ा')",
        "lines_dev": [
            "पेत कियो पाजी, सामी सभु जहान खे,",
            "विरले कंहिं गुरमुख जी, मिटि मोहताजी,",
            "सही कई जंहिं सम थी, सपने जी बाज़ी,",
            "रज़ा में राज़ी, रहे सदाईं राम जी।",
        ],
        "lines_roman": [
            "peta kiyo pājī, sāmī sabhu jahāna khe,",
            "virale kaṁhiṁ guramukha jī, miṭi mohatājī,",
            "sahī kaī jaṁhiṁ sama thī, sapane jī bāzī,",
            "razā meṁ rāzī, rahe sadāīṁ rāma jī.",
        ],
        "hi": [
            "पेट की भूख और लालसा ने, सामी कहते हैं, सारे जगत को दीन-हीन बना दिया,",
            "किसी विरले गुरमुख की ही सारी गरज और मोहताजी मिट सकी—",
            "जिसने समभाव से सपने के इस खेल को पूरी तरह परख लिया,",
            "वह सदा राम की रज़ा में राज़ी-प्रसन्न रहता है!",
        ],
        "en": [
            "Belly-hunger and craving humbled the whole world, says Saami,",
            "Only one rare Gurmukh shed every desperate need—",
            "Seeing calmly through the painted game of this dream;",
            "Forever pleased, living content inside Ram's own will.",
        ],
        "poetic_hi": (
            "पेट और लालच ने सामी सबको हीन बना दिया,\n"
            "किसी विरले गुरमुख ने गरज-मोहताजी मिटा दिया;\n"
            "समभाव से जिसने यह सपने की बाज़ी परखी—\n"
            "वह सदा राम की रज़ा में राज़ी रह गया!"
        ),
        "poetic_en": (
            "Appetite and neediness bowed the entire world low,\n"
            "One rare Gurmukh cut all craving cleanly off to glow.\n"
            "Seeing even-eyed right through the theater of the dream—\n"
            "Gladly abiding always inside Ram's gracious scheme."
        ),
        "explanation_hi": "'रज़ा में राज़ी, रहे सदाईं राम जी'—गरज मिटते ही व्यक्ति स्वामी की इच्छा में पूर्ण प्रसन्न हो जाता है।",
        "explanation_en": "Drop desperate neediness, and living inside Ram's will feels effortless and joyful.",
    },
    {
        "uid": "saami_agyani_be_041",
        "sloka_num": 96,
        "orig_sloka_num": 41,
        "sub_section": "Agyani (Be)",
        "book_page": 137,
        "pdf_page": 152,
        "variants_note": "fn.3 गुणी = गुण वारा; fn.4 माहिलु = शामिल/merged; singing Mahavakya truth",
        "lines_dev": [
            "पापी अऊं पुनी, भोॻिनि भोॻ करम जा,",
            "कनियूं वतनि सिर ते, सामी कलप कुनी,",
            "रहनि अलिपु अकास जान, ॻियानवान गुणी,",
            "गावन वेद धुनी, महावाक माहिलु थी।",
        ],
        "lines_roman": [
            "pāpī aūṁ punī, bhoɠini bhoɠa karama jā,",
            "kaniyūṁ vatani sira te, sāmī kalapa kunī,",
            "rahani alipu akāsa jāna, ɠiyānavāna guṇī,",
            "gāvana veda dhunī, mahāvāka māhilu thī.",
        ],
        "hi": [
            "पापी और पुण्यवान दोनों अपने-अपने कर्मों के फल भोगते रहते हैं,",
            "सामी कहते हैं, वे सिर पर कल्पना और तृष्णा की पोटली ढोते फिरते हैं,",
            "जबकि गुणी और ज्ञानवान आकाश की भाँति अलिप्त रहते हैं—",
            "और महावाक्य ('तत्त्वमसि') में एकरूप होकर वेद-ध्वनि गाते हैं।",
        ],
        "en": [
            "Sinner and saint alike consume the fruits of their deeds,",
            "Hauling bundles of fantasy on their own heads, says Saami;",
            "Meanwhile the wise and virtuous stay spotless like the sky—",
            "Merged in the Great Saying as they chant the Vedic truth.",
        ],
        "poetic_hi": (
            "पापी और पुण्यात्मा दोनों कर्मफल भोगें,\n"
            "सामी! सिर पर कल्पना की गठरी ढोते घूमें;\n"
            "गुणी ज्ञानी तो आकाश सा अलिप्त बने रहते—\n"
            "महावाक्य में मिल वेद-धुन गाते रहते!"
        ),
        "poetic_en": (
            "Both sinner and reward-seeker chew each deed's result,\n"
            "Carrying fantasy's heavy pot aloft like a blind cult.\n"
            "Wise, virtuous souls remain spotless as open morning skies—\n"
            "Merged in the Great Saying where Vedic music flies."
        ),
        "explanation_hi": "'महावाक माहिलु थी'—पाप-पुण्य की गठरी से ऊपर उठकर 'अहं ब्रह्मास्मि / तत्त्वमसि' में समा जाना ही असली ज्ञान है।",
        "explanation_en": "Past both vice and merit-counting, the wise merge directly into the Upanishadic Great Saying.",
    },
    {
        "uid": "saami_agyani_be_042",
        "sloka_num": 97,
        "orig_sloka_num": 42,
        "sub_section": "Agyani (Be)",
        "book_page": 137,
        "pdf_page": 152,
        "variants_note": "fn.5 संतापु = दुख/सोरु; honest ones know zero torment",
        "lines_dev": [
            "पापी करे पापु, फाहीअ फासनि पाणहीं,",
            "भोॻिनि भोॻ नरक जा, सिर ते खणी सरापु,",
            "सामी सचारनि खे, कोन्हे ॾुखु संतापु,",
            "मन में रखी मिलापु, वरतनि विध विचार सां।",
        ],
        "lines_roman": [
            "pāpī kare pāpu, phāhīa phāsani pāṇahīṁ,",
            "bhoɠini bhoɠa naraka jā, sira te khaṇī sarāpu,",
            "sāmī sacārani khe, konhe ɗukhu saṁtāpu,",
            "mana meṁ rakhī milāpu, varatani vidha vicāra sāṁ.",
        ],
        "hi": [
            "पापी पाप करके अपने ही हाथों फंदे में फँस जाते हैं,",
            "सिर पर अभिशाप का बोझ उठाकर वे नरक की यातनाएँ भोगते हैं,",
            "सामी कहते हैं, जबकि सत्यनिष्ठों को कोई दुख या संताप नहीं छूता—",
            "वे मन में एकता व मिलाप रखकर विवेक-विचार से जीवन जीते हैं।",
        ],
        "en": [
            "Doing wrong, sinners snare themselves with their own hands,",
            "Shoulder-carrying curses into hell's sharp torment;",
            "Yet truthful souls face no sorrow or burning grief, says Saami—",
            "Keeping harmony inside, moving carefully with clear thought.",
        ],
        "poetic_hi": (
            "पापी पाप कर खुद ही फंदे में फँसते हैं,\n"
            "सिर पर शाप धर नरक की पीड़ा सहते हैं;\n"
            "सच्चों को सामी कोई दुख-संताप न छूता—\n"
            "मन में मिलाप रख पूरे विचार से जीते हैं!"
        ),
        "poetic_en": (
            "Wrongdoers tie themselves right inside their own sharp noose,\n"
            "Carrying curses overhead into pain let loose.\n"
            "Truthful hearts taste zero ache or burning regret—\n"
            "Keeping inner harmony with every step well set."
        ),
        "explanation_hi": "मन में 'मिलाप' (प्रेमपूर्ण एकता) हो तो कोई अभिशाप या संताप भीतर प्रवेश नहीं कर पाता।",
        "explanation_en": "Inner harmony shields truthful hearts from the torment wrongdoing builds for itself.",
    },
    {
        "uid": "saami_agyani_be_043",
        "sloka_num": 98,
        "orig_sloka_num": 43,
        "sub_section": "Agyani (Be)",
        "book_page": 138,
        "pdf_page": 153,
        "variants_note": "another vivid rope-snake sloka ('नांगु जाणी नोड़ीअ खे')!",
        "lines_dev": [
            "बिना ॾर ॾरी, जॻतु सचोनी जीअ में,",
            "नांगु जाणी नोड़ीअ खे, सघे न धीर धरी,",
            "वहियो वञे विचार री, कूड़ी कलप करी,",
            "जनमे अऊं मरे, सपने में सामी चए।",
        ],
        "lines_roman": [
            "binā ɗara ɗarī, jaɠatu saconī jīa meṁ,",
            "nāṁgu jāṇī noṛīa khe, saghe na dhīra dharī,",
            "vahiyo vañe vicāra rī, kūṛī kalapa karī,",
            "janame aūṁ mare, sapane meṁ sāmī cae.",
        ],
        "hi": [
            "बिना किसी वास्तविक भय के ही यह जगत डर-डरकर घुट रहा है,",
            "रस्सी को ही साँप समझकर यह ज़रा भी धीरज नहीं धर पाता,",
            "विचार के बिना झूठी कल्पना करके बहा चला जा रहा है—",
            "सामी कहते हैं, मानो सपने के भीतर ही बार-बार जन्मता और मरता है!",
        ],
        "en": [
            "Trembling with zero real cause, the world shrinks inside itself,",
            "Taking a rope for a viper, unable to keep steady calm;",
            "Swept along unthinkingly by invented fantasies—",
            "Born and dying over and over, says Saami, inside a dream.",
        ],
        "poetic_hi": (
            "बिना डर के डरकर जग भीतर ही घुट रहा,\n"
            "रस्सी को साँप मान धीरज न धर रहा;\n"
            "बिन विचार झूठी कल्पना में बहता जाए—\n"
            "सपने में सामी बार-बार जनमे और मरे!"
        ),
        "poetic_en": (
            "Scared of thin air, this trembling world loses all ease,\n"
            "Shouting snake at coiled hemp while shaking at the knees.\n"
            "Drifting without inquiry on fancies painted bright—\n"
            "Born and dying endlessly inside a sleeping night."
        ),
        "explanation_hi": "फिर वही अचूक रस्सी-सर्प उदाहरण! यदि डर के पीछे केवल कल्पना हो तो धैर्य और विचार ही उसकी अचूक औषधि हैं।",
        "explanation_en": "Again Advaita's mirror: when a rope causes panic, calm inquiry cures what no weapon could touch.",
    },
    {
        "uid": "saami_agyani_be_044",
        "sloka_num": 99,
        "orig_sloka_num": 44,
        "sub_section": "Agyani (Be)",
        "book_page": 138,
        "pdf_page": 153,
        "variants_note": "vivid hut-retreat image: turning face inside the clay-hut ('मुंहं मड़हीअ पाई')",
        "lines_dev": [
            "भोॻिनि भुलाई, विधो जीउ वहण में,",
            "ॿनी ॾेई पाण खे, गोता नितु खाई,",
            "अलती ॾिसी कीनकी, मुंहं मड़हीअ पाई,",
            "जाॻी जाणाई, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "bhoɠini bhulāī, vidho jīu vahaṇa meṁ,",
            "ɓanī ɗeī pāṇa khe, gotā nitu khāī,",
            "alatī ɗisī kīnakī, muṁhaṁ maṛahīa pāī,",
            "jāɠī jāṇāī, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "विषय-भोगों ने जीव को भुलाकर तेज़ धारा में झोंक दिया,",
            "स्वयं ही अपने को बाँधकर यह रोज़ गोते खा रहा है,",
            "अपनी देह-कुटिया के भीतर मुँह मोड़कर भी वह कुछ देख नहीं पाता—",
            "सामी कहते हैं, यदि जागकर स्वयं को जान ले तो अभी सुखी हो जाए!",
        ],
        "en": [
            "Indulgence misled the soul and tossed it down the stream,",
            "Tying itself up to swallow daily plunges;",
            "Never turning inward inside this body-hut to look—",
            "Wake up and know yourself, says Saami, and peace arrives.",
        ],
        "poetic_hi": (
            "भोगों ने भुला जीव धारा में डाल दिया,\n"
            "खुद को बाँध-बाँध रोज़ गोते खाता रहा;\n"
            "देह-कुटी में मुँह धर ज़रा न देख पाए—\n"
            "जाग खुद को जाने सामी तभी सुखी हो जाए!"
        ),
        "poetic_en": (
            "Cravings steered the soul astray right down the swirling tide,\n"
            "Tying up its own two hands to gulp each wave inside.\n"
            "Blindly shutting out the view within this hut of clay—\n"
            "Wake and recognize yourself, and bliss arrives today."
        ),
        "explanation_hi": "'जाॻी जाणाई, त सुखी थिए'—सुख का नुस्खा इतना संक्षिप्त है कि एक ही साँस में समा जाए।",
        "explanation_en": "Freedom fits inside a single breath: simply wake up and recognize who is home.",
    },
    {
        "uid": "saami_agyani_be_045",
        "sloka_num": 100,
        "orig_sloka_num": 45,
        "sub_section": "Agyani (Be)",
        "book_page": 138,
        "pdf_page": 153,
        "variants_note": "mirrors #17 loss of diamond human birth right out of careless hands",
        "lines_dev": [
            "भोॻिनि भुलाई, छॾिया जीअ जहान जा,",
            "पवनि पुंहिंजो पाणहीं, फाही ॻल पाई,",
            "कालु न ॾिसनि कंध ते, वरी वाझाई,",
            "विया सभु विञाई, हीरो जनमु हथिनि मों।",
        ],
        "lines_roman": [
            "bhoɠini bhulāī, chaɗiyā jīa jahāna jā,",
            "pavani puṁhiṁjo pāṇahīṁ, phāhī ɠala pāī,",
            "kālu na ɗisani kaṁdha te, varī vājhāī,",
            "viyā sabhu viñāī, hīro janamu hathini moṁ.",
        ],
        "hi": [
            "भोगों ने जगत के जीवों को भुलाकर राह से भटका दिया,",
            "वे अपने ही हाथों अपने गले में फंदा डालकर गिर पड़ते हैं,",
            "पीछे कंधे पर बैठे काल को नहीं देखते और मुड़-मुड़कर प्रतीक्षा ही करते रहते हैं—",
            "इस तरह यह हीरा जैसा मानव-जन्म उनके हाथों से निकलकर खो जाता है!",
        ],
        "en": [
            "Pleasures led the world's souls gently off the trail,",
            "Dropping the noose right round their own necks by hand;",
            "Never glancing at Death on their shoulder while staring back waiting—",
            "Until this diamond birth slips cleanly through their fingers.",
        ],
        "poetic_hi": (
            "भोगों ने जग के जीवों को खूब भरमाया,\n"
            "खुद अपने गले फंदा डाल गिरा दिया;\n"
            "कंधे का काल न देख राह तकते रह गए—\n"
            "हीरा जैसा जनम हाथों से यूँ ही खो दिया!"
        ),
        "poetic_en": (
            "Pleasures charmed the crowd away right off the quiet track,\n"
            "Looping tight the snare themselves across each careless back.\n"
            "Blind to Death right overhead while waiting for tomorrow—\n"
            "Dropping the diamond birth straight through their palms in sorrow."
        ),
        "explanation_hi": "'हीरो जनमु हथिनि मों'—हीरा गिरता है तो कोई शोर नहीं करता; हमारी उदासीनता उसे चुपचाप फिसला देती है।",
        "explanation_en": "A diamond drops silently when fingers stay distracted waiting on tomorrow.",
    },
    {
        "uid": "saami_agyani_be_046",
        "sloka_num": 101,
        "orig_sloka_num": 46,
        "sub_section": "Agyani (Be)",
        "book_page": 139,
        "pdf_page": 154,
        "variants_note": "fn.1 सूखमु = आत्मा; fn.2 असथूलु = जड़-बदन; fn.3 मश्ग़ूलु = व्यस्त",
        "lines_dev": [
            "सूखमु थी असथूलु, पवे भव सागर में,",
            "जनमे मरे रोए हसे, करे सभु मश्ग़ूलु,",
            "ॾिनाईं उदासु थी, मोटे पुंहिंजो मूलु,",
            "छॾी तमअ नन तूलु, सामाणो सामी चए।",
        ],
        "lines_roman": [
            "sūkhamu thī asathūlu, pave bhava sāgara meṁ,",
            "janame mare roe hase, kare sabhu maśaġūlu,",
            "ɗināīṁ udāsu thī, moṭe puṁhiṁjo mūlu,",
            "chaɗī tamaa nana tūlu, sāmāṇo sāmī cae.",
        ],
        "hi": [
            "सूक्ष्म आत्मा स्थूल शरीर का रूप धरकर भवसागर में उतर पड़ता है,",
            "जन्मता-मरता, रोता-हँसता हुआ हर काम में व्यस्त हो जाता है,",
            "पर जब वह उदास-विरक्त होकर अपनी मूल सत्ता की ओर लौटता है—",
            "तो, सामी कहते हैं, लालच और फैलाव छोड़कर सहज समा जाता है!",
        ],
        "en": [
            "Subtle spirit steps inside gross flesh across the world-sea,",
            "Born and dying, laughing, weeping, busy everywhere;",
            "Yet growing quiet and homesick, it turns back to its Root—",
            "Dropping greed and clutter, says Saami, settling peacefully home.",
        ],
        "poetic_hi": (
            "सूक्ष्म आतम स्थूल बन भवसागर उतर पड़ा,\n"
            "जनम-मरण रोना-हँसना सब में व्यस्त पड़ा;\n"
            "विरक्त हो जब लौट चला अपने मूल की ओर—\n"
            "लालच-जंजाल छोड़ सामी सहज समा पड़ा!"
        ),
        "poetic_en": (
            "Subtle consciousness wears clay across the surging main,\n"
            "Laughing, weeping, bustling through bright pleasure and brief pain.\n"
            "Growing quiet, turning homeward toward its primal Root—\n"
            "Dropping greed and clamor, resting still and resolute."
        ),
        "explanation_hi": "कितना दार्शनिक संक्षेप! सामी की ही टिप्पणी स्पष्ट करती है: 'सूखमु' = आत्मा, 'असथूलु' = जड़ देह। जड़ में व्यस्त जीव मूल को लौटकर ही शांत होता है।",
        "explanation_en": "From subtle spirit into gross busyness, then back quietly to its Root—that entire arc sits inside four crisp lines.",
    },
    {
        "uid": "saami_agyani_be_047",
        "sloka_num": 102,
        "orig_sloka_num": 47,
        "sub_section": "Agyani (Be)",
        "book_page": 139,
        "pdf_page": 154,
        "variants_note": "ICONIC dream-slave-emperor sloka! fn.4 महतामु = मातम/दुख",
        "lines_dev": [
            "सपने मंझि ग़ुलामु, सपने शाह अमीरु थियो,",
            "सपने में मोजां करे, सपने में महतामु,",
            "सपने नाना कामना, सपने में निहकामु,",
            "अख खुली आरामु, सुते ॾिनो सामी चए।",
        ],
        "lines_roman": [
            "sapane maṁjhi ġulāmu, sapane śāha amīru thiyo,",
            "sapane meṁ mojāṁ kare, sapane meṁ mahatāmu,",
            "sapane nānā kāmanā, sapane meṁ nihakāmu,",
            "akha khulī ārāmu, sute ɗino sāmī cae.",
        ],
        "hi": [
            "सपने में कोई ग़ुलाम बन जाता है तो सपने में ही कोई बादशाह-अमीर!",
            "सपने में ही वह ऐश-मौज करता है और सपने में ही मातम मनाता है,",
            "सपने में ही नाना कामनाएँ जगती हैं और सपने में ही वैराग्य-निष्कामता,",
            "सामी कहते हैं, आँख खुलते ही वहाँ वहीं लेटे-लेटे परम शांति मिल गई!",
        ],
        "en": [
            "In a dream one plays a slave; in a dream, an emperor rich!",
            "In a dream he throws a feast; in a dream he mourns in grief;",
            "In a dream rise countless cravings—and even non-desire;",
            "The instant the eye opens, says Saami, peace waits right where he slept!",
        ],
        "poetic_hi": (
            "सपने में कोई दास बने, सपने में शाह-अमीर,\n"
            "सपने में मौज करे और सपने में बहाए नीर;\n"
            "सपने में सौ कामना, सपने में निष्काम भी—\n"
            "आँख खुलते ही सामी लेटे मिले आराम भी!"
        ),
        "poetic_en": (
            "Dreaming turns one man a slave, another king of gold,\n"
            "Dreaming laughs through banquets, then sits weeping dark and cold.\n"
            "Dreaming spins desire's fire and dream-renunciation too—\n"
            "Blink once awake: pure rest lies right where sleep passed through!"
        ),
        "explanation_hi": "'अख खुली आरामु'—सपने में न केवल भोग बल्कि निष्काम बनने का अहंकार भी सपने का ही हिस्सा है! जागना ही एकमात्र वास्तविक विश्राम है।",
        "explanation_en": "Even dreaming of renunciation belongs to the dream; waking right here reveals peace untouched all along.",
    },
    {
        "uid": "saami_agyani_be_048",
        "sloka_num": 103,
        "orig_sloka_num": 48,
        "sub_section": "Agyani (Be)",
        "book_page": 139,
        "pdf_page": 154,
        "variants_note": "fn.5-6 इच्छा आधीन = परवश; fn.7 मलीन = पलीत; fn.8 परबीन = होशियार; fn.9 मीन = मछली",
        "lines_dev": [
            "इच्छा किया आधीन, सामी जीअ जहान जा,",
            "पवनि भव सागर में, सदा मीत मलीन,",
            "परचा रहनि पीअ सां, के परेमी परबीन,",
            "जीअं जल कों मीन, पलकु परांहो न थिए।",
        ],
        "lines_roman": [
            "icchā kiyā ādhīna, sāmī jīa jahāna jā,",
            "pavani bhava sāgara meṁ, sadā mīta malīna,",
            "paracā rahani pīa sāṁ, ke paremī parabīna,",
            "jīaṁ jala koṁ mīna, palaku parāṁho na thie.",
        ],
        "hi": [
            "इच्छाओं ने, सामी कहते हैं, जगत के जीवों को अपना ग़ुलाम बना लिया,",
            "सदा मलिन और अशुद्ध मन के साथ वे भवसागर में गिरते रहते हैं,",
            "जबकि कुछ कुशल प्रेमी सदा अपने प्रियतम से घुले-मिले रहते हैं—",
            "जैसे मछली पानी से एक पल को भी अलग नहीं रह पाती!",
        ],
        "en": [
            "Desire reduced every worldly soul to a helpless captive, says Saami,",
            "Falling forever through the sea with minds stained dull;",
            "Meanwhile skilled lovers stay joyfully fused with the Beloved—",
            "Like a fish never straying from water for even one blink!",
        ],
        "poetic_hi": (
            "इच्छा ने सामी जग के जीव आधीन कर लिए,\n"
            "मैले मन सदा भवसागर में गिरते रहे;\n"
            "कुछ चतुर प्रेमी प्रियतम संग घुले-मिले रहते—\n"
            "मछली जल से जैसे पल भर अलग न रहे!"
        ),
        "poetic_en": (
            "Cravings bowed the world's souls down beneath a heavy yoke,\n"
            "Sliding stained into the tide where tangled waves broke.\n"
            "Skilled lovers stay fused softly with the Beloved sweet—\n"
            "Like fish that never leave the lake even one heartbeat."
        ),
        "explanation_hi": "'जीअं जल कों मीन'—प्रेम का सबसे सरल मानक: जैसे मछली जल के बिना जी नहीं सकती, वैसे ही प्रेमी प्रियतम से पल भर अलग नहीं हो पाता।",
        "explanation_en": "Fish and water never practice parting—devotion holds the Beloved just as close every blink.",
    },
    {
        "uid": "saami_agyani_be_049",
        "sloka_num": 104,
        "orig_sloka_num": 49,
        "sub_section": "Agyani (Be)",
        "book_page": 140,
        "pdf_page": 155,
        "variants_note": "seeing oneself vs seeing the Beloved as separate keeps doubt alive in the world-sea",
        "lines_dev": [
            "के जाणाइनि पाणु, परिनि जाणाइनि खे बियो,",
            "सामी तिंहिंखे संत जन, जाणिनि अति अजाणु,",
            "परची करे न पाण खे, नानत कों निरबाणु,",
            "सदा संसे साणु, पवे भव सागर में।",
        ],
        "lines_roman": [
            "ke jāṇāini pāṇu, parini jāṇāini khe biyo,",
            "sāmī tiṁhiṁkhe saṁta jana, jāṇini ati ajāṇu,",
            "paracī kare na pāṇa khe, nānata koṁ nirabāṇu,",
            "sadā saṁse sāṇu, pave bhava sāgara meṁ.",
        ],
        "hi": [
            "कुछ लोग स्वयं को अलग जताते हैं और प्रियतम को कोई दूसरा मानते हैं,",
            "सामी कहते हैं, सच्चे संतजन ऐसे को अत्यंत अज्ञानी समझते हैं,",
            "वह अपने आप से मिलकर द्वैत से परे निर्वाण का अनुभव नहीं कर पाता—",
            "और सदा संदेह के साथ भवसागर में गिरता रहता है।",
        ],
        "en": [
            "Some set themselves apart and treat the Beloved as someone else,",
            "True saints count such souls wholly unknowing, says Saami;",
            "Never making peace indoors to step past twoness into Nirvana—",
            "They drop forever with nagging doubt into the world-sea.",
        ],
        "poetic_hi": (
            "जो खुद को और पिया को अलग-अलग बतलाएं,\n"
            "सामी! संतजन उन्हें भारी अज्ञानी ठहराएं;\n"
            "खुद में न मिल द्वैत से पार निर्वाण न पाए—\n"
            "सदा संदेह संग भवसागर में गिर जाए!"
        ),
        "poetic_en": (
            "All who keep themselves apart and call the Beloved 'other,'\n"
            "Saints call utterly unknowing—even a learned brother.\n"
            "Missing inward peace beyond duality's wide floor—\n"
            "They tumble down with doubt across the tossing ocean shore."
        ),
        "explanation_hi": "'परिनि जाणाइनि खे बियो'—परमात्मा को 'दूसरा' मानना ही अद्वैत में सबसे बड़ी अज्ञानता है।",
        "explanation_en": "Treating the Beloved as an outsider keeps doubt breathing inside every prayer.",
    },
    {
        "uid": "saami_agyani_be_050",
        "sloka_num": 105,
        "orig_sloka_num": 50,
        "sub_section": "Agyani (Be)",
        "book_page": 140,
        "pdf_page": 155,
        "variants_note": "fear of gossip ('लोक लजा') traps frauds while truthful ones stay glad in Divine Will ('रज़ा')",
        "lines_dev": [
            "लंघी लोक लजा, कूड़ा सघनि कीनकी,",
            "जनमे मरे जम जी, सहनि नितु सज़ा,",
            "सचा रहनि सामी चए, राज़ी मंझि रज़ा,",
            "मिली कनि मज़ा, सुत सिध सरूप सां।",
        ],
        "lines_roman": [
            "laṁghī loka lajā, kūṛā saghani kīnakī,",
            "janame mare jama jī, sahani nitu sazā,",
            "sacā rahani sāmī cae, rāzī maṁjhi razā,",
            "milī kani mazā, suta sidha sarūpa sāṁ.",
        ],
        "hi": [
            "झूठे लोग लोक-लाज की सीमा कभी लाँघ नहीं पाते,",
            "जन्म-मरण में पड़कर वे रोज़ यम की सज़ा झेलते रहते हैं,",
            "सामी कहते हैं, जबकि सच्चे जन प्रभु की रज़ा में सदा प्रसन्न रहते हैं—",
            "और शुद्ध सिद्ध स्वरूप से मिलकर अखंड आनंद लूटते हैं!",
        ],
        "en": [
            "Hollow seekers can never step beyond social shame and gossip,",
            "Born and dying endlessly, paying Yama's daily fine;",
            "Truthful hearts stay happy inside God's will, says Saami—",
            "Tasting lasting joy united with pure, perfected Being.",
        ],
        "poetic_hi": (
            "झूठे लोग लोक-लाज कभी न लाँघ पाए,\n"
            "जनम-मरण में यम की सज़ा रोज़ सहते जाए;\n"
            "सच्चे जन सामी रज़ा में राज़ी रहते हैं—\n"
            "शुद्ध रूप से मिल अखंड आनंद मनाते हैं!"
        ),
        "poetic_en": (
            "Hollow seekers never dare cross public gossip's line,\n"
            "Born and dying every round under Yama's steady fine.\n"
            "Truthful souls stay joyful deep inside the Divine Will—\n"
            "Savoring pure Being bright where restless talk grows still."
        ),
        "explanation_hi": "'लंघी लोक लजा'—आध्यात्मिक साहस की पहली परीक्षा यही है कि 'लोग क्या कहेंगे' से पार जाया जाए।",
        "explanation_en": "Stepping past 'what will people say' opens the gate to joy inside the Divine Will.",
    },
    {
        "uid": "saami_agyani_be_051",
        "sloka_num": 106,
        "orig_sloka_num": 51,
        "sub_section": "Agyani (Be)",
        "book_page": 140,
        "pdf_page": 155,
        "variants_note": "peeling the veil ('पटु परदो लाही') to see the Complete Beloved",
        "lines_dev": [
            "अंधनि खे आहे, अंधेरी अखिनि में,",
            "पवनि पांहिंजो पाणहीं, कंधिनि में काही,",
            "सामी सुजाॻनि खे, फुरणो न फाही,",
            "पटु परदो लाही, पूरनु ॾिसनि पीअ खे।",
        ],
        "lines_roman": [
            "aṁdhani khe āhe, aṁdherī akhini meṁ,",
            "pavani pāṁhiṁjo pāṇahīṁ, kaṁdhini meṁ kāhī,",
            "sāmī sujāɠani khe, phuraṇo na phāhī,",
            "paṭu parado lāhī, pūranu ɗisani pīa khe.",
        ],
        "hi": [
            "अंधों को तो अपनी ही आँखों के भीतर अँधेरा छाया रहता है,",
            "वे अपने ही हाथों खाई-कगारों में कूदते-गिरते जाते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जन को किसी विचार-लहर का फंदा नहीं बँधता—",
            "वे परदा उतार फेंककर पूर्ण प्रियतम का साक्षात् दर्शन करते हैं!",
        ],
        "en": [
            "Blind souls carry darkness right inside their own eyes,",
            "Plunging straight off pit edges all by themselves;",
            "Yet awakened ones catch zero snare from fleeting thoughts, says Saami—",
            "Lifting the curtain clean off to see the Complete Beloved.",
        ],
        "poetic_hi": (
            "अंधों की तो अपनी आँखों में ही अँधेरा है,\n"
            "खुद ही वे खाई-कगारों में गिरते चले जाते;\n"
            "जागृत जनों को सामी विचार का फंदा न लगे—\n"
            "परदा हटा पूर्ण प्रियतम को प्रत्यक्ष देखते!"
        ),
        "poetic_en": (
            "Darkness hides nowhere else—it sits behind blind eyes,\n"
            "Driving careless runners straight off cliffs to cries.\n"
            "No stray thought can snare the awake, says Saami, calm and free—\n"
            "Tossing the curtain off to see the Beloved wholly."
        ),
        "explanation_hi": "'अंधेरी अखिनि में'—बाहर सूरज चमकता हो तो भी आँखों के भीतर का अँधेरा सब ढक देता है; परदा हटते ही पूर्ण पिया दिखता है।",
        "explanation_en": "Sunlight fills the sky; only a thin curtain behind the eyes keeps the Beloved unseen.",
    },
    {
        "uid": "saami_agyani_be_052",
        "sloka_num": 107,
        "orig_sloka_num": 52,
        "sub_section": "Agyani (Be)",
        "book_page": 141,
        "pdf_page": 156,
        "variants_note": "erasing grief & anger ('ॾुखु ॾमरु') upon reaching home",
        "lines_dev": [
            "पुरलख परमेसरु, अंधा ॾिसनि कीनकी,",
            "हथिनि करम धरम में, कलपी नितु ठकरु,",
            "सुजाॻनि सही कियो, परची पुंहिंजो घरु,",
            "मेटी ॾुखु ॾमरु, सीतलु थिया सामी चए।",
        ],
        "lines_roman": [
            "puralakha paramesaru, aṁdhā ɗisani kīnakī,",
            "hathini karama dharama meṁ, kalapī nitu ṭhakaru,",
            "sujāɠani sahī kiyo, paracī puṁhiṁjo gharu,",
            "meṭī ɗukhu ɗamaru, sītalu thiyā sāmī cae.",
        ],
        "hi": [
            "सर्वव्यापी परमेश्वर को अंधे लोग बिल्कुल नहीं देखते,",
            "वे कर्मकांड में उलझकर रोज़ अपने लिए झूठी ठोकरें गढ़ते रहते हैं,",
            "पर जागृत जनों ने अपने घर की पहचान कर सत्य को सिद्ध कर लिया—",
            "और दुख व क्रोध मिटाकर, सामी कहते हैं, वे परम शीतल हो गए!",
        ],
        "en": [
            "Blind eyes never see the boundless Lord plain before them,",
            "Fashioning daily stumbles inside ritual chores;",
            "Yet awakened ones verified truth right inside their own home—",
            "Erasing grief and anger, says Saami, growing serenely cool.",
        ],
        "poetic_hi": (
            "सर्वव्यापी प्रभु को अंधे कभी देख न पाते,\n"
            "कर्मों में उलझ नित झूठी ठोकर गढ़ लेते;\n"
            "जागृत जनों ने निज घर जान सच सिद्ध किया—\n"
            "दुख और क्रोध मिटा सामी शीतल हो गए!"
        ),
        "poetic_en": (
            "Blind crowds overlook the Lord shining all around,\n"
            "Tripping over rituals they stacked upon the ground.\n"
            "Waking souls discovered truth safely in their hall—\n"
            "Wiping grief and fury out to stay cool past it all."
        ),
        "explanation_hi": "'मेटी ॾुखु ॾमरु'—सच्चा घर मिल जाने का पहला चिह्न यह है कि दुख और क्रोध दोनों शांत शीतलता में बदल जाते हैं।",
        "explanation_en": "Finding your own true house shows itself immediately when anger and sorrow both turn cool.",
    },
    {
        "uid": "saami_agyani_be_053",
        "sloka_num": 108,
        "orig_sloka_num": 53,
        "sub_section": "Agyani (Be)",
        "book_page": 141,
        "pdf_page": 156,
        "variants_note": "drowning in heavy clamor ('किचताणु') vs wise abiding ever in Nirvana",
        "lines_dev": [
            "पवनि पांहिंजो पाण, अंधा जीअ अॻियान में,",
            "गोता खाअनि ग़ैब जा, करे किचताणु,",
            "माणिनि सुखु सरूप जो, सुजाॻा सुजाणु,",
            "सदाईं निरबाणु, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "pavani pāṁhiṁjo pāṇa, aṁdhā jīa aɠiyāna meṁ,",
            "gotā khāani ġaiba jā, kare kicatāṇu,",
            "māṇini sukhu sarūpa jo, sujāɠā sujāṇu,",
            "sadāīṁ nirabāṇu, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "अंधे जीव अज्ञान के बीच स्वयं अपने आप को धकेल देते हैं,",
            "व्यर्थ खींचतान और कोलाहल करके वे अनदेखे गर्त में गोते खाते रहते हैं,",
            "जबकि जागृत और समझदार जन अपने स्वरूप का आनंद भोगते हैं—",
            "और, सामी कहते हैं, सदा निर्वाणमय शांत समता में टिके रहते हैं।",
        ],
        "en": [
            "Blind souls shove themselves headfirst into ignorance,",
            "Plunging blindly through deep hollows amid exhausting tug-of-war;",
            "Meanwhile the wide-awake savor the joy of true Being—",
            "Forever in Nirvana, says Saami, resting in calm poise.",
        ],
        "poetic_hi": (
            "अंधे जीव खुद ही अज्ञान में गिर पड़ते हैं,\n"
            "खींचतान में गहरे गर्त गोते खाते रहते हैं;\n"
            "जागृत सुजान तो निज रूप का सुख पाते—\n"
            "सदा निर्वाणमय सामी समता में जीते हैं!"
        ),
        "poetic_en": (
            "Blind beings tip themselves straight down into thick night,\n"
            "Gulping waves in endless tug-of-war without light.\n"
            "Wide-awake knowers taste true Being calm and whole—\n"
            "Ever in Nirvana, resting serene in soul."
        ),
        "explanation_hi": "'करे किचताणु'—झंझट और खींचतान की थकान में ही जीवन बीत जाता है; जागृत जन शांत निर्वाण में बसते हैं।",
        "explanation_en": "Exhausting tug-of-war spends years inside dark water; awareness opens immediate stillness.",
    },
    {
        "uid": "saami_agyani_be_054",
        "sloka_num": 109,
        "orig_sloka_num": 54,
        "sub_section": "Agyani (Be)",
        "book_page": 141,
        "pdf_page": 156,
        "variants_note": "fn.1 सुजाॻो = उजरो/साफ़; knowing the Complete Beloved both inside and out",
        "lines_dev": [
            "अंधा अंधु ग़ुबारु, ॾिसनि मति मशाल री,",
            "पवनि भव सागर में, करनि कीन क़रारु,",
            "सामी सुजाॻनि जो, सुजाॻो वहवारु,",
            "अंदर बाहिर यारु, पूरनु जाणनि पांहिंजो।",
        ],
        "lines_roman": [
            "aṁdhā aṁdhu ġubāru, ɗisani mati maśāla rī,",
            "pavani bhava sāgara meṁ, karani kīna qarāru,",
            "sāmī sujāɠani jo, sujāɠo vahavāru,",
            "aṁdara bāhira yāru, pūranu jāṇani pāṁhiṁjo.",
        ],
        "hi": [
            "विवेक-बुद्धि की मशाल के बिना अंधे लोगों को चारों ओर धूल और अंधकार ही दिखता है,",
            "भवसागर में गिरकर वे ज़रा भी स्थिरता और चैन नहीं पा पाते,",
            "सामी कहते हैं, जबकि जाग्रत जनों का आचरण उजला और स्पष्ट होता है—",
            "वे भीतर और बाहर सर्वत्र अपने ही पूर्ण यार-प्रियतम को पहचानते हैं!",
        ],
        "en": [
            "Without the torch of discernment, blind eyes see only swirling dust,",
            "Tumbling through the world-sea unable to find quiet steadiness;",
            "Yet awakened souls walk bright and transparent, says Saami—",
            "Knowing their own Complete Beloved both inside and out.",
        ],
        "poetic_hi": (
            "बिन मति की मशाल अंधों को बस धूल-धुआँ दिखे,\n"
            "भवसागर में गिरकर कभी चैन-क़रार न मिले;\n"
            "जागृत जनों का सामी उजला व्यवहार रहता—\n"
            "भीतर-बाहर एक ही पूर्ण यार पहचाना रहता!"
        ),
        "poetic_en": (
            "With no torch of insight, blind eyes catch only choking haze,\n"
            "Tossing in the ocean void of calm across their days.\n"
            "Awake ones carry spotless conduct bright and clean—\n"
            "Knowing the Complete Friend indoors and out serene."
        ),
        "explanation_hi": "'मति मशाल री'—जब विवेक की मशाल हाथ में आती है तो धूल छँट जाती है और भीतर-बाहर वही पूर्ण यार दिखने लगता है।",
        "explanation_en": "Lift the torch of discernment: swirling dust settles and the Complete Friend shines inside and out.",
    },
]
