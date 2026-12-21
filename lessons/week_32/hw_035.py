"""HW-035 · Versioned shelf counts · 30 minutes, open-book
Due Thu May 6, 2027 by 11:59 p.m. CT.
Submit submissions/hw_035/hw_035.py with tests and notes in comments.

Route fictional shelf records by the exact integer field version.
Version 1 needs an exact nonnegative integer slots. Version 2 needs an
exact nonnegative integer rows and a positive exact integer per_row.
Ignore unrelated fields. Each row has the same number of slots.
"""
import unittest


def slots(record):
    # TODO (15 min) Return total slots without changing the input dict.
    # Example {"version": 2, "rows": 3, "per_row": 4} gives 12.
    # Raise ValueError for invalid or missing fields and unsupported tags.
    raise NotImplementedError


class ShelfTests(unittest.TestCase):
    # TODO (10 min) Check equivalence, zero rows, Boolean version, missing
    # required field, unknown version, zero width and an extra field.
    def test_shelves(self):
        self.fail("Write boundary tests")


# TODO (5 min) Explain why multiplying before checking types is risky.
if __name__ == "__main__":
    unittest.main()
