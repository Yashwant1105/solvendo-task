import unittest

from reconciler.candidates import find_candidates
from reconciler.clean import Company


def company(name, jurisdiction=""):
    return Company("X", name, "", jurisdiction, frozenset(), "", None)


class FindCandidates(unittest.TestCase):
    def test_same_name_with_compatible_jurisdiction(self):
        a = [company("acme", "GB"), company("acme", ""), company("zeta", "GB")]
        b = [company("acme", "GB"), company("acme", "FR"), company("acme", ""),
             company("zeta", "GB")]
        found = find_candidates(a, b)
        self.assertEqual(sorted(found), [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2),
                                         (2, 3)])
        self.assertEqual(found[(0, 0)], {"name"})

    def test_blank_names_never_match_by_name(self):
        self.assertEqual(find_candidates([company("")], [company("")]), {})

    def test_routes_are_recorded(self):
        routes = {"one": lambda c: ["k"], "two": lambda c: ["k"]}
        found = find_candidates([company("a")], [company("b")], routes)
        self.assertEqual(found, {(0, 0): {"one", "two"}})


if __name__ == "__main__":
    unittest.main()
