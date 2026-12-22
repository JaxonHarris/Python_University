/* Simulated students for dashboard_app_browser.py, run inside the dashboard page.

   Each one goes through the whole course a day at a time. Some do exactly what is due,
   some work ahead, some fall behind, re-plan, pause, change their study days, take a week
   off after an exam, leave the exams out, start later in the course or undo a lesson.
   Returns a list of everything that went wrong. */
() => {
  const S = PU.schedule, D = PU.dates, st = () => PU.store.get();
  const TRIP = {name: 'Trip', from: '2027-03-01', to: '2027-03-21'};
  const problems = new Set();
  const bad = (who, text) => { if (problems.size < 30) problems.add(who + ': ' + text); };
  let day = '';
  PU.clock = () => day;
  let seed = 1;
  const random = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; };
  const tomorrow = () => { day = D.addDays(day, 1); };

  function enrol(setup) {
    PU.store.replace(PU.store.blank());
    st().setup = Object.assign(S.defaultSetup('2027-01-04'), setup);
    PU.store.save('test');
    day = '2027-01-04';
  }
  function finish(it) {
    if (S.isClicked(it)) st().done[it.id] = D.stamp();
    else st().subs[it.id] = {attempts: [{n: 1, at: D.stamp(), due: S.deadline(it.id), parts: [{max: 1, score: 1}]}]};
    PU.store.save('test');
  }
  const openItems = () => S.upNext().filter(it => S.isOpen(it.id));
  // Finish up to n open items: usually the first on the list, sometimes another one.
  function work(who, n) {
    while (n-- > 0 && S.upNext().length) {
      const open = openItems();
      if (!open.length) return bad(who, 'nothing is open on ' + day);
      finish(open[random() < 0.8 ? 0 : Math.floor(random() * open.length)]);
    }
  }
  // The week off that the page for the real exam offers. It begins the day after the exam.
  const weekOff = (it, date) => S.weekOff('Week off after ' + it.cert, D.addDays(date || day, 1));
  const penalties = () => Object.keys(st().subs).reduce((sum, id) => sum + PU.grades.latePenalty(id, st().subs[id].attempts[0]), 0);

  // What must be true on any day, for anyone.
  function look(who) {
    const plan = S.plan().items, line = S.get(), next = S.upNext(), setup = st().setup;
    if (!next.length) return;
    if (!S.isOpen(next[0].id)) bad(who, next[0].id + ' is next but locked on ' + day);
    next.forEach((it, i) => {
      const due = (line.items[it.id] || {}).due, planned = plan[it.id].due;
      if (!due) return bad(who, it.id + ' has no date');
      if (due > planned) bad(who, it.id + ' is shown later than its plan date on ' + day);
      if (due < day && due !== planned) bad(who, it.id + ' moved up into the past on ' + day);
      if (due >= day && S.dayOff(due)) bad(who, it.id + ' is on a day off');
      if (i > 12) return;
      const first = S.opensAfter(it.id);
      if (S.isOpen(it.id) !== !first.length) bad(who, it.id + ' does not agree with its list of what comes first on ' + day);
      if (first.length && !S.isOpen(first[0].id)) bad(who, it.id + ' waits for ' + first[0].id + ', which is locked on ' + day);
    });
    for (const d in line.days) {
      if (d <= day) continue;
      const kinds = line.days[d].map(PU.item);
      if (kinds.filter(it => S.isStage(it) || (it.kind === 'class' && it.n > 0)).length > setup.perDay) bad(who, 'too many lessons on ' + d);
      if (kinds.filter(it => it.kind === 'lab').length > setup.labsPerDay) bad(who, 'too many labs on ' + d);
    }
  }

  // 1. Doing exactly what is due: everything due is open and no date changes.
  const dates = () => JSON.stringify(Object.entries(S.plan().items).map(([id, e]) => id + e.due).sort());
  for (const [who, setup] of Object.entries({
    'on time': {latePolicy: true}, 'on time, weekends': {studyDays: [0, 6], labDays: []},
    'on time, two a day': {perDay: 2, labsPerDay: 1, breaks: [TRIP]}, 'on time, from Pack 14': {startPack: 14},
    'on time, from Pack 22': {startPack: 22, exams: false}, 'on time, from Pack 31': {startPack: 31, latePolicy: true},
    'on time, without the exams': {exams: false}, 'on time, always a week off': {examBreak: 'always', latePolicy: true}})) {
    enrol(setup);
    const plan = dates();
    if (S.breaks().length !== (setup.examBreak ? 4 : (setup.breaks || []).length)) bad(who, 'has the wrong weeks off');
    if (S.lessons()[0].pack !== (setup.startPack || 1)) bad(who, 'starts with ' + S.lessons()[0].id);
    for (let n = 0; S.upNext().length && n < 2500; n++, tomorrow()) {
      if (n % 9 === 0) look(who);
      for (const it of S.upNext()) {
        if (S.plan().items[it.id].due > day) break;
        if (!S.isOpen(it.id)) bad(who, it.id + ' is due but locked on ' + day);
        finish(it);
        if (it.kind === 'certexam' && setup.examBreak) weekOff(it);
      }
      const moved = S.upNext().find(it => S.get().items[it.id].due !== S.plan().items[it.id].due);
      if (moved || S.daysAhead()) bad(who, 'dates moved on ' + day + (moved ? ' for ' + moved.id : ''));
    }
    if (S.upNext().length || penalties() || dates() !== plan) bad(who, 'did not finish on the plan');
    if (PU.items.some(it => S.inCourse(it) !== S.isFinished(it.id))) bad(who, 'did not do exactly what belongs to the course');
  }

  // 2. Working ahead, at different speeds: the course ends early and nothing counts as late.
  for (const [who, speed, setup] of [['ahead', 3, {latePolicy: true}], ['ahead, three days a week', 5, {studyDays: [1, 3, 5]}], ['ahead, from Pack 5', 3, {startPack: 5}]]) {
    enrol(setup);
    seed = who.length;
    const end = S.plan().finish;
    let ahead = 0;
    for (let n = 0; S.upNext().length && n < 1500; n++, tomorrow()) {
      work(who, 1 + Math.floor(random() * 2 * speed));
      if (n % 5 === 0) look(who);
      ahead = Math.max(ahead, S.daysAhead());
    }
    if (S.upNext().length || penalties() || day >= end || ahead < 20) bad(who, 'working ahead did not move the course up');
  }

  // 3. Doing nothing for a month, then re-planning. Nothing is overdue any more. With the late
  //    policy, work that was late keeps its old date, so the penalty stays.
  for (const latePolicy of [true, false]) {
    const who = 'a month behind, ' + (latePolicy ? 'late policy' : 'no late policy');
    enrol({latePolicy});
    seed = 5;
    work(who, 3);
    day = '2027-02-01';
    const late = S.overdue().map(it => [it.id, S.deadline(it.id)]);
    if (late.length < 10) bad(who, 'missed work is not overdue');
    S.replan(day);
    look(who);
    if (S.overdue().length || S.upNext().some(it => S.get().items[it.id].due < day)) bad(who, 'still overdue after the re-plan');
    if (late.some(([id, due]) => (S.deadline(id) === due) !== latePolicy)) bad(who, 'wrong date for the late policy after the re-plan');
    work(who, 12);
    if (penalties() > 0 !== latePolicy) bad(who, 'wrong penalty: ' + penalties());
  }

  // 4. Real life: busy and quiet weeks, re-plans, pauses, weeks off, new choices and undone lessons.
  // The warm-up has no date of its own. It goes with Lesson 1.
  const finishedDates = () => JSON.stringify(PU.items.filter(it => S.finishedOn(it.id) && it.id !== 'L000').map(it => S.plan().items[it.id].due));
  for (let run = 0; run < 6; run++) {
    const who = 'real life ' + run;
    seed = 1000 + run * 37;
    enrol([{}, {perDay: 2}, {latePolicy: true, examBreak: 'always'}][run % 3]);
    let exams = 0;
    for (let n = 0; S.upNext().length && n < 900; n++, tomorrow()) {
      // After an exam: a week off right away, a week off after a date that is still to come, or none.
      const taken = PU.items.filter(it => it.kind === 'certexam' && S.isFinished(it.id));
      if (taken.length > exams) {
        exams = taken.length;
        const before = finishedDates(), date = D.addDays(day, [0, 9][run % 2]);
        if (random() < 0.7) {
          weekOff(taken[exams - 1], date);
          for (let d = 1; d <= 7; d++) if (!S.dayOff(D.addDays(date, d)) || (S.get().days[D.addDays(date, d)] || []).length) bad(who, 'the week off after ' + date + ' is not free');
        }
        if (finishedDates() !== before) bad(who, 'a week off changed finished work on ' + day);
        look(who);
      }
      if (st().setup.breaks.some(b => b.from <= day && day <= b.to) && random() < 0.1) {
        const nextWork = () => Object.keys(S.get().days).filter(d => d >= day).sort()[0], next = nextWork(), before = finishedDates();
        S.endBreak();
        if (S.dayOff(day) && !D.offDay(Object.assign({}, st().setup, {breaks: []}), day)) bad(who, 'still off after ending a break on ' + day);
        if (nextWork() > next) bad(who, 'ending a break early moved the next date back on ' + day);
        if (finishedDates() !== before) bad(who, 'ending a break changed finished work on ' + day);
        look(who);
      }
      work(who, random() < 0.15 ? 0 : Math.floor(random() * 2 * [1, 2.5, 6][Math.floor(random() * 3)]));
      const event = random(), setup = st().setup, before = finishedDates(), late = S.overdue().map(it => [it.id, S.deadline(it.id)]);
      if (event < 0.03) {
        const from = D.addDays(day, Math.floor(random() * 3) * 5);
        S.replan(from);
        if (S.overdue().length) bad(who, 'overdue right after a re-plan on ' + day);
        if (S.upNext().some(it => S.get().items[it.id].due < from)) bad(who, 'work is dated before the chosen day ' + from);
        if (setup.latePolicy ? late.some(([id, due]) => S.deadline(id) !== due) : late.some(([id]) => S.deadline(id) < from)) bad(who, 'wrong late date after a re-plan on ' + day);
        if (finishedDates() !== before) bad(who, 'a re-plan changed finished work on ' + day);
      } else if (event < 0.045) {
        const next = JSON.parse(JSON.stringify(setup));
        if (random() < 0.3) Object.assign(next, {exams: random() < 0.7, examBreak: random() < 0.5 ? 'ask' : 'always'});
        else if (random() < 0.2) next.startPack = [1, 5, 14, 22, 31][Math.floor(random() * 5)];
        else if (random() < 0.5) next.studyDays = [[1, 2, 3, 4, 5], [1, 3, 5], [0, 2, 4, 6]][Math.floor(random() * 3)];
        else next.breaks.push({name: 'Break', from: D.addDays(day, 4), to: D.addDays(day, 13)});
        st().setup = S.withChoices(next);
        PU.store.save('test');
        if (finishedDates() !== before) bad(who, 'new choices changed finished work on ' + day);
      } else if (event < 0.055) {
        setup.pausedFrom = day;
        PU.store.save('test');
        const overdue = S.overdue().length;
        day = D.addDays(day, 10 + Math.floor(random() * 20));
        if (S.overdue().length !== overdue) bad(who, 'work became late during a pause that ended on ' + day);
        S.replan(day, 'Resumed');
        if (st().setup.pausedFrom || S.overdue().length) bad(who, 'not on time after a pause that ended on ' + day);
      } else if (event < 0.07) {
        const undo = PU.items.filter(it => it.kind !== 'certexam' && S.isClicked(it) && S.canUndo(it.id)).pop();
        if (undo) { delete st().done[undo.id]; PU.store.save('test'); }
      }
      if (n % 7 === 0) look(who);
    }
    if (S.upNext().length) bad(who, 'did not finish by ' + day);
  }

  // 5. A lesson that was finished early, kept its date in a re-plan and is then marked as not finished is next again.
  enrol({});
  seed = 9;
  work('undone lesson', 12);
  S.replan(D.addDays(day, 1));
  const undone = PU.items.filter(it => it.kind === 'class' && S.canUndo(it.id)).pop();
  delete st().done[undone.id];
  PU.store.save('test');
  if (S.upNext().find(it => it.kind === 'class') !== undone) bad('undone lesson', undone.id + ' is not the next lesson');
  look('undone lesson');

  // 6. After three lessons, the student moves to Pack 5. The course starts anew on the day the next lesson had, or today.
  for (const latePolicy of [true, false]) {
    const who = 'moves to Pack 5';
    enrol({latePolicy});
    while (!S.isFinished('L003')) finish(openItems()[0]);
    for (const [d, start] of [['2027-01-04', '2027-01-05'], ['2027-01-20', '2027-01-20']]) {
      day = d;
      const before = finishedDates(), setup = st().setup;
      st().setup = S.withChoices(Object.assign({}, setup, {startPack: 5}));
      PU.store.save('test');
      if (S.upNext()[0].id !== 'L013' || S.get().items.L013.due !== start || st().setup.start !== start) bad(who, 'the new start is not ' + start);
      if (finishedDates() !== before || S.overdue().length || S.daysAhead()) bad(who, 'the dates are wrong on ' + d);
      look(who);
      // More new choices before the first lesson keep that start. The start can still move.
      st().setup = S.withChoices(Object.assign({}, st().setup, {perDay: 2}));
      if (S.plan().items.L013.due !== start || S.plan().items.L014.due !== start || S.started()) bad(who, 'the start moved');
      st().setup = S.withChoices(Object.assign({}, st().setup, {start: '2027-02-01'}));
      if (S.get().items.L013.due !== '2027-02-01' || S.daysAhead() || finishedDates() !== before) bad(who, 'the start did not move');
      st().setup = setup;
      PU.store.save('test');
    }
  }

  delete PU.clock;
  PU.store.replace(PU.store.blank());
  return [...problems];
}
