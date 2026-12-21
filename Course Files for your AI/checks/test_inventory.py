"""Stage 2 portfolio checks. Only execute the reviewed instructor copy."""
import ast
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from tools.course_calendar import ROOT
from checks.private_material import needs_private_material

PACK = ROOT / "lessons/stage_02"
SOURCE = ROOT / "instructor/keys/stage_02_inventory.py"
HEADER = "Branch,ItemID,Quantity\n"


@needs_private_material
class InventoryTests(TestCase):
    def setUp(self):
        folder = TemporaryDirectory(dir=ROOT)
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        code = SOURCE.read_bytes()
        self.assertEqual(sha256(code).hexdigest(),
                         "fdd3480e3d3af90cbc4ec15f92c32bbbeb5a25dd593d8eca3db1e732be49180d")
        (self.base / "meridian_lib.py").write_bytes(code)
        self.source = self.base / "fictional input.csv"
        self.target = self.base / "new report.csv"

    def invoke(self, *args):
        return subprocess.run([sys.executable, "-B", "-I", "-S", *args],
                              cwd=self.base, capture_output=True, text=True, timeout=5)

    def cli(self, output=None, failure=None):
        path = output or self.target
        before = self.source.read_bytes() if self.source.exists() else None
        previous = path.read_bytes() if path.exists() else None
        result = self.invoke("meridian_lib.py", "--input", self.source.name,
                             "--output", str(path.relative_to(self.base)))
        self.assertEqual(self.source.read_bytes() if self.source.exists() else None, before)
        if failure:
            self.assertEqual(result.returncode, 2)
            self.assertIn(failure, result.stderr)
            self.assertEqual(result.stdout, "")
            for value in [self.source.name, path.name, "PRIVATE_ROW"]:
                self.assertNotIn(value, result.stderr)
            self.assertEqual(path.read_bytes() if path.exists() else None, previous)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
            self.assertTrue(path.is_file())
        return result.stdout

    def test_starter_structure_and_import(self):
        def signatures(path):
            return {node.name: [a.arg for a in node.args.args]
                    for node in ast.parse(path.read_text()).body if isinstance(node, ast.FunctionDef)}
        self.assertEqual(signatures(PACK / "meridian_lib.py"), signatures(SOURCE))
        ast.parse((PACK / "test_meridian_lib.py").read_text())
        result = self.invoke("-c", 'import sys; sys.path.insert(0, "."); import meridian_lib')
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))
        help_run = self.invoke("meridian_lib.py", "--help")
        self.assertEqual(help_run.returncode, 0)
        for flag in ["--input", "--output"]:
            self.assertIn(flag, help_run.stdout)
            self.assertEqual(self.invoke("meridian_lib.py", flag, "x").returncode, 2)

    def test_fixture(self):
        raw = (PACK / "inventory.csv").read_bytes()
        self.assertEqual(sha256(raw).hexdigest(),
                         "0b719ea29f285d1db28630064a1f1b61fd7a83043e45ac5b60b8ec9add7499e5")
        self.source.write_bytes(raw)
        self.assertEqual(self.cli(), "accepted=40 rejected=10 groups=32\n")
        with self.target.open(encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            self.assertEqual(next(reader), ["Branch", "ItemID", "Quantity"])
            actual = [(b, int(i), int(q)) for b, i, q in reader]
        groups = {
            "Bay, East": [(1,3),(2,6),(8,1),(10,7),(11,8),(15,10),(22,3),(30,1),(100,4)],
            "Main": [(1,4),(2,4),(5,0),(6,1),(7,4),(10,11),(11,3),(15,6),(22,9),(30,8),(100,1),(999999,999999)],
            "West": [(1,1),(2,0),(6,9),(7,20),(8,4),(10,9),(11,12),(15,1),(22,6),(30,2),(100,5)],
        }
        self.assertEqual(actual, [(b,i,n) for b in groups for i,n in groups[b]])
        self.assertEqual(sum(n for _,_,n in actual), 1000162)
        second = self.base / "other.csv"
        self.cli(second)
        self.assertEqual(second.read_bytes(), self.target.read_bytes())

    def test_normalization_and_sort(self):
        self.source.write_text(HEADER + 'West,2,0\nMain,10,3\nMain,002,1\n Main , 2 ,2\n"Bay, East",2,4\n')
        self.assertEqual(self.cli(), "accepted=5 rejected=0 groups=4\n")
        expected = HEADER + '"Bay, East",2,4\nMain,2,3\nMain,10,3\nWest,2,0\n'
        self.assertEqual(self.target.read_bytes(), expected.encode())

    def test_bad_rows_and_limits(self):
        bad = ["", "Main,1", "Main,1,2,3", "West,0,1", "West,1,-1", "main,1,0", "West,1,3.4",
               "Main,1,+5", "Main,1,1234567", "Main,1,1 0", "Main,1,１２", "Main,0000001,1",
               ",,bad", "West, ,1", "West,1,", "West,1,1_0"]
        self.source.write_text(HEADER + "\n".join(bad) + "\nWest,999999,999999\n" +
                               "West,999999,999999\n", encoding="utf-8")
        self.assertEqual(self.cli(), f"accepted=2 rejected={len(bad)} groups=1\n")
        self.assertEqual(self.target.read_text(), HEADER + "West,999999,1999998\n")

    def test_header_only_and_all_bad(self):
        for i, extra in enumerate(["", "bad\n"]):
            self.source.write_text(HEADER + extra)
            path = self.base / f"out{i}.csv"
            self.assertEqual(self.cli(path), f"accepted=0 rejected={i} groups=0\n")
            self.assertEqual(path.read_text(), HEADER)

    def test_read_failures(self):
        self.cli(failure="missing input")
        for data in [b"", b"ItemID,Branch,Quantity\n", b"PRIVATE_ROW\n", b"Branch,ItemID,Quantity,\n"]:
            self.source.write_bytes(data)
            self.cli(failure="invalid header")
        self.source.write_bytes(HEADER.encode() + b"Main,1,2\n"*1200 + b"PRIVATE_ROW,1,\xff")
        self.cli(failure="unreadable input")

    def test_preservation(self):
        self.source.write_text(HEADER + "Main,1,2\n")
        self.target.write_bytes(b"preserve previous report")
        self.cli(failure="output exists")
        self.cli(self.source, failure="output exists")
        self.cli(self.base / "absent" / "target.csv", failure="unwritable output")

    def test_permutation(self):
        rows = ["Main,7,12", "West,7,0", "Main,07,2", "bad", "West,7,3"]
        self.source.write_text(HEADER + "\n".join(rows))
        a = self.cli()
        self.source.write_text(HEADER + "\n".join(reversed(rows)))
        other = self.base / "reordered.csv"
        self.assertEqual(self.cli(other), a)
        self.assertEqual(self.target.read_bytes(), other.read_bytes())
