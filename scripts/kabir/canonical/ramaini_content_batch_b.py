# -*- coding: utf-8 -*-
"""Fresh authored Hindi/English content for Ramaini batch B (Step 3.7).

The verse lines themselves are never stored here; they come verbatim from the
pinned raw extraction ``data/kabir/canonical/raw/granthavali_ramainis.json``.
This module supplies only newly authored metadata, glosses, line-aligned
translations, and commentary for the four works of batch B:

* Dupadi Ramaini (107 lines)
* Ashtapadi Ramaini (67 lines)
* Barahpadi Ramaini (77 lines)
* Chaupadi Ramaini (34 lines)

Legacy cumulative Ramaini content in ``kabir_data.json`` is not migrated.
"""

from __future__ import annotations

from scripts.kabir.canonical import ramaini_content_ashtapadi_p1 as _ASH_P1
from scripts.kabir.canonical import ramaini_content_ashtapadi_p2 as _ASH_P2
from scripts.kabir.canonical import ramaini_content_barahpadi_p1 as _BAR_P1
from scripts.kabir.canonical import ramaini_content_barahpadi_p2 as _BAR_P2
from scripts.kabir.canonical import ramaini_content_barahpadi_p3 as _BAR_P3
from scripts.kabir.canonical import ramaini_content_barahpadi_p4 as _BAR_P4
from scripts.kabir.canonical import ramaini_content_barahpadi_p5 as _BAR_P5
from scripts.kabir.canonical import ramaini_content_chaupadi as _CHAUPADI
from scripts.kabir.canonical import ramaini_content_dupadi_p1 as _DUP_P1
from scripts.kabir.canonical import ramaini_content_dupadi_p2 as _DUP_P2

LINE_FIELDS = (
    "hindi_gloss",
    "english_gloss",
    "hindi_line_translations",
    "english_line_translations",
)


def _merge_parts(parts: tuple[object, ...]) -> dict[str, list[str]]:
    return {
        field: [
            line
            for part in parts
            for line in getattr(part, "PART")[field]
        ]
        for field in LINE_FIELDS
    }


_DUPADI_LINES = _merge_parts((_DUP_P1, _DUP_P2))
_ASHTAPADI_LINES = _merge_parts((_ASH_P1, _ASH_P2))
_BARAHPADI_LINES = _merge_parts(
    (_BAR_P1, _BAR_P2, _BAR_P3, _BAR_P4, _BAR_P5)
)


AUTHORED_WORKS = {
    "dupadi": {
        "title": "रमैणी 5: दुपदी रमैणी",
        "theme": (
            "विरह-प्रेम, चातक-भक्ति, संसार-माया और राम-नाम की साधना"
        ),
        "theme_en": (
            "The Longing of Separation, Chatak-Like Devotion, the Snare of "
            "Maya, and the Practice of Ram's Name"
        ),
        "tags": [
            "Sant Kabir",
            "Nirguna Bhakti",
            "Ramaini",
            "Kabir Granthavali",
            "Viraha",
        ],
        "commentary": (
            "### रमैणी 5: दुपदी रमैणी — दार्शनिक मीमांसा\n\n"
            "‘दुपदी रमैणी’ की मुख्य धारा विरह और मिलन का रहस्य है। वर्षा ऋतु "
            "में सूर्य से तपी धरती जैसे जल पाकर हरी होती है, वैसे ही विरहिणी "
            "आत्मा प्रिय के मिलन से निहाल होती है। चातक की दृष्टि से कबीर "
            "भक्ति की एकनिष्ठ तड़प सिखाते हैं: बादल बरसें या न बरसें, चातक "
            "समुद्र की आशा नहीं छोड़ता। कमलिनी और सूर्य, माघ की ठंड और वसंत "
            "की बहार—ये सब प्रकृति के प्रतीक बनकर आत्मा के विरह-मिलन को "
            "मूर्त करते हैं।\n\n"
            "रचना का दूसरा स्वर साधना और सदाचार का है। राम-नाम ही भवसागर की "
            "निधि है, गुरु-प्रसाद से ही संशय का शूल भागता है और सहज राम-नाम "
            "मन के राजा बनते हैं। कबीर इसके साथ ही पाखंडपूर्ण साधु-भेष, "
            "लोभ-मोह, माया के धोखे और मूर्खता की कठोर समीक्षा करते हैं। "
            "जो केवल मुँह से साधु कहलाते हैं, उनके कर्म असाधु होते हैं; "
            "बिना अनुभव के संसार दुख के सागर में डूबा रहता है।\n\n"
            "**मुख्य संदेश:** सच्चा प्रेम विरह की तीव्रता और एकनिष्ठ आशा से "
            "जन्मता है; राम-नाम की निधि पाकर ही जीव माया के भ्रम से उबरता है। "
            "अहंकार, लोभ और दिखावा छोड़कर गुरु-कृपा और राम-नाम में लीन होना "
            "ही जीवन की सार्थकता है।"
        ),
        **_DUPADI_LINES,
    },
    "ashtapadi": {
        "title": "रमैणी 6: अष्टपदी रमैणी",
        "theme": (
            "सृष्टि-पूर्व शून्य, द्वैत-खंडन, धार्मिक पाखंड की समीक्षा और "
            "एक परम सत्य की अनुभूति"
        ),
        "theme_en": (
            "The Void Before Creation, the Critique of Duality and Religious "
            "Hypocrisy, and the Realization of the One"
        ),
        "tags": [
            "Sant Kabir",
            "Nirguna Bhakti",
            "Ramaini",
            "Kabir Granthavali",
            "Social Critique",
        ],
        "commentary": (
            "### रमैणी 6: अष्टपदी रमैणी — दार्शनिक मीमांसा\n\n"
            "‘अष्टपदी रमैणी’ सृष्टि-पूर्व की स्थिति से आरंभ होती है। जब न "
            "वायु थी, न जल, न शरीर, न आकाश, न गर्भ, न शब्द, न गुरु-शिष्य और "
            "न हिंदू-मुसलमान—तब केवल अकेला, अव्यक्त परम सत्य था। कबीर इस "
            "आदि-शून्य की ओर लौटकर दिखाते हैं कि जाति, धर्म, पूजा-पाठ और "
            "ग्रंथों के भेद बाद में रचे गए हैं। इसी क्रम में वे वेद-कुरान, "
            "जनेऊ, संध्या-तर्पण, गायत्री और कर्मकांडों की खोखली प्रक्रिया पर "
            "प्रहार करते हैं।\n\n"
            "रचना का दूसरा भाग सामाजिक और नैतिक विवेचन है। कबीर पंडितों, "
            "जैनों, साक्तों, चार्वाकों और छहों दर्शनों के बाहरी आचार की "
            "समीक्षा करते हैं। जो माता का दूध पीकर ही उसी गाय का वध करता है, "
            "जो दिखावे के लिए पत्ते तोड़कर देवालय चढ़ाता है और जो रोम-रोम "
            "जीवों का संहार करता है—उसका ज्ञान अधूरा है। राम सबमें व्याप्त "
            "हैं, इसलिए किसी को नीच कहना अंधकार है; कुल-गर्व और मिथ्या "
            "परिचय छोड़कर ही निर्वाण-पद मिलता है।\n\n"
            "**मुख्य संदेश:** सृष्टि से पहले जो एक अद्वैत सत्य था, वही सबमें "
            "व्याप्त है। बाहरी धर्म-चिह्न, द्वैत और पाखंड उस सत्य को नहीं "
            "छू पाते; गुरु-ज्ञान, निरभिमान और समदृष्टि से ही आत्मा अपने "
            "मूल परमात्मा को पहचानती है।"
        ),
        **_ASHTAPADI_LINES,
    },
    "barahpadi": {
        "title": "रमैणी 7: बारहपदी रमैणी",
        "theme": (
            "निर्गुण ब्रह्म की निराकार-निर्विशेषता, सच्ची सेवा और "
            "देह-रहित राम-स्मरण"
        ),
        "theme_en": (
            "The Attributeless Brahman Beyond Form and Distinction, True "
            "Service, and Body-Free Remembrance of Ram"
        ),
        "tags": [
            "Sant Kabir",
            "Nirguna Bhakti",
            "Ramaini",
            "Kabir Granthavali",
            "Metaphysics",
        ],
        "commentary": (
            "### रमैणी 7: बारहपदी रमैणी — दार्शनिक मीमांसा\n\n"
            "‘बारहपदी रमैणी’ निर्गुण-निराकार परमात्मा का विस्तृत चित्रण करती "
            "है। प्रारंभ में कबीर कहते हैं कि सबसे पहले उसी का स्मरण करो जिसके "
            "समान कोई नहीं; वह भूख-प्यास, धूप-छाँह, सुख-दुख और रूप-रेखा से "
            "परे है। फिर वे स्पष्ट करते हैं कि उसका कोई लिंग-भेद नहीं, वह न "
            "पुरुष है न स्त्री, न किसी धाम में बँधा है, न पीड़ा से व्याप्त। "
            "न वह कृष्ण की भाँति पीतांबर या श्याम है, न राम की भाँति दशरथ "
            "के घर अवतरित हुआ; बल्कि सभी अवतार-कथाओं से परे वही अगम-अगोचर "
            "सत्य सबमें व्याप्त है।\n\n"
            "रचना का दूसरा स्वर सेवा और साधना है। जिस स्वामी के पास न घाम "
            "है न छाँव, उसकी सेवा कैसे की जाए? कबीर उत्तर देते हैं: उसी की "
            "संगति लगाओ, सुख-दुख मिटाकर निराश्रय होकर रहो; सेवा में आए कष्ट "
            "को सुख से बढ़कर गिनो। नाम की नौका पर बैठकर भवसागर तरो और मन "
            "को दुविधा में मत डुलाओ। सच्ची सेवा वही है जिसे शुभ मानकर किया "
            "जाए, और जो सेवा भूल जाए वह सन्मार्ग-कुमार्ग का भेद नहीं जानता।\n\n"
            "**मुख्य संदेश:** परमात्मा निराकार, निर्विशेष और सर्वव्यापी है—"
            "उसे मूर्ति, जाति, कुल, लिंग या कर्मकांड के भेद में नहीं बाँधा "
            "जा सकता। सत्य को मन में रखकर, शुद्ध भाव से ध्यान धारण करके और "
            "देह-अभिमान से मुक्त होकर ही उस रमिता राम को पाया जाता है।"
        ),
        **_BARAHPADI_LINES,
    },
    "chaupadi": _CHAUPADI.AUTHORED_WORK,
}
