# Pack 12 quiz · Typed reports and tests

**After the Pack 12 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. Annotate a function named visits that takes a list of strings and returns a dictionary of string keys and integer counts. Explain the return hint.

Answer ____________________

### Q2. Predict `repeat("3")` for the function below. Explain how the hint affects execution.

```python
def repeat(n: int) -> int:
    return n * 2
```

Answer ____________________

### Q3. Give an example of a `list[list[str]]` that fails when a loop unpacks each row into two variables. Why does the hint permit it?

Answer ____________________

### Q4. A parser must accept integer strings 1 through 5 inclusive. Give four inputs immediately around its two boundaries and their expected outcomes.

Answer ____________________

### Q5. In a TestCase method, write an assertion that checks `parse("5")` returns a value equal to 5. Why would a truth check be weaker?

Answer ____________________

### Q6. Write a context manager assertion for `parse("6")` raising ValueError. What happens if the function returns None instead?

Answer ____________________

### Q7. The default unittest runner finds zero tests in a TestCase with methods `check_zero` and `check_one`. What change should you make and how will you verify discovery?

Answer ____________________

### Q8. A CSV reader sees `"Lake, West",2`. Give the fields and explain why splitting on every comma would change the record.

Answer ____________________

### Q9. Sum valid rows by ID, skipping invalid quantities. Rank by decreasing total, preserving first valid appearance on ties. Give the ordered pairs and rejection count for `Z,bad`, `A,2`, `Z,1`, `Z,1`.

Answer ____________________

### Q10. A teammate uses binary search by ID on a list sorted by descending request count. Give an example where this can miss an existing ID and suggest a reliable alternative.

Answer ____________________
