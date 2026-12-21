"""Add the course bar (home, previous, pack guide, next, "Up next") to every class page.

Lesson pages stay self-contained, so the bar is inlined as a small script between
two marker comments. Running this again replaces the old bar, so re-run it after
rendering lessons or changing the calendar:

    python3 tools/add_lesson_nav.py
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- course-bar -->', '<!-- /course-bar -->'
BLOCK = re.compile(re.escape(START) + r'.*?' + re.escape(END), re.S)
QUIZ_START, QUIZ_END = '<!-- quiz-recorder -->', '<!-- /quiz-recorder -->'
QUIZ_BLOCK = re.compile(re.escape(QUIZ_START) + r'.*?' + re.escape(QUIZ_END), re.S)
# Interactive pages that lessons link to. They only need links to open in the dashboard.
EXTRA_PAGES = ('lessons/week_07/search.html', 'lessons/week_08/trace.html')


def course_rows():
    text = (ROOT / 'dashboard' / 'course.js').read_text(encoding='utf-8')
    return json.loads(text.removeprefix('const COURSE = ').strip().removesuffix(';'))['rows']


def pack_of(path):
    m = re.search(r'week_(\d+)', path)
    return int(m.group(1)) if m else 1


def split(item):
    head, _, rest = item.partition(' — ')
    return head, (head + ' · ' + rest) if rest else item


def data_for(rows, lessons, i):
    row = lessons[i]
    data = dict(id=row['id'], at=i + 1, total=len(lessons), pack=pack_of(row['path']),
                guide=f"lessons/week_{pack_of(row['path']):02}/README.md", prev=None, next=None, task=None)
    for key, other in (('prev', lessons[i - 1] if i else None), ('next', lessons[i + 1] if i + 1 < len(lessons) else None)):
        if other:
            short, title = split(other['item'])
            data[key] = dict(short=short, title=title, path=other['path'])
    if data['next']:
        later = rows[rows.index(row) + 1:]
        due = next((r for r in later if r['type'] != 'class' and r['path'] and r['date'] <= lessons[i + 1]['date']), None)
        if due:
            label = split(due['item'])[0]
            data['task'] = dict(short=('Homework ' if due['type'] == 'homework' else '') + label, path=due['path'])
    return data


def warm_up(first):
    """Lesson 000 comes before the calendar starts, so it has no row of its own."""
    short, title = split(first['item'])
    return dict(id='class-L000', at=0, total=147, pack=1, guide='lessons/week_01/README.md', prev=None,
                next=dict(short=short, title=title, path=first['path']), task=None)


def main():
    rows = course_rows()
    lessons = [r for r in rows if r['type'] == 'class' and r['path']]
    bridge = (ROOT / 'tools' / 'frame_bridge.js').read_text(encoding='utf-8')
    script = bridge + (ROOT / 'tools' / 'lesson_nav.js').read_text(encoding='utf-8')
    changed = 0
    pages = [(warm_up(lessons[0]), 'lessons/lesson_000/index.html')]
    pages += [(data_for(rows, lessons, i), row['path']) for i, row in enumerate(lessons)]
    for data, path in pages:
        page = ROOT / path
        if not page.exists() or not page.name.endswith('.html'):
            continue
        text = BLOCK.sub('', page.read_text(encoding='utf-8'))
        payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
        block = f"{START}<script>\n{script.replace('__DATA__', payload)}</script>{END}"
        if '</body>' not in text:
            continue
        cut = text.rindex('</body>')
        new = text[:cut] + block + text[cut:]
        if new != page.read_text(encoding='utf-8'):
            page.write_text(new, encoding='utf-8')
            changed += 1
    print(f'Updated the course bar on {changed} lesson pages.')
    for path in EXTRA_PAGES:
        page = ROOT / path
        old = page.read_text(encoding='utf-8')
        text = BLOCK.sub('', old)
        cut = text.rindex('</body>')
        new = text[:cut] + f"{START}<script>\n{bridge}</script>{END}" + text[cut:]
        if new != old:
            page.write_text(new, encoding='utf-8')
    add_quiz_recorders(rows)


def add_quiz_recorders(rows):
    """Inline the score recorder into each auto-checked quiz page (safe to re-run)."""
    script = (ROOT / 'tools' / 'quiz_recorder.js').read_text(encoding='utf-8')
    changed = 0
    for page in sorted(ROOT.glob('lessons/week_*/quiz_week_*.html')):
        pack = int(re.search(r'quiz_week_(\d+)', page.name).group(1))
        quiz_id = next((r['id'] for r in rows if r['type'] == 'quiz' and pack_of(r['path']) == pack), f'quiz-Week-{pack}')
        old = page.read_text(encoding='utf-8')
        text = QUIZ_BLOCK.sub('', old)
        if '</body>' not in text or 'scoreLine' not in text:
            continue
        payload = json.dumps(dict(id=quiz_id, pack=pack))
        block = f"{QUIZ_START}<script>\n{script.replace('__QUIZ__', payload)}</script>{QUIZ_END}"
        cut = text.rindex('</body>')
        new = text[:cut] + block + text[cut:]
        if new != old:
            page.write_text(new, encoding='utf-8')
            changed += 1
    print(f'Updated the score recorder on {changed} quiz pages.')


if __name__ == '__main__':
    main()
