'use strict';
/* Course home: reads the published schedule (course.js) and the file list (docs.js).
   Ticks you make are kept in this browser by progress.js; nothing is sent anywhere. */
(()=>{
const $=id=>document.getElementById(id);
const rows=COURSE.rows, names=COURSE.names;
const files=typeof DOCS==='object'?new Set(DOCS.files):null;
const docs=typeof DOCS==='object'?DOCS.docs:{};
const has=path=>!files||files.has(path);
const href=path=>path.endsWith('.md')?'read.html?doc='+encodeURI(path):/^lessons\/.+\.py$/.test(path)?'code.html?file='+encodeURI(path):path;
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
function tick(r){
  const b=el('button','tick','✓');b.type='button';
  const on=Progress.has(r.id);
  b.setAttribute('aria-pressed',String(on));
  b.setAttribute('aria-label',(on?'Done: ':'Mark done: ')+label(r));
  b.title=on?'Done. Click to undo.':'Mark done';
  b.onclick=()=>{Progress.toggle(r.id);refresh();const again=document.querySelector('[data-tick="'+r.id+'"]');if(again)again.focus();};
  b.dataset.tick=r.id;
  return b;
}
function itemRow(r,withPack){
  const li=el('li');
  if(r.date===today)li.classList.add('today');
  if(Progress.has(r.id))li.classList.add('done');
  li.append(tick(r));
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
const classes=rows.filter(r=>r.type==='class');
const calendarNext=rows.filter(r=>r.date>=today).find(r=>r.type==='class')||classes.at(-1);
let nextClass=calendarNext;
$('today').textContent=new Date().toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',timeZone:TZ});
function renderHero(){
  const tracking=Progress.count()>0;
  nextClass=tracking?classes.find(r=>!Progress.has(r.id)):calendarNext;
  $('upLabel').textContent=tracking?'Up next for you':'Up next on the calendar';
  $('week').replaceChildren();
  if(!nextClass){
    $('nextTitle').textContent='Every lesson is done. Congratulations!';
    $('nextWhen').textContent='Keep going with practice exams and the capstone in Stage 5.';
    $('heroOpen').href='#map';$('heroOpen').textContent='See the course map →';
  }else{
    $('nextTitle').textContent=label(nextClass);
    const pack=packOf(nextClass);
    const when=nextClass.date===today?'Today':'Scheduled '+shortDate(nextClass.date);
    $('nextWhen').textContent=when+' · Pack '+pack+' · '+names[pack-1];
    if(has(nextClass.path)){$('heroOpen').href=href(nextClass.path);$('heroOpen').textContent=(!tracking&&nextClass.date===today?'Open today’s lesson':'Open next lesson')+' →';}
  }
  // The list: what's left to do (when tracking) or what's on the calendar.
  const list=tracking?rows.filter(r=>!Progress.has(r.id)&&(!nextClass||r.date<=addDays(nextClass.date,7))).slice(0,6)
                     :rows.filter(r=>r.date>=today).slice(0,6);
  list.forEach(r=>{
    const li=el('li');li.append(el('span','tag',KINDS[r.type]));
    li.append(itemLink(r));
    const late=r.date<today&&!Progress.has(r.id);
    li.append(el('small',null,r.date===today?'Today':(late&&r.deadline?'Was due ':'')+shortDate(r.date)));
    $('week').append(li);
  });
  if(!list.length)$('week').append(el('li',null,'Nothing left on the list. Well done!'));
  // Pace and how to change the basis.
  const basis=$('basis');basis.replaceChildren();
  if(tracking){
    const behind=classes.filter(r=>r.date<today&&!Progress.has(r.id)).length;
    const ahead=classes.filter(r=>r.date>=today&&Progress.has(r.id)).length;
    const gap=behind?behind:-ahead;
    basis.append(el('span',null,'Based on what you’ve ticked done'+(gap>0?' · '+gap+' lesson'+(gap>1?'s':'')+' behind the calendar':gap<0?' · '+(-gap)+' lesson'+(gap<-1?'s':'')+' ahead of the calendar':' · right on schedule')+'.'));
    const reset=el('button',null,'Start over');reset.type='button';
    reset.onclick=()=>{if(reset.dataset.armed){Progress.clear();refresh();}else{reset.dataset.armed='1';reset.textContent='Click again to clear all ticks';}};
    basis.append(reset);
  }else{
    basis.append(el('span',null,Progress.available?'Tick lessons done in the course map to follow your own pace.':'This browser can’t remember ticks, so this follows the calendar.'));
  }
}
const addDays=(d,n)=>{const t=new Date(d+'T12:00:00Z');t.setUTCDate(t.getUTCDate()+n);return t.toISOString().slice(0,10);};
renderHero();

/* ---------- Stage tabs ---------- */
let currentPack=nextClass?packOf(nextClass):49;
const currentStage=stageOf(currentPack).n;
let stage=currentStage, kind='', open=new Set([currentPack]);
STAGES.forEach(s=>{
  const b=el('button','stage-tab');b.setAttribute('role','tab');b.id='tab'+s.n;b.setAttribute('aria-controls','stagePanel');
  const stageRows=rows.filter(r=>{const p=packOf(r);return p>=s.packs[0]&&p<=s.packs[1];});
  b.append(el('b',null,'Stage '+s.n+' · '+s.title));
  b.append(el('small',null,'Packs '+s.packs[0]+'–'+s.packs[1]+' · '+s.cert));
  if(stageRows.length)b.append(el('small',null,range(stageRows[0].date,stageRows.at(-1).date)));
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
    const finished=all.filter(r=>Progress.has(r.id)).length;
    if(finished){
      const m=el('div','packmeter'),bar=el('div','meter'),fill=el('i');
      fill.style.width=Math.round(100*finished/all.length)+'%';bar.append(fill);
      m.append(bar,el('span',null,finished+' of '+all.length+' done'));title.append(m);
    }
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
/* ---------- Your progress: pace, grades and what to review ---------- */
const WEIGHTS={homework:15,quiz:10,lab:20,midterm:15,project:15,final:15,capstone:10};
const CAT_NAMES={homework:'Homework',quiz:'Quizzes',lab:'Labs',midterm:'Midterms',project:'Projects',final:'Final',capstone:'Capstone'};
const MASTERY=85;
const EXTRA=[...[1,2,3,4,5].map(n=>({id:'midterm-S'+n,type:'midterm',item:'Stage '+n+' midterm',path:'lessons/stage_0'+n+'/midterm.html'})),
  ...[1,2,3,4].map(n=>({id:'project-S'+n,type:'project',item:'Stage '+n+' portfolio project',path:'lessons/stage_0'+n+'/project.md'})),
  {id:'capstone',type:'capstone',item:'Stage 5 capstone',path:'lessons/stage_05/project.md'},
  {id:'final',type:'final',item:'Cumulative final',path:'lessons/stage_05/final.html'}];
const byId=new Map([...rows,...EXTRA].map(r=>[r.id,r]));
const catOf=id=>(byId.get(id)||{}).type;
const pctText=n=>Math.round(n)+'%';

// Which lessons teach a quiz skill: match the skill name against lesson titles and notes.
const SYN={mapping:'dictionaries',iteration:'loops',growth:'big probe',records:'tuples unpacking',copying:'copies aliases',
  text:'unicode',protocols:'interfaces structural',testing:'tests',initializers:'instances',identity:'independent histories',
  special:'readable length',lookup:'multiple inheritance',clean:'validated reports',hooks:'subclass hooks',command:'command-line arguments',
  pipeline:'def',conversion:'errors',names:'variables',branches:'decisions validation',comparisons:'comparisons boolean'};
const STOP=new Set(['and','the','with','of','to','a','in','vs','by']);
const stems=text=>new Set(text.toLowerCase().replace(/[^a-z\s-]/g,' ').split(/[\s-]+/).filter(w=>w.length>2&&!STOP.has(w)).map(w=>w.slice(0,6)));
function lessonsFor(skill,pack){
  const pool=(packs.get(pack)||[]).filter(r=>r.type==='class');
  let words=skill;
  skill.toLowerCase().split(/\W+/).forEach(w=>{if(SYN[w])words+=' '+SYN[w];});
  const want=stems(words);
  const scored=pool.map(r=>({r,n:[...stems(r.item+' '+(r.notes||''))].filter(w=>want.has(w)).length}));
  const best=Math.max(0,...scored.map(x=>x.n));
  return best?scored.filter(x=>x.n===best).map(x=>x.r):pool;
}
function lessonLinks(list){
  const box=el('div','links');
  list.forEach(r=>{const a=el('a',null,'Review '+label(r)+' →');a.href=href(r.path);box.append(a);});
  return box;
}

function renderPace(){
  const box=$('pace');box.replaceChildren(el('h3',null,'Staying on track'));
  const tracking=Progress.count()>0;
  const classes=rows.filter(r=>r.type==='class');
  const dueLessons=classes.filter(r=>r.date<today);
  const missed=dueLessons.filter(r=>!Progress.has(r.id));
  const overdue=rows.filter(r=>r.type!=='class'&&r.date<today&&!Progress.has(r.id));
  const status=el('div','status');
  if(!tracking){
    status.classList.add('idle');
    status.append(el('span',null,dueLessons.length+' lessons are on the calendar before today. Tick the ones you’ve finished and this panel will tell you whether you’re on track.'));
    box.append(status);
  }else{
    const behind=missed.length;
    status.classList.add(behind===0&&!overdue.length?'good':behind<=3?'warn':'bad');
    status.append(el('b',null,behind===0?'✓':String(behind)));
    status.append(el('span',null,behind===0?(overdue.length?'Lessons are up to date, but some work is still open.':'You’re on track. Keep it up!'):
      'lesson'+(behind>1?'s':'')+' behind the calendar. Catch up with the oldest first.'));
    box.append(status);
  }
  const todo=[...missed.slice(0,4),...overdue.slice(0,6)].sort((a,b)=>a.date.localeCompare(b.date)).slice(0,6);
  if(tracking&&todo.length){
    box.append(el('p',null,'Catch up on these:'));
    const ul=el('ul','list');
    todo.forEach(r=>{const li=el('li');li.append(tick(r),itemLink(r));li.append(el('small',r.deadline?'late':null,(r.deadline?'was due ':'')+shortDate(r.date)));ul.append(li);});
    box.append(ul);
  }
  // Coming up: the next dated work, so the dates are always in view.
  const next=rows.filter(r=>r.date>=today&&!Progress.has(r.id)).slice(0,4);
  if(next.length){
    box.append(el('p',null,'Coming up:'));
    const ul=el('ul','list');
    next.forEach(r=>{const li=el('li');li.append(tick(r),itemLink(r));li.append(el('small',null,(r.deadline?'due ':'')+(r.date===today?'today':shortDate(r.date))));ul.append(li);});
    box.append(ul);
  }
  const last=classes.at(-1);
  if(last)box.append(el('p','quiet-note','Last lesson on the calendar: '+shortDate(last.date)+'. Finish the remaining labs and quizzes on the Saturdays after it.'));
}

function renderGrades(){
  const box=$('grades');box.replaceChildren(el('h3',null,'Your grades'));
  const ids=Progress.scored();
  const cats={};
  ids.forEach(id=>{const c=catOf(id);if(!c||!WEIGHTS[c])return;const g=Progress.grade(id);(cats[c]=cats[c]||[]).push(g.pct);});
  const used=Object.keys(cats);
  if(!used.length){
    box.append(el('p',null,'No scores yet. Finish a quiz and its score appears here automatically. Add homework, lab, midterm and project scores below.'));
  }else{
    const weight=used.reduce((t,c)=>t+WEIGHTS[c],0);
    const overall=used.reduce((t,c)=>t+WEIGHTS[c]*cats[c].reduce((a,b)=>a+b,0)/cats[c].length,0)/weight;
    const big=el('div','bigrade');big.append(el('b',null,pctText(overall)),el('span',null,'running grade from '+ids.length+' score'+(ids.length>1?'s':'')+', using the syllabus weights'));
    box.append(big);
    const grid=el('div','cats');
    Object.keys(WEIGHTS).forEach(c=>{
      const list=cats[c];
      grid.append(el('span',null,CAT_NAMES[c]+' · '+WEIGHTS[c]+'%'));
      const bar=el('div','meter'),fill=el('i',list&&list.reduce((a,b)=>a+b,0)/list.length<MASTERY?'low':'ok');
      fill.style.width=list?Math.round(list.reduce((a,b)=>a+b,0)/list.length)+'%':'0';
      bar.append(fill);grid.append(bar);
      grid.append(list?el('span',null,pctText(list.reduce((a,b)=>a+b,0)/list.length)):el('em',null,'none yet'));
    });
    box.append(grid);
    const recent=ids.map(id=>({id,a:Progress.latest(id)})).sort((x,y)=>y.a.at.localeCompare(x.a.at)).slice(0,4);
    const ul=el('ul','list');
    recent.forEach(({id,a})=>{
      const r=byId.get(id),li=el('li');
      li.append(el('span','pill'+(Progress.grade(id).pct>=MASTERY?' ok':''),pctText(Progress.grade(id).pct)));
      li.append(r?itemLink(r):el('span',null,id));
      const n=Progress.attempts(id).length;
      li.append(el('small',null,(n>1?'latest '+pctText(a.pct)+' · ':'')+new Date(a.at).toLocaleDateString('en-US',{month:'short',day:'numeric'})));
      ul.append(li);
    });
    box.append(ul);
  }
  // Add a score by hand (homework, labs, midterms, projects, final).
  const form=el('form','addscore');form.setAttribute('aria-label','Add a score');
  const kindSel=el('select'),itemSel=el('select'),pct=el('input'),btn=el('button','button','Add score');
  Object.entries(CAT_NAMES).forEach(([k,v])=>kindSel.add(new Option(v,k)));
  kindSel.value='homework';
  pct.type='number';pct.min=0;pct.max=100;pct.step='any';pct.required=true;pct.placeholder='%';
  const fill=()=>{
    itemSel.replaceChildren();
    const list=[...rows,...EXTRA].filter(r=>r.type===kindSel.value&&r.date!==undefined?r.date<=addDays(today,14):r.type===kindSel.value);
    (list.length?list:[...rows,...EXTRA].filter(r=>r.type===kindSel.value)).forEach(r=>itemSel.add(new Option(label(r)+(Progress.grade(r.id)?' (has a grade)':''),r.id)));
    const open=[...itemSel.options].find(o=>!Progress.grade(o.value));
    if(open)itemSel.value=open.value;
  };
  kindSel.onchange=fill;fill();
  const wrap=(text,node)=>{const l=el('label',null,text);l.append(node);return l;};
  form.append(wrap('Type',kindSel),wrap('Item',itemSel),wrap('Score',pct),btn);
  form.onsubmit=e=>{
    e.preventDefault();
    const v=Number(pct.value);if(!(v>=0&&v<=100))return;
    Progress.record(itemSel.value,{pct:v,at:new Date().toISOString(),source:'manual'});
    pct.value='';refresh();
  };
  box.append(form);
  box.append(el('p','quiet-note','Your first score on an item is its grade; later attempts show progress but never replace it.'));
}

function renderReview(){
  const box=$('review');box.replaceChildren(el('h3',null,'What to review'));
  const tips=[];
  Progress.scored().forEach(id=>{
    const r=byId.get(id), a=Progress.latest(id);
    if(!r||!a)return;
    const pack=packOf(r);
    if(a.groups&&a.groups.length){
      a.groups.filter(g=>g.max&&100*g.got/g.max<MASTERY).forEach(g=>{
        const pct=100*g.got/g.max;
        tips.push({pct,title:'You scored '+pctText(pct)+' on '+g.name+' in the '+label(r)+'.',lessons:pack?lessonsFor(g.name,pack):[],pending:a.pending});
      });
    }else if(a.pct<MASTERY){
      const lessons=pack?(packs.get(pack)||[]).filter(x=>x.type==='class'&&x.date<=r.date):[];
      tips.push({pct:a.pct,title:'You scored '+pctText(a.pct)+' on '+label(r)+'.',lessons});
    }
  });
  if(!tips.length){
    box.append(el('p',null,Progress.scored().length?'Every skill you’ve been scored on is at '+MASTERY+'% or higher. Nice work!':'When a quiz or assignment comes in under '+MASTERY+'% (the course’s mastery bar), you’ll see which lessons to review here.'));
    return;
  }
  box.append(el('p',null,'Anything under '+MASTERY+'% needs a review before you move on (see Policies). Lowest first:'));
  const ul=el('ul','list');
  tips.sort((a,b)=>a.pct-b.pct).slice(0,8).forEach(t=>{
    const li=el('li');li.append(el('b',null,t.title));
    if(t.pending)li.append(el('p',null,'Some explanations are still unmarked on that quiz, so this may rise.'));
    if(t.lessons.length)li.append(lessonLinks(t.lessons));
    ul.append(li);
  });
  box.append(ul);
}

function refresh(){
  renderHero();renderPace();renderGrades();renderReview();
  currentPack=nextClass?packOf(nextClass):currentPack;
  document.querySelectorAll('.stage-tab .now').forEach(n=>n.remove());
  const tab=$('tab'+stageOf(currentPack).n);if(tab)tab.append(el('span','now','NOW'));
  render();
}
Progress.onchange=refresh;
$('q').addEventListener('input',render);
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&document.activeElement.tagName!=='INPUT'&&document.activeElement.tagName!=='TEXTAREA'){e.preventDefault();$('q').focus();}
});
refresh();
})();
