# Pack 35 · Instructor only

## HW-038 · 20 points

Award 5 for validation, 7 for allowance and signed result, 5 for tests and 3 for explaining why 198 of 199 rounds to 99.5 percent while falling short.

```python
import unittest


def budget(total, bad):
    if type(total) is not int or type(bad) is not int or total <= 0 or not 0 <= bad <= total:
        raise ValueError
    allowed = total // 200
    return allowed, allowed - bad, bad <= allowed


class Cases(unittest.TestCase):
    def test_edges(self):
        self.assertEqual(budget(199,1), (0,-1,False))
        self.assertEqual(budget(200,1), (1,0,True))
        self.assertEqual(budget(600,2), (3,1,True))
        self.assertEqual(budget(400,4), (2,-2,False))

    def test_invalid(self):
        for pair in [(0,0), (3,-1), (1,2), (3,True), (False,0), (4.0,1)]:
            with self.assertRaises(ValueError):
                budget(*pair)


unittest.main()
```

## Lab · 40 points

Award 8 for reconciliation, 8 for classification, 8 for balance and release choice, 10 for tests and 6 for results and brief. One or two failures leave one or zero spare. Both meet the objective. Hold for incomplete evidence and reconcile the absent ID with the outcome source.

```python
import unittest


def review(expected, results):
    if not expected or expected != results.keys():
        return "incomplete", None, None
    bad = sum(status != "ok" or ms > 200 for status, ms in results.values())
    balance = len(expected) // 200 - bad
    decision = "ready" if balance > 0 else "hold" if balance == 0 else "miss"
    return decision, bad, balance


class Cases(unittest.TestCase):
    def test_coverage(self):
        for ids, seen in [(set(), []), ({1}, [2]), ({1,2}, [1]), ({1}, [1,2])]:
            self.assertEqual(review(ids, dict.fromkeys(seen, ("ok",1))),
                             ("incomplete",None,None))

    def test_outcomes(self):
        results = {1:("ok",200), 2:("ok",201), 3:("timeout",None),
                   4:("rejected",None), 5:("unknown",None)}
        self.assertEqual(review(set(results), results), ("miss",4,-4))

    def test_balances(self):
        ids = set(range(400))
        for bad, decision in enumerate(["ready","ready","hold","miss"]):
            rows = dict.fromkeys(ids, ("ok",200))
            for i in range(bad):
                rows[i] = ("timeout",None)
            before = rows.copy()
            self.assertEqual(review(ids, rows), (decision,bad,2-bad))
            self.assertEqual(rows, before)
            self.assertEqual(ids, set(range(400)))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Yes. It was eligible at entry and the visitor received no useful result.
2. Good. The threshold is inclusive and a full branch is a valid result.
3. No. It is a bad eligible outcome and belongs in the denominator.
4. One. The attempts belong to the same visitor request and share its elapsed time.
5. Two. Divide 599 by 200 and round down.
6. No. All four allowed events are used even though the service target is met.
7. Rounding can move a rate below the objective onto its displayed boundary. Compare exact counts.
8. A is missing and C is unexpected. Equal sizes conceal different membership.
9. Unknown is an observed failure. Missing evidence leaves the actual outcome uncertain.
10. No fraction can be computed because its denominator is zero. Defer the decision.

## Recovery

Use Q1–4 and outcome tests for eligibility, Q5–7 and homework for the budget, and Q8–10 with the director brief for uncertainty. Repeat with two missing results. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
