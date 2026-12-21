# Pack 45 · Instructor only

## HW-048 · 20 points

Award 8 for channel counts, 4 for zero-volume handling, 5 for cases and preservation and 3 for explaining why zero automatic choices leave no denominator.

```python
import unittest


def outcomes(rows):
    result = {}
    for name in ("web","kiosk"):
        pairs = [(actual,pred) for channel,actual,pred in rows if channel == name]
        auto = [(a,p) for a,p in pairs if p != "DESK"]
        result[name] = len(pairs), len(auto), sum(a != p for a,p in auto)
    return result


class Cases(unittest.TestCase):
    def test_channels(self):
        rows = [("web","H","L"), ("web","L","H"), ("web","H","H"),
                ("web","L","DESK"), ("kiosk","L","DESK")]
        before = rows.copy()
        result = outcomes(rows)
        self.assertEqual(result, {"web":(4,3,2), "kiosk":(1,0,0)})
        self.assertEqual(sum(v[0] for v in result.values()),len(rows))
        self.assertEqual(rows,before)

    def test_empty(self):
        self.assertEqual(outcomes([]), {"web":(0,0,0),"kiosk":(0,0,0)})


unittest.main()
```

## Lab · 40 points

Award 10 for complete channel reporting, 8 for fractional changes, 6 for priority and thresholds, 10 for tests and 6 for calculations and advice. Offers rose from 16 of 100 to 34 of 100. Web stayed at ten percent and kiosk at forty. Kiosk volume rose from twenty to eighty. Verify channel tagging and independently label matched cases before judging accuracy.

```python
from fractions import Fraction
import unittest


def monitor(before, after):
    result = {}
    for name in ("web","kiosk"):
        first, n = before.get(name,(0,0))
        last, m = after.get(name,(0,0))
        if not n or not m:
            result[name] = ("missing",None)
            continue
        delta = Fraction(last,m) - Fraction(first,n)
        if min(n,m) < 20:
            label = "sparse"
        elif delta >= Fraction(1,10):
            label = "review"
        else:
            label = "stable"
        result[name] = label, delta
    return result


class Cases(unittest.TestCase):
    def test_boundary(self):
        for a,b,label,d in [((2,20),(4,20),"review",Fraction(1,10)),
                            ((2,20),(7,40),"stable",Fraction(3,40)),
                            ((4,20),(2,20),"stable",Fraction(-1,10)),
                            ((0,19),(4,20),"sparse",Fraction(1,5)),
                            ((0,20),(19,19),"sparse",Fraction(1))]:
            self.assertEqual(monitor({"web":a},{"web":b})["web"],(label,d))

    def test_missing(self):
        absent = {"web":("missing",None),"kiosk":("missing",None)}
        self.assertEqual(monitor({},{}),absent)
        self.assertEqual(monitor({"web":(0,0),"kiosk":(1,20)},{"web":(1,20)}),absent)
        self.assertEqual(monitor({"web":(1,20)},{"web":(0,0)}),absent)

    def test_mix(self):
        a = {"web":(8,80),"kiosk":(8,20)}
        b = {"web":(2,20),"kiosk":(32,80)}
        before = a.copy(),b.copy()
        self.assertEqual(monitor(a,b), {"web":("stable",Fraction(0)),
                                        "kiosk":("stable",Fraction(0))})
        self.assertEqual((a,b),before)


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Seven tenths. The seven remaining cases receive page routes.
2. Two sixths. Referrals are excluded from the automatic denominator.
3. The simple average gives equal channel weight while pooling weights each by its denominator.
4. Twenty points. One fifth of the group changed.
5. Ten percentage points. Subtract the original percentage from the later one.
6. The small denominator shows the limited evidence and preserves visibility of the group.
7. No. It describes a fixed perturbation without estimating sampling probabilities.
8. Yes. Both windows meet minimum volume and the rise is exactly ten percentage points.
9. The entries might represent nonconsecutive weeks. Check their period labels.
10. No. Traffic mix or collection changes can alter offers. Independent reference labels are needed to assess accuracy.

## Recovery

Use Q1–3 with channel counts, Q4–7 with the sensitivity exercise and Q8–10 with the monitoring tests. Reassess with unchanged volumes and one channel just below the threshold. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
