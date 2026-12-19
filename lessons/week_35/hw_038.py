"""HW-038 · Budget arithmetic · 30 minutes, open-book
Due Mon May 17, 2027 by 11:59 p.m. CT.
Submit submissions/hw_038/hw_038.py with tests and notes in comments.

Meridian sets a 99.5 percent good-event target for one complete window.
Use only whole-number arithmetic and invented event counts.
"""
import unittest


def budget(total, bad):
    # TODO (12 min) Require exact integers, total > 0 and 0 <= bad <= total.
    # Raise ValueError otherwise. Return (allowed, signed_balance, meets).
    # Example 600 eligible and 2 bad gives (3, 1, True).
    raise NotImplementedError


class BudgetTests(unittest.TestCase):
    # TODO (13 min) Test 199 and 200 with one bad, exceeded and unused
    # budgets, zero volume, invalid counts and Boolean input.
    def test_budget(self):
        self.fail("Check the whole tuple")


# TODO (5 min) Explain how rounding to one decimal place can hide a miss.
if __name__ == "__main__":
    unittest.main()
