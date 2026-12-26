#!/usr/bin/env python3
"""Batch 5.10d: Ishq (Be) #1-20 (san_0570.pdf pp.718-724, book pp.209-215, Part 2).

Extends Chapter 18 'ishq_ashiq' (UID 'saami_ang_18_ishq_ashiq', id=18).
Sequential sloka_num: 68..87 (preserving orig_sloka_num: 1..20).
Completes the entire Ishq section (87 slokas: Alif #1-67 + Be #1-20)!
Highlights include fish/deer/moth/chakori (#1), goat & lion (#6), evergreen garden (#11),
laddus of the Unreachable (#14), Raga Bilaval (#16), and eternal Eid finale (#20).
"""
from __future__ import annotations

CHAPTER_ID = "ishq_ashiq"
CHAPTER_UID = "saami_ang_18_ishq_ashiq"

SLOKAS: list[dict] = [
    {
        "uid": "saami_ishq_be_001",
        "sloka_num": 68,
        "orig_sloka_num": 1,
        "sub_section": "Ishq (Be)",
        "book_page": 209,
        "pdf_page": 718,
        "variants_note": "fn.1 sabitī, fn.2 pūyam/bhāva; Part 2 Ishq (Be) #1; fish, deer, moth, chakori",
        "lines_dev": [
            "इश्कु आसानु न जाण, सामी चयो सतगुरूअ,",
            "मछीअ मिरग भँवर कों, पुछी ॾिसु परवाणा,",
            "ॾिठो ॾिसी न रहे, पतंगु जलाए पाणु,",
            "चकोरीअ जो चंदर सां, हमेशा थी हितु रहे।",
        ],
        "lines_roman": [
            "iśku āsānu na jāṇa, sāmī cayo satagurūa,",
            "machīa miraga bhaṁvara koṁ, puchī ɗisu paravāṇā,",
            "ɗiṭho ɗisī na rahe, pataṁgu jalāe pāṇu,",
            "cakorīa jo caṁdara sāṁ, hameśā thī hitu rahe.",
        ],
        "hi": [
            "इश्क़ को कभी आसान मत समझ, सामी कहते हैं, सतगुरु ने यही बताया—",
            "ज़रा मछली, हिरन और भँवरे से पूछकर इसका सच्चा प्रमाण देख ले।",
            "दीपक की लौ देखकर पतंगा रुका नहीं रहता, स्वयं को जला डालता है,",
            "और चकोरी का चाँद के प्रति प्रेम सदैव अटल बना रहता है।",
        ],
        "en": [
            "Never call love an easy road, the true Guru told Saami—",
            "Ask the fish, the deer, and the humming bee for proof.",
            "Sighting the lamp, the moth cannot hold back and burns alive,",
            "And the moon-bird's love for the moon stands steadfast forever.",
        ],
        "poetic_hi": (
            "इश्क़ को सरल न मान कभी सतगुरु कहें पुकार,\n"
            "मछली-मृग और भँवरे से पूछ ले प्रमाण-सार;\n"
            "दीपक देख पतंगा जले तन-मन नहीं बचाए—\n"
            "चकोरी का चाँद-नेह सामी सदा अचल रह जाए।"
        ),
        "poetic_en": (
            "Never imagine love is soft, the Guru warned aloud—\n"
            "Question the fish, the deer, the bee beneath the passing cloud.\n"
            "One look at flame, and eager moths fling life away in light;\n"
            "The moon-bird locks her faithful gaze upon the moon all night."
        ),
        "explanation_hi": "मछली, मृग, भँवरा, पतंगा और चकोरी—पाँच प्रसिद्ध उपमाएँ प्रेम की आजीवन एकाग्रता बताती हैं।",
        "explanation_en": "Fish, deer, bee, moth, and moon-bird seal five classic emblems of single-hearted love.",
    },
    {
        "uid": "saami_ishq_be_002",
        "sloka_num": 69,
        "orig_sloka_num": 2,
        "sub_section": "Ishq (Be)",
        "book_page": 209,
        "pdf_page": 718,
        "variants_note": "Part 2 Ishq (Be) #2",
        "lines_dev": [
            "चित्त खे चकायो, इश्क छमाणो ओचती,",
            "बेही विच बाज़ार में, सभु खे लुटायो,",
            "सामी मिली सरूप सां, अचरज में आयो,",
            "नकी वंञायो, नकी पातो पाण री।",
        ],
        "lines_roman": [
            "citta khe cakāyo, iśka chamāṇo ocatī,",
            "behī vica bājāra meṁ, sabhu khe luṭāyo,",
            "sāmī milī sarūpa sāṁ, acaraja meṁ āyo,",
            "nakī vaṁñāyo, nakī pāto pāṇa rī.",
        ],
        "hi": [
            "अचानक आकर मदमस्त इश्क़ ने चित्त को चकित और स्तब्ध कर दिया,",
            "भरे बाज़ार के बीच बैठकर उसने अपना सब कुछ लुटा दिया।",
            "सामी कहते हैं, आत्म-स्वरूप से मिलकर वह भारी विस्मय में पड़ गया—",
            "न तो कुछ खोया था और न अपने आप से बाहर कुछ पाया था!",
        ],
        "en": [
            "All at once wild love dazzled and shook the quiet mind,",
            "Sitting right in the open bazaar, it gave away everything.",
            "Meeting his own Form, says Saami, wonder left him stunned—",
            "Nothing had ever been lost, nor anything won outside himself!",
        ],
        "poetic_hi": (
            "अचानक छक इश्क़ ने चित को दिया चकाय,\n"
            "भरे बाज़ार के बीच बैठ सब कुछ दिया लुटाय;\n"
            "स्वरूप संग मिल सामी अचरज में समाय—\n"
            "न कुछ खोया जीवन में न बाहर से कुछ आय।"
        ),
        "poetic_en": (
            "Wild love swooped down without a warning, dazzling the mind,\n"
            "And in the crowded marketplace gave every coin behind.\n"
            "Reaching his Form, amazement swept all reckoning away—\n"
            "Nothing was lost and nothing gained beyond himself that day."
        ),
        "explanation_hi": "'नकी वंञायो, नकी पातो'—अद्वैत बोध का यह मधुर विस्मय है कि आत्मा स्वयं पहले से ही पूर्ण थी।",
        "explanation_en": "Non-dual astonishment realizes nothing was ever missing beyond the Self.",
    },
    {
        "uid": "saami_ishq_be_003",
        "sloka_num": 70,
        "orig_sloka_num": 3,
        "sub_section": "Ishq (Be)",
        "book_page": 209,
        "pdf_page": 718,
        "variants_note": "fn.3 āhista/jhuriyo, fn.4 lasala, fn.5 umar jo muddo (life-term); Part 2 Ishq (Be) #3",
        "lines_dev": [
            "जीएं काठीअ खे घुणु, तीएं इश्कु लॻो अरवाह खे,",
            "लूंअ लूंअ में लॻो रहे, रातियूं ॾींह रुन जुहुण,",
            "समझे को सामी चए, प्रेमी पाके पर्णु,",
            "जंहिं कटाई कुअह, मेलो कियो महबूब सां।",
        ],
        "lines_roman": [
            "jīeṁ kāṭhīa khe ghuṇu, tīeṁ iśku laɠo aravāha khe,",
            "lūṁa lūṁa meṁ laɠo rahe, rātiyūṁ ɗīṁha runa juhuṇa,",
            "samajhe ko sāmī cae, premī pāke parṇu,",
            "jaṁhiṁ kaṭāī kuaha, melo kiyo mahabūba sāṁ.",
        ],
        "hi": [
            "जैसे लकड़ी को घुण लग जाता है, वैसे ही इश्क़ आत्मा को लग गया,",
            "रोम-रोम में लगा रहकर वह रात-दिन धीरे-धीरे भीतर से गलाता रहता है।",
            "सामी कहते हैं, कोई पक्का प्रेमी ही इस कर्म-अवधि के रहस्य को समझ पाता है,",
            "जिसने अपने दोष काटकर प्रियतम के साथ स्थायी मेल कर लिया।",
        ],
        "en": [
            "As woodworms work through timber, love settled in the spirit,",
            "Gnawing pore by pore through weeping nights and days.",
            "Only a seasoned lover grasps this quiet life-debt, says Saami—",
            "Clearing his span cleanly to join the Beloved at last.",
        ],
        "poetic_hi": (
            "ज्यों काठ को घुण खाए त्यों इश्क़ लगा अरवाह,\n"
            "रोम-रोम में रात-दिन धीरे-धीरे गलाए राह;\n"
            "पक्का प्रेमी ही समझे सामी समय का खेल—\n"
            "काट बंधन की बेड़ियाँ किया प्रीतम संग मेल।"
        ),
        "poetic_en": (
            "As borers hollow seasoned timber, love took up its trade,\n"
            "Slowly dissolving every pore through tears and evening shade.\n"
            "Only a ripe devotee reads time's allotted span—\n"
            "Paying off the debt to merge back where it all began."
        ),
        "explanation_hi": "धीरे-धीरे अहंकार को खोखला करने वाला प्रेम अंततः कर्म-अवधि पूरी कर प्रियतम से मिलाता है।",
        "explanation_en": "Quiet, patient hollowing clears life's debt and completes reunion.",
    },
    {
        "uid": "saami_ishq_be_004",
        "sloka_num": 71,
        "orig_sloka_num": 4,
        "sub_section": "Ishq (Be)",
        "book_page": 210,
        "pdf_page": 719,
        "variants_note": "Part 2 Ishq (Be) #4",
        "lines_dev": [
            "बेहद बाणु लॻो, जंहिंखे इश्क अगम जो,",
            "मिली तंहिं महबूब सां, पोलो परमु पॻो,",
            "गणे कीन अंदर में, परचनि पियो अॻो,",
            "विकटी दूरि डगो, सामी माणे सेज सुखु।",
        ],
        "lines_roman": [
            "behada bāṇu laɠo, jaṁhiṁkhe iśka agama jo,",
            "milī taṁhiṁ mahabūba sāṁ, polo paramu paɠo,",
            "gaṇe kīna aṁdara meṁ, paracani piyo aɠo,",
            "vikaṭī dūri ḍago, sāmī māṇe seja sukhu.",
        ],
        "hi": [
            "जिस पर अगम्य इश्क़ का असीम बाण आकर लग गया,",
            "प्रियतम से मिलते ही उसका सारा परम-भ्रम खुलकर खोखला साबित हुआ।",
            "अब भीतर वह कुछ गिनता नहीं, बल्कि आगे के प्रत्यक्ष मिलन को परख लेता है,",
            "दुर्गम भय और छल को हटाकर, सामी कहते हैं, वह सुख की सेज भोगता है।",
        ],
        "en": [
            "Struck cleanly by the boundless arrow of unreachable love,",
            "Union exposed how hollow every stubborn doubt had been.",
            "Counting nothing left inside, he walks straight into closeness—",
            "Throwing harsh deceit aside to rest on bliss's couch.",
        ],
        "poetic_hi": (
            "अगम इश्क़ का असीम बाण जिसको लगा सटीक,\n"
            "प्रीतम मिल सब भरम खुला निकला बिल्कुल फीक;\n"
            "भीतर कुछ न गिने अब आगे का हो मेल—\n"
            "कठिन डर को दूर कर सामी सुख-सेज झेल।"
        ),
        "poetic_en": (
            "Pierced straight through by boundless love's unreachable bright dart,\n"
            "Union cracked illusion bare right inside the heart.\n"
            "Tallying no old ledger now, stepping forward free—\n"
            "He casts harsh fear away and rests in quiet harmony."
        ),
        "explanation_hi": "'बेहद बाणु'—अगम्य प्रेम के एक बाण से मन की सारी गिनती और भ्रम समाप्त हो जाते हैं।",
        "explanation_en": "One arrow from the Unreachable clears mental tallies and opens restful union.",
    },
    {
        "uid": "saami_ishq_be_005",
        "sloka_num": 72,
        "orig_sloka_num": 5,
        "sub_section": "Ishq (Be)",
        "book_page": 210,
        "pdf_page": 719,
        "variants_note": "fn.1 paidā thiyo (arose), fn.2 poitī (backward); Part 2 Ishq (Be) #5",
        "lines_dev": [
            "अची इश्कु अटो, जानी तुंहिंजो जीअ में,",
            "तंहिं हालो बेहालु कियो, वजे पेरु पुठो,",
            "घली वियो गुमराह में, पुछे कीन कुणो,",
            "रहंदीन अञा रुणो, की कंदीन महर मुन ते?",
        ],
        "lines_roman": [
            "acī iśku aṭo, jānī tuṁhiṁjo jīa meṁ,",
            "taṁhiṁ hālo behālu kiyo, vaje peru puṭho,",
            "ghalī viyo gumarāha meṁ, puche kīna kuṇo,",
            "rahaṁdīna añā ruṇo, kī kaṁdīna mahara muna te?",
        ],
        "hi": [
            "हे प्रिय, तेरा इश्क़ आकर मेरे हृदय में गहरे उत्पन्न हो गया,",
            "उसने मुझे ऐसा बेहाल कर दिया कि मेरे कदम उल्टे ही पड़ने लगे।",
            "भ्रमित और बेसुध होकर भी अब मैं किसी से राह नहीं पूछता—",
            "क्या तू अभी भी रूठा रहेगा, या मुझ दीन पर कुछ कृपा करेगा?",
        ],
        "en": [
            "Beloved, love for You sprang up deep inside my chest,",
            "Shaking my composure till my steps turned backward on the lane.",
            "Lost past asking anyone which corner holds the road—",
            "Will You stay angry still, or turn Your mercy onto me?",
        ],
        "poetic_hi": (
            "जानी तेरा इश्क़ आ उगा हृदय के बीच,\n"
            "किया मुझे बेहाल कदम उलटे लगे खींच;\n"
            "बेसुध हो अब कौन डगर किससे पूछने जाऊं—\n"
            "रूठे रहोगे अभी भी या कृपा तेरी पाऊं?"
        ),
        "poetic_en": (
            "Friend, love for You burst open right inside my quiet breast,\n"
            "Unsteadying my careful stride and stealing every rest.\n"
            "Too dazed to ask a passerby which path might lead me right—\n"
            "Will You stay aloof, or grant this humbled heart Your light?"
        ),
        "explanation_hi": "प्रियतम से यह मीठा उलाहना प्रेम की उस दशा को दर्शाता है जहाँ भक्त केवल कृपा की प्रतीक्षा करता है।",
        "explanation_en": "Tender reproach voices the helpless moment where nothing helps except sheer grace.",
    },
    {
        "uid": "saami_ishq_be_006",
        "sloka_num": 73,
        "orig_sloka_num": 6,
        "sub_section": "Ishq (Be)",
        "book_page": 210,
        "pdf_page": 719,
        "variants_note": "fn.3 mare thiyana tāīṁ (until death); Part 2 Ishq (Be) #6; goat & lion image",
        "lines_dev": [
            "रोए रातियूं ॾींह, आशिकु काण अजीब जी,",
            "दांह करे दरद सां, नीयो नेहोड़े नेहु,",
            "जीएं बन में बकरी, घेरे केहरि सिंह,",
            "सामी चए सरीअं, दरदु न मिटे दरस री।",
        ],
        "lines_roman": [
            "roe rātiyūṁ ɗīṁha, āśiku kāṇa ajība jī,",
            "dāṁha kare darada sāṁ, nīyo nehoṛe nehu,",
            "jīeṁ bana meṁ bakarī, ghere kehari siṁha,",
            "sāmī cae sarīaṁ, daradu na miṭe darasa rī.",
        ],
        "hi": [
            "उस अद्भुत प्रभु के लिए आशिक़ रात-दिन रोता रहता है,",
            "पीड़ा से पुकारता हुआ कहता है—मेरा हृदय तो प्रेम ने जकड़ लिया है।",
            "ठीक वैसे ही जैसे जंगल में किसी निरीह बकरी को भयानक सिंह घेर ले,",
            "सामी कहते हैं, मरते दम तक दर्शन बिना यह दर्द नहीं मिटता।",
        ],
        "en": [
            "Day and night the lover weeps for the Wondrous One,",
            "Crying out in ache that love has dragged the heart away.",
            "Helpless as a stray goat ringed inside the woods by a lion—",
            "Until death, says Saami, nothing heals that pain except sight.",
        ],
        "poetic_hi": (
            "रात-दिन रोए आशिक़ अद्भुत प्रीतम काज,\n"
            "दर्दभरी पुकार करे प्रेम ने बांधी लाज;\n"
            "ज्यों बन में बकरी को घेर ले केहरि सिंह विकराल—\n"
            "सामी मरते दम तक दरस बिन न मिटे यह हाल।"
        ),
        "poetic_en": (
            "Nights and days the lover cries toward the Wondrous One,\n"
            "Calling out that tenderness has left his strength undone.\n"
            "Cornered like a forest goat beneath a lion's gaze—\n"
            "Till dying breath, says Saami, sight alone lifts off the haze."
        ),
        "explanation_hi": "'बन में बकरी घेरे केहरि सिंह'—अत्यंत मार्मिक उपमा बताती है कि प्रेम के शिकंजे से भागने का कोई मार्ग नहीं।",
        "explanation_en": "A goat encircled by a lion conveys the irresistible, inescapable grip of longing.",
    },
    {
        "uid": "saami_ishq_be_007",
        "sloka_num": 74,
        "orig_sloka_num": 7,
        "sub_section": "Ishq (Be)",
        "book_page": 211,
        "pdf_page": 720,
        "variants_note": "fn.1 bolī; Part 2 Ishq (Be) #7 (scan header typo reads 'Mahabbat')",
        "lines_dev": [
            "तुंहिंजे इश्क फटे, जानी जीउ दुखी कियो,",
            "रोए रतु अखिन मूं, रातियूं ॾींह रती,",
            "करी महर मुन ते, अची दुखु कटे,",
            "विही कीन सती, सुतह मिलु सामी चए।",
        ],
        "lines_roman": [
            "tuṁhiṁje iśka phaṭe, jānī jīu dukhī kiyo,",
            "roe ratu akhina mūṁ, rātiyūṁ ɗīṁha ratī,",
            "karī mahara muna te, acī dukhu kaṭe,",
            "vihī kīna satī, sutaha milu sāmī cae.",
        ],
        "hi": [
            "हे जानी, तेरे इश्क़ के घाव ने मेरी आत्मा को अत्यंत दुखी कर दिया है,",
            "रात-दिन आँखों से खून के आँसू बहाती हुई पुकारती रहती है।",
            "मुझ पर कृपा करके आकर मेरा यह दुःख काट दे—",
            "सामी कहते हैं, दूर बैठकर यूँ न रह, स्वतः आकर मुझसे मिल जा।",
        ],
        "en": [
            "Beloved, wounds of loving You have bruised my aching soul,",
            "Shedding crimson tears across both night and waking day.",
            "Show mercy on this humble one and come to slice the pain—",
            "Do not keep seated far away; meet me freely, pleads Saami.",
        ],
        "poetic_hi": (
            "जानी तेरे इश्क़ के घाव से जी हुआ बेहाल,\n"
            "रात-दिन रोए रत-अश्रु नैनों की धार लाल;\n"
            "कर कृपा अब काट दे सब विरह की पीर—\n"
            "दूर न बैठ सामी आ मिल सहज सुधीर।"
        ),
        "poetic_en": (
            "Wounded by devotion's shaft, my spirit feels undone,\n"
            "Crimson teardrops falling bright beneath both moon and sun.\n"
            "Turn Your mercy kindly near and pare away the smart—\n"
            "Quit sitting far away and meet this eager, open heart."
        ),
        "explanation_hi": "यह आर्त पुकार भक्त के हृदय में कृपा के लिए पूर्ण निर्भरता को प्रकट करती है।",
        "explanation_en": "An intimate plea begging the Friend to step close rather than linger afar.",
    },
    {
        "uid": "saami_ishq_be_008",
        "sloka_num": 75,
        "orig_sloka_num": 8,
        "sub_section": "Ishq (Be)",
        "book_page": 211,
        "pdf_page": 720,
        "variants_note": "Part 2 Ishq (Be) #8; nightingale image",
        "lines_dev": [
            "बुलबुल कनि पुकार, फटिया इश्क फिराक जा,",
            "सामी चवनि मिलु सुपिरी, रोअनि ज़ारो ज़ार,",
            "लूंअ लूंअ मंझि लगी रहे, तिकी तुंहिंजी तार,",
            "सुतह लहु संभार, न त ॾियूं था दमु दरद सां।",
        ],
        "lines_roman": [
            "bulabula kani pukāra, phaṭiyā iśka phirāka jā,",
            "sāmī cavani milu supirī, roani jāro jāra,",
            "lūṁa lūṁa maṁjhi lagī rahe, tikī tuṁhiṁjī tāra,",
            "sutaha lahu saṁbhāra, na ta ɗiyūṁ thā damu darada sāṁ.",
        ],
        "hi": [
            "विरह-इश्क़ से घायल प्रेमी बुलबुल की तरह करुण पुकार करते हैं,",
            "सामी कहते हैं, फूट-फूट कर रोते हुए कहते हैं—हे सुंदर प्रियतम, मिल जाओ!",
            "हमारे रोम-रोम में तेरी ही तीखी तड़प-तार बजी हुई है,",
            "आकर स्वतः सुध ले लो, नहीं तो हम पीड़ा में प्राण त्याग देंगे।",
        ],
        "en": [
            "Wounded by longing's separation, lovers cry like nightingales,",
            "Weeping bitter floods, says Saami—Oh Lovely One, appear!",
            "Across our every pore Your keen wire hums without a pause—",
            "Come tend us freely now, or else we yield our breath in pain.",
        ],
        "poetic_hi": (
            "विरह-इश्क़ से घायल बुलबुल जैसी पुकार,\n"
            "सामी फूट रो-रो कहें मिल जा प्रीतम यार;\n"
            "रोम-रोम में तेरी ही तीखी तान है तार—\n"
            "सुध ले लो खुद आके न तो प्राण जाएं हार।"
        ),
        "poetic_en": (
            "Like wounded nightingales they call beneath the quiet sky,\n"
            "Weeping hard, says Saami: Beloved, draw close by!\n"
            "Through every pore Your taut wire vibrates fierce and bright—\n"
            "Come gently save us now, or breath escapes into the night."
        ),
        "explanation_hi": "'बुलबुल पुकार' और 'तिकी तार'—सूफ़ी और सिंधी काव्य का संगम इस विरह-गीत को अत्यंत करुण बनाता है।",
        "explanation_en": "Nightingale song and humming heart-wire blend Sufi tenderness with Sindhi lyricism.",
    },
    {
        "uid": "saami_ishq_be_009",
        "sloka_num": 76,
        "orig_sloka_num": 9,
        "sub_section": "Ishq (Be)",
        "book_page": 211,
        "pdf_page": 720,
        "variants_note": "Part 2 Ishq (Be) #9",
        "lines_dev": [
            "को अॻी बी आशिकु थियो, की असीं थियासी सुपिरी?",
            "दरद डेरो कियो दिल में, यारी पेच पियो,",
            "रुअंदी रुअंदी राति ॾींहुं, पिली तनु वियो,",
            "अची को बियो, सुधि लहंदो सामी चए?",
        ],
        "lines_roman": [
            "ko aɠī bī āśiku thiyo, kī asīṁ thiyāsī supirī?",
            "darada ḍero kiyo dila meṁ, yārī peca piyo,",
            "ruaṁdī ruaṁdī rāti ɗīṁhuṁ, pilī tanu viyo,",
            "acī ko biyo, sudhi lahaṁdo sāmī cae?",
        ],
        "hi": [
            "हे प्रिय, क्या पहले भी कोई ऐसा आशिक़ हुआ था, या केवल हम ही ऐसे बने?",
            "दर्द ने मेरे दिल में डेरा डाल दिया है और मैत्री का पेच उलझ गया है।",
            "रात-दिन रोते-रोते मेरा यह शरीर बिल्कुल पीला और दुर्बल पड़ गया—",
            "सामी कहते हैं, क्या कोई और आकर भी मेरी सुध लेने वाला है?",
        ],
        "en": [
            "Has any soul before us ever loved like this, Beloved?",
            "Grief pitched its camp inside the heart where friendship's knot drew tight.",
            "Weeping steadily day and night has paled this fragile frame—",
            "Who else, asks Saami, could step in and tend a heart like mine?",
        ],
        "poetic_hi": (
            "क्या पहले भी कोई आशिक़ हुआ था ऐसे हाल,\n"
            "दर्द ने दिल में डेरा डाला पड़ा यारी का जाल;\n"
            "रात-दिन रो-रो पीला पड़ा यह पूरा तन—\n"
            "सामी कौन और सुध लेगा सिवा तेरे सजन।"
        ),
        "poetic_en": (
            "Did anyone before us love so fiercely, Friend and Lord?\n"
            "Pain pitched a steady tent right where Your secret knot was scored.\n"
            "Day and night of weeping left this body pale and thin—\n"
            "Who else could come to care for me, asks Saami, deep within?"
        ),
        "explanation_hi": "हर सच्चे प्रेमी को अपना विरह अनोखा लगता है; यही अनन्यता प्रभु को पुकारती है।",
        "explanation_en": "Every grieving heart feels uniquely stranded—until it realizes only the Friend suffices.",
    },
    {
        "uid": "saami_ishq_be_010",
        "sloka_num": 77,
        "orig_sloka_num": 10,
        "sub_section": "Ishq (Be)",
        "book_page": 212,
        "pdf_page": 721,
        "variants_note": "Part 2 Ishq (Be) #10",
        "lines_dev": [
            "पाण इश्क सूरी, कियो वसि विसाह सां,",
            "मासु काॾाईं मन कसी, सामी सभु कोरी,",
            "बाकी बोलो पंजरो, रगनि रुलियूं नूरी,",
            "आअ पिरिनि ओरी, न त ॾियूं था दमु दरद में।",
        ],
        "lines_roman": [
            "pāṇa iśka sūrī, kiyo vasi visāha sāṁ,",
            "māsu kāɗāīṁ mana kasī, sāmī sabhu korī,",
            "bākī bolo paṁjaro, ragani ruliyūṁ nūrī,",
            "āa pirini orī, na ta ɗiyūṁ thā damu darada meṁ.",
        ],
        "hi": [
            "विश्वास के साथ मैंने स्वयं इश्क़ की शूली को अपने वश में अपना लिया,",
            "सामी कहते हैं, मन ने मानो कसकर सारा मांस और मोह खुरच दिया।",
            "अब केवल हड्डियों का पिंजरा और प्रकाशमयी नसें शेष बची हैं—",
            "हे प्रियतम, अब समीप आ जाओ, नहीं तो दर्द में प्राण छोड़ दूँगा।",
        ],
        "en": [
            "In steady trust I willingly embraced love's waiting stake,",
            "Mind scraped clean of clinging flesh, says Saami, down to bone.",
            "Only a frail ribcage and luminous veins are left alive—",
            "Come close, Beloved, or my breath slips out inside this ache.",
        ],
        "poetic_hi": (
            "श्रद्धा संग मैंने खुद ही अपनाई इश्क़-सूरी,\n"
            "मन-मोह को खुरच सामी की सब चाहें पूरी;\n"
            "बचा सिर्फ हड्डी-पिंजरा रगों में नूरी तान—\n"
            "आ जा प्रीतम पास अब न तो निकल जाएं प्राण।"
        ),
        "poetic_en": (
            "With trusting hands I clasped love's waiting gallows as my own,\n"
            "Scraping heavy ego down until it thinned to bone.\n"
            "Only a light cage stays alive with veins humming of light—\n"
            "Step closer, Friend, or parting breath dissolves into the night."
        ),
        "explanation_hi": "'बोलो पंजरो, रगनि रुलियूं नूरी'—विरह की तपस्या से देह केवल ज्योतिर्मय वाद्ययंत्र बनकर रह जाती है।",
        "explanation_en": "Stripped clean by longing, the frame turns into a hollow cage whose veins hum with light.",
    },
    {
        "uid": "saami_ishq_be_011",
        "sloka_num": 78,
        "orig_sloka_num": 11,
        "sub_section": "Ishq (Be)",
        "book_page": 212,
        "pdf_page": 721,
        "variants_note": "Part 2 Ishq (Be) #11; Prem-Nagar evergreen in winter",
        "lines_dev": [
            "मन मोही मधुकरा, जंहिंखे इश्क आधारु कियो,",
            "लोड़ी लधो लिव सां, दिल मूं तंहिं दिलबरा,",
            "कहिंखे सले कीनकी, पाई प्रेम नगरु,",
            "सदा बाग़ु बहारु, सामी रहे सियारे में।",
        ],
        "lines_roman": [
            "mana mohī madhukarā, jaṁhiṁkhe iśka ādhāru kiyo,",
            "loṛī ladho liva sāṁ, dila mūṁ taṁhiṁ dilabarā,",
            "kahiṁkhe sale kīnakī, pāī prema nagaru,",
            "sadā bāgu bahāru, sāmī rahī siyāre meṁ.",
        ],
        "hi": [
            "मन-रूपी भँवरे ने जिसे प्रेम का आधार बनाकर मोह लिया,",
            "उसने लिव लगाकर खोजा और अपने ही दिल में उस दिलबर को पा लिया।",
            "प्रेम-नगर पाकर वह किसी को उसका भेद नहीं सुनाता—",
            "सामी कहते हैं, कड़ाके की सर्दी में भी उसका उपवन सदा बहार रहता है।",
        ],
        "en": [
            "Once the bee-like mind took love as its sweet resting flower,",
            "Seeking in quiet longing, it found the Beloved in the heart.",
            "Reaching Love's own town, it never gossips out the key—",
            "Even in dead winter, says Saami, that garden blooms green.",
        ],
        "poetic_hi": (
            "मन-भँवरा मोहित हुआ इश्क़-आधार लगाय,\n"
            "खोज लिया दिल के भीतर दिलबर को लिव लाय;\n"
            "प्रेम-नगर पाकर कभी न कहे किसी से भेद—\n"
            "सामी कड़े सियारे में भी सदा बहार अछेद।"
        ),
        "poetic_en": (
            "Charmed like a honey-bee that chooses love's eternal bloom,\n"
            "The heart searched deep inside itself and met Him in its room.\n"
            "Winning Love's own city, not a boast escapes the tongue—\n"
            "Even in frostiest winter there, the garden stays bright young."
        ),
        "explanation_hi": "'सदा बाग़ु बहारु सियारे में'—प्रेम-नगर के भीतर बाहरी मौसम की ठंडक कभी असर नहीं करती।",
        "explanation_en": "Inside Love's city, winter winds never steal the garden's perpetual spring.",
    },
    {
        "uid": "saami_ishq_be_012",
        "sloka_num": 79,
        "orig_sloka_num": 12,
        "sub_section": "Ishq (Be)",
        "book_page": 212,
        "pdf_page": 721,
        "variants_note": "fn.1 pulū/viciyū, fn.2 rajiyo (saturated); Part 2 Ishq (Be) #12; eastern dawn",
        "lines_dev": [
            "अजबु इश्क घणे, पिअंदड़ो मनु पतियो,",
            "अविद्या उंधे न रहे, पूरब पिरह फुटी,",
            "सामी ॾिसी सरूप खे, अलइह लत लथी,",
            "सुतह सिध छटी, बंधन बिया बियाईअ जा।",
        ],
        "lines_roman": [
            "ajabu iśka ghaṇe, piaṁdaṛo manu patiyo,",
            "avidyā uṁdhe na rahe, pūraba piraha phuṭī,",
            "sāmī ɗisī sarūpa khe, alaiha lata lathī,",
            "sutaha sidha chaṭī, baṁdhana biyā biyāīa jā.",
        ],
        "hi": [
            "इस अद्भुत और गहन इश्क़ ने पान करने वाले मन को पूर्ण संतुष्ट कर दिया,",
            "पूरब दिशा में उषा की पहली किरण फूटते ही अविद्या का अंधेरा टिक न सका।",
            "सामी कहते हैं, आत्म-स्वरूप को देखकर उसे अलौकिक लगन लग गई,",
            "और स्वतः ही द्वैत के सारे पुराने बंधन कटकर गिर पड़े।",
        ],
        "en": [
            "Wondrous, overflowing love deeply satisfied the drinking heart,",
            "As eastern dawn cracked bright, ignorance's dark vanished.",
            "Sighting the Form, says Saami, caught an unearthly pull—",
            "Snapping loose of themselves every tie born of twoness.",
        ],
        "poetic_hi": (
            "गहन अजब इश्क़ पीकर मन पूरा पतियाय,\n"
            "पूरब पिरह फूटते ही अविद्या तम मिट जाय;\n"
            "सामी स्वरूप देख चढ़ी अलौकिक प्रीत अछेद—\n"
            "सहज ही टूट पड़े सब द्वैत-बंध के भेद।"
        ),
        "poetic_en": (
            "Deep, startling love quenched thirst inside the drinking heart at last,\n"
            "As eastern daybreak cracked the rim, blindness' dark ran past.\n"
            "Seeing the true Form awakened longing clean and free—\n"
            "Every knot of twoness snapped itself spontaneously."
        ),
        "explanation_hi": "'पूरब पिरह फुटी'—भोर की पहली लालिमा जैसे अंधेरा हटाती है, वैसे ही आत्म-दर्शन द्वैत के बंधन काटता है।",
        "explanation_en": "Eastern dawn cracking open mirrors non-dual sight cutting every knot of twoness.",
    },
    {
        "uid": "saami_ishq_be_013",
        "sloka_num": 80,
        "orig_sloka_num": 13,
        "sub_section": "Ishq (Be)",
        "book_page": 213,
        "pdf_page": 722,
        "variants_note": "Part 2 Ishq (Be) #13",
        "lines_dev": [
            "आशिकनि असली, प्रियतम लधो पांहिंजो,",
            "सीतलु थिया सामी चए, मिटी कलप कुली,",
            "माणिनि दौर दरस जे, खुशीअ सां खुली,",
            "परम मंझि पली, कॾी पवनि कीनकी।",
        ],
        "lines_roman": [
            "āśikani asalī, priyatama ladho pāṁhiṁjo,",
            "sītalu thiyā sāmī cae, miṭī kalapa kulī,",
            "māṇani daura darasa je, khuśīa sāṁ khulī,",
            "parama maṁjhi palī, kaɗī pavani kīnakī.",
        ],
        "hi": [
            "सच्चे और खांटी आशिक़ों ने अपने प्रियतम को पा लिया,",
            "सारी कल्पना के मिटते ही, सामी कहते हैं, वे शीतल हो गए।",
            "खुशी में खिलकर वे नित्य दर्शन की लहरें भोगते हैं,",
            "और परम-तत्व के भीतर ही बसकर कभी नीचे नहीं गिरते।",
        ],
        "en": [
            "True-bred lovers recovered the Beloved who was theirs,",
            "All fantasy erased, says Saami, they grew cool and calm.",
            "Blooming with gladness, they ride steady waves of sight—",
            "Resting inside the Supreme, never slipping down again.",
        ],
        "poetic_hi": (
            "सच्चे आशिक़ों ने पा लिया निज प्रीतम साक्षात,\n"
            "सामी सब कल्पना मिट शीतल हुए दिन-रात;\n"
            "खिलकर ख़ुशी से भोगें दरस-दौर भरपूर—\n"
            "परम में सदा बसें न गिरें कभी भी दूर।"
        ),
        "poetic_en": (
            "Real lovers claimed the Beloved waiting close inside,\n"
            "Every daydream washed away in cool, unhurried tide.\n"
            "Laughing lightly, they drink endless rounds of vision clear—\n"
            "Housed inside the Supreme, never falling from that sphere."
        ),
        "explanation_hi": "'असली आशिक़' एक बार परम-तत्व में टिक जाने के बाद फिर कभी मोह में नहीं फिसलते।",
        "explanation_en": "Genuine lovers seated inside the Supreme never slide back into fantasy.",
    },
    {
        "uid": "saami_ishq_be_014",
        "sloka_num": 81,
        "orig_sloka_num": 14,
        "sub_section": "Ishq (Be)",
        "book_page": 213,
        "pdf_page": 722,
        "variants_note": "Part 2 Ishq (Be) #14; heaven & Brahma-loka transcended, laddus of the Unreachable",
        "lines_dev": [
            "आशिक सभु उरी, जाणनि सुख संसार जा,",
            "सामी सरगु लोकु ब्रह्म लोकु जा, सुख सही छोड़ी,",
            "गुरगम चड़हिया चेत ते, हसमत हिंदूरी,",
            "खाइनि नितु पूरी, लॾूं प्रेम अगम जा।",
        ],
        "lines_roman": [
            "āśika sabhu urī, jāṇani sukha saṁsāra jā,",
            "sāmī saragu loku brahma loku jā, sukha sahī choṛī,",
            "guragama caṛhiyā cita te, hasamata hiṁdūrī,",
            "khāini nitu pūrī, laɗūṁ prema agama jā.",
        ],
        "hi": [
            "आशिक़ संसार के सारे सुखों को ओछा और उथला समझते हैं,",
            "सामी कहते हैं, स्वर्ग लोक और ब्रह्म लोक तक के सुख वे सहज ही छोड़ देते हैं।",
            "गुरु-गम की राह से चेतन-शिखर के भव्य झूले (हिंडोले) पर चढ़कर,",
            "वे नित्य अगम्य प्रेम के मीठे लड्डू जी-भर खाते हैं।",
        ],
        "en": [
            "Lovers see all earthly pleasures as thin and close-cropped,",
            "Willingly letting go even heaven and Brahma's own sphere.",
            "Climbing Guru-lore's royal swing onto awakened consciousness—",
            "Daily they feast freely on laddus of unreachable love.",
        ],
        "poetic_hi": (
            "संसार-सुख सब आशिक़ जानें उथले और फीके,\n"
            "स्वर्ग-ब्रह्मलोक भी छोड़ चले सामी पंथ तीखे;\n"
            "गुरु-गम के हिंडोले चढ़ चेतना-शिखर विहार—\n"
            "अगम प्रेम के लड्डू खाएं नित्य भर-भर थाल।"
        ),
        "poetic_en": (
            "Earth's fleeting treats look shallow to the lovers' sharpened eye,\n"
            "They even pass up heaven and Lord Brahma's lofty sky.\n"
            "Mounting the Guru's shining swing above awakening's crest—\n"
            "Each day they feast on sweet balls shaped in love beyond the rest."
        ),
        "explanation_hi": "स्वर्ग और ब्रह्मलोक को भी छोड़कर अगम्य प्रेम के लड्डुओं का आनंद लेना आशिक़ों की निस्पृहता है।",
        "explanation_en": "Trading even heavenly realms for laddus of unreachable love crowns love's freedom.",
    },
    {
        "uid": "saami_ishq_be_015",
        "sloka_num": 82,
        "orig_sloka_num": 15,
        "sub_section": "Ishq (Be)",
        "book_page": 213,
        "pdf_page": 722,
        "variants_note": "fn.1 śoka/dama (grief); Part 2 Ishq (Be) #15",
        "lines_dev": [
            "को आशिकु कुल अलेपु, रखे तार इश्क जी,",
            "बाहर बाकी कीनकी, अंदर रोए रतु,",
            "सामी लधाईं सुपिरी, सचीअ सिक सतंतु,",
            "मिटी सभु ममत, माहिलु थियो महराण में।",
        ],
        "lines_roman": [
            "ko āśiku kula alepu, rakhe tāra iśka jī,",
            "bāhara bākī kīnakī, aṁdara roe ratu,",
            "sāmī ladhāīṁ supirī, sacīa sika sataṁtu,",
            "miṭī sabhu mamata, māhilu thiyo maharāṇa meṁ.",
        ],
        "hi": [
            "कोई निर्लेप आशिक़ ही सदा इश्क़ की तार जोड़े रखता है,",
            "बाहर से कुछ प्रकट न करते हुए वह भीतर ही भीतर रक्त के आँसू बहाता है।",
            "सामी कहते हैं, सच्ची लगन और निश्छल विश्वास से उसने प्रियतम को पा लिया,",
            "सारी ममता मिट गई और वह महासागर में ही लीन हो गया।",
        ],
        "en": [
            "Only a wholly unstained lover keeps love's wire humming tight,",
            "Showing nothing on the outside while weeping crimson within.",
            "Through honest, steady longing, says Saami, he found the Beloved—",
            "Every claim erased, settled deep inside the ocean.",
        ],
        "poetic_hi": (
            "कोई अलिप्त आशिक़ रखे इश्क़ की साँची तार,\n"
            "बाहर शांत दिखाए भीतर रोए रत-अश्रु धार;\n"
            "सच्ची लगन से सामी पाया प्रीतम पास—\n"
            "ममता मिटकर सागर में हो गया अमर निवास।"
        ),
        "poetic_en": (
            "Rare is the unstained lover keeping love's bright wire tuned,\n"
            "Quiet before the crowd while weeping blood inside his wound.\n"
            "By steady truth, says Saami, he discovered the Beloved—\n"
            "Clinging washed away inside the ocean's vast embrace."
        ),
        "explanation_hi": "'बाहर बाकी कीनकी, अंदर रोए रतु'—सच्चा विरह प्रदर्शन से दूर अंतर्मन में ही बहता है।",
        "explanation_en": "True longing hides its crimson tears quietly behind an ordinary outward calm.",
    },
    {
        "uid": "saami_ishq_be_016",
        "sloka_num": 83,
        "orig_sloka_num": 16,
        "sub_section": "Ishq (Be)",
        "book_page": 214,
        "pdf_page": 723,
        "variants_note": "Part 2 Ishq (Be) #16; Raga Bilaval reference",
        "lines_dev": [
            "आशिक से चवनि, सिक जिन्हिंखे सच जी,",
            "लाई लिव लालन सां, हिरदे मंझि हियो,",
            "सामी परची पीअ सां, मन में मौजां कनि,",
            "सदाईं गावनि, बिलावलु बेहद मंझूं।",
        ],
        "lines_roman": [
            "āśika se cavani, sika jinhiṁkhe saca jī,",
            "lāī liva lālana sāṁ, hirade maṁjhi hiyo,",
            "sāmī paracī pīa sāṁ, mana meṁ maujāṁ kani,",
            "sadāīṁ gāvani, bilāvalu behada maṁjhūṁ.",
        ],
        "hi": [
            "सच्चे आशिक़ वे ही कहलाते हैं जिन्हें केवल सत्य की चाह होती है,",
            "अपने हृदय के भीतर ही वे प्रियतम से अखंड लिव जोड़े रखते हैं।",
            "सामी कहते हैं, प्रियतम से एकरूप होकर वे मन ही मन आनंद मनाते हैं,",
            "और असीम लोक के भीतर से सदा आनंददायी राग बिलावल गाते रहते हैं।",
        ],
        "en": [
            "Call those real lovers whose longing burns strictly for Truth,",
            "Holding steady gaze toward the Darling right inside the heart.",
            "Reconciled with the Beloved, says Saami, they rejoice inside—",
            "Forever singing Raga Bilaval from the boundless realm.",
        ],
        "poetic_hi": (
            "सच्चे आशिक़ वे हैं जिन्हें सत्य की ही प्यास,\n"
            "हृदय भीतर लालन संग जोड़े अखंड आस;\n"
            "सामी प्रीतम-मिलन में मन में करें बहार—\n"
            "बेहद बीच से गाएं सदा राग बिलावल धार।"
        ),
        "poetic_en": (
            "True lovers are the ones who crave the living Truth alone,\n"
            "Fastening their hearts straight onto the Darling on His throne.\n"
            "At peace inside the Friend, they dance in silent melody—\n"
            "Singing morning Raga Bilaval out of infinity."
        ),
        "explanation_hi": "'बिलावलु बेहद मंझूं'—राग बिलावल प्रभात और आनंद का राग है; पूर्ण मिलन में भीतर वही संगीत गूँजता है।",
        "explanation_en": "Joyful morning Raga Bilaval captures the bright song ringing inside boundless union.",
    },
    {
        "uid": "saami_ishq_be_017",
        "sloka_num": 84,
        "orig_sloka_num": 17,
        "sub_section": "Ishq (Be)",
        "book_page": 214,
        "pdf_page": 723,
        "variants_note": "fn.1 fārikhu/judā kindaru (divider/separator); Part 2 Ishq (Be) #17",
        "lines_dev": [
            "आशिक लई आशिकु, सुतह रहे सुपिरी,",
            "इहा ॻाल्हि अलइती, समझे को सालिकु,",
            "मिटियो जंहिंजे मन मूं, सामी गैर फारिकु,",
            "अंदर बाहर हिकु, सूरजु ॾिसी सम जो।",
        ],
        "lines_roman": [
            "āśika laī āśiku, sutaha rahe supirī,",
            "ihā ɠālhi alaītī, samajhe ko sāliku,",
            "miṭiyo jaṁhiṁje mana mūṁ, sāmī gaira phāriku,",
            "aṁdara bāhara hiku, sūraju ɗisī sama jo.",
        ],
        "hi": [
            "प्रेमी के भीतर स्वतः ही सुंदर प्रियतम विराजमान रहता है,",
            "इस अलौकिक बात को केवल कोई सच्चा पथिक (सालिक) ही समझ पाता है।",
            "जिसके मन से, सामी कहते हैं, पराएपन की दीवार मिट गई,",
            "वह भीतर और बाहर एक ही समता के सूर्य को देखता है।",
        ],
        "en": [
            "Inside the lover the Lovely Beloved dwells spontaneously—",
            "A rare truth understood only by an honest wayfarer.",
            "Once separation's wall drops from the mind, says Saami—",
            "One equal sun shines plainly both inside and out.",
        ],
        "poetic_hi": (
            "आशिक़ के अंतर खुद रहे सुंदर प्रीतम आप,\n"
            "यह अनोखी बात समझे सच्चा पथिक निष्पाप;\n"
            "मिट गया मन से गैर-भेद सामी हुआ विशाल—\n"
            "भीतर-बाहर एक ही सम-सूरज दिखे कमाल।"
        ),
        "poetic_en": (
            "Inside the lover dwells the Friend without a single seam,\n"
            "A rare truth only seasoned pilgrims see behind the dream.\n"
            "Once thoughts of strangers vanish cleanly, says Saami—\n"
            "One single sun of evenness shines wide for all to see."
        ),
        "explanation_hi": "जहाँ मन से परायापन मिटता है, वहाँ प्रेमी और प्रियतम के बीच एक ही समता-सूर्य चमकता है।",
        "explanation_en": "Erasing otherness reveals one sun of equality shining inside and out.",
    },
    {
        "uid": "saami_ishq_be_018",
        "sloka_num": 85,
        "orig_sloka_num": 18,
        "sub_section": "Ishq (Be)",
        "book_page": 214,
        "pdf_page": 723,
        "variants_note": "Part 2 Ishq (Be) #18",
        "lines_dev": [
            "हिक चपाट हंथीन, जंहिंखे इश्क अल्लाह जी,",
            "सो सामी मरे न सूरमो, ॾंदा पर ॾथीन,",
            "अस्तित निंदा लोक जी, सिर ते सभु कठिन,",
            "वठनी वाट सतीन, पहुतो पूरण पद ते।",
        ],
        "lines_roman": [
            "hika capāṭa haṁthīna, jaṁhiṁkhe iśka allāha jī,",
            "so sāmī mare na sūramo, ɗaṁdā para ɗathīna,",
            "astita niṁdā loka jī, sira te sabhu kaṭhina,",
            "vaṭhanī vāṭa satīna, pahuto pūraṇa pada te.",
        ],
        "hi": [
            "जिसे ईश्वर का सच्चा इश्क़ लगा, मानो उसने एक ही झटके में बाज़ी जीत ली,",
            "सामी कहते हैं, वह शूरवीर कभी मरता नहीं, चाहे दांतों तले कितनी ही पीड़ा झेले।",
            "संसार की स्तुति, निंदा और सारी कठिन बातें सिर पर सहते हुए,",
            "सच्चे संतों की राह चलकर वह पूर्ण पद तक पहुँच जाता है।",
        ],
        "en": [
            "One fierce blow strikes victory for the heart loving God,",
            "That brave warrior never dies, says Saami, through the hardest teeth.",
            "Taking praise, slander, and every trial lightly on his head—",
            "Walking the saints' true lane, he arrives at the Complete Seat.",
        ],
        "poetic_hi": (
            "एक चोट में जीता वह जिसको प्रभु-इश्क़ महान,\n"
            "सामी वह शूरवीर न मरे सह ले कठिन-इम्तिहान;\n"
            "स्तुति-निंदा जगत की सिर पर धर चल जाए—\n"
            "सच्ची राह पकड़ सीधे पूर्ण पद पर पाए।"
        ),
        "poetic_en": (
            "One clean stroke wins the field for souls steeped deep in God,\n"
            "No brave knight falls, says Saami, under any heavy rod.\n"
            "Carrying worldly praise and scorn alike upon the brow—\n"
            "He takes the honest lane straight to the boundless Now."
        ),
        "explanation_hi": "स्तुति और निंदा को सिर पर सहने वाला निर्भीक आशिक़ ही पूर्ण पद तक पहुँचता है।",
        "explanation_en": "Courage that shrugs off praise and blame alike walks cleanly to completion.",
    },
    {
        "uid": "saami_ishq_be_019",
        "sloka_num": 86,
        "orig_sloka_num": 19,
        "sub_section": "Ishq (Be)",
        "book_page": 215,
        "pdf_page": 724,
        "variants_note": "fn.1 nasiba-vara (fortunate), fn.2 tāriku/tiyāgī (renouncer); Part 2 Ishq (Be) #19; companion to Alif #67",
        "lines_dev": [
            "मूरख नाहि मज़ाक़, लाइणु इश्कु अल्लाह सां,",
            "पुछी ॾिसु तिनि कों, जनि जी सूरीअ अते ओताक,",
            "खल लाहे ॾेई पांहिंजी, तालिउ थिया तराक,",
            "तोड़े थियनि खाक, त भी सामी संभारिनि यार खे।",
        ],
        "lines_roman": [
            "mūrakha nāhi majāqa, lāiṇu iśku allāha sāṁ,",
            "puchī ɗisu tini koṁ, jani jī sūrīa ate otāka,",
            "khala lāhe ɗeī pāṁhiṁjī, tāliu thiyā tarāka,",
            "toṛe thiyani khāka, ta bhī sāmī saṁbhārini yāra khe.",
        ],
        "hi": [
            "ओ मूर्ख, ईश्वर से इश्क़ लगाना कोई हँसी-खेल नहीं है,",
            "जाकर उनसे पूछ जिनका डेरा ही शूली की नोक पर लगा है।",
            "अपनी खाल तक उतारकर वे सौभाग्यशाली त्यागी बन गए—",
            "चाहे मिटकर राख ही हो जाएं, सामी कहते हैं, फिर भी प्रियतम को ही सँभालते हैं।",
        ],
        "en": [
            "Fool, loving God is never a passing tavern joke—",
            "Go question those whose tent sits pitched atop the gallows' tip.",
            "Peeling off their very skin, those blessed ones walked away free—",
            "Even turned to dust, says Saami, they still hold the Friend.",
        ],
        "poetic_hi": (
            "मूरख यह न खेल-मज़ाक़ अल्लाह से इश्क़ लगाना,\n"
            "पूछ उन्हीं से सूली पर जिनका बना ठिकाना;\n"
            "खाल उतार सौभाग्यशाली हुए त्यागी अडिग—\n"
            "चाहे खाक भी बन जाएं सामी रटें प्रीतम-हित।"
        ),
        "poetic_en": (
            "Fool, loving God is no jest shared beside a tavern door—\n"
            "Go ask the ones who pitch their camp atop the gallows' floor.\n"
            "Peeling pride off like a hide, those blessed souls step free—\n"
            "Even crumbled into dust, they keep the Friend in memory."
        ),
        "explanation_hi": "'तालिउ तराक'—मिटकर धूल बन जाने पर भी प्रियतम की स्मृति न छोड़ना सच्चे प्रेमी की पराकाष्ठा है।",
        "explanation_en": "Remembering the Beloved even as dust proves devotion outlasts the body.",
    },
    {
        "uid": "saami_ishq_be_020",
        "sloka_num": 87,
        "orig_sloka_num": 20,
        "sub_section": "Ishq (Be)",
        "book_page": 215,
        "pdf_page": 724,
        "variants_note": "fn.3 khvāhiśa (desire); Part 2 Ishq (Be) #20; closes Ishq (Be) & entire Ishq section!",
        "lines_dev": [
            "बिना ख्वाहिश खरीद, थी न इश्कु अल्लाह जो,",
            "इएं चवनि था औलिया, सामी सभु शहीद,",
            "मरी जिन मुरशिद कों, लधी दरसन दीद,",
            "कनि अबेदी ईद, मिली नितु महबूब सां।",
        ],
        "lines_roman": [
            "binā khvāhiśa kharīda, thī na iśku allāha jo,",
            "ieṁ cavani thā auliyā, sāmī sabhu śahīda,",
            "marī jina muraśida koṁ, ladhī darasana dīda,",
            "kani abedī īda, milī nitu mahabūba sāṁ.",
        ],
        "hi": [
            "बिना सच्ची चाहत की कीमत चुकाए ईश्वर का इश्क़ हाथ नहीं आता,",
            "सभी औलिया और, सामी कहते हैं, आत्म-बलिदानी शहीद यही पुकारकर कहते हैं।",
            "सद्गुरु के द्वार पर अहं से मरकर जिन्होंने साक्षात् दर्शन पा लिया,",
            "वे प्रियतम के साथ नित्य मिलकर अखंड, अनंत ईद का उत्सव मनाते हैं।",
        ],
        "en": [
            "God's love cannot be won without paying longing's full price,",
            "So testify all saints and martyrs, says Saami, with one voice.",
            "Dying to self before the guide to claim the vision plain—",
            "They keep an eternal Eid each day united with the Friend.",
        ],
        "poetic_hi": (
            "बिना कीमत-चाहत दिए मिले न प्रभु का प्यार,\n"
            "औलिया और शहीद सब सामी कहें पुकार;\n"
            "मुरशिद-दर पर मरकर पाई दरस-दीद साक्षात—\n"
            "मनाएं नित्य अबेदी ईद प्रीतम-मिलन के साथ।"
        ),
        "poetic_en": (
            "Divine love never comes cheap until longing pays full coin,\n"
            "Every saint and witness speaks one verdict as they join.\n"
            "Dying to pride before the guide to win the shining sight—\n"
            "They keep an endless festival inside the Friend's delight."
        ),
        "explanation_hi": "'अबेदी ईद'—'इश्क़' प्रकरण के समापन पर सामी कहते हैं कि गुरु-दर पर समर्पण से अनंत मिलन-उत्सव मिलता है।",
        "explanation_en": "Closing Ishq, surrender at the guide's door turns every day into unending festival.",
    },
]
