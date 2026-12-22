# HW-013
## Clean, check, pass on
Labels: common
`add` has three steps in a fixed order: clean the tag, refuse a blank one, and let the parent class store the rest. `super().add(clean)` calls the `add` of `Bin`. With `self.add(clean)` the method would call itself again and again.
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
```
## Good tags first
Here the good case comes first and the error stands in the `else`. The methods read their numbers straight from the list. `" ".join(...)` puts the space between label and count, which needs a list of strings, so the count goes through `str()`.
```python
class Bin:
    def __init__(self):
        self.tags = []

    def add(self, tag):
        self.tags.append(tag)


class TaggedBin(Bin):
    def __init__(self, label):
        self.label = label
        super().__init__()

    def __len__(self):
        size = len(self.tags)
        return size

    def __str__(self):
        return " ".join([self.label, str(len(self.tags))])

    def add(self, tag):
        clean = tag.strip()
        if clean:
            super().add(clean)
        else:
            raise ValueError("a tag needs at least one character")
```
## Put the cleaning in its own method
`cleaned` turns a raw tag into a good one or raises the error. `add` is then a single line, and another method, for example a search, could use the same cleaning rule. The error message shows the label, so you know which bin refused the tag.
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
        text = self.label
        text += " " + str(len(self))
        return text

    def cleaned(self, tag):
        clean = tag.strip()
        if clean == "":
            raise ValueError("blank tag for " + self.label)
        return clean

    def add(self, tag):
        super().add(self.cleaned(tag))
```

# LAB-10
## Guard the edges, then do the work
Labels: common
`entry` refuses every index outside the archive with one chained comparison, before it touches the list. Without that check, `-1` would quietly return the last entry. `load_archive` puts only the file work inside `try`, and only a missing file gives `None`.
```python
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
```
## Early returns everywhere
Each special case leaves its method at once, so the normal case is always the last line. `load_archive` reads the whole file in one go. The `else` part of `try` runs only when the file was there, which keeps the reading and the filling apart.
```python
class DeskArchive(Archive):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def add(self, text):
        clean = text.strip()
        if not clean:
            return
        super().add(clean)

    def __len__(self):
        return len(self.entries)

    def __str__(self):
        if len(self) == 0:
            return self.name + " | empty"
        if len(self) == 1:
            return self.name + " | 1 entry"
        return self.name + " | " + str(len(self)) + " entries"

    def entry(self, index):
        if index < 0:
            raise ValueError("invalid index")
        if index >= len(self):
            raise ValueError("invalid index")
        return self.entries[index]


def load_archive(path, name):
    try:
        with open(path, encoding="utf-8") as source:
            text = source.read()
    except FileNotFoundError:
        return None
    else:
        archive = DeskArchive(name)
        for line in text.splitlines():
            archive.add(line)
        return archive
```
## Let the data decide
The special texts for 0 and 1 entries stand in a dictionary, and `.get()` supplies the text for every other number. `entry` asks whether the index is one of the allowed positions in `range(len(self))`. That reads well, and it treats negative numbers correctly.
```python
class DeskArchive(Archive):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def add(self, text):
        clean = text.strip()
        if len(clean) > 0:
            super().add(clean)

    def __len__(self):
        return len(self.entries)

    def __str__(self):
        special = {0: "empty", 1: "1 entry"}
        detail = special.get(len(self), str(len(self)) + " entries")
        return self.name + " | " + detail

    def entry(self, index):
        if index in range(len(self)):
            return self.entries[index]
        raise ValueError("invalid index")


def load_archive(path, name):
    archive = DeskArchive(name)
    try:
        with open(path, encoding="utf-8") as source:
            lines = [line for line in source]
    except FileNotFoundError:
        archive = None
    else:
        for line in lines:
            archive.add(line)
    return archive
```
