# Pack 8 quiz · Sorting and recursion

**After the Pack 8 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Snippets start fresh unless a question explicitly refers back to an earlier one.

### Q1. Preserve a list

Predict both lines. Explain which operation created a new list.

```python
original = [5, 2, 5]
ordered = sorted(original)
ordered.append(9)
print(original)
print(ordered)
```

### Q2. Two names

Predict both lines and explain why alias shows that order.

```python
a = [9, 2, 6]
alias = a
result = a.sort()
print(result)
print(alias)
```

### Q3. Numeric labels

What order does `sorted(["9", "12", "2"])` produce? Write an expression
that orders the original strings by numeric value, keeping the strings.

### Q4. Keys

A function `days(row)` returns the wait in days. Explain the error in
`sorted(queue, key=days())` and rewrite the call.

### Q5. Stability

List the ticket IDs in result order. What keeps equal waits in that order?

```python
def wait(row):
    return row[1]
rows = [("X", 4), ("D", 1), ("A", 4), ("C", 5)]
result = sorted(rows, key=wait, reverse=True)
```

### Q6. A second field

A report must sort first by branch name ascending, then by ticket ID
ascending. For rows shaped (ticket, branch), write a named key function
and explain which field breaks a branch tie.

### Q7. Trace the subtotal

Give the n values in call order and the totals in return order.

```python
def total(values, n):
    if n == 0:
        return 0
    return total(values, n - 1) + values[n - 1]
print(total([2, 6, 11], 2))
```

### Q8. Missing progress

In Q7 the recursive call changes to `total(values, n)`. Explain what
happens for n equal to 2. Do not run it.

### Q9. Index boundary

In Q7 suppose only `values[n - 1]` changes to `values[n]`. What goes
wrong when n starts at the length of a nonempty list? Give a one-item case.

### Q10. Operational choice

A loop and a recursive function both add one quantity per record.
Compare their work and extra storage as the list grows. Which would you
choose for a very long queue, and why?

Stop at the timer and submit the complete answer sheet.
