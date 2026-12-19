"""Verify all three pinned PCEP forms. Never run learner answers."""
import os
import re
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from checks.test_garden import POINTS
from checks.test_packs import reviewed
from tools.exam_page import ROOT, read
from checks.private_material import needs_private_material

OBJECTIVES = list(POINTS)
FORMS = {
    'PCEP-A': ('383001306df5a37b331ef58e8a9bd477666a7b65890604ee11c0966acb2714f1',
               '635f2115dc39ed93fe5272f55842275c2babb120fa0a558f152dafa22b27f1a7',
               'B C A BD D A C B D A C B A D C A D B AC B D C B A D B C D A B C A BD D B'),
    'PCEP-B': ('08647a85c82fe2ff5a6b0f0d3cc92da3701523925bfaa346220ef3918fe5fc5d',
               'b41c10d0a080f73b4d3cdafa9fc3807f5e54150dee3ab6e39a96857cc8a5719a',
               'D A BC C B D A C B D B A D C B D A AC C D B A C D B A C A D B A C B D AC'),
    'PCEP-C': ('2bc88d74a2e9661f357e40ff8695524b7cd4ca526a70de1bd702334759bf3495',
               'abce04d00ce561c87e608cb4ec9f88142e67ed30768015e385608a74bceb484f',
               'A D B C A C D A BC B C D B A D C B D A C B D A C B D A B C D AC B C A D'),
}


def trace(code, entry=''):
    with TemporaryDirectory() as folder:
        p = subprocess.run([os.environ.get('COURSE_PY312',sys.executable),'-I','-B','-S','-c',code],
                           input=entry, cwd=folder, capture_output=True, text=True, timeout=5)
        result = p.stdout.splitlines()
        if p.returncode:
            result.append(p.stderr.splitlines()[-1].split(':')[0])
        return ' then '.join(result)


@needs_private_material
class EntryForms(TestCase):
    def test_papers(self):
        seen = set()
        for paper,(source_pin,key_pin,answers) in FORMS.items():
            reviewed(ROOT/f'lessons/src/{paper}.json',source_pin)
            guide = ROOT/f'instructor/keys/{paper}.md'
            reviewed(guide,key_pin)
            data = read(paper)
            self.assertEqual(data['minutes'],50)
            self.assertEqual(len(data['questions']),35)
            marks = re.findall(r'^\*\*([ABCD]+)\*\* · Objective ([\d.]+) · (.+)$',guide.read_text(),re.M)
            self.assertEqual([m[1] for m in marks],OBJECTIVES)
            self.assertEqual([m[0] for m in marks],answers.split())
            for n,(q,(key,obj,why)) in enumerate(zip(data['questions'],marks),1):
                with self.subTest(item=q['id']):
                    self.assertEqual(len(key),2 if 'Select TWO' in q['prompt'] else 1)
                    self.assertEqual(len(set(key)),len(key))
                    self.assertGreater(len(why),25)
                    stem = (q['prompt'],q['code'],tuple(sorted(q['options'])))
                    self.assertNotIn(stem,seen)
                    seen.add(stem)
                    chosen = [q['options']['ABCD'.index(c)] for c in key]
                    self.check_item(paper[-1]+str(n), q['code'], chosen)
        self.assertEqual(len(seen),105)

    def check_item(self,uid,code,chosen):
        # Independently check conceptual, replacement and multiple-selection items.
        concepts = {
            'A4': ['plot_2','_gate'],
            'A19': ['len(herbs) == 2','"mint" in herbs'],
            'A33': ['math.sqrt(16)','math.floor(4.9)'],
            'B1': ['A semantic mistake in the chosen calculation'],
            'B3': ['0.0','1e2'],
            'B7': ['units > 3'],
            'B12': ['range(1, 6, 2)'],
            'B18': ['("E",)','tuple("E")'],
            'B33': ['m.sqrt(9)'],
            'B35': ['The pair has two distinct names','The original list keeps its order'],
            'C1': ['Parse the source, compile bytecode, execute bytecode'],
            'C4': ['open_beds = 7'],
            'C9': ['True, False, False','False, True, False'],
            'C12': ['range(2, 7, -1)'],
            'C26': ['mark("2", prefix="Q")'],
            'C31': ['With mode a, writes go to the end','Leaving a with block closes its file even after an exception'],
        }
        if uid in concepts:
            self.assertEqual(chosen,concepts[uid])
            for expr in chosen:
                if uid in ('A19','A33','B33','C26'):
                    result = trace(code+'\nprint('+expr+')')
                    self.assertEqual(result,{'A19':'True','A33':'4.0' if 'sqrt' in expr else '4',
                                             'B33':'3.0','C26':'Q2'}[uid])
                if uid=='C9':
                    self.assertEqual(trace('member,guide,closed='+expr+'\n'+code),'enter')
                if uid=='B7':
                    for n in range(-2,8):
                        self.assertEqual(trace(f'units={n}\n'+code.replace('units >= 4',expr)),
                                         'ship' if n>=4 else 'hold')
                if uid=='B35':
                    self.assertEqual(trace(code+'\nprint(len(set(pair)),names)'),"2 ['Ali', 'Pat', 'Kim']")
            return
        self.assertTrue(code)
        if uid=='B31':
            code += '\nwith open("note.txt") as result:\n    print(result.read())'
        result = trace(code,{'A6':'04\n','B6':'6\n','C6':'3\n2\n'}.get(uid,''))
        if uid=='A1':
            self.assertEqual(result,'SyntaxError')
            result += ' before any output'
        if uid=='B31':
            result = result.replace(' then ',' and ')
        self.assertEqual([result],chosen)
