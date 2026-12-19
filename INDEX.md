# INDEX

One line per folder. This file describes what each folder holds; it doesn't
list every file. To pick up your studies, open [START_HERE.md](START_HERE.md).

## Top-level files
- `START_HERE.md` — where to resume, the next few dates and links to every pack.
- `MISSION.md` — durable mission, standards and continuity rules for the course.
- `SYLLABUS.md` — full roadmap from absolute zero to professional systems engineering.
- `PROFESSOR.md` — the instructor's operating manual.
- `POLICIES.md` — course rules: grading, late work, mastery and integrity.

## Folders
- `calendar/` — `CALENDAR.csv` (the course schedule) and `course.ics` (an importable snapshot).
- `checks/` — standard-library unit tests and browser checks for the calendar, packs, assessments, drills, projects and release. Run with `python3 -B -m unittest discover -s checks`; some tests need `instructor/` and `lessons/src/`, which are not in this repo.
- `dashboard/` — the offline study desk (`index.html`), with JSON export/import of your record. See `dashboard/README.md`.
- `tools/` — Python scripts that render lessons, build drills, exam pages and the calendar, and package a release. See `tools/RELEASE.md`.
- `lessons/` — all class content: `lesson_000`, `lesson_001`, `week_01`–`week_16` and `stage_01`–`stage_05`.

## Kept outside this repo
- `instructor/` — answer keys, rubrics and remediation paths. Private by design and never part of the student pack.
- `submissions/` — your own work. Assignments say to save copies here (for example `submissions/hw_003/hw_003.py`); keep it on your Mac.
- `lessons/src/` — lesson sources used by the render tools.
- `lessons/week_17`–`week_49` — linked from START_HERE but not uploaded yet.

## One-line summaries (what's in the repo)
- `lessons/lesson_000/` — L000: write, run and edit a `.py` file on a Mac (Terminal, TextEdit or VS Code).
- `lessons/lesson_001/` — L001: print, strings and integers (offline index and printable).
- `lessons/week_01/` — L002–L003: types, arithmetic, first errors, variables and assignment; HW-002, converter lab, quiz, flashcards.
- `lessons/week_02/` — L004–L006: if/elif/else, boolean logic, input validation; HW-003, lab, quiz, flashcards.
- `lessons/week_03/` — L007–L009: while/for loops, range(), string methods, break/continue, dictionaries; HW-004, lab, quiz, flashcards.
- `lessons/week_04/` — L010–L012: reading and writing files, `with` blocks, functions and the Meridian pipeline; HW-007, lab, quiz, flashcards.
- `lessons/week_05/` — L013–L015: lists, tuples and sets.
- `lessons/week_06/` — L016–L018: branch reporting.
- `lessons/week_07/` — L019–L021: search and growth, with an interactive search desk.
- `lessons/week_08/` — L022–L024: sorting and recursion, with an interactive call trace.
- `lessons/week_09/` — L025–L027: classes and instances.
- `lessons/week_10/` — L028–L030: inheritance and exceptions.
- `lessons/week_11/` — L031–L033: modules, CSV and command lines.
- `lessons/week_12/` — L034–L036: type hints, tests and cumulative review.
- `lessons/week_13/` — L037–L039: Unicode, exceptions and method lookup.
- `lessons/week_14/` — L040–L042: abstract classes and protocols.
- `lessons/week_15/` — L043–L045: closures and decorators.
- `lessons/week_16/` — L046–L048: class creation and metaclasses.
- `lessons/stage_01/` — PCEP stage: midterm, garden workshops, management-report portfolio, three timed PCEP practice forms, 100 drills.
- `lessons/stage_02/` — PCAP stage: midterm, eight associate workshops, inventory portfolio, drills, three PCAP practice forms.
- `lessons/stage_03/` — PCPP1 stage: midterm, professional workshops, circulation portfolio, drills, three PCPP1 practice forms.
- `lessons/stage_04/` — PCPP2 stage: midterm, systems engineering workshops, archive pipeline portfolio, drills, three PCPP2 practice forms, internal exam.
- `lessons/stage_05/` — AI governance stage: 200 drills, midterm, governance capstone project, cumulative final.
