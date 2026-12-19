---
format: deep
prereq: Lesson 070 (finding the first wrong update), Lesson 038 (exception order and cleanup) and Lesson 030 (raising and catching exceptions).
recall-answer: A list with **two equal maxima**, such as `[8, 8]` or `[3, 3]`, should give **index 0**. The first incorrect assignment is `best = i` at `i = 1`, where `>=` replaces the earlier winner. A conditional breakpoint such as `break 5, sizes[i] == sizes[best]`, followed by `p i, best`, shows the state just before it.
recall-check: ["\\[\\s*(\\d+)\\s*,\\s*\\1\\b|tie|equal|same", "\\b0\\b|zero|first|earlier"]
---
**What you'll be able to do after this lesson**

- Describe a **frame**, the **call stack** and a **traceback**, and how they relate.
- Read the path to a failure with `traceback.extract_tb`.
- Move between frames at a debugger stop with `where`, `up` and `down`, without rerunning anything.
- Tell the frame where an error **surfaced** from the function that **owns the repair**.
- Keep a safe diagnostic: the exception type and function names, not the whole record.

**Recall · 2 minutes** In Lesson 070, what was the smallest input that revealed the tie fault, what index should it return, and which assignment went wrong first?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: decide where to look

A branch sends a blank count. A conversion helper fails, but the **caller** was responsible for rejecting blank fields. Yesterday's fault produced a wrong result with no exception. Today's fault does raise one, which gives you a record of where it happened. The record shows where the error **surfaced**, which isn't always where the repair belongs.

Today you'll reconstruct the path to a failure and decide which function owns the fix.

## 1 · Read a stack in context

Each Python function call gets a **frame** that holds its local names and its current line. The caller waits while the callee runs. The chain of active frames is the **call stack**. When an exception travels back through calls, its **traceback** records the location in each frame along that path. The exception keeps that traceback in its `__traceback__` attribute, so you can still inspect it after the failing call has ended.

At a debugger stop, `where` (or `bt`) prints the stack, newest frame last. `up` moves the inspection to an **older** caller, and `down` moves back toward a **newer** call. A name such as `count` in one frame can have a different value, or not exist at all, in another. Changing the frame you inspect doesn't rerun the program and doesn't resume it.

**Predict.**

```quiz
You're stopped in `convert`, which was called by `parse`. How do you look at `parse`'s locals and then come back, without resuming?
* `up`, inspect, then `down`
- `step`, inspect, then `next`
- `return`, inspect, then `continue`
```

```quiz
A traceback lists `import_rows`, then `parse`, then `convert`. In which function did the error arise?
* `convert`, the last frame listed
- `import_rows`, the first frame listed
- Whichever function contains the `try` statement
```

## 2 · Extract the path

The contract says `parse_row` must reject a blank field with a clear row error **before** calling `to_count`. The current program passes it down. Predict the sequence of function names. The outer handler reports only the exception type and the frame names.

```python
from traceback import extract_tb
def to_count(text):
    return int(text)
def parse_row(row):
    return to_count(row["copies"].strip())
def import_one(row):
    try:
        return parse_row(row)
    except ValueError as error:
        frames = extract_tb(error.__traceback__)
        print(type(error).__name__, [frame.name for frame in frames])
        return None
print(import_one({"copies": "  "}))
print(import_one({"copies": " 4 "}))
```

The output is `ValueError ['import_one', 'parse_row', 'to_count']`, then `None`, then `4`. `.strip()` turns `"  "` into the empty string, and `int("")` raises `ValueError`. `extract_tb` turns the traceback into a list of entries, oldest first, and each entry's `.name` is its function's name. The path starts at `import_one` and runs through `parse_row` to `to_count`. The built-in `int` conversion is written in C, so it adds no Python frame of its own.

The first call prints the report and returns `None`. The second strips `" 4 "` to `"4"` and returns `4`. No module-level frame appears in the captured traceback, because the traceback starts at the frame where the exception was caught: `import_one` handled the failure itself, so the error never travelled further up.

**Predict.**

```quiz
Why doesn't `int` appear in the frame list?
* It's a built-in written in C, so it adds no Python function frame
- `extract_tb` hides functions from the standard library
- `int` succeeded, so it isn't part of the failure
```

```quiz
`import_one` catches the `ValueError` and returns `None`. Why would nobody see the usual traceback printout?
* The error was handled, so it never reaches the top level, where Python prints unhandled tracebacks
- `extract_tb` deletes the traceback after reading it
- `ValueError` never produces a traceback
```

## 3 · Diagnose: read one value per frame

On paper, pause at the conversion. Identify the value of `text` there, then go `up` one frame and look at the original row. You can do the same thing in code: each traceback entry links to its frame through `tb_frame`, and `tb_next` leads to the next, newer entry. The handler below prints one small observation per frame. For the row it prints only the **key names**, so the patron number stays out of the report.

```runbox
# Diagnosis: walk the traceback and read one value per frame
def to_count(text):
    return int(text)
def parse_row(row):
    return to_count(row["copies"].strip())
def import_one(row):
    try:
        return parse_row(row)
    except ValueError as error:
        tb = error.__traceback__
        while tb is not None:
            frame = tb.tb_frame
            name = frame.f_code.co_name
            if name == "parse_row":
                print(name, sorted(frame.f_locals["row"]))
            elif name == "to_count":
                print(name, repr(frame.f_locals["text"]))
            else:
                print(name)
            tb = tb.tb_next
import_one({"copies": "  ", "patron": "P-1047"})
```

```output
import_one
parse_row ['copies', 'patron']
to_count ''
```

In `to_count`, `text` is already the empty string: the transformation happened one frame up, where `parse_row` stripped the field and passed the result down. That frame had all the information needed to reject the row, and the contract gave it the job. Now suppose another caller, a stock tool, calls `to_count` directly. It has no rows, so a row-specific rule doesn't belong in `to_count`. The repair goes in `parse_row`.

In Python 3.12, you could assign `tb = error.__traceback__` inside the handler and pass it to `pdb.post_mortem(tb)` to inspect the failure interactively. The shortcut `pdb.pm()` relies on the last **unhandled** traceback the interpreter recorded, so a caught error doesn't supply it. Work with the supplied trace instead of entering a live session.

**Predict.**

```quiz
The last frame is `to_count`, but the fix goes in `parse_row`. What evidence supports that?
* The contract makes `parse_row` responsible for rejecting blank fields before it calls `to_count`
- The last frame in a traceback is never the one to repair
- `to_count` is too short to contain a bug
```

## 4 · Worked example: move the check

Add a guard in `parse_row` after stripping: raise `ValueError` for blank text **before** conversion. The handler now prints the frame names and the error message. Run four inputs: blank, letters, zero and a normal count. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: the guard moves to the frame that owns the rule
from traceback import extract_tb
def to_count(text):
    return int(text)
def parse_row(row):
    text = row["copies"].strip()
    if not text:
        raise ValueError("blank copies field")
    return to_count(text)
def import_one(row):
    try:
        return parse_row(row)
    except ValueError as error:
        frames = extract_tb(error.__traceback__)
        print(" ", [frame.name for frame in frames], error)
        return None
for copies in ["  ", " 4x ", " 0 ", " 4 "]:
    print(repr(copies), import_one({"copies": copies}))
```

```output
  ['import_one', 'parse_row'] blank copies field
'  ' None
  ['import_one', 'parse_row', 'to_count'] invalid literal for int() with base 10: '4x'
' 4x ' None
' 0 ' 0
' 4 ' 4
```

Each handled error prints its indented report before the `repr` line, because `import_one` has to finish before the outer `print` can show its result. The blank field now stops in `parse_row` with a row-level message, and the frame list ends there. Letters still reach `to_count`, and `int` reports them. Zero is a valid count: `if not text` tests the **string** `"0"`, which isn't empty, so `0` comes back.

Both bad inputs return `None`. A test that checks only for `None` can't tell which validation ran. Record a second observation that can, such as the last frame name or the message. Now change `" 0 "` to `" -2 "` and predict the line, then decide whether a negative count belongs to `parse_row`'s contract.

## 5 · Failure paths on one card

**Predict.**

```quiz
After the guard, what frame list does a blank field produce?
* `['import_one', 'parse_row']`
- `['import_one', 'parse_row', 'to_count']`
- `['parse_row']`
```

| Term or tool | What it gives you | Watch out for |
|---|---|---|
| frame | one call's locals and current line | the same name can differ between frames |
| traceback | the path an exception took, oldest first | it starts where the error was caught |
| `extract_tb(tb)` | entries with `.name` and `.lineno` | C functions such as `int` add no entry |
| `where`, `up`, `down` | the stack, and which frame you inspect | moving frames doesn't resume or rerun |
| `post_mortem(tb)` / `pm()` | an interactive look after the failure | `pm()` needs an unhandled traceback |

The rule for the day: **the last frame shows where the error surfaced. The contract decides which frame owns the repair. Report types and function names, not whole records.**

**Independent practice** Add a check in `parse_row` that rejects negative counts with its own message. Predict the frame list for blank text, letters, `" -2 "` and `" 0 "`, then run them. Write one test that can tell the blank-field error from the letters error without relying on `None` alone.

## 6 · Exit ticket

In two or three sentences: **Explain why the last frame identifies where execution failed while the repair may belong in an earlier frame. Give one diagnostic field to keep and one field to leave out of a shared incident report.** Save your answer to `submissions/lesson_071_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`traceback.extract_tb`](https://docs.python.org/3.12/library/traceback.html#traceback.extract_tb) and the `FrameSummary` attributes just below it. Then skim the pdb entries for `where`, `up` and `down`. Pairs with Sections 2 and 4.

**Coming up:** HW-027, the first threshold crossing, is due **{date:homework-HW-027}, 11:59 p.m. CT**. On {date:class-L072}, finish the pack with [Lesson 072: measure work and allocation](class_072.html).

Python 3.12 · traceback.extract_tb | https://docs.python.org/3.12/library/traceback.html#traceback.extract_tb
