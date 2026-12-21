---
format: deep
prereq: Lesson 030 (handling one bad row inside a loop), Lesson 012 (functions that return a value) and Lesson 002 (division and floor division with `//`).
recall-answer: Inside the loop, a bad row raises during its own pass: the handler deals with it, and the loop carries on with the **next** row. With the `try` around the whole loop, the first bad row jumps past the loop, and every later row is lost.
recall-check: ["next|later|rest|remaining|continu|carr|keep|each row|every row|other rows|lost|skip|stop"]
---
**What you'll be able to do after this lesson**

- Explain what a **module** and its **namespace** are.
- Import names in two ways, `import math` and `from math import ceil`, and say which names each one makes available.
- Write an `if __name__ == "__main__":` guard and explain what it protects.
- Predict exactly what prints when a file is run directly, and when it's imported.
- Avoid naming a file after a module you mean to import.

**Recall · 2 minutes** In Lesson 030, why does the `try` go inside the loop when every row must still be processed?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: crates of returns

Meridian Library packs returned books into crates, and each crate holds six books. How many crates hold 12 books? What changes at 13?

Twelve books fill exactly 2 crates. Thirteen need a third crate for the one book left over, so the count rounds **up**. Floor division, `13 // 6`, gives 2 and would leave a book on the floor. Today you'll round up with a function from Python's `math` module, put your own function in a file that a second program can reuse, and keep that file's demonstration quiet when it's imported.

## 1 · Where names come from

A **module** gives code its own collection of names, called a **namespace**. Any Python source file can be a module, and the standard library supplies many more.

- After `import math`, the name `math` refers to the module, and you reach its functions with a dot: `math.ceil(13 / 6)` rounds up to 3.
- After `from math import ceil`, the name `ceil` is available directly. That form alone does **not** create the name `math`.

Make a fresh practice folder for today. Don't name a file after a module you mean to import, such as `csv.py` or `random.py`: a local file with that name can hide the real module.

**Predict.**

```quiz
What does `math.ceil(7 / 6)` return?
- `1`
- `1.1666666666666667`
* `2`
```

```quiz
A program has only `from math import ceil`. What does `math.ceil(2.5)` do?
* Raises `NameError`
- Returns `3`
- Returns `2`
? The name `math` was never bound.
```

## 2 · Run the file directly

```python
import math
def crates_needed(books):
    return math.ceil(books / 6)
def main():
    for count in [0, 12, 13]:
        print(count, crates_needed(count))
if __name__ == "__main__":
    main()
```

Assume small, nonnegative whole-number counts. Save the code as `crates.py` in your practice folder, and run `python3 crates.py` from that folder. Expect the pairs `0 0`, `12 2` and `13 3`.

Every module has a special name, `__name__`. Running a file directly sets that file's `__name__` to `"__main__"`, so the **guard** at the bottom is true, and it calls `main()`, the demonstration.

**Predict.**

```quiz
What would `crates_needed(6)` return?
- `2`
* `1`
- `0`
```

```quiz
When you run `python3 crates.py`, what is `__name__` inside that file?
- `"crates"`
- `"crates.py"`
* `"__main__"`
```

## 3 · Import the same code

Next to `crates.py`, save a second file, `desk.py`, with two lines: `import crates`, then `print(crates.crates_needed(7))`. Predict how many lines will appear, then run `python3 desk.py`.

The first time a module is imported, Python runs its top-level statements, including the `def` lines that create its functions. Inside the imported file, `__name__` is now `"crates"`, so the guard is false and the demonstration is skipped. Only `desk.py`'s own line prints: `2`. A `print` **outside** the guard would still run during the import.

**Predict.**

```quiz
How many lines does `python3 desk.py` print?
* 1: the guard skips the demonstration during the import
- 4: the three demonstration lines, then `2`
- 0
```

```quiz
`crates.py` gains a line `print("crates loaded")` at the top level, outside the guard. What does `python3 desk.py` print now?
- Only `2`
* `crates loaded`, then `2`
- `2`, then `crates loaded`
```

## 4 · Worked example: where each name comes from

This file uses both import forms and shows the names Python sets. Predict every line, then press **Show example output**.

```runbox
# Worked example: two import forms, and the name each module gets
import math
from math import ceil

def crates_needed(books):
    return math.ceil(books / 6)

print("this file runs as", __name__)
print("the math module is named", math.__name__)
for books in [0, 6, 7, 12, 13]:
    print(books, crates_needed(books), ceil(books / 6), books // 6)
```

```output
this file runs as __main__
the math module is named math
0 0 0 0
6 1 1 1
7 2 2 1
12 2 2 2
13 3 3 2
```

The file you run is always `__main__`; an imported module keeps its own name, which is how the guard tells the two situations apart. The second and third columns agree, because `math.ceil` and `ceil` are the same function reached by two names. The last column is floor division: it matches only when the books fill their crates exactly, and it comes up one crate short for 7 and 13.

Now add `from math import floor` and a fifth column, `floor(books / 6)`, and predict it before you run it. Which column does it match?

## 5 · Modules on one card

**Predict.**

```quiz
You save a practice file as `csv.py`, then run a program in the same folder that says `import csv`. Which `csv` does it get?
- The standard library's `csv`, always
- An error, because two modules share a name
* Your own `csv.py`, which hides the standard library's module
```

| You write | Names you get | Use it as |
|---|---|---|
| `import math` | `math` | `math.ceil(13 / 6)` |
| `from math import ceil` | `ceil` only | `ceil(13 / 6)` |
| `import crates` | `crates`, from `crates.py` in the same folder | `crates.crates_needed(7)` |
| `if __name__ == "__main__":` | none | runs its body only when the file is run directly |

The rule for the day: **definitions go at the top level, demonstrations go inside the guard. Then one file works both as a program and as a module.**

**Independent practice** Change `desk.py` to use `from crates import crates_needed`, and update the call to match. Add cases for 6 and 7. Then add a function to `crates.py` that computes the unused spaces in the crates, call it from `desk.py`, and show that running `crates.py` directly still prints the original three lines.

## 6 · Exit ticket

In two or three sentences: **A teammate sees the demonstration every time they start a program that imports `crates`. Which statement would you look for outside the guard, and why should the function definitions stay outside it?** Save your answer to `submissions/lesson_031_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Executing modules as scripts** in the Python tutorial at [docs.python.org/3/tutorial/modules.html](https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts). It's short; if you have time, read the start of the modules chapter too. Pairs with Sections 2 and 3.

**Coming up:** HW-014 (crate counter) is due **{date:homework-HW-014}, 11:59 p.m. CT**; it builds on today's crates and guard. On {date:class-L032}, continue with [Lesson 032: paths and CSV records](class_032.html).

Python Tutorial · Executing modules as scripts | https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts
