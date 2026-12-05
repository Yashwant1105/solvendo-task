"""Grouped cross-validation of the scorer on the development labels.

    python -m tools.cross_validate ../data/problem-a [l2]

Candidates and features are computed on the full registers, as run.sh would.
Only candidate pairs of development A rows are labelled and scored. Recall is
measured against all development pairs, including those candidate search missed.
"""
import statistics
import sys

from reconciler.candidates import find_candidates
from reconciler.clean import clean_registers
from reconciler.features import FEATURES, describe
from reconciler.model import LogisticModel
from reconciler.records import load_register
from tools.split import assign_folds, load_key

THRESHOLDS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
FOLDS = 5


def prf(predicted, truth):
    tp = len(predicted & truth)
    p = tp / len(predicted) if predicted else 0.0
    r = tp / len(truth) if truth else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def main(folder, l2=1.0):
    a, b = clean_registers(load_register(f"{folder}/register_a.csv"),
                           load_register(f"{folder}/register_b.csv"))
    key = load_key(f"{folder}/sample_key.csv")
    pos_a = {c.record_id: i for i, c in enumerate(a)}
    pos_b = {c.record_id: j for j, c in enumerate(b)}
    truth = {(pos_a[x], pos_b[y]) for x, ys in key.items() for y in ys}
    fold_of = {pos_a[x]: f for x, f in assign_folds(key, FOLDS).items()}

    all_pairs = sorted(find_candidates(a, b))
    all_rows = describe(all_pairs, a, b)
    data = [(p, r) for p, r in zip(all_pairs, all_rows) if p[0] in fold_of]
    print(f"dev A rows {len(fold_of)}, true pairs {len(truth)}, "
          f"labelled candidates {len(data)} ({sum(p in truth for p, _ in data)} matches)")

    scored = []                                  # (pair, probability, fold)
    for f in range(FOLDS):
        train = [(r, int(p in truth)) for p, r in data if fold_of[p[0]] != f]
        model = LogisticModel.fit([r for r, _ in train], [y for _, y in train],
                                  l2=l2, names=FEATURES)
        scored += [(p, model.probability(r), f) for p, r in data
                   if fold_of[p[0]] == f]

    truth_by_fold = [{p for p in truth if fold_of[p[0]] == f} for f in range(FOLDS)]
    exact = {p for p, r in data if r[FEATURES.index("name_equal")]}
    print(f"\nbaseline (exact cleaned name): P {prf(exact, truth)[0]:.3f} "
          f"R {prf(exact, truth)[1]:.3f} F1 {prf(exact, truth)[2]:.3f}")
    print(f"\nl2={l2}  pooled over folds; fold F1 shown as mean ± sd (min-max)")
    print(f"{'threshold':>9} {'pairs':>6} {'precision':>9} {'recall':>7} {'F1':>6}   fold F1")
    for t in THRESHOLDS:
        chosen = {p for p, prob, _ in scored if prob >= t}
        p, r, f1 = prf(chosen, truth)
        per_fold = [prf({q for q, prob, g in scored if g == f and prob >= t},
                        truth_by_fold[f])[2] for f in range(FOLDS)]
        print(f"{t:9.1f} {len(chosen):6} {p:9.3f} {r:7.3f} {f1:6.3f}   "
              f"{statistics.mean(per_fold):.3f} ± {statistics.stdev(per_fold):.3f} "
              f"({min(per_fold):.3f}-{max(per_fold):.3f})")

    model = LogisticModel.fit([r for _, r in data], [int(p in truth) for p, _ in data],
                              l2=l2, names=FEATURES)
    print("\nweights on all dev data (per standard deviation):")
    for name, w in sorted(zip(FEATURES, model.weights), key=lambda x: -abs(x[1])):
        print(f"  {name:18} {w:+.2f}")
    return scored


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(sys.argv[1], *(float(x) for x in sys.argv[2:]))
