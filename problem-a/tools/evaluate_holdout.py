"""Score matches.csv against the 500 holdout rows, once, and write claims.json.

    python -m tools.evaluate_holdout ../data/problem-a/sample_key.csv matches.csv

Rule fixed before the holdout was scored: each expected value in claims.json is
the holdout estimate minus MARGIN (for differences in the unseen files),
rounded to two decimals. The model is not changed afterwards.

Refuses to run if tools/holdout_result.json already exists.
"""
import json
import os
import random
import sys

from tools.split import load_key

HERE = os.path.dirname(os.path.abspath(__file__))
RESULT_PATH = os.path.join(HERE, "holdout_result.json")
CLAIMS_PATH = os.path.join(os.path.dirname(HERE), "claims.json")
MARGIN = 0.01
BOOTSTRAP = 2000
SEED = 20261205
CV = {"precision": 0.986, "recall": 0.953, "f1": 0.969}   # tools.cross_validate, threshold 0.4


def read_matches(path):
    with open(path, encoding="utf-8") as f:
        return {tuple(line.strip().split(",")) for line in f if line.strip()}


def counts(key, matches):
    """Per A row: (true pairs, predicted pairs, correct pairs)."""
    predicted = {}
    for a, b in matches:
        if a in key:
            predicted.setdefault(a, set()).add(b)
    return {a: (len(truth), len(predicted.get(a, ())),
                len(truth & predicted.get(a, set())))
            for a, truth in key.items()}


def scores(rows):
    truth = sum(r[0] for r in rows)
    pred = sum(r[1] for r in rows)
    tp = sum(r[2] for r in rows)
    p = tp / pred if pred else 0.0
    r = tp / truth if truth else 0.0
    return {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0,
            "true_pairs": truth, "predicted_pairs": pred, "correct_pairs": tp}


def bootstrap(per_row, n=BOOTSTRAP, seed=SEED):
    """5th and 95th percentiles of each score when resampling A rows."""
    rng = random.Random(seed)
    rows = list(per_row.values())
    samples = [scores([rng.choice(rows) for _ in rows]) for _ in range(n)]
    out = {}
    for name in ("precision", "recall", "f1"):
        values = sorted(s[name] for s in samples)
        out[name] = [values[int(0.05 * n)], values[int(0.95 * n) - 1]]
    return out


def claims(point, interval):
    claim = {f"expected_{k}": round(max(0.0, point[k] - MARGIN), 2)
             for k in ("precision", "recall", "f1")}
    claim["how_you_measured"] = (
        "The 2,500-row sample key was split once, with a fixed seed and keeping "
        "rows that share a B record together, into 2,000 development rows and "
        "500 holdout rows. All design choices, the features, the logistic "
        "regression weights and the threshold were chosen using only the "
        "development rows, where grouped 5-fold cross-validation gave precision "
        f"{CV['precision']:.3f}, recall {CV['recall']:.3f} and F1 {CV['f1']:.3f}. "
        "The finished program was then run once on the full registers and "
        f"scored on the 500 holdout rows ({point['true_pairs']} true pairs): "
        f"precision {point['precision']:.3f}, recall {point['recall']:.3f}, "
        f"F1 {point['f1']:.3f}; resampling the holdout rows gives a 90% range "
        f"for F1 of {interval['f1'][0]:.3f} to {interval['f1'][1]:.3f}. Precision "
        "is measurable because the key lists every correct match for each "
        "sampled A row. The claims are the holdout figures minus "
        f"{MARGIN:.2f}, a margin set before scoring, because the hidden files "
        "may be noisier or differently distributed, and because the whole "
        "sample key was looked at during early data exploration, so the holdout "
        "is not entirely unseen. About 4% of true pairs have unrelated names "
        "and no shared address or date; recall cannot reach them."
    )
    return claim


def main(key_path, matches_path):
    if os.path.exists(RESULT_PATH):
        sys.exit(f"{RESULT_PATH} exists: the holdout has already been scored.")
    key = load_key(key_path, "holdout")
    per_row = counts(key, read_matches(matches_path))
    point = scores(per_row.values())
    interval = bootstrap(per_row)
    with open(RESULT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"holdout_rows": len(key), "point": point,
                   "bootstrap_90": interval, "margin": MARGIN}, f, indent=1)
        f.write("\n")
    with open(CLAIMS_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(claims(point, interval), f, indent=1)
        f.write("\n")
    print(json.dumps({"point": point, "bootstrap_90": interval}, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
