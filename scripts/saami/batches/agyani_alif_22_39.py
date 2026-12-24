#!/usr/bin/env python3
"""Batch 5.4b: Agyani (Alif) #22-39 (san_0570.pdf pp.127-132, book pp.112-117).

Visually proofed from high-resolution san_0570.pdf scans.
"""
from __future__ import annotations

CHAPTER_ID = "agyani"
CHAPTER_UID = "saami_ang_08_agyani"

CHAPTER_META_OVERRIDE = {
    "title": "अज्ञानी प्रकरण 1: अचरजु हिकु आहे, सामीअ खे हिन जीअ जो",
    "theme": "अज्ञान की नींद, बगुला-हंस विवेक और स्वप्न-राजा (भाग 1, अलिफ़ श्लोक 1–39)",
    "theme_en": "Sleep of Ignorance, Crane-and-Swan Discernment and Dream-King (Part 1, Alif #1–39)",
    "source_ref": "san_0570 Part 1, book pp. 105–117 (PDF pp. 120–132), Agyani (Alif) #1–39",
}

SLOKAS: list[dict] = [
    {
        "uid": "saami_agyani_alif_022",
        "sloka_num": 22,
        "orig_sloka_num": 22,
        "sub_section": "Agyani (Alif)",
        "book_page": 112,
        "pdf_page": 127,
        "variants_note": "fn.2 निरति = नज़र/दृष्टि; fn.3 सोधी = शुद्ध/व्यवस्थित की; shaved-head angry monks vs calm merchant",
        "lines_dev": [
            "कोड़िनि क्रोधी, सिरु मुनाई साध थिया,",
            "सीतलु रहे सिया में, बाणीअ को बोधी,",
            "जंहिं मिली साध संगत सां, सुरति निरति सोधी,",
            "वैरी विरोधी, कंहिंजो थीए कीनकी।",
        ],
        "lines_roman": [
            "koṛini krodhī, siru munāī sādha thiyā,",
            "sītalu rahe siyā meṁ, bāṇīa ko bodhī,",
            "jaṁhiṁ milī sādha saṁgata sāṁ, surati nirati sodhī,",
            "vairī virodhī, kaṁhiṁjo thīe kīnakī.",
        ],
        "hi": [
            "करोड़ों क्रोधी लोग सिर मुँड़ाकर साधु बन बैठे,",
            "जबकि कोई जाग्रत गृहस्थ-व्यापारी भीतर शांत-शीतल टिका रहता है—",
            "जिसने साधु-संगत में मिलकर अपनी सुरति और दृष्टि को शुद्ध कर लिया,",
            "वह फिर कभी किसी का वैरी या विरोधी नहीं बनता।",
        ],
        "en": [
            "Millions of short-tempered men shaved their heads to pose as saints,",
            "While some awakened merchant stays cool inside quiet stillness;",
            "Refining attention and inner sight inside holy company—",
            "He becomes no one's enemy or rival at all.",
        ],
        "poetic_hi": (
            "करोड़ों क्रोधी सिर मुँड़ा साधु बन गए,\n"
            "कोई जागा व्यापारी शीतल शांति में रह गए;\n"
            "साधु-संग में जिसने सुरति-निरति साध ली—\n"
            "वह किसी का वैरी या विरोधी कभी न रहे!"
        ),
        "poetic_en": (
            "Millions full of temper shaved their scalps and called themselves saints,\n"
            "While one awake shopkeeper stayed cool past petty complaints.\n"
            "Refining sight and focus where humble seekers meet—\n"
            "He holds no grudge or rivalry against a soul on the street."
        ),
        "explanation_hi": "'वैरी विरोधी, कंहिंजो थीए कीनकी'—साधुता का चिह्न मुँड़ा सिर नहीं, बल्कि शांत शीतलता और शत्रुता का पूर्ण अभाव है।",
        "explanation_en": "True sainthood shows never on a shaved head, but in cool poise that holds zero enmity toward anyone.",
    },
    {
        "uid": "saami_agyani_alif_023",
        "sloka_num": 23,
        "orig_sloka_num": 23,
        "sub_section": "Agyani (Alif)",
        "book_page": 112,
        "pdf_page": 127,
        "variants_note": "fn.4 भाणो वाणी = अपनी मनमानी; fn.5 अनन = बियाई बिना (non-dual)",
        "lines_dev": [
            "ॾिना सभि मॻहणु, भाणो वाणी हाल में,",
            "मनी वेठा मन में, नाना भाव मदन,",
            "कोड़िनि में को हिकड़ो, रहे अलिपु अनन,",
            "जंहिं जीतियो मनु, सामी संतन सां मिली।",
        ],
        "lines_roman": [
            "ɗinā sabhi maɠahaṇu, bhāṇo vāṇī hāla meṁ,",
            "manī veṭhā mana meṁ, nānā bhāva madana,",
            "koṛini meṁ ko hikaṛo, rahe alipu anana,",
            "jaṁhiṁ jītiyo manu, sāmī saṁtana sāṁ milī.",
        ],
        "hi": [
            "सब लोग अपनी ही मनमानी चाल के भ्रम में डूब-फँस गए,",
            "मन के भीतर नाना प्रकार की वासना और भाव पाले बैठे रहते हैं,",
            "करोड़ों में कोई एक ही द्वैत-रहित और अलिप्त रहता है—",
            "जिसने, सामी कहते हैं, संतों से मिलकर अपने मन को जीत लिया।",
        ],
        "en": [
            "Everyone plunged into distraction following self-willed whims,",
            "Nursing endless moods of craving silently inside the mind;",
            "Only one in millions stands untouched and non-dual—",
            "The one who conquered the mind, says Saami, alongside saints.",
        ],
        "poetic_hi": (
            "सब अपनी मनमानी चाल के भँवर में गिर गए,\n"
            "मन में नाना वासना-भाव पाल बैठे रह गए;\n"
            "करोड़ों में कोई एक अलिप्त-अद्वैत ठहर सका—\n"
            "सामी! संतों के संग जिसने मन को जीत लिया!"
        ),
        "poetic_en": (
            "Everyone stepped straight into fog chasing private whims,\n"
            "Packing the heart with cravings brimming to the rims.\n"
            "One soul in millions walks untouched, unsplit, and free—\n"
            "Winning over his own mind inside saints' company."
        ),
        "explanation_hi": "'अलिपु अनन'—संतों के संग मन जीत लेना ही सच्ची विजय है, जिसके बाद व्यक्ति संसार में रहकर भी अलिप्त और एकरूप रहता है।",
        "explanation_en": "Victory over the mind, learned among saints, leaves a seeker undivided even inside the crowd.",
    },
    {
        "uid": "saami_agyani_alif_024",
        "sloka_num": 24,
        "orig_sloka_num": 24,
        "sub_section": "Agyani (Alif)",
        "book_page": 112,
        "pdf_page": 127,
        "variants_note": "fn.6 ॿधी लकु = कमर कशी (girded loins); bold critique of sectarian grave/division worship",
        "lines_dev": [
            "ग़ैरत मंझि ग़रक़ु, रहनि जीअ जहान जा,",
            "पूजिनि पीर फ़क़ीर खे, रखी क़हर फ़रक़ु,",
            "आशिक़ चढ़िया अच ते, लिव सां ॿधी लकु,",
            "अंदर बाहिर हकु, सामी ॾिसनि सुपिरिनि।",
        ],
        "lines_roman": [
            "ġairata maṁjhi ġaraqu, rahani jīa jahāna jā,",
            "pūjini pīra faqīra khe, rakhī qahara pharaqu,",
            "āśiqa caṛhiyā aca te, liva sāṁ ɓadhī laku,",
            "aṁdara bāhira haku, sāmī ɗisani supirini.",
        ],
        "hi": [
            "जगत के जीव अहं-ईर्ष्या और लोक-लाज में डूबे रहते हैं,",
            "पीर-फ़क़ीरों को पूजते हुए भी मन में भारी भेदभाव और दीवारें रखते हैं,",
            "जबकि सच्चे आशिक़ लगन से कमर कसकर ऊँचे शिखर जा चढ़ते हैं—",
            "और, सामी कहते हैं, भीतर-बाहर सर्वत्र एक ही सत्य-प्रियतम को देखते हैं!",
        ],
        "en": [
            "Souls of the world drown deep in pride and jealous honor,",
            "Worshiping saints and pirs while keeping sharp walls between them;",
            "Yet lovers gird their loins in devotion and scale the heights—",
            "Seeing the one Beloved Truth, says Saami, inside and out.",
        ],
        "poetic_hi": (
            "जग के जीव ग़ैरत-ईर्ष्या में डूबे रहते हैं,\n"
            "पीर-फ़क़ीर पूजकर भी मन में भेद रखते हैं;\n"
            "आशिक़ तो लिव से कमर कस शिखर चढ़ जाते—\n"
            "सामी! भीतर-बाहर एक ही हक़-पिया को देखते!"
        ),
        "poetic_en": (
            "People drown in touchy pride across this noisy earth,\n"
            "Bowing to pirs while keeping walls dividing rank and birth.\n"
            "True lovers cinch their waists in love and climb the peak above—\n"
            "Seeing one Truth indoors and out, their own Beloved love."
        ),
        "explanation_hi": "'रखी क़हर फ़रक़ु'—कितनी प्रखर सामाजिक चोट! संतों की पूजा भी तब व्यर्थ है जब मन में भेदभाव की दीवारें खड़ी रहें।",
        "explanation_en": "Sharp honesty: honoring saints means little while sharp walls of division remain inside the heart.",
    },
    {
        "uid": "saami_agyani_alif_025",
        "sloka_num": 25,
        "orig_sloka_num": 25,
        "sub_section": "Agyani (Alif)",
        "book_page": 113,
        "pdf_page": 128,
        "variants_note": "apparatus variants: 'वाच (को)', 'विञाई (को)', 'जी आशिक़ (को)', 'परची (को)'",
        "lines_dev": [
            "दुरिजन कीन पढ़िया, सुत सुखु सरूप जो,",
            "रहनि विदिया जी वाद में, अठई पहर अड़िया,",
            "ममता मिटाई मन जी, के आशिक़ अच चढ़िया,",
            "सामी अण घड़िया, घड़िनि घाट अंदर में।",
        ],
        "lines_roman": [
            "durijana kīna paṛhiyā, suta sukhu sarūpa jo,",
            "rahani vidiyā jī vāda meṁ, aṭhaī pahara aṛiyā,",
            "mamatā miṭāī mana jī, ke āśiqa aca caṛhiyā,",
            "sāmī aṇa ghaṛiyā, ghaṛini ghāṭa aṁdara meṁ.",
        ],
        "hi": [
            "कुमति लोग स्वरूप के शुद्ध सुख का पाठ कभी नहीं पढ़ पाए,",
            "आठों पहर वे कोरी विद्या के वाद-विवाद में अड़े रहते हैं,",
            "वहीं मन की ममता मिटाकर कुछ सच्चे आशिक़ शिखर पर चढ़ गए—",
            "और, सामी कहते हैं, भीतर उस अनगढ़ असीम घाट को साध-गढ़ लेते हैं।",
        ],
        "en": [
            "Dull minds never read the lesson of true Being's pure joy,",
            "Stuck all eight watches inside wrangling over learning;",
            "Erasing clinging from the mind, bold lovers scale the height—",
            "Shaping inside themselves, says Saami, the uncarved inner ford.",
        ],
        "poetic_hi": (
            "कुबुद्धि लोग रूप के सुख को कभी न पढ़ पाए,\n"
            "आठों पहर विद्या के झगड़े में अड़े रह जाए;\n"
            "ममता मिटा कुछ आशिक़ ऊँचे शिखर चढ़ गए—\n"
            "सामी! भीतर अनगढ़ घाट उन्होंने गढ़ लिए!"
        ),
        "poetic_en": (
            "Stubborn minds skip right past the text of Being's ease,\n"
            "Trapped eight watches arguing with scholarly degrees.\n"
            "Wiping clinging clean away, lovers ascend the peak—\n"
            "Carving the uncarved inner ford no outward books can speak."
        ),
        "explanation_hi": "पोथी की विद्या में अटकना ('अड़िया') और ममता मिटाकर अनगढ़ घाट को भीतर साध लेना—ये दोनों बिल्कुल अलग यात्राएँ हैं।",
        "explanation_en": "Debating learning pins you in place; erasing possessiveness opens the uncarved path inside.",
    },
    {
        "uid": "saami_agyani_alif_026",
        "sloka_num": 26,
        "orig_sloka_num": 26,
        "sub_section": "Agyani (Alif)",
        "book_page": 113,
        "pdf_page": 128,
        "variants_note": "fn.1 सिर = बदन/शरीर; 'अंदर मों ईमानु' = pride/ego (cf. Murkha Be #5)",
        "lines_dev": [
            "ॿधो सभु जहानु, माया फासी फंद री,",
            "परचिया रहनि बंदा सां, भुलाई भॻवानु,",
            "जाॻी कॾिनि कीनकी, अंदर मों ईमानु,",
            "को सामी पुरखु सुजाणु, समुझी चढ़ियो सिर ले।",
        ],
        "lines_roman": [
            "ɓadho sabhu jahānu, māyā phāsī phaṁda rī,",
            "paraciyā rahani baṁdā sāṁ, bhulāī bhaɠavānu,",
            "jāɠī kaɗini kīnakī, aṁdara moṁ īmānu,",
            "ko sāmī purakhu sujāṇu, samujhī caṛhiyo sira le.",
        ],
        "hi": [
            "सारा जगत माया के फंदे और जाल में बँधा हुआ है,",
            "भगवान को भुलाकर लोग केवल मनुष्यों को रिझाने में लगे रहते हैं,",
            "जागकर अपने भीतर से अभिमान को बिल्कुल नहीं निकाल पाते—",
            "सामी कहते हैं, कोई सुजान पुरुष ही समझकर देह-सिर से ऊपर उठ पाता है।",
        ],
        "en": [
            "The whole world stands bound tight inside Maya's noose and snare,",
            "Forgetting God while busy pleasing mortal creatures;",
            "Never waking to draw stubborn ego out from inside—",
            "Only some wise soul understands, says Saami, and rises past the body.",
        ],
        "poetic_hi": (
            "सारा जग माया के फंदे-जाल में बँधा है,\n"
            "भगवान भुला बस बंदों को रिझाता रहता है;\n"
            "जाग अंदर से अभिमान ज़रा न निकाल सके—\n"
            "कोई सुजान सामी समझ सिर के ऊपर उठ गया!"
        ),
        "poetic_en": (
            "The entire globe stands lashed inside illusion's noose and gin,\n"
            "Forgetting God while courting praise from mortal faces thin.\n"
            "Never waking to pull ego cleanly from the chest—\n"
            "One wise soul understands and climbs above the bodily nest."
        ),
        "explanation_hi": "'परचिया रहनि बंदा सां'—लोक-दिखावे में भगवान छूट जाता है; अहं निकालते ही साधक देह की सीमा से ऊपर उठ जाता है।",
        "explanation_en": "Chasing applause from mortals easily eclipses God; lifting ego lets the wise rise beyond bodily bounds.",
    },
    {
        "uid": "saami_agyani_alif_027",
        "sloka_num": 27,
        "orig_sloka_num": 27,
        "sub_section": "Agyani (Alif)",
        "book_page": 113,
        "pdf_page": 128,
        "variants_note": "fn.2 वासतू = सचु/हक़ (Reality); facing the Witness directly",
        "lines_dev": [
            "भुलो सभु संसारु, देही मनी पाण खे,",
            "जनमे मरे ॾुख सहे, छॾे न अहंकारु,",
            "विरले कंहिं गुरमुख कयो, वासतू जो विचारु,",
            "ॾिसी साकी सारु, सन्मुख थियो सामी चए।",
        ],
        "lines_roman": [
            "bhulo sabhu saṁsāru, dehī manī pāṇa khe,",
            "janame mare ɗukha sahe, chaɗe na ahaṁkāru,",
            "virale kaṁhiṁ guramukha kayo, vāsatū jo vicāru,",
            "ɗisī sākī sāru, sanmukha thiyo sāmī cae.",
        ],
        "hi": [
            "सारा संसार स्वयं को केवल देह मानकर भटक गया है,",
            "जन्म-मरण के दुख सहता है फिर भी अहंकार नहीं छोड़ता,",
            "किसी विरले गुरमुख ने ही वास्तविक सत्य तत्त्व का विचार किया—",
            "और, सामी कहते हैं, साक्षी-सार को देखकर वह प्रभु के सन्मुख हो गया।",
        ],
        "en": [
            "The whole world lost its way taking the body for its Self,",
            "Suffering birth and death yet refusing to drop ego;",
            "Only some rare Gurmukh inquired into actual Reality—",
            "Seeing the Witness-essence, says Saami, he stood face to face.",
        ],
        "poetic_hi": (
            "सारा जग खुद को देह मान भटक गया,\n"
            "जनमे-मरे दुख सहे, अहंकार न तज गया;\n"
            "किसी विरले गुरमुख ने सच तत्त्व विचारा—\n"
            "साक्षी-सार देख सामी सन्मुख हो गया!"
        ),
        "poetic_en": (
            "The whole crowd wandered off mistaking flesh for true identity,\n"
            "Enduring birth and dying while refusing pride to flee.\n"
            "One rare Gurmukh inquired straight into Reality's face—\n"
            "Seeing the silent Witness, standing present in grace."
        ),
        "explanation_hi": "जब तक देह-अहंकार है, तब तक दुख के बाद भी जिद नहीं छूटती; एक बार 'वासतू' (सत्य) का विचार हो जाए तो साक्षी सन्मुख आ जाता है।",
        "explanation_en": "Pain alone never breaks body-ego; direct inquiry into Reality turns the Gurmukh face to face with the Witness.",
    },
    {
        "uid": "saami_agyani_alif_028",
        "sloka_num": 28,
        "orig_sloka_num": 28,
        "sub_section": "Agyani (Alif)",
        "book_page": 114,
        "pdf_page": 129,
        "variants_note": "fn.1 पोंदू = मूरख; fn.2 भटकनि = रलनि; steady Mount Meru simile",
        "lines_dev": [
            "सुपने में सामी चए, पोंदू भटकनि बर बर,",
            "सचु सुञाणनि कीनकी, ऊंधा मंझि अंधर,",
            "के गुरमुख संत सुमेर, इसथित थिया आराम में।",
        ],
        "lines_roman": [
            "supane meṁ sāmī cae, poṁdū bhaṭakani bara bara,",
            "sacu suñāṇani kīnakī, ūṁdhā maṁjhi aṁdhara,",
            "ke guramukha saṁta sumera, isathita thiyā ārāma meṁ.",
        ],
        "hi": [
            "सामी कहते हैं, सपने की भाँति मूर्ख लोग दर-दर और जंगल-बियाबान में भटकते हैं,",
            "अँधेरे में उलटे लटके हुए वे सत्य को बिल्कुल नहीं पहचानते,",
            "जबकि कुछ गुरमुख संत सुमेरु पर्वत की भाँति परम शांति-आराम में अचल टिके हैं।",
        ],
        "en": [
            "Like dreamers, says Saami, fools wander door to door through wilds,",
            "Hanging upside down in darkness, never recognizing Truth;",
            "Meanwhile Gurmukh saints stand steady like Mount Meru in calm rest.",
        ],
        "poetic_hi": (
            "सपने में सामी मूर्ख दर-दर भटकते हैं,\n"
            "अँधेरे में उलटे पड़े सच को न चीन्हते हैं;\n"
            "गुरमुख संत तो सुमेरु पर्वत जैसे—\n"
            "सहज विश्राम में अचल ठहरते हैं!"
        ),
        "poetic_en": (
            "Like sleepers lost in dreams, fools ramble door to door,\n"
            "Inverted in the dark, missing Truth upon the floor.\n"
            "Yet Gurmukh saints remain like golden Meru's peak—\n"
            "Unhurried, steady, resting calm beyond what restless seek."
        ),
        "explanation_hi": "'संत सुमेर'—भटकते मन के ठीक उलट संत का चित्त सुमेरु पर्वत की तरह शांत और अडिग विश्राम में रहता है।",
        "explanation_en": "Beside frantic dream-wanderers, the Gurmukh sits unshaken like Mount Meru in pure rest.",
    },
    {
        "uid": "saami_agyani_alif_029",
        "sloka_num": 29,
        "orig_sloka_num": 29,
        "sub_section": "Agyani (Alif)",
        "book_page": 114,
        "pdf_page": 129,
        "variants_note": "ICONIC crane vs swan sloka! fn.3 बगलो = heron staring solely for fish; fn.4 हंस = swan eating pearls at Mansarovar",
        "lines_dev": [
            "बगलो रीस करे, हंसनि सां हिसाब री,",
            "हो निरमलु कोनु पुरी, हो कपटु धियानु धरे,",
            "हो मोती खाए मानसरोवर, हो मच्छी कारण मरे,",
            "सामी साख पुरी, मरमु विचारे मन में।",
        ],
        "lines_roman": [
            "bagalo rīsa kare, haṁsani sāṁ hisāba rī,",
            "ho niramalu konu purī, ho kapaṭu dhiyānu dhare,",
            "ho motī khāe mānasarovara, ho macchī kāraṇa mare,",
            "sāmī sākha purī, maramu vicāre mana meṁ.",
        ],
        "hi": [
            "बगुला बिना समझ-हिसाब के हंसों की नक़ल करने चलता है—",
            "हंस तो पवित्र सरोवर में निर्मल रहता है, पर बगुला कपट का झूठा ध्यान लगाता है,",
            "हंस मानसरोवर में मोती चुनता है, जबकि बगुला मछली के लालच में मरता है!",
            "सामी कहते हैं, सच्ची साखी भरकर अपने मन में इस मर्म पर विचार करो।",
        ],
        "en": [
            "The heron tries to copy swans without weighing the difference:",
            "One dwells spotless in pure waters; the other fakes sly meditation;",
            "One dines on pearls at Mansarovar; the other dies hunting fish!",
            "Testifying truly, says Saami, ponder this secret inside your heart.",
        ],
        "poetic_hi": (
            "बगुला बिन समझ हंस की नक़ल करे जाए—\n"
            "वह तो निर्मल जल में रहे, यह कपट-ध्यान लगाए;\n"
            "वह मानसरोवर मोती खाए, यह मछली कारण मरे—\n"
            "सामी! साखी समझ मन भीतर यह मर्म विचारे!"
        ),
        "poetic_en": (
            "The heron apes the snow-white swan without a trace of measure:\n"
            "One swims clear in spotless lakes; one stages prayer for treasure.\n"
            "One feeds on Mansarovar pearls; one kills for darting fish—\n"
            "Weigh this witness in your mind, says Saami, past all wish."
        ),
        "explanation_hi": "भक्ति-परंपरा की कालजयी बगुला-हंस उपमा! बाह्य आसन एक सा लग सकता है, पर भीतर की दृष्टि—मोती की है या मछली की—सब भेद खोल देती है।",
        "explanation_en": "A classic Bhakti parable: identical posture hides opposite hungers—pearls of truth versus darting fish of gain.",
    },
    {
        "uid": "saami_agyani_alif_030",
        "sloka_num": 30,
        "orig_sloka_num": 30,
        "sub_section": "Agyani (Alif)",
        "book_page": 114,
        "pdf_page": 129,
        "variants_note": "vivid mirror-palace dog image ('कुतो काच मंदर में') — barking at own reflections",
        "lines_dev": [
            "बिना समुझ झुकी, तो कुतो काच मंदर में,",
            "बालकु बुधि वराई, भुली भउ रखे,",
            "ॻियानी पाणु लखे, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "binā samujha jhukī, to kuto kāca maṁdara meṁ,",
            "bālaku budhi varāī, bhulī bhau rakhe,",
            "ɠiyānī pāṇu lakhe, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "बिना समझ के वह शीशमहल (काँच-मंदिर) में घुसे कुत्ते जैसा भूँकता-थकता है,",
            "बालबुद्धि से भ्रमित होकर वह अपनी ही छवियों से डरता रहता है,",
            "सामी कहते हैं, ज्ञानी जब स्वयं को पहचान लेता है तो तुरंत सुखी हो जाता है।",
        ],
        "en": [
            "Without insight he wears himself out like a dog inside a mirror-palace,",
            "Turning childishly away, frightened by his own reflections;",
            "The moment the wise one sees himself, says Saami, peace arrives.",
        ],
        "poetic_hi": (
            "बिन समझ काँच-मंदिर में कुत्ते सा भूँक-थके,\n"
            "बालबुद्धि भरमाए अपनी ही छवि से डरे;\n"
            "ज्ञानी जब खुद को देख पहचान ले सामी—\n"
            "तो पल भर में भीतर सुखी हो जाए!"
        ),
        "poetic_en": (
            "Blindly he exhausts himself like a hound in a hall of glass,\n"
            "Barking wild with childish dread at mirrors as they pass.\n"
            "Once the knowing soul sees himself plainly standing there—\n"
            "Instant happiness, says Saami, fills the quiet air."
        ),
        "explanation_hi": "'काच मंदर में कुतो'—संसार के सारे झगड़े अक्सर शीशमहल में अपने ही प्रतिबिंबों पर भौंकने जैसे व्यर्थ होते हैं!",
        "explanation_en": "Most worldly battles vanish once you realize you were barking at your own reflection inside a hall of mirrors.",
    },
    {
        "uid": "saami_agyani_alif_031",
        "sloka_num": 31,
        "orig_sloka_num": 31,
        "sub_section": "Agyani (Alif)",
        "book_page": 115,
        "pdf_page": 130,
        "variants_note": "opening echoes #8; searching all ten directions vs Guru untying the knot",
        "lines_dev": [
            "अण हूंदी बोली, विझो जीअ भरम में,",
            "ॿनी ॾई पाण खे, दह दिसनि फोली,",
            "तिंहिंखे ॾिसी कीनकी, जो ॿुधे ऐं बोले,",
            "सतिगुरु ॻंढि खोले, त सुखी थिए सामी चए।",
        ],
        "lines_roman": [
            "aṇa hūṁdī bolī, vijho jīa bharama meṁ,",
            "ɓanī ɗaī pāṇa khe, daha disani pholī,",
            "tiṁhiṁkhe ɗisī kīnakī, jo ɓudhe aiṁ bole,",
            "satiguru ɠaṁḍhi khole, ta sukhī thie sāmī cae.",
        ],
        "hi": [
            "असत् बातों से तूने इस जीव को भ्रम में डाल दिया,",
            "स्वयं को बाँधकर तू दसों दिशाओं में खोजता फिरता है,",
            "पर उसे बिल्कुल नहीं देख पाता जो तेरे भीतर से सुनता और बोलता है—",
            "सामी कहते हैं, जब सतगुरु यह गाँठ खोल देते हैं तभी सच्चा सुख मिलता है।",
        ],
        "en": [
            "With unreal words you dropped the soul straight into doubt,",
            "Tying yourself fast while hunting across all ten directions;",
            "Never noticing the One who listens and speaks within you—",
            "Once the Guru unties the knot, says Saami, true peace comes.",
        ],
        "poetic_hi": (
            "अनहोनी बातों से जीव भरम में डाल दिया,\n"
            "खुद को बाँध दसों दिशाओं में ढूंढ़ा किया;\n"
            "जो भीतर सुने और बोले उसे न देखे—\n"
            "सतगुरु गाँठ खोलें सामी तभी सुख मिला!"
        ),
        "poetic_en": (
            "Unreal chatter tossed the soul right into tangled doubt,\n"
            "Lashed in chains while scouring all ten points round about.\n"
            "Missing the silent One who hears and speaks inside your throat—\n"
            "The Guru loosens one tight knot, and peace sets you afloat."
        ),
        "explanation_hi": "'जो ॿुधे ऐं बोले'—तुम जिसे बाहर दस दिशाओं में ढूँढ़ रहे हो, वही तुम्हारी साँस बनकर अभी सुन और बोल रहा है।",
        "explanation_en": "The One sought across ten directions is already the listener behind every sound you hear.",
    },
    {
        "uid": "saami_agyani_alif_032",
        "sloka_num": 32,
        "orig_sloka_num": 32,
        "sub_section": "Agyani (Alif)",
        "book_page": 115,
        "pdf_page": 130,
        "variants_note": "fn.1 वड़ाहजी = folded/wrapped right indoors; fn.2 नफ़ो = treasure/gain right at home",
        "lines_dev": [
            "कलपित मनों जीअ, वञी पियो विसतार में,",
            "भरम मंझि भुली करी, दह दिस फोली पीअ,",
            "तप, तीरथ, साधन करे, सहे गरमी सीअ,",
            "घर में वलंदजी विई, सो सामी ॾिसी कीनकी।",
        ],
        "lines_roman": [
            "kalapita manoṁ jīa, vañī piyo visatāra meṁ,",
            "bharama maṁjhi bhulī karī, daha disa pholī pīa,",
            "tapa, tīratha, sādhana kare, sahe garamī sīa,",
            "ghara meṁ valaṁdajī viī, so sāmī ɗisī kīnakī.",
        ],
        "hi": [
            "मन की कल्पना से यह जीव बाहर के फैलाव में जा गिरा,",
            "भ्रम में भटककर यह दसों दिशाओं में प्रियतम को ढूँढ़ता फिरता है,",
            "तप, तीर्थ और साधन करते हुए गरमी और सरदी सहता रहता है—",
            "पर जो पूँजी घर में ही रखी-बँधी है, उसे सामी कहते हैं, वह देखता ही नहीं!",
        ],
        "en": [
            "From mental fancy the soul wandered out into vast clutter,",
            "Hunting the Beloved blind across all ten directions;",
            "Enduring heat and winter through penance, pilgrimage, and drills—",
            "Never noticing, says Saami, what sits wrapped inside the house!",
        ],
        "poetic_hi": (
            "मन की कल्पना से जीव विस्तार में खो गया,\n"
            "भरम में भटक दसों दिशा पिया ढूँढ़ने गया;\n"
            "तप-तीरथ-साधन कर धूप-जाड़ा सहता रहा—\n"
            "जो घर में ही सिमटा सामी उसे न देख पाया!"
        ),
        "poetic_en": (
            "Out of a single fancy, the soul wandered far and wide,\n"
            "Searching all ten compass points to find who lives inside.\n"
            "Freezing and roasting at every shrine along the weary bend—\n"
            "Blind to the jewel tucked home indoors waiting for the end."
        ),
        "explanation_hi": "'घर में वलंदजी विई'—गर्मी-सर्दी सहकर तीर्थ छानने के बाद पता चलता है कि अमूल्य लाभ तो घर की ही पोटली में सुरक्षित था।",
        "explanation_en": "After enduring heat and frost across distant shrines, the treasure turns out to be tucked neatly at home.",
    },
    {
        "uid": "saami_agyani_alif_033",
        "sloka_num": 33,
        "orig_sloka_num": 33,
        "sub_section": "Agyani (Alif)",
        "book_page": 115,
        "pdf_page": 130,
        "variants_note": "fn.3 पिंगु = संकटो/लंगड़ो (cripple); fn.4 बुझे = समझे; delusion cripples movement",
        "lines_dev": [
            "भरम पिंगु पारे, हले चले कीनकी,",
            "ॾंगी जंहिं ॾंदन री, सामी वस सारे,",
            "विरलो विचारे, को बचे गुरु ॻियात सां।",
        ],
        "lines_roman": [
            "bharama piṁgu pāre, hale cale kīnakī,",
            "ɗaṁgī jaṁhiṁ ɗaṁdana rī, sāmī vasa sāre,",
            "viralo vicāre, ko bace guru ɠiyāta sāṁ.",
        ],
        "hi": [
            "भ्रम मनुष्य को पंगु बना देता है कि वह आगे चल-फिर नहीं सकता,",
            "दाँतों और सहारे की लाठी के बिना, सामी कहते हैं, वह विवश होकर दिन बिताता है,",
            "कोई विरला ही विचारकर सतगुरु के ज्ञान से इस पंगुता से बच पाता है।",
        ],
        "en": [
            "Delusion leaves the soul crippled, unable to step ahead,",
            "Helpless without teeth or walking-stick, says Saami, wasting its strength;",
            "Only some rare inquirer escapes through the Guru's knowledge.",
        ],
        "poetic_hi": (
            "भरम पंगु कर देता, आगे चल न पाए,\n"
            "बिन दाँत और लाठी सामी बेबस रह जाए;\n"
            "कोई विरला ही विचार कर बच पाता है—\n"
            "जो गुरु के ज्ञान का सच्चा सहारा पाए!"
        ),
        "poetic_en": (
            "Doubt turns the walker lame, stalled flat along the road,\n"
            "Helpless with no staff or bite beneath an empty load.\n"
            "Only one rare thinker breaks cleanly off the shelf—\n"
            "Saved through the Guru's clarity revealing the true Self."
        ),
        "explanation_hi": "'भरम पिंगु'—अज्ञान का सबसे बड़ा असर भय नहीं, पंगुता है; गुरु का ज्ञान व्यक्ति को फिर से अपने पाँव पर खड़ा कर देता है।",
        "explanation_en": "Doubt paralyzes action; the Guru's clarity hands back both strength and direction.",
    },
    {
        "uid": "saami_agyani_alif_034",
        "sloka_num": 34,
        "orig_sloka_num": 34,
        "sub_section": "Agyani (Alif)",
        "book_page": 116,
        "pdf_page": 131,
        "variants_note": "vivid image of delusion's blow & darkening the heart with base petty craving",
        "lines_dev": [
            "भरम जी भारी, चोट लॻी हिन जीअ खे,",
            "चाह रखियाईं चित में, छहड़ी चमारी,",
            "कियसि तंहिं कलपित सां, सामी दिल कारी,",
            "बेहद जी बारी, बोरे वेठो पाणहीं।",
        ],
        "lines_roman": [
            "bharama jī bhārī, coṭa laɠī hina jīa khe,",
            "cāha rakhiyāīṁ cita meṁ, chahaṛī camārī,",
            "kiyasi taṁhiṁ kalapita sāṁ, sāmī dila kārī,",
            "behada jī bārī, bore veṭho pāṇahīṁ.",
        ],
        "hi": [
            "भ्रम की बड़ी भारी चोट इस जीव को आ लगी है,",
            "उसने अपने चित्त में ओछी और तुच्छ लालसा पाल रखी है,",
            "उस कल्पना के कारण, सामी कहते हैं, उसने अपना दिल काला कर लिया—",
            "और अपने ही हाथों असीम के द्वार (खिड़की) को डुबो दिया!",
        ],
        "en": [
            "A heavy blow of delusion struck straight into this soul,",
            "Keeping coarse, petty desires tucked deep inside the mind;",
            "Through that fancy, says Saami, he blackened his own heart—",
            "And drowned his very own window onto the Infinite.",
        ],
        "poetic_hi": (
            "भरम की भारी चोट इस जीव को लग गई,\n"
            "चित्त में ओछी चाह इसने पाल ली;\n"
            "उस कल्पना से सामी दिल काला कर बैठा—\n"
            "बेहद की खिड़की खुद ही डुबो बैठा!"
        ),
        "poetic_en": (
            "Illusion swung a heavy club directly at this breast,\n"
            "Leaving petty cravings squatting in the quiet nest.\n"
            "Those fancies smoked the heart with soot, says Saami, dark and low—\n"
            "Sinking his own window on the Boundless down below."
        ),
        "explanation_hi": "'बेहद जी बारी'—असीम को देखने वाली खिड़की कहीं बाहर से बंद नहीं हुई; तुच्छ लालसा की कालिख ने उसे ढक रखा है।",
        "explanation_en": "No external lock sealed the window to the Boundless; petty desires clouded the glass from within.",
    },
    {
        "uid": "saami_agyani_alif_035",
        "sloka_num": 35,
        "orig_sloka_num": 35,
        "sub_section": "Agyani (Alif)",
        "book_page": 116,
        "pdf_page": 131,
        "variants_note": "classic Advaita barren-woman's-son paradox! fn.1 संदिया = बाँझ का बेटा; fn.2 अकारु = सूरत; fn.3 रइनि = रात",
        "lines_dev": [
            "अजाइबु असरारु, ग़ैबी ॾिठो ॻियात सां,",
            "अविद्या थी आशिक़ थियो, सामी संदिय जो बारु,",
            "जंहिंजो रूपु न रंगु को, नको अंगु आकारु,",
            "सुपने में संसारु, वचे मचे नितु रइनि में।",
        ],
        "lines_roman": [
            "ajāibu asarāru, ġaibī ɗiṭho ɠiyāta sāṁ,",
            "avidyā thī āśiqa thiyo, sāmī saṁdiya jo bāru,",
            "jaṁhiṁjo rūpu na raṁgu ko, nako aṁgu ākāru,",
            "supane meṁ saṁsāru, vace mace nitu raini meṁ.",
        ],
        "hi": [
            "ज्ञान से एक अद्भुत और अनोखा अदृश्य रहस्य दिखाई पड़ा—",
            "कि अविद्या में पड़कर मानो बाँझ का बेटा आशिक़ बन बैठा है,",
            "जिसका न कोई रूप है, न रंग है, न अंग है और न आकार है!",
            "सामी कहते हैं, यह संसार रात के सपने की तरह नित्य उठता और नाचता रहता है।",
        ],
        "en": [
            "A marvelous hidden riddle opened up to clear knowing:",
            "Caught in ignorance, a barren woman's son fell in love—",
            "One who has no form, no hue, no limb, and no shape at all!",
            "Like a nightly dream, says Saami, this world plays on every night.",
        ],
        "poetic_hi": (
            "ज्ञान से अनोखा गुप्त रहस्य दिख गया—\n"
            "अविद्या में बाँझ का बेटा आशिक़ बन गया!\n"
            "न रूप है न रंग, न अंग न आकार जिसका—\n"
            "सपने सा जग रात-भर यूँ ही नाचता रहा!"
        ),
        "poetic_en": (
            "True knowing unveiled a puzzle rare and wondrous to behold:\n"
            "A barren woman's son in ignorance turned lover bold!\n"
            "Without a shape, without a tint, no limb or boundary—\n"
            "This whole dream-world performs its dance each night across the sea."
        ),
        "explanation_hi": "वेदांत का प्रसिद्ध 'वंध्यापुत्र' दृष्टांत! जब हम जागकर खोजते हैं तो बंधा हुआ जीव और उसका सारा संसार वैसा ही असंभव दिखता है जैसे बाँझ का बेटा।",
        "explanation_en": "Advaita's iconic barren-woman's-son paradox: in clear light, the imagined sufferer proves as unreal as a dream-tale.",
    },
    {
        "uid": "saami_agyani_alif_036",
        "sloka_num": 36,
        "orig_sloka_num": 36,
        "sub_section": "Agyani (Alif)",
        "book_page": 116,
        "pdf_page": 131,
        "variants_note": "ICONIC dream-pauper-king sloka! Mirrors Advaita waking-dream critique",
        "lines_dev": [
            "सुपने मंझि कंगालु, राजा थियो हिक देस जो,",
            "हाथी, घोड़ा, पालकियूं, मेड़ियाईं सभु मालु,",
            "दर ते बैठा कीतरा, सामी कनि सुआलु,",
            "जाॻी इहो हवालु, पिनंदो वते पाणहीं।",
        ],
        "lines_roman": [
            "supane maṁjhi kaṁgālu, rājā thiyo hika desa jo,",
            "hāthī, ghoṛā, pālakiyūṁ, meṛiyāīṁ sabhu mālu,",
            "dara te baiṭhā kītarā, sāmī kani suālu,",
            "jāɠī iho havālu, pinaṁdo vate pāṇahīṁ.",
        ],
        "hi": [
            "सपने के भीतर एक कंगाल आदमी किसी देश का राजा बन गया,",
            "हाथी, घोड़े, पालकियाँ—उसने सारा राजसी माल-ख़ज़ाना बटोर लिया,",
            "उसके द्वार पर कितने ही याचक बैठकर, सामी कहते हैं, भीख माँगने लगे—",
            "पर जागने पर उसका यह हाल हुआ कि वह स्वयं फिर भीख माँगता घूमने लगा!",
        ],
        "en": [
            "Inside a dream, a penniless beggar became king of a realm,",
            "Amassing elephants, horses, palanquins, and every treasure;",
            "Scores of needy petitioners knelt begging at his gate, says Saami—",
            "Yet when he woke, what a turn: he was back out begging himself!",
        ],
        "poetic_hi": (
            "सपने में एक कंगाल देश का राजा बन गया,\n"
            "हाथी-घोड़े-पालकी सारा ख़ज़ाना जोड़ लिया;\n"
            "दरवाज़े पर कितने याचक माँगने बैठ गए—\n"
            "पर जागकर सामी वह खुद ही भीख माँगने लगा!"
        ),
        "poetic_en": (
            "A pauper dreamed he ruled a land wearing a golden crown,\n"
            "Stacking elephants, steeds, and litters all across the town.\n"
            "Dozens knelt beside his porch pleading for a bite—\n"
            "Then waking broke: he held a bowl begging in broad light!"
        ),
        "explanation_hi": "सपने के राजा की तरह ही अहंकार के हाथी-घोड़े जागते ही हवा हो जाते हैं; अज्ञान की नींद में सारी बादशाहत काल्पनिक है।",
        "explanation_en": "Every elephant and throne stacked by ego dissolves at dawn just like the beggar-king's dream.",
    },
    {
        "uid": "saami_agyani_alif_037",
        "sloka_num": 37,
        "orig_sloka_num": 37,
        "sub_section": "Agyani (Alif)",
        "book_page": 117,
        "pdf_page": 132,
        "variants_note": "fn.1 सल = तंग/pierce; fn.2 विखिया = ज़हर; apparatus notes: 'सती जन (गिया, गर)'",
        "lines_dev": [
            "कूड़े कों पासो, सामी सची जन कियो,",
            "हुंके सिक सलू किया, हुंके मुहबत न मासो,",
            "हो परचो रहे पधिर, हुंजो विखिया मंझि वासो,",
            "तिंहिंखे दिलासो, ॾेई पाणु कढी वियो।",
        ],
        "lines_roman": [
            "kūṛe koṁ pāso, sāmī sacī jana kiyo,",
            "huṁke sika salū kiyā, huṁke muhabata na māso,",
            "ho paraco rahe padhira, huṁjo vikhiyā maṁjhi vāso,",
            "tiṁhiṁkhe dilāso, ɗeī pāṇu kaḍhī viyo.",
        ],
        "hi": [
            "सामी कहते हैं, सच्चे जन ने झूठ से किनारा कर लिया,",
            "एक को सच्ची लगन ने बींध दिया, दूसरे में रत्ती भर प्रेम नहीं,",
            "यह तो खुले आनंद में मगन रहता है, उसका वास विष के बीच है—",
            "सतगुरु ने दिलासा देकर स्वयं उसे बाहर निकाल लिया।",
        ],
        "en": [
            "The true seeker stepped cleanly aside from falsehood, says Saami,",
            "Longing pierced one deep; the other holds not an ounce of love;",
            "One dwells openly glad; the other lives steeped in poison—",
            "Offering comfort, the Guide Himself drew him out safe.",
        ],
        "poetic_hi": (
            "सच्चे जन ने सामी झूठ से किनारा कर लिया,\n"
            "एक को सिक ने छेदा, दूजे में मासा प्रेम नहीं;\n"
            "यह खुले आनंद में बसा, वह ज़हर में जीता रहे—\n"
            "सतगुरु ने दिलासा दे खुद उसे पार उतारा!"
        ),
        "poetic_en": (
            "True hearts stepped cleanly away from deceit, says Saami,\n"
            "Pierced by deep longing—while others lack one ounce of love.\n"
            "One walks in open gladness; one camps in poison's tide—\n"
            "Reaching out with solace, the Master draws him inside."
        ),
        "explanation_hi": "जहाँ 'सिक' (तड़प) है वहाँ परमात्मा स्वयं दिलासा देकर बाहर निकाल लेते हैं; जहाँ रत्ती भर प्रेम नहीं, वहाँ विष का वास बना रहता है।",
        "explanation_en": "Where even a single spark of real longing burns, grace itself steps in to lift the seeker out of poison.",
    },
    {
        "uid": "saami_agyani_alif_038",
        "sloka_num": 38,
        "orig_sloka_num": 38,
        "sub_section": "Agyani (Alif)",
        "book_page": 117,
        "pdf_page": 132,
        "variants_note": "untying the knot upon meeting true Being ('लथे ॻंढि खुले')",
        "lines_dev": [
            "नाहक़ु जीउ रुले, तो करमिनि जी कलपित में,",
            "बिना भॻति भॻवान जी, भरमु कीन भुले,",
            "लथे ॻंढि खुले, जॾीं सामी मिली सरूप सां।",
        ],
        "lines_roman": [
            "nāhaqu jīu rule, to karamini jī kalapita meṁ,",
            "binā bhaɠati bhaɠavāna jī, bharamu kīna bhule,",
            "lathe ɠaṁḍhi khule, jaɗīṁ sāmī milī sarūpa sāṁ.",
        ],
        "hi": [
            "बेवजह ही यह जीव कर्मों की कल्पना में भटकता रहता है,",
            "भगवान की सच्ची भक्ति के बिना भ्रम कभी पीछा नहीं छोड़ता,",
            "सामी कहते हैं, वह गाँठ तभी खुलकर गिरती है जब जीव अपने निज स्वरूप से मिल जाता है।",
        ],
        "en": [
            "For nothing at all this soul roams lost in karma's fantasy,",
            "Without devotion to God, illusion never forgets its grip;",
            "The knot falls open, says Saami, the hour you unite with true Being.",
        ],
        "poetic_hi": (
            "नाहक जीव कर्मों की कल्पना में रुलता है,\n"
            "बिन प्रभु-भक्ति भरम कभी नहीं टलता है;\n"
            "गाँठ तभी खुलकर गिरेगी सामी—\n"
            "जब निज स्वरूप से सच्चा मिलन हो जाएगा!"
        ),
        "poetic_en": (
            "Needlessly the soul drifts lost in karmic dreams all day,\n"
            "Without devotion to the Lord, illusion will not stay away.\n"
            "Only one hour unties the knot cleanly past relief—\n"
            "Uniting with your own true Form, ending every grief."
        ),
        "explanation_hi": "कर्मकांड के जाल से केवल भक्ति और स्वरूप-मिलन ही बाहर लाता है—तभी हृदय की पुरानी गाँठ सहज खुलती है।",
        "explanation_en": "Karma-tangles never unwind themselves; devotion and union with true Being drop the knot effortlessly.",
    },
    {
        "uid": "saami_agyani_alif_039",
        "sloka_num": 39,
        "orig_sloka_num": 39,
        "sub_section": "Agyani (Alif)",
        "book_page": 117,
        "pdf_page": 132,
        "variants_note": "losing the special treasure ('ख़ासु ख़ज़ानो') despite knowledge's lamp shining indoors",
        "lines_dev": [
            "भुली हिन बंदे, ख़ासु ख़ज़ानो गुमु कियो,",
            "कठी वधाईं पाण खे, धके मंझि धंधे,",
            "ॾियो बारी ॻियान जो, ॾिठो कीन अंधे,",
            "परी पाणु कंधिनि, का सहायता सामी चए।",
        ],
        "lines_roman": [
            "bhulī hina baṁde, khāsu khazāno gumu kiyo,",
            "kaṭhī vadhāīṁ pāṇa khe, dhake maṁjhi dhaṁdhe,",
            "ɗiyo bārī ɠiyāna jo, ɗiṭho kīna aṁdhe,",
            "parī pāṇu kaṁdhini, kā sahāyatā sāmī cae.",
        ],
        "hi": [
            "भूलकर इस बंदे ने अपना सबसे ख़ास ख़ज़ाना खो दिया,",
            "अपने आप को धकेलकर यह व्यर्थ धंधों में और उलझ गया,",
            "ज्ञान का दीपक जल रहा था पर अंधे ने उसकी ओर देखा भी नहीं—",
            "सामी कहते हैं, जब खुद ही खाई-कगार में गिर पड़े तो भला कौन सहायता करेगा?",
        ],
        "en": [
            "Through forgetfulness this servant lost his finest treasure,",
            "Shoving himself deeper into weary errands and noise;",
            "Even with wisdom's lamp lit bright, the blind never glanced—",
            "When he drops into a pit himself, says Saami, who can rescue him?",
        ],
        "poetic_hi": (
            "इस बंदे ने भूलकर ख़ास ख़ज़ाना खो दिया,\n"
            "खुद ही धकेल धंधों के बीच बढ़ा लिया;\n"
            "ज्ञान का दीया जल रहा पर अंधा देख न सका—\n"
            "जब खुद गिरे कगार में तो सामी कौन बचाएगा!"
        ),
        "poetic_en": (
            "This servant slipped into forgetfulness and lost his royal chest,\n"
            "Pushing himself harder inside business with no rest.\n"
            "Wisdom's bright lamp burned overhead—he never turned his eye;\n"
            "Who lifts a man who leaps by choice off the edge to cry?"
        ),
        "explanation_hi": "'ख़ासु ख़ज़ानो गुमु कियो'—मनुष्य ने सबसे बड़ा नुक़सान बाहर किसी चोर से नहीं, बल्कि धंधों के धक्के में अपने ख़ास ख़ज़ाने को भूलकर उठाया है।",
        "explanation_en": "No thief stole our finest treasure—we mislaid it in the rush of errands right beside the lit lamp.",
    },
]
