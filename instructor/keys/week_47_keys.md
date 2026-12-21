# Pack 47 · Instructor only

## HW-050 · 20 points

Award 8 for the ownership rule, 4 for ordering and scope, 5 for tests and 3 for distinguishing assignment from evidence such as an exact response comparison after adding an internal field.

```python
import unittest
from copy import deepcopy


def uncovered(risks, links, owners):
    return sorted(r for r in risks if not any(
        owners.get(c, "").strip() for c in links.get(r, set())))


class Cases(unittest.TestCase):
    def test_roles(self):
        risks = {"z","b","c","a","x"}
        links = {"z":{"missing"}, "b":{"blank"}, "c":{"blank","valid"}, "a":set(), "other":set()}
        owners = {"blank":"  ", "valid":"desk"}
        before = deepcopy((risks,links,owners))
        self.assertEqual(uncovered(risks,links,owners), ["a","b","x","z"])
        self.assertEqual((risks,links,owners),before)

    def test_empty(self):
        self.assertEqual(uncovered(set(),{"extra":set()},{}), [])


unittest.main()
```

## Lab · 40 points

Award 10 for applicability, 8 for complete findings, 6 for priority and preservation, 10 for tests and 6 for advice. Stop B. The data owner should investigate the export failure and rerun the approved-field test. The desk lead needs a B challenge trace. Even passing checks can miss inaccessible review options. The director considers remaining risk before authorization.

```python
import unittest


def gate(version, required, records):
    if not required:
        raise ValueError
    failed, gaps = [], []
    for key, owner in required.items():
        if key not in records:
            gaps.append(key)
            continue
        tested, role, result, evidence = records[key]
        if (tested != version or role != owner or not evidence.strip()
                or result not in ("pass","fail")):
            gaps.append(key)
        elif result == "fail":
            failed.append(key)
    decision = "stop" if failed else "hold" if gaps else "review"
    return decision, sorted(failed), sorted(gaps)


class Cases(unittest.TestCase):
    def test_stop(self):
        required = dict(z="desk",d="desk",b="desk",a="desk")
        rows = {"z":("B","desk","fail","E1"),"d":("A","desk","pass","E2"),
                "b":("B","desk","fail","E3")}
        before = required.copy(),rows.copy()
        self.assertEqual(gate("B",required,rows), ("stop",["b","z"],["a","d"]))
        self.assertEqual((required,rows),before)

    def test_gaps(self):
        for record in [("A","desk","pass","E"),("B","other","pass","E"),
                       ("B","desk","pass","  "),("B","desk","unknown","E")]:
            self.assertEqual(gate("B",{"x":"desk"},{"x":record}), ("hold",[],["x"]))

    def test_ready(self):
        rows = {"x":("B","desk","pass","E"),"extra":("B","desk","fail","F")}
        self.assertEqual(gate("B",{"x":"desk"},rows), ("review",[],[]))
        with self.assertRaises(ValueError):
            gate("B",{},rows)


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. It affects what visitors can do when automation abstains. Its behavior changes the overall service.
2. Verify source eligibility and support for replies. A content change can alter the answer.
3. A loop over old names alone misses newly added components and may fail on removed ones.
4. Preventive. It aims to block the mismatch before a visitor sees it.
5. Detective. The sampling process revealed an existing defect.
6. Assignment establishes responsibility. A test or observation must show the expected behavior.
7. Residual risk. Correct scope cannot guarantee that source content is accurate.
8. No. The proposed configuration needs applicable evidence for B.
9. Stop and list both findings. Failure takes priority while the gap still needs action.
10. The designated director. The automated result only prepares the proposal for review.

## Recovery

Use Q1–3 for inventory, Q4–7 with homework for risk mapping and Q8–10 with the decision note for evidence. Repeat with an unassigned owner and an expired configuration. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
