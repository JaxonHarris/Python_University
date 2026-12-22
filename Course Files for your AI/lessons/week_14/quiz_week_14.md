# Pack 14 quiz · Report contracts

**After the Pack 14 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Use this setup for Q1–6. Each question starts fresh.

```python
from abc import ABC, abstractmethod

class Badge(ABC):
    def show(self, n):
        if n < 0:
            raise ValueError("negative")
        return "B" + self._text(n)

    @abstractmethod
    def _text(self, n):
        pass

class Empty(Badge):
    pass

class Good(Badge):
    def _text(self, n):
        return str(n)
```

### Q1. What happens when constructing Empty()? At which step does the problem appear?

Answer ____________________

### Q2. Trace `Good().show(0)`. Which class supplies each method?

Answer ____________________

### Q3. When `Good().show(-2)` runs, does _text execute? Explain the control flow.

Answer ____________________

### Q4. Replace Good's _text with `def _text(self): return "x"`. Does construction succeed? What happens on show(1)?

Answer ____________________

### Q5. A subclass overrides show and calls _text directly on the argument. Which guarantee could be lost? Give a revealing input.

Answer ____________________

### Q6. Change the requirement to accept plain integers only. Write a guard that rejects True before comparing n with zero. Why is an ordinary isinstance check insufficient?

Answer ____________________

Use the following setup for Q7–10.

```python
from typing import Protocol

class Display(Protocol):
    def show(self, n: int) -> str:
        ...

def stamp(device: Display, n: int) -> str:
    return device.show(n) + "!"
```

### Q7. Can an independent class with a compatible show method satisfy Display without inheriting from it? Name the principle.

Answer ____________________

### Q8. If device.show returns integer 7, which operation in stamp fails? Does the return annotation itself perform conversion?

Answer ____________________

### Q9. A device always returns "B1" regardless of n. Give two test inputs and expected stamp results that distinguish a working B-prefixed device from this one.

Answer ____________________

### Q10. A teammate proposes using runtime_checkable and isinstance as proof of correct output. What can that check establish and what evidence is still needed?

Answer ____________________
