"""Check your Week 14 lab. From the course folder run:

    python3 lessons/week_14/check_lab_week_14.py

Add a path at the end to check a copy stored somewhere else.
"""
import ast
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(14, "Checkout report providers")

COUNTS = [0, 3, -1, True, "2", 1]
VALID = [0, 3, 1]


def defined(name):
    return any(isinstance(node, ast.ClassDef) and node.name == name for node in ast.parse(lab.source).body)


SETUP = '''
def _raises(func, *args):
    try:
        func(*args)
    except Exception as error:
        return type(error).__name__
    return None

class _Number:
    def render(self, count):
        return count

class _Broken:
    def render(self, count):
        raise ValueError("provider defect")

class _Counter:
    def __init__(self):
        self.seen = []
    def render(self, count):
        self.seen.append(count)
        return "n" + str(count)

def _partner_run():
    partner = Partner()
    result = batch(partner, COUNTS)
    return (result, partner.calls, Partner().calls)

def _counter_run(values):
    counter = _Counter()
    return (batch(counter, values), counter.seen)
'''

lab.part("Part 1 · The protocol")
node = next((n for n in ast.parse(lab.source).body if isinstance(n, ast.ClassDef) and n.name == "Renderer"), None)
render = next((n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == "render"), None) if node else None
if render is None:
    lab.todo("declare render(self, count: int) -> str in Renderer")
else:
    args = [a.arg for a in render.args.args]
    ok = args == ["self", "count"] and render.returns is not None and ast.dump(render.returns) == ast.dump(
        ast.parse("str", mode="eval").body)
    lab.check(ok, "Renderer declares render(self, count: int) -> str")

lab.part("Part 2 · The abstract report")
run = lab.run(main=False, setup=SETUP, calls=[
    "_raises(Report)", "sorted(getattr(Report, '__abstractmethods__', ()))"])
if lab.untouched("Report"):
    lab.todo("Report is not written yet")
elif lab.loaded(run):
    lab.returns(run.calls[0], "TypeError", "Report cannot be created directly",
                "Make _body an @abstractmethod.")
    lab.returns(run.calls[1], ["_body"], "_body is the only abstract method")

lab.part("Part 3 · Two reports")
run = lab.run(main=False, setup=SETUP, calls=[
    "[Compact().render(n) for n in (0, 3, 12)]", "[Board().render(n) for n in (0, 3, 12)]",
    "[_raises(Board().render, v) for v in (True, -1, 2.0, '2', None)]",
    "('render' in vars(Compact), 'render' in vars(Board), issubclass(Board, Report))"])
if not (defined("Compact") and defined("Board")):
    lab.todo("define Compact and Board")
elif lab.loaded(run):
    compact, board, rejects, overrides = run.calls
    lab.returns(compact, ["0", "3", "12"], "Compact renders the count alone")
    lab.returns(board, ["Loans 0", "Loans 3", "Loans 12"], "Board renders Loans followed by the count")
    lab.returns(rejects, ["TypeError", "ValueError", "TypeError", "TypeError", "TypeError"],
                "Board rejects True, -1, 2.0, \"2\" and None",
                "Use type(count) is not int for TypeError (it also rejects bool), then check count < 0.")
    lab.returns(overrides, (False, False, True), "Compact and Board override only _body")

lab.part("Part 4 · An independent partner")
run = lab.run(main=False, setup=SETUP, calls=[
    "(issubclass(Partner, Report), Partner().calls)",
    "(lambda p: (p.render(2), p.render(5), p.calls))(Partner())"])
if lab.untouched("Partner"):
    lab.todo("Partner is not written yet")
elif lab.loaded(run):
    lab.returns(run.calls[0], (False, []), "Partner is independent of Report and starts with no calls")
    lab.returns(run.calls[1], ("Partner 2", "Partner 5", [2, 5]), "Partner renders and records each count")

lab.part("Part 5 · The batch")
run = lab.run(main=False, setup=SETUP, calls=[
    "batch(Compact(), COUNTS)", "batch(Board(), COUNTS)", "_partner_run()", "batch(Board(), [])",
    "_counter_run([5, 5, -2, False, 7])", "_raises(batch, _Number(), [2])", "_raises(batch, _Broken(), [2])"])
if lab.untouched("batch"):
    lab.todo("batch is not written yet")
elif lab.loaded(run):
    compact, board, partner, empty, counter, number, broken = run.calls
    lab.returns(compact, (["0", "3", "1"], 3), "batch with Compact on COUNTS")
    lab.returns(board, (["Loans 0", "Loans 3", "Loans 1"], 3), "batch with Board on COUNTS")
    lab.returns(partner, ((["Partner 0", "Partner 3", "Partner 1"], 3), [0, 3, 1], []),
                "batch protects Partner and calls it once per valid count",
                "Validate in batch before calling render. Partner does no checks of its own.")
    lab.returns(empty, ([], 0), "batch on an empty list")
    lab.returns(counter, ((["n5", "n5", "n7"], 2), [5, 5, 7]), "batch calls render exactly once per valid value")
    lab.returns(number, "TypeError", "batch raises TypeError when a provider returns a non-string")
    lab.returns(broken, "ValueError", "batch lets a provider's own ValueError reach the caller",
                "Only catch errors from your own validation, not from provider.render.")

lab.part("Part 6 · Tests and evidence")
tests = lab.run(args=["-v"], timeout=20)
ran = re.search(r"Ran (\d+) tests?", tests.stderr)
count = int(ran.group(1)) if ran else 0
if lab.untouched("ReportTests"):
    lab.todo("ReportTests has no tests yet")
elif not ran:
    lab.fix("running your file with -v did not run the tests")
else:
    lab.check(count >= 6, "your file runs %d tests" % count, "Write at least six test methods.")
    lab.check(tests.code in (0, None) and "OK" in tests.stderr, "all of your tests pass",
              "Run python3 lab_week_14.py -v and read the failures.")
if ran:
    lab.matches("TESTS_RUN", count, "record how many tests ran", "Copy N from the line Ran N tests.")
else:
    lab.filled("TESTS_RUN", "record how many tests ran")
results = lab.value("BATCH_RESULTS")
want = {"Compact": (["0", "3", "1"], 3), "Board": (["Loans 0", "Loans 3", "Loans 1"], 3),
        "Partner": (["Partner 0", "Partner 3", "Partner 1"], 3)}
if isinstance(results, dict):
    for name, right in want.items():
        value = results.get(name, Ellipsis)
        if lab.blank(value):
            lab.todo("BATCH_RESULTS for %s" % name)
        else:
            lab.check(isinstance(value, tuple) and len(value) == 2 and list(value[0]) == right[0]
                      and value[1] == right[1], "BATCH_RESULTS for %s: %s" % (name, value),
                      "Print batch(%s(), COUNTS) and copy the pair." % name)
lab.text("WHY_BATCH_CHECKS", "explain why batch needs its own checks", low=1, high=3)
lab.text("SHARED_HELPER", "name the checks a helper could share", low=1, high=2)

lab.finish()
