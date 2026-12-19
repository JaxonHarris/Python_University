"""Check your Week 1 lab. From the course folder run:

    python3 lessons/week_01/check_lab_week_01.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, close, numbers, same_text  # noqa: E402

lab = Lab(1, "Meridian greenhouse temperature converter")

RULES = {"c": lambda t: t, "k": lambda t: t + 273.15, "f": lambda t: t * 9 / 5 + 32}
CASES = [("0", "f"), ("100", "f"), ("-40", "f"), ("36.5", "c"), ("0", "k")]
NAMES = {"c": "Celsius", "k": "Kelvin", "f": "Fahrenheit"}

lab.part("Part 1 · Predict")
predictions = lab.value("PREDICTIONS")
if isinstance(predictions, dict):
    for reading, unit in CASES:
        key = "%s %s" % (reading, unit)
        guess = predictions.get(key, Ellipsis)
        if guess is Ellipsis or guess is None:
            lab.todo("prediction for %s" % key)
        elif not isinstance(guess, (int, float)) or isinstance(guess, bool):
            lab.fix("prediction for %s should be a number, like 12.5" % key)
        else:
            lab.check(close(guess, RULES[unit](float(reading)), 1e-3),
                      "prediction for %s: %s" % (key, guess),
                      "That does not follow the %s rule. Work it out again." % unit)
elif predictions is not None:
    lab.fix("PREDICTIONS should stay a dictionary like the starter.")

lab.part("Part 2 · Build")
for reading, unit in CASES:
    run = lab.run([unit, reading])
    label = "unit %s, reading %s" % (unit, reading)
    if run.problem():
        lab.fix(label + ": your program " + run.problem())
        continue
    want = RULES[unit](float(reading))
    shown = numbers(run.out)
    if not run.lines:
        lab.todo(label + ": nothing printed yet",
                 "Add the print statement at the TODO in Part 2.")
    elif "None" in run.out:
        lab.todo(label + ": printed None", "Replace the None for %s with a calculation." % NAMES[unit])
    elif not any(close(n, want) for n in shown):
        lab.fix(label + ": printed %r" % run.lines[-1],
                "Check the %s calculation against the rule in Part 1." % NAMES[unit])
    elif unit not in run.lines[-1].lower():
        lab.fix(label + ": the number is right, but show the unit too, e.g. 32.0 f")
    else:
        lab.done(label + ": %s" % run.lines[-1])

lab.part("Part 3 · Check")
bad_unit = lab.run(["x"])
bad_reading = lab.run(["f", "cold"])
for name, run, how in [("BAD_UNIT_MESSAGE", bad_unit, "unit x"),
                       ("BAD_READING_MESSAGE", bad_reading, "unit f, reading cold")]:
    actual = run.lines[-1] if run.lines else ""
    if run.problem():
        lab.fix("%s: for %s your program %s" % (name, how, run.problem()))
    elif not actual:
        lab.fix("%s: your program printed nothing for %s" % (name, how),
                "Keep the input guard from the starter.")
    elif lab.filled(name, "copy the message your program prints for %s" % how):
        lab.check(same_text(lab.answers[name], actual), "%s: %r" % (name, lab.answers[name]),
                  "Your program actually prints %r. Run it again and copy that." % actual)
lab.text("COMPARISON", "say whether each run matched your prediction")

lab.part("Part 4 · Reflect")
lab.text("REFLECTION", "write 3 to 5 sentences", low=3, high=5)

lab.finish()
