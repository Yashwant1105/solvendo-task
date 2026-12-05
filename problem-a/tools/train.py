"""Fit the scorer on all development rows and save it for run.sh.

    python -m tools.train ../data/problem-a

The threshold and l2 were chosen with tools.cross_validate. Holdout rows are
excluded by load_key.
"""
import os
import sys

from reconciler.candidates import find_candidates
from reconciler.clean import clean_registers
from reconciler.features import FEATURES, describe
from reconciler.model import LogisticModel
from reconciler.records import load_register
from reconciler.scorer import save_scorer
from tools.split import load_key

L2 = 1.0
THRESHOLD = 0.4
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "model", "scorer.json")


def main(folder):
    a, b = clean_registers(load_register(f"{folder}/register_a.csv"),
                           load_register(f"{folder}/register_b.csv"))
    key = load_key(f"{folder}/sample_key.csv")
    pos_a = {c.record_id: i for i, c in enumerate(a)}
    pos_b = {c.record_id: j for j, c in enumerate(b)}
    truth = {(pos_a[x], pos_b[y]) for x, ys in key.items() for y in ys}
    dev = {pos_a[x] for x in key}
    pairs = sorted(find_candidates(a, b))
    rows = describe(pairs, a, b)
    data = [(r, int(p in truth)) for p, r in zip(pairs, rows) if p[0] in dev]
    model = LogisticModel.fit([r for r, _ in data], [y for _, y in data],
                              l2=L2, names=FEATURES)
    save_scorer(OUT, model, THRESHOLD)
    print(f"trained on {len(data)} candidate pairs from {len(dev)} dev rows "
          f"({sum(y for _, y in data)} matches); saved {OUT}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
