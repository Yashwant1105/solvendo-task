import unittest

from reconciler.dates import Date, parse_date


def full(year, *readings):
    return Date(year, frozenset(readings))


class ParseDate(unittest.TestCase):
    def test_formats_agree(self):
        for text in ("1960-08-25", "25/08/1960", "08/25/1960", "25 Aug 1960"):
            self.assertEqual(parse_date(text), full(1960, (8, 25)), text)
        self.assertEqual(parse_date("2 Nov 1973"), full(1973, (11, 2)))

    def test_ambiguous_slash_keeps_both_readings(self):
        self.assertEqual(parse_date("03/02/1965"), full(1965, (2, 3), (3, 2)))
        self.assertEqual(parse_date("05/05/1965"), full(1965, (5, 5)))

    def test_year_only(self):
        self.assertEqual(parse_date("1957"), full(1957))

    def test_missing_and_invalid(self):
        for text in ("", "-", "N/A", "31/02/2000", "31/02/1990", "0000-00-00",
                     "13/13/2000", "5 Foo 1990"):
            self.assertIsNone(parse_date(text), text)


if __name__ == "__main__":
    unittest.main()
