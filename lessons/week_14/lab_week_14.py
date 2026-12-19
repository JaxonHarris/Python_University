"""Checkout report providers · Sat Mar 20, 2027 before the quiz
Open-book, flexible 60–90 minutes. Use only fictional counts.
Submit lab_week_14.py as the Pack 14 lab, with observations in comments.
"""
from abc import ABC, abstractmethod
from typing import Protocol
import unittest

COUNTS = [0, 3, -1, True, "2", 1]


class Renderer(Protocol):
    # TODO (5 min) Declare render(self, count: int) -> str.
    pass


class Report(ABC):
    # TODO (10–15 min) Define public render and an abstract _body hook.
    # render accepts only plain int values (TypeError for other types,
    # including bool) and rejects negatives with ValueError. Validate
    # before calling _body. Return the hook result without a prefix.
    pass


# TODO (10–15 min) Define two Report subclasses. Compact returns the
# decimal count alone. Board returns "Loans " followed by that count.
# Override only _body. For zero, Board returns "Loans 0".


class Partner:
    # TODO (5–10 min) Stay independent of Report and Renderer.
    # Implement render for valid counts, returning "Partner " followed
    # by the number. Record each supplied count in a fresh instance list
    # named calls. Partner relies on the caller to supply valid counts.
    pass


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    # TODO (10–15 min) Accept a provider and a sequence of mixed inputs.
    # The caller must protect even providers with no local validation.
    # Skip invalid values using the same plain-int and range rules.
    # For each valid value, call render exactly once. Preserve order.
    # Require a str result or raise TypeError. Let provider exceptions
    # propagate. Never count a provider bug as an invalid input.
    # Return (list_of_strings, number_of_invalid_inputs).
    raise NotImplementedError


class ReportTests(unittest.TestCase):
    # TODO (20–30 min) Write separate tests covering all three providers
    # on COUNTS, direct Report construction, direct Board rejection of
    # bool and negatives, empty input, Partner call order and isolation.
    # Also inject a provider that returns an int and one that raises
    # ValueError on valid input. Confirm both faults reach the caller.
    # Show how an exact-result assertion catches a provider that always
    # returns the same valid-looking string. Submit a passing suite.
    pass


# Run python3 lab_week_14.py -v. Record test count and observed results.
# Explain why batch needs its own checks even though Report validates,
# and which duplicate checks could share a small helper function.
# Credit /40: protocol 4, abstract template 8, providers 8,
# batch 8, tests 9, reasoning and evidence 3.
if __name__ == "__main__":
    unittest.main()
