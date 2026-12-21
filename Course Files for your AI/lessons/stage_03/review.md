# Workshop 10 · Audit a generated patch

After the [Pack 21](../week_21/README.md) lab and quiz · Python 3.9+ · Three 20-minute blocks and a 30-minute challenge. Complete this retrospective after submitting the earlier work. The review material below came from a local Qwen response to a fictional case. It is an unverified proposal. Work offline with the supplied text. No model access, repository operations or real approvals are needed.

## A · Map a new dependency

The desk module imports approved from rules. Callers depend on a literal Boolean decision from approved and on a string from label. The combined listing is an in-memory facsimile for tracing.

```python
def approved(checks):
    return all(checks.values())

def label(checks):
    return "ready" if approved(checks) else "hold"

for checks in [{}, {"unit": False}, {"unit": True}]:
    print(type(approved(checks)).__name__, label(checks))
```

Before looking at the proposal, draw the caller graph and list the public promises. Required keys are unit, restore and license. All supplied values, including extra checks, must be exactly True. Input is a plain dictionary. Preserve it. The function itself owns these checks. A successful result means ready for human review.

A retrieval assistant could locate definitions and call sites. Ask for the evidence behind each edge. Dynamic calls, stale indexes and incomplete context can make a dependency map incomplete. An editing agent could change multiple modules, so restrict permissions and agree on a stop point before granting access.

**Practice.** Mark facts you can verify from this listing separately from claims about other callers. State which additional source or test you would request. Record what you can decide without that evidence.

## B · Interrogate the suggestion

A local model identified label as a caller and proposed testing an all-True dictionary and another with an integer 1 in place of the unit Boolean. It suggested this replacement body for approved.

```text
return [v is True for v in checks.values()]
```

Its explanation assigned required-key validation to an upstream layer. Compare that assumption with the written contract. On paper evaluate the expression for an empty dictionary, a single False, all required values True, a missing required check and an extra False. Record four columns for expected Boolean, actual object, truth value and label result. Compare the original function with the suggestion. Which errors would a test of the label alone miss?

**Practice.** Write a follow-up prompt specifying purpose, version, approved inputs, allowed file, prohibited changes and test cases. Ask first for a dependency map, then a defect diagnosis and a small diff. Require a stop for review before edits. Inspect claims against the source and the built-in documentation. Retain a summary of the evidence without storing sensitive records. No submission to an external service is part of this exercise.

## C · Decide whether to integrate

On paper, stable advances from P to S while private work advances from P to T and then U. T changes the return type and U adds tests depending on that change. A release maintainer wants just the new tests. Draw the result of a merge, a rebase and a cherry-pick of U. Identify what must be adapted for an independent backport. When would a short-lived branch make review easier than committing directly to a busy trunk? Discuss the cost of keeping a separate maintenance line for a year.

The model draft took three minutes. Verifying the draft took 17 minutes and correcting it would take 12 more. A manual patch is estimated at 24 minutes including verification. Compare total costs. Once the review has happened, compare only remaining costs and account for uncertainty. Record one benefit that the time comparison misses.

**Practice.** Prepare a decision record covering owner, alternatives, dependency, risk, current blocker, mitigations, next review and escalation. Require a maintainer to approve integration and a release lead to approve deployment. Record the release tag, rollback target and a check for each feature flag setting. A flag must never bypass a mandatory approval. Keep the launch disabled until evidence is sufficient.

## Transfer · Review a different gate

Submit S3-W10 as a module, test results and a one-page review. This is a separate desk export. An assistant proposed the following expression.

```text
return any(flags.values())
```

1. Implement `can_export(flags)` for a plain dictionary. Require both cleared and checked to be the Boolean True. Allow only one optional key, preview. If present it must be the Boolean False. Reject every other key. Always return a bool without modifying input.
2. Test at least six cases with independently derived expectations, including one that distinguishes a Boolean from a number. Compare with the suggestion on paper. Identify the smallest counterexample.
3. Write a scoped prompt for a read-only review. Identify the one module permitted for a proposed patch and one interface that must stay stable. Compare retrieval with an agent edit. State how you would verify an unfamiliar dependency, license and API before accepting a patch.
4. Write two updates about a failed check, one for maintainers and one for desk staff. Include decision owner, evidence needed, review deadline and escalation. Explain what should stay out of the prompt and who is accountable after release.

**Rubric · 20 points.** Five each for the contract, independent evidence, bounded AI review and release decision. Reassess with new mandatory fields and a changed caller under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [truth testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing), [built-in functions](https://docs.python.org/3/library/functions.html#all), [Git branching](https://git-scm.com/docs/git-branch) and the [PCPP1 scope](https://pythoninstitute.org/pcpp1-exam-syllabus).
