# Pack 49 · Instructor only

## HW-052 · 20 points

Award 8 for reference differences, 4 for validation and ordering, 5 for tests and 3 for identifying a content mismatch such as a kiosk claim citing only web cases.

```python
import unittest
from copy import deepcopy


def gaps(claims, available):
    result = {}
    for key, refs in claims.items():
        if not refs:
            raise ValueError
        missing = refs - available
        if missing:
            result[key] = sorted(missing)
    return result


class Cases(unittest.TestCase):
    def test_refs(self):
        claims = {"C1":{"A","C","B"}, "C2":{"A"}}
        available = {"A","extra"}
        before = deepcopy((claims,available))
        self.assertEqual(gaps(claims,available), {"C1":["B","C"]})
        self.assertEqual(gaps(claims,{"A","B","C"}), {})
        self.assertEqual((claims,available),before)

    def test_empty(self):
        self.assertEqual(gaps({},set()),{})
        with self.assertRaises(ValueError):
            gaps({"C":set()},set())


unittest.main()
```

## Lab · 40 points

Award 10 for current evidence, 10 for phase and fallback logic, 6 for ordered findings and preservation, 8 for tests and 6 for the revised briefing. The original C pass supported recommending restoration after the scope failure. Once it is known to cover B, contain exposure and escalate. Ask the service lead to verify an independent menu and desk access, then replay current receipts with the previous reader. The appeal check remains open.

```python
import unittest


def rehearse(version, active, records):
    required = {"scope","appeal","fallback"}
    current = {k:r for k,(v,r) in records.items() if k in required and v == version}
    failures = sorted(k for k,r in current.items() if r == "fail")
    missing = sorted(required - current.keys())
    if not failures and not missing:
        action = "review"
    elif active:
        action = "recommend_restore" if current.get("fallback") == "pass" else "contain_and_escalate"
    else:
        action = "stop" if failures else "hold"
    return action, failures, missing


class Cases(unittest.TestCase):
    def test_phase(self):
        rows = {"scope":("C","fail"),"appeal":("B","pass"),"fallback":("C","pass")}
        before = rows.copy()
        self.assertEqual(rehearse("C",False,rows), ("stop",["scope"],["appeal"]))
        self.assertEqual(rehearse("C",True,rows), ("recommend_restore",["scope"],["appeal"]))
        self.assertEqual(rows,before)
        rows["fallback"] = ("B","pass")
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["scope"],["appeal","fallback"]))

    def test_missing(self):
        self.assertEqual(rehearse("C",False,{}), ("hold",[],["appeal","fallback","scope"]))
        rows = {"scope":("C","fail"), "appeal":("C","fail")}
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["appeal","scope"],["fallback"]))
        rows["fallback"] = ("C","fail")
        self.assertEqual(rehearse("C",True,rows), ("contain_and_escalate",["appeal","fallback","scope"],[]))

    def test_review(self):
        rows = dict.fromkeys(["scope","appeal","fallback"], ("C","pass"))
        rows["extra"] = ("C","fail")
        for active in [True,False]:
            self.assertEqual(rehearse("C",active,rows), ("review",[],[]))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Narrow the claim to Bay or collect evidence for the remaining branches. The stated scope exceeds the test.
2. The result applies to a particular combination of components. A later version may behave differently.
3. E2. An unrelated attachment cannot substitute for the required record.
4. Only that a reference exists. Its contents still need a relevance check.
5. Hold and request evidence. There is no active candidate to restore.
6. A previous reader may misinterpret recently written data and repeat completed work.
7. The current path needs containment and restoration is unverified. The lead must choose a checked alternative.
8. No. Nonempty text can be inaccurate or vague. Inspect the underlying evidence and reasoning.
9. It records what was known at each stage and explains the reason for the revision.
10. The change may address only the known examples. Independent cases test whether it generalizes.

## Recovery

Use Q1–4 with homework for traceability, Q5–7 with the lab for recovery and Q8–10 with the spoken or written update for decision quality. Reassess with a different stale report and an unstarted proposal. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
