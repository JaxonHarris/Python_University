"""Check your Week 2 lab. From the course folder run:

    python3 lessons/week_02/check_lab_week_02.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, same_text  # noqa: E402

lab = Lab(2, "Meridian community cinema")

BANDS = ("Family", "Teen", "Adult")


def band(age):
    return "Family" if age <= 12 else "Teen" if age <= 17 else "Adult"


def bands_in(run):
    return [b for line in run.lines for b in BANDS if b.lower() in line.lower()]


lab.part("Part 1 · Plan")
predictions = lab.value("PREDICTIONS")
if isinstance(predictions, dict):
    for age in (0, 12, 13, 17, 18, 120):
        guess = predictions.get(age, Ellipsis)
        if guess is Ellipsis or guess is None or guess == "":
            lab.todo("prediction for age %d" % age)
        else:
            lab.check(same_text(guess, band(age)), "prediction for age %d: %r" % (age, guess),
                      "Look at the rule table again. Is %d inside that range?" % age)
elif predictions is not None:
    lab.fix("PREDICTIONS should stay a dictionary like the starter.")

lab.part("Parts 2 and 3 · Validate and decide")
started = lab.run(["13"])
if started.asked == 0 and not started.problem():
    lab.todo("your program does not ask for an age yet",
             "Use input() inside a loop in Part 2.")
else:
    for age in (0, 12, 13, 17, 18, 120):
        run = lab.run([str(age)])
        label = "age %d" % age
        found = bands_in(run)
        if run.status == "more_input":
            lab.fix(label + ": your program rejected it and asked again",
                    "Ages 0 through 120 are all valid. Check the range test.")
        elif run.problem():
            lab.fix(label + ": your program " + run.problem())
        elif not found:
            lab.todo(label + ": no band printed yet", "Add the if/elif/else chain in Part 3.")
        elif len(found) > 1:
            lab.fix(label + ": printed %d bands" % len(found), "Print exactly one band per run.")
        else:
            lab.check(found[0] == band(age), label + ": " + found[0],
                      "Check the boundary in your chain. %d belongs to %s." % (age, band(age)))
    run = lab.run(["", "abc", "-1", "121", "13"])
    found = bands_in(run)
    label = "entries blank, abc, -1, 121, then 13"
    if run.problem() and run.status != "more_input":
        lab.fix(label + ": your program " + run.problem(),
                "Convert with int() only after the text passes .isdigit().")
    elif run.status == "more_input":
        lab.fix(label + ": it never accepted 13", "13 is a valid age.")
    elif run.asked < 5:
        lab.fix(label + ": it stopped after %d entries" % run.asked,
                "Each rejected entry should lead to another input().")
    elif found != ["Teen"]:
        lab.fix(label + ": printed %s" % (found or "no band"),
                "A rejected entry must never produce a band. Only 13 should print Teen.")
    else:
        lab.done(label + ": four retries, then Teen")

lab.part("Part 4 · Check")
lab.matches("RETRIES", 4,
            "the number of retry messages in the blank/abc/-1/121/13 run",
            "Count the messages asking again. There is one per rejected entry.")
lab.matches("FINAL_BAND", "Teen", "the band printed at the end of that run",
            same=same_text)
lab.matches("BAND_FOR_18", "Adult", "the band printed for 18", same=same_text)
lab.text("COMPARISON", "say whether all six ages matched your predictions")

lab.part("Part 5 · Reflect")
lab.text("REFLECTION", "write 3 to 5 sentences", low=3, high=5)

lab.finish()
