import os
import tempfile
import unittest

from tools import split


def toy_key():
    key = {f"A{i:06d}": {f"B{i:06d}"} for i in range(40)}
    key["A000001"] = {"B000900"}
    key["A000002"] = {"B000900", "B000901"}
    key["A000003"] = {"B000901"}
    key["A000004"] = set()
    return key


class Split(unittest.TestCase):
    def test_linked_rows_form_one_group(self):
        self.assertIn(["A000001", "A000002", "A000003"], split.groups(toy_key()))

    def test_same_seed_same_result_whatever_the_order(self):
        key = toy_key()
        reordered = dict(reversed(list(key.items())))
        self.assertEqual(split.choose_holdout(key, 10),
                         split.choose_holdout(reordered, 10))
        self.assertNotEqual(split.choose_holdout(key, 10),
                            split.choose_holdout(key, 10, seed=1))

    def test_exact_size_and_groups_never_cut(self):
        for seed in range(30):
            chosen = set(split.choose_holdout(toy_key(), 10, seed))
            self.assertEqual(len(chosen), 10)
            self.assertIn(len(chosen & {"A000001", "A000002", "A000003"}), (0, 3))

    def test_folds_keep_groups_together_and_are_balanced(self):
        folds = split.assign_folds(toy_key(), k=4)
        self.assertEqual(len({folds[a] for a in ("A000001", "A000002", "A000003")}), 1)
        sizes = [list(folds.values()).count(f) for f in range(4)]
        self.assertLessEqual(max(sizes) - min(sizes), 3)

    def test_load_key_keeps_holdout_out_of_dev(self):
        with tempfile.TemporaryDirectory() as folder:
            key_path = os.path.join(folder, "key.csv")
            held_path = os.path.join(folder, "held.txt")
            with open(key_path, "w") as f:
                f.write("a_record_id,b_record_id\nA1,B1\nA1,B2\nA2,\nA3,B3\n")
            with open(held_path, "w") as f:
                f.write("A3\n")
            dev = split.load_key(key_path, holdout_path=held_path)
            held = split.load_key(key_path, "holdout", holdout_path=held_path)
        self.assertEqual(dev, {"A1": {"B1", "B2"}, "A2": set()})
        self.assertEqual(held, {"A3": {"B3"}})

    def test_committed_holdout_has_500_unique_ids(self):
        with open(split.HOLDOUT_PATH, encoding="utf-8") as f:
            lines = f.read().split()
        self.assertEqual(len(lines), split.HOLDOUT_SIZE)
        self.assertEqual(len(set(lines)), split.HOLDOUT_SIZE)

    @unittest.skipUnless(os.path.exists("../data/problem-a/sample_key.csv"),
                         "dataset not present")
    def test_committed_holdout_matches_the_seed(self):
        key = split.read_key("../data/problem-a/sample_key.csv")
        self.assertEqual(set(split.choose_holdout(key)), split.load_holdout_ids())
        dev = split.load_key("../data/problem-a/sample_key.csv")
        held = split.load_key("../data/problem-a/sample_key.csv", "holdout")
        self.assertEqual((len(dev), len(held)), (2000, 500))
        self.assertFalse(set().union(*dev.values()) & set().union(*held.values()))


if __name__ == "__main__":
    unittest.main()
