# HW-042
## Write one test for each case
Labels: common
Every test has a name that says what goes wrong in it. If one fails, the name alone tells you which case it was, and the others still run. `setUp` gives each test a fresh source, so no test can disturb the next one. The patch ends with its `with` block, even after an error.
```python
class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.source = Source()

    def test_zero_copies(self):
        with patch.object(self.source, "read", return_value=0) as read:
            self.assertEqual(display(self.source, "Bay"), "full")
        read.assert_called_once_with("Bay")

    def test_timeout(self):
        with patch.object(self.source, "read", side_effect=TimeoutError()) as read:
            self.assertEqual(display(self.source, "Bay"), "unknown")
        read.assert_called_once_with("Bay")

    def test_other_error_and_restored_source(self):
        with self.assertRaises(ValueError):
            with patch.object(self.source, "read", side_effect=ValueError()) as read:
                display(self.source, "Bay")
        read.assert_called_once_with("Bay")
        self.assertEqual(display(self.source, "Bay"), "space")
```
## Put the cases into a table
Each line of the table holds the expected reply and the behavior of the fake reader. `**behavior` passes the dictionary on as `return_value=0` or `side_effect=...`. With `subTest`, all lines are checked even if one fails. A fourth case would be one more line. The error that escapes does not fit into the table, so it has its own tests.
```python
class RehearsalTests(unittest.TestCase):
    def test_replies(self):
        cases = [("full", {"return_value": 0}),
                 ("space", {"return_value": 3}),
                 ("unknown", {"side_effect": TimeoutError()})]
        for reply, behavior in cases:
            with self.subTest(reply=reply):
                source = Source()
                with patch.object(source, "read", **behavior) as read:
                    self.assertEqual(display(source, "Bay"), reply)
                read.assert_called_once_with("Bay")

    def test_other_error_escapes(self):
        source = Source()
        with patch.object(source, "read", side_effect=ValueError()) as read:
            with self.assertRaises(ValueError):
                display(source, "Bay")
        read.assert_called_once_with("Bay")

    def test_source_is_normal_after_an_error(self):
        source = Source()
        with self.assertRaises(ValueError):
            with patch.object(source, "read", side_effect=ValueError()):
                display(source, "Bay")
        self.assertEqual(display(source, "Bay"), "space")
```
## Move the repeated steps into a helper
`rehearse` sets up the source, patches it and checks the call. The tests only say what the reader does and what should come out. The helper also checks after each patch that the normal source is back. Its `finally` makes sure that this happens even when an error is on its way out.
```python
from unittest.mock import call, patch


class RehearsalTests(unittest.TestCase):
    def rehearse(self, **behavior):
        source = Source()
        try:
            with patch.object(source, "read", **behavior) as read:
                return display(source, "Bay")
        finally:
            self.assertEqual(read.call_args_list, [call("Bay")])
            self.assertEqual(display(source, "Bay"), "space")

    def test_zero_copies(self):
        self.assertEqual(self.rehearse(return_value=0), "full")

    def test_timeout(self):
        self.assertEqual(self.rehearse(side_effect=TimeoutError()), "unknown")

    def test_other_error(self):
        with self.assertRaises(ValueError):
            self.rehearse(side_effect=ValueError())
```

# LAB-39
## Leave at the first problem
Labels: common
Both functions go through the rules in the order of the instructions and return as soon as one is broken. The `except` names three errors: broken JSON, a missing field and a value that is not a dictionary. In `decision`, "hold" comes before "stop", because incomplete evidence cannot prove a problem.
```python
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
    if len(expected) < 3 or not receipts:
        return "hold"
    if control.keys() != expected.keys() or candidate.keys() != expected.keys():
        return "hold"
    if not compatible(receipts):
        return "stop"
    for snapshot, label in expected.items():
        old_label, old_ms = control[snapshot]
        new_label, new_ms = candidate[snapshot]
        if old_label != label or new_label != label or new_ms - old_ms > 5:
            return "stop"
    return "widen"
```
## Check one item, then ask about all
`reads_back` judges a single receipt and `is_safe` a single snapshot. `all` then asks the question for every one of them and stops at the first `False`. An empty list needs its own check: `all` of nothing is `True`, and that would be wrong here.
```python
def reads_back(text, key, result):
    try:
        return previous(text) == (key, result)
    except (json.JSONDecodeError, KeyError, TypeError):
        return False


def compatible(receipts):
    return len(receipts) > 0 and all(reads_back(*receipt) for receipt in receipts)


def is_safe(label, old, new):
    return old[0] == label and new[0] == label and new[1] <= old[1] + 5


def decision(expected, control, candidate, receipts):
    same_ids = expected.keys() == control.keys() == candidate.keys()
    if len(expected) < 3 or not same_ids or not receipts:
        return "hold"
    safe = all(is_safe(label, control[snapshot], candidate[snapshot])
               for snapshot, label in expected.items())
    return "widen" if safe and compatible(receipts) else "stop"
```
## Compare whole lists and dictionaries
`compatible` reads all receipts in one go and compares two lists. In `decision`, the labels of each side form a dictionary that must be equal to `expected`. There are no loops with special cases. But the code does all the work even if the first receipt is already broken, and it cannot say which one it was.
```python
def compatible(receipts):
    try:
        read = [previous(text) for text, key, result in receipts]
    except (json.JSONDecodeError, KeyError, TypeError):
        return False
    return read != [] and read == [(key, result) for text, key, result in receipts]


def labels(answers):
    return {snapshot: label for snapshot, (label, ms) in answers.items()}


def decision(expected, control, candidate, receipts):
    if len(expected) < 3 or not receipts:
        return "hold"
    if set(control) != set(expected) or set(candidate) != set(expected):
        return "hold"
    slowdowns = [candidate[snapshot][1] - control[snapshot][1] for snapshot in expected]
    if labels(control) != expected or labels(candidate) != expected:
        return "stop"
    if max(slowdowns) > 5 or not compatible(receipts):
        return "stop"
    return "widen"
```
