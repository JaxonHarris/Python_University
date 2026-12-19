# Pack 5 quiz · Collections

**Sat Jan 23, 2027 after the lab · 30 minutes · Closed-book**

Use a separate sheet or `quiz_week_05_answers.md`. Close notes and browser
tabs. No interpreter, internet or AI. Set a timer and answer all ten by hand.
Show your reasoning for each answer. Each question earns one point for
the result and one for the explanation. Each snippet starts fresh.

### Q1. Shared cart

What does the last line print? How many list objects are involved?

```python
a = ["P"]
b = a
b.append("Q")
print(a)
```

### Q2. New binding

Predict the two printed lists. Which statement changes what b refers to?

```python
a = ["P"]
b = a
b = ["Q"]
print(a, b)
```

### Q3. Two levels

What does the last line print? Identify which list was copied.

```python
a = [["P"], ["Q"]]
b = a.copy()
b[0].append("R")
b[1] = ["S"]
print(a)
```

### Q4. One item

Give the length and type of each value. Explain the punctuation that matters.

```python
x = ("East")
y = ("East",)
```

### Q5. Record shape

What happens at `book, site = ("Z1", "North", 2)`? Rewrite the line to
retain all three values under separate, descriptive names.

### Q6. Two kinds of change

Given `scan = ("B1", ["North"])`, consider the statements independently.
Which succeeds and which raises an error? Explain each.

```python
scan[0] = "B2"
scan[1].append("West")
```

### Q7. Two counts

Predict the output and explain why the counts differ.

```python
log = ["T", "T", "S", "T"]
seen = set(log)
seen.add("S")
print(len(log), len(seen))
```

### Q8. Direction

Given `expected = {"A", "B", "C"}` and `seen = {"B", "D"}`, write the
members of `expected & seen`, `expected - seen` and `seen - expected`.
Which result would you investigate for missing books?

### Q9. Stable order

A colleague prints `list(set(scans))` to show the first appearance of each
ID. Explain what information the conversion loses and describe how to
preserve first appearance while still checking membership with a set.

### Q10. Write a filter

Write a function that accepts a list of (book, branch) pairs and returns
the set of distinct book IDs scanned at East. Explain what your function
returns when every record belongs to West.

Stop when the timer rings. Submit the complete answer sheet as one attempt.
