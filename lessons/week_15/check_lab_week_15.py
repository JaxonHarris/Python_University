"""Check your Week 15 lab. From the course folder run:

    python3 lessons/week_15/check_lab_week_15.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(15, "Meridian display labels")

ATTEMPT = ("try", "label")
OUT_LOG = [ATTEMPT, ("ok", "Desk[Lake/K]"), ATTEMPT]
IN_LOG = [ATTEMPT, ("ok", "Lake/K"), ATTEMPT]

SETUP = '''
def _raises(func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except Exception as error:
        return (type(error).__name__, str(error))
    return None

def _tag_checks():
    calls = []
    def spy(x, *, extra="-"):
        """Spy doc."""
        calls.append((x, extra))
        if x == "bad":
            raise KeyError("bad")
        return x + extra
    wrapped = tag("A")(spy)
    return [wrapped("Map", extra="!"), calls[:], wrapped.__name__, wrapped.__doc__,
            getattr(wrapped, "__wrapped__", None) is spy, _raises(wrapped, "bad"), len(calls)]

def _record_checks():
    first, second = [], []
    token = []
    def give(value=None):
        return token if value is None else value
    def fail(code):
        raise ValueError("no")
    a = record(first)(give)
    b = record(second)(fail)
    same = a() is token
    error = _raises(b, "x")
    keyword = a(value=5)
    return [same, error, keyword, [(kind, item if kind == "try" else repr(item)) for kind, item in first], second,
            a.__name__, getattr(a, "__wrapped__", None) is give]

def _orders():
    del out_log[:], in_log[:]
    results = [outside("K"), _raises(outside, ""), inside("K"), _raises(inside, "")]
    return [results, list(out_log), list(in_log)]

def _keywords():
    return [outside("X", branch="Bay"), inside(code="Y", branch="Oak"), outside.__name__, inside.__doc__]
'''

lab.part("Part 1 · tag")
run = lab.run(main=False, setup=SETUP, calls=["_tag_checks()"])
if lab.untouched("tag"):
    lab.todo("tag is not written yet")
elif lab.loaded(run):
    result = run.calls[0]
    if not result.ok:
        lab.fix("tag raised " + result.error)
    else:
        value, calls, name, doc, wrapped, error, count = result.value
        lab.check(value == "A[Map!]", "tag frames the result: %r" % value, "Return mark + \"[\" + s + \"]\".")
        lab.check(calls == [("Map", "!")], "tag forwards positional and keyword arguments and calls once",
                  "Use def wrapper(*args, **kwargs): and call fn(*args, **kwargs) exactly once.")
        lab.check((name, doc, wrapped) == ("spy", "Spy doc.", True), "tag preserves the name, docstring and __wrapped__",
                  "Decorate the wrapper with @wraps(fn).")
        lab.check(error is not None and error[0] == "KeyError" and count == 2, "tag lets errors propagate")

lab.part("Part 2 · record")
run = lab.run(main=False, setup=SETUP, calls=["_record_checks()"])
if lab.untouched("record"):
    lab.todo("record is not written yet")
elif lab.loaded(run):
    result = run.calls[0]
    if not result.ok:
        lab.fix("record raised " + result.error)
    else:
        same, error, keyword, first, second, name, wrapped = result.value
        lab.check(same, "record returns the exact result object", "Return result itself, not a copy or str(result).")
        lab.check(keyword == 5, "record forwards keyword arguments")
        lab.check(first == [("try", "give"), ("ok", "[]"), ("try", "give"), ("ok", "5")],
                  "record logs try before the call and ok with the result after it",
                  "Append (\"try\", fn.__name__) first, then (\"ok\", result) after a successful call.")
        lab.check(error is not None and error[0] == "ValueError" and second == [("try", "fail")],
                  "a failure propagates and leaves only its try entry",
                  "Do not catch the exception. Append the ok entry only after the call returns.")
        lab.check(name == "give" and wrapped, "record preserves metadata", "Use @wraps(fn).")

lab.part("Part 3 · Two orders")
run = lab.run(main=False, setup=SETUP, calls=["_orders()", "_keywords()",
                                              "(label('K'), hasattr(label, '__wrapped__'))"])
names = {t.id for node in ast.parse(lab.source).body if isinstance(node, ast.Assign)
         for t in node.targets if isinstance(t, ast.Name)}
if not {"outside", "inside"} <= names:
    lab.todo("define outside and inside")
elif lab.loaded(run):
    orders, keywords, original = run.calls
    if not orders.ok:
        lab.fix("calling outside or inside raised " + orders.error)
    else:
        results, out_log, in_log = orders.value
        lab.check(results[0] == "Desk[Lake/K]" and results[2] == "Desk[Lake/K]",
                  "both versions return Desk[Lake/K] for K")
        lab.check(results[1] is not None and results[1][0] == "ValueError" and results[3] is not None
                  and results[3][0] == "ValueError", "both versions raise ValueError for an empty code")
        lab.check(out_log == OUT_LOG, "outside logs the framed result",
                  "outside = record(out_log)(tag(\"Desk\")(label)). Got %r" % (out_log,))
        lab.check(in_log == IN_LOG, "inside logs the raw result",
                  "inside = tag(\"Desk\")(record(in_log)(label)). Got %r" % (in_log,))
    lab.returns(keywords, ["Desk[Bay/X]", "Desk[Oak/Y]", "label", "Render one shelf label."],
                "both versions accept branch= and keep label's name and docstring")
    lab.returns(original, ("Lake/K", False), "the original label is unchanged",
                "Build new names (outside, inside) instead of decorating label itself.")
lab.filled("PREDICTED_OUT_LOG", "predict out_log") and lab.done("PREDICTED_OUT_LOG written")
lab.filled("PREDICTED_IN_LOG", "predict in_log") and lab.done("PREDICTED_IN_LOG written")
lab.matches("OBSERVED_OUT_LOG", OUT_LOG, "copy out_log after the two calls")
lab.matches("OBSERVED_IN_LOG", IN_LOG, "copy in_log after the two calls")
lab.text("ORDER_EFFECT", "explain how the order changes the logs", low=1, high=3)

lab.part("Part 4 · Tests")
tests = lab.run(args=["-v"], timeout=20)
ran = re.search(r"Ran (\d+) tests?", tests.stderr)
count = int(ran.group(1)) if ran else 0
if lab.untouched("DisplayTests"):
    lab.todo("DisplayTests still holds only test_pending")
elif not ran:
    lab.fix("running your file with -v did not run the tests")
else:
    lab.check("test_pending" not in tests.stderr, "test_pending has been replaced")
    lab.check(count >= 5, "your file runs %d tests" % count, "Write at least five test methods.")
    lab.check(tests.code in (0, None) and "OK" in tests.stderr, "all of your tests pass",
              "Run python3 lab_week_15.py -v and read the failures.")
if ran:
    lab.matches("TESTS_RUN", count, "record how many tests ran", "Copy N from the line Ran N tests.")
else:
    lab.filled("TESTS_RUN", "record how many tests ran")

lab.finish()
