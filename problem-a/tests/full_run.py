"""One full pipeline run on the real registers, shared by the regression tests.

The data is git-ignored, so tests that use it skip when it is absent.
"""
import functools
import os

from reconciler.pipeline import match

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(ROOT), "data", "problem-a")
REGISTER_A = os.path.join(DATA, "register_a.csv")
REGISTER_B = os.path.join(DATA, "register_b.csv")
SAMPLE_KEY = os.path.join(DATA, "sample_key.csv")
COMMITTED_MATCHES = os.path.join(ROOT, "matches.csv")

DATA_PRESENT = all(os.path.exists(p) for p in (REGISTER_A, REGISTER_B, SAMPLE_KEY))
SKIP_REASON = f"real registers not found in {DATA}"


@functools.lru_cache(maxsize=None)
def full_matches():
    """Sorted (a_id, b_id) pairs from the whole pipeline, computed once."""
    return tuple(match(REGISTER_A, REGISTER_B))
