"""HW-024 · Backport review · 30 minutes, open-book
Due Mon Mar 22, 2027 by 11:59 p.m. CT.
Submit submissions/hw_024/hw_024.py with review notes and test results.
Use synthetic data and a paper graph only. Do not operate on a repository.

A is the common commit. Stable adds B. Feature adds C then D. D fixes
a routing error but needs a helper from C. Stable must keep its public
history and cannot ship C's unfinished screen.
"""
import unittest


def shared_paths(stable, feature):
    # TODO (7 min) Accept two lists of changed path strings. Return a
    # sorted list of unique paths appearing on both sides. Preserve inputs.
    # Example lists ["b", "a"] and ["b", "c"] should give ["b"].
    raise NotImplementedError


class PathTests(unittest.TestCase):
    # TODO (10 min) Cover duplicates, ordering, empty and disjoint lists
    # and unchanged inputs. Explain why overlap alone cannot prove conflict.
    def test_pending(self):
        self.fail("Write path tests")


# TODO (13 min) In comments draw both histories and propose a backport.
# Identify the dependency, alternative, owner, regression test, release
# tag and rollback check. State when you would escalate a blocker.

if __name__ == "__main__":
    unittest.main()

# /20 · shared paths 6, tests 4, history and dependency decision 6,
# release evidence and escalation 4.
