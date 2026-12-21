---
format: deep
prereq: Lesson 051 (literal patterns and replacement callbacks), Lesson 029 (readable objects and `repr`) and Lesson 037 (Unicode and UTF-8 budgets).
recall-answer: It returns **`X\1X\1`**. The callback's result is used **literally**, so the backslash and digit are not read as a group reference. Only a replacement *string* gives `\1` that meaning.
recall-check: ["X\\\\1|literal|as is|as written|as returned|unchanged|backslash"]
---
**What you'll be able to do after this lesson**

- Read a format specification such as `{title:<8.6}` as alignment, minimum width and precision.
- Use the `!r` conversion to reveal quotes and hidden spaces in a value.
- Pad an integer with zeroes, and predict what happens when it's wider than the field.
- Show a float with a fixed number of decimal places without changing the stored number.
- Explain why a display choice should never replace the original record.

**Recall · 2 minutes** In Lesson 051, what does `re.sub(r"(A)", lambda m: r"X\1", "AA")` return, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a paper inventory

Pack 18 is about the text that Meridian shows to people and machines. It starts on paper: the library wants a printed inventory with a title, a copy count and a shelf length on each row, lined up in columns that a clerk can scan.

A clerk typed one title as `"Map "`, with a trailing space. How could you see that space in a terminal, where a space looks like nothing at all? Today you'll build compact table rows with f-strings, and separate the choices that only change the **display** from the record underneath, which must stay exactly as entered.

## 1 · Read the field

An f-string evaluates the expression inside each pair of braces and inserts the result. Two optional extras can follow the expression:

- A **conversion** such as `!r` asks for the value's `repr` instead of its `str`. For a string, `repr` adds quotes, so a trailing space becomes visible: `'Map '`.
- A colon introduces the **format specification**. Read `{title:<8.6}` piece by piece: `<` means left-align, `8` is the **minimum width** and `.6` is the **precision**, which for a string means "use at most six characters".

The width is only a minimum. If a value is longer and there's no precision, it simply takes more room, and pushes the next column over. Strings are left-aligned by default, and numbers are right-aligned.

For numbers, `{copies:03d}` asks for a decimal integer padded with zeroes to at least three digits, and `{length:6.2f}` asks for a decimal number with exactly two digits after the point. It's padded with spaces on the left to at least six positions. For a float, the precision counts **decimal places**, not characters.

**Predict.**

```quiz
With `name = "River"`, what does `print(f"|{name:<6.3}|")` display?
* `|Riv   |`
- `|River |`
- `|   Riv|`
```

```quiz
What does the `!r` in `{title!r}` do?
- Right-aligns the title
* Inserts `repr(title)`, which shows quotes and hidden characters
- Rounds the title to a precision
```

## 2 · Measure a paper row

Predict the spaces between the bars. Count each zero and decimal place. Which output reveals the trailing space?

```python
items = [("Map ", 7, 3.5), ("River Atlas", 1024, 12.375)]
for title, copies, length in items:
    print(f"{title!r}")
    print(f"|{title:<8.6}|{copies:03d}|{length:6.2f}|")
print(items[1][0], items[1][2])
```

The output is five lines:

- `'Map '` shows the trailing space between the quotes. The row below it, `|Map     |007|  3.50|`, doesn't: the title's own space just blends into the padding.
- `007` is the integer 7, zero-padded to a minimum width of three. `  3.50` is the length with two decimal places, plus two spaces on the left to reach six positions.
- `'River Atlas'` is longer than six characters, so the second row clips it to `River ` (five letters and the space) and pads to eight: `|River   |1024| 12.38|`.
- The count `1024` has four digits. A width of three is a minimum, so all four still appear; a format never drops digits from an integer.
- `12.375` is shown as `12.38`, rounded **for display**.

The final line prints `River Atlas 12.375`. Clipping the title and rounding the length changed only the text of the row; the tuple still holds the original values.

**Predict.**

```quiz
What does `print(f"{1082:03d}")` display?
- `082`
- `108`
* `1082`
? The width is a minimum, so four digits appear.
```

```quiz
After `print(f"{3.5:.2f}")` shows `3.50`, what is the stored value?
* Still the float `3.5`
- The string `"3.50"`
- The float `3.50`, now with two decimal places
? Formatting builds a new string.
```

## 3 · Compare two layouts

Change the title field to `{title:>8}` and predict both rows. With right alignment, the padding goes on the left, so `"Map "` prints as `    Map |`, with a gap before the bar, while `"Map"` prints as `     Map|`. That's a hint, but it is easy to miss. Now try `{title:^12}` to center the text: `"Map"` and `"Map "` produce **exactly the same** twelve characters, because the extra space is absorbed by the padding. A column can hide a difference that `repr` always shows.

Two more traps to diagnose:

- **A missing precision.** `{title:<8}` with `River Atlas` prints all eleven characters, so every later column in that row shifts right by three.
- **Characters of different widths.** Use plain ASCII for measuring this exercise. Some characters, such as fullwidth letters or many emoji, take two columns on a terminal, while a combining accent takes none, so a count of characters isn't always a count of columns.

**Predict.**

```quiz
Which layout makes the trailing space in `"Map "` impossible to see?
- `{title!r}`
* `{title:^12}`, centered
- `{title:>8}`, right-aligned
```

```quiz
With no precision, what does `f"|{'River Atlas':>8}|"` display?
- `|River At|`
- `|Atlas|`
* `|River Atlas|`
? The width is only a minimum.
```

## 4 · Worked example: four layouts, two titles, one record

This example prints both titles in four layouts, compares default alignments and checks what a format really returns. Predict each line, counting the spaces, then press **Show example output**.

```runbox
# Worked example: four layouts, two titles, one record
for title in ["Map", "Map "]:
    print(f"{title!r:8}|{title:<8}|{title:>8}|{title:^12}|")
print(f"|{7:5}|{'7':5}|{7:<5}|{'7':>5}|")
print(f"|{12.375:.2f}|{12.375:8.2f}|{12.375:<8.1f}|{1024:03d}|")
length = 12.375
shown = f"{length:.1f}"
print(type(shown).__name__, shown, length)
```

```output
'Map'   |Map     |     Map|    Map     |
'Map '  |Map     |    Map |    Map     |
|    7|7    |7    |    7|
|12.38|   12.38|12.4    |1024|
str 12.4 12.375
```

Only two columns tell the titles apart: the `repr` column and the right-aligned one. The left-aligned and centered columns are identical. In `{title!r:8}`, the conversion happens first, so the quotes count toward the width.

The third line shows the defaults. The integer 7 lines up on the right in a width of five, and the string `'7'` on the left; `<` and `>` override either one. The fourth line shows that a float with no width takes just the room it needs, and that `<` works for numbers too. The last line is the key check: a format returns a new `str`, and the float in `length` keeps all its digits.

Now change `{title:^12}` to `{title:^11}`. Predict whether the two titles still look the same, then check it.

## 5 · Width and precision on one card

**Predict.**

```quiz
In `{length:6.2f}`, what do the `6` and the `.2` control?
* A minimum of six positions, and exactly two digits after the decimal point
- A maximum of six digits, rounded to two
- Six digits before the point and two after it
```

| Piece | Example | Effect |
|---|---|---|
| `!r` | `{title!r}` | shows quotes and hidden spaces |
| `<`, `>`, `^` | `{title:>8}` | left, right or center inside the width |
| width | `{title:8}` | a minimum; long values push past it |
| precision on text | `{title:.6}` | at most six characters, clipped |
| `0` and `d` | `{copies:03d}` | zero-padded integer, never clipped |
| precision on `f` | `{length:6.2f}` | exactly two decimal places, rounded for display |

The rule for the day: **a format spec shapes the display only. Use `!r` to inspect a value, and keep the original record for searches and later reports.**

**Independent practice** Write a function `inventory_row(title, copies, length)` that returns a row with bars between the fields: an eight-character title preview, a count padded with zeroes to at least four digits and a length with one decimal place. Predict and then check a short title, a title longer than eight characters, a zero count and a five-digit count. Verify each exact returned string with an assertion, and assert that the arguments are unchanged afterwards.

## 6 · Exit ticket

In two or three sentences: **Explain the different jobs of precision in a text field and in a fixed-point field. Why should a clerk keep the original title for later searches?** Save your answer to `submissions/lesson_052_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the [Format specification mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language) in the `string` module documentation. Find the table of alignment options and the paragraph on what precision means for `f` and for strings. Pairs with Sections 1 and 2.

**Coming up:** HW-021, inventory strips, is due **{date:homework-HW-021}, 11:59 p.m. CT**. On {date:class-L053}, continue with [Lesson 053: mappings and dollar templates](class_053.html).

Python Standard Library · Format specification mini-language | https://docs.python.org/3/library/string.html#format-specification-mini-language
