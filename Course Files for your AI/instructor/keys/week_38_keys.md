# Pack 38 · Instructor only

## HW-041 · 20 points

Award 6 for grouping and totals, 6 for the combined threshold, 5 for tests and 3 for explaining series growth and uncertainty about cause.

```python
import unittest
from collections import Counter


def counts(rows):
    c = Counter(rows)
    result = {}
    for version in ("old", "new"):
        bad = c[version, "timeout"] + c[version, "rejected"]
        total = bad + c[version, "ok"]
        result[version] = bad, total, total >= 20 and 10 * bad >= total
    return result


class Cases(unittest.TestCase):
    def test_edges(self):
        rows = [("old","ok")]*18 + [("old","timeout"),("old","rejected")]
        rows += [("new","ok")]*20 + [("new","timeout")]
        before = rows.copy()
        self.assertEqual(counts(rows), {"old":(2,20,True), "new":(1,21,False)})
        self.assertEqual(rows, before)

    def test_small(self):
        self.assertEqual(counts([]), {"old":(0,0,False), "new":(0,0,False)})
        self.assertEqual(counts([("new","timeout")]*19)["new"], (19,19,False))


unittest.main()
```

## Lab · 40 points

Award 8 for timeline filtering and ties, 12 for aligned complete windows and thresholds, 10 for tests and 10 for results and briefing. Example update follows.

Six of sixty lookups failed the service rule in the five minutes before the lead restored the previous reader at minute 10. The trace includes a timeout. Both complete windows met the temporary two percent limit with one of fifty and two of one hundred bad. The cause remains open. At minute 25 the desk lead will review the next window and compare traffic pressure across versions.

```python
import unittest


def timeline(events, token):
    return sorted((e for e in events if e[2] == token), key=lambda e: e[:2])


def recovered(change, windows):
    if len(windows) != 2:
        return False
    for i, (start, entries, outcomes, bad) in enumerate(windows):
        if start != change + 5*i or entries != outcomes:
            return False
        if entries < 50 or 100*bad > 2*entries:
            return False
    return True


class Cases(unittest.TestCase):
    def test_trace(self):
        rows = [(3,3,"A","end"), (2,2,"B","ok"), (3,1,"A","start"), (1,4,"A","in")]
        before = rows.copy()
        self.assertEqual(timeline(rows,"A"), [before[3],before[2],before[0]])
        self.assertEqual(timeline(rows,"C"), [])
        self.assertEqual(rows, before)

    def test_windows(self):
        a, b = (10,50,50,1), (15,100,100,2)
        windows = [a,b]
        self.assertTrue(recovered(10, windows))
        self.assertEqual(windows, [a,b])
        for rows in [[], [a], [a,b,b], [a,a], [a,(20,100,100,0)], [b,a]]:
            self.assertFalse(recovered(10, rows))

    def test_quality(self):
        for a in [(10,50,49,0), (10,49,49,0), (10,50,50,2)]:
            self.assertFalse(recovered(10, [a,(15,50,50,0)]))
        self.assertFalse(recovered(10, [(10,50,50,0),(15,100,100,3)]))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Six. Each version can appear with each of the three outcomes.
2. It can create a separate series per request. A separate diagnostic trace can carry the token.
3. Three of 30 is ten percent, above six of 120 at five percent.
4. No. The alert also requires at least twenty requests.
5. A reproducible display order. The tie-break alone cannot establish causality.
6. Another lookup can finish between the target’s start and finish. Time alone can mix requests.
7. Compare queue depth and traffic around the event across versions. A burst could affect both.
8. It returns True without testing a single report. Require the expected number of windows.
9. No. One outcome is unaccounted for, so the interval is incomplete.
10. No. Recovery supports the mitigation decision but another change such as lower demand could explain it.

## Recovery

Use Q1–4 with the counts for detection, Q5–7 with the trace for investigation and Q8–10 with the update for recovery. Retry with an apparently healthy but incomplete report. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
