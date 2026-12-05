"""Fixed development / holdout split of the sample key.

    python -m tools.split ../data/problem-a/sample_key.csv

writes tools/holdout_ids.txt. All tuning must read labels through load_key(),
which leaves the holdout rows out unless asked for them explicitly.
"""
import csv
import hashlib
import os
import sys

SEED = 20261205
HOLDOUT_SIZE = 500
HOLDOUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "holdout_ids.txt")


def read_key(path):
    """Return {a_id: set of b_ids}. Rows with no match get an empty set."""
    key = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            matches = key.setdefault(row["a_record_id"], set())
            if row["b_record_id"]:
                matches.add(row["b_record_id"])
    return key


def groups(key):
    """Group A ids that share any B id, directly or through other rows."""
    parent = {a: a for a in key}

    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    first_owner = {}
    for a in sorted(key):
        for b in sorted(key[a]):
            parent[root(a)] = root(first_owner.setdefault(b, a))
    out = {}
    for a in sorted(key):
        out.setdefault(root(a), []).append(a)
    return sorted(out.values())


def choose_holdout(key, size=HOLDOUT_SIZE, seed=SEED):
    """Pick `size` A ids, whole groups at a time, in a seeded hash order."""
    def rank(group):
        return hashlib.sha256(f"{seed}:{group[0]}".encode()).hexdigest()

    chosen = []
    for group in sorted(groups(key), key=rank):
        if len(chosen) + len(group) <= size:
            chosen.extend(group)
    return sorted(chosen)


def assign_folds(key, k=5, seed=SEED):
    """Return {a_id: fold number}, keeping linked rows in the same fold."""
    def rank(group):
        return hashlib.sha256(f"fold:{seed}:{group[0]}".encode()).hexdigest()

    folds = {}
    for n, group in enumerate(sorted(groups(key), key=rank)):
        for a in group:
            folds[a] = n % k
    return folds


def load_holdout_ids(path=HOLDOUT_PATH):
    with open(path, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def load_key(path, part="dev", holdout_path=HOLDOUT_PATH):
    """Labels for one side of the split: "dev" (default) or "holdout"."""
    if part not in ("dev", "holdout"):
        raise ValueError("part must be 'dev' or 'holdout'")
    key = read_key(path)
    holdout = load_holdout_ids(holdout_path)
    unknown = holdout - set(key)
    if unknown:
        raise ValueError(f"{len(unknown)} holdout ids are not in {path}")
    wanted = part == "holdout"
    return {a: b for a, b in key.items() if (a in holdout) == wanted}


def main(key_path):
    if os.path.exists(HOLDOUT_PATH):
        sys.exit(f"{HOLDOUT_PATH} already exists; the split is frozen.")
    ids = choose_holdout(read_key(key_path))
    with open(HOLDOUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ids) + "\n")
    print(f"wrote {len(ids)} ids to {HOLDOUT_PATH}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
