import random
import unittest

from reconciler.model import LogisticModel, solve


class Solve(unittest.TestCase):
    def test_small_system(self):
        x = solve([[2.0, 1.0], [1.0, 3.0]], [3.0, 5.0])
        self.assertAlmostEqual(x[0], 0.8)
        self.assertAlmostEqual(x[1], 1.4)

    def test_needs_pivoting(self):
        self.assertEqual([round(v, 9) for v in solve([[0.0, 1.0], [1.0, 0.0]],
                                                     [2.0, 3.0])], [3.0, 2.0])


class Fit(unittest.TestCase):
    def test_recovers_known_weights(self):
        rng = random.Random(1)
        rows, labels = [], []
        for _ in range(4000):
            x1, x2 = rng.gauss(0, 1), rng.gauss(0, 1)
            p = 1 / (1 + 2.718281828 ** -(0.5 + 2 * x1 - 1 * x2))
            rows.append([x1, x2, 7.0])          # constant column is harmless
            labels.append(1 if rng.random() < p else 0)
        model = LogisticModel.fit(rows, labels, l2=0.0)
        self.assertAlmostEqual(model.weights[0] / model.scales[0], 2, delta=0.25)
        self.assertAlmostEqual(model.weights[1] / model.scales[1], -1, delta=0.2)
        self.assertGreater(model.probability([1, 0, 7]), model.probability([0, 0, 7]))

    def test_separable_data_stays_finite_with_l2(self):
        rows = [[0.0], [0.1], [0.9], [1.0]]
        model = LogisticModel.fit(rows, [0, 0, 1, 1], l2=1.0)
        self.assertLess(model.probability([0.0]), 0.5)
        self.assertGreater(model.probability([1.0]), 0.5)

    def test_json_round_trip(self):
        model = LogisticModel.fit([[0.0], [1.0], [0.2], [0.8]], [0, 1, 0, 1],
                                  names=["f"])
        again = LogisticModel.from_json(model.to_json())
        self.assertEqual(again.names, ["f"])
        self.assertAlmostEqual(again.probability([0.6]), model.probability([0.6]))


if __name__ == "__main__":
    unittest.main()
