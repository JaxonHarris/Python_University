"""Generate browser-readable schedule and decks without reading learner records."""
import csv
import json
from pathlib import Path
from course_calendar import ROOT, read_schedule, CT, BREAKS
from packs import PACKS
from datetime import datetime, time


def content():
    rows = read_schedule()
    for row in rows:
        kind = row['type']
        uid = row['id'].split('-',1)[1]
        row['path'] = ''
        if 'placeholder' in row['item'].lower():
            continue
        if kind == 'class':
            n = int(uid[1:])
            row['notes'] = row['notes'].split('). ',1)[-1] if n > 1 else 'Print, strings and integers'
            row['path'] = 'lessons/lesson_001/index.html' if n==1 else f'lessons/week_{(n-1)//3+1:02}/class_{n:03}.html'
        elif kind == 'homework':
            name = 'hw_'+uid.split('-')[-1]+'.py'
            paths = list((ROOT/'lessons').glob('week_*/'+name))
            if len(paths)!=1: raise ValueError(name)
            row['path'] = paths[0].relative_to(ROOT).as_posix()
            row['deadline'] = datetime.combine(datetime.fromisoformat(row['date']).date(), time(23,59), CT).isoformat()
        else:
            week = int(uid.split('-')[1])
            ext = 'md' if kind=='quiz' else 'py'
            row['path'] = f'lessons/week_{week:02}/{kind}_week_{week:02}.{ext}'
            if kind=='quiz' and (ROOT/row['path']).with_suffix('.html').is_file():
                row['path'] = row['path'][:-3]+'.html'
        if not (ROOT/row['path']).is_file(): raise ValueError(row['path'])
    decks = {}
    for path in sorted((ROOT/'lessons').glob('week_*/flashcards_week_*.tsv')):
        cards=[]
        with path.open(encoding="utf-8", newline="") as stream:
            for front,back in csv.reader(stream, dialect="excel-tab", strict=True):
                if (front,back)==("front","back"):
                    continue
                cards.append([front,back])
        decks[path.parent.name[-2:]]=cards
    return 'const COURSE = '+json.dumps(dict(rows=rows,decks=decks,breaks=sorted(day.isoformat() for day in BREAKS),names=[name for _,name in PACKS]),ensure_ascii=False,indent=1)+';\n'


if __name__=='__main__':
    target=ROOT/'dashboard/course.js'
    data=content()
    if not target.exists() or target.read_text()!=data:
        tmp=target.with_suffix('.new')
        with tmp.open('x') as f:f.write(data)
        assert tmp.read_text()==data
        tmp.replace(target)
