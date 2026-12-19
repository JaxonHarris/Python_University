"""PCAP practice checks. Never execute an answer submitted by a learner."""
from hashlib import sha256
import os
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from tools.exam_page import PAPERS, ROOT, read
from checks.private_material import needs_private_material

OBJECTIVES = "1.1.1 1.1.2 1.2.1 1.2.2 1.3.1 2.1.1 2.1.2 2.1.3 2.1.4 2.2.1 3.1.1 3.2.1 3.2.2 3.2.3 4.1.1 4.1.2 4.2.1 4.2.2 4.3.1 4.4.1 4.4.2 4.5.1 4.5.2 4.5.3 4.6.1 4.6.2 5.1.1 5.1.2 5.2.1 5.2.2 5.3.1 5.3.2 5.3.3 5.4.1 5.4.2 5.4.3 6.1.1 6.1.2 6.2.1 6.2.2 6.3.1 6.3.2".split()
FORMS = {
    'PCAP-C': ('c870e7578e5160ec06759380a4f71b28e0f7ae1814efeaa43dce6ccb20fdf1ab',
               'D AD B C A D B BC A C D B AC D B A C D B A CD C B CD A B D A C B D A C B D AC C D A BC D A'),
    'PCAP-B': ('9dcbb9d8757ae173f8cb2b67782aa4d823451d66eb23735f41d5f144d3b4c3e6',
               'B AC D B C A D B C AD B A D C C BD A D B C A D C B A D B C A D B C A CD B C D A B AC D B'),
    'PCAP-A': ('4e5c9c6b8b11111fe1ca2ddde30416ee2ca3ccbcd47dd26d0263cfe9e34b256d',
               'C AD B D A C B BD D A C B D A C B A D B C D A C BD A C B D A C B D A CD B A D C B AD C B'),
}


def checked(form):
    raw=(ROOT/'lessons/src'/f'{form}.json').read_bytes()
    if sha256(raw).hexdigest()!=FORMS[form][0]:
        raise ValueError('Review updated question text and code before running')
    return read(form)['questions']


@needs_private_material
class AssociateTests(TestCase):
    def test_section_coverage(self):
        self.assertEqual(set(FORMS),{p for p in PAPERS if p.startswith('PCAP-')})
        seen=set()
        for form,(_,expected) in FORMS.items():
            qs=checked(form)
            self.assertEqual((len(qs), read(form)['minutes']), (42,65))
            key=(ROOT/f'instructor/keys/{form}.md').read_text()
            rows=re.findall(r'^\*\*([A-D]+)\*\* · Objective ([0-9.]+) · (.+)$',key,re.M)
            self.assertEqual([row[1] for row in rows],OBJECTIVES)
            self.assertEqual([row[0] for row in rows],expected.split())
            self.assertEqual([sum(obj.startswith(str(i)+'.') for obj in OBJECTIVES) for i in range(1,7)],
                             [5,5,4,12,10,6])
            for q,(answer,obj,reason) in zip(qs,rows):
                self.assertEqual(len(set(q['options'])),4)
                self.assertEqual(len(answer),2 if 'Select TWO' in q['prompt'] else 1)
                self.assertEqual(answer,''.join(sorted(set(answer))))
                self.assertGreater(len(reason),25)
                stamp=(q['prompt'],q['code'],tuple(sorted(q['options'])))
                self.assertNotIn(stamp,seen)
                seen.add(stamp)

    def test_a(self):
        questions=checked('PCAP-A')
        extras={
            1:'print(down(3.9))',
            18:'print(list(vars(Bin())))',
            24:'print(type(a) is Item,isinstance(a,Item),a is c,a is b)',
            38:'print(label({}))',
            42:'print(display(0),display(None))',
        }
        outputs={1:'3',6:'7 2',7:'EF',9:'ValueError',10:'bin 4 True',11:'4 5 233',
            12:'False True',13:'False True False',16:'C B',17:'1 0 1',18:"['_Bin__limit']",
            19:'8',20:'True False',21:"['Book']",22:'M!',23:'ABR',24:'False True False True',
            27:'[6, 8]',28:'[(1, 1), (2, 0)]',29:'wait',30:'2\nend',32:'[102, 120] []',
            33:'6 15',35:'66 AC',42:'missing missing'}
        errors={14:'ValueError',25:'TypeError',38:'KeyError'}
        self.assertEqual({i for i,q in enumerate(questions,1) if q['code']},set(outputs)|set(errors)|{3})
        with TemporaryDirectory(dir=ROOT) as folder:
            for i in sorted(set(outputs)|set(errors)|{3}):
                src=questions[i-1]['code']+'\n'+extras.get(i,'')
                if i==3:
                    from pathlib import Path
                    (Path(folder)/'shelf.py').write_text(src)
                    src='import sys; sys.path.insert(0,"."); import shelf; import shelf'
                    outputs[i]='load'
                exe=sys.executable
                if i==29 and sys.version_info < (3,10):
                    with self.assertRaises(SyntaxError):
                        compile(src,'match','exec')
                    if not os.getenv('COURSE_PY310'):
                        with self.subTest(item=i):
                            self.skipTest('Set COURSE_PY310 for match')
                        continue
                    exe=os.environ['COURSE_PY310']
                result=subprocess.run([exe,'-I','-B','-S','-c',src],cwd=folder,timeout=4,
                                      capture_output=True,text=True)
                self.assertEqual(result.stdout.strip(),outputs.get(i,''),i)
                if i in errors:
                    self.assertNotEqual(result.returncode,0)
                    self.assertIn(errors[i]+':',result.stderr.splitlines()[-1])
                else:
                    self.assertEqual(result.returncode,0,(i,result.stderr))

    def test_b(self):
        from pathlib import Path
        qs=checked('PCAP-B')
        expected={1:'3 7',2:'True True',3:'__main__ gallery',6:'KeyError room',7:'stamp\nticket',
                  8:'io',9:'ValueError',10:'True False True False',11:'UnicodeDecodeError',
                  12:"['B', 'Ba', 'a', 'b']",13:"[False, False, False, True]",14:'2 3',
                  16:'3 3',17:'2 2',18:'shared False',19:'9',20:'None Y',21:'exhibits',
                  22:'8',23:'B True',24:'east',25:'TypeError',27:"{'A': 7}",
                  28:'[[2, 3], [], [4]]',29:'K',30:'1',31:"['Ink', 'Map', 'Art', 'Clay']",
                  32:'3 [6]',33:'6 6',35:"b'BC'",38:'123\n15'}
        self.assertEqual({i for i,q in enumerate(qs,1) if q['code']},set(expected))
        with TemporaryDirectory(dir=ROOT) as d:
            base=Path(d)
            (base/'cards.bin').write_bytes(b'ABCD')
            for n,want in expected.items():
                src=qs[n-1]['code']
                extra={
                    2:'print("sqrt" in names, "__name__" in names)',
                    10:'print(issubclass(ClosedRoom,ClosedRoom),issubclass(ClosedRoom,UnknownRoom),issubclass(ClosedRoom,MuseumError),issubclass(ClosedRoom,RuntimeError))',
                    16:'print(c.visits, c.read())',
                    19:'print(Meter.add(m, 5))',
                    38:'print(int(left)+int(right))'}
                if n==3:
                    (base/'gallery').mkdir()
                    (base/'gallery/__init__.py').touch()
                    (base/'gallery/show.py').write_text(src)
                if n==9:
                    src=src.replace('    pass','    print(type(error.__cause__).__name__)')
                if n==13:
                    src='print(['+src+' for tag in ["West","W-2","","W2"]])'
                if n==21:
                    (base/'exhibits.py').write_text(src)
                    src='import sys; sys.path.insert(0,"."); from exhibits import Frame as Border; print(Border.__module__)'
                if n==22:
                    src=src.replace('# insert here','super().__init__(seats)')
                if n==24:
                    src='class Label:\n    def caption(self): return "east"\nitems=[Label()]\n'+src
                exe=sys.executable
                if n==29 and sys.version_info<(3,10):
                    if not os.getenv('COURSE_PY310'):
                        with self.subTest(item=n):
                            self.skipTest('Set COURSE_PY310 for match')
                        continue
                    exe=os.environ['COURSE_PY310']
                cmd=['-E','-s','-B','-S','-m','gallery.show'] if n==3 else ['-I','-B','-S','-c',src+'\n'+extra.get(n,'')]
                result=subprocess.run([exe,*cmd],cwd=d,timeout=5,capture_output=True,text=True)
                if n in (11,25):
                    self.assertNotEqual(result.returncode,0)
                    self.assertIn(want+':',result.stderr.splitlines()[-1])
                    self.assertEqual(result.stdout,'')
                else:
                    self.assertEqual(result.returncode,0,(n,result.stderr))
                    self.assertEqual(result.stdout.strip(),want,n)
            with (base/'cards.bin').open('r+',encoding='ascii') as stream:
                self.assertTrue(stream.readable() and stream.writable())
                self.assertEqual(stream.tell(),0)
                self.assertEqual(stream.read(),'ABCD')
            self.assertEqual((base/'cards.bin').read_bytes(),b'ABCD')

    def test_distinct_scenarios(self):
        code_seen=set()
        stem_seen=set()
        for form in FORMS:
            for item in checked(form):
                code=' '.join(item['code'].split())
                if code:
                    self.assertNotIn(code,code_seen,item['id'])
                    code_seen.add(code)
                else:
                    stem=' '.join(item['prompt'].lower().split())
                    self.assertNotIn(stem,stem_seen,item['id'])
                    stem_seen.add(stem)

    def test_c(self):
        from pathlib import Path
        qs=checked('PCAP-C')
        outputs={1:'2 4 False',3:'True 6',6:'dry 1 dry',7:'clean\nouter',9:'stop\nend',
                 10:'tray B4 B4',11:'B 32',12:'ad en',14:'True 6',15:'1\n3',16:'2 5',
                 17:'4 5',18:'1 2',19:'10',20:'8 False',21:'False False True True',22:'9',
                 23:'B',24:'False False True True',25:"['base', 'end']",26:"('East', 3, True)",
                 27:'[0, 1, 2]',28:'[[1, 3, 5], [2, 4, 6]]',29:'3',30:"['inner', 'outer']",
                 31:'5 3',32:'[6, 20]',33:'1 2 1',35:r"['\n', 'A', '']",36:'map.txt north',38:'A\nB\nC'}
        self.assertEqual({i for i,q in enumerate(qs,1) if q['code']},set(outputs))
        self.assertEqual([x.isspace() for x in ['\t\n','','\u00a0',' 0 ']],[True,False,True,False])
        self.assertTrue(issubclass(ZeroDivisionError,ArithmeticError))
        self.assertTrue(issubclass(OverflowError,ArithmeticError))
        with TemporaryDirectory(dir=ROOT) as d:
            base=Path(d)
            (base/'rows.txt').write_text('\nA',encoding='utf-8')
            (base/'seeds.py').write_text(qs[0]['code'])
            (base/'unlisted.py').write_text('fern=2\n_rose=4')
            prefix='import sys; sys.path.insert(0, "."); '
            pkg=base/'garden'
            (pkg/'plants').mkdir(parents=True)
            for part,letter in [('__init__.py','G'),('plants/__init__.py','P'),('plants/rose.py','R')]:
                (pkg/part).write_text(f'print("{letter}")')
            def execute(exe,src):
                return subprocess.run([exe,'-I','-B','-S','-c',src],cwd=d,timeout=5,
                                      capture_output=True,text=True,check=True).stdout.strip()
            self.assertEqual(execute(sys.executable,prefix+'import garden.plants'),'G\nP')
            self.assertEqual(execute(sys.executable,prefix+'from unlisted import *; print(fern,"_rose" in globals())'),'2 False')
            self.assertEqual(execute(sys.executable,'class Seed: zone=3\ns=Seed()\ns.zone=4\ndel s.zone\nprint(s.zone)'),'3')
            extras={19:'print(Counter().double(4))',
                    21:"print('number' in Tag.__dict__, 'color' in t.__dict__, t.__class__.__name__=='Tag', 'color' in Tag.__dict__)",
                    24:"print(issubclass(Plant,Fern),issubclass(Fern,Moss),issubclass(Fern,Plant),issubclass(Plant,Plant))",
                    26:"print(Bed('East',cover=True).info)",36:'print(p.name,p.parent.name)'}
            for i,expected in outputs.items():
                src=qs[i-1]['code']
                if i==1:
                    src=prefix+'from seeds import *; print(fern,_rose,"palm" in globals())'
                if i==3:
                    module,caller=src.split('# caller.py')
                    (base/'garden_stock.py').write_text(module)
                    src=prefix+caller.lstrip()
                if i==19:
                    src=src.replace('2 * ...','2 * self.more(n)')
                if i==38:
                    src=src.replace('range(len(tags) - 1)','range(len(tags))')
                exe=sys.executable
                if i==29 and sys.version_info<(3,10):
                    if not os.getenv('COURSE_PY310'):
                        with self.subTest(item=i):
                            self.skipTest('Set COURSE_PY310 for match')
                        continue
                    exe=os.environ['COURSE_PY310']
                self.assertEqual(execute(exe,src+'\n'+extras.get(i,'')),expected,i)
            path=base/'log.txt'
            for value in ['a','b']:
                with path.open('a') as f:
                    f.write(value)
            self.assertEqual(path.read_text(),'ab')
