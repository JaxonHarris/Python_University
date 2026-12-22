"""Render reviewed lesson notes as portable, timed handouts."""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import sys

if __package__:
    from .course_calendar import read_schedule,ROOT
else:
    from course_calendar import read_schedule,ROOT

STYLE = """
*{box-sizing:border-box}body{background:#f8f8f3;color:#173935;font:17px/1.6 system-ui,sans-serif;margin:0}
main,header{max-width:840px;margin:auto;padding:0 22px}
header{position:sticky;top:0;background:#f8f8f3;border-bottom:1px solid #c8d8d2;padding:14px 22px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
header b{margin-right:auto;font:600 15px monospace}button{font:600 15px system-ui;cursor:pointer;border:1px solid #26594e;padding:9px 14px;border-radius:8px;background:#17433b;color:white}
button+button{background:white;color:#17433b}button:disabled{opacity:.5}button:focus-visible,a:focus-visible{outline:3px solid #d46735}
h1,h2{font:700 2.4em/1.1 Georgia,serif;letter-spacing:-.025em}h2{font-size:1.52em;margin-top:1.65em}
p{margin:14px 0}a{color:#205c51}small{color:#525f5c}pre,code{font: .94em/1.6 ui-monospace,monospace}
code{background:#e1ede3;padding:2px 4px}pre{background:#153e38;color:#f9f7ed;border-radius:12px;padding:20px;overflow:auto}
textarea{width:100%;font:inherit;padding:10px;border:1px solid #79988d;border-radius:8px}footer{margin:32px 0 60px}
@media(max-width:540px){header b{width:100%}h1{font-size:1.9em}}
@media print{header,button,textarea{display:none}body,pre{background:white;color:black}pre{white-space:pre-wrap}}
"""
TIMER = """
const start=document.getElementById('start'), reset=document.getElementById('reset'), clock=document.getElementById('clock');
let left=30*60*1000,deadline=null;
function show(){
  const seconds=Math.ceil(left/1000);
  clock.textContent=seconds?String(Math.floor(seconds/60)).padStart(2,'0')+':'+String(seconds%60).padStart(2,'0'):'Time up';
  start.disabled=!left;
  start.textContent=deadline?'Pause':left===1800000?'Start':'Resume';
}
function tick(){
  if(deadline){left=Math.max(0,deadline-Date.now());if(!left)deadline=null;show();}
}
start.onclick=()=>{if(deadline){tick();deadline=null;}else{deadline=Date.now()+left;}show();};
reset.onclick=()=>{deadline=null;left=1800000;show();};
setInterval(tick,250);
document.getElementById('save').onclick=()=>{
  const answer=document.getElementById('exit').value;
  if(!answer.trim()){document.getElementById('exit').focus();return;}
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([answer],{type:'text/plain'}));
  a.download='lesson_NUMBER_exit.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
};
"""


def inline(s):
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',escape(s,quote=False))


DEEP_STYLE = """  :root{--ink:#1a1a2e;--paper:#fbfaf7;--accent:#2f6df6;--ok:#1a7f5a;--warn:#b3541e;--line:#e3e0d8;}
  *{box-sizing:border-box}
  body{font-family:Georgia,'Times New Roman',serif;color:var(--ink);background:var(--paper);margin:0;line-height:1.55}
  .wrap{max-width:720px;margin:0 auto;padding:28px 20px 60px}
  h1{font-size:1.7rem;line-height:1.2}
  h2{font-size:1.25rem;margin-top:1.6em;border-bottom:2px solid var(--line);padding-bottom:.25em}
  .meta{color:#666;font-size:.9rem;font-family:system-ui,sans-serif}
  .card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin:14px 0}
  code,pre{font-family:'SF Mono',Menlo,Consolas,monospace;font-size:.92rem}
  pre{background:#10131a;color:#e6e8ef;padding:14px;border-radius:8px;overflow:auto}
  .prompt{color:#7fd1a0}
  .err{color:#f28b82}
  .hint{font-family:system-ui,sans-serif;font-size:.85rem;color:var(--warn)}
  .btn{font-family:system-ui,sans-serif;background:var(--accent);color:#fff;border:0;padding:10px 18px;border-radius:8px;font-size:1rem;cursor:pointer}
  .btn.ghost{background:transparent;color:var(--accent);border:1px solid var(--accent)}
  .timer{font-family:system-ui,sans-serif;font-size:1.1rem;font-weight:600;letter-spacing:.5px}
  .q{margin:12px 0}
  .opt{display:block;font-family:system-ui,sans-serif;padding:8px 12px;border:1px solid var(--line);border-radius:8px;margin:6px 0;cursor:pointer;background:#fff}
  .opt:hover{border-color:var(--accent)}
  .opt.right{border-color:var(--ok);background:#eafaf1}
  .opt.wrong{border-color:var(--warn);background:#fdeee4}
  .feedback{font-family:system-ui,sans-serif;font-size:.85rem;margin-top:6px}
  .ok{color:var(--ok)} .bad{color:var(--warn)}
  #runbox textarea{width:100%;min-height:90px;font-family:monospace;border:1px solid var(--line);border-radius:8px;padding:10px}
  .badge{font-family:system-ui,sans-serif;font-size:.75rem;padding:2px 8px;border-radius:999px;background:#eef;color:#2f6df6}
  .nojs{background:#fdeee4;border:1px solid var(--warn);padding:14px;border-radius:8px}
  a{color:var(--accent)}
  table{border-collapse:collapse;font-size:.92rem}
  td,th{border:1px solid var(--line);padding:6px 10px;text-align:left}
  th{background:#f4f2ec;font-family:system-ui,sans-serif}
  .wrap{overflow-wrap:anywhere}
  .wrap *{box-sizing:border-box;min-width:0}
  .wrap table{display:block;overflow:auto;max-width:100%}
  [id^="runbox"] textarea{width:100%;font:1rem/1.45 monospace;padding:10px;min-height:8rem}
  .opt:focus-visible,button:focus-visible,textarea:focus-visible{outline:3px solid #995200;outline-offset:3px}
  .btn,.opt{white-space:normal;max-width:100%}
  .btn{background:#174c43;color:white}
  .btn.ghost{background:white;color:#174c43;border:1px solid}
  .hint,.meta{color:#424b52}
  .badge{color:#193b68}
  .feedback.ok{color:#165629}.feedback.bad{color:#922812}
  @media(max-width:480px){.wrap{padding:16px 12px}.card{padding:12px}}
"""
DEEP_SCRIPT = """(() => {
  const byId = id => document.getElementById(id);
  const lesson = "NUMBER";
  const traces = TRACES;
  const start = byId("startBtn"), note = byId("timerNote");
  let elapsed = 0, since = 0, interval = null;
  const total = 30*60;
  function tick() {
    const ms = elapsed + (interval === null ? 0 : Date.now() - since);
    const s = Math.max(0, Math.min(total, Math.floor(ms / 1000)));
    byId("timer").textContent = [Math.floor(s/60), s%60].map(v=>String(v).padStart(2,"0")).join(":");
    if (s === total) {
      clearInterval(interval);
      interval = null;
      start.disabled = true;
      start.textContent = "Finished";
      note.textContent = "Time is up. Save your exit ticket.";
    }
  }
  start.onclick = () => {
    if (interval === null) {
      since = Date.now();
      interval = setInterval(tick, 250);
      start.textContent = "Pause";
      note.textContent = "Running";
    } else {
      elapsed += Date.now() - since;
      clearInterval(interval);
      interval = null;
      start.textContent = "Resume";
      note.textContent = "Paused";
      tick();
    }
  };
  byId("resetBtn").onclick = () => {
    clearInterval(interval);
    interval = null;
    elapsed = 0;
    start.disabled = false;
    start.textContent = "Start 30-minute timer";
    note.textContent = "Reset";
    tick();
  };
  function download(name, value) {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([value], {type:"text/plain;charset=utf-8"}));
    link.download = name;
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href), 1500);
  }
  const exit = byId("exit");
  exit.setAttribute("aria-label","Exit ticket");
  byId("saveExit").onclick = () => download("lesson_"+lesson+"_exit.txt", exit.value);
  document.querySelectorAll(".q").forEach(q=>{
    const feedback = q.querySelector(".feedback");
    const options = q.querySelectorAll(".opt");
    if (feedback) feedback.setAttribute("role","status");
    options.forEach(option=>{
      option.setAttribute("role","button");
      option.tabIndex=0;
      option.setAttribute("aria-pressed","false");
      option.onkeydown=e=>{
        if(e.key==="Enter" || e.key===" "){e.preventDefault();option.click();}
      };
      option.addEventListener("click",()=>{
        options.forEach(x=>{
          x.classList.remove("right","wrong");
          x.setAttribute("aria-pressed",String(x===option));
        });
        if(!feedback) return;
        const correct = option.dataset.correct==="1";
        option.classList.add(correct?"right":"wrong");
        feedback.textContent=correct?"Correct. Explain why in your own words.":"Try again. Trace one step at a time.";
        feedback.className="feedback "+(correct?"ok":"bad");
      });
    });
  });
  document.querySelectorAll('[id^="runbox"]').forEach((box,i)=>{
    const editor=box.querySelector("textarea"), out=box.querySelector("pre");
    const original=editor.defaultValue;
    editor.setAttribute("aria-label","Python example "+(i+1));
    editor.rows=Math.min(16, Math.max(4,original.split("\\n").length+1));
    out.setAttribute("role","status");
    box.querySelector(".trace").onclick=()=>{
      out.textContent=editor.value===original?traces[i]:"This draft differs from the example. Save the .py file to check your edits in Python, or undo your changes to see the original trace.";
    };
    editor.oninput=()=>out.textContent="Edited draft. Save your work before leaving.";
    box.querySelector(".saveCode").onclick=()=>download("lesson_"+lesson+"_"+(i+1)+".py",editor.value);
  });
})();
"""
DEEP_TIMER = """<div class="card" id="timerCard">
    <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">
      <span class="timer" id="timer">00:00</span>
      <button class="btn" id="startBtn">Start 30-minute timer</button>
      <button class="btn ghost" id="resetBtn">Reset</button>
      <span class="hint" id="timerNote">Not started.</span>
    </div>
  </div>
  <div class="nojs" id="nojs" style="display:none">
    JavaScript is off. The checks won't run. Read on; the content is complete without it.
  </div>"""
TRACE_NOTE = ('  <p>Show example output reveals a checked trace of the original code. To try changes, '
              'save your .py copy and run it with local Python or trace it on paper. Save drafts and '
              'your exit ticket before leaving. Nothing is submitted automatically.</p>')
EXIT_CARD = """  <div class="card">
    <textarea id="exit" style="width:100%;min-height:70px;font-family:monospace;border:1px solid var(--line);border-radius:8px;padding:10px"
      placeholder="My answer..."></textarea>
    <button class="btn" id="saveExit">Save exit ticket</button>
  </div>"""


def rich(s):
    """Inline Markdown for deep lessons: code spans, bold, italics and links."""
    codes=[]
    def stash(m):
        codes.append('<code>'+escape(m.group(1),quote=False)+'</code>')
        return '\x00%d\x00'%(len(codes)-1)
    out=escape(re.sub(r'`([^`]+)`',stash,s),quote=False)
    out=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',out)
    out=re.sub(r'(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])',r'<em>\1</em>',out)
    out=re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',r'<a href="\2">\1</a>',out)
    return re.sub('\x00(\\d+)\x00',lambda m:codes[int(m.group(1))],out)


def course_dates(html):
    """Fill in {date:homework-HW-004} and similar with the calendar's date. The dashboard
    finds each one by its item id and shows the student's own date instead."""
    dates={r['id']:date.fromisoformat(r['date']) for r in read_schedule()}
    def show(match):
        ident=match.group(1)
        kind,item=ident.split('-',1)
        if kind in ('lab','quiz'):item='%s-%02d'%(kind.upper(),int(item.split('-')[1]))
        day=dates[ident]
        return f'<span class="when" data-date="{item}">{day:%a %b} {day.day}{match.group(2) or ""}</span>'
    return re.sub(r'\{date:([\w-]+)\}(, 11:59 p\.m\. CT)?',show,html)


def deep_blocks(source):
    """Split a deep lesson body into fenced blocks and blank-line paragraphs."""
    blocks=[]
    for part in re.split(r'(^```[a-z]*\n.*?^```$)',source.strip(),flags=re.M|re.S):
        if part.startswith('```'):blocks.append(part)
        elif part.strip():blocks.extend(b for b in part.strip().split('\n\n') if b.strip())
    return blocks


def deep_quiz(block,number):
    lines=block[8:-4].split('\n')
    opts=[];why=''
    for line in lines[1:]:
        if line.startswith('? '):why=f' data-why="{escape(line[2:].replace("`",""),quote=True)}"';continue
        if line[:2] not in ('- ','* '):raise ValueError(line)
        mark=' data-correct="1"' if line[0]=='*' else ''
        opts.append(f'      <span class="opt"{mark}>{rich(line[2:])}</span>')
    if sum('data-correct' in o for o in opts)!=1:raise ValueError('Expected one correct option: '+lines[0])
    return (f'    <div class="q" data-q="q={number}"{why}>\n      <p>{rich(lines[0])}</p>\n'
            +'\n'.join(opts)+'\n      <div class="feedback"></div>\n    </div>')


def deep_runbox(code,count):
    suffix='' if count==1 else str(count)
    return f"""    <div id="runbox{suffix}">
      <textarea spellcheck="false">{escape(code,quote=False)}</textarea>
      <div style="margin:8px 0"><button class="btn trace">Show example output</button> <button class="btn ghost saveCode">Save .py</button></div>
      <pre id="runout{suffix}" style="background:#0d1117">Predict the output first.</pre>
    </div>"""


def deep_table(block):
    rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in block.split('\n')]
    rows=[r for r in rows if not all(set(c)<=set('-: ') for c in r)]
    out=['    <tr>'+''.join(f'<th>{rich(c)}</th>' for c in rows[0])+'</tr>']
    out+=['    <tr>'+''.join(f'<td>{rich(c)}</td>' for c in r)+'</tr>' for r in rows[1:]]
    return '  <table>\n'+'\n'.join(out)+'\n  </table>'


def render_deep(source,row):
    """Render a lesson in the Pack 1-4 format: predictions, checked runboxes and an exit ticket."""
    number=row['id'][-3:]
    n=int(number)
    heading=row['item'].split(' — ',1)[1]
    day=date.fromisoformat(row['date'])
    day=day.strftime('%a %b ')+str(day.day)+day.strftime(', %Y')
    front,body=source.split('\n---\n',1)
    meta=dict(line.split(': ',1) for line in front.strip().split('\n')[1:])
    blocks=deep_blocks(body)
    title,url=blocks.pop().split(' | ')
    if not url.startswith('https://docs.python.org/'):raise ValueError(url)
    html=[];traces=[];quizzes=0;timer=False;exit_open=False;exits=0
    i=0
    while i<len(blocks):
        block=blocks[i]
        if block.startswith('## '):
            if exit_open:html.append(EXIT_CARD);exits+=1;exit_open=False
            if not timer:html+=[TRACE_NOTE,'  '+DEEP_TIMER];timer=True
            html.append('  <h2>'+rich(block[3:])+'</h2>')
            exit_open='Exit ticket' in block
        elif block.startswith('```python\n'):
            html.append('<pre>'+escape(block[10:-4],quote=False)+'</pre>')
        elif block.startswith('```runbox\n'):
            following=blocks[i+1] if i+1<len(blocks) else ''
            if not following.startswith('```output\n'):raise ValueError('A runbox needs its checked output')
            traces.append(following[10:-4]+'\n')
            html.append(deep_runbox(block[10:-4],len(traces)))
            i+=1
        elif block.startswith('```quiz\n'):
            quizzes+=1
            html.append(deep_quiz(block,quizzes))
        elif block.startswith('```'):
            raise ValueError(block.split('\n',1)[0])
        elif block.startswith('- '):
            html.append('  <ul>\n'+'\n'.join('    <li>'+rich(l[2:])+'</li>' for l in block.split('\n'))+'\n  </ul>')
        elif block.startswith('|'):
            html.append(deep_table(block))
        else:
            text=' '.join(block.split('\n'))
            if text.startswith('**Recall · 2 minutes** '):
                html.append('  '+recall_card(rich(text[23:]),rich(meta['recall-answer']),json.loads(meta['recall-check'])))
            else:html.append('  <p>'+rich(text)+'</p>')
        i+=1
    if exit_open:html.append(EXIT_CARD);exits+=1
    if not any('id="recallCard"' in h for h in html):raise ValueError('Expected a recall card')
    if not traces or exits!=1 or quizzes<6:
        raise ValueError('Expected a runbox, at least six predictions and one exit ticket')
    where='Warm-up · Lesson 000' if n==0 else f'Pack {(n-1)//3+1} · Lesson {number}'
    part='' if n==0 else f' <span class="badge">class {(n-1)%3+1} of 3</span>'
    content=course_dates('\n'.join(html))
    script=DEEP_SCRIPT.replace('NUMBER',number).replace('TRACES',json.dumps(traces).replace('</','<\\/'))
    if any(' data-why="' in h for h in html):script+=WHY_SCRIPT
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>L{number} · {escape(heading)}</title>
<style>{DEEP_STYLE}</style>
</head>
<body>
<div class="wrap">
  <p class="meta">Python University · {where} · <span class="badge">30 min</span>{part}</p>
  <h1>Lesson {number}: {escape(heading)}</h1>
  <p><a href="{'README.md' if n>=2 else '../week_01/README.md'}">Pack readings and assignments</a> · <a href="lesson_{number}_printable.html">Print lesson</a> · <a href="../../dashboard/index.html">Study desk</a></p>
  <p><span class="when" id="lessonDate">{day}, 8:30–9:00 p.m. CT</span>. Prerequisites: {rich(meta['prereq'])} <strong>Open-book. Predict first and trace each example.</strong></p>
{content}
  <p class="meta">Further reading · <a href="{escape(url,quote=True)}">{escape(title)}</a></p>
</div>

<script>
{script}{RECALL_SCRIPT}</script>
</body></html>
'''


def render(source,row):
    if source.startswith('---\nformat: deep\n'):return render_deep(source,row)
    number=row['id'][-3:]
    pack=f'{(int(number)-1)//3+1:02}'
    heading=row['item'].split(' — ',1)[1]
    day=date.fromisoformat(row['date']).strftime('%A, %b %d, %Y')
    blocks = []
    for part in re.split(r'(^```python\n.*?^```$)', source.strip(), flags=re.M | re.S):
        if part.startswith('```python\n'):
            blocks.append(part)
        elif part.strip():
            blocks.extend(part.strip().split('\n\n'))
    title,url=blocks.pop().split(' | ')
    if not url.startswith('https://docs.python.org/'):raise ValueError(url)
    body=[]
    for block in blocks:
        if block.startswith('## '):body.append('<h2>'+inline(block[3:])+'</h2>')
        elif block.startswith('```python\n') and block.endswith('\n```'):
            body.append('<pre>'+escape(block[10:-4],quote=False)+'</pre>')
        else:body.append('<p>'+inline(block)+'</p>')
    if len([p for p in body if p.startswith('<h2>')])!=6 or 'Exit ticket' not in body[-2]:
        raise ValueError('Expected six lesson sections ending in an exit ticket')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>L{number} · {escape(heading)}</title><style>{STYLE}</style></head>
<body>
<header id="timerCard"><b>PYTHON UNIVERSITY / {pack}</b><strong id="clock">30:00</strong><button id="start">Start</button><button id="reset">Reset</button></header>
<main>
<h1>L{number} · {escape(heading)}</h1>
<p>{day} · 8:30–9:00 p.m. CT · 30 minutes</p>
<p><small>Work offline. Set a 30-minute timer. Predict each result before running the example in a local Python file or tracing it on paper. All examples use fictional data.</small></p>
{chr(10).join(body)}
<p>Save your answer as <code>lesson_{number}_exit.txt</code>. Keep a copy before leaving this page.</p>
<textarea id="exit" aria-label="Exit ticket answer" rows="4"></textarea>
<button id="save">Download exit ticket</button>
<footer><p>Further reading · <a href="{escape(url,quote=True)}">{escape(title)}</a></p>
<a href="README.md">Pack guide</a> · <a href="../../dashboard/index.html">Study desk</a></footer>
</main><script>{TIMER.replace('NUMBER',number)}</script></body></html>
'''


RECALL_SCRIPT = """
(() => {
  const card = document.getElementById("recallCard");
  if (!card) return;
  const box = document.getElementById("recallAnswer"), feedback = document.getElementById("recallFeedback");
  const key = document.getElementById("recallKey"), checks = JSON.parse(card.dataset.keys);
  document.getElementById("checkRecall").addEventListener("click", () => {
    const answer = box.value.trim();
    if (!answer) {
      feedback.textContent = "Type your answer first, then check it.";
      feedback.className = "feedback bad";
      box.focus();
      return;
    }
    const correct = checks.every(pattern => new RegExp(pattern, "i").test(answer));
    feedback.textContent = correct
      ? "Correct. Compare your wording with the model answer below."
      : "Not quite. Read the model answer below and reread the previous lesson if it surprises you.";
    feedback.className = "feedback " + (correct ? "ok" : "bad");
    key.hidden = false;
  });
})();
"""


# Pages whose quizzes carry a "? why" line show that reason after a correct pick.
WHY_SCRIPT='''document.querySelectorAll(".q[data-why]").forEach(q=>q.addEventListener("click",()=>{
  const f=q.querySelector(".feedback");
  if(f&&f.classList.contains("ok"))f.textContent="Correct. "+q.dataset.why;
}));
'''

def recall_card(question, answer, checks):
    """A typed recall answer with a self-check: every pattern in checks must match."""
    for pattern in checks:re.compile(pattern)
    keys=escape(json.dumps(checks),quote=True)
    return f'''<div class="card" id="recallCard" data-keys="{keys}">
    <p><label for="recallAnswer"><strong>Recall · 2 minutes</strong> {question}</label></p>
    <textarea id="recallAnswer" rows="3" style="width:100%;font-family:monospace;border:1px solid var(--line);border-radius:8px;padding:10px" placeholder="Type your answer before checking..."></textarea>
    <button class="btn" id="checkRecall">Check my answer</button>
    <div class="feedback" id="recallFeedback" role="status"></div>
    <p id="recallKey" hidden><strong>Model answer:</strong> {answer}</p>
  </div>'''


if __name__=='__main__':
    from packs import PACKS
    for value in (sys.argv[1:] or range(13,3*len(PACKS)+1)):
        number=f'{int(value):03}'
        rows=read_schedule()
        if number=='000':
            # Lesson 000 is the unscheduled orientation before Lesson 001.
            first=next(r for r in rows if r['id']=='class-L001')
            row=dict(first,id='class-L000',item='L000 — Your first Python program')
        else:
            row=next(r for r in rows if r['id']=='class-L'+number)
        src=ROOT/'lessons/src'/f'class_{number}.md'
        target=(ROOT/'lessons'/f'lesson_{number}'/'index.html' if int(number)<2 else
                ROOT/'lessons'/f'week_{(int(number)-1)//3+1:02}'/f'class_{number}.html')
        content=render(src.read_text(),row)
        if target.exists() and target.read_text()==content:continue
        temp=target.with_suffix('.rendering')
        with temp.open('x') as out:out.write(content)
        assert temp.read_text()==content
        temp.replace(target)
