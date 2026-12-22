# HW-011
## Sort into a new list
Labels: common
`sorted()` always returns a new list, so the original queue is safe. `reverse=True` puts the longest wait first and still keeps ties in arrival order. The recursion adds the last entry to the answer for one entry fewer.
```python
def wait_key(request):
    return request[1]


def service_view(rows):
    return sorted(rows, key=wait_key, reverse=True)


def initial_wait(days, n):
    if n == 0:
        return 0
    return initial_wait(days, n - 1) + days[n - 1]
```
## Copy the list, then sort the copy
`.sort()` takes the same `key` and `reverse` as `sorted()`, but it changes the list it belongs to. So the copy comes first. The key function unpacks the pair, which shows what each field means. The recursion asks the opposite question first: is there still something to add?
```python
def wait_key(request):
    ticket, days = request
    return days


def service_view(rows):
    view = rows.copy()
    view.sort(key=wait_key, reverse=True)
    return view


def initial_wait(days, n):
    if n > 0:
        return days[n - 1] + initial_wait(days, n - 1)
    return 0
```
## Name each step
Every step gets a name before it is returned. In the recursion you can see the two halves: `earlier` is the answer to the smaller problem, and `last` is the one value this call adds. This version is the easiest one to trace on paper.
```python
def wait_key(request):
    days = request[1]
    return days


def service_view(rows):
    longest_first = sorted(rows, key=wait_key, reverse=True)
    return longest_first


def initial_wait(days, n):
    if n == 0:
        total = 0
    else:
        earlier = initial_wait(days, n - 1)
        last = days[n - 1]
        total = earlier + last
    return total
```

# LAB-08
## The smaller queue first
Labels: common
The recursive function trusts the call for `n - 1` rows and adds the books of row number `n`, which is `rows[n - 1]`. The loop visits positions 0 to `n - 1` with `range(n)`.
```python
def books_recursive(rows, n):
    if n == 0:
        return 0
    return books_recursive(rows, n - 1) + rows[n - 1][2]


def books_loop(rows, n):
    count = 0
    for i in range(n):
        count += rows[i][2]
    return count
```
## Unpack the rows
Each row is unpacked into ticket, days and books, so no line needs the mystery number `[2]`. The loop takes the first `n` rows as a slice. That is allowed here: only the recursive function must not slice.
```python
def books_recursive(rows, n):
    if n > 0:
        ticket, days, books = rows[n - 1]
        return books + books_recursive(rows, n - 1)
    return 0


def books_loop(rows, n):
    count = 0
    for ticket, days, books in rows[:n]:
        count += books
    return count
```
## Count down in both
The recursion walks from row `n` back to the first row. This loop does exactly the same with `while`: use the last row, then make `n` one smaller. Side by side you can see that the loop's `n` plays the part of the recursive calls.
```python
def books_recursive(rows, n):
    if n == 0:
        return 0
    last_row = rows[n - 1]
    earlier = books_recursive(rows, n - 1)
    return earlier + last_row[2]


def books_loop(rows, n):
    count = 0
    while n > 0:
        last_row = rows[n - 1]
        count += last_row[2]
        n = n - 1
    return count
```
