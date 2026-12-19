# INDEX

One line per folder. This file never lists a folder's files — it describes what
each holds and gives a one-line summary of finished classes/weeks. For the
current task, read NEXT.md (and only the files it names).

## Folders
- `calendar/` — CALENDAR.csv (course schedule) + course.ics (importable events).
- `checks/` — auto-check scripts (currently empty; M5 will populate).
- `dashboard/` — student progress dashboard (currently empty; M4 will populate).
- `data/` — machine-readable student data (gradebook.md).
- `instructor/` — answer keys, rubrics, and remediation paths; NOT part of the student pack.
- `lessons/` — all class content, grouped by week (lesson_000, lesson_001, week_01, week_02).
- `submissions/` — student's work-in-progress files and per-assignment check scripts; never overwritten.
- `archive/` — superseded versions of build files (e.g. handoff_old.md).

## One-line summaries (finished work)
- `lessons/lesson_000/` — L000: write, run, edit a `.py` file on a Mac (Terminal/TextEdit/VS Code).
- `lessons/week_04/` — L010 (Mon Jan 11): file I/O intro — open(), readline()/EOF, for line in f, .strip()/".split(", ")"/unpacking, close() & with blocks, Meridian roster report; exit ticket -> submissions/lesson_010_exit.txt. L011 (Wed Jan 13): writing files — open(..., "w"), .write(), "a" append mode, with on the write side, list + "".join() build-up, read-transform-write pipeline; exit ticket -> submissions/lesson_011_exit.txt. L012 (Fri Jan 15): functions — def + parameters, return vs print, functions feeding functions, the full Meridian pipeline wrapped in process_line/count_offline/build_report; in-browser evaluator extended with def/return/user-defined function calls; exit ticket -> submissions/lesson_012_exit.txt. Week pack README (classes, reading, HW-007, lab-week-04, quiz-week-04, flashcards); 10-question Week 4 quiz; 12 Anki flashcards.
- `lessons/lesson_001/` — L001: print, strings & integers (offline index + printable).
- `lessons/week_01/` — L002 types/arithmetic/first errors; L003 variables & assignment; HW-002, lab, quiz, flashcards.
- `lessons/week_02/` — L004–L006 if/elif/else, and/or/not, in/not in; HW-003, access-advisor lab, quiz, flashcards.
- `lessons/week_03/` — L007 while loops & lists (log-watcher demo); L008 for loops, range() & string methods (Meridian roster demo, in-browser evaluator); L009 break/continue & dictionaries (Meridian incident log + privilege roster, in-browser evaluator extended with break/continue and dict support); week pack README (classes, reading, HW-004, lab, quiz, flashcards); 10-question Week 3 quiz (trace/predict/write/conceptual, closed-book 30 min); 12 Anki flashcards (loops, break/continue, dictionaries).
- `lessons/week_04/` — L010 (Mon Jan 11): file I/O intro — `open()`, `readline()`/`while` vs `for line in f`, `.strip()`/`.split(", ")`/unpacking, `close()` & `with` blocks, Meridian roster report (in-browser: simulated file via pasted string); reading: docs.python.org 7.2/7.2.1; exit ticket → submissions/lesson_010_exit.txt. L011 (Wed Jan 13): writing files — `open(..., "w")` (erases existing file), `.write()` (no newline added), `with` blocks on the write side, `"a"` append mode, list + `"".join()` build-up, read → transform → write pipeline (in-browser: simulated input string + output list); reading: docs.python.org 7.2/7.2.1 + 5.3; exit ticket → submissions/lesson_011_exit.txt. L012 (Fri Jan 15): functions — `def` + parameters, `return` vs `print`, functions feeding functions, the full Meridian pipeline wrapped in `process_line`/`count_offline`/`build_report` (in-browser: simulated input string + printed output; real `open()` I/O on disk in HW-007); reading: docs.python.org 4.3 "Defining Functions"; exit ticket → submissions/lesson_012_exit.txt.
