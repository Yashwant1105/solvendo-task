"""The pipeline must reproduce the committed matches.csv byte for byte.

Any change to cleaning, candidates, features or the model shows up here. If a
change is intended, regenerate matches.csv with run.sh and commit it with the
change.
"""
import os
import tempfile
import unittest

from reconciler.pipeline import write_matches
from tests.full_run import COMMITTED_MATCHES, DATA_PRESENT, SKIP_REASON, full_matches


def first_difference(expected, actual):
    """Line number and both lines where two outputs first differ."""
    old, new = expected.splitlines(), actual.splitlines()
    for n, (x, y) in enumerate(zip(old, new), 1):
        if x != y:
            return n, x, y
    n = min(len(old), len(new)) + 1
    return n, (old[n - 1] if len(old) >= n else b"<end>"), \
        (new[n - 1] if len(new) >= n else b"<end>")


class CommittedOutput(unittest.TestCase):
    @unittest.skipUnless(DATA_PRESENT and os.path.exists(COMMITTED_MATCHES), SKIP_REASON)
    def test_output_matches_committed_csv_exactly(self):
        found = full_matches()
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "matches.csv")
            write_matches(path, found)
            with open(path, "rb") as f:
                actual = f.read()
        with open(COMMITTED_MATCHES, "rb") as f:
            expected = f.read()
        if actual != expected:
            line, old, new = first_difference(expected, actual)
            committed = expected.count(b"\n")
            self.fail(f"output differs from matches.csv: {len(found)} pairs vs "
                      f"{committed} committed; first difference at "
                      f"line {line}: committed {old!r}, now {new!r}")


if __name__ == "__main__":
    unittest.main()
