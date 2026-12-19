"""Bundle the course's Markdown pages and file list for the course home and reader.

Browsers refuse to read local files from a page opened with file://, so the
course home (index.html) and the reader (read.html) cannot fetch README.md,
quizzes or guides on their own. This script copies their text into
dashboard/docs.js. Run it again whenever a Markdown file is added or edited:

    python3 tools/build_course_home.py
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
try:  # Never bundle instructor-only files into the student-facing reader.
    from tools.release import PRIVATE
except Exception:
    PRIVATE = {'MISSION.md', 'PROFESSOR.md', 'HANDOFF.md', 'BACKLOG.md', 'BUILD_AUDIT.md'}

OUT = ROOT / 'dashboard' / 'docs.js'
SKIP = {'.git', 'instructor', 'submissions', 'node_modules', '__pycache__', 'src', 'releases'}
LISTED = {'.md', '.html', '.py', '.tsv', '.csv', '.ics'}


def course_files():
    for path in sorted(ROOT.rglob('*')):
        rel = path.relative_to(ROOT)
        if (path.is_file() and not SKIP.intersection(rel.parts) and path.suffix in LISTED
                and rel.as_posix() not in PRIVATE and rel.parts[0] not in {'tools', 'checks'}):
            yield rel.as_posix()


def build():
    files = list(course_files())
    docs = {name: (ROOT / name).read_text(encoding='utf-8') for name in files if name.endswith('.md')}
    body = json.dumps(dict(files=files, docs=docs), ensure_ascii=False, separators=(',', ':'))
    # Keep the bundle safe to embed: a stray "</script>" can never close a tag.
    body = body.replace('</', '<\\/')
    OUT.write_text('const DOCS = ' + body + ';\n', encoding='utf-8')
    return len(files), len(docs)


if __name__ == '__main__':
    total, pages = build()
    print(f'Wrote {OUT.relative_to(ROOT)}: {pages} readable pages, {total} course files listed.')
