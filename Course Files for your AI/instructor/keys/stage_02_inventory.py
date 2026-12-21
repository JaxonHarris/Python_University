"""Private instructor reference. Synthetic inventory only."""
import argparse
import csv
from pathlib import Path

HEADER = ["Branch", "ItemID", "Quantity"]
BRANCHES = {"Main", "West", "Bay, East"}


class HeaderError(ValueError):
    pass


def parse_row(fields: list[str]) -> tuple[str, int, int]:
    if len(fields) != 3:
        raise ValueError("wrong width")
    branch, code, units = [field.strip() for field in fields]
    if branch not in BRANCHES:
        raise ValueError("unknown branch")
    for field in (code, units):
        if not (1 <= len(field) <= 6 and field.isascii() and field.isdigit()):
            raise ValueError("invalid decimal field")
    item = int(code)
    if item == 0:
        raise ValueError("zero item")
    return branch, item, int(units)


def aggregate(rows) -> tuple[dict[tuple[str, int], int], int, int]:
    totals = {}
    accepted = rejected = 0
    for fields in rows:
        try:
            branch, item, quantity = parse_row(fields)
        except ValueError:
            rejected += 1
            continue
        key = (branch, item)
        totals[key] = totals.get(key, 0) + quantity
        accepted += 1
    return totals, accepted, rejected


def load_inventory(path: Path) -> tuple[dict[tuple[str, int], int], int, int]:
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != HEADER:
            raise HeaderError("invalid header")
        return aggregate(reader)


def write_report(path: Path, totals: dict[tuple[str, int], int]) -> None:
    with path.open("x", encoding="utf-8", newline="") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(HEADER)
        for branch, item in sorted(totals):
            writer.writerow([branch, item, totals[(branch, item)]])


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Summarize synthetic branch inventory")
    parser.add_argument("--input", type=Path, required=True, help="UTF-8 source CSV")
    parser.add_argument("--output", type=Path, required=True, help="new report CSV")
    args = parser.parse_args(argv)
    try:
        totals, accepted, rejected = load_inventory(args.input)
    except FileNotFoundError:
        parser.error("missing input")
    except HeaderError:
        parser.error("invalid header")
    except (OSError, UnicodeError, csv.Error):
        parser.error("unreadable input")
    try:
        write_report(args.output, totals)
    except FileExistsError:
        parser.error("output exists")
    except OSError:
        parser.error("unwritable output")
    print(f"accepted={accepted} rejected={rejected} groups={len(totals)}")


if __name__ == "__main__":
    main()
