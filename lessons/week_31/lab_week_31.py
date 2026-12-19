"""Pack 31 lab · Branch availability service
Saturday Jul 24, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_31.py with tests, results and a decision note in comments.

Use in-memory fixtures only. A trusted directory supplies a branch code.
read(code) returns a dict or raises TimeoutError. The required free field
must be an exact nonnegative integer. Other fields can change at any time.
"""
import unittest
from unittest.mock import Mock

SAMPLE = {"free": 2, "note": "staff planning"}


def classify(row):
    # TODO (10 min) Pure rule. Return "space" for a positive count,
    # "full" for zero, "unknown" for missing or invalid counts.
    raise NotImplementedError


def display(code, read):
    # TODO (15 min) Read once. Return a fresh dict with exactly branch
    # and state. For Bay and SAMPLE expect {"branch":"Bay", "state":"space"}.
    # On TimeoutError use "unknown". Propagate other reader exceptions.
    # Preserve inputs and keep raw data out of logs and replies.
    raise NotImplementedError


class DisplayTests(unittest.TestCase):
    # TODO (25–40 min) Assert complete replies for positive, zero, missing,
    # negative and Boolean counts. Add an unexpected field, check input
    # preservation, simulate timeout and a different reader exception.
    # Check calls and arguments. Verify consecutive replies are independent.
    def test_display(self):
        self.fail("Add synthetic cases")


# TODO (10–25 min) Record results. In 80 words or fewer, tell the director
# why the sign may say unknown, its cost, and a minimal diagnostic signal.
if __name__ == "__main__":
    unittest.main()
