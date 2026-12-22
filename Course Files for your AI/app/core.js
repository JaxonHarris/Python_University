'use strict';
/* Dashboard core: saved progress, dates, grades and answer keys. The schedule is in
   schedule.js. Everything here works offline from file://. */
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
      exits: {},                 // lesson or workshop id -> {text, at}: exit tickets and workshop answers, saved as the student types
      practice: {},              // lesson id -> the code in its practice box
      bank: {},                  // practice bank exercise -> 1 when the student had it right, 0 when not
      certs: {},                 // Python exam code -> {status, date}: what the student said about the real exam
      outbox: {},                // path -> text: files waiting for the course folder to be connected
      ai: {},                    // item id -> grade from the student's own AI (mirrors grades/ai_grades.js)
      log: [],                   // short history of re-plans, pauses and start-date moves
      saved: null,
    };
  }

  let state = blank();
  const listeners = [];

  /* Until Dec 22, 2026 a homework or lab was saved as soon as it was opened, and its
     starter had fixed dates in it. These are the fingerprints of those starters. A saved
     copy that nobody edited gives way to the starter the course has now. */
  const OLD_STARTERS = new Set((
    '12t1flq pczalx 8ggpx4 1uzt3k7 1y3gbc1 1ft4x9w 1g4lu40 iwapyw 1j54ngs igker6 151rbve 1hwbzb9 v2tclb ' +
    '13dk5xo 1o8a0au q9f6lt h6utzz 1oe9y9b e1q008 1fe6hq6 ac7chi 1kf3w5g 1uni07a 1lvs7tw 461wuv f5vnid ' +
    '1fuhzxb uz1pfc 1nhw8qg 128m0t9 3bpjnf tytled rxype3 12p36eh rhspb 5dcmm7 1fr2mzv 1dfg3e4 fcykxf ' +
    '1k7xgk5 14e1ew5 13hm4hr urwnh9 103ti8t 1hhzyt6 12m8wpl phyxd5 1lh1r26 13ac18y rgmqmi mhzklr 1uhgqlm ' +
    '1qq7vvu 15cuazq bc1kid v87pz2 m53n4i 1mltlhc o14cx5 12l5vcm 489dp 3p1nvz oix20r 2s1cfy 102ovlg ' +
    's7ar03 1irxvl6 jafrr6 va8sf9 gkfxh2 1cptony bkvt8p y4eh2m fe1mm1 3ws1ab 1wpp7h6 133umz8 1lj313j ' +
    'p2ekdu 1qlswqd cfrp67 1t3nf8h 15u7q9i 13js3bm gyw2j7 ejq4vx 1es0424 ujsrcd 168a1mh jsktd1 9kqb9j ' +
    '1mroplt 1wzq3h8 nasmjx qqrqzj 6gmn7f m8z23s 9vzhey').split(' '));
  const fingerprint = text => {
    let h = 2166136261;
    for (let i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 16777619);
    return (h >>> 0).toString(36);
  };
  const unedited = (it, files) => Object.keys(files).every(n => files[n] === it.files[n] || OLD_STARTERS.has(fingerprint(files[n])));
  function dropUnedited() {
    for (const it of C.items.concat(C.fun || [])) {
      const draft = state.drafts[it.id];
      if (draft && draft.files && it.files && unedited(it, draft.files)) delete state.drafts[it.id];
    }
  }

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
    unedited,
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
      dropUnedited();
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
      dropUnedited();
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
  // Checks set PU.clock to try other days.
  const today = () => (PU.clock ? PU.clock() : iso(new Date()));
  const stamp = () => (PU.clock ? new Date(parse(PU.clock()).getTime() + DAY / 2) : new Date()).toISOString();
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

  PU.dates = {iso, parse, addDays, today, stamp, diff, fmt, WEEKDAYS, usHolidays, offDay};

  // ----------------------------------------------------------------- grades
  const CATEGORY = {hw: 'hw', lab: 'lab', quiz: 'quiz', midterm: 'midterm', project: 'project', final: 'final', capstone: 'capstone'};
  const CATEGORY_NAME = {hw: 'Homework', quiz: 'Quizzes', lab: 'Labs', midterm: 'Midterms', project: 'Projects', final: 'Final', capstone: 'Capstone'};
  const ONE_TRY = new Set(['quiz', 'midterm', 'final']);
  // Practice exams have no category: they are scored, but they are not part of the course grade.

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
    if (!s || !s.latePolicy || !a || !CATEGORY[PU.item(id).kind]) return 0;
    const due = a.due == null ? PU.schedule.deadline(id) : a.due;
    if (!due) return 0;
    const end = parse(due).getTime() + DAY - 6e4; // 11:59 p.m. on the due day
    const at = new Date(a.at).getTime();
    if (at <= end) return 0;
    return Math.min(30, 5 * Math.ceil((at - end) / DAY));
  }

  function itemGrade(id) {
    const sub = state.subs[id];
    if (!sub || !sub.attempts.length) return null;
    let best = null;
    const list = ONE_TRY.has(PU.item(id).kind) ? sub.attempts.slice(0, 1) : sub.attempts;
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
    const missing = new Set(state.setup && state.setup.latePolicy ? PU.schedule.overdue().map(it => it.id) : []);
    for (const it of C.items) {
      const c = CATEGORY[it.kind], g = itemGrade(it.id);
      // Packs that a student skipped by starting later are not part of the grade.
      if (!c || (!g && !PU.schedule.inCourse(it))) continue;
      cats[c].total++;
      if (g && g.score != null) cats[c].scores.push(g.score);
      else if (g && g.waiting) cats[c].waiting++;
      // Missing overdue work counts as 0 only under the late policy.
      else if (missing.has(it.id)) cats[c].scores.push(0);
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
