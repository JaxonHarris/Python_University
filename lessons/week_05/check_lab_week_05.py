"""Check your Week 5 lab. From the course folder run:

    python3 lessons/week_05/check_lab_week_05.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, same_text  # noqa: E402

lab = Lab(5, "Meridian Library inventory reconciliation")

EXPECTED = {"P4", "P9", "P2", "P5"}
LOG = [("P9", "North"), ("P2", "South"), ("P9", "North"),
       ("Q1", "North"), ("P4", "North"), ("Q1", "North")]
LATE = ("P5", "North")


def reconcile(rows, branch, expected_ids):
    visits, seen, repeats = [], set(), []
    for book, site in rows:
        if site != branch:
            continue
        visits.append(book)
        if book in seen:
            repeats.append(book)
        seen.add(book)
    return {"events": len(visits), "repeats": repeats, "matched": expected_ids & seen,
            "missing": expected_ids - seen, "unexpected": seen - expected_ids}


lab.part("Part 1 · Trace")
trace = lab.value("TRACE")
want = ["first scan", "ignored", "repeat", "first scan", "first scan", "repeat"]
if isinstance(trace, list) and len(trace) == len(LOG):
    for row, guess, right in zip(LOG, trace, want):
        if guess is Ellipsis or not guess:
            lab.todo("trace for %s" % (row,))
        elif str(guess).lower() not in ("ignored", "first scan", "repeat"):
            lab.fix("trace for %s: use \"ignored\", \"first scan\" or \"repeat\"" % (row,))
        else:
            lab.check(same_text(guess, right), "trace for %s: %s" % (row, guess),
                      "Only North rows count. Has this book already been scanned at North?")
elif trace is not None:
    lab.fix("TRACE should be a list with one answer per event, like the starter.")

lab.part("Parts 2 and 3 · Reconcile")
cases = [
    ("the sample log", LOG, EXPECTED),
    ("the log plus the late scan", LOG + [LATE], EXPECTED),
    ("no scans", [], EXPECTED),
    ("three identical North scans", [("P4", "North")] * 3, {"P4"}),
    ("the late scan at South", LOG + [("P5", "South")], EXPECTED),
    ("an unexpected repeat first", [("Z1", "North"), ("Z1", "North"), ("P4", "South")], {"P4"}),
]
calls = ["(lambda R, E: [reconcile(R, 'North', E), R, E])(%r, %r)" % (rows, exp) for _, rows, exp in cases]
run = lab.run(main=False, calls=calls)
if lab.untouched("reconcile"):
    lab.todo("reconcile is not written yet")
elif lab.loaded(run):
    for (label, rows, exp), call in zip(cases, run.calls):
        if not call.ok:
            lab.fix("reconcile with %s raised %s" % (label, call.error))
            continue
        result, rows_after, exp_after = call.value
        right = reconcile(rows, "North", exp)
        if rows_after != rows or exp_after != exp:
            lab.fix("reconcile with %s changed its input" % label,
                    "Build new lists and sets. Never append to rows or edit expected_ids.")
        elif not isinstance(result, dict) or set(result) != set(right):
            lab.fix("reconcile with %s should return the five fields %s" % (label, sorted(right)))
        else:
            wrong = [key for key in right if result[key] != right[key]]
            lab.check(not wrong, "reconcile with %s" % label,
                      "Check the field%s %s." % ("s" if len(wrong) > 1 else "", ", ".join(wrong)))

lab.part("Part 4 · Report before and after")
full = lab.run(calls=["log", "expected"])
if lab.loaded(full, "running your copy"):
    text = full.out.lower()
    if not full.lines:
        lab.todo("reports: nothing printed yet", "Print one labeled report before and one after.")
    else:
        lab.check("before" in text and "after" in text, "reports are labeled before and after",
                  "Start the two reports with labels such as Before: and After:.")
        lab.check("p5" in text, "the reports show where P5 ends up",
                  "Print the matched and missing sets so the change is visible.")
    if full.lines and full.calls and full.calls[0].ok:
        lab.check(full.calls[0].value == LOG and full.calls[1].value == EXPECTED,
                  "log and expected are unchanged after your reports",
                  "Copy log into a snapshot and a working list. Append to the working list only.")
lab.text("WHAT_CHANGED", "say which discrepancy changed and why", low=1, high=3)
lab.text("WHY_REPEATS_SAME", "say why the repeats did not change", low=1, high=3)

lab.part("Part 5 · Edge cases and handoff")
lab.matches("NO_SCANS_FIELD", "missing", "name the field that still lists the expected books",
            "With no scans, which of the five fields holds all four expected IDs?",
            same=lambda a, b: same_text(str(a).strip('"\''), b))
lab.matches("THREE_SCANS_REPEATS", 2, "how many repeats three identical scans produce",
            "A repeat is every occurrence after the first.")
lab.matches("SOUTH_LATE_CHANGES_NORTH", False, "True or False",
            "Does a South scan count as a return at North?")
lab.text("HANDOFF", "write the two-sentence handoff", low=2, high=3)

lab.finish()
