---
format: deep
prereq: Lesson 118 (following a field through copies), Lesson 015 (sets and membership) and Lesson 105 (deciding with incomplete evidence).
recall-answer: The loop printed **`desk trace`** and **`trace snapshot`**. The token reaches the trace and then the **snapshot**, so checking only the report would miss both copies.
recall-check: ["trace", "snapshot"]
---
**What you'll be able to do after this lesson**

- Separate the fields a purpose requires from the fields it permits.
- Read the direction of a set difference: `required - observed` is not `observed - required`.
- Report missing fields and extra fields as two different findings.
- Use `<=` to check that a rule's required fields are all permitted.
- Explain what a comparison of field names cannot verify about the values.

**Recall · 2 minutes** In Lesson 118, the loop over `flows.items()` printed every arrow that carries a token. Which two lines did it print, and which copy would you miss by inspecting only the report?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a new use for old data

A manager proposes sending the incident trace to a staffing analyst. Recall which fields the trace contains from Lesson 118: a token, a branch and a status. What does the analyst actually need to estimate demand by branch? Write down your list before you read on.

Today you'll compare the observed field set with a purpose-specific rule and report two different kinds of mismatch: fields the analyst needs but doesn't get, and fields the copy carries but shouldn't.

## 1 · Separate necessity from permission

A purpose should describe a decision someone will make. For staffing, a branch and a daily visit count may be essential. A broad shift label might be useful for a particular approved analysis. A request token contributes nothing to a daily total.

List **required** fields and **permitted** fields independently:

- Every required field must also be permitted. In set terms, `required <= permitted` must be `True`; `<=` on sets means "is a subset of".
- An optional permitted field can still deserve removal when a particular report does not need it.
- If no rule exists for a purpose, pause the transfer for owner review. Do not treat a missing rule as unrestricted permission.

A rule that permits nothing is different from a missing rule. A defined purpose with an empty permitted set is an owner's answer: this purpose gets no fields. A missing purpose is a question nobody has answered yet.

**Predict.**

```quiz
Staffing requires `{"branch", "visits"}` and permits those two plus `"shift"`. What is `required <= permitted`?
- `False`, because the permitted set is larger
- `{"shift"}`, the field that differs
* `True`: every required field is also permitted
```

```quiz
A transfer arrives for a purpose that has no rule at all. What should happen?
* Pause it for owner review: a missing rule is not permission
- Allow it, because nothing forbids it
- Allow only the fields that other purposes permit
```

## 2 · Read the direction of subtraction

`a - b` keeps the elements of `a` that are not in `b`. The left-hand set decides what can appear in the answer, so swapping the two sides asks a different question. Predict both lists. Then check whether omitting the optional field would change either one.

```python
required = {"branch", "visits"}
permitted = required | {"shift"}
observed = {"branch", "shift", "token"}
print(sorted(required - observed))
print(sorted(observed - permitted))
```

The output is `['visits']` and then `['token']`. Visits is missing. Token is extra. The first difference tests whether the analyst can do the task. The second checks whether the actual copy crosses the approved boundary. `required | {"shift"}` builds a **new** set, the union, so `required` itself is unchanged.

Removing shift from `observed` changes neither result: shift was never required, and it is permitted. Replacing token with visits solves both set differences for this example.

**Predict.**

```quiz
With the same sets, what is `sorted(observed - required)`?
- `['token']`
* `['shift', 'token']`
- `['visits']`
? It flags the permitted shift as well as the token.
```

```quiz
The copy carries the optional permitted field `"shift"`. Does it appear among the extra fields?
- Yes, because the task doesn't require it
- Only when `"token"` is also present
* No: `observed - permitted` removes every permitted field, optional or not
```

## 3 · Challenge a clean result

A branch field contains a full free-text staff note. Its **name** still passes the field comparison, because the sets hold names and never look at values. Write down a value rule that could catch the problem, such as checking that every value belongs to an approved branch directory.

Then consider the consequences of silently dropping every unrecognized branch from the counts. The totals would look clean and be wrong, and nobody would learn that notes were leaking into the field. Report the rows that fail the value rule instead of discarding them quietly.

**Predict.**

```quiz
A field named `branch` holds staff notes. Why does `observed - permitted` still come out empty?
* It compares field names only
- Sets ignore strings longer than one word
- `permitted` contains every possible field
? A separate value rule has to inspect the content.
```

## 4 · Worked example: review several purposes

The rules now sit in one dictionary: each purpose maps to a `(required, permitted)` pair. The `review` function returns the two sorted findings, or a message when the purpose has no rule. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: one observed copy, reviewed against several purposes
rules = {
    "staffing": ({"branch", "visits"}, {"branch", "visits", "shift"}),
    "diagnosis": ({"token", "status"}, {"token", "status", "branch"}),
    "survey": (set(), set()),
}

def review(rules, purpose, observed):
    if purpose not in rules:
        return "no rule: pause for owner review"
    required, permitted = rules[purpose]
    missing = sorted(required - observed)
    extra = sorted(observed - permitted)
    return missing, extra

observed = {"branch", "shift", "token"}
for purpose in ["staffing", "diagnosis", "survey", "marketing"]:
    print(purpose, review(rules, purpose, observed))
```

```output
staffing (['visits'], ['token'])
diagnosis (['status'], ['shift'])
survey ([], ['branch', 'shift', 'token'])
marketing no rule: pause for owner review
```

The same copy gives different findings for different purposes. Diagnosis may use the token but has no business with shift. The survey rule permits nothing, so every observed field is extra; that is an owner's answer. Marketing has no rule at all, so the function refuses to guess. Notice that `set()` is the empty set: `{}` would be an empty dictionary.

Now change the diagnosis rule so that it **requires** `"visits"` without permitting it, and predict the diagnosis line. The function reports `visits` as missing, but no copy could ever satisfy that rule, because sending visits would make it extra. Today's practice catches this.

## 5 · Purpose rules on one card

**Predict.**

```quiz
A rule requires `{"branch", "visits"}` but permits only `{"branch"}`. What is the right response?
- Send visits anyway, because it is required
* Pause and resolve the inconsistent rule with its owner; no transfer can satisfy it
- Drop visits from the copy, because it isn't permitted
```

| Code or term | What it gives you |
|---|---|
| `required - observed` | required fields the copy is missing |
| `observed - permitted` | fields the copy carries beyond the approved boundary |
| `required <= permitted` | `True` when the rule is consistent |
| `required.union({"shift"})` | a new set, the same union the pipe operator built in Section 2; neither set changes |
| `set()` | an empty set; `{}` is an empty dictionary |
| missing rule | a question for the owner, never permission |

The rule for the day: **put the set you are asking about on the left. Report missing and extra fields as separate findings, and treat names as only half the evidence.**

**Independent practice** Build a dictionary of rules for staffing and incident diagnosis, giving the second purpose permission to use a token. Write a function that rejects inconsistent rules, where required fields fall outside the permitted set, by raising `ValueError`. Try a missing purpose and a defined purpose that permits no fields. Explain why the two findings need different responses.

## 6 · Exit ticket

In two or three sentences: **A transfer is missing one required field and includes two unnecessary ones. Give the owner one action for each defect. Name something the set comparison cannot verify.** Save your answer to `submissions/lesson_119_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types, `set` and `frozenset`](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the built-in types. Find `issubset` and its `<=` operator, `union`, and `difference`, and note which operations need both operands to be sets. Pairs with Sections 1 and 2.

**Coming up:** HW-043, the copy inventory, is due **{date:homework-HW-043}, 11:59 p.m. CT**. On {date:class-L120}, continue with [Lesson 120: test for distinctive combinations](class_120.html).

Python 3.12 · Set operations | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
