---
format: deep
prereq: Lesson 032 (reading records and converting text fields), Lesson 031 (modules and the `__main__` guard) and Lesson 030 (reporting a broken rule).
recall-answer: The writer put **quotes** around the field because it contains a comma, and the reader understands that quoting, so the comma inside the quotes isn't treated as a separator. `split(",")` treats every comma alike and ignores the quotes.
recall-check: ["quot"]
---
**What you'll be able to do after this lesson**

- Explain what a **command-line interface** is, and tell a **positional** argument from an **option**.
- Define arguments with `argparse`, including a type conversion and a default.
- Rehearse a command by passing a list of strings to `main`, before using real arguments.
- Tell a **conversion** error apart from a broken **rule**, and report each one clearly.
- Keep the calculation apart from the parser, so other code can reuse it.

**Recall · 2 minutes** In Lesson 032, why does `csv.reader` keep `Bay, East` in one field when `line.split(",")` breaks it apart?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: check a delivery from Terminal

A clerk wants to check one delivery without editing any code: type the branch and the count when launching the program, and get an answer. Recall Lesson 031: why should a program wait until its `main` function runs before it reads anything from the user?

Because importing the file must stay quiet. A program that read its inputs at the top level would do so even when another file only wanted one of its functions. Today you'll define a command-line interface, predict how its text becomes a number, and test a command without reopening Terminal.

## 1 · Describe the inputs

A **command-line interface** lets the caller supply values when launching a program, as in `python3 delivery.py "Bay East" 2 --minimum 2`. The standard library module `argparse` turns the words after the script name into named attributes.

- A **positional** argument gets its meaning from its place: the first word is the branch, the second is the count.
- An **option** begins with a flag such as `--minimum`. It can usually be left out, and then it takes a default.

Let the parser handle the input rules. Keep the calculation in its own function, so another program can call it without supplying command-line words.

**Predict.**

```quiz
In `python3 delivery.py Hill 3 --minimum 4`, which word is an option's flag?
- `Hill`
* `--minimum`
- `3`
```

```quiz
How does a positional argument get its meaning?
- From a flag in front of it
- From its type
* From its place among the words after the script name
```

## 2 · Rehearse a command

```python
import argparse
def qualifies(count, minimum):
    return count >= minimum
def main(argv):
    parser = argparse.ArgumentParser(description="Check one delivery")
    parser.add_argument("branch")
    parser.add_argument("count", type=int)
    parser.add_argument("--minimum", type=int, default=3)
    args = parser.parse_args(argv)
    if args.count < 0 or args.minimum < 0:
        parser.error("counts must be nonnegative")
    print(args.branch, qualifies(args.count, args.minimum))
if __name__ == "__main__":
    main(["Bay East", "2"])
    main(["Hill", "3", "--minimum", "3"])
```

The first call leaves out `--minimum`, so it uses the default, 3. Expect `Bay East False`, then `Hill True`. Each list of strings stands for the words after the script name. A space inside one string stays part of **one** argument, which is how `Bay East` arrives as a single branch.

`type=int` converts the count's text to a number. It would accept `-2` as well, so the program checks that rule itself and reports a break with `parser.error`, which prints a usage message and stops the run.

**Predict.**

```quiz
What would `main(["Lake", "5", "--minimum", "6"])` print?
* `Lake False`
- `Lake True`
- `Lake 5 6`
```

```quiz
What type does `args.count` have after parsing?
- `str`, as it was typed
* `int`, because of `type=int`
- `float`
```

## 3 · Switch to real arguments

Save the code as `delivery.py`. Replace both calls inside the guard with one indented line, `main(None)`. Passing `None` to `parse_args` makes it read the program's **actual** arguments.

Try `python3 delivery.py --help` first: `argparse` writes the usage message for you, from your `add_argument` lines. Then try `python3 delivery.py "Bay East" 2 --minimum 2`. The quotes keep the branch together in the shell, just as one string did in the list. What changed at the threshold?

**Predict.**

```quiz
What does `python3 delivery.py "Bay East" 2 --minimum 2` print?
- `Bay East False`
- An error, because the branch has a space in it
* `Bay East True`, because 2 meets a minimum of 2
```

```quiz
Without the quotes, `python3 delivery.py Bay East 2` gives the parser three words. What happens?
* `East` lands in the count's place
- It prints `Bay East False`
- The parser joins `Bay` and `East` for you
? The conversion fails and the run stops.
```

## 4 · Worked example: what the parser makes

Here is the parser on its own, given three lists of words. The middle list puts the option **first**. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: what the parser makes from each list of words
import argparse

parser = argparse.ArgumentParser(description="Check one delivery")
parser.add_argument("branch")
parser.add_argument("count", type=int)
parser.add_argument("--minimum", type=int, default=3)

for words in [["Bay East", "2"], ["--minimum", "1", "Oak", "4"], ["Lake", "-2"]]:
    args = parser.parse_args(words)
    print(args.branch, args.count, args.minimum, type(args.count))
```

```output
Bay East 2 3 <class 'int'>
Oak 4 1 <class 'int'>
Lake -2 3 <class 'int'>
```

Every count arrives as an `int`, because `type=int` converted the text. The option can come before the positional words: the parser matches it by its flag, not by its place. And `-2` passes the conversion, because it's a perfectly good integer, so only the program's own rule, in `main`, can reject it.

Now add `["Pine", "many"]` as a fourth list, predict what happens, then run it. Which lines still print, and where does the error message come from?

## 5 · Command lines on one card

**Predict.**

```quiz
Which run reaches the program's own nonnegative rule: `delivery.py Hill many` or `delivery.py Hill -2`?
- `Hill many`
* `Hill -2`
- Both of them
? It converts to an `int`, then breaks the rule.
```

| Piece | Code | Meaning |
|---|---|---|
| positional | `parser.add_argument("branch")` | its meaning comes from its place |
| converted | `parser.add_argument("count", type=int)` | text becomes an `int`, or the run stops with a usage error |
| option | `parser.add_argument("--minimum", type=int, default=3)` | named by its flag; uses the default when left out |
| rehearse | `main(["Hill", "3"])` | a list of strings stands in for the real words |
| real run | `main(None)` inside the guard | reads the program's actual arguments |
| your own rule | `parser.error("counts must be nonnegative")` | reports a broken rule and stops the run |

The rule for the day: **let the parser turn words into typed values, check your own rules after parsing, and keep the calculation in a plain function.**

**Independent practice** Run `delivery.py` with the counts `many` and `-2` in separate runs, and read each error message. Then add an optional `--unit` with `choices=["books", "kits"]` and a default of `"books"`, and display the chosen unit. Test both allowed values and one typo.

## 6 · Exit ticket

In two or three sentences: **Write a list of argument strings that represents a branch with a space, a count of zero and a minimum of zero. Predict the result, and explain why importing the file should never parse those arguments.** Save your answer to `submissions/lesson_033_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **ArgumentParser.parse_args** in the `argparse` documentation at [docs.python.org/3/library/argparse.html](https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.parse_args). Read the start of that section and its examples; the rest of the page is reference to come back to. Pairs with Sections 2 and 3.

**Coming up:** HW-014 is due **{date:homework-HW-014}, 11:59 p.m. CT**; its `main` uses `argparse` like today's. The Pack 11 lab, a branch delivery report built from a CSV file and command-line options, and the Pack 11 quiz are on **{date:lab-Week-11}**. Pack 12 starts on {date:class-L034} with [Lesson 034: type hints and validation](../week_12/class_034.html).

Python Standard Library · ArgumentParser.parse_args | https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser.parse_args
