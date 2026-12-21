"""Pin the reviewed synthetic workshop pages before executing any examples."""
import hashlib
from pathlib import Path
import re
import os
import subprocess
import sys
import tempfile
import unittest

from tools import release
from checks.private_material import needs_private_material

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'lessons/stage_01'
PINS = {
    "syntax": "25be2a108bb4710696b37464ded6242a61e91e1edcc4edfc13c37fe4c5745e75",
    "expressions": "3b5f573dbab89a6aaaa687cf9e0ba1eefee9ef1050b9084927b6fac21a995a25",
    "decisions": "3375ee2a41fd975980ff8c6a3ef3106150b945b2a8e0c1dda8d571974620eadf",
    "iteration": "3d344aa00ea519506a449dabc14fabab71fec8bbe128d8abdb3af082ac6db634",
    "lists": "6cd5d274b0d6682ae321b917e8925db4488f51cb2d2de453bf37dd4d44713100",
    "collections": "dd65c1d2e9e3b063abca98284b455fc414c301f3b2ba3a1c1db775d4dcedd91d",
    "strings": "709d286b96e28b6b5acd92d148890ac758eaee3917a46225dff3852a1463b069",
    "calls": "bd2da420a7c6d33168c30d018a6df64e9472693f81484bd759211795a5a9f197",
    "recovery": "cece115265a943f77d69864694198b5abbd5bc336d177283f380ed8796cb3e2e",
    "modules": "34bb3aff0fb11244b3eb7a67974dfc06123fafc2318817a9c030894aa41910ac"
}
POINTS = {
    "1.1.1": 5,
    "1.2.1": 5,
    "1.3.1": 5,
    "1.3.2": 5,
    "1.4.1": 8,
    "1.4.2": 6,
    "2.1.1": 5,
    "2.1.2": 5,
    "2.1.3": 5,
    "2.2.1": 5,
    "2.2.2": 5,
    "2.2.3": 4,
    "2.2.4": 4,
    "2.2.5": 4,
    "3.1.1": 6,
    "3.1.2": 8,
    "3.1.3": 4,
    "3.2.1": 5,
    "3.3.1": 6,
    "3.4.1": 5,
    "3.5.1": 10,
    "3.5.2": 7,
    "3.5.3": 4,
    "4.1.1": 6,
    "4.1.2": 8,
    "4.1.3": 6,
    "4.1.4": 7,
    "4.1.5": 5,
    "4.2.1": 5,
    "4.2.2": 4,
    "5.1.1": 5,
    "5.1.2": 5,
    "5.2.1": 3,
    "5.2.2": 5,
    "5.2.3": 6
}


@needs_private_material
class GardenTests(unittest.TestCase):
    def test_map_and_feedback(self):
        guide = (PAGES/'garden.md').read_text()
        key = (ROOT/'instructor/keys/garden.md').read_text()
        self.assertIn('lessons/stage_01/garden.md', release.PUBLIC)
        self.assertIn('instructor/keys/garden.md', release.PRIVATE)
        self.assertNotIn('instructor/keys/garden.md', release.PUBLIC)
        self.assertEqual(len(POINTS), 35)
        self.assertEqual(sum(POINTS.values()), 191)
        self.assertEqual(re.findall(r'^\*\*G([\d.]+)\*\* ',key,re.M),list(POINTS))
        ids = []
        for i, slug in enumerate(PINS, 1):
            self.assertIn(f'lessons/stage_01/{slug}.md', release.PUBLIC)
            page = (PAGES/f'{slug}.md').read_text()
            title = page.splitlines()[0].split(' · ')[1]
            checks = re.findall(r'^\*\*G([\d.]+)\*\* ', page, re.M)
            self.assertTrue(checks)
            for obj in checks:
                row = f'| {obj} | 1–{POINTS[obj]} | [W{i} · {title}]({slug}.md) | G{obj} |'
                self.assertEqual(guide.count(row), 1)
                ids.append(obj)
        self.assertEqual(ids, list(POINTS))

    def test_examples(self):
        for slug, pin in PINS.items():
            with self.subTest(workshop=slug), tempfile.TemporaryDirectory() as folder:
                raw = (PAGES/f'{slug}.md').read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(),pin)
                source, = re.findall(r'```python\n(.*?)```',raw.decode(),re.S)
                expected, = re.findall(r'```text\n(.*?)```',raw.decode(),re.S)
                p = subprocess.run([os.environ.get('COURSE_PY312',sys.executable),'-I','-B','-c',source],
                                   cwd=folder,input='9\n' if slug=='expressions' else '',
                                   capture_output=True, text=True, timeout=5)
                self.assertEqual(p.returncode,0,p.stderr)
                self.assertEqual(p.stdout,expected)
                if slug=='recovery':
                    self.assertEqual((Path(folder)/'garden.txt').read_text(),'4\nx\n0\n2\n')
