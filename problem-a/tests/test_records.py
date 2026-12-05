import os
import tempfile
import unittest

from reconciler.records import COLUMNS, load_register


class LoadRegister(unittest.TestCase):
    def load(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "r.csv")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return load_register(path)

    def test_crlf_quotes_and_nan_city(self):
        header = ",".join(COLUMNS)
        rows = self.load(header + '\r\nA000000, Acme ,FR,NAN,"1 Works, Nantes",,\r\n')
        self.assertEqual(rows[0]["name"], "Acme")
        self.assertEqual(rows[0]["city"], "NAN")
        self.assertEqual(rows[0]["address_line"], "1 Works, Nantes")
        self.assertEqual(rows[0]["registry_ref"], "")

    def test_missing_column_is_an_error(self):
        with self.assertRaises(ValueError):
            self.load("record_id,name\nA000000,Acme\n")


if __name__ == "__main__":
    unittest.main()
