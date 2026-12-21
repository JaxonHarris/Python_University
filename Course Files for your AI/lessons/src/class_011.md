---
format: deep
recall-answer: The empty string, `""`. That's how a program knows there's nothing left to read.
recall-check: ["\"\"|empty"]
prereq: Lesson 010 (`open()`, `.readline()`, `for line in f`, `.strip()`, `.split(", ")`, `with` blocks) and Lesson 008 (string methods).
---
**What you'll be able to do after this lesson**

- Create or replace a text file with `open("name.txt", "w")`, and say what `"w"` does to a file that already exists.
- Write text into a file with `.write()`, adding the newlines yourself.
- Add to the end of a file with `"a"` mode.
- Use a `with` block so a file you write is always saved properly.
- Build a **read, change, write** program: read a file, change each line, and write a new file.

**Recall · 2 minutes** When you read past the end of a file with `.readline()`, what do you get?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: a report file

Yesterday you read the equipment file and printed a report on the screen. Today the shift supervisor wants the report as a **file** they can open, print or pass on. So today you learn to **write** files: read `roster.txt`, change each line (put `OFFLINE:` in front of offline equipment), and write the result to a new file, `roster_report.txt`, with a total at the bottom.

The input file is the same as Lesson 010:

```python
meter 42, sector 7, online
pump 11, sector 2, offline
gate 3, sector 5, online
pump 8, sector 2, offline
valve 15, sector 9, online
```

## 1 · The mode: reading or writing?

`open()` takes an optional second value, the **mode**, which says what you want to do with the file. With no mode, it opens the file for reading.

| Mode | What it does | If the file already exists |
|---|---|---|
| `"r"` (the default) | read | reads it; error if the file is missing |
| `"w"` | write | **erases it first**; makes a new file if it's missing |

Memorize that `"w"` row. Opening an existing file with `"w"` deletes everything in it before you write a single character. To add to a file without erasing it, use `"a"` (Section 5).

**Predict.**

```quiz
`open("report.txt", "w")` on a file that already has 50 lines. What happens to them?
- Nothing; you write after them
* They're erased the moment the file opens
- An error, because the file exists
```

```quiz
`open("new_report.txt", "w")` when that file doesn't exist yet. What happens?
- An error; you must create the file first
- It opens as an empty file you can only read
* A new, empty file is created, ready to write
```

## 2 · `.write()`: putting text in the file

`f.write("text")` puts that text into the file. That's all. It does **not** add a newline. When you read, the newlines came from the file. When you write, you add them yourself with `"\n"`:

```python
report = open("roster_report.txt", "w")
report.write("Meridian Utilities — shift report")
report.write("\n")
report.write("meter 42, sector 7, online")
report.write("\n")
report.close()
```

Every line you want in the file needs a `"\n"` after it, or the lines run together. Usually you put it in the same string: `report.write("meter 42\n")`.

**Predict.**

```quiz
`f.write("gate 3")` then `f.write("sector 5")`, with no newline in between. What's in the file?
- `gate 3` on one line and `sector 5` on the next
* `gate 3sector 5` on one line
- An error
? `.write()` never adds a newline on its own.
```

## 3 · `with` for writing

Same rule as Lesson 010: every `open()` goes in a `with` block. It matters even more for writing. Python doesn't always write your text to the disk straight away. It may hold some back and save it when the file is **closed**. If the program crashes before the file is closed, that text can be lost. A `with` block closes the file when the block ends, even after an error, so your text is always saved:

```python
with open("roster_report.txt", "w") as report:
    report.write("Meridian Utilities — shift report\n")
    report.write("meter 42, sector 7, online\n")
# report is closed (and flushed) here, automatically
```

("Flushed" in the comment means "saved to the disk".)

**Predict.**

```quiz
Inside a `with open("report.txt", "w") as f:` block, you write 3 lines, then a line causes an error. What happens to the file?
- It's deleted, because the program crashed
* It's still closed and saved, with the 3 lines
- It stays open forever
? `with` closes the file when the block ends, even if the block ends with an error.
```

```quiz
Why does closing a file you wrote to matter?
- It doesn't; text is saved as you go
* Some text may only be saved when the file closes
- Closing deletes the file
```

## 4 · Building the text up first

Often it's easiest to collect all the lines in a **list** first, then write them in one go:

- Start with an empty list: `lines = []`.
- `.append()` each finished line, newline included.
- `"".join(lines)` glues all the pieces into one string. The string before `.join` (here `""`, nothing) is what goes between the pieces.
- Write that one string with a single `.write()`.

**Predict.**

```quiz
`lines = ["a\n", "b\n", "c\n"]`, then `text = "".join(lines)`. What is `text`?
- `"a b c"`
* `"a\nb\nc\n"`
- `["a\n", "b\n", "c\n"]`
? `join` glues the pieces together exactly as they are, newlines included, with nothing in between.
```

```quiz
`lines = []`, then `lines.append("x\n")` three times. What is `lines`?
* `["x\n", "x\n", "x\n"]`
- `["xxx\n"]`
- An error
```

## 5 · `"a"` mode: adding to the end

`open("log.txt", "a")` opens a file for writing but keeps what's already there. New text goes at the end. It's called **append** mode. Same `.write()`, same `with` rule. The only difference is where you start: `"w"` starts with an empty file, `"a"` starts after the last character already in it.

Rule of thumb: a report you rebuild from scratch each time uses `"w"`. A log you keep adding to uses `"a"`.

```quiz
`log.txt` holds `shift 1\n`. You run `with open("log.txt", "a") as f: f.write("shift 2\n")`. What's in the file now?
- `shift 2\n`
* `shift 1\nshift 2\n`
- An error
? `"a"` keeps the old text and adds the new text after it.
```

## 6 · The full program: read, change, write

As in Lesson 010, this example keeps the input file's text in a string so everyone sees the same output. Instead of writing a real file, it builds the file's text in a list and prints it, so you can see exactly what would be saved. In the homework and lab you'll use `with open("roster.txt") as roster:` to read and `with open("roster_report.txt", "w") as report:` to write.

```runbox
# Worked example — Meridian roster report, written to a new file
# In the browser we simulate the input file with a string and the output
# file with a list (real version: "with open("roster.txt") as roster:"
# and "with open("roster_report.txt", "w") as report:").
roster_text = """meter 42, sector 7, online
pump 11, sector 2, offline
gate 3, sector 5, online
pump 8, sector 2, offline
valve 15, sector 9, online"""
offline = 0
report_lines = []
for line in roster_text.split("\n"):
    device, sector, status = line.strip().split(", ")
    if status == "offline":
        report_lines.append("OFFLINE: " + line.strip() + "\n")
        offline = offline + 1
    else:
        report_lines.append(line.strip() + "\n")
report_lines.append("total offline: " + str(offline) + "\n")
report_text = "".join(report_lines)
print(report_text)
```

```output
meter 42, sector 7, online
OFFLINE: pump 11, sector 2, offline
gate 3, sector 5, online
OFFLINE: pump 8, sector 2, offline
valve 15, sector 9, online
total offline: 2

```

The blank line at the end is real: `report_text` already ends with a newline, and `print()` adds one more. In the real program, the last step is `report.write(report_text)` inside a `with open("roster_report.txt", "w") as report:` block.

## 7 · Reading and writing side by side

| | Reading (Lesson 010) | Writing (today) |
|---|---|---|
| Open | `open("roster.txt")` | `open("report.txt", "w")`, or `"a"` to add |
| How | `.read()`, `.readline()`, `for line in f` | `.write(text)` |
| Newlines | come from the file; remove with `.strip()` | you add them: `"text\n"` |
| File already exists | read as it is | `"w"` erases it; `"a"` keeps it and adds to the end |
| Closing | `with`, always | `with`, always (that's when it's saved) |

**Independent practice** Write a short program that writes a two-line report to a new file. Predict what the file holds after you run the program twice with `"w"`, and after you run it twice with `"a"`. Explain the difference.

## 8 · Exit ticket

In two or three sentences: **What does `"w"` mode do to a file that already exists, and why does that make `"a"` the right choice for a log? Why does `with` matter even more when writing than when reading?** Save your answer to `submissions/lesson_011_exit.txt`.

## 9 · Before next class

**Reading** (free, official, about 20 minutes): from the Python tutorial, **7.2 Reading and Writing Files** at [docs.python.org/3/tutorial/inputoutput.html](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files), this time paying attention to the modes and `.write()`.

**Coming up:** On {date:class-L012}, continue with [Lesson 012](class_012.html). HW-007 is due **{date:homework-HW-007}, 11:59 p.m. CT**.

Python Tutorial · Reading and Writing Files | https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
