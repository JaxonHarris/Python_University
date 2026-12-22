"""Every solution in instructor/solutions/ works and uses only Python the student has met.

A homework solution runs through the hidden tests of its key, or through the cases below when the
key has none. A lab solution replaces the same code in the worked lab, which must then still pass
the lab's own checker. `python3 checks/test_solutions.py HW-009 LAB-06` checks only those items.
"""
from argparse import ArgumentParser
import ast
import builtins
from collections import Counter, defaultdict, deque
from collections.abc import Generator
import copy
from datetime import date, timedelta
from decimal import Decimal
from fractions import Fraction
from functools import cache
from html import unescape
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
import build_dashboard

LAST_LESSON = 147
# Explained in a starter or its hints, before the lesson that uses it.
EXPLAINED = {'HW-002': {'round()'}, 'HW-003': {'Subscript'}, 'HW-042': {'object(return_value=)'}}

ROSTER = 'meter 6, sector 4, online\npump 9, sector 1, offline\ngate 2, sector 4, online\n'
# Homework that prints its answers: what is typed or read, and the last lines it must print.
PRINTS = {
    'HW-001': [(typed, [line]) for typed, line in build_dashboard.PROGRAM_CHECKS['HW-001']],
    'HW-002': [([], ['6.0', '31.96', '32', 'Mira Lane', 'Lane, Mira', '3.3333333333333335', '3', '1', '2 1', '20 10'])],
    'HW-003': [(['abc', '10'], ['B', 'True', 'False', 'True', 'True', 'False', 'True', 'True', 'no name', '1', '10'])],
    'HW-004': [([], ['ASSIGNED: Alice -> Morning', 'SKIPPED: UnknownUser', 'ASSIGNED: Bob -> Night', 'SKIPPED: Frank',
                     'ASSIGNED: Diana -> Morning', 'Assigned: 3', 'Skipped: 2'])],
}
# The same homework with other data: (text in the solution, its replacement, typed, last lines).
CHANGED = {
    'HW-002': [('a = 1\nb = 2', 'a = 8\nb = 5', [], ['5 8', '20 10'])],
    'HW-003': [('score = 82', 'score = 95', ['7'], ['A', 'True', 'False', 'True', 'True', 'False', 'True', 'True', 'no name', '0', '7']),
               ('score = 82', 'score = 79', ['', '-1', '5'], ['C', 'True', 'False', 'True', 'True', 'False', 'True', 'True', 'no name', '2', '5']),
               ('score = 82', 'score = 90', ['7'], ['A', 'True', 'False', 'True', 'True', 'False', 'True', 'True', 'no name', '0', '7']),
               ('name = ""', 'name = "Ada"', ['7'], ['A', '0', '7'])],
    'HW-004': [('["Alice", "UnknownUser", "Bob", "Frank", "Diana"]', '[]', [], ['Assigned: 0', 'Skipped: 0']),
               ('["Alice", "UnknownUser", "Bob", "Frank", "Diana"]', '["Frank", "Bob", "Bob"]', [],
                ['SKIPPED: Frank', 'ASSIGNED: Bob -> Night', 'ASSIGNED: Bob -> Night', 'Assigned: 2', 'Skipped: 1'])],
}
# Homework with functions but no hidden tests: each call must give what the reference code in the key gives.
CALLS = {
    'HW-007': [('lines = ROSTER.splitlines(keepends=True)',
                ['process_line(lines[0])', 'process_line("  pump 9, sector 1, offline ")', 'count_offline(lines)', 'count_offline([])',
                 'build_report(lines)', 'build_report([])', 'lines'])],
    'HW-008': [('rows = [("R3", "West"), ("R8", "East"), ("R3", "West")]\nlate = ("R6", "West")',
                ['preview(rows, late)', 'rows', 'preview([], late)', 'branch_ids(preview(rows, late), "West")', 'branch_ids(rows, "North")',
                 'distinct_count(["R3", "R3", "R6"])', 'distinct_count([])', 'preview(rows, late) is rows'])],
    'HW-009': [('rows = [("Oak", 4), ("Lake", 0), ("Oak", 3), ("Elm", 7), ("Lake", 1)]\ntotals = total_by_site(rows)',
                ['list(totals.items())', 'rows', 'busy_sites(totals, 7)', 'list(below_target(totals, 7).items())', 'busy_sites(totals, 0)',
                 'below_target(totals, 0)', 'total_by_site([("Bay", 0)])', 'below_target({"Bay": 0}, 7)', 'total_by_site([])',
                 'busy_sites({}, 7)', 'totals'])],
    'HW-010': [('scans = [42, 17, 42, 8, 23]',
                ['%s(%s, %d)' % (f, ids, target) for f in ('first_scan', 'last_scan') for ids in ('scans', '[]', '[42]')
                 for target in (42, 17, 23, 99)]+['scans'])],
    'HW-011': [('requests = [("Z2", 3), ("P7", 5), ("A1", 3), ("B4", 1)]\ntied = [("Z", 2), ("A", 2), ("M", 2)]\ndays = [5, 3, 3, 1]',
                ['wait_key(("Z2", 3))', 'service_view(requests)', 'requests', 'service_view(tied)', 'service_view([])',
                 'service_view(requests) is requests', 'initial_wait(days, 0)', 'initial_wait(days, 2)', 'initial_wait(days, 4)', 'days'])],
    'HW-012': [('bay, hill = Room("Bay"), Room("Hill")',
                ['(bay.%s(), bay.reserved, bay.label, hill.%s(), hill.reserved)' % pair for pair in
                 [('reserve', 'release'), ('reserve', 'reserve'), ('release', 'reserve'), ('release', 'release')]])],
    'HW-013': [('blue, gold = TaggedBin("Blue"), TaggedBin("Gold")',
                ['blue.add(" A1 ")', 'blue.add("  ")', 'blue.add("A1")', 'str(blue)', 'len(blue)', 'blue.tags', 'blue.label',
                 'str(gold)', 'gold.tags', 'isinstance(blue, Bin)', 'len(gold)'])],
    'HW-014': [('', ['spare_spaces(%d, %d)' % pair for pair in
                     [(13, 6), (0, 6), (6, 6), (7, 6), (7, 4), (1, 1), (-1, 6), (5, 0), (5, -2), (12, 5)]]
                + ['main(["7"])', 'main(["7", "--capacity", "4"])', 'main(["0"])', 'main(["7", "--capacity", "0"])', 'main(["-3"])'])],
}
# Homework that reads and writes files: the files before, and the files it must leave.
FILES = {
    'HW-007': [({'roster.txt': ROSTER}, {'roster.txt': ROSTER, 'roster_report.txt':
                ROSTER.replace('pump 9', 'OFFLINE: pump 9')+'total offline: 1\n'}),
               ({'roster.txt': ROSTER.replace('offline', 'online')}, {'roster.txt': ROSTER.replace('offline', 'online'),
                'roster_report.txt': ROSTER.replace('offline', 'online')+'total offline: 0\n'})],
}
# Homework that asks for tests only: mistakes in the given code that the tests must find.
MISTAKES = {
    'HW-042': [('return "unknown"', 'return "full"'), ('except TimeoutError', 'except Exception'), ('else "full"', 'else "space"'),
               ('source.read(code)', 'source.read("Hill")'), ('free = source.read(code)', 'free = source.read(code) + source.read(code)')],
}


def read(path):
    return path.read_text(encoding='utf-8')


def definitions(code):
    """The functions and classes of a program, by name."""
    return {node.name: node for node in ast.parse(code).body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}


# ---------------------------------------------------------------- what the lessons have taught
STATEMENTS = (ast.While, ast.For, ast.If, ast.Try, ast.With, ast.FunctionDef, ast.ClassDef, ast.Return, ast.Break,
              ast.Continue, ast.Raise, ast.Assert, ast.Global, ast.Nonlocal, ast.Delete, ast.AugAssign, ast.Match,
              ast.AsyncFunctionDef, ast.AsyncFor, ast.AsyncWith, ast.Await, ast.Yield, ast.YieldFrom, ast.Lambda, ast.IfExp,
              ast.NamedExpr, ast.JoinedStr, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.List,
              ast.Tuple, ast.Dict, ast.Set, ast.Subscript, ast.Slice, ast.operator, ast.unaryop, ast.boolop, ast.cmpop)


BUILT_IN = [str, bytes, list, tuple, dict, set, frozenset, int, float, type, io.StringIO, io.TextIOWrapper, BaseException,
            Generator, Path, re.Pattern, re.Match, Counter, deque, defaultdict, Decimal, Fraction,
            date, timedelta, ArgumentParser, unittest.TestCase]
METHODS = {name for kind in BUILT_IN for name in dir(kind)}


def ideas(tree):
    """The pieces of Python a program uses: statements, operators, built-in functions, methods and imports."""
    found = set()
    own = {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
    own |= {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store)}
    modules = {alias.asname or alias.name for n in ast.walk(tree) if isinstance(n, ast.Import) for alias in n.names}
    for node in ast.walk(tree):
        kind = type(node).__name__
        if isinstance(node, STATEMENTS):
            found.add(kind.replace('IsNot', 'Is'))
        if isinstance(node, (ast.For, ast.While)) and node.orelse:
            found.add(kind+' else')
        if isinstance(node, ast.Try):
            found |= {'try '+part for part in ('orelse', 'finalbody') if getattr(node, part)}
        if isinstance(node, ast.Compare) and len(node.ops) > 1:
            found.add('chained comparison')
        if isinstance(node, ast.Slice) and node.step:
            found.add('slice step')
        if isinstance(node, ast.Assign):
            found |= {'several names' for target in node.targets if isinstance(target, ast.Tuple)}
            if len(node.targets) > 1:
                found.add('a = b = value')
        if isinstance(node, ast.For) and isinstance(node.target, ast.Tuple):
            found.add('for a, b')
        if isinstance(node, ast.Starred):
            found.add('*rest on the left' if isinstance(node.ctx, ast.Store) else '*values')
        if isinstance(node, ast.Dict) and None in node.keys:
            found.add('**values in a dictionary')
        if isinstance(node, ast.Call) and any(word.arg is None for word in node.keywords):
            found.add('**values in a call')
        if isinstance(node, ast.arguments):
            found |= {'parameter '+part for part in ('defaults', 'vararg', 'kwarg', 'kwonlyargs', 'posonlyargs')
                      if getattr(node, part)}
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.decorator_list:
            found.add('decorator')
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            if len(node.generators) > 1:
                found.add('two loops in a comprehension')
            if any(loop.ifs for loop in node.generators):
                found.add('if in a comprehension')
        if isinstance(node, ast.FormattedValue) and node.format_spec:
            found.add('format after :')
        if isinstance(node, ast.Name) and hasattr(builtins, node.id) and node.id not in own:
            found.add(node.id+'()')
        if isinstance(node, ast.Attribute) and node.attr not in own:
            if node.attr in METHODS or getattr(node.value, 'id', '') in modules:
                found.add('.'+node.attr)
        if isinstance(node, ast.Call) and node.keywords:
            name = getattr(node.func, 'id', getattr(node.func, 'attr', '')).replace('sorted', 'sort')
            if name in ('dict', 'subTest'):
                found.add(name+'(name=)')
            elif name not in own and not name[:1].isupper():
                found |= {'%s(%s=)' % (name, word.arg) for word in node.keywords if word.arg}
        if isinstance(node, ast.Import):
            found |= {'import '+alias.name for alias in node.names}
        if isinstance(node, ast.ImportFrom):
            found |= {'import %s.%s' % (node.module, alias.name) for alias in node.names}
    return found


def imports(code):
    return ''.join(ast.unparse(node)+'\n' for node in ast.parse(code).body if isinstance(node, (ast.Import, ast.ImportFrom)))


def ideas_in_text(code):
    """The same for code in a lesson, which can be a fragment."""
    code = textwrap.dedent(code)
    try:
        return ideas(ast.parse(code))
    except (SyntaxError, ValueError):
        pass
    found = set()
    for line in code.splitlines():
        for attempt in (line.strip(), line.strip()+' pass'):
            try:
                found |= ideas(ast.parse(attempt))
                break
            except (SyntaxError, ValueError):
                pass
    return found


def code_in(page):
    """Code blocks and `inline code` of a lesson source, or of the first lesson's HTML page."""
    if page.suffix == '.html':
        text = re.sub(r'(?s)<(script|style).*?</\1>', '', read(page))
        return [unescape(re.sub(r'<[^>]+>', '', c)) for c in re.findall(r'(?s)<(?:pre|code|textarea)[^>]*>(.*?)</', text)]
    blocks = re.findall(r'(?ms)^```(?:python|runbox)[^\n]*\n(.*?)^```', read(page))
    rest = re.sub(r'(?ms)^```(?:python|runbox|output)[^\n]*\n.*?^```', '', read(page))
    return blocks+re.findall(r'`([^`\n]+)`', rest)


@cache
def taught():
    """{idea: the number of the first lesson that uses it}."""
    first = {}
    for number in range(LAST_LESSON+1):
        page = ROOT/'lessons/src'/('class_%03d.md' % number)
        for code in code_in(ROOT/'lessons/lesson_001/index.html' if number == 1 else page):
            for idea in ideas_in_text(code):
                first.setdefault(idea, number)
    return first


# ---------------------------------------------------------------- running a solution
def course():
    items = {}
    data = re.search(r'window\.PU_COURSE = (.*);\n', build_dashboard.build()[0], re.S)[1]
    for item in json.loads(data)['items']:
        if item['kind'] in ('hw', 'lab'):
            items[item['id']] = item
    return items


def run_program(code, typed, files=None):
    """The lines a program prints, without its questions, and the files it leaves."""
    quiet = 'import builtins\n_real = builtins.input\nbuiltins.input = lambda *question: _real()\n'
    with tempfile.TemporaryDirectory() as folder:
        for name, text in (files or {}).items():
            Path(folder, name).write_text(text, encoding='utf-8')
        out = subprocess.run([sys.executable, '-B', '-c', quiet+code], input='\n'.join(typed)+'\n', cwd=folder,
                             capture_output=True, text=True, timeout=30)
        left = {p.name: read(p) for p in Path(folder).iterdir()}
    if out.returncode:
        raise AssertionError(out.stderr)
    return out.stdout.splitlines(), left


def reference_code(uid, pack):
    blocks = re.findall(r'```python\n(.*?)```', build_dashboard.week_key(pack, 'hw', uid), re.S)
    return next(block for block in blocks if definitions(block))


def put_into(file, solution):
    """A starter or worked lab with its functions and classes replaced by those of the solution."""
    new = definitions(solution)
    lines = file.splitlines(keepends=True)
    old = {name: node for name, node in definitions(file).items() if name in new}
    first = min(old.values(), key=lambda node: node.lineno)
    extra = [node for node in ast.parse(solution).body if getattr(node, 'name', None) not in old]
    for node in sorted(old.values(), key=lambda node: -node.lineno):
        start = min([node.lineno]+[d.lineno for d in node.decorator_list])-1
        code = ast.unparse(new[node.name])+'\n'
        if node is first:
            code = ''.join(ast.unparse(part)+'\n' for part in extra)+code
        lines[start:node.end_lineno] = [code]
    return ''.join(lines)


def put_into_parts(worked, solution, parts):
    """The worked lab with the code of whole parts replaced by the solution."""
    rule = re.compile(r'(?m)^# ={20,}\n(?=# PARTS? (\d+))')
    starts = [(m.start(), int(m[1])) for m in rule.finditer(worked)]
    inside = [start for start, number in starts if parts[0] <= number <= parts[-1]]
    after = [start for start, number in starts if number > parts[-1]]
    return worked[:inside[0]]+solution+'\n\n'+worked[after[0]:]


def load(code):
    """The names a file defines, without running its program."""
    space = {'__name__': 'homework', 'ROSTER': ROSTER}
    for node in ast.parse(code).body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef, ast.Assign)):
            try:
                exec(compile(ast.Module([node], []), 'homework', 'exec'), space)
            except NameError:
                pass  # a value the program would work out
    return space


def is_case(value):
    return isinstance(value, type) and issubclass(value, unittest.TestCase)


def run_cases(space):
    result = unittest.TestResult()
    cases = {value for value in space.values() if is_case(value)}
    with redirect_stdout(io.StringIO()):
        unittest.TestSuite(map(unittest.defaultTestLoader.loadTestsFromTestCase, cases)).run(result)
    return result


def results(code, setup, calls):
    """What each call returns (or the kind of error) and prints."""
    space = load(code)
    exec(setup, space)
    seen = []
    for call in calls:
        printed = io.StringIO()
        with redirect_stdout(printed), redirect_stderr(io.StringIO()):
            try:
                value = copy.deepcopy(eval(call, space))
            except (Exception, SystemExit) as problem:
                value = type(problem).__name__
        seen.append((call, value, printed.getvalue()))
    return seen


@unittest.skipUnless((ROOT/'instructor').is_dir(), 'answer keys are not in this copy of the course')
class Solutions(unittest.TestCase):
    only = None

    @classmethod
    def setUpClass(cls):
        cls.items = course()
        cls.solutions = {uid: s for uid, s in build_dashboard.read_solutions().items() if not cls.only or uid in cls.only}

    def each(self, kind=''):
        return [(uid, solution) for uid, solutions in self.solutions.items() for solution in solutions if uid.startswith(kind)]

    def test_every_homework_and_lab_has_solutions(self):
        self.assertEqual(set(self.solutions), self.only or set(self.items))

    def test_three_solutions_and_perhaps_a_preview(self):
        for uid, solutions in self.solutions.items():
            with self.subTest(item=uid):
                previews = [s for s in solutions if 'preview' in s]
                self.assertEqual(len(solutions)-len(previews), 3)
                self.assertLessEqual(len(previews), 1)
                self.assertEqual(solutions[3:], previews, 'the preview comes last')
                self.assertEqual([s.get('common') for s in solutions[:3]].count(True), 1)
                self.assertEqual(len({ast.dump(ast.parse(s['code'])) for s in solutions}), len(solutions))
                self.assertEqual(len({s['title'] for s in solutions}), len(solutions))
                self.assertEqual(len({tuple(definitions(s['code'])) == () for s in solutions}), 1)
                for solution in solutions:
                    self.assertLessEqual(set(solution), {'title', 'note', 'code', 'parts', 'common', 'preview'})
                    self.assertGreater(len(solution['note']), 60)
                    self.assertLess(len(solution['title']), 48)

    def test_solutions_use_only_what_was_taught(self):
        first = taught()
        order = list(self.items)
        for uid, solution in self.each():
            with self.subTest(item=uid, solution=solution['title']):
                lesson = int(self.items[uid]['after'][1:])
                known = {idea for idea, number in first.items() if number <= lesson}
                for earlier in order[:order.index(uid)+1]:
                    known |= ideas_in_text(self.items[earlier]['files'][self.items[earlier]['file']])
                    known |= EXPLAINED.get(earlier, set())
                new = ideas(ast.parse(imports(self.items[uid]['files'][self.items[uid]['file']])+solution['code']))-known
                if 'preview' in solution:
                    self.assertTrue(new, 'nothing here is new, so it is not a preview')
                    self.assertEqual('L%03d' % max(first.get(idea, 999) for idea in new), solution['preview'], new)
                else:
                    self.assertEqual({idea: first.get(idea) for idea in new}, {})

    def test_programs_print_the_answers(self):
        for uid, solution in self.each('HW'):
            with self.subTest(item=uid, solution=solution['title']):
                for typed, expected in PRINTS.get(uid, []):
                    self.assertEqual(run_program(solution['code'], typed)[0], expected)
                for old, new, typed, expected in CHANGED.get(uid, []):
                    self.assertIn(old, solution['code'])
                    printed = run_program(solution['code'].replace(old, new), typed)[0]
                    self.assertEqual(printed[len(printed)-len(expected):], expected)

    def test_programs_write_the_files(self):
        for uid, solution in self.each('HW'):
            with self.subTest(item=uid, solution=solution['title']):
                for before, after in FILES.get(uid, []):
                    self.assertEqual(run_program(solution['code'], [], before)[1], after)

    def test_functions_agree_with_the_key(self):
        for uid, solution in self.each('HW'):
            with self.subTest(item=uid, solution=solution['title']):
                for setup, calls in CALLS.get(uid, []):
                    key = reference_code(uid, self.items[uid]['pack'])
                    self.assertEqual(results(solution['code'], setup, calls), results(key, setup, calls))

    def test_every_part_is_there(self):
        for uid, solution in self.each():
            with self.subTest(item=uid, solution=solution['title']):
                starter = self.items[uid]['files'][self.items[uid]['file']]
                asked = {name for name, node in definitions(starter).items()
                         if 'TODO' in ast.get_source_segment(starter, node) and 'Test' not in name}
                self.assertLessEqual(asked, set(definitions(solution['code'])))

    def test_homework_passes_the_hidden_tests(self):
        for uid, solution in self.each('HW'):
            with self.subTest(item=uid, solution=solution['title']):
                item = self.items[uid]
                tests = build_dashboard.hw_tests(item['pack'])
                self.assertTrue(tests or uid in PRINTS or uid in CALLS, 'nothing checks this homework')
                if not tests:
                    continue
                space = load(put_into(item['files'][item['file']], solution['code']))
                for name in [name for name, value in space.items() if is_case(value) and name not in definitions(solution['code'])]:
                    del space[name]
                for node in ast.parse(tests).body:
                    names = [getattr(node, 'name', None)]+[getattr(t, 'id', None) for t in getattr(node, 'targets', [])]
                    known = 'Test' not in str(names[0]) and any(name in space for name in names)
                    if not known and not isinstance(node, (ast.If, ast.Expr)):
                        exec(compile(ast.Module([node], []), uid, 'exec'), space)
                result = run_cases(space)
                self.assertGreater(result.testsRun, 0)
                self.assertEqual([text for _, text in result.failures+result.errors], [])

    def test_written_tests_find_mistakes(self):
        for uid, solution in self.each('HW'):
            self.assertEqual('TestCase' in solution['code'], uid in MISTAKES, uid)
            for old, new in MISTAKES.get(uid, []):
                with self.subTest(item=uid, solution=solution['title'], mistake=new):
                    program = put_into(self.items[uid]['files'][self.items[uid]['file']], solution['code'])
                    result = run_cases(load(program))
                    self.assertTrue(result.wasSuccessful())
                    self.assertGreaterEqual(result.testsRun, 3, 'the dashboard gives full points for three tests or more')
                    self.assertIn(old, program)
                    self.assertFalse(run_cases(load(program.replace(old, new))).wasSuccessful())

    def test_labs_pass_their_checker(self):
        for uid, solution in self.each('LAB'):
            with self.subTest(item=uid, solution=solution['title']):
                name = 'lab_week_%s.py' % uid[4:]
                worked = ROOT/'instructor/labs'/name[:-3]
                if 'parts' in solution:
                    code = put_into_parts(read(worked/name), solution['code'], solution['parts'])
                else:
                    code = put_into(read(worked/name), solution['code'])
                    asked = set(definitions(self.items[uid]['files'][name])) & set(definitions(solution['code']))
                    self.assertTrue(asked)
                with tempfile.TemporaryDirectory() as folder:
                    for companion in worked.iterdir():
                        if companion.is_file():
                            Path(folder, companion.name).write_text(read(companion), encoding='utf-8')
                    Path(folder, name).write_text(code, encoding='utf-8')
                    checker = ROOT/'lessons'/('week_'+uid[4:])/('check_'+name)
                    out = subprocess.run([sys.executable, '-B', checker, Path(folder, name)], capture_output=True, text=True,
                                         timeout=300)
                self.assertIn(' 0 to fix · 0 still to do', out.stdout, out.stdout[-3000:]+out.stderr[-3000:])


if __name__ == '__main__':
    Solutions.only = set(sys.argv[1:])
    unittest.main(argv=sys.argv[:1])
