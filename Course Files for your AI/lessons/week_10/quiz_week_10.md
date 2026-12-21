# Pack 10 quiz · Inheritance and exceptions

**After the Pack 10 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Use a fresh setup each time for Q1–6.

```python
class Box:
    def __init__(self):
        self.items = []
    def title(self):
        return "box"
    def ticket(self):
        return self.title() + " ready"

class Drop(Box):
    def title(self):
        return "night " + super().title()
    def __len__(self):
        return len(self.items)
    def __str__(self):
        return self.title() + " " + str(len(self))

d = Drop()
```

### Q1. Which initializer supplies items, and why does Drop have access to it?

Answer ____________________

### Q2. Predict `d.ticket()` and identify the first title method it calls.

Answer ____________________

### Q3. What goes wrong if the call to `super().title()` is changed to `self.title()`?

Answer ____________________

### Q4. After `d.items.append("A")` what does `print(d)` display? Trace the count.

Answer ____________________

### Q5. For a fresh d, predict `bool(d)` and `d is None`. Explain the difference.

Answer ____________________

### Q6. Someone returns `"0"` from the length method. What rule does this break and what should the empty result be?

Answer ____________________

### Q7. Trace the output. Which line causes the exception?

```python
for text in ["3", "?", "1"]:
    try:
        n = int(text)
    except ValueError:
        print("skip")
    else:
        print(n + 1)
```

Answer ____________________

### Q8. Move try outside the entire loop in Q7, keeping the conversion and success print inside the loop and a single handler afterward. What output changes and why?

Answer ____________________

### Q9. Write a guard that raises ValueError if an integer slot is outside 0 through 3 inclusive. Give a failing boundary example.

Answer ____________________

### Q10. A reader returns None for a missing file and an empty list for an empty file. Write the condition that detects only the missing file and name the exception the reader should handle.

Answer ____________________
