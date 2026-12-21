# NEXT

Today: Friday, 2026-12-15.

Next class the student will take: **Week 5, Class 1** — Mon Jan 18, 2027,
8:30–9:00 p.m. CT (30 min, timed).

Next file to build: `lessons/week_04/lab_week_04.py` (the weekend lab for Week 4)

## Spec (5 lines)
1. Objective: Build a Meridian sector report generator. The student creates roster.txt with 5 synthetic Meridian lines, writes three functions (`process_line`, `count_offline`, `build_report`), reads from disk, processes, and writes sector_report.txt to disk. Real file I/O — no in-browser simulation.
2. Structure: A .py file the student can run. It should (a) create roster.txt with 5 Meridian entries using `open(..., "w")`, (b) define `process_line(line)` that prefixes offline lines with `OFFLINE: `, (c) define `count_offline(lines)` that counts offline entries, (d) define `build_report(lines)` that combines all three steps and returns a full report string, (e) read roster.txt with `open(..., "r")` / `with`, (f) run the pipeline and write sector_report.txt with `open(..., "w")`.
3. Constraints: Use only what's been taught through Week 4 (file I/O, open modes, for line in f, strip/split/unpack, def/return/print, functions feeding functions). No advanced features not yet covered.
4. Due: Sat Jan 16, 11:59 p.m. CT. 60–90 min, flexible. Save to `submissions/lab_week_04/lab_week_04.py`.
5. The lab is the capstone of the entire week — it's where file I/O + functions come together as a real on-disk pipeline. This is the first time the student reads from and writes to their own disk in a single connected program.

## Read only these files to build it
- `lessons/week_04/class_012.html` (most complete class — contains the full Meridian pipeline as functions)
- `submissions/lab_week_03.py` or `submissions/hw_003/` for style reference on how labs/HW are structured

## Note from the week_04 progress
- All three Week 4 classes (L010–L012) are complete and summarized in INDEX.md.
- The README pack is now built.
- lab_week_04.py is the next deliverable — the first real on-disk pipeline exercise.
