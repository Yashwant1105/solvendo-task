import unittest

from reconciler.clean import clean_registers
from reconciler.places import CityIndex, split_city_address, street_key
from reconciler.records import COLUMNS


def row(record_id="A0", **values):
    out = {c: "" for c in COLUMNS}
    out.update(record_id=record_id, **values)
    return out


class SplitCityAddress(unittest.TestCase):
    def check(self, city, address, expected):
        self.assertEqual(split_city_address(city, address), expected)

    def test_normal_swapped_and_duplicated(self):
        both = ("Osaka", "34 Compound, Osaka")
        self.check("Osaka", "34 Compound, Osaka", both)
        self.check("34 Compound, Osaka", "Osaka", both)
        self.check("34 Compound, Osaka", "34 Compound, Osaka", both)
        self.check("34 Compound, Osaka", "", both)

    def test_short_city_is_kept_over_the_address_tail(self):
        self.check("SIN", "17 Works, Singapore", ("SIN", "17 Works, Singapore"))

    def test_blanks(self):
        self.check("", "", ("", ""))
        self.check("", "Pune", ("Pune", ""))

    def test_street_key_ignores_city_and_punctuation(self):
        self.assertEqual(street_key("34  Compound, Osaka"), "34 compound")


class CityShortForms(unittest.TestCase):
    def setUp(self):
        pairs = [("DE", "Koln"), ("IN", "Kolkata"), ("FR", "Nantes"),
                 ("BR", "Sao Paulo"), ("US", "New York")]
        self.index = CityIndex([row(jurisdiction=j, city=c) for j, c in pairs])

    def resolve(self, city, country):
        return set(self.index.resolve(city, country))

    def test_country_decides(self):
        self.assertEqual(self.resolve("KOL", "DE"), {"koln"})
        self.assertEqual(self.resolve("KOL", "IN"), {"kolkata"})
        self.assertEqual(self.resolve("KOL", ""), {"koln", "kolkata"})

    def test_nan_and_multiword(self):
        self.assertEqual(self.resolve("NAN", "FR"), {"nantes"})
        self.assertEqual(self.resolve("SAO", "BR"), {"sao paulo"})
        self.assertEqual(self.resolve("NEW", "US"), {"new york"})

    def test_unknown_and_blank(self):
        self.assertEqual(self.resolve("XYZ", "DE"), {"xyz"})
        self.assertEqual(self.resolve("", "DE"), set())


class CleanRegisters(unittest.TestCase):
    def test_city_names_are_learned_from_both_files(self):
        a = [row("A0", name="Acme Ltd", jurisdiction="gb", city="LEE",
                 incorporated="1999", registry_ref="A1")]
        b = [row("B0", jurisdiction="GB", city="Leeds")]
        clean_a, clean_b = clean_registers(a, b)
        self.assertEqual(clean_a[0].cities, clean_b[0].cities)
        self.assertEqual((clean_a[0].name, clean_a[0].suffix,
                          clean_a[0].jurisdiction), ("acme", "ltd", "GB"))
        self.assertIsNone(clean_b[0].date)


if __name__ == "__main__":
    unittest.main()
