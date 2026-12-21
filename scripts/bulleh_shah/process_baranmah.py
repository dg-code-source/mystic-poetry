# -*- coding: utf-8 -*-
"""
Annotates and translates Baba Bulleh Shah's Baranmah (12 Months):
- Word-by-word Hindi and English glosses
- Metered Poetic Hindi & English translations
- In-depth Sufi Commentary
- Generates data/other_works/baranmah.json and Bulleh_Shah_Baranmah_Trilingual.md
"""

import os
import json
from repair_bulleh_glosses import repair_line_records

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTPUT_DATA_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah", "other_works")
os.makedirs(OUTPUT_DATA_DIR, exist_ok=True)
OUTPUT_MD = os.path.join(BASE_DIR, "content", "bulleh_shah", "Bulleh_Shah_Baranmah_Trilingual.md")

baranmah_annotations = [
  {
    "id": 1,
    "month": "अस्सू",
    "english_title": "Assu (September–October): The Cry of Longing",
    "season": "शरद ऋतु (Autumn)",
    "mystical_theme": "विरह का आरंभ एवं संदेश-प्रेषण (Awakening of Separation & The Message)",
    "lines_annotated": [
      {
        "original": "अस्सू लिखूं सन्देसवा वाचे मेरा पी ।",
        "hindi_gloss": "अस्सू (अश्विन/क्वार माह में) लिखूं (लिखती हूँ) सन्देसवा (प्रेम-संदेश/पाती) वाचे (पढ़े/बांचे) मेरा (मेरा) पी (प्रियतम/शौह) ।",
        "english_gloss": "assu (in autumn month of Assu) likhoon (I write) sandeswa (message/letter of love) vaache (may read) mera (my) pee (Beloved Lord) ."
      },
      {
        "original": "गमन किया तुम काहे को जो कलमल आया जी ।",
        "hindi_gloss": "गमन (प्रस्थान/दूर जाना) किया (किया) तुम (तुमने) काहे (किसलिए) को (को) जो (जिससे) कलमल (व्याकुल/तड़प) आया (आ गया है) जी (हृदय/मन में) ।",
        "english_gloss": "gaman (departure/parting) kiya (made) tum (you) kaahe (why) ko (unto) jo (that) kalmal (restless agony) aaya (has gripped) jee (my heart) ."
      },
      {
        "original": "अस्सू असां तुसाडी आस, साडी जिन्द तुसाडे पास,",
        "hindi_gloss": "अस्सू (अस्सू में) असां (हमें) तुसाडी (आपकी ही) आस (आशा/प्रतीक्षा है), साडी (हमारी) जिन्द (प्राण/जीवन) तुसाडे (आपके) पास (पास/अधीन है),",
        "english_gloss": "assu (in Assu) asaan (to us) tusaadi (of yours alone) aas (hope/yearning), saadi (our) jind (soul/life) tusaade (at your) paas (side/feet),"
      },
      {
        "original": "जिगर मुढ्ढ प्रेम दी लाश, दुक्खां हड्ड सुकाए मास,",
        "hindi_gloss": "जिगर (हृदय के) मुढ्ढ (मूल/गहराई में) प्रेम (इश्क) दी (की) लाश (चोट/दहन), दुक्खां (विरह के दुखों ने) हड्ड (हड्डियों व) सुकाए (सुखा दिए) मास (मांस को),",
        "english_gloss": "jigar (of heart) muddhh (at deep root) prem (of divine love) di (the) laash (smoldering wound), dukkhaan (by griefs) hadd (bones and) sukaaye (dried up) maas (flesh),"
      },
      {
        "original": "सूलां साड़ियां ।",
        "hindi_gloss": "सूलां (विरह की शूलों/कांटों ने) साड़ियां (जला/दहका दिया है) ।",
        "english_gloss": "soolaan (thorns/spikes of separation) saadiyaan (have scorched me) ."
      },
      {
        "original": "सूलां साड़ी रही बेहाल, मुट्ठी तदों ना गईआं नाल,",
        "hindi_gloss": "सूलां (शूलों ने) साड़ी (जलाया) रही (हो रही हूँ) बेहाल (बेसुध/व्याकुल), मुट्ठी (ठगी गई/अभागिन) तदों (तब) ना (नहीं) गईआं (गई) नाल (साथ में),",
        "english_gloss": "soolaan (by thorns) saadi (burnt) rahi (remain) behaal (distraught), mutthi (plundered/wretched me) tadon (then) na (did not) gaiyaan (go) naal (with Him),"
      },
      {
        "original": "उलटी प्रेम नगर दी चाल, बुल्ल्हा शहु दी करसां भाल,",
        "hindi_gloss": "उलटी (विपरीत/अनोखी है) प्रेम (इश्क के) नगर (शहर) दी (की) चाल (रीति), बुल्ल्हा (बुल्ले शाह) शहु (स्वामी) दी (की) करसां (करूँगी) भाल (खोज/तलाश),",
        "english_gloss": "ulti (inverted/mysterious) prem (of love's) nagar (realm) di (the) chaal (way), bullha (O Bulleh) shahu (the Supreme Master) di (of) karsaan (I shall seek) bhaal (quest),"
      },
      {
        "original": "प्यारे मारियां ।१।",
        "hindi_gloss": "प्यारे (प्रियतम के विरह बाणों ने) मारियां (मार डाला है) ।१।",
        "english_gloss": "pyaare (by the Beloved's darts) maariyaan (slain am I) .1."
      }
    ],
    "poetic_hindi": [
      "अस्सू में पाती लिखूं, बांचे मेरा पीव,",
      "क्यों परदेस सिधारे तुम, तड़पे मेरा जीव!",
      "",
      "अस्सू में बस तेरी आस, तेरे संग मेरी जान,",
      "अन्तर्मन में विरह-दहन, सूखे अस्थि-मसान।",
      "शूलों ने तन झुलसाया,",
      "हुई बेहाल मैं दुखियारी, संग न मुझको ले गए यार;",
      "उल्टी इस प्रेमनगर की चाल, बुल्ला ढूंढे शौह करतार!",
      "प्यारे के नैन-बाणों ने घायल मुझे बनाया! ॥१॥"
    ],
    "poetic_english": [
      "In Assu I write my heart's plea, may my Sweetheart read,",
      "Why did You depart so far, leaving my soul to bleed?",
      "",
      "In Assu, You remain my only hope, my breath rests in Your hand,",
      "Love's deep embers sear my core, drying flesh across the land.",
      "Cruel thorns have scorched my soul,",
      "Distraught and forsaken, why stayed I behind when You took flight?",
      "How wondrous and paradoxical is Love's mystic height!",
      "Bulleh seeks his Master Shahu, slain by Love made whole! (1)"
    ],
    "sufi_commentary": "बारहमाह का आरंभ आश्विन (अस्सू) मास से होता है, जो पतझड़ और वर्षा के अवसान का प्रतीक है। सूफी रहस्यवाद में यह सांसारिक सुखों के पतन और आत्मा में विरह-पीड़ा (इश्क हक़ीकी) के प्रथम जागरण का समय है। साधक अपनी प्रियतम परमात्मा (शाह इनायत) को आर्तभाव से पाती लिखता है। 'उलटी प्रेम नगर दी चाल' कबीर और बुल्ले शाह की साझी सूफी परंपरा है—जहाँ संसार में खोने वाला पाता है और मरने वाला ही अमर जीवन पाता है।"
  },
  {
    "id": 2,
    "month": "कत्तक",
    "english_title": "Kattak (October–November): The Alms of Union",
    "season": "हेमन्त (Late Autumn)",
    "mystical_theme": "अहंकार का त्याग एवं भिक्षा-याचना (Dissolution of Ego & Begging for Grace)",
    "lines_annotated": [
      {
        "original": "कहो कत्तक कैसी जो बण्यु कठन सो भोग ।",
        "hindi_gloss": "कहो (कहो सखी) कत्तक (कार्तिक माह में) कैसी (कैसी दशा है) जो (जो) बण्यु (बन पड़ा है) कठन (कठिन/असह्य) सो (वह) भोग (विरह-दुख का भोग) ।",
        "english_gloss": "kaho (tell me) kattak (in month of Kattak) kaisi (how) jo (which) banyu (has become) kathan (unbearable) so (that) bhog (suffering of longing) ."
      },
      {
        "original": "सीस कप्पर हत्थ जोड़ के मांगे भीख संजोग ।",
        "hindi_gloss": "सीस (सिर पर) कप्पर (वस्त्र/कफ़न बांधकर) हत्थ (हाथ) जोड़ (जोड़कर) के (के) मांगे (मांगती है) भीख (भिक्षा) संजोग (मिलन/संयोग की) ।",
        "english_gloss": "sees (head) kappar (cloth of renunciation) hatth (hands) jod (folding) ke (and) maange (begs) bheekh (alms) sanjog (of Divine Union) ."
      },
      {
        "original": "कत्तक ग्या तुम्बन कत्तन, लग्गी चाट तां होईआ अत्तण,",
        "hindi_gloss": "कत्तक (कार्तिक में) ग्या (छूट गया) तुम्बन (सूत धुनना व) कत्तन (चरखा कातना), लग्गी (लगी) चाट (इश्क की लगन) तां (तो) होईआ (हो गया सूना) अत्तण (सखियों का चरखा-समूह),",
        "english_gloss": "kattak (in Kattak) gya (vanished) tumban (carding) kattan (spinning), laggi (struck) chaat (passion's taste) taan (then) hoiya (deserted became) attan (spinning-wheel circle),"
      },
      {
        "original": "दर दर लग्गी धुंमां घत्तन, औखी घाट पुचाए पत्तण,",
        "hindi_gloss": "दर (द्वार) दर (द्वार पर) लग्गी (लगी) धुंमां (धूम/विलाप) घत्तन (मचाने), औखी (कठिन) घाट (भवसागर के घाट से) पुचाए (पार पहुँचा दे) पत्तण (सच्चे किनारे/पत्तन पर),",
        "english_gloss": "dar (door to) dar (door) laggi (began) dhummaan (commotion/cries) ghattan (to raise), aukhi (perilous) ghaat (whirlpool ferry) puchaaye (may lead safely to) pattan (the Shore of Salvation),"
      },
      {
        "original": "शामे वासते ।",
        "hindi_gloss": "शामे (प्रियतम/ईश्वर के) वासते (वास्ते/हेतु) ।",
        "english_gloss": "shaame (for the Beloved Master's) vaaste (sake alone) ."
      },
      {
        "original": "हुन मैं मोयी बेदरदा लोका, कोयी देयो उच्ची चड़्ह के होका,",
        "hindi_gloss": "हुन (अब) मैं (मैं) मोयी (मर गई हूँ हे) बेदरदा (निष्ठुर/बेदर्द) लोका (संसार के लोगो), कोयी (कोई तो) देयो (दे दे) उच्ची (ऊंचे स्थान पर) चड़्ह (चढ़कर) के (के) होका (पुकार/संदेश),",
        "english_gloss": "hun (now) main (I) moyi (am dying, O) bedarda (unfeeling) loka (people of world), koyi (someone) deyo (give) uchhi (on high) chadh (climbing) ke (and) hoka (proclamation/call),"
      },
      {
        "original": "मेरा उन संग नेहुं चिरोका, बुल्ल्हा शहु बिन जीवन औखा,",
        "hindi_gloss": "मेरा (मेरा) उन (उनके) संग (साथ) नेहुं (प्रेम) चिरोका (प्राचीन/युगों-युगों का है), बुल्ल्हा (बुल्ले शाह) शहु (प्रभु) बिन (बिना) जीवन (जीना) औखा (दूभर है),",
        "english_gloss": "mera (my) un (with Him) sang (with) nehun (love) chiroka (is eternal/since primordial dawn), bullha (O Bulleh) shahu (the Beloved Lord) bin (without) jeevan (life) aukha (is hard),"
      },
      {
        "original": "जांदा पास ते ।२।",
        "hindi_gloss": "जांदा (चला जा रहा है) पास (समीप) ते (ही काल) ।२।",
        "english_gloss": "jaanda (is slipping away) paas (from close) te (unto the end) .2."
      }
    ],
    "poetic_hindi": [
      "कहो री सखी! कार्तिक में कैसे कटे यह विरह-काल,",
      "शीश कफन बांधे मांगूं, प्रीतम के मिलन की भाल।",
      "",
      "छूट गया कातना-पिरोना, छूटा सखियों का समाज,",
      "दर-दर घूमे बावरी, कब पार करे साजन जहाज!",
      "श्याम के वास्ते!",
      "अरी बेदर्द दुनिया! मैं तो विरह में गई मारी,",
      "कोई तो पुकारे उनको, है मेरी प्रीत पुरानी भारी।",
      "बुल्ले शाह! प्रभु बिन जीना भारी, बीती जावे सांझ सवेरे! ॥२॥"
    ],
    "poetic_english": [
      "Speak, O sister, how to endure Kattak's sorrow and strain,",
      "With shorn pride and folded hands, I beg union free of pain.",
      "",
      "Spinning and wheel are all forgotten, the maidens' ring left behind,",
      "At every door I cry aloud, may the ferryman my vessel bind,",
      "For my Sweetheart's sake!",
      "O pitiless world, I perish here, will no one climb and cry?",
      "My bond with Him is primordial, born before the ancient sky!",
      "Without Master Shahu, life is torment; youth ebbs in grief's wake. (2)"
    ],
    "sufi_commentary": "कार्तिक माह में आत्मा अपने सांसारिक दायित्वों (चरखा कातना, गृहस्थी के ताने-बाने) से विरक्त हो जाती है। 'सीस कप्पर हत्थ जोड़ के मांगे भीख संजोग' सूफी फकीरी की चरम अवस्था का चित्रण है—जहाँ साधक स्वयं को एक याचक मानकर केवल दीदारे-इलाही की भिक्षा मांगता है। प्रेम 'चिरोका' (अलस्त के दिन का) है, यह सांसारिक नहीं बल्कि रूहानी नाता है।"
  },
  {
    "id": 3,
    "month": "मघ्घर",
    "english_title": "Magghar (November–December): The Fire in the Bones",
    "season": "शीत ऋतु का आरंभ (Onset of Winter)",
    "mystical_theme": "ज्ञान-पाखंड का त्याग एवं अंतःकरण की अग्नि (Beyond Scripture: Burning for the Real)",
    "lines_annotated": [
      {
        "original": "मघ्घर मैं कर रहियां सोध के सभ उच्चे नीचे वेख ।",
        "hindi_gloss": "मघ्घर (मार्गशीर्ष/अगहन में) मैं (मैंने) कर (करके) रहियां (देख लिया) सोध (शोध/खोज) के (करके) सभ (सारे) उच्चे (ऊंचे व) नीचे (नीचे पंथों को) वेख (देखकर) ।",
        "english_gloss": "magghar (in Magghar) main (I) kar (doing) rahiyaan (have completed) sodh (scrutiny/search) ke (and) sabh (all) uchhe (high and) neeche (low paths) vekh (surveying) ."
      },
      {
        "original": "पड़्ह पंडत पोथी भाल रहे हरि हरि से रहे अलेख ।",
        "hindi_gloss": "पड़्ह (पढ़कर) पंडत (पंडित/विद्वान) पोथी (शास्त्र/किताबें) भाल (ढूंढ) रहे (रहे हैं पर), हरि (प्रभु) हरि (परमेश्वर) से (तो उनसे) रहे (रह गए) अलेख (अलख/अकथनीय) ।",
        "english_gloss": "padh (reading) pandat (scholars/priests) pothi (scriptures) bhaal (seeking) rahe (remain), hari (the Lord) hari (God) se (yet from them) rahe (remains) alekh (unwritten/beyond words) ."
      },
      {
        "original": "मघ्घर मैं घर किद्धर जांदा, राकश नेहुं हड्डां नूं खांदा,",
        "hindi_gloss": "मघ्घर (मघ्घर में) मैं (मेरा) घर (आशियाना) किद्धर (किधर) जांदा (जाए), राकश (राक्षस समान भयंकर) नेहुं (इश्क) हड्डां (हड्डियों) नूं (को) खांदा (खाए जा रहा है),",
        "english_gloss": "magghar (in Magghar) main (my) ghar (home/refuge) kiddhar (where) jaanda (can go), raakash (like a demon) nehun (passion) haddaan (bones) noon (unto) khaanda (is gnawing),"
      },
      {
        "original": "सड़ सड़ जिय प्या कुरलांदा, आवे लाल किसे दा आंदा,",
        "hindi_gloss": "सड़ (सुलग) सड़ (सुलगकर) जिय (प्राण) प्या (पड़ा हुआ) कुरलांदा (क्रंदन कर रहा है), आवे (आ जाए) लाल (प्रियतम लाल) किसे (किसी के) दा (द्वारा) आंदा (लाया हुआ),",
        "english_gloss": "sad (burning) sad (burning) jiya (soul) pya (lies) kurlaanda (lamenting), aave (might arrive) laal (beloved jewel) kise (by someone) da (of) aanda (brought forth),"
      },
      {
        "original": "बांदी हो रहां ।",
        "hindi_gloss": "बांदी (उनकी दासी/कनीज) हो (होकर) रहां (रहूँगी) ।",
        "english_gloss": "baandi (handmaiden/slave) ho (becoming) rahaan (I shall abide) ."
      },
      {
        "original": "जो कोयी सानूं यार मिलावे, सोज़े-अलम थीं सरद करावे,",
        "hindi_gloss": "जो (जो) कोयी (कोई) सानूं (मुझे) यार (प्रियतम से) मिलावे (मिला दे), सोज़े-अलम (दुख की ज्वाला) थीं (से) सरद (शीतल/शांत) करावे (कर दे),",
        "english_gloss": "jo (whoever) koyi (any) saanoon (unto me) yaar (the Beloved) milaave (unites), soze-alam (from grief's blazing furnace) theen (from) sarad (cool/healed) karaave (renders),"
      },
      {
        "original": "चिख़ा तों बैठी सती उठावे, बुल्ल्हा शौह बिन नींद ना आवे,",
        "hindi_gloss": "चिख़ा (चिता) तों (पर) बैठी (बैठ चुकी) सती (सती को) उठावे (उबार ले), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) बिन (बिना) नींद (चैन की नींद) ना (नहीं) आवे (आती),",
        "english_gloss": "chikha (funeral pyre) ton (upon) baithi (seated) sati (devoted sati) uthaave (rescues/lifts), bullha (O Bulleh) shahu (Lord) bin (without) neend (sleep) na (never) aave (comes),"
      },
      {
        "original": "भावें सो रहां ।३।",
        "hindi_gloss": "भावें (चाहे शय्या पर) सो (सोती भी) रहां (रहूँ) ।३।",
        "english_gloss": "bhaaven (even if on bed) so (lying asleep) rahaan (I remain) .3."
      }
    ],
    "poetic_hindi": [
      "मघ्घर में मैंने खोज लिया, देख लिए सब ऊंचे-नीचे मत,",
      "पोथी पढ़-पढ़ पंडित हारे, अलख रहे वो प्यारे सत!",
      "",
      "कहाँ जाऊं इस मघ्घर में, इश्क दानव बन अस्थि चबाये,",
      "सुलग-सुलग मन रोये मेरा, कोई तो मेरे लाल को लाये!",
      "दासी बन रहूँगी!",
      "जो कोई प्यारे यार मिलावे, विरह की तपन से शांत करावे;",
      "चिता चढ़ी इस सती को तारे, बुल्ला शौह बिन नींद न आवे!",
      "करवट बदलूँ रात भर! ॥३॥"
    ],
    "poetic_english": [
      "In Magghar I explored it all, surveying high and low degree,",
      "Scholars pore over scrolls in vain, yet God remains Unfathomed, free!",
      "",
      "Where shall I turn in bitter cold? Love's giant gnaws my marrow dry,",
      "Smoldering slow, my spirit weeps; bring back my Jewel before I die!",
      "His handmaid I shall be!",
      "Whoever brings my Friend to me, cooling this blazing furnace pyre,",
      "Rescuing a sati from the flame—without Master Shahu, sleep denies its tire,",
      "Though tossing restlessly! (3)"
    ],
    "sufi_commentary": "मघ्घर मास में बाहरी किताबी ज्ञान की व्यर्थता उजागर होती है। बुल्ले शाह स्पष्ट करते हैं कि पोथियाँ पढ़ने वाले पंडित अलख ईश्वर तक नहीं पहुँच सकते। आंतरिक विरह एक अग्नि (सोज़े-अलम) है जो साधक की वासनाओं को भस्म कर देती है। यहाँ 'सती' का रूपक विरहिणी आत्मा के पूर्ण समर्पण (फना) को दर्शाता है।"
  },
  {
    "id": 4,
    "month": "पोह",
    "english_title": "Poh (December–January): Frost on the Heath",
    "season": "कड़कड़ाती शीत (Bitter Winter)",
    "mystical_theme": "अकेलापन एवं मारूथल की अग्नि (Desolation in the Winter Wilderness)",
    "lines_annotated": [
      {
        "original": "पोह हुन पुछूं जा के तुम न्यारे रहो क्युं मीत ।",
        "hindi_gloss": "पोह (पौष मास में) हुन (अब) पुछूं (पूछती हूँ) जा (जाकर) के (कि) तुम (आप) न्यारे (अलग/विमुख) रहो (रहते हो) क्युं (क्यों) मीत (हे सखा/मित्र) ।",
        "english_gloss": "poh (in freezing Poh) hun (now) puchhoon (I ask) ja (going) ke (that) tum (you) nyaare (aloof/apart) raho (remain) kyon (why) meet (O Friend) ."
      },
      {
        "original": "किस मोहन मन मोह ल्या जो पत्थर कीनो चीत ।",
        "hindi_gloss": "किस (किस) मोहन (मोहिनी/अन्य आकर्षण ने) मन (आपका मन) मोह (चुरा/मोह) ल्या (लिया है) जो (जिससे) पत्थर (पाषाणवत् कठोर) कीनो (कर लिया) चीत (हृदय को) ।",
        "english_gloss": "kis (which) mohan (enchantress/allure) man (your heart) moh (charmed) lya (has taken) jo (that) patthar (into stone) keeno (you turned) cheet (your soul) ."
      },
      {
        "original": "पानी पोह पवन भट्ठ पईआं, लद्दे होत तां उघड़ गईआं,",
        "hindi_gloss": "पानी (शीतल जल व) पोह (पौष की) पवन (बर्फीली वायु) भट्ठ (भट्ठी समान तप्त) पईआं (प्रतीत होती है), लद्दे (लादे गए) होत (दुखों से) तां (तो) उघड़ (उजाड़/अनावृत) गईआं (हो गई हूँ),",
        "english_gloss": "paani (water and) poh (Poh's) pavan (icy gale) bhatth (like blazing furnace) paiyaan (seem to burn), ladde (laden with) hot (griefs) taan (then) ughad (exposed/stripped bare) gaiyaan (I have become),"
      },
      {
        "original": "ना संग मापे सज्जन सईआं, प्यारे इशक चवाती लईआं,",
        "hindi_gloss": "ना (न तो) संग (साथ हैं) मापे (माता-पिता), सज्जन (सज्जन) सईआं (सहेलियाँ), प्यारे (प्रियतम के) इशक (इश्क ने) चवाती (अग्नि की मशाल/चिंगारी) लईआं (सुलगा दी है),",
        "english_gloss": "na (neither) sang (with me are) maape (parents), sajjan (kinsmen) saiyaan (friends), pyaare (the Beloved's) ishq (Divine Love) chavaati (a burning brand) laiyaan (has ignited),"
      },
      {
        "original": "दुक्खां रोलियां ।",
        "hindi_gloss": "दुक्खां (दुखों ने धूल में) रोलियां (रौल/रौंद दिया है) ।",
        "english_gloss": "dukkhaan (by woes) roliyaan (I am trampled into dust) ."
      },
      {
        "original": "कड़ कड़ कप्पन कड़क ड्राए, मारूथल विच बेड़े पाए,",
        "hindi_gloss": "कड़ (कड़कड़ाती ठंड में अंग) कड़ (कांपते हैं) कप्पन (कंपन से) कड़क (बिजली की कड़क) ड्राए (डराती है), मारूथल (तप्त रेगिस्तान) विच (में जैसे) बेड़े (नाव) पाए (फंस गई हो),",
        "english_gloss": "kad (shivering cold) kad (and shaking) kappan (trembling) kadak (thunderbolts) draaye (frighten me), maaruthal (in the arid desert) vich (within) bede (boats) paaye (have been stranded),"
      },
      {
        "original": "ज्यूंदी मोयी नी मेरी माए, बुल्ल्हा शौह क्युं अजे ना आए,",
        "hindi_gloss": "ज्यूंदी (जीते जी) मोयी (मर गई हूँ) नी (हे) मेरी (मेरी) माए (मां), बुल्ल्हा (बुल्ले शाह के) शौह (स्वामी) क्युं (क्यों) अजे (अभी तक) ना (नहीं) आए (आए),",
        "english_gloss": "jyundi (living yet) moyi (dead am I) nee (O) meri (my) maaye (mother), bullha (Bulleh's) shahu (Master Lord) kyon (why) aje (still) na (not) aaye (has come),"
      },
      {
        "original": "हंझू डोहलियां ।४।",
        "hindi_gloss": "हंझू (आंसुओं को) डोहलियां (बहा/उड़ेल रही हूँ) ।४।",
        "english_gloss": "hanjhoo (tears of blood) dohliyaan (I pour forth) .4."
      }
    ],
    "poetic_hindi": [
      "पोह में पूछूं जाकर प्रीतम, क्यों तुम मुझसे दूर रहे?",
      "किस मोहन ने मन मोहा तेरा, पत्थर क्यों यह चित्त भये?",
      "",
      "शीत-पवन भी भट्ठी लागे, विरह-भार ने तन तोड़ा,",
      "न माता-पिता, न सखी-सहेली, इश्क-मशाल ने सब छोड़ा!",
      "दुखों ने धूल बनाया!",
      "कांपे अंग और थर-थर काया, मरुस्थल में ज्यों नाव फंसी;",
      "जीते जी मैं मर गई अम्मा! बुल्ला शौह क्यों दर न आया?",
      "नयनों से नीर बहाया! ॥४॥"
    ],
    "poetic_english": [
      "In frozen Poh I go to ask: why do You stay so far away?",
      "What charm has turned Your heart to flint, turning from love astray?",
      "",
      "Poh's icy wind scorches like fire; beneath grief's load I bend and break,",
      "No kin, no mother, no comrade stands; Love's torch has kept my soul awake,",
      "By sorrows crushed to clay!",
      "My limbs shake in the howling gale, like stranded ships on desert sands;",
      "O mother, dead while yet alive—why comes not Shahu to these lands?",
      "My weeping tears hold sway! (4)"
    ],
    "sufi_commentary": "पौष की हाड़ कंपाने वाली ठंड विरहिणी के लिए भट्ठी बन जाती है—यह सूफी विरोधाभास (paradox) है जहाँ बाह्य शीतलता अंतःकरण के ताप को नहीं बुझा पाती। आत्मा सांसारिक बंधनों (माता-पिता, सहेलियों) से पूर्णतः विच्छिन्न हो चुकी है। मरुस्थल में नाव का फंसना सांसारिक साधनों की निरर्थकता को दर्शाता है; केवल ईश्वरीय कृपा ही पार लगा सकती है।"
  },
  {
    "id": 5,
    "month": "माघ",
    "english_title": "Magh (January–February): The True Pilgrimage",
    "season": "शिशिर (Late Winter)",
    "mystical_theme": "अन्तर्तीर्थ एवं इश्क की अज़ान (Inner Ablution & Love's Call to Prayer)",
    "lines_annotated": [
      {
        "original": "माघी नहावन मैं चल्ली जो तीरथ कर सम्यान ।",
        "hindi_gloss": "माघी (माघ संक्रांति पर) नहावन (स्नान करने) मैं (मैं) चल्ली (चली) जो (जो कि) तीरथ (तीर्थों पर) कर (करके) सम्यान (तैयारी/सामान) ।",
        "english_gloss": "maghi (on festival of Maghi) nahaavan (to bathe) main (I) challi (set out) jo (who) teerath (to holy shrines) kar (making) samyaan (preparation) ."
      },
      {
        "original": "गज्ज गज्ज बरसे मेघला मैं रो रो करां इशनान ।",
        "hindi_gloss": "गज्ज (गरज) गज्ज (गरजकर) बरसे (बरसता है) मेघला (आंसुओं का बादल), मैं (मैं तो) रो (रो) रो (रोकर) करां (करती हूँ) इशनान (स्नान) ।",
        "english_gloss": "gajj (thundering) gajj (and rumbling) barse (pours) meghla (cloud of weeping), main (I) ro (weeping) ro (weeping) karaan (perform) ishnaan (my ablution) ."
      },
      {
        "original": "माघ महीने गए उलांघ, नवीं मुहबत बहुती तांघ,",
        "hindi_gloss": "माघ (माघ के) महीने (महीने भी) गए (बीतते) उलांघ (लांघ/गुजर गए), नवीं (नित्य नूतन) मुहबत (इश्क की) बहुती (प्रबल) तांघ (तड़प/उत्कंठा है),",
        "english_gloss": "magh (of Magh) maheene (months) gaye (went) ulaangh (passing by), naveen (ever new) muhabat (of Divine Love) bahuti (intense) taangh (yearning),"
      },
      {
        "original": "इशक मुअज़्ज़न दित्ती बांग, पड़्हां नमाज़ पिया दी तांघ,",
        "hindi_gloss": "इशक (इश्क रूपी) मुअज़्ज़न (मुअज़्ज़िन ने) दित्ती (दी है) बांग (अज़ान की पुकार), पड़्हां (पढ़ती हूँ) नमाज़ (प्रेम की नमाज़) पिया (प्रियतम की) दी (की) तांघ (लगन में),",
        "english_gloss": "ishq (Love as) mu'azzan (the muezzin) ditti (has called) baang (the call to prayer), padhaan (I offer) namaaz (the prayer of longing) piya (Beloved) di (for) taangh (yearning),"
      },
      {
        "original": "दुआईं की करां ।",
        "hindi_gloss": "दुआईं (अब इसके सिवा और कौन सी दुआ) की (क्या) करां (मांगूँ) ।",
        "english_gloss": "duaaeen (what prayers) ki (what) karaan (can I make else) ."
      },
      {
        "original": "आखां प्यारे मैं वल्ल आ तेरे मुक्ख वेखन दा चाअ,",
        "hindi_gloss": "आखां (कहती हूँ) प्यारे (हे प्रियतम) मैं (मेरी) वल्ल (ओर) आ (आओ), तेरे (तेरे) मुक्ख (मुखड़े को) वेखन (देखने) दा (का) चाअ (तीव्र चाव/उमंग है),",
        "english_gloss": "aakhaan (I implore) pyaare (O Beloved) main (my) vall (toward) aa (come), tere (your) mukkh (face) vekhan (to behold) da (the) chaa (fervent joy),"
      },
      {
        "original": "भावें होर तत्ती नूं ताअ, बुल्ल्हा शौह नूं आण मिला,",
        "hindi_gloss": "भावें (चाहे) होर (और अधिक) तत्ती (तप्त/दुखियारी) नूं (को) ताअ (तपा लो), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु से) नूं (को) आण (लाकर) मिला (मिला दो),",
        "english_gloss": "bhaaven (though) hor (further) tatti (wretched heart) noon (unto) taa (scorch), bullha (O Bulleh) shahu (the Master) noon (unto) aan (coming) mila (unite),"
      },
      {
        "original": "तेरी हो रहां ।५।",
        "hindi_gloss": "तेरी (सदा तेरी ही) हो (होकर) रहां (रहूँगी) ।५।",
        "english_gloss": "teri (yours alone) ho (becoming) rahaan (I shall remain) .5."
      }
    ],
    "poetic_hindi": [
      "माघी नहाने लोग चले, तीर्थ-स्नान की ठाने बात,",
      "विरह-मेघ बरसे नैनों से, आंसुओं में नहाऊं दिन-रात!",
      "",
      "माघ मास भी बीता जाए, प्रेम-लगन की नूतन चाह,",
      "इश्क मुअज़्ज़िन अज़ान सुनावे, पिया-नमाज़ ही मेरी राह!",
      "क्या और दुआ मांगूँ!",
      "मुखड़ा दिखा दे प्यारे यार, नैनों को तेरे दीदार का चाव;",
      "चाहे जितना तपा ले मुझको, बुल्ला शौह से दे मिलाव!",
      "तेरी ही होकर रहूँ! ॥५॥"
    ],
    "poetic_english": [
      "Crowds go to bathe on Maghi's feast at shrines across the land,",
      "Yet thunderclouds weep from my eyes; in grief's own bath I stand!",
      "",
      "Magh departs on chilling breeze, love's longing ever new and high,",
      "Love's Muezzin sounds the sacred call across my inner sky!",
      "What other prayer remains?",
      "Come to me, Beloved Love, my soul thirsts for Your face;",
      "Sear this burning heart once more, but grant Master Shahu's embrace,",
      "Forever in Your grace! (5)"
    ],
    "sufi_commentary": "माघ स्नान की बाह्य परंपरा के विपरीत बुल्ले शाह आंतरिक तीर्थ का निरूपण करते हैं—सच्चा स्नान बाहरी जल में नहीं, बल्कि विरह के पवित्र आंसुओं में है। 'इशक मुअज़्ज़न दित्ती बांग' बुल्ले शाह की अनूठी सूफी कल्पना है, जहाँ प्रेम ही मुअज़्ज़िन बनकर अंतरात्मा को सजदे में झुकाता है।"
  },
  {
    "id": 6,
    "month": "फग्गन",
    "english_title": "Phaggan (February–March): The Blood-Red Holi",
    "season": "वसंत ऋतु का आगमन (Arrival of Spring)",
    "mystical_theme": "वसंत की होली और विरह के रंग (Holi of the Soul: Pierced by Love's Arrow)",
    "lines_annotated": [
      {
        "original": "फग्गन फुले खेत ज्युं बण तिन फूल सिंगार ।",
        "hindi_gloss": "फग्गन (फाल्गुन में) फुले (फूल उठे हैं) खेत (खेत), ज्युं (जैसे) बण (वन) तिन (तृण/उपवन) फूल (फूलों का) सिंगार (श्रृंगार धारण किए हों) ।",
        "english_gloss": "phaggan (in Phaggan) phule (bloomed) khet (fields), jyun (as though) ban (woods) tin (blades of grass) phool (blossoms') singaar (adornment wear) ."
      },
      {
        "original": "हर डाली फुल्ल पत्तियां गल फूलन दे हार ।",
        "hindi_gloss": "हर (प्रत्येक) डाली (डाल पर) फुल्ल (पुष्प व) पत्तियां (नवपल्लव हैं), गल (गले में) फूलन (फूलों) दे (के) हार (हार सजे हैं) ।",
        "english_gloss": "har (every) daali (bough) phull (flowers and) pattiaan (leaves), gal (in neck) phoolan (of flowers) de (the) haar (garlands rest) ."
      },
      {
        "original": "होरी खेलन सईआं फग्गन, मेरे नैन झलारीं वग्गण,",
        "hindi_gloss": "होरी (होली) खेलन (खेलती हैं) सईआं (सहेलियाँ) फग्गन (फाल्गुन में), मेरे (पर मेरे) नैन (नेत्रों से) झलारीं (झरनों समान अश्रु) वग्गण (बह रहे हैं),",
        "english_gloss": "hori (Holi) khelan (play) saiyaan (the maidens) phaggan (in Phaggan), mere (my) nain (eyes) jhalaareen (like torrent cascades) vaggan (flow),"
      },
      {
        "original": "औखे ज्युंद्यां दे दिन तग्गन, सीने बान प्रेम दे लग्गण,",
        "hindi_gloss": "औखे (कठिनता से) ज्युंद्यां (जीते जी) दे (के) दिन (दिन) तग्गन (कटते हैं), सीने (हृदय में) बान (तीर) प्रेम (इश्क) दे (के) लग्गण (चुभते हैं),",
        "english_gloss": "aukhe (with hardship) jyundyaan (of living) de (the) din (days) taggan (pass), seene (in bosom) baan (arrows) prem (of Love) de (the) laggan (strike deep),"
      },
      {
        "original": "होरी हो रही ।",
        "hindi_gloss": "होरी (होली) हो (हो) रही (रही है) ।",
        "english_gloss": "hori (Holi's frenzy) ho (is being) rahi (celebrated) ."
      },
      {
        "original": "जो कुझ रोज़ अज़ल थीं होई, लिखी कलम ना मेटे कोई,",
        "hindi_gloss": "जो (जो) कुझ (कुछ) रोज़ (दिवस) अज़ल (सृष्टि के प्रथम दिन/तकदीर) थीं (से) होई (तय हुआ), लिखी (विधाता की लिखी) कलम (लेख को) ना (नहीं) मेटे (मिटा सकता) कोई (कोई भी),",
        "english_gloss": "jo (whatever) kujh (something) roz (on Day of) azal (Eternity) theen (from) hoyi (transpired), likhi (written) kalam (the pen's decree) na (none) mete (can erase) koyi (anyone),"
      },
      {
        "original": "दुक्खां सूलां दित्ती ढोई, बुल्ल्हा शौह नूं आखो कोई,",
        "hindi_gloss": "दुक्खां (दुखों व) सूलां (विरह-कांटों ने) दित्ती (दी है) ढोई (सहारा/घेर लिया है), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) नूं (को) आखो (कहे) कोई (कोई जाकर),",
        "english_gloss": "dukkhaan (griefs and) soolaan (thorns) ditti (have given) dhoi (shelter/company), bullha (O Bulleh) shahu (the Master) noon (unto) aakho (tell) koyi (someone),"
      },
      {
        "original": "जिस नूं रो रही ।६।",
        "hindi_gloss": "जिस (जिसके विरह में) नूं (को मैं) रो (रो) रही (रही हूँ) ।६।",
        "english_gloss": "jis (for whom) noon (unto) ro (weeping) rahi (I remain) .6."
      }
    ],
    "poetic_hindi": [
      "फाल्गुन में फूले सब खेत, डाल-डाल श्रृंगार सजा,",
      "गले में फूलों के हैं हार, प्रकृति का उत्सव है रज़ा!",
      "",
      "सखियाँ खेलें रंग-गुलाल, मेरे नयनों से बहती धार,",
      "जीना हुआ कठिन अब मोरा, सीने बींधे तीर कटार!",
      "होली मची रे!",
      "जो लिखा था रोज-ए-अजल से, उस लेख को मेटे कौन?",
      "शूलों ने मुझे आ घेरा, बुल्ला शौह क्यों साधे मौन?",
      "जिसके लिए रो रही! ॥६॥"
    ],
    "poetic_english": [
      "In Phaggan bloom the joyful fields, woods wear their floral gown,",
      "On every bough soft petals rest, green branches bowing down.",
      "",
      "Maidens dance in Holi's colors, while tears stream down my cheeks,",
      "Life's days drag heavy on my soul, Love's arrow pierced and speaks!",
      "While Holi plays around!",
      "What was penned on primal dawn, no eraser can undo;",
      "Sorrows and thorns have claimed my heart—will someone tell my Shahu,",
      "For whom my tears abound? (6)"
    ],
    "sufi_commentary": "फाल्गुन (होली) का महीना बाह्य जगत में उल्लास लाता है, परंतु विरहिणी के लिए यह आंसुओं की लालिमा में बदल जाता है। 'रोज़ अज़ल थीं होई' कुरान के 'अलस्तु बिरब्बिकुम' (क्या मैं तुम्हारा रब नहीं हूँ?) के अहद की याद दिलाता है। साधक का विरह कोई आकस्मिक घटना नहीं, बल्कि अनादि काल से निर्धारित आध्यात्मिक प्रारब्ध है।"
  },
  {
    "id": 7,
    "month": "चेत",
    "english_title": "Chet (March–April): Surrender of the Ego",
    "season": "वसंत का चरमोत्कर्ष (Peak of Spring)",
    "mystical_theme": "आत्म-समर्पण एवं अहंकार की पराजय (Absolute Surrender: Losing Self to Win the Beloved)",
    "lines_annotated": [
      {
        "original": "चेत चमन विच कोइलां नित्त कू कू करन पुकार ।",
        "hindi_gloss": "चेत (चैत्र मास में) चमन (उपवन) विच (में) कोइलां (कोयलें) नित्त (नित्य) कू (कू-) कू (कू) करन (करती हैं) पुकार (पुकार/गान) ।",
        "english_gloss": "chet (in Chet) chaman (in gardens) vich (within) koilaan (cuckoos) nitt (ceaselessly) koo (coo-) koo (coo) karan (make) pukaar (call) ."
      },
      {
        "original": "मैं सुन सुन झुर झुर मर रही कब घर आवे यार ।",
        "hindi_gloss": "मैं (मैं) सुन (सुन) सुन (सुनकर) झुर (झुर) झुर (झुरकर/तड़पकर) मर (मर) रही (रही हूँ कि) कब (कब) घर (मेरे हृदय-गृह) आवे (आएगा) यार (प्रियतम) ।",
        "english_gloss": "main (I) sun (hearing) sun (and hearing) jhur (wasting) jhur (in sorrow) mar (perishing) rahi (remain) kab (when) ghar (home) aave (shall come) yaar (my Beloved) ."
      },
      {
        "original": "हुन की करां जो आया चेत, बण तिन फूल रहे सभ खेत,",
        "hindi_gloss": "हुन (अब) की (क्या) करां (करूँ) जो (जो) आया (आ गया) चेत (चैत्र), बण (वन) तिन (तृण) फूल (फूल) रहे (रहे हैं) सभ (समस्त) खेत (खलिहान),",
        "english_gloss": "hun (now) ki (what) karaan (shall I do) jo (since) aaya (has arrived) chet (Chet), ban (woods) tin (meadows) phool (flowering) rahe (are) sabh (all) khet (fields),"
      },
      {
        "original": "देंदे आपना अंत ना भेत, साडी हार तुसाडी जेत,",
        "hindi_gloss": "देंदे (वे देते) आपना (अपना) अंत (रहस्य) ना (नहीं) भेत (भेद), साडी (हमारी) हार (पराजय है और) तुसाडी (आपकी) जेत (विजय है),",
        "english_gloss": "dende (He gives) aapna (His) ant (inner core) na (not) bhet (secret), saadi (our) haar (defeat) tusaadi (your) jet (victory),"
      },
      {
        "original": "हुन मैं हारियां ।",
        "hindi_gloss": "हुन (अब) मैं (मैं) हारियां (हार गई हूँ) ।",
        "english_gloss": "hun (now) main (I) haariyaan (have surrendered/lost) ."
      },
      {
        "original": "हुन मैं हार्या आपना आप, तुसाडा इशक असाडा खाप,",
        "hindi_gloss": "हुन (अब) मैं (मैंने) हार्या (त्याग/हार दिया है) आपना (अपना) आप (अहंकार/अस्तित्व), तुसाडा (आपका) इशक (इश्क) असाडा (हमारा) खाप (विनाशक/सर्वस्व है),",
        "english_gloss": "hun (now) main (I) haarya (have yielded) aapna (my own) aap (selfhood/ego), tusaada (Your) ishq (Love) asaada (our) khaap (dissolution/all),"
      },
      {
        "original": "तेरे नेहुं दा शुक्या ताप, बुल्ल्हा शौह की लायआ पाप,",
        "hindi_gloss": "तेरे (तेरे) नेहुं (प्रेम) दा (का) शुक्या (दहक उठा है) ताप (ज्वर/ताप), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) की (क्या) लायआ (लगा दिया है) पाप (दोष),",
        "english_gloss": "tere (Your) nehun (of passion) da (the) shukya (roaring) taap (fever), bullha (O Bulleh) shahu (Master Lord) ki (what) laaya (have I incurred) paap (sin),"
      },
      {
        "original": "कारे हारियां ।७।",
        "hindi_gloss": "कारे (सारे कर्म-प्रयत्न में) हारियां (हार गई हूँ) ।७।",
        "english_gloss": "kaare (in all my striving) haariyaan (I am vanquished) .7."
      }
    ],
    "poetic_hindi": [
      "चेत-चमन में कोयल बोले, कू-कू करे पुकार री,",
      "सुन-सुन कर मैं झुर-झुर हारी, कब घर आवे यार री!",
      "",
      "क्या करूँ अब आया चैत, महके उपवन महके खेत,",
      "अपना भेद न देता साजन, उसकी जीत मेरी है हार!",
      "मैं तो हार गई!",
      "हार दिया मैंने अपना आपा, तेरा इश्क बना मेरा नाश,",
      "तेरे प्रेम का ज्वर दहकावे, बुल्ला शौह क्यों रूठा आज?",
      "सारे जतन मैं हार गई! ॥७॥"
    ],
    "poetic_english": [
      "In Chet's green bowers cuckoos sing, calling their tender note,",
      "Listening, I waste in agony: when comes the Friend remote?",
      "",
      "What shall I do as Chet arrives, when fields and woodlands shine?",
      "He keeps His sacred mystery veiled; the victory is Thine, the loss is mine,",
      "Now I am undone!",
      "I have surrendered my very ego, Your Love consumes my breath;",
      "Your fever roars within my veins; O Shahu, why condemn to death?",
      "All my strivings gone! (7)"
    ],
    "sufi_commentary": "चैत्र मास में कोयल की 'कू-कू' सूफी परम्परा में 'अनल-हक़' (कू = कौन/कहाँ?) की गुहार बन जाती है। 'साडी हार तुसाडी जेत... हुन मैं हार्या आपना आप' फना-फिल-इश्क (प्रेम में आत्मा के अहं का पूर्ण विसर्जन) का शिखर है। जब तक साधक अपनी विजय चाहता है, परमात्मा दूर रहता है; जब वह पूर्ण पराजय स्वीकार कर लेता है, तभी मिलन का द्वार खुलता है।"
  },
  {
    "id": 8,
    "month": "वैसाख",
    "english_title": "Vaisakh (April–May): The Ripe Vineyard",
    "season": "ग्रीष्म का प्रवेश (Early Summer)",
    "mystical_theme": "परिपक्वता एवं जगत-प्रपंच (Ripening of the Fruit & The Trap of Illusion)",
    "lines_annotated": [
      {
        "original": "बसाखी दा दिन कठन है जो संग मीत ना हो ।",
        "hindi_gloss": "बसाखी (वैशाखी) दा (का) दिन (दिन) कठन (कठिन/दुखदायी) है (है) जो (यदि) संग (साथ) मीत (प्रियतम) ना (नहीं) हो (हो) ।",
        "english_gloss": "basaakhi (of Vaisakhi) da (the) din (day) kathan (is painful) hai (is) jo (if) sang (with me) meet (Beloved) na (not) ho (be) ."
      },
      {
        "original": "मैं किस को आगे जा कहूं इक मंडी भा दो ।",
        "hindi_gloss": "मैं (मैं) किस (किसके) को (को) आगे (सामने) जा (जाकर) कहूं (कहूँ कि) इक (एक ही) मंडी (बाज़ार में) भा (भाव/मूल्य) दो (दो अलग-अलग क्यों हैं) ।",
        "english_gloss": "main (I) kis (whom) ko (unto) aage (before) ja (going) kahoon (shall say that) ik (in one) mandi (marketplace) bha (prices) do (are two) ."
      },
      {
        "original": "तां मन भावें सुक्ख बसाख, गुच्छियां पईआं पक्की दाख,",
        "hindi_gloss": "तां (तब) मन (मन को) भावें (भाए) सुक्ख (सुख) बसाख (वैशाख का जब), गुच्छियां (गुच्छों में) पईआं (लदी है) पक्की (पकी हुई) दाख (अंगूर/दाख),",
        "english_gloss": "taan (then) man (to heart) bhaaven (pleasing were) sukkh (joy of) basaakh (Vaisakh when), guchhiyaan (in clusters) paiyaan (hang) pakki (ripe) daakh (grapes/fruit),"
      },
      {
        "original": "लाखी घर लै आया लाख, तां मैं बात ना सक्कां आख,",
        "hindi_gloss": "लाखी (संसार का व्यापारी) घर (घर में) लै (ले) आया (आया) लाख (लाखों का धन), तां (पर) मैं (मैं) बात (अपने विरह की व्यथा) ना (नहीं) सक्कां (सकती) आख (कह),",
        "english_gloss": "laakhi (wealthy trader) ghar (home) lai (bringing) aaya (brought) laakh (millions of gold), taan (yet) main (I) baat (my tale of woe) na (cannot) sakkaan (be able) aakh (to utter),"
      },
      {
        "original": "कौतां वालियां ।",
        "hindi_gloss": "कौतां (सुहाग/पति) वालियां (वाली स्त्रियाँ अपने घर में मग्न हैं) ।",
        "english_gloss": "kautaan (husband/spouse) vaaliyaan (those with beloved revel in pride) ."
      },
      {
        "original": "कौतां वालियां डाढा ज़ोर, हुन मैं झुर झुर होईआं होर,",
        "hindi_gloss": "कौतां (पतियों) वालियां (वाली स्त्रियों का) डाढा (बड़ा प्रबल) ज़ोर (गर्व/दबदबा है), हुन (अब) मैं (मैं) झुर (झुर) झुर (झुरकर) होईआं (हो गई हूँ) होर (कृशकाय/अधमरी),",
        "english_gloss": "kautaan (of spouses) vaaliyaan (those who possess) daadha (great) zor (pride and sway), hun (now) main (I) jhur (sorrowing) jhur (sorrowing) hoiyaan (have become) hor (frail and altered),"
      },
      {
        "original": "कंडे पुड़े कलेजे ज़ोर, बुल्ल्हा शौह बिन कोयी ना होर,",
        "hindi_gloss": "कंडे (कांटे) पुड़े (चुभ गए हैं) कलेजे (हृदय में) ज़ोर (अत्यंत वेग से), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) बिन (बिना) कोयी (कोई) ना (नहीं) होर (दूसरा),",
        "english_gloss": "kande (thorns) pude (have pierced) kaleje (in heart) zor (with force), bullha (O Bulleh) shahu (Master Lord) bin (without) koyi (any) na (none) hor (else),"
      },
      {
        "original": "जिन घत्त गालियां ।८।",
        "hindi_gloss": "जिन (जिसने मुझे) घत्त (डालकर विरह में) गालियां (पिघला/गला दिया है) ।८।",
        "english_gloss": "jin (who) ghatt (plunging) gaaliyaan (has melted me away) .8."
      }
    ],
    "poetic_hindi": [
      "वैशाखी का दिन भारी लागे, जो संग मीत न होय,",
      "एक ही मंडी में दो भाव, जाकर कहूँ किससे रोय?",
      "",
      "पकी दाख गुच्छों में झूले, वैशाख का आनंद महान,",
      "लाखों लेकर लौटे व्यापारी, सुहागिनों की शान!",
      "पिया-संग वाली!",
      "सुहागिनों का ठाठ निराला, मैं घुल-घुल हो गई दीन;",
      "सीने में शूल चुभे भारी, बुल्ला शौह बिन कौन पुकारे?",
      "जिसने विरह में गलाया! ॥८॥"
    ],
    "poetic_english": [
      "Vaisakhi's fair is cruel torment when the Beloved is not near,",
      "In one bazaar two different prices—to whom can I weep my tear?",
      "",
      "Ripe grape clusters hang in gardens, spring's sweet vintage flows,",
      "Traders bring home gold and treasure, while the wedded bride glows,",
      "With her sweet mate!",
      "The wedded brides display their joy, while wasting down to bone I pine;",
      "Sharp thorns have pierced my bleeding breast; none can save save Shahu divine,",
      "Who melted my estate! (8)"
    ],
    "sufi_commentary": "वैशाखी कटाई और उत्सव का पर्व है। संसार में व्यापारी लाभ कमाते हैं और सांसारिक स्त्रियाँ अपने पतियों के साथ गर्व करती हैं। परंतु विरहिणी साधक के लिए 'इक मंडी भा दो' का गहरा आध्यात्मिक अर्थ है: उसी संसार के बाज़ार में सांसारिक लोग क्षणभंगुर धन पाकर प्रसन्न हैं, जबकि परमात्मा का प्रेमी विरह के कांटों में घुलकर अपना अस्तित्व मिटा रहा है।"
  },
  {
    "id": 9,
    "month": "जेठ",
    "english_title": "Jeth (May–June): The Scorching Furnace",
    "season": "प्रचंड ग्रीष्म (Peak Summer)",
    "mystical_theme": "अग्नि-परीक्षा एवं कर्म-लेखा (The Furnace of Divine Trial & Judgment)",
    "lines_annotated": [
      {
        "original": "जेठ जेही जोहे अगन है जब के बिछड़े मीत ।",
        "hindi_gloss": "जेठ (ज्येष्ठ माह) जेही (जैसी) जोहे (देखने में आती है) अगन (लू/अग्नि) है (है), जब (जब) के (से) बिछड़े (बिछुड़ गए हैं) मीत (प्रियतम) ।",
        "english_gloss": "jeth (of Jeth) jehi (such) johe (is witnessed) agan (blazing fire) hai (is), jab (ever since) ke (that) bichhde (parted) meet (my Beloved) ."
      },
      {
        "original": "सुन सुन घुन घुन झुर मरूं जो तुमरी येह परीत ।",
        "hindi_gloss": "सुन (सुन) सुन (सुनकर) घुन (भीतर ही) घुन (भीतर घुन समान घुलकर) झुर (झुर-झुरकर) मरूं (मर रही हूँ), जो (कैसी) तुमरी (आपकी) येह (यह) परीत (प्रीत/अनोखा प्रेम है) ।",
        "english_gloss": "sun (hearing) sun (hearing) ghun (inwardly) ghun (gnawed like moth) jhur (sorrowing) maroon (I perish), jo (what) tumri (your) yeh (this) pareet (strange love) ."
      },
      {
        "original": "लूआं धुप्पां पौंदियां जेठ, मजलिस बहन्दी बागां हेठ,",
        "hindi_gloss": "लूआं (गर्म लपटें/लू और) धुप्पां (कड़कती धूप) पौंदियां (पड़ती हैं) जेठ (जेठ में), मजलिस (दुनिया की महफिलें) बहन्दी (बैठती हैं) बागां (छायादार बागों के) हेठ (नीचे),",
        "english_gloss": "loo-aan (heatwaves) dhuppaan (scorching sunshine) paundiyaan (fall) jeth (in Jeth), majlis (worldly gatherings) bahandi (sit) baagaan (gardens') heth (beneath),"
      },
      {
        "original": "तत्ती ठंडी वग्गे पेठ, दफ़तर कढ्ढ पुराने सेठ,",
        "hindi_gloss": "तत्ती (तप्त वायु) ठंडी (शीतल वायु) वग्गे (चलती है) पेठ (उदर/अंतर में), दफ़तर (कर्मों के खाते) कढ्ढ (निकालते हैं) पुराने (पुराने) सेठ (यमधर्म/कर्मफलदाता),",
        "english_gloss": "tatti (scalding) thandi (chilling) vagge (blows) peth (in belly/inner core), daftar (ledgers of karma) kaddh (pull out) puraane (ancient) seth (judgment accountants),"
      },
      {
        "original": "मुहरा खाणियां ।",
        "hindi_gloss": "मुहरा (विष/हलाहल) खाणियां (खाने वाली हूँ) ।",
        "english_gloss": "muhra (deadly poison) khaaniyaan (doomed to swallow) ."
      },
      {
        "original": "अज्ज कल्ल्ह सद्द होयी अलबत्ता, हुन मैं आह कलेजा तत्ता,",
        "hindi_gloss": "अज्ज (आज या) कल्ल्ह (कल) सद्द (मृत्यु का बुलावा) होयी (होने वाला है) अलबत्ता (निश्चित रूप से), हुन (अब) मैं (मेरी) आह (आहों से) कलेजा (हृदय) तत्ता (तप गया है),",
        "english_gloss": "ajj (today or) kallh (tomorrow) sadd (the final call) hoyi (shall come) albatta (for certain), hun (now) main (my) aah (sighs) kaleja (heart) tatta (has heated),"
      },
      {
        "original": "ना घर कौंत ना दाना भत्ता, बुल्ल्हा शौह होरां संग रत्ता,",
        "hindi_gloss": "ना (न तो) घर (घर में) कौंत (प्रियतम हैं) ना (न) दाना (अन्न) भत्ता (भोजन/राशन), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु के) होरां (चरणों के) संग (संग) रत्ता (रंग गई हूँ),",
        "english_gloss": "na (neither) ghar (at home is) kaunt (spouse) na (nor) daana (grain) bhatta (sustenance), bullha (O Bulleh) shahu (the Master) horaan (their) sang (with) ratta (dyed red),"
      },
      {
        "original": "सीने कानियां ।੯।",
        "hindi_gloss": "सीने (सीने में) कानियां (इश्क के तीर लगे हैं) ।੯।",
        "english_gloss": "seene (in the breast) kaaniyaan (arrows pierced) .9."
      }
    ],
    "poetic_hindi": [
      "जेठ में भड़की विरह की ज्वाला, जब से बिछुड़े यार,",
      "घुन की तरह मैं घुलती जाऊं, कैसी तेरी प्यार?",
      "",
      "लू और धूप झुलसाए जेठ में, लोग बैठे बागीचों की छाँव,",
      "अंतस में चले तप्त बयार, यमराज निकाले कर्म-लेखा ठाँव!",
      "जहर पिया!",
      "आज या कल बुलावा आवेगा, आहों से दहके कलेजा मोरा;",
      "न घर स्वामी, न दाना-पानी, बुल्ला शौह के रंग में रंगा,",
      "सीने में चुभे प्रेम-तीरा! ॥९॥"
    ],
    "poetic_english": [
      "Such blazing furnace Jeth displays since my Friend took flight,",
      "Like rot within a hidden beam, I waste away from sight.",
      "",
      "Fierce heatwaves blow and sunbeams scorch; men rest in shady grove,",
      "While fiery winds scour through my core, and ledgers open above,",
      "Poison to taste!",
      "Today or tomorrow the summons comes; my sighs have turned to fire;",
      "No spouse at home, no crust of bread, yet Bulleh is dyed in Shahu's desire,",
      "Darts in my breast placed! (9)"
    ],
    "sufi_commentary": "ज्येष्ठ मास की भीषण लू और धूप नफ्स (अहंकार) को तपाने वाली भट्ठी है। लोग बागीचों की छाया में सांसारिक सुख ढूंढते हैं, परंतु प्रेमी आत्मा के भीतर कर्मों का लेखा-जोखा (दफ़तर कढ्ढ पुराने सेठ) खुल रहा है। यह मृत्यु की सन्निकटता और ईश्वर-प्रेम में पूर्ण वैराग्य का प्रतीक है।"
  },
  {
    "id": 10,
    "month": "हाड़",
    "english_title": "Harh (June–July): The Dark Before the Dawn",
    "season": "ग्रीष्म का अंत (Late Summer)",
    "mystical_theme": "परम व्याकुलता एवं समर्पण की पराकाष्ठा (The Dark Night of the Soul)",
    "lines_annotated": [
      {
        "original": "हाड़ सोहे मोहे झट पटे जो लग्गी प्रेम की आग ।",
        "hindi_gloss": "हाड़ (आषाढ़ मास में) सोहे (शोभित होती है/दहकती है) मोहे (मुझको) झट (क्षण भर में) पटे (उखाड़ फेंकने वाली) जो (जो) लग्गी (लगी है) प्रेम (इश्क) की (की) आग (अग्नि) ।",
        "english_gloss": "haad (in Harh) sohe (burns fiercely) mohe (unto me) jhat (instantly) pate (uprooting) jo (which) laggi (struck) prem (of Love) ki (the) aag (fire) ."
      },
      {
        "original": "जिस लागे तिस जल बुझे जो भौर जलावे भाग ।",
        "hindi_gloss": "जिस (जिसको) लागे (लगती है) तिस (वही) जल (जलकर) बुझे (शांत/विलीन होता है) जो (जैसे) भौर (भ्रमर/पतंगा) जलावे (जला देता है अपने) भाग (भाग्य को) ।",
        "english_gloss": "jis (whom) laage (it touches) tis (he alone) jal (burning) bujhe (extinguishes/merges) jo (as) bhaur (the moth) jalaave (burns) bhaag (its destiny in flame) ."
      },
      {
        "original": "हुन की करां जो आया हाड़्ह, तन विच इशक तपायआ भाड़,",
        "hindi_gloss": "हुन (अब) की (क्या) करां (करूँ) जो (कि) आया (आ गया) हाड़्ह (आषाढ़), तन (शरीर के) विच (अंदर) इशक (इश्क ने) तपायआ (तपा दी है) भाड़ (भट्ठी),",
        "english_gloss": "hun (now) ki (what) karaan (shall I do) jo (since) aaya (arrived) haadh (Harh), tan (body) vich (within) ishq (Love) tapaaya (heated) bhaad (the kiln),"
      },
      {
        "original": "तेरे इशक ने दित्ता साड़, रोवन अक्खियां करन पुकार,",
        "hindi_gloss": "तेरे (तेरे) इशक (इश्क) ने (ने) दित्ता (दिया है) साड़ (जला), रोवन (रोती हैं) अक्खियां (आँखें और) करन (करती हैं) पुकार (क्रंदन),",
        "english_gloss": "tere (Your) ishq (Love) ne (has) ditta (given) saad (burn), rovan (weep) akkhiyaan (eyes) karan (making) pukaar (lament),"
      },
      {
        "original": "तेरे हावड़े ।",
        "hindi_gloss": "तेरे (तेरे विरह के) हावड़े (हाहाकार में) ।",
        "english_gloss": "tere (in Your) haavde (desperate gasps) ."
      },
      {
        "original": "हाड़े घत्तां शामी अग्गे, कासद लै के पातर वग्गे,",
        "hindi_gloss": "हाड़े (विनतियाँ/गुहार) घत्तां (डालती हूँ) शामी (श्याम/प्रभु के) अग्गे (आगे), कासद (दूत/संदेशवाहक) लै (लेकर) के (के) पातर (प्रेम-पत्र) वग्गे (दौड़ता है),",
        "english_gloss": "haade (pleas/prayers) ghattaan (I pour) shaami (before the Lord) agge (forth), kaasad (messenger) lai (taking) ke (and) paatar (the scroll) vagge (runs swiftly),"
      },
      {
        "original": "काले गए ते आए बग्गे, बुल्ल्हा शौह बिन ज़रा ना तग्गे,",
        "hindi_gloss": "काले (काले केश) गए (चले गए) ते (और) आए (आ गए) बग्गे (श्वेत बाल/वृद्धावस्था), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) बिन (बिना) ज़रा (क्षण भर भी) ना (नहीं) तग्गे (जीया जाता),",
        "english_gloss": "kaale (black hair) gaye (departed) te (and) aaye (came) bagge (white hairs of age), bullha (O Bulleh) shahu (the Lord) bin (without) zara (a moment) na (cannot) tagge (survive),"
      },
      {
        "original": "शामी बाहवड़े ।१०।",
        "hindi_gloss": "शामी (हे मेरे श्याम) बाहवड़े (बाँहें पकड़कर उबार लो) ।१०।",
        "english_gloss": "shaami (O my Beloved) baahvade (grasp my hand and redeem) .10."
      }
    ],
    "poetic_hindi": [
      "आषाढ़ में दहके विरह की आग, पल में उजाड़े चैन,",
      "जैसे पतंगा जले शमा पर, वैसे तरसें नैन!",
      "",
      "क्या करूँ अब आ गया आषाढ़, तन की भट्ठी इश्क जलाए,",
      "तेरे विरह ने झुलसा डाला, रो-रो आँखें शोर मचाये!",
      "तेरी पुकार!",
      "विनती करूँ मैं श्याम के आगे, कासिद लेकर दौड़ा पाती;",
      "काले केश हुए अब धोले, बुल्ला शौह बिन सांस न जाती!",
      "बाँह पकड़ लो श्याम! ॥१०॥"
    ],
    "poetic_english": [
      "In Harh the fire of longing flares, shattering peace in flight,",
      "As moths consume their fated wings upon the candle's light.",
      "",
      "What shall I do as Harh arrives? Love's furnace scorches deep,",
      "Your passion burned my every fiber; in desperate cries I weep,",
      "Pleading for grace!",
      "I lay my cries before my Lord; the courier speeds with my scroll;",
      "Youth's raven locks have turned to white; without Master Shahu, dies the soul!",
      "Grasp my hand in embrace! (10)"
    ],
    "sufi_commentary": "आषाढ़ का महीना ग्रीष्म की अंतिम और सर्वाधिक तीव्र अवस्था है। पतंगे का शमा पर जलना सूफी मसनवी का अमर प्रतीक है—सच्चा प्रेमी जलकर ही शांति पाता है। 'काले गए ते आए बग्गे' जीवन के ढलने और वृद्धावस्था के आगमन का संकेत है। जब सांसारिक जीवन का अंत निकट आता है, तो आत्मा केवल प्रियतम से अपनी बाँह पकड़ने ('बाहवड़े') की अंतिम प्रार्थना करती है।"
  },
  {
    "id": 11,
    "month": "सावन",
    "english_title": "Sawan (July–August): The Rains of Divine Grace",
    "season": "वर्षा ऋतु (Monsoon)",
    "mystical_theme": "कृपा-वृष्टि एवं सखियों की बधाई (The Descent of Grace & Fulfilled Hopes)",
    "lines_annotated": [
      {
        "original": "सावन सोहे मेघला घट सोहे करतार ।",
        "hindi_gloss": "सावन (श्रावण मास में) सोहे (शोभित होते हैं) मेघला (वर्षा के बादल), घट (प्रत्येक अंतर्मन में) सोहे (विराजते हैं) करतार (सच्चे करतार/परमेश्वर) ।",
        "english_gloss": "saawan (in Sawan) sohe (are adorned) meghla (clouds of rain), ghat (in every heart) sohe (resides) kartaar (the Divine Creator) ."
      },
      {
        "original": "ठौर ठौर इनायत बसे पपीहा करे पुकार ।",
        "hindi_gloss": "ठौर (स्थान-) ठौर (स्थान पर) इनायत (गुरु शाह इनायत की कृपा) बसे (बस रही है), पपीहा (पपीहा पक्षी) करे (करता है) पुकार (स्वाति बूंद की पुकार) ।",
        "english_gloss": "thaur (in every place) thaur (and spot) inaayat (grace of Shah Inayat) base (abides), papeeha (the rainbird) kare (makes) pukaar (its thirsty plea) ."
      },
      {
        "original": "सोहन मलेहारा सारे सावन, दूती दुक्ख लग्गे उट्ठ जावण,",
        "hindi_gloss": "सोहन (शोभित होते हैं) मलेहारा (मल्हार राग के स्वर) सारे (समस्त) सावन (सावन में), दूती (शत्रु/अहंकार व) दुक्ख (सारे दुख) लग्गे (लगे) उट्ठ (भागकर) जावण (दूर होने),",
        "english_gloss": "sohan (resound sweet) malehaara (raga Malhar songs) saare (all through) saawan (Sawan), dooti (adversary of ego and) dukkh (sorrows) lagge (began) utth (rising to) jaavan (flee),"
      },
      {
        "original": "नींगरा खेडन कुड़ियां गावन, मैं घर रंग रंगीले आवण,",
        "hindi_gloss": "नींगरा (बालक) खेडन (खेलते हैं) कुड़ियां (युवतियां) गावन (मल्हार गाती हैं), मैं (मेरे) घर (हृदय-आंगन में) रंग (परम आनंद के) रंगीले (रंगीले प्रभु) आवण (पधारे हैं),",
        "english_gloss": "neengra (boys) khedan (play) kudiyaan (maidens) gaavan (sing), main (my) ghar (home) rang (in ecstasy) rangeele (the Colorful Lord) aavan (has arrived),"
      },
      {
        "original": "आसां पुन्नियां ।",
        "hindi_gloss": "आसां (मेरी सारी आशाएं) पुन्नियां (पूर्ण हो गई हैं) ।",
        "english_gloss": "aasaan (all longings) punniyaan (have been fulfilled) ."
      },
      {
        "original": "मेरियां आसां रब्ब पुचाईआं, मैं तां उन संग अक्खियां लाईआं,",
        "hindi_gloss": "मेरियां (मेरी) आसां (मनोकामनाएं) रब्ब (परमात्मा ने) पुचाईआं (पूर्ण कर दी हैं), मैं (मैंने) तां (तो) उन (उन प्रभु के) संग (संग) अक्खियां (नैन) लाईआं (जोड़ लिए हैं),",
        "english_gloss": "meriyaan (my) aasaan (prayers) rabb (God) puchaiyaan (has brought to pass), main (I) taan (indeed) un (with Him) sang (with) akkhiyaan (my eyes) laaiyaan (have bound),"
      },
      {
        "original": "सईआं देन मुबारक आईआं, शाह इनायत आखां साईआं,",
        "hindi_gloss": "सईआं (सखियां) देन (देने) मुबारक (बधाई) आईआं (आई हैं), शाह (मुर्शिद) इनायत (शाह इनायत को) आखां (कहती हूँ) साईआं (हे मेरे स्वामी),",
        "english_gloss": "saiyaan (sisters/comrades) den (to give) mubaarak (felicitations) aaiyaan (have come), shah (Master) inaayat (Inayat) aakhaan (I call) saaiyaan (my True Lord),"
      },
      {
        "original": "आसां पुन्नियां ।११।",
        "hindi_gloss": "आसां (मेरी आशाएं) पुन्नियां (पूर्ण हो गईं) ।११।",
        "english_gloss": "aasaan (all hopes) punniyaan (are fulfilled) .11."
      }
    ],
    "poetic_hindi": [
      "सावन में शोभित मेघ-घटा, घट-घट में करतार बसे,",
      "ठौर-ठौर इनायत बरसे, पपीहा पी-पी पुकार करे!",
      "",
      "सारे सावन मल्हार सुहावे, दुख-द्वेष सब दूर भगावे,",
      "बालक खेलें, सखियाँ गावें, मेरे घर रंग-रंगीला आवे!",
      "आशा पूरी हुई!",
      "मेरी आशा रब्ब पूरी कीनी, मैंने प्रभु संग अँखियाँ जोड़ीं;",
      "सखियाँ आकर दें बधाई, शाह इनायत मेरे स्वामी!",
      "आशा पूरी हुई रे! ॥११॥"
    ],
    "poetic_english": [
      "In Sawan, rainclouds grace the sky; God dwells in every soul,",
      "Inayat's grace pours everywhere, the rainbird cries made whole!",
      "",
      "Sweet raga Malhar echoes around, driving distress away,",
      "Children frolic, maidens sing, the Radiant Lord enters today!",
      "My hopes are crowned!",
      "The Lord has granted my heart's desire; my eyes are merged in His gaze;",
      "Sisters arrive with songs of joy, praising Shah Inayat's ways,",
      "Fulfilled is the quest found! (11)"
    ],
    "sufi_commentary": "सावन मास विरह के अंत और कृपा-वृष्टि (रहमत) का प्रतीक है। 'ठौर ठौर इनायत बसे' में सुंदर श्लेष (pun) है: यह ईश्वर की इनायत (अनुग्रह) भी है और बुल्ले शाह के सतगुरु 'शाह इनायत' का साक्षात दर्शन भी। मल्हार राग आध्यात्मिक आनंद का राग है। यहाँ विरहिणी की समस्त आशाएं ('आसां पुन्नियां') पूर्ण होती हैं क्योंकि प्रियतम उसके अंतर-गृह में पधार चुके हैं।"
  },
  {
    "id": 12,
    "month": "भादों",
    "english_title": "Bhadon (August–September): The Supreme Union",
    "season": "शरद का आगमन (Fullness of Time)",
    "mystical_theme": "वहदत-उल-वुजूद एवं परम साक्षात्कार (Wahdat al-Wujud: Cosmic Oneness & Tasting the Divine Nectar)",
    "lines_annotated": [
      {
        "original": "भादों भावे तब सखी जो पल पल होवे मिलाप ।",
        "hindi_gloss": "भादों (भाद्रपद का महीना) भावे (तभी सुहावना लगता है) तब (तब हे) सखी (सखी), जो (जब) पल (प्रतिपल) पल (क्षण-क्षण) होवे (होता रहे) मिलाप (प्रियतम से दिव्य मिलन) ।",
        "english_gloss": "bhaadon (Bhadon) bhaave (pleases) tab (then, O) sakhi (sister), jo (when) pal (moment to) pal (moment) hove (occurs) milaap (Divine Union) ."
      },
      {
        "original": "जो घट देखूं खोल्ह के घट घट दे विच आप आ",
        "hindi_gloss": "जो (जिस भी) घट (हृदय/घट को) देखूं (देखती हूँ) खोल्ह (खोलकर) के (करके), घट (घट-) घट (घट) दे (के) विच (अंदर) आप (वह परमात्मा स्वयं ही) आ (विद्यमान है) ।",
        "english_gloss": "jo (whatever) ghat (heart/vessel) dekhoon (I gaze into) kholh (opening) ke (and), ghat (heart to) ghat (heart) de (of) vich (within) aap (He Himself) aa (is manifest) ."
      },
      {
        "original": "हुन भादों भाग जगाआ, साहब कुदरत सेती आया,",
        "hindi_gloss": "हुन (अब) भादों (भादों में) भाग (सौभाग्य) जगाआ (जाग उठा है), साहब (परम स्वामी) कुदरत (सृष्टि के सौन्दर्य के) सेती (साथ) आया (प्रकट हुआ है),",
        "english_gloss": "hun (now in) bhaadon (Bhadon) bhaag (good fortune) jagaaya (has awakened), saahab (the Supreme Lord) kudrat (with Nature's splendor) seti (along) aaya (has arrived),"
      },
      {
        "original": "हर हर दे विच आप समायआ, शाह इनायत आप लखायआ,",
        "hindi_gloss": "हर (प्रत्येक) हर (प्राणी) दे (के) विच (अंदर) आप (वह परमात्मा) समायआ (समाया हुआ है), शाह (मुर्शिद) इनायत (शाह इनायत ने) आप (स्वयं) लखायआ (साक्षात्कार करा दिया),",
        "english_gloss": "har (in each) har (and every soul) de (of) vich (within) aap (He Himself) samaaya (is pervading), shah (Master) inaayat (Inayat) aap (Himself) lakhaaya (has revealed),"
      },
      {
        "original": "तां मैं लक्ख्या ।",
        "hindi_gloss": "तां (तब) मैं (मैंने इस सत्य को) लक्ख्या (पहचाना/जाना) ।",
        "english_gloss": "taan (then) main (I) lakkhiya (beheld and realized) ."
      },
      {
        "original": "आखर उमरे होयी तसल्ला, पल पल मंगन नैन तजल्ला,",
        "hindi_gloss": "आखर (जीवन के अंत में) उमरे (उम्र के) होयी (हुई है) तसल्ला (परम शांति/संतोष), पल (क्षण) पल (क्षण) मंगन (मांगते हैं) नैन (नेत्र उनका) तजल्ला (दिव्य नूर/प्रकाश),",
        "english_gloss": "aakhar (at the summit) umre (of life) hoyi (occurred) tasalla (complete solace), pal (moment by) pal (moment) mangan (seek) nain (eyes His) tajalla (radiant manifestation),"
      },
      {
        "original": "जो कुझ होसी करसी अल्ल्हा, बुल्ल्हा शौह बिन कुझ ना भल्ला,",
        "hindi_gloss": "जो (जो) कुझ (कुछ भी) होसी (होगा) करसी (करेगा) अल्ल्हा (अल्लाह/परमेश्वर), बुल्ल्हा (हे बुल्ले शाह) शौह (प्रभु) बिन (बिना) कुझ (कुछ भी) ना (नहीं) भल्ला (भला/शुभ है),",
        "english_gloss": "jo (whatever) kujh (thing) hosi (shall be) karsi (Allah shall decree) allha (God), bullha (O Bulleh) shahu (Lord) bin (without) kujh (nothing) na (not) bhalla (is good),"
      },
      {
        "original": "प्रेम रस चक्ख्या ।१२।",
        "hindi_gloss": "प्रेम (दिव्य प्रेम का) रस (अमृत-रस) चक्ख्या (मैंने चख लिया है) ।१२।",
        "english_gloss": "prem (of Divine Love) ras (the nectar) chakkhya (I have tasted) .12."
      }
    ],
    "poetic_hindi": [
      "भादों तभी सुहाए सखी, जब पल-पल होवे मिलन,",
      "खोल के देखूँ घट-घट को, हर घट में विराजे साजन!",
      "",
      "भादों में जागा भाग्य मेरा, कुदरत संग मालिक आया,",
      "हर प्राणी में वो ही समाया, शाह इनायत ने भेद लखाया!",
      "तब मैंने पहचाना!",
      "उम्र के इस मोड़ पर मिली तसल्ली, नैन मांगें नूर का दीदार;",
      "जो कुछ होगा करेगा अल्लाह, बुल्ला शौह बिन सब असार,",
      "अमर प्रेम-रस चखा! ॥१२॥"
    ],
    "poetic_english": [
      "Bhadon is sweet, O sister dear, when every moment brings embrace,",
      "When looking deep in every heart, I see the Lord's own smiling face!",
      "",
      "In Bhadon, blessed fortune woke; with cosmic majesty He came,",
      "Dwelling within each living form—Shah Inayat revealed His Name,",
      "And opened my eyes!",
      "At life's summit serenity reigns, my eyes thirst for His radiant glow;",
      "Whatever will be, God ordains; without Master Shahu, naught is below,",
      "Tasting Love's immortal prize! (12)"
    ],
    "sufi_commentary": "बारहमाह का अंतिम मास 'भादों' वहदत-उल-वुजूद (सर्वेश्वरवाद/अद्वैत) का परम साक्षात्कार है। 'घट घट दे विच आप... हर हर दे विच आप समायआ' यह दर्शाता है कि अब द्वैत मिट चुका है। साधक को हर प्राणी में अपने प्रियतम का ही नूर (तजल्ला) दिखाई देता है। गुरु शाह इनायत की कृपा से विरह की अग्नि अमृत-रस ('प्रेम रस चक्ख्या') में परिणत हो जाती है।"
  }
]

repair_line_records(baranmah_annotations)
for work in baranmah_annotations:
    work["poetic_hindi"] = [line for line in work["poetic_hindi"] if str(line).strip()]
    work["poetic_english"] = [line for line in work["poetic_english"] if str(line).strip()]

# Write JSON
json_path = os.path.join(OUTPUT_DATA_DIR, "baranmah.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(baranmah_annotations, f, ensure_ascii=False, indent=2)
print(f"Saved {len(baranmah_annotations)} annotated months to {json_path}")

# Generate Bulleh_Shah_Baranmah_Trilingual.md
md = [
    "# बाबा बुल्ले शाह : बारहमाह (त्रिभाषी संस्करण)",
    "## Baba Bulleh Shah : Baranmah (Trilingual Master Edition)\n",
    "> **Original Classical Punjabi in Devanagari • Word-by-Word Hindi Gloss • Word-by-Word English Gloss • Metered Poetic Translations • In-Depth Sufi Commentary**\n",
    "---\n",
    "## विषय-सूची (Table of Contents)\n"
]

for m in baranmah_annotations:
    slug = m["month"].replace(' ', '-')
    md.append(f"- [{m['id']}. {m['month']}](#{m['id']}-{slug}) — *{m['english_title']}*")

md.append("\n---\n")

for m in baranmah_annotations:
    slug = m["month"].replace(' ', '-')
    md.append(f"## {m['id']}. {m['month']}\n")
    md.append(f"### *{m['english_title']}*\n")
    md.append(f"**ऋतु:** {m['season']} • **आध्यात्मिक भाव:** {m['mystical_theme']}  \n")
    
    # Original poem
    md.append("### मूल पाठ (Original Verses)\n")
    for l in m["lines_annotated"]:
        md.append(f"{l['original']}  ")
    md.append("\n---\n")

    # Word-by-word gloss
    md.append("### पद-वार अर्थ एवं शब्दार्थ (Word-by-Word Gloss)\n")
    for l in m["lines_annotated"]:
        md.append(f"**{l['original']}**  ")
        md.append(f"**हिन्दी शब्दार्थ:** {l['hindi_gloss']}  ")
        md.append(f"**English Gloss:** {l['english_gloss']}\n")

    # Poetic translations
    md.append("### काव्यात्मक अनुवाद (Poetic Translations)\n")
    md.append("#### हिन्दी काव्यात्मक भावार्थ (Hindi Poetic Meaning)\n")
    for pl in m["poetic_hindi"]:
        md.append(f"{pl}  " if pl else "")
    md.append("\n#### English Poetic Translation\n")
    for pel in m["poetic_english"]:
        md.append(f"*{pel}*  " if pel else "")
        
    # Sufi Commentary
    md.append("\n### दार्शनिक एवं सूफी व्याख्या (Sufi & Philosophical Commentary)\n")
    md.append(f"{m['sufi_commentary']}\n")
    md.append("\n---\n")

content = "\n".join(md)
with open(OUTPUT_MD, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Generated {OUTPUT_MD} ({len(content.encode('utf-8')) // 1024} KB, {len(md)} lines)")
