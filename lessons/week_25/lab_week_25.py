"""Pack 25 lab · Meridian branch modules
Saturday Jun 5, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_25.py with tests, observed results and design notes.
Use synthetic data only. Work entirely in memory. No package imports
from files you create, module registration or external services.

Each branch has a name and a list of book codes. New deliveries append
to the same list. A summary reports the number of distinct codes at
the time it is built. Reads use the cached result until invalidation.
Assume a nonempty branch string, a list of strings and an initially
empty events list for each branch. No concurrent access.
"""
from types import ModuleType
import unittest


def make_branch(name, codes, events):
    # TODO (25 min) Return a fresh ModuleType with __name__ set to name.
    # Store public attribute branch equal to name. Set __all__ to
    # ["branch", "summary"]. Customize dir(module) to return just those
    # names without building anything. Use a module attribute hook to
    # compute summary only when requested. Store it as a normal attribute.
    # Each build appends name to events exactly once. Do not change codes.
    # Unknown attribute reads must raise AttributeError.
    # Example: for "Bay" and ["A", "B", "A"], summary is "Bay/2".
    raise NotImplementedError


def invalidate(module):
    # TODO (10 min) Remove only the cached summary if present. Return None.
    # Calling this twice or before any read must not cause a build.
    raise NotImplementedError


class BranchTests(unittest.TestCase):
    # TODO (25 min) Verify exports, discovery, an empty branch, duplicates,
    # an unknown name, repeated reads, new deliveries, invalidation before
    # and after reading, and two independent modules. Check events as well
    # as outputs. Prove that the original codes were preserved.
    def test_pending(self):
        self.fail("Replace with independent expectations")


# TODO (15 min) Explain why checking hasattr for summary can change state.
# Trace the binding of codes inside your hook and identify who should
# request invalidation after an accepted delivery. Contrast wildcard
# imports with explicit access and explain why __all__ cannot hide secrets.

if __name__ == "__main__":
    unittest.main()
