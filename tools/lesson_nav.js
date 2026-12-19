/* Course bar for lesson pages. tools/add_lesson_nav.py inlines this script into
   each class page (lessons stay self-contained: no external script files), with
   __DATA__ replaced by that lesson's place in the course. */
(()=>{
const D=__DATA__;
const root='../../';
function start(){
  const el=(tag,text,attrs={})=>{const n=document.createElement(tag);if(text)n.textContent=text;for(const k in attrs)n.setAttribute(k,attrs[k]);return n;};
  const link=p=>root+(p.endsWith('.md')?'read.html#':'')+p;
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
.pu-bar a:focus-visible,.pu-next a:focus-visible{outline:3px solid #db713d;outline-offset:3px}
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
  document.querySelectorAll('a[href$=".md"],a[href*=".md#"]').forEach(a=>{
    const raw=a.getAttribute('href');
    if(/^[a-z]+:/i.test(raw))return;
    const base=new URL(root,location.href).href, full=new URL(raw,location.href).href;
    if(full.startsWith(base))a.href=root+'read.html#'+full.slice(base.length);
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
  card.append(box);
  document.body.append(card);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
