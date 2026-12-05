"""Keeps answers.json well-formed and claims_check.json consistent with it."""
import json
import os
import unittest

from tools.brier import VERDICTS, summarise

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return json.load(f)


class Answers(unittest.TestCase):
    def setUp(self):
        self.answers = load("answers.json")

    def test_one_answer_per_claim(self):
        ids = [a["claim_id"] for a in self.answers]
        self.assertEqual(ids, [f"c-{n:02d}" for n in range(1, 31)])

    def test_fields(self):
        for a in self.answers:
            with self.subTest(claim=a["claim_id"]):
                self.assertEqual(set(a), {"claim_id", "verdict", "confidence",
                                          "primary_source", "reasoning"})
                self.assertIn(a["verdict"], VERDICTS)
                self.assertIsInstance(a["confidence"], float)
                self.assertTrue(0.34 <= a["confidence"] <= 1.0)
                self.assertTrue(a["primary_source"].strip())
                self.assertTrue(a["reasoning"].strip())
                self.assertNotIn("\n", a["reasoning"])   # "one line"

    def test_decided_verdicts_cite_an_official_source(self):
        official = ("treaties.un.org", "wto.org", "nato.int", "legal.un.org")
        for a in self.answers:
            if a["verdict"] != "unverifiable":
                with self.subTest(claim=a["claim_id"]):
                    self.assertTrue(any(d in a["primary_source"] for d in official))

    def test_claims_check_matches_answers(self):
        check = load("claims_check.json")
        expected = summarise(self.answers)
        self.assertEqual(set(check), {"expected_correct", "expected_brier", "how_you_measured"})
        self.assertEqual(check["expected_correct"], round(expected["expected_correct"]))
        self.assertAlmostEqual(check["expected_brier"], expected["expected_brier"], delta=0.005)

    def test_expected_brier_by_hand(self):
        # Closed form per tier, worked out by hand:
        # 0.95 -> 0.09625, 0.92 -> 0.1504, 0.85 -> 0.26625,
        # 0.80 -> 0.34, 0.75 -> 0.40625, 0.55 -> 0.59625.
        by_hand = {0.95: 0.09625, 0.92: 0.1504, 0.85: 0.26625,
                   0.8: 0.34, 0.75: 0.40625, 0.55: 0.59625}
        total = sum(by_hand[a["confidence"]] for a in self.answers)
        self.assertAlmostEqual(summarise(self.answers)["expected_brier"], total / 30)


if __name__ == "__main__":
    unittest.main()
