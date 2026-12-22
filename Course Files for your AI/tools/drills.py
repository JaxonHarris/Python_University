"""Render independent study drills from the student question source."""
from html import escape
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
WORKSHOPS=['packages','objects','text','loops','matching','functions','streams','review']
SECTIONS=['Modules','Exceptions','Strings','Objects','Advanced Python and files','Engineering practice']


PRO_WORKSHOPS='objects errors snapshots exchange models text quality client storage review'.split()
PRO_SECTIONS=['Object behavior','Contracts and exceptions','Data and lifetime','Text',
              'Code quality','Services and storage','Engineering judgment']


SYSTEMS_WORKSHOPS='environments releases diagnostics catalog plugins patterns streams defense workers service'.split()
SYSTEMS_SECTIONS=['Environments and packaging','Debugging and measurement','Data model and modules',
                  'Class design','Streams and caching','Defensive programming','Concurrency','Web and observability']

STAGE_SECTIONS={1:['Foundations','Decisions and loops','Collections and strings','Functions and exceptions','Files and modules'],
                2:SECTIONS,3:PRO_SECTIONS,4:SYSTEMS_SECTIONS,
                5:['Service design and capacity','Reliability and recovery','Data handling',
                   'AI routing and evaluation','Governance and decisions']}


def read(stage=2):
    if stage not in (1,2,3,4,5):
        raise ValueError(stage)
    data=json.loads((ROOT/f'lessons/src/drills_{stage:02}.json').read_text())
    for i,row in enumerate(data,1):
        if set(row)!={'id','objective','title','ref','a','b'} or row['id']!=f'D{stage}-{i:02}':
            raise ValueError(i)
    return data


def teaching(ref,stage=2):
    if stage==5:
        if not re.fullmatch(r'L[0-9]{3}',ref) or not 91<=int(ref[1:])<=147:
            raise ValueError(ref)
        n=int(ref[1:])
        return f'../week_{(n+2)//3:02}/class_{n:03}.html'
    if stage==1:
        if not re.fullmatch('W([1-9]|10)',ref):
            raise ValueError(ref)
        return 'syntax expressions decisions iteration lists collections strings calls recovery modules'.split()[int(ref[1:])-1]+'.md'
    if stage in (3,4):
        if not re.fullmatch('W([1-9]|10)',ref):
            raise ValueError(ref)
        return (SYSTEMS_WORKSHOPS if stage==4 else PRO_WORKSHOPS)[int(ref[1:])-1]+'.md'
    if re.fullmatch('W[1-8]',ref):
        return WORKSHOPS[int(ref[1])-1]+'.md'
    if re.fullmatch('L0[2-3][0-9]',ref):
        n=int(ref[1:])
        return f'../week_{(n+2)//3:02}/class_{n:03}.html'
    raise ValueError(ref)


def inline(text):
    if text.count(chr(96))%2:
        raise ValueError(text)
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',escape(text,quote=False))


def render(stage=2):
    data=read(stage)
    sections=STAGE_SECTIONS[stage]
    cards=[]
    for item in data:
        uid=item['id']
        obj=item['objective']
        n=int(obj[0])
        ref=item['ref']
        prompts=''.join(f'<section class="{k}" id="{uid}{k}"><h3>{uid}{k}</h3><p>{inline(item[k])}</p></section>' for k in 'ab')
        hint='' if stage==5 else f'<span>Timed item {uid[-2:]} on forms A, B and C</span>'
        if stage==1:
            number=next(i for i,q in enumerate(data,1) if q['objective']==obj)
            hint=f'<span>Timed item {number:02} on forms A, B and C</span>'
        cards.append(f"""<article id="{uid}" data-section="{n}" data-objective="{escape(obj)}">
<small>{escape(sections[n-1])} · {escape(obj)}</small>
<h2>{escape(item['title'])}</h2>{prompts}
<div class="links"><a href="{teaching(ref,stage)}">Review {ref}</a>
{hint}</div></article>""")
    options=''.join(f'<option value="{i}">{i} · {name}</option>' for i,name in enumerate(sections,1))
    page=(ROOT/'tools/drills.tmpl').read_text().replace('@@OPTIONS@@',options).replace('@@CARDS@@','\n'.join(cards))


    values={
        'STAGE':stage, 'TOTAL':len(data)*2, 'OBJECTIVES':len({q['objective'] for q in data}),
        'SLUG':'pcpp1' if stage==3 else 'pcap',
        'CODE':'PCPP1-32-102' if stage==3 else 'PCAP-31-04',
        'DATE':'Dec 17, 2026' if stage==3 else 'Dec 16, 2026',
        'RULES':(' Imagine you maintain a fictional planetarium. Keep network and persistence scenarios on paper. The Python 3.14 template question is conceptual.' if stage==3 else '')
    }
    if stage==1:
        values.update(SLUG='pcep',CODE='PCEP-30-03',DATE='Dec 17, 2026',
                      RULES=' Imagine you work at a theater. Use an empty scratch folder for file exercises.')
    if stage==4:
        values.update(SLUG='pcpp2',CODE='PCPP2-32-202',DATE='Dec 17, 2026',
                      RULES=' Imagine you maintain a fictional observatory. Keep security tools, credentials, telemetry and network operations on paper.')
    guide='<p>The objective numbers follow the <a href="https://pythoninstitute.org/@@SLUG@@-exam-syllabus">@@CODE@@ syllabus</a>, checked @@DATE@@. Timed item numbers refer to the corresponding question on each course form. This sheet does not count toward timed readiness.</p>'
    if stage==5:
        page=page.replace('href="exam.md">Timed practice guide','href="final.html">Cumulative final')
        guide='<p>Each objective pairs a section number with a lesson number. For example, 1.091 reviews L091. These exercises are independent of the timed papers.</p>'
        values.update(RULES=' Imagine you support a community arts center. Work with synthetic fixtures offline. All policies and costs are hypothetical.')
    page=page.replace('@@GUIDE@@',guide).replace('@@BRIDGE@@',(ROOT/'tools/frame_bridge.js').read_text())
    for key,value in values.items():
        page=page.replace('@@'+key+'@@',str(value))
    return page


def build(stage):
    target=ROOT/f'lessons/stage_{stage:02}/drills.html'
    text=render(stage)
    if not target.exists() or target.read_text()!=text:
        tmp=target.with_suffix('.draft')
        with tmp.open('x') as f:
            f.write(text)
        assert tmp.read_text()==text
        tmp.replace(target)


if __name__=='__main__':
    for stage in (1,2,3,4,5):
        build(stage)
