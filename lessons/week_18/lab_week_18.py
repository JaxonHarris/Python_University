"""Pack 18 lab · Meridian display and export
Saturday Apr 17, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_18.py as the Pack 18 lab with test evidence in comments.
Use fictional records only. Work entirely with strings in memory.

Input is a list of ordinary dictionaries, each with exactly two keys.
title and branch must be nonblank strings of at most 60 and 20 characters
respectively. Measure the original strings. Preserve their whitespace.
Example for [{"title": "Maps & Art", "branch": "Bay"}] gives markup
<ul><li>Maps &amp; Art | Bay</li></ul> and a separate JSON document
that decodes to the original list. No files, browser or network needed.
"""
import html
import json
import unittest


def validate(record):
    # TODO (15 min) Raise ValueError for wrong keys or invalid values.
    # Return None for a valid record. Leave the dictionary unchanged.
    raise NotImplementedError


def item(record):
    # TODO (10 min) Assume a validated record. Return one fixed li element.
    # Use html.escape with its default quote behavior once on each value.
    # Include a single space on each side of the separating bar.
    raise NotImplementedError


def export(records):
    # TODO (15 min) Validate every record before rendering. Return a pair
    # of strings (one ul containing adjacent items, standalone JSON).
    # Preserve order and duplicates. Use ensure_ascii=False. No newlines
    # between elements. An empty list still needs both output documents.
    # Do not mutate input or insert JSON in markup.
    raise NotImplementedError


class ExportTests(unittest.TestCase):
    # TODO (20–50 min) Check exact markup and decoded JSON separately.
    # Cover empty input, duplicates, both quote marks, accents, literal
    # "&amp;", angle brackets, whitespace, bad types, missing/extra keys,
    # both length limits and an invalid second entry. Verify no mutation.
    # Explain which output would be damaged by escaping before storage.
    def test_pending(self):
        self.fail("Write export tests")


if __name__ == "__main__":
    unittest.main()

# /40 · validation 10, HTML 8, JSON 6, order and preservation 6,
# tests 8, explanation and evidence 2.
