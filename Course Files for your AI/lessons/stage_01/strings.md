# Workshop 7 · Clean and format plant labels

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

What type does input return even when a visitor types 12?

## 3–11 minutes · Read the rule

Single or double quotes delimit text. Use `"it's"` or escape a matching quote as in `'it\'s'`. Triple quotes allow actual line breaks. In ordinary strings `\n` represents a newline and `\\` one backslash. Characters use zero-based indexes and negative positions from the end. A slice takes an optional start, exclusive stop and step. `len` counts characters in these examples. Both `in` and `not in` check for a substring.

Strings are immutable. Capture the value returned by each transformation. `lower` and `upper` change case throughout. On simple words `capitalize` capitalizes the first character and lowercases the rest, `title` capitalizes each word and `swapcase` reverses case. `strip` trims both boundaries, `lstrip` the left and `rstrip` the right. An argument like `"xy"` removes any x or y at those boundaries. It is a set of characters, not a whole suffix.

`find` returns the first matching position or −1. Test against −1 explicitly since zero is a valid position. `split` produces pieces and `join` puts a chosen separator between strings. `replace` substitutes matching text.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
raw = "  red-rose  "
clean = raw.strip().replace("-", " ")
words = clean.split()
name = "/".join(words).title()
print(name, name[0], name[-1], name[1:6:2])
print(name.find("Red"), len(name), "Rose" in name)
days = 6
print(f"{name} {days + 1:02d}")
print("{} {:02d}".format(name, days + 1))
print("%s %02d" % (name, days + 1))
```

Compare your trace with this output.

```text
Red/Rose R e e/o
0 8 True
Red/Rose 07
Red/Rose 07
Red/Rose 07
```

Positions 1, 3 and 5 give e, slash and o. An f-string evaluates expressions in braces. The format method fills fields from arguments. Older code may pair percent placeholders with values. In all three, 02d requests decimal digits padded with zeros to at least two places. Try days equal to 100.

## 18–28 minutes · Independent checks

**G3.5.1** Write a two-line label containing an apostrophe using triple quotes, then using an escape for the line break. For `"sprout"` find the length, last character, alternate characters from zero and whether ro occurs. Can you assign to index zero?

**G3.5.2** For `"  mINT tea  "` compare trimming left, right and both. On trimmed text predict lower, upper, capitalize, title, swapcase and find for tea. Build a dash-separated label, then replace tea with pot.

**G3.5.3** Given `n = 4`, display Bed 5 using an f-string with an expression. Write equivalent format and percent forms.

## 28–30 minutes · Teach back

Explain why calling strip alone might leave a label unchanged. Record one change you tested and its effect. [Return to the workshop map](garden.md).
