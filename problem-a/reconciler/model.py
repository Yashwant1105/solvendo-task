"""Logistic regression in pure Python, fitted by Newton's method.

Features are standardised before fitting. Weights are saved as JSON so that
run.sh only needs to load them.
"""
import json
import math

def _sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)


def solve(matrix, vector):
    """Solve matrix @ x = vector by Gaussian elimination with partial pivoting."""
    n = len(vector)
    m = [row[:] + [vector[k]] for k, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ValueError("matrix is singular")
        m[col], m[pivot] = m[pivot], m[col]
        for r in range(col + 1, n):
            factor = m[r][col] / m[col][col]
            if factor:
                for c in range(col, n + 1):
                    m[r][c] -= factor * m[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (m[r][n] - sum(m[r][c] * x[c] for c in range(r + 1, n))) / m[r][r]
    return x


class LogisticModel:
    def __init__(self, weights, bias, means, scales, names=()):
        self.weights, self.bias = list(weights), bias
        self.means, self.scales = list(means), list(scales)
        self.names = list(names)

    @classmethod
    def fit(cls, rows, labels, l2=1.0, iterations=25, names=()):
        """Fit on feature rows and 0/1 labels. l2 penalises the weights."""
        d = len(rows[0])
        n = len(rows)
        means = [sum(r[k] for r in rows) / n for k in range(d)]
        scales = []
        for k in range(d):
            var = sum((r[k] - means[k]) ** 2 for r in rows) / n
            scales.append(math.sqrt(var) if var > 1e-12 else 1.0)
        xs = [[1.0] + [(r[k] - means[k]) / scales[k] for k in range(d)] for r in rows]
        w = [0.0] * (d + 1)
        for _ in range(iterations):
            grad = [0.0] * (d + 1)
            hess = [[0.0] * (d + 1) for _ in range(d + 1)]
            for x, y in zip(xs, labels):
                p = _sigmoid(sum(wk * xk for wk, xk in zip(w, x)))
                err, curv = p - y, p * (1 - p)
                for k in range(d + 1):
                    grad[k] += err * x[k]
                    ck = curv * x[k]
                    if ck:
                        row = hess[k]
                        for c in range(k, d + 1):
                            row[c] += ck * x[c]
            for k in range(d + 1):
                for c in range(k):
                    hess[k][c] = hess[c][k]
            for k in range(1, d + 1):       # the bias is not penalised
                grad[k] += l2 * w[k]
                hess[k][k] += l2
            for k in range(d + 1):          # keeps constant features solvable
                hess[k][k] += 1e-6
            step = solve(hess, grad)
            w = [wk - sk for wk, sk in zip(w, step)]
            if max(abs(s) for s in step) < 1e-8:
                break
        return cls(w[1:], w[0], means, scales, names)

    def probability(self, row):
        z = self.bias + sum(w * (v - m) / s for w, v, m, s
                            in zip(self.weights, row, self.means, self.scales))
        return _sigmoid(z)

    def to_json(self):
        return json.dumps({"names": self.names, "weights": self.weights,
                           "bias": self.bias, "means": self.means,
                           "scales": self.scales}, indent=1)

    @classmethod
    def from_json(cls, text):
        d = json.loads(text)
        return cls(d["weights"], d["bias"], d["means"], d["scales"], d["names"])
