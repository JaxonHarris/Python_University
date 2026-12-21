"""Check your Week 12 lab. From the course folder run:

    python3 lessons/week_12/check_lab_week_12.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import csv
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(12, "Catalog request audit")

SAMPLE = ["tag,count", "Z,2", "A,3", "Z,1", "M,?", "K,-1", '"Bay, East",0', ",2", "short"]


def audit(lines):
    rows = list(csv.reader(lines))
    if not rows or rows[0] != ["tag", "count"]:
        raise ValueError("wrong header")
    totals, rejected = {}, 0
    for row in rows[1:]:
        try:
            amount = int(row[1]) if len(row) == 2 and row[0].strip() else -1
        except ValueError:
            amount = -1
        if amount < 0:
            rejected += 1
        else:
            totals[row[0].strip()] = totals.get(row[0].strip(), 0) + amount
    return sorted(totals.items(), key=lambda pair: pair[1], reverse=True), rejected


def method(cls, name):
    for node in ast.parse(lab.source).body:
        if isinstance(node, ast.ClassDef) and node.name == cls:
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return item
    return None


SETUP = '''
def _report(lines):
    before = list(lines)
    catalog = audit(lines)
    return (catalog.ranked(), catalog.rejected, lines == before)

def _rows():
    catalog = Catalog()
    rows = [["Z", "2"], [" A ", "3"], ["Z", "1"], ["M", "?"], ["K", "-1"], ["Bay, East", "0"],
            ["", "2"], ["  ", "1"], ["short"], ["X", "1", "2"]]
    copies = [list(row) for row in rows]
    for row in rows:
        catalog.add(row)
    return (catalog.totals, catalog.rejected, rows == copies)

def _fresh():
    first, second = Catalog(), Catalog()
    first.add(["A", "1"])
    return (first.totals, second.totals, second.rejected)

def _ranked_keeps_totals():
    catalog = Catalog()
    for row in (["B", "1"], ["A", "5"], ["C", "1"]):
        catalog.add(row)
    before = dict(catalog.totals)
    first = catalog.ranked()
    first.append(("Q", 9))
    return (catalog.ranked(), catalog.totals == before, list(catalog.totals))

def _header(lines):
    try:
        audit(lines)
    except ValueError:
        return "ValueError"
    return "accepted"
'''

lab.part("Parts 1 to 3 · The catalog")
run = lab.run(main=False, setup=SETUP, calls=[
    "(Catalog().totals, Catalog().rejected)", "_fresh()", "_rows()", "_ranked_keeps_totals()"])
if lab.untouched("Catalog.__init__"):
    lab.todo("Catalog.__init__ is not written yet")
elif lab.loaded(run):
    empty, fresh, rows, ranked = run.calls
    lab.returns(empty, ({}, 0), "a new Catalog starts with empty totals and 0 rejected")
    lab.returns(fresh, ({"A": 1}, {}, 0), "each Catalog has its own totals",
                "Create the dictionary inside __init__.")
    node = method("Catalog", "__init__")
    annotated = node is not None and any(
        isinstance(item, ast.AnnAssign) and "dict" in ast.dump(item.annotation)
        for item in ast.walk(node))
    lab.check(annotated, "totals is annotated with key and value types",
              "Write self.totals: dict[str, int] = {}.")
    if lab.untouched("Catalog.add"):
        lab.todo("Catalog.add is not written yet")
    else:
        lab.returns(rows, ({"Z": 3, "A": 3, "Bay, East": 0}, 6, True),
                    "add validates ten rows: 4 kept, 6 rejected, rows unchanged",
                    "Two fields, a nonblank stripped ID and int(count) >= 0. Keep zero.")
    if lab.untouched("Catalog.ranked"):
        lab.todo("Catalog.ranked is not written yet")
    else:
        lab.returns(ranked, ([("A", 5), ("B", 1), ("C", 1)], True, ["B", "A", "C"]),
                    "ranked sorts by total, keeps ties in first-seen order and returns a new list",
                    "Use sorted(..., key=a_named_function, reverse=True) on totals.items().")
        node = method("Catalog", "ranked")
        named = node is not None and any(
            isinstance(kw.value, ast.Name) for item in ast.walk(node) if isinstance(item, ast.Call)
            for kw in item.keywords if kw.arg == "key")
        lab.check(named, "ranked uses a named key function", "Define def quantity(pair): and pass key=quantity.")
        lab.check(node is not None and node.returns is not None, "ranked has a return type annotation",
                  "Add -> list[tuple[str, int]] to the def line.")

lab.part("Part 4 · Read the CSV lines")
cases = [("the sample", SAMPLE), ("header alone", ["tag,count"]),
         ("two quoted rows", ["tag,count", '"Bay, East",2', ' "Bay, East" ,1']),
         ("a tie after an invalid first row", ["tag,count", "X,bad", "Y,1", "X,1"])]
run = lab.run(main=False, setup=SETUP, calls=["_report(%r)" % lines for _, lines in cases] +
              ["_header([])", "_header(['count,tag'])", "_header(['tag, count'])"])
if lab.untouched("audit"):
    lab.todo("audit is not written yet")
elif lab.loaded(run):
    for (label, lines), call in zip(cases, run.calls):
        ranking, rejected = audit(lines)
        lab.returns(call, (ranking, rejected, True), "audit on " + label,
                    "Check the header, add each row, then rank. Leave the input list alone.")
    for label, call in zip(("no lines", "the header count,tag", "the header tag, count"), run.calls[len(cases):]):
        lab.returns(call, "ValueError", "audit raises ValueError for " + label,
                    "Compare the first row with exactly [\"tag\", \"count\"].")

lab.part("Part 5 · Your tests and evidence")
tests = lab.run(args=["-v"], timeout=20)
ran = re.search(r"Ran (\d+) tests?", tests.stderr)
count = int(ran.group(1)) if ran else 0
if lab.untouched("AuditTests"):
    lab.todo("AuditTests has no tests yet")
elif not ran:
    lab.fix("running your file with -v did not run the tests",
            "Add if __name__ == \"__main__\": unittest.main() at the end of the code.")
else:
    lab.check(count >= 5, "your file runs %d tests" % count, "Write at least five test methods.")
    lab.check(tests.status == "exit" and tests.code in (0, None) and "OK" in tests.stderr,
              "all of your tests pass", "Run python3 lab_week_12.py -v and read the failures.")
ranking, rejected = audit(SAMPLE)
lab.filled("PREDICTED_RANKING", "predict the sample ranking") and lab.done("PREDICTED_RANKING written")
lab.matches("OBSERVED_RANKING", ranking, "record what audit(SAMPLE).ranked() returned",
            "Print audit(SAMPLE).ranked() and copy the list of pairs.")
lab.matches("SAMPLE_REJECTED", rejected, "record audit(SAMPLE).rejected")
if ran:
    lab.matches("TESTS_RUN", count, "record how many tests ran", "Copy N from the line Ran N tests.")
else:
    lab.filled("TESTS_RUN", "record how many tests ran")
lab.text("WHY_NOT_ID_ORDER", "explain why the ranking is not in ID order", low=1, high=3)

lab.finish()
