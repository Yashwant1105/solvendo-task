"""Score floor on the development rows of the sample key.

Labels come from split.load_key(..., "dev"), so the 500 holdout rows are never
read. The model was trained on these rows, so the numbers are in-sample: this
guards against regressions, it does not estimate quality on unseen data.

Recorded at commit time (P 0.9890, R 0.9573, F1 0.9729), minus TOLERANCE.
"""
import unittest

from tests.full_run import DATA_PRESENT, SAMPLE_KEY, SKIP_REASON, full_matches
from tools.split import load_key

TOLERANCE = 0.01
FLOORS = {"precision": 0.9890 - TOLERANCE,
          "recall": 0.9573 - TOLERANCE,
          "f1": 0.9729 - TOLERANCE}


def dev_scores(found, key):
    """Precision, recall and F1 over the A ids in `key` only."""
    predicted = {(a, b) for a, b in found if a in key}
    true = {(a, b) for a, bs in key.items() for b in bs}
    hits = len(predicted & true)
    precision = hits / len(predicted) if predicted else 0.0
    recall = hits / len(true) if true else 0.0
    f1 = 2 * precision * recall / (precision + recall) if hits else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


class DevScores(unittest.TestCase):
    def test_scores_only_rows_in_key(self):
        key = {"A1": {"B1"}, "A2": set()}
        found = [("A1", "B1"), ("A2", "B2"), ("A9", "B9")]
        scores = dev_scores(found, key)
        self.assertAlmostEqual(scores["precision"], 0.5)
        self.assertAlmostEqual(scores["recall"], 1.0)
        self.assertAlmostEqual(scores["f1"], 2 / 3)

    @unittest.skipUnless(DATA_PRESENT, SKIP_REASON)
    def test_development_scores_stay_above_floor(self):
        key = load_key(SAMPLE_KEY, "dev")
        scores = dev_scores(full_matches(), key)
        for name, floor in FLOORS.items():
            with self.subTest(metric=name):
                self.assertGreaterEqual(
                    scores[name], floor,
                    f"{name} {scores[name]:.4f} fell below {floor:.4f}")


if __name__ == "__main__":
    unittest.main()
