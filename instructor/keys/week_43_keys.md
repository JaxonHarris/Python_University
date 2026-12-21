# Pack 43 · Instructor only

## HW-046 · 20 points

Award 5 for invalid intervals, 6 for approval and endpoints, 6 for cases and 3 for explaining that only the new interval includes the boundary and a newly published rule might apply later.

```python
from datetime import date
import unittest


def active(approved, start, end, day):
    if end <= start:
        raise ValueError
    return approved and start <= day < end


class Cases(unittest.TestCase):
    def test_calendar(self):
        a, b = date(2027,6,2), date(2027,6,5)
        for n, expected in [(1,False),(2,True),(4,True),(5,False)]:
            self.assertEqual(active(True,a,b,date(2027,6,n)),expected)
        self.assertFalse(active(False,a,b,a))

    def test_invalid(self):
        a, b = date(2027,6,2), date(2027,6,5)
        for start, end in [(b,b),(b,a)]:
            with self.assertRaises(ValueError):
                active(False,start,end,a)


unittest.main()
```

## Lab · 40 points

Award 10 for eligibility, 8 for distinguishing missing and conflicting results, 6 for complete ordered support and preservation, 10 for tests and 6 for results and communication. Bay closes at 18:00 on June 21, 2027 according to N1 and N2. When notices disagree, offer the library desk for confirmation. Duplicate evidence can distort a vote and no notice establishes return desk hours.

```python
from datetime import date
import unittest


def lookup(notices, branch, topic, day):
    evidence = {}
    for key, site, subject, approved, start, end, value in notices:
        if site == branch and subject == topic and approved and start <= day < end:
            evidence[key] = value
    if not evidence:
        return "missing", None, []
    if len(set(evidence.values())) > 1:
        return "conflict", None, []
    return "answer", next(iter(evidence.values())), sorted(evidence)


class Cases(unittest.TestCase):
    def setUp(self):
        self.day = date(2027,6,21)
        self.end = date(2027,7,1)
        self.rows = [(k,"Bay","closing",True,self.day,self.end,"18:00") for k in ["N2","N1"]]

    def test_scope(self):
        rows = self.rows + [
            ("N3","Hill","closing",True,self.day,self.end,"17:00"),
            ("N4","Bay","returns",True,self.day,self.end,"18:00"),
            ("N5","Bay","closing",False,self.day,self.end,"18:00")]
        before = rows.copy()
        expected = ("answer","18:00",["N1","N2"])
        self.assertEqual(lookup(rows,"Bay","closing",self.day),expected)
        self.assertEqual(lookup(rows[::-1],"Bay","closing",self.day),expected)
        self.assertEqual(rows,before)

    def test_dates(self):
        for day in [date(2027,6,20),self.end]:
            self.assertEqual(lookup(self.rows,"Bay","closing",day),("missing",None,[]))
        self.assertEqual(lookup(self.rows,"Bay","address",self.day),("missing",None,[]))

    def test_conflict(self):
        self.rows.append(("N6","Bay","closing",True,self.day,self.end,"17:00"))
        self.assertEqual(lookup(self.rows,"Bay","closing",self.day),("conflict",None,[]))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. No. Topic overlap alone leaves the branch unmatched.
2. The empty set is a subset of every set. It would match unrelated sources.
3. It identifies plausible candidates. Approval and applicability still require verification.
4. No. The end is exclusive, so July 1 is outside the interval.
5. The one starting June 10. Its start is inclusive and the previous end is exclusive.
6. The public approval condition is independent of date and topic.
7. Both supporting IDs in sorted order. This preserves the evidence and makes output repeatable.
8. The evidence conflicts. Several records could repeat one source and a vote cannot resolve authority.
9. No. The original subject is narrower than the added claim.
10. Missing evidence needs a suitable source. Conflict requires resolving disagreement among eligible records.

## Recovery

Use Q1–3 and filtering tests for retrieval, Q4–6 with homework for dates and Q7–10 with the messages for evidence. Retry with two adjacent schedules and a draft for another branch. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
