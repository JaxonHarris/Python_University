# Pack 44 · Instructor only

## HW-047 · 20 points

Award 4 for validation, 6 for formulas, 4 for independent undefined values, 4 for tests and 2 for explaining that referred cases are absent from this matrix.

```python
import unittest


def scores(tp, fp, fn):
    if any(type(n) is not int or n < 0 for n in (tp, fp, fn)):
        raise ValueError
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    return precision, recall


class Cases(unittest.TestCase):
    def test_values(self):
        self.assertEqual(scores(3,1,3), (0.75,0.5))
        self.assertEqual(scores(0,0,2), (None,0))
        self.assertEqual(scores(0,2,0), (0,None))
        self.assertEqual(scores(0,0,0), (None,None))
        self.assertEqual(scores(0,1,2), (0,0))

    def test_invalid(self):
        for args in [(-1,1,1),(1,-1,1),(0,0,-1),(True,0,0),(2,1.0,1)]:
            with self.assertRaises(ValueError):
                scores(*args)


unittest.main()
```

## Lab · 40 points

Award 8 for validation and pairing, 10 for counts, 8 for coverage and cost, 8 for tests and preservation and 6 for results and advice. Baseline covers two of six at cost four under either weight. Trial covers five of six at cost three then seven. It wins at weight two and loses at six. An offer may never become a staff request. Seek representative independent cases before any trial.

```python
import unittest
from collections import Counter


def evaluate(truth, predicted, fp_cost):
    if truth.keys() != predicted.keys():
        raise ValueError
    cells = Counter()
    offers = 0
    for key, actual in truth.items():
        result = predicted[key]
        if actual not in ("H","L") or result not in ("H","L","DESK"):
            raise ValueError
        if result == "DESK":
            offers += 1
        else:
            cells[actual, result] += 1
    tp, fp = cells["H","H"], cells["L","H"]
    fn, tn = cells["H","L"], cells["L","L"]
    coverage = (len(truth) - offers) / len(truth) if truth else None
    return tp, fp, fn, tn, offers, coverage, fp * fp_cost + fn * 3 + offers


class Cases(unittest.TestCase):
    def test_fixtures(self):
        t = dict(A="H", B="L", C="H", D="L", E="H", F="L")
        a = dict(A="H", B="DESK", C="DESK", D="L", E="DESK", F="DESK")
        b = dict(F="L", E="DESK", D="L", C="H", B="H", A="H")
        before = t.copy(), a.copy(), b.copy()
        for cost in [2,6]:
            self.assertEqual(evaluate(t,a,cost), (1,0,0,1,4,2/6,4))
            out = evaluate(t,b,cost)
            self.assertEqual(out, (2,1,0,2,1,5/6,cost+1))
            self.assertEqual(sum(out[:5]), len(t))
        self.assertEqual((t,a,b), before)

    def test_edges(self):
        self.assertEqual(evaluate({}, {}, 2), (0,0,0,0,0,None,0))
        self.assertEqual(evaluate({"a":"H"},{"a":"L"},2), (0,0,1,0,0,1,3))
        self.assertEqual(evaluate({"a":"H"},{"a":"DESK"},2), (0,0,0,0,1,0,1))

    def test_invalid(self):
        a = {"a":"H"}
        for left, right in [(a,{}), ({},a), (a,{"b":"L"}), (a,{"a":"?"}), ({"a":"DESK"},a)]:
            with self.assertRaises(ValueError):
                evaluate(left,right,2)


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. False positives. The predicted label is positive but the reference is negative.
2. False negatives. The positive case was missed.
3. Seeing the proposed answer could influence the reviewer and inflate agreement.
4. Zero. It finds none of the one actual H case despite high accuracy.
5. Three fifths. Five cases were predicted positive.
6. Precision. It has no predicted positives to divide by, while recall is zero.
7. Zero. Both predicted positives are wrong, so the denominator is two.
8. Three quarters. Count all eight eligible cases in the denominator.
9. The service declined to choose a page. Referral work and incorrect answers can carry different costs.
10. Show both rankings and the weight assumptions. The decision depends on how errors are valued.

## Recovery

Use Q1–4 and paired tests for the matrix, Q5–7 with homework for fractions and Q8–10 with the briefing for costs. Retry with a false negative and no predicted positives. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
