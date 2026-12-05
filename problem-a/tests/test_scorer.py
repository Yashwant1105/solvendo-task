import os
import tempfile
import unittest

from reconciler.features import FEATURES
from reconciler.model import LogisticModel
from reconciler.scorer import load_scorer, save_scorer

SHIPPED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "model", "scorer.json")


class Scorer(unittest.TestCase):
    def test_round_trip(self):
        n = len(FEATURES)
        model = LogisticModel([0.5] * n, -1.0, [0.0] * n, [1.0] * n, FEATURES)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "s.json")
            save_scorer(path, model, 0.4)
            loaded, threshold = load_scorer(path)
        self.assertEqual(threshold, 0.4)
        self.assertAlmostEqual(loaded.probability([1.0] * n),
                               model.probability([1.0] * n))

    def test_feature_mismatch_is_refused(self):
        model = LogisticModel([1.0], 0.0, [0.0], [1.0], ["other"])
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "s.json")
            save_scorer(path, model, 0.4)
            with self.assertRaises(ValueError):
                load_scorer(path)

    def test_shipped_scorer_loads(self):
        model, threshold = load_scorer(SHIPPED)
        self.assertTrue(0 < threshold < 1)
        self.assertEqual(len(model.weights), len(FEATURES))


if __name__ == "__main__":
    unittest.main()
