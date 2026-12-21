"""Rebuild L007 from its reviewed source and standalone template."""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "tools" / "lesson_template.html"
SRC_DIR = ROOT / "lessons" / "src"
sys.path.insert(0, str(ROOT))
from tools.study_lesson import recall_card, RECALL_SCRIPT

# L007's typed recall answer and self-check patterns (see recall_card).
RECALL = ("<strong>Before every pass</strong>, including the very first one. "
          "If the condition is false at the start, the body runs zero times.",
          [r"before|start|each|every|top|begin"])


def md_inline(text):
    """Minimal inline Markdown: code, bold, italic, links, and <br>."""
    # Escape first so user content can't inject tags.
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", out)
    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', out)
    out = out.replace("<br>", "<br>")  # literal <br> written in source
    return out


def md_block(body, card=True):
    """Convert a section body (Markdown lines) to HTML blocks.

    Blocks: fenced code -> <pre>; ```quiz q=ID ... ``` -> quiz card;
    ```runbox ... ``` -> Run box; ```inputs: ... ``` -> simulated inputs;
    bullet/numbered lists; paragraphs.
    """
    lines = body.split("\n")
    out = []
    i = 0
    para = []

    def flush_para():
        if para:
            text = " ".join(s.strip() for s in para)
            out.append(f'  <p>{md_inline(text)}</p>')
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            flush_para()
            i += 1
            continue

        if stripped.startswith("```"):
            flush_para()
            m = re.match(r"```([a-zA-Z:_\-]*)\s*(.*)", stripped)
            tag, first = m.group(1), m.group(2)
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            code = "\n".join(code)

            if tag == "quiz":
                out.append(render_quiz(first, code))
            elif tag == "runbox":
                out.append(render_runbox(code))
            else:
                out.append(f"  <pre>{html.escape(code)}</pre>")
            continue

        m = re.match(r"^[-*]\s+(.*)", stripped)
        if m:
            flush_para()
            items = []
            while i < len(lines):
                mm = re.match(r"^[-*]\s+(.*)", lines[i].strip())
                if not mm:
                    break
                items.append(f"      <li>{md_inline(mm.group(1))}</li>")
                i += 1
            out.append("    <ul>\n" + "\n".join(items) + "\n    </ul>")
            continue

        m = re.match(r"^\d+\.\s+(.*)", stripped)
        if m:
            flush_para()
            items = []
            while i < len(lines):
                mm = re.match(r"^\d+\.\s+(.*)", lines[i].strip())
                if not mm:
                    break
                items.append(f"      <li>{md_inline(mm.group(1))}</li>")
                i += 1
            out.append("    <ol>\n" + "\n".join(items) + "\n    </ol>")
            continue

        para.append(stripped)
        i += 1

    flush_para()
    return "\n".join(out)


def render_quiz(spec, code):
    name, key = spec.split()
    prompt, *options = code.splitlines()
    parts = [f'<div class="q" data-q="{html.escape(name)}"><p>{md_inline(prompt)}</p>']
    matches = 0
    for choice in options:
        label, value = choice.rsplit("|",1)
        if value==key:
            matches += 1
        parts.append(f'<span class="opt" data-correct="{int(value==key)}">{md_inline(label)}</span>')
    if matches!=1 or len(options)<2:
        raise ValueError(name)
    return "".join(parts)+'<div class="feedback"></div></div>'


def render_runbox(code):
    return ('<div id="runbox"><textarea spellcheck="false">'+html.escape(code)+'</textarea>'
            '<div><button class="btn trace">Show example output</button> '
            '<button class="btn ghost saveCode">Save .py</button></div>'
            '<pre id="runout">Predict the output first.</pre></div>')


def parse_front_matter(text):
    """Parse leading key: value lines as lesson metadata."""
    meta = {}
    rest = []
    for ln in text.split("\n"):
        m = re.match(r"^(title|week|lesson|duration|meta|lead):\s*(.*)$", ln)
        if m and ln.startswith(("title:", "week:", "lesson:", "duration:", "meta:", "lead:")):
            meta[m.group(1).lower()] = m.group(2).strip()
        else:
            rest.append(ln)
    return meta, "\n".join(rest)


def split_sections(body):
    """Split on ## headings; return (lead, [(heading, body), ...])."""
    parts = re.split(r"^##\s+(.*)$", body, flags=re.MULTILINE)
    lead = parts[0].strip()
    sections = []
    for i in range(1, len(parts) - 1, 2):
        sections.append((parts[i].strip(), parts[i + 1].strip()))
    if len(parts) % 2 == 0:
        sections.append((parts[-1].strip(), ""))
    return lead, sections


def render(md_path):
    md_path = Path(md_path)
    text = md_path.read_text(encoding="utf-8")
    meta, body = parse_front_matter(text)

    lead, sections = split_sections(body)

    if 'exit ticket' not in sections[-2][0].lower():
        raise ValueError('Missing exit ticket')
    exit_heading, exit_body = sections[-2]
    preview_body = md_block(sections[-1][1])
    sections = sections[:-2]

    section_html = []
    for heading, sbody in sections:
        section_html.append(f"  <h2>{md_inline(heading)}</h2>")
        section_html.append(md_block(sbody))
    sections_html = "\n".join(section_html)

    exit_html = ""
    if exit_body:
        exit_html += f"  <h2>{md_inline(exit_heading)}</h2>\n"
        exit_html += (
            "  <div class=\"card\">\n"
            f"{md_block(exit_body, card=False)}\n"
            '    <textarea id="exit" style="width:100%;min-height:70px;font-family:monospace;border:1px solid var(--line);border-radius:8px;padding:10px"\n'
            '      aria-label="Exit ticket" placeholder="My answer..."></textarea><button class="btn" id="saveExit">Save exit ticket</button>\n'
            "  </div>"
        )
    if preview_body:
        exit_html += f"\n\n  <h2>{md_inline('Before next class')}</h2>\n{preview_body}"

    lesson = meta.get("lesson", md_path.stem.replace("class_", ""))
    week = meta.get("week", f"{int(lesson) // 3 + 1:02d}")
    title = meta.get("title", f"Lesson {lesson}")
    h1 = f"Lesson {lesson}: {title}" if not title.lower().startswith("lesson") else title
    duration = meta.get("duration", "30")
    meta_line = meta.get("meta", f"Python University · Week {int(week)} · Lesson {lesson} · <span class=\"badge\">{duration} min</span>")

    template = TEMPLATE.read_text(encoding="utf-8")
    page = (
        template.replace("{{TITLE}}", html.escape(title, quote=False))
        .replace("{{NAVIGATION}}", '  <p><a href="README.md">Pack readings and assignments</a> · <a href="lesson_007_printable.html">Print lesson</a></p>')
        .replace("{{META}}", meta_line)
        .replace("{{H1}}", html.escape(h1, quote=False))
        .replace("{{LEAD}}", md_block(lead))
        .replace("{{OBJECTIVES}}", "")
        .replace("{{DURATION}}", str(duration))
        .replace("{{SECTIONS}}", sections_html)
        .replace("{{EXIT_TICKET}}", exit_html)
    )

    if lesson!="007" or week!="03" or "{{" in page:
        raise ValueError("Only the reviewed L007 source is supported")
    recall = re.search(r"<p><strong>Recall · 2 minutes</strong> (.*?)</p>", page)
    if not recall:
        raise ValueError("Missing recall question")
    page = page[:recall.start()] + recall_card(recall.group(1), *RECALL) + page[recall.end():]
    end = page.rindex("</body>")
    return page[:end] + "<script>" + RECALL_SCRIPT + "</script>\n" + page[end:]


if __name__=="__main__":
    source=SRC_DIR/"class_007.md"
    if sys.argv[1:] and Path(sys.argv[1]).resolve()!=source:
        raise SystemExit("Expected lessons/src/class_007.md")
    target=ROOT/"lessons/week_03/class_007.html"
    body=render(source)
    if not target.exists() or target.read_text()!=body:
        tmp=target.with_suffix(".draft")
        with tmp.open("x") as stream:
            stream.write(body)
        assert tmp.read_text()==body
        tmp.replace(target)
