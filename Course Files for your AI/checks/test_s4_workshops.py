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
                            "0f4f24bfab7d8403bb01121184e29df4720202862a60f7d1c088b5f8b08c7fc2")
        self.exercise(example + '\ninventory[2].remove("B")\nprint(choose(inventory, {"A", "B"}))',
                      "(2, 3)\n(2, 2)\nNone")
        key, = reviewed(ROOT/"instructor/keys/s4_w1.md",
                        "2547e63ed68ce9fc0c15628dec27ac763bcc986af1b4385dae7616c6e6304dc2")
        self.exercise(key, count=4)
        self.exercise(key.replace('runtime == {"A": 312, "B": 311}[target]', 'True'),
                      count=4, fault='FAIL: test_withdraw')

    def test_releases(self):
        example, = reviewed(ROOT/"lessons/stage_04/releases.md",
                            "014963543c1c96b6fa0013860f35a31ad83c59adab567b8fca7595019f52fd3c")
        self.exercise(example + '\nprint(gate(sample, approved, approved, "notice/release", "pypi"))',
                      "True\nFalse\nFalse")
        key, = reviewed(ROOT/"instructor/keys/s4_w2.md",
                        "01bdff85259c7353313f7ec62be18448a6fca7a279e1544e406447a580c5e9b7")
        self.exercise(key, count=3)
        self.exercise(key.replace('revision == "N7"', 'True'), count=3, fault='FAIL: test_pair')
        self.exercise(key.replace('tested == signed', 'tested'), count=3,
                      fault='FAIL: test_signature_subject')

    def test_diagnostics(self):
        shared, trace, profile, memory = reviewed(ROOT/"lessons/stage_04/diagnostics.md",
                            "6a4b854fe7987737f06f57d7aea09e6ebe3d51bda9c01bd9f677e0ad3f2fdec6")
        self.exercise(shared, "{'E': [2, 5, 4], 'W': [2, 5, 4]}", modern=True)
        self.exercise(trace, "[('total', 2), ('total', 1)]", modern=True)
        self.exercise(profile, "[11, 11, 11]\n3", modern=True)
        self.exercise(memory, "True\nTrue", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w3.md",
                        "def41328b90a9889380c9b0610127d44f430cda5efe9c63fc8f287deba5cfb78")
        self.exercise(key, count=3)
        self.exercise(key.replace('list(batches["red"])', 'batches["red"]'),
                      count=3, fault='FAIL: test_retry')
        self.exercise(key.replace('{key: [] for key in ("E", "W")}', 'dict.fromkeys("EW", [])'),
                      count=3, fault='FAIL: test_groups')

    def test_catalog(self):
        shelf, measure, scope, module = reviewed(ROOT/"lessons/stage_04/catalog.md",
                            "2142f8b21eadcd7fabf9e80b3bdc546886d84933b4f7d26b885aac30c5c031a1")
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
                        "71dd174e3f7ec3ea90e28368e2c79bd3f25908b3a8b57cc0c78cc1c63bf78f34")
        self.exercise(key, count=4, modern=True)
        self.exercise(key.replace('archive.Ticket = Ticket', 'pass'),
                      count=4, fault='FAIL: test_api', modern=True)
        self.exercise(key.replace('type(self.code) is not int', 'not isinstance(self.code, int)'),
                      count=4, fault='FAIL: test_limits', modern=True)

    def test_plugins(self):
        contract, order, lifecycle = reviewed(ROOT/"lessons/stage_04/plugins.md",
                            "9c5ad4ce7426de438ca08d6da61cb1c738156fcc7851592d0a82dedd26e2377a")
        self.exercise(contract, "True False\nTrue\nfailed\nfailed", modern=True)
        self.exercise(order, "['Print', 'Stamp', 'Border', 'Base', 'object']\n['stamp', 'border', 'receipt']")
        self.exercise(lifecycle, "['prepare', 'body', 'meta new', 'subclass', 'meta init', 'decorator'] 1\n"
                      "['instance new', 'instance init']", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w5.md",
                        "20c510965082149e0d83d8197b3c4ec58779e7c0364e9fad5d356a7ba690f9a1")
        self.exercise(key, count=4)
        self.exercise(key.replace('and key not in registry', ''),
                      count=4, fault='FAIL: test_preserve')
        self.exercise(key.replace('and key.isascii()', ''),
                      count=4, fault='FAIL: test_keys')

    def test_patterns(self):
        creation, issue, status = reviewed(ROOT/"lessons/stage_04/patterns.md",
                            "d7496ee00212a8ca903fbf1900f205e0aa0ab6c65e85b4d34e607b0c78a8aa8e")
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
                        "d989195fef352e41f072d80884655ad49f0bd2c14611a77c3232530de8b05970")
        self.exercise(key, count=3)
        self.exercise(key.replace("if current == target:", "if False:"),
                      count=3, fault='FAIL: test_replay')
        self.exercise(key.replace('self.records = {}', 'self.records = shared').replace(
                      'class Desk:', 'shared = {}\nclass Desk:').replace(
                      'def setUp(self):', 'def setUp(self):\n        shared.clear()'),
                      count=3, fault='FAIL: test_isolation')

    def test_streams(self):
        pair, runs, binding, cache = reviewed(ROOT/"lessons/stage_04/streams.md",
                            "d6c5ab078348ce71d88390826447763367ab0d5dba880d03dc4af6c1f8fa80ce")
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
                        "00b2bffb669768159ab826bfe21739cc0538ffe4002795daf53c1c226a3dbb7f")
        self.exercise(key, count=4)
        self.exercise(key.replace("totals.get(branch, 0) + weight", "weight"),
                      count=4, fault='FAIL: test_batches')
        self.exercise(key.replace('sorted(totals.items())', 'list(totals.items())'),
                      count=4, fault='FAIL: test_order')

    def test_defense(self):
        records, tags = reviewed(ROOT/"lessons/stage_04/defense.md",
                            "a676e0bc21b06626c16ba532a394e40d15833f79b740bac8f3eaac7f5e8eba3d")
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
                        "fc13a665f02da6abcf8182600d0d322eb2caba58f0bf362e6a49199ca8dc29d2")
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
                            "60ac0684dbba4ce14ec0a88a9dc6e569d22f7a9c1bc1f530f5518c6e893f19cd")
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
                        "103587ea18f59df738126694cea73012ad69718e8a1f895a1ebee16a7a3689f9")
        self.exercise(key, count=4)
        self.exercise(key.replace('if pending:', 'if False:'), count=4, fault='FAIL: test_end')
        self.exercise(key.replace('pending[1] != 58', 'False'), count=4, fault='FAIL: test_invalid')

    def test_service(self):
        middleware, context = reviewed(ROOT/"lessons/stage_04/service.md",
                            "2575d33bcd0b06513329a95ec882a4473c1ec2df7bc46579efb687761ef8c1a4")
        expected = "\n".join(repr(([(b"set-cookie", b"a=1"), (b"set-cookie", b"b=2"),
                                   (b"x-request-id", code)], code, b"outside")) for code in (b"E1", b"W2"))
        self.exercise(middleware, expected, modern=True)
        self.exercise(context, "East outside\noutside\nWest", modern=True)
        key, = reviewed(ROOT/"instructor/keys/s4_w10.md",
                        "c1d721876ca570635c714288ff2481c360748cc44559ee237e54dbde21e8229f")
        suite = middleware.split("asyncio.run(main())")[0] + key
        self.exercise(suite, count=3, modern=True)
        self.exercise(suite.replace('current.reset(token)', 'pass', 1),
                      count=3, fault='FAIL: test_restore', modern=True)
        self.exercise(suite.replace('if k.lower() != b"x-request-id"', 'if True'),
                      count=3, fault='FAIL: test_headers', modern=True)
