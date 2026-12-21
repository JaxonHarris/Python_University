# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 42 lab · Meridian FAQ routing baseline
Saturday Oct 16, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_42.py with tests, results and a decision note in comments.

Use only synthetic requests split into a list of menu phrases. No free
text storage or external contact. Normalize each phrase by casefolding
and collapsing whitespace as in HW-045. Do not remove punctuation.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_42/lab_week_42.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_42/check_lab_week_42.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from copy import deepcopy
from unittest.mock import Mock

ROUTES = {"hours": "H", "opening times": "H", "map": "L", "directions": "L"}
CASES = [(["Hours"], "H"), (["map", "directions"], "L"),
         (["map", "hours"], "DESK"), (["renew"], "DESK"),
         (["when open"], "H"), (["map", "renew"], "DESK")]


# =====================================================================
# PART 1 · THE ROUTER (15–20 min)


def route(phrases):
    # YOUR CODE: Return a page ID only for a nonempty list in
    # which every phrase is known and all point to the same page.
    # Otherwise return "DESK". Example ["HOURS", "opening times"] gives H.
    choices = {ROUTES.get(" ".join(text.casefold().split())) for text in phrases}
    if len(choices) != 1 or None in choices:
        return "DESK"
    return next(iter(choices))


# =====================================================================
# PART 2 · EVALUATION (15–20 min)


def evaluate(cases, router):
    # YOUR CODE: Call the supplied router once per phrase list.
    # Return (automatic, wrong_automatic, offers). Any non-DESK result
    # is automatic and wrong if it differs from the expected label.
    # Count each DESK result as one offer. Preserve inputs. No raw text
    # in the returned tuple. Empty cases give (0, 0, 0).
    automatic = wrong = offers = 0
    for phrases, expected in cases:
        result = router(phrases)
        if result == "DESK":
            offers += 1
        else:
            automatic += 1
            wrong += result != expected
    return automatic, wrong, offers


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class RoutingTests(unittest.TestCase):
    # YOUR CODE: replace test_routes with at least three test
    # methods. Check same-page aliases, blanks, unknown with known,
    # conflicting choices in both orders, repeated choices, the case
    # list, a deliberately wrong router and an all-DESK router.
    # Run them with:  python3 lab_week_42.py -v
    def test_routes(self):
        self.assertEqual(route(["HOURS"," opening   Times "]), "H")
        self.assertEqual(route(["map","map"]), "L")
        for tags in [[],[""],["hours",""],["hours","map"],["map","hours"],
                     ["renew","map"],["map?"],["other"]]:
            self.assertEqual(route(tags), "DESK")

    def test_sample(self):
        cases = [(["Hours"],"H"),(["map","directions"],"L"),(["map","hours"],"DESK"),
                 (["renew"],"DESK"),(["when open"],"H"),(["map","renew"],"DESK")]
        before = deepcopy(cases)
        self.assertEqual(evaluate(cases,route), (2,0,4))
        self.assertEqual(evaluate(cases,lambda _: "DESK"), (0,0,6))
        self.assertEqual(cases,before)

    def test_errors(self):
        reader = Mock(side_effect=["L","H","DESK"])
        rows = [(["hours"],"H"),(["renew"],"DESK"),(["map"],"L")]
        self.assertEqual(evaluate(rows,reader), (2,2,1))
        self.assertEqual(reader.call_count, 3)
        self.assertEqual(evaluate([],reader), (0,0,0))


# =====================================================================
# PART 4 · RESULTS AND RECOMMENDATION (10–20 min)


# ANSWER: run python3 lab_week_42.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What evaluate(CASES, route) returned.
RULE_COUNTS = (2, 0, 4)

# What evaluate(CASES, lambda phrases: "DESK") returned.
DESK_COUNTS = (0, 0, 6)

# The fallback message a visitor sees when the rule offers the desk.
# 1 to 2 sentences.
FALLBACK_MESSAGE = """
Please choose the library desk option for help with this question.
"""

# In 80 words or fewer, recommend what to do. Compare the rule with
# always offering the desk, explain why offers do not measure actual
# staff workload and what evidence is missing before considering a
# learned model.
RECOMMENDATION = """
The rule routes two of six cases correctly and offers the desk four
times, against six offers when we always refer. One valid hours request
goes unrecognized. Offers do not measure workload, because visitors may
decline and each contact takes a different amount of staff time. Before
considering a learned model, compare both approaches on new labeled
examples, including ambiguous requests.
"""


if __name__ == "__main__":
    unittest.main()
