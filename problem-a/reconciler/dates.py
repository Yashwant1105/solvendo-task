"""Parse the incorporation date in any of the registers' formats."""
import datetime
import re
from typing import FrozenSet, NamedTuple, Optional, Tuple

_MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), start=1)}


class Date(NamedTuple):
    year: int
    # Every valid (month, day) reading. Empty when only the year is known.
    month_days: FrozenSet[Tuple[int, int]]


def _build(year, readings):
    valid = set()
    for month, day in readings:
        try:
            datetime.date(year, month, day)
        except ValueError:
            continue
        valid.add((month, day))
    return Date(year, frozenset(valid)) if valid else None


def parse_date(text) -> Optional[Date]:
    """Return a Date, or None for blank, placeholder or unreadable values.

    NN/NN/YYYY may be day/month or month/day; both valid readings are kept.
    """
    text = text.strip()
    if re.fullmatch(r"\d{4}", text):
        return Date(int(text), frozenset())
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", text)
    if m:
        year, month, day = map(int, m.groups())
        return _build(year, [(month, day)])
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
    if m:
        first, second, year = map(int, m.groups())
        return _build(year, [(second, first), (first, second)])
    m = re.fullmatch(r"(\d{1,2}) ([A-Za-z]{3}) (\d{4})", text)
    if m and m.group(2).lower() in _MONTHS:
        return _build(int(m.group(3)),
                      [(_MONTHS[m.group(2).lower()], int(m.group(1)))])
    return None
