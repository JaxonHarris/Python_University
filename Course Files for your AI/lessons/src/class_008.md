---
format: deep
recall-answer: Use index `-1`: `items[-1]`. The long way is `items[len(items) - 1]`.
recall-check: ["-1"]
prereq: Lesson 007 (`while` loops, lists, `len()`, `.append()`) and Pack 2 (`if` / `elif` / `else`, `and` / `or` / `not`).
---
**What you'll be able to do after this lesson**

- Write a `for` loop that gives you each item of a list, one per pass.
- Use `range()` to loop over numbers, and explain why it stops *before* its end number.
- Use `range(len(x))` when you need each item's position.
- Tidy up text with `.upper()`, `.lower()`, `.strip()` and `.count()`.
- Combine them all in a numbered report.

**Recall · 2 minutes** How do you get the last item of a list that isn't empty?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: a user list report

Back at the made-up water utility. Yesterday you watched a stream of log codes with a `while` loop. Today the job is the list of **usernames** that were given access this month. The rules:

- List every account with a number, so the report is easy to read.
- Ignore capital letters when comparing names: `"ALICE"` and `"alice"` are the same account.
- Flag any username containing `!`. Here, `!` means the account is about to be closed and a person should check it.

By the end of class you'll write a program that goes through the list with a `for` loop, numbers each line with `range()`, tidies each name with string methods, and counts the `!` flags.

## 1 · `for`: one pass per item

You previewed `for` in Lesson 007. Here's exactly how it works:

```python
for <variable> in <sequence>:
    <body>
```

- Take the first item and point the variable at it. Run the body.
- Do the same for the next item, and so on, until there are no items left.
- Then carry on with the line after the loop.

A **sequence** is anything with items in order, such as a list or a string. Three facts:

- The body runs once per item: a list of 4 items means 4 passes.
- The same variable is reused each pass, so after the loop it still points to the last item.
- You never handle positions yourself. That's why `for` is the first choice for "do this for every item", and `while` is for "keep going while something is true".

**Trace it by hand first** (write the loop variable down after each pass), then check:

```quiz
`for c in ["a", "b"]:` `print(c)`. What prints, in order?
* a then b
- b then a
- Nothing
```

```quiz
`for n in [10, 20, 30]:` with a body that does nothing, then `print(n)` after the loop. What prints?
- 10
* 30
- An error
? After the last pass, `n` still points to the last item.
```

## 2 · `range()`: a run of numbers

`range()` gives you whole numbers to loop over. The key rule: it **starts at the first number and stops just before the second**.

```python
for i in range(3):      # 0, 1, 2  — stops BEFORE 3
    print(i)
```

- `range(3)` gives `0, 1, 2`. One number means "start at 0, stop before this".
- `range(2, 5)` gives `2, 3, 4`. Two numbers mean "start here, stop before there".
- `range(0, 10, 3)` gives `0, 3, 6, 9`. A third number is the **step**: how much to jump each time.

**Predict.**

```quiz
`for i in range(4): print(i)`. What prints, in order?
- 1 2 3 4
* 0 1 2 3
```

```quiz
`for i in range(2, 5): print(i)`. What prints, in order?
* 2 3 4
- 2 3 4 5
? It stops before 5.
```

```quiz
`for i in range(0, 10, 3): print(i)`. What prints, in order?
- 0 3 6 9 10
* 0 3 6 9
? The next step would be 12, which isn't below 10, so it stops at 9.
```

## 3 · When you need the position: `range(len(x))`

Usually `for item in x` is all you need. But sometimes you also need each item's **position**, for example to number a report. Then loop over the positions with `range(len(x))` and read each item by its index:

```python
codes = ["ok", "warn", "crit"]
for i in range(len(codes)):
    print(i, codes[i])
```

This prints `0 ok`, `1 warn`, `2 crit`. `len(codes)` is 3, so `range(3)` gives 0, 1, 2: exactly the valid indexes. Because `range()` stops *before* the length, `codes[i]` never asks for a position that doesn't exist.

**Predict.**

```quiz
`nums = [5, 6, 7]` then `for i in range(len(nums)): print(i)`. What prints?
- 1 2 3
* 0 1 2
```

```quiz
`x = ["a", "b", "c"]` then `for i in range(len(x) + 1): print(x[i])`. What happens?
- Prints a, b, c and stops
* Prints a, b, c, then an `IndexError` on `x[3]`
? `range(4)` includes 3, but the list only has indexes 0, 1 and 2.
```

## 4 · String methods: `.upper()`, `.lower()`, `.strip()`, `.count()`

A **method** is an action that belongs to a value. You call it with a dot (Lesson 006). Strings have four you'll use all the time. Two rules first:

- A string method gives back a **new** string. It never changes the original.
- `.count(...)` counts how many times a piece of text appears, without counting overlapping matches.

| Method | What it does | Example |
|---|---|---|
| `"Hi".upper()` | makes every letter a capital | `"HI"` |
| `"Hi".lower()` | makes every letter lowercase | `"hi"` |
| `"  Hi ".strip()` | removes spaces from both ends | `"Hi"` |
| `"banana".count("an")` | counts how many times `an` appears | `2` |

`.lower()` is the one you'll use most. Comparing `name.lower() == "admin"` matches `"ADMIN"`, `"Admin"` and `"admin"` alike, so capital letters stop mattering.

You can **chain** methods: `"  Bob ".strip().lower()` first strips the spaces, giving `"Bob"`, then lowercases that, giving `"bob"`. Python works left to right.

**Predict.**

```quiz
`print("Hi".upper())`. What prints?
- Hi
* HI
```

```quiz
`print("  Hi ".strip())`. What prints?
* Hi
- "  Hi " (unchanged, with spaces)
```

```quiz
`print("banana".count("an"))`. What prints?
- 3
* 2
? "banana" contains "an" twice: b-AN-AN-a.
```

```quiz
`print("ADMIN".lower() == "admin")`. What prints?
* True
- False
```

## 5 · The user list report

Write a program that:

- goes through `names` with `for i in range(len(names))` and numbers each line starting from 1 (so print `i + 1`, because `i` starts at 0);
- tidies each username with `.strip()` and `.lower()`, and prints `ADMIN flagged` if the result is `"admin"`;
- counts how many usernames contain a `!`, and after the loop prints how many accounts were checked and how many are about to be closed.

```runbox
# Worked example — Meridian roster report
names = ["  Alice ", "bob", "ADMIN", "carol!", "dave", "Eve!"]
pending = 0
for i in range(len(names)):
    user = names[i].strip().lower()
    print(i + 1, user)
    if user == "admin":
        print("ADMIN flagged")
    if names[i].count("!") > 0:
        pending = pending + 1
print("accounts reviewed:", len(names))
print("pending deactivation:", pending)
```

```output
1 alice
2 bob
3 admin
ADMIN flagged
4 carol!
5 dave
6 eve!
accounts reviewed: 6
pending deactivation: 2
```

`pending` is a counter (Lesson 007). It goes up by 1 for each name with a `!` in it.

## 6 · `for` or `while`?

- **`for`**: you have the items already (a list, a `range()`, the letters of a string) and want to do the same thing to each one.
- **`while`**: you have a condition ("while the list isn't empty", "while the answer is wrong") and want to keep going until it changes.

Lesson 007's log watcher used `while` because it used up the list. Today's report uses `for` because the list stays the same and every item gets the same treatment.

**Independent practice** Make a list of three labels with messy capitals and spaces, like `"  KITCHEN"`, `"garage "` and `"Hall"`. Write a loop that tidies each one with `.strip().lower()` and prints it with a number starting at 1.

## 7 · Exit ticket

In two or three sentences: **Why does `range(len(x))` only ever give valid positions? When would you still pick a plain `for item in x` instead?** Save your answer to `submissions/lesson_008_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 20 minutes): from the Python tutorial, **4.2 for Statements** and **4.3 The range() Function** at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#for-statements). Then skim the list of [String Methods](https://docs.python.org/3/library/stdtypes.html#string-methods) and find the four you used today.

**Coming up:** HW-004 is due **{date:homework-HW-004}, 11:59 p.m. CT**. On {date:class-L009}, continue with [Lesson 009: break, continue and dictionaries](class_009.html).

Python Tutorial · for Statements | https://docs.python.org/3/tutorial/controlflow.html#for-statements
