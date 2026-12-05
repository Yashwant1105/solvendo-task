import unittest

from reconciler.candidates import Route, find_candidates
from reconciler.clean import Company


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


if __name__ == "__main__":
    unittest.main()
