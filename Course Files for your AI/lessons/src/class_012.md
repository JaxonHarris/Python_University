---
format: deep
recall-answer: Mode `"w"` (write). It erases the old contents and writes the new report. `"a"` would add to the end instead.
recall-check: ["\"w\"|\\bw\\b|write"]
prereq: Lesson 011 (`open(..., "w")`, `.write()`, `with`, list + `"".join()`) and Lesson 010 (`open()`, `for line in f`, `.strip()`, `.split(", ")`).
---
**What you'll be able to do after this lesson**

- Make a **function** with `def name(parameter):` and run it by calling its name.
- Send a result back with `return`, and explain how `return` differs from `print`.
- Pass one function's result into another.
- Split the Pack 4 report program into three named functions and run it end to end.

**Recall · 2 minutes** Which file mode replaces a report file that already exists?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: cutting a long program into pieces

Yesterday's report program works, but it's one long block of code. Now the supervisor wants a second report from the same file. You'd have to copy the block, change it and hope you don't break the first one.

**Functions** fix that. A function is a named piece of code you can run whenever you want, as many times as you want. Today you'll cut the report program into three named pieces, `process_line`, `count_offline` and `build_report`, and then run the whole thing with one line.

## 1 · `def`: giving code a name

You make a function with the word `def` (short for *define*):

```python
def shout(word):
    print(word.upper())
```

- `def` says "here comes a function".
- `shout` is its name.
- `word` in the brackets is a **parameter**: a name for whatever value the function is given.
- The indented lines are the **body**.

Defining a function **doesn't run it**. It just gives the code a name. The body runs when you **call** the function: write its name with a value in the brackets. That value is called an **argument**.

```python
shout("hello")
shout("meridian")
```

Two calls, two runs: `HELLO`, then `MERIDIAN`. Each time, `word` points to whatever that call passed in. One body, many inputs: that's the point of a function.

**Predict.**

```quiz
A program has only `def greet(name):` with the body `print("hi " + name)`, and nothing else. What prints?
- `hi name`
* Nothing
- An error
? `def` only names the code. Nothing runs until something calls `greet(...)`.
```

```quiz
`def double(n):` with body `print(n * 2)`. You call `double(4)` then `double(7)`. What prints?
- `8` only
- An error
* `8` then `14`
? Each call runs the body again with its own value of `n`.
```

## 2 · `return`: sending a result back

`print` shows a value on the screen, and that's the end of it. `return` hands a value **back** to the line that called the function, so that line can store it or use it:

```python
def double(n):
    return n * 2

result = double(4)
print(result)
print(result + 10)
```

This prints `8` then `18`. `double(4)` runs the body, reaches `return n * 2`, and the value `8` comes back to where the call was written. It's as if `double(4)` turned into `8`.

Two more facts:

- When `return` runs, the function stops. Any lines after it in the body are skipped.
- A function with no `return` still gives something back: `None`, the "nothing" value from Lesson 002.

**Predict.**

```quiz
`def add(a, b):` with body `return a + b`. After `x = add(2, 3)`, what is `x`?
- `None`
* `5`
- `"5"`
```

```quiz
`def label():` with body `print("done")` and no `return`. After `y = label()`, what is `y`?
- `"done"`
* `None`
- An error
? The function prints "done", but it hands back nothing, which is `None`.
```

## 3 · One function feeding another

A call turns into a value, so you can pass one function's result straight into another:

```python
def clean(text):
    return text.strip()

def tag(text):
    return "[entry] " + text

line = "  pump 11, sector 2, offline  "
print(tag(clean(line)))
```

Work from the inside out: `clean(line)` runs first and returns the text without the spaces. That result goes into `tag`, which adds `[entry] ` to the front. Then `print` shows `[entry] pump 11, sector 2, offline`.

Each step has a name, and each can be reused on its own. To add a third step, you add a third function.

**Predict.**

```quiz
Using `clean` and `tag` above, what does `tag(clean(line))` print?
* `[entry] pump 11, sector 2, offline`
- `[entry]   pump 11, sector 2, offline  `
- An error
? `clean` runs first and removes the spaces, then `tag` adds the label.
```

```quiz
Why use two small functions instead of one that does both?
- It runs faster
* Each one can be reused on its own
- Python requires it
```

## 4 · The report program as functions

Yesterday's long block, cut into three named pieces:

| Function | Takes | Gives back | What it does |
|---|---|---|---|
| `process_line(line)` | one line | the report line, ending in `"\n"` | splits the line; adds `OFFLINE: ` if it's offline |
| `count_offline(lines)` | a list of lines | a number | counts the offline lines |
| `build_report(lines)` | a list of lines | the whole report as one string | uses the other two, then joins everything |

As in Lessons 010 and 011, this example keeps the file's text in a string so everyone sees the same output. Read it from the top: the three `def` blocks only name the functions. The work happens at the bottom, when `build_report(lines)` is called.

```runbox
# Worked example — the full Meridian pipeline, as functions
# In the browser we simulate the input file with a string and print the
# output (real version: "with open("roster.txt") as roster:" on the read
# side, "with open("roster_report.txt", "w") as report:" on the write side).
def process_line(line):
    device, sector, status = line.strip().split(", ")
    if status == "offline":
        return "OFFLINE: " + line.strip() + "\n"
    else:
        return line.strip() + "\n"

def count_offline(lines):
    offline = 0
    for line in lines:
        device, sector, status = line.strip().split(", ")
        if status == "offline":
            offline = offline + 1
    return offline

def build_report(lines):
    report_lines = []
    for line in lines:
        report_lines.append(process_line(line))
    report_lines.append("total offline: " + str(count_offline(lines)) + "\n")
    return "".join(report_lines)

roster_text = """meter 42, sector 7, online
pump 11, sector 2, offline
gate 3, sector 5, online
pump 8, sector 2, offline
valve 15, sector 9, online"""
lines = roster_text.split("\n")
print(build_report(lines))
```

```output
meter 42, sector 7, online
OFFLINE: pump 11, sector 2, offline
gate 3, sector 5, online
OFFLINE: pump 8, sector 2, offline
valve 15, sector 9, online
total offline: 2

```

Notice that `build_report` never opens a file. It takes lines and returns text. Reading and writing the files happens outside the functions. That keeps the functions simple and easy to test. Need a second kind of report? Write one more function that takes the same `lines`.

## 5 · The version that uses real files

Here's the same program reading and writing real files. The three functions are exactly the same. Only the start and the end change:

```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    if status == "offline":
        return "OFFLINE: " + line.strip() + "\n"
    else:
        return line.strip() + "\n"

def count_offline(lines):
    offline = 0
    for line in lines:
        device, sector, status = line.strip().split(", ")
        if status == "offline":
            offline = offline + 1
    return offline

def build_report(lines):
    report_lines = []
    for line in lines:
        report_lines.append(process_line(line))
    report_lines.append("total offline: " + str(count_offline(lines)) + "\n")
    return "".join(report_lines)

with open("roster.txt") as roster:
    lines = []
    for line in roster:
        lines.append(line)

report_text = build_report(lines)

with open("roster_report.txt", "w") as report:
    report.write(report_text)
```

- The first `with` block reads the file's lines into a list.
- `build_report(lines)` does all the work in one call.
- The second `with` block writes the finished text. Because it uses `"w"`, running the program again rebuilds the report from scratch.

## 6 · `print` or `return`?

| | `print(value)` | `return value` |
|---|---|---|
| Shows something on screen | Yes | No |
| Hands a value back to the caller | No (it gives back `None`) | Yes |
| Who it's for | people reading the screen | the rest of your program |

Rule of thumb: **`print` is for people, `return` is for programs.**

**Independent practice** Write a function `last_field(line)` that returns the last part of an equipment line, such as `"online"` from `"gate 3, sector 5, online"`. Call it on two different lines and print both results.

## 7 · Exit ticket

In two or three sentences: **What's the difference between `print` and `return`, and why does `return` let one function feed another? Name the three functions in today's program and what each one takes and gives back.** Save your answer to `submissions/lesson_012_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 15 minutes): from the Python tutorial, **4.8 Defining Functions** at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#defining-functions). Focus on the first example and the part about `None`.

**Coming up:** HW-007 (today's three functions, with real files) is due **{date:homework-HW-007}, 11:59 p.m. CT**. On {date:lab-Week-4}, do the Pack 4 lab, then take the Pack 4 quiz. On {date:class-L013}, Pack 5 starts with [Lesson 013: two names for one list](../week_05/class_013.html).

Python Tutorial · Defining Functions | https://docs.python.org/3/tutorial/controlflow.html#defining-functions
