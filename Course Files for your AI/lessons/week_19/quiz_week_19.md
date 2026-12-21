# Pack 19 quiz · Code review and coverage

**After the Pack 19 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. Is an 82-character Python statement automatically invalid? Explain the PEP 8 recommendation.

Answer and reason ______________________________________

### Q2. Why could renaming a public parameter break a caller even when the positional behavior stays the same?

Answer and reason ______________________________________

Use this fixed sample for Q3–6. Count the first def as line 1.

```python
def total():
    count = 2
    """Return the count."""
    return count
def _draft():
    pass
class Desk:
    def show(self):
        return label
```

### Q3. What is total.__doc__ under ordinary execution?

Answer and reason ______________________________________

### Q4. Which line numbers would a rule flag if it checks only public top-level ordinary functions for missing docstrings? Ignore names beginning with an underscore.

Answer and reason ______________________________________

### Q5. Does ast.parse call show or resolve label? What does it produce for this sample?

Answer and reason ______________________________________

### Q6. What could happen if Desk().show() is later called with no label binding? Would the rule from Q4 detect that?

Answer and reason ______________________________________

Use this function for Q7–10. The rule promises an extra day for a count of at least four. Count only the four executable lines inside the function and the two possible outcomes of the if.

```python
def days(count):
    result = 1
    if count >= 4:
        result += 1
    return result
```

### Q7. For days(8) alone, how many of the four lines execute and how many decision outcomes occur?

Answer and reason ______________________________________

### Q8. Name one extra input that completes decision coverage after days(8). Give the expected return value.

Answer and reason ______________________________________

### Q9. Would checking only counts 1 and 8 catch a change from >= to >? Explain.

Answer and reason ______________________________________

### Q10. Write a plain assert that would catch that change. Where does its expected result come from?

Answer and reason ______________________________________
