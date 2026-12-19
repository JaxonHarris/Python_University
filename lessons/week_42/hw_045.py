"""HW-045 · Normalize a menu choice · 30 minutes, open-book
Due Thu Jun 17, 2027 by 11:59 p.m. CT.
Submit submissions/hw_045/hw_045.py with tests and notes in comments.

Normalize fictional public FAQ menu phrases. Only "opening hours" and
"branch map" are supported. All inputs are strings. Do not log text.
"""
import unittest


def menu(text):
    # TODO (12 min) Casefold, trim and collapse whitespace to single
    # spaces. Keep punctuation. Match full phrases only. Return "H" for
    # opening hours, "L" for branch map, otherwise "DESK".
    # Example "  Branch   MAP " gives "L".
    raise NotImplementedError


class MenuTests(unittest.TestCase):
    # TODO (13 min) Check both routes, tabs, mixed case, blank input,
    # punctuation and a longer phrase beginning with a valid choice.
    def test_menu(self):
        self.fail("Check complete and partial phrases")


# TODO (5 min) Explain one benefit and one cost of exact matching.
if __name__ == "__main__":
    unittest.main()
