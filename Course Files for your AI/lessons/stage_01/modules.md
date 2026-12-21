# Workshop 10 · Import tools for a seed draw

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

Why might splitting an address at every comma damage a field?

## 3–11 minutes · Read the rule

A module groups reusable names. `import math` loads the module and binds the name math. The dot selects one object, such as `math.sqrt`. Reuse established implementations to avoid writing your own rounding or CSV parser.

A CSV table has records of fields, often starting with a header. A comma inside a double-quoted field belongs to that field. Use `csv.writer` with writerow for one row or writerows for many. A `csv.reader` yields lists of strings by default. Skip the header before converting numeric fields. The example uses `io.StringIO`, an in-memory text stream. Seeking to position zero makes earlier writes readable from the start. For disk files, pass the handle from `open(path, "r", encoding="utf-8", newline="")` or its w counterpart to the reader or writer. The csv module then manages line endings.

Rounding up with ceil moves toward positive infinity. Rounding down with floor moves toward negative infinity. Trunc removes the fractional part toward zero. Square root returns the nonnegative root for a nonnegative real input.

The random module simulates draws. `random.random()` returns a float from zero inclusive to one exclusive. A fixed seed lets you repeat a sequence with the same environment and call order. `choice` selects one entry from a nonempty sequence. `sample` draws positions without replacement, so start with distinct values when labels must differ. A requested sample larger than the population fails.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
import csv
import io
import math
import random

stream = io.StringIO(newline="")
writer = csv.writer(stream)
writer.writerow(["plant", "packs"])
writer.writerow(["Bean, red", 9])
stream.seek(0)
reader = csv.reader(stream)
header = next(reader)
for name, text in reader:
    print(name, math.sqrt(int(text)))
print(math.ceil(-2.3), math.floor(-2.3), math.trunc(-2.3))
random.seed(8)
first = random.random()
random.seed(8)
print(first == random.random())
beds = ["A", "B", "C"]
print(random.choice(beds) in beds)
print(len(set(random.sample(beds, 2))))
```

Compare your trace with this output.

```text
Bean, red 3.0
-2 -3 -2
True
True
2
```

The comma survives because the writer quotes the label and the reader understands the quotes. The minus sign makes floor differ from trunc. The last two lines check properties of draws without depending on which beds win. Change the sample size to three and predict the final count.

## 18–28 minutes · Independent checks

**G5.1.2** Use an in-memory CSV writer and reader for a header and a record containing "Pea, tall" and 12. Print the second field plus one numerically. What breaks with a simple split at each comma?

**G5.2.1** Explain why a program might import csv instead of hand-coding a parser. After `import csv`, how do you access its reader?

**G5.2.2** Import math and predict ceil, floor and trunc for 3.7 and −3.7. What does sqrt return for 25?

**G5.2.3** Design a repeatable draw from four distinct beds. Request one random fraction, one bed and a pair of distinct beds. What can repeat across the last two calls?

## 28–30 minutes · Teach back

Explain why a quoted comma belongs to a single field. Record one change you tested and its effect. [Return to the workshop map](garden.md).
