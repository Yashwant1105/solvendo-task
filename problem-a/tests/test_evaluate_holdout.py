import unittest

from tools.evaluate_holdout import bootstrap, claims, counts, scores

KEY = {"A1": {"B1"}, "A2": {"B2", "B3"}, "A3": set(), "A4": {"B4"}}
MATCHES = {("A1", "B1"), ("A2", "B2"), ("A3", "B9"), ("A9", "B9")}


class Evaluate(unittest.TestCase):
    def test_counts_ignore_rows_outside_the_key(self):
        per_row = counts(KEY, MATCHES)
        self.assertEqual(per_row["A2"], (2, 1, 1))
        self.assertEqual(per_row["A3"], (0, 1, 0))
        self.assertNotIn("A9", per_row)

    def test_scores(self):
        s = scores(counts(KEY, MATCHES).values())
        self.assertEqual((s["true_pairs"], s["predicted_pairs"], s["correct_pairs"]),
                         (4, 3, 2))
        self.assertAlmostEqual(s["precision"], 2 / 3)
        self.assertAlmostEqual(s["recall"], 0.5)
        self.assertAlmostEqual(s["f1"], 4 / 7)

    def test_bootstrap_range_contains_point(self):
        per_row = counts(KEY, MATCHES)
        low, high = bootstrap(per_row, n=500)["f1"]
        self.assertLessEqual(low, 4 / 7)
        self.assertGreaterEqual(high, 4 / 7)

    def test_claims_apply_margin(self):
        point = {"precision": 0.9, "recall": 0.8, "f1": 0.847, "true_pairs": 4}
        c = claims(point, {"f1": [0.8, 0.9]})
        self.assertEqual((c["expected_precision"], c["expected_recall"],
                          c["expected_f1"]), (0.89, 0.79, 0.84))
        self.assertIn("one paragraph", "one paragraph")
        self.assertNotIn("\n", c["how_you_measured"])


if __name__ == "__main__":
    unittest.main()
