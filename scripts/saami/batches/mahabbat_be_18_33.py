#!/usr/bin/env python3
"""Batch 5.9q: Mahabbat (Be) #18-33 (san_0570.pdf pp.689-694, book pp.180-185, Part 2).

Extends existing pilot chapter 'mahabbat' (UID 'saami_ang_04_mahabbat', id=4).
Sequential sloka_num: 126..140 (preserving orig_sloka_num: 18..22, 24..33).
Note: Be #23 (p.691) is a verbatim print doublet of Be #22 and is intentionally omitted.
Includes CHAPTER_META_OVERRIDE marking Mahabbat COMPLETE!
(Pending final Alif #1-6 & #17-48 batches next turn before closing Step 5.9.)
"""
from __future__ import annotations

CHAPTER_ID = "mahabbat"
CHAPTER_UID = "saami_ang_04_mahabbat"

CHAPTER_META_OVERRIDE: dict = {
    "title": "महब्बत (Mahabbat — Pure Divine Love)",
    "theme": "प्रेम के मैदान, दीवाली-दीप, अगस्त्य का आचमन, कोहिनूर, धन्ना भगत, गोरख-नारद-दत्त और अद्वैत विलय के 138 प्रमाणित श्लोक।",
    "theme_en": "138 authenticated slokas on love's battlefield, inner Diwali lamps, Sage Agastya, the Koh-i-Noor, Dhanna Bhagat, Gorakh–Narada–Dattatreya, and non-dual union.",
    "source_ref": "san_0570 Part 2 (book pp.139-185, PDF pp.648-694): Mahabbat (Alif) #1-108 (excl. faded #42/#54) & Mahabbat (Be) #1-33 (excl. doublet #23)",
    "commentary": (
        "Complete Mahabbat chapter from san_0570 Part 2 (pp.648-694): 106 proofed Alif slokas (incl. 10 pilot #7-16; "
        "faded #42/#54 deferred for Phase 6.1) plus 32 proofed Be slokas (Be #23 print doublet of #22 omitted) = 138 total. "
        "Highlights include inner Diwali (Alif #21), missi flatbread (#40), Sage Agastya (#68), Koh-i-Noor (#80), "
        "Footless One's track (#101-102), Gorakh-Narada-Dattatreya (Be #1), Dhanna Bhagat (Be #6/#9), and Vedanta union (Be #33)."
    ),
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_mahabbat_be_018",
        "sloka_num": 126,
        "orig_sloka_num": 18,
        "sub_section": "Mahabbat (Be)",
        "book_page": 180,
        "pdf_page": 689,
        "variants_note": "fn.4 jhijhe (settled/understood); Part 2 Mahabbat (Be) #18",
        "lines_dev": [
            "लाई महबति मोख, जंहिं पोक पचाई पांहिंजी,",
            "मिटिया तंहिंजे मन मूं, सामी संसो शोक,",
            "चड़हियो चेतन चित ते, लंघी थिए लोकु,",
            "सौदो रोकन रोक, करे सावकु सभु सां।",
        ],
        "lines_roman": [
            "lāī mahabati mokha, jaṁhiṁ poka pacāī pāṁhiṁjī,",
            "miṭiyā taṁhiṁje mana mūṁ, sāmī saṁso śoka,",
            "caṛhiyo cetana cita te, laṁghī thie loku,",
            "saudo rokana roka, kare sāvaku sabhu sāṁ.",
        ],
        "hi": [
            "प्रेम की सच्ची ललक लगाकर जिसने अपनी साधना-फसल पका ली,",
            "उसके मन से, सामी कहते हैं, सारे संशय और शोक मिट गए।",
            "जाग्रत चित्त के शिखर पर चढ़कर वह सांसारिक स्तर को लांघ गया,",
            "और सबके साथ खरा, नकद और निर्मल व्यवहार करता है।",
        ],
        "en": [
            "Whoever set love's steady goal and ripened his own crop,",
            "Cleared every doubt and grief, says Saami, clean out of his mind.",
            "Climbing high onto awakened thought, he passed the earthly plane—",
            "Transacting straight in cash-true fairness with all who cross his lane.",
        ],
        "poetic_hi": (
            "प्रेम-ललक से जिसने अपनी फसल पका ली आज,\n"
            "सामी मिट गया मन से संशय-शोक का राज़;\n"
            "चेतन-चित्त शिखर चढ़कर लांघा जगत-पसार—\n"
            "सब संग रखे खरा-नकद सौदा और व्यवहार।"
        ),
        "poetic_en": (
            "Setting love's true aim ahead, he brought his crop to grain,\n"
            "Wiping doubt and sorrow cleanly from his quiet brain.\n"
            "Scaling waking consciousness above the crowded floor—\n"
            "He keeps his dealings crisp and fair with all outside his door."
        ),
        "explanation_hi": "'सौदो रोकन रोक'—सच्चा आध्यात्मिक अनुभव उधार या दिखावे का नहीं, नकद और सीधा व्यवहार देता है।",
        "explanation_en": "Ripened devotion replaces vague promises with straightforward, honest dealings toward all.",
    },
    {
        "uid": "saami_mahabbat_be_019",
        "sloka_num": 127,
        "orig_sloka_num": 19,
        "sub_section": "Mahabbat (Be)",
        "book_page": 181,
        "pdf_page": 690,
        "variants_note": "fn.1 chauhate chaurasu (four-way bazaar), fn.2 arasu (Beloved/throne); Part 2 Mahabbat (Be) #19",
        "lines_dev": [
            "चौहटे चौरस, मड़ी वेहनि महबती,",
            "तनु मनु धनु ॾेई करे, रखी सिक सरसु,",
            "नाना कों निरबाण थी, ॾिसनि ऐनि अरसु,",
            "दह दिस ॾिब दरसु, सामी कनि सरूप जो।",
        ],
        "lines_roman": [
            "cauhaṭe caurasa, maṛī vehani mahabatī,",
            "tanu manu dhanu ɗeī kare, rakhī sika sarasu,",
            "nānā koṁ nirabāṇa thī, ɗisani aini arasu,",
            "daha disa ɗiba darasu, sāmī kani sarūpa jo.",
        ],
        "hi": [
            "सच्चे प्रेमी चौराहे और खुले बाज़ार के बीच भी निश्चिंत होकर बैठते हैं,",
            "तन, मन और धन अर्पित कर वे केवल सरस चाहत सँभालते हैं।",
            "अनेकता से मुक्त होकर वे सीधे परम पद (अर्श) को निहारते हैं,",
            "और दसों दिशाओं में, सामी कहते हैं, आत्म-स्वरूप का दिव्य दर्शन पाते हैं।",
        ],
        "en": [
            "Right in the four-way open square, true lovers calmly sit,",
            "Giving body, mind, and wealth to keep their longing pure.",
            "Stepping free of multiplicity, they gaze upon the Throne—",
            "Sighting in all ten directions, says Saami, the shining Form.",
        ],
        "poetic_hi": (
            "खुले चौराहे बाजार में बैठें प्रेमी निश्चिंत,\n"
            "तन-मन-धन दे रख लिए सरस लगन के चिंत;\n"
            "नाना से निर्वाण हो देखें सीधा अर्श-द्वार—\n"
            "दसों दिशाओं में निज स्वरूप का दर्शन बारंबार।"
        ),
        "poetic_en": (
            "Right inside the busy square, true lovers sit serene,\n"
            "Handing over frame and coin to keep devotion clean.\n"
            "Unbound from scattered multitude, they see the highest Seat—\n"
            "Across all ten directions shines the glorious Form complete."
        ),
        "explanation_hi": "'चौहटे चौरस'—सच्चे प्रेमी को एकांत गुफा नहीं चाहिए; वह भरे बाज़ार में भी दसों दिशाओं में परमात्मा देखता है।",
        "explanation_en": "Lovers need no mountain cave; even at a crowded crossroads they see the Form in all ten directions.",
    },
    {
        "uid": "saami_mahabbat_be_020",
        "sloka_num": 128,
        "orig_sloka_num": 20,
        "sub_section": "Mahabbat (Be)",
        "book_page": 181,
        "pdf_page": 690,
        "variants_note": "fn.3 shamu/poi uṁdahu (dusk/darkness); Part 2 Mahabbat (Be) #20",
        "lines_dev": [
            "महब्बत मद भरी, ॻाल्हि बुधाई सतगुरूअ,",
            "समझी मनु सीतलु थियो, बेहद जोति बरे,",
            "संसै जी सामी चए, वेठी तिकम तरी,",
            "तमा तार तरी, पार ॾिठो पीउ पांहिंजो।",
        ],
        "lines_roman": [
            "mahabbata mada bharī, ɠālhi budhāī satagurūa,",
            "samajhī manu sītalu thiyo, behada joti bare,",
            "saṁsai jī sāmī cae, veṭhī tikama tarī,",
            "tamā tāra tarī, pāra ɗiṭho pīu pāṁhiṁjo.",
        ],
        "hi": [
            "सतगुरु ने प्रेम-मद से भरी अनमोल बात सुनाई,",
            "उसे समझकर मन शीतल हो गया और असीम ज्योति जल उठी।",
            "सामी कहते हैं, संशय की अंधेरी शाम पूरी तरह ढल गई,",
            "और तृष्णा की गहरी धार तैरकर उसने उस पार अपना प्रियतम देख लिया।",
        ],
        "en": [
            "The true Guru whispered words brimming with love's sweet wine,",
            "Cooling the mind to calm as boundless radiance blazed up.",
            "The heavy dusk of doubt, says Saami, lifted right away—",
            "Crossing greed's deep tide, he saw his Beloved on the shore.",
        ],
        "poetic_hi": (
            "सतगुरु ने सुनाई बात प्रेम-मद से भरी आज,\n"
            "मन शीतल हुआ और जली बेहद ज्योति का ताज;\n"
            "संशय की वह संध्या ढली सामी हुआ उजास—\n"
            "तृष्णा-धार पार कर मिला निज प्रीतम पास।"
        ),
        "poetic_en": (
            "The Guru spoke a word brimming full with love's pure wine,\n"
            "Cooling restless thought to peace where endless lanterns shine.\n"
            "Doubt's gloomy evening rolled aside before the rising dawn—\n"
            "Swimming over craving's tide, he met the Friend beyond."
        ),
        "explanation_hi": "गुरु के प्रेम-वचन संशय की संध्या हटाकर तृष्णा के पार प्रियतम का प्रत्यक्ष साक्षात्कार कराते हैं।",
        "explanation_en": "Guru's love-steeped teaching clears doubt's dusk and reveals the Beloved past craving's river.",
    },
    {
        "uid": "saami_mahabbat_be_021",
        "sloka_num": 129,
        "orig_sloka_num": 21,
        "sub_section": "Mahabbat (Be)",
        "book_page": 181,
        "pdf_page": 690,
        "variants_note": "Part 2 Mahabbat (Be) #21",
        "lines_dev": [
            "महब्बत मिठाई, आणे ॾेस अगम कों,",
            "प्रेमी सभु परसनु थिया, खुशीअ सां खाई,",
            "सदके कियाऊं सुख तों, वाई वधाई,",
            "सामी सदाईं, माणनि दौर दरस जा।",
        ],
        "lines_roman": [
            "mahabbata miṭhāī, āṇe ɗesa agama koṁ,",
            "premī sabhu parasanu thiyā, khuśīa sāṁ khāī,",
            "sadake kiyāūṁ sukha toṁ, vāī vadhāī,",
            "sāmī sadāīṁ, māṇani daura darasa jā.",
        ],
        "hi": [
            "अगम्य देश से आई हुई प्रेम-रूपी मीठी मिठाई,",
            "सभी प्रेमियों ने बड़े आनंद और प्रसन्नता के साथ खाई।",
            "वे सुखों पर न्यौछावर होकर बधाई के गीत गाने लगे,",
            "और, सामी कहते हैं, सदैव दर्शन की लहरों का आनंद भोगते हैं।",
        ],
        "en": [
            "Bringing honeyed sweets straight from the unreachable land,",
            "Every lover ate with radiant gladness in his heart.",
            "Singing songs of blessing, offering all else away—",
            "Forever, says Saami, they savor endless rounds of sight.",
        ],
        "poetic_hi": (
            "अगम देश से आ गई प्रेम की मधुर मिठाई,\n"
            "प्रसन्न होकर सब प्रेमियों ने भर-भर सुख से खाई;\n"
            "सुख पर न्यौछावर होकर गाएं मंगल-गीत बधाई—\n"
            "सामी दरस-दौर में सदा रहें हरदम रस-छाई।"
        ),
        "poetic_en": (
            "Love's sweet gift arrived straight from the land beyond all sight,\n"
            "Every lover tasted deep with laughter and delight.\n"
            "Pouring glad congratulations, trading lesser ease—\n"
            "Forever, says Saami, they ride vision's gentle breeze."
        ),
        "explanation_hi": "'महब्बत मिठाई'—अगम्य लोक से आई प्रेम-मिठास सबको बांटने योग्य आनंद-प्रसाद है।",
        "explanation_en": "Love arrives like sweets carried from an unseen country, turning sorrow into shared blessing.",
    },
    {
        "uid": "saami_mahabbat_be_022",
        "sloka_num": 130,
        "orig_sloka_num": 22,
        "sub_section": "Mahabbat (Be)",
        "book_page": 182,
        "pdf_page": 691,
        "variants_note": "Part 2 Mahabbat (Be) #22; Be #23 on same page is a verbatim print doublet and omitted",
        "lines_dev": [
            "महबती मगन, रहनि पांहिंजे हाल में,",
            "पातो जिन परतीति सां, गहरो गिआन अंजनु,",
            "सामी ॾिसनि सरब गति, परमेशरु पूरणु,",
            "मेटे सभु मनणु, मुशिकनि कुशिकनि कीनकी।",
        ],
        "lines_roman": [
            "mahabatī magana, rahani pāṁhiṁje hāla meṁ,",
            "pāto jina paratīti sāṁ, gaharo giāna aṁjanu,",
            "sāmī ɗisani saraba gati, parameśaru pūraṇu,",
            "meṭe sabhu manaṇu, muśikani kuśikani kīnakī.",
        ],
        "hi": [
            "आनंद-मग्न प्रेमी अपने सहज हाल में रहते हैं,",
            "जिन्होंने विश्वास के साथ आँखों में गहरे ज्ञान का काजल लगा लिया।",
            "सामी कहते हैं, वे सर्वत्र पूर्ण परमेश्वर की गति को देखते हैं,",
            "और सारे अहं-भाव मिटाकर किसी से शिकायत नहीं करते।",
        ],
        "en": [
            "Rapt lovers abide serenely in their natural state,",
            "Lining their eyes in trust with wisdom's deepest kohl.",
            "Everywhere, says Saami, they witness the complete Lord—",
            "Erasing ego's pride, lodging no grievance anywhere.",
        ],
        "poetic_hi": (
            "मग्न प्रेमी शांत रहें निज सहज अवस्था में,\n"
            "गहरा ज्ञान-अंजन लगाएं श्रद्धा की व्यवस्था में;\n"
            "पूर्ण प्रभू सर्वत्र देखें सामी मिटा गुमान—\n"
            "न रखें किसी से शिकवा न कोई रूठा मान।"
        ),
        "poetic_en": (
            "Deeply rapt, the lovers rest serene inside their seat,\n"
            "Anointing eyes in steady trust with wisdom dark and sweet.\n"
            "Seeing the whole Lord everywhere, says Saami, pride drops down—\n"
            "Leaving not a muttered complaint inside the busy town."
        ),
        "explanation_hi": "'गहरो गिआन अंजनु'—ज्ञान का अंजन लगते ही हर स्थिति में पूर्ण प्रभु दिखते हैं और शिकायत समाप्त होती है।",
        "explanation_en": "Anointed with deep wisdom, the eyes perceive perfection everywhere and stop complaining.",
    },
    {
        "uid": "saami_mahabbat_be_024",
        "sloka_num": 131,
        "orig_sloka_num": 24,
        "sub_section": "Mahabbat (Be)",
        "book_page": 182,
        "pdf_page": 691,
        "variants_note": "fn.1 haragizu (never/at all); Part 2 Mahabbat (Be) #24 (after omitted doublet #23)",
        "lines_dev": [
            "महबती मुतकिल, पासे थियनि न बीअ कों,",
            "कसे वठे खुशीअ सां, दोसत जंहिंजी दिल,",
            "सामी आया संसार में, सुहाग खे सेलि,",
            "झकमकी झिलमिल, ॾिसनि ऐनि अलइती।",
        ],
        "lines_roman": [
            "mahabatī mutakila, pāse thiyani na bīa koṁ,",
            "kase vaṭhe khuśīa sāṁ, dosata jaṁhiṁjī dila,",
            "sāmī āyā saṁsāra meṁ, suhāga khe seli,",
            "jhakamakī jhilamila, ɗisani aini alaitī.",
        ],
        "hi": [
            "दृढ़-निश्चयी प्रेमी कभी भी किसी दूसरे की ओर नहीं झुकते,",
            "जिन्होंने प्रसन्नता के साथ प्रियतम के हृदय को ही अपना ठिकाना बना लिया।",
            "सामी कहते हैं, वे इस संसार में मानो अखंड सुहाग की सैर करने आए हैं,",
            "जहाँ वे उस अलौकिक ज्योति की झिलमिल आभा को प्रत्यक्ष देखते हैं।",
        ],
        "en": [
            "Steadfast lovers never lean aside toward another,",
            "Joyfully staking everything inside the Beloved's heart.",
            "Into this world, says Saami, they step as though strolling in grace—",
            "Watching the shimmering luster of the unearthly Light.",
        ],
        "poetic_hi": (
            "अटल प्रेमी कभी न जाएं दूजी किसी ओट,\n"
            "ख़ुशी से बांध लिया दिल प्रीतम की निज चोट;\n"
            "सामी जग में सैल करें ज्यों सुहाग की रीत—\n"
            "झिलमिल-झकमक देखें वही अनोखी प्रीत।"
        ),
        "poetic_en": (
            "Steadfast lovers never turn aside to chase a stray reward,\n"
            "Gladly gathering their joy inside the heart of the Lord.\n"
            "They stroll across this earth, says Saami, crowned in wedding grace—\n"
            "Beholding shimmering radiance across the open space."
        ),
        "explanation_hi": "दृढ़ प्रेमी के लिए संसार बंधन नहीं, अखंड सुहाग की आनंदमय सैर बन जाता है।",
        "explanation_en": "For steadfast lovers, earthly life turns into a joyful stroll lit by shimmering grace.",
    },
    {
        "uid": "saami_mahabbat_be_025",
        "sloka_num": 132,
        "orig_sloka_num": 25,
        "sub_section": "Mahabbat (Be)",
        "book_page": 183,
        "pdf_page": 692,
        "variants_note": "fn.1 dukha (suffering); Part 2 Mahabbat (Be) #25",
        "lines_dev": [
            "महबतिनि मेलापु, परची कियो जन पांहिंजो,",
            "पीअनि पियारनि प्रेम जो, पियालो ऐनि अमापु,",
            "लुणु लुणु लालु गुलालु थी, जपनि अजपा जापु,",
            "मिटे सभु संतापु, सामी माणनि सांति सुखु।",
        ],
        "lines_roman": [
            "mahabatini melāpu, paracī kiyo jana pāṁhiṁjo,",
            "pīani piyārani prema jo, piyālo aini amāpu,",
            "luṇu luṇu lālu gulālu thī, japani ajapā jāpu,",
            "miṭe sabhu saṁtāpu, sāmī māṇani sāṁti sukhu.",
        ],
        "hi": [
            "जिन प्रेमियों ने स्वयं को पहचानकर सच्चा आत्म-मिलन कर लिया,",
            "वे असीम प्रेम का प्याला स्वयं पीते और दूसरों को पिलाते हैं।",
            "रोम-रोम लाल गुलाल होकर वे श्वास-प्रश्वास में अजपा जाप करते हैं,",
            "उनका सारा संताप मिट जाता है और, सामी कहते हैं, वे शांतिमय सुख भोगते हैं।",
        ],
        "en": [
            "Those lovers who recognized themselves and entered true union,",
            "Drink and pour out the boundless goblet of pure love.",
            "Crimson in every pore, they chant the uncharmed silent prayer—",
            "All burning pain dissolves, says Saami, into peaceful ease.",
        ],
        "poetic_hi": (
            "आप को परख प्रेमियों ने पाया सच्चा मेल,\n"
            "पिएं-पिलाएं प्रेम-प्याला अमिट-असीम खेल;\n"
            "रोम-रोम गुलाल हुए, जपें अजपा जाप—\n"
            "सामी सब संताप मिटा, पाया शांत-अताप।"
        ),
        "poetic_en": (
            "Knowing themselves, those lovers sealed a union clean and deep,\n"
            "Drinking and sharing endless cups no miser gets to keep.\n"
            "Rosy in every pore, they breathe the silent, effortless prayer—\n"
            "All fever fades, says Saami, into quiet comfort there."
        ),
        "explanation_hi": "'अजपा जापु'—प्रेम का प्याला पीते ही बिना जीभ हिलाए हर साँस स्वयं स्मरण बन जाती है।",
        "explanation_en": "Deep union turns every ordinary breath into effortless, unspoken remembrance.",
    },
    {
        "uid": "saami_mahabbat_be_026",
        "sloka_num": 133,
        "orig_sloka_num": 26,
        "sub_section": "Mahabbat (Be)",
        "book_page": 183,
        "pdf_page": 692,
        "variants_note": "fn.2 damaro/hatari (bluster/threat), fn.3 five enemies (lust, anger, etc.); Part 2 Mahabbat (Be) #26",
        "lines_dev": [
            "महबती मतलबु, कहिंसां रखनि कीनकी,",
            "रहे जंहिंजे रूह में, रातियां ॾीहां रब्बु,",
            "सामी सदाईं करनि, तंहिंजो ऐनि अदबु,",
            "न दगु सां ॾेई दबु, कनि पाकु पंजनि कों।",
        ],
        "lines_roman": [
            "mahabatī matalabu, kahiṁsāṁ rakhani kīnakī,",
            "rahe jaṁhiṁje rūha meṁ, rātiyāṁ ɗīhāṁ rabbu,",
            "sāmī sadāīṁ karani, taṁhiṁjo aini adabu,",
            "na dagu sāṁ ɗeī dabu, kani pāku paṁjani koṁ.",
        ],
        "hi": [
            "सच्चे प्रेमी किसी से कोई स्वार्थ नहीं रखते,",
            "उनकी आत्मा में रात-दिन स्वयं परमात्मा वास करता है।",
            "सामी कहते हैं, वे सदैव उसी का सच्चा आदर-अदब करते हैं,",
            "और छल से बिना डरे-धमकाए पाँचों विकारों (काम-क्रोध आदि) से स्वयं को पाक रखते हैं।",
        ],
        "en": [
            "Lovers seek no self-serving gain from any soul,",
            "Because the Lord abides inside their spirit night and day.",
            "Always, says Saami, they show Him deep, sincere respect—",
            "Never blustering in deceit, staying clean of the five foes.",
        ],
        "poetic_hi": (
            "न रखें किसी से मतलब, रब बसे रूह के बीच,\n"
            "सामी हरदम उसी का अदब हृदय में सींच;\n"
            "कपट-धमकी छोड़कर निज आचरण रखें पाक—\n"
            "पाँचों शत्रु से दूर रहें मिटा मोह की खाक।"
        ),
        "poetic_en": (
            "No favor hooks the lovers whose own soul houses God,\n"
            "They treat His presence carefully wherever feet have trod.\n"
            "Dropping all deceit and bluster, clean in every vein—\n"
            "They stand beyond the five old foes that tie the mind in pain."
        ),
        "explanation_hi": "'अदबु' (सच्चा सम्मान) का अर्थ बाहरी धमकी या छल नहीं, बल्कि काम-क्रोध आदि पाँचों विकारों से शुद्धता है।",
        "explanation_en": "True reverence for God expresses itself as cleansing the heart of the five inner enemies.",
    },
    {
        "uid": "saami_mahabbat_be_027",
        "sloka_num": 134,
        "orig_sloka_num": 27,
        "sub_section": "Mahabbat (Be)",
        "book_page": 183,
        "pdf_page": 692,
        "variants_note": "fn.4 sūrākha (piercing hole); Part 2 Mahabbat (Be) #27; companion to Be #16",
        "lines_dev": [
            "महबती मुशताक़, पासे थियनि न बीअ कों,",
            "जिनखे जान जिगर में, किया सिक सुलाख,",
            "सदा रहनि सामी चए, परचिंता कों पाकु,",
            "बोलिनि अलइह वाकु, ऐनि अबेदु अलइती।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, pāse thiyani na bīa koṁ,",
            "jinakhe jāna jigara meṁ, kiyā sika sulākha,",
            "sadā rahani sāmī cae, paraciṁtā koṁ pāku,",
            "bolini alaiha vāku, aini abedu alaitī.",
        ],
        "hi": [
            "उत्कट प्रेमी कभी किसी दूसरे की ओर नहीं मुड़ते,",
            "जिनके प्राण और जिगर में चाहत ने मानो आर-पार छेद कर दिया है।",
            "सामी कहते हैं, वे पराई चिंता से सदा निर्मल रहते हैं,",
            "और प्रत्यक्ष अद्वैत, अनंत एवं अलौकिक वाणी बोलते हैं।",
        ],
        "en": [
            "Yearning lovers never turn aside toward another,",
            "Whose very soul and liver longing has pierced straight through.",
            "Always pure of outside worry, says Saami, they abide—",
            "Speaking direct, unearthly words of seamless oneness.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी जाएं न दूजी किसी डगर,\n"
            "लगन ने छेद दिया जिगर और प्राणों का नगर;\n"
            "पर-चिंता से पाक रहें सामी सदा अलिप्त—\n"
            "बोलें अद्भुत अद्वैत वाक अनंत तेज से दीप्त।"
        ),
        "poetic_en": (
            "Yearning lovers never stray down any rival lane,\n"
            "Pierced straight through soul and core by longing's tender pain.\n"
            "Free of restless outer care, says Saami, bright they stand—\n"
            "Voicing rare non-dual truth across the waking land."
        ),
        "explanation_hi": "'सिक सुलाख' (चाहत का छेद) दिखाता है कि गहरी तड़प ही भीतर से अद्वैत वाणी प्रकट करती है।",
        "explanation_en": "Being pierced straight through by longing opens the heart to boundless non-dual speech.",
    },
    {
        "uid": "saami_mahabbat_be_028",
        "sloka_num": 135,
        "orig_sloka_num": 28,
        "sub_section": "Mahabbat (Be)",
        "book_page": 184,
        "pdf_page": 693,
        "variants_note": "Part 2 Mahabbat (Be) #28",
        "lines_dev": [
            "महबती मुशताक़, पासे थियनि न बीअ कों,",
            "मारे किया जन मन जा, खयाल सभेई खाक,",
            "सदा रहनि सामी चए, परचिंता कों पाकु,",
            "हद परे ओताक, आहे तंहिंजी अलइती।",
        ],
        "lines_roman": [
            "mahabatī muśatāqa, pāse thiyani na bīa koṁ,",
            "māre kiyā jana mana jā, khayāla sabheī khāka,",
            "sadā rahani sāmī cae, paraciṁtā koṁ pāku,",
            "hada pare otāka, āhe taṁhiṁjī alaitī.",
        ],
        "hi": [
            "उत्कट प्रेमी कभी किसी दूसरे की ओर नहीं झुकते,",
            "जिन्होंने अपने मन के सारे व्यर्थ विचारों को मारकर राख कर दिया।",
            "सामी कहते हैं, वे पराई चिंता से सदा निर्मल रहते हैं,",
            "क्योंकि उनका अनोखा डेरा सभी सीमाओं के पार स्थित है।",
        ],
        "en": [
            "Eager lovers never step aside toward another,",
            "Having turned all restless fancies of the mind to ash.",
            "Clean of every outside care, says Saami, calm they rest—",
            "Their rare pavilion stands beyond the borders of all bounds.",
        ],
        "poetic_hi": (
            "चाह-भरे प्रेमी जाएं न दूजी किसी राह,\n"
            "मन के सब ख्यालों को जला बनाया खाक-दाह;\n"
            "पर-चिंता से निर्मल रहें सामी सदा अडिग—\n"
            "हद के पार है डेरा उनका असीम और अनगिनत।"
        ),
        "poetic_en": (
            "No rival path can tempt a soul consumed by steady love,\n"
            "Every stray thought burnt to ash beneath the sky above.\n"
            "Unstained by anxious gossip, says Saami, serene they roam—\n"
            "Past every fence of boundary stands their rare pavilion home."
        ),
        "explanation_hi": "'हद परे ओताक'—मन के विचारों को राख किए बिना सीमाओं के पार वाले उस डेरे का वास नहीं मिलता।",
        "explanation_en": "Reducing restless thoughts to ash opens the pavilion lying beyond all borders.",
    },
    {
        "uid": "saami_mahabbat_be_029",
        "sloka_num": 136,
        "orig_sloka_num": 29,
        "sub_section": "Mahabbat (Be)",
        "book_page": 184,
        "pdf_page": 693,
        "variants_note": "Part 2 Mahabbat (Be) #29",
        "lines_dev": [
            "महबती मकसदु, कहिंसां रखनि कीनकी,",
            "पीतो जिन परतीति सां, मकतो महब्बत मदु,",
            "कतियाऊं कलफत सां, दिल मूं दुखु दरदु,",
            "पाई पूरणु पदु, सामाणा सामी चए।",
        ],
        "lines_roman": [
            "mahabatī makasadu, kahiṁsāṁ rakhani kīnakī,",
            "pīto jina paratīti sāṁ, makato mahabbata madu,",
            "katiyāūṁ kalaphata sāṁ, dila mūṁ dukhu daradu,",
            "pāī pūraṇu padu, sāmāṇā sāmī cae.",
        ],
        "hi": [
            "सच्चे प्रेमी किसी से कोई स्वार्थी उद्देश्य नहीं रखते,",
            "जिन्होंने विश्वास के साथ प्रेम की सच्ची मदिरा पी ली।",
            "दुःख और पीड़ा के साथ उन्होंने दिल से सारी कलफ़त काट डाली,",
            "और पूर्ण पद को पाकर, सामी कहते हैं, उसी में समा गए।",
        ],
        "en": [
            "Lovers carry no self-seeking motive toward anyone,",
            "Having drunk in trust the potent wine of pure affection.",
            "Slicing away distress and pain right from their aching core—",
            "Reaching the whole estate, says Saami, they melted right inside.",
        ],
        "poetic_hi": (
            "न रखें किसी से स्वार्थ वे जिनके पास प्रेम-मद,\n"
            "पी लिया श्रद्धा से मिट गया दुख और सब दर्द;\n"
            "दिल से काट कलफ़त को हो गए पूर्ण शांत—\n"
            "सामी पूरण पद पाकर मिट गया सब भ्रांत।"
        ),
        "poetic_en": (
            "No scheme moves hearts that drank in trust the vintage wine of love,\n"
            "Pain and sorrow sliced away like clouds that break above.\n"
            "Cleared of trouble at the core, settled and whole inside—\n"
            "Winning the full estate, says Saami, quietly they abide."
        ),
        "explanation_hi": "प्रेम-मदिरा पीते ही हृदय से दुःख और क्लेश कट जाते हैं और पूर्ण पद में विश्रांति मिलती है।",
        "explanation_en": "Drinking love's wine clears anguish from the core and settles the heart in fullness.",
    },
    {
        "uid": "saami_mahabbat_be_030",
        "sloka_num": 137,
        "orig_sloka_num": 30,
        "sub_section": "Mahabbat (Be)",
        "book_page": 184,
        "pdf_page": 693,
        "variants_note": "fn.1 vartāyūṁ (spread/placed); Part 2 Mahabbat (Be) #30",
        "lines_dev": [
            "महबतिनि मरटो, सामी रखियो सिर ते,",
            "वदाऊं विसाह सां, साधूअ जो सरटो,",
            "अस्थित थिया आकास जान, छॾी पाण पटो,",
            "जाणनि रसु घणो, सुतह सिद्ध समाधि में।",
        ],
        "lines_roman": [
            "mahabatini maraṭo, sāmī rakhiyo sira te,",
            "vadāūṁ visāha sāṁ, sādhūa jo saraṭo,",
            "asthita thiyā ākāsa jāna, chaɗī pāṇa paṭo,",
            "jāṇani rasu ghaṇo, sutaha siddha samādhi meṁ.",
        ],
        "hi": [
            "प्रेमियों ने, सामी कहते हैं, सेवा और साधना की ओढ़नी अपने सिर पर रख ली,",
            "और विश्वास के साथ साधु की चरण-धूलि तथा बोझ धारण कर लिया।",
            "अहंकार का परदा छोड़कर वे आकाश की तरह अडिग हो गए,",
            "और सहज सिद्ध समाधि में अपार रस का अनुभव करते हैं।",
        ],
        "en": [
            "Lovers bowed, says Saami, wearing devotion's cloth upon their heads,",
            "Taking in trust the saint's own simple carrying-ring.",
            "Dropping self-conceit, they grew as steady as the sky—",
            "Tasting rich delight inside spontaneous, effortless stillness.",
        ],
        "poetic_hi": (
            "प्रेमियों ने सिर पर धरा सेवा-साधू-भार,\n"
            "श्रद्धा से अपना लिया संतों का सरल आधार;\n"
            "छोड़ अहं का पट हुए अटल आकाश समान—\n"
            "सहज समाधि रस पीते सामी सुख-निधान।"
        ),
        "poetic_en": (
            "Humbly they wore devotion's cloth upon a bowed head,\n"
            "Accepting with quiet trust the saint's plain path ahead.\n"
            "Dropping the veil of self, they stood as steady as the sky—\n"
            "Tasting deep delight where effortless stillness meets the eye."
        ),
        "explanation_hi": "'सुतह सिद्ध समाधि'—साधु के मार्गदर्शन को सिर पर धारण करने से अहं छूटता है और सहज समाधि मिलती है।",
        "explanation_en": "Wearing the saint's teaching with humility drops ego into spontaneous stillness.",
    },
    {
        "uid": "saami_mahabbat_be_031",
        "sloka_num": 138,
        "orig_sloka_num": 31,
        "sub_section": "Mahabbat (Be)",
        "book_page": 185,
        "pdf_page": 694,
        "variants_note": "Part 2 Mahabbat (Be) #31",
        "lines_dev": [
            "मनिहां सां महावाक, बुधी बोलिनि केतरा,",
            "समझी के सीतलु थिया, महबती मुशताक़,",
            "मारे किया जन मन जा, खयाल सभेई खाक,",
            "परचिया रहनि पाकु, सामी सुपीरिनि सां।",
        ],
        "lines_roman": [
            "manihāṁ sāṁ mahāvāka, budhī bolini ketarā,",
            "samajhī ke sītalu thiyā, mahabatī muśatāqa,",
            "māre kiyā jana mana jā, khayāla sabheī khāka,",
            "paraciyā rahani pāku, sāmī supīrini sāṁ.",
        ],
        "hi": [
            "कितने ही लोग उपनिषद के महावाक्य केवल कानों से सुनकर दोहराते रहते हैं,",
            "पर उनमें से कोई बिरले उत्कट प्रेमी ही उन्हें समझकर शीतल हुए।",
            "जिन्होंने अपने मन के सारे विकार-विचार जलाकर राख कर दिए,",
            "वे निर्मल होकर, सामी कहते हैं, अपने सुंदर प्रियतम में लीन रहते हैं।",
        ],
        "en": [
            "Many recite the grand sayings aloud after merely hearing words,",
            "Yet only eager lovers understand them and grow cool.",
            "Having turned every restless thought inside the mind to ash,",
            "Clean and reconciled, says Saami, they abide with the Beloved.",
        ],
        "poetic_hi": (
            "सुन-सुनकर महावाक्य बोलते लोग अनेक,\n"
            "समझकर शीतल हुए प्रेमी कोई एक;\n"
            "मन के सब ख्यालों को किया जिसने राख—\n"
            "सामी निर्मल हो रहे प्रीतम के संग पाक।"
        ),
        "poetic_en": (
            "Crowds repeat grand aphorisms caught softly with the ear,\n"
            "Yet only ardent lovers grasp their cool peace shining clear.\n"
            "Turning all stray fancies of the mind to silent ash—\n"
            "Spotless with the Friend they stay beyond life's noisy clash."
        ),
        "explanation_hi": "महावाक्य को रटने और मन के विचार भस्म कर उसे जीने में ज़मीन-आसमान का अंतर है।",
        "explanation_en": "Repeating great axioms differs vastly from burning thoughts to ash and living them.",
    },
    {
        "uid": "saami_mahabbat_be_032",
        "sloka_num": 139,
        "orig_sloka_num": 32,
        "sub_section": "Mahabbat (Be)",
        "book_page": 185,
        "pdf_page": 694,
        "variants_note": "fn.1 pāṇīa jā badibadā (bubbles of water); Part 2 Mahabbat (Be) #32; companion to Alif #59",
        "lines_dev": [
            "ॾीआ ॾिसी पतंग, जली जोति सरूपु थिया,",
            "सामाणा सामी चए, जल में जल तरंग,",
            "तीएं मिलिया महबूब सां, महबती मलंग,",
            "सदा अलेपु असंग, रहनि विदेही देह में।",
        ],
        "lines_roman": [
            "ɗīā ɗisī pataṁga, jalī joti sarūpu thiyā,",
            "sāmāṇā sāmī cae, jala meṁ jala taraṁga,",
            "tīeṁ miliyā mahabūba sāṁ, mahabatī malaṁga,",
            "sadā alepu asaṁga, rahani videhī deha meṁ.",
        ],
        "hi": [
            "दीपक को देखकर पतंगा जलकर स्वयं ज्योति-स्वरूप हो गया,",
            "सामी कहते हैं, जैसे पानी में उठने वाले बुलबुले और तरंगें पानी में ही समा जाते हैं,",
            "वैसे ही मस्त प्रेमी अपने प्रियतम में एकरूप हो गए—",
            "और देह में रहते हुए भी सदा निर्लेप, असंग और विदेह रहते हैं।",
        ],
        "en": [
            "Sighting the lamp, moths burn bright and turn to pure flame,",
            "Merged, says Saami, as bubbles and ripples sink back into water.",
            "So wild-hearted lovers blended straight into the Beloved—",
            "Forever spotless, unattached, and bodiless in the body.",
        ],
        "poetic_hi": (
            "दीपक को देख पतंगा जलकर हुआ ज्योति-रूप,\n"
            "सामी जल में जल-तरंग मिल बनी एक अनूप;\n"
            "त्यों प्रेमी मलंग हुए प्रीतम संग एक-भाव—\n"
            "देह बीच अलिप्त-विदेह रहें मिटा सब चाव।"
        ),
        "poetic_en": (
            "Beholding the lamp, the moth burns bright and turns to light,\n"
            "Just as bubbles melt back down inside the water's might.\n"
            "So ecstatic lovers fused directly with the Friend—\n"
            "Unstained and bodiless within the body till the end."
        ),
        "explanation_hi": "पतंगा-ज्योति और बुलबुला-जल के दोहरे बिंब द्वारा सामी अद्वैत विलय को पुनः पक्का करते हैं।",
        "explanation_en": "Pairing moth-in-flame with bubble-in-water seals the image of liberation in life.",
    },
    {
        "uid": "saami_mahabbat_be_033",
        "sloka_num": 140,
        "orig_sloka_num": 33,
        "sub_section": "Mahabbat (Be)",
        "book_page": 185,
        "pdf_page": 694,
        "variants_note": "Part 2 Mahabbat (Be) #33; closes Mahabbat chapter!",
        "lines_dev": [
            "वेदांती सभु वाक, बोलिनि बेहद बोध जा,",
            "समझी थिया सामी चए, महबती मुशताक़,",
            "चड़हिया चेतन चित ते, खयाल करी सभु खाक,",
            "परचिया रहनि पाकु, पाणु वराई पाण सां।",
        ],
        "lines_roman": [
            "vedāṁtī sabhu vāka, bolini behada bodha jā,",
            "samajhī thiyā sāmī cae, mahabatī muśatāqa,",
            "caṛhiyā cetana cita te, khayāla karī sabhu khāka,",
            "paraciyā rahani pāku, pāṇu varāī pāṇa sāṁ.",
        ],
        "hi": [
            "वेदांती जन तो असीम बोध के सभी वचन बोलते हैं,",
            "पर, सामी कहते हैं, उत्कट प्रेमी ही उन्हें सचमुच समझकर आत्मसात हुए।",
            "सारे विचारों को राख करके वे जाग्रत चित्त के शिखर पर चढ़ गए,",
            "और स्वयं को स्वयं से जोड़कर सदा निर्मल और प्रसन्न रहते हैं।",
        ],
        "en": [
            "Vedantins speak every phrase drawn from boundless insight,",
            "Yet eager lovers, says Saami, truly grasp and live the truth.",
            "Turning all thoughts to ash, they climbed awakening's peak—",
            "Staying clean and reconciled, wedded Self to Self.",
        ],
        "poetic_hi": (
            "वेदांती जन बोलें बेहद-बोध के सब वैन,\n"
            "सामी समझे बिरले प्रेमी जिन्हें मिला सच चैन;\n"
            "विचार सब राख कर चढ़े चेतना-शिखर महान—\n"
            "पाक होय खुद जुड़ रहे निज आपा संग प्रान।"
        ),
        "poetic_en": (
            "Scholars of Vedanta voice bright words of boundless knowing,\n"
            "Yet ardent lovers live the truth where quiet peace is flowing.\n"
            "Reducing thoughts to ash, they climbed awakening's pure height—\n"
            "Reconciled and spotless, wedding Self to Self in light."
        ),
        "explanation_hi": "'पाणु वराई पाण सां'—अंतिम श्लोक में वेदांत और प्रेम के संगम से आत्मा का स्वयं से परिणय दिखाया गया है।",
        "explanation_en": "Closing Mahabbat, Vedanta and longing merge as the Self joyfully weds itself.",
    },
]
