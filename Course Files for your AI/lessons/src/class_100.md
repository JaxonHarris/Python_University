---
format: deep
prereq: Lesson 099 (why a monthly mean can mislead), plus `for` loops, lists, `min` and `sum` from earlier packs.
recall-answer: The candidate's month had a different **mix**: nine of ten calls were cheap cache hits, and an overall mean weights every call equally, so the larger, faster group pulled the average down. To compare readers fairly, hold the **workload fixed**: replay the same requests, with the same hits and misses, through both readers and check correctness and failures too.
recall-check: ["hit|cheap|mix|proportion|weight|nine|9|more", "same|fix|replay|workload|identical|hold|control"]
---
**What you'll be able to do after this lesson**

- Define a tick, capacity, throughput and backlog for a one-worker line.
- Apply a fixed order of events: serve first, then admit arrivals.
- Trace two arrival patterns with equal demand and explain why their peaks differ.
- Reconcile arrivals with completions plus current depth at every tick.
- Separate peak backlog from final backlog when the service limit changes.

**Recall · 2 minutes** In Lesson 099, the candidate reader averaged 20 ms in its month while the old reader averaged 50 ms, yet a replay of the candidate gave 52 ms. Why did the monthly mean look faster, and what must stay fixed to compare the two readers fairly?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: when the line forms

Meridian expects six reader requests in six seconds. One worker can handle one request per second. In Lesson 099, a monthly mean hid a slow group because it blended two kinds of calls. An average over time can hide something too. Does an average of one request per second guarantee a short wait for a worker who handles one per second?

Today you will calculate offered demand, completed work and peak backlog for two different arrival patterns. Both patterns offer the same six requests. Only their timing differs.

## 1 · Define the counting rule

Divide time into ticks of one second. Start empty. At the beginning of a tick a worker completes up to one waiting request. Then the new requests join the line. A request joining at tick 0 can first complete at tick 1. We choose this order so a trace can be replayed exactly. Another model might admit arrivals first and give different answers, so always state the order before you compare traces.

Four words carry the rest of the pack:

- **Capacity** is the most work the worker can complete per tick. Here it is one.
- **Throughput** is actual completions divided by elapsed ticks. It can be lower than capacity, never higher.
- **Backlog**, or depth, is the number still waiting at the end of a tick.
- **Offered demand** is the number of requests that arrive, here `sum(arrivals)`.

Unused capacity at an empty tick cannot be saved to serve extra requests later. A worker who stands idle at tick 0 does not get two completions at tick 1.

**Predict.**

```quiz
The line is empty at tick 0 and three requests arrive during that tick. How many complete at tick 0?
- One, because the worker has capacity for one per tick
- Three, if the worker was idle before
* None: service happens before the arrivals join, so the first can complete at tick 1
```

```quiz
A worker with capacity one completes four requests in six ticks. What is the throughput?
* About 0.67 completions per tick: 4 divided by 6
- 1 per tick, because that is the capacity
- 6 per tick
```

## 2 · Replay equal demand

Predict the largest backlog for each six-tick trace. For this first model there is room for every arrival.

```python
for arrivals in ([1] * 6, [0, 0, 0, 6, 0, 0]):
    waiting = done = 0
    depths = []
    for count in arrivals:
        served = min(1, waiting)
        done += served
        waiting = waiting - served + count
        depths.append(waiting)
    print(sum(arrivals), done, depths)
```

The steady stream completes five and leaves one. The burst completes two and leaves four. Both offer one request per second on average. The first peak is one and the second is six. Counting six completions in either case would spend capacity before the work arrived.

Look at how the code enforces the counting rule. `min(1, waiting)` serves one request only if one is already waiting, so an empty line serves zero. The new `count` is added after `served` is subtracted, so a request cannot leave in the tick it arrives. In the burst, the worker is idle at ticks 0, 1, 2 and 3: the six requests join at the end of tick 3 and can first be served at tick 4. Ticks 4 and 5 complete two of them, and four are still waiting when the trace stops.

**Predict.**

```quiz
Why does the burst trace complete only two requests even though six arrive and the worker has six ticks of capacity?
- `min(1, waiting)` stops the worker after two completions
* Idle capacity at ticks 0 to 3 expires, and arrivals at tick 3 can first be served at tick 4
- The burst is larger than the capacity, so requests are lost
```

```quiz
In the burst trace, what are the peak backlog and the final backlog?
- Peak 4, final 4
- Peak 6, final 0
* Peak 6, final 4
```

## 3 · Reconcile the ledger

For each row of the burst trace, add cumulative completions to the current depth. Compare that sum with cumulative arrivals. This equality holds because the queue started empty, admitted everyone and lost nobody. If a row breaks it, the trace has counted a completion twice, dropped a request or served something that had not arrived.

Then extend the trace with four zero-arrival ticks. What happens to throughput when you include the extra time? The worker finishes the four waiting requests at ticks 6 to 9, so ten ticks now hold six completions. Throughput depends on the window you choose, which is why a report should name the window.

**Predict.**

```quiz
At the end of a row, cumulative arrivals are 6 and cumulative completions are 2 in a queue that started empty and lost nothing. What must the depth be?
* 4
- 2
- 6
```

```quiz
After four zero-arrival ticks are added to the burst trace, what is the throughput over all ten ticks?
- About 0.33 per tick, the same as before
* 0.6 per tick: six completions in ten ticks
- 1 per tick, because the line ends empty
```

## 4 · Worked example: a ledger for an uneven trace

This trace starts with a small burst, then sends a pair, then one more. The loop keeps cumulative arrivals beside cumulative completions and checks the ledger with `assert` on every tick. Predict the depth column and the throughput, then press **Show example output**.

```runbox
# Worked example: a ledger for one worker and an uneven trace
arrivals = [3, 0, 0, 2, 0, 1]
waiting = done = arrived = 0
print("tick in done depth")
for tick, count in enumerate(arrivals):
    served = min(1, waiting)
    done += served
    waiting = waiting - served + count
    arrived += count
    assert arrived == done + waiting
    print(tick, arrived, done, waiting)
print("throughput", round(done / len(arrivals), 2))
```

```output
tick in done depth
0 3 0 3
1 3 1 2
2 3 2 1
3 5 3 2
4 5 4 1
5 6 5 1
throughput 0.83
```

The `assert` never fails, so every row balances: 3 = 0 + 3, then 3 = 1 + 2, and so on to 6 = 5 + 1. The worker is idle only at tick 0, when nothing is waiting yet, so five of six ticks produce work and throughput is 5 / 6, about 0.83. The peak depth is 3, at tick 0. The final depth is 1, from the request that arrived at tick 5 and must wait for tick 6.

Now move the whole burst to the end, `arrivals = [0, 0, 0, 2, 0, 4]`, and predict the depth column and the throughput before you run it. The total demand is still six.

## 5 · Demand and capacity on one card

**Predict.**

```quiz
On a service limit of two, the burst `[0, 0, 0, 6, 0, 0]` is traced again. Which depth stays the same as with a limit of one?
- The final depth, 4
- Neither: a faster worker lowers every depth
* The peak, 6, because all six join at tick 3 after that tick's service
```

| Term | Meaning in today's model |
|---|---|
| tick | one second; serve first, then admit |
| capacity | most completions per tick, here `1` |
| throughput | completions divided by elapsed ticks |
| backlog or depth | requests still waiting at the end of a tick |
| ledger | arrivals so far = completions so far + current depth |
| peak and final | largest depth in the window, and depth when the window ends |

The rule for the day: **Equal average demand does not mean equal waiting. Idle capacity cannot be saved, so timing decides the backlog; check every tick with arrivals = completions + depth.**

**Independent practice** Write a function that takes arrivals and a positive service limit and returns peak depth and final depth. Use zero for both on an empty trace. Test a limit of two on the same burst. Explain which depth may stay unchanged even though more work gets done.

## 6 · Exit ticket

In two or three sentences: **Give an arrival pattern where average demand is below capacity but the line still grows during one tick. Distinguish peak backlog from final backlog.** Save your answer to `submissions/lesson_100_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`sum`](https://docs.python.org/3.12/library/functions.html#sum) in the built-in functions. Note the optional `start` argument and what `sum` returns for an empty list. Pairs with Sections 1 and 3.

**Coming up:** HW-037, a backlog trace, is due **{date:homework-HW-037}, 11:59 p.m. CT**; its `trace` function builds on today's practice. On {date:class-L101}, continue with [Lesson 101: trace a waiting line](class_101.html).

Python 3.12 · sum | https://docs.python.org/3.12/library/functions.html#sum
