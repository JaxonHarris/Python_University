# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 45 lab · Meridian monitoring review
Saturday Nov 6, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_45.py with tests, results and a decision note in comments.

Use only fictional counts from two consecutive weeks. A window is a dict
mapping channel to (offers, total). Assume exact integers with
0 <= offers <= total and keys drawn from "web" and "kiosk".
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_45/lab_week_45.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_45/check_lab_week_45.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from fractions import Fraction
import unittest

BEFORE = {"web": (8,80), "kiosk": (8,20)}
AFTER = {"web": (2,20), "kiosk": (32,80)}


# =====================================================================
# PART 1 · THE MONITOR (20–30 min)


def monitor(before, after):
    # YOUR CODE: Return both channels mapped to (label, delta).
    # Missing key or zero total in either week gives ("missing", None).
    # Otherwise delta is the exact Fraction for later rate minus earlier
    # rate, in units of one. Use "sparse" if either total is below 20.
    # With adequate counts, an increase >= 1/10 gives "review", else
    # "stable". Keep the delta even for sparse cases. Preserve inputs.
    result = {}
    for name in ("web","kiosk"):
        first, n = before.get(name,(0,0))
        last, m = after.get(name,(0,0))
        if not n or not m:
            result[name] = ("missing",None)
            continue
        delta = Fraction(last,m) - Fraction(first,n)
        if min(n,m) < 20:
            label = "sparse"
        elif delta >= Fraction(1,10):
            label = "review"
        else:
            label = "stable"
        result[name] = label, delta
    return result


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class MonitorTests(unittest.TestCase):
    # YOUR CODE: replace test_monitor with at least three test
    # methods. Check exact and below thresholds, decreases, 19 versus 20
    # observations, missing and zero totals, preservation and both
    # supplied windows. A rise from 2/20 to 4/20 is "review".
    # Run them with:  python3 lab_week_45.py -v
    def test_boundary(self):
        for a,b,label,d in [((2,20),(4,20),"review",Fraction(1,10)),
                            ((2,20),(7,40),"stable",Fraction(3,40)),
                            ((4,20),(2,20),"stable",Fraction(-1,10)),
                            ((0,19),(4,20),"sparse",Fraction(1,5)),
                            ((0,20),(19,19),"sparse",Fraction(1))]:
            self.assertEqual(monitor({"web":a},{"web":b})["web"],(label,d))

    def test_missing(self):
        absent = {"web":("missing",None),"kiosk":("missing",None)}
        self.assertEqual(monitor({},{}),absent)
        self.assertEqual(monitor({"web":(0,0),"kiosk":(1,20)},{"web":(1,20)}),absent)
        self.assertEqual(monitor({"web":(1,20)},{"web":(0,0)}),absent)

    def test_mix(self):
        a = {"web":(8,80),"kiosk":(8,20)}
        b = {"web":(2,20),"kiosk":(32,80)}
        before = a.copy(),b.copy()
        self.assertEqual(monitor(a,b), {"web":("stable",Fraction(0)),
                                        "kiosk":("stable",Fraction(0))})
        self.assertEqual((a,b),before)


# =====================================================================
# PART 3 · RESULTS AND EXPLANATION (20–25 min)


# ANSWER: run python3 lab_week_45.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What monitor(BEFORE, AFTER) returned for each channel, with the
# delta written as text the way str() prints it, for example
# ("review", "1/10").
CHANNEL_RESULTS = {"web": ("stable", "0"), "kiosk": ("stable", "0")}

# Pooled referrals for BEFORE, as (offers, total).
POOLED_BEFORE = (16, 100)

# Pooled referrals for AFTER, as (offers, total).
POOLED_AFTER = (34, 100)

# In 100 words or fewer, explain any difference between pooled and
# channel findings, one limitation of channel-only evidence and a
# concrete check before changing the router. Use counts, no visitor text.
EXPLANATION = """
Pooled offers rose from 16 of 100 to 34 of 100, yet each channel stayed
level: web at ten percent and kiosk at forty percent. The pooled rise
comes from the mix, because kiosk traffic grew from 20 to 80 requests
while web fell. Channel results alone cannot show whether the referrals
were correct. Before changing the router, verify that requests are
tagged with the right channel and independently label a matched sample
to judge accuracy.
"""


if __name__ == "__main__":
    unittest.main()
