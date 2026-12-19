"""HW-021 · Inventory strips · 30 minutes, open-book
Due Mon Mar 8, 2027 by 11:59 p.m. CT.
Submit submissions/hw_021/hw_021.py with test results in comments.
Assume ordinary dictionaries with string keys. Use fictional data.
"""
from string import Template
import unittest


def preview(record):
    # TODO (5 min) Use a fixed dollar template to show title, a space,
    # "at", a space and branch. Leave missing placeholders visible.
    # Example with only title "Map" should give "Map at $branch".
    raise NotImplementedError


def strip_row(record):
    # TODO (12 min) Require title and branch to be nonblank strings and
    # copies to be a nonnegative integer excluding bool. Raise ValueError
    # for invalid or missing fields. Do not modify record.
    # Strip outer whitespace from title and branch for this row only.
    # Format title left-aligned in exactly 6 characters (clip as needed),
    # then a bar, count with at least 3 digits padded with zeroes, another
    # bar and the entire branch. Example for Map, 7, Bay is "Map   |007|Bay".
    raise NotImplementedError


class StripTests(unittest.TestCase):
    # TODO (13 min) Check partial and complete previews, clipping and
    # padding, a four-digit count, missing/blank fields and bad counts.
    # Check the original dictionary afterward. Explain why the preview
    # can be useful even when a strip cannot be issued.
    def test_pending(self):
        self.fail("Write strip tests")


if __name__ == "__main__":
    unittest.main()

# /20 · preview 4, validation 5, exact row 5, tests 4, evidence and reason 2.
