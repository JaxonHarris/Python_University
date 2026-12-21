---
format: deep
prereq: Lesson 037 (code points and bytes), Lesson 030 (`try`, `except` and `else`) and Lesson 028 (subclasses).
recall-answer: `"é"` is one code point stored in two bytes; `"e\u0301"` is two code points, an `e` plus a combining accent, stored in three bytes. The printer's limit is about storage, so it should count **bytes**: `len(label.encode("utf-8"))`.
recall-check: ["byte|encode"]
---
**What you'll be able to do after this lesson**

- Define your own exception as a **subclass** of `ValueError`.
- Order `except` clauses from the most specific to the most general, and predict which one runs.
- Use `else` for work that should happen only on success, and `finally` for work that must happen every time.
- Read an exception object's class name and message.
- Decide when an unexpected exception should be allowed to reach the caller.

**Recall · 2 minutes** In Lesson 037, `"é"` and `"e\u0301"` look the same. How do they differ, and which measurement should a four-byte printer use?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two ways to be wrong

Recall Lesson 030's `quantity`, which rejected both `"two"` and `"-1"` with `ValueError`. Now one shelf code has no number at all, and another has a number outside the permitted range, 1 to 9. Which two outcomes would a desk report want to tell apart?

A **format** problem, no number at all, usually means a typing mistake. A **range** problem means a real number that the library doesn't use. A report should count them separately. Today you'll define a specific error for the range problem, choose the order of the handlers, and account for every attempt.

## 1 · Name the failure

Create a subclass of `ValueError` when a value has the wrong **meaning** for your application. Because it inherits from `ValueError`, a caller can handle this case specifically, or group it with every other value error. Its body can be just `pass`: the name is the point.

A raised exception travels up through the active calls until a matching handler takes it. Within one `try`, Python checks the `except` clauses **in order** and runs only the **first** match.

**Predict.**

```quiz
After `class ShelfRangeError(ValueError): pass`, is a `ShelfRangeError` also a `ValueError`?
* Yes: it's a subclass, so `except ValueError` would catch it too
- No: it's a separate class
- Only if its message says so
```

```quiz
A `try` has two `except` clauses, and both could match the exception. Which runs?
- Both, in order
* Only the first one that matches
- The more specific one, wherever it is
```

## 2 · Predict the path

```python
class ShelfRangeError(ValueError):
    pass
def shelf(raw):
    n = int(raw)
    if not 1 <= n <= 9:
        raise ShelfRangeError("outside shelf range")
    return n
attempts = 0
for raw in ["3", "0", "?"]:
    try:
        number = shelf(raw)
    except ShelfRangeError as error:
        print(type(error).__name__, error.args[0])
    except ValueError:
        print("invalid number")
    else:
        print("shelf", number)
    finally:
        attempts += 1
print("attempts", attempts)
```

The first call reaches `else` and prints `shelf 3`. The second raises `ShelfRangeError`, and the first handler catches it: `type(error).__name__` gives the class name, and `error.args[0]` gives the message the code raised it with. The third fails inside `int`, which raises a plain `ValueError`. That doesn't match the first handler, so the second one prints `invalid number`. Every route passes through `finally`, giving `attempts 3`.

`except ShelfRangeError as error` names the exception object, as in Lesson 034. The message is a fixed description written in the code, never the raw input, which keeps private values out of reports.

**Predict.**

```quiz
What would the loop print for the raw value `"12"`?
- `invalid number`
- `shelf 12`
* `ShelfRangeError outside shelf range`
```

```quiz
For the raw value `"?"`, which parts of the `try` statement run after the failed call?
* The second `except`, then `finally`
- `else`, then `finally`
- Only `finally`
```

## 3 · Move the broad handler

On paper, swap the two `except` clauses so that `except ValueError` comes first. Now the range problem disappears from the report: a `ShelfRangeError` is also a `ValueError`, so the first clause catches it and prints `invalid number`. The reverse isn't true: a plain `ValueError` from `int` is not a `ShelfRangeError`.

Now remove the `ValueError` handler instead. The `"?"` attempt still runs `finally`, so `attempts` still reaches 3, but then the unmatched exception escapes the loop, and the final print is never reached.

**Predict.**

```quiz
With `except ValueError` moved first, what does the `"0"` attempt print?
- `ShelfRangeError outside shelf range`
* `invalid number`
- `shelf 0`
```

```quiz
With the `ValueError` handler removed, what's the last thing the `"?"` attempt does before the program stops?
- Prints `invalid number`
- Prints `attempts 3`
* Runs `finally`, adding 1 to `attempts`
```

## 4 · Worked example: every route through `try`

This loop prints a line from every part of the `try` statement that runs, so you can see each attempt's route. Predict all eleven lines, then press **Show example output**.

```runbox
# Worked example: the order in which each part runs
class ShelfRangeError(ValueError):
    pass

def shelf(raw):
    n = int(raw)
    if not 1 <= n <= 9:
        raise ShelfRangeError("outside shelf range")
    return n

for raw in ["9", "10", ""]:
    print("try", repr(raw))
    try:
        number = shelf(raw)
        print("  converted")
    except ShelfRangeError:
        print("  range handler")
    except ValueError:
        print("  format handler")
    else:
        print("  else: shelf", number)
    finally:
        print("  finally")
```

```output
try '9'
  converted
  else: shelf 9
  finally
try '10'
  range handler
  finally
try ''
  format handler
  finally
```

Read the indented lines as each attempt's route. The line after `shelf(raw)` runs only when the call returned, so `converted` appears once. A failed attempt skips the rest of the `try` part and jumps to the first matching handler. `else` runs only after a `try` part that finished, and `finally` runs last, every time.

Now add `"x9"` and `" 4"` to the list, and predict their routes before you run it.

## 5 · The `try` statement on one card

**Predict.**

```quiz
In `except ShelfRangeError as error:`, what is `error.args[0]`?
* The message it was raised with, `'outside shelf range'`
- The raw input that failed
- The name of the class
```

| Part | Runs when | Use it for |
|---|---|---|
| `try:` | always, until something raises | the step that might fail |
| `except ShelfRangeError:` | it matches, and no earlier clause did | the specific case, listed first |
| `except ValueError:` | any other value error | the general case, listed after |
| `else:` | the `try` part finished without an exception | work needed only on success |
| `finally:` | every time, even when an exception escapes | work needed on every attempt |

The rule for the day: **specific handlers first, general ones after; success work in `else`, every-attempt work in `finally`.**

**Independent practice** In a fresh copy, add a list of accepted shelf numbers, appended only after a successful conversion and range check. Try `"9"`, `"10"`, an empty string and `"1"`, and check the accepted values and the attempts separately. Then write a `unittest` test that requires `ShelfRangeError` for `"10"`. Why would checking only for `ValueError` give weaker evidence?

## 6 · Exit ticket

In two or three sentences: **Explain where to put an action needed only on success, and an action needed on every attempt. Give one reason to let an unexpected exception reach the caller.** Save your answer to `submissions/lesson_038_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Defining Clean-up Actions** in the Python tutorial at [docs.python.org/3/tutorial/errors.html](https://docs.python.org/3/tutorial/errors.html#defining-clean-up-actions), and the section before it, **User-defined Exceptions**. Pairs with Sections 1 and 2.

**Coming up:** HW-016 is due **{date:homework-HW-016}, 11:59 p.m. CT**; it uses two ordered handlers, `else` and `finally`, just as today's code does. On {date:class-L039}, finish the pack with [Lesson 039: multiple inheritance and method lookup](class_039.html).

Python Tutorial · Defining Clean-up Actions | https://docs.python.org/3/tutorial/errors.html#defining-clean-up-actions
