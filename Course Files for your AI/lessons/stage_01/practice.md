# Stage 1 practice assessment | Foundations

**30 minutes · Closed-book · 10 questions · 100 points**

This is ungraded practice for after the Stage 1 project. Use a blank sheet of
paper. No Python, notes, AI or outside help. Start a 30-minute timer, answer in
order by question ID and stop when it rings. Then compare your answers with the
answer key, which is part of the key on your Stage 1 project's results page. Each
item is worth six points for the result or code and four for the reasoning. This
original course assessment is independent of any official exam.

### S1-01 · Arithmetic

What value and type does `2 + 3 * 4 / 2` produce in Python 3?
Explain the order of operations and the role of division.

### S1-02 · Input

A user enters 7 at the prompt in `n = input("Count? ")`. What would
`print(n * 2)` display? Rewrite the print line to double the number and
explain why your change works.

### S1-03 · Branches

Which word prints? What would change if you moved the equality check
above the first comparison and made the original first check an elif?

```python
hours = 15
if hours >= 15:
    print("review")
elif hours == 15:
    print("limit")
else:
    print("below")
```

### S1-04 · Boolean logic

A request may proceed only when a badge is valid and either a supervisor
or a delegate is present. Write an expression using the Boolean variables
`valid`, `supervisor` and `delegate`. Explain the result for a delegate
with an invalid badge and no supervisor.

### S1-05 · Loop trace

Give the final values of both variables. Show their values after each pass.

```python
i = 1
total = 0
while i < 6:
    total = total + i
    i = i + 2
```

### S1-06 · Loop control

Which names print, in order? Explain the different effects of the two
control statements.

```python
for name in ["Ren", "skip", "Dee", "stop", "Ali"]:
    if name == "skip":
        continue
    if name == "stop":
        break
    print(name)
```

### S1-07 · Lookups

Given `rooms = {"A": 0, "B": 4}`, predict the results of
`rooms.get("A", 9)` and `rooms.get("C", 9)`. What happens if you use
`rooms["C"]` instead? Explain why a stored zero matters here.

### S1-08 · Function scope

What prints on each line? Explain which binding of seats changes.

```python
seats = 8
def reserve(seats):
    seats = seats - 1
    return seats

print(reserve(seats))
print(seats)
```

### S1-09 · Files

A file contains exactly `"old\n"`. Show its exact final text using
`\n` for newlines. Explain both file modes.

```python
with open("note.txt", "w") as note:
    note.write("new")
with open("note.txt", "a") as note:
    note.write(" shift\n")
```

### S1-10 · Write and check

Write a function named `needs_room` that takes a headcount and returns
True only when the headcount exceeds 20. Choose two inputs that distinguish
the intended rule from a rule using >=. Give the expected result for each
and identify the one that exposes the mistake.
