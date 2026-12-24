#!/usr/bin/env python3
"""Batch 5.4a: Agyani (Alif) #1-21 (san_0570.pdf pp.120-126, book pp.105-111).

Adds Chapter 8 ('agyani', UID 'saami_ang_08_agyani', id=8) so existing live
chapter UIDs remain 100% stable. Visually proofed from high-resolution
san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META = {
    "uid": "saami_ang_08_agyani",
    "genre": "agyani",
    "genre_label": "अज्ञानी (अलिफ़/बे)",
    "id": 8,
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "अज्ञान की नींद, भीतर का दीपक और आत्म-जागृति (भाग 1, अलिफ़ श्लोक 1–21)",
    "theme_en": "Sleep of Ignorance, the Inner Lamp and Awakening (Part 1, Alif Slokas 1–21)",
    "tags": ["agyani", "ignorance", "advaita", "vedanta", "awakening", "part-1"],
    "source_ref": "san_0570 Part 1, book pp. 105–111 (PDF pp. 120–126), Agyani (Alif) #1–21",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अज्ञानी अलिफ़, श्लोक 1–21)\n"
        "1. **पांडित्य का अचरज और आदि घर की विस्मृति (1–6)**: हीरे-मोती को परखकर भी अपने आपे को गँवा देना सबसे बड़ा अचरज है; घर में दीपक जलता है पर अज्ञानी उसकी ओर देखता तक नहीं।\n"
        "2. **असली सामी कस्तूरी-मृग व अपनी छाया का डर (7–12)**: यहाँ #8 में *san_0570* का प्रामाणिक सिंधी कस्तूरी-मृग श्लोक मिलता है—जो बाहर भटकने की अपेक्षा अविद्या का पट खोलने का सीधा उपदेश देता है।\n"
        "3. **दसों द्वार, कुंभी नरक की चेतावनी और निष्पक्ष साक्षी (13–21)**: साधु-संगत छोड़कर अहंकार में जलने से लेकर एक पल में सृष्टि समेटने वाले अगम पुरुष, दसों द्वार खोलने की युक्ति और 'थालिसु' (निष्पक्ष साक्षी) बनकर जीने तक की यात्रा वर्णित है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_alif_001",
        "sloka_num": 1,
        "orig_sloka_num": 1,
        "sub_section": "Agyani (Alif)",
        "book_page": 105,
        "pdf_page": 120,
        "variants_note": "opens Chapter 8 (Agyani / संदेह-अज्ञान); biting irony against the proud pandit",
        "lines_dev": [
            "अचरजु हिकु आहे, सामीअ खे हिन जीअ जो,",
            "ॻियानी पंडितु थी करी, तो सभ खे समुझाई,",
            "हीरा, माणक, मोती, परखी मुल्ह पाई,",
            "वेठो विञाई, पाणु पुंहिंजो पाण में।",
        ],
        "lines_roman": [
            "acaraju hiku āhe, sāmīa khe hina jīa jo,",
            "ɠiyānī paṁḍitu thī karī, to sabha khe samujhāī,",
            "hīrā, māṇaka, motī, parakhī mulha pāī,",
            "veṭho viñāī, pāṇu puṁhiṁjo pāṇa meṁ.",
        ],
        "hi": [
            "सामी को इस जीव पर एक भारी अचरज होता है—",
            "कि ज्ञानी और पंडित बनकर यह सबको उपदेश देता-समझाता फिरता है,",
            "हीरे, माणिक और मोतियों तक की परख कर उनकी कीमत आंकता है,",
            "पर भीतर ही भीतर बैठे अपने अमूल्य आपे को गँवा रहा है!",
        ],
        "en": [
            "Saami feels one great wonder about this living soul:",
            "Posing as a learned scholar, he lectures everyone around;",
            "Appraising diamonds, rubies, and pearls with expert eyes—",
            "Yet sitting right here losing his very own Self inside!",
        ],
        "poetic_hi": (
            "सामी को इस जीव पर भारी अचरज आता है—\n"
            "ज्ञानी पंडित बन सबको बैठ समझाता है;\n"
            "हीरा-माणिक-मोती सबकी कीमत जोड़े—\n"
            "पर खुद के भीतर अपना आपा ही खोता है!"
        ),
        "poetic_en": (
            "One sharp astonishment grips Saami watching this strange soul:\n"
            "Playing wise professor, preaching how to reach the goal;\n"
            "Pricing diamonds, pearls, and rubies down to every grain—\n"
            "Yet sitting home misplacing his own Self again."
        ),
        "explanation_hi": "'अज्ञानी' प्रकरण की पहली ही चोट कितनी सटीक है—बाहर के रत्नों और शास्त्रों का जानकार अपने ही भीतर के सबसे बड़े रत्न से अनजान बैठा है।",
        "explanation_en": "Opening Agyani with gentle irony: the expert appraiser of jewels misses the single priceless jewel sitting right inside himself.",
    },
    {
        "uid": "saami_agyani_alif_002",
        "sloka_num": 2,
        "orig_sloka_num": 2,
        "sub_section": "Agyani (Alif)",
        "book_page": 105,
        "pdf_page": 120,
        "variants_note": "fn.1 विसरोवारा = forgetful; 'अनीतु घाटु घड़ी' = crossing the undivided ford instantly",
        "lines_dev": [
            "विसनि कों विसरी, वियो आदी घरु पांहिंजो,",
            "सामी पिया समुझ री, कलपित मंझि करी,",
            "कंहिं गुरमुख लधो ॻियात सां, अनीतु घाटु घड़ी,",
            "सो अची कीन फिरी, जनम मरण जी ॾुख में।",
        ],
        "lines_roman": [
            "visani koṁ visarī, viyo ādī gharu pāṁhiṁjo,",
            "sāmī piyā samujha rī, kalapita maṁjhi karī,",
            "kaṁhiṁ guramukha ladho ɠiyāta sāṁ, anītu ghāṭu ghaṛī,",
            "so acī kīna phirī, janama maraṇa jī ɗukha meṁ.",
        ],
        "hi": [
            "भूल-विसर जाने से वह अपने आदि मूल घर को ही भूल बैठा,",
            "सामी कहते हैं, बिना समझ के वह कल्पना के भीतर जा गिरा,",
            "किसी गुरमुख ने सच्चे ज्ञान से क्षण भर में वह अद्वैत घाट पा लिया—",
            "वह फिर कभी लौटकर जन्म-मरण के दुख में नहीं पड़ा।",
        ],
        "en": [
            "Through sheer forgetfulness, he lost sight of his original home,",
            "Tumbling blindly into fancy without insight, says Saami;",
            "Yet some Gurmukh reached the undivided ford through true knowing—",
            "And never returned again into birth-and-death's pain.",
        ],
        "poetic_hi": (
            "बिसर जाने से अपना आदि घर ही भूल गया,\n"
            "सामी! बिन समझ कल्पना के जाल में फँस गया;\n"
            "किसी गुरमुख ने ज्ञान से पल में घाट पा लिया—\n"
            "फिर जनम-मरण के दुख में लौट न आया!"
        ),
        "poetic_en": (
            "Forgetting all, he wandered far from his primal home,\n"
            "Tumbling blind through fancy where anxious creatures roam.\n"
            "One Gurmukh found the Timeless Ford inside an hour's grace—\n"
            "Never turning back again to birth-and-death's sad place."
        ),
        "explanation_hi": "'वियो आदी घरु पांहिंजो'—हमारा भटकाव केवल अपने असली घर को भूल जाने का नाम है; गुरमुख ज्ञान से उसे क्षण भर में पा लेता है।",
        "explanation_en": "Wandering begins only with forgetting our primal home; knowledge returns the Gurmukh across the ford for good.",
    },
    {
        "uid": "saami_agyani_alif_003",
        "sloka_num": 3,
        "orig_sloka_num": 3,
        "sub_section": "Agyani (Alif)",
        "book_page": 105,
        "pdf_page": 120,
        "variants_note": "paired with #2; 'विसाह' (trust) replaces 'ॻियात' (knowledge)",
        "lines_dev": [
            "विसनि कों विसरी, वियो आदी घरु पांहिंजो,",
            "सामी पिया संसार जी, कलपित मंझि करी,",
            "विरले कंहिं विसाह सां, लधो घाटु घड़ी,",
            "अची कीन फिरी, सो जनम मरण जी ॾुख में।",
        ],
        "lines_roman": [
            "visani koṁ visarī, viyo ādī gharu pāṁhiṁjo,",
            "sāmī piyā saṁsāra jī, kalapita maṁjhi karī,",
            "virale kaṁhiṁ visāha sāṁ, ladho ghāṭu ghaṛī,",
            "acī kīna phirī, so janama maraṇa jī ɗukha meṁ.",
        ],
        "hi": [
            "भूलकर उसने अपना आदि घर विसार दिया,",
            "सामी कहते हैं, वह संसार की कल्पना में जा फँसा,",
            "किसी विरले ने अटूट विश्वास से घड़ी भर में ही वह घाट खोज लिया—",
            "और फिर जन्म-मरण के दुख में कभी लौटकर नहीं आया।",
        ],
        "en": [
            "Slipping into oblivion, he forgot his first true house,",
            "Dropping deep inside the world's imagined play, says Saami;",
            "Only some rare soul found the crossing quickly through trust—",
            "And never came circling back to birth and death's grief.",
        ],
        "poetic_hi": (
            "विसर कर अपना आदि घर ही खो बैठे,\n"
            "सामी! जग की कल्पना के भीतर जा बैठे;\n"
            "किसी विरले ने भरोसे से पल में घाट पाया—\n"
            "फिर जनम-मरण के दुख में कभी न लौट आया!"
        ),
        "poetic_en": (
            "Lost in forgetfulness, he mislaid his very first door,\n"
            "Dropping down inside the world's imagined floor.\n"
            "One rare heart crossed straight over by faith within a breath—\n"
            "Never coming back again to circle birth and death."
        ),
        "explanation_hi": "#2 में ज्ञान ('ॻियात') और #3 में विश्वास ('विसाह')—सामी दोनों को एक ही घाट तक पहुँचाने वाले समान मार्ग बताते हैं।",
        "explanation_en": "Slokas #2 and #3 pair knowing ('ɠiyāta') and trust ('visāha') as twin tickets across the very same ford.",
    },
    {
        "uid": "saami_agyani_alif_004",
        "sloka_num": 4,
        "orig_sloka_num": 4,
        "sub_section": "Agyani (Alif)",
        "book_page": 106,
        "pdf_page": 121,
        "variants_note": "apparatus variants: 'अची (को)', 'मटाए (को)'; 'दीवाननि जान' = like madmen",
        "lines_dev": [
            "विञायो वसी, पाणु पुंहिंजो पाण में,",
            "दीवाननि जान देस में, फ़ोली ऐं फ़सी,",
            "ॾियो बारी घर में, सामी कीन ॾिसी,",
            "अचिनि संत हसी, त तपति मिटी मन जी।",
        ],
        "lines_roman": [
            "viñāyo vasī, pāṇu puṁhiṁjo pāṇa meṁ,",
            "dīvānani jāna desa meṁ, pholī aiṁ phasī,",
            "ɗiyo bārī ghara meṁ, sāmī kīna ɗisī,",
            "acini saṁta hasī, ta tapati miṭī mana jī.",
        ],
        "hi": [
            "अपने ही भीतर बसते हुए उसने स्वयं को गँवा दिया,",
            "दीवानों की भाँति देश भर में भटकता और उलझता फिरता है,",
            "घर में दीपक जल रहा है फिर भी, सामी कहते हैं, वह देखता नहीं—",
            "जब संत कृपा-हिस्सा देकर हँसते हैं, तब मन की सारी जलन मिट जाती है।",
        ],
        "en": [
            "Living right inside himself, he still misplaced his Self,",
            "Roving and snarling across lands like one gone mad;",
            "Though a lamp burns inside the house, he sees nothing, says Saami—",
            "When saints smile down with grace, the mind's fever dies away.",
        ],
        "poetic_hi": (
            "अपने भीतर बसकर भी खुद को ही खो दिया,\n"
            "दीवाने सा देश भर में भटककर फँस गया;\n"
            "घर में दीपक जल रहा पर सामी देख न पाए—\n"
            "संत मुस्कराकर मिलें तो मन की तपन मिट जाए!"
        ),
        "poetic_en": (
            "Dwelling right inside himself, he lost himself forlorn,\n"
            "Wandering madly country-wide, tangled up and torn.\n"
            "Inside the house a bright lamp burns—still he sees no ray;\n"
            "Let saints arrive with smiling grace, and heat melts clean away."
        ),
        "explanation_hi": "'ॾियो बारी घर में'—अज्ञान अँधेरा नहीं है; जलते हुए दीपक की तरफ़ आँखें बंद किए रहने की आदत है।",
        "explanation_en": "Ignorance is not a missing lamp—it is keeping the eyes shut right inside a brightly lit house.",
    },
    {
        "uid": "saami_agyani_alif_005",
        "sloka_num": 5,
        "orig_sloka_num": 5,
        "sub_section": "Agyani (Alif)",
        "book_page": 106,
        "pdf_page": 121,
        "variants_note": "fn.1-2 गरब = अहंकार; fn.3 वरिनि = दई कनि; fn.4 सराइनि = पारातो ॾिनि (self-praise)",
        "lines_dev": [
            "सारो जॻु परसनु, रहे गरब गुमान में,",
            "वरिनि सराइनि समुझ री, मन में करे मनन,",
            "कोड़िनि में को हिकड़ो, सामी जाॻियो जनु,",
            "सो जाणी हिकड़ो ई, हले कीन हुकुम री।",
        ],
        "lines_roman": [
            "sāro jaɠu parasanu, rahe garaba gumāna meṁ,",
            "varini sarāini samujha rī, mana meṁ kare manana,",
            "koṛini meṁ ko hikaṛo, sāmī jāɠiyo janu,",
            "so jāṇī hikaṛo ī, hale kīna hukuma rī.",
        ],
        "hi": [
            "सारा जगत अपने गर्व और अभिमान में प्रसन्न फूला रहता है,",
            "बिना सच्ची समझ के लोग मन में अपनी ही बड़ाई और गुनगान करते हैं,",
            "सामी कहते हैं, करोड़ों में कोई एक ही जन जागता है—",
            "जो केवल एक को जानकर उसके हुक्म के बिना एक कदम नहीं चलता।",
        ],
        "en": [
            "The whole world swells pleased inside arrogance and pride,",
            "Praising itself without insight in private daydreams;",
            "Only one soul in millions truly wakes, says Saami—",
            "Knowing the One alone, never stepping outside His command.",
        ],
        "poetic_hi": (
            "सारा जग गरब-गुमान में फूला फिरता है,\n"
            "बिन समझे मन में अपनी ही तारीफ़ करता है;\n"
            "करोड़ों में कोई एक ही जागा सामी—\n"
            "एक को जान हुक्म बिना कदम नहीं रखता है!"
        ),
        "poetic_en": (
            "All the world glows satisfied inside its coat of pride,\n"
            "Cheering itself blindly with hollow praise inside.\n"
            "One seeker in ten million wakes to see the single One—\n"
            "Walking never once outside the Will by which all's done."
        ),
        "explanation_hi": "'हले कीन हुकुम री'—सच्चा ज्ञान अहंकार को नहीं फुलाता, बल्कि प्रत्येक कदम को परमात्मा के हुक्म से जोड़ देता है।",
        "explanation_en": "True awakening flattens pride and aligns every single footstep quietly with the Divine Will.",
    },
    {
        "uid": "saami_agyani_alif_006",
        "sloka_num": 6,
        "orig_sloka_num": 6,
        "sub_section": "Agyani (Alif)",
        "book_page": 106,
        "pdf_page": 121,
        "variants_note": "vivid wave-drowning imagery & turning straight toward 'जॻदीस' (Lord of the World)",
        "lines_dev": [
            "बॾनि खे बोड़े, थी सामी लहर समुंदर जी,",
            "तिन खे चवे कीनकी, जे संमत छॾिया छोड़े,",
            "विना मुंहं मोड़े, जॻत तों जॻदीस ॾे।",
        ],
        "lines_roman": [
            "baɗani khe boṛe, thī sāmī lahara samuṁdara jī,",
            "tina khe cave kīnakī, je saṁmata chaɗiyā choṛe,",
            "vinā muṁhaṁ moṛe, jaɠata toṁ jaɠadīsa ɗe.",
        ],
        "hi": [
            "सागर की लहर बनकर, सामी कहते हैं, यह संसार डूबते हुओं को और डुबोता है,",
            "पर जो लोग अपनी उलटी जिद और संगति छोड़ चुके हैं, उनसे वह कुछ नहीं कहता—",
            "वे जगत से मुँह मोड़े बिना नहीं रहते, सीधा जगदीश की ओर देखते हैं।",
        ],
        "en": [
            "Rising like an ocean wave, says Saami, it drowns the already sinking,",
            "Yet says nothing at all to those who dropped false notions;",
            "Without hesitation they turn their faces from the world toward the Lord of the World.",
        ],
        "poetic_hi": (
            "सागर की लहर बन सामी डूबतों को डुबोती है,\n"
            "पर जिन्होंने जिद छोड़ दी उन्हें कुछ न कहती है;\n"
            "बिन देर लगाए मुँह जगत से मोड़ते हैं—\n"
            "वे सीधी नज़र जगदीश पर धरते हैं!"
        ),
        "poetic_en": (
            "Swelling like a sea-wave, it pulls the sinking down,\n"
            "Yet never lays a hand on those who dropped false views to drown.\n"
            "Turning their whole gaze clean off the bustling world's floor,\n"
            "They look directly to the Lord forevermore."
        ),
        "explanation_hi": "'जॻत तों जॻदीस ॾे'—तीन ही पंक्तियों का सघन श्लोक! केवल एक दिशा-परिवर्तन: जगत से जगदीश की ओर मुँह मोड़ लेना।",
        "explanation_en": "A crisp three-line gem: drop stale attachments and shift your gaze straight from world ('jaɠata') to Lord ('jaɠadīsa').",
    },
    {
        "uid": "saami_agyani_alif_007",
        "sloka_num": 7,
        "orig_sloka_num": 7,
        "sub_section": "Agyani (Alif)",
        "book_page": 107,
        "pdf_page": 122,
        "variants_note": "fn.1 दिरिसटि = नज़र (vision); whole world dances inside the palace of mind",
        "lines_dev": [
            "सारो जॻु नचे, तो मन जी महलात में,",
            "अठई पहर अंदर में, तो बिना बाह मचे,",
            "कोड़िनि में को हिकड़ो, बला कों बचे,",
            "जंहिंखे दिरिसटि अचे, सामी सूरज सर लथे।",
        ],
        "lines_roman": [
            "sāro jaɠu nace, to mana jī mahalāta meṁ,",
            "aṭhaī pahara aṁdara meṁ, to binā bāha mace,",
            "koṛini meṁ ko hikaṛo, balā koṁ bace,",
            "jaṁhiṁkhe dirisaṭi ace, sāmī sūraja sara lathe.",
        ],
        "hi": [
            "यह सारा जगत तेरे अपने ही मन के महल में नाच रहा है,",
            "आठों पहर भीतर ही भीतर तेरे बिना यह आग धधकती रहती है,",
            "करोड़ों में कोई एक ही इस महा-बला से बच निकलता है—",
            "जिसे, सामी कहते हैं, दृष्टि मिल जाए और ज्ञान का सूर्य भीतर उदय हो जाए।",
        ],
        "en": [
            "This entire world dances right inside your mind's own palace,",
            "All eight watches a fire burns indoors without end;",
            "Only one in millions slips free of that affliction—",
            "The one whose eye opens, says Saami, where the inner sun rises.",
        ],
        "poetic_hi": (
            "सारा जग तेरे मन के महल में नाचता है,\n"
            "आठों पहर अंदर बिन आग धुआँ-ताप मचता है;\n"
            "करोड़ों में कोई एक इस बला से बचता सामी—\n"
            "जिसकी नज़र खुले, वहीं सूरज उगता है!"
        ),
        "poetic_en": (
            "The whole bright world goes dancing inside your own mind's hall,\n"
            "All eight watches burning steadily without a spark at all.\n"
            "One soul in millions steps untouched beyond that sweeping plight—\n"
            "The moment inner sight unlocks and wakes the morning light."
        ),
        "explanation_hi": "'तो मन जी महलात में'—दुनिया का पूरा मेला बाहर की सड़क पर नहीं, मन के महल में ही नाच रहा है; दृष्टि खुलते ही सूरज चढ़ जाता है।",
        "explanation_en": "Every spectacle parades inside the palace of thought; one honest ray of sight brings dawn.",
    },
    {
        "uid": "saami_agyani_alif_008",
        "sloka_num": 8,
        "orig_sloka_num": 8,
        "sub_section": "Agyani (Alif)",
        "book_page": 107,
        "pdf_page": 122,
        "variants_note": "AUTHENTIC san_0570 Kasturi-Mrig (musk-deer) sloka! (Distinct from rejected pasted Kabir misattribution); fn.2 नाभ = दन (navel)",
        "lines_dev": [
            "अण हूंदी बोली, विझो जीअ भरम में,",
            "जीअं कस्तूरी नाभ में, मुरघ बाहर फोली,",
            "अविद्या पटु खोली, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "aṇa hūṁdī bolī, vijho jīa bharama meṁ,",
            "jīaṁ kastūrī nābha meṁ, muragha bāhara pholī,",
            "avidyā paṭu kholī, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "असत् और कोरी बात से तूने इस जीव को भ्रम में डाल रखा है,",
            "जैसे कस्तूरी तो नाभि में ही बसी होती है पर हिरन उसे बाहर खोजता फिरता है,",
            "सामी कहते हैं, अविद्या का परदा खोलकर देखने पर तो कोई भिन्नता नहीं दिखती!",
        ],
        "en": [
            "By empty, un-existent talk you cast the soul into doubt,",
            "Just like the musk deer searching outside for the musk in his own navel;",
            "Once you open the veil of ignorance, says Saami, nothing separate remains!",
        ],
        "poetic_hi": (
            "अनहोनी बातों से जीव भरम में डाल दिया,\n"
            "कस्तूरी नाभि में हो, पर मृग बाहर ढूंढ़ता रहा;\n"
            "अविद्या का परदा खोल सामी जब देखे—\n"
            "तो बाहर-भीतर कुछ अलग नज़र न आया!"
        ),
        "poetic_en": (
            "With unreal chatter, fool, you threw the soul inside a haze,\n"
            "Like the musk-deer hunting bushes for the scent his navel lays.\n"
            "Draw open ignorance's curtain right before your face—\n"
            "And nothing separate stands outside in any place."
        ),
        "explanation_hi": "यह *san_0570* का प्रामाणिक सिंधी कस्तूरी-मृग श्लोक है (कबीर की प्रसिद्ध साखी से अलग स्वतंत्र रचना)। संदेश एक ही है: खोजना बंद कर अविद्या का परदा खोल दें।",
        "explanation_en": "An authentic Sindhi musk-deer sloka in san_0570 (distinct from Kabir's Hindi sakhi): stop searching the woods and simply pull back ignorance's curtain.",
    },
    {
        "uid": "saami_agyani_alif_009",
        "sloka_num": 9,
        "orig_sloka_num": 9,
        "sub_section": "Agyani (Alif)",
        "book_page": 107,
        "pdf_page": 122,
        "variants_note": "apparatus variants: पछाउ/पचानु (को, गिया), पांहिंजो तो (गर), चए तो (गर); child-shadow + mirage",
        "lines_dev": [
            "जनमे ऐं मरे, तो भुली जीअ भरम में,",
            "जीअं पाछो पांहिंजो, ॾिसी बारु ॾरे,",
            "सुपने में सामी चए, नाना रूप धरे,",
            "वेठो सिधु करे, मिरग तिरिशना जी जल खे।",
        ],
        "lines_roman": [
            "janame aiṁ mare, to bhulī jīa bharama meṁ,",
            "jīaṁ pācho pāṁhiṁjo, ɗisī bāru ɗare,",
            "supane meṁ sāmī cae, nānā rūpa dhare,",
            "veṭho sidhu kare, miraga tiriśanā jī jala khe.",
        ],
        "hi": [
            "भ्रम में भटकता यह जीव बार-बार जन्मता और मरता मानता रहता है,",
            "जैसे कोई छोटा बच्चा अपनी ही परछाई देखकर डर जाए,",
            "सामी कहते हैं, सपने की भाँति वह नाना रूप धारण करता है—",
            "और बैठकर मृगतृष्णा के झूठे जल को ही सच सिद्ध करता रहता है!",
        ],
        "en": [
            "Lost in doubt, this soul imagines endless birth and death,",
            "Like a young child startled by his very own shadow;",
            "Taking on dream-like shapes one after another, says Saami—",
            "He sits busy proving desert mirage water to be real.",
        ],
        "poetic_hi": (
            "भरम में भूला जीव जनमे और मरे रोज़,\n"
            "बच्चे सा अपनी परछाई देख डर जाए रे;\n"
            "सपने में सामी नाना रूप धरता रहे—\n"
            "और मृगतृष्णा के जल को सच मान बैठ जाए रे!"
        ),
        "poetic_en": (
            "Bewildered in illusion, birth and death chase round and round,\n"
            "Like a frightened toddler staring at his shadow on the ground.\n"
            "Wearing endless dream-masks through the shifting show,\n"
            "He argues desert mirage water really starts to flow."
        ),
        "explanation_hi": "कितना कोमल उदाहरण है—'पाछो पांहिंजो, ॾिसी बारु ॾरे'। हमारा समूचा भव-भय अपनी ही परछाई से चौंके हुए बालक जैसा है।",
        "explanation_en": "Our dread of rebirth resembles a child jumping at his own shadow while insisting a mirage holds water.",
    },
    {
        "uid": "saami_agyani_alif_010",
        "sloka_num": 10,
        "orig_sloka_num": 10,
        "sub_section": "Agyani (Alif)",
        "book_page": 108,
        "pdf_page": 123,
        "variants_note": "fn.1 सुरजहा = सुचेत/आज़ाद; lighting a lamp inside yet staying blind vs calm awakened few",
        "lines_dev": [
            "सामी सईंअणी, भुला जीअ भरम में,",
            "वतनि खिज ख़ुशीअ सां, आतम धनु ॾई,",
            "ॾियो बारी घर में, ॾिसनि न बिही,",
            "विरला जन केंई, सुरजहा रहनि सिया में।",
        ],
        "lines_roman": [
            "sāmī saīṁaṇī, bhulā jīa bharama meṁ,",
            "vatani khija khuśīa sāṁ, ātama dhanu ɗaī,",
            "ɗiyo bārī ghara meṁ, ɗisani na bihī,",
            "viralā jana keṁī, surajahā rahani siyā meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सभी जीव भ्रम में भटक गए हैं,",
            "वे प्रसन्नता से अपना आत्म-धन गँवाते घूमते रहते हैं,",
            "घर में दीपक जलाकर भी वे ठहरकर उसे नहीं देखते—",
            "केवल कोई विरले जन ही सुचेत होकर शांत समता में टिके रहते हैं।",
        ],
        "en": [
            "All living souls stray lost inside illusion, says Saami,",
            "Cheerfully wandering around giving away their Self-wealth;",
            "Even with a lamp lit in the house, they never pause to look—",
            "Only a rare few stay awake and free in serene poise.",
        ],
        "poetic_hi": (
            "सामी! सब जीव भरम में भूले डोलते हैं,\n"
            "खुशी-खुशी अपना आतम-धन बाँट खोते हैं;\n"
            "घर में दीया जलाकर भी रुककर न देखते—\n"
            "कोई विरले ही सुचेत हो शांति में जीते हैं!"
        ),
        "poetic_en": (
            "All beings stroll distracted through illusion's fog, says Saami,\n"
            "Happily squandering away their soul's own wealth so freely.\n"
            "A bright lamp flickers right indoors—still none pauses to see;\n"
            "A rare few stay wide-awake, serene, alert, and free."
        ),
        "explanation_hi": "'ॾियो बारी घर में, ॾिसनि न बिही'—जहाँ विरले सुचेत जन शांत बैठकर भीतर देखते हैं, वहाँ भीड़ बाहर की खुशी में आत्म-धन लुटाती फिरती है।",
        "explanation_en": "Most people rush gladly through the door away from the lit lamp; rare awake souls sit quietly still and see.",
    },
    {
        "uid": "saami_agyani_alif_011",
        "sloka_num": 11,
        "orig_sloka_num": 11,
        "sub_section": "Agyani (Alif)",
        "book_page": 108,
        "pdf_page": 123,
        "variants_note": "all eight watches wandering blind vs glimpsing the joy of true Form",
        "lines_dev": [
            "अठई पहर वञनि, ता भुली जीअ भरम में,",
            "ॿनी ॾई पाण खे, नाना ॾुख सहनि,",
            "माणक देह अमोल जो, मरमु न रखनि मनि,",
            "के लखाया लहनि, सामी सुख सरूप जो।",
        ],
        "lines_roman": [
            "aṭhaī pahara vañani, tā bhulī jīa bharama meṁ,",
            "ɓanī ɗaī pāṇa khe, nānā ɗukha sahani,",
            "māṇaka deha amola jo, maramu na rakhani mani,",
            "ke lakhāyā lahani, sāmī sukha sarūpa jo.",
        ],
        "hi": [
            "आठों पहर ये जीव भ्रम में भटकते हुए बिता देते हैं,",
            "स्वयं ही अपने को बाँधकर ये नाना दुख सहते हैं,",
            "अमूल्य माणक-देह का सच्चा मर्म मन में नहीं रखते—",
            "सामी कहते हैं, कोई विरले ही जागकर स्वरूप के सुख का दर्शन पा लेते हैं।",
        ],
        "en": [
            "All eight watches they spend drifting lost in doubt,",
            "Tying themselves up, they suffer sorrow after sorrow;",
            "Keeping no inkling of this priceless ruby body's worth—",
            "Only a few glimpse, says Saami, the bliss of true Being.",
        ],
        "poetic_hi": (
            "आठों पहर भरम में यूं ही गँवाते जाते,\n"
            "खुद को बाँध-बाँध कर नाना दुख उठाते;\n"
            "अमोल माणक-देह का मर्म मन में न रखें—\n"
            "कोई विरले सामी निज रूप का सुख पाते!"
        ),
        "poetic_en": (
            "Spending all eight watches lost inside illusion's maze,\n"
            "Binding their own wrists to bear endless heavy days.\n"
            "Blind to the ruby secret of this rare human clay—\n"
            "Only a few behold the bliss of true Being's ray."
        ),
        "explanation_hi": "'ॿनी ॾई पाण खे'—कोई जेलर बाहर से नहीं आया; हमने ही स्वयं को बाँधा है और आठों पहर रो रहे हैं।",
        "explanation_en": "No jailer locked us in—we tied our own wrists while overlooking the ruby inside our own chest.",
    },
    {
        "uid": "saami_agyani_alif_012",
        "sloka_num": 12,
        "orig_sloka_num": 12,
        "sub_section": "Agyani (Alif)",
        "book_page": 108,
        "pdf_page": 123,
        "variants_note": "vivid image of brave lovers trampling the heavy ghost of illusion underfoot",
        "lines_dev": [
            "अण हूंदी लॻि लॻी, कोड़िनि वधा कीतरा,",
            "जीअं बचाओ पांहिंजो, ती भारी भूॻ लॻी,",
            "लताड़ी लतन सां, के आशिक़ लंघिया अॻी,",
            "अनीत जोति जॻी, सामी जंहिंजी घर में।",
        ],
        "lines_roman": [
            "aṇa hūṁdī laɠi laɠī, koṛini vadhā kītarā,",
            "jīaṁ bacāo pāṁhiṁjo, tī bhārī bhūɠa laɠī,",
            "latāṛī latana sāṁ, ke āśiqa laṁghiyā aɠī,",
            "anīta joti jaɠī, sāmī jaṁhiṁjī ghara meṁ.",
        ],
        "hi": [
            "असत् झगड़ों और मोह में लगकर करोड़ों लोग बँधते चले गए,",
            "अपने आप को बचाने की होड़ में और भारी भोग-बोझ उन पर चढ़ गया,",
            "पर कुछ सच्चे आशिक़ उसे पैरों से रौंदकर आगे निकल गए—",
            "सामी कहते हैं, जिनके घर के भीतर अद्वैत ज्योति जल उठी!",
        ],
        "en": [
            "Snared in hollow attachments, how many millions got tied down,",
            "Trying to guard themselves, heavier craving swept over them;",
            "Yet bold lovers trampled it underfoot and strode straight past—",
            "Those in whose house, says Saami, the undivided Flame blazed.",
        ],
        "poetic_hi": (
            "झूठी उलझनों में करोड़ों बंधते ही गए,\n"
            "खुद को बचाने में भारी भोग सिर पर आए;\n"
            "सच्चे आशिक़ पैरों तले रौंद आगे बढ़ गए—\n"
            "सामी! जिनके घर भीतर अखंड जोत जग गए!"
        ),
        "poetic_en": (
            "Snared in empty attachments, millions stumbled down the track,\n"
            "Hoarding safety piled a heavier boulder on their back.\n"
            "Yet fearless lovers stamped it flat and marched cleanly ahead—\n"
            "Where the Undivided Flame shines indoors warm and red."
        ),
        "explanation_hi": "'लताड़ी लतन सां'—अज्ञानी उलझन से डरता है, आशिक़ उसे पैरों तले कुचलकर आगे बढ़ जाता है; तब घर में अखंड ज्योति जलती है।",
        "explanation_en": "Fear doubles the snare; fearless lovers step straight over it and kindle the timeless lamp indoors.",
    },
    {
        "uid": "saami_agyani_alif_013",
        "sloka_num": 13,
        "orig_sloka_num": 13,
        "sub_section": "Agyani (Alif)",
        "book_page": 109,
        "pdf_page": 124,
        "variants_note": "fn.1 कुंभी नरक = potter's kiln hell; warning against leaving holy company for ego",
        "lines_dev": [
            "जिनिन उतारी, निगाह साध संगत तों,",
            "सामी लॻी तिन खे, ख़ुदी ख़ुआरी,",
            "जीअंदे जलनि जॻ में, अंधा ओ विचारी,",
            "मोटी अधिकारी, तीड़ा कुंभी नरक जा।",
        ],
        "lines_roman": [
            "jinina utārī, nigāha sādha saṁgata toṁ,",
            "sāmī laɠī tina khe, khudī khuārī,",
            "jīaṁde jalani jaɠa meṁ, aṁdhā o vicārī,",
            "moṭī adhikārī, tīṛā kuṁbhī naraka jā.",
        ],
        "hi": [
            "जिन्होंने साधु-संगत पर से अपनी दृष्टि हटा ली,",
            "सामी कहते हैं, उन्हें अहंकार और बदहाली ने आ घेरा,",
            "वे बेचारे अंधे जीते-जी इसी जगत में जलते रहते हैं—",
            "और अंततः कुम्हार की भट्टी जैसे कुंभी नरक के अधिकारी बन जाते हैं।",
        ],
        "en": [
            "Those who lowered their gaze away from the company of saints,",
            "Fell straight into ego and bitter ruin, says Saami;",
            "Those poor blind ones burn alive right here in the world—",
            "Earning themselves the kiln-fire pit of Kumbhi hell.",
        ],
        "poetic_hi": (
            "जिन्होंने साधु-संग से अपनी नज़र हटा ली,\n"
            "सामी! उन्हें अहंकार और ख्वारी ने खा ली;\n"
            "जीते-जी जग में जलते बेचारे अंधे लोग—\n"
            "कुंभी नरक की भट्टी में खुद राह बना ली!"
        ),
        "poetic_en": (
            "All who turned their eyes away from humble saints' embrace,\n"
            "Met bitter pride and wretchedness right in their own place.\n"
            "Poor blind souls burning right alive amid the worldly roar—\n"
            "Booking seats beside the kiln of Kumbhi hell's dark door."
        ),
        "explanation_hi": "'जीअंदे जलनि जॻ में'—कुंभी नरक केवल मरने के बाद की कथा नहीं; साधु-संग छोड़कर अहंकार की भट्टी में जीते-जी जलना ही असली नरक है।",
        "explanation_en": "Dropping saintly company ignites the kiln of ego right here while still alive.",
    },
    {
        "uid": "saami_agyani_alif_014",
        "sloka_num": 14,
        "orig_sloka_num": 14,
        "sub_section": "Agyani (Alif)",
        "book_page": 109,
        "pdf_page": 124,
        "variants_note": "fn.2 अरुझेई = उलझे; fn.3 फोक = मुफ़्त/अजायो; fn.4 सुरजी = समुझी; drinking cup of unfathomable love",
        "lines_dev": [
            "अंधा पिया अरुझेई, काया माया कुल में,",
            "सति जाणी संसार खे, फोक विया फुरी,",
            "सामी ॾिठो सरूप खे, कंहिं सुजाॻी सुरजी,",
            "पीताईं प्रीत जी, पियालो प्रिम अॻम जो।",
        ],
        "lines_roman": [
            "aṁdhā piyā arujheī, kāyā māyā kula meṁ,",
            "sati jāṇī saṁsāra khe, phoka viyā phurī,",
            "sāmī ɗiṭho sarūpa khe, kaṁhiṁ sujāɠī surajī,",
            "pītāīṁ prīta jī, piyālo prima aɠama jo.",
        ],
        "hi": [
            "अंधे लोग काया, माया और कुल के अभिमान में ही उलझे पड़े हैं,",
            "संसार को सत्य मानकर वे मुफ़्त ही व्यर्थ खो-लुट गए,",
            "सामी कहते हैं, किसी जागृत समझदार ने निज स्वरूप को देख लिया—",
            "और अगम्य परमेश्वर के प्रेम का पावन प्याला जी भरकर पी लिया!",
        ],
        "en": [
            "Blind souls sit tangled up in body, wealth, and lineage,",
            "Taking the world for real, they threw themselves away for nothing;",
            "Yet one awakened seeker beheld true Being, says Saami—",
            "Drinking deep the sacred cup of the Unfathomable's love.",
        ],
        "poetic_hi": (
            "अंधे काया-माया-कुल में ही उलझे रहते,\n"
            "जग को सच मान मुफ़्त ही लुट-खो जाते;\n"
            "किसी जागे ने सामी निज रूप को देख लिया—\n"
            "अगम प्रेम का प्याला भरकर पी लेते!"
        ),
        "poetic_en": (
            "Blind ones tangle up in flesh, in coins, and family tree,\n"
            "Calling shadows real, they spend themselves away for free.\n"
            "One waking heart beheld true Form standing bright and whole—\n"
            "Drinking down the brimming cup of the Boundless Love's own bowl."
        ),
        "explanation_hi": "'पियालो प्रिम अॻम जो'—जो कुल और माया में उलझते हैं वे खाली लौटते हैं; जाग्रत साधक अगम्य प्रेम का प्याला पीकर तृप्त हो जाता है।",
        "explanation_en": "Trading lineage pride for direct vision hands the awakened seeker the brimming cup of infinite love.",
    },
    {
        "uid": "saami_agyani_alif_015",
        "sloka_num": 15,
        "orig_sloka_num": 15,
        "sub_section": "Agyani (Alif)",
        "book_page": 109,
        "pdf_page": 124,
        "variants_note": "fn.3 अख फ़ुरक = blink of an eye; fn.5 नानत = duality; fn.6 उतपति = पैदा; fn.7 समेटजी",
        "lines_dev": [
            "अंधा कनि अनुमानु, कलपी करता पुरख जो,",
            "जंहिंजी अख फ़ुरक में, थिये अलपित ली जहानु,",
            "मन बुधि पहुचे कीनकी, ॻियानु धियानु ग़लतानु,",
            "नानत कों निरबाणु, को सामी सुजाॻो ॾिसे।",
        ],
        "lines_roman": [
            "aṁdhā kani anumānu, kalapī karatā purakha jo,",
            "jaṁhiṁjī akha phuraka meṁ, thiye alapita lī jahānu,",
            "mana budhi pahuce kīnakī, ɠiyānu dhiyānu ġalatānu,",
            "nānata koṁ nirabāṇu, ko sāmī sujāɠo ɗise.",
        ],
        "hi": [
            "अंधे लोग कल्पना कर-करके कर्ता पुरुष का केवल अनुमान लगाते हैं,",
            "जिनकी एक पलक झपकते ही पूरा जगत प्रकट और लीन हो जाता है,",
            "वहाँ मन, बुद्धि, कोरा ज्ञान और ध्यान सब ग़लत व असमर्थ रह जाते हैं—",
            "सामी कहते हैं, कोई जागृत ही द्वैत से परे निर्वाण को देख पाता है।",
        ],
        "en": [
            "Blind minds spin mere guesswork imaging the Creator,",
            "In one blink of whose eye this entire world appears and folds away;",
            "Mind and intellect fall short—even study and focus go astray—",
            "Only the wide-awake, says Saami, sees Nirvana past all twoness.",
        ],
        "poetic_hi": (
            "अंधे अनुमान लगा कर्ता को गढ़ते फिरें,\n"
            "एक पलक में जिसके जग बने और लीन हो जाए;\n"
            "मन-बुद्धि न पहुँचें, ज्ञान-ध्यान सब खो जाए—\n"
            "द्वैत से पार निर्वाण कोई जागा सामी देख पाए!"
        ),
        "poetic_en": (
            "Blind minds guess and sketch the Maker out of mental chalk,\n"
            "In one blink of whose eye whole worlds emerge and fold like talk.\n"
            "Thought and wit fall utterly short, learning slips astray—\n"
            "Only waking eyes see Nirvana past duality's play."
        ),
        "explanation_hi": "'अख फ़ुरक में'—तर्क से उस सत्ता को नहीं नापा जा सकता जिसकी पलक के एक संकेत में सृष्टि बनती और समेट जाती है।",
        "explanation_en": "Concept-building stops dead before the One whose single blink opens and folds the cosmos.",
    },
    {
        "uid": "saami_agyani_alif_016",
        "sloka_num": 16,
        "orig_sloka_num": 16,
        "sub_section": "Agyani (Alif)",
        "book_page": 110,
        "pdf_page": 125,
        "variants_note": "vivid fortress simile: cowards roam around empty illusion while brave lovers face the blow head-on",
        "lines_dev": [
            "कांतर घुमिनि कोट, करे नाह लॻीअ जा,",
            "रखिनि न रतीअ जेतरी, आशिक़ सूरा ओट,",
            "सन्मुख हणिनि चोट, सामी सुपिरिनि जी।",
        ],
        "lines_roman": [
            "kāṁtara ghumini koṭa, kare nāha laɠīa jā,",
            "rakhini na ratīa jetarī, āśiqa sūrā oṭa,",
            "sanmukha haṇini coṭa, sāmī supirini jī.",
        ],
        "hi": [
            "कायर लोग व्यर्थ की उलझनों और झूठ के किले के चारों ओर ही चक्कर काटते हैं,",
            "पर शूरवीर आशिक़ रत्ती भर भी परदा या बचाव नहीं रखते—",
            "सामी कहते हैं, वे सामने से सीने पर प्रियतम की चोट झेल लेते हैं!",
        ],
        "en": [
            "Cowards keep circling fortresses built out of hollow strife,",
            "While brave lovers keep not one grain of shield or excuse;",
            "Face to face, says Saami, they welcome the Beloved's own stroke!",
        ],
        "poetic_hi": (
            "कायर झूठी उलझनों का किला घेर घूमते हैं,\n"
            "सूरवीर आशिक़ रत्ती भर भी आड़ न रखते हैं;\n"
            "सामी! वे सीना तान सामने से झेल लेते—\n"
            "प्रियतम की हर चोट को हँसकर स्वीकारते हैं!"
        ),
        "poetic_en": (
            "Cowards pace around the walls of hollow fights and fears,\n"
            "While gallant lovers hold no shield, no cover, and no tears.\n"
            "Standing straight and face to face, says Saami, strong and whole—\n"
            "They take the Beloved's keenest stroke directly in the soul."
        ),
        "explanation_hi": "कबीर के 'सती' व 'सूरमा' आदर्श से मिलता-जुलता अद्वितीय तीन-पंक्ति श्लोक—प्रेम में ओट या चालाकी नहीं, सीधा समर्पण है।",
        "explanation_en": "A fierce three-line tribute to Kabir-like courage: cowards circle the wall; lovers meet the Beloved's blow unshielded.",
    },
    {
        "uid": "saami_agyani_alif_017",
        "sloka_num": 17,
        "orig_sloka_num": 17,
        "sub_section": "Agyani (Alif)",
        "book_page": 110,
        "pdf_page": 125,
        "variants_note": "fn.1 परतख = ज़ाहिर; fn.2 दसों दर = 9 body gates + 10th crown gate (तारून)",
        "lines_dev": [
            "परतख परमेसरु, अंधा ॾिसनि कीनकी,",
            "साधनि कनि समुझ री, मन में रखी मकरु,",
            "कंहिं सुजाॻी सही कियो, परची पुंहिंजो घरु,",
            "खोली दसों दर, उरिया में अद्रूप थियो।",
        ],
        "lines_roman": [
            "paratakha paramesaru, aṁdhā ɗisani kīnakī,",
            "sādhani kani samujha rī, mana meṁ rakhī makaru,",
            "kaṁhiṁ sujāɠī sahī kiyo, paracī puṁhiṁjo gharu,",
            "kholī dasoṁ dara, uriyā meṁ adrūpa thiyo.",
        ],
        "hi": [
            "प्रत्यक्ष प्रकट परमेश्वर को अंधे लोग बिल्कुल नहीं देख पाते,",
            "मन में कपट छिपाकर वे बिना समझ के बाहरी साधना करते फिरते हैं,",
            "किसी जागृत साधक ने ही भीतर अपने घर को पहचानकर सत्य सिद्ध किया—",
            "और दसों द्वार खोलकर वह अंतर्हृदय में निराकार से एकरूप हो गया।",
        ],
        "en": [
            "Blind eyes completely miss the Lord standing plain in sight,",
            "Performing outward drills blindly with deceit hid in the heart;",
            "One waking soul knew and trusted his own inner house—",
            "Opening all ten gates, he melted formless within.",
        ],
        "poetic_hi": (
            "प्रत्यक्ष प्रभु को अंधे कभी देख न पाते हैं,\n"
            "मन में कपट रख बिन समझ साधना करते हैं;\n"
            "किसी जागे ने अपने घर को ठीक से पहचान लिया—\n"
            "दसों द्वार खोल हृदय में निराकार हो जाते हैं!"
        ),
        "poetic_en": (
            "Manifest right before them, God escapes the sightless crowd,\n"
            "Performing hollow drills while sly deceit stays wrapped in shroud.\n"
            "One waking seeker walked directly home inside his breast—\n"
            "Unbolting all ten gates to merge formlessly at rest."
        ),
        "explanation_hi": "'खोली दसों दर'—नौ बाहरी इंद्रिय-द्वार और दसवाँ ब्रह्मरंध्र का द्वार! कपट छोड़ते ही प्रत्यक्ष परमेश्वर स्वयं घर के भीतर मिल जाता है।",
        "explanation_en": "Opening all ten gates (nine sensory doors plus the tenth inner gate) dissolves deceit straight into formless presence.",
    },
    {
        "uid": "saami_agyani_alif_018",
        "sloka_num": 18,
        "orig_sloka_num": 18,
        "sub_section": "Agyani (Alif)",
        "book_page": 110,
        "pdf_page": 125,
        "variants_note": "fn.3 पोंदू = मूरख; apparatus variants: सुजाॻी (को, गिया), विञाई (को), मों (को)",
        "lines_dev": [
            "अंधा कीन ॾिसनि, परतख परमेसर खे,",
            "भरम मंझि भुली करी, पोंदूअ जान भटकनि,",
            "सुत सिधु सही कियो, सामी सुजाॻनि,",
            "रता रंगि रहनि, दुनियत विराई दिल में।",
        ],
        "lines_roman": [
            "aṁdhā kīna ɗisani, paratakha paramesara khe,",
            "bharama maṁjhi bhulī karī, poṁdūa jāna bhaṭakani,",
            "suta sidhu sahī kiyo, sāmī sujāɠani,",
            "ratā raṁgi rahani, duniyata virāī dila meṁ.",
        ],
        "hi": [
            "अंधे लोग सामने प्रत्यक्ष परमेश्वर को बिल्कुल नहीं देखते,",
            "भ्रम में भटककर वे नासमझों की भाँति दर-दर फिरते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जन ने शुद्ध सत्य को साधकर पहचान लिया—",
            "वे दिल से दुनिया की आसक्ति निकालकर प्रभु के रंग में रँगे रहते हैं।",
        ],
        "en": [
            "Blind eyes never see the Lord manifest right before them,",
            "Straying in illusion, they wander lost like foolish dupes;",
            "Yet awakened ones proved the pure truth, says Saami—",
            "Living steeped in His dye with worldliness cleared from the heart.",
        ],
        "poetic_hi": (
            "अंधे प्रत्यक्ष परमेश्वर को ज़रा न देखें,\n"
            "भरम में भटक मूर्ख से इधर-उधर घूमते;\n"
            "सामी! जागे जनों ने शुद्ध सच को साध लिया—\n"
            "दिल से दुनिया हटा प्रभु रंग में रँगे रहते!"
        ),
        "poetic_en": (
            "Right in plain sight, the Lord stays hidden from the blind,\n"
            "Who wander dizzy in illusion leaving sense behind.\n"
            "Awakened hearts confirm pure truth, says Saami, calm and free—\n"
            "Steeped deep in His rich color, empty of worldliness' plea."
        ),
        "explanation_hi": "'रता रंगि रहनि'—सच्चा वैराग्य उदासी नहीं, बल्कि दिल से दुनियावी खरोंच निकालकर प्रेम के गहरे रंग में रँग जाना है।",
        "explanation_en": "Detachment is never bleak: clearing clutter from the heart lets His vibrant color saturate every breath.",
    },
    {
        "uid": "saami_agyani_alif_019",
        "sloka_num": 19,
        "orig_sloka_num": 19,
        "sub_section": "Agyani (Alif)",
        "book_page": 111,
        "pdf_page": 126,
        "variants_note": "vivid imagery of karma-log tied to arm in ocean ('बांह बधो लोड़हो')",
        "lines_dev": [
            "अंधो पियो अथे, भुली भव सागर में,",
            "बांह बधो लोड़हो, करमिनि जो काथे,",
            "सुत सिध सरूप खे, को सचो सुञाणे,",
            "ममता री माणे, मोजां नितु मालिक थी।",
        ],
        "lines_roman": [
            "aṁdho piyo athe, bhulī bhava sāgara meṁ,",
            "bāṁha badho loṛaho, karamini jo kāthe,",
            "suta sidha sarūpa khe, ko saco suñāṇe,",
            "mamatā rī māṇe, mojāṁ nitu mālika thī.",
        ],
        "hi": [
            "भूलकर भवसागर में गिरा अंधा डूब-उतरा रहा है,",
            "अपनी बाहों से उसने कर्मों का भारी लट्ठा-बोझ बाँध रखा है,",
            "कोई सच्चा साधक ही शुद्ध सिद्ध स्वरूप को पहचान पाता है—",
            "और ममता से मुक्त होकर सदा मालिक बन आनंद की मौज भोगता है!",
        ],
        "en": [
            "Lost in the world-sea, the blind soul founders helplessly,",
            "With a heavy log of karmas lashed tight to his own arm;",
            "Only some true seeker recognizes pure, perfected Being—",
            "Living free of clinging as master, reveling in endless joy.",
        ],
        "poetic_hi": (
            "भूला अंधा भवसागर में हाथ-पाँव चलाए,\n"
            "बांह से कर्मों का भारी लट्ठा बाँध डूबा जाए;\n"
            "कोई सच्चा ही शुद्ध स्वरूप को पहचान सके—\n"
            "ममता छोड़ सदा मालिक बन मौज मनाए!"
        ),
        "poetic_en": (
            "Lost in the churning ocean, the blind soul sinks in alarm,\n"
            "With a heavy log of karma tied tightly to his arm.\n"
            "One true seeker recognizes pure perfected Being whole—\n"
            "Dropping 'mine' to reign as master in a joyful soul."
        ),
        "explanation_hi": "'बांह बधो लोड़हो'—हमें सागर नहीं डुबो रहा; हमने ही अपनी बाँह से कर्म-अहंकार का भारी लट्ठा बाँध लिया है। छोड़ते ही हम मालिक हैं!",
        "explanation_en": "Not the ocean, but the karma-log tied to our own wrist drags us under; untie it and live sovereign.",
    },
    {
        "uid": "saami_agyani_alif_020",
        "sloka_num": 20,
        "orig_sloka_num": 20,
        "sub_section": "Agyani (Alif)",
        "book_page": 111,
        "pdf_page": 126,
        "variants_note": "striking impartiality: both robed renunciants ('भेख') and householders ('गिरसती') can dig their own root",
        "lines_dev": [
            "कोड़िनि थिया कपती, भेख गिरसती जॻत में,",
            "जोड़े वधायों पाण ते, सामी चाह चती,",
            "पांहिंजे हथिनि पांहिंजे, अंधनि पाड़ पती,",
            "विरले कंहिं कती, गुरमुख फास ॻिचीअ मों।",
        ],
        "lines_roman": [
            "koṛini thiyā kapatī, bhekha girasatī jaɠata meṁ,",
            "joṛe vadhāyoṁ pāṇa te, sāmī cāha catī,",
            "pāṁhiṁje hathini pāṁhiṁje, aṁdhani pāṛa patī,",
            "virale kaṁhiṁ katī, guramukha phāsa ɠicīa moṁ.",
        ],
        "hi": [
            "जगत में करोड़ों साधु-भेषधारी और गृहस्थ दोनों ही कपटी हो चले,",
            "सामी कहते हैं, उन्होंने खुद अपने ऊपर लालसा व पाखंड का बोझ बढ़ा लिया,",
            "उन अंधों ने अपने ही हाथों अपनी जड़ खोद डाली—",
            "केवल किसी विरले गुरमुख ने ही अपने गले से फंदा काट निकाला!",
        ],
        "en": [
            "Millions grew deceitful—both robed ascetics and householders alike,",
            "Piling craving and pretense higher on their own heads, says Saami;",
            "Those blind souls dug up their very own root by hand—",
            "Only some rare Gurmukh sheared the noose clean off his neck.",
        ],
        "poetic_hi": (
            "करोड़ों भेषधारी और गृहस्थ कपटी हुए जगत में,\n"
            "सामी! खुद पर चाह और दिखावा बढ़ाते रहे;\n"
            "अंधों ने अपने हाथों अपनी जड़ खोद ली—\n"
            "किसी विरले गुरमुख ने गले से फंदा काटा रे!"
        ),
        "poetic_en": (
            "Millions play deceitful games—both monks and householders—\n"
            "Stacking greed and hollow show higher on their shoulders.\n"
            "With their own two hands the blind dug out their living root;\n"
            "One rare Gurmukh snipped the noose and rose up resolute."
        ),
        "explanation_hi": "सामी की निष्पक्ष दृष्टि न भेष को बख्शती है न गृहस्थ को—जो कपट जोड़े वह अपनी जड़ स्वयं खोदता है; मुक्ति केवल गुरमुख को मिलती है।",
        "explanation_en": "Saami grants no free pass to robe or home: deceit undoes both alike until the Gurmukh cuts the noose.",
    },
    {
        "uid": "saami_agyani_alif_021",
        "sloka_num": 21,
        "orig_sloka_num": 21,
        "sub_section": "Agyani (Alif)",
        "book_page": 111,
        "pdf_page": 126,
        "variants_note": "fn.1 वालिसु = वारिसु (true Heir/Lord); fn.2 थालिसु = निष्पक्ष साक्षी/वचोलो (third-party witness)",
        "lines_dev": [
            "विसारे वालिसु, मुआ जीअ मदन में,",
            "जाॻी ॾिसनि न पाण खे, अंधा करे आलसु,",
            "को आशिक़ चढ़ियो अच ते, ख़ुलासो ख़ालिसु,",
            "सामी थी थालिसु, वरते विध विचार सां।",
        ],
        "lines_roman": [
            "visāre vālisu, muā jīa madana meṁ,",
            "jāɠī ɗisani na pāṇa khe, aṁdhā kare ālasu,",
            "ko āśiqa caṛhiyo aca te, khulāso khālisu,",
            "sāmī thī thālisu, varate vidha vicāra sāṁ.",
        ],
        "hi": [
            "असली स्वामी-वारिस को भुलाकर ये जीव कामना-मद में मरते रहते हैं,",
            "आलस में पड़कर ये अंधे जागकर अपने आप को देखते भी नहीं,",
            "कोई शुद्ध-मुक्त आशिक़ ही परम ऊँचाई पर जा चढ़ता है—",
            "और, सामी कहते हैं, निष्पक्ष साक्षी ('थालिस') बनकर पूरे विवेक से व्यवहार करता है!",
        ],
        "en": [
            "Forgetting the true Owner, souls perish drunk on passion,",
            "Too drowsy and blind to wake and look at themselves;",
            "Only some pure, unburdened lover climbs to the peak—",
            "Moving as an impartial witness, says Saami, in full clarity.",
        ],
        "poetic_hi": (
            "असली वारिस को भुला जीव मद में मरते रहे,\n"
            "आलस के अंधे जागकर खुद को भी न देखते;\n"
            "कोई खालिस आशिक़ ही ऊँचे शिखर चढ़ गया—\n"
            "निष्पक्ष साक्षी बन सामी पूरे विचार से जीते!"
        ),
        "poetic_en": (
            "Forgetting the true Heir, souls expire in passion's haze,\n"
            "Too slothful and too blind to wake and meet their own gaze.\n"
            "One pure, unshackled lover climbs straight onto the height—\n"
            "Moving like an impartial judge in calm, reflective light."
        ),
        "explanation_hi": "'थी थालिसु, वरते विध विचार सां'—अद्भुत न्याय-दार्शनिक उपमा! सामी के अनुसार आत्म-ज्ञानी जीवन के बाज़ार में एक निष्पक्ष 'थालिस' (मध्यस्थ साक्षी) बनकर चलता है।",
        "explanation_en": "'Thālisu' (impartial third-party witness) sums up enlightened living: completely engaged in action, completely unentangled in bias.",
    },
]
