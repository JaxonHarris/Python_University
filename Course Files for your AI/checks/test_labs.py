"""Lab checkers: blank starters report only work still to do, and every
worked instructor copy passes its checker completely."""
import ast
import re
import subprocess
import sys
from pathlib import Path
from unittest import TestCase, skipUnless

from tools.packs import PACKS

ROOT = Path(__file__).resolve().parents[1]
LABS = ROOT / "instructor" / "labs"


def weeks():
    return [n for n in range(1, len(PACKS) + 1)
            if (ROOT / f"lessons/week_{n:02}/check_lab_week_{n:02}.py").is_file()]


def check(week, target):
    checker = ROOT / f"lessons/week_{week:02}/check_lab_week_{week:02}.py"
    done = subprocess.run([sys.executable, "-B", str(checker), str(target)], cwd=ROOT,
                          capture_output=True, text=True, timeout=300)
    summary = re.search(r"Summary: (\d+) done · (\d+) to fix · (\d+) still to do", done.stdout)
    return done, summary


class LabCheckerTests(TestCase):
    def test_every_pack_has_a_checker(self):
        built = weeks()
        self.assertEqual(built, list(range(1, len(built) + 1)), "checkers should cover packs in order")
        self.assertTrue(built)

    def test_lab_layout(self):
        for week in weeks():
            with self.subTest(week=week):
                text = (ROOT / f"lessons/week_{week:02}/lab_week_{week:02}.py").read_text(encoding="utf-8")
                ast.parse(text)
                self.assertIn("HOW TO DO THIS LAB", text)
                self.assertIn("Click Check my lab", text)
                self.assertNotRegex(text, r"python3 |submissions/|Terminal")
                self.assertIn("TODO", text)
                self.assertRegex(text, r"(?m)^# =+\n# PART")
                self.assertNotIn("instructor/", text)

    def test_blank_starters_only_list_work_to_do(self):
        for week in weeks():
            with self.subTest(week=week):
                starter = ROOT / f"lessons/week_{week:02}/lab_week_{week:02}.py"
                done, summary = check(week, starter)
                self.assertIsNotNone(summary, done.stdout + done.stderr)
                self.assertEqual(done.returncode, 1)
                self.assertEqual(summary.group(1), "0", done.stdout)
                self.assertEqual(summary.group(2), "0", done.stdout)
                self.assertNotEqual(summary.group(3), "0")

    @skipUnless(LABS.is_dir(), "worked instructor copies are kept privately")
    def test_worked_copies_pass(self):
        for week in weeks():
            with self.subTest(week=week):
                copy = LABS / f"lab_week_{week:02}/lab_week_{week:02}.py"
                self.assertTrue(copy.is_file(), copy)
                done, summary = check(week, copy)
                self.assertIsNotNone(summary, done.stdout + done.stderr)
                self.assertEqual(done.returncode, 0, done.stdout)
                self.assertNotRegex(copy.read_text(encoding="utf-8"), r"(?m)^\s*# TODO (YOUR CODE|ANSWER)")
