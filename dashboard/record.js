'use strict';
const Ledger = (() => {
  const tracks = ['PCEP','PCAP','PCPP1','PCPP2'];
  const activities = new Set(COURSE.rows.filter(r=>r.path).map(r=>r.id));
  const extra = ['Portfolio 1','Stage 1 practice','Stage 1 midterm',
    'Portfolio 2','Stage 2 midterm','Portfolio 3','Stage 3 midterm',
    'Portfolio 4','Stage 4 midterm','Stage 4 fallback','Stage 5 midterm',
    'Stage 5 capstone','Stage 5 final',...tracks];
  const blank = () => ({format:'python-university-desk',version:1,events:[]});
  const shape = (x,keys) => x && typeof x === 'object' && !Array.isArray(x)
    && Object.keys(x).sort().join('|')===keys.slice().sort().join('|')
    && keys.every(key=>Object.hasOwn(x,key));
  const text = (s,n) => typeof s==='string' && s.length<=n && s.trim().length>0;
  const score = n => Number.isFinite(n) && n>=0 && n<=100;
  function validate(data) {
    if (!shape(data,['format','version','events']) || data.format!==blank().format ||
        data.version!==1 || !Array.isArray(data.events) || data.events.length>50000)
      throw Error('Choose a Study Desk v1 JSON export with up to 50,000 entries.');
    const ids=new Set(), graded=new Set();
    let last='';
    for (const [i,e] of data.events.entries()) {
      const fail=()=>{throw Error('Invalid or duplicate record at entry '+(i+1)+'.');};
      const common=['id','at','type','item'];
      if (!e || !text(e.id,80) || ids.has(e.id) || !text(e.at,24) ||
          !Number.isFinite(Date.parse(e.at)) || new Date(e.at).toISOString()!==e.at ||
          e.at<last || Date.parse(e.at)>Date.now()+60000) fail();
      ids.add(e.id); last=e.at;
      if (e.type==='attempt') {
        if (!shape(e,[...common,'skill','raw','grade','feedback','exam']) ||
            !(activities.has(e.item)||extra.includes(e.item)) || !text(e.skill,80) ||
            !score(e.raw) || !(e.grade===null || score(e.grade)) ||
            typeof e.feedback!=='string'||e.feedback.length>1000 ||
            (tracks.includes(e.item) ? !text(e.exam,60) || e.grade!==null : e.exam!=='')) fail();
        if (e.grade!==null) {
          if (graded.has(e.item)) fail();
          graded.add(e.item);
        }
      } else if (e.type==='review') {
        if (!shape(e,[...common,'recalled']) || typeof e.recalled!=='boolean' ||
            !text(e.item,32) || !/^\d+:\d+$/.test(e.item)) fail();
        const [deck,index]=e.item.split(':');
        if (!COURSE.decks[deck]?.[index]) fail();
      } else if (!['done','reopen'].includes(e.type) || !shape(e,common) || !activities.has(e.item)) fail();
    }
    return data;
  }
  const central = date => new Intl.DateTimeFormat('sv-SE',{timeZone:'America/Chicago',year:'numeric',month:'2-digit',day:'2-digit'}).format(date);
  function nextReview(e,streak) {
    const day=new Date(central(new Date(e.at))+'T12:00:00Z');
    day.setUTCDate(day.getUTCDate()+[1,1,3,7,14,30][Math.min(streak,5)]);
    while (day.getUTCDay()===0 || COURSE.breaks.includes(day.toISOString().slice(0,10)))
      day.setUTCDate(day.getUTCDate()+1);
    return day.toISOString().slice(0,10);
  }
  function summarize(record) {
    const done=new Set(['class-L001']),skills=new Map(),grades=new Map(),reviews=new Map();
    const exams=new Map(tracks.map(t=>[t,new Set()]));
    const attempts=[];
    for (const e of record.events) {
      if(e.type==='review'){
        const streak=e.recalled?(reviews.get(e.item)?.streak||0)+1:0;
        reviews.set(e.item,{streak,due:nextReview(e,streak)});
      }else if(e.type==='reopen'){if(!grades.has(e.item))done.delete(e.item);}
      else if(e.type==='done') done.add(e.item);
      else {
        attempts.push(e);
        if(e.exam){
          const id=e.exam.trim().toUpperCase();
          const form=id.replace(new RegExp('^(?:'+e.item+'[- _]*)?(?:FORM[- _]*)?([ABC])$'),'$1');
          if(e.raw>=90) exams.get(e.item).add(form);
          continue;
        }
        done.add(e.item);
        skills.set(e.skill.trim().toLowerCase(),e);
        if(e.grade!==null) grades.set(e.item,e.grade);
      }
    }
    return {done,skills,grades,reviews,exams,attempts};
  }
  function status(row,s,now=new Date()){
    if(!row.path) return 'Planned';
    if(s.done.has(row.id))return row.type==='class'?'Complete':s.grades.has(row.id)?'Graded':'Submitted';
    if(row.deadline && Date.parse(row.deadline)<now.getTime())return 'Overdue';
    return row.date<central(now)?'Outstanding':'Scheduled';
  }
  return {blank,validate,summarize,central,status,tracks,extra};
})();
