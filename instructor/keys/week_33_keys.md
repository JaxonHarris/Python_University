# Pack 33 · Instructor only

## HW-036 · 20 points

Award 6 for ordering, 4 for elapsed units and result, 6 for deterministic tests and 4 for explaining real elapsed time and counting failures among attempts.

```python
import unittest


def timed_read(code, read, clock):
    start = clock()
    result = read(code)
    return result, (clock() - start) / 1_000_000


class Cases(unittest.TestCase):
    def test_order(self):
        events = []
        ticks = iter([250, 500250])
        def clock():
            events.append("tick")
            return next(ticks)
        def read(code):
            events.append(code)
            return "space"
        self.assertEqual(timed_read("Bay", read, clock), ("space", 0.5))
        self.assertEqual(events, ["tick", "Bay", "tick"])
        self.assertEqual(timed_read("A", str, lambda: 7), ("A", 0))

    def test_timeout(self):
        ticks = iter([1, 2])
        def fail(code):
            raise TimeoutError
        with self.assertRaises(TimeoutError):
            timed_read("Bay", fail, ticks.__next__)
        self.assertEqual(next(ticks), 2)


unittest.main()
```

## Lab · 40 points

Award 12 for correct summaries, 8 for pooling and preservation, 10 for tests and 10 for reports and advice. Hold the trial. Overall p95 improves from 10 to 8 ms, but one 120 ms wait breaks the ceiling. Two misses per sample give limited evidence about miss behavior.

```python
from math import ceil
from statistics import mean
import unittest


def summary(times):
    if not times or any(type(t) is not int or t < 0 for t in times):
        raise ValueError
    n = len(times)
    rank = ceil(95 * n / 100)
    return n, mean(times), sorted(times)[rank - 1], max(times), sum(t > 100 for t in times)


def report(groups):
    return {"hit": summary(groups["hit"]), "miss": summary(groups["miss"]),
            "all": summary(groups["hit"] + groups["miss"])}


class Cases(unittest.TestCase):
    def test_rank(self):
        self.assertEqual(summary([500]+[10]*18)[2], 500)
        self.assertEqual(summary([500]+[10]*19)[2], 10)
        values = [101, 100, 100]
        self.assertEqual(summary(values), (3, 301/3, 101, 101, 1))
        self.assertEqual(values, [101, 100, 100])

    def test_invalid(self):
        for times in [[], [True], [-1], [1.5]]:
            with self.assertRaises(ValueError):
                summary(times)

    def test_replays(self):
        base = {"hit":[10]*38, "miss":[80,80]}
        trial = {"hit":[8]*38, "miss":[80,120]}
        self.assertEqual(report(base), {"all":(40,13.5,10,80,0),
            "hit":(38,10,10,10,0), "miss":(2,80,80,80,0)})
        self.assertEqual(report(trial), {"all":(40,12.6,8,120,1),
            "hit":(38,8,8,8,0), "miss":(2,100,120,120,1)})
        self.assertEqual(trial, {"hit":[8]*38, "miss":[80,120]})


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. No. The measured operations differ. Use the same timing boundary.
2. 0.75 milliseconds. Divide by one million nanoseconds per millisecond.
3. No. The sequence tests timing logic with chosen durations.
4. Ten. Every attempt contributes so the rate is six tenths.
5. Index 19. Round 19.95 up to position 20 then subtract one.
6. 4 ms. The 95th observation is the last fast one.
7. No. Rounding and ties can leave fewer above the threshold.
8. 28 ms. Total time is 280 ms for ten requests.
9. No. The summaries discard the ordering of other observations needed to locate the combined rank.
10. Replay the same branch sequence under comparable cache conditions. A changed mix can lower the aggregate independently of the reader.

## Recovery

Use the timing trace and Q1–4 for boundaries, rank tests and Q5–7 for tail behavior, and the director note with Q8–10 for comparisons. Repeat with a different hit fraction. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
