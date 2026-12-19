# Pack 5 Quiz · Lists, tuples and sets

**Saturday, Jan 16, 2027 · After the Pack 5 lab**  
**10 questions · 30 minutes · Timed · Closed-book**

Copy this quiz into `submissions/quiz_week_05_answers.md` and leave the original
unchanged. Close your notes, lesson files, lab and browser tabs. Use no internet,
AI or Python interpreter. You may use scratch paper for name → object diagrams.

Set a 30-minute timer and start it before reading Q1. Answer all ten questions
in your copy. Expand the answer spaces as needed. Trace code by hand and show
your reasoning briefly. Each snippet starts fresh. Each question earns one point
for the result and one for the explanation. Stop writing when the timer ends and
submit the complete answer sheet as one attempt.

## Lists, aliases and copies · 9 minutes

### Q1. Shared cart

What does the last line print? How many list objects are involved?

```python
a = ["P"]
b = a
b.append("Q")
print(a)
```

```text
Output —
List objects —
Reason —
```

### Q2. New binding

Predict the two printed lists. Which statement changes what `b` refers to?

```python
a = ["P"]
b = a
b = ["Q"]
print(a, b)
```

```text
Output —
Statement —
```

### Q3. Two levels

What does the last line print? Identify which list was copied and which lists
are still shared.

```python
a = [["P"], ["Q"]]
b = a.copy()
b[0].append("R")
b[1] = ["S"]
print(a)
```

```text
Output —
Copied —
Shared —
```

## Tuples and unpacking · 9 minutes

### Q4. One item

Give the length and type of each value. Explain the punctuation that matters.

```python
x = ("East")
y = ("East",)
```

**x** — length ______ type ______  
**y** — length ______ type ______  
**Reason** ________________________________________________

### Q5. Record shape

What happens at `book, site = ("Z1", "North", 2)`? Rewrite the line to
retain all three values under separate, descriptive names.

**What happens** __________________________________________

```python
# Your rewritten line
```

### Q6. Two kinds of change

Given `scan = ("B1", ["North"])`, consider the statements independently.
Which succeeds and which raises an error? Explain each.

```python
scan[0] = "B2"
scan[1].append("West")
```

**First statement** _______________________________________  
**Second statement** ______________________________________

## Sets and reconciliation · 12 minutes

### Q7. Two counts

Predict the output and explain why the counts differ.

```python
log = ["T", "T", "S", "T"]
seen = set(log)
seen.add("S")
print(len(log), len(seen))
```

```text
Output —
Reason —
```

### Q8. Direction

Given `expected = {"A", "B", "C"}` and `seen = {"B", "D"}`, write the
members of `expected & seen`, `expected - seen` and `seen - expected`.
Which result would you investigate for missing books?

**expected & seen** _______________________________________  
**expected - seen** _______________________________________  
**seen - expected** _______________________________________  
**Investigate** ___________________________________________

### Q9. Stable order

A colleague prints `list(set(scans))` to show the first appearance of each
ID. Explain what information the conversion loses and describe how to
preserve first appearance while still checking membership with a set.

**Lost** __________________________________________________  
**Fix** ___________________________________________________

### Q10. Write a filter

Write a function that accepts a list of `(book, branch)` pairs and returns
the set of distinct book IDs scanned at East. Explain what your function
returns when every record belongs to West.

```python
# Your function
```

**All-West result** _______________________________________

Stop when the timer rings. Submit the complete answer sheet as one attempt.
