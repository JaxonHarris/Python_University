---
format: deep
prereq: Lesson 048 (metaclasses and class keywords), Lesson 037 (Unicode and UTF-8 budgets) and Lesson 035 (repeatable tests).
recall-answer: The **class body** runs first and fills the namespace. Only then does Python call the metaclass, `Stamp.__new__`, and the parent hook `Branch.__init_subclass__` runs during its delegation to `type.__new__`.
recall-check: ["body"]
---
**What you'll be able to do after this lesson**

- Read a small regular expression: literal characters, a character class, a repeat count and an escaped dot.
- Explain why patterns are written as raw strings.
- Choose between `search`, `match` and `fullmatch` for locating, prefix checking and validation.
- Predict how `$`, a trailing newline and Unicode digits change a validation result.
- Pick a quantifier, `{n}`, `{m,n}`, `?`, `*` or `+`, for an exact length rule.

**Recall · 2 minutes** In Lesson 048, when Python runs `class Card(Branch, metaclass=Stamp, edition=2, branch="Bay"):`, what runs first: the class body, `Stamp.__new__` or `Branch.__init_subclass__`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: find it, or accept it?

Meridian Library receives the note `return BK-072 today`. A clerk needs to **locate** a code inside that note. A scanner at the desk needs to **accept** only a complete code and nothing else. Would the same yes-or-no answer help both of them?

It wouldn't. The clerk is happy if a code appears anywhere; the scanner must refuse `BK-072!` and `see BK-072`. Pack 17 brings regular expressions to Meridian's catalog text, and today you'll separate three questions: *is it somewhere in here?*, *does it start here?* and *is this the whole thing?*

## 1 · Build a pattern

A **regular expression** describes the text you want to match. Read `r"BK-[0-9]{3}"` piece by piece:

- `B`, `K` and `-` are **literal**: each matches exactly that character.
- `[0-9]` is a **character class**: it matches **one** character from the set, here an ASCII digit from 0 to 9.
- `{3}` repeats the item before it exactly three times.

The `r` prefix makes a **raw string**, so Python leaves backslashes alone and hands them to the regex parser. In a pattern, `r"\."` means a literal dot. An unescaped `.` is special: it matches **any** character except a newline. So `r"A.7"` accepts `A.7`, but also `Ax7` and `A-7`.

To use a pattern several times, compile it once with `re.compile`. The compiled object has the same methods as the `re` module.

**Predict.**

```quiz
How many characters of the text does `[0-9]` match?
* Exactly one, chosen from the set
- One or more digits
- The digits 0 and 9 only
```

```quiz
Which text does `re.fullmatch(r"A\.7", text)` accept?
* Only `A.7`
- `A.7` and `Ax7`
- Any three characters that start with `A`
```

## 2 · Compare three methods

Each method returns a **match object** when it succeeds and `None` when it fails, so `bool(...)` turns the result into `True` or `False`. Predict one row of three booleans for each input, then the last two lines.

```python
import re
code = re.compile(r"BK-[0-9]{3}")
for text in ["BK-072", "see BK-072", "BK-072!", "BK-072\n"]:
    print(bool(code.search(text)), bool(code.match(text)), bool(code.fullmatch(text)))
print(bool(re.match(r"^BK-[0-9]{3}$", "BK-072\n")))
print(bool(re.fullmatch(r"\d", "７")), bool(re.fullmatch(r"[0-9]", "７")))
```

- `search` finds the **first occurrence anywhere**, so it is `True` on all four inputs.
- `match` must start at position zero. `see BK-072` fails it, but `BK-072!` and `BK-072\n` pass: `match` only cares about the start.
- `fullmatch` requires the pattern to cover the **whole** input. Only the first sample, `BK-072`, passes all three.

The anchored check prints `True`. That surprises many people: `$` can match at the very end **or just before a final newline**, so `^...$` with `re.match` accepts `"BK-072\n"`. `fullmatch` has no such exception.

The last line compares two kinds of digit. The character `７` is a **fullwidth** seven, a Unicode decimal digit. In a string pattern, `\d` matches any Unicode decimal digit, so the first check is `True`. The ASCII range `[0-9]` matches only the ten ASCII digits, so the second is `False`. The last line prints `True False`.

**Predict.**

```quiz
What does `code.match("BK-0723")` return?
* A match object for `BK-072`: `match` ignores the extra digit at the end
- `None`, because of the fourth digit
- A match object for `BK-0723`
```

```quiz
Which method should a scanner use to accept a complete code?
* `fullmatch`
- `search`
- `match`
```

## 3 · Diagnose a near miss

A clerk reports that the scanner "accepted a code with a newline". Trace each suspect:

- The pattern `^BK-[0-9]{3}$` with `re.match`: `$` allows a final newline, so `"BK-072\n"` passes. **Fix:** use `fullmatch`, which needs no anchors.
- A pattern with `\d{3}`: fullwidth or other Unicode digits pass. **Fix:** write `[0-9]`, or pass the `re.ASCII` flag.
- Code that calls `text.strip()` before checking: now `" BK-072 "` and `"BK-072\n"` both pass, and the record keeps a different string from the one that was checked. The validation contract was *this exact string is a code*. Stripping silently changes it to *this string, after cleaning, is a code*. If cleaning is wanted, do it on purpose, and store the cleaned value.

Keep the original text unchanged, and validate exactly what you'll store.

**Predict.**

```quiz
Which call accepts `"BK-072\n"`?
* `re.match(r"^BK-[0-9]{3}$", "BK-072\n")`
- `re.fullmatch(r"BK-[0-9]{3}", "BK-072\n")`
- Neither: a newline always fails
```

```quiz
What does `re.fullmatch(r"\d{3}", "０７２")` return, with fullwidth digits?
* A match object: `\d` accepts Unicode decimal digits
- `None`: `\d` is ASCII only
- It raises `re.error`
```

## 4 · Worked example: how many digits?

Meridian is changing the code length. This table checks five quantifiers against six samples with `fullmatch`, then uses `search` on a longer code. Predict every `yes`, then press **Show example output**.

```runbox
# Worked example: how many digits does each quantifier allow?
import re
rules = {"{3}": r"BK-[0-9]{3}", "{2,4}": r"BK-[0-9]{2,4}",
         "?": r"BK-[0-9]?", "*": r"BK-[0-9]*", "+": r"BK-[0-9]+"}
samples = ["BK-", "BK-7", "BK-07", "BK-072", "BK-0721", "BK-07215"]
print("rule  ", "".join(f"{s:9}" for s in samples).rstrip())
for name, pattern in rules.items():
    row = ["yes" if re.fullmatch(pattern, s) else "-" for s in samples]
    print(f"{name:6}", "".join(f"{r:9}" for r in row).rstrip())
hit = re.search(r"BK-[0-9]{2,4}", "see BK-07215 now")
print(hit.group(), hit.span())
```

```output
rule   BK-      BK-7     BK-07    BK-072   BK-0721  BK-07215
{3}    -        -        -        yes      -        -
{2,4}  -        -        yes      yes      yes      -
?      yes      yes      -        -        -        -
*      yes      yes      yes      yes      yes      yes
+      -        yes      yes      yes      yes      yes
BK-0721 (4, 11)
```

The bounds in `{2,4}` include both ends, so two, three and four digits pass. `?` means zero or one, `*` zero or more and `+` one or more. Notice the first column: `*` and `?` accept `BK-` with **no digits at all**, which is almost never what a catalog wants.

The last line shows why `search` is the wrong tool for validation. `BK-07215` has five digits and fails `fullmatch`, but `search` still finds `BK-0721` inside it, at span `(4, 11)`: the repeat stops at four digits, and the match ends early.

Now change the `{2,4}` rule to `{2,}` and predict which column changes.

## 5 · Search, match and fullmatch on one card

**Predict.**

```quiz
A note reads `Shelve BK-072 and BK-115.` Which method finds the first code without caring what surrounds it?
* `search`
- `match`
- `fullmatch`
```

| Tool | Succeeds when | Today's job |
|---|---|---|
| `search` | the pattern occurs anywhere | locate a code in a note |
| `match` | the pattern occurs at position zero | check a prefix |
| `fullmatch` | the pattern covers the whole string | validate a scanned code |
| `[0-9]` vs `\d` | ASCII digits only vs any Unicode decimal digit | choose the digits you accept |
| `{3}`, `{2,4}`, `?`, `*`, `+` | exact, bounded, optional, any, at least one | control the length |

The rule for the day: **search to find, fullmatch to validate, and validate the exact string you will store.**

**Independent practice** Write a shelf rule: one uppercase ASCII letter, a literal dot and two to four ASCII digits. Predict results for `A.07`, `A-07`, `a.07`, `A.7` and `A.12345`, then add a case with a trailing newline and one with a fullwidth digit. Write an assertion with `fullmatch` for each case, and keep the original text unchanged. Which of your cases would a forgotten backslash before the dot let through?

## 6 · Exit ticket

In two or three sentences: **Give a string that passes `match` and fails `fullmatch` for `r"BK-[0-9]{3}"`. Explain why silently stripping the input would change this validation contract.** Save your answer to `submissions/lesson_049_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`re.fullmatch`](https://docs.python.org/3/library/re.html#re.fullmatch) in the `re` module documentation. Read the entries for `search`, `match` and `fullmatch` side by side, then find the note on `$` in the regular expression syntax list. Pairs with Sections 2 and 3.

**Coming up:** HW-020, catalog code checks, is due **{date:homework-HW-020}, 11:59 p.m. CT**. On {date:class-L050}, continue with [Lesson 050: named groups and match positions](class_050.html).

Python Standard Library · re.fullmatch | https://docs.python.org/3/library/re.html#re.fullmatch
