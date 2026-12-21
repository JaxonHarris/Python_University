# Workshop 3 · What survives a snapshot?

After [Pack 18](../week_18/README.md) · Python 3.9+ · Three 20-minute blocks and a 30-minute challenge. Use a writable scratch directory. Run each example separately. Predict the outputs, run the example and draw the references again after each change.

Meridian Library gives two catalog views the same list of tags. The librarian wants a snapshot that keeps sharing inside the snapshot while staying independent of tomorrow's edits. A successful equality check answers only part of that question.

## A · Draw the graph

A name refers to an object. Assignment creates another reference. Equality asks whether values compare equal. Identity asks whether two references designate the same object. The number returned by id is unique among simultaneously living objects. It can be reused after an object disappears. Compare identities while both objects are alive and avoid predictions based on integer or string caching.

```python
import copy

tags = ["map"]
live = {"east": tags, "west": tags}
alias = live
shallow = copy.copy(live)
frozen_view = copy.deepcopy(live)
print(alias is live, id(shallow) == id(live), shallow == live)
print(frozen_view["east"] is frozen_view["west"])
tags.append("river")
print(shallow["west"], frozen_view["west"])
shallow["east"] = ["hill"]
print(live["east"], shallow["east"])
```

A shallow copy creates a new outer dictionary with references to the original values. Rebinding one key in that copy leaves the original dictionary alone. Mutating the shared list reaches both views. Deep copying uses a memo to avoid duplicating the same nested list twice. The new graph has one independent list shared between its own keys. Immutable elements such as strings can still be reused.

**Try it.** Deep-copy each value in a separate call. Compare the two resulting lists by identity. Put a list inside a tuple and append to that list. Explain why the tuple's fixed membership leaves the list mutable.

## B · Cross a byte boundary

Serialization represents state as data. Persistence requires retaining that data beyond the current use. Pickle can represent Python-specific values and shared references. Loading pickle can execute code. Only load the bytes just created from this trusted fixture. Never open an unknown pickle or shelf, including one submitted for grading.

```python
import pickle

row = {"codes": ("A1", "B2")}
pair = [row, row]
payload = pickle.dumps(pair)
row["codes"] = ()
restored = pickle.loads(payload)
print(isinstance(payload, bytes), restored[0]["codes"])
print(restored[0] is restored[1], restored[0] is row)
```

Serialization captured the tuple before the reassignment. Restoring the list reconstructs the alias between its two positions. It does not reconnect either position to the original live dictionary. A pickle of a custom class can require its original module and class name to remain importable. Open files and other live resources are poor snapshot candidates. For an exchange between different languages choose a documented format such as JSON and validate the decoded structure.

**Try it.** Serialize the row twice in separate calls and load each result separately. Compare the two reconstructed dictionaries by equality and identity. Explain why a byte string still held only in RAM is insufficient for recovery after shutdown.

## C · Close and reopen

A shelf provides string keys and pickled values. Use a fresh temporary directory so an existing catalog cannot be overwritten. The context managers close each handle before opening the next and remove the temporary files at the end.

```python
from pathlib import Path
import shelve
from tempfile import TemporaryDirectory

with TemporaryDirectory(dir=".") as folder:
    path = str(Path(folder) / "practice")
    with shelve.open(path, flag="c") as db:
        db["bay"] = ["A"]
        db["bay"].append("B")
    with shelve.open(path, flag="w") as db:
        codes = db["bay"]
        print(codes)
        codes.append("C")
        db["bay"] = codes
    with shelve.open(path, flag="r") as db:
        print(db["bay"])
```

The default shelf has writeback disabled. Mutating a retrieved list changes the object in memory. Assignment to the key persists the revised value. With writeback enabled, accessed values are cached and written during synchronization or close. This can increase memory use and close time.

| Flag | File behavior |
|---|---|
| r | Read an existing shelf |
| w | Read and write an existing shelf |
| c | Read and write, creating if absent |
| n | Start an empty shelf, replacing any existing contents |

**Try it.** On paper predict what would change if the first open enabled writeback. Why would opening with n in the middle defeat this exercise? Explain why two separately stored shelf values need not retain cross-key identity.

## Transfer · Archive a branch pair

Submit S3-W3 as one scratch module, tests and a diagram. Submit no binary files.

1. Implement `snapshot(record)` for a dictionary with two keys pointing to one list. Keep internal sharing but isolate subsequent edits in either direction.
2. Implement `restore_copy(record)` using a byte round trip entirely inside the function on trusted fixtures only. Accept no external bytes.
3. Implement `archive(record, code)` with a fresh temporary shelf. Store the complete record as one value under "views". Close, reopen for update, append code to the "east" list and persist it. Reopen read-only and return the stored dictionary. Leave record unchanged.
4. Test identity and equality separately. Check an empty list, shared references, duplicate codes, original state and independent repeated calls. Explain what a shallow copy would get wrong and where a shelf assignment matters.

**Rubric · 20 points.** Five each for the copy graph, byte round trip, persistent update and tests with trust rationale. For recovery change the shared field to a nested dictionary and retest the missed behavior under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [copy](https://docs.python.org/3/library/copy.html), [pickle](https://docs.python.org/3/library/pickle.html) and [shelve](https://docs.python.org/3/library/shelve.html).
