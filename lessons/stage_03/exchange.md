# Workshop 4 · One catalog, three formats

After [Pack 18](../week_18/README.md) · Python 3.9+ · Three 20-minute blocks and a 30-minute challenge. Use fixed synthetic data in memory. For each block predict which information the format keeps, run the example and change one field.

Meridian shares a title containing punctuation, a code with a leading zero and an integer count. A desk needs a spreadsheet, a service needs typed records and an archive uses a namespaced XML vocabulary. Agree on the record rules first.

## A · CSV rows and headers

CSV puts fields in a sequence. A dialect specifies the delimiter and quoting conventions. A header can name columns, but CSV itself supplies no universal type schema or encoding declaration. Agree on UTF-8 for a real file and open with `newline=""` so the CSV module can handle embedded newlines correctly. Here StringIO stands in for a file.

```python
import csv
from io import StringIO

out = StringIO(newline="")
writer = csv.writer(out, delimiter=";", lineterminator="\n")
writer.writerow(["code", "title", "copies"])
writer.writerow(["07", "Lake; East", 3])
text = out.getvalue()
print(text.splitlines()[1])
rows = list(csv.reader(StringIO(text), delimiter=";"))
print(rows[1], type(rows[1][2]).__name__)
record = next(csv.DictReader(StringIO(text), delimiter=";"))
record["copies"] = int(record["copies"])
target = StringIO(newline="")
named = csv.DictWriter(target, fieldnames=["title", "code", "copies"])
named.writeheader()
named.writerow(record)
print(target.getvalue().splitlines())
```

The semicolon inside the title belongs to one field. A plain string split would lose that distinction. The first reader yields strings, even for the count. DictReader uses the first row as keys here. DictWriter uses the declared order and its default comma delimiter. Converting the code to int would lose a significant zero.

**Try it.** Change the title to include a double quote and a newline. Read the whole stream through csv.reader. Compare the count of physical lines to the count of logical rows. Explain why splitting into lines before parsing can damage a title.

## B · JSON types

An object has string keys. An array becomes a list. Strings, numbers, true, false and null represent scalar values. Python normally decodes integer tokens as int, fractional numbers as float, Boolean literals as bool and null as None. JSON strings require double quotes.

```python
import json

record = {"code": "07", "copies": 3, "tags": ("map", "east"),
          "open": True, "note": None}
text = json.dumps(record, ensure_ascii=False, allow_nan=False)
print(text)
back = json.loads(text)
print(type(back["tags"]).__name__, back == record)
print(back["code"], type(back["copies"]).__name__)
```

The array no longer carries the distinction between a tuple and a list. JSON is a useful service contract when both sides agree on field names, nesting, optional fields and valid ranges. Successful parsing alone gives no guarantee that a copies field is present or valid.

**Try it.** Change the tuple to a list and compare again. Write a check that rejects a Boolean count. Predict whether an integer dictionary key remains an integer after a round trip.

## C · XML names and structure

An XML document has one root element. Child elements represent nested structure and attributes provide named text on the opening tag. A namespace distinguishes vocabulary names. The prefix is a local abbreviation for a namespace identifier. A schema can constrain allowed children, attributes and types. Parsing well-formed XML alone does not perform schema validation.

```python
from xml.etree import ElementTree as ET

uri = "urn:meridian:catalog"
ns = {"m": uri}
root = ET.Element(f"{{{uri}}}catalog")
book = ET.SubElement(root, f"{{{uri}}}book", code="07")
ET.SubElement(book, f"{{{uri}}}title").text = "Map & Bay"
data = ET.tostring(root, encoding="unicode")
parsed = ET.fromstring(data)
first = parsed.find("m:book", ns)
if first is None:
    raise ValueError("missing book")
first.set("copies", "3")
title = first.find("m:title", ns)
title.text += " II"
restored = ET.fromstring(ET.tostring(parsed))
print(parsed.find("book") is None)
for entry in restored.findall("m:book", ns):
    print(entry.get("code"), int(entry.get("copies")), entry.findtext("m:title", namespaces=ns))
```

ElementTree stores qualified names using braces around the URI. The unqualified book search misses. The unprefixed attributes here use plain keys. Use find to obtain the first child or None and findall to visit all matches. The serializer handles the ampersand. Avoid testing an element's truthiness for existence. Use these small, trusted fixtures only.

**Try it.** Add a second book and change the local search prefix while keeping its URI. Predict what changes when you replace the URI instead. Decide how your reader should handle a missing title.

## Transfer · Three-way round trip

Submit S3-W4 as one module plus tests and a short choice memo. Assume valid lists of records with exactly code, title and copies. Codes are two ASCII digit strings, titles are nonempty single-line text without control characters, and copies are nonnegative integers. Preserve order and duplicates. Keep every stream in memory.

1. Write `csv_trip(rows)` using DictWriter and DictReader with a header even for empty input. Use a comma delimiter. Restore integer counts.
2. Write `json_trip(rows)` using a single document. Return decoded records.
3. Write `xml_trip(rows)` using the namespace above, a catalog root, book children with code and copies attributes, and title child text. Serialize and parse before reconstructing records.
4. Each function returns a fresh equal list without modifying the input. Test empty input, duplicate rows, a zero count, leading zeroes and a title containing a comma, quote, accent, ampersand and angle brackets. Check output types explicitly.
5. Recommend a format for each Meridian recipient. Include one limitation per format and a separate check needed before accepting external records.

**Rubric · 20 points.** Five per format and five for tests and selection rationale. For recovery introduce a third column order and another namespace prefix. Repeat the affected checks under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [CSV](https://docs.python.org/3/library/csv.html), [JSON](https://docs.python.org/3/library/json.html) and [ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html).
