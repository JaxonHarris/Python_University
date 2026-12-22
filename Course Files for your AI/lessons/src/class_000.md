---
format: deep
recall-answer: A program is a list of instructions the computer follows in order. A Python program is a plain text file of those instructions, saved with a name ending in `.py`.
recall-check: ["instruction|step|command"]
prereq: none. You know how to use a computer; this lesson shows you how to write and run Python in this course.
---
**What you'll be able to do after this lesson**

- Run a Python program in the course dashboard and read what it prints.
- Change one line, run it again, and see the result change.
- Read a simple error message and use it to fix a typo.
- Write a **comment**: a note in your code that Python skips.
- Explain the habit this whole course is built on: **predict, run, compare**.

**Recall · 2 minutes** In your own words, what is a computer program?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 1 · How this course runs Python

Python is a programming language: a way to write instructions a computer can follow. Normally you'd install Python and type commands in a terminal window. In this course you don't need to. **The course dashboard runs Python for you**, right inside Chrome, even offline.

You'll see code in two kinds of boxes:

- **Dark boxes** like the one below are examples to read. You don't run them.
- **Code boxes with buttons** under them can be run. You can run the code, change it and run it again. Homework and labs open in an editor with the same buttons.

Here's your first program. Each `print(...)` line shows the text inside the brackets on the screen:

```python
print("Hello!")
print("I am learning Python.")
```

When this runs, the screen shows the two lines of text without the quotes. Whatever a program shows on the screen is called its **output**.

**Predict.**

```quiz
How many lines of output does that program show?
- 1
* 2
- 4
? Each `print(...)` line shows one line of output.
```

```quiz
Does the output include the quote marks?
- Yes: `"Hello!"`
* No: `Hello!`
? The quotes tell Python where the text starts and ends. They aren't part of it.
```

## 2 · The habit: predict, run, compare

Every example in this course follows the same three steps:

- **Predict:** before you run anything, write down what you think the output will be.
- **Run:** press the button and read the output.
- **Compare:** if the output surprised you, find out why. That's where the learning happens.

Predicting feels slow at first. Do it anyway. It's the fastest way to learn how Python really thinks.

Try it now. Predict the three lines, then run the program (or press **Show example output**):

```runbox
name = "Ada"
print("Hello from Python, " + name + "!")
print("This is my first program.")
print("Goodbye, " + name + ".")
```

```output
Hello from Python, Ada!
This is my first program.
Goodbye, Ada.
```

The first line, `name = "Ada"`, makes a **variable**: a name (`name`) that points to a value (`"Ada"`). After that, wherever the program says `name`, Python uses `"Ada"`. The `+` glues pieces of text together. You'll learn both properly in Lessons 001 to 003.

**Now change it.** Replace `Ada` with your own name, keep the quotes, and run it again. One edit changed two lines of output. **Edit, run, read** is the loop you'll repeat thousands of times.

```quiz
You change the first line to `name = "Sam"`. What does the last line print?
- `Goodbye, Ada.`
* `Goodbye, Sam.`
- `Goodbye, name.`
? `name` now points to `"Sam"`, so every line that uses `name` changes.
```

## 3 · Comments: notes Python skips

A `#` starts a **comment**. Python ignores everything from `#` to the end of that line. Comments are notes for people, including future you:

```python
# This line is a comment. Python skips it.
print("Only this line shows up.")   # a comment can sit after code too
```

```quiz
How many lines of output does the comment example show?
* 1
- 2
- 3
? Comments never run, so only the one `print` shows anything.
```

## 4 · Reading an error message

Sooner or later, every program you write will stop with an **error message**. That's normal, and it's useful: Python tells you what went wrong and on which line. Here's a program with a deliberate typo on line 2:

```python
city = "Lisbon"
print(ctiy)
```

Python stops on line 2 and shows something like this:

```python
Traceback (most recent call last):
  File "practice.py", line 2, in <module>
    print(ctiy)
NameError: name 'ctiy' is not defined
```

Read it **from the bottom up**. The last line says what went wrong: `NameError` means Python found a name it doesn't know. `ctiy` is a misspelling of `city`. The lines above say **where**: line 2. Fix the spelling and the program works. (Lesson 002 covers error messages properly.)

```quiz
Which part of an error message should you read first?
- The first line
* The last line
- None of it, just guess
? The last line names the error. The lines above it show where it happened.
```

```quiz
Python says `NameError: name 'totl' is not defined`. What's the most likely fix?
- Delete the line
* Check the spelling of `totl` against the name you made earlier
- Restart the computer
? A NameError almost always means a typo, or a name used before it was given a value.
```

**Independent practice** In the program below, change `city` to the city you live in, run it, and check the output. Then break it on purpose: misspell `city` in one of the `print` lines, run it, and read the error from the bottom up. Fix it and run it once more.

```runbox
city = "New Orleans"
population = 391422

print("City: " + city)
print("Population: " + str(population))
print("Practice complete: you changed a program and ran it.")
```

```output
City: New Orleans
Population: 391422
Practice complete: you changed a program and ran it.
```

## 5 · Exit ticket

In one or two sentences each: **What does "predict, run, compare" mean? When Python shows an error, which line do you read first, and what does it tell you?** Save your answer to `submissions/lesson_000_exit.txt`.

## 6 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **3.1 Using Python as a Calculator** at [docs.python.org/3/tutorial/introduction.html](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator). Read the opening part only; the examples use the `>>>` prompt, which Lesson 002 explains.

**Coming up:** [Lesson 001: print, strings and whole numbers](../lesson_001/index.html).

Python Tutorial · Using Python as a Calculator | https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator
