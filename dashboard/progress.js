'use strict';
/* Your progress and scores, remembered in this browser only. Nothing is sent anywhere.
   The course bar on lesson pages and the quiz recorder on quiz pages use the same keys
   (see tools/lesson_nav.js and tools/quiz_recorder.js). */
const Progress=(()=>{
  const DONE='pythonUniversity.done.v1', SCORES='pythonUniversity.scores.v1';
  let ok=true;
  const load=(key,fallback)=>{try{return JSON.parse(localStorage.getItem(key)||'null')??fallback;}catch(e){ok=false;return fallback;}};
  const store=(key,value)=>{try{localStorage.setItem(key,JSON.stringify(value));}catch(e){ok=false;}};
  let done=new Set(load(DONE,[])), scores=load(SCORES,{});
  addEventListener('storage',e=>{
    if(e.key!==DONE&&e.key!==SCORES)return;
    done=new Set(load(DONE,[]));scores=load(SCORES,{});
    if(Progress.onchange)Progress.onchange();
  });
  return {
    has:id=>done.has(id),
    set(id,value){value?done.add(id):done.delete(id);store(DONE,[...done]);},
    toggle(id){this.set(id,!done.has(id));return done.has(id);},
    count:()=>done.size,
    /* Attempts for one item, oldest first: {pct, at, groups?:[{name,got,max}], source}. */
    attempts:id=>scores[id]||[],
    /* The first attempt is the grade (policy: repeats never replace it); the latest shows mastery. */
    grade:id=>(scores[id]||[])[0],
    latest:id=>(scores[id]||[]).at(-1),
    record(id,attempt){
      const list=scores[id]=scores[id]||[];
      const same=attempt.attempt&&list.findIndex(a=>a.attempt===attempt.attempt);
      if(same>=0&&same!==false)list[same]=attempt;else list.push(attempt);
      store(SCORES,scores);done.add(id);store(DONE,[...done]);
    },
    forget(id){delete scores[id];store(SCORES,scores);},
    scored:()=>Object.keys(scores).filter(id=>scores[id].length),
    clear(){done.clear();scores={};store(DONE,[]);store(SCORES,{});},
    get available(){return ok;},
    onchange:null,
  };
})();
