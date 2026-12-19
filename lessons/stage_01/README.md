# Stage 1 | From a function to a management report

After the Pack 2 lab and quiz, take the [45-minute cumulative midterm](midterm.html) covering L001–L006. Use closed-book conditions and submit the entire attempt before requesting feedback.

After Lesson 012, work through the 30-minute practice below. Then open
[the portfolio brief](project.md). Take [the practice assessment](practice.md)
after the project. Then use the [garden desk workshops](garden.md) before the [three timed PCEP forms](exam.md). These activities have no assigned calendar dates yet.

## 0–4 minutes · Predict

In a working copy, predict both lines of output before running this example.
Which value belongs to the caller? Which belongs to the call?

```python
hours = 6

def add_prep(hours):
    adjusted = hours + 2
    return adjusted

print(add_prep(3))
print(hours)
```

By the end, you should be able to trace a local name, write a check that can
fail and explain why you chose the inputs.

## 4–11 minutes · Trace one call

The argument 3 binds to the parameter hours inside the call. The assignment
creates another local name, adjusted. The call returns 5. Outside the
function, hours still refers to 6. Each call has its own local names.
Trying to print adjusted outside this function raises NameError unless you
also defined a separate adjusted there.

A loop inside a function shares that call's local names. A counter set to
zero before the loop can accumulate a total. Move the reset inside the loop
and each new row wipes out the previous count. Predict what happens if you
call the function twice with the same argument.

## 11–18 minutes · Make a check that can fail

A room needs a second facilitator when attendance exceeds 12. Decide the
expected results on paper first. The cases just below, at and just above
the cutoff distinguish two easy-to-confuse comparisons.

```python
def needs_help(attendance):
    return attendance > 12

expected = False
actual = needs_help(12)
print("at capacity", actual == expected)
```

The last expression compares the returned value with your prediction. True
means the values agree for this input alone. A function that prints a result
and falls through would return None and fail this comparison.

## 18–24 minutes · Guided practice

Add checks for 11 and 13. Give each check a different label. Temporarily
change the comparison to >= and predict which check will fail. Run it,
explain the mismatch and restore the original rule. If every check still
passes, inspect whether you calculated expected by calling the same function.

## 24–28 minutes · Independent practice

Write a function that returns the number of seats left in a 20-seat room.
Return zero when attendance reaches or exceeds 20. Choose three inputs,
record expected values and compare them with the returned results.
Use a local variable and explain where it can be read.

## 28–30 minutes · Exit ticket

In two sentences explain how a test at the exact cutoff can catch a mistake
that tests far from it miss. Name one variable local to your function.

Optional offline follow-up when connected — [Python Tutorial, Defining
Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions).
Reading reference checked Dec 16, 2026.
