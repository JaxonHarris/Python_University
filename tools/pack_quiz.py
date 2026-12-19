"""Build timed, auto-checked pack quiz pages from lessons/src/quiz_NN.json.

Each question earns two points: one for its results, checked in the browser
when the quiz locks, and one for its explanation, which the student marks
against the model answer. Nothing is sent anywhere; the student saves a
Markdown answer file and submits it for review.
"""
from datetime import date
from html import escape
import json
import re
import sys
from pathlib import Path

if __package__:
    from .course_calendar import read_schedule, ROOT
    from .study_lesson import rich, DEEP_STYLE
else:
    from course_calendar import read_schedule, ROOT
    from study_lesson import rich, DEEP_STYLE

QUIZ_STYLE = """
  .part{margin:10px 0}.part label{display:block;font-family:system-ui,sans-serif;font-size:.9rem;font-weight:600;margin-bottom:4px}
  .part input,.part textarea{width:100%;font:1rem/1.45 monospace;padding:8px 10px;border:1px solid #8a948f;border-radius:8px}
  .part textarea{min-height:4.5rem}.part textarea.code{min-height:8rem}
  .mark{font-family:system-ui,sans-serif;font-size:.85rem;margin-top:4px}
  .mark.ok{color:#165629}.mark.bad{color:#922812}.mark.self{color:#424b52}
  .model{border-left:4px solid #174c43;background:#f1f6f3;padding:10px 14px;border-radius:6px;margin-top:10px}
  .selfmark{font-family:system-ui,sans-serif;font-size:.9rem;margin-top:8px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
  .selfmark button[aria-pressed=true]{outline:3px solid #995200}
  #bar{position:sticky;top:0;background:var(--paper);border-bottom:1px solid var(--line);padding:10px 0;z-index:2;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
  #summary table{margin-top:8px}
  [hidden]{display:none!important}
  @media print{#bar,button,.selfmark{display:none!important}}
"""

QUIZ_SCRIPT = r"""
(() => {
  const DATA = __DATA__;
  const MINUTES = __MINUTES__, PACK = "__PACK__";
  const byId = id => document.getElementById(id);
  const paper = byId("paper"), clock = byId("clock"), startBtn = byId("startQuiz");
  const finishBtn = byId("finish"), confirmBox = byId("confirmBox");
  let deadline = null, timer = null, locked = false;
  const selfMarks = {};

  const norm = s => s.toLowerCase().replace(/["\u201c\u201d\u2018\u2019]/g, "'").replace(/\s+/g, "");
  const tokens = s => new Set((s.match(/-?[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*/g) || []).map(t => t.toLowerCase()));
  function passes(part, value) {
    if (!value.trim()) return false;
    if (part.check === "exact") return part.accept.some(a => norm(a) === norm(value) || norm(a) === norm(value).replace(/^'(.*)'$/, "$1"));
    if (part.check === "set") {
      const got = tokens(value), want = new Set(part.accept.map(a => a.toLowerCase()));
      return got.size === want.size && [...want].every(t => got.has(t));
    }
    if (part.check === "tokens") {
      const got = value.match(/-?[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*/g) || [], want = part.accept[0].match(/-?[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*/g);
      return got.length === want.length && want.every((t, i) => t.toLowerCase() === got[i].toLowerCase());
    }
    return part.patterns.every(p => new RegExp(p, "im").test(value));
  }
  function fmt(ms) {
    const s = Math.max(0, Math.ceil(ms / 1000));
    return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  }
  function tick() {
    const left = deadline - Date.now();
    clock.textContent = fmt(left);
    if (left <= 0) lock("Time is up. Your answers are locked.");
  }
  startBtn.addEventListener("click", () => {
    paper.hidden = false;
    startBtn.hidden = true;
    finishBtn.hidden = false;
    deadline = Date.now() + MINUTES * 60000;
    timer = setInterval(tick, 250);
    tick();
    byId("status").textContent = "Running. The timer keeps going if you switch tabs. Reloading loses your answers.";
    const first = paper.querySelector("input, textarea");
    if (first) first.focus();
  });
  finishBtn.addEventListener("click", () => { confirmBox.hidden = false; finishBtn.hidden = true; });
  byId("keepWorking").addEventListener("click", () => { confirmBox.hidden = true; finishBtn.hidden = false; });
  byId("lockNow").addEventListener("click", () => lock("Finished. Your answers are locked."));

  function lock(message) {
    if (locked) return;
    locked = true;
    clearInterval(timer);
    confirmBox.hidden = true;
    finishBtn.hidden = true;
    byId("status").textContent = message;
    paper.querySelectorAll("input, textarea").forEach(el => el.readOnly = true);
    DATA.forEach(q => {
      const box = byId(q.id);
      q.parts.forEach((part, i) => {
        const mark = box.querySelector('[data-mark="' + i + '"]');
        if (part.explain) { mark.textContent = "Explanation: mark it yourself against the model answer below."; mark.className = "mark self"; return; }
        const ok = passes(part, byId(q.id + "_" + i).value);
        mark.textContent = ok ? "\u2713 Correct" : "\u2717 Not correct";
        mark.className = "mark " + (ok ? "ok" : "bad");
      });
      box.querySelector(".model").hidden = false;
      const selfmark = box.querySelector(".selfmark");
      if (selfmark) selfmark.hidden = false;
    });
    byId("results").hidden = false;
    update();
    byId("results").scrollIntoView();
  }
  const autoParts = q => q.parts.some(p => !p.explain);
  const explains = q => q.parts.some(p => p.explain);
  function resultPoint(q) {
    if (!autoParts(q)) return 0;
    return q.parts.filter(p => !p.explain).every(p => passes(p, byId(q.id + "_" + q.parts.indexOf(p)).value)) ? 1 : 0;
  }
  document.querySelectorAll(".selfmark button").forEach(btn => btn.addEventListener("click", () => {
    const q = btn.closest(".question").id;
    selfMarks[q] = Number(btn.dataset.points);
    btn.parentNode.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
    update();
  }));
  function update() {
    let auto = 0, self = 0, marked = 0;
    const groups = {};
    const autoMax = DATA.filter(autoParts).length, selfMax = DATA.filter(explains).length;
    DATA.forEach(q => {
      const r = resultPoint(q), s = selfMarks[q.id];
      auto += r;
      if (s !== undefined) { self += s; marked += 1; }
      const g = groups[q.group] = groups[q.group] || {got: 0, max: 0};
      g.got += r + (s || 0); g.max += (autoParts(q) ? 1 : 0) + (explains(q) ? 1 : 0);
    });
    const total = autoMax + selfMax;
    byId("scoreLine").textContent = "Results (checked automatically): " + auto + " / " + autoMax +
      (selfMax ? " \u00b7 Explanations (your marks): " + self + " / " + selfMax : "") +
      (marked < selfMax ? " (" + (selfMax - marked) + " still to mark)" : "") +
      " \u00b7 Total: " + (auto + self) + " / " + total + " (" + Math.round(100 * (auto + self) / total) + "%)";
    const rows = byId("groupRows");
    rows.textContent = "";
    Object.entries(groups).forEach(([name, g]) => {
      const tr = document.createElement("tr");
      const pct = Math.round(100 * g.got / g.max);
      [name, g.got + " / " + g.max, pct + "%", marked < selfMax ? "Mark your explanations first" : pct >= 85 ? "On track" : "Review this skill before the next pack"].forEach(text => {
        const td = document.createElement("td"); td.textContent = text; tr.appendChild(td);
      });
      rows.appendChild(tr);
    });
  }
  byId("saveAnswers").addEventListener("click", () => {
    const lines = ["# Pack " + PACK + " quiz answers", "", byId("scoreLine").textContent, ""];
    DATA.forEach(q => {
      lines.push("## " + q.id + ". " + q.title, "");
      q.parts.forEach((part, i) => {
        const value = byId(q.id + "_" + i).value;
        const verdict = part.explain ? "" : (passes(part, value) ? " (correct)" : " (not correct)");
        lines.push("**" + part.label + "**" + verdict, "", "```", value, "```", "");
      });
      const s = selfMarks[q.id];
      lines.push("Explanation self-mark: " + (s === undefined ? "not marked" : s + " / 1"), "");
    });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([lines.join("\n")], {type: "text/markdown;charset=utf-8"}));
    link.download = "quiz_week_" + PACK.padStart(2, "0") + "_answers.md";
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1500);
  });
})();
"""


SELFMARK = """      <div class="selfmark" hidden>Did your explanation match the model answer?
        <button class="btn ghost" data-points="1" aria-pressed="false">Yes, 1 point</button>
        <button class="btn ghost" data-points="0" aria-pressed="false">Not yet, 0 points</button></div>
"""


def block(text):
    """Model answers: inline Markdown plus ``` fenced code."""
    out = []
    for i, piece in enumerate(re.split(r'```\n?(.*?)\n?```', text, flags=re.S)):
        if i % 2:
            out.append('<pre>' + escape(piece, quote=False) + '</pre>')
        elif piece.strip():
            out.append('<p>' + rich(piece.strip()) + '</p>')
    return ''.join(out)


def validate(spec):
    seen = set()
    for section in spec['sections']:
        for q in section['questions']:
            assert q['id'] not in seen, q['id']
            seen.add(q['id'])
            assert q['parts'] and sum(1 for p in q['parts'] if p.get('explain')) <= 1, q['id']
            for p in q['parts']:
                if p.get('explain'):
                    continue
                assert p['check'] in ('exact', 'set', 'patterns', 'tokens'), q['id']
                if p['check'] == 'patterns':
                    assert all(re.search(x, p['sample'], re.I | re.M) for x in p['patterns']), (q['id'], p['label'])
    grouped = [q for g in spec['groups'].values() for q in g]
    assert sorted(grouped) == sorted(seen) and len(grouped) == len(seen), 'every question needs one skill group'
    return seen


def render(spec):
    validate(spec)
    pack = spec['pack']
    rows = {r['id']: r for r in read_schedule()}
    day = date.fromisoformat(rows[f'quiz-Week-{pack}']['date'])
    when = day.strftime('%A, %b ') + str(day.day) + day.strftime(', %Y')
    group_of = {q: g for g, qs in spec['groups'].items() for q in qs}
    data, html = [], []
    for section in spec['sections']:
        html.append(f'  <h2>{rich(section["title"])}</h2>')
        for q in section['questions']:
            data.append({'id': q['id'], 'title': q['title'], 'group': group_of[q['id']],
                         'parts': q['parts']})
            parts = []
            for i, p in enumerate(q['parts']):
                field = f'{q["id"]}_{i}'
                if p.get('explain') or p.get('code') or p.get('check') == 'tokens':
                    cls = ' class="code"' if p.get('code') else ''
                    control = f'<textarea id="{field}"{cls} spellcheck="false"></textarea>'
                else:
                    control = f'<input id="{field}" type="text" autocomplete="off" spellcheck="false">'
                parts.append(f'      <div class="part"><label for="{field}">{rich(p["label"])}</label>{control}'
                             f'<div class="mark" data-mark="{i}" role="status"></div></div>')
            code = f'\n      <pre>{escape(q["code"], quote=False)}</pre>' if q.get('code') else ''
            html.append(f'''    <div class="card question" id="{q["id"]}">
      <h3>{q["id"]}. {escape(q["title"])}</h3>
      <p>{rich(q["prompt"])}</p>{code}
{chr(10).join(parts)}
      <div class="model" hidden><strong>Model answer.</strong> {block(q["model"])}</div>
{SELFMARK if any(p.get('explain') for p in q['parts']) else ''}    </div>''')
    n = len(data)
    minutes = spec.get('minutes', 30)
    script = (QUIZ_SCRIPT.replace('__DATA__', json.dumps(data).replace('</', '<\\/'))
              .replace('__MINUTES__', str(minutes)).replace('__PACK__', str(pack)))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pack {pack} quiz · {escape(spec["title"])}</title>
<style>{DEEP_STYLE}{QUIZ_STYLE}</style>
</head>
<body>
<div class="wrap">
  <p class="meta">Python University · Pack {pack} · Quiz · <span class="badge">{minutes} min</span> <span class="badge">closed-book</span></p>
  <h1>Pack {pack} Quiz: {escape(spec["title"])}</h1>
  <p><a href="README.md">Pack readings and assignments</a> · <a href="quiz_week_{pack:02}.md">Paper copy</a> · <a href="../../dashboard/index.html">Study desk</a></p>
  <p>{when}, after the Pack {pack} lab. {n} questions · {minutes} minutes · timed · closed-book.</p>
  <ul>
    <li>Close your notes, lesson files, lab and other tabs. Use no internet, AI or Python interpreter. Scratch paper is fine.</li>
    <li>The questions appear when you start. The {minutes}-minute timer keeps running if you switch tabs, and your answers lock when it ends.</li>
    <li>Result fields are checked automatically when you finish. Explanations earn a point you mark yourself against the model answer. Be honest; the point is to find what to review.</li>
    <li>Keep this page open. Reloading or closing it loses your answers. Nothing is sent anywhere. After you finish, save your answer file and submit it as <code>submissions/quiz_week_{pack:02}_answers.md</code>.</li>
  </ul>
{''.join('  <p>'+rich(n)+'</p>'+chr(10) for n in spec.get('notes', []))}{'  <pre>'+escape(spec['setup'], quote=False)+'</pre>'+chr(10) if spec.get('setup') else ''}  <noscript><div class="nojs">JavaScript is off, so this page can't time or check the quiz. Use the <a href="quiz_week_{pack:02}.md">paper copy</a> with a separate timer.</div></noscript>
  <div id="bar">
    <span class="timer" id="clock">{minutes:02}:00</span>
    <button class="btn" id="startQuiz">Start {minutes}-minute quiz</button>
    <button class="btn" id="finish" hidden>Finish quiz</button>
    <span id="confirmBox" hidden>Lock your answers now? <button class="btn" id="lockNow">Lock answers</button> <button class="btn ghost" id="keepWorking">Keep working</button></span>
    <span class="hint" id="status" role="status">Not started.</span>
  </div>
  <div id="paper" hidden>
{chr(10).join(html)}
  </div>
  <div id="results" class="card" hidden>
    <h2>Your results</h2>
    <p id="scoreLine" role="status"></p>
    <p>Mark each explanation above with <strong>Yes</strong> or <strong>Not yet</strong>. Below 85% on a skill means review it before the next pack.</p>
    <table><thead><tr><th>Skill</th><th>Points</th><th>Score</th><th>Next step</th></tr></thead><tbody id="groupRows"></tbody></table>
    <p><button class="btn" id="saveAnswers">Save answer file</button></p>
  </div>
</div>
<script>{script}</script>
</body></html>
'''


def build(pack):
    spec = json.loads((ROOT / 'lessons/src' / f'quiz_{pack:02}.json').read_text())
    target = ROOT / 'lessons' / f'week_{pack:02}' / f'quiz_week_{pack:02}.html'
    target.write_text(render(spec))
    return target


if __name__ == '__main__':
    for value in sys.argv[1:] or sorted(int(p.stem[5:]) for p in (ROOT / 'lessons/src').glob('quiz_*.json')):
        print(build(int(value)).relative_to(ROOT))
