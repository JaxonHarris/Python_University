---
format: deep
prereq: Lesson 094 (recognizing a feed version), Lesson 091 (separating decisions from delivery) and Lesson 093 (limiting the public response).
recall-answer: `complete` returned **`True`** for `{"version": 1, "free": None}`, because it checks only that the key is **present**. Only the value check, an exact nonnegative `int`, returned `False`, since `None` is not a count.
recall-check: ["true|passe|present|nothing missing|\\[\\s*\\]|empty", "value|type|int|count|valid"]
---
**What you'll be able to do after this lesson**

- Convert two record formats into one internal value, a free count.
- Explain why keeping a count is safer than reducing everything to yes or no at intake.
- Use a frozen data class, and say what it does and does not guarantee.
- Tell value equality (`==`) apart from identity (`is`) for data class instances.
- Write a count guard that rejects `False`, `1.0` and negative numbers but accepts zero.

**Recall · 2 minutes** In Lesson 094, what did `complete` return for `{"version": 1, "free": None}`, and which check was needed to reject it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: what must stay the same?

The Bay branch's old reader reports **two desks free**. Its replacement reports **six desks with four held**. These describe the same situation, and the sign must say the same thing for both. Recall from Lesson 094 why the sign can't read an absent `free` field as zero: zero means *full*, while absent means *no observation*, and mixing them up shows a wrong answer with full confidence.

Today you'll convert both formats to a single value, then test whether the results agree.

## 1 · Pick one internal meaning

**Normalization** turns different representations into a common form. Pick the form carefully. Store a **free count**, not a yes-or-no answer. If both formats were reduced to "space or not" at intake, a converter that computed 9 free desks instead of 1 would still say "space", and the mistake would be invisible. A count keeps the evidence. The public labels stay the same because the same policy runs **after** conversion.

A **data class** gives the count a name. `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you, and the generated `__eq__` compares field values between instances of the **same class**. `Snapshot(2) == 2` is `False`: a bare number is not a snapshot.

`frozen=True` makes ordinary assignment to a field, such as `snap.free = 5`, raise `FrozenInstanceError`, a subclass of `AttributeError`. That protects against accidental edits. It isn't a security barrier, and it does no validation.

**Type annotations** such as `free: int` describe the intended values. The generated `__init__` does **not** check them: `Snapshot("4")` is created without complaint. Validation still belongs at the boundary, in your own code.

**Predict.**

```quiz
Does a frozen data class with `free: int` reject `Snapshot("4")` during ordinary generated initialization?
* No: freezing limits later assignment, and the annotation alone doesn't validate
- Yes: the annotation makes `__init__` raise `TypeError`
- Yes: `frozen=True` refuses values of the wrong type
```

```quiz
`snap = Snapshot(2)`. What does `snap.free = 3` do?
- Changes `free` to 3
* Raises `FrozenInstanceError`
- Creates a new `Snapshot(3)` and leaves `snap` alone
```

## 2 · Convert a pair of valid inputs

The example assumes the version and all required fields were already checked and every count is an exact nonnegative integer. Predict what the equality operator compares.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Snapshot:
    free: int

def direct(free):
    return Snapshot(free)

def from_holds(capacity, held):
    if held > capacity:
        raise ValueError("inconsistent snapshot")
    return Snapshot(capacity - held)

a = direct(2)
b = from_holds(6, 4)
print(a == b, a is b)
print(from_holds(3, 3).free)
```

It prints `True False` and then `0`. `a` and `b` are two separately created objects, so `a is b` is `False`. But the generated `__eq__` compares their `free` fields, 2 and 2, so `a == b` is `True`. With all three desks held, `from_holds(3, 3)` gives zero free: each held desk consumes one place.

`from_holds` **rejects** holds above capacity instead of clamping the result to zero. Five holds on three desks is not a full branch; it's a damaged snapshot, perhaps a double-counted hold. Returning `Snapshot(0)` would make it look like a legitimate full branch, and nobody would investigate.

**Predict.**

```quiz
A feed reports capacity 8 and held 8. What does `from_holds(8, 8).free` return?
- It raises `ValueError`, because no desks remain
- `8`
* `0`: each held desk consumes one of the eight places
```

```quiz
Two independently created `Snapshot(4)` objects compare equal. Must they be identical (`is`)?
* No: `==` compares field values, while `is` tests whether they are the same object
- Yes: equal frozen objects are always the same object
- Yes, because `frozen=True` caches instances
```

```quiz
Why does `from_holds(3, 5)` raise instead of returning `Snapshot(0)`?
- Because a `Snapshot` can't hold zero
* Clamping would hide a corrupt snapshot as a legitimate full branch
- Because subtraction can't produce a negative `int`
```

## 3 · Test the assumptions

For each free count from 0 through 3, write two different valid `(capacity, held)` pairs that give it. For example, free 1 comes from `(1, 0)` and from `(4, 3)`. Now add one to **both** members of any pair, such as `(4, 3)` becoming `(5, 4)`. Free stays the same, because the extra desk and the extra hold cancel out. That's a property you can test for many pairs, not just one example.

Now imagine that `held` means **reservations for groups of varying sizes**, so one hold might block three desks. The line `capacity - held` would still execute and still return an `int`, but it would lose its meaning: it would subtract groups from desks. No error appears. That's why the contract says each held desk consumes **exactly one** place, and why a contract change needs a version change.

## 4 · Worked example: guard, normalize, then reuse the old classifier

`count` is a small guard for one incoming count. Both converters use it. The last part hands normalized values to the Pack 31 classifier, which expects a dictionary with a `free` field. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: guard, normalize, then reuse the old classifier
from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class Snapshot:
    free: int

def count(value):
    if type(value) is not int or value < 0:
        raise ValueError(f"invalid count {value!r}")
    return value

def direct(free):
    return Snapshot(count(free))

def from_holds(capacity, held):
    capacity, held = count(capacity), count(held)
    if held > capacity:
        raise ValueError("inconsistent snapshot")
    return Snapshot(capacity - held)

for value in (False, 1.0, -1, 0):
    try:
        print(repr(value), "->", count(value))
    except ValueError as error:
        print(repr(value), "->", error)

print(Snapshot("4"), Snapshot(4) == 4)
snap = from_holds(6, 4)
try:
    snap.free = 5
except FrozenInstanceError as error:
    print(type(error).__name__, error)

def classify(row):
    # The Pack 31 classifier: it expects a dict with a free field
    return "space" if row["free"] else "full"

one, nine = direct(1), from_holds(12, 3)
print(classify({"free": one.free}), classify({"free": nine.free}))
print(one == nine, one == direct(1), one is direct(1))
```

```output
False -> invalid count False
1.0 -> invalid count 1.0
-1 -> invalid count -1
0 -> 0
Snapshot(free='4') False
FrozenInstanceError cannot assign to field 'free'
space space
False True False
```

The guard rejects `False` (its type is `bool`), `1.0` (a `float`) and `-1`, and accepts zero. `Snapshot("4")` is created anyway, because the generated initializer doesn't check annotations, which is why `direct` and `from_holds` call `count` first. `Snapshot(4) == 4` is `False`: equality only compares snapshots with snapshots. Assigning to a field of a frozen instance raises.

The classifier gets a fresh dictionary with **only** the `free` field, so unrelated fields stay out of it, as in Lesson 093. One free desk and nine free desks both produce `space`, the same public label. Comparing the normalized snapshots exposes the difference: `one == nine` is `False`. Equal snapshots made separately are still distinct objects.

Now call `from_holds(True, 0)` and `from_holds(4, 4.0)` in a scratch copy, and predict the error message for each.

## 5 · Normalization on one card

**Predict.**

```quiz
Old feed `free=1`; new feed `capacity=12, held=3`. Both signs say "space". Which comparison exposes the difference?
- `classify(old_row) == classify(new_row)`
- `direct(1) is from_holds(12, 3)`
* `direct(1) == from_holds(12, 3)`, which is `False`
```

| Code | What it does |
|---|---|
| `@dataclass(frozen=True)` | generates `__init__`, `__repr__` and `__eq__`; blocks ordinary field assignment |
| `free: int` | describes the intended type; not checked at runtime |
| `a == b` | compares field values of two snapshots |
| `a is b` | asks whether they are the same object |
| `count(value)` | rejects `bool`, `float` and negatives; accepts zero |
| `from_holds(capacity, held)` | rejects `held > capacity` instead of clamping |

The rule for the day: **normalize both formats into one validated count, compare the counts rather than the labels, and keep validation at the boundary, because annotations and freezing don't do it for you.**

**Independent practice** Write a `unittest` test that checks the "add one to both" property for every valid pair with capacity 0 through 5, using `from_holds`. Add tests that `count` rejects `False`, `1.0` and `-1` and accepts `0`. Then write `to_row(snap)` that returns `{"free": snap.free}` and a test that its result has exactly one key.

## 6 · Exit ticket

In two or three sentences: **Give two inputs that lead to the same public label yet different normalized counts. Which comparison would expose that difference?** Save your answer to `submissions/lesson_095_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Data classes](https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass), the `@dataclass` decorator. Find the `eq` and `frozen` parameters, and the sentence saying `__eq__` compares instances "as if it were a tuple of its fields". Pairs with Sections 1 and 2.

**Coming up:** HW-035, versioned shelf counts, is due **{date:homework-HW-035}, 11:59 p.m. CT**. On {date:class-L096}, finish the pack with [Lesson 096: compare before switching](class_096.html).

Python 3.12 · Data classes | https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass
