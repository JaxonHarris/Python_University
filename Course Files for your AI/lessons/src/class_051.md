---
format: deep
prereq: Lesson 050 (named groups and match positions), Lesson 049 (search, match and fullmatch) and Lesson 043 (higher-order functions and closures).
recall-answer: The match still succeeds, and `hit.group("rev")` returns **`None`**: the optional group took part in nothing. `findall` reports the same absent field as an **empty string**, `''`.
recall-check: ["None|none|nothing|null"]
---
**What you'll be able to do after this lesson**

- Use `re.escape` to turn a literal fragment, such as a branch alias, into safe pattern text.
- Tell pattern syntax, replacement-string syntax and a callback's return value apart.
- Write a replacement callback that keeps a captured separator.
- Predict the empty strings that `re.split` leaves for doubled and trailing delimiters.
- Explain why a replacement can hit an alias inside a longer name, and fix it with `fullmatch` on each field.

**Recall · 2 minutes** In Lesson 050, a reference such as `[C-10]` has no revision letter. What does `hit.group("rev")` return for it, and what does `findall` show for the same field?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: rename one alias

Meridian's East branch used to be called `A.2`. Shelf notes still say things like `A.2:07, Ax2:09,A.2/10,`, where a colon or a slash separates the branch from the row. The branch is now called `Bay`, and a clerk wants every `A.2` that sits right before a separator renamed, without touching `Ax2`, which is a different branch.

What else could a pattern written as `A.2` match besides `A.2`? From Lesson 049 you know the answer: the dot matches **any** character, so `Ax2` and `A-2` match too. Today you'll keep a literal fragment literal, see that a replacement has its own small grammar, and keep the empty fields that a reviewer needs to see.

## 1 · Assign two roles

Two different texts take part in a substitution, and each follows its own rules.

- **The pattern** is regular expression syntax. A literal fragment that comes from data, such as an alias, must be passed through `re.escape` before you combine it with trusted pattern syntax. `re.escape("A.2")` returns `A\.2`, and `re.escape("B+")` returns `B\+`: every character with regex meaning gets a backslash.
- **The replacement string** has a smaller grammar of its own. In `re.sub(pattern, r"Bay\1", text)`, the `\1` means "insert group 1 here", and `\g<sep>` inserts the group named `sep`. A backslash followed by a digit is **not** literal text.
- **A replacement function**, or **callback**, avoids that grammar entirely. `re.sub` calls it with each match object and uses whatever string it returns, exactly as returned. Backslashes in its result stay literal.

If no pattern logic is needed at all, `str.replace` is simpler: `"A.2 Ax2".replace("A.2", "Q")` gives `Q Ax2`, because `str.replace` never treats a dot as special.

**Predict.**

```quiz
Which text does `re.fullmatch(re.escape("B+"), value)` accept?
* Only `B+`
- `B`, `BB` and `BBB`
- Both `BB` and `B+`
```

```quiz
In `re.sub(pattern, r"Bay\1", text)`, what does the `\1` in the replacement string mean?
- A literal backslash followed by the digit 1
* Insert the text of group 1 from the match
- Replace only the first match
```

## 2 · Follow a replacement

A shelf uses either a colon or a slash between branch and row. Predict which entries change, what the new text looks like and what happens to the final comma.

```python
import re
def rename(text, old, new):
    if len(text) > 80 or not old:
        raise ValueError("check input")
    pattern = re.escape(old) + r"(?P<sep>[:/])"
    def change(hit):
        return new + hit.group("sep")
    return re.sub(pattern, change, text)
note = "A.2:07, Ax2:09,A.2/10,"
updated = rename(note, "A.2", r"Bay\1")
print(updated)
print(re.split(r", *", updated))
```

The guard runs first: a note over 80 characters or an empty alias raises `ValueError` before any scanning happens. Then the escaped alias `A\.2` is joined to a named group that captures one separator. The literal dot excludes `Ax2`, so only the first and third entries change.

The callback `change` receives each match and returns `new` plus the captured separator. Because the result comes from a function, the backslash and digit in `r"Bay\1"` are written **as supplied**. The first line prints `Bay\1:07, Ax2:09,Bay\1/10,`: each separator survives, and so does the backslash.

The split pattern `, *` consumes a comma and any ordinary spaces after it. The second line prints the list `['Bay\\1:07', 'Ax2:09', 'Bay\\1/10', '']`. The doubled backslash is just how a list shows a string's `repr`; each string holds one backslash. The trailing comma leaves an **empty string** at the end. Keeping it lets a reviewer tell a missing field apart from a shorter record.

**Predict.**

```quiz
What would `re.sub(re.escape("A.2") + r"(?P<sep>[:/])", r"Bay\1", "A.2:07")` return, with a string instead of a callback?
- `Bay\1:07`, the same as the callback
- It raises `re.error`
* `Bay:07`
? The replacement string reads `\1` as group 1, the colon.
```

```quiz
What list does `re.split(r", *", "A, B,,")` return?
* `['A', 'B', '', '']`
- `['A', 'B']`
- `['A', 'B', '']`
```

## 3 · Find a boundary mistake

A reviewer runs the same function on `XA.2:07`, the code for a different branch, and gets `XBay\1:07`. Trace why:

- `re.sub` scans the way `search` does: it replaces a match **anywhere**, so it finds `A.2:` inside the longer name `XA.2`.
- The length check limits the note size, which keeps the scan cheap, but it can't enforce **field boundaries**.
- **Fix:** split the note into entries first, then use `fullmatch` on each entry when the alias must occupy the whole branch field. Reject the entire note if any entry fails, instead of renaming the good entries and silently skipping the rest.

Keep patterns simple, and put limits such as the length check **before** scanning. A short note with a plain pattern is easy to reason about; a clever pattern on unlimited input isn't.

**Predict.**

```quiz
What does `rename("XA.2:07", "A.2", "Bay")` return?
- `XA.2:07`, unchanged
* `XBay:07`
- It raises `ValueError`
? The alias inside the longer name is replaced.
```

```quiz
Why is the empty last field from `re.split` worth keeping?
- It makes the list the same length as the note
- `re.split` can't remove it
* It shows that the note ended with a delimiter
? A field may be missing.
```

## 4 · Worked example: escape, then check every field

The note now holds a prefixed alias and a trailing comma. The example compares an unescaped pattern with an escaped one, a replacement string with a callback, then checks each field with `fullmatch`. Predict every line, then press **Show example output**.

```runbox
# Worked example: escape the alias, then check every field
import re
note = "A.2:07, Ax2:09,XA.2:08, A.2/10,"
alias = re.escape("A.2")
print(alias)
loose = re.compile("A.2" + r"(?P<sep>[:/])")
safe = re.compile(alias + r"(?P<sep>[:/])")
print(loose.sub(r"Q\g<sep>", note))
print(safe.sub(r"Q\g<sep>", note))
print(safe.sub(lambda hit: r"Q\1" + hit.group("sep"), note))
entry = re.compile(alias + r"[:/][0-9]{2}")
for field in re.split(r", *", note):
    print(repr(field), bool(entry.fullmatch(field)))
```

```output
A\.2
Q:07, Q:09,XQ:08, Q/10,
Q:07, Ax2:09,XQ:08, Q/10,
Q\1:07, Ax2:09,XQ\1:08, Q\1/10,
'A.2:07' True
'Ax2:09' False
'XA.2:08' False
'A.2/10' True
'' False
```

The unescaped pattern renames `Ax2` as well, because its dot matches the `x`. The escaped pattern leaves `Ax2` alone, but **both** still change `XA.2` into `XQ`: escaping fixes the dot, not the boundary. In the replacement string, `\g<sep>` is a group reference, so the separators come back; in the callback, `r"Q\1"` is returned as plain text, backslash included.

The loop is the strict check. `fullmatch` rejects `Ax2:09` and the prefixed `XA.2:08`, and the empty last field fails too, so a strict function would reject this whole note. A reviewer sees exactly which fields are wrong.

Now change the note's ending from `A.2/10,` to `A.2/10`, with no trailing comma. Predict which line of the loop disappears.

## 5 · Literal patterns and replacements on one card

**Predict.**

```quiz
A callback returns `r"X\1"` for each match. What does `re.sub(r"(A)", lambda m: r"X\1", "AA")` return?
* `X\1X\1`
- `XAXA`
- It raises `re.error`
? A callback's result is used literally.
```

| Piece | Grammar | Today's job |
|---|---|---|
| `re.escape(old)` | turns data into literal pattern text | keep `.` and `+` in an alias literal |
| pattern syntax | `[:/]`, `(?P<sep>...)`, `[0-9]{2}` | describe what may follow the alias |
| replacement string | `\1` and `\g<sep>` insert groups | reuse captured text |
| callback | returns plain text, used as is | build the new text in Python |
| `re.split(r", *", note)` | keeps empty fields | show missing and trailing entries |
| `fullmatch` on each field | the field must be the whole match | enforce field boundaries |

The rule for the day: **escape data that goes into a pattern, return replacement text from a callback, and check each field's boundaries with `fullmatch` before you rename anything.**

**Independent practice** Write a strict `rename_note(note, old, new)`. Accept a comma-separated note of at most 80 characters. Require every entry to be exactly the old alias, a colon or slash, and two ASCII digits; if any entry fails, raise `ValueError` for the whole note. Keep the separator and digits during the replacement. Predict and then test an alias containing a plus sign, a prefixed alias, an empty field and a new name containing a literal backslash.

## 6 · Exit ticket

In two or three sentences: **Explain which input belongs in `re.escape` and which belongs in the callback. Give an example where keeping an empty field prevents a misleading report.** Save your answer to `submissions/lesson_051_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`re.sub`](https://docs.python.org/3/library/re.html#re.sub) in the `re` module documentation. Find the paragraph on backreferences such as `\g<name>` in the replacement string, and the sentence that says what happens when the replacement is a function. Then skim [`re.escape`](https://docs.python.org/3/library/re.html#re.escape). Pairs with Sections 1, 2 and 4.

**Coming up:** HW-020, catalog code checks, is due **{date:homework-HW-020}, 11:59 p.m. CT**. The Pack 17 lab, Meridian shelf notes, and the Pack 17 quiz are on **{date:lab-Week-17}**. Pack 18 starts on {date:class-L052} with [Lesson 052: field width and precision](../week_18/class_052.html).

Python Standard Library · re.sub | https://docs.python.org/3/library/re.html#re.sub
