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
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
