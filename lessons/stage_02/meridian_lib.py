"""Stage 2 portfolio starter. Work on a copy beside test_meridian_lib.py.

See project.md for the exact contract. This file does no work until you
implement it. Use only synthetic inventory files in your practice folder.
"""
import argparse
import csv
from pathlib import Path

HEADER = ["Branch", "ItemID", "Quantity"]
BRANCHES = {"Main", "West", "Bay, East"}


def parse_row(fields: list[str]) -> tuple[str, int, int]:
    """Return a cleaned record. Raise ValueError for an invalid data row."""
    # TODO Validate shape, clean the fields and enforce both number rules.
    raise NotImplementedError


def aggregate(rows) -> tuple[dict[tuple[str, int], int], int, int]:
    """Consume data rows without a header. Return totals, accepted, rejected."""
    # TODO Count every record once. Keep the first valid zero for a key.
    raise NotImplementedError


def load_inventory(path: Path) -> tuple[dict[tuple[str, int], int], int, int]:
    """Read and validate the header before processing the remaining rows."""
    # TODO Distinguish a bad batch from an individual rejected record.
    raise NotImplementedError


def write_report(path: Path, totals: dict[tuple[str, int], int]) -> None:
    """Write deterministic CSV to a new path only."""
    # TODO Preserve previous reports. Sort by branch then numeric item ID.
    raise NotImplementedError


def main(argv=None) -> None:
    """Parse --input and --output, run the stages and report the outcome."""
    # TODO Handle expected failures with short messages. Never print row data.
    raise NotImplementedError


# TODO Add a main guard. Importing this module must stay quiet.
