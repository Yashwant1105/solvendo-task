"""Checks the scoring code against the worked numbers printed in the brief.

The brief's numbers were computed independently of this code, so matching them
tests both the formula and the reading of "1 - c split equally".
"""
import random
import unittest

from tools.brier import brier, expected_brier, probabilities, summarise


def mean_score_if_right_with(rate, confidence):
    """Average score for someone right `rate` of the time, always saying `confidence`."""
    return rate * brier("supported", confidence, "supported") + \
        (1 - rate) * brier("supported", confidence, "unverifiable")


class BriefTable(unittest.TestCase):
    def test_single_answer_table(self):
        # "How we score it" table in the brief.
        cases = [(1.0, True, 0.000), (0.9, True, 0.015), (0.7, True, 0.135),
                 (0.5, True, 0.375), (0.7, False, 1.235), (0.9, False, 1.715),
                 (1.0, False, 2.000)]
        for confidence, right, expected in cases:
            truth = "supported" if right else "contradicted"
            with self.subTest(confidence=confidence, right=right):
                self.assertAlmostEqual(brier("supported", confidence, truth), expected, places=3)

    def test_worked_averages(self):
        # "Suppose you get about 70 out of every 100 right" and the 50% example.
        self.assertAlmostEqual(mean_score_if_right_with(0.7, 0.7), 0.465, places=3)
        self.assertAlmostEqual(mean_score_if_right_with(0.7, 0.9), 0.525, places=3)
        self.assertAlmostEqual(mean_score_if_right_with(0.7, 0.34), 0.659, places=3)
        self.assertAlmostEqual(mean_score_if_right_with(0.5, 0.5), 0.625, places=3)
        self.assertAlmostEqual(mean_score_if_right_with(0.5, 0.34), 0.663, places=3)
        # "saying 0.34 for everything: about 0.66". A pure guesser is right 1 time
        # in 3 and scores 0.667; at other hit rates it lies between 0.653 and 0.673.
        self.assertAlmostEqual(mean_score_if_right_with(1 / 3, 0.34), 0.66, delta=0.01)
        for rate in (0.0, 0.5, 1.0):
            self.assertAlmostEqual(mean_score_if_right_with(rate, 0.34), 0.66, delta=0.015)


class Formula(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        for c in (0.34, 0.5, 0.77, 1.0):
            self.assertAlmostEqual(sum(probabilities("unverifiable", c).values()), 1.0)

    def test_wrong_score_does_not_depend_on_which_wrong_truth(self):
        for c in (0.4, 0.8):
            self.assertAlmostEqual(brier("supported", c, "contradicted"),
                                   brier("supported", c, "unverifiable"))

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            probabilities("true", 0.9)
        with self.assertRaises(ValueError):
            probabilities("supported", 0.2)

    def test_expected_brier_matches_simulation(self):
        # Independent check by simulation: draw right/wrong with probability c.
        rng = random.Random(4)
        for c in (0.55, 0.85, 0.95):
            draws = [brier("supported", c, "supported" if rng.random() < c else "contradicted")
                     for _ in range(200_000)]
            self.assertAlmostEqual(sum(draws) / len(draws), expected_brier(c), places=2)

    def test_honest_confidence_minimises_expected_score(self):
        # Properness: if the true hit rate is p, saying p beats any other value.
        for p in (0.5, 0.75, 0.9):
            best = mean_score_if_right_with(p, p)
            for c in (0.34, 0.45, 0.6, 0.8, 0.95, 1.0):
                if abs(c - p) > 1e-9:
                    self.assertLess(best, mean_score_if_right_with(p, c))

    def test_summarise(self):
        answers = [{"verdict": "supported", "confidence": 0.9},
                   {"verdict": "unverifiable", "confidence": 0.5}]
        out = summarise(answers)
        self.assertAlmostEqual(out["expected_correct"], 1.4)
        self.assertAlmostEqual(out["expected_brier"],
                               (expected_brier(0.9) + expected_brier(0.5)) / 2)


if __name__ == "__main__":
    unittest.main()
