---
format: deep
recall-answer: They get joined, not added: `"2" + "3"` gives `"23"`. Python treats quoted digits as text. Turn them into numbers with `int()` first if you want `5`.
recall-check: ["23|join|glue|text|string"]
prereq: Lesson 001 (`print()`, strings and whole numbers).
---
**What you'll be able to do after this lesson**

- Name the five kinds of values you'll use every day (`int`, `float`, `str`, `bool` and `None`) and tell them apart.
- Use `type()` to ask Python what kind of value something is.
- Use every math symbol Python has, including `//`, `%` and `**`.
- Read an error message and find the exact line that went wrong.
- Explain, in one sentence each, the four errors beginners see most.

**Recall · 2 minutes** What happens when you add two strings of digits, like `"2" + "3"`?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · How to read today's examples

Some examples start with `>>>`. That is Python's **interactive prompt**: you type one line after `>>>` and Python shows its answer on the next line. Lines with `>>>` are what *you* type. Lines without it are what *Python* answers. A `#` starts a **comment**: a note for people, which Python skips.

## 1 · Five kinds of values

Every value in Python has a **type**. The type tells Python what the value is and what it can do with it. For example, Python can add two numbers, but it can't do math on a word. These five types come up all the time:

| Type | Examples | What it is |
|---|---|---|
| `int` | `42`, `-7`, `0` | An **integer**: a whole number, with no decimal point. It can be as big as you like. |
| `float` | `3.14`, `-0.5`, `1e6` | A **float**: a number with a decimal point. (`1e6` is short for 1,000,000.) Python stores it as a very close guess, not always exactly. |
| `str` | `"hello"`, `"42"` | A **string**: text, written inside quotes. You met these in Lesson 001. |
| `bool` | `True`, `False` | A **Boolean**: a yes-or-no value. There are only two, and they start with a capital letter. |
| `NoneType` | `None` | The "nothing here" value. There is only one: `None`. |

To ask Python what type a value is, use `type()`:

```python
>>> type(42)
<class 'int'>
>>> type(3.14)
<class 'float'>
>>> type("3.14")
<class 'str'>
>>> type(True)
<class 'bool'>
>>> type(None)
<class 'NoneType'>
```

Python answers with `<class '...'>`. For now, read **class** as "type". The word inside the quotes is the part that matters.

**Predict, then check.**

```quiz
What does `type("3.14")` say?
* a str
- a float
? The quotes make it text.
```

```quiz
What does `type(True)` say?
- an int
* a bool
```

## 2 · Whole numbers and decimals

Some math quietly turns a whole number into a decimal:

```python
>>> type(10 / 3)      # float  → 3.3333333333333335
>>> type(10 // 3)     # int    → 3   (floor division)
>>> 0.1 + 0.2
0.30000000000000004   # not 0.3 — floats are approximations
```

Two rules to remember:

- A single slash `/` always gives a float, even when the answer is whole: `6 / 2` gives `3.0`.
- Floats are stored as very close guesses, so `0.1 + 0.2` comes out a tiny bit off. Don't use `==` to check whether two decimals are equal. (Lesson 003 explains `==`.)

Each comment shows the type Python reports, then the number the math gives. The second comment says **floor division**. That's the double slash `//`: divide, then drop everything after the decimal point (it rounds down).

**Predict.**

```quiz
What does `print(6 / 2)` show?
* `3.0`
- `3`
? `/` always gives a float.
```

```quiz
Is `0.1 + 0.2 == 0.3` True or False?
- True
* False
```

## 3 · Every math symbol

| Symbol | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `2 + 3` | `5` |
| `-` | subtract | `2 - 3` | `-1` |
| `*` | multiply | `2 * 3` | `6` |
| `/` | divide (always gives a float) | `7 / 2` | `3.5` |
| `//` | divide and drop the decimal part | `7 // 2` | `3` |
| `%` | the **remainder** (what's left over) | `7 % 2` | `1` |
| `**` | to the power of | `2 ** 10` | `1024` |

**Which part goes first?** This is called the **order of operations**. Like in school math, Python doesn't just go left to right. It does `**` first, then `*`, `/`, `//` and `%`, then `+` and `-` last. Anything in brackets `( )` goes before all of these. When you aren't sure, add brackets. They cost nothing and make your meaning clear.

**Predict each one.**

```quiz
What does `7 // 2` give?
* `3`
- `3.5`
```

```quiz
What does `8 % 3` give?
- `2.66…`
* `2`
? 8 is two 3s with 2 left over.
```

```quiz
What does `2 + 3 * 4` give?
* `14`
- `20`
? The multiplying happens first.
```

```quiz
What does `2 + 3 ** 2` give?
- `25`
* `11`
```

```quiz
`10 % 2` is `0`. What does that tell you about 10?
* It's even
- It's odd
? It divides by 2 with nothing left over.
```

**Try it.** Write down what you think each line prints. Then press **Show example output** and compare.

```runbox
print(7 // 2)
print(7 % 2)
print(2 + 3 * 4)
print(2 + 3 ** 2)
print(10 / 4)
print(10 // 4)
print(10 % 4)
```

```output
3
1
14
11
2.5
2
2
```

## 4 · Your first error messages

When Python can't run a line, it stops and prints an **error message**. That isn't a failure. It's Python telling you exactly what went wrong and where. You'll see these every day, so it's worth learning to read them.

```python
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    total = price + tax
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

The whole message is called a **traceback**. Read it from the **bottom up**:

- The **last line** says what went wrong. `TypeError` means you used two types that don't go together. Here, `+` got an `int` and a `str`. (An **operand** is a value on either side of a symbol like `+`.)
- The line above it shows the code that failed: `total = price + tax`.
- The line above that says where: **line 3** of `program.py`. (`<module>` just means "the main part of the file". You can ignore it.)

Fix the cause, not just the line. Here, `tax` is text when it should be a number.

| Error | What it means | Usual fix |
|---|---|---|
| `TypeError` | The values are the wrong types for that action | Convert with `int()` or `str()` |
| `ValueError` | The type is right but the value makes no sense. `int("abc")` fails because `abc` isn't digits | Check the input first (Lesson 006) |
| `NameError` | You used a name that was never given a value, or you misspelled it | Check the spelling. Give it a value first |
| `ZeroDivisionError` | You divided by zero | Check the number isn't 0 before dividing (Lesson 004) |

**Predict the error.**

```quiz
What error does `int("abc")` cause?
- `TypeError`
* `ValueError`
```

```quiz
What error does `print(x1)` cause, if `x1` was never given a value?
* `NameError`
- `TypeError`
```

```quiz
What error does `10 / 0` cause?
- `ValueError`
* `ZeroDivisionError`
```

**Independent practice** A class of 23 students splits into teams of 5. Write one line that prints how many full teams there are, and one line that prints how many students are left over. Which symbol did you use for each, and why?

## 5 · Exit ticket

In two or three sentences: **A classmate writes `total = price + tax` with `price = 5` and `tax = "0.08"`, and gets a `TypeError`. Explain what happened and write the fixed line.** Save your answer to `submissions/lesson_002_exit.txt`.

## 6 · Before next class

**Reading** (free, official, about 15 minutes): from the Python tutorial, **3.1.1 Numbers** and **3.1.2 Text** at [docs.python.org/3/tutorial/introduction.html](https://docs.python.org/3/tutorial/introduction.html#numbers). It covers everything above.

**Coming up:** On {date:class-L003}, continue with [Lesson 003: variables and assignment](class_003.html). After that lesson, allow 30 minutes for HW-002, due **{date:homework-HW-002}, 11:59 p.m. CT**.

Python Tutorial · Numbers | https://docs.python.org/3/tutorial/introduction.html#numbers
