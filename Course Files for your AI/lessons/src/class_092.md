---
format: deep
prereq: Lesson 091 (separating decisions from delivery), Lesson 043 (higher-order functions and closures) and Lesson 035 (repeatable tests).
recall-answer: `walk_in(True, 0)` raises **`ValueError("invalid count")`**. `bool` is a subclass of `int`, so `True` would pass a plain comparison as 1, but the exact check `type(n) is not int` sees that `type(True)` is **`bool`**, not `int`, and rejects it.
recall-check: ["valueerror|value error|error|raise|reject|invalid", "bool|exact|type|subclass|not int|isn.?t an int|not an int"]
---
**What you'll be able to do after this lesson**

- Write a service that receives its reader as an argument (dependency injection).
- Explain the difference between passing `read` and passing `read()`.
- Drive a `Mock` with `side_effect` to return values and raise errors in sequence.
- Use `call_args_list` to check what the service asked for, not only what it answered.
- Keep a `try` block narrow, and catch only the failure the service knows how to represent.

**Recall · 2 minutes** In Lesson 091, what does `walk_in(True, 0)` do, and which line of the function decides it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: replace a reader

Yesterday the policy worked with counts that someone handed it. Today the desk service has to **fetch** a snapshot for a branch code, and the real source sometimes times out. How would you test the timeout path without unplugging a computer? Sketch an idea before you read on.

The answer is to let the service receive its reader from outside. Then a test can hand it a stand-in that returns whatever the test needs, raises a timeout on demand and records every call.

## 1 · Agree on a callable

The contract: a reader is a **callable** that takes a branch code and returns the number of free desks, already validated upstream. Zero means full. A `TimeoutError` means there is no current observation.

Give the service the reader as a parameter. This is **dependency injection**: the service depends on a reader, and the caller supplies it. Pass the function **itself**, `read`, not the result of calling it, `read()`. A call runs immediately, before the service starts, and hands over whatever it returned: a number, which has no callable interface, so the service's own `read(code)` fails with `TypeError: 'int' object is not callable`. And if that early call times out, the error is raised outside the service's `try`, so the service never gets the chance to show "unknown".

Choose the real reader **once**, where the application is assembled. In tests, a dictionary's lookup method can stand in for a local store, and a test double can record its arguments or raise a chosen error.

**Predict.**

```quiz
`status("Bay", source())` is written by mistake, where `source()` returns 0. What happens?
- The service works normally and shows "full"
* `status` calls `0("Bay")` and raises `TypeError`
- The service shows "unknown"
? An `int` is not callable.
```

```quiz
Where should the real reader be chosen?
- Inside `status`, with an `if` for tests
- In a global variable that each test edits
* Once, where the application is assembled, and then passed in
```

## 2 · Watch the calls

Predict the output and the recorded arguments. The mock consumes one element from its `side_effect` sequence per call. An exception **instance** in that sequence gets raised instead of returned.

```python
from unittest.mock import Mock, call

def status(code, read):
    try:
        free = read(code)
    except TimeoutError:
        return "unknown"
    return "space" if free else "full"

source = Mock(side_effect=[0, TimeoutError(), 2])
for code in ("Bay", "Hill", "Bay"):
    print(status(code, source))
print(source.call_args_list == [
    call("Bay"), call("Hill"), call("Bay")
])
```

The replies are `full`, `unknown` and `space`, and the final check prints `True`. The first call returns `0`, which is falsy, so "full". The second call **raises** `TimeoutError`, and the service turns that into "unknown". The mock still records the second call, even though it raised. A fourth call would find the sequence exhausted and raise `StopIteration`. That's a limit of the test fixture, not a behaviour of the real reader, so give a mock exactly as many effects as the test needs.

**Predict.**

```quiz
A mock has `side_effect=[1, TimeoutError()]`. What does its second call do?
* Raises `TimeoutError`
- Returns `None`
- Returns `1` again
```

```quiz
After the loop above, what is `source.call_count`?
- 2, because the raising call doesn't count
* 3: every call is recorded, including the one that raised
- 4, counting the comparison at the end
```

## 3 · Decide what to catch

A programmer misspells a dictionary key inside the reader, so it raises `KeyError`. Should the service report that as "unknown", the same as a timeout?

No. A timeout is a known, temporary condition that the contract already represents. A `KeyError` from a misspelled key is a **defect**: catching it as "unknown" makes broken code look like a slow network, and nobody fixes it. So:

- keep the `try` block small: only the `read(code)` call is inside it,
- catch the specific failure the service knows how to represent, `TimeoutError`,
- let unexpected errors propagate, and decide separately how an outer layer should report them.

**Predict.**

```quiz
Should a timeout handler also turn an unexpected `KeyError` into "unknown"?
- Yes: the visitor sees a safe answer either way
- Only if the key is a branch code
* No: a missing key has a different cause and may be a programming defect
```

```quiz
Why is `return "space" if free else "full"` outside the `try` block?
* So an error in it can't be mistaken for a timeout
- It must run before the read
- `return` is not allowed inside `try`
```

## 4 · Worked example: what a fake can and cannot reveal

The first part checks a buggy service that always reads `"Bay"`, using a fake that always returns 2. The second part uses a dictionary's lookup methods as readers, and the third shows what a catch-everything handler hides. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: what a fake can and cannot reveal
from unittest.mock import Mock, call

def status(code, read):
    try:
        free = read(code)
    except TimeoutError:
        return "unknown"
    return "space" if free else "full"

def buggy(code, read):
    return status("Bay", read)          # ignores the code it was given

fake = Mock(return_value=2)
print(buggy("Hill", fake), fake.call_args_list == [call("Hill")])
print(fake.call_args_list)

desks = {"Bay": 0, "Hill": 2}
print(status("Hill", desks.get), status("Pier", desks.get))
try:
    status("Pier", desks.__getitem__)
except KeyError as error:
    print("KeyError", error)

def careless(code, read):
    try:
        return "space" if read(code) else "full"
    except Exception:
        return "unknown"

print(careless("Pier", desks.__getitem__))
```

```output
space False
[call('Bay')]
space full
KeyError 'Pier'
unknown
```

The buggy service answers `space` for Hill, which looks right, because the fake returns 2 **whatever** it's asked. Only the call list shows the wrong branch: `[call('Bay')]`. So a test that checks only the reply can't detect a wrong argument; check the recorded calls, or make the fake answer differently per branch.

`desks.get` is a bound method, so it works as a reader. For the unknown branch `"Pier"` it returns `None`, which is falsy, so the sign says `full`: a missing observation silently became a fact, breaking the contract. Bracket lookup through `desks.__getitem__` raises `KeyError` instead, which is loud and honest. Finally, `careless` catches every exception, and the same `KeyError` turns into `unknown`, so the defect disappears from view.

Now change the fake to `Mock(side_effect=lambda code: {"Bay": 0, "Hill": 2}[code])` and predict the first line again.

## 5 · Injection on one card

**Predict.**

```quiz
One request for Hill times out. What is the expected call list?
- `[]`, because the call failed
* `[call("Hill")]`
- `[call("Hill"), call("Hill")]`, because the service retries
```

| Code | What it means |
|---|---|
| `status(code, read)` | the caller supplies the reader |
| `read` vs `read()` | the function itself vs its result, computed now |
| `Mock(side_effect=[0, TimeoutError(), 2])` | return 0, then raise, then return 2; a fourth call raises `StopIteration` |
| `source.call_args_list` | every call, in order, including ones that raised |
| `except TimeoutError:` | catch only what the contract represents |

The rule for the day: **inject the reader, test both what the service answers and what it asked for, and catch only the failure you can represent honestly.**

**Independent practice** Write a `unittest` test for `status` with `Mock(side_effect=[TimeoutError()])` that checks the reply is "unknown" and that the call list is exactly `[call("Hill")]`. Then write an integration test description, in a comment: which real reader you'd run, for which branch, and how you'd compare its result with the contract (an exact nonnegative `int`, or `TimeoutError`).

## 6 · Exit ticket

In two or three sentences: **Explain why checking only the reply could miss a call to the wrong branch. Give the expected call list for one request that times out.** Save your answer to `submissions/lesson_092_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Mock and side_effect](https://docs.python.org/3.12/library/unittest.mock.html#unittest.mock.Mock) in the `unittest.mock` documentation. Find the three kinds of value `side_effect` can hold (a function, an exception, an iterable) and what each does. Pairs with Sections 2 and 4.

**Coming up:** HW-034, the room display policy, is due **{date:homework-HW-034}, 11:59 p.m. CT**. On {date:class-L093}, finish the pack with [Lesson 093: limit the public response](class_093.html).

Python 3.12 · Mock and side_effect | https://docs.python.org/3.12/library/unittest.mock.html#unittest.mock.Mock
