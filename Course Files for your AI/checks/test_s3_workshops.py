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
                           "1ad49acbb6b93783dfeef9d52eb30f8eb11d95b47b3c8cc6404cae66a28ac443")
        self.exercise(a,"2 of 5 3 A\nTrue Cart\nC 3 of 5")
        self.exercise(b,"Rare a2 1 0\nTrue False False")
        self.exercise(c,"['Shelf'] label 0\n#BAY 1")
        self.exercise(c.replace('@Count\n@prefix("#")','@prefix("#")\n@Count')
                      + '\nlabel("map")\nprint(label.calls,label.__wrapped__.calls)',
                      "['Shelf'] label 0\n#BAY 0\n0 2")
        self.exercise(d,"_held 2 5 local\nFalse 99")
        key, = reviewed(ROOT/"instructor/keys/s3_w1.md",
                        "c0f6e647960af00be9eb6927004eadc00b5b9b3376cb817209b5c953c3aa8c52")
        self.exercise(key,count=5)
        self.exercise(key.replace("return cls(codes, limit)", "return Crate(codes, limit)"),
                      count=5,fault="FAIL: test_operations")
        self.exercise(key.replace("type(value) is not int","not isinstance(value, int)"),
                      count=5,fault="FAIL: test_storage")

    def test_errors(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/errors.md",
                           "5e8326e1d00bf772dd292bccef2e829a02bd8718bf0bd289034a253be7f20c79")
        self.exercise(a,"['report']\ncopies=7")
        self.exercise(b,"True True\nForm True\n('Form', 4) ('Branch', 1)")
        self.exercise(c,"implicit ValueError NoneType False\ninvalid count row 4 parse\n"
                      "explicit ValueError ValueError True\ninvalid count row 4 parse\n"
                      "hidden ValueError NoneType True\ninvalid count row 4 parse",modern=True)
        self.exercise(d,"batch ['digits', 'negative']\n['row 2']\n['shape']\nbatch ['branch']",modern=True)
        key, = reviewed(ROOT/"instructor/keys/s3_w2.md",
                        "9c159f88a4cd7ca63960d33a1e94b4221514e2527b43372a87bcb30635847a89")
        self.exercise(key,count=5,modern=True)
        self.exercise(key.replace("from exc","from None"), count=5, fault="FAIL: test_mixed",modern=True)
        self.exercise(key.replace("enumerate(values, 1)","enumerate(values, 0)"),
                      count=5,fault="FAIL: test_mixed",modern=True)

    def test_snapshots(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/snapshots.md",
                         "548815ac841e9eaf25041370652cf0570ccc0ebdf369ad1383750861383ce10b")
        self.exercise(a, "True False True\nTrue\n['map', 'river'] ['map']\n['map', 'river'] ['hill']")
        self.exercise(b, "True ('A1', 'B2')\nTrue False")
        self.exercise(c, "['A']\n['A', 'C']")
        self.exercise(c.replace('flag="c"', 'flag="c", writeback=True'), "['A', 'B']\n['A', 'B', 'C']")
        key, = reviewed(ROOT/"instructor/keys/s3_w3.md",
                        "d0f832794092bdbd1aae42ab670fcfa73ce30d8c11ad6ae939be1afa10b2f121")
        self.exercise(key,count=4)
        self.exercise(key.replace("copy.deepcopy","copy.copy"),count=4,fault="FAIL: test_graph")
        self.exercise(key.replace('db["views"] = work','pass'),count=4,fault="FAIL: test_archive")

    def test_exchange(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/exchange.md",
                         "6b0fe745979de4e13fa69e4670957b44ce8a584937ab20f5ef379f7f51af7778")
        self.exercise(a, '07;"Lake; East";3\n' + "['07', 'Lake; East', '3'] str\n['title,code,copies', 'Lake; East,07,3']")
        self.exercise(b, '{"code": "07", "copies": 3, "tags": ["map", "east"], "open": true, "note": null}\nlist False\n07 int')
        self.exercise(c, "True\n07 3 Map & Bay II")
        key, = reviewed(ROOT/"instructor/keys/s3_w4.md",
                        "ac011f419a1df9ef41497a7f52e0ceab66bcb54572bcd4672b70c93444e1d5d0")
        self.exercise(key,count=2)
        self.exercise(key.replace('int(row["copies"])','row["copies"]'),count=2,fault="FAIL: test_special")
        self.exercise(key.replace('findall(q + "book")','findall("book")'),count=2,fault="FAIL: test_special")

    def test_models(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/models.md",
                           "71619867c152f4dad47dfa3af02886595a8a0da24f41f0955ab123f17758f624")
        self.exercise(a,"07 4 8\n44")
        self.exercise(b,"Shelf(code='07', width=10, usable=8) True\ncm False\nblocked",modern=True)
        self.exercise(c,"closed ValueError\nmissing count True")
        self.exercise(d,"East\nTrue\ncaught\nTrue")
        key, = reviewed(ROOT/"instructor/keys/s3_w5.md",
                        "bc9b299691c91be837878eeb12df0a8663dc9535ff1e5c2d99a6ed5d65306be2")
        self.exercise(key,count=4,modern=True)
        self.exercise(key.replace("return False","return True"),count=4,fault="FAIL: test_failure",modern=True)
        self.exercise(key.replace("type(self.held) is not int","not isinstance(self.held, int)"),
                      count=4,fault="FAIL: test_bounds",modern=True)

    def test_text(self):
        a,b,c,d = reviewed(ROOT/"lessons/stage_03/text.md",
                           "96dfb060fc24b68c0e4bd97dce816e748832123ee24e35485d624c0ea7975000")
        self.exercise(a, "['bay', 'map'] ['review']\n3 2\nA",modern=True)
        self.exercise(b, "['BK-07', 'CD-12', 'BK-07']\n['07', '12', '07']\n"
                      "[('BK', '07'), ('CD', '12'), ('BK', '07')]\n"
                      "[('07', (0, 5)), ('12', (6, 11)), ('07', (12, 17))]")
        self.exercise(c,"n=7 0008\n007 copies\n007 007 7")
        self.exercise(d,"Title Bay & <Map> $shelf\n<p>Title Bay &amp; &lt;Map&gt; $shelf</p>")
        key, = reviewed(ROOT/"instructor/keys/s3_w6.md",
                        "984b8096cd69bdb1b2719097b434e4574c50840a35e16da10c397e9dde711361")
        self.exercise(key,count=4,modern=True)
        self.exercise(key.replace("TOKEN.fullmatch","TOKEN.match"),count=4,fault="FAIL: test_invalid",modern=True)
        self.exercise(key.replace("html.escape(self.title)","self.title"),count=4,fault="FAIL: test_text",modern=True)

    def test_quality(self):
        import re
        path = ROOT/"lessons/stage_03/quality.md"
        a,b = reviewed(path,"d4ba2bedf5df07d0194c9742f432e9a14c2d338d092cbbae6bdfc14411007881")
        self.exercise(a,"Represent a label for a single branch.\nReturn the branch name for a routing slip.\nMain")
        self.exercise(b,"empty\nready")
        module,tests = reviewed(ROOT/"instructor/keys/s3_w7.md",
                                "2a76d43d0d453e802f40f15f6f6574a34836f7db2f5c581093590737b9704078")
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
                       "566964949ff9281aab1a80abcd5ce80fd56bd86fe6d835a84ccca642dc274d49")
        self.exercise(a,"https catalog.invalid 8443\nGET /books/7?view=short application/json\ncover")
        self.exercise(b,"201 /books/7\nMap\n204\nBay\n204 404")
        key, = reviewed(ROOT/"instructor/keys/s3_w8.md",
                        "854b652256d345858b5bc185d8d056e622fa2f6c86e5e7273d6e3ffdc474f4f7")
        self.exercise(key,count=3)
        self.exercise(b.split("send = service()")[0]+key.split("if __name__")[0]+
                      "\nprint(cycle(service()))", "('Map', 'Bay')")
        self.exercise(key.replace("or body is not None",""),count=3,fault="FAIL: test_stop")
        self.exercise(key.replace("item != {","False and item != {"),count=3,fault="FAIL: test_stop")

    def test_storage(self):
        a,b,c = reviewed(ROOT/"lessons/stage_03/storage.md",
                         "57d78f3366ba79a0c02cf9e463685b4c8d406cb712996537c6754851b092d5db")
        self.exercise(a,"('Bay', 3)\n[('Hill', 3)]\nNone")
        self.exercise(b,"rolled back\n[('A', 2), ('B', 0)]")
        self.exercise(b.replace('("C",)', '("B",)'),"[('A', 1), ('B', 1)]")
        self.exercise(c,'{"event": "move complete", "job": "J7", "level": "INFO", "source": "meridian.stock"}\nJ7')
        key, = reviewed(ROOT/"instructor/keys/s3_w9.md",
                        "695a09d9cc3436e1979389c1224338eba549ad72ed4640a2bd70cbdf883bdc44")
        self.exercise(key,count=5)
        self.exercise(key.replace('db.execute("BEGIN")','pass'),count=5,fault="FAIL: test_rejections")
        self.exercise(key.replace('log.warning(', 'log.info('),count=5,fault="FAIL: test_rejections")

    def test_review(self):
        a, = reviewed(ROOT/"lessons/stage_03/review.md",
                      "4a02bb57aa05dacfeb3441f44dc145132874e83cbdbcf418b8d4d54a63d0f6e3")
        self.exercise(a,"bool ready\nbool hold\nbool ready")
        self.exercise(a.replace("all(checks.values())","[v is True for v in checks.values()]"),
                      "list hold\nlist ready\nlist ready")
        key, = reviewed(ROOT/"instructor/keys/s3_w10.md",
                        "9b13f3623155d583739814939c5680f71753d0e8fd5abb9cde716d162c3b786d")
        self.exercise(key,count=1)
        self.exercise(key.replace("is False","== False"),count=1,fault="FAIL: test_gate")

    def test_practice_map(self):
        import re
        guide = (ROOT/"lessons/stage_03/README.md").read_text()
        expected = [f"{s}.{i}" for s,n in enumerate([5,4,6,4,5,5,4],1) for i in range(1,n+1)]
        self.assertEqual(re.findall(r"^\| (\d+\.\d+) \|",guide,re.M), expected)
