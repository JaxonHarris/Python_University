"""Cross-check drill prompts, instructor feedback, lesson references and mock forms."""
import re
from unittest import TestCase
from tools import drills, release
from tools.exam_page import read
from checks.test_pcap import OBJECTIVES, FORMS
from checks.private_material import needs_private_material

ROOT=drills.ROOT


@needs_private_material
class DrillTests(TestCase):
    def test_coverage(self):
        data=drills.read()
        self.assertEqual([row['objective'] for row in data],OBJECTIVES)
        self.assertEqual(len(data),42)
        self.assertEqual(len({q[k] for q in data for k in ('a','b')}),84)
        for q in data:
            path=(ROOT/'lessons/stage_02'/drills.teaching(q['ref'])).resolve()
            self.assertIn(path.relative_to(ROOT).as_posix(),release.PUBLIC)
            self.assertTrue(path.is_file())
            self.assertGreater(min(len(q['a']),len(q['b'])),45)
        self.assertEqual(set(FORMS),{'PCAP-A','PCAP-B','PCAP-C'})
        for paper in FORMS:
            questions=read(paper)['questions']
            key=(ROOT/f'instructor/keys/{paper}.md').read_text()
            mapped=re.findall(r'^### (PCAP-\w-\d+) · [^\n]+\n\n\*\*[A-D]+\*\* · Objective ([0-9.]+)',key,re.M)
            expected=[(paper+'-'+q['id'][-2:],q['objective']) for q in data]
            self.assertEqual(mapped,expected)
            self.assertEqual([item['id'] for item in questions],[uid for uid,obj in expected])

    def test_solutions_and_release(self):
        guide='instructor/keys/drills_02.md'
        output='lessons/stage_02/drills.html'
        page=(ROOT/output).read_text()
        key=(ROOT/guide).read_text()
        self.assertEqual(page,drills.render())
        self.assertIn(output,release.PUBLIC)
        self.assertIn(guide,release.PRIVATE)
        self.assertNotIn(guide,release.PUBLIC)
        self.assertEqual(re.findall(r'^## (D2-\d+) · ([0-9.]+) · (.+)$',key,re.M),
                         [(q['id'],q['objective'],q['title']) for q in drills.read()])
        ids=[q['id']+k for q in drills.read() for k in ('a','b')]
        self.assertEqual(re.findall(r'<section class="[ab]" id="([^"]+)">',page),ids)
        rows=re.findall(r'^\*\*(D2-\d+[ab])\*\* (.+)$',key,re.M)
        self.assertEqual([uid for uid,_ in rows],ids)
        for uid,answer in rows:
            self.assertGreater(len(answer),35)
            self.assertNotIn(drills.inline(answer),page)

    def test_edge_checks(self):
        self.assertEqual(ValueError().args,())
        self.assertEqual(ord('Ω'),937)
        self.assertEqual([len(v.encode('utf8')) for v in ('AB','é')],[2,2])
        self.assertTrue('é7'.isalnum() and not 'é7'.isascii())
        self.assertTrue('A2'.isupper() and not '2027'.isupper())
        self.assertEqual(sorted(['b','A','a','B'],key=str.lower),['A','a','b','B'])
        self.assertEqual([x for row in [[1,2],[],[3]] for x in row],[1,2,3])
        self.assertEqual({n for n in [10,12,12] if n>10 and n%2==0},{12})
        self.assertEqual(list(map(lambda n:n*n,filter(lambda n:n>0,[-2,0,3]))),[9])
        self.assertEqual([f() for f in [lambda tag=tag:tag for tag in ['A','B']]],['A','B'])
        raw=b'AB'
        copy=bytearray(raw)
        copy[0]=ord('Z')
        self.assertEqual((bytes(copy),raw),(b'ZB',b'AB'))


@needs_private_material
class ProfessionalDrills(TestCase):
    def test_bank(self):
        from checks.test_pcpp1 import OBJECTIVES as mapping, FORMS as papers
        data=drills.read(3)
        self.assertEqual([q['objective'] for q in data],mapping)
        self.assertEqual(len(set(mapping)),33)
        self.assertEqual(len({q[k] for q in data for k in 'ab'}),90)
        target='lessons/stage_03/drills.html'
        guide='instructor/keys/drills_03.md'
        page=(ROOT/target).read_text()
        key=(ROOT/guide).read_text()
        self.assertEqual(page,drills.render(3))
        self.assertNotIn('@@',page)
        self.assertIn(target,release.PUBLIC)
        self.assertIn(guide,release.PRIVATE)
        self.assertNotIn(guide,release.PUBLIC)
        self.assertEqual(re.findall(r'^## (D3-\d+) · ([0-9.]+) · (.+)$',key,re.M),
                         [(q['id'],q['objective'],q['title']) for q in data])
        ids=[q['id']+k for q in data for k in 'ab']
        self.assertEqual(re.findall(r'<section class="[ab]" id="([^"]+)">',page),ids)
        rows=re.findall(r'^\*\*(D3-\d+[ab])\*\* (.+)$',key,re.M)
        self.assertEqual([uid for uid,_ in rows],ids)
        for uid,answer in rows:
            self.assertGreater(len(answer),35)
            self.assertNotIn(drills.inline(answer),page)
        for q in data:
            self.assertGreater(min(len(q[k]) for k in 'ab'),45)
            ref='lessons/stage_03/'+drills.teaching(q['ref'],3)
            self.assertIn(ref,release.PUBLIC)
            self.assertTrue((ROOT/ref).is_file())
        for paper in papers:
            questions=read(paper)['questions']
            key=(ROOT/f'instructor/keys/{paper}.md').read_text()
            mapped=re.findall(r'^### (PCPP1-\w-\d+) · [^\n]+\n\n\*\*[A-D]+\*\* · Objective ([0-9.]+)',key,re.M)
            expected=[(paper+'-'+q['id'][-2:],q['objective']) for q in data]
            self.assertEqual(mapped,expected)
            self.assertEqual([item['id'] for item in questions],[uid for uid,obj in expected])

    def test_professional_examples(self):
        import csv
        import json
        from string import Template
        from copy import deepcopy
        from xml.etree import ElementTree as ET
        class Star:
            def __hash__(self):
                return 7
            def __json__(self):
                return {}
        self.assertEqual(len({Star(),Star()}),2)
        with self.assertRaises(TypeError):
            json.dumps(Star())
        seats=[[]]*2
        back=deepcopy(seats)
        self.assertIs(back[0],back[1])
        self.assertIsNot(back[0],seats[0])
        self.assertEqual([row['zone'] for row in csv.DictReader(['name,zone','Orion,','Orion'])],['',None])
        seen=[]
        json.loads('{"sky":{"id":2}}',object_hook=lambda d:seen.append(d) or d)
        self.assertEqual(seen,[{'id':2},{'sky':{'id':2}}])
        star=ET.fromstring('<sky><star id="v">Vega</star></sky>')[0]
        self.assertEqual((star.get('id'),star.text),('v','Vega'))
        self.assertTrue(re.fullmatch(r'\d','٣'))
        self.assertFalse(re.fullmatch('[0-9]','٣'))
        self.assertEqual(re.findall(r'([A-Z])([0-9])','A1 B2'),[('A','1'),('B','2')])
        self.assertEqual(re.findall('[EW]([0-9]+)','E12 W3'),['12','3'])
        self.assertEqual(format(7,'04d'),'0007')
        with self.assertRaises(ValueError):
            format('7','km')
        self.assertEqual(Template('$name / $zone').safe_substitute(name='Luna'),'Luna / $zone')


@needs_private_material
class SystemsDrills(TestCase):
    def test_bank(self):
        from checks.test_pcpp2 import OBJECTIVES as mapping, FORMS as papers
        data=drills.read(4)
        self.assertEqual([q['objective'] for q in data],mapping)
        self.assertEqual(len(set(mapping)),31)
        self.assertEqual(len({q[k] for q in data for k in 'ab'}),100)
        target='lessons/stage_04/drills.html'
        guide='instructor/keys/drills_04.md'
        page=(ROOT/target).read_text()
        key=(ROOT/guide).read_text()
        self.assertEqual(page,drills.render(4))
        self.assertNotIn('@@',page)
        self.assertIn(target,release.PUBLIC)
        self.assertIn(guide,release.PRIVATE)
        self.assertNotIn(guide,release.PUBLIC)
        self.assertEqual(re.findall(r'^## (D4-\d+) · ([0-9.]+) · (.+)$',key,re.M),
                         [(q['id'],q['objective'],q['title']) for q in data])
        ids=[q['id']+k for q in data for k in 'ab']
        self.assertEqual(re.findall(r'<section class="[ab]" id="([^"]+)">',page),ids)
        rows=re.findall(r'^\*\*(D4-\d+[ab])\*\* (.+)$',key,re.M)
        self.assertEqual([uid for uid,_ in rows],ids)
        for uid,answer in rows:
            self.assertGreater(len(answer),35)
            self.assertNotIn(drills.inline(answer),page)
        for q in data:
            self.assertGreater(min(len(q[k]) for k in 'ab'),45)
            ref='lessons/stage_04/'+drills.teaching(q['ref'],4)
            self.assertIn(ref,release.PUBLIC)
            self.assertTrue((ROOT/ref).is_file())
        for paper in papers:
            questions=read(paper)['questions']
            key=(ROOT/f'instructor/keys/{paper}.md').read_text()
            mapped=re.findall(r'^### (PCPP2-\w-\d+) · [^\n]+\n\n\*\*[A-D]+\*\* · Objective ([0-9.]+)',key,re.M)
            expected=[(paper+'-'+q['id'][-2:],q['objective']) for q in data]
            self.assertEqual(mapped,expected)
            self.assertEqual([item['id'] for item in questions],[uid for uid,obj in expected])

    def test_systems_examples(self):
        from itertools import groupby, accumulate, starmap
        from operator import mul
        from functools import lru_cache
        self.assertEqual(bytes([65,10]).hex(), "410a")
        self.assertEqual(b"6510".hex(), "36353130")
        self.assertEqual(format(42, "04X"), "002A")
        self.assertEqual((2000000-1280000)/20000,36)
        self.assertEqual([len(list(g)) for _,g in groupby("ABBAA")],[1,2,2])
        self.assertEqual(list(accumulate(starmap(mul, [(3,2),(1,5),(2,4)]))),[6,11,19])
        @lru_cache(maxsize=2)
        def lookup(x):
            return x
        for x in "ABACCB":
            lookup(x)
        self.assertEqual(lookup.cache_info()[:2],(2,4))
        self.assertEqual(1 / 0.025,40)
        self.assertEqual(80*3*125,30000)
        self.assertEqual(900/(240-180),15)
        self.assertEqual((2000+0.05*20000)*600,1800000)


@needs_private_material
class CapstonePracticeTests(TestCase):
    def test_stage5(self):
        questions=drills.read(5)
        self.assertEqual(len(questions),100)
        self.assertEqual(len({q[k] for q in questions for k in 'ab'}),200)
        self.assertEqual({q['ref'] for q in questions},{f'L{i:03}' for i in range(91,148)})
        target='lessons/stage_05/drills.html'
        guide='instructor/keys/drills_05.md'
        page=(ROOT/target).read_text()
        key=(ROOT/guide).read_text()
        self.assertEqual(page,drills.render(5))
        self.assertIn(target,release.PUBLIC)
        self.assertIn(guide,release.PRIVATE)
        self.assertNotIn(guide,release.PUBLIC)
        for marker in ('Timed item','@@','pythoninstitute.org','PCAP'):
            self.assertNotIn(marker,page)
        feedback=dict(re.findall(r'^\*\*(D5-\d+[ab])\*\* (.+)$',key,re.M))
        self.assertEqual(len(feedback),200)
        for q in questions:
            number=int(q['ref'][1:])
            section=1+sum(number>end for end in (102,117,123,138))
            self.assertEqual(q['objective'],f'{section}.{number:03}')
            ref=drills.teaching(q['ref'],5)
            path=(ROOT/target).parent/ref
            self.assertTrue(path.is_file())
            self.assertIn(f'href="{ref}"',page)
            for k in 'ab':
                uid=q['id']+k
                self.assertEqual(page.count(f'id="{uid}"'),1)
                self.assertNotIn(drills.inline(feedback[uid]),page)


@needs_private_material
class EntryPracticeTests(TestCase):
    def test_stage1(self):
        from checks.test_pcep import OBJECTIVES, FORMS
        data=drills.read(1)
        self.assertEqual(len(data),50)
        self.assertEqual([q['objective'] for q in data[:35]],OBJECTIVES)
        self.assertEqual(len({q[k] for q in data for k in 'ab'}),100)
        target='lessons/stage_01/drills.html'
        key='instructor/keys/drills_01.md'
        self.assertIn(target,release.PUBLIC)
        self.assertIn(key,release.PRIVATE)
        self.assertNotIn(key,release.PUBLIC)
        feedback=dict(re.findall(r'^\*\*(D1-\d+[ab])\*\* (.+)$',(ROOT/key).read_text(),re.M))
        self.assertEqual(len(feedback),100)
        page=(ROOT/target).read_text()
        self.assertEqual(page,drills.render(1))
        self.assertNotIn('@@',page)
        guide=(ROOT/'lessons/stage_01/garden.md').read_text()
        for q in data:
            uid=q['id']
            obj=q['objective']
            n=OBJECTIVES.index(obj)+1
            ref=drills.teaching(q['ref'],1)
            self.assertIn(f']({ref}) | G{obj} |',guide)
            card=page.split(f'<article id="{uid}"')[1].split('</article>')[0]
            self.assertIn(f'href="{ref}"',card)
            self.assertIn(f'Timed item {n:02} on forms A, B and C',card)
            for k in 'ab':
                self.assertIn(drills.inline(q[k]),card)
                self.assertNotIn(drills.inline(feedback[uid+k]),page)
            for form in FORMS:
                guide_key=(ROOT/f'instructor/keys/{form}.md').read_text()
                block=guide_key.split(f'### {form}-{n:02} · ')[1].split('###')[0]
                self.assertIn(f'Objective {obj} ·',block)
