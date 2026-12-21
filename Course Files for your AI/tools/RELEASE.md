# Offline build and recovery

From the project root, run these commands with a recent Python 3.9+ interpreter.
The standard-library checks use synthetic data and reviewed, hash-pinned
instructor examples. They do not run arbitrary student programs.

```sh
python3 -B tools/course_calendar.py
python3 -B tools/render_lesson.py lessons/src/class_007.md
python3 -B tools/study_lesson.py
python3 -B -m tools.exam_page
python3 -B -m tools.drills
python3 -B tools/dashboard_data.py
python3 -B tools/print_lessons.py
python3 -B -m unittest discover -s checks
python3 -B checks/early_browser.py
python3 -B checks/dashboard_browser.py
python3 -B checks/paper_browser.py
python3 -B checks/drill_browser.py
python3 -B -m tools.release
```

Use Python 3.12 or set COURSE_PY312 to a trusted Python 3.12 executable for the PCPP1 code traces. Run checks/paper_browser.py after building or revising a timed paper.

For all Stage 3 workshop checks use Python 3.11+ or set COURSE_PY311 to a trusted Python 3.11+ executable. Earlier versions skip the checks requiring newer syntax and dataclass behavior when no suitable interpreter is configured. Run the full suite on a supported interpreter before release.

For full Stage 2 matching checks, use Python 3.10+ or set COURSE_PY310 to a trusted Python 3.10+ executable before running the suite under Python 3.9. Without it, 3.9 verifies the parser limitation and skips the positive matching test.

The browser check needs a locally installed Playwright and Chromium. For an
offline manual check, follow dashboard/README.md. Regenerate after source
changes. When adding a new unit, expand the explicit course lists in
tools/release.py, then verify links and the released dashboard.

## Two separate archives

Each build writes timestamped ZIPs and adjacent SHA-256 files in releases/.
All output stays local. The student ZIP contains only selected course pages,
starters, printable copies, calendar, dashboard and a file manifest. It opens
at L001 without the learner's history. Extract the whole ZIP before opening
dashboard/index.html.

The private ZIP preserves course sources, assessment keys, build notes,
checks and tooling. Keep it private. It excludes submissions, grades, learner
profiles, personal record files, historical archives and earlier releases.
Separately retain your exported Study Desk JSON. Neither archive backs up
personal work. The private backup preserves the original authoring pages,
which can include personalized schedule notes.

## Restore an authored course

Use only a trusted private ZIP and the matching original checksum. A checksum
detects accidental changes but does not prove who produced a file. Keep both
files in releases/ and use the matching version of the recovery tool. Replace
the example name with the actual filename.

```sh
python3 -B -m tools.release --restore releases/python-university-private-TIMESTAMP.zip
```

The tool verifies the package type, allowed file list, checksums and internal
links before creating a fresh directory under releases/. It checks every
restored file and prints the new path. Open the recovered dashboard there.
The working project is never replaced. Recovered folders and earlier ZIPs
are outside the release allowlist, so repeated backups remain independent.
