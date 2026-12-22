# HW-019
## All three arguments in one call
Labels: common
`type(name, bases, members)` creates a class. The comma in `(Label,)` matters: without it, the brackets would not make a tuple. `display` is stored under the name `show`, and because it lives in the class, Python passes the instance to it as `self`.
```python
def display(self):
    return self.branch + "/" + self.code


def make_label(branch):
    clean = branch.strip()
    if not clean:
        raise ValueError("the branch is blank")
    return type(clean + "Label", (Label,), {"branch": clean, "show": display})
```
## Prepare the pieces, then build
Each argument of `type` gets a name first. The dictionary `members` holds what you would normally write inside the class body. This version is the easiest one to extend with another attribute or method.
```python
def display(self):
    return f"{self.branch}/{self.code}"


def make_label(branch):
    clean = branch.strip()
    if clean == "":
        raise ValueError("the branch is blank")
    name = f"{clean}Label"
    bases = (Label,)
    members = {}
    members["branch"] = clean
    members["show"] = display
    return type(name, bases, members)
```
## Build an empty class, then add to it
`type` can also create a class with nothing in it. A class is an object, so you can give it attributes afterwards, one line each. The result is the same: `show` still finds `branch` through the instance.
```python
def display(self):
    return "/".join([self.branch, self.code])


def make_label(branch):
    clean = branch.strip()
    if clean:
        made = type(clean + "Label", (Label,), {})
        made.branch = clean
        made.show = display
        return made
    raise ValueError("the branch is blank")
```

# LAB-16
## Check first, then pass on
Labels: common
Each piece takes the one keyword it knows and sends the rest on with `**options`. `Directory` calls `super()` **before** it stores anything. If a later step fails, no half-finished entry stays behind.
```python
class Form(type):
    def __new__(mcls, name, bases, namespace, *, revision, **options):
        if type(revision) is not int:
            raise TypeError("revision must be a plain whole number")
        if revision < 1:
            raise ValueError("revision starts at 1")
        if "version" in namespace:
            raise ValueError("version is set by the form")
        namespace["version"] = revision
        return super().__new__(mcls, name, bases, namespace, **options)


class Zone:
    def __init_subclass__(cls, *, zone, **options):
        clean = zone.strip()
        if not clean:
            raise ValueError("the zone is blank")
        super().__init_subclass__(**options)
        cls.zone = clean


class Directory:
    entries = {}

    def __init_subclass__(cls, *, key, **options):
        super().__init_subclass__(**options)
        if key in Directory.entries:
            raise ValueError("this key is taken")
        Directory.entries[key] = (cls, cls.zone, cls.version)
```
## Keep the rules in small functions
The checks move into two functions that return a clean value or raise an error. The hooks then show only the order of the steps. The rules can be tested without creating a class at all.
```python
def checked_revision(revision):
    if isinstance(revision, bool) or not isinstance(revision, int):
        raise TypeError("revision must be a plain whole number")
    if revision < 1:
        raise ValueError("revision starts at 1")
    return revision


def checked_zone(zone):
    clean = zone.strip()
    if clean == "":
        raise ValueError("the zone is blank")
    return clean


class Form(type):
    def __new__(mcls, name, bases, namespace, *, revision, **options):
        if "version" in namespace:
            raise ValueError("version is set by the form")
        namespace["version"] = checked_revision(revision)
        return super().__new__(mcls, name, bases, namespace, **options)


class Zone:
    def __init_subclass__(cls, *, zone, **options):
        cls.zone = checked_zone(zone)
        super().__init_subclass__(**options)


class Directory:
    entries = {}

    def __init_subclass__(cls, *, key, **options):
        super().__init_subclass__(**options)
        entry = (cls, cls.zone, cls.version)
        if key in Directory.entries:
            raise ValueError("this key is taken")
        Directory.entries[key] = entry
```
## Look before you store
Here `Form` creates the class first and hands it back at the end, which gives you a place to work with the finished class. `Directory` asks `.get(key)` who is already there. The entry is written only when the answer is `None`.
```python
class Form(type):
    def __new__(mcls, name, bases, namespace, *, revision, **options):
        if type(revision) is not int:
            raise TypeError("revision must be a plain whole number")
        if revision < 1 or "version" in namespace:
            raise ValueError("revision starts at 1 and version is reserved")
        namespace["version"] = revision
        made = super().__new__(mcls, name, bases, namespace, **options)
        return made


class Zone:
    def __init_subclass__(cls, *, zone, **options):
        super().__init_subclass__(**options)
        clean = zone.strip()
        if clean:
            cls.zone = clean
        else:
            raise ValueError("the zone is blank")


class Directory:
    entries = {}

    def __init_subclass__(cls, *, key, **options):
        super().__init_subclass__(**options)
        first = Directory.entries.get(key)
        if first is None:
            Directory.entries[key] = (cls, cls.zone, cls.version)
        else:
            raise ValueError("this key is taken")
```
