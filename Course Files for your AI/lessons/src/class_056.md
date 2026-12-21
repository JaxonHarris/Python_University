---
format: deep
prereq: Lesson 055 (style and useful docstrings), Lesson 035 (repeatable tests with `unittest`) and Lesson 030 (raising and catching exceptions).
recall-answer: The string is no longer the **first statement** of the body, so Python ignores it as documentation and `route_label.__doc__` is **`None`**. Calling `.splitlines()` on it then raises `AttributeError`. The labels the function returns don't change.
recall-check: ["none"]
---
**What you'll be able to do after this lesson**

- Read a linter finding as a location, a rule and a message.
- Parse source text with `ast.parse` and walk the top-level statements of a module.
- Use `ast.get_docstring` to find public functions that have no docstring.
- Explain why parsing source never runs it, and which mistakes a docstring rule can't see.
- Return findings as data, so that a test can check them.

**Recall · 2 minutes** In Lesson 055, what is `route_label.__doc__` if the docstring is moved below the `destination = ...` line?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a docstring audit

After Lesson 055, the team agrees that every public function in Meridian's catalog helpers should have a docstring that explains its purpose. There are dozens of helpers, and some of them talk to services you can't reach from a laptop.

Could you find the missing docstrings **without calling** any of those functions? Today you'll read a linter's diagnostic, then build one small check of your own that works on fixed source text.

## 1 · Read a diagnostic

A **linter** reads source code and reports likely errors or convention violations, without running the program. A useful finding gives three things:

- a **location**: the file and line, such as `catalog.py:4`,
- a **rule**: a short code, such as `DOC1`,
- a **message**: a few words for a person, such as `missing docstring`.

So `catalog.py:4 DOC1 missing docstring` points to line 4 of `catalog.py`. `DOC1` is our classroom label; real tools and projects choose their own rule codes, and each project decides which rules to turn on.

Other tools answer other questions. A **formatter** rewrites spacing and line breaks automatically, but it can't decide what a blank branch should mean. Type hints describe what kinds of values a function expects, a docstring tells a person what it promises, and a test checks whether it keeps that promise.

**Predict.**

```quiz
In `catalog.py:4 DOC1 missing docstring`, what is `DOC1`?
* The code of the rule that was broken
- The name of the function
- The line number
```

```quiz
Which tool could decide that a blank branch should fall back to `Main`?
- A formatter
* None of them
- A linter
? That is a design decision, recorded in a docstring and checked by a test.
```

## 2 · Inspect the syntax tree

The `ast` module turns source text into an **abstract syntax tree**: a tree of objects, one for each piece of the program. `ast.parse(source)` returns an `ast.Module` whose `body` is a list of the top-level statements. Each function definition there is an `ast.FunctionDef` with a `name`, a `lineno` and its own `body`. `ast.get_docstring(node)` returns the docstring of a function, or `None` if it has none.

Our rule looks only at ordinary top-level functions whose names don't start with an underscore. Predict the diagnostic. Which statements belong to the sample, and which ones actually run?

```python
import ast
source = (
    'def title():\n'
    '    """Return the display title."""\n'
    '    return "Map"\n'
    'def copies():\n'
    '    return missing_count\n'
)
tree = ast.parse(source)
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
        if not ast.get_docstring(node):
            print(node.lineno, "DOC1", node.name)
```

The program prints one line: `4 DOC1 copies`. Counting the lines of `source` from 1, `title` starts on line 1 and has a docstring, so it passes. `copies` starts on line 4 and has none, so the rule reports it.

The only statements that **run** are the ones outside the string: the import, the assignment, the parse and the loop. Parsing turns the text into nodes without executing any of it. That's why `missing_count`, a name that is never defined, causes no error here. If `copies` were ever called, it would raise `NameError`, but our rule checks docstrings only, and finding an unknown name would take a different rule. One kind of mistake does show up during parsing: text that isn't valid Python makes `ast.parse` raise `SyntaxError`.

**Predict.**

```quiz
Does `ast.parse(source)` call `copies`?
- Yes, once, to check that it works
- Only if `copies` has no docstring
* No
? It builds a tree that describes the code and runs none of it.
```

```quiz
Why doesn't `missing_count` cause an error in this program?
* The body of `copies` is only parsed, never run
- `ast.parse` defines it as `None`
- `NameError` is caught by `ast.get_docstring`
```

## 3 · Challenge the rule

Insert the line `    """Return the copy count."""` into `copies`, just before its `return`, and run the program again. It prints nothing. Does that prove that `copies` works? No: the function would still raise `NameError` the moment it ran. A clean report means only that every function in scope **has** a docstring.

Now rename the function `_copies` and remove the docstring you added. Predict, then run it: still nothing, because the rule skips names that start with an underscore. Ignoring private helpers is a **scope decision**, so write it down, just as the rule's own description must say that methods inside classes aren't checked either.

One more gap: a docstring that is present but unhelpful, such as `"""Do it."""`, passes. A docstring that is empty, `""""""`, makes `ast.get_docstring` return `""`, which is falsy, so `not` flags it. A linter can check that the string exists; only a reviewer can check that it's useful.

**Predict.**

```quiz
After adding a docstring to `copies`, the report is empty. What has that shown?
- `copies` now runs without errors
* Every public top-level function has a docstring, nothing more
- The docstring is accurate
```

```quiz
The sample gains `class Desk:` with an undocumented method `show`. Is `show` reported?
- Yes, as line 1 of the class
- Yes, but only if `show` is public
* No
? The loop only looks at `tree.body`, the top-level statements.
```

## 4 · Worked example: findings as data

Printing is fine for a person, but a test needs **data**. This version returns a list of `(line, name)` pairs. The sample includes an assignment, an undocumented function, a class with a method, a documented function, a private helper and `copies`. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: findings as data
import ast

def findings(source):
    result = []
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            if not ast.get_docstring(node):
                result.append((node.lineno, node.name))
    return result

sample = (
    'LIMIT = 9\n'
    'def shelf():\n'
    '    return LIMIT\n'
    'class Desk:\n'
    '    def show(self):\n'
    '        return label\n'
    'def title():\n'
    '    """Return the display title."""\n'
    '    return "Map"\n'
    'def _helper():\n'
    '    pass\n'
    'def copies():\n'
    '    return missing_count\n'
)
print(findings(sample))
print(findings('def blank():\n    """"""\n'))
print(findings(""))
try:
    findings("def broken(:\n")
except SyntaxError as error:
    print("SyntaxError on line", error.lineno)
```

```output
[(2, 'shelf'), (12, 'copies')]
[(1, 'blank')]
[]
SyntaxError on line 1
```

Only the public module-level functions without a docstring appear, in source order: `shelf` on line 2 and `copies` on line 12. The assignment isn't a function, `Desk.show` is inside a class, `title` is documented and `_helper` is private. The empty docstring is reported, because `ast.get_docstring` returns `""`. An empty module has no findings at all. The broken definition never reaches the loop: `ast.parse` raises `SyntaxError` first, and the error knows its line.

Because `findings` returns a list, a test can compare it with `assertEqual` and check the order too. Now add `'async def fetch():\n    pass\n'` to the end of `sample`, and predict whether it's reported. An `async def` produces a different node class, `ast.AsyncFunctionDef`.

## 5 · Syntax-tree linting on one card

**Predict.**

```quiz
A file has a typo that makes it invalid Python. What does `findings` do with it?
* `ast.parse` raises `SyntaxError` before any function is checked
- It reports every function as missing a docstring
- It returns an empty list
```

| Piece | What it does |
|---|---|
| `ast.parse(source)` | turns text into a tree; runs nothing, but raises `SyntaxError` for invalid code |
| `tree.body` | the module's top-level statements, in order |
| `isinstance(node, ast.FunctionDef)` | keeps ordinary `def` statements only |
| `node.lineno`, `node.name` | where the function starts, and what it's called |
| `ast.get_docstring(node)` | the docstring, `""` if empty, or `None` if missing |

The rule for the day: **a linter reads code without running it. A clean report shows that a rule holds, within the scope you chose, and never that the code works.**

**Independent practice** Write a `unittest.TestCase` for `findings` with three tests: a sample with two undocumented functions, a class containing a method and an ordinary assignment, checked for the exact list in source order; an empty string; and `"def broken("`, checked with `assertRaises(SyntaxError)`. Keep every sample as a string. Then name one failing behavior your tests can't catch, and the kind of test that would.

## 6 · Exit ticket

In two or three sentences: **What can a clean DOC1 report establish? Give a failing behavior that it would miss, and name an appropriate test.** Save your answer to `submissions/lesson_056_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`ast.get_docstring`](https://docs.python.org/3/library/ast.html#ast.get_docstring) in the `ast` documentation, and then the entry for `ast.parse` just above it. Find which node types `get_docstring` accepts, and what its `clean` argument does. Pairs with Sections 2 and 4.

**Coming up:** HW-022, the routing slip review, is due **{date:homework-HW-022}, 11:59 p.m. CT**. On {date:class-L057}, finish the pack with [Lesson 057: statement and branch coverage](class_057.html).

Python Standard Library · ast.get_docstring | https://docs.python.org/3/library/ast.html#ast.get_docstring
