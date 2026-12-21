"""Build standalone student papers exclusively from reviewed public questions."""
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAPERS = {
    "PCEP-A": "lessons/stage_01/pcep_a.html",
    "PCEP-B": "lessons/stage_01/pcep_b.html",
    "PCEP-C": "lessons/stage_01/pcep_c.html",
    "S1-M1": "lessons/stage_01/midterm.html",
    "S5-M1": "lessons/stage_05/midterm.html",
    "S5-F1": "lessons/stage_05/final.html",
    "S4-F1": "lessons/stage_04/internal.html",
    "PCPP2-C": "lessons/stage_04/pcpp2_c.html",
    "PCPP2-B": "lessons/stage_04/pcpp2_b.html",
    "PCPP2-A": "lessons/stage_04/pcpp2_a.html",
    "S4-M1": "lessons/stage_04/midterm.html",
    "PCPP1-C": "lessons/stage_03/pcpp1_c.html",
    "PCPP1-B": "lessons/stage_03/pcpp1_b.html",
    "PCPP1-A": "lessons/stage_03/pcpp1_a.html",
    "S3-M1": "lessons/stage_03/midterm.html",
    "S2-M1": "lessons/stage_02/midterm.html",
    "PCAP-C": "lessons/stage_02/pcap_c.html",
    "PCAP-B": "lessons/stage_02/pcap_b.html",
    "PCAP-A": "lessons/stage_02/pcap_a.html",
}


def read(paper):
    data = json.loads((ROOT / "lessons/src" / (paper + ".json")).read_text())
    if set(data) != {"id", "title", "minutes", "scope", "questions"} or data["id"] != paper:
        raise ValueError(paper)
    if not re.fullmatch(r"[A-Z0-9-]+", paper) or type(data["minutes"]) != int or not 1 <= data["minutes"] <= 240:
        raise ValueError(paper)
    if not data["questions"]:
        raise ValueError("Empty paper")
    for n, q in enumerate(data["questions"], 1):
        required = {"id", "title", "prompt", "code"}
        if "options" in q:
            required.add("options")
            if (not isinstance(q["options"],list) or len(q["options"]) != 4 or
                    len(set(q["options"])) != 4 or any(not opt.strip() for opt in q["options"])):
                raise ValueError(q["id"])
        if set(q) != required or q["id"] != f"{paper}-{n:02}":
            raise ValueError((paper, n))
        if not q["title"].strip() or not q["prompt"].strip():
            raise ValueError(q["id"])
    return data


def render(paper):
    data = read(paper)
    parts = []
    for q in data["questions"]:
        uid = q["id"]
        code = "<pre>" + escape(q["code"]) + "</pre>" if q["code"] else ""
        choices = ""
        if "options" in q:
            choices = '<ol type="A">' + "".join("<li>" + escape(opt) + "</li>" for opt in q["options"]) + "</ol>"
        rows = 2 if choices else 6
        parts.append(f"""<article id="{uid}">
<h2><span>{uid}</span> {escape(q["title"])}</h2>
<p>{escape(q["prompt"])}</p>{code}{choices}
<label for="a-{uid}">Response · {uid}</label>
<textarea spellcheck="false" autocomplete="off" id="a-{uid}" name="{uid}" rows="{rows}" readonly></textarea>
<div class="paper"></div></article>""")
    tokens = {"TITLE": escape(data["title"]), "SCOPE": escape(data["scope"]),
              "ID": paper, "MINUTES": str(data["minutes"]), "COUNT": str(len(parts)),
              "ITEMS": "\n".join(parts),
              "BRIDGE": (ROOT / "tools/frame_bridge.js").read_text()}
    template = (ROOT / "tools/exam_template.tmpl").read_text()
    return re.sub(r"@@([A-Z]+)@@", lambda m: tokens[m[1]], template)


if __name__ == "__main__":
    for paper, target in PAPERS.items():
        path = ROOT / target
        body = render(paper)
        if path.exists() and path.read_text() == body:
            continue
        temp = path.with_suffix(".draft")
        with temp.open("x") as f:
            f.write(body)
        if temp.read_text() != body:
            raise ValueError(target)
        temp.replace(path)
