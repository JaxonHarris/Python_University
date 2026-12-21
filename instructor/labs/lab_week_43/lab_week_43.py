# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 43 lab · Meridian evidence desk
Saturday Oct 23, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_43.py with tests, results and a decision note in comments.

Use only synthetic public notices. Each tuple contains a unique source
ID, branch, topic, approval flag, inclusive start, exclusive end and
standardized nonempty value. Assume valid intervals, Boolean approval
and nonempty exact branch and topic strings. Never change the input list.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_43/lab_week_43.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_43/check_lab_week_43.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from datetime import date
import unittest

DAY = date(2027, 6, 21)
END = date(2027, 7, 1)
NOTICES = [("N2", "Bay", "closing", True, DAY, END, "18:00"),
           ("N1", "Bay", "closing", True, DAY, END, "18:00"),
           ("N3", "Hill", "closing", True, DAY, END, "17:00")]


# =====================================================================
# PART 1 · THE LOOKUP (20–30 min)


def lookup(notices, branch, topic, day):
    # YOUR CODE: Require exact branch AND topic, approval and
    # effective date. Return ("answer", value, sorted_supporting_ids)
    # for one distinct eligible value. With no evidence return
    # ("missing", None, []). On disagreement return ("conflict", None, []).
    # For Bay closing on DAY expect ("answer", "18:00", ["N1", "N2"]).
    evidence = {}
    for key, site, subject, approved, start, end, value in notices:
        if site == branch and subject == topic and approved and start <= day < end:
            evidence[key] = value
    if not evidence:
        return "missing", None, []
    if len(set(evidence.values())) > 1:
        return "conflict", None, []
    return "answer", next(iter(evidence.values())), sorted(evidence)


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class EvidenceTests(unittest.TestCase):
    # YOUR CODE: replace test_evidence with at least three test
    # methods. Check wrong topic and branch, dates, draft, no match,
    # agreement, a minority disagreement, reordered sources and
    # preservation. Ensure ineligible records cannot appear in
    # citations.
    # Run them with:  python3 lab_week_43.py -v
    def setUp(self):
        self.day = date(2027,6,21)
        self.end = date(2027,7,1)
        self.rows = [(k,"Bay","closing",True,self.day,self.end,"18:00") for k in ["N2","N1"]]

    def test_scope(self):
        rows = self.rows + [
            ("N3","Hill","closing",True,self.day,self.end,"17:00"),
            ("N4","Bay","returns",True,self.day,self.end,"18:00"),
            ("N5","Bay","closing",False,self.day,self.end,"18:00")]
        before = rows.copy()
        expected = ("answer","18:00",["N1","N2"])
        self.assertEqual(lookup(rows,"Bay","closing",self.day),expected)
        self.assertEqual(lookup(rows[::-1],"Bay","closing",self.day),expected)
        self.assertEqual(rows,before)

    def test_dates(self):
        for day in [date(2027,6,20),self.end]:
            self.assertEqual(lookup(self.rows,"Bay","closing",day),("missing",None,[]))
        self.assertEqual(lookup(self.rows,"Bay","address",self.day),("missing",None,[]))

    def test_conflict(self):
        self.rows.append(("N6","Bay","closing",True,self.day,self.end,"17:00"))
        self.assertEqual(lookup(self.rows,"Bay","closing",self.day),("conflict",None,[]))


# =====================================================================
# PART 3 · RESULTS AND MESSAGES (15–20 min)


# ANSWER: run python3 lab_week_43.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What lookup(NOTICES, "Bay", "closing", DAY) returned.
BAY_RESULT = ("answer", "18:00", ["N1", "N2"])

# A visitor message using the supported fact and its source IDs.
# 1 to 2 sentences.
VISITOR_MESSAGE = """
Bay closes at 18:00 on June 21, 2027, according to notices N1 and N2.
"""

# Add an eligible conflicting notice, for example
# ("N4", "Bay", "closing", True, DAY, END, "17:00"), and record
# what the same lookup returns.
CONFLICT_RESULT = ("conflict", None, [])

# The fallback message for that conflict. 1 to 2 sentences.
FALLBACK_MESSAGE = """
Our notices disagree about Bay's closing time today, so please confirm
it with the library desk.
"""

# In 80 words or fewer, explain to the owner why counting votes or
# adding a claim about returns would be risky.
OWNER_NOTE = """
Counting votes is risky because duplicated or copied notices can outvote
a single correct one, and a majority says nothing about which notice is
approved and current. A conflict should go to a person instead. Adding a
claim about returns would also be risky: no eligible notice covers
returns, so the answer would state something our evidence does not
support.
"""


if __name__ == "__main__":
    unittest.main()
