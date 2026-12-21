# -*- coding: utf-8 -*-
import math
import re


HI_STOP = set(
    "की के का में से तो है हैं और को ने ना नहीं यह वह जो जब फिर पर भी ही कर करने "
    "वाला वाली वाले एक इस उस तक या कि".split()
)
EN_STOP = set(
    "the a an and or of to in on at by for with from as is are was were be been "
    "being that this these those it its he she they them his her their our your "
    "my me i we you not no nor but yet so then than into upon within across "
    "through over under about above below after before while when where who whom "
    "which what how why do done have has had will shall can could may might must".split()
)
PUNCT = set(",;:!?।.—")


def en_stem(word):
    for suffix in ("ingly", "edly", "ing", "ed", "ies", "es", "s"):
        if len(word) <= len(suffix) + 2 or not word.endswith(suffix):
            continue
        if suffix == "ies":
            return word[:-3] + "y"
        if suffix in ("ing", "edly"):
            base = word[: -len(suffix)]
            if len(base) >= 3 and base[-1] == base[-2]:
                base = base[:-1]
            return base
        if suffix == "ed":
            base = word[:-2]
            if len(base) >= 3 and base[-1] == base[-2]:
                base = base[:-1]
            return base
        if suffix == "es":
            return word[:-2]
        if suffix == "s":
            return word[:-1]
        if suffix == "ingly":
            return word[:-5]
    return word


def words(text, lang):
    if lang == "hi":
        return [
            token
            for token in re.findall(r"[\u0900-\u097F]+", str(text))
            if token not in HI_STOP and len(token) > 1
        ]
    return [
        en_stem(token)
        for token in re.findall(r"[A-Za-z]+", str(text).lower())
        if token not in EN_STOP and len(token) > 1
    ]


def normalize_lines(lines):
    out = []
    for line in lines or []:
        if isinstance(line, str):
            parts = line.split("\n")
        else:
            parts = [str(line)]
        out.extend(part.strip() for part in parts if part.strip())
    return out


def token_norm(token, lang):
    if lang == "hi":
        match = re.findall(r"[\u0900-\u097F]+", token)
        return match[0] if match else ""
    match = re.findall(r"[A-Za-z]+", token.lower())
    return en_stem(match[0]) if match else ""


def make_refs(original, glosses, lang):
    if len(glosses) < len(original):
        glosses = list(glosses) + [""] * (len(original) - len(glosses))
    refs = []
    df = {}
    for orig, gloss in zip(original, glosses):
        ws = set(words(f"{orig} {gloss}", lang))
        refs.append(ws)
        for word in ws:
            df[word] = df.get(word, 0) + 1
    n = len(original)
    idf = {
        word: math.log((n + 1) / (freq + 0.5)) + 0.1
        for word, freq in df.items()
    }
    return refs, idf


def align_word(original, trans, glosses, lang):
    n = len(original)
    tokens = []
    line_ends = set()
    for li, line in enumerate(trans):
        parts = line.split()
        tokens.extend(parts)
        if li < len(trans) - 1:
            line_ends.add(len(tokens) - 1)
    total = len(tokens)
    if total < n:
        raise ValueError(f"translation token count {total} is smaller than line count {n}")

    norms = [token_norm(token, lang) for token in tokens]
    good_break = []
    for i, token in enumerate(tokens):
        raw = token.rstrip("\"'”’)]")
        good_break.append(i in line_ends or bool(raw and raw[-1] in PUNCT))

    refs, idf = make_refs(original, glosses, lang)
    orig_lens = [max(1, len(line.strip())) for line in original]
    total_orig = sum(orig_lens)
    token_lens = [len(token) for token in tokens]
    total_tok = sum(token_lens)
    pref = [0]
    for length in token_lens:
        pref.append(pref[-1] + length)

    inf = 1e18
    dp = [[inf] * (total + 1) for _ in range(n + 1)]
    back = [[None] * (total + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for k in range(1, n + 1):
        exp_len = orig_lens[k - 1] / total_orig * total_tok
        ref = refs[k - 1]
        for j in range(k, total + 1):
            if k == n and j != total:
                continue
            if j > total - (n - k):
                continue
            boundary_pen = 0.0 if j == total else (0.0 if good_break[j - 1] else 0.35)
            seen = set()
            for i in range(j - 1, k - 2, -1):
                word = norms[i]
                if word and word in ref:
                    seen.add(word)
                if dp[k - 1][i] >= inf:
                    continue
                seg_len = pref[j] - pref[i]
                ratio = seg_len / exp_len if exp_len else 0.0
                dev = math.log(max(ratio, 0.05)) ** 2 if ratio > 0 else 25.0
                overlap = sum(idf[word] for word in seen)
                cost = dp[k - 1][i] + 0.9 * dev + boundary_pen - 0.55 * overlap
                if cost < dp[k][j]:
                    dp[k][j] = cost
                    back[k][j] = i
    if dp[n][total] >= inf:
        raise ValueError("no line-alignment path")
    bounds = []
    j = total
    for k in range(n, 0, -1):
        i = back[k][j]
        bounds.append((i, j))
        j = i
    bounds.reverse()
    return [" ".join(tokens[i:j]).strip() for i, j in bounds], bounds


def align_lines(original, trans, glosses, lang):
    n = len(original)
    m = len(trans)
    line_words = [set(words(line, lang)) for line in trans]
    line_lens = [max(1, len(line)) for line in trans]
    refs, idf = make_refs(original, glosses, lang)
    orig_lens = [max(1, len(line.strip())) for line in original]
    total_orig = sum(orig_lens)
    total_line = sum(line_lens)
    pref = [0]
    for length in line_lens:
        pref.append(pref[-1] + length)

    inf = 1e18
    dp = [[inf] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for k in range(1, n + 1):
        exp_len = orig_lens[k - 1] / total_orig * total_line
        ref = refs[k - 1]
        for j in range(k, m + 1):
            if k == n and j != m:
                continue
            if j > m - (n - k):
                continue
            seen = set()
            for i in range(j - 1, k - 2, -1):
                seen.update(line_words[i])
                if dp[k - 1][i] >= inf:
                    continue
                seg_len = pref[j] - pref[i]
                ratio = seg_len / exp_len if exp_len else 0.0
                dev = math.log(max(ratio, 0.05)) ** 2 if ratio > 0 else 25.0
                overlap = sum(idf[word] for word in seen if word in ref)
                cost = dp[k - 1][i] + 0.9 * dev - 0.55 * overlap
                if cost < dp[k][j]:
                    dp[k][j] = cost
                    back[k][j] = i
    if dp[n][m] >= inf:
        raise ValueError("no line-group path")
    bounds = []
    j = m
    for k in range(n, 0, -1):
        i = back[k][j]
        bounds.append((i, j))
        j = i
    bounds.reverse()
    return [" ".join(trans[i:j]).strip() for i, j in bounds], bounds


def valid_bounds(bounds, line_count, n):
    if not bounds or len(bounds) != n:
        return False
    expected = 0
    for start, end in bounds:
        if start != expected or end <= start:
            return False
        expected = end
    return expected == line_count


def align_translation(original, translation, glosses, lang, reference_bounds=None):
    original = normalize_lines(original)
    trans = normalize_lines(translation)
    n = len(original)
    if len(trans) == n:
        return trans, [(i, i + 1) for i in range(n)]
    if len(trans) > n and reference_bounds and valid_bounds(reference_bounds, len(trans), n):
        bounds = reference_bounds
        return [" ".join(trans[i:j]).strip() for i, j in bounds], bounds
    if len(trans) > n:
        return align_lines(original, trans, glosses, lang)
    return align_word(original, trans, glosses, lang)
