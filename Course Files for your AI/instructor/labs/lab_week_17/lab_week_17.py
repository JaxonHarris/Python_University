# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 17 lab · Meridian shelf notes
Saturday Apr 17, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_17.py as the Pack 17 lab with test evidence in comments.
Use synthetic strings only. Do not read or write files.

A note contains zero or more bracketed references in ordinary prose.
Each reference contains a literal alias, a colon, two ASCII digits and
an optional uppercase ASCII revision letter. No spaces inside a reference.
Assume old and new aliases are strings of 1–8 visible ASCII characters
excluding brackets and colon. Dots, plus signs and backslashes are legal.
Only references with the specified old alias are in scope.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_17/lab_week_17.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_17/check_lab_week_17.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import re
import unittest


# =====================================================================
# PART 1 · THE PATTERN (15 min)


def reference_pattern(old):
    # YOUR CODE: Return a compiled regex. Match the complete bracketed
    # token, treating old literally. Name the groups row and rev.
    # An absent rev must give None. Do not capture the brackets.
    return re.compile(r"\[" + re.escape(old) + r":(?P<row>[0-9]{2})(?P<rev>[A-Z])?\]")


# =====================================================================
# PART 2 · HIGHLIGHTS (15 min)


def highlights(note, old):
    # YOUR CODE: Reject notes longer than 120 characters with ValueError
    # before matching. Use finditer to return a list of triples containing
    # the span of the whole reference, row text and revision or None.
    # Preserve order and duplicates. Ignore malformed references.
    # highlights("x[A+:07]!", "A+") should give [((1, 8), "07", None)].
    if len(note) > 120:
        raise ValueError("long note")
    return [(m.span(), m.group("row"), m.group("rev"))
            for m in reference_pattern(old).finditer(note)]


# =====================================================================
# PART 3 · RENAME (15 min)


def rename(note, old, new):
    # YOUR CODE: Apply the same length limit to the original note.
    # Use a substitution callback with reference_pattern. Replace only
    # the alias in every match. Preserve everything else exactly.
    # Example with old "A+" and new "B.2" changes "[A+:01R] [AA:01R]"
    # to "[B.2:01R] [AA:01R]". Treat a new alias like r"Z\1" literally.
    if len(note) > 120:
        raise ValueError("long note")
    def change(hit):
        return "[" + new + ":" + hit.group("row") + (hit.group("rev") or "") + "]"
    return reference_pattern(old).sub(change, note)


# =====================================================================
# PART 4 · YOUR TESTS (15–45 min)


class NoteTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Test adjacent tokens, duplicates, optional revision,
    # misleading punctuation, malformed fields, no matches, a literal
    # backslash in new, leading zeroes and 120 vs 121 for both
    # functions. Verify spans by slicing.
    # Run them with:  python3 lab_week_17.py -v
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


# =====================================================================
# PART 5 · EVIDENCE AND EXPLANATION (5–10 min)


# ANSWER: run python3 lab_week_17.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Why do strict field validation and scanning prose call for
# different matching methods? 2 to 4 sentences.
WHY_DIFFERENT_METHODS = """
Strict validation has to account for every character of a field, so it
uses fullmatch on the whole original string and rejects anything left
over. A note is ordinary prose with references scattered through it, so
the scanner uses finditer to skip the surrounding text and report each
complete token with its span. Using fullmatch on a note would reject
every real note, and using search for validation would accept a valid
code hidden inside junk.
"""


if __name__ == "__main__":
    unittest.main()

# /40 · pattern and groups 10, highlights 8, callback 8, limits 4,
# tests 8, explanation and evidence 2.
