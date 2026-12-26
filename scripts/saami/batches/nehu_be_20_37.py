#!/usr/bin/env python3
"""Batch 5.9k: Nehu / Nehi (Be) #20-37 (san_0570.pdf pp.641-647, book pp.132-138, Part 2).

Includes Shunya Samadhi (#23), Begampura (#33), and Gopal's honey-flute finale (#36-37).
Closes Chapter 17 'nehu' COMPLETE at 99 verified slokas!
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "nehu"
CHAPTER_UID = "saami_ang_17_nehu"

CHAPTER_META_OVERRIDE: dict = {
    "title": "नेहु / नेही (Nehu — The Loving One)",
    "theme": "सच्चे प्रेमी (नेही), नेह की लंगोटी-समता सोटी, शून्य समाधि, बेगमपुरा और गोपाल-मुरली के 99 प्रमाणित श्लोक।",
    "theme_en": "99 authenticated slokas on the true lover (Nehi), love's loincloth & staff of equanimity, Shunya Samadhi, Begampura, and Gopal's flute.",
    "source_ref": "san_0570 Part 2 (book pp.105-138, PDF pp.614-647): Nehi (Alif) #1-62 & Nehi (Be) #1-37",
    "commentary": (
        "Complete Nehi chapter from san_0570 Part 2 (pp.614-647): 62 proofed Alif slokas and 37 proofed Be slokas "
        "(99 total). Highlights include Nagas/Naths bowing to love (Alif #24), the 6-sloka loincloth-and-staff suite "
        "singing Raga Jhinjhoti (Be #7-12), Shunya Samadhi (Be #23), Begampura (Be #33), and Gopal's flute (Be #36-37)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_nehu_be_020",
        "sloka_num": 82,
        "orig_sloka_num": 20,
        "sub_section": "Nehu (Be)",
        "book_page": 132,
        "pdf_page": 641,
        "variants_note": "Part 2 Nehu (Be) #20; burning bonfire of love",
        "lines_dev": [
            "नेही नितु मरे, बस कारण पिरिन जी,",
            "रोए रतु अखिन मूं, सुदकी सद करे,",
            "अठई पहर अंदर में, महब्बत मचु बरे,",
            "सामी तॾी ठरे, जॾी वसे मेघु महर जो।",
        ],
        "lines_roman": [
            "nehī nitu mare, basa kāraṇa pirina jī,",
            "roe ratu akhina mūṁ, sudakī sada kare,",
            "aṭhaī pahara aṁdara meṁ, mahabbata macu bare,",
            "sāmī taɗī ṭhare, jaɗī vase meghu mahara jo.",
        ],
        "hi": [
            "नेही नित्य केवल अपने प्रियतम के लिए जीते-जी मिटता रहता है;",
            "सिसक-सिसककर पुकारते हुए आँखों से खून के आँसू बहाता है।",
            "आठों पहर उसके भीतर प्रेम की धधकती अलाव जलती रहती है—",
            "सामी कहते हैं, वह तभी शीतल होगा जब कृपा का बादल आकर बरसेगा!",
        ],
        "en": [
            "Daily the lover dies to ego purely for the Beloved,",
            "Sobbing cries as crimson tears run down the cheek.",
            "All eight watches love's bonfire roars deep inside—",
            "Cooling only, says Saami, when mercy's raincloud pours!",
        ],
        "poetic_hi": (
            "नेही नित मरे केवल प्रीतम की आस में,\n"
            "रोए रत सिसक के हर एक साँस में;\n"
            "आठों पहर भीतर धधके महब्बत-अलाव—\n"
            "सामी तब ठरे जब बरसे मेहर-मेघ भाव।"
        ),
        "poetic_en": (
            "Every single day the lover sheds pride for the Friend,\n"
            "Crimson sobs ring steadily where quiet hours bend.\n"
            "All eight watches love's bright bonfire blazes inside the breast—\n"
            "Only mercy's monsoon shower cools that flame to rest."
        ),
        "explanation_hi": "'महब्बत मचु' और 'मेघु महर जो'—प्रेम की अलाव को केवल कृपा की बारिश ही शीतल करती है।",
        "explanation_en": "Only rainclouds of mercy know how to cool love's roaring bonfire.",
    },
    {
        "uid": "saami_nehu_be_021",
        "sloka_num": 83,
        "orig_sloka_num": 21,
        "sub_section": "Nehu (Be)",
        "book_page": 132,
        "pdf_page": 641,
        "variants_note": "fn.1 बे-दया/दया बिना; Part 2 Nehu (Be) #21",
        "lines_dev": [
            "नेही निमाटो, न माणु रखे मन में,",
            "जंहिंखे संगु साधूअ जो, भली भति भाणो,",
            "परची लधाईं पांहिंजो, प्रीतम पुराणो,",
            "सामी पीतो नाणो, आहे जंहिंजे आसरे।",
        ],
        "lines_roman": [
            "nehī nimāṭo, na māṇu rakhe mana meṁ,",
            "jaṁhiṁkhe saṁgu sādhūa jo, bhalī bhati bhāṇo,",
            "paracī ladhāīṁ pāṁhiṁjo, prītama purāṇo,",
            "sāmī pīto nāṇo, āhe jaṁhiṁje āsare.",
        ],
        "hi": [
            "विनम्र नेही मन में तनिक भी मान-अभिमान नहीं रखता;",
            "उसे साधु-संग का साथ सबसे भला और प्रिय लगता है।",
            "रीझकर उसने अपना सनातन प्रियतम फिर पा लिया—",
            "सामी कहते हैं, उसी के आसरे उसने अमूल्य धन (नाम) कमा लिया!",
        ],
        "en": [
            "Humility holds zero vanity inside the lover's breast;",
            "Good company feels warmest and dearest of all.",
            "Gladly finding again the Ancient Beloved—",
            "On that sole anchor, says Saami, they pocketed priceless wealth!",
        ],
        "poetic_hi": (
            "दीन नेही मन में न रखे ज़रा गुमान,\n"
            "साध-संग उसे भाया सबसे भला स्थान;\n"
            "रीझ पाया अपना प्रीतम पुराना मीत—\n"
            "सामी उसी आसरे मिली अमोल जीत।"
        ),
        "poetic_en": (
            "Meek hearts sweep every sliver of pride outside the sill,\n"
            "Preferring saints' warm circle to any gilded hill.\n"
            "Rejoining happily their oldest, constant Friend—\n"
            "Safe on that steady anchor with treasure past all end."
        ),
        "explanation_hi": "साधु-संग से ही पुराने प्रियतम की पहचान ताज़ा होती है।",
        "explanation_en": "Good company keeps memories of the Ancient Friend crisp and close.",
    },
    {
        "uid": "saami_nehu_be_022",
        "sloka_num": 84,
        "orig_sloka_num": 22,
        "sub_section": "Nehu (Be)",
        "book_page": 133,
        "pdf_page": 642,
        "variants_note": "Part 2 Nehu (Be) #22",
        "lines_dev": [
            "नेही निमाटो, रोए रतु अखिन मूं,",
            "सज्जण तुंहींजी सिक कियो, सुकाई साटो,",
            "सामी सदाई रहे, वस रे विकाणो,",
            "परची करि पाणो, अची महर मुंहीं ते।",
        ],
        "lines_roman": [
            "nehī nimāṭo, roe ratu akhina mūṁ,",
            "sajjaṇa tuṁhīṁjī sika kiyo, sukāī sāṭo,",
            "sāmī sadāī rahe, vasa re vikāṇo,",
            "paracī kari pāṇo, acī mahara muṁhī te.",
        ],
        "hi": [
            "विनम्र नेही अपनी आँखों से खून के आँसू बहाता है;",
            "हे साजन! तेरी तड़प ने मेरे तन को सूखकर काँटा बना दिया।",
            "सामी कहते हैं, वह सदा किसी वश के बिना ही तेरे हाथों बिका रहता है—",
            "अब रीझकर स्वयं पधार और मुझ पर अपनी मेहर बरसा दे!",
        ],
        "en": [
            "Humbly the lover weeps tears red with yearning;",
            "Longing for You wore this body dry as a reed, Beloved.",
            "Standing yielded wholly into Your hands, says Saami—",
            "Turn kindly now and shower mercy upon me!",
        ],
        "poetic_hi": (
            "दीन नेही रोए रत भरी अखियों धार,\n"
            "तेरी सिक ने सुखा दिया तन मेरे दिलदार;\n"
            "सामी सदा बिका रहा बिना किसी भी ज़ोर—\n"
            "रीझ आ मेहर कर दे मेरी भी इस ओर!"
        ),
        "poetic_en": (
            "Meekly the lover lets crimson tears fall free,\n"
            "Longing dried this clay frame thin waiting faithfully.\n"
            "Already handed cleanly over without a fight—\n"
            "Smile warmly now and pour soft mercy on my sight."
        ),
        "explanation_hi": "बिना किसी शर्त के बिके रहने वाला सेवक बस मेहर की एक बूँद माँगता है।",
        "explanation_en": "An unconditional servant bargains for nothing—just one soft drop of grace.",
    },
    {
        "uid": "saami_nehu_be_023",
        "sloka_num": 85,
        "orig_sloka_num": 23,
        "sub_section": "Nehu (Be)",
        "book_page": 133,
        "pdf_page": 642,
        "variants_note": "ICONIC SHUNYA SAMADHI SLOKA! fn.1 सूरज; fn.2 निर्गुण अवस्था; fn.3 जीव का ब्रह्म में लीन होना; fn.4 अथाह",
        "lines_dev": [
            "नेही निरअभिमानु, करे कान कलिपना,",
            "ॾिठो जंहिं अखिन सां, अलती अनीथ भानु,",
            "आहे जंहिंजे आसरे, सुन्न समाधि अथाहु,",
            "सदाई निरबाणु, सामी रहे सियाउ में।",
        ],
        "lines_roman": [
            "nehī niraabhimānu, kare kāna kalipanā,",
            "ɗiṭho jaṁhiṁ akhina sāṁ, alatī anītha bhānu,",
            "āhe jaṁhiṁje āsare, sunna samādhi athāhu,",
            "sadāī nirabāṇu, sāmī rahe siyāu meṁ.",
        ],
        "hi": [
            "निरभिमानी नेही मन में कोई भी झूठी कल्पना नहीं रचता;",
            "दृष्टि उलटकर उसने अपनी आँखों से उस असीम आत्म-सूर्य (भानु) को देख लिया।",
            "उसी के सहारे उसे अथाह 'शून्य समाधि' (निर्गुण लीनता) प्राप्त हो गई—",
            "और सामी कहते हैं, सदा मुक्त होकर वह शीतल शांति में बसता है!",
        ],
        "en": [
            "The humble lover weaves zero fantasy inside the mind;",
            "Reversing gaze, they saw the boundless Sun right with open eyes.",
            "Resting on that anchor opens bottomless Shunya Samadhi—",
            "Living liberated forever in cool calm, says Saami!",
        ],
        "poetic_hi": (
            "निरअभिमान नेही करे कल्पना न कोय,\n"
            "उलट आँख देखा अनीथ भानु जो सोय;\n"
            "उसी के आसरे पा ली सुन्न-समाधि अथाह—\n"
            "सदा निरबाण सामी शीतल छाँव-राह।"
        ),
        "poetic_en": (
            "Humility weaves zero daydreams behind the brow,\n"
            "Reversing sight to face the boundless Sun right now.\n"
            "Resting there unlocks Shunya Samadhi past all floor—\n"
            "Forever free and cool inside calm peace's door."
        ),
        "explanation_hi": "सामी की टिप्पणी स्पष्ट करती है: 'सुन्न' वह निर्गुण अवस्था है जहाँ कुछ न हो, और 'समाधि' जीव का ब्रह्म में लीन होना!",
        "explanation_en": "Nagrani's gloss clarifies Saami's exact term: 'sunna' is attribute-free stillness; 'samadhi' is total absorption.",
    },
    {
        "uid": "saami_nehu_be_024",
        "sloka_num": 86,
        "orig_sloka_num": 24,
        "sub_section": "Nehu (Be)",
        "book_page": 133,
        "pdf_page": 642,
        "variants_note": "Part 2 Nehu (Be) #24",
        "lines_dev": [
            "नेही निमाटो, माणु न रखे मन में,",
            "सेवा साधनि जी करे, परची सभु भाणो,",
            "सदा रहे सामी चए, वेदि सां विकाणो,",
            "प्रीतम पुराणो, लही लालु गुलालु थियो।",
        ],
        "lines_roman": [
            "nehī nimāṭo, māṇu na rakhe mana meṁ,",
            "sevā sādhani jī kare, paracī sabhu bhāṇo,",
            "sadā rahe sāmī cae, vedi sāṁ vikāṇo,",
            "prītama purāṇo, lahī lālu gulālu thiyo.",
        ],
        "hi": [
            "विनम्र नेही अपने मन में अभिमान नहीं आने देता;",
            "संतों की सेवा कर वह प्रभु की हर रज़ा को प्रसन्नता से स्वीकारता है।",
            "सामी कहते हैं, वह सदा विवेक-वेद के हाथों बिका रहता है—",
            "और अपने सनातन प्रियतम को पाकर लाल-गुलाल (माणिक) बन जाता है!",
        ],
        "en": [
            "Humility guards the lover's mind from vanity,",
            "Serving saints and greeting Divine will warmly.",
            "Always yielded to clear wisdom, says Saami—",
            "Rediscovering the Ancient Beloved, they blaze as a ruby!",
        ],
        "poetic_hi": (
            "दीन नेही मन में न धरे अभिमान,\n"
            "संत-सेवा कर भाणा रीझ करे सम्मान;\n"
            "वेद हाथ सामी सदा रहा विकाणा—\n"
            "प्रीतम पुराना पा लाल-गुलाल चमकाणा।"
        ),
        "poetic_en": (
            "Humility blocks pride outside the quiet gate,\n"
            "Serving saints and smiling warmly back at fate.\n"
            "Sold straight to clear wisdom, says Saami, light and sure—\n"
            "Finding the Ancient Friend turns common grit ruby-pure."
        ),
        "explanation_hi": "सेवा, रज़ा की स्वीकृति और विवेक—इन तीनों से साधक अनमोल माणिक बन जाता है।",
        "explanation_en": "Service, acceptance, and clear inquiry turn ordinary clay crimson.",
    },
    {
        "uid": "saami_nehu_be_025",
        "sloka_num": 87,
        "orig_sloka_num": 25,
        "sub_section": "Nehu (Be)",
        "book_page": 134,
        "pdf_page": 643,
        "variants_note": "fn.1 सराह/आवाज़ (clear/pure); fn.2 जेहड़ो (like)",
        "lines_dev": [
            "नेही निह-इच्छा, कोड़न में को हिकड़ो,",
            "जंहिं जागी वारियो जम जो, कलिप कालो खतु,",
            "अंदर बाहर नभ जां, ॾिसी अनीथ ततु,",
            "ॼाणी सभु जगतु, सुपने वति सामी चए।",
        ],
        "lines_roman": [
            "nehī niha-icchā, koṛana meṁ ko hikaṛo,",
            "jaṁhiṁ jāgī vāriyo jama jo, kalipa kālo khatu,",
            "aṁdara bāhara nabha jāṁ, ɗisī anītha tatu,",
            "ñāṇī sabhu jagatu, supane vati sāmī cae.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही नेही इच्छा-रहित (निःइच्छा) होता है,",
            "जिसने जागकर यम और कल्पना के काले खाते को उलट-रद्द कर दिया।",
            "आकाश की तरह अंदर-बाहर वह असीम तत्व को ही देखता है—",
            "और सामी कहते हैं, पूरे संसार को स्वप्न के समान जानता है!",
        ],
        "en": [
            "Scarcely one wish-free lover stands among ten million,",
            "Who woke and struck through Death's black ledger of illusion.",
            "Like sky indoors and out, seeing the boundless Essence—",
            "They read the whole world as passing dream, says Saami!",
        ],
        "poetic_hi": (
            "निःइच्छा नेही करोड़ों में कोइ एक,\n"
            "जाग के काटा यम का काला-कलिप लेख;\n"
            "अंदर-बाहर नभ ज्यों देखे अनीथ तत्त—\n"
            "सपने जैसा जाने सामी सारा जगत।"
        ),
        "poetic_en": (
            "One wish-free lover stands among ten million folk,\n"
            "Crossing out Yama's black ink with one waking stroke.\n"
            "Indoor sky and outdoor sky reflect one boundless Core—\n"
            "Passing dreamwork, says Saami, from ceiling to floor."
        ),
        "explanation_hi": "'कालो खतु'—सारी चिंताएँ और भय उस स्वप्न के खाते में लिखे हैं; जागते ही स्याही उड़ जाती है।",
        "explanation_en": "Death's scary contract is scribbled in dream ink; wake up and it fades clean.",
    },
    {
        "uid": "saami_nehu_be_026",
        "sloka_num": 88,
        "orig_sloka_num": 26,
        "sub_section": "Nehu (Be)",
        "book_page": 134,
        "pdf_page": 643,
        "variants_note": "Part 2 Nehu (Be) #26; Hindu-Muslim unity: 'ek alaah jii'",
        "lines_dev": [
            "नेही निरअभिमानु, कोड़न में को हिकड़ो,",
            "मिली जंहिं महबूब सां, कियो अमरितु पानु,",
            "सुखी थियो सामी चए, पाई पदु निरबाणु,",
            "ॼाणी सभु जहानु, आहे हिक अलाह जी।",
        ],
        "lines_roman": [
            "nehī niraabhimānu, koṛana meṁ ko hikaṛo,",
            "milī jaṁhiṁ mahabūba sāṁ, kiyo amaritu pānu,",
            "sukhī thiyo sāmī cae, pāī padu nirabāṇu,",
            "ñāṇī sabhu jahānu, āhe hika alāha jī.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही निरभिमानी नेही होता है,",
            "जिसने प्रियतम से मिलकर अमृत का पान कर लिया।",
            "निर्वाण-पद पाकर, सामी कहते हैं, वह परम सुखी हो गया—",
            "और पूरे संसार को एक ही अल्लाह (परमात्मा) का रूप जानता है!",
        ],
        "en": [
            "Scarcely one humble lover rises among ten million,",
            "Meeting the Beloved to sip immortal nectar.",
            "Claiming release in peace, says Saami—",
            "They recognize the entire world as belonging to the One Allah!",
        ],
        "poetic_hi": (
            "निरअभिमान नेही करोड़ों में कोइ एक,\n"
            "मिल महबूब से अमृत पिया अलेख;\n"
            "निरबाण पद पा सामी हुआ सदा निहाल—\n"
            "इक अल्लाह का रूप जाने सारा जहान।"
        ),
        "poetic_en": (
            "One ego-free lover stands across ten million peers,\n"
            "Drinking immortal nectar past all passing years.\n"
            "At peace inside release, says Saami, wide and true—\n"
            "Seeing all the world as One Allah gleaming through."
        ),
        "explanation_hi": "'निर्वाण पद' और 'हिक अलाह'—एक ही श्लोक में वेदांत और तौहीद का सहज संगम!",
        "explanation_en": "Sanskrit 'nirvana' and Arabic 'ek Allah' sit comfortably side by side in Saami's voice.",
    },
    {
        "uid": "saami_nehu_be_027",
        "sloka_num": 89,
        "orig_sloka_num": 27,
        "sub_section": "Nehu (Be)",
        "book_page": 134,
        "pdf_page": 643,
        "variants_note": "Part 2 Nehu (Be) #27",
        "lines_dev": [
            "नेही निरबंधु, कंहिंखे बधे कीनकी,",
            "पातो जंहिं परतीति सां, गहिरो गिआन अंजनु,",
            "सामी ॾिसी सरबगति, परमेसरु पूरणु,",
            "ऐनु अभेद भजनु, लूं लूं करे लाल थी।",
        ],
        "lines_roman": [
            "nehī nirabaṁdhu, kaṁhiṁkhe badhe kīnakī,",
            "pāto jaṁhiṁ paratīti sāṁ, gahiro giāna aṁjanu,",
            "sāmī ɗisī sarabagati, paramesaru pūraṇu,",
            "ainu abheda bhajanu, lūṁ lūṁ kare lāla thī.",
        ],
        "hi": [
            "बंधन-मुक्त नेही कहीं भी नहीं बँधता और न किसी को बाँधता है;",
            "भरोसे के साथ उसने ज्ञान का गहरा काजल अपनी आँखों में लगा लिया।",
            "सर्वव्यापी और पूर्ण परमेश्वर को देखकर, सामी कहते हैं,",
            "उसका रोम-रोम माणिक सा लाल होकर अद्वैत भजन करता रहता है!",
        ],
        "en": [
            "The unbound lover refuses every chain and binds no one;",
            "Touching wisdom's deep kohl to the eyes in trust.",
            "Seeing the full, all-pervading Lord everywhere, says Saami—",
            "Every pore glows crimson humming undivided song!",
        ],
        "poetic_hi": (
            "बंधन-मुक्त नेही कहीं बँधे न बाँधे कोय,\n"
            "परतीति से ज्ञान-अंजन आँख लगाया सोय;\n"
            "सरबगति पूरण परमेसर देख सामी हाल—\n"
            "अभेद भजन रोम-रोम करे बन के लाल।"
        ),
        "poetic_en": (
            "Unchained lovers refuse all ropes and tie down nobody,\n"
            "Lining sight with wisdom's kohl in honest constancy.\n"
            "Meeting the Full Lord everywhere, says Saami, bright and free—\n"
            "Every pore glows ruby humming spotless unity."
        ),
        "explanation_hi": "'निरबंधु'—जो खुद आज़ाद है, वह दूसरों के चारों ओर भी नियम की ज़ंजीरें नहीं लपेटता।",
        "explanation_en": "Truly free folk never hand out new handcuffs to the neighbors.",
    },
    {
        "uid": "saami_nehu_be_028",
        "sloka_num": 90,
        "orig_sloka_num": 28,
        "sub_section": "Nehu (Be)",
        "book_page": 135,
        "pdf_page": 644,
        "variants_note": "Part 2 Nehu (Be) #28",
        "lines_dev": [
            "नेही निरासो, पल पल पीए प्रेम रसु,",
            "परची कियो जंहिं पद में, वेदि सचीअ वासो,",
            "सामी कियाईं सरबगति, ख़ालिसु ख़ुलासो,",
            "ॾिसी तमाशो, साखी थी संसार जो।",
        ],
        "lines_roman": [
            "nehī nirāso, pala pala pīe prema rasu,",
            "paracī kiyo jaṁhiṁ pada meṁ, vedi sacīa vāso,",
            "sāmī kiyāīṁ sarabagati, khālisu khulāso,",
            "ɗisī tamāśo, sākhī thī saṁsāra jo.",
        ],
        "hi": [
            "निस्पृह नेही पल-पल प्रेम-रस का पान करता रहता है;",
            "रीझकर उसने सच्चे वेद-पद में अपना आवास बना लिया।",
            "सामी कहते हैं, उसने सर्वव्यापी शुद्ध और निर्मल स्पष्टता प्राप्त कर ली—",
            "और साक्षी बनकर इस संसार का सारा तमाशा शांत देखता है!",
        ],
        "en": [
            "Free of demands, the lover sips love's nectar beat by beat,",
            "Gladly taking residence inside clear inquiry.",
            "Claiming spotless all-pervading clarity, says Saami—",
            "Watching the world's circus calmly as serene Witness!",
        ],
        "poetic_hi": (
            "नेही निरास पल-पल पीए प्रेम की धार,\n"
            "वेद सच्चे के पद में बसा लिया संसार;\n"
            "सामी सरबगति ख़ालिस पाया रूप विशाल—\n"
            "साखी बन तमाशा देखे जग की हर चाल।"
        ),
        "poetic_en": (
            "Ungrasping, sipping love's sweet honey beat by steady beat,\n"
            "At home in honest inquiry past clamor of the street.\n"
            "Open clarity runs wide across all space and sky—\n"
            "Watching calmly as the Witness while the show rolls by."
        ),
        "explanation_hi": "पल-पल प्रेम-रस पीना और संसार को खेल समझकर देखना—सामी की सबसे आसान साधना।",
        "explanation_en": "Sip joy every pulse, watch the show as theater—simple daily mastery.",
    },
    {
        "uid": "saami_nehu_be_029",
        "sloka_num": 91,
        "orig_sloka_num": 29,
        "sub_section": "Nehu (Be)",
        "book_page": 135,
        "pdf_page": 644,
        "variants_note": "Part 2 Nehu (Be) #29",
        "lines_dev": [
            "नेही निरहंकारु, कोड़न में को हिकड़ो,",
            "जंहिंखे ॾिनी सतगुरूअ, अनीथ मति अपारु,",
            "सामी सदाई रहे, बटीअ ते हुशियारु,",
            "सुपने जो संसारु, लखी ॾिनाईं लक में।",
        ],
        "lines_roman": [
            "nehī nirahaṁkāru, koṛana meṁ ko hikaṛo,",
            "jaṁhiṁkhe ɗinī satagurūa, anītha mati apāru,",
            "sāmī sadāī rahe, baṭīa te huśiyāru,",
            "supane jo saṁsāru, lakhī ɗināīṁ laka meṁ.",
        ],
        "hi": [
            "करोड़ों में कोई एक ही अहंकार-शून्य नेही होता है,",
            "जिसे सतगुरु ने असीम और अपार विवेक प्रदान किया हो।",
            "सामी कहते हैं, वह इस मार्ग पर सदा सचेत और होशियार चलता है—",
            "और लाखों के बीच उसने इस संसार को स्पष्ट रूप से स्वप्न जान लिया है!",
        ],
        "en": [
            "One ego-free lover stands across ten million folk,",
            "Blessed with limitless insight by the true Guru.",
            "Alert and watchful on the highway, says Saami—",
            "Spotting this entire world cleanly as dream right amid crowds!",
        ],
        "poetic_hi": (
            "निरअहंकार नेही करोड़ों में कोइ एक,\n"
            "सतगुरु दी जिसे अनीथ मति विवेक;\n"
            "पथ पे सदा होशियार सामी चलता रहे—\n"
            "लाखों बीच यह सपनों का जग लख लहे।"
        ),
        "poetic_en": (
            "One pride-free heart rises amid ten million passersby,\n"
            "Lit up by Guru's boundless wit past every cloudy lie.\n"
            "Alert and nimble on the road, says Saami, light of tread—\n"
            "Knowing the bright dream for dream while walking straight ahead."
        ),
        "explanation_hi": "'बटीअ ते हुशियारु'—प्रेम का मतलब सो जाना नहीं; प्रेम रास्ते पर सबसे ज़्यादा सचेत बनाता है।",
        "explanation_en": "Real love wakes you sharper on the road rather than putting wits to sleep.",
    },
    {
        "uid": "saami_nehu_be_030",
        "sloka_num": 92,
        "orig_sloka_num": 30,
        "sub_section": "Nehu (Be)",
        "book_page": 135,
        "pdf_page": 644,
        "variants_note": "Part 2 Nehu (Be) #30",
        "lines_dev": [
            "नेही निराधारु, करे काई कलिपना,",
            "ॾिठो जंहिं देहीअ में, दोस्त जो दीदारु,",
            "पीती पियारे प्रेम रसु, सुंदरु सीतलु सारु,",
            "बटीअ ते हुशियारु, सदा रहे सामी चए।",
        ],
        "lines_roman": [
            "nehī nirādhāru, kare kāī kalipanā,",
            "ɗiṭho jaṁhiṁ dehīa meṁ, dosta jo dīdāru,",
            "pītī piyāre prema rasu, suṁdaru sītalu sāru,",
            "baṭīa te huśiyāru, sadā rahe sāmī cae.",
        ],
        "hi": [
            "निराधार नेही भला क्यों व्यर्थ कल्पनाएँ करे?",
            "उसने तो इसी देह के भीतर अपने मित्र का दीदार कर लिया है!",
            "सुंदर, शीतल और सार-रूप प्रेम-रस वह स्वयं पीता और दूसरों को पिलाता है—",
            "और सामी कहते हैं, अपनी राह पर सदा सचेत और सावधान रहता है!",
        ],
        "en": [
            "Why would a prop-free lover fabricate daydreams?",
            "Right inside this body they saw the Beloved's face!",
            "Sipping and sharing sweet, cool, essential love-nectar—",
            "They walk forever alert upon the trail, says Saami!",
        ],
        "poetic_hi": (
            "नेही निराधार क्यों करे कलिप-कमाई?\n"
            "देही भीतर दोस्त की मूरत नज़र आई!\n"
            "पीता-पिलाता प्रेम-रस सुंदर शीतल सार—\n"
            "राह पर सदा सामी रहता होशियार।"
        ),
        "poetic_en": (
            "Why build daydreams once the Friend smiles right indoors?\n"
            "This very body opens onto luminous floors.\n"
            "Drinking and sharing nectar cool and fragrant to the core—\n"
            "Alert at every footstep, says Saami, evermore."
        ),
        "explanation_hi": "जिसने अपने घर में ही दीदार पा लिया हो, वह कल्पनाओं के महल बनाने में समय नहीं गँवाता।",
        "explanation_en": "Once the Friend lives indoors, mental daydream factories close down.",
    },
    {
        "uid": "saami_nehu_be_031",
        "sloka_num": 93,
        "orig_sloka_num": 31,
        "sub_section": "Nehu (Be)",
        "book_page": 136,
        "pdf_page": 645,
        "variants_note": "fn.1 खलल, ख़राबी (disturbance/flaw); Part 2 Nehu (Be) #31",
        "lines_dev": [
            "नेही थिया निरमलु, दरसनु पसी दोस जो,",
            "जनि खे आई साध संगि, अनीथी अकल,",
            "पुन्य ॾिती पाटकी, खणनि कीन खलल,",
            "अठई पहर अचल, सामी रहनि सियाउ में।",
        ],
        "lines_roman": [
            "nehī thiyā niramalu, darasanu pasī dosa jo,",
            "jani khe āī sādha saṁgi, anīthī akala,",
            "punya ɗitī pāṭakī, khaṇani kīna khalala,",
            "aṭhaī pahara acala, sāmī rahani siyāu meṁ.",
        ],
        "hi": [
            "मित्र का दर्शन पाकर वे नेही एकदम निर्मल हो गए;",
            "साधु-संग से उनके भीतर असीम और निर्दोष बुद्धि जाग उठी।",
            "वे पुण्य-दान के अभिमान या किसी विघ्न को मन में नहीं उठाते—",
            "और सामी कहते हैं, आठों पहर अचल होकर शीतल शांति में रहते हैं!",
        ],
        "en": [
            "Beholding the Friend scrubbed those lovers spotless;",
            "Good company sparked boundless clarity within.",
            "Carrying zero fuss or disturbance over virtue's trophies—",
            "Unmoving all eight watches, they rest cool, says Saami!",
        ],
        "poetic_hi": (
            "दोस्त-दरस देख नेही हुए निर्मल-साफ़,\n"
            "साध-संग से मिली अनीथ अकल अपार;\n"
            "न उठावें कोइ खलल पुण्य के नाम से—\n"
            "आठों पहर अचल सामी शीतल धाम से।"
        ),
        "poetic_en": (
            "One glance at the Friend rinsed every speck away,\n"
            "Good company sparked wide, unruffled clarity of day.\n"
            "No fuss or rattling noise around merit's shiny shelf—\n"
            "Eight watches still and cool, says Saami, home inside the Self."
        ),
        "explanation_hi": "'खणनि कीन खलल'—भीतर की स्वच्छता मिल जाए तो पुण्य-पाप की खलबली भी नहीं उठती।",
        "explanation_en": "Spotless clarity carries zero static—even pious anxiety quiets down.",
    },
    {
        "uid": "saami_nehu_be_032",
        "sloka_num": 94,
        "orig_sloka_num": 32,
        "sub_section": "Nehu (Be)",
        "book_page": 136,
        "pdf_page": 645,
        "variants_note": "fn.2 रस वारी (filled with juice/flavor); Part 2 Nehu (Be) #32",
        "lines_dev": [
            "नेही सभु निहालु, रहनि पांहिंजी पाण में,",
            "जन खे ॾिसियो सतगुरूअ, सामी रहति रसालु,",
            "वेना अनीथ तखत ते, कटी कलिप कालू,",
            "ॼाणी कनि खियाल, तॾी सज्जणु साम्हूं।",
        ],
        "lines_roman": [
            "nehī sabhu nihālu, rahani pāṁhiṁjī pāṇa meṁ,",
            "jana khe ɗisiyo satagurūa, sāmī rahati rasālu,",
            "venā anītha takhata te, kaṭī kalipa kālū,",
            "ñāṇī kani khiyāla, taɗī sajjaṇu sāmhūṁ.",
        ],
        "hi": [
            "सभी नेही पूरी तरह निहाल होकर अपने ही स्वरूप में निवास करते हैं,",
            "जिन्हें सतगुरु ने, सामी कहते हैं, सरस और आनंदमयी जीवन-रीति दिखा दी।",
            "कल्पना और काल को काटकर वे असीम सिंहासन पर बैठ गए—",
            "और जैसे ही विवेक से विचार किया, प्रियतम ठीक सामने प्रकट मिल गए!",
        ],
        "en": [
            "Wholly fulfilled, lovers dwell right inside their own Being,",
            "Shown a sweet, juicy way of life by the Guru, says Saami.",
            "Slicing time and daydream off to take the Boundless chair—",
            "Look with clear thought, and the Beloved stands right before you!",
        ],
        "poetic_hi": (
            "नेही सब निहाल रहें अपने आपे पास,\n"
            "सतगुरु दिखाई सामी रहत रसाल ख़ास;\n"
            "काट कलिप-काल बैठे अनीथ तख़्त पर—\n"
            "ध्यान धरते ही साजन सन्मुख अपने घर।"
        ),
        "poetic_en": (
            "Completely glad, true lovers rest inside their native room,\n"
            "Shown a vibrant way to live past gloom.\n"
            "Time and daydream trimmed away atop the Boundless throne—\n"
            "One clear thought, and the Beloved smiles right as Your own."
        ),
        "explanation_hi": "'रहति रसालु'—अध्यात्म कोई सूखा काँटा नहीं, बल्कि रस से भरी सहज जीवन-शैली है।",
        "explanation_en": "'Rahati rasalu'—spiritual maturity tastes sweet and juicy, never dry.",
    },
    {
        "uid": "saami_nehu_be_033",
        "sloka_num": 95,
        "orig_sloka_num": 33,
        "sub_section": "Nehu (Be)",
        "book_page": 136,
        "pdf_page": 645,
        "variants_note": "ICONIC BEGAMPURA! fn.3 नवाज़्या (honored/graced); fn.4 ताज़ा (fresh)",
        "lines_dev": [
            "नेही नवाजिया, लंघी चिंतिनि कीनकी,",
            "सामी किया सतगुरूअ, तलब सां ताज़ा,",
            "रहनि माया मोह जी, अटक खों आजा,",
            "रसी थिया राजा, बेहद बेगमपुर जा।",
        ],
        "lines_roman": [
            "nehī navājiyā, laṁghī ciṁtini kīnakī,",
            "sāmī kiyā satagurūa, talaba sāṁ tāzā,",
            "rahani māyā moha jī, aṭaka khoṁ ājā,",
            "rasī thiyā rājā, behada begamapura jā.",
        ],
        "hi": [
            "प्रेमियों पर प्रभु की ऐसी कृपा बरसी कि वे चिंता की सारी सीमाएँ लाँघ गए;",
            "सामी कहते हैं, सतगुरु ने उनकी सच्ची प्यास को सदा ताज़ा-हरा रखा।",
            "माया और मोह की हर अटक से आज़ाद होकर—",
            "वे असीम शोक-रहित 'बेगमपुरा' शहर के सम्राट बन गए!",
        ],
        "en": [
            "Blessed richly by grace, lovers crossed clear past every worry;",
            "The true Guru kept their honest thirst fresh and green, says Saami.",
            "Unobstructed by maya and clinging—",
            "They stand crowned sovereigns of boundless Begampura, City Without Sorrow!",
        ],
        "poetic_hi": (
            "नेही नवाज़े प्रभु ने, चिंता सब गई पार,\n"
            "सतगुरु ने तलब को रखा ताज़ा हर बार;\n"
            "माया-मोह अटक से आज़ाद बने निर्भय—\n"
            "बेहद बेगमपुर के राजा सामी हुए सदेव।"
        ),
        "poetic_en": (
            "Richly favored, lovers step clean past anxious noise,\n"
            "Kept crisp and fresh by Guru's gift of longing's steady poise.\n"
            "Free of maya's snags and clinging ropes around the knee—\n"
            "Crowned sovereigns of Begampura, boundless, glad, and free!"
        ),
        "explanation_hi": "रविदास के बेगमपुरा की एक और अनुपम गूँज: इस शहर का राजा वही है जो माया-मोह की अटक से आज़ाद है!",
        "explanation_en": "Another jewel echoing Ravidas's Begampura: kingship belongs to anyone free of maya's knots.",
    },
    {
        "uid": "saami_nehu_be_034",
        "sloka_num": 96,
        "orig_sloka_num": 34,
        "sub_section": "Nehu (Be)",
        "book_page": 137,
        "pdf_page": 646,
        "variants_note": "fn.1 हिक बे में (mutually); fn.2 दाग़/दोष (stain); yogi-lover mutual bond",
        "lines_dev": [
            "चली कोन चवणु, प्रीत जोगीअ री परसपर,",
            "साख ॾिनी सामी सची, नेही निरासु निपणु,",
            "मिटियो जंहिंजे मन मूं, भुलाणो पोणु,",
            "पाए पिउ पूरणु, माणे मौज मुकति जी।",
        ],
        "lines_roman": [
            "calī kona cavaṇu, prīta jogīa rī parasapara,",
            "sākha ɗinī sāmī sacī, nehī nirāsu nipaṇu,",
            "miṭiyo jaṁhiṁje mana mūṁ, bhulāṇo poṇu,",
            "pāe piu pūraṇu, māṇe mauja mukati jī.",
        ],
        "hi": [
            "उस प्रेमी और योगी के आपसी प्रेम का वर्णन शब्दों से नहीं हो सकता;",
            "निस्पृह और निपुण नेहियों ने सामी की इस सच्ची साक्षी को प्रमाणित किया।",
            "जिसके मन से भटकन और मैल पूरी तरह मिट गया—",
            "वह पूर्ण प्रियतम को पाकर मुक्ति की मौज भोगता है!",
        ],
        "en": [
            "Words fail to report the quiet affection shared between lover and yogi;",
            "Ungrasping, skilled lovers stamp Saami's witness true.",
            "With wandering stains washed cleanly from the mind—",
            "Winning the Full Beloved, they surf the buoyant tide of liberation!",
        ],
        "poetic_hi": (
            "बोल के कहाँ कहिए प्रीत जोगी आपस वाली,\n"
            "सामी साखी सच्ची कहें नेही निरास निराली;\n"
            "मन से मिटा भटकाव, दाग़-दोष गया छूट—\n"
            "पा पूरण पिव मौज मुक्ति की लीनी लूट।"
        ),
        "poetic_en": (
            "No pen describes the quiet bond between a yogi and a friend,\n"
            "Seasoned, ungrasping lovers vouch this cleanly to the end.\n"
            "Stains of wandering rinsed right out behind the open brow—\n"
            "Meeting the Full Beloved unlocks freedom's buoyant wave right now."
        ),
        "explanation_hi": "'प्रीत जोगीअ री परसपर'—ज्ञान और प्रेम की मैत्री जहाँ बढ़ती है, वहाँ मुक्ति की मौज सहज ही लहराती है।",
        "explanation_en": "Where yogi and lover become close friends, freedom floats effortlessly in.",
    },
    {
        "uid": "saami_nehu_be_035",
        "sloka_num": 97,
        "orig_sloka_num": 35,
        "sub_section": "Nehu (Be)",
        "book_page": 137,
        "pdf_page": 646,
        "variants_note": "Part 2 Nehu (Be) #35; ordinary gait of the extraordinary saint",
        "lines_dev": [
            "चरचा कीन चले, प्रीत जोगीअ री परसपर,",
            "सामी ॻाल्हि सही कई, कंहिं नेहीअ निरमली,",
            "रखियाईं रहति सां, पांहिंजो पाणु भली,",
            "बिना हठ हली, जेहड़ी सां तेहड़ो थी।",
        ],
        "lines_roman": [
            "caracā kīna cale, prīta jogīa rī parasapara,",
            "sāmī ɠālhi sahī kaī, kaṁhiṁ nehīa niramalī,",
            "rakhiyāīṁ rahati sāṁ, pāṁhiṁjo pāṇu bhalī,",
            "binā haṭha halī, jehaṛī sāṁ tehaṛo thī.",
        ],
        "hi": [
            "उस प्रेमी और योगी के आपसी प्रेम की बाज़ार में चर्चा नहीं होती;",
            "किसी निर्मल नेही ने ही, सामी कहते हैं, इस बात को सही पहचाना।",
            "सच्चे आचरण से स्वयं को संभालते हुए वह ऐसे चलता है—",
            "बिना किसी ज़िद या हठ के, जैसा सामने वाला हो वैसे ही सहज बन जाता है!",
        ],
        "en": [
            "No loud buzz announces the mutual love of yogi and lover;",
            "Only a spotless lover reads this plainly, says Saami.",
            "Keeping quiet care in upright daily living—",
            "They walk stubborn-free, meeting every soul on equal ground!",
        ],
        "poetic_hi": (
            "चर्चा बाज़ार न हो प्रीत जोगी आपस वाली,\n"
            "सामी कोइ निर्मल नेही समझे यह बात निराली;\n"
            "रहत संग सँभाले आपे, तनिक न रखे हठ—\n"
            "जैसा मिले वैसा बन चले सरल-सहज पथ।"
        ),
        "poetic_en": (
            "No town crier reports the love that yogis share inside,\n"
            "Only clear hearts recognize that quiet, unhurried tide.\n"
            "Guarding steady conduct gently with zero stubborn stance—\n"
            "Meeting each neighbor simply, light and easy at a glance."
        ),
        "explanation_hi": "'बिना हठ हली, जेहड़ी सां तेहड़ो थी'—अध्यात्म का सबसे सुंदर व्यवहार: ज़िद छोड़ो और हर किसी से उसी की भाषा में मिलो।",
        "explanation_en": "Drop rigidity and match your neighbor's stride—pure grace without stiffness.",
    },
    {
        "uid": "saami_nehu_be_036",
        "sloka_num": 98,
        "orig_sloka_num": 36,
        "sub_section": "Nehu (Be)",
        "book_page": 137,
        "pdf_page": 646,
        "variants_note": "Part 2 Nehu (Be) #36; Gopal's honey-flute heard without ears!",
        "lines_dev": [
            "गहिरी गुपत गोपाल, मुरली बजाई मध भरी,",
            "साज वगा सुर सार जा, सईं राग रसाल,",
            "बुधी बिना कननि सां, नेही थिया निहाल,",
            "सदा लाल गुलाल, सामी रहनि सियाउ में।",
        ],
        "lines_roman": [
            "gahirī gupata gopāla, muralī bajāī madha bharī,",
            "sāja vagā sura sāra jā, saīṁ rāga rasāla,",
            "budhī binā kanani sāṁ, nehī thiyā nihāla,",
            "sadā lāla gulāla, sāmī rahani siyāu meṁ.",
        ],
        "hi": [
            "गोपाल ने अपनी गहरी, गुप्त और शहद-सी मधुर मुरली बजाई;",
            "सार-सुरों का साज बज उठा और सैकड़ों सरस राग गूँज गए।",
            "बाहरी कानों के बिना ही उसे सुनकर नेही निहाल हो गए—",
            "और सामी कहते हैं, माणिक से लाल होकर सदा शीतल शांति में रहते हैं!",
        ],
        "en": [
            "Gopal played His deep, secret, honey-sweet flute;",
            "Essential strings rang forth in hundreds of rich ragas.",
            "Hearing it without outer ears, lovers grew wholly blessed—",
            "Glowing crimson as rubies in cool calm forever, says Saami!",
        ],
        "poetic_hi": (
            "गहरी गुप्त गोपाल ने मधुरी मुरली बजाई,\n"
            "बजे सुर-सार साज, रस राग की तान छाई;\n"
            "बिन कानों सुन नेही हुए आनंद-निहाल—\n"
            "शीतल छाँव में सामी सदा रहें लाल-गुलाल।"
        ),
        "poetic_en": (
            "Gopal blew a deep, hushed flute dipped fresh in honeyed air,\n"
            "Essential chords awoke a hundred mellow ragas there.\n"
            "Hearing without physical ears left lovers beaming bright—\n"
            "Crimson rubies staying cool inside calm morning light."
        ),
        "explanation_hi": "'बुधी बिना कननि सां'—गोपाल की गुप्त मुरली कान के पर्दे से नहीं, शांत हृदय से सुनी जाती है।",
        "explanation_en": "Physical ears miss Gopal's secret flute; only a quiet heart picks up its chords.",
    },
    {
        "uid": "saami_nehu_be_037",
        "sloka_num": 99,
        "orig_sloka_num": 37,
        "sub_section": "Nehu (Be)",
        "book_page": 138,
        "pdf_page": 647,
        "variants_note": "Part 2 Nehu (Be) #37 grand finale of Nehu before Mahabbat p.648!",
        "lines_dev": [
            "गोपियूं गउ ग्वार, मोहिया मुरलीअ धुनि में,",
            "बुधी बिना कननि सां, नेही थिया निराधार,",
            "पूरणु ॼाणी बीअ खे, माणिन मौज सधार,",
            "रखनि कान संभार, सामी जगत सरीर जी।",
        ],
        "lines_roman": [
            "gopiyūṁ gau gvāra, mohiyā muralīa dhuni meṁ,",
            "budhī binā kanani sāṁ, nehī thiyā nirādhāra,",
            "pūraṇu ñāṇī bīa khe, māṇina mauja sadhāra,",
            "rakhani kāna saṁbhāra, sāmī jagata sarīra jī.",
        ],
        "hi": [
            "गोपियाँ, गायें और ग्वाले सभी मुरली की मधुर धुन में मोहित हो गए;",
            "बिना बाहरी कानों के उसे सुनते ही नेही निराधार (बंधन-मुक्त) हो गए।",
            "सर्वत्र पूर्ण को पहचानकर वे सदा आनंद की लहरें भोगते हैं—",
            "और सामी कहते हैं, इस संसार तथा शरीर की व्यर्थ चिंता नहीं ढोते!",
        ],
        "en": [
            "Gopis, cows, and cowherds all swooned inside the flute's tune;",
            "Hearing it past outer ears, lovers grew free of all props.",
            "Knowing the Whole everywhere, they ride steady joy—",
            "Carrying zero fret for world or body, says Saami!",
        ],
        "poetic_hi": (
            "गोपियाँ, गायें, ग्वाल मोहे मुरली की तान,\n"
            "बिन कान सुन नेही हुए निराधार-महान;\n"
            "पूरण जान जग को माणें मौज अपार—\n"
            "सामी न ढोवें चिंता तन-जगत का भार।"
        ),
        "poetic_en": (
            "Milkmaids, cows, and herdboys fell spellbound in the note,\n"
            "Hearing past the ear, lovers dropped every anchor-float.\n"
            "Knowing Whole in every shape, riding buoyant calm—\n"
            "Worries over body and street fade to gentle balm."
        ),
        "explanation_hi": "नेही अध्याय का मधुर समापन (99वाँ श्लोक!): मुरली की एक तान गोपी, गाय और ग्वाले—सबकी चिंता बहा ले जाती है।",
        "explanation_en": "Closing Nehi (#99): Gopal's flute washes worries off milkmaids, cows, and herdboys alike.",
    },
]
