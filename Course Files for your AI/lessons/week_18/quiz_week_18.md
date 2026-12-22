# Pack 18 quiz · Text and output formats

**After the Pack 18 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Assume `from string import Template`, `import html` and `import json`. Show spaces explicitly when needed.

### Q1. With `name = "River"`, what does `print(f"|{name:<6.3}|")` display?

Answer and reason ______________________________________

### Q2. What does `print(f"{1082:03d}")` display? Explain the width.

Answer and reason ______________________________________

### Q3. What does `print(f"{3.5:.2f}")` display and what happens to the number?

Answer and reason ______________________________________

### Q4. With `title = "Map "`, how does `print(f"{title!r}")` reveal the last character?

Answer and reason ______________________________________

Use the following setup for Q5–7.

```python
class Draft(dict):
    def __missing__(self, key):
        return "TBD"
data = Draft(title="Hill")
layout = "{title} on {row}"
card = Template("$title on $row")
```

### Q5. What does `layout.format_map(data)` return and where is row obtained?

Answer and reason ______________________________________

### Q6. What happens with `layout.format(**data)`? Explain the mapping behavior.

Answer and reason ______________________________________

### Q7. Compare `card.safe_substitute(dict(data))` with `card.substitute(dict(data))`.

Answer and reason ______________________________________

### Q8. What does `Template("$$ $cost").substitute(cost=7)` return?

Answer and reason ______________________________________

### Q9. Give the exact text returned by `html.escape("A & <B>")`. Why use it inside a fixed paragraph?

Answer and reason ______________________________________

### Q10. If `raw = {"title": "A & B"}`, what is `json.loads(json.dumps(raw))["title"]` and where should HTML escaping occur?

Answer and reason ______________________________________
