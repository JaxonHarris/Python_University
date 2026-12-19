# W7 · Preserve a binary original

**0–4 min · Recall.** How many bytes encode the single character é in UTF-8? Today you will change a copy of a binary record while keeping the original file intact.

**4–10 min · Pick a mode.** An open stream connects the program to a source or destination. Text streams handle encoding and newline conversion. Binary streams work with bytes. Standard input normally supplies user input, standard output carries results and standard error carries diagnostics.

| Mode | Meaning |
|---|---|
| `r` | Read an existing file |
| `x` | Create exclusively, failing if the path already exists |
| `w` | Create or truncate for writing |
| `a` | Create or append at the end |
| `t` or `b` | Text by default or binary |
| `+` | Add both reading and writing to a base mode |

`read()` consumes the remaining data, `readline()` reads one line and `readlines()` collects remaining lines. A with block closes the stream even if a later step fails. The position advances as data is read. A new open starts a new read.

**10–19 min · Make one change.** Use a new empty practice folder. This demonstration creates a directory and two files. To repeat, choose another empty practice folder.

```python
from pathlib import Path
folder = Path("practice_bins")
folder.mkdir()
original = folder / "base.bin"
copy = folder / "next.bin"
with original.open("xb") as stream:
    stream.write(bytes([65, 0, 255]))
data = bytearray(original.read_bytes())
data[1] = 7
with copy.open("xb") as stream:
    print(stream.write(data))
print(list(original.read_bytes()), list(copy.read_bytes()))
print(sorted(p.name for p in folder.iterdir() if p.is_file()))
```

The write reports 3. Only the new file has 7 at index one. Bytes are immutable. A bytearray is mutable and each integer element must be between 0 and 255 inclusive. The names come from the newly created folder only. Sorting makes the display predictable.

**19–23 min · Protect prior work.** The convenient methods `read_text(encoding="utf-8")` and `read_bytes()` return a string and bytes respectively. Their write counterparts write_text and write_bytes can replace existing content. A separate exists check leaves a gap before writing. Exclusive creation checks at open time. A repeated directory creation can fail before the file opens.

**23–28 min · Independent practice.** On paper read the first two bytes, then read the remainder from the same stream. Predict each result. In a fresh practice folder adapt the example to change only the last byte to 0. Try opening the new file again with xb and catch FileExistsError. Verify the earlier bytes remain. Explain why decoding the original as UTF-8 would fail.

**28–30 min · Exit.** Name the object that changed in memory and the operation that persisted the change. Why does editing that object leave the original intact?

Read [Path.read_bytes](https://docs.python.org/3/library/pathlib.html#pathlib.Path.read_bytes) and [open](https://docs.python.org/3/library/functions.html#open). [Workshops](README.md)
