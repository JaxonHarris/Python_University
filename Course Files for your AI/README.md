# Python University

A self-paced, offline Python course: 148 lessons (L000-L147) in 49 weekly packs,
homework, weekly labs with self-checkers, timed quizzes, five stage projects and
PCEP/PCAP/PCPP1/PCPP2 practice exams. Everything runs locally in a browser and a
Python 3 interpreter. No server or account is needed.

## Run it

After changing lessons, quizzes, labs, homework, exams or keys, rebuild in this order:
`python3 -B tools/add_lesson_nav.py`, `python3 -B tools/build_course_home.py`, `python3 -B tools/build_dashboard.py`.
Browser check for the dashboard: `python3 checks/dashboard_app_browser.py` (needs Playwright).


Students open `Python University Dashboard.html` (one folder up) in Google Chrome and
do the whole course there. This folder holds what the dashboard needs, and is meant
to be read by the student's AI assistant and by course maintainers.

The `.py` files can also be run with a local Python 3 from this folder, for example:

```sh
python3 lessons/week_01/check_lab_week_01.py
```

`submissions/` is in `.gitignore`, so learner work never gets committed.

## What's in the repository

| Folder | What it holds |
|---|---|
| `AI_GRADING_GUIDE.md` | How any AI assistant grades the student's work and records grades |
| `app/` | The dashboard's code, course data (`tools/build_dashboard.py`) and bundled offline Python (`tools/vendor_python.py`) |
| `submissions/`, `progress/`, `grading/`, `grades/` | Written by the dashboard and the student's AI (learner data; not committed except the empty `grades/ai_grades.js`) |
| `index.html`, `read.html`, `code.html`, `dashboard/` | The older course home, reader and study desk (the lesson pages still link to them when opened on their own) |
| `lessons/` | Lesson pages, homework, labs and checkers, quizzes, flashcards, stage projects and exams |
| `lessons/src/` | Lesson, quiz, exam and drill sources the pages are built from |
| `calendar/` | Class, homework, lab and quiz dates (CSV and ICS) |
| `instructor/` | **Answer keys and worked solutions**: weekly keys, three different solutions for every homework and lab (`solutions/`), worked labs with their companion files, stage project keys, exam and drill keys |
| `tools/` | Build scripts (calendar, lesson rendering, course home, release ZIPs). `stage_work.py` lists the workshops, midterms, projects and steps to the Python exams in the order students do them, and sets the length of the placement test |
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
