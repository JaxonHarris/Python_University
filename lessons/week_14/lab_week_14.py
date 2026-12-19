"""Checkout report providers · Sat Mar 20, 2027 before the quiz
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
    # TODO YOUR CODE: declare render(self, count: int) -> str.
    pass


# =====================================================================
# PART 2 · THE ABSTRACT REPORT (10–15 min)


class Report(ABC):
    # TODO YOUR CODE: define public render and an abstract _body hook.
    # render accepts only plain int values (TypeError for other types,
    # including bool) and rejects negatives with ValueError. Validate
    # before calling _body. Return the hook result without a prefix.
    pass


# =====================================================================
# PART 3 · TWO REPORTS (10–15 min)
# TODO YOUR CODE: define two Report subclasses. Compact returns the
# decimal count alone. Board returns "Loans " followed by that count.
# Override only _body. For zero, Board returns "Loans 0".


# =====================================================================
# PART 4 · AN INDEPENDENT PARTNER (5–10 min)


class Partner:
    # TODO YOUR CODE: stay independent of Report and Renderer.
    # Implement render for valid counts, returning "Partner " followed
    # by the number. Record each supplied count in a fresh instance list
    # named calls. Partner relies on the caller to supply valid counts.
    pass


# =====================================================================
# PART 5 · THE BATCH (10–15 min)


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    # TODO YOUR CODE: accept a provider and a sequence of mixed inputs.
    # The caller must protect even providers with no local validation.
    # Skip invalid values using the same plain-int and range rules.
    # For each valid value, call render exactly once. Preserve order.
    # Require a str result or raise TypeError. Let provider exceptions
    # propagate. Never count a provider bug as an invalid input.
    # Return (list_of_strings, number_of_invalid_inputs).
    raise NotImplementedError


# =====================================================================
# PART 6 · TESTS AND EVIDENCE (20–30 min)


class ReportTests(unittest.TestCase):
    # TODO YOUR CODE: write at least six separate test methods covering
    # all three providers on COUNTS, direct Report construction, direct
    # Board rejection of bool and negatives, empty input, Partner call
    # order and isolation. Also inject a provider that returns an int and
    # one that raises ValueError on valid input. Confirm both faults
    # reach the caller. Show how an exact-result assertion catches a
    # provider that always returns the same valid-looking string.
    # Run them with:  python3 lab_week_14.py -v
    pass


# TODO ANSWER: run python3 lab_week_14.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# What batch(provider, COUNTS) returned for each provider, for example
# (["x"], 0).
BATCH_RESULTS = {
    "Compact": ...,
    "Board": ...,
    "Partner": ...,
}

# Why does batch need its own checks even though Report validates?
# 1 to 3 sentences.
WHY_BATCH_CHECKS = """

"""

# Which duplicate checks could share a small helper function? 1 to 2 sentences.
SHARED_HELPER = """

"""


# Credit /40: protocol 4, abstract template 8, providers 8,
# batch 8, tests 9, reasoning and evidence 3.
if __name__ == "__main__":
    unittest.main()
