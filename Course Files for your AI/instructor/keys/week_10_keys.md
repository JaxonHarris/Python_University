# Pack 10 · Private instructor guide

Discuss homework after a genuine attempt. Release quiz explanations only after full submission.

## HW-013 · 20 points

```python
class Bin:
    def __init__(self):
        self.tags = []

    def add(self, tag):
        self.tags.append(tag)

class TaggedBin(Bin):
    def __init__(self, label):
        super().__init__()
        self.label = label

    def __len__(self):
        return len(self.tags)

    def __str__(self):
        return self.label + " " + str(len(self))

    def add(self, tag):
        clean = tag.strip()
        if not clean:
            raise ValueError("blank tag")
        super().add(clean)

def check_bins():
    blue, gold = TaggedBin("Blue"), TaggedBin("Gold")
    rejected = 0
    for tag in [" A1 ", " ", "A1"]:
        try:
            blue.add(tag)
        except ValueError:
            rejected += 1
    print(blue, gold, rejected)
    return blue.tags, gold.tags
```

Setup 4 for inherited independent lists and label. Size and text 2 each. Cleaning, rejection before mutation and delegation 2 each. Handler and evidence 2 each. Expect Blue 2 Gold 0 1 with two A1 entries only in Blue. Reasoning 2 for explaining that self.add would select the same override repeatedly.

## Lab · 40 points

```python
class Archive:
    def __init__(self):
        self.entries = []

    def add(self, text):
        self.entries.append(text)

class DeskArchive(Archive):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def add(self, text):
        clean = text.strip()
        if clean:
            super().add(clean)

    def __len__(self):
        return len(self.entries)

    def __str__(self):
        n = len(self)
        if n == 0:
            detail = "empty"
        elif n == 1:
            detail = "1 entry"
        else:
            detail = str(n) + " entries"
        return self.name + " | " + detail

    def entry(self, index):
        if not 0 <= index < len(self):
            raise ValueError("invalid index")
        return self.entries[index]

def load_archive(path, name):
    result = DeskArchive(name)
    try:
        with open(path, encoding="utf-8") as source:
            for line in source:
                result.add(line)
    except FileNotFoundError:
        return None
    return result

def desk_report(paths):
    for path in paths:
        archive = load_archive(path, "Bay")
        if archive is None:
            print("Unavailable")
            continue
        print(archive)
        for index in [-1, 0, 1, len(archive)]:
            try:
                archive.entry(index)
            except ValueError:
                print("rejected")
            else:
                print("found")
```

Award 4 each for base initialization and cleaned delegated storage. Length 2 and plural, singular and empty text 4. Lookup 4 for correct valid entries plus 2 per rejected boundary. Loading 4 for fresh UTF-8 context-managed input and 4 for handling only absence. Evidence 2 each for mixed sample, empty versus missing, singleton and repeated entries. Safe output 2 and truth explanation 2. Zero length makes a present archive false in a condition. Sample results are rejected, found, found, rejected. Empty rejects all four, missing produces only Unavailable. Verify stored entries privately in order.

## Quiz · 20 points

One point each for the answer and supporting reasoning.

1. Box.__init__ is inherited because Drop supplies no override.
2. night box ready. The inherited ticket invokes Drop.title on the instance first.
3. Repeated calls to Drop.title eventually raise RecursionError because lookup starts at the same override.
4. night box 1. The string method requests the length of d which returns the list length.
5. False and False. The length is zero but the object exists.
6. A string is invalid. Return integer 0 to report the nonnegative length.
7. 4, skip, 2 on successive lines. int("?") raises ValueError and skips the else suite.
8. Only 4 and skip. The exception exits the loop and control resumes after the handler.
9. `if not 0 <= slot <= 3: raise ValueError("invalid slot")`. Either -1 or 4 fails at the boundary.
10. `if rows is None:` and FileNotFoundError. A truth check would include empty lists.

## Recovery

Check delegation (1–3), built-in operations (4–6) and exceptions (7–10) separately against 85% with practical work. Trace one lookup, draw the path from len to the list, or circle the statements skipped on failure. Practice on a returns basket. Retest the relevant skill with a fresh media queue, a different rejected index and an empty delivery. Preserve attempt history.
