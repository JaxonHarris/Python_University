# Pack 13 quiz · Label processing

**After the Pack 13 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. What are the string length and UTF-8 byte length of `"Aé"`? The é is the single code point U+00E9.

Answer ____________________

### Q2. A label contains `"e\u0301"`. How many code points are there? Why might visual inspection be misleading?

Answer ____________________

### Q3. Predict `"Bay".find("B")` and `"Bay".find("z")`. Why is a truth check on the result risky?

Answer ____________________

### Q4. A teammate runs `tag.strip()` on its own line and then prints tag. Why are the original outer spaces still present? Write a repair.

Answer ____________________

Use this setup for Q5–7.

```python
class LimitError(ValueError):
    pass

def check(n):
    try:
        if n > 4:
            raise LimitError("wide")
    except ValueError:
        print("value")
    except LimitError:
        print("limit")
    else:
        print("ok")
    finally:
        print("done")
```

### Q5. Predict the output of `check(5)`. What change would let the specialized handler run?

Answer ____________________

### Q6. Predict `check(4)`. Which clauses produce its output?

Answer ____________________

### Q7. Comparing None with 4 using `>` raises TypeError. What does `check(None)` print before control leaves the function, and what reaches the caller?

Answer ____________________

Use this setup for Q8–10.

```python
class End:
    def make(self, text):
        return text
class Left(End):
    def make(self, text):
        return super().make(text + "L")
class Right(End):
    def make(self, text):
        return super().make(text + "R")
class Pair(Left, Right):
    pass
p = Pair()
```

### Q8. List the classes in Pair's MRO including object. How many times does End occur?

Answer ____________________

### Q9. Predict `p.make("X")`. What changes if Left directly calls `End.make(self, text + "L")`?

Answer ____________________

### Q10. Predict `isinstance(p, Right)` and `type(p) is Right`. Explain the difference.

Answer ____________________
