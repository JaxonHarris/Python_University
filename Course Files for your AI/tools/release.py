"""Versioned offline course releases. Run from the project root with python3 -B -m tools.release."""
from argparse import ArgumentParser
from tools.packs import PACKS
from tools.exam_page import PAPERS
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path, PurePosixPath
import json
import re
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'releases'
PUBLIC={'index.html','read.html','code.html','lessons/week_12/review.md','lessons/week_08/trace.html','lessons/week_07/search.html','START_HERE.md','SYLLABUS.md','POLICIES.md','calendar/course.ics','calendar/CALENDAR.csv'}
PUBLIC.update('dashboard/'+name for name in 'index.html README.md study.svg desk.css course.js record.js desk.js docs.js home.css home.js reader.js code-files.js code.js progress.js'.split())
PUBLIC.update('lessons/lesson_000/'+name for name in 'index.html lesson_000_printable.html'.split())
PUBLIC.update(['lessons/lesson_001/index.html','lessons/lesson_001/lesson_001_printable.html','lessons/week_01/hw_001.py'])
PUBLIC.update('lessons/fun/'+p.name for p in sorted((ROOT/'lessons/fun').glob('*.py')))
PUBLIC.update('lessons/stage_01/'+name for name in 'README.md project.md practice.md workload.py'.split())
PRIVATE={'BUILD_AUDIT.md','BACKLOG.md','BUILD_STATE.json','HANDOFF.md','MISSION.md','PROFESSOR.md','instructor/keys/stage_01_keys.md','lessons/src/class_007.md'}
PUBLIC.update('lessons/stage_01/'+name+'.md' for name in 'garden syntax expressions decisions iteration lists collections strings calls recovery modules'.split())
PRIVATE.update({'instructor/keys/garden.md','checks/test_garden.py'})
PRIVATE.update('instructor/hw_%03d/hw_%03d.py'%(n,n) for n in (1,2,3))
PRIVATE.update('tools/'+name for name in 'course_calendar.py dashboard_data.py assessment.py print_lessons.py release.py render_lesson.py lesson_template.html RELEASE.md build_course_home.py add_lesson_nav.py lesson_nav.js frame_bridge.js'.split())
PRIVATE.update('checks/'+name for name in 'test_calendar.py test_assessments.py test_foundations.py test_policy.py test_release.py dashboard_browser.py'.split())
PUBLIC.update('lessons/stage_02/'+n+'.md' for n in
              'README packages objects text loops matching functions streams review exam'.split())
PRIVATE.update({'instructor/keys/stage_02_workshops.md','checks/test_workshops.py'})
PUBLIC.update('lessons/stage_02/'+n for n in
              'project.md meridian_lib.py test_meridian_lib.py inventory.csv'.split())
PRIVATE.update({'instructor/keys/stage_02_project.md','instructor/keys/stage_02_inventory.py',
                'checks/test_inventory.py'})
PUBLIC.add('lessons/stage_02/drills.html')
PRIVATE.update({'instructor/keys/drills_02.md','lessons/src/drills_02.json','tools/drills.py','tools/drills.tmpl','checks/test_drills.py'})
PUBLIC.update('lessons/stage_03/'+n+'.md' for n in 'README objects errors snapshots exchange models text quality client storage review'.split())
PRIVATE.update({'checks/test_s3_workshops.py','instructor/keys/s3_w1.md','instructor/keys/s3_w2.md'})
PRIVATE.update('instructor/keys/s3_w%d.md'%i for i in range(3,11))
PUBLIC.update('lessons/stage_03/'+n for n in
              'project.md circulation.py test_circulation.py'.split())
PRIVATE.update({'instructor/keys/stage_03_project.md','instructor/keys/stage_03_circulation.py',
                'instructor/keys/stage_03_cases.py','checks/test_circulation_project.py'})
PUBLIC.add('lessons/stage_03/exam.md')
PUBLIC.add('lessons/stage_03/drills.html')
PRIVATE.update({'instructor/keys/drills_03.md','lessons/src/drills_03.json','checks/drill_browser.py'})
PRIVATE.add('checks/test_pcpp1.py')
PUBLIC.add('lessons/stage_03/verification.md')
PUBLIC.update('lessons/stage_04/'+n+'.md' for n in 'README environments releases diagnostics catalog plugins patterns streams defense workers service'.split())
PRIVATE.update({'checks/test_s4_workshops.py','instructor/keys/s4_w1.md','instructor/keys/s4_w2.md','instructor/keys/s4_w3.md','instructor/keys/s4_w4.md','instructor/keys/s4_w5.md','instructor/keys/s4_w6.md','instructor/keys/s4_w7.md','instructor/keys/s4_w8.md','instructor/keys/s4_w9.md','instructor/keys/s4_w10.md'})
PRIVATE.update({'instructor/keys/s3_verification.md','checks/test_s3_map.py'})
PUBLIC.update('lessons/stage_04/'+name for name in ('project.md','pipeline.py','test_pipeline.py'))
PRIVATE.update({'checks/test_pipeline_project.py','instructor/keys/stage_04_pipeline.py',
                'instructor/keys/stage_04_cases.py','instructor/keys/stage_04_project.md'})
PUBLIC.add("lessons/stage_04/exam.md")
PUBLIC.add("lessons/stage_02/verification.md")
PRIVATE.update({"instructor/keys/s2_verification.md","checks/test_s2_map.py"})
PUBLIC.add("lessons/stage_04/verification.md")
PRIVATE.update({"instructor/keys/s4_verification.md","checks/test_s4_map.py"})
PUBLIC.add("lessons/stage_04/drills.html")
PRIVATE.update({"lessons/src/drills_04.json", "instructor/keys/drills_04.md"})
PRIVATE.add("checks/test_pcpp2.py")
PUBLIC.update('lessons/stage_05/'+name for name in ('project.md','governance.py','test_governance.py'))
PRIVATE.update({'instructor/keys/stage_05_governance.py','instructor/keys/stage_05_cases.py',
                'instructor/keys/stage_05_project.md','checks/test_governance_project.py'})
PUBLIC.add("lessons/stage_05/drills.html")
PRIVATE.update({"lessons/src/drills_05.json", "instructor/keys/drills_05.md"})
PUBLIC.add("lessons/stage_01/exam.md")
PUBLIC.add("lessons/stage_01/drills.html")
PRIVATE.update({"lessons/src/drills_01.json","instructor/keys/drills_01.md"})
PRIVATE.add("checks/test_pcep.py")
PUBLIC.update(PAPERS.values())
PRIVATE.update({'tools/exam_page.py','tools/exam_template.tmpl','checks/test_papers.py','checks/test_pcap.py','checks/paper_browser.py'})
for paper in PAPERS:
    PRIVATE.update({f'lessons/src/{paper}.json',f'instructor/keys/{paper}.md'})
PRIVATE.update({'instructor/keys/opening_practicals.md','checks/test_pack_audit.py','checks/early_browser.py'})
PRIVATE.update({'tools/packs.py','tools/study_lesson.py','tools/pack_quiz.py','checks/test_packs.py'})
PUBLIC.add('lessons/labcheck.py')
PRIVATE.update({'checks/test_labs.py','checks/test_solutions.py','instructor/solutions/README.md'})
for number,(hw,_) in enumerate(PACKS,1):
    w=f'week_{number:02}'
    PRIVATE.update({'instructor/keys/'+w+'_keys.md','instructor/solutions/'+w+'.md'})
    for file in ['README.md',f'hw_{hw:03}.py',f'lab_{w}.py',f'check_lab_{w}.py',f'quiz_{w}.md',f'flashcards_{w}.tsv']:
        PUBLIC.add('lessons/'+w+'/'+file)
    if (ROOT/'lessons'/w/f'quiz_{w}.html').exists():
        PUBLIC.add(f'lessons/{w}/quiz_{w}.html')
        PRIVATE.add(f'lessons/src/quiz_{number:02}.json')
    # Worked lab copies and the files submitted with them stay private.
    PRIVATE.update(p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'instructor/labs'/f'lab_{w}').glob('*'))
                   if p.is_file())
    for n in range(number*3-2,number*3+1):
        if n>12: PRIVATE.add(f'lessons/src/class_{n:03}.md')
        if n>1:
            PUBLIC.update([f'lessons/{w}/class_{n:03}.html',f'lessons/{w}/lesson_{n:03}_printable.html'])

MANIFEST='package-manifest.json'
TYPES={'student':PUBLIC,'private':PUBLIC|PRIVATE}


def student_view(name,content):
    if name=='dashboard/docs.js':
        # The reader bundle is rebuilt from the student views of public pages only.
        from tools.build_course_home import student_bundle
        content=student_bundle(PUBLIC).encode('utf-8')
    if name=='dashboard/code-files.js':
        from tools.build_course_home import student_code_bundle
        content=student_code_bundle(PUBLIC).encode('utf-8')
    text=content.decode('utf-8')
    if name.endswith('/README.md'):
        text=text.split('## Instructor materials')[0].rstrip()+'\n'
    if name=='SYLLABUS.md':
        text=text.split('## Status ledger')[0]
        text=text.replace(" (the student's stated emphasis areas)",'')
    replacements=[
        ('Jaxon','Alex'),('jaxon','alex'),
        ('Day 1 completed. HW-001 submitted and passed. ', ''),
        ('Day 1 (L001) is complete. HW-001 was submitted and passed. ', ''),
        ('You completed L001 and passed HW-001. Resume at L002', 'After L001, continue with L002'),
        ('HW-001 was submitted and passed.', 'HW-001 is a review exercise.'),
        ('Submitted and passed', 'Review exercise'),(' L001 is complete.', ''),
        (' (done: L001)',' (L001)'),
        ("new Set(['class-L001'])","new Set()"),
        ('Starts at L002. Reopen L001 in the library to review it.', 'Starts at L001.'),
        ('The course opens at L002 by default. Use Reopen for the first lesson if you\nwant to start from the beginning.', 'The course opens at L001 by default.'),
    ]
    for old,new in replacements:text=text.replace(old,new)
    if re.search(r'(?i)jaxon|/Users/|submitted and passed|STUDENT_PROGRESS\.json|gradebook\.md|instructor/keys/|PRIVATE —|L001 is complete',text):
        raise ValueError('Review possible private content in '+name)
    return text.encode('utf-8')


def payload(kind):
    result={}
    for name in sorted(TYPES[kind]):
        path=ROOT/name
        if path.resolve()!=path or not path.is_file():raise ValueError(name)
        data=path.read_bytes()
        result[name]=student_view(name,data) if kind=='student' else data
    return result


def digest(data):
    return sha256(data).hexdigest()


def links(files):
    for name,data in files.items():
        if not name.endswith(('.html','.md')):continue
        # Lesson sources link the way their rendered pages do (class_014.html
        # from lessons/week_05/), so their links are checked on those pages.
        if name.startswith('lessons/src/'):continue
        text=data.decode()
        if name.endswith('.md'):
            # Ignore link-like text inside single-line Markdown code spans.
            text=re.sub(r'(?<!`)(`+)(?!`)[^`\n]+\1(?!`)', 'CODE', text)
        pattern=r'(?:href|src)="([^"]+)"' if name.endswith('.html') else r'\]\(([^)]+)\)'
        for target in re.findall(pattern,text):
            target=target.split('#')[0].split('?')[0]
            if not target or target.startswith(('https://','http://','data:','mailto:')):continue
            from posixpath import normpath
            normalized=normpath(str(PurePosixPath(name).parent/target))
            if normalized not in files:raise ValueError((name,target))
    data=json.loads(files['dashboard/course.js'].decode().removeprefix('const COURSE = ').strip().removesuffix(';'))
    for row in data['rows']:
        if row['path'] and row['path'] not in files:raise ValueError(row['path'])


def check(blob,kind):
    import io
    with ZipFile(io.BytesIO(blob)) as archive:
        names=archive.namelist()
        if len(names)!=len(set(names)) or MANIFEST not in names:raise ValueError('Invalid archive directory')
        if any(info.file_size>12000000 for info in archive.infolist()) or sum(i.file_size for i in archive.infolist())>100000000:
            raise ValueError('Archive too large')
        manifest=json.loads(archive.read(MANIFEST))
        if manifest['format']!=1 or manifest['kind']!=kind:raise ValueError('Wrong package type')
        allowed=TYPES[kind]
        if set(names)-{MANIFEST}!=set(manifest['files']) or not set(manifest['files'])<=allowed or 'START_HERE.md' not in manifest['files']:
            raise ValueError('Unexpected file list')
        files={}
        for name,expected in manifest['files'].items():
            body=archive.read(name)
            if digest(body)!=expected:raise ValueError('Hash mismatch '+name)
            files[name]=body
        links(files)
        return files


def build(kind,tag):
    files=payload(kind)
    links(files)
    manifest={'format':1,'kind':kind,'release':tag,'files':{n:digest(b) for n,b in files.items()}}
    if OUT.resolve()!=OUT:raise ValueError('Unexpected release folder')
    OUT.mkdir(exist_ok=True)
    path=OUT/f'python-university-{kind}-{tag}.zip'
    with tempfile.TemporaryFile(dir=OUT) as temp:
        with ZipFile(temp,'w',ZIP_DEFLATED) as z:
            for name,body in files.items():z.writestr(name,body)
            z.writestr(MANIFEST,json.dumps(manifest,indent=2))
        temp.seek(0)
        data=temp.read()
    if check(data,kind)!=files:raise ValueError('Archive mismatch')
    with path.open('xb') as fp:fp.write(data)
    with path.with_suffix('.sha256').open('x') as fp:fp.write(digest(data)+'  '+path.name+'\n')
    return path


def restore(path):
    if path.parent!=OUT or path.is_symlink() or OUT.resolve()!=OUT or path.suffix!='.zip':
        raise ValueError('Use a private course archive in releases/')
    side=path.with_suffix('.sha256')
    if side.is_symlink():raise ValueError('Unexpected checksum path')
    blob=path.read_bytes()
    if digest(blob)!=side.read_text().split()[0]:raise ValueError('Checksum mismatch')
    files=check(blob,'private')
    folder=Path(tempfile.mkdtemp(prefix='restored-course-',dir=OUT))
    for name,content in files.items():
        dest=folder/name
        dest.parent.mkdir(exist_ok=True,parents=True)
        with dest.open('xb') as out:out.write(content)
        if dest.read_bytes()!=content:raise ValueError('Restore mismatch')
    return folder


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--restore',type=Path)
    args=parser.parse_args()
    if args.restore:
        print(restore(args.restore.absolute()))
    else:
        tag=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        for kind in TYPES:print(build(kind,tag))
