# -*- coding: utf-8 -*-
"""Source-invariant tests for cached Kabir HTML fixtures (no extractor required)."""

import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import schema  # noqa: E402

HTML_DIR = ROOT / "data" / "kabir" / "raw" / "html"
DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
ENG_TO_DEV = str.maketrans("0123456789", "०१२३४५६७८९")


def to_devanagari_number(number: int) -> str:
    return str(number).translate(ENG_TO_DEV)


def read_html(name: str) -> str:
    return (HTML_DIR / name).read_text(encoding="utf-8")


def strip_tags(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", fragment))


def pre_lines(name: str) -> list[str]:
    source = read_html(name)
    match = re.search(r"<pre[^>]*>(.*?)</pre>", source, re.S | re.I)
    body = match.group(1) if match else source
    body = re.sub(r"<br\s*/?>", "\n", body, flags=re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", body))
    return [" ".join(line.split()) for line in text.splitlines() if line.strip()]


class SourceFixtureTests(unittest.TestCase):
    def test_sggs_shabads_have_150_entries_with_unnumbered_26(self):
        source = read_html("HindiShabadBhagatKabir.html")
        raw_headings = re.findall(r"<h3[^>]*>(.*?)</h3>", source, re.S | re.I)
        headings = [" ".join(strip_tags(item).split()) for item in raw_headings]
        self.assertEqual(len(headings), schema.TARGET_SGGS_SHABAD_COUNT)

        numbered = []
        unnumbered = []
        for position, title in enumerate(headings, 1):
            match = re.match(r"^(\d+)\.", title)
            if match:
                numbered.append(int(match.group(1)))
            else:
                unnumbered.append((position, title))

        self.assertEqual([position for position, _ in unnumbered], [26])
        self.assertIn("गज साढे", unnumbered[0][1])
        self.assertEqual(numbered, [n for n in range(1, 151) if n != 26])
        self.assertEqual(headings[135], "136. रामु सिमरु पछुताहिगा मन")

    def test_sggs_saloks_have_243_canonical_plus_two_appended_extras(self):
        source = read_html("HindiSalokBhagatKabir.html")
        text = strip_tags(source)
        markers = [int(raw.translate(DEV_DIGITS)) for raw in re.findall(r"॥\s*([०-९\d]+)\s*॥", text)]
        self.assertEqual(len(markers), schema.TARGET_SGGS_SALOK_TOTAL_RECORDS)
        self.assertEqual(markers, list(range(1, schema.TARGET_SGGS_SALOK_CANONICAL_COUNT + 1)) + [1, 2])
        self.assertEqual(text.count("सलोक कबीर"), 1)
        self.assertGreater(text.find("सलोक कबीर"), text.find("॥२४३॥"))
        self.assertIn("गगन दमामा", text[text.find("सलोक कबीर"):])
        self.assertIn("सूरा सो पहिचानीऐ", text[text.find("सलोक कबीर"):])
        self.assertIn("मः ३", text)
        self.assertIn("(नोट=", text)
        for num in schema.OTHER_AUTHOR_SALOKS:
            self.assertIn(f"॥{to_devanagari_number(num)}॥", text)

    def test_granthavali_pad_sources_and_kha_prati_notes(self):
        pad_files = sorted(HTML_DIR.glob("Pad-Raag-*.html"))
        self.assertEqual(len(pad_files), schema.TARGET_GV_PAD_RAAG_COUNT)

        gaudi = read_html("Pad-Raag-Gaudi-Bhakt-Kabir-Ji.html")
        self.assertIn("।144॥", gaudi)
        self.assertNotIn("॥144॥", gaudi)

        phrase = "ख-प्रति में इसके आगे यह पद है-"
        gaudi_count = strip_tags(gaudi).count(phrase)
        asavari_count = strip_tags(read_html("Pad-Raag-Asavari-Bhakt-Kabir-Ji.html")).count(phrase)
        self.assertEqual(gaudi_count, 3)
        self.assertEqual(asavari_count, 1)
        self.assertEqual(gaudi_count + asavari_count, schema.TARGET_GV_KHA_PRATI_PAD_NOTE_COUNT)

        for filename, title in (
            ("Pad-Raag-Gaudi-Bhakt-Kabir-Ji.html", "राग गौड़ी"),
            ("Pad-Raag-Asavari-Bhakt-Kabir-Ji.html", "राग आसावरी"),
            ("Pad-Raag-Suho-Bhakt-Kabir-Ji.html", "राग सूहौ"),
        ):
            self.assertIn(title, strip_tags(read_html(filename)))

    def test_suho_page_is_truncated_and_ramaini_page_has_suho_plus_seven_sections(self):
        suho_source = read_html("Pad-Raag-Suho-Bhakt-Kabir-Ji.html")
        ramaini_source = read_html("Ramaini-Bhakt-Kabir-Ji.html")
        suho_lines = pre_lines("Pad-Raag-Suho-Bhakt-Kabir-Ji.html")
        ramaini_lines = pre_lines("Ramaini-Bhakt-Kabir-Ji.html")
        final_chaupadi_line = "कहै कबीर हरि भगति बिन, मूकति नहीं रे मूल॥"
        self.assertNotIn(final_chaupadi_line, suho_lines)
        self.assertIn(final_chaupadi_line, ramaini_lines)
        self.assertLess(len(suho_lines), len(ramaini_lines))
        self.assertIn("ख-प्रति में इसके आगे यह रमैणी है-", strip_tags(suho_source))

        headings = [
            strip_tags(item).strip()
            for item in re.findall(r"<h3[^>]*>(.*?)</h3>", ramaini_source, re.S | re.I)
        ]
        self.assertEqual(headings[0], "राग सूहौ")
        expected_titles = [item["title_hi"] for item in schema.GV_RAMAINI_TARGETS]
        self.assertEqual(headings[1:], expected_titles)
        self.assertEqual(len(headings[1:]), schema.TARGET_GV_RAMAINI_COUNT)

    def test_parishisht_sources_have_expected_numbered_counts(self):
        for filename, expected, last in (
            ("Pad-Parishisht-Bhakt-Kabir-Ji.html", schema.TARGET_PAD_PARISHISHT_COUNT, 221),
            ("Sakhi-Parishisht-Bhakt-Kabir-Ji.html", schema.TARGET_SAKHI_PARISHISHT_COUNT, 192),
        ):
            lines = pre_lines(filename)
            self.assertIn("श्रीग्रंथसाहब", " ".join(lines[:3]))
            marked = [
                line for line in lines
                if re.search(r"॥\s*[०-९\d]+\s*॥\s*$", line)
            ]
            self.assertEqual(len(marked), expected, filename)
            marker = re.search(r"॥\s*([०-९\d]+)\s*॥\s*$", marked[-1]).group(1)
            self.assertEqual(int(marker.translate(DEV_DIGITS)), last, filename)

    def test_sakhi_ang_and_pad_file_counts(self):
        self.assertEqual(len(list(HTML_DIR.glob("Sakhi-*-Ang-*.html"))), schema.TARGET_GV_SAKHI_ANG_COUNT)
        self.assertEqual(len(list(HTML_DIR.glob("Pad-Raag-*.html"))), schema.TARGET_GV_PAD_RAAG_COUNT)
        self.assertTrue((HTML_DIR / "Kabir-Granthavali-Shyam-Sundar-Das.html").exists())


if __name__ == "__main__":
    unittest.main()
