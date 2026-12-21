# W8 · Review a proposed change

**0–4 min · Recall.** Would a test that checks only a valid tag detect a missing field? Today you will diagnose a defect from a traceback and decide what evidence a reviewer needs. This is an offline simulation. Do not send a message, upload data or change a live repository.

**4–10 min · Read the issue.** Meridian's fictional delivery desk accepts a dictionary. A missing tag, None or blank string means no tag. Return None in those cases. Strip outer spaces from any other string and preserve its case. Assume no other input types. An AI assistant proposes the following change and says it passes all tests.

```python
def tag(row):
    return row["tag"].strip()

assert tag({"tag": " A "}) == "A"
```

The one assertion passes. A separate run with an empty dictionary ends like this.

```text
  File "desk.py", line 2, in tag
    return row["tag"].strip()
KeyError: 'tag'
```

Start with the last line for the exception, then inspect the innermost frame and the calling input. A missing key prevents the method call entirely. A present None reaches the method lookup and fails differently. Spaces alone produce a value of the wrong kind without an exception. Trace these separately. Use a breakpoint or a pencil trace to inspect whether the key exists and the type of its value. Avoid dumping whole records.

**10–16 min · Reconcile competing edits.** A repository stores a shared project and its history. Each contributor works on a branch, recording coherent changes in commits. Two branches edited the same return line. Here is an unresolved merge shown as text.

```text
<<<<<<< clean
return row["tag"].strip()
=======
return row.get("tag")
>>>>>>> optional
```

Conflict markers in Python source cause a syntax error before tests can run. Either branch alone violates part of the issue. Explain each intent, agree on the rule, combine the behaviors and remove the markers. A pull request proposes a branch for review. Continuous integration (CI) can run the same checks on each revision. Passing checks only cover what was exercised.

**16–24 min · Independent practice.** Draft a corrected function and five isolated unittest cases covering a missing key, None, whitespace, a padded mixed-case value and an already clean tag. Do not reuse a mutated dictionary between tests. Write a commit summary, a review comment naming the reproducer and a response explaining your revision. Include the checks you would run again after merging the branches.

**24–28 min · Verify AI assistance.** Write a prompt that includes only the fictional contract and two invented examples. Ask for a counterexample and a proposed test. On paper assess this suggestion, `return str(row.get("tag")).strip()`. Try None first. Compare with the original requirement before accepting any suggestion. Document where help came from, the changes you made and independent test evidence. Keep real records, secrets and private repository details out of prompts. No AI service is needed.

**28–30 min · Exit.** Classify the conflict markers, missing key and whitespace result as syntax, runtime or logic failures. Give one reason to request changes even with green CI.

Read [Exceptions](https://docs.python.org/3/tutorial/errors.html#exceptions), [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) and [Continuous integration](https://docs.github.com/en/actions/about-github-actions/about-continuous-integration-with-github-actions). [Workshops](README.md)
