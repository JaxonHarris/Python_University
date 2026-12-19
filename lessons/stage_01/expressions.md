# Workshop 2 · Calculate a seed order

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

Predict the difference between adding two strings and adding two numbers.

## 3–11 minutes · Read the rule

The garden desk asks for a count. `input()` returns text without the terminating newline, even when the user types digits. Convert valid whole-number text with `int` and decimal text with `float`. Convert a number to text with `str` when composing a label. `int("2.5")` fails. We handle bad input in Workshop 9.

Unary minus acts on one value. Binary subtraction combines two. Exponentiation groups from the right, so `2 ** 3 ** 2` means `2 ** (3 ** 2)`. On the left, `-2 ** 2` means `-(2 ** 2)`. Multiplication, true division, floor division and remainder share a level above addition and subtraction. Within either level work left to right. For example, `7 / 2` gives 3.5 and `-7 // 2` rounds down to −4. The remainder `-7 % 2` is 1 because −4 × 2 + 1 = −7.

Compare with `==`, `!=`, `<`, `<=`, `>` and `>=`. After comparisons, evaluate `not` before `and` before `or`. Evaluation stops when the result is settled. In `n != 0 and 10 / n > 1`, zero skips division. With non-Booleans these operators can return an operand. Use parentheses to show intent.

## 11–18 minutes · Predict, check and change

Trace on paper or run this example in a fresh scratch folder. Type 9 and press Return when the program waits for input.

```python
raw = input()
seeds = int(raw)
seeds += 2
packs = seeds // 4
loose = seeds % 4
label = "P" + str(packs)
print(label, "*" * loose, sep=" | ")
print(not (seeds < 0) and packs >= 2)
```

Compare your trace with this output.

```text
P2 | ***
True
```

Enter 9. The augmented assignment adds two to the integer, leaving 11. Two full packets leave three loose seeds. String addition joins and multiplication repeats. The separator goes between printed arguments. Try 6 and predict the length of the second field before running.

## 18–28 minutes · Independent checks

**G1.4.1** Trace `n = 3` then `n *= 2 + 1`. Evaluate `-n // 2`, `n % 2`, `n / 2`, `"x" * 2 + "!"` and `n > 0 or n == 0 and not True`. Explain grouping.

**G1.4.2** Read a whole tray count and decimal liters per tray on separate lines. Print their product with the suffix L. Trace inputs 3 and 1.5 and explain why conversion comes first.

## 28–30 minutes · Teach back

Show how changing a pair of parentheses can change the result. Record one change you tested and its effect. [Return to the workshop map](garden.md).
