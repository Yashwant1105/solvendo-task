"""Describe each candidate pair with numbers the scorer can weigh.

A field that is blank on either side counts as neither agreement nor conflict.
"""
from .candidates import name_similarity, trigrams

FEATURES = (
    "name_sim",          # trigram overlap of the cleaned names
    "name_equal",
    "blank_name",        # either name is blank
    "first_equal",       # same leading word
    "first_sim",         # trigram overlap of the leading words
    "token_overlap",     # share of words in common
    "truncated",         # one name is the start of the other
    "suffix_agree",
    "suffix_conflict",
    "jurisdiction_both", # both filled (and therefore equal)
    "city_agree",
    "city_conflict",
    "street_agree",
    "street_conflict",
    "date_agree",        # same day
    "year_agree",        # same year, day unknown on one side
    "date_conflict",     # different year or different day
    "gap_a",             # name_sim minus the best other candidate for this A
    "gap_b",             # name_sim minus the best other candidate for this B
    "ref_agree",         # registry reference digits equal
    "ref_conflict",      # both references filled, digits differ
)


def _overlap(x, y):
    if not x or not y:
        return 0.0
    return len(x & y) / len(x | y)


def _agree_conflict(x, y, same):
    if not x or not y:
        return 0.0, 0.0
    return (1.0, 0.0) if same(x, y) else (0.0, 1.0)


def _date(x, y):
    """Return (date_agree, year_agree, date_conflict)."""
    if not x or not y:
        return 0.0, 0.0, 0.0
    if x.year != y.year:
        return 0.0, 0.0, 1.0
    if x.month_days and y.month_days:
        return (1.0, 0.0, 0.0) if x.month_days & y.month_days else (0.0, 0.0, 1.0)
    return 0.0, 1.0, 0.0


def _truncated(x, y):
    short, long_ = sorted((x, y), key=len)
    return float(len(short) >= 4 and short != long_ and long_.startswith(short))


class _TopTwo:
    """Best and second-best similarity seen per record."""

    def __init__(self):
        self.top = {}

    def add(self, key, value):
        best = self.top.setdefault(key, (0.0, 0.0))
        if value > best[0]:
            self.top[key] = (value, best[0])
        elif value > best[1]:
            self.top[key] = (best[0], value)

    def best_other(self, key, value):
        best, second = self.top[key]
        return second if value >= best else best


def describe(pairs, a, b):
    """Return one feature list per (i, j) pair, in FEATURES order."""
    grams = {}

    def gram(text):
        if text not in grams:
            grams[text] = trigrams(text)
        return grams[text]

    sims = []
    per_a, per_b = _TopTwo(), _TopTwo()
    for i, j in pairs:
        x, y = a[i].name, b[j].name
        sim = name_similarity(gram(x), gram(y)) if x and y else 0.0
        sims.append(sim)
        per_a.add(i, sim)
        per_b.add(j, sim)

    rows = []
    for (i, j), sim in zip(pairs, sims):
        x, y = a[i], b[j]
        xw, yw = x.name.split(), y.name.split()
        named = bool(xw and yw)
        rows.append([
            sim,
            float(named and x.name == y.name),
            float(not named),
            float(named and xw[0] == yw[0]),
            name_similarity(gram(xw[0]), gram(yw[0])) if named else 0.0,
            _overlap(set(xw), set(yw)),
            _truncated(x.name, y.name) if named else 0.0,
            *_agree_conflict(x.suffix, y.suffix, str.__eq__),
            float(bool(x.jurisdiction and y.jurisdiction)),
            *_agree_conflict(x.cities, y.cities, lambda p, q: bool(p & q)),
            *_agree_conflict(x.street, y.street, str.__eq__),
            *_date(x.date, y.date),
            sim - per_a.best_other(i, sim),
            sim - per_b.best_other(j, sim),
            *_agree_conflict(x.ref, y.ref, str.__eq__),
        ])
    return rows
