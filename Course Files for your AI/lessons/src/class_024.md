---
format: deep
prereq: Lesson 023 (passing a function as a key), Lesson 012 (functions, parameters and `return`) and Lesson 008 (indexes, and the last index being one less than the length).
recall-answer: `key=waiting_days` **passes** the function itself, so `sorted` can call it once per record. `key=waiting_days()` **calls** it immediately with no record, which raises `TypeError` before any sorting starts.
recall-check: ["call", "pass|itself|record|typeerror|error|immediately|right away|now"]
---
**What you'll be able to do after this lesson**

- Describe a recursive function by its two parts: a **base case** and a **progress step**.
- Trace calls going **down** and returns coming back **up**, keeping each call's own `n`.
- Explain why a prefix of length n ends at index n − 1.
- Spot a recursion that can never stop, and name the error Python raises.
- Compare the call chain with a loop, and say when the loop is the better choice.

**Recall · 2 minutes** In Lesson 023, what's the difference between `key=waiting_days` and `key=waiting_days()`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a subtotal at closing

A librarian wants the total number of books in the first two requests of a queue with quantities 3, 5 and 9. A **prefix** is the first part of a sequence. Which item sits at the end of a prefix of length two? What should an empty prefix contribute?

The prefix of length two is 3 and 5, so it ends at index **1**, one less than its length, and its total is 8. An empty prefix contributes 0. Today you'll trace a function that calls **itself**. That's called **recursion**, and such a function is a **recursive function**. You'll show why it stops, and compare its memory use with a loop. Use only short lists for this exercise.

## 1 · Make the question smaller

To total the first three quantities, ask for the total of the first two and add the third. To total the first two, ask for the first one and add the second. Eventually you ask for zero quantities, and their sum is zero. That directly solvable case is called the **base case**.

The second ingredient is **progress**: each recursive call must move closer to the base case. For this function, `n` must be a whole number from 0 up to the length of the list (including both ends). Every call uses the same list; only the number of entries under consideration changes.

**Predict.**

```quiz
A prefix of length 3 of `[3, 5, 9]` ends at which index?
* 2
- 3
- 9
```

```quiz
What is the total of a prefix of length 0?
- 3, the first value
* 0, the base case
- It can't be computed
```

## 2 · Trace calls and returns

```python
def prefix_total(values, n):
    if n == 0:
        return 0
    earlier = prefix_total(values, n - 1)
    return earlier + values[n - 1]
books = [3, 5, 9]
print(prefix_total(books, 2))
print(prefix_total(books, 3))
```

Trace the first call on paper. The call with `n` equal to 2 **waits** for the call with `n` equal to 1, which waits for `n` equal to 0. The base case returns 0. The waiting call with `n` equal to 1 adds the value at index 0 and returns 3. The outer call adds the value at index 1 and returns 8. The 9 is outside this prefix.

Each call has its **own** local `n`; the calls don't share one. Returning a value lets the waiting caller finish its addition. For the full list, the four `n` values in call order are 3, 2, 1 and 0, and the totals in return order are 0, 3, 8 and 17. Then step through the same calls in the [call tracer](trace.html).

**Predict.**

```quiz
In `prefix_total(books, 3)`, which call returns first?
- The call with `n` equal to 3
- The call with `n` equal to 1
* The call with `n` equal to 0
```

```quiz
What does `prefix_total([4, 6], 1)` return?
* `4`
- `6`
- `10`
```

## 3 · Check the stopping rule

```python
def trace(n):
    print("enter", n)
    if n == 0:
        return 0
    result = trace(n - 1) + 1
    print("leave", n)
    return result
print(trace(2))
```

There are three `enter` lines but only two `leave` lines, because the base case returns before it reaches the second print. The first `leave` line refers to 1: the call with `n` equal to 1 is the first to get its answer back, from the base case, so it finishes first. The final 2 is the result returned to the outermost call.

On paper only, imagine passing `n` unchanged: `trace(n)` instead of `trace(n - 1)`. No call could ever reach zero from a positive start. Python limits how deep calls can go and raises `RecursionError`. Don't run a deliberately unbounded version.

**Predict.**

```quiz
What would `print(trace(0))` show?
- Nothing at all
* `enter 0`, then `0`
- `enter 0`, `leave 0`, then `0`
```

```quiz
What happens if the recursive line calls `trace(n)` instead of `trace(n - 1)`?
- It prints `enter 2` once and stops
- It returns 0 at once
* No call reaches the base case
? Python raises `RecursionError`.
```

## 4 · Worked example: watch the chain grow and shrink

This version of `prefix_total` takes a third argument, `pad`, that grows by four spaces on every call, so each line is indented by how deep its call is. Predict every line, then press **Show example output**.

```runbox
# Worked example: each call waits for the one below it
def prefix_total(values, n, pad):
    print(pad + "call n =", n)
    if n == 0:
        print(pad + "return 0")
        return 0
    earlier = prefix_total(values, n - 1, pad + "    ")
    total = earlier + values[n - 1]
    print(pad + "return", earlier, "+", values[n - 1], "=", total)
    return total

books = [3, 5, 9]
print(prefix_total(books, 3, ""))
```

```output
call n = 3
    call n = 2
        call n = 1
            call n = 0
            return 0
        return 0 + 3 = 3
    return 3 + 5 = 8
return 8 + 9 = 17
17
```

Read the shape. The calls go **down** until the base case; then the returns come back **up**, in the opposite order, each one finishing an addition that was waiting. At the deepest point, four calls are open at once. That chain is the memory cost of recursion: it grows with n.

Now add a fourth quantity, 2, to `books` and call with `n` equal to 4. Predict how many lines print before the final total, and what that total is, then run it.

## 5 · Recursion or a loop?

Both methods add n quantities, so both do linear work. But the recursive version also keeps a **chain of waiting calls** as long as n, while a loop needs only a running total and an index. Prefer the loop for long, flat queues; by default Python stops a chain at about a thousand calls deep. The recursive version earns its place here because the smaller question is easy to describe and to trace.

**Predict.**

```quiz
A branch's queue has 50,000 requests. Why prefer a loop for its prefix total?
* The recursive version would need 50,000 waiting calls and would hit Python's depth limit
- The loop adds the numbers in a different order
- Recursion can't add integers
```

| Part | In `prefix_total` | Why it matters |
|---|---|---|
| base case | `if n == 0: return 0` | answered directly, without another call |
| progress step | `prefix_total(values, n - 1)` | every call moves closer to the base case |
| combine | `earlier + values[n - 1]` | the waiting caller finishes after the return |
| last index of a prefix | `n - 1` | a prefix of length n ends one before n |
| no progress | `prefix_total(values, n)` | `RecursionError` |

The rule for the day: **every recursive function needs a base case it can reach and a step that moves toward it.**

**Independent practice** Write a loop that starts at zero and adds the entries at indexes 0 through n − 1. Compare it with `prefix_total` for lengths 0, 1, 2 and 3 of `[3, 5, 9]`, and check an empty list with `n` equal to 0 as well. Predict every result first. Then, on paper, list what each version has to remember at its busiest moment.

## 6 · Exit ticket

In two or three sentences: **Explain why a prefix of length n ends at index n − 1. Describe the base case and the progress step separately. Give one reason to use the loop for a busy branch.** Save your answer to `submissions/lesson_024_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Defining Functions** in the Python tutorial at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#defining-functions), for how each call gets its own local names, and the entry for [`RecursionError`](https://docs.python.org/3/library/exceptions.html#RecursionError). Pairs with Sections 2 and 3.

**Coming up:** HW-011 is due **{date:homework-HW-011}, 11:59 p.m. CT**; task 3 is today's recursive prefix total. The Pack 8 lab, a reservation desk audit, and the Pack 8 quiz are on **{date:lab-Week-8}**. Pack 9 starts on {date:class-L025} with [Lesson 025: classes and instances](../week_09/class_025.html).

Python Tutorial · Defining Functions, local names in recursive calls | https://docs.python.org/3/tutorial/controlflow.html#defining-functions
