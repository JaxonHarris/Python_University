---
format: deep
recall-answer: It treats it as text (a string), not a number. `"2" + "3"` glues the characters together into `"23"` instead of adding them to make 5.
recall-check: ["text|string|23"]
prereq: Lesson 000 (running a program, comments and reading an error).
---
**What you'll be able to do after this lesson**

- Say what a **string** and an **integer** are, and why Python treats them differently.
- Use `print()` to show text and numbers.
- Turn text into a number with `int()`, and a number into text with `str()`.
- Write a small program that asks the user for two numbers and adds them.

**Recall · 2 minutes** If you put quote marks around a number, like `"42"`, what do you think Python treats it as?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 1 · Strings: text in quotes

A **string** is a piece of text written inside quote marks. Single quotes and double quotes both work, as long as the opening and closing marks match:

```python
"hello"
'hello'
"hello world"   # a space is just another character
```

A whole number with no quotes, like `42`, is an **integer**. Here's the key idea of this lesson: `"42"` (with quotes) is a string, two characters of text. `42` (no quotes) is a number. They look alike on screen, but Python treats them very differently.

**Try it.** Predict all three lines, then check:

```runbox
print("hello")
print(42)
print("42")
```

```output
hello
42
42
```

`print()` doesn't show quote marks, so the string `"42"` and the number `42` look the same in the output. The difference shows up when you do math with them.

```quiz
What does `print("2 + 2")` show?
* `2 + 2`, the text exactly as written
- `4`
? It's in quotes, so it's just text. Python doesn't do the math.
```

```quiz
What does `print(2 + 2)` show?
- `2 + 2`
* `4`
? No quotes, so Python works out the math first and prints the answer.
```

## 2 · Why `"4" + "2"` isn't 6

With numbers, `+` adds. With strings, `+` glues the text together end to end. Gluing strings is called **concatenation**.

```python
"4" + "2"     # gives '42'  (text glued together)
4 + 2         # gives 6     (numbers added)
```

```quiz
What does `print("4" + "2")` show?
- `6`
* `42`
? Both are strings, so `+` glues them: "4" then "2".
```

## 3 · Converting between text and numbers

Two built-in tools convert values. (Python calls tools like these **functions**: you write the name, then the value in brackets.)

- `int(...)` turns a string of digits into an integer. `int` is short for integer.
- `str(...)` turns a number into a string. `str` is short for string.

```python
int("4") + int("2")   # 6
str(4) + str(2)       # '42'
str(4 + 2)            # '6'  (add first, then convert)
```

**Guided practice.** This program prints `42`, but we want the number `6`. Predict what it prints now, check, and then change the last line so it prints `6`. (Hint: convert both values with `int()` before adding.)

```runbox
a = "4"
b = "2"
print(a + b)   # fix me: I want the number 6
```

```output
42
```

```quiz
What does `str(4 + 2)` give?
- `'42'`
* `'6'`
? Python adds 4 + 2 first, then turns the answer 6 into text.
```

`a = "4"` makes a **variable**: the name `a` now points to the string `"4"`. Lesson 003 covers variables in detail.

```quiz
Which line prints the number 6?
- `print(a + b)`
- `print(str(a) + str(b))`
* `print(int(a) + int(b))`
? `int()` turns each string into a number, so `+` adds instead of gluing.
```

## 4 · Your first real program: asking the user

`input("...")` shows a question, waits for the user to type an answer, and gives back what they typed. In the dashboard, a box pops up for you to type into.

**One thing to know:** `input()` **always** gives back a string, even if the user types digits.

This program asks for two whole numbers and is supposed to add them. It has a bug. For the example output, the user typed `4` and then `2`. (The example output shows only what the program prints.)

```runbox
first = input("First whole number: ")
second = input("Second whole number: ")
# TODO: turn both into integers, add them, and print the total.
print(first + second)
```

```output
42
```

It printed `42` instead of `6`. Why? `first` and `second` are strings, so `+` glued them. Fix the last line using what you learned in Section 3, then run it again with `4` and `2`.

```quiz
The user types `10` and `5`. What does the buggy program print?
- `15`
* `105`
? Both answers are strings, so `+` glues "10" and "5" together.
```

**Independent practice** Fix the program above so it prints the real total. Then test it with two other numbers, including one test where one of the numbers is `0`. Predict each answer before you run it.

## 5 · Exit ticket

In one or two sentences: **Why does `"4" + "2"` give `"42"`, but `int("4") + int("2")` give `6`?** Save your answer to `submissions/lesson_001_exit.txt`.

## 6 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **3.1.1 Numbers** and **3.1.2 Text** at [docs.python.org/3/tutorial/introduction.html](https://docs.python.org/3/tutorial/introduction.html#text). Lines starting with `>>>` are explained in Lesson 002; for now, read `>>>` as "type this".

**Homework (graded):** HW-001. Write a program that asks for a person's name and age (as a whole number), then prints `Hello, NAME. In 5 years you will be AGE+5.` with the real name and the real age plus 5.

**Coming up:** On {date:class-L002}, continue with [Lesson 002: types, math and your first error messages](../week_01/class_002.html).

Python Tutorial · Text | https://docs.python.org/3/tutorial/introduction.html#text
