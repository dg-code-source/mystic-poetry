#!/usr/bin/env python3
"""Batch 5.2b: Avidya (Alif) #25-48 (22 crystal-clear slokas; #31 & #40 deferred).

Source: san_0570.pdf pp.60-67 (book pp.45-52).
Note on #31 (p.62 line 3) and #40 (p.65 lines 2-3): ink is genuinely faded/illegible
on the primary scan; deferred for secondary witness verification rather than guessed.
"""
from __future__ import annotations

CHAPTER_ID = "avidya"
CHAPTER_UID = "saami_ang_06_avidya"

CHAPTER_META_OVERRIDE = {
    "title": "अविदिया प्रकरण 1: हीअ कंहिं लाई आहे, अविदिया ॾाइणि जीअ खे",
    "theme": "अविद्या, अज्ञान-भ्रम और विवेक-जागृति (भाग 1, अलिफ़ 1–48; #31 व #40 द्वितीय साक्ष्य प्रतीक्षित)",
    "theme_en": "Avidya, Nescience and Awakening of Discernment (Part 1, Alif #1–48; #31 & #40 deferred)",
    "source_ref": "san_0570 Part 1, book pp. 37–52 (PDF pp. 52–67), Avidya (Alif) #1–48 (excl. faded #31, #40)",
    "commentary": (
        "### दार्शनिक एवं आध्यात्मिक विश्लेषण (अविदिया अलिफ़, श्लोक 1–48)\n"
        "1. **अविद्या की आग और बाज़ीगर का खेल (1–24)**: अविद्या कोई बाह्य शत्रु नहीं बल्कि रस्सी में साँप और धतूरे के नशे जैसा अंतर्निहित भ्रम है—मुक्ति कोरे कर्मकांड या थोथे ज्ञान से नहीं, बल्कि स्वरूप से जुड़ने में है।\n"
        "2. **अविद्या का भूत, नशा और चौरासी का फंदा (25–39)**: सामी इसे बिना फंदे के बाँधने वाला भूत, पल में राजा से भिखारी बनाने वाला नशा और 'बिना डंक डराने वाली सर्पिणी' कहते हैं।\n"
        "3. **तीर्थ-तप और मृगतृष्णा का भ्रम (41–48)**: तीर्थ, तप और गुफा में रहकर भी अविद्या का दाह तब तक नहीं उतरता जब तक साधु की शरण न मिले। हिरण जैसे जल समझकर दौड़ता है, वैसे ही जीव अविद्या की फाँस में पड़ा रहता है—सतगुरु की कृपा होते ही वह गाँठ खुल जाती है।"
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_avidya_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Avidya (Alif)",
        "book_page": 45,
        "pdf_page": 60,
        "variants_note": "var. फासी (को, गिया); अलती (को); कान (गर)",
        "lines_dev": [
            "जॾहीं जंहिं करम कियो, अविदिया जी अहंकार सां,",
            "सो आतम जाणी पाण खे, फाहीअ मंझि पियो,",
            "दया न पाली जीअ ते, कीतो करमु वियो,",
            "अलतो अंधु थियो, समुझ रे सामी चए।",
        ],
        "lines_roman": [
            "jaɗahīṁ jaṁhiṁ karama kiyo, avidiyā jī ahaṁkāra sāṁ,",
            "so ātama jāṇī pāṇa khe, phāhīa maṁjhi piyo,",
            "dayā na pālī jīa te, kīto karamu viyo,",
            "alato aṁdhu thiyo, samujha re sāmī cae.",
        ],
        "hi": [
            "जिसने जब भी अविद्या के अहंकार के साथ कर्म किया,",
            "वह स्वयं को कर्ता मानकर बंधन के फंदे में आ पड़ा,",
            "अपने ही जीव पर दया न करके वह किए-कराए कर्म में बह गया,",
            "सामी कहते हैं, विवेक खोकर वह बिल्कुल अंधा हो गया।",
        ],
        "en": [
            "Whenever anyone acted with the pride of ignorance,",
            "Deeming himself the doer, he dropped straight into the noose,",
            "Showing no mercy to his own soul, all his labor slipped away—",
            "And bereft of insight, says Saami, he grew utterly blind.",
        ],
        "poetic_hi": (
            "अविद्या के अहं संग जब भी किसी ने कर्म किया,\n"
            "खुद को कर्ता मानकर वह फंदे में जा पड़ा;\n"
            "अपने जीव पर दया न कर सब किया गँवा बैठा—\n"
            "बिन समझ सामी वह बिल्कुल अंधा हो गया।"
        ),
        "poetic_en": (
            "Whenever work is done inside ignorance's pride,\n"
            "The doer slips straight into snares he knotted on his side.\n"
            "Cruel to his own soul, his toil drifts barren to the sea—\n"
            "And drained of insight, Saami says, he loses sight to see."
        ),
        "explanation_hi": "कर्म स्वयं बंधन नहीं है, बल्कि 'मैंने किया' (अहंकार) उसे फंदा बना देता है। निष्काम कर्म ही जीव पर सच्ची दया है।",
        "explanation_en": "Action itself does not bind; doing it through ego turns even good work into a noose.",
    },
    {
        "uid": "saami_avidya_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Avidya (Alif)",
        "book_page": 45,
        "pdf_page": 60,
        "variants_note": "imagery of phantom ghost ('भूत') running a court of justice ('अदलु') inside un-existence",
        "lines_dev": [
            "भूत लॻो आहे, अविदिया जो हिन जीअ खे,",
            "नाउं पंहिंजो पाण में, वेठो विञाई,",
            "अण हूंदी संसार में, थो अदलु चलाई,",
            "मुंहं मड़हीअ पाई, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "bhūta laɠo āhe, avidiyā jo hina jīa khe,",
            "nāuṁ paṁhiṁjo pāṇa meṁ, veṭho viñāī,",
            "aṇa hūṁdī saṁsāra meṁ, tho adalu calāī,",
            "muṁhaṁ maṛahīa pāī, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "इस जीव को अविद्या का भूत लग गया है,",
            "यह अपने ही भीतर अपना असली नाम-स्वरूप खो बैठा है,",
            "अस्तित्वहीन संसार में यह झूठा न्याय-शासन चलाता फिरता है,",
            "मिट्टी की झोपड़ी (देह) में मुँह छिपाए सामी को कुछ भी सत्य नहीं दिखता।",
        ],
        "en": [
            "A ghost of ignorance has possessed this living soul,",
            "Sitting inside itself, it loses its very own name,",
            "Running mock courts of justice inside a phantom world,",
            "Face buried in a hut of clay, Saami beholds nothing true.",
        ],
        "poetic_hi": (
            "अविद्या का भूत इस जीव को जा चिपका है,\n"
            "भीतर अपना नाम खोकर यह अँधेरे में अटका है;\n"
            "बिन वजूद के जग में झूठी अदालत चलाता है—\n"
            "देह-मड़ही में मुँह छिपाए सामी कुछ न दिखता है।"
        ),
        "poetic_en": (
            "A ghost of nescience haunts this soul from crown down to the heel,\n"
            "Losing its native name within while gripping shadows real.\n"
            "Holding grand court inside a world that never truly grew—\n"
            "Face hidden in a hut of clay, it misses all that's true."
        ),
        "explanation_hi": "'अण हूंदी संसार में थो अदलु चलाई' बड़ा सटीक व्यंग्य है—हम स्वप्न की दुनिया में स्वयं ही न्यायाधीश और अभियुक्त बनकर व्यर्थ उलझते रहते हैं।",
        "explanation_en": "Playing judge and jury inside an unreal dream sums up the absurdity of ego-driven busyness.",
    },
    {
        "uid": "saami_avidya_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Avidya (Alif)",
        "book_page": 45,
        "pdf_page": 60,
        "variants_note": "vivid mantra-exorcism metaphor: only Satguru frees from 'भूत भरम जो'",
        "lines_dev": [
            "सभ खे नचाई, थो अविदिया भूत भरम जो,",
            "बिना फाहीअ फंद जी, थो पल पल पटाई,",
            "मंतरु न मने कंहिंजो, रहिया ॿली ॿलु लाई,",
            "सतिगुर छॾाई, त सामी छुटे ॾुख कों।",
        ],
        "lines_roman": [
            "sabha khe nacāī, tho avidiyā bhūta bharama jo,",
            "binā phāhīa phaṁda jī, tho pala pala paṭāī,",
            "maṁtaru na mane kaṁhiṁjo, rahiyā ɓalī ɓalu lāī,",
            "satigura chaɗāī, ta sāmī chuṭe ɗukha koṁ.",
        ],
        "hi": [
            "भ्रम का यह अविद्या-भूत सबको अपनी उँगलियों पर नचाता है,",
            "बिना किसी रस्सी या फंदे के वह पल-पल सबको पछाड़ता रहता है,",
            "यह किसी का कोई मंत्र नहीं मानता—बड़े बलवान भी ज़ोर लगाकर हार गए,",
            "सामी कहते हैं, केवल सतगुरु इसे छुड़ा दें तो जीव दुख से मुक्त हो जाए।",
        ],
        "en": [
            "This ghost of ignorance keeps everyone dancing to its beat,",
            "Without any visible noose or snare, it throws souls down every moment,",
            "It heeds no spell or chant—the mightiest spent their strength in vain;",
            "Only if the true Guru releases it, says Saami, does sorrow end.",
        ],
        "poetic_hi": (
            "भरम का अविद्या-भूत सबको खूब नचाता है,\n"
            "बिन फंदे-रस्सी के पल-पल सबको गिराता है;\n"
            "किसी का मंत्र न माने, बलशाली भी बल हार गए—\n"
            "सतगुरु छुड़ा दें सामी, तभी दुख से छुटकारा है।"
        ),
        "poetic_en": (
            "The ghost of error dances all across the crowded floor,\n"
            "Pinning them down without a rope at every passing door.\n"
            "No chant or spell can shake it loose, though strong men spend their might—\n"
            "Only the Guru frees the soul and brings sorrow to flight."
        ),
        "explanation_hi": "टोटके और मंत्र बाहर के भूत उतार सकते हैं, पर मन के भीतर बैठे अविद्या-भूत को केवल सतगुरु का अपरोक्ष ज्ञान ही हटा सकता है।",
        "explanation_en": "Chants and willpower fail against mind-made ghosts; only the Satguru's awakening lifts the spell.",
    },
    {
        "uid": "saami_avidya_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Avidya (Alif)",
        "book_page": 46,
        "pdf_page": 61,
        "variants_note": "gl. कैपु = नशा; रत = लाल; var. थी (को); गदा (गिया); पांहिंजी (गिया); घड़ि (गिया)",
        "lines_dev": [
            "यारी कैपु चढ़ियो, अविदिया जो हिन जीअ खे,",
            "पल में शाहु गदा थियो, पल में पीरु पड़हियो,",
            "रही पंहिंजे हाल में, अड़ अई बहर अड़ियो,",
            "सामी अण घड़ियो, नितु घाटु घड़ी आकास में।",
        ],
        "lines_roman": [
            "yārī kaipu caṛhiyo, avidiyā jo hina jīa khe,",
            "pala meṁ śāhu gadā thiyo, pala meṁ pīru paṛahiyo,",
            "rahī paṁhiṁje hāla meṁ, aṛa aī bahara aṛiyo,",
            "sāmī aṇa ghaṛiyo, nitu ghāṭu ghaṛī ākāsa meṁ.",
        ],
        "hi": [
            "हे मित्र! इस जीव को अविद्या का भारी नशा चढ़ गया है,",
            "पल में राजा भिखारी बन जाता है, पल में विद्वान-पीर डोलता है,",
            "अपनी मस्ती में रहकर यह हवा के महल (बेबुनियाद विस्तार) में उलझ गया—",
            "सामी कहते हैं, बिना किसी आकार के वह रोज़ आकाश में कोरे किले गढ़ता रहता है!",
        ],
        "en": [
            "O friend, a heavy intoxication of ignorance seized this soul,",
            "In one breath a king turns beggar, in the next a proud sage reels;",
            "Caught inside its own mood, it tangles in a shifting sea—",
            "Carving empty castles in the sky every day, says Saami!",
        ],
        "poetic_hi": (
            "हे मित्र! अविद्या का कैसा नशा जीव को चढ़ गया,\n"
            "पल में राजा भिखारी बना, पल में पीर फिर गया;\n"
            "अपने ही रंग में उलझकर बिन बात भटक रहा—\n"
            "सामी! नित्य आकाश में झूठे महल गढ़ता रहा!"
        ),
        "poetic_en": (
            "O friend, what dizzy wine of nescience climbed into this head—\n"
            "One blink a king turns beggar, the next a saint strikes poses dead.\n"
            "Caught in its own swirling mood without a solid shore—\n"
            "Carving bright castles in the sky, Saami, forevermore!"
        ),
        "explanation_hi": "'नितु घाटु घड़ी आकास में' (रोज़ आकाश में नक्शे/महल गढ़ना) मन के नशे का अचूक चित्रण है। उतार-चढ़ाव के बीच राजा और भिखारी दोनों एक ही स्वप्न की भूमिकाएँ हैं।",
        "explanation_en": "'Carving castles in the open sky' captures how a drunk imagination swings wildly from emperor to beggar inside a single hour.",
    },
    {
        "uid": "saami_avidya_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Avidya (Alif)",
        "book_page": 46,
        "pdf_page": 61,
        "variants_note": "imagery of crossing the ocean of unreal ignorance in a single blink ('पलक में')",
        "lines_dev": [
            "ताउ तको आहे, अण हूंदीअ अविदिया सिंधु जो,",
            "सामी सभ संसार खे, थी वह में वहाई,",
            "कंहिंजी चली कान का, रहिया ॿली ॿलु लाई,",
            "सतिगुर लंघाई, सो लंघे पारि पलक में।",
        ],
        "lines_roman": [
            "tāu tako āhe, aṇa hūṁdīa avidiyā siṁdhu jo,",
            "sāmī sabha saṁsāra khe, thī vaha meṁ vahāī,",
            "kaṁhiṁjī calī kāna kā, rahiyā ɓalī ɓalu lāī,",
            "satigura laṁghāī, so laṁghe pāri palaka meṁ.",
        ],
        "hi": [
            "इस अस्तित्वहीन अविद्या-सागर का प्रवाह बड़ा तीखा और प्रचंड है,",
            "सामी कहते हैं, इसने सारे संसार को अपनी धारा में बहा दिया,",
            "बड़े-बड़े बलशाली ज़ोर लगाकर हार गए, किसी की एक न चली,",
            "पर जिसे सतगुरु पार करा दें, वह एक ही पलक में उस पार उतर जाता है।",
        ],
        "en": [
            "Fierce is the glare and rush of this un-existent ocean of ignorance,",
            "Sweeping the whole world downstream inside its torrent, says Saami;",
            "Great strongmen exhausted their force—none prevailed against it,",
            "Yet whom the true Guru ferries crosses over in the blink of an eye.",
        ],
        "poetic_hi": (
            "न होने वाले इस अविद्या-सागर का वेग बड़ा भारी,\n"
            "बहा ले गया धारा में दुनिया सारी की सारी;\n"
            "बलवान भी थक-हार गए, एक न चली किसी की—\n"
            "सतगुरु पार कराएँ सामी, पलक झपकते पार उतारी!"
        ),
        "poetic_en": (
            "Fierce burns the current of this phantom sea of nescience wide,\n"
            "Sweeping the whole crowd down the rush of its unquiet tide.\n"
            "Strong swimmers spend their vaunted arms, yet fail to win the bay—\n"
            "Whom the Guru lifts crosses over in a heartbeat away."
        ),
        "explanation_hi": "जिस महासागर से बलवान भी नहीं तैर पाते, सतगुरु उसे एक पल ('पलक में') में पार करा देते हैं—क्योंकि जागते ही वह सागर असल में अस्तित्वहीन सिद्ध होता है।",
        "explanation_en": "Because the ocean of ignorance is fundamentally unreal, the Guru's grace carries a seeker cleanly across in a single blink.",
    },
    {
        "uid": "saami_avidya_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Avidya (Alif)",
        "book_page": 46,
        "pdf_page": 61,
        "variants_note": "var. न (गिया, गर); image of butcher-woman ('क़ासाई') & slaughter-block ('काठी')",
        "lines_dev": [
            "अविदिया क़ासाई, जीअ विधा सभ फास में,",
            "गिनतीअ लिखे कों परे, हर हर चक पाई,",
            "रातियूं ॾींहं न छॾे, जीअं काठीअ घुण खाई,",
            "सतिगुर छॾाई, त सामी छुटे ॾुख कों।",
        ],
        "lines_roman": [
            "avidiyā qāsāī, jīa vidhā sabha phāsa meṁ,",
            "ginatīa likhe koṁ pare, hara hara caka pāī,",
            "rātiyūṁ ɗīṁhaṁ na chaɗe, jīaṁ kāṭhīa ghuṇa khāī,",
            "satigura chaɗāī, ta sāmī chuṭe ɗukha koṁ.",
        ],
        "hi": [
            "अविद्या कसाई जैसी है—इसने सब जीवों को फंदे में डाल रखा है,",
            "गिनती-लेखे से परे इसने हर एक पर चिंता-दाग़ लगा दिया है,",
            "जैसे घुन लकड़ी को दिन-रात अंदर से खाती है, वैसे यह किसी को नहीं छोड़ती—",
            "सामी कहते हैं, सतगुरु छुड़ा दें तो जीव इस दुख से छूट जाए।",
        ],
        "en": [
            "Ignorance is a butcher who flung all living souls into her noose,",
            "Leaving every one marked past counting on her wheel,",
            "Day and night she gives no rest, like wood-borers chewing timber—",
            "Only if the true Guru delivers him, says Saami, does the soul escape pain.",
        ],
        "poetic_hi": (
            "कसाई अविद्या ने सबको फंदे में डाल रखा,\n"
            "गिनती से बाहर हर जीव को चक्की में पीस रखा;\n"
            "लकड़ी की घुन सी रात-दिन खाती न छोड़े ज़रा—\n"
            "सतगुरु छुड़ाएँ सामी, तभी दुख से बचता भला!"
        ),
        "poetic_en": (
            "A butcher, ignorance has thrown all creatures in her trap,\n"
            "Turning them round past reckoning without a breath of gap.\n"
            "Like beetles boring timber through each night and weary day—\n"
            "Till the Guru snaps the tether and sorrow melts away."
        ),
        "explanation_hi": "'काठीअ घुण खाई' (लकड़ी में लगी घुन) अज्ञानजनित चिंता की सटीक उपमा है—बाहर से कुछ नहीं दिखता पर भीतर ही भीतर सारा जीवन खोखला हो जाता है।",
        "explanation_en": "Like wood-worms hollowing a beam unseen from outside, ignorant worry quietly drains vitality until the Guru breaks its hold.",
    },
    {
        "uid": "saami_avidya_alif_032",
        "sloka_num": 31,
        "orig_sloka_num": 32,
        "sub_section": "Avidya (Alif)",
        "book_page": 47,
        "pdf_page": 62,
        "variants_note": "note: orig #31 deferred for secondary witness (faded ink on p.62); var. दरियाउ (को)",
        "lines_dev": [
            "अविदिया भुलाई, विधो जीअ भरम में,",
            "नांगु ॾिसी लूड़ीअ में, ॾंग री ॾहकाई,",
            "अण हूंदी दरियाह में, गोता नितु खाई,",
            "मुंहं मड़हीअ पाई, सामी ॾिसे कीनकी।",
        ],
        "lines_roman": [
            "avidiyā bhulāī, vidho jīa bharama meṁ,",
            "nāṁgu ɗisī lūṛīa meṁ, ɗaṁga rī ɗahakāī,",
            "aṇa hūṁdī dariyāha meṁ, gotā nitu khāī,",
            "muṁhaṁ maṛahīa pāī, sāmī ɗise kīnakī.",
        ],
        "hi": [
            "अविद्या ने भुलाकर जीव को गहरे भ्रम में डाल दिया,",
            "रस्सी में साँप दिखाकर उसने बिना किसी डँस के ही सबको डरा दिया,",
            "अस्तित्वहीन दरिया में जीव रोज़ गोते खाता रहता है,",
            "मिट्टी की झोपड़ी (देह) में मुँह डाले सामी को कुछ भी दिखाई नहीं देता।",
        ],
        "en": [
            "Leading souls astray, ignorance dropped them deep in error,",
            "Showing a snake in a rope, she terrifies them without a real fang,",
            "In a river that does not exist, the soul keeps taking plunges daily—",
            "Face buried inside a hut of clay, Saami sees nothing beyond.",
        ],
        "poetic_hi": (
            "अविद्या ने भुला जीव को भरम में डाल दिया,\n"
            "रस्सी में साँप दिखा बिन डंक ही डरा दिया;\n"
            "बिन वजूद के दरिया में नित गोते खाता रहा—\n"
            "देह-झोपड़ी में मुँह छिपा सामी कुछ न दिख सका।"
        ),
        "poetic_en": (
            "Deluding every soul, nescience cast them deep in dream,\n"
            "Scaring them with a rope-snake where no real venom gleams.\n"
            "In a river that never existed they swallow waves each day—\n"
            "Face hidden in a hut of clay, all vision tucked away."
        ),
        "explanation_hi": "'ॾंग री ॾहकाई' (बिना डंक के ही डराना) अविद्या की पूरी प्रकृति है—भय वास्तविक नहीं होता, फिर भी मन को काँपाता रहता है।",
        "explanation_en": "'Terrified without a fang' nails the core of illusion: imaginary danger wounds our peace while remaining completely toothless.",
    },
    {
        "uid": "saami_avidya_alif_033",
        "sloka_num": 32,
        "orig_sloka_num": 33,
        "sub_section": "Avidya (Alif)",
        "book_page": 47,
        "pdf_page": 62,
        "variants_note": "vivid juggler-and-monkey street image ('दर दर पनाई')",
        "lines_dev": [
            "अविदिया रुलाई, थी जनमनि में हिन जीअ खे,",
            "जीअं बाज़ीगरु बांदर खे, दर दर पनाई,",
            "मूरखु ॾिसे कीनकी, मुंहं मड़हीअ पाई,",
            "सतिगुर जाॻाई, त सामी छुटे ॾुख कों।",
        ],
        "lines_roman": [
            "avidiyā rulāī, thī janamani meṁ hina jīa khe,",
            "jīaṁ bāzīgaru bāṁdara khe, dara dara panāī,",
            "mūrakhu ɗise kīnakī, muṁhaṁ maṛahīa pāī,",
            "satigura jāɠāī, ta sāmī chuṭe ɗukha koṁ.",
        ],
        "hi": [
            "अविद्या इस जीव को अनेक जन्मों में रुलाती और भटकाती रही है,",
            "जैसे कोई मदारी अपने बंदर को द्वार-द्वार भीख माँगने घुमाता है,",
            "मिट्टी की झोपड़ी में मुँह डाले मूर्ख को कुछ भी समझ नहीं आता—",
            "सामी कहते हैं, सतगुरु जगा दें तो यह दुख से मुक्त हो जाए।",
        ],
        "en": [
            "Ignorance keeps this soul weeping across lifetime upon lifetime,",
            "Just as a street-juggler leads his monkey begging door to door,",
            "Face stuck in a hut of clay, the fool sees nothing beyond—",
            "Once the true Guru wakes him, says Saami, suffering ends.",
        ],
        "poetic_hi": (
            "जन्म-जन्म अविद्या ने इस जीव को रुलाया है,\n"
            "मदारी के बंदर सा घर-घर नचा घुमाया है;\n"
            "देह-झोपड़ी में मुँह दिए मूर्ख को कुछ न सूझे—\n"
            "सतगुरु जगा दें सामी, तब दुख से छुटकारा है!"
        ),
        "poetic_en": (
            "Through birth on birth dark ignorance has kept this creature weeping,\n"
            "Led like a juggler's monkey where street-door beggars creep.\n"
            "Head buried in a hut of clay, the fool sees naught at all—\n"
            "Till the Guru rouses him awake and ends the heavy thrall."
        ),
        "explanation_hi": "जब तक हम इच्छाओं के इशारे पर हर द्वार पर नाचते रहते हैं, जीवन मदारी के बंदर जैसा पराधीन रहता है। सतगुरु की जागृति वही पराधीनता समाप्त करती है।",
        "explanation_en": "Chasing approval from door to door turns the soul into a beggar's monkey. Awakening with the Guru breaks the leash.",
    },
    {
        "uid": "saami_avidya_alif_034",
        "sloka_num": 33,
        "orig_sloka_num": 34,
        "sub_section": "Avidya (Alif)",
        "book_page": 48,
        "pdf_page": 63,
        "variants_note": "line 4 confirmed via OCR + refrain: 'सतिगुर जाॻाई, सो जाॻी ॾिसी पाण खे'",
        "lines_dev": [
            "अविदिया अलताई, विधा जीअ जंजाल में,",
            "काया माया कल सां, वेठा लिव लाई,",
            "सामी ॾिसे कोन को, मुंहं मड़हीअ पाई,",
            "सतिगुर जाॻाई, सो जाॻी ॾिसी पाण खे।",
        ],
        "lines_roman": [
            "avidiyā alatāī, vidhā jīa jaṁjāla meṁ,",
            "kāyā māyā kala sāṁ, veṭhā liva lāī,",
            "sāmī ɗise kona ko, muṁhaṁ maṛahīa pāī,",
            "satigura jāɠāī, so jāɠī ɗisī pāṇa khe.",
        ],
        "hi": [
            "अविद्या ने उलझाकर जीवों को भारी जंजाल में डाल दिया,",
            "काया और माया के प्रपंच से ही वे ध्यान लगाए बैठ गए,",
            "मिट्टी की झोपड़ी में मुँह डाले सामी किसी को सत्य नहीं दिखता—",
            "जिसे सतगुरु जगा देते हैं, वह जागकर स्वयं अपने आप को देख लेता है।",
        ],
        "en": [
            "Entangling them, ignorance threw souls straight into turmoil,",
            "With mind hooked wholly to body and Maya's clever schemes,",
            "Face stuck in a hut of clay, says Saami, none sees clearly—",
            "Whom the true Guru rouses wakes up to behold his very Self.",
        ],
        "poetic_hi": (
            "उलझाकर अविद्या ने जीव को जंजाल में डाला,\n"
            "काया-माया के छल से ही उसने ध्यान लगा डाला;\n"
            "देह-मड़ही में मुँह छिपा सामी कुछ नहीं दिखता—\n"
            "सतगुरु जगाएँ जिसे वह जाग अपना आपा देखा!"
        ),
        "poetic_en": (
            "Snarling every path, nescience drops souls into dense noise,\n"
            "Where absorbed in body's glitter they chase painted toys.\n"
            "Face buried in a hut of clay, says Saami, no truth shows—\n"
            "Till roused by the true Guru, each wakes and clearly knows."
        ),
        "explanation_hi": "ध्यान की कमी नहीं—सिर्फ दिशा उलटी है! लोग देह और माया में लिव लगाए बैठे हैं; सतगुरु वही ध्यान अपने स्वरूप की ओर मोड़ देते हैं।",
        "explanation_en": "People do not lack focus; they simply fix it on body and illusion. The Guru redirects that exact attention back to the Self.",
    },
    {
        "uid": "saami_avidya_alif_035",
        "sloka_num": 34,
        "orig_sloka_num": 35,
        "sub_section": "Avidya (Alif)",
        "book_page": 48,
        "pdf_page": 63,
        "variants_note": "gl. मनि = मानकर/समझकर; var. ॾिसन (को), मन अत (गर), अखिन (को)",
        "lines_dev": [
            "अविदिया जीअ घटी, ॿधा सभ बंदनि में,",
            "मनि मति जी मकरनि सां, रातियूं ॾींहं कटी,",
            "अखिन कों अंधो करे, आतम धनु लुटी,",
            "सामी सो छुटे, जंहिंके मिले सतिगुरू।",
        ],
        "lines_roman": [
            "avidiyā jīa ghaṭī, ɓadhā sabha baṁdani meṁ,",
            "mani mati jī makarani sāṁ, rātiyūṁ ɗīṁhaṁ kaṭī,",
            "akhina koṁ aṁdho kare, ātama dhanu luṭī,",
            "sāmī so chuṭe, jaṁhiṁke mile satigurū.",
        ],
        "hi": [
            "अविद्या ने जीव को दबाकर सभी बंधनों में बाँध दिया,",
            "मन की छल-भरी कल्पनाओं में दिन-रात कटते चले जाते हैं,",
            "आँखों को अंधा करके उसने आत्म-धन लूट लिया—",
            "सामी कहते हैं, वही मुक्त होता है जिसे सच्चे सतगुरु मिल जाते हैं।",
        ],
        "en": [
            "Squeezing the soul, ignorance bound it fast in every chain,",
            "Days and nights slip by inside the deceitful schemes of mind,",
            "Blinding the eyes, she plundered the treasury of the Self—",
            "Only he escapes, says Saami, who meets the true Guru.",
        ],
        "poetic_hi": (
            "अविद्या ने दबा जीव को सब बंधनों में बाँधा,\n"
            "मन के छल-कपट में ही दिन-रात सब गँवाया;\n"
            "आँखों से अंधा कर आत्म-धन लूट लिया—\n"
            "सामी! वही छूटा जिसने सतगुरु का साथ पाया!"
        ),
        "poetic_en": (
            "Tightening her grip, nescience bound the soul in every chain,\n"
            "Where days and nights roll past inside the mind's deceitful train.\n"
            "Blinding the eyes, she stripped away the treasury of Being—\n"
            "He alone walks free, says Saami, who meets the Guru seeing."
        ),
        "explanation_hi": "सबसे बड़ा बंधन बाहर की दीवारें नहीं, बल्कि दिन-रात चलने वाले मानसिक छल ('मनि मति जी मकरनि') हैं जिनसे सतगुरु की कृपा ही मुक्ति दिलाती है।",
        "explanation_en": "Time slips away silently under the mind's own excuses until the Guru's presence restores sight and frees the inner wealth.",
    },
    {
        "uid": "saami_avidya_alif_036",
        "sloka_num": 35,
        "orig_sloka_num": 36,
        "sub_section": "Avidya (Alif)",
        "book_page": 48,
        "pdf_page": 63,
        "variants_note": "gl. घेरो = घेरना; हिमायत = सहायता; var. खे (गर), सां (को)",
        "lines_dev": [
            "अविदिया रन लुटी, थी ख़ासु ख़ज़ानो सभ जो,",
            "जोड़ी जीअनि खे बंदी, घेरत साणु घटी,",
            "पियादा पंज बची करे, रातियूं ॾींहं कटी,",
            "को सामी संतु छुटे, करे हिमायत हर जी।",
        ],
        "lines_roman": [
            "avidiyā rana luṭī, thī khāsu khazāno sabha jo,",
            "joṛī jīani khe baṁdī, gherata sāṇu ghaṭī,",
            "piyādā paṁja bacī kare, rātiyūṁ ɗīṁhaṁ kaṭī,",
            "ko sāmī saṁtu chuṭe, kare himāyata hara jī.",
        ],
        "hi": [
            "इस छद्म अविद्या ने सबका ख़ास (आत्म-)ख़ज़ाना लूट लिया,",
            "चारों ओर से घेरकर उसने जीवों को बंदी बना लिया,",
            "पाँच विकार रूपी सिपाहियों को पीछे लगाकर उसने दिन-रात तंग किया,",
            "सामी कहते हैं, कोई संत ही हरि की सहायता पाकर बच निकलता है।",
        ],
        "en": [
            "This ruthless ignorance plundered everyone's most precious hoard,",
            "Hemming living souls in, she threw them straight into bondage,",
            "Setting five foot-soldiers of vice against them day and night—",
            "Only some saint escapes, says Saami, defended by Hari's grace.",
        ],
        "poetic_hi": (
            "इस अविद्या ने सबका ख़ास ख़ज़ाना लूट लिया,\n"
            "घेरा डालकर जीवों को अपना बंदी बना लिया;\n"
            "पाँच विकार सिपाही दिन-रात पीछे लगा दिए—\n"
            "हरि की मदद से सामी कोई संत ही बच लिया!"
        ),
        "poetic_en": (
            "This rogue illusion robbed the vault where every treasure lay,\n"
            "Surrounded souls and locked them fast beneath her iron sway.\n"
            "Sending five guards of vice to patrol through night and day—\n"
            "One saint slips out, defended by the Lord's protecting ray."
        ),
        "explanation_hi": "'पियादा पंज' (पाँच पैदल सिपाही = काम, क्रोध, लोभ, मोह, अहंकार) हमारे मन की चौकीदारी करते हैं। हरि की सहायता के बिना उस घेरे से निकलना कठिन है।",
        "explanation_en": "The five vices serve as ignorance's foot-soldiers guarding the prison. Only Hari's backing opens an escape route for the saint.",
    },
    {
        "uid": "saami_avidya_alif_037",
        "sloka_num": 36,
        "orig_sloka_num": 37,
        "sub_section": "Avidya (Alif)",
        "book_page": 49,
        "pdf_page": 64,
        "variants_note": "var. वाच (को), वह में (को), से (को), जॾकी (को)",
        "lines_dev": [
            "अविदिया बंदि किया, जीअ सभोई फास में,",
            "भुली निज सरूप कों, संसे मंझि पिया,",
            "तिरसना जी दरियाह में, सामी वही विया,",
            "अहिड़ा अंधा थिया, जो जाॻी ॾिसनि कीनकी।",
        ],
        "lines_roman": [
            "avidiyā baṁdi kiyā, jīa sabhoī phāsa meṁ,",
            "bhulī nija sarūpa koṁ, saṁse maṁjhi piyā,",
            "tirasanā jī dariyāha meṁ, sāmī vahī viyā,",
            "ahiṛā aṁdhā thiyā, jo jāɠī ɗisani kīnakī.",
        ],
        "hi": [
            "अविद्या ने सभी जीवों को अपने फंदे में बंदी बना लिया,",
            "अपने निज स्वरूप को भूलकर वे संशय में आ पड़े,",
            "सामी कहते हैं, वे तृष्णा की नदी में बहते चले गए,",
            "और ऐसे अंधे हो गए कि जागकर भी उन्हें कुछ नहीं दिखता।",
        ],
        "en": [
            "Ignorance locked all living souls inside her tight noose,",
            "Forgetting their own true Form, they tumbled into doubt,",
            "Drifting away, says Saami, down the river of endless thirst—",
            "Grown so blind they see nothing even while wide awake.",
        ],
        "poetic_hi": (
            "अविद्या ने सब जीव फंदे में क़ैद कर डाले,\n"
            "निज रूप भूलकर गहरे संशय में जा गिरे;\n"
            "सामी! तृष्णा की धार में सब बहते चले गए—\n"
            "ऐसे अंधे हुए कि जागकर भी कुछ न देख सके!"
        ),
        "poetic_en": (
            "Ignorance locked up every soul inside her gripping tether;\n"
            "Forgetting their own native Form, they sank in doubt together.\n"
            "Swept off, says Saami, down the tide of craving fierce and deep—\n"
            "Blind even while walking wide awake, as heavy as asleep."
        ),
        "explanation_hi": "सबसे खतरनाक अंधता आँख बंद होना नहीं, बल्कि खुली आँखों से भी निज स्वरूप और तृष्णा की निरर्थकता को न देख पाना है।",
        "explanation_en": "Real blindness is not shut eyes, but drifting awake down craving's river without seeing one's own true Form.",
    },
    {
        "uid": "saami_avidya_alif_038",
        "sloka_num": 37,
        "orig_sloka_num": 38,
        "sub_section": "Avidya (Alif)",
        "book_page": 49,
        "pdf_page": 64,
        "variants_note": "vivid metaphor: poison of non-existent ignorance ('ज़हरु')",
        "lines_dev": [
            "संसे सपिणी, ॾंगी जीअ दुखी किया,",
            "अण हूंदी अविदिया जी, ज़हरु चढ़ी वेठी,",
            "सामी सुधि पई, इहा जाॻी जन खे।",
        ],
        "lines_roman": [
            "saṁse sapiṇī, ɗaṁgī jīa dukhī kiyā,",
            "aṇa hūṁdī avidiyā jī, zaharu caṛhī veṭhī,",
            "sāmī sudhi paī, ihā jāɠī jana khe.",
        ],
        "hi": [
            "संशय की सर्पिणी ने डँसकर जीवों को अत्यंत दुखी कर दिया,",
            "अस्तित्वहीन अविद्या का विष सब पर चढ़ बैठा है—",
            "सामी कहते हैं, यह समझ तो केवल जागे हुए जन को ही आती है।",
        ],
        "en": [
            "The serpent of doubt has bitten and tormented living souls,",
            "The venom of un-existent ignorance sits rising through them—",
            "Yet clear awareness of this, says Saami, dawns only on the awake.",
        ],
        "poetic_hi": (
            "संशय की सर्पिणी ने डँसकर सबको दुखी किया,\n"
            "बिन वजूद की अविद्या का ज़हर चढ़ गया;\n"
            "सामी! यह असली सुध बस जागे हुए जन को आई!"
        ),
        "poetic_en": (
            "The snake of doubt has sunk her fang and left the heart in pain,\n"
            "With phantom nescience's bitter venom climbing through the vein—\n"
            "Yet only the awake discern it's nothing but a stain."
        ),
        "explanation_hi": "जिस साँप का अस्तित्व ही नहीं, उसका ज़हर भी केवल तब तक असर दिखाता है जब तक हम जागकर उसकी असलियत नहीं देखते।",
        "explanation_en": "An unreal snake carries unreal venom—yet only awakening breaks the mind's conviction that it has been bitten.",
    },
    {
        "uid": "saami_avidya_alif_039",
        "sloka_num": 38,
        "orig_sloka_num": 39,
        "sub_section": "Avidya (Alif)",
        "book_page": 49,
        "pdf_page": 64,
        "variants_note": "gl. सरप = नाग; वंगी = बँधी; तिरसना = तृष्णा/रेगिस्तानी चमक",
        "lines_dev": [
            "संसे सरप ॾंगी, सामी विधा जीअ सभु,",
            "चिंता चाह रसीअ सां, वेठा पाणु वंगी,",
            "सघे कोन लंघी, मिरग तिरसना जे जल कों।",
        ],
        "lines_roman": [
            "saṁse sarapa ɗaṁgī, sāmī vidhā jīa sabhu,",
            "ciṁtā cāha rasīa sāṁ, veṭhā pāṇu vaṁgī,",
            "saghe kona laṁghī, miraga tirasanā je jala koṁ.",
        ],
        "hi": [
            "सामी कहते हैं, संशय के सर्प ने डँसकर सब जीवों को गिरा दिया,",
            "वे चिंता और इच्छा की रस्सी से स्वयं को बाँधकर बैठ गए,",
            "इसलिए कोई भी मृगतृष्णा के झूठे जल को पार नहीं कर पाता।",
        ],
        "en": [
            "Bitten by the serpent of doubt, all souls fell low, says Saami,",
            "Sitting self-bound with the knotted rope of worry and craving,",
            "None can cross over past the mirage-water of thirst.",
        ],
        "poetic_hi": (
            "संशय-सर्प के डँस से सामी सब जीव गिर पड़े,\n"
            "चिंता-चाह की रस्सी से आप ही बंध पड़े;\n"
            "भला मृगतृष्णा का जल वे कैसे पार करें?"
        ),
        "poetic_en": (
            "Stung by doubt's cobra, every soul fell low upon the ground,\n"
            "Tying itself with worry's rope and wishes tightly wound—\n"
            "Unable still to cross the mirage shimmering all around."
        ),
        "explanation_hi": "चिंता और इच्छा की रस्सी हमें किसी और ने नहीं बाँधी—हम स्वयं बाँधकर बैठते हैं और फिर मृगतृष्णा के पार न जा पाने का रोना रोते हैं।",
        "explanation_en": "Self-tied by worry and craving, we freeze before a mirage that could be stepped straight across with empty hands.",
    },
    {
        "uid": "saami_avidya_alif_041",
        "sloka_num": 39,
        "orig_sloka_num": 41,
        "sub_section": "Avidya (Alif)",
        "book_page": 50,
        "pdf_page": 65,
        "variants_note": "note: orig #40 deferred for secondary witness (faded ink on p.65); var. सुख (गर), ॿार गुफा (गर)",
        "lines_dev": [
            "कंहिं कों कीन लहे, अविदिया खलिसु अंदर जो,",
            "तोड़े तीरथ तपु करे, ॾुख भुख सभु सहे,",
            "तियाॻु करे घर ॿार जो, गुफ़ा मंझि रहे,",
            "साधूअ सरनि पवे, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "kaṁhiṁ koṁ kīna lahe, avidiyā khalisu aṁdara jo,",
            "toṛe tīratha tapu kare, ɗukha bhukha sabhu sahe,",
            "tiyāɠu kare ghara ɓāra jo, guphā maṁjhi rahe,",
            "sādhūa sarani pave, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "अंतर में बैठी अविद्या की चुभन किसी बाह्य उपाय से नहीं उतरती,",
            "चाहे कोई तीर्थ और तप करे, दुख और भूख सह ले,",
            "घर-बार त्यागकर चाहे गुफा में ही क्यों न जा रहे—",
            "सामी कहते हैं, जब वह साधु की शरण पड़ेगा तभी सुखी होगा।",
        ],
        "en": [
            "The inner sting of ignorance clears away by no outward effort,",
            "Though one tour shrines, perform austerities, bear hunger and pain,",
            "Or renounce home and hearth to live inside a cave—",
            "Only entering a saint's refuge, says Saami, brings real peace.",
        ],
        "poetic_hi": (
            "अविद्या की भीतरी चुभन कभी न यूँ मिटती है,\n"
            "चाहे तीर्थ-तप करो, भूख-पीड़ा खूब सह लो;\n"
            "घर-बार छोड़ जाकर गुफा में ही जा बैठो—\n"
            "साधु की शरण आओ सामी, तभी सुख मिलता है!"
        ),
        "poetic_en": (
            "The thorn of inner nescience never leaves by outer strain—\n"
            "Walk every shrine, fast till you faint, endure both cold and pain;\n"
            "Abandon home and hearth to live inside a mountain cave—\n"
            "Till falling at a true saint's feet brings peace to calm and save."
        ),
        "explanation_hi": "शरीर को कष्ट देने या गुफा में छिपने से अज्ञान नहीं मिटता—उसके लिए सच्चे आत्मज्ञानी साधु का संग और विनम्र समर्पण चाहिए।",
        "explanation_en": "Austerity and caves punish the body without touching ignorance's root. Humble refuge with a true saint cures the sting inside.",
    },
    {
        "uid": "saami_avidya_alif_042",
        "sloka_num": 40,
        "orig_sloka_num": 42,
        "sub_section": "Avidya (Alif)",
        "book_page": 50,
        "pdf_page": 65,
        "variants_note": "var. साखी (गर), तॾे (को, गिया), जॾहीं (को, गिया); dream awakening simile",
        "lines_dev": [
            "कूड़ी कलप करे, तो वही जीअ वहण में,",
            "जीअं सुते सुपने में, नाना रूप धरे,",
            "जाॻी बिना न लथे, अविदिया पत परे,",
            "सामी लधी तरे, जॾहीं परची ॾिसे पाण खे।",
        ],
        "lines_roman": [
            "kūṛī kalapa kare, to vahī jīa vahaṇa meṁ,",
            "jīaṁ sute supane meṁ, nānā rūpa dhare,",
            "jāɠī binā na lathe, avidiyā pata pare,",
            "sāmī ladhī tare, jaɗahīṁ paracī ɗise pāṇa khe.",
        ],
        "hi": [
            "जीव झूठी कल्पनाएँ करके भव-प्रवाह में बहता रहता है,",
            "जैसे सोते हुए स्वप्न में व्यक्ति अनेक रूप धारण कर लेता है,",
            "बिना जागे अविद्या का यह पर्दा परे नहीं हटता,",
            "सामी कहते हैं, वह तभी तरता है जब परिचित होकर अपने आप को देख लेता है।",
        ],
        "en": [
            "Weaving false fancies, the soul drifts down the stream of becoming,",
            "Just as a sleeper wears a hundred shapes inside a dream;",
            "Without waking up, the veil of ignorance never lifts—",
            "He crosses over, says Saami, only when he comes home to see himself.",
        ],
        "poetic_hi": (
            "झूठी कल्पना में जीव यूँ ही धार में बहता है,\n"
            "सोए हुए सपने सा कितने रूप धारता है;\n"
            "बिना जागे अविद्या का पर्दा कभी न उतरे—\n"
            "सामी! खुद को पहचान देख तभी पार उतरता है।"
        ),
        "poetic_en": (
            "Spinning hollow fantasies, the soul drifts on the stream,\n"
            "Like a sleeper dressing up in masks inside a dream.\n"
            "Without waking, nescience's veil will never lift away—\n"
            "He crosses when he knows his Self and sees the light of day."
        ),
        "explanation_hi": "जैसे स्वप्न के भीतर ही कोई अपने सपने से मुक्त नहीं होता, वैसे ही अविद्या का पर्दा केवल जाग्रत आत्म-परिचय से ही हटता है।",
        "explanation_en": "No dream solves itself from inside sleep; only waking to recognize oneself parts the veil of ignorance.",
    },
    {
        "uid": "saami_avidya_alif_043",
        "sloka_num": 41,
        "orig_sloka_num": 43,
        "sub_section": "Avidya (Alif)",
        "book_page": 51,
        "pdf_page": 66,
        "variants_note": "emphasizes quiet reflection ('विचारु') & wakeful awareness ('होशियार')",
        "lines_dev": [
            "कलपित किया ख़ुआरु, सभु जीअ जहान जा,",
            "वेही पांहिंजे घर में, करिनि कीन विचारु,",
            "कोड़िन में को हिकड़ो, हरिजनु रहे होशियार,",
            "कियो जंहिं दीदारु, सामी सुपीरिन जो।",
        ],
        "lines_roman": [
            "kalapita kiyā khuāru, sabhu jīa jahāna jā,",
            "vehī pāṁhiṁje ghara meṁ, karini kīna vicāru,",
            "koṛina meṁ ko hikaṛo, harijanu rahe hośiyāra,",
            "kiyo jaṁhiṁ dīdāru, sāmī supīrina jo.",
        ],
        "hi": [
            "कल्पनाओं ने जगत के सभी जीवों को व्यथित व बर्बाद कर दिया,",
            "अपने ही घर में बैठे हुए वे तनिक आत्म-विचार नहीं करते,",
            "करोड़ों में कोई एक हरिजन ही सदा सावधान रहता है,",
            "जिसने, सामी कहते हैं, परम प्रियतम का साक्षात् दर्शन कर लिया है।",
        ],
        "en": [
            "Imagination has left all creatures of the world worn and ruined,",
            "Seated inside their own home, they never pause to reflect,",
            "Among millions, one rare servant of Hari stays alert—",
            "And gains, says Saami, direct vision of the Supreme Beloved.",
        ],
        "poetic_hi": (
            "कल्पनाओं ने सब जीवों को बेहाल कर दिया,\n"
            "अपने ही घर बैठकर भी न कोई विचार किया;\n"
            "करोड़ों में कोई एक हरिजन ही होशियार रहा—\n"
            "सामी! जिसने परम प्रियतम का दीदार कर लिया।"
        ),
        "poetic_en": (
            "Fancies leave the world's inhabitants tattered, spent, and frayed;\n"
            "Sitting inside their own house, no quiet thought is made.\n"
            "One servant of the Lord in millions stays awake and bright—\n"
            "And catches, Saami says, the Beloved's living sight."
        ),
        "explanation_hi": "हम दिन भर बाहर भागते हैं पर अपने ही घर में चुपचाप बैठकर विचार नहीं करते। सचेत सावधानी ही प्रियतम के दीदार का सरलतम द्वार है।",
        "explanation_en": "Simple pause and reflection right inside our own home is the rarest act—and the open door to seeing the Beloved.",
    },
    {
        "uid": "saami_avidya_alif_044",
        "sloka_num": 42,
        "orig_sloka_num": 44,
        "sub_section": "Avidya (Alif)",
        "book_page": 51,
        "pdf_page": 66,
        "variants_note": "gl. बोधी = समझवाला; गुर गमु = गुरु की दी हुई समझ; सोधी = व्यवस्था में लाकर; काया = तन",
        "lines_dev": [
            "कलपित करोधी, किया जीअ जहान जा,",
            "सीतलु रहे सुभाअ में, बाणीअ को बोधी,",
            "गुर गमु जंहिं सोधी, काया परची पांहिंजी।",
        ],
        "lines_roman": [
            "kalapita karodhī, kiyā jīa jahāna jā,",
            "sītalu rahe subhāa meṁ, bāṇīa ko bodhī,",
            "gura gamu jaṁhiṁ sodhī, kāyā paracī pāṁhiṁjī.",
        ],
        "hi": [
            "कल्पना ने जगत के सभी जीवों को क्रोधी और अशांत बना दिया,",
            "गुरु-वाणी से जागा कोई विवेकी ही अपने स्वभाव में शीतल रहता है,",
            "जिसने गुरु-ज्ञान की व्यवस्था से अपने ही भीतर (काया में) सामंजस्य पा लिया।",
        ],
        "en": [
            "Imagination made the souls of the world irritable and angry,",
            "Cool in his own nature stays only one awakened by the Word,",
            "Who, testing the Guru's wisdom, found harmony right inside this body.",
        ],
        "poetic_hi": (
            "कल्पना ने जग भर के जीवों को क्रोधी बनाया,\n"
            "वाणी से बोध पाकर कोई ही शांत रह पाया;\n"
            "गुरु की समझ साधकर काया अपनी पावन की!"
        ),
        "poetic_en": (
            "Fancies turn the wide world sour, short-tempered, hot, and wild;\n"
            "Cool inside his native calm stays one made wisdom's child—\n"
            "Harmonizing body itself through Guru's guidance mild."
        ),
        "explanation_hi": "क्रोध का मूल अधिकतर कल्पना ('ऐसा होना चाहिए था!') ही है। गुरु-ज्ञान की कसौटी पर उतरते ही मन और तन दोनों शीतल हो जाते हैं।",
        "explanation_en": "Most anger erupts from imagined expectations. Applying the Guru's steady wisdom cools mind and body into effortless calm.",
    },
    {
        "uid": "saami_avidya_alif_045",
        "sloka_num": 43,
        "orig_sloka_num": 45,
        "sub_section": "Avidya (Alif)",
        "book_page": 51,
        "pdf_page": 66,
        "variants_note": "gl. अंतरालु = पर्दा; खामु = कच्चा/व्यर्थ; var. पियो (को), सामी (गर, को), चतो (गर)",
        "lines_dev": [
            "अविदिया जो अंतरालु, यारी पीड़ो जीअ खे,",
            "भुलो पांहिंजे घर कों, करे खामु ख़ियालु,",
            "मनी वेठो पाण में, अण हूंदो कलपित कालु,",
            "मिले संतु दयालु, त सामी छुटे ॾुख कों।",
        ],
        "lines_roman": [
            "avidiyā jo aṁtarālu, yārī pīṛo jīa khe,",
            "bhulo pāṁhiṁje ghara koṁ, kare khāmu khiyālu,",
            "manī veṭho pāṇa meṁ, aṇa hūṁdo kalapita kālu,",
            "mile saṁtu dayālu, ta sāmī chuṭe ɗukha koṁ.",
        ],
        "hi": [
            "हे मित्र! जीव और परमात्मा के बीच अविद्या का एक पर्दा आ गया है,",
            "कच्चे ख़याल करके जीव अपने ही घर को भूल बैठा,",
            "उसने अपने भीतर अस्तित्वहीन काल्पनिक काल-भय मान लिया है—",
            "सामी कहते हैं, दयालु संत मिल जाएँ तो वह दुख से छूट जाए।",
        ],
        "en": [
            "O friend, a curtain of ignorance hangs over the living soul,",
            "Spinning raw thoughts, it has forgotten its own true house,",
            "Assuming inside itself an unreal, imagined dread of Time—",
            "Only meeting a merciful saint, says Saami, sets it free from grief.",
        ],
        "poetic_hi": (
            "हे मित्र! अविद्या का पर्दा जीव के आड़े आया,\n"
            "कच्चे ख़याल बुन उसने अपना घर भुलाया;\n"
            "बिन वजूद के काल का भय मन में बैठा लिया—\n"
            "दयालु संत मिलें सामी, तभी दुख छूट पाया!"
        ),
        "poetic_en": (
            "O friend, a curtain of nescience hangs straight across the soul,\n"
            "Spinning raw thoughts until it forgets its native home and goal.\n"
            "It fears a phantom doom inside imagined hours of night—\n"
            "Till meeting a merciful saint sets all its grief to flight."
        ),
        "explanation_hi": "'अंतरालु' एक पतला पर्दा भर है—जीव और उसका घर वास्तव में दूर नहीं। दयालु संत वही पर्दा उठाकर काल्पनिक भय से मुक्त करते हैं।",
        "explanation_en": "Only a thin curtain ('aṁtarālu') separates us from home. One encounter with a compassionate saint lifts the fear of unreal time.",
    },
    {
        "uid": "saami_avidya_alif_046",
        "sloka_num": 44,
        "orig_sloka_num": 46,
        "sub_section": "Avidya (Alif)",
        "book_page": 52,
        "pdf_page": 67,
        "variants_note": "var. जॾहीं (को), तॾहीं (को); famous deer-mirage trio #46-48",
        "lines_dev": [
            "पांहिंजो पाणु रुले, तो चौरासीअ में जीअ ही,",
            "जीअं मिरगही जल खे, ॾिसी मिरगु भुले,",
            "तॾी गंढि खुले, जॾी सामी मिले सतिगुरू।",
        ],
        "lines_roman": [
            "pāṁhiṁjo pāṇu rule, to caurāsīa meṁ jīa hī,",
            "jīaṁ miragahī jala khe, ɗisī miragu bhule,",
            "taɗī gaṁḍhi khule, jaɗī sāmī mile satigurū.",
        ],
        "hi": [
            "यह जीव चौरासी लाख योनियों में स्वयं ही भटकता रहता है,",
            "जैसे मृग रेगिस्तान की मृगतृष्णा के जल को देखकर धोखा खा जाता है—",
            "सामी कहते हैं, वह गाँठ तभी खुलती है जब सतगुरु मिल जाते हैं।",
        ],
        "en": [
            "This soul goes wandering all alone through eighty-four rounds,",
            "Just as a desert deer is fooled beholding mirage-water—",
            "That knot comes undone, says Saami, only when the true Guru meets it.",
        ],
        "poetic_hi": (
            "चौरासी के फेर में यह जीव आप ही भटके,\n"
            "रेगिस्तानी मृगतृष्णा देख हिरन ज्यों अटके;\n"
            "सामी! वह गाँठ तभी खुली जब सतगुरु मिल गए!"
        ),
        "poetic_en": (
            "Across the wheel of eighty-four this creature roams alone,\n"
            "Just like a desert stag deceived where mirage-waters shone—\n"
            "The knot unties the moment the true Guru makes truth known."
        ),
        "explanation_hi": "यह श्लोक #46–48 की प्रसिद्ध 'मृग-जल' तिकड़ी का आरंभ है—हिरन को कोई धक्का नहीं देता, वह स्वयं चमकते बालू को जल मानकर दौड़ता है।",
        "explanation_en": "Opening a crisp three-sloka mirage set, Saami reminds us no hunter chases the stag—it runs purely on its own mistake.",
    },
    {
        "uid": "saami_avidya_alif_047",
        "sloka_num": 45,
        "orig_sloka_num": 47,
        "sub_section": "Avidya (Alif)",
        "book_page": 52,
        "pdf_page": 67,
        "variants_note": "var. कान (गर), मान (को), कॾहीं (को, गिया), चुती (को)",
        "lines_dev": [
            "सामी कीन छुटे, अविदिया फास करम सां,",
            "मिरगही जलु हथनि सां, कॾहीं कीन कुटे,",
            "बु मों अणु न निकिरे, तोड़े रातियूं ॾींहं कुटे,",
            "सहजी फास तुटे, जे समुझी जुड़ी सरूप सां।",
        ],
        "lines_roman": [
            "sāmī kīna chuṭe, avidiyā phāsa karama sāṁ,",
            "miragahī jalu hathani sāṁ, kaɗahīṁ kīna kuṭe,",
            "bu moṁ aṇu na nikire, toṛe rātiyūṁ ɗīṁhaṁ kuṭe,",
            "sahajī phāsa tuṭe, je samujhī juṛī sarūpa sāṁ.",
        ],
        "hi": [
            "सामी कहते हैं, अविद्या का फंदा कोरे कर्मकांडों से नहीं छूटता,",
            "जैसे मृगतृष्णा के जल को हाथों से कूटकर कभी अलग नहीं किया जा सकता,",
            "चाहे कोई दिन-रात पीटे, उसमें से एक कण भी नहीं निकलेगा—",
            "यदि समझकर निज स्वरूप से जुड़ जाए तो वह फंदा सहज ही टूट जाता है।",
        ],
        "en": [
            "The noose of ignorance never loosens through mere ritual, says Saami,",
            "Mirage-water can never be scooped or pounded by bare hands,",
            "Beat it day and night—not a speck of real water will emerge!",
            "Yet the snare snaps effortlessly when, with insight, you join the Self.",
        ],
        "poetic_hi": (
            "अविद्या का फंदा सामी कोरे कर्म से नहीं छूटता,\n"
            "मृगतृष्णा का जल हाथों से पीटे कभी न सूखता;\n"
            "चाहे रात-दिन कूटो, एक कण भी न हाथ आए—\n"
            "समझकर स्वरूप से जुड़ो, फंदा सहज ही टूट जाए!"
        ),
        "poetic_en": (
            "Ignorance's snare yields to no outward ritual or blow;\n"
            "Try pounding mirage-water with bare fists—not a drop will flow.\n"
            "Strike day and night and nothing real comes out upon the shelf—\n"
            "Yet effortlessly snaps the rope once insight joins the Self."
        ),
        "explanation_hi": "मृगतृष्णा को बाल्टी या लाठी से नहीं मिटाया जा सकता—वह केवल ज्ञान से मिटती है। इसी प्रकार अविद्या कर्म-श्रम से नहीं, सहज बोध से टूटती है।",
        "explanation_en": "Beating a mirage with bare hands is comic futility. Understanding—not exhaustion—snaps ignorance's snare effortlessly.",
    },
    {
        "uid": "saami_avidya_alif_048",
        "sloka_num": 46,
        "orig_sloka_num": 48,
        "sub_section": "Avidya (Alif)",
        "book_page": 52,
        "pdf_page": 67,
        "variants_note": "var. मोन (को), कॾहीं (को, गिया), जग (गिया, गर) for जगदीस",
        "lines_dev": [
            "सामी कीन तुटे, अविदिया फास करम सां,",
            "मिरगही जलु हथनि सां, कॾहीं कीन कुटे,",
            "तॾी जीअ छुटे, जॾी जाॻी ॾिसे जगदीस खे।",
        ],
        "lines_roman": [
            "sāmī kīna tuṭe, avidiyā phāsa karama sāṁ,",
            "miragahī jalu hathani sāṁ, kaɗahīṁ kīna kuṭe,",
            "taɗī jīa chuṭe, jaɗī jāɠī ɗise jagadīsa khe.",
        ],
        "hi": [
            "सामी कहते हैं, अविद्या का फंदा कोरे कर्म से कभी नहीं टूटता,",
            "मृगतृष्णा का जल हाथों से पीटने पर कभी नहीं हटता,",
            "जीव तभी मुक्त होता है जब वह जागकर सर्वव्यापी जगदीश का दर्शन करता है।",
        ],
        "en": [
            "The noose of ignorance never breaks by ritual deeds, says Saami,",
            "Mirage-water never yields to pounding by bare hands;",
            "The soul is freed only when it wakes to behold the Lord of the universe.",
        ],
        "poetic_hi": (
            "अविद्या का फंदा सामी कोरे कर्म से न टूटे,\n"
            "मृगतृष्णा का जल हाथों से पीटे न सूखे;\n"
            "जीव तभी छूटा जब जागकर जगदीश देख लिया!"
        ),
        "poetic_en": (
            "The snare of nescience never breaks beneath bare ritual force;\n"
            "No fist can pound a mirage dry or turn its phantom course.\n"
            "The soul steps free the breath it wakes to see the Lord of All."
        ),
        "explanation_hi": "मृग-जल की तिकड़ी का समाधान जगदीश के प्रत्यक्ष दर्शन में होता है—जाग्रत दृष्टि पड़ते ही हर अज्ञान-फंदा तुरंत खुल जाता है।",
        "explanation_en": "Closing the mirage trio, Saami resolves all effort into one moment of sight: waking up to behold Jagadisha Himself.",
    },
]
