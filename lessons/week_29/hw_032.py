"""HW-032 · Batch result reconciliation · 30 minutes, open-book
Due Wed Apr 21, 2027 by 11:59 p.m. CT.
Submit submissions/hw_032/hw_032.py with tests and a short trace in comments.

Each worker returns (batch_id, subtotal). Assume unique expected string
IDs, nonnegative integer subtotals and well-formed tuples. Received
messages are a finite iterable, possibly a one-pass iterator. No live
workers are needed. Never modify inputs.
"""
import unittest


def reconcile(expected, messages):
    # TODO (12 min) Return a list of subtotals in the order of the
    # expected ID list. Raise ValueError for an unknown ID, any duplicate
    # message ID or any missing ID. Empty expected and no messages give [].
    # Example: ["B", "A"] with [("A", 0), ("B", 5)] gives [5, 0].
    raise NotImplementedError


class BatchTests(unittest.TestCase):
    # TODO (12 min) Check order, zero, one-pass input, empty, missing,
    # extra, duplicate, unchanged inputs and a duplicate hiding a missing ID.
    def test_pending(self):
        self.fail("Replace with your own cases")


# TODO (6 min) Explain why counting messages alone fails and why the
# coordinator should drain results before waiting on queue producers.
# Name two observations you need before declaring a batch complete.

if __name__ == "__main__":
    unittest.main()
