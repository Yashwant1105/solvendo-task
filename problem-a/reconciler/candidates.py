"""Shortlist B records worth scoring against each A record.

Each route maps a record to zero or more keys. Two records become candidates
when they share a key under a route and their jurisdictions do not conflict.
A route with a limit keeps, per A record, only the B records whose names are
closest (character trigram overlap).
"""
from typing import Callable, NamedTuple, Optional


class Route(NamedTuple):
    keys: Callable
    limit: Optional[int] = None


def name_keys(company):
    return [company.name] if company.name else []


def squashed_keys(company):
    """Name with spaces removed, for words split or joined in the wrong place."""
    return [company.name.replace(" ", "")] if company.name else []


def first_word_keys(company):
    """The leading (usually coined) word, for truncated or reworded names."""
    return company.name.split()[:1]


def street_keys(company):
    """Street address in each possible city, for renamed or nameless records."""
    if not company.street:
        return []
    return [(company.street, city) for city in company.cities] or [company.street]


def date_keys(company):
    """Each reading of a full incorporation date (a year alone is too common)."""
    if not company.date:
        return []
    return [(company.date.year, md) for md in company.date.month_days]


def ref_keys(company):
    """Registry reference digits, shared by both registers' copies of a record."""
    return [company.ref] if company.ref else []


ROUTES = {
    "name": Route(name_keys),
    "squashed": Route(squashed_keys),
    "first_word": Route(first_word_keys, limit=3),
    "street": Route(street_keys),
    "date": Route(date_keys),
    "ref": Route(ref_keys),
}


def trigrams(text):
    text = f" {text} "
    return frozenset(text[k:k + 3] for k in range(len(text) - 2))


def name_similarity(x, y):
    """Jaccard overlap of two trigram sets; 0 when either is empty."""
    if not x or not y:
        return 0.0
    shared = len(x & y)
    return shared / (len(x) + len(y) - shared)


def _index(records, key_fn):
    index = {}
    for j, rec in enumerate(records):
        for key in key_fn(rec):
            index.setdefault((rec.jurisdiction, key), []).append(j)
    return index


def _closest(i_name, js, b, limit, grams):
    def gram(name):
        if name not in grams:
            grams[name] = trigrams(name)
        return grams[name]
    mine = gram(i_name)
    ranked = sorted(js, key=lambda j: (-name_similarity(mine, gram(b[j].name)), j))
    return ranked[:limit]


def find_candidates(a, b, routes=None):
    """Return {(i, j): set of route names} for index pairs into a and b.

    A blank jurisdiction is compatible with any; two filled ones must match.
    """
    routes = ROUTES if routes is None else routes
    jurisdictions = sorted({rec.jurisdiction for rec in b})
    grams = {}
    found = {}
    for route_name, route in routes.items():
        if callable(route):
            route = Route(route)
        index = _index(b, route.keys)
        for i, rec in enumerate(a):
            keys = route.keys(rec)
            if not keys:
                continue
            look_in = (rec.jurisdiction, "") if rec.jurisdiction else jurisdictions
            js = {j for key in keys for jur in look_in
                  for j in index.get((jur, key), ())}
            if route.limit is not None and len(js) > route.limit:
                js = _closest(rec.name, js, b, route.limit, grams)
            for j in js:
                found.setdefault((i, j), set()).add(route_name)
    return found
