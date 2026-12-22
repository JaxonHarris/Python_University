# HW-046
## Use one chained comparison
Labels: common
`start <= day < end` says exactly what the rule says: the first day counts, the end day does not. The check of the dates comes first, because it applies to drafts too. `and` gives `False` for a draft without looking at the day.
```python
def active(approved, start, end, day):
    if end <= start:
        raise ValueError("the end must come after the start")
    return approved and start <= day < end
```
## Rule out one reason after another
Every `if` names one reason why a record is not active. This is longer, but you can put a message or a counter into each part, for example to tell the owner **why** a notice does not show. Whatever is left at the end is active.
```python
def active(approved, start, end, day):
    if not start < end:
        raise ValueError("the end must come after the start")
    if not approved:
        return False
    if day < start:
        return False
    if day >= end:
        return False
    return True
```
## Think in the last active day
People say "June 1 through June 9", and `last_day` is that June 9. Now both ends count, so both comparisons are `<=`. This is close to the text on a printed notice. Storing the end day itself has one advantage: the next version can start on the same date, without adding or subtracting a day.
```python
from datetime import timedelta


def active(approved, start, end, day):
    last_day = end - timedelta(days=1)
    if last_day < start:
        raise ValueError("the end must come after the start")
    return approved and start <= day <= last_day
```

# LAB-43
## Collect the evidence in a dictionary
Labels: common
The dictionary maps each source ID to its value. After the loop, one look at the different values gives the answer: none means missing, several mean conflict, one is the answer. The IDs are already there as keys. The values are never counted as votes, so ten copies of a mistake do not win.
```python
def lookup(notices, branch, topic, day):
    evidence = {}
    for source, site, subject, approved, start, end, value in notices:
        if site == branch and subject == topic and approved and start <= day < end:
            evidence[source] = value
    if not evidence:
        return "missing", None, []
    if len(set(evidence.values())) > 1:
        return "conflict", None, []
    return "answer", next(iter(evidence.values())), sorted(evidence)
```
## Filter first, then compare with the first value
`is_evidence` decides about one notice, and the comprehension keeps those that count. The first value is the candidate for the answer. If any other notice disagrees, there is a conflict. You can test the rule about dates and approval alone.
```python
def is_evidence(notice, branch, topic, day):
    source, site, subject, approved, start, end, value = notice
    return approved and (site, subject) == (branch, topic) and start <= day < end


def lookup(notices, branch, topic, day):
    found = [notice for notice in notices if is_evidence(notice, branch, topic, day)]
    if not found:
        return "missing", None, []
    answer = found[0][6]
    if any(notice[6] != answer for notice in found):
        return "conflict", None, []
    return "answer", answer, sorted(notice[0] for notice in found)
```
## Group the sources by value
Here the dictionary is turned around: each value has a list of the sources that support it. The number of keys tells you whether the sources agree. In a conflict, you could show the owner at once which notices say what. That makes this version the best one for a repair list.
```python
def lookup(notices, branch, topic, day):
    supporters = {}
    for source, site, subject, approved, start, end, value in notices:
        if site != branch or subject != topic:
            continue
        if not approved or day < start or day >= end:
            continue
        supporters.setdefault(value, []).append(source)
    if len(supporters) == 0:
        return "missing", None, []
    if len(supporters) > 1:
        return "conflict", None, []
    for value, sources in supporters.items():
        return "answer", value, sorted(sources)
```
