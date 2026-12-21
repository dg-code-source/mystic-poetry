import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
content_dir = os.path.join(ROOT, "content", "kabir")
os.makedirs(content_dir, exist_ok=True)
DATA_PATH = os.path.join(ROOT, "data", "kabir", "kabir_data.json")

with open(DATA_PATH, "r", encoding="utf-8") as handle:
    raw_data = json.load(handle)

if isinstance(raw_data, dict):
    all_items = list(raw_data.values())
else:
    all_items = raw_data

print(f"Loaded {len(all_items)} translated items for markdown compilation.")


def genre_of(item):
    genre = item.get("genre")
    if genre:
        return genre
    raw_type = str(item.get("type", ""))
    return raw_type[len("kabir_"):] if raw_type.startswith("kabir_") else raw_type


def text_field(item, *keys):
    for key in keys:
        value = item.get(key)
        if isinstance(value, list):
            value = "\n".join(str(part) for part in value)
        if value:
            return str(value)
    return ""


def gloss_field(item, lang):
    key = f"{lang}_gloss"
    value = item.get(key)
    if isinstance(value, list):
        return "\n".join(str(part) for part in value)
    if value:
        return str(value)
    glossary = item.get("glossary")
    if isinstance(glossary, dict):
        return str(glossary.get(lang, ""))
    return ""


def item_number(item):
    return item.get("id", item.get("num", 1))


def item_title_hi(item):
    return text_field(item, "title_hi", "title")


def item_title_en(item):
    return text_field(item, "theme_en", "title_en", "title")


def item_theme(item):
    return text_field(item, "theme", "theme_hi", "title_hi", "title")


def item_original(item):
    return text_field(item, "original_text", "lines")


def item_hindi_translation(item):
    return text_field(item, "hindi_translation", "translation_hindi", "verse_hi")


def item_english_translation(item):
    return text_field(item, "english_translation", "translation_english", "verse_en")


def item_commentary(item):
    return text_field(item, "commentary", "meaning")


grouped = {
    "shabad": [x for x in all_items if genre_of(x) == "shabad"],
    "salok": [x for x in all_items if genre_of(x) == "salok"],
    "doha": [x for x in all_items if genre_of(x) == "doha"],
    "ramaini": [x for x in all_items if genre_of(x) == "ramaini"],
    "sakhi": [x for x in all_items if genre_of(x) == "sakhi"],
    "pad": [x for x in all_items if genre_of(x) == "pad"],
}


def render_markdown_volume(filename, title, subtitle, intro, items, prefix):
    filepath = os.path.join(content_dir, filename)
    with open(filepath, "w", encoding="utf-8") as handle:
        handle.write(f"# {title}\n")
        handle.write(f"### {subtitle}\n")
        handle.write(f"> **ग्रंथ परिचय**: {intro}\n\n")
        handle.write("---\n")
        handle.write(f"## 📜 विषय-सूची (Table of Contents - {len(items)} Masterpieces)\n\n")
        handle.write("| क्र.सं. | शीर्षक (Title) | मुख्य विषय (Theme) |\n")
        handle.write("|---|---|---|\n")

        for item in items:
            num = item_number(item)
            title_hi = item_title_hi(item)
            anchor = f"{prefix}-{num}"
            handle.write(f"| {num} | [{title_hi}](#{anchor}) | {item_theme(item)} |\n")

        handle.write("\n---\n\n")

        for item in items:
            num = item_number(item)
            title_hi = item_title_hi(item)
            title_en = item_title_en(item)
            anchor = f"{prefix}-{num}"
            original = item_original(item)
            verse_hi = item_hindi_translation(item)
            verse_en = item_english_translation(item)
            commentary = item_commentary(item)
            gloss_hi = gloss_field(item, "hindi")
            gloss_en = gloss_field(item, "english")

            handle.write(f'<a name="{anchor}"></a>\n')
            handle.write(f"## {title_hi}\n")
            handle.write(f"**English Title:** {title_en}\n\n")

            handle.write("### 📜 मूल रचना (Original Text - Devanagari)\n")
            handle.write("```text\n")
            handle.write(f"{original}\n")
            handle.write("```\n\n")

            if gloss_hi or gloss_en:
                handle.write("### 🔍 पदच्छेद एवं त्रिभाषी शब्दार्थ (Word-by-Word Trilingual Gloss)\n")
                if gloss_hi:
                    handle.write("#### 🇮🇳 हिंदी शब्दार्थ (Hindi Word-by-Word Meaning)\n")
                    handle.write("```text\n")
                    handle.write(f"{gloss_hi}\n")
                    handle.write("```\n\n")
                if gloss_en:
                    handle.write("#### 🌍 English Word-by-Word Gloss (Transliteration & Meaning)\n")
                    handle.write("```text\n")
                    handle.write(f"{gloss_en}\n")
                    handle.write("```\n\n")

            handle.write("### 🪶 छंदोबद्ध काव्यानुवाद (Metered Poetic Translations)\n")
            handle.write("#### 🇮🇳 आधुनिक हिंदी पद्यानुवाद (Hindi Poetic Verse)\n")
            handle.write(f"{verse_hi}\n\n")
            handle.write("#### 🇬🇧 Lyrical English Verse Translation\n")
            handle.write(f"{verse_en}\n\n")

            handle.write("### 💡 दार्शनिक एवं आध्यात्मिक मीमांसा (Philosophical Commentary)\n")
            handle.write(f"{commentary}\n\n")
            handle.write("---\n\n")

    print(f"Generated {filename} ({len(items)} items, {os.path.getsize(filepath)} bytes)")


render_markdown_volume(
    filename="Sant_Kabir_Shabad_Trilingual.md",
    title="संत कबीर: संपूर्ण 149 शब्द (Sant Kabir: Complete 149 Shabads)",
    subtitle="त्रिभाषी संपूर्ण महाग्रंथ: मूल देवनागरी, पदच्छेद, शब्दार्थ, काव्यानुवाद एवं दार्शनिक मीमांसा",
    intro="सिखों के परम पावन धर्मग्रंथ **'श्री गुरु ग्रंथ साहिब जी' (SGGS)** में दर्ज भक्त कबीर जी के संपूर्ण 149 पावन शब्द। प्रत्येक शब्द रागबद्ध, त्रिभाषी शब्दार्थ, छंदोबद्ध पद्यानुवाद और निर्गुण भक्ति की दार्शनिक व्याख्या से परिपूर्ण है।",
    items=grouped["shabad"],
    prefix="shabad",
)

render_markdown_volume(
    filename="Sant_Kabir_Salok_Trilingual.md",
    title="संत कबीर: संपूर्ण 245 सलोक (Sant Kabir: Complete 245 Saloks)",
    subtitle="त्रिभाषी संपूर्ण महाग्रंथ: मूल देवनागरी, पदच्छेद, शब्दार्थ, काव्यानुवाद एवं दार्शनिक मीमांसा",
    intro="श्री गुरु ग्रंथ साहिब जी में संकलित भक्त कबीर जी के संपूर्ण 243 सलोक एवं दो पराकाष्ठा सलोक (गगन दमामा बाजिओ एवं सूरा सो पहिचानीऐ)।",
    items=grouped["salok"],
    prefix="salok",
)

render_markdown_volume(
    filename="Sant_Kabir_Dohe_Trilingual.md",
    title="संत कबीर: संपूर्ण 84 अमर दोहे (Sant Kabir: Complete 84 Timeless Dohas)",
    subtitle="त्रिभाषी संपूर्ण महाग्रंथ: मूल देवनागरी, पदच्छेद, शब्दार्थ, काव्यानुवाद एवं दार्शनिक मीमांसा",
    intro="संत कबीर दास जी के सार्वकालिक, जन-मानस में रचे-बसे 84 अमर दोहे (जैसे: धीरे-धीरे रे मना, माटी कहे कुम्हार से, माला फेरत जुग भया, साईं इतना दीजिये, साधु ऐसा चाहिए)।",
    items=grouped["doha"],
    prefix="doha",
)

render_markdown_volume(
    filename="Sant_Kabir_Ramaini_Trilingual.md",
    title="संत कबीर: संपूर्ण रमैणी संग्रह (Sant Kabir: Complete Ramaini Collection)",
    subtitle="त्रिभाषी संपूर्ण महाग्रंथ: मूल देवनागरी, पदच्छेद, शब्दार्थ, काव्यानुवाद एवं दार्शनिक मीमांसा",
    intro="कबीर बीजक एवं कबीर वाङ्मय की दार्शनिक आधारशिला 'रमैणी' (बावनी, सतपदी, अष्टपदी, दुपदी, बारहपदी, चौपदी)।",
    items=grouped["ramaini"],
    prefix="ramaini",
)

render_markdown_volume(
    filename="Sant_Kabir_Granthavali_Sakhi_Trilingual.md",
    title="कबीर ग्रंथावली: संपूर्ण 59 साखी अंग (Kabir Granthavali: Complete 59 Sakhi Angs)",
    subtitle="डॉ. श्यामसुंदर दास संपादित कबीर ग्रंथावली का प्रामाणिक त्रिभाषी अध्ययन संस्करण (935 साखियाँ)",
    intro="नागरीप्रचारिणी सभा द्वारा प्रकाशित एवं डॉ. श्यामसुंदर दास द्वारा संपादित 'कबीर ग्रंथावली' के संपूर्ण 59 साखी अंग (गुरुदेव कौ अंग, सुमिरण कौ अंग, बिरह कौ अंग, आदि)।",
    items=grouped["sakhi"],
    prefix="sakhi",
)

render_markdown_volume(
    filename="Sant_Kabir_Granthavali_Pad_Trilingual.md",
    title="कबीर ग्रंथावली: संपूर्ण 17 पद राग (Kabir Granthavali: Complete 17 Pad Raags)",
    subtitle="डॉ. श्यामसुंदर दास संपादित कबीर ग्रंथावली का प्रामाणिक त्रिभाषी पद संकलन (407 पद)",
    intro="कबीर ग्रंथावली के सभी 17 शास्त्रीय रागों (राग गौड़ी, रामकली, आसावरी, सोरठि, केदारौ, आदि) में निबद्ध संपूर्ण 407 पद।",
    items=grouped["pad"],
    prefix="pad",
)

print("\nAll 6 Markdown study volumes generated successfully in content/kabir/!")
