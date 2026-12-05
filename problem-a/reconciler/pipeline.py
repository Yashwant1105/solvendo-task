"""Full matching run: two registers in, matches.csv out."""
import os
import sys
import time

from .candidates import find_candidates
from .clean import clean_registers
from .features import describe
from .records import load_register
from .scorer import load_scorer

DEFAULT_SCORER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                              "model", "scorer.json")


def match(path_a, path_b, scorer_path=DEFAULT_SCORER):
    """Return a sorted list of (a_record_id, b_record_id) predicted matches."""
    model, threshold = load_scorer(scorer_path)
    a, b = clean_registers(load_register(path_a), load_register(path_b))
    pairs = sorted(find_candidates(a, b))
    rows = describe(pairs, a, b)
    return sorted({(a[i].record_id, b[j].record_id)
                   for (i, j), row in zip(pairs, rows)
                   if model.probability(row) >= threshold})


def write_matches(path, matches):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for a_id, b_id in matches:
            f.write(f"{a_id},{b_id}\n")


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: run.sh register_a.csv register_b.csv matches.csv")
    start = time.perf_counter()
    matches = match(argv[0], argv[1])
    write_matches(argv[2], matches)
    print(f"wrote {len(matches)} matches to {argv[2]} "
          f"in {time.perf_counter() - start:.1f}s", file=sys.stderr)
