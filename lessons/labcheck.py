"""Shared engine for the lab checkers. You never need to edit this file.

Each week has a checker next to its lab, for example
lessons/week_01/check_lab_week_01.py. Run it from the course folder:

    python3 lessons/week_01/check_lab_week_01.py

It checks your copy in submissions/lab_week_01/lab_week_01.py. To check
a copy somewhere else, add its path at the end of the command.

The checker runs your program in a separate Python process with sample
input, so a mistake in your code cannot damage anything. It reads your
written answers without running them. It reports three kinds of line:

    done      this part matches what the lab asks for
    fix       something is there but does not match yet
    to do     the answer space is still empty

Written explanations are scored by hand with the rubric. The checker only
confirms that they are filled in and the right length.
"""
import ast
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = "@@LABCHECK@@"


def _symbols():
    try:
        "✓✗○·".encode(sys.stdout.encoding or "ascii")
        return {"done": "✓", "fix": "✗", "todo": "○"}
    except (LookupError, UnicodeEncodeError):
        return {"done": "+", "fix": "x", "todo": "-"}


SYMBOL = _symbols()
LABEL = {"done": "done", "fix": "fix", "todo": "to do"}

# The driver runs inside the child process. It replaces input() with a
# feed of sample answers, records everything the program prints and
# reports back as JSON after a marker line.
DRIVER = r'''
import builtins, json, runpy, sys, traceback
spec = json.loads(sys.argv[1])
real_stdout = sys.stdout
pieces = []
feed = list(spec["inputs"])
asked = [0]

class Capture:
    encoding = "utf-8"
    def write(self, text):
        text = str(text)
        if pieces and pieces[-1][0] == "out":
            pieces[-1][1] += text
        else:
            pieces.append(["out", text])
        return len(text)
    def flush(self):
        pass
    def isatty(self):
        return False

class OutOfInput(BaseException):
    pass

def fake_input(prompt=""):
    asked[0] += 1
    if not feed:
        raise OutOfInput()
    answer = feed.pop(0)
    pieces.append(["in", str(prompt), answer])
    return answer

def student_error():
    kind, value, tb = sys.exc_info()
    frames = [f for f in traceback.extract_tb(tb) if f.filename == spec["path"]]
    where = " (line %d)" % frames[-1].lineno if frames else ""
    text = "".join(traceback.format_exception_only(kind, value)).strip()
    return text + where

builtins.input = fake_input
sys.stdout = Capture()
sys.argv = [spec["path"]] + spec["args"]
sys.path.insert(0, spec["folder"])
result = {"status": "ok", "calls": []}
try:
    if spec["run_name"] in ("__main__", "lab_import"):
        namespace = runpy.run_path(spec["path"], run_name=spec["run_name"])
    else:
        # Load definitions only: imports, functions, classes and simple
        # assignments. Script code such as loops and prints is skipped,
        # so a problem there cannot hide how the functions behave.
        import ast
        with open(spec["path"], encoding="utf-8") as handle:
            tree = ast.parse(handle.read(), spec["path"])
        namespace = {"__name__": spec["run_name"], "__file__": spec["path"], "__builtins__": builtins}
        keep = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
        for node in tree.body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)):
                try:
                    exec(compile(ast.Module([node], []), spec["path"], "exec"), namespace)
                except (Exception, OutOfInput, SystemExit):
                    pass
            elif isinstance(node, keep):
                exec(compile(ast.Module([node], []), spec["path"], "exec"), namespace)
    if spec["setup"]:
        exec(spec["setup"], namespace)
    for expression in spec["calls"]:
        start = len(pieces)
        try:
            value = eval(expression, namespace)
            result["calls"].append({"ok": True, "value": repr(value)})
        except OutOfInput:
            result["calls"].append({"ok": False, "error": "asked for input() during the call"})
        except SystemExit as stop:
            result["calls"].append({"ok": False, "error": "SystemExit: %s" % (stop.code,)})
        except BaseException:
            result["calls"].append({"ok": False, "error": student_error()})
        printed = "".join(p[1] for p in pieces[start:] if p[0] == "out")
        result["calls"][-1]["printed"] = printed
except OutOfInput:
    result["status"] = "more_input"
except SystemExit as stop:
    code = stop.code
    result["status"] = "exit"
    result["code"] = code if isinstance(code, (int, type(None))) else str(code)
except BaseException:
    result["status"] = "error"
    result["error"] = student_error()
sys.stdout = real_stdout
result["pieces"] = pieces
result["asked"] = asked[0]
real_stdout.write("\n" + "@@LABCHECK@@" + json.dumps(result))
'''


class Run:
    """What happened when the program ran with one set of sample input."""

    def __init__(self, data, stderr="", folder=None):
        self.status = data.get("status", "ok")
        self.error = data.get("error", "")
        self.code = data.get("code")
        self.asked = data.get("asked", 0)
        self.stderr = stderr
        self.folder = folder
        self.pieces = data.get("pieces", [])
        self.calls = []
        for call in data.get("calls", []):
            value = call.get("value")
            if call.get("ok"):
                try:
                    value = ast.literal_eval(value)
                except (ValueError, SyntaxError):
                    pass
            self.calls.append(Call(call.get("ok"), value, call.get("error", ""), call.get("printed", "")))

    @property
    def out(self):
        """Only the text the program printed, without the input prompts."""
        return "".join(p[1] for p in self.pieces if p[0] == "out")

    @property
    def lines(self):
        return [line.rstrip() for line in self.out.splitlines() if line.strip()]

    @property
    def transcript(self):
        """The run as it would look in a terminal."""
        text = ""
        for piece in self.pieces:
            text += piece[1] if piece[0] == "out" else piece[1] + piece[2] + "\n"
        return text

    @property
    def ok(self):
        return self.status in ("ok", "exit") and not (self.status == "exit" and self.code not in (0, None))

    def problem(self):
        """A one-line reason the run went wrong, or ''."""
        if self.status == "error":
            return "crashed: " + self.error
        if self.status == "more_input":
            return "kept asking for input after the sample answers ran out (%d prompts)" % self.asked
        if self.status == "timeout":
            return "did not finish within a few seconds (an endless loop?)"
        if self.status == "exit" and self.code not in (0, None):
            return "stopped with exit status %s" % (self.code,)
        if self.status == "broken":
            return self.error
        return ""


class Call:
    def __init__(self, ok, value, error, printed):
        self.ok, self.value, self.error, self.printed = ok, value, error, printed


class Lab:
    """Collects check results for one lab and prints the report."""

    def __init__(self, week, title, argv=None):
        self.week = week
        self.name = "lab_week_%02d" % week
        self.folder = ROOT / "lessons" / ("week_%02d" % week)
        self.starter_path = self.folder / (self.name + ".py")
        argv = sys.argv[1:] if argv is None else argv
        self.quiet = "--quiet" in argv
        argv = [a for a in argv if a != "--quiet"]
        default = ROOT / "submissions" / self.name / (self.name + ".py")
        self.path = Path(argv[0]).resolve() if argv else default
        self.counts = {"done": 0, "fix": 0, "todo": 0}
        self.hints = set()
        self.kept = []
        self.current = None
        self.title = title
        self._say("Week %d lab check · %s" % (week, title))
        if not self.path.is_file():
            if argv:
                self._say("\nNo file at %s. Check the path and try again." % self.path)
                sys.exit(2)
            self._say("\nNo copy yet at %s." % _show(default))
            self._say("Copy %s there first and do the lab in that copy." % _show(self.starter_path))
            self._say("For now this checks the blank starter, so most lines say to do.")
            self.path = self.starter_path
        self._say("Checking %s" % _show(self.path))
        self.source = self.path.read_text(encoding="utf-8")
        self.starter_source = self.starter_path.read_text(encoding="utf-8")
        self.starter = _answers(self.starter_source)[0]
        self.answers, self.syntax = _answers(self.source)
        if self.syntax:
            self._say("\n%s Python cannot read your file yet: %s" % (SYMBOL["fix"], self.syntax))
            self._say("Fix that line first, then run the checker again.")
            sys.exit(1)

    # ----- reporting -------------------------------------------------
    def _say(self, text=""):
        if not self.quiet:
            print(text)

    def part(self, title):
        self.current = title
        self._say("\n" + title)

    def _line(self, kind, text, hint=None):
        self.counts[kind] += 1
        self._say("  %s %-5s  %s" % (SYMBOL[kind], LABEL[kind], text))
        if hint and hint not in self.hints:
            self.hints.add(hint)
            for row in str(hint).splitlines():
                self._say("             " + row)

    def done(self, text):
        self._line("done", text)
        return True

    def fix(self, text, hint=None):
        self._line("fix", text, hint)
        return False

    def todo(self, text, hint=None):
        self._line("todo", text, hint)
        return False

    def check(self, passed, text, hint=None):
        return self.done(text) if passed else self.fix(text, hint)

    def finish(self):
        done, fix, todo = self.counts["done"], self.counts["fix"], self.counts["todo"]
        self._say("\nSummary: %d done · %d to fix · %d still to do" % (done, fix, todo))
        if fix == 0 and todo == 0:
            self._say("Every automatic check passes. Reread your written answers, then submit.")
        elif fix == 0:
            self._say("Nothing is wrong so far. Fill in the spaces marked to do.")
        else:
            self._say("Work on the fix lines first, then run the checker again.")
        self._say("Written answers are scored by hand with the rubric at the end of the lab.")
        sys.exit(0 if fix == 0 and todo == 0 else 1)

    # ----- written answers -------------------------------------------
    def value(self, name):
        """The value of an answer space, or None after reporting a problem."""
        if name not in self.answers:
            self.fix("%s is missing from your file." % name,
                     "Copy the %s = ... line back from the starter." % name)
            return None
        value = self.answers[name]
        if isinstance(value, NotLiteral):
            self.fix("%s must be a plain value (a number, text, list, True or False)." % name)
            return None
        return value

    def blank(self, value):
        if value is Ellipsis or value is None:
            return True
        if isinstance(value, str):
            return not value.strip()
        if isinstance(value, (list, tuple, dict, set)):
            return len(value) == 0 or all(self.blank(v) for v in
                                          (value.values() if isinstance(value, dict) else value))
        return False

    def filled(self, name, what):
        """True when the answer space has something new in it."""
        if name not in self.answers or isinstance(self.answers[name], NotLiteral):
            self.value(name)
            return False
        value = self.answers[name]
        if self.blank(value) or value == self.starter.get(name, Ellipsis):
            return self.todo("%s: %s" % (name, what))
        return True

    def text(self, name, what, low=1, high=None):
        """Check a written explanation has between low and high sentences."""
        if not self.filled(name, what):
            return False
        value = self.answers[name]
        if not isinstance(value, str):
            return self.fix("%s should be text in quotes." % name)
        count = sentences(value)
        if count < low:
            return self.fix("%s has %d sentence%s; write at least %d." % (name, count, "" if count == 1 else "s", low))
        if high and count > high:
            return self.fix("%s has %d sentences; keep it to %d or fewer." % (name, count, high))
        return self.done("%s written (%d sentence%s)" % (name, count, "" if count == 1 else "s"))

    # ----- running the program ---------------------------------------
    def run(self, inputs=(), args=(), files=None, main=True, calls=(), timeout=4, keep=False,
            replace=None, folder=None, setup=""):
        """Run the student's file in a separate process.

        inputs   answers fed to input(), in order
        args     command-line arguments
        files    {name: text} created in a fresh working folder first
        main     True runs it as a script. False loads only its imports,
                 functions, classes and assignments. "import" imports it
                 the way another module would, so only an import guard
                 keeps script code from running.
        calls    expressions evaluated after loading, e.g. "add(2, 3)"
        keep     keep the working folder until the checker ends (run.folder)
        replace  {name: value} swaps a top-level assignment for a test value,
                 the same way the lab asks you to try other data by hand
        folder   run again inside the working folder of an earlier kept run
        setup    statements run after loading and before the calls
        """
        if folder is None:
            workdir = tempfile.TemporaryDirectory()
            folder = Path(workdir.name)
        else:
            workdir, keep = None, True
        path = self.path
        if replace:
            path = folder / "_variant" / self.path.name
            path.parent.mkdir(exist_ok=True)
            path.write_text(variant(self.source, replace), encoding="utf-8")
        for name, text in (files or {}).items():
            target = folder / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(text, bytes):
                target.write_bytes(text)
            else:
                target.write_text(text, encoding="utf-8")
        spec = {"path": str(path), "folder": str(self.path.parent), "inputs": list(inputs),
                "args": list(args), "run_name": {True: "__main__", False: "lab_check"}.get(main, "lab_import"), "calls": list(calls),
                "setup": setup}
        try:
            done = subprocess.run([sys.executable, "-B", "-I", "-c", DRIVER, json.dumps(spec)],
                                  cwd=str(folder), capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=timeout)
        except subprocess.TimeoutExpired:
            run = Run({"status": "timeout"})
        else:
            raw = done.stdout
            if MARK in raw:
                run = Run(json.loads(raw.rsplit(MARK, 1)[1]), done.stderr)
            else:
                tail = (done.stderr.strip().splitlines() or ["no report"])[-1]
                run = Run({"status": "broken", "error": "stopped unexpectedly: " + tail}, done.stderr)
        run.folder = folder
        if workdir is not None:
            if keep:
                self.kept.append(workdir)
            else:
                workdir.cleanup()
        return run

    def read(self, run, name):
        """Text of a file the program wrote in its working folder, or None."""
        target = Path(run.folder) / name
        return target.read_text(encoding="utf-8") if target.is_file() else None

    # ----- comparing results -----------------------------------------
    def compare(self, run, expected, label, hint=None):
        """Compare the printed lines with the expected lines."""
        if run.problem():
            return self.fix("%s: your program %s" % (label, run.problem()), hint)
        got = [" ".join(line.split()) for line in run.lines]
        want = [" ".join(line.split()) for line in expected]
        if got == want:
            return self.done(label)
        if not got:
            return self.todo("%s: nothing printed yet" % label, hint)
        for number, (line, target) in enumerate(zip(got, want), 1):
            if line != target:
                return self.fix("%s: line %d is %r, expected %r" % (label, number, line, target), hint)
        if len(got) < len(want):
            return self.fix("%s: stopped after %d lines; the next line should be %r"
                            % (label, len(got), want[len(got)]), hint)
        return self.fix("%s: extra line %r after the expected output" % (label, got[len(want)]), hint)

    def loaded(self, run, label="your file"):
        """Report a crash while loading the file. True when it loaded."""
        if run.problem():
            self.fix("%s: %s" % (label, run.problem()),
                     "The rest of this part cannot be checked until the file runs.")
            return False
        return True

    def untouched(self, name):
        """True when a function, class or method (Class.method) is still
        exactly as it was in the starter, ignoring comments."""
        mine, theirs = _definition(self.source, name), _definition(self.starter_source, name)
        return mine is not None and mine == theirs

    def returns(self, call, expected, label, hint=None, blank=Ellipsis, same=None, func=None):
        """Check what one function call returned."""
        if func and self.untouched(func):
            return self.todo("%s: %s is not written yet" % (label, func), hint)
        if call is None:
            return self.fix(label + ": the call did not run", hint)
        if not call.ok:
            return self.fix("%s raised %s" % (label, call.error), hint)
        if blank is not Ellipsis and call.value == blank and expected != blank:
            return self.todo(label + ": not written yet", hint)
        equal = same(call.value, expected) if same else call.value == expected
        if equal:
            return self.done(label)
        if isinstance(call.value, str) and isinstance(expected, str) and "\n" in expected:
            return self.fix("%s: %s" % (label, text_difference(call.value, expected)), hint)
        return self.fix("%s returned %s, expected %s" % (label, _short(call.value), _short(expected)), hint)

    def same_text_block(self, got, want, label, hint=None, missing="not written yet"):
        """Compare a whole multi-line text, such as a report file."""
        if got is None:
            return self.todo("%s: %s" % (label, missing), hint)
        if got == want:
            return self.done(label)
        return self.fix("%s: %s" % (label, text_difference(got, want)), hint)

    def matches(self, name, actual, what, hint=None, same=None):
        """An answer space that must equal what really happened."""
        if not self.filled(name, what):
            return False
        value = self.answers[name]
        equal = same(value, actual) if same else value == actual
        return self.check(equal, "%s: %r" % (name, value),
                          hint or "Run it again and record what actually happens.")


class NotLiteral:
    def __repr__(self):
        return "<not a plain value>"


def _answers(source):
    """Top-level NAME = value assignments in UPPER_CASE, read without running."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return {}, "line %s: %s" % (error.lineno, error.msg)
    found = {}
    for node in tree.body:
        targets = []
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        for target in targets:
            if isinstance(target, ast.Name) and target.id.isupper():
                try:
                    found[target.id] = ast.literal_eval(value)
                except (ValueError, SyntaxError, TypeError):
                    found[target.id] = NotLiteral()
    return found, ""


def variant(source, replace):
    """Rewrite top-level NAME = ... assignments, keeping line numbers."""
    lines = source.splitlines(keepends=True)
    tree = ast.parse(source)
    for node in reversed(tree.body):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id in replace):
            name = node.targets[0].id
            span = node.end_lineno - node.lineno + 1
            new = "%s = %r\n" % (name, replace[name]) + "\n" * (span - 1)
            lines[node.lineno - 1:node.end_lineno] = [new]
    return "".join(lines)


def _definition(source, name):
    """ast.dump of a top-level def/class, or Class.method, or None."""
    try:
        body = ast.parse(source).body
    except SyntaxError:
        return None
    for part in name.split("."):
        found = None
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.name == part:
                found = node
        if found is None:
            return None
        body = found.body
    return ast.dump(found)


def text_difference(got, want):
    """Describe the first difference between two multi-line texts."""
    if got == "":
        return "it is empty"
    got_lines, want_lines = got.splitlines(), want.splitlines()
    for number, (line, target) in enumerate(zip(got_lines, want_lines), 1):
        if line != target:
            return "line %d is %r, expected %r" % (number, line, target)
    if len(got_lines) < len(want_lines):
        return "it stops after line %d; expected %r next" % (len(got_lines), want_lines[len(got_lines)])
    if len(got_lines) > len(want_lines):
        return "it has an extra line %r after line %d" % (got_lines[len(want_lines)], len(want_lines))
    if want.endswith("\n") and not got.endswith("\n"):
        return "the last line should end with a newline"
    return "the line endings differ (check for extra spaces or newlines)"


def _short(value, limit=70):
    text = repr(value)
    return text if len(text) <= limit else text[:limit - 3] + "..."


def _show(path):
    try:
        return str(Path(path).resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def sentences(text):
    """Count sentences: pieces ending in . ! or ? with at least three words."""
    parts = re.split(r"(?<=[.!?])\s+", " ".join(str(text).split()))
    return sum(1 for part in parts if len(part.split()) >= 3)


def numbers(text):
    """All numbers in a piece of text, as floats."""
    return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", text)]


def close(a, b, tolerance=1e-6):
    try:
        return math.isclose(float(a), float(b), rel_tol=tolerance, abs_tol=tolerance)
    except (TypeError, ValueError):
        return False


def same_text(a, b):
    """Compare two messages, ignoring case, outer spaces and final punctuation."""
    clean = lambda s: " ".join(str(s).split()).strip().rstrip(".!").lower()
    return clean(a) == clean(b)
