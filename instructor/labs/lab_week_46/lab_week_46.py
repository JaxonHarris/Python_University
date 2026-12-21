# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 46 lab · Meridian review history
Saturday Nov 13, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_46.py with tests, results and a decision note in comments.

All events are simulated and already in order. Each list describes one
offered case. A request enters queued, then assign enters assigned.
From assigned, confirm or correct produces a decision. Alternatively,
escalate enters escalated, where only lead_confirm or lead_correct may
produce a decision. Confirmations enter confirmed and corrections enter
corrected. Stop at the decision for this exercise. Explanation delivery
is tracked separately outside this model. No contacts or real records.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_46/lab_week_46.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_46/check_lab_week_46.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from copy import deepcopy


MOVES = {("offered","request"):"queued", ("queued","assign"):"assigned",
         ("assigned","escalate"):"escalated", ("assigned","confirm"):"confirmed",
         ("assigned","correct"):"corrected", ("escalated","lead_confirm"):"confirmed",
         ("escalated","lead_correct"):"corrected"}


# =====================================================================
# PART 1 · THE STATE MACHINE (20–30 min)


def state(events):
    # YOUR CODE: Start at "offered". Return the exact last state.
    # Empty history stays offered. Reject any unlisted transition with
    # ValueError, including events after a decision. Example
    # ["request", "assign", "escalate", "lead_correct"] gives "corrected".
    current = "offered"
    for event in events:
        if (current,event) not in MOVES:
            raise ValueError
        current = MOVES[current,event]
    return current


# =====================================================================
# PART 2 · THE SUMMARY (15–20 min)


def summary(histories):
    # YOUR CODE: Input is a dict of synthetic case IDs to event lists.
    # Return (decided, corrected, unresolved, fraction). Unresolved counts
    # queued, assigned and escalated. Exclude unaccepted offers. Fraction
    # is corrected / decided or None if no decisions. Propagate invalid
    # histories. Preserve all inputs. Return no tokens or raw text.
    latest = [state(events) for events in histories.values()]
    corrected = latest.count("corrected")
    decided = corrected + latest.count("confirmed")
    pending = len(latest) - decided - latest.count("offered")
    return decided, corrected, pending, corrected / decided if decided else None


# =====================================================================
# PART 3 · YOUR TESTS (15–25 min)


class HistoryTests(unittest.TestCase):
    # YOUR CODE: replace test_history with at least three test
    # methods. Test both lead decisions, ordinary decisions, pending
    # cases, repeated and out-of-order events, unaccepted offers, empty
    # input, no decisions and preservation.
    # Run them with:  python3 lab_week_46.py -v
    def test_paths(self):
        base = ["request","assign"]
        for event, label in [("confirm","confirmed"),("correct","corrected")]:
            self.assertEqual(state(base+[event]),label)
            self.assertEqual(state(base+["escalate","lead_"+event]),label)
        self.assertEqual(state([]),"offered")
        self.assertEqual(state(["request"]),"queued")
        self.assertEqual(state(base),"assigned")
        self.assertEqual(state(base+["escalate"]),"escalated")

    def test_invalid(self):
        base = ["request","assign"]
        for events in [["request","request"],["assign"],base+["lead_confirm"],
                       base+["escalate","correct"],base+["confirm","correct"]]:
            with self.assertRaises(ValueError):
                summary({"X":events})

    def test_counts(self):
        base = ["request","assign"]
        rows = {"A":[],"B":["request"],"C":base,"D":base+["escalate"]}
        before = deepcopy(rows)
        self.assertEqual(summary({}),(0,0,0,None))
        self.assertEqual(summary(rows),(0,0,3,None))
        self.assertEqual(rows,before)
        rows.update(E=base+["confirm"],F=base+["escalate","lead_correct"])
        self.assertEqual(summary(rows),(2,1,3,0.5))


# =====================================================================
# PART 4 · RESULTS AND NOTE (10–15 min)


# ANSWER: run python3 lab_week_46.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# summary for six cases: three corrections, one confirmation and two
# escalations still waiting.
SCENARIO_SUMMARY = (4, 3, 2, 0.75)

# In 80 words or fewer, write a note about three corrections, one
# confirmation and two escalations still waiting. Include a follow-up
# owner and an independent check, and explain why these cases cannot
# establish the error rate for all lookups.
CORRECTIONS_NOTE = """
Staff changed three of the four decided challenges and confirmed one;
two escalations still wait for the lead. These are cases visitors chose
to challenge, so they cannot show the error rate for all lookups. As a
follow-up, the service analyst will review an independently labeled
sample of unchallenged lookups before anyone proposes a change.
"""


if __name__ == "__main__":
    unittest.main()
