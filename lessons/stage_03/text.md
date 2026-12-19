# Workshop 6 · From catalog text to a display

After [Pack 18](../week_18/README.md) and [Workshop 5](models.md) · Four 20-minute blocks plus a 30-minute challenge. Run the examples on Python 3.11+. The t-string comparison is a paper exercise about Python 3.14. Use fictional values only. Predict each result, run the block on its own and explain one change.

## A · Which parts can change?

A printed catalog needs stable tags. A live dashboard needs the current count. Decide whether each output should reflect edits made after its creation.

```python
from dataclasses import dataclass
from types import MappingProxyType

@dataclass(frozen=True)
class Card:
    tags: frozenset[str]
    notes: list[str]

raw = {"copies": 2}
live = MappingProxyType(raw)
snapshot = MappingProxyType(raw.copy())
card = Card(frozenset(["map", "bay", "map"]), [])
card.notes.append("review")
raw["copies"] += 1
print(sorted(card.tags), card.notes)
print(live["copies"], snapshot["copies"])
index = {card.tags: "A"}
print(index[frozenset(["bay", "map"])])
```

A frozenset supports membership and set operations, ignores order and duplicates and can serve as a dictionary key. Frozen fields still refer to objects. Appending a note succeeds and trying to hash this card raises TypeError because its list is unhashable. A proxy blocks assignment through the view while reflecting changes to its backing mapping. A shallow dictionary copy isolates the integer in this example but can still share nested lists.

A frozen mapping design, sometimes called a frozendict, fixes key-to-value bindings. Check the specific implementation for hashing and nested values. For a custom immutable record, normalize collections to immutable values at construction and control attribute changes. A frozen dataclass supplies common methods and guards with less code. Neither design makes arbitrary referenced objects immutable.

**Change request.** Replace notes with a tuple of strings. Compare the card as a dictionary key before and after. Which view would you use for a live count?

## B · Choose the shape of the match

```python
import re

note = "BK-07 CD-12 BK-07"
print(re.findall(r"(?:BK|CD)-[0-9]{2}", note))
print(re.findall(r"(?:BK|CD)-([0-9]{2})", note))
print(re.findall(r"(BK|CD)-([0-9]{2})", note))
pattern = re.compile(r"(?P<kind>BK|CD)-(?P<id>[0-9]{2})")
print([(m.group("id"), m.span()) for m in pattern.finditer(note)])
```

A non-capturing group gives alternatives a boundary without adding a captured field. With zero captures findall returns whole matches, with one it returns field strings and with several it returns tuples. Named groups still count. Use finditer when the report needs original positions. The scanner above can match inside longer text.

**Change request.** Require full tokens separated by spaces. Split on whitespace and validate each token with fullmatch. Compare this with a prefix search on BK-078. Check an empty note and a repeated code.

## C · Choose when formatting happens

```python
from string import Template

class Count:
    def __init__(self, value):
        self.value = value

    def __format__(self, spec):
        if spec == "stock":
            return f"{self.value:03d} copies"
        return format(self.value, spec)

n = 7
width = 4
print(f"{n=} {n + 1:0{width}d}")
print(f"{Count(n):stock}")
print("{:03d}".format(n), "%03d" % n, Template("$n").substitute(n=n))
```

The compiler parses f-string expressions with the surrounding source. Values are evaluated when execution reaches that expression. The debug equals includes the expression text. The nested width builds the format specification at runtime. Formatting delegates to the value type's __format__. A missing name in an f-string raises NameError. A missing named field in str.format with ordinary keyword arguments raises KeyError. An unsupported presentation code such as Q for an int raises ValueError.

**Explore bytecode.** In a scratch interpreter define `def show(n): return f"Qty {n:03d}"` and inspect it with `import dis` and `dis.dis(show)`. Find where n is loaded and where formatting and assembly occur. CPython opcode names vary by release. Compare with `return "Qty {:03d}".format(n)`, which looks up and calls a method. Percent formatting applies an operator and dollar templates parse placeholders. Performance also depends on the interpreter, value types and reuse. Compare identical outputs over repeated trials with setup outside the timed block before drawing a conclusion from timing.

## D · Keep data separate from layout

```python
import html
from string import Template

title = "Bay & <Map> $shelf"
layout = Template("Title $title")
plain = layout.substitute(title=title)
print(plain)
print("<p>" + html.escape(plain) + "</p>")
```

The dollar sign inside the value stays literal. Substitution does not automatically escape HTML. Use a trusted layout and encode once for the destination. For a JSON document serialize the original values with json.dumps. For SQL bind values through the database interface. Avoid evaluating incoming text as Python or accepting unrestricted format fields that can traverse attributes. Missing placeholders left by safe_substitute can still invalidate a final report.

**Python 3.14 paper trace.** With the same title, `t"Title {title}"` creates a template object whose strings are `("Title ", "")` and whose values contain the evaluated title. An interpolation also records the expression and formatting details. A processor can apply context-specific rules before joining pieces. This differs from the earlier dollar Template, which substitutes named placeholders from supplied data. A t-string runs its expressions when evaluated. It provides structure for a processor and cannot by itself guarantee safe output.

## Transfer · The shelf badge

Submit S3-W6 as a module, tests and an explanation of the output boundary.

1. Build a frozen Badge with title (assume text) and a frozenset of codes. A class method build accepts title and a space-separated string. Reject any token outside BK or CD followed by a hyphen and two ASCII digits. Allow an empty collection. Preserve leading zeroes.
2. Implement formatting. An empty specification returns the raw title. The spec count returns the number of unique tokens with at least three digits and zero padding. Other specs raise ValueError.
3. Produce a paragraph with the fixed markup `<p>COUNT | TITLE</p>` using the count format and the title escaped exactly once for HTML text. Keep the raw title in the model.
4. Test duplicate order, stable hash-based lookup, malformed suffixes, Unicode digits, an empty collection, bad specifications, dollar signs and literal ampersands. Explain how a live proxy would change the contract and what a t-string processor would still have to do.

**Rubric · 20 points.** Five each for snapshot semantics, pattern and validation, formatting and output safety, and tests with rationale. Reassess on new prefixes and a different output destination under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [mapping proxies](https://docs.python.org/3/library/types.html#types.MappingProxyType), [regular expressions](https://docs.python.org/3/library/re.html#re.findall), [formatting](https://docs.python.org/3/library/string.html), [disassembly](https://docs.python.org/3/library/dis.html) and [template string literals](https://docs.python.org/3/library/string.templatelib.html).
