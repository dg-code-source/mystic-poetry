#!/usr/bin/env python3
"""Batch 5.9m0: Mahabbat (Alif) #17-32 (san_0570.pdf pp.653-658, book pp.144-149, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4),
immediately after pilot slokas #7-16.
16 visually proofed slokas; highlights include love's honey (#17), sweets (#18),
rock-sugar (#19), henna (#20), inner Diwali lamps (#21), bonfire (#22), and Aghor chant (#31).
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 144,
        "pdf_page": 653,
        "variants_note": "Part 2 Mahabbat (Alif) #17",
        "lines_dev": [
            "महब्बत जी माखी, चखी ॾिनी जॾहिं चित सां,",
            "सटी वधी तंहिं सिर तों, हैबत हलाकी,",
            "जाणी सभु करता करे, राति ॾीहां राखी,",
            "सामी थी साक्षी, माणे मौज मुक्ति जी।",
        ],
        "lines_roman": [
            "mahabbata jī mākhī, cakhī ɗinī jaɗahiṁ cita sāṁ,",
            "saṭī vadhī taṁhiṁ sira toṁ, haibata halākī,",
            "jāṇī sabhu karatā kare, rāti ɗīhāṁ rākhī,",
            "sāmī thī sākṣī, māṇe mauja mukti jī.",
        ],
        "hi": [
            "जिसने पूरे चित्त के साथ प्रेम का शहद चख लिया,",
            "उसके सिर से सारा भय और घबराहट हमेशा के लिए हट गई।",
            "रात-दिन वह कर्ता को ही सब कुछ करने वाला मानकर निश्चिंत रहता है,",
            "और साक्षी भाव में टिककर, सामी कहते हैं, मुक्ति की लहरें भोगता है।",
        ],
        "en": [
            "The moment a soul tastes love's pure honey with whole heart,",
            "Terror and ruin lift completely off its lifted head.",
            "Knowing the Doer accomplishes all through night and day,",
            "Standing as witness, says Saami, he rides liberation's wave.",
        ],
        "poetic_hi": (
            "प्रेम की मधुर माखी चखी जिसने मन से आज,\n"
            "मिट गया सिर से भय-हलाकी सब दुख का राज़;\n"
            "सब करता के हाथ मान रहे निश्चिंत दिन-रात—\n"
            "साक्षी बन सामी भोगे मुक्ति-मौज साक्षात।"
        ),
        "poetic_en": (
            "Taste love's wild honey deeply once with undivided thought,\n"
            "And fear and panic lift away like tangled chains undone.\n"
            "Trusting the Maker guides all work across the night and day—\n"
            "As quiet witness, says Saami, you float free in open play."
        ),
        "explanation_hi": "'महब्बत जी माखी' (प्रेम का शहद) चखते ही भय मिटता है और साक्षी भाव सहज हो जाता है।",
        "explanation_en": "Tasting love's honey lifts terror and grounds the soul in calm witness-awareness.",
    },
    {
        "uid": "saami_mahabbat_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 144,
        "pdf_page": 653,
        "variants_note": "Part 2 Mahabbat (Alif) #18",
        "lines_dev": [
            "ॾिनी जंहिं खाई, मिठाई महब्बत जी,",
            "मिटी तंहिंजे मन मूं, पचर हवाई,",
            "पाण वराई पाण सां, लिव सची लाई,",
            "सामी सदाईं, माणे सुखु सरूप जो।",
        ],
        "lines_roman": [
            "ɗinī jaṁhiṁ khāī, miṭhāī mahabbata jī,",
            "miṭī taṁhiṁje mana mūṁ, pacara havāī,",
            "pāṇa varāī pāṇa sāṁ, liva sacī lāī,",
            "sāmī sadāīṁ, māṇe sukhu sarūpa jo.",
        ],
        "hi": [
            "जिसने प्रेम की अनमोल मिठाई खा ली,",
            "उसके मन से व्यर्थ की हवाई कल्पनाएँ और भटकाव मिट गए।",
            "सच्ची लिव लगाकर उसने स्वयं को स्वयं से जोड़ लिया,",
            "और, सामी कहते हैं, सदा आत्म-स्वरूप का आनंद भोगता है।",
        ],
        "en": [
            "Whoever received and ate the rare sweetmeat of love,",
            "Cleared airy chatter and distractions cleanly from his mind.",
            "Setting true devotion firm, he wedded Self to Self—",
            "Forever, says Saami, enjoying bliss in his own true Form.",
        ],
        "poetic_hi": (
            "खाई जिसने प्रेम-मिठाई सतगुरु के दरबार,\n"
            "मिट गई मन से सब हवाई भटकाव की बयार;\n"
            "सच्ची लिव लगा आप को निज आप संग जोड़—\n"
            "सामी सदा स्वरूप-सुख भोगे न कोई मोड़।"
        ),
        "poetic_en": (
            "Whoever ate the sweetmeat love held gently on its tray,\n"
            "Blew airy whims and idle schemes cleanly from the way.\n"
            "Fastened in steady trust, the Self embraced itself as one—\n"
            "Savoring joy forevermore beneath the inward sun."
        ),
        "explanation_hi": "'मिठाई महब्बत जी' मन की हवाई अटकलों को समाप्त कर आत्म-स्वरूप में स्थिर करती है।",
        "explanation_en": "Love's sweetness clears airy daydreaming and anchors the heart in self-union.",
    },
    {
        "uid": "saami_mahabbat_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 145,
        "pdf_page": 654,
        "variants_note": "Part 2 Mahabbat (Alif) #19",
        "lines_dev": [
            "महब्बत जी मिश्री, खाधी जंहिं गुर गिआन सां,",
            "सामी सुख संसार जा, तंहिंकों विया विसरी,",
            "कलपित काल दीवार कों, पियो परची पार करे,",
            "अचे कीन फिरे, जनम मरण जे दुख में।",
        ],
        "lines_roman": [
            "mahabbata jī miśrī, khādhī jaṁhiṁ gura giāna sāṁ,",
            "sāmī sukha saṁsāra jā, taṁhiṁkoṁ viyā visarī,",
            "kalapita kāla dīvāra koṁ, piyo paracī pāra kare,",
            "ace kīna phire, janama maraṇa je dukha meṁ.",
        ],
        "hi": [
            "जिसने गुरु-ज्ञान के साथ प्रेम की मिश्री चख ली,",
            "उसे, सामी कहते हैं, संसार के सभी छोटे सुख विस्मृत हो गए।",
            "कल्पना और काल की दीवार को समझकर वह उस पार उतर गया,",
            "अब वह जन्म-मरण के दुःख-चक्र में लौटकर कभी नहीं भटकता।",
        ],
        "en": [
            "Whoever tasted love's rock-sugar mixed with Guru-wisdom,",
            "Forgot completely, says Saami, every passing worldly thrill.",
            "Seeing through the imagined wall of time, he passed beyond—",
            "Never turning back again to birth and dying's grief.",
        ],
        "poetic_hi": (
            "प्रेम-मिश्री खा ली जिसने गुरु-ज्ञान के साथ,\n"
            "सामी भुला दिए सब जग के झूठे सुख-हाथ;\n"
            "काल-कल्पना भीत को परख कर गया पार—\n"
            "जन्म-मरण के दुख में न लौटे फिर संसार।"
        ),
        "poetic_en": (
            "Once crystal sugar dipped in love is tasted with true lore,\n"
            "Trifling earthly comforts fade, forgotten at the door.\n"
            "Passing through the imagined wall that time pretended strong—\n"
            "He turns no more to birth and death's exhausting, aching song."
        ),
        "explanation_hi": "गुरु-ज्ञान सहित प्रेम-मिश्री काल और कल्पना की दीवार पार कराकर आवागमन मिटा देती है।",
        "explanation_en": "Rock-sugar of love paired with Guru-insight breaks time's imagined wall.",
    },
    {
        "uid": "saami_mahabbat_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 145,
        "pdf_page": 654,
        "variants_note": "fn.1 perāū/peru kaḍhandaṛu (footprint tracker); Part 2 Mahabbat (Alif) #20",
        "lines_dev": [
            "महब्बत जी मेहंदी, लाली जंहिं लगिनि खे,",
            "सा सामी सुपीरिनि ॾे, वेसासीं वेदी,",
            "परची पेरातीं जूं, मीठूं मचेंदी,",
            "सुतह थी सेंदही, सुम्हेंदी सुख सेज ते।",
        ],
        "lines_roman": [
            "mahabbata jī mehaṁdī, lālī jaṁhiṁ lagini khe,",
            "sā sāmī supīrini ɗe, vesāsīṁ vedī,",
            "paracī perātīṁ jūṁ, mīṭhūṁ maceṁdī,",
            "sutaha thī seṁdahī, sumheṁdī sukha seja te.",
        ],
        "hi": [
            "जिनके हृदय में प्रेम की मेहंदी की लाली चढ़ गई,",
            "वे, सामी कहते हैं, विश्वास के साथ अपने सुंदर प्रियतम की ओर चल पड़ते हैं।",
            "सच्चे खोजी की भाँति पदचिह्न परखते हुए वे आनंद में मस्त होते हैं,",
            "और स्वतः ही अखंड सुख की सेज पर विश्राम पाते हैं।",
        ],
        "en": [
            "Whose hands bear the rich henna blush of deep devotion,",
            "Step straight toward the Lovely Lord, says Saami, filled with trust.",
            "Tracking footprints carefully, sweetness swelling in their stride—",
            "Spontaneously they come to rest on comfort's quiet couch.",
        ],
        "poetic_hi": (
            "प्रेम-मेहंदी की लाली लगी जिनके मन-हाथ,\n"
            "वे श्रद्धा संग चल पड़ें सुंदर प्रीतम साथ;\n"
            "पग-चिह्न परख मीठे रंग में जाएं खुद भीज—\n"
            "सामी सहज ही सो जाएं सुख की निर्मल सेज।"
        ),
        "poetic_en": (
            "Whose palms glow bright with henna red of love's enduring grace,\n"
            "Walk steadily with faithful hearts to find the Beloved's face.\n"
            "Following every footprint close with sweetness climbing high—\n"
            "They settle smoothly into rest where peaceful pillows lie."
        ),
        "explanation_hi": "'महब्बत जी मेहंदी' सुहागिन-भाव का मधुर बिंब है जो खोजी को सहज सुख-सेज तक पहुँचाता है।",
        "explanation_en": "Love's crimson henna turns the seeker into a confident bride finding rest at home.",
    },
    {
        "uid": "saami_mahabbat_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 145,
        "pdf_page": 654,
        "variants_note": "Part 2 Mahabbat (Alif) #21; vivid Diwali lamps image",
        "lines_dev": [
            "महब्बत मंझि मरमु, जातो जंहिं गुर गिआन सां,",
            "वारियो तंहिं वजूद में, दीवाली जान दमु,",
            "ॾिनाईं अखिन सां, अलखु ऐनु अगमु,",
            "सामी सभु आलमु, आहे जंहिंजे आसरे।",
        ],
        "lines_roman": [
            "mahabbata maṁjhi maramu, jāto jaṁhiṁ gura giāna sāṁ,",
            "vāriyo taṁhiṁ vajūda meṁ, dīvālī jāna damu,",
            "ɗināīṁ akhina sāṁ, alakhu ainu agamu,",
            "sāmī sabhu ālamu, āhe jaṁhiṁje āsare.",
        ],
        "hi": [
            "जिसने गुरु-ज्ञान के बल पर प्रेम का सच्चा मर्म जान लिया,",
            "उसने अपने अस्तित्व के भीतर दीवाली की तरह झिलमिलाता प्रकाश जला लिया।",
            "अपनी ही आँखों से उसने अलक्ष्य और अगम्य प्रभु को प्रत्यक्ष देख लिया—",
            "सामी कहते हैं, सारा ब्रह्मांड उसी एक के आसरे टिका है।",
        ],
        "en": [
            "Whoever learned love's secret core through Guru-wisdom,",
            "Kindled his very being bright as Diwali lamps in rows.",
            "With open eyes he saw the Unseen, Unreachable Lord plain—",
            "On whom, says Saami, every world in heaven and earth depends.",
        ],
        "poetic_hi": (
            "प्रेम का मर्म जान लिया गुरु-ज्ञान के संग,\n"
            "भीतर जलाई दीवाली ज्यों उजियारे के रंग;\n"
            "निज नयनों से देख लिया अलख-अगम साक्षात—\n"
            "सामी सारा आलम टिका उसी एक के हाथ।"
        ),
        "poetic_en": (
            "Learning love's bright secret core inside the Guru's glow,\n"
            "He lit his living frame with lamps like Diwali row on row.\n"
            "With waking eyes he viewed the Lord beyond all reach and bound—\n"
            "On whom, says Saami, every sphere in endless space is found."
        ),
        "explanation_hi": "'वजूद में दीवाली'—अंतरतम में प्रेम-ज्ञान के दीप जलते ही वही आधार दिखता है जिस पर सारा जगत टिका है।",
        "explanation_en": "Diwali glowing inside the body symbolizes seeing the One who upholds the entire cosmos.",
    },
    {
        "uid": "saami_mahabbat_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 146,
        "pdf_page": 655,
        "variants_note": "Part 2 Mahabbat (Alif) #22; 3-line sloka",
        "lines_dev": [
            "महब्बत बारियो मचु, अजायबु अंदर में,",
            "सड़ी वियो सामी चए, कूड़ो कलपित कचु,",
            "सघे रहियो हिकु सचु, साखी सभु संसार जो।",
        ],
        "lines_roman": [
            "mahabbata bāriyo macu, ajāyabu aṁdara meṁ,",
            "saṛī viyo sāmī cae, kūṛo kalapita kacu,",
            "saghe rahiyo hiku sacu, sākhī sabhu saṁsāra jo.",
        ],
        "hi": [
            "प्रेम ने भीतर एक अद्भुत और अद्वितीय अलाव जला दिया,",
            "उसमें, सामी कहते हैं, सारा झूठा और कल्पना-जनित कच्चापन जलकर राख हो गया।",
            "केवल एक अविनाशी सत्य शेष रहा जो संपूर्ण संसार का साक्षी है।",
        ],
        "en": [
            "Love lit a wondrous bonfire blazing deep inside the breast,",
            "Burning clean, says Saami, every false and half-baked whim.",
            "Only one enduring Truth remained, witness to all the world.",
        ],
        "poetic_hi": (
            "भीतर जली प्रेम की अजब निराली आग,\n"
            "सामी सब कल्पना-झूठ जला छोड़ गया दाग;\n"
            "बचा रहा बस एक सच अडिग-अमिट आधार—\n"
            "सारे जग का साक्षी बन चमकता हर बार।"
        ),
        "poetic_en": (
            "Love raised a wondrous bonfire straight inside the quiet chest,\n"
            "Reducing hollow daydream chaff to ashes laid to rest.\n"
            "One solitary Truth survived to shine when all else burns—\n"
            "Quiet witness to the world however history turns."
        ),
        "explanation_hi": "प्रेम की आग में कल्पना की हर कच्ची परत जल जाती है और केवल साक्षी सत्य बच रहता है।",
        "explanation_en": "Love's inner blaze burns every imagined flaw until only the witnessing Truth remains.",
    },
    {
        "uid": "saami_mahabbat_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 146,
        "pdf_page": 655,
        "variants_note": "fn.1 bāqī (remaining), fn.2 ananta/behada (boundless); Part 2 Mahabbat (Alif) #23",
        "lines_dev": [
            "महब्बत मस्तु करे, आशिक नियान असगाह में,",
            "परचे कियाऊं पांहिंजे, सामी पातु परे,",
            "ॾिसी मुंहुं महबूब जो, वेना ध्यानु धरे,",
            "पिरिनि पाण भरी, ॾिनो पियालो नूर जो।",
        ],
        "lines_roman": [
            "mahabbata mastu kare, āśika niyāna asagāha meṁ,",
            "parace kiyāūṁ pāṁhiṁje, sāmī pātu pare,",
            "ɗisī muṁhuṁ mahabūba jo, venā dhyānu dhare,",
            "pirini pāṇa bharī, ɗino piyālo nūra jo.",
        ],
        "hi": [
            "प्रेम ने मस्त करके आशिकों को अथाह सागर में उतार दिया,",
            "सामी कहते हैं, आत्म-परख पाकर उन्होंने अपना अहं-भाव पार छोड़ दिया।",
            "प्रियतम का मुखड़ा देखकर वे गहरे ध्यान में स्थिर हो गए,",
            "और स्वयं प्रियतम ने अपने हाथों से उन्हें ज्योति का प्याला भरकर पिलाया।",
        ],
        "en": [
            "Making lovers drunk, devotion drew them to the fathomless deep,",
            "Knowing themselves, says Saami, they shed all small pretense.",
            "Gazing on the Beloved's face, they settled into stillness—",
            "While the Friend Himself filled up and handed them light's cup.",
        ],
        "poetic_hi": (
            "मस्त करके प्रेम ने आशिक अथाह डुबोए,\n"
            "सामी निज-परख से सब पुराने भ्रम धोए;\n"
            "प्रीतम-मुख निहारकर बैठे ध्यान-समाय—\n"
            "खुद साजन ने भर दिया नूर-प्याला हाथ उठा।"
        ),
        "poetic_en": (
            "Love swept entranced believers far out in the fathomless deep,\n"
            "Dropping brittle masks aside where quiet currents sweep.\n"
            "Watching the Beloved's face, they sat down stilled and bright—\n"
            "As the Friend's own hand poured out a glowing cup of light."
        ),
        "explanation_hi": "'पियालो नूर जो'—पूर्ण एकाग्रता और आत्म-बोध के बाद स्वयं प्रियतम ज्योति का प्याला पिलाता है।",
        "explanation_en": "In deep stillness, the Beloved Himself pours the luminous goblet directly into the heart.",
    },
    {
        "uid": "saami_mahabbat_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 146,
        "pdf_page": 655,
        "variants_note": "Part 2 Mahabbat (Alif) #24; laila/rāti (night)",
        "lines_dev": [
            "महब्बत मस्तु करे, आशिक चाड़हिया अरश ते,",
            "जिती ॾींह लैल री, अगम जोति बरे,",
            "जाण वञाई पांहिंजी, वेना ध्यानु धरे,",
            "पलक न थियनि परे, सामी सुपीरिनि कों।",
        ],
        "lines_roman": [
            "mahabbata mastu kare, āśika caṛhiyā araśa te,",
            "jitī ɗīṁha laila rī, agama joti bare,",
            "jāṇa vañāī pāṁhiṁjī, venā dhyānu dhare,",
            "palaka na thiyani pare, sāmī supīrini koṁ.",
        ],
        "hi": [
            "प्रेम ने मस्त करके आशिकों को परम आकाश (अर्श) तक चढ़ा दिया,",
            "जहाँ दिन-रात के भेद के बिना अगम्य ज्योति सदा जलती रहती है।",
            "अपनी चतुरई भुलाकर वे शांत ध्यान में बैठ गए,",
            "और, सामी कहते हैं, सुंदर प्रियतम से एक पल भी दूर नहीं होते।",
        ],
        "en": [
            "Making lovers drunk, devotion lifted them to the highest Throne,",
            "Where an unreachable radiance burns free of day or night.",
            "Losing clever pride, they settled quietly into meditation—",
            "Never drifting, says Saami, one blink off the Lovely Friend.",
        ],
        "poetic_hi": (
            "प्रेम-मस्त हो आशिक चढ़े ऊँचे अर्श-समान,\n"
            "जहाँ दिन-रात बिन जले अगम ज्योति अम्लान;\n"
            "चतुराई को खोय के बैठे ध्यान लगाय—\n"
            "एक पलक न दूर हों सामी प्रीतम राय।"
        ),
        "poetic_en": (
            "Love lifted ecstatic souls straight up to heaven's floor,\n"
            "Where light without night or day burns bright forevermore.\n"
            "Forgetting clever vanity, they settled calm in prayer—\n"
            "Not a single blink apart from the Friend waiting there."
        ),
        "explanation_hi": "परम आकाश में दिन-रात का चक्र समाप्त हो जाता है और अखंड ज्योति का सान्निध्य मिल जाता है।",
        "explanation_en": "Above the cycle of day and night burns the steady lamp of unbroken presence.",
    },
    {
        "uid": "saami_mahabbat_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 147,
        "pdf_page": 656,
        "variants_note": "fn.1 khush/tāzā (glad/fresh); Part 2 Mahabbat (Alif) #25",
        "lines_dev": [
            "महब्बत जन जे मन, से सदाईं सवा,",
            "सामी सुपीरिनि कों, पलक न पासो कनि,",
            "अंदर बाहर दह दिसानि, सम सरूपु ॾिसनि,",
            "रता रंगि रहनि, ममत मिटाई मन जी।",
        ],
        "lines_roman": [
            "mahabbata jana je mana, se sadāīṁ savā,",
            "sāmī supīrini koṁ, palaka na pāso kani,",
            "aṁdara bāhara daha disāni, sama sarūpu ɗisani,",
            "ratā raṁgi rahani, mamata miṭāī mana jī.",
        ],
        "hi": [
            "जिनके मन में प्रेम बसा है, वे सदैव प्रसन्न और तरोताज़ा रहते हैं,",
            "सामी कहते हैं, वे एक पल को भी अपने सुंदर प्रियतम से मुँह नहीं मोड़ते।",
            "भीतर, बाहर और दसों दिशाओं में उन्हें एक ही सम स्वरूप दिखाई देता है,",
            "मन की ममता मिटाकर वे सदा उसी के प्रेम-रंग में रँगे रहते हैं।",
        ],
        "en": [
            "Those whose hearts hold love stay fresh and joyful always,",
            "Never turning a single blink away from the Beloved.",
            "Inside, outside, through all ten directions, they view one equal Form—",
            "Erasing clinging from the mind, dyed deep in steady love.",
        ],
        "poetic_hi": (
            "प्रेम बसा जिनके मन वे हरदम हरे-भरे,\n"
            "एक पलक न फिरते सामी प्रीतम द्वार धरे;\n"
            "भीतर-बाहर दसों दिशा देखें सम-स्वरूप—\n"
            "ममता मेट रँगे रहें प्रेम के रंग अनूप।"
        ),
        "poetic_en": (
            "Hearts steeped in true affection stay forever fresh and bright,\n"
            "Never blinking off the Friend who fills their steady sight.\n"
            "Inside, outside, through all ten winds, one equal Form stands plain—\n"
            "Erasing clinging from the mind, they wear love's vivid stain."
        ),
        "explanation_hi": "ममता मिटाने पर दसों दिशाओं में एक ही सम-स्वरूप दिखता है और मन सदा प्रफुल्लित रहता है।",
        "explanation_en": "Clearing attachment reveals one equal Form in all ten directions and keeps the heart fresh.",
    },
    {
        "uid": "saami_mahabbat_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 147,
        "pdf_page": 656,
        "variants_note": "fn.1 variant 'biyā sabhu ɗeī bana' (Ko.) / 'biyā ɗeī bana' (Gi.); Part 2 Mahabbat (Alif) #26; 3-line sloka",
        "lines_dev": [
            "महब्बत जन जे मन, से पांहिंजे पदरा,",
            "पीअनि पियारनि प्रेम रसु, बियाई ॾेई बनि,",
            "सामी सदा रहनि, अनल जान आकास में।",
        ],
        "lines_roman": [
            "mahabbata jana je mana, se pāṁhiṁje padarā,",
            "pīani piyārani prema rasu, biyāī ɗeī bani,",
            "sāmī sadā rahani, anala jāna ākāsa meṁ.",
        ],
        "hi": [
            "जिनके हृदय में सच्चा प्रेम है, वे अपने भीतर ही खुले और स्वच्छ रहते हैं,",
            "द्वैत को दूर त्यागकर वे प्रेम-रस स्वयं पीते और सबको पिलाते हैं।",
            "सामी कहते हैं, वे अनल पक्षी की भाँति सदा असीम आकाश में विचरते हैं।",
        ],
        "en": [
            "Whose minds harbor love stay open and clear within themselves,",
            "Banishing duality, they drink and pass love's nectar round.",
            "Forever, says Saami, they soar like the Anal bird across the sky.",
        ],
        "poetic_hi": (
            "प्रेमी जन के मन सदा खुले और समतल धार,\n"
            "द्वैत को दूर हटाकर पीएं-पिलाएं रस-प्यार;\n"
            "सामी अनल-पक्षी ज्यों रहें गगन में लीन—\n"
            "धरती की धूल से परे सदा स्वतंत्र-अधीन।"
        ),
        "poetic_en": (
            "Love leaves the inner courtyard wide, swept spotless and serene,\n"
            "Banishing twoness while sweet nectar passes bright between.\n"
            "Like the mythical Anal bird that nests in empty sky—\n"
            "Forever free above the dust, says Saami, high they fly."
        ),
        "explanation_hi": "'अनल पक्षी'—संत-साहित्य का वह पक्षी जो कभी धरती पर नहीं उतरता, अनासक्त प्रेम-जीवन का प्रतीक है।",
        "explanation_en": "The sky-dwelling Anal bird symbolizes loving minds that never descend back into clinging.",
    },
    {
        "uid": "saami_mahabbat_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 147,
        "pdf_page": 656,
        "variants_note": "fn.2 variant 'saṁso sogu na kani' (Ko.); Part 2 Mahabbat (Alif) #27",
        "lines_dev": [
            "महब्बत जन जे मन, से पांहिंजे पदरा,",
            "हथनि पहिंरिजनि प्रीत परु, सामी सदा रिझनि,",
            "जीअण मरण दुख सुख जो, संसो सोचु न कनि,",
            "वञी पोअनि पसनि, लंघी अविद्या समुँद कों।",
        ],
        "lines_roman": [
            "mahabbata jana je mana, se pāṁhiṁje padarā,",
            "hathani pahiṁrijani prīta paru, sāmī sadā rijhani,",
            "jīaṇa maraṇa dukha sukha jo, saṁso socu na kani,",
            "vañī poani pasani, laṁghī avidyā samuṁda koṁ.",
        ],
        "hi": [
            "जिनके हृदय में प्रेम बसा है, वे अपने मार्ग पर सरल और स्पष्ट रहते हैं,",
            "हाथों में प्रीति का आभूषण पहनकर, सामी कहते हैं, वे सदा रीझते रहते हैं।",
            "जीवन-मरण और सुख-दुःख का कोई संशय या शोक वे नहीं करते,",
            "अविद्या का समुद्र पार करके वे सीधे परम दर्शनीय तट पर जा पहुँचते हैं।",
        ],
        "en": [
            "Whose minds hold love walk clear and level on their path,",
            "Wearing devotion's bangle bright, forever glad, says Saami.",
            "No fear of living, dying, joy, or grief disturbs their thought—",
            "Crossing illusion's ocean straight onto the shining shore.",
        ],
        "poetic_hi": (
            "प्रेमी जन निज पंथ पर चलें सरल-समतल चाल,\n"
            "हाथों में प्रीति-कंकण पहन सामी सदा निहाल;\n"
            "जन्म-मरण सुख-दुख का करें न कोई शोक—\n"
            "अविद्या-सागर लांघकर देखें निर्मल लोक।"
        ),
        "poetic_en": (
            "Steady lovers keep their lane swept wide and crisp and plain,\n"
            "Clasping affection's bangle bright where quiet pleasures reign.\n"
            "Unmoved by living, dying, grief, or fortune's shifting tide—\n"
            "They cross illusion's ocean clear onto the shining side."
        ),
        "explanation_hi": "जन्म-मरण और सुख-दुःख के भय से मुक्ति ही अविद्या-सागर पार होने की सच्ची पहचान है।",
        "explanation_en": "Fearlessness before life, death, pleasure, and pain marks the crossing beyond ignorance.",
    },
    {
        "uid": "saami_mahabbat_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 148,
        "pdf_page": 657,
        "variants_note": "Part 2 Mahabbat (Alif) #28",
        "lines_dev": [
            "महब्बत जन जे मन, से पांहिंजे पदरा,",
            "दरि दरि दीवाननि जान, भुली कीन पवनि,",
            "सामी साध संगत सां, मिली मौजां कनि,",
            "रता रंगि रहनि, सदा सुपीरिनि सां।",
        ],
        "lines_roman": [
            "mahabbata jana je mana, se pāṁhiṁje padarā,",
            "dari dari dīvānani jāna, bhulī kīna pavani,",
            "sāmī sādha saṁgata sāṁ, milī maujāṁ kani,",
            "ratā raṁgi rahani, sadā supīrini sāṁ.",
        ],
        "hi": [
            "जिनके हृदय में प्रेम है, वे अपने ही घर में संतुष्ट और शांत रहते हैं,",
            "भटके हुए दीवानों की भाँति दर-दर भीख माँगते नहीं फिरते।",
            "सामी कहते हैं, सच्ची साधु-संगत में मिलकर वे आनंद-मंगल मनाते हैं,",
            "और सदैव सुंदर प्रियतम के प्रेम-रंग में रँगे रहते हैं।",
        ],
        "en": [
            "Hearts holding love stay open, settled calmly in their grace,",
            "Never wandering door to door like lost, distracted fools.",
            "In saints' good company, says Saami, they rejoice in peace—",
            "Dyed forever rich and deep beside the Beloved Friend.",
        ],
        "poetic_hi": (
            "प्रेमी जन के हृदय हैं सदा सरल और शांत,\n"
            "दर-दर दीवानों से न भटकें होकर भ्रांत;\n"
            "साधू-संग में मिल बैठ सामी करें आनंद—\n"
            "सदा रँगे रहें प्रीतम के अमिट-मधुर रंग।"
        ),
        "poetic_en": (
            "Lovers sit composed and clean inside their open door,\n"
            "Never begging frantic rounds from house to passing store.\n"
            "Gathering with the saints in peace, says Saami, glad they stay—\n"
            "Steeped forever in the hue that never fades away."
        ),
        "explanation_hi": "भीतर संतोष होने से प्रेमी संसार के दरवाज़ों पर याचक नहीं बनता, बल्कि सत्संग में आनंदित रहता है।",
        "explanation_en": "Inward fullness ends desperate begging and centers joy in wholesome company.",
    },
    {
        "uid": "saami_mahabbat_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 148,
        "pdf_page": 657,
        "variants_note": "fn.1 sūraju (sun); Part 2 Mahabbat (Alif) #29",
        "lines_dev": [
            "महबती मशहूरु, लखी छपे कीनकी,",
            "चड़हियो जंहिंजे घर में, आतम अलेहु सूरु,",
            "सामी संतन सां मिली, चेतु कियाईं चूरु,",
            "जीएं नैननि में नूरु, तीएं साक्षी ॾिसी सभु में।",
        ],
        "lines_roman": [
            "mahabatī maśahūru, lakhī chape kīnakī,",
            "caṛhiyo jaṁhiṁje ghara meṁ, ātama alehu sūru,",
            "sāmī saṁtana sāṁ milī, cetu kiyāīṁ cūru,",
            "jīeṁ nainani meṁ nūru, tīeṁ sākṣī ɗisī sabhu meṁ.",
        ],
        "hi": [
            "सच्चा प्रेमी सहज ही जग में प्रकाशित हो जाता है, वह चाहकर भी छुप नहीं सकता,",
            "जिसके हृदय-घर में निर्लिप्त आत्म-सूर्य का उदय हो चुका है।",
            "सामी कहते हैं, संतों से मिलकर उसने अपनी चेतना को उसी में एकरूप कर दिया—",
            "जैसे आँखों में ज्योति रहती है, वैसे ही वह हर किसी में साक्षी प्रभु को देखता है।",
        ],
        "en": [
            "The famed true lover cannot hide even should he try,",
            "Once the spotless sun of Self has risen in his house.",
            "With saints, says Saami, he fused awareness thoroughly inside—",
            "As light fills seeing eyes, he sees the Witness everywhere.",
        ],
        "poetic_hi": (
            "सच्चा प्रेमी छुपे कैसे जब उगता आत्म-सूर,\n"
            "जिसके अंतर-धाम में अलेहु जोत भरपूर;\n"
            "संत-संग मिल चेतना हो गई एकरूप आज—\n"
            "नैनों में ज्यों नूर रहे त्यों साक्षी सब समाज।"
        ),
        "poetic_en": (
            "How could the radiant lover hide once Self's own sun shines bright,\n"
            "Filling every quiet room with clean unbounded light?\n"
            "With saints his mind dissolved inside the calm embracing glow—\n"
            "As sight abides inside the eye, he sees the Witness flow."
        ),
        "explanation_hi": "'नैननि में नूरु'—आँख की ज्योति की तरह साक्षी परमात्मा सब घटों में व्याप्त दिखने लगता है।",
        "explanation_en": "Just as vision fills the eye invisibly, the Witness shines quietly through every being.",
    },
    {
        "uid": "saami_mahabbat_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 148,
        "pdf_page": 657,
        "variants_note": "fn.2 beparvāh (carefree); Part 2 Mahabbat (Alif) #30",
        "lines_dev": [
            "महब्बत जन जे मन, से रहनि निमाणा जग में,",
            "सामी सुपीरिनि जी, सदा पच रखनि,",
            "लाबाली चाली करे, केनो किबरु न कनि,",
            "अगिआ मंझि रहनि, जाण वञाई पांहिंजी।",
        ],
        "lines_roman": [
            "mahabbata jana je mana, se rahani nimāṇā jaga meṁ,",
            "sāmī supīrini jī, sadā paca rakhani,",
            "lābālī cālī kare, keno kibaru na kani,",
            "agiā maṁjhi rahani, jāṇa vañāī pāṁhiṁjī.",
        ],
        "hi": [
            "जिनके हृदय में प्रेम है, वे इस जगत में विनम्र और निरभिमानी रहते हैं,",
            "सामी कहते हैं, सदैव अपने सुंदर प्रियतम की चाह और निष्ठा बनाए रखते हैं।",
            "वे निश्चिंत और बेपरवाह चाल चलते हैं, तनिक भी घमंड नहीं करते,",
            "अपनी चतुरई भुलाकर वे ईश्वर की इच्छा-आज्ञा में स्थित रहते हैं।",
        ],
        "en": [
            "Hearts steeped in love walk humble and plain across the world,",
            "Keeping constant care and trust, says Saami, for the Friend.",
            "Stepping light and carefree without a shred of pride,",
            "Letting cleverness go, they rest inside divine command.",
        ],
        "poetic_hi": (
            "प्रेमी जन संसार में रहें सदा विनीत और मौन,\n"
            "प्रीतम की ही लगन रखें दूजा सोचे कौन;\n"
            "बेपरवाह फकीर-चाल न रत्ती भर अभिमान—\n"
            "चतुराई को खोयकर टिकें आज्ञा-बीच सुजान।"
        ),
        "poetic_en": (
            "Lovers step across this earth with quiet, modest grace,\n"
            "Keeping constant faithfulness before the Beloved's face.\n"
            "Carefree, walking light of heart, immune to proud display—\n"
            "They drop self-will and rest content where higher wills hold sway."
        ),
        "explanation_hi": "सच्ची फ़कीरी ('लाबाली चाल') अहंकार नहीं, बल्कि विनम्रता और प्रभु-आज्ञा में समर्पण से उपजती है।",
        "explanation_en": "Carefree ease grows not from arrogance but from humility and trust in divine will.",
    },
    {
        "uid": "saami_mahabbat_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 149,
        "pdf_page": 658,
        "variants_note": "fn.1 bayānu (account), fn.2 saddu (call), fn.3 gharqu/ḍūbalu (immersed); Part 2 Mahabbat (Alif) #31",
        "lines_dev": [
            "महब्बत जो मज़कूरु, बुधो जंहिं बियाईअ री,",
            "अची तंहिंजे जीअ में, जागिओ भगत अघोरु,",
            "देह ईमानु छॾी करे, थियो गगन में गरकूरु,",
            "हाजिरां हजूरु, सामी ॾिसी सुपरी।",
        ],
        "lines_roman": [
            "mahabbata jo majakūru, budho jaṁhiṁ biyāīa rī,",
            "acī taṁhiṁje jīa meṁ, jāgio bhagata aghoru,",
            "deha īmānu chaɗī kare, thiyo gagana meṁ garakūru,",
            "hājirāṁ hajūru, sāmī ɗisī suparī.",
        ],
        "hi": [
            "जिसने द्वैत छोड़कर प्रेम की दिव्य चर्चा सुन ली,",
            "उसके हृदय में मानो अघोर-भक्ति की गंभीर पुकार जाग उठी।",
            "देह और बाहरी पहचान छोड़कर वह चेतना के आकाश में डूब गया,",
            "और, सामी कहते हैं, सुंदर प्रभु को सर्वत्र प्रत्यक्ष हाज़िर देखता है।",
        ],
        "en": [
            "Whoever heard love's discourse free of any twoness,",
            "Woke devotion's fearless call resounding deep inside.",
            "Leaving bodily trust behind, he plunged into the sky—",
            "Seeing, says Saami, the Lovely One directly face to face.",
        ],
        "poetic_hi": (
            "द्वैत छोड़कर सुन लिया प्रेम-कथा का नाद,\n"
            "जाग उठी अंतर-हृदय भगत-अघोर की दाद;\n"
            "देह-आसक्ति त्यागकर डूबा गगन अपार—\n"
            "हाज़िर-नाज़िर सुंदर प्रभु सामी देखे हर बार।"
        ),
        "poetic_en": (
            "Hearing love's plain discourse swept clear of all division,\n"
            "Fearless devotion's trumpet woke his spirit to precision.\n"
            "Dropping trust in fleeting clay, he vanished in the sky—\n"
            "Beholding the Beloved stand right here before his eye."
        ),
        "explanation_hi": "'गगन में गरकूरु'—देह-भाव के विलय से साधक चेतन आकाश में लीन होकर प्रभु को प्रत्यक्ष देखता है।",
        "explanation_en": "Dropping reliance on the body submerges awareness in the open sky of Presence.",
    },
    {
        "uid": "saami_mahabbat_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Mahabbat (Alif)",
        "book_page": 149,
        "pdf_page": 658,
        "variants_note": "Part 2 Mahabbat (Alif) #32; 3-line sloka",
        "lines_dev": [
            "महबतिनि मज़कूरु, वेही कियो पाण में,",
            "अविद्या जो अंदर मूं, सभु कॾियाऊं सूरु,",
            "हाजिरां हजूरु, सामी ॾिसनि सुपरी।",
        ],
        "lines_roman": [
            "mahabatini majakūru, vehī kiyo pāṇa meṁ,",
            "avidyā jo aṁdara mūṁ, sabhu kaɗiyāūṁ sūru,",
            "hājirāṁ hajūru, sāmī ɗisani suparī.",
        ],
        "hi": [
            "सच्चे प्रेमियों ने बैठकर आपस में सत्य का स्मरण-चर्चा किया,",
            "और भीतर से अविद्या की सारी पीड़ा को जड़ से निकाल फेंका।",
            "सामी कहते हैं, वे अब सुंदर प्रियतम को सर्वत्र प्रत्यक्ष उपस्थित देखते हैं।",
        ],
        "en": [
            "Lovers sat together sharing quiet tales of truth,",
            "Drawing every thorn of ignorance cleanly from within.",
            "Now, says Saami, they see the lovely Lord right face to face.",
        ],
        "poetic_hi": (
            "प्रेमियों ने मिल बैठ की सत्य-चर्चा भरपूर,\n"
            "भीतर से अविद्या का सब काट फेंका शूल;\n"
            "अब सामी हर घड़ी उन्हें दरस होत साक्षात—\n"
            "हाज़िर-नाज़िर सुंदर प्रभु दिखें दिवस और रात।"
        ),
        "poetic_en": (
            "Gathering closely, lovers spoke quiet words of truth,\n"
            "Pulling out illusion's deep and nagging aching tooth.\n"
            "Everywhere they look, says Saami, vision greets their eye—\n"
            "The Beloved standing manifest beneath the open sky."
        ),
        "explanation_hi": "प्रेमियों की चर्चा ('मज़कूरु') मन से अविद्या की पीड़ा निकालकर प्रत्यक्ष प्रभु-दर्शन कराती है।",
        "explanation_en": "Fellowship in truth clears ignorance's ache so the Beloved stands plain everywhere.",
    },
]
