"""Pack 36 lab · Meridian recovery probe
Saturday Aug 28, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_36.py with tests, results and a decision note in comments.

Model one reader with ordered, sequential events. Times are nondecreasing
integer ticks. Each event is ("arrive", tick) or ("finish", tick, success)
with a Boolean outcome. Start closed. For simplicity allow only one call
in flight, even when closed. Every finish corresponds to one admitted
call. Assume valid streams. No clocks, sleeps or external services.
"""
import unittest

SAMPLE = [("arrive", 0), ("finish", 1, False), ("arrive", 2),
          ("finish", 3, False), ("arrive", 7), ("arrive", 8)]


def decisions(events):
    # TODO (25–35 min) Return one label per arrival. Use "normal" when
    # closed and idle. Two consecutive failures open the breaker for five
    # ticks from the second finish. Success clears the streak. Use "skip"
    # while busy or before expiry. Skips change nothing. At or after expiry
    # allow one "probe". Its success resets to closed. Its failure opens
    # for another five ticks from that finish. Preserve input events.
    # SAMPLE gives ["normal", "normal", "skip", "probe"].
    raise NotImplementedError


class RecoveryTests(unittest.TestCase):
    # TODO (20–35 min) Test early and exact arrivals, two arrivals at
    # expiry, both probe outcomes, normal success between failures,
    # a new failure after recovery and preservation of the trace.
    def test_decisions(self):
        self.fail("Test ordered events")


# TODO (15–20 min) Record results. Extend SAMPLE with another arrival
# at tick 8, a successful finish at 9 and an arrival at 10. In 100 words
# report skipped visitors, admitted calls, unresolved work and one
# limitation of the simulation. Treat skips as failed visitor lookups.
if __name__ == "__main__":
    unittest.main()
