"""HW-017 · A shared label rule · 30 minutes, open-book
Due Wed Feb 17, 2027 at 11:59 p.m. CT. Use fictional branch names.
Submit submissions/hw_017/hw_017.py including test evidence in comments.
"""
from abc import ABC, abstractmethod
import unittest


class Label(ABC):
    def show(self, branch: str) -> str:
        # TODO (7 min) Assume a string. Strip outer spaces and reject a
        # blank result with ValueError. Return "Desk " followed by the
        # result of calling _name once on the cleaned branch.
        raise NotImplementedError

    # TODO (3 min) Make _name abstract with a string input and result.
    # The class should remain impossible to instantiate directly.


class Plain(Label):
    # TODO (5 min together) Implement only _name in each subclass.
    # Plain keeps the cleaned case. Loud converts to uppercase.
    pass


class Loud(Label):
    pass


class LabelTests(unittest.TestCase):
    # TODO (12 min) Test that Label() raises TypeError. Check both
    # concrete labels on "  Bay  " and verify both reject whitespace.
    # Example: Loud should produce "Desk BAY" for the padded input.
    # Confirm the expected prefix occurs exactly once.
    pass


# TODO (3 min) Run python3 hw_017.py -v. Record how many tests ran.
# Explain which method would change to reject names over 20 characters.
# Credit /20: abstract hook 4, shared rule 5, subclasses 4,
# independent checks 5, evidence and reasoning 2.
if __name__ == "__main__":
    unittest.main()
