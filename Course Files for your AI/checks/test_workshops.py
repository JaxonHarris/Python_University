"""Run only reviewed Stage 2 workshop snippets with isolated synthetic inputs."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools.course_calendar import ROOT
from checks.test_packs import reviewed, run
from checks.private_material import needs_private_material

PINS = {
    'packages':'effc991702487ca6d6b99062aef49ba5ed6d4d85576a55ff218a91aeb90e373c',
    'objects':'a0ab6a69377a238a385b313008933e60b5debe0d7d56d135f331a65d46962907',
    'text':'048360fb41078e74fb110128e2c0dcdbfd42e860dec5b0c8ad08ebb272acb845',
    'loops':'03cd4b7ff22882dd9cc59cbc81852abe8669da11979a2bd6da5b16afc953284f',
    'matching':'dce3e8ea285101ec5092ca0851becc0843f80ed8c62e5cd95c7c0e542a65c4d2',
    'functions':'bdd425b51988285ae38437643e159d84f66d16f31615aba7d27e210d87cf5ca6',
    'streams':'e26469798b9c0a5840b2fb9b2ab441d72e605e3f8e505c056cf0e4fe002fff78',
    'review':'a74322e09b7719603b388d7436b6ba18a24f57de106991c2b24e736268c4ff7f',
}

def demo(name):
    return reviewed(ROOT/f'lessons/stage_02/{name}.md',PINS[name])

@needs_private_material
class WorkshopTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.keys=reviewed(ROOT/'instructor/keys/stage_02_workshops.md',
                          'eaeb9dbe14b82c01b3e5a85ac3b2ba434becbc1a33826af1d2ab848dd931166f')

    def test_package(self):
        rules,report=demo('packages')
        with TemporaryDirectory(dir=ROOT) as d:
            p=Path(d)/'shelf'
            desk=p/'desk'
            desk.mkdir(parents=True)
            for directory in (p,desk):
                (directory/'__init__.py').touch()
            (p/'rules.py').write_text(rules)
            (desk/'report.py').write_text(report)
            (desk/'check.py').write_text(self.keys[0])
            def launch(*args):
                return subprocess.run([sys.executable,'-E','-s','-S','-B',*args],cwd=d,
                                      capture_output=True,text=True,timeout=5)
            for name,out in [('report','shelf.desk True\nTrue False True'),('check','False True')]:
                r=launch('-m','shelf.desk.'+name)
                self.assertEqual((r.returncode,r.stdout.strip()),(0,out),r.stderr)
            self.assertIn('ImportError',launch('shelf/desk/report.py').stderr)
            self.assertEqual(launch('-c','import shelf.desk.report').stdout,'')

    def test_objects_and_text(self):
        self.assertEqual(run(demo('objects')[0]+'\n'+self.keys[1]).splitlines(),
            ["['A'] 3 ['_Bin__limit', '_Tray__limit', 'tags']",'Tray Bin __main__','True False ?'])
        a,b=demo('text')
        self.assertEqual(run(a).splitlines(),["['10', '2', 'A', 'a']","True True True True",
            "False True True True","False False True True","True False False False","True True","3 2"])
        self.assertEqual(run(b).splitlines(),["3","('format',) NoneType","('encoding',) UnicodeDecodeError"])

    def test_loops_functions(self):
        a,b=demo('loops')
        self.assertEqual(run(a).splitlines(),["['A', 'A', 'C'] [['b', 'a'], [], ['a', 'c']]",
            "['A', 'C']","{'A': 1, 'C': 1}"])
        self.assertEqual(run(b+'\n'+self.keys[2]),'0 None\nNone')
        a,b=demo('functions')
        self.assertEqual(run(a),'True False\n[4, 10]\n[]')
        self.assertEqual(run(b),'[False, False, False]\n[True, True, False]')
        self.assertEqual(run(self.keys[3]),'[1, 5]\n[3, 7]')

    def test_matching(self):
        code=demo('matching')[0]
        if sys.version_info < (3,10):
            with self.assertRaises(SyntaxError):
                compile(code,'matching','exec')
            if not os.environ.get('COURSE_PY310'):
                self.skipTest('Set COURSE_PY310 to Python 3.10+ for positive match checks')
        exe=os.environ.get('COURSE_PY310',sys.executable)
        with TemporaryDirectory(dir=ROOT) as d:
            r=subprocess.run([exe,'-I','-B','-S','-c',code+'''
assert [route(x) for x in [["loan","R",True],["loan","R"],["return","K",1],["loan","M","3"]]] == ["bad count","unknown","unknown","bad count"]
'''],cwd=d,text=True,capture_output=True,timeout=5)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual(r.stdout.splitlines(),["('loan', 'M', 2)","('return', 'N')","bad count","unknown"])

    def test_streams_and_review(self):
        self.assertEqual(run(demo('streams')[0]+'''
try:
    with copy.open("xb") as target:
        target.write(b"changed")
except FileExistsError:
    pass
else:
    raise AssertionError()
assert copy.read_bytes()==bytes([65,7,255])
assert original.read_bytes()==bytes([65,0,255])
''').splitlines(),['3','[65, 0, 255] [65, 7, 255]',"['base.bin', 'next.bin']"])
        self.assertEqual(run(demo('review')[0]+'''
try:
    tag({})
except KeyError as exc:
    assert exc.args==("tag",)
else:
    raise AssertionError()
assert tag({"tag":" "})==""
'''),'')
        self.assertEqual(run(self.keys[4]),'')
