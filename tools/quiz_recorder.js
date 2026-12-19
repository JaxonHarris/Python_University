/* Quiz recorder. tools/add_lesson_nav.py inlines this into each quiz_week_NN.html.
   When the quiz locks, it saves the score and the per-skill results in this browser
   (same keys as dashboard/progress.js) so the course home can show grades and review tips.
   __QUIZ__ is replaced by {"id": "quiz-Week-3", "pack": 3}. */
(()=>{
const Q=__QUIZ__;
const KEY='pythonUniversity.scores.v1', DONE='pythonUniversity.done.v1';
const attempt=String(Date.now());
const line=document.getElementById('scoreLine'), rows=document.getElementById('groupRows');
if(!line)return;
let note=null;
function save(){
  const m=/Total:\s*(\d+)\s*\/\s*(\d+)\s*\((\d+)%\)/.exec(line.textContent);
  if(!m)return;
  const pending=+((/\((\d+) still to mark\)/.exec(line.textContent)||[])[1]||0);
  const groups=[...(rows?rows.querySelectorAll('tr'):[])].map(tr=>{
    const [name,points]=[...tr.children].map(td=>td.textContent);
    const p=/(\d+)\s*\/\s*(\d+)/.exec(points||'');
    return p?{name,got:+p[1],max:+p[2]}:null;
  }).filter(Boolean);
  try{
    const scores=JSON.parse(localStorage.getItem(KEY)||'{}');
    const list=scores[Q.id]=scores[Q.id]||[];
    const entry={pct:Math.round(100*m[1]/m[2]),at:new Date().toISOString(),groups,pending,source:'quiz',attempt};
    const i=list.findIndex(a=>a.attempt===attempt);
    if(i>=0)list[i]=entry;else list.push(entry);
    localStorage.setItem(KEY,JSON.stringify(scores));
    const done=new Set(JSON.parse(localStorage.getItem(DONE)||'[]'));done.add(Q.id);
    localStorage.setItem(DONE,JSON.stringify([...done]));
    if(!note){note=document.createElement('p');note.style.cssText='font:600 .9rem system-ui,sans-serif;color:#165629';line.after(note);}
    note.textContent=(list.findIndex(a=>a.attempt===attempt)>0?'Saved as a practice attempt. Your first attempt stays your grade. ':'Saved to your course home. ')+(pending?'Mark the remaining explanations to finish your score.':'Open the course home to see your grades and what to review.');
  }catch(e){/* Storage unavailable: the page still works, the score just isn't remembered. */}
}
new MutationObserver(save).observe(line,{childList:true,characterData:true,subtree:true});
})();
