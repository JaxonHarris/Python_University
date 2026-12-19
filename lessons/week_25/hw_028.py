"""HW-028 · Shelf label protocol · 30 minutes, open-book
Due Mon Apr 5, 2027 by 11:59 p.m. CT.
Submit submissions/hw_028/hw_028.py with tests and design notes in comments.
Use only synthetic shelf data. Assume an uppercase ASCII letter for aisle
and an integer from 0 through 99 for bay. No input validation is required.
"""
import unittest


class Shelf:
    # TODO (12 min) Use slots for aisle and bay with no instance dictionary.
    # Both fields must be writable. Complete the constructor and implement
    # the formatting and binary conversion hooks. Return strings for formats.
    # Shelf("C", 4) displays "C4" for an empty specification and "C-04"
    # for "tag". Reject every other spec with ValueError. bytes(shelf)
    # must give b"C-04" by reusing the tag formatting rule.
    def __init__(self, aisle, bay):
        raise NotImplementedError


class ShelfTests(unittest.TestCase):
    # TODO (12 min) Cover the example, both bay boundaries, bad format,
    # a field change reflected by bytes, and a misspelled attribute.
    def test_pending(self):
        self.fail("Write your cases")


# TODO (6 min) Explain what happens when a subclass omits __slots__
# and how a subclass with no new fields could keep the original layout.
# Describe one experiment to check memory cost for a large collection.

if __name__ == "__main__":
    unittest.main()
