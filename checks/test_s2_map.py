"""PCAP-31-04 blueprint 1.5 crosswalk and independent synthetic traces."""
import re
import tempfile
from pathlib import Path
from unittest import TestCase

from tools import drills, release
from checks.test_pcap import FORMS, OBJECTIVES
from checks.private_material import needs_private_material

COUNTS = [7,7,5,5,4,5,5,4,5,4,3,5,3,5,6,5,5,4,6,4,4,5,5,3,5,4,4,5,4,4,4,4,5,5,5,5,5,5,6,6,5,6]
WORKSHOPS = [1,1,1,1,1,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,4,4,5,4,6,6,6,7,7,7,8,8,8,8,8,8]
SHEET = "lessons/stage_02/verification.md"
GUIDE = "instructor/keys/s2_verification.md"


@needs_private_material
class AssociateChecks(TestCase):
    def test_crosswalk(self):
        self.assertIn(SHEET, release.PUBLIC)
        self.assertIn(GUIDE, release.PRIVATE)
        self.assertNotIn(GUIDE, release.PUBLIC)
        page = (drills.ROOT/SHEET).read_text()
        key = (drills.ROOT/GUIDE).read_text()
        bank = drills.read(2)
        self.assertEqual([q['objective'] for q in bank],list(OBJECTIVES))
        self.assertEqual(len(COUNTS),42)
        self.assertEqual(sum(COUNTS),201)
        self.assertEqual(len(WORKSHOPS),42)
        self.assertEqual(len(set(OBJECTIVES)),42)
        self.assertEqual(page.count('### V2-'),42)
        self.assertEqual(key.count('### V2-'),42)
        self.assertEqual(len(FORMS),3)
        for i,(obj,count,w) in enumerate(zip(OBJECTIVES,COUNTS,WORKSHOPS),1):
            start=f'### V2-{i:02} · {obj} · '
            check = page.split(start)[1].split('\n##')[0]
            feedback = key.split(start)[1].split('\n##')[0]
            self.assertEqual(check.splitlines()[0],feedback.splitlines()[0])
            self.assertIn(f'Subpoints 1–{count}',check)
            self.assertIn(f'Subpoints 1–{count}',feedback)
            self.assertGreater(len(check.split('**Try it.** ')[1]),100)
            self.assertGreater(len(feedback.split('\n\n')[2]),125)
            self.assertNotIn(feedback.split('\n\n')[2],page)
            path=drills.teaching(f'W{w}',2)
            self.assertIn(f'[W{w}]({path})',check)
            self.assertTrue((drills.ROOT/SHEET).with_name(path).is_file())
            uid=bank[i-1]['id']
            self.assertIn(f'[{uid}](drills.html#{uid})',check)
            self.assertIn(f'id="{uid}"',drills.render(2))
            self.assertIn(f'Timed item {i:02}',check)
            for form in FORMS:
                raw=(drills.ROOT/f'instructor/keys/{form}.md').read_text()
                item=raw.split(f'### {form}-{i:02} · ')[1].split('###')[0]
                self.assertIn(f'Objective {obj} ·',item)

    def test_unicode(self):
        self.assertEqual(len("Aé".encode()),3)
        self.assertEqual(ord("é"),233)
        def flags(s,methods):
            return ''.join('T' if getattr(s,'is'+m)() else 'F' for m in methods.split())
        self.assertEqual([flags(s,'decimal digit numeric') for s in '5²½'],['TTT','FTT','FFT'])
        self.assertEqual([flags(s,'alpha alnum space lower upper') for s in ('A3','a',' ')],
                         ['FTFFT','TTFTF','FFTFF'])
        s='AB-AB-A'
        self.assertEqual([f('AB',1,5) for f in (s.index,s.find,s.rindex,s.rfind)],[3]*4)
        self.assertEqual(sorted(s),list('--AAABB'))

    def test_lookup(self):
        class Root:
            def route(self):
                return 'R'
        class East(Root):
            def route(self):
                return 'E'+super().route()
        class West(Root):
            def route(self):
                return 'W'+super().route()
        class Desk(East,West):
            pass
        class Other(West,East):
            pass
        self.assertEqual(Desk().route(),'EWR')
        self.assertEqual(Other().route(),'WER')
        self.assertEqual(Desk.__mro__,(Desk,East,West,Root,object))
        self.assertTrue(issubclass(UnicodeDecodeError,ValueError))
        self.assertFalse(issubclass(KeyboardInterrupt,Exception))
        self.assertEqual(KeyError('R7').args,('R7',))

    def test_data(self):
        rows=[[1,0],[2,3]]
        self.assertEqual([*rows[0],*rows[1]],[1,0,2,3])
        self.assertEqual([x for row in rows for x in row if x>0],[1,2,3])
        evens=filter(lambda n:n%2==0,map(int,'145'))
        self.assertEqual((list(evens),list(evens)),([4],[]))
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/'labels.txt'
            p.write_text('AB\nCD\nEF',encoding='utf-8')
            with p.open(encoding='utf-8') as f:
                self.assertEqual((f.read(1),f.readline(),f.readlines()),('A','B\n',['CD\n','EF']))
            buf=bytearray(p.read_bytes())
            buf[0]=ord('Z')
            q=p.with_suffix('.bin')
            with q.open('xb') as f:
                f.write(buf)
            self.assertEqual(q.read_bytes(),b'Z'+p.read_bytes()[1:])
            self.assertEqual(sorted(x.name for x in p.parent.iterdir()),['labels.bin','labels.txt'])
