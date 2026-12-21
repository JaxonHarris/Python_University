"""Verify reviewed professional practice forms, with no learner inputs."""

import ast
from hashlib import sha256
import os
import re
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools.exam_page import PAPERS, ROOT, read
from checks.private_material import needs_private_material

COUNTS = ((1,2,1,2),(2,2,1,2),(1,2,2,1),(1,1,2,2),
          (2,2,1),(2,2,1),(1,2,2,2),(1,2,2,1,2))
OBJECTIVES = [f"{s}.{o}" for s, section in enumerate(COUNTS, 1)
              for o, count in enumerate(section, 1) for _ in range(count)]
FORMS = {
    "PCPP2-C": ("bce0da69b4208e40e2ab8fb46c96a9bbb44a94d1ce32e0a5e3c8f4acb9146021",
                "a6996f9b48df277a845060e201a7593d006ee05f8711b4f73964df3d5fd9761b",
                "C D AB B C A D B A C CD B A C B D A BC C D A B C A D B C A D BD C A D B A C B D B AD C A D B A C BD A C D"),
    "PCPP2-B": ("7e648b444f4bb7f3fa934242ffca049388cc25409ff426b29c6d4c671449d5d6",
                "d58d0a76bc953de5e1d7643ce257f37c0d037a3a56ffb1822de3f2b395cae434",
                "C A BD D B AC B C A D B C A D BC A C B D A C B D A B C D A C B D A BC D B A C BD A C D B A C D B AC D B C"),
    "PCPP2-A": ("1b66a68dbb190e92177be08defbf94080dc60b0c8d86f03584f2246812711434",
                "d03841e8ea3ebac5a0b7aa314873f9b49099b356a7f3040081334974eeb7f970",
                "B D A BD C A C B D A BC D B C A D B AC D B A C D B C A D B C A D AC B C A D B A CD C B D A C B D A C B CD"),
}


def reviewed(form):
    digest = sha256((ROOT/f"lessons/src/{form}.json").read_bytes()).hexdigest()
    if digest != FORMS[form][0]:
        raise ValueError("Review changed question source before execution")
    return read(form)["questions"]


@needs_private_material
class SystemsExamChecks(TestCase):
    def test_blueprint(self):
        self.assertEqual(set(FORMS), {p for p in PAPERS if p.startswith("PCPP2-")})
        self.assertEqual(len(set(OBJECTIVES)), 31)
        self.assertEqual(list(map(sum,COUNTS)), [6,7,6,6,5,5,7,8])
        seen = set()
        for paper, (_, sig, choices) in FORMS.items():
            questions = reviewed(paper)
            self.assertEqual((len(questions), read(paper)["minutes"]), (50,90))
            guide = (ROOT/f"instructor/keys/{paper}.md").read_bytes()
            self.assertEqual(sha256(guide).hexdigest(), sig)
            rows = re.findall(r"^\*\*([A-D]+)\*\* · Objective ([0-9.]+) · (.+)$",
                              guide.decode(), re.M)
            self.assertEqual([r[1] for r in rows], OBJECTIVES)
            self.assertEqual([r[0] for r in rows], choices.split())
            for q,(answer,obj,reason) in zip(questions,rows):
                self.assertEqual(len(answer), 2 if "Select TWO" in q["prompt"] else 1)
                self.assertEqual(answer, "".join(sorted(set(answer))))
                self.assertGreater(len(reason), 30)
                stamp = (q["prompt"],q["code"],tuple(sorted(q["options"])))
                self.assertNotIn(stamp,seen)
                seen.add(stamp)

    def verify_snippets(self, form, output_ids, assertions, static):
        questions = reviewed(form)
        answers = FORMS[form][2].split()
        exe = sys.executable if sys.version_info[:2] == (3,12) else os.environ.get("COURSE_PY312")
        if not exe:
            self.skipTest("Set COURSE_PY312 for the Python 3.12 practice forms")
        self.assertEqual({i for i,q in enumerate(questions,1) if q["code"]},
                         set(output_ids) | set(assertions) | set(static))
        with TemporaryDirectory(dir=ROOT) as folder:
            for i,q in enumerate(questions,1):
                if not q["code"]:
                    continue
                with self.subTest(item=i):
                    if i in static:
                        self.assertEqual([node.names[0].name for node in ast.parse(q["code"]).body],
                                         static[i])
                        continue
                    expected = ""
                    if i in output_ids:
                        expected = q["options"]["ABCD".index(answers[i-1])]
                    snippet = q["code"]+"\n"+assertions.get(i,"")
                    result = run([exe,"-I","-B","-S","-c",
                                  "import sys\nassert sys.version_info[:2] == (3,12)\n"+snippet],
                                 capture_output=True,text=True,cwd=folder,timeout=5)
                    self.assertEqual(result.returncode,0,result.stderr)
                    self.assertEqual(result.stdout.rstrip(),expected)
                    self.assertFalse(result.stderr)

    def test_form_a(self):
        self.verify_snippets("PCPP2-A", [14,15,17,19,21,22,24,26,27,28,29,30,41,47], {}, {})
        self.assertEqual(120 / 40, 3)
        self.assertEqual(1000 / 20, 50)
        self.assertEqual(100 * (1 + 4 * 0.25) * 300 * 60, 3600000)

    def test_form_b(self):
        self.verify_snippets("PCPP2-B", [9,14,16,17,18,21,23,24,26,28,29,30], {}, {})
        self.assertEqual((36 - 12) / 12, 2)
        self.assertEqual(1500 / (500 - 350), 10)

    def test_form_c(self):
        self.verify_snippets("PCPP2-C", [14,15,16,17,22,23,24,26,27,28,29,37], {}, {})
        self.assertEqual(2 * (500 // 50), 20)
        self.assertEqual((200000 + 0.05 * 2000000) * 400 / 1000000, 120)
