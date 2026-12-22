"""What tools/build_dashboard.py puts into the dashboard: answer keys and three-level hints."""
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
