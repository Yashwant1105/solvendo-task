"""Normalise company names and separate the legal suffix."""
import functools
import re

# canonical suffix -> spellings, written without dots or commas
SUFFIXES = {
    "pvtltd": ("private limited", "pvt limited", "private ltd", "pvt ltd",
               "p limited", "p ltd"),
    "pteltd": ("pte limited", "pte ltd", "pet limited", "pet ltd"),
    "coltd": ("co limited", "co ltd"),
    "kk": ("kabushiki kaisha", "kk"),
    "ag": ("aktiengesellschaft", "ag"),
    "inc": ("incorporated", "inc"),
    "corp": ("corporation", "corp"),
    "ltd": ("limited", "ltd"),
    "ltda": ("ltda",),
    "sarl": ("sarl",),
    "gmbh": ("gmbh",),
    "llc": ("llc",),
    "plc": ("plc",),
    "fze": ("fze",),
    "sa": ("sa",),
    "bv": ("bv",),
    "nv": ("nv",),
}

ABBREVIATIONS = {
    "bros": "brothers",
    "chem": "chemicals",
    "elec": "electronics",
    "engg": "engineering",
    "ent": "enterprises",
    "inds": "industries",
    "infra": "infrastructure",
    "intl": "international",
    "pharma": "pharmaceuticals",
    "tech": "technologies",
}

# Long suffix words in which a single typo is safe to repair.
_REPAIRABLE = ("aktiengesellschaft", "incorporated", "corporation", "kabushiki",
               "limited", "private", "kaisha")

# Suffixes distinctive enough to split off even when glued to the previous word.
_GLUABLE = ("pteltd", "ltda", "ltd", "sarl", "gmbh", "llc", "plc", "fze")


def _spaced(spelling):
    """Regex for a spelling that tolerates stray or shifted spaces."""
    return " ?".join(re.escape(ch) for ch in spelling.replace(" ", ""))


_PATTERNS = sorted(
    ((len(s.replace(" ", "")), canon, re.compile(_spaced(s) + r"$"))
     for canon, spellings in SUFFIXES.items() for s in spellings),
    key=lambda p: -p[0],
)


def _within_one_edit(a, b):
    """True if a equals b after at most one insert, delete, swap or replace."""
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    if len(a) == len(b):
        swapped = a[i:i + 2] == b[i:i + 2][::-1] and a[i + 2:] == b[i + 2:]
        return a[i + 1:] == b[i + 1:] or swapped
    short, long_ = sorted((a, b), key=len)
    return short[i:] == long_[i + 1:]


@functools.lru_cache(maxsize=None)
def _repair(token):
    if len(token) < 6:
        return token
    for word in _REPAIRABLE:
        if _within_one_edit(token, word):
            return word
    return token


def _tokens(name):
    text = name.lower().replace("&", " and ")
    text = re.sub(r"\bo\s*/\s*s\b", " overseas ", text)
    text = text.replace(".", "")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return text.split()


def split_suffix(text):
    """Split cleaned text into (core, canonical suffix or "")."""
    for _, canon, pattern in _PATTERNS:
        match = pattern.search(text)
        if not match:
            continue
        start = match.start()
        at_boundary = start == 0 or text[start - 1] == " "
        if at_boundary or canon in _GLUABLE:
            return text[:start].strip(), canon
    return text, ""


def normalise_name(name):
    """Return (core, suffix) for a raw company name.

    "RELIANCE INDS. LTD." and "Reliance Industries Limited" both give
    ("reliance industries", "ltd").
    """
    text = " ".join(_repair(t) for t in _tokens(name))
    core, suffix = split_suffix(text)
    core = " ".join(ABBREVIATIONS.get(t, t) for t in core.split())
    return core, suffix
