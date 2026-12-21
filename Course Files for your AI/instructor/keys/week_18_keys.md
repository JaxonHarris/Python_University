# Pack 18 · Instructor only

## HW-021 · 20 points

Preview 4, validation 5, exact row 5, tests 4, explanation and evidence 2. Preview permits a clerk to see which fields to finish. The issued row requires all three. Clip the title for the strip alone.

```python
from string import Template
import unittest

def preview(record):
    return Template("$title at $branch").safe_substitute(record)

def strip_row(record):
    for key in ("title", "branch"):
        value = record.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(key)
    count = record.get("copies")
    if type(count) is not int or count < 0:
        raise ValueError("copies")
    title = record["title"].strip()
    branch = record["branch"].strip()
    return f"{title:<6.6}|{count:03d}|{branch}"

class StripTests(unittest.TestCase):
    def test_preview(self):
        self.assertEqual(preview({"title":"Map"}), "Map at $branch")
        self.assertEqual(preview(dict(title="$5",branch="Bay")), "$5 at Bay")
    def test_exact(self):
        record = dict(title=" Map ",copies=7,branch=" Bay ")
        before = record.copy()
        self.assertEqual(strip_row(record), "Map   |007|Bay")
        self.assertEqual(record,before)
        self.assertEqual(strip_row(dict(title="Library",copies=1111,branch="Lake")), "Librar|1111|Lake")
        self.assertEqual(strip_row(dict(title="A",copies=0,branch="B")), "A     |000|B")
    def test_missing(self):
        record = dict(title="A",branch="B",copies=1)
        for key in record:
            with self.assertRaises(ValueError):
                strip_row({k:v for k,v in record.items() if k != key})
        for key in ("title","branch"):
            for value in [" ", None, 1]:
                with self.assertRaises(ValueError):
                    strip_row({**record,key:value})
    def test_count(self):
        for count in [True, -1, 1.5, "1"]:
            with self.assertRaises(ValueError):
                strip_row(dict(title="A",branch="B",copies=count))

if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Validation 10, HTML 8, JSON 6, order and preservation 6, tests 8, explanation and evidence 2. Keep raw strings for serialization. Escaping in advance would change the decoded record and might lead to a second escape in the page.

```python
import html
import json
import unittest

def validate(record):
    if set(record) != {"title","branch"}:
        raise ValueError("fields")
    for key, limit in [("title",60), ("branch",20)]:
        value = record[key]
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(key)

def item(record):
    title = html.escape(record["title"])
    branch = html.escape(record["branch"])
    return f"<li>{title} | {branch}</li>"

def export(records):
    for record in records:
        validate(record)
    markup = "<ul>" + "".join(item(r) for r in records) + "</ul>"
    return markup, json.dumps(records, ensure_ascii=False)

class ExportTests(unittest.TestCase):
    def test_empty(self):
        markup, data = export([])
        self.assertEqual(markup,"<ul></ul>")
        self.assertEqual(json.loads(data),[])
    def test_exact(self):
        a = dict(title=' Café & "Bay" ',branch="O'Hill")
        b = dict(title="&amp;",branch="<A>")
        records = [a,b,a]
        original = [r.copy() for r in records]
        markup,data = export(records)
        x = "<li> Café &amp; &quot;Bay&quot;  | O&#x27;Hill</li>"
        y = "<li>&amp;amp; | &lt;A&gt;</li>"
        self.assertEqual(markup,"<ul>"+x+y+x+"</ul>")
        self.assertIn("Café",data)
        self.assertEqual(json.loads(data),original)
        self.assertEqual(records,original)
    def test_fields(self):
        ok = dict(title="Atlas",branch="Bay")
        for bad in [{},{"title":"A"},{"branch":"X"},dict(ok,other=1)]:
            with self.assertRaises(ValueError):
                export([ok,bad])
    def test_values(self):
        ok = dict(title="Atlas",branch="Bay")
        for key in ok:
            for bad in [1, None, " ", "", True]:
                with self.assertRaises(ValueError):
                    export([ok,{**ok,key:bad}])
    def test_lengths(self):
        record = dict(title="A"*60,branch="B"*20)
        self.assertIsNone(validate(record))
        self.assertEqual(json.loads(export([record])[1]),[record])
        for key in record:
            with self.assertRaises(ValueError):
                export([{**record,key:record[key]+" "}])

if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

One point for the answer and one for its justification.

1. `|Riv   |`. String precision takes three characters and left alignment adds three spaces.
2. 1082. A minimum width of three permits four digits.
3. 3.50. Two decimal places are displayed and the original number is unchanged.
4. `'Map '`. The repr conversion adds quotes that reveal the final space.
5. Hill on TBD. Direct dictionary lookup invokes Draft.__missing__.
6. KeyError for row. Keyword expansion supplied only title.
7. The preview gives `Hill on $row`. Strict substitution raises KeyError because a plain dictionary has no row fallback.
8. `$ 7`. The doubled dollar sign is literal and cost is substituted.
9. `A &amp; &lt;B&gt;`. The characters are encoded for ordinary HTML text.
10. `A & B`. JSON preserves the string here. Escape only when placing the raw value in the HTML text field.

## Recovery

Check display rules and mapping behavior with homework and Q1–8. Use the lab and Q9–10 for export behavior. Below 85% on either skill, mark each field boundary or trace each conversion on paper. Retest with a different layout, missing field and fresh punctuation under course retake rules.
