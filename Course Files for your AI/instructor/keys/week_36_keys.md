# Pack 36 · Instructor only

## HW-039 · 20 points

Award 5 for the retry rule, 5 for time accounting, 7 for tests and 3 for explaining that a post-return check needs the read to finish first.

```python
from unittest.mock import Mock, call
import unittest


def lookup(read, budget, pause):
    status, elapsed = read(budget)
    if status == "timeout":
        budget -= elapsed + pause
        if budget <= 0:
            return False
        status, elapsed = read(budget)
    return status == "ok" and elapsed <= budget


class Cases(unittest.TestCase):
    def test_deadline(self):
        for elapsed, expected in [(50, True), (51, False)]:
            read = Mock(side_effect=[("timeout",130), ("ok",elapsed)])
            self.assertEqual(lookup(read, 200, 20), expected)
            self.assertEqual(read.call_args_list, [call(200), call(50)])

    def test_stops(self):
        for outcome in [("invalid",1), ("timeout",180), ("ok",201)]:
            read = Mock(return_value=outcome)
            self.assertFalse(lookup(read, 200, 20))
            read.assert_called_once_with(200)
        read = Mock(return_value=("timeout",10))
        self.assertFalse(lookup(read, 200, 20))
        self.assertEqual(read.call_count, 2)
        with self.assertRaises(ValueError):
            lookup(Mock(side_effect=ValueError()), 200, 20)


unittest.main()
```

## Lab · 40 points

Award 10 for normal transitions and resets, 10 for cooldown and probe rules, 6 for ordered labels and preservation, 8 for tests and 6 for results and reasoning. Six arrivals include two skips and four admissions. Two failures and one successful probe have finished. One normal request remains pending. A single worker cannot prove concurrent coordination.

```python
import unittest


def decisions(events):
    until = None
    busy = False
    streak = 0
    labels = []
    for event in events:
        kind, now = event[:2]
        if kind == "arrive":
            if busy or (until is not None and now < until):
                labels.append("skip")
            else:
                labels.append("probe" if until is not None else "normal")
                busy = True
        else:
            busy = False
            if event[2]:
                streak = 0
                until = None
            else:
                streak += 1
                if streak >= 2:
                    until = now + 5
    return labels


class Cases(unittest.TestCase):
    def setUp(self):
        self.events = [("arrive",0), ("finish",1,False), ("arrive",2),
                       ("finish",3,False), ("arrive",7), ("arrive",8)]
        self.base = ["normal","normal","skip","probe"]

    def test_recover(self):
        rows = self.events + [("arrive",8), ("finish",9,True), ("arrive",10),
                              ("finish",11,False), ("arrive",12)]
        before = rows.copy()
        self.assertEqual(decisions(rows), self.base + ["skip","normal","normal"])
        self.assertEqual(rows, before)

    def test_reopen(self):
        rows = self.events + [("finish",11,False), ("arrive",15), ("arrive",16)]
        self.assertEqual(decisions(rows), self.base + ["skip","probe"])

    def test_reset(self):
        rows = [("arrive",0), ("arrive",0), ("finish",1,False),
                ("arrive",2), ("finish",3,True), ("arrive",4),
                ("finish",5,False), ("arrive",6)]
        self.assertEqual(decisions(rows), ["normal","skip","normal","normal","normal"])


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Three. The first attempt precedes the two retries.
2. The first attempt may already have committed. Repeating the operation could book twice.
3. No. Zero is a successful answer with no free desks.
4. Four. Each of two outer attempts can make two inner calls.
5. 55 ms. Both the read and the pause consume the same allowance.
6. No. There is no positive allowance remaining to pass to the reader.
7. The operation might have exceeded the allowance. A correct but late result misses the objective.
8. Tick 9. A skipped arrival leaves the original expiry intact.
9. Reserve the half-open state on the first admission. The second sees the outstanding probe.
10. No. The visitor submitted an eligible request and received no usable answer.

## Recovery

Use Q1–4 with call counts, Q5–7 with timing tests and Q8–10 with the lab trace. Reassess with a delayed probe failure and a new burst at expiry. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
