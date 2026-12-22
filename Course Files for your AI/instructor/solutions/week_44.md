# HW-047
## Decide about each fraction with if
Labels: common
The checks come first and treat all three counts alike. Each result then has its own condition, because precision can be undefined while recall is fine. `None` means "there is nothing to measure", and 0 means "measured, and none were right". Do not mix the two.
```python
def scores(tp, fp, fn):
    for count in (tp, fp, fn):
        if type(count) is not int or count < 0:
            raise ValueError("counts must be whole numbers from 0 up")
    precision = tp / (tp + fp) if tp + fp > 0 else None
    recall = tp / (tp + fn) if tp + fn > 0 else None
    return precision, recall
```
## Write a safe division
Both scores are the same kind of number: a part of a whole. `share` handles the empty case once, and the last line reads like the definition of the two scores. This helper is worth keeping, because you will need shares again and again in reports.
```python
def share(part, whole):
    if whole == 0:
        return None
    return part / whole


def scores(tp, fp, fn):
    if any(type(count) is not int or count < 0 for count in (tp, fp, fn)):
        raise ValueError("counts must be whole numbers from 0 up")
    return share(tp, tp + fp), share(tp, tp + fn)
```
## Divide and catch the error
Python raises a `ZeroDivisionError` when the lower number is 0, and here that is the signal for `None`. Each division needs its own `try`. If both stood in one block, an undefined precision would also throw away a good recall.
```python
def scores(tp, fp, fn):
    if any(type(count) is not int or count < 0 for count in (tp, fp, fn)):
        raise ValueError("counts must be whole numbers from 0 up")
    try:
        precision = tp / (tp + fp)
    except ZeroDivisionError:
        precision = None
    try:
        recall = tp / (tp + fn)
    except ZeroDivisionError:
        recall = None
    return precision, recall
```

# LAB-44
## Count the four cells with a Counter
Labels: common
The pair of truth and prediction is the key, so the `Counter` is the small table you know from the lesson. Desk offers are counted separately, because they are not decisions of the classifier. Every row is checked before it is counted, and the inputs are only read.
```python
def evaluate(truth, predicted, fp_cost):
    if truth.keys() != predicted.keys():
        raise ValueError("both sides need the same IDs")
    cells = Counter()
    offers = 0
    for case, actual in truth.items():
        guess = predicted[case]
        if actual not in ("H", "L") or guess not in ("H", "L", "DESK"):
            raise ValueError("unknown label")
        if guess == "DESK":
            offers += 1
        else:
            cells[actual, guess] += 1
    tp, fp = cells["H", "H"], cells["L", "H"]
    fn, tn = cells["H", "L"], cells["L", "L"]
    coverage = (len(truth) - offers) / len(truth) if truth else None
    return tp, fp, fn, tn, offers, coverage, fp * fp_cost + fn * 3 + offers
```
## Add up while you go through the cases
Each branch of the `if` names one kind of result and adds its cost at once. Nothing has to be worked out from a table later, so beginners can follow each case with a finger. The price is that you must write down every combination and can forget one.
```python
def evaluate(truth, predicted, fp_cost):
    if set(truth) != set(predicted):
        raise ValueError("both sides need the same IDs")
    tp = fp = fn = tn = offers = cost = 0
    for case in truth:
        actual, guess = truth[case], predicted[case]
        if actual not in ("H", "L") or guess not in ("H", "L", "DESK"):
            raise ValueError("unknown label")
        if guess == "DESK":
            offers += 1
            cost += 1
        elif guess == actual:
            if actual == "H":
                tp += 1
            else:
                tn += 1
        elif guess == "H":
            fp += 1
            cost += fp_cost
        else:
            fn += 1
            cost += 3
    if not truth:
        return tp, fp, fn, tn, offers, None, cost
    return tp, fp, fn, tn, offers, (tp + fp + fn + tn) / len(truth), cost
```
## Count pairs and look up their price
All cases become one list of pairs, and `count` answers each question about it. The prices stand in a dictionary: what is not listed costs nothing. If the director changes a price, you change one entry. For the coverage, subtract first and divide last. `1 - offers / total` can differ in the last digit, because computers round fractions.
```python
def evaluate(truth, predicted, fp_cost):
    if truth.keys() != predicted.keys():
        raise ValueError("both sides need the same IDs")
    pairs = [(actual, predicted[case]) for case, actual in truth.items()]
    for actual, guess in pairs:
        if actual not in ("H", "L") or guess not in ("H", "L", "DESK"):
            raise ValueError("unknown label")
    prices = {("L", "H"): fp_cost, ("H", "L"): 3, ("H", "DESK"): 1, ("L", "DESK"): 1}
    cost = sum(prices.get(pair, 0) for pair in pairs)
    offers = pairs.count(("H", "DESK")) + pairs.count(("L", "DESK"))
    coverage = (len(pairs) - offers) / len(pairs) if pairs else None
    return (pairs.count(("H", "H")), pairs.count(("L", "H")), pairs.count(("H", "L")),
            pairs.count(("L", "L")), offers, coverage, cost)
```
