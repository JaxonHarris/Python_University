"""Check your Week 10 lab. From the course folder run:

    python3 lessons/week_10/check_lab_week_10.py

Add a path at the end to check a copy stored somewhere else.
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(10, "Meridian archive")

FILES = {"archive.txt": "M4\n\nK9\n", "empty.txt": ""}
TESTS = {"archive.txt": ["M4", "K9"], "empty.txt": [], "one entry": ["Q3"], "repeat": ["Q3", "Q3"]}


def outcome(entries):
    n = len(entries)
    return (n, sum(1 for i in (-1, 0, 1, n) if 0 <= i < n))


SETUP = '''
def _try(archive, index):
    before = list(archive.entries)
    try:
        value = archive.entry(index)
    except ValueError as error:
        return ("ValueError", str(error), archive.entries == before)
    return ("ok", value, archive.entries == before)

def _built(lines):
    archive = DeskArchive("Bay")
    for line in lines:
        archive.add(line)
    return archive
'''

lab.part("Parts 1 to 3 · The desk archive")
run = lab.run(main=False, files=FILES, setup=SETUP, calls=[
    "(lambda a: (a.name, a.entries, isinstance(a, Archive)))(DeskArchive('Bay'))",
    "_built(['  M4 \\n', '\\n', '   ', 'K9\\n', 'K9']).entries",
    "[len(_built(lines)) for lines in ([], ['Q3'], ['M4', '', 'K9'])]",
    "[str(_built(lines)) for lines in ([], ['Q3'], ['M4', '', 'K9'])]",
    "str((lambda a: (setattr(a, 'name', 'Oak'), a)[1])(_built(['A', 'B', 'C'])))",
    "[_try(_built(['M4', 'K9']), i) for i in (-1, 0, 1, 2, 5, -3)]",
])
if lab.untouched("DeskArchive.__init__"):
    lab.todo("DeskArchive.__init__ is not written yet")
elif lab.loaded(run):
    setup, stored, lengths, texts, oak, lookups = run.calls
    lab.returns(setup, ("Bay", [], True), "a new DeskArchive has its name and an empty entries list",
                "Call super().__init__() and then save self.name.")
    lab.check("super()" in lab.source, "the subclass reuses the base class with super()",
              "Use super().__init__() and super().add(...) instead of repeating base code.")
    if lab.untouched("DeskArchive.add"):
        lab.todo("DeskArchive.add is not written yet")
    else:
        lab.returns(stored, ["M4", "K9", "K9"], "add strips text, skips blanks and keeps repeats",
                    "Strip the text first and only store it when something is left.")
    if lab.untouched("DeskArchive.__len__"):
        lab.todo("__len__ is not written yet")
    else:
        lab.returns(lengths, [0, 1, 2], "len() counts 0, 1 and 2 entries")
    if lab.untouched("DeskArchive.__str__"):
        lab.todo("__str__ is not written yet")
    else:
        lab.returns(texts, ["Bay | empty", "Bay | 1 entry", "Bay | 2 entries"],
                    "str() gives empty, 1 entry and 2 entries", "Match the three formats exactly.")
        lab.returns(oak, "Oak | 3 entries", "str() uses the archive's own name",
                    "Build the text from self.name, not the word Bay.")
    if lab.untouched("DeskArchive.entry"):
        lab.todo("entry is not written yet")
    else:
        want = [("ValueError", "invalid index", True), ("ok", "M4", True), ("ok", "K9", True),
                ("ValueError", "invalid index", True), ("ValueError", "invalid index", True),
                ("ValueError", "invalid index", True)]
        lab.returns(lookups, want, "entry accepts 0 and 1 and rejects -1, 2, 5 and -3",
                    "Check 0 <= index < len(self) before reading, and raise ValueError(\"invalid index\").")

lab.part("Part 4 · Load a file")
files = dict(FILES)
files["cafe.txt"] = "Café\n"
files["folder/inside.txt"] = "x\n"
run = lab.run(main=False, files=files, calls=[
    "(lambda a: (a.name, a.entries))(load_archive('archive.txt', 'Bay'))",
    "(lambda a: (a.name, a.entries))(load_archive('empty.txt', 'Bay'))",
    "load_archive('absent.txt', 'Bay')",
    "load_archive('cafe.txt', 'Bay').entries",
    "load_archive('folder', 'Bay')",
])
if lab.untouched("load_archive"):
    lab.todo("load_archive is not written yet")
elif lab.loaded(run):
    sample, empty, absent, cafe, folder = run.calls
    lab.returns(sample, ("Bay", ["M4", "K9"]), "load_archive reads archive.txt into two entries")
    lab.returns(empty, ("Bay", []), "load_archive returns an empty archive for empty.txt",
                "An empty file still gives an archive, not None.")
    lab.returns(absent, None, "load_archive returns None for a missing file")
    lab.returns(cafe, ["Café"], "load_archive reads UTF-8 text", "Pass encoding=\"utf-8\" to open().")
    lab.check(not folder.ok and "FileNotFoundError" not in folder.error,
              "other errors are not hidden",
              "Catch only FileNotFoundError. A folder name should raise its own error, not return None.")

lab.part("Part 5 · Desk report and evidence")
full = lab.run(files=FILES)
expected = ["Bay | 2 entries", "rejected", "found", "found", "rejected",
            "Bay | empty", "rejected", "rejected", "rejected", "rejected", "Unavailable"]
if lab.loaded(full, "running your copy"):
    lines = [" ".join(line.split()) for line in full.lines]
    if not lines:
        lab.todo("the desk report is not printed yet")
    else:
        def kind(line):
            low = line.lower()
            if line in ("Bay | 2 entries", "Bay | empty", "Unavailable"):
                return line
            if re.search(r"reject|fail|invalid|not found|false|error", low):
                return "rejected"
            if re.search(r"found|ok|success|true|valid", low):
                return "found"
            return line
        shown = [kind(line) for line in lines]
        lab.check(shown == expected, "the report shows each summary and the four lookups per archive",
                  "Expected: Bay | 2 entries, then rejected/found/found/rejected, Bay | empty, four "
                  "rejected, then Unavailable. You printed: %s" % " / ".join(lines[:12]))
        lab.check(not any(word in full.out for word in ("M4", "K9", "archive.txt", "absent.txt")),
                  "the report shows no entries or file names",
                  "Print only whether each lookup succeeded.")
predicted, observed = lab.value("PREDICTED"), lab.value("OBSERVED")
for name, entries in TESTS.items():
    if isinstance(predicted, dict):
        value = predicted.get(name, Ellipsis)
        if lab.blank(value):
            lab.todo("PREDICTED for %s" % name)
        else:
            lab.check(isinstance(value, tuple) and len(value) == 2, "PREDICTED for %s: %s" % (name, value),
                      "Write an (entries, lookups that succeeded) pair such as (1, 1).")
    if isinstance(observed, dict):
        value = observed.get(name, Ellipsis)
        if lab.blank(value):
            lab.todo("OBSERVED for %s" % name)
        else:
            lab.check(value == outcome(entries), "OBSERVED for %s: %s" % (name, value),
                      "Count the stored entries and how many of the four lookups succeeded.")
lab.matches("FIRST_AND_LAST", ("M4", "K9"), "the first and last stored entries of archive.txt",
            "Read them with entry(0) and entry(len(archive) - 1).")
lab.text("TRUTH_CHECK_PROBLEM", "explain how a truth check can hide an empty delivery", low=1, high=3)

lab.finish()
