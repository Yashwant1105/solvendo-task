import unittest

from reconciler.vocab import build_corrections, correct


class Corrections(unittest.TestCase):
    def setUp(self):
        names = (["acme solutions"] * 30 + ["acme solutinos", "zeta castingsb"]
                 + ["zeta castings"] * 25 + ["kalind steel"] * 40
                 + ["kalnd steel"] * 30 + ["co ab"] * 50 + ["co aab"])
        self.fix = build_corrections(names)

    def test_rare_typo_becomes_common_word(self):
        self.assertEqual(correct("acme solutinos", self.fix), "acme solutions")
        self.assertEqual(correct("zeta castingsb", self.fix), "zeta castings")

    def test_two_common_words_are_not_merged(self):
        self.assertNotIn("kalnd", self.fix)
        self.assertNotIn("kalind", self.fix)

    def test_short_words_are_left_alone(self):
        self.assertNotIn("aab", self.fix)

    def test_common_words_are_unchanged(self):
        self.assertEqual(correct("acme solutions", self.fix), "acme solutions")


if __name__ == "__main__":
    unittest.main()
