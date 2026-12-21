"""HW-036 · Time a reader call · 30 minutes, open-book
Due Tue May 11, 2027 by 11:59 p.m. CT.
Submit submissions/hw_036/hw_036.py with tests and notes in comments.

Time one successful synthetic read using a supplied clock. Assume clock()
returns integer nanoseconds in nondecreasing order. No live services.
"""
import unittest


def timed_read(code, read, clock):
    # TODO (12 min) Call clock, read(code), clock in that order. Return
    # (reader_result, elapsed_ms). Ticks 250 and 500250 mean 0.5 ms.
    # Keep fractional milliseconds. Let errors propagate immediately.
    raise NotImplementedError


class TimingTests(unittest.TestCase):
    # TODO (13 min) Use a fake clock. Verify values, arguments and exact
    # ordering, equal ticks and a timeout that prevents the second tick.
    def test_sequence(self):
        self.fail("Record calls and check the result")


# TODO (5 min) Explain what a real clock would add to this evidence
# and how to account for failed attempts in the summary.
if __name__ == "__main__":
    unittest.main()
