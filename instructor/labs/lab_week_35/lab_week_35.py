# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 35 lab · Meridian readiness review
Saturday Aug 28, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_35.py with tests, results and a decision note in comments.

Use only synthetic data. expected is a set of eligible integer IDs.
results is a dict mapping IDs to one (status, ms) tuple each. Assume
unique IDs, valid statuses and valid durations. "ok" means a correct
answer with a nonnegative integer duration. Other possible statuses are
"timeout", "rejected" and "unknown", each paired with None.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_35/lab_week_35.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_35/check_lab_week_35.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = {1: ("ok", 200), 2: ("rejected", None)}


# =====================================================================
# PART 1 · THE REVIEW (20–30 min)


def review(expected, results):
    # YOUR CODE: Return ("incomplete", None, None) if no eligible
    # requests or if IDs differ in either direction. Otherwise return
    # (decision, bad_count, signed_balance). Good requires "ok" within
    # 200 ms inclusive. The objective is at least 99.5 percent good.
    # Negative balance means "miss", zero means "hold", positive means
    # "ready". Preserve inputs. For {1, 2} and SAMPLE expect ("miss", 1, -1).
    if not expected or expected != results.keys():
        return "incomplete", None, None
    bad = sum(status != "ok" or ms > 200 for status, ms in results.values())
    balance = len(expected) // 200 - bad
    decision = "ready" if balance > 0 else "hold" if balance == 0 else "miss"
    return decision, bad, balance


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class ReviewTests(unittest.TestCase):
    # YOUR CODE: replace test_window with at least three test
    # methods. Check no traffic, swapped IDs, missing and extra results,
    # both sides of 200 ms and every failure status. Use a 400-request
    # window with zero through three failures. Verify inputs.
    # Run them with:  python3 lab_week_35.py -v
    def test_coverage(self):
        for ids, seen in [(set(), []), ({1}, [2]), ({1,2}, [1]), ({1}, [1,2])]:
            self.assertEqual(review(ids, dict.fromkeys(seen, ("ok",1))),
                             ("incomplete",None,None))

    def test_outcomes(self):
        results = {1:("ok",200), 2:("ok",201), 3:("timeout",None),
                   4:("rejected",None), 5:("unknown",None)}
        self.assertEqual(review(set(results), results), ("miss",4,-4))

    def test_balances(self):
        ids = set(range(400))
        for bad, decision in enumerate(["ready","ready","hold","miss"]):
            rows = dict.fromkeys(ids, ("ok",200))
            for i in range(bad):
                rows[i] = ("timeout",None)
            before = rows.copy()
            self.assertEqual(review(ids, rows), (decision,bad,2-bad))
            self.assertEqual(rows, before)
            self.assertEqual(ids, set(range(400)))


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# ANSWER: run python3 lab_week_35.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Of 400 eligible requests, 398 are known good, one timed out and one
# is missing. Best and worst failure counts, as (best, worst).
FAILURE_RANGE = (1, 2)

# The signed balance in each of those cases, as (best, worst).
BALANCE_RANGE = (1, 0)

# What review returns today, with the missing result left out.
TODAY_RESULT = ("incomplete", None, None)

# In 100 words or fewer, brief the director: best and worst failure
# counts, possible balances, today's release decision and the next
# check. Avoid personal data.
DIRECTOR_BRIEF = """
Of 400 eligible lookups, 398 are confirmed good, one timed out and one
has no recorded outcome. If the missing one was good, there is one
failure and one to spare; if it failed, there are two and none to spare.
Both cases meet the 99.5 percent objective, but the evidence is
incomplete, so today's decision is hold. Next, the service owner
reconciles the missing request with the outcome source and we rerun the
review.
"""


if __name__ == "__main__":
    unittest.main()
