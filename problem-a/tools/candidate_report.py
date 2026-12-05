"""Measure candidate search on the development labels only.

    python -m tools.candidate_report ../data/problem-a

For each route added in turn: how many development pairs the shortlist keeps,
how many candidate pairs it produces, and how long it takes.
"""
import sys
import time

from reconciler.candidates import ROUTES, find_candidates
from reconciler.clean import clean_registers
from reconciler.records import load_register
from tools.split import load_key


def main(folder, show_missed=15):
    a, b = clean_registers(load_register(f"{folder}/register_a.csv"),
                           load_register(f"{folder}/register_b.csv"))
    pos_a = {c.record_id: i for i, c in enumerate(a)}
    pos_b = {c.record_id: j for j, c in enumerate(b)}
    key = load_key(f"{folder}/sample_key.csv")
    truth = {(pos_a[x], pos_b[y]) for x, ys in key.items() for y in ys}
    dev_rows = {pos_a[x] for x in key}

    print(f"dev pairs {len(truth)}")
    print(f"{'routes':32} {'kept':>6} {'recall':>7} {'pairs':>9} {'per A':>6} {'dev per A':>9} {'secs':>5}")
    names = list(ROUTES)
    for n in range(1, len(names) + 1):
        routes = {r: ROUTES[r] for r in names[:n]}
        t = time.perf_counter()
        found = find_candidates(a, b, routes)
        secs = time.perf_counter() - t
        kept = truth & found.keys()
        dev_pairs = sum(1 for i, _ in found if i in dev_rows)
        print(f"{'+'.join(names[:n]):32} {len(kept):6} {len(kept)/len(truth):7.1%} "
              f"{len(found):9} {len(found)/len(a):6.2f} {dev_pairs/len(dev_rows):9.2f} {secs:5.1f}")

    missed = sorted(truth - found.keys())
    print(f"\nmissed {len(missed)}; first {show_missed}:")
    for i, j in missed[:show_missed]:
        x, y = a[i], b[j]
        print(f"  {x.name!r:40} {y.name!r:40} {x.jurisdiction or '-'}/{y.jurisdiction or '-'}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
