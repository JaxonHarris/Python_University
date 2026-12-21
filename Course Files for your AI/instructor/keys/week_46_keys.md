# Pack 46 · Instructor only

## HW-049 · 20 points

Award 8 for valid outcomes, 5 for rejection, 5 for tests and 2 for naming a current public directory and explaining why elapsed time cannot establish a judgment.

```python
import unittest


def disposition(original, final, reason):
    if original not in ("H","L"):
        raise ValueError
    if final is None and reason == "conflict":
        return "escalated"
    if final in ("H","L"):
        if original == final and reason == "match":
            return "confirmed"
        if original != final and reason == "mismatch":
            return "corrected"
    raise ValueError


class Cases(unittest.TestCase):
    def test_valid(self):
        for a,b in [("H","L"),("L","H")]:
            self.assertEqual(disposition(a,b,"mismatch"), "corrected")
            self.assertEqual(disposition(a,a,"match"), "confirmed")
        self.assertEqual(disposition("H",None,"conflict"), "escalated")

    def test_invalid(self):
        for args in [("X",None,"conflict"),("L","X","mismatch"),("H","L","match"),
                     ("H","H","mismatch"),("L",None,"match"),("H","H","other")]:
            with self.assertRaises(ValueError):
                disposition(*args)


unittest.main()
```

## Lab · 40 points

Award 10 for valid paths, 8 for rejecting invalid transitions, 8 for counting, 8 for tests and preservation and 6 for results and briefing. Staff changed three of four decided challenges. Two escalations await the lead. Review is self-selected. Have the analyst check independently labeled unchallenged cases before proposing a change.

```python
from copy import deepcopy
import unittest

MOVES = {("offered","request"):"queued", ("queued","assign"):"assigned",
         ("assigned","escalate"):"escalated", ("assigned","confirm"):"confirmed",
         ("assigned","correct"):"corrected", ("escalated","lead_confirm"):"confirmed",
         ("escalated","lead_correct"):"corrected"}


def state(events):
    current = "offered"
    for event in events:
        if (current,event) not in MOVES:
            raise ValueError
        current = MOVES[current,event]
    return current


def summary(histories):
    latest = [state(events) for events in histories.values()]
    corrected = latest.count("corrected")
    decided = corrected + latest.count("confirmed")
    pending = len(latest) - decided - latest.count("offered")
    return decided, corrected, pending, corrected / decided if decided else None


class Cases(unittest.TestCase):
    def test_paths(self):
        base = ["request","assign"]
        for event, label in [("confirm","confirmed"),("correct","corrected")]:
            self.assertEqual(state(base+[event]),label)
            self.assertEqual(state(base+["escalate","lead_"+event]),label)
        self.assertEqual(state([]),"offered")
        self.assertEqual(state(["request"]),"queued")
        self.assertEqual(state(base),"assigned")
        self.assertEqual(state(base+["escalate"]),"escalated")

    def test_invalid(self):
        base = ["request","assign"]
        for events in [["request","request"],["assign"],base+["lead_confirm"],
                       base+["escalate","correct"],base+["confirm","correct"]]:
            with self.assertRaises(ValueError):
                summary({"X":events})

    def test_counts(self):
        base = ["request","assign"]
        rows = {"A":[],"B":["request"],"C":base,"D":base+["escalate"]}
        before = deepcopy(rows)
        self.assertEqual(summary({}),(0,0,0,None))
        self.assertEqual(summary(rows),(0,0,3,None))
        self.assertEqual(rows,before)
        rows.update(E=base+["confirm"],F=base+["escalate","lead_correct"])
        self.assertEqual(summary(rows),(2,1,3,0.5))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. No. Elapsed time supplies no evidence that a reviewer examined or changed the decision.
2. It allows comparison with the reviewed outcome and helps reproduce the original mistake.
3. Escalate to the designated lead. The evidence cannot support a single confident answer.
4. An apparently valid choice may still be wrong. The visitor needs a way to challenge it.
5. No. Assignment and a decision are missing.
6. It follows permitted transitions but still awaits an action. An invalid history contains a forbidden transition.
7. It does not prove the actor had authority. That requires a separate check.
8. Two fifths. Only five cases have a decision.
9. Visitors choose whether to challenge, and some may never reach the review option. That selects which cases are observed.
10. Cases used to design the change may favor it. Independent examples check whether the improvement extends further.

## Recovery

Use Q1–4 and homework for authority, Q5–7 with transition tests for process, and Q8–10 with the briefing for interpretation. Reassess with a queue containing no decisions. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
