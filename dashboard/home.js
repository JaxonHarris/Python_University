'use strict';
/* Course home: reads the published schedule (course.js) and the file list (docs.js).
   Nothing is stored: dates come from the calendar, real progress lives in the study desk. */
(()=>{
const $=id=>document.getElementById(id);
const rows=COURSE.rows, names=COURSE.names;
const files=typeof DOCS==='object'?new Set(DOCS.files):null;
const docs=typeof DOCS==='object'?DOCS.docs:{};
const has=path=>!files||files.has(path);
const href=path=>path.endsWith('.md')?'read.html#'+path:path;
const TZ='America/Chicago';
const today=new Date().toLocaleDateString('en-CA',{timeZone:TZ});
const shortDate=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',timeZone:'UTC'});
const range=(a,b)=>{
  const f=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-US',{month:'short',day:'numeric',year:a.slice(0,4)===b.slice(0,4)?undefined:'numeric',timeZone:'UTC'});
  return f(a)+' – '+f(b);
};
const KINDS={class:'Lesson',homework:'Homework',lab:'Lab',quiz:'Quiz'};
const STAGES=[
  {n:1,title:'Foundations',packs:[1,4],cert:'PCEP'},
  {n:2,title:'Core Python',packs:[5,13],cert:'PCAP'},
  {n:3,title:'Professional 1',packs:[14,21],cert:'PCPP1'},
  {n:4,title:'Professional 2',packs:[22,30],cert:'PCPP2'},
  {n:5,title:'Systems & capstone',packs:[31,49],cert:'Capstone'},
];
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;};

function packOf(row){
  const m=/week_(\d+)/.exec(row.path||'');
  if(m)return +m[1];
  return /lesson_00[01]/.test(row.path||'')?1:0;
}
const stageOf=pack=>STAGES.find(s=>pack>=s.packs[0]&&pack<=s.packs[1]);
const packs=new Map();
rows.forEach(r=>{const p=packOf(r);if(!p)return;if(!packs.has(p))packs.set(p,[]);packs.get(p).push(r);});
const label=r=>r.item.replace(/\s+—\s+/,' · ');

function itemLink(r){
  if(r.path&&has(r.path)){
    const a=el('a',null,label(r));a.href=href(r.path);return a;
  }
  const s=el('span','off',label(r));s.title='This file is not in this copy of the course yet.';return s;
}
function itemRow(r,withPack){
  const li=el('li');
  if(r.date===today)li.className='today';
  li.append(el('span','tag '+(has(r.path)?r.type:'missing'),KINDS[r.type]||r.type));
  li.append(itemLink(r));
  let when=shortDate(r.date)+' · '+r.workload;
  if(r.deadline)when+=' · due 11:59 p.m. CT';
  if(withPack){const p=packOf(r);when='Pack '+p+' · '+names[p-1]+' · '+when;}
  if(!has(r.path))when+=' · not in this copy yet';
  li.append(el('span','when',when));
  return li;
}

/* ---------- Hero: up next ---------- */
const upcoming=rows.filter(r=>r.date>=today);
const nextClass=upcoming.find(r=>r.type==='class')||rows.filter(r=>r.type==='class').at(-1);
$('today').textContent=new Date().toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',timeZone:TZ});
if(nextClass){
  $('nextTitle').textContent=label(nextClass);
  const pack=packOf(nextClass);
  $('nextWhen').textContent=(nextClass.date===today?'Today':shortDate(nextClass.date))+' · 8:30–9:00 p.m. CT · Pack '+pack+' · '+names[pack-1];
  if(has(nextClass.path)){$('heroOpen').href=href(nextClass.path);$('heroOpen').textContent=(nextClass.date===today?'Open today’s lesson':'Open next lesson')+' →';}
}
const soon=upcoming.slice(0,6);
soon.forEach(r=>{
  const li=el('li');li.append(el('span','tag',KINDS[r.type]));
  li.append(itemLink(r));li.append(el('small',null,r.date===today?'Today':shortDate(r.date)));
  $('week').append(li);
});
if(!soon.length)$('week').append(el('li',null,'The calendar is complete. Congratulations!'));

/* ---------- Stage tabs ---------- */
const currentPack=nextClass?packOf(nextClass):1;
const currentStage=stageOf(currentPack).n;
let stage=currentStage, kind='', open=new Set([currentPack]);
STAGES.forEach(s=>{
  const b=el('button','stage-tab');b.setAttribute('role','tab');b.id='tab'+s.n;b.setAttribute('aria-controls','stagePanel');
  const stageRows=rows.filter(r=>{const p=packOf(r);return p>=s.packs[0]&&p<=s.packs[1];});
  b.append(el('b',null,'Stage '+s.n+' · '+s.title));
  b.append(el('small',null,'Packs '+s.packs[0]+'–'+s.packs[1]+' · '+s.cert));
  if(stageRows.length)b.append(el('small',null,range(stageRows[0].date,stageRows.at(-1).date)));
  if(s.n===currentStage)b.append(el('span','now','NOW'));
  b.onclick=()=>{stage=s.n;render();};
  b.onkeydown=e=>{
    const step={ArrowRight:1,ArrowLeft:-1}[e.key];if(!step)return;
    e.preventDefault();stage=(stage-1+step+5)%5+1;render();$('tab'+stage).focus();
  };
  $('stages').append(b);
});

/* ---------- Type chips ---------- */
[['','Everything'],['class','Lessons'],['homework','Homework'],['lab','Labs'],['quiz','Quizzes']].forEach(([value,text])=>{
  const c=el('button','chip',text);c.dataset.kind=value;
  c.onclick=()=>{kind=value;render();};
  $('kinds').append(c);
});

/* ---------- Stage extras (midterms, projects, practice exams) ---------- */
const NICE={'README.md':'Workshops guide','midterm.html':'Cumulative midterm','project.md':'Portfolio project','exam.md':'Timed practice exam guide',
  'drills.html':'Practice exercises','verification.md':'Objective checks','final.html':'Cumulative final','internal.html':'Internal professional exam'};
function docTitle(path){
  const text=docs[path];if(!text)return null;
  const m=/^#\s+(.+)$/m.exec(text);return m?m[1].replace(/[*`]/g,'').trim():null;
}
function extrasFor(n){
  const dir='lessons/stage_0'+n+'/';
  const list=files?[...files].filter(f=>f.startsWith(dir)&&/\.(md|html)$/.test(f)):[];
  const name=f=>f.slice(dir.length);
  const rank=f=>{const i=Object.keys(NICE).indexOf(name(f));return i<0?99:i;};
  return list.map(f=>{
    const base=name(f);
    let title=NICE[base];
    const form=/^(pcep|pcap|pcpp1|pcpp2)_([abc])\.html$/.exec(base);
    if(form)title=form[1].toUpperCase()+' practice form '+form[2].toUpperCase()+' · timed';
    title=title||docTitle(f)||base;
    return {path:f,title,rank:rank(f)};
  }).sort((a,b)=>a.rank-b.rank||a.title.localeCompare(b.title,undefined,{numeric:true}));
}

/* ---------- Render ---------- */
const matches=(r,q)=>!q||(r.item+' '+r.notes+' '+names[packOf(r)-1]+' pack '+packOf(r)).toLowerCase().includes(q);
function render(){
  const q=$('q').value.trim().toLowerCase();
  document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.kind===kind)));
  document.querySelectorAll('.stage-tab').forEach((b,i)=>{
    b.setAttribute('aria-selected',String(i+1===stage));b.tabIndex=i+1===stage?0:-1;
  });
  const searching=!!q;
  $('stagePanel').hidden=searching;$('results').hidden=!searching;
  if(searching){
    const found=rows.filter(r=>packOf(r)&&(!kind||r.type===kind)&&matches(r,q));
    $('results').replaceChildren();
    if(!found.length){$('results').append(el('p','empty','Nothing matches “'+q+'”. Try a topic like “files” or a lesson number like “L012”.'));return;}
    const ul=el('ul','items');found.slice(0,80).forEach(r=>ul.append(itemRow(r,true)));
    $('results').append(ul);
    if(found.length>80)$('results').append(el('p','empty','Showing the first 80 of '+found.length+'. Add another word to narrow it down.'));
    return;
  }
  const s=STAGES[stage-1];
  $('packs').replaceChildren();
  for(let p=s.packs[0];p<=s.packs[1];p++){
    const list=(packs.get(p)||[]).filter(r=>!kind||r.type===kind);
    const card=el('article','pack'+(p===currentPack?' current':''));
    const isOpen=open.has(p);if(isOpen)card.dataset.open='';
    const head=el('button');head.setAttribute('aria-expanded',String(isOpen));
    const all=packs.get(p)||[];
    const title=el('div');title.append(el('h3',null,names[p-1]));
    title.append(el('small',null,all.length?range(all[0].date,all.at(-1).date)+(p===currentPack?' · you are here':''):''));
    head.append(el('span','num',String(p).padStart(2,'0')),title,el('span','chev','›'));
    head.onclick=()=>{open.has(p)?open.delete(p):open.add(p);render();};
    card.append(head);
    if(isOpen){
      const ul=el('ul','items');list.forEach(r=>ul.append(itemRow(r)));
      if(!list.length)ul.append(el('li','empty','Nothing of this type in this pack.'));
      card.append(ul);
      const links=el('div','pack-links');
      const guide='lessons/week_'+String(p).padStart(2,'0')+'/README.md';
      if(has(guide)){const a=el('a',null,'Pack guide →');a.href=href(guide);links.append(a);}
      if(COURSE.decks[String(p).padStart(2,'0')]){const a=el('a',null,'Flashcards →');a.href='dashboard/index.html#review';links.append(a);}
      if(links.childNodes.length)card.append(links);
    }
    $('packs').append(card);
  }
  const extras=extrasFor(stage);
  $('extras').replaceChildren();$('extras').hidden=!extras.length;
  if(extras.length){
    $('extras').append(el('h3',null,'Stage '+stage+' exams, projects and practice'));
    const ul=el('ul');
    extras.forEach(x=>{const li=el('li');const a=el('a',null,x.title);a.href=href(x.path);li.append(a);ul.append(li);});
    $('extras').append(ul);
  }
}
$('q').addEventListener('input',render);
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&document.activeElement.tagName!=='INPUT'&&document.activeElement.tagName!=='TEXTAREA'){e.preventDefault();$('q').focus();}
});
render();
})();
