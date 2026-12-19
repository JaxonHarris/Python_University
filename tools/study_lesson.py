"""Render reviewed lesson notes as portable, timed handouts."""
from datetime import date
from html import escape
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


def render(source,row):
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


if __name__=='__main__':
    from packs import PACKS
    for value in (sys.argv[1:] or range(13,3*len(PACKS)+1)):
        number=f'{int(value):03}'
        row=next(r for r in read_schedule() if r['id']=='class-L'+number)
        src=ROOT/'lessons/src'/f'class_{number}.md'
        target=ROOT/'lessons'/f'week_{(int(number)-1)//3+1:02}'/f'class_{number}.html'
        content=render(src.read_text(),row)
        if target.exists() and target.read_text()==content:continue
        temp=target.with_suffix('.rendering')
        with temp.open('x') as out:out.write(content)
        assert temp.read_text()==content
        temp.replace(target)
