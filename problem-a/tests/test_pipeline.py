import csv
import os
import tempfile
import unittest

from reconciler.pipeline import match, write_matches
from reconciler.records import COLUMNS

A = [["A000001", "Acme Steel Ltd", "GB", "Leeds", "4 Works, Leeds", "1990-02-03", "A1"],
     ["A000002", "Zeta Glass GmbH", "DE", "Berlin", "", "1971", ""],
     ["A000003", "Orion Foods SA", "BR", "Curitiba", "", "", ""]]
B = [["B000001", "ACME STEEL LIMITED", "GB", "LEE", "", "03/02/1990", "B9"],
     ["B000002", "Zeta Glass G.M.B.H.", "DE", "Berlin", "", "", ""],
     ["B000003", "Orion Foods SA", "FR", "Paris", "", "", ""]]


class Pipeline(unittest.TestCase):
    def test_end_to_end_on_small_files(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = []
            for name, rows in (("a.csv", A), ("b.csv", B)):
                path = os.path.join(folder, name)
                with open(path, "w", encoding="utf-8", newline="") as f:
                    csv.writer(f, lineterminator="\r\n").writerows([COLUMNS] + rows)
                paths.append(path)
            found = match(*paths)
            out = os.path.join(folder, "matches.csv")
            write_matches(out, found)
            with open(out, "rb") as f:
                raw = f.read()
        self.assertIn(("A000001", "B000001"), found)
        self.assertIn(("A000002", "B000002"), found)
        self.assertNotIn(("A000003", "B000003"), found)   # FR vs BR
        self.assertTrue(raw.startswith(b"A000001,B000001\n"))
        self.assertNotIn(b"\r", raw)
        self.assertNotIn(b"record_id", raw)


if __name__ == "__main__":
    unittest.main()
