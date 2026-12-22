# HW-050
## Ask each risk for an owned control
Labels: common
`any` stops at the first control that has an owner. For a risk without links there is nothing to ask, so `any` is `False` and the risk counts as uncovered. `.strip()` turns a role made of spaces into an empty text, and an empty text counts as `False`.
```python
def uncovered(risks, links, owners):
    found = []
    for risk in risks:
        controls = links.get(risk, set())
        if not any(owners.get(control, "").strip() for control in controls):
            found.append(risk)
    return sorted(found)
```
## Find the owned controls first
The first line collects all controls that really have an owner. After that, a risk is covered when its controls and the owned ones have something in common, and `&` finds that. The owners are checked only once, even if many risks share a control.
```python
def uncovered(risks, links, owners):
    owned = {control for control, role in owners.items() if role.strip()}
    return sorted(risk for risk in risks if not links.get(risk, set()) & owned)
```
## Collect the covered ones and subtract
This version looks for the opposite: which risks are covered? What is left over is the answer. Links outside of `risks` do no harm, because they are only taken away. Turning a question around often makes it easier, especially when the question contains the word "no".
```python
def uncovered(risks, links, owners):
    covered = set()
    for risk, controls in links.items():
        for control in controls:
            if owners.get(control, "").strip():
                covered.add(risk)
    return sorted(risks - covered)
```

# LAB-47
## Sort each control into a list
Labels: common
The loop goes through the required controls, so extra records are never looked at. All reasons for a gap stand in one condition. Only a record that passes this check may count as a failure. The order in the last decision matters: a failure is more serious than a gap.
```python
def gate(version, required, records):
    if not required:
        raise ValueError("there must be at least one required control")
    failed, gaps = [], []
    for control, owner in required.items():
        if control not in records:
            gaps.append(control)
            continue
        tested, role, result, evidence = records[control]
        if tested != version or role != owner or not evidence.strip():
            gaps.append(control)
        elif result not in ("pass", "fail"):
            gaps.append(control)
        elif result == "fail":
            failed.append(control)
    if failed:
        decision = "stop"
    elif gaps:
        decision = "hold"
    else:
        decision = "review"
    return decision, sorted(failed), sorted(gaps)
```
## Judge one record at a time
`judge` gives one word for one control: `pass`, `fail` or `gap`. Each reason has its own line, so it is easy to add a message or a new rule. The main function collects the words in a dictionary, which you can print to see the whole picture.
```python
def judge(record, version, owner):
    if record is None:
        return "gap"
    tested, role, result, evidence = record
    if tested != version:
        return "gap"
    if role != owner:
        return "gap"
    if evidence.strip() == "":
        return "gap"
    return result if result in ("pass", "fail") else "gap"


def gate(version, required, records):
    if not required:
        raise ValueError("there must be at least one required control")
    verdicts = {control: judge(records.get(control), version, owner)
                for control, owner in required.items()}
    failed = sorted(control for control, verdict in verdicts.items() if verdict == "fail")
    gaps = sorted(control for control, verdict in verdicts.items() if verdict == "gap")
    return "stop" if failed else "hold" if gaps else "review", failed, gaps
```
## Keep the valid results and subtract
First only the valid and current results are kept. Whatever is required and not among them is a gap, whatever the reason. Because one subtraction finds all gaps, no kind of gap can be forgotten. The drawback: the result cannot say why something is a gap.
```python
def gate(version, required, records):
    if len(required) == 0:
        raise ValueError("there must be at least one required control")
    valid = {}
    for control, (tested, role, result, evidence) in records.items():
        expected = (version, required.get(control))
        if (tested, role) == expected and evidence.strip() and result in ("pass", "fail"):
            valid[control] = result
    gaps = sorted(required.keys() - valid.keys())
    failed = sorted(control for control in valid if valid[control] == "fail")
    decision = "review"
    if gaps:
        decision = "hold"
    if failed:
        decision = "stop"
    return decision, failed, gaps
```
