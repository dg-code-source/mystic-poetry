# -*- coding: utf-8 -*-
"""Focused tests for Phase 4.3 staged Markdown volume publication."""

import contextlib
import copy
import hashlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.kabir.canonical import publish_content_stage, schema  # noqa: E402

CANONICAL_PATH = (
    ROOT / "data" / "kabir" / "canonical" / "kabir_canonical.json"
)
WRAPPER_PATH = ROOT / "scripts" / "kabir" / "06_compile_kabir_markdown.py"
STAGED_FILES = {
    "content/kabir/Sant_Kabir_Shabad_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Shabad_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Salok_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Dohe_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Ramaini_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Granthavali_Sakhi_Trilingual.md"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        ROOT
        / "data"
        / "kabir"
        / "canonical"
        / "staged"
        / "content"
        / "kabir"
        / "Sant_Kabir_Granthavali_Pad_Trilingual.md"
    ),
}
REPORT_PATH = ROOT / "data" / "kabir" / "canonical" / "content_stage_report.json"
STAGED_SHA256 = {
    "content/kabir/Sant_Kabir_Shabad_Trilingual.md": (
        "03ac2a1540a826a7cc1f53e2b0cee804123d7204d31b2fe11fe9e7b6afee1270"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        "782b2ae7ba3c5b9953ec86ccd54a23de88080f655420262e69ca3baa752b7d1c"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        "839df66d6f7078b1e19b61edba7a93e483aeeb9c5d3e2d71c524ca680183d1dd"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        "8ebe4c9679ddefe8708f1f30c264ba5ed6396774171f2b7b1912f7075b72562d"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        "e831f1fdb24772884ff6645d8c9207669551d1b29cab4da4e5278a4fe203efef"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        "b211382915ab0a028f696126c3dda90d72bf8601052c0aa2e6619d4192f7fb12"
    ),
    "data/kabir/canonical/content_stage_report.json": (
        "21b3f575184c6b913e6dd4254e014a2e2eb60972a3c4812817c5214fa11b0f14"
    ),
}
LIVE_BASELINES = {
    "data/kabir/kabir_data.json": (
        "aabd6be1b83f463af67ed849800ccd24a90b605a2142957b54af6ce81f18587c"
    ),
    "data/kabir/kabir_data.js": (
        "46beba0f7aed8d084500c994ff6c1075bb90238aa24980fb68ca609043dcc9a4"
    ),
    "data/kabir/kabir_manifest.js": (
        "9596715e8cd7d575c785e1f6985876218fafa8616c83a33bdfa509e9d65726f7"
    ),
    "content/kabir/Sant_Kabir_Shabad_Trilingual.md": (
        "246225adab0b5725230cd53ef7180da9139b6c29952130e1f23b8c2eab7348e4"
    ),
    "content/kabir/Sant_Kabir_Salok_Trilingual.md": (
        "db9901296c6ed637f252a3baa44814107cd2c439a9c795aeace88fd5e3301756"
    ),
    "content/kabir/Sant_Kabir_Dohe_Trilingual.md": (
        "b40d6039c928c370776096ad6aefabe961879f324a985072db958270a7c9d7d5"
    ),
    "content/kabir/Sant_Kabir_Ramaini_Trilingual.md": (
        "39735e36609f779c6cd96910c5481e72df8b61e0354f3b2e6c22cc743040c348"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md": (
        "97b5d1506e399275cc5545ef170f03725d2ca39fcf67e4ac245dcc34017b1d2b"
    ),
    "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md": (
        "03a68dddd3f64b95fd5028ddabba9a73317c59a75b72eecd6ce2d06e0081a265"
    ),
}
EXPECTED_TITLES = {
    "shabad": (
        "संत कबीर: संपूर्ण 150 शब्द (Sant Kabir: Complete 150 Shabads)"
    ),
    "salok": (
        "संत कबीर: 243 मूल सलोक एवं 2 परिशिष्ट सलोक "
        "(Sant Kabir: 243 Canonical Saloks and 2 Supplemental Saloks)"
    ),
    "doha": (
        "संत कबीर: 84 प्रचलित दोहे — पूरक संग्रह "
        "(Sant Kabir: 84 Popular Dohas — Supplemental Selection)"
    ),
    "ramaini": "संत कबीर: संपूर्ण 7 रमैणी (Sant Kabir: Complete 7 Ramainis)",
    "sakhi": (
        "कबीर ग्रंथावली: संपूर्ण 59 साखी अंग — 807 मुख्य साखियाँ "
        "(Kabir Granthavali: Complete 59 Sakhi Angs — 807 Main Sakhis)"
    ),
    "pad": (
        "कबीर ग्रंथावली: 17 पद राग (404 पद) एवं पद परिशिष्ट "
        "(49 अप्रतिरूप पद) (Kabir Granthavali: 17 Pad Raags (404 Pads) "
        "and Pad-Parishisht Appendix (49 Unique Pads))"
    ),
}
EXPECTED_VOLUME_COUNTS = {
    "shabad": (150, 150, 1689, 1, 0),
    "salok": (245, 245, 490, 1, 0),
    "doha": (84, 84, 168, 0, 0),
    "ramaini": (7, 7, 541, 0, 0),
    "sakhi": (59, 807, 1618, 177, 137),
    "pad": (18, 453, 3246, 30, 4),
}
EXPECTED_VOLUME_FILES = {
    "shabad": "content/kabir/Sant_Kabir_Shabad_Trilingual.md",
    "salok": "content/kabir/Sant_Kabir_Salok_Trilingual.md",
    "doha": "content/kabir/Sant_Kabir_Dohe_Trilingual.md",
    "ramaini": "content/kabir/Sant_Kabir_Ramaini_Trilingual.md",
    "sakhi": "content/kabir/Sant_Kabir_Granthavali_Sakhi_Trilingual.md",
    "pad": "content/kabir/Sant_Kabir_Granthavali_Pad_Trilingual.md",
}
EXPECTED_VOLUME_BYTES = {
    "shabad": 2117116,
    "salok": 979101,
    "doha": 312660,
    "ramaini": 468370,
    "sakhi": 1137819,
    "pad": 2234354,
}
EXPECTED_ATTRIBUTIONS = {
    "kabir_salok_212": "Nama",
    "kabir_salok_213": "Nama",
    "kabir_salok_220": "Guru Amar Das (Mahalla 3)",
    "kabir_salok_242": "Ravidas",
}
EXPECTED_FRONTMATTER_UIDS = [
    "kabir_ramaini_2",
    "kabir_sakhi_16",
    "kabir_pad_6",
    "kabir_pad_18",
]
EXPECTED_SOURCE_HEADING_WORKS = [
    "kabir_salok_209",
    "kabir_salok_210",
    "kabir_salok_211",
    "kabir_salok_214",
    "kabir_salok_220",
    "kabir_salok_221",
    "kabir_salok_244",
]
EXPECTED_SUPPLEMENTAL = {
    "salok": ("supplemental_sggs_appendix", ["kabir_salok_244", "kabir_salok_245"]),
    "doha": (
        "supplemental_popular",
        [f"kabir_doha_{index}" for index in range(1, 85)],
    ),
    "pad": ("parishisht_unique", ["kabir_pad_18"]),
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def code_blocks(text: str) -> list[tuple[str, str]]:
    return re.findall(
        r"^(`{3,})text\n(.*?)\n\1$", text, flags=re.MULTILINE | re.DOTALL
    )


def work_chunks(text: str) -> dict[str, str]:
    matches = list(publish_content_stage.ANCHOR_RE.finditer(text))
    chunks = {}
    for index, match in enumerate(matches):
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else len(text)
        )
        chunks[match.group(1)] = text[match.start() : end]
    return chunks


class ContentStageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = publish_content_stage.load_canonical()
        cls.bundle = publish_content_stage.build_content_bundle(cls.document)
        cls.files = cls.bundle["files"]
        cls.report = cls.bundle["report"]
        cls.works_by_genre = {
            genre: [
                work
                for work in cls.document["works"]
                if work["genre"] == genre
            ]
            for genre in publish_content_stage.GENRE_ORDER
        }
        cls.works = {
            work["uid"]: work for work in cls.document["works"]
        }
        cls.volumes = {
            volume["genre"]: volume
            for volume in cls.document["metadata"]["published_volumes"]
        }

    def _assert_stage_error(self, callable_, *args, **kwargs):
        with self.assertRaises(publish_content_stage.ContentStageError):
            callable_(*args, **kwargs)

    def _validate_mutated(self, genre, mutate):
        volume = self.volumes[genre]
        text = self.files[volume["file"]]
        mutated = mutate(text)
        self.assertNotEqual(mutated, text)
        return publish_content_stage._validate_rendered_volume(
            self.document,
            volume,
            self.works_by_genre[genre],
            mutated,
        )

    def _assert_mutated_invalid(self, genre, mutate):
        with self.assertRaises(publish_content_stage.ContentStageError):
            self._validate_mutated(genre, mutate)

    def test_artifact_pins_determinism_and_report_contract(self):
        self.assertEqual(
            sha256_file(CANONICAL_PATH),
            publish_content_stage.CANONICAL_SHA256,
        )
        self.assertEqual(
            publish_content_stage.load_canonical(), self.document
        )
        self.assertEqual(
            sha256_file(REPORT_PATH),
            STAGED_SHA256[
                "data/kabir/canonical/content_stage_report.json"
            ],
        )
        for relative, path in STAGED_FILES.items():
            self.assertEqual(
                sha256_file(path), STAGED_SHA256[relative], relative
            )

        for volume in self.document["metadata"]["published_volumes"]:
            relative = volume["file"]
            path = STAGED_FILES[relative]
            expected_text = self.files[relative]
            self.assertEqual(
                path.read_text(encoding="utf-8"), expected_text
            )
            self.assertEqual(
                sha256_file(path),
                hashlib.sha256(expected_text.encode("utf-8")).hexdigest(),
            )
            self.assertEqual(
                len(expected_text.encode("utf-8")),
                EXPECTED_VOLUME_BYTES[volume["genre"]],
            )

        fresh_bundle = publish_content_stage.build_content_bundle()
        self.assertEqual(fresh_bundle["files"], self.files)
        self.assertEqual(fresh_bundle["report"], self.report)
        self.assertEqual(
            json.loads(REPORT_PATH.read_text(encoding="utf-8")),
            self.report,
        )

        report = self.report
        self.assertEqual(report["schema_version"], schema.SCHEMA_VERSION)
        self.assertEqual(
            report["generator"], publish_content_stage.GENERATOR
        )
        self.assertEqual(
            report["report"], publish_content_stage.REPORT_NAME
        )
        self.assertEqual(
            report["source"],
            {
                "path": "data/kabir/canonical/kabir_canonical.json",
                "sha256": publish_content_stage.CANONICAL_SHA256,
            },
        )
        self.assertEqual(
            report["stage_dir"],
            "data/kabir/canonical/staged/content/kabir",
        )
        self.assertEqual(
            list(report["checks"]), list(publish_content_stage.CHECK_KEYS)
        )
        self.assertTrue(all(report["checks"].values()))
        self.assertEqual(
            report["totals"],
            {
                "volumes": 6,
                "works": 563,
                "compositions": 1746,
                "main_lines": 7752,
                "notes": 209,
                "variants": 141,
                "editorial_frontmatter_entries": 4,
                "attributions": 4,
                "source_headings": 7,
            },
        )

        self.assertEqual(len(report["outputs"]), 6)
        self.assertEqual(len(report["volumes"]), 6)
        for index, genre in enumerate(
            publish_content_stage.GENRE_ORDER, start=1
        ):
            relative = EXPECTED_VOLUME_FILES[genre]
            text = self.files[relative]
            self.assertEqual(
                report["outputs"][genre],
                {
                    "path": (
                        "data/kabir/canonical/staged/content/kabir/"
                        + Path(relative).name
                    ),
                    "sha256": hashlib.sha256(
                        text.encode("utf-8")
                    ).hexdigest(),
                    "bytes": len(text.encode("utf-8")),
                },
            )
            volume_report = report["volumes"][index - 1]
            self.assertEqual(volume_report["order"], index)
            self.assertEqual(volume_report["genre"], genre)
            self.assertEqual(volume_report["file"], relative)
            self.assertEqual(
                volume_report["staged_path"],
                report["outputs"][genre]["path"],
            )
            self.assertEqual(
                volume_report["volume_title"],
                EXPECTED_TITLES[genre],
            )
            self.assertEqual(
                volume_report["sha256"],
                report["outputs"][genre]["sha256"],
            )
            self.assertEqual(
                volume_report["bytes"],
                report["outputs"][genre]["bytes"],
            )
            (
                expected_works,
                expected_compositions,
                expected_lines,
                expected_notes,
                expected_variants,
            ) = EXPECTED_VOLUME_COUNTS[genre]
            self.assertEqual(volume_report["works"], expected_works)
            self.assertEqual(
                volume_report["compositions"], expected_compositions
            )
            self.assertEqual(
                volume_report["main_lines"], expected_lines
            )
            self.assertEqual(volume_report["notes"], expected_notes)
            self.assertEqual(
                volume_report["variants"], expected_variants
            )
        self.assertEqual(
            [entry["attributions"] for entry in report["volumes"]],
            [0, 4, 0, 0, 0, 0],
        )
        self.assertEqual(
            [
                entry["editorial_frontmatter_entries"]
                for entry in report["volumes"]
            ],
            [0, 0, 0, 1, 1, 2],
        )
        self.assertEqual(
            [entry["source_headings"] for entry in report["volumes"]],
            [0, 7, 0, 0, 0, 0],
        )

    def test_volume_headers_titles_intros_counts_and_policy(self):
        metadata = self.document["metadata"]
        for volume in metadata["published_volumes"]:
            genre = volume["genre"]
            text = self.files[volume["file"]]
            (
                works_count,
                compositions_count,
                lines_count,
                notes_count,
                variants_count,
            ) = EXPECTED_VOLUME_COUNTS[genre]
            self.assertEqual(volume["volume_title"], EXPECTED_TITLES[genre])
            self.assertTrue(
                text.startswith(
                    f"# {EXPECTED_TITLES[genre]}\n"
                    f"### {publish_content_stage.VOLUME_SUBTITLE}\n\n"
                )
            )
            self.assertIn(
                f"> **ग्रंथ परिचय**: {volume['volume_claim_hi']}\n",
                text,
            )
            self.assertIn(
                f"> **Volume Summary:** {volume['volume_claim_en']}\n",
                text,
            )
            self.assertIn(
                f"> **संस्करण गणना / Edition Counts:** "
                f"{works_count:,} works · {compositions_count:,} "
                f"compositions · {lines_count:,} main lines · "
                f"{notes_count:,} notes · {variants_count:,} variants\n",
                text,
            )
            self.assertIn(
                "## 📜 विषय-सूची (Table of Contents - "
                f"{works_count} Works / {compositions_count} "
                "Compositions)\n",
                text,
            )
            self.assertIn(
                "| क्र.सं. | शीर्षक (Title) | मुख्य विषय (Theme) | "
                "वर्ग (Scope) |\n|---|---|---|---|\n",
                text,
            )
            toc_start = text.index("## 📜 विषय-सूची")
            toc_end = text.index("\n\n---\n", toc_start)
            toc_rows = [
                line
                for line in text[toc_start:toc_end].splitlines()
                if re.match(r"^\| \d+ \|", line)
            ]
            self.assertEqual(toc_rows, [
                publish_content_stage._toc_row(work, metadata)
                for work in self.works_by_genre[genre]
            ])
            self.assertEqual(len(toc_rows), works_count)
            for token in publish_content_stage.FORBIDDEN_STALE_TOKENS:
                self.assertNotIn(token, text, (genre, token))

        claim_fragments = {
            "shabad": ("150", "1,689", "शब्द 26"),
            "salok": ("243", "2", "490", "नामा", "रविदास"),
            "doha": ("84", "168", "पूरक", "बाहर", "नहीं"),
            "ramaini": ("7", "541", "kabir_pad_16", "सूहौ"),
            "sakhi": ("59", "807", "1,618", "177", "137"),
            "pad": (
                "17",
                "404",
                "2,907",
                "49",
                "339",
                "18",
                "453",
                "3,246",
            ),
        }
        for genre, fragments in claim_fragments.items():
            text = self.files[EXPECTED_VOLUME_FILES[genre]]
            for fragment in fragments:
                self.assertIn(fragment, text, (genre, fragment))

    def test_toc_anchors_canonical_order_and_links_resolve(self):
        for volume in self.document["metadata"]["published_volumes"]:
            genre = volume["genre"]
            text = self.files[volume["file"]]
            works = self.works_by_genre[genre]
            expected_anchors = [
                f"{publish_content_stage.GENRE_PREFIX[genre]}-{work['id']}"
                for work in works
            ]
            anchors = publish_content_stage.ANCHOR_RE.findall(text)
            toc_links = publish_content_stage.TOC_LINK_RE.findall(text)
            self.assertEqual(anchors, expected_anchors)
            self.assertEqual(len(anchors), len(set(anchors)))
            self.assertEqual(toc_links, expected_anchors)
            self.assertTrue(set(toc_links) <= set(anchors))
            self.assertEqual(
                [work["canonical_order"] for work in works],
                list(range(1, len(works) + 1)),
            )
            chunks = work_chunks(text)
            self.assertEqual(list(chunks), expected_anchors)
            for work in works:
                anchor = (
                    f"{publish_content_stage.GENRE_PREFIX[genre]}-"
                    f"{work['id']}"
                )
                chunk = chunks[anchor]
                self.assertTrue(
                    chunk.startswith(
                        f'<a name="{anchor}"></a>\n'
                        f"## {work['title']}\n"
                    ),
                    work["uid"],
                )
                self.assertIn(
                    f"**Canonical UID:** `{work['uid']}` · "
                    f"**Scope:** "
                    f"{publish_content_stage._scope_label(self.document['metadata'], work['scope'])} · "
                    f"**Order:** {work['canonical_order']} · "
                    f"**Origin:** `{work['content_origin']}`\n",
                    chunk,
                )
            # Anchor definitions occur after the TOC, and no duplicate
            # inline Markdown links exist outside the TOC.
            self.assertGreater(text.index("<a name="), text.index("| 1 |"))

    def test_attribution_and_supplemental_scope_policy(self):
        metadata = self.document["metadata"]
        salok_text = self.files[EXPECTED_VOLUME_FILES["salok"]]
        attributed = [
            work
            for work in self.document["works"]
            if work.get("attribution")
        ]
        self.assertEqual(
            [work["uid"] for work in attributed],
            list(EXPECTED_ATTRIBUTIONS),
        )
        for work in attributed:
            author = EXPECTED_ATTRIBUTIONS[work["uid"]]
            self.assertEqual(work["attribution"]["author"], author)
            fid = f"attr-{work['uid']}"
            self.assertIn(
                f"**श्रेय / Attribution:** {author}[^{fid}]",
                salok_text,
            )
            body = publish_content_stage._format_attribution(
                work["attribution"]
            )
            self.assertIn(
                publish_content_stage._footnote_definition(fid, body),
                salok_text,
            )
            self.assertIn(
                f" · श्रेय: {author}](#", salok_text
            )
            self.assertIn("प्रमाण / Evidence:", body)

        expected_banners = {
            "salok": 1,
            "doha": 1,
            "pad": 1,
            "shabad": 0,
            "ramaini": 0,
            "sakhi": 0,
        }
        for genre, expected_count in expected_banners.items():
            text = self.files[EXPECTED_VOLUME_FILES[genre]]
            self.assertEqual(
                text.count("## 📎 "), expected_count, genre
            )
        for genre, (scope, uids) in EXPECTED_SUPPLEMENTAL.items():
            text = self.files[EXPECTED_VOLUME_FILES[genre]]
            works = self.works_by_genre[genre]
            self.assertEqual(
                [work["uid"] for work in works if work["scope"] == scope],
                uids,
            )
            label = publish_content_stage._scope_label(metadata, scope)
            banner = f"## 📎 {label}\n"
            self.assertIn(banner, text)
            self.assertEqual(text.count(banner), 1)
            first_uid = uids[0]
            first_work = self.works[first_uid]
            first_anchor = (
                f"{publish_content_stage.GENRE_PREFIX[genre]}-"
                f"{first_work['id']}"
            )
            self.assertLess(
                text.index(banner),
                text.index(f'<a name="{first_anchor}"></a>'),
            )
            policy_line = (
                "> **वर्ग सूचना / Scope Policy — "
                f"{publish_content_stage._non_core_label(metadata, scope)}:** "
                f"{metadata['scope_policy'][scope]}"
            )
            self.assertIn(policy_line, text)
            self.assertEqual(text.count(policy_line), 1)
            for uid in uids:
                work = self.works[uid]
                self.assertEqual(work["scope"], scope)
                scope_label = publish_content_stage._scope_label(
                    metadata, scope
                )
                self.assertIn(
                    f"**Scope:** {scope_label} · "
                    f"**Order:** {work['canonical_order']} ·",
                    text,
                )

        doha_text = self.files[EXPECTED_VOLUME_FILES["doha"]]
        self.assertTrue(
            all(
                work["scope"] == "supplemental_popular"
                for work in self.works_by_genre["doha"]
            )
        )
        self.assertIn(
            metadata["scope_policy"]["supplemental_popular"],
            doha_text,
        )

    def test_frontmatter_source_headings_and_composition_details(self):
        metadata = self.document["metadata"]
        frontmatter_works = [
            work
            for work in self.document["works"]
            if work.get("editorial_frontmatter")
        ]
        self.assertEqual(
            [work["uid"] for work in frontmatter_works],
            EXPECTED_FRONTMATTER_UIDS,
        )
        self.assertEqual(
            sum(len(work["editorial_frontmatter"]) for work in frontmatter_works),
            4,
        )
        for genre in publish_content_stage.GENRE_ORDER:
            text = self.files[EXPECTED_VOLUME_FILES[genre]]
            expected_count = sum(
                1
                for work in self.works_by_genre[genre]
                if work.get("editorial_frontmatter")
            )
            self.assertEqual(
                text.count(
                    "### 📝 संपादकीय प्रारंभिक सामग्री "
                    "(Editorial Frontmatter)\n"
                ),
                expected_count,
                genre,
            )
        for work in frontmatter_works:
            text = self.files[EXPECTED_VOLUME_FILES[work["genre"]]]
            chunks = work_chunks(text)
            anchor = (
                f"{publish_content_stage.GENRE_PREFIX[work['genre']]}-"
                f"{work['id']}"
            )
            chunk = chunks[anchor]
            self.assertEqual(
                chunk.count(
                    "### 📝 संपादकीय प्रारंभिक सामग्री "
                    "(Editorial Frontmatter)\n"
                ),
                len(work["editorial_frontmatter"]),
            )
            for item in work["editorial_frontmatter"]:
                self.assertIn(
                    publish_content_stage._code_block(str(item["text"])),
                    chunk,
                )
                for gloss in item.get("line_glosses", []):
                    index = int(gloss["line_index"]) + 1
                    self.assertIn(
                        f"- **पंक्ति {index} / Line {index}:**", chunk
                    )
                    self.assertIn(
                        f"  - **हिंदी शब्दार्थ:** {gloss['hindi_gloss']}",
                        chunk,
                    )
                    self.assertIn(
                        f"  - **English Gloss:** {gloss['english_gloss']}",
                        chunk,
                    )
                    self.assertIn(
                        "  - **हिंदी अनुवाद:** "
                        f"{gloss['hindi_line_translation']}",
                        chunk,
                    )
                    self.assertIn(
                        "  - **English Translation:** "
                        f"{gloss['english_line_translation']}",
                        chunk,
                    )

        heading_works = [
            work
            for work in self.document["works"]
            if any(
                composition.get("source_headings")
                for composition in work["compositions"]
            )
        ]
        self.assertEqual(
            [work["uid"] for work in heading_works],
            EXPECTED_SOURCE_HEADING_WORKS,
        )
        self.assertEqual(
            sum(
                len(composition.get("source_headings", []))
                for work in heading_works
                for composition in work["compositions"]
            ),
            7,
        )
        for genre in publish_content_stage.GENRE_ORDER:
            text = self.files[EXPECTED_VOLUME_FILES[genre]]
            expected_count = sum(
                1
                for work in self.works_by_genre[genre]
                if any(
                    composition.get("source_headings")
                    for composition in work["compositions"]
                )
            )
            self.assertEqual(
                text.count("### 🔖 स्रोत शीर्षक (Source Headings)\n"),
                expected_count,
                genre,
            )
        salok_text = self.files[EXPECTED_VOLUME_FILES["salok"]]
        for work in heading_works:
            chunk = work_chunks(salok_text)[
                f"salok-{work['id']}"
            ]
            for composition in work["compositions"]:
                glosses = {
                    int(item["heading_index"]): item
                    for item in composition.get(
                        "source_heading_glosses", []
                    )
                }
                for index, heading in enumerate(
                    composition.get("source_headings", [])
                ):
                    entry = (
                        f"- **{heading}** "
                        f"(`{composition['composition_id']}`)"
                    )
                    gloss = glosses.get(index)
                    if gloss:
                        entry += (
                            f" — **हिंदी शब्दार्थ:** "
                            f"{gloss['hindi_gloss']}"
                            f" · **English Gloss:** "
                            f"{gloss['english_gloss']}"
                        )
                    self.assertIn(entry, chunk)

        pad_text = self.files[EXPECTED_VOLUME_FILES["pad"]]
        details_marker = "### 🧩 रचना-विवरण (Composition Details)\n"
        self.assertEqual(pad_text.count(details_marker), 1)
        for genre in ("shabad", "salok", "doha", "ramaini", "sakhi"):
            self.assertNotIn(
                details_marker,
                self.files[EXPECTED_VOLUME_FILES[genre]],
            )
        pad18 = self.works["kabir_pad_18"]
        self.assertEqual(pad18["content_origin"], "new_authored")
        self.assertEqual(pad18["scope"], "parishisht_unique")
        self.assertEqual(len(pad18["compositions"]), 49)
        self.assertEqual(
            sum(len(comp["lines"]) for comp in pad18["compositions"]),
            339,
        )
        details_start = pad_text.index(details_marker)
        details_end = pad_text.index("\n\n### ", details_start)
        details_section = pad_text[details_start:details_end]
        self.assertEqual(
            details_section.count("- **पद परिशिष्ट "), 49
        )
        for composition in pad18["compositions"]:
            self.assertIn(
                f"- **{composition['title']}** "
                f"(`{composition['composition_id']}`)",
                details_section,
            )
            self.assertIn(
                f"**Theme (हिंदी):** {composition['theme']}",
                details_section,
            )
            self.assertIn(
                f"**Theme (English):** {composition['theme_en']}",
                details_section,
            )
            self.assertIn(
                "  - **मीमांसा / Commentary:** "
                f"{composition['commentary']}",
                details_section,
            )
        self.assertIn("kabir_pad_18", pad_text)
        self.assertIn(
            "**Origin:** `new_authored`",
            pad_text[pad_text.index('<a name="pad-18">') :],
        )
        self.assertIn(
            "[^note-pad_parishisht_133-0]", pad_text
        )

    def test_notes_and_variants_are_rendered_as_footnotes(self):
        expected_counts = {
            "shabad": (0, 1, 0, 1, 1),
            "salok": (4, 1, 0, 5, 5),
            "doha": (0, 0, 0, 0, 0),
            "ramaini": (0, 0, 0, 0, 0),
            "sakhi": (0, 177, 137, 314, 314),
            "pad": (0, 30, 4, 34, 34),
        }
        for volume in self.document["metadata"]["published_volumes"]:
            genre = volume["genre"]
            text = self.files[volume["file"]]
            defs = publish_content_stage.FOOTNOTE_DEF_RE.findall(text)
            refs = publish_content_stage.FOOTNOTE_REF_RE.findall(text)
            attr = [fid for fid in defs if fid.startswith("attr-")]
            notes = [fid for fid in defs if fid.startswith("note-")]
            variants = [
                fid for fid in defs if fid.startswith("variant-")
            ]
            expected_attr, expected_notes, expected_variants, nrefs, ndefs = (
                expected_counts[genre]
            )
            self.assertEqual(len(attr), expected_attr, genre)
            self.assertEqual(len(notes), expected_notes, genre)
            self.assertEqual(len(variants), expected_variants, genre)
            self.assertEqual(len(refs), nrefs, genre)
            self.assertEqual(len(defs), ndefs, genre)
            self.assertEqual(len(defs), len(set(defs)), genre)
            self.assertEqual(set(refs), set(defs), genre)
            if defs:
                last_anchor = [
                    match.start()
                    for match in publish_content_stage.ANCHOR_RE.finditer(
                        text
                    )
                ][-1]
                self.assertGreater(
                    text.index("[^" + defs[0] + "]:"), last_anchor
                )

        all_notes = 0
        all_variants = 0
        chunks_by_genre = {
            genre: work_chunks(
                self.files[EXPECTED_VOLUME_FILES[genre]]
            )
            for genre in publish_content_stage.GENRE_ORDER
        }
        for work in self.document["works"]:
            text = self.files[EXPECTED_VOLUME_FILES[work["genre"]]]
            anchor = (
                f"{publish_content_stage.GENRE_PREFIX[work['genre']]}-"
                f"{work['id']}"
            )
            chunk = chunks_by_genre[work["genre"]][anchor]
            expected_refs = []
            if work.get("attribution"):
                attr_fid = f"attr-{work['uid']}"
                expected_refs.append(attr_fid)
                self.assertIn(
                    publish_content_stage._footnote_definition(
                        attr_fid,
                        publish_content_stage._format_attribution(
                            work["attribution"]
                        ),
                    ),
                    text,
                )
            for index, note in enumerate(work["notes"]):
                fid = f"note-{work['uid']}-{index}"
                expected_refs.append(fid)
                all_notes += 1
                self.assertIn(
                    publish_content_stage._footnote_definition(
                        fid, publish_content_stage._format_note(note)
                    ),
                    text,
                )
            for index, variant in enumerate(work["variants"]):
                fid = f"variant-{work['uid']}-{index}"
                expected_refs.append(fid)
                all_variants += 1
                self.assertIn(
                    publish_content_stage._footnote_definition(
                        fid, publish_content_stage._format_variant(variant)
                    ),
                    text,
                )
            for composition in work["compositions"]:
                comp_id = composition["composition_id"]
                for index, note in enumerate(composition["notes"]):
                    fid = f"note-{comp_id}-{index}"
                    expected_refs.append(fid)
                    all_notes += 1
                    self.assertIn(
                        publish_content_stage._footnote_definition(
                            fid, publish_content_stage._format_note(note)
                        ),
                        text,
                    )
                for index, variant in enumerate(
                    composition["variants"]
                ):
                    fid = f"variant-{comp_id}-{index}"
                    expected_refs.append(fid)
                    all_variants += 1
                    self.assertIn(
                        publish_content_stage._footnote_definition(
                            fid,
                            publish_content_stage._format_variant(variant),
                        ),
                        text,
                    )
            for fid in expected_refs:
                self.assertRegex(
                    chunk,
                    r"\[\^" + re.escape(fid) + r"\](?!:)",
                    work["uid"],
                )
            self.assertEqual(
                len(publish_content_stage.FOOTNOTE_REF_RE.findall(chunk)),
                len(expected_refs),
                work["uid"],
            )
        self.assertEqual(all_notes, 209)
        self.assertEqual(all_variants, 141)

        shabad_text = self.files[EXPECTED_VOLUME_FILES["shabad"]]
        self.assertIn("[^note-sggs_shabad_150-0]", shabad_text)
        note150 = self.works["kabir_shabad_150"]["compositions"][0][
            "notes"
        ][0]
        self.assertIn(
            publish_content_stage._format_note(note150),
            shabad_text,
        )
        pad_text = self.files[
            EXPECTED_VOLUME_FILES["pad"]
        ]
        pad18 = self.works["kabir_pad_18"]
        pp133 = next(
            comp
            for comp in pad18["compositions"]
            if comp["composition_id"] == "pad_parishisht_133"
        )
        self.assertEqual(len(pp133["notes"]), 1)
        self.assertEqual(pp133["notes"][0]["kind"], "tipani")
        self.assertIn(
            "[^note-pad_parishisht_133-0]",
            pad_text,
        )
        self.assertIn(
            publish_content_stage._footnote_definition(
                "note-pad_parishisht_133-0",
                publish_content_stage._format_note(pp133["notes"][0]),
            ),
            pad_text,
        )
        self.assertIn("Pad-Parishisht-Bhakt-Kabir-Ji.html#note-L1178", pad_text)
        sakhi_text = self.files[
            EXPECTED_VOLUME_FILES["sakhi"]
        ]
        self.assertIn(
            "[^variant-gv_sakhi_gurudev_25-0]", sakhi_text
        )
        self.assertIn(
            "related_to: `gv_sakhi_gurudev_25`",
            sakhi_text,
        )
        self.assertIn("kha_prati_extra_sakhi", sakhi_text)
        self.assertIn(
            "end_marker: `॥27॥`", sakhi_text
        )

    def test_canonical_content_parity_for_all_works(self):
        metadata = self.document["metadata"]
        for volume in metadata["published_volumes"]:
            genre = volume["genre"]
            text = self.files[volume["file"]]
            chunks = work_chunks(text)
            for work in self.works_by_genre[genre]:
                uid = work["uid"]
                anchor = (
                    f"{publish_content_stage.GENRE_PREFIX[genre]}-"
                    f"{work['id']}"
                )
                chunk = chunks[anchor]
                self.assertTrue(
                    chunk.startswith(
                        f'<a name="{anchor}"></a>\n'
                        f"## {work['title']}\n"
                        f"**English Title:** {work['theme_en']}\n"
                        f"**मुख्य विषय / Theme:** {work['theme']}\n"
                    ),
                    uid,
                )
                expected_blocks = []
                for item in work.get("editorial_frontmatter", []):
                    expected_blocks.append(str(item["text"]))
                expected_blocks.extend(
                    [
                        "\n".join(work["lines"]),
                        "\n".join(
                            publish_content_stage._flatten_composition_lines(
                                work, "hindi_gloss"
                            )
                        ),
                        "\n".join(
                            publish_content_stage._flatten_composition_lines(
                                work, "english_gloss"
                            )
                        ),
                    ]
                )
                rendered_blocks = [
                    block for _, block in code_blocks(chunk)
                ]
                self.assertEqual(
                    rendered_blocks, expected_blocks, uid
                )
                self.assertEqual(
                    len(rendered_blocks),
                    len(work.get("editorial_frontmatter", [])) + 3,
                    uid,
                )
                hi_translation, en_translation = (
                    publish_content_stage._work_translations(work)
                )
                self.assertIn(
                    "### 🪶 छंदोबद्ध काव्यानुवाद "
                    "(Metered Poetic Translations)\n"
                    "#### 🇮🇳 आधुनिक हिंदी पद्यानुवाद "
                    "(Hindi Poetic Verse)\n"
                    f"{hi_translation}\n\n"
                    "#### 🇬🇧 Lyrical English Verse Translation\n"
                    f"{en_translation}\n",
                    chunk,
                    uid,
                )
                self.assertIn(
                    "### 💡 दार्शनिक एवं आध्यात्मिक मीमांसा "
                    "(Philosophical Commentary)\n"
                    f"{work['commentary']}\n",
                    chunk,
                    uid,
                )
                self.assertIn(
                    f"**Canonical UID:** `{uid}` · **Scope:** "
                    f"{publish_content_stage._scope_label(metadata, work['scope'])} · "
                    f"**Order:** {work['canonical_order']} · "
                    f"**Origin:** `{work['content_origin']}`",
                    chunk,
                    uid,
                )

    def test_stale_claims_and_tampering_are_rejected(self):
        doha_text = self.files[EXPECTED_VOLUME_FILES["doha"]]
        for token in publish_content_stage.FORBIDDEN_STALE_TOKENS:
            with self.subTest(token=token):
                self._assert_mutated_invalid(
                    "doha",
                    lambda text, token=token: text.replace(
                        "## 📜 विषय-सूची",
                        f"{token}\n## 📜 विषय-सूची",
                        1,
                    ),
                )

        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                EXPECTED_TITLES["shabad"], "Wrong Title", 1
            ),
        )
        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                "150 works · 150 compositions",
                "149 works · 149 compositions",
                1,
            ),
        )
        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                "#shabad-1", "#shabad-999", 1
            ),
        )
        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                '<a name="shabad-1"></a>', '<a name="shabad-2"></a>', 1
            ),
        )
        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                "[^note-sggs_shabad_150-0]", "", 1
            ),
        )
        self._assert_mutated_invalid(
            "shabad",
            lambda text: text.replace(
                "[^note-sggs_shabad_150-0]:", "[^note-missing]:", 1
            ),
        )
        self._assert_mutated_invalid(
            "salok",
            lambda text: text.replace(
                "**श्रेय / Attribution:** Nama[^attr-kabir_salok_212]",
                "**श्रेय / Attribution:** Nama",
                1,
            ),
        )
        self._assert_mutated_invalid(
            "salok",
            lambda text: text.replace(
                "## 📎 परिशिष्ट सलोक", "## परिशिष्ट सलोक", 1
            ),
        )
        self._assert_mutated_invalid(
            "pad",
            lambda text: text.replace(
                "49 reviewed unique Pad-Parishisht pads published once in "
                "new grouped reader work kabir_pad_18 (Pad volume appendix).",
                "40 unique pads.",
                1,
            ),
        )
        self._assert_mutated_invalid(
            "ramaini",
            lambda text: text.replace(
                "### 📝 संपादकीय प्रारंभिक सामग्री "
                "(Editorial Frontmatter)\n",
                "",
                1,
            ),
        )
        self._assert_mutated_invalid(
            "salok",
            lambda text: text.replace(
                "### 🔖 स्रोत शीर्षक (Source Headings)\n",
                "",
                1,
            ),
        )
        self._assert_mutated_invalid(
            "pad",
            lambda text: text.replace(
                "### 🧩 रचना-विवरण (Composition Details)\n",
                "",
                1,
            ),
        )

        first_doha = self.works_by_genre["doha"][0]
        first_line = first_doha["lines"][0]
        original_block = publish_content_stage._code_block(
            "\n".join(first_doha["lines"])
        )
        self.assertIn(original_block, doha_text)
        self._assert_mutated_invalid(
            "doha",
            lambda text: text.replace(
                original_block,
                original_block.replace(first_line, "तमpered", 1),
                1,
            ),
        )
        hi_gloss_block = publish_content_stage._code_block(
            "\n".join(
                publish_content_stage._flatten_composition_lines(
                    first_doha, "hindi_gloss"
                )
            )
        )
        self.assertIn(hi_gloss_block, doha_text)
        self._assert_mutated_invalid(
            "doha",
            lambda text: text.replace(
                hi_gloss_block,
                hi_gloss_block.replace("\n```", "\nतमpered\n```", 1),
                1,
            ),
        )
        hi_translation, _ = publish_content_stage._work_translations(
            first_doha
        )
        self._assert_mutated_invalid(
            "doha",
            lambda text: text.replace(
                hi_translation, "तमpered translation", 1
            ),
        )
        self._assert_mutated_invalid(
            "doha",
            lambda text: text.replace(
                first_doha["commentary"],
                "तमpered commentary",
                1,
            ),
        )

        tampered_files = dict(self.files)
        tampered_files[EXPECTED_VOLUME_FILES["doha"]] = doha_text.replace(
            "## 📜 विषय-सूची", "935\n## 📜 विषय-सूची", 1
        )
        self._assert_stage_error(
            publish_content_stage.validate_rendered_volumes,
            self.document,
            tampered_files,
        )
        missing_files = dict(self.files)
        missing_files.pop(EXPECTED_VOLUME_FILES["doha"])
        self._assert_stage_error(
            publish_content_stage.validate_rendered_volumes,
            self.document,
            missing_files,
        )
        extra_files = dict(self.files)
        extra_files["content/kabir/Extra.md"] = "x\n"
        self._assert_stage_error(
            publish_content_stage.validate_rendered_volumes,
            self.document,
            extra_files,
        )

        self.assertEqual(
            publish_content_stage.validate_rendered_volumes(
                self.document, self.files
            ),
            {
                "shabad": {
                    "anchors": 150,
                    "toc_rows": 150,
                    "footnote_references": 1,
                    "footnote_definitions": 1,
                    "attribution_footnotes": 0,
                    "note_footnotes": 1,
                    "variant_footnotes": 0,
                },
                "salok": {
                    "anchors": 245,
                    "toc_rows": 245,
                    "footnote_references": 5,
                    "footnote_definitions": 5,
                    "attribution_footnotes": 4,
                    "note_footnotes": 1,
                    "variant_footnotes": 0,
                },
                "doha": {
                    "anchors": 84,
                    "toc_rows": 84,
                    "footnote_references": 0,
                    "footnote_definitions": 0,
                    "attribution_footnotes": 0,
                    "note_footnotes": 0,
                    "variant_footnotes": 0,
                },
                "ramaini": {
                    "anchors": 7,
                    "toc_rows": 7,
                    "footnote_references": 0,
                    "footnote_definitions": 0,
                    "attribution_footnotes": 0,
                    "note_footnotes": 0,
                    "variant_footnotes": 0,
                },
                "sakhi": {
                    "anchors": 59,
                    "toc_rows": 59,
                    "footnote_references": 314,
                    "footnote_definitions": 314,
                    "attribution_footnotes": 0,
                    "note_footnotes": 177,
                    "variant_footnotes": 137,
                },
                "pad": {
                    "anchors": 18,
                    "toc_rows": 18,
                    "footnote_references": 34,
                    "footnote_definitions": 34,
                    "attribution_footnotes": 0,
                    "note_footnotes": 30,
                    "variant_footnotes": 4,
                },
            },
        )

    def test_canonical_source_pin_and_source_tamper_rejection(self):
        self.assertEqual(
            publish_content_stage.CANONICAL_SHA256,
            "e980aeaf71e544c95304468712f06b1bc137b92225c19c1d700c22e1af702b66",
        )
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "kabir_canonical.json"
            bad.write_text(
                CANONICAL_PATH.read_text(encoding="utf-8").replace(
                    '"dataset": "kabir_canonical"',
                    '"dataset": "tampered"',
                    1,
                ),
                encoding="utf-8",
            )
            self._assert_stage_error(
                publish_content_stage.load_canonical, bad
            )
            self._assert_stage_error(
                publish_content_stage.load_canonical,
                Path(tmp) / "missing.json",
            )
            corrupt = Path(tmp) / "corrupt.json"
            corrupt.write_text("{not json", encoding="utf-8")
            self._assert_stage_error(
                publish_content_stage.load_canonical, corrupt
            )

        source_mutations = [
            lambda doc: doc["metadata"]["published_volumes"][0].__setitem__(
                "volume_title", ""
            ),
            lambda doc: doc["metadata"]["published_volumes"][0].__setitem__(
                "work_count", 149
            ),
            lambda doc: doc["metadata"]["published_volumes"][0].__setitem__(
                "volume_claim_hi", ""
            ),
            lambda doc: doc["metadata"]["scope_policy"].pop(
                "supplemental_popular"
            ),
            lambda doc: doc["works"][0].__setitem__("theme", ""),
            lambda doc: doc["works"][0].__setitem__("commentary", ""),
            lambda doc: doc["works"][0]["compositions"][0][
                "lines"
            ].__setitem__(0, ""),
            lambda doc: doc["works"][0]["compositions"][0][
                "english_gloss"
            ].pop(),
            lambda doc: doc["works"][0].__setitem__(
                "canonical_order", 99
            ),
        ]
        for mutation in source_mutations:
            bad_doc = copy.deepcopy(self.document)
            mutation(bad_doc)
            self._assert_stage_error(
                publish_content_stage.build_content_bundle, bad_doc
            )

    def test_write_check_temp_stage_and_directory_safety(self):
        with tempfile.TemporaryDirectory() as tmp:
            stage_root = Path(tmp) / "staged"
            report_path = Path(tmp) / "content_stage_report.json"
            written = publish_content_stage.write_content_stage(
                self.bundle,
                stage_root=stage_root,
                report_path=report_path,
            )
            self.assertEqual(
                set(written),
                set(self.files) | {"content_stage_report.json"},
            )
            for relative, path in written.items():
                if relative == "content_stage_report.json":
                    self.assertEqual(path, report_path)
                    self.assertEqual(
                        path.read_text(encoding="utf-8"),
                        publish_content_stage.serialize_report(
                            self.report
                        ),
                    )
                else:
                    self.assertEqual(path, stage_root / relative)
                    self.assertEqual(
                        path.read_text(encoding="utf-8"),
                        self.files[relative],
                    )
            with mock.patch.object(
                publish_content_stage,
                "build_content_bundle",
                return_value=self.bundle,
            ):
                self.assertEqual(
                    publish_content_stage.check_content_stage(
                        self.document,
                        stage_root=stage_root,
                        report_path=report_path,
                    ),
                    self.report,
                )

                target = (
                    stage_root / EXPECTED_VOLUME_FILES["doha"]
                )
                target.write_text(
                    target.read_text(encoding="utf-8") + " ",
                    encoding="utf-8",
                )
                self._assert_stage_error(
                    publish_content_stage.check_content_stage,
                    self.document,
                    stage_root=stage_root,
                    report_path=report_path,
                )
                target.write_text(
                    self.files[EXPECTED_VOLUME_FILES["doha"]],
                    encoding="utf-8",
                )
                report_path.write_text(
                    report_path.read_text(encoding="utf-8") + "\n",
                    encoding="utf-8",
                )
                self._assert_stage_error(
                    publish_content_stage.check_content_stage,
                    self.document,
                    stage_root=stage_root,
                    report_path=report_path,
                )
                report_path.write_text(
                    publish_content_stage.serialize_report(self.report),
                    encoding="utf-8",
                )
                (
                    stage_root
                    / EXPECTED_VOLUME_FILES["shabad"]
                ).unlink()
                self._assert_stage_error(
                    publish_content_stage.check_content_stage,
                    self.document,
                    stage_root=stage_root,
                    report_path=report_path,
                )

            for forbidden in (
                publish_content_stage.LIVE_ROOT,
                publish_content_stage.LIVE_CONTENT_DIR,
                ROOT,
            ):
                self._assert_stage_error(
                    publish_content_stage.write_content_stage,
                    self.bundle,
                    stage_root=forbidden,
                    report_path=Path(tmp) / "report.json",
                )

            unsafe = copy.deepcopy(self.bundle)
            unsafe["files"]["../escape.md"] = "tampered\n"
            self._assert_stage_error(
                publish_content_stage.write_content_stage,
                unsafe,
                stage_root=Path(tmp) / "other",
                report_path=Path(tmp) / "report2.json",
            )
            self.assertFalse((Path(tmp) / "escape.md").exists())

    def test_cli_module_direct_wrapper_and_usage(self):
        for command in (
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.publish_content_stage",
                "--check",
            ],
            [
                sys.executable,
                str(WRAPPER_PATH),
                "--check",
            ],
        ):
            with self.subTest(command=command):
                proc = subprocess.run(
                    command,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn(
                    "Content stage: PASS --check", proc.stdout
                )
                self.assertIn(
                    "6 volumes; 563 works; 1746 compositions; "
                    "7752 main lines; 209 notes; 141 variants; "
                    "4 attribution footnotes",
                    proc.stdout,
                )

        for command in (
            [
                sys.executable,
                str(
                    ROOT
                    / "scripts"
                    / "kabir"
                    / "canonical"
                    / "publish_content_stage.py"
                ),
                "--bogus",
            ],
            [
                sys.executable,
                "-m",
                "scripts.kabir.canonical.publish_content_stage",
                "--bogus",
            ],
        ):
            with self.subTest(command=command):
                proc = subprocess.run(
                    command,
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 2)
                self.assertIn("usage:", proc.stderr)

    def test_main_modes_with_mocks_and_failure_exit(self):
        with mock.patch.object(
            publish_content_stage,
            "build_content_bundle",
            return_value=self.bundle,
        ), mock.patch.object(
            publish_content_stage,
            "write_content_stage",
        ) as writer, mock.patch.object(
            publish_content_stage,
            "check_content_stage",
            return_value=self.report,
        ) as checker, contextlib.redirect_stdout(
            io.StringIO()
        ) as stdout, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(publish_content_stage.main([]), 0)
            writer.assert_called_once_with(self.bundle)
            self.assertIn("Content stage: PASS", stdout.getvalue())
            self.assertEqual(publish_content_stage.main(["--check"]), 0)
            checker.assert_called_once_with()

        with mock.patch.object(
            publish_content_stage,
            "check_content_stage",
            side_effect=publish_content_stage.ContentStageError(
                "forced failure"
            ),
        ), contextlib.redirect_stdout(
            io.StringIO()
        ) as stdout, contextlib.redirect_stderr(
            io.StringIO()
        ) as stderr:
            self.assertEqual(
                publish_content_stage.main(["--check"]), 1
            )
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn("FAIL (forced failure)", stderr.getvalue())

        with mock.patch.object(
            publish_content_stage,
            "build_content_bundle",
            side_effect=publish_content_stage.ContentStageError(
                "forced failure"
            ),
        ), contextlib.redirect_stdout(
            io.StringIO()
        ) as stdout, contextlib.redirect_stderr(
            io.StringIO()
        ) as stderr:
            self.assertEqual(publish_content_stage.main([]), 1)
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn("FAIL (forced failure)", stderr.getvalue())

        with contextlib.redirect_stdout(
            io.StringIO()
        ) as stdout, contextlib.redirect_stderr(
            io.StringIO()
        ) as stderr:
            self.assertEqual(
                publish_content_stage.main(["--check", "extra"]), 2
            )
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn("usage:", stderr.getvalue())

    def test_wrapper_delegates_safely_and_live_baselines_unchanged(self):
        wrapper = WRAPPER_PATH.read_text(encoding="utf-8")
        self.assertIn(
            "from scripts.kabir.canonical.publish_content_stage import main",
            wrapper,
        )
        self.assertIn("raise SystemExit(main())", wrapper)
        self.assertNotIn('content_dir = os.path.join', wrapper)
        self.assertNotIn("kabir_data.json", wrapper)

        for relative, digest in LIVE_BASELINES.items():
            path = ROOT / relative
            self.assertEqual(
                sha256_file(path), digest, relative
            )
        live_paths = {
            (ROOT / relative).resolve()
            for relative in LIVE_BASELINES
            if relative.startswith("content/")
        }
        staged_paths = {
            path.resolve() for path in STAGED_FILES.values()
        }
        self.assertFalse(live_paths & staged_paths)
        self.assertTrue(
            all(
                "data/kabir/canonical/staged/content/kabir/"
                in path.as_posix()
                for path in staged_paths
                if path != REPORT_PATH.resolve()
            )
        )


if __name__ == "__main__":
    unittest.main()
