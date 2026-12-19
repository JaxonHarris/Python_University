"""Checks only authored course content. Never evaluate student files."""
import ast
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit
from tools.course_calendar import ROOT
from tools.packs import PACKS
from checks.private_material import needs_private_material, require


@needs_private_material
class FoundationTests(unittest.TestCase):
    def test_local_navigation(self):
        docs = [ROOT/'START_HERE.md', ROOT/'SYLLABUS.md']
        for folder in ('lesson_000','lesson_001','stage_01',*(f'week_{n:02}' for n in range(1,len(PACKS)+1))):
            directory = ROOT/'lessons'/folder
            docs.extend(directory.glob('*.md'))
            docs.extend(directory.glob('*.html'))
        for p in docs:
            text = p.read_text()
            pattern = r'href="([^"]+)"' if p.suffix=='.html' else r'\]\(([^)]+)\)'
            for link in re.findall(pattern, text):
                url = urlsplit(link)
                if url.scheme or not url.path:
                    continue
                target = (p.parent/url.path).resolve()
                self.assertIn(ROOT, target.parents)
                self.assertNotIn(target.relative_to(ROOT).parts[0], ['submissions','data','instructor','archive'])
                self.assertTrue(target.is_file(), (p.name, link))

    def test_packs(self):
        for i,(hw,_) in enumerate(PACKS,1):
            folder = ROOT/f'lessons/week_{i:02}'
            guide = (folder/'README.md').read_text()
            for file in [f'hw_{hw:03}.py', f'lab_week_{i:02}.py']:
                text = (folder/file).read_text()
                ast.parse(text)
                self.assertIn("TODO",text)
                self.assertIn(f']({file})',guide)
            quiz = (folder/f'quiz_week_{i:02}.md').read_text()
            self.assertEqual(re.findall(r'^(?:### |\*\*)Q(\d+)\.',quiz,re.M),[str(n) for n in range(1,11)])
            self.assertIn('closed-book',quiz.lower())
            with self.subTest(answer_key=i):
                require(ROOT/'instructor')
                self.assertTrue((ROOT/f'instructor/keys/week_{i:02}_keys.md').is_file())
            cards = (folder/f'flashcards_week_{i:02}.tsv').read_text().splitlines()
            self.assertTrue(all(len(row.split('\t'))==2 for row in cards))
            self.assertEqual(len(cards)-(cards[0]=='front\tback'), 11 if i==1 else 12)

    def test_lesson_times(self):
        from tools.course_calendar import read_schedule
        from datetime import date
        for n,row in enumerate([r for r in read_schedule() if r['type']=='class'][1:3*len(PACKS)],2):
            path = ROOT/f'lessons/week_{(n-1)//3+1:02}/class_{n:03}.html'
            text = path.read_text()
            day = date.fromisoformat(row['date'])
            self.assertTrue(day.strftime('%b %d, %Y') in text or f'{day:%b} {day.day}, {day.year}' in text, (path.name, day))
            self.assertIn('8:30–9:00 p.m. CT',text)
            self.assertIn('30*60',text.replace(' ',''))
