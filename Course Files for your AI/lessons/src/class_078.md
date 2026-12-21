---
format: deep
prereq: Lesson 047 (cooperative subclass hooks), Lesson 048 (metaclasses and class keywords) and Lesson 077 (cooperative methods and the MRO).
recall-answer: The MRO of `Copy` is **`Copy, Branch, Reviewed, Receipt, object`**. Inside `Branch`, `super()` on a `Copy` instance reaches **`Reviewed`** next, because lookup continues in the receiver's MRO. On a plain `Branch` instance it reaches **`Receipt`**.
recall-check: ["copy\\W+branch\\W+reviewed\\W+receipt", "reviewed"]
---
**What you'll be able to do after this lesson**

- Keep three jobs apart: registering a class, constructing an instance and approving a release.
- Register every new subclass at definition time with `__init_subclass__` and a class keyword.
- Consume the keyword a hook owns and forward the rest to `object.__init_subclass__`.
- Reject a duplicate key so the first approved class stays selected.
- Choose between a metaclass, a subclass hook and a class decorator, and say when each one runs.
- Design a test that tells a registry of classes apart from a registry of shared instances.

**Recall · 2 minutes** In Lesson 077, `class Copy(Branch, Reviewed)` where both bases inherit `Receipt`. Write the MRO of `Copy`. Inside `Branch`, which class does `super()` reach next on a `Copy` instance, and which on a plain `Branch` instance?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: who should create the formatter?

Meridian's circulation desk prints the same item code in several styles. A short key picks the style: `plain` prints `B7` as it is, and `badge` prints `[B7]`. The desk code should only say *which* style it wants. It should not need to import or name every formatter class, and maintainers should be able to add a new style without editing the desk.

Recall how a dictionary can connect a name with a callable: `{"plain": str.strip}` lets you look a function up by its key and then call it. Today the values are **classes**. You'll register each class automatically when it is defined, build a fresh instance on every request, and stop a duplicate key from silently replacing a style that was already approved.

## 1 · Separate registration from construction

Two small pieces share the work:

- A **registry** stores the association between a key and an object. Ours is a plain dictionary, `formats`, whose values are classes.
- A **factory** is a function that selects a class by key and calls it: `formats[key]()`. It creates the object the caller asked for.

Storing classes, not instances, matters. Calling a class makes a new object each time, so two separate requests get two **independent** formatters. If the registry stored one ready-made formatter instead, every caller would share it, along with any state it keeps.

The registry should contain only reviewed, local implementations, written in the course code. The key arrives from the desk, but it is only ever used to look something up in that dictionary. Never turn an arbitrary user string into a module name, an import or an expression to evaluate. An unknown key should simply fail with `KeyError`.

**Predict.**

```quiz
The registry holds `{"badge": Badge}`. What does `formats["badge"]()` give you?
- The class `Badge` itself
* A new `Badge` instance
- The same `Badge` instance as the previous call
```

```quiz
The desk asks for the key `"seal"`, which no class registered. What should `formats["seal"]()` do?
- Import a module named `seal` and try again
- Return `None` so the desk can print nothing
* Raise `KeyError` before any formatter is constructed
```

## 2 · Register a formatter

When a class is defined, Python calls the `__init_subclass__` hook inherited from its parents, with the **new class** as `cls`. The hook is an implicit class method, so you write no decorator. It runs for **subclasses** only: defining `Formatter` itself does not call `Formatter.__init_subclass__`.

Keywords written in a class header, such as `key="badge"`, are passed to that hook. A cooperative hook names the keyword it owns, here as keyword-only `key`, and passes whatever remains in `**rest` along the chain with `super().__init_subclass__(**rest)`. The default hook, `object.__init_subclass__`, accepts **no** extra keywords, so anything left over makes it raise `TypeError`.

Predict which statement first changes the dictionary. Then count the number of instances made and compare their identities.

```python
formats = {}
class Formatter:
    def __init_subclass__(cls, *, key, **rest):
        super().__init_subclass__(**rest)
        if key in formats:
            raise ValueError("duplicate format")
        formats[key] = cls
class Badge(Formatter, key="badge"):
    def render(self, code):
        return f"[{code}]"
def make(key):
    return formats[key]()
print(sorted(formats))
a = make("badge")
b = make("badge")
print(a.render("B7"), a is b)
```

The `class Badge` statement registers `Badge` before either request: the first line prints `['badge']`. `Formatter` is not in the list, because the hook never runs for the class that defines it. The factory calls the stored class twice, so two instances exist and nothing is cached. The second line prints `[B7] False`.

Trace the keyword: `key="badge"` travels from the header into the parameter `key`, so it is **not** in `rest`. `rest` is empty, and `object.__init_subclass__` receives nothing. An unknown key such as `make("seal")` raises `KeyError` at `formats[key]`, before any construction happens.

**Predict.**

```quiz
When does `formats` first contain `"badge"`?
* When the `class Badge` statement finishes running its hook
- When `make("badge")` runs for the first time
- When `a.render("B7")` is called
```

```quiz
Why does the hook take `key` as a named parameter instead of leaving it in `**rest`?
- So that `Badge` instances can read `self.key`
* So `key` is consumed here and never reaches `object.__init_subclass__`, which accepts no extra keywords
- Because class keywords must always be keyword-only
```

## 3 · Compare customization points

Python offers several places to step into class creation. They run in a fixed order:

- A metaclass's `__prepare__` supplies the **namespace** the class body will fill. It runs before the body.
- The class body runs and fills that namespace.
- The metaclass's `__new__` can inspect the finished namespace, then calls `type.__new__` to build the class. Inside that construction, with the normal `type` machinery, the parents' `__init_subclass__` hook runs.
- The metaclass's `__init__` initializes the new class.
- A class decorator is applied last, to the finished class.

Run this trace and compare it with the list. The line numbers in the output are the order above.

```runbox
# Who runs when: metaclass, subclass hook, decorator
class Meta(type):
    @classmethod
    def __prepare__(mcls, name, bases, **kw):
        print("1 prepare", name)
        return {}
    def __new__(mcls, name, bases, ns, **kw):
        print("3 new sees", sorted(k for k in ns if not k.startswith("__")))
        return super().__new__(mcls, name, bases, ns, **kw)
    def __init__(cls, name, bases, ns, **kw):
        print("5 init", name)
        super().__init__(name, bases, ns, **kw)

class Formatter(metaclass=Meta):
    def __init_subclass__(cls, *, key, **rest):
        super().__init_subclass__(**rest)
        print("4 hook", cls.__name__, key)

def reviewed(cls):
    print("6 decorator", cls.__name__)
    return cls

@reviewed
class Plain(Formatter, key="plain"):
    print("2 body runs")
    def render(self, code):
        return code

print("7 done", type(Plain).__name__, Plain().render("B7"))
```

```output
1 prepare Formatter
3 new sees []
5 init Formatter
1 prepare Plain
2 body runs
3 new sees ['render']
4 hook Plain plain
5 init Plain
6 decorator Plain
7 done Meta B7
```

The first three lines come from creating `Formatter` itself: the metaclass works on every class it makes, but there is no step 4, because `Formatter` is not a subclass of itself. For `Plain` all six steps appear in order. `Plain` names no metaclass, yet `Meta` runs, because Python picks the metaclass from the bases.

Each customization point fits a different decision:

- **Only two existing classes should opt in.** An explicit decorator, such as `@register("plain")`, is easy to review: the registration is visible on the class it affects.
- **Every descendant must follow the rule.** A subclass hook is a direct fit. Subclasses inherit it, so nobody can forget to register.
- **The body needs a special namespace while it executes**, for example a mapping that rejects a name defined twice. Only `__prepare__` can do that. A hook or a decorator receives the class after the body has already run, which is too late.

**Predict.**

```quiz
A rule must catch a method name written twice in the same class body. Which hook can see the second assignment as it happens?
- A class decorator
- `__init_subclass__`
* The metaclass's `__prepare__`, by supplying a custom mapping
```

## 4 · Worked example: protect the first entry, and keep callers apart

This version adds `Plain`, tries to define a rival under `badge`, and builds a second dictionary, `shared`, that stores one ready-made instance per key. Every formatter keeps a `history` list of the codes it has shown. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: a class registry versus a shared-instance registry
classes, shared = {}, {}

class Formatter:
    def __init_subclass__(cls, *, key, **rest):
        super().__init_subclass__(**rest)
        if key in classes:
            raise ValueError(f"duplicate format: {key}")
        classes[key] = cls
        shared[key] = cls()          # one stored object, reused forever

    def __init__(self):
        self.history = []

    def show(self, code):
        self.history.append(code)
        return self.render(code)

class Plain(Formatter, key="plain"):
    def render(self, code):
        return code

class Badge(Formatter, key="badge"):
    def render(self, code):
        return f"[{code}]"

try:
    class Rival(Formatter, key="badge"):
        def render(self, code):
            return "?"
except ValueError as err:
    print("rejected:", err)

def make(key):
    return classes[key]()

def make_shared(key):
    return shared[key]

east, west = make("badge"), make("badge")
east.show("B7")
print(east is west, east.history, west.history)

east, west = make_shared("badge"), make_shared("badge")
east.show("B7")
print(east is west, east.history, west.history)
print(sorted(classes), classes["badge"].__name__, make("plain").show("K2"))
```

```output
rejected: duplicate format: badge
False ['B7'] []
True ['B7'] ['B7']
['badge', 'plain'] Badge K2
```

The hook raises before it touches either dictionary, so the `class Rival` statement fails, the name `Rival` is never bound, and `classes["badge"]` is still `Badge`. Put the `if` check **after** the assignment and the rival would silently replace the approved class.

**Predict.**

```quiz
In the shared registry, the East desk shows `B7`. Why does the West desk's history also contain `B7`?
* Both requests returned the same stored object
- `history` is a class attribute shared by every `Badge`
- `make_shared` copies the East formatter's history into each new instance
? They share one `history` list.
```

The two middle lines are the test that tells the registries apart. From the class registry, `east` and `west` are different objects, and a code shown by one stays out of the other's history. From the shared registry, both names point to **one** object, so the East desk's `B7` leaks into the West desk's history. A good test checks identity (`is`) **and** that a change to one result leaves the other unchanged.

Now add `class Bare(Formatter): pass` after `Badge`, and predict the error and whether `classes` changes.

## 5 · Registries and factories on one card

**Predict.**

```quiz
`class Bare(Formatter): pass` gives no `key`. What happens?
- `Bare` is registered under the key `None`
* `TypeError` during the class statement
- Nothing until `make("Bare")` is called
? The hook's required keyword-only `key` is missing.
```

| Piece | Job | Runs |
|---|---|---|
| class header `key="badge"` | names the key | when the class statement runs |
| `__init_subclass__(cls, *, key, **rest)` | consumes `key`, forwards `rest`, rejects duplicates, registers `cls` | once per subclass, at definition |
| `formats` dictionary | maps reviewed keys to classes | lookup at each request |
| `make(key)` | looks up a class and calls it | at each request; `KeyError` if unknown |
| release approval | a person decides the class may ship | outside the code, before it is merged |

The rule for the day: **register classes when they are defined, construct a fresh instance when one is requested, and never let a later definition overwrite an approved key.**

**Independent practice** Add a `Plain` formatter with its own key to the Section 2 code and check that both formats work. Attempt to define another class under `badge` inside a `try` block, catch `ValueError` and verify that `make("badge")` still builds a `Badge`. Predict what happens if you omit the key entirely, and what happens if you add `colour="red"` to a header. Then write a short test that distinguishes a class registry from a registry of shared instances, and explain in a comment how state could leak from one branch to another if the same mutable formatter were reused.

## 6 · Exit ticket

In two or three sentences: **Trace the keyword `key` from a class header into the hook. Explain why registration, instance construction and release approval are separate decisions.** Save your answer to `submissions/lesson_078_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Customizing class creation](https://docs.python.org/3.12/reference/datamodel.html#object.__init_subclass__) in the Python data model. Find the sentence saying the hook is an implicit class method, and the note about class keywords and `object.__init_subclass__`. Pairs with Sections 2 and 3.

**Coming up:** HW-029, the receipt chain, is due **{date:homework-HW-029}, 11:59 p.m. CT**. The Pack 26 lab, the Meridian formatter factory, and the Pack 26 quiz are on **{date:lab-Week-26}**. Before the lab, draw the path from a class definition to a later factory call. Pack 27 starts on {date:class-L079} with [Lesson 079: send values through a generator](../week_27/class_079.html).

Python 3.12 · Subclass hooks | https://docs.python.org/3.12/reference/datamodel.html#object.__init_subclass__
