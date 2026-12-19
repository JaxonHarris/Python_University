"""Cross-check the December 17, 2026 professional blueprint against course artifacts."""
from collections import defaultdict
import re
from unittest import TestCase
from tools import drills, release
from checks.test_pcpp1 import OBJECTIVES, FORMS
from checks.private_material import needs_private_material

# PCPP1-32-102 v1.3 numbered subpoints, in objective order within each section.
COUNTS = ((6,9,6,7,4), (6,6,9,8), (6,7,12,6,9,8), (6,8,8,6),
          (7,11,7,8,5), (6,7,7,10,10), (8,7,10,9))
ROOT = drills.ROOT
GUIDE = "instructor/keys/s3_verification.md"
SHEET = "lessons/stage_03/verification.md"


@needs_private_material
class MapTests(TestCase):
    def test_subpoints(self):
        expected = {f"{s}.{o}": list(range(1,n+1))
                    for s,section in enumerate(COUNTS,1)
                    for o,n in enumerate(section,1)}
        self.assertEqual(sum(map(len,expected.values())),249)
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
                checks = re.findall(r"^\*\*V3-(\d\.\d)-([abc])\*\* · Parts (\d+)–(\d+) · (.+)$",body,re.M)
                self.assertIn(len(checks),(2,3))
                for index,(tag,letter,first,last,text) in enumerate(checks):
                    self.assertEqual((tag,letter),(obj,"abc"[index]))
                    self.assertGreaterEqual(int(last),int(first))
                    self.assertGreater(len(text),65)
                    seen[obj].extend(range(int(first),int(last)+1))
                    found.append((tag,letter,first,last))
                    if path==GUIDE:
                        self.assertNotIn(text,sheet)
            self.assertEqual(seen,expected)
            self.assertEqual(len(found),73)
            if reference:
                self.assertEqual(reference,found)
            reference=found

    def test_teaching_and_assessment(self):
        sheet=(ROOT/SHEET).read_text()
        bank=(ROOT/"lessons/stage_03/drills.html").read_text()
        links=re.findall(r"^Study \[(W\d+) ([A-D](?:–[A-D])?)\]\((\w+.md)\)(.+?)Timed positions ([0-9, ]+)\.$",sheet,re.M)
        objectives=list(dict.fromkeys(OBJECTIVES))
        self.assertEqual(len(links),len(objectives))
        for obj,(ref,sections,path,extra,items) in zip(objectives,links):
            self.assertEqual(drills.teaching(ref,3),path)
            lesson=(ROOT/"lessons/stage_03"/path).read_text()
            for code in range(ord(sections[0]),ord(sections[-1])+1):
                self.assertIn("## "+chr(code)+" ·",lesson)
            ids=[f"{i:02}" for i,item in enumerate(OBJECTIVES,1) if item==obj]
            self.assertEqual(items.split(", "),ids)
            self.assertEqual(re.findall(r"drills.html#D3-(\d+)",extra),ids)
            for uid in ids:
                self.assertIn(f'id="D3-{uid}"',bank)
                for paper in FORMS:
                    key=(ROOT/f"instructor/keys/{paper}.md").read_text()
                    self.assertRegex(key,rf"### {paper}-{uid} · [^\n]+\n\n\*\*[A-D]+\*\* · Objective {re.escape(obj)} · ")

    def test_transfer_cases(self):
        expr=re.compile(r"(?P<kind>BK|CD)-(?P<id>[0-9]{2})")
        text="See BK-07 CD-12"
        self.assertIsNone(expr.match(text))
        self.assertEqual(expr.search(text).group(),"BK-07")
        self.assertEqual(expr.findall(text),[("BK","07"),("CD","12")])
        self.assertEqual([m.span() for m in expr.finditer(text)],[(4,9),(10,15)])
        self.assertEqual(re.split(r"\s+",expr.sub("X",text)),["See","X","X"])
        count,width=6,3
        self.assertEqual(f"{count:0{width}d}","006")
        self.assertEqual(f"{count=}","count=6")
        self.assertEqual(3+17+12,32)
