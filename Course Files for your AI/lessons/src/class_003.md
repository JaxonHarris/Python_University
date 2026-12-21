---
format: deep
recall-answer: Always a string (`str`), even when the user types digits. `input()` hands back text. Use `int()` to turn that text into a whole number.
recall-check: ["str|string|text"]
prereq: Lesson 001 (`print()`, strings and whole numbers) and Lesson 002 (types, math and your first error messages).
---
**What you'll be able to do after this lesson**

- Say what a **variable** is in one sentence: a name that points to a value.
- Pick names Python accepts, and know why `2x`, `my-var` and `class` don't work.
- Tell `=` (store a value under a name) apart from `==` (ask "are these equal?").
- Swap the values of two variables without losing one.
- Trace a short program by hand: after each line, write down what each name points to.

**Recall · 2 minutes** When someone types into `input()`, what type of value does Python give you back?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Two words you'll see today

A **value** is one piece of data, such as `42`, `3.5` or `"hi"`. A **variable** is a name you give a value so you can use it again later. You make one with `=`:

`price = 5` means "from now on, the name `price` points to the value `5`." Python reads the right side first, works out its value, and then sticks the name on that value.

Some examples below start with `>>>`. That is Python's **interactive prompt**: you type a line after `>>>` and Python shows the result on the next line. Lines with `>>>` show what *you* type. Lines without it show what *Python* answers. A `#` starts a **comment**: a note for people, which Python skips.

## 1 · A variable is a name that points to a value

Many people picture a variable as a box with a value inside. Python works a little differently, and the difference matters later in the course. In Python, the value lives in the computer's memory on its own. The variable is a **name tag** with an arrow pointing to that value. Two tags can point to the same value, and moving one tag never moves the other.

```python
>>> x = 41
>>> x = x + 1        # x now points to a new object: 42
>>> y = x            # y and x point to the same object
>>> x = 100          # x moves on; y is untouched
>>> x, y
(100, 42)
```

Read it line by line. (The comments say **object**. In Python an object is just a value stored in memory, so read "object" as "value" for now.)

- `x = 41`: the tag `x` points to `41`.
- `x = x + 1`: Python works out the right side first (`41 + 1` is `42`), then moves the tag `x` to `42`.
- `y = x`: the tag `y` points to whatever `x` points to right now, which is `42`.
- `x = 100`: the tag `x` moves to `100`. Nothing tells `y` to move, so `y` still points to `42`.
- `x, y` asks Python for both values. It shows them in round brackets: `(100, 42)`.

Pointing a name at a new value is called **reassigning** it. Reassigning one name never changes another name. Numbers and strings can't be changed in place anyway, so `x = 100` makes the tag point somewhere new instead of editing the old value. (In Pack 3 you'll meet **lists**, which *can* be changed in place. That's when the tag picture really pays off.)

**Predict, then check.**

```quiz
After `a = 5`, then `b = a`, then `a = 9`, what is `b`?
* 5, because `b` still points to the old value
- 9, because `b` changed along with `a`
```

```quiz
After `s = "hi"`, then `s = s + "!"`, what does `s` point to?
- The old `"hi"` string, now made longer
* `"hi!"`, a brand-new string
```

## 2 · Names Python accepts

A variable name must:

- start with a letter or an underscore (`_`),
- use only letters, digits and underscores after that (no spaces, no dashes),
- not be a **keyword**. A keyword is a word Python saves for its own use, such as `if`, `for`, `class` and `import`.

Capital letters count. `Name` and `name` are two different names.

| Name | OK? | Why |
|---|---|---|
| `total_price` | Yes | Letters and an underscore |
| `total2` | Yes | Digits are fine, just not at the start |
| `_hidden` | Yes | May start with an underscore |
| `2x` | No | Starts with a digit, so Python thinks it's a number |
| `my-var` | No | `-` means minus, so Python reads "my minus var" |
| `class` | No | A keyword. Use `kind` instead |
| `True` | No | Python already uses it for the yes/no value `True` |

**Style tip:** Python programmers write names in lowercase with underscores between words: `total_price`, `max_tries`. The official style guide (called PEP 8) asks for this, and it makes code easier to read.

**Predict which names are allowed.**

```quiz
`_count`
* Allowed
- Not allowed
```

```quiz
`7lives`
- Allowed
* Not allowed
? It starts with a digit.
```

```quiz
`Name` and `name`
* Two different names
- The same name (Python ignores capital letters)
```

## 3 · `=` stores, `==` asks

These two look alike but do very different jobs.

| Symbol | Job | Example |
|---|---|---|
| `=` | **Assignment**: point a name at a value. It gives back no answer. | `x = 5` |
| `==` | **Comparison**: ask "are these equal?" The answer is `True` or `False`. | `x == 5` gives `True` |

```python
>>> x = 5          # assignment (no output)
>>> x == 5         # comparison → True
>>> x = 5 == 5     # legal, and a trap: this binds x to the result of the comparison
>>> x
True
```

The third line is a trap. Python works out the right side first: `5 == 5` is `True`. Then `=` points `x` at that answer. So `x` ends up as `True`, not `5`. ("Binds" in the comment means the same thing as "points the name at".)

In Lesson 004, `==` will start making decisions in your programs. Today, just learn to spot the difference at a glance: one `=` stores, two `==` ask.

**Predict.**

```quiz
After `x = 5 == 5`, what is `x`?
- `5`
* `True`
```

```quiz
Is `0.1 + 0.2 == 0.3` True or False? (Think back to Lesson 002.)
* False
- True
? Decimal numbers are stored with tiny rounding errors.
```

## 4 · Swapping two variables

Say `a` points to `1` and `b` points to `2`, and you want to swap them. Python has a short way to do it:

```python
>>> a = 1
>>> b = 2
>>> a, b = b, a     # Python builds the right side first, then binds both names
>>> a, b
(2, 1)
```

Python works out the *whole* right side first. At that moment it holds both old values, `2` and `1`. Only then does it point `a` at the first and `b` at the second. Nothing gets lost. The same trick rotates three values: `a, b, c = c, a, b`.

**Trace by hand, then check.**

```quiz
Start with `a = 1` and `b = 2`, then run `a, b = b, a`. What are `a` and `b` now?
- `a` is 1 and `b` is 1 (one value got lost)
* `a` is 2 and `b` is 1
```

```quiz
Start with `a = 1`, `b = 2` and `c = 3`, then run `a, b, c = c, a, b`. What are they now?
* `a` is 3, `b` is 1, `c` is 2
- They don't change
```

**Try it.** Write down what you think each `print` line shows. Then press **Show example output** and compare.

```runbox
x = 10
y = x
x = 20
print(x, y)
a, b = 1, 2
a, b = b, a
print(a, b)
n = 7
n, m = m, n   # careful: what happens here?
print(n, m)
```

```output
20 10
2 1
NameError: name 'm' is not defined
```

Look at the last part. The name `m` was never given a value, so Python stops with an **error message**. Lesson 002 showed you which error that is. Did you predict it?

## 5 · Tracing: what each name points to

**Tracing** means running a program in your head, one line at a time, and writing down every name's value as you go. It's the most useful skill in this course. Make a small table with a column for `a` and a column for `b`, and add a row after each line:

| After line | `a` | `b` |
|---|---|---|
| `a = 3` | 3 | (none yet) |
| `b = 5` | 3 | 5 |
| ... | ? | ? |

Finish the table for this program, then check:

```runbox
a = 3
b = 5
a, b = b, a
a = a * 2
b = a
print(a, b)
```

```output
10 10
```

**Independent practice** Rotate three names. Start with `a = 1`, `b = 2`, `c = 3` and make `a` end up with `c`'s value, `b` with `a`'s, and `c` with `b`'s, using one line. Trace it in a table before you run it. Pick starting values that are all different, so you'd notice if one got lost.

## 6 · Exit ticket

In two or three sentences: **A classmate says "a variable is a box. `x = 5` puts 5 in the box." What does that picture miss, and what does the name `x` really do?** Save your answer to `submissions/lesson_003_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **3.2 First Steps Towards Programming** at [docs.python.org/3/tutorial/introduction.html](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming). Skip the part about `while`; you'll meet it in Lesson 006.

**Coming up:** HW-002 is due **{date:homework-HW-002}, 11:59 p.m. CT**. On {date:lab-Week-1}, do the Week 1 lab (60–90 minutes, open-book), then take the Week 1 quiz (30 minutes, timed, closed-book). On {date:class-L004}, continue with [Lesson 004: decisions with `if`](../week_02/class_004.html).

Python Tutorial · First Steps Towards Programming | https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming
