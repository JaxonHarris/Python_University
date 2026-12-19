"""Cross-check the December 17, 2026 professional blueprint against course artifacts."""
from collections import defaultdict
import re
from unittest import TestCase
from tools import drills, release
from checks.test_pcpp2 import OBJECTIVES, FORMS
from checks.private_material import needs_private_material

# PCPP2-32-202 v2.3 numbered subpoints, in objective order within each section.
COUNTS = ((4,4,4,3), (5,6,3,3), (2,4,5,3), (3,3,4,3),
          (4,4,3), (2,3,2), (4,4,4,4), (2,2,3,2,3))
ROOT = drills.ROOT
GUIDE = "instructor/keys/s4_verification.md"
SHEET = "lessons/stage_04/verification.md"


@needs_private_material
class MapTests(TestCase):
    def test_subpoints(self):
        expected = {f"{s}.{o}": list(range(1,n+1))
                    for s,section in enumerate(COUNTS,1)
                    for o,n in enumerate(section,1)}
        self.assertEqual(sum(map(len,expected.values())),105)
        self.assertEqual(list(expected),list(dict.fromkeys(OBJECTIVES)))
        self.assertIn(SHEET,release.PUBLIC)
        self.assertIn(GUIDE,release.PRIVATE)
        self.assertNotIn(GUIDE,release.PUBLIC)
        sheet = (ROOT/SHEET).read_text()
        reference = []
        for path in (SHEET,GUIDE):
            source = (ROOT/path).read_text()
            blocks = re.split(r"^## (\d\.\d) · [^\n]+$",source,flags=re.M)
            self.assertEqual(blocks[1::2],list(expected))
            seen = defaultdict(list)
            found = []
            for obj,body in zip(blocks[1::2],blocks[2::2]):
                checks = re.findall(r"^\*\*V4-(\d\.\d)-([abc])\*\* · Parts (\d+)–(\d+) · (.+)$",body,re.M)
                self.assertEqual(len(checks),2)
                for index,(tag,letter,first,last,text) in enumerate(checks):
                    self.assertEqual((tag,letter),(obj,"abc"[index]))
                    self.assertGreaterEqual(int(last),int(first))
                    self.assertGreater(len(text),65)
                    seen[obj].extend(range(int(first),int(last)+1))
                    found.append((tag,letter,first,last))
                    if path==GUIDE:
                        self.assertNotIn(text,sheet)
            self.assertEqual(seen,expected)
            self.assertEqual(len(found),62)
            if reference:
                self.assertEqual(reference,found)
            reference=found

    def test_teaching_and_assessment(self):
        sheet=(ROOT/SHEET).read_text()
        bank=(ROOT/"lessons/stage_04/drills.html").read_text()
        links=re.findall(r"^Study \[(W\d+) ([1-5](?:–[1-5])?)\]\((\w+.md)\)(.+?)Timed positions ([0-9, ]+)\.$",sheet,re.M)
        objectives=list(dict.fromkeys(OBJECTIVES))
        self.assertEqual(len(links),len(objectives))
        for obj,(ref,sections,path,extra,items) in zip(objectives,links):
            self.assertEqual(drills.teaching(ref,4),path)
            lesson=(ROOT/"lessons/stage_04"/path).read_text()
            for code in range(ord(sections[0]),ord(sections[-1])+1):
                self.assertIn("## "+chr(code)+" ·",lesson)
            ids=[f"{i:02}" for i,item in enumerate(OBJECTIVES,1) if item==obj]
            self.assertEqual(items.split(", "),ids)
            self.assertEqual(re.findall(r"drills.html#D4-(\d+)",extra),ids)
            for uid in ids:
                self.assertIn(f'id="D4-{uid}"',bank)
                for paper in FORMS:
                    key=(ROOT/f"instructor/keys/{paper}.md").read_text()
                    self.assertRegex(key,rf"### {paper}-{uid} · [^\n]+\n\n\*\*[A-D]+\*\* · Objective {re.escape(obj)} · ")


    def test_weather_examples(self):
        from itertools import groupby
        from functools import reduce
        from operator import add

        data = list(zip("NAAN", (2,4,6,8)))
        runs = [(k, sum(n for _, n in g)) for k,g in groupby(data, key=lambda r:r[0])]
        self.assertEqual(runs, [("N", 2), ("A", 10), ("N", 8)])
        self.assertEqual(reduce(add, (n for _,n in data), 5), 25)
        self.assertEqual((1000/50, (1000-250)/50), (20, 15))
        self.assertEqual(sum(n*n for n in [1,3,4]),26)
        self.assertEqual(500*0.1/1000,0.05)
        self.assertEqual(500*0.8/1000,0.4)
        self.assertEqual((10000+100000*0.05)*400,6000000)
