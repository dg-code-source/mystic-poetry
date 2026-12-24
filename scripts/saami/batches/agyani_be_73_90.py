#!/usr/bin/env python3
"""Batch 5.4h: Agyani (Be) #73-90 (san_0570.pdf pp.163-168, book pp.148-153).

Chapter sloka_num: 128..145 (orig_sloka_num: 73..90 under sub_section 'Agyani (Be)').
Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "सूखे में नाव-बोझ, क्षमा का खटोला और सफ़ेद प्रभात (भाग 1, अलिफ़ 1–55 व बे 1–90)",
    "theme_en": "Raft on Dry Land, Cot of Forgiveness and Spotless Dawn (Alif #1–55 & Be #1–90)",
    "source_ref": "san_0570 Part 1, book pp. 105–153 (PDF pp. 120–168), Agyani (Alif #1–55, Be #1–90)",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_be_073",
        "sloka_num": 128,
        "orig_sloka_num": 73,
        "sub_section": "Agyani (Be)",
        "book_page": 148,
        "pdf_page": 163,
        "variants_note": "good and bad deeds keep blind souls cycling vs steady love in Nirvana",
        "lines_dev": [
            "अंधा जीअ अजाण, सचु सुञाणनि कीनकी,",
            "करे करम भला बुरा, पवनि भोॻिनि पाण,",
            "सुजाॻा सरूप जी, रखिनि पिरीति पछाण,",
            "सदाईं निरबाणु, सामी रहनि सिया में।",
        ],
        "lines_roman": [
            "aṁdhā jīa ajāṇa, sacu suñāṇani kīnakī,",
            "kare karama bhalā burā, pavani bhoɠini pāṇa,",
            "sujāɠā sarūpa jī, rakhini pirīti pachāṇa,",
            "sadāīṁ nirabāṇu, sāmī rahani siyā meṁ.",
        ],
        "hi": [
            "अंधे और अनजान जीव सत्य को बिल्कुल नहीं पहचानते,",
            "भले और बुरे कर्म कर-करके वे स्वयं ही उनका फल भोगने गिर पड़ते हैं,",
            "जबकि जाग्रत जन निज स्वरूप के प्रेम और पहचान को सहेजकर रखते हैं—",
            "और, सामी कहते हैं, सदा निर्वाणमय शांत समता में टिकते हैं।",
        ],
        "en": [
            "Blind, unknowing souls never recognize the Truth,",
            "Doing good and bad deeds, they drop back to reap the fruit themselves;",
            "Meanwhile awakened ones hold steady love and recognition of true Being—",
            "Forever in Nirvana, says Saami, resting in serene calm.",
        ],
        "poetic_hi": (
            "अंधे अनजान सच को ज़रा न पहचान सके,\n"
            "भले-बुरे कर्म कर खुद ही फल भोगने गिरे;\n"
            "जाग्रत जन निज रूप की प्रीत पहचान धरें—\n"
            "सदा निर्वाणमय सामी समता में रहें!"
        ),
        "poetic_en": (
            "Sightless dupes walk past the Truth and never read it right,\n"
            "Reaping both their fair and crooked deeds in fading light.\n"
            "Awake ones keep clear love of Being glowing inside the heart—\n"
            "Forever in Nirvana, calm beyond all part."
        ),
        "explanation_hi": "चाहे भले कर्म हों या बुरे—जब तक कर्ता-भाव है तब तक वे फल भोगने बुला लेते हैं; स्वरूप की पहचान ही निर्मल निर्वाण है।",
        "explanation_en": "Both bright and dark deeds return when driven by ego; knowing true Being rests free in Nirvana.",
    },
    {
        "uid": "saami_agyani_be_074",
        "sloka_num": 129,
        "orig_sloka_num": 74,
        "sub_section": "Agyani (Be)",
        "book_page": 148,
        "pdf_page": 163,
        "variants_note": "fn.1 चढ़ी = चढ़े; brave awake hero breaking doubt's clock to roam waking awareness",
        "lines_dev": [
            "अंधा जीअ अड़ी, पिया सभि माया मोह में,",
            "मरनि मति मरम री, वाइयूं ॾींहन रड़ी,",
            "कंहिं सुजाॻी सूरमे, भॻी भरम घड़ी,",
            "चेतन चित चढ़ी, सैलु करे सामी चए।",
        ],
        "lines_roman": [
            "aṁdhā jīa aṛī, piyā sabhi māyā moha meṁ,",
            "marani mati marama rī, vāiyūṁ ɗīṁhana raṛī,",
            "kaṁhiṁ sujāɠī sūrame, bhaɠī bharama ghaṛī,",
            "cetana cita caṛhī, sailu kare sāmī cae.",
        ],
        "hi": [
            "हठ और ज़िद में अंधे सभी जीव माया और मोह में जा गिरे,",
            "बुद्धि व मर्म के बिना दिन भर शोर-बकवास करते-करते वे मर जाते हैं,",
            "किसी जागृत शूरवीर ने ही भ्रम की दीवार-घड़ी को चूर कर दिया—",
            "और, सामी कहते हैं, चेतन चित्त पर चढ़कर वह मुक्त विचरण करता है।",
        ],
        "en": [
            "Blinded by stubborn pride, all sank straight in Maya and clinging,",
            "Dying without insight while crying empty noise all day;",
            "Only some waking hero smashed illusion's fragile hour—",
            "Climbing onto waking consciousness, says Saami, roving free.",
        ],
        "poetic_hi": (
            "ज़िद में अंधे सब माया-मोह में गिर पड़े,\n"
            "बिन मति-मर्म दिन भर शोर कर मर गए;\n"
            "किसी जागे सूरमा ने भरम की घड़ी तोड़ दी—\n"
            "चेतन चित चढ़ सामी मुक्त सैल कर गए!"
        ),
        "poetic_en": (
            "Blind and stubborn, crowds dropped down in clinging's deep mire,\n"
            "Shouting empty noise all day until their breaths expire.\n"
            "One waking hero broke illusion's ticking glass apart—\n"
            "Roving carefree high atop an open, waking heart."
        ),
        "explanation_hi": "'भॻी भरम घड़ी'—समय की घबराहट और भ्रम का घड़ा एक ही साहसी झटके में टूटकर चेतन की मुक्त सैर बन जाता है।",
        "explanation_en": "Shattering illusion's anxious clock turns frantic days into free, awake wandering.",
    },
    {
        "uid": "saami_agyani_be_075",
        "sloka_num": 130,
        "orig_sloka_num": 75,
        "sub_section": "Agyani (Be)",
        "book_page": 148,
        "pdf_page": 163,
        "variants_note": "fn.2 अतित = बे आराम; fn.3 कसत = ख़राबी (ruin)",
        "lines_dev": [
            "अंधा थे अतित, सचु सुञाणनि कीनकी,",
            "डोलिनि माणक देह खे, करे कूड़ु कसत,",
            "सुजाॻनि कई साध संगि, भॻोती भॻति,",
            "मेटी ममता मति, सामी जुड़िया सरूप सां।",
        ],
        "lines_roman": [
            "aṁdhā the atita, sacu suñāṇani kīnakī,",
            "ḍolini māṇaka deha khe, kare kūṛu kasata,",
            "sujāɠani kaī sādha saṁgi, bhaɠotī bhaɠati,",
            "meṭī mamatā mati, sāmī juṛiyā sarūpa sāṁ.",
        ],
        "hi": [
            "बेचैन और अशांत अंधे लोग सत्य को बिल्कुल नहीं पहचानते,",
            "झूठ और खराबी कर-करके वे इस माणक जैसी देह को गँवा-बर्बाद करते हैं,",
            "जबकि जाग्रत जनों ने साधु-संगत में सच्ची दिव्य भक्ति की—",
            "और ममता की बुद्धि मिटाकर, सामी कहते हैं, वे अपने स्वरूप से जुड़ गए।",
        ],
        "en": [
            "Restless blind minds never recognize the living Truth,",
            "Squandering this ruby body through falsehood and ruin;",
            "Meanwhile awakened ones practiced pure devotion among saints—",
            "Wiping clinging from the mind, says Saami, uniting with true Being.",
        ],
        "poetic_hi": (
            "बेचैन अंधे सच को ज़रा न जान पाए,\n"
            "झूठी खराबी कर माणक-देह गँवा आए;\n"
            "जाग्रत जनों ने साधु-संग में सच्ची भक्ति की—\n"
            "ममता मिटा सामी निज रूप से मिल गए!"
        ),
        "poetic_en": (
            "Restless blind souls miss the Truth and lose this ruby frame,\n"
            "Trading health and precious hours on falsehood's ruinous game.\n"
            "Awake ones kept pure love alive where humble seekers meet—\n"
            "Clearing clinging out to rest at Being's silent feet."
        ),
        "explanation_hi": "'अंधा थे अतित'—जहाँ सत्य से दूरी हो वहाँ अशांति स्वतः आती है; साधु-संग की भक्ति ममता मिटाकर स्वरूप से जोड़ देती है।",
        "explanation_en": "Restlessness accompanies blindness; devotion in holy company quiets clinging back into Being.",
    },
    {
        "uid": "saami_agyani_be_076",
        "sloka_num": 131,
        "orig_sloka_num": 76,
        "sub_section": "Agyani (Be)",
        "book_page": 149,
        "pdf_page": 164,
        "variants_note": "vivid trio #76-78! fn.1 तार = deep water; fn.2 झलक = ray/flash; tying karma-rafts on dry land",
        "lines_dev": [
            "अंधो पियो अथे, ॿधी भारा सुकीअ में,",
            "तार जाणी तुरहो ॿधो, करमिनि जो काथे,",
            "सामी आया सूरज जी, को सचो सुञाणे,",
            "मौज मिली माणे, पाणु वराई पाण सां।",
        ],
        "lines_roman": [
            "aṁdho piyo athe, ɓadhī bhārā sukīa meṁ,",
            "tāra jāṇī turaho ɓadho, karamini jo kāthe,",
            "sāmī āyā sūraja jī, ko saco suñāṇe,",
            "mauja milī māṇe, pāṇu varāī pāṇa sāṁ.",
        ],
        "hi": [
            "अंधा जीव सूखे में ही भारी बोझ बाँधे पड़ा फड़फड़ा रहा है,",
            "मन में गहरे जल का डर मानकर उसने कर्मों के लट्ठों का बेड़ा बाँध लिया,",
            "सामी कहते हैं, कोई सच्चा ही ज्ञान-सूर्य की झलक को पहचान पाता है—",
            "और स्वयं से स्वयं को मिलाकर आनंद की मौज भोगता है!",
        ],
        "en": [
            "The blind soul flounders hauling heavy loads on dry ground,",
            "Imagining deep floods, he lashed a raft of karma-logs;",
            "Only a true seeker spots the Sun's bright flash, says Saami—",
            "Merging self back into Self to savor living joy.",
        ],
        "poetic_hi": (
            "अंधा सूखे में भारी बोझ बाँधे तड़प रहा,\n"
            "गहरा जल मान कर्म-काठ का बेड़ा बाँध रहा;\n"
            "कोई सच्चा सामी सूरज की झलक पहचान ले—\n"
            "खुद में खुद मिल सहज मौज में जी रहा!"
        ),
        "poetic_en": (
            "The blind man flops on bone-dry sand wrapped up in heavy pack,\n"
            "Lashing a raft of karma-logs for floods that never track.\n"
            "One true seeker sees the Sun's bright gleam break overhead—\n"
            "Uniting self with Self inside joy's radiant bed."
        ),
        "explanation_hi": "कितनी सटीक और विनोदी उपमा! 'सुकीअ में तुरहो ॿधो'—सूखे मैदान पर ही डूबने के डर से कर्मों का लट्ठा-बेड़ा बाँधे बैठे हैं।",
        "explanation_en": "Sharp gentle humor: lashing a raft of karma-logs while sitting safely on dry sand.",
    },
    {
        "uid": "saami_agyani_be_077",
        "sloka_num": 132,
        "orig_sloka_num": 77,
        "sub_section": "Agyani (Be)",
        "book_page": 149,
        "pdf_page": 164,
        "variants_note": "second of raft trio #76-78; 'साफ़ु सुको जाणे' = sees dry shore clearly",
        "lines_dev": [
            "अंधो पियो अथे, भुली भव सागर में,",
            "ॿी ॿधी ॿधो तुरहो, करमिनि जो काथे,",
            "सुजाॻो सामी चए, साफ़ु सुको जाणे,",
            "मौज मिली माणे, पाणु वराई पाण में।",
        ],
        "lines_roman": [
            "aṁdho piyo athe, bhulī bhava sāgara meṁ,",
            "ɓī ɓadhī ɓadho turaho, karamini jo kāthe,",
            "sujāɠo sāmī cae, sāphu suko jāṇe,",
            "mauja milī māṇe, pāṇu varāī pāṇa meṁ.",
        ],
        "hi": [
            "भ्रम के भवसागर में गिरा अंधा डूबता-उतराता है,",
            "द्वैत में बँधकर उसने कर्मों के लट्ठों का भारी बेड़ा बाँध रखा है,",
            "सामी कहते हैं, जबकि जाग्रत जन सब साफ़ और सूखा तट पहचान लेता है—",
            "और स्वयं से स्वयं में लौटकर आनंद-मौज भोगता है!",
        ],
        "en": [
            "Foundering blind inside the world-sea of mistake,",
            "Knotted in twoness, he lashed a raft of karma-timber;",
            "Yet the awakened soul sees clear dry land, says Saami—",
            "Turning back into himself to revel in serene joy.",
        ],
        "poetic_hi": (
            "भूला अंधा भवसागर में हाथ-पाँव मारे,\n"
            "द्वैत में बँध कर्म-काठ का बेड़ा बाँध सँभाले;\n"
            "जाग्रत जन सामी साफ़-सूखा तट पहचान ले—\n"
            "खुद में खुद समाकर आनंद-मौज मना ले!"
        ),
        "poetic_en": (
            "Thrashing blind inside the fancied ocean's crest,\n"
            "Tying heavy logs of deeds across his weary chest.\n"
            "The waking soul sees dry clean ground shining clear—\n"
            "Stepping home inside himself to taste pure joy right here."
        ),
        "explanation_hi": "'साफ़ु सुको जाणे'—जाग्रत व्यक्ति सागर सुखाने की कोशिश नहीं करता; वह जानता है कि किनारे की सूखी धरती यहीं थी।",
        "explanation_en": "Awakening never drains an ocean—it simply recognizes the dry ground right underfoot.",
    },
    {
        "uid": "saami_agyani_be_078",
        "sloka_num": 133,
        "orig_sloka_num": 78,
        "sub_section": "Agyani (Be)",
        "book_page": 149,
        "pdf_page": 164,
        "variants_note": "completes raft trio #76-78; culminates in manifest complete Self ('परतख पूरन पांहिंजो')",
        "lines_dev": [
            "अंधा पिया अथे, भव सागर जी पिर में,",
            "तार ॿधी तुरहो ॿधो, करमिनि जो काथे,",
            "सामी आया सूरज जी, को सचो सुञाणे,",
            "मौज मिली माणे, परतख पूरन पांहिंजो।",
        ],
        "lines_roman": [
            "aṁdhā piyā athe, bhava sāgara jī pira meṁ,",
            "tāra ɓadhī turaho ɓadho, karamini jo kāthe,",
            "sāmī āyā sūraja jī, ko saco suñāṇe,",
            "mauja milī māṇe, paratakha pūrana pāṁhiṁjo.",
        ],
        "hi": [
            "अंधे लोग भवसागर के भँवर-किनारे में फँसे तड़प रहे हैं,",
            "गहरा पानी मानकर उन्होंने कर्म-काठ का बेड़ा बाँध लिया,",
            "सामी कहते हैं, कोई सच्चा ही ज्ञान-सूर्य की झलक पहचान पाता है—",
            "और प्रत्यक्ष पूर्ण आत्म-स्वरूप से मिलकर अखंड आनंद भोगता है।",
        ],
        "en": [
            "Blind souls struggle at the edge of the world-ocean's swell,",
            "Fearing deep water, they lashed a raft of karma-logs;",
            "Only a true seeker knows the Sun's bright flash, says Saami—",
            "Rejoicing directly in his own manifest, complete Being.",
        ],
        "poetic_hi": (
            "भवसागर की धार में अंधे फँस तड़पें,\n"
            "गहरा समझ कर्म-काठ का बेड़ा बाँध रखें;\n"
            "कोई सच्चा सामी सूरज की झलक जान ले—\n"
            "प्रत्यक्ष पूर्ण अपने आप में मौज लूट ले!"
        ),
        "poetic_en": (
            "Floundering along the margin of the shifting tide,\n"
            "Building timber rafts of deeds from phantom fear inside.\n"
            "One true seeker catches sunlight flashing clear—\n"
            "Rejoicing in his manifest whole Being standing here."
        ),
        "explanation_hi": "तिकड़ी का समापन प्रत्यक्ष पूर्णता पर होता है—सूर्य की झलक मिलते ही काठ के बेड़ों की आवश्यकता समाप्त हो जाती है।",
        "explanation_en": "Closing the raft trio: once sunlight flashes clear, every timber raft slips off unneeded.",
    },
    {
        "uid": "saami_agyani_be_079",
        "sloka_num": 134,
        "orig_sloka_num": 79,
        "sub_section": "Agyani (Be)",
        "book_page": 150,
        "pdf_page": 165,
        "variants_note": "seeing Beloved's crimson radiance in every vessel ('सभ घटि लालाई')",
        "lines_dev": [
            "अंधनि खे आई, अॻियों ओत अॻियान जी,",
            "जुदा जाणी पाण खे, डोले विझाई,",
            "सामी सुजाॻनि खे, सुत सफ़ाई,",
            "सभ घटि लालाई, परतख ॾिसनि पीअ जी।",
        ],
        "lines_roman": [
            "aṁdhani khe āī, aɠiyoṁ ota aɠiyāna jī,",
            "judā jāṇī pāṇa khe, ḍole vijhāī,",
            "sāmī sujāɠani khe, suta saphāī,",
            "sabha ghaṭi lālāī, paratakha ɗisani pīa jī.",
        ],
        "hi": [
            "अज्ञान का गहरा आवरण अंधों के सामने आ गया है,",
            "स्वयं को अलग जानकर वे डोलते-लड़खड़ाते भटकते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों के पास शुद्ध और निर्मल दृष्टि है—",
            "वे घट-घट में प्रियतम की दिव्य लाली को प्रत्यक्ष देखते हैं!",
        ],
        "en": [
            "A dense veil of ignorance fell straight before blind eyes,",
            "Assuming themselves cut off, they wobble and lose their way;",
            "Yet awakened souls hold spotless clarity, says Saami—",
            "Seeing the Beloved's warm crimson glow manifestly in every heart.",
        ],
        "poetic_hi": (
            "अज्ञान की ओट अंधों के आगे छा गई,\n"
            "खुद को जुदा मान डोलती भटकती रही;\n"
            "जाग्रत जनों को सामी शुद्ध निर्मलता मिली—\n"
            "घट-घट में पिया की लाली प्रत्यक्ष दिख गई!"
        ),
        "poetic_en": (
            "Ignorance dropped a heavy veil before sightless faces,\n"
            "Making separate wanderers stumble off through hollow spaces.\n"
            "Awakened hearts hold spotless sight, clear as morning sky—\n"
            "Seeing the Beloved's crimson glow inside every vessel nigh."
        ),
        "explanation_hi": "'सभ घटि लालाई'—अद्वैत जब प्रेम से मिलता है तो हर जीव के भीतर एक ही प्रियतम की लाली झलकती दिखती है।",
        "explanation_en": "Where non-duality meets love, every face glows with the Beloved's single crimson tint.",
    },
    {
        "uid": "saami_agyani_be_080",
        "sloka_num": 135,
        "orig_sloka_num": 80,
        "sub_section": "Agyani (Be)",
        "book_page": 150,
        "pdf_page": 165,
        "variants_note": "paired with #79; highlights 'समता सदाईं' & beholding the Beloved's glow everywhere",
        "lines_dev": [
            "अंधनि खे आई, अॻियों ओत अॻियान जी,",
            "परिछिन जाणी पाण खे, चालिनि नितु चाली,",
            "सामी सुजाॻनि खे, समता सदाईं,",
            "लधो लधो लालाई, परतख ॾिसनि पीअ जी।",
        ],
        "lines_roman": [
            "aṁdhani khe āī, aɠiyoṁ ota aɠiyāna jī,",
            "parichina jāṇī pāṇa khe, cālini nitu cālī,",
            "sāmī sujāɠani khe, samatā sadāīṁ,",
            "ladho ladho lālāī, paratakha ɗisani pīa jī.",
        ],
        "hi": [
            "अंधों के आगे अज्ञान की आड़ उतर आई है,",
            "स्वयं को छोटा मानकर वे नित्य उलटी चालें चलते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों के पास सदा एकरस समता रहती है—",
            "और उन्होंने सर्वत्र प्रियतम की प्रत्यक्ष लाली पा ली है!",
        ],
        "en": [
            "The curtain of ignorance hangs straight before blind minds,",
            "Feeling small and limited, they walk crooked daily habits;",
            "Yet awakened souls keep steady equanimity, says Saami—",
            "Discovering right before them the Beloved's living radiance.",
        ],
        "poetic_hi": (
            "अज्ञान का परदा अंधों के आगे आ गया,\n"
            "खुद को अल्प मान उलटी चाल चलता रहा;\n"
            "जाग्रत जनों को सामी समता सदा मिली—\n"
            "पाकर पिया की लाली प्रत्यक्ष देखता रहा!"
        ),
        "poetic_en": (
            "A blindfold of unknowing hangs low across their gaze,\n"
            "Shrinking themselves tiny down crooked daily ways.\n"
            "Awake ones carry evenness steady and bright—\n"
            "Finding the Beloved's crimson radiance plain in sight."
        ),
        "explanation_hi": "'लधो लधो लालाई'—जब समता स्थिर हो जाती है तो प्रियतम की छटा ढूँढ़नी नहीं पड़ती, हर ओर प्राप्त दिखती है।",
        "explanation_en": "Steady evenness stops the hunt and reveals the Beloved's glow already found.",
    },
    {
        "uid": "saami_agyani_be_081",
        "sloka_num": 136,
        "orig_sloka_num": 81,
        "sub_section": "Agyani (Be)",
        "book_page": 150,
        "pdf_page": 165,
        "variants_note": "door-to-door search for the Friend ('दर दर फोलिनि दोस') vs sitting quietly to see inside one's heart",
        "lines_dev": [
            "अंधा ओत ॾई, दर दर फोलिनि दोस खे,",
            "करे बिना कलप सां, साधन सही,",
            "सहजे सुजाॻनि खे, सामी सुधि पई,",
            "सो, सुख, बिही, ॾिसनि पुंहिंजी दिल में।",
        ],
        "lines_roman": [
            "aṁdhā ota ɗaī, dara dara pholini dosa khe,",
            "kare binā kalapa sāṁ, sādhana sahī,",
            "sahaje sujāɠani khe, sāmī sudhi paī,",
            "so, sukha, bihī, ɗisani puṁhiṁjī dila meṁ.",
        ],
        "hi": [
            "अपनी ही आँखों पर परदा डालकर अंधे दर-दर दोस्त को खोजते फिरते हैं,",
            "वे कल्पना से रहित सच्ची साधना किए बिना ही भटकते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों को सहज ही सुध आ गई—",
            "और वे ठहरकर अपने ही दिल के भीतर वह सुख और स्वरूप देख लेते हैं!",
        ],
        "en": [
            "Blinded by their own curtain, they search every door for the Friend,",
            "Missing genuine practice free of mental fantasy;",
            "Yet awakened ones recovered memory effortlessly, says Saami—",
            "Pausing calmly to behold that joy right inside their own hearts.",
        ],
        "poetic_hi": (
            "परदा डाल अंधे दर-दर दोस्त को ढूँढ़ते,\n"
            "बिन कल्पना सच्ची साधना से चूक जाते;\n"
            "जाग्रत जनों को सामी सहज ही सुध आ गई—\n"
            "ठहर अपनी ही दिल में वह सुख देख जाते!"
        ),
        "poetic_en": (
            "Shuttered by self-blindness, they knock at every door,\n"
            "Missing quiet practice past fantasy's roar.\n"
            "Awake ones caught clear memory effortlessly, calm—\n"
            "Resting still to view that joy right inside the palm."
        ),
        "explanation_hi": "'बिही, ॾिसनि पुंहिंजी दिल में'—दर-दर दस्तक देना बंद कर थोड़ा रुकना ('बिही') ही मित्र से मिलने का सबसे छोटा मार्ग है।",
        "explanation_en": "Stop knocking down the lane—pause for a single breath and meet the Friend inside your heart.",
    },
    {
        "uid": "saami_agyani_be_082",
        "sloka_num": 137,
        "orig_sloka_num": 82,
        "sub_section": "Agyani (Be)",
        "book_page": 151,
        "pdf_page": 166,
        "variants_note": "crossing in a single moment ('लहज़े मंझि') to see God ever-present in His court ('हुज़ूर में')",
        "lines_dev": [
            "अंधनि खे अटकल, कान्हे तार तरण जी,",
            "सति जाणी संसार खे, पवनि मंझि भवजल,",
            "लहज़े मंझि लंघी पिया, के सुजाॻा सबल,",
            "सामी सभि महल, हाज़रु ॾिसनि हुज़ूर में।",
        ],
        "lines_roman": [
            "aṁdhani khe aṭakala, kānhe tāra taraṇa jī,",
            "sati jāṇī saṁsāra khe, pavani maṁjhi bhavajala,",
            "lahaze maṁjhi laṁghī piyā, ke sujāɠā sabala,",
            "sāmī sabhi mahala, hāzaru ɗisani huzūra meṁ.",
        ],
        "hi": [
            "अंधों को गहरे भवजल से तरकर पार जाने की कोई सूझ-अटकल नहीं है,",
            "संसार को सत्य मानकर वे भवजल में ही जा गिरते हैं,",
            "जबकि कुछ समर्थ और जाग्रत जन एक ही पल ('लहज़े') में लाँघ गए—",
            "और, सामी कहते हैं, हर महल में वे साक्षात् प्रभु-हुज़ूर की उपस्थिति देखते हैं।",
        ],
        "en": [
            "Blind minds hold no knack for swimming across the deep current,",
            "Calling the world real, they drop straight into the sea;",
            "Yet strong awakened souls crossed over inside one single instant—",
            "Seeing Him ever-present, says Saami, inside every royal court.",
        ],
        "poetic_hi": (
            "अंधों को गहरे जल से तरने की सूझ नहीं,\n"
            "जग को सच मान भवजल में गिरते वहीं;\n"
            "कुछ जागे समर्थ एक पल में ही लाँघ गए—\n"
            "सामी! हर महल में प्रभु हाज़िर देखते वहीं!"
        ),
        "poetic_en": (
            "Blind swimmers lack the knack to cross the swirling tide,\n"
            "Taking passing waves for solid as they tumble wide.\n"
            "Bold awake ones vaulted clean inside a single breath—\n"
            "Seeing the Presence standing live in every room past death."
        ),
        "explanation_hi": "'लहज़े मंझि लंघी पिया'—पार जाने में सदियाँ नहीं लगतीं; समझ का एक ही पल हर कमरे को प्रभु का दरबार बना देता है।",
        "explanation_en": "Crossing takes not centuries, just one awake instant that turns every room into the Presence.",
    },
    {
        "uid": "saami_agyani_be_083",
        "sloka_num": 138,
        "orig_sloka_num": 83,
        "sub_section": "Agyani (Be)",
        "book_page": 151,
        "pdf_page": 166,
        "variants_note": "vivid clothing metaphors: robe of worry ('चिंता जो चोलो') vs cot of forgiveness ('खिमा खटोलो')",
        "lines_dev": [
            "अंधनि खे ओलवा, माया ॾिनो मोह जो,",
            "पाई पवनि पाणहीं, चिंता जो चोलो,",
            "सामी सुजाॻनि खे, कोन्हे भउ भोलो,",
            "खिमा खटोलो, पाई सुम्हिया पध में।",
        ],
        "lines_roman": [
            "aṁdhani khe olavā, māyā ɗino moha jo,",
            "pāī pavani pāṇahīṁ, ciṁtā jo colo,",
            "sāmī sujāɠani khe, konhe bhau bholo,",
            "khimā khaṭolo, pāī sumhiyā padha meṁ.",
        ],
        "hi": [
            "माया ने अंधों को मोह का गहरा उलाहना और बोझ पकड़ा दिया है,",
            "वे अपने ही हाथों चिंता का चोला पहनकर गिर पड़ते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जनों को किसी प्रकार का डर या भुलावा नहीं—",
            "क्षमा की खाट बिछाकर वे खुले मैदान में निश्चिंत सो जाते हैं!",
        ],
        "en": [
            "Maya handed the blind a heavy cloak of clinging,",
            "Slipping into the robe of worry, they tumble down themselves;",
            "Yet awakened souls carry zero dread or delusion, says Saami—",
            "Spreading the cot of forgiveness, sleeping peacefully in the open!",
        ],
        "poetic_hi": (
            "माया ने अंधों को मोह की जकड़ थमा दी,\n"
            "खुद चिंता का चोला पहन वे गिर पड़े;\n"
            "जाग्रत जनों को सामी न कोई डर न भरम—\n"
            "क्षमा का खटोला बिछा खुले आँगन सो गए!"
        ),
        "poetic_en": (
            "Maya stitched the blind a heavy robe of anxious care,\n"
            "Which they slip on willingly and stumble down right there.\n"
            "Awake ones carry zero dread or lingering mistake—\n"
            "Unfolding forgiveness' cot to sleep calm and awake."
        ),
        "explanation_hi": "'खिमा खटोलो'—चिंता का चोला नींद उड़ा देता है; क्षमा का खटोला सबसे निश्चिंत बिस्तर है जिस पर खुले आकाश तले नींद आती है।",
        "explanation_en": "Worry's robe robs sleep; spreading the cot of forgiveness guarantees fearless rest.",
    },
    {
        "uid": "saami_agyani_be_084",
        "sloka_num": 139,
        "orig_sloka_num": 84,
        "sub_section": "Agyani (Be)",
        "book_page": 151,
        "pdf_page": 166,
        "variants_note": "fn.2 अपलक = तखी ख़्वाहिश (fierce craving); fn.3 लबाक = ताल्ह (eager haste)",
        "lines_dev": [
            "अंधनि कों अपलक, मिटी न माया मोह जी,",
            "पवनि भव सागर में, खणी तमअ जा लबाक,",
            "माणिनि सुखु सरूप जो, के साधूजन सुजाॻ,",
            "सामी सची साख, वेदन ॾिनी विध सां।",
        ],
        "lines_roman": [
            "aṁdhani koṁ apalaka, miṭī na māyā moha jī,",
            "pavani bhava sāgara meṁ, khaṇī tamaa jā labāka,",
            "māṇini sukhu sarūpa jo, ke sādhūjana sujāɠa,",
            "sāmī sacī sākha, vedana ɗinī vidha sāṁ.",
        ],
        "hi": [
            "अंधों की माया और मोह के प्रति तीखी चाहत कभी नहीं मिटी,",
            "लालच की उतावली उठाए वे भवसागर में गिर पड़ते हैं,",
            "जबकि कुछ जाग्रत साधुजन निज स्वरूप का सच्चा सुख भोगते हैं—",
            "सामी कहते हैं, वेदों ने भी पूरी विधि से यही सच्ची गवाही दी है।",
        ],
        "en": [
            "Fierce hunger for Maya and clinging never leaves the blind,",
            "Scooping up greedy haste, they plunge into the world-sea;",
            "Meanwhile waking saints enjoy the bliss of true Being—",
            "The very witness, says Saami, that the Vedas clearly gave.",
        ],
        "poetic_hi": (
            "अंधों की माया-मोह की तलब कभी न मिटी,\n"
            "लालच की उतावली धर भवसागर गिरे;\n"
            "कुछ जागे साधुजन निज रूप का सुख पाए—\n"
            "सामी! वेदों ने यही सच्ची साखी दे दी!"
        ),
        "poetic_en": (
            "Unblinking hunger for illusion never quits the blind,\n"
            "Scooping greed in haste to sink inside the sea behind.\n"
            "Waking saints taste pure joy inside their own true Form—\n"
            "The clear eternal witness confirmed past every storm."
        ),
        "explanation_hi": "वेदों की गवाही भी अनुभव से जुड़ती है—जहाँ लालच की उतावली रुकती है, वहीं स्वरूप का सुख प्रकट होता है।",
        "explanation_en": "Scriptural testimony and saints' direct bliss say the exact same thing: drop greedy haste and taste Being.",
    },
    {
        "uid": "saami_agyani_be_085",
        "sloka_num": 140,
        "orig_sloka_num": 85,
        "sub_section": "Agyani (Be)",
        "book_page": 152,
        "pdf_page": 167,
        "variants_note": "paired with #89; crores of imagined births vs awakened souls fixing pure consciousness on sameness",
        "lines_dev": [
            "अॻियों आई ओत, अंधनि खे अॻियान जी,",
            "पाई पवनि पाणहीं, कलपित जनम कोट,",
            "सुजाॻनि सती वदी, भोली परिचनि पोत,",
            "चेतन अती चोत, सामी लाइनि सम जी।",
        ],
        "lines_roman": [
            "aɠiyoṁ āī ota, aṁdhani khe aɠiyāna jī,",
            "pāī pavani pāṇahīṁ, kalapita janama koṭa,",
            "sujāɠani satī vadī, bholī paricani pota,",
            "cetana atī cota, sāmī lāini sama jī.",
        ],
        "hi": [
            "अंधों के सामने अज्ञान का घना परदा उतर आया,",
            "अपने ही हाथों उन्होंने करोड़ों काल्पनिक जन्म ओढ़कर गँवा दिए,",
            "जबकि जाग्रत जनों ने भोले विश्वास की गाँठ पहचानकर सत्य को थामा—",
            "और, सामी कहते हैं, चेतन की ऊँची चोटी पर समता की लगन लगा दी।",
        ],
        "en": [
            "A thick veil of ignorance fell before sightless eyes,",
            "Piling ten million imagined births upon themselves by hand;",
            "Yet awakened ones saw cleanly past blind custom to Truth—",
            "Anchoring waking awareness, says Saami, atop the peak of poise.",
        ],
        "poetic_hi": (
            "अज्ञान का परदा अंधों के आगे छा गया,\n"
            "खुद ही करोड़ों कल्पित जनम ओढ़ गिर गए;\n"
            "जाग्रत जनों ने सच की सही थाह पाई—\n"
            "चेतन की चोटी चढ़ सामी समता से मिल गए!"
        ),
        "poetic_en": (
            "A curtain of unknowing swung low before their eyes,\n"
            "Dressing themselves inside ten million fancied lives.\n"
            "Awake ones tested gently and recognized pure Truth—\n"
            "Steadying awareness bright on poised, timeless youth."
        ),
        "explanation_hi": "'कलपित जनम कोट'—अनेक जन्मों की लंबी श्रृंखला का मूल भी हमारी अपनी कल्पना है; समता की चोटी पर वह ठहरती नहीं।",
        "explanation_en": "Even crores of imagined rounds thin out from atop clear, even awareness.",
    },
    {
        "uid": "saami_agyani_be_086",
        "sloka_num": 141,
        "orig_sloka_num": 86,
        "sub_section": "Agyani (Be)",
        "book_page": 152,
        "pdf_page": 167,
        "variants_note": "vivid royal-court image: awakened sultans dispensing undivided justice ('करिनि अदालत अनीती')",
        "lines_dev": [
            "अण हूंदी अॻियान, ॾिनी ओत अंधनि खे,",
            "सुत सुध सरूप जी, सुध बुध रखिनि कान,",
            "करिनि अदालत अनीती, सुजाॻा सुलतान,",
            "रहनि मंझि जहान, सदा अलिपु अकास जान।",
        ],
        "lines_roman": [
            "aṇa hūṁdī aɠiyāna, ɗinī ota aṁdhani khe,",
            "suta sudha sarūpa jī, sudha budha rakhini kāna,",
            "karini adālata anītī, sujāɠā sulatāna,",
            "rahani maṁjhi jahāna, sadā alipu akāsa jāna.",
        ],
        "hi": [
            "असत् अज्ञान ने अंधों के आगे परदा डाल रखा है,",
            "वे शुद्ध स्वरूप की रत्ती भर भी सुध-बुध नहीं रखते,",
            "जबकि जाग्रत सुलतान संत सदा अद्वैत और निष्पक्ष न्याय की अदालत लगाते हैं—",
            "और जगत के बीच रहते हुए भी आकाश की भाँति सदा अलिप्त रहते हैं!",
        ],
        "en": [
            "Unreal ignorance threw a screen before blind eyes,",
            "Keeping zero memory or sense of pure true Being;",
            "Meanwhile waking sovereign saints hold court in undivided justice—",
            "Walking right inside the world, spotless always like the sky!",
        ],
        "poetic_hi": (
            "झूठे अज्ञान ने अंधों आगे परदा डाल दिया,\n"
            "शुद्ध रूप की सुध-बुध तक भुला दिया;\n"
            "जागे सुलतान तो अद्वैत न्याय की अदालत लगाएं—\n"
            "जग में रहकर भी गगन से अलिप्त बने जाएं!"
        ),
        "poetic_en": (
            "Unreal fog draped heavily across sightless eyes,\n"
            "Leaving not one glimmer of true Being past disguise.\n"
            "Waking sultans hold pure court where undivided truth reigns—\n"
            "Walking through the crowded world spotless past all stains."
        ),
        "explanation_hi": "'करिनि अदालत अनीती, सुजाॻा सुलतान'—आत्म-ज्ञानी संसार में निष्क्रिय नहीं, बल्कि निष्पक्ष समता के सच्चे बादशाह हैं।",
        "explanation_en": "Awakened kings govern calmly without favoritism, untouched by the market noise around them.",
    },
    {
        "uid": "saami_agyani_be_087",
        "sloka_num": 142,
        "orig_sloka_num": 87,
        "sub_section": "Agyani (Be)",
        "book_page": 152,
        "pdf_page": 167,
        "variants_note": "fn.1-2 धायो = दौड़ियो/ढकियो; waking straight into effortless repose ('ऐन अखर आराम में')",
        "lines_dev": [
            "भोली भुलायो, अण हूंदी अॻियान जी,",
            "ॿनी ॾेई पाण खे, दह दिसा धायो,",
            "सपने में सामी चए, सभु रंगु रचायो,",
            "अख खुली आयो, ऐन अखर आराम में।",
        ],
        "lines_roman": [
            "bholī bhulāyo, aṇa hūṁdī aɠiyāna jī,",
            "ɓanī ɗeī pāṇa khe, daha disā dhāyo,",
            "supane meṁ sāmī cae, sabhu raṁgu racāyo,",
            "akha khulī āyo, aina akhara ārāma meṁ.",
        ],
        "hi": [
            "असत् अज्ञान की भूल-भुलैया ने भोले जीव को भटका दिया,",
            "स्वयं को बाँधकर यह दसों दिशाओं में दौड़ता फिरा,",
            "सामी कहते हैं, सपने के भीतर ही यह सारा रंग-तमाशा रचा गया था—",
            "आँख खुलते ही वह सीधे सच्चे अविनाशी विश्राम में आ पहुँचा!",
        ],
        "en": [
            "Unreal ignorance led the simple soul straight off the track,",
            "Tying himself fast while sprinting all ten directions;",
            "All that bright spectacle unfolded inside a dream, says Saami—",
            "One blink awake brought him straight into true, endless rest!",
        ],
        "poetic_hi": (
            "झूठे अज्ञान ने भोले को खूब भरमाया,\n"
            "खुद को बाँध दसों दिशाओं में दौड़ाया;\n"
            "सपने में ही सामी सारा खेल रचा था—\n"
            "आँख खुली तो सीधा अटल आराम में आया!"
        ),
        "poetic_en": (
            "Hollow fog misled the trusting heart off the road,\n"
            "Racing all ten points lashed underneath its self-tied load.\n"
            "Inside a dream the whole bright circus painted out its play—\n"
            "Blink awake: true endless rest opens wide today."
        ),
        "explanation_hi": "'ऐन अखर आराम में'—दस दिशाओं की दौड़ किसी स्टेशन पर नहीं रुकती; आँख खुलने पर ही अविनाशी आराम मिलता है।",
        "explanation_en": "Sprinting across ten directions ends only the blink you open your eyes into quiet rest.",
    },
    {
        "uid": "saami_agyani_be_088",
        "sloka_num": 143,
        "orig_sloka_num": 88,
        "sub_section": "Agyani (Be)",
        "book_page": 153,
        "pdf_page": 168,
        "variants_note": "fn.1 दुर = तरफ़/पासो; calling Allah loud at dawn vs quiet awakened hearts drinking pure love's cup",
        "lines_dev": [
            "अंधनि ॾिनी अॻर, पुरिचिंता जी पाण खे,",
            "उचा सॾ अल्लाह खे, अती कनि उसुर,",
            "सामी सुजाॻा विया, धीरजु धारी दुर,",
            "परची पीअनि पुर, पाक पियालो प्रेम जो।",
        ],
        "lines_roman": [
            "aṁdhani ɗinī aɠara, puriciṁtā jī pāṇa khe,",
            "ucā saɗa allāha khe, atī kani usura,",
            "sāmī sujāɠā viyā, dhīraju dhārī dura,",
            "paracī pīani pura, pāka piyālo prema jo.",
        ],
        "hi": [
            "अंधों ने स्वयं अपने आप को भारी चिंता के हवाले कर दिया,",
            "भोर के समय ऊँचे स्वर में अल्लाह को पुकार-पुकारकर शोर करते हैं,",
            "सामी कहते हैं, जबकि जाग्रत जन धीरज धारण कर एक ओर शांत बैठ जाते हैं—",
            "और तृप्त होकर प्रेम का पवित्र और भरपूर प्याला पीते हैं!",
        ],
        "en": [
            "Blind souls handed themselves straight over to heavy worry,",
            "Shouting loud calls up to Allah at the break of dawn;",
            "Meanwhile awakened ones hold patience aside in quiet, says Saami—",
            "Drinking deep, content, from the pure brimming cup of love.",
        ],
        "poetic_hi": (
            "अंधों ने खुद को गहरी चिंता में सौंप दिया,\n"
            "भोर को ऊँची पुकार अल्लाह को लगाया;\n"
            "जाग्रत जन सामी धीरज धर एक ओर बैठे—\n"
            "तृप्त हो प्रेम का पाक प्याला भर पी गए!"
        ),
        "poetic_en": (
            "Blind hearts handed themselves over straight to nagging care,\n"
            "Sending loud cries toward Allah through the dawn-lit air.\n"
            "Awake ones step aside in quiet patience, cool and whole—\n"
            "Drinking down the brimming cup of pure love's sacred bowl."
        ),
        "explanation_hi": "कितना कोमल व्यंग्य व सत्य! ऊँची पुकार से अधिक गहरा संवाद धीरज और प्रेम के शांत प्याले में घटित होता है।",
        "explanation_en": "Shouting louder at dawn never outruns worry; quiet patience drinks straight from love's pure cup.",
    },
    {
        "uid": "saami_agyani_be_089",
        "sloka_num": 144,
        "orig_sloka_num": 89,
        "sub_section": "Agyani (Be)",
        "book_page": 153,
        "pdf_page": 168,
        "variants_note": "fn.2 कोट = करोड़; untouched by any blow, savoring true Being's bliss",
        "lines_dev": [
            "अंधनि ॾिनी ओत, अॻियों आस अॻियान जी,",
            "पाई पवनि पाणहीं, कलपित जनम कोट,",
            "सामी सुजाॻनि खे, कंहिंजी चले न चोट,",
            "सती परिचनि पोत, माणिनि सुखु सरूप जो।",
        ],
        "lines_roman": [
            "aṁdhani ɗinī ota, aɠiyoṁ āsa aɠiyāna jī,",
            "pāī pavani pāṇahīṁ, kalapita janama koṭa,",
            "sāmī sujāɠani khe, kaṁhiṁjī cale na coṭa,",
            "satī paricani pota, māṇini sukhu sarūpa jo.",
        ],
        "hi": [
            "अंधों ने अज्ञान की आस का परदा अपने ही आगे डाल लिया,",
            "अपने हाथों उन्होंने करोड़ों काल्पनिक जन्म ओढ़कर गँवा दिए,",
            "सामी कहते हैं, पर जाग्रत जनों पर किसी की कोई चोट नहीं चलती—",
            "वे सत्य को साधकर अपने स्वरूप का सहज सुख भोगते हैं।",
        ],
        "en": [
            "Blind minds hung the veil of ignorant hope right in front of them,",
            "Wrapping crores of imagined births round themselves by hand;",
            "Yet no blow at all can touch awakened souls, says Saami—",
            "Steadied in Truth, they savor the bliss of true Being.",
        ],
        "poetic_hi": (
            "अंधों ने अज्ञान की आस आगे डाल दी,\n"
            "खुद ही करोड़ों कल्पित जनम ओढ़ ली;\n"
            "जाग्रत जनों पर सामी किसी की चोट न चले—\n"
            "सत्य साध निज रूप का सुख भोग ली!"
        ),
        "poetic_en": (
            "Blind hands draped ignorance's dim hope across their gaze,\n"
            "Putting on ten million fancied lives through smoky days.\n"
            "No arrow ever lands upon the wide-awake, says Saami—\n"
            "Resting firm in Truth to savor Being endlessly."
        ),
        "explanation_hi": "'कंहिंजी चले न चोट'—जब भीतर अद्वैत सत्य स्थिर हो जाता है तो कोई बाहरी आघात वहाँ तक पहुँच ही नहीं पाता।",
        "explanation_en": "No dart hits steady awareness grounded inside true Being.",
    },
    {
        "uid": "saami_agyani_be_090",
        "sloka_num": 145,
        "orig_sloka_num": 90,
        "sub_section": "Agyani (Be)",
        "book_page": 153,
        "pdf_page": 168,
        "variants_note": "no bank or shore without insight's torch vs priceless ruby won without tying knots",
        "lines_dev": [
            "अंधनि राह अंधी, वली मति मशाल री,",
            "पवनि भव सागर में, लहनि कीन कंधी,",
            "सामी सुजाॻनि जी, मति सुजाॻी सुगंधी,",
            "विना ॻंढि बंधी, अनीत लालु अमोलहो।",
        ],
        "lines_roman": [
            "aṁdhani rāha aṁdhī, valī mati maśāla rī,",
            "pavani bhava sāgara meṁ, lahani kīna kaṁdhī,",
            "sāmī sujāɠani jī, mati sujāɠī sugaṁdhī,",
            "vinā ɠaṁḍhi baṁdhī, anīta lālu amolaho.",
        ],
        "hi": [
            "विवेक की मशाल के बिना अंधों की राह भी घनघोर अँधेरी होती है,",
            "भवसागर में गिरकर उन्हें दूर तक कोई किनारा नहीं मिलता,",
            "सामी कहते हैं, जबकि जाग्रत जनों की सुवासित और निर्मल बुद्धि होती है—",
            "बिना कोई गाँठ बाँधे वे उस अखंड अमूल्य लाल-रत्न को पा लेते हैं!",
        ],
        "en": [
            "Without insight's torch, the road ahead stays pitch-dark for the blind,",
            "Plunging into the world-sea, they spot no shore at all;",
            "Yet awakened minds stay bright and fragrant, says Saami—",
            "Claiming the priceless undivided ruby without tying one knot!",
        ],
        "poetic_hi": (
            "बिन मति की मशाल अंधों की राह अंधेरी,\n"
            "भवसागर में गिरकर कभी किनारा न मिले;\n"
            "जाग्रत जनों की सामी सुगंधित उजली मति—\n"
            "बिन गाँठ बाँधे अमोल अखंड लाल मिले!"
        ),
        "poetic_en": (
            "Missing insight's torch, the trail ahead lies dark and bare,\n"
            "No dry shore ever glimmers through the ocean anywhere.\n"
            "Awake ones carry fragrant minds lucid, bright, and free—\n"
            "Winning the priceless ruby with zero knots to see."
        ),
        "explanation_hi": "'विना ॻंढि बंधी, अनीत लालु अमोलहो'—रत्न को पल्ले बाँधने से संदेह बचता है; जाग्रत बुद्धि बिना गाँठ बाँधे ही अखंड लाल पा लेती है।",
        "explanation_en": "Tying knots breeds anxious guarding; a bright awake mind holds the priceless ruby completely free.",
    },
]
