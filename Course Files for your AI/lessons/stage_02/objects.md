# W2 · Inspect an object without guessing

**0–4 min · Recall.** Draw two instances and one shared class. What would happen if both instances used the same list? Today you will trace attribute lookup and prevent two sources of accidental sharing.

**4–10 min · Distinguish the namespaces.** For the ordinary data fields here, lookup checks the instance before the class and its bases. A method called on the instance receives that same object as self. A single leading underscore signals an internal detail by convention. A name starting with two underscores and without a double-underscore ending is usually rewritten inside the class definition. This name mangling prevents many accidental clashes with subclasses. It provides no secrecy.

**10–17 min · Predict the keys.**

```python
class Bin:
    site = "West"
    def __init__(self, tags=None):
        self.tags = [] if tags is None else list(tags)
        self.__limit = 3

    def capacity(self):
        return self.__limit

class Tray(Bin):
    def __init__(self, tags=None):
        super().__init__(tags)
        self.__limit = 1

source = ["A"]
t = Tray(source)
source.append("B")
print(t.tags, t.capacity(), sorted(vars(t)))
print(Tray.__name__, Tray.__bases__[0].__name__, Tray.__module__)
print(hasattr(t, "site"), "site" in vars(t), getattr(t, "zone", "?"))
```

Run directly. Expect one tag and capacity 3. The keys are `_Bin__limit`, `_Tray__limit` and `tags`. Each method uses its defining class's spelling. The metadata line identifies Tray, Bin and `__main__`. The last line gives True, False and ?. The site is inherited. The default handles a missing zone. Inspect `vars(Bin)` for class definitions or `dir(t)` for a wider list of names.

**17–22 min · Test ownership.** A default list in a parameter is created once when the function is defined. Here None lets each call create a fresh list. Copying the supplied iterable also isolates later additions. This shallow copy still shares nested mutable elements. The initializer configures an existing instance and must return None. A non-None return during construction raises TypeError.

**22–28 min · Independent practice.** Create two empty trays. Add to only one. Assign an instance site, inspect it with vars, then remove that instance attribute with `del t.site` and look again. Give Tray an override of capacity that returns its own limit. Show what a loop calling capacity on a Bin and a Tray prints. Compare `isinstance(t, Bin)`, `type(t) is Bin` and `issubclass(Tray, Bin)`.

**28–30 min · Exit.** Explain why the subclass's new field failed to change the inherited method and why editing a mangled field directly makes client code fragile.

Read [Private Variables](https://docs.python.org/3/tutorial/classes.html#private-variables) and [Built-in functions](https://docs.python.org/3/library/functions.html#vars). [Workshops](README.md)
