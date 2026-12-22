# Stage 2 workshops · Answer notes

One section per workshop. The dashboard shows a section after the student has tried that workshop. Workshops carry no grade.

## W1 · Import context

A suitable file is shelf/desk/check.py. Run `python3 -m shelf.desk.check` from the directory containing shelf. A changed working directory may hide a local package. It cannot install an absent external distribution. Only the external distribution needs a separate requirements entry here. Check yourself: why can dir on a string not inspect a module's members?

```python
from ..rules import valid as permitted
if __name__ == "__main__":
    print(permitted(-1), permitted(0))
```

Expect False True. To practice again, move the caller one level up and adjust the relative import.

## W2 · Object state

```python
class SmallTray(Tray):
    def capacity(self):
        return 1

a, b = Tray(), Tray()
a.tags.append("X")
assert b.tags == []
a.site = "East"
assert vars(a)["site"] == "East"
del a.site
assert a.site == "West"
assert [item.capacity() for item in (Bin(), SmallTray())] == [3, 1]
assert isinstance(t, Bin) and type(t) is not Bin and issubclass(Tray, Bin)
```

In the requested Tray override, `return self.__limit` reads the field defined inside Tray. The independent subclass above verifies the same dispatch result without editing the demonstration. Removing the instance field exposes the inherited setting. To practice again, give two trays the same list from the caller.

## W3 · Meaning and representation

After the format check, convert and reject outside 1–30. Empty, spaces and the full-width pair fail format. 00 and 31 fail range. 30 succeeds. Fixed-width ASCII decimal strings order numerically. Without padding "10" precedes "2". The explicit cause preserves the decoder's exception. To practice again, use a malformed byte sequence and valid text that is out of range.

## W4 · Exhaustion

```python
def find_index(tags, target):
    pos = 0
    while pos < len(tags):
        if tags[pos] == target:
            break
        pos += 1
    else:
        return None
    return pos

assert find_index(["A", "A"], "A") == 0
assert find_index(["B", "A"], "A") == 1
assert find_index(["B"], "A") is None
assert find_index([], "A") is None
shelves = [["A", "B"], [], ["B"]]
result = [[tag for tag in shelf if tag.startswith("A")] for shelf in shelves if shelf]
assert result == [["A"], []]
```

The outer filter tests the original shelf. Compare with None explicitly. To practice again, use only empty shelves.

## W5 · Structural matching

The trace yields bad count, unknown, unknown, bad count. The broader loan case placed first hides every valid three-field loan. Add the following before the wildcard.

```text
case ["hold", tag] | ["reserve", tag]:
    return ("hold", tag)
```

Both bind tag. A bare name captures a value instead of comparing with a fixed action. To practice again, use a tuple and an extra field.

## W6 · Closures

```python
def add_fee(fee):
    return lambda n: n + fee

counts = [-2, 0, 4]
for fee in [1, 3]:
    valid = filter(lambda n: n >= 0, counts)
    actual = list(map(add_fee(fee), valid))
    assert actual == [n + fee for n in counts if n >= 0]
    print(actual)
```

Expect [1, 5] and [3, 7]. Adding 3 first would admit -2. To practice again, use a zero fee and go through one iterator twice.

## W7 · File safety

The first two byte values are 65 and 0, leaving 255. A leading 255 cannot start valid UTF-8. Use exclusive creation and check that reopening a destination fails without changing it. To practice again, use a new name and the largest byte value.

## W8 · Review

```python
import unittest

def tag(row):
    value = row.get("tag")
    if value is None:
        return None
    return value.strip() or None

class TagTests(unittest.TestCase):
    def test_missing(self):
        self.assertIsNone(tag({}))

    def test_null(self):
        self.assertIsNone(tag({"tag": None}))

    def test_blank(self):
        self.assertIsNone(tag({"tag": "  "}))

    def test_padded(self):
        self.assertEqual(tag({"tag": " aB "}), "aB")

    def test_clean(self):
        self.assertEqual(tag({"tag": "Z"}), "Z")

if __name__ == "__main__":
    unittest.main()
```

Syntax failure for markers, runtime failure for missing key, logic failure for whitespace. Converting None to text returns the string "None". A complete answer has a focused change description, a failure someone else can reproduce, five independent checks, a review of the merged diff and a fresh run of all tests. A possible summary is “Preserve tag case and handle missing or blank labels.” To practice again, use a tab and a padded digit. Check yourself: which AI output did you reject, and what evidence supported that?
