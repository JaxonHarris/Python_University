"""Build lessons/src/glossary.json from tools/glossary/terms.tsv.

Usage: python3 tools/glossary/build_glossary.py . tools/glossary/terms.tsv lessons/src/glossary.json
first_lesson = first lesson page whose text (or, for match=code terms, code) uses the term.
match=code means the dashboard should only wrap the term inside code spans.
"""
import csv,json,re,glob,sys,html
from html.parser import HTMLParser
ROOT=sys.argv[1]
CODE={'print()','int()','float()','str()','type()','input()','range()','len()','append()','open()','def','return','break','continue','None','Boolean','and / or / not','if statement','for loop','while loop','with','set','import','class','self','__init__','raise','assert','lambda','generator','random','try / except','pip','Git','JSON','CSV','key','sort','copy','call','run','trace','object','block','index','value','type','file','path','test','debug','module','function','method','float','string','integer','list','tuple','dictionary','loop','error','output','program','condition','comparison','operator','statement','expression','comment','variable','instance','attribute','argument','parameter','library','scope','slice','counter','remainder','precedence','syntax','keyword','exception','alias','algorithm','iterable','recursion','decorator','f-string','docstring','unpacking','assignment','concatenation','mutable','immutable','interactive prompt','floor division','short-circuit','Python file','infinite loop','base case','binary search','linear search','list comprehension','virtual environment','default argument','keyword argument','pseudocode','traceback','operand'}
# words too common in English prose: dashboard should wrap them only inside code spans
CODE_ONLY={'lock','process','retry','timeout','client','branch (Git)','handler','bytes','super()','nonlocal','async','virtual subclass','override','key function','and / or / not','if statement','for loop','while loop','with','set','import','class','self','raise','assert','lambda','random','try / except','break','continue','def','return','None','key','sort','copy','call','run','trace','object','block','index','value','type','file','path','test','debug','print()','open()','range()','len()','input()','int()','float()','str()','type()','append()','__init__','generator','pip','Git'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.c=[]; s.skip=0; s.code=0
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
        if t in('code','pre','textarea'): s.code+=1
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t in('code','pre','textarea'): s.code-=1
    def handle_data(s,d):
        if not s.skip: (s.c if s.code else s.o).append(d)
TOKENS={'and / or / not':[r'\band\b',r'\bor\b',r'\bnot\b'],'if statement':[r'\bif\b.*:'],'for loop':[r'\bfor\b.*\bin\b'],'while loop':[r'\bwhile\b'],
 'with':[r'\bwith\b'],'set':[r'\bset\(',r'\{\s*"[^"]*"\s*,'],'import':[r'\bimport\b'],'class':[r'\bclass\s+\w+'],'self':[r'\bself\b'],'raise':[r'\braise\b'],
 'assert':[r'\bassert\b'],'lambda':[r'\blambda\b'],'random':[r'\brandom\.'],'try / except':[r'\bexcept\b'],'break':[r'\bbreak\b'],'continue':[r'\bcontinue\b'],
 'def':[r'\bdef\b'],'return':[r'\breturn\b'],'None':[r'\bNone\b'],'print()':[r'print\('],'open()':[r'\bopen\('],'range()':[r'\brange\('],'len()':[r'\blen\('],
 'input()':[r'\binput\('],'int()':[r'\bint\('],'float()':[r'\bfloat\('],'str()':[r'\bstr\('],'type()':[r'\btype\('],'append()':[r'\.append\('],'__init__':[r'__init__'],
 'generator':[r'\byield\b'],'pip':[r'\bpip\b'],'Git':[r'\bgit\b']}
# Where the first plain-English use isn't the technical meaning, start later.
FIRST_OVERRIDE={'drift':62}
pages={};codes={}
for n in range(148):
    f=f'{ROOT}/lessons/lesson_{n:03}/index.html' if n<2 else f'{ROOT}/lessons/week_{(n-1)//3+1:02}/class_{n:03}.html'
    p=P(); p.feed(open(f).read()); pages[n]=' '.join(p.o); codes[n]=' '.join(p.c)
out=[]
for row in csv.reader(open(sys.argv[2]),delimiter='\t'):
    if not row: continue
    term,aliases,short,long,example=row
    al=[a for a in aliases.split('|') if a and a.lower()!=term.lower()]
    first=FIRST_OVERRIDE.get(term)
    if first is None and term in TOKENS:
        first=next((n for n in range(148) if any(re.search(t,codes[n]) for t in TOKENS[term])),None)
    for n in ([] if first is not None else range(148)):
        for w in [term]+al:
            w2=w.replace(' / ',' ')
            pat=r'(?<![\w.])'+re.escape(w2)+r'(?![\w])' if re.match(r'\w',w2) else re.escape(w2)
            if re.search(pat,pages[n]+' '+codes[n],re.I if w2.islower() and len(w2)>3 else 0):
                first=n;break
        if first is not None: break
    out.append({'term':term,'aliases':al,'short':short,'long':long,'example':example.replace('\\n','\n'),
                'first_lesson':f'L{(first if first is not None else 147):03}','match':'code' if term in CODE_ONLY else 'text'})
    if first is None: print('never seen:',term,file=sys.stderr)
out.sort(key=lambda d:d['term'].lower())
json.dump(out,open(sys.argv[3],'w'),indent=1,ensure_ascii=False)
print(len(out))
