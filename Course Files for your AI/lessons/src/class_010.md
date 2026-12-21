---
format: deep
recall-answer: `0`. `.get()` gives back the default you supplied when the key is missing, instead of causing a `KeyError`.
recall-check: ["\\b0\\b|zero"]
prereq: Lesson 007 (`while` loops), Lesson 008 (`for` loops, `.strip()`), Lesson 009 (`.split()`, `break` / `continue`, dictionaries).
---
**What you'll be able to do after this lesson**

- Explain the difference between a **file** saved on disk and a list in a running program, and why programs read data from files.
- Open a text file with `open()` and read it line by line with a `for` loop.
- Read one line at a time with `.readline()`, and spot the end of the file.
- Tidy each line with `.strip()` and cut it into parts with `.split()`.
- Close a file, or let a `with` block close it for you.

**Recall · 2 minutes** `d = {"a": 1}`. What does `d.get("z", 0)` give?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: the equipment file

Back at the made-up water utility. Until now your data has been typed straight into the program, like `names = ["alice", "bob"]`. The problem: every time the data changes, someone has to edit the code. Real programs keep their data in a **file** instead, and read it when they start. Change the file, not the code.

Today's file lists the utility's equipment, one item per line:

```python
meter 42, sector 7, online
pump 11, sector 2, offline
gate 3, sector 5, online
```

Each line has three parts separated by a comma and a space: the device, the sector (area) it's in, and whether it's online. You'll read the file line by line, split each line into its parts, and report on each one: the same loop-and-report shape as Lesson 009, but with the data coming from a file.

## 1 · Files on disk, lists in memory

| | File on disk | List in a program |
|---|---|---|
| Where it lives | saved on the computer, until someone deletes it | in the computer's **memory**, only while the program runs |
| How you change it | edit the file; the program sees the change next time it runs | edit the code |

A **text file** is just lines of text, one after another. To use one, a program **opens** it, reads it, and **closes** it when it's done.

**Predict.**

```quiz
Where does a list's data live, and where does a file's data live?
- Both on the disk
* List: in memory, gone when the program ends. File: on disk, kept between runs.
- Both in memory, in different variables
```

```quiz
Why keep the equipment list in a file instead of typing it into the program?
- Files are faster than lists
- Lists can't hold strings
* The data can change without anyone editing the code
```

## 2 · `open()`: connecting to a file

The built-in `open()` function connects your program to a file and gives back a **file object**: something you can read from.

```python
roster = open("roster.txt")
```

`"roster.txt"` is the file's name. `open()` doesn't read anything yet. It just opens the connection. You then pull text out with one of these:

| How | What it does | What you get |
|---|---|---|
| `f.read()` | reads the whole file | one big string |
| `f.readline()` | reads the next line | one string, ending in a newline; `""` when there's nothing left |
| `for line in f:` | loops over the lines | each pass, `line` is the next line |

A **newline** is the invisible character at the end of each line that starts a new line. Python writes it as `\n`.

The key fact: when `.readline()` reaches the end of the file, it gives back `""`, the empty string. That's how a loop knows to stop.

**Predict.**

```quiz
`f = open("roster.txt")`. What does `f` point to right after this line?
- The file's text as one string
* A file object: a connection to the file, not its text yet
- A list of the file's lines
```

```quiz
A file has 3 lines. You call `f.readline()` a fourth time. What do you get?
- An error
- The last line again
* The empty string `""`
? There are no lines left, so `.readline()` gives back `""` to say "end of file".
```

## 3 · Reading with `while` and `.readline()`

Here's the `while` loop from Lesson 007 reading a file one line at a time:

```python
roster = open("roster.txt")
line = roster.readline()
while line != "":
    print(line.strip())
    line = roster.readline()
roster.close()
```

Read the first line. While it isn't empty: print it, then read the next one. When `.readline()` gives `""`, the condition is `False` and the loop ends. `.strip()` removes the newline at the end of each line, and `.close()` ends the connection to the file.

**Predict.**

```quiz
On a 3-line file, how many lines does that loop print?
- 2
* 3
- 4
? Every real line prints. Reading `""` is what stops the loop, and `""` never prints.
```

```quiz
What if you forget the `line = roster.readline()` at the bottom of the loop?
- It prints the first line once, then stops
* It loops forever printing the first line
- An error, because `line` doesn't exist
? `line` never changes, so `line != ""` stays True.
```

```quiz
The file's line is `gate 3, sector 5, online`. What exactly does `.readline()` give back?
- `"gate 3, sector 5, online"` with no newline
* `"gate 3, sector 5, online\n"`, with the newline at the end
- A list of the line's words
? `.readline()` keeps the newline. That's why we use `.strip()`.
```

## 4 · The easier way: `for line in f`

A `for` loop can go straight through a file, one line per pass. Same result, less to get wrong:

```python
roster = open("roster.txt")
for line in roster:
    print(line.strip())
roster.close()
```

Use `for line in f` by default. Use `while` with `.readline()` only when you need to decide line by line whether to keep reading.

Each line is a string, so the string methods you know all work. Cut a line into its three parts like this:

```python
for line in roster:
    device, sector, status = line.strip().split(", ")
    print(device, sector, status)
```

`line.strip().split(", ")` gives a list of 3 strings. `device, sector, status = ...` hands them out to three names in one go: first item to `device`, second to `sector`, third to `status`. This is called **unpacking**. The number of names must match the number of pieces.

**Predict.**

```quiz
`line = "meter 42, sector 7, online\n"`, then `parts = line.strip().split(", ")`. What is `parts`?
- `["meter 42", "sector 7", "online\n"]`
* `["meter 42", "sector 7", "online"]`
- `"meter 42 sector 7 online"`
? `.strip()` removes the newline first, then `.split(", ")` cuts at each comma and space.
```

```quiz
`a, b, c = "x, y, z".split(", ")`. What is `b`?
* `"y"`
- `"x"`
- `"x, y, z"`
? The second piece goes to the second name.
```

## 5 · `with`: closing files for you

Forgetting `.close()` is a classic beginner bug. A `with` block closes the file automatically when the block ends, even if an error happens inside it:

```python
with open("roster.txt") as roster:
    for line in roster:
        print(line.strip())
# roster is closed here, automatically
```

Read it as "with this file open, call it `roster`, and do the indented lines". Make it a habit: **every `open()` goes in a `with`**.

```quiz
`with open("roster.txt") as f:` and an indented block. When is `f` closed?
- Never, unless you call `f.close()` yourself
* Automatically, as soon as the indented block ends
- When the computer restarts
```

## 6 · The equipment report

So that everyone sees the same output, this example puts the file's text straight into the program as a string, then splits it into lines with `.split("\n")`. That gives the same lines a `for` loop over the real file would. Text inside three quote marks (`"""`) can run over several lines. In the homework and lab you'll use `open()` on a real file.

The program prints each line, adds `OFFLINE:` in front of any offline equipment, and counts the offline items.

```runbox
# Worked example — Meridian roster report
# In the browser we simulate the file with a string (a real file on disk
# would be read with: roster = open("roster.txt") then "for line in roster:").
roster_text = """meter 42, sector 7, online
pump 11, sector 2, offline
gate 3, sector 5, online
pump 8, sector 2, offline
valve 15, sector 9, online"""
offline = 0
for line in roster_text.split("\n"):
    device, sector, status = line.strip().split(", ")
    if status == "offline":
        print("OFFLINE:", line.strip())
        offline = offline + 1
    else:
        print(line.strip())
print("total offline:", offline)
```

```output
meter 42, sector 7, online
OFFLINE: pump 11, sector 2, offline
gate 3, sector 5, online
OFFLINE: pump 8, sector 2, offline
valve 15, sector 9, online
total offline: 2
```

**Independent practice** Write a `with` block that reads an equipment file and prints only the offline lines, from memory. Then trace it twice on paper: once for an empty file (what prints?) and once for a file with one offline pump.

## 7 · Exit ticket

In two or three sentences: **When would you pick `while` with `.readline()` over `for line in f`? Why should every `open()` go in a `with` block?** Save your answer to `submissions/lesson_010_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 20 minutes): from the Python tutorial, **7.2 Reading and Writing Files** and **7.2.1 Methods of File Objects** at [docs.python.org/3/tutorial/inputoutput.html](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files).

**Coming up:** On {date:class-L011}, continue with [Lesson 011](class_011.html). HW-007 comes after Lesson 012, due **{date:homework-HW-007}, 11:59 p.m. CT**.

Python Tutorial · Reading and Writing Files | https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
