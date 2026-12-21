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
CODE_OUT = ROOT / 'dashboard' / 'code-files.js'
SKIP = {'.git', 'instructor', 'submissions', 'node_modules', '__pycache__', 'src', 'releases'}
LISTED = {'.md', '.html', '.py', '.tsv', '.csv', '.ics'}


def course_files():
    for path in sorted(ROOT.rglob('*')):
        rel = path.relative_to(ROOT)
        if (path.is_file() and not SKIP.intersection(rel.parts) and path.suffix in LISTED
                and not any(part.startswith('.') for part in rel.parts)
                and rel.as_posix() not in PRIVATE and rel.parts[0] not in {'tools', 'checks'}):
            yield rel.as_posix()


def bundle(files, read=lambda name: (ROOT / name).read_text(encoding='utf-8')):
    """Return docs.js text for the given course files; read() supplies each page's text."""
    docs = {name: read(name) for name in files if name.endswith('.md')}
    body = json.dumps(dict(files=list(files), docs=docs), ensure_ascii=False, separators=(',', ':'))
    # Keep the bundle safe to embed: a stray "</script>" can never close a tag.
    body = body.replace('</', '<\\/')
    return 'const DOCS = ' + body + ';\n'


def viewable_code(files):
    """Python files a learner opens from the course: starters, labs, checkers."""
    return [name for name in files if name.startswith('lessons/') and name.endswith('.py')]


def code_bundle(files, read=lambda name: (ROOT / name).read_text(encoding='utf-8')):
    """Return code-files.js text: the .py files shown by code.html."""
    body = json.dumps({name: read(name) for name in viewable_code(files)}, ensure_ascii=False, separators=(',', ':'))
    return 'const CODE = ' + body.replace('</', '<\\/') + ';\n'


def student_code_bundle(public):
    """code-files.js for the student pack, built from student views of public files."""
    from tools.release import student_view
    files = sorted(name for name in public if (ROOT / name).is_file())
    return code_bundle(files, lambda name: student_view(name, (ROOT / name).read_bytes()).decode('utf-8'))


def student_bundle(public):
    """docs.js for the student pack: only files in that pack, each in its student view.

    Called by tools/release.py so the local copy keeps full pages (instructor notes,
    progress) while the student pack never carries them."""
    from tools.release import student_view
    files = sorted(name for name in public if (ROOT / name).is_file())
    read = lambda name: student_view(name, (ROOT / name).read_bytes()).decode('utf-8')
    return bundle(files, read)


def build():
    files = list(course_files())
    OUT.write_text(bundle(files), encoding='utf-8')
    CODE_OUT.write_text(code_bundle(files), encoding='utf-8')
    return len(files), sum(name.endswith('.md') for name in files)


if __name__ == '__main__':
    total, pages = build()
    print(f'Wrote {OUT.relative_to(ROOT)}: {pages} readable pages, {total} course files listed.')
