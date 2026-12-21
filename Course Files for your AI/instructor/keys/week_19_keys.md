# Pack 19 · Instructor only

## HW-022 · 20 points

Public behavior 6, style and docstring 5, tests 6, review and evidence 3. Check comma spacing, operators and local naming. Keep copies for keyword callers. Run the same assertions against the original and refactored definitions separately. Only the blank case takes the fallback here.

```python
"""Review the routing slip."""

import unittest


def slip(branch, copies=1):
    """Return the slip text, using Main for a blank branch."""
    clean_name = branch.strip()
    if clean_name == "":
        clean_name = "Main"
    return f"{clean_name} / {copies}"


class SlipTests(unittest.TestCase):
    def test_blank(self):
        self.assertEqual(slip("   "), "Main / 1")

    def test_padding(self):
        self.assertEqual(slip(" Bay "), "Bay / 1")

    def test_zero(self):
        self.assertEqual(slip("Hill", 0), "Hill / 0")

    def test_keywords(self):
        self.assertEqual(slip(copies=4, branch=" East "), "East / 4")


if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Static check 10, shelf behavior and docs 8, tests 10, decision table 6, changed comparison and limitations 6.

| Count | Negative | At least 5 | At least 10 | Expected |
|---|---|---|---|---|
| -1 | true | skipped | skipped | ValueError |
| 0, 4 | false | false | false | small |
| 5, 6, 9 | false | true | false | medium |
| 10, 11 | false | true | true | large |

Changing the last comparison to strict greater-than affects only the case for ten. The static rule misses inaccurate prose. Exercising both outcomes can miss a threshold error. Detecting one altered comparison establishes sensitivity to that change alone.

```python
"""Review fixed shelf helper examples."""

import ast
import unittest


def findings(source):
    """Return positions and names of undocumented public functions."""
    result = []
    for node in ast.parse(source).body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name.startswith("_"):
            continue
        if not (ast.get_docstring(node) or "").strip():
            result.append((node.lineno, node.name))
    return result


def shelf_size(count):
    """Return the size for a count, raising ValueError below zero."""
    if count < 0:
        raise ValueError("negative")
    size = "small"
    if count >= 5:
        size = "medium"
    if count >= 10:
        size = "large"
    return size


class ReviewTests(unittest.TestCase):
    def test_missing(self):
        text = (
            'def first(): pass\n'
            'def _private(): pass\n'
            'def ok(): "Return a label."\n'
            'def blank(): "   "\n'
            'def last(): pass\n'
        )
        self.assertEqual(findings(text), [(1, "first"), (4, "blank"),
                                          (5, "last")])

    def test_scope(self):
        text = (
            'class Card:\n'
            '    def show(self): pass\n'
            'def outer():\n'
            '    """Return a card."""\n'
            '    def inner(): pass\n'
        )
        self.assertEqual(findings(text), [])
        self.assertEqual(findings(""), [])

    def test_syntax(self):
        with self.assertRaises(SyntaxError):
            findings("def broken(")

    def test_negative(self):
        with self.assertRaises(ValueError):
            shelf_size(-1)

    def test_edges(self):
        for count, expected in [
            (0, "small"), (4, "small"), (5, "medium"), (6, "medium"),
            (9, "medium"), (10, "large"), (11, "large")
        ]:
            with self.subTest(count=count):
                self.assertEqual(shelf_size(count), expected)


if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

One point each for conclusion and explanation.

1. No. PEP 8 recommends a 79-character code limit by default. Exceeding it alone causes no syntax error.
2. A caller may still pass the old parameter by name. The new signature may reject it as an unexpected keyword.
3. None. The first statement assigns a value, so the later string is outside the docstring position.
4. Line 1 alone. The private helper and nested method fall outside the stated scope.
5. Neither. The parser returns a module syntax tree and inspects structure without calling the method.
6. NameError when the missing name is read. The documentation rule checks neither method bodies nor name resolution.
7. Four lines and one outcome. The increment runs and the direct path from the decision to return is skipped.
8. Zero gives 1 because the false outcome skips the increment.
9. No. Both comparisons agree away from equality.
10. `assert days(4) == 2`. The policy awards an extra day at four itself.

## Recovery

Use HW and Q1–3 for style, lab source checks and Q4–6 for diagnostics, lab size tests and Q7–10 for coverage. Below 85% on a skill, review a fresh function, annotate its source or draw its decisions as appropriate. Retest on new helpers and thresholds under course policy.
