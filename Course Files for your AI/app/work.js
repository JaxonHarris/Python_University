'use strict';
/* Work screens: lessons, homework, labs, projects, quizzes, exams; submitting,
   grading, answer keys, step-through, plain-English errors, hints and review. */
(function () {
  const PU = window.PU;
  const C = window.PU_COURSE;
  const D = PU.dates;
  const esc = PU.md.esc;
  const st = () => PU.store.get();
  const views = PU.views;
  let ui;   // filled in on first use (app.js loads after this file)
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const KIND = () => PU.KIND;
  let cleanup = [];
  PU.work = {};
  PU.work.leave = () => { cleanup.forEach(f => { try { f(); } catch (e) {} }); cleanup = []; };

  const HINTS = window.PU_COURSE.hints || {};
  const GLOSSARY = window.PU_COURSE.glossary || [];

  // ------------------------------------------------------------ helpers
  function pathDoc(path) { return (typeof DOCS !== 'undefined' && DOCS.docs && DOCS.docs[path]) || null; }
  function docLinks(root) {
    $$('a[data-open]', root).forEach(a => a.onclick = e => { e.preventDefault(); openPath(a.dataset.open); });
  }
  /* Where a link to a course file goes in the dashboard: a screen's hash, or '' when
     the file has no screen of its own. */
  function screenFor(path) {
    let clean = path.split('#')[0];
    // Links to the old course home, its reader and its study desk open the matching screen.
    const reader = clean.match(/^(?:read|code)\.html\?(?:doc|file)=(.+)$/);
    if (reader) clean = reader[1];
    if (clean === '' || clean === 'index.html') return 'today';
    if (clean === 'dashboard/index.html') return /#(review|practice)/.test(path) ? 'practice' : 'grades';
    if (clean === 'calendar/CALENDAR.csv' || clean === 'calendar/course.ics') return 'schedule';
    // A lesson page or graded item opens its own screen.
    const lesson = C.items.find(it => it.page === clean);
    if (lesson) return 'item/' + lesson.id;
    const file = clean.split('/').pop();
    const work = C.items.find(i => i.files && i.kind !== 'project' && i.kind !== 'capstone' && i.file === file) || (C.fun || []).find(f => f.file === file) ||
      C.items.find(i => i.doc === clean || (i.doc && i.files && i.files[file] != null && i.doc.replace(/[^/]*$/, '') === clean.replace(/[^/]*$/, '')));
    if (work) return 'item/' + work.id;
    const q = clean.match(/quiz_week_(\d+)\.(html|md)$/);
    if (q) return 'item/QUIZ-' + q[1];
    const cards = clean.match(/flashcards_week_(\d+)\.tsv$/);
    if (cards) return 'practice/cards-' + +cards[1];
    const bank = clean.match(/stage_0(\d)\/drills\.html$/);
    if (bank) return 'practice/bank-' + bank[1] + (path.includes('#D') ? '/' + path.split('#')[1] : '');
    const exam = clean.match(/stage_0(\d)\/(midterm|final)\.html$/);
    const paper = exam && C.items.find(i => i.kind === exam[2] && i.stage === +exam[1]);
    if (paper) return 'item/' + paper.id;
    if (clean.endsWith('.md') && pathDoc(clean)) return 'doc/' + encodeURI(clean);
    if (clean.endsWith('.html') && clean.startsWith('lessons/')) return 'page/' + encodeURI(clean);
    return '';
  }
  PU.screenFor = screenFor;
  function openPath(path) {
    const to = screenFor(path);
    if (to) location.hash = to;
    else PU.ui.toast('That file is part of the course materials. You do not need to open it.');
  }
  PU.openPath = openPath;

  function pct(x) { return x == null ? '—' : (Math.round(x * 10) / 10) + '%'; }
  function attemptsOf(id) { const s = st().subs[id]; return s ? s.attempts : []; }
  function lastAttempt(id) { const a = attemptsOf(id); return a[a.length - 1] || null; }
  function lessonsOfPack(pack) { return C.items.filter(i => i.kind === 'class' && i.pack === pack); }

  // ------------------------------------------------- plain-English errors
  const EXPLAIN = [
    [/SyntaxError: (?:invalid syntax|expected ':')/, 'Python could not read this line. Look for a missing colon (:) at the end of if, for, while or def lines, or a missing bracket or quote.'],
    [/SyntaxError: unterminated string/, 'A string starts with a quote but never ends. Add the closing quote mark.'],
    [/SyntaxError: '\(' was never closed|was never closed/, 'A bracket was opened but never closed. Count your ( [ { and their closing partners.'],
    [/IndentationError: expected an indented block/, 'After a line ending in a colon, the next line must be indented (pushed right with 4 spaces).'],
    [/IndentationError: unexpected indent/, 'This line is indented more than Python expects. Line it up with the lines around it.'],
    [/IndentationError|TabError/, 'The spaces at the start of the lines do not line up. Use 4 spaces for each level and no tabs.'],
    [/NameError: name '([^']+)' is not defined/, 'Python does not know the name "$1". Check the spelling and capital letters, and make sure it is created (assigned or defined) before this line runs.'],
    [/TypeError: can only concatenate str \(not "(\w+)"\) to str/, 'You tried to join text and a value of type $1 with +. Turn the number into text first with str(...), or use an f-string.'],
    [/TypeError: unsupported operand type\(s\) for ([^:]+): '(\w+)' and '(\w+)'/, 'The $1 operation does not work between a $2 and a $3. Check the types of both values; you may need int(...), float(...) or str(...).'],
    [/TypeError: '(\w+)' object is not callable/, 'You used () after a $1 as if it were a function. Did a variable reuse a function\'s name?'],
    [/TypeError: (\w+)\(\) missing (\d+) required positional argument/, 'The function $1 needs more arguments than you gave it. Check how many values go in the brackets.'],
    [/TypeError: (\w+)\(\) takes (\d+) positional arguments? but (\d+) (?:was|were) given/, 'The function $1 takes $2 argument(s) but got $3. Check the call and the def line.'],
    [/ValueError: invalid literal for int\(\) with base 10: '([^']*)'/, 'int() cannot turn "$1" into a whole number. Check the input, or test it with .isdigit() first.'],
    [/ValueError: could not convert string to float/, 'float() got text that is not a number.'],
    [/IndexError: (?:list|string|tuple) index out of range/, 'You asked for a position that does not exist. Positions start at 0, and the last one is len(...) - 1.'],
    [/KeyError: (.+)/, 'The dictionary has no key $1. Check the spelling, or use .get() to supply a default.'],
    [/AttributeError: '(\w+)' object has no attribute '(\w+)'/, 'A $1 has no "$2". Check the spelling, or check that the value is the type you expect.'],
    [/ZeroDivisionError/, 'The program divided by zero. Check the value of the number you divide by before dividing.'],
    [/FileNotFoundError: .*'([^']+)'/, 'There is no file named "$1" in this exercise\'s folder. Check the name, or create the file first (it appears as a tab here).'],
    [/RecursionError/, 'A function kept calling itself and never stopped. Check the base case that ends the recursion.'],
    [/NotImplementedError/, 'This function still has its placeholder "raise NotImplementedError". Replace it with your own code.'],
    [/AssertionError/, 'A check (assert or a test) failed: the program produced something different from what was expected.'],
    [/EOFError/, 'The program asked for input() but no answer was given. Type your answers in the Input box, one per line.'],
    [/stopped: the program ran longer/, 'The program kept running for too long, so it was stopped. Look for a while loop whose condition never becomes False.'],
    [/UnboundLocalError: .*'(\w+)'/, 'Inside a function, "$1" is used before it gets a value there. Assign it first, or pass it in as an argument.'],
    [/can't start new thread|_multiprocessing|_posixshmem|does not support processes/, 'The Python inside this dashboard cannot start threads or extra processes, so this part cannot run here. In a lesson, "Show example output" shows what it prints. In the Stage 4 project, your AI runs it when it grades.'],
    [/FileExistsError/, 'The program tried to create a file or folder that already exists. Choose another name, or delete the old file first: open its tab and click ✕.'],
    [/ModuleNotFoundError: No module named '([^']+)'/, 'The module "$1" is not available here. This course uses only Python\'s built-in modules.'],
  ];
  function explainError(text) {
    if (!text) return '';
    // The last line that is in the student's files, not inside Python itself.
    const lineMatch = [...text.matchAll(/File "([^"]+)", line (\d+)/g)].filter(m => !/^(\/lib\/|<frozen)/.test(m[1])).pop() || text.match(/line (\d+)/);
    const where = lineMatch ? (lineMatch[2] ? 'Line ' + lineMatch[2] + (lineMatch[1] ? ' of ' + lineMatch[1].split('/').pop() : '') : 'Line ' + lineMatch[1]) : '';
    for (const [re, say] of EXPLAIN) {
      const m = text.match(re);
      if (m) return (where ? where + ': ' : '') + say.replace(/\$(\d)/g, (_, i) => m[+i] || '');
    }
    return where ? where + ': read the last line of the error above; it names the problem.' : '';
  }
  PU.explainError = explainError;
  // The same help for unit tests, about the first test that did not pass.
  function explainTests(text) {
    const first = text.split(/^={70}$/m)[1] || '';
    const help = explainError(first.split(/^-{70}\nRan /m)[0]);
    return help && 'First problem, in ' + (first.match(/(?:ERROR|FAIL): (\w+)/) || [0, 'your tests'])[1] + '. ' + help;
  }

  function consoleHtml(result) {
    let html = '';
    for (const [tag, text] of result.output || []) html += '<span class="' + (tag === 'err' ? 'err' : '') + '">' + esc(text.replace(/\/work\/[\w.-]+\//g, '')) + '</span>';
    if (!html) html = '<span class="muted">(The program printed nothing.)</span>';
    const errText = (result.output || []).filter(p => p[0] === 'err').map(p => p[1]).join('');
    const help = result.status === 'error' || result.status === 'timeout' ? explainError(errText) : '';
    if (help) html += '\n<span class="todo">💡 ' + esc(help) + '</span>';
    return html;
  }

  // --------------------------------------------------- lesson pages (iframe)
  /* Course pages run in a frame and talk to the dashboard with messages (see
     tools/frame_bridge.js and tools/lesson_nav.js). */
  let frameHandler = null, sendLesson = null;
  function frameMessages(frame, it) {
    if (frameHandler) window.removeEventListener('message', frameHandler);
    const post = m => frame.contentWindow && frame.contentWindow.postMessage(Object.assign({pu: 1}, m), '*');
    sendLesson = it ? () => post(lessonState(it)) : null;
    frameHandler = async e => {
      const m = e.data || {};
      if (m.pu !== 1 || e.source !== frame.contentWindow) return;
      if (m.type === 'open') {
        let href = String(m.href);
        if (/^https?:/.test(href) && !href.startsWith(location.origin + '/')) { window.open(href, '_blank', 'noopener'); return; }
        try { href = decodeURIComponent(href); } catch (err) { return; }
        const i = href.indexOf('Course Files for your AI/');
        if (i >= 0) openPath(href.slice(i + 'Course Files for your AI/'.length));
      } else if (m.type === 'run') {
        let text, r = null;
        try {
          r = await PU.python.run({files: {'example.py': m.code}, main: 'example.py', folder: 'lesson'});
          text = (r.output || []).map(p => p[1]).join('') || '(The program printed nothing.)';
          if (r.status === 'error' || r.status === 'timeout') {
            const help = explainError(text);
            if (help) text += '\n💡 ' + help;
          }
        } catch (err) { text = 'Python could not start: ' + err.message; }
        let image = null;
        try { const pic = r && PU.python.draw(r.drawing); if (pic) image = pic.toDataURL('image/png'); } catch (err) {}
        post({type: 'ran', box: m.box, text, image});
      } else if (m.type === 'save') {
        const name = String(m.name || '').replace(/[^\w.-]+/g, '_').replace(/^\.+/, '').slice(-80) || 'answer.txt';
        const r = await PU.saveFile('submissions/' + name, String(m.text || ''), {keepOld: !/^lesson_\d+_exit\.txt$/.test(name)});
        post({type: 'saved', ref: m.ref, ok: r.ok, text: r.text});
      } else if (m.type === 'ready') {
        if (it) await recallExit(it);
        if (sendLesson) sendLesson();
        const n = it && it.n ? it.n : 999;
        if (GLOSSARY.length) post({type: 'glossary', terms: GLOSSARY.filter(g => !g.first_lesson || +g.first_lesson.slice(1) <= n)});
      } else if (m.type === 'goto') {
        location.hash = PU.item(m.id) ? 'item/' + m.id : 'today';
      } else if (it && m.type === 'exit') {
        keepExit(it, m.text);
        if (!m.save) return;
        const r = await PU.saveFile(exitPath(it), String(m.text));
        post({type: 'saved', ref: m.ref, ok: r.ok, text: r.text});
      } else if (it && m.type === 'code') {
        st().practice[it.id] = String(m.text || '').slice(0, 50000);
        PU.store.save('practice');
      } else if (m.type === 'pad') {
        openPad();
      } else if (it && m.type === 'finish') {
        keepExit(it, m.text);
        await finishLesson(it);
      } else if (it && m.type === 'unfinish') {
        unfinishLesson(it);
      }
    };
    window.addEventListener('message', frameHandler);
    cleanup.push(() => { window.removeEventListener('message', frameHandler); frameHandler = null; sendLesson = null; });
  }

  // ------------------------------------------------ exit tickets, finishing
  const exitPath = it => 'submissions/lesson_' + String(it.n).padStart(3, '0') + '_exit.txt';
  const exitText = it => ((st().exits[it.id] || {}).text || '');
  function keepExit(it, text) {
    text = String(text == null ? '' : text).slice(0, 20000);
    if (text === exitText(it)) return;
    st().exits[it.id] = {text, at: D.stamp()};
    PU.store.save('exit');
  }
  // An answer that is only in the folder (saved on another computer, or put there by hand).
  async function recallExit(it) {
    if (exitText(it).trim()) return;
    const text = await PU.folder.read(exitPath(it));
    if (text && text.trim()) keepExit(it, text);
  }

  function stepLabel(x) {
    if (x.kind === 'class') return 'Next lesson: ' + x.id + ' · ' + x.title;
    return 'Next: ' + (['hw', 'lab', 'quiz'].includes(x.kind) ? KIND()[x.kind] + ' · ' : '') + (x.kind === 'hw' ? x.id + ' · ' : '') + x.title;
  }

  /* The dates a lesson mentions, in the student's own schedule: the day a lesson is planned
     for or was finished, and the day other work is due. */
  function lessonDates() {
    const out = {};
    for (const x of C.items) {
      const day = x.kind !== 'class' && PU.schedule.isFinished(x.id) ? PU.schedule.deadline(x.id) : PU.dueOf(x.id);
      out[x.id] = day ? D.fmt(day, {weekday: 'short', month: 'short', day: 'numeric'}) : PU.schedule.inCourse(x) ? 'a day you get when you resume the course' : 'any day you like';
    }
    return out;
  }

  const exitNotes = {};     // lesson id -> where its exit ticket went, shown after finishing
  function lessonState(it) {
    const lessons = PU.schedule.lessons(), next = PU.schedule.upNext()[0], ahead = PU.schedule.daysAhead();
    const day = next && PU.dueOf(next.id);
    const notes = [exitNotes[it.id],
      ahead && 'You are ' + PU.plural(ahead, 'study day') + ' ahead, so your dates moved up.',
      day > D.today() && 'The next step is planned for ' + D.fmt(day) + '. You can also start it now.'];
    return {type: 'lesson', done: !!st().done[it.id], count: lessons.filter(l => st().done[l.id]).length, total: lessons.length, undo: PU.schedule.canUndo(it.id),
            exit: exitText(it), code: st().practice[it.id] || '', note: notes.filter(Boolean).join(' '), next: next ? [{id: next.id, label: stepLabel(next)}] : [],
            dates: lessonDates(), day: PU.dueOf(it.id) ? D.fmt(PU.dueOf(it.id)) + (st().setup.classTime ? ', ' + st().setup.classTime.replace(/\.$/, '') : '') : PU.schedule.inCourse(it) ? 'The course is paused' : 'Not in your schedule'};
  }

  async function finishLesson(it) {
    // Progress first: asking Chrome for the folder can take the student a while.
    if (!st().done[it.id]) st().done[it.id] = D.stamp();
    PU.store.save('lesson');
    paintLesson(it);
    if (exitText(it).trim()) {
      const r = await PU.saveFile(exitPath(it), exitText(it));
      exitNotes[it.id] = 'Exit ticket: ' + r.text[0].toLowerCase() + r.text.slice(1) + (r.text.endsWith('.') ? '' : '.');
    } else await PU.askFolder();
    paintLesson(it);
  }
  function unfinishLesson(it) {
    if (!PU.schedule.canUndo(it.id)) return;
    delete st().done[it.id];
    PU.store.save('lesson');
    paintLesson(it);
  }
  // The top of the lesson screen. It is painted again when the lesson is finished, because that opens the next step.
  function paintLesson(it) {
    const head = $('#lessonHead');
    if (head && head.dataset.id === it.id) {
      head.innerHTML = lessonHead(it);
      const finish = $('#lessonDone button', head);
      if (finish) finish.onclick = () => finishLesson(it);
    }
    if (sendLesson) sendLesson();
  }
  function lessonHead(it) {
    const items = C.items.filter(i => i.kind === 'class');
    const idx = items.indexOf(it);
    const prev = items[idx - 1], next = items[idx + 1];
    const tasks = C.items.filter(i => i.after === it.id && (PU.schedule.inCourse(i) || PU.schedule.isSkipped(i)));
    const fun = (C.fun || []).filter(f => f.after_lesson === it.id);
    const lock = id => (isOpen(id) ? '' : '🔒 ');
    const date = PU.dateLine(it.id, true);
    return '<div class="workhead"><div><span class="tag class">Lesson</span> <span class="muted small">Pack ' + it.pack + ' · ' + esc(C.packs[it.pack - 1] || '') +
      (date ? ' · ' + esc(date) : '') + '</span><h1>' + esc(it.id + ' · ' + it.title) + '</h1>' +
      (it.notes ? '<p class="muted small" style="margin:0">' + esc(it.notes) + '</p>' : '') + '</div>' +
      '<div class="row">' + (prev ? '<a class="btn ghost small" href="#item/' + prev.id + '">← ' + prev.id + '</a>' : '') +
      (it.guide ? '<a class="btn ghost small" href="#doc/' + encodeURI(it.guide) + '">Pack guide</a>' : '') +
      '<span id="lessonDone">' + (st().done[it.id] ? '<span class="pill ok">Finished ✓</span>' : '<button class="btn">Finish lesson</button>') + '</span>' +
      (next ? '<a class="btn ghost small" href="#item/' + next.id + '">' + lock(next.id) + next.id + ' →</a>' : '') + '</div></div>' +
      (tasks.length ? '<div class="banner info"><div class="grow">After this lesson: ' + tasks.map(t => lock(t.id) + '<a href="#item/' + t.id + '">' + esc((t.kind === 'workshop' ? '' : KIND()[t.kind] + ' · ') + t.title) + '</a>').join(', ') + '</div></div>' : '') +
      (fun.length ? '<div class="banner ok"><div class="grow">🎨 <b>Just for fun</b> (optional, not graded): ' + fun.map(f => lock(f.id) + '<a href="#item/' + f.id + '">' + esc(f.title) + '</a>' + (f.blurb ? ' · ' + esc(f.blurb) : '')).join('; ') + '</div></div>' : '');
  }

  function lessonView(view, it) {
    view.innerHTML = '<div id="lessonHead" data-id="' + it.id + '"></div>' +
      '<iframe class="frame" title="' + esc(it.title) + '" src="' + encodeURI('Course Files for your AI/' + it.page) + '"></iframe>';
    frameMessages($('iframe', view), it);
    paintLesson(it);
  }

  // ------------------------------------------------------------ practice pad
  // An editor with files, arguments and step-through that belongs to no assignment.
  const PAD = {id: 'PAD', kind: 'fun', title: 'Practice pad', folder: 'practice', blurb: 'Try any code here. It is not graded.',
               files: {'practice.py': '# Write any code here and click Run.\nprint("Hello!")\n'}};
  // Over the lesson or guide, so the instructions stay where they are. With a name, that file opens. An example the student already changed stays changed.
  function openPad(name, code) {
    if (name) {
      const draft = st().drafts.PAD = st().drafts.PAD || {files: JSON.parse(JSON.stringify(PAD.files))};
      if (draft.files[name] == null) draft.files[name] = code;
    }
    const m = PU.ui.modal('<div class="row" style="justify-content:flex-end"><button class="btn ghost small" data-x>Close</button></div><div id="pad"></div>', {wide: true, sticky: true});
    $('[data-x]', m).onclick = () => m.remove();
    workView($('#pad', m), PAD, name);
  }
  /* A guide, with a button under each Python example that opens it in the practice pad.
     Closed-book pages have no buttons. */
  function showGuide(body, path) {
    const md = pathDoc(path);
    body.innerHTML = md ? PU.md.render(md, path) : '<p>This guide is not in this copy of the course.</p>';
    docLinks(body);
    if (!md || /^\*\*.*closed-book/im.test(md.slice(0, 400))) return;
    const examples = $$('pre[data-lang="python"]', body), stem = path.split('/').pop().replace(/\.md$/, '').toLowerCase().replace(/\W/g, '_');
    examples.forEach((pre, i) => {
      const name = 'example_' + (stem === 'readme' ? path.split('/').slice(-2)[0] : stem) + (examples.length > 1 ? '_' + (i + 1) : '') + '.py';
      const b = PU.ui.h('<button class="btn small ghost try">▶ Try this code</button>');
      b.onclick = () => openPad(name, pre.textContent + '\n');
      pre.after(b);
    });
  }

  // ------------------------------------------------------- what is not open yet
  // The optional projects open after their lesson. Everything else follows the course order.
  const funProject = id => (id === 'PAD' ? PAD : (C.fun || []).find(f => f.id === id));
  function comesFirst(id) {
    const fun = funProject(id), lesson = fun && PU.item(fun.after_lesson);
    if (!fun) return PU.schedule.opensAfter(id);
    return PU.schedule.opensAfter(lesson.id).concat(lesson);
  }
  function isOpen(id) {
    const fun = funProject(id), lesson = fun && PU.item(fun.after_lesson);
    return fun ? !lesson || !!st().done[lesson.id] || !PU.schedule.inCourse(lesson) : PU.schedule.isOpen(id);
  }
  PU.work.isOpen = isOpen;

  function lockedView(view, it) {
    const need = comesFirst(it.id), first = need.find(x => isOpen(x.id)) || need[0];
    const kind = it.kind === 'fun' ? 'project' : it.kind === 'certexam' ? 'step' : KIND()[it.kind].toLowerCase(), date = it.kind === 'fun' ? '' : PU.dateLine(it.id, true);
    view.innerHTML = '<div class="workhead"><div><span class="tag ' + it.kind + '">' + (it.kind === 'fun' ? 'Just for fun' : KIND()[it.kind]) + '</span> <span class="muted small">' + (it.pack ? 'Pack ' + it.pack : '') +
      (date ? ' · ' + esc(date) : '') + '</span><h1>' + esc((it.kind === 'class' || it.kind === 'hw' ? it.id + ' · ' : '') + it.title) + '</h1></div></div>' +
      '<div class="card" id="locked"><h2>🔒 This ' + kind + ' is not open yet</h2><p>The course goes in order, because each step uses what came before it. ' +
      (need.length === 1 ? 'Finish this first:' : need.length <= 6 ? 'Finish these ' + need.length + ' first:' : need.length + ' steps come first. These are next:') + '</p>' +
      '<ul class="items">' + need.slice(0, 6).map(x => PU.itemRow(x)).join('') + '</ul>' +
      '<p style="margin:16px 0 0"><a class="btn" href="#item/' + first.id + '">' + esc(stepLabel(first)) + '</a></p></div>';
  }

  views.page = (view, path) => {
    // Lessons, quizzes and exams have their own screens, which keep the course order.
    const screen = screenFor(path);
    if (screen && !screen.startsWith('page/')) { location.replace('#' + screen); return; }
    view.innerHTML = '<div class="workhead"><div><a href="javascript:history.back()">← Back</a><h1>' + esc(path.split('/').pop()) + '</h1></div></div>' +
      '<iframe class="frame" title="Course page" src="' + encodeURI('Course Files for your AI/' + path) + '"></iframe>';
    frameMessages($('iframe', view), null);
  };

  // What is in the pack or stage a guide belongs to, with the student's own dates. The guides themselves have no dates.
  function guideDates(path) {
    const [, kind, n] = path.match(/^lessons\/(week|stage)_(\d\d)\/(?:README|garden)\.md$/) || [];
    if (!kind) return '';
    // A pack has its lessons, homework, lab and quiz, and the workshops that follow its lessons. The rest is on the stage's page.
    const ofPack = it => it.pack === +n && (!it.stage || PU.item(it.after).kind !== 'project' && (it.kind !== 'workshop' || PU.item(it.after).kind === 'class'));
    const mine = C.items.filter(it => (PU.schedule.inCourse(it) || PU.schedule.isSkipped(it)) && (kind === 'week' ? ofPack(it) && !it.cert : it.stage === +n));
    const at = id => { const e = PU.schedule.get().items[id] || {}; return (e.due || e.next || '9999') + String(Math.round((e.seq || 0) * 100)).padStart(9, '0'); };
    return mine.length ? '<div class="card" id="guideDates"><h2>' + (mine.every(PU.schedule.isSkipped) ? 'Skipped. Open anything you like' : 'Your dates') + '</h2><ul class="items">' + mine.sort((a, b) => at(a.id).localeCompare(at(b.id))).map(it => PU.itemRow(it)).join('') + '</ul></div>' : '';
  }

  views.doc = (view, path) => {
    // Workshops and project briefs have their own screens, which keep the course order.
    const screen = screenFor(path);
    if (screen && !screen.startsWith('doc/')) { location.replace('#' + screen); return; }
    view.innerHTML = '<div class="workhead"><div><a href="javascript:history.back()">← Back</a></div></div>' + guideDates(path) + '<article class="doc" id="docBody"></article>';
    showGuide($('#docBody', view), path);
    // Checks for self-study have their notes underneath.
    const guide = C.guides.find(g => g.doc === path && g.notes);
    if (guide) PU.keys(guide.notes).then(key => {
      if (key && $('#docBody', view)) $('#docBody', view).after(PU.ui.h('<details class="card" id="notes" style="margin-top:16px"><summary><b>Answer notes</b> <span class="muted small">(try a check before you look)</span></summary><div class="doc" style="border:0;padding:8px 0">' + PU.md.render(key.md, 'instructor/keys/x.md') + '</div></details>'));
    });
  };

  // -------------------------------------------------------------- editors
  function editor(host, files, opts) {
    // files: {name: text}; returns {get(), active()}
    const names = Object.keys(files);
    let active = opts.main && files[opts.main] != null ? opts.main : names[0];
    host.innerHTML = '<div class="tabs" role="tablist"></div><div class="editor"><div class="nums" aria-hidden="true"></div>' +
      '<textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Code editor"></textarea></div>';
    const tabs = $('.tabs', host), ta = $('textarea', host), nums = $('.nums', host);
    const extra = n => opts.canAdd && !(opts.starter || []).includes(n);
    const paintTabs = () => {
      tabs.innerHTML = Object.keys(files).map(n => '<button role="tab" aria-selected="' + (n === active) + '" class="' + (n === active ? 'on' : '') + '" data-f="' + esc(n) + '">' + esc(n) + '</button>' +
        (n === active && extra(n) ? '<button class="on del" data-del title="Delete this file" aria-label="Delete ' + esc(n) + '">✕</button>' : '')).join('') +
        (opts.canAdd ? '<button data-add title="Add a file">＋ file</button>' : '');
      $$('[data-f]', tabs).forEach(b => b.onclick = () => { files[active] = ta.value; active = b.dataset.f; load(); });
      const add = $('[data-add]', tabs), del = $('[data-del]', tabs);
      if (add) add.onclick = () => {
        const name = (prompt('Name of the new file (for example notes.txt or helpers.py):') || '').trim();
        if (!name) return;
        if (!/^\w[\w.-]*(\/\w[\w.-]*)*$/.test(name)) { PU.ui.toast('Use only letters, numbers, dots, - and _ in a file name, without spaces.', 5000); return; }
        files[active] = ta.value;
        if (files[name] == null) files[name] = '';
        active = name; load(); opts.onChange && opts.onChange();
      };
      if (del) del.onclick = async () => {
        if (ta.value.trim() && !await PU.ui.ask('Delete ' + esc(active) + '?', 'This removes the file from this exercise. Files you already submitted are kept.', 'Delete', true)) return;
        delete files[active];
        active = Object.keys(files)[0]; load(); opts.onChange && opts.onChange();
      };
    };
    const paintNums = () => {
      const n = ta.value.split('\n').length;
      let s = '';
      for (let i = 1; i <= n; i++) s += i + '\n';
      nums.textContent = s;
      nums.scrollTop = ta.scrollTop;
    };
    function load() {
      ta.value = files[active] || '';
      ta.readOnly = !!opts.readOnly;
      paintTabs();
      paintNums();
    }
    ta.addEventListener('input', () => { files[active] = ta.value; paintNums(); opts.onChange && opts.onChange(); });
    ta.addEventListener('scroll', () => { nums.scrollTop = ta.scrollTop; });
    ta.addEventListener('keydown', e => {
      if (e.key === 'Tab' && !e.shiftKey) {
        e.preventDefault();
        const s = ta.selectionStart, en = ta.selectionEnd;
        ta.setRangeText('    ', s, en, 'end');
        ta.dispatchEvent(new Event('input'));
      } else if (e.key === 'Enter') {
        // Keep the indentation of the current line, plus 4 after a colon.
        const s = ta.selectionStart;
        const line = ta.value.slice(ta.value.lastIndexOf('\n', s - 1) + 1, s);
        let pad = (line.match(/^\s*/) || [''])[0];
        if (/:\s*$/.test(line)) pad += '    ';
        if (pad) { e.preventDefault(); ta.setRangeText('\n' + pad, s, ta.selectionEnd, 'end'); ta.dispatchEvent(new Event('input')); }
      } else if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault(); opts.onRun && opts.onRun();
      }
    });
    load();
    return {
      files: () => { files[active] = ta.value; return files; },
      active: () => active,
      reload: next => {
        const all = Object.assign({}, next);   // next can be this editor's own file list
        Object.keys(files).forEach(k => delete files[k]);
        Object.assign(files, all);
        if (files[active] == null) active = Object.keys(files)[0];
        load();
      },
      jump: line => {
        const lines = ta.value.split('\n');
        const pos = lines.slice(0, line - 1).join('\n').length + (line > 1 ? 1 : 0);
        ta.focus(); ta.setSelectionRange(pos, pos + (lines[line - 1] || '').length);
      },
    };
  }

  // ---------------------------------------------------------- step-through
  async function stepThrough(code, stdin) {
    const m = PU.ui.modal('<div class="spread"><h2>Step through your code</h2><button class="btn ghost small" data-x>Close</button></div><p class="muted small" id="stInfo">Running…</p><div id="stBody"></div>', {wide: true});
    $('[data-x]', m).onclick = () => m.remove();
    let r;
    try { r = await PU.python.trace({code, stdin}); }
    catch (e) { $('#stInfo', m).textContent = 'Python could not start: ' + e.message; return; }
    const steps = r.steps;
    if (!steps.length) { $('#stInfo', m).textContent = r.error || 'Nothing to step through.'; return; }
    const lines = code.split('\n');
    let i = 0;
    $('#stInfo', m).textContent = steps.length + ' steps' + (r.error ? ' · ended with: ' + r.error : '') + '. Use the buttons or the ← → keys.';
    const body = $('#stBody', m);
    body.innerHTML = '<div class="row" style="margin-bottom:8px"><button class="btn small ghost" data-first>⏮</button><button class="btn small" data-prev>← Back</button>' +
      '<button class="btn small" data-next>Next →</button><button class="btn small ghost" data-last>⏭</button><input type="range" min="0" max="' + (steps.length - 1) + '" value="0" style="flex:1" aria-label="Step"></div>' +
      '<div class="split"><pre class="console" id="stCode" style="max-height:380px"></pre><div><b>Variables</b><table id="stVars"></table><b>Printed so far</b><pre class="console" id="stOut" style="min-height:40px"></pre></div></div>';
    const paint = () => {
      const s = steps[i];
      $('#stCode', m).innerHTML = lines.map((l, n) => (n + 1 === s.line ? '<span style="background:#3c5a50;display:block">' : '<span style="display:block">') +
        String(n + 1).padStart(3) + '  ' + esc(l || ' ') + '</span>').join('');
      $('#stVars', m).innerHTML = Object.keys(s.vars).length ? Object.entries(s.vars).map(([k, v]) => {
        const prevV = i ? (steps[i - 1].vars || {})[k] : undefined;
        return '<tr><td><code>' + esc(k) + '</code></td><td><code' + (prevV !== v ? ' style="background:#fff2b3"' : '') + '>' + esc(v) + '</code></td></tr>';
      }).join('') : '<tr><td class="muted">(none yet)</td></tr>';
      $('#stOut', m).textContent = s.out;
      $('input[type=range]', m).value = i;
      $('#stInfo', m).textContent = 'Step ' + (i + 1) + ' of ' + steps.length + ' · line ' + s.line + (s.func !== '<module>' ? ' in ' + s.func + '()' : '') + (s.event === 'return' ? ' (returning)' : '');
    };
    $('[data-next]', m).onclick = () => { if (i < steps.length - 1) i++; paint(); };
    $('[data-prev]', m).onclick = () => { if (i) i--; paint(); };
    $('[data-first]', m).onclick = () => { i = 0; paint(); };
    $('[data-last]', m).onclick = () => { i = steps.length - 1; paint(); };
    $('input[type=range]', m).oninput = e => { i = +e.target.value; paint(); };
    m.addEventListener('keydown', e => { if (e.key === 'ArrowRight') $('[data-next]', m).click(); if (e.key === 'ArrowLeft') $('[data-prev]', m).click(); });
    m.tabIndex = -1; m.focus();
    paint();
  }

  // ---------------------------------------------------------------- hints
  function hintsBox(it) {
    const all = HINTS[it.id];
    if (!all) return '';
    const used = (st().hintsUsed || {})[it.id] || {};
    return '<details class="card" id="hints"><summary><b>💡 Stuck? Hints for each exercise</b> <span class="muted small">(three levels, from a nudge to nearly the answer. They do not change your score.)</span></summary>' +
      Object.entries(all).map(([label, list]) => {
        const seen = used[label] || 0;
        return '<div class="hintset" data-label="' + esc(label) + '"><div class="row"><b class="grow">' + esc(label) + '</b>' +
          (seen < list.length ? '<button class="btn small ghost" data-hint>Show hint ' + (seen + 1) + ' of ' + list.length + '</button>' : '') + '</div>' +
          list.slice(0, seen).map((h, n) => '<div class="hint"><b>' + (n + 1) + '</b><div>' + PU.md.render(h, '') + '</div></div>').join('') + '</div>';
      }).join('') + '</details>';
  }
  function wireHints(root, it) {
    $$('[data-hint]', root).forEach(b => b.onclick = () => {
      const label = b.closest('.hintset').dataset.label;
      const s = st();
      s.hintsUsed = s.hintsUsed || {};
      s.hintsUsed[it.id] = s.hintsUsed[it.id] || {};
      s.hintsUsed[it.id][label] = (s.hintsUsed[it.id][label] || 0) + 1;
      PU.store.save('hint');
      b.closest('details').outerHTML = hintsBox(it).replace('<details', '<details open');
      wireHints(root, it);
      // The keyboard stays on the exercise: on its next hint, or on its list when there are no more.
      const set = $$('.hintset', root).find(x => x.dataset.label === label), next = $('[data-hint]', set);
      if (!next) set.tabIndex = -1;
      (next || set).focus();
    });
  }

  // -------------------------------------------------- the gate for own-AI mode
  function waitingForAI() {
    const out = [];
    for (const it of C.items) {
      if (it.kind === 'class') continue;
      const a = lastAttempt(it.id);
      if (!a) continue;
      const g = PU.grades.item(it.id);
      if (g && g.final) continue;
      if ((a.parts || []).some(p => p.score == null) || a.needsAI) out.push(it);
    }
    return out;
  }
  PU.work.waitingForAI = waitingForAI;
  PU.work.gateText = () => 'Share the course folder with your AI before your next quiz or exam.';

  function blockedBy(it) {
    if (st().setup.gradeMode !== 'own' || !['quiz', 'midterm', 'final'].includes(it.kind)) return [];
    // Everything from earlier packs must be graded first.
    return waitingForAI().filter(w => PU.grades.CATEGORY[w.kind] && (w.pack < it.pack || (it.kind !== 'quiz' && w.order < it.order)));
  }

  function reviewList() {
    const out = [];
    for (const it of C.items) {
      if (!PU.grades.CATEGORY[it.kind]) continue;
      const g = PU.grades.item(it.id);
      if (!g || g.score == null || !g.final || g.raw >= 85) continue;
      const lessons = it.pack ? lessonsOfPack(it.pack) : [];
      out.push({text: KIND()[it.kind] + ' · ' + it.title, detail: 'Scored ' + pct(g.raw) + '. Review Pack ' + it.pack + ' lessons, then try again' + (PU.grades.ONE_TRY.has(it.kind) ? ' in the practice bank.' : '.'),
                links: lessons.map(l => '<a class="btn small ghost" href="#item/' + l.id + '">' + l.id + '</a>').join(' ') + (PU.grades.ONE_TRY.has(it.kind) ? '' : ' <a class="btn small" href="#item/' + it.id + '">Redo</a>')});
    }
    return out;
  }
  PU.work.reviewList = reviewList;

  // --------------------------------------------------------- daily review
  // The questions missed on quizzes and exams, and on the last try of each practice exam.
  function missed() {
    const out = [];
    for (const it of C.items) {
      const a = PU.grades.ONE_TRY.has(it.kind) ? attemptsOf(it.id)[0] : it.kind === 'certpractice' ? lastAttempt(it.id) : null;
      for (const p of (a && a.parts) || []) if (p.score != null && p.score < p.max * 0.85 && p.model) out.push({it, p});
    }
    return out;
  }
  // A missed question as it was asked, with the part that was wrong.
  function askedHtml(it, p) {
    const q = (it.quiz || it.exam) && quizQuestions(it).find(x => x.id === p.q);
    if (!q) return '<div style="white-space:pre-wrap">' + esc(p.question || p.label) + '</div>';
    const part = q.parts.find(x => p.label === q.id + ' · ' + x.label);
    return questionHtml(q) + (q.options ? '<ol type="A">' + q.options.map(o => '<li>' + esc(o) + '</li>').join('') + '</ol>' : '') + (part ? (typeof part.code === 'string' ? '<pre><code>' + esc(part.code) + '</code></pre>' : '') + '<p><b>' + esc(part.label) + '</b></p>' : '');
  }
  views.review = view => {
    const s = st();
    s.review = s.review || {box: {}, seen: {}};
    const t = D.today();
    const cards = missed().map(({it, p}) => ({id: it.id + '|' + p.label, front: '<div class="question">' + askedHtml(it, p) + '</div>', back: '<div class="reply">' + PU.md.render(p.model, '') + '</div>', from: KIND()[it.kind] + ' · ' + it.title}));
    for (const it of C.items) {
      const g = PU.grades.item(it.id);
      if (it.kind !== 'quiz' || !g || g.raw >= 85) continue;
      (C.decks[it.pack] || []).forEach((c, i) => cards.push({id: 'deck' + it.pack + '|' + i, front: esc(c[0]), back: esc(c[1]), from: 'Pack ' + it.pack + ' flashcards'}));
    }
    // Leitner boxes: box n comes back after 2^n days.
    const due = cards.filter(c => { const b = s.review.box[c.id] || 0, last = s.review.seen[c.id]; return !last || D.diff(last, t) >= Math.pow(2, b); }).slice(0, 12);
    let i = 0, back = false;
    view.innerHTML = '<div class="deck"><h1>Daily review</h1><p class="muted">Built from the questions you missed and the packs where you scored under 85%. ' + due.length + ' card' + (due.length === 1 ? '' : 's') + ' today.</p><div id="rv"></div></div>';
    const paint = () => {
      const box = $('#rv', view);
      if (i >= due.length) { box.innerHTML = '<div class="card"><b>All done for today.</b> ' + (cards.length ? 'Come back tomorrow.' : 'Nothing to review yet: missed questions show up here after you take quizzes.') + '</div>'; return; }
      const c = due[i];
      box.innerHTML = '<p class="small muted">' + esc(c.from) + ' · card ' + (i + 1) + ' of ' + due.length + '</p><div class="flash" tabindex="0">' + (back ? c.back : c.front) + '</div>' +
        '<div class="row" style="justify-content:center;margin-top:12px">' + (back ? '<button class="btn ghost" data-r="0">I missed it</button><button class="btn" data-r="1">I knew it</button>' : '<button class="btn" data-flip>Show answer</button>') + '</div>';
      $('.flash', box).onclick = () => { back = !back; paint(); };
      const f = $('[data-flip]', box); if (f) f.onclick = () => { back = true; paint(); };
      $$('[data-r]', box).forEach(b => b.onclick = () => {
        s.review.box[c.id] = b.dataset.r === '1' ? (s.review.box[c.id] || 0) + 1 : 0;
        s.review.seen[c.id] = t;
        PU.store.save('review');
        i++; back = false; paint();
      });
    };
    paint();
  };
  PU.work.reviewCount = () => missed().length;

  // ----------------------------------------------------- saving to the folder
  /* a.filed says whether this attempt is in the course folder. Without the folder the
     attempt stays in saved progress, and fileWaiting() writes it once it is connected. */
  async function saveSubmission(it, a) {
    a.filed = false;
    if (PU.folder.status() !== 'connected') return false;
    const base = 'submissions/' + it.folder + '/';
    const newest = lastAttempt(it.id) === a;
    const summary = {item: it.id, title: it.title, kind: it.kind, attempt: a.n, submitted: a.at, due: a.due == null ? PU.schedule.deadline(it.id) : a.due,
                     parts: a.parts, checker: a.checker || undefined};
    try {
      if (a.files) {
        for (const [name, text] of Object.entries(a.files)) {
          if (newest) await PU.folder.write(base + name, text);
          await PU.folder.write(base + 'attempt_' + a.n + '/' + name, text);
        }
      }
      if (a.answers) await PU.folder.write(base + 'answers_attempt_' + a.n + '.md', answersMarkdown(it, a));
      await PU.folder.write(base + 'result_attempt_' + a.n + '.json', JSON.stringify(summary, null, 1));
      await writeNeedsGrading();
      a.filed = true;
      PU.store.save('filed');
      return true;
    } catch (e) { console.warn(e); PU.ui.toast('Could not save into the course folder: ' + e.message, 6000); return false; }
  }

  // Everything saved while the folder was not connected goes into it now. Returns how many things were written.
  PU.work.fileWaiting = async () => {
    const s = st();
    let n = 0;
    for (const [path, text] of Object.entries(s.outbox)) {
      if (PU.folder.status() !== 'connected') return n;
      try { await PU.folder.write(path, text); delete s.outbox[path]; n++; } catch (e) { console.warn(e); }
    }
    for (const id in s.subs) {
      for (const a of s.subs[id].attempts) if (!a.filed && PU.item(id) && PU.folder.status() === 'connected' && await saveSubmission(PU.item(id), a)) n++;
    }
    if (n) PU.store.save('filed');
    return n;
  };
  // The folder was connected while a lesson is open: tell the lesson its exit ticket is saved.
  PU.work.folderChanged = () => {
    const head = $('#lessonHead');
    const it = head && PU.item(head.dataset.id);
    if (!it) return;
    if (exitNotes[it.id]) exitNotes[it.id] = 'Exit ticket saved in your course folder: Course Files for your AI → ' + exitPath(it).split('/').join(' → ') + '.';
    paintLesson(it);
  };

  function answersMarkdown(it, a) {
    let s = '# ' + it.title + '\n\nAttempt ' + a.n + ', submitted ' + a.at + '\n\n';
    for (const p of a.parts) s += '## ' + p.label + '\n\n' + (p.question ? p.question + '\n\n' : '') + '**Answer:**\n\n```\n' + (p.answer || '') + '\n```\n\n';
    return s;
  }

  async function writeNeedsGrading() {
    if (PU.folder.status() !== 'connected') return;
    const list = waitingForAI();
    let s = '# Work waiting for grading\n\nWritten by the dashboard. Follow ../AI_GRADING_GUIDE.md to grade these.\n\n';
    if (!list.length) s += 'Nothing is waiting.\n';
    for (const it of list) {
      const a = lastAttempt(it.id);
      s += '- **' + it.id + '** · ' + it.title + ' · attempt ' + a.n + ' · files in `submissions/' + it.folder + '/` · details in `submissions/' + it.folder + '/result_attempt_' + a.n + '.json`\n';
    }
    await PU.folder.write('grading/NEEDS_GRADING.md', s);
  }

  // ------------------------------------------------------------- grading
  async function gradeWritten(it, a, onStatus) {
    const mode = st().setup.gradeMode;
    const parts = a.parts.filter(p => p.kind === 'written' && p.score == null);
    if (!parts.length) return;
    if (it.kind === 'project' || it.kind === 'capstone') { a.needsAI = mode !== 'self'; return; }
    if (mode !== 'builtin') return;
    const avail = await PU.ai.availability();
    if (avail === 'unavailable') { onStatus && onStatus('The built-in AI is not available on this computer. Choose another grading option in Settings.'); return; }
    let n = 0;
    for (const p of parts) {
      onStatus && onStatus('The built-in AI is grading written answer ' + (++n) + ' of ' + parts.length + '…');
      try {
        const r = await PU.ai.gradeOne({question: p.question, answer: p.answer, model: p.model, rubric: p.rubric, max: p.max},
          pr => onStatus && onStatus('Chrome is downloading its AI model (once): ' + Math.round(pr * 100) + '%'));
        p.score = r.score; p.feedback = r.feedback; p.by = r.by;
      } catch (e) { onStatus && onStatus('The built-in AI stopped: ' + e.message); break; }
    }
    a.gradedBy = 'built-in AI';
  }

  function selfScoreForm(it, a, root, done) {
    const parts = a.parts.filter(p => p.kind === 'written' && p.score == null);
    if (!parts.length) return;
    const box = document.createElement('div');
    box.className = 'card';
    box.innerHTML = '<h2>Score your written answers</h2><p class="muted small">Compare each answer with the model answer and rubric, then pick your points. Be honest: this is how you learn.</p>' +
      parts.map((p, i) => '<div class="q"><b>' + esc(p.label) + '</b>' + (p.question ? '<div class="asked">' + esc(questionText(p)) + '</div>' : '') +
        '<p class="small"><b>Your answer:</b></p><pre class="console" style="min-height:0">' + esc(p.answer || '(blank)') + '</pre>' +
        (p.model ? '<div class="model"><b>Model answer:</b> ' + esc(p.model) + '</div>' : '') + (p.rubric ? '<p class="small muted">' + esc(p.rubric) + '</p>' : '') +
        '<label class="small">Points <select data-i="' + i + '">' + Array.from({length: p.max * 2 + 1}, (_, k) => k / 2).map(v => '<option value="' + v + '">' + v + ' of ' + p.max + '</option>').join('') + '</select></label></div>').join('') +
      '<button class="btn" data-save>Save my scores</button>';
    root.append(box);
    $('[data-save]', box).onclick = () => {
      $$('select[data-i]', box).forEach(s => { const p = parts[+s.dataset.i]; p.score = +s.value; p.by = 'self'; });
      a.gradedBy = 'self';
      PU.store.save('self-score');
      saveSubmission(it, a);
      done();
    };
  }

  // ----------------------------------------------------------- answer keys
  // The statements at the left edge of a Python file. `names` holds what a statement defines or imports.
  function pythonBlocks(code) {
    const blocks = [];
    let decorated = false;
    for (const line of code.split('\n')) {
      const starts = /^[^\s#)\]}]/.test(line) && !decorated;
      if (starts || !blocks.length) blocks.push({code: '', names: []});
      const block = blocks[blocks.length - 1];
      block.code += line + '\n';
      const def = /^(?:async\s+)?(def|class)\s+(\w+)(.*)/.exec(line);
      if (def) Object.assign(block, {isDef: true, names: [def[2]], isTest: def[1] === 'class' && /TestCase/.test(def[3])});
      decorated = /^@/.test(line);
    }
    for (const b of blocks.filter(b => !b.isDef)) {
      const value = /^(\w+)\s*=[^=]/.exec(b.code), imported = /^(from|import)\s[^#]*/.exec(b.code);
      if (value) b.names = [value[1]];
      else if (imported) b.names = imported[0].replace(/^(from.*?\s)?import\s|[()]/g, '').split(',').map(n => (/\bas\s+(\w+)/.exec(n) || /(\w+)/.exec(n) || [])[1]).filter(Boolean);
    }
    return blocks;
  }

  // The student's own code beside a solution, without the instructions. That is the lab parts the solutions
  // cover, or the functions and classes they show with everything of the student's that these use, or the whole file.
  function ownCode(it, files, list) {
    const starter = it.files[it.file] || '';
    let code = (files && files[it.file]) || '';
    if (list[0].parts) {
      const [from, to = from] = list[0].parts;
      code = code.split(/^# ={20,}$/m).filter(part => {
        const n = +(/^\s*# PARTS? (\d+)/.exec(part) || [])[1];
        return n >= from && n <= to;
      }).join('');
    }
    const bare = l => l.trim().replace(/\bTODO:?\s*/, '');
    const instructions = new Set(starter.split('\n').filter(l => /^\s*#/.test(l)).map(bare));
    const clean = text => text.split('\n').filter(l => !instructions.has(bare(l))).join('\n');
    code = clean(code);
    const solutions = list.flatMap(s => pythonBlocks(s.code));
    const shown = new Set(solutions.filter(b => b.isDef).flatMap(b => b.names));
    const isProgram = solutions.some(b => !b.names.length && /^\w/.test(b.code));
    if (shown.size && !isProgram && !list[0].parts) {
      const given = new Set(pythonBlocks(clean(starter)).map(b => b.code.trim()));
      const mine = pythonBlocks(code).filter(b => b.names.length && !given.has(b.code.trim()));
      let next = mine.filter(b => b.isDef && shown.has(b.names[0]));
      const keep = new Set(next);
      while (next.length) {
        const used = new Set(next.flatMap(b => b.code.match(/\w+/g)));
        next = mine.filter(b => !keep.has(b) && !b.isTest && b.names.some(n => used.has(n)));
        next.forEach(b => keep.add(b));
      }
      if (keep.size) code = mine.filter(b => keep.has(b)).map(b => b.isDef ? '\n\n' + b.code + '\n\n' : b.code).join('');
    }
    return code.replace(/\n{3,}/g, '\n\n\n').trim();
  }

  // Code with long lines wrapped. The rest of a wrapped line hangs to the right of where it started.
  // A line never wraps right after its indentation, and a very long word may wrap after ( [ { , or a dot.
  const codeHtml = code => '<pre tabindex="0"><code>' + code.split('\n').map(l => {
    const indent = /^ */.exec(l)[0], pad = indent.length + 4;
    return '<span style="padding-left:' + pad + 'ch;text-indent:-' + pad + 'ch"><span>' + indent + '</span>' +
      esc(l.slice(indent.length)).replace(/\S{20,}/g, w => w.replace(/[([{,.]/g, '$&<wbr>')) + '\n</span>';
  }).join('') + '</code></pre>';

  // Several working solutions, one at a time, beside the student's own code.
  function solutionsHtml(it, k, files) {
    const list = k.solutions || [];
    if (!list.length) return '';
    const mine = codeHtml(ownCode(it, files, list) || '# Nothing written here yet');
    return '<div class="card solutions"><h2>Different ways to solve it</h2>' +
      '<p>Every version below works. Compare each one with yours: what is the same, and what would you borrow?</p>' +
      '<div class="tabs" role="tablist" aria-label="Solutions">' + list.map((s, i) =>
        '<button role="tab" id="way' + i + '" data-way="' + i + '" aria-controls="wayp' + i + '" aria-selected="' + !i + '"' + (i ? '' : ' class="on"') + '>' +
        (s.preview ? 'Preview: ' : (i + 1) + '. ') + esc(s.title) + '</button>').join('') + '</div>' +
      list.map((s, i) => '<div role="tabpanel" class="way" id="wayp' + i + '" aria-labelledby="way' + i + '"' + (i ? ' hidden' : '') + '>' +
        (s.common ? '<p><span class="pill ok">Most common style</span></p>' : '') +
        (s.preview ? '<p><span class="pill info">Preview: you\'ll learn this later, in Lesson ' + (+s.preview.slice(1)) + '</span></p>' : '') +
        '<div class="doc">' + PU.md.render(s.note, '') + '</div>' +
        '<div class="grid2"><div><h3>Your code</h3>' + mine + '</div><div><h3>This solution</h3>' + codeHtml(s.code.trim()) + '</div></div></div>').join('') + '</div>';
  }

  function solutionTabs(root) {
    const tabs = $$('[data-way]', root);
    tabs.forEach(b => b.onclick = () => tabs.forEach(t => {
      t.classList.toggle('on', t === b);
      t.setAttribute('aria-selected', t === b);
      $('#wayp' + t.dataset.way, root).hidden = t !== b;
    }));
  }

  async function keyHtml(it, files) {
    const k = await PU.keys(it.id);
    if (!k) return '';
    let html = solutionsHtml(it, k, files) + '<details class="card"><summary><b>🔑 Answer key</b> <span class="muted small">(unlocked because you submitted)</span></summary><div class="doc" style="border:0;padding:8px 0">' +
      (k.md ? PU.md.render(k.md, 'instructor/keys/x.md') : '');
    // A homework with several solutions does not need its single worked copy as well.
    if (!(k.solutions && it.kind === 'hw')) for (const [name, text] of Object.entries(k.files || {})) html += '<h3>' + esc(name) + '</h3><pre><code>' + esc(text) + '</code></pre>';
    return html + '</div></details>';
  }

  // The question as asked. Written parts end with their own label in brackets, which the page shows separately.
  function questionText(p) {
    const label = '\n(' + String(p.label).replace((p.q || '') + ' · ', '') + ')';
    const text = p.question || '';
    return (text.endsWith(label) ? text.slice(0, -label.length) : text).slice(0, 3000);
  }

  function resultCard(it, a) {
    const p = PU.grades.attemptPercent(a, it.id);
    const g = PU.grades.item(it.id);
    const ext = st().ai[it.id];
    const auto = a.parts.filter(x => x.kind === 'auto'), written = a.parts.filter(x => x.kind === 'written');
    const sum = list => list.reduce((s, x) => s + (x.score || 0), 0), max = list => list.reduce((s, x) => s + x.max, 0);
    let html = '<div class="card"><div class="spread"><h2>Attempt ' + a.n + ' · ' + esc(new Date(a.at).toLocaleString()) + '</h2><span class="score">' + pct(p.pct) + '</span></div>';
    if (auto.length) html += '<p>' + (it.kind === 'certpractice' ? 'Right answers' : 'Automatic checks') + ': <b>' + sum(auto) + ' of ' + max(auto) + '</b></p>';
    if (written.length) {
      const waiting = written.filter(x => x.score == null).length;
      html += '<p>Written answers: <b>' + (waiting ? waiting + ' waiting to be graded' : sum(written) + ' of ' + max(written)) + '</b>' + (a.gradedBy ? ' <span class="muted small">(graded by ' + esc(a.gradedBy) + ')</span>' : '') + '</p>';
    }
    if (ext) html += '<div class="banner ok"><div class="grow"><b>Your AI graded this: ' + ext.score + ' / ' + ext.outOf + '.</b> ' + esc(ext.feedback || '') + '</div></div>';
    if (a.penaltyNote) html += '<p class="small"><span class="pill bad">' + esc(a.penaltyNote) + '</span></p>';
    if (g && g.penalty && g.attempt === a.n) html += '<p class="small"><span class="pill bad">Late: −' + g.penalty + ' points</span></p>';
    const fb = a.parts.filter(x => x.feedback);
    if (fb.length) html += '<details' + (fb.length < 6 ? ' open' : '') + '><summary>Feedback</summary>' + fb.map(x => '<div class="feedback"><b>' + esc(x.label) + ' (' + x.score + '/' + x.max + '):</b> ' + esc(x.feedback) + '</div>').join('') + '</details>';
    if (a.needsAI && !ext) html += '<div class="banner warn"><div class="grow"><b>Stop here: this needs your own AI to grade it.</b> Share the course folder with your AI and ask it to grade your work. It follows the guide in the folder. <a href="#grading">How to do this</a></div></div>';
    return html + '</div>';
  }

  // --------------------------------------------------- homework, labs, projects
  async function workView(view, it, open) {
    const s = st();
    const draft = s.drafts[it.id] = s.drafts[it.id] || {files: JSON.parse(JSON.stringify(it.files))};
    const attempts = attemptsOf(it.id);
    const kindName = it === PAD ? 'Practice' : it.kind === 'fun' ? 'Just for fun' : KIND()[it.kind];
    const isFun = it.kind === 'fun';
    const date = isFun ? '' : PU.dateLine(it.id, true);
    const isProject = it.kind === 'project' || it.kind === 'capstone';
    const main = it.file || Object.keys(it.files).find(n => n.endsWith('.py') && !n.startsWith('test_')) || Object.keys(it.files)[0];
    const hasTests = Object.keys(draft.files).some(n => n.startsWith('test_')) || /unittest/.test(draft.files[main] || '');
    view.innerHTML = '<div class="workhead"><div><span class="tag ' + it.kind + '">' + kindName + '</span> <span class="muted small">' + (it.pack ? 'Pack ' + it.pack + ' · ' : '') + (isFun && it.minutes ? 'About ' + it.minutes + ' min' : '') +
      esc(date) + (it.points ? ' · ' + it.points + ' points' : '') + '</span><h1>' + esc(it.title) + '</h1>' +
      '<p class="muted small" style="margin:0">' + (it.kind === 'lab' ? 'Instructions are in the file. Fill in every TODO and answer space, use Check my lab, then Submit. Unlimited tries: your best score counts.' :
        it.kind === 'hw' ? 'Instructions are at the top of the file. Fill in every TODO, run it, then Submit. Unlimited tries: your best score counts.' :
          it === PAD ? 'Try any code here. It is saved as you type and not graded. Use ＋ file to add files.' :
          isFun ? 'Instructions are at the top of the file. Not graded: change it and run it as often as you like.' :
          'Read the instructions, build it in the files here, then Submit. Your AI grades projects with the rubric.') + '</p></div>' +
      '<div class="row">' + (attempts.length ? '<a class="btn ghost small" href="#results/' + it.id + '">Results and key (' + attempts.length + ')</a>' : '') + '</div></div>' +
      (it.limits ? '<div class="banner info"><div class="grow">' + esc(it.limits) + '</div></div>' : '') +
      hintsBox(it) +
      '<div class="' + (isProject ? 'split' : '') + '">' + (isProject ? '<article class="doc tall" id="brief"></article>' : '') +
      '<div><div id="ed"></div><div class="toolbar">' +
      '<button class="btn" id="run" title="Ctrl+Enter">▶ Run</button>' +
      (hasTests ? '<button class="btn ghost" id="tests">Run tests</button>' : '') +
      (it.kind === 'lab' ? '<button class="btn ghost" id="check">✔ Check my lab</button>' : '') +
      '<button class="btn ghost" id="step">Step through</button>' +
      '<label class="small">Input <input type="text" id="stdin" placeholder="answers for input(), separated by |" title="Each answer for input(), separated by |"></label>' +
      '<label class="small">Arguments <input type="text" id="args" placeholder="--input data.csv" style="min-width:120px"></label>' +
      '<span style="flex:1"></span><button class="btn ghost small" id="reset">Start over</button>' + (isFun ? '' : '<button class="btn warn" id="submit">Submit</button>') + '</div>' +
      '<div class="console" id="out" role="log" aria-live="polite"><span class="muted">Output appears here. Python starts the first time you click Run.</span></div></div></div>';
    if (isProject) showGuide($('#brief', view), it.doc);
    wireHints(view, it);
    const out = $('#out', view);
    const status = t => { out.innerHTML = '<span class="muted">' + esc(t) + '</span>'; };
    const ed = editor($('#ed', view), draft.files, {main: open || main, canAdd: true, starter: Object.keys(it.files), onChange: () => { clearTimeout(draft.t); draft.t = setTimeout(() => { delete draft.t; PU.store.save('draft'); }, 600); }, onRun: () => $('#run', view).click()});
    cleanup.push(() => {
      ed.files();
      clearTimeout(draft.t);
      delete draft.t;
      // Looking at a starter is not work: without edits there is nothing to keep.
      if (st().drafts[it.id] === draft && PU.store.unedited(it, draft.files)) delete st().drafts[it.id];
      PU.store.save('draft');
    });
    const stdin = () => { const v = $('#stdin', view).value; return v ? v.split('|').map(x => x.trim()) : []; };
    const args = () => ($('#args', view).value.match(/"[^"]*"|\S+/g) || []).map(x => x.replace(/^"|"$/g, ''));
    const keepFiles = r => {
      // Files the program created show up as tabs.
      let added = false;
      for (const [n, t] of Object.entries(r.files || {})) if (draft.files[n] == null && !n.includes('/')) { draft.files[n] = t; added = true; }
      else if (!n.endsWith('.py') && draft.files[n] !== t && !n.includes('/')) { draft.files[n] = t; added = true; }
      if (added) ed.reload(draft.files);
    };
    let lastPic = null;
    const cleanupPic = pic => { if (lastPic) lastPic.remove(); lastPic = pic; };
    $('#run', view).onclick = async () => {
      const files = ed.files();
      const file = ed.active().endsWith('.py') ? ed.active() : main;
      // Arguments that start with -m run a module by name, as they do after "python3" on a command line.
      const typed = args(), module = typed[0] === '-m' && typed[1];
      status('Running ' + (module || file) + '…');
      try {
        const r = await PU.python.run({files, main: file, module, args: module ? typed.slice(2) : typed, stdin: stdin(), folder: it.folder}, status);
        out.innerHTML = consoleHtml(r);
        const pic = PU.python.draw(r.drawing);
        if (pic) out.after(pic), cleanupPic(pic);
        keepFiles(r);
      } catch (e) { out.textContent = 'Python could not start: ' + e.message; }
    };
    const tb = $('#tests', view);
    if (tb) tb.onclick = async () => {
      status('Running the unit tests…');
      try {
        const r = await PU.python.run({files: ed.files(), module: 'unittest', args: Object.keys(draft.files).some(n => n.startsWith('test_')) ? ['discover', '-v'] : [main.replace(/\.py$/, ''), '-v'], folder: it.folder}, status);
        const help = explainTests((r.output || []).map(p => p[1]).join(''));
        out.innerHTML = consoleHtml(r) + (help ? '\n<span class="todo">💡 ' + esc(help) + '</span>' : '');
      } catch (e) { out.textContent = 'Python could not start: ' + e.message; }
    };
    const ck = $('#check', view);
    if (ck) ck.onclick = async () => {
      status('Checking your lab…');
      const text = await runChecker(it, ed.files());
      out.innerHTML = checkerHtml(text);
    };
    $('#step', view).onclick = () => {
      const files = ed.files();
      const code = files[ed.active()] != null && ed.active().endsWith('.py') ? files[ed.active()] : files[main];
      stepThrough(code, stdin());
    };
    $('#reset', view).onclick = async () => {
      if (!await PU.ui.ask('Start over?', 'This puts back the original starter files. Your submitted attempts are kept.', 'Start over', true)) return;
      ed.reload(JSON.parse(JSON.stringify(it.files)));
      PU.store.save('draft');
    };
    if (!isFun) $('#submit', view).onclick = async () => {
      if (!await PU.ui.ask('Submit ' + kindName.toLowerCase() + '?', attempts.length ? 'This is attempt ' + (attempts.length + 1) + '. Your best score counts.' : 'You can submit again later. Your best score counts.', 'Submit')) return;
      $('#submit', view).disabled = true;
      await PU.askFolder();
      try { await submitWork(it, ed.files(), status); location.hash = 'results/' + it.id; }
      catch (e) { status('Something went wrong: ' + e.message); $('#submit', view).disabled = false; }
    };
  }

  async function runChecker(it, files) {
    const extra = {};
    for (const [n, t] of Object.entries(files)) if (n !== it.file) extra[n] = t;
    try {
      return await PU.python.checkLab({week: it.pack, labcheck: C.labcheck, checker: it.checker, starter: it.files[it.file], student: files[it.file], extra});
    } catch (e) { return 'The checker could not start: ' + e.message; }
  }

  function checkerHtml(text) {
    return text.split('\n').map(l => {
      const cls = /^\s+[✓+] done/.test(l) ? 'ok' : /^\s+[✗x] fix/.test(l) ? 'err' : /^\s+[○-] to do/.test(l) ? 'todo' : '';
      return '<span class="' + cls + '">' + esc(l) + '</span>';
    }).join('\n');
  }

  function checkerCounts(text) {
    const lines = text.split('\n');
    const rows = lines.filter(l => /^\s+[✓+✗x○-] (done|fix|to do)/.test(l)).map(l => ({ok: /^\s+[✓+] done/.test(l), text: l.replace(/^\s+\S+ (done|fix|to do)\s+/, '').trim()}));
    return rows;
  }

  async function submitWork(it, files, status) {
    const s = st();
    const subs = s.subs[it.id] = s.subs[it.id] || {attempts: []};
    const a = {n: subs.attempts.length + 1, at: D.stamp(), due: PU.schedule.deadline(it.id), files: JSON.parse(JSON.stringify(files)), parts: []};
    try { await checkWork(it, a, files, status); }
    catch (e) {
      // The checks themselves broke (not the student's code). Keep the work and leave it for a grader.
      console.warn(e);
      const k = await PU.keys(it.id);
      a.parts = [{label: 'Your work (the automatic checks could not run)', kind: 'written', max: 10, score: null, question: 'Grade this ' + KIND()[it.kind].toLowerCase() + ' with the rubric.',
                  answer: files[it.file] || '(files in the submission folder)', model: (k && k.md || '').slice(0, 3000), rubric: 'Score out of 10 in proportion to the rubric\'s points.'}];
    }
    subs.attempts.push(a);
    PU.store.save('submit');
    status('Grading…');
    await gradeWritten(it, a, status);
    PU.store.save('graded');
    await saveSubmission(it, a);
    return a;
  }

  // Run every automatic check for a submission and fill in a.parts.
  async function checkWork(it, a, files, status) {
    if (it.kind === 'lab') {
      status('Checking your lab…');
      const text = await runChecker(it, files);
      a.checker = text;
      const spaces = await PU.python.answerSpaces(files[it.file]);
      const k = await PU.keys(it.id);
      const worked = k && k.files[it.file] ? await PU.python.answerSpaces(k.files[it.file]) : [];
      const starter = await PU.python.answerSpaces(it.files[it.file]);
      const model = {};
      worked.forEach(w => { model[w.name] = w.value; });
      // Written answers: prose in the worked copy that the starter leaves blank.
      const written = starter.filter(sp => typeof model[sp.name] === 'string' && model[sp.name].trim().split(/\s+/).length >= 6 && !String(sp.value || '').trim());
      const writtenNames = new Set(written.map(w => w.name));
      for (const row of checkerCounts(text)) {
        const name = row.text.split(/[\s:]/)[0];
        if (writtenNames.has(name)) continue;
        a.parts.push({label: row.text.slice(0, 120), kind: 'auto', max: 1, score: row.ok ? 1 : 0});
      }
      for (const w of written) {
        const mine = spaces.find(sp => sp.name === w.name);
        a.parts.push({label: w.name, kind: 'written', max: 2, score: null, question: w.note || ('Answer space ' + w.name), answer: mine ? String(mine.value == null ? '' : mine.value) : '', model: model[w.name], rubric: k ? (k.md.match(new RegExp('.*' + w.name + '.*', 'g')) || []).join(' ').slice(0, 600) : ''});
      }
      if (!a.parts.length) a.parts.push({label: 'Checker', kind: 'auto', max: 1, score: 0});
    } else if (it.kind === 'hw') {
      const k = await PU.keys(it.id);
      if (k && k.runs) {
        // A small program: run it with set answers and look for the line it must print.
        status('Running your program with test answers…');
        for (const [typed, line] of k.runs) {
          const r = await PU.python.run({files, main: it.file, stdin: typed, folder: it.folder, prompt: false});
          const ok = (r.output || []).map(p => p[1]).join('').split('\n').some(l => l.trimEnd() === line);
          a.parts.push({label: 'Typing ' + typed.join(', ') + ' prints: ' + line + (ok ? '' : r.status === 'error' ? ' (your program stopped with an error)' : ' (your program printed something else)'),
                        kind: 'auto', max: it.points / k.runs.length, score: ok ? it.points / k.runs.length : 0});
        }
        a.report = {};
      } else if (k && k.tests) {
        status('Running the hidden checks from the answer key…');
        const r = await PU.python.checkHomework({file: it.file, student: files[it.file], starter: it.files[it.file], key: k.tests});
        a.report = r;
        if (r.error) a.parts.push({label: r.error.slice(0, 160), kind: 'auto', max: 1, score: 0});
        // Weights: hidden checks 60%, your own tests 20%, explanations and style 20%.
        const n = Math.max(1, r.hidden.length);
        r.hidden.forEach(([name, kind, text]) => a.parts.push({label: 'Check ' + name.split('.').pop() + (kind !== 'pass' ? ': ' + text : ''), kind: 'auto', max: 6 / n, score: kind === 'pass' ? 6 / n : 0}));
        const own = r.own.filter(x => !/test_pending/.test(x[0]));
        const ownPass = own.filter(x => x[1] === 'pass').length;
        a.parts.push({label: 'Your own tests (' + own.length + ' written, ' + ownPass + ' pass)', kind: 'auto', max: 2, score: own.length ? Math.round(20 * Math.min(1, own.length / 3) * ownPass / own.length) / 10 : 0});
        a.parts.push({label: 'Explanations, notes and style', kind: 'written', max: 2, score: null,
          question: 'Grade only the written parts of this homework (comments with review notes, explanations, docstrings, evidence) and code style, using the rubric. Ignore whether the code works; that is checked separately.',
          answer: files[it.file].slice(0, 6000), model: (k.md || '').slice(0, 3000), rubric: (files[it.file].match(/#\s*\/\d+.*(\n#.*)*/) || [''])[0]});
      } else {
        status('Running your program…');
        const r = await PU.python.run({files, main: it.file, folder: it.folder, prompt: false});
        const printed = (r.output || []).map(p => p[1]).join('');
        a.parts.push({label: 'Your program and its output', kind: 'written', max: 10, score: null,
          question: 'Grade this homework with the rubric. Program:\n' + files[it.file].slice(0, 2500) + '\n\nIt printed:\n' + printed.slice(0, 800),
          answer: files[it.file] + '\n\n# Output:\n' + printed, model: (k && k.md || '').slice(0, 2500), rubric: 'Score out of 10 in proportion to the rubric\'s points.'});
      }
    } else {
      // Projects and the capstone: graded with the rubric by the student's own AI (or the student).
      const r = await PU.python.run({files, module: 'unittest', args: ['discover'], folder: it.folder, prompt: false}).catch(() => null);
      if (r) a.testOutput = (r.output || []).map(p => p[1]).join('').slice(-4000);
      a.parts.push({label: 'Project (rubric)', kind: 'written', max: 100, score: null, question: 'Grade the project with its rubric.', answer: '(files in the submission folder)', model: ''});
    }
  }

  // ---------------------------------------------------------- quizzes, exams
  function quizQuestions(it) {
    if (it.quiz) return it.quiz.sections.flatMap(sec => sec.questions.map(q => Object.assign({section: sec.title}, q)));
    // On a midterm, a question with choices also asks for an explanation.
    const choice = q => [{label: 'Your choice', options: q.options}].concat(['certpractice', 'placement'].includes(it.kind) ? [] : {label: 'Your explanation', explain: true});
    return it.exam.questions.map(q => Object.assign({}, q, {parts: q.options ? choice(q) : [{label: 'Your answer', explain: true}]}));
  }
  const selectTwo = q => /select (two|exactly two)/i.test(q.prompt);

  function questionHtml(q) {
    return '<div class="doc" style="border:0;padding:0;background:none">' + PU.md.render(q.prompt || '', '') + '</div>' +
      (q.code ? '<pre><code>' + esc(q.code) + '</code></pre>' : '');
  }

  function checkPart(part, value) {
    const norm = s => String(s).trim().replace(/\s+/g, ' ').replace(/^["'`]|["'`]$/g, '').toLowerCase();
    const tokens = s => new Set((String(s).match(/-?[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*/g) || []).map(t => t.toLowerCase()));
    if (!String(value || '').trim()) return false;
    if (part.check === 'exact') return part.accept.some(a => norm(a) === norm(value) || norm(a) === norm(value).replace(/^'(.*)'$/, '$1'));
    if (part.check === 'set') { const got = tokens(value), want = new Set(part.accept.map(a => a.toLowerCase())); return got.size === want.size && [...want].every(w => got.has(w)); }
    if (part.check === 'tokens') return part.accept.some(a => { const want = [...tokens(a)], got = [...tokens(value)]; return want.length === got.length && want.every((w, i) => w === got[i]); });
    if (part.check === 'patterns') return part.patterns.every(p => new RegExp(p, 'im').test(value));
    return false;
  }

  async function examKey(it) {
    const k = await PU.keys(it.id);
    const map = {};
    if (!k || !k.md) return map;
    const blocks = k.md.split(/\n(?=###? )/);
    for (const b of blocks) { const m = b.match(/^###?\s+([A-Z0-9]+-[A-Z0-9]+-\d+)/); if (m) map[m[1]] = b.replace(/^###?.*\n/, '').trim(); }
    return map;
  }

  function quizView(view, it) {
    const s = st();
    const practice = it.kind === 'certpractice', placement = it.kind === 'placement';
    // A practice exam can be taken again: "Take it again" on its results starts a new draft.
    if (attemptsOf(it.id).length && !(practice && s.drafts[it.id])) { location.replace('#results/' + it.id); return; }
    const blockers = blockedBy(it);
    const qs = quizQuestions(it);
    const draft = s.drafts[it.id] = s.drafts[it.id] || {answers: {}};
    const kindName = KIND()[it.kind];
    const head = '<div class="workhead"><div><span class="tag ' + it.kind + '">' + kindName + '</span> <span class="muted small">' + esc(PU.dateLine(it.id, true)) + '</span><h1>' + esc(it.title) + '</h1></div></div>';
    if (blockers.length) {
      view.innerHTML = head + '<div class="banner warn"><div class="grow"><b>Stop: grading comes first.</b> Before this ' + kindName.toLowerCase() + ', your AI needs to grade: ' +
        blockers.map(b => esc(b.title)).join(', ') + '.</div><a class="btn" href="#grading">Get it graded</a></div>';
      return;
    }
    if (!draft.started) {
      cleanup.push(() => { if (!draft.started && s.drafts[it.id] === draft) delete s.drafts[it.id]; });
      const parts = qs.reduce((n, q) => n + q.parts.length, 0);
      view.innerHTML = head + '<div class="card"><h2>Before you start</h2><ul>' + (practice ? PU.exams.practiceRules(it, qs.length) + '</ul>' : placement ? PU.exams.placementRules(it) + '</ul>' : '<li><b>' + it.minutes + ' minutes</b>, ' + qs.length + ' questions (' + parts + ' answer boxes).' +
        (it.officialMinutes && it.officialMinutes < it.minutes ? ' <span class="muted small">(The course gives new learners ' + (it.minutes - it.officialMinutes) + ' extra minutes on top of the original ' + it.officialMinutes + '.)</span>' : '') + '</li>' +
        '<li>Closed-book: no notes, Python or AI. You have <b>one try</b>.</li><li>Your answers save as you type. If you leave, the timer keeps running.</li>' +
        '<li>When time runs out, your answers are submitted automatically.</li><li>After you submit you see your score and the full answer key.</li></ul>') +
        (it.exam && it.exam.scope ? '<p class="muted small">' + esc(it.exam.scope) + '</p>' : '') +
        '<div class="row"><button class="btn" id="begin">Start the ' + (placement ? 'test' : kindName.toLowerCase()) + ' now</button>' + (attemptsOf(it.id).length ? '<a class="btn ghost" href="#results/' + it.id + '">Back to your results</a>' : '') + '</div></div>';
      $('#begin', view).onclick = async () => { await PU.askFolder(); draft.started = new Date().toISOString(); PU.store.save('quiz-start'); route(); };
      return;
    }
    const endsAt = new Date(draft.started).getTime() + it.minutes * 6e4;
    let html = head + '<div class="timer" id="timer" role="timer"></div><p class="muted small">Answer every box you can. Blank answers score 0.</p>';
    qs.forEach((q, qi) => {
      html += '<div class="q"><h3>' + (qi + 1) + '. ' + esc(q.title || '') + '</h3>' + questionHtml(q);
      q.parts.forEach((p, pi) => {
        const key = q.id + '|' + pi;
        const v = draft.answers[key] || '';
        if (p.options) {
          const type = selectTwo(q) ? 'checkbox' : 'radio';
          html += '<div class="opts" role="' + (type === 'radio' ? 'radiogroup' : 'group') + '" aria-label="Question ' + (qi + 1) + '">' + p.options.map((o, oi) => {
            const letter = 'ABCDEFG'[oi];
            return '<label><input type="' + type + '" name="' + esc(key) + '" data-k="' + esc(key) + '" value="' + letter + '"' + (v.includes(letter) ? ' checked' : '') + '> <b>' + letter + '.</b> ' + esc(o) + '</label>';
          }).join('') + '</div>';
        } else {
          html += '<label class="part"><span>' + esc(p.label) + (p.code === true ? ' (write code)' : '') + '</span>' + (typeof p.code === 'string' ? '<pre><code>' + esc(p.code) + '</code></pre>' : '') +
            '<textarea data-k="' + esc(key) + '" spellcheck="false" rows="' + (p.code === true ? 6 : p.explain ? 3 : 1) + '">' + esc(v) + '</textarea></label>';
        }
      });
      html += '</div>';
    });
    html += '<button class="btn warn" id="finish">Submit my answers</button>';
    view.innerHTML = html;
    const save = () => {
      $$('textarea[data-k]', view).forEach(t => { draft.answers[t.dataset.k] = t.value; });
      const boxes = {};
      $$('input[data-k]', view).forEach(c => { boxes[c.dataset.k] = (boxes[c.dataset.k] || '') + (c.checked ? c.value : ''); });
      Object.assign(draft.answers, boxes);
      PU.store.save('quiz-draft');
    };
    $$('textarea,input', view).forEach(e => e.addEventListener('change', save));
    let busy = false;
    const finish = async auto => {
      if (busy) return;
      busy = true;
      save();
      clearInterval(timer);
      view.innerHTML = head + '<div class="card"><p id="qs">' + (auto ? 'Time is up. Submitting your answers…' : 'Submitting…') + '</p></div>';
      await submitQuiz(it, draft.answers, t => { const e = $('#qs', view); if (e) e.textContent = t; });
      location.hash = 'results/' + it.id;
    };
    const tick = () => {
      const left = endsAt - Date.now();
      const el = $('#timer', view);
      if (!el) return;
      if (left <= 0) { finish(true); return; }
      const mm = Math.floor(left / 6e4), ss = Math.floor(left / 1000) % 60;
      el.textContent = '⏱ ' + mm + ':' + String(ss).padStart(2, '0') + ' left';
      el.classList.toggle('low', left < 5 * 6e4);
    };
    const timer = setInterval(tick, 1000);
    cleanup.push(() => { clearInterval(timer); if (!busy) save(); });
    tick();
    $('#finish', view).onclick = async () => { const blank = qs.filter(q => q.parts.some((p, pi) => !String(draft.answers[q.id + '|' + pi] || '').trim())).length;
      if (await PU.ui.ask('Submit now?', (blank ? '<b>' + PU.plural(blank, 'question') + (blank === 1 ? ' has' : ' have') + ' an empty answer.</b> ' : '') + (practice ? '' : 'You have one try. ') + 'After this you will see ' + (placement ? 'how many answers were right.' : 'the answer key.'), 'Submit')) { await PU.askFolder(); finish(false); } };
  }

  async function submitQuiz(it, answers, status) {
    const s = st();
    const subs = s.subs[it.id] = s.subs[it.id] || {attempts: []};
    if (subs.attempts.length && it.kind !== 'certpractice') return subs.attempts[0];
    const a = {n: subs.attempts.length + 1, at: D.stamp(), due: PU.schedule.deadline(it.id), answers: JSON.parse(JSON.stringify(answers)), parts: []};
    const qs = quizQuestions(it);
    const keyMap = it.exam ? await examKey(it) : {};
    for (const q of qs) {
      const checkable = q.parts.filter(p => p.check || p.options), explain = q.parts.filter(p => p.explain && !p.options);
      // Each question has equal weight. With both kinds, half is the result and half the explanation.
      // An exam question has five points. With choices, two are for the choices and three for the explanation.
      const weight = it.exam ? 5 : 2;
      const autoShare = explain.length ? (q.options ? 2 : checkable.length ? weight / 2 : 0) : weight;
      q.parts.forEach((p, pi) => {
        const ans = answers[q.id + '|' + pi] || '';
        const qtext = (q.prompt || '') + (q.code ? '\n' + q.code : '') + (typeof p.code === 'string' ? '\n' + p.code : '');
        if (p.options) {
          // The key starts with the letters: "**B** · Objective…" or "B and C. Award…".
          const right = (keyMap[q.id] || '').match(/^\**([A-D]{1,2})\*\*|^([A-D])(?: and ([A-D]))?(?=[ .])/);
          const want = right ? right.slice(1).join('') : '', max = explain.length ? autoShare : 1;
          // Each right choice counts, but only without extra letters. One exact answer is all or nothing.
          const hit = ans.split('').filter(l => want.includes(l)).length, clean = hit === ans.length;
          const got = !clean ? 0 : explain.length ? max * hit / want.length : hit === want.length ? max : 0;
          a.parts.push({q: q.id, label: q.id + (explain.length ? ' · ' + p.label : ''), kind: want ? 'auto' : 'written', max, score: want ? got : null,
                        question: qtext + '\n' + p.options.map((o, i) => 'ABCD'[i] + '. ' + o).join('\n'), answer: ans,
                        model: it.kind !== 'placement' && keyMap[q.id] || ''});       // its questions come back in a practice exam
        } else if (p.check) {
          const ok = checkPart(p, ans);
          a.parts.push({q: q.id, label: q.id + ' · ' + p.label, kind: 'auto', max: autoShare / checkable.length, score: ok ? autoShare / checkable.length : 0, question: qtext, answer: ans, model: q.model || p.sample || ''});
        } else {
          a.parts.push({q: q.id, label: q.id + ' · ' + p.label, kind: 'written', max: (weight - autoShare) / explain.length, score: null, question: qtext + '\n(' + p.label + ')', answer: ans,
                        model: q.model || keyMap[q.id] || '', rubric: it.exam ? 'Marking guide: ' + (keyMap[q.id] || '').slice(0, 900) : ''});
        }
      });
    }
    subs.attempts.push(a);
    delete s.drafts[it.id];
    PU.store.save('quiz');
    await gradeWritten(it, a, status);
    PU.store.save('quiz-graded');
    await saveSubmission(it, a);
    return a;
  }

  // -------------------------------------------------------------- results
  views.results = async (view, id) => {
    const it = PU.item(id);
    const list = attemptsOf(id);
    if (!it || !list.length) { location.hash = 'item/' + id; return; }
    if (it.kind === 'placement') { location.replace('#placement'); return; }
    const g = PU.grades.item(id);
    const one = PU.grades.ONE_TRY.has(it.kind);
    const next = PU.schedule.upNext()[0];
    let html = '<div class="workhead"><div><span class="tag ' + it.kind + '">' + KIND()[it.kind] + '</span><h1>' + esc(it.title) + '</h1></div><div class="row">' +
      (one ? '' : it.kind === 'certpractice' ? '<button class="btn ghost" id="again">Take it again</button>' : '<a class="btn ghost" href="#item/' + id + '">Keep working</a>') +
      (next ? '<a class="btn" href="#item/' + next.id + '">' + esc(stepLabel(next)) + '</a>' : '') + '</div></div>';
    html += '<div class="banner ' + (g && g.score != null && g.final ? (g.score >= 85 ? 'ok' : 'warn') : 'info') + '"><div class="grow"><b>' +
      (g && g.score != null ? (g.final ? 'Score: ' : 'Score so far: ') + pct(g.score) : 'Waiting for grading') + '</b>' + (one ? '' : ' · best of ' + list.length + ' attempt' + (list.length > 1 ? 's' : '')) +
      (PU.grades.CATEGORY[it.kind] && g && g.score != null && g.final && g.raw < 85 ? ' · Below 85%: review Pack ' + it.pack + ' and ' + (one ? 'practice in the drills.' : 'try again.') : '') + '</div></div>';
    const latest = list[list.length - 1];
    if (!latest.filed && PU.folder.status() !== 'connected') {
      html += '<div class="banner warn"><div class="grow"><b>Saved in Chrome, not in your course folder yet.</b> Connect the folder and this submission is written into it right away.</div><button class="btn" id="resFolder">' +
        (PU.folder.status() === 'needs-permission' ? 'Reconnect folder' : 'Connect course folder') + '</button></div>';
    }
    html += '<div id="resNow"></div>' + (it.kind === 'certpractice' ? PU.exams.practiceResult(it, latest) : '') + resultCard(it, latest);
    view.innerHTML = html + '<div id="selfBox"></div><div id="detail"></div><div id="key"></div>' + (list.length > 1 ? '<details class="card"><summary>Earlier attempts</summary>' + list.slice(0, -1).reverse().map(a => resultCard(it, a)).join('') + '</details>' : '');
    const again = $('#again', view);
    if (again) again.onclick = () => { st().drafts[id] = {answers: {}}; location.hash = 'item/' + id; };
    const connect = $('#resFolder', view);
    if (connect) connect.onclick = PU.connectFolder;
    const waiting = latest.parts.filter(p => p.kind === 'written' && p.score == null);
    const mode = st().setup.gradeMode;
    if (waiting.length && !latest.needsAI) {
      if (mode === 'self') selfScoreForm(it, latest, $('#selfBox', view), () => route());
      else if (mode === 'builtin') {
        const b = PU.ui.h('<div class="banner info"><div class="grow">' + waiting.length + ' written answer' + (waiting.length > 1 ? 's are' : ' is') + ' not graded yet.</div><button class="btn">Grade with the built-in AI</button><button class="btn ghost">Score myself</button></div>');
        $('#resNow', view).append(b);
        const [aiBtn, selfBtn] = $$('button', b);
        aiBtn.onclick = async () => { aiBtn.disabled = true; await gradeWritten(it, latest, t => { $('.grow', b).textContent = t; }); PU.store.save('graded'); await saveSubmission(it, latest); route(); };
        selfBtn.onclick = () => { b.remove(); selfScoreForm(it, latest, $('#selfBox', view), () => route()); };
      }
    }
    // Detail: answers with model answers, or the checker report.
    let detail = '';
    if (latest.answers) {
      const groups = [];
      for (const p of latest.parts) { const g = groups.find(x => x.q === (p.q || p.label)); g ? g.parts.push(p) : groups.push({q: p.q || p.label, parts: [p]}); }
      const asked = {};
      quizQuestions(it).forEach((q, i) => { asked[q.id] = Object.assign({number: i + 1}, q); });
      const block = g => {
        const q = asked[g.q];
        return '<div class="q"><h3>' + (q ? q.number + '. ' + esc(q.title || '') : esc(g.q)) + '</h3>' +
          (q ? questionHtml(q) + (q.options ? '<ol type="A">' + q.options.map(o => '<li>' + esc(o) + '</li>').join('') + '</ol>' : '') : '<div class="asked">' + esc(questionText(g.parts[0])) + '</div>') +
          g.parts.map((p, i) => '<p class="small" style="margin:8px 0 2px"><b>' + esc(p.label === g.q ? 'Your choice' : p.label.replace(g.q + ' · ', '')) + '</b> <span class="pill ' +
            (p.score == null ? 'info' : p.score >= p.max * 0.99 ? 'ok' : p.score > 0 ? 'warn' : 'bad') + '">' +
            (p.score == null ? 'waiting' : (Math.round(p.score * 100) / 100) + ' / ' + (Math.round(p.max * 100) / 100)) + '</span></p>' +
            (q && q.parts[i] && typeof q.parts[i].code === 'string' ? '<pre><code>' + esc(q.parts[i].code) + '</code></pre>' : '') +
            '<pre class="console" style="min-height:0;margin:0">' + esc(p.answer || '(blank)') + '</pre>' + (p.feedback ? '<div class="feedback">' + esc(p.feedback) + '</div>' : '')).join('') +
          (g.parts[0].model ? '<div class="model"><b>Model answer:</b> ' + PU.md.render(g.parts[0].model, '') + '</div>' : '') + '</div>';
      };
      const right = g => g.parts.every(p => p.score === p.max), mine = groups.filter(g => !right(g));
      detail = it.kind !== 'certpractice' ? '<div class="card"><h2>Your answers and the model answers</h2>' + groups.map(block).join('') + '</div>' :
        '<div class="card"><h2>' + (mine.length > 1 ? 'Go over these ' + mine.length + ' questions' : mine.length ? 'Go over this question' : 'Every answer is right') + '</h2>' + mine.map(block).join('') + '</div>' +
        (mine.length < groups.length ? '<details class="card"><summary><b>Questions you had right (' + (groups.length - mine.length) + ')</b></summary>' + groups.filter(right).map(block).join('') + '</details>' : '');
    } else if (latest.checker) {
      detail = '<details class="card"><summary><b>Checker report</b></summary><div class="console">' + checkerHtml(latest.checker) + '</div></details>';
    } else if (latest.report) {
      detail = '<details class="card"' + (latest.parts.some(p => p.kind === 'auto' && p.score < p.max) ? ' open' : '') + '><summary><b>Check results</b></summary><ul class="items">' + latest.parts.map(p => '<li><span class="check' + (p.score >= p.max ? ' on' : '') + '">' + (p.score >= p.max ? '✓' : '') + '</span><span class="t">' + esc(p.label) + '</span></li>').join('') + '</ul></details>';
    }
    if (latest.testOutput) detail += '<details class="card"><summary><b>Your tests</b></summary><pre class="console">' + esc(latest.testOutput) + '</pre></details>';
    $('#detail', view).innerHTML = detail;
    $('#key', view).innerHTML = await keyHtml(it, latest.files);
    solutionTabs(view);
    docLinks(view);
  };

  // --------------------------------------------- grading page (own AI or catch-up)
  views.grading = view => {
    const list = waitingForAI();
    const mode = st().setup.gradeMode;
    const f = PU.folder.status();
    const ask = 'Please grade my Python University work. Read "Course Files for your AI/AI_GRADING_GUIDE.md" and follow it. ' +
      'The work to grade is listed in "Course Files for your AI/grading/NEEDS_GRADING.md".';
    view.innerHTML = '<h1>Grading</h1>' + (list.length ? '<div class="card"><h2>Waiting to be graded</h2><ul class="items">' + list.map(it => PU.itemRow(it)).join('') + '</ul></div>' :
      '<div class="banner ok"><div class="grow">Nothing is waiting. Everything you submitted is graded.</div></div>') +
      '<div class="card"><h2>Grade with your own AI</h2><ol class="steps">' +
      '<li>' + (f === 'connected' ? 'Your submissions are saved in the course folder.' : '<b>Connect the course folder first</b> (top right), then submit again, so your work is saved as files your AI can read.') + '</li>' +
      '<li>Open your AI (Claude, ChatGPT, Gemini…) and share the <b>whole course folder</b> with it: add it as a project folder, or upload it.</li>' +
      '<li>Send this message: <div class="row" style="margin-top:6px"><textarea readonly rows="3" id="askText">' + esc(ask) + '</textarea><button class="btn small" id="copyAsk">Copy</button></div></li>' +
      '<li>If your AI can edit files, it writes your grades straight into the folder: reopen this dashboard to see them. Otherwise it replies with a block starting <code>' + PU.ai.BEGIN + '</code>: paste it below.</li></ol>' +
      '<textarea id="paste" rows="6" placeholder="Paste the whole grades block from your AI here"></textarea><div class="row" style="margin-top:8px"><button class="btn" id="import">Save these grades</button><button class="btn ghost" id="reload">Check the folder for new grades</button></div></div>' +
      (mode === 'builtin' && list.length ? '<p class="muted small">Projects and the capstone always go to your own AI. Other items can be graded by the built-in AI from their results page.</p>' : '');
    $('#copyAsk', view).onclick = () => { navigator.clipboard.writeText(ask).then(() => PU.ui.toast('Copied. Paste it into your AI.')); };
    $('#import', view).onclick = async () => {
      try {
        const ids = await PU.ai.importGrades($('#paste', view).value);
        PU.ui.toast('Saved grades for ' + ids.length + ' item' + (ids.length > 1 ? 's' : '') + '.');
        await writeNeedsGrading();
        route();
      } catch (e) { PU.ui.toast(e.message, 6000); }
    };
    $('#reload', view).onclick = async () => {
      const n = await PU.ai.loadGradesFile();
      PU.ui.toast(n ? 'Loaded ' + n + ' new grade' + (n > 1 ? 's' : '') + '.' : 'No new grades in the folder yet.');
      if (n) { await writeNeedsGrading(); route(); }
    };
  };

  // ----------------------------------------------------------------- item
  views.item = (view, id) => {
    const fun = funProject(id), it = fun || PU.item(id);
    if (!it) { view.innerHTML = '<p>That item is not in the course.</p>'; return; }
    if (!isOpen(id)) return lockedView(view, it);
    if (fun) return workView(view, fun);
    if (it.kind === 'class') return lessonView(view, it);
    if (it.kind === 'workshop') return PU.exams.workshop(view, it);
    if (it.kind === 'certprep') return PU.exams.reviewSession(view, it);
    if (it.kind === 'certexam') return PU.exams.realExam(view, it);
    if (it.quiz || it.exam) return quizView(view, it);
    return workView(view, it);
  };

  function route() { PU.route(); }
  // Shared with exams.js. `keep` and `kept` hold the student's text for a lesson or workshop.
  Object.assign(PU.work, {pct, stepLabel, showGuide, openPad, keep: keepExit, kept: exitText});
  PU.work.submitWork = submitWork;
  PU.work.submitQuiz = submitQuiz;
  PU.work.checkPart = checkPart;
})();
