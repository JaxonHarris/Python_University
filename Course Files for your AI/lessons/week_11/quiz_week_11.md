# Pack 11 quiz · Modules and data tools

**After the Pack 11 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

For Q1–3 use this file named `scale.py`. Each question starts in a fresh process.

```python
print("ready")
def double(n):
    return 2 * n
if __name__ == "__main__":
    print(double(4))
```

### Q1. What lines appear when running `python3 scale.py`? Explain the guard.

Answer ______________________

### Q2. Another file runs `import scale` then `print(scale.double(3))`. Predict both lines and explain why.

Answer ______________________

### Q3. Change the import to `from scale import double`. Write the matching call to print the double of 3. Which name did that import bind?

Answer ______________________

### Q4. You run `python3 tools/desk.py` from a folder called practice. Where will `Path("counts.csv").open()` look? Explain.

Answer ______________________

### Q5. Given CSV text `"North, Bay",12`, what list does a default csv.reader produce for that row? Explain the field types.

Answer ______________________

### Q6. A reader uses `next(reader, None)` to consume the header. Compare the result for an empty file with a file containing only `name,count`.

Answer ______________________

### Q7. A valid count is a nonnegative integer. Your filter selects Bay. Classify `Hill,0` and `Hill,-2` as selected, filtered or rejected when validation comes first.

Answer ______________________

For Q8–10 the program calls `parse_args(None)` after this setup.

```python
parser.add_argument("site")
parser.add_argument("--limit", type=int, default=5)
```

### Q8. Write the command to run `desk.py` for the single site North Bay with a limit of 2. Why does the site need special handling?

Answer ______________________

### Q9. For `python3 desk.py Hill` give both resulting attributes and their types.

Answer ______________________

### Q10. Compare `--limit two` with `--limit -2` when a site is supplied. Which can reach the calculation and how should you enforce a nonnegative limit?

Answer ______________________
