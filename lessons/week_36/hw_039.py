"""HW-039 · A second read · 30 minutes, open-book
Due Fri May 21, 2027 by 11:59 p.m. CT.
Submit submissions/hw_039/hw_039.py with tests and notes in comments.

Plan a read-only lookup using a deterministic fixture. read(limit_ms)
returns (status, elapsed_ms) with status "ok", "timeout" or "invalid"
and nonnegative integer elapsed time. It may report a late return.
Assume positive integer budget and nonnegative integer pause, both in ms.
"""
import unittest
from unittest.mock import Mock


def lookup(read, budget, pause):
    # TODO (15 min) Call once with budget. Retry only a timeout, at most
    # once, with budget minus elapsed time and pause, only if positive.
    # No sleeping. Return True only for "ok" within the supplied limit
    # inclusive. Example timeout at 130, pause 20, success in 50 with
    # budget 200 gives True. Propagate unexpected reader exceptions.
    raise NotImplementedError


class LookupTests(unittest.TestCase):
    # TODO (10 min) Check calls and results for exact and late success,
    # no time left, invalid status ("invalid") and two timeouts.
    def test_lookup(self):
        self.fail("Use scripted results and check arguments")


# TODO (5 min) Explain why checking elapsed time cannot halt a blocked call.
if __name__ == "__main__":
    unittest.main()
