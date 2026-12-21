# Pack 27 · Instructor only

## HW-030 · 20 points

Award 7 for suspension and count updates, 4 for normal completion and cleanup, 6 for independent tests and 3 for the delegation trace.

```python
import unittest


def batch(events):
    deliveries = copies = 0
    try:
        while True:
            value = yield deliveries, copies
            if value is None:
                return deliveries
            deliveries += 1
            copies += value
    finally:
        events.append("closed")


def session(events):
    deliveries = yield from batch(events)
    yield ("done", deliveries)


class SessionTests(unittest.TestCase):
    def test_normal(self):
        events = []
        g = session(events)
        self.assertEqual(next(g), (0, 0))
        self.assertEqual(g.send(4), (1, 4))
        self.assertEqual(g.send(3), (2, 7))
        self.assertEqual(events, [])
        self.assertEqual(g.send(None), ("done", 2))
        self.assertEqual(events, ["closed"])
        with self.assertRaises(StopIteration):
            next(g)

    def test_zero(self):
        events = []
        g = session(events)
        next(g)
        self.assertEqual(g.send(0), (1, 0))
        self.assertEqual(g.send(None), ("done", 1))
        g.close()
        self.assertEqual(events, ["closed"])

    def test_early(self):
        events = []
        g = session(events)
        next(g)
        g.close()
        g.close()
        self.assertEqual(events, ["closed"])
        with self.assertRaises(StopIteration):
            next(g)

    def test_throw(self):
        events = []
        g = session(events)
        next(g)
        with self.assertRaises(LookupError):
            g.throw(LookupError("cancel"))
        self.assertEqual(events, ["closed"])


if __name__ == "__main__":
    unittest.main()
```

The child returns a delivery count. The yield from expression receives that value upon normal termination, after the finally block runs. The outer generator then yields the final pair. Closing during delegation still runs cleanup but skips the ordinary completion pair. Zero is a delivery, so check None by identity.

## Lab · 40 points

Award 10 for grouping and single-pass behavior, 8 for the two-key argument contract and eviction, 6 for the report and preservation, 10 for independent tests and 6 for the trace and resource trade-offs.

```python
from functools import lru_cache
from itertools import chain, groupby
from operator import itemgetter
import unittest


def runs(batches):
    for code, group in groupby(chain.from_iterable(batches), key=itemgetter(0)):
        yield code, sum(count for _, count in group)


def make_labeler(builds):
    @lru_cache(maxsize=2)
    def label(branch, revision):
        builds.append((branch, revision))
        return f"{branch}@{revision}"
    return label


def report(batches, revision, label):
    return [(label(code, revision), n) for code, n in runs(batches)]


class DeliveryTests(unittest.TestCase):
    def test_report(self):
        rows = [[("W", 2), ("E", 1)], [], [("E", 3), ("W", 0)]]
        original = [batch.copy() for batch in rows]
        events = []
        label = make_labeler(events)
        self.assertEqual(report(rows, "r1", label),
                         [("W@r1", 2), ("E@r1", 4), ("W@r1", 0)])
        self.assertEqual(rows, original)
        self.assertEqual(events, [("W", "r1"), ("E", "r1")])

    def test_once(self):
        batches = (iter(b) for b in [[("A", 3)], [("A", 4)], [("B", 2)]])
        self.assertEqual(list(runs(batches)), [("A", 7), ("B", 2)])
        self.assertEqual(list(runs([[], []])), [])
        self.assertEqual(list(runs([])), [])

    def test_stream(self):
        def source():
            yield ("A", 4)
            yield ("B", 2)
            raise AssertionError("eager read")
        stream = runs([source()])
        self.assertEqual(next(stream), ("A", 4))
        stream.close()

    def test_eviction(self):
        events = []
        label = make_labeler(events)
        keys = [("W", "r1"), ("E", "r1"), ("W", "r1"), ("W", "r2"), ("E", "r1")]
        self.assertEqual([label(*key) for key in keys],
                         ["W@r1", "E@r1", "W@r1", "W@r2", "E@r1"])
        self.assertEqual(events, [keys[0], keys[1], keys[3], keys[4]])
        self.assertEqual(tuple(label.cache_info()), (1, 4, 2, 2))
        label.cache_clear()
        self.assertEqual(label.cache_info().currsize, 0)
        label("W", "r2")
        self.assertEqual(len(events), 5)

    def test_independent(self):
        a, b = [], []
        first, second = make_labeler(a), make_labeler(b)
        first("X", "r1")
        self.assertEqual(b, [])
        second("X", "r1")
        self.assertEqual(a, [("X", "r1")])
        self.assertEqual(b, a)


if __name__ == "__main__":
    unittest.main()
```

The second W@r1 refreshes its position. W@r2 displaces E@r1. The final E@r1 misses and displaces W@r1. Four builds and one hit result. A revision is a distinct input even for the same branch. Immutable label strings support reuse. A cached generator would share its consumption state. Sorting merges separated chronological runs. The streaming phase needs little additional storage, but the report still retains a list of outputs and the cache retains keys and values.

## Quiz · 20 points

One point for a correct conclusion and one for its explanation.

1. No yield is suspended yet. Use next or send(None) first.
2. The caller receives 2 then 7. The second value is explicitly yielded by the delegator after the child returns it.
3. The call returns zero because that is the next yield. Without a handler the exception would reach the caller.
4. Closing injects GeneratorExit. Finally can release resources. Yielding during this close can raise RuntimeError.
5. E, W, E. Sorting would merge the separated E runs and lose chronological boundaries.
6. The iterators share the source. Consume or materialize each group before advancing.
7. The pair supplies two separate positional arguments. A partially bound leading argument supplies the first of three while the pair supplies the remaining two.
8. Accumulation yields 3, 4 and 8. Reduction returns only 8 after starting from zero.
9. Y leaves and one hit occurred. Reading X again refreshed its position.
10. A rename can leave a stale result. Include a revision in the key or explicitly invalidate the cache on change.

## Recovery

Map HW and Q1–4 to generator control, run tests and Q5–8 to pipeline choices and eviction evidence with Q9–10 to memoization. Below 85% on a skill, trace a fresh cancellation, different batch boundaries or a different key sequence and reassess under course policy.
