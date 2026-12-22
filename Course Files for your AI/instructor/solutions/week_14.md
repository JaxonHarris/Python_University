# HW-017
## The base class does the shared work
Labels: common
`show` cleans, checks and adds "Desk ". Only the part that differs, `_name`, is left to the subclasses. Because `_name` is abstract, Python refuses `Label()`.
```python
class Label(ABC):
    def show(self, branch: str) -> str:
        clean = branch.strip()
        if not clean:
            raise ValueError("the branch name is blank")
        return "Desk " + self._name(clean)

    @abstractmethod
    def _name(self, branch: str) -> str:
        pass


class Plain(Label):
    def _name(self, branch: str) -> str:
        return branch


class Loud(Label):
    def _name(self, branch: str) -> str:
        return branch.upper()
```
## A separate step for the check
The check moves into its own method, `_clean`. `show` then reads like a recipe: clean the name, let the subclass shape it, add the word in front. A new rule, such as a maximum length, would go into `_clean`.
```python
class Label(ABC):
    def _clean(self, branch: str) -> str:
        clean = branch.strip()
        if clean == "":
            raise ValueError("the branch name is blank")
        return clean

    def show(self, branch: str) -> str:
        name = self._name(self._clean(branch))
        return " ".join(["Desk", name])

    @abstractmethod
    def _name(self, branch: str) -> str:
        raise NotImplementedError


class Plain(Label):
    def _name(self, branch: str) -> str:
        return branch


class Loud(Label):
    def _name(self, branch: str) -> str:
        return branch.upper()
```
## Good names first, documented hook
The good case returns inside the `if`. The abstract method has a docstring instead of `pass`. That is enough for a body, and it tells the next programmer what a subclass must return.
```python
class Label(ABC):
    def show(self, branch: str) -> str:
        clean = branch.strip()
        if clean:
            text = "Desk "
            text += self._name(clean)
            return text
        raise ValueError("give the branch a name")

    @abstractmethod
    def _name(self, branch: str) -> str:
        """Return the cleaned branch name the way this label shows it."""


class Plain(Label):
    def _name(self, branch: str) -> str:
        return branch


class Loud(Label):
    def _name(self, branch: str) -> str:
        loud = branch.upper()
        return loud
```
## Fill in the text with an f-string
Labels: preview L043
`f"Desk {...}"` puts the result of the call straight into the text. The rest of the class is the same as in the first solution.
```python
class Label(ABC):
    def show(self, branch: str) -> str:
        clean = branch.strip()
        if not clean:
            raise ValueError("the branch name is blank")
        return f"Desk {self._name(clean)}"

    @abstractmethod
    def _name(self, branch: str) -> str:
        pass


class Plain(Label):
    def _name(self, branch: str) -> str:
        return branch


class Loud(Label):
    def _name(self, branch: str) -> str:
        return branch.upper()
```

# LAB-14
## One helper that raises
Labels: common
`validate` holds the rules for a count in one place. `Report` lets its errors go to the caller. `batch` catches them, because a bad value is only one row to skip. The call to the provider stands outside the `try`, so a mistake inside a provider is never counted as a bad value.
```python
class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...


def validate(count):
    if type(count) is not int:
        raise TypeError("a plain whole number is needed")
    if count < 0:
        raise ValueError("a count cannot be negative")


class Report(ABC):
    def render(self, count: int) -> str:
        validate(count)
        return self._body(count)

    @abstractmethod
    def _body(self, count: int) -> str:
        pass


class Compact(Report):
    def _body(self, count: int) -> str:
        return str(count)


class Board(Report):
    def _body(self, count: int) -> str:
        return "Loans " + str(count)


class Partner:
    def __init__(self):
        self.calls = []

    def render(self, count: int) -> str:
        self.calls.append(count)
        return "Partner " + str(count)


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    results = []
    rejected = 0
    for value in values:
        try:
            validate(value)
        except (TypeError, ValueError):
            rejected += 1
            continue
        text = provider.render(value)
        if not isinstance(text, str):
            raise TypeError("render must return text")
        results.append(text)
    return results, rejected
```
## Write the checks where they are used
No helper this time. `Report` needs two different errors, and `batch` needs only yes or no, so each one has its own short check. You can read every class without jumping around. The price: a new rule has to be changed in two places.
```python
class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...


class Report(ABC):
    def render(self, count: int) -> str:
        if type(count) is not int:
            raise TypeError("a plain whole number is needed")
        if count < 0:
            raise ValueError("a count cannot be negative")
        return self._body(count)

    @abstractmethod
    def _body(self, count: int) -> str:
        pass


class Compact(Report):
    def _body(self, count: int) -> str:
        return str(count)


class Board(Report):
    def _body(self, count: int) -> str:
        return "Loans " + str(count)


class Partner:
    def __init__(self):
        self.calls = []

    def render(self, count: int) -> str:
        self.calls.append(count)
        return "Partner " + str(count)


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    results = []
    rejected = 0
    for value in values:
        if type(value) is int and value >= 0:
            text = provider.render(value)
            if not isinstance(text, str):
                raise TypeError("render must return text")
            results.append(text)
        else:
            rejected += 1
    return results, rejected
```
## Sort the good values out first
`is_count` answers True or False. `batch` uses it to make a list of the good values, and the number of bad ones is the difference between the two lengths. After that, the loop deals only with the provider.
```python
class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...


def is_count(value):
    return type(value) is int and value >= 0


class Report(ABC):
    def render(self, count: int) -> str:
        if is_count(count):
            return self._body(count)
        if type(count) is int:
            raise ValueError("a count cannot be negative")
        raise TypeError("a plain whole number is needed")

    @abstractmethod
    def _body(self, count: int) -> str:
        pass


class Compact(Report):
    def _body(self, count: int) -> str:
        return str(count)


class Board(Report):
    def _body(self, count: int) -> str:
        return " ".join(["Loans", str(count)])


class Partner:
    def __init__(self):
        self.calls = []

    def render(self, count: int) -> str:
        self.calls.append(count)
        return " ".join(["Partner", str(count)])


def batch(provider: Renderer, values: list) -> tuple[list[str], int]:
    good = [value for value in values if is_count(value)]
    results = []
    for value in good:
        text = provider.render(value)
        if isinstance(text, str):
            results.append(text)
        else:
            raise TypeError("render must return text")
    return results, len(values) - len(good)
```
