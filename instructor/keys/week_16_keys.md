# Pack 16 · Instructor only

## HW-019 · 20 points

Class construction 6, cleanup and rejection 4, method 4, tests 4, explanation and evidence 2. A function stored in the class namespace binds the instance on access. Each class owns its branch. Each instance stores its code through the inherited initializer.

```python
import unittest

class Label:
    def __init__(self, code):
        self.code = code

def display(self):
    return self.branch + "/" + self.code

def make_label(branch):
    branch = branch.strip()
    if not branch:
        raise ValueError("blank")
    return type(branch + "Label", (Label,), {"branch": branch, "show": display})

class FactoryTests(unittest.TestCase):
    def test_class(self):
        bay = make_label(" Bay ")
        self.assertTrue(issubclass(bay, Label))
        self.assertEqual(bay.__name__, "BayLabel")
        self.assertIsNot(bay, make_label("Bay"))
    def test_branches(self):
        a, b = [make_label(s) for s in (" Bay ", "Hill")]
        self.assertEqual([a("T1").show(), b("T1").show()], ["Bay/T1","Hill/T1"])
    def test_instances(self):
        cls = make_label("Bay")
        x, y = cls("A"), cls("B")
        self.assertEqual((x.show(), y.show()), ("Bay/A","Bay/B"))
    def test_blank(self):
        with self.assertRaises(ValueError):
            make_label("  ")

if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Metaclass 10, cooperation 10, registry integrity 8, tests 10, trace and evidence 2. After the Bay body, Form supplies version. During delegation Directory enters, Zone validates and delegates to object. Zone sets the field on return. Directory writes the entry before Form returns. This ordering protects against the specified hook failures. A later failing class decorator would require separate handling.

```python
import unittest

class Form(type):
    def __new__(mcls, name, bases, namespace, *, revision, **options):
        if type(revision) is not int:
            raise TypeError("revision")
        if revision < 1:
            raise ValueError("revision")
        if "version" in namespace:
            raise ValueError("reserved")
        namespace["version"] = revision
        return super().__new__(mcls, name, bases, namespace, **options)

class Zone:
    def __init_subclass__(cls, *, zone, **options):
        clean = zone.strip()
        if not clean:
            raise ValueError("zone")
        super().__init_subclass__(**options)
        cls.zone = clean

class Directory:
    entries = {}
    def __init_subclass__(cls, *, key, **options):
        super().__init_subclass__(**options)
        if key in Directory.entries:
            raise ValueError("duplicate")
        Directory.entries[key] = (cls, cls.zone, cls.version)

class RegistryTests(unittest.TestCase):
    def setUp(self):
        Directory.entries.clear()
    def test_success(self):
        class Bay(Directory, Zone, metaclass=Form, revision=2, zone=" East ", key="B"):
            pass
        expected = {"B": (Bay, "East", 2)}
        self.assertEqual(Directory.entries, expected)
        Bay()
        Bay()
        self.assertEqual(Directory.entries, expected)
    def test_duplicate(self):
        class First(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X"):
            pass
        with self.assertRaises(ValueError):
            class Next(Directory, Zone, metaclass=Form, revision=2, zone="B", key="X"):
                pass
        self.assertEqual(Directory.entries, {"X": (First,"A",1)})
    def test_reserved(self):
        with self.assertRaises(ValueError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X"):
                version = 5
        self.assertEqual(Directory.entries, {})
    def test_revision(self):
        for value, error in [(0,ValueError),(-1,ValueError),(True,TypeError),(2.0,TypeError)]:
            with self.subTest(value=value):
                with self.assertRaises(error):
                    class Bad(Directory, Zone, metaclass=Form, revision=value, zone="A", key="X"):
                        pass
                self.assertEqual(Directory.entries, {})
    def test_blank(self):
        with self.assertRaises(ValueError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone=" ", key="X"):
                pass
        self.assertEqual(Directory.entries, {})
    def test_extra(self):
        with self.assertRaises(TypeError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X", extra=True):
                pass
        self.assertEqual(Directory.entries, {})

if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

One point each for result and justification.

1. T8. The namespace was copied before the dictionary entry was replaced.
2. Base.__init__ is inherited through Tag's base tuple.
3. Tag and type. The first is an instance's class and the second is its class's metaclass.
4. TypeError. The expression is a class object where a tuple is required.
5. body, start, 4 K, finish on separate lines. The hook runs inside type.__new__.
6. Nothing extra. The hook acts during subclass creation.
7. Map, created by Meta. The hook receives the new subclass.
8. TypeError. Shelf's required row never reaches the hook.
9. object.__init_subclass__ raises TypeError because the other layers forwarded the unused keyword.
10. 4. Meta replaces the body entry after the body runs and before delegating.

## Recovery

Check class construction using HW and Q1–4, hook timing and delegation with the lab and Q5–10. Below 85% on a skill, draw the namespace and option dictionary at each call. Use a fresh branch and swapped hook responsibilities for a new assessment under course retake rules.
