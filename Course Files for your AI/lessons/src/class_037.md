---
format: deep
prereq: Lesson 036 (the request report and its tie rule), Lesson 032 (CSV fields arrive as text) and Lesson 010 (`.strip()` and other string methods).
recall-answer: The dictionary keeps keys in the order they were **first inserted**, so Z, whose first valid row came first, stays ahead of A. Then the **stable** sort by count keeps tied titles in that order, even with `reverse=True`.
recall-check: ["insert|first|order|dictionar", "stab"]
---
**What you'll be able to do after this lesson**

- Explain what a string is made of: a sequence of Unicode **code points**.
- Convert between a character and its code point with `ord` and `chr`.
- Encode a string to UTF-8 **bytes**, and predict how many bytes it takes.
- Explain how two labels can look alike but differ in code points and bytes.
- Clean a label with string methods, and explain why the original survives.

**Recall · 2 minutes** In Lesson 036, which two features kept Z ahead of A when both titles totaled 3?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a printer with a byte limit

Recall Lesson 032: when you open a CSV file with UTF-8 encoding, what type does the reader return for each field? Now, Meridian Library prints shelf labels on a device that accepts at most **four bytes** per label. Does `"éAB"` fit?

Each field is a `str`, text. `"éAB"` has three characters, but the printer counts **bytes**, and `é` takes two bytes in UTF-8, so the label needs four: it just fits. Today you'll count code points and bytes, and predict whether a label fits.

## 1 · Choose the right unit

A Python string is a sequence of Unicode **code points**: numbers that identify characters. `ord` turns one character into its code point, and `chr` does the reverse. ASCII covers the numbers 0 through 127, and UTF-8 stores each of those in **one byte**. Every other character takes two, three or four bytes.

A printed symbol can also be built from several code points. So a label's width on screen, its string length and its storage length in bytes answer three different questions. For the printer, only the bytes count.

**Predict.**

```quiz
What does `ord("B")` return?
* `66`
- `"B"`
- `2`
```

```quiz
How many bytes does UTF-8 use for a character whose code point is below 128?
- 2
* 1
- It depends on the font
```

## 2 · Count before encoding

```python
for label in ["A", "é", "e\u0301", "Ω7"]:
    data = label.encode("utf-8")
    print(len(label), len(data), data.decode("utf-8") == label)
print(ord("A"), chr(65))
```

Expect the length pairs 1 and 1, 1 and 2, 2 and 3, then 2 and 3, and every round trip is `True`. The last line prints `65 A`. `.encode("utf-8")` turns a string into **bytes**, and `.decode("utf-8")` turns them back.

The escape `\u0301` is a **combining** acute accent: it attaches to the `e` before it. So `"é"` and `"e\u0301"` can look identical on screen while holding different code points: one code point in two bytes, against two code points in three bytes. In the last label, `Ω` takes two bytes and `7` takes one.

**Predict.**

```quiz
What does `len("Ω".encode("utf-8"))` return?
- `1`
- `3`
* `2`
```

```quiz
`"é"` and `"e\u0301"` look the same. What does `"é" == "e\u0301"` give?
* `False`: they hold different code points
- `True`: they look the same
- `TypeError`
```

## 3 · Trace a transformation

```python
label = "  Bay-A  "
clean = label.strip().replace("-", "")
print(repr(label), clean)
print(clean.find("B"), clean.find("Z"), clean.count("a"))
print(clean.isalpha(), clean.isascii())
```

The original keeps its spaces, because strings are **immutable**: `.strip()` and `.replace()` return new strings. The cleaned text is `BayA`. `find` gives 0 for the first position of `"B"` and `-1` when `"Z"` is absent. The count of `"a"` is 1, because case matters and the capital `A` doesn't count. Both checks print `True`. Be careful with `isalpha`: an alphabetic string can also contain letters outside ASCII, so only `isascii` promises one byte per character.

**Predict.**

```quiz
What does `"Bay-A".replace("-", "")` return, and what happens to the original string?
- `'BayA'`, and the original changes too
* `'BayA'`, and the original is unchanged
- `None`
```

```quiz
What does `("Café".isalpha(), "Café".isascii())` give?
- `(True, True)`
- `(False, False)`
* `(True, False)`
```

## 4 · Worked example: measure, and never cut

The loop measures four labels against the four-byte budget. The second part shows what happens if you try to make a label fit by cutting its bytes. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: measure each label, then see why bytes mustn't be cut
for label in ["ABCD", "éAB", "e\u0301AB", "Ω7Ω"]:
    data = label.encode("utf-8")
    print(len(label), len(data), len(data) <= 4)

data = "éAB".encode("utf-8")
print(data)
print(data[:1])
try:
    data[:1].decode("utf-8")
except UnicodeDecodeError:
    print("cut through a character")
```

```output
4 4 True
3 4 True
4 5 False
3 5 False
b'\xc3\xa9AB'
b'\xc3'
cut through a character
```

Two labels that look like `éAB` get different answers: one fits, one doesn't. A bytes value prints with a `b` in front, and bytes outside printable ASCII appear as `\x` escapes, so `é` shows as the two bytes `\xc3\xa9`. Keeping one byte keeps only the first half of `é`, which isn't a whole character, so decoding raises `UnicodeDecodeError`, a kind of `ValueError`. That's why an oversized label must be rejected whole, never trimmed by bytes.

Now add `"日本"` to the list of labels, and predict its line before you run it.

## 5 · Text measurements on one card

**Predict.**

```quiz
A label is 3 code points long. What's the most bytes its UTF-8 form could take?
* 12, since UTF-8 uses at most four bytes per code point
- 3
- 6
```

| Question | Measure | For `"e\u0301AB"` |
|---|---|---|
| how many code points? | `len(label)` | `4` |
| how many bytes to store or send? | `len(label.encode("utf-8"))` | `5` |
| which number is this character? | `ord("A")` | `65` |
| which character is this number? | `chr(65)` | `'A'` |
| one byte per character? | `label.isascii()` | `False` |

The rule for the day: **count bytes for storage and code points for `len`, and never cut encoded bytes to make a label fit.**

**Independent practice** Write a function that strips outer whitespace and accepts a non-empty label of at most four UTF-8 bytes, keeping the remaining sequence exactly. Test `"ABCD"`, `"éAB"`, `"e\u0301AB"` and a blank label, recording both lengths before you decide. Reject an oversized label in full.

## 6 · Exit ticket

In two or three sentences: **Give two strings that look alike but differ under the printer rule. Explain which measurement should decide, and why the original text survives `strip`.** Save your answer to `submissions/lesson_037_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **The String Type** in the Python Unicode HOWTO at [docs.python.org/3/howto/unicode.html](https://docs.python.org/3/howto/unicode.html#the-string-type). Pairs with Sections 1 and 2.

**Coming up:** HW-016 (shelf numbers) is due **{date:homework-HW-016}, 11:59 p.m. CT**; it warns that `isdigit()` accepts some digits outside ASCII. On {date:class-L038}, continue with [Lesson 038: exception order and cleanup](class_038.html).

Python Unicode HOWTO · The String Type | https://docs.python.org/3/howto/unicode.html#the-string-type
