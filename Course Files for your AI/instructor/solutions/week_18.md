# HW-021
## Loop over the two text fields
Labels: common
`title` and `branch` follow the same rule, so one loop checks both. `.get()` gives `None` for a missing field, and `None` is not a string. In the f-string, `<6.6` means: left-aligned, at least 6 wide, cut after 6. `03d` fills the number with zeros.
```python
def preview(record):
    return Template("$title at $branch").safe_substitute(record)


def strip_row(record):
    for field in ("title", "branch"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be text")
    copies = record.get("copies")
    if type(copies) is not int or copies < 0:
        raise ValueError("copies must be 0 or more")
    title = record["title"].strip()
    branch = record["branch"].strip()
    return f"{title:<6.6}|{copies:03d}|{branch}"
```
## A helper that returns the clean text
`clean_text` checks a field **and** gives back the stripped value, so nothing has to be read twice. The title is cut with a slice first and then padded, which some people find easier to read than `6.6`.
```python
LINE = Template("$title at $branch")


def preview(record):
    return LINE.safe_substitute(record)


def clean_text(record, field):
    value = record.get(field)
    if isinstance(value, str) and value.strip():
        return value.strip()
    raise ValueError(f"{field} must be text")


def strip_row(record):
    title = clean_text(record, "title")[:6]
    branch = clean_text(record, "branch")
    copies = record.get("copies")
    if isinstance(copies, int) and not isinstance(copies, bool) and copies >= 0:
        return f"{title:<6}|{copies:03}|{branch}"
    raise ValueError("copies must be 0 or more")
```
## Try to read the fields
This version reads the three fields directly and turns a `KeyError` into the `ValueError` the task asks for. The row itself is a template with three empty places, filled by `.format()`. That is handy when the same layout is used in many places.
```python
ROW = "{:<6.6}|{:03d}|{}"


def preview(record):
    line = Template("$title at $branch")
    return line.safe_substitute(record)


def strip_row(record):
    try:
        title, branch, copies = record["title"], record["branch"], record["copies"]
    except KeyError:
        raise ValueError("a field is missing")
    if not isinstance(title, str) or not isinstance(branch, str):
        raise ValueError("title and branch must be text")
    title, branch = title.strip(), branch.strip()
    if title == "" or branch == "":
        raise ValueError("title and branch cannot be blank")
    if type(copies) is not int or copies < 0:
        raise ValueError("copies must be 0 or more")
    return ROW.format(title, copies, branch)
```

# LAB-18
## Check all, then build both documents
Labels: common
Every record is checked before anything is built, so one bad record never leaves half a document. `html.escape` is used only for the markup. The JSON gets the original text, because JSON has its own rules for special characters.
```python
def validate(record):
    if set(record) != {"title", "branch"}:
        raise ValueError("a record has exactly a title and a branch")
    for field, limit in [("title", 60), ("branch", 20)]:
        value = record[field]
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f"check the {field}")


def item(record):
    title = html.escape(record["title"])
    branch = html.escape(record["branch"])
    return f"<li>{title} | {branch}</li>"


def export(records):
    for record in records:
        validate(record)
    markup = "<ul>" + "".join(item(record) for record in records) + "</ul>"
    return markup, json.dumps(records, ensure_ascii=False)
```
## Keep the limits in a dictionary
`LIMITS` describes the record: which fields it has and how long they may be. The check for the right fields compares the keys with it, and the loop reads the limits from it. A third field would need one new line here and one place in `item`.
```python
LIMITS = {"title": 60, "branch": 20}


def validate(record):
    if record.keys() != LIMITS.keys():
        raise ValueError("a record has exactly a title and a branch")
    for field, limit in LIMITS.items():
        value = record[field]
        if not isinstance(value, str):
            raise ValueError(f"{field} must be text")
        if value.strip() == "" or len(value) > limit:
            raise ValueError(f"{field} must have 1 to {limit} characters")


def item(record):
    escaped = [html.escape(record[field]) for field in LIMITS]
    return "<li>" + " | ".join(escaped) + "</li>"


def export(records):
    for record in records:
        validate(record)
    rows = [item(record) for record in records]
    markup = "".join(["<ul>", *rows, "</ul>"])
    return markup, json.dumps(records, ensure_ascii=False)
```
## A yes-or-no helper for the text
`is_good_text` answers only True or False. `validate` then reads like the rule in the instructions. The markup grows step by step in a loop that starts with `<ul>` and ends with `</ul>`, so an empty list needs no special case.
```python
def is_good_text(value, limit):
    return isinstance(value, str) and value.strip() != "" and len(value) <= limit


def validate(record):
    if sorted(record) != ["branch", "title"]:
        raise ValueError("a record has exactly a title and a branch")
    if not is_good_text(record["title"], 60):
        raise ValueError("check the title")
    if not is_good_text(record["branch"], 20):
        raise ValueError("check the branch")


def item(record):
    return "<li>{} | {}</li>".format(html.escape(record["title"]), html.escape(record["branch"]))


def export(records):
    for record in records:
        validate(record)
    markup = "<ul>"
    for record in records:
        markup += item(record)
    markup += "</ul>"
    data = json.dumps(records, ensure_ascii=False)
    return markup, data
```
