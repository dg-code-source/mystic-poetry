# -*- coding: utf-8 -*-
"""Reflow authentic Ravidas translations to match original verse line counts."""

import re


CLAUSE_BREAK_RE = re.compile(r"(?<=[।.!?;,—:])\s+")


def split_lines(text):
    if not text:
        return []
    return [line.strip() for line in re.split(r"\n+", str(text).replace("\r", "")) if line.strip()]


def _split_atoms(text):
    normalized = re.sub(r"\s+", " ", str(text)).strip()
    return [part.strip() for part in CLAUSE_BREAK_RE.split(normalized) if part.strip()]


def _split_longest_atom(atoms):
    index = max(range(len(atoms)), key=lambda i: len(atoms[i]))
    atom = atoms[index]
    words = atom.split()
    if len(words) < 2:
        return False
    mid = len(words) // 2
    atoms[index:index + 1] = [" ".join(words[:mid]), " ".join(words[mid:])]
    return True


def _group_atoms(atoms, target_count):
    count = len(atoms)
    prefix = [0]
    for atom in atoms:
        prefix.append(prefix[-1] + len(atom) + 1)
    total = prefix[-1]
    target_len = total / target_count
    inf = float("inf")
    dp = [[inf] * (count + 1) for _ in range(target_count + 1)]
    prev = [[-1] * (count + 1) for _ in range(target_count + 1)]
    dp[0][0] = 0
    for groups in range(1, target_count + 1):
        for end in range(groups, count + 1):
            for start in range(groups - 1, end):
                if dp[groups - 1][start] == inf:
                    continue
                length = prefix[end] - prefix[start] - 1
                cost = dp[groups - 1][start] + (length - target_len) ** 2
                if cost < dp[groups][end]:
                    dp[groups][end] = cost
                    prev[groups][end] = start
    if dp[target_count][count] == inf:
        return None
    ranges = []
    end = count
    for groups in range(target_count, 0, -1):
        start = prev[groups][end]
        ranges.append((start, end))
        end = start
    ranges.reverse()
    return [" ".join(atoms[start:end]) for start, end in ranges]


def align_translation(text, line_count, allow_paired=True):
    if not text or line_count <= 0:
        return str(text or "").strip()
    lines = split_lines(text)
    if len(lines) == line_count:
        return "\n".join(lines)
    if allow_paired and len(lines) == line_count * 2:
        return "\n".join(lines)
    atoms = _split_atoms(text)
    if not atoms:
        return str(text).strip()
    while len(atoms) < line_count:
        if not _split_longest_atom(atoms):
            raise ValueError(
                f"Cannot align translation to {line_count} non-empty lines"
            )
    grouped = _group_atoms(atoms, line_count)
    if grouped is None:
        raise ValueError(f"Unable to group translation into {line_count} lines")
    return "\n".join(grouped)
