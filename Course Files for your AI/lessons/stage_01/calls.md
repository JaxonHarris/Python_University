# Workshop 8 · Design a reusable order function

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

How does returning a result differ from printing it?

## 3–11 minutes · Read the rule

A def statement binds a function name when execution reaches the definition. Use identifier rules and a descriptive name. Indent the body. The body runs when called. Define a repeated calculation once so that later rule changes have a single home. Return exits the call immediately. A bare return or reaching the end yields None, useful for an absent result. Printing displays text and also returns None.

A parameter names an input in the definition. Arguments supply actual values. Put ordinary positional arguments before named ones. A default applies if the caller omits that parameter. Missing a required value or supplying it twice fails at call time. An ordinary positional argument after an explicit keyword is a syntax error. Extra positional arguments collect into the tuple `*args` and extra named ones into the dictionary `**kwargs`. The stars determine the behavior.

A namespace associates names with objects. Look for names locally, then in enclosing function scopes, module globals and built-ins. Assignment normally creates a local name throughout the function, hiding a same-named global. To deliberately update a module variable named visits, put `global visits` before `visits += 1` inside the function. Shared state makes calls depend on earlier calls. Prefer passing and returning values.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
rate = 9

def order(name, rate=2, *extra, **notes):
    if rate < 0:
        return None
    total = rate
    for charge in extra:
        total += charge
    for key, value in notes.items():
        print(key, value, sep="=", end=" ")
    return name, total

print(order("mint"))
label, cost = order("dill", 3, 4, 1, site="E")
print(label, cost + 1)
print(rate, order(name="pea", rate=-1))
```

Compare your trace with this output.

```text
('mint', 2)
site=E dill 9
9 None
```

The default rate is local. The second call binds extra to (4, 1) and notes to a one-entry mapping. The print inside the function ends with a space, so the caller finishes that line. Two returned values travel as a tuple that the caller unpacks. Change the site and add a second note. Trace the order of display.

## 18–28 minutes · Independent checks

**G4.1.1** Define a reusable function called double_count with one parameter that returns twice its value. Trace a call before and after the definition in separate fresh programs.

**G4.1.2** Write a function returning a count and its double together for positive input. For other input let it fall through. Assign and use both returned values. Explain why printing cannot replace return.

**G4.1.3** Given `def tag(name, size=2):` with body `print(name, size, sep="-", end="!")`, trace `tag("A")` and `tag("B", size=4)`. Explain failures for `tag()`, `tag("A", name="B")` and `tag(name="A", 2)`.

**G4.1.4** Design a signature with required bed, default count, extra counts and arbitrary labeled notes. Trace a call with two extra counts and one note. How would you visit each collection?

**G4.1.5** A module sets visits to 10. A function assigns visits to 1. What value remains outside after calling? How can the function deliberately change it, and what risk follows?

## 28–30 minutes · Teach back

Explain what a caller receives when execution falls off the end. Record one change you tested and its effect. [Return to the workshop map](garden.md).
