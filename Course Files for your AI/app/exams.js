'use strict';
/* Workshops, practice banks and the steps around the four Python exams: the review session,
   the results of a practice exam, the step for the real exam, and weeks off. Also the
   placement test, which finds where in the course a student can start. The practice exams
   and the placement test themselves run on the quiz screen in work.js. */
(function () {
  const PU = window.PU;
  const C = window.PU_COURSE;
  const D = PU.dates;
  const S = PU.schedule;
  const esc = PU.md.esc;
  const {$, $$} = PU.ui;
  const W = PU.work;
  const st = () => PU.store.get();
  const EXAMS = C.exams;
  const TARGET = 90;        // the course's own target: this score on three different forms
  const day = (s, opts) => D.fmt(s, opts || {weekday: 'long', month: 'long', day: 'numeric'});
  const pct = W.pct;

  function head(it, right) {
    const date = PU.dateLine(it.id, true);
    return '<div class="workhead"><div><span class="tag ' + it.kind + '">' + PU.KIND[it.kind] + '</span> <span class="muted small">Stage ' + it.stage +
      (date ? ' · ' + esc(date) : '') + ' · about ' + PU.duration(it.minutes) + '</span><h1>' + esc(it.title) + '</h1></div><div class="row">' + (right || '') + '</div></div>';
  }
  const nextButton = () => { const next = S.upNext()[0]; return next ? '<a class="btn" href="#item/' + next.id + '">' + esc(W.stepLabel(next)) + '</a>' : ''; };
  const guideRow = (title, sub, href, label) => '<li><span class="t"><b>' + esc(title) + '</b>' + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</span><a class="btn small ghost" href="' + esc(href) + '"' +
    (href.startsWith('#') ? '' : ' target="_blank" rel="noopener"') + '>' + (label || 'Read') + '</a></li>';

  function markDone(it) {
    if (!st().done[it.id]) st().done[it.id] = D.stamp();
    PU.store.save('step');
  }
  // The buttons at the end of a workshop or review session.
  function endButtons(it, label) {
    return st().done[it.id] ? nextButton() + (S.canUndo(it.id) ? '<button class="btn ghost" data-undo>Mark as not finished</button>' : '') : '<button class="btn" data-finish>' + label + '</button>';
  }
  function wireUndo(root, it, paint) {
    const undo = $('[data-undo]', root);
    if (undo) undo.onclick = () => { delete st().done[it.id]; PU.store.save('step'); paint(); };
  }

  // ------------------------------------------------------------ workshops
  /* The guide, a place for the student's answers and, once the workshop is finished, the
     answer notes. */
  async function workshop(view, it) {
    view.innerHTML = head(it) + '<article class="doc" id="guide"></article><div class="card" id="finish" style="margin-top:16px"></div><div id="notes"></div>';
    W.showGuide($('#guide', view), it.doc);
    const title = $('#guide h1', view);
    if (title) title.remove();      // it is above the guide already
    const box = $('#finish', view);
    let saved = '';
    const paint = async () => {
      const done = !!st().done[it.id];
      box.innerHTML = '<h2>' + (done ? 'Workshop finished ✓' : 'Finish the workshop') + '</h2>' +
        '<label class="field"><span>Your answers</span><textarea id="answers" rows="7" placeholder="Write your predictions, results and reasons here. They save as you type."></textarea></label>' +
        '<div class="row">' + endButtons(it, 'Finish workshop') + '<button class="btn ghost" data-pad>Open the practice pad</button></div>' +
        '<p class="muted small" style="margin:10px 0 0">' + (done ? esc(saved) : 'When you finish, you see the answer notes and the next step opens.') + '</p>';
      const answers = $('#answers', box);
      answers.value = W.kept(it);
      answers.oninput = () => W.keep(it, answers.value);
      $('[data-pad]', box).onclick = () => W.openPad();
      const finish = $('[data-finish]', box);
      if (finish) finish.onclick = async () => {
        markDone(it);
        if (W.kept(it).trim()) saved = 'Your answers: ' + (await PU.saveFile('submissions/workshops/' + it.id.toLowerCase().replace('-', '_') + '.txt', W.kept(it))).text;
        else await PU.askFolder();
        if (view.contains(box)) await paint();
      };
      wireUndo(box, it, paint);
      const key = done ? await PU.keys(it.id) : null;
      $('#notes', view).innerHTML = key ? '<div class="doc"><h2>Answer notes</h2><p class="muted small">Other correct answers are fine. Compare your reasons, not only the results.</p>' + PU.md.render(key.md, 'instructor/keys/x.md') + '</div>' : '';
    };
    await paint();
  }

  // -------------------------------------------------------- practice banks
  const reviewLabel = id => { const it = PU.item(id); return it.kind === 'class' ? it.id : 'Workshop ' + it.number; };
  function exercise(bank, e) {
    const seen = st().bank[e.id];
    return '<div class="q exercise" id="' + e.id + '" data-id="' + e.id + '"><div class="spread"><h3>' + esc(e.title) + '</h3><span class="muted small">' + esc(bank.sections[e.section]) + ' · ' + e.id +
      '</span></div>' + PU.md.render(e.text, '') + '<div class="answer" hidden></div><div class="row"><button class="btn small ghost" data-show>Show the answer</button>' +
      '<a class="small" href="#item/' + e.item + '">Review ' + esc(reviewLabel(e.item)) + '</a><span class="grow"></span><span class="mark">' + mark(seen) + '</span></div></div>';
  }
  const mark = seen => (seen == null ? '' : seen ? '<span class="pill ok">I knew it ✓</span>' : '<span class="pill warn">Missed</span>');
  function wireExercises(root, stage, onMark) {
    $$('.exercise', root).forEach(box => {
      const id = box.dataset.id, show = $('[data-show]', box);
      show.onclick = async () => {
        const key = await PU.keys('BANK-' + stage), answer = $('.answer', box);
        answer.innerHTML = '<div class="model">' + PU.md.render(key.answers[id], '') + '</div>';
        answer.hidden = false;
        show.outerHTML = '<button class="btn small" data-mark="1">I knew it</button><button class="btn small ghost" data-mark="0">I missed it</button>';
        $$('[data-mark]', box).forEach(b => b.onclick = () => {
          st().bank[id] = +b.dataset.mark;
          PU.store.save('bank');
          $('.mark', box).innerHTML = mark(st().bank[id]);
          if (onMark) onMark();
        });
        $('[data-mark]', box).focus();
      };
    });
  }
  const bankCount = stage => {
    const list = C.banks[stage].exercises, done = list.filter(e => st().bank[e.id] != null).length;
    return done ? done + ' of ' + list.length + ' tried' : list.length + ' short exercises with answers';
  };

  function bank(view, arg) {
    const [n, target] = arg.split('/'), stage = C.banks[n] ? +n : 1, all = C.banks[stage];
    const exam = Object.values(EXAMS).find(e => e.stage === stage);
    let section = target ? (all.exercises.find(e => e.id.startsWith(target)) || {section: 0}).section : 0, which = 'all';
    view.innerHTML = '<div class="workhead"><div><a href="#practice">← Practice</a><h1>Stage ' + stage + ' practice bank</h1><p class="muted" style="margin:0">Short exercises on every ' + (exam ? exam.code + ' exam topic' : 'part of Stage ' + stage) +
      '. Not graded. Answer in your head, on paper or in the practice pad, then compare.</p></div><button class="btn ghost" id="pad">Open the practice pad</button></div>' +
      '<div class="row" style="margin-bottom:12px"><label>Topic <select id="section">' + all.sections.map((name, i) => '<option value="' + i + '"' + (i === section ? ' selected' : '') + '>' + esc(name) + '</option>').join('') + '</select></label>' +
      '<label>Show <select id="which"><option value="all">all exercises</option><option value="new">not tried yet</option><option value="missed">missed</option></select></label><span class="muted small" id="count" role="status"></span></div><div id="list"></div>';
    const paint = () => {
      const list = all.exercises.filter(e => e.section === section && (which === 'all' || (which === 'new' ? st().bank[e.id] == null : st().bank[e.id] === 0)));
      $('#list', view).innerHTML = list.map(e => exercise(all, e)).join('') || '<div class="card">Nothing here. Choose another topic, or show all exercises.</div>';
      const count = () => { $('#count', view).textContent = 'Stage ' + stage + ': ' + bankCount(stage); };
      count();
      wireExercises($('#list', view), stage, count);
    };
    $('#section', view).onchange = e => { section = +e.target.value; paint(); };
    $('#which', view).onchange = e => { which = e.target.value; paint(); };
    $('#pad', view).onclick = () => W.openPad();
    paint();
    const first = target && $('[data-id^="' + CSS.escape(target) + '"]', view);
    if (first) first.scrollIntoView();
  }

  /* Ten exercises from all topics of the exam: first the ones the student missed, then new
     ones, then old ones. The two exercises on one idea (a and b) come at different times. */
  function tenMixed(stage) {
    const {sections, exercises} = C.banks[stage];
    const order = e => { const seen = st().bank[e.id]; return (seen === 0 ? 0 : seen == null ? 1 : 2) + (e.id.endsWith('b') ? .5 : 0); };
    const topics = sections.map((_, i) => exercises.filter(e => e.section === i).sort((a, b) => order(a) - order(b)));
    const list = [];
    for (let round = 0; list.length < 10; round++) topics.forEach(t => { if (t[round] && list.length < 10) list.push(t[round]); });
    return list;
  }

  // -------------------------------------------------------- review session
  const inPacks = (it, exam) => it.pack >= exam.packs[0] && it.pack <= exam.packs[1];

  function reviewSession(view, it) {
    const exam = EXAMS[it.cert];
    const weak = C.items.filter(x => PU.grades.CATEGORY[x.kind] && inPacks(x, exam)).map(x => ({x, g: PU.grades.item(x.id)})).filter(({g}) => g && g.score != null && g.final && g.raw < 85);
    const lessons = pack => C.items.filter(x => x.kind === 'class' && x.pack === pack).map(l => '<a class="btn small ghost" href="#item/' + l.id + '">' + l.id + '</a>').join(' ');
    view.innerHTML = head(it) + '<p>You have finished the lessons and workshops for the ' + it.cert + ' exam. Work through these four steps today. The timed practice exam comes next.</p>' +
      '<div class="card"><h2>1 · Fix your weak spots</h2>' + (weak.length ? '<p class="muted small">You scored below 85% here. Read the lessons again, then compare your answers with the key.</p><ul class="items">' +
        weak.map(({x, g}) => '<li><span class="t"><b>' + esc(PU.KIND[x.kind] + ' · ' + x.title) + '</b><small>Scored ' + pct(g.raw) + '</small></span>' + lessons(x.pack) + ' <a class="btn small ghost" href="#results/' + x.id + '">Answer key</a></li>').join('') + '</ul>' :
        '<p style="margin:0">You have no scores below 85% in this part of the course. Go straight to the exercises.</p>') + '</div>' +
      '<div class="card"><h2>2 · Try ten mixed exercises</h2><p class="muted small">They cover every part of the exam. Answer before you look. The ones you miss come back first.</p><div id="ten"></div>' +
      '<div class="row"><button class="btn ghost" id="more">Ten more</button><a href="#practice/bank-' + it.stage + '">All ' + C.banks[it.stage].exercises.length + ' exercises</a></div></div>' +
      '<div class="card"><h2>3 · Go through the flashcards</h2><p class="muted small">Say each answer out loud before you flip the card.</p><div class="row">' +
      Object.keys(C.decks).filter(n => inPacks({pack: +n}, exam)).map(n => '<a class="btn small ghost" href="#practice/cards-' + n + '">Pack ' + n + '</a>').join('') + '</div></div>' +
      '<div class="card"><h2>4 · Know how the exam works</h2><ul class="items">' + C.guides.filter(g => g.stage === it.stage).map(g => guideRow(g.title, '', '#doc/' + encodeURI(g.doc))).join('') +
      guideRow('Official ' + it.cert + ' page', exam.url.replace('https://', ''), exam.url, 'Open') + '</ul></div><div class="card" id="finish"></div>';
    const draw = () => { $('#ten', view).innerHTML = tenMixed(it.stage).map(e => exercise(C.banks[it.stage], e)).join(''); wireExercises($('#ten', view), it.stage); };
    $('#more', view).onclick = () => { draw(); $('#ten', view).scrollIntoView(); };
    draw();
    const paint = () => {
      const box = $('#finish', view), done = !!st().done[it.id];
      box.innerHTML = '<h2>' + (done ? 'Review finished ✓' : 'Finish the review') + '</h2><p class="muted small">Next is ' + it.cert + ' practice exam A: ' + exam.questions + ' questions in ' + exam.minutes + ' minutes, like the real one.</p><div class="row">' + endButtons(it, 'Finish review') + '</div>';
      const finish = $('[data-finish]', box);
      if (finish) finish.onclick = () => { markDone(it); paint(); };
      wireUndo(box, it, paint);
    };
    paint();
  }

  // -------------------------------------------------------- practice exams
  const forms = cert => ['A', 'B', 'C'].map(f => PU.item(cert + '-' + f));
  const score = it => { const g = PU.grades.item(it.id); return g && g.score != null ? g.score : null; };
  const level = (x, exam) => (x >= TARGET ? 'ok' : x >= exam.passing ? 'warn' : 'bad');

  // What the practice scores say about the real exam.
  function ready(cert) {
    const exam = EXAMS[cert], scores = forms(cert).map(score), taken = scores.filter(x => x != null), high = taken.filter(x => x >= TARGET).length;
    const best = Math.max(...taken), target = 'The target is ' + TARGET + '% on three different forms.', unseen = taken.length < 3 ? 'then take a form you have not seen.' : 'then take the forms again.';
    if (!taken.length) return {cls: 'info', title: 'Take the practice exam first.', text: 'It shows whether you are ready.'};
    if (high === 3) return {cls: 'ok', title: 'You are ready for ' + cert + '.', text: 'You scored ' + TARGET + '% or more on all three practice exams. Book the real one while it is fresh.'};
    if (high) return {cls: 'ok', title: 'Almost ready.', text: 'You reached ' + TARGET + '% on ' + high + ' of 3 forms. ' + target};
    if (best >= exam.passing) return {cls: 'info', title: 'Close.', text: 'Your best practice score is ' + pct(best) + '. That is over the exam\'s pass mark of ' + exam.passing + '%, but leaves little room. ' + target + ' Review the sections you missed, ' + unseen};
    return {cls: 'warn', title: 'Not ready yet.', text: 'Your best practice score is ' + pct(best) + ' and the exam needs ' + exam.passing + '%. Go back over the review session and the sections you missed, ' + unseen};
  }
  const formRow = it => { const x = score(it); return '<tr><td>Form ' + it.form + '</td><td>' + (x == null ? '—' : '<span class="pill ' + level(x, EXAMS[it.cert]) + '">' + pct(x) + '</span>') + '</td><td>' +
    (S.isOpen(it.id) ? '<a class="btn small ghost" href="#item/' + it.id + '">' + (x == null ? 'Start' : 'Results') + '</a>' : '🔒 Opens after Form A') + '</td></tr>'; };

  // Under the score of a practice exam: what it means, and how each section went.
  function practiceResult(it, a) {
    if (!it.form) return '<div class="banner info"><div class="grow">This is the course\'s own exam. It is not a certification and does not change your course grade.</div></div>';
    const exam = EXAMS[it.cert], r = ready(it.cert);
    const rows = exam.sections.map(s => {
      const parts = a.parts.slice(s.first - 1, s.last), right = parts.filter(p => p.score === p.max).length, x = 100 * right / parts.length;
      return '<tr><td>' + esc(s.name) + '<br><span class="muted small">Questions ' + s.first + '–' + s.last + (s.weight ? ' · ' + s.weight + ' of the real exam' : '') + '</span></td><td><span class="pill ' + level(x, exam) + '">' + right + ' of ' + parts.length + '</span></td><td>' +
        s.review.map(l => '<a href="#' + PU.screenFor(l.path) + '">' + esc(l.text) + '</a>').join(', ') + '</td></tr>';
    }).join('');
    const unseen = forms(it.cert).filter(f => score(f) == null && S.isOpen(f.id));
    return '<div class="banner ' + r.cls + '"><div class="grow"><b>' + esc(r.title) + '</b> ' + esc(r.text) + '</div>' + unseen.map(f => '<a class="btn small ghost" href="#item/' + f.id + '">Take Form ' + f.form + '</a>').join('') + '</div>' +
      '<div class="card"><h2>Score by section</h2><table><thead><tr><th>Section</th><th>Right</th><th>Review</th></tr></thead><tbody>' + rows + '</tbody></table><p class="muted small" style="margin:10px 0 0">Practice exams do not count toward your course grade. Questions you missed also come back in your <a href="#review">Daily review</a>.</p></div>';
  }

  // Before a practice exam starts.
  function practiceRules(it, count) {
    const exam = EXAMS[it.cert];
    return (it.form ? '<li><b>' + count + ' questions in ' + it.minutes + ' minutes</b>, like the real ' + it.cert + ' exam.</li><li>One point for each exact answer. When a question says <b>Select TWO</b>, choose exactly two.</li>' +
        '<li>Unless a question says something else, assume Python 3.12 and a fresh start.</li>' :
        '<li><b>' + count + ' cases in ' + it.minutes + ' minutes.</b> Each is worth five points. Explain your decisions and write code as text.</li><li>Take it instead of ' + it.cert + ' if you cannot book the real exam. It is not a certification.</li>') +
      '<li>Close your notes, other tabs, AI tools and Python.</li><li>Your answers save as you go. If you leave, the timer keeps running. When time runs out, your answers are submitted for you.</li>' +
      '<li>It does not count toward your course grade. ' + (it.form ? 'Aim for ' + TARGET + '%. The real exam needs ' + exam.passing + '%. ' : '') + 'You can take it again, but only questions you have not seen show whether you are ready.</li>';
  }

  // -------------------------------------------------------- the real exam
  const STATUS = {booked: ['Booked', 'info'], passed: ['Passed 🎉', 'ok'], retake: ['Not passed yet', 'warn'], later: ['Not now', 'info']};
  const statusOf = cert => STATUS[(st().certs[cert] || {}).status];
  const breakName = cert => 'Week off after ' + cert;

  function realExam(view, it) {
    const exam = EXAMS[it.cert], s = st(), t = D.today(), saved = s.certs[it.cert] || {}, done = !!s.done[it.id];
    const r = saved.status === 'passed' ? {cls: 'ok', title: 'You passed ' + it.cert + '. 🎉', text: 'Congratulations!'} : ready(it.cert);
    const off = s.setup.breaks.find(b => b.name === breakName(it.cert)), begun = off && off.from <= t;
    const rest = begun ? '' : off || (!done && s.setup.examBreak === 'always') ? 'yes' : 'no';
    const choice = (name, value, on, title, text) => '<label class="choice' + (on ? ' on' : '') + '"><input type="radio" name="' + name + '" value="' + value + '"' + (on ? ' checked' : '') + '><b>' + title + '</b><br><span class="muted small">' + text + '</span></label>';
    view.innerHTML = head(it) +
      '<div class="banner ' + r.cls + '"><div class="grow"><b>' + esc(r.title) + '</b> ' + esc(r.text) + '</div></div>' +
      '<div class="grid2"><div class="card"><h2>Take the real exam</h2><p><b>' + esc(exam.name) + '</b> (' + esc(exam.exam) + '): ' + exam.questions + ' questions in ' + exam.minutes + ' minutes. You pass with ' + exam.passing + '%.</p><ol class="steps">' +
      '<li>Open the <a href="' + esc(exam.url) + '" target="_blank" rel="noopener">official ' + it.cert + ' page</a> and check that the exam is still <b>' + esc(exam.exam) + '</b>.</li>' +
      '<li>Buy a voucher there. Some vouchers include a second try.</li>' +
      '<li>Choose a time and a quiet room. You take the exam online, watched through your webcam. You also need a microphone and a photo ID. The <a href="https://pythoninstitute.org/exam-policies" target="_blank" rel="noopener">exam policies</a> have all the rules.</li>' +
      '<li>The day before, look through your <a href="#item/' + it.cert + '-REVIEW">review session</a> again. Learn nothing new.</li></ol>' + (exam.note ? '<p class="small">' + esc(exam.note) + (it.cert === 'PCPP2' ? ' <a href="#item/S4-F1">Open it</a>' : '') + '</p>' : '') +
      '<p class="muted small" style="margin:0">The exam is optional and costs extra. You pay the Python Institute, not this course. It does not change your course grade.</p></div>' +
      '<div class="card"><h2>Your practice exams</h2><table><tbody>' + forms(it.cert).map(formRow).join('') + '</tbody></table><p class="muted small" style="margin:10px 0 0">The course\'s target is ' + TARGET + '% on three different forms.</p></div></div>' +
      '<div class="card" id="next"><h2>What happens next?</h2><div role="radiogroup" aria-label="What happens next">' +
      choice('status', 'booked', saved.status === 'booked', 'I have a date for the exam', 'The dashboard reminds you before the exam and asks how it went.') +
      '<label class="field" id="dateField" style="margin-left:30px"><span>Exam date</span><input type="date" id="examDate" min="' + t + '" value="' + esc(saved.status === 'booked' ? saved.date || '' : '') + '"></label>' +
      choice('status', 'passed', saved.status === 'passed', 'I passed', 'Congratulations! It shows on your grades page.') +
      choice('status', 'retake', saved.status === 'retake', 'I took it and did not pass yet', 'You can try again after ' + exam.wait + ' days. Your practice exams and the review session stay open.') +
      choice('status', 'later', saved.status === 'later', 'Later, or not at all', 'The course goes on. Come back to this page whenever you like.') + '</div>' +
      (begun ? '<p>Your week off: ' + esc(D.fmt(off.from)) + ' to ' + esc(D.fmt(off.to)) + '.</p>' : '<h2 style="margin-top:18px">Take a week off?</h2><div role="radiogroup" aria-label="Take a week off">' +
        choice('rest', 'no', rest === 'no', 'Keep going', 'The next lesson follows right away.') + choice('rest', 'yes', rest === 'yes', 'Take a week off', '<span id="restDates"></span>') + '</div>') +
      '<button class="btn" id="save">' + (done ? 'Save' : 'Save and continue the course') + '</button></div>';
    const picked = name => ($('input[name=' + name + ']:checked', view) || {}).value || '';
    const date = () => (picked('status') === 'booked' ? $('#examDate', view).value : '');
    const from = () => D.addDays(date() > t ? date() : t, 1);
    const paint = () => {
      $$('label.choice', view).forEach(l => l.classList.toggle('on', $('input', l).checked));
      $('#dateField', view).hidden = picked('status') !== 'booked';
      if ($('#restDates', view)) $('#restDates', view).textContent = 'No lessons and nothing due from ' + day(from()) + ' to ' + day(D.addDays(from(), 6)) + '. Everything after that moves back.';
    };
    $$('#next input', view).forEach(i => i.addEventListener('change', paint));
    paint();
    $('#save', view).onclick = () => {
      const status = picked('status');
      if (!status) { PU.ui.toast('Choose what happens next first.'); $('input[name=status]', view).focus(); return; }
      if (status === 'booked' && !(date() >= t)) { PU.ui.toast('Enter the date of your exam.'); $('#examDate', view).focus(); return; }
      const start = from();
      s.certs[it.cert] = {status, date: date(), at: D.stamp()};
      markDone(it);
      if (!begun && (picked('rest') === 'yes' || off)) S.weekOff(breakName(it.cert), picked('rest') === 'yes' ? start : '');
      PU.ui.toast(status === 'passed' ? 'Congratulations on passing ' + it.cert + '! 🎉' : 'Saved.', 4500);
      location.hash = 'today';
    };
  }

  // ------------------------------------------------------ where to start
  // A student can start at the beginning, or with the packs that follow one of the exams.
  const PLACES = [{pack: 1}].concat(Object.values(EXAMS).map(e => ({pack: e.packs[1] + 1, exam: e.code})));
  const LEVELS = C.items.filter(it => it.kind === 'placement');
  const firstLesson = pack => C.items.find(it => it.kind === 'class' && it.n > 0 && it.pack === pack);
  const placeOptions = (chosen, places) => (places || PLACES).map(p => '<option value="' + p.pack + '"' + (p.pack === chosen ? ' selected' : '') + '>' +
    (p.exam ? 'I know ' + p.exam + ': start with Pack ' + p.pack : 'Start with Pack 1') + ', ' + esc(firstLesson(p.pack).id + ' · ' + firstLesson(p.pack).title) + '</option>').join('');
  const laterOptions = chosen => placeOptions(chosen, PLACES.slice(1));
  const skipped = pack => 'Packs 1 to ' + (pack - 1) + ' are skipped';

  const missedOn = it => ((st().subs[it.id] || {attempts: [{parts: []}]}).attempts[0].parts).filter(p => p.score !== p.max);
  const rightOn = it => (st().subs[it.id] ? it.exam.questions.length - missedOn(it).length : null);
  // The next level to try. None after a level that was too hard, or after the last one.
  function nextLevel() {
    const last = LEVELS.filter(it => rightOn(it) != null).pop();
    return !last ? LEVELS[0] : rightOn(last) >= last.passing ? LEVELS[LEVELS.indexOf(last) + 1] : undefined;
  }
  // The place after the highest level with enough right answers.
  function suggested() {
    const passed = LEVELS.filter(it => rightOn(it) >= it.passing).pop();
    return passed ? PLACES[passed.stage].pack : 1;
  }

  function placement(view) {
    const s = st().setup, next = nextLevel(), any = rightOn(LEVELS[0]) != null, {passing, minutes, exam} = LEVELS[0], pack = any ? suggested() : s.startPack || 1;
    const topics = it => {
      const e = Object.values(EXAMS)[it.stage - 1], wrong = missedOn(it).map(p => +p.q.split('-').pop());
      return e.sections.map(x => [x.name, wrong.filter(n => n >= x.first && n <= x.last).length]).filter(([, n]) => n).map(([name, n]) => esc(name) + ' (' + n + ')').join(', ');
    };
    const row = it => {
      const e = Object.values(EXAMS)[it.stage - 1], right = rightOn(it);
      return '<tr><td><b>Level ' + it.stage + ' · ' + e.code + '</b><br><span class="muted small">Packs ' + e.packs.join('–') + ': ' + esc(C.packs.slice(e.packs[0] - 1, e.packs[1]).join(', ')) + '</span>' +
        (right != null && topics(it) ? '<br><span class="small">Missed: ' + topics(it) + '</span>' : '') + '</td><td>' +
        (right == null ? '—' : '<span style="white-space:nowrap" class="pill ' + (right >= passing ? 'ok' : 'warn') + '">' + right + ' of ' + exam.questions.length + '</span>') + '</td></tr>';
    };
    view.innerHTML = '<h1>Find your starting point</h1><p class="muted">A short test for each level: ' + exam.questions.length + ' multiple-choice questions and up to ' + minutes + ' minutes. With ' + passing +
      ' or more right you can try the next level. Stop whenever you like.</p>' +
      '<div class="card"><table><thead><tr><th>Level</th><th>Right</th></tr></thead><tbody>' + LEVELS.map(row).join('') + '</tbody></table>' +
      (next ? '<p style="margin:16px 0 0"><a class="btn" href="#item/' + next.id + '">' + (any ? 'Try level ' + next.stage : 'Start the test') + '</a></p>' : '') + '</div>' +
      '<div class="card" id="place"><h2>Where to start</h2><p>' + (!any ? 'You can also choose a place without the test.' : pack === 1 ? '<b>The beginning fits you best.</b> The first packs have topics from the test that are still new to you.' :
        '<b>You can start with Pack ' + pack + '.</b> You know most of what comes before it.') + '</p><div class="row"><select id="startPack" aria-label="Where to start">' + placeOptions(pack) + '</select><button class="btn' + (next ? ' ghost' : '') +
      '" id="startHere">Start here</button></div><p class="muted small" id="placeNote" style="margin:12px 0 0"></p></div>';
    const chosen = () => +$('#startPack', view).value;
    const paint = () => {
      const finish = D.fmt(S.build(Object.assign(choose(chosen()), {pausedFrom: null})).finish, {month: 'long', day: 'numeric', year: 'numeric'});
      $('#placeNote', view).textContent = (chosen() > 1 ? skipped(chosen()) + '. You can still open them. Only work you submit there counts toward your grade. ' : '') + 'Projected finish: ' + finish + '.';
    };
    $('#startPack', view).onchange = paint;
    paint();
    $('#startHere', view).onclick = () => {
      const to = chosen();
      st().setup = choose(to);
      st().log.push({at: D.stamp(), what: 'Starts with Pack ' + to});
      PU.store.save('placement');
      PU.ui.toast('You start with ' + firstLesson(to).id + '. Your dates are ready.', 4500);
      location.hash = 'today';
    };
  }
  // The student's setup with another first pack. Before any lesson is finished, a start date that has passed moves to today.
  function choose(pack) {
    const s = st().setup, t = D.today();
    return S.withChoices(Object.assign({}, s, {startPack: pack, placement: false}, !S.started() && s.start < t ? {start: t} : {}));
  }
  const placementRules = it => '<li><b>' + it.exam.questions.length + ' questions, up to ' + it.minutes + ' minutes.</b> You have one try.</li><li>When a question says <b>Select TWO</b>, choose exactly two.</li>' +
    '<li>Leave a question empty when you do not know it. A guess can put you in the wrong place.</li><li>Close your notes, other tabs, AI tools and Python.</li><li>It is not graded. Afterward you see how many answers were right and which topics you missed.</li>';

  // ------------------------------------------- on Today, Grades and Practice
  // Reminders at the top of Today: a break, an exam that is coming up, an exam that has passed.
  function reminders() {
    const s = st(), t = D.today();
    let html = '';
    if (s.setup.placement) html += '<div class="banner info"><div class="grow"><b>Find your starting point first.</b> The placement test shows which packs you can skip.</div><a class="btn" href="#placement">' + (rightOn(LEVELS[0]) == null ? 'Go to the test' : 'Go on') + '</a></div>';
    const now = s.setup.pausedFrom ? null : s.setup.breaks.find(b => b.from <= t && t <= b.to);
    if (now) {
      const next = S.upNext().map(it => PU.dueOf(it.id)).find(d => d > now.to);
      html += '<div class="banner info"><div class="grow"><b>' + esc(now.name) + '.</b> ' + (next ? 'The course goes on ' + esc(day(next)) + '.' : 'It ends ' + esc(day(now.to)) + '.') + ' Enjoy the time off.</div><button class="btn ghost" id="endBreak">Go on now</button></div>';
    }
    for (const cert in EXAMS) {
      const {status, date} = s.certs[cert] || {}, left = date ? D.diff(t, date) : 99, link = '#item/' + cert + '-EXAM';
      if (status !== 'booked' || left > 14) continue;
      html += left < 0 ? '<div class="banner warn"><div class="grow"><b>How did your ' + cert + ' exam go?</b> It was on ' + esc(day(date)) + '.</div><a class="btn" href="' + link + '">Save the result</a></div>' :
        '<div class="banner info"><div class="grow"><b>Your ' + cert + ' exam is ' + (left === 0 ? 'today. Good luck!' : left === 1 ? 'tomorrow.' : 'on ' + esc(day(date)) + '.') + '</b> ' +
          (left > 1 ? 'That is in ' + left + ' days. ' : '') + (left ? 'Look through your review session again the day before.' : '') + '</div><a class="btn ghost" href="' + (left ? '#item/' + cert + '-REVIEW' : link) + '">' + (left ? 'Open the review session' : 'Exam page') + '</a></div>';
    }
    return html;
  }
  function wireReminders(view) {
    const end = $('#endBreak', view);
    if (end) end.onclick = () => { S.endBreak(); PU.ui.toast('Welcome back. Your next step is ready.'); PU.route(); };
  }

  function gradesCard() {
    const rows = Object.keys(EXAMS).map(cert => {
      const scores = forms(cert).map(f => [f, score(f)]), status = statusOf(cert), {date} = st().certs[cert] || {};
      if (!status && scores.every(([, x]) => x == null) && !S.inCourse(PU.item(cert + '-EXAM'))) return '';
      return '<tr><td><b>' + cert + '</b><br><span class="muted small">' + esc(EXAMS[cert].name) + '</span></td><td>' + (scores.map(([f, x]) => (x == null ? '' : '<a class="pill ' + level(x, EXAMS[cert]) + '" href="#results/' + f.id + '">' + f.form + ' · ' + pct(x) + '</a>')).filter(Boolean).join(' ') || '—') +
        '</td><td>' + (status ? '<a class="pill ' + status[1] + '" href="#item/' + cert + '-EXAM">' + status[0] + '</a>' + (date ? ' <span class="muted small">' + esc(D.fmt(date)) + '</span>' : '') : '—') + '</td></tr>';
    }).join('');
    return rows && '<div class="card"><h2>Python exams</h2><p class="muted small">Practice exams and the real exams are not part of your course grade.</p><table><thead><tr><th>Exam</th><th>Best practice scores</th><th>Real exam</th></tr></thead><tbody>' + rows + '</tbody></table></div>';
  }

  function practiceCard(stage) {
    const exam = Object.values(EXAMS).find(e => e.stage === stage);
    const papers = C.items.filter(it => it.kind === 'certpractice' && it.stage === stage).sort((a, b) => a.id.localeCompare(b.id));
    return '<div class="card"><h2>Stage ' + stage + (exam ? ' · ' + exam.code : '') + '</h2><ul class="items">' + guideRow('Practice bank', bankCount(stage), '#practice/bank-' + stage, 'Open') +
      papers.map(it => PU.itemRow(it, {noDate: true})).join('') + C.guides.filter(g => g.stage === stage).map(g => guideRow(g.title, '', '#doc/' + encodeURI(g.doc))).join('') + '</ul></div>';
  }

  PU.exams = {workshop, bank, reviewSession, realExam, practiceRules, practiceResult, statusOf, reminders, wireReminders, gradesCard, practiceCard, forms, score, TARGET,
              placement, placementRules, laterOptions, firstLesson, skipped};
})();
