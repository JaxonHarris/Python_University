"""Check your Week 11 lab. From the course folder run:

    python3 lessons/week_11/check_lab_week_11.py

Add a path at the end to check a copy stored somewhere else.
"""
import csv
import io
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(11, "Meridian branch delivery report")

DATA = ('branch,count\n"Bay, East",4\nHill,2\n"Bay, East",0\nHill,bad\nHill,-1\n,8\nShort\n'
        '"Bay, East",3\n')
FILES = {"deliveries.csv": DATA, "header.csv": "branch,count\n", "empty.csv": "",
         "swapped.csv": "count,branch\n4,Hill\n", "spaced.csv": "branch,count\n  Hill  ,5\nhill,1\nHill, 2\n"}
BRANCHES = {"no filter": None, "Bay, East": "Bay, East", "Hill": "Hill", "Unknown": "Unknown"}


def summarize(text, branch):
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or rows[0] != ["branch", "count"]:
        raise ValueError("invalid header")
    selected = total = filtered = rejected = 0
    for row in rows[1:]:
        try:
            count = int(row[1]) if len(row) == 2 and row[0].strip() else -1
        except ValueError:
            count = -1
        if count < 0:
            rejected += 1
        elif branch is not None and row[0].strip() != branch:
            filtered += 1
        else:
            selected += 1
            total += count
    return selected, total, filtered, rejected


lab.part("Parts 1 and 2 · Summarize the file")
cases = [("deliveries.csv", None), ("deliveries.csv", "Bay, East"), ("deliveries.csv", "Hill"),
         ("deliveries.csv", "Unknown"), ("header.csv", None), ("spaced.csv", "Hill"), ("spaced.csv", None)]
calls = ["summarize(Path(%r), %r)" % case for case in cases]
calls += ["summarize(Path('empty.csv'), None)", "summarize(Path('swapped.csv'), None)",
          "summarize(Path('absent.csv'), None)"]
run = lab.run(main=False, files=FILES, calls=calls)
if lab.untouched("summarize"):
    lab.todo("summarize is not written yet")
elif lab.loaded(run):
    for (name, branch), call in zip(cases, run.calls):
        label = "summarize(%s, %s)" % (name, "None" if branch is None else repr(branch))
        lab.returns(call, summarize(FILES[name], branch), label,
                    "Return (selected, quantity, filtered, rejected). Validate each row before "
                    "comparing its branch.")
    empty, swapped, absent = run.calls[len(cases):]
    for label, call in (("an empty file", empty), ("the header count,branch", swapped)):
        lab.check(not call.ok and call.error.startswith("ValueError"), "summarize raises ValueError for " + label,
                  "Compare the first row with exactly [\"branch\", \"count\"].")
    lab.check(not absent.ok and absent.error.startswith("FileNotFoundError"),
              "summarize lets FileNotFoundError reach the caller",
              "Do not catch the missing file inside summarize. main handles it.")
    lab.check('newline=""' in lab.source.replace("'", '"') and "utf" in lab.source.lower(),
              "the CSV file is opened with UTF-8 and newline=\"\"")

lab.part("Part 3 · Command line")
if lab.untouched("main"):
    lab.todo("main is not written yet")
else:
    want = {name: " ".join(str(n) for n in summarize(DATA, branch)) for name, branch in BRANCHES.items()}
    for name, branch in BRANCHES.items():
        args = ["deliveries.csv"] + ([] if branch is None else ["--branch", branch])
        cli = lab.run(args=args, files=FILES)
        lab.compare(cli, [want[name]], "command line, " + name,
                    "Print the four numbers on one line, separated by spaces.")
    spaced = lab.run(args=["deliveries.csv", "--branch", "  Hill "], files=FILES)
    lab.compare(spaced, [want["Hill"]], "command line strips --branch \"  Hill \"")
    errors = {}
    for label, args in (("a blank --branch", ["deliveries.csv", "--branch", "   "]),
                        ("a missing file", ["absent.csv"]),
                        ("a wrong header", ["swapped.csv"])):
        bad = lab.run(args=args, files=FILES)
        message = bad.stderr.strip().splitlines()[-1] if bad.stderr.strip() else ""
        errors[label] = message
        if bad.status == "exit" and bad.code == 2 and message:
            leaked = [word for word in ("absent.csv", "swapped.csv", "Traceback") if word in bad.stderr]
            lab.check(not leaked, "%s stops with a generic parser.error: %r" % (label, message),
                      "Keep file names and raw rows out of the message.")
        else:
            lab.fix("%s should stop with parser.error" % label,
                    "Your program %s." % (bad.problem() or "finished normally"))
    lab.check(errors["a missing file"] != errors["a wrong header"],
              "missing file and wrong header have different messages")
guard = lab.run(main="import", files=FILES)
if not lab.untouched("main"):
    lab.check(guard.status == "ok" and not guard.out.strip(), "importing the file does not run main",
              "Put main(None) under if __name__ == \"__main__\":.")

lab.part("Part 4 · Test table")
results = lab.value("RESULTS")
if isinstance(results, dict):
    for name, branch in BRANCHES.items():
        value = results.get(name, Ellipsis)
        if lab.blank(value):
            lab.todo("RESULTS for %s" % name)
        else:
            lab.check(value == summarize(DATA, branch), "RESULTS for %s: %s" % (name, value),
                      "Copy the four numbers from the run, as a tuple.")
lab.matches("DATA_ROWS", 8, "count the data rows in deliveries.csv",
            "Count every line after the header, including the bad ones.")
outputs = lab.value("EDGE_OUTPUT")
if isinstance(outputs, dict):
    for name in ("header only", "empty file", "wrong header", "absent path"):
        value = outputs.get(name, "")
        if lab.blank(value):
            lab.todo("EDGE_OUTPUT for %s" % name)
        elif name == "header only":
            lab.check(" ".join(str(value).split()) == "0 0 0 0", "EDGE_OUTPUT for header only: %r" % value,
                      "A header with no rows is valid. What four numbers does that give?")
        else:
            lab.done("EDGE_OUTPUT for %s: %r" % (name, value))
lab.text("FILTER_FIRST_PROBLEM", "explain how filtering first can hide bad deliveries", low=1, high=3)

lab.finish()
