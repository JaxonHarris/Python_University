# Workshop 4 · Trace the watering rounds

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

How many times does a while loop run if its first test fails?

## 3–11 minutes · Read the rule

A while loop checks before every turn. Initialize the controlling value, make progress and stop at a sentinel, a value reserved for ending input. A continue before an essential update can make a loop repeat forever. For an interactive version, `while (line := input()) != "done":` reads and binds text in the test. The parentheses bind the actual text before comparing it. A body such as `print(line)` then echoes each ordinary entry.

A for loop takes successive elements from an iterable. Strings yield characters, lists and tuples yield their members. A tuple such as `(2, 3)` is a fixed sequence. `range(start, stop, step)` excludes stop. The default step is one, a negative step counts down and zero is invalid. A direction that cannot reach the requested interval gives no elements.

A nested loop runs its inner steps anew for each outer value. A break ends the nearest loop. A continue starts the next turn of that loop. A pass satisfies the requirement for a statement but takes no action.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
left = 2
while left > 0:
    print(left)
    left -= 1
for bed in "AB":
    for tap in range(4, 0, -1):
        if tap == 4:
            pass
        if tap == 3:
            continue
        if tap == 1:
            break
        print(bed, tap)
```

Compare your trace with this output.

```text
2
1
A 4
A 2
B 4
B 2
```

Four reaches print because pass does nothing. Three jumps to the next tap. Two prints. One exits only the inner loop, leaving the outer loop free to advance. Replace the range with `range(1, 5)` and mark the first break for each bed.

## 18–28 minutes · Independent checks

**G2.2.1** Read text up to the sentinel x with an assignment expression. Count entries before x. Trace a, b, x. Why can reading only once before the loop hang?

**G2.2.2** Trace `for value in source:` with `print(value * 2)` for each source in turn, `"12"`, `[1, 2]` and `(2, 1)`.

**G2.2.3** List the values in `range(1, 8, 3)`, `range(7, 1, -2)` and `range(1, 7, -2)`. Explain each stop.

**G2.2.4** Write nested loops over `[[2, 0], [1, 3]]` to print only positive counts. Trace row and count order.

**G2.2.5** Loop through 1, 2, 3, 4. At one use pass, at two continue and at three break, with a print at the end of the body. What reaches print and why?

## 28–30 minutes · Teach back

Explain why a pass can still be followed by a print. Record one change you tested and its effect. [Return to the workshop map](garden.md).
