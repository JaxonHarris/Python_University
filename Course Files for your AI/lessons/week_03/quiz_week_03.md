# Pack 3 quiz

**After the Pack 3 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

**Q1.** Trace and answer: what does this print, and in what order? Show your
reasoning (at least one sentence about when the loop stops).
```python
i = 0
while i < 5:
    if i == 2:
        break
    print(i)
    i = i + 1
```

**Q2.** What does this print, in order? Explain in one sentence why.
```python
for i in range(3):
    print(i)
for i in range(1, 4):
    print(i)
```

**Q3.** Trace and answer: what does this print, in order?
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

**Q4.** What does this print? What happens, and why, on the second `print` line?
```python
d = {"a": 1, "b": 2}
print(d["b"])
print(d["z"])
```

**Q5.** What does each line print?
```python
d = {"a": 1}
print(d.get("a", 99))
print(d.get("z", 99))
print("z" in d)
```

**Q6.** What does this print, in order?
```python
d = {"a": 1, "b": 2}
for k, v in d.items():
    print(k, v)
```

**Q7.** What is the value of `d["x"]` after these two lines, and why?
```python
d = {"x": 1}
d["x"] = 2
```

**Q8.** Write the one-line lookup that prints the value stored under key `u` in
dictionary `priv`, or prints `"no access"` if `u` is not a key of `priv` —
without crashing and without an `if`.

**Q9.** The Meridian team scans a log with this pattern:
```python
for line in log:
    if line.startswith("crit"):
        print("STOP:", line)
        break
    if line.startswith("warn"):
        continue
    print(line)
```
In two or three sentences: when would you use `break` instead of just letting
the loop finish, and what does the `continue` line do to the scan?

**Q10.** In one or two sentences each: (a) How is a list different from a
dictionary in how you address its contents? (b) When would you choose a
dictionary over a list to store data, and why?
