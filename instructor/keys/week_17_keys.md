# Pack 17 · Instructor only

## HW-020 · 20 points

Exact pattern 6, return values 4, batch 4, boundary testing 4, explanation and evidence 2. The ASCII range excludes other Unicode decimal digits. Use fullmatch on the original string. Preserve the captured number as text.

```python
import re
import unittest

def parse_code(text):
    hit = re.fullmatch(r"BK\.(?P<digits>[0-9]{3})(?P<letter>[A-Z])?", text)
    if hit is None:
        return None
    return hit.group("digits"), hit.group("letter")

def accepted(codes):
    result = []
    for code in codes:
        pair = parse_code(code)
        if pair is not None:
            result.append(pair)
    return result

class CodeTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_code("BK.003R"), ("003","R"))
        self.assertEqual(parse_code("BK.001"), ("001",None))
    def test_grammar(self):
        for code in ["BKx123","BK.12","BK.1234","BK.123AA","BK.123a","bk.123",""]:
            with self.subTest(code=code):
                self.assertIsNone(parse_code(code))
    def test_boundary(self):
        for code in ["BK.123\n","BK.１２３"," BK.004","BK.001 "]:
            with self.subTest(code=code):
                self.assertIsNone(parse_code(code))
    def test_batch(self):
        self.assertEqual(accepted([]), [])
        self.assertEqual(accepted(["BK.002","bad","BK.008A","BK.002"]),
                         [("002",None),("008","A"),("002",None)])

if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Pattern 10, spans and fields 8, callback 8, input limits 4, tests 8, explanation and evidence 2. The scanner can skip ordinary prose. Validation requires complete coverage. Escape the alias in the pattern and return replacement text directly from the callback.

```python
import re
import unittest

def reference_pattern(old):
    return re.compile(r"\[" + re.escape(old) + r":(?P<row>[0-9]{2})(?P<rev>[A-Z])?\]")

def highlights(note, old):
    if len(note) > 120:
        raise ValueError("long note")
    return [(m.span(), m.group("row"), m.group("rev"))
            for m in reference_pattern(old).finditer(note)]

def rename(note, old, new):
    if len(note) > 120:
        raise ValueError("long note")
    def change(hit):
        return "[" + new + ":" + hit.group("row") + (hit.group("rev") or "") + "]"
    return reference_pattern(old).sub(change, note)

class NoteTests(unittest.TestCase):
    def test_positions(self):
        text = "x[A+:07][A+:01R][A+:07]!"
        hits = highlights(text, "A+")
        self.assertEqual(hits, [((1,8),"07",None), ((8,16),"01","R"), ((16,23),"07",None)])
        self.assertEqual([text[a:b] for (a,b),_,_ in hits], ["[A+:07]","[A+:01R]","[A+:07]"])
    def test_literal(self):
        self.assertEqual(rename("[A+:01R] [AA:01R]","A+","B.2"), "[B.2:01R] [AA:01R]")
        self.assertEqual(rename("[A.:09][AB:09]","A.","Q"), "[Q:09][AB:09]")
    def test_backslash(self):
        self.assertEqual(rename("x[B:01][B:02R]!", "B", r"Z\1"), r"x[Z\1:01][Z\1:02R]!")
        self.assertEqual(rename(r"[Z\1:01]", r"Z\1","A"), "[A:01]")
    def test_malformed(self):
        for note in ["", "plain", "[B:2]", "[B:１２]", "[B:00a]", "[B:00AB]", "[B:01", "[B:123]"]:
            with self.subTest(note=note):
                self.assertEqual(highlights(note,"B"), [])
                self.assertEqual(rename(note,"B","C"), note)
    def test_limit(self):
        text = "x"*114 + "[B:01]"
        self.assertEqual(highlights(text,"B"), [((114,120),"01",None)])
        self.assertEqual(rename(text,"B","Long"), "x"*114 + "[Long:01]")
        with self.assertRaises(ValueError):
            highlights(text+"!","B")
        with self.assertRaises(ValueError):
            rename(text+"!","B","C")

if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Only search succeeds. The initial x prevents a start match and whole match.
2. (1, 5) selects R.04. The end index excludes the exclamation mark.
3. None and "04". The optional flag is absent and the numeric capture is a string.
4. IndexError because the pattern defines no group named site.
5. R.04 and R.12B in that order. The iterator yields both non-overlapping references including the optional flag when present.
6. The original fails and the alternative succeeds. Fullwidth decimal digits satisfy Unicode `\d`.
7. Only the anchored match succeeds. The dollar anchor permits the position before the final newline.
8. Only B+. Escaping makes the plus sign literal.
9. `X\1X\1`. Each callback result is used literally.
10. `["A", "B", "", ""]`. The last two separators leave an empty field between them and another at the end.

## Recovery

Check validation with homework and Q1, Q6–7. Check extraction and replacement with the lab and Q2–5, Q8–10. Below 85% on a skill, annotate a new pattern character by character and predict outcomes on a fresh set of near misses. Retest with new fields and delimiters under the course policy.
