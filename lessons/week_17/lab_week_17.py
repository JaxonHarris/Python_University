"""Pack 17 lab · Meridian shelf notes
Saturday Apr 10, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_17.py as the Pack 17 lab with test evidence in comments.
Use synthetic strings only. Do not read or write files.

A note contains zero or more bracketed references in ordinary prose.
Each reference contains a literal alias, a colon, two ASCII digits and
an optional uppercase ASCII revision letter. No spaces inside a reference.
Assume old and new aliases are strings of 1–8 visible ASCII characters
excluding brackets and colon. Dots, plus signs and backslashes are legal.
Only references with the specified old alias are in scope.
"""
import re
import unittest


def reference_pattern(old):
    # TODO (15 min) Return a compiled regex. Match the complete bracketed
    # token, treating old literally. Name the groups row and rev.
    # An absent rev must give None. Do not capture the brackets.
    raise NotImplementedError


def highlights(note, old):
    # TODO (15 min) Reject notes longer than 120 characters with ValueError
    # before matching. Use finditer to return a list of triples containing
    # the span of the whole reference, row text and revision or None.
    # Preserve order and duplicates. Ignore malformed references.
    # highlights("x[A+:07]!", "A+") should give [((1, 8), "07", None)].
    raise NotImplementedError


def rename(note, old, new):
    # TODO (15 min) Apply the same length limit to the original note.
    # Use a substitution callback with reference_pattern. Replace only
    # the alias in every match. Preserve everything else exactly.
    # Example with old "A+" and new "B.2" changes "[A+:01R] [AA:01R]"
    # to "[B.2:01R] [AA:01R]". Treat a new alias like r"Z\1" literally.
    raise NotImplementedError


class NoteTests(unittest.TestCase):
    # TODO (15–45 min) Test adjacent tokens, duplicates, optional revision,
    # misleading punctuation, malformed fields, no matches, a literal
    # backslash in new, leading zeroes and 120 vs 121 for both functions.
    # Verify spans by slicing. Explain why strict field validation and
    # scanning prose call for different matching methods.
    def test_pending(self):
        self.fail("Write note tests")


if __name__ == "__main__":
    unittest.main()

# /40 · pattern and groups 10, highlights 8, callback 8, limits 4,
# tests 8, explanation and evidence 2.
