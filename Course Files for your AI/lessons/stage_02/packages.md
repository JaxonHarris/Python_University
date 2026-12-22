# W1 · How a module finds its neighbors

**0–4 min · Recall.** Why does a main guard matter during import? Predict which names appear after `import csv as c` and `from csv import reader`. By the end, run a nested module and explain a failed relative import.

**4–10 min · Draw the search.** A regular package uses an `__init__.py` file. It may be empty or initialize package names. A module can contain functions or execute top-level statements. On a first import, Python loads the module and normally keeps it in `sys.modules`. A cached bytecode file in `__pycache__` can save compilation work in later processes. It does not preserve your variables between runs.

For a top-level file-based import Python searches locations in `sys.path`. For submodules it uses the package search path. A local name such as `csv.py` can shadow the intended library module. Check your launch directory and names before changing any paths. A wildcard import can hide collisions by binding many names at once. An alias keeps the source clear.

**10–18 min · Build a tiny regular package.** Open the practice pad (**Practice** in the menu) and add these files with **＋ file**. Type each name with its folders, such as `shelf/rules.py`. Leave both initializer files empty.

```text
shelf/
    __init__.py
    rules.py
    desk/
        __init__.py
        report.py
```

Save this as `shelf/rules.py`.

```python
def valid(n):
    return 0 <= n <= 8
```

Save this as `shelf/desk/report.py`.

```python
import sys
from .. import rules
from ..rules import valid as allowed

if __name__ == "__main__":
    print(__package__, "valid" in dir(rules))
    print(allowed(8), rules.valid(9), isinstance(sys.path, list))
```

Type `-m shelf.desk.report` in **Arguments** and click **Run**. On a command line you would type `python3 -m shelf.desk.report` in the folder that contains shelf. Expect `shelf.desk True` and `True False True`. Two dots move from shelf.desk to shelf. The equivalent absolute import begins `from shelf.rules`. Calling the file directly as a path loses the parent package context and normally raises ImportError here. A missing top-level module instead raises ModuleNotFoundError, an ImportError subclass. Inspect the module with dir. Calling dir on its name string examines a string.

**18–23 min · Read a dependency plan on paper.** The interpreter-specific form `python3 -m pip` selects pip for that Python installation. Read these command endings without running them.

| Ending | Intent |
|---|---|
| `list` or `show examplelib` | Inspect installed distributions or one distribution's details |
| `install examplelib==2.0` | Request an exact release of a fictional distribution |
| `install --upgrade examplelib` or `uninstall examplelib` | Change or remove the installed distribution |
| `freeze` | Describe installed distributions in requirements-style form |
| `install -r requirements.txt` | Read installation requests from a file |

A project's direct dependencies and a snapshot of an entire environment can differ. Distribution names can differ from import names. For this exercise, shelf is local and sys belongs to Python. Neither needs an external installation.

**23–28 min · Independent practice.** Sketch a new shelf.desk module that imports valid with a different alias, tests -1 and 0, and stays quiet on import. Write its module launch command. A teammate proposes listing sys, shelf and a fictional external distribution in requirements.txt. Decide which entry needs version documentation and justify it.

**28–30 min · Exit.** Which failure would changing a working directory help diagnose? Why is a missing third-party dependency a different problem?

Read [Packages](https://docs.python.org/3/tutorial/modules.html#packages) and [pip commands](https://pip.pypa.io/en/stable/cli/). [Workshops](README.md)
