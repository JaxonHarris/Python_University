'use strict';
/* Python University Dashboard: screens, navigation, setup and the Chrome pop-up.
   Work screens (lessons, homework, labs, quizzes, exams, projects) are in work.js. */
(function () {
  const PU = window.PU;
  const C = window.PU_COURSE;
  const D = PU.dates;
  const esc = PU.md.esc;
  const st = () => PU.store.get();
  const KIND = {class: 'Lesson', hw: 'Homework', lab: 'Lab', quiz: 'Quiz', midterm: 'Midterm', project: 'Project', capstone: 'Capstone', final: 'Final',
                workshop: 'Workshop', certprep: 'Review session', certpractice: 'Practice exam', certexam: 'Real exam', placement: 'Placement'};
  PU.KIND = KIND;

  // ------------------------------------------------------------- utilities
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => [...(root || document).querySelectorAll(sel)];
  function h(html) { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; }
  function toast(text, ms) {
    const t = h('<div class="toast" role="status"></div>');
    t.textContent = text;
    document.body.append(t);
    setTimeout(() => t.remove(), ms || 3200);
  }
  function modal(html, opts) {
    const m = h('<div class="modal" role="dialog" aria-modal="true"><div class="box' + (opts && opts.wide ? ' wide' : '') + '"></div></div>');
    m.firstElementChild.innerHTML = html;
    document.body.append(m);
    if (!(opts && opts.sticky)) m.addEventListener('click', e => { if (e.target === m) m.remove(); });
    return m;
  }
  function ask(title, text, okLabel, danger) {
    return new Promise(res => {
      const m = modal('<h2>' + esc(title) + '</h2><p>' + text + '</p><div class="row" style="justify-content:flex-end">' +
        '<button class="btn ghost" data-no>Cancel</button><button class="btn' + (danger ? ' danger' : '') + '" data-yes>' + esc(okLabel || 'OK') + '</button></div>');
      $('[data-no]', m).onclick = () => { m.remove(); res(false); };
      $('[data-yes]', m).onclick = () => { m.remove(); res(true); };
    });
  }
  PU.ui = {$, $$, h, toast, modal, ask};

  function isChrome() {
    const brands = (navigator.userAgentData && navigator.userAgentData.brands) || [];
    if (brands.length) return brands.some(b => b.brand === 'Google Chrome');
    return /Chrome\//.test(navigator.userAgent) && !/Edg\/|OPR\/|Brave/.test(navigator.userAgent) && !!window.chrome;
  }
  function os() {
    const p = ((navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || '').toLowerCase();
    if (p.includes('mac')) return 'mac';
    if (p.includes('win')) return 'windows';
    return 'other';
  }
  PU.os = os;

  /* Two dates per item: the day it is planned for, which moves up when the student works
     ahead (dueOf), and the day it is due, which is the one that counts (deadline). */
  function sched() { return PU.schedule.get(); }
  function dueOf(id) { const s = sched(); return s && s.items[id] ? s.items[id].due : null; }
  PU.dueOf = dueOf;
  const plural = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
  PU.plural = plural;
  const duration = min => (min < 60 ? min + ' min' : Math.floor(min / 60) + ' h' + (min % 60 ? ' ' + min % 60 + ' min' : ''));
  PU.duration = duration;

  function statusOf(it) {
    const t = D.today();
    if (PU.schedule.isFinished(it.id)) {
      const exam = it.kind === 'certexam' && PU.exams.statusOf(it.cert);
      if (exam) return {key: 'done', label: exam[0], cls: exam[1]};
      if (it.kind === 'placement') return {key: 'done', label: 'Done', cls: 'ok'};
      if (PU.schedule.isClicked(it)) return st().done[it.id] ? {key: 'done', label: 'Done', cls: 'ok'} : {key: 'optional', label: 'Optional', cls: 'info'};
      const g = PU.grades.item(it.id);
      if (g && g.score != null && g.final) return {key: 'graded', label: Math.round(g.score) + '%', cls: g.score >= 85 ? 'ok' : g.score >= 70 ? 'warn' : 'bad'};
      return {key: 'waiting', label: g && g.score != null ? Math.round(g.score) + '% so far' : 'Submitted', cls: 'info'};
    }
    const planned = dueOf(it.id), due = PU.schedule.deadline(it.id);
    if (planned && due < t) return {key: 'late', label: planned < t ? 'Overdue' : 'Was due ' + D.fmt(due, {month: 'short', day: 'numeric'}), cls: 'bad'};
    if (planned === t) return due > t ? {key: 'today', label: 'Planned today', cls: 'info'} : {key: 'today', label: 'Due today', cls: 'warn'};
    if (PU.schedule.isSkipped(it)) return {key: 'skipped', label: 'Skipped', cls: ''};
    return {key: 'open', label: '', cls: ''};
  }
  PU.statusOf = statusOf;

  /* The date to show with an item: "Due Mon, Jan 4", or "Planned Mon, Jan 4" when it moved.
     On the item's own page (full), the date that counts follows. Lessons, workshops and the
     steps around an exam are not handed in, so their day comes without "Due". */
  function dateLine(id, full) {
    const lesson = PU.schedule.isClicked(PU.item(id)), planned = dueOf(id), due = PU.schedule.deadline(id), done = PU.schedule.finishedOn(id);
    if (done && (lesson || !full)) return 'Finished ' + D.fmt(done);
    if (!planned || (done && !due)) return '';
    if (done || planned === due) return (lesson ? '' : 'Due ') + D.fmt(due);
    return 'Planned ' + D.fmt(planned) + (full ? ' (' + (lesson ? 'first planned for ' : planned < due ? 'due ' : 'was due ') + D.fmt(due) + ')' : '');
  }
  PU.dateLine = dateLine;

  const nameOf = it => (it.kind === 'class' || it.kind === 'hw' ? it.id + ' · ' : '') + it.title;
  function itemRow(it, opts) {
    const s = statusOf(it);
    const done = PU.schedule.isFinished(it.id), open = PU.schedule.isOpen(it.id);
    const sub = [it.kind === 'workshop' || it.kind === 'placement' || it.cert ? 'Stage ' + it.stage : KIND[it.kind] + (it.pack ? ' · Pack ' + it.pack : '')];
    if (!(opts && opts.noDate) && dueOf(it.id)) sub.push(dateLine(it.id));
    if (it.minutes) sub.push(duration(it.minutes));
    const checked = done && s.key !== 'optional';
    return '<li class="' + (checked ? 'done' : open ? '' : 'locked') + '"><span class="check' + (checked ? ' on' : '') + '">' + (checked ? '✓' : '') + '</span>' +
      '<span class="tag ' + it.kind + '">' + KIND[it.kind] + '</span>' +
      '<span class="t"><b>' + esc(nameOf(it)) + '</b><small>' + esc(sub.join(' · ')) + '</small></span>' +
      (s.label ? '<span class="pill ' + s.cls + '">' + esc(s.label) + '</span>' : '') +
      (open ? '<a class="btn small' + (done ? ' ghost' : '') + '" href="#item/' + it.id + '">' + (done || it.kind !== 'class' ? 'Open' : 'Start') + '</a>' :
        '<a class="lock" href="#item/' + it.id + '" title="Locked. Click to see what comes first." aria-label="' + esc(nameOf(it)) + ' is locked. See what comes first.">🔒</a>') + '</li>';
  }
  PU.itemRow = itemRow;

  // An item's line on one day. A project shows a work period on each day before it is due.
  function dayRow(id, day) {
    const it = PU.item(id), e = sched().items[id];
    if (!e || !e.periods || e.due === day) return itemRow(it, {noDate: true});
    const open = PU.schedule.isOpen(id);
    return '<li class="' + (open ? '' : 'locked') + '"><span class="check"></span><span class="tag ' + it.kind + '">' + KIND[it.kind] + '</span><span class="t"><b>Work period: ' + esc(it.title) +
      '</b><small>Period ' + (e.periods.indexOf(day) + 1) + ' of ' + e.periods.length + '</small></span>' +
      (open ? '<a class="btn small ghost" href="#item/' + id + '">Open</a>' : '<a class="lock" href="#item/' + id + '" title="Locked. Click to see what comes first." aria-label="' + esc(it.title) + ' is locked. See what comes first.">🔒</a>') + '</li>';
  }

  // ------------------------------------------------------------- the shell
  function shell() {
    const app = document.getElementById('app');
    app.innerHTML =
      '<header class="top"><button class="brand" data-go="today"><span class="logo">Py</span>Python University</button>' +
      '<span id="gradeChip" class="chip" title="Your running course grade"></span>' +
      '<span id="folderChip" class="chip"></span>' +
      '<button id="saveChip" class="chip" title="Save your progress in the course folder">Save progress</button></header>' +
      '<div class="shell"><nav class="side" aria-label="Dashboard">' +
      '<button data-go="today">🏠 Today</button><button data-go="schedule">📅 Schedule</button>' +
      '<button data-go="grades">📊 Grades</button><button data-go="review">🔁 Daily review</button><button data-go="practice">🧩 Practice</button>' +
      '<button data-go="guide">📘 Course guide</button><div class="sep"></div>' +
      '<button data-go="settings">⚙️ Settings</button><button data-go="help">❓ Help</button>' +
      '<div class="foot" id="savedNote"></div></nav><main id="main"><div class="wrap" id="view"></div></main></div>';
    app.hidden = false;
    document.getElementById('missing').remove();
    $$('[data-go]', app).forEach(b => b.onclick = () => { location.hash = b.dataset.go; });
    $('#saveChip').onclick = saveProgressFile;
    $('#folderChip').onclick = connectFolder;
    PU.folder.onChange(paintChips);
    PU.store.onChange(paintChips);
    paintChips();
  }

  function paintChips() {
    const f = PU.folder.status();
    const chip = $('#folderChip');
    if (!chip) return;
    chip.className = 'chip ' + (f === 'connected' ? 'good' : 'warn');
    chip.textContent = f === 'connected' ? '📁 Folder connected' : f === 'needs-permission' ? '📁 Reconnect folder' :
      f === 'unsupported' ? '⚠️ Use Google Chrome' : '📁 Connect folder';
    chip.title = f === 'connected' ? 'Submissions and progress are saved in your course folder.' : 'Click to let the dashboard save into your course folder.';
    const g = st().setup ? PU.grades.course() : null;
    $('#gradeChip').textContent = g && g.pct != null ? 'Grade ' + g.pct.toFixed(1) + '% · ' + g.letter : 'Grade —';
    const s = st().saved;
    $('#savedNote').textContent = s ? 'Progress saved ' + new Date(s).toLocaleString() : '';
  }
  PU.paintChips = paintChips;

  // ---------------------------------------------- the course folder and saving
  async function connectFolder() {
    let ok = false;
    try { ok = await PU.folder.connect(); }
    catch (e) {
      const m = modal('<h2>That folder did not work</h2><p>' + esc(e.message) + '</p><button class="btn">OK</button>');
      $('button', m).onclick = () => m.remove();
      return false;
    }
    if (ok) await afterConnect();
    else if (PU.folder.status() !== 'unsupported') toast('The course folder is not connected yet. Click the folder button at the top to try again.', 5000);
    return ok;
  }
  PU.connectFolder = connectFolder;

  // Bring the folder and this browser in line, then write everything that was waiting for the folder.
  async function afterConnect(quiet) {
    const loaded = await settleProgress();
    await PU.ai.loadGradesFile();
    const n = await PU.work.fileWaiting();
    PU.store.save('folder');
    if (loaded) { toast('Progress loaded from your course folder.'); location.hash = 'today'; route(); return; }
    if (!quiet) {
      toast('Course folder connected. ' + (n ? 'Your earlier work is saved in it now.' : 'Your work now saves into it.'), 4500);
      const view = location.hash.slice(1).split('/')[0];
      if (['settings', 'grading', 'grades', 'results', 'help'].includes(view)) route();
      else PU.work.folderChanged();
    }
  }

  /* The folder may hold progress this browser has not seen: a new computer, a cleared
     browser, or a folder used on two computers. Ask before one copy replaces the other
     and keep the replaced copy in progress/backups. Returns true when the folder's copy
     was loaded. */
  async function settleProgress() {
    let used = false;
    try {
      const text = await PU.folder.read('progress/progress.json');
      let other = null;
      try { other = text ? Object.assign(PU.store.blank(), JSON.parse(text)) : null; }
      catch (e) { await PU.folder.write('progress/backups/unreadable-' + D.today() + '.json', text); }
      const mine = st();
      const plain = s => JSON.stringify(Object.assign({}, s, {saved: null}));
      const news = s => {   // work in the folder's copy that this browser does not have
        const have = new Set(Object.values(mine.subs).flatMap(x => x.attempts.map(a => a.at)));
        return Object.keys(s.done).filter(id => !mine.done[id]).length + Object.values(s.subs).flatMap(x => x.attempts).filter(a => !have.has(a.at)).length;
      };
      if (other && other.setup && plain(other) !== plain(mine) && (!mine.setup || news(other) || (other.saved || '') > (mine.saved || ''))) {
        used = await chooseProgress(mine, other);
        const old = used ? mine : other;
        if (old.setup) await PU.folder.write('progress/backups/progress-' + (old.saved || D.today()).replace(/[:.]/g, '-') + '.json', JSON.stringify(old, null, 1));
        if (used) PU.store.replace(other);
      }
    } catch (e) { console.warn(e); }
    PU.folder.hold(false);
    return used;
  }

  function chooseProgress(mine, other) {
    const about = s => {
      const work = Object.values(s.subs).filter(x => x.attempts.length).length;
      const lessons = Object.keys(s.done).length;
      return lessons + ' lesson' + (lessons === 1 ? '' : 's') + ' finished, ' + work + ' assignment' + (work === 1 ? '' : 's') + ' submitted, saved ' +
        esc(s.saved ? new Date(s.saved).toLocaleString() : 'on an unknown date');
    };
    return new Promise(res => {
      const m = modal('<h2>Your course folder has saved progress</h2>' +
        '<p><b>In the course folder:</b> ' + about(other) + '.</p>' +
        '<p><b>In this browser:</b> ' + (mine.setup ? about(mine) + '.' : 'nothing yet.') + '</p>' +
        '<p class="muted small">The copy you do not choose stays in <b>Course Files for your AI → progress → backups</b>.</p>' +
        '<div class="row" style="justify-content:flex-end"><button class="btn ghost" data-mine>' + (mine.setup ? 'Keep this browser\'s progress' : 'Start over from the beginning') + '</button>' +
        '<button class="btn" data-other>Continue from the course folder</button></div>', {sticky: true});
      $('[data-mine]', m).onclick = () => { m.remove(); res(false); };
      $('[data-other]', m).onclick = () => { m.remove(); res(true); };
    });
  }

  /* Get the folder ready to write. Call it from a click, because Chrome only shows its
     permission question then. Without a remembered folder it opens the setup steps, and
     whatever is being saved waits until they are done. */
  let shownSteps = false;
  async function folderReady(always) {
    const f = PU.folder.status();
    if (f === 'connected') return true;
    if (f === 'needs-permission' && await PU.folder.connect().catch(() => false)) { await afterConnect(true); return true; }
    if (PU.folder.status() === 'none' && (always || !shownSteps)) { shownSteps = true; welcome(true); }
    return PU.folder.status() === 'connected';
  }
  // The quiet version, for submissions and exams: ask Chrome for permission but never open the setup steps.
  PU.askFolder = async () => {
    if (PU.folder.status() === 'needs-permission' && await PU.folder.connect().catch(() => false)) await afterConnect(true);
  };

  function download(name, text) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([text], {type: 'text/plain;charset=utf-8'}));
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }

  /* Save one file in the course folder. Nothing goes to the Downloads folder unless this
     browser cannot use folders at all. Until the folder is connected the file waits in
     saved progress (outbox) and is written as soon as it is. */
  PU.saveFile = async (path, text, opts) => {
    const shown = p => 'Course Files for your AI → ' + p.split('/').join(' → ');
    if (await folderReady()) {
      try {
        if (opts && opts.keepOld) path = await PU.folder.freeName(path, text);
        await PU.folder.write(path, text);
        delete st().outbox[path];
        return {ok: true, text: 'Saved in your course folder: ' + shown(path)};
      } catch (e) { toast(e.message, 6000); }
    }
    if (PU.folder.status() === 'unsupported') {
      download(path.split('/').pop(), text);
      return {ok: false, text: 'This browser cannot save into your course folder, so the file went to your Downloads folder. Use Google Chrome.'};
    }
    st().outbox[path] = text;
    PU.store.save('outbox');
    return {ok: false, text: 'Kept safe in the dashboard. It moves to ' + shown(path) + ' as soon as you connect your course folder.'};
  };

  async function saveProgressFile() {
    PU.store.save('manual');
    const text = JSON.stringify(st(), null, 1);
    if (await folderReady(true)) {
      try {
        await PU.folder.write('progress/progress.json', text);
        await PU.folder.write('progress/backups/progress-' + D.today() + '.json', text);
        toast('Progress saved in your course folder: Course Files for your AI → progress.', 5000);
      } catch (e) { toast('Could not save in the course folder: ' + e.message, 6000); }
    } else if (PU.folder.status() === 'unsupported') {
      download('python-university-progress-' + D.today() + '.json', text);
      toast('This browser cannot save into your course folder, so the progress file went to your Downloads folder. Use Google Chrome.', 7000);
    } else {
      toast('Your progress is saved in Chrome. Connect your course folder to keep a copy there too.', 6000);
    }
  }

  async function useProgress(data, where) {
    if (!data || data.version !== 1 || !('subs' in data)) throw new Error('This is not a Python University progress file.');
    if (!await ask('Load this progress?', 'Your current progress in this browser will be replaced by the progress ' + where + ', saved ' +
      esc(data.saved ? new Date(data.saved).toLocaleString() : 'on an unknown date') + '.', 'Load it')) return;
    PU.store.replace(data);
    toast('Progress loaded.');
    route();
  }

  async function loadProgressFile() {
    if (!await folderReady(true)) return;
    const text = await PU.folder.read('progress/progress.json');
    if (!text) { toast('No saved progress in your course folder yet. Choose a progress file instead.'); chooseProgressFile(); return; }
    try { await useProgress(JSON.parse(text), 'in your course folder'); } catch (e) { toast(e.message || 'That file could not be read.'); }
  }

  function chooseProgressFile() {
    const input = h('<input type="file" accept=".json,application/json">');
    input.onchange = async () => {
      const file = input.files[0];
      if (!file) return;
      try { await useProgress(JSON.parse(await file.text()), 'from ' + esc(file.name)); }
      catch (e) { toast(e.message || 'That file could not be read.'); }
    };
    input.click();
  }

  // ---------------------------------------------------------------- routes
  const views = {};
  function route() {
    const hash = decodeURIComponent(location.hash.slice(1)) || 'today';
    const [name, ...rest] = hash.split('/');
    const arg = rest.join('/');
    $$('nav.side [data-go]').forEach(b => b.classList.toggle('on', b.dataset.go === name));
    const view = $('#view');
    if (PU.work && PU.work.leave) PU.work.leave();
    view.innerHTML = '';
    window.scrollTo(0, 0);
    if (!st().setup && name !== 'help' && name !== 'settings') { setupWizard(); return; }
    (views[name] || views.today)(view, arg);
  }
  PU.route = route;
  PU.views = views;

  // ----------------------------------------------------------------- Today
  views.today = view => {
    const s = st().setup;
    const t = D.today();
    const sch = sched();
    const late = PU.schedule.overdue();
    const ahead = PU.schedule.daysAhead();
    const next = PU.schedule.upNext().slice(0, 6);
    // Today's items, plus anything else finished today.
    const todays = (sch.days[t] || []).concat(C.items.filter(it => PU.schedule.finishedOn(it.id) === t && !(sch.days[t] || []).includes(it.id)).map(it => it.id));
    const lessons = PU.schedule.lessons();
    const lessonsDone = lessons.filter(it => st().done[it.id]).length;
    const work = C.items.filter(it => PU.grades.CATEGORY[it.kind] && (PU.schedule.inCourse(it) || PU.schedule.isFinished(it.id)));
    const graded = work.filter(it => PU.schedule.isFinished(it.id)).length;
    const g = PU.grades.course();
    const waiting = PU.work.waitingForAI();
    let html = '';
    if (s.pausedFrom) {
      html += '<div class="banner info"><div class="grow"><b>The course is paused</b> since ' + esc(D.fmt(s.pausedFrom)) +
        '. Due dates wait for you. When you resume, every remaining date moves forward.</div><button class="btn" id="resume">Resume the course</button></div>';
    } else if (s.start > t) {
      html += '<div class="banner info"><div class="grow"><b>Your course starts ' + esc(D.fmt(s.start)) + '.</b> You can look around now. ' +
        'You can also start early from Settings.</div></div>';
    } else if (late.length) {
      html += '<div class="banner ' + (late.length > 3 ? 'bad' : 'warn') + '"><div class="grow"><b>You are behind schedule: ' + late.length +
        ' item' + (late.length > 1 ? 's are' : ' is') + ' past due.</b> ' +
        (s.latePolicy ? 'The late policy takes 5 points per late day (up to 30) from late work, even after a re-plan.' :
          'There is no late penalty, but re-planning keeps your dates realistic.') +
        '</div><button class="btn warn" id="replan">Re-plan remaining dates</button></div>';
    } else if (ahead) {
      html += '<div class="banner ok"><div class="grow"><b>You are ' + plural(ahead, 'study day') + ' ahead.</b> Your dates moved up to match. ' +
        'Nothing is late until its original due date, so you can slow down whenever you like.</div></div>';
    }
    html += PU.exams.reminders();
    if (waiting.length && s.gradeMode === 'own') {
      html += '<div class="banner warn"><div class="grow"><b>' + waiting.length + ' submission' + (waiting.length > 1 ? 's are' : ' is') +
        ' waiting for your AI to grade.</b> ' + esc(PU.work.gateText()) + '</div><a class="btn" href="#grading">Get it graded</a></div>';
    } else if (waiting.length) {
      html += '<div class="banner info"><div class="grow"><b>' + waiting.length + ' written answer set' + (waiting.length > 1 ? 's need' : ' needs') +
        ' grading.</b> Open them to finish grading.</div><a class="btn" href="#grading">Finish grading</a></div>';
    }
    const name = s.name ? ', ' + esc(s.name) : '';
    html += '<div class="spread"><h1>Welcome back' + name + '</h1><span class="muted">' + esc(D.fmt(t, {weekday: 'long', month: 'long', day: 'numeric', year: 'numeric'})) + '</span></div>';
    html += '<div class="grid3" style="margin:6px 0 18px">' +
      '<div class="stat"><b>' + lessonsDone + ' / ' + lessons.length + '</b><span>Lessons done</span><div class="bar"><i style="width:' + (100 * lessonsDone / lessons.length) + '%"></i></div></div>' +
      '<div class="stat"><b>' + graded + ' / ' + work.length + '</b><span>Assignments submitted</span><div class="bar"><i style="width:' + (100 * graded / work.length) + '%"></i></div></div>' +
      '<div class="stat"><b>' + (g.pct == null ? '—' : g.pct.toFixed(1) + '%') + '</b><span>Running grade ' + esc(g.letter || '') + '</span></div>' +
      '<div class="stat"><b>' + (s.pausedFrom ? '—' : esc(D.fmt(sch.finish, {month: 'short', day: 'numeric', year: 'numeric'}))) + '</b><span>Projected finish' + (s.pausedFrom ? ' (paused)' : '') + '</span></div></div>';
    html += '<div class="grid2"><div class="card"><h2>Up next</h2>' + (next.length ? '<ul class="items">' + next.map(it => itemRow(it)).join('') + '</ul>' :
      '<p>Everything is finished. Congratulations!</p><a class="btn" href="#grades">See your report card</a>') + '</div>';
    html += '<div class="card"><h2>Today</h2>' + (todays.length ? '<ul class="items">' + todays.map(id => dayRow(id, t)).join('') + '</ul>' :
      '<p class="muted">Nothing is scheduled for today' + (PU.schedule.dayOff(t) ? ' (' + esc(PU.schedule.dayOff(t)) + ')' : '') + '.</p>') +
      '<h3 style="margin-top:16px">This week</h3>' + weekStrip(t) + '</div></div>';
    const rc = PU.work.reviewCount();
    if (rc) html += '<div class="banner info"><div class="grow"><b>Daily review:</b> ' + rc + ' question' + (rc > 1 ? 's' : '') + ' you missed are waiting. A few minutes a day locks them in.</div><a class="btn" href="#review">Review now</a></div>';
    const review = PU.work.reviewList().slice(0, 5);
    if (review.length) {
      html += '<div class="card"><h2>Review these</h2><p class="muted small">You scored below 85% here. The course asks for 85% on each skill before moving on.</p><ul class="items">' +
        review.map(r => '<li><span class="t"><b>' + esc(r.text) + '</b><small>' + esc(r.detail) + '</small></span>' + r.links + '</li>').join('') + '</ul></div>';
    }
    view.innerHTML = html;
    const r = $('#replan', view); if (r) r.onclick = () => replanDialog();
    const res = $('#resume', view); if (res) res.onclick = resume;
    PU.exams.wireReminders(view);
  };

  // L004, HW-003, Lab 2, Quiz 2, Stage 1 midterm, Workshop 3, PCEP review session.
  function shortName(id) {
    const {kind, pack, stage, number, cert} = PU.item(id);
    if (kind === 'class' || kind === 'hw') return id;
    if (kind === 'workshop') return 'Workshop ' + number;
    if (cert) return kind === 'certexam' ? cert + ' exam' : cert + ' ' + KIND[kind].toLowerCase();
    if (kind === 'lab' || kind === 'quiz') return KIND[kind] + ' ' + pack;
    return stage && (kind === 'midterm' || kind === 'project') ? 'Stage ' + stage + ' ' + kind : KIND[kind];
  }

  function weekStrip(t) {
    const sch = sched();
    let out = '<ul class="items">';
    for (let i = 1; i <= 6; i++) {
      const d = D.addDays(t, i);
      const ids = (sch.days[d] || []);
      const off = PU.schedule.dayOff(d);
      out += '<li><span class="t"><b>' + esc(D.fmt(d, {weekday: 'short', month: 'short', day: 'numeric'})) + '</b><small>' +
        esc(ids.length ? ids.map(shortName).join(', ') : off || 'Free day') +
        '</small></span></li>';
    }
    return out + '</ul>';
  }

  // -------------------------------------------------------------- Schedule
  views.schedule = view => {
    const s = st().setup;
    const sch = sched();
    const t = D.today();
    const ahead = PU.schedule.daysAhead();
    const filter = sessionStorage.getItem('pu.filter') || 'upcoming';
    let html = '<div class="spread"><h1>Schedule</h1><div class="row">' +
      '<button class="btn ghost small" id="replan">Re-plan remaining dates</button>' +
      '<button class="btn ghost small" id="pause">' + (s.pausedFrom ? 'Resume course' : 'Pause course') + '</button>' +
      '<button class="btn ghost small" id="move">Move start date</button>' +
      '<a class="btn ghost small" href="#settings">Change schedule options</a></div></div>' +
      '<p class="muted">Lessons start ' + esc(D.fmt(s.start)) + (s.pausedFrom ? '' : ' · projected finish ' + esc(D.fmt(sch.finish))) + ' · ' +
      s.studyDays.map(d => D.WEEKDAYS[d].slice(0, 3)).join(', ') + ' · ' + s.perDay + ' lesson' + (s.perDay > 1 ? 's' : '') + ' a day' +
      (s.labDays.length ? ' · labs on ' + s.labDays.map(d => D.WEEKDAYS[d]).join(' and ') : ' · labs on study days') + '</p>' +
      (s.pausedFrom ? '<div class="banner info"><div class="grow"><b>The course is paused.</b> Unfinished work gets new dates when you resume.</div></div>' :
        ahead ? '<div class="banner ok"><div class="grow"><b>You are ' + plural(ahead, 'study day') + ' ahead, so your dates moved up.</b> Nothing is late until its original due date.</div></div>' : '') +
      '<div class="row" style="margin:8px 0 4px">' + ['upcoming', 'all', 'late', 'graded work'].map(f =>
        '<button class="btn small ' + (f === filter ? '' : 'ghost') + '" data-filter="' + f + '">' + f[0].toUpperCase() + f.slice(1) + '</button>').join('') + '</div>';
    const dates = Object.keys(sch.days).sort();
    const breaks = filter === 'upcoming' || filter === 'all' ? PU.schedule.breaks() : [];
    let month = '';
    let shown = 0;
    for (const d of dates) {
      let ids = sch.days[d];
      if (filter === 'upcoming' && d < t && ids.every(id => PU.schedule.isFinished(id))) continue;
      if (filter === 'late') ids = ids.filter(id => d < t && !PU.schedule.isFinished(id) && (sch.items[id] || {}).due === d);
      if (filter === 'graded work') ids = ids.filter(id => PU.grades.CATEGORY[PU.item(id).kind] && (sch.items[id] || {}).due === d);
      if (!ids.length) continue;
      const m = D.fmt(d, {month: 'long', year: 'numeric'});
      while (breaks.length && breaks[0].from <= d) {
        const b = breaks.shift();
        html += '<div class="day off"><h3>' + esc(b.name) + ' · ' + esc(D.fmt(b.from, {month: 'short', day: 'numeric'}) + ' to ' + D.fmt(b.to, {month: 'short', day: 'numeric'})) + '</h3></div>';
      }
      if (m !== month) { html += '<div class="month">' + esc(m) + '</div>'; month = m; }
      html += '<div class="day"><h3 class="' + (d === t ? 'today' : '') + '">' + esc(D.fmt(d, {weekday: 'long', month: 'short', day: 'numeric'})) + (d === t ? ' · Today' : '') + '</h3><ul class="items">' +
        ids.map(id => dayRow(id, d)).join('') + '</ul></div>';
      if (++shown > 400) break;
    }
    if (!shown) html += '<p class="muted">Nothing to show here.</p>';
    view.innerHTML = html;
    $$('[data-filter]', view).forEach(b => b.onclick = () => { sessionStorage.setItem('pu.filter', b.dataset.filter); route(); });
    $('#replan', view).onclick = () => replanDialog();
    $('#pause', view).onclick = () => (s.pausedFrom ? resume() : pause());
    $('#move', view).onclick = moveStart;
  };

  function replanDialog() {
    const s = st().setup;
    const late = PU.schedule.overdue();
    const first = D.today();
    const m = modal('<h2>Re-plan the remaining dates</h2><p>Everything you have not finished moves so the next lesson is on the date you choose. ' +
      'Finished work keeps its dates.' + (s.latePolicy && late.length ? ' <b>Your late policy is on:</b> the ' + late.length +
        ' item' + (late.length > 1 ? 's' : '') + ' already late keep' + (late.length > 1 ? '' : 's') + ' their old due date for the penalty.' : '') + '</p>' +
      '<label class="field"><span>Next lesson on</span><input type="date" id="rpDate" value="' + first + '" min="' + first + '"></label>' +
      '<p class="muted small" id="rpOut"></p><div class="row" style="justify-content:flex-end"><button class="btn ghost" data-no>Cancel</button><button class="btn" data-yes>Re-plan</button></div>');
    const lesson = PU.schedule.upNext().find(it => it.kind === 'class');
    const preview = () => {
      const date = $('#rpDate', m).value;
      $('[data-yes]', m).disabled = !date || date < first;
      if (!date || date < first) { $('#rpOut', m).textContent = 'Choose today or a later day.'; return; }
      const next = PU.schedule.build(PU.schedule.anchored(s, date));
      $('#rpOut', m).textContent = (lesson && next.items[lesson.id].due ? 'Next lesson: ' + lesson.id + ' on ' + D.fmt(next.items[lesson.id].due) + '. ' : '') + 'New projected finish: ' + D.fmt(next.finish) + '.';
    };
    $('#rpDate', m).oninput = preview; preview();
    $('[data-no]', m).onclick = () => m.remove();
    $('[data-yes]', m).onclick = () => {
      PU.schedule.replan($('#rpDate', m).value);
      m.remove();
      toast('Your remaining dates have been re-planned.');
      route();
    };
  }
  PU.replanDialog = replanDialog;

  async function pause() {
    if (!await ask('Pause the course?', 'Nothing new will be due while the course is paused. When you resume, every remaining date moves forward to start from that day.', 'Pause')) return;
    st().setup.pausedFrom = D.today();
    st().log.push({at: D.stamp(), what: 'Paused'});
    PU.store.save('pause');
    route();
  }
  function resume() {
    const from = D.today();
    PU.schedule.replan(from, 'Resumed and re-planned from ' + from);
    toast('Welcome back. Your remaining dates start today.');
    route();
  }

  function moveStart() {
    if (PU.schedule.started()) {
      modal('<h2>Move the start date</h2><p>You have already started, so the start date stays. Use <b>Re-plan remaining dates</b> instead: it moves everything you have not finished.</p>' +
        '<div class="row" style="justify-content:flex-end"><button class="btn ghost" onclick="this.closest(\'.modal\').remove()">Close</button><button class="btn" id="goRp">Re-plan</button></div>');
      $('#goRp').onclick = () => { $('.modal').remove(); replanDialog(); };
      return;
    }
    const s = st().setup;
    const m = modal('<h2>Move the start date</h2><p>Your first lesson will be on this date and every other date follows from it.</p>' +
      '<label class="field"><span>Start date</span><input type="date" id="msDate" value="' + s.start + '"></label>' +
      '<div class="row" style="justify-content:flex-end"><button class="btn ghost" data-no>Cancel</button><button class="btn" data-yes>Move</button></div>');
    $('[data-no]', m).onclick = () => m.remove();
    $('[data-yes]', m).onclick = () => {
      const start = $('#msDate', m).value;
      if (!start) return;
      st().setup = PU.schedule.withChoices(Object.assign({}, s, {start}));
      st().log.push({at: D.stamp(), what: 'Start moved to ' + start});
      PU.store.save('start');
      m.remove();
      route();
    };
  }

  // ---------------------------------------------------------------- Grades
  views.grades = view => {
    const g = PU.grades.course();
    const names = PU.grades.CATEGORY_NAME;
    const startPack = st().setup.startPack || 1, skipped = C.items.filter(it => PU.grades.CATEGORY[it.kind] && statusOf(it).key === 'skipped');
    const all = C.items.filter(it => PU.grades.CATEGORY[it.kind] && !skipped.includes(it));
    const finished = C.items.every(it => !PU.schedule.inCourse(it) || PU.schedule.isFinished(it.id));
    let html = '<div class="spread"><h1>' + (finished ? 'Report card · Course complete 🎓' : 'Grades') + '</h1>' +
      '<div class="score">' + (g.pct == null ? '—' : g.pct.toFixed(1) + '% · ' + esc(g.letter)) + '</div></div>' +
      '<p class="muted">Weights and letter bands come from the course policies. ' +
      (st().setup.latePolicy ? 'Late policy on: −5 points per late day, up to −30; missing overdue work counts as 0.' : 'No late policy: missing work is not counted until you submit it.') +
      ' Labs and homework keep your best attempt.' + (startPack > 1 ? ' You started with Pack ' + startPack + '. ' + PU.exams.skipped(startPack) + ': only work you submitted there is part of your grade.' : '') + '</p>';
    html += '<div class="card"><table><thead><tr><th>Category</th><th>Weight</th><th>Average</th><th>Scored</th><th>Waiting</th></tr></thead><tbody>';
    for (const c in C.weights) {
      const x = g.cats[c];
      html += '<tr><td>' + names[c] + '</td><td>' + x.weight + '%</td><td>' + (x.avg == null ? '—' : x.avg.toFixed(1) + '%') + '</td><td>' +
        x.scores.length + ' of ' + x.total + '</td><td>' + (x.waiting || '') + '</td></tr>';
    }
    html += '</tbody></table><p class="small muted" style="margin:10px 0 0">Bands: ' + C.bands.map(b => b[0] + ' ≥ ' + b[1]).join(' · ').replace(' ≥ 0', ' below 60') + '</p></div>';
    if (finished) html += '<div class="banner ok"><div class="grow"><b>You finished Python University' + (st().setup.name ? ', ' + esc(st().setup.name) : '') +
      '.</b> Final grade ' + g.pct.toFixed(1) + '% (' + esc(g.letter) + '), finished ' + esc(D.fmt(D.today())) + '.</div><button class="btn" onclick="print()">Print report card</button></div>';
    const review = PU.work.reviewList();
    if (review.length) html += '<div class="card"><h2>Scored low: review these lessons</h2><ul class="items">' +
      review.map(r => '<li><span class="t"><b>' + esc(r.text) + '</b><small>' + esc(r.detail) + '</small></span>' + r.links + '</li>').join('') + '</ul></div>';
    html += PU.exams.gradesCard();
    html += '<div class="card"><h2>Every graded item</h2><table><thead><tr><th>Item</th><th>Due</th><th>Score</th><th>Status</th></tr></thead><tbody>';
    for (const it of all) {
      const gr = PU.grades.item(it.id);
      const s = statusOf(it);
      html += '<tr><td><a href="#item/' + it.id + '">' + esc(KIND[it.kind] + ' · ' + it.title) + '</a></td><td>' + esc(PU.schedule.deadline(it.id) ? D.fmt(PU.schedule.deadline(it.id), {month: 'short', day: 'numeric', year: 'numeric'}) : '') +
        '</td><td>' + (gr && gr.score != null ? gr.score.toFixed(1) + '%' + (gr.penalty ? ' <span class="muted small">(−' + gr.penalty + ' late)</span>' : '') : '—') + '</td><td>' +
        (s.label ? '<span class="pill ' + s.cls + '">' + esc(s.label) + '</span>' : '') + '</td></tr>';
    }
    view.innerHTML = html + '</tbody></table></div>' + (skipped.length ? '<details class="card"><summary><b>Skipped (' + skipped.length + ')</b></summary><ul class="items">' +
      skipped.map(it => itemRow(it)).join('') + '</ul></details>' : '');
  };

  // -------------------------------------------------------------- Practice
  views.practice = (view, arg) => {
    if (arg && arg.startsWith('cards')) return flashcards(view, +arg.split('-')[1] || 1);
    if (arg && arg.startsWith('bank-')) return PU.exams.bank(view, arg.slice(5));
    let html = '<h1>Practice</h1><p class="muted">More practice, whenever you like. None of it counts toward your course grade.</p>' +
      '<div class="card"><div class="spread"><div><h2 style="margin:0">Practice pad</h2><span class="muted small">An empty editor for your own code, with files, arguments and step-through.</span></div><a class="btn" href="#item/PAD">Open</a></div></div>';
    for (const stage in C.banks) html += PU.exams.practiceCard(+stage);
    if ((C.fun || []).length) html += '<div class="card"><h2>🎨 Just for fun</h2><p class="muted small">Optional projects, not graded. Each one opens after its lesson.</p><ul class="items">' +
      C.fun.map(f => { const open = PU.work.isOpen(f.id); return '<li><span class="t"><b>' + esc(f.title) + '</b><small>' + esc((f.blurb || '') + ' · after ' + f.after_lesson) + '</small></span>' +
        (open ? '<a class="btn small ghost" href="#item/' + f.id + '">Open</a>' : '<span class="pill">🔒 after ' + esc(f.after_lesson) + '</span>') + '</li>'; }).join('') + '</ul></div>';
    html += '<div class="card"><h2>Flashcards</h2><p class="muted small">One deck per pack.</p><div class="row">' +
      Object.keys(C.decks).map(n => '<a class="btn small ghost" href="#practice/cards-' + n + '">Pack ' + n + '</a>').join('') + '</div></div>';
    view.innerHTML = html;
  };

  function flashcards(view, pack) {
    const cards = C.decks[pack] || [];
    let i = 0, back = false;
    view.innerHTML = '<div class="deck"><div class="spread"><a href="#practice">← Practice</a><b>Pack ' + pack + ' · ' + esc(C.packs[pack - 1] || '') + '</b></div>' +
      '<p class="muted" id="fcCount"></p><div class="flash" id="fc" tabindex="0"></div><div class="row" style="justify-content:center;margin-top:12px">' +
      '<button class="btn ghost" id="fcPrev">← Previous</button><button class="btn" id="fcFlip">Flip</button><button class="btn ghost" id="fcNext">Next →</button></div></div>';
    const paint = () => {
      if (!cards.length) { $('#fc').textContent = 'No cards for this pack.'; return; }
      $('#fc').textContent = cards[i][back ? 1 : 0];
      $('#fcCount').textContent = 'Card ' + (i + 1) + ' of ' + cards.length + (back ? ' · answer' : ' · question');
    };
    $('#fc').onclick = $('#fcFlip').onclick = () => { back = !back; paint(); };
    $('#fcNext').onclick = () => { i = (i + 1) % cards.length; back = false; paint(); };
    $('#fcPrev').onclick = () => { i = (i - 1 + cards.length) % cards.length; back = false; paint(); };
    paint();
  }

  // ----------------------------------------------------------- Course guide
  views.guide = view => {
    let html = '<h1>Course guide</h1><div class="card"><h2>About the course</h2><ul class="items">' +
      [['SYLLABUS.md', 'Syllabus: what you will learn, stage by stage'], ['POLICIES.md', 'Policies: grading, mastery and rules'], ['START_HERE.md', 'Start here: how the course works']]
        .map(([p, t]) => '<li><span class="t"><b>' + esc(t) + '</b></span><a class="btn small ghost" href="#doc/' + p + '">Read</a></li>').join('') + '</ul></div>';
    html += '<div class="card"><h2>Pack guides</h2><ul class="items">' + C.packs.map((name, i) => {
      const p = 'lessons/week_' + String(i + 1).padStart(2, '0') + '/README.md';
      return '<li><span class="tag">Pack ' + (i + 1) + '</span><span class="t"><b>' + esc(name) + '</b></span>' + (st().setup && i + 1 < st().setup.startPack ? '<span class="pill">Skipped</span>' : '') + '<a class="btn small ghost" href="#doc/' + p + '">Read</a></li>';
    }).join('') + '</ul></div>';
    view.innerHTML = html;
  };

  views.placement = view => PU.exams.placement(view);

  // --------------------------------------------------------------- Settings
  views.settings = view => {
    const s = st().setup;
    const f = PU.folder.status();
    let html = '<h1>Settings</h1>';
    html += '<div class="card"><h2>Course folder</h2><p>' + (f === 'connected' ? '✅ Connected. Submissions save into <b>Course Files for your AI/submissions</b>, and a copy of your progress into <b>progress/progress.json</b>.' :
      'Not connected. Your progress is kept in Chrome, but submissions cannot be saved into the course folder until you connect it.') + '</p>' +
      '<div class="row"><button class="btn" id="setFolder">' + (f === 'connected' ? 'Choose the folder again' : 'Connect course folder') + '</button><button class="btn ghost" id="setHelp">Show the setup steps</button></div></div>';
    if (s) {
      html += '<div class="card"><h2>Schedule and grading options</h2><p class="muted">Lessons start ' + esc(D.fmt(s.start)) + ' with ' + PU.exams.firstLesson(s.startPack || 1).id + '. Late policy: <b>' + (s.latePolicy ? 'on' : 'off') +
        '</b>. Written answers graded by: <b>' + ({builtin: 'the built-in AI in Chrome', own: 'your own AI', self: 'you, with the rubric'})[s.gradeMode] +
        '</b>. Steps for the Python exams: <b>' + (s.exams === false ? 'left out' : 'on') + '</b>.</p>' +
        '<div class="row"><button class="btn" id="setEdit">Change schedule and grading options</button><a class="btn ghost" href="#placement">Find your starting point</a></div></div>';
    }
    const cf = st().comfort || {};
    html += '<div class="card"><h2>Comfort</h2><div class="row"><label class="field"><span>Text size</span><select id="cfSize">' +
      [['90', 'Small'], ['100', 'Normal'], ['115', 'Large'], ['130', 'Extra large']].map(([v, t]) => '<option value="' + v + '"' + (String(cf.size || 100) === v ? ' selected' : '') + '>' + t + '</option>').join('') +
      '</select></label><label class="field"><span>Colors</span><select id="cfTheme">' + [['light', 'Light'], ['dark', 'Dark'], ['contrast', 'High contrast']].map(([v, t]) =>
        '<option value="' + v + '"' + ((cf.theme || 'light') === v ? ' selected' : '') + '>' + t + '</option>').join('') + '</select></label>' +
      '<label class="field"><span>Motion</span><select id="cfMotion"><option value="">Normal</option><option value="reduce"' + (cf.motion ? ' selected' : '') + '>Reduce</option></select></label></div>' +
      '<p class="muted small">Everything works with the keyboard and screen readers: Tab moves between controls, and results are announced.</p></div>';
    html += '<div class="card"><h2>Grades from your own AI</h2><p class="muted small">If your AI gave you a grades block (it starts with ' + PU.ai.BEGIN + '), paste it on the grading page.</p>' +
      '<a class="btn ghost" href="#grading">Open the grading page</a></div>';
    html += '<div class="card"><h2>Backup</h2><p class="muted small">Progress saves automatically in Chrome' + (f === 'connected' ? ' and in your course folder' : '') +
      '. <b>Save progress</b> also writes a dated copy into <b>Course Files for your AI → progress</b>. <b>Load progress</b> reads it back, for example on another computer or after clearing Chrome.</p>' +
      '<div class="row"><button class="btn ghost" id="setSave">Save progress</button><button class="btn ghost" id="setLoad">Load progress</button>' +
      '<button class="btn ghost" id="setPick">Load a progress file from somewhere else</button></div></div>';
    html += '<div class="card"><h2>Start over</h2><p class="muted small">Erase all progress in this browser and set up the course again. Files already in your course folder are not deleted.</p>' +
      '<button class="btn danger" id="setReset">Erase my progress</button></div>';
    view.innerHTML = html;
    ['cfSize', 'cfTheme', 'cfMotion'].forEach(id => $('#' + id, view).onchange = () => {
      st().comfort = {size: +$('#cfSize', view).value, theme: $('#cfTheme', view).value, motion: $('#cfMotion', view).value};
      PU.store.save('comfort');
      applyComfort();
    });
    $('#setFolder', view).onclick = connectFolder;
    $('#setHelp', view).onclick = () => welcome(true);
    if (s) $('#setEdit', view).onclick = () => setupWizard(true);
    $('#setSave', view).onclick = saveProgressFile;
    $('#setLoad', view).onclick = loadProgressFile;
    $('#setPick', view).onclick = chooseProgressFile;
    $('#setReset', view).onclick = async () => {
      if (!await ask('Erase all progress?', 'This removes your lessons, submissions, grades and schedule from this browser. If your course folder is connected, a copy stays in progress → backups.', 'Erase everything', true)) return;
      if (!await ask('Are you sure?', 'This cannot be undone.', 'Yes, erase', true)) return;
      if (PU.folder.status() === 'connected') {
        await PU.folder.write('progress/backups/before-erase-' + new Date().toISOString().replace(/[:.]/g, '-') + '.json', JSON.stringify(st(), null, 1)).catch(e => console.warn(e));
      }
      PU.store.reset();
      location.hash = 'today';
      route();
    };
  };

  views.help = view => {
    view.innerHTML = '<h1>Help</h1><div class="card"><h2>How the course works</h2><ul>' +
      '<li><b>Today</b> shows what is next. Click <b>Start</b> or <b>Open</b> on any item.</li>' +
      '<li>You can start at the beginning or later in the course. A placement test finds the right place. Change it any time in Settings.</li>' +
      '<li>The course goes in order: a lesson, its homework, then the next lesson. A lock 🔒 marks what is not open yet. Click it to see what comes first.</li>' +
      '<li>Finish early and your dates move up, so you finish the course sooner. Work is never late before its original due date.</li>' +
      '<li>Lessons open right here. Code examples have a <b>Run in Python</b> button. Python runs inside this page, with no internet.</li>' +
      '<li>At the bottom of each lesson, write your exit ticket and click <b>Finish lesson</b>. Your answer saves in the course folder and your progress updates.</li>' +
      '<li>Homework, labs and projects open in an editor. Use <b>Run</b> to try your code and <b>Check</b> to see what still needs work, then <b>Submit</b>.</li>' +
      '<li>Quizzes and exams are timed. You get one try. When time runs out, your answers are submitted automatically.</li>' +
      '<li>After you submit, you see your score and the answer key for that item.</li>' +
      '<li>The course gets you ready for four Python exams: PCEP, PCAP, PCPP1 and PCPP2. For each one there are workshops, a review session, a timed practice exam and a step to book the real one. After it you can take a week off.</li>' +
      '<li>Labs and homework can be resubmitted as often as you like. Your best score counts.</li></ul></div>' +
      '<div class="card"><h2>Saving</h2><p>Your progress saves by itself. Connect your course folder (top right) so submissions are saved as files too. ' +
      'Use <b>Save progress</b> for an extra dated copy in the course folder.</p><button class="btn ghost" id="hlpSetup">Show the Chrome setup steps</button></div>' +
      '<div class="card"><h2>Your own AI</h2><p>This whole folder is made to be shared with an AI assistant (Claude, ChatGPT, Gemini and others). ' +
      'The file <b>Course Files for your AI/AI_GRADING_GUIDE.md</b> tells any AI how to grade your work and record grades that this dashboard reads.</p></div>';
    $('#hlpSetup', view).onclick = () => welcome(true);
  };

  // ------------------------------------------------------- Chrome pop-up
  function welcome(again) {
    if (document.querySelector('[data-welcome]')) return;
    const chrome = isChrome();
    const sys = os();
    const openWith = sys === 'windows' ? 'Right-click <b>Python University Dashboard.html</b>, choose <b>Open with</b>, then <b>Google Chrome</b>.' :
      'Control-click (or right-click) <b>Python University Dashboard.html</b>, choose <b>Open With</b>, then <b>Google Chrome</b>.';
    const folderWhere = sys === 'windows' ? 'In the window that opens, click the course folder (the one that holds this dashboard), then click <b>Select Folder</b>.' :
      'In the window that opens, click the course folder (the one that holds this dashboard), then click <b>Open</b>. If you do not see it, look in <b>Documents</b> in the sidebar.';
    const m = modal(
      '<h1 data-welcome>Welcome to Python University</h1>' +
      (chrome ? '<div class="banner ok"><div class="grow">✅ You are using Google Chrome. Good, this course needs it.</div></div>' :
        '<div class="banner bad"><div class="grow"><b>This course must run in Google Chrome.</b> Other browsers cannot run Python here or save your work.<br>' + openWith +
        '<br>No Chrome yet? Get it free at <b>google.com/chrome</b>, then open this file with it.</div></div>') +
      '<p>Everything happens on this page: lessons, homework, labs, quizzes, exams, grades. You never need to open another file. ' +
      'Python is built in and works without internet.</p>' +
      '<h2>One-time setup so your work is saved</h2><ol class="steps">' +
      '<li>Click <b>Connect course folder</b> below.</li>' +
      '<li>' + folderWhere + '</li>' +
      '<li>Chrome asks to let this page edit files. Click <b>Edit files</b>' + ' (or <b>Allow</b>). If it offers <b>Allow on every visit</b>, choose that so you are not asked again.</li>' +
      '<li>Done. Your submissions now save in <b>Course Files for your AI → submissions</b>. If Chrome asks again another day, click <b>Reconnect folder</b> at the top and allow it.</li></ol>' +
      '<p class="muted small">Tips: keep <b>Python University Dashboard.html</b> and the <b>Course Files for your AI</b> folder together, and do not rename them. ' +
      (sys === 'mac' ? 'To find this page quickly, drag the dashboard file to the Dock or bookmark it in Chrome (⌘D).' : sys === 'windows' ? 'To find this page quickly, bookmark it in Chrome (Ctrl+D).' : 'Bookmark this page in Chrome to find it quickly.') + '</p>' +
      '<div class="row" style="justify-content:flex-end"><button class="btn ghost" data-skip>' + (again ? 'Close' : 'Skip for now') + '</button>' +
      (PU.folder.status() === 'connected' ? '' : '<button class="btn" data-connect' + (window.showDirectoryPicker ? '' : ' disabled') + '>Connect course folder</button>') + '</div>',
      {wide: true, sticky: !again});
    const finish = () => {
      m.remove();
      if (!st().welcomed) { st().welcomed = true; PU.store.save('welcome'); }
      if (!st().setup) setupWizard();
    };
    $('[data-skip]', m).onclick = finish;
    const c = $('[data-connect]', m);
    if (c) c.onclick = async () => {
      let ok = false;
      try { ok = await PU.folder.connect(); } catch (e) { toast(e.message, 6000); }
      if (!ok) return;
      m.remove();
      await afterConnect();
      finish();
    };
  }
  PU.welcome = welcome;

  // ------------------------------------------------------------ setup wizard
  function setupWizard(editing) {
    if (document.getElementById('wz')) return;
    if (!editing && !st().welcomed && !document.querySelector('.modal')) { welcome(false); return; }
    if (!editing && document.querySelector('.modal')) return;
    const old = st().setup;
    const s = JSON.parse(JSON.stringify(old || PU.schedule.defaultSetup(D.today())));
    let step = 0;
    const steps = ['Start', 'Your level', 'Study days', 'Days off', 'Python exams', 'Late work', 'Grading', 'Review'];
    const at = name => steps[step] === name;
    const m = modal('<div id="wz"></div>', {wide: true, sticky: true});
    const box = $('#wz', m);
    const dayPicker = (name, chosen) => '<div class="days">' + D.WEEKDAYS.map((d, i) =>
      '<label class="' + (chosen.includes(i) ? 'on' : '') + '"><input type="checkbox" name="' + name + '" value="' + i + '"' + (chosen.includes(i) ? ' checked' : '') + '>' + d.slice(0, 3) + '</label>').join('') + '</div>';
    const choice = (name, value, current, title, text) => '<label class="choice' + (String(current) === String(value) ? ' on' : '') + '"><input type="radio" name="' + name + '" value="' + value + '"' +
      (String(current) === String(value) ? ' checked' : '') + '><b>' + title + '</b><br><span class="muted small">' + text + '</span></label>';

    function workload(copy) {
      const setup = PU.schedule.withChoices(copy), sch = PU.schedule.build(setup);
      const weeks = Math.max(1, D.diff(setup.start, sch.finish) / 7);
      const perWeek = copy.studyDays.length * copy.perDay * 30;
      let maxLab = 0;
      for (const d in sch.days) {
        const labs = sch.days[d].filter(id => PU.item(id).kind === 'lab').length;
        if (labs > maxLab) maxLab = labs;
      }
      const lastClass = sch.items.L147 ? sch.items.L147.due : sch.finish;
      const lastLab = sch.items['LAB-49'] ? sch.items['LAB-49'].due : sch.finish;
      return {sch, start: setup.start, weeks, perWeek, maxLab, lag: D.diff(lastClass, lastLab)};
    }

    function paint() {
      let body = '';
      if (at('Start')) {
        body = '<h2>When do you want to start?</h2><p>Your first lesson is on this date. Every other due date is worked out from it.</p>' +
          (old && PU.schedule.started() ? '<p class="muted small">You have already started, so the start date is fixed. Use Re-plan on the Schedule page to move unfinished work.</p>' :
            '<label class="field"><span>Start date</span><input type="date" id="wStart" value="' + s.start + '"></label>') +
          '<label class="field"><span>Your first name (optional)</span><input type="text" id="wName" value="' + esc(s.name || '') + '" placeholder="For your report card"></label>' +
          '<label class="field"><span>Usual class time (optional)</span><input type="text" id="wTime" value="' + esc(s.classTime || '') + '" placeholder="For example 7:30 p.m."></label>';
      } else if (at('Your level')) {
        const test = C.items.find(it => it.kind === 'placement');
        const where = s.placement ? 'test' : s.startPack > 1 ? 'later' : 'first';
        body = '<h2>Where do you want to begin?</h2>' + (old && PU.schedule.started() ? '<p class="muted">Work you have finished stays finished.</p>' : '') +
          choice('where', 'first', where, 'At the beginning', 'Lesson 1. Choose this if you are new to Python or want to go through everything.') +
          choice('where', 'later', where, 'Later in the course', 'Choose this if you passed a Python exam or know its topics well. Everything before that is skipped. You can still open it, and it only counts toward your grade if you submit it.') +
          '<label class="field" id="wPackField" style="margin-left:30px"><span>What you know already</span><select id="wPack">' + PU.exams.laterOptions(s.startPack) + '</select></label>' +
          choice('where', 'test', where, 'Test me first', 'A short placement test: ' + test.exam.questions.length + ' questions for each level, up to ' + test.minutes + ' minutes a level. It stops at your level and suggests where to begin.');
      } else if (at('Study days')) {
        body = '<h2>Which days will you study?</h2><p class="muted">Each lesson takes about 30 minutes. You have ' + PU.schedule.lessons(s).length + ' lessons.</p>' +
          '<label class="field"><span>Lesson days</span>' + dayPicker('study', s.studyDays) + '</label>' +
          '<label class="field"><span>Lessons per study day</span><select id="wPer">' + [1, 2, 3].map(n => '<option value="' + n + '"' + (s.perDay === n ? ' selected' : '') + '>' + n + ' (' + n * 30 + ' min)</option>').join('') + '</select></label>' +
          '<label class="field"><span>Lab days</span><span class="muted small" style="font-weight:400">Each pack ends with a lab (60–90 min) and a timed quiz (30–55 min). Pick the day(s) for them, or none to do them on your lesson days.</span>' + dayPicker('lab', s.labDays) + '</label>' +
          '<label class="field"><span>Most packs on one lab day</span><select id="wLpd">' + [1, 2, 3].map(n => '<option value="' + n + '"' + (s.labsPerDay === n ? ' selected' : '') + '>' + n + ' (about ' + n * 2 + ' hours)</option>').join('') + '</select></label>';
      } else if (at('Days off')) {
        const yr = +s.start.slice(0, 4);
        body = '<h2>Days off</h2><p class="muted">Nothing is scheduled on days off. Everything moves to the next study day.</p>' +
          choice('hol', 'us', s.holidays, 'US federal holidays', D.usHolidays(yr).map(x => x[0]).join(', ') + '.') +
          choice('hol', 'none', s.holidays, 'No holidays', 'Study on every chosen day.') +
          '<label class="field"><span>Extra days off (one at a time)</span><div class="row"><input type="date" id="wHol"><button class="btn small ghost" id="wHolAdd" type="button">Add day off</button></div></label>' +
          '<div id="wHolList" class="row small"></div>' +
          '<label class="field" style="margin-top:14px"><span>Planned breaks (vacations, busy weeks)</span><div class="row"><input type="text" id="wBrName" placeholder="Name, e.g. Vacation" style="width:170px">' +
          '<input type="date" id="wBrFrom"> to <input type="date" id="wBrTo"><button class="btn small ghost" id="wBrAdd" type="button">Add break</button></div></label><div id="wBrList"></div>';
      } else if (at('Python exams')) {
        const finish = exams => D.fmt(workload(Object.assign({}, s, {exams})).sch.finish, {month: 'short', day: 'numeric', year: 'numeric'});
        body = '<h2>The four Python exams</h2><p class="muted">The course follows the exams of the Python Institute: PCEP, PCAP, PCPP1 and PCPP2. Taking them is optional and costs extra. You can change this later in Settings.</p>' +
          choice('ex', 'true', s.exams !== false, 'Get me ready for each exam', 'When you reach an exam: workshops on its topics, a review session, a timed practice exam, and a step to book the real one. Projected finish: ' + finish(true) + '.') +
          choice('ex', 'false', s.exams !== false, 'Leave the exams out', 'You go from project to next lesson. The practice exams stay open on the Practice page. Projected finish: ' + finish(false) + '.') +
          '<div id="wRest"><h3 style="margin-top:16px">A week off after each exam?</h3>' +
          choice('rest', 'ask', s.examBreak || 'ask', 'Ask me each time', 'You decide when you get there.') +
          choice('rest', 'always', s.examBreak || 'ask', 'Always plan a week off', 'Your dates leave seven free days after each exam. You can still say no when you get there.') + '</div>';
      } else if (at('Late work')) {
        body = '<h2>Late work</h2><p class="muted">You can change this later in Settings.</p>' +
          choice('late', 'false', s.latePolicy, 'No late penalty', 'If you fall behind, the dashboard warns you and offers to re-plan your remaining dates. Missing work is not counted until you submit it.') +
          choice('late', 'true', s.latePolicy, 'Use the late policy', 'Like a real class: 5 points off per late day (up to 30 points) and missing overdue work counts as 0. You can still re-plan, but work that is already late keeps its penalty.');
      } else if (at('Grading')) {
        body = '<h2>Grading written answers</h2><p class="muted">Code is checked automatically. Written answers (explanations, short essays) need a grader.</p>' +
          choice('gm', 'builtin', s.gradeMode, 'Built-in AI (recommended)', 'Chrome\'s own small AI grades your written answers right on this computer, offline, against the answer key. Needs Chrome 148 or newer and a fairly recent computer. Projects and the capstone still go to your own AI.') +
          choice('gm', 'own', s.gradeMode, 'My own AI', 'After each pack, share the course folder with your AI (Claude, ChatGPT, Gemini...). It grades using the guide in the folder. You cannot open the next pack\'s quiz until the last pack is graded.') +
          choice('gm', 'self', s.gradeMode, 'Score myself', 'After you submit, the dashboard shows the model answer and rubric and you choose your points.') +
          '<div class="row"><button class="btn small ghost" id="wTest" type="button">Test the built-in AI</button><span class="small" id="wTestOut"></span></div>';
      } else {
        const w = workload(s);
        body = '<h2>Your plan</h2><div class="grid3" style="margin:10px 0">' +
          '<div class="stat"><b>' + esc(D.fmt(w.start, {month: 'short', day: 'numeric', year: 'numeric'})) + '</b><span>Start, with ' + PU.exams.firstLesson(s.startPack || 1).id + '</span></div>' +
          '<div class="stat"><b>' + esc(D.fmt(w.sch.finish, {month: 'short', day: 'numeric', year: 'numeric'})) + '</b><span>Projected finish (' + Math.round(w.weeks) + ' weeks)</span></div>' +
          '<div class="stat"><b>' + (w.perWeek / 60).toFixed(1) + ' h</b><span>Lessons per week, plus homework, labs and quizzes</span></div></div>' +
          '<ul>' + (s.placement ? '<li>First you take the placement test. If you begin later in the course, you finish sooner.</li>' : s.startPack > 1 ? '<li>' + PU.exams.skipped(s.startPack) + '.</li>' : '') + '<li>Lessons on ' + s.studyDays.map(d => D.WEEKDAYS[d]).join(', ') + ', ' + s.perDay + ' a day.</li>' +
          '<li>Labs and quizzes on ' + (s.labDays.length ? s.labDays.map(d => D.WEEKDAYS[d]).join(' and ') : 'your lesson days') + ', up to ' + s.labsPerDay + ' pack' + (s.labsPerDay > 1 ? 's' : '') + ' a day.</li>' +
          '<li>Days off: ' + (s.holidays === 'us' ? 'US federal holidays' : 'no holidays') + (s.customHolidays.length ? ' plus ' + s.customHolidays.length + ' extra' : '') + (s.breaks.length ? ', ' + s.breaks.length + ' break' + (s.breaks.length > 1 ? 's' : '') : '') + '.</li>' +
          '<li>' + (s.exams === false ? 'Steps for the Python exams are left out.' : 'Workshops, a review session and a practice exam before each Python exam' + (s.examBreak === 'always' ? ', and a week off after it' : '') + '.') + '</li>' +
          '<li>Late policy ' + (s.latePolicy ? 'on' : 'off') + '. Written answers graded by ' + ({builtin: 'the built-in AI', own: 'your own AI', self: 'you'})[s.gradeMode] + '.</li></ul>' +
          (w.maxLab * 2 > 4 ? '<div class="banner warn"><div class="grow">Some lab days have ' + w.maxLab + ' packs (about ' + w.maxLab * 2 + ' hours). Consider adding a second lab day or fewer lessons per day.</div></div>' : '') +
          (w.lag > 21 ? '<div class="banner warn"><div class="grow">Labs finish ' + w.lag + ' days after your last lesson because there are not enough lab days. Add a lab day or allow more packs per lab day.</div></div>' : '') +
          (s.studyDays.length === 0 ? '<div class="banner bad"><div class="grow">Pick at least one lesson day.</div></div>' : '');
      }
      box.innerHTML = '<div class="spread"><span class="muted small">Step ' + (step + 1) + ' of ' + steps.length + ' · ' + steps[step] + '</span>' +
        (editing ? '<button class="btn small ghost" data-cancel>Cancel</button>' : '') + '</div>' + body +
        '<div class="row" style="justify-content:space-between;margin-top:18px">' + (step ? '<button class="btn ghost" data-back>← Back</button>' : '<span></span>') +
        '<button class="btn" data-next' + (at('Review') && !s.studyDays.length ? ' disabled' : '') + '>' + (at('Review') ? (editing ? 'Save changes' : 'Start the course') : 'Next →') + '</button></div>';
      wire();
    }

    function read() {
      const v = id => { const e = $('#' + id, box); return e ? e.value : null; };
      const picked = name => ($('input[name=' + name + ']:checked', box) || {}).value;
      if (at('Start')) {
        if (v('wStart')) s.start = v('wStart');
        s.name = (v('wName') || '').trim().slice(0, 40);
        s.classTime = (v('wTime') || '').trim().slice(0, 30);
      } else if (at('Your level')) {
        s.placement = picked('where') === 'test';
        s.startPack = picked('where') === 'later' ? +v('wPack') : picked('where') === 'test' ? s.startPack || 1 : 1;
      } else if (at('Study days')) {
        s.studyDays = $$('input[name=study]:checked', box).map(e => +e.value);
        s.labDays = $$('input[name=lab]:checked', box).map(e => +e.value);
        s.perDay = +v('wPer');
        s.labsPerDay = +v('wLpd');
      } else if (at('Days off')) s.holidays = picked('hol');
      else if (at('Python exams')) { s.exams = picked('ex') === 'true'; s.examBreak = picked('rest'); }
      else if (at('Late work')) s.latePolicy = picked('late') === 'true';
      else if (at('Grading')) s.gradeMode = picked('gm');
    }

    function wire() {
      $$('.days label', box).forEach(l => l.onclick = e => { e.preventDefault(); const i = $('input', l); i.checked = !i.checked; l.classList.toggle('on', i.checked); });
      $$('label.choice', box).forEach(l => l.addEventListener('change', () => { $$('input[name="' + $('input', l).name + '"]', box).forEach(i => i.closest('label').classList.toggle('on', i.checked)); }));
      const back = $('[data-back]', box); if (back) back.onclick = () => { read(); step--; paint(); };
      const cancel = $('[data-cancel]', box); if (cancel) cancel.onclick = () => m.remove();
      $('[data-next]', box).onclick = () => {
        read();
        if (at('Study days') && !s.studyDays.length) { toast('Pick at least one lesson day.'); return; }
        if (step < steps.length - 1) { step++; paint(); return; }
        if (old && !editing) return;
        st().setup = PU.schedule.withChoices(s);
        st().log.push({at: D.stamp(), what: editing ? 'Changed schedule options' : 'Started the course'});
        PU.store.save('setup');
        m.remove();
        toast(editing ? 'Saved. Your schedule has been updated.' : 'You are all set. ' + (s.placement ? 'Now find your starting point.' : 'Your first lesson is ' + D.fmt(s.start) + '.'));
        location.hash = s.placement ? 'placement' : 'today';
        route();
      };
      if (at('Your level')) {
        const level = () => { $('#wPackField', box).hidden = !$('input[name=where][value=later]', box).checked; };
        $$('input[name=where]', box).forEach(i => i.addEventListener('change', level));
        level();
      }
      if (at('Python exams')) {
        const rest = () => { $('#wRest', box).hidden = !$('input[name=ex][value=true]', box).checked; };
        $$('input[name=ex]', box).forEach(i => i.addEventListener('change', rest));
        rest();
      }
      if (at('Days off')) {
        const paintLists = () => {
          $('#wHolList', box).innerHTML = s.customHolidays.map((d, i) => '<span class="pill info">' + esc(D.fmt(d)) + ' <a href="#" data-rh="' + i + '">✕</a></span>').join(' ');
          $('#wBrList', box).innerHTML = s.breaks.map((b, i) => '<p class="small"><b>' + esc(b.name) + '</b>: ' + esc(D.fmt(b.from)) + ' to ' + esc(D.fmt(b.to)) + ' <a href="#" data-rb="' + i + '">remove</a></p>').join('');
          $$('[data-rh]', box).forEach(a => a.onclick = e => { e.preventDefault(); s.customHolidays.splice(+a.dataset.rh, 1); paintLists(); });
          $$('[data-rb]', box).forEach(a => a.onclick = e => { e.preventDefault(); s.breaks.splice(+a.dataset.rb, 1); paintLists(); });
        };
        $('#wHolAdd', box).onclick = () => { const d = $('#wHol', box).value; if (d && !s.customHolidays.includes(d)) s.customHolidays.push(d); paintLists(); };
        $('#wBrAdd', box).onclick = () => {
          const from = $('#wBrFrom', box).value, to = $('#wBrTo', box).value;
          if (!from || !to || to < from) { toast('Pick a start and end date for the break.'); return; }
          s.breaks.push({name: $('#wBrName', box).value.trim() || 'Break', from, to});
          paintLists();
        };
        paintLists();
      }
      if (at('Grading')) {
        $('#wTest', box).onclick = async () => {
          const out = $('#wTestOut', box);
          out.textContent = 'Checking…';
          try {
            const a = await PU.ai.availability();
            if (a === 'unavailable') { out.textContent = '❌ Not available in this browser or on this computer. Choose "My own AI" or "Score myself".'; return; }
            out.textContent = a === 'available' ? 'Grading a sample answer…' : 'Chrome is downloading its AI model. This happens once and can take a while…';
            const r = await PU.ai.test(p => { out.textContent = 'Downloading Chrome\'s AI model: ' + Math.round(p * 100) + '%'; });
            out.textContent = r.ok ? '✅ Works. Sample score ' + r.sample.score + '/2: ' + r.sample.feedback : '❌ Not available.';
          } catch (e) { out.textContent = '❌ ' + e.message; }
        };
      }
    }
    paint();
  }
  PU.setupWizard = setupWizard;

  function applyComfort() {
    const cf = st().comfort || {};
    document.documentElement.style.fontSize = (cf.size || 100) + '%';
    document.body.style.fontSize = (16 * (cf.size || 100) / 100) + 'px';
    document.documentElement.dataset.theme = cf.theme || 'light';
    document.documentElement.dataset.motion = cf.motion || '';
  }

  // ----------------------------------------------------------------- start
  PU.otherTab = () => {
    const m = modal('<h2>The dashboard is open in another tab</h2><p>Your latest work is in the other tab. Use one tab at a time, so nothing gets overwritten.</p>' +
      '<div class="row" style="justify-content:flex-end"><button class="btn">Continue in this tab</button></div>', {sticky: true});
    $('button', m).onclick = () => location.reload();
  };

  PU.start = async function () {
    await PU.store.load();
    applyComfort();
    shell();
    await PU.folder.init();
    window.addEventListener('hashchange', route);
    if (PU.folder.status() === 'connected') await afterConnect(true).catch(e => console.warn(e));
    else await PU.ai.loadGradesFile().catch(e => console.warn(e));
    route();
    if (!st().welcomed) welcome(false);
    else if (PU.folder.status() === 'needs-permission') toast('Click "Reconnect folder" at the top so your work saves into the course folder.', 6000);
    // Warm up Python in the background so the first Run is quick.
    setTimeout(() => { if (st().setup) PU.python.load().catch(() => {}); }, 2500);
  };
})();
