/* Course bar for lesson pages. tools/add_lesson_nav.py inlines this script into
   each class page (lessons stay self-contained: no external script files), with
   __DATA__ replaced by that lesson's place in the course. */
(()=>{
const D=__DATA__;
const root='../../';
function start(){
  const el=(tag,text,attrs={})=>{const n=document.createElement(tag);if(text)n.textContent=text;for(const k in attrs)n.setAttribute(k,attrs[k]);return n;};
  const link=p=>root+(p.endsWith('.md')?'read.html?doc=':/\.py$/.test(p)?'code.html?file=':'')+p;
  const style=el('style');
  style.textContent=`
.pu-bar{font:600 14px/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;background:#153e38;color:#e9f1ec;display:flex;gap:6px 18px;align-items:center;flex-wrap:wrap;padding:9px 18px}
.pu-bar a{color:#fff;text-decoration:none;padding:4px 0}.pu-bar a:hover{text-decoration:underline}
.pu-bar .pu-home{display:flex;gap:8px;align-items:center;margin-right:auto}
.pu-bar .pu-where{color:#b9d0c4;font-weight:500}
.pu-bar .pu-dis{color:#7d9b90}
.pu-next{font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;max-width:760px;margin:40px auto 60px;padding:0 20px}
.pu-next div{background:#fffefa;border:1px solid #d9dfd8;border-radius:14px;padding:20px 22px;display:flex;gap:14px 20px;align-items:center;flex-wrap:wrap}
.pu-next small{display:block;font:600 12px ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#536660}
.pu-next b{display:block;font:700 20px Georgia,serif;color:#183733}
.pu-next span{flex:1;min-width:220px}
.pu-next a{background:#183733;color:#fff;text-decoration:none;font-weight:650;padding:11px 16px;border-radius:10px}
.pu-next a.pu-ghost{background:none;color:#183733;border:1px solid #9fb3ab}
.pu-mark{font:650 15px -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;cursor:pointer;border:1.5px solid #2f6b5c;background:#fff;color:#1d5345;border-radius:10px;padding:10px 14px;order:-1}
.pu-mark[aria-pressed=true]{background:#2f6b5c;color:#fff}
.pu-mark.pu-mini{order:0;font-size:13px;padding:4px 10px;border-radius:7px;border-color:#7fa597;background:transparent;color:#fff}
.pu-mark.pu-mini[aria-pressed=true]{background:#2f6b5c;border-color:#2f6b5c}
.pu-bar a:focus-visible,.pu-next a:focus-visible,.pu-mark:focus-visible{outline:3px solid #db713d;outline-offset:3px}
@media print{.pu-bar,.pu-next{display:none}}`;
  document.head.append(style);

  const bar=el('nav','',{class:'pu-bar','aria-label':'Course navigation'});
  const home=el('a','',{href:root+'index.html',class:'pu-home'});
  home.append(el('span','⌂',{'aria-hidden':'true'}),el('span','Course home'));
  bar.append(home);
  bar.append(el('span',`Lesson ${D.at} of ${D.total} · Pack ${D.pack}`,{class:'pu-where'}));
  bar.append(D.prev?el('a','‹ '+D.prev.short,{href:link(D.prev.path),title:D.prev.title}):el('span','‹ Previous',{class:'pu-dis'}));
  bar.append(el('a','Pack guide',{href:link(D.guide)}));
  bar.append(el('a','Study desk',{href:root+'dashboard/index.html'}));
  bar.append(D.next?el('a',D.next.short+' ›',{href:link(D.next.path),title:D.next.title}):el('span','Last lesson',{class:'pu-dis'}));
  document.body.prepend(bar);

  // Open Markdown guides in the course reader instead of as raw text.
  document.querySelectorAll('a[href$=".md"],a[href*=".md#"],a[href$=".py"]').forEach(a=>{
    const raw=a.getAttribute('href');
    if(/^[a-z]+:/i.test(raw))return;
    const base=new URL(root,location.href).href, full=new URL(raw,location.href).href;
    if(full.startsWith(base))a.href=link(full.slice(base.length).replace(/#.*$/,''));
  });

  // "Up next" card: the next lesson, plus homework or a lab due before it.
  const card=el('aside','',{class:'pu-next','aria-label':'Up next'});
  const box=el('div'), text=el('span');
  text.append(el('small','Up next'));
  if(D.next){
    text.append(el('b',D.next.title));
    box.append(text);
    if(D.task)box.append(el('a',D.task.short,{href:link(D.task.path),class:'pu-ghost'}));
    box.append(el('a','Next lesson →',{href:link(D.next.path)}));
  }else{
    text.append(el('b','You reached the last lesson. Well done!'));
    box.append(text,el('a','Back to course home',{href:root+'index.html'}));
  }
  // "Mark done" is shared with the course home (same browser storage key).
  const KEY='pythonUniversity.done.v1';
  const read=()=>{try{return new Set(JSON.parse(localStorage.getItem(KEY)||'[]'));}catch(e){return null;}};
  if(read()){
    const mark=el('button','',{type:'button',class:'pu-mark'});
    const paint=()=>{const on=read().has(D.id);mark.textContent=on?'Lesson done ✓':'Mark lesson done';mark.setAttribute('aria-pressed',String(on));};
    mark.onclick=()=>{const s=read();s.has(D.id)?s.delete(D.id):s.add(D.id);try{localStorage.setItem(KEY,JSON.stringify([...s]));}catch(e){}paint();};
    paint();box.prepend(mark);
    const top=el('button','',{type:'button',class:'pu-mark pu-mini'});
    const paintTop=()=>{const on=read().has(D.id);top.textContent=on?'Done ✓':'Mark done';top.setAttribute('aria-pressed',String(on));};
    top.onclick=()=>{mark.click();paintTop();};
    mark.addEventListener('click',paintTop);paintTop();
    bar.insertBefore(top,bar.children[2]);
  }
  card.append(box);
  document.body.append(card);
}
/* Inside "Python University Dashboard.html" the page sits in a frame (see
   frame_bridge.js, inlined just before this script). The dashboard has its own
   navigation, so the bar is left out. Code examples run in the dashboard's
   offline Python. The dashboard saves the exit ticket, the practice code and
   the progress, and fills in the student's own dates. */
function embedded(){
  const frame=window.PU_FRAME, send=m=>frame.send(Object.assign({lesson:D.id},m));
  const css=document.createElement('style');
  css.textContent='.saveCode,a[href*="_printable"],.pu-hide-in-dashboard{display:none!important}.pu-run{margin-left:8px}.pu-practice .pu-run{margin-left:0}.pu-finish{border:2px solid #2f6b5c;margin-top:28px}.pu-finish h2{margin:0 0 6px;border:0;padding:0}.pu-finish p{margin:0 0 14px;font-family:system-ui,sans-serif;font-size:.95rem}.pu-finish .btn{margin:0 8px 8px 0}.pu-finish .pu-undo,.pu-more{background:none;border:0;color:#42504c;text-decoration:underline;padding:8px 4px;font:14px system-ui,sans-serif;cursor:pointer}.pu-practice b{font-family:system-ui,sans-serif}.pu-practice textarea{width:100%;font:1rem/1.45 monospace;padding:10px;margin-top:8px;border:1px solid var(--line);border-radius:8px}.pu-practice pre{background:#0d1117;margin-bottom:0}';
  document.head.append(css);
  // The dashboard already shows links to the pack guide, printing and the study desk.
  const links=document.querySelector('.wrap > p > a[href*="_printable"]');
  if(links)links.parentNode.classList.add('pu-hide-in-dashboard');
  for(const p of document.querySelectorAll('.wrap > p'))if(p.textContent.startsWith('Show example output reveals'))
    p.innerHTML='<b>Show example output</b> shows the checked result of the original code. To try your own changes, edit the code and click <b>▶ Run in Python</b>. When you reach the bottom, write your exit ticket and click <b>Finish lesson</b>: your answer saves in your course folder and your progress updates.';
  const boxes=[...document.querySelectorAll('[id^="runbox"]')];
  const practice=practiceBox(send);
  if(practice)boxes.push(practice);
  boxes.forEach((box,i)=>{
    const editor=box.querySelector('textarea'),out=box.querySelector('pre');
    if(!editor||!out)return;
    const b=document.createElement('button');
    b.type='button';b.className='btn pu-run';b.textContent='▶ Run in Python';
    b.onclick=()=>{out.textContent='Running…';send({type:'run',box:i,code:editor.value});};
    keepIndent(editor);
    if(box===practice){editor.after(b);return;}
    const trace=box.querySelector('.trace');
    (trace&&trace.parentNode?trace.parentNode.insertBefore(b,trace.nextSibling):box.append(b));
    const changed=()=>{out.textContent='You changed this example. Click ▶ Run in Python to see what your version prints.';};
    if(trace)trace.addEventListener('click',()=>{if(out.textContent.startsWith('This draft differs'))changed();});
    editor.addEventListener('input',changed);
  });
  const lesson=lessonEnd(frame,send);
  frame.onMessage(m=>{
    if(m.type==='glossary')return glossary(m.terms||[]);
    if(m.type==='lesson'){
      for(const w of document.querySelectorAll('.when')){const day=w.id==='lessonDate'?m.day:(m.dates||{})[w.dataset.date];if(day)w.textContent=day;}
      const code=practice&&practice.querySelector('textarea');
      if(code&&m.code&&!code.value.trim())code.value=m.code;
      return lesson(m);
    }
    if(m.type!=='ran')return;
    const box=boxes[m.box],out=box&&box.querySelector('pre');
    if(out)out.textContent=m.text;
    const old=box&&box.querySelector('.pu-pic');if(old)old.remove();
    if(box&&m.image&&/^data:image\/png;base64,/.test(m.image)){const img=document.createElement('img');img.className='pu-pic';img.src=m.image;img.alt='Drawing made by the program';img.style.cssText='max-width:100%;display:block;margin-top:8px;border:1px solid #ddd;border-radius:8px';box.append(img);}
  });
  send({type:'ready',title:document.title});
}
/* A box under "Independent practice" to write and run that code. */
function practiceBox(send){
  const task=[...document.querySelectorAll('.wrap > p')].find(p=>p.textContent.startsWith('Independent practice'));
  // Some lessons use an example that is already on the page.
  if(!task||/program above/.test(task.textContent)||/^runbox/.test((task.nextElementSibling||{}).id||''))return null;
  const box=document.createElement('div');
  box.className='card pu-practice';
  box.innerHTML='<label for="practice"><b>Your practice code</b></label><textarea id="practice" rows="8" spellcheck="false" autocapitalize="off" placeholder="# Write your code here, then click ▶ Run in Python."></textarea>'+
    ' <button type="button" class="pu-more">More files or arguments? Open the practice pad</button><pre role="status">Your output appears here.</pre>';
  task.after(box);
  const editor=box.querySelector('textarea');
  let timer=null;
  const save=()=>{clearTimeout(timer);if(timer){timer=null;send({type:'code',text:editor.value});}};
  editor.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(save,500);});
  editor.addEventListener('blur',save);
  box.querySelector('.pu-more').onclick=()=>send({type:'pad'});
  return box;
}
/* Enter keeps the indentation and adds a level after a colon. Tab adds 4 spaces; Shift+Tab leaves the box. */
function keepIndent(editor){
  editor.addEventListener('keydown',e=>{
    const at=editor.selectionStart,line=editor.value.slice(editor.value.lastIndexOf('\n',at-1)+1,at);
    const text=e.key==='Tab'&&!e.shiftKey?'    ':e.key==='Enter'&&!e.ctrlKey&&!e.metaKey?'\n'+line.match(/^\s*/)[0]+(/:\s*$/.test(line)?'    ':''):'';
    if(!text||text==='\n')return;
    e.preventDefault();
    editor.setRangeText(text,at,editor.selectionEnd,'end');
    editor.dispatchEvent(new Event('input'));
  });
}
/* The exit ticket and the "Finish lesson" card at the bottom of the page.
   Returns a function that takes the dashboard's record of this lesson:
   {done, count, total, exit, note, undo, next:[{id,label}]}. */
function lessonEnd(frame,send){
  const exit=document.getElementById('exit'),save=document.getElementById('saveExit');
  const name='Lesson '+Number(D.id.replace(/\D/g,''));
  const card=document.createElement('section');
  card.className='card pu-finish';card.setAttribute('aria-label','Finish this lesson');
  const title=document.createElement('h2'),text=document.createElement('p'),row=document.createElement('div');
  text.setAttribute('role','status');
  card.append(title,text,row);
  (document.querySelector('.wrap')||document.body).append(card);
  const button=(label,cls,run)=>{const b=document.createElement('button');b.type='button';b.className=cls;b.textContent=label;b.onclick=run;return b;};
  let state={done:false,next:[]},typed=false,timer=null;
  const answer=()=>exit?exit.value:'';
  function paint(){
    title.textContent=state.done?name+' is finished ✓':'Finish '+name.toLowerCase();
    text.textContent=state.done?'Your progress is updated: '+state.count+' of '+state.total+' lessons finished.'+(state.note?' '+state.note:''):
      answer().trim()?'Your exit ticket is written. Finishing saves it and updates your progress.':
      'Your exit ticket is still empty. Write it above first, or finish without it.';
  }
  function buttons(){
    row.textContent='';
    if(!state.done){
      const b=button('Finish lesson','btn',()=>{b.disabled=true;b.textContent='Saving…';typed=false;clearTimeout(timer);send({type:'finish',text:answer()});});
      row.append(b);return;
    }
    for(const n of state.next||[])row.append(button(n.label,'btn',()=>send({type:'goto',id:n.id})));
    row.append(button('Back to Today','btn ghost',()=>send({type:'goto',id:'today'})));
    if(state.undo!==false)row.append(button('Undo','pu-undo',()=>send({type:'unfinish'})));
  }
  // Keep every draft, so leaving the page never loses the answer.
  const draft=()=>{clearTimeout(timer);if(typed){typed=false;send({type:'exit',text:answer()});}};
  if(exit){
    exit.addEventListener('input',()=>{typed=true;clearTimeout(timer);timer=setTimeout(draft,500);if(!state.done)paint();});
    exit.addEventListener('blur',draft);
  }
  if(exit&&save)save.onclick=()=>{
    if(!answer().trim()){frame.note(save,'Write your answer in the box first.','wait');exit.focus();return;}
    typed=false;clearTimeout(timer);
    frame.request({type:'exit',lesson:D.id,save:true,text:answer()},save);
  };
  paint();buttons();
  return m=>{
    state=m;
    if(exit&&m.exit&&!exit.value.trim())exit.value=m.exit;
    paint();buttons();
  };
}
/* Glossary: the first use of each course term becomes a tap-to-see word. */
function glossary(terms){
  if(!terms.length||document.querySelector('.pu-term'))return;
  const css=document.createElement('style');
  css.textContent='.pu-term{border-bottom:2px dotted #2c7a6b;cursor:help}.pu-tip{position:absolute;z-index:99;max-width:340px;background:#153e38;color:#fff;border-radius:10px;padding:10px 12px;font:14px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25)}.pu-tip code{background:rgba(255,255,255,.15);padding:0 4px;border-radius:4px}';
  document.head.append(css);
  const byWord=new Map(),byCode=new Map();
  for(const t of terms)for(const w of [t.term].concat(t.aliases||[]))if(w){if(t.match==='code')byCode.set(w,t);else byWord.set(w.toLowerCase(),t);}
  const used=new Set();
  // "code" terms are common English words, so only inline <code> that is exactly the term is marked.
  for(const c of document.querySelectorAll('code')){
    if(c.closest('pre,textarea,a,button,h1'))continue;
    const t=byCode.get(c.textContent.trim());
    if(!t||used.has(t.term))continue;
    used.add(t.term);c.classList.add('pu-term');c.tabIndex=0;c.dataset.term=c.textContent.trim();
    c.setAttribute('role','button');c.setAttribute('aria-label',c.textContent.trim()+': '+t.short);
  }
  const words=[...byWord.keys()].sort((a,b)=>b.length-a.length).map(w=>w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'));
  const re=words.length&&new RegExp('\\b('+words.join('|')+')\\b','i');
  const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('pre,code,textarea,button,a,h1,script,style,.pu-term,label,select,option')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
  const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
  for(const node of re?nodes:[]){
    const m=re.exec(node.nodeValue);if(!m)continue;
    const t=byWord.get(m[1].toLowerCase());if(!t||used.has(t.term))continue;
    used.add(t.term);
    const after=node.splitText(m.index);after.nodeValue=after.nodeValue.slice(m[1].length);
    const span=document.createElement('span');span.className='pu-term';span.tabIndex=0;span.textContent=m[1];
    span.setAttribute('role','button');span.setAttribute('aria-label',m[1]+': '+t.short);
    node.parentNode.insertBefore(span,after);
  }
  let tip=null;
  const close=()=>{if(tip){tip.remove();tip=null;}};
  const show=span=>{
    close();const t=span.dataset.term?byCode.get(span.dataset.term):byWord.get(span.textContent.toLowerCase());if(!t)return;
    tip=document.createElement('div');tip.className='pu-tip';tip.setAttribute('role','tooltip');
    const b=document.createElement('b');b.textContent=t.term+': ';tip.append(b,document.createTextNode(t.long||t.short));
    if(t.example){const c=document.createElement('div');c.style.marginTop='6px';const code=document.createElement('code');code.textContent=t.example;c.append('Example: ',code);tip.append(c);}
    document.body.append(tip);const r=span.getBoundingClientRect();
    tip.style.left=Math.max(8,Math.min(r.left+scrollX,innerWidth-360))+'px';tip.style.top=(r.bottom+scrollY+6)+'px';
  };
  document.addEventListener('click',e=>{const s=e.target.closest&&e.target.closest('.pu-term');if(s){e.stopPropagation();show(s);}else close();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close();if((e.key==='Enter'||e.key===' ')&&document.activeElement.classList.contains('pu-term')){e.preventDefault();show(document.activeElement);}});
}
if(window.PU_FRAME){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',embedded);else embedded();}
else if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
