"""HW-040 · Replay a ticket request · 30 minutes, open-book
Due Thu May 27, 2027 by 11:59 p.m. CT.
Submit submissions/hw_040/hw_040.py with tests and notes in comments.

A fictional desk assigns one ticket number per intended request.
Use an in-memory dictionary mapping key to (branch, number).
Assume string keys, string branches and consecutive numbers from one.
"""
import unittest


def ticket(ledger, key, branch):
    # TODO (12 min) For a new key, store and return the next number
    # (len(ledger) + 1). For a replay return the recorded number.
    # Raise ValueError on a changed branch without altering the ledger.
    # With an empty ledger, K1 at Bay gets 1 on both deliveries.
    raise NotImplementedError


class TicketTests(unittest.TestCase):
    # TODO (13 min) Test two distinct keys at one branch, an older
    # replay after another request and a conflict. Check stored state.
    def test_ticket(self):
        self.fail("Check both replies and the ledger")


# TODO (5 min) Explain why deriving a key only from branch is unsafe.
if __name__ == "__main__":
    unittest.main()
