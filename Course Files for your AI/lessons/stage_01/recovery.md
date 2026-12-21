# Workshop 9 · Handle damaged count files

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

What happens when int receives the text many?

## 3–11 minutes · Read the rule

An exception interrupts ordinary execution. Python looks for a matching handler, leaving the remaining statements in the failing try block unexecuted. The first matching except runs. On success all handlers are skipped. Execution continues after the structure when the failure is handled. An unhandled exception propagates to the caller and can end the program. Keep the protected region small and catch expected types.

| Operation | Failure |
|---|---|
| `int("many")` | ValueError for unsuitable contents |
| `"2" + 1` | TypeError for incompatible operands |
| `5 / 0` | ZeroDivisionError |
| `[][0]` | IndexError for a missing position |
| `{}["mint"]` | KeyError for a missing key |
| Reading an undefined name | NameError |

A text file opened with mode r must exist. A missing path can raise FileNotFoundError and denied access can raise PermissionError. Mode w creates or truncates a file. Mode a adds at the end or creates a file. Use only the synthetic scratch file below. A with block closes the file on exit, including when an exception escapes. Reading a closed file raises ValueError.

## 11–18 minutes · Predict, check and change

Trace on paper or run this example in a fresh scratch folder. Use an empty folder because this example creates and replaces garden.txt.

```python
with open("garden.txt", "w", encoding="utf-8") as output:
    output.write("4\nx\n")
with open("garden.txt", "a", encoding="utf-8") as output:
    output.write("0\n2\n")
with open("garden.txt", "r", encoding="utf-8") as source:
    for line in source:
        try:
            count = int(line.strip())
            print(12 // count)
        except ValueError:
            print("bad count")
        except ZeroDivisionError:
            print("empty")
```

Compare your trace with this output.

```text
3
bad count
empty
6
```

The second record fails conversion. The third converts successfully but fails division. Placing the handlers inside the loop allows the last record to run. On paper, move the whole loop inside one try and decide how many records reach conversion.

## 18–28 minutes · Independent checks

**G4.2.1** Identify the first failure for each isolated operation. Convert blank text to int, divide by zero, index an empty list, read an absent dictionary key, subtract text from 2 and use an undefined name. What happens to the next statement in the same try?

**G4.2.2** Trace a loop over `["1", "x", "3", "0"]` that prints `["A", "B"][int(s)]` inside a try per turn. Write two specific handlers printing bad for conversion and range for a missing position.

**G5.1.1** In an empty scratch folder or on paper, write A to a new file, append B and read all text using separate with blocks. Predict the effect of replacing append with write. What if the first action is reading the missing file?

## 28–30 minutes · Teach back

Describe what happens between a failing conversion and the next successful iteration. Record one change you tested and its effect. [Return to the workshop map](garden.md).
