"""What tools/build_dashboard.py puts into the dashboard: answer keys, hints, the exam steps and the placement test."""
import base64
import json
from pathlib import Path
import re
import sys
from unittest import TestCase
import zlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
import build_dashboard


def answer_keys():
    packed = (ROOT/'app/keys-data.js').read_text()
    return json.loads(zlib.decompress(base64.b64decode(max(re.findall(r'"([A-Za-z0-9+/=]{200,})"', packed), key=len))))


def course():
    text = (ROOT/'app/course-data.js').read_text()
    return json.loads(text[text.index('{'):text.rindex('}')+1])


def starter(uid):
    kind, number = uid.split('-')
    pattern = 'week_*/hw_%s.py' % number if kind == 'HW' else 'week_%s/lab_*.py' % number
    return next((ROOT/'lessons').glob(pattern)).read_text()


def line(text):
    return re.sub(r'\s+', ' ', text.strip())


class Keys(TestCase):
    def test_a_key_shows_only_its_own_work(self):
        """A student sees a key after submitting, so it must not give away other homework, labs or quizzes."""
        own = {'HW': r'%s\b|homework', 'LAB': r'\blab\b', 'QUIZ': r'^Quiz\b'}
        keys = answer_keys()
        self.assertEqual(sum(uid.startswith(('HW-', 'LAB-', 'QUIZ-')) for uid in keys), 50+49+49)
        for uid, key in keys.items():
            if uid.startswith('BANK-'):
                continue
            with self.subTest(item=uid):
                self.assertTrue(key['md'].strip())
                self.assertNotRegex(key['md'], r'PRIVATE|\n#+ [^\n]*(?:Recovery|Remediation|Instructor|Private)')
                kind = uid.split('-')[0]
                for title in re.findall(r'(?m)^## (.+)$', key['md']) if kind in own else []:
                    self.assertRegex(title, '(?i)'+(own[kind] % uid if kind == 'HW' else own[kind]))
                    self.assertEqual(set(re.findall(r'HW-\d{3}', title))-{uid}, set())

    def test_first_practicals_have_their_worked_answer(self):
        keys = answer_keys()
        for uid, code in [('LAB-01', 'celsius + 273.15'), ('LAB-02', 'print("Teen")'),
                          ('HW-004', 'employee_roster.get'), ('LAB-03', 'privileges.get')]:
            self.assertIn(code, keys[uid]['md'], uid)


class Hints(TestCase):
    def setUp(self):
        self.hints = build_dashboard.read_hints()

    def test_three_hints_for_every_exercise(self):
        self.assertEqual(set(self.hints), {uid for uid in answer_keys() if uid.startswith(('HW-', 'LAB-'))})
        for uid, exercises in self.hints.items():
            with self.subTest(item=uid):
                self.assertGreaterEqual(len(exercises), 2)
                parts = re.findall(r'(?:PARTS?|AND|TODO.*, Part) (\d)\b', starter(uid))
                self.assertEqual(re.findall(r'Part (\d) ·', '\n'.join(exercises)), sorted(set(parts)))
                for label, hints in exercises.items():
                    self.assertEqual(len(hints), 3, label)
                    for hint in hints:
                        self.assertGreater(len(hint), 20, label)
                        self.assertEqual(hint.count('```')%2, 0, label)

    def test_items_and_exercises_appear_once(self):
        items, labels = [], []
        for row in (ROOT/'lessons/src/hints.md').read_text().splitlines():
            if row.startswith('# '):
                items.append(row)
            elif row.startswith('## '):
                labels.append((items[-1], row))
        self.assertEqual(sorted(set(items)), sorted(items))
        self.assertEqual(sorted(set(labels)), sorted(labels))

    def test_hints_do_not_give_the_answer(self):
        """A last hint can come close, but most lines of the worked answer still have to come from the student."""
        keys = answer_keys()
        for uid, exercises in self.hints.items():
            with self.subTest(item=uid):
                key = keys[uid]
                worked = list(key['files'].values())+re.findall(r'```(?:python)?\n(.*?)```', key['md'], re.S)
                given = {line(l) for l in starter(uid).splitlines()}
                answer = {line(l) for text in worked for l in text.splitlines()}-given
                answer = {l for l in answer if len(l) > 14 and l[0] not in '#"\''}
                self.assertTrue(answer)
                text = '\n'.join(hint for hints in exercises.values() for hint in hints)
                told = {line(l) for l in text.splitlines()}|{line(c) for c in re.findall(r'`([^`\n]+)`', text)}
                self.assertLess(len(answer & told), .4*len(answer), sorted(answer & told))


class Exams(TestCase):
    """Workshops, practice banks and practice exams for the four Python exams."""
    @classmethod
    def setUpClass(cls):
        cls.course, cls.keys = course(), answer_keys()
        cls.items = {it['id']: it for it in cls.course['items']}

    def test_every_workshop_has_a_guide_and_answer_notes(self):
        workshops = [it for it in self.items.values() if it['kind'] == 'workshop']
        self.assertEqual([sum(it['stage'] == stage for it in workshops) for stage in (1, 2, 3, 4)], [10, 8, 10, 10])
        for it in workshops:
            with self.subTest(item=it['id']):
                guide, notes = (ROOT/it['doc']).read_text(), self.keys[it['id']]['md']
                self.assertGreater(len(notes), 200)
                # Notes are for the student, and every numbered check of the guide has one.
                self.assertNotRegex(notes, r'PRIVATE|(?i:instructor|the student)')
                asked = set(re.findall(r'\*\*(G\d+\.\d+\.\d+)\*\*', guide))
                self.assertEqual(asked-set(re.findall(r'G\d+\.\d+\.\d+', notes)), set())

    def test_steps_come_in_order(self):
        """Workshops, review session, practice exam, real exam. The other forms are extra."""
        ids = list(self.items)
        for stage, exam in enumerate(self.course['exams'].values(), 1):
            code = exam['code']
            steps = [code+'-REVIEW', code+'-A', code+'-EXAM']
            workshops = [uid for uid, it in self.items.items() if it['kind'] == 'workshop' and it['stage'] == stage]
            places = [ids.index(uid) for uid in workshops+steps]
            self.assertEqual(places, sorted(places))
            self.assertEqual([self.items[uid]['after'] for uid in steps[1:]], steps[:2])
            self.assertTrue(all(self.items[code+form].get('extra') for form in ('-B', '-C')))

    def test_practice_exams_match_the_real_ones(self):
        """Three forms with the questions and minutes of the real exam and one key for each question."""
        for code, exam in self.course['exams'].items():
            for form in 'ABC':
                uid = '%s-%s' % (code, form)
                with self.subTest(form=uid):
                    questions = self.items[uid]['exam']['questions']
                    self.assertEqual(len(questions), exam['questions'])
                    self.assertEqual(self.items[uid]['minutes'], exam['minutes'])
                    answers = dict(re.findall(r'(?m)^### (\S+) · .+\n\n\*\*([A-F]+)\*\*', self.keys[uid]['md']))
                    self.assertEqual(list(answers), [q['id'] for q in questions])
                    for q in questions:
                        two = 'select two' in json.dumps(q, ensure_ascii=False).lower()
                        self.assertEqual(len(answers[q['id']]), 2 if two else 1, q['id'])
                        self.assertLess(max(map('ABCDEF'.index, answers[q['id']])), len(q['options']), q['id'])

    def test_placement_test(self):
        """One short paper for each exam: questions from its Form C, at least one from every section, each with a key."""
        for stage, (code, exam) in enumerate(self.course['exams'].items(), 1):
            uid = 'PLACE-%d' % stage
            with self.subTest(item=uid):
                item, form = self.items[uid], self.items[code+'-C']['exam']['questions']
                questions = item['exam']['questions']
                self.assertEqual(len(questions), 15)
                self.assertTrue(item['extra'] and all(q in form for q in questions))
                self.assertEqual(re.findall(r'(?m)^### (\S+) · .+\n\n\*\*[A-F]+\*\*', self.keys[uid]['md']), [q['id'] for q in questions])
                numbers = [int(q['id'].rsplit('-', 1)[1]) for q in questions]
                for section in exam['sections']:
                    self.assertTrue(any(section['first'] <= n <= section['last'] for n in numbers), section['name'])

    def test_sections_cover_every_question(self):
        for code, exam in self.course['exams'].items():
            covered = [n for s in exam['sections'] for n in range(s['first'], s['last']+1)]
            self.assertEqual(covered, list(range(1, exam['questions']+1)), code)
            for section in exam['sections']:
                self.assertTrue(section['review'], section['name'])
                for link in section['review']:
                    self.assertTrue((ROOT/link['path']).is_file(), link['path'])

    def test_practice_banks(self):
        """Every exercise has an answer and leads to a lesson or workshop to review."""
        for stage, bank in self.course['banks'].items():
            answers = self.keys['BANK-'+stage]['answers']
            self.assertEqual([e['id'] for e in bank['exercises']], list(answers))
            self.assertTrue(all(answers.values()))
            self.assertEqual({e['section'] for e in bank['exercises']}, set(range(len(bank['sections']))))
            self.assertLessEqual({e['item'] for e in bank['exercises']}, set(self.items))
