# Python University

A self-paced, offline Python course: 148 lessons (L000-L147) in 49 weekly packs,
homework, weekly labs with self-checkers, timed quizzes, five stage projects and
PCEP/PCAP/PCPP1/PCPP2 practice exams. Everything runs locally in a browser and a
Python 3 interpreter. No server or account is needed.

## Run it

1. Download the repository (green **Code** button, then **Download ZIP**) or clone it.
2. Open `index.html` in your browser. That is the course home: today's class,
   due dates, saved progress, scores and your running grade.
3. Start with [START_HERE.md](START_HERE.md) and the [syllabus](SYLLABUS.md).
   The schedule is in [calendar/](calendar/) (`course.ics` imports into any calendar app).

Homework and labs are `.py` files in `lessons/week_NN/`. Copy each one into a
`submissions/` folder before you work on it (for example
`submissions/lab_week_01/lab_week_01.py`), then check it:

```sh
python3 lessons/week_01/check_lab_week_01.py
```

`submissions/` is in `.gitignore`, so your own work never gets committed.
Progress and scores you record on the course pages stay in your browser.

## What's in the repository

| Folder | What it holds |
|---|---|
| `index.html`, `read.html`, `code.html`, `dashboard/` | Course home, document reader, code viewer and study desk |
| `lessons/` | Lesson pages, homework, labs and checkers, quizzes, flashcards, stage projects and exams |
| `lessons/src/` | Lesson, quiz, exam and drill sources the pages are built from |
| `calendar/` | Class, homework, lab and quiz dates (CSV and ICS) |
| `instructor/` | **Answer keys and worked solutions**: weekly keys, worked labs with their companion files, stage project keys, exam and drill keys |
| `tools/` | Build scripts (calendar, lesson rendering, course home, release ZIPs) |
| `checks/` | Automated tests for the whole course |

The answer keys are included so you can run the course on your own. Attempt
each homework, lab and quiz before you open `instructor/`.

## Rebuild and test

```sh
python3 -B -m unittest discover -s checks
```

Use Python 3.12, or set `COURSE_PY312` to a Python 3.12 interpreter, for the
PCPP practice-form traces. The browser suites (`checks/*_browser.py`) need
Playwright and Chromium. Build steps are in [tools/RELEASE.md](tools/RELEASE.md).
After changing a lesson source, run `python3 tools/add_lesson_nav.py`, then
`python3 tools/build_course_home.py`.
