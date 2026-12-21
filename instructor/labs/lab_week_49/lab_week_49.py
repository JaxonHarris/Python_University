# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 49 lab · Meridian decision rehearsal
Saturday Dec 4, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_49.py with tests, results and a decision note in comments.

Rehearse a fictional trial decision in memory. No real service, release
or messages. Mandatory checks are scope, appeal and fallback. Records map
check names to (version, result), with result "pass" or "fail". Assume
valid tuples. Missing or different-version records leave gaps. Ignore
unrelated checks. A fallback pass covers the previous reader on the
candidate's stored records. An independent menu is a separate option.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_49/lab_week_49.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_49/check_lab_week_49.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = {"scope": ("C", "fail"), "appeal": ("B", "pass"),
          "fallback": ("C", "pass")}


# =====================================================================
# PART 1 · THE REHEARSAL (25–35 min)


def rehearse(version, active, records):
    # YOUR CODE: Return (recommendation, sorted_failures, sorted_gaps).
    # If every mandatory check passes, return "review" for human decision.
    # For a proposal with issues, use "stop" on any failure, else "hold".
    # For an active trial with issues, use "recommend_restore" only when
    # fallback has a current pass. Otherwise use "contain_and_escalate".
    # Neither performs an action. Preserve inputs. Example for C, False,
    # SAMPLE gives ("stop", ["scope"], ["appeal"]).
    required = {"scope","appeal","fallback"}
    current = {k:r for k,(v,r) in records.items() if k in required and v == version}
    failures = sorted(k for k,r in current.items() if r == "fail")
    missing = sorted(required - current.keys())
    if not failures and not missing:
        action = "review"
    elif active:
        action = "recommend_restore" if current.get("fallback") == "pass" else "contain_and_escalate"
    else:
        action = "stop" if failures else "hold"
    return action, failures, missing


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class RehearsalTests(unittest.TestCase):
    # YOUR CODE: replace test_decision with at least three test
    # methods. Check all five recommendations, stale and missing
    # fallback, simultaneous failures and gaps, unrelated checks, both
    # phases with all passing, deterministic order and preservation.
    # Run them with:  python3 lab_week_49.py -v
    def test_phase(self):
        rows = {"scope":("C","fail"),"appeal":("B","pass"),"fallback":("C","pass")}
        before = rows.copy()
        self.assertEqual(rehearse("C",False,rows), ("stop",["scope"],["appeal"]))
        self.assertEqual(rehearse("C",True,rows), ("recommend_restore",["scope"],["appeal"]))
        self.assertEqual(rows,before)
        rows["fallback"] = ("B","pass")
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["scope"],["appeal","fallback"]))

    def test_missing(self):
        self.assertEqual(rehearse("C",False,{}), ("hold",[],["appeal","fallback","scope"]))
        rows = {"scope":("C","fail"), "appeal":("C","fail")}
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["appeal","scope"],["fallback"]))
        rows["fallback"] = ("C","fail")
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["appeal","fallback","scope"],[]))

    def test_review(self):
        rows = dict.fromkeys(["scope","appeal","fallback"], ("C","pass"))
        rows["extra"] = ("C","fail")
        for active in [True,False]:
            self.assertEqual(rehearse("C",active,rows), ("review",[],[]))


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# ANSWER: run python3 lab_week_49.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What rehearse("C", True, SAMPLE) returned.
ACTIVE_RESULT = ("recommend_restore", ["scope"], ["appeal"])

# In 100 words or fewer, rehearse a briefing for active C with SAMPLE.
BRIEFING = """
Version C is live and its scope check failed. The appeal evidence is for
version B, so it is a gap for C. The fallback check passed for C, which
covers the previous reader on C's stored records, so I recommend
restoring the previous reader. This is a recommendation, not an action:
the service lead decides. After a restore we would replay current
receipts through the previous reader and keep the appeal check open
until C has current evidence.
"""

# The lead then reveals the fallback report actually covers B. What
# does rehearse("C", True, ...) return with fallback ("B", "pass")?
REVISED_RESULT = ("contain_and_escalate", ["scope"], ["appeal", "fallback"])

# Update the advice: a reversible option, an owner and a recovery
# check, and what evidence changed the choice. 3 to 6 sentences.
UPDATED_ADVICE = """
The fallback pass turned out to cover B, not C, so there is no current
evidence that the previous reader works on C's stored records. That
changes the advice from recommending a restore to containing exposure
and escalating. A reversible option is to offer the independent menu and
desk access while C stays contained. The service lead owns verifying
that option, and the recovery check is replaying current receipts with
the previous reader. The appeal check remains open.
"""


if __name__ == "__main__":
    unittest.main()
