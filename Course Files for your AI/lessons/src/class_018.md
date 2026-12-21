---
format: deep
prereq: Lesson 017 (comprehensions, and when a loop is clearer), Lesson 016 (totals by key) and Lessons 010–011 (reading and writing files with `with open(...)`).
recall-answer: A dictionary comprehension **assigns** each row's value to its key, so a repeated branch **replaces** the earlier value instead of adding to it. Totals need a loop that reads the running total with `.get(branch, 0)` before updating it.
recall-check: ["replac|overwrit|last|doesn.?t add|not add|instead of add|only keeps|keeps only|assign"]
---
**What you'll be able to do after this lesson**

- Build a small **fixture** file so you can rerun a report on known input.
- **Check the shape** of a row (the number of fields) before unpacking it.
- **Validate** a quantity with `.isdecimal()` and a length limit **before** converting it with `int()`.
- Count **rejected** rows while totalling the valid ones, in one readable loop.
- **Replace** a summary report with write mode, and explain what you deliberately leave out of it.

**Recall · 2 minutes** In Lesson 017, why can't a dictionary comprehension over the raw `(branch, quantity)` rows replace the totals loop?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: decide what can leave the desk

Meridian Library's branches now send their batches as a **text file**, one row per line, in the form `branch|quantity`. The manager needs **totals for approved branches** and a **count of bad records**. Some rows will be damaged: a missing field, a word where a number should be, or unrelated text typed into the wrong box, such as a person's name.

Two questions drive today's design. *What must be checked before Python converts anything?* And *what should never reach the manager's report?* Raw rows stay at the desk. Only approved branch names, their totals and a rejection count leave it.

Today you'll put Pack 4's file skills and this pack's totals together: read a file, **guard** each row, total the valid ones, and write a summary that a second run replaces instead of doubling.

## 1 · Make a small fixture

Use a new, empty practice folder: the examples create or replace two files there. Put all three code blocks of this lesson into **one** local Python file, in order. A **fixture** is a small, known input you can reuse while you check changes.

```python
sample = "Bay|3\n Hill | 2 \n\nBay|4\nBay|bad\nOther|1\n"
with open("practice_loans.txt", "w", encoding="utf-8") as out:
    out.write(sample)
```

Each `\n` ends a record, so the file holds six lines: two Bay deliveries, a padded Hill row, a blank line, a Bay row with a bad quantity, and a row for a branch that isn't approved. Every one of them is there on purpose, to exercise one guard.

`encoding="utf-8"` says how Python turns text into bytes on disk and back. The writing side and the reading side should **agree** on the encoding, so this lesson names it on both. For today, assume the file itself is readable UTF-8; missing files and decoding errors come in a later pack.

**Predict.**

```quiz
How many lines does a `for raw in source:` loop see in `practice_loans.txt`?
* 6, including the blank line
- 5, because blank lines are skipped automatically
- 7
```

```quiz
Why does the lesson pass `encoding="utf-8"` when writing **and** when reading?
* So both sides agree on how text becomes bytes
- It makes the file smaller
- Write mode requires it, but reading doesn't
```

## 2 · Validate before conversion

```python
allowed = {"Bay", "Hill"}
totals = {}
rejected = 0
with open("practice_loans.txt", encoding="utf-8") as source:
    for raw in source:
        if not raw.strip():
            continue
        parts = raw.split("|")
        if len(parts) != 2:
            rejected += 1
            continue
        branch = parts[0].strip()
        text = parts[1].strip()
        if branch not in allowed or not text.isdecimal() or len(text) > 3:
            rejected += 1
            continue
        totals[branch] = totals.get(branch, 0) + int(text)
print(totals, rejected)
```

Read the guards from top to bottom; each one protects the line after it.

1. **Blank lines** contribute nothing and aren't errors, so they're skipped without counting.
2. **The field count** comes next. `raw.split("|")` on `"Oak|2|1"` gives three parts, and indexing `parts[0]` and `parts[1]` would silently ignore the third. Checking `len(parts) != 2` first rejects any row with the wrong shape.
3. **Strip each field**, so the padded `" Hill "` matches its approved spelling.
4. **Validate the quantity before converting it.** `.isdecimal()` is true only for a non-empty string of decimal digits, so signs (`"-2"`), decimal points, letters and the empty string all fail. The three-character limit is a local rule for small batches. Zero stays valid.

Only a row that passes every guard reaches `int(text)`, so the conversion can't crash. Trace it: the two good Bay rows add to `7`, Hill contributes `2`, and `Bay|bad` and `Other|1` are the two rejections. The output is `{'Bay': 7, 'Hill': 2} 2`. Each `continue` ends that pass immediately, so a row with two problems is counted **once**.

**Predict.**

```quiz
A row reads `"Oak|2|1\n"`. What is `len(raw.split("|"))`, and what happens to the row?
* 3, so it's rejected before any field is used
- 2, so Oak gets 2
- 3, but Oak still gets 2
```

```quiz
Which of `"007"`, `"-2"`, `""` and `"1000"` pass `text.isdecimal() and len(text) <= 3`?
* Only `"007"`
- `"007"` and `"-2"`
- `"007"` and `"1000"`
```

```quiz
A row `"Other|bad"` fails two checks. How much does it add to `rejected`?
* 1, because `continue` ends the pass at the first failed check
- 2, one per problem
- 0, because the branch check runs first
```

## 3 · Write only the summary

```python
with open("practice_summary.txt", "w", encoding="utf-8") as out:
    for branch, total in totals.items():
        out.write(branch + "|" + str(total) + "\n")
    out.write("Rejected|" + str(rejected) + "\n")
```

The report has one line per approved branch, in the order each branch first appeared, then a fixed `Rejected` line: `Bay|7`, `Hill|2`, `Rejected|2`. Only approved names, totals and a count reach the file. The damaged rows, including any personal name someone typed by mistake, never leave the desk. Leaving raw records out is a deliberate **disclosure decision**: share what the reader needs and nothing more. Even a summary can reveal something about a very small group, so think about the audience before you share it.

Run the whole file twice and open the summary. Write mode (`"w"`) **erases and rebuilds** the report, so it matches the input exactly once. Append mode (`"a"`) would add a second full copy after the first, and anyone who added up every line would see double the activity.

**Predict.**

```quiz
You run the three blocks twice. How many `Rejected|` lines does `practice_summary.txt` contain?
* 1, because write mode replaces the file each run
- 2, one per run
- 0
```

```quiz
What would append mode do on the second run?
- Replace the file, like write mode
* Add a second full copy of the summary after the first
- Raise an error because the file exists
```

## 4 · Worked example: one function, any batch

Here is the whole report as one function, `summarize(lines, allowed)`. It takes lines and returns the report text; it never opens a file itself. In the browser, the "file" is a string split into lines. Predict the output, then press **Show example output**.

```runbox
# Worked example: validate a batch and build the summary text
def summarize(lines, allowed):
    totals = {}
    rejected = 0
    for raw in lines:
        if not raw.strip():
            continue
        parts = raw.split("|")
        if len(parts) != 2:
            rejected += 1
            continue
        branch = parts[0].strip()
        text = parts[1].strip()
        if branch not in allowed or not text.isdecimal() or len(text) > 3:
            rejected += 1
            continue
        totals[branch] = totals.get(branch, 0) + int(text)
    report = []
    for branch, total in totals.items():
        report.append(branch + "|" + str(total) + "\n")
    report.append("Rejected|" + str(rejected) + "\n")
    return "".join(report)

batch = "Oak|4\n Lake | 0\nOak|2|1\n\nPine|003\nSecret Name|5\nLake|-1\nOak|6\n"
print(summarize(batch.split("\n"), {"Oak", "Lake", "Pine"}).strip())
print(summarize([], {"Oak"}).strip())
```

```output
Oak|10
Lake|0
Pine|3
Rejected|3
Rejected|0
```

Trace it. Oak's 4 and 6 make 10. Lake's padded `0` is a real report of zero, so Lake appears with `0`. `"003"` passes the guard and converts to `3`. The three rejections are the extra field, the name that isn't an approved branch, and the negative quantity. The empty batch still produces a valid report, `Rejected|0`, which tells the manager the run happened and found nothing.

On disk the function doesn't change; only the two ends do. Read the lines with `with open(..., encoding="utf-8") as source:` and write the result with `with open("practice_summary.txt", "w", encoding="utf-8") as out: out.write(...)`, exactly as in Pack 4's pipeline.

Now break it. Move `int(text)` above the `isdecimal` check, into a line `quantity = int(text)` right after `text = ...`. Predict what happens on `Secret Name|5`, then on `Lake|-1`, then on a row like `Oak|lots`.

## 5 · The guard ladder

| Step | Check | Rejects |
|---|---|---|
| 1 | `if not raw.strip(): continue` | nothing, it skips blank lines |
| 2 | `len(parts) != 2` | missing or extra separators |
| 3 | `branch not in allowed` | unknown or private text |
| 4 | `not text.isdecimal()` | signs, points, letters, empty |
| 5 | `len(text) > 3` | quantities outside the local rule |
| 6 | `int(text)` | only reached by valid text |

The rule for the pack: **check the shape, then the values, then convert; report only what the reader needs.**

**Independent practice** Change the fixture to include an extra separator, a quantity of zero, a four-digit quantity and a line with two invalid fields. Predict the rejection count, then rerun all three blocks. Next try an entirely blank file: what should the report contain? Finally, use a list comprehension on `totals.items()` to list branches with at least five loans, and leave the validation loop as a loop. Why is it easier to inspect than one expression that validates and totals at once?

## 6 · Exit ticket

In two or three sentences: **Describe one check that must happen before conversion, and one detail you deliberately exclude from the report. Explain how you verified that a second run can't double the totals.** Save your answer to `submissions/lesson_018_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **7.2 Reading and Writing Files** at [docs.python.org/3/tutorial/inputoutput.html](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files), and the entry for [`str.isdecimal`](https://docs.python.org/3/library/stdtypes.html#str.isdecimal). Pairs with Sections 1 and 2.

**Coming up:** HW-009 is due **{date:homework-HW-009}, 11:59 p.m. CT**. The Pack 6 lab, a full closing report like Section 4, and the Pack 6 quiz are on **{date:lab-Week-6}**. Pack 7 starts on {date:class-L019} with [Lesson 019: linear search](../week_07/class_019.html).

Python Tutorial · Reading and writing files | https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
