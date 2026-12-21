# Pack 9 quiz · Device records

**After the Pack 9 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Use a fresh copy of this setup for each question unless instructed otherwise.

```python
class Pass:
    site = "Bay"
    def __init__(self, code):
        self.code = code
        self.used = False
        self.notes = []
    def scan(self):
        if self.used:
            return False
        self.used = True
        self.notes.append("entry")
        return True

a = Pass("A")
b = Pass("B")
```

### Q1. Identify the class and count the instances constructed by the last two lines.

Answer ______________________

### Q2. Which arguments reach the initializer for b? Who supplies each?

Answer ______________________

### Q3. If the first initializer assignment were `code = code`, could you read `a.code` afterward? Explain.

Answer ______________________

### Q4. Give both results and the final notes for two successive calls to `a.scan()`.

Answer ______________________

### Q5. After `c = a` and `c.scan()`, give `a.used` and `b.used`.

Answer ______________________

### Q6. After only `f = b.scan`, what is `b.used`? Write the next line to perform the scan using f.

Answer ______________________

### Q7. Predict `a.notes == b.notes` and `a.notes is b.notes` before any scan.

Answer ______________________

### Q8. Move the empty list to the class body as `notes = []` and remove the initializer's list assignment. What will `b.notes` show after only `a.scan()`?

Answer ______________________

### Q9. Set `a.site = "Hill"` and then `Pass.site = "Lake"`. Give both instances' site values.

Answer ______________________

### Q10. Write two or three lines to demonstrate that a denied scan preserves notes. Include what you expect to observe.

Answer ______________________
