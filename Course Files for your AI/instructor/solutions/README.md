# Different working solutions

One file for each pack: `week_NN.md` holds the solutions of that pack's homework and lab. After a
student submits, the dashboard shows them one at a time beside the student's own code.

## Format

```text
# HW-009
## Title of the solution
Labels: common
A short note: what is different here, and when is it a good choice?
(a python code block)
```

- Every homework and lab has exactly three solutions that use only Python taught up to that point.
  A fourth one may go further. Its label is `preview L043`: the lesson that teaches the new idea.
- One solution carries the label `common`: the style most Python programmers would write.
- A solution holds the code that can differ: functions, classes or a whole short program. It leaves
  out the student's own tests, printed evidence and written answers. HW-042 is the exception,
  because the tests are the task there.
- In the first labs the code is a program, so the heading names the parts it belongs to:
  `# LAB-02 · Parts 2-3`.

`checks/test_solutions.py` runs every solution through the same checks as a student's submission,
and compares its Python with what the lessons have taught so far. After a change, run it and
rebuild with `tools/build_dashboard.py`.
