# Pack 6 quiz · Branch reporting

**Saturday, Jan 23, 2027 after the lab · 30 minutes · Closed-book**

Use a blank sheet or `quiz_week_06_answers.md`. Close the lesson, notes
and browser. No interpreter, internet or AI. Set a 30-minute timer and
answer every question independently. Give the result or code and explain
your reasoning for one point each. Each snippet starts fresh.

### Q1. Missing or zero

Predict both lines. Explain why the membership tests matter.

```python
d = {"A": 0}
print(d.get("A", 0), d.get("B", 0))
print("A" in d, "B" in d)
```

### Q2. Trace three deliveries

Give the contents of totals after each pass. What change would count
deliveries instead of loans?

```python
totals = {}
for name, n in [("W", 3), ("E", 1), ("W", 2)]:
    totals[name] = totals.get(name, 0) + n
```

### Q3. A disappearing branch

A student puts `totals = {}` inside the loop at the start of each pass
in Q2. What final dictionary results, and why?

### Q4. Filter and transform

Predict the list and describe when the multiplication takes place.

```python
print([n * 3 for n in [2, 0, 4, 2] if n >= 2])
```

### Q5. Repeated key

What does this print? Why is the result unsuitable for computing a total?

```python
rows = [("Blue", 6), ("Blue", 0)]
print({k: v for k, v in rows})
```

### Q6. Select the small branches

Write one dictionary comprehension using `totals.items()` that retains
only sites with totals strictly below 4, preserving their amounts.
Describe what happens to an amount of 4.

### Q7. Count the fields

A line reads `"Bay|2|3\n"`. Explain the result of calling
`line.strip().split("|")` and the check needed before unpacking two fields.

### Q8. Validate a quantity

For a field stripped of surrounding whitespace, apply the rule of one
to three decimal digits. Classify `"007"`, `"-2"`, `""` and `"1000"`.
Explain why the conversion belongs after the check.

### Q9. Write the report again

A script regenerates the entire summary each evening. Explain what would
happen on a second run using append mode with identical input. Write a
context-manager header that replaces `summary.txt` using UTF-8.

### Q10. Limit the disclosure

A damaged row contains a person's name instead of an approved branch.
Describe two specific decisions that keep it out of the exported summary
while still giving the manager evidence of a data-quality problem.

Stop at the timer and submit your complete answer sheet as one attempt.
