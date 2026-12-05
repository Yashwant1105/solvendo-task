"""Correct one-letter typos using the words that occur in the data itself.

A rare word is replaced by a much more common word one edit away, for example
"solutinos" -> "solutions" or "castingsb" -> "castings". Two words that are
both common are never merged, so distinct coined names stay distinct.
"""
from collections import Counter

from .names import within_one_edit

MIN_LENGTH = 4    # shorter words are too easy to confuse
MIN_TARGET = 20   # the replacement must be at least this common
RATIO = 5         # and at least this many times more common than the typo


def _deletions(word):
    return {word} | {word[:i] + word[i + 1:] for i in range(len(word))}


def build_corrections(names):
    """Return {typo: replacement} learned from an iterable of cleaned names."""
    counts = Counter(t for name in names for t in name.split())
    by_key = {}
    for word in counts:
        if len(word) >= MIN_LENGTH:
            for key in _deletions(word):
                by_key.setdefault(key, set()).add(word)
    corrections = {}
    for word, count in counts.items():
        if len(word) < MIN_LENGTH:
            continue
        need = max(MIN_TARGET, RATIO * count)
        best = None
        for key in _deletions(word):
            for other in by_key.get(key, ()):
                if (other != word and counts[other] >= need
                        and within_one_edit(word, other)
                        and (best is None
                             or (counts[other], best) > (counts[best], other))):
                    best = other
        if best:
            corrections[word] = best
    return corrections


def correct(name, corrections):
    return " ".join(corrections.get(t, t) for t in name.split())
