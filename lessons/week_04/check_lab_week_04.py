"""Check your Week 4 lab. From the course folder run:

    python3 lessons/week_04/check_lab_week_04.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(4, "Meridian Utilities sector report")

ROSTER = ("meter 42, sector 7, online\n"
          "pump 11, sector 2, offline\n"
          "gate 3, sector 5, online\n"
          "pump 8, sector 2, offline\n"
          "valve 15, sector 9, online\n")
CHANGED = ROSTER.replace("pump 8, sector 2, offline", "pump 8, sector 2, online")
OTHER = "gate 3, sector 9, online\npump 8, sector 1, offline\nmeter 4, sector 9, offline\n"


def report(text):
    """What a correct build_report returns for a roster."""
    rows = text.splitlines(keepends=True)
    out, counts = [], {}
    for row in rows:
        device, sector, status = row.strip().split(", ")
        out.append(("OFFLINE: " if status == "offline" else "") + row.strip() + "\n")
        counts[sector] = counts.get(sector, 0) + 1
    out.append("total offline: %d\n" % sum(r.strip().endswith(", offline") for r in rows))
    out.extend("%s: %d\n" % item for item in counts.items())
    return "".join(out)


lab.part("Part 1 · Prepare the input")
roster = lab.path.parent / "roster.txt"
if lab.path == lab.starter_path:
    lab.todo("roster.txt: make your copy first, then create roster.txt next to it")
elif not roster.is_file():
    lab.todo("roster.txt: create it next to your copy (%s)" % roster.parent.name)
else:
    lab.check(roster.read_text(encoding="utf-8").strip().splitlines() == ROSTER.strip().splitlines(),
              "roster.txt has the five original lines",
              "Copy the five lines from Part 1 exactly, without the leading '# '.")

lab.part("Part 2 · Write the functions")
lines = ROSTER.splitlines(keepends=True)
other = OTHER.splitlines(keepends=True)
calls = lab.run(files={"roster.txt": ROSTER}, main=False, calls=[
    "process_line(%r)" % "pump 11, sector 2, offline\n",
    "process_line(%r)" % "  meter 42, sector 7, online \n",
    "count_offline(%r)" % lines,
    "count_offline(%r)" % other,
    "count_offline([])",
    "build_report(%r)" % lines,
    "build_report(%r)" % other,
    "build_report([])",
])
if lab.loaded(calls):
    c = calls.calls
    lab.returns(c[0], "OFFLINE: pump 11, sector 2, offline\n", "process_line on an offline row",
                "Return the stripped line with the prefix and one final \"\\n\".", func="process_line")
    lab.returns(c[1], "meter 42, sector 7, online\n", "process_line on an online row with extra spaces",
                "Strip the outer spaces and add exactly one \"\\n\".", func="process_line")
    lab.returns(c[2], 2, "count_offline on the sample roster", func="count_offline")
    lab.returns(c[3], 2, "count_offline on a different roster", func="count_offline")
    lab.returns(c[4], 0, "count_offline on an empty list", func="count_offline")
    lab.returns(c[5], report(ROSTER), "build_report on the sample roster",
                "Device lines first, then the total, then one line per sector.", func="build_report")
    lab.returns(c[6], report(OTHER), "build_report on a different roster",
                "Derive sectors and counts from the lines, not from the sample.", func="build_report")
    lab.returns(c[7], "total offline: 0\n", "build_report on an empty roster", func="build_report")

lab.part("Part 3 · Connect the files")
first = lab.run(files={"roster.txt": ROSTER}, keep=True)
if lab.loaded(first, "running your copy"):
    written = lab.read(first, "roster_report.txt")
    if written is None:
        lab.todo("roster_report.txt was not written yet",
                 "Open roster_report.txt in \"w\" mode and .write() the report.")
    else:
        lab.same_text_block(written, report(ROSTER), "roster_report.txt matches the checkpoints")
        again = lab.run(folder=first.folder)
        lab.check(lab.read(again, "roster_report.txt") == written,
                  "running twice still gives ten lines",
                  "Use \"w\" mode so each run replaces the previous report.")
        lab.check(lab.read(again, "roster.txt") == ROSTER, "roster.txt is left unchanged",
                  "Only read roster.txt. Write the report to roster_report.txt.")
        changed = lab.run(files={"roster.txt": CHANGED}, keep=True)
        lab.same_text_block(lab.read(changed, "roster_report.txt"), report(CHANGED),
                            "report after pump 8 goes online")

lab.part("Part 4 · Check your report")
lab.matches("REPORT_LINES", 10, "count the lines in roster_report.txt after the second run",
            "Open the report and count every line. The checkpoints say how many to expect.")
lab.text("PREDICTED_CHANGES", "predict which lines change when pump 8 goes online")
lab.matches("TOTAL_AFTER_CHANGE", 1, "the total offline number after the change")
saved = lab.path.parent / "roster_report.txt"
if lab.path != lab.starter_path:
    if saved.is_file():
        lab.check(saved.read_text(encoding="utf-8") == report(ROSTER),
                  "your saved roster_report.txt matches the original roster",
                  "Restore the five original lines in roster.txt and run your copy once more.")
    else:
        lab.todo("roster_report.txt: run your copy next to roster.txt so the report is saved for submission")

lab.finish()
