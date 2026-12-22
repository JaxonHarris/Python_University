"""Check your Week 8 lab. From the course folder run:

    python3 lessons/week_08/check_lab_week_08.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(8, "Meridian Library reservation desk audit")

ARRIVALS = [("R8", 4, 2), ("Z1", 7, 3), ("A3", 7, 1), ("F5", 0, 4), ("C6", 4, 2)]
SERVICE = sorted(ARRIVALS, key=lambda row: row[1], reverse=True)
ORDER = [row[0] for row in SERVICE]
TIED = [("Y2", 3, 1), ("M4", 3, 2), ("B9", 3, 5)]
BIG_LAST = [("K1", 2, 1), ("K2", 1, 2), ("K3", 0, 9)]


def books(rows, n):
    return sum(row[2] for row in rows[:n])


def function(name):
    for node in ast.parse(lab.source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def calls_in(node):
    names = set()
    for item in ast.walk(node):
        if isinstance(item, ast.Call):
            func = item.func
            names.add(func.id if isinstance(func, ast.Name) else getattr(func, "attr", ""))
    return names


def table(text):
    found = []
    for line in text.splitlines():
        match = re.match(r"\s*(\d+)\D+?(-?\d+)\D+?(-?\d+)\D+?(True|False)\s*$", line)
        if match:
            found.append((int(match.group(1)), int(match.group(2)), int(match.group(3)), match.group(4) == "True"))
    return found


EXPECTED_TABLE = [(n, books(SERVICE, n), books(SERVICE, n), True) for n in range(len(SERVICE) + 1)]

lab.part("Part 1 · Service order")
lab.matches("PREDICTED_ORDER", ORDER, "predict the service order as a list of ticket IDs",
            "Longest wait first. Equal waits keep their arrival order.")
full = lab.run(calls=["arrivals"])
if lab.loaded(full, "running your lab"):
    service_lines = [line for line in full.lines if "service" in line.lower()]
    arrival_lines = [line for line in full.lines if "arrival" in line.lower()]
    if not service_lines:
        lab.todo("print the service view with a label such as Service:")
    else:
        ids = re.findall(r"[A-Z]\d", service_lines[0])
        lab.check(ids == ORDER, "the service view is %s" % " ".join(ids),
                  "Sort by waiting days, longest first, and do not break ties by ticket ID.")
    if arrival_lines:
        lab.check(re.findall(r"[A-Z]\d", arrival_lines[0]) == [r[0] for r in ARRIVALS],
                  "the arrival list is printed in its original order")
    else:
        lab.todo("print the arrival list with a label such as Arrival:")
    if service_lines and full.calls and full.calls[0].ok:
        lab.check(full.calls[0].value == ARRIVALS, "arrivals is unchanged after sorting",
                  "Use sorted() to make a new view instead of sorting arrivals in place.")
    sorts = [node for node in ast.walk(ast.parse(lab.source)) if isinstance(node, ast.Call)
             and (getattr(node.func, "id", "") == "sorted" or getattr(node.func, "attr", "") == "sort")]
    keys = [kw.value for node in sorts for kw in node.keywords if kw.arg == "key"]
    if service_lines:
        lab.check(any(isinstance(k, ast.Name) for k in keys), "the sort uses a named key function",
                  "Define a function such as def days(row): and pass key=days.")

lab.part("Parts 2 and 3 · Two ways to count books")
cases = [(SERVICE, n) for n in range(len(SERVICE) + 1)] + [([], 0), (TIED, 3), (BIG_LAST, 3), (BIG_LAST, 2)]
calls = ["%s(%r, %d)" % (name, rows, n) for name in ("books_recursive", "books_loop") for rows, n in cases]
run = lab.run(main=False, calls=calls)
if lab.loaded(run):
    for index, name in enumerate(("books_recursive", "books_loop")):
        if lab.untouched(name):
            lab.todo("%s is not written yet" % name)
            continue
        results = run.calls[index * len(cases):(index + 1) * len(cases)]
        bad = [(rows, n, call) for (rows, n), call in zip(cases, results) if not call.ok or call.value != books(rows, n)]
        if bad:
            rows, n, call = bad[0]
            got = call.value if call.ok else "an error: " + call.error
            lab.fix("%s(..., %d) on a %d-row queue gave %r, expected %d" % (name, n, len(rows), got, books(rows, n)),
                    "Count the third field (books) of the first n rows.")
        else:
            lab.done("%s gives the right totals for %d prefixes" % (name, len(cases)))
    node = function("books_recursive")
    if node and not lab.untouched("books_recursive"):
        problems = []
        if "books_recursive" not in calls_in(node):
            problems.append("it never calls itself")
        if any(isinstance(item, ast.Slice) for item in ast.walk(node)):
            problems.append("it slices the list")
        if "sum" in calls_in(node):
            problems.append("it uses sum()")
        lab.check(not problems, "books_recursive is truly recursive with no slicing or sum()",
                  "Fix: " + ", ".join(problems) + ".")
    node = function("books_loop")
    if node and not lab.untouched("books_loop"):
        loops = any(isinstance(item, (ast.For, ast.While)) for item in ast.walk(node))
        lab.check(loops and "books_recursive" not in calls_in(node),
                  "books_loop uses its own loop", "Use a for loop and do not call books_recursive.")

lab.part("Part 4 · Comparison table")
if not lab.loaded(full, "running your lab"):
    pass
else:
    printed = table(full.out)
    if not printed:
        lab.todo("the table is not printed yet", "Print n, both totals and True/False on each row.")
    else:
        lab.check(printed == EXPECTED_TABLE, "the table has a row for each prefix 0 to 5",
                  "Expected six rows, n from 0 through 5, each with both totals and True.")
    preserved = [line for line in full.lines if "preserved" in line.lower()]
    if preserved:
        lab.check("true" in preserved[0].lower(), "the snapshot check prints True")
    else:
        lab.todo("print the snapshot check with a label such as Preserved:")
saved = lab.path.parent / "table.txt"
if lab.path != lab.starter_path:
    if saved.is_file():
        lab.check(table(saved.read_text(encoding="utf-8")) == EXPECTED_TABLE, "table.txt holds the six table rows")
    else:
        lab.todo("table.txt: add a file with this name and paste the printed output into it")
hand = lab.value("HAND_CHECK")
if isinstance(hand, dict):
    for n in (1, 2):
        value = hand.get(n, Ellipsis)
        if value is Ellipsis or value is None:
            lab.todo("HAND_CHECK for the first %d service row%s" % (n, "s" if n > 1 else ""))
        else:
            lab.check(value == books(SERVICE, n), "HAND_CHECK for %d: %s" % (n, value),
                      "Which ticket is served first? Add up its books by hand.")

lab.part("Part 5 · Edge cases and advice")
lab.text("EDGE_NOTES", "record expected and observed results for the four edge cases", low=2, high=6)
lab.text("LONG_QUEUE_REASON", "explain when the loop is the safer choice", low=1, high=3)

lab.finish()
