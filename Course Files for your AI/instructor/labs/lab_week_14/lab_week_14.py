# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Checkout report providers · Sat Mar 27, 2027 before the quiz
Open-book, flexible 60–90 minutes. Use only fictional counts.
Submit lab_week_14.py as the Pack 14 lab, with observations in the answer spaces.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_14/lab_week_14.py and
#      work only in that copy.
#   2. Do Parts 1 to 6 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_14/check_lab_week_14.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

from abc import ABC, abstractmethod
from typing import Protocol
import unittest

COUNTS = [0, 3, -1, True, "2", 1]


# =====================================================================
# PART 1 · THE PROTOCOL (5 min)


class Renderer(Protocol):
    # YOUR CODE: declare render(self, count: int) -> str.
    def render(self, count: int) -> str:
        ...


def validate(count):
    if type(count) is not int:
        raise TypeError("plain integer required")
    if count < 0:
        raise ValueError("negative count")


# =====================================================================
# PART 2 · THE ABSTRACT REPORT (10–15 min)


class Report(ABC):
    # YOUR CODE: define public render and an abstract _body hook.
    # render accepts only plain int values (TypeError for other types,
    # including bool) and rejects negatives with ValueError. Validate
    # before calling _body. Return the hook result without a prefix.
    def render(self, count: int) -> str:
        validate(count)
        return self._body(count)

    @abstractmethod
    def _body(self, count: int) -> str:
        pass


# =====================================================================
# PART 3 · TWO REPORTS (10–15 min)
# YOUR CODE: define two Report subclasses. Compact returns the
# decimal count alone. Board returns "Loans " followed by that count.
# Override only _body. For zero, Board returns "Loans 0".
class Compact(Report):
    def _body(self, count: int) -> str:
        return str(count)


class Board(Report):
    def _body(self, count: int) -> str:
        return "Loans " + str(count)


# =====================================================================
# PART 4 · AN INDEPENDENT PARTNER (5–10 min)


class Partner:
    # YOUR CODE: stay independent of Report and Renderer.
    # Implement render for valid counts, returning "Partner " followed
    # by the number. Record each supplied count in a fresh instance list
    # named calls. Partner relies on the caller to supply valid counts.
    def __init__(self):
        self.calls = []

    def render(self, count: int) -> str:
        self.calls.append(count)
        return "Partner " + str(count)


# =====================================================================
# PART 5 · THE BATCH (10–15 min)


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    # YOUR CODE: accept a provider and a sequence of mixed inputs.
    # The caller must protect even providers with no local validation.
    # Skip invalid values using the same plain-int and range rules.
    # For each valid value, call render exactly once. Preserve order.
    # Require a str result or raise TypeError. Let provider exceptions
    # propagate. Never count a provider bug as an invalid input.
    # Return (list_of_strings, number_of_invalid_inputs).
    results = []
    rejected = 0
    for value in values:
        try:
            validate(value)
        except (TypeError, ValueError):
            rejected += 1
            continue
        text = provider.render(value)
        if not isinstance(text, str):
            raise TypeError("expected report text")
        results.append(text)
    return results, rejected


class Number:
    def render(self, count):
        return count


class Broken:
    def render(self, count):
        raise ValueError("provider defect")


class Constant:
    def render(self, count):
        return "1"


# =====================================================================
# PART 6 · TESTS AND EVIDENCE (20–30 min)


class ReportTests(unittest.TestCase):
    # YOUR CODE: write at least six separate test methods covering
    # all three providers on COUNTS, direct Report construction, direct
    # Board rejection of bool and negatives, empty input, Partner call
    # order and isolation. Also inject a provider that returns an int and
    # one that raises ValueError on valid input. Confirm both faults
    # reach the caller. Show how an exact-result assertion catches a
    # provider that always returns the same valid-looking string.
    # Run them with:  python3 lab_week_14.py -v
    def test_abstract(self):
        with self.assertRaises(TypeError):
            Report()

    def test_boundary(self):
        with self.assertRaises(TypeError):
            Board().render(True)
        with self.assertRaises(ValueError):
            Board().render(-1)

    def test_concrete(self):
        self.assertEqual(batch(Compact(), COUNTS), (["0", "3", "1"], 3))
        self.assertEqual(batch(Board(), COUNTS), (["Loans 0", "Loans 3", "Loans 1"], 3))

    def test_partner(self):
        partner = Partner()
        self.assertEqual(batch(partner, COUNTS), (["Partner 0", "Partner 3", "Partner 1"], 3))
        self.assertEqual(partner.calls, [0, 3, 1])
        self.assertEqual(Partner().calls, [])

    def test_empty(self):
        self.assertEqual(batch(Board(), []), ([], 0))

    def test_result_type(self):
        with self.assertRaises(TypeError):
            batch(Number(), [2])

    def test_provider_fault(self):
        with self.assertRaises(ValueError):
            batch(Broken(), [2])

    def test_constant_is_wrong(self):
        expected = (["0", "3"], 0)
        self.assertEqual(batch(Compact(), [0, 3]), expected)
        self.assertNotEqual(batch(Constant(), [0, 3]), expected)


# ANSWER: run python3 lab_week_14.py -v and record what you saw.
TESTS_RUN = 8     # the number in "Ran N tests"

# What batch(provider, COUNTS) returned for each provider, for example
# (["x"], 0).
BATCH_RESULTS = {
    "Compact": (["0", "3", "1"], 3),
    "Board": (["Loans 0", "Loans 3", "Loans 1"], 3),
    "Partner": (["Partner 0", "Partner 3", "Partner 1"], 3),
}

# Why does batch need its own checks even though Report validates?
# 1 to 3 sentences.
WHY_BATCH_CHECKS = """
batch accepts any object with a render method, and Partner is not a
Report, so it does no validation of its own. If batch trusted providers,
True, -1 or "2" would reach Partner and produce wrong report lines.
"""

# Which duplicate checks could share a small helper function? 1 to 2 sentences.
SHARED_HELPER = """
The plain-int and non-negative checks appear in both Report.render and
batch, so one validate(count) helper can raise the right error for both.
"""


# Credit /40: protocol 4, abstract template 8, providers 8,
# batch 8, tests 9, reasoning and evidence 3.
if __name__ == "__main__":
    unittest.main()
