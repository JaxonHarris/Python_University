"""Pack 23 lab · Meridian release evidence
Saturday May 29, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_23.py with tests, observed results and a decision in comments.

Use only these synthetic records. Do not access real packages, credentials
or services. Each blob stands for a complete file. The trusted digest in
each tuple represents an independently reviewed test record in this model.
The provenance flag represents an external review already performed.
You are not implementing signatures or authorizing distribution.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_23/lab_week_23.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_23/check_lab_week_23.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from hashlib import sha256
import unittest

ACCEPTED = {("py3", "none", "any"), ("cp312", "cp312", "win_amd64")}
TESTED = sha256(b"notice-v1").hexdigest()
# Fields: wheel name, candidate bytes, tested digest, provenance result,
# destination, set of included paths. All wheel names have a .whl suffix
# and one simple Python, ABI and platform tag each. No compressed tags.
CANDIDATES = [
    ("desk-1-py3-none-any.whl", b"notice-v1", TESTED, True,
     "internal", {"LICENSE", "desk.py"}),
    ("desk-2-cp312-cp312-win_amd64.whl", b"notice-v2", TESTED, True,
     "internal", {"LICENSE", "desk.py"}),
    ("desk-3-py3-none-linux_x86_64.whl", b"notice-v1", TESTED, False,
     "public", {"desk.py"}),
]


# =====================================================================
# PART 1 · WHEEL TAGS (10 min)


def tags(name):
    # TODO YOUR CODE: Return a tuple of the last three fields without
    # the file extension. A build number may appear before these fields.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE REVIEW (25 min)


def review(records, accepted):
    # TODO YOUR CODE: Return (filename, sorted_list_of_reasons) tuples
    # sorted by filename. Filenames are unique. Include every candidate.
    # Report all applicable labels exactly once:
    # "target"       tag triple absent from accepted
    # "digest"       SHA-256 hex of bytes differs from tested digest
    # "provenance"   result is anything other than the Boolean True
    # "destination"  destination differs from "internal"
    # "license"      policy requires the exact path "LICENSE"
    # Preserve inputs. An empty list of reasons means ready for review.
    # Example: a matching candidate sent to "public" with every other
    # check satisfied has the single reason ["destination"].
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (25 min)


class ReleaseTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Include clean, changed bytes, mixed tag triple, several
    # simultaneous failures, numeric 1 as a result, a build number,
    # empty input, sorted output and input preservation.
    # Run them with:  python3 lab_week_23.py -v
    def test_pending(self):
        self.fail("Replace with independent expected results")


# =====================================================================
# PART 4 · DECISION RECORD (15 min)


# TODO ANSWER: run python3 lab_week_23.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What review(CANDIDATES, ACCEPTED) returned.
CANDIDATE_RESULTS = ...

# The decision for each candidate, one sentence each.
DECISIONS = {
    "desk-1-py3-none-any.whl": ...,
    "desk-2-cp312-cp312-win_amd64.whl": ...,
    "desk-3-py3-none-linux_x86_64.whl": ...,
}

# The limits of the digest and path checks. 2 to 4 sentences.
CHECK_LIMITS = """

"""

# Who reviews, and what new evidence is required after a rebuild?
# 1 to 3 sentences.
REBUILD_EVIDENCE = """

"""

# Compare the internal and public release paths. 2 to 4 sentences.
PATH_COMPARISON = """

"""


if __name__ == "__main__":
    unittest.main()
