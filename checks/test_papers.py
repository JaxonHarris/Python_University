"""Check timed papers against stable IDs and reviewed private keys."""
from hashlib import sha256
import re
from unittest import TestCase

from tools.exam_page import PAPERS, ROOT, read, render
from tools.release import PUBLIC, PRIVATE
from checks.test_packs import reviewed, run
from checks.private_material import needs_private_material


@needs_private_material
class TimedPapers(TestCase):
    def test_paper_contract(self):
        seen=set()
        for paper, page in PAPERS.items():
            data=read(paper)
            key=f'instructor/keys/{paper}.md'
            self.assertIn(key,PRIVATE)
            self.assertNotIn(key,PUBLIC)
            self.assertIn(page,PUBLIC)
            self.assertNotIn(f'lessons/src/{paper}.json',PUBLIC)
            html=(ROOT/page).read_text()
            self.assertEqual(html,render(paper))
            self.assertNotIn('@@',html)
            ids=[q['id'] for q in data['questions']]
            self.assertFalse(seen.intersection(ids))
            seen.update(ids)
            self.assertEqual(re.findall(r'<article id="([^"]+)">',html),ids)
            self.assertEqual(re.findall(r'^### (\S+) ·', (ROOT/key).read_text(), re.M),ids)
            self.assertEqual(html.count('<textarea '),len(ids))
            self.assertNotIn('instructor/',html)

    def test_foundation_midterm(self):
        reviewed(ROOT/'lessons/src/S1-M1.json','0b1e01626b3eed90d7300b6f085730a37597d623ca61e72685996ea088e7c877')
        key = ROOT/'instructor/keys/S1-M1.md'
        reviewed(key,'881a3867864142b51cd0183afaf56726a47d7058dbbac2e521545190e3a9f7ca')
        data = read('S1-M1')
        self.assertEqual(data['minutes'],45)
        codes = ['']+[q['code'] for q in data['questions']]
        self.assertEqual(len(codes),13)
        scores = [sum(map(int,re.findall(r' \(([1-5])\)',block)))
                  for block in key.read_text().split('\n### ')[1:]]
        self.assertEqual(scores,[5]*12)
        for n, expected in [(1,'123\n15'),(4,'4 5'),(5,'38\n100'),(6,'11 9'),(8,'True')]:
            self.assertEqual(run(codes[n]),expected)
        self.assertEqual(run('print("Mira\'s garden")\nprint("Bed", 4)'),codes[2])
        self.assertEqual(run(codes[3].replace(' + number',' + str(number)')),'Order 8')
        for group, answer in [(1,'small'),(4,'shared'),(9,'shared')]:
            self.assertEqual(run(f'group={group}\n'+codes[7]),answer)
        self.assertEqual(run('count=0\n'+codes[9]),'empty\nlow')
        self.assertEqual(run('count=5\n'+codes[9]),'ready')
        for s, answer in [('07','8'),('-2','retry'),('7.5','retry')]:
            self.assertEqual(run(f'input=lambda: {s!r}\n'+codes[10]),answer)
        repaired = codes[11].replace('print("retry")','print("retry")\n    text = input()')
        self.assertEqual(run('input=iter(["no","6"]).__next__\n'+repaired),'retry\n6')
        for value in ('','-1','0','1','8','9','a'):
            self.assertEqual(value.isdigit() and 1<=int(value)<=8,value in ('1','8'))

    def test_midterm_traces(self):
        data=read('S2-M1')
        raw=(ROOT/'lessons/src/S2-M1.json').read_bytes()
        self.assertEqual(sha256(raw).hexdigest(),'6961e9811a0ed27b90d8f0a6bebd4cc6f07d79e5e3cc126057b3b64cc301a05b')
        self.assertEqual((len(data['questions']),data['minutes']),(10,45))
        code=[q['code'] for q in data['questions']]
        self.assertEqual(run(code[0]+'''
assert alias is bins["A"] and alias is not bins["B"]
print(bins)
'''),"{'A': [1, 2, 3, 4], 'B': [1, 2, 3]}")
        self.assertEqual(run(code[4]+'\nprint([n*2 for n in counts if n>=0])'),'[20, 0, 4, 4]')
        self.assertEqual(run(code[7]+'\nprint([total(i) for i in range(5)])'),'[0, 1, 3, 6, 10]')
        self.assertEqual(run(code[8]),"['K'] ['K']")
        self.assertEqual(({1,2,3}-{2,3,4})|({2,3,4}-{1,2,3}),{1,4})
        values=[10,20,30,40,50]
        probes=[]
        lo,hi=0,len(values)-1
        while lo<=hi:
            mid=(lo+hi)//2
            probes.append(mid)
            if values[mid]<35:lo=mid+1
            else:hi=mid-1
        self.assertEqual((probes,lo,hi),([2,3],3,2))

    def test_midterm_key(self):
        code=reviewed(ROOT/'instructor/keys/S2-M1.md','ab7af690731715f7380f9011212a65f486610ee8d2d62e18d7d73de1ac68c258')
        self.assertEqual(run('\n'.join(code)+r'''
assert [shelf(s) for s in [" 1 ","24","25","two","0"]]==[1,24,None,None,None]
for index,(text,expected) in enumerate([("3  4\n\n-2 5\n0",[7,3,0]),("",[]),(" \n\t",[])]):
    path=str(index)+".txt"
    with open(path,"x",encoding="utf-8") as f:
        f.write(text)
    assert line_totals(path)==expected
queue=[("Z",4),("C",1),("A",4),("B",7)]
original=queue.copy()
assert ordered(queue)==[("B",7),("Z",4),("A",4),("C",1)] and queue==original
a,b=Cart(),Cart()
a.add("K")
assert a.history==["K"] and b.history==[]
assert average(0,3)==0.0 and average(3,0) is None and average(1,2)==0.5
'''),'')

    def test_professional_midterm(self):
        import os
        import sys
        from subprocess import run as launch
        from tempfile import TemporaryDirectory
        exe = sys.executable if sys.version_info >= (3,11) else os.environ.get("COURSE_PY311")
        if not exe:
            self.skipTest("Set COURSE_PY311 for the professional midterm")
        exam = read("S3-M1")
        for filename, signature in [
            ("lessons/src/S3-M1.json","aa5d20dee86453f0e79c2465141d0280e301c97e736bb83b428fee23293b7c07"),
            ("instructor/keys/S3-M1.md","2bcd3bf7c73424059cf865232759069f3ad1481825f5640d018cd6313bc39c2c")
        ]:
            self.assertEqual(sha256((ROOT/filename).read_bytes()).hexdigest(),signature)
        self.assertEqual((len(exam["questions"]),exam["minutes"]),(12,45))
        snippets = [q["code"] for q in exam["questions"]]
        expected = ["['map', 'ink'] ['pen']\nTrue","list ['B', 'C']","Rare AB","","4 desk","start East\neast 2\nend East","2 3 1 4","label XYAB","None","ValueError True\nrow 3 True","['a', 'c']\nshelf 1","[('07', ''), ('12', 'A'), ('03', '')]\nNone"]

        def verify(code, output):
            with TemporaryDirectory(dir=ROOT) as folder:
                result = launch([exe, "-I", "-B", "-S", "-c",code], cwd=folder,
                                capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode,0,result.stderr)
                self.assertEqual(result.stdout.rstrip(),output)

        for index,(code, output) in enumerate(zip(snippets,expected),1):
            with self.subTest(item=index):
                verify(code,output)
        verify(snippets[1].replace("return self[1:]","return type(self)(self[1:])")+
               "\nclass Sub(Queue): pass\nassert type(Sub().tail()) is Sub","Queue ['B', 'C']")
        verify(snippets[2].replace("cls(cls.clean(text))","Code(text.strip())"),"Code ab")
        verify(snippets[3]+"""
try:
    Draft()
except TypeError:
    print(Final().read('AB'))
""","ab")
        verify(snippets[4]+"\ndel b.note\nprint(b.note)","4 desk\nshelf")
        verify(snippets[6].split("print(a(")[0].replace("nonlocal n","pass")+
               "\ntry: a()\nexcept UnboundLocalError: print('local')","local")
        verify(snippets[8].replace("        fn(","        return fn("),"5")
        verify(snippets[9].replace("from source","from None"),"NoneType False\nrow 3 True")
        verify(snippets[11]+r"""
assert p.fullmatch("BK-09") and not p.fullmatch("BK-09\n")
""",expected[11])

    def test_stage_four_midterm(self):
        import os
        import subprocess
        import sys
        from tempfile import TemporaryDirectory

        for path, digest in [
            ("lessons/src/S4-M1.json", "f193775accc0f1b6be8f6b734c417816bb7e934c0bc453b4aac35e8e20748645"),
            ("instructor/keys/S4-M1.md", "c11f8b8eb72469f9cc8c0de54c5d5314046c7845016bb725fe5bc70b25d63b01"),
        ]:
            self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        exam = read("S4-M1")
        self.assertEqual((exam["minutes"], len(exam["questions"])), (45, 12))
        code = [item["code"] for item in exam["questions"]]
        self.assertEqual(len(exam["questions"][4]["options"]), 4)
        exe = sys.executable if sys.version_info >= (3,12) else os.environ.get("COURSE_PY312")
        if not exe:
            self.skipTest("Set COURSE_PY312 to Python 3.12")
        with TemporaryDirectory(dir=ROOT) as folder:
            def check(source, expected):
                result = subprocess.run([exe, "-I", "-S", "-B", "-c", source], cwd=folder,
                                        text=True, capture_output=True, timeout=5)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.rstrip(), expected)

            for index, expected in {
                1: "A ['B', 'C']\n[] ['A', 'B', 'C']", 2: "['MAP', 'PEN'] []", 3: "8",
                7: "True", 10: "007\nFalse True", 11: "False 0\n6 7 1", 12: "True False"
            }.items():
                with self.subTest(item=index):
                    check(code[index - 1], expected)
            check(code[1].replace("snapshot = seen", "snapshot = seen.copy()"), "['MAP'] []")
            check(code[2].replace('raise ValueError("missing destination")',
                                  'try:\n            raise ValueError()\n        except ValueError:\n            pass'), "6")
            check(code[6].replace('dict.fromkeys(("A", "B"), [])', '{k: [] for k in ("A", "B")}'), "False")
            check(code[9].replace("    pass", "    __slots__ = ()").replace('x.note = "desk"', ''),
                  "007\nFalse False")
            check("import tomllib\np = tomllib.loads(" + repr(code[4]) + ")\n"
                  "print(p['build-system']['build-backend'], p['project']['dependencies'])",
                  "hatchling.build ['layout>=2']")

    def test_stage_four_internal(self):
        import os
        import subprocess
        import sys
        from tempfile import TemporaryDirectory

        for path, digest in [
            ("lessons/src/S4-F1.json", "57d4904b2c29e7153bc745e6f19e820940e246782278b64886cd5c09cff1bfb8"),
            ("instructor/keys/S4-F1.md", "4e2a7d7e1adecec6d22dd0cef101c3bcbe1baad87bd43fa4bc9db469fccf8efe"),
        ]:
            self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        exam = read("S4-F1")
        self.assertEqual((exam["minutes"], len(exam["questions"])), (90, 16))
        code = [item["code"] for item in exam["questions"]]
        self.assertFalse(any("options" in q for q in exam["questions"]))
        exe = sys.executable if sys.version_info >= (3,12) else os.environ.get("COURSE_PY312")
        if not exe:
            self.skipTest("Set COURSE_PY312 to Python 3.12")
        with TemporaryDirectory(dir=ROOT) as folder:
            def check(source, expected):
                result = subprocess.run([exe, "-I", "-S", "-B", "-c", source], cwd=folder,
                                        text=True, capture_output=True, timeout=5)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.rstrip(), expected)

            for index, expected in {
                3: "TypeError at desk", 5: "b'A' ['note']", 6: "False\n18 1",
                7: "True\nExits", 9: "4 [7]", 10: "1 5 2"
            }.items():
                with self.subTest(item=index):
                    check(code[index - 1], expected)
            check("import tomllib\np = tomllib.loads(" + repr(code[1]) + ")\n"
                  "print(p['project']['dependencies'])", "['tide>=2,<3']")
            check(code[8].replace("for value in selected(batch):\n            yield value",
                                  "yield from selected(batch)"), "4 [7]")
        self.assertEqual((800-500,800/200),(300,4))
        self.assertEqual((96-64)*250000,8000000)
        self.assertEqual((4000000/500-4000)/32000,0.125)
        starts = []
        for i in range(4):
            starts.append(max(starts[-1]+0.2 if starts else 0, starts[-2]+0.7 if i>=2 else 0))
        self.assertEqual([round(n,1) for n in starts],[0,0.2,0.7,0.9])

    def test_stage_five_papers(self):
        from fractions import Fraction
        import os
        import sys
        exe = sys.executable if sys.version_info >= (3,12) else os.environ.get("COURSE_PY312")
        if not exe:
            self.skipTest("Set COURSE_PY312 for the cumulative papers")
        pins = {'lessons/src/S5-M1.json': 'c3d8cd89980992f879dad27aaf62c90c440895628b49447edf5f1eb6e3b3ea93', 'instructor/keys/S5-M1.md': 'c3b8d060727a570ba66172bff3e5b03539b77ced2045f5c7f4713a7aba3490a2', 'lessons/src/S5-F1.json': 'd7ecc0603da17c63d027740c45c4ff5d6b0d54038d4de5fb5f9cc4ff701fb596', 'instructor/keys/S5-F1.md': '47c7ac874a630cd55a977618fed68c94c169426893243dada5d63612476f5bab'}
        for path, digest in pins.items():
            self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(),digest)
        for paper, minutes, count in [("S5-M1",45,12),("S5-F1",90,16)]:
            exam = read(paper)
            self.assertEqual((exam["minutes"],len(exam["questions"])),(minutes,count))
            key = ROOT/f"instructor/keys/{paper}.md"
            sections = key.read_text().split("\n### ")[1:]
            self.assertEqual(len(sections), count)
            for section, q in zip(sections, exam["questions"]):
                self.assertTrue(section.startswith(q["id"]+" · "+q["title"]+"\n"))
                self.assertEqual(sum(map(int,re.findall(r" \(([1-5])\)",section))),5)
            code = {i:q["code"] for i,q in enumerate(exam["questions"],1)}
            answers = reviewed(key, pins[str(key.relative_to(ROOT))])
            if paper == "S5-M1":
                expected = {1:"[3, 5]\n[7]",3:"unknown\n0",5:"['A', 'B'] ['D']",
                            10:"['start', 'timeout']",12:"['visits']\n['token']"}
                self.assertEqual(run(answers[0]+"""
assert free(dict(v=1,free=0)) == 0
assert free(dict(v=2,total=4,held=1)) == 3
for row in [{},dict(v=True,free=0),dict(v=2,total=1,held=2),dict(v=1,free=False)]:
    try: free(row)
    except ValueError: continue
    raise AssertionError
""",exe),"")
                self.assertEqual([sorted([8]*38+[400]*2)[37],sorted([7]*37+[300]*3)[37]],[8,300])
                self.assertEqual([600//200-b for b in range(2,5)],[1,0,-1])
                self.assertEqual(200-130-25,45)
            else:
                expected = {2:"[7, 8]\n0",3:"(0,)",4:"",5:"['A', 'B', 'C', 'B']",12:""}
                self.assertEqual(run(answers[0]+"""
print(utc_event("2027-07-16T23:30:00-05:00").isoformat())
try: utc_event("2027-01-01")
except ValueError: print("rejected")
""",exe),"2027-07-17T04:30:00+00:00\nrejected")
                self.assertEqual(run("import unittest\nfrom unittest.mock import Mock\n"+code[4]+"\n"+answers[1]+"\nunittest.main()",exe),"")
                self.assertEqual(run(answers[2]+"""
assert export(dict(room='East',visits=0,note='x')) == dict(room='East',visits=0)
for row in [{},dict(room='West',visits=False),dict(room='Bay',visits=1)]:
    try: export(row)
    except ValueError: continue
    raise AssertionError
""",exe),"")
                self.assertEqual(run(code[5]+"\nprint(notice.cache_info()[:2])",exe),expected[5]+"\n(1, 4)")
                self.assertEqual(run(code[12]+"\nprint([pairs.count(p) for p in [('H','H'),('L','H'),('H','L'),('L','L')]])",exe),"[2, 1, 1, 2]")
                self.assertEqual([Fraction(a+b,100) for a,b in [(9,5),(3,35)]],[Fraction(14,100),Fraction(38,100)])
                self.assertEqual((3*100*4,210+3*100*3,120-20-16*5,120-20-24*5),(1200,1110,20,-20))
            self.assertEqual({i for i,s in code.items() if s},set(expected))
            for number, output in expected.items():
                self.assertEqual(run(code[number],exe),output)
