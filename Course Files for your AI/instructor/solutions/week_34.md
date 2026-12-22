# HW-037
## Serve the smaller of two numbers
Labels: common
In each tick, the workers finish `rate` requests or whatever is waiting, if that is less. `min` says exactly that. The new arrivals are added after serving, as the task demands. Swap these two steps and a request could arrive and finish in the same tick.
```python
def trace(arrivals, rate):
    waiting = done = 0
    depths = []
    for incoming in arrivals:
        served = min(rate, waiting)
        done += served
        waiting += incoming - served
        depths.append(waiting)
    return done, depths
```
## Work out the completed ones at the end
Everything that arrived is either finished or still waiting. So the loop follows only the line, and one subtraction gives the completed total. `max(waiting - rate, 0)` stops the line from going below zero. Here you also see why unused capacity is lost: it is cut off right there.
```python
def trace(arrivals, rate):
    waiting = 0
    depths = []
    for incoming in arrivals:
        waiting = max(waiting - rate, 0) + incoming
        depths.append(waiting)
    return sum(arrivals) - waiting, depths
```
## Let accumulate carry the line along
`accumulate` passes the last result into the next step, which is just what a waiting line does. The first depth is the first arrival, because nothing was waiting before. An empty trace has no last depth, so it needs its own answer. For most readers a loop is easier.
```python
from itertools import accumulate


def trace(arrivals, rate):
    def next_depth(waiting, incoming):
        return max(waiting - rate, 0) + incoming

    depths = list(accumulate(arrivals, next_depth))
    if not depths:
        return 0, []
    return sum(arrivals) - depths[-1], depths
```

# LAB-34
## Use a deque as the line
Labels: common
A `deque` is made for waiting lines: new requests join on the right, and `popleft` takes the oldest one from the left. Each entry remembers the tick in which it joined. The waiting time is then one subtraction at the moment the request leaves.
```python
def simulate(batches, limit):
    line = deque()
    completed, rejected = [], []
    for tick, batch in enumerate(batches):
        if line:
            token, joined = line.popleft()
            completed.append((token, tick - joined))
        for token in batch:
            if len(line) < limit:
                line.append((token, tick))
            else:
                rejected.append(token)
    return completed, rejected, [token for token, joined in line]
```
## Cut each batch at the free places
After serving, `free` says how many places are open. The first part of the batch gets them, and the rest is rejected, with two slices and no inner loop. `pop(0)` on a list moves all other entries one place forward. That is fine for a short line, but a `deque` is faster for a long one.
```python
def simulate(batches, limit):
    line = []
    completed, rejected = [], []
    for tick, batch in enumerate(batches):
        if line:
            token, joined = line.pop(0)
            completed.append((token, tick - joined))
        free = limit - len(line)
        line.extend((token, tick) for token in batch[:free])
        rejected.extend(batch[free:])
    return completed, rejected, [token for token, joined in line]
```
## Move a marker through a list
Admitted requests stay in one list forever. The number of completed ones is the marker: everything before it is finished, everything after it is waiting. Nothing is ever removed, so you can still look at the whole history at the end. The price is memory for requests that are long gone.
```python
def simulate(batches, limit):
    admitted, completed, rejected = [], [], []
    for tick, batch in enumerate(batches):
        if len(completed) < len(admitted):
            token, joined = admitted[len(completed)]
            completed.append((token, tick - joined))
        for token in batch:
            waiting = len(admitted) - len(completed)
            if waiting < limit:
                admitted.append((token, tick))
            else:
                rejected.append(token)
    pending = [token for token, joined in admitted[len(completed):]]
    return completed, rejected, pending
```
