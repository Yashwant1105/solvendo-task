"""Clean city and address values.

City short forms are expanded using the full city names found in the input
files themselves, so no list of cities is built into the program.
"""
import re

SHORT_LENGTH = 3
_DIGIT = re.compile(r"[0-9]")


def _words(text):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def _has_digit(text):
    return _DIGIT.search(text) is not None


def split_city_address(city, address):
    """Return (city, street) with misplaced values put back.

    A value containing a number is a street address; one without is a city.
    The two columns are sometimes swapped or hold the same address twice.
    """
    values = [v.strip() for v in (city, address)]
    street = next((v for v in (values[1], values[0]) if _has_digit(v)), "")
    town = next((v for v in values if v and not _has_digit(v)), "")
    if not town and "," in street:
        town = street.rsplit(",", 1)[1].strip()
    return town, street


def street_key(street):
    """Comparable form of a street address, without the trailing city."""
    return _words(street.rsplit(",", 1)[0])


def _is_short(city):
    return len(city) == SHORT_LENGTH and city.isupper()


class CityIndex:
    """Full city names seen in the data, by jurisdiction."""

    def __init__(self, rows):
        self._by_country = {}
        for row in rows:
            town, _ = split_city_address(row["city"], row["address_line"])
            if town and not _is_short(town):
                country = row["jurisdiction"].upper()
                name = _words(town)
                self._by_country.setdefault(country, set()).add(name)
                self._by_country.setdefault("", set()).add(name)

    def resolve(self, city, jurisdiction):
        """Return the set of full names a city value may stand for.

        Usually one name. An ambiguous short form ("KOL" with no country)
        gives several; a blank city gives none.
        """
        city = city.strip()
        if not city:
            return frozenset()
        if _is_short(city):
            known = (self._by_country.get(jurisdiction.upper())
                     or self._by_country.get("", set()))
            found = frozenset(n for n in known
                              if n.startswith(city.lower()))
            if found:
                return found
        return frozenset([_words(city)])
