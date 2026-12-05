"""Turn raw register rows into cleaned records."""
from typing import FrozenSet, NamedTuple, Optional

from .dates import Date, parse_date
from .names import normalise_name
from .vocab import build_corrections, correct
from .places import CityIndex, split_city_address, street_key


class Company(NamedTuple):
    record_id: str
    name: str                # core name without the legal suffix, typos corrected
    suffix: str
    jurisdiction: str
    cities: FrozenSet[str]
    street: str
    date: Optional[Date]
    ref: str = ""            # registry_ref digits; the A/B prefix differs by register


def ref_digits(raw):
    """ASCII digits of a registry reference, e.g. "A52779532" -> "52779532"."""
    return "".join(ch for ch in raw if "0" <= ch <= "9")


def _clean_row(row, city_index, corrections):
    name, suffix = normalise_name(row["name"])
    name = correct(name, corrections)
    jurisdiction = row["jurisdiction"].upper()
    city, street = split_city_address(row["city"], row["address_line"])
    return Company(row["record_id"], name, suffix, jurisdiction,
                   city_index.resolve(city, jurisdiction),
                   street_key(street), parse_date(row["incorporated"]),
                   ref_digits(row["registry_ref"]))


def clean_registers(rows_a, rows_b):
    """Clean both registers together."""
    rows = rows_a + rows_b
    city_index = CityIndex(rows)
    corrections = build_corrections(normalise_name(r["name"])[0] for r in rows)
    return ([_clean_row(r, city_index, corrections) for r in rows_a],
            [_clean_row(r, city_index, corrections) for r in rows_b])
