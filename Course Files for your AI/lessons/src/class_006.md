---
format: deep
recall-answer: The left side. `and` checks left to right and stops at the first `False`, so in `text.isdigit() and int(text) > 0`, Python never calls `int()` on text that isn't digits.
recall-check: ["left|first"]
prereq: Lesson 005 (comparisons, `and` / `or` / `not`) and Lessons 001 and 002 (`input()`, `int()`, `str()`).
---
**What you'll be able to do after this lesson**

- Explain why `int(user_text)` can crash, and what the error means.
- Check text before turning it into a number.
- Write a **retry loop** that keeps asking until the answer is valid.
- Explain how a `while` loop can run forever, and how to stop it.
- Put it together: a small program that asks two questions and checks both answers.

**Recall · 2 minutes** In an `and` condition, which side should hold the safety check?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 1 · The crash: `int()` on bad text

`input()` always gives back a string (Lesson 001). `int()` turns a string of digits into a number, but it crashes if the text isn't a whole number:

```python
>>> int("42")
42
>>> int("hello")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: 'hello'
```

Read the last line (Lesson 002). `ValueError` means the type was right (a string) but the value made no sense for the job. "Invalid literal for int()" is Python's way of saying "that text isn't a whole number". (`<stdin>` means "what you typed at the prompt".)

People mistype all the time, so a good program doesn't hope for the best. It **checks before it converts**. Checking input like this is called **validation**.

**Predict.**

```quiz
`int("7")`
* `7`
- `ValueError`
```

```quiz
`int("7.5")`
- `7.5`
* `ValueError`
? 7.5 isn't a whole number, so `int()` refuses the text.
```

```quiz
`int("  7 ")` (spaces around the digit)
* `7`
- `ValueError`
? `int()` ignores spaces at the start and end of the text.
```

## 2 · Check before you convert

Strings come with built-in actions called **methods**. You use one by writing a dot after the string, then its name and brackets. The method `.isdigit()` answers `True` if every character is a digit:

```python
text = "42"
if text.isdigit():
    n = int(text)
    print("You entered", n)
else:
    print("That is not a whole number.")
```

That's the same `if` / `else` from Lesson 004. The condition is just a method that gives `True` or `False`. One limit: `.isdigit()` says `False` for negative numbers and decimals, because `-` and `.` aren't digits. That's fine for today.

**Predict.**

```quiz
`"123".isdigit()`
- False
* True
```

```quiz
`"-12".isdigit()`
* False
- True
? The minus sign isn't a digit.
```

```quiz
`"12a".isdigit()`
- True
* False
```

## 3 · The retry loop: ask until it's right

Checking once still lets the user get it wrong once. A friendlier program asks again. For that you need a **loop**: code that repeats. The `while` loop repeats its block **as long as** its condition is `True`:

```python
while <condition>:
    <do the body>
```

(Lines in `< >` are placeholders, not real code.) Python checks the condition. If it's `True`, it runs the indented block (the **body**), then goes back and checks again. When the condition is `False`, it moves on to the line after the loop.

To "ask until valid", loop **while the answer is not valid**:

```python
text = input("Enter a whole number: ")
while not text.isdigit():
    print("That is not a whole number. Try again.")
    text = input("Enter a whole number: ")
n = int(text)
print("You entered", n)
```

Trace it. Bad answer: the condition is `True`, so Python complains and asks again. Another bad answer: same again. Good answer: the condition is `False`, the loop ends, and `int()` is now safe. **Ask, check, repeat until good, then use it.** You'll use this pattern all course long. (You'll study `while` loops in depth in Lesson 007.)

**Trace it by hand first.** Write down each value of `text` and whether the body runs.

```quiz
The user types `abc`, then `10`. How many times does the loop body run?
* 1 time
- 2 times
- Forever
? `abc` fails the check once, then `10` passes, so the body runs once.
```

```quiz
The user types `10` on the first try. How many times does the body run?
- 1 time
* 0 times
- Forever
```

## 4 · Ranges: checking "between"

"A valid age" means at least 0 **and** at most 120. You can write that with `and` (Lesson 005), or with a chained comparison, which reads like math:

```python
age = int(input("How old are you? "))
while not (0 <= age <= 120):
    print("That age is not possible. Try again.")
    age = int(input("How old are you? "))
print("Got it, you are", age, "years old.")
```

(This one still crashes if someone types letters. Section 6 fixes that by checking both things.)

**Predict.**

```quiz
`0 <= 150 <= 120`
* False
- True
```

```quiz
`0 <= 30 <= 120`
- False
* True
```

## 5 · The infinite loop

A `while` loop runs forever if its condition never becomes `False`. That's called an **infinite loop**:

```python
while True:
    print("still running...")
```

Nothing inside the body changes the condition, so it never stops. **To stop a runaway program, press the Stop button** (in a terminal window, press `Ctrl+C`). Every loop you write needs a way out: some line inside the body that will eventually make the condition `False`. When you write a loop, ask yourself: *"What makes this stop?"*

**Spot the bug.**

```quiz
`x = 0`, then `while x < 5:` with a body that adds 1 to `x` and prints it. What happens?
* It stops after 5 passes
- It runs forever
```

```quiz
`x = 0`, then `while x < 5:` with a body that only prints `x`. What happens?
- It stops after 5 passes
* It runs forever
? Nothing changes `x`, so `x < 5` stays True forever.
```

## 6 · Put it together: a two-question program

Write a program that:

- asks for a whole number from 1 to 10, and asks again until it gets one;
- asks for a name, and asks again if it's left blank;
- prints a greeting: `Hello, <name>! You picked <number>.`

Here is a worked answer. For the example output, the user typed `x`, then `6`, then pressed Enter with no name, then typed `Ava`. (The example output leaves out the questions and the typed answers.)

```runbox
# Worked example
text = input("Pick a number 1-10: ")
while not (text.isdigit() and 1 <= int(text) <= 10):
    print("That is not a number 1-10. Try again.")
    text = input("Pick a number 1-10: ")
n = int(text)

name = input("What is your name? ")
while name == "":
    print("A name cannot be empty. Try again.")
    name = input("What is your name? ")

print("Hello, " + name + "! You picked " + str(n) + ".")
```

```output
That is not a number 1-10. Try again.
A name cannot be empty. Try again.
Hello, Ava! You picked 6.
```

Look at the first condition: `text.isdigit() and 1 <= int(text) <= 10`. The safety check is on the left, so `int()` only runs on digits (short-circuiting, Lesson 005). `""` is the **empty string**: text with nothing in it, which is what you get when someone just presses Enter.

**Independent practice** Write a new retry loop that accepts only whole numbers from 3 to 8. Trace it with these answers in order: nothing (just Enter), `9`, then `3`. How many times does it complain?

## 7 · Exit ticket

In two or three sentences: **What is the "ask, check, repeat" pattern, and why does every `while` loop need a way to make its condition `False`?** Save your answer to `submissions/lesson_006_exit.txt`.

## 8 · Pack 1 wrap-up

In this pack you went from "the computer does exactly what I say" to "the computer decides, using my rules":

- Lesson 004: `if` / `elif` / `else` picks what runs.
- Lesson 005: comparisons, `and` / `or` / `not`, short-circuiting and `in`.
- Lesson 006: `input()` + `int()` + `while`: ask, check, repeat.

**Reading** (free, official, about 5 minutes): from the Python tutorial, the `while` example in **3.2 First Steps Towards Programming** at [docs.python.org/3/tutorial/introduction.html](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming).

**Coming up:** HW-003 is due **{date:homework-HW-003}, 11:59 p.m. CT**. On {date:lab-Week-2}, do the Week 2 lab, then take the Week 2 quiz. On {date:class-L007}, Pack 3 starts with [Lesson 007: while loops and lists](../week_03/class_007.html).

Python Tutorial · First Steps Towards Programming | https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming
