'use strict';
const $=id=>document.getElementById(id);
const rows=COURSE.rows, lessons=rows.filter(r=>r.path && r.type==='class');
const names=COURSE.names;
const shortDate=d=>new Date(d+'T12:00:00Z').toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric',timeZone:'UTC'});
const title=id=>rows.find(r=>r.id===id)?.item||id;
const el=(tag,value,cls)=>{
  const node=document.createElement(tag);
  if(value!==undefined)node.textContent=value;
  if(cls)node.className=cls;
  return node;
};
function link(path,label){
  const a=el('a',label);
  a.href='../'+path;a.target='_blank';a.rel='noopener';
  return a;
}
function option(select,value,label){select.add(new Option(label,value));}
function button(label,action){
  const b=el('button',label,'quiet');
  b.onclick=action;
  return b;
}
let data=Ledger.blank(),state=Ledger.summarize(data),dirty=false;
let pending=null,backupText='',readTicket=0;
let current=null,cardIndex=0,deck='01';
const tell=message=>{$('notice').textContent=message;};
function clearImport(){
  readTicket++;pending=null;backupText='';
  $('preview').textContent='';$('upload').value='';$('verify').value='';
  $('backupSteps').hidden=true;$('replace').disabled=true;
}
function commit(event){
  try{
    const next={...data,events:[...data.events,{...event,id:crypto.randomUUID(),at:new Date().toISOString()}]};
    Ledger.validate(next);
    if(new Blob([JSON.stringify(next)]).size>15000000)throw Error('Record is too large. Save the current file before starting another.');
    data=next;dirty=true;clearImport();render();
    tell('Recorded in this tab. Export JSON from My records before closing.');
    return true;
  }catch(err){tell(err.message);$('entryError').textContent=err.message;return false;}
}
function toggle(row){
  commit({type:state.done.has(row.id)?'reopen':'done',item:row.id});
}
function itemRow(r,compact=false){
  const row=el('div',undefined,'row');
  if(!compact)row.append(el('span',shortDate(r.date),'date'));
  const main=el('div',undefined,'grow');
  main.append(r.path?link(r.path,r.item):el('b',r.item));
  const when={class:'8:30–9:00 p.m.',lab:'Flexible',quiz:'After lab',homework:'Due 11:59 p.m.'};
  main.append(el('small',(compact?shortDate(r.date)+' · ':'')+when[r.type]+' · '+r.workload));
  const label=Ledger.status(r,state);
  if(r.type==='class' && r.path){
    const handout=r.path.replace(/[^/]+$/, 'lesson_'+r.id.slice(7)+'_printable.html');
    const printLink=link(handout,'Print copy');
    printLink.setAttribute('aria-label','Print copy of '+r.item);
    main.lastChild.append(' · ',printLink);
  }
  row.append(main,el('span',label,label==='Overdue'?'tag warn':'tag'));
  if(r.path && !compact && !state.grades.has(r.id)){
    const b=button(state.done.has(r.id)?'Reopen':r.type==='class'?'Complete':'Mark submitted',()=>toggle(r));
    b.setAttribute('aria-label',b.textContent+' '+r.item);row.append(b);
  }
  return row;
}
function renderDesk(){
  current=lessons.find(r=>!state.done.has(r.id));
  const planned=rows.find(r=>!r.path && r.type==='class');
  $('today').textContent=new Date().toLocaleDateString('en-US',{timeZone:'America/Chicago',weekday:'long',month:'long',day:'numeric',year:'numeric'})+' · CT';
  $('chapter').textContent=current?'Next lesson   /   '+current.item.split(' ')[0]:'End of published lessons';
  $('topic').textContent=current?current.item.split(' — ').slice(1).join(' — '):'Review your portfolio';
  $('session').textContent=current?shortDate(current.date)+' · 8:30–9:00 p.m. CT · '+current.workload:
    (planned?'Next planned slot · '+shortDate(planned.date):'Revisit your practice assessment');
  $('launch').href='../'+(current?.path||'lessons/stage_01/README.md');
  $('launch').textContent=current?'Open lesson →':'Open portfolio →';
  $('done').hidden=!current;
  $('count').textContent=lessons.filter(r=>state.done.has(r.id)).length+' of '+lessons.length+' lessons complete';
  const open=[...$('packs').querySelectorAll('details[open]')].map(d=>d.id);
  const first=!$('packs').childElementCount;
  $('packs').replaceChildren();
  for(const key of Object.keys(COURSE.decks).sort()){
    const pack=lessons.filter(r=>r.path.includes('week_'+key+'/') || (key==='01'&&r.id==='class-L001'));
    const details=el('details');details.id='pack'+key;
    const summary=el('summary');
    summary.append(el('span',key),el('span',names[Number(key)-1]||'Pack '+key),el('small',pack.filter(r=>state.done.has(r.id)).length+' / '+pack.length));
    details.open=first?pack.includes(current):open.includes(details.id);
    details.append(summary,...pack.map(r=>itemRow(r)));
    const tools=el('div',undefined,'row');
    tools.append(link('lessons/week_'+key+'/README.md','Pack guide'),button('Review cards',()=>{selectDeck(key);location.hash='review';}));
    details.append(tools);$('packs').append(details);
  }
  const tasks=rows.filter(r=>r.path && r.type!=='class'&&!state.done.has(r.id)).slice(0,4);
  $('tasks').replaceChildren(...tasks.map(r=>itemRow(r,true)));
  if(!tasks.length)$('tasks').append(el('div','No open published assignments.','row'));
}
function agenda(){
  const list=rows.filter(r=>(!$('kind').value||r.type===$('kind').value)&&(!$('onlyOpen').checked||!state.done.has(r.id)));
  $('agenda').replaceChildren(...list.map(r=>itemRow(r)));
  if(!list.length)$('agenda').append(el('div','No matching activities.','row'));
}
function panel(id,items,empty){
  const box=$(id);box.className='panel';box.replaceChildren();
  if(!items.length)box.append(el('div',empty,'row'));
  for(const [heading,note,label,warn] of items){
    const row=el('div',undefined,'row'),body=el('div',undefined,'grow');
    body.append(el('b',heading),el('small',note));
    row.append(body);
    if(label)row.append(el('span',label,warn?'tag warn':'tag'));
    box.append(row);
  }
}
function results(){
  panel('skills',[...state.skills.values()].map(e=>[e.skill,title(e.item),e.raw+'% · '+(e.raw>=85?'Mastered':'Retake'),e.raw<85]),'Record a raw skill score to see mastery. Target 85% per skill.');
  const grades=[...state.grades].map(([id,g])=>[title(id),'Original grade',g+'%']);
  for(const row of rows.filter(r=>r.type!=='class'&&r.path&&!state.grades.has(r.id))){
    const status=Ledger.status(row,state);
    if(status==='Overdue')grades.push([row.item,'Missing at deadline · provisional','0% until submitted',true]);
    if(status==='Submitted')grades.push([row.item,'Awaiting grade','Ungraded']);
  }
  for(const id of Ledger.extra){
    if(state.done.has(id)&&!state.grades.has(id)&&id!=='Stage 1 practice')
      grades.push([id,'Awaiting grade','Ungraded']);
  }
  panel('grades',grades,'No recorded grades. Future work is excluded.');
  panel('history',state.attempts.slice().reverse().map(e=>[title(e.item)+' · '+(e.exam||e.skill),Ledger.central(new Date(e.at))+' · '+(e.feedback||'No feedback recorded'),e.raw+'% raw']),'Attempt history and quiz feedback will appear here.');
  panel('certs',[...state.exams].map(([track,ids])=>[track,'Distinct timed exams at 90% or above',ids.size>=3?'Study target met':ids.size+' / 3']));
}
function dueIndices(){
  return COURSE.decks[deck].map((_,i)=>i).filter(i=>(state.reviews.get(deck+':'+i)?.due||'')<=Ledger.central(new Date()));
}
function selectDeck(value){deck=value;$('deck').value=deck;cardIndex=dueIndices()[0]??0;showCard();}
function showCard(){
  const cards=COURSE.decks[deck],card=cards[cardIndex];
  $('front').textContent=card[0];$('back').textContent=card[1];
  $('position').textContent='Pack '+deck+'  /  Card '+(cardIndex+1)+' of '+cards.length;
  $('reveal').hidden=false;$('back').hidden=$('again').hidden=$('recall').hidden=true;
  const due=state.reviews.get(deck+':'+cardIndex)?.due;
  $('reviewSummary').textContent=dueIndices().length+' due or new in this deck.'+(due?' This card is scheduled for '+shortDate(due)+'.':'');
}
function advance(){
  const due=dueIndices().filter(i=>i!==cardIndex);
  cardIndex=due.find(i=>i>cardIndex)??due[0]??((cardIndex+1)%COURSE.decks[deck].length);
  showCard();
}
function render(){
  state=Ledger.summarize(data);
  renderDesk();agenda();results();showCard();
  $('stats').textContent=data.events.length+' entries · Study Desk v1. Starts at L002. Reopen L001 in the library to review it.';
  $('saveState').textContent=dirty?'Unsaved changes · Export from My records':'Offline study desk · '+data.events.length+' entries';
}
function route(){
  const view=['desk','schedule','review','results','records'].find(id=>location.hash==='#'+id)||'desk';
  for(const section of document.querySelectorAll('main > section'))section.hidden=section.id!==view;
  for(const a of document.querySelectorAll('header a')){
    if(a.hash==='#'+view&&!a.classList.contains('brand'))a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  }
  tell('');window.scrollTo(0,0);
}
function download(text,kind){
  const url=URL.createObjectURL(new Blob([text],{type:'application/json'}));
  const a=el('a');a.href=url;a.download='study-desk-'+kind+'-'+new Date().toISOString().replace(/[:.]/g,'-')+'.json';
  document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000);
}
$('save').onclick=()=>{
  download(JSON.stringify(data),'record');
  tell('Download requested. Check your saved file before closing.');
  $('saveState').textContent='Export requested · Check your downloads';
  dirty=false;
};
$('upload').onchange=async e=>{
  const file=e.target.files[0];clearImport();if(!file)return;
  const ticket=readTicket;
  try{
    if(file.size>15000000)throw Error('File exceeds 15 MB.');
    const raw=await file.text();if(ticket!==readTicket)return;
    pending=Ledger.validate(JSON.parse(raw));
    $('preview').textContent=pending.events.length+' incoming entries. Back up the current '+data.events.length+' entries first.';
    $('backupSteps').hidden=false;
  }catch(error){$('preview').textContent='Import rejected. '+(error instanceof SyntaxError?'Invalid JSON.':error.message);}
};
$('backup').onclick=()=>{
  backupText=JSON.stringify(data);download(backupText,'backup');
  $('replace').disabled=true;$('verify').value='';
  $('preview').textContent='Select the backup you just downloaded to confirm it is readable.';
};
$('verify').onchange=async e=>{
  $('replace').disabled=true;
  const file=e.target.files[0],ticket=++readTicket;
  if(!file)return;
  try{
    const text=file.size<=15000000?await file.text():'';
    if(ticket!==readTicket)return;
    const ok=Boolean(pending&&backupText&&text===backupText&&text===JSON.stringify(data));
    $('replace').disabled=!ok;
    $('preview').textContent=ok?'Backup verified. Ready to load '+pending.events.length+' entries.':'Backup mismatch. Select a new backup of the open record.';
  }catch{tell('Backup could not be read. Import remains locked.');}
};
$('replace').onclick=()=>{
  if(!pending||$('replace').disabled||backupText!==JSON.stringify(data))return;
  data=Ledger.validate(pending);clearImport();dirty=false;render();tell('Record opened. The prior session remains in your backup.');
};
$('done').onclick=()=>toggle(current);
$('kind').onchange=$('onlyOpen').onchange=agenda;
for(const key of Object.keys(COURSE.decks).sort())option($('deck'),key,'Pack '+key);
$('deck').onchange=()=>selectDeck($('deck').value);
$('reveal').onclick=()=>{$('reveal').hidden=true;$('back').hidden=$('again').hidden=$('recall').hidden=false;};
$('skip').onclick=advance;
for(const id of ['again','recall'])$(id).onclick=()=>{
  if(commit({type:'review',item:deck+':'+cardIndex,recalled:id==='recall'}))advance();
};
for(const row of rows.filter(r=>r.path))option($('activity'),row.id,row.item);
for(const name of Ledger.extra)option($('activity'),name,Ledger.tracks.includes(name)?name+' timed practice':name);
function editMode(){
  const item=$('activity').value,exam=Ledger.tracks.includes(item);
  $('examLabel').hidden=!exam;$('exam').required=exam;
  $('skill').value=exam?'Timed practice':'';
  $('skill').readOnly=exam;
  $('grade').disabled=exam||state.grades.has(item);$('grade').value='';
}
$('activity').onchange=editMode;
$('newAttempt').onclick=()=>{
  $('entry').reset();$('entryError').textContent='';editMode();$('modal').showModal();
};
$('cancel').onclick=()=>$('modal').close();
$('entry').onsubmit=e=>{
  e.preventDefault();
  const item=$('activity').value;
  const ok=commit({type:'attempt',item,skill:$('skill').value.trim(),raw:$('raw').valueAsNumber,
    grade:$('grade').disabled||!$('grade').value?null:$('grade').valueAsNumber,
    exam:Ledger.tracks.includes(item)?$('exam').value.trim():'',feedback:$('feedback').value.trim()});
  if(ok)$('modal').close();
};
window.addEventListener('hashchange',route);
window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue=true;}});
window.addEventListener('focus',()=>{agenda();results();});
for(const a of document.querySelectorAll('a[href^="../"],#launch')){
  if(!a.hasAttribute('download')){a.target='_blank';a.rel='noopener';}
}
render();route();
