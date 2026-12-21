'use strict';
/* Dashboard core: saved progress, the course folder, dates, the schedule and grades.
   Everything here works offline from file://. */
(function () {
  const PU = window.PU = window.PU || {};
  const C = window.PU_COURSE;
  const KEY = 'pythonUniversity.dashboard.v1';
  const DAY = 864e5;

  // ------------------------------------------------------------------ state
  function blank() {
    return {
      version: 1,
      welcomed: false,           // saw the Chrome pop-up
      setup: null,               // schedule choices; null until setup is finished
      done: {},                  // lesson id -> ISO time marked done
      subs: {},                  // item id -> {attempts:[...]}
      drafts: {},                // item id -> {files, answers, started}
      exits: {},                 // lesson id -> {text, at}: exit tickets, saved as the student types
      outbox: {},                // path -> text: files waiting for the course folder to be connected
      ai: {},                    // item id -> grade from the student's own AI (mirrors grades/ai_grades.js)
      log: [],                   // short history of re-plans, pauses and start-date moves
      saved: null,
    };
  }

  let state = blank();
  const listeners = [];
  /* Progress is kept twice in Chrome. localStorage is written at once but holds only
     about 5 MB, which a finished course with many retries can outgrow. IndexedDB has
     room to spare. The newer copy wins when the page opens. */
  let writing = false, latest = null;
  async function keep(text) {
    latest = text;
    if (writing || !PU.folder) return;
    writing = true;
    try {
      while (latest != null) { const next = latest; latest = null; await PU.folder.db.put('progress', next); }
    } catch (e) { console.warn('progress copy not saved', e); }
    writing = false;
  }
  const store = {
    get: () => state,
    blank,
    async load() {
      const copies = [];
      try { copies.push(localStorage.getItem(KEY)); } catch (e) { console.warn(e); }
      try { copies.push(await PU.folder.db.get('progress')); } catch (e) { console.warn(e); }
      let best = null;
      for (const raw of copies) {
        if (!raw) continue;
        try {
          const found = JSON.parse(raw);
          if (!best || (found.saved || '') > (best.saved || '')) best = found;
        } catch (e) { console.warn('progress not readable', e); }
      }
      if (best) state = Object.assign(blank(), best);
      return state;
    },
    save(reason) {
      if (elsewhere) return;
      state.saved = new Date().toISOString();
      const text = JSON.stringify(state);
      try { localStorage.setItem(KEY, text); } catch (e) { console.warn('localStorage is full; IndexedDB holds the progress', e); }
      keep(text);
      PU.folder && PU.folder.saveProgress(state).catch(() => {});
      listeners.forEach(f => f(reason));
    },
    replace(next) {
      state = Object.assign(blank(), next);
      store.save('replace');
    },
    reset() { state = blank(); store.save('reset'); },
    onChange(f) { listeners.push(f); },
  };
  PU.store = store;

  // Two open tabs would overwrite each other's progress. The tab that did not make the
  // last change stops saving and asks to be reloaded.
  let elsewhere = false;
  window.addEventListener('storage', e => {
    if (e.key !== KEY || !e.newValue || elsewhere) return;
    elsewhere = true;
    if (PU.otherTab) PU.otherTab();
  });

  // ------------------------------------------------------------------ dates
  const iso = d => {
    const z = new Date(d.getTime() - d.getTimezoneOffset() * 6e4);
    return z.toISOString().slice(0, 10);
  };
  const parse = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const addDays = (s, n) => { const d = parse(s); d.setDate(d.getDate() + n); return iso(d); };
  const today = () => (PU.clock ? PU.clock() : iso(new Date()));
  const diff = (a, b) => Math.round((parse(b) - parse(a)) / DAY);
  const WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const fmt = (s, opts) => parse(s).toLocaleDateString(undefined, opts || {weekday: 'short', month: 'short', day: 'numeric', year: 'numeric'});

  // US federal holidays, with the usual observed-day shift.
  function nth(year, month, weekday, n) {
    const d = new Date(year, month, 1);
    let count = 0;
    while (true) {
      if (d.getDay() === weekday && ++count === n) return iso(d);
      d.setDate(d.getDate() + 1);
    }
  }
  function last(year, month, weekday) {
    const d = new Date(year, month + 1, 0);
    while (d.getDay() !== weekday) d.setDate(d.getDate() - 1);
    return iso(d);
  }
  function observed(s) {
    const d = parse(s);
    if (d.getDay() === 6) d.setDate(d.getDate() - 1);
    else if (d.getDay() === 0) d.setDate(d.getDate() + 1);
    return iso(d);
  }
  const holidayCache = {};
  function usHolidays(year) {
    if (holidayCache[year]) return holidayCache[year];
    const list = [
      ['New Year\'s Day', observed(year + '-01-01')],
      ['Martin Luther King Jr. Day', nth(year, 0, 1, 3)],
      ['Presidents Day', nth(year, 1, 1, 3)],
      ['Memorial Day', last(year, 4, 1)],
      ['Juneteenth', observed(year + '-06-19')],
      ['Independence Day', observed(year + '-07-04')],
      ['Labor Day', nth(year, 8, 1, 1)],
      ['Columbus Day', nth(year, 9, 1, 2)],
      ['Veterans Day', observed(year + '-11-11')],
      ['Thanksgiving', nth(year, 10, 4, 4)],
      ['Christmas Day', observed(year + '-12-25')],
    ];
    return (holidayCache[year] = list);
  }

  function offDay(setup, s) {
    if (setup.holidays === 'us') {
      const hit = usHolidays(+s.slice(0, 4)).find(h => h[1] === s);
      if (hit) return hit[0];
    }
    if ((setup.customHolidays || []).includes(s)) return 'Holiday';
    for (const b of setup.breaks || []) if (s >= b.from && s <= b.to) return b.name || 'Break';
    if (setup.pausedFrom && s >= setup.pausedFrom) return 'Paused';
    return '';
  }

  PU.dates = {iso, parse, addDays, today, diff, fmt, WEEKDAYS, usHolidays, offDay};

  // --------------------------------------------------------------- schedule
  const byId = {};
  C.items.forEach((it, i) => { it.order = i; byId[it.id] = it; });
  PU.item = id => byId[id];
  PU.items = C.items;
  const SLOT_KINDS = new Set(['class', 'midterm', 'project', 'capstone', 'final']);

  function defaultSetup(start) {
    return {
      start, studyDays: [1, 2, 3, 4, 5], perDay: 1, labDays: [6], labsPerDay: 2,
      holidays: 'us', customHolidays: [], breaks: [], latePolicy: false,
      gradeMode: 'builtin', replans: [], lockedDue: {}, pausedFrom: null, classTime: '',
    };
  }

  /* Walk the calendar from the start date and give every item a date.
     Lessons and stage work (midterms, projects, the final) use study-day slots;
     homework is due the study day after its lesson; each pack's lab and quiz go
     on the first lab day after the pack's last lesson with room left. */
  function buildSchedule(setup, opts) {
    const out = {};          // id -> {due, start, periods:[dates]}
    const days = {};         // date -> [ids]
    const put = (date, id) => { (days[date] = days[date] || []).push(id); };
    const limit = (opts && opts.limitDays) || 4000;
    const classes = C.items.filter(i => i.kind === 'class');
    const stageWork = C.items.filter(i => SLOT_KINDS.has(i.kind) && i.kind !== 'class');
    const hws = C.items.filter(i => i.kind === 'hw');
    const labs = C.items.filter(i => i.kind === 'lab');
    const replans = (setup.replans || []).slice().sort((a, b) => a.slot - b.slot);
    const studyDays = new Set(setup.studyDays);
    const labDays = new Set(setup.labDays || []);
    const perDay = Math.max(1, setup.perDay | 0);
    const labsPerDay = Math.max(1, setup.labsPerDay | 0);
    const isStudy = d => studyDays.has(parse(d).getDay()) && !offDay(setup, d);
    const isLab = d => labDays.has(parse(d).getDay()) && !offDay(setup, d);

    let day = setup.start;
    let slot = 0, ci = 0, guard = 0;
    const pendingWork = stageWork.map(w => ({item: w, left: w.periods, dates: []}));
    const labQueue = [];      // labs whose lesson is scheduled
    const labLoad = {};
    let li = 0;
    const doneDates = {};     // id -> date it was scheduled (for dependencies)

    const ready = w => {
      const dep = doneDates[w.item.after];
      return dep && dep < day;
    };
    const placeLabs = () => {
      // Give each lab whose last lesson is scheduled the first lab day after that lesson.
      while (li < labs.length && doneDates[labs[li].after]) {
        labQueue.push(labs[li]);
        li++;
      }
      while (labQueue.length) {
        const lab = labQueue[0];
        let d = addDays(doneDates[lab.after], 1);
        let tries = 0;
        if (labDays.size) {
          while (!(isLab(d) && (labLoad[d] || 0) < labsPerDay) && tries++ < 800) d = addDays(d, 1);
        } else {
          while (!(isStudy(d) && (labLoad[d] || 0) < labsPerDay) && tries++ < 800) d = addDays(d, 1);
        }
        labLoad[d] = (labLoad[d] || 0) + 1;
        out[lab.id] = {due: d};
        put(d, lab.id);
        const quiz = 'QUIZ' + lab.id.slice(3);
        out[quiz] = {due: d};
        put(d, quiz);
        doneDates[lab.id] = d;
        doneDates[quiz] = d;
        labQueue.shift();
      }
    };
    const placeHomework = () => {
      for (const hw of hws) {
        if (out[hw.id] || !doneDates[hw.after]) continue;
        let d = addDays(doneDates[hw.after], 1), tries = 0;
        while (!isStudy(d) && tries++ < 800) d = addDays(d, 1);
        out[hw.id] = {due: d};
        put(d, hw.id);
      }
    };

    while ((ci < classes.length || pendingWork.some(w => w.left > 0)) && guard++ < limit) {
      while (replans.length && replans[0].slot <= slot) {
        if (replans[0].date > day) day = replans[0].date;
        replans.shift();
      }
      if (isStudy(day)) {
        let used = 0;
        while (used < perDay) {
          const work = pendingWork.find(w => w.left > 0 && ready(w));
          if (work) {
            work.dates.push(day);
            work.left--;
            put(day, work.item.id);
            if (!work.left) {
              out[work.item.id] = {due: day, start: work.dates[0], periods: work.dates.slice()};
              doneDates[work.item.id] = day;
            }
          } else if (ci < classes.length) {
            const c = classes[ci++];
            out[c.id] = {due: day};
            put(day, c.id);
            doneDates[c.id] = day;
          } else {
            break;
          }
          used++;
          slot++;
          // Stop the day early if the next slot belongs to a replanned position.
          if (replans.length && replans[0].slot <= slot) break;
        }
        placeLabs();
        placeHomework();
      }
      day = addDays(day, 1);
    }
    placeLabs();
    placeHomework();
    // Keep the due dates students were already late on when they re-planned.
    for (const id in setup.lockedDue || {}) if (out[id]) out[id].penaltyDue = setup.lockedDue[id];
    let finish = setup.start;
    for (const id in out) if (out[id].due > finish) finish = out[id].due;
    return {items: out, days, finish, slots: slot};
  }

  let cache = null, cacheKey = '';
  function schedule() {
    const s = state.setup;
    if (!s) return null;
    const k = JSON.stringify(s);
    if (k !== cacheKey) { cache = buildSchedule(s); cacheKey = k; }
    return cache;
  }

  // Slot number of the first unfinished lesson or stage task, for re-planning.
  function firstOpenSlot() {
    const sch = schedule();
    const slotItems = [];
    Object.keys(sch.days).sort().forEach(d => sch.days[d].forEach(id => {
      if (SLOT_KINDS.has(byId[id].kind)) slotItems.push(id);
    }));
    const seen = new Set();
    let slot = 0;
    for (const id of slotItems) {
      if (!isFinished(id)) return slot;
      // A project spans several slots; count each of its periods.
      slot++;
      seen.add(id);
    }
    return slot;
  }

  function isFinished(id) {
    const it = byId[id];
    if (!it) return false;
    if (it.kind === 'class') return !!state.done[id];
    return !!(state.subs[id] && state.subs[id].attempts.length);
  }

  function overdue() {
    const sch = schedule();
    if (!sch) return [];
    const t = today();
    return C.items.filter(it => sch.items[it.id] && sch.items[it.id].due < t && !isFinished(it.id));
  }

  /* Move every unfinished item forward so the next one starts on `from`.
     With the late policy on, items that were already late keep their old due
     date for the penalty. */
  function replan(from, why) {
    const s = state.setup;
    const sch = schedule();
    const t = today();
    if (s.latePolicy) {
      for (const it of C.items) {
        const e = sch.items[it.id];
        if (e && e.due < t && !isFinished(it.id) && !s.lockedDue[it.id]) s.lockedDue[it.id] = e.due;
      }
    }
    s.replans = (s.replans || []).filter(r => r.slot < firstOpenSlot());
    s.replans.push({slot: firstOpenSlot(), date: from});
    state.log.push({at: new Date().toISOString(), what: why || 'Re-planned remaining dates from ' + from});
    store.save('replan');
  }

  PU.schedule = {defaultSetup, build: buildSchedule, get: schedule, overdue, replan, isFinished, firstOpenSlot,
                 SLOT_KINDS};

  // ----------------------------------------------------------------- grades
  const CATEGORY = {hw: 'hw', lab: 'lab', quiz: 'quiz', midterm: 'midterm', project: 'project', final: 'final', capstone: 'capstone'};
  const CATEGORY_NAME = {hw: 'Homework', quiz: 'Quizzes', lab: 'Labs', midterm: 'Midterms', project: 'Projects', final: 'Final', capstone: 'Capstone'};
  const ONE_TRY = new Set(['quiz', 'midterm', 'final']);

  /* An attempt holds an automatic part (checks the dashboard can score) and a
     written part (scored by the built-in AI, the student's own AI or the
     student with the rubric). Both are stored as earned/possible. */
  function attemptPercent(a, id) {
    const ext = state.ai[id];
    if (ext && (ext.attempt == null || ext.attempt === a.n)) return {pct: 100 * ext.score / ext.outOf, final: true, by: 'your AI'};
    let earned = 0, possible = 0, waiting = false;
    for (const part of a.parts || []) {
      possible += part.max;
      if (part.score == null) waiting = true;
      else earned += part.score;
    }
    if (!possible) return {pct: null, final: false};
    return {pct: 100 * earned / possible, final: !waiting, waiting, by: a.gradedBy || ''};
  }

  function latePenalty(id, a) {
    const s = state.setup;
    if (!s || !s.latePolicy || !a) return 0;
    const e = schedule().items[id];
    if (!e) return 0;
    const due = e.penaltyDue || e.due;
    const end = parse(due).getTime() + DAY - 6e4; // 11:59 p.m. on the due day
    const at = new Date(a.at).getTime();
    if (at <= end) return 0;
    return Math.min(30, 5 * Math.ceil((at - end) / DAY));
  }

  function itemGrade(id) {
    const sub = state.subs[id];
    if (!sub || !sub.attempts.length) return null;
    let best = null;
    const list = ONE_TRY.has(byId[id].kind) ? sub.attempts.slice(0, 1) : sub.attempts;
    for (const a of list) {
      const p = attemptPercent(a, id);
      if (p.pct == null) continue;
      const penalty = latePenalty(id, a);
      const score = Math.max(0, p.pct - penalty);
      if (!best || score > best.score) best = {score, raw: p.pct, penalty, final: p.final, waiting: p.waiting, attempt: a.n, by: p.by};
    }
    return best || {score: null, waiting: true};
  }

  function letter(pct) {
    for (const [name, min] of C.bands) if (pct >= min) return name;
    return 'F';
  }

  function courseGrade() {
    const cats = {};
    for (const c in C.weights) cats[c] = {weight: C.weights[c], scores: [], waiting: 0, total: 0};
    const t = today();
    const sch = schedule();
    for (const it of C.items) {
      const c = CATEGORY[it.kind];
      if (!c) continue;
      cats[c].total++;
      const g = itemGrade(it.id);
      if (g && g.score != null) cats[c].scores.push(g.score);
      else if (g && g.waiting) cats[c].waiting++;
      // Missing overdue work counts as 0 only under the late policy.
      else if (state.setup && state.setup.latePolicy && sch && sch.items[it.id] && sch.items[it.id].due < t) cats[c].scores.push(0);
    }
    let sum = 0, weights = 0;
    for (const c in cats) {
      const x = cats[c];
      x.avg = x.scores.length ? x.scores.reduce((a, b) => a + b, 0) / x.scores.length : null;
      if (x.avg != null) { sum += x.avg * x.weight; weights += x.weight; }
    }
    const pct = weights ? sum / weights : null;
    return {cats, pct, letter: pct == null ? '' : letter(pct)};
  }

  PU.grades = {item: itemGrade, course: courseGrade, letter, attemptPercent, latePenalty, CATEGORY, CATEGORY_NAME, ONE_TRY};

  // ------------------------------------------------------------ answer keys
  let keys = null;
  PU.keys = async function (id) {
    if (!keys) {
      const raw = window.PU_KEYS_PACKED;
      if (!raw) return null;
      const bin = Uint8Array.from(atob(raw), c => c.charCodeAt(0));
      const stream = new Blob([bin]).stream().pipeThrough(new DecompressionStream('deflate'));
      keys = JSON.parse(await new Response(stream).text());
    }
    return keys[id] || null;
  };
})();
