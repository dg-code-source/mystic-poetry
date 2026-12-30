# -*- coding: utf-8 -*-
"""Fresh authored Hindi/English content for Ramaini batch A (Step 3.6).

The verse lines themselves are never stored here; they come verbatim from the
pinned raw extraction ``data/kabir/canonical/raw/granthavali_ramainis.json``.
This module supplies only newly authored metadata, glosses, line-aligned
translations, and commentary for the three works of batch A:

* Granth Bavani (35 lines)
* Satpadi Ramaini (94 lines)
* Badi Ashtapadi Ramaini (127 lines)

Legacy cumulative Ramaini content in ``kabir_data.json`` is not migrated.
"""

from __future__ import annotations

from scripts.kabir.canonical import ramaini_content_badi_p1 as _BADI_P1
from scripts.kabir.canonical import ramaini_content_badi_p2 as _BADI_P2
from scripts.kabir.canonical import ramaini_content_badi_p3 as _BADI_P3
from scripts.kabir.canonical import ramaini_content_satpadi as _SATPADI

AUTHORED_WORKS = {
    "granth_bavani": {
        "title": "रमैणी 2: ग्रंथ बावनी",
        "theme": "बावन अक्षरों के माध्यम से सृष्टि-क्रम, भय और अक्षरातीत परम तत्व की खोज",
        "theme_en": (
            "The Fifty-Two Letters as Creation's Pattern, the Conquest of "
            "Fear, and the Search for the Letter-Transcending Reality"
        ),
        "tags": [
            "Sant Kabir",
            "Nirguna Bhakti",
            "Ramaini",
            "Kabir Granthavali",
            "Metaphysics",
        ],
        "commentary": (
            "### रमैणी 2: ग्रंथ बावनी — दार्शनिक मीमांसा\n\n"
            "‘ग्रंथ बावनी’ कबीर की उस मौलिक भाषा-दर्शन को प्रस्तुत करती है "
            "जिसमें बावन अक्षर ब्रह्मांड के व्याकरण बन जाते हैं। प्रारंभिक दो "
            "पंक्तियाँ स्पष्ट करती हैं कि सारा लौकिक विस्तार बावन अक्षरों में "
            "समाया है, किंतु अंतिम सत्य इन अक्षरों से परे है—अक्षर नष्ट होते हैं, "
            "पर अक्षरातीत तत्त्व नहीं। इसके बाद रमैणी वर्णमाला के क्रम में एक "
            "आध्यात्मिक यात्रा रचती है: ड, ढ, ण, त, थ, द, ध, न, प, फ, ब, भ, म "
            "जैसे वर्ण प्रतीक बनकर भय, खोज, स्मरण, इंद्रिय-निग्रह, द्वैत और "
            "मन की गहराई को उजागर करते हैं।\n\n"
            "भय-वर्ण में कबीर का सूत्र स्मरणीय है: जो भय से डरता है, भय उससे "
            "चिपकता है; जो निर्भय होता है, भय स्वयं भाग जाता है। दसवें द्वार "
            "की कुंजी और ऊपर-नीचे के मध्य बसेरा शरीर-प्रतीकों के माध्यम से "
            "आंतरिक द्वार-दर्शन की ओर संकेत करते हैं। अंत में म-वर्ण पर आकर "
            "रमैणी मन को केंद्र बनाती है: कार्य मन से है, मूल को पकड़ने पर मन "
            "मान जाता है, और मन के मिलने पर अन्य कोई शेष नहीं रहता।\n\n"
            "**मुख्य संदेश:** धर्म की सच्ची भाषा बाहरी अक्षर-ज्ञान नहीं, अपितु "
            "अक्षरों के भीतर छिपे आत्म-सत्य की अनुभूति है। रमैणी का अंतिम "
            "सूत्र यही है कि मन को साधकर, निर्भय होकर और मूल तत्त्व को पकड़कर "
            "ही परम आनंद और सत्संगति प्राप्त होती है।"
        ),
        "hindi_gloss": [
            (
                "बावन (अक्षरों की संख्या) आखिर (अंततः) लोकत्री (तीनों लोक), "
                "सब (समस्त) कुछ (जगत का सार) इनहीं (इन अक्षरों) माँहि (में)॥"
            ),
            (
                "ये (ये अक्षर) सब (समस्त) षिरि (क्षयशील) जाहिगे (नष्ट होंगे), "
                "सो (वह परम तत्व) आखिर (अंत में) इनमें (इन अक्षरों में) नाँहि "
                "(नहीं है)॥"
            ),
            (
                "ते (वे अक्षर) तौ (तो) आधि (आदि/मूल) अनंद (परम आनंद) सरूपा "
                "(स्वरूप वाले), गुन (गुण) पल्लव (पत्तियों-शाखाओं की तरह) बिस्तार "
                "(फैलाव) अनूपा (अद्वितीय)॥"
            ),
            (
                "साखा (शाखाएँ) तत (तत्त्व) थैं (से) कुसम (कुसुम/पुष्प) गियाँनाँ "
                "(ज्ञान रूपी), फल (परिणाम) सो (वही) आछा (श्रेष्ठ) राम (प्रभु) का "
                "(संबंधसूचक) नाँमाँ (नाम)॥"
            ),
            (
                "सदा (निरंतर) अचेत (असावधान) चेत (सावधान हो) जिव (जीव) पंखी "
                "(पक्षी-रूपी), हरि (प्रभु) तरवर (वृक्ष) करि (बनाकर) बास "
                "(निवास कर)॥"
            ),
            (
                "झूठ (मिथ्या) जगि (जगत में) जिनि (मत) भूलसी (भटक) जियरे (हे "
                "जीव), कहन (नाम-जप) सुनन (श्रवण) की (संबंधसूचक) आस (आशा)॥"
            ),
            (
                "जिहि (जिस) ठगि (ठगी ने) ठगि (धोखा देकर) सकल (समस्त) जग "
                "(जगत) खावा (निगल लिया), सो (वह) ठग (धोखेबाज़) ठग्यो (ठगा हुआ) "
                "ठौर (ठिकाना) मन (मन में) आवा (आ गया)॥"
            ),
            (
                "डडा (ड-वर्ण) डर (भय) उपजै (उत्पन्न होता है) डर (भय से) जाई "
                "(जाता है), डरही मैं (भय में ही) डर (भय) रह्यौ (रहा) समाई "
                "(समाया हुआ)॥"
            ),
            (
                "जो (वह) डर (भय) डरै (डरता है) तो (फिर) फिर (पुनः) डर (भय) "
                "लागै (लगता है), निडर (निर्भय) होई (होकर) तो (फिर) डरि (भय) "
                "डर (भय से) भागै (भाग जाता है)॥"
            ),
            (
                "ढढा (ढ-वर्ण) ढिग (समीप) कत (क्यों) ढूँढै (खोजे) आना (अन्य "
                "को), ढूँढत (खोजते हुए) ढूँढत (खोजते हुए) गये (चले गए) परांना "
                "(दूर/पराए)॥"
            ),
            (
                "चढ़ि (ऊपर उठकर) सुमर (स्मरण कर) ढूँढि (खोज) जग (जगत में) आवा "
                "(आया), जिमि (जैसे) गढ़ (दुर्ग) गढ़ा (भीतर बना किला) सुगढ़ (सुदृढ़) "
                "मैं (मैंने) पावा (पाया)॥"
            ),
            (
                "णणारि (ण-वर्ण) णरूँ (मनुष्य) तौ (तो) नर (साधारण मनुष्य) "
                "नाहीं (नहीं), करै (करता) ना (नहीं) फुनि (फिर) नवै (नौ में) "
                "न (नहीं) संचरै (संचार करता)॥"
            ),
            (
                "धनि (धन्य) जनम (जन्म) ताहीं (उसका) कौ (ही) गिणां (गिना "
                "जाता है), मेरे (मेरे जैसे) एक (अकेले) तजि (छोड़कर) जाहि "
                "(जाते हैं) घणां (बहुत से)॥"
            ),
            (
                "तता (त-वर्ण) अतिर (अतीत/परे) तिस्यौ (उसी को) नहीं (निषेध) "
                "गाई (गाया), तन (शरीर) त्रिभुवन (तीनों लोकों) में (भीतर) रह्यौ "
                "(रहा) समाई (समाया)॥"
            ),
            (
                "जे (जो) त्रिभुवन (तीनों लोक) तन (शरीर) मोहि (मुझमें) समावै "
                "(समा जाएँ), तो (फिर) ततै (तत्त्व में) तन (शरीर) मिल्या (मिलकर) "
                "सचु (सत्य) पावै (पाता है)॥"
            ),
            (
                "अथा (थ-वर्ण) अथाह (अगाध) थाह (तल) नहीं (निषेध) आवा (पाया जा "
                "सका), वो (वह) अथाह (अगाध) यहु (यहाँ) थिर (स्थिर) न (नहीं) "
                "रहावा (रहता)॥"
            ),
            (
                "थोरै (थोड़े) थलि (स्थान/भूमि) थानै (ठिकाने) आरंभै (आरंभ "
                "करे), तो (फिर) बिनहीं (बिना सहारे) थंभै (स्तंभ) मंदिर (देवालय) "
                "थंभै (टिकता है)॥"
            ),
            (
                "ददा (द-वर्ण) देखि (देखकर) जुरे (जुड़े हुए) बिनसन (नष्ट होने) "
                "हार (वाले हैं), जस (जैसा) न (नहीं) देखि (देखा) तस (वैसा) राखि "
                "(रख) बिचार (विचार)॥"
            ),
            (
                "दसवै (दसवें) द्वारि (द्वार पर) जब (जिस समय) कुंजी (चाबी) दीजै (दी "
                "जाती है), तब (उस समय) दयालु (कृपालु) को (का) दरसन (दर्शन) कीजै "
                "(करो)॥"
            ),
            (
                "धधा (ध-वर्ण) अरधै (आधे) उरध (ऊपर) न (नहीं) बेरा (व्यवधान), "
                "अरधे (आधे) उरधै (ऊपर) मंझि (बीच में) बसेरा (निवास)॥"
            ),
            (
                "अरधै (आधे को) त्यागि (छोड़कर) उरध (ऊपर) जब (जिस समय) आवा (आता "
                "है), तब (उस समय) उरधै (ऊपर) छाँड़ि (छोड़कर) अरध (आधे के पीछे) कत "
                "(क्यों) धावा (दौड़ता है)॥"
            ),
            (
                "नना (न-वर्ण) निस (रात) दिन (दिवस) निरखत (देखते हुए) जाई "
                "(जाता है), निरखत (देखते हुए) नैन (आँखें) रहे (रहें) रतबाई "
                "(रंगी/तल्लीन)॥"
            ),
            (
                "निरखत (देखते हुए) निरखत (देखते हुए) जब (जिस समय) जाइ (जाकर) पावा "
                "(पाता है), तब (उस समय) लै (लेकर) निरखै (देखता है) निरख (दर्शन) "
                "मिलावा (मिलन)॥"
            ),
            (
                "पपा (प-वर्ण) अपार (असीम) पार (तट) नहीं (निषेध) पावा (पाया "
                "जाता), परम (सर्वोच्च) जोति (ज्योति) सौ (से) परो (परे) आवा "
                "(आता है)॥"
            ),
            (
                "पांचौ (पाँचों) इंद्री (इंद्रियाँ) निग्रह (वश) करै (करता है), "
                "तब (उस समय) पाप (दुष्कर्म) पुंनि (पुण्य) दोऊ (दोनों) न (नहीं) संचरै "
                "(चलते हैं)॥"
            ),
            (
                "फफा (फ-वर्ण) बिन (बिना) फूलाँ (फूलों के) फलै (फल) होई "
                "(होता है), ता (उस) फल (परिणाम) फंफ (फ-वर्ण) लहै (पाता है) जो "
                "(वह) कोई (व्यक्ति)॥"
            ),
            (
                "दूंणी (द्वैत/दोहरापन) न (नहीं) पड़ै (पड़ता) फूकैं (फूँक मारकर) "
                "बिचारैं (विचार करने पर), ताकी (उसकी) फूंक (फूँक) सबै (सारे) "
                "तन (शरीर) फारै (विदीर्ण करती है)॥"
            ),
            (
                "बबा (ब-वर्ण) बंदहिं (प्रणाम करते हुए) बंदै (बंदगी/भक्ति से) "
                "मिलावा (मिलन), बंदहि (दास) बंद (बंधन से) न (नहीं) बिछुरन "
                "(बिछड़ना) पावा (पाता)॥"
            ),
            (
                "जे (जो) बंदा (दास) बंदि (भक्ति) गहि (पकड़कर) रहै (रहे), तो "
                "(फिर) बंदगि (बंदगी) होइ (होती है) सबै (सारे) बंद (बंधन/भेद) "
                "लहै (पाता है)॥"
            ),
            (
                "भभा (भ-वर्ण) भेदै (भेद करता हुआ) भेद (अंतर) नहीं (निषेध) पावा "
                "(पाता), अरभैं (अभेद) भांनि (भाव/ज्ञान में) ऐसो (ऐसा) आवा "
                "(प्रकट होता है)॥"
            ),
            (
                "जो (वह) बाहरि (बाहर दिखता) सो (वही) भीतरि (भीतर) जाना "
                "(जानो), भयौ (हुआ) भेद (भेदभाव) भूपति (परम स्वामी) पहिचाना "
                "(पहचाना गया)॥"
            ),
            (
                "ममाँ (म-वर्ण) मन (चित्त) सो (से) काज (कार्य) है (विद्यमान), मनमानाँ "
                "(मन मानते ही) सिधि (सिद्धि) होइ (होती है)॥"
            ),
            (
                "मनहीं (मन ही) मन (चित्त) सौ (से) कहै (कहता है) कबीर, मन (चित्त) "
                "सौं (से) मिल्याँ (मिलने पर) न (नहीं) कोइ (कोई अन्य)॥"
            ),
            (
                "ममाँ (म-वर्ण) मूल (जड़) गह्याँ (पकड़ा गया) मन (चित्त) माना "
                "(मान गया), मरमी (मर्मज्ञ) होइ (होकर) सूँ (से) मरमही (मर्म को "
                "ही) जाना (जानो)॥"
            ),
            (
                "मति (बुद्धि) कोई (कोई विरला) मनसौं (मन से) मिलता (मिलता हुआ) "
                "बिलमावै (विलंब करता है), मगन (मग्न) भया (हुआ) तैं (तो) सोगति "
                "(सत्संगति) पावै (पाता है)॥"
            ),
        ],
        "english_gloss": [
            (
                "baavan (the fifty-two letters) aakhir (ultimately) lokatree "
                "(the three worlds), sab (all) kuchh (everything) inaheen "
                "(within these very letters) maanhi (inside)."
            ),
            (
                "ye (these letters) sab (all) shiri (perishable) jaahige (shall "
                "pass away), so (that ultimate Reality) aakhir (in the end) "
                "inamen (within these letters) naanhi (is not)."
            ),
            (
                "te (they) tau (indeed) aadhi (primal) anand (bliss) saroopa "
                "(of the nature of), gun (qualities) pallav (like leaves and "
                "branches) bistaar (expansion) anoopa (incomparable)."
            ),
            (
                "saakha (branches) tat (the Essence) thain (from) kusam "
                "(blossoms) giyaannaan (of knowledge), phal (the fruit) so "
                "(that very) aachha (auspicious) raam (the Lord) ka (of) "
                "naanmaan (Name)."
            ),
            (
                "sada (always) achet (unaware) chet (awaken) jiv (soul) pankhee "
                "(bird-like), hari (the Lord) taravar (tree) kari (making) "
                "baas (dwell)."
            ),
            (
                "jhooth (false) jagi (in the world) jini (do not) bhoolasee (be "
                "deluded) jiyare (O soul), kahan (recitation) sunan (hearing) "
                "kee (of) aas (hope)."
            ),
            (
                "jihi (which) thagi (deceit) thagi (by deceiving) sakal (entire) "
                "jag (world) khaava (devoured), so (that) thag (deceiver) "
                "thagyo (deceived) thaur (resting place) man (in the mind) "
                "aava (has come)."
            ),
            (
                "dada (letter da) dar (fear) upajai (arises) dar (fear) jaaee "
                "(departs), darahee main (in fear itself) dar (fear) rahyau "
                "(remained) samaaee (pervading)."
            ),
            (
                "jo (whoever) dar (fear) darai (fears) to (then) phir (again) "
                "dar (fear) laagai (clings), nidar (fearless) hoee (becoming) "
                "to (then) dari (fear itself) dar (from fear) bhaagai (flees)."
            ),
            (
                "dhadha (letter dha) dhig (near) kat (why) dhoondhai (seek) "
                "aana (another), dhoondhat (searching) dhoondhat (searching) "
                "gaye (one goes) paraanna (far away)."
            ),
            (
                "chadhi (rising) sumar (remembering) dhoondhi (seeking) jag "
                "(world) aava (one comes), jimi (as) gadh (fort) gadha (inner "
                "citadel) sugadh (well-built) main (one) paava (finds)."
            ),
            (
                "nanaari (letter na) naroon (human) tau (indeed) nar (ordinary "
                "mortal) naaheen (is not), karai (acts) na (not) phuni (again) "
                "navai (in the nine) na (does not) sancharai (move)."
            ),
            (
                "dhani (blessed) janam (birth) taaheen (that alone) kau (is) "
                "ginaan (counted), mere (mine) ek (one) taji (leaving aside) "
                "jaahi (go) ghanaan (many)."
            ),
            (
                "tata (letter ta) atir (beyond) tisyau (that very One) naheen "
                "(not) gaaee (was sung), tan (body) tribhuvan (three worlds) "
                "men (within) rahyau (remained) samaaee (absorbed)."
            ),
            (
                "je (if) tribhuvan (three worlds) tan (in the body) mohi (into "
                "me) samaavai (fit), to (then) tatai (in the Essence) tan (the "
                "body) milya (united) sachu (Truth) paavai (attains)."
            ),
            (
                "atha (letter tha) athaah (unfathomable) thaah (bottom) naheen "
                "(not) aava (is reached), vo (that) athaah (abyss) yahu (here) "
                "thir (steady) n (does not) rahaava (remain)."
            ),
            (
                "thorai (small) thali (ground) thaanai (place) aaranbhai "
                "(begins), to (then) binaheen (without support) thanbhai "
                "(pillar) mandir (temple) thanbhai (stands)."
            ),
            (
                "dada (letter da) dekhi (seeing) jure (joined things) binasan "
                "(perishing) haar (are bound to), jas (as) n (unseen) dekhi "
                "(seen) tas (so) raakhi (keep) bichaar (thought)."
            ),
            (
                "dasavai (at the tenth) dvaari (gate) jab (when) kunjee (key) "
                "deejai (is given), tab (then) dayaalu (the compassionate One) "
                "ko (of) darasan (vision) keejai (behold)."
            ),
            (
                "dhadha (letter dha) aradhai (half) uradh (upward) n (not) "
                "bera (barrier), aradhe (half) uradhai (upward) manjhi (in the "
                "midst) basera (dwelling)."
            ),
            (
                "aradhai (the half) tyaagi (abandoning) uradh (upward) jab "
                "(when) aava (one reaches), tab (then) uradhai (the upward) "
                "chhaandi (leaving) aradh (after the half) kat (why) dhaava "
                "(run)."
            ),
            (
                "nana (letter na) nis (night) din (day) nirakhat (watching) "
                "jaaee (passes), nirakhat (watching) nain (eyes) rahe (remain) "
                "ratabaaee (absorbed)."
            ),
            (
                "nirakhat (watching) nirakhat (watching) jab (when) jaai (one "
                "reaches) paava (attains), tab (then) lai (taking) nirakhai "
                "(one beholds) nirakh (vision) milaava (union)."
            ),
            (
                "papa (letter pa) apaar (limitless) paar (far shore) naheen "
                "(is not) paava (reached), param (supreme) joti (Light) sau "
                "(from) paro (beyond) aava (comes)."
            ),
            (
                "paanchau (the five) indree (senses) nigrah (restrained) karai "
                "(one keeps), tab (then) paap (sin) punni (merit) dooo (both) "
                "n (do not) sancharai (operate)."
            ),
            (
                "phapha (letter pha) bin (without) phoolaan (flowers) phalai "
                "(fruit) hoee (appears), ta (that) phal (fruit) phanph (of the "
                "letter pha) lahai (obtains) jo (whoever) koee (anyone)."
            ),
            (
                "doonnee (duality) n (does not) padai (settle) phookain (by "
                "blowing) bichaarain (in contemplation), taakee (its) phoonk "
                "(breath) sabai (whole) tan (body) phaarai (pierces)."
            ),
            (
                "baba (letter ba) bandahin (bowing) bandai (in devotion) "
                "milaava (union), bandahi (the servant) band (bondage) n (does "
                "not) bichhuran (separation) paava (suffer)."
            ),
            (
                "je (who) banda (servant) bandi (devotion) gahi (holds) rahai "
                "(remains), to (then) bandagi (worship) hoi (is fulfilled) "
                "sabai (all) band (bonds) lahai (attains)."
            ),
            (
                "bhabha (letter bha) bhedai (dividing) bhed (division) naheen "
                "(finds not) paava (attains), arabhain (undivided) bhaanni (in "
                "awareness) aiso (such) aava (comes)."
            ),
            (
                "jo (what) baahari (appears outside) so (that very) bheetari "
                "(within) jaana (know), bhayau (ended) bhed (difference) "
                "bhoopati (the King) pahichaana (recognized)."
            ),
            (
                "mamaan (letter ma) man (mind) so (with) kaaj (the task) hai "
                "(lies), manamaanaan (when the mind yields) sidhi (perfection) "
                "hoi (happens)."
            ),
            (
                "manaheen (mind alone) man (to mind) sau (from) kahai (says) "
                "kabeer (Kabir), man (mind) saun (with) milyaan (meeting) n "
                "(no) koi (one else)."
            ),
            (
                "mamaan (letter ma) mool (root) gahyaan (seized) man (mind) "
                "maana (is satisfied), maramee (one who knows the core) hoi "
                "(becoming) soon (alone) maramahee (the core) jaana (know)."
            ),
            (
                "mati (wise one) koee (rare) manasaun (with the mind) milata "
                "(meeting) bilaamai (lingers not), magan (absorbed) bhaya "
                "(become) tain (then) sogati (holy company) paavai (finds)."
            ),
        ],
        "hindi_line_translations": [
            "अंततः बावन अक्षर ही तीनों लोक हैं; सारा जगत इन्हीं में समाया हुआ है।",
            "ये सब अक्षर नष्ट हो जाएँगे; वह परम तत्त्व अंत में इनमें नहीं है।",
            "वे मूल आनंद के स्वरूप हैं; उनके गुण पत्तियों-शाखाओं की तरह अनुपम रूप से फैले हैं।",
            "तत्त्व से शाखाएँ और ज्ञान के कुसुम खिलते हैं; उनका श्रेष्ठ फल प्रभु का नाम है।",
            "हे सदा असावधान जीव-पक्षी, सावधान होकर प्रभु रूपी वृक्ष पर निवास कर।",
            "हे जीव, मिथ्या जगत में मत भूल; तेरी आशा नाम के कहने और सुनने में है।",
            "जिस ठगी ने धोखा देकर पूरे जगत को निगल लिया, वही ठगी अब ठगे हुए मन में ठिकाना बना गई है।",
            "ड-वर्ण: भय उपजता है और भय ही जाता है; भय में ही भय समाया रहता है।",
            "जो भय से डरता है, उसे भय फिर लगा रहता है; जो निर्भय हो जाता है, उससे भय भाग जाता है।",
            "ढ-वर्ण: जो समीप ही है, उसे क्यों ढूँढे? दूसरे को ढूँढते-ढूँढते मनुष्य पराया हो जाता है।",
            "स्मरण करते हुए ऊपर उठकर जगत में खोज करो, जैसे सुदृढ़ गढ़ के भीतर बना किला पाया जाता है।",
            "ण-वर्ण: वह मनुष्य तो साधारण नर नहीं है; वह कर्ता नहीं और फिर नौ में भी संचार नहीं करता।",
            "धन्य है वही जन्म जो गिना जाता है; मेरे जैसे अकेले को छोड़कर अनेक ऐसे जन्म पाते हैं।",
            "त-वर्ण: उस परे तत्त्व को नहीं गाया गया; शरीर तीनों लोकों में समाया रहा।",
            "जो तीनों लोक शरीर में समा जाएँ, तो वह शरीर तत्त्व में मिलकर सत्य को प्राप्त करता है।",
            "थ-वर्ण: अथाह की थाह नहीं पाई जाती; वह अगाध सत्ता यहाँ स्थिर नहीं रहती।",
            "थोड़ी-सी भूमि पर आरंभ करने से मंदिर बिना स्तंभ के नहीं टिकता।",
            "द-वर्ण: जो जुड़ी वस्तुएँ दिखती हैं वे नष्ट होने वाली हैं; इसलिए जो दिखता नहीं, उसी का विचार धारण करो।",
            "जब दसवें द्वार पर कुंजी मिल जाए, तब कृपालु का दर्शन करो।",
            "ध-वर्ण: आधे को ऊपर उठाने में कोई रुकावट नहीं; आधे और ऊपर के बीच में निवास है।",
            "आधे को छोड़कर ऊपर पहुँचने पर, ऊपर को छोड़कर आधे के पीछे क्यों दौड़ना?",
            "न-वर्ण: रात-दिन देखते हुए समय बीतता है; देखते-देखते आँखें उसमें रंग जाती हैं।",
            "देखते-देखते जब वह लक्ष्य पा लिया जाता है, तब दर्शन का मिलन होता है।",
            "प-वर्ण: असीम का पार नहीं मिलता; परम ज्योति से परे की सत्ता प्रकट होती है।",
            "जब पाँचों इंद्रियों का निग्रह हो जाता है, तब पाप और पुण्य दोनों नहीं चलते।",
            "फ-वर्ण: बिना फूल का फल उत्पन्न होता है; उस फल को कोई विरला ही पाता है।",
            "विचार और फूँक से द्वैत नहीं मिटता; उसकी फूँक पूरे शरीर को चीरती है।",
            "ब-वर्ण: प्रणाम और भक्ति से मिलन होता है; दास को फिर बंधन और विच्छेद नहीं भाता।",
            "जो दास भक्ति को पकड़े रहता है, उसकी बंदगी पूर्ण होती है और वह सभी बंधनों को पार करता है।",
            "भ-वर्ण: भेद करता हुआ भेद को नहीं पाता; वह अभेद भाव में ही ऐसा प्रकट होता है।",
            "जो बाहर दिखता है, वही भीतर जानो; भेद मिटा और परम स्वामी पहचाना गया।",
            "म-वर्ण: कार्य मन से है; जब मन मान लेता है, तभी सिद्धि होती है।",
            "कबीर कहते हैं—मन ही मन से बात करता है; मन के मिलने पर अन्य कोई नहीं मिलता।",
            "म-वर्ण: मूल पकड़े जाने पर मन मान जाता है; मर्मज्ञ बनकर मर्म को ही जानो।",
            "कोई विरला बुद्धिमान मन से तुरंत मिलता है; मग्न होकर वह सत्संगति पाता है।",
        ],
        "english_line_translations": [
            "In the end, the fifty-two letters are the three worlds; everything is contained within them.",
            "All these letters shall perish; the Ultimate is not contained in them.",
            "They are of the nature of primal bliss; their qualities spread out wonderfully like branches and leaves.",
            "From the Essence spring branches and the blossoms of knowledge; their finest fruit is the Name of the Lord.",
            "O ever-unaware soul-bird, awaken and make your abode on the tree of the Lord.",
            "Do not lose yourself in the false world, O soul; your hope lies in repeating and hearing the Name.",
            "The deceit that devoured the whole world by deception has now taken its seat in the deluded mind.",
            "Letter da: fear arises and fear passes away; within fear itself fear remains pervading.",
            "Whoever fears fear is overtaken by fear again; when one becomes fearless, fear itself flees.",
            "Letter dha: why search for another when the Beloved is near? Searching elsewhere, one drifts away.",
            "Rise up, remember, and seek through the world, as one finds a well-built citadel within a fort.",
            "Letter na: such a human is no ordinary mortal; he does not act, nor does he wander among the nine.",
            "Blessed is that birth alone which is counted; leaving aside one like me, many attain it.",
            "Letter ta: that Reality beyond was not sung; the body remained absorbed in the three worlds.",
            "If the three worlds fit within the body, then united with the Essence, the body attains Truth.",
            "Letter tha: the bottom of the unfathomable cannot be reached; that boundless One does not remain fixed here.",
            "If one begins on a little ground, the temple cannot stand without a supporting pillar.",
            "Letter da: all that is seen as joined is destined to perish; therefore hold your thought on the Unseen.",
            "When the key is given at the tenth gate, then behold the Compassionate One.",
            "Letter dha: there is no barrier in raising the half upward; the dwelling lies between the half and the upward.",
            "When one abandons the half and reaches the upward, why leave the upward and run after the half?",
            "Letter na: night and day pass in watching; while watching, the eyes remain absorbed in that vision.",
            "When by watching and watching one finally attains, then one beholds and is united with the vision.",
            "Letter pa: the far shore of the limitless is never reached; from the Supreme Light the Beyond reveals itself.",
            "When the five senses are restrained, then neither sin nor merit moves within.",
            "Letter pha: fruit appears without flowers; whoever obtains that fruit of pha is indeed rare.",
            "Duality does not settle through forceful contemplation; its breath pierces the entire body.",
            "Letter ba: bowing down in devotion brings union; the servant never again suffers bondage or separation.",
            "Whoever holds fast to devotion as a servant finds his worship fulfilled and receives all that is bound in the divine.",
            "Letter bha: seeking divisions one finds no distinction; the Undivided comes only in undivided awareness.",
            "Know that what appears outside is within; division ends and the Lord of all is recognized.",
            "Letter ma: the task lies with the mind; once the mind yields, perfection is accomplished.",
            "Kabir says: mind speaks to mind alone; when minds meet, no one else remains to be met.",
            "Letter ma: seizing the root satisfies the mind; becoming a knower of the core, know the core itself.",
            "Rare is the wise one who meets the mind without delay; absorbed, he attains holy companionship.",
        ],
    },
}

_BADI_LINE_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)

BADI_ASHTAPADI_METADATA = {
    "title": "रमैणी 4: बड़ी अष्टपदी रमैणी",
    "theme": (
        "माया-जाल, संसार की मिथ्या विडंबना और राम-भक्ति तथा "
        "सद्गुरु-शरण द्वारा मुक्ति"
    ),
    "theme_en": (
        "The Snare of Maya, the False Drama of the World, and Liberation "
        "through Devotion to Ram and the True Guru"
    ),
    "tags": [
        "Sant Kabir",
        "Nirguna Bhakti",
        "Ramaini",
        "Kabir Granthavali",
        "Maya and Liberation",
    ],
    "commentary": (
        "### रमैणी 4: बड़ी अष्टपदी रमैणी — दार्शनिक मीमांसा\n\n"
        "‘बड़ी अष्टपदी रमैणी’ कबीर की सबसे विस्तृत रमैणियों में से एक है, "
        "जिसमें सृष्टि-रचना से लेकर जीव के जन्म-मरण-चक्र तक की पूरी मीमांसा "
        "फैली हुई है। आरंभ में कबीर कहते हैं कि निर्गुण-निराकार सत्ता ने सत, "
        "रज और तम से माया रची, पाँच तत्वों और चार खानियों का विस्तार किया, "
        "फिर अहंकार, मोह, भूख-प्यास, पाप-पुण्य, छह दर्शन-आश्रम तथा चार "
        "वेद-छह शास्त्रों तक के भेद खड़े किए। यह विस्तार जीव को भ्रमित करता "
        "है—माया-मोह, धन-यौवन और मिथ्या व्यवहार में फँसा प्राणी दुख को सुख "
        "समझ बैठता है और वासनाओं के कारण योनियों में भटकता रहता है।\n\n"
        "मध्य भाग में रमैणी का स्वर आत्म-संवाद और प्रश्नों की ओर मुड़ता है। "
        "कबीर पूछते हैं—कवन साँचा और कवन झूठा? कवन सार और कवन असार? मन "
        "को चेताते हुए वे कहते हैं कि मानव जन्म दुर्लभ है और जो इस जन्म को "
        "राम-ज्ञान बिना गँवा देता है, वह मृत्यु के बाद पछताता है। माया की "
        "तृष्णा मृगतृष्णा के समान है; यमदूत, काल-अहेरी और विष के दृष्टांत "
        "बताते हैं कि कर्म-बंधन से बचने का एक ही उपाय है—अहंकार छोड़कर राम "
        "की शरण और सत्संगति।\n\n"
        "अंतिम चरण में उत्तर स्पष्ट रूप से घोषित होता है: अमृत केवल प्रिय राम "
        "हैं, शेष सब विष के भंडार हैं; सार सत्संगति है और असार संसार। सच वही "
        "है जो स्थिर रहे, मीठा वही जो सहज मिले। जब जीव अपने स्वरूप को "
        "पहचानता है, तब संसार स्वप्नवत् प्रतीत होता है और भेद-भ्रम मिट जाता "
        "है। अंतिम पंक्तियों में कबीर भाव-भक्ति की नौका और सद्गुरु को खेवैया "
        "बताते हैं—गो-पद जितने अल्प जल में भी विस्तार तभी सूझता है, जब "
        "गुरु-कृपा से परम तत्व का बोध होता है।\n\n"
        "**मुख्य संदेश:** बाहरी कर्मकांड, दर्शन और शास्त्र-ज्ञान जीव को माया "
        "से नहीं बचा सकते; केवल सहज राम-भक्ति, सद्गुरु की शरण और "
        "अहंकार-ममता का त्याग ही भवसागर से पार लगाता है।"
    ),
}

AUTHORED_WORKS["satpadi"] = dict(_SATPADI.AUTHORED_WORK)
AUTHORED_WORKS["badi_ashtapadi"] = {
    **BADI_ASHTAPADI_METADATA,
    **{
        field: [
            *_BADI_P1.PART[field],
            *_BADI_P2.PART[field],
            *_BADI_P3.PART[field],
        ]
        for field in _BADI_LINE_FIELDS
    },
}
