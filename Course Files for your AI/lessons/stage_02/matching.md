# W5 · Match a request by shape

**0–4 min · Recall.** How many checks would you write with if statements to validate the action, field count and quantity of a request? Today you will classify a structured request and reason about the first case selected.

**Version check.** This demonstration requires Python 3.10 or later. If your interpreter is older, use the paper trace below. An older parser can reject the entire file with SyntaxError before any statement runs.

**4–10 min · Separate structure from policy.** A match statement evaluates its subject and considers cases from the top. A literal checks a value. A capture name binds part of the subject. An optional guard runs after the pattern matches. When a guard fails, Python considers later cases. Only the first successful suite runs. The wildcard `_` accepts anything without storing a value.

**10–18 min · Predict the route.**

```python
def route(request):
    match request:
        case ["loan", tag, n] if isinstance(n, int) and not isinstance(n, bool) and n > 0:
            return ("loan", tag, n)
        case ["loan", _, _]:
            return "bad count"
        case ["return", tag]:
            return ("return", tag)
        case _:
            return "unknown"

for request in [["loan", "M", 2], ("return", "N"), ["loan", "K", 0], "loan"]:
    print(route(request))
```

The first case captures M and 2. The return tuple also matches the two-element sequence pattern. The zero passes the shape check and fails the guard, so the second case reports bad count. Plain text falls through. A sequence pattern like this does not unpack a string into characters. The guard explicitly excludes booleans because bool is an int subclass. The exercise assumes fictional tags and does not validate tag contents.

**18–24 min · Paper trace.** Make columns for subject, shape, guard and outcome. Trace `["loan", "R", True]`, `["loan", "R"]`, `["return", "K", 1]` and `["loan", "M", "3"]`. Predict the effect of placing the unguarded three-field loan case first.

**24–28 min · Independent practice.** Add a case accepting either `["hold", tag]` or `["reserve", tag]` with the same outcome. Combine alternatives with `|` and bind the same name on each side. Test both forms and a missing tag. Explain why an unquoted name in place of a string literal would capture an unexpected action.

**28–30 min · Exit.** Give an example of a shape that matches while its guard fails. When would a plain if condition be easier to read?

Read [match Statements](https://docs.python.org/3/tutorial/controlflow.html#match-statements). [Workshops](README.md)
