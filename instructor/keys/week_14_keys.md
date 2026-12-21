# Pack 14 · Private assessment guide

Discuss homework after a genuine attempt. Keep quiz solutions private until full submission. Run each reference independently.

## HW-017 · 20 points

```python
from abc import ABC, abstractmethod
import unittest

class Label(ABC):
    def show(self, branch: str) -> str:
        clean = branch.strip()
        if not clean:
            raise ValueError("empty branch")
        return "Desk " + self._name(clean)

    @abstractmethod
    def _name(self, branch: str) -> str:
        pass

class Plain(Label):
    def _name(self, branch: str) -> str:
        return branch

class Loud(Label):
    def _name(self, branch: str) -> str:
        return branch.upper()

class LabelTests(unittest.TestCase):
    def test_abstract(self):
        with self.assertRaises(TypeError):
            Label()

    def test_plain(self):
        self.assertEqual(Plain().show("  Bay  "), "Desk Bay")

    def test_loud(self):
        self.assertEqual(Loud().show("  Bay  "), "Desk BAY")

    def test_blank(self):
        for provider in [Plain(), Loud()]:
            with self.assertRaises(ValueError):
                provider.show("   ")

if __name__ == "__main__":
    unittest.main()
```

Abstract base and marked hook 4. Cleaning 2, blank rejection 2 and single prefix 1. Each concrete result 2. Test construction 1, exact output checks 2 and both rejections 2. Evidence 1 and identifying show as the place to check cleaned length 1. The reference runs four tests.

## Lab · 40 points

```python
from abc import ABC, abstractmethod
from typing import Protocol
import unittest

COUNTS = [0, 3, -1, True, "2", 1]

class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...

def validate(count):
    if type(count) is not int:
        raise TypeError("plain integer required")
    if count < 0:
        raise ValueError("negative count")

class Report(ABC):
    def render(self, count: int) -> str:
        validate(count)
        return self._body(count)

    @abstractmethod
    def _body(self, count: int) -> str:
        pass

class Compact(Report):
    def _body(self, count: int) -> str:
        return str(count)

class Board(Report):
    def _body(self, count: int) -> str:
        return "Loans " + str(count)

class Partner:
    def __init__(self):
        self.calls = []

    def render(self, count: int) -> str:
        self.calls.append(count)
        return "Partner " + str(count)

def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    results = []
    rejected = 0
    for value in values:
        try:
            validate(value)
        except (TypeError, ValueError):
            rejected += 1
            continue
        text = provider.render(value)
        if not isinstance(text, str):
            raise TypeError("expected report text")
        results.append(text)
    return results, rejected

class Number:
    def render(self, count):
        return count

class Broken:
    def render(self, count):
        raise ValueError("provider defect")

class Constant:
    def render(self, count):
        return "1"

class ReportTests(unittest.TestCase):
    def test_abstract(self):
        with self.assertRaises(TypeError):
            Report()

    def test_boundary(self):
        with self.assertRaises(TypeError):
            Board().render(True)
        with self.assertRaises(ValueError):
            Board().render(-1)

    def test_concrete(self):
        self.assertEqual(batch(Compact(), COUNTS), (["0", "3", "1"], 3))
        self.assertEqual(batch(Board(), COUNTS), (["Loans 0", "Loans 3", "Loans 1"], 3))

    def test_partner(self):
        partner = Partner()
        self.assertEqual(batch(partner, COUNTS), (["Partner 0", "Partner 3", "Partner 1"], 3))
        self.assertEqual(partner.calls, [0, 3, 1])
        self.assertEqual(Partner().calls, [])

    def test_empty(self):
        self.assertEqual(batch(Board(), []), ([], 0))

    def test_result_type(self):
        with self.assertRaises(TypeError):
            batch(Number(), [2])

    def test_provider_fault(self):
        with self.assertRaises(ValueError):
            batch(Broken(), [2])

    def test_constant_is_wrong(self):
        expected = (["0", "3"], 0)
        self.assertEqual(batch(Compact(), [0, 3]), expected)
        self.assertNotEqual(batch(Constant(), [0, 3]), expected)

if __name__ == "__main__":
    unittest.main()
```

Protocol 4 for a compatible signature. Template 8 split equally between validation and abstract delegation. Compact and Board 2 each, Partner 4 for independence, output and instance history. Batch 8 for input filtering, one call per valid input, result type and exception separation, 2 each. Tests 9 for exact samples 3, direct failures 2, empty and isolation 2, defective providers 2. Reasoning 3 for eight-test evidence, the untrusted provider boundary and reusable input validation. Equivalent designs can have different test counts.

## Quiz · 20 points

One point for each conclusion and one for its explanation.

1. Empty() raises TypeError during instantiation because _text is still abstract.
2. B0. Badge.show accepts zero and dispatches to Good._text.
3. No. The negative guard raises ValueError before the hook.
4. Construction works because the name has a concrete implementation. The call fails with TypeError when given the additional argument.
5. Negative values can bypass validation. Try -1 with a text conversion that otherwise accepts it.
6. `if type(n) is not int: raise TypeError("integer required")`. True is a bool and bool inherits int.
7. Yes. Structural subtyping recognizes a compatible method without explicit ancestry.
8. Adding a string suffix to the integer raises TypeError. Annotations do not convert values.
9. Inputs 1 and 2 should give B1! and B2! respectively. A constant passes the first and fails the second.
10. A runtime protocol check looks for required members. Exercise actual calls with boundary cases and exact outputs to verify signature compatibility and semantics.

## Recovery

Review abstraction (1–4), shared validation (5–6) and provider behavior (7–10) separately against 85% with practical evidence. Draw a call path, separate construction from invocation or trace a recording substitute. Practice with a receipt. Retest using a fictional occupancy sign with a new upper limit, an independent provider and a wrong constant string. Preserve attempt history.
