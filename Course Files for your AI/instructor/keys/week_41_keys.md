# Pack 41 · Instructor only

## HW-044 · 20 points

Award 6 for exact new rows, 5 for validation, 6 for tests and 3 for explaining why the original retains additional fields beyond the report’s purpose.

```python
import unittest
from copy import deepcopy


def project(rows):
    report = []
    for row in rows:
        branch = row.get("branch")
        count = row.get("visits")
        if branch not in ("Bay","Hill") or type(count) is not int or count < 0:
            raise ValueError
        report.append({"branch":branch, "visits":count})
    return report


class Cases(unittest.TestCase):
    def test_output(self):
        rows = [dict(branch="Hill", visits=0, note="x"), dict(branch="Bay", visits=3)]
        before = deepcopy(rows)
        result = project(rows)
        self.assertEqual(result, [dict(branch="Hill",visits=0),dict(branch="Bay",visits=3)])
        result[1]["visits"] = 9
        self.assertEqual(rows,before)
        self.assertEqual(project([]), [])

    def test_invalid(self):
        for row in [dict(branch="Hill"), dict(branch="Bay",visits=True),
                    dict(branch="Bay",visits=-1),dict(branch="X",visits=0), dict(visits=1)]:
            with self.assertRaises(ValueError):
                project([row])


unittest.main()
```

## Lab · 40 points

Award 10 for dates and validation, 10 for complete scope reconciliation, 6 for non-mutation and aggregate results, 8 for tests and 6 for evidence and advice. The primary has zero listed matches. Ask the cache owner to investigate the remaining target and request a snapshot observation. Even complete checks cannot establish physical erasure or cover unknown copies.

```python
from datetime import date, timedelta
from copy import deepcopy
import unittest


def due_ids(created, days, today):
    if type(days) is not int or days < 0:
        raise ValueError
    due = set()
    for key, start in created.items():
        if start > today:
            raise ValueError
        if start + timedelta(days=days) <= today:
            due.add(key)
    return due


def verify(targets, scope, observed):
    if not targets or not scope:
        raise ValueError
    counts = {k: len(targets & observed[k]) for k in scope & observed.keys()}
    return counts, scope - observed.keys(), observed.keys() - scope


class Cases(unittest.TestCase):
    def test_dates(self):
        created = {"A":date(2028,2,27)}
        before = created.copy()
        self.assertEqual(due_ids(created,2,date(2028,2,28)), set())
        self.assertEqual(due_ids(created,2,date(2028,2,29)), {"A"})
        self.assertEqual(due_ids(created,2,date(2028,3,1)), {"A"})
        self.assertEqual(due_ids(created,0,created["A"]), {"A"})
        self.assertEqual(created,before)

    def test_invalid(self):
        for days in [-1,True,1.0]:
            with self.assertRaises(ValueError):
                due_ids({},days,date(2028,3,1))
        with self.assertRaises(ValueError):
            due_ids({"x":date(2028,3,2)},0,date(2028,3,1))
        for targets, scope in [(set(),{"a"}), ({"x"},set())]:
            with self.assertRaises(ValueError):
                verify(targets,scope,{})

    def test_copies(self):
        ids, scope = {"x"}, {"primary","cache","snapshot"}
        seen = {"primary":set(),"cache":{"x","y"},"extra":{"x"}}
        before = deepcopy((ids,scope,seen))
        self.assertEqual(verify(ids,scope,seen), ({"primary":0,"cache":1},{"snapshot"},{"extra"}))
        self.assertEqual((ids,scope,seen), before)
        self.assertEqual(verify(ids,scope,{}), ({},scope,set()))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Aggregation. It combines multiple observations into a summary.
2. A new source field could survive deletion of a known key. Selecting the two approved fields limits the output.
3. Missing means the measurement is unknown. Zero asserts a measured absence of visits.
4. The nested object may remain shared. Its contents also need review before disclosure.
5. June 8. Seven calendar days have elapsed and equality is included.
6. No. The stated rule uses original creation so copying cannot extend the period.
7. Clock changes can alter elapsed hours between local dates. The units determine the boundary.
8. No. It schedules a review. The owner decides the appropriate action separately.
9. No. There is no observation for the cache. Ask for evidence.
10. An older copy can reintroduce records. The earlier observation does not cover the restored state.

## Recovery

Use Q1–4 with the projection tests, Q5–8 with date tests and Q9–10 with the copy review. Repeat at a year boundary with an unexpected location. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
