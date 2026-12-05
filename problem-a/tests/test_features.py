import unittest

from reconciler.clean import Company
from reconciler.dates import parse_date
from reconciler.features import FEATURES, describe


def company(name="", suffix="", jur="", cities=(), street="", date=""):
    return Company("X", name, suffix, jur, frozenset(cities), street,
                   parse_date(date))


def features(x, y):
    return dict(zip(FEATURES, describe([(0, 0)], [x], [y])[0]))


class Describe(unittest.TestCase):
    def test_identical_records(self):
        rec = company("acme steel", "ltd", "GB", {"leeds"}, "4 works", "1990-02-03")
        f = features(rec, rec)
        for name in ("name_sim", "name_equal", "first_equal", "first_sim",
                     "token_overlap", "suffix_agree", "jurisdiction_both",
                     "city_agree", "street_agree", "date_agree"):
            self.assertEqual(f[name], 1.0, name)
        for name in ("blank_name", "truncated", "suffix_conflict", "city_conflict",
                     "street_conflict", "year_agree", "date_conflict"):
            self.assertEqual(f[name], 0.0, name)

    def test_conflicts(self):
        f = features(company("acme", "ltd", "", {"leeds"}, "4 works", "1990"),
                     company("zeta", "plc", "", {"york"}, "5 works", "1991"))
        for name in ("suffix_conflict", "city_conflict", "street_conflict",
                     "date_conflict"):
            self.assertEqual(f[name], 1.0, name)
        self.assertEqual(f["first_equal"], 0.0)

    def test_blank_fields_are_neutral(self):
        f = features(company("acme"), company("acme steel", "ltd", "GB", {"leeds"},
                                              "4 works", "1990"))
        for name in ("suffix_agree", "suffix_conflict", "jurisdiction_both",
                     "city_agree", "city_conflict", "street_agree",
                     "street_conflict", "date_agree", "year_agree", "date_conflict"):
            self.assertEqual(f[name], 0.0, name)
        self.assertEqual(f["truncated"], 1.0)

    def test_dates(self):
        same_day = features(company(date="03/02/1965"), company(date="1965-03-02"))
        year_only = features(company(date="1965"), company(date="1965-03-02"))
        other_day = features(company(date="1965-04-02"), company(date="1965-03-02"))
        self.assertEqual(same_day["date_agree"], 1.0)
        self.assertEqual(year_only["year_agree"], 1.0)
        self.assertEqual(other_day["date_conflict"], 1.0)

    def test_registry_refs(self):
        x = company("acme")._replace(ref="52779532")
        same = features(x, company("zeta")._replace(ref="52779532"))
        other = features(x, company("acme")._replace(ref="11111111"))
        blank = features(x, company("acme"))
        self.assertEqual((same["ref_agree"], same["ref_conflict"]), (1.0, 0.0))
        self.assertEqual((other["ref_agree"], other["ref_conflict"]), (0.0, 1.0))
        self.assertEqual((blank["ref_agree"], blank["ref_conflict"]), (0.0, 0.0))

    def test_blank_names(self):
        f = features(company(""), company("acme"))
        self.assertEqual((f["blank_name"], f["name_sim"], f["first_equal"]),
                         (1.0, 0.0, 0.0))

    def test_gap_compares_with_other_candidates(self):
        a = [company("acme steel works")]
        b = [company("acme steel works"), company("acme steel"), company("zeta")]
        rows = describe([(0, 0), (0, 1), (0, 2)], a, b)
        gap = FEATURES.index("gap_a")
        self.assertGreater(rows[0][gap], 0)
        self.assertLess(rows[1][gap], 0)
        self.assertEqual(describe([(0, 0)], a, b)[0][gap], 1.0)

    def test_zero_similarity_candidates(self):
        rows = describe([(0, 0), (0, 1)], [company("")], [company("x"), company("")])
        self.assertEqual([r[FEATURES.index("gap_a")] for r in rows], [0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
