# Pack 34 · Instructor only

## HW-037 · 20 points

Award 8 for service ordering and rate, 4 for the trace, 5 for boundary and balance tests and 3 for reasoning. At rate one, [1, 1] peaks at one and [0, 2] peaks at two because idle capacity expires.

```python
import unittest


def trace(arrivals, rate):
    waiting = done = 0
    depths = []
    for incoming in arrivals:
        served = min(rate, waiting)
        done += served
        waiting += incoming - served
        depths.append(waiting)
    return done, depths


class Cases(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(trace([], 1), (0, []))
        self.assertEqual(trace([0, 0, 4], 2), (0, [0, 0, 4]))

    def test_workers(self):
        arrivals = [3, 1, 0, 0, 2]
        done, depths = trace(arrivals, 2)
        self.assertEqual((done, depths), (4, [3, 2, 0, 0, 2]))
        self.assertEqual(arrivals, [3, 1, 0, 0, 2])
        self.assertEqual(sum(arrivals), done + depths[-1])


unittest.main()
```

## Lab · 40 points

Award 12 for ordering and admission, 8 for waits and pending work, 10 for tests and 10 for results and reasoning. Limit one rejects two with maximum wait one. Limit three rejects none with maximum wait three. Neither meets both criteria. Test a second worker on the same trace.

```python
import unittest
from collections import deque


def simulate(batches, limit):
    line = deque()
    completed, rejected = [], []
    for tick, batch in enumerate(batches):
        if line:
            token, joined = line.popleft()
            completed.append((token, tick - joined))
        for token in batch:
            if len(line) < limit:
                line.append((token, tick))
            else:
                rejected.append(token)
    return completed, rejected, [token for token, joined in line]


class Cases(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(simulate([""], 2), ([], [], []))
        self.assertEqual(simulate(["AB"], 0), ([], ["A", "B"], []))
        self.assertEqual(simulate(["AB", "C"], 2), ([("A", 1)], [], ["B", "C"]))

    def test_burst(self):
        batches = ["ABC", "D", "", "", ""]
        self.assertEqual(simulate(batches, 1), ([("A",1), ("D",1)], ["B","C"], []))
        self.assertEqual(simulate(batches, 3),
                         ([("A",1), ("B",2), ("C",3), ("D",3)], [], []))
        self.assertEqual(batches, ["ABC", "D", "", "", ""])

    def test_balance(self):
        completed, rejected, pending = simulate(["ABCD", "EF"], 2)
        self.assertCountEqual([t for t, w in completed] + rejected + pending, "ABCDEF")


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Zero. Service happens before the four arrivals.
2. 0.7 completions per second. Divide actual completions by the duration.
3. Yes. Earlier idle service slots cannot process later arrivals.
4. Four ticks. Subtract the arrival tick from the completion tick.
5. Use popleft. The earliest remaining item is at the left.
6. Different orders can produce identical waits for simultaneous arrivals. Check the labels to verify FIFO.
7. B then C. A leaves before C takes the free slot.
8. The oldest item is evicted. Explicitly check space to protect waiting work.
9. Three. Subtract completions and rejections from arrivals.
10. Inspect waits and ending backlog. Extra storage can delay work without increasing service capacity.

## Recovery

Use homework and Q1–3 for rates, lab departure tests and Q4–6 for order, and the comparison with Q7–10 for overflow. Repeat with a burst on the final tick. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
