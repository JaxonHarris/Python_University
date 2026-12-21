# Pack 39 · Instructor only

## HW-042 · 20 points

Award 9 for the three outcomes, 5 for exact call checks, 3 for restoration and 3 for explaining that replacing display bypasses its handler.

```python
import unittest
from unittest.mock import patch


class Source:
    def read(self, code):
        return 1


def display(source, code):
    try:
        free = source.read(code)
    except TimeoutError:
        return "unknown"
    return "space" if free else "full"


class Cases(unittest.TestCase):
    def test_signs(self):
        source = Source()
        with patch.object(source, "read", return_value=0) as read:
            self.assertEqual(display(source, "Bay"), "full")
            read.assert_called_once_with("Bay")
        with patch.object(source, "read", side_effect=TimeoutError()) as read:
            self.assertEqual(display(source, "Bay"), "unknown")
            read.assert_called_once_with("Bay")

    def test_restore(self):
        source = Source()
        with self.assertRaises(ValueError):
            with patch.object(source, "read", side_effect=ValueError()) as read:
                display(source, "Bay")
        read.assert_called_once_with("Bay")
        self.assertEqual(display(source, "Bay"), "space")


unittest.main()
```

## Lab · 40 points

Award 10 for receipt checks, 10 for matched decision logic, 6 for priority and preservation, 8 for tests and 6 for results and reasoning. Stop expansion. The previous reader needs result. A missing outcome could lead to repeated work. Retain the compatible field and replay newly written success and refusal receipts through the fallback.

```python
import json
import unittest


def previous(text):
    row = json.loads(text)
    return row["key"], row["result"]


def compatible(receipts):
    if not receipts:
        return False
    for text, key, result in receipts:
        try:
            pair = previous(text)
        except (json.JSONDecodeError, KeyError, TypeError):
            return False
        if pair != (key, result):
            return False
    return True


def decision(expected, control, candidate, receipts):
    if len(expected) < 3 or not (control.keys() == expected.keys() == candidate.keys()) or not receipts:
        return "hold"
    if not compatible(receipts):
        return "stop"
    for key, label in expected.items():
        old, before = control[key]
        new, after = candidate[key]
        if old != label or new != label or after - before > 5:
            return "stop"
    return "widen"


class Cases(unittest.TestCase):
    def setUp(self):
        self.e = dict(A="full", B="space", C="full")
        self.a = {k:(v,100) for k,v in self.e.items()}
        self.b = {k:(v,105) for k,v in self.e.items()}
        self.r = [('{"key":"A","result":"reserved","v":2}',"A","reserved")]

    def verdict(self):
        return decision(self.e, self.a, self.b, self.r)

    def test_pairs(self):
        before = (self.e.copy(), self.a.copy(), self.b.copy(), self.r.copy())
        self.assertEqual(self.verdict(), "widen")
        self.assertEqual((self.e,self.a,self.b,self.r), before)
        self.b["A"] = ("full",106)
        self.assertEqual(self.verdict(), "stop")
        self.b["A"] = ("unknown",90)
        self.assertEqual(self.verdict(), "stop")
        self.a["A"] = self.b["A"] = ("space",100)
        self.assertEqual(self.verdict(), "stop")

    def test_coverage(self):
        self.assertFalse(compatible([]))
        self.assertEqual(decision(self.e,self.a,self.b,[]), "hold")
        self.b.pop("A")
        self.assertEqual(self.verdict(), "hold")
        self.a.pop("A")
        self.e.pop("A")
        self.assertEqual(self.verdict(), "hold")

    def test_receipts(self):
        for text in ["{", "[]", "{}", '{"key":"A","result":"unavailable"}']:
            self.r.append((text,"A","reserved"))
            self.assertEqual(self.verdict(), "stop")
            self.r.pop()


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. The real display handler must run to test its response to the failure. Replacing it bypasses the behavior under review.
2. The original reader works again. This checks that the temporary replacement did not leak into later work.
3. No. It exercises the exception path without measuring how long a real reader blocks.
4. They represent failed requests. Filtering them away can make the candidate appear faster.
5. Independent expected labels. Both versions could share the same defect.
6. No. Verify that both have exactly the expected IDs before pairing.
7. No. The increase is six milliseconds and exceeds the limit.
8. New writer and previous reader. Existing data remains when software reverts.
9. No. The original outcome must survive as well as the syntax.
10. Receipts preserve the effects of completed commands. Removing them can cause duplicate reservations on replay.

## Recovery

Use Q1–3 with fault tests, Q4–7 with matched comparisons and Q8–10 with compatibility tests. Repeat with equal-sized but different ID sets and a renamed field. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
