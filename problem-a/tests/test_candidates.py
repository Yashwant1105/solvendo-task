import unittest

from reconciler.candidates import (ROUTES, Route, date_keys, find_candidates, ref_keys,
                                   street_keys)
from reconciler.dates import parse_date
from reconciler.clean import Company, ref_digits


def company(name, jurisdiction=""):
    return Company("X", name, "", jurisdiction, frozenset(), "", None)


class FindCandidates(unittest.TestCase):
    def test_same_name_with_compatible_jurisdiction(self):
        a = [company("acme", "GB"), company("acme", ""), company("zeta", "GB")]
        b = [company("acme", "GB"), company("acme", "FR"), company("acme", ""),
             company("zeta", "GB")]
        found = find_candidates(a, b, {"name": Route(lambda c: [c.name])})
        self.assertEqual(sorted(found), [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2),
                                         (2, 3)])
        self.assertEqual(found[(0, 0)], {"name"})

    def test_blank_names_never_match_by_name(self):
        self.assertEqual(find_candidates([company("")], [company("")]), {})

    def test_routes_are_recorded(self):
        routes = {"one": lambda c: ["k"], "two": lambda c: ["k"]}
        found = find_candidates([company("a")], [company("b")], routes)
        self.assertEqual(found, {(0, 0): {"one", "two"}})


    def test_limited_route_keeps_the_closest_names(self):
        a = [company("acme steel works", "GB")]
        b = [company("acme glass", "GB"), company("acme steel work", "GB"),
             company("acme steel", "GB"), company("acme steel works", "FR")]
        first = {"first": Route(lambda c: c.name.split()[:1], limit=2)}
        self.assertEqual(sorted(find_candidates(a, b, first)), [(0, 1), (0, 2)])


class OtherKeys(unittest.TestCase):
    def test_street_key_per_city(self):
        c = company("x")._replace(street="34 compound", cities=frozenset({"osaka"}))
        self.assertEqual(street_keys(c), [("34 compound", "osaka")])
        self.assertEqual(street_keys(company("x")), [])

    def test_date_keys_need_month_and_day(self):
        both = company("x")._replace(date=parse_date("03/02/1965"))
        self.assertEqual(sorted(date_keys(both)), [(1965, (2, 3)), (1965, (3, 2))])
        self.assertEqual(date_keys(company("x")._replace(date=parse_date("1965"))), [])

    def test_ref_keys_link_registers_by_digits(self):
        a = [company("acme", "SG")._replace(ref=ref_digits("A52779532"))]
        b = [company("zeta", "SG")._replace(ref=ref_digits("B52779532")),
             company("acme", "SG")._replace(ref=ref_digits("B11111111")),
             company("zeta", "SG")]
        self.assertEqual(ref_keys(b[2]), [])
        self.assertEqual(sorted(find_candidates(a, b, {"ref": ROUTES["ref"]})), [(0, 0)])

    def test_repeated_ref_keys_pair_every_copy(self):
        a = [company("acme", "SG")._replace(ref="52779532"),
             company("acme", "SG")._replace(ref="52779532")]
        b = [company("zeta", "SG")._replace(ref="52779532"),
             company("zeta", "")._replace(ref="52779532"),
             company("zeta", "GB")._replace(ref="52779532")]
        found = find_candidates(a, b, {"ref": ROUTES["ref"]})
        self.assertEqual(sorted(found), [(0, 0), (0, 1), (1, 0), (1, 1)])

    def test_ref_digits_ascii_only(self):
        self.assertEqual(ref_digits("A0052779532"), "0052779532")
        self.assertEqual(ref_digits("B 1234-5678"), "12345678")
        arabic_indic = "".join(map(chr, (0x661, 0x662, 0x663)))
        self.assertEqual(ref_digits("A" + arabic_indic), "")
        self.assertEqual(ref_digits(""), "")


if __name__ == "__main__":
    unittest.main()
