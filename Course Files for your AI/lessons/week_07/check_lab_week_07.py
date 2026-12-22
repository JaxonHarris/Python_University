"""Check your Week 7 lab. From the course folder run:

    python3 lessons/week_07/check_lab_week_07.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(7, "Catalog lookup study")


def linear(ids, target):
    for i, value in enumerate(ids):
        if value == target:
            return i, i + 1
    return -1, len(ids)


def binary(ids, target):
    low, high, probes = 0, len(ids) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        probes += 1
        if ids[mid] == target:
            return mid, probes
        if ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes


def rows():
    for n in (7, 15, 31):
        ids = list(range(1, n + 1))
        for target in (1, (n + 1) // 2, n, n + 1):
            (i, a), (j, b) = linear(ids, target), binary(ids, target)
            yield [n, target, i, j, a, b]


def table_rows(text):
    """Rows of six integers found in printed or saved table text."""
    found = []
    for line in text.splitlines():
        values = [int(v) for v in re.findall(r"-?\d+", line)]
        if len(values) >= 6:
            found.append(values[:6])
    return found


EDGES = {"empty": ([], 5), "one-item hit": ([5], 5), "one-item miss": ([5], 9)}
CASES = [(list(range(1, n + 1)), t) for n in (7, 15, 31) for t in (1, (n + 1) // 2, n, n + 1)]
CASES += [([2, 4, 8, 10], 6), ([2, 4, 8, 10], 10), ([2, 4, 8, 10], 1), ([3, 9], 9)]
CASES += list(EDGES.values())

lab.part("Parts 1 and 2 · Two searches")
calls = ["linear(%r, %r)" % case for case in CASES] + ["binary(%r, %r)" % case for case in CASES]
run = lab.run(main=False, calls=calls, timeout=8)
if lab.loaded(run):
    for name, model, results in (("linear", linear, run.calls[:len(CASES)]),
                                 ("binary", binary, run.calls[len(CASES):])):
        if lab.untouched(name):
            lab.todo("%s is not written yet" % name)
            continue
        bad = [(case, call) for case, call in zip(CASES, results)
               if not call.ok or call.value != model(*case)]
        if not bad:
            lab.done("%s returns the right (index, probes) for %d searches" % (name, len(CASES)))
        else:
            (ids, target), call = bad[0]
            shown = ids if len(ids) <= 6 else "1..%d" % len(ids)
            got = call.value if call.ok else "an error: " + call.error
            lab.fix("%s(%s, %d) gave %r, expected %r (%d searches differ)"
                    % (name, shown, target, got, model(ids, target), len(bad)),
                    "Count one probe per inspected position." if name == "linear" else
                    "Use mid = (low + high) // 2 and move low or high past mid each pass.")
    if not lab.untouched("binary"):
        tree = next((n for n in ast.parse(lab.source).body
                     if isinstance(n, ast.FunctionDef) and n.name == "binary"), None)
        used = set()
        for node in ast.walk(tree) if tree else []:
            if isinstance(node, ast.Slice):
                used.add("slicing")
            elif isinstance(node, ast.Call):
                func = node.func
                name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", "")
                if name in ("sorted", "sort", "index", "bisect", "bisect_left", "bisect_right"):
                    used.add(name + "()")
            elif isinstance(node, ast.Compare) and any(isinstance(op, (ast.In, ast.NotIn)) for op in node.ops):
                used.add("the in operator")
        lab.check(not used, "binary avoids sorting, slicing and built-in searches",
                  "binary uses %s. Inspect positions with low, high and mid only." % ", ".join(sorted(used)))

lab.part("Part 3 · Comparison table")
full = lab.run(timeout=8)
expected = list(rows())
if lab.loaded(full, "running your lab"):
    printed = table_rows(full.out)
    if not printed:
        lab.todo("the table is not printed yet")
    else:
        lab.check(printed == expected, "the printed table has the 12 expected rows",
                  "Found %d rows. Each row needs size, target, both indexes and both probe counts, "
                  "in the heading's order." % len(printed))
        lab.check("size" in full.out.lower() and "probes" in full.out.lower(), "the table has its heading")
table = lab.path.parent / "table.txt"
if lab.path != lab.starter_path:
    if table.is_file():
        lab.check(table_rows(table.read_text(encoding="utf-8")) == expected,
                  "table.txt matches the expected table", "Save the table your finished program prints.")
    else:
        lab.todo("table.txt: add a file with this name and paste the printed table into it")

lab.part("Part 4 · Edge cases and a trace")
predicted, observed = lab.value("EDGE_PREDICTED"), lab.value("EDGE_OBSERVED")
for name, (ids, target) in EDGES.items():
    if isinstance(predicted, dict):
        value = predicted.get(name, Ellipsis)
        if value is Ellipsis or value is None:
            lab.todo("EDGE_PREDICTED for %s" % name)
        else:
            lab.check(isinstance(value, tuple) and len(value) == 2, "EDGE_PREDICTED for %s: %s" % (name, value),
                      "Write an (index, probes) pair such as (0, 1).")
    if isinstance(observed, dict):
        value = observed.get(name, Ellipsis)
        if value is Ellipsis or value is None:
            lab.todo("EDGE_OBSERVED for %s" % name)
        else:
            lab.check(value == linear(ids, target), "EDGE_OBSERVED for %s: %s" % (name, value),
                      "Call both functions with that case and copy what they return.")
lab.matches("BINARY_TRACE", [(0, 3, 1), (2, 3, 2)], "list the (low, high, mid) triples for 6",
            "Start with low 0 and high 3. After each pass, move one bound past mid. "
            "Stop when low passes high.")

lab.part("Part 5 · Recommendation memo")
if lab.filled("MEMO", "write the 70–110 word memo"):
    words = len(lab.answers["MEMO"].split())
    if not 70 <= words <= 110:
        lab.fix("MEMO has %d words; aim for 70 to 110." % words)
    elif len(re.findall(r"\d+", lab.answers["MEMO"])) < 2:
        lab.fix("MEMO should cite at least two measured probe counts from your table.")
    else:
        lab.done("MEMO written (%d words, cites measurements)" % words)

lab.finish()
