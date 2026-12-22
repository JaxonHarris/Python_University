"""Every solution in instructor/keys/solutions.md is correct and fits what the student knows."""
import ast
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
import build_dashboard


class Solutions(TestCase):
    def setUp(self):
        self.solutions = build_dashboard.read_solutions()

    def test_each_item_has_different_solutions_with_a_note(self):
        for uid, solutions in self.solutions.items():
            with self.subTest(item=uid):
                self.assertEqual(len(solutions), 3)
                self.assertEqual(sum('common' in s for s in solutions), 1)
                self.assertEqual(len({ast.dump(ast.parse(s['code'])) for s in solutions}), len(solutions))
                for solution in solutions:
                    self.assertGreater(len(solution['note']), 40)
                    self.assertLessEqual(set(solution), {'title', 'note', 'code', 'part', 'common', 'preview'})
                    uses_f_string = any(isinstance(n, ast.JoinedStr) for n in ast.walk(ast.parse(solution['code'])))
                    if uses_f_string:  # taught in Lesson 043
                        self.assertIn('preview', solution)

    def test_programs_print_the_required_line(self):
        for uid, runs in build_dashboard.PROGRAM_CHECKS.items():
            for solution in self.solutions[uid]:
                for typed, expected in runs:
                    with self.subTest(item=uid, solution=solution['title'], typed=typed):
                        out = subprocess.run([sys.executable, '-I', '-c', solution['code']], input='\n'.join(typed),
                                             capture_output=True, text=True, timeout=20)
                        # input() leaves its question on the same line when nobody presses Enter.
                        self.assertTrue(out.stdout.endswith(expected+'\n'), out.stdout+out.stderr)

    def test_lab_solutions_pass_the_lab_checker(self):
        for uid in (u for u in self.solutions if u.startswith('LAB-')):
            name = 'lab_week_%s.py' % uid[4:]
            worked = (ROOT/'instructor/labs'/name[:-3]/name).read_text()
            for solution in self.solutions[uid]:
                with self.subTest(item=uid, solution=solution['title']), tempfile.TemporaryDirectory() as folder:
                    part = r'(?ms)^(# PART %d ·.*?\n)(?=[^#\n]).*?(?=^# ={20,}$)' % solution['part']
                    code, changed = re.subn(part, lambda m: m[1]+solution['code']+'\n\n', worked)
                    self.assertEqual(changed, 1)
                    copy = Path(folder)/name
                    copy.write_text(code)
                    checker = ROOT/'lessons'/('week_'+uid[4:])/('check_'+name)
                    out = subprocess.run([sys.executable, '-B', checker, copy], capture_output=True, text=True, timeout=120)
                    self.assertEqual(out.returncode, 0, out.stdout+out.stderr)
                    self.assertIn(' 0 to fix · 0 still to do', out.stdout)
