'use strict';
/* Starter-file viewer: code.html?file=lessons/week_01/hw_002.py
   Shows homework, labs and other course .py files with highlighting, steps,
   and a Save .py button. Text comes from code-files.js (tools/build_course_home.py). */
(()=>{
const $=id=>document.getElementById(id);
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};
const esc=s=>s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KW='False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case';
const BUILTIN='print input len range int float str bool list dict set tuple open sorted sum min max enumerate zip isinstance type super round abs any all map filter repr';
const TOKEN=new RegExp([
  String.raw`(?<str>[rbfuRBFU]{0,2}(?:"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))`,
  String.raw`(?<com>#[^\n]*)`,
  String.raw`(?<kw>\b(?:${KW.split(' ').join('|')})\b)`,
  String.raw`(?<bi>\b(?:${BUILTIN.split(' ').join('|')})\b(?=\())`,
  String.raw`(?<num>\b\d[\d_]*(?:\.\d+)?\b)`,
  String.raw`(?<dec>^\s*@[\w.]+)`,
].join('|'),'gm');
function highlight(code){
  let out='',last=0;
  for(const m of code.matchAll(TOKEN)){
    out+=esc(code.slice(last,m.index));
    const kind=Object.keys(m.groups).find(k=>m.groups[k]!==undefined);
    let text=esc(m[0]);
    if(kind==='com')text=text.replace(/\b(TODO|ANSWER)\b/g,'<mark>$1</mark>');
    // Wrap each line separately so a multi-line string never breaks the line layout.
    out+=text.split('\n').map(t=>'<span class="t-'+kind+'">'+t+'</span>').join('\n');
    last=m.index+m[0].length;
  }
  return out+esc(code.slice(last));
}
const rows=COURSE.rows;
const shortDate=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',timeZone:'UTC'});

function show(){
  const path=new URLSearchParams(location.search).get('file')||decodeURIComponent(location.hash.slice(1));
  const code=CODE[path];
  const name=path.split('/').pop()||'file.py';
  $('raw').href=path;
  if(code===undefined){
    $('title').textContent='File not found';
    $('meta').textContent='This file is not in this copy of the course.';
    $('save').hidden=$('copy').hidden=true;$('code').firstChild.textContent='';
    return;
  }
  const row=rows.find(r=>r.path===path);
  const pack=/week_(\d+)/.exec(path), stage=/stage_0(\d)/.exec(path);
  const kind=row?{homework:'Homework',lab:'Saturday lab'}[row.type]||'Starter file':/check_lab/.test(name)?'Lab checker':/^test_/.test(name)?'Tests':'Starter file';
  $('kind').textContent=kind+(pack?' · Pack '+(+pack[1]):'')+(stage?' · Stage '+stage[1]:'');
  const title=row?row.item.replace(/\s+—\s+/,' · '):(code.match(/^#\s*(.+)$/m)||[])[1]||name;
  $('title').textContent=title;
  document.title=title+' · Python University';
  const meta=[];
  if(row){
    meta.push(row.deadline?'Due '+shortDate(row.date)+' by 11:59 p.m. CT':'Scheduled '+shortDate(row.date));
    meta.push(row.workload);
    if(row.notes)meta.push(row.notes);
  }
  $('meta').textContent=meta.join(' · ');
  // Crumbs
  const crumbs=$('crumbs');crumbs.replaceChildren();
  const add=(text,link)=>{if(crumbs.childNodes.length)crumbs.append(' / ');const n=link?el('a',null,text):el('span',null,text);if(link)n.href=link;crumbs.append(n);};
  add('Course home','index.html');
  if(pack)add('Pack '+(+pack[1])+' · '+COURSE.names[+pack[1]-1],'read.html?doc=lessons/week_'+pack[1]+'/README.md');
  if(stage)add('Stage '+stage[1],'read.html?doc=lessons/stage_0'+stage[1]+'/README.md');
  add(name);
  // Steps
  const checker=path.replace(/lab_(week_\d+)\.py$/,'check_lab_$1.py');
  const folder=row?'submissions/'+name.replace(/\.py$/,'')+'/':'a practice folder';
  const steps=[
    ['Save a copy',' with the button above into '+folder+'. Work only in the copy.'],
    ['Open it in your editor',' and complete each TODO. Predict before you run.'],
    ['Run it',' from Terminal: python3 '+name],
  ];
  if(checker!==path&&CODE[checker]!==undefined)steps.push(['Check your lab',' from the course folder: python3 '+checker+' (it lists each part as done, fix or to do).']);
  if(row)steps.push(['Mark it done',' here or on the course home when you’re finished.']);
  $('howto').replaceChildren(...steps.map(([b,t])=>{const li=el('li');li.append(el('b',null,b),t);return li;}));
  // Code
  $('code').firstChild.innerHTML=highlight(code);
  const n=code.replace(/\n$/,'').split('\n').length;
  $('code').style.setProperty('--gutter',String(n).length+1+'ch');
  $('code').dataset.lines=Array.from({length:n},(_,i)=>i+1).join('\n');
  $('fname').textContent=name;$('lines').textContent=n+' lines';
  // Buttons
  $('save').onclick=()=>{
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([code],{type:'text/x-python;charset=utf-8'}));
    a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
  };
  $('copy').onclick=()=>navigator.clipboard.writeText(code).then(()=>{$('copy').textContent='Copied ✓';setTimeout(()=>$('copy').textContent='Copy code',1500);},()=>{$('copy').textContent='Select the code to copy';});
  const done=$('done');done.hidden=!row;
  const paint=()=>{const on=row&&Progress.has(row.id);done.setAttribute('aria-pressed',String(!!on));done.textContent=on?'Done ✓':'Mark done';};
  done.onclick=()=>{Progress.toggle(row.id);paint();};
  const form=$('scoreForm');form.hidden=!row;
  const note=()=>{const g=row&&Progress.grade(row.id),n=row?Progress.attempts(row.id).length:0;
    $('scoreNote').textContent=g?'Grade '+Math.round(g.pct)+'%'+(n>1?' · latest '+Math.round(Progress.latest(row.id).pct)+'%':'')+'. Shown on the course home.':'Saved in this browser and shown on the course home.';};
  form.onsubmit=e=>{e.preventDefault();const v=Number($('scoreIn').value);if(!(v>=0&&v<=100))return;
    Progress.record(row.id,{pct:v,at:new Date().toISOString(),source:'manual'});$('scoreIn').value='';note();paint();};
  note();
  Progress.onchange=()=>{paint();note();};paint();
  // Pager: next and previous homework/lab in the schedule
  const work=rows.filter(r=>(r.type==='homework'||r.type==='lab')&&CODE[r.path]!==undefined);
  const at=work.findIndex(r=>r.path===path);
  $('pager').replaceChildren();
  const pageLink=(r,text)=>{const a=el('a','button ghost',text);a.href='code.html?file='+encodeURI(r.path);return a;};
  if(at>0)$('pager').append(pageLink(work[at-1],'← '+work[at-1].item.split(' — ')[0]));else $('pager').append(el('span'));
  if(at>=0&&at<work.length-1)$('pager').append(pageLink(work[at+1],work[at+1].item.split(' — ')[0]+' →'));
  window.scrollTo(0,0);
}
show();
})();
