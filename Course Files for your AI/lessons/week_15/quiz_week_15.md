# Pack 15 quiz · Callables and decoration

**After the Pack 15 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Use this setup for Q1–4. Reset it for each question.

```python
def stepper():
    n = 2
    def step(delta=1):
        nonlocal n
        n += delta
        return n
    return step
a = stepper()
b = a
c = stepper()
```

### Q1. What does print(a(), b(3), c()) display?

Answer and reason ______________________________________

### Q2. Which object does stepper return and what makes stepper higher-order?

Answer and reason ______________________________________

### Q3. Remove the nonlocal line. What fails on the first a() call and why?

Answer and reason ______________________________________

### Q4. How would you change the assignment to b to give it independent state?

Answer and reason ______________________________________

Use this setup for Q5–10. Each question starts fresh.

```python
from functools import wraps
def edge(mark):
    def apply(fn):
        @wraps(fn)
        def call(*args, **kwargs):
            return mark + fn(*args, **kwargs)
        return call
    return apply
@edge("A")
@edge("B")
def shelf(code, *, end="."):
    return code + end
```

### Q5. In what order are the two edge expressions evaluated and their decorators applied?

Answer and reason ______________________________________

### Q6. What does shelf("C", end="!") return? Trace the inner result first.

Answer and reason ______________________________________

### Q7. For Q6, what are args and kwargs in the outer call?

Answer and reason ______________________________________

### Q8. What happens on shelf("C", "!")? Identify the parameter rule.

Answer and reason ______________________________________

### Q9. What is shelf.__name__ and which line accounts for it?

Answer and reason ______________________________________

### Q10. What does shelf.__wrapped__("C") return? Explain how many layers run.

Answer and reason ______________________________________
