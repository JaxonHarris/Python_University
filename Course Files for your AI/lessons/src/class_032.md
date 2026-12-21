---
format: deep
prereq: Lesson 031 (importing modules), Lesson 030 (`try` and `except ValueError`) and Lessons 010–011 (reading and writing files, and splitting lines).
recall-answer: So the demonstration runs only when the file is run **directly**. When another program imports the module, `__name__` is the module's own name, the guard is false, and the demonstration stays quiet, while the function definitions outside the guard are still created.
recall-check: ["import|directly|run as|quiet|main|skip"]
---
**What you'll be able to do after this lesson**

- Name a file with a `Path`, and say what a relative path is relative to.
- Create a file only if its name is still free, with mode `"x"`.
- Write rows with `csv.writer` and read them back with `csv.reader`, including a field that contains a comma.
- Take the header with `next(reader, None)`, and convert a field from text before doing arithmetic.
- Explain why splitting lines on commas yourself breaks on quoted fields.

**Recall · 2 minutes** In Lesson 031, why does a module's demonstration go inside `if __name__ == "__main__":`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a comma inside a name

A delivery report arrives from a branch named `Bay, East`. Recall Lesson 010, where you split each line of a file on a separator. Why might splitting every line on a comma create a third column?

Because the comma inside `Bay, East` looks exactly like a separator: `"Bay, East,4".split(",")` gives three pieces. Today you'll write two records with Python's `csv` module, which protects that comma with quotes, and recover the original names and numeric counts.

## 1 · Decide what a path means

A `Path`, from the `pathlib` module, represents a **location**. Making one doesn't create a file. A **relative** path such as `Path("deliveries.csv")` is interpreted from the **working directory**, the folder you launched Python from, when the file is opened. Check `Path.cwd()` if you're unsure where that is. When `folder` is a `Path`, `folder / "deliveries.csv"` joins a folder and a filename.

Use a new practice folder. Mode `"x"` creates a file only if that name is free. Run the same code a second time and `open` raises `FileExistsError`, which protects your first copy. Use a fresh filename if you repeat the demonstration.

**Predict.**

```quiz
What does `Path("deliveries.csv")` do on its own?
* Names a location
- Creates an empty file
- Opens the file for reading
? No file is created.
```

```quiz
A program opens `deliveries.csv` with mode `"x"`, and that file already exists. What happens?
- The file is overwritten
* `FileExistsError`
- The new rows are added to the end
? Mode `"x"` refuses to replace a file.
```

## 2 · Round-trip two records

```python
from pathlib import Path
import csv
path = Path("deliveries.csv")
with path.open("x", encoding="utf-8", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["branch", "count"])
    writer.writerow(["Bay, East", 4])
    writer.writerow(["Hill", 0])
with path.open(encoding="utf-8", newline="") as source:
    reader = csv.reader(source)
    print(next(reader, None))
    for row in reader:
        print(row, int(row[1]) + 1)
```

The first print shows the two column names, taken with `next(reader, None)`. The next line is `['Bay, East', '4'] 5`: the comma stayed inside one field, and the count came back as the **text** `'4'`, so it needs `int()` before you can add 1. Hill's count becomes 1 in the calculation, but the file still holds the original 0.

Opening the file with `newline=""` lets the `csv` module manage line endings itself; its documentation asks for that when writing and when reading.

**Predict.**

```quiz
What does `row[1]` hold for the Bay, East row?
- The number `4`
- `' East'`
* The text `'4'`
```

```quiz
Why does the program write `int(row[1]) + 1` rather than `row[1] + 1`?
* The reader returns text, and adding a number to text raises `TypeError`
- `int` rounds the count
- `row[1]` is `None`
```

## 3 · Read what was written

Open `deliveries.csv` in a plain text editor. You'll see `"Bay, East",4`: the writer put **quotes** around the field that contains a comma, so a reader can tell that comma apart from the separators. The reader removes those quotes and returns every field as a string.

The call `next(reader, None)` takes **one** row from the reader: here, the header. If the file had no rows at all, it would return `None` instead of raising an error. Once the header is taken, the `for` loop sees only the data rows, so a file that holds just a header gives the loop nothing to do.

**Predict.**

```quiz
The file holds only the header line. What does the `for` loop print?
- The header again
* Nothing
- `None`
? `next` already took the only row.
```

```quiz
The file is completely empty. What does `next(reader, None)` return?
- `[]`
- It raises an error
* `None`
```

## 4 · Worked example: two ways to read one file

This version writes the same rows with mode `"w"`, so you can run it again, then reads the file twice: once by splitting each line yourself, once with `csv.reader`. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: a quoted comma, read two ways
from pathlib import Path
import csv

path = Path("deliveries_demo.csv")
with path.open("w", encoding="utf-8", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["branch", "count"])
    writer.writerow(["Bay, East", 4])
    writer.writerow(["Hill", 0])

for line in path.read_text(encoding="utf-8").splitlines():
    print(line, "->", line.split(","))
with path.open(encoding="utf-8", newline="") as source:
    for row in csv.reader(source):
        print(row)
```

```output
branch,count -> ['branch', 'count']
"Bay, East",4 -> ['"Bay', ' East"', '4']
Hill,0 -> ['Hill', '0']
['branch', 'count']
['Bay, East', '4']
['Hill', '0']
```

The quotes really are in the file, as Section 3 said. Splitting the line yourself treats every comma alike, so the Bay, East row comes apart into three pieces, with the quote marks stuck to them. `csv.reader` understands the quoting and returns the two fields the writer started with, both as text.

Now add the row `["Lake", "2, maybe"]` to the writer, and predict both readings of it before you run it.

## 5 · CSV files on one card

**Predict.**

```quiz
`folder` is `Path("returns")`. What does `folder / "deliveries.csv"` give?
* A path to `deliveries.csv` inside the `returns` folder
- A number, the result of a division
- `TypeError`, because you can't divide by text
```

| Step | Code | Remember |
|---|---|---|
| name a file | `path = Path("deliveries.csv")` | relative to the working directory |
| create it once | `path.open("x", encoding="utf-8", newline="")` | `FileExistsError` if the name is taken |
| write a row | `writer.writerow(["Bay, East", 4])` | a comma inside a field gets quoted |
| read rows | `csv.reader(source)` | every field comes back as text |
| take the header | `next(reader, None)` | `None` if there are no rows at all |
| use a count | `int(row[1])` | convert before any arithmetic |

The rule for the day: **let the `csv` module handle commas and quotes, and convert each field from text yourself.**

**Independent practice** Copy just the reading part, with its imports and path, into a second file. Check that the header equals `["branch", "count"]`. Before indexing each data row, check that its length is two. Convert the second field inside a `ValueError` handler, and count the rows you skip. Try a short row and a non-numeric count in a practice copy, and check that later valid records survive.

## 6 · Exit ticket

In two or three sentences: **Explain why the comma in Bay, East stays inside one field, and why adding 1 needs a conversion. Which comparison would catch a swapped header?** Save your answer to `submissions/lesson_032_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`csv.reader`](https://docs.python.org/3/library/csv.html#csv.reader) in the `csv` documentation, then [`Path.open`](https://docs.python.org/3/library/pathlib.html#pathlib.Path.open) in `pathlib`. Pairs with Sections 1 and 2.

**Coming up:** HW-014 is due **{date:homework-HW-014}, 11:59 p.m. CT**. On {date:class-L033}, finish the pack with [Lesson 033: command-line arguments](class_033.html).

Python Standard Library · csv.reader | https://docs.python.org/3/library/csv.html#csv.reader
