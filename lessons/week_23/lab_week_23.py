"""Pack 23 lab · Meridian release evidence
Saturday May 22, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_23.py with tests, observed results and a decision in comments.

Use only these synthetic records. Do not access real packages, credentials
or services. Each blob stands for a complete file. The trusted digest in
each tuple represents an independently reviewed test record in this model.
The provenance flag represents an external review already performed.
You are not implementing signatures or authorizing distribution.
"""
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


def tags(name):
    # TODO (10 min) Return a tuple of the last three fields without
    # the file extension. A build number may appear before these fields.
    raise NotImplementedError


def review(records, accepted):
    # TODO (25 min) Return (filename, sorted_list_of_reasons) tuples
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


class ReleaseTests(unittest.TestCase):
    # TODO (25 min) Include clean, changed bytes, mixed tag triple,
    # several simultaneous failures, numeric 1 as a result, a build
    # number, empty input, sorted output and input preservation.
    def test_pending(self):
        self.fail("Replace with independent expected results")


# TODO (15 min) Write the decision for each candidate. Explain the limits
# of digest and path checks. Identify a reviewer and the new evidence
# required after a rebuild. Compare the internal and public release paths.

if __name__ == "__main__":
    unittest.main()
