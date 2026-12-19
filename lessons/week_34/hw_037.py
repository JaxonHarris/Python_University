"""HW-037 · Backlog trace · 30 minutes, open-book
Due Thu May 13, 2027 by 11:59 p.m. CT.
Submit submissions/hw_037/hw_037.py with tests and notes in comments.

Model an unlimited waiting line starting empty. Each tick serves up to
rate older requests before admitting all arrivals. No extra drain ticks.
Assume arrivals is a list of nonnegative integers and rate a positive int.
"""
import unittest


def trace(arrivals, rate):
    # TODO (12 min) Return (completed_total, list_of_end_depths).
    # Example [2, 0, 1] at rate 1 gives (2, [2, 1, 1]).
    # Preserve inputs. An empty trace has zero completions and no depths.
    raise NotImplementedError


class TraceTests(unittest.TestCase):
    # TODO (13 min) Test empty input, a final burst, idle ticks and two
    # workers. Verify the balance of completed and pending requests.
    def test_trace(self):
        self.fail("Write a hand-calculated trace")


# TODO (5 min) Give two equal-total traces with different peak depths.
# Explain why workers cannot save unused capacity.
if __name__ == "__main__":
    unittest.main()
