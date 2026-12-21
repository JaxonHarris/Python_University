# Pack 48 · Instructor only

## HW-051 · 20 points

Award 5 for validation, 6 for units and signed arithmetic, 6 for tests and 3 for explaining why a peak can exhaust a shift despite adequate weekly time.

```python
import unittest


def headroom(available, fixed, accepted, minutes):
    if any(type(n) is not int or n < 0 for n in (available,fixed,accepted,minutes)) or minutes == 0:
        raise ValueError
    needed = fixed + accepted * minutes
    return needed, available - needed


class Cases(unittest.TestCase):
    def test_capacity(self):
        for n, expected in [(0,(20,80)),(8,(100,0)),(9,(110,-10))]:
            self.assertEqual(headroom(100,20,n,10),expected)
        self.assertEqual(headroom(5,10,0,2),(10,-5))

    def test_invalid(self):
        for row in [(10,1,1,0),(10,1,-1,2),(True,1,1,1),(1,2.0,0,1)]:
            with self.assertRaises(ValueError):
                headroom(*row)


unittest.main()
```

## Lab · 40 points

Award 8 for costs, 8 for margins, 8 for decision priority, 10 for tests and preservation and 6 for the brief. Hold the trial. Across 400 lookups over four weeks, costs fall from 1,680 to 1,570 units. Staff time and visitor harm are separate. Thirty accepted cases leave 50 minutes. At 45 cases the deficit is 25. Keep the menu and ask the desk lead to rehearse a smaller trial. Pause if forecast workload exceeds 240 minutes.

```python
import unittest


def total(volumes, option):
    if not volumes:
        raise ValueError
    setup, weekly, rate = option
    return setup + weekly * len(volumes) + rate * sum(volumes)


def advise(control, scenarios):
    margins = [available - fixed - count * minutes
               for available, fixed, count, minutes in scenarios]
    if control == "fail":
        status = "stop"
    elif control == "missing" or not margins or min(margins) < 0:
        status = "hold"
    else:
        status = "review"
    return status, margins


class Cases(unittest.TestCase):
    def test_totals(self):
        v = [80,120,90,110]
        self.assertEqual(total(v,(0,20,4)),1680)
        self.assertEqual(total(v,(250,30,3)),1570)
        self.assertEqual(v,[80,120,90,110])
        self.assertEqual(total([0],(5,2,1)),7)
        with self.assertRaises(ValueError):
            total([],(5,2,1))

    def test_workload(self):
        rows = [(240,40,30,5),(240,40,45,5)]
        before = rows.copy()
        self.assertEqual(advise("pass",rows),("hold",[50,-25]))
        self.assertEqual(advise("fail",rows),("stop",[50,-25]))
        self.assertEqual(rows,before)
        self.assertEqual(advise("pass",[(240,40,40,5)]),("review",[0]))

    def test_evidence(self):
        self.assertEqual(advise("missing",[(10,0,1,2)]),("hold",[8]))
        self.assertEqual(advise("pass",[]),("hold",[]))
        self.assertEqual(advise("fail",[]),("stop",[]))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. 130 units. Setup occurs once and the weekly charge occurs four times.
2. It stays unchanged. Equal charges cancel when comparing totals over the same period.
3. Different volumes can make a service appear cheaper simply because it did less work.
4. Twenty. Multiply the offers by the assumed acceptance fraction.
5. Minus ten minutes. The total requirement is 200.
6. All planned minutes are committed. There is no margin for unexpected work.
7. Demand may arrive in bursts when fewer staff are available. The weekly sum hides timing.
8. No. These are different units without a stated conversion.
9. Stop the proposal. Capacity does not repair a failed control.
10. Specify the owner, evidence, threshold and review point so the next decision can be checked.

## Recovery

Use Q1–3 and totals for horizon choice, Q4–7 with homework for capacity and Q8–10 with the brief for decisions. Repeat with changed uptake and a failed control. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
