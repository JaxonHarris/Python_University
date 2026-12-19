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

COUNTS = ((1,2,1,2,1),(1,1,2,1),(1,1,3,1,2,1),(1,2,1,1),
          (1,2,1,2,1),(1,1,1,2,2),(1,1,2,1))
OBJECTIVES = [f"{s}.{o}" for s, section in enumerate(COUNTS, 1)
              for o, count in enumerate(section, 1) for _ in range(count)]
FORMS = {
    "PCPP1-C": ("ad674463719ab54fc8fd8a3ed0a5f5de0afcd6291326c7157a17bdf2b8bcf2f8",
                "0546a2f819a0a60c55efb0601e08cfdfc64e42ef85c8cacc2a9afa58f3a38dde",
                "A C D AB B D B A C B CD A D B A C B CD A BD D C A D B AC C A BC D A C B CD B A D C B AD C D A BD B"),
    "PCPP1-B": ("26a8a46269910c6bb736704431bb7d2fb708e5e6d110ad849e7b118d9bad13f9",
                "dab7037b1eae4ca812cdac3c87ffd394b568877f03d2cb093b93b030b1b3db20",
                "B D AC C A BD D B C A D B C AD B D A BC D C A BD C A D B D B A C D AC B C D A B CD A C D AC B C BD"),
    "PCPP1-A": ("b043d809e488ed243e775d122a8df903681f822e6c215bd3af714d8260332da6",
                "f1afb2c0ba176b94f7cecea2a62188bc18a40912dffc40e39b9a622721a04691",
                "C A D BD B C A AD D C A B B D C AC D B BD A C AD B C D A C BC A D B C AD D A B C D BC A D C B AC B"),
}


def reviewed(form):
    digest = sha256((ROOT/f"lessons/src/{form}.json").read_bytes()).hexdigest()
    if digest != FORMS[form][0]:
        raise ValueError("Review changed question source before execution")
    return read(form)["questions"]


@needs_private_material
class ProfessionalChecks(TestCase):
    def test_blueprint(self):
        self.assertEqual(set(FORMS), {p for p in PAPERS if p.startswith("PCPP1-")})
        self.assertEqual(len(set(OBJECTIVES)), 33)
        self.assertEqual(list(map(sum,COUNTS)), [7,5,9,5,7,7,5])
        seen = set()
        for paper, (_, sig, choices) in FORMS.items():
            questions = reviewed(paper)
            self.assertEqual((len(questions), read(paper)["minutes"]), (45,65))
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

    def test_a(self):
        self.verify_snippets("PCPP1-A", [1,2,3,5,6,7,9,10,11,12,13,15,17,18,20,21,23,24,25,30,38], {
            4: "assert type(x) is Upper and x.code == 'A' and type(x.build('b')) is Upper",
            8: """try:
    Desk()
except TypeError:
    pass
else:
    raise AssertionError()
assert Local().write() == 2
try:
    Local().write(1)
except TypeError:
    pass
else:
    raise AssertionError()""",
            16: "assert type(back['tags']) is list and back != row and back['missing'] is None and back['active'] is False",
            19: """try:
    Bin(-1)
except TypeError:
    pass
else:
    raise AssertionError()
assert Bin(count=-1).count == -1 and fields(Bin)[0].metadata['min'] == 0""",
            22: "assert len(s)==2 and s!=('bay','east') and s.union({'west'}) is not s and index[frozenset(['east','bay'])]==7",
            29: "assert route(BranchName=' Bay ')== 'Bay'",
            33: "assert [fee(n) for n in (1,9)] == [0,2] and fee(5)==2",
        },{28:["sys","desk_local","requests"]})

    def test_b(self):
        self.verify_snippets("PCPP1-B", [1,2,4,5,7,8,9,10,11,12,13,15,16,17,19,20,21,23,24,25,26,30,37], {
            3: """assert registry == [Exhibit]
Exhibit()
assert registry == [Exhibit] and register(Print) is Print
assert registry == [Exhibit, Print]""",
            6: "assert h.seats == 4 and vars(h) == {'_seats': 4}",
            14: "assert back[0] is back[1] and back[0] is not row and back[0] == ['A']",
            18: """try:
    title(value)
except AttributeError:
    pass
else:
    raise AssertionError()""",
            22: "assert 'extra' not in saved and live['extra']==2 and saved['hall'] is live['hall'] and saved['hall']==['Thu','Fri']",
            33: "assert label(True)=='open' and label(False)=='closed' and label(None)=='closed'",
            38: "assert not db.in_transaction and db.execute('SELECT n FROM show').fetchone()==(4,)\ndb.close()",
        },{})

    def test_c(self):
        self.verify_snippets("PCPP1-C", [1,2,3,5,6,7,8,9,10,12,13,15,16,17,19,21,23,24,25,37,38], {
            4: "assert factory.__self__ is Oak and type(tree) is Oak and isinstance(tree, Seed)",
            11: "assert saved.__cause__ is saved.__context__ and saved.__cause__.__notes__ == ['bed 4'] and str(saved)=='bad tag'",
            18: """assert lookup(None)=='unknown' and lookup(4)==4
try:
    lookup()
except TypeError:
    pass
else:
    raise AssertionError()""",
            20: """p.names.append('elm')
p.names[0]='oak'
assert p.names==['oak','elm']
try:
    hash(p)
except TypeError:
    pass
else:
    raise AssertionError()
try:
    p.names=[]
except AttributeError:
    pass
else:
    raise AssertionError()""",
            33: "assert rate(0)==1 and all(rate(n)==3 for n in (1,2,3))",
        },{})
