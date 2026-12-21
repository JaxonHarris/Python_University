---
format: deep
recall-answer: `"  Hi ".strip()` gives `"Hi"`. `.strip()` removes spaces from both ends and gives back a new string; the original is unchanged.
recall-check: ["Hi"]
prereq: Lesson 008 (`for` loops, `range()`, string methods) and Pack 2 (`if` / `elif` / `else`, `in` / `not in`).
---
**What you'll be able to do after this lesson**

- Use `break` to stop a loop early, and `continue` to skip just one pass.
- Trace a loop with `break` and `continue` by hand.
- Split a line of text into pieces with `.split()`, and test its start with `.startswith()`.
- Make a **dictionary** and look up values by name with `d[key]`.
- Look things up safely with `in` and `.get()`.
- Loop over a dictionary's keys and values, together or separately.

**Recall · 2 minutes** What does `"  Hi ".strip()` give back?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 0 · Today's project: an incident report

Back at the made-up water utility. Today's job is the **incident log**: a list of log lines in time order. The rules:

- Print the routine lines (they start with `info`).
- Skip the `warn` lines without printing them. They're noise for this report, but keep going.
- The moment a `crit` (critical) line appears, **stop**. The engineer on duty takes over from there.

Then there's a **user list** that matches each username to an access level (`"admin"`, `"operator"` or `"viewer"`). The report looks up each user, and prints `no access` for anyone who isn't on the list, instead of crashing.

## 1 · `break` and `continue`

These two words go inside a loop's body and change what happens on the current pass:

| Word | What it does | What happens next |
|---|---|---|
| `break` | stops the loop right away | Python jumps to the first line after the loop |
| `continue` | skips the rest of this pass | the loop moves on to the next item |

`break` is perfect for searching: keep going until you find what you want, then stop. `continue` is for skipping items you don't care about.

**Trace it by hand first**, then check:

```quiz
`for i in range(6):` if `i == 4`: `break`, otherwise `print(i)`. What prints, in order?
- 0 1 2 3 4
- 0 1 2 3 4 5
* 0 1 2 3
? The loop stops when `i` is 4, before printing it.
```

```quiz
`for i in range(5):` if `i == 2`: `continue`, then `print(i)`. What prints, in order?
- 0 1
* 0 1 3 4
- 0 1 2 3 4
? Only the pass where `i` is 2 is skipped. The loop keeps going.
```

## 2 · Two more string methods: `.split()` and `.startswith()`

Log lines are text, and you often need just part of one.

- `.split(sep)` cuts a string into a **list** of pieces wherever `sep` appears. With nothing in the brackets, it splits on spaces.
- `.startswith(text)` gives `True` if the string begins with `text`.

```python
line = "pump 11, sector 2"
print(line.split(", "))         # ['pump 11', 'sector 2']
print("info: all good".split()) # ['info:', 'all', 'good']
print("crit: fire".startswith("crit"))   # True
```

**Predict.**

```quiz
What does `"a,b,c".split(",")` give?
- `"abc"`
* `['a', 'b', 'c']`
- `['a,b,c']`
? It cuts the text at every comma and gives a list of the pieces.
```

```quiz
What does `"warn: low".startswith("info")` give?
* False
- True
```

## 3 · Dictionaries: look things up by name

A **dictionary** stores pairs: a **key** (the name you look up) and its **value** (what you get back). Make one with curly brackets `{ }`, writing `key: value` pairs separated by commas. Look up a value by putting its key in square brackets:

```python
priv = {"alice": "operator", "bob": "viewer"}
print(priv["alice"])   # operator
```

Three facts:

- Keys are usually strings, and each key appears only once. If you write the same key twice, the last value wins.
- `d[key]` with a key that isn't there causes a `KeyError`. Section 4 shows how to avoid that.
- A list finds items by **position** (0, 1, 2…). A dictionary finds them by **name**. That's the whole point of a dictionary.

**Predict.**

```quiz
`d = {"a": 1, "b": 2}` then `print(d["b"])`. What prints?
- b
* 2
- {"b": 2}
? 2 is the value stored under the key "b".
```

```quiz
`d = {"a": 1}` then `print(d["z"])`. What happens?
- Prints `None`
- Prints nothing
* A `KeyError`
? "z" isn't a key in `d`.
```

```quiz
`d = {"x": 1}`, then `d["x"] = 2`, then `print(d["x"])`. What prints?
* 2
- 1
- An error
? Assigning to a key that already exists replaces its value.
```

## 4 · Safe lookups: `in` and `.get()`

Two ways to avoid a `KeyError`:

- `"key" in d` gives `True` if the dictionary has that key. (It checks keys, not values.)
- `d.get(key, default)` gives the value if the key exists, or your `default` if it doesn't. No crash.

```python
priv = {"alice": "operator"}
print("bob" in priv)              # False
print(priv.get("alice"))          # operator
print(priv.get("bob", "no access"))   # no access
```

**Predict.**

```quiz
`d = {"a": 1}` then `print(d.get("a", 99))`. What prints?
- 99
* 1
- 1 99
? The key exists, so the default isn't used.
```

```quiz
`d = {"a": 1}` then `print(d.get("z", 99))`. What prints?
- An error
- None
* 99
? The key is missing, so you get the default.
```

```quiz
`d = {"a": 1, "b": 2}` then `print("b" in d)`. What prints?
* True
- False
- 2
? `in` checks the keys, and "b" is a key.
```

## 5 · Looping over a dictionary

Two methods give you the two halves of a dictionary:

| Method | Gives you | For `{"alice": 1, "bob": 2}` |
|---|---|---|
| `d.keys()` | every key | `alice`, `bob` |
| `d.values()` | every value | `1`, `2` |
| `d.items()` | every key with its value | `alice 1`, `bob 2` |

Use them in a `for` loop to do something with every entry. Items come out in the order they were added. With `.items()`, give the loop two names, one for the key and one for the value:

```python
ages = {"alice": 30, "bob": 25}
for name, age in ages.items():
    print(name, age)
```

This prints `alice 30` then `bob 25`. Each pass hands out one key and its value.

```quiz
`d = {"a": 1, "b": 2}` then `for k in d.keys(): print(k)`. What prints, in order?
- 1 then 2
* a then b
```

## 6 · The incident report

Write a program that:

- goes through the log with a `for` loop;
- if a line starts with `"crit"`, prints `STOP:` and the line, then `break`s;
- if a line starts with `"warn"`, `continue`s (skips it);
- otherwise prints the line;
- then looks up each user with `priv.get(u, "no access")`.

```runbox
# Worked example — Meridian incident report
log = [
    "info: meter 42 back online",
    "warn: voltage dip in sector 7",
    "info: nightly backup finished",
    "crit: unauthorized admin login at gate 3",
    "info: routine sweep complete",
]
for line in log:
    if line.startswith("crit"):
        print("STOP:", line)
        break
    if line.startswith("warn"):
        continue
    print(line)

priv = {"alice": "operator", "bob": "viewer", "dana": "admin"}
users = ["alice", "carol", "bob", "eve"]
for u in users:
    print(u, priv.get(u, "no access"))
```

```output
info: meter 42 back online
info: nightly backup finished
STOP: crit: unauthorized admin login at gate 3
alice operator
carol no access
bob viewer
eve no access
```

A list can be written across several lines, as `log` is here. Python knows the list isn't finished until it reaches the closing `]`. Notice that `info: routine sweep complete` never prints: the `break` stopped the loop before it got there.

**Independent practice** Write your own log of five lines: two `warn` lines, then a `crit` line, then an `info` line last. Predict exactly what your loop prints, then check. Explain in one sentence why the last line never prints.

## 7 · Exit ticket

In two or three sentences: **When would you use `break` instead of letting the loop finish? Why is `d.get(key, default)` safer than `d[key]` when you aren't sure the key exists?** Save your answer to `submissions/lesson_009_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 20 minutes): from the Python tutorial, **4.4 break and continue Statements** at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements), then **5.5 Dictionaries** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#dictionaries).

**Coming up:** HW-004 is due **{date:homework-HW-004}, 11:59 p.m. CT**. On {date:lab-Week-3}, do the Pack 3 lab, then take the Pack 3 quiz. On {date:class-L010}, Pack 4 starts with [Lesson 010: reading files](../week_04/class_010.html).

Python Tutorial · break and continue Statements | https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements
