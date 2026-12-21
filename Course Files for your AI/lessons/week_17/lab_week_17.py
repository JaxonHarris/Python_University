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
    # TODO YOUR CODE: Return a compiled regex. Match the complete bracketed
    # token, treating old literally. Name the groups row and rev.
    # An absent rev must give None. Do not capture the brackets.
    raise NotImplementedError


# =====================================================================
# PART 2 · HIGHLIGHTS (15 min)


def highlights(note, old):
    # TODO YOUR CODE: Reject notes longer than 120 characters with ValueError
    # before matching. Use finditer to return a list of triples containing
    # the span of the whole reference, row text and revision or None.
    # Preserve order and duplicates. Ignore malformed references.
    # highlights("x[A+:07]!", "A+") should give [((1, 8), "07", None)].
    raise NotImplementedError


# =====================================================================
# PART 3 · RENAME (15 min)


def rename(note, old, new):
    # TODO YOUR CODE: Apply the same length limit to the original note.
    # Use a substitution callback with reference_pattern. Replace only
    # the alias in every match. Preserve everything else exactly.
    # Example with old "A+" and new "B.2" changes "[A+:01R] [AA:01R]"
    # to "[B.2:01R] [AA:01R]". Treat a new alias like r"Z\1" literally.
    raise NotImplementedError


# =====================================================================
# PART 4 · YOUR TESTS (15–45 min)


class NoteTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Test adjacent tokens, duplicates, optional revision,
    # misleading punctuation, malformed fields, no matches, a literal
    # backslash in new, leading zeroes and 120 vs 121 for both
    # functions. Verify spans by slicing.
    # Run them with:  python3 lab_week_17.py -v
    def test_pending(self):
        self.fail("Write note tests")


# =====================================================================
# PART 5 · EVIDENCE AND EXPLANATION (5–10 min)


# TODO ANSWER: run python3 lab_week_17.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Why do strict field validation and scanning prose call for
# different matching methods? 2 to 4 sentences.
WHY_DIFFERENT_METHODS = """

"""


if __name__ == "__main__":
    unittest.main()

# /40 · pattern and groups 10, highlights 8, callback 8, limits 4,
# tests 8, explanation and evidence 2.
