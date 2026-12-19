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
    "syntax": "5fd781679b932611d8384e99552f022f4d5af7bea17a659944a16e946c2edc61",
    "expressions": "d2ccc5ecc1c0831d74e0b5718171b095cbfc15b722cc74f53138b7feac7f7b9a",
    "decisions": "71bfd5c01a037e3b0bd5e1fb8158528cf272afc5662034a6a43bc3baa2eae76d",
    "iteration": "430da2e43b19b7b5b80dc0e06ac62e32d6972e6431e66cabc7fd563d02b38471",
    "lists": "9fbfaeabc0c2475422284cff7994fa3970742ceed3574b5bcdd0918cedce82d2",
    "collections": "fb547b30c9ed5ced5e57d5db3b8e2b08bce4381ce749b7b4f93c7b62baf1da95",
    "strings": "237f2aa1d3cc4ec7772f0abac4472095d144df82b70ca14e0c720cbe1e4755a7",
    "calls": "3324e2e92c81f5172dcd7fac0c97627f3801dcd6828728708248c8c2413b669c",
    "recovery": "0c2dfc398cba6c573f21b6a753397e3a608fbfb6fda36cc13a2daee09629583e",
    "modules": "c10a754ad835928db6e59909b675dd0fed92d4036646bf44fb33b23902a367c8"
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
