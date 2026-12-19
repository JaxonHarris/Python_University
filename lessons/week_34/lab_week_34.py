"""Pack 34 lab · Meridian queue limits
Saturday Aug 14, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_34.py with tests, results and a decision note in comments.

Use synthetic lists of strings. Each character is a unique request ID.
One worker completes the oldest waiting request at the start of each tick,
if possible. Admit arrivals in listed order up to the waiting limit.
Reject excess arrivals immediately. Start empty and stop with the last
given tick. Limit is a nonnegative integer. Do not change the inputs.
"""
from collections import deque
import unittest

BURST = ["ABC", "D", "", "", ""]


def simulate(batches, limit):
    # TODO (20–30 min) Return (completed, rejected, pending).
    # completed lists (ID, ticks_waited) pairs in departure order.
    # rejected and pending list IDs in rejection and FIFO order respectively.
    # Example ["AB", "C"] at limit 1 gives ([("A", 1)], ["B"], ["C"]).
    raise NotImplementedError


class QueueTests(unittest.TestCase):
    # TODO (25–35 min) Test zero space, exact fit, a full line receiving
    # arrivals after service, multiple ticks of waiting, surviving pending
    # work, no arrivals and conservation of IDs. Check BURST at 1 and 3.
    def test_queue(self):
        self.fail("Check order as well as counts")


# TODO (15–25 min) Record results. Report both limits for BURST to the
# director in 100 words. Compare rejected counts and maximum completed
# waits. Can either accept everyone with no wait above two ticks?
# Propose one change to investigate without promising it will succeed.
if __name__ == "__main__":
    unittest.main()
