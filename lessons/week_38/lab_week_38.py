"""Pack 38 lab · Meridian incident timeline
Saturday Sep 11, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_38.py with tests, results and a decision note in comments.

Use invented events (minute, sequence, token, event) with unique
integer sequence values. Windows are (start_minute, entries, outcomes,
bad) for five-minute intervals. Assume nonnegative counts, bad <= outcomes
and distinct final outcomes linked to eligible entries. Use lists only.
"""
import unittest

EVENTS = [(9, 3, "A", "timeout"), (6, 2, "B", "ok"), (5, 1, "A", "start")]
WINDOWS = [(10, 50, 50, 1), (15, 100, 100, 2)]


def timeline(events, token):
    # TODO (15–20 min) Return full matching tuples in increasing order of
    # (minute, sequence). Preserve inputs. Missing token gives [].
    raise NotImplementedError


def recovered(change, windows):
    # TODO (20–30 min) Expect exactly two rows already in time order.
    # Return True only if they start at change and change + 5, each
    # entry count matches its outcome count, and each has >= 50 entries
    # with <= 2 percent bad. Otherwise return False. Preserve inputs.
    # Example recovered(10, WINDOWS) should be True.
    raise NotImplementedError


class IncidentTests(unittest.TestCase):
    # TODO (15–25 min) Include a tie, unrelated token, missing token,
    # empty windows, one window, gap, mismatched counts, too little traffic,
    # exact limit, excess failures and input preservation.
    def test_incident(self):
        self.fail("Use a separate expectation for each condition")


# TODO (10–15 min) Record results. The new reader started at minute 4.
# Six of 60 visitors had bad outcomes from minute 5 to just before 10.
# The lead restored the prior reader at 10. Use EVENTS and WINDOWS in a
# 100-word update covering impact, action, evidence, uncertainty and a
# follow-up owner and time. Omit individual tokens and visitor details.
if __name__ == "__main__":
    unittest.main()
