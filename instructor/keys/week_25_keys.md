# Pack 25 · Instructor only

## HW-028 · 20 points

Award 4 for storage and writable fields, 6 for formats, error handling and reused conversion, 6 for independent tests, and 4 for the inheritance and measurement explanation.

```python
import unittest


class Shelf:
    __slots__ = ("aisle", "bay")

    def __init__(self, aisle, bay):
        self.aisle = aisle
        self.bay = bay

    def __format__(self, spec):
        if spec == "":
            return f"{self.aisle}{self.bay}"
        if spec == "tag":
            return f"{self.aisle}-{self.bay:02d}"
        raise ValueError("unknown shelf format")

    def __bytes__(self):
        return format(self, "tag").encode("ascii")


class ShelfTests(unittest.TestCase):
    def test_example(self):
        shelf = Shelf("C", 4)
        self.assertEqual(f"{shelf}", "C4")
        self.assertEqual(f"{shelf:tag}", "C-04")
        self.assertEqual(bytes(shelf), b"C-04")

    def test_limits(self):
        self.assertEqual(bytes(Shelf("A", 0)), b"A-00")
        self.assertEqual(bytes(Shelf("Z", 99)), b"Z-99")

    def test_change(self):
        shelf = Shelf("A", 2)
        shelf.bay = 8
        shelf.aisle = "M"
        self.assertEqual(bytes(shelf), b"M-08")

    def test_bad_format(self):
        with self.assertRaises(ValueError):
            format(Shelf("X", 3), "detail")

    def test_layout(self):
        shelf = Shelf("A", 2)
        self.assertFalse(hasattr(shelf, "__dict__"))
        with self.assertRaises(AttributeError):
            shelf.bya = 9


if __name__ == "__main__":
    unittest.main()
```

In this hierarchy an ordinary subclass regains a dictionary unless it explicitly declares slots. Empty slots preserve the restriction for a child without new fields. Compare retained memory for equal-sized collections of ordinary and slotted instances with the same field values, taking a baseline before each creation. Include separate dictionaries and repeat under the same runtime.

## Lab · 40 points

Award 6 for a fresh module and correct exports, 10 for deferred computation and event behavior, 6 for safe invalidation, 4 for independent state and unknown names, 8 for tests and 6 for reasoning about scope and data exposure.

```python
from types import ModuleType
import unittest


def make_branch(name, codes, events):
    module = ModuleType(name)
    module.branch = name
    module.__all__ = ["branch", "summary"]

    def load(key):
        if key != "summary":
            raise AttributeError(key)
        events.append(name)
        module.summary = f"{name}/{len(set(codes))}"
        return module.summary

    module.__getattr__ = load
    module.__dir__ = lambda: list(module.__all__)
    return module


def invalidate(module):
    vars(module).pop("summary", None)


class BranchTests(unittest.TestCase):
    def setUp(self):
        self.events = []
        self.codes = ["A", "B", "A"]
        self.site = make_branch("Bay", self.codes, self.events)

    def test_discovery(self):
        self.assertIsInstance(self.site, ModuleType)
        self.assertEqual(self.site.__name__, "Bay")
        self.assertEqual(self.site.branch, "Bay")
        self.assertEqual(self.site.__all__, ["branch", "summary"])
        self.assertEqual(dir(self.site), ["branch", "summary"])
        self.assertNotIn("summary", vars(self.site))
        self.assertEqual(self.events, [])

    def test_cold(self):
        self.assertIsNone(invalidate(self.site))
        invalidate(self.site)
        self.assertEqual(self.events, [])
        self.assertNotIn("summary", vars(self.site))

    def test_missing(self):
        with self.assertRaises(AttributeError):
            self.site.typo
        self.assertEqual(self.events, [])

    def test_refresh(self):
        self.assertEqual(self.site.summary, "Bay/2")
        self.assertEqual(self.codes, ["A", "B", "A"])
        self.assertEqual(vars(self.site)["summary"], "Bay/2")
        self.codes.append("C")
        self.assertEqual(self.site.summary, "Bay/2")
        self.assertEqual(self.events, ["Bay"])
        self.assertIsNone(invalidate(self.site))
        invalidate(self.site)
        self.assertEqual(self.events, ["Bay"])
        self.assertEqual(self.site.summary, "Bay/3")
        self.assertEqual(self.events, ["Bay", "Bay"])
        self.assertEqual(self.site.branch, "Bay")

    def test_two_branches(self):
        other_events = []
        other = make_branch("Elm", [], other_events)
        self.assertIsNot(self.site, other)
        self.assertEqual(other.summary, "Elm/0")
        self.assertEqual(self.events, [])
        self.assertEqual(self.site.summary, "Bay/2")
        invalidate(self.site)
        self.assertEqual(other.summary, "Elm/0")
        self.assertEqual(other_events, ["Elm"])


if __name__ == "__main__":
    unittest.main()
```

A call to hasattr attempts the lookup, so it can trigger a build even during invalidation. The namespace dictionary allows removing an existing value directly. Each call to make_branch supplies fresh bindings for its module, code list and events. The closure retains the original list and observes later appends when the cache is refreshed. The code accepting a delivery should invalidate the corresponding branch after the update. Wildcard import may request every declared name. Explicit access narrows the dependency. Other attributes remain reachable, so keep sensitive content out.

## Quiz · 20 points

One point per conclusion and one per supporting reason.

1. The code slot accepts a value. An undeclared colour raises AttributeError because there is no instance dictionary here.
2. A dictionary can appear. Declare empty slots to add no storage to this slotted hierarchy.
3. __format__ receives the specifier and returns str. __bytes__ supplies bytes.
4. UnboundLocalError. The assignment makes zone local throughout the function and the earlier read has no value.
5. Use nonlocal to rebind an existing enclosing function variable instead of creating a new local.
6. An unused feature can avoid loading work. Exercise that path to reveal a missing or incompatible dependency before deployment.
7. The later import can overwrite render. Import modules under distinct aliases and use qualified names.
8. The ordinary helper remains accessible. The list controls wildcard exports.
9. No. __dir__ can advertise a name separately from __getattr__ supplying its value on a missing lookup.
10. Ordinary lookup finds the stored result. Invalidate it after a change or use an explicit refresh policy.

## Recovery

Use HW and Q1–3 for layout and protocols, Q4–7 and the L074 ticket for scopes, and lab evidence with Q8–10 for module interfaces. Below 85% on any skill, revisit that lesson and reassess with a new format, a nested name conflict or a fresh pair of lazy records. Preserve attempt history under course policy.
