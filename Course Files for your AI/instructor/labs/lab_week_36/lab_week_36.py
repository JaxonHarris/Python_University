# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 36 lab · Meridian recovery probe
Saturday Sep 4, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_36.py with tests, results and a decision note in comments.

Model one reader with ordered, sequential events. Times are nondecreasing
integer ticks. Each event is ("arrive", tick) or ("finish", tick, success)
with a Boolean outcome. Start closed. For simplicity allow only one call
in flight, even when closed. Every finish corresponds to one admitted
call. Assume valid streams. No clocks, sleeps or external services.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_36/lab_week_36.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_36/check_lab_week_36.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = [("arrive", 0), ("finish", 1, False), ("arrive", 2),
          ("finish", 3, False), ("arrive", 7), ("arrive", 8)]


# =====================================================================
# PART 1 · THE BREAKER (25–35 min)


def decisions(events):
    # YOUR CODE: Return one label per arrival. Use "normal" when
    # closed and idle. Two consecutive failures open the breaker for five
    # ticks from the second finish. Success clears the streak. Use "skip"
    # while busy or before expiry. Skips change nothing. At or after expiry
    # allow one "probe". Its success resets to closed. Its failure opens
    # for another five ticks from that finish. Preserve input events.
    # SAMPLE gives ["normal", "normal", "skip", "probe"].
    until = None
    busy = False
    streak = 0
    labels = []
    for event in events:
        kind, now = event[:2]
        if kind == "arrive":
            if busy or (until is not None and now < until):
                labels.append("skip")
            else:
                labels.append("probe" if until is not None else "normal")
                busy = True
        else:
            busy = False
            if event[2]:
                streak = 0
                until = None
            else:
                streak += 1
                if streak >= 2:
                    until = now + 5
    return labels


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class RecoveryTests(unittest.TestCase):
    # YOUR CODE: replace test_decisions with at least three test
    # methods. Test early and exact arrivals, two arrivals at expiry,
    # both probe outcomes, normal success between failures, a new
    # failure after recovery and preservation of the trace.
    # Run them with:  python3 lab_week_36.py -v
    def setUp(self):
        self.events = [("arrive",0), ("finish",1,False), ("arrive",2),
                       ("finish",3,False), ("arrive",7), ("arrive",8)]
        self.base = ["normal","normal","skip","probe"]

    def test_recover(self):
        rows = self.events + [("arrive",8), ("finish",9,True), ("arrive",10),
                              ("finish",11,False), ("arrive",12)]
        before = rows.copy()
        self.assertEqual(decisions(rows), self.base + ["skip","normal","normal"])
        self.assertEqual(rows, before)

    def test_reopen(self):
        rows = self.events + [("finish",11,False), ("arrive",15), ("arrive",16)]
        self.assertEqual(decisions(rows), self.base + ["skip","probe"])

    def test_reset(self):
        rows = [("arrive",0), ("arrive",0), ("finish",1,False),
                ("arrive",2), ("finish",3,True), ("arrive",4),
                ("finish",5,False), ("arrive",6)]
        self.assertEqual(decisions(rows), ["normal","skip","normal","normal","normal"])


# =====================================================================
# PART 3 · RESULTS AND REPORT (15–20 min)


# ANSWER: run python3 lab_week_36.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Extend SAMPLE with another arrival at tick 8, a successful finish at
# 9 and an arrival at 10. The labels decisions returns.
EXTENDED_LABELS = ["normal", "normal", "skip", "probe", "skip", "normal"]

# Skipped visitors in the extended trace.
SKIPPED = 2

# Admitted calls in the extended trace.
ADMITTED = 4

# Admitted calls still unresolved at the end.
UNRESOLVED = 1

# In 100 words or fewer, report skipped visitors, admitted calls,
# unresolved work and one limitation of the simulation. Treat skips as
# failed visitor lookups.
DIRECTOR_REPORT = """
In the extended trace six visitors arrived. Two were skipped while the
breaker was busy or open, which we count as failed lookups. Four calls
were admitted: two normal calls that failed, a probe at tick 8 that
succeeded and closed the breaker, and a normal call at tick 10 that has
not finished. One limitation is that the simulation allows only one call
at a time with invented ticks, so it cannot show how the breaker behaves
under concurrent traffic.
"""


if __name__ == "__main__":
    unittest.main()
