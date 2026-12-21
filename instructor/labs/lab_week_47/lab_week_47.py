# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 47 lab · Meridian evidence gate
Saturday Nov 20, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_47.py with tests, results and a decision note in comments.

Use fictional IDs only. required maps control IDs to responsible roles.
records maps each ID to at most one (version, role, result, evidence_id)
tuple of strings. Assume version and roles in the policy are nonempty.
The evidence ID points to an imagined report. Never open any documents.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_47/lab_week_47.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_47/check_lab_week_47.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

REQUIRED = {"scope": "content", "export": "data", "review": "desk"}
SAMPLE = {"scope": ("B", "content", "pass", "E1"),
          "export": ("B", "data", "fail", "E2"),
          "review": ("A", "desk", "pass", "E3")}


# =====================================================================
# PART 1 · THE EVIDENCE GATE (20–30 min)


def gate(version, required, records):
    # YOUR CODE: Reject empty required with ValueError.
    # Examine mandatory IDs only. Missing record, wrong version, wrong
    # role, blank evidence ID or result outside pass/fail is a gap.
    # A valid current fail is a failure. Return (decision, sorted_failed,
    # sorted_gaps). Any failure means "stop", otherwise gaps mean "hold",
    # otherwise "review". No automatic approval. Preserve inputs.
    # For B with REQUIRED and SAMPLE expect ("stop", ["export"], ["review"]).
    if not required:
        raise ValueError
    failed, gaps = [], []
    for key, owner in required.items():
        if key not in records:
            gaps.append(key)
            continue
        tested, role, result, evidence = records[key]
        if (tested != version or role != owner or not evidence.strip()
                or result not in ("pass","fail")):
            gaps.append(key)
        elif result == "fail":
            failed.append(key)
    decision = "stop" if failed else "hold" if gaps else "review"
    return decision, sorted(failed), sorted(gaps)


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class GateTests(unittest.TestCase):
    # YOUR CODE: replace test_gate with at least three test
    # methods. Check all outcomes, simultaneous failures and gaps, every
    # unusable evidence condition, empty policy, unrelated evidence,
    # deterministic order and preservation.
    # Run them with:  python3 lab_week_47.py -v
    def test_stop(self):
        required = dict(z="desk",d="desk",b="desk",a="desk")
        rows = {"z":("B","desk","fail","E1"),"d":("A","desk","pass","E2"),
                "b":("B","desk","fail","E3")}
        before = required.copy(),rows.copy()
        self.assertEqual(gate("B",required,rows), ("stop",["b","z"],["a","d"]))
        self.assertEqual((required,rows),before)

    def test_gaps(self):
        for record in [("A","desk","pass","E"),("B","other","pass","E"),
                       ("B","desk","pass","  "),("B","desk","unknown","E")]:
            self.assertEqual(gate("B",{"x":"desk"},{"x":record}), ("hold",[],["x"]))

    def test_ready(self):
        rows = {"x":("B","desk","pass","E"),"extra":("B","desk","fail","F")}
        self.assertEqual(gate("B",{"x":"desk"},rows), ("review",[],[]))
        with self.assertRaises(ValueError):
            gate("B",{},rows)


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# ANSWER: run python3 lab_week_47.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What gate("B", REQUIRED, SAMPLE) returned.
SAMPLE_RESULT = ("stop", ["export"], ["review"])

# In 100 words or fewer, brief the director on SAMPLE, naming the
# control owners, next checks and one risk remaining after valid passes.
DIRECTOR_BRIEF = """
Stop version B. The export control failed: the data owner should
investigate and rerun the approved-field test. The review control has
only evidence for version A, so the desk lead needs a challenge trace
for B. The scope control passed with current evidence from the content
owner. Even when every check passes, risks remain, for example a review
option that some visitors cannot reach, so passing evidence informs your
decision but does not make it.
"""

# Who can authorize a simulated trial? 1 to 2 sentences.
AUTHORIZER = """
Only the director can authorize a simulated trial, after weighing the
remaining risk. The gate only recommends.
"""


if __name__ == "__main__":
    unittest.main()
