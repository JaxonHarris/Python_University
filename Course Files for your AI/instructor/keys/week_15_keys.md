# Pack 15 · Instructor only

## HW-018 · 20 points

Independent state 6, validation and numbering 4, batch 4, four tests 4, explanation and evidence 2. Each make_roll invocation creates a binding. Aliases keep the same binding alive. Check that invalid input consumes no number.

```python
import unittest

def make_roll(prefix):
    number = 0
    def issue(code):
        nonlocal number
        code = code.strip()
        if not code:
            raise ValueError("blank")
        number += 1
        return prefix, number, code
    return issue

def issue_all(issue, codes):
    return [issue(code) for code in codes]

class RollTests(unittest.TestCase):
    def test_two(self):
        a, b = make_roll("B"), make_roll("B")
        self.assertEqual([a(" X "), b("Y")], [("B",1,"X"), ("B",1,"Y")])
    def test_alias(self):
        a = make_roll("A")
        b = a
        a("M")
        self.assertEqual(b("N"), ("A",2,"N"))
    def test_blank(self):
        a = make_roll("A")
        a("M")
        with self.assertRaises(ValueError):
            issue_all(a, [" ", "skip"])
        self.assertEqual(a("N")[1], 2)
    def test_batch(self):
        a = make_roll("E")
        self.assertEqual(issue_all(a, []), [])
        self.assertEqual(issue_all(a, ["Y","X"]), [("E",1,"Y"),("E",2,"X")])

if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Tag 8, record 10, forwarding and metadata 6, both orders 6, coverage 8, trace and evidence 2. The outer recorder receives the framed result. The inner recorder sees the raw result. Each error adds just the attempt.

```python
from functools import wraps
import unittest

def label(code, *, branch="Lake"):
    """Render one shelf label."""
    if code == "":
        raise ValueError("empty")
    return f"{branch}/{code}"

def tag(mark):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return mark + "[" + fn(*args, **kwargs) + "]"
        return wrapper
    return decorate

def record(events):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            events.append(("try", fn.__name__))
            result = fn(*args, **kwargs)
            events.append(("ok", result))
            return result
        return wrapper
    return decorate

out_log, in_log = [], []
outside = record(out_log)(tag("Desk")(label))
inside = tag("Desk")(record(in_log)(label))

class DisplayTests(unittest.TestCase):
    def setUp(self):
        self.a, self.b = [], []
        self.outer = record(self.a)(tag("Desk")(label))
        self.inner = tag("Desk")(record(self.b)(label))
    def test_order(self):
        for call in (self.outer, self.inner):
            self.assertEqual(call("K"), "Desk[Lake/K]")
            with self.assertRaisesRegex(ValueError, "empty"):
                call("")
        attempt = ("try","label")
        self.assertEqual(self.a,[attempt,("ok","Desk[Lake/K]"),attempt])
        self.assertEqual(self.b,[attempt,("ok","Lake/K"),attempt])
    def test_repeat(self):
        for code in ("X","Y"):
            self.assertEqual(self.inner(code=code,branch="Bay"),"Desk[Bay/"+code+"]")
        self.assertEqual(len(self.b),4)
        self.assertEqual(self.a,[])
    def test_metadata(self):
        for call in (self.outer,self.inner):
            self.assertEqual(call.__name__, "label")
            self.assertEqual(call.__doc__, label.__doc__)
            self.assertIs(call.__wrapped__.__wrapped__, label)
    def test_once(self):
        calls = []
        @record(self.a)
        @tag("A")
        def spy(x):
            calls.append(x)
            return x
        self.assertEqual(spy("Map"),"A[Map]")
        self.assertEqual(calls,["Map"])
    def test_identity(self):
        token = []
        self.assertIs(record(self.a)(lambda: token)(),token)
        self.assertIs(self.a[-1][1],token)

if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

One point each for conclusion and explanation.

1. 3 6 3. The first two calls share state and the third starts from 2.
2. It returns the nested function step. Returning a callable qualifies.
3. UnboundLocalError. Local assignment makes the earlier read in += unbound.
4. b = stepper() creates a fresh enclosing scope.
5. Evaluate A then B in source order. Apply B then A by nesting.
6. ABC! because C! receives B and finally A as prefixes.
7. ("C",) and {"end":"!"}. The stars collect positional and keyword arguments separately.
8. TypeError. The original requires end to be passed by keyword.
9. shelf. Each @wraps(fn) copies its wrapped name.
10. BC. including the final period. One __wrapped__ access removes A and leaves B.

## Recovery

Check each skill at 85% using homework and Q1–4 for closure state, lab and Q5–10 for wrapper behavior. For a gap, draw separate binding boxes or mark wrapper entry and exit. Retest with fresh prefixes, initial values and an error path under the original conditions. Follow course policy before advancing.
