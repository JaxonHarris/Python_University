---
format: deep
prereq: Lesson 052 (field width and precision), Lesson 016 (dictionaries keyed by name), Lesson 028 (inheritance and overriding) and Lesson 030 (raising and catching exceptions).
recall-answer: The **`!r` conversion**, as in `f"{title!r}"`. It inserts the `repr`, so the title appears in quotes as `'Map '` and the trailing space is visible before the closing quote. A left-aligned or centered column hides it in the padding.
recall-check: ["repr|!r|quote"]
---
**What you'll be able to do after this lesson**

- Fill named fields with `str.format`, with `**record` and with `format_map`, and say which mapping each one reads.
- Write a `dict` subclass with `__missing__` that supplies a visible fallback.
- Write `$title`, `${title}s` and `$$` in a `string.Template`.
- Choose between `substitute` and `safe_substitute` for a final card and a preview.
- Explain why a successful preview can't prove that a card is complete.

**Recall · 2 minutes** In Lesson 052, which f-string output revealed the trailing space in the title `"Map "`, and how did it show it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: preview or final card?

Meridian prints a card for each new book: a title and the shelf where it lives. A **preview** card goes to a clerk while the record is still being entered, and a **final** card goes on the shelf. A new record has a title and no shelf yet.

What should the clerk see in each case? On the preview, a missing shelf should be **visible**, so the clerk knows what to finish. On the final card, a missing shelf must **stop** the printing: a card that says `Map at` with nothing after it is worse than no card. Today you'll choose between strict formatting and a preview that keeps missing information in plain sight.

## 1 · Compare the layouts

A layout is a fixed string with named fields; the values come from a record. Python offers several ways to fill it, and they don't all look up names the same way.

- `"{title}".format(title="Map")` supplies a named field as a keyword argument.
- `"{title}".format(**record)` unpacks a dictionary into keyword arguments. Python builds a **new**, plain set of keywords from the stored entries only.
- `"{title}".format_map(record)` uses the supplied mapping **directly**: each field is looked up with `record[name]`.

A `dict` subclass can define `__missing__(self, key)`. Python calls it when `record[key]` finds no such key, and returns its result instead of raising `KeyError`. It doesn't add the key; the dictionary stays as it was.

A **dollar template**, `string.Template`, uses another, simpler grammar. Write `$title` for a field, `${title}s` to separate the name from a suffix, and `$$` for one literal dollar sign. `substitute` requires every field, and `safe_substitute` leaves an unresolved field in the text as it was written. Either way, the layout stays under your control: values are inserted once, and a `$` inside a value is never treated as a new field.

**Predict.**

```quiz
What does `Template("$$ $cost").substitute(cost=7)` return?
- `$$ 7`
- `7 7`
* `$ 7`
```

```quiz
Which call reads the fields with `record[name]`, so that `__missing__` can answer?
* `layout.format_map(record)`
- `layout.format(**record)`
- Both of them
```

## 2 · Trace three lookups

Predict which lines display a placeholder, which display a fallback and which trigger an exception. Compare the mapping used at each step.

```python
from string import Template
class Preview(dict):
    def __missing__(self, key):
        return f"[{key} pending]"
record = Preview(title="Map")
layout = "{title} at {shelf}"
print(layout.format_map(record))
try:
    print(layout.format(**record))
except KeyError as error:
    print("missing", error.args[0])
card = Template("$title at $shelf")
print(card.safe_substitute(dict(record)))
record["shelf"] = "B4"
print(card.substitute(record))
```

The four lines are:

- `Map at [shelf pending]`. `format_map` looks up `shelf` in `record` itself, so the lookup reaches the fallback in `Preview.__missing__`.
- `missing shelf`. Keyword expansion supplies only the stored entry, `title`. The new keywords have no `__missing__`, so `format` raises `KeyError`, and `error.args[0]` is the missing name.
- `Map at $shelf`. `dict(record)` makes a **plain** dictionary, which drops the custom lookup behavior. `safe_substitute` keeps the unresolved dollar field visible.
- `Map at B4`. The last call has all the required values, so strict substitution succeeds.

**Predict.**

```quiz
After `layout.format_map(record)` prints the fallback, is `"shelf" in record` true?
- Yes: `__missing__` adds the key
* No: `__missing__` returns a value but doesn't store the key
- It raises `KeyError`
```

```quiz
What does `Template("${title}s").substitute(title="Map")` return?
- `${Map}s`
- It raises `KeyError` for `titles`
* `Maps`
```

## 3 · Test a strict card

Move the last substitution before the shelf assignment and use a plain dictionary: `card.substitute(dict(record))` raises `KeyError: 'shelf'`. Catch it and print a message. Good: a strict call stops a card with a missing field.

Now try the same call with the `Preview` object itself. It prints `Map at [shelf pending]` with **no error**. `substitute` looks fields up in the mapping it's given, so a `__missing__` fallback hides the missing field even from the strict method. Diagnose two more traps:

- **A blank value.** `{"title": "Map", "shelf": " "}` has both keys, so `substitute` succeeds and prints `Map at  `. Having the key isn't the same as having a usable value.
- **A misleading name.** `safe_substitute` describes tolerance of missing fields only. It provides **no HTML escaping**, or any other kind of protection.

For a final card, check the required keys and values **explicitly** before you format anything, and raise `ValueError` with the field's name.

**Predict.**

```quiz
`data` is a `Preview` with only a title. What does `card.substitute(data)` do?
* Returns the card with `[shelf pending]`
- Raises `KeyError` for `shelf`
- Returns `Map at $shelf`
? The fallback answers the lookup.
```

```quiz
Which call raises an error when `shelf` is missing from a plain dictionary?
- `card.safe_substitute(record)`
* `card.substitute(record)`
- Neither of them
```

## 4 · Worked example: which call notices a missing shelf?

Four records go through the preview and the strict card: an empty dictionary, a title only, a `Preview` object and a complete record whose title contains a dollar sign. Predict each pair of results, then press **Show example output**.

```runbox
# Worked example: which call notices a missing shelf?
from string import Template
class Preview(dict):
    def __missing__(self, key):
        return f"[{key} pending]"
card = Template("$title at $shelf")
def strict(mapping):
    try:
        return card.substitute(mapping)
    except KeyError as error:
        return "KeyError " + repr(error.args[0])
records = [{}, {"title": "Map"}, Preview(title="Map"), {"title": "$5 Atlas", "shelf": "B4"}]
for record in records:
    print(type(record).__name__, "|", card.safe_substitute(record), "|", strict(record))
print(Template("$$${cost} each, ${title}s").substitute(cost=5, title="Map"))
print(records[2], "shelf" in records[2])
```

```output
dict | $title at $shelf | KeyError 'title'
dict | Map at $shelf | KeyError 'shelf'
Preview | Map at [shelf pending] | Map at [shelf pending]
dict | $5 Atlas at B4 | $5 Atlas at B4
$5 each, Maps
{'title': 'Map'} False
```

For plain dictionaries, the preview shows every unresolved field, and the strict card names the **first** missing one: `title` for the empty record. The `Preview` row is the warning: both calls succeed, so neither one tells you the shelf is missing.

The complete record shows that `$5` inside a value is inserted once, as text; it isn't read as a field. In the template line, `$$` gives one dollar sign and `${cost}` is the field right after it, and the braces separate `title` from the `s`. The last line confirms that the fallback stored nothing.

Now add a fifth record, `{"title": "Map", "shelf": ""}`. Predict both results, and decide which check would stop it.

## 5 · Mappings and templates on one card

**Predict.**

```quiz
With a `Preview` object that has only a title, what does `layout.format(**data)` do?
- Uses the `__missing__` fallback
- Prints the layout with `{shelf}` left in place
* Raises `KeyError`
? Keyword expansion copies only stored entries.
```

| Call | Looks up fields in | Missing field |
|---|---|---|
| `layout.format(**record)` | new keywords, stored entries only | `KeyError` |
| `layout.format_map(record)` | the mapping itself | `__missing__` if defined, else `KeyError` |
| `card.substitute(record)` | the mapping itself | `__missing__` if defined, else `KeyError` |
| `card.safe_substitute(record)` | the mapping itself | `$name` stays visible |
| explicit check | your own code | `ValueError` with the field's name |

The rule for the day: **preview with visible gaps, finish with explicit checks. A fallback is for display, never proof that a record is complete.**

**Independent practice** Write two functions for ordinary dictionaries. `preview_card(record)` shows the title and branch, leaving unresolved fields visible. `final_card(record)` raises `ValueError` for a missing or blank string before it makes the card. Predict and then test an empty dictionary, a blank branch and a title containing dollar signs, and confirm that a supplied value is inserted exactly once.

## 6 · Exit ticket

In two or three sentences: **When does direct mapping lookup produce a different answer from keyword expansion? Explain why a successful preview alone can't prove that a card is complete.** Save your answer to `submissions/lesson_053_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Template strings](https://docs.python.org/3.12/library/string.html#template-strings) in the `string` module documentation. Find the rules for `$$` and `${identifier}`, and what `safe_substitute` does with a placeholder it can't fill. Then read [`str.format_map`](https://docs.python.org/3/library/stdtypes.html#str.format_map) and its `__missing__` example. Pairs with Sections 1 and 2.

**Coming up:** HW-021, inventory strips, is due **{date:homework-HW-021}, 11:59 p.m. CT**. On {date:class-L054}, finish the pack with [Lesson 054: HTML text and JSON exports](class_054.html).

Python Standard Library · Template strings | https://docs.python.org/3.12/library/string.html#template-strings
