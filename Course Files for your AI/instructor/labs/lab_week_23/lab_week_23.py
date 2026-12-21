# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
from copy import deepcopy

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
    # YOUR CODE: Return a tuple of the last three fields without
    # the file extension. A build number may appear before these fields.
    return tuple(name.removesuffix(".whl").rsplit("-", 3)[1:])


# =====================================================================
# PART 2 · THE REVIEW (25 min)


def review(records, accepted):
    # YOUR CODE: Return (filename, sorted_list_of_reasons) tuples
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
    rows = []
    for name, blob, tested, trusted, destination, paths in records:
        reasons = []
        if tags(name) not in accepted:
            reasons.append("target")
        if sha256(blob).hexdigest() != tested:
            reasons.append("digest")
        if trusted is not True:
            reasons.append("provenance")
        if destination != "internal":
            reasons.append("destination")
        if "LICENSE" not in paths:
            reasons.append("license")
        rows.append((name, sorted(reasons)))
    return sorted(rows)


# =====================================================================
# PART 3 · YOUR TESTS (25 min)


class ReleaseTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Include clean, changed bytes, mixed tag triple, several
    # simultaneous failures, numeric 1 as a result, a build number,
    # empty input, sorted output and input preservation.
    # Run them with:  python3 lab_week_23.py -v
    def setUp(self):
        self.accepted = {("py3", "none", "any"), ("cp312", "cp312", "win_amd64")}
        self.name = "map-1-py3-none-any.whl"
        self.digest = sha256(b"v1").hexdigest()

    def row(self, name=None, blob=b"v1", trusted=True):
        return (name or self.name, blob, self.digest, trusted, "internal", {"LICENSE"})

    def test_tags(self):
        self.assertEqual(tags("map-1-4-cp312-cp312-win_amd64.whl"),
                         ("cp312", "cp312", "win_amd64"))

    def test_order(self):
        other = "annex-2-py3-none-any.whl"
        records = [self.row(), self.row(other, b"v2")]
        before = deepcopy((records, self.accepted))
        self.assertEqual(review(records, self.accepted),
                         [(other, ["digest"]), (self.name, [])])
        self.assertEqual((records, self.accepted), before)

    def test_numeric(self):
        self.assertEqual(review([self.row(trusted=1)], self.accepted),
                         [(self.name, ["provenance"])])

    def test_mixed(self):
        name = "map-1-cp312-none-win_amd64.whl"
        self.assertEqual(review([self.row(name)], self.accepted), [(name, ["target"])])

    def test_combined(self):
        name = "map-1-py3-none-other.whl"
        bad = (name, b"x", self.digest, False, "public", {"LICENSE.old"})
        self.assertEqual(review([bad], self.accepted),
                         [(name, ["destination", "digest", "license", "provenance", "target"])])

    def test_empty(self):
        self.assertEqual(review([], self.accepted), [])


# =====================================================================
# PART 4 · DECISION RECORD (15 min)


# ANSWER: run python3 lab_week_23.py -v and record what you saw.
TESTS_RUN = 6   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What review(CANDIDATES, ACCEPTED) returned.
CANDIDATE_RESULTS = [
    ("desk-1-py3-none-any.whl", []),
    ("desk-2-cp312-cp312-win_amd64.whl", ["digest"]),
    ("desk-3-py3-none-linux_x86_64.whl",
     ["destination", "license", "provenance", "target"]),
]

# The decision for each candidate, one sentence each.
DECISIONS = {
    "desk-1-py3-none-any.whl": "Ready for human review: every check passed.",
    "desk-2-cp312-cp312-win_amd64.whl":
        "Hold: its bytes differ from the tested file, so it needs a new test.",
    "desk-3-py3-none-linux_x86_64.whl":
        "Hold: wrong target, no provenance, public destination and no LICENSE.",
}

# The limits of the digest and path checks. 2 to 4 sentences.
CHECK_LIMITS = """
A matching digest only proves that the bytes equal the bytes that were
tested; it says nothing about whether those bytes are safe or correct.
The path check only sees that a file named LICENSE is present, not that
its text is the right license or that the other files carry the notices
they need.
"""

# Who reviews, and what new evidence is required after a rebuild?
# 1 to 3 sentences.
REBUILD_EVIDENCE = """
The release reviewer, not the builder, checks each candidate. A rebuild
changes the bytes, so the new file needs a fresh test record with its
own digest and a new provenance result before it can be reviewed again.
"""

# Compare the internal and public release paths. 2 to 4 sentences.
PATH_COMPARISON = """
The internal path reaches a small known audience and can be rolled back
quickly, so it is the only destination this policy allows. A public
release reaches people we cannot contact, cannot be recalled and needs a
separate approval with license review. That is why any other destination
is a hold.
"""


if __name__ == "__main__":
    unittest.main()
