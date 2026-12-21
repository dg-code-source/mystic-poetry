# -*- coding: utf-8 -*-
"""
Annotates and translates Baba Bulleh Shah's Athwara (7 Days of the Week):
- Word-by-word Hindi and English glosses
- Metered Poetic Hindi & English translations
- In-depth Sufi Commentary
- Generates data/other_works/athwara.json and Bulleh_Shah_Athwara_Trilingual.md
"""

import os
import json
from repair_bulleh_glosses import repair_line_records

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTPUT_DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah", "other_works")
OUTPUT_MD = os.path.join(BASE_DIR, "content", "bulleh_shah", "Bulleh_Shah_Athwara_Trilingual.md")

athwara_annotations = [
  {
    "id": 1,
    "day": "छनिछरवार",
    "english_title": "Saturday (Chhanichharwar): The Wilds of Longing",
    "mystical_theme": "संसार त्याग एवं जंगल की तलाश (Renunciation of World & Quest in the Wilds)",
    "lines_annotated": [
      {
        "original": "छनिछरवार उतावले, वेख सज्जन दी सो।",
        "hindi_gloss": "छनिछरवार (शनिवार के दिन) उतावले (अत्यंत अधीर/व्याकुल होकर), वेख (देखने के लिए) सज्जन (प्रियतम की) दी (की) सो (सुध/समाचार) ।",
        "english_gloss": "chhanichharwaar (on Saturday) utaavle (with impatient yearning), vekh (to see) sajjan (of the Beloved) di (the) so (tidings/trace) ."
      },
      {
        "original": "असां मुड़ घर फेर ना आवणा, जो होयी होग सो हो।",
        "hindi_gloss": "असां (मुझे) मुड़ (मुड़कर) घर (संसार-घर) फेर (फिर) ना (नहीं) आवणा (लौटना है), जो (जो कुछ) होयी (हुआ सो हुआ और) होग (होने वाला होगा) सो (वह) हो (हो जाए) ।",
        "english_gloss": "asaan (I shall) mud (turning back) ghar (home) pher (again) na (never) aavana (return), jo (whatever) hoyi (happened) hog (shall happen) so (that) ho (let it be) ."
      },
      {
        "original": "वाह वाह छनिछरवार वहेले, दुख सज्जन दे मैं वल पेले,",
        "hindi_gloss": "वाह (अहो!) वाह (अहो!) छनिछरवार (शनिवार के) वहेले (बेला/अवसर पर), दुख (दुख) सज्जन (प्रियतम) दे (के) मैं (मेरी) वल (ओर) पेले (प्रकट हुए/उमड़ पड़े),",
        "english_gloss": "vaah (wondrous!) vaah (wondrous!) chhanichharwaar (Saturday's) vahele (auspicious hour), dukkh (griefs) sajjan (of Beloved) de (the) main (my) vall (toward) pele (surged forth),"
      },
      {
        "original": "ढूंडां औझड़ जंगल बेले, ओहड़ा रैन कवल्लड़े वेले,",
        "hindi_gloss": "ढूंडां (ढूंढती हूँ) औझड़ (बीहड़) जंगल (जंगलों) बेले (नदी-कछारों में), ओहड़ा (रात के) रैन (सन्नाटे व) कवल्लड़े (विषम/कठिन) वेले (समय में),",
        "english_gloss": "dhoondaan (I search) aujhad (tangled wilds) jangal (forests) bele (riverine groves), ohda (during) rain (night's) kavallade (untimely/dire) vele (hours),"
      },
      {
        "original": "बिरहों घेरियां ।",
        "hindi_gloss": "बिरहों (विरह ने मुझे) घेरियां (घेर लिया है) ।",
        "english_gloss": "birhon (separation's pain) gheriyaan (has encircled me) ."
      },
      {
        "original": "घड़ी तांघ तुसाडियां तांघां, रातीं सुत्तड़े शेर उलांघां,",
        "hindi_gloss": "घड़ी (प्रतिक्षण) तांघ (तड़प में) तुसाडियां (आपकी ही) तांघां (उत्कंठा है), रातीं (रात में) सुत्तड़े (सोए हुए) शेर (हिंसक शेरों को) उलांघां (लांघकर जाती हूँ),",
        "english_gloss": "ghadi (each moment) taangh (thirst) tusaadiyaan (for your) taanghaan (yearnings), raateen (by night) suttade (sleeping) sher (lions) ulaanghaan (I cross over),"
      },
      {
        "original": "उच्ची चड़्ह के कूकां चांघां, सीने अन्दर रड़कन सांगां,",
        "hindi_gloss": "उच्ची (ऊंचे टीले पर) चड़्ह (चढ़कर) के (के) कूकां (क्रंदन करती हूँ) चांघां (चीख-चीखकर), सीने (हृदय के) अन्दर (भीतर) रड़कन (खटकते/चुभते हैं) सांगां (नेजे/भाले),",
        "english_gloss": "uchhi (on the high summit) chadh (climbing) ke (and) kookaan (I cry aloud) chaanghaan (screaming), seene (in breast) andar (within) radkan (prick and pierce) saangaan (spears),"
      },
      {
        "original": "प्यारे तेरियां ।",
        "hindi_gloss": "प्यारे (हे प्यारे!) तेरियां (तेरे विरह के) ।",
        "english_gloss": "pyaare (O Beloved!) teriyaan (of Yours) ."
      }
    ],
    "poetic_hindi": [
      "शनिवार को व्याकुल मन से खोजूँ साजन की सुध-सार,",
      "अब इस घर न लौटना मुझको, जो हो सो हो इस बार!",
      "",
      "अहो शनिवार की वेला आई, विरह-दुखों की उमड़ी बाढ़,",
      "बीहड़ जंगल-कछार मैं छानूँ, सूनी रातों की विकराल दहाड़!",
      "विरह ने घेरा!",
      "पल-पल तेरी ही लगन लगी है, सोये सिंहों को लांघ के आऊँ;",
      "ऊंचे टीले चढ़ चीख पुकारूँ, सीने में नेजे चुभे भारी!",
      "प्यारे तेरे विरह के! ॥१॥"
    ],
    "poetic_english": [
      "On Saturday, impatient and wild, I seek my Sweetheart's trace,",
      "I shall not return to this earthly house—let fate unveil its face!",
      "",
      "O wondrous Saturday hour of fate, when Beloved's sorrows rolled in tide;",
      "Through tangled bush and marsh I roam, when lonely darkness spreads wide,",
      "By longing trapped around!",
      "Each heartbeat yearns for You alone; sleeping lions I step past by night;",
      "From high cliffs I shout aloud, while spears of love pierce deep in sight,",
      "From Your hands unbound! (1)"
    ],
    "sufi_commentary": "अठवारा का शुभारंभ शनिवार (छनिछरवार) से होता है, जो शनि (Saturn) के गंभीर और वैरागी प्रभाव का प्रतीक है। साधक संसार के झूठे घर को सदा के लिए छोड़ने का संकल्प करता है ('असां मुड़ घर फेर ना आवणा')। सोए हुए शेरों को लांघना काम, क्रोध आदि आंतरिक वासनाओं पर प्रेम की विजय को दर्शाता है।"
  },
  {
    "id": 2,
    "day": "ऐतवार",
    "english_title": "Sunday (Aitwar): The Head upon the Block",
    "season": "दिव्य रविवार",
    "mystical_theme": "प्रेम की शर्त: सिर का दान (Love's Precondition: Offering the Head)",
    "lines_annotated": [
      {
        "original": "ऐतवार सुनेत है, जो जो कदम धरे।",
        "hindi_gloss": "ऐतवार (रविवार की) सुनेत (सच्ची सुन्नत/रीति) है (है कि), जो (जो कोई) जो (भी साधक प्रेम-पथ पर) कदम (कदम) धरे (रखे) ।",
        "english_gloss": "aitwaar (on Sunday) sunet (the true tradition/covenant) hai (is), jo (whoever) jo (so) kadam (step) dhare (places) ."
      },
      {
        "original": "उह वी आशक ना कहो, सिर देंदा उज़र करे।",
        "hindi_gloss": "उह (उसे) वी (भी) आशक (आशिक/सच्चा प्रेमी) ना (मत) कहो (कहो), सिर (शीश) देंदा (देने में जो) उज़र (बहाना/हिचकिचाहट) करे (करे) ।",
        "english_gloss": "uh (him) vee (even) aashak (a true lover) na (do not) kaho (call), sir (head) denda (in giving) uzar (excuse/delay) kare (makes) ."
      },
      {
        "original": "ऐत ऐतवार भायत, विच्चों जाय हिजर दी सायत,",
        "hindi_gloss": "ऐत (इस) ऐतवार (रविवार को) भायत (विश्वास/श्रद्धा जगी कि), विच्चों (अंतर्मन से) जाय (चली जाए) हिजर (विरह) दी (की) सायत (घड़ी),",
        "english_gloss": "ait (on this) aitwaar (Sunday) bhaayat (belief dawns that), vichhon (from within) jaay (may depart) hijar (of separation) di (the) saayat (hour),"
      },
      {
        "original": "मेरे दुक्ख दी सुनो हकायत, आ  इनायत करे हदायत,",
        "hindi_gloss": "मेरे (मेरी) दुक्ख (दुख) दी (की) सुनो (सुनो) हकायत (कथा/दास्तान), आ (आकर गुरु) इनायत (शाह इनायत) करे (करें) हदायत (मार्गदर्शन/मार्ग-दर्शन),",
        "english_gloss": "mere (of my) dukkh (sorrow) di (the) suno (listen to) hakaayat (tale), aa (coming) inaayat (Shah Inayat) kare (imparts) hadaayat (divine guidance),"
      },
      {
        "original": "तां मैं तारियां ।",
        "hindi_gloss": "तां (तभी) मैं (मैं भवसागर से) तारियां (पार तरूँगी) ।",
        "english_gloss": "taan (then alone) main (I shall) taariyaan (be ferried across) ."
      },
      {
        "original": "तेरी यारी जही ना यारी, तेरे पकड़ विछोड़े मारी,",
        "hindi_gloss": "तेरी (तेरी) यारी (प्रीत) जही (जैसी) ना (अन्य कोई) यारी (प्रीत नहीं), तेरे (तेरे) पकड़ (बंधन में पड़कर) विछोड़े (विरह ने मुझे) मारी (मार डाला है),",
        "english_gloss": "teri (Your) yaari (friendship) jahi (like) na (none) yaari (friendship exists), tere (Your) pakad (embrace) vichhode (by separation) maari (slain am I),"
      },
      {
        "original": "इशक तुसाडा क्यामत सारी, तां मैं होईआं वेदन भारी,",
        "hindi_gloss": "इशक (इश्क) तुसाडा (आपका) क्यामत (प्रलय/कयामत समान) सारी (संपूर्ण है), तां (तभी) मैं (मुझमें) होईआं (उत्पन्न हुई है) वेदन (गंभीर वेदना) भारी (अत्यधिक),",
        "english_gloss": "ishq (Love) tusaada (Yours) kyaamat (Judgment/Cataclysm) saari (entire), taan (thus) main (unto me) hoiyaan (arose) vedan (torment) bhaari (immense),"
      },
      {
        "original": "कर कुझ कारियां ।",
        "hindi_gloss": "कर (कर दो) कुझ (कुछ) कारियां (उपचार/इलाज) ।",
        "english_gloss": "kar (apply) kujh (some) kaariyaan (remedy/cure) ."
      }
    ],
    "poetic_hindi": [
      "रविवार की यही सुन्नत, जो इस पथ पर कदम धरे,",
      "उसे सच्चा आशिक न जानो, जो शीश काटते उज्र करे!",
      "",
      "इस रविवार विश्वास जगा है, मिटे विरह की दारुण रात,",
      "मेरे दुखों की सुनो हिकायत, शाह इनायत दिखाए राह की बात!",
      "तभी मैं तरूँगी!",
      "तेरी प्रीत जैसी कोई प्रीत न जग में, विरह-जाल ने मुझको मारा;",
      "तेरा इश्क कयामत भारी, वेदना ने तन-मन जारा!",
      "करो कोई इलाज प्यारे! ॥२॥"
    ],
    "poetic_english": [
      "On Sunday stands the sacred rule for whoever sets his feet:",
      "Call him no lover who makes excuse when head on block must meet!",
      "",
      "This Sunday, faith awakes in me: separation's hour shall flee away;",
      "Listen to my tale of woe; may Shah Inayat guide the way,",
      "Then I shall cross the tide!",
      "No friendship matches Yours in truth; separation held and struck me down;",
      "Your love is Judgment Day itself, drowning me in sorrow's crown;",
      "Bring healing to my side! (2)"
    ],
    "sufi_commentary": "रविवार (ऐतवार/Sun-day) आध्यात्मिक प्रकाश और अहद (विश्वास) का दिन है। बुल्ले शाह सूफी परंपरा के बुनियादी नियम की घोषणा करते हैं: जो शीश (अहंकार) कटाने में हिचकिचाता है, वह आशिक नहीं हो सकता (मंसूर हल्लाज और सरमद की परंपरा)। यहाँ मुर्शिद 'शाह इनायत' के मार्गदर्शन की अनिवार्यता रेखांकित की गई है।"
  },
  {
    "id": 3,
    "day": "सोमवार",
    "english_title": "Monday (Somwar): The Slaying of the Dead",
    "season": "चन्द्रवार",
    "mystical_theme": "अश्रु-जल एवं मुर्दे पर वार (Washing with Tears: Struck Down When Already Slain)",
    "lines_annotated": [
      {
        "original": "बुल्ल्हा रोज़ सोमवार दे, क्या चल चल करे पुकार।",
        "hindi_gloss": "बुल्ल्हा (हे बुल्ले शाह) रोज़ (दिन) सोमवार (सोमवार) दे (के), क्या (क्यों) चल (चलो-) चल (चलो की) करे (करता है) पुकार (गुहार) ।",
        "english_gloss": "bullha (O Bulleh) roz (on the day of) somwaar (Monday) de (of), kya (why) chal (hasten) chal (hasten) kare (cries) pukaar (the call) ."
      },
      {
        "original": "अग्गे लक्ख करोड़ सहेलियां, मैं किस दी पाणीहार।",
        "hindi_gloss": "अग्गे (उनके दरबार में आगे) लक्ख (लाखों) करोड़ (करोड़ों) सहेलियां (सुहागिन सखियां खड़ी हैं), मैं (मैं भला) किस (किस गिनती की) पाणीहार (पनहारिन/दासी हूँ) ।",
        "english_gloss": "agge (before Him) lakkh (lakhs) karod (crores of) saheliyaan (maidens stand), main (I) kis (of what count) di (a) paaneehaar (water-bearer/handmaid) ."
      },
      {
        "original": "मैं दुख्यारी दुक्ख सवार, रोना अक्खियां दा रुज़गार,",
        "hindi_gloss": "मैं (मैं) दुख्यारी (दुखियारी हूँ) दुक्ख (दुखों का) सवार (बोझ लिए), रोना (रोते रहना ही) अक्खियां (मेरी आँखों) दा (का) रुज़गार (नित्य कर्म/पेशा बन गया है),",
        "english_gloss": "main (I am a) dukhyaari (wretched one) dukkh (on sorrow's) savaar (burden mounted), rona (weeping) akkhiyaan (of eyes) da (the) rozgaar (sole occupation),"
      },
      {
        "original": "मेरी ख़बर ना लैंदा यार, हुन मैं जातां मुरदे हार,",
        "hindi_gloss": "मेरी (मेरी) ख़बर (सुध) ना (नहीं) लैंदा (लेता) यार (प्रियतम), हुन (अब) मैं (मैंने) जातां (जाना है कि) मुरदे (शव/मुरदे) हार (समान),",
        "english_gloss": "meri (my) khabar (heed) na (not) lainda (takes) yaar (the Beloved), hun (now) main (I) jaataan (understood like) murde (a corpse) haar (defeated),"
      },
      {
        "original": "मोयां नूं मारदा ।",
        "hindi_gloss": "मोयां (मरे हुए को ही) नूं (को वह पुनः) मारदा (मारता है) ।",
        "english_gloss": "moyaan (those already dead) noon (unto) maarda (He strikes again) ."
      },
      {
        "original": "मेरी ओसे नाल लड़ाई, जिस ने मैनूं बरछी लाई,",
        "hindi_gloss": "मेरी (मेरी) ओसे (उसी प्यारे) नाल (साथ) लड़ाई (तकरार/शिकवा है), जिस (जिसने) ने (ने) मैनूं (मुझे विरह की) बरछी (बरछी/भाला) लाई (मारी है),",
        "english_gloss": "meri (my) ose (with Him alone) naal (with) ladaayi (quarrel/plea), jis (who) ne (by) mainoon (unto me) barchhi (spear of passion) laayi (struck),"
      },
      {
        "original": "सीने अन्दर भाह भड़काई, कट्ट कट्ट खाय बिरहों कसाई,",
        "hindi_gloss": "सीने (सीने के) अन्दर (भीतर) भाह (आग) भड़काई (भड़का दी है), कट्ट (काट-) कट्ट (काटकर) खाय (खा रहा है) बिरहों (विरह रूपी) कसाई (कसाई),",
        "english_gloss": "seene (in breast) andar (within) bhaah (fire) bhadkaayi (kindled), katt (cutting) katt (cutting) khaay (devours) birhon (separation as) kasaayi (a butcher),"
      },
      {
        "original": "पछायआ यार दा ।",
        "hindi_gloss": "पछायआ (प्रियतम के प्रेम का) यार (प्रियतम) दा (का घाव) ।",
        "english_gloss": "pachhaaya (wound/wound of love) yaar (Beloved) da (of) ."
      }
    ],
    "poetic_hindi": [
      "सोमवार को क्यों पुकारे बुल्ला, 'चलो-चलो' की रार,",
      "आगे खड़ी हैं लाख-करोड़ों, मैं किस गिनती की पनिहार?",
      "",
      "दुख की मारी मैं दुखियारी, रोना ही नयनों का काम,",
      "सुध न लेता प्यारा मोरा, मुरदे पर क्यों बरछी तान?",
      "मरे को मारे!",
      "मेरी उसी सजन से उलझन, जिसने दिल पर बरछी मारी;",
      "सीने में आग भड़काकर बैठा, विरह कसाई करे लाचारी!",
      "प्यारे के विरह-घाव ने! ॥३॥"
    ],
    "poetic_english": [
      "On Monday why does Bulleh cry, urging to hasten on?",
      "Millions of queens surround His throne—what water-maid am I alone?",
      "",
      "A grieving soul on sorrow bent, weeping is my eyes' sole trade;",
      "My Friend inquires not of my fate, striking a corpse already laid,",
      "Slaying the dead!",
      "My dispute is with Him alone, whose spear pierced through my vein;",
      "Lighting the furnace in my breast, while butcher separation eats in pain,",
      "Wounded by Love He fed! (3)"
    ],
    "sufi_commentary": "सोमवार को विरहिणी अपनी नगण्यता (humility) का अनुभव करती है। ईश्वर के दरबार में अनगिनत प्रेमी हैं, वह तो मात्र एक तुच्छ पनहारिन है। 'मोयां नूं मारदा' सूफी रहस्यवाद का गूढ़ भाव है—जो अहंकार से पहले ही मर चुका है ('मौतू क़बला अन तमूतू'), ईश्वर उसी पर प्रेम की अंतिम चोट करता है ताकि द्वैत का लेशमात्र भी न बचे।"
  },
  {
    "id": 4,
    "day": "मंगलवार",
    "english_title": "Tuesday (Mangalwar): The Whirlpool of Tears",
    "season": "भौमवार",
    "mystical_theme": "भवसागर के भंवर एवं किनारे पर खड़ा साक्षी (The Whirlpool & The Watchful Witness)",
    "lines_annotated": [
      {
        "original": "मंगल मैं गल पानी आ  ग्या, लबां ते आवणहार।",
        "hindi_gloss": "मंगल (मंगलवार को) मैं (मेरे) गल (गले तक) पानी (दुखों का जल) आ (आ) ग्या (गया है), लबां (होठों) ते (तक) आवणहार (आने वाला है/प्राण कंठ में हैं) ।",
        "english_gloss": "mangal (on Tuesday) main (my) gal (to the neck) paani (flood of sorrow) aa (has) gya (reached), labaan (unto lips) te (at) aavanhaar (about to drown/last breath) ."
      },
      {
        "original": "मैं घुंमन घेरां घेरियां, उह वेखे खला किनार।",
        "hindi_gloss": "मैं (मुझे) घुंमन (भंवरों की) घेरां (घेराबंधी ने) घेरियां (घेर लिया है), उह (और वह प्रियतम) वेखे (देखता है) खला (खड़ा होकर) किनार (किनारे पर) ।",
        "english_gloss": "main (I am) ghumman (by whirlpools) gheraan (swirling depths) gheriyaan (encircled), uh (He) vekhe (watches) khala (standing) kinaar (upon the shore) ."
      },
      {
        "original": "मंगल बन्दीवान दिलां दे, छट्टे शहु दर्यावां पांदे,",
        "hindi_gloss": "मंगल (मंगल को) बन्दीवान (बंदी/कैदी बन गए हैं) दिलां (दिलों) दे (के भाव), छट्टे (तूफानी थपेड़े) शहु (गहरे) दर्यावां (दरियाओं के) पांदे (पड़ रहे हैं),",
        "english_gloss": "mangal (on Tuesday) bandeewaan (captives) dilaan (of hearts) de (of), chhatte (violent surges) shahu (deep) daryaavaan (of rivers) paande (fall upon),"
      },
      {
        "original": "कपड़ कड़क दुपहरीं खांदे, वल वल ग़ोत्यां दे मूंह आंदे,",
        "hindi_gloss": "कपड़ (लहरों की) कड़क (कड़कड़ाती चोट) दुपहरीं (भरी दोपहरी में) खांदे (खाते हैं), वल (मुड़-) वल (मुड़कर) ग़ोत्यां (डुबकियों) दे (के) मूंह (मुंह में) आंदे (आ रहे हैं),",
        "english_gloss": "kapad (waves') kadak (harsh fury) dupahreen (at noon) khaande (endure), val (again and) val (again) gotyaan (drowning plunges) de (of) moonh (in mouth) aande (swallowed),"
      },
      {
        "original": "मारे यार दे ।",
        "hindi_gloss": "मारे (प्रियतम के विरह के) यार (यार) दे (द्वारा सताए हुए) ।",
        "english_gloss": "maare (afflicted by) yaar (the Beloved) de (the blows) ."
      },
      {
        "original": "कंढे वेखे खला तमाशा, साडी मरग उन्हां दा हासा,",
        "hindi_gloss": "कंढे (किनारे पर) वेखे (देखता है) खला (खड़ा होकर) तमाशा (यह तमाशा), साडी (मेरी) मरग (मृत्यु/मरण है और) उन्हां (उन प्रभु) दा (का) हासा (हास्य/क्रीड़ा है),",
        "english_gloss": "kandhe (on shore) vekhe (beholds) khala (standing) tamaasha (the spectacle), saadi (our) marag (death) unhaan (His) da (is) haasa (laughter/divine play),"
      },
      {
        "original": "दिल मेरे विच्च आया सू आसा, वेखां देसी कदों दिलासा,",
        "hindi_gloss": "दिल (हृदय) मेरे (मेरे) विच्च (में) आया (आई है) सू (वह) आसा (आशा कि), वेखां (देखूँ) देसी (देंगे) कदों (कब वह) दिलासा (तसल्ली/आलिंगन),",
        "english_gloss": "dil (heart) mere (my) vich (within) aaya (arose) soo (that) aasa (hope), vekhaan (let me see) desi (He shall give) kadon (when) dilaasa (solace),"
      },
      {
        "original": "नाल प्यार दे ।",
        "hindi_gloss": "नाल (सच्चे) प्यार (प्रेम) दे (के साथ) ।",
        "english_gloss": "naal (with) pyaar (love) de (of tender care) ."
      }
    ],
    "poetic_hindi": [
      "मंगलवार को जल गले तक आया, प्राण होंठों तक धाये,",
      "भंवरों में मैं घिरी अभागिन, वो तट पर खड़ा मुसकाये!",
      "",
      "मंगल को बंदी बने ये दिल, दरिया उछाले विकराल तरंग,",
      "दोपहरी में गोते खाते, लहरों का गहरा आतंक!",
      "यार के मारे!",
      "तट पर खड़ा तमाशा देखे, मेरी मृत्यु उनका हास;",
      "फिर भी दिल में आशा जागी, कब देगा वो प्यार-दिलासा?",
      "प्रेम की छाँव में! ॥४॥"
    ],
    "poetic_english": [
      "On Tuesday waters rise to neck, my breath clings to the lip;",
      "Caught in the swirling whirlpool deep, while on the shore He stands to grip— The sight afar!",
      "Hearts are bound captive on this day, as river torrents roar and leap;",
      "Beneath the scorching noon they plunge, sinking into the stormy deep,",
      "Smitten by Friend!",
      "He watches the play from the safe embankment; my dying is His smiling game;",
      "Yet in my heart sweet hope persists: when will He whisper my dear name,",
      "And solace send? (4)"
    ],
    "sufi_commentary": "मंगलवार (अग्नि और संघर्ष का दिन) आंतरिक संक्षोभ का प्रतीक है। साधक भवसागर के भंवर में डूब रहा है, जबकि परमात्मा किनारे पर खड़े होकर साक्षीभाव से लीला देख रहा है ('साडी मरग उन्हां दा हासा')। यह सूफी संतों का गहरा अनुभव है: ईश्वर प्रेमी को संकट के अंतिम छोर तक ले जाता है, ताकि उसकी समस्त सांसारिक निर्भरता टूट जाए और केवल दिव्य प्रेम ही शेष रहे।"
  },
  {
    "id": 5,
    "day": "बुद्धवार",
    "english_title": "Wednesday (Buddhwar): The Losing of Reason",
    "season": "सौम्यवार",
    "mystical_theme": "बुद्धि का विलोप एवं प्रेम की डोरी (Surrender of Intellect: Tied in Beloved's Tresses)",
    "lines_annotated": [
      {
        "original": "बुद्ध सुद्ध रही महबूब दी, सुद्ध आपनी रही ना होर।",
        "hindi_gloss": "बुद्ध (बुधवार को) सुद्ध (सुध/स्मृति केवल) रही (रह गई) महबूब (प्रियतम) दी (की), सुद्ध (चेतना/सुध) आपनी (अपनी स्वयं की) रही (रही) ना (नहीं) होर (अब तनिक भी) ।",
        "english_gloss": "buddh (on Wednesday) suddh (memory/awareness) rahi (remained of) mahboob (the Beloved) di (alone), suddh (awareness) aapni (of my own self) rahi (remained) na (no) hor (more) ."
      },
      {
        "original": "मैं बलेहारी ओस दे, जो खिच्चदा मेरी डोर।",
        "hindi_gloss": "मैं (मैं) बलेहारी (बलिहारी/न्योछावर हूँ) ओस (उस प्रियतम) दे (पर), जो (जो अदृश्य रहकर) खिच्चदा (खींच रहा है) मेरी (मेरी जीवन-) डोर (डोरी को) ।",
        "english_gloss": "main (I am) balehaari (sacrificed) os (unto Him) de (unto), jo (who) khichhda (pulls) meri (my life's) dor (cord) ."
      },
      {
        "original": "बुद्ध सुद्ध आ  ग्या बुद्धवार, मेरी ख़बर ना लए दिलदार,",
        "hindi_gloss": "बुद्ध (बुद्धि की) सुद्ध (सुध बिसराकर) आ (आ) ग्या (गया) बुद्धवार (बुधवार), मेरी (मेरी) ख़बर (सुध) ना (नहीं) लए (लेता) दिलदार (मेरा प्रियतम),",
        "english_gloss": "buddh (reason) suddh (and senses lost) aa (has) gya (come) buddhwaar (Wednesday), meri (my) khabar (heed) na (not) laye (takes) dildaar (the Darling Friend),"
      },
      {
        "original": "सुक्ख दुक्खां तों घत्तां वार, दुक्खां आण मिलायआ यार,",
        "hindi_gloss": "सुक्ख (सारे सांसारिक सुखों को) दुक्खां (इन विरह-दुखों) तों (पर) घत्तां (करती हूँ) वार (न्योछावर), दुक्खां (दुखों ने ही तो) आण (लाकर) मिलायआ (मिला दिया) यार (प्रियतम को),",
        "english_gloss": "sukkh (all worldly joys) dukkhaan (upon these pangs) ton (from) ghattaan (I cast) vaar (sacrifice), dukkhaan (sorrows alone) aan (bringing) milaaya (united) yaar (the Beloved),"
      },
      {
        "original": "प्यारे तारियां ।",
        "hindi_gloss": "प्यारे (प्रियतम ने मुझे) तारियां (पार उतार दिया है) ।",
        "english_gloss": "pyaare (the Beloved) taariyaan (has redeemed me) ."
      },
      {
        "original": "प्यारे चल्लन ना देसां चल्या, लै के नाल ज़ुलफ़ दे वल्या,",
        "hindi_gloss": "प्यारे (हे प्यारे!) चल्लन (जाने) ना (नहीं) देसां (दूंगी यदि तू) चल्या (चलने लगा), लै (लेकर) के (करके) नाल (अपनी) ज़ुलफ़ (ज़ुल्फ़ों की कमंद) दे (से) वल्या (बांध लूँगी),",
        "english_gloss": "pyaare (O Beloved!) challan (to depart) na (shall not) desaan (let you) chalya (if you leave), lai (taking) ke (and) naal (with) zulf (curls/tresses) de (the) valya (entangle/bind),"
      },
      {
        "original": "जां उह चल्या तां मैं वल्या, तां मैं रक्खसां दिल विच रल्या,",
        "hindi_gloss": "जां (जब) उह (वह) चल्या (चलेगा) तां (तब) मैं (मैं उसे) वल्या (घेर लूँगी), तां (और) मैं (मैं) रक्खसां (रखूँगी) दिल (हृदय) विच (में) रल्या (लीन करके),",
        "english_gloss": "jaan (when) uh (He) chalya (moves) taan (then) main (I shall) valya (encircle), taan (and) main (I shall) rakkhsaan (keep Him) dil (heart) vich (within) ralya (merged),"
      },
      {
        "original": "लैसां वारियां ।",
        "hindi_gloss": "लैसां (लूंगी उसकी) वारियां (बलैयां/न्योछावर हो जाऊँगी) ।",
        "english_gloss": "laisaan (I shall take) vaariyaan (blessings/offer my soul) ."
      }
    ],
    "poetic_hindi": [
      "बुधवार को केवल महबूब की सुध रही, अपनी सुध न बाकी रही,",
      "बलिहारी जाऊं उस प्रीतम पर, जो मेरी डोर खींच रहा सही!",
      "",
      "बुध-सुध खोई आया बुधवार, खबर न ले दिलदार मोरा,",
      "सारे सुख इन दुखों पर वारूँ, दुखों ने ही तो साजन जोड़ा!",
      "प्यारे ने तारा!",
      "जाने न दूँगी प्यारे तुमको, ज़ुल्फ़ों के फंदे में बाँधूँगी;",
      "तुम चलोगे तो संग चलूँगी, दिल के भीतर छुपा रखूँगी!",
      "बलैयाँ ले-ले वारूँ! ॥५॥"
    ],
    "poetic_english": [
      "On Wednesday only the Friend is known; of my own self no trace remains;",
      "All praise to Him who pulls the cord, holding my spirit in His chains!",
      "",
      "Senses surrendered, Wednesday came; my Darling takes no heed of me;",
      "All earthly joys I cast on grief, for sorrows brought eternity,",
      "And saved my soul!",
      "I shall not let You turn and part; in locks of love I'll hold You fast;",
      "If You take flight, I'll encircle You, within my breast merged at last,",
      "While blessings roll! (5)"
    ],
    "sufi_commentary": "बुधवार (बुध/बुद्धि का दिन) प्रेम में बुद्धि के पराभव का द्योतक है ('बुद्ध सुद्ध रही महबूब दी')। जब सांसारिक बुद्धि मिटती है, तभी रूहानी सुध जगती है। 'सुक्ख दुक्खां तों घत्तां वार, दुक्खां आण मिलायआ यार' सूफी दर्शन का स्वर्णिम सूत्र है: दुख ही वह कीमिया (alchemy) है जो आत्मा को पवित्र करके ईश्वर से मिलाता है।"
  },
  {
    "id": 6,
    "day": "जुंमेरात",
    "english_title": "Thursday (Jummeraat): The Cup of Ecstasy",
    "season": "बृहस्पतिवार",
    "mystical_theme": "इश्क की मदिरा एवं फना (The Mystical Wine & Beyond Form and Creed)",
    "lines_annotated": [
      {
        "original": "जुंमेरात सुहावणी, दुक्ख दरद ना आहां पाप।",
        "hindi_gloss": "जुंमेरात (गुरुवार की रात्रि) सुहावणी (अत्यंत मनोहर/आनंददायी है), दुक्ख (जहाँ न) दरद (दर्द है) ना (न) आहां (आहें हैं और न) पाप (कोई पाप शेष है) ।",
        "english_gloss": "jummeraath (Thursday night) suhaavni (is enchanting/blessed), dukkh (no grief) darad (no pain) na (nor) aahaan (sighs) paap (nor sin remain) ."
      },
      {
        "original": "उह जामा साडा पहन के, आया तमाशे आप।",
        "hindi_gloss": "उह (वह परमात्मा) जामा (मानव-वस्त्र/चोला) साडा (हमारा) पहन (पहन) के (करके), आया (आ गया है यह) तमाशे (लीला देखने) आप (स्वयं) ।",
        "english_gloss": "uh (He) jaama (robe/garment) saada (of ours) pahan (wearing) ke (and), aaya (has come to this) tamaashe (spectacle) aap (Himself) ."
      },
      {
        "original": "अग्गों आ  गई जुंमेरात, शराबों गागर मिली बरात,",
        "hindi_gloss": "अग्गों (आगे) आ (आ) गई (गई) जुंमेरात (जुमेरात की शुभ वेला), शराबों (इश्क-ए-हक़ीकी की शराब की) गागर (गागर) मिली (मिली है) बरात (दहेज/अनुग्रह में),",
        "english_gloss": "agghon (next) aa (has) gayi (come) jummeraath (Thursday), sharaabon (of Divine Wine) gaagar (a jar) mili (received in) baraat (nuptial gift),"
      },
      {
        "original": "लग्ग ग्या मसत प्याला हात, मैनूं भुल्ल गई ज़ात सफ़ात,",
        "hindi_gloss": "लग्ग (लग) ग्या (गया है) मसत (मस्त करने वाला) प्याला (प्याला) हात (हाथ में), मैनूं (मुझको) भुल्ल (भूल) गई (गई अपनी) ज़ात (जाति/कुल व) सफ़ात (गुण/उपाधियाँ),",
        "english_gloss": "lagg (struck) gya (has) masat (intoxicating) pyaala (goblet) haat (in hand), mainoon (unto me) bhull (forgotten) gayi (became) zaat (caste) safaat (attributes/ego),"
      },
      {
        "original": "दीवानी हो रही ।",
        "hindi_gloss": "दीवानी (मैं ईश्वरीय प्रेम में दीवानी/मस्तंग) हो (हो) रही (गई हूँ) ।",
        "english_gloss": "deevaani (ecstatic/mad in love) ho (becoming) rahi (I remain) ."
      },
      {
        "original": "ऐसी ज़हमत लोक ना पावन, मुल्लां घोल तवीज़ पिलावण,",
        "hindi_gloss": "ऐसी (इस विरह रूपी) ज़हमत (रोग को) लोक (संसारी लोग) ना (नहीं) पावन (समझ पाते), मुल्लां (मुल्ला-काज़ी) घोल (घोलकर) तवीज़ (तावीज़) पिलावण (पिलाते हैं),",
        "english_gloss": "aisi (such) zahmat (affliction) lok (worldly people) na (do not) paavan (comprehend), mullaan (priests/clerics) ghol (dissolving) taveez (amulets) pilaavan (make me drink),"
      },
      {
        "original": "पड़्हन अज़ीमत जिन्न बुलावन, सईआं शाह मदार खिडावण,",
        "hindi_gloss": "पड़्हन (पढ़ते हैं) अज़ीमत (मंत्र/आयतें) जिन्न (जिन्नात) बुलावन (बुलाकर भगाने के लिए), सईआं (सखियां) शाह (शाह) मदार (मदार का खेल) खिडावण (खिलाती हैं),",
        "english_gloss": "padhan (they recite) azeemat (spells/incantations) jinn (spirits) bulaavan (to invoke), saiyaan (friends) shah (Shah) madaar (Madar's rituals) khidaavan (perform),"
      },
      {
        "original": "मैं चुप्प हो रही ।",
        "hindi_gloss": "मैं (परंतु मैं तो) चुप्प (शांत/मौन) हो (होकर) रही (रह गई हूँ) ।",
        "english_gloss": "main (I) chupp (silent in trance) ho (becoming) rahi (abide) ."
      }
    ],
    "poetic_hindi": [
      "जुमेरात की सुहानी रात, न दुख न दर्द न पाप का भान,",
      "हमारा ही चोला पहनकर आया, स्वयं वो लीला रचने भगवान!",
      "",
      "जुमेरात की वेला आई, प्रेम-सुरा की गागर पाई,",
      "मस्त प्याला हाथ में आया, जात-पांत सब धूल मिलाई!",
      "दीवानी हो गई!",
      "इस प्रेम-रोग को जग न जाने, मुल्ला तावीज़ पिलावे आन;",
      "झाड़-फूँक कर जिन्न भगावें, सखियाँ करें टोना-टोटका विधान;",
      "मैं मौन मगन हो गई! ॥६॥"
    ],
    "poetic_english": [
      "Blessed Thursday night descends, where sorrow, pain, and sin decay;",
      "Donning our very human robe, He came Himself to watch the play!",
      "",
      "Thursday's holy dawn arrives; a jar of mystic wine bestowed,",
      "The cup of ecstasy touches my hand; creed and caste dissolve on the road,",
      "Drunk in love made whole!",
      "The world knows naught of this sweet plight; priests dissolve charms to heal my mind,",
      "Chanting incantations against ghosts, while maidens ritual spells unwind;",
      "Silent rests my soul! (6)"
    ],
    "sufi_commentary": "जुमेरात (गुरुवार की रात) सूफी परंपरा में दरगाहों, ज़िक्र और समा (कव्वाली) की पावन बेला है। 'उह जामा साडा पहन के, आया तमाशे आप' अद्वैत दर्शन का सर्वोच्च सत्य है—परमात्मा मनुष्य का रूप धारण करके स्वयं अपनी ही सृष्टि का तमाशा देखने आया है। रूढ़िवादी मौलवियों के तावीज़ और झाड़-फूँक इस इश्क के रोग को नहीं समझ सकते; साधक मौन (समाधि) में लीन हो जाता है।"
  },
  {
    "id": 7,
    "day": "जुंमा",
    "english_title": "Friday (Jumma): The Ever-New Splendor of Union",
    "season": "शुक्रवार (परम सिद्धि)",
    "mystical_theme": "परम मुक्ति, क्षमादान एवं शाश्वत मिलन (Cosmic Forgiveness & The Eternal Friday)",
    "lines_annotated": [
      {
        "original": "रोज़ जुंमे दे बखशियां, मैं जहियां अउगणहार।",
        "hindi_gloss": "रोज़ (दिन) जुंमे (जुमे/शुक्रवार) दे (के) बखशियां (बख्शी/क्षमा कर दी गईं), मैं (मुझ) जहियां (जैसी) अउगणहार (अवगुणों से भरी पापिनी) ।",
        "english_gloss": "roz (on the day of) jumme (Friday) de (of) bakhshiyaan (pardoned were), main (me) jahiyaan (like) auganhaar (flawed and sinful souls) ."
      },
      {
        "original": "फिर उह क्युं ना बखशशी, जेहड़ी पंज मुकीम गुज़ार।",
        "hindi_gloss": "फिर (फिर) उह (वह कृपालु प्रभु) क्युं (क्यों) ना (नहीं) बखशशी (बख्शेगा), जेहड़ी (जो आत्मा) पंज (पाँचों नमाज़ों/प्राणों को) मुकीम (एकाग्र होकर) गुज़ार (अर्पण करती है) ।",
        "english_gloss": "phir (then) uh (He) kyon (why) na (not) bakhshasi (shall pardon), jehdi (who) panj (the five prayers/vital breaths) mukeem (steadfastly) guzaar (offers) ."
      },
      {
        "original": "जुंमे दी होरों होर बहार, हुन मैं जाता सही सतार,",
        "hindi_gloss": "जुंमे (शुक्रवार) दी (की) होरों (नित नूतन) होर (अनोखी) बहार (बहार/आनंद है), हुन (अब) मैं (मैंने) जाता (पहचाना है) सही (सच्चा) सतार (अवगुणों को ढकने वाला सतगुरु),",
        "english_gloss": "jumme (of Friday) di (the) horon (ever newer) hor (wonder) bahaar (blossom), hun (now) main (I) jaata (realized) sahi (the true) sataar (Veiler of faults),"
      },
      {
        "original": "बीबी बांदी बेड़ा पार, सिर ते कदम धरेंदा यार,",
        "hindi_gloss": "बीबी (रानी हो या) बांदी (कनीज/दासी, सबका) बेड़ा (भवसागर से बेड़ा) पार (पार हो गया), सिर (मेरे शीश) ते (पर) कदम (अपने पावन चरण) धरेंदा (धरता है) यार (मेरा प्रियतम),",
        "english_gloss": "beebi (lady or) baandi (slave girl, all) beda (vessel) paar (crossed over), sir (upon head) te (on) kadam (His feet) dharenda (places) yaar (the Beloved),"
      },
      {
        "original": "सुहागन हो रही ।",
        "hindi_gloss": "सुहागन (मैं धन्य सुहागिन) हो (हो) रही (गई हूँ) ।",
        "english_gloss": "suhaagan (a blessed bride) ho (becoming) rahi (I abide) ."
      },
      {
        "original": "आशक हो हो गल्लां दस्सें, छोड़ मशूकां कंै वल्ल नस्सें,",
        "hindi_gloss": "आशक (आशिक) हो (होकर) हो (होकर) गल्लां (प्रेम की बातें) दस्सें (बताते हो), छोड़ (छोड़कर) मशूकां (मुझ प्रेमिका को) कंै (किस) वल्ल (ओर) नस्सें (दौड़ते हो),",
        "english_gloss": "aashak (as lover) ho (being) ho (being) gallaan (tales) dassen (you tell), chhod (forsaking) mashookaan (beloveds) kain (whither) vall (toward) nassen (do you run),"
      },
      {
        "original": "बुल्ल्हा शहु असाडे वस्सें, नित्त उठ खेडें नाले हस्सें,",
        "hindi_gloss": "बुल्ल्हा (हे बुल्ले शाह) शहु (प्रभु) असाडे (हमारे अंतर्मन में) वस्सें (बसते हैं), नित्त (नित्य) उठ (उठकर) खेडें (क्रीड़ा करते हैं) नाले (और साथ) हस्सें (हंसते हैं),",
        "english_gloss": "bullha (O Bulleh) shahu (the Master) asaade (within us) vassen (dwells), nitt (daily) utth (rising) kheden (plays) naale (and together) hassen (laughs),"
      },
      {
        "original": "गल लग्ग सो रही ।",
        "hindi_gloss": "गल (गले) लग्ग (लगकर) सो (सो/विश्राम पा) रही (रही हूँ) ।",
        "english_gloss": "gal (to bosom) lagg (clinging) so (sleeping in peace) rahi (I remain) ."
      },
      {
        "original": "जुंमे दी होरो होर बहार।",
        "hindi_gloss": "जुंमे (जुमे) दी (की) होरो (नित नूतन) होर (अनोखी) बहार (बहार है) ।",
        "english_gloss": "jumme di horo hor bahaar (ever newer and wondrous is Friday's bliss!) ."
      },
      {
        "original": "शाह इनायत दीन असाडा, दीन दुनी मकबूल असाडा,",
        "hindi_gloss": "शाह (गुरु) इनायत (शाह इनायत ही) दीन (धर्म/ईमान है) असाडा (हमारा), दीन (धर्म व) दुनी (संसार में वही) मकबूल (स्वीकृत/परम लक्ष्य) असाडा (हमारा),",
        "english_gloss": "shah (Master) inaayat (Inayat) deen (religion/faith) asaada (is ours), deen (faith and) duni (world in both accepted) makbool (approved) asaada (is ours),"
      },
      {
        "original": "बुल्ल्हा भुल्ला नमाज़ दुगाना, जद दा सुण्यां तान तराना,",
        "hindi_gloss": "बुल्ल्हा (बुल्ले शाह) भुल्ला (भूल गया है) नमाज़ (औपचारिक नमाज़ और) दुगाना (दो रकातें), जद (जब) दा (से) सुण्यां (सुना है प्रेम का) तान (तान व) तराना (गीत),",
        "english_gloss": "bullha (Bulleh) bhulla (has forgotten) namaaz (ritual prayer and) dugaana (two genuflections), jad (ever since) da (that) sunyaan (heard) taan (melody and) taraana (song of Love),"
      },
      {
        "original": "अकल कहे मैं ज़रा ना माना, इशक कूकेंदा तारो तार।",
        "hindi_gloss": "अकल (बुद्धि) कहे (जो कुछ कहे) मैं (मैं) ज़रा (तनिक भी) ना (नहीं) माना (मानती), इशक (इश्क) कूकेंदा (पुकारता है) तारो (तार-तार में) तार (एक रस) ।",
        "english_gloss": "akal (intellect) kahe (says what it may) main (I) zara (not a bit) na (do not) maana (heed), ishq (Love) kookenda (resounds) taaro (through every fiber) taar (in harmony) ."
      },
      {
        "original": "जुंमे दी होरो होर बहार।",
        "hindi_gloss": "जुंमे (जुमे) दी (की) होरो (नित नूतन) होर (अनोखी) बहार (बहार है) ।",
        "english_gloss": "jumme di horo hor bahaar (ever newer and wondrous is Friday's bliss!) ."
      }
    ],
    "poetic_hindi": [
      "जुमे के दिन बख्श दी गई, मुझ जैसी अवगुणहारी;",
      "फिर उसको क्यों न बख्शेगा, जो पाँचों पहर गुजारी!",
      "जुमे की नित-नूतन बहार! सच्चा सतार मैंने पहचाना,",
      "रानी हो या दासी, सबका बेड़ा पार लगाया, शीश पर प्रियतम ने पावन चरण धरे!",
      "मैं सदा-सुहागिन हो गई रे!",
      "आशिक होकर प्रेम की बातें सुनाते हो, मशूक छोड़ किस ओर भागते हो?",
      "बुल्ले शाह का शाह हमारे भीतर बसता, नित्य उठ खेलता और साथ हँसता!",
      "गले लगकर मैं सुख से सोती हूँ!",
      "जुमे की नित-नूतन बहार!",
      "शाह इनायत धर्म हमारा, दीन-दुनिया में मकबूल सहारा;",
      "बुल्ला भूला नमाज़-दुगाना, जब से सुना प्रेम-तराना!",
      "अक्ल कहे पर ज़रा न मानूँ, इश्क पुकारे तारो-तार,",
      "जुमे की नित-नूतन बहार! ॥७॥"
    ],
    "poetic_english": [
      "On Friday, pardon poured on me, a sinner steeped in stain;",
      "How shall He not forgive the soul that offers life unfeigned?",
      "Friday brings ever-newer bloom! The true Veiler of Faults I found;",
      "Queen and handmaid cross the stream, on holy freedom bound, He set His feet upon my head, the bridal crown I wear;",
      "A blessed bride forevermore I now remain!",
      "As a lover you speak of love, yet leaving the Beloved, whither do you run?",
      "Bulleh's Lord dwells within us, daily He rises, plays and laughs with us,",
      "Clinging to His breast, asleep in peace, free from earthly care!",
      "Friday brings ever-newer bloom!",
      "Shah Inayat is my religion, my faith and world complete;",
      "Bulleh forgot ritual postures when Love's sweet flute did greet!",
      "Reason may argue, I heed it not; Love echoes through every string,",
      "Ever newer and wondrous is the bliss that Friday's union brings! (7)"
    ],
    "sufi_commentary": "शुक्रवार (जुंमा) आध्यात्मिक सप्ताह का महामुकुट (Grand Finale) है। इस्लाम में शुक्रवार रहमत और सामूहिक इबादत का दिन है, परंतु बुल्ले शाह के लिए यह 'सतार' (अवगुणों को ढकने वाले दयालु परमात्मा) के साक्षात मिलन का उत्सव है। यहाँ पद-प्रतिष्ठा मिट जाती है ('बीबी बांदी बेड़ा पार')। बुल्ले शाह का परम उद्घोष है: 'शाह इनायत दीन असाडा'—सच्चे गुरु का प्रेम ही सर्वोच्च धर्म है, जिसके सम्मुख औपचारिक कर्मकांड गौण हो जाते हैं।"
  }
]

repair_line_records(athwara_annotations)
for work in athwara_annotations:
    work["poetic_hindi"] = [line for line in work["poetic_hindi"] if str(line).strip()]
    work["poetic_english"] = [line for line in work["poetic_english"] if str(line).strip()]

# Write JSON
json_path = os.path.join(OUTPUT_DATA_DIR, "athwara.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(athwara_annotations, f, ensure_ascii=False, indent=2)
print(f"Saved {len(athwara_annotations)} annotated days to {json_path}")

# Generate Bulleh_Shah_Athwara_Trilingual.md
md = [
    "# बाबा बुल्ले शाह : अठवारा (त्रिभाषी संस्करण)",
    "## Baba Bulleh Shah : Athwara (Trilingual Master Edition)\n",
    "> **Original Classical Punjabi in Devanagari • Word-by-Word Hindi Gloss • Word-by-Word English Gloss • Metered Poetic Translations • In-Depth Sufi Commentary**\n",
    "---\n",
    "## विषय-सूची (Table of Contents)\n"
]

for d in athwara_annotations:
    slug = d["day"].replace(' ', '-')
    md.append(f"- [{d['id']}. {d['day']}](#{d['id']}-{slug}) — *{d['english_title']}*")

md.append("\n---\n")

for d in athwara_annotations:
    slug = d["day"].replace(' ', '-')
    md.append(f"## {d['id']}. {d['day']}\n")
    md.append(f"### *{d['english_title']}*\n")
    md.append(f"**आध्यात्मिक विषय:** {d['mystical_theme']}  \n")
    
    # Original poem
    md.append("### मूल पाठ (Original Verses)\n")
    for l in d["lines_annotated"]:
        md.append(f"{l['original']}  ")
    md.append("\n---\n")

    # Word-by-word gloss
    md.append("### पद-वार अर्थ एवं शब्दार्थ (Word-by-Word Gloss)\n")
    for l in d["lines_annotated"]:
        md.append(f"**{l['original']}**  ")
        md.append(f"**हिन्दी शब्दार्थ:** {l['hindi_gloss']}  ")
        md.append(f"**English Gloss:** {l['english_gloss']}\n")

    # Poetic translations
    md.append("### काव्यात्मक अनुवाद (Poetic Translations)\n")
    md.append("#### हिन्दी काव्यात्मक भावार्थ (Hindi Poetic Meaning)\n")
    for pl in d["poetic_hindi"]:
        md.append(f"{pl}  " if pl else "")
    md.append("\n#### English Poetic Translation\n")
    for pel in d["poetic_english"]:
        md.append(f"*{pel}*  " if pel else "")
        
    # Sufi Commentary
    md.append("\n### दार्शनिक एवं सूफी व्याख्या (Sufi & Philosophical Commentary)\n")
    md.append(f"{d['sufi_commentary']}\n")
    md.append("\n---\n")

content = "\n".join(md)
with open(OUTPUT_MD, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Generated {OUTPUT_MD} ({len(content.encode('utf-8')) // 1024} KB, {len(md)} lines)")
