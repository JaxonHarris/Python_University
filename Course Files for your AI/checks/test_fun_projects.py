"""The ungraded "Just for fun" projects: every file runs, using only a stand-in canvas."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
FAKE_CANVAS = '''calls = []
def _record(name):
    def draw(*args, **kwargs):
        calls.append(name)
    return draw
for _name in ("size", "clear", "rect", "circle", "line", "text"):
    globals()[_name] = _record(_name)
'''
INPUTS = {"FUN-01": "cat\npizza\nthe moon\n7\n", "FUN-04": "3\n",
          "FUN-05": "50\nabc\n30\n37\n", "FUN-08": "rock\nfoo\npaper\nquit\n"}


class FunProjects(TestCase):
    def test_manifest_and_files(self):
        entries = json.loads((ROOT/'lessons/src/fun_projects.json').read_text())
        self.assertGreaterEqual(len(entries), 8)
        listed = set()
        for e in entries:
            with self.subTest(project=e.get('id')):
                self.assertEqual(set(e), {'id','title','after_lesson','file','uses','minutes','blurb'})
                self.assertRegex(e['id'], r'^FUN-\d\d$')
                self.assertRegex(e['after_lesson'], r'^L0[01]\d$')
                listed.add(e['file'])
                with TemporaryDirectory() as tmp:
                    (Path(tmp)/'canvas.py').write_text(FAKE_CANVAS)
                    run = subprocess.run([sys.executable, '-B', str(ROOT/e['file'])], cwd=tmp,
                                         env={'PYTHONPATH': tmp}, input=INPUTS.get(e['id'], ''),
                                         text=True, capture_output=True, timeout=10)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    if 'canvas' in e['uses']:
                        self.assertIn('import canvas', (ROOT/e['file']).read_text())
        on_disk = {f'lessons/fun/{p.name}' for p in (ROOT/'lessons/fun').glob('*.py')}
        self.assertEqual(listed, on_disk)
