"""Check reviewed Stage 4 examples with synthetic data only."""
from unittest import TestCase

from checks.test_packs import reviewed, ROOT
from checks import test_s3_workshops as prior
from checks.private_material import needs_private_material


@needs_private_material
class SystemsChecks(TestCase):
    exercise = prior.WorkshopChecks.exercise

    def test_environments(self):
        example, = reviewed(ROOT/"lessons/stage_04/environments.md",
                            "6f68fd64e1540214a9a702babc2d533b0fd818dac9c4980c4f31c276b097f5b6")
        self.exercise(example + '\ninventory[2].remove("B")\nprint(choose(inventory, {"A", "B"}))',
                      "(2, 3)\n(2, 2)\nNone")
        key, = reviewed(ROOT/"instructor/keys/s4_w1.md",
                        "688c43457f948686e47d71382444638f16fa47a92970180235f251f846cf9f8a")
        self.exercise(key, count=4)
        self.exercise(key.replace('runtime == {"A": 312, "B": 311}[target]', 'True'),
                      count=4, fault='FAIL: test_withdraw')

    def test_releases(self):
        example, = reviewed(ROOT/"lessons/stage_04/releases.md",
                            "450d674ac0a9f53b9ca76eb2f832b6a9d786d3e48df5382a5f0ecdbbfa02e10d")
        self.exercise(example + '\nprint(gate(sample, approved, approved, "notice/release", "pypi"))',
                      "True\nFalse\nFalse")
        key, = reviewed(ROOT/"instructor/keys/s4_w2.md",
                        "4bf64e112033c0e4ab9e7e8878f6fd91a88e69187fe439e19b1b712acb861bfc")
        self.exercise(key, count=3)
        self.exercise(key.replace('revision == "N7"', 'True'), count=3, fault='FAIL: test_pair')
        self.exercise(key.replace('tested == signed', 'tested'), count=3,
                      fault='FAIL: test_signature_subject')

    def test_diagnostics(self):
        shared, trace, profile, memory = reviewed(ROOT/"lessons/stage_04/diagnostics.md",
                            "dad932a4d075e1e195cac5a91c8089299724b7a151e2c7b74e5d0c2d11752d96")
        self.exercise(shared, "{'E': [2, 5, 4], 'W': [2, 5, 4]}", modern=True)
        self.exercise(trace, "[('total', 2), ('total', 1)]", modern=True)
        self.exercise(profile, "[11, 11, 11]\n3", modern=True)
        self.exercise(memory, "True\nTrue", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w3.md",
                        "9a8f4949128f223bbd5c9d62893ec8fc04ec831e64f7ea13eef6234cf53c1b7a")
        self.exercise(key, count=3)
        self.exercise(key.replace('list(batches["red"])', 'batches["red"]'),
                      count=3, fault='FAIL: test_retry')
        self.exercise(key.replace('{key: [] for key in ("E", "W")}', 'dict.fromkeys("EW", [])'),
                      count=3, fault='FAIL: test_groups')

    def test_catalog(self):
        shelf, measure, scope, module = reviewed(ROOT/"lessons/stage_04/catalog.md",
                            "b6f14dd59260bbe5a4583ef4dd32b828d26ed01a261fa5ad00815e64cbea79cc")
        self.exercise(shelf, "S065 41 b'SA'\nFalse member_descriptor", modern=True)
        self.exercise("import io, contextlib\ns = io.StringIO()\nwith contextlib.redirect_stdout(s):\n"
                      + "\n".join("    "+line for line in measure.splitlines())
                      + '\nflags, first, second = s.getvalue().splitlines()\nprint(flags)'
                        '\nfor row in (first, second):\n    name, values = row.split(" ", 1)\n    live, peak, elapsed = values.strip("()").split(", ")'
                        '\n    assert 0 < int(live) <= int(peak) and float(elapsed) >= 0\n    print(name)',
                      "[True, False, True, False]\nFlexible\nCompact", modern=True)
        self.exercise(scope, "('S065', 'west', 'catalog', 4)")
        self.exercise(module, "['parse'] False 0\n17 18 1")
        key, = reviewed(ROOT/"instructor/keys/s4_w4.md",
                        "e79dbb07b1a82d8ebf5e7b988de4e5bf7e192068f62fcf3be1d64e8ec50c7fb4")
        self.exercise(key, count=4, modern=True)
        self.exercise(key.replace('archive.Ticket = Ticket', 'pass'),
                      count=4, fault='FAIL: test_api', modern=True)
        self.exercise(key.replace('type(self.code) is not int', 'not isinstance(self.code, int)'),
                      count=4, fault='FAIL: test_limits', modern=True)

    def test_plugins(self):
        contract, order, lifecycle = reviewed(ROOT/"lessons/stage_04/plugins.md",
                            "53f4e3fc756d1b7f5ceaa802fcec00394bcbcd2584c712cd9db841441e7d13b9")
        self.exercise(contract, "True False\nTrue\nfailed\nfailed", modern=True)
        self.exercise(order, "['Print', 'Stamp', 'Border', 'Base', 'object']\n['stamp', 'border', 'receipt']")
        self.exercise(lifecycle, "['prepare', 'body', 'meta new', 'subclass', 'meta init', 'decorator'] 1\n"
                      "['instance new', 'instance init']", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w5.md",
                        "71affe6f0f44196e3ff424119467422ded777107acf85afd96aa6e18d5cb5ea2")
        self.exercise(key, count=4)
        self.exercise(key.replace('and key not in registry', ''),
                      count=4, fault='FAIL: test_preserve')
        self.exercise(key.replace('and key.isascii()', ''),
                      count=4, fault='FAIL: test_keys')

    def test_patterns(self):
        creation, issue, status = reviewed(ROOT/"lessons/stage_04/patterns.md",
                            "2a77f09fcbd3169acf23e900e9418f1c9721f8fd35641ecb20808779246b98a6")
        self.exercise(creation, "True False\nMW-007 XW-007")
        self.exercise(issue + """
try:
    Issue("A", 8).execute(desk)
except ValueError:
    print(len(desk.history))
print(Issue("B", 7).execute(desk), len(printer.jobs))
""", "[True, False]\n[('A', 'Receipt 007')] [('A', True), ('A', False)]\n2\nTrue 2")
        self.exercise(status, "Status = waiting\nStatus = printed\nStatus = printed\n['printed']")
        self.exercise(status.replace("ticket.phase = Printed()", "Printed()"),
                      "Status = waiting\nStatus = waiting\nStatus = waiting\n['waiting', 'waiting']")
        key, = reviewed(ROOT/"instructor/keys/s4_w6.md",
                        "81d4da5ad3641233a9cceb35c9cb634d8aab76ca5433ad443d4332861a54fa0f")
        self.exercise(key, count=3)
        self.exercise(key.replace("if current == target:", "if False:"),
                      count=3, fault='FAIL: test_replay')
        self.exercise(key.replace('self.records = {}', 'self.records = shared').replace(
                      'class Desk:', 'shared = {}\nclass Desk:').replace(
                      'def setUp(self):', 'def setUp(self):\n        shared.clear()'),
                      count=3, fault='FAIL: test_isolation')

    def test_streams(self):
        pair, runs, binding, cache = reviewed(ROOT/"lessons/stage_04/streams.md",
                            "16f4d0aebf5e7b527fd52b52db86caec7eb27e9dda60a9a6f61c9aee330b9bd6")
        self.exercise(pair, "0\n1\n1\n('batch', 11)\n['skipped', 'pair closed', 'desk closed']")
        start = pair.split('print(stream.throw')[0]
        self.exercise(start + 'stream.close()\nstream.close()\nprint(events)',
                      "0\n1\n['pair closed', 'desk closed']")
        self.exercise(start + 'try:\n    stream.throw(ValueError("bad reading"))\nexcept ValueError:\n    print(events)',
                      "0\n1\n['pair closed', 'desk closed']")
        self.exercise(runs, "[('E', 6), ('W', 6), ('E', 5)]\n[]\n[('E', 11), ('W', 6)]\n[6, 10, 12, 17]")
        self.exercise(binding, "[15, 15]\n[10, 15]\n10 10\n18")
        self.exercise(cache, "3 3 3\n2 4 2")
        key, = reviewed(ROOT/"instructor/keys/s4_w7.md",
                        "4018495dbcea20c0fc46b9e0026b1ebbe77296a654ecfbb5397c5a6fb159cd46")
        self.exercise(key, count=4)
        self.exercise(key.replace("totals.get(branch, 0) + weight", "weight"),
                      count=4, fault='FAIL: test_batches')
        self.exercise(key.replace('sorted(totals.items())', 'list(totals.items())'),
                      count=4, fault='FAIL: test_order')

    def test_defense(self):
        records, tags = reviewed(ROOT/"lessons/stage_04/defense.md",
                            "d0e7882750ab3c870490a0d34109be6914975435c90787e1719e3ad3cc5b05f2")
        self.exercise(records + """
for raw in (b'{"branch":"East","count":7,"count":8}', b'{"branch":"West","count":true}',
            b'{"branch":"East","count":501}', b'{"branch":"East"}',
            b'{"branch":"East","count":1}' + b' ' * 128):
    try:
        read_count(raw)
    except ValueError:
        continue
    raise AssertionError("accepted invalid record")
""", "7", modern=True)
        begin, transaction = records.split("    with db:")
        transaction = "    with db:" + transaction.split("    print(")[0].replace('"count":0', '"count":501')
        self.exercise(begin + "    try:\n" + "\n".join("    "+s for s in transaction.splitlines())
                      + "\n    except ValueError:\n        print(db.execute('SELECT COUNT(*) FROM arrivals').fetchone()[0])",
                      "0", modern=True)
        self.exercise(tags, "True False False")
        key, = reviewed(ROOT/"instructor/keys/s4_w8.md",
                        "ecff07c07de6c1af33ede8747caaefd655fbf4786720ae58a511e41c325f803b")
        self.exercise(key, count=4)
        self.exercise(key.replace('report["checked"] == inventory', 'report["checked"] <= inventory'),
                      count=4, fault='FAIL: test_coverage')
        self.exercise(key.replace('and all(', 'and any('), count=4, fault='FAIL: test_flags')

    def test_workers(self):
        import os
        import sys
        import subprocess
        from tempfile import TemporaryDirectory
        threads, processes, tasks = reviewed(ROOT/"lessons/stage_04/workers.md",
                            "1ef160064daa7c471ba80f3c30869d492bcca782099caa263baf222ba32b29be")
        self.exercise(threads, "({'E': 5, 'W': 4}, [('E', 2), ('E', 3), ('W', 4)])\n['WEST', 'EAST']")
        exe = sys.executable if sys.version_info >= (3, 12) else os.environ.get("COURSE_PY312")
        if not exe:
            self.skipTest("Set COURSE_PY312 to a Python 3.12 interpreter")
        with TemporaryDirectory(dir=ROOT) as folder:
            script = ROOT / folder / "totals_demo.py"
            script.write_text(processes)
            result = subprocess.run([exe, "-I", "-B", "-S", str(script)],
                                    cwd=folder, capture_output=True, text=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "('E', 13) 1\n[13, 16]")
            self.assertFalse(result.stderr)
        self.exercise(tasks, "['e', 'timeout', 'n']", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w9.md",
                        "d9b357b8a706cde5bb90971ed2daee1ae68ee16ced0cc76fad582d87e2d31887")
        self.exercise(key, count=4)
        self.exercise(key.replace('if pending:', 'if False:'), count=4, fault='FAIL: test_end')
        self.exercise(key.replace('pending[1] != 58', 'False'), count=4, fault='FAIL: test_invalid')

    def test_service(self):
        middleware, context = reviewed(ROOT/"lessons/stage_04/service.md",
                            "d8ec043b62fbd9bc37215925b3296f9fbbf605902a20dcff4aa7b88193e66639")
        expected = "\n".join(repr(([(b"set-cookie", b"a=1"), (b"set-cookie", b"b=2"),
                                   (b"x-request-id", code)], code, b"outside")) for code in (b"E1", b"W2"))
        self.exercise(middleware, expected, modern=True)
        self.exercise(context, "East outside\noutside\nWest", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w10.md",
                        "98ef803252cfab2db9bc41e5930b0d57ce3d5a5271d8cef3e1549fc42dd1529c")
        suite = middleware.split("asyncio.run(main())")[0] + key
        self.exercise(suite, count=3, modern=True)
        self.exercise(suite.replace('current.reset(token)', 'pass', 1),
                      count=3, fault='FAIL: test_restore', modern=True)
        self.exercise(suite.replace('if k.lower() != b"x-request-id"', 'if True'),
                      count=3, fault='FAIL: test_headers', modern=True)
