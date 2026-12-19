"""Check your Week 3 lab. From the course folder run:

    python3 lessons/week_03/check_lab_week_03.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, same_text  # noqa: E402

lab = Lab(3, "Meridian Utilities alert scanner")

PRIVILEGES = {"ana": "operator", "ben": "viewer", "cy": "supervisor"}
LOG = ["ok ana", "warn ben", "ok kai", "ok ben", "crit cy", "ok ana"]
VARIANTS = {
    "crit ana, ok ben": ["crit ana", "ok ben"],
    "warn ana, ok kai, ok cy": ["warn ana", "ok kai", "ok cy"],
    "empty log": [],
}


def scan(log):
    """What a correct scanner prints and its (scanned, skipped) totals."""
    lines, scanned, skipped = [], 0, 0
    for entry in log:
        level, user = entry.split()
        scanned += 1
        if level == "warn":
            skipped += 1
            continue
        if level == "crit":
            lines.append("STOP: " + user)
            break
        lines.append(user + " " + PRIVILEGES.get(user, "no access"))
    return lines + ["Scanned: %d" % scanned, "Skipped: %d" % skipped], (scanned, skipped)


lab.part("Part 1 · Trace")
trace = lab.value("TRACE")
expected_trace = ["prints", "skipped", "prints", "prints", "prints", "not reached"]
if isinstance(trace, list):
    if len(trace) != len(LOG):
        lab.fix("TRACE should have one answer for each of the %d entries." % len(LOG))
    else:
        for entry, guess, want in zip(LOG, trace, expected_trace):
            if guess is Ellipsis or guess in ("", None):
                lab.todo("trace for %r" % entry)
            elif str(guess).lower() not in ("prints", "skipped", "not reached"):
                lab.fix("trace for %r: use \"prints\", \"skipped\" or \"not reached\"" % entry)
            else:
                lab.check(same_text(guess, want), "trace for %r: %s" % (entry, guess),
                          "Follow the rules in Part 2 one entry at a time. Does an earlier "
                          "entry stop the loop?")
elif trace is not None:
    lab.fix("TRACE should stay a list like the starter.")

lab.part("Parts 2 and 3 · Scan and totals")
first = lab.run()
expected_lines, _ = scan(LOG)
if not first.problem() and not first.lines:
    lab.todo("the sample log: nothing printed yet", "Write the loop in Part 2.")
else:
    lab.compare(first, expected_lines, "the sample log",
                "Compare with the rules in Part 2. Totals go after the loop.")
    for name, log in VARIANTS.items():
        lines, _ = scan(log)
        lab.compare(lab.run(replace={"log": log}), lines, "log " + name)

lab.part("Part 4 · Test other logs")
predicted = lab.value("PREDICTED")
observed = lab.value("OBSERVED")
for name, log in VARIANTS.items():
    counts = scan(log)[1]
    if isinstance(predicted, dict):
        guess = predicted.get(name, Ellipsis)
        if guess is Ellipsis or guess is None:
            lab.todo("PREDICTED for %s" % name)
        elif not (isinstance(guess, tuple) and len(guess) == 2):
            lab.fix("PREDICTED for %s should be a pair like (2, 1)" % name)
        else:
            lab.done("PREDICTED for %s: %s" % (name, guess))
    if isinstance(observed, dict):
        seen = observed.get(name, Ellipsis)
        if seen is Ellipsis or seen is None:
            lab.todo("OBSERVED for %s" % name)
        else:
            lab.check(seen == counts, "OBSERVED for %s: %s" % (name, seen),
                      "A correct scanner prints different totals for this log. Fix Parts 2 "
                      "and 3 first if needed, then run it again and copy the totals.")
lab.text("WARN_VS_CRIT", "explain why warnings and critical entries differ", low=2, high=4)

lab.finish()
