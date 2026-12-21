---
format: deep
recall-answer: Before every pass, including the very first. If the condition is `False` the first time, the body never runs at all.
recall-check: ["before|each|every|start"]
prereq: Pack 2 (`if` / `elif` / `else`, `and` / `or` / `not`, the `while` retry loop, `int()` and `input()`) and Pack 1 (variables, strings, numbers).
---
**What you'll be able to do after this lesson**

- Write a `while` loop and trace it by hand.
- Explain why a loop might run zero times, or never stop.
- Use a **counter** to repeat something a set number of times.
- Make a **list**, read its items by position, and add to it with `.append()`.
- Use a `for` loop to handle every item in a list.
- Combine them: a loop that works through a list one item at a time.

**Recall · 2 minutes** When does a `while` loop check its condition?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: a log watcher

Many programs watch a stream of events and react to them. Today's example is a made-up water utility. (All names and events in this course are invented for practice.) Every minute its system writes one **event code** to a log:

- `"ok"`: everything normal, do nothing.
- `"warn"` or `"crit"` (critical): something to flag.
- Any `"crit"`: call the engineer on duty right away.

By the end of class you'll write a program that reads a batch of codes, counts them, and decides who to alert, using only `while`, `if` and lists.

## 1 · The `while` loop, step by step

You met `while` in Lesson 006 as a way to ask again. Here's exactly how it works:

```python
while <condition>:
    <body>
```

- Check the condition.
- If it's `True`, run the whole body, then go back and check again.
- If it's `False`, skip the body and carry on with the next line after the loop.

Three facts to remember:

- The body might run **zero** times, if the condition is `False` the first time.
- The condition is checked again **before every pass**, so a value that changes inside the body can end the loop.
- If nothing in the body ever changes the condition, the loop never ends. That's an **infinite loop** (Lesson 006). The Stop button ends it.

**Trace it by hand first** (write `n` down after each pass), then check:

```quiz
Start with `n = 0`. Trace `while n < 3: print(n); n = n + 1`. Which numbers print?
- 1 2 3
* 0 1 2
- 0 1 2 3
? It prints 0, 1 and 2. When n becomes 3, the check `3 < 3` is False and the loop stops.
```

```quiz
Start with `n = 5`. What does `while n < 3: print(n)` do?
- Prints 5 once
- Repeats forever
* Prints nothing
? `5 < 3` is False on the very first check, so the body never runs.
```

## 2 · The counter loop: repeat a set number of times

To print a message **four** times, use a **counter**: a variable that counts the passes. Start it at 0, loop while it's below 4, and add 1 **inside** the body:

```python
count = 0
while count < 4:
    print("watcher online")
    count = count + 1
print("done")
```

Trace it: `count` goes 0, 1, 2, 3, 4. The body runs when `count` is 0, 1, 2 and 3: **four times**. It stops when `count` reaches 4. The line `count = count + 1` is what eventually makes the condition `False`. Delete it and the loop never ends. Every counter loop needs one.

**Predict.**

```quiz
Start count at zero. Print count and add one each time while count is less than four. How many lines print?
- 3
- 5
* 4
```

```quiz
Start count at one. Print count and add one while `count <= 3`. Which numbers print?
* 1 2 3
- 1 2
- 1 2 3 4
? `<=` includes 3, so 3 prints. Then count is 4 and `4 <= 3` is False.
```

```quiz
Start count at zero. The body of `while count < 4:` only prints count. What happens?
- Stops after four lines
* Repeats until you stop it
? Nothing changes `count`, so `count < 4` stays True.
```

## 3 · Lists: many values under one name

So far each variable has held one value. A **list** holds many values in order, inside square brackets, separated by commas:

```python
colors = ["red", "green", "blue"]
nums = [3, 1, 4, 1, 5]
mixed = [1, "two", 3.0]   # a list may hold different types
```

Each item has a position number called its **index**. Python counts positions **from 0**, so the first item is at index 0. Write the index in square brackets to read an item, or to replace it. Negative indexes count from the end: `-1` is the last item.

```python
print(colors[0])    # red
print(colors[2])    # blue
print(colors[-1])   # blue  (last item)
colors[1] = "teal"  # replace item 1
print(colors)       # ['red', 'teal', 'blue']
```

Two tools you'll use all the time:

- `len(...)` gives the number of items.
- `.append(...)` adds an item to the end. It's a **method**: an action that belongs to the list, written after a dot.

```python
print(len(nums))        # 5
nums.append(9)
print(nums)             # [3, 1, 4, 1, 5, 9]
```

**Predict.**

```quiz
Given `nums = [10, 20, 30]`, what does `print(nums[1])` display?
- 10
* 20
- 30
? Index 1 is the second item, because counting starts at 0.
```

```quiz
Given `nums = [10, 20, 30]`, what does `print(nums[-1])` display?
- 10
* 30
? -1 means the last item.
```

```quiz
Start with `nums = [10, 20, 30]`. After `nums.append(40)`, what is `len(nums)`?
* 4
- 3
```

## 4 · `for`: a loop that hands you each item

Python's most common loop is `for`. It goes through a list and gives you one item per pass. You don't have to keep track of positions:

```python
codes = ["ok", "warn", "ok", "crit"]
for code in codes:
    print("event:", code)
```

The output is `event: ok`, `event: warn`, `event: ok`, `event: crit`, each on its own line. On each pass, the name `code` points to the next item. Use `for` when you want to do something **for every item**. Use `while` when you want to repeat **while a condition holds**. Today's project needs both.

**Trace it.**

```quiz
Set total to zero. For each n in `[1, 2, 3]` do `total = total + n`. What is the final total?
- 3
- 123
* 6
? 0 + 1 = 1, then 1 + 2 = 3, then 3 + 3 = 6.
```

```quiz
Which loop line gives you each item of codes, one at a time, as `code`?
* `for code in codes:`
- `while codes:`
```

## 5 · Working through a list one item at a time

Sometimes you want to **use up** a list: handle the first item, remove it, and repeat until nothing is left. Here's how:

```python
queue = ["ok", "warn", "ok", "crit"]
while queue:
    code = queue[0]          # look at the front item
    queue = queue[1:]        # remove it (a new, shorter list)
    print("processed:", code)
```

Two new things here:

- `queue[1:]` is a **slice**: everything from index 1 to the end. In other words, the list without its first item. `queue = queue[1:]` points `queue` at that shorter list.
- `while queue:` uses the list itself as the condition. Python treats an **empty** list as `False` and a list with anything in it as `True`. So `while queue:` means "while there's still something in the list". The same goes for strings: `""` (empty) counts as `False`, and so do `0` and `None`.

Each pass makes the list one item shorter, so it eventually becomes empty and the loop stops.

**Trace it.**

```quiz
Start with `q = ["a", "b"]`. While q isn't empty, print its first item then set `q = q[1:]`. What prints?
* a then b
- b then a
- Nothing
```

```quiz
Set `q = []`. What does `while q: print("x")` display?
- One x
* Nothing
- x forever
? An empty list counts as False, so the body never runs.
```

## 6 · Build the log watcher

Here's one minute of the utility's log, one code per item. Write a program that:

- works through the list with the Section 5 loop;
- for each code: counts it, adds it to an `alerts` list if it's `"warn"` or `"crit"`, and prints `PAGE on-call` right away if it's `"crit"`;
- after the loop, prints how many codes it saw and how many alerts it logged.

```runbox
# Worked example: the log watcher
log = ["ok", "warn", "ok", "crit"]
alerts = []
seen = 0

while log:
    code = log[0]
    log = log[1:]
    seen = seen + 1
    if code == "warn" or code == "crit":
        alerts.append(code)
    if code == "crit":
        print("PAGE on-call")

print("codes seen:", seen)
print("alerts logged:", len(alerts))
```

```output
PAGE on-call
codes seen: 4
alerts logged: 2
```

`alerts = []` starts an **empty list** that the loop fills up. `seen` is a counter, just like Section 2.

**Independent practice** Change the log so it holds just two `"ok"` codes. Predict both totals, then write the loop again from memory without looking at the example.

## 7 · Exit ticket

In two or three sentences: **How does a `while` loop that uses up a list know when to stop? Why does every `while` loop need something inside it that eventually makes the condition `False`?** Save your answer to `submissions/lesson_007_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 10 minutes): trace the `while` example in [First Steps Towards Programming](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming), then read [Lists](https://docs.python.org/3/tutorial/introduction.html#lists).

**Coming up:** On {date:class-L008}, continue with [Lesson 008: for loops, range() and string methods](class_008.html). HW-004 is due **{date:homework-HW-004}, 11:59 p.m. CT**. The Pack 3 lab and quiz are on {date:lab-Week-3}.

Python Tutorial · Lists | https://docs.python.org/3/tutorial/introduction.html#lists
