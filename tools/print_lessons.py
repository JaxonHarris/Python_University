"""Make script-free, single-file classroom handouts from the offline lesson pages."""
from html.parser import HTMLParser
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
STYLE = """
@page{margin:17mm}
body{color:#152e29;max-width:46rem;margin:auto;padding:1rem;font:12pt/1.42 Georgia,serif}
h1,h2,h3{break-after:avoid;line-height:1.15}h2{margin-top:1.4em}
header,small{font:10pt system-ui;color:#384944}
header{padding-bottom:.6em;border-bottom:1px solid}
p,li{orphans:3;widows:3}a{color:inherit;overflow-wrap:anywhere}
pre,code{font:10pt/1.4 monospace;overflow-wrap:anywhere}
pre{border-left:2px solid #698079;padding:.6em;white-space:pre-wrap}
table{border-collapse:collapse;font-size:10pt}td,th{padding:5px;border:1px solid #84928e}
tr,.q,.write{break-inside:avoid}.opt{display:block;padding:.18em}
.opt:before{content:'○  '}.write{height:6em;border-bottom:1px solid #84928e}
@media print{body{margin:0;padding:0;max-width:none}}
"""


class Handout(HTMLParser):
    def __init__(self):
        super().__init__()
        self.body=False
        self.skip=[]
        self.parts=[]
        self.box=None

    def handle_starttag(self,tag,attrs):
        attr=dict(attrs)
        if tag=='body':
            self.body=True
            return
        if not self.body:return
        if self.skip:
            if tag==self.skip[-1]:self.skip.append(tag)
            return
        if tag in ('script','button','style','noscript') or attr.get('id') in ('timerCard','nojs','runout','recallKey') or re.fullmatch(r'runout\d+',attr.get('id') or '') or attr.get('class')=='feedback':
            self.skip.append(tag)
            return
        if tag=='textarea':
            self.box=[]
            return
        if tag=='a':
            self.parts.append('<a href="'+escape(attr.get('href',''),quote=True)+'">')
        elif attr.get('class') in ('q','opt'):
            self.parts.append('<'+tag+' class="'+attr['class']+'">')
        else:
            self.parts.append('<'+tag+'>')

    def handle_endtag(self,tag):
        if tag=='body':self.body=False
        if not self.body:return
        if self.skip:
            if tag==self.skip[-1]:self.skip.pop()
            return
        if tag=='textarea':
            text=''.join(self.box)
            self.parts.append('<pre>'+escape(text)+'</pre>' if text.strip() else '<div class="write"></div>')
            self.box=None
        else:
            self.parts.append('</'+tag+'>')

    def handle_data(self,text):
        if not self.body or self.skip:return
        if self.box is not None:self.box.append(text)
        else:self.parts.append(escape(text,quote=False))


def printable(src,number):
    parser=Handout()
    parser.feed(src.read_text())
    parser.close()
    content=''.join(parser.parts)
    if parser.skip or '<h1>' not in content or 'Exit ticket' not in content:
        raise ValueError(src)
    content=content.replace('then press <em>Run</em>', 'then trace each step on paper')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Python University · L{number} handout</title>
<style>{STYLE}</style></head>
<body><header>PYTHON UNIVERSITY &nbsp; / &nbsp; L{number} &nbsp; / &nbsp; 30 minutes</header>
<p><small>Set a timer. Circle predictions and trace code on paper wherever the lesson asks you to run it. Use a separate sheet for longer answers.</small></p>
{content}</body></html>
'''


if __name__=='__main__':
    from packs import PACKS
    for n in range(3*len(PACKS)+1):
        number=str(n).zfill(3)
        if n==1:continue  # Original handout is already authored separately.
        src=ROOT/'lessons'/('lesson_000/index.html' if n==0 else f'week_{(n-1)//3+1:02}/class_{number}.html')
        body=printable(src,number)
        dest=src.parent/f'lesson_{number}_printable.html'
        if dest.exists() and dest.read_text()==body:continue
        tmp=dest.with_suffix('.new')
        with tmp.open('x') as out:out.write(body)
        assert tmp.read_text()==body
        tmp.replace(dest)
