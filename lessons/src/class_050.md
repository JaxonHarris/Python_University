---
format: deep
prereq: Lesson 049 (search, match and fullmatch) and Lesson 016 (dictionaries keyed by name).
recall-answer: **`fullmatch`**: it succeeds only when the pattern covers the **whole** string. `search` accepts a code found anywhere, so `see BK-072` or `BK-072!` would pass it.
recall-check: ["fullmatch|full match|whole|entire|complete"]
---
**What you'll be able to do after this lesson**

- Escape brackets and capture named fields with `(?P<name>...)`.
- Make a group optional, and predict the `None` it gives when absent.
- Loop over every match with `finditer`, and read `span()`, `group()` and `groupdict()`.
- Check a reported span against a slice of the original note.
- Tell a failed search, an absent optional field and a misspelled group name apart.

**Recall · 2 minutes** In Lesson 049, which method should a scanner use to accept a complete code, and why isn't `search` enough?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: highlight every reference

A shelf note can mention several books: `At [B-07A] or [C-10].` If you call `fullmatch` on that whole sentence, it fails, because the sentence is not a single reference. Yet the note holds two useful ones.

Meridian wants a clerk's screen to **highlight** each reference in place. That needs three things for every hit: the fields inside it, its order in the note and its exact position. Today you'll extract repeated references from left to right, and keep their positions so the original note never has to change.

## 1 · Capture fields

Meridian marks a shelf reference with square brackets. Inside is a branch letter, a hyphen, two digits and an optional revision letter. Build the pattern in pieces:

- `\[` and `\]` are **literal** brackets. Without the backslash, `[` would start a character class.
- `(?P<row>[0-9]{2})` is a **named group**. It matches two digits and remembers them under the name `row`. The `?` right after the opening parenthesis introduces this group **extension**; it doesn't mean "optional" here.
- `(?P<rev>[A-Z])?` ends with a `?` **after** the closing parenthesis, which makes the whole group optional.

Group 0 is always the complete match. A named group can also be read by number, counting opening parentheses from the left: `site` is group 1, `row` is group 2 and `rev` is group 3.

**Predict.**

```quiz
In `(?P<rev>[A-Z])?`, what does the final `?` do?
* Makes the whole group optional: zero or one revision letter
- Introduces the name `rev`
- Makes the brackets literal
```

```quiz
For the text `[C-10]`, what type does `hit.group("row")` return?
* The string `"10"`
- The integer `10`
- A tuple of two digits
```

## 2 · Trace the highlights

Write the index above each character in the note: `A` is 0, the first `[` is 3 and the second `[` is 14. Predict what the second match holds in `rev`, then compare each reported span with a slice.

```python
import re
ref = re.compile(r"\[(?P<site>[A-Z])-(?P<row>[0-9]{2})(?P<rev>[A-Z])?\]")
note = "At [B-07A] or [C-10]."
for hit in ref.finditer(note):
    start, stop = hit.span()
    print(start, stop, hit.group(0), note[start:stop])
    print(hit.group("site"), hit.group("row"), hit.group("rev"))
print(ref.fullmatch("[C-10]").groupdict())
```

`finditer` yields **match objects**, one per non-overlapping match, from left to right. The first span is `(3, 10)`: it starts at the opening bracket and stops **just past** the closing bracket at index 9, exactly like a slice, so `note[3:10]` prints the same `[B-07A]` as group 0. The fields are `B`, `07` and `A`. The row stays **text**, so its leading zero survives.

The second hit is `(14, 20)` with `[C-10]`, and its `rev` is `None`: the optional group took part in nothing. The last line asks for all the named fields at once with `groupdict()`, which includes `rev` with the value `None`.

**Predict.**

```quiz
What would `note[hit.start():hit.end()]` give for the first hit?
* `[B-07A]`, the same text as group 0
- `B-07A`, without the brackets
- `[B-07A` because the end index is excluded
```

```quiz
On the first hit, what is `hit.group(2)`?
* `"07"`, because `row` is the second group from the left
- `"B"`
- `"A"`
```

## 3 · Compare three absences

Add `[C-1]` and a second `[B-07A]` to the note, and count the matches. `[C-1]` has one digit, so it produces **no match at all**: `finditer` skips past it. The repeated `[B-07A]` is found again, with its own span. Now separate three different signals:

- **A failed search.** `ref.search("no references")` returns `None`. Nothing in the text matched. That is normal data, and your code should handle it.
- **An absent optional field.** The match succeeded, and `hit.group("rev")` is `None`. The reference is fine; it just has no revision.
- **A misspelled group name.** `hit.group("Row")` raises `IndexError: no such group`. That is a **programming mistake**: the pattern never defined that name, whatever the text says.

Compare `findall` on the same pattern. With several groups, it returns a list of **tuples of strings**, one per match. It drops the spans, and it reports an absent group as an **empty string**, not `None`.

**Predict.**

```quiz
Which of these signals a bug in the program, not in the note?
* `IndexError` from `hit.group("Row")`
- `None` from `ref.search(note)`
- `None` from `hit.group("rev")`
```

```quiz
With `[C-1]` added between the two references, how many matches does `finditer` yield?
* 2: the malformed token is skipped
- 3, with `row` set to `"1"`
- 1: the scan stops at the first malformed token
```

## 4 · Worked example: two kinds of missing

This note holds two good references, a malformed one and a repeat. The loop prints the whole span, the span of just the row and all named fields. Predict the count and every line, then press **Show example output**.

```runbox
# Worked example: a malformed token, an absent field and a repeat
import re
ref = re.compile(r"\[(?P<site>[A-Z])-(?P<row>[0-9]{2})(?P<rev>[A-Z])?\]")
note = "At [B-07A] or [C-10], not [C-1]; again [B-07A]."
hits = list(ref.finditer(note))
print(len(hits), "matches")
for hit in hits:
    print(hit.span(), hit.span("row"), hit.groupdict())
print(ref.findall(note))
print(ref.search("no references here"))
```

```output
3 matches
(3, 10) (6, 8) {'site': 'B', 'row': '07', 'rev': 'A'}
(14, 20) (17, 19) {'site': 'C', 'row': '10', 'rev': None}
(39, 46) (42, 44) {'site': 'B', 'row': '07', 'rev': 'A'}
[('B', '07', 'A'), ('C', '10', ''), ('B', '07', 'A')]
None
```

`[C-1]` simply never appears. The repeated `[B-07A]` gets its own span, `(39, 46)`, so a clerk can highlight both copies. `hit.span("row")` gives the position of just the row: `(6, 8)` selects `07` inside the first reference. The `findall` line has the same three references, but no positions, and the missing revision shows up as `''`, while `groupdict()` said `None`. The last line is a failed search: no match object at all.

Now change `[C-1]` to `[c-10]`, with a lowercase branch. Predict the count, then check it.

## 5 · Named groups and positions on one card

**Predict.**

```quiz
You need each reference's position to highlight it. Which call should you use?
* `ref.finditer(note)`
- `ref.findall(note)`
- `ref.fullmatch(note)`
```

| Tool | Gives | Missing optional group |
|---|---|---|
| `finditer` | match objects, left to right | `None` from `group` |
| `findall` (several groups) | tuples of strings, no spans | `''` |
| `hit.span()`, `hit.span("row")` | start and stop, like a slice | `(-1, -1)` |
| `hit.groupdict()` | all named fields | `None` |
| `hit.group("typo")` | `IndexError` | a programming mistake |

The rule for the day: **use `finditer` when positions matter, keep captured fields as text, and treat `None` as data but `IndexError` as a bug.**

**Independent practice** Write a function `row_highlights(note)` that returns a list of pairs: the row text and `hit.span("row")`. Include duplicates. Test adjacent references such as `[B-07][C-10]`, a note with none, and a malformed token between two good ones. For every pair, assert that slicing the original note with the span gives back the row text.

## 6 · Exit ticket

In two or three sentences: **Describe how to tell a failed search, an absent optional field and a misspelled group name apart. Which of the three signals a programming mistake?** Save your answer to `submissions/lesson_050_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`re.finditer`](https://docs.python.org/3/library/re.html#re.finditer) in the `re` module documentation. Then read the [match objects](https://docs.python.org/3/library/re.html#match-objects) section, and find what `Match.span` returns for a group that didn't take part in the match. Pairs with Sections 2 and 3.

**Coming up:** HW-020, catalog code checks, is due **{date:homework-HW-020}, 11:59 p.m. CT**. On {date:class-L051}, finish the pack with [Lesson 051: literal patterns and replacement callbacks](class_051.html).

Python Standard Library · re.finditer | https://docs.python.org/3/library/re.html#re.finditer
