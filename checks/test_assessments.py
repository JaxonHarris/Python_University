"""Use only reviewed instructor examples, fixed data and temporary working folders."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import subprocess
import sys
import unittest
from checks.private_material import needs_private_material

ROOT=Path(__file__).resolve().parents[1]
KEYS=ROOT/'instructor/keys'
LESSONS=ROOT/'lessons'
REVIEWED={
    'week_04':'3a6e0e76841fbf2a3010dcd5ea385054406f0c37beeccba248761f7763e50014',
    'stage_01':'a7888dee1b4e2e34ca893c6d4b2d4f76b9f3cf0788bc53ac9a293fb0fd54749d'
}


@needs_private_material
class AssessmentTests(unittest.TestCase):
    def test_ids(self):
        seen=set()
        for folder in sorted(LESSONS.glob('week_[0-9][0-9]')):
            prefix=folder.name
            questions=(folder/('quiz_'+prefix+'.md')).read_text()
            key=(KEYS/(prefix+'_keys.md')).read_text()
            qids=re.findall(r'^(?:### |\*\*)Q(\d+)\.', questions,re.M)
            aids=re.findall(r'^\*\*Q(\d+)\*\*',key,re.M) or re.findall(r'^(\d+)\. \S',key.split('## Quiz')[-1].split('\n## ')[0],re.M)
            self.assertEqual(qids,[str(i) for i in range(1,11)],prefix)
            self.assertEqual(qids,aids,prefix)
            for qid in qids:
                uid=prefix+'-Q'+qid
                self.assertNotIn(uid,seen)
                seen.add(uid)
        s1=(LESSONS/'stage_01/practice.md').read_text()
        k1=(KEYS/'stage_01_keys.md').read_text()
        self.assertEqual(re.findall(r'^### (S1-\d+)',s1,re.M),[f'S1-{n:02}' for n in range(1,11)])
        self.assertEqual(re.findall(r'^### (S1-\d+)',s1,re.M),re.findall(r'^- \*\*(S1-\d+)',k1,re.M))

    def test_branch_key(self):
        text=(LESSONS/'week_02/quiz_week_02.md').read_text()
        src=text.split('**Q3.**')[1].split('```python\n')[1].split('```')[0]
        with self.assertRaises(SyntaxError):compile(src,'Q3','exec')
        key=(KEYS/'week_02_keys.md').read_text()
        self.assertIn('Nothing prints',key.split('**Q3**')[1].split('**Q4**')[0])
        self.assertIn('len(password) >= 8',key.split('**Q7**')[1].split('**Q8**')[0])

    def run_reference(self,name,source,target,cases):
        program=(KEYS/(name+'_keys.md')).read_text().split('```python\n')[1].split('```')[0]
        self.assertEqual(sha256(program.encode()).hexdigest(),REVIEWED[name],
                         'Review changed instructor code before running')
        with TemporaryDirectory(dir=ROOT) as tmp:
            for data,expected in cases:
                (Path(tmp)/source).write_text(data)
                for _ in range(2):
                    subprocess.run([sys.executable,'-I','-S','-B','-c',program],
                                   cwd=tmp,check=True,timeout=4,capture_output=True)
                    self.assertEqual((Path(tmp)/source).read_text(),data)
                    self.assertEqual((Path(tmp)/target).read_text(),expected)

    def test_lab_reference(self):
        raw='gate 3, sector 9, online\npump 8, sector 1, offline\nmeter 4, sector 9, offline'
        output='gate 3, sector 9, online\nOFFLINE: pump 8, sector 1, offline\nOFFLINE: meter 4, sector 9, offline\ntotal offline: 2\nsector 9: 2\nsector 1: 1\n'
        self.run_reference('week_04','roster.txt','roster_report.txt',
                           [(raw,output),('','total offline: 0\n')])

    def test_project_reference(self):
        data='T1, 2, 11\nT2, 1, 14\nT3, 1, 12\n'
        result='Weekly teaching workload\nT1 | 15 hours | OK\nT2 | 16 hours | REVIEW\nT3 | 14 hours | OK\nStaff: 3\nEstimated hours: 45\nReview: 1\n'
        self.run_reference('stage_01','workload_data.txt','workload_report.txt',
                           [(data,result),('','Weekly teaching workload\nStaff: 0\nEstimated hours: 0\nReview: 0\n')])

    def test_foundation_homework_references(self):
        examples=[
            ('002','e870f419570ac1e96b4c8b87f9e4c6f8f7e06d0d934a0f9e4eab740f8daabefc',
             ['6.0','31.96','32','Mira Lane','Lane, Mira','3.3333333333333335','3','1','2 1','20 10']),
            ('003','0fe8034f34bc80fab5fc94b6af0d55da700ef9c4fea434a64b880b6154b63625',
             ['B','A','True','False','True','True','False','True','True','no name','1','10'])]
        for n,digest,expected in examples:
            code=(KEYS.parent/f'hw_{n}/hw_{n}.py').read_bytes()
            self.assertEqual(sha256(code).hexdigest(),digest)
            with TemporaryDirectory(dir=ROOT) as tmp:
                run=subprocess.run([sys.executable,'-I','-S','-B','-c',code.decode()],
                                   cwd=tmp,timeout=4,check=True,text=True,
                                   input='abc\n10\n',capture_output=True)
                self.assertEqual(run.stdout.splitlines(),expected)
