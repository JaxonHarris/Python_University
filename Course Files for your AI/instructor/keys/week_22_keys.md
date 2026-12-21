# Pack 22 · Instructor only

## HW-025 · 20 points

Award 8 for both constraints and target, 3 for ordered unique results without mutation, 5 for independent cases and 4 for diagnosis and next steps.

```python
import unittest


def choices(builds, first, second, target):
    lower = max(first[0], second[0])
    upper = min(first[1], second[1])
    return sorted({version for version, platform in builds
                   if platform == target and lower <= version < upper})


class ChoiceTests(unittest.TestCase):
    def setUp(self):
        self.builds = [((1, 11), "a"), ((1, 10), "a"), ((1, 12), "a"),
                       ((1, 9), "a"), ((1, 10), "a"), ((1, 11), "b")]
        self.x = ((1, 9), (2, 0))
        self.y = ((1, 10), (1, 12))

    def test_limits(self):
        self.assertEqual(choices(self.builds, self.x, self.y, "a"),
                         [(1, 10), (1, 11)])

    def test_first_bound(self):
        self.assertEqual(choices(self.builds, ((1, 11), (1, 12)), self.x, "a"),
                         [(1, 11)])

    def test_numeric_and_preserve(self):
        before = self.builds.copy()
        self.assertEqual(choices(self.builds, self.x, self.x, "a"),
                         [(1, 9), (1, 10), (1, 11), (1, 12)])
        self.assertEqual(self.builds, before)

    def test_missing(self):
        self.assertEqual(choices(self.builds, self.x, self.y, "c"), [])
        self.assertEqual(choices([], self.x, self.y, "a"), [])

    def test_disjoint(self):
        self.assertEqual(choices(self.builds, ((1, 8), (1, 10)), self.y, "a"), [])


if __name__ == "__main__":
    unittest.main()
```

East accepts 1.10 once. West accepts 1.11. A missing compatible build calls for an approved artifact for the target or a supported deployment target. Contradictory constraints require revisiting component versions and testing the combination. A second copy of the same incompatible release cannot help.

## Lab · 40 points

Award 10 for correct categories, 10 for complete branch results and validation, 8 for independent tests and preservation, 6 for a supported tool choice and 6 for a decision tied to verification evidence.

```python
import unittest
from copy import deepcopy


def differences(expected, observed):
    changes = []
    for name in sorted(expected.keys() | observed.keys()):
        if name not in expected:
            changes.append((name, "unexpected"))
        elif name not in observed:
            changes.append((name, "missing"))
        elif expected[name] != observed[name]:
            changes.append((name, "changed"))
    return changes


def audit(expected, runtime, branches):
    if "catalog" not in expected:
        raise ValueError("catalog required")
    report = []
    for name in sorted(branches):
        actual, inventory = branches[name]
        report.append((name, actual == runtime, differences(expected, inventory)))
    return report


class AuditTests(unittest.TestCase):
    def test_changes(self):
        self.assertEqual(differences({"x": "2", "a": "3"}, {"b": "2", "x": "1"}),
                         [("a", "missing"), ("b", "unexpected"), ("x", "changed")])

    def test_order_clean(self):
        spec = {"catalog": "2"}
        sites = {"Z": ("r", spec.copy()), "A": ("s", spec.copy())}
        self.assertEqual(audit(spec, "r", sites), [("A", False, []), ("Z", True, [])])

    def test_combined(self):
        spec = {"catalog": "2"}
        sites = {"L": ("s", {"x": "1"})}
        before = deepcopy((spec, sites))
        self.assertEqual(audit(spec, "r", sites),
                         [("L", False, [("catalog", "missing"), ("x", "unexpected")])])
        self.assertEqual((spec, sites), before)

    def test_empty(self):
        self.assertEqual(audit({"catalog": "1"}, "r", {}), [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            audit({"chart": "1"}, "r", {})


if __name__ == "__main__":
    unittest.main()
```

Hill has the approved runtime but render is 1.8 instead of 1.9. Lake uses base, has unexpected draft and lacks render. Hold both. Rebuild from target-specific approved artifacts and matching interpreter. A Python-only team could use a reviewed uv.lock with uv or use an isolated venv with pip and a fully pinned, hash-checked list. Confirm sources and dependency closure. Native libraries may require separate build selections. A release reviewer checks artifact identity and the operations owner compares a generated sample receipt to the expected text and layout before escalation for approval.

## Quiz · 20 points

Give one point per conclusion and one for its supporting reason.

1. Compare executable paths and environment prefixes. The Python version alone does not select one installation.
2. Activation changes the current shell environment. The editor can retain its configured interpreter.
3. The named interpreter runs its pip module. Shell lookup for a separate pip executable is unnecessary.
4. Only 1.10. The overlap starts there and excludes 1.12.
5. Character comparison ranks the digit 9 above 1. Compare numeric pairs for these two-component versions.
6. Hold until a compatible approved file or a validated supported alternative exists. A version match alone is insufficient.
7. Backtracking revisits a previous candidate to try to satisfy the combined constraints.
8. A range permits choices. A lock records resolved choices for supported conditions.
9. Unexpected additions are invisible. Compare the union of names or compute the extra names separately.
10. Accept distinct justified checks such as artifact digest against an approved manifest and a service test against a known report.

## Recovery

Use Q1–3 and the lab runtime comparison for isolation. Use HW and Q4–7 for compatibility. Use lab drift evidence and Q8–10 for reproducibility. Below 85% per skill, revisit the corresponding lesson and reassess with changed runtime names, boundary pairs and a different mismatched inventory. Keep the original grade under course policy.
