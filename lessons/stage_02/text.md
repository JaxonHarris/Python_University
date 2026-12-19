# W3 · Diagnose text failures

**0–4 min · Recall.** A shelf code requires two ASCII digits. What happens if the digits come from another writing system? Predict which check catches each invalid entry. Today you will separate character rules, representation errors and business rules.

**4–11 min · Compare the actual strings.** Python compares strings lexicographically by Unicode code points. At the first difference the smaller code point wins. When one string is a prefix, the shorter one sorts first. This differs from numeric order and locale-specific dictionary order.

```python
print(sorted(["2", "10", "A", "a"]))
for s in ["03", "１２", "²", ""]:
    print(s.isascii(), s.isdecimal(), s.isdigit(), s.isnumeric())
print("Bay-A".startswith("Bay"), "Bay-A".endswith("A"))
print("AaA".lower().count("a"), "AaA".rfind("A"))
```

The sorted list starts with 10 then 2 as strings. The first digit pair passes all four checks. Full-width digits fail only the ASCII check. Superscript two is a digit and numeric but fails the decimal check. Empty text is ASCII and fails all three number predicates. The final search index is 2. A missing substring yields -1 with find and raises ValueError with index.

**11–19 min · Follow a cause across two functions.**

```python
class CodeError(ValueError):
    pass

def read_code(raw):
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as cause:
        raise CodeError("encoding") from cause
    if len(text) != 2 or not text.isascii() or not text.isdecimal():
        raise CodeError("format")
    return int(text)

for data in [b"03", b"3", b"\xff"]:
    try:
        code = read_code(data)
    except CodeError as exc:
        print(exc.args, type(exc.__cause__).__name__)
    else:
        print(code)
```

You should see 3, then a format error paired with NoneType, then an encoding error paired with UnicodeDecodeError. Explicit chaining preserves the original cause. A bare `raise` inside a handler propagates the current exception unchanged. Avoid printing arbitrary exception data in real reports.

**19–23 min · Choose a handler.** UnicodeDecodeError descends from UnicodeError and ValueError. CodeError here also descends from ValueError. A ValueError handler before CodeError would catch both. FileNotFoundError instead belongs under OSError. Exception covers most application errors. Catching BaseException would also intercept signals such as KeyboardInterrupt.

**23–28 min · Independent practice.** Add a range requirement of 01–30 and distinguish format from range. Design cases for an empty byte string, two spaces, a full-width pair, 00, 30 and 31. Trace the first failed check for each. Decide whether sorting accepted codes as two-character strings preserves numeric order and explain what changes if padding is removed.

**28–30 min · Exit.** Which evidence survives an explicit exception chain? Why could a broad handler hide a defect?

Read [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods) and [Exception hierarchy](https://docs.python.org/3/library/exceptions.html#exception-hierarchy). [Workshops](README.md)
