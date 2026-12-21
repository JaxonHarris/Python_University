'use strict';
/* Offline Python for the dashboard (Pyodide, bundled in app/python/).
   PU.python.run({...}) runs a student's files in a fresh folder and returns
   what they printed and the files they left behind. PU.python.checkLab(...)
   runs a week's lab checker the same way it runs from a terminal. */
(function () {
  const PU = window.PU = window.PU || {};
  const BASE = 'Course Files for your AI/app/python/';
  const SCRIPTS = ['pyodide.js', 'pyodide-asm.js', 'pyodide-wasm.js', 'python-stdlib.js', 'pyodide-lock.js'];
  let loading = null;

  function addScript(src) {
    return new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = src;
      s.onload = resolve;
      s.onerror = () => reject(new Error('Could not load ' + src + '. Keep "Python University Dashboard.html" next to the "Course Files for your AI" folder.'));
      document.head.appendChild(s);
    });
  }

  function bytes(b64) {
    if (Uint8Array.fromBase64) return Uint8Array.fromBase64(b64);
    const bin = atob(b64), out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  // Python side: run a program or a lab checker inside the browser.
  const HELPER = String.raw`
import builtins, io, json, os, runpy, shutil, subprocess, sys, time, traceback

_WATCH = ("/work", "/course/submissions")
_state = {"deadline": None, "hit": False}
_ORIGINAL = dict(stdout=sys.stdout, stderr=sys.stderr, input=builtins.input, argv=list(sys.argv),
                 path=list(sys.path), cwd=os.getcwd())


class TookTooLong(BaseException):
    pass


def _plain_asyncio():
    """Let student code call asyncio.run(): hide the browser's running event loop
    while it runs. Returns what _browser_asyncio() needs to undo it."""
    import asyncio, asyncio.events as events, warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        saved = (events._get_running_loop(),)
        events._set_running_loop(None)
    return saved


def _patch_runner():
    # The browser's loop can stay marked as running after asyncio.run() returns,
    # so a second asyncio.run() (or IsolatedAsyncioTestCase) would refuse to start.
    import asyncio.events as events, asyncio.runners as runners
    original = runners.Runner.run
    if getattr(original, "_pu", False):
        return
    def run(self, coro, *, context=None):
        events._set_running_loop(None)
        return original(self, coro, context=context)
    run._pu = True
    runners.Runner.run = run


_patch_runner()


def _browser_asyncio(saved):
    import asyncio, asyncio.events as events, warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        events._set_running_loop(saved[0])


def _tracer(frame, event, arg):
    name = frame.f_code.co_filename
    if not name.startswith(_WATCH) and name != "<hidden checks>":
        return None
    if _state["deadline"] is not None and time.monotonic() > _state["deadline"]:
        _state["hit"] = True
        raise TookTooLong("stopped: the program ran longer than the time limit (an endless loop?)")
    return _tracer


class _Out(io.TextIOBase):
    def __init__(self, sink, tag):
        self.sink, self.tag = sink, tag
    def write(self, text):
        text = str(text)
        if self.sink and self.sink[-1][0] == self.tag:
            self.sink[-1][1] += text
        else:
            self.sink.append([self.tag, text])
        if sum(len(p[1]) for p in self.sink) > 400000:
            raise TookTooLong("stopped: the program printed far too much (an endless loop?)")
        return len(text)
    def isatty(self):
        return False
    @property
    def encoding(self):
        return "utf-8"


# A tiny drawing module for beginner projects. Commands are collected while
# the program runs and drawn under the output when it finishes.
import types as _types
_drawing = []
canvas = _types.ModuleType("canvas")
canvas.__doc__ = "Draw simple pictures: size, clear, rect, circle, line, text."


def _cmd(*args):
    if len(_drawing) > 20000:
        raise RuntimeError("too many drawing commands")
    _drawing.append(list(args))


def _size(width=400, height=300):
    _cmd("size", int(width), int(height))


def _clear(color="white"):
    _cmd("clear", str(color))


def _rect(x, y, w, h, color="black", fill=True):
    _cmd("rect", float(x), float(y), float(w), float(h), str(color), bool(fill))


def _circle(x, y, r, color="black", fill=True):
    _cmd("circle", float(x), float(y), float(r), str(color), bool(fill))


def _line(x1, y1, x2, y2, color="black", width=2):
    _cmd("line", float(x1), float(y1), float(x2), float(y2), str(color), float(width))


def _text(x, y, words, color="black", size=16):
    _cmd("text", float(x), float(y), str(words), str(color), float(size))


for _name, _fn in (("size", _size), ("clear", _clear), ("rect", _rect), ("circle", _circle),
                   ("line", _line), ("text", _text)):
    _fn.__name__ = _name
    setattr(canvas, _name, _fn)
sys.modules["canvas"] = canvas


def _write_files(folder, files):
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(folder, exist_ok=True)
    for name, text in files.items():
        target = os.path.join(folder, name)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)


def _read_files(folder):
    found = {}
    for base, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for name in names:
            path = os.path.join(base, name)
            rel = os.path.relpath(path, folder)
            try:
                if os.path.getsize(path) > 300000:
                    continue
                with open(path, encoding="utf-8") as handle:
                    found[rel] = handle.read()
            except (UnicodeDecodeError, OSError):
                pass
    return found


def _forget_modules():
    for name, module in list(sys.modules.items()):
        path = getattr(module, "__file__", None) or ""
        if path.startswith(_WATCH):
            del sys.modules[name]


def _restore():
    sys.settrace(None)
    sys.stdout, sys.stderr = _ORIGINAL["stdout"], _ORIGINAL["stderr"]
    builtins.input = _ORIGINAL["input"]
    sys.argv = list(_ORIGINAL["argv"])
    sys.path[:] = _ORIGINAL["path"]
    os.chdir(_ORIGINAL["cwd"])
    _forget_modules()


def _student_trace(kind, value, tb):
    frames = [f for f in traceback.extract_tb(tb) if f.filename.startswith(_WATCH)]
    lines = ["Traceback (most recent call last):\n"]
    for f in frames:
        lines.append('  File "%s", line %d, in %s\n' % (os.path.basename(f.filename), f.lineno, f.name))
        if f.line:
            lines.append("    %s\n" % f.line)
    lines.extend(traceback.format_exception_only(kind, value))
    return "".join(lines)


def run_program(spec_json):
    """spec: files, main, args, module (e.g. unittest), stdin (list), seconds."""
    spec = json.loads(spec_json)
    folder = "/work/" + spec.get("folder", "program")
    _write_files(folder, spec["files"])
    sink = []
    feed = list(spec.get("stdin") or [])
    use_prompt = spec.get("prompt", True)

    def fake_input(prompt=""):
        sys.stdout.write(str(prompt))
        if feed:
            answer = feed.pop(0)
        elif use_prompt:
            from js import window
            answer = window.prompt(str(prompt) or "Your program is asking for input:")
            if answer is None:
                raise EOFError("input was cancelled")
        else:
            raise EOFError("the program asked for more input than was given")
        sys.stdout.write(answer + "\n")
        return answer

    status, code = "ok", 0
    del _drawing[:]
    loop_state = _plain_asyncio()
    try:
        os.chdir(folder)
        sys.path.insert(0, folder)
        sys.stdout = _Out(sink, "out")
        sys.stderr = _Out(sink, "err")
        builtins.input = fake_input
        _state["deadline"] = time.monotonic() + float(spec.get("seconds", 15))
        _state["hit"] = False
        sys.settrace(_tracer)
        if spec.get("module"):
            sys.argv = [spec["module"]] + list(spec.get("args", []))
            runpy.run_module(spec["module"], run_name="__main__", alter_sys=True)
        else:
            path = os.path.join(folder, spec["main"])
            sys.argv = [spec["main"]] + list(spec.get("args", []))
            runpy.run_path(path, run_name="__main__")
    except SystemExit as stop:
        code = stop.code if isinstance(stop.code, int) else (0 if stop.code is None else 1)
        if stop.code not in (None, 0) and not isinstance(stop.code, int):
            sink.append(["err", str(stop.code) + "\n"])
        status = "exit"
    except TookTooLong as stop:
        status = "timeout"
        sink.append(["err", "\n" + str(stop) + "\n"])
    except BaseException:
        status = "error"
        kind, value, tb = sys.exc_info()
        sink.append(["err", _student_trace(kind, value, tb)])
    finally:
        _restore()
        _browser_asyncio(loop_state)
    if _state["hit"]:
        status = "timeout"
    return json.dumps({"status": status, "code": code, "output": sink, "files": _read_files(folder),
                       "drawing": list(_drawing)})


# ----- lab checker support ------------------------------------------------
# The checkers run a student's lab in a separate process with subprocess.run.
# The browser has no processes, so this stands in for that one call.
_real_subprocess_run = subprocess.run


def _fake_subprocess_run(command, cwd=None, timeout=None, **kwargs):
    if not (isinstance(command, list) and "-c" in command):
        raise OSError("this command cannot run in the browser: %r" % (command,))
    script = command[command.index("-c") + 1]
    argv = ["-c"] + command[command.index("-c") + 2:]
    sink = []
    saved = (sys.stdout, sys.stderr, builtins.input, list(sys.argv), list(sys.path), os.getcwd(),
             _state["deadline"])
    out = io.StringIO()
    err = io.StringIO()
    hit = False
    try:
        if cwd:
            os.chdir(cwd)
        sys.argv = argv
        sys.stdout = out
        sys.stderr = err
        _state["deadline"] = time.monotonic() + float(timeout or 10)
        _state["hit"] = False
        sys.settrace(_tracer)
        exec(compile(script, "<lab driver>", "exec"), {"__name__": "__main__"})
    except SystemExit:
        pass
    finally:
        sys.settrace(None)
        hit = _state["hit"]
        sys.stdout, sys.stderr, builtins.input = saved[0], saved[1], saved[2]
        sys.argv = saved[3]
        sys.path[:] = saved[4]
        os.chdir(saved[5])
        _state["deadline"] = saved[6]
        _forget_modules()
    if hit:
        raise subprocess.TimeoutExpired(command, timeout)
    return subprocess.CompletedProcess(command, 0, out.getvalue(), err.getvalue())


def check_lab(spec_json):
    """spec: week, labcheck, checker, starter, student (file texts)."""
    spec = json.loads(spec_json)
    week = "%02d" % spec["week"]
    name = "lab_week_" + week
    _write_files("/course/lessons", {"labcheck.py": spec["labcheck"],
                                    "week_%s/check_%s.py" % (week, name): spec["checker"],
                                    "week_%s/%s.py" % (week, name): spec["starter"]})
    _write_files("/course/submissions/" + name, dict(spec.get("extra") or {}, **{name + ".py": spec["student"]}))
    out = io.StringIO()
    subprocess.run = _fake_subprocess_run
    loop_state = _plain_asyncio()
    saved_argv, saved_out = list(sys.argv), sys.stdout
    try:
        sys.argv = ["check_%s.py" % name]
        sys.stdout = out
        sys.modules.pop("labcheck", None)
        runpy.run_path("/course/lessons/week_%s/check_%s.py" % (week, name), run_name="__main__")
    except SystemExit:
        pass
    except BaseException:
        out.write("\nThe checker stopped unexpectedly:\n" + traceback.format_exc(limit=3))
    finally:
        _browser_asyncio(loop_state)
        subprocess.run = _real_subprocess_run
        sys.argv, sys.stdout = saved_argv, saved_out
        sys.modules.pop("labcheck", None)
    return out.getvalue()

# ----- homework checks ----------------------------------------------------
# Homework from Pack 5 on has reference tests in the answer key. They run
# against the student's functions, the way the lab checkers' hidden checks do.
import ast as _ast
import unittest as _ut


def _load_definitions(path, name):
    with open(path, encoding="utf-8") as handle:
        tree = _ast.parse(handle.read(), path)
    space = {"__name__": name, "__file__": path, "__builtins__": builtins}
    keep = (_ast.Import, _ast.ImportFrom, _ast.FunctionDef, _ast.AsyncFunctionDef, _ast.ClassDef,
            _ast.Assign, _ast.AnnAssign)
    for node in tree.body:
        if isinstance(node, keep):
            try:
                exec(compile(_ast.Module([node], []), path, "exec"), space)
            except BaseException:
                pass
    return space


def _test_classes(space, module_name):
    found = []
    loader = _ut.TestLoader()
    for name in sorted(space):
        value = space[name]
        if isinstance(value, type) and issubclass(value, _ut.TestCase) and value.__module__ == module_name:
            for method in loader.getTestCaseNames(value):
                found.append((name + "." + method, value(method)))
    return found


def _run_case(test, seconds=3):
    result = _ut.TestResult()
    _state["deadline"] = time.monotonic() + seconds
    _state["hit"] = False
    sys.settrace(_tracer)
    try:
        test.run(result)
    except TookTooLong:
        return ["slow", "did not finish within a few seconds (an endless loop?)"]
    finally:
        sys.settrace(None)
    if _state["hit"]:
        return ["slow", "did not finish within a few seconds (an endless loop?)"]
    problems = result.failures + result.errors
    if not problems:
        return ["pass", ""] if result.testsRun else ["skip", ""]
    text = problems[0][1].strip().splitlines()[-1]
    if "NotImplementedError" in text:
        return ["todo", "a function still raises NotImplementedError"]
    return ["fail" if result.failures else "error", text[:220]]


def check_homework(spec_json):
    """spec: file, student, starter, key (reference code with TestCase classes)."""
    spec = json.loads(spec_json)
    theirs = {n.name for n in _ast.parse(spec.get("starter", "")).body
              if isinstance(n, (_ast.FunctionDef, _ast.AsyncFunctionDef, _ast.ClassDef))}
    folder = "/work/hwcheck"
    _write_files(folder, {spec["file"]: spec["student"]})
    path = os.path.join(folder, spec["file"])
    sink = []
    loop_state = _plain_asyncio()
    report = {"hidden": [], "own": [], "error": ""}
    try:
        os.chdir(folder)
        sys.path.insert(0, folder)
        sys.stdout = _Out(sink, "out")
        sys.stderr = _Out(sink, "err")
        builtins.input = lambda prompt="": (_ for _ in ()).throw(EOFError("input() is not used in checks"))
        try:
            _ast.parse(spec["student"])
        except SyntaxError as e:
            report["error"] = "Python cannot read your file: %s (line %s)" % (e.msg, e.lineno)
            return json.dumps(report)
        space = _load_definitions(path, "homework")
        report["own"] = [[n] + _run_case(t) for n, t in _test_classes(space, "homework")]
        hidden = dict(space)
        hidden["__name__"] = "hidden_checks"
        tree = _ast.parse(spec["key"])
        for node in tree.body:
            if isinstance(node, (_ast.Import, _ast.ImportFrom)):
                exec(compile(_ast.Module([node], []), "<hidden checks>", "exec"), hidden)
            elif isinstance(node, _ast.ClassDef) and any("TestCase" in _ast.unparse(b) for b in node.bases):
                exec(compile(_ast.Module([node], []), "<hidden checks>", "exec"), hidden)
            elif isinstance(node, (_ast.FunctionDef, _ast.AsyncFunctionDef, _ast.Assign)):
                # Helpers the reference tests rely on, unless the student defined them.
                names = [node.name] if hasattr(node, "name") else [t.id for t in node.targets if isinstance(t, _ast.Name)]
                if not any(n in space or n in theirs for n in names):
                    exec(compile(_ast.Module([node], []), "<hidden checks>", "exec"), hidden)
        report["hidden"] = [[n] + _run_case(t) for n, t in _test_classes(hidden, "hidden_checks")]
    except BaseException:
        report["error"] = traceback.format_exc(limit=2)[-400:]
    finally:
        _restore()
        _browser_asyncio(loop_state)
    return json.dumps(report)

# ----- answer spaces and step-through ---------------------------------------
def _plain(value):
    """The value when JSON can carry it, otherwise its text (for example [...] in a starter)."""
    try:
        return json.loads(json.dumps(value, allow_nan=False))
    except (TypeError, ValueError):
        return repr(value)


def answer_spaces(source):
    """UPPER_CASE answer spaces in a lab: name, value (if a plain literal), line, the comment above."""
    try:
        tree = _ast.parse(source)
    except SyntaxError:
        return json.dumps([])
    lines = source.splitlines()
    found = []
    for node in tree.body:
        if isinstance(node, _ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], _ast.Name):
            name = node.targets[0].id
            if not name.isupper() or len(name) < 3:
                continue
            try:
                value = _ast.literal_eval(node.value)
            except Exception:
                value = None
            notes = []
            i = node.lineno - 2
            while i >= 0 and lines[i].strip().startswith("#"):
                notes.insert(0, lines[i].strip().lstrip("#").strip())
                i -= 1
            found.append({"name": name, "value": _plain(value) if isinstance(value, (str, int, float, list, tuple)) else None,
                          "line": node.lineno, "note": " ".join(notes)[-900:]})
    return json.dumps(found)


def trace_program(spec_json):
    """Run a short program and record each line with the variables at that moment."""
    spec = json.loads(spec_json)
    folder = "/work/trace"
    _write_files(folder, {"main.py": spec["code"]})
    path = os.path.join(folder, "main.py")
    steps, sink = [], []
    feed = list(spec.get("stdin") or [])
    limit = int(spec.get("limit", 400))

    def show(value):
        try:
            text = repr(value)
        except Exception:
            text = "<?>"
        return text if len(text) <= 80 else text[:77] + "..."

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != path:
            return None
        if event in ("line", "return"):
            if len(steps) >= limit:
                raise TookTooLong("stopped after %d steps" % limit)
            names = {k: show(v) for k, v in frame.f_locals.items()
                     if not k.startswith("__") and not callable(v) and type(v).__name__ != "module"}
            out = "".join(p[1] for p in sink if p[0] == "out")
            steps.append({"line": frame.f_lineno, "event": event, "func": frame.f_code.co_name,
                          "vars": names, "out": out[-2000:]})
        return tracer

    def fake_input(prompt=""):
        sys.stdout.write(str(prompt))
        answer = feed.pop(0) if feed else ""
        sys.stdout.write(answer + "\n")
        return answer

    error = ""
    try:
        os.chdir(folder)
        sys.stdout = _Out(sink, "out")
        sys.stderr = _Out(sink, "err")
        builtins.input = fake_input
        sys.settrace(tracer)
        exec(compile(spec["code"], path, "exec"), {"__name__": "__main__", "__file__": path})
    except TookTooLong as stop:
        error = str(stop)
    except BaseException:
        kind, value, tb = sys.exc_info()
        error = "".join(traceback.format_exception_only(kind, value)).strip()
    finally:
        _restore()
    return json.dumps({"steps": steps, "error": error, "output": "".join(p[1] for p in sink)})
`;

  async function load(onStatus) {
    if (loading) return loading;
    loading = (async () => {
      const say = onStatus || (() => {});
      say('Loading Python (first time takes a few seconds)…');
      for (const name of SCRIPTS) {
        if (name === 'pyodide.js' && window.loadPyodide) continue;
        await addScript(BASE + name);
      }
      const realFetch = window.fetch.bind(window);
      window.fetch = async (url, opts) => {
        const s = String(url && url.url || url);
        if (s.endsWith('pyodide.asm.wasm')) return new Response(bytes(window.PU_PY_WASM), {headers: {'Content-Type': 'application/wasm'}});
        if (s.endsWith('python_stdlib.zip')) return new Response(bytes(window.PU_PY_STDLIB));
        return realFetch(url, opts);
      };
      const py = await window.loadPyodide({
        indexURL: new URL(BASE, location.href).href,
        createPyodideModule: globalThis._createPyodideModule,
        lockFileContents: window.PU_PY_LOCK,
        checkAPIVersion: false,
        stdout: () => {}, stderr: () => {},
      });
      window.fetch = realFetch;
      delete window.PU_PY_WASM; delete window.PU_PY_STDLIB;
      py.runPython(HELPER, {globals: py.globals});
      say('Python is ready.');
      return py;
    })();
    loading.catch(() => { loading = null; });
    return loading;
  }

  // callPromising lets asyncio.run() work (Chrome's stack switching); fall back if missing.
  async function call(py, name, arg) {
    const fn = py.globals.get(name);
    try {
      return fn.callPromising ? await fn.callPromising(arg) : fn(arg);
    } finally {
      fn.destroy && fn.destroy();
    }
  }

  async function run(spec, onStatus) {
    const py = await load(onStatus);
    return JSON.parse(await call(py, 'run_program', JSON.stringify(spec)));
  }

  async function checkLab(spec, onStatus) {
    const py = await load(onStatus);
    return await call(py, 'check_lab', JSON.stringify(spec));
  }

  async function checkHomework(spec, onStatus) {
    const py = await load(onStatus);
    return JSON.parse(await call(py, 'check_homework', JSON.stringify(spec)));
  }

  async function answerSpaces(source) {
    const py = await load();
    return JSON.parse(py.globals.get('answer_spaces')(source));
  }

  async function trace(spec) {
    const py = await load();
    return JSON.parse(await call(py, 'trace_program', JSON.stringify(spec)));
  }

  // Draw the canvas module's commands; returns a <canvas> element or null.
  function draw(commands) {
    if (!commands || !commands.length) return null;
    const c = document.createElement('canvas');
    let w = 400, h = 300;
    const size = commands.filter(x => x[0] === 'size').pop();
    if (size) { w = Math.max(10, Math.min(1600, size[1])); h = Math.max(10, Math.min(1200, size[2])); }
    c.width = w; c.height = h;
    c.style.cssText = 'max-width:100%;border:1px solid #d9dfd8;border-radius:8px;background:#fff;margin-top:10px';
    c.setAttribute('role', 'img');
    c.setAttribute('aria-label', 'Drawing made by your program');
    const g = c.getContext('2d');
    g.fillStyle = 'white'; g.fillRect(0, 0, w, h);
    for (const [kind, ...a] of commands) {
      if (kind === 'clear') { g.fillStyle = a[0]; g.fillRect(0, 0, w, h); }
      else if (kind === 'rect') { a[5] ? (g.fillStyle = a[4], g.fillRect(a[0], a[1], a[2], a[3])) : (g.strokeStyle = a[4], g.lineWidth = 2, g.strokeRect(a[0], a[1], a[2], a[3])); }
      else if (kind === 'circle') { g.beginPath(); g.arc(a[0], a[1], Math.max(0, a[2]), 0, Math.PI * 2); a[4] ? (g.fillStyle = a[3], g.fill()) : (g.strokeStyle = a[3], g.lineWidth = 2, g.stroke()); }
      else if (kind === 'line') { g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(a[2], a[3]); g.strokeStyle = a[4]; g.lineWidth = a[5]; g.stroke(); }
      else if (kind === 'text') { g.fillStyle = a[3]; g.font = a[4] + 'px -apple-system, "Segoe UI", sans-serif'; g.textBaseline = 'top'; g.fillText(a[2], a[0], a[1]); }
    }
    return c;
  }

  PU.python = {draw, load, run, checkLab, checkHomework, answerSpaces, trace, ready: () => !!loading};
})();
