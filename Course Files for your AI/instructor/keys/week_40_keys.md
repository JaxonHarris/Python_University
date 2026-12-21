# Pack 40 · Instructor only

## HW-043 · 20 points

Award 6 for direct transfer filtering, 4 for distinct sorted results, 6 for edge tests and preservation and 4 for reasoning. A desk engineer owns tracing for diagnosis. A reporting lead owns the chart for branch counts. An unrecorded snapshot could still contain the field.

```python
import unittest
from copy import deepcopy


def destinations(flows, field):
    return sorted({target for source, target, fields in flows if field in fields})


class Cases(unittest.TestCase):
    def test_copies(self):
        rows = [("desk","trace",{"token","branch"}), ("trace","chart",{"branch"}),
                ("desk","chart",{"branch"})]
        before = deepcopy(rows)
        self.assertEqual(destinations(rows,"branch"), ["chart","trace"])
        self.assertEqual(destinations(rows,"token"), ["trace"])
        self.assertEqual(rows, before)

    def test_absent(self):
        self.assertEqual(destinations([], "token"), [])
        self.assertEqual(destinations([("a","b",{"x"})], "y"), [])


unittest.main()
```

## Lab · 40 points

Award 10 for rule handling and differences, 8 for grouping, 6 for output limits and preservation, 10 for tests and 6 for results and briefing. Branch only produces zero singletons among two groups. With shift there are two among three. Removing shift limits staffing detail. Review older snapshots too. Repeated rows can concern one visitor or share sensitive information.

```python
from collections import Counter
from copy import deepcopy
import unittest


def review(rules, purpose, observed):
    if purpose not in rules:
        raise ValueError
    required, permitted = rules[purpose]
    if not required <= permitted:
        raise ValueError
    return sorted(required - observed), sorted(observed - permitted)


def small_groups(rows, include_shift):
    counts = Counter(row if include_shift else row[0] for row in rows)
    return sum(size < 2 for size in counts.values()), len(counts)


class Cases(unittest.TestCase):
    def test_fields(self):
        rules = {"daily":({"branch","visits"},{"branch","visits","shift"})}
        observed = {"token","note","shift"}
        before = deepcopy((rules,observed))
        self.assertEqual(review(rules,"daily",observed), (["branch","visits"],["note","token"]))
        self.assertEqual(review(rules,"daily",{"branch","visits"}), ([],[]))
        self.assertEqual((rules,observed), before)

    def test_rules(self):
        for rules in [{}, {"daily":({"a"},set())}]:
            with self.assertRaises(ValueError):
                review(rules,"daily",set())
        self.assertEqual(review({"daily":(set(),set())},"daily",{"b"}), ([],["b"]))

    def test_groups(self):
        rows = [("Bay","AM"), ("Bay","PM"), ("Hill","AM"), ("Hill","AM")]
        before = rows.copy()
        self.assertEqual(small_groups(rows, True), (2,3))
        self.assertEqual(small_groups(rows, False), (0,2))
        self.assertEqual(small_groups([], True), (0,0))
        self.assertEqual(rows, before)


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. The log. The desk is an earlier source in the flow.
2. It is another copy with its own access, retention and restoration decisions.
3. No. The map could omit an undocumented transfer.
4. Required minus observed. It selects requirements absent from the copy.
5. No. It belongs to the permitted set even though the task might work without it.
6. Pause and resolve the inconsistent rule with its owner. No transfer can satisfy both constraints.
7. It compares names alone. A separate value rule must inspect the content.
8. It splits branch groups into smaller combinations, some of which may occur only once.
9. No. One row in this sample supplies neither verified identity nor full population coverage.
10. No. Someone who can associate a record with the group may still learn the shared result.

## Recovery

Use Q1–3 with homework for flow mapping, Q4–7 with the field comparison for purpose rules and Q8–10 with the note for linkage risk. Repeat with a new optional field and a group of exactly two. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
