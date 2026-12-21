"""Check your Week 16 lab. From the course folder run:

    python3 lessons/week_16/check_lab_week_16.py

Add a path at the end to check a copy stored somewhere else.
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(16, "Meridian card registry")

SETUP = '''
def _entries():
    return {k: (v[0].__name__, v[1], v[2]) for k, v in Directory.entries.items()}

def _define(name="Bay", body="pass", clear=True, **options):
    if clear:
        Directory.entries.clear()
    words = ", ".join("%s=%r" % item for item in options.items())
    source = "class %s(Directory, Zone, metaclass=Form%s):\\n    %s\\n" % (name, ", " + words if words else "", body)
    space = dict(globals())
    try:
        exec(source, space)
    except Exception as error:
        return (type(error).__name__, _entries())
    cls = space[name]
    cls()
    cls()
    return ("ok", getattr(cls, "version", None), getattr(cls, "zone", None), _entries())

def _duplicate():
    Directory.entries.clear()
    _define("First", clear=False, revision=1, zone="A", key="X")
    return _define("Next", clear=False, revision=2, zone="B", key="X")

def _plain_form():
    try:
        made = Form("Plain", (), {}, revision=3)
    except Exception as error:
        return type(error).__name__
    return made.version
'''

GOOD = dict(revision=2, zone=" East ", key="B")
ENTRY = {"B": ("Bay", "East", 2)}


def define(**changes):
    options = dict(GOOD)
    body = changes.pop("body", "pass")
    for key, value in changes.items():
        if value is None:
            options.pop(key)
        else:
            options[key] = value
    return "_define(body=%r, **%r)" % (body, options)


lab.part("Part 1 · The metaclass")
run = lab.run(main=False, setup=SETUP, calls=[
    define(), define(revision=0), define(revision=-1), define(revision=True), define(revision=2.0),
    define(revision=None), define(body="version = 5"), "_plain_form()"])
if lab.untouched("Form"):
    lab.todo("Form.__new__ is not written yet")
elif lab.loaded(run):
    good, zero, negative, flag, number, missing, reserved, plain = run.calls
    lab.returns(plain, 3, "Form supplies version from revision",
                "Set namespace[\"version\"] = revision before calling super().__new__.")
    for label, call, error in (("revision=0", zero, "ValueError"), ("revision=-1", negative, "ValueError"),
                               ("revision=True", flag, "TypeError"), ("revision=2.0", number, "TypeError"),
                               ("no revision", missing, "TypeError"), ("a body that sets version", reserved, "ValueError")):
        lab.returns(call, (error, {}), "%s raises %s and registers nothing" % (label, error),
                    "Use type(revision) is not int for TypeError, then revision < 1 for ValueError.")

lab.part("Parts 2 and 3 · Two cooperative hooks")
run = lab.run(main=False, setup=SETUP, calls=[define(), define(zone="   "), "_duplicate()", define(extra=True),
                                              define(key=None)])
if lab.untouched("Zone") or lab.untouched("Directory"):
    lab.todo("Zone and Directory hooks are not written yet")
elif lab.loaded(run):
    good, blank, duplicate, extra, no_key = run.calls
    lab.returns(good, ("ok", 2, "East", ENTRY),
                "Bay registers (Bay, \"East\", 2) under B and survives two instances",
                "Directory delegates first, then stores (cls, cls.zone, cls.version).")
    lab.returns(blank, ("ValueError", {}), "a blank zone raises ValueError and registers nothing",
                "Strip zone and raise ValueError if nothing is left.")
    lab.returns(duplicate, ("ValueError", {"X": ("First", "A", 1)}),
                "a duplicate key raises ValueError and keeps the first entry")
    lab.returns(extra, ("TypeError", {}), "an unexpected option raises TypeError and registers nothing",
                "Forward **options with super().__init_subclass__(**options) before registering.")
    lab.returns(no_key, ("TypeError", {}), "a missing key raises TypeError")

lab.part("Parts 4 and 5 · Tests and trace")
tests = lab.run(args=["-v"], timeout=20)
ran = re.search(r"Ran (\d+) tests?", tests.stderr)
count = int(ran.group(1)) if ran else 0
if lab.untouched("RegistryTests"):
    lab.todo("RegistryTests still holds only test_pending")
elif not ran:
    lab.fix("running your file with -v did not run the tests")
else:
    lab.check("test_pending" not in tests.stderr, "test_pending has been replaced")
    lab.check(count >= 5, "your file runs %d tests" % count, "Write at least five test methods.")
    lab.check(tests.code in (0, None) and "OK" in tests.stderr, "all of your tests pass",
              "Run python3 lab_week_16.py -v and read the failures.")
lab.matches("BAY_ENTRY", ("Bay", "East", 2), "write entries[\"B\"] with the class name in quotes",
            "The entry holds the class, its stripped zone and its version.")
lab.text("TRACE", "trace the definition of Bay", low=3, high=6)
if ran:
    lab.matches("TESTS_RUN", count, "record how many tests ran", "Copy N from the line Ran N tests.")
else:
    lab.filled("TESTS_RUN", "record how many tests ran")

lab.finish()
