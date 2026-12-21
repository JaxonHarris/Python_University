# Pack 26 · Instructor only

## HW-029 · 20 points

Award 6 for cooperative delegation and output, 6 for independent cases, 5 for both traces and the direct-call counterexample, and 3 for explaining runtime contract limits.

```python
import unittest


class Base:
    def render(self, code):
        return code


class Stamp(Base):
    def render(self, code):
        return "OK " + super().render(code)


class Frame(Base):
    def render(self, code):
        return "[" + super().render(code) + "]"


class Desk(Frame, Stamp):
    pass


class Kiosk(Stamp, Frame):
    pass


class ReceiptTests(unittest.TestCase):
    def test_desk(self):
        self.assertEqual(Desk().render("B7"), "[OK B7]")

    def test_kiosk(self):
        self.assertEqual(Kiosk().render("B7"), "OK [B7]")

    def test_frame(self):
        self.assertEqual(Frame().render("B7"), "[B7]")

    def test_changed(self):
        self.assertEqual(Desk().render("P2"), "[OK P2]")
        self.assertEqual(Kiosk().render("P2"), "OK [P2]")


if __name__ == "__main__":
    unittest.main()
```

Desk searches Desk, Frame, Stamp, Base, object. Base returns the code, Stamp prefixes it and Frame brackets the combined result. Kiosk searches Kiosk, Stamp, Frame, Base, object. Its brackets enclose only the code. Calling Base directly from Frame would skip Stamp for Desk but give the expected standalone Frame result. A runtime protocol check for render cannot demonstrate the order of these transformations.

## Lab · 40 points

Award 10 for registration timing, key handling and cooperative forwarding, 8 for factory selection and fresh instances, 6 for isolation and duplicate preservation, 10 for independent tests, and 6 for interface reasoning and review ownership.

```python
import unittest


def new_family():
    registry = {}

    class Formatter:
        def __init_subclass__(cls, *, key, **rest):
            super().__init_subclass__(**rest)
            if not key or key in registry:
                raise ValueError("invalid key")
            registry[key] = cls

    def make(key):
        return registry[key]()

    return Formatter, make


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.base, self.make = new_family()

    def test_outputs(self):
        class Plain(self.base, key="plain"):
            def render(self, code):
                return code

        class Shout(self.base, key="PLAIN"):
            def render(self, code):
                return code.upper()

        self.assertEqual(self.make("plain").render("ab"), "ab")
        self.assertEqual(self.make("PLAIN").render("ab"), "AB")

    def test_timing(self):
        made = []

        class Badge(self.base, key="badge"):
            def __init__(self):
                made.append(self)

        self.assertEqual(made, [])
        first = self.make("badge")
        second = self.make("badge")
        self.assertIsNot(first, second)
        self.assertEqual(made, [first, second])

    def test_duplicate(self):
        class Original(self.base, key="desk"):
            pass

        with self.assertRaises(ValueError):
            class Other(self.base, key="desk"):
                pass
        self.assertIs(type(self.make("desk")), Original)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            class Empty(self.base, key=""):
                pass
        with self.assertRaises(TypeError):
            class Absent(self.base):
                pass
        with self.assertRaises(KeyError):
            self.make("")

    def test_isolation(self):
        other, build = new_family()

        class Bay(self.base, key="site"):
            pass

        with self.assertRaises(KeyError):
            build("site")

        class Hill(other, key="site"):
            pass

        self.assertIs(type(build("site")), Hill)
        self.assertIs(type(self.make("site")), Bay)

    def test_forward(self):
        class Region:
            def __init_subclass__(cls, *, region, **rest):
                super().__init_subclass__(**rest)
                cls.region = region

        class East(self.base, Region, key="east", region="E"):
            pass

        self.assertEqual(self.make("east").region, "E")


if __name__ == "__main__":
    unittest.main()
```

Accept a Protocol with an instance method `def render(self, code: str) -> str: ...`. An unrelated class with only a no-argument render method can pass a runtime-checkable member test yet reject the code argument. A structural type checker can flag that incompatible assignment. An invocation test must still verify output.

The hook applies automatically across a family. An explicit decorator suits selective registration, especially where the class hierarchy is outside the maintainer’s control. The local registry keeps the families separate. A maintainer reviews source, dependencies and tests before approving a new implementation. Registration alone is not an authorization decision.

## Quiz · 20 points

Give one point for a correct conclusion and one for the reason.

1. A protocol describes the common operation structurally without requiring shared inheritance.
2. The incomplete ABC child cannot be instantiated. An ordinary override may clear the abstract name even when the call signature is incompatible, leading to a later call failure.
3. The runtime check can see the required name without validating the parameter list. Passing code can then raise TypeError.
4. Yes. Every permitted string is an object, so the replacement accepts the required calls.
5. C, A, B, Root, object. The order preserves direct base priority and defers the shared ancestor until both branches precede it.
6. B for C and Root for A. Lookup continues in the concrete receiver’s MRO.
7. No. Neither candidate is a subtype of both required metaclasses. A common ancestor does not resolve the conflict.
8. The metaclass’s __prepare__ supplies the namespace. The decorator receives a class after body execution.
9. The default hook accepts no extra keywords. Consume key and forward only remaining arguments for other cooperative hooks.
10. History can leak between callers. Request two instances, check identity and verify a change to one history leaves the other unchanged.

## Recovery

Use Q1–4 and the protocol sketch for contracts, HW and Q5–7 for resolution order, and the factory lab with Q8–10 for creation hooks. Below 85% on a skill, trace a new incompatible call, reversed diamond or isolated registry before an equivalent retest. Keep attempts under course policy.
