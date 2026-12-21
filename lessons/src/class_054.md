---
format: deep
prereq: Lesson 053 (mappings and dollar templates), Lesson 052 (field width and precision) and Lesson 032 (paths and CSV records).
recall-answer: It doesn't raise. `substitute` looks fields up in the mapping it's given, so `Preview.__missing__` answers the lookup and the card shows **`[shelf pending]`**. The fallback hides the missing field, which is why a final card needs an explicit check.
recall-check: ["no|not|doesn't|does not|fallback|pending|__missing__|hides|succeeds"]
---
**What you'll be able to do after this lesson**

- Call `html.escape` on raw text at the point where it enters HTML text content.
- List the five characters `html.escape` replaces by default.
- Produce a JSON export with `json.dumps` and check it by decoding it with `json.loads`.
- Recognize double escaping and explain how it damages a title.
- Keep one unchanged record as the shared source for two outputs.

**Recall · 2 minutes** In Lesson 053, `data` is a `Preview` dictionary, with a `__missing__` fallback, that holds only a title. Does `Template("$title at $shelf").substitute(data)` raise `KeyError`? Why or why not?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two audiences, one record

A catalog title contains an ampersand, quotation marks and angle brackets: `Maps & "Rivers" <East>`. Meridian sends that record to two places. A web page should **show** those characters as text, but a browser reads `<` as the start of a tag and `&` as the start of a character reference. A separate **JSON export** goes to another program, which needs the title exactly as the clerk entered it.

What should each output contain? And what should the record itself contain? Today you'll generate two outputs from one unchanged record, and test each against its own purpose.

## 1 · Place the conversion

The page uses a **fixed layout**, and the title goes only between the opening and closing paragraph tags. Call `html.escape` on the raw title **at this boundary**, at the moment it enters the HTML:

- `&` becomes `&amp;`, `<` becomes `&lt;` and `>` becomes `&gt;`. These are **character references**: the browser displays the original character, but doesn't treat it as markup.
- By default, `quote=True`, so it also replaces `"` with `&quot;` and `'` with `&#x27;`.

That covers ordinary HTML **text content** only. It provides no rules for building URLs, scripts or CSS, which each have their own escaping rules.

JSON has its own quoting. `json.dumps` turns a dictionary into a JSON document, a string, with backslashes before inner double quotes; `json.loads` turns that text back into Python data. With `ensure_ascii=False`, an accented letter such as `é` stays as itself instead of becoming `\u00e9`. Neither function knows or cares about HTML.

**Predict.**

```quiz
What is the exact text returned by `html.escape("A & <B>")`?
* `A &amp; &lt;B&gt;`
- `A & &lt;B&gt;`
- `A &amp; <B>`
```

```quiz
Where should `html.escape` be called on a title?
* Where the raw title is placed into the HTML text
- When the record is first saved
- Just before `json.dumps`
```

## 2 · Follow the record

Write the exact characters you expect in the first output. Then predict whether the JSON text contains the original angle brackets and whether the restored dictionary equals the original.

```python
import html
import json
record = {"title": 'Maps & "Rivers" <East>', "copies": 2}
def paragraph(data):
    return "<p>" + html.escape(data["title"]) + "</p>"
print(paragraph(record))
payload = json.dumps(record, ensure_ascii=False)
print(payload)
restored = json.loads(payload)
print(restored == record, paragraph(restored) == paragraph(record))
```

The first line is `<p>Maps &amp; &quot;Rivers&quot; &lt;East&gt;</p>`. The tags come from the fixed layout, and every special character in the title became a character reference. The record itself still holds the raw title.

The second line is the JSON document: `{"title": "Maps & \"Rivers\" <East>", "copies": 2}`. It uses its own quoting rules, so the inner double quotes get backslashes, but the ampersand and the angle brackets stay as they are. The last line prints `True True`: decoding gives back an equal dictionary, so both outputs can be rebuilt from it.

These checks succeed for this dictionary of string keys, text and an integer. Decoding JSON alone doesn't establish that required fields exist or have the intended types: `json.loads('{"title": 5}')` decodes without complaint. Check those rules before using a record.

**Predict.**

```quiz
Does the JSON text in `payload` contain the characters `&lt;`?
* No: JSON keeps `<` as is, and HTML escaping never ran on it
- Yes: `json.dumps` escapes HTML characters
- Only when `ensure_ascii=False`
```

```quiz
If `raw = {"title": "A & B"}`, what is `json.loads(json.dumps(raw))["title"]`?
* `A & B`
- `A &amp; B`
- `"A & B"` with a backslash before each quote
```

## 3 · Diagnose double escaping

Evaluate `html.escape(html.escape("A & B"))` on paper. The first pass gives `A &amp; B`. The second pass sees a **new** ampersand, the one at the start of `&amp;`, and converts it again: `A &amp;amp; B`. A browser would now show the literal spelling of the first reference, `A &amp; B`, on the page.

Double escaping usually comes from escaping too **early**. Trace the suspect:

- Someone stores the escaped title in the record, "to be safe".
- The page template escapes it again at the boundary, and the page shows `&amp;`.
- The JSON export now carries `A &amp; B` as the title, so every program that reads it, and every plain-text report, shows the wrong text.

Compare this with a clerk who really typed the five characters `&amp;` as a title. Escaping that title once must preserve what the clerk actually entered: the page should show `&amp;`, so the correct markup is `&amp;amp;`. The same markup is a bug in one case and correct in the other, so you can't fix double escaping by "unescaping once more". Keep the raw value, and escape **exactly once**, at the boundary.

**Predict.**

```quiz
What does `html.escape(html.escape("A & B"))` return?
* `A &amp;amp; B`
- `A &amp; B`: the second call sees nothing new to escape
- `A & B`: the two calls cancel out
```

```quiz
Why is storing the escaped title in the record a mistake?
* The JSON export and plain-text reports get the references, and the page escapes them twice
- `json.dumps` can't encode an ampersand
- `html.escape` only works once per string
```

## 4 · Worked example: escape at the boundary, not in the record

This example builds a heading and a JSON export from one record, then repeats both outputs with a record that was escaped too early. The last line checks what JSON does to a tuple and an integer key. Predict every line, then press **Show example output**.

```runbox
# Worked example: escape at the boundary, not in the record
import html
import json
record = {"title": "Café & <Tea>", "copies": 2}
heading = "<h2>" + html.escape(record["title"]) + "</h2>"
payload = json.dumps(record, ensure_ascii=False)
print(heading)
print(payload)
print(json.loads(payload) == record)
stored = dict(record, title=html.escape(record["title"]))
print(json.loads(json.dumps(stored))["title"])
print("<h2>" + html.escape(stored["title"]) + "</h2>")
print(json.loads(json.dumps({"shelf": ("B", 4), 7: "row"})))
```

```output
<h2>Café &amp; &lt;Tea&gt;</h2>
{"title": "Café & <Tea>", "copies": 2}
True
Café &amp; &lt;Tea&gt;
<h2>Café &amp;amp; &amp;lt;Tea&amp;gt;</h2>
{'shelf': ['B', 4], '7': 'row'}
```

The first three lines are the correct design: the heading is escaped, the export keeps `é`, `&` and `<` exactly, and the decoded record equals the original. `html.escape` leaves the accented letter alone; it only replaces the five special characters.

The `stored` record was escaped too early. Its JSON export now delivers character references instead of the title, and its heading is escaped twice. The last line is a reminder of the limits of a round trip: JSON has no tuples and only string keys, so the tuple comes back as a list and the key `7` as the string `'7'`.

Now replace `html.escape(record["title"])` in the heading with `record["title"]`. Predict what a browser would do with the `<Tea>` part.

## 5 · HTML text and JSON on one card

**Predict.**

```quiz
What is the last point at which the page and the JSON export can share exactly the same data?
* The raw record, just before `html.escape` runs for the page
- After `html.escape` has run on the title
- After `json.dumps` has run
```

| Step | Input | Output | Today's job |
|---|---|---|---|
| the record | what the clerk typed | unchanged | the single source for both outputs |
| `html.escape(title)` | raw text | `&amp;`, `&lt;`, `&gt;`, `&quot;`, `&#x27;` | safe text inside a fixed tag |
| `json.dumps(record, ensure_ascii=False)` | Python data | a JSON document | export the raw values |
| `json.loads(payload)` | a JSON document | Python data | check the round trip |
| explicit checks | decoded data | `ValueError` on bad fields | confirm fields and types |

The rule for the day: **keep the record raw, escape exactly once at the HTML boundary, and export JSON from the same raw record.**

**Independent practice** Write a function `heading_and_export(title)` that takes a nonempty title string and returns a pair: a fixed `<h2>` heading with escaped text, and a standalone JSON document containing the original title under the key `"title"`. Predict and then test a plain word, an accented title and a title containing both angle brackets and an ampersand. Assert the exact heading markup, and compare the decoded data with the original. Keep the JSON separate from the HTML.

## 6 · Exit ticket

In two or three sentences: **Why would storing the escaped title damage a plain-text export? Identify the last point at which both outputs can share exactly the same data.** Save your answer to `submissions/lesson_054_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`html.escape`](https://docs.python.org/3/library/html.html#html.escape) in the `html` module documentation, then [`json.dumps`](https://docs.python.org/3/library/json.html#json.dumps) and [`json.loads`](https://docs.python.org/3/library/json.html#json.loads). Find what `quote=True` adds, what `ensure_ascii` controls, and the note on why keys in JSON are always strings. Pairs with Sections 1 and 4.

**Coming up:** HW-021, inventory strips, is due **{date:homework-HW-021}, 11:59 p.m. CT**. The Pack 18 lab, Meridian display and export, and the Pack 18 quiz are on **{date:lab-Week-18}**. Pack 19 starts on {date:class-L055} with [Lesson 055: style and useful docstrings](../week_19/class_055.html).

Python Standard Library · html.escape | https://docs.python.org/3/library/html.html#html.escape
