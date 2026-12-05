"""Load a register CSV."""
import csv

COLUMNS = ("record_id", "name", "jurisdiction", "city", "address_line",
           "incorporated", "registry_ref")


def load_register(path):
    """Return the rows of a register as a list of dicts of stripped strings.

    Every value stays text. In particular the city short form "NAN" must not
    be read as a missing value.
    """
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = set(COLUMNS) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing columns {sorted(missing)}")
        return [{c: (row[c] or "").strip() for c in COLUMNS} for row in reader]
