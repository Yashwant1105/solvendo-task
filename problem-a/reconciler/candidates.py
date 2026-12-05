"""Shortlist B records worth scoring against each A record.

Each route maps a record to zero or more keys. Two records become candidates
when they share a key under any route and their jurisdictions do not conflict.
"""


def name_keys(company):
    return [company.name] if company.name else []


ROUTES = {
    "name": name_keys,
}


def _index(records, key_fn):
    index = {}
    for j, rec in enumerate(records):
        for key in key_fn(rec):
            index.setdefault((rec.jurisdiction, key), []).append(j)
    return index


def find_candidates(a, b, routes=None):
    """Return {(i, j): set of route names} for index pairs into a and b.

    A blank jurisdiction is compatible with any; two filled ones must match.
    """
    routes = ROUTES if routes is None else routes
    jurisdictions = sorted({rec.jurisdiction for rec in b})
    found = {}
    for route, key_fn in routes.items():
        index = _index(b, key_fn)
        for i, rec in enumerate(a):
            keys = key_fn(rec)
            if not keys:
                continue
            look_in = (rec.jurisdiction, "") if rec.jurisdiction else jurisdictions
            for key in keys:
                for jur in look_in:
                    for j in index.get((jur, key), ()):
                        found.setdefault((i, j), set()).add(route)
    return found
