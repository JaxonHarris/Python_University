# Workshop 3 · Route a plot request

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

Name two comparisons that differ only when their operands are equal.

## 3–11 minutes · Read the rule

A single `if` is a gate. A false test skips its block. An `else` supplies the other route. An `if` followed by one or more `elif` tests searches in order and runs only the first matching block. Without a final else, every block can be skipped. A new independent if starts a fresh decision.

Write the boundaries before the branches. A test for at least one placed before an elif for at least ten would take every value the second test needs. Check the narrower case first or use nonoverlapping intervals. A nested test is reached only through its parent. Use indentation to see which test owns each else.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
plots = 4
trained = False
if plots > 0:
    print("stock")
if plots < 0:
    print("check count")
elif plots == 0:
    print("wait")
else:
    if trained and plots >= 3:
        print("team")
    else:
        print("desk")
if plots >= 4:
    print("bulk")
```

Compare your trace with this output.

```text
stock
desk
bulk
```

The first gate succeeds. Neither negative nor zero matches, so execution reaches the nested test. Its first operand is false. The inner else prints desk, then a separate if checks bulk status. Change plots to zero and circle the blocks Python never enters.

## 18–28 minutes · Independent checks

**G2.1.1** Write a gate that prints low only for fewer than three tools. Add a separate if/else for whether a party of two fits. Trace two and three tools.

**G2.1.2** A chain tests `n >= 2` for pair before `n >= 6` for group. Repair the order, add a fallback and trace 1, 2 and 6. What changes without the fallback?

**G2.1.3** For an open gate only, admit trained visitors or those with a guide. Use nested tests plus an independent audit message for guided visits. Trace a guided visitor at a closed gate.

## 28–30 minutes · Teach back

Explain which tests Python skips after a matching elif. Record one change you tested and its effect. [Return to the workshop map](garden.md).
