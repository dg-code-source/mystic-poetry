# -*- coding: utf-8 -*-
"""Repair Bulleh Shah Kafian translation line alignment at the source layer."""

import glob
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from align_bulleh_translations import align_translation, normalize_lines

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KAFIAN_DIR = os.path.join(BASE_DIR, "data", "bulleh_shah", "kafian")


def repair_stanza(stanza, schema):
    if schema == "annotated":
        lines = stanza.get("lines", [])
        original = [line["original"] for line in lines]
        hi_gloss = [line.get("hindi_gloss", "") for line in lines]
        en_gloss = [line.get("english_gloss", "") for line in lines]
        hi_source = stanza.get("poetic_hindi")
        en_source = stanza.get("poetic_english")
        if hi_source is None:
            hi_source = [stanza.get("hindi_meaning", "")]
        if en_source is None:
            en_source = [stanza.get("english_meaning", "")]
    else:
        original = stanza.get("original", [])
        hi_gloss = stanza.get("hindi_gloss", [])
        en_gloss = stanza.get("english_gloss", [])
        if isinstance(hi_gloss, str):
            hi_gloss = hi_gloss.split("\n")
        if isinstance(en_gloss, str):
            en_gloss = en_gloss.split("\n")
        hi_source = stanza.get("poetic_hindi", [])
        en_source = stanza.get("poetic_english", [])

    original = normalize_lines(original)
    hi_lines = normalize_lines(hi_source)
    en_lines = normalize_lines(en_source)
    n = len(original)

    hi_out, hi_bounds = align_translation(original, hi_lines, hi_gloss, "hi")
    reference = None
    if len(en_lines) == len(hi_lines) and len(hi_lines) > n:
        reference = hi_bounds
    en_out, _ = align_translation(original, en_lines, en_gloss, "en", reference)

    if len(hi_out) != n or len(en_out) != n:
        raise ValueError(
            f"alignment produced {len(hi_out)}/{len(en_out)} lines for {n} originals"
        )
    if any(not line.strip() for line in hi_out + en_out):
        raise ValueError("alignment produced an empty line")

    had_fields = (
        isinstance(stanza.get("poetic_hindi"), list)
        and isinstance(stanza.get("poetic_english"), list)
    )
    stanza["poetic_hindi"] = hi_out
    stanza["poetic_english"] = en_out
    return not had_fields or hi_out != hi_lines or en_out != en_lines


def main():
    files = sorted(glob.glob(os.path.join(KAFIAN_DIR, "kafi_*.json")))
    repaired_stanzas = 0
    repaired_works = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            work = json.load(handle)

        schema = "annotated" if "annotated_stanzas" in work else "stanzas"
        stanzas = work.get("annotated_stanzas" if schema == "annotated" else "stanzas", [])
        work_changed = False
        for stanza in stanzas:
            if repair_stanza(stanza, schema):
                repaired_stanzas += 1
                work_changed = True

        if work_changed:
            with open(path, "w", encoding="utf-8") as handle:
                json.dump(work, handle, ensure_ascii=False, indent=2)
            repaired_works += 1

    print(
        f"Aligned Bulleh Kafian translations: {repaired_stanzas} stanzas "
        f"across {repaired_works} works ({len(files)} files checked)"
    )


if __name__ == "__main__":
    main()
