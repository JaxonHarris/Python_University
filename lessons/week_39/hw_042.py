"""HW-042 · Timeout rehearsal · 30 minutes, open-book
Due Thu Jun 3, 2027 by 11:59 p.m. CT.
Submit submissions/hw_042/hw_042.py with tests and notes in comments.

Test the following fictional service without changing it. Use only
unittest and patch.object on your own Source instance. No files or traffic.
"""
import unittest
from unittest.mock import patch


class Source:
    def read(self, code):
        return 1


def display(source, code):
    try:
        free = source.read(code)
    except TimeoutError:
        return "unknown"
    return "space" if free else "full"


class RehearsalTests(unittest.TestCase):
    # TODO (20 min) For branch Bay, patch read to return zero, raise
    # TimeoutError and raise ValueError in separate contexts. Assert the
    # exact reply or exception and one correctly targeted call in each.
    def test_reader(self):
        self.fail("Replace with controlled failure cases")


# TODO (5 min) Verify ordinary behavior is restored after a raised error.
# TODO (5 min) Explain why patching display itself would weaken the test.
if __name__ == "__main__":
    unittest.main()
