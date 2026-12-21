---
format: deep
prereq: Lesson 060 (log records and handlers), Lesson 015 (sets and set operations) and Lesson 009 (dictionaries and tuples as values).
recall-answer: The logger's own level is only the **first** filter. The stream's **handler** has its own threshold, `WARNING`, so an `INFO` event that the logger accepts never reaches the stream's output. In a routine log, record a field such as the operation name or the status code, and leave out the request body and any personal data.
recall-check: ["handler|stream|sink|threshold|warning|level"]
---
**What you'll be able to do after this lesson**

- Draw a commit history as snapshots that point to their parents, with branch names that point to tips.
- Tell a merge commit, a fast-forward, a rebase and a cherry-pick apart, and say which ones create new commit identities.
- Use set operations to find the files that both sides changed, and explain why that overlap is only a starting point for review.
- Compare trunk-based work, short feature branches, long-lived branches and feature flags.
- Plan a backport whose fix depends on an earlier helper.

**Recall · 2 minutes** In Lesson 060, why can an `INFO` event pass the logger and still be absent from the stream? Name one field to include in a routine log and one to leave out.

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two teams, one label

Meridian Library has a stable catalog and an unfinished search feature. The stable team and the search team have both edited the code that builds the display label, and now a label prints wrong. How could you find out which change introduced it?

You need a picture of the history: which commits exist, which ones came before which, and where each branch stands. Today you'll draw commit histories on paper, use Python sets to find the files both teams touched, and choose an integration strategy for a release. Leave your real repository untouched; everything today is paper and synthetic data.

## 1 · Commits, parents and branch tips

A **commit** identifies a snapshot of the project and records its **parent** or parents: the commit or commits it was built on. A **branch** is just a name that points to one commit, its **tip**. When you commit on a branch, the new commit's parent is the old tip, and the name moves forward.

Draw this on paper:

- `A` followed by `B` on `main`.
- From `A`, draw `C` followed by `D` on `feature`.

The two histories have **diverged**: each side has a commit the other lacks. A **merge** that joins them records a new commit `M` with **two** parents, `B` and `D`. Nothing already in the history changes; `M` is added on top. If `main` had stayed at `A`, there would be nothing to join: a **fast-forward** could simply move the `main` name forward to `D`, and no new commit would be needed.

How often you integrate is a team choice:

- **Trunk-based** teams integrate small changes into the main line frequently. That needs fast, reliable checks.
- **Short feature branches** give a change a little review space before it joins the main line.
- A **long-lived branch** can protect an older release, but the differences pile up, and each later integration gets harder.
- A **feature flag** lets integrated code stay dormant until launch. Test the code with the flag both on and off, and assign someone to remove the flag once it has done its job.

**Predict.**

```quiz
`main` went `A → B` and `feature` went `A → C → D`. How many parents does the merge commit `M` record?
* Two: `B` and `D`
- One: `D`
- Four: `A`, `B`, `C` and `D`
```

```quiz
`main` is still at `A` when `feature` reaches `D`. What can a fast-forward do?
- Create a merge commit with parents `A` and `D`
* Move the `main` name to `D`, with no new commit
- Copy `C` and `D` into new commits on `main`
```

## 2 · Locate review hotspots

The example tracks the paths that changed on each side since `A`. Predict which paths deserve joint review, which ones changed only on the feature, and what the last line shows.

```python
main = {"labels.py", "hours.py"}
feature = {"labels.py", "search.py"}
print(sorted(main & feature))
print(sorted(feature.difference(main)))
parents = {"A": (), "B": ("A",), "C": ("A",), "D": ("C",)}
parents["M"] = ("B", "D")
print(parents["M"])
```

The intersection, `main & feature`, keeps the paths in **both** sets, so the first line is `['labels.py']`. The difference keeps the paths in `feature` that are not in `main`, so the second line is `['search.py']`. `sorted` turns each set into a list in a fixed order, because sets themselves promise no order. The `parents` dictionary is the drawing on your paper: each commit maps to a tuple of its parents, `A` has none, and adding `M` with `("B", "D")` records the merge. The last line prints `('B', 'D')`.

The intersection flags `labels.py` as the hotspot, but it doesn't prove a conflict. Edits to different lines of that file might merge cleanly. Separate files can also interact badly: a change to `hours.py` could break an assumption the search code makes. Compare what both sides **intended** the label to do, resolve edits that can't both be true, and run the tests for both behaviors before you accept the result.

**Predict.**

```quiz
What would `sorted(main.difference(feature))` print?
- `['search.py']`
- `['hours.py', 'search.py']`
* `['hours.py']`
```

```quiz
Git merges `labels.py` with no conflict markers. What does that tell you about the label?
* Only that the text combined; you still need tests for both intended behaviors
- That the label is correct, because Git checked it
- That only one side really changed the file
```

## 3 · Redraw the history

On a second sheet, **replay** the private commits `C` and `D` on top of `B`. Label the results `C2` and `D2`: `C2`'s parent is `B`, and `D2`'s parent is `C2`. This is a **rebase**. The changes are the same, but the replayed commits have different parents, so they are **new commits with new identities**. The originals, `C` and `D`, still exist for anyone who already has them. That's why you coordinate before rewriting history that other people use: their work is still built on `D`, not `D2`.

A **cherry-pick** is narrower: it applies the change from one selected commit to a target branch, as a new commit. That's tempting for taking a single fix to a maintenance release. But a change can depend on earlier commits. Check its dependencies before you pick it.

Here is the diagnosis Meridian faces. `D` fixes a routing error, but it calls a helper that `C` added. Cherry-pick only `D` onto `B`, and the patch may well apply cleanly, because `D` doesn't edit the lines where the helper lives. The stable release then fails when it runs, because the helper isn't there. Applying text cleanly cannot establish that the code works.

**Predict.**

```quiz
After you rebase `C` and `D` onto `B`, what is true of `C2` and `D2`?
- They are `C` and `D` with their parents edited in place
* They are new commits with new identities
- They replace `B` on `main`
? `C` and `D` are unchanged.
```

```quiz
You cherry-pick `D` alone onto `B`, and it applies without conflicts. Why might the release still fail?
- Cherry-picks always drop the last line of a change
- A cherry-pick can't be tested
* `D` calls a helper from `C`, which `B` doesn't have
```

## 4 · Worked example: what does the fix bring along?

The same `parents` drawing can answer release questions. `ancestors` collects a commit and everything it was built on, by following parent links until there are none left. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: follow parent links to plan a backport
parents = {"A": (), "B": ("A",), "C": ("A",), "D": ("C",)}

def ancestors(commit):
    seen = set()
    todo = [commit]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(parents[current])
    return seen

print("D needs", sorted(ancestors("D")))
print("common", sorted(ancestors("B") & ancestors("D")))
print("missing on main", sorted(ancestors("D") - ancestors("B")))

parents["C2"] = ("B",)
parents["D2"] = ("C2",)
print("D2 needs", sorted(ancestors("D2")))
print("D unchanged", parents["D"])

parents["F"] = ("B",)
print("F includes C?", "C" in ancestors("F"))
```

```output
D needs ['A', 'C', 'D']
common ['A']
missing on main ['C', 'D']
D2 needs ['A', 'B', 'C2', 'D2']
D unchanged ('C',)
F includes C? False
```

The intersection of the two ancestor sets is `['A']`: that's the common starting point the merge in Section 1 joined from. The difference, `['C', 'D']`, lists what `main` would receive from a full merge, including `C`'s unfinished search screen. The rebase adds `C2` and `D2` as new entries, and `D` is still there with its old parent. `F` stands for a cherry-pick of `D` onto `B`: a new commit whose history doesn't contain `C`, which is exactly why the helper is missing.

Now plan the release. The stable release needs `D`'s fix but must not ship the new search screen. Propose a backport: extract the helper into its own reviewed change on a branch from `B`, then apply the fix, and add a regression test for the old failing route. On paper, mark the reviewed release commit with a version tag. Then record the earlier tag, its artifact and the data-compatibility check you would need if you had to roll back.

## 5 · Integration on one card

**Predict.**

```quiz
Which of these creates a commit with two parents?
* A merge of diverged histories
- A fast-forward
- A cherry-pick
```

| Operation | What it adds | Identities of existing commits |
|---|---|---|
| merge (diverged) | one new commit with two parents | unchanged |
| fast-forward | nothing; the branch name moves | unchanged |
| rebase | new copies (`C2`, `D2`) with new parents | originals unchanged, but no longer on the branch |
| cherry-pick | one new commit carrying one change | unchanged |
| `a & b`, `a - b` | the paths both sides changed, the paths only `a` changed | review starting points, not verdicts |

The rule for the day: **a merge adds history, and a rebase or cherry-pick makes new commits. Whichever you choose, check what a change depends on, and let behavior tests, not a clean merge, decide that it works.**

**Independent practice** Add a commit `E` on `main` after `B` that edits `hours.py`, and add `E` to the drawing. Predict the new `ancestors("E") & ancestors("D")`, then check it. Write a function `hotspots(main, feature)` that returns the sorted paths both sides changed and doesn't change either input set. Test it with disjoint sets and with an empty set. Finally, explain in one sentence why a feature flag would let the search team integrate `C` daily without shipping the screen.

## 6 · Exit ticket

In two or three sentences: **When would you prefer a merge over replaying shared commits? Explain why a clean merge still needs behavior tests.** Save your answer to `submissions/lesson_061_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types: set and frozenset](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) in the Python standard library. Find the operator form and the method form of intersection and difference, and the note on which form accepts any iterable. Pairs with Sections 2 and 4. For history operations, skim the Git references for [merge](https://git-scm.com/docs/git-merge), [rebase](https://git-scm.com/docs/git-rebase) and [cherry-pick](https://git-scm.com/docs/git-cherry-pick).

**Coming up:** HW-024, the backport review, is due **{date:homework-HW-024}, 11:59 p.m. CT**; its `shared_paths` builds on today's intersection. On {date:class-L062}, continue with [Lesson 062: risk and decision records](class_062.html).

Python Standard Library · Set operations | https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
