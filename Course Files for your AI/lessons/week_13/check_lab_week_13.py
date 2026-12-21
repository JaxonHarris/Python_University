"""Check your Week 13 lab. From the course folder run:

    python3 lessons/week_13/check_lab_week_13.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(13, "Label printer audit")

SAMPLE = [" ABCD\n", "  ", "éAB", "e\u0301AB", "Ω7", "12345"]


def process(labels, order=("clean", "limit")):
    accepted, blank, wide = [], 0, 0
    for label in labels:
        value = label
        problem = None
        for step in order:
            if step == "clean":
                value = value.strip()
                if not value:
                    problem = "blank"
                    break
            elif len(value.encode("utf-8")) > 4:
                problem = "wide"
                break
        if problem == "blank":
            blank += 1
        elif problem == "wide":
            wide += 1
        else:
            accepted.append(value)
    return accepted, blank, wide, len(labels)


def defined(name):
    return any(isinstance(node, ast.ClassDef) and node.name == name for node in ast.parse(lab.source).body)


SETUP = '''
def _raises(func, *args):
    try:
        func(*args)
    except Exception as error:
        return (type(error).__name__, str(error))
    return None

def _process(labels):
    before = list(labels)
    result = process(labels)
    return (result, labels == before)
'''

lab.part("Part 1 · Two exceptions")
run = lab.run(main=False, setup=SETUP, calls=[
    "(issubclass(BlankLabel, ValueError), issubclass(TooWide, ValueError), "
    "issubclass(BlankLabel, TooWide) or issubclass(TooWide, BlankLabel))"])
if not (defined("BlankLabel") and defined("TooWide")):
    lab.todo("define BlankLabel and TooWide")
elif lab.loaded(run):
    lab.returns(run.calls[0], (True, True, False), "BlankLabel and TooWide are separate ValueError subclasses",
                "Write class BlankLabel(ValueError): and class TooWide(ValueError): with pass.")

lab.part("Part 2 · Cooperative steps")
run = lab.run(main=False, setup=SETUP, calls=[
    "Clean().prepare('  ab \\n')", "_raises(Clean().prepare, ' \\t ')",
    "Limit().prepare('éAB')", "_raises(Limit().prepare, 'e\\u0301AB')", "Limit().prepare('Ω7')",
    "_raises(Limit().prepare, '12345')"])
if lab.untouched("Clean.prepare") or lab.untouched("Limit.prepare"):
    lab.todo("Clean.prepare and Limit.prepare are not written yet")
elif lab.loaded(run):
    clean, blank, fits, accent, omega, five = run.calls
    lab.returns(clean, "ab", "Clean strips whitespace and passes the value on")
    lab.check(blank.ok and blank.value is not None and blank.value[0] == "BlankLabel",
              "Clean raises BlankLabel for whitespace only")
    lab.returns(fits, "éAB", "Limit accepts éAB (exactly four UTF-8 bytes)",
                "Measure len(text.encode(\"utf-8\")), not len(text).")
    lab.check(accent.ok and accent.value is not None and accent.value[0] == "TooWide",
              "Limit raises TooWide for e + combining accent + AB (five bytes)")
    lab.returns(omega, "Ω7", "Limit accepts Ω7")
    lab.check(five.ok and five.value is not None and five.value[0] == "TooWide", "Limit raises TooWide for 12345")
    leaked = [v for v in (blank, accent, five) if v.ok and v.value and any(s.strip() and s.strip() in v.value[1]
                                                                          for s in SAMPLE)]
    lab.check(not leaked, "the error messages do not repeat the input", "Use fixed messages such as \"blank\".")
    tree = ast.parse(lab.source)
    supers = {node.name for node in tree.body if isinstance(node, ast.ClassDef)
              and "super" in {getattr(c.func, "id", "") for c in ast.walk(node) if isinstance(c, ast.Call)}}
    lab.check({"Clean", "Limit"} <= supers, "Clean and Limit both delegate with super()",
              "Return super().prepare(value) instead of returning the value directly.")

lab.part("Part 3 · The printer")
run = lab.run(main=False, calls=["[c.__name__ for c in Printer.__mro__]"])
want = ["Printer", "Clean", "Limit", "Base", "object"]
if not defined("Printer"):
    lab.todo("define Printer")
elif lab.loaded(run):
    lab.returns(run.calls[0], want, "Printer's MRO is Printer, Clean, Limit, Base, object",
                "List Clean before Limit in the class line so trimming happens first.")
lab.matches("MRO", want, "list Printer's MRO", "Print [c.__name__ for c in Printer.__mro__] and copy it.")

lab.part("Part 4 · Process a batch")
cases = [("the sample", SAMPLE), ("an empty list", []), ("two tabs and an exact boundary", ["\tAB\t", "ABCD", "ABCDE"])]
run = lab.run(main=False, setup=SETUP, calls=["_process(%r)" % (labels,) for _, labels in cases] +
              ["_raises(process, [None])"])
if lab.untouched("process"):
    lab.todo("process is not written yet")
elif lab.loaded(run):
    for (label, labels), call in zip(cases, run.calls):
        lab.returns(call, (process(labels), True), "process on " + label,
                    "Return (accepted, blank, wide, attempts) and leave the list unchanged.")
    unexpected = run.calls[-1]
    lab.check(unexpected.ok and unexpected.value is not None and unexpected.value[0] == "AttributeError",
              "unexpected errors are not caught", "Catch only BlankLabel and TooWide.")

lab.part("Part 5 · Tests and evidence")
tests = lab.run(args=["-v"], timeout=20)
ran = re.search(r"Ran (\d+) tests?", tests.stderr)
count = int(ran.group(1)) if ran else 0
if lab.untouched("PrinterTests"):
    lab.todo("PrinterTests has no tests yet")
elif not ran:
    lab.fix("running your file with -v did not run the tests",
            "Add if __name__ == \"__main__\": unittest.main() at the end of the code.")
else:
    lab.check(count >= 5, "your file runs %d tests" % count, "Write at least five test methods.")
    lab.check(tests.code in (0, None) and "OK" in tests.stderr, "all of your tests pass",
              "Click Run tests and read the failures.")
lab.text("TRACE", "trace \" ABCD\\n\" through each class", low=2, high=5)
lab.matches("SWAPPED_RESULT", process(SAMPLE, ("limit", "clean")), "the result with the bases swapped",
            "With Limit first, the size is checked before stripping. Swap the bases, run it, then put them back.")
lab.text("BYTES_REASON", "explain why the printer counts bytes", low=1, high=3)
if ran:
    lab.matches("TESTS_RUN", count, "record how many tests ran", "Copy N from the line Ran N tests.")
else:
    lab.filled("TESTS_RUN", "record how many tests ran")

lab.finish()
