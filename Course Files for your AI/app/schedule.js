'use strict';
/* The student's schedule: when everything is due, and what is open.

   The plan gives every item a date, worked out from the setup choices. The plan is what
   counts: work is late only after its plan date.

   The timeline is what the student sees. When lessons are finished early, the remaining
   dates move up. A timeline date is never later than the plan date, so working ahead
   can only help. If the student slows down again, the dates slide back to the plan.

   Lessons and homework open one at a time, in order (see isOpen).

   Stage work is everything between the lessons that the calendar does not list: workshops,
   midterms, projects, the final and the steps around the four Python exams. It has one fixed
   order, the order of the course list. */
(function () {
  const PU = window.PU;
  const C = window.PU_COURSE;
  const {iso, parse, addDays, today, offDay} = PU.dates;
  const st = () => PU.store.get();

  // The calendar is walked again after every change, so each answer about a day is kept.
  const keep = f => { const seen = {}; return x => (x in seen ? seen[x] : (seen[x] = f(x))); };
  const nextDay = keep(d => addDays(d, 1));
  const weekday = keep(d => parse(d).getDay());
  const localDay = keep(at => iso(new Date(at)));

  const byId = {};
  C.items.forEach((it, i) => { it.order = i; byId[it.id] = it; });
  PU.item = id => byId[id];
  PU.items = C.items;

  const EXAM_KINDS = new Set(['workshop', 'certprep', 'certpractice', 'certexam']);
  const STAGE_KINDS = new Set(['midterm', 'project', 'capstone', 'final', ...EXAM_KINDS]);
  // Finished with a click. Everything else is finished when it is submitted.
  const CLICKED = new Set(['class', 'workshop', 'certprep', 'certexam']);
  const LESSONS = C.items.filter(i => i.kind === 'class');
  const HOMEWORK = C.items.filter(i => i.kind === 'hw').sort((a, b) => byId[a.after].n - byId[b.after].n);
  const PACKS = C.items.filter(i => i.kind === 'lab').map(lab => ({lab, quiz: byId['QUIZ' + lab.id.slice(3)]}));
  const STAGE = C.items.filter(i => STAGE_KINDS.has(i.kind) && !i.extra);
  const lessonNo = {};      // lesson number -> lesson
  LESSONS.forEach(l => { lessonNo[l.n] = l; });
  const LAST = LESSONS[LESSONS.length - 1].n;

  function defaultSetup(start) {
    return {
      start, startPack: 1, studyDays: [1, 2, 3, 4, 5], perDay: 1, labDays: [6], labsPerDay: 2,
      holidays: 'us', customHolidays: [], breaks: [], latePolicy: false,
      gradeMode: 'builtin', lockedDue: {}, pausedFrom: null, classTime: '',
      exams: true,      // the workshops and steps that get the student ready for the Python exams
      examBreak: 'ask', // a week off after each exam: 'ask' at the exam, or 'always' plan one
      from: null,       // set by a re-plan: everything not in `fixed` starts here
      fixed: {},        // item id -> {due, done}: work finished before the last re-plan keeps its date
      hold: false,      // the student chose `from`: dates do not move up before it until a lesson is finished
    };
  }

  /* Where an item sits on the path when several share a day. Homework follows its lesson.
     Labs and quizzes come after the day's lessons, stage work after the lessons it needs. */
  function place(it) {
    if (it.kind === 'class') return it.n * 10;
    if (it.kind === 'hw') return byId[it.after].n * 10 + 5;
    if (it.kind === 'lab') return 1e5 + it.pack * 10;
    if (it.kind === 'quiz') return 1e5 + it.pack * 10 + 5;
    return it.pack * 30 + 8 + STAGE.indexOf(it) / 100;
  }

  /* Walk the calendar and give every item a date.
     Lessons and stage work take study-day slots. Stage work goes first, in its own order, once
     the lesson, quiz or project before it is done. Homework is due the next study day, or with
     the next lesson or workshop when that is the same day. A pack's lab and quiz go on the first
     lab day with room after the pack's last lesson. Everything waits for the lessons and labs
     before it, also when a student who went back to an earlier start has done some of it already.
       from    first day to place anything on
       fixed   id -> {due, done}: items that already have a date
       used    date -> slots already used that day
       packs   date -> packs already worked on that day
       floor   nothing is due before this day (default: from)
       cap     id -> {due}: the latest date an item may get
       gaps    [{slot, date}]: how progress saved by the first version kept re-plans */
  function walk(setup, o) {
    const out = {};           // id -> {due, seq, periods:[dates] for stage work}
    const cap = o.cap || {}, floor = o.floor || o.from;
    for (const id in o.fixed) if (byId[id]) out[id] = Object.assign({seq: place(byId[id])}, o.fixed[id]);
    const isLeft = it => inCourse(it, setup) && !out[it.id];
    const on = id => out[id].done || out[id].due;
    const studyDays = new Set(setup.studyDays);
    const labDays = new Set((setup.labDays || []).length ? setup.labDays : setup.studyDays);
    const perDay = Math.max(1, setup.perDay | 0);
    const labsPerDay = Math.max(1, setup.labsPerDay | 0);
    const rest = [];          // weeks off planned after exams: {name, from, to}
    const free = d => !!offDay(setup, d) || rest.some(r => r.from <= d && d <= r.to);
    const isStudy = d => studyDays.has(weekday(d)) && !free(d);
    const isLab = d => labDays.has(weekday(d)) && !free(d);
    const first = (d, ok) => { for (let n = 0; n < 800 && !ok(d); n++) d = nextDay(d); return d; };
    const later = (a, b) => (a > b ? a : b);
    const sooner = (a, b) => (b && b < a ? b : a);
    const put = (it, due, seq, periods) => {
      const top = cap[it.id] || {};
      out[it.id] = {due: sooner(due, top.due), seq};
      if (periods) out[it.id].periods = periods.map((d, i) => sooner(d, (top.periods || [])[i]));
    };

    const lessons = LESSONS.filter(l => l.n > 0 && isLeft(l));
    const works = STAGE.filter(isLeft).map(it => ({it, left: it.periods, dates: []}));
    const homework = HOMEWORK.filter(isLeft);
    const packs = PACKS.filter(p => isLeft(p.lab) || isLeft(p.quiz));
    const load = Object.assign({}, o.packs);
    const placed = [];        // packs with a lab day from this walk, in order
    const taught = [];        // lessons with a day from this walk, in order
    // Whether every lesson up to number n has a day, and the last of those days.
    const reached = n => !lessons.length || lessons[0].n > n;
    const reachedOn = lesson => { const last = taught.findLast(l => l.n <= lesson.n); return last ? later(on(last.id), on(lesson.id)) : on(lesson.id); };

    const placeHomework = () => {
      while (homework.length && reached(byId[homework[0].after].n)) {
        const it = homework.shift(), n = byId[it.after].n, day = reachedOn(byId[it.after]), next = lessonNo[n + 1];
        // The next lesson or workshop waits for this homework, so when it is on the same day the homework is too.
        const sameDay = (next && out[next.id] && out[next.id].due === day) || works.some(w => 3 * w.it.pack >= n && w.dates.includes(day) && !w.left);
        put(it, sameDay ? later(day, floor) : first(later(nextDay(day), floor), isStudy), place(it));
      }
    };
    const placeLabs = () => {
      while (packs.length && reached(3 * packs[0].lab.pack)) {
        const {lab, quiz} = packs.shift(), before = placed[placed.length - 1];
        const from = later(out[lab.id] ? on(lab.id) : nextDay(reachedOn(byId[lab.after])), before ? before.day : floor);
        const day = first(later(from, floor), d => isLab(d) && (load[d] || 0) < labsPerDay);
        load[day] = (load[day] || 0) + 1;
        placed.push({lab, quiz, day, both: !out[lab.id]});
        if (!out[lab.id]) put(lab, day, place(lab));
        if (!out[quiz.id]) put(quiz, day, place(quiz));
      }
    };
    /* A week off after an exam. Labs that were planned for those days wait too. When the exam moves up,
       the week begins after the work that the plan has on one of its days. */
    const takeWeekOff = (it, day) => {
      const left = C.items.filter(x => cap[x.id] && !(out[x.id] && out[x.id].due <= day)).map(x => cap[x.id].due);
      for (let d = day; d; ) { day = d; d = left.find(due => due > day && due <= addDays(day, 7)); }
      rest.push({name: 'Week off after ' + it.cert, from: nextDay(day), to: addDays(day, 7)});
      while (placed.length && placed[placed.length - 1].day > day) {
        const p = placed.pop();
        load[p.day]--;
        delete out[p.quiz.id];
        if (p.both) delete out[p.lab.id];
        packs.unshift(p);
      }
    };
    // Workshops and projects can follow on the same day. After a quiz, a review session or a practice exam comes a new day.
    const sameDay = new Set(['class', 'workshop', 'project']);
    const ready = (it, day) => {
      const before = byId[it.after], isBefore = p => p.lab.pack <= it.pack;
      if (!reached(3 * it.pack) || (!afterLesson(it) && (packs.some(isBefore) || placed.some(p => isBefore(p) && on(p.quiz.id) >= day)))) return false;
      return !inCourse(before, setup) || (!!out[before.id] && (on(before.id) < day || (sameDay.has(before.kind) && on(before.id) === day)));
    };

    placeLabs();              // packs whose lessons are finished already
    const gaps = (o.gaps || []).slice().sort((a, b) => a.slot - b.slot);
    let slot = 0;
    for (let day = o.from, guard = 0; (lessons.length || works.some(w => w.left)) && guard < 4000; day = nextDay(day), guard++) {
      while (gaps.length && gaps[0].slot <= slot) day = later(gaps.shift().date, day);
      if (!isStudy(day)) continue;
      for (let n = (o.used || {})[day] || 0; n < perDay; n++) {
        const next = lessons[0];
        let work = works.find(w => w.left);
        if (work && !ready(work.it, day)) work = null;
        // Working ahead keeps the plan's order when either could come next.
        if (work && next && cap[work.it.id] && cap[next.id] && cap[next.id].due < cap[work.it.id].due) work = null;
        if (work) {
          // Work periods that have passed count. The last one, the due date, cannot be in the past.
          if (work.left === 1 && day < floor) break;
          work.dates.push(day);
          if (!--work.left) {
            const before = next ? next.n - 1 : LAST;
            put(work.it, day, before * 10 + 8 + STAGE.indexOf(work.it) / 100, work.dates);
            if (work.it.kind === 'certexam' && setup.examBreak === 'always') { takeWeekOff(work.it, out[work.it.id].due); break; }
          }
        } else if (next && day >= floor) {
          put(next, day, place(next));
          taught.push(lessons.shift());
        } else break;
        slot++;
        if (gaps.length && gaps[0].slot <= slot) break;
      }
      placeHomework();
      placeLabs();
    }
    placeHomework();
    placeLabs();
    // The warm-up is on the day of Lesson 1.
    if (lessonNo[0] && isLeft(lessonNo[0]) && out[lessonNo[1].id]) put(lessonNo[0], out[lessonNo[1].id].due, 0);
    return table(out, rest);
  }

  // Items with dates -> the same items, grouped by day, the last date and the weeks off after exams.
  function table(items, rest) {
    const days = {};
    let finish = '';
    for (const id in items) {
      const e = items[id];
      if (!e.due) continue;
      for (const d of e.periods || [e.due]) (days[d] = days[d] || []).push(id);
      if (e.due > finish) finish = e.due;
    }
    for (const d in days) days[d].sort((a, b) => items[a].seq - items[b].seq);
    return {items, days, finish, rest: rest || []};
  }

  /* What this student does. Someone who starts later in the course skips the packs before that
     point. Someone who leaves the exams out skips their steps, and the workshops that no midterm
     asks about. Extra practice is never part of the schedule. */
  function inCourse(it, setup) {
    const s = setup || st().setup || {};
    return !it.extra && it.pack >= (s.startPack || 1) && (s.exams !== false || !EXAM_KINDS.has(it.kind) || !!it.needed);
  }
  // Part of the packs before the place where the student started.
  const isSkipped = it => !it.extra && it.pack < ((st().setup || {}).startPack || 1);

  /* The plan for a set of choices. Nothing is due while the course is paused. */
  function build(setup) {
    const fixed = Object.assign({}, setup.fixed);
    // A lesson that was marked as not finished after a re-plan needs a new date.
    for (const id in fixed) if (!finishedOn(id)) delete fixed[id];
    const plan = walk(Object.assign({}, setup, {pausedFrom: null}), {from: setup.from || setup.start, fixed, gaps: setup.replans});
    if (!setup.pausedFrom) return plan;
    for (const id in plan.items) {
      const e = plan.items[id];
      if (e.due >= setup.pausedFrom && !fixed[id]) plan.items[id] = {due: '', next: e.due, seq: e.seq};
    }
    return table(plan.items);
  }

  /* The dates to show: finished work on the day it was finished (or was due, if it was late),
     and the rest moved up when lessons were finished early. */
  function moveUp(setup, plan) {
    const t = today(), waiting = setup.hold ? setup.fixed : {};
    const fixed = {}, used = {}, packs = {};
    let last = '';            // the day the latest lesson or stage work was finished
    for (const it of C.items) {
      const done = finishedOn(it.id), e = plan.items[it.id];
      if (!done || !e) continue;
      fixed[it.id] = {due: e.due && e.due < done ? e.due : done, done};
      if (it.kind === 'quiz' && done === t) packs[t] = (packs[t] || 0) + 1;
      if (isSlot(it) && !waiting[it.id]) {
        // A project fills the periods the plan gave it that day, or its whole share when it was finished on another day.
        const periods = (e.periods || []).filter(d => d === done).length;
        used[done] = (used[done] || 0) + (periods || Math.min(it.periods || 1, setup.perDay));
        if (done > last) last = done;
      }
    }
    if (last && !setup.pausedFrom) {
      const line = walk(setup, {from: last, fixed, used, packs, floor: t, cap: plan.items});
      const next = C.items.filter(it => isSlot(it) && line.items[it.id] && !fixed[it.id]).sort(byDate(line.items))[0];
      if (!next || line.items[next.id].due < plan.items[next.id].due) return line;
    }
    // Not ahead: the next step is where the plan has it, and so is everything after it.
    const items = {};
    for (const id in plan.items) items[id] = Object.assign({}, plan.items[id], fixed[id], fixed[id] && {periods: null});
    return table(items, plan.rest);
  }

  // Sort order: by date, then by place on the path.
  const byDate = items => (a, b) => {
    const x = items[a.id] || {}, y = items[b.id] || {};
    return (x.due || x.next || '9999').localeCompare(y.due || y.next || '9999') || x.seq - y.seq || a.order - b.order;
  };
  const isSlot = it => STAGE_KINDS.has(it.kind) || (it.kind === 'class' && it.n > 0);

  // ------------------------------------------------- what is finished and open
  // The day an item was finished, or ''.
  function finishedOn(id) {
    const it = byId[id];
    if (!it) return '';
    let at = st().done[id];
    if (!CLICKED.has(it.kind)) { const sub = st().subs[id]; at = sub && sub.attempts.length ? sub.attempts[0].at : ''; }
    return at ? localDay(at) : '';
  }
  function isFinished(id) {
    // Students who began before the warm-up was part of the dashboard do not need it.
    if (id === 'L000' && st().done.L001) return true;
    return !!finishedOn(id);
  }

  let rev = 0, cached = {};
  PU.store.onChange(() => { rev++; });
  function now() {
    const setup = st().setup;
    if (!setup) return {};
    const t = today();
    if (cached.setup !== setup || cached.rev !== rev || cached.day !== t) {
      const plan = build(setup);
      const line = moveUp(setup, plan);
      const left = list => list.filter(it => inCourse(it, setup) && !isFinished(it.id));
      const pack = PACKS.find(p => left([p.lab, p.quiz]).length);
      cached = {setup, rev, day: t, plan, line, lesson: left(LESSONS)[0], homework: left(HOMEWORK)[0],
                pack: pack ? pack.lab.pack : Infinity, stage: left(STAGE)};
    }
    return cached;
  }
  const timeline = () => now().line || null;
  const plan = () => now().plan || null;

  // Workshops that follow a lesson do not wait for that pack's lab and quiz. Other stage work does.
  const afterLesson = it => byId[it.after].kind === 'class';

  /* Lessons and homework open strictly in order: a lesson, its homework, the next lesson.
     A pack's lab opens after its last lesson, and the quiz after the lab. Stage work opens one
     item at a time when everything before it is finished, and the next lesson waits for it.
     Extra practice opens after the item it adds to. Finished items stay open. */
  function isOpen(id) {
    const it = byId[id], c = now();
    if (!it || !c.setup || isFinished(id)) return true;
    if (it.extra) return !it.after || isFinished(it.after) || !inCourse(byId[it.after]);
    if (!inCourse(it)) return true;
    const lesson = c.lesson ? c.lesson.n : Infinity, homework = c.homework ? byId[c.homework.after].n : Infinity;
    if (it.kind === 'class') return lesson === it.n && homework >= it.n && !c.stage.some(w => goesBefore(w, it));
    if (it.kind === 'hw') return lesson > byId[it.after].n && c.homework === it;
    if (it.kind === 'lab') return lesson > byId[it.after].n && c.pack === it.pack;
    if (it.kind === 'quiz') return c.pack === it.pack && isFinished(byId[it.after].id);
    return lesson > 3 * it.pack && homework > 3 * it.pack && (afterLesson(it) || c.pack > it.pack) && c.stage[0] === it;
  }
  const goesBefore = (work, lesson) => { const e = now().line.items[work.id]; return !!e && e.seq < lesson.n * 10; };

  /* What must be finished before an item opens, in the order to do it. */
  function opensAfter(id) {
    const need = new Set();
    const want = it => { if (inCourse(it) && !need.has(it.id) && !isFinished(it.id)) { need.add(it.id); collect(it); } };
    function collect(it) {
      if (it.extra) return it.after && want(byId[it.after]);
      const last = it.kind === 'class' ? it.n - 1 : it.kind === 'hw' ? byId[it.after].n : 3 * it.pack;
      LESSONS.forEach(l => { if (l.n <= last) want(l); });
      if (it.kind === 'class') STAGE.forEach(w => { if (goesBefore(w, it)) want(w); });
      if (it.kind === 'lab' || it.kind === 'quiz') {
        PACKS.forEach(p => { if (p.lab.pack < it.pack) { want(p.lab); want(p.quiz); } });
        if (it.kind === 'quiz') want(byId[it.after]);
        return;
      }
      HOMEWORK.forEach(h => { const n = byId[h.after].n; if (n < last || (n === last && it.kind !== 'hw')) want(h); });
      if (STAGE_KINDS.has(it.kind)) {
        if (!afterLesson(it)) PACKS.forEach(p => { if (p.lab.pack <= it.pack) { want(p.lab); want(p.quiz); } });
        STAGE.slice(0, STAGE.indexOf(it)).forEach(want);
      }
    }
    if (!byId[id] || isFinished(id)) return [];
    collect(byId[id]);
    return [...need].map(x => byId[x]).sort(byDate(timeline().items));
  }

  // Everything still to do, next things first.
  const upNext = () => C.items.filter(it => inCourse(it) && !isFinished(it.id)).sort(byDate(timeline().items));

  // A lesson or workshop can be marked unfinished only while nothing that follows it is done.
  function canUndo(id) {
    const it = byId[id], at = st().done[id];
    if (!at) return false;
    const follows = x => x.after === id || (it.kind === 'class' ? x.kind === 'class' && it.n > 0 && x.n > it.n && st().done[x.id] >= at : (st().done[x.id] || '') > at || STAGE.indexOf(x) > STAGE.indexOf(it));
    return !C.items.some(x => finishedOn(x.id) && follows(x));
  }

  // ------------------------------------------------------- dates that count
  // The date for the late policy. Work that was late before a re-plan keeps its old date.
  function deadline(id) {
    const s = st().setup;
    return s ? (s.lockedDue || {})[id] || (plan().items[id] || {}).due || '' : '';
  }

  function overdue() {
    if (!plan()) return [];
    const t = today();
    return C.items.filter(it => { const e = plan().items[it.id]; return e && e.due && e.due < t && !isFinished(it.id); });
  }

  // How many study days the next lesson has moved up. 0 when on time or behind.
  function daysAhead() {
    const next = upNext().find(isSlot);
    if (!next) return 0;
    const due = timeline().items[next.id].due, planned = plan().items[next.id].due, s = st().setup;
    let n = 0;
    for (let d = due; d && d < planned && n < 400; d = nextDay(d)) if (s.studyDays.includes(weekday(d)) && !offDay(s, d)) n++;
    return n;
  }

  // -------------------------------------------------- changing the plan
  /* Choices for the same course with the unfinished part laid out again from a new day.
     Finished work keeps its dates. Work that was not in the course when it was finished gets that day. */
  function anchored(setup, from) {
    const old = plan().items, fixed = {};
    for (const it of C.items) {
      const done = finishedOn(it.id);
      if (done && (old[it.id] || inCourse(it, setup))) fixed[it.id] = {due: (old[it.id] || {}).due || done, done};
    }
    const next = Object.assign({}, setup, {from, fixed, pausedFrom: null, lockedDue: Object.assign({}, setup.lockedDue)});
    delete next.replans;
    // Under the late policy, work that is late already keeps its old date for the penalty.
    if (setup.latePolicy) overdue().forEach(it => { next.lockedDue[it.id] = next.lockedDue[it.id] || old[it.id].due; });
    return next;
  }

  /* Move everything unfinished so that the next lesson is on `from`. */
  function replan(from, why) {
    st().setup = Object.assign(anchored(st().setup, from), {hold: true});
    st().log.push({at: PU.dates.stamp(), what: why || 'Re-planned remaining dates from ' + from});
    PU.store.save('replan');
  }

  const lessons = setup => LESSONS.filter(l => l.n > 0 && inCourse(l, setup));
  // The start date can still move until something other than the warm-up is finished.
  const started = setup => C.items.some(it => it.id !== 'L000' && inCourse(it, setup) && isFinished(it.id));

  /* New choices from the setup screens. Once the student has started, they apply to the
     work that is left, from the next lesson's date on, but not before `soonest`. When they lead
     to packs where nothing is finished yet, the course starts anew on the day of the next lesson. */
  const DATES = ['startPack', 'studyDays', 'perDay', 'labDays', 'labsPerDay', 'holidays', 'customHolidays', 'breaks', 'exams', 'examBreak'];
  // A course set up before a choice existed has its default.
  const choice = (setup, k) => JSON.stringify(k in setup ? setup[k] : defaultSetup('')[k]);
  function withChoices(next, soonest) {
    const old = st().setup;
    if (old && old.start !== next.start && !started()) {
      next = Object.assign({fixed: {}}, next, {from: null, hold: true});
      delete next.replans;
    }
    if (!old || !started() || DATES.every(k => choice(old, k) === choice(next, k))) return next;
    const anew = !started(next), work = upNext().filter(isSlot)[0], t = soonest || today();
    const e = work ? (anew ? timeline() : plan()).items[work.id] : {}, from = (e.periods || [e.due])[0] || t;
    const moved = anchored(next, from > t ? from : t);
    moved.pausedFrom = old.pausedFrom;
    moved.hold = anew || (!!old.hold && !C.items.some(it => isSlot(it) && isFinished(it.id) && !old.fixed[it.id]));
    if (anew) moved.start = moved.from;
    return moved;
  }

  // ---------------------------------------------------------- weeks off
  // Breaks that are not over yet: the ones from the setup, and the weeks off planned after exams.
  const breaks = () => (st().setup.breaks || []).concat(timeline().rest).filter(b => b.to >= today()).sort((a, b) => a.from.localeCompare(b.from));
  // Why a day has no work: a holiday, a break, a pause. '' on other days.
  const dayOff = d => offDay(st().setup, d) || (timeline().rest.find(r => r.from <= d && d <= r.to) || {name: ''}).name;

  /* A week without work from a day on. Everything planned for that day or later moves back.
     Called again before it begins, the week moves to the new day, or goes away without one. */
  function weekOff(name, from) {
    const setup = st().setup, t = today();
    const list = setup.breaks.filter(b => b.name !== name || b.from <= t);
    if (from) list.push({name, from, to: addDays(from, 6)});
    st().setup = withChoices(Object.assign({}, setup, {breaks: list}), from === nextDay(t) ? from : t);
    PU.store.save('break');
  }

  // Back to work before a break is over. The next lesson is today, and the plan keeps its later dates.
  function endBreak() {
    const setup = st().setup, t = today(), yesterday = addDays(t, -1);
    const list = setup.breaks.map(b => (b.from <= t && t <= b.to ? Object.assign({}, b, {to: yesterday}) : b)).filter(b => b.from <= b.to);
    st().setup = Object.assign(withChoices(Object.assign({}, setup, {breaks: list})), {hold: false});
    PU.store.save('break');
  }

  PU.schedule = {defaultSetup, build, get: timeline, plan, inCourse, isSkipped, isFinished, finishedOn, isOpen, opensAfter, upNext, canUndo,
                 deadline, overdue, daysAhead, replan, anchored, withChoices, lessons, started, breaks, dayOff, weekOff, endBreak,
                 isStage: it => STAGE_KINDS.has(it.kind), isClicked: it => CLICKED.has(it.kind)};
})();
