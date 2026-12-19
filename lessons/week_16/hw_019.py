"""HW-019 · Branch label factory · 30 minutes, open-book
Due Thu Feb 25, 2027 by 11:59 p.m. CT.
Submit submissions/hw_019/hw_019.py with test results in comments.
Use fictional data. No source generation or execution from strings.
"""
import unittest


class Label:
    def __init__(self, code):
        self.code = code


def display(self):
    # TODO (4 min) Return branch and code separated by one slash.
    raise NotImplementedError


def make_label(branch):
    # TODO (11 min) Assume a trusted, single-word string. Strip outer
    # whitespace and reject a blank with ValueError. Use three-argument
    # type to return a fresh Label subclass named cleaned branch + "Label".
    # Provide the cleaned branch as class attribute branch and display as
    # method show. Keep Label's initializer. For input " Bay ", calling
    # show on an instance with code "T1" should produce "Bay/T1".
    raise NotImplementedError


class FactoryTests(unittest.TestCase):
    # TODO (15 min) Test class name and inheritance, two distinct branches
    # built before either is used, separate instance codes and blank input.
    # Check freshness on a repeated branch. Explain what makes show bind.
    def test_pending(self):
        self.fail("Write the factory tests")


if __name__ == "__main__":
    unittest.main()

# /20 · type and inheritance 6, cleaned branch and validation 4,
# bound method 4, tests 4, explanation and evidence 2.
