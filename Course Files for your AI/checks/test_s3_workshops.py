"""Run only pinned workshop examples with synthetic inputs."""
from tempfile import TemporaryDirectory
from unittest import TestCase
import os
import subprocess
import sys

from checks.test_packs import reviewed, ROOT
from checks.private_material import needs_private_material


@needs_private_material
class WorkshopChecks(TestCase):
    def exercise(self, code, expected="", count=0, fault=None, modern=False):
        exe = sys.executable
        if modern and sys.version_info < (3, 11):
            exe = os.environ.get("COURSE_PY311")
            if not exe:
                self.skipTest("Set COURSE_PY311 to a Python 3.11+ interpreter")
        with TemporaryDirectory(dir=ROOT) as folder:
            r = subprocess.run([exe, "-I", "-S", "-B", "-c", code],
                               capture_output=True, text=True, cwd=folder, timeout=6)
        self.assertEqual(r.returncode, int(bool(fault)), r.stderr)
        self.assertEqual(r.stdout.rstrip(), expected)
        if count:
            self.assertIn(f"Ran {count} test" + ("s" if count != 1 else "") + " in ", r.stderr)
            self.assertIn(fault or "OK", r.stderr)

    def test_objects(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/objects.md",
                           "f9dbd93769dd446746a9f1f243b8eee8458ac8ede829f562ce7d4fd43502eb24")
        self.exercise(a,"2 of 5 3 A\nTrue Cart\nC 3 of 5")
        self.exercise(b,"Rare a2 1 0\nTrue False False")
        self.exercise(c,"['Shelf'] label 0\n#BAY 1")
        self.exercise(c.replace('@Count\n@prefix("#")','@prefix("#")\n@Count')
                      + '\nlabel("map")\nprint(label.calls,label.__wrapped__.calls)',
                      "['Shelf'] label 0\n#BAY 0\n0 2")
        self.exercise(d,"_held 2 5 local\nFalse 99")
        key, = reviewed(ROOT/"instructor/keys/s3_w1.md",
                        "a16626f758984acd68dc4ae0e76de9a0fd1b3d0fc12eea06c05694422d77569f")
        self.exercise(key,count=5)
        self.exercise(key.replace("return cls(codes, limit)", "return Crate(codes, limit)"),
                      count=5,fault="FAIL: test_operations")
        self.exercise(key.replace("type(value) is not int","not isinstance(value, int)"),
                      count=5,fault="FAIL: test_storage")

    def test_errors(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/errors.md",
                           "54e4874f727b7b342353d6d18ba8290c37b88d10705696ab137b5a2f7735662a")
        self.exercise(a,"['report']\ncopies=7")
        self.exercise(b,"True True\nForm True\n('Form', 4) ('Branch', 1)")
        self.exercise(c,"implicit ValueError NoneType False\ninvalid count row 4 parse\n"
                      "explicit ValueError ValueError True\ninvalid count row 4 parse\n"
                      "hidden ValueError NoneType True\ninvalid count row 4 parse",modern=True)
        self.exercise(d,"batch ['digits', 'negative']\n['row 2']\n['shape']\nbatch ['branch']",modern=True)
        key, = reviewed(ROOT/"instructor/keys/s3_w2.md",
                        "f55b10bb169ea70f4d2d8d866083e9bdba0a92dbbfc028ff383c5f2482d627bb")
        self.exercise(key,count=5,modern=True)
        self.exercise(key.replace("from exc","from None"), count=5, fault="FAIL: test_mixed",modern=True)
        self.exercise(key.replace("enumerate(values, 1)","enumerate(values, 0)"),
                      count=5,fault="FAIL: test_mixed",modern=True)

    def test_snapshots(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/snapshots.md",
                         "8b867f4d9fdd80e741e4357c546bd178c9200ca34139600bf1c77cd724c57747")
        self.exercise(a, "True False True\nTrue\n['map', 'river'] ['map']\n['map', 'river'] ['hill']")
        self.exercise(b, "True ('A1', 'B2')\nTrue False")
        self.exercise(c, "['A']\n['A', 'C']")
        self.exercise(c.replace('flag="c"', 'flag="c", writeback=True'), "['A', 'B']\n['A', 'B', 'C']")
        key, = reviewed(ROOT/"instructor/keys/s3_w3.md",
                        "6f38e1ad4c714f0e41e09b78e56ccb83aff746fee8a0febd09f934b0dd397e61")
        self.exercise(key,count=4)
        self.exercise(key.replace("copy.deepcopy","copy.copy"),count=4,fault="FAIL: test_graph")
        self.exercise(key.replace('db["views"] = work','pass'),count=4,fault="FAIL: test_archive")

    def test_exchange(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/exchange.md",
                         "88af7c55d0f41cbe2e6977a111115e13784981982e0fa6924a2e85254e1c47b0")
        self.exercise(a, '07;"Lake; East";3\n' + "['07', 'Lake; East', '3'] str\n['title,code,copies', 'Lake; East,07,3']")
        self.exercise(b, '{"code": "07", "copies": 3, "tags": ["map", "east"], "open": true, "note": null}\nlist False\n07 int')
        self.exercise(c, "True\n07 3 Map & Bay II")
        key, = reviewed(ROOT/"instructor/keys/s3_w4.md",
                        "c60a901afceefe597ad9237f03f08f193b8550b06444a53971c2797d7a7f1702")
        self.exercise(key,count=2)
        self.exercise(key.replace('int(row["copies"])','row["copies"]'),count=2,fault="FAIL: test_special")
        self.exercise(key.replace('findall(q + "book")','findall("book")'),count=2,fault="FAIL: test_special")

    def test_models(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/models.md",
                           "45fe24fe2354ea47b99639e05b4333e2fd356304df18bae6cbdbc98084b48e8e")
        self.exercise(a,"07 4 8\n44")
        self.exercise(b,"Shelf(code='07', width=10, usable=8) True\ncm False\nblocked",modern=True)
        self.exercise(c,"closed ValueError\nmissing count True")
        self.exercise(d,"East\nTrue\ncaught\nTrue")
        key, = reviewed(ROOT/"instructor/keys/s3_w5.md",
                        "e04a833b5d3e892d7b896dc2f8a58b06649bafc33de2d6c0856e0e09cb4f5443")
        self.exercise(key,count=4,modern=True)
        self.exercise(key.replace("return False","return True"),count=4,fault="FAIL: test_failure",modern=True)
        self.exercise(key.replace("type(self.held) is not int","not isinstance(self.held, int)"),
                      count=4,fault="FAIL: test_bounds",modern=True)

    def test_text(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/text.md",
                           "e7a3e9e1b4742d86b376018decfc024dd86a94639076a1ec900a4281c46a8f57")
        self.exercise(a, "['bay', 'map'] ['review']\n3 2\nA",modern=True)
        self.exercise(b, "['BK-07', 'CD-12', 'BK-07']\n['07', '12', '07']\n"
                      "[('BK', '07'), ('CD', '12'), ('BK', '07')]\n"
                      "[('07', (0, 5)), ('12', (6, 11)), ('07', (12, 17))]")
        self.exercise(c,"n=7 0008\n007 copies\n007 007 7")
        self.exercise(d,"Title Bay & <Map> $shelf\n<p>Title Bay &amp; &lt;Map&gt; $shelf</p>")
        key, = reviewed(ROOT/"instructor/keys/s3_w6.md",
                        "e76ed8d3afd523a814e2519022b1f2201a6f977d73272b57b4b87da697a210b7")
        self.exercise(key,count=4,modern=True)
        self.exercise(key.replace("TOKEN.fullmatch","TOKEN.match"),count=4,fault="FAIL: test_invalid",modern=True)
        self.exercise(key.replace("html.escape(self.title)","self.title"),count=4,fault="FAIL: test_text",modern=True)

    def test_quality(self):
        import re
        path = ROOT/"lessons/stage_03/quality.md"
        a,b = reviewed(path,"3fcb2921666fe472f7e5592c4d0bcbc17ec8df2d84a02e754be0849f1757e6bf")
        self.exercise(a,"Represent a label for a single branch.\nReturn the branch name for a routing slip.\nMain")
        self.exercise(b,"empty\nready")
        module,tests = reviewed(ROOT/"instructor/keys/s3_w7.md",
                                "6a4ea1f32ebaba00a8f13e723cd156fc689da25c0024f3576d848ad474f4722e")
        original = re.findall(r'```text\n(.*?)\n```',path.read_text(),re.S)[-1]
        self.exercise(tests.split("if __name__")[0]+
                      f"\nprint(inspect_module({original!r}))\nprint(inspect_module({module!r}))",
                      "(['math'], False)\n([], True)")
        for source in (original,module):
            self.exercise(source+"\n"+tests,count=4)
        self.exercise(module.replace("Count","count")+"\n"+tests,count=4,fault="ERROR: test_keyword")
        self.exercise(module.replace("Count < 0","Count <= 0")+"\n"+tests,count=4,fault="ERROR: test_zero")

    def test_client(self):
        a,b = reviewed(ROOT/"lessons/stage_03/client.md",
                       "2b166c900d0fdcb064dbdd38d24852f26b818cc3851b6b47527b4c2bd5950c7b")
        self.exercise(a,"https catalog.invalid 8443\nGET /books/7?view=short application/json\ncover")
        self.exercise(b,"201 /books/7\nMap\n204\nBay\n204 404")
        key, = reviewed(ROOT/"instructor/keys/s3_w8.md",
                        "2124a182a0998b26c7163a7454727c9bd56ac4990e252b876552fe03eb247148")
        self.exercise(key,count=3)
        self.exercise(b.split("send = service()")[0]+key.split("if __name__")[0]+
                      "\nprint(cycle(service()))", "('Map', 'Bay')")
        self.exercise(key.replace("or body is not None",""),count=3,fault="FAIL: test_stop")
        self.exercise(key.replace("item != {","False and item != {"),count=3,fault="FAIL: test_stop")

    def test_storage(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/storage.md",
                         "fa1248ef40d87a90dbfdaaad4b61b2bd22686c93abb93b0754dd8f668a7d26a3")
        self.exercise(a,"('Bay', 3)\n[('Hill', 3)]\nNone")
        self.exercise(b,"rolled back\n[('A', 2), ('B', 0)]")
        self.exercise(b.replace('("C",)', '("B",)'),"[('A', 1), ('B', 1)]")
        self.exercise(c,'{"event": "move complete", "job": "J7", "level": "INFO", "source": "meridian.stock"}\nJ7')
        key, = reviewed(ROOT/"instructor/keys/s3_w9.md",
                        "8e2f33c5838261d9fff73f5faec035cde7630a90fcb0ab7a9ef4529076c92a14")
        self.exercise(key,count=5)
        self.exercise(key.replace('db.execute("BEGIN")','pass'),count=5,fault="FAIL: test_rejections")
        self.exercise(key.replace('log.warning(', 'log.info('),count=5,fault="FAIL: test_rejections")

    def test_review(self):
        a, = reviewed(ROOT/"lessons/stage_03/review.md",
                      "1374585093f72d58a530c0160ff32064fdb4d63c2bbca9e2f3ad52ed8cefc7e0")
        self.exercise(a,"bool ready\nbool hold\nbool ready")
        self.exercise(a.replace("all(checks.values())","[v is True for v in checks.values()]"),
                      "list hold\nlist ready\nlist ready")
        key, = reviewed(ROOT/"instructor/keys/s3_w10.md",
                        "edd79c671ac40ecbd3b10d4814a670a356863d25fe17158030974aa184c87035")
        self.exercise(key,count=1)
        self.exercise(key.replace("is False","== False"),count=1,fault="FAIL: test_gate")

    def test_practice_map(self):
        import re
        guide = (ROOT/"lessons/stage_03/README.md").read_text()
        expected = [f"{s}.{i}" for s,n in enumerate([5,4,6,4,5,5,4],1) for i in range(1,n+1)]
        self.assertEqual(re.findall(r"^\| (\d+\.\d+) \|",guide,re.M), expected)
