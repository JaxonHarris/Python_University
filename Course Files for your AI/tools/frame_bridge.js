/* Bridge between a course page and "Python University Dashboard.html".
   Lesson, practice-paper and drill pages are self-contained and also open on
   their own; then this script does nothing. Inside the dashboard the page sits
   in a frame, so links open in the dashboard and files save into the course
   folder instead of the Downloads folder.
   Inlined by tools/add_lesson_nav.py, tools/exam_page.py and tools/drills.py. */
(()=>{
const inFrame=(()=>{try{return window.top!==window;}catch(e){return true;}})();
if(!inFrame)return;
const send=m=>parent.postMessage(Object.assign({pu:1},m),'*');
const listeners=[];
let count=0;
const waiting=new Map();

/* A short message right after the button that was clicked. */
function note(button,text,state){
  if(!button||!button.parentNode)return;
  let n=button.nextElementSibling;
  if(!n||!n.classList.contains('pu-note')){
    n=document.createElement('span');n.className='pu-note';n.setAttribute('role','status');
    button.parentNode.insertBefore(n,button.nextSibling);
  }
  n.textContent=text;n.dataset.state=state||'';
}
function request(message,button){
  const ref=++count;
  waiting.set(ref,button);
  note(button,'Saving…');
  send(Object.assign({ref},message));
}

// Pages save a file by clicking a hidden download link. Send that file to the dashboard.
const files=new Map(), makeUrl=URL.createObjectURL, click=HTMLAnchorElement.prototype.click;
URL.createObjectURL=function(file){
  const url=makeUrl.call(URL,file);
  if(file instanceof Blob)files.set(url,file);
  return url;
};
HTMLAnchorElement.prototype.click=function(){
  const file=this.hasAttribute('download')&&files.get(this.href);
  if(!file)return click.call(this);
  const name=this.download, button=document.activeElement;
  file.text().then(text=>request({type:'save',name,text},button));
};

document.addEventListener('click',e=>{
  const a=e.target.closest&&e.target.closest('a[href]');
  if(!a||a.getAttribute('href').startsWith('#'))return;
  e.preventDefault();
  send({type:'open',href:a.href});
},true);

addEventListener('message',e=>{
  const m=e.data||{};
  if(e.source!==parent||m.pu!==1)return;
  if(m.type==='saved'&&waiting.has(m.ref)){note(waiting.get(m.ref),m.text,m.ok?'ok':'wait');waiting.delete(m.ref);}
  listeners.forEach(f=>f(m));
});
document.addEventListener('DOMContentLoaded',()=>{
  const css=document.createElement('style');
  css.textContent='.pu-note{display:inline-block;margin:6px 0 0 10px;font:14px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:inherit}.pu-note[data-state=ok]{color:#1a6b45;font-weight:600}.pu-note[data-state=wait]{color:#8a4b00;font-weight:600}header .pu-note{color:inherit!important}@media print{.pu-note{display:none}}';
  document.head.append(css);
});
window.PU_FRAME={send,request,note,onMessage:f=>listeners.push(f)};
})();
