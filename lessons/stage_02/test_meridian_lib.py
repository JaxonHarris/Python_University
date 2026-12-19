"""Starter test suite. Copy beside your own meridian_lib.py.
Replace each TODO and add cases until project.md's evidence list is covered.
The unfilled methods deliberately fail. Use synthetic files only.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import meridian_lib as app


class RowTests(unittest.TestCase):
    def test_valid_boundary(self):
        # TODO Check exact cleaned fields and types for a valid boundary.
        self.fail("write a valid row test")

    def test_invalid_record(self):
        # TODO Require the specified exception for one malformed row.
        self.fail("write a rejection test")


class ReportTests(unittest.TestCase):
    def test_duplicate_and_branch_scope(self):
        # TODO Derive expected totals independently before calling aggregate.
        self.fail("write an aggregation test")

    def test_end_to_end(self):
        with TemporaryDirectory(dir=".") as folder:
            source = Path(folder) / "source.csv"
            target = Path(folder) / "result.csv"
            # TODO Create a tiny synthetic source here. Call app.main with
            # an argument list. Verify target contents and unchanged input.
            self.fail("write a file test")


if __name__ == "__main__":
    unittest.main()
