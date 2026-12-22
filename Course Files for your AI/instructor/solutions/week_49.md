# HW-052
## Subtract the available evidence
Labels: common
`required - available` gives the missing IDs of one claim. If nothing is missing, the claim does not appear in the result at all. An empty requirement is a mistake in the claims, not a success, so it raises an error. The new set and the new list leave the inputs as they were.
```python
def gaps(claims, available):
    result = {}
    for claim, required in claims.items():
        if not required:
            raise ValueError(f"{claim} lists no evidence")
        missing = required - available
        if missing:
            result[claim] = sorted(missing)
    return result
```
## Check everything first, then build
An empty set counts as `False`, so `all(claims.values())` asks whether every claim lists something. After that, two short comprehensions do the work: find the missing IDs, then keep only the claims that have some. The rules and the calculation are cleanly separated, but the error cannot name the claim.
```python
def gaps(claims, available):
    if not all(claims.values()):
        raise ValueError("every claim must list some evidence")
    missing = {claim: sorted(required - available) for claim, required in claims.items()}
    return {claim: ids for claim, ids in missing.items() if ids}
```
## Look at one reference at a time
The inner loop checks every single reference. Because `sorted` puts them in order first, the lists are in order too. `setdefault` creates the list of a claim when its first missing ID appears. Choose this form if you want to do more for each missing ID, for example look up who should deliver it.
```python
def gaps(claims, available):
    result = {}
    for claim, required in claims.items():
        if len(required) == 0:
            raise ValueError(f"{claim} lists no evidence")
        for evidence in sorted(required):
            if evidence not in available:
                result.setdefault(claim, []).append(evidence)
    return result
```

# LAB-49
## Keep the current results of the required checks
Labels: common
The first step keeps only what counts: required checks with the right version. After that, failures and gaps are easy to find. `current.get("fallback")` gives `None` if there is no current record, so a missing fallback and a failed one end in the same careful advice.
```python
def rehearse(version, active, records):
    required = {"scope", "appeal", "fallback"}
    current = {check: result for check, (tested, result) in records.items()
               if check in required and tested == version}
    failures = sorted(check for check, result in current.items() if result == "fail")
    gaps = sorted(required - current.keys())
    if not failures and not gaps:
        action = "review"
    elif active:
        can_restore = current.get("fallback") == "pass"
        action = "recommend_restore" if can_restore else "contain_and_escalate"
    else:
        action = "stop" if failures else "hold"
    return action, failures, gaps
```
## Separate the facts from the advice
`rehearse` collects the facts, and `advice` turns them into a recommendation. If the policy changes, only `advice` changes. The checks are listed in alphabetical order, so both lists come out in order without sorting. The comment protects that detail from the next person who edits the line.
```python
CHECKS = ("appeal", "fallback", "scope")  # keep in alphabetical order


def advice(active, failures, gaps):
    if not failures and not gaps:
        return "review"
    if not active:
        return "stop" if failures else "hold"
    if "fallback" in failures or "fallback" in gaps:
        return "contain_and_escalate"
    return "recommend_restore"


def rehearse(version, active, records):
    failures, gaps = [], []
    for check in CHECKS:
        tested, result = records.get(check, (None, None))
        if tested != version:
            gaps.append(check)
        elif result == "fail":
            failures.append(check)
    return advice(active, failures, gaps), failures, gaps
```
## Give every check a status
Every check starts as a gap and gets its real result only if there is a record for this version. The dictionary always has the same three keys, so nothing can be missing later. The five possible answers stand in one chain, and you can read it from top to bottom like a checklist.
```python
def rehearse(version, active, records):
    status = {"scope": "gap", "appeal": "gap", "fallback": "gap"}
    for check in status:
        if check in records and records[check][0] == version:
            status[check] = records[check][1]
    failures = sorted(check for check in status if status[check] == "fail")
    gaps = sorted(check for check in status if status[check] == "gap")
    if set(status.values()) == {"pass"}:
        action = "review"
    elif active and status["fallback"] == "pass":
        action = "recommend_restore"
    elif active:
        action = "contain_and_escalate"
    elif failures:
        action = "stop"
    else:
        action = "hold"
    return action, failures, gaps
```
