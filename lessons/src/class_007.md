title: While Loops & Lists
week: 03
lesson: 007
duration: 30
meta: Python University · Week 3 · Lesson 007 · <span class="badge">30 min</span> <span class="badge">class 1 of 3</span>

Thu Dec 24, 2026, 8:30–9:00 p.m. CT. Prerequisites: Week 2 (`if`/`elif`/`else`, `and`/`or`/`not`, the `while` retry loop, `int()`/`input()`) and Week 1 (variables, strings, numbers). **Open-book. Predict first and trace each example.**

**What you'll be able to do after this lesson**

- Write a `while` loop that runs **while a condition is true**, and trace it by hand.
- Explain why a loop can run zero times or repeat indefinitely.
- Use a `while` loop with a **counter** to repeat work a known number of times.
- Create a **list**, read its items with `for` and by **index**, and change it with `.append()`.
- Combine both: a `while` loop that **processes items off a list one at a time** — a pattern real programs use to watch a stream of events.

## 0 · The scenario: the Meridian desk

**Meridian Utilities** is a small, fictional civilian security team that watches the network of a regional water and power utility. All names, numbers, and events in this course are **synthetic** — invented for practice, and not based on any real incident.

Today's task: their log watcher. Every minute, a new log line arrives: a timestamp and an **event code**. The team's rules of thumb:

- Codes `"ok"` — routine, no action.
- Codes `"warn"` or `"crit"` — something to flag.
- Any `"crit"` — the on-call engineer gets paged *immediately*.

By the end of class you'll have written a program that reads a batch of log lines from a list, counts what it saw, and decides who to alert — using only `while`, `if`, and lists. That is not a coincidence: it is exactly the shape of a lot of real monitoring software.

## 1 · The `while` loop, stated precisely

You met `while` in Pack 2 as a *retry* tool (Lesson 006). Today we use it for its full power. The contract is simple:

```
while <condition>:
    <body>
```

1. Check the condition.
2. If **True** → run the whole body, then go back to step 1.
3. If **False** → stop, and continue with the line after the body.

Three facts to hold onto: **(a)** the body may run *zero* times (condition False on the first check); **(b)** the condition is re-checked *before every* pass, so values that change inside the body can end the loop; **(c)** if nothing in the body ever changes the condition, the loop never ends — that is the **infinite loop** you met in Lesson 006, and `Ctrl+C` is still the escape hatch.

**Trace it by hand first** (write each value of `n` after each pass), then check:

```quiz w1 012
Start with `n = 0`. Trace `while n < 3: print(n); n = n + 1`. Which numbers print?
0 1 2|012
1 2 3|123
0 1 2 3|0123
```

```quiz w2 none
Start with `n = 5`. What does `while n < 3: print(n)` do?
Prints 5 once|5
Prints nothing|none
Repeats forever|forever
```

## 2 · The counter loop: repeat a known number of times

Suppose you must print a status banner **four** times. The pattern: start a counter, loop *while the counter is below the target*, increment it **inside** the body:

```
count = 0
while count < 4:
    print("watcher online")
    count = count + 1
print("done")
```

Trace it: `count` goes 0 → 1 → 2 → 3 → 4. The body runs when `count` is 0, 1, 2, 3 — **four passes** — and stops the moment `count` reaches 4. Notice the *path to False*: the increment line. Remove it and you have an infinite loop. Every counter loop must have one.

**Predict.**

```quiz c1 4
Start count at zero. Print count and add one each time while count is less than four. How many lines print?
3|3
4|4
5|5
```

```quiz c2 123
Start count at one. Print count and add one while `count <= 3`. Which numbers print?
1 2|12
1 2 3|123
1 2 3 4|1234
```

```quiz c3 forever
Start count at zero. The body of `while count < 4:` only prints count. What happens?
Stops after four lines|stops
Repeats until interrupted|forever
```

## 3 · Lists: a named, ordered collection

So far your data has been one variable at a time. Real programs hold **many values together**. A **list** is an ordered, changeable collection, written with square brackets:

```
colors = ["red", "green", "blue"]
nums = [3, 1, 4, 1, 5]
mixed = [1, "two", 3.0]   # a list may hold different types
```

Lists are **indexed from zero**, and you read or replace an item with square brackets. Negative indexes count from the end (`-1` is the last):

```
print(colors[0])    # red
print(colors[2])    # blue
print(colors[-1])   # blue  (last item)
colors[1] = "teal"  # replace item 1
print(colors)       # ['red', 'teal', 'blue']
```

Two built-ins you'll use constantly: `len(list)` gives the number of items, and `list.append(x)` adds `x` to the end:

```
print(len(nums))        # 5
nums.append(9)
print(nums)             # [3, 1, 4, 1, 5, 9]
```

**Predict.**

```quiz l1 20
Given `nums = [10, 20, 30]`, what does `print(nums[1])` display?
10|10
20|20
30|30
```

```quiz l2 30
Given `nums = [10, 20, 30]`, what does `print(nums[-1])` display?
10|10
30|30
```

```quiz l3 4
Start with `nums = [10, 20, 30]`. After `nums.append(40)`, what is `len(nums)`?
3|3
4|4
```

## 4 · `for`: the loop that hands you each item

Python's most common loop is `for`. It walks a list and hands you one item per pass — you never track an index yourself:

```
codes = ["ok", "warn", "ok", "crit"]
for code in codes:
    print("event:", code)
```

Output: `event: ok`, `event: warn`, `event: ok`, `event: crit`. The variable `code` takes on each value in turn. `for` is for "do this for *every* item"; `while` is for "do this *while some condition holds*". Today's scenario needs both.

**Trace it.**

```quiz f1 6
Set total to zero. For each n in `[1, 2, 3]` perform `total = total + n`. What is the final total?
3|3
6|6
123|123
```

```quiz f2 for
Which loop header assigns each element of codes directly to code?
`for code in codes:`|for
`while codes:`|while
```

## 5 · The while + list pattern: process items one at a time

Now the pattern that ties everything together. You have a list of items to **drain** — process every one, in order, and stop when the list is empty. The idiom: loop `while` the list is not empty, act on the first item, then remove it:

```
queue = ["ok", "warn", "ok", "crit"]
while queue:
    code = queue[0]          # look at the front item
    queue = queue[1:]        # remove it (a new, shorter list)
    print("processed:", code)
```

Why does it stop? Because every pass makes the list shorter, and **an empty list is False** in a condition — so `while queue` means "while there is still something in the list". (That "empty things are False" rule: empty list, empty string, `0`, `None` are all falsy; anything else is truthy.) You met it in Week 2 when `if name:` checked a string; lists follow the same rule.

**Trace it.**

```quiz wl1 ab
Start with `q = ["a", "b"]`. While q is nonempty, print its first item then set `q = q[1:]`. What prints?
a then b|ab
b then a|ba
Nothing|none
```

```quiz wl2 none
Set `q = []`. What does `while q: print("x")` display?
One x|once
Repeated x values|forever
Nothing|none
```

## 6 · Build the Meridian log watcher

The batch below is a synthetic minute of the utility's log — a timestamp and one code per line. Write a program that:

1. Drains the list with a `while` loop (the Section 5 idiom).
2. For each line: counts it; if the code is `"warn"` or `"crit"`, adds it to an `alerts` list; if it is `"crit"`, prints `PAGE on-call` right away.
3. After the loop: prints how many lines it saw and how many alerts were logged.

```runbox
# Worked example — Meridian log watcher
log = ["09:00 ok", "09:01 warn", "09:02 ok", "09:03 crit"]
alerts = []
seen = 0

while log:
    line = log[0]
    log = log[1:]
    seen = seen + 1
    code = line.split(" ")[1]
    if code == "warn" or code == "crit":
        alerts.append(code)
    if code == "crit":
        print("PAGE on-call")

print("lines seen:", seen)
print("alerts logged:", len(alerts))
```

*Expected output: `PAGE on-call` on one line, then `lines seen: 4` and `alerts logged: 2`. (`str.split(" ")` — new in Week 3 — splits a string into a list of words; `[1]` picks the second word. If it feels like magic, that's fine: you'll have it properly next class.)*

**Independent practice** · Change the log to contain just two routine entries. Predict both totals, then write the loop again from memory without using the completed example.

## 7 · Exit ticket

In two or three sentences: **How does a `while` loop that drains a list know when to stop, and why must every `while` loop have a "path to False"?** Save your answer to `submissions/lesson_007_exit.txt`.

## 8 · Before next class

**Reading** · Allow 10 minutes. Trace the `while` example in [First Steps Towards Programming](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming) and review [Lists](https://docs.python.org/3/tutorial/introduction.html#lists). References checked Dec 17, 2026.

**Schedule** · L008 meets Mon Dec 28 and L009 meets Tue Dec 29. HW-004 is due Thu Dec 31 by 11:59 p.m. CT. Take the lab on Sat Jan 9, 2027 and the quiz afterward. Leave Sunday clear.
