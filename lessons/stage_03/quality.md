# Workshop 7 · Review a maintenance patch

After [Pack 19](../week_19/README.md) · Python 3.9+ · Four 20-minute blocks and one 30-minute challenge. Use a scratch file and fictional data. The core exercise uses only the standard library. Tool commands are optional comparisons for an already provisioned practice environment. The paper path uses the same decision criteria.

## A · Choose the right authority

A Python Enhancement Proposal records a proposal or guidance and the reasoning behind it. PEP 1 describes the process. Standards Track proposals address language or implementation changes, Informational PEPs share guidance and Process PEPs cover how work is organized. Check the type, status and applicable version. Read the motivation and specification alongside alternatives and compatibility concerns. A draft can change. An accepted feature still needs a compatible interpreter.

In a fresh interpreter run `import this` to read PEP 20. Choose one idea about readability and one about errors. Apply them to a design that returns zero when import fails. Would a clerk be able to tell a missing file from a verified empty shelf?

PEP 8 guides code style. PEP 257 addresses docstrings. Neither replaces the public behavior agreed with callers. Use a consistent local style and avoid a breaking rename during a cleanup.

**Review checklist**

- Use UTF-8 source by default. Organize imports after module documentation and any future imports. Separate standard library, third-party and local groups with blank lines. Prefer individual import statements and explicit names.
- Use four spaces per indentation level. Align continuation lines with an opening delimiter or use a clear hanging indent. Break long expressions inside parentheses. PEP 8 generally recommends 79 characters for code and 72 for flowing comments and docstrings.
- Leave two blank lines around top-level functions and classes, one between methods. Use spaces around assignments and after commas. Keep keyword arguments compact. Use consistent quote choices and avoid unnecessary escaping. A trailing comma helps when editing one-item-per-line collections.
- Prefer short lowercase module names, lower_case functions and locals, CapWords classes and UPPER_CASE constants. Compare to None with is. Keep block comments at the indentation of their subject. Give an inline comment at least two preceding spaces and explain why a decision matters.

## B · Read documentation as a caller

Save this independent example as a scratch module. Decide which text a documentation tool sees before running it.

```python
"""Prepare display text for the Meridian desk."""


class Label:
    """Represent a label for a single branch."""

    def __init__(self, branch):
        """Store the raw branch name."""
        self.branch = branch

    def display(self):
        """Return the branch name for a routing slip.

        Use Main for an empty or whitespace-only name.
        """
        # Older cards omit the branch.
        return self.branch.strip() or "Main"


print(Label.__doc__)
print(Label.display.__doc__.splitlines()[0])
print(Label("  ").display())
```

A docstring is a string literal in the first statement of the documented object. The displayed method summary describes the operation. The blank line separates additional detail. The block comment records a historical reason. Inspect `help(Label.display)` in an interactive session and compare the result with the source. Give public modules, classes, methods and functions a concise purpose. Document meaningful exceptions, parameters and side effects where the contract needs them.

**Change request.** Add a public function that accepts a list of labels and returns their display strings. Write its docstring and identify one example that would expose an undocumented blank-name rule.

## C · Triage the tool report

Treat this snippet as text in a fictional file called review_sample.py. No imports or execution are needed.

```text
import sys
import os

def location(code: str) -> str:
    note = "temporary"
    return code.strip()
```

A static analyzer reasons about source without running the target. A linter reports selected problems. A type checker can flag an incompatible call such as location(3). A formatter adjusts layout. An import organizer groups and sorts imports. A fixer edits code to address a diagnostic. Some tools offer multiple roles.

For a paper run with only F401 and F841 selected, mark two unused imports and the unused local note. Moving note to module scope changes the local-variable rule. An unused import can perform registration, so check its intended effect before removal. An automatic formatting pass cannot establish that code.strip() is the business requirement.

If the tools are already available, use only the synthetic file in an isolated scratch project. Record the tool versions and compare the selected findings. Each row shows a distinct check. The explicit flags set the scope of the comparison. The project configuration can also affect output.

| Check | Command |
|---|---|
| Ruff lint | `ruff check --isolated --no-fix --select F401,F841 review_sample.py` |
| Flake8 lint | `flake8 --isolated --select F401,F841 review_sample.py` |
| Pylint lint | `pylint --disable=all --enable=unused-import,unused-variable review_sample.py` |
| Ruff format preview | `ruff format --check review_sample.py` |
| Black format preview | `black --check --diff review_sample.py` |
| Import order preview | `isort --check-only --diff review_sample.py` |

For a repeatable Ruff policy, interpret this excerpt from a hypothetical pyproject.toml. Do not combine this configuration exercise with isolated mode, which ignores project configuration.

```toml
[tool.ruff]
line-length = 79

[tool.ruff.lint]
select = ["E", "F", "I"]
```

I enables import organization checks. A diagnostic check reports issues. An explicitly enabled fix can change source. Review its diff and rerun behavior tests. A team might use Ruff for both linting and formatting or combine separate tools with compatible settings.

**Decide whether to suppress.** Delete unused scratch imports. For a documented registration import with a verified side effect, a narrow `# noqa: F401` or `# pylint: disable=unused-import` on its line can be justified. A Pylint disable followed by enable can scope an exception to a block. Per-file configuration can cover generated files. A global rule override affects everyone and needs stronger evidence. Document the reason and review date.

## D · Investigate a gap

```python
def route(count):
    if count < 0:
        raise ValueError("negative")
    if count == 0:
        return "empty"
    return "ready"
    return "legacy"

for value in [0, 3]:
    print(route(value))
```

For the two calls, the negative outcome was never exercised. The final return is unreachable because the previous return exits unconditionally. A coverage tool records execution events and can compare visited line transitions with possible ones. A compiler can omit unreachable instructions, so a high percentage does not establish that obsolete source is gone. A condition for another supported platform may simply need a different test environment.

**Change request.** Draw the two decisions. Trace a negative input and name its expected exception. Cross out the unreachable statement. Describe the regression test that would protect a future refactor from changing the zero case.

## Transfer · Submit a review and a patch

Submit S3-W7 as a corrected module, tests and short review memo. Use this intentionally flawed fixture as text.

```text
import math
def badge(Count=0):
    temp=1
    if Count<0:
        raise ValueError("negative")
    if Count==0:
        return "empty"
    return "ready"
    return "other"
```

1. The public contract accepts integer counts including calls with the keyword Count. Preserve its behavior and signature. Add module and function documentation and a short rationale for retaining the unusual parameter spelling.
2. Identify selected F401 and F841 findings by line. Propose a specific configuration for detecting them. Explain which issues a formatter alone would leave. Decide whether any warning needs a narrow exception.
3. Write unittest checks for omitted input, the public keyword, negative, zero and positive counts. Draw a decision table and distinguish an unvisited reachable branch from unreachable code.
4. Use ast.parse on the original text to identify module-level imports and the function's docstring status. Compare with the corrected source. Give one limitation of this check. Justify the patch using PEP 8, PEP 257 and one idea from PEP 20.

**Rubric · 20 points.** Five each for compatibility and readable style, documentation, justified diagnostics and configuration, and tests with coverage reasoning. For recovery use a renamed local and a new threshold under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. [PEP 1](https://peps.python.org/pep-0001/), [PEP 8](https://peps.python.org/pep-0008/), [PEP 20](https://peps.python.org/pep-0020/) and [PEP 257](https://peps.python.org/pep-0257/) give the underlying guidance. Compare [Ruff configuration](https://docs.astral.sh/ruff/configuration/), [Flake8 options](https://flake8.pycqa.org/en/latest/user/options.html), [Pylint message control](https://pylint.readthedocs.io/en/latest/user_guide/messages/message_control.html), [Black options](https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html) and [isort options](https://isort.readthedocs.io/en/latest/configuration/options.html).
