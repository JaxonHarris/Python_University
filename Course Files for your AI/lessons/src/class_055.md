---
format: deep
prereq: Lesson 054 (HTML text and JSON exports), Lesson 012 (`def`, parameters and `return`) and Lesson 035 (repeatable tests with `unittest`).
recall-answer: The inner call turns `&` into `&amp;`, and the outer call escapes that new ampersand again, so the result is **`A &amp;amp; B`**. A browser would show the literal text `A &amp; B`: the title was **escaped twice**. Escape once, at the HTML boundary.
recall-check: ["amp;amp|double|twice|two times|second"]
---
**What you'll be able to do after this lesson**

- Tell a PEP 8 convention apart from a rule that Python enforces.
- Write a docstring in the position Python actually reads, and check it with `__doc__`.
- Explain why renaming a public parameter can break a caller who passes it by keyword.
- Refactor a short function and use the same assertions to show its behavior didn't change.
- Say what `__doc__` can prove and what only a behavior test can prove.

**Recall · 2 minutes** In Lesson 054, what does `html.escape(html.escape("A & B"))` return, and what would a browser show for it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a routing slip question

Meridian Library prints a routing slip for each book: the destination branch, a slash and the book's code. A coworker asks you a simple question about the helper that builds it: if the branch is blank, does the slip get a default branch, or does the function raise an error?

You shouldn't have to read every line of the function to answer that. A good name, a clear signature and a useful docstring should tell you. Today you'll make a function easier to read, and then check that a cleanup kept its public behavior exactly the same.

## 1 · Conventions and rules

**PEP 8** is the style guide for Python code. It recommends:

- four spaces per indentation level,
- lowercase names with underscores for functions and variables, such as `route_label`,
- CapWords for classes, such as `RoutingSlip`, and uppercase names for constants, such as `DEFAULT_BRANCH`,
- at most 79 characters per code line, and 72 for flowing text in comments and docstrings,
- wrapping long expressions inside parentheses instead of using backslashes,
- keeping related imports together at the top of the module.

These are **conventions**, not rules of the language. A line with 82 characters still runs; only a style checker would complain about it. PEP 8 itself says that consistency within a project matters more than consistency with the guide, so follow a project's established conventions.

One kind of change needs extra care: renaming something **public**. A function's name and its parameter names are part of how other code calls it. Before you rename either one, think about the existing callers.

**Predict.**

```quiz
A teammate's statement is 82 characters long. What happens when Python runs it?
- Python raises `SyntaxError`
* It runs normally
- Python prints a warning and then runs it
? The 79-character limit is a PEP 8 recommendation, not a syntax rule.
```

```quiz
Which name follows PEP 8 for a module-level constant?
- `defaultBranch`
- `Default_Branch`
* `DEFAULT_BRANCH`
```

## 2 · Read a small contract

**PEP 257** describes docstrings. Use triple double quotes. A string literal that is the **first statement** in a function body becomes its docstring, stored in the function's `__doc__` attribute. For a short operation, start the summary with a verb, such as "Return". For longer documentation, leave a blank line after the summary, then explain what a caller needs to know.

Read the function below as a caller would. Predict all three printed lines before you run it.

```python
DEFAULT_BRANCH = "Main"
def route_label(code, branch=DEFAULT_BRANCH):
    """Return a routing label for a book.
     
    Use the default branch when the supplied name is blank.
    """
    destination = branch.strip() or DEFAULT_BRANCH
    return f"{destination}/{code}"
print(route_label.__doc__.splitlines()[0])
print(route_label("A7"), route_label("B4", branch=" Hill "))
print(route_label("C1", "  "))
```

The first line prints the docstring's summary: `Return a routing label for a book.` The second line shows two calls. `route_label("A7")` leaves out the branch, so the default `"Main"` is used and the result is `Main/A7`. The call `route_label("B4", branch=" Hill ")` passes the branch **by keyword**; `strip()` removes the spaces, so it returns `Hill/B4`.

The third line answers your coworker. A branch of `"  "` strips down to the empty string `""`, which is falsy, so `or` falls back to `DEFAULT_BRANCH` and the result is `Main/C1`. The docstring's second paragraph promises this. The summary line alone leaves it open, which is why the longer docstring is worth writing.

Notice the keyword call. If someone renamed `branch` to `site`, that call would stop working, even though every positional call would still work. A `#` comment would help a reader of the source, but it never becomes `__doc__`, so `help(route_label)` would not show it.

**Predict.**

```quiz
What does `route_label("D2", "")` return?
* `Main/D2`
- `/D2`
- It raises `ValueError`
```

```quiz
The parameter `branch` is renamed to `site`, and nothing else changes. Which call breaks?
- `route_label("A7")`
* `route_label("B4", branch=" Hill ")`, with `TypeError`
- `route_label("C1", "  ")`
```

## 3 · Diagnose a misplaced docstring

The listing above is compact to save space. In a working module, PEP 8 puts **two blank lines** around top-level functions and classes, so that each definition stands apart.

In a scratch copy, move the docstring **below** the `destination = ...` line, and predict before you run it. The string is no longer the first statement, so Python treats it as an ordinary expression that does nothing. `route_label.__doc__` is now `None`, and `None.splitlines()` raises `AttributeError` on the first `print` line. When you're diagnosing, print `route_label.__doc__` directly before calling a string method on it: that shows `None` immediately.

The labels the function returns are still correct. Moving the string changed the documentation, not the behavior, which is a good reason to check each one separately. Restore the docstring to its original position.

**Predict.**

```quiz
With the docstring below the assignment, what is `route_label.__doc__`?
- The same string as before
- The empty string `""`
* `None`
```

```quiz
What if the first line of the body is the comment `# Return a routing label`, followed by the docstring?
* The docstring still works
- `__doc__` becomes the comment text
- `__doc__` becomes `None`
? A comment is not a statement, so the string is still the first statement.
```

## 4 · Worked example: refactor with evidence

A reviewer prefers an explicit `if` statement to the short-circuit `or`. Here are three versions: the original, the `if` refactor and a version where someone also renamed `branch` to `site`. One `check` function holds three assertions: an omitted branch, whitespace alone and a padded name passed by keyword. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: one set of assertions, three versions
DEFAULT_BRANCH = "Main"

def route_label(code, branch=DEFAULT_BRANCH):
    """Return a routing label for a book."""
    destination = branch.strip() or DEFAULT_BRANCH
    return f"{destination}/{code}"

def route_label_if(code, branch=DEFAULT_BRANCH):
    """Return a routing label for a book."""
    destination = branch.strip()
    if destination == "":
        destination = DEFAULT_BRANCH
    return f"{destination}/{code}"

def route_label_site(code, site=DEFAULT_BRANCH):
    """Return a routing label for a book."""
    destination = site.strip() or DEFAULT_BRANCH
    return f"{destination}/{code}"

def check(version):
    assert version("A7") == "Main/A7"
    assert version("C1", "  ") == "Main/C1"
    assert version("B4", branch=" Hill ") == "Hill/B4"

for version in [route_label, route_label_if, route_label_site]:
    try:
        check(version)
        print(version.__name__, "keeps the contract")
    except TypeError:
        print(version.__name__, "rejects branch=")
print(route_label_site("B4", " Hill "))
```

```output
route_label keeps the contract
route_label_if keeps the contract
route_label_site rejects branch=
Hill/B4
```

The `if` refactor passes the same three assertions as the original, and that's the evidence that the cleanup kept the behavior. The renamed version still produces correct labels for positional calls, as the last line shows, but the keyword assertion raises `TypeError`: Python reports an unexpected keyword argument named `branch`. A rename that looks harmless inside the function breaks every caller who wrote `branch=`.

The assertions are written once and run against every version. If you had written separate tests for each version, they could disagree about what the contract is.

Now add a fourth assertion: `version("E5", "\t")` should return `Main/E5`. Predict whether each version passes, then run it.

## 5 · Style and docstrings on one card

**Predict.**

```quiz
What can `route_label.__doc__` tell you on its own?
- That the function returns `Main` for a blank branch
* What the docstring says, not whether the function does it
- That the function follows PEP 8
```

| Change | Effect |
|---|---|
| line over 79 characters | a style warning only; the code still runs |
| string literal as the first statement | becomes `__doc__` |
| string literal after another statement | does nothing; `__doc__` is `None` |
| `or` rewritten as an `if` statement | readability only, if the same assertions still pass |
| public parameter renamed | breaks callers who pass it by keyword |

The rule for the day: **style changes how code reads, not what it does. Prove that a cleanup kept the behavior by running the same assertions before and after, and leave public names alone unless every caller can change too.**

**Independent practice** In a scratch file, write a `unittest.TestCase` with three tests: an omitted branch, whitespace alone and a padded name passed by keyword. Run it against `route_label` and against your own `if` version. Then add one sentence to the docstring describing how `code` is used, and confirm with `__doc__` that the summary line didn't change.

## 6 · Exit ticket

In two or three sentences: **Give one change to `route_label` that affects readability only and one that could break callers. Explain what inspecting `__doc__` can establish and what requires a behavior test.** Save your answer to `submissions/lesson_055_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Documentation strings](https://docs.python.org/3/tutorial/controlflow.html#documentation-strings) in the Python tutorial, then skim the naming section of [PEP 8](https://peps.python.org/pep-0008/) and the one-line docstring section of [PEP 257](https://peps.python.org/pep-0257/). Pairs with Sections 1 and 2.

**Coming up:** HW-022, the routing slip review, is due **{date:homework-HW-022}, 11:59 p.m. CT**. On {date:class-L056}, continue with [Lesson 056: linting with syntax trees](class_056.html), where a program finds missing docstrings for you.

Python Tutorial · Documentation strings | https://docs.python.org/3/tutorial/controlflow.html#documentation-strings
