---
format: deep
prereq: Lesson 069 (evidence for a release), Lesson 035 (repeatable tests) and Lesson 019 (linear search).
recall-answer: It printed `copy True 64` and **`rebuild False 64`**. One added newline changed the **bytes**, so the digest no longer matched the tested record and the earlier test report doesn't cover the rebuild. The comparison can't say who made the change, why, or whether the software is correct.
recall-check: ["false|differ|mismatch|not match|doesn't match|does not match|changed", "byte|test|digest|record|report"]
---
**What you'll be able to do after this lesson**

- Find the **first incorrect state change** in a function that returns a wrong answer without raising an exception.
- Choose between a **print** and a **debugger** stop for a question about state.
- Read the pdb commands `list`, `p`, `step`, `next`, `continue`, `return` and `quit` on paper.
- Set a **conditional breakpoint**, and tell `disable`, `clear` and `tbreak` apart.
- Design a **regression test** that fails on the original and passes after the repair.

**Recall · 2 minutes** In Lesson 069, a rebuild added one newline to the tested bytes. What did the comparison print for the rebuild, and what does that result settle?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a wrong answer without a crash

Meridian Library assigns a volunteer to the branch with the largest queue. If two queues tie, the **earlier** branch wins. The program sometimes chooses the wrong branch, and it never raises an exception. A crash at least tells you where it happened. A plausible wrong result tells you nothing, so the only way to expose it is a test whose expected answer you worked out yourself.

Today you'll locate the first incorrect state change, practice the debugger commands that would show it, and design a regression case that keeps the fault from coming back.

## 1 · Choose the observation

A **print** shows the value you asked for when execution reached that line. If you guessed the wrong value to print, you have to edit the code and run it again. A **debugger** lets you pause and ask new questions about the current state without changing the code. In a normal Python 3.12 setup, `breakpoint()` calls a hook that starts **pdb** by default. A configured hook may choose a different debugger, and setting the environment variable `PYTHONBREAKPOINT=0` turns the pause off. Keep debugger commands on paper today.

At a pdb prompt, `list` shows nearby source and `p best` evaluates a name in the selected frame. A **frame** holds one active call's execution state: its local names and the line it is on. Use `step` to follow execution **into** a Python function call, or `next` to run the current line and stop at the next line of the **current** function. A stop at a line normally happens **before** that line executes.

**Predict.**

```quiz
The debugger is stopped at a line that calls a Python helper. With no other breakpoints set, how do `step` and `next` differ?
* `step` stops inside the helper; `next` runs the whole call and stops at the next line of the current function
- `next` stops inside the helper; `step` skips over it
- They do the same thing when there is only one call on the line
```

```quiz
pdb stops at the line `best = i`. Has `best` been updated yet?
* No: a stop at a line happens before the line runs
- Yes: pdb stops after each line runs
- It depends on whether you used `step` or `next`
```

## 2 · Catch the first bad update

The function takes a nonempty list of queue sizes and returns a zero-based index. Write the expected winner for each case before you trace. Then trace the code exactly as supplied, including its defect.

```python
def winner(sizes):
    best = 0
    for i in range(1, len(sizes)):
        if sizes[i] >= sizes[best]:
            best = i
    return best
for sizes in ([2, 8, 4], [8, 8, 4], [9]):
    print(winner(sizes))
```

The output is `1`, `1` and `0`. The first list selects index 1 correctly, because 8 is the largest. The tie in `[8, 8, 4]` also returns 1, even though index 0 arrived first and should win. The single entry returns 0, because `range(1, 1)` is empty and the loop body never runs. Starting the loop at 1 is intentional: index 0 is already the starting candidate.

The defect is the `>=`. When `sizes[i]` **equals** `sizes[best]`, the condition is true and a valid winner gets replaced. That assignment, at `i = 1` in the second list, is the first incorrect state change. Every line after it works correctly with a value that is already wrong.

**Predict.**

```quiz
What does `winner([5, 5, 5])` return?
* `2`
- `0`
- `1`
```

```quiz
Why does `winner([9])` return `0` without entering the loop?
* `range(1, 1)` is empty, so `best` keeps its starting value
- The loop raises `IndexError` and stops early
- `sizes[0] >= sizes[0]` is checked and is `True`
```

## 3 · Diagnose: pause only when it matters

Number the example starting at 1 on the `def` line, so `best = i` is line 5. In a paper session, type `break 5, sizes[i] == sizes[best]`. That is a **conditional breakpoint**: pdb pauses at line 5 only when the expression is true. Then type `continue` to run to the next stop. The first list never stops, because 8 is not equal to 2, so you'd see its `1` printed first. The stop comes in the second list. Record `i`, `best` and the two counts, then type `next` and print `best` again. A breakpoint on the `return` line alone would show only the final wrong answer: by then the update that caused it is in the past.

A **logpoint** records selected values and lets execution continue. Here is the same idea as a traced copy of the function:

```runbox
# Diagnosis: record each update of best, the way a logpoint would
def winner_traced(sizes):
    best = 0
    for i in range(1, len(sizes)):
        if sizes[i] >= sizes[best]:
            print("  update:", i, best, sizes[i], sizes[best])
            best = i
    return best
print(winner_traced([2, 8, 4]))
print(winner_traced([8, 8, 4]))
```

```output
  update: 1 0 8 2
1
  update: 1 0 8 8
1
```

Each `update:` line shows `i`, the old `best`, and the two counts compared. The first update is fine: 8 is larger than 2. The second update replaces index 0 with index 1 while both counts are 8, which is exactly the line the conditional breakpoint would stop on.

To manage breakpoints, type a plain `break` to list them. `disable 1` keeps breakpoint 1 but stops it from triggering, and `enable 1` turns it back on. `clear 1` removes it entirely. A temporary breakpoint made with `tbreak` removes itself after its first hit.

**Predict.**

```quiz
How do a temporary breakpoint and a disabled breakpoint differ?
* A temporary one deletes itself after its first hit; a disabled one stays listed but won't trigger until enabled
- A disabled one deletes itself after one hit; a temporary one stays forever
- Both are removed from the list immediately
```

```quiz
You want pdb to pause at line 5 only when a local `count` is zero. What do you type?
* `break 5, count == 0`
- `break 5` and then `p count == 0`
- `tbreak count == 0`
```

## 4 · Worked example: repair the policy

Change one comparison to preserve the earlier winner: `>` instead of `>=`. Then compare the two versions on six cases, including a three-way tie and a tie followed by a larger queue. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: one comparison, and tests that can tell
def original(sizes):
    best = 0
    for i in range(1, len(sizes)):
        if sizes[i] >= sizes[best]:
            best = i
    return best

def repaired(sizes):
    best = 0
    for i in range(1, len(sizes)):
        if sizes[i] > sizes[best]:
            best = i
    return best

cases = [([2, 8, 4], 1), ([9], 0), ([1, 2, 3], 2),
         ([8, 8, 4], 0), ([5, 5, 5], 0), ([5, 5, 7], 2)]
for sizes, expected in cases:
    print(sizes, expected, original(sizes), repaired(sizes))
distinct = [(s, e) for s, e in cases if len(set(s)) == len(s)]
print(len(distinct), all(original(s) == e for s, e in distinct))
```

```output
[2, 8, 4] 1 1 1
[9] 0 0 0
[1, 2, 3] 2 2 2
[8, 8, 4] 0 1 0
[5, 5, 5] 0 2 0
[5, 5, 7] 2 2 2
3 True
```

Each line shows the list, the expected index, the original's answer and the repaired answer. The repair matches every expected value. Only two cases **fail on the original**: `[8, 8, 4]` and `[5, 5, 5]`. Those are your regression tests. The case `[5, 5, 7]` passes on both versions: the original picks the wrong 5, but the larger 7 replaces it anyway. The last line is the warning. `len(set(s)) == len(s)` keeps only the lists with no repeated counts, and the original passes all three of them. A test suite with only distinct counts would never see this fault.

To verify, use a fresh run. At a pdb prompt, `return` runs until the current function returns, and `quit` leaves the debugger. `jump` changes which line runs next, but it can skip required setup and can't undo earlier assignments, so it's no substitute for rerunning the repaired code.

## 5 · Finding the first wrong update on one card

**Predict.**

```quiz
Which test input is the smallest one that exposes the tie fault?
* `[3, 3]`, expected index `0`
- `[3]`, expected index `0`
- `[3, 4]`, expected index `1`
```

| Tool or command | What it does | Use it when |
|---|---|---|
| `print` or a logpoint | records chosen values and keeps running | you already know what to watch |
| `break 5, condition` | pauses at line 5 only when the condition is true | the bad update happens on a rare case |
| `p name` | evaluates a name in the selected frame | you're paused and need a value |
| `step` / `next` | enters a call / stays in the current function | you choose how deep to follow |
| `disable` / `clear` / `tbreak` | silences / removes / one-shot breakpoint | you manage stops during a session |
| regression test | fails on the original, passes after repair | you want the fault to stay fixed |

The rule for the day: **find the first state change that goes wrong, not the last line that shows it, and keep a test that fails without the repair.**

**Independent practice** Give the smallest input that reveals the tie fault, its expected index and the first incorrect assignment. Then write two tests that fail on the original and pass after the repair, plus one that already passed and must keep passing. Explain in one sentence why a test containing only distinct counts would miss this fault.

## 6 · Exit ticket

In two or three sentences: **Give the smallest input that reveals the tie fault, its expected index and the first incorrect assignment. Name one command you would use to check the state immediately before that assignment.** Save your answer to `submissions/lesson_070_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Debugger commands](https://docs.python.org/3.12/library/pdb.html#debugger-commands) in the pdb documentation. Find the entries for `break` with a condition, `tbreak`, `disable` and `until`. Pairs with Sections 1 and 3.

**Coming up:** HW-027, the first threshold crossing, is due **{date:homework-HW-027}, 11:59 p.m. CT**; it uses today's boundary reasoning. On {date:class-L071}, continue with [Lesson 071: read the failure path](class_071.html).

Python 3.12 · Debugger commands | https://docs.python.org/3.12/library/pdb.html#debugger-commands
