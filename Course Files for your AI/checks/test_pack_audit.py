"""Cross-pack release checks. Only execute individually pinned authored examples."""
from hashlib import sha256
from html import unescape
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from tools.packs import PACKS
from tools.release import ROOT, payload
from tools.print_lessons import printable
from tools.render_lesson import render
from tools.add_lesson_nav import BLOCK as COURSE_BAR
from checks.test_packs import EXAMPLES
from checks.private_material import needs_private_material


# Early lessons rewritten as deep-format sources (traces keep their trailing newline).
DEEP_EARLY = [n for n in range(13) if (ROOT/f'lessons/src/class_{n:03}.md').exists()
              and (ROOT/f'lessons/src/class_{n:03}.md').read_text().startswith('---\nformat: deep\n')]

PINS = [
    [
        "83e4f039f1065b53b4aed95a0705864a8583a76cdf3c0f44faa35e42df537b5d",
        "621ebbd83055406e4c3097350a43082f0d2de835ced867374f1c61b0cc807bae"
    ],
    [
        "50e48f1f63d3b4d1cee647b71b0488a48bd0a6b42abed58ea1881d77f7810df8",
        "cc8abca8ee1573a349a74579367701205f343a2a6bd8d4ffdd865470b90d0f18",
        "fea230282c053fbac1bed57df6f0a6865b81ccd791dce60d487fdb6a3727c981"
    ],
    [
        "f6dc5b087b240cce8e089a3a3d84008d25d8a616135813096687a2a4665a1806"
    ],
    [
        "d2f349c547bb086521e4c92365b7cd9be688951c7ce3a5ec29cfb99961f6b3cc",
        "c294f10b96937fcac8e72d08f24537fe8a914a1518c1524a2f4c93a1b9605160"
    ],
    [
        "12fc8f164db43b85bbcd0b95347e176fd67ce9198c7ba4046b9e0dcd8f090968"
    ],
    [
        "de0e5bceb272d214814ab13196777a6a9027957e62189c1a7c82847e38dd8670"
    ],
    [
        "2176752efcf3c9d32575c57309059479af5d13286fef5516197e8f7ad5514451"
    ],
    [
        "100322ff1c2c73406c7c04c88964878094030b844efcab9966c90b6f50e4371a"
    ],
    [
        "649c92e6c766ac01b719000064f54b9982e553c7c1e2c2ab991224ae58ebe992"
    ],
    [
        "b06ae1b2e24e444e808339c2a1b0922a9f956d12be6837f34bccaf395d88682a"
    ],
    [
        "4fc012c8233e5abcfc962024c78602a957ec6856ff01f5466c530a624a70ad1e"
    ],
    [
        "836334049b025fdedffc11f1e5e113cfa4b2e12597ae0f053c29e0647df0e231"
    ],
    [
        "d3464959376c37eda20626ca5b47a9b1b21868d9db65d6eae8f833579e153fd2"
    ]
]


def classroom(n):
    folder = f'lesson_{n:03}' if n < 2 else f'week_{(n+2)//3:02}'
    return ROOT/'lessons'/folder/('index.html' if n<2 else f'class_{n:03}.html')


@needs_private_material
class CoursePacks(TestCase):
    def test_early_traces(self):
        if 7 not in DEEP_EARLY:
            self.assertEqual(render(ROOT/'lessons/src/class_007.md'),COURSE_BAR.sub('',classroom(7).read_text()))
        from tools import study_lesson
        rows={r['id']:r for r in study_lesson.read_schedule()}
        rows['class-L000']=dict(rows['class-L001'],id='class-L000',item='L000 — Your first Python program')
        for n in DEEP_EARLY:
            src=ROOT/f'lessons/src/class_{n:03}.md'
            if True:
                self.assertEqual(study_lesson.render(src.read_text(),rows[f'class-L{n:03}']),COURSE_BAR.sub('',classroom(n).read_text()))
        for n,pins in enumerate(PINS):
            page = classroom(n).read_text()
            examples = re.findall(r'<textarea(?! id="(?:exit|recallAnswer|practice)")[^>]*>(.*?)</textarea>',page,re.S)
            traces = json.loads(re.search(r'const traces = (.*);',page)[1])
            self.assertEqual(len(examples),len(pins))
            self.assertEqual(len(traces),len(pins))
            for i,(source,pin,expected) in enumerate(zip(examples,pins,traces)):
                with self.subTest(lesson=n,box=i), TemporaryDirectory() as folder:
                    code = unescape(source)
                    self.assertEqual(sha256(code.encode()).hexdigest(),pin)
                    inputs = {(1,2):'4\n2\n',(6,0):'x\n6\n\nAva\n'}.get((n,i),'')
                    p = subprocess.run([os.environ.get('COURSE_PY312',sys.executable),'-I','-B','-S','-c',code],
                                       cwd=folder,input=inputs,text=True,capture_output=True,timeout=4)
                    out = p.stdout
                    for prompt in ['First whole number: ','Second whole number: ',
                                   'Pick a number 1-10: ','What is your name? ']:
                        out = out.replace(prompt,'')
                    if (n,i)==(3,0):
                        self.assertNotEqual(p.returncode,0)
                        self.assertIn("NameError: name 'm' is not defined",p.stderr)
                        out += "NameError: name 'm' is not defined\n"
                    else:
                        self.assertEqual(p.returncode,0,p.stderr)
                    # Pages rendered from lessons/src keep the trailing newline in the trace.
                    self.assertEqual(out,expected if n in DEEP_EARLY else expected+'\n')

    def test_lesson_and_print_contract(self):
        self.assertEqual(set(EXAMPLES)|{18},set(range(13,148)))
        for n in range(148):
            path=classroom(n)
            page=path.read_text()
            with self.subTest(lesson=n):
                self.assertNotRegex(page,r'{{[A-Z_]+}}|<script[^>]* src=')
                self.assertIn('exit ticket',page.lower())
                self.assertIn('30*60',page.replace(' ',''))
                sheet=path.with_name(f'lesson_{n:03}_printable.html').read_text()
                self.assertNotRegex(sheet,r'<script|data-correct|<textarea')
                self.assertIn('exit ticket',sheet.lower())
                if n!=1 or n in DEEP_EARLY:
                    self.assertEqual(sheet,printable(path,f'{n:03}'))
                source=(ROOT/f'lessons/src/class_{n:03}.md').read_text() if n>=13 else ''
                if n<13 or source.startswith('---\nformat: deep\n'):
                    self.assertIn('Recall · 2 minutes',page)
                    self.assertIn('id="recallCard"',page)
                    self.assertIn('id="checkRecall"',page)
                    self.assertNotIn('recallKey',sheet)
                    self.assertIn('independent practice',page.lower())
                    self.assertIn('id="saveExit"',page)
                    self.assertNotIn('Run box',page)
                    continue
                slots=[(int(a),int(b)) for a,b in re.findall(r'^## (\d+)–(\d+) min',source,re.M)]
                self.assertEqual(len(slots),6)
                self.assertEqual(slots[0][0],0)
                self.assertEqual(slots[-1][1],30)
                self.assertTrue(all(a<b for a,b in slots))
                self.assertEqual([b for a,b in slots[:-1]],[a for a,b in slots[1:]])
                self.assertIn('https://',source)

    def test_student_assessment_conditions(self):
        files=payload('student')
        self.assertEqual(len(PACKS),49)
        for n,(hw,_) in enumerate(PACKS,1):
            with self.subTest(pack=n):
                folder=f'lessons/week_{n:02}/'
                guide=files[folder+'README.md'].decode()
                self.assertIn('checked',guide.lower())
                self.assertIn('https://',guide)
                for filename in [f'hw_{hw:03}.py',f'lab_week_{n:02}.py']:
                    body=files[folder+filename].decode()
                    self.assertRegex(body.lower(),'open.book')
                    self.assertIn('TODO',body)
                quiz=files[folder+f'quiz_week_{n:02}.md'].decode()
                self.assertIn('closed-book',quiz.lower())
                self.assertIn('timed',quiz.lower())
                self.assertIn('in the dashboard',quiz.lower())
                self.assertIn('| Task | Conditions |',guide)
                key=(ROOT/f'instructor/keys/week_{n:02}_keys.md').read_text()
                self.assertRegex(key.lower(),'recovery|remediation')
                if n>=5:
                    self.assertIn('40 points',key)
                    self.assertRegex(key,r'## Quiz[^\n]*20 points')
                self.assertNotIn('## Instructor materials',guide)
                cards=files[folder+f'flashcards_week_{n:02}.tsv'].decode().splitlines()
                cards=[row for row in cards if row!='front\tback']
                self.assertEqual(len(cards),11 if n==1 else 12)
                self.assertEqual(len(set(cards)),len(cards))
                for row in cards:
                    front,back=row.split('\t')
                    self.assertTrue(front.strip() and back.strip())

    def test_opening_practicals(self):
        from checks.test_packs import reviewed, run
        convert,band,assign,scan=reviewed(ROOT/'instructor/keys/opening_practicals.md',
            'f7a78f2ee1efcc997a85203b2544ac3e9a0efc881f8f7b237ff28298a7dcb69d')
        for entries,result in [
            (['c','36.5'],'36.5 c'),(['k','0'],'273.15 k'),(['f','0'],'32.0 f'),
            (['f','100'],'212.0 f'),(['f','-40'],'-40.0 f'),(['x'],'Unknown choice'),
            (['f','cold'],'Not a number')]:
            self.assertEqual(run(f'input=iter({entries!r}).__next__\n'+convert),result)
        for age,result in [(0,'Family'),(12,'Family'),(13,'Teen'),(17,'Teen'),(18,'Adult'),(120,'Adult')]:
            self.assertEqual(run(f'input=lambda:"{age}"\n'+band),result)
        self.assertEqual(run('input=iter(["","abc","-1","121","13"]).__next__\n'+band),
                         'Enter an age from 0 through 120\n'*4+'Teen')
        base='index=assigned=skipped=0\nemployee_roster={"Bob":"Night"}\n'
        self.assertEqual(run(base+'shift_requests=[]\n'+assign),'Assigned: 0\nSkipped: 0')
        self.assertEqual(run(base+'shift_requests=["Frank","Bob","Bob"]\n'+assign),
                         'SKIPPED: Frank\nASSIGNED: Bob -> Night\nASSIGNED: Bob -> Night\nAssigned: 2\nSkipped: 1')
        base='scanned=skipped=0\nprivileges={"ana":"operator","ben":"viewer","cy":"supervisor"}\n'
        for log,result in [([], 'Scanned: 0\nSkipped: 0'),
                           (['crit ana','ok ben'],'STOP: ana\nScanned: 1\nSkipped: 0'),
                           (['warn ana','ok kai','ok cy'],'kai no access\ncy supervisor\nScanned: 3\nSkipped: 1')]:
            self.assertEqual(run(base+f'log={log!r}\n'+scan),result)

    def test_handouts_have_no_fixed_dates(self):
        """The dashboard works out each student's own dates, so handouts must not carry any."""
        month='(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*'
        fixed=re.compile(r'(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,? '+month+r' \d|p\.m\. CT|by 11:59')
        files=payload('student')
        for w,(hw,_) in enumerate(PACKS,1):
            folder=f'lessons/week_{w:02}/'
            for name in ['README.md',f'hw_{hw:03}.py',f'lab_week_{w:02}.py',f'quiz_week_{w:02}.md',f'quiz_week_{w:02}.html']:
                with self.subTest(handout=folder+name):
                    self.assertNotRegex(files[folder+name].decode(),fixed)
                    self.assertNotIn('submissions/',files[folder+name].decode())  # the dashboard files the work
        for name in ['START_HERE.md','SYLLABUS.md','POLICIES.md']+[f'lessons/stage_{n:02}/{doc}.md' for n in range(1,5) for doc in ('README','project')]+['lessons/stage_05/project.md','lessons/week_12/review.md']:
            with self.subTest(handout=name):
                self.assertNotRegex(files[name].decode(),fixed)

    def test_student_html_fragments(self):
        from urllib.parse import urlsplit
        from posixpath import dirname,normpath,join
        files=payload('student')
        for path,content in files.items():
            if not path.endswith(('.md','.html')):
                continue
            for target in re.findall(r'(?:href="|\]\()([^"\s)]+)',content.decode()):
                url=urlsplit(target)
                if url.scheme or not url.fragment:
                    continue
                dest=normpath(join(dirname(path),url.path)) if url.path else path
                if dest.endswith('.html'):
                    self.assertIn(f'id="{url.fragment}"'.encode(),files[dest],(path,target))

    def test_deck_parity(self):
        import csv
        files=payload('student')
        data=json.loads(files['dashboard/course.js'].decode().split('=',1)[1].strip().rstrip(';'))
        self.assertEqual(len(data['decks']),49)
        for n in range(1,50):
            raw=files[f'lessons/week_{n:02}/flashcards_week_{n:02}.tsv'].decode()
            rows=list(csv.reader(raw.splitlines(),dialect='excel-tab',strict=True))
            self.assertEqual(rows.pop(0),['front','back'])
            self.assertEqual(rows,data['decks'][f'{n:02}'])
        self.assertEqual(sum(map(len,data['decks'].values())),587)
