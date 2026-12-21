# Pack 31 · Instructor only

## HW-034 · 20 points

Award 6 for validation, 6 for label precedence, 5 for boundary tests and 3 for assigning translation to presentation so the underlying rule stays stable.

```python
import unittest


def room(seats, booked):
    if type(seats) is not int or type(booked) is not int or not 0 <= booked <= seats:
        raise ValueError
    if seats == 0:
        return "closed"
    return "full" if booked == seats else "space"


class Cases(unittest.TestCase):
    def test_labels(self):
        for a, b, label in [(0,0,"closed"), (3,3,"full"), (4,3,"space")]:
            self.assertEqual(room(a,b), label)

    def test_invalid(self):
        for pair in [(2,3), (3,-1), (True,0), (3,False), (2.0,1)]:
            with self.assertRaises(ValueError):
                room(*pair)


unittest.main()
```

## Lab · 40 points

Award 8 for classification, 8 for a single correctly targeted call and narrow handling, 8 for fresh minimal replies and preservation, 10 for tests and 6 for results and reasoning. An unknown signal avoids advertising unconfirmed space but may discourage visits. Count timeouts without retaining records.

```python
import unittest
from unittest.mock import Mock


def classify(row):
    n = row.get("free")
    if type(n) is not int or n < 0:
        return "unknown"
    return "space" if n else "full"


def display(code, read):
    try:
        row = read(code)
    except TimeoutError:
        state = "unknown"
    else:
        state = classify(row)
    return {"branch": code, "state": state}


class Cases(unittest.TestCase):
    def test_fields(self):
        for n, expected in [(2,"space"), (0,"full"), (-1,"unknown"),
                            (True,"unknown"), ("1","unknown"), (None,"unknown")]:
            row = {"note":"staff", "added":"extra"}
            if n is not None:
                row["free"] = n
            before = row.copy()
            source = Mock(return_value=row)
            reply = display("Bay", source)
            source.assert_called_once_with("Bay")
            self.assertEqual(reply, {"branch":"Bay", "state":expected})
            self.assertEqual(row, before)

    def test_failures(self):
        source = Mock(side_effect=TimeoutError())
        self.assertEqual(display("Hill", source), {"branch":"Hill", "state":"unknown"})
        source.assert_called_once_with("Hill")
        with self.assertRaises(KeyError):
            display("Bay", Mock(side_effect=KeyError()))

    def test_independent(self):
        source = Mock(return_value={"free":1})
        a = display("Bay", source)
        b = display("Bay", source)
        a.clear()
        self.assertEqual(b, {"branch":"Bay", "state":"space"})


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Change the reader. The policy still receives the same values.
2. Supply the effective date explicitly. A global clock changes between runs.
3. Boolean is an integer subclass and False compares equal to zero. Check exact type for this contract.
4. The call happens immediately. Its result may lack the callable interface the service expects.
5. It raises TimeoutError because each call consumes the next sequence entry.
6. No. The fake ignores the argument. Check recorded calls or vary results by branch.
7. No. A missing key has a different cause and could signal a programming defect.
8. The tag is copied too. Select just the approved fields.
9. Require state to belong to the approved vocabulary. Key checks alone ignore values.
10. The log retains internal data. Restrict diagnostics to approved signals too.

## Recovery

Use homework and Q1–3 for policy, reader tests and Q4–7 for injection, and response tests with Q8–10 for disclosure. Retry with a new staff-only field. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
