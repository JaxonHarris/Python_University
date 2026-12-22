# HW-022
## Same steps, better names
Labels: common
The refactored function does exactly what the old one did. The local name follows PEP 8 (`clean_name`), the spacing is regular and an f-string replaces the `+` signs and `str()`. The public name, the parameters and the default stay as they were, because callers depend on them.
```python
def slip(branch, copies=1):
    """Return the slip text, using Main for a blank branch."""
    clean_name = branch.strip()
    if clean_name == "":
        clean_name = "Main"
    return f"{clean_name} / {copies}"
```
## Let "or" choose the fallback
An empty string counts as False. So `branch.strip() or "Main"` gives the cleaned name if there is one, and "Main" if not. It is short and common in Python code. Don't use it with numbers, where 0 is a real value: `copies or 1` would turn an explicit 0 into 1.
```python
def slip(branch, copies=1):
    """Return "branch / copies". A blank branch becomes Main."""
    clean_name = branch.strip() or "Main"
    return f"{clean_name} / {copies}"
```
## Two endings
Here the blank case leaves the function at once with its own text. The normal case follows without a second assignment to the same name. Both endings are visible at a glance, but the layout of the slip now stands in two places.
```python
def slip(branch, copies=1):
    """Return the text of a routing slip.

    A branch made only of spaces is sent to the Main branch.
    """
    clean_name = branch.strip()
    if not clean_name:
        return f"Main / {copies}"
    return f"{clean_name} / {copies}"
```

# LAB-19
## Skip what is not in scope
Labels: common
Each `continue` removes one kind of node: everything that is not an ordinary function, then private names. `ast.get_docstring` gives `None` when there is no docstring, and `or ""` makes that safe for `.strip()`.
```python
def findings(source):
    """Return (line, name) for each public function without a docstring."""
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
        raise ValueError("a count cannot be negative")
    size = "small"
    if count >= 5:
        size = "medium"
    if count >= 10:
        size = "large"
    return size
```
## Ask a helper, then filter in one line
`needs_docstring` holds the whole rule and answers True or False. `findings` is then a list comprehension over the top level of the file. In `shelf_size`, the two limits have names at the top, so nobody has to guess what 5 and 10 mean.
```python
MEDIUM_FROM = 5
LARGE_FROM = 10


def needs_docstring(node):
    """Tell whether node is a public function with no real docstring."""
    if not isinstance(node, ast.FunctionDef) or node.name.startswith("_"):
        return False
    text = ast.get_docstring(node)
    return text is None or text.strip() == ""


def findings(source):
    """Return (line, name) for each public function without a docstring."""
    return [(node.lineno, node.name) for node in ast.parse(source).body if needs_docstring(node)]


def shelf_size(count):
    """Return small, medium or large. A negative count raises ValueError."""
    if count < 0:
        raise ValueError("a count cannot be negative")
    size = "small"
    if count >= MEDIUM_FROM:
        size = "medium"
    if count >= LARGE_FROM:
        size = "large"
    return size
```
## Narrow down in steps
`findings` first makes a list of all functions, then keeps the public ones, then looks for missing docstrings. You can print each list while you test. `shelf_size` counts how many limits the number has reached and uses that count to pick the word.
```python
def findings(source):
    """Return (line, name) for each public function without a docstring."""
    functions = [node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef)]
    public = [node for node in functions if not node.name.startswith("_")]
    result = []
    for node in public:
        docstring = ast.get_docstring(node)
        if not docstring or not docstring.strip():
            result.append((node.lineno, node.name))
    return result


def shelf_size(count):
    """Return the size word for a count of 0 or more, otherwise raise ValueError."""
    if count < 0:
        raise ValueError("a count cannot be negative")
    step = 0
    if count >= 5:
        step += 1
    if count >= 10:
        step += 1
    return ["small", "medium", "large"][step]
```
