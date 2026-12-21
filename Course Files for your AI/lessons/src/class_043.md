---
format: deep
prereq: Lesson 042 (protocols and tests with known results), Lesson 023 (passing a function as a value) and Lesson 013 (two names for one object).
recall-answer: The check confirmed only the **shape**: `Stuck` has a `render` member. It never looks at results, so only examples with **known results**, such as counts 0 and 5, showed that `Stuck` always says 1.
recall-check: ["shape|member|has a render|exist|method|name", "known|result|example|test|0|5|wrong"]
---
**What you'll be able to do after this lesson**

- Pass a function into another function, to be called later.
- Write a **factory** that returns a new function.
- Explain a **closure**: a function plus the names it keeps from the function that made it.
- Use `nonlocal` to update a kept name, and diagnose the error you get without it.
- Tell a fresh closure apart from a second name for the same one.

**Recall · 2 minutes** In Lesson 042, `Stuck` passed the `isinstance` check against the `Renderer` protocol, yet its tickets were wrong. What did the check confirm, and what caught the problem?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two desks, two ticket rolls

Meridian Library needs independent ticket numbers at two desks: East's numbers mustn't move when West issues a ticket. Recall Lesson 023's `key=waiting_days`. What's the difference between passing `print` to a helper and passing `print("East")`? Which one could the helper call later?

Passing `print` hands over the **function**, which the helper can call whenever it likes. Passing `print("East")` calls it immediately and hands over its result, `None`. Today you'll pass a function into another function, and return one that remembers its own desk's state.

## 1 · Choose where state lives

A **higher-order function** accepts a function or returns one. Here a **factory**, `make_ticket`, creates a small function for each desk. That inner function refers to names in the enclosing function, `desk` and `issued`, and those bindings stay available after the factory returns. A function together with the bindings it keeps is called a **closure**.

Each call to the factory makes a **fresh** set of bindings, so each desk gets its own counter. But two names for the **same** returned function share its bindings, just as two names for one list did in Lesson 013.

**Predict.**

```quiz
`make_ticket` is called twice, once for East and once for West. How many separate `issued` counters exist?
* Two, one per call to the factory
- One, shared by both desks
- None, until a ticket is issued
```

```quiz
After `alias = east`, does `alias` have its own counter?
- Yes: assignment makes a fresh closure
* No: it's a second name for the East function, so they share one counter
- Yes, starting from East's current number
```

## 2 · Trace three tickets

Draw columns for East and West, and predict which column changes on each call. The helper `print_batch` receives a function and calls it once per item.

```python
def make_ticket(desk):
    issued = 0
    def ticket(item):
        nonlocal issued
        issued += 1
        return f"{desk}-{issued} {item}"
    return ticket
def print_batch(issue, items):
    for item in items:
        print(issue(item))
east = make_ticket("East")
west = make_ticket("West")
alias = east
print_batch(east, ["Map"])
print_batch(west, ["Atlas"])
print_batch(alias, ["Guide"])
```

East issues 1 and then 2, around West's first ticket: `East-1 Map`, `West-1 Atlas`, `East-2 Guide`. The alias assignment created no new counter, so the `Guide` ticket comes from East's roll.

The returned text is an **f-string**: the `f` before the quotes makes Python fill in each `{name}` with that name's current value, so `f"{desk}-{issued} {item}"` builds `East-1 Map`. The inner function can **read** `desk` directly. To **rebind** `issued`, it needs `nonlocal issued`, which tells Python to use the nearest enclosing function's binding. The closure sees the current value of `issued` on every call.

**Predict.**

```quiz
What would `print_batch(west, ["Card", "Map"])` print next?
- `West-1 Card`, then `West-2 Map`
- `East-3 Card`, then `East-4 Map`
* `West-2 Card`, then `West-3 Map`
```

```quiz
What does `f"{desk}-{issued}"` give when `desk` is `"Hill"` and `issued` is 4?
* `'Hill-4'`
- `'{desk}-{issued}'`
- `'Hill - 4'`
```

## 3 · Diagnose a missing declaration

In a scratch copy, remove `nonlocal issued` and predict where the first error occurs. Because `ticket` **assigns** to `issued`, Python treats `issued` as a local name of `ticket`, so `issued += 1` tries to read that local before it has a value: `UnboundLocalError`, on the first call. Restore the declaration.

What if you moved `issued = 0` inside `ticket` instead? The error goes away, but the numbering restarts on every call, because each call makes a new local: every ticket would be number 1.

**Predict.**

```quiz
Without `nonlocal issued`, when does the error appear?
- When `make_ticket` is defined
* At the first call to `ticket`, as `UnboundLocalError`
- When `make_ticket("East")` returns
```

```quiz
With `issued = 0` moved inside `ticket`, what do East's first two tickets start with?
- `East-1`, then `East-2`
- `East-0`, then `East-1`
* `East-1` both times
```

## 4 · Worked example: one helper, many functions

`print_batch` gets four different functions here: two built-ins and two ticket rolls with the same desk name. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: one helper, many kinds of function
def make_ticket(desk):
    issued = 0
    def ticket(item):
        nonlocal issued
        issued += 1
        return f"{desk}-{issued} {item}"
    return ticket

def print_batch(issue, items):
    for item in items:
        print(issue(item))

print_batch(len, ["Map", "Atlas"])
print_batch(str.upper, ["guide"])
east = make_ticket("East")
print_batch(east, ["Map", "Atlas"])
print_batch(make_ticket("East"), ["Guide"])
print_batch(east, ["Card"])
```

```output
3
5
GUIDE
East-1 Map
East-2 Atlas
East-1 Guide
East-3 Card
```

`print_batch` doesn't care what kind of function it gets: the built-in `len`, the string method `str.upper`, reached through its class so that `str.upper("guide")` means `"guide".upper()`, or a closure. The second East roll is a **fresh** closure: same desk name, separate counter, so it starts at 1, while the first roll carries on to 3.

Now add `alias = east` and `print_batch(alias, ["Pass"])` at the end, and predict the new line before you run it.

## 5 · Closures on one card

**Predict.**

```quiz
`print_batch(east(), ["Map"])` is a typo for `print_batch(east, ["Map"])`. What happens?
* `TypeError`
- It prints `East-1 Map`
- It prints `None`
? `east()` is called at once, without an item.
```

| Piece | Code | Meaning |
|---|---|---|
| pass a function | `print_batch(east, ["Map"])` | the helper calls it later, once per item |
| factory | `def make_ticket(desk): ... return ticket` | returns a new function on every call |
| closure | `ticket`, with `desk` and `issued` | a function plus the bindings it keeps |
| `nonlocal` | `nonlocal issued` | rebinds the enclosing function's name instead of making a local |
| fresh closure | `make_ticket("East")` again | a separate counter, even with the same desk name |
| alias | `alias = east` | a second name; the counter is shared |

The rule for the day: **a factory call makes fresh state, a name assignment shares it, and `nonlocal` lets a closure update a kept name.**

**Independent practice** Build `make_stamp` with a prefix and a starting integer. Its returned function accepts one item and uses the starting number on the first stamp. Pass it to `print_batch` twice, first with an empty list and then with two items. Show that another stamp with the same prefix starts independently, and record your predictions alongside the actual output.

## 6 · Exit ticket

In two or three sentences: **Explain why a shared global counter would change the West result. Show which line creates a fresh closure, and which line gives one closure two names.** Save your answer to `submissions/lesson_043_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **The nonlocal statement** in the Python language reference at [docs.python.org/3/reference/simple_stmts.html](https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement). It's short and formal. Pairs with Sections 2 and 3.

**Coming up:** HW-018 (independent ticket rolls) is due **{date:homework-HW-018}, 11:59 p.m. CT**; its `make_roll` is a closure factory like today's. On {date:class-L044}, continue with [Lesson 044: decorators and argument forwarding](class_044.html).

Python Language Reference · The nonlocal statement | https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement
