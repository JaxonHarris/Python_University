"""Check your Week 6 lab. From the course folder run:

    python3 lessons/week_06/check_lab_week_06.py

Add a path at the end to check a copy stored somewhere else.
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(6, "Closing report")

SITES = {"Oak", "Lake", "Pine"}
SEED = "Oak|4\nLake | 0\nOak|6\n\nPine|003\nOak|2|1\nOther|5\nLake|-1\nPine|8\n"
REJECTED = ["Oak|2|1", "Other|5", "Lake|-1"]
VARIANTS = {
    "blank only": "\n  \n\n",
    "add Elm|abc": SEED + "Elm|abc\n",
    "Lake | 10": SEED.replace("Lake | 0", "Lake | 10"),
}


def summarize(lines, sites):
    totals, rejected = {}, 0
    for row in lines:
        if not row.strip():
            continue
        fields = row.split("|")
        if len(fields) != 2:
            rejected += 1
            continue
        name, text = fields[0].strip(), fields[1].strip()
        if name not in sites or not text.isdecimal() or len(text) > 3:
            rejected += 1
            continue
        totals[name] = totals.get(name, 0) + int(text)
    return totals, rejected


def report_text(totals, rejected):
    rows = ["%s|%d\n" % item for item in totals.items()]
    busy = len([n for n in totals.values() if n >= 10])
    return "".join(rows) + "Busy|%d\nRejected|%d\n" % (busy, rejected)


def closing(text):
    return report_text(*summarize(text.splitlines(keepends=True), SITES))


def pair(text):
    totals, rejected = summarize(text.splitlines(keepends=True), SITES)
    return (len([n for n in totals.values() if n >= 10]), rejected)


lab.part("Part 1 · Prepare the data")
guess = lab.value("PREDICTED_REJECTED")
if isinstance(guess, list) and guess:
    listed = [" ".join(str(row).split()) for row in guess]
    wrong = [row for row in listed if row not in REJECTED]
    missed = [row for row in REJECTED if row not in listed]
    if wrong:
        lab.fix("PREDICTED_REJECTED lists %s, which the rules accept" % ", ".join(repr(w) for w in wrong),
                "Check that row against each rule in Part 2, one at a time.")
    elif missed:
        lab.fix("PREDICTED_REJECTED is missing %d rejected row%s" % (len(missed), "s" if len(missed) > 1 else ""),
                "Look again at the field count, the site names and the quantities.")
    else:
        lab.done("PREDICTED_REJECTED: all three rejected rows")
elif isinstance(guess, list):
    lab.todo("PREDICTED_REJECTED: list the rows you expect to be rejected")
elif guess is not None:
    lab.fix("PREDICTED_REJECTED should be a list of rows in quotes.")
batches = lab.path.parent / "batches.txt"
if lab.path == lab.starter_path:
    lab.todo("batches.txt: make your copy first, then create batches.txt next to it")
elif not batches.is_file():
    lab.todo("batches.txt: create it next to your copy")
else:
    lab.check(batches.read_text(encoding="utf-8").splitlines() == SEED.splitlines(),
              "batches.txt holds the seed rows",
              "Copy the rows between the markers exactly, including the blank line.")

lab.part("Parts 2 and 3 · Summarize and report")
tests = [
    ("the seed rows", SEED),
    ("blank lines only", VARIANTS["blank only"]),
    ("the seed plus Elm|abc", VARIANTS["add Elm|abc"]),
    ("Lake | 10", VARIANTS["Lake | 10"]),
    ("tricky rows", " Pine |  7 \nPine|1000\nOak|\noak|5\nLake||2\nPine|010\n"),
]
reports = [({"Oak": 10, "Lake": 0, "Pine": 11}, 3), ({}, 0), ({"Lake": 10}, 1), ({"Pine": 9, "Oak": 12}, 0)]
calls = ["(lambda r: (list(r[0].items()), r[1]))(summarize(%r, %r))" % (text.splitlines(keepends=True), SITES)
         for _, text in tests]
calls += ["report_text(%r, %r)" % report for report in reports]
run = lab.run(main=False, calls=calls, files={"batches.txt": SEED})
if lab.loaded(run):
    for (label, text), call in zip(tests, run.calls):
        totals, rejected = summarize(text.splitlines(keepends=True), SITES)
        lab.returns(call, (list(totals.items()), rejected), "summarize on " + label,
                    "Totals are (site, total) in first valid appearance order, then the rejected count.",
                    func="summarize")
    for report, call in zip(reports, run.calls[len(tests):]):
        lab.returns(call, report_text(*report), "report_text(%r, %r)" % report,
                    "One Site|N line per site, then Busy|N and Rejected|N, each ending in a newline.",
                    func="report_text")

lab.part("Part 4 · Connect the files")
first = lab.run(files={"batches.txt": SEED}, keep=True)
if lab.loaded(first, "running your copy"):
    written = lab.read(first, "closing.txt")
    if written is None:
        lab.todo("closing.txt was not written yet", "Write the report to closing.txt in \"w\" mode.")
    else:
        lab.same_text_block(written, closing(SEED), "closing.txt for the seed data")
        again = lab.run(folder=first.folder)
        lab.check(lab.read(again, "closing.txt") == written, "a second run replaces closing.txt",
                  "Open closing.txt in \"w\" mode so each run starts fresh.")
        lab.check(lab.read(again, "batches.txt") == SEED, "batches.txt is left unchanged")
        leaked = [row for row in REJECTED + ["Other"] if row in first.out + written]
        lab.check(not leaked, "no raw or rejected rows are printed or saved",
                  "Remove prints of individual input records.")
        for name, text in VARIANTS.items():
            other = lab.run(files={"batches.txt": text}, keep=True)
            lab.same_text_block(lab.read(other, "closing.txt"), closing(text), "closing.txt for " + name)
        lab.check(re.search(r"open\([^)]*utf-?8", lab.source, re.I) is not None,
                  "files are opened with UTF-8", "Pass encoding=\"utf-8\" to open().")

lab.part("Part 5 · Inspect and test")
predicted, observed = lab.value("PREDICTED"), lab.value("OBSERVED")
for name, text in VARIANTS.items():
    if isinstance(predicted, dict):
        value = predicted.get(name, Ellipsis)
        if value is Ellipsis or value is None:
            lab.todo("PREDICTED for %s" % name)
        else:
            lab.check(isinstance(value, tuple) and len(value) == 2, "PREDICTED for %s: %s" % (name, value),
                      "Write a (busy, rejected) pair such as (1, 2).")
    if isinstance(observed, dict):
        value = observed.get(name, Ellipsis)
        if value is Ellipsis or value is None:
            lab.todo("OBSERVED for %s" % name)
        else:
            lab.check(value == pair(text), "OBSERVED for %s: %s" % (name, value),
                      "Copy the Busy and Rejected numbers from closing.txt after that run.")
lab.text("PRIVACY_REASON", "give one reason the report leaves out raw rows", low=1, high=3)
saved = lab.path.parent / "closing.txt"
if lab.path != lab.starter_path:
    if saved.is_file():
        lab.check(saved.read_text(encoding="utf-8") == closing(SEED), "your saved closing.txt matches the seed data",
                  "Restore the seed rows in batches.txt and run your copy once more.")
    else:
        lab.todo("closing.txt: run your copy next to batches.txt so the report is saved for submission")

lab.finish()
