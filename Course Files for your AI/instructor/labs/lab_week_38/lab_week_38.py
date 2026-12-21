# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 38 lab · Meridian incident timeline
Saturday Sep 18, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_38.py with tests, results and a decision note in comments.

Use invented events (minute, sequence, token, event) with unique
integer sequence values. Windows are (start_minute, entries, outcomes,
bad) for five-minute intervals. Assume nonnegative counts, bad <= outcomes
and distinct final outcomes linked to eligible entries. Use lists only.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_38/lab_week_38.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_38/check_lab_week_38.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

EVENTS = [(9, 3, "A", "timeout"), (6, 2, "B", "ok"), (5, 1, "A", "start")]
WINDOWS = [(10, 50, 50, 1), (15, 100, 100, 2)]


# =====================================================================
# PART 1 · THE TIMELINE (15–20 min)


def timeline(events, token):
    # YOUR CODE: Return full matching tuples in increasing order of
    # (minute, sequence). Preserve inputs. Missing token gives [].
    return sorted((e for e in events if e[2] == token), key=lambda e: e[:2])


# =====================================================================
# PART 2 · RECOVERY (20–30 min)


def recovered(change, windows):
    # YOUR CODE: Expect exactly two rows already in time order.
    # Return True only if they start at change and change + 5, each
    # entry count matches its outcome count, and each has >= 50 entries
    # with <= 2 percent bad. Otherwise return False. Preserve inputs.
    # Example recovered(10, WINDOWS) should be True.
    if len(windows) != 2:
        return False
    for i, (start, entries, outcomes, bad) in enumerate(windows):
        if start != change + 5*i or entries != outcomes:
            return False
        if entries < 50 or 100*bad > 2*entries:
            return False
    return True


# =====================================================================
# PART 3 · YOUR TESTS (15–25 min)


class IncidentTests(unittest.TestCase):
    # YOUR CODE: replace test_incident with at least three test
    # methods. Include a tie, unrelated token, missing token, empty
    # windows, one window, gap, mismatched counts, too little traffic,
    # exact limit, excess failures and input preservation.
    # Run them with:  python3 lab_week_38.py -v
    def test_trace(self):
        rows = [(3,3,"A","end"), (2,2,"B","ok"), (3,1,"A","start"), (1,4,"A","in")]
        before = rows.copy()
        self.assertEqual(timeline(rows,"A"), [before[3],before[2],before[0]])
        self.assertEqual(timeline(rows,"C"), [])
        self.assertEqual(rows, before)

    def test_windows(self):
        a, b = (10,50,50,1), (15,100,100,2)
        windows = [a,b]
        self.assertTrue(recovered(10, windows))
        self.assertEqual(windows, [a,b])
        for rows in [[], [a], [a,b,b], [a,a], [a,(20,100,100,0)], [b,a]]:
            self.assertFalse(recovered(10, rows))

    def test_quality(self):
        for a in [(10,50,49,0), (10,49,49,0), (10,50,50,2)]:
            self.assertFalse(recovered(10, [a,(15,50,50,0)]))
        self.assertFalse(recovered(10, [(10,50,50,0),(15,100,100,3)]))


# =====================================================================
# PART 4 · RESULTS AND UPDATE (10–15 min)


# ANSWER: run python3 lab_week_38.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What timeline(EVENTS, "A") returned.
TIMELINE_A = [(5, 1, "A", "start"), (9, 3, "A", "timeout")]

# What recovered(10, WINDOWS) returned.
RECOVERED_AT_10 = True

# The new reader started at minute 4. Six of 60 visitors had bad
# outcomes from minute 5 to just before 10. The lead restored the prior
# reader at 10. Using EVENTS and WINDOWS, write a 100-word update
# covering impact, action, evidence, uncertainty and a follow-up owner
# and time. Omit individual tokens and visitor details.
UPDATE = """
Impact: six of sixty lookups had bad outcomes between minutes 5 and 10
after the new reader started at minute 4. Action: the lead restored the
previous reader at minute 10. Evidence: the event trace includes a
timeout, and both complete windows since then met the two percent limit,
with one bad outcome in fifty and two in one hundred. Uncertainty: the
cause is still unknown. Follow-up: at minute 25 the desk lead will
review the next window and compare traffic across versions.
"""


if __name__ == "__main__":
    unittest.main()
