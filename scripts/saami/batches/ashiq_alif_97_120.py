#!/usr/bin/env python3
"""Batch 5.10i: Ashiq (Alif) #97-120 (san_0570.pdf pp.757-764, book pp.248-255, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
Sequential sloka_num: 181..204 (preserving orig_sloka_num: 97..120).
24 visually proofed slokas; highlights include love's potion (#97), pandits & astrologers
(#102), mute tasting jaggery (#103), nested eyes (#105), Begampura with no sunset (#106),
Lahutis & King Rano's realm (#111), 'all books are hollow' (#115), and Sun of Equanimity (#119).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ashiq_alif_097",
        "sloka_num": 181,
        "orig_sloka_num": 97,
        "sub_section": "Ashiq (Alif)",
        "book_page": 248,
        "pdf_page": 757,
        "variants_note": "fn.1 hika qisma jī davā (medicinal potion), fn.2 rajiyo (saturated); Part 2 Ashiq (Alif) #97; 3-line sloka",
        "lines_dev": [
            "अजबु इश्क घुटी, पीअंदड़ मनु पतियो,",
            "अविद्या सभु अंदर जी, लहजे मंझि लथी,",
            "सामी पियो छुटी, जनम मरण जे दुख कों।",
        ],
        "lines_roman": [
            "ajabu iśka ghuṭī, pīaṁdaṛa manu patiyo,",
            "avidyā sabhu aṁdara jī, lahaje maṁjhi lathī,",
            "sāmī piyo chuṭī, janama maraṇa je dukha koṁ.",
        ],
        "hi": [
            "इश्क़ की यह अद्भुत औषधि-घुटी पीते ही पीने वाले का मन तृप्त हो गया,",
            "भीतर की सारी अविद्या एक ही पल में उतरकर समाप्त हो गई।",
            "सामी कहते हैं, वह जन्म-मरण के समस्त दुःख से सदा के लिए छूट गया।",
        ],
        "en": [
            "Drinking love's wondrous herbal draught deeply satisfied the mind,",
            "All blindness inside dropped cleanly off inside a single moment.",
            "So, says Saami, he slipped free from birth and dying's grief.",
        ],
        "poetic_hi": (
            "अजब इश्क़ की घुटी पीकर मन पूरा पतियाय,\n"
            "भीतर की अविद्या एक ही पल में सब झड़ जाय;\n"
            "सामी जन्म-मरण के दुख से मिला सहज छुटकारा—\n"
            "अमृत दवा मिल गई मिट गया भव-अंधियारा।"
        ),
        "poetic_en": (
            "One sip of love's strange tonic quenched the drinking mind in full,\n"
            "Inner fog lifted away in one swift gentle pull.\n"
            "Unbound at last from birth and death's exhausting aching round—\n"
            "A single dose restored the peace he never knew he found."
        ),
        "explanation_hi": "'इश्क घुटी'—अज्ञान-रोग को एक पल में उतार देने वाली प्रेम ही सबसे अचूक औषधि है।",
        "explanation_en": "Love acts like a tonic clearing inner blindness in a single moment.",
    },
    {
        "uid": "saami_ashiq_alif_098",
        "sloka_num": 182,
        "orig_sloka_num": 98,
        "sub_section": "Ashiq (Alif)",
        "book_page": 248,
        "pdf_page": 757,
        "variants_note": "Part 2 Ashiq (Alif) #98; papiha echo",
        "lines_dev": [
            "जंहिंखे पई बाण, अची इश्क अबेद जी,",
            "मिटी तंहिंजे मन मूं, रातियां ॾीहां ताण,",
            "भली सभु संसार जी, सामी सुरति सुजाण,",
            "पीअ परची थी पाण, त भी पी पी करे पपीहे जान।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe paī bāṇa, acī iśka abeda jī,",
            "miṭī taṁhiṁje mana mūṁ, rātiyāṁ ɗīhāṁ tāṇa,",
            "bhalī sabhu saṁsāra jī, sāmī surati sujāṇa,",
            "pīa paracī thī pāṇa, ta bhī pī pī kare papīhe jāna.",
        ],
        "hi": [
            "जिसे आकर अद्वैत इश्क़ की गहरी आदत लग गई,",
            "उसके मन से रात-दिन का सारा तनाव और आग्रह मिट गया।",
            "सामी कहते हैं, उसकी जाग्रत सुरति ने संसार की सारी गति को भली-भाँति समझ लिया,",
            "चाहे वह स्वयं प्रियतम के एकरूप हो गई, फिर भी पपीहे की तरह 'पी-पी' पुकारती रहती है।",
        ],
        "en": [
            "Once non-dual love became the steady habit of the soul,",
            "Night-and-day strain evaporated cleanly from the mind.",
            "Knowing the whole world's play thoroughly, says Saami—",
            "Even merged inside the Friend, he calls 'Beloved!' like the rain-bird.",
        ],
        "poetic_hi": (
            "अद्वैत इश्क़ की लग गई जिसको सच्ची बान,\n"
            "मिट गया मन से रात-दिन झूठे बल का मान;\n"
            "सामी सुजाण सुरति ने जगत लिया पहचान—\n"
            "प्रीतम खुद बन गए फिर भी पी-पी रटे पपीह जान।"
        ),
        "poetic_en": (
            "Once non-dual love grows natural as breathing night and day,\n"
            "Heavy tension leaves the chest and washes clean away.\n"
            "Reading earth's entire game cleanly with steady eye—\n"
            "Even fused inside the Friend, he echoes the rain-bird's cry."
        ),
        "explanation_hi": "एकरूपता के बाद भी रस-आनंद के लिए 'पी-पी' पुकारना भक्ति और वेदांत का मधुर संगम है।",
        "explanation_en": "Even after union, sweet affection keeps the rain-bird's note alive.",
    },
    {
        "uid": "saami_ashiq_alif_099",
        "sloka_num": 183,
        "orig_sloka_num": 99,
        "sub_section": "Ashiq (Alif)",
        "book_page": 248,
        "pdf_page": 757,
        "variants_note": "fn.3 nokadāra/cuhnabiyāro (sharp-tipped), variant 'suna (Ko.)'; Part 2 Ashiq (Alif) #99",
        "lines_dev": [
            "जंहिंखे बाणु लॻो, अणियालो इश्क जो,",
            "सो अलइती अंतर मुखु थियो, छॾी दूरि डगो,",
            "सामी मिली सरूप सां, पोलो परमु पॻो,",
            "पियो ऐं अगो, ॾिसी न अनिह पद में।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe bāṇu laɠo, aṇiyālo iśka jo,",
            "so alaītī aṁtara mukhu thiyo, chaɗī dūri ḍago,",
            "sāmī milī sarūpa sāṁ, polo paramu paɠo,",
            "piyo aiṁ ago, ɗisī na aniha pada meṁ.",
        ],
        "hi": [
            "जिसको इश्क़ का नुकीला बाण आकर लग गया,",
            "वह भय और छल को दूर फेंककर अनोखे ढंग से अंतर्मुख हो गया।",
            "सामी कहते हैं, आत्म-स्वरूप से मिलते ही सारा पुराना भ्रम खोखला निकल गया,",
            "और उस असीम पद में उसे अब आगे-पीछे जैसा कोई भेद नहीं दिखता।",
        ],
        "en": [
            "Struck cleanly by love's razor-tipped arrow,",
            "He dropped distant fear and turned wonderfully inward.",
            "Meeting his Form, says Saami, exposed every doubt as hollow—",
            "Inside the boundless state neither 'before' nor 'after' shows.",
        ],
        "poetic_hi": (
            "इश्क़ का तीखा बाण जिसको लगा सटीक,\n"
            "डर-छल दूर भगा बना अंतर्मुखी निर्भीक;\n"
            "स्वरूप मिल सामी भरम हुआ सब खोखला—\n"
            "अनिह पद में आगे-पीछे कुछ भी न रहा।"
        ),
        "poetic_en": (
            "Pierced straight by love's sharp arrow, fear slipped far behind,\n"
            "He turned his lantern cleanly inside the quiet mind.\n"
            "Reaching the Form stripped old illusions hollow through and through—\n"
            "No 'past' or 'next' survives inside the boundless open blue."
        ),
        "explanation_hi": "'पियो ऐं अगो न ॾिसी'—असीम अवस्था काल के भूत-भविष्य से सर्वथा परे है।",
        "explanation_en": "Inside the boundless state, linear splits of past and future vanish.",
    },
    {
        "uid": "saami_ashiq_alif_100",
        "sloka_num": 184,
        "orig_sloka_num": 100,
        "sub_section": "Ashiq (Alif)",
        "book_page": 249,
        "pdf_page": 758,
        "variants_note": "Part 2 Ashiq (Alif) #100",
        "lines_dev": [
            "जंहिंखे लॻी लोर, अची इश्क अबेद जी,",
            "परची कई तनि पांहिंजी, गुप्त अगम में और,",
            "सामी खुद खुदाई, माणनि दरसन दौर,",
            "ताण पी ओरिन और, मिली सिध जतन सां।",
        ],
        "lines_roman": [
            "jaṁhiṁkhe laɠī lora, acī iśka abeda jī,",
            "paracī kaī tani pāṁhiṁjī, gupta agama meṁ aura,",
            "sāmī khuda khudāī, māṇani darasana daura,",
            "tāṇa pī orina aura, milī sidha jatana sāṁ.",
        ],
        "hi": [
            "जिसे आकर अद्वैत इश्क़ की गहरी तड़प-लोर लग गई,",
            "उसने गुप्त अगम्य धाम में अपने आपको और भी गहराई से परख लिया।",
            "सामी कहते हैं, वह स्वयं खुदाई में लीन होकर दर्शन की लहरें भोगता है,",
            "और दृढ़ अभ्यास-यत्न से सीधा उस परम संधान तक जा मिलता है।",
        ],
        "en": [
            "Over whom non-dual love's tender pull took hold,",
            "Probed deeper into herself inside the hidden, unreachable realm.",
            "Sunk inside God's own grandeur, says Saami, she savors sight—",
            "Drawn closer still through steady effort straight into union.",
        ],
        "poetic_hi": (
            "अभेद इश्क़ की लोर जिसको आ लग जाय,\n"
            "गुप्त अगम भीतर निज को और गहरे पाय;\n"
            "सामी खुद खुदाई बीच दरस-दौर भरपूर—\n"
            "दृढ़ यत्न से सीधे मिले परम सिध का नूर।"
        ),
        "poetic_en": (
            "Caught gently in the lullaby of non-dual love's pure call,\n"
            "She sounded deeper down where secret stillness covers all.\n"
            "Savoring steady rounds of sight inside divine expanse—\n"
            "Each careful step lifts straight into direct remembrance."
        ),
        "explanation_hi": "'खुद खुदाई'—अद्वैत प्रेम में साधक की निजी सत्ता और ईश्वरीय सत्ता एक ही लय में समा जाती हैं।",
        "explanation_en": "Deepening devotion blends self-discovery seamlessly with divine radiance.",
    },
    {
        "uid": "saami_ashiq_alif_101",
        "sloka_num": 185,
        "orig_sloka_num": 101,
        "sub_section": "Ashiq (Alif)",
        "book_page": 249,
        "pdf_page": 758,
        "variants_note": "Note '*': alternate line 4 'ihā ātama giyāta sāmī ihā samatā'; Part 2 Ashiq (Alif) #101",
        "lines_dev": [
            "जा जानीअ जी जाति, सा आशिकनि जे अॻीहें,",
            "मिटी जन जे मन मूं, सभु पराई ताति,",
            "तिते कियाऊं तकियो, जिती ॾींहुं न राति,",
            "पाई दरसन दाति, सामाणो सामी चए।",
        ],
        "lines_roman": [
            "jā jānīa jī jāti, sā āśikani je aɠīheṁ,",
            "miṭī jana je mana mūṁ, sabha parāī tāti,",
            "tite kiyāūṁ takiyo, jitī ɗīṁhuṁ na rāti,",
            "pāī darasana dāti, sāmāṇo sāmī cae.",
        ],
        "hi": [
            "जो प्रियतम का अपना स्वरूप है, वही आशिक़ों के ठीक सामने प्रकाशित रहता है,",
            "जिनके मन से सारी पराई जलन और भेद-भाव मिट चुका है।",
            "उन्होंने अपना डेरा वहीं जमाया जहाँ न दिन है न रात—",
            "दर्शन का दान पाकर, सामी कहते हैं, वे उसी में समा गए।",
        ],
        "en": [
            "The Beloved's own nature shines directly before true lovers,",
            "Once every fever of otherness drains clean out of the mind.",
            "They pitched their camp inside the realm past both day and night—",
            "Receiving vision's gift, says Saami, they melted right inside.",
        ],
        "poetic_hi": (
            "जानी की ही जाति है आशिक़ों के पास,\n"
            "मिट गई मन से सब पराई जलन की प्यास;\n"
            "वहाँ डेरा जमा दिया जहाँ न दिन न रात—\n"
            "सामी दरस-दात पा लीन हुए साक्षात।"
        ),
        "poetic_en": (
            "What the Beloved is shines clear before a lover's eyes,\n"
            "Once every scorching hint of strangeness quietly subsides.\n"
            "Camping inside the borderless home past daylight and dark night—\n"
            "Given vision's gift, says Saami, they melt straight into light."
        ),
        "explanation_hi": "पराई जलन मिटते ही साधक दिन-रात से परे उस धाम में लीन हो जाता है जहाँ केवल समता है।",
        "explanation_en": "Ending otherness opens the timeless camp where vision melts lover into Beloved.",
    },
    {
        "uid": "saami_ashiq_alif_102",
        "sloka_num": 186,
        "orig_sloka_num": 102,
        "sub_section": "Ashiq (Alif)",
        "book_page": 249,
        "pdf_page": 758,
        "variants_note": "Note '‡': line 3 absent in Gi. manuscript; Part 2 Ashiq (Alif) #102",
        "lines_dev": [
            "पंडित ऐं जोसी, रुधा लेखे लुट में,",
            "आशिक चड़हिया अच ते, छॾी बेहोशी,",
            "मुक रखियाऊं मन में, कीमिया खामोशी,",
            "लधी ऐं कोसी, सामी सहनि सिर ते।",
        ],
        "lines_roman": [
            "paṁḍita aiṁ josī, rudhā lekhe luṭa meṁ,",
            "āśika caṛhiyā aca te, chaɗī behošī,",
            "muka rakhiyāūṁ mana meṁ, kīmiyā khāmośī,",
            "ladhī aiṁ kosī, sāmī sahani sira te.",
        ],
        "hi": [
            "पंडित और ज्योतिषी सब गणना और सांसारिक लाभ-लूट के लेखों में ही उलझे रहे,",
            "पर आशिक़ बेहोशी छोड़कर उच्च शिखर पर चढ़ गए।",
            "मन में उन्होंने मौन की अनोखी कीमिया (रसायन) सँजोकर रखी—",
            "और, सामी कहते हैं, ठंडी-गरम हर स्थिति वे समभाव से सिर पर सहते हैं।",
        ],
        "en": [
            "Pandits and astrologers stay tangled in ledgers and loot,",
            "While lovers shed sleepiness and climb the lofty peak.",
            "Guarding silence's quiet alchemy free inside their minds—",
            "They take both cool and scorching days, says Saami, evenly.",
        ],
        "poetic_hi": (
            "पंडित और जोशी फँसे लेखा-लूट के जाल,\n"
            "आशिक़ बेहोशी त्याग चढ़े ऊँचे शिखर निहाल;\n"
            "मन में पाला मौन की अनोखी कीमिया-धात—\n"
            "ठंडी-गरम हर घड़ी सामी सहें सिर-माथ।"
        ),
        "poetic_en": (
            "Scholars and stargazers stay buried in their dusty charts,\n"
            "While lovers shake off drowsiness to scale the skyward parts.\n"
            "Holding silence's quiet alchemy bright inside the breast—\n"
            "Both chill and heat alike, says Saami, meet them equally blessed."
        ),
        "explanation_hi": "ज्योतिषीय गणना के शोर के विपरीत आशिक़ मौन की कीमिया से हर मौसम में सम रहता है।",
        "explanation_en": "Trading star-charts for silence's alchemy keeps the lover steady in heat or frost.",
    },
    {
        "uid": "saami_ashiq_alif_103",
        "sloka_num": 187,
        "orig_sloka_num": 103,
        "sub_section": "Ashiq (Alif)",
        "book_page": 250,
        "pdf_page": 759,
        "variants_note": "Part 2 Ashiq (Alif) #103; mute tasting jaggery image",
        "lines_dev": [
            "लेखे वधो लट, सामी चए संसार में,",
            "आशिक चड़हिया अच ते, करी पंज ई पट,",
            "सन्मुख सुपीरिनि जी, लाई वेना झट,",
            "जीएं गूंगो खाई गुड़ु, मुशके कहिंखे कीनकी।",
        ],
        "lines_roman": [
            "lekhe vadho laṭa, sāmī cae saṁsāra meṁ,",
            "āśika caṛhiyā aca te, karī paṁja ī paṭa,",
            "sanmukha supīrini jī, lāī venā jhaṭa,",
            "jīeṁ gūṁgo khāī guṛu, muśake kahiṁkhe kīnakī.",
        ],
        "hi": [
            "सामी कहते हैं, संसार में केवल गिनती और हिसाब का अंधेरा ही बढ़ता जाता है,",
            "पर आशिक़ पाँचों विकारों को ढाकर उच्च शिखर पर जा चढ़े।",
            "झट से सुंदर प्रियतम के सन्मुख अपनी लिव लगाकर वे बैठ गए—",
            "ठीक जैसे गूंगा गुड़ खाकर मंद-मंद मुस्कुराता है पर किसी को बता नहीं पाता।",
        ],
        "en": [
            "Only crowded accounting spreads across the world, says Saami,",
            "Yet lovers levelled all five foes and scaled the summit high.",
            "Quickly locking gaze right face to face with the Beloved—",
            "Smiling like a mute tasting jaggery, telling not a soul.",
        ],
        "poetic_hi": (
            "जग में बढ़ता ही रहे हिसाब-लेखा-भार,\n"
            "आशिक़ पाँचों पाट चढ़ गए शिखर के पार;\n"
            "सन्मुख सुपिरी लिव लगा बैठ गए निशंक—\n"
            "ज्यों गूंगा खा गुड़ मुस्काए, कहे न एक शब्द-अंक।"
        ),
        "poetic_en": (
            "Tally-sheets keep multiplying down the noisy street,\n"
            "Yet lovers flattened all five foes and climbed the lofty seat.\n"
            "Locking gaze directly on the Beloved face to face—\n"
            "Smiling quietly like a mute who tastes sweet sugar's grace."
        ),
        "explanation_hi": "'गूंगो खाई गुड़ु'—कबीर के प्रसिद्ध बिंब की तरह सामी भी आत्मानुभव को शब्दों से परे मीठी मुस्कान कहते हैं।",
        "explanation_en": "Echoing Kabir's mute tasting jaggery, true sweetness smiles beyond speech.",
    },
    {
        "uid": "saami_ashiq_alif_104",
        "sloka_num": 188,
        "orig_sloka_num": 104,
        "sub_section": "Ashiq (Alif)",
        "book_page": 250,
        "pdf_page": 759,
        "variants_note": "Part 2 Ashiq (Alif) #104; echo of #67",
        "lines_dev": [
            "छॾी लोक लजा, रखी ख्वाहिश इश्क जी,",
            "सम सोकम आकास में, कोड़ी धियान धजा,",
            "सामी सुपीरिनि जी, रही मंझि रज़ा,",
            "तंहिंकों पोअ मज़ा, मिली करे महबूब सां।",
        ],
        "lines_roman": [
            "chaɗī loka lajā, rakhī khvāhiśa iśka jī,",
            "sama sokama ākāsa meṁ, koṛī dhiyāna dhajā,",
            "sāmī supīrini jī, rahī maṁjhi rajā,",
            "taṁhiṁkoṁ poa majā, milī kare mahabūba sāṁ.",
        ],
        "hi": [
            "लोक-लाज छोड़कर जिसने हृदय में केवल इश्क़ की चाहत रखी,",
            "और समता-सुख के आकाश में ध्यान की ध्वजा फहरा दी,",
            "सामी कहते हैं, वह सुंदर प्रियतम की रज़ा में ही प्रसन्न रहता है,",
            "और अंततः प्रियतम से मिलकर परम आनंद प्राप्त करता है।",
        ],
        "en": [
            "Dropping public shame, keeping only love's pure thirst,",
            "Raising meditation's flag inside the sky of even ease,",
            "Resting glad inside the Beloved's own will, says Saami—",
            "He reaches fullest joy united straight with the Friend.",
        ],
        "poetic_hi": (
            "लोक-लाज त्याग रखी बस इश्क़ की चाह,\n"
            "सम-सोकम आकाश में ध्यान-ध्वजा लहराह;\n"
            "प्रीतम की रज़ा बीच सामी रहे सुजान—\n"
            "मिलकर महबूब संग पाए मज़ा महान।"
        ),
        "poetic_en": (
            "Leaving public shame to guard the single thirst for love,\n"
            "Planting focus' banner in the easy sky above,\n"
            "Resting happy inside the Beloved's will, says Saami—\n"
            "Union greets him with a joy no passing storm can harm."
        ),
        "explanation_hi": "लोक-लाज के त्याग और प्रभु-रज़ा की स्वीकृति से ही अखंड मिलन-मज़ा मिलता है।",
        "explanation_en": "Trading public shame for glad acceptance lifts focus straight into joyful union.",
    },
    {
        "uid": "saami_ashiq_alif_105",
        "sloka_num": 189,
        "orig_sloka_num": 105,
        "sub_section": "Ashiq (Alif)",
        "book_page": 250,
        "pdf_page": 759,
        "variants_note": "Part 2 Ashiq (Alif) #105; second nested 'eyes inside eyes' verse",
        "lines_dev": [
            "अखिनि मंझि अखियूं, तंहिं में अखियूं अलइती,",
            "जोड़ी जुगति अनूप सां, पिरिनि पाण रखियूं,",
            "कोड़िनि मूं कहिं हिकड़ी, लखाई लखियूं,",
            "सामी जंहिं सिखियूं, पंजई कियूं वसि पांहिंजी।",
        ],
        "lines_roman": [
            "akhini maṁjhi akhiyūṁ, taṁhiṁ meṁ akhiyūṁ alaītī,",
            "joṛī jugati anūpa sāṁ, pirini pāṇa rakhiyūṁ,",
            "koṛini mūṁ kahiṁ hikaṛī, lakhāī lakhiyūṁ,",
            "sāmī jaṁhiṁ sikhiyūṁ, paṁjaī kiyūṁ vasi pāṁhiṁjī.",
        ],
        "hi": [
            "आँखों के भीतर आँखें हैं और उनमें भी अनोखी दिव्य आँखें बसी हैं,",
            "स्वयं प्रियतम ने अनुपम युक्ति से उन्हें भीतर सजा रखा है।",
            "करोड़ों में किसी एक ही बिरले को उनकी झलक दिखाई जाती है,",
            "सामी कहते हैं, जिसने यह विद्या सीख ली उसने पाँचों इंद्रियाँ वश में कर लीं।",
        ],
        "en": [
            "Eyes live within eyes, and rarer eyes shine deeper still,",
            "Placed there by the Beloved Himself with matchless craft.",
            "Out of ten million, scarcely one is shown that hidden sight—",
            "Whoever learns it, says Saami, brings all five senses home.",
        ],
        "poetic_hi": (
            "नैनों भीतर नैन हैं उनमें अलौकिक नैन,\n"
            "प्रीतम ने खुद जुगति से सजा दिए वह चैन;\n"
            "करोड़ों में कोई एक देखे वह छिपा प्रकाश—\n"
            "सीख लिया जिसने सामी पाँचों इंद्रियाँ दास।"
        ),
        "poetic_en": (
            "Inside these eyes dwell inner eyes, and deeper eyes within,\n"
            "Set by the Beloved's hand where quiet lights begin.\n"
            "One among ten million sees the secret opened wide—\n"
            "Bringing all five restless senses home to calm inside."
        ),
        "explanation_hi": "'पिरिनि पाण रखियूं'—अंतर्दृष्टि मनुष्य की नहीं, स्वयं प्रियतम की रची हुई अनुपम भेंट है।",
        "explanation_en": "Here the Beloved Himself fashions the nested inner eyes that tame the five senses.",
    },
    {
        "uid": "saami_ashiq_alif_106",
        "sloka_num": 190,
        "orig_sloka_num": 106,
        "sub_section": "Ashiq (Alif)",
        "book_page": 251,
        "pdf_page": 760,
        "variants_note": "Part 2 Ashiq (Alif) #106; Begampura with no sunrise or sunset",
        "lines_dev": [
            "आशिक ऐनि अखरु, पड़ही करे परपकु थिया,",
            "सामी कियाऊं साफ़ु सभु, दुइअत जो दफ़्तरु,",
            "परची लधाऊं पांहिंजो, बेगमपुर शहर,",
            "उल्हु ऐं उभर, ॾिसनि कोन आकास में।",
        ],
        "lines_roman": [
            "āśika aini akharu, paṛahī kare parapaku thiyā,",
            "sāmī kiyāūṁ sāphu sabhu, duiatu jo daphataru,",
            "paracī ladhāūṁ pāṁhiṁjo, begamapura śahara,",
            "ulhu aiṁ ubhara, ɗisani kona ākāsa meṁ.",
        ],
        "hi": [
            "सच्चे आशिक़ प्रेम का एक ही मूल अक्षर पढ़कर परिपक्व हो गए,",
            "सामी कहते हैं, उन्होंने द्वैत के पूरे बही-खाते (दफ़्तर) को साफ़ मिटा दिया।",
            "परखकर उन्होंने अपना शोक-रहित बेगमपुरा शहर खोज लिया,",
            "जिसके आकाश में न सूर्यास्त दिखता है और न सूर्योदय!",
        ],
        "en": [
            "Reading the one real letter, lovers grew completely ripe,",
            "Wiping out, says Saami, duality's whole filing office.",
            "Discovering firsthand their own city of Begampura—",
            "Where neither sunrise nor sunset breaks across the sky!",
        ],
        "poetic_hi": (
            "मूल एक अक्षर पढ़ आशिक़ परिपक्व हो गए आज,\n"
            "सामी द्वैत का दफ़्तर पूरा साफ़ कर दिया काज;\n"
            "परख के पाया अपना बेगमपुर पावन शहर—\n"
            "जिसके गगन में न अस्त दिखे न उदय का पहर।"
        ),
        "poetic_en": (
            "Mastering one true letter, lovers ripened clean and whole,\n"
            "Clearing duality's dusty office straight out of the soul.\n"
            "Claiming their own Begampura free of grief or dread—\n"
            "Where neither dawn nor setting sun divides the sky o'erhead."
        ),
        "explanation_hi": "'दुइअत जो दफ़्तरु'—द्वैत का दफ़्तर बंद होते ही बेगमपुरा का शाश्वत प्रकाशमयी आकाश खुलता है।",
        "explanation_en": "Closing duality's office opens Begampura's sky of endless midday.",
    },
    {
        "uid": "saami_ashiq_alif_107",
        "sloka_num": 191,
        "orig_sloka_num": 107,
        "sub_section": "Ashiq (Alif)",
        "book_page": 251,
        "pdf_page": 760,
        "variants_note": "Part 2 Ashiq (Alif) #107",
        "lines_dev": [
            "आशिक उधारो, कहिंखां वठनि कीनकी,",
            "शाह कियाऊं सतगुरु, भाग्यवानु यारो,",
            "आहे जंहिंजे आसरे, पूरणु पसारो,",
            "खोली भंडारो, सामी वेना सार जो।",
        ],
        "lines_roman": [
            "āśika udhāro, kahiṁkhāṁ vaṭhani kīnakī,",
            "śāha kiyāūṁ sataguru, bhāgyavānu yāro,",
            "āhe jaṁhiṁje āsare, pūraṇu pasāro,",
            "kholī bhaṁḍāro, sāmī venā sāra jo.",
        ],
        "hi": [
            "सच्चे आशिक़ किसी से कुछ उधार नहीं लेते,",
            "हे भाग्यशाली मित्रो, उन्होंने सतगुरु को ही अपना सच्चा शाह बना लिया।",
            "जिसके सहारे यह पूरा ब्रह्मांड-पसारा टिका हुआ है,",
            "उसी सार-तत्व का भंडार खोलकर, सामी कहते हैं, वे निश्चिंत बैठे हैं।",
        ],
        "en": [
            "Lovers take nothing on loan from any passing hand,",
            "Blessed friends, they crowned the true Guru as their sole King.",
            "On whom rests the whole wide spread of creation—",
            "Opening essence's treasury, says Saami, they sit serene.",
        ],
        "poetic_hi": (
            "आशिक़ किसी से कुछ भी न लें उधार की रीति,\n"
            "भाग्यवान यारो सतगुरु को बनाया शाह अजीत;\n"
            "जिसके आसरे टिका हुआ यह पूरण जग-पसार—\n"
            "सामी खोल भंडारा बैठे पाकर निज सार।"
        ),
        "poetic_en": (
            "True lovers borrow no thin coin from passing strangers' hands,\n"
            "Crowning the Guru sovereign king over their inward lands.\n"
            "The whole vast cosmos leans upon that pillar steady and bright—\n"
            "Unlocking essence's storehouse, says Saami, in delight."
        ),
        "explanation_hi": "'उधारो वठनि कीनकी'—उधार के शास्त्र-ज्ञान की जगह गुरु-कृपा से खुला अपना अनुभव-भंडार ही सच्चा धन है।",
        "explanation_en": "Refusing borrowed doctrine, lovers unlock their own storehouse of essence.",
    },
    {
        "uid": "saami_ashiq_alif_108",
        "sloka_num": 192,
        "orig_sloka_num": 108,
        "sub_section": "Ashiq (Alif)",
        "book_page": 251,
        "pdf_page": 760,
        "variants_note": "Part 2 Ashiq (Alif) #108",
        "lines_dev": [
            "आशिक अघाड़े, अलख लखाइनि अनिह थी,",
            "समझे को सामी चए, लिव सां मनु लाड़े,",
            "परलोकु ॾिसी पीअ खे, खयालु कफणु फाड़े,",
            "मफा सभु साड़े, अस्थित थी आकास जान।",
        ],
        "lines_roman": [
            "āśika aghāṛe, alakha lakhāini aniha thī,",
            "samajhe ko sāmī cae, liva sāṁ manu lāṛe,",
            "paraloku ɗisī pīa khe, khayālu kaphaṇu phāṛe,",
            "maphā sabhu sāṛe, asthita thī ākāsa jāna.",
        ],
        "hi": [
            "निर्भय और खुले आशिक़ असीम होकर अलक्ष्य का दर्शन कराते हैं,",
            "सामी कहते हैं, कोई समझदार ही लिव से मन जोड़कर इसे समझता है।",
            "परलोक में भी प्रियतम को देखकर वह भ्रम-विचारों का कफ़न फाड़ देता है,",
            "सारी व्यर्थ बातों को जलाकर वह आकाश की तरह अडिग हो जाता है।",
        ],
        "en": [
            "Unveiled lovers point directly to the Unseen as Boundless,",
            "Understood only, says Saami, by hearts fused fast in longing.",
            "Sighting the Beloved past the grave, he rips thought's shroud apart—",
            "Burning every vanity to hold steady like the sky.",
        ],
        "poetic_hi": (
            "निर्भय आशिक़ अनिह बन अलख दें लखाय,\n"
            "सामी समझे बिरला जो लिव से मन लगाय;\n"
            "परलोक में प्रीतम देख फाड़े ख्यालों का कफ़न—\n"
            "व्यर्थ जला अटल रहे ज्यों निर्मल गगन।"
        ),
        "poetic_en": (
            "Open-eyed lovers signal plain toward the Unseen Wide,\n"
            "Caught only by a heart drawn tight in longing's tide.\n"
            "Meeting Him beyond the grave tears daydream's shroud in two—\n"
            "Burning chaff away to stand like steady skies of blue."
        ),
        "explanation_hi": "'खयालु कफणु फाड़े'—मृत विचार और पुराने भ्रम का कफ़न फाड़कर ही आकाश-सी अचल स्थिति आती है।",
        "explanation_en": "Ripping apart the shroud of stale thoughts leaves awareness unmoved like sky.",
    },
    {
        "uid": "saami_ashiq_alif_109",
        "sloka_num": 193,
        "orig_sloka_num": 109,
        "sub_section": "Ashiq (Alif)",
        "book_page": 252,
        "pdf_page": 761,
        "variants_note": "Part 2 Ashiq (Alif) #109; 3-line sloka",
        "lines_dev": [
            "मुंहुं सां बक म बकु, सामी खिलवत खास जी,",
            "आशिक अजीबनि जो, हरदमु रखनि हक़ु,",
            "अठई पहर ग़र्क़, रहनि पांहिंजे हाल में।",
        ],
        "lines_roman": [
            "muṁhuṁ sāṁ baka ma baku, sāmī khilavata khāsa jī,",
            "āśika ajībani jo, haradamu rakhani haqu,",
            "aṭhaī pahara garqa, rahani pāṁhiṁje hāla meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, मुँह से प्रियतम के ख़ास एकांत की व्यर्थ बकवास मत कर,",
            "आशिक़ तो हर साँस उस अद्भुत प्रभु के सत्य का सम्मान रखते हैं।",
            "आठों पहर उसी में डूबे रहकर वे अपने सहज हाल में स्थित रहते हैं।",
        ],
        "en": [
            "Do not babble loosely with your tongue, says Saami, of secret solitude—",
            "Lovers honor the Wondrous One's truth on every single breath.",
            "All eight watches submerged, they keep their own quiet state.",
        ],
        "poetic_hi": (
            "मुँह से बकवास न कर तू उस एकांत खास की,\n"
            "आशिक़ हरदम लाज रखें अद्भुत सच-विश्वास की;\n"
            "आठों पहर ग़र्क़ रहें निज हाल में अडिग—\n"
            "सामी मौन-आनंद में बसे न बोले अधिक।"
        ),
        "poetic_en": (
            "Stop chattering aloud about that private meeting place—\n"
            "Real lovers guard the Wondrous Truth with dignity and grace.\n"
            "Submerged across all eight watches inside their natural rest—\n"
            "Silence keeps the secret warmer than loud boasts express."
        ),
        "explanation_hi": "अंतरंग आध्यात्मिक अनुभव मुँह से बखानने का नहीं, आठों पहर जीने का सत्य है।",
        "explanation_en": "Intimate divine stillness asks quiet reverence, not loud boasting.",
    },
    {
        "uid": "saami_ashiq_alif_110",
        "sloka_num": 194,
        "orig_sloka_num": 110,
        "sub_section": "Ashiq (Alif)",
        "book_page": 252,
        "pdf_page": 761,
        "variants_note": "fn.1 lālgoṭī (simple loincloth), variant 'khālī (Ko.)'; Part 2 Ashiq (Alif) #110; 3-line sloka",
        "lines_dev": [
            "पातो जंहिं मरमु, परची जो परतीति सां,",
            "सी टुकरी पाणीअ लंग जो, आशिक रखनि न ग़मु,",
            "दोसत बाझूं दमु, सामी कनि कोनको।",
        ],
        "lines_roman": [
            "pāto jaṁhiṁ maramu, paracī jo paratīti sāṁ,",
            "sī ṭukarī pāṇīa laṁga jo, āśika rakhani na gamu,",
            "dosata bājhūṁ damu, sāmī kani konako.",
        ],
        "hi": [
            "जिसने विश्वास से परखकर प्रेम का सच्चा मर्म पा लिया,",
            "वह रोटी के टुकड़े, पानी और एक लंगोटी से अधिक की भी चिंता नहीं करता।",
            "सामी कहते हैं, आशिक़ अपने मित्र की याद के बिना एक साँस भी व्यर्थ नहीं गँवाते।",
        ],
        "en": [
            "Whoever proved the secret deep inside through steady trust,",
            "Frets not over a crust of bread, plain water, or a loincloth.",
            "Without the Friend, says Saami, they waste not a single breath.",
        ],
        "poetic_hi": (
            "श्रद्धा से परख पाया जिसने असली मर्म,\n"
            "टुकड़ा-पानी-लंगोटी का भी न रखे वह ग़म;\n"
            "दोस्त बिन एक साँस न ले सामी सच्चा यार—\n"
            "हर पल स्मरण से भरा रहे अंतर-दरबार।"
        ),
        "poetic_en": (
            "Once direct trust unlocks the hidden secret of the heart,\n"
            "Bread-crust, water, and plain cloth never cause a fretful start.\n"
            "Not a single breath runs empty of the Friend, says Saami—\n"
            "Simplicity leaves every pulse quiet, rich, and free."
        ),
        "explanation_hi": "'टुकरी पाणीअ लंग'—न्यूनतम आवश्यकता और अधिकतम स्मरण ही सच्चे आशिक़ की जीवन-शैली है।",
        "explanation_en": "Plain bread, water, and a loincloth free every breath for the Beloved.",
    },
    {
        "uid": "saami_ashiq_alif_111",
        "sloka_num": 195,
        "orig_sloka_num": 111,
        "sub_section": "Ashiq (Alif)",
        "book_page": 252,
        "pdf_page": 761,
        "variants_note": "Part 2 Ashiq (Alif) #111; Lahuti mystics & Rano's land; 3-line sloka",
        "lines_dev": [
            "कहिंखे जाणनि कीन, आशिक बिना अजीब री,",
            "जगत जोति ॾिसी करे, थिया लाहूती लीन,",
            "लोड़ी कनि कोहीन, तानई राजा राणोल देस जा।",
        ],
        "lines_roman": [
            "kahiṁkhe jāṇani kīna, āśika binā ajība rī,",
            "jagata joti ɗisī kare, thiyā lāhūtī līna,",
            "loṛī kani kohīna, tānaī rājā rāṇola desa jā.",
        ],
        "hi": [
            "उस अद्भुत प्रभु के सिवा आशिक़ किसी और को कुछ नहीं जानते,",
            "संसार में उसी ज्योति को देखकर वे लाहूती साधकों की तरह लीन हो गए।",
            "उनकी महिमा को कोई खोज या नाप नहीं सकता—वे तो मानो राणोल-देश के राजा हैं।",
        ],
        "en": [
            "Lovers recognize no one else apart from the Wondrous One,",
            "Seeing that single Light in the world, they grew absorbed Lahutis.",
            "Unmeasured by worldly praise, kings of Prince Rano's storied realm.",
        ],
        "poetic_hi": (
            "अद्भुत प्रभु के सिवा न जानें किसी को यार,\n"
            "जग में जोत निहार बने लाहूती एकतार;\n"
            "महिमा उनकी कौन नापे सामी हुए सुजान—\n"
            "राणोल-देश के राजा सम अडिग और महान।"
        ),
        "poetic_en": (
            "No rival claims their eye besides the Wondrous One alone,\n"
            "Seeing that Light everywhere, quiet Lahutis they've grown.\n"
            "Beyond all counting, free and proud, sovereign without a blade—\n"
            "Kings of fabled Rano's realm where lovers never fade."
        ),
        "explanation_hi": "'लाहूती' (सूफ़ी परंपरा का उच्चतम स्तर) और 'राणोल देस' (सिंधी लोक-संदर्भ) दोनों परम आत्म-वैभव के सूचक हैं।",
        "explanation_en": "Blending Sufi 'Lahuti' absorption with Sindhi Rano's realm evokes quiet spiritual royalty.",
    },
    {
        "uid": "saami_ashiq_alif_112",
        "sloka_num": 196,
        "orig_sloka_num": 112,
        "sub_section": "Ashiq (Alif)",
        "book_page": 253,
        "pdf_page": 762,
        "variants_note": "Part 2 Ashiq (Alif) #112; echo of #31",
        "lines_dev": [
            "आशिक अलबेला, काण न कॾिनि कहिंजी,",
            "मिली कनि महबूब सां, ममत री मेला,",
            "रहनि पांहिंजे हाल में, सदा सुहेला,",
            "गुरु ऐं चेला, सामी मिलिया सच जा।",
        ],
        "lines_roman": [
            "āśika alabelā, kāṇa na kaɗini kahiṁjī,",
            "milī kani mahabūba sāṁ, mamata rī melā,",
            "rahani pāṁhiṁje hāla meṁ, sadā suhelā,",
            "guru aiṁ celā, sāmī miliyā saca jā.",
        ],
        "hi": [
            "ये अलबेले आशिक़ किसी मनुष्य की अधीनता स्वीकार नहीं करते,",
            "ममता के बिना वे प्रियतम से मिलकर सच्चा समागम मनाते हैं।",
            "अपने सहज हाल में सदा निश्चिंत और सुखी रहते हुए—",
            "सामी कहते हैं, वे ही सत्य के सच्चे गुरु और सच्चे शिष्य बनकर मिल जाते हैं।",
        ],
        "en": [
            "Carefree lovers owe no timid awe to any soul,",
            "Celebrating union with the Beloved free of clinging.",
            "Resting forever light and easy in their natural state—",
            "True Guru and disciple meet as one in Truth, says Saami.",
        ],
        "poetic_hi": (
            "अलबेले आशिक़ न करें कभी किसी की काण,\n"
            "ममता त्याग प्रीतम मिले आनंद-मेला मान;\n"
            "निज हाल में सुहेले रहें सामी सदा निशंक—\n"
            "गुरु और चेला सच के मिलें एक ही अंक।"
        ),
        "poetic_en": (
            "Carefree lovers bend no knee to passing human pride,\n"
            "Joining the Beloved cleanly with clinging left outside.\n"
            "Resting light and comfortable inside their native grace—\n"
            "Guru and disciple blend as one inside truth's embrace."
        ),
        "explanation_hi": "ममता-रहित मिलन में गुरु और शिष्य का भेद भी मिटकर एक ही सत्य रह जाता है।",
        "explanation_en": "Free of clinging, teacher and student meet smoothly inside one shared truth.",
    },
    {
        "uid": "saami_ashiq_alif_113",
        "sloka_num": 197,
        "orig_sloka_num": 113,
        "sub_section": "Ashiq (Alif)",
        "book_page": 253,
        "pdf_page": 762,
        "variants_note": "Part 2 Ashiq (Alif) #113",
        "lines_dev": [
            "आशिक अनिइती, बाणी बोलिनि बेहदी,",
            "सामी समझिनि कीनकी, वादी ऐं विकटी,",
            "ॾेई कंधि कलिप खे, कहिं गाहक गिरह कटी,",
            "लोकु परलोकु ॿई, लंघी चड़हिया लख ते।",
        ],
        "lines_roman": [
            "āśika aniitī, bāṇī bolini behadī,",
            "sāmī samajhini kīnakī, vādī aiṁ vikaṭī,",
            "ɗeī kaṁdhi kalipa khe, kahiṁ gāhaka giraha kaṭī,",
            "loku paraloku ɓaī, laṁghī caṛhiyā lakha te.",
        ],
        "hi": [
            "वे अनोखे आशिक़ असीम सत्य की वाणी बोलते हैं,",
            "सामी कहते हैं, झगड़ालू वादी और टेढ़े लोग उसे बिल्कुल नहीं समझते।",
            "कल्पना को पीठ देकर किसी सच्चे पारखी ग्राहक ने अपनी गाँठ काट डाली,",
            "और इहलोक व परलोक दोनों को लाँघकर उस अलक्ष्य शिखर पर जा चढ़ा।",
        ],
        "en": [
            "Rare lovers speak the words drawn from the boundless shore,",
            "Wholly missed, says Saami, by stubborn debaters and crooks.",
            "Turning from fantasy, a worthy seeker cut his knot clean—",
            "Crossing both this world and the next onto the Unseen peak.",
        ],
        "poetic_hi": (
            "अद्भुत आशिक़ बोलें वाणी बेहद और अपार,\n"
            "वादी-विकट न समझ सकें सामी सच्चा सार;\n"
            "कल्पना छोड़ किसी गाहक ने काट दी सब गांठ—\n"
            "लोक-परलोक दोनों लांघ चढ़ा अलक्ष्य की बाट।"
        ),
        "poetic_en": (
            "Rare lovers carry speech straight from the shoreless sky,\n"
            "Unheard by noisy wranglers who pick arguments dry.\n"
            "Leaving fantasy, a worthy buyer snipped his knot right through—\n"
            "Stepping past earth and heaven both onto the Unseen blue."
        ),
        "explanation_hi": "'लोकु परलोकु ॿई लंघी'—सच्चा साधक न इस लोक की कामना रखता है न परलोक के लोभ की।",
        "explanation_en": "True vision vaults neatly past both earthly gain and heavenly reward.",
    },
    {
        "uid": "saami_ashiq_alif_114",
        "sloka_num": 198,
        "orig_sloka_num": 114,
        "sub_section": "Ashiq (Alif)",
        "book_page": 253,
        "pdf_page": 762,
        "variants_note": "Part 2 Ashiq (Alif) #114",
        "lines_dev": [
            "आशिक अखियूं चार, रखनि सिक समझ जूं,",
            "ॾिसनि मुंहुं महबूब जो, वेना मंझि बाज़ार,",
            "जाणनि भेद भरम री, पूरणु पार उरवार,",
            "बाणिया बारोबार, पीअनि पियालो प्रेम जो।",
        ],
        "lines_roman": [
            "āśika akhiyūṁ cāra, rakhani sika samajha jūṁ,",
            "ɗisani muṁhuṁ mahabūba jo, venā maṁjhi bājāra,",
            "jāṇani bheda bharama rī, pūraṇu pāra uravāra,",
            "bāṇiyā bārobāra, pīani piyālo prema jo.",
        ],
        "hi": [
            "आशिक़ अपनी आँखों में चाहत और समझ दोनों की चमक रखते हैं,",
            "भरे बाज़ार में बैठकर भी वे प्रियतम का ही मुखड़ा निहारते हैं।",
            "भ्रम और भेद से रहित होकर वे इस पार और उस पार एक पूर्ण को जानते हैं,",
            "और, सामी (बाणिया) कहते हैं, बार-बार प्रेम का प्याला पीते रहते हैं।",
        ],
        "en": [
            "Lovers keep their eyes bright with both longing and insight,",
            "Seeing the Beloved's face right inside the loud bazaar.",
            "Free of doubt and split, knowing both shores as one Whole—",
            "Again and again, says Saami, they drink the cup of love.",
        ],
        "poetic_hi": (
            "आशिक़ नैनों में रखें चाहत-समझ विचार,\n"
            "प्रीतम-मुख निहारें बैठे बीच बाज़ार;\n"
            "भेद-भरम बिन जानें पूर्ण पार और उरवार—\n"
            "सामी बार-बार पिएं प्रेम-प्याला रसधार।"
        ),
        "poetic_en": (
            "Their eyes shine evenly with longing paired to sense,\n"
            "Watching the Beloved stand inside the market dense.\n"
            "Knowing both shores whole without a split or haze—\n"
            "Time and again they drain love's cup through steady days."
        ),
        "explanation_hi": "'सिक समझ जूं अखियूं'—प्रेम और विवेक की दो आँखें बाज़ार में भी अद्वैत दर्शन कराती हैं।",
        "explanation_en": "Eyes paired with longing and clarity spot the Beloved even in the noisy bazaar.",
    },
    {
        "uid": "saami_ashiq_alif_115",
        "sloka_num": 199,
        "orig_sloka_num": 115,
        "sub_section": "Ashiq (Alif)",
        "book_page": 254,
        "pdf_page": 763,
        "variants_note": "Part 2 Ashiq (Alif) #115; 'all books/papers are hollow'",
        "lines_dev": [
            "काग़ज़ सभु कूड़ा, सिक समझ विसाह री,",
            "इएं चवनि था अनिइती, जनैअ जा जोड़ा,",
            "जेके माणिनि मस्तु थी, दरसन जूं दौरां,",
            "घुरनि नितु घुरां, सामी साध संगत तों।",
        ],
        "lines_roman": [
            "kāgaja sabhu kūṛā, sika samajha visāha rī,",
            "ieṁ cavani thā aniitī, janaiā jā joṛā,",
            "jeke māṇini mastu thī, darasana jūṁ daurāṁ,",
            "ghurani nitu ghurāṁ, sāmī sādha saṁgata toṁ.",
        ],
        "hi": [
            "चाहत, समझ और विश्वास के बिना सारे काग़ज़ और किताबें झूठी हैं—",
            "वे अनोखे संत, जिन्होंने अनुभव का बंधन जोड़ा है, यही कहते हैं।",
            "जो मस्त होकर नित्य दर्शन की लहरें भोगते हैं,",
            "वे भी, सामी कहते हैं, सदैव साधु-संगत का वरदान माँगते रहते हैं।",
        ],
        "en": [
            "Every book and page rings hollow without longing, sense, and trust—",
            "So declare those rare souls joined to living wisdom.",
            "Even intoxicated riders of endless rounds of sight",
            "Ask each day, says Saami, for the fellowship of saints.",
        ],
        "poetic_hi": (
            "काग़ज़ सब झूठे बिना लगन समझ विश्वास,\n"
            "कहें अनोखे संत यह अनुभव के जो ख़ास;\n"
            "मस्त होकर भी भोगते जो दरस की बहार—\n"
            "सामी नित मांगें वही साधू-संगति प्यार।"
        ),
        "poetic_en": (
            "All paper scrolls lie hollow bereft of love and trust,\n"
            "So testify the rare souls rooted deeper than dust.\n"
            "Even ecstatic lovers sipping vision every day—\n"
            "Still pray to sit beside the saints along the simple way."
        ),
        "explanation_hi": "काग़ज़ नहीं, बल्कि लगन, समझ, विश्वास और सत्संग ही आध्यात्मिक जीवन के चार स्तंभ हैं।",
        "explanation_en": "Longing, insight, trust, and saints' company outweigh every stack of books.",
    },
    {
        "uid": "saami_ashiq_alif_116",
        "sloka_num": 200,
        "orig_sloka_num": 116,
        "sub_section": "Ashiq (Alif)",
        "book_page": 254,
        "pdf_page": 763,
        "variants_note": "fn.1 saccā siyāṇo, fn.2 khalalu/goṛu, fn.3 duśmanu (rival); Part 2 Ashiq (Alif) #116",
        "lines_dev": [
            "सामी चए सवादु, जंहिंखे आयो सहज जो,",
            "से कहिंसां करनि कीनकी, वाई ऐं विवादु,",
            "हार जीत दुख सुख कों, आशिक रहनि आज़ाद,",
            "करी मुदाई माद, मिलिया सुतह सरूप सां।",
        ],
        "lines_roman": [
            "sāmī cae savādu, jaṁhiṁkhe āyo sahaja jo,",
            "se kahiṁsāṁ karani kīnakī, vāī aiṁ vivādu,",
            "hāra jīta dukha sukha koṁ, āśika rahani ājāda,",
            "karī mudāī māda, miliyā sutaha sarūpa sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, जिसे सहज-अवस्था का सच्चा स्वाद लग गया,",
            "वह किसी के साथ व्यर्थ बहस या झगड़ा नहीं करता।",
            "हार-जीत और दुःख-सुख से आशिक़ सदा आज़ाद रहते हैं,",
            "अपने प्रतिद्वंद्वी (अहंकार) को मात देकर वे स्वतः स्वरूप से मिल जाते हैं।",
        ],
        "en": [
            "Whoever caught the flavor of effortless grace, says Saami,",
            "Never picks disputes or idle wrangling with anyone.",
            "Lovers stand free of winning, losing, pleasure, or pain—",
            "Checkmating ego's rival, they merge effortlessly in Form.",
        ],
        "poetic_hi": (
            "सहज-दशा का स्वाद जिसे सामी मिल जाए,\n"
            "किसी संग व्यर्थ विवाद-बकवास न वह गाए;\n"
            "हार-जीत दुख-सुख से आशिक़ रहें आज़ाद—\n"
            "अहं को मात दे मिले निज स्वरूप साद।"
        ),
        "poetic_en": (
            "Once tasting effortless peace, no bickering grabs the tongue,\n"
            "No bitter quarrel starts again wherever praise is sung.\n"
            "Unbound by winning, losing, ache, or sudden glee—\n"
            "Defeating ego's boast, they join the Form spontaneously."
        ),
        "explanation_hi": "'करी मुदाई माद'—अहंकारी मन को परास्त करते ही हार-जीत और विवाद का चक्र समाप्त हो जाता है।",
        "explanation_en": "Checkmating the inner adversary ends both quarreling and swings of win-and-loss.",
    },
    {
        "uid": "saami_ashiq_alif_117",
        "sloka_num": 201,
        "orig_sloka_num": 117,
        "sub_section": "Ashiq (Alif)",
        "book_page": 254,
        "pdf_page": 763,
        "variants_note": "fn.4 fārighu/ājo (free); Part 2 Ashiq (Alif) #117; 3-line sloka",
        "lines_dev": [
            "फिकर कों फारिकु, आशिक थिया अकल सां,",
            "जाॻी कॾियाऊं जीअ मूं, लिव सां अविद्या लिकु,",
            "अंदर बाहर हिकु, सामी ॾिसनि सुपिरी।",
        ],
        "lines_roman": [
            "phikara koṁ phāriku, āśika thiyā akala sāṁ,",
            "jāɠī kaɗiyāūṁ jīa mūṁ, liva sāṁ avidyā liku,",
            "aṁdara bāhara hiku, sāmī ɗisani suparī.",
        ],
        "hi": [
            "सच्चे विवेक (अक्ल) से आशिक़ सारी चिंताओं से मुक्त हो गए,",
            "जागकर और लिव लगाकर उन्होंने हृदय से अविद्या का काला दाग़ निकाल फेंका।",
            "सामी कहते हैं, अब वे भीतर और बाहर एक ही सुंदर प्रियतम को देखते हैं।",
        ],
        "en": [
            "With clear insight, lovers walked clean free of worry,",
            "Waking in longing to scrub blindness' ink out of the heart.",
            "Inside and out, says Saami, they see one lovely Beloved.",
        ],
        "poetic_hi": (
            "सच्चे विवेक संग फिक्र से हुए आज़ाद,\n"
            "जागकर लिव से मिटा अविद्या का दाग़;\n"
            "भीतर-बाहर एक ही सामी सुपिरी दिखे—\n"
            "मिट गया सब भ्रम अब किसकी राह लिखे।"
        ),
        "poetic_en": (
            "Clear wisdom set the lovers free from nagging care and strain,\n"
            "Awake in longing, scrubbing out illusion's stubborn stain.\n"
            "Inside and out alike, says Saami, shining calm and clear—\n"
            "One single Beloved fills both distant sky and here."
        ),
        "explanation_hi": "प्रेम-लिव और विवेक के मेल से अविद्या का दाग़ धुलता है और चिंता सदा के लिए छूटती है।",
        "explanation_en": "Longing wedded to clear thought scrubs ignorance clean and ends anxious care.",
    },
    {
        "uid": "saami_ashiq_alif_118",
        "sloka_num": 202,
        "orig_sloka_num": 118,
        "sub_section": "Ashiq (Alif)",
        "book_page": 255,
        "pdf_page": 764,
        "variants_note": "Part 2 Ashiq (Alif) #118",
        "lines_dev": [
            "आशिक भटकनि न अघे, दरि दरि दीवाननि जान,",
            "जनखे ॾिनी सतगुरूअ, सामी चए सभु सघे,",
            "पावें वरतनि विधि सां, पावें रहनि सघे,",
            "जंघ ते रखी जंघ, माणिनि दौर दरस जा।",
        ],
        "lines_roman": [
            "āśika bhaṭakani na aghe, dari dari dīvānani jāna,",
            "janakhe ɗinī satagurūa, sāmī cae sabhu saghe,",
            "pāveṁ varatani vidhi sāṁ, pāveṁ rahani saghe,",
            "jaṁgha te rakhī jaṁgha, māṇini daura darasa jā.",
        ],
        "hi": [
            "आशिक़ पागलों की तरह दर-दर नहीं भटकते-माँगते,",
            "सामी कहते हैं, सतगुरु ने उन्हें पूर्ण सामर्थ्य और तृप्ति दे दी है।",
            "चाहे वे नियम-मर्यादा से व्यवहार करें, चाहे निश्चिंत विरक्त रहें—",
            "पैर पर पैर रखकर वे आराम से दर्शन की लहरों का आनंद भोगते हैं।",
        ],
        "en": [
            "Lovers never scramble door to door like frantic fools,",
            "Equipped with full strength, says Saami, by their true Guru.",
            "Whether walking steady rule or living lightly free—",
            "Resting leg over leg, they savor endless rounds of sight.",
        ],
        "poetic_hi": (
            "दर-दर दीवानों-सा आशिक़ न भटकें द्वार,\n"
            "सतगुरु दे गए उन्हें सामी शक्ति अपार;\n"
            "चाहे चलें मर्यादा-रीति चाहे रहें निशंक—\n"
            "जंघ पर जंघ धरे भोगें दरस-तरंग।"
        ),
        "poetic_en": (
            "No lover begs distractedly from house to market door,\n"
            "Empowered wholly by the Guru's steady core.\n"
            "Whether keeping careful rule or strolling lightly free—\n"
            "Leg resting over leg, they drink vision endlessly."
        ),
        "explanation_hi": "'पावें वरतनि विधि सां, पावें रहनि सघे'—आत्म-तृप्त साधक नियम और निश्चिंतता दोनों में सहज रहता है।",
        "explanation_en": "True poise enjoys vision equally through structured discipline or carefree ease.",
    },
    {
        "uid": "saami_ashiq_alif_119",
        "sloka_num": 203,
        "orig_sloka_num": 119,
        "sub_section": "Ashiq (Alif)",
        "book_page": 255,
        "pdf_page": 764,
        "variants_note": "fn.1 saṁgata/jamā'ata, fn.2 'ājiza (helpless); Part 2 Ashiq (Alif) #119; Sun of Equanimity",
        "lines_dev": [
            "अञा किया आजिज़, अंधा जीअ जहान जा,",
            "लाही सघनि न लख री, कूड़ो कलप करजु,",
            "को आशिकु चड़हियो अच ते, साड़ी बियाईअ बिजु,",
            "सामी समता सिजु, ॾिठो जंहिं अखिन सां।",
        ],
        "lines_roman": [
            "añā kiyā ājiza, aṁdhā jīa jahāna jā,",
            "lāhī saghani na lakha rī, kūṛo kalapa karaju,",
            "ko āśiku caṛhiyo aca te, sāṛī biyāīa biju,",
            "sāmī samatā siju, ɗiṭho jaṁhiṁ akhina sāṁ.",
        ],
        "hi": [
            "संसार के अंधे जीव अभी भी लाचार और उलझे हुए हैं,",
            "उस अनंत के बिना वे कल्पना का झूठा कर्ज़ नहीं उतार पाते।",
            "कोई बिरला आशिक़ ही द्वैत का बीज जलाकर शिखर पर चढ़ सका—",
            "जिसने, सामी कहते हैं, समता के सूर्य को अपनी ही आँखों से देख लिया।",
        ],
        "en": [
            "Blind souls across the world stay helpless and entangled,",
            "Unable without the Unseen to pay off daydream's false debt.",
            "Only a rare lover scorched duality's seed to climb the peak—",
            "Beholding, says Saami, the Sun of Equanimity with open eyes.",
        ],
        "poetic_hi": (
            "अंधे जीव जग के अभी तक हैं लाचार,\n"
            "अलख बिना न उतर सके झूठा कल्पना-भार;\n"
            "द्वैत-बीज जला आशिक़ चढ़ा शिखर अनूप—\n"
            "सामी समता-सूरज देखा निज नैनों स्वरूप।"
        ),
        "poetic_en": (
            "Blind wanderers stay stranded still across the noisy mart,\n"
            "Unable without the Unseen to pay off daydream's debt.\n"
            "One rare lover burnt twoness' seed to climb the upper sky—\n"
            "Watching equanimity's sun rise plain before the eye."
        ),
        "explanation_hi": "'समता सिजु'—द्वैत का बीज जलते ही समता का सूर्य भीतर उदित होकर जीवन का कर्ज़ चुका देता है।",
        "explanation_en": "Burning duality's seed lets the Sun of Equanimity clear every karmic debt.",
    },
    {
        "uid": "saami_ashiq_alif_120",
        "sloka_num": 204,
        "orig_sloka_num": 120,
        "sub_section": "Ashiq (Alif)",
        "book_page": 255,
        "pdf_page": 764,
        "variants_note": "Part 2 Ashiq (Alif) #120",
        "lines_dev": [
            "आशिकु नितु उदासु, रोए रतु अखिन मूं,",
            "करी सदु सजण खे, सुदकी भरे सासु,",
            "लाथो सभु लगिनि तों, महब्बत करी मासु,",
            "सही कनि सुआसु, सुतह मिली सामी चए।",
        ],
        "lines_roman": [
            "āśiku nitu udāsu, roe ratu akhina mūṁ,",
            "karī sadu sajaṇa khe, sudakī bhare sāsu,",
            "lātho sabhu lagini toṁ, mahabbata karī māsu,",
            "sahī kani suāsu, sutaha milī sāmī cae.",
        ],
        "hi": [
            "आशिक़ नित्य संसार से उदास रहकर आँखों से खून के आँसू बहाता है,",
            "सजन को पुकारते हुए वह गहरी सिसकियों के साथ साँसें भरता है।",
            "प्रेम ने मानो उसके तन से सारा मांस और अभिमान उतार फेंका—",
            "सामी कहते हैं, वह हर साँस को परखकर स्वतः ही प्रियतम से मिल जाता है।",
        ],
        "en": [
            "Daily aloof from earth, the lover sheds hot crimson tears,",
            "Calling out to the Friend through sobbing, steady breaths.",
            "Love pared away every ounce of prideful flesh—",
            "Attending each breath cleanly, says Saami, he meets Him unforced.",
        ],
        "poetic_hi": (
            "नित उदास आशिक़ रोए रत-अश्रु दिन-रात,\n"
            "सजन पुकारे सिसककर साँसों में है तात;\n"
            "प्रेम ने सब मांस-अहं तन से लिया उतार—\n"
            "साँस-साँस सही कर सामी सहज मिला प्रिय यार।"
        ),
        "poetic_en": (
            "Daily quiet from the world, he drops hot crimson tears,\n"
            "Calling on the Beloved through soft, steady sighs.\n"
            "Love trimmed away every stubborn weight of proud flesh—\n"
            "Until each careful breath blends effortlessly into union."
        ),
        "explanation_hi": "'सही कनि सुआसु'—विरह की तड़प से अहंकार झड़ता है और प्रत्येक श्वास मिलन-द्वार बन जाती है।",
        "explanation_en": "Longing trims pride down until every honest breath welcomes effortless union.",
    },
]
