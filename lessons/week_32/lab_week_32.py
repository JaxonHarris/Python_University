"""Pack 32 lab · Desk feed migration
Saturday Jul 31, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_32.py with tests, results and a decision note in comments.

Use only synthetic pairs of feeds. Each feed is a list of (id, row) tuples.
Assume nonempty string IDs and dict rows. The ID denotes one observation.
Order may differ. No files or services. Do not mutate inputs.
"""
import unittest
from dataclasses import dataclass

OLD = [("A", {"version": 1, "free": 2})]
NEW = [("A", {"version": 2, "capacity": 5, "held": 3})]


@dataclass(frozen=True)
class Snapshot:
    free: int


def normalize(row):
    # TODO (15–20 min) Return a Snapshot. Require exact integer version
    # 1 (free) or 2 (capacity minus held). All counts are exact nonnegative
    # integers. Holds cannot exceed capacity. Ignore unrelated fields.
    # Raise ValueError for missing or invalid data.
    raise NotImplementedError


def compare(old, new):
    # TODO (15–25 min) Require v1 on the left and v2 on the right.
    # Raise ValueError on invalid records, empty feeds, duplicate IDs
    # within a feed or different ID sets. Otherwise return a sorted list
    # of IDs whose normalized counts differ. OLD vs NEW should give [].
    raise NotImplementedError


class MigrationTests(unittest.TestCase):
    # TODO (20–30 min) Test equivalent reordered feeds, changed counts
    # with the same sign label, invalid counts, wrong versions, missing
    # fields, duplicates, empty and unpaired feeds. Check preservation.
    def test_migration(self):
        self.fail("Add tests and an independent expected count")


# TODO (10–15 min) Record results. In 80 words give the director a decision
# rule, what to do on incomplete evidence and a rollback trigger.
if __name__ == "__main__":
    unittest.main()
