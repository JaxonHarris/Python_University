# Pack 17 quiz · Reading patterns

**After the Pack 17 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Assume `import re`. Use this setup for Q1–7.

```python
p = re.compile(r"R\.(?P<num>[0-9]{2})(?P<flag>[A-Z])?")
text = "xR.04!R.12B"
```

### Q1. Which of p.search(text), p.match(text) and p.fullmatch(text) succeed?

Answer and reason ______________________________________

### Q2. Give the span of the first match and the substring it selects.

Answer and reason ______________________________________

### Q3. For the first match, what do group("flag") and group("num") return?

Answer and reason ______________________________________

### Q4. What happens when you request group("site") on the first match?

Answer and reason ______________________________________

### Q5. List the group zero values yielded by iterating over p.finditer(text).

Answer and reason ______________________________________

### Q6. Would p.fullmatch("R.１２") succeed? What if [0-9] were replaced with `\d` under default string matching?

Answer and reason ______________________________________

### Q7. Compare p.fullmatch("R.04\n") with `re.match(r"^R\.[0-9]{2}$", "R.04\n")`. Which succeeds?

Answer and reason ______________________________________

### Q8. Which string does `re.fullmatch(re.escape("B+"), value)` accept from "BB" and "B+"?

Answer and reason ______________________________________

### Q9. What text does `re.sub(r"(A)", lambda m: r"X\1", "AA")` return? Write the characters as printed.

Answer and reason ______________________________________

### Q10. What list results from `re.split(r", *", "A, B,,")`?

Answer and reason ______________________________________
